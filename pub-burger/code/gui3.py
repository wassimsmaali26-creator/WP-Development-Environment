import bpy,sys,os,time,traceback,json
W='/tmp/claude-0/s/569028874983/scratchpad/burger/';os.chdir(W);sys.path.insert(0,W);os.environ['CUT']='A'
log=open(W+'bl3/log.txt','a',buffering=1);T0=time.time()
def say(*a):print(round(time.time()-T0,1),*a,file=log)
sys.argv=['blender','--','still','1080','8','bl3/x','0']
G={'__name__':'film','__file__':W+'film3.py'}
import lib
_l=lib.load
def load2(*a,**k):
    r=_l(*a,**k)
    for m in bpy.data.materials:
        if not m.use_nodes:continue
        n,l=m.node_tree.nodes,m.node_tree.links
        if any(q.type=='BSDF_PRINCIPLED' for q in n) or any(q.type=='EMISSION' for q in n):
            for q in n:
                if q.type=='BSDF_PRINCIPLED':q.name='Principled BSDF'
            continue
        im=[q for q in n if q.type=='TEX_IMAGE'];d=[q for q in n if q.type=='BSDF_DIFFUSE'];o=[q for q in n if q.type=='OUTPUT_MATERIAL']
        if not o:continue
        src=None
        if d and d[0].inputs[0].is_linked:src=d[0].inputs[0].links[0].from_socket
        elif im:src=im[0].outputs[0]
        p=n.new('ShaderNodeBsdfPrincipled');p.name='Principled BSDF';p.inputs['Roughness'].default_value=.4
        if src:l.new(src,p.inputs['Base Color'])
        l.new(p.outputs[0],o[0].inputs[0])
    return r
lib.load=load2
def build():
    try:
        s=open('film3.py').read();s=s[:s.index("import json as _j")];s=s.replace("if os.environ.get('NET','1')=='1' and PASS=='beau':alleger()","");assert "pt=patty(.60,.088,'patty')" in s;s=s.replace("pt=patty(.60,.088,'patty')","pt=patty(.60,.088,'patty',M=84)");s=s.replace("bpy.ops.wm.read_factory_settings(use_empty=True)","[bpy.data.objects.remove(o,do_unlink=True) for o in list(bpy.data.objects)]")
        exec(compile(s,'film3.py','exec'),G);say('scene ok',len(bpy.data.objects))
        G['pose'](4.0);bpy.context.view_layer.update();bpy.ops.wm.save_as_mainfile(filepath=W+'bl3/scene.blend');say('sauve')
    except Exception:say(traceback.format_exc())
    os._exit(0) if bpy.app.background else None
build()
