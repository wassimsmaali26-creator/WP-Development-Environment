import sys,os,math,json
sys.argv=['x','--','img','1']
full=open('film3.py').read();exec(full[:full.index("# ---------- cuisine")]);J=1.35
i=full.index("ECART={");exec(full[i:full.index("    for i,o in enumerate(FS):",i)]);exec(open('vol.py').read())
KS=list(PC)
def meshes(g):
    r=[];st=[g]
    while st:
        o=st.pop();st+=list(o.children)
        if o.type=='MESH' and not any(o is s for s in SO):r.append(o)
    return r
MS={k:[(o,np.array([v.co[:] for v in o.data.vertices])[::max(1,len(o.data.vertices)//1500)]) for o in meshes(PC[k])] for k in KS}
R={k:[] for k in KS}
for n in range(150):
    x=n/24;pose(tobj(x));vobj(x);bpy.context.view_layer.update();p,l,f,a,r,fo=vcam(x);p=np.array(p);d=np.array(l)-p;d/=np.linalg.norm(d);rt=np.cross(d,[0,0,1]);rt/=np.linalg.norm(rt)
    for k,L_ in MS.items():
        P=np.concatenate([v@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3] for o,v in L_])-p;D=np.linalg.norm(P,axis=1);i=D.argmin();c=P.mean(0);R[k].append([float(D[i]),float(P[i]@rt/D[i]),float(P[i]@d/D[i]),float(c@rt/np.linalg.norm(c)),float(c@d/np.linalg.norm(c))])
json.dump(R,open('vpass.json','w'))
