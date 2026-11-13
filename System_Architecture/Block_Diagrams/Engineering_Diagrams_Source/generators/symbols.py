"""Standard schematic symbols (ANSI/IEEE style) drawn on svgkit.Canvas.
Every function returns the coordinates of its terminals so wires can be routed exactly."""
from svgkit import C, NET

def _lab(c, x, y, ref, val, side, size=11.5):
    if ref:
        c.text(x, y, ref, size=size, anchor=side, weight="bold")
    if val:
        c.text(x, y + size * 1.2, val, size=size - 0.5, anchor=side, fill=C['grey'] if 'TBD' not in str(val) else C['warnline'])

def resistor(c, x, y, orient="h", L=60, ref=None, val=None, col=None, lab="auto"):
    col = col or C['ink']; b = 28; z = 6
    if orient == "h":
        a, e = (x, y), (x + L, y); s = x + (L - b) / 2
        pts = [(x, y), (s, y)]
        for i in range(6):
            pts.append((s + b * (i + 0.5) / 6, y + (z if i % 2 == 0 else -z)))
        pts += [(s + b, y), (x + L, y)]
        c.poly(pts, stroke=col, sw=1.4)
        if lab == "auto": _lab(c, x + L / 2, y - 12, ref, None, "middle");
        if val and lab == "auto": c.text(x + L / 2, y + 22, val, size=11, anchor="middle", fill=C['warnline'] if 'TBD' in val else C['grey'])
    else:
        a, e = (x, y), (x, y + L); s = y + (L - b) / 2
        pts = [(x, y), (x, s)]
        for i in range(6):
            pts.append((x + (z if i % 2 == 0 else -z), s + b * (i + 0.5) / 6))
        pts += [(x, s + b), (x, y + L)]
        c.poly(pts, stroke=col, sw=1.4)
        if lab == "auto": _lab(c, x + 12, y + L / 2 - 4, ref, val, "start")
    return a, e

def capacitor(c, x, y, orient="v", L=40, ref=None, val=None, polar=False, col=None):
    col = col or C['ink']; g = 5; pw = 22
    if orient == "v":
        m = y + L / 2
        c.line(x, y, x, m - g, stroke=col, sw=1.4); c.line(x, m + g, x, y + L, stroke=col, sw=1.4)
        c.line(x - pw / 2, m - g, x + pw / 2, m - g, stroke=col, sw=2)
        if polar:
            c.path(f"M{x-pw/2},{m+g+4} Q{x},{m+g-2} {x+pw/2},{m+g+4}", stroke=col, sw=2)
            c.text(x - pw / 2 - 4, m - g - 3, "+", size=11, anchor="end")
        else:
            c.line(x - pw / 2, m + g, x + pw / 2, m + g, stroke=col, sw=2)
        _lab(c, x + pw / 2 + 5, m - 3, ref, val, "start")
        return (x, y), (x, y + L)
    else:
        m = x + L / 2
        c.line(x, y, m - g, y, stroke=col, sw=1.4); c.line(m + g, y, x + L, y, stroke=col, sw=1.4)
        c.line(m - g, y - pw / 2, m - g, y + pw / 2, stroke=col, sw=2)
        c.line(m + g, y - pw / 2, m + g, y + pw / 2, stroke=col, sw=2)
        _lab(c, m, y - pw / 2 - 6, ref, None, "middle")
        if val: c.text(m, y + pw / 2 + 14, val, size=11, anchor="middle", fill=C['grey'])
        return (x, y), (x + L, y)

