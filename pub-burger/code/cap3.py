import bpy,os,subprocess,time,traceback,math
from mathutils import Vector,Quaternion
W='/tmp/claude-0/s/569028874983/scratchpad/burger/bl3/';ST=os.environ['STEP'];os.makedirs(W+ST,exist_ok=True);log=open(W+'cap_'+ST+'.txt','w',buffering=1);T=time.time()
def say(*a):print(round(time.time()-T,1),*a,file=log)
C=bpy.context;C.preferences.view.show_splash=False;C.preferences.view.ui_scale=1.3;C.preferences.view.show_statusbar_version=True if hasattr(C.preferences.view,'show_statusbar_version') else None
S=bpy.context.scene
def areas():
    w=bpy.context.window_manager.windows[0];return w,{a.type:a for a in w.screen.areas}
def v3():
    w,a=areas();return a['VIEW_3D'].spaces[0]
def shot(n):subprocess.run(['import','-display',os.environ['DISPLAY'],'-window','root','-quality','95',W+n+'.png']);say('shot',n)
def view(loc,dist,rot):
    r=v3().region_3d;r.view_perspective='PERSP';r.view_location=loc;r.view_distance=dist;r.view_rotation=rot
def look(az,el):return Quaternion((0,0,1),math.radians(az))@Quaternion((1,0,0),math.radians(90-el))
def sel(n):
    for o in bpy.context.view_layer.objects:
        if o.select_get():o.select_set(False)
    o=bpy.data.objects[n];o.select_set(True);bpy.context.view_layer.objects.active=o
def sh(t,xr=False):
    s=v3().shading;s.type=t
    s=v3();s.lens=50;s.overlay.show_relationship_lines=False;s.overlay.show_extras=True
def split():
    w,a=areas();ar=a['VIEW_3D'];rg=[r for r in ar.regions if r.type=='WINDOW'][0]
    with bpy.context.temp_override(window=w,area=ar,region=rg):bpy.ops.screen.area_split(direction='HORIZONTAL',factor=.42)
def nodes():
    w,a=areas();vs=[x for x in w.screen.areas if x.type=='VIEW_3D'];lo=min(vs,key=lambda x:x.y);lo.ui_type='ShaderNodeTree'
def nview():
    w,a=areas();ar=a['NODE_EDITOR'];rg=[r for r in ar.regions if r.type=='WINDOW'][0]
    with bpy.context.temp_override(window=w,area=ar,region=rg):bpy.ops.node.view_all()
def lamp(n):
    sel(n);w,a=areas();a['PROPERTIES'].spaces[0].context='DATA'
def only(*L):
    for o in bpy.data.collections['Lumières'].objects:o.hide_viewport=o.name not in L and o.name in('Lumière clé','Contre-jour chaud','Contre-jour froid','Lumière douce')
def camv():
    r=v3().region_3d;r.view_perspective='CAMERA';w,a=areas();ar=a['VIEW_3D'];rg=[q for q in ar.regions if q.type=='WINDOW'][0]
    with bpy.context.temp_override(window=w,area=ar,region=rg):bpy.ops.view3d.view_center_camera()

B=bpy.data.collections['Burger'].objects
def many(*P):
    vl=bpy.context.view_layer
    for o in vl.objects:
        if o.select_get():o.select_set(False)
    L=[o for o in B if any((o.name if o.parent is None else o.parent.name).startswith(p) for p in P)]
    for o in L:o.select_set(True)
    vl.objects.active=[o for o in L if o.name.startswith(P[-1])][0]
def clean():
    s=v3();s.overlay.show_extras=False;s.overlay.show_cursor=False;s.overlay.show_floor=True;s.show_gizmo=True
def arrange():
    for m in bpy.data.materials:
        if not m.use_nodes:continue
        nt=m.node_tree;out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL']
        if not out:continue
        D={out[0]:0};Q=[out[0]]
        while Q:
            a=Q.pop(0)
            for i in a.inputs:
                for l in i.links:
                    if D.get(l.from_node,-1)<D[a]+1 and D[a]<9:D[l.from_node]=D[a]+1;Q.append(l.from_node)
        Y={}
        for n,d in sorted(D.items(),key=lambda x:x[1]):
            n.select=False;n.location=(-d*310,-Y.get(d,0));Y[d]=Y.get(d,0)+{'BSDF_PRINCIPLED':640,'TEX_NOISE':330,'VALTORGB':290,'TEX_IMAGE':330,'MAPPING':380}.get(n.type,230)
        for n in list(nt.nodes):
            if n not in D:nt.nodes.remove(n)
