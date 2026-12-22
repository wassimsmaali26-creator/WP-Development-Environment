import bpy,sys,math,random,os,glob,json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as wc
A=sys.argv[sys.argv.index('--')+1:];W,SP=int(A[0]),int(A[1]);bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;rnd=random.Random(5)
bpy.ops.import_scene.gltf(filepath=glob.glob('obj/a14d471f*.glb')[0]);bpy.context.view_layer.update()
def mat(n,c,r=.4,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r
    for a,v in k.items():p.inputs[a.replace('_',' ')].default_value=v
    return m
em=lambda n,c,e:mat(n,(0,0,0),.5,Emission_Color=(*c,1),Emission_Strength=e)
sc=None
for o in list(s.objects):
    if o.type!='MESH':continue
    if o.name=='Object_4':
        P=[o.matrix_world@v.co for v in o.data.vertices];sc=[min(p.x for p in P),max(p.x for p in P),min(p.z for p in P),max(p.z for p in P),min(P,key=lambda p:p.z).y,max(P,key=lambda p:p.z).y];o.data.materials.clear();o.data.materials.append(em('ecran',(.12,.16,.75),2.2))
    else:
        o.data.materials.clear();o.data.materials.append(em('lettres',(.55,.65,1),1.6) if o.name in['Object_%d'%i for i in range(9,20)] else mat('alu',(.055,.06,.075),.33,Metallic=.9))
def box(d,l,m,bev=.02,rot=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=(0,0,rot));o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;o.data.materials.append(m);return o
wood=mat('bois',(.05,.022,.012),.3,Coat_Weight=.5,Coat_Roughness=.15);n=wood.node_tree.nodes;l=wood.node_tree.links;t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.4;t.inputs['Detail'].default_value=8;c=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.5,7,1);l.new(c.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],t.inputs['Vector']);cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[0].color=(.018,.008,.006,1);cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[1].color=(.12,.05,.025,1);l.new(t.outputs[0],cr.inputs[0]);l.new(cr.outputs[0],n['Principled BSDF'].inputs['Base Color'])
X=.55;D=.80
box((14,6,.3),(X,-1.6,D-.15),wood);wall=mat('mur',(.018,.02,.045),.65);box((30,.2,16),(X,3.2,4),wall)
for i in range(16):box((.34,.16,12),(X-5.2+i*.7,3.05,5),mat('latte',(.022,.024,.055),.5),.03)
box((.05,.05,9),(X-2.05,2.9,5),em('led1',(.28,.2,1),16),.01);box((.05,.05,9),(X+2.15,2.9,5),em('led2',(1,.28,.1),12),.01)
box((3.7,.7,.09),(X,2.6,5.0),wood)
glass=mat('v',(.9,.95,1),.05,Transmission_Weight=.9)
for i,(h,cc) in enumerate(((.55,(.8,.4,.05)),(.8,(.1,.2,.7)),(.45,(.6,.08,.1)),(.7,(.7,.65,.6)),(.5,(.1,.45,.2)))):box((.22,.4,h),(X-1.4+i*.27,2.55,5.05+h/2),mat('livre%d'%i,cc,.5),.015)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.26,location=(X+1.1,2.5,5.32));bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(em('lampe',(1,.55,.22),7))
# tasse, souris, telephone
bpy.ops.mesh.primitive_cylinder_add(radius=.2,depth=.42,location=(X-1.38,-3.15,D+.21),vertices=64);o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=.03;b.segments=4;bpy.ops.object.shade_auto_smooth();o.data.materials.append(mat('tasse',(.05,.10,.75),.15,Coat_Weight=1))
bpy.ops.mesh.primitive_cylinder_add(radius=.165,depth=.01,location=(X-1.38,-3.15,D+.424),vertices=64);bpy.context.object.data.materials.append(mat('cafe',(.03,.012,.005),.05,Coat_Weight=1))
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(X+1.36,-3.45,D+.05),segments=48,ring_count=24);o=bpy.context.object;o.scale=(.15,.25,.09);bpy.ops.object.shade_smooth();o.data.materials.append(mat('souris',(.5,.52,.6),.25,Coat_Weight=1))
def L(loc,en,sz,col,tg):
    q=bpy.data.lights.new('l','AREA');q.energy=en;q.size=sz;q.color=col;o=bpy.data.objects.new('l',q);o.location=loc;o.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o)
L((X-4,-3,4.5),70,1.5,(.45,.4,1),(X,-2,1));L((X+4,-2,4),80,1.2,(1,.5,.25),(X,-2,1));L((X,-6,6.5),40,3,(.75,.82,1),(X,-2.5,1));L((X,1.2,3.6),35,2,(.4,.45,1),(X,3,4))
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.025,.07,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
cam=bpy.data.objects.new('k',bpy.data.cameras.new('k'));s.collection.objects.link(cam);s.camera=cam;cam.data.sensor_fit='HORIZONTAL';cam.data.lens=62;cam.location=(X,-8.2,3.35);cam.rotation_euler=(Vector((X,-1.2,2.0))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.dof.use_dof=True;cam.data.dof.focus_distance=7.4;cam.data.dof.aperture_fstop=.9
s.render.engine='CYCLES';s.cycles.samples=SP;s.cycles.use_denoising=True;s.cycles.sample_clamp_indirect=5;s.render.resolution_x=W;s.render.resolution_y=W*16//9;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.3;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
bpy.context.view_layer.update();x0,x1,z0,z1,yb,yt=sc
json.dump([[wc(s,cam,Vector(p)).x,1-wc(s,cam,Vector(p)).y] for p in((x0,yt,z1),(x1,yt,z1),(x1,yb,z0),(x0,yb,z0))],open('pc/coins.json','w'))
s.render.filepath=os.path.abspath(A[2]);bpy.ops.render.render(write_still=True);print('OK')
