# finition : images manquantes par flux optique, stabilisation du grain, nettete, halo, etalonnage, sortie 1440x2560
import cv2,numpy as np,os,sys,json
d,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);src=f'F/{d}/';dst=f'../making/B/F2/{d}/';os.makedirs(dst,exist_ok=True)
rd=lambda k:cv2.imread(src+'%04d.jpg'%k)
def brut(k):
    x=rd(k)
    if x is not None:return x if x.shape[1]==1080 else cv2.resize(x,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
    p,q=rd(k-1),rd(k+1)
    if p is None or q is None:return None
    if p.shape[1]!=1080:p=cv2.resize(p,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
    if q.shape[1]!=1080:q=cv2.resize(q,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
    g=[cv2.cvtColor(z,cv2.COLOR_BGR2GRAY) for z in(p,q)];D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);f=D.calc(g[0],g[1],None);r=D.calc(g[1],g[0],None)
    h,w=g[0].shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));A=cv2.remap(p,X+.5*r[...,0],Y+.5*r[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);B=cv2.remap(q,X+.5*f[...,0],Y+.5*f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);return cv2.addWeighted(A,.5,B,.5,0)
def temporel(k):
    # moyenne guidee par le mouvement avec les voisines, seulement la ou elles concordent
    c=brut(k)
    if c is None:return None
    if d=='fil':return c
    G=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY);acc=c.astype(np.float32);W=np.ones(G.shape,np.float32);h,w=G.shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
    for n in(k-1,k+1):
        o=brut(n)
        if o is None:continue
        f=D.calc(G,cv2.cvtColor(o,cv2.COLOR_BGR2GRAY),None);m=cv2.remap(o,X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32);e=cv2.GaussianBlur(np.abs(m-c).max(2),(0,0),2.5);v=np.clip(1-(e-3)/9,0,1)*np.clip(1-(np.hypot(f[...,0],f[...,1])-14)/14,0,1);acc+=m*v[...,None];W+=v
    return acc/W[...,None]
for k in range(a,b):
    if os.path.exists(dst+'%04d.jpg'%k):continue
    x=temporel(k)
    if x is None:continue
    x=cv2.resize(x.astype(np.float32),(1440,2560),interpolation=cv2.INTER_LANCZOS4);x=np.clip(x,0,255)
    if d!='fil':
        x+=(x-cv2.GaussianBlur(x,(0,0),1.6))*.55;x+=(x-cv2.GaussianBlur(x,(0,0),14))*.10
        y=np.clip(x,0,255)/255;hl=np.clip((y-.62)/.38,0,1)**1.5*y;s=cv2.resize(hl,(360,640),interpolation=cv2.INTER_AREA);g=cv2.GaussianBlur(s,(0,0),5)*.30+cv2.GaussianBlur(s,(0,0),22)*.22;g=cv2.resize(g,(1440,2560),interpolation=cv2.INTER_CUBIC);y=1-(1-y)*(1-np.clip(g,0,1))
        y=y+.055*np.sin(2*np.pi*(y-.5))*-1*-1*(1 if True else 0);l=y@np.array([.114,.587,.299],np.float32);y=l[...,None]+(y-l[...,None])*1.07
        Yv,Xv=np.mgrid[-1:1:2560j,-1:1:1440j];y*=(1-.17*np.clip((Xv**2*.8+Yv**2)-.55,0,1))[...,None].astype(np.float32);x=y*255
    cv2.imwrite(dst+'%04d.jpg'%k,np.clip(x+np.random.default_rng(k).normal(0,1.1,x.shape[:2])[...,None],0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
