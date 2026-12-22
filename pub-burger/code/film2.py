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
def patty(R,H,name,seed=0,gr=6.5,am=1):
    N=260;pr=[(x/46*.86,-1) for x in range(47)]+[(.86+.14*math.sin(a/22*math.pi),-math.cos(a/22*math.pi)) for a in range(1,22)]+[((46-x)/46*.86,1) for x in range(47)];v=[];f=[]
    for ra,zz in pr:
        for k in range(N):
            b=k/N*2*math.pi;ed=1+.035*noise.noise(Vector((math.cos(b)*2.2+seed,math.sin(b)*2.2,1)));p=Vector((R*ra*ed*math.cos(b),R*ra*ed*math.sin(b),H*zz));q=p*(gr/R)+Vector((seed*9,0,0))
            c=noise.voronoi(q*.95)[0];cr=min(1,(c[1]-c[0])*2.2);d=.034*noise.fractal(q*1.4,1,2,4)+(.040*cr-.03)*am
            n=Vector((math.cos(b)*max(0,ra-.8)*5,math.sin(b)*max(0,ra-.8)*5,zz*1.0)).normalized();v.append(p+n*d*R)
    M=len(pr)-1
    for i in range(M):
        for k in range(N):f.append((i*N+k,i*N+(k+1)%N,(i+1)*N+(k+1)%N,(i+1)*N+k))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f)
    for q in me.polygons:q.use_smooth=True
    return obj(name,me,MEAT)
MEAT=pb('meat',(.1,.03,.012),.42,Specular_IOR_Level=.5,Coat_Weight=.45,Coat_Roughness=.12,Subsurface_Weight=.08,Subsurface_Scale=.05)
t=bump(MEAT,16,.8,.03);ramp(MEAT,t,[(.32,(.006,.002,.001)),(.50,(.070,.017,.006)),(.74,(.24,.062,.020))])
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
pt=patty(.60,.078,'patty');pt.location=(0,.03,.212);PC['patty']=pt;pt['h']=list(pt.location)
# cheddar : tranche carree qui tombe et fond sur le steak
def cheese(name,z,rot,w=.62):
    N=70;v=[];f=[]
    for i in range(N+1):
        for j in range(N+1):
            x=(i/N-.5)*2*w;y=(j/N-.5)*2*w;r=math.hypot(x,y);ov=max(0,r-.55);d=-.80*ov**1.1-.05*max(0,ov)*math.sin(6*math.atan2(y,x))+.012*noise.noise(Vector((x*4,y*4,z*9)))
            k=1-.42*ov;v.append((x*k,y*k,d))
    for i in range(N):
        for j in range(N):a=i*(N+1)+j;f.append((a,a+1,a+N+2,a+N+1))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f)
    for q in me.polygons:q.use_smooth=True
    o=obj(name,me,CH);m=o.modifiers.new('t','SOLIDIFY');m.thickness=.03;m.offset=1;b=o.modifiers.new('b','BEVEL');b.width=.01;b.segments=3;b.limit_method='ANGLE';b.angle_limit=1;o.location=(0,.03,z);o.rotation_euler=(0,0,rot);PC[name]=o;o['h']=[0,.03,z];return o
