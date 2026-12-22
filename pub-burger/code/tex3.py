# ---------- detail : relief fin, usure, gouttes, epices
def det(m,scale,st,dist,kind='ShaderNodeTexNoise',stretch=(1,1,1),rough=None,rs=None):
    n,l,p=nodes(m);t=n.new(kind);t.inputs['Scale'].default_value=scale
    if kind=='ShaderNodeTexNoise':t.inputs['Detail'].default_value=7;t.inputs['Roughness'].default_value=.62
    c=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;l.new(c.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],t.inputs['Vector'])
    b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=dist;o=p.inputs['Normal']
    if o.is_linked:l.new(o.links[0].from_socket,b.inputs['Normal'])
    l.new(t.outputs[0],b.inputs['Height']);l.new(b.outputs[0],o)
    if p.inputs['Coat Weight'].default_value>0:l.new(b.outputs[0],p.inputs['Coat Normal'])
    if rough and not p.inputs['Roughness'].is_linked:
        r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value,r.inputs[4].default_value=rough
        q=t
        if rs:q=n.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=rs;q.inputs['Detail'].default_value=6;l.new(mp.outputs[0],q.inputs['Vector'])
        l.new(q.outputs[0],r.inputs[0]);l.new(r.outputs[0],p.inputs['Roughness'])
    return t
def mats(o):return o.data.materials
VOR='ShaderNodeTexVoronoi'
bun=mats(L['Pao'][1])[0]
bb0=mats(L['Pao'][0])[0].copy();mats(L['Pao'][0])[0]=bb0;n0,l0,p0=nodes(bb0);src=p0.inputs['Base Color'].links[0].from_socket;hs=n0.new('ShaderNodeHueSaturation');hs.inputs['Hue'].default_value=.462;hs.inputs['Saturation'].default_value=1.05;hs.inputs['Value'].default_value=1.12;l0.new(src,hs.inputs['Color'])
nb,lb,pb_=nodes(bun);sb=pb_.inputs['Base Color'].links[0].from_socket;hb=nb.new('ShaderNodeHueSaturation');hb.inputs['Hue'].default_value=.480;hb.inputs['Saturation'].default_value=.98;hb.inputs['Value'].default_value=1.04;lb.new(sb,hb.inputs['Color']);lb.new(hb.outputs[0],pb_.inputs['Base Color'])
tn=n0.new('ShaderNodeTexNoise');tn.inputs['Scale'].default_value=5;tn.inputs['Detail'].default_value=9;tn.inputs['Roughness'].default_value=.68;tc0=n0.new('ShaderNodeTexCoord');l0.new(tc0.outputs['Object'],tn.inputs['Vector']);rt=n0.new('ShaderNodeValToRGB');rt.color_ramp.elements[0].position=.44;rt.color_ramp.elements[0].color=(1,1,1,1);rt.color_ramp.elements[1].position=.72;rt.color_ramp.elements[1].color=(.62,.33,.13,1);l0.new(tn.outputs[0],rt.inputs[0]);mt=n0.new('ShaderNodeMix');mt.data_type='RGBA';mt.blend_type='MULTIPLY';mt.inputs[0].default_value=.8;l0.new(hs.outputs[0],mt.inputs[6]);l0.new(rt.outputs[0],mt.inputs[7]);l0.new(mt.outputs[2],p0.inputs['Base Color']);det(bb0,60,.5,.007)
det(bun,9,.35,.02);det(bun,55,.45,.006,rough=(.22,.5),rs=6)
le=mats(L['Alface'][0])[0];det(le,7,.5,.02,VOR);det(le,38,.4,.005,rough=(.16,.42),rs=9)
to=mats(L['Tomate'][0])[0];det(to,22,.4,.008);det(to,70,.25,.003,VOR,rough=(.05,.25),rs=8)
det(CH,26,.22,.006);det(CH,2,.12,.02,rough=(.22,.32),rs=2)
det(MEAT,30,.75,.010);det(MEAT,75,.55,.004,VOR);det(MEAT,150,.5,.003)
for m in(ONW,ONP):det(m,16,.35,.006,stretch=(1,1,5),rough=(.08,.28),rs=9)
for m in(PK,PKD):det(m,30,.45,.006,rough=(.08,.3),rs=9)
det(SM,30,.4,.004)
det(wood,30,.35,.008,stretch=(.15,6,6),rough=(.22,.6),rs=5);det(wood,3.2,.25,.02,VOR,stretch=(.2,2,2))
det(steel,60,.18,.004,stretch=(.03,1,1),rough=(.16,.46),rs=3)
det(iron,45,.6,.01,rough=(.35,.75),rs=8);det(dark,60,.25,.004,rough=(.2,.55),rs=4)
for m in pan.data.materials:det(m,70,.35,.006,rough=(.25,.6),rs=5)
det(tile,1.7,.3,.05);det(tile,24,.18,.008,rough=(.06,.5),rs=1.3)
n_,l_,p_=nodes(tile);bk_=[q for q in n_ if q.type=='TEX_BRICK'][0];bb=n_.new('ShaderNodeBump');bb.invert=True;bb.inputs['Strength'].default_value=.9;bb.inputs['Distance'].default_value=.05;l_.new(bk_.outputs['Fac'],bb.inputs['Height']);l_.new(p_.inputs['Normal'].links[0].from_socket,bb.inputs['Normal']);l_.new(bb.outputs[0],p_.inputs['Normal'])
det(duct,.5,.12,.08);det(duct,55,.10,.004,stretch=(1,1,.04),rough=(.24,.36),rs=.8)
det(roof,22,.7,.04,rough=(.04,.75),rs=.35);det(bl,1.5,.3,.05,rough=(.3,.8),rs=.5)
PERL=pb('perle',(.95,.97,1),.02,Alpha=.16,Specular_IOR_Level=1,Coat_Weight=1,Coat_Roughness=.01);JUS=pb('jusp',(1,.55,.18),.03,Alpha=.3,Specular_IOR_Level=1,Coat_Weight=1,Coat_Roughness=.01)
# gouttes posees sur les legumes
from mathutils.bvhtree import BVHTree
def beads(o,cnt,r0,r1,mat,squash=.6,up=-.2,seg=(14,8)):
    ms=o.data;ps=[p for p in ms.polygons if p.normal.z>up];ws=[p.area for p in ps]
    if not ps:return
    import bmesh
    b=bmesh.new()
    for p in rnd.choices(ps,ws,k=cnt):
        vs=[ms.vertices[i].co for i in p.vertices];w=[rnd.random()+.01 for _ in vs];s_=sum(w);c=sum((v*x/s_ for v,x in zip(vs,w)),Vector());r=lp(r0,r1,rnd.random()**2.5)
        M=Matrix.Translation(c)@p.normal.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((r*rnd.uniform(.85,1.2),r,r*squash,1));bmesh.ops.create_uvsphere(b,u_segments=seg[0],v_segments=seg[1],radius=1,matrix=M)
    me=bpy.data.meshes.new('b');b.to_mesh(me);b.free()
    for q in me.polygons:q.use_smooth=True
    q=obj('perles',me,mat);q.parent=o;return q
