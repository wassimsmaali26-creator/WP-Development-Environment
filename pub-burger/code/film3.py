import sys,os,time;sys.path.insert(0,os.getcwd())
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from lib import *
from mathutils import Matrix,Euler
A=sys.argv[sys.argv.index('--')+1:];S=C();rnd=random.Random(7);NAME='MAISON CROC'
cl=lambda x,a=0,b=1:min(b,max(a,x));sg=lambda t,a,b:cl((t-a)/(b-a));lp=lambda a,b,u:a+(b-a)*u
sm=lambda x:x*x*x*(x*(6*x-15)+10);o3=lambda x:1-(1-x)**3;i2=lambda x:x*x
ANIM=[];SMOKE=[]
def nodes(m):return m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def bump(m,scale,strength,dist=.01,kind='ShaderNodeTexNoise',coord='Object'):
    n,l,p=nodes(m);t=n.new(kind);t.inputs['Scale'].default_value=scale
    if kind=='ShaderNodeTexNoise':t.inputs['Detail'].default_value=8
    c=n.new('ShaderNodeTexCoord');l.new(c.outputs[coord],t.inputs['Vector']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=dist;l.new(t.outputs[0],b.inputs['Height']);l.new(b.outputs[0],p.inputs['Normal']);return t
def ramp(m,src,stops,sock='Base Color'):
    n,l,p=nodes(m);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(stops):e.new(.5)
    for q,(x,c) in zip(e,stops):q.position=x;q.color=(*c,1)
    l.new(src.outputs[0],r.inputs[0]);l.new(r.outputs[0],p.inputs[sock]);return r
# ---------- viande hachee : vraie geometrie
def patty(R,H,name,seed=0,gr=6.5,am=1,M=150):
    V=[];F=[];ix={};CV=[]
    def vid(p):
        k=(round(p[0]*M*2),round(p[1]*M*2),round(p[2]*M*2))
        if k not in ix:ix[k]=len(V);V.append(Vector(p))
        return ix[k]
    for ax in range(3):
        for sg_ in(-1,1):
            for a in range(M):
                for b in range(M):
                    q=[]
                    for da,db in((0,0),(1,0),(1,1),(0,1)):
                        p=[0,0,0];p[ax]=sg_*.5;p[(ax+1)%3]=(a+da)/M-.5;p[(ax+2)%3]=(b+db)/M-.5;q.append(vid(p))
                    F.append(q if sg_>0 else q[::-1])
    out=[];so=Vector((seed*9.1,seed*3.7,seed))
    for p in V:
        t=Vector([math.tan(c*math.pi/2) for c in p]).normalized();rh=math.hypot(t.x,t.y);an=math.atan2(t.y,t.x);ed=1+.045*noise.noise(Vector((math.cos(an)*1.7+seed,math.sin(an)*1.7,3)))+.018*noise.noise(Vector((math.cos(an)*6+seed,math.sin(an)*6,1)))
        # superellipse : dessus plat, bord rond
        k=(rh**3.4+abs(t.z)**3.4)**(-1/3.4) if True else 1;b=Vector((t.x*k*R*ed,t.y*k*R*ed,t.z*k*H));n=Vector((t.x*k**1*(rh**2.4),t.y*k*(rh**2.4),(1 if t.z>0 else -1)*abs(t.z)**2.4*R/H*.55)).normalized()
        q=b*(5.2/R)+so;w=q+.42*Vector((noise.noise(q*1.3),noise.noise(q*1.3+Vector((7,1,3))),noise.noise(q*1.3+Vector((2,9,5)))))
        c=noise.voronoi(w*Vector((1.05,1.05,1.05)).x)[0];c2=noise.voronoi(w*2.3+Vector((3,3,3)))[0]
        cr=min(1,(c[1]-c[0])*1.5)**.7;c3=min(1,(c2[1]-c2[0])*1.6)**.8;low=noise.fractal(w*.55,1,2,3);fine=noise.fractal(w*4.2,.9,2.1,4);hole=max(0,noise.noise(w*.9+Vector((11,4,8)))-.22)
        mask=.5+.5*noise.noise(w*.7+Vector((5,5,5)))
        c4=noise.voronoi(w*5.2+Vector((1,8,2)))[0];g4=min(1,(c4[1]-c4[0])*1.7);d=.028*low+.026*(cr-.6)*(.45+.75*mask)+.021*(c3-.6)*(1.25-mask*.6)+.013*(g4-.6)+.013*fine-.10*hole
        out.append(b+n*d*R*am);CV.append(cl(.55+d*am*11))
    me=bpy.data.meshes.new(name);me.from_pydata(out,[],F);at=me.attributes.new('cav','FLOAT','POINT');at.data.foreach_set('value',CV)
    for q in me.polygons:q.use_smooth=True
    return obj(name,me,MEAT)
MEAT=pb('meat',(.1,.03,.012),.42,Specular_IOR_Level=.5,Coat_Weight=.6,Coat_Roughness=.13,Coat_IOR=1.45,Subsurface_Weight=.06,Subsurface_Scale=.03)
def meatmat():
    n,l,p=nodes(MEAT);at=n.new('ShaderNodeAttribute');at.attribute_name='cav';tc=n.new('ShaderNodeTexCoord')
    def nz(sc,det=6,ro=.6):
        q=n.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=sc;q.inputs['Detail'].default_value=det;q.inputs['Roughness'].default_value=ro;l.new(tc.outputs['Object'],q.inputs['Vector']);return q
    def rp(src,st):
        q=n.new('ShaderNodeValToRGB');e=q.color_ramp.elements;e[0].position,e[0].color=st[0][0],(*st[0][1],1);e[1].position,e[1].color=st[-1][0],(*st[-1][1],1)
        for a,c in st[1:-1]:k=e.new(a);k.color=(*c,1)
        l.new(src,q.inputs[0]);return q
    def mx(f,a,b,mode='MIX'):
        q=n.new('ShaderNodeMix');q.data_type='RGBA';q.blend_type=mode
        if hasattr(f,'links') or not isinstance(f,(int,float)):l.new(f,q.inputs[0])
        else:q.inputs[0].default_value=f
        l.new(a,q.inputs[6]);l.new(b,q.inputs[7]);return q
    fl=nz(26,8,.68);m1=n.new('ShaderNodeMath');m1.operation='MULTIPLY_ADD';m1.inputs[1].default_value=.55;l.new(fl.outputs[0],m1.inputs[0]);l.new(at.outputs['Fac'],m1.inputs[2]);m2=n.new('ShaderNodeMath');m2.operation='SUBTRACT';m2.inputs[1].default_value=.28;l.new(m1.outputs[0],m2.inputs[0])
    chair=rp(m2.outputs[0],[(.08,(.016,.006,.003)),(.28,(.080,.029,.013)),(.50,(.185,.078,.038)),(.72,(.290,.140,.074)),(.95,(.150,.062,.030))])
    croute=rp(m2.outputs[0],[(.10,(.010,.004,.002)),(.45,(.055,.020,.009)),(.80,(.125,.050,.022)),(1,(.030,.011,.005))])
    zone=rp(nz(2.6,5,.6).outputs[0],[(.40,(0,0,0)),(.60,(1,1,1))]);c=mx(zone.outputs[0],chair.outputs[0],croute.outputs[0]);l.new(c.outputs[2],p.inputs['Base Color'])
    g=n.new('ShaderNodeMapRange');g.inputs[1].default_value=.38;g.inputs[2].default_value=.62;g.inputs[3].default_value=.0;g.inputs[4].default_value=.55;l.new(nz(4.5,4,.55).outputs[0],g.inputs[0]);l.new(g.outputs[0],p.inputs['Coat Weight'])
    rr=n.new('ShaderNodeMapRange');rr.inputs[1].default_value=.3;rr.inputs[2].default_value=.7;rr.inputs[3].default_value=.38;rr.inputs[4].default_value=.72;l.new(nz(18,5).outputs[0],rr.inputs[0]);l.new(rr.outputs[0],p.inputs['Roughness'])
meatmat()
# ---------- burger
P=burger();PC={}
def tune(o,**k):
    for m in o.data.materials:
        p=m.node_tree.nodes.get('Principled BSDF')
        for a,b in k.items():p.inputs[a.replace('_',' ')].default_value=b
def sub(o,n=2):m=o.modifiers.new('s','SUBSURF');m.levels=1;m.render_levels=n
def grp(name,obs,smooth=2):
    g=obj2(name,None);z=0
    cs=[center(o) for o in obs];c=sum((Vector(x) for x in cs),Vector())/len(cs);g.location=c
    for o in obs:
        o.location=o.location-c;o.parent=g
        for q in o.data.polygons:q.use_smooth=True
        if smooth:sub(o,smooth)
    PC[name]=g;g['h']=list(c);return g
tune(P['Pao'],Roughness=.32,Coat_Weight=.35,Coat_Roughness=.18,Subsurface_Weight=.12,Subsurface_Scale=.05)
tune(P['Alface'],Roughness=.3,Subsurface_Weight=.25,Subsurface_Scale=.03,Coat_Weight=.4,Coat_Roughness=.08)
tune(P['Tomate'],Roughness=.12,Subsurface_Weight=.3,Subsurface_Scale=.06,Coat_Weight=.8,Coat_Roughness=.04)
tune(P['Cebola'],Roughness=.18,Subsurface_Weight=.35,Subsurface_Scale=.05,Coat_Weight=.6,Coat_Roughness=.05)
tune(P['Pikcles'],Roughness=.2,Subsurface_Weight=.2,Subsurface_Scale=.04,Coat_Weight=.7,Coat_Roughness=.05)
zc=lambda o:sum(v.co.z for v in o.data.vertices)/len(o.data.vertices)
L={k:sorted(loose(P[k]),key=zc) for k in('Pao','Alface','Tomate','Cebola','Pikcles')}
bpy.data.objects.remove(P['Hamburguer'])
seeds=P['Sementes'];dz={'bot':0,'top':.10}
grp('bot',[L['Pao'][0]]);
pt=patty(.60,.088,'patty');pt.location=(0,.03,.212);PC['patty']=pt;pt['h']=list(pt.location)
# cheddar : tranche carree qui tombe et fond sur le steak
def cheese(name,z,rot,w=.61):
    N=110;v=[];f=[]
    for i in range(N+1):
        for j in range(N+1):
            a,b=(i/N-.5)*2,(j/N-.5)*2;m=max(abs(a),abs(b));rr=math.hypot(a,b);co=1-.055*(min(abs(a),abs(b))/max(m,1e-6))**6;x=a*w*co;y=b*w*co;r=math.hypot(x,y);an=math.atan2(y,x)
            ov=max(0,r-.50);coul=.10*max(0,ov-.10)*(1+math.sin(9*an+1.3))*(.6+.4*math.sin(4*an))
            d=-.82*ov**1.35-coul+.010*noise.noise(Vector((x*3.1,y*3.1,z*9)))+.004*noise.noise(Vector((x*9,y*9,z*5)))
            k=1-.34*ov;v.append((x*k,y*k,d))
    for i in range(N):
        for j in range(N):a=i*(N+1)+j;f.append((a,a+1,a+N+2,a+N+1))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f)
    for q in me.polygons:q.use_smooth=True
    o=obj(name,me,CH);m=o.modifiers.new('t','SOLIDIFY');m.thickness=.026;m.offset=1;m.edge_crease_rim=0;b=o.modifiers.new('b','BEVEL');b.width=.010;b.segments=4;b.limit_method='ANGLE';b.angle_limit=1;u=o.modifiers.new('ss','SUBSURF');u.levels=0;u.render_levels=1;o.location=(0,.03,z);o.rotation_euler=(0,0,rot);PC[name]=o;o['h']=[0,.03,z];return o
