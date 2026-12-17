# Smartphone générique (format 6,1") — titane, verre noir, écran en découpe (holdout) pour l'appli HTML.
# Usage: bpyenv/bin/python phone.py -- OUTDIR SAMPLES W H   (env SPIN=N frames, FR=a,b)
import bpy, bmesh, sys, math, os, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
OUT=argv[0]; SAMP=int(argv[1]); RW=int(argv[2]); RH=int(argv[3])
os.makedirs(OUT,exist_ok=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
sc=bpy.context.scene
W,H,D,R=.0706,.1466,.0083,.0105          # body
SW,SH,SR=.0646,.1406,.0088               # screen (active area)
def rrect(w,h,r,n=16):
    pts=[]
    for cx,cy,a0 in [(w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)]:
        for i in range(n+1):
            a=math.radians(a0+90*i/n);pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return pts
def slab(name,w,h,r,d,y0,n=16):
    me=bpy.data.meshes.new(name);bm=bmesh.new()
    vs=[bm.verts.new((x,y0,z)) for x,z in rrect(w,h,r,n)]
    f=bm.faces.new(vs);ex=bmesh.ops.extrude_face_region(bm,geom=[f])
    for v in ex['geom']:
        if isinstance(v,bmesh.types.BMVert): v.co.y+=d
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bm.to_mesh(me);bm.free();ob=bpy.data.objects.new(name,me);sc.collection.objects.link(ob);return ob
def pbsdf(name,**kw):
    m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF']
    for k,v in kw.items(): p.inputs[k].default_value=v
    return m
ti=pbsdf('titanium',**{'Base Color':(.16,.165,.19,1),'Metallic':1,'Roughness':.3,'Anisotropic':.5})
gl=pbsdf('frontglass',**{'Base Color':(.004,.004,.006,1),'Roughness':.03,'Coat Weight':1,'Coat Roughness':.02})
bk=pbsdf('backglass',**{'Base Color':(.05,.055,.07,1),'Roughness':.45})
ho=bpy.data.materials.new('screen');ho.use_nodes=True;nt=ho.node_tree
nt.nodes.remove(nt.nodes['Principled BSDF']);h=nt.nodes.new('ShaderNodeHoldout')
nt.links.new(h.outputs[0],nt.nodes['Material Output'].inputs['Surface'])
# body: titanium frame, then front and back glass
body=slab('Body',W,H,R,D,-D/2)
for m in (ti,gl,bk): body.data.materials.append(m)
for p in body.data.polygons:
    p.material_index=1 if p.normal.y<-.9 else (2 if p.normal.y>.9 else 0); p.use_smooth=abs(p.normal.y)<.9
bv=body.modifiers.new('bev','BEVEL');bv.width=.0016;bv.segments=8;bv.limit_method='ANGLE';bv.material=0;bv.harden_normals=True
wn=body.modifiers.new('wn','WEIGHTED_NORMAL');wn.keep_sharp=True
scr=slab('Screen',SW,SH,SR,.00005,-D/2-.00012,24);scr.data.materials.append(ho)
# buttons: action + volume (left), power (right)
def btn(name,x,z,h,side):
    o=slab(name,.0012,h,.0005,.0032,-.0016,6);o.rotation_euler=(0,0,0)
    o.location=(side*(W/2+.0003),0,z);o.data.materials.append(ti)
    m=o.modifiers.new('b','BEVEL');m.width=.0004;m.segments=4;return o
bts=[btn('Act',-1,.040,.009,-1),btn('VolU',-1,.024,.016,-1),btn('VolD',-1,.006,.016,-1),btn('Pwr',1,.020,.024,1)]
for o in bts: o.location.x=(W/2+.0002)*(1 if o.name=='Pwr' else -1)
piv=bpy.data.objects.new('Piv',None);sc.collection.objects.link(piv)
for o in [body,scr]+bts: o.parent=piv
# lights: two tall strips for edge lines, soft top, cool rim
def light(name,loc,power,sx,sy,col=(1,1,1),tgt=(0,0,0)):
    L=bpy.data.lights.new(name,'AREA');L.energy=power;L.shape='RECTANGLE';L.size=sx;L.size_y=sy;L.color=col
    o=bpy.data.objects.new(name,L);o.location=loc;sc.collection.objects.link(o)
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
light('StripL',(-.25,-.12,.02),9,.03,.6,(.8,.86,1))
light('StripR',(.25,-.10,.05),7,.03,.6,(.85,.88,1))
light('Top',(0,-.15,.35),4,.4,.15)
light('Rim',(0,.3,.1),6,.3,.3,(.45,.55,1))
w=bpy.data.worlds.new('W');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs['Color'].default_value=(.02,.025,.06,1)
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=SAMP;sc.cycles.use_denoising=True
sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
sc.render.resolution_x,sc.render.resolution_y=RW,RH;sc.view_settings.view_transform='AgX'
cam=bpy.data.objects.new('Cam',bpy.data.cameras.new('Cam'));sc.collection.objects.link(cam);sc.camera=cam
cam.data.lens=85;cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=24
cam.location=(0,-.85,0);cam.rotation_euler=(math.radians(90),0,0)
# ---- frames
SPIN=int(os.environ.get('SPIN','1'));F0,F1=(int(x) for x in os.environ.get('FR','0,%d'%SPIN).split(','))
RZ0,RZ1=(float(x) for x in os.environ.get('RZ','-16,16').split(','))
EX=.0006  # app rect a bit larger than the hole: edges hide under the bezel
quads={}
for i in range(F0,F1):
    u=i/max(1,SPIN-1);rz=RZ0+(RZ1-RZ0)*(.5-.5*math.cos(math.pi*u))
    rx=float(os.environ.get('RX','4'))*math.sin(math.pi*u)
    piv.rotation_euler=(math.radians(rx),0,math.radians(rz))
    bpy.context.view_layer.update()
    q=[]
    for x,z in [(-SW/2-EX,SH/2+EX),(SW/2+EX,SH/2+EX),(SW/2+EX,-SH/2-EX),(-SW/2-EX,-SH/2-EX)]:
        p=world_to_camera_view(sc,cam,piv.matrix_world@Vector((x,-D/2-.00013,z)));q.append([round(p.x,6),round(1-p.y,6)])
    quads[i]=q
    sc.render.filepath='%s/%04d.png'%(OUT,i);bpy.ops.render.render(write_still=True);print('frame',i,flush=True)
qf='%s/quads.json'%OUT
old=json.load(open(qf)) if os.path.exists(qf) else {}
old.update({str(k):v for k,v in quads.items()});json.dump(old,open(qf,'w'))
