import bpy,math
from mathutils import Vector
def reset():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
s=bpy.context.scene
def mat(c,r=.3,metal=0,tr=0,coat=0):
    m=bpy.data.materials.new('m');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=metal;p.inputs['Transmission Weight'].default_value=tr;p.inputs['Coat Weight'].default_value=coat;return m
def lathe(pts,m,loc=(0,0,0)):
    me=bpy.data.meshes.new('l');N=96;v=[];f=[]
    for r,z in pts:
        for k in range(N): a=k/N*2*math.pi;v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(len(pts)-1):
        for k in range(N): f.append((i*N+k,i*N+(k+1)%N,(i+1)*N+(k+1)%N,(i+1)*N+k))
    me.from_pydata(v,[],f);me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new('l',me);o.location=loc;s.collection.objects.link(o)
    b=o.modifiers.new('b','BEVEL');b.width=.02;b.segments=3;b.limit_method='ANGLE';b.angle_limit=.6;return o
def cyl(r,z0,z1,m,**k): return lathe([(0,z0),(r,z0),(r,z1),(0,z1)],m,**k)
def L(loc,e,sx,sy,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=c;o=bpy.data.objects.new('l',l);o.location=loc;s.collection.objects.link(o);o.rotation_euler=(Vector((0,0,.9))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def scene(name,bg,build):
    reset();build()
    bpy.ops.mesh.primitive_plane_add(size=40);bpy.context.object.data.materials.append(mat(bg,.5))
    bpy.ops.mesh.primitive_plane_add(size=40,location=(0,7,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat(bg,.6))
    L((-3.5,-2,4),420,1.5,2.5);L((3.5,0,2),240,.6,3,(.7,.78,1));L((0,-4,5),120,3,2)
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.3,.34,.5,1);w.node_tree.nodes['Background'].inputs[1].default_value=.5
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));s.collection.objects.link(c);s.camera=c;c.location=(0,-9,2.3);c.rotation_euler=(Vector((0,0,.98))-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=85
    s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=True;s.render.resolution_x=480;s.render.resolution_y=600;s.view_settings.view_transform='AgX'
    s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=92;s.render.filepath=f'ad/assets/{name}.jpg';bpy.ops.render.render(write_still=True)
def can():
    cyl(.52,.08,1.75,mat((.02,.05,.75),.25,.3));lathe([(.44,0),(.52,.09)],mat((.8,.8,.85),.2,1));lathe([(.52,1.74),(.43,1.86),(.43,1.9),(.4,1.9),(.4,1.84),(0,1.84)],mat((.8,.8,.85),.2,1))
    cyl(.525,.75,1.1,mat((.9,.92,1),.3))
def jar():
    cyl(.85,0,.75,mat((.86,.88,.95),.15,0,0,1));cyl(.87,.78,1.2,mat((.015,.02,.06),.3))
def dropper():
    cyl(.5,0,1.15,mat((.35,.1,.02),.05,0,.6,1));lathe([(.5,1.13),(.2,1.32),(.2,1.42)],mat((.35,.1,.02),.05,0,.6));cyl(.24,1.42,1.7,mat((.02,.02,.025),.4));lathe([(.15,1.7),(.16,1.95),(.1,2.12),(0,2.15)],mat((.02,.02,.025),.6));cyl(.505,.3,.85,mat((.93,.93,.96),.5))
def candle():
    lathe([(0,0),(.62,0),(.62,1.05),(.57,1.05),(.57,.8),(0,.8)],mat((.9,.9,.94),.35,0,0,.5));cyl(.02,.8,.98,mat((.05,.05,.05),.8))
    f=lathe([(0,.95),(.05,1.03),(.055,1.12),(.03,1.25),(0,1.36)],mat((1,.5,.1)));p=f.data.materials[0].node_tree.nodes['Principled BSDF'];p.inputs['Emission Color'].default_value=(1,.45,.1,1);p.inputs['Emission Strength'].default_value=14

scene('can',(.72,.76,.95),can)
scene('jar',(.05,.1,.8),jar)
scene('drop',(.8,.8,.86),dropper)
scene('candle',(.03,.04,.12),candle)