CH=pb('cheddar',(.97,.45,.028),.30,Subsurface_Weight=.28,Subsurface_Scale=.045,Coat_Weight=.38,Coat_Roughness=.16)
cheese('ch1',.343,.35)
def lift(o,z):
    o['h']=[o['h'][0],o['h'][1],o['h'][2]+z];return o
ONW=pb('oignon',(.93,.86,.90),.16,Subsurface_Weight=.5,Subsurface_Scale=.05,Coat_Weight=.6,Coat_Roughness=.05);ONP=pb('oignonP',(.36,.03,.16),.18,Subsurface_Weight=.2,Subsurface_Scale=.03,Coat_Weight=.7)
def ring(rr,h=.045,w=.028):
    a=[(rr-w,-h),(rr-w*.4,-h*1.12),(rr+w*.4,-h*1.12),(rr+w,-h)];pts=[(rr-w,h),(rr-w,0)]+a+[(rr+w*1.0,h),(rr+w*.4,h*1.12),(rr-w*.4,h*1.12),(rr-w,h)]
    o=lathe('ring',pts,ONW);o.data.materials.append(ONP);N=96
    for q in o.data.polygons:
        if 5*N<=q.index<6*N:q.material_index=1
    for v in o.data.vertices:
        an=math.atan2(v.co.y,v.co.x);k=1+.05*math.sin(2*an+rr*9)+.025*math.sin(3*an+rr*20);v.co.x*=k;v.co.y*=k;v.co.z+=.012*math.sin(2*an+rr*30)
    return o
PK=pb('cornichon',(.20,.27,.035),.16,Subsurface_Weight=.35,Subsurface_Scale=.05,Coat_Weight=.8,Coat_Roughness=.05);PKD=pb('cornichonP',(.05,.10,.012),.2,Coat_Weight=.7);n_,l_,p_=nodes(PK);vt=n_.new('ShaderNodeTexVoronoi');vt.inputs['Scale'].default_value=14;tc_=n_.new('ShaderNodeTexCoord');l_.new(tc_.outputs['Object'],vt.inputs['Vector']);ramp(PK,vt,[(.0,(.55,.58,.22)),(.16,(.36,.42,.09)),(.5,(.20,.28,.035))])
def pickle(rr):
    o=lathe('pk',[(0,.03),(rr*.5,.028),(rr*.93,.03),(rr,.022),(rr,-.022),(rr*.93,-.03),(rr*.5,-.028),(0,-.03)],PK);o.data.materials.append(PKD);N=96
    for q in o.data.polygons:
        if 3*N<=q.index<4*N:q.material_index=1
    for v in o.data.vertices:
        an=math.atan2(v.co.y,v.co.x);k=1+.035*math.sin(16*an);v.co.x*=k;v.co.y*=k;v.co.z+=.02*math.sin(an+rr*9)
    return o
