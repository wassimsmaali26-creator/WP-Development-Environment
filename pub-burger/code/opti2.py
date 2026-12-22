# mesure les ingredients qui se traversent, sans rendu
import sys,os
full=open('film3.py').read();exec(full[:full.index("# ---------- cuisine")]);J=1.35
i=full.index("def pose(t):");body=full[i:full.index("    for i,o in enumerate(FS):",i)];exec(body)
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

from mathutils import Euler
import random as R_,itertools
def tree(k):
    V=[];F=[]
    for o,v,f in MS[k]:
        m=o.matrix_world;b=len(V);V+=[m@x for x in v];F+=[[b+i for i in p] for p in f]
    return BVHTree.FromPolygons(V,F)
TS_=[5.1,5.6,6.35,7.0,7.6,8.3,9.0,9.7,10.3,11.0,11.7,12.35,17.4]

MV=('to1','to0','on1','on0');ST={}
for t in TS_:
    pose(t);bpy.context.view_layer.update()
    ST[t]=({k:tree(k) for k in KS},{k:(PC[k].location.copy(),PC[k].rotation_euler.copy(),[(PC[k].matrix_world.inverted()@o.matrix_world,v,f) for o,v,f in MS[k]]) for k in MV})
def rt(k,t,c):
    l,r,ms=ST[t][1][k];V=[];F=[];M=Matrix.Translation(l+Vector(c[:3]))@Euler((r[0]+c[3],r[1]+c[4],r[2])).to_matrix().to_4x4()
    for L_,v,f in ms:m=M@L_;b=len(V);V+=[m@x for x in v];F+=[[b+i for i in p] for p in f]
    return BVHTree.FromPolygons(V,F)
def cost(k,c,TT_,ign=()):
    n={}
    for t in TT_:
        a=rt(k,t,c)
        for q,b in ST[t][0].items():
            if q==k or q in ign:continue
            m=len(a.overlap(b))
            if m:n[q]=n.get(q,0)+m
    return n
def note(n,c):return sum(v*(.5 if q[:2]=='le' else 2) for q,v in n.items())+40*(abs(c[0])+abs(c[1])+abs(c[2]))+12*(abs(c[3])+abs(c[4]))
import time as tm;R_.seed(4)
for k in MV:
    ign=('on0','on1') if k[:2]=='to' else (('on0',) if k=='on1' else ());TT_=TS_ if k[:2]=='on' else TS_[::3]
    z=(0,)*5;best=(note(cost(k,z,TT_,ign),z),z);q=tm.time();s=1.0;n=0
    lim=(.30,.2,.2,.25,.25) if k[:2]=='to' else (.4,.35,.5,.5,.4)
    while tm.time()-q<15:
        n+=1;s=max(.1,s*.985);c=tuple(max(-l,min(l,best[1][i]+R_.gauss(0,l*.5*s))) for i,l in enumerate(lim));v=note(cost(k,c,TT_,ign),c)
        if v<best[0]:best=(v,c)
    print(k,n,'MEILLEUR %.1f'%best[0],[round(x,3) for x in best[1]],cost(k,best[1],TS_,ign),flush=True)
    for t in TS_:ST[t][0][k]=rt(k,t,best[1])
