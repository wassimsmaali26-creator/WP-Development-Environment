# images intermediaires par flux optique, nettete douce, sortie 1200x715 : postx.py vue debut fin
import cv2,numpy as np,os,sys
v,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);src=f'F/x/{v}/';dst=f'../making/B/F2/x/{v}/';os.makedirs(dst,exist_ok=True)
K=sorted(int(f[:4]) for f in os.listdir(src) if f.endswith('.jpg') and 'tmp' not in f);rd=lambda k:cv2.imread(src+'%04d.jpg'%k);D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);C={}
def paire(p,q):
    if (p,q) not in C:
        C.clear();A,B=rd(p),rd(q);g=[cv2.cvtColor(z,cv2.COLOR_BGR2GRAY) for z in(A,B)];C[p,q]=(A,B,D.calc(g[0],g[1],None),D.calc(g[1],g[0],None))
    return C[p,q]
def img(k):
    if k in K:return rd(k)
    p=max(x for x in K if x<k);q=min(x for x in K if x>k);A,B,f,r=paire(p,q);u=(k-p)/(q-p);h,w=A.shape[:2];X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    ft=-(1-u)*u*f+u*u*r;fr=(1-u)**2*f-u*(1-u)*r
    return cv2.addWeighted(cv2.remap(A,X+ft[...,0],Y+ft[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),1-u,cv2.remap(B,X+fr[...,0],Y+fr[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),u,0)
for k in range(a,b):
    x=cv2.resize(img(k),(1200,715),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);x+=(x-cv2.GaussianBlur(x,(0,0),1.5))*.45
    cv2.imwrite(dst+'%04d.jpg'%k,np.clip(x+np.random.default_rng(k).normal(0,1.,x.shape[:2])[...,None],0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