def put(name,o,h):
    g=obj2(name,None);o.parent=g;g['h']=h;PC[name]=g
for o in L['Pikcles']+L['Cebola']:bpy.data.objects.remove(o)
for i in range(5):a=i*1.256;put(f'pi{i}',pickle(.19+.02*(i%3)),[.33*math.cos(a),.33*math.sin(a),.375])
for i,rr in enumerate((.42,.33,.25,.36,.22,.29)):put(f'on{i}',ring(rr),[[-.1,.08,.1,.12,-.2,-.05][i],[.05,0,.1,-.15,-.2,.12][i],.52+.012*i])
for i,o in enumerate(L['Tomate']):lift(grp(f'to{i}',[o]),.048)
for i,o in enumerate(L['Alface']):lift(grp(f'le{i}',[o]),.13)
top=grp('top',[L['Pao'][1]]);c=Vector(top['h']);SO=loose(seeds);fly=set(rnd.sample(range(len(SO)),34));FS=[]
SM=pb('sesame',(.86,.68,.40),.35,Subsurface_Weight=.2,Subsurface_Scale=.02)
for i,o in enumerate(SO):
    cc=center(o);o.data.materials.clear();o.data.materials.append(SM);o.location=cc-c;o.parent=top;o['r']=[*(cc-c)]
    for q in o.data.polygons:q.use_smooth=True
    if i in fly:FS.append(o)
lift(top,.16)
# cible en l'air : hauteur, decalage, rotation
AIR={'bot':(.55,0,0,(.05,.12,.1)),'patty':(1.05,.05,0,(.22,-.2,.8)),'ch1':(1.42,-.08,-.05,(-.25,.18,.9)),'pi0':(1.62,-.75,-.3,(1.1,.4,2)),'pi1':(1.75,.72,-.35,(-.9,.7,1)),'pi2':(1.35,.95,.3,(.7,-1.2,2)),'pi3':(1.25,-.95,.2,(-1,1.1,1)),'pi4':(2.75,-.7,-.2,(.8,.9,1)),
 'to0':(1.95,-.30,-.15,(.5,-.35,1)),'to1':(2.12,.40,.1,(-.4,.5,1)),'to2':(2.02,.1,.55,(.4,.2,1)),'on0':(2.55,-.62,-.25,(.8,.5,1)),'on1':(2.62,.52,-.35,(-.6,.5,1)),'on2':(2.30,-.08,-.75,(1.0,-.3,1)),'on3':(2.72,-.05,.55,(.5,.7,1)),'on4':(2.18,1.02,-.1,(1.1,.3,1)),'on5':(2.28,-1.05,.1,(-.9,-.6,1)),'le0':(2.95,-.05,0,(.28,.2,.7)),'le1':(3.15,.1,.05,(-.2,-.25,-.6)),'top':(3.75,.02,0,(.30,-.22,.5))}
DR=[]
DM=pb('goutte',(1,1,1),0,Transmission_Weight=1,IOR=1.33)
for i in range(46):
    a=rnd.random()*6.28;r=rnd.uniform(.5,1.7);bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=rnd.choice([.014,.02,.028,.038]));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(DM);DR.append((o,Vector((math.cos(a)*r,math.sin(a)*r*.7,rnd.uniform(.5,3.9)))))
# ---------- cuisine
steel=pb('inox',(.42,.43,.45),.28,Metallic=1);bump(steel,3,.05,.01);dark=pb('noir',(.012,.012,.014),.35);iron=pb('fonte',(.02,.02,.022),.5,Metallic=.6)
wood=pb('bois',(.25,.1,.04),.38,Coat_Weight=.25,Coat_Roughness=.2);n,l,p=nodes(wood);tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.35,5,5);w=n.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=2.2;w.inputs['Detail'].default_value=10;w.inputs['Distortion'].default_value=.6;l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],w.inputs['Vector']);ramp(wood,w,[(.32,(.045,.015,.006)),(.5,(.19,.072,.026)),(.7,(.42,.19,.075))]);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.25;b.inputs['Distance'].default_value=.02;l.new(w.outputs[0],b.inputs['Height']);l.new(b.outputs[0],p.inputs['Normal'])
box('planche',(3.4,2.3,.22),(0,.1,-.11),wood,.05);box('plan',(34,8,.5),(4,1.2,-.48),steel,.05)
tile=pb('carreau',(.05,.07,.075),.12,Coat_Weight=.6);n,l,p=nodes(tile);bk=n.new('ShaderNodeTexBrick');bk.inputs['Color1'].default_value=(.02,.045,.05,1);bk.inputs['Color2'].default_value=(.035,.07,.075,1);bk.inputs['Mortar'].default_value=(.006,.006,.006,1);bk.inputs['Scale'].default_value=1;bk.inputs['Mortar Size'].default_value=.025;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(math.pi/2,0,0);l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],bk.inputs['Vector']);l.new(bk.outputs[0],p.inputs['Base Color'])
box('mur',(46,.3,22),(4,6.3,8),tile);box('etagere',(16,1.6,.18),(-3,5.4,3.4),wood)
def em(name,col,s):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;n.clear();e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=s;o=n.new('ShaderNodeOutputMaterial');m.node_tree.links.new(e.outputs[0],o.inputs[0]);return m
warm=em('ampoule',(1,.5,.17),38)
for x,z in((-6.5,5.6),(-3.6,6.2),(-.9,5.4),(2.2,6.3),(5.0,5.7)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(x,4.6,z));bpy.context.object.data.materials.append(warm);lathe('dome',[(.12,.5),(.22,.42),(.62,.02),(.6,0)],dark,(x,4.6,z));box('fil',(.03,.03,8),(x,4.6,z+4.5),dark)
def prop(pref,size,locs):
    ms=load(pref);bpy.ops.object.select_all(action='DESELECT')
    for o in ms:o.select_set(True)
    bpy.context.view_layer.objects.active=ms[0];bpy.ops.object.join() if len(ms)>1 else None
    o=bpy.context.view_layer.objects.active;vs=[v.co for v in o.data.vertices];lo=Vector([min(v[i] for v in vs) for i in range(3)]);hi=Vector([max(v[i] for v in vs) for i in range(3)]);c=(lo+hi)/2;s=size/max(hi-lo)
    o.data.transform(Matrix.Scale(s,4)@Matrix.Translation((-c.x,-c.y,-lo.z)));R=[]
    for i,(x,y,z,rz) in enumerate(locs):
        q=o if i==0 else obj2(o.name+str(i),o.data);q.location=(x,y,z);q.rotation_euler=(0,0,rz);R.append(q)
    return R
