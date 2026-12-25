# a eviter / a faire : le meme steak, le meme cadre. VUE = forme|matiere|lumiere|camera + 0 (rate) ou 1 (reussi)
VUE=os.environ['VUE'];V0=VUE[-1]=='0';ET=VUE[:-1]
S.render.resolution_x=int(os.environ.get('EXW','1040'));S.render.resolution_y=int(os.environ.get('EXH','620'))
_pose=pose;_pose(0);bpy.context.view_layer.update()
def tout(o):
    yield o
    for c_ in o.children:yield from tout(c_)
for k,g in PC.items():
    if k not in('bot','patty') and not(ET=='camera'):
        for o in tout(g):o.hide_render=True
PT_=next(o for o in tout(PC['patty']) if o.type=='MESH');bb=[PT_.matrix_world@Vector(c_) for c_ in PT_.bound_box];PZ0=min(v.z for v in bb);PZ1=max(v.z for v in bb);PR=(max(v.x for v in bb)-min(v.x for v in bb))/2;PC0=Vector((sum(v.x for v in bb)/8,sum(v.y for v in bb)/8,(PZ0+PZ1)/2))
print('STEAK',PT_.name,'z',round(PZ0,3),round(PZ1,3),'r',round(PR,3),'c',[round(x,3) for x in PC0],flush=True)
EL={n:bpy.data.objects[n] for n in('cle','contre','contre2','face','amb') if n in bpy.data.objects}
if VUE=='forme0':
    # un palet parfait
    PR*=.90;e_=.045;a_=(PZ1-PZ0)*.86;pts=[(0,0),(PR-e_,0)]+[(PR-e_+e_*math.sin(i*math.pi/16),e_-e_*math.cos(i*math.pi/16)) for i in range(1,9)]+[(PR-e_+e_*math.cos(i*math.pi/16),a_-e_+e_*math.sin(i*math.pi/16)) for i in range(0,9)]+[(0,a_)]
    d_=lathe('palet',pts,MEAT);d_.location=(PC0.x,PC0.y,PZ0)
    for q in d_.data.polygons:q.use_smooth=True
    for o in tout(PC['patty']):o.hide_render=True
if VUE=='matiere0':
    # chocolat fondu : relief adouci, une seule couleur, bien brillant
    CH=int(os.environ.get('CHOCO','1'));it,co,ro=[(6,(.17,.062,.028),.22),(22,(.25,.086,.032),.27),(45,(.34,.125,.045),.14)][CH]
    m_=pb('plastique',co,ro,Specular_IOR_Level=.6);PT_.data.materials.clear();PT_.data.materials.append(m_)
    mo=PT_.modifiers.new('lisse','SMOOTH');mo.factor=.8;mo.iterations=it
    for q in PT_.data.polygons:q.use_smooth=True
    print('CHOCO',CH,len(PT_.data.vertices),[m.type for m in PT_.modifiers],flush=True)
def lum(n,en,loc=None,col=None,sx=None,sy=None,cib=None):
    o=EL[n];o.data.energy=en
    if col:o.data.color=col
    if sx:o.data.size=sx;o.data.size_y=sy
    if loc:o.location=loc;o.rotation_euler=(Vector(cib or PC0)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
bg=w.node_tree.nodes['Background']
# viande plus chaude et plus juteuse
def viande(r,g_,b,cw=(.18,.62),cr_=.17):
    for x in MEAT.node_tree.nodes:
        if x.type=='VALTORGB':
            for k_,e in enumerate(x.color_ramp.elements):
                if 'o'+str(k_) not in x:x['o'+str(k_)]=list(e.color)
                c=x['o'+str(k_)]
                if max(c[:3])<.9:e.color=(c[0]*r,c[1]*g_,c[2]*b,1)
    q=p.inputs['Coat Weight'].links[0].from_node;q.inputs[3].default_value,q.inputs[4].default_value=cw;p.inputs['Coat Roughness'].default_value=cr_
# la lumiere de derriere n'eclaire que le burger : la planche ne brule pas
LK=bpy.data.collections.new('burger_seul')
for g in PC.values():
    for o in tout(g):
        if o.type=='MESH':LK.objects.link(o)
for o in S.objects:
    if o.name.startswith('palet'):LK.objects.link(o)
def bon(v=0):
    k=[(75,190,27,-6),(120,130,20,-6),(75,230,30,-6),(45,190,26,-4)][v]
    for n in('cle','contre','contre2'):EL[n].hide_render=False
    EL['contre'].light_linking.receiver_collection=LK
    lum('contre',k[0],(1.5,2.5,1.25),(1,.56,.26),1.5,.7);lum('cle',k[1],(-2.9,.5,1.25),(1,.72,.46),.9,.9);lum('face',k[2],(-1.2,-4.2,2.2),(1,.88,.74),2,2);lum('contre2',k[3]+12,(-1.2,3.2,2.2),(1,.6,.3),1.5,1);EL['amb'].data.energy=AM*.35
    bg.inputs[0].default_value=(.02,.018,.02,1);bg.inputs[1].default_value=.5
def flash(v=0):
    for n in('cle','contre','contre2'):EL[n].hide_render=True
    a=lp(-.42,-.26,.5);q=PC0+Vector((math.sin(a)*3.6,-math.cos(a)*3.6,2.1));lum('face',[190,280][v],tuple(q),(.93,.97,1),.5,.5);bg.inputs[0].default_value=(.92,.96,1,1);bg.inputs[1].default_value=[.55,.8][v];EL['amb'].data.energy=AM
AM=EL['amb'].data.energy;VI=[(1.25,.86,.58),(1.5,.95,.60),(1.25,.80,.50)]
viande(*VI[0]);flash() if VUE=='lumiere0' else bon()
if VUE=='camera0':
    bg.inputs[0].default_value=(.9,.95,1,1);bg.inputs[1].default_value=.16;EL['amb'].data.energy=AM*2
def pose(t):
    # t en secondes dans la vue (0 a 3,5)
    
    if t>=100:
        v=int(t-100);t=1.5
        if v<4:viande(*VI[0]);bon(v)
        elif v<6:viande(1.7,1.02,.62,*[((.18,.62),.17),((.35,.9),.13)][v-4]);bon(0)
        else:viande(*VI[0]);flash(v-6)
    _pose(0);u=cl(t/3.5);a=lp(-.42,-.26,u);R=3.95;el=lp(.50,.47,u);L=84;f=1.6;q=PC0+Vector((0,0,-.07))
    if VUE=='camera0':a=.06;R=6.4;el=.30;L=40;f=60;q=PC0+Vector((0,0,.55))
    if VUE=='camera1':
        e=cl((t-1.0)/2.5);e=e*e*(3-2*e);a=lp(-.60,-.22,e);R=lp(5.5,4.5,e);el=lp(.30,.20,e);L=84;f=.5;q=Vector((PC0.x,PC0.y,lp(.50,.47,e)))
    p=q+Vector((math.sin(a)*math.cos(el),-math.cos(a)*math.cos(el),math.sin(el)))*R;cam.location=p;cam.rotation_mode='QUATERNION';cam.rotation_quaternion=(q-p).to_track_quat('-Z','Y');cam.data.lens=L
    cam.data.dof.use_dof=VUE not in('camera0',);cam.data.dof.focus_distance=R-PR*.62;cam.data.dof.aperture_fstop=f
def flou(t):return False