def inductor(c, x, y, orient="h", L=60, ref=None, val=None, n=4, col=None, core=False):
    col = col or C['ink']; b = 36; r = b / n / 2
    if orient == "h":
        s = x + (L - b) / 2
        d = f"M{x},{y} L{s},{y} " + " ".join(f"A{r},{r} 0 0 1 {s+2*r*(i+1)},{y}" for i in range(n)) + f" L{x+L},{y}"
        c.path(d, stroke=col, sw=1.4)
        if core:
            c.line(s, y - r - 4, s + b, y - r - 4, stroke=col, sw=1.2); c.line(s, y - r - 7, s + b, y - r - 7, stroke=col, sw=1.2)
        _lab(c, x + L / 2, y - r - 10 - (7 if core else 0), ref, None, "middle")
        if val: c.text(x + L / 2, y + 16, val, size=11, anchor="middle", fill=C['grey'])
        return (x, y), (x + L, y)
    else:
        s = y + (L - b) / 2
        d = f"M{x},{y} L{x},{s} " + " ".join(f"A{r},{r} 0 0 1 {x},{s+2*r*(i+1)}" for i in range(n)) + f" L{x},{y+L}"
        c.path(d, stroke=col, sw=1.4)
        if core:
            c.line(x - r - 4, s, x - r - 4, s + b, stroke=col, sw=1.2); c.line(x - r - 7, s, x - r - 7, s + b, stroke=col, sw=1.2)
        _lab(c, x + r + 6, y + L / 2 - 4, ref, val, "start")
        return (x, y), (x, y + L)

def diode(c, x, y, orient="v_up", L=44, ref=None, val=None, kind="std", col=None, labside="right"):
    """orient: direction of conventional current (anode -> cathode): v_up, v_down, h_right, h_left"""
    col = col or C['ink']; t = 11
    if orient.startswith("v"):
        m = y + L / 2
        up = orient == "v_up"
        c.line(x, y, x, y + L, stroke=col, sw=1.4)
        tip = m - t / 2 if up else m + t / 2; base = m + t / 2 if up else m - t / 2
        c.poly([(x - t, base), (x + t, base), (x, tip)], stroke=col, sw=1.4, closed=True, fill="#ffffff")
        c.line(x - t, tip, x + t, tip, stroke=col, sw=2)
        if kind == "tvs":
            c.line(x - t, tip, x - t - 4, tip + (4 if up else -4), stroke=col, sw=1.6)
            c.line(x + t, tip, x + t + 4, tip - (4 if up else -4), stroke=col, sw=1.6)
        if kind == "schottky":
            c.line(x - t, tip, x - t, tip + 4, stroke=col, sw=1.6); c.line(x + t, tip, x + t, tip - 4, stroke=col, sw=1.6)
        if labside == "right": _lab(c, x + t + 6, m - 2, ref, val, "start")
        else: _lab(c, x - t - 6, m - 2, ref, val, "end")
        return (x, y), (x, y + L)
    else:
        m = x + L / 2; right = orient == "h_right"
        c.line(x, y, x + L, y, stroke=col, sw=1.4)
        tip = m + t / 2 if right else m - t / 2; base = m - t / 2 if right else m + t / 2
        c.poly([(base, y - t), (base, y + t), (tip, y)], stroke=col, sw=1.4, closed=True, fill="#ffffff")
        c.line(tip, y - t, tip, y + t, stroke=col, sw=2)
        if kind == "tvs":
            c.line(tip, y - t, tip - 4, y - t - 4, stroke=col, sw=1.6); c.line(tip, y + t, tip + 4, y + t + 4, stroke=col, sw=1.6)
        _lab(c, m, y - t - 8, ref, None, "middle")
        if val: c.text(m, y + t + 15, val, size=11, anchor="middle", fill=C['grey'])
        return (x, y), (x + L, y)