prop('201d',.85,[(-2.6,1.9,-.22,0),(-3.4,2.3,-.22,1),(-2.9,2.9,-.22,2),(-4.5,5.3,3.5,0),(-3.6,5.3,3.5,1)]);prop('2e54',.95,[(2.7,2.7,-.22,0),(3.4,2.2,-.22,2),(-1.6,5.3,3.5,0)])
for i in range(7):
    c=[(.4,.12,.03),(.5,.3,.06),(.12,.2,.06)][i%3];x=.2+i*.75;lathe('bocal',[(0,0),(.28,0),(.28,.8),(.2,.92),(.2,1.02),(0,1.02)],pb('b%d'%i,c,.1,Coat_Weight=1),(x-6.9 if i<2 else x,5.3,3.5))
# ---------- feu, poele, steak
FX,FY=9.2,.6
box('gaz',(6.4,5.6,.5),(FX,FY,-.32),dark,.06)
for a in range(8):o=box('grille',(1.5,.12,.14),(FX+math.cos(a*.785)*1.5,FY+math.sin(a*.785)*1.5,.12),iron,.03);o.rotation_euler=(0,0,a*.785)
pan=prop('a976',4.6,[(FX+.72,FY-.42,.2,-.55)])[0];tune(pan,Roughness=.38,Coat_Weight=.35,Coat_Roughness=.12)
pv=[pan.matrix_world@v.co for v in pan.data.vertices]
FL=em('flamme',(.12,.32,1),9)
FLM=[]
for i in range(40):
    a=i/40*6.283;v=[(0,0,.42)]+[(.045*math.cos(k),.045*math.sin(k),.07) for k in(0,1.05,2.1,3.14,4.19,5.24)]+[(0,0,0)];f=[(0,k,k%6+1) for k in range(1,7)]+[(7,k%6+1,k) for k in range(1,7)];me=bpy.data.meshes.new('fl');me.from_pydata(v,[],f);o=obj('fl',me,FL);o.location=(FX+math.cos(a)*1.05,FY+math.sin(a)*1.05,-.02);o.rotation_euler=(.55*-math.sin(a),.55*math.cos(a),0);FLM.append(o)
# trouver le fond de la poele
dg=bpy.context.evaluated_depsgraph_get();bpy.context.view_layer.update();hit=S.ray_cast(dg,Vector((FX,FY,6)),Vector((0,0,-1)));PZ=hit[1].z;print('POELE z',PZ,hit[4].name if hit[4] else None)
stk=patty(.98,.17,'steak',3,9.5,.80,190);stk.location=(FX,FY,PZ+.17)
oil=pb('huile',(.9,.55,.12),.02,Transmission_Weight=.85,IOR=1.47,Coat_Weight=1);bump(oil,5,.5,.04);lathe('huile',[(0,0),(1.40,0),(1.44,-.02)],oil,(FX,FY,PZ+.045))
BUB=[];BM=pb('bulle',(1,.75,.35),0,Transmission_Weight=.95,IOR=1.2)
for i in range(130):
    a=rnd.random()*6.283;r=1.03+rnd.random()**2*.3;bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=rnd.uniform(.012,.042),location=(FX+math.cos(a)*r,FY+math.sin(a)*r,PZ+.05));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(BM);BUB.append((o,rnd.random(),rnd.uniform(2,6)))
SPL=[]
OM=pb('gras',(1,.6,.15),.05,Emission_Color=(1,.35,.05,1),Emission_Strength=1.6)
for i in range(26):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=rnd.uniform(.008,.018));o=bpy.context.object;o.data.materials.append(OM);SPL.append((o,rnd.random()*6.28,rnd.uniform(.5,1.5),rnd.uniform(1.6,3.6),rnd.random()))
# ---------- hotte + conduit
def quad(name,vs,fs,mat):me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);return obj(name,me,mat)
HB,HT=6.2,9.2;ro=lambda s,z:[(FX-s,FY-s,z),(FX+s,FY-s,z),(FX+s,FY+s,z),(FX-s,FY+s,z)]
quad('hotte',ro(3.6,HB-.6)+ro(3.6,HB)+ro(1.5,HT),[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11)],steel)
for sx in(-1,1):box('led',(.35,2.6,.05),(FX+sx*2.7,FY,HB-.05),em('led',(1,.82,.6),4))
duct=pb('conduit',(.62,.64,.68),.24,Metallic=1);bump(duct,.7,.10,.05);ZT=33
quad('conduit',ro(1.5,HT)+ro(1.5,ZT),[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],duct)
for i in range(14):
    z=HT+.6+i*1.75
    for sx,sy in((1,0),(-1,0),(0,1),(0,-1)):box('joint',(.09 if sx else 3,.09 if sy else 3,.16),(FX+sx*1.47,FY+sy*1.47,z),duct,.02)
    if i%2==0:
        BL=em('blanc%d'%i,(.93,.97,1),9)
        for sx,sy in((1,0),(-1,0),(0,1),(0,-1)):box('feu',(.05 if sx else 2.86,.05 if sy else 2.86,.09),(FX+sx*1.44,FY+sy*1.44,z+.85),BL)
# ---------- toit, enseigne, ville
roof=pb('toit',(.05,.052,.06),.4);bump(roof,3,.4,.05)
for s,x,y in(((40,18.5),FX,FY-10.75),((40,24),FX,FY+13.5)):box('toit',(s[0],s[1],.6),(x,y,31.6),roof)
for sx in(-1,1):box('toit',(18.5,3,.6),(FX+sx*10.75,FY,31.6),roof)
box('col',(3.5,.16,1.2),(FX,FY-1.65,32.4),steel);box('col',(3.5,.16,1.2),(FX,FY+1.65,32.4),steel);box('col',(.16,3.3,1.2),(FX-1.65,FY,32.4),steel);box('col',(.16,3.3,1.2),(FX+1.65,FY,32.4),steel)
SY=FY+15;SZ=39
NEON=pb('neon',(.10,.006,.003),.28,Coat_Weight=.6,Emission_Color=(1,.03,.0,1),Emission_Strength=0);TUBE=pb('tube',(.5,.4,.35),.2,Emission_Color=(1,.24,.045,1),Emission_Strength=0);SIDE=pb('tole',(.25,.02,.01),.35,Metallic=.5)
fnt=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf')
def text(s,size,loc,mat,ex=.25,sp=1.0,bv=.02,fill=None):
    c=bpy.data.curves.new(s,'FONT');c.body=s;c.size=size;c.align_x='CENTER';c.align_y='CENTER';c.extrude=ex;c.bevel_depth=bv;c.bevel_resolution=3;c.fill_mode=fill or 'BOTH';c.font=fnt;c.space_character=sp;o=obj2(s,c);c.materials.append(mat);o.location=loc;o.rotation_euler=(math.pi/2,0,0);return o
