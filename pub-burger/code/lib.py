import bpy,math,glob,random
from mathutils import Vector,noise
C=lambda:bpy.context.scene
def pb(name,col,r=.5,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=r
    for a,b in k.items():p.inputs[a.replace('_',' ')].default_value=b
    return m
def obj(name,me,mat=None):
    o=bpy.data.objects.new(name,me);C().collection.objects.link(o)
    if mat:me.materials.append(mat)
    return o
def box(name,size,loc,mat,bev=0):
    import bmesh
    me=bpy.data.meshes.new(name);b=bmesh.new();bmesh.ops.create_cube(b,size=1)
    for v in b.verts:v.co=Vector([v.co[i]*size[i] for i in range(3)])
    b.to_mesh(me);b.free();o=obj(name,me,mat);o.location=loc
    if bev:m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=3
    return o
def lathe(name,pts,mat,loc=(0,0,0),N=96):
    v=[];f=[]
    for r,z in pts:
        for k in range(N):a=k/N*2*math.pi;v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(len(pts)-1):
        for k in range(N):f.append((i*N+k,i*N+(k+1)%N,(i+1)*N+(k+1)%N,(i+1)*N+k))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f)
    for p in me.polygons:p.use_smooth=True
    o=obj(name,me,mat);o.location=loc;return o
def light(name,loc,tgt,e,sx,sy,col=(1,1,1)):
    l=bpy.data.lights.new(name,'AREA');l.energy=e;l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=col;o=obj2(name,l);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def obj2(n,d):
    o=bpy.data.objects.new(n,d);C().collection.objects.link(o);return o
def load(pref):
    pre=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=glob.glob(f'obj/{pref}*.glb')[0]);bpy.context.view_layer.update()
    new=[o for o in bpy.data.objects if o not in pre];ms=[o for o in new if o.type=='MESH']
    for o in ms:
        M=o.matrix_world.copy();o.parent=None;o.data=o.data.copy();o.data.transform(M);o.matrix_world.identity()
    for o in new:
        if o.type!='MESH':bpy.data.objects.remove(o)
    return ms
def loose(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=1e-5);bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
    return list(bpy.context.selected_objects)
def center(o):
    vs=o.data.vertices;lo=[min(v.co[i] for v in vs) for i in range(3)];hi=[max(v.co[i] for v in vs) for i in range(3)];c=Vector([(a+b)/2 for a,b in zip(lo,hi)])
    from mathutils import Matrix
    o.data.transform(Matrix.Translation(-c));o.location=c+o.location;return c
def burger():
    S=.1;ms=load('80317049');from mathutils import Matrix
    lo=min((v.co.z for o in ms for v in o.data.vertices));allx=[v.co for o in ms for v in o.data.vertices];cx=(min(v.x for v in allx)+max(v.x for v in allx))/2;cy=(min(v.y for v in allx)+max(v.y for v in allx))/2
    M=Matrix.Scale(S,4)@Matrix.Translation((-cx,-cy,-lo));parts={}
    for o in ms:o.data.transform(M)
    for o in ms:
        k=o.name.split('_')[0];parts[k]=o
    return parts
