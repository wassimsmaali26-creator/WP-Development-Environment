# Flacon Monolithe B1 — blockout clay, 3 vues. Usage: bpyenv/bin/python blockout.py -- OUT_PREFIX SAMPLES
import bpy, bmesh, sys, math
from mathutils import Vector
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
OUT=argv[0] if argv else 'bo'; SAMP=int(argv[1]) if len(argv)>1 else 32
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
sc=bpy.context.scene
# ---- dimensions (m): body 6 x 3.6 x 12 cm, cap 2.3 x 2.3 x 4.7 cm
BW,BD,BH=.060,.036,.120; CW,CH=.023,.047; NR,NH=.0075,.006
def box(name,w,d,h,z0,bev,seg=5):
    me=bpy.data.meshes.new(name);bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector((v.co.x*w,v.co.y*d,v.co.z*h+z0+h/2))
    bm.to_mesh(me);bm.free();ob=bpy.data.objects.new(name,me);sc.collection.objects.link(ob)
    m=ob.modifiers.new('bev','BEVEL');m.width=bev;m.segments=seg;m.limit_method='ANGLE'
    for p in me.polygons: p.use_smooth=True
    return ob
body=box('Body',BW,BD,BH,0,.007,8)
neck=bpy.data.objects.new('Neck',bpy.data.meshes.new('Neck'));sc.collection.objects.link(neck)
bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=48,radius1=NR,radius2=NR,depth=NH);
for v in bm.verts: v.co.z+=BH+NH/2-.001
bm.to_mesh(neck.data);bm.free()
cap=box('Cap',CW,CW,CH,BH+NH-.002,.0025,6)
# engraved name (slightly raised text on the front face for the blockout)
cu=bpy.data.curves.new('Name','FONT');cu.body='NOCTURNE';cu.size=.0058;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.0002
try: cu.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf')
except Exception: pass
cu.space_character=1.9
txt=bpy.data.objects.new('Name',cu);sc.collection.objects.link(txt)
txt.rotation_euler=(math.radians(90),0,0);txt.location=(0,-BD/2-.0002,BH*.70)
# ---- clay material
mat=bpy.data.materials.new('clay');mat.use_nodes=True;b=mat.node_tree.nodes['Principled BSDF']
b.inputs['Base Color'].default_value=(.55,.55,.56,1);b.inputs['Roughness'].default_value=.55
dark=bpy.data.materials.new('dark');dark.use_nodes=True;d=dark.node_tree.nodes['Principled BSDF']
d.inputs['Base Color'].default_value=(.06,.06,.065,1);d.inputs['Roughness'].default_value=.6
for o,m in [(body,mat),(neck,mat),(cap,dark),(txt,dark)]: o.data.materials.append(m)
# ---- ground + lights + world
g=bpy.data.objects.new('Ground',bpy.data.meshes.new('G'));sc.collection.objects.link(g)
bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=20);bm.to_mesh(g.data);bm.free();g.data.materials.append(mat)
def light(name,typ,loc,power,size=.3):
    L=bpy.data.lights.new(name,typ);L.energy=power
    if typ=='AREA':L.size=size
    o=bpy.data.objects.new(name,L);o.location=loc;sc.collection.objects.link(o)
    o.rotation_euler=(Vector((0,0,.08))-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
light('Key','AREA',(-.35,-.4,.45),14,.35);light('Fill','AREA',(.45,-.3,.2),4,.5);light('Rim','AREA',(.1,.45,.35),16,.3)
w=bpy.data.worlds.new('W');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs['Color'].default_value=(.18,.18,.19,1);w.node_tree.nodes['Background'].inputs['Strength'].default_value=.25
# ---- render
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=SAMP;sc.cycles.use_denoising=True
sc.render.resolution_x,sc.render.resolution_y=540,960;sc.view_settings.view_transform='AgX'
cam=bpy.data.objects.new('Cam',bpy.data.cameras.new('Cam'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.lens=85
tgt=Vector((0,0,.085))
for i,(az,el) in enumerate([(0,6),(35,14),(90,6)]):
    d=.62;a,e=math.radians(az),math.radians(el)
    cam.location=tgt+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*d
    cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=f'{OUT}_{i}.png';bpy.ops.render.render(write_still=True)
print('done')
