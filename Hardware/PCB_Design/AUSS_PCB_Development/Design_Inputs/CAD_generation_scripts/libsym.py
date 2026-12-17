import copy, os
from sexp import parse, find, find1, Sym
LIBDIR="/usr/share/kicad/symbols"
_cache={}
def load_lib(lib, path=None):
    if lib in _cache: return _cache[lib]
    p = path or os.path.join(LIBDIR, lib+".kicad_sym")
    t = parse(open(p).read())[0]
    syms={x[1]:x for x in find(t,'symbol')}
    _cache[lib]=syms; return syms
def flat_symbol(lib, name, path=None):
    """Return flattened symbol s-expr (with derived 'extends' resolved), named lib:name"""
    syms=load_lib(lib, path)
    s=copy.deepcopy(syms[name])
    ext=find1(s,'extends')
    if ext:
        parent=flat_symbol(lib, ext[1], path)
        # start from parent, override properties
        props={p[1]:p for p in find(s,'property')}
        out=[Sym('symbol'), name]
        for x in parent[2:]:
            if isinstance(x,list) and x and x[0]=='property' and x[1] in props:
                out.append(props.pop(x[1]))
            elif isinstance(x,list) and x and x[0]=='symbol':
                # rename sub-units
                y=copy.deepcopy(x); y[1]=y[1].replace(parent[1],name,1); out.append(y)
            else:
                out.append(copy.deepcopy(x))
        for p in props.values(): out.append(p)
        s=out
    return s
def pins(sym):
    """list of dict(number,name,type,x,y,angle,length,hidden,unit)"""
    res=[]
    for sub in find(sym,'symbol'):
        unit=int(sub[1].split('_')[-2])
        for p in find(sub,'pin'):
            at=find1(p,'at'); ln=find1(p,'length')
            nm=find1(p,'name'); nu=find1(p,'number')
            hidden = Sym('hide') in p
            res.append(dict(number=nu[1],name=nm[1],type=str(p[1]),x=float(at[1]),y=float(at[2]),angle=int(float(at[3])) if len(at)>3 else 0,length=float(ln[1]),hidden=hidden,unit=unit))
    return res
def prop(sym,key):
    for p in find(sym,'property'):
        if p[1]==key: return p[2]
