# mesure les ingredients qui se traversent, sans rendu
import sys,os
full=open('film3.py').read();exec(full[:full.index("# ---------- cuisine")]);J=1.35
i=full.index("ECART={");body=full[i:full.index("    for i,o in enumerate(FS):",i)];exec(body)
print('PRET',flush=True)
from mathutils.bvhtree import BVHTree
KS=[k for k in PC if k[:2] in('on','to','pi','le','ch','pa','bo') or k=='top']
def meshes(g):
    r=[];st=[g]
    while st:
        o=st.pop();st+=list(o.children)
        if o.type=='MESH' and o not in FS and not any(o is s for s in SO):r.append(o)
    return r
MS={k:[(o,[v.co.copy() for v in o.data.vertices],[list(p.vertices) for p in o.data.polygons]) for o in meshes(PC[k])] for k in KS}
def test(t):
    pose(t);bpy.context.view_layer.update();B={}
    for k,l in MS.items():
        V=[];F=[]
        for o,v,f in l:
            m=o.matrix_world;b=len(V);V+=[m@x for x in v];F+=[[b+i for i in p] for p in f]
        B[k]=BVHTree.FromPolygons(V,F)
    R={}
    for i,a in enumerate(KS):
        for b in KS[i+1:]:
            n=len(B[a].overlap(B[b]))
            if n:R[a+'-'+b]=n
    return R
for t in [float(x) for x in os.environ['TT'].split(',')]:print('T %.2f'%t,test(t),flush=True)
