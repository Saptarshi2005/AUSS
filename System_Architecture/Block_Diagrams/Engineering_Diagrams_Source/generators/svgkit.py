"""svgkit - minimal vector drawing kit for AUSS handbook figures.
Produces clean SVG (editable) and PNG (print, via cairosvg).
Units: user units; portrait figures ~900 wide, landscape ~1300 wide.
"""
import math, html, os
import cairosvg

FONT = "DejaVu Sans, Arial, Helvetica, sans-serif"
MONO = "DejaVu Sans Mono, Consolas, monospace"

# ---- palette (prints legibly in grayscale thanks to dash patterns) ----
C = dict(
    ink="#1b1f24", navy="#1f3a5f", grey="#6b7280", lgrey="#d1d5db", vlgrey="#f3f4f6",
    fill="#eef3f9", fill2="#f7f9fc", warn="#fdecea", warnline="#b42318", ok="#e8f5e9", okline="#2e7d32",
    exp="#fff4e5", expline="#c25e00", tbd="#f5f5f5", tbdline="#6b7280",
    vbat="#8b0000", v5="#d62728", v33="#c2185b", gnd="#111111", scl="#b8860b", sda="#2e7d32",
    tx="#1565c0", rx="#5e35b1", pwm="#e65100", ana="#455a64", eth="#00838f", usb="#6d4c41",
    teth="#7b1fa2", rf="#0d47a1", hyd="#00695c", oil="#a1887f", water="#e3f2fd", air="#ffffff",
)
# net styles: (colour, width, dasharray)
NET = dict(
    VBAT=(C['vbat'], 3.6, None), V5=(C['v5'], 1.8, None), V33=(C['v33'], 1.6, "10,3,2,3"),
    VACT=(C['vbat'], 2.4, "12,3"), GND=(C['gnd'], 1.4, None), SCL=(C['scl'], 1.8, "7,3"),
    SDA=(C['sda'], 1.8, None), TX=(C['tx'], 1.6, None), RX=(C['rx'], 1.6, "2.5,2.5"),
    PWM=(C['pwm'], 1.6, "9,3"), ANA=(C['ana'], 1.3, "4,3"), ETH=(C['eth'], 2.6, None),
    USB=(C['usb'], 2.0, "12,3,3,3"), TETH=(C['teth'], 2.2, None), SIG=(C['ink'], 1.3, None),
    DATA=(C['navy'], 1.6, None), TBD=(C['grey'], 1.3, "5,4"), RF=(C['rf'], 1.4, "1.5,3"),
    HYD=(C['hyd'], 3.0, None), PHASE=(C['grey'], 1.8, None),
)

def esc(s):
    return html.escape(str(s), quote=True)