def split():
    w,a=areas();ar=a['VIEW_3D'];rg=[r for r in ar.regions if r.type=='WINDOW'][0]
    with bpy.context.temp_override(window=w,area=ar,region=rg):bpy.ops.screen.area_split(direction='HORIZONTAL',factor=.42)
def nodes():
    w,a=areas();vs=[x for x in w.screen.areas if x.type=='VIEW_3D'];lo=min(vs,key=lambda x:x.y);lo.ui_type='ShaderNodeTree'
def nview():
    w,a=areas();ar=a['NODE_EDITOR'];rg=[r for r in ar.regions if r.type=='WINDOW'][0]
    with bpy.context.temp_override(window=w,area=ar,region=rg):bpy.ops.node.view_all()
def lamp(n):
    sel(n);w,a=areas();a['PROPERTIES'].spaces[0].context='DATA'
def only(*L):
    for o in bpy.data.collections['Lumières'].objects:o.hide_viewport=o.name not in L and o.name in('Lumière clé','Contre-jour chaud','Contre-jour froid','Lumière douce')
def camv():
    r=v3().region_3d;r.view_perspective='CAMERA';w,a=areas();ar=a['VIEW_3D'];rg=[q for q in ar.regions if q.type=='WINDOW'][0]
    with bpy.context.temp_override(window=w,area=ar,region=rg):bpy.ops.view3d.view_center_camera()

ez=lambda u:u*u*(3-2*u)
def act(n):
    many(n);o=[o for o in B if o.type=='MESH' and (o.name==n or (o.parent and o.parent.name.startswith(n))) and o.data.materials][0];bpy.context.view_layer.objects.active=o
