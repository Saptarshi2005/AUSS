from svgkit import C, NET

def seq(c, actors, y0, y1, msgs, dy=34, start=None, boxw=150):
    """actors: list of (key, label, x). msgs: list of (from, to, label, kind) kind in solid/dash/self/note/ret"""
    X = {}
    for k, lab, x in actors:
        X[k] = x
        c.box(x - boxw / 2, y0, boxw, 44, lab, None, tsize=11.5)
        c.line(x, y0 + 44, x, y1, stroke=C['grey'], sw=1, dash="5,4")
    y = start or (y0 + 70)
    for m in msgs:
        a, b, lab, kind = (m + (None,))[:4] if len(m) == 3 else m
        if kind == "note":
            x = X[a]
            w = len(lab) * 10 * 0.6 + 14
            c.rect(x - w / 2, y - 14, w, 22, fill="#fff8e1", stroke=C['scl'], sw=0.9, rx=3)
            c.text(x, y + 2, lab, 10, "middle")
            y += dy * 0.85; continue
        if kind == "band":
            c.rect(40, y - 16, c.w - 80, 24, fill="#f3f4f6", stroke="none")
            c.text(48, y + 1, lab, 10.5, weight="bold", fill=C['navy']); y += dy * 0.85; continue
        xa, xb = X[a], X[b]
        col = {"solid": C['navy'], "dash": C['grey'], "ret": C['grey'], "warn": C['warnline'], "ok": C['okline'], "exp": C['expline'], "rf": C['rf']}.get(kind or "solid", C['navy'])
        d = "6,4" if kind in ("dash", "ret", "exp") else ("2,3" if kind == "rf" else None)
        if xa == xb:
            c.poly([(xa, y - 6), (xa + 40, y - 6), (xa + 40, y + 8), (xa + 4, y + 8)], stroke=col, sw=1.4, dash=d, arrow="end")
            c.text(xa + 46, y + 4, lab, 10.5, fill=col)
        else:
            c.line(xa, y, xb, y, stroke=col, sw=1.5, dash=d, arrow="end")
            c.text((xa + xb) / 2, y - 5, lab, 10.5, "middle", fill=col)
        y += dy
    return y

def state(c, x, y, w, h, name, body=None, kind="ok"):
    st = {"ok": (C['fill'], C['navy'], None), "warn": (C['warn'], C['warnline'], None), "exp": (C['exp'], C['expline'], "7,4"),
          "green": (C['ok'], C['okline'], None), "tbd": (C['tbd'], C['tbdline'], "5,4")}[kind]
    c.rect(x, y, w, h, fill=st[0], stroke=st[1], sw=1.8, rx=14, dash=st[2])
    c.text(x + w / 2, y + (h / 2 + 5 if not body else 22), name, 12.5, "middle", "bold", st[1])
    if body:
        for i, ln in enumerate(body.split("\n")):
            c.text(x + w / 2, y + 40 + i * 14, ln, 10.5, "middle")
    return dict(N=(x + w / 2, y), S=(x + w / 2, y + h), E=(x + w, y + h / 2), W=(x, y + h / 2))

def diamond(c, x, y, w, h, text, size=10.5):
    c.poly([(x, y - h / 2), (x + w / 2, y), (x, y + h / 2), (x - w / 2, y)], closed=True, fill="#ffffff", stroke=C['navy'], sw=1.4)
    for i, ln in enumerate(text.split("\n")):
        c.text(x, y + 4 - (len(text.split("\n")) - 1) * 6 + i * 12, ln, size, "middle")
