import pcbnew
def crt_bbox(fp):
    xs=[];ys=[]
    for g in fp.GraphicalItems():
        if g.GetLayer() in (pcbnew.F_CrtYd, pcbnew.B_CrtYd):
            bb=g.GetBoundingBox(); xs+=[bb.GetX(),bb.GetRight()]; ys+=[bb.GetY(),bb.GetBottom()]
    if not xs:
        bb=fp.GetBoundingBox(False,False); xs=[bb.GetX(),bb.GetRight()]; ys=[bb.GetY(),bb.GetBottom()]
    return min(xs)/1e6,min(ys)/1e6,max(xs)/1e6,max(ys)/1e6
