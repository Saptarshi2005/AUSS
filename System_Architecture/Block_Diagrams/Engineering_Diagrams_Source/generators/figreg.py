import os, json, sys
sys.path.insert(0, '/home/claude/build')
from svgkit import Canvas, C, NET
import symbols as S

OUT = '/home/claude/build/figs'
REG = {}

def fig(num, slug, title, land=False):
    def deco(fn):
        REG[num] = dict(num=num, slug=slug, title=title, land=land, fn=fn)
        return fn
    return deco

def render(nums=None):
    man = {}
    mpath = os.path.join(OUT, 'manifest.json')
    if os.path.exists(mpath):
        man = json.load(open(mpath))
    for num, r in REG.items():
        if nums and num not in nums:
            continue
        c = r['fn']()
        ch = int(num.split('.')[0]) if num[0].isdigit() else num.split('.')[0]
        sub = f"ch{ch:02d}" if isinstance(ch, int) else f"app{ch}"
        base = os.path.join(OUT, sub, f"Fig_{num.replace('.', '-')}_{r['slug']}")
        px = 3300 if r['land'] else 2400
        c.title = f"Figure {num} — {r['title']}"
        c.save(base, png_width_px=px)
        man[num] = dict(png=base + '.png', svg=base + '.svg', title=r['title'], land=r['land'], w=c.w, h=c.h)
        print('rendered', num, r['slug'], f"{c.w}x{c.h}")
    json.dump(man, open(mpath, 'w'), indent=1)

LEG_STATUS = [("box", (C['fill'], C['navy'], None), "Documented / CONFIRMED"),
              ("box", (C['exp'], C['expline'], "7,4"), "EXPERIMENTAL"),
              ("box", (C['fill2'], C['grey'], "2.5,3"), "OPTIONAL / RECOMMENDED"),
              ("box", (C['tbd'], C['tbdline'], "5,4"), "TBD / VERIFY (not specified)")]