class Canvas:
    def __init__(self, w, h, title=""):
        self.w, self.h = w, h
        self.el = []
        self.defs = []
        self.title = title
        self._mk = set()

    # ---------- low level ----------
    def add(self, s):
        self.el.append(s)

    def marker(self, color, kind="arrow"):
        mid = f"m_{kind}_{color.strip('#')}"
        if mid not in self._mk:
            self._mk.add(mid)
            if kind == "arrow":
                self.defs.append(f'<marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker>')
            elif kind == "open":
                self.defs.append(f'<marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10" fill="none" stroke="{color}" stroke-width="1.5"/></marker>')
        return mid

    def rect(self, x, y, w, h, fill="none", stroke=None, sw=1.2, rx=0, dash=None, opacity=None):
        stroke = stroke or C['ink']
        d = f' stroke-dasharray="{dash}"' if dash else ''
        o = f' fill-opacity="{opacity}"' if opacity is not None else ''
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{o} stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def circle(self, x, y, r, fill="none", stroke=None, sw=1.2, dash=None):
        stroke = stroke or C['ink']
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def ellipse(self, x, y, rx, ry, fill="none", stroke=None, sw=1.2, dash=None):
        stroke = stroke or C['ink']
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def path(self, d, fill="none", stroke=None, sw=1.2, dash=None, extra=""):
        stroke = stroke or C['ink']
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{ds} stroke-linejoin="round" {extra}/>')

    def poly(self, pts, stroke=None, sw=1.3, dash=None, arrow=None, fill="none", net=None, closed=False, arrowkind="arrow"):
        if net:
            stroke, sw, dash = NET[net]
        stroke = stroke or C['ink']
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        tag = "polygon" if closed else "polyline"
        ds = f' stroke-dasharray="{dash}"' if dash else ''
        mk = ''
        if arrow in ("end", "both"):
            mk += f' marker-end="url(#{self.marker(stroke, arrowkind)})"'
        if arrow in ("start", "both"):
            mk += f' marker-start="url(#{self.marker(stroke, arrowkind)})"'
        self.add(f'<{tag} points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{ds} stroke-linejoin="round" stroke-linecap="butt"{mk}/>')

    def line(self, x1, y1, x2, y2, **kw):
        self.poly([(x1, y1), (x2, y2)], **kw)

    def text(self, x, y, s, size=13, anchor="start", weight="normal", fill=None, italic=False, mono=False, lh=1.22, rot=None, valign="base"):
        fill = fill or C['ink']
        lines = str(s).split("\n")
        fam = MONO if mono else FONT
        st = ' font-style="italic"' if italic else ''
        if valign == "middle":
            y = y - (len(lines) - 1) * size * lh / 2 + size * 0.35
        elif valign == "top":
            y = y + size * 0.8
        tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ''
        out = []
        for i, ln in enumerate(lines):
            est = len(ln) * size * (0.62 if not mono else 0.61) * (1.06 if weight == 'bold' else 1)
            x0 = x - (est if anchor == 'end' else est / 2 if anchor == 'middle' else 0)
            if rot is None and (x0 < 2 or x0 + est > self.w - 2):
                print(f'  [overflow] {self.title[:30]!r}: {ln[:50]!r} x0={x0:.0f} x1={x0+est:.0f} w={self.w}')
            w = weight
            t = ln
            if t.startswith("**") and t.endswith("**") and len(t) > 4:
                w = "bold"; t = t[2:-2]
            out.append(f'<tspan x="{x:.1f}" y="{y + i*size*lh:.1f}" font-weight="{w}">{esc(t)}</tspan>')
        self.add(f'<text font-family="{fam}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{st}{tr}>{"".join(out)}</text>')

    # ---------- composite ----------
    def box(self, x, y, w, h, title=None, body=None, fill=None, stroke=None, sw=1.4, rx=4, dash=None,
            tsize=13.5, bsize=12, tcolor=None, align="middle", title_top=False):
        fill = fill if fill is not None else C['fill']
        self.rect(x, y, w, h, fill=fill, stroke=stroke or C['navy'], sw=sw, rx=rx, dash=dash)
        lines = []
        if title:
            lines.append(("t", title))
        if body:
            for b in str(body).split("\n"):
                lines.append(("b", b))
        if not lines:
            return
        tot = sum((tsize if k == "t" else bsize) * 1.22 * (len(v.split("\n")) if k == 't' else 1) for k, v in lines)
        cy = y + (h - tot) / 2 + (tsize if lines[0][0] == "t" else bsize) * 0.85 if not title_top else y + tsize + 4
        cx = x + w / 2 if align == "middle" else x + 8
        anchor = "middle" if align == "middle" else "start"
        def fit(t, s, bold=False):
            est = len(t) * s * 0.62 * (1.06 if bold else 1)
            return s if est <= w - 10 else max(8.5, s * (w - 10) / est)
        for k, v in lines:
            if k == "t":
                for tl in v.split("\n"):
                    self.text(cx, cy, tl, size=fit(tl, tsize, True), anchor=anchor, weight="bold", fill=tcolor or C['navy'])
                    cy += tsize * 1.22
            else:
                self.text(cx, cy, v, size=fit(v, bsize), anchor=anchor)
                cy += bsize * 1.22
        return dict(N=(x + w / 2, y), S=(x + w / 2, y + h), E=(x + w, y + h / 2), W=(x, y + h / 2))

    def status_box(self, x, y, w, h, title, body=None, status="ok", **kw):
        m = dict(ok=(C['fill'], C['navy'], None), conf=(C['fill'], C['navy'], None),
                 exp=(C['exp'], C['expline'], "7,4"), opt=(C['fill2'], C['grey'], "2.5,3"),
                 tbd=(C['tbd'], C['tbdline'], "5,4"), warn=(C['warn'], C['warnline'], None),
                 green=(C['ok'], C['okline'], None), ext=(C['vlgrey'], C['grey'], None))
        f, s, d = m[status]
        return self.box(x, y, w, h, title, body, fill=f, stroke=s, dash=d, **kw)

    def arrow(self, pts, net="DATA", arrow="end", label=None, lpos=None, lsize=11.5, lanchor="middle", stroke=None, sw=None, dash=None, lfill=None, lbg=True):
        st, w, d = NET[net]
        stroke = stroke or st; sw = sw or w
        if dash == "none":
            d = None
        elif dash:
            d = dash
        self.poly(pts, stroke=stroke, sw=sw, dash=d, arrow=arrow)
        if label:
            if lpos is None:
                (x1, y1), (x2, y2) = pts[len(pts) // 2 - 1], pts[len(pts) // 2]
                lpos = ((x1 + x2) / 2, (y1 + y2) / 2 - 5)
            if lbg:
                n = max(len(t) for t in label.split("\n")); nl = len(label.split("\n"))
                bw = n * lsize * 0.58 + 6; bh = nl * lsize * 1.22 + 2
                bx = lpos[0] - bw / 2 if lanchor == "middle" else (lpos[0] - 3 if lanchor == "start" else lpos[0] - bw + 3)
                self.rect(bx, lpos[1] - lsize * 0.95, bw, bh, fill="#ffffff", stroke="none", sw=0)
            self.text(lpos[0], lpos[1], label, size=lsize, anchor=lanchor, fill=lfill or C['ink'])

    def dot(self, x, y, r=3.2, color=None):
        self.circle(x, y, r, fill=color or C['ink'], stroke=color or C['ink'], sw=0.5)

    def hop(self, x, y, vertical_wire=True, net="SIG", r=5):
        """Draw a crossing hop for a horizontal wire crossing a vertical one at (x,y)."""
        st, w, d = NET[net]
        self.rect(x - r - 1, y - 2.5, 2 * r + 2, 5, fill="#ffffff", stroke="none", sw=0)
        self.path(f"M{x-r},{y} A{r},{r} 0 0 1 {x+r},{y}", stroke=st, sw=w, dash=d)

    def nc(self, x, y, s=5, color=None):
        col = color or C['warnline']
        self.line(x - s, y - s, x + s, y + s, stroke=col, sw=1.6)
        self.line(x - s, y + s, x + s, y - s, stroke=col, sw=1.6)

    def gnd(self, x, y, color=None, kind="earth"):
        col = color or C['gnd']
        self.line(x, y, x, y + 7, stroke=col, sw=1.4)
        if kind == "earth":
            self.line(x - 9, y + 7, x + 9, y + 7, stroke=col, sw=1.6)
            self.line(x - 6, y + 11, x + 6, y + 11, stroke=col, sw=1.4)
            self.line(x - 3, y + 15, x + 3, y + 15, stroke=col, sw=1.2)
        else:  # signal ground triangle
            self.poly([(x - 8, y + 7), (x + 8, y + 7), (x, y + 15)], stroke=col, sw=1.3, closed=True)

    def supply(self, x, y, label, color=None, up=True):
        col = color or C['v5']
        self.line(x, y, x, y - 8 if up else y + 8, stroke=col, sw=1.6)
        yy = y - 8 if up else y + 8
        self.line(x - 9, yy, x + 9, yy, stroke=col, sw=2)
        self.text(x, yy - 5 if up else yy + 15, label, size=11.5, anchor="middle", fill=col, weight="bold")

    def offsheet(self, x, y, label, direction="right", color=None, size=11.5):
        col = color or C['navy']
        w = len(label) * size * 0.6 + 18; h = 18
        if direction == "right":
            pts = [(x, y - h / 2), (x + w - 9, y - h / 2), (x + w, y), (x + w - 9, y + h / 2), (x, y + h / 2)]
            tx = x + 5
        else:
            pts = [(x, y - h / 2), (x - w + 9, y - h / 2), (x - w, y), (x - w + 9, y + h / 2), (x, y + h / 2)]
            tx = x - w + 12
        self.poly(pts, stroke=col, sw=1.3, closed=True, fill="#fff8e1")
        self.text(tx, y + size * 0.36, label, size=size, weight="bold", fill=col)

    def netlabel(self, x, y, label, color=None, size=11, anchor="start"):
        self.text(x, y - 3, label, size=size, anchor=anchor, fill=color or C['ink'], weight="bold")

    def tag(self, x, y, label, fill="#ffffff", stroke=None, size=11, color=None, anchor="middle"):
        w = len(label) * size * 0.6 + 10
        bx = x - w / 2 if anchor == "middle" else (x if anchor == "start" else x - w)
        self.rect(bx, y - size * 0.95, w, size * 1.45, fill=fill, stroke=stroke or C['grey'], sw=0.9, rx=3)
        self.text(bx + w / 2, y, label, size=size, anchor="middle", fill=color or C['ink'])

    def badge(self, x, y, label, status):
        col = dict(CONFIRMED=C['okline'], CONDITIONAL="#8a6d00", EXPERIMENTAL=C['expline'], VERIFY=C['warnline'],
                   TBD=C['grey'], OPTIONAL=C['grey'], RECOMMENDED=C['navy'], NOT_SUPPORTED=C['warnline'],
                   SPECIFIED=C['navy'], SUPERSEDED=C['grey'], DOCUMENTED=C['okline'], REQUIREMENT=C['expline'])[status]
        w = len(label) * 10.5 * 0.62 + 10
        self.rect(x, y - 10, w, 14, fill="#ffffff", stroke=col, sw=1.1, rx=7)
        self.text(x + w / 2, y + 1, label, size=10.5, anchor="middle", fill=col, weight="bold")
        return w

    def legend(self, x, y, items, title="LEGEND", cols=1, colw=250, size=11.5, rowh=18, box=True):
        rows = math.ceil(len(items) / cols)
        if box:
            self.rect(x, y, cols * colw + 12, rows * rowh + 30, fill="#ffffff", stroke=C['grey'], sw=0.9, rx=3)
        self.text(x + 8, y + 16, title, size=11.5, weight="bold", fill=C['navy'])
        for i, it in enumerate(items):
            cx = x + 8 + (i // rows) * colw
            cy = y + 32 + (i % rows) * rowh
            kind, spec, lab = it
            if kind == "net":
                st, w, d = NET[spec]
                self.line(cx, cy - 4, cx + 38, cy - 4, stroke=st, sw=w, dash=d)
            elif kind == "box":
                f, s, d = spec
                self.rect(cx + 2, cy - 11, 34, 13, fill=f, stroke=s, sw=1.2, dash=d, rx=2)
            elif kind == "arrow":
                st, w, d = NET[spec]
                self.line(cx, cy - 4, cx + 38, cy - 4, stroke=st, sw=w, dash=d, arrow="end")
            elif kind == "sym":
                spec(self, cx + 19, cy - 4)
            self.text(cx + 46, cy, lab, size=size)

    def frame(self, title, sheet=None, fig=None, margin=6, tb=True, rev="Rev 8.0"):
        self.rect(margin, margin, self.w - 2 * margin, self.h - 2 * margin, stroke=C['navy'], sw=1.4)
        if title:
            self.text(margin + 12, margin + 22, title, size=14.5, weight="bold", fill=C['navy'])
        if tb:
            bw, bh = 360, 40
            x0, y0 = self.w - margin - bw, self.h - margin - bh
            self.rect(x0, y0, bw, bh, fill="#ffffff", stroke=C['navy'], sw=1.2)
            self.line(x0, y0 + 20, x0 + bw, y0 + 20, stroke=C['navy'], sw=0.8)
            self.line(x0 + 230, y0, x0 + 230, y0 + bh, stroke=C['navy'], sw=0.8)
            self.text(x0 + 8, y0 + 14.5, "AUSS Master Eng. Handbook", size=11, weight="bold", fill=C['navy'])
            self.text(x0 + 8, y0 + 34.5, f"AUSS-MERH-001 · {rev}", size=10.5)
            self.text(x0 + 238, y0 + 14.5, fig or "", size=11, weight="bold", fill=C['navy'])
            self.text(x0 + 238, y0 + 34.5, sheet or "Sheet 1 of 1", size=10.5)

    def note(self, x, y, lines, size=11, title=None, w=None, fill="#ffffff", stroke=None):
        ls = lines if isinstance(lines, list) else lines.split("\n")
        if w:
            import textwrap as _tw
            maxc = int((w - 16) / (size * 0.60))
            out = []
            for l in ls:
                if len(l) <= maxc: out.append(l); continue
                ind = len(l) - len(l.lstrip(' •'))
                out += _tw.wrap(l, maxc, subsequent_indent=' ' * max(ind, 2)) or ['']
            ls = out
        n = max(len(l) for l in ls + ([title] if title else []))
        w = w or n * size * 0.56 + 18
        h = (len(ls) + (1 if title else 0)) * size * 1.3 + 12
        self.rect(x, y, w, h, fill=fill, stroke=stroke or C['grey'], sw=0.9, rx=3)
        yy = y + size + 5
        if title:
            self.text(x + 8, yy, title, size=size, weight="bold", fill=C['navy']); yy += size * 1.3
        for l in ls:
            self.text(x + 8, yy, l, size=size); yy += size * 1.3
        return h

    # ---------- output ----------
    def svg(self):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}">\n<title>{esc(self.title)}</title>\n'
                f'<rect x="0" y="0" width="{self.w}" height="{self.h}" fill="#ffffff"/>\n'
                f'<defs>{"".join(self.defs)}</defs>\n')
        return head + "\n".join(self.el) + "\n</svg>\n"

    def save(self, path_noext, png_width_px=2400):
        os.makedirs(os.path.dirname(path_noext), exist_ok=True)
        s = self.svg()
        with open(path_noext + ".svg", "w", encoding="utf-8") as f:
            f.write(s)
        cairosvg.svg2png(bytestring=s.encode("utf-8"), write_to=path_noext + ".png", output_width=png_width_px)
        return path_noext