F=[]   # (fonction, attente, nom ou None)
if ST=='forme':
    def fr(k):
        def f():
            if k==0:clean()
            if k in(0,24):sh('WIREFRAME' if k==0 else 'SOLID');v3().shading.show_xray_wireframe=False;clean()
            if k%12==0:many(*[('Steak','Cheddar'),('Steak','Cheddar','Tomate','Oignon'),('Salade','Tomate','Oignon'),('Pain','Salade','Tomate','Oignon','Cornichon','Cheddar','Steak')][k//12])
            S.frame_set(62+k);view((0,0,1.72),7.6,look(-34+40*k/48,5))
        return f
    F=[(fr(k),0.02,'%04d'%k) for k in range(48)]
if ST=='matiere':
    def a0():sh('MATERIAL');clean();arrange();view((0,0,1.72),11,look(6,5));S.frame_set(110);split()
    F=[(a0,2,None),(lambda:nodes(),2,None),(lambda:act('Steak'),25,None)]
    def fr(k):
        def f():
            if k%6==0:act(['Steak','Cheddar','Tomate 1','Salade 1'][k//6])
            S.frame_set(110+2*k);view((0,0,1.72),10.6,look(6+14*k/24,5))
        return f
    for k in range(24):
        if k%6==0:F+=[(fr(k),.4,None),(nview,.5,None)]
        F.append((fr(k),.02,'%04d'%k))
if ST=='camera':
    cu=bpy.data.objects['Trajet caméra'];cam=S.camera
    def c0():
        sh('SOLID');clean();v3().overlay.show_extras=True;cam.animation_data_clear();cam.data.animation_data_clear();cam.data.display_size=3.4;cu.data.bevel_depth=.11;cu.color=(1,.32,.02,1);v3().shading.color_type='OBJECT';C.preferences.view.ui_line_width='THICK';cam.data.lens=35;cam.rotation_mode='QUATERNION'
        for o in bpy.data.collections['Conduit'].objects:o.display_type='WIRE'
        for o in bpy.data.collections['Lumières'].objects:o.hide_viewport=True
        for x in(bpy.data.collections['Cuisine'].objects):
            if x.dimensions.z>14:x.hide_viewport=True
        sel('Trajet caméra')
    from mathutils.geometry import interpolate_bezier
    b=cu.data.splines[0].bezier_points;PT=[]
    for p,q in zip(b,b[1:]):PT+=interpolate_bezier(p.co,p.handle_right,q.handle_left,q.co,40)[:-1]
    LN=[0]
    for p,q in zip(PT,PT[1:]):LN.append(LN[-1]+(q-p).length**.6)
    def fr(k):
        def f():
            u=ez(k/47)*LN[-1];j=next(i for i,x in enumerate(LN) if x>=u);p=PT[j]
            cam.location=p;q=PT[min(j+14,len(PT)-1)];tg=Vector((0,0,1.7)) if j<120 else (Vector((9.2,.6,.4)) if j<255 else p+Vector((0,.02,5)));cam.rotation_quaternion=(tg-p).to_track_quat('-Z','Y')
            S.frame_set(1+k*5);view((4,0,14.5-1.5*k/47),58-6*k/47,look(-36+14*k/47,10))
        return f
    F=[(c0,1.5,None)]+[(fr(k),.02,'%04d'%k) for k in range(48)]
if ST=='vue':
    import json
    from bpy_extras.view3d_utils import location_3d_to_region_2d as l2
    def z0():S.frame_set(240);sh('SOLID');clean();camv();many('Steak','Cheddar')
    def z1():
        w,a=areas();ar=a['VIEW_3D'];rg=[q for q in ar.regions if q.type=='WINDOW'][0];r3=ar.spaces[0].region_3d;c=S.camera;P=[l2(rg,r3,c.matrix_world@p) for p in c.data.view_frame(scene=S)];json.dump([[rg.x+p.x,1412-(rg.y+p.y)] for p in P],open(W+'cadre.json','w'))
    def im():
        w,a=areas();ar=a['VIEW_3D'];ar.ui_type='IMAGE_EDITOR'
        for n in('parfum','basket','bague','sac','lunettes','casque'):bpy.data.images.load(W+'../prod/'+n+'.jpg').name=n.capitalize()
    def img(n):
        def f():
            w,a=areas();ar=a['IMAGE_EDITOR'];ar.spaces[0].image=bpy.data.images[n.capitalize()];rg=[r for r in ar.regions if r.type=='WINDOW'][0]
            with bpy.context.temp_override(window=w,area=ar,region=rg):bpy.ops.image.view_all(fit_view=True)
        return f
    F=[(z0,2,None),(z1,.2,'vue'),(im,1,None)]
    for n in('parfum','basket','bague','sac','lunettes','casque'):F+=[(img(n),.8,None),(lambda:None,.2,n)]
if ST=='lumiere':
    ALL=['Lumière clé','Contre-jour chaud','Contre-jour froid','Lumière douce']
    def l0():S.render.engine='CYCLES';S.cycles.preview_samples=40;only();clean();S.frame_set(150);view((0,0,1.72),7.6,look(20,5));lamp(ALL[0]);sh('RENDERED');clean()
    F=[(l0,14,'0000')]
    def on(k):return lambda:(only(*ALL[:k+1]),lamp(ALL[k]))
    for k in range(4):F+=[(on(k),2,'%04d'%(k*4+1)),(lambda:None,5,'%04d'%(k*4+2)),(lambda:None,14,'%04d'%(k*4+3)),(lambda:None,30 if k<3 else 75,'%04d'%(k*4+4))]
i=0;ph=0
def run():
    global i,ph
    try:
        if i>=len(F):say('FIN');os._exit(0)
        f,wt,n=F[i]
        if ph==0:
            f();w,a=areas()
            for x in w.screen.areas:x.tag_redraw()
            ph=1;return wt
        if n:
            if ST!='lumiere':bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP',iterations=1)
            shot(ST+'/'+n)
        i+=1;ph=0;return .01
    except Exception:say('Error',traceback.format_exc());os._exit(1)
bpy.app.timers.register(run,first_interval=4)
