# branchement du vol dans la scene complete (execute par film3.py quand VOL=1)
exec(open('vol.py').read())
for o in S.objects:
    if o.type=='LIGHT':o.visible_camera=False
# la cuisine existe aussi derriere la camera : copie en miroir du mur, de l'etagere et des lampes
for o in list(S.objects):
    y=o.matrix_world.translation.y
    if o.type=='MESH' and not o.hide_render and 3.5<y<7.5 and o.parent is None and o not in [q[0] for q in SMOKE]:
        c=o.copy();S.collection.objects.link(c);c.location=(o.location.x*.93+.4,-3.0-o.location.y,o.location.z);c.visible_glossy=False;c.visible_diffuse=False;c.visible_shadow=False
# murs, plafond et guirlande : le fond tient dans toutes les directions
def fond(o):o.visible_glossy=False;o.visible_diffuse=False;o.visible_shadow=False
_n0=set(S.objects);dk=pb('platre',(.045,.05,.062),.7)
box('cote',(.3,22,22),(-10.5,-1.5,8),tile);box('cote',(.3,22,22),(19,-1.5,8),tile);box('plafond',(32,22,.3),(4,-1.5,9.4),dk);box('sol',(32,22,.3),(4,-1.5,-3.2),dk)
gb=em('guirlande',(1,.62,.28),30)
for i in range(26):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.10,segments=16,ring_count=8,location=(-7+i*.72,-8.1+.5*math.sin(i*1.7),4.3-.55*abs(math.sin(i*.63))+.3*math.sin(i*.4)));bpy.context.object.data.materials.append(gb)
for i in range(9):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,segments=16,ring_count=8,location=(-9.6,-7+i*1.35,3.6+.6*math.sin(i*1.3)));bpy.context.object.data.materials.append(gb);bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,segments=16,ring_count=8,location=(11.5+.4*math.sin(i),-7+i*1.35,3.9+.7*math.sin(i*1.1)));bpy.context.object.data.materials.append(gb)
for o in set(S.objects)-_n0:fond(o)
for i,x in enumerate((-4,1.5,7)):
    q=light('mur%d'%i,(x,-6.9,4.6),(x,-9.3,1.8),170,2.5,.8,(1,.58,.28));q.visible_camera=False;q.visible_glossy=False
exec(open('oignon.py').read())
_base=pose
def pose(x):
    _base(tobj(x));vobj(x);w=env(x);p,l,f,a,r,fo=vcam(x);d=(l-p);n=d.normalized();rt=n.cross(Vector((0,0,1))).normalized();up=rt.cross(n);R=Matrix((rt,up,-n)).transposed()@Matrix.Rotation(r,3,'Z')
    cam.location=p;cam.rotation_mode='QUATERNION';cam.rotation_quaternion=R.to_quaternion();cam.data.lens=f;cam.data.dof.focus_distance=fo;cam.data.dof.aperture_fstop=a*.12
    h=(vcam(x+.02)[0]-vcam(x-.02)[0]);h=h.normalized() if h.length>1e-6 else n
    for o,_ in DR:
        q=o.location-p;s=q.dot(h);pp=q-h*s;m=pp.length;e=w*math.exp(-(s/.55)**2)
        if m<.8 and e>.001:o.location=o.location+pp.normalized()*(((m**4+.26**4)**.25)-m)*e
    for q in VEIN:q.outputs[0].default_value=sm(x,.05,.8)*(1-sm(x,5.0,6.1))
    for q in SMOKE:
        if q[0].name=='v1':q[2].inputs[1].default_value=q[3]*(1-w);q[0].rotation_quaternion=(p-q[0].location).to_track_quat('Z','Y')
flou=lambda t:True
