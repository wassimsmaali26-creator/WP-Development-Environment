import bpy,runpy,os
W='/tmp/claude-0/s/569028874983/scratchpad/burger/'
src=open(W+'gui3.py').read().replace("os._exit(0) if bpy.app.background else None","pass");exec(compile(src,'gui','exec'))
from mathutils import Vector
S=bpy.context.scene;PC=G['PC'];pose=G['pose'];cam=G['cam'];FX,FY=G['FX'],G['FY']
nm={'bot':'Pain du bas','patty':'Steak','ch1':'Cheddar','top':'Pain du haut'}
def nom(k):
    if k in nm:return nm[k]
    b={'pi':'Cornichon','on':'Oignon','to':'Tomate','le':'Salade'}[k[:2]];return f'{b} {int(k[2:])+1}'
cols={}
def col(n):
    if n not in cols:c=bpy.data.collections.new(n);S.collection.children.link(c);cols[n]=c
    return cols[n]
for n in('Burger','Lumières','Caméra','Cuisine','Poêle','Conduit','Décor'):col(n)
done=set()
def mv(o,c):
    for x in list(o.users_collection):x.objects.unlink(o)
    col(c).objects.link(o);done.add(o.name)
def tree(o):
    yield o
    for c in o.children:yield from tree(c)
for k,g in PC.items():
    for o in tree(g):mv(o,'Burger')
for k,g in PC.items():
    g.name=nom(k);g.empty_display_size=.001
    for i,o in enumerate(g.children):o.name=nom(k)+' – maille'+(f' {i+1}' if i else '')
for o in list(S.objects):
    if o in [x for x in cols['Burger'].objects]:continue
    n=o.name.lower();p=o.matrix_world.translation
    if o.type=='LIGHT':c='Lumières'
    elif o.type=='CAMERA':c='Caméra'
    elif n.startswith(('conduit','joint','feu')):c='Conduit'
    elif p.z>28 or n.startswith(('im','fen','etoile','lune','ico','v')):c='Décor'
    elif abs(p.x-FX)<2.6:c='Poêle'
    else:c='Cuisine'
    mv(o,c)
for a,b in(('cle','Lumière clé'),('contre','Contre-jour chaud'),('contre2','Contre-jour froid'),('face','Lumière douce'),('cam','Caméra')):
    if a in bpy.data.objects:bpy.data.objects[a].name=b
# cache ce qui alourdit : ville, ciel, fumee, enseigne
for o in cols['Décor'].objects:o.hide_viewport=True
for q in G['SMOKE']:q[0].hide_viewport=True
# animation : vraies cles
obs=list(PC.values())+[cam]
cam.rotation_mode='QUATERNION'
for f in range(0,241,6):
    pose(f/24)
    for o in obs:
        o.keyframe_insert('location',frame=f+1);o.keyframe_insert('rotation_quaternion' if o is cam else 'rotation_euler',frame=f+1)
        if o is not cam:o.keyframe_insert('scale',frame=f+1)
    cam.data.keyframe_insert('lens',frame=f+1)
# trajet de camera
KA=[(1.1,-4.9,.95),(-.5,-6.6,1.7),(-1.1,-3.7,1.75),(1.2,-3.6,1.8),(2.2,-4,3.3),(FX-2.1,FY-4,3.1),(FX-.6,FY-3,2.35),(FX-.1,FY-.75,4.4),(FX,FY,12),(FX,FY,30.5)]
cu=bpy.data.curves.new('Trajet caméra','CURVE');cu.dimensions='3D';sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(KA)-1)
for b,p in zip(sp.bezier_points,KA):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
o=bpy.data.objects.new('Trajet caméra',cu);cols['Caméra'].objects.link(o)
S.frame_start=1;S.frame_end=240;S.render.fps=24;S.frame_set(100);S.render.resolution_x=1080;S.render.resolution_y=1920;S.cycles.samples=64;S.cycles.preview_samples=48;S.cycles.use_preview_denoising=True
bpy.ops.wm.save_as_mainfile(filepath=W+'bl3/scene.blend');say('PRET',{k:len(v.objects) for k,v in cols.items()});os._exit(0)
