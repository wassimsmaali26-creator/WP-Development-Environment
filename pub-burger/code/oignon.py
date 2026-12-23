# vrai oignon : fibres dans la hauteur, couches sur la tranche, chair translucide ; VEIN (0 -> 1) regle la force
for i_,rr_ in enumerate((.42,.33,.25,.36,.22,.29)):
    for o in PC[f'on{i_}'].children:
        if len(o.data.materials)<2:continue
        a=o.data.attributes.new('rad','FLOAT','POINT')
        for v in o.data.vertices:
            an=math.atan2(v.co.y,v.co.x);k=1+.05*math.sin(2*an+rr_*9)+.025*math.sin(3*an+rr_*20);a.data[v.index].value=(math.hypot(v.co.x,v.co.y)/k-rr_+.028)/.056
VEIN=[]
def fibres(m,cl,ck,bump_):
    n,l,p=nodes(m);N=n.new
    def M(op,a,b=None,c=None):
        q=N('ShaderNodeMath');q.operation=op
        for i,x in enumerate((a,b,c)):
            if x is None:continue
            if isinstance(x,(int,float)):q.inputs[i].default_value=x
            else:l.new(x,q.inputs[i])
        return q.outputs[0]
    tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');l.new(tc.outputs['Object'],sp.inputs[0]);an=M('ARCTAN2',sp.outputs[1],sp.outputs[0]);at=N('ShaderNodeAttribute');at.attribute_name='rad';rad=at.outputs['Fac']
    def bruit(fa,fz,fr,sc,det_=3):
        cb=N('ShaderNodeCombineXYZ');l.new(M('MULTIPLY',M('SINE',an),fa),cb.inputs[0]);l.new(M('MULTIPLY',M('COSINE',an),fa),cb.inputs[1]);l.new(M('ADD',M('MULTIPLY',sp.outputs[2],fz),M('MULTIPLY',rad,fr)),cb.inputs[2]);t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=det_;t.inputs['Roughness'].default_value=.55;l.new(cb.outputs[0],t.inputs['Vector']);return t.outputs[0]
    fin=bruit(1,.5,.05,46);gros=bruit(1,.3,.05,9)
    v=N('ShaderNodeMapRange');v.interpolation_type='SMOOTHSTEP';l.new(fin,v.inputs[0]);v.inputs[1].default_value=.46;v.inputs[2].default_value=.68
    g=N('ShaderNodeMapRange');l.new(gros,g.inputs[0]);g.inputs[1].default_value=.40;g.inputs[2].default_value=.68
    # couches concentriques sur la tranche, et bord violet
    lay=M('POWER',M('ABSOLUTE',M('SINE',M('MULTIPLY',M('ADD',rad,M('MULTIPLY',gros,.35)),9.4))),7);bord=M('POWER',M('MAXIMUM',rad,0),5)
    k=M('MINIMUM',M('ADD',M('ADD',M('MULTIPLY',v.outputs[0],.62),M('MULTIPLY',g.outputs[0],.42)),M('ADD',M('MULTIPLY',lay,.22),M('MULTIPLY',bord,.55 if bump_ else 0))),1)
    val=N('ShaderNodeValue');val.outputs[0].default_value=1;VEIN.append(val);mx=N('ShaderNodeMix');mx.data_type='RGBA';l.new(M('MULTIPLY',k,val.outputs[0]),mx.inputs[0]);mx.inputs[6].default_value=(*cl,1);mx.inputs[7].default_value=(*ck,1)
    s=p.inputs['Base Color']
    if s.is_linked:l.remove(s.links[0])
    l.new(mx.outputs[2],s)
    b=N('ShaderNodeBump');b.inputs['Distance'].default_value=.0035;l.new(M('MULTIPLY',val.outputs[0],.55),b.inputs['Strength']);l.new(M('SUBTRACT',1,fin),b.inputs['Height']);nr=p.inputs['Normal']
    if nr.is_linked:l.new(nr.links[0].from_socket,b.inputs['Normal'])
    l.new(b.outputs[0],nr);l.new(b.outputs[0],p.inputs['Coat Normal'])
    return p
p_=fibres(ONW,(.93,.86,.90),(.50,.20,.40),True);p_.inputs['Subsurface Scale'].default_value=.075;p_.inputs['Subsurface Weight'].default_value=.62
fibres(ONP,(.36,.03,.16),(.66,.27,.46),False)
