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
    cw=n.new('ShaderNodeMath'); cw.operation='MAXIMUM'; cw.inputs[1].default_value=float(os.environ.get('FOG','0.12'))   # thin fog film everywhere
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
if os.environ.get('LOOK2'):
    # product-photo look: keep the big bright panels behind the camera, cut them with black flags (contrast bands),
    # add a sun rim from the background's sun; no milky fog
    def flag(name,loc,w,h):
        bm=bmesh.new();q=[bm.verts.new(v) for v in ((-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2))];bm.faces.new(q)
        m=bpy.data.meshes.new(name);bm.to_mesh(m);bm.free();o=bpy.data.objects.new(name,m);sc.collection.objects.link(o)
        o.location=loc;o.rotation_euler=(Vector((0,0,0.07))-Vector(loc)).to_track_quat('-Y','Z').to_euler()
        cm=bpy.data.materials.new(name+'M');b_=cm.node_tree.nodes['Principled BSDF'];b_.inputs['Base Color'].default_value=(0.0,0.0,0.0,1);b_.inputs['Roughness'].default_value=1.0
        o.data.materials.append(cm);o.visible_camera=False;o.visible_shadow=False;return o
    FW=float(os.environ.get('FLAGW','0.10'))
    flag('FlagA',(-0.07,-0.58,0.12),FW,1.6); flag('FlagB',(0.17,-0.58,0.12),FW*0.8,1.6)
    for nm in ('PanelL','PanelR'):
        o=bpy.data.objects.get(nm); o.data.materials[0].node_tree.nodes['Emission'].inputs[1].default_value*=float(os.environ.get('PMUL','1.4'))
    area('Sun',(0.18,0.30,0.30),0.10,float(os.environ.get('SUNP','6')),color=(1.0,0.78,0.62))
    BP=os.environ.get('BACKPLATE')
    if BP:
        bm=bmesh.new();q=[bm.verts.new(v) for v in ((-0.6,0,-0.5),(0.6,0,-0.5),(0.6,0,0.9),(-0.6,0,0.9))];f=bm.faces.new(q)
        uvl=bm.loops.layers.uv.new('UVMap')
        for lp,uvv in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): lp[uvl].uv=uvv
        m=bpy.data.meshes.new('BP');bm.to_mesh(m);bm.free();o=bpy.data.objects.new('BP',m);sc.collection.objects.link(o);o.location=(0,0.35,0)
        cm=bpy.data.materials.new('BPm');nn=cm.node_tree.nodes;nn.remove(nn['Principled BSDF']);em=nn.new('ShaderNodeEmission');ti=nn.new('ShaderNodeTexImage')
        ti.image=bpy.data.images.load(BP);cm.node_tree.links.new(ti.outputs[0],em.inputs[0]);em.inputs[1].default_value=float(os.environ.get('BPS','0.6'))
        cm.node_tree.links.new(em.outputs[0],nn['Material Output'].inputs[0]);o.data.materials.append(cm)
        o.visible_camera=False;o.visible_shadow=False
        # a mirrored copy in front, behind the camera, so the front of the can picks up the sunset colours too
        o2=o.copy();sc.collection.objects.link(o2);o2.location=(0,-0.95,0);o2.rotation_euler=(0,0,math.pi);o2.scale=(1.6,1,1.2)
        o2.data=o.data.copy();o2.data.materials[0]=cm.copy();o2.data.materials[0].node_tree.nodes['Emission'].inputs[1].default_value=float(os.environ.get('BPF','0.12'))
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