for o in L['Tomate']:beads(o,70,.006,.022,PERL)
for o in L['Alface']:beads(o,170,.005,.022,PERL,up=-1)
for k,g in PC.items():
    if k[:2] in('on','pi'):
        for c in g.children:beads(c,14,.004,.013,PERL,up=-1)
beads(PC['ch1'],0,.004,.01,PERL) if 0 else None
PEP=pb('poivre',(.02,.014,.01),.7);SEL=pb('sel',(.95,.95,.96),.15,Transmission_Weight=.5);MIE=pb('mie',(.62,.33,.12),.75)
beads(pt,150,.004,.012,PEP,.7,.1,(6,4));beads(pt,70,.004,.010,SEL,.9,.1,(5,4));beads(stk,170,.006,.018,PEP,.7,.1,(6,4));beads(stk,120,.006,.015,SEL,.9,.1,(5,4))
FAT=pb('jus',(1,.62,.25),.02,Transmission_Weight=.9,IOR=1.45);beads(stk,130,.006,.026,JUS,.45,.1);beads(pt,60,.005,.018,JUS,.45,-1)
import bmesh
for mat,cnt,r0,r1 in((MIE,120,.006,.024),(SEL,190,.004,.010),(PEP,150,.004,.010),(SM,26,.016,.022)):
    b=bmesh.new()
    for _ in range(cnt):
        a=rnd.random()*6.283;d=.62+abs(rnd.gauss(0,.45));r=rnd.uniform(r0,r1);bmesh.ops.create_icosphere(b,subdivisions=1,radius=r,matrix=Matrix.Translation((max(-1.6,min(1.6,math.cos(a)*d)),max(-1,min(1.2,.1+math.sin(a)*d*.75)),r*.6))@Euler((a,d*9,a*3)).to_matrix().to_4x4()@Matrix.Diagonal((1,rnd.uniform(.6,1),rnd.uniform(.5,.9),1)))
    me=bpy.data.meshes.new('miettes');b.to_mesh(me);b.free();obj('miettes',me,mat)