LT=[]
for li,(word,z) in enumerate(((NAME.split()[0],SZ+2.0),(NAME.split()[1],SZ-1.75))):
    size=3.9 if li==0 else 5.6;W=[]
    for ch in word:o=text(ch,size,(0,0,0),NEON.copy(),.3);bpy.context.view_layer.update();W.append((o,o.dimensions.x))
    tot=sum(w for _,w in W)+.42*(len(W)-1);x=FX-tot/2
    for o,w in W:
        o.location=(x+w/2,SY,z);x+=w+.42;LT.append(o);k=text(o.data.body,size,(o.location.x,SY-.42,z),TUBE.copy(),0,1,.075,'NONE');k.data.offset=-.0;o['tb']=k.name
box('panneau',(16.6,.2,9.6),(FX,SY+.55,SZ-.2),pb('pan',(.018,.02,.028),.45,Metallic=.5))
for x in range(-8,9,2):box('struct',(.14,.14,9),(FX+x,SY+.75,SZ-3.2),iron)
for z in(SZ-4,SZ-.1,SZ+3.4):box('struct',(17,.14,.14),(FX,SY+.75,z),iron)
CRM=pb('credit',(1,1,1),.4,Emission_Color=(.92,.95,1,1),Emission_Strength=0);cr1=text('Réalisé par',.95,(FX,SY-.4,SZ-5.45),CRM,.01,1.08,0);cr2=text('REBOND MOTION',1.42,(FX,SY-.4,SZ-6.75),CRM,.02,1.05,0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.24);BALL=bpy.context.object;bpy.ops.object.shade_smooth();BALL.data.materials.append(pb('balle',(.03,.09,1),.2,Coat_Weight=1,Emission_Color=(.05,.12,1,1),Emission_Strength=2.5))
cm=[em('v%d'%i,c,s) for i,(c,s) in enumerate((((1,.42,.12),3),((1,.7,.35),2.2),((.4,.6,1),2),((1,.2,.08),2.5)))]
bl=pb('immeuble',(.012,.014,.022),.6)
for i in range(46):
    x=rnd.uniform(-75,90);y=rnd.uniform(48,115);h=rnd.uniform(20,56);wd=rnd.uniform(6,12);box('im',(wd,6,h),(x,y,h/2),bl)
    for k in range(int(h*.9)):box('fen',(.42,.1,.6),(x+rnd.uniform(-wd/2+.6,wd/2-.6),y-3.05,rnd.uniform(12,h-1)),cm[rnd.choice([0,0,1,1,2])])
# ---------- fumee : voiles de bruit
def veil(name,loc,size,dens,scale,col=(1,.95,.88),seed=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();out=n.new('ShaderNodeOutputMaterial');mix=n.new('ShaderNodeMixShader');tr=n.new('ShaderNodeBsdfTransparent');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=.42
    tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=scale;no.inputs['Detail'].default_value=6;no.inputs['Distortion'].default_value=1.4;l.new(tc.outputs['Generated'],mp.inputs[0]);l.new(mp.outputs[0],no.inputs['Vector']);mp.inputs['Scale'].default_value=(1,.80,1)
    r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=.40;r.inputs[2].default_value=.95;l.new(no.outputs[0],r.inputs[0]);g=n.new('ShaderNodeTexGradient');g.gradient_type='SPHERICAL';m2=n.new('ShaderNodeMapping');m2.inputs['Location'].default_value=(-1,-1,0);m2.inputs['Scale'].default_value=(2,2,1);l.new(tc.outputs['Generated'],m2.inputs[0]);l.new(m2.outputs[0],g.inputs[0])
    a=n.new('ShaderNodeMath');a.operation='MULTIPLY';l.new(r.outputs[0],a.inputs[0]);l.new(g.outputs[0],a.inputs[1]);d=n.new('ShaderNodeMath');d.operation='MULTIPLY';d.inputs[1].default_value=dens;l.new(a.outputs[0],d.inputs[0]);l.new(d.outputs[0],mix.inputs[0]);l.new(tr.outputs[0],mix.inputs[1]);l.new(e.outputs[0],mix.inputs[2]);l.new(mix.outputs[0],out.inputs[0])
    me=bpy.data.meshes.new(name);sx,sy=size;me.from_pydata([(-sx/2,-sy/2,0),(sx/2,-sy/2,0),(sx/2,sy/2,0),(-sx/2,sy/2,0)],[],[(0,1,2,3)]);o=obj(name,me,m);o.location=loc;o.visible_shadow=False;o.visible_glossy=False;o.visible_diffuse=False;SMOKE.append((o,mp,d,dens,seed));return o
veil('v1',(-.1,.9,1.5),(2.6,3.6),.55,3,seed=1);veil('v2',(FX-.2,FY+.5,2.1),(3.2,4),1.0,3,seed=2);veil('v3',(FX+.5,FY+1.1,2.2),(2.6,3.4),.7,3.6,seed=3)
for i in range(4):veil('vc%d'%i,(FX,FY,12+i*5.6),(3,3),.5,3,(.92,.96,1),seed=5+i)
veil('vt',(FX,FY+1.5,36),(7,8),.9,3,(1,.55,.35),seed=11)
# ---------- lumieres
light('cle',(-3.4,-2.6,4.6),(0,0,.9),190,1.6,2.4,(1,.87,.7));light('contre',(2.6,3.4,3.6),(0,0,1.2),330,1.2,2.8,(1,.62,.3));light('contre2',(-3.2,3,2.4),(0,0,1.2),170,.8,2.6,(.55,.72,1));light('face',(1.6,-5,1.2),(0,0,1),45,3,2,(1,.93,.85))
light('pcle',(FX-3,FY-2.6,4.6),(FX,FY,.4),42,.9,.9,(1,.85,.66));light('pcontre',(FX+2.2,FY+3.4,2.7),(FX,FY,.4),120,1.6,.5,(1,.6,.28));light('amb',(3,-6,9),(4,2,0),160,9,5,(.6,.72,1))
light('toitL',(FX-14,FY-12,46),(FX,FY+4,33),1500,7,7,(.4,.55,1));w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.02,.05,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
cam=obj2('cam',bpy.data.cameras.new('c'));S.camera=cam;cam.data.dof.use_dof=True;cam.data.clip_start=.02;cam.data.clip_end=400
exec(open('tex3.py').read())
# ---------- mise en scene
CUT=os.environ.get('CUT','A');PASS=os.environ.get('PASS','beau');J=1.35 if CUT=='A' else 1.7;DUR=14.5
CAMK=[
 (0,(1.5,-5.6,1.05),(0,0,.62),58,3.2),(1.6,(.6,-4.1,.72),(0,0,.52),58,3.2),(2.4,(-.6,-6.6,1.7),(0,0,1.95),44,4),(4.3,(-2.7,-5.7,2.35),(0,0,2.2),44,4),
 (5.0,(2.2,-4.0,3.3),(FX-1.6,FY,.6),32,4),(5.8,(FX-2.1,FY-4.0,3.1),(FX,FY,PZ+.15),44,4),(7.4,(FX-.6,FY-3.0,2.35),(FX,FY,PZ+.15),44,4),
 (8.2,(FX-.1,FY-.75,4.4),(FX,FY,13),24,8),(10.0,(FX,FY,30.5),(FX,FY+.05,46),20,9),(10.7,(FX,FY-1.2,37.2),(FX,FY+10,41.5),22,9),(11.9,(FX,FY-7.5,37.2),(FX,SY,SZ-3.3),24,9),(14.5,(FX,FY-6.2,37.0),(FX,SY,SZ-3.3),24,9)]
if CUT=='A':CAMK=[(0,(1.1,-4.9,.95),(0,0,.58),58,3.2),(1.25,(.5,-3.9,.72),(0,0,.52),58,3.2),(2.0,(-.5,-6.6,1.7),(0,0,1.9),44,4),(3.1,(-1.3,-6.2,1.9),(0,0,1.95),44,4),
 (4.0,(-1.1,-3.7,1.75),(0,0,1.62),48,3.5),(6.0,(.1,-3.75,1.70),(0,0,1.60),48,3.5),(8.6,(1.2,-3.6,1.8),(0,0,1.62),48,3.5),(9.8,(1.7,-6.2,2.0),(0,0,1.95),44,4),(16,(-1.9,-6.1,2.1),(0,0,1.95),44,4)]
if CUT=='V':CAMK=[(0,(-15,-36,25),(FX*.62,2,19.5),23,40),(4,(-15,-36,25),(FX*.62,2,19.5),23,40)]
if CUT=='C':
    CAMK[-3]=(10.6,(FX,FY-1.6,36.6),(FX,FY+10,39.6),22,9);CAMK[-2]=(11.7,(FX,FY-7.5,37.0),(FX,SY,SZ-2.6),25,9);CAMK[-1]=(14.5,(FX,FY-6.6,37.0),(FX,SY,SZ-3.0),29,9)
SK=em('etoile',(.75,.85,1),2.2);rs=random.Random(5)
for i in range(150):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=rs.choice([.10,.10,.14,.22]),location=(rs.uniform(-80,100),130,rs.uniform(48,150)));bpy.context.object.data.materials.append(SK)
bpy.ops.mesh.primitive_uv_sphere_add(radius=5.2,location=(FX+17,128,88));bpy.ops.object.shade_smooth();mo=em('lune',(1,.93,.8),1.5);bpy.context.object.data.materials.append(mo)
def cr(k,t):
    i=max(0,min(len(CAMK)-2,next((i for i in range(len(CAMK)-1) if t<=CAMK[i+1][0]),len(CAMK)-2)));K=CAMK;t0,t1=K[i][0],K[i+1][0];u=cl((t-t0)/(t1-t0))
    g=lambda j:Vector(K[j][k]) if k in(1,2) else Vector((K[j][k],0,0))
    def tan(j):
        if j==0 or j==len(K)-1:return Vector((0,0,0))
        a=(g(j)-g(j-1))/(K[j][0]-K[j-1][0]);b=(g(j+1)-g(j))/(K[j+1][0]-K[j][0]);return Vector([0 if a[i]*b[i]<=0 else 2*a[i]*b[i]/(a[i]+b[i]) for i in range(3)])
    h=t1-t0;m0,m1=tan(i)*h,tan(i+1)*h;return (2*u**3-3*u*u+1)*g(i)+(u**3-2*u*u+u)*m0+(-2*u**3+3*u*u)*g(i+1)+(u**3-u*u)*m1
