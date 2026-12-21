# Flacon Monolithe B1 — matières réelles. Usage: bpyenv/bin/python parfum.py -- OUT SAMPLES W H [AZ]
import bpy, bmesh, sys, math
from mathutils import Vector
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
OUT=argv[0] if argv else 'p'; SAMP=int(argv[1]) if len(argv)>1 else 64
RW=int(argv[2]) if len(argv)>2 else 540; RH=int(argv[3]) if len(argv)>3 else 960; AZ=float(argv[4]) if len(argv)>4 else 28
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
sc=bpy.context.scene
BW,BD,BH=.060,.036,.120; CW,CH=.023,.047; NR,NH=.0075,.006
WALL,BASE,TOP=.0045,.010,.009; FILL=.62
def boxmesh(name,w,d,h,z0):
    me=bpy.data.meshes.new(name);bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector((v.co.x*w,v.co.y*d,v.co.z*h+z0+h/2))
    bm.to_mesh(me);bm.free();ob=bpy.data.objects.new(name,me);sc.collection.objects.link(ob);return ob
def bevel(ob,w,seg):
    m=ob.modifiers.new('bev','BEVEL');m.width=w;m.segments=seg;m.limit_method='ANGLE'
    for p in ob.data.polygons: p.use_smooth=True
def apply_all(ob):
    with bpy.context.temp_override(object=ob,active_object=ob,selected_objects=[ob]):
        for m in list(ob.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
# glass body with a real cavity
body=boxmesh('Body',BW,BD,BH,0);bevel(body,.007,10)
cav=boxmesh('Cav',BW-2*WALL,BD-2*WALL,BH-BASE-TOP,BASE);bevel(cav,.004,8)
apply_all(cav)
b=body.modifiers.new('cut','BOOLEAN');b.operation='DIFFERENCE';b.object=cav;b.solver='EXACT'
cav.hide_render=True;cav.hide_viewport=True
apply_all(body)
for p in body.data.polygons: p.use_smooth=True
body.data.shade_auto_smooth(angle=math.radians(40)) if hasattr(body.data,'shade_auto_smooth') else None
# liquid: inside the cavity, 0.15 mm smaller
LG=.00015;lh=(BH-BASE-TOP)*FILL
liq=boxmesh('Liquid',BW-2*WALL-2*LG,BD-2*WALL-2*LG,lh,BASE+LG);bevel(liq,.0038,8);apply_all(liq)
for p in liq.data.polygons: p.use_smooth=True
# neck collar + cap
neck=bpy.data.objects.new('Neck',bpy.data.meshes.new('Neck'));sc.collection.objects.link(neck)
bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=64,radius1=NR,radius2=NR,depth=NH)
for v in bm.verts: v.co.z+=BH+NH/2-.0005
bm.to_mesh(neck.data);bm.free()
for p in neck.data.polygons: p.use_smooth=True
cap=boxmesh('Cap',CW,CW,CH,BH+NH-.0015);bevel(cap,.0022,6)
# engraved name
cu=bpy.data.curves.new('Name','FONT');cu.body='NOCTURNE';cu.size=.0058;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.00012
try: cu.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf')
except Exception: pass
cu.space_character=1.9
txt=bpy.data.objects.new('Name',cu);sc.collection.objects.link(txt)
txt.visible_transmission=False;txt.visible_glossy=False;txt.rotation_euler=(math.radians(90),0,0);txt.location=(0,-BD/2-.00008,BH*.70)
# ---- materials
def pbsdf(name,**kw):
    m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF']
    for k,v in kw.items(): p.inputs[k].default_value=v
    return m
import os
GD=float(os.environ.get('GDENS','60'));GC=tuple(float(x) for x in os.environ.get('GCOL','.10,.14,.42').split(','))
glass=pbsdf('glass',**{'Base Color':(1,1,1,1),'Roughness':.0,'IOR':1.5,'Transmission Weight':1.0})
gt=glass.node_tree;gv=gt.nodes.new('ShaderNodeVolumeAbsorption');gv.inputs['Color'].default_value=(*GC,1);gv.inputs['Density'].default_value=GD
gt.links.new(gv.outputs[0],gt.nodes['Material Output'].inputs['Volume'])
lq=pbsdf('liquid',**{'Base Color':(1,1,1,1),'Roughness':.0,'IOR':1.36,'Transmission Weight':1.0})
nt=lq.node_tree;va=nt.nodes.new('ShaderNodeVolumeAbsorption');va.inputs['Color'].default_value=(.78,.30,1.0,1);va.inputs['Density'].default_value=70
nt.links.new(va.outputs[0],nt.nodes['Material Output'].inputs['Volume'])
capm=pbsdf('cap',**{'Base Color':(.012,.012,.014,1),'Roughness':.42})
metal=pbsdf('metal',**{'Base Color':(.85,.85,.88,1),'Metallic':1.0,'Roughness':.18})
frost=pbsdf('frost',**{'Base Color':(.95,.95,1,1),'Roughness':.55,'Transmission Weight':.6,'IOR':1.5})
for o,m in [(body,glass),(liq,lq),(cap,capm),(neck,metal),(txt,frost)]:
    o.data.materials.clear();o.data.materials.append(m)