def nmos(c, x, y, ref=None, val=None, body_diode=True, col=None):
    """(x,y) = channel centre. Returns dict D (top), S (bottom), G (left)."""
    col = col or C['ink']
    D = (x + 12, y - 34); S = (x + 12, y + 34); G = (x - 30, y + 12)
    c.line(x - 8, y - 16, x - 8, y + 16, stroke=col, sw=2)          # gate plate
    c.line(G[0], G[1], x - 8, G[1], stroke=col, sw=1.4)
    for yy in (-12, 0, 12):
        c.line(x - 2, y + yy - 5, x - 2, y + yy + 5, stroke=col, sw=2.2)  # channel segments
    c.line(x - 2, y - 12, x + 12, y - 12, stroke=col, sw=1.4); c.line(x + 12, y - 12, *D, stroke=col, sw=1.4)
    c.line(x - 2, y + 12, x + 12, y + 12, stroke=col, sw=1.4); c.line(x + 12, y + 12, *S, stroke=col, sw=1.4)
    c.line(x - 2, y, x + 12, y, stroke=col, sw=1.4); c.line(x + 12, y, x + 12, y + 12, stroke=col, sw=1.4)
    c.poly([(x + 1, y), (x + 8, y - 4), (x + 8, y + 4)], stroke=col, sw=1, closed=True, fill=col)  # N-channel arrow (into channel)
    if body_diode:
        bx = x + 24
        c.line(x + 12, y - 22, bx, y - 22, stroke=col, sw=1); c.line(x + 12, y + 22, bx, y + 22, stroke=col, sw=1)
        c.line(bx, y - 22, bx, y + 22, stroke=col, sw=1)
        c.poly([(bx - 5, y + 4), (bx + 5, y + 4), (bx, y - 4)], stroke=col, sw=1, closed=True, fill="#ffffff")
        c.line(bx - 5, y - 4, bx + 5, y - 4, stroke=col, sw=1.3)
    c.circle(x + 4, y, 22, stroke=col, sw=1.1)
    _lab(c, x + 32, y - 6, ref, val, "start")
    c.text(D[0] + 4, D[1] + 10, "D", size=9.5, fill=C['grey']); c.text(S[0] + 4, S[1] - 2, "S", size=9.5, fill=C['grey'])
    c.text(G[0] + 2, G[1] - 4, "G", size=9.5, fill=C['grey'])
    return dict(D=D, S=S, G=G)

def fuse(c, x, y, orient="h", L=56, ref=None, val=None, col=None):
    col = col or C['ink']; b = 26; h = 9
    if orient == "h":
        s = x + (L - b) / 2
        c.line(x, y, x + L, y, stroke=col, sw=1.4)
        c.rect(s, y - h / 2, b, h, fill="#ffffff", stroke=col, sw=1.4)
        c.line(s, y, s + b, y, stroke=col, sw=1.2)
        _lab(c, x + L / 2, y - 10, ref, None, "middle")
        if val: c.text(x + L / 2, y + 18, val, size=11, anchor="middle", fill=C['warnline'] if 'TBD' in val else C['grey'])
        return (x, y), (x + L, y)
    else:
        s = y + (L - b) / 2
        c.line(x, y, x, y + L, stroke=col, sw=1.4)
        c.rect(x - h / 2, s, h, b, fill="#ffffff", stroke=col, sw=1.4)
        c.line(x, s, x, s + b, stroke=col, sw=1.2)
        _lab(c, x + 10, y + L / 2 - 2, ref, val, "start")
        return (x, y), (x, y + L)

def battery(c, x, y, L=70, ref=None, val=None, cells=3, col=None):
    """vertical, + at top. returns (top, bottom)."""
    col = col or C['ink']
    top, bot = (x, y), (x, y + L)
    m0 = y + (L - cells * 12) / 2
    c.line(x, y, x, m0, stroke=col, sw=1.4)
    for i in range(cells):
        yy = m0 + i * 12
        c.line(x - 16, yy, x + 16, yy, stroke=col, sw=2)
        c.line(x - 8, yy + 6, x + 8, yy + 6, stroke=col, sw=3.2)
    c.line(x, m0 + cells * 12 - 6, x, y + L, stroke=col, sw=1.4)
    c.text(x - 20, m0 + 4, "+", size=13, anchor="end", weight="bold")
    _lab(c, x + 22, y + L / 2 - 6, ref, val, "start")
    return top, bot