# ---------- CLAY / WIRE (vue de travail pour l'interface Blender)
if os.environ.get('CLAY'):
    clay,n,b=principled('Clay');b.inputs['Base Color'].default_value=(float(os.environ.get('CLAYV','0.09')),)*3+(1,);b.inputs['Roughness'].default_value=0.6;b.inputs['Metallic'].default_value=0.0
    for o in (can,tab,rivet,score,hole):
        o.data.materials.clear(); o.data.materials.append(clay)
    if os.environ.get('WIRE'):
        wm_=bpy.data.materials.new('WireM');wm_.use_nodes=True;nn=wm_.node_tree.nodes;nn.remove(nn['Principled BSDF']);em=nn.new('ShaderNodeEmission')
        em.inputs['Color'].default_value=tuple(float(x) for x in os.environ.get('WIREC','0.02,0.02,0.025').split(','))+(1,);em.inputs['Strength'].default_value=float(os.environ.get('WIRES','1.2'))
        wm_.node_tree.links.new(em.outputs[0],nn['Material Output'].inputs[0])
        for o in (can,tab):
            w=bpy.data.objects.new(o.name+'_wire',o.data.copy()); sc.collection.objects.link(w)
            w.data.materials.clear(); w.data.materials.append(wm_)
            w.parent=o; w.matrix_parent_inverse.identity(); w.location=(0,0,0); w.rotation_euler=(0,0,0)
            dc=w.modifiers.new('D','DECIMATE'); dc.decimate_type='UNSUBDIV'; dc.iterations=int(os.environ.get('UNSUB','2'))
            md=w.modifiers.new('W','WIREFRAME'); md.thickness=float(os.environ.get('WIRET','0.00035')); md.use_even_offset=False; md.use_relative_offset=False; md.use_replace=True
            w.visible_shadow=False
    print('CLAY verts',len(can.data.vertices),'polys',len(can.data.polygons))