# petits ecarts : aucune tranche ne doit en traverser une autre (calcules par opti2.py)
ECART={'to1':(.204,.068,.004,-.243,-.002),'on1':(.4,.324,.199,.106,.107),'on0':(-.002,-.061,.142,-.085,-.22)}
def pose(t):
    sq=0;fs=2.2*(1-math.exp(-max(0,t-J)/2.2))
    if J-.28<t<J:sq=.16*math.sin(math.pi*sg(t,J-.28,J)**.8)
    e=o3(sg(t,J,J+.75));fl=max(0,t-J)
    for k,g in PC.items():
        h=Vector(g['h']);z,dx,dy,rt=AIR[k];d=e*(1+.05*math.sin(fl*.9+z*2)*(e));
        x=lp(h.x*(1+sq*.4),h.x*.25+dx,d);y=lp(h.y,h.y*.25+dy,d);zz=lp(h.z*(1-sq),z*1.0+.10*fs*(1 if z>1.5 else .45),d);g.location=(x,y,zz)
        g.rotation_euler=(rt[0]*e+(.13*fs+.10*math.sin(fl*.8+z*3))*(.5 if k in('bot','top','patty') else 1)*(1 if rt[0]>0 else -1)*(e>0),rt[1]*e,g.get('rz',0)+(.35 if k=='ch1' else 0)+rt[2]*.35*e+.20*fl*(rt[2] if k[:2] in('on','pi') else .35*rt[2]));s=1+sq*.10;g.scale=(s,s,1-sq)
        if k in ECART:
            c=ECART[k];u=sg(t,4.22,5.45);u=u*u*u*(u*(6*u-15)+10);g.location=Vector(g.location)+Vector(c[:3])*u;r=g.rotation_euler;g.rotation_euler=(r[0]+c[3]*u,r[1]+c[4]*u,r[2])
    for i,o in enumerate(FS):
        r=Vector(o['r']);o.location=r+(Vector((r.x*2.2,r.y*2.2,.5+.4*(i%5)/4))*e*(.5+.12*fs))*(.6+.1*(i%7));o.rotation_euler=(e*i+fl,e*i*.7,0)
    for i,(o,p) in enumerate(DR):
        o.location=Vector((0,0,.35)).lerp(p,e)+Vector((p.x*.06,p.y*.06,.07*math.sin(i)))*fs;o.scale=(1,)*3 if t>J else (.001,)*3
    for i,(o,ph,v) in enumerate(BUB):s=abs(math.sin((t*v+ph*6)));o.scale=(.3+s,)*3
    for o,a,r,v,ph in SPL:
        u=((t+ph*1.1)%.75);o.location=(FX+math.cos(a)*(1+r*u),FY+math.sin(a)*(1+r*u),PZ+.1+v*u-4.4*u*u)
    for i,o in enumerate(FLM):o.scale=(1,1,.8+.35*math.sin(t*23+i*2.1)*math.sin(t*11+i))
    stk.rotation_euler=(.012*math.sin(t*31),.012*math.sin(t*27),.2)
    for i,o in enumerate(LT):
        on=11.35+i*.07;k=0 if t<on else (1 if t>on+.22 else (.15 if int(t*40)%2 else 1.1));m=o.data.materials[0].node_tree.nodes['Principled BSDF'];m.inputs['Emission Strength'].default_value=.02+.42*k;bpy.data.objects[o['tb']].data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.02+7*k
    c=o3(sg(t,12.35,12.9));CRM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.6*c;cr1.scale=cr2.scale=(max(.001,c),)*3
    b=sg(t,11.9,12.9);BALL.location=(lp(FX-9,FX+7.1,b),SY-.5,SZ-6.95+3.0*abs(math.cos(b*math.pi*2.5))*(1-b)+.0)
    p=cr(1,t);q=cr(2,t);cam.location=p;d=(q-p);roll=0;up='Y';R=d.to_track_quat('-Z','Y');cam.rotation_mode='QUATERNION'
    # garder « le haut » stable meme a la verticale
    f=d.normalized();u0=Vector((0,0,1)) if abs(f.z)<.92 else None;yy=Vector((0,1,0));wv=sg(abs(f.z),.8,.97);upv=(Vector((0,0,1))*(1-wv)-yy*wv*(1 if f.z>0 else -1)*1).normalized();r=f.cross(upv).normalized();uu=r.cross(f);cam.rotation_quaternion=Matrix((r,uu,-f)).transposed().to_quaternion()
    cam.data.lens=cr(3,t).x;cam.data.dof.focus_distance=d.length if t<7.7 or CUT=='A' else max(4,lp(4,22,sg(t,8,11)));cam.data.dof.aperture_fstop=cr(4,t).x*.12
    for o,mp,dn,ds,sd in SMOKE:mp.inputs['Location'].default_value=(sd*3.1,-t*.22+sd,t*.10);o.rotation_mode='QUATERNION';o.rotation_quaternion=(p-o.location).to_track_quat('Z','Y') if o.name[:2]!='vc' else (1,0,0,0)
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.use_denoising=True;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03;S.cycles.max_bounces=8;S.cycles.transparent_max_bounces=12;S.cycles.caustics_reflective=False;S.cycles.caustics_refractive=False;S.cycles.sample_clamp_indirect=6
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.35
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
if os.environ.get('NET','1')=='1':
    base=lambda o:o.name.split('.')[0]
    cache={'im','fen','etoile','toit','col','panneau'}|({'feu','joint','conduit'} if CUT=='A' else set())
    for o in list(S.objects):
        if base(o) in cache or o in LT or o.name in {q.get('tb') for q in LT} or o in(cr1,cr2,BALL) or o.name.startswith(('Sphere','Icosphere')) and o.location.z>40 or (o.type=='LIGHT' and o.name.startswith('toitL')):o.hide_render=True
    if CUT=='A':
        for q in SMOKE:
            if q[0].name.startswith(('vc','vt')):q[0].hide_render=True
