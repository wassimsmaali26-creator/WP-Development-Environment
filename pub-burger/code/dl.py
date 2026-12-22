import gzip,json,sys,urllib.request,concurrent.futures as cf,os
P=json.load(gzip.open('paths.gz'))
def g(u):
    if not os.path.exists(u+'.glb'): urllib.request.urlretrieve('https://huggingface.co/datasets/allenai/objaverse/resolve/main/'+P[u],u+'.glb')
    return u,os.path.getsize(u+'.glb')//1000
with cf.ThreadPoolExecutor(8) as e:
    for r in e.map(g,sys.argv[1:]):print(r)
