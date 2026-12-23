import sys,os,math
full=open('film3.py').read();exec(full[:full.index("# ---------- cuisine")]);J=1.35
i=full.index("ECART={");exec(full[i:full.index("    for i,o in enumerate(FS):",i)]);exec(open('vol.py').read())
from mathutils.bvhtree import BVHTree
KS=list(PC)
def meshes(g):
    r=[];st=[g]
    while st:
        o=st.pop();st+=list(o.children)
        if o.type=='MESH' and not any(o is s for s in SO):r.append(o)
    return r
MS={k:[(o,[v.co.copy() for v in o.data.vertices],[list(p.vertices) for p in o.data.polygons]) for o in meshes(PC[k])] for k in KS}
print('OBJ',{k:[round(max((v.length for v in l[0][1]),default=0),2)] for k,l in MS.items() if l})
for n in range(20,126,6):
    x=n/24;pose(tobj(x));vobj(x);bpy.context.view_layer.update();p,l,f,a,r,fo=vcam(x);D=[];B={}
    for k,L_ in MS.items():
        V=[];F=[]
        for o,v,fc in L_:
            m=o.matrix_world;b=len(V);V+=[m@c for c in v];F+=[[b+i for i in q] for q in fc]
        B[k]=BVHTree.FromPolygons(V,F);D.append((round(B[k].find_nearest(p)[3],2),k))
    D.sort();H=[a+'-'+b for i,a in enumerate(KS) for b in KS[i+1:] if a+'-'+b not in('patty-ch1','le0-le1') and B[a].overlap(B[b])];print('V %3d x%.2f'%(n,x),[round(c,2) for c in p],D[:3],H,flush=True)
