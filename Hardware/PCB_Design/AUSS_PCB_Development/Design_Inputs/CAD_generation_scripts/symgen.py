from sexp import Sym as S
def eff(size=1.27, hide=False, justify=None):
    e=[S('effects'),[S('font'),[S('size'),size,size]]]
    if justify: e.append([S('justify')]+[S(j) for j in justify.split()])
    if hide: e.append(S('hide'))
    return e
def prop(k,v,x=0.0,y=0.0,hide=False,justify=None):
    return [S('property'),k,v,[S('at'),x,y,0],eff(hide=hide,justify=justify)]
def pin(typ,x,y,ang,name,num,hidden=False,length=2.54):
    p=[S('pin'),S(typ),S('line'),[S('at'),x,y,ang],[S('length'),length]]
    if hidden: p.append(S('hide'))
    p+= [[S('name'),name,eff()],[S('number'),num,eff()]]
    return p
def make_ic(name, ref, fp, ds, desc, left, right, bottom=(), top=(), width=15.24, kw=""):
    """left/right: list of (num,name,type) or None for gap. Returns symbol s-expr named `name`."""
    n=max(len(left),len(right))
    h=(n+1)*2.54
    top_y=round((n-1)/2*2.54/2.54)*2.54 if n else 0
    # y coords from top
    ys=[top_y-i*2.54 for i in range(n)]
    x0=-width/2; x1=width/2
    yt=ys[0]+2.54 if n else 2.54; yb=ys[-1]-2.54 if n else -2.54
    pins=[]
    for i,p in enumerate(left):
        if p: pins.append(pin(p[2],x0-2.54,ys[i],0,p[1],p[0],hidden=len(p)>3 and p[3]))
    for i,p in enumerate(right):
        if p: pins.append(pin(p[2],x1+2.54,ys[i],180,p[1],p[0],hidden=len(p)>3 and p[3]))
    nb=len(bottom)
    for i,p in enumerate(bottom):
        if p:
            x=round(((i-(nb-1)/2)*5.08)/1.27)*1.27
            pins.append(pin(p[2],x,yb-2.54,90,p[1],p[0],hidden=len(p)>3 and p[3]))
    nt=len(top)
    for i,p in enumerate(top):
        if p:
            x=round(((i-(nt-1)/2)*2.54)/1.27)*1.27
            pins.append(pin(p[2],x,yt+2.54,270,p[1],p[0],hidden=len(p)>3 and p[3]))
    body=[S('symbol'),name+"_0_1",[S('rectangle'),[S('start'),x0,yt],[S('end'),x1,yb],[S('stroke'),[S('width'),0.254],[S('type'),S('default')]],[S('fill'),[S('type'),S('background')]]]]
    sym=[S('symbol'),name,[S('pin_names'),[S('offset'),1.016]],[S('in_bom'),S('yes')],[S('on_board'),S('yes')],
         prop("Reference",ref,x0,yt+1.27,justify="left bottom"),prop("Value",name,x0,yb-1.27,justify="left top"),
         prop("Footprint",fp,0,0,hide=True),prop("Datasheet",ds,0,0,hide=True),
         prop("ki_keywords",kw,0,0,hide=True),prop("ki_description",desc,0,0,hide=True),
         body,[S('symbol'),name+"_1_1"]+pins]
    return sym