if PASS!='beau' or CUT=='V':
    for q in SMOKE:q[0].hide_render=True
    if PASS in('fil','forme') or CUT=='V':
        m=bpy.data.materials.new('ov');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();out=n.new('ShaderNodeOutputMaterial')
        if PASS=='forme':
            d=n.new('ShaderNodeBsdfPrincipled');d.inputs['Base Color'].default_value=(.24,.26,.33,1);d.inputs['Roughness'].default_value=.55;l.new(d.outputs[0],out.inputs[0])
        else:
            wf=n.new('ShaderNodeWireframe');wf.use_pixel_size=True;wf.inputs[0].default_value=float(os.environ.get('WPX','.7'));lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35
            e1=n.new('ShaderNodeEmission');e1.inputs[0].default_value=(.10,.20,1,1);e1.inputs[1].default_value=1.7;e0=n.new('ShaderNodeEmission');ra=n.new('ShaderNodeMix');ra.data_type='RGBA';ra.inputs[6].default_value=(.004,.007,.03,1);ra.inputs[7].default_value=(.02,.035,.22,1);l.new(lw.outputs[1],ra.inputs[0]);l.new(ra.outputs[2],e0.inputs[0]);mx=n.new('ShaderNodeMixShader');l.new(wf.outputs[0],mx.inputs[0]);l.new(e0.outputs[0],mx.inputs[1]);l.new(e1.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],out.inputs[0])
        bpy.context.view_layer.material_override=m
    if PASS=='matiere':
        for o in S.objects:
            if o.type=='LIGHT':o.hide_render=True
        w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=1.15
    S.cycles.max_bounces=3;cam.data.dof.use_dof=PASS=='beau' and CUT!='V'
    if PASS=='fil' or CUT=='V':
        for o in S.objects:
            if o.type=='MESH' and len(o.data.polygons)>700:
                
                if o.name.startswith(('patty','steak')):
                    q=o.modifiers.new('w','WELD');q.merge_threshold=.004;q=o.modifiers.new('d','DECIMATE');q.ratio=.05
                else:q=o.modifiers.new('d','DECIMATE');q.ratio=max(.004,520/len(o.data.polygons))
    if CUT=='V':
        n.remove(e0);tr=n.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.93,.94,1,1);l.new(tr.outputs[0],mx.inputs[1]);S.cycles.transparent_max_bounces=40;e1.inputs[1].default_value=.9
        w.node_tree.nodes['Background'].inputs[0].default_value=(.004,.007,.03,1)
mode,W,SP=A[0],int(A[1]),int(A[2]);S.render.resolution_x=W;S.render.resolution_y=W*16//9;S.cycles.samples=SP;os.makedirs(A[3],exist_ok=True)
if mode=='still':TS=[float(x) for x in A[4:]]
elif mode=='seq':
    a,b,fps,step=int(A[4]),int(A[5]),24,int(A[6]) if len(A)>6 else 1;TS=[i/fps for i in range(a,b,step)]
if CUT=='V':
    import json
    from bpy_extras.object_utils import world_to_camera_view as wc
    KA=[(0,(1.1,-4.9,.95)),(2,(-.5,-6.6,1.7)),(4,(-1.1,-3.7,1.75)),(4.3,(-2.7,-5.7,2.35)),(5,(2.2,-4,3.3)),(5.8,(FX-2.1,FY-4,3.1)),(7.4,(FX-.6,FY-3,2.35)),(8.2,(FX-.1,FY-.75,4.4)),(10,(FX,FY,30.5)),(10.7,(FX,FY-1.6,36.8)),(11.9,(FX,FY-7.5,37)),(14.5,(FX,FY-6.6,37))]
    pose(0);bpy.context.view_layer.update();json.dump([[round(c,4) for c in wc(S,cam,Vector(p))[:2]] for _,p in KA],open('path.json','w'))
MBO=[o for o in list(PC.values())+FS+[q[0] for q in DR]+[q[0] for q in SPL]+[cam]]
def flou(t):
    if PASS!='beau':return False
    v=(CUT=='A' and (1.05<t<2.35 or 2.95<t<4.15 or 8.45<t<9.95)) or (CUT=='C' and (t<6.0 or t>7.35));return v