# ---- studio: dark navy, glossy floor, strip lights for glass edges
fl=boxmesh('Floor',4,4,.001,-.001)
flm=pbsdf('floor',**{'Base Color':(.003,.004,.012,1),'Roughness':.35});fl.data.materials.append(flm)
bd=bpy.data.objects.new('Back',bpy.data.meshes.new('Back'));sc.collection.objects.link(bd)
bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=1.2);bm.to_mesh(bd.data);bm.free()
bd.rotation_euler=(math.radians(90),0,0);bd.location=(0,.9,.6)
bkm=bpy.data.materials.new('back');bkm.use_nodes=True;n=bkm.node_tree.nodes;l=bkm.node_tree.links
em=n.new('ShaderNodeEmission');tc=n.new('ShaderNodeTexCoord');gr=n.new('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL'
mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.2,1.2,1.2)
cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.004,.006,.02,1);cr.color_ramp.elements[1].color=(.06,.09,.32,1)
l.new(tc.outputs['Object'],mp.inputs['Vector']);l.new(mp.outputs[0],gr.inputs['Vector']);l.new(gr.outputs['Color'],cr.inputs['Fac'])
l.new(cr.outputs['Color'],em.inputs['Color']);em.inputs['Strength'].default_value=1.0
l.new(em.outputs[0],n['Material Output'].inputs['Surface']);n.remove(n['Principled BSDF']);bd.data.materials.append(bkm)
def light(name,loc,power,sx,sy,col=(1,1,1),tgt=(0,0,.07)):
    L=bpy.data.lights.new(name,'AREA');L.energy=power*.1;L.shape='RECTANGLE';L.size=sx;L.size_y=sy;L.color=col
    o=bpy.data.objects.new(name,L);o.location=loc;sc.collection.objects.link(o)
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
light('StripL',(-.32,.10,.12),30,.03,.5,(.85,.88,1))
light('StripR',(.32,.10,.12),30,.03,.5,(.85,.88,1))
light('Top',(0,-.05,.5),6,.4,.25)
light('Key',(-.3,-.35,.2),5,.25,.35)
light('Glow',(0,.25,.09),3,.12,.12,(.55,.4,1),(0,0,.06))
w=bpy.data.worlds.new('W');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs['Color'].default_value=(.01,.012,.03,1)
# ---- render
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=SAMP;sc.cycles.use_denoising=True
try: sc.cycles.denoiser='OPENIMAGEDENOISE'
except Exception: pass
sc.cycles.max_bounces=24;sc.cycles.transmission_bounces=24;sc.cycles.glossy_bounces=12;sc.cycles.volume_bounces=4;sc.cycles.caustics_refractive=False
sc.render.resolution_x,sc.render.resolution_y=RW,RH;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Punchy' if 'AgX - Punchy' in [x.name for x in []] else 'None'
cam=bpy.data.objects.new('Cam',bpy.data.cameras.new('Cam'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.lens=85
cam.data.dof.use_dof=True;cam.data.dof.focus_distance=.62;cam.data.dof.aperture_fstop=5.6
tgt=Vector((0,0,.082));d=.62;a,e=math.radians(AZ),math.radians(8)
cam.location=tgt+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*d
cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
SPIN=int(os.environ.get('SPIN','0'))
if SPIN:
    # turntable: the bottle turns, camera and lights stay; transparent film for the ad
    piv=bpy.data.objects.new('Piv',None);sc.collection.objects.link(piv)
    for o in (body,liq,neck,cap,txt): o.parent=piv
    for o in (fl,bd): o.visible_camera=False;o.visible_transmission=False
    sc.render.film_transparent=True;sc.cycles.film_transparent_glass=True
    sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
    R0,R1=(float(x) for x in os.environ.get('ROT','-35,55').split(','))
    F0,F1=(int(x) for x in os.environ.get('FR','0,%d'%SPIN).split(','))
    for i in range(F0,F1):
        piv.rotation_euler=(0,0,math.radians(R0+(R1-R0)*i/(SPIN-1)))
        sc.render.filepath='%s/%04d.png'%(OUT,i);bpy.ops.render.render(write_still=True);print('frame',i,flush=True)
else:
    sc.render.filepath=OUT+'.png';bpy.ops.render.render(write_still=True);print('done')