def vwire(c, x, y1, y2, net="SIG", hops=(), r=5):
    """Vertical wire from y1 to y2 with semicircular hops (bulging right) at the given y values."""
    st, w, d = NET[net]
    ys = sorted([y1, y2]); hs = sorted(h for h in hops if ys[0] < h < ys[1])
    parts = f"M{x},{ys[0]} "
    for h in hs:
        parts += f"L{x},{h - r} A{r},{r} 0 0 1 {x},{h + r} "
    parts += f"L{x},{ys[1]}"
    c.path(parts, stroke=st, sw=w, dash=d)

def hwire(c, y, x1, x2, net="SIG", hops=(), r=5):
    st, w, d = NET[net]
    xs = sorted([x1, x2]); hs = sorted(h for h in hops if xs[0] < h < xs[1])
    parts = f"M{xs[0]},{y} "
    for h in hs:
        parts += f"L{h - r},{y} A{r},{r} 0 0 1 {h + r},{y} "
    parts += f"L{xs[1]},{y}"
    c.path(parts, stroke=st, sw=w, dash=d)

def sgnd(c, x, y, label="SGND", color=None):
    col = color or C['gnd']
    c.line(x, y, x, y + 6, stroke=col, sw=1.4)
    c.poly([(x - 8, y + 6), (x + 8, y + 6), (x, y + 14)], closed=True, stroke=col, sw=1.3, fill="#ffffff")
    if label: c.text(x, y + 26, label, 9.5, "middle", fill=col)