def poser(t):
    for o in MBO:
        if o.animation_data:o.animation_data_clear()
    if not flou(t):S.render.use_motion_blur=False;pose(t);return
    S.render.use_motion_blur=True;S.render.motion_blur_shutter=1.0;S.render.motion_blur_position='CENTER';d=.25/24
    snap={}
    for k,x in((0,t-d),(2,t+d)):
        pose(max(0,x))
        for o in MBO:snap.setdefault(o,[]).append((o.location.copy(),(o.rotation_quaternion if o.rotation_mode=='QUATERNION' else o.rotation_euler).copy()))
    pose(t)
    for o,((l0,r0),(l1,r1)) in snap.items():
        q=o.rotation_mode=='QUATERNION'
        if (l1-l0).length<1e-6 and (Vector(r1)-Vector(r0)).length<1e-6:continue
        if q and r0.dot(r1)<0:r1=-r1
        # une image d'obturation : de l'image 1-.5 a 1+.5
        for f,l,rr in((0.5,l0,r0),(1.5,l1,r1)):
            o.location=l
            if q:o.rotation_quaternion=rr
            else:o.rotation_euler=rr
            o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_quaternion' if q else 'rotation_euler',frame=f)
        ac=o.animation_data.action
        try:fc=list(ac.fcurves)
        except Exception:fc=[c for la in ac.layers for st in la.strips for cb in st.channelbags for c in cb.fcurves]
        for c in fc:
            for kp in c.keyframe_points:kp.interpolation='LINEAR'
    S.frame_set(1)
for m in bpy.data.materials:
    if m.node_tree and m is not MEAT:
        for x in m.node_tree.nodes:
            if x.type=='TEX_NOISE':x.inputs['Detail'].default_value=min(4,x.inputs['Detail'].default_value)
p=MEAT.node_tree.nodes['Principled BSDF']
g=p.inputs['Coat Weight'].links[0].from_node;g.inputs[1].default_value=.36;g.inputs[2].default_value=.60;g.inputs[3].default_value=.25;g.inputs[4].default_value=1.0
p.inputs['Coat Roughness'].default_value=.17;q=p.inputs['Roughness'].links[0].from_node;q.inputs[3].default_value=.30;q.inputs[4].default_value=.56;p.inputs['Specular IOR Level'].default_value=.6
for x in MEAT.node_tree.nodes:
    if x.type=='VALTORGB':
        for e in x.color_ramp.elements:
            c=e.color
            if max(c[:3])<.9:e.color=(c[0]*1.18,c[1]*.98,c[2]*.86,1)
hs.inputs['Hue'].default_value=.470
S.cycles.use_light_tree=False
if CUT=='C':
    # scene du steak : viande juteuse, fond chaud, fumee en volutes fines
    D=bpy.data
    def lum(n,e,sx=None,sy=None,loc=None):
        o=D.objects[n];o.data.energy=e
        if sx:o.data.size=sx;o.data.size_y=sy
        if loc:o.location=loc;o.rotation_euler=(Vector((FX,FY,.35))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    lum('pcle',95,.8,.8,(FX-3.4,FY-1.2,3.0));lum('pcontre',230,2.2,.45,(FX+2.4,FY+3.0,2.0));lum('amb',170)
    if PASS=='beau':
        
        for q in(light('fond',(FX-2.4,3.6,3.4),(FX-1.6,6.2,.3),95,2.5,1.2,(1,.55,.24)),light('fond2',(FX+3.4,3.8,3.2),(FX+3,6.2,.4),60,2,1,(1,.5,.2))):q.visible_glossy=False
        for i,(x,y,c) in enumerate(((-3.5,4.3,(.5,.10,.02)),(-2.6,4.8,(.55,.30,.05)),(-1.2,4.5,(.14,.22,.05)),(.2,4.9,(.5,.12,.02)),(1.6,4.6,(.55,.32,.06)),(2.7,4.9,(.4,.06,.02)))):lathe('bocalc',[(0,0),(.34,0),(.34,.95),(.24,1.1),(.24,1.22),(0,1.22)],pb('bc%d'%i,c,.1,Coat_Weight=1),(FX+x,y,-.23))
    g.inputs[1].default_value=.30;g.inputs[2].default_value=.55;g.inputs[3].default_value=.35;p.inputs['Coat Roughness'].default_value=.07;q=p.inputs['Roughness'].links[0].from_node;q.inputs[3].default_value=.42;q.inputs[4].default_value=.72;p.inputs['Specular IOR Level'].default_value=.38
    for x in MEAT.node_tree.nodes:
        if x.type=='VALTORGB':
            for e in x.color_ramp.elements:
                c=e.color
                if max(c[:3])<.9:e.color=(c[0]*.98,c[1]*.80,c[2]*.66,1)
    for o,mp,d,ds,sd in SMOKE:
        if o.name[:2] in('v2','v3'):
            nt=o.data.materials[0].node_tree;d.inputs[1].default_value=1.25*ds;mp.inputs['Scale'].default_value=(1.25,.42,1)
            for x in nt.nodes:
                if x.type=='TEX_NOISE':x.inputs['Distortion'].default_value=.55
                if x.type=='MAP_RANGE':x.inputs[1].default_value=.38;x.inputs[2].default_value=.84
            gr=[x for x in nt.nodes if x.type=='TEX_GRADIENT'][0];w_=nt.nodes.new('ShaderNodeMath');w_.operation='POWER';w_.inputs[1].default_value=1.5;to=gr.outputs[0].links[0].to_socket;nt.links.new(gr.outputs[0],w_.inputs[0]);nt.links.new(w_.outputs[0],to)
if os.environ.get('VOL'):exec(open('vol2.py').read())
if os.environ.get('EX'):exec(open(os.environ.get('EXF','ex2.py')).read())
def alleger():
    # supprime l'invisible, fige les modificateurs : la preparation de chaque image devient bien plus courte
    keep=set(MBO)|{q[0] for q in SMOKE}|{q[0] for q in BUB}|set(FLM)|{stk,BALL,cr1,cr2}|set(LT)|{bpy.data.objects[q['tb']] for q in LT}
    dead=[o for o in S.objects if o.hide_render and o not in keep and not o.children]
    bpy.data.batch_remove(dead)
    for o in S.objects:
        if o.type=='MESH':
            for m in o.modifiers:
                if m.type=='SUBSURF':m.levels=m.render_levels
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();new=[]
    for o in S.objects:
        if o.type=='MESH' and len(o.modifiers):new.append((o,bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg)))
    for o,me in new:o.modifiers.clear();o.data=me
    print('ALLEGE',len(dead),'supprimes',len(new),'figes',len(S.objects),'restants',flush=True)
if os.environ.get('NET','1')=='1' and PASS=='beau':alleger()
import json as _j
if mode=='liste':
    for nom,t in _j.load(open(A[4])):
        fn=os.path.abspath(f"{A[3]}/{nom:04d}.jpg")
        if os.path.exists(fn):continue
        if time.time()>float(os.environ.get('LIMITE','9e9')):os._exit(7)
        q=time.time();poser(t);S.cycles.seed=nom;bpy.context.view_layer.update();S.render.filepath=fn[:-4]+'_tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(fn[:-4]+'_tmp.jpg',fn);print('IMG %d %.2f %.1fs'%(nom,t,time.time()-q),flush=True)
    sys.exit(0)
for t in TS:
    fn=os.path.abspath(f"{A[3]}/{round(t*24):04d}.jpg")
    if mode!='still' and os.path.exists(fn):continue
    poser(t);bpy.context.view_layer.update();q=time.time();S.render.filepath=fn;bpy.ops.render.render(write_still=True);print('IMG %.2f %.1fs'%(t,time.time()-q),flush=True)
