import bpy, bmesh, math, sys, os
from mathutils import Vector
argv=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
OUT=argv[0] if argv else '/tmp/can.png'; SAMPLES=int(argv[1]) if len(argv)>1 else 96
D=os.path.dirname(os.path.abspath(__file__))
# clean
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
for c in (bpy.data.meshes,bpy.data.materials,bpy.data.lights,bpy.data.cameras,bpy.data.images):
    for b in list(c): c.remove(b)
sc=bpy.context.scene
# ---------- can profile (metres): slim 250 ml, d=53 mm, h=134 mm
R=0.0265; Z0,Z1=0.004,0.131   # label band (print covers body + neck)
P=[(0.0001,0.0055),(0.010,0.0050),(0.0175,0.0030),(0.0215,0.0002),(0.0235,0.0),(0.0250,0.0010),(0.0259,0.0025),(R,Z0),
   (R,0.040),(R,0.080),(R,0.119),(R,0.1205),(0.0261,0.1235),(0.0248,0.1278),(0.0235,Z1),(0.0233,0.1325),(0.0237,0.1336),(0.0240,0.1343),
   (0.0236,0.1349),(0.0229,0.1345),(0.0224,0.1330),(0.0222,0.1305),(0.0212,0.1298),(0.0001,0.1298)]
N=160
me=bpy.data.meshes.new('can');bm=bmesh.new();uv=bm.loops.layers.uv.new('UVMap')
rings=[[bm.verts.new((r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),z)) for i in range(N)] for r,z in P]
bm.verts.ensure_lookup_table()
for k in range(len(P)-1):
    zl=(P[k][1]+P[k+1][1])/2; lab=Z0-1e-6<=P[k][1]<=Z1+1e-6 and Z0-1e-6<=P[k+1][1]<=Z1+1e-6 and P[k+1][1]>P[k][1]-1e-9 and P[k][1]>=Z0-1e-6 and zl>Z0 and min(P[k][0],P[k+1][0])>0.0234
    for i in range(N):
        j=(i+1)%N
        f=bm.faces.new((rings[k][i],rings[k][j],rings[k+1][j],rings[k+1][i]))
        f.material_index=0 if lab else 1; f.smooth=True
        for lp in f.loops:
            v=lp.vert; ii=rings[k].index(v) if v in rings[k] else rings[k+1].index(v)
            u=ii/N
            if ii==0 and (i==N-1): u=1.0
            z=v.co.z; lp[uv].uv=(u,(z-Z0)/(Z1-Z0)) if lab else (u,z/0.135)
bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
bm.to_mesh(me);bm.free()
can=bpy.data.objects.new('Can',me);sc.collection.objects.link(can)
# ---------- pull tab (thin rounded plate) + opening score line
def rounded_plate(name,w,h,r,th,seg=8):
    bm=bmesh.new();pts=[]
    for cx,cy,a0 in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for s in range(seg+1):
            a=math.radians(a0+90*s/seg);pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    vb=[bm.verts.new((x,y,0)) for x,y in pts];vt=[bm.verts.new((x,y,th)) for x,y in pts]
    bm.faces.new(vb[::-1]);bm.faces.new(vt)
    for i in range(len(pts)):
        j=(i+1)%len(pts);bm.faces.new((vb[i],vb[j],vt[j],vt[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    m=bpy.data.meshes.new(name);bm.to_mesh(m);bm.free();o=bpy.data.objects.new(name,m);sc.collection.objects.link(o);return o
tab=rounded_plate('Tab',0.019,0.011,0.0045,0.0007);tab.location=(0.0035,0,0.1299);tab.rotation_euler=(0,0.03,0)
hole=rounded_plate('Hole',0.0035,0.0062,0.0017,0.0002);hole.location=(0.0006,0,0.1305)
rivet=rounded_plate('Rivet',0.004,0.004,0.0019,0.0005);rivet.location=(-0.0015,0,0.13)
score=rounded_plate('Score',0.0105,0.0145,0.005,0.00012);score.location=(-0.011,0,0.1298)
# ---------- materials
def principled(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;b=n['Principled BSDF'];return m,n,b
lab,n,b=principled('Label')
img=bpy.data.images.load(os.path.join(D,'label.png'));tx=n.new('ShaderNodeTexImage');tx.image=img;tx.interpolation='Cubic'
rimg=bpy.data.images.load(os.path.join(D,'label_rough.png'));rimg.colorspace_settings.name='Non-Color';rt=n.new('ShaderNodeTexImage');rt.image=rimg
mr=n.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=0.0;mr.inputs['To Max'].default_value=1.0
mimg=bpy.data.images.load(os.path.join(D,'label_metal.png'));mimg.colorspace_settings.name='Non-Color';mt=n.new('ShaderNodeTexImage');mt.image=mimg
lk=lab.node_tree.links;lk.new(tx.outputs['Color'],b.inputs['Base Color']);lk.new(rt.outputs['Color'],mr.inputs['Value']);lk.new(mr.outputs['Result'],b.inputs['Roughness'])
lk.new(mt.outputs['Color'],b.inputs['Metallic'])
try: b.inputs['Coat Weight'].default_value=0.25;b.inputs['Coat Roughness'].default_value=0.05
except KeyError: pass
if os.environ.get('DROPS'):
    n=lab.node_tree.nodes; b=n['Principled BSDF']; lk=lab.node_tree.links
    hi=bpy.data.images.load(os.path.join(D,'drops_h.png')); hi.colorspace_settings.name='Non-Color'
    ht=n.new('ShaderNodeTexImage'); ht.image=hi; ht.interpolation='Cubic'
    mi=bpy.data.images.load(os.path.join(D,'drops_mask.png')); mi.colorspace_settings.name='Non-Color'
    mt2=n.new('ShaderNodeTexImage'); mt2.image=mi
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1.0; bp.inputs['Distance'].default_value=float(os.environ.get('DROPD','0.0006'))
    lk.new(ht.outputs['Color'],bp.inputs['Height'])
    bp2=n.new('ShaderNodeBump'); bp2.inputs['Strength'].default_value=0.25; bp2.inputs['Distance'].default_value=0.0003
    lk.new(ht.outputs['Color'],bp2.inputs['Height'])
    lk.new(bp.outputs['Normal'],b.inputs['Coat Normal']); lk.new(bp2.outputs['Normal'],b.inputs['Normal'])
    cw=n.new('ShaderNodeMath'); cw.operation='MAXIMUM'; cw.inputs[1].default_value=0.12   # thin fog film everywhere
    lk.new(mt2.outputs['Color'],cw.inputs[0]); lk.new(cw.outputs[0],b.inputs['Coat Weight'])
    b.inputs['Coat Roughness'].default_value=0.02; b.inputs['Coat IOR'].default_value=1.33
alu,n,b=principled('Alu');b.inputs['Base Color'].default_value=(0.86,0.87,0.89,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=0.14
try: b.inputs['Anisotropic'].default_value=0.5
except KeyError: pass
dark,n,b=principled('Hole');b.inputs['Base Color'].default_value=(0.05,0.05,0.06,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=0.35
can.data.materials.append(lab);can.data.materials.append(alu)
for o in (tab,rivet,score): o.data.materials.append(alu)
hole.data.materials.append(dark)
for o in (tab,rivet,score,hole):
    for p in o.data.polygons: p.use_smooth=False
# ---------- backdrop: dark navy sweep (matches our film's palette)
bm=bmesh.new();W=1.4;prof=[(-0.8,0.0),(0.15,0.0)]+[(0.15+0.14*math.sin(math.radians(90*k/16)),0.14-0.14*math.cos(math.radians(90*k/16))) for k in range(1,17)]+[(0.29,0.9)]
sw=[(bm.verts.new((-W/2,y,z)),bm.verts.new((W/2,y,z))) for y,z in prof]
for k in range(len(sw)-1): bm.faces.new((sw[k][0],sw[k][1],sw[k+1][1],sw[k+1][0]))
bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
m=bpy.data.meshes.new('Sweep');bm.to_mesh(m);bm.free()
for p in m.polygons: p.use_smooth=True
sweep=bpy.data.objects.new('Sweep',m);sc.collection.objects.link(sweep)
bgm,n,b=principled('Backdrop');b.inputs['Base Color'].default_value=(0.003,0.004,0.016,1);b.inputs['Roughness'].default_value=0.35
try: b.inputs['Specular IOR Level'].default_value=0.4
except KeyError: pass
sweep.data.materials.append(bgm)
# ---------- lights: tall strip softboxes either side (metal needs things to reflect), soft key, violet rim
def area(name,loc,size,power,color=(1,1,1),shape='RECTANGLE',sy=None):
    L=bpy.data.lights.new(name,'AREA');L.shape=shape;L.size=size;L.energy=power;L.color=color
    if sy: L.size_y=sy
    o=bpy.data.objects.new(name,L);sc.collection.objects.link(o);o.location=loc
    d=Vector((0,0,0.065))-Vector(loc);o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();return o
area('StripL',(-0.24,-0.14,0.08),0.03,12,sy=0.40)
area('StripR',(0.22,-0.12,0.08),0.03,9,color=(0.85,0.78,1.0),sy=0.40)
area('Key',(-0.12,-0.35,0.30),0.30,0.35)
area('Rim',(0.05,0.22,0.20),0.15,3,color=(0.62,0.40,1.0))
area('Top',(0.0,-0.05,0.40),0.20,0.6)

# reflection panels behind the camera: what the polished silver mirrors (two tall softboxes, darker gap between)
PS=float(os.environ.get('PANEL','3.0'))
def panel(name,loc,w,h,strength,col=(1,1,1)):
    bm=bmesh.new();q=[bm.verts.new(v) for v in ((-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2))];bm.faces.new(q)
    m=bpy.data.meshes.new(name);bm.to_mesh(m);bm.free();o=bpy.data.objects.new(name,m);sc.collection.objects.link(o)
    o.location=loc;o.rotation_euler=(Vector((0,0,0.07))-Vector(loc)).to_track_quat('-Y','Z').to_euler()
    cm=bpy.data.materials.new(name+'M');cm.use_nodes=True;nn=cm.node_tree.nodes;nn.remove(nn['Principled BSDF']);em=nn.new('ShaderNodeEmission')
    em.inputs[0].default_value=(*col,1);em.inputs[1].default_value=strength
    cm.node_tree.links.new(em.outputs[0],nn['Material Output'].inputs[0]);o.data.materials.append(cm)
    o.visible_camera=False;o.visible_shadow=False;return o
panel('PanelL',(-0.34,-0.62,0.12),0.55,1.4,PS)
panel('PanelR',(0.30,-0.62,0.12),0.45,1.4,PS*0.6,(0.92,0.9,1.0))
panel('PanelTop',(0.0,-0.55,0.75),0.8,0.25,PS*0.4)
w=bpy.data.worlds.new('W');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0.006,0.008,0.02,1)
# ---------- camera 9:16, slight low angle, can turned so the logo faces camera (front at u=0.75 -> -Y)
cam=bpy.data.objects.new('Cam',bpy.data.cameras.new('Cam'));sc.collection.objects.link(cam);sc.camera=cam
cam.data.lens=float(os.environ.get('LENS','85'));cam.location=tuple(float(v) for v in os.environ.get('CAM','0.0,-0.52,0.074').split(','));tgt=Vector(tuple(float(v) for v in os.environ.get('TGT','0,0,0.066').split(',')))
cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.dof.use_dof=True;cam.data.dof.focus_distance=(tgt-cam.location).length;cam.data.dof.aperture_fstop=float(os.environ.get('FSTOP','5.6'))
can.rotation_euler=(math.radians(float(os.environ.get('TILTX','0'))),math.radians(float(os.environ.get('TILTY','0'))),math.radians(float(os.environ.get('ROT','0'))))
for o in (tab,hole,rivet,score): o.parent=can
# ---------- condensation: big drops, drip trails, micro mist (all one mesh, parented to the can)
if os.environ.get('DROPGEO'):
    import random
    rnd=random.Random(7); bm=bmesh.new()
    def drop(theta,z,r,flat=0.42,elong=1.12,segs=(14,9)):
        ret=bmesh.ops.create_uvsphere(bm,u_segments=segs[0],v_segments=segs[1],radius=1.0) if segs[0]>8 else bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1.0)
        n=Vector((math.cos(theta),math.sin(theta),0)); t=Vector((-math.sin(theta),math.cos(theta),0)); up=Vector((0,0,1))
        for v in ret['verts']:
            x,y,zz=v.co
            # local frame: x->tangent, y->up, z->normal (flattened)
            lz=max(zz,-0.2)
            p=t*(x*r)+up*(y*r*elong-(r*0.12 if y<0 else 0))+n*(lz*r*flat)
            v.co=n*(R-0.00005)+up*z+p
    occ={}
    def free(theta,z,r):
        key=(int(theta*R/0.002),int(z/0.002))
        for dx in (-1,0,1):
            for dz in (-1,0,1):
                for (th2,z2,r2) in occ.get((key[0]+dx,key[1]+dz),[]):
                    if math.hypot((theta-th2)*R,z-z2)<(r+r2)*1.05: return False
        occ.setdefault(key,[]).append((theta,z,r)); return True
    nb=0
    for i in range(int(os.environ.get('NBIG','1400'))):
        r=min(0.0019,0.00025*math.exp(rnd.gauss(0.9,0.55)))
        th=rnd.uniform(0,2*math.pi); z=rnd.uniform(0.008,0.122)
        if free(th,z,r): drop(th,z,r); nb+=1
    # drip trails: a column of merged drops ending in a bigger bead
    for k in range(int(os.environ.get('NTRAIL','14'))):
        th=rnd.uniform(0,2*math.pi); z0=rnd.uniform(0.06,0.118); L=rnd.uniform(0.012,0.04); w=rnd.uniform(0.0004,0.0007)
        steps=int(L/0.0006)
        for s in range(steps):
            z=z0-s*0.0006; drop(th+rnd.gauss(0,0.0006)/R,z,w*(0.8+0.3*s/steps),flat=0.25,elong=1.0,segs=(10,6))
        drop(th,z0-L-0.001,w*2.4,flat=0.5,elong=1.3)
    nm=0
    for i in range(int(os.environ.get('NMIST','9000'))):
        r=rnd.uniform(0.00006,0.00022); th=rnd.uniform(0,2*math.pi); z=rnd.uniform(0.006,0.125)
        if free(th,z,r): drop(th,z,r,flat=0.5,elong=1.0,segs=(6,0)); nm+=1
    dm=bpy.data.meshes.new('Drops'); bm.normal_update(); bm.to_mesh(dm); bm.free()
    for p in dm.polygons: p.use_smooth=True
    drops_o=bpy.data.objects.new('Drops',dm); sc.collection.objects.link(drops_o); drops_o.parent=can; drops_o.visible_shadow=False
    wm=bpy.data.materials.new('Water'); wm.use_nodes=True; nn=wm.node_tree.nodes; nn.clear()
    out=nn.new('ShaderNodeOutputMaterial'); gl=nn.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=0.02
    tr=nn.new('ShaderNodeBsdfTransparent'); fr=nn.new('ShaderNodeFresnel'); fr.inputs['IOR'].default_value=1.6
    mx=nn.new('ShaderNodeMixShader'); L=wm.node_tree.links
    L.new(fr.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(gl.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0])
    try: wm.blend_method='HASHED'
    except Exception: pass
    for p_ in ('visible_shadow',):
        pass
    dm.materials.append(wm)
    print('DROPS big',nb,'mist',nm,'verts',len(dm.vertices))

# ---------- render
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=SAMPLES;sc.cycles.use_denoising=False;sc.cycles.adaptive_threshold=float(os.environ.get('NOISE','0.01'))
sc.render.resolution_x=1080;sc.render.resolution_y=1920;sc.render.resolution_percentage=int(argv[2]) if len(argv)>2 else 100
sc.view_settings.view_transform='AgX' if 'AgX' in [e.identifier for e in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
try: sc.view_settings.look='Medium High Contrast'
except Exception: pass
sc.view_settings.exposure=float(os.environ.get('EXPO','-1.6'))
sc.render.filepath=OUT;sc.render.image_settings.file_format='PNG'
print('VT',sc.view_settings.view_transform,'verts',len(me.vertices))
if os.environ.get('ANIM2'):
    # hero opening: tilted can, off-centre, slow turn + push-in (A), then accelerating spin (B)
    NF=78; TA=45; sc.frame_start=int(os.environ.get('FS','0')); sc.frame_end=int(os.environ.get('FE',str(NF))); sc.render.fps=30
    can.rotation_euler=(math.radians(-9),math.radians(13),0)
    tg=bpy.data.objects.new('Tgt',None); sc.collection.objects.link(tg)
    cam.constraints.clear(); con=cam.constraints.new('TRACK_TO'); con.target=tg; con.track_axis='TRACK_NEGATIVE_Z'; con.up_axis='UP_Y'
    def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
    for fr in range(NF+1):
        t=fr/NF; ta=min(1,fr/TA); tb=max(0,(fr-TA)/(NF-TA))
        ang=-35+55*sm(ta)+ (360*2.6)*tb**2.2          # slow 55 deg during A, then ~2.6 turns accelerating
        can.rotation_euler[2]=math.radians(ang); can.keyframe_insert('rotation_euler',index=2,frame=fr)
        ya=-0.50+(-0.355+0.50)*sm(ta); y=ya+(-0.46-(-0.355))*sm(tb)
        xa=0.055+(0.03-0.055)*sm(ta); x=xa+(0.0-0.03)*sm(tb)
        cam.location=(x,y,0.095-0.012*sm(ta)); cam.keyframe_insert('location',frame=fr)
        tg.location=(0.02-0.012*sm(ta)-0.008*sm(tb),0,0.068); tg.keyframe_insert('location',frame=fr)
    cam.data.dof.focus_object=can; cam.data.dof.aperture_fstop=float(os.environ.get('FSTOP','4.0'))
    sc.render.film_transparent=True; sweep.visible_camera=False
    sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=float(os.environ.get('SHUTTER','0.5'))
    sc.cycles.max_bounces=int(os.environ.get('BOUNCES','6'))
    sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=OUT
    bpy.ops.render.render(animation=True)
elif os.environ.get('ANIM'):
    NF=int(os.environ.get('NF','78')); TURNS=float(os.environ.get('TURNS','3'))
    sc.frame_start=0; sc.frame_end=NF; sc.render.fps=30
    for fr in range(NF+1):
        t=fr/NF; can.rotation_euler=(0,0,math.radians(360*TURNS*t*t)); can.keyframe_insert('rotation_euler',index=2,frame=fr)
    sc.render.film_transparent=True; sweep.visible_camera=False
    sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=0.5
    sc.cycles.max_bounces=4
    sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=OUT
    bpy.ops.render.render(animation=True)
else:
    bpy.ops.render.render(write_still=True)
