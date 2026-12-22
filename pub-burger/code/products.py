import bpy,sys,math,random,os,glob
from mathutils import Vector,Matrix
A=sys.argv[sys.argv.index('--')+1:];W,SP=int(A[0]),int(A[1])
C={'basket':('8980127f',(0,0,.62),(.20,.03,.55),(.75,1,.12),(.45,.1,1),1.55),'parfum':('c6de4b72',(0,0,-.35),(.42,.13,.02),(1,.62,.2),(1,.3,.08),1.35),'sac':('dcc5c73c',(0,0,.4),(.30,.015,.10),(1,.72,.72),(1,.25,.5),1.5),
'bague':('052e699d',(0,0,.5),(.02,.05,.22),(.6,.75,1),(.35,.2,1),1.15),'lunettes':('00d1cb5a',(0,0,.35),(.012,.045,.085),(1,.78,.4),(1,.55,.15),1.3),'casque':('b12a7fb7',(0,0,.5),(.01,.07,.30),(.35,.65,1),(.1,.9,1),1.5)}
def mat(n,c,r=.4,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r
    for a,v in k.items():p.inputs[a.replace('_',' ')].default_value=v
    return m
for name in A[2:]:
    pid,rot,bg,key,rim,size=C[name];bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;rnd=random.Random(3)
    bpy.ops.import_scene.gltf(filepath=glob.glob('obj/'+pid+'*.glb')[0]);bpy.context.view_layer.update()
    ms=[o for o in s.objects if o.type=='MESH']
    if name=='casque':
        for o in list(ms):
            zs=[(o.matrix_world@v.co).z for v in o.data.vertices]
            if max(zs)-min(zs)>.4 or min(zs)<sorted((o2.matrix_world@v.co).z for o2 in ms for v in o2.data.vertices)[0]+.02:ms.remove(o);bpy.data.objects.remove(o)
    P=[o.matrix_world@Vector(c) for o in ms for c in o.bound_box];lo=Vector([min(p[i] for p in P) for i in range(3)]);hi=Vector([max(p[i] for p in P) for i in range(3)]);k=size*1.25/max(hi-lo);ct=(lo+hi)/2
    e=bpy.data.objects.new('e',None);s.collection.objects.link(e)
    for o in [o for o in s.objects if o.parent is None and o is not e]:o.parent=e
    e.matrix_world=Matrix.Translation((0,0,1.35))@Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation({'basket':-.28,'lunettes':-.1,'bague':.25,'parfum':-.1}.get(name,.06),4,'Y')@Matrix.Scale(k,4)@Matrix.Translation(-ct)
    if name=='bague':
        for o in ms:
            m=mat('d',(1,1,1),0,Transmission_Weight=1,IOR=2.2) if 'diamond' in o.name else mat('or',(1,.62,.25),.12,Metallic=1)
            o.data.materials.clear();o.data.materials.append(m)
    # decor : cyclo + socle mouille
    bg=tuple(x*.55 for x in bg);bm=mat('fond',bg,.55);pts=[(-6,-6,0),(6,-6,0)]+[];v=[];f=[];N=24
    prof=[(-7,0)]+[(2.2+2*math.sin(a/N*math.pi/2),2-2*math.cos(a/N*math.pi/2)) for a in range(N+1)]+[(4.2,9)]
    for y,z in prof:v+=[(-9,y,z),(9,y,z)]
    f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)];me=bpy.data.meshes.new('c');me.from_pydata(v,[],f)
    for q in me.polygons:q.use_smooth=True
    me.materials.append(bm);s.collection.objects.link(bpy.data.objects.new('c',me))
    for r,h,z in((1.0,.16,.08),(.78,.14,.23)):
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(0,0,z),vertices=128);o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=.025;b.segments=4;bpy.ops.object.shade_auto_smooth();o.data.materials.append(mat('socle',tuple(min(1,x*.8+.03) for x in bg),.12,Coat_Weight=1,Coat_Roughness=.03))
    bpy.ops.mesh.primitive_torus_add(major_radius=1.02,minor_radius=.014,location=(0,0,.17),major_segments=128);bpy.context.object.data.materials.append(mat('neon',rim,.3,Emission_Color=(*rim,1),Emission_Strength=5))
    bpy.ops.mesh.primitive_torus_add(major_radius=1.28,minor_radius=.02,location=(0,1.3,1.5),rotation=(math.pi/2,0,0),major_segments=160);bpy.context.object.data.materials.append(mat('neon2',rim,.3,Emission_Color=(*rim,1),Emission_Strength=5))
    g1=mat('bulle',tuple(.5+.5*x for x in key),.02,Transmission_Weight=1,IOR=1.35);g2=mat('perle',key,.15,Coat_Weight=1,Metallic=.3)
    for i in range(44):
        a=rnd.random()*6.28;d=rnd.uniform(.95,2.0);y=math.sin(a)*d;r=.018+.07*rnd.random()**3;bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(math.cos(a)*d*.62,y,rnd.uniform(.35,2.9)),segments=24,ring_count=14);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(g1 if i%3 else g2)
    def L(loc,en,sz,col,tg=(0,0,1.3)):
        l=bpy.data.lights.new('l','AREA');l.energy=en;l.size=sz;l.color=col;o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o)
    L((-2.6,-3,3.6),230,1.6,tuple(.55+.45*x for x in key));L((3,-2,2),90,2.4,(1,.95,.9));L((2.4,2.4,3),260,1.0,rim);L((-2.6,2.2,2.2),200,1.0,key);L((0,-1,5.5),110,2.2,(1,1,1))
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*[.3+.4*x for x in bg],1);w.node_tree.nodes['Background'].inputs[1].default_value=.25
    cam=bpy.data.objects.new('k',bpy.data.cameras.new('k'));s.collection.objects.link(cam);s.camera=cam;cam.data.lens=62;cam.location=(0,-7.4,1.75);cam.rotation_euler=(Vector((0,0,1.28))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.dof.use_dof=True;cam.data.dof.focus_distance=7.2;cam.data.dof.aperture_fstop=1.2
    s.render.engine='CYCLES';s.cycles.samples=SP;s.cycles.use_denoising=True;s.cycles.max_bounces=10;s.cycles.sample_clamp_indirect=6;s.render.resolution_x=W;s.render.resolution_y=W*16//9;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=94
    s.render.filepath=os.path.abspath(f'prod/{name}.jpg');bpy.ops.render.render(write_still=True);print('OK',name,flush=True)