def switch(c, x, y, orient="h", L=56, ref=None, val=None, col=None):
    col = col or C['ink']
    if orient == "h":
        c.line(x, y, x + 14, y, stroke=col, sw=1.4); c.line(x + L - 14, y, x + L, y, stroke=col, sw=1.4)
        c.circle(x + 14, y, 2.6, fill="#ffffff", stroke=col); c.circle(x + L - 14, y, 2.6, fill="#ffffff", stroke=col)
        c.line(x + 16, y - 1, x + L - 16, y - 13, stroke=col, sw=1.6)
        _lab(c, x + L / 2, y - 18, ref, None, "middle")
        if val: c.text(x + L / 2, y + 16, val, size=11, anchor="middle", fill=C['grey'])
        return (x, y), (x + L, y)
    else:
        c.line(x, y, x, y + 14, stroke=col, sw=1.4); c.line(x, y + L - 14, x, y + L, stroke=col, sw=1.4)
        c.circle(x, y + 14, 2.6, fill="#ffffff", stroke=col); c.circle(x, y + L - 14, 2.6, fill="#ffffff", stroke=col)
        c.line(x - 1, y + 16, x - 13, y + L - 16, stroke=col, sw=1.6)
        _lab(c, x + 10, y + L / 2, ref, val, "start")
        return (x, y), (x, y + L)

def motor(c, x, y, r=18, ref=None, val=None, label="M", col=None):
    col = col or C['ink']
    c.circle(x, y, r, fill="#ffffff", stroke=col, sw=1.6)
    c.text(x, y + 5, label, size=14, anchor="middle", weight="bold")
    if ref: c.text(x + r + 6, y - 4, ref, size=11.5, weight="bold")
    if val: c.text(x + r + 6, y + 10, val, size=11, fill=C['grey'])
    return (x, y - r), (x, y + r)

def ferrite(c, x, y, orient="h", L=50, ref=None, val=None):
    b = 22
    if orient == "h":
        s = x + (L - b) / 2
        c.line(x, y, x + L, y, sw=1.4)
        c.rect(s, y - 6, b, 12, fill=C['ink'], stroke=C['ink'], sw=1)
        _lab(c, x + L / 2, y - 12, ref, None, "middle")
        if val: c.text(x + L / 2, y + 20, val, size=11, anchor="middle", fill=C['grey'])
        return (x, y), (x + L, y)
    else:
        s = y + (L - b) / 2
        c.line(x, y, x, y + L, sw=1.4)
        c.rect(x - 6, s, 12, b, fill=C['ink'], stroke=C['ink'], sw=1)
        _lab(c, x + 10, y + L / 2, ref, val, "start")
        return (x, y), (x, y + L)