CH=pb('cheddar',(.95,.38,.025),.24,Subsurface_Weight=.45,Subsurface_Scale=.09,Coat_Weight=.55,Coat_Roughness=.12)
cheese('ch1',.318,.35)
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
stk=patty(.98,.17,'steak',3,9.5,.62);stk.location=(FX,FY,PZ+.17)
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
    tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=scale;no.inputs['Detail'].default_value=6;no.inputs['Distortion'].default_value=1.4;l.new(tc.outputs['Generated'],mp.inputs[0]);l.new(mp.outputs[0],no.inputs['Vector']);mp.inputs['Scale'].default_value=(1,.55,1)
    r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=.48;r.inputs[2].default_value=.85;l.new(no.outputs[0],r.inputs[0]);g=n.new('ShaderNodeTexGradient');g.gradient_type='SPHERICAL';m2=n.new('ShaderNodeMapping');m2.inputs['Location'].default_value=(-1,-1,0);m2.inputs['Scale'].default_value=(2,2,1);l.new(tc.outputs['Generated'],m2.inputs[0]);l.new(m2.outputs[0],g.inputs[0])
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
exec(open('tex.py').read())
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
def pose(t):
    sq=0;fs=2.2*(1-math.exp(-max(0,t-J)/2.2))
    if J-.28<t<J:sq=.16*math.sin(math.pi*sg(t,J-.28,J)**.8)
    e=o3(sg(t,J,J+.75));fl=max(0,t-J)
    for k,g in PC.items():
        h=Vector(g['h']);z,dx,dy,rt=AIR[k];d=e*(1+.05*math.sin(fl*.9+z*2)*(e));
        x=lp(h.x*(1+sq*.4),h.x*.25+dx,d);y=lp(h.y,h.y*.25+dy,d);zz=lp(h.z*(1-sq),z*1.0+.10*fs*(1 if z>1.5 else .45),d);g.location=(x,y,zz)
        g.rotation_euler=(rt[0]*e+(.13*fs+.10*math.sin(fl*.8+z*3))*(.5 if k in('bot','top','patty') else 1)*(1 if rt[0]>0 else -1)*(e>0),rt[1]*e,g.get('rz',0)+(.35 if k=='ch1' else 0)+rt[2]*.35*e+.20*fl*(rt[2] if k[:2] in('on','pi') else .35*rt[2]));s=1+sq*.10;g.scale=(s,s,1-sq)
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
                    q=o.modifiers.new('w','WELD');q.merge_threshold=.004;q=o.modifiers.new('d','DECIMATE');q.ratio=.07
                else:q=o.modifiers.new('d','DECIMATE');q.ratio=max(.004,520/len(o.data.polygons))
    if CUT=='V':
        n.remove(e0);tr=n.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.93,.94,1,1);l.new(tr.outputs[0],mx.inputs[1]);S.cycles.transparent_max_bounces=40;e1.inputs[1].default_value=.9
        w.node_tree.nodes['Background'].inputs[0].default_value=(.004,.007,.03,1)
mode,W,SP=A[0],int(A[1]),int(A[2]);S.render.resolution_x=W;S.render.resolution_y=W*16//9;S.cycles.samples=SP;os.makedirs(A[3],exist_ok=True)
if mode=='still':TS=[float(x) for x in A[4:]]
else:
    a,b,fps,step=int(A[4]),int(A[5]),24,int(A[6]) if len(A)>6 else 1;TS=[i/fps for i in range(a,b,step)]
if CUT=='V':
    import json
    from bpy_extras.object_utils import world_to_camera_view as wc
    KA=[(0,(1.1,-4.9,.95)),(2,(-.5,-6.6,1.7)),(4,(-1.1,-3.7,1.75)),(4.3,(-2.7,-5.7,2.35)),(5,(2.2,-4,3.3)),(5.8,(FX-2.1,FY-4,3.1)),(7.4,(FX-.6,FY-3,2.35)),(8.2,(FX-.1,FY-.75,4.4)),(10,(FX,FY,30.5)),(10.7,(FX,FY-1.6,36.8)),(11.9,(FX,FY-7.5,37)),(14.5,(FX,FY-6.6,37))]
    pose(0);bpy.context.view_layer.update();json.dump([[round(c,4) for c in wc(S,cam,Vector(p))[:2]] for _,p in KA],open('path.json','w'))
for t in TS:
    fn=os.path.abspath(f"{A[3]}/{round(t*24):04d}.jpg")
    if mode!='still' and os.path.exists(fn):continue
    pose(t);bpy.context.view_layer.update();q=time.time();S.render.filepath=fn;bpy.ops.render.render(write_still=True);print('IMG %.2f %.1fs'%(t,time.time()-q),flush=True)
