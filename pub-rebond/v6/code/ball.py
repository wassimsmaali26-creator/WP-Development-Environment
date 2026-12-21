import bpy,math
from mathutils import Vector
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
s=bpy.context.scene
bpy.ops.mesh.primitive_uv_sphere_add(segments=128,ring_count=64,radius=1);b=bpy.context.object;bpy.ops.object.shade_smooth()
m=bpy.data.materials.new('b');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF']
p.inputs['Base Color'].default_value=(.035,.09,1,1);p.inputs['Roughness'].default_value=.22;p.inputs['Coat Weight'].default_value=1;p.inputs['Coat Roughness'].default_value=.03
p.inputs['Emission Color'].default_value=(.03,.08,1,1);p.inputs['Emission Strength'].default_value=.25
b.data.materials.append(m)
def L(loc,e,sx,sy,c):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=c;o=bpy.data.objects.new('l',l);o.location=loc;s.collection.objects.link(o);o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
L((-2.6,-3,3.4),420,2,1.2,(1,1,1));L((3.2,1.6,.6),500,.6,3,(.55,.65,1));L((-3.2,1.8,-1),260,.6,3,(.6,.4,1));L((0,-1,-4),90,3,3,(.3,.45,1))
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.09,1)
c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));s.collection.objects.link(c);s.camera=c;c.location=(0,-9,0);c.rotation_euler=(math.pi/2,0,0);c.data.lens=150
s.render.engine='CYCLES';s.cycles.samples=96;s.cycles.use_denoising=True;s.render.film_transparent=True;s.render.resolution_x=s.render.resolution_y=640
s.view_settings.view_transform='Standard';s.render.image_settings.color_mode='RGBA';s.render.filepath='ad/assets/ball.png';bpy.ops.render.render(write_still=True)