def ic(c, x, y, w, h, ref=None, name=None, left=(), right=(), top=(), bottom=(), pitch=None, stub=22,
       fill=None, sub=None, pinsize=11, namesize=14, dash=None, stroke=None, numcol=None, namey=None):
    """Draw an IC / module with numbered pins.  left/right/top/bottom = list of (num, name) or None (gap).
    Returns dict name->(x,y) and num->(x,y) at the pin stub end."""
    c.rect(x, y, w, h, fill=fill or C['fill'], stroke=stroke or C['navy'], sw=1.6, rx=2, dash=dash)
    pins = {}
    def place(lst, side):
        n = len(lst)
        if n == 0: return
        if side in ("L", "R"):
            p = pitch or h / (n + 1)
            y0 = y + (h - p * (n - 1)) / 2
            for i, pin in enumerate(lst):
                if pin is None: continue
                num, nm = pin; py = y0 + i * p
                if side == "L":
                    c.line(x - stub, py, x, py, sw=1.4)
                    c.text(x - 4, py - 3, str(num), size=pinsize - 1, anchor="end", fill=numcol or C['grey'])
                    c.text(x + 6, py + 4, nm, size=pinsize, anchor="start")
                    end = (x - stub, py)
                else:
                    c.line(x + w, py, x + w + stub, py, sw=1.4)
                    c.text(x + w + 4, py - 3, str(num), size=pinsize - 1, anchor="start", fill=numcol or C['grey'])
                    c.text(x + w - 6, py + 4, nm, size=pinsize, anchor="end")
                    end = (x + w + stub, py)
                pins[side + str(num)] = end; pins.setdefault(str(num), end); pins.setdefault(nm, end)
        else:
            p = pitch or w / (n + 1)
            x0 = x + (w - p * (n - 1)) / 2
            for i, pin in enumerate(lst):
                if pin is None: continue
                num, nm = pin; px = x0 + i * p
                if side == "T":
                    c.line(px, y - stub, px, y, sw=1.4)
                    c.text(px + 3, y - 4, str(num), size=pinsize - 1, fill=numcol or C['grey'])
                    c.text(px, y + 14, nm, size=pinsize, anchor="middle")
                    end = (px, y - stub)
                else:
                    c.line(px, y + h, px, y + h + stub, sw=1.4)
                    c.text(px + 3, y + h + 12, str(num), size=pinsize - 1, fill=numcol or C['grey'])
                    c.text(px, y + h - 6, nm, size=pinsize, anchor="middle")
                    end = (px, y + h + stub)
                pins[side + str(num)] = end; pins.setdefault(str(num), end); pins.setdefault(nm, end)
    place(left, "L"); place(right, "R"); place(top, "T"); place(bottom, "B")
    ty = y - 8
    if ref: c.text(x, ty, ref, size=12, weight="bold", fill=C['navy'])
    if name and namey == "top":
        c.text(x + w / 2, y + 20, name, size=namesize, anchor="middle", weight="bold", fill=C['navy'])
        if sub: c.text(x + w / 2, y + 35, sub, size=10.5, anchor="middle", fill=C['grey'])
        return pins
    if name:
        c.text(x + w / 2, y + h / 2 - (8 if sub else -4), name, size=namesize, anchor="middle", weight="bold", fill=C['navy'])
    if sub:
        c.text(x + w / 2, y + h / 2 + 10, sub, size=11, anchor="middle", fill=C['grey'])
    return pins

def connector(c, x, y, pins, ref=None, name=None, side="R", pitch=22, w=26, fill="#fffdf5"):
    """Vertical pin-header connector. pins = [(num, label)]; side = which side wires leave."""
    h = pitch * len(pins) + 8
    c.rect(x, y, w, h, fill=fill, stroke=C['ink'], sw=1.4, rx=2)
    out = {}
    for i, (num, lab) in enumerate(pins):
        py = y + 4 + pitch * (i + 0.5)
        c.text(x + w / 2, py + 4, str(num), size=11, anchor="middle", weight="bold")
        if side == "R":
            out[str(num)] = (x + w, py)
            if lab: c.text(x - 6, py + 4, lab, size=10.5, anchor="end", fill=C['grey'])
        else:
            out[str(num)] = (x, py)
            if lab: c.text(x + w + 6, py + 4, lab, size=10.5, anchor="start", fill=C['grey'])
    if ref: c.text(x + w / 2, y - 18, ref, size=11.5, anchor="middle", weight="bold", fill=C['navy'])
    if name: c.text(x + w / 2, y - 5, name, size=10.5, anchor="middle", fill=C['grey'])
    # pin-1 marker
    c.poly([(x - 1, y + 2), (x + 7, y + 2), (x - 1, y + 10)], closed=True, fill=C['warnline'], stroke=C['warnline'], sw=0.5)
    return out

def wire(c, pts, net="SIG", dots=(), arrow=None):
    c.poly(pts, net=net, arrow=arrow)
    for d in dots:
        c.dot(*d)