# ---------- render
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=SAMPLES;sc.cycles.use_denoising=False;sc.cycles.adaptive_threshold=float(os.environ.get('NOISE','0.01'))
sc.render.resolution_x=1080;sc.render.resolution_y=1920;sc.render.resolution_percentage=int(argv[2]) if len(argv)>2 else 100
sc.view_settings.view_transform=os.environ['FORCEVT'] if os.environ.get('FORCEVT') else 'AgX' if 'AgX' in [e.identifier for e in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
try: sc.view_settings.look='Medium High Contrast'
except Exception: pass
sc.view_settings.exposure=float(os.environ.get('EXPO','-1.6'))
sc.render.filepath=OUT;sc.render.image_settings.file_format='PNG'
print('VT',sc.view_settings.view_transform,'verts',len(me.vertices))
if os.environ.get('SPIN4'):
    # V2-style hero: tilted can, push-in, then 3 whip spins; flavour swaps at the peak of each whip
    from mathutils import Euler
    NF=int(os.environ.get('NF','270')); sc.frame_start=int(os.environ.get('FS','0')); sc.frame_end=int(os.environ.get('FE',str(NF))); sc.render.fps=30
    def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
    def sm5(x): x=max(0,min(1,x)); return x*x*x*(x*(6*x-15)+10)
    FL=['litchi','abricot','peche','pomme']; FD=os.path.join(D,'flav')
    nt=lab.node_tree; N_=nt.nodes; Lk=nt.links
    def swap_chain(fname,noncolor):
        base=[nd for nd in N_ if nd.bl_idname=='ShaderNodeTexImage' and nd.image and nd.image.filepath.endswith('/'+fname)][0]
        outs=[l.to_socket for l in base.outputs['Color'].links]
        cur=base.outputs['Color']; facs=[]
        base.image=bpy.data.images.load(os.path.join(FD,FL[0],fname))
        if noncolor: base.image.colorspace_settings.name='Non-Color'
        for k in range(1,4):
            t2=N_.new('ShaderNodeTexImage'); t2.image=bpy.data.images.load(os.path.join(FD,FL[k],fname)); t2.interpolation='Cubic'
            if noncolor: t2.image.colorspace_settings.name='Non-Color'
            mx=N_.new('ShaderNodeMix'); mx.data_type='RGBA'
            Lk.new(cur,mx.inputs['A']) if False else Lk.new(cur,[i for i in mx.inputs if i.identifier=='A_Color'][0])
            Lk.new(t2.outputs['Color'],[i for i in mx.inputs if i.identifier=='B_Color'][0])
            facs.append(mx.inputs['Factor']); cur=[o for o in mx.outputs if o.identifier=='Result_Color'][0]
        for o in outs: Lk.new(cur,o)
        return facs
    FACS=[swap_chain('label.png',False),swap_chain('label_rough.png',True),swap_chain('label_metal.png',True)]
    C=[int(x) for x in os.environ.get('WHIPS','78,150,222').split(',')]; HW=11   # whip half-width (frames)
    def fl_at(f): return sum(1 for c in C if f>=c)
    def lobe(f,s0,L,area):
        # raised-cosine velocity lobe: zero speed and zero acceleration at both ends
        x=max(0.0,min(1.0,(f-s0)/L)); return area*(x-math.sin(2*math.pi*x)/(2*math.pi))
    A=720-24*72/30; OV=9.0
    def whip(f,c):
        return lobe(f,c-HW,2*HW,A+OV)-lobe(f,c+HW-4,16,OV)
    for fr in range(NF+1):
        k=fl_at(fr)
        for facs in FACS:
            for j,fc in enumerate(facs):
                fc.default_value=1.0 if k>=j+1 else 0.0; fc.keyframe_insert('default_value',frame=fr)
        ang=-16+24*fr/30+sum(whip(fr,c) for c in C)
        wob=1.8*math.sin(fr/41)
        rot=Euler((math.radians(-9+wob),math.radians(13+1.2*math.sin(fr/53)),math.radians(ang)))
        can.rotation_euler=rot; can.keyframe_insert('rotation_euler',frame=fr)
        can.location=(0,0,0.0018*math.sin(fr/27)); can.keyframe_insert('location',frame=fr)
        pin=sm5(fr/54)
        bell=sum(math.exp(-((fr-c)/8.0)**2) for c in C)
        x=0.055+(0.028-0.055)*pin+0.006*math.sin(fr/47)
        y=-0.52+(-0.37+0.52)*pin-0.05*bell+0.006*math.sin(fr/61)
        z=0.095-0.012*pin+0.003*math.sin(fr/37)
        cam.location=(x,y,z); cam.keyframe_insert('location',frame=fr)
        tg_=(0.018-0.012*pin,0,0.068); 
        if fr==0:
            tg=bpy.data.objects.new('Tgt',None); sc.collection.objects.link(tg)
            cam.constraints.clear(); con=cam.constraints.new('TRACK_TO'); con.target=tg; con.track_axis='TRACK_NEGATIVE_Z'; con.up_axis='UP_Y'
        tg.location=tg_; tg.keyframe_insert('location',frame=fr)
    for ob,path in ((can,'rotation_euler'),):
        pass
    # constant interpolation on the flavour switches
    try:
        from bpy_extras import anim_utils
        ad=lab.node_tree.animation_data; act=ad.action; ch=anim_utils.action_get_channelbag_for_slot(act,ad.action_slot)
        fcs=ch.fcurves
    except Exception:
        fcs=lab.node_tree.animation_data.action.fcurves
    for fc in fcs:
        for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
    cam.data.lens=85; cam.data.dof.focus_object=can; cam.data.dof.aperture_fstop=float(os.environ.get('FSTOP','4.0'))
    sc.render.film_transparent=True; sweep.visible_camera=False
    sc.render.use_motion_blur=not os.environ.get('CLAY'); sc.render.motion_blur_shutter=float(os.environ.get('SHUTTER','0.5'))
    if os.environ.get('OIDN'):
        sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'
        try: sc.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'; sc.cycles.denoising_prefilter='ACCURATE'
        except Exception: pass
    sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=OUT
    if os.environ.get('STILLS'):
        for fr in [int(x) for x in os.environ['STILLS'].split(',')]:
            sc.frame_set(fr); sc.render.filepath=OUT+'%04d.png'%fr; bpy.ops.render.render(write_still=True)
    else:
        bpy.ops.render.render(animation=True)
elif os.environ.get('HERO3'):
    # continues hero frame 45: whip spin landing with the O facing camera, then dive into the O
    from mathutils import Euler
    NF=int(os.environ.get('NF','46')); sc.frame_start=int(os.environ.get('FS','0')); sc.frame_end=int(os.environ.get('FE',str(NF))); sc.render.fps=30
    def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
    def eio(x): x=max(0,min(1,x)); return 4*x**3 if x<0.5 else 1-(-2*x+2)**3/2
    def eo(x): x=max(0,min(1,x)); return 1-(1-x)**4
    uO,vrow=2478.7/3000,1673.1/2286; zO=Z1-vrow*(Z1-Z0); thO=2*math.pi*uO
    PL=Vector((R*math.cos(thO),R*math.sin(thO),zO)); NL=Vector((math.cos(thO),math.sin(thO),0))
    tg=bpy.data.objects.new('Tgt',None); sc.collection.objects.link(tg)
    cam.constraints.clear(); con=cam.constraints.new('TRACK_TO'); con.target=tg; con.track_axis='TRACK_NEGATIVE_Z'; con.up_axis='UP_Y'
    cam.data.clip_start=0.0005
    C45=Vector((0.03,-0.355,0.083)); T45=Vector((0.008,0,0.068))
    A0=20.0; SPIN=float(os.environ.get('SPIN','672.5'))   # lands at 692.5 = 332.5 mod 360 -> O faces -Y
    TS=int(os.environ.get('TSPIN','26')); D1=float(os.environ.get('DEND','0.0065'))
    for fr in range(NF+1):
        ang=A0+SPIN*eio(fr/TS)
        rot=Euler((math.radians(-9),math.radians(13),math.radians(ang)))
        can.rotation_euler=rot; can.keyframe_insert('rotation_euler',frame=fr)
        Mx=rot.to_matrix(); P=Mx@PL; Nn=(Mx@NL).normalized()
        w=sm((fr-10)/16); de=eio((fr-16)/30); D0=(C45-P).length
        d=D0*(D1/D0)**de
        goal=P+Nn*d
        cam.location=C45.lerp(goal,w) if w<1 else goal; cam.keyframe_insert('location',frame=fr)
        tg.location=T45.lerp(P,sm((fr-6)/16)); tg.keyframe_insert('location',frame=fr)
        cam.data.dof.aperture_fstop=4.0*(1+5*sm((fr-14)/16)); cam.data.dof.keyframe_insert('aperture_fstop',frame=fr)
    cam.data.lens=85; cam.data.dof.focus_object=tg
    sc.render.film_transparent=True; sweep.visible_camera=False
    sc.render.use_motion_blur=not os.environ.get('CLAY'); sc.render.motion_blur_shutter=float(os.environ.get('SHUTTER','0.5'))
    if os.environ.get('OIDN'):
        sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'
    sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=OUT
    if os.environ.get('STILLS'):
        for fr in [int(x) for x in os.environ['STILLS'].split(',')]:
            sc.frame_set(fr); sc.render.filepath=OUT+'%04d.png'%fr; bpy.ops.render.render(write_still=True)
    else:
        bpy.ops.render.render(animation=True)
elif os.environ.get('DIVE'):
    NF=int(os.environ.get('NF','46')); sc.frame_start=int(os.environ.get('FS','0')); sc.frame_end=int(os.environ.get('FE',str(NF))); sc.render.fps=30
    def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
    def eio(x): x=max(0,min(1,x)); return 4*x**3 if x<0.5 else 1-(-2*x+2)**3/2
    uO,vrow=2478.7/3000,1673.1/2286; zO=Z1-vrow*(Z1-Z0); thO=2*math.pi*uO
    PO=Vector((R*math.cos(thO),R*math.sin(thO),zO))
    tg=bpy.data.objects.new('Tgt',None); sc.collection.objects.link(tg)
    cam.constraints.clear(); con=cam.constraints.new('TRACK_TO'); con.target=tg; con.track_axis='TRACK_NEGATIVE_Z'; con.up_axis='UP_Y'
    cam.data.lens=50; cam.data.clip_start=0.0005
    D0,D1=0.34,float(os.environ.get('DEND','0.010'))
    for fr in range(NF+1):
        e=eio(fr/NF); d=D0*(D1/D0)**e
        ph=thO+math.radians(-38*(1-sm(fr/NF*1.15)))
        cam.location=PO+Vector((math.cos(ph),math.sin(ph),0.22*(1-e)))*d; cam.keyframe_insert('location',frame=fr)
        tg.location=PO+Vector((0,0,0.03*(1-e)**2)); tg.keyframe_insert('location',frame=fr)
    cam.data.dof.focus_object=tg; cam.data.dof.aperture_fstop=float(os.environ.get('FSTOP','5.6'))
    sc.render.film_transparent=True; sweep.visible_camera=False
    sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=0.5
    if os.environ.get('OIDN'):
        sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'
    sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=OUT
    if os.environ.get('STILLS'):
        for fr in [int(x) for x in os.environ['STILLS'].split(',')]:
            sc.frame_set(fr); sc.render.filepath=OUT+'%04d.png'%fr; bpy.ops.render.render(write_still=True)
    else:
        bpy.ops.render.render(animation=True)
elif os.environ.get('PEEL'):
    # label peels off as a sheet, unrolls both ways like a scroll, flattens toward camera
    NF=66; sc.frame_start=int(os.environ.get('FS','0')); sc.frame_end=int(os.environ.get('FE',str(NF))); sc.render.fps=30
    def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
    def sm5(x): x=max(0,min(1,x)); return x*x*x*(x*(6*x-15)+10)
    prof=[(r,z) for r,z in P if Z0-1e-6<=z<=Z1+1e-6 and r>0.0234]
    def rz(z):
        for k in range(len(prof)-1):
            (r0,z0),(r1,z1)=prof[k],prof[k+1]
            if z0<=z<=z1: return r0+(r1-r0)*((z-z0)/max(1e-9,z1-z0))
        return prof[-1][0] if z>prof[-1][1] else prof[0][0]
    EPS=0.00012; C=2*math.pi*R; NU=int(os.environ.get('NU','260')); NZ=40
    # columns by arc s in [-C/2,C/2], front centre s=0 (u=0.75); UV seam where u wraps 1->0 at s=C/4
    cols=[]
    for i in range(NU+1):
        s=-C/2+C*i/NU; u=0.75+s/C
        if u>=1.0: u-=1.0
        cols.append((s,u))
    sc_=C/4; k=max(i for i,(s,u) in enumerate(cols) if s<sc_)
    cols=cols[:k+1]+[(sc_,1.0),(sc_,0.0)]+cols[k+1:]
    skip=k+1   # no face between cols[skip] and cols[skip+1]
    zs=[Z0+(Z1-Z0)*j/NZ for j in range(NZ+1)]
    sb=bmesh.new(); uvl=sb.loops.layers.uv.new('UVMap')
    V=[[sb.verts.new((0,0,0)) for z in zs] for c in cols]
    for i in range(len(cols)-1):
        if i==skip: continue
        for j in range(NZ):
            f=sb.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1])); f.smooth=True
            for lp,(ci,zj) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))):
                lp[uvl].uv=(cols[ci][1],(zs[zj]-Z0)/(Z1-Z0))
    sm_=bpy.data.meshes.new('Sheet'); sb.to_mesh(sm_); sb.free()
    sheet=bpy.data.objects.new('Sheet',sm_); sc.collection.objects.link(sheet); sm_.materials.append(lab)
    # vertex index map (to_mesh keeps creation order)
    def pose(L,lift,bend):
        co=[]
        for (s,u) in cols:
            for z in zs:
                r=rz(z)+EPS; a=abs(s); sg=1 if s>=0 else -1
                if a<=L:
                    x=s; y=-(R+EPS)
                    y-= bend*(1-math.cos(min(1,a/(C/2))*math.pi/2))*0.0   # keep planar
                else:
                    d=a-L; ph=1.5*math.pi+sg*d/r
                    x=sg*L+r*math.cos(ph); y=r*math.sin(ph)
                co.append((x,y-lift,z))
        return co
    bk=sheet.shape_key_add(name='Basis',from_mix=False)
    for v,c in zip(bk.data,pose(0,0,0)): v.co=c
    for v,c in zip(sheet.data.vertices,pose(0,0,0)): v.co=c
    keys=[]
    for fr in range(NF+2):
        t=fr
        L=(C/2)*sm5((t-12)/36)               # unroll 12->48
        lift=2.3*R*sm((t-8)/22)              # pops off the can toward camera
        kb=sheet.shape_key_add(name='f%d'%fr,from_mix=False)
        for v,c in zip(kb.data,pose(L,lift,0)): v.co=c
        keys.append(kb)
    sheet.data.shape_keys.use_relative=True
    for fr,kb in enumerate(keys):
        for f2 in (fr-1,fr,fr+1):
            kb.value=1.0 if f2==fr else 0.0; kb.keyframe_insert('value',frame=f2)
    for fc in sheet.data.shape_keys.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
    # bare can under the sheet: label slot becomes alu
    can.data.materials[0]=alu
    for fr in range(NF+1):
        can.location=(0,0.16*sm((fr-14)/40),-0.01*sm((fr-14)/40)); can.keyframe_insert('location',frame=fr)
        can.rotation_euler=(0,0,math.radians(-14*(1-sm(fr/14)))); can.keyframe_insert('rotation_euler',index=2,frame=fr)
        sheet.rotation_euler=(0,0,math.radians(-14*(1-sm(fr/14)))); sheet.keyframe_insert('rotation_euler',index=2,frame=fr)
    cam.data.lens=50
    def card(name,loc,w,h,strength,rotx=90):
        me_=bpy.data.meshes.new(name);bm_=bmesh.new()
        for x,z in ((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)): bm_.verts.new((x,0,z))
        bm_.faces.new(bm_.verts);bm_.to_mesh(me_);bm_.free()
        o=bpy.data.objects.new(name,me_);sc.collection.objects.link(o);o.location=loc
        m=bpy.data.materials.new(name);m.use_nodes=True;nn=m.node_tree.nodes;nn.clear()
        e=nn.new('ShaderNodeEmission');out=nn.new('ShaderNodeOutputMaterial');m.node_tree.links.new(e.outputs[0],out.inputs[0])
        e.inputs['Strength'].default_value=strength;me_.materials.append(m)
        o.visible_camera=False;o.visible_shadow=False;return o,e
    back,be=card('BackCard',(0,-1.1,0.10),1.6,0.9,float(os.environ.get('BACKS','1.2')))
    gl,ge=card('Glint',(0,-1.05,0.10),0.06,1.2,float(os.environ.get('GLINT','14')))
    gl.rotation_euler=(0,math.radians(-28),0)
    for fr in range(NF+1):
        gl.location=(-0.9+1.8*sm((fr-34)/22),-1.05,0.10); gl.keyframe_insert('location',frame=fr)
    tg=bpy.data.objects.new('Tgt',None); sc.collection.objects.link(tg)
    cam.constraints.clear(); con=cam.constraints.new('TRACK_TO'); con.target=tg; con.track_axis='TRACK_NEGATIVE_Z'; con.up_axis='UP_Y'
    for fr in range(NF+1):
        p=sm5((fr-6)/46)
        cam.location=(0.0,-0.30+(-0.53+0.30)*p,0.072-0.004*p); cam.keyframe_insert('location',frame=fr)
        tg.location=(0,-2.3*R*sm((fr-8)/22)*0.9,0.0675); tg.keyframe_insert('location',frame=fr)
    cam.data.dof.focus_object=tg; cam.data.dof.aperture_fstop=float(os.environ.get('FSTOP','2.8'))
    sc.render.film_transparent=True; sweep.visible_camera=False
    sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=0.5
    sc.cycles.max_bounces=int(os.environ.get('BOUNCES','6'))
    sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=OUT
    if os.environ.get('STILLS'):
        for fr in [int(x) for x in os.environ['STILLS'].split(',')]:
            sc.frame_set(fr); sc.render.filepath=OUT+'%04d.png'%fr; bpy.ops.render.render(write_still=True)
    else:
        bpy.ops.render.render(animation=True)
elif os.environ.get('ANIM2'):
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
    sc.render.use_motion_blur=not os.environ.get('CLAY'); sc.render.motion_blur_shutter=float(os.environ.get('SHUTTER','0.5'))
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
