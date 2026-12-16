import numpy as np, cv2, math, subprocess, sys, glob, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0,'fonds'); import exo_anim as EX, studio as ST
BGM=os.environ.get('BG','exo')
W,H,FPS=1080,1920,30
SRC=sorted(glob.glob(os.environ.get('S4DIR','../can/s4_d')+'/f_*.png'))
C=[78,150,222]; NF=len(SRC)
NAMES=[('GOÛT','DOUBLE LITCHI'),('GOÛT','ABRICOT FRAMBOISE'),('GOÛT','PÊCHE BLANCHE'),('GOÛT','POMME RHUBARBE')]
ACC=[(214,96,236),(255,128,160),(255,205,70),(255,140,205)]
FB=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',74)
FS=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',44)
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def sm5(x): x=max(0,min(1,x)); return x*x*x*(x*(6*x-15)+10)
def bg(t):
    f=t*FPS; k=sum(1 for c in C if f>=c+4); 
    # fondu centré sur chaque tour rapide
    k0=sum(1 for c in C if f>=c-6); fr=0.0
    for j,c in enumerate(C):
        if c-6<=f<c+6: k0=j; fr=sm((f-(c-6))/12)
    g0,top0,mid0=EX.GR[k0]; g1,top1,mid1=EX.GR[min(k0+1,3)] if fr>0 else EX.GR[k0]
    return g0,g1,top0,top1,fr
def background(t):
    # réutilise le rendu du fond exotique en imposant le goût
    f=t*FPS; idx=sum(1 for c in C if f>=c); w=0.0; a=idx; b=idx
    for j,c in enumerate(C):
        if c-10<=f<c+10: a,b,w=j,j+1,sm5((f-(c-10))/20)
    if BGM=='studio':
        return studio_bg(t), np.array(ACC[a],np.float32)*(1-w)+np.array(ACC[b],np.float32)*w
    EX.SEG=1e9
    save=EX.GR
    mix=[(save[a][0]*(1-w)+save[b][0]*w, save[a][1]*(1-w)+save[b][1]*w, save[a][2]*(1-w)+save[b][2]*w)]*4
    EX.GR=mix; img=EX.frame(int(t*FPS)).astype(np.float32); EX.GR=save
    return img, np.array(ACC[a],np.float32)*(1-w)+np.array(ACC[b],np.float32)*w
XX=np.arange(W,dtype=np.float32)[None,:]
def prog(f,c): return 0.5*(1+math.erf((f-c)/7.0))   # avance du tour = suit la vitesse de la canette
def shiftx(img,dx):
    M=np.float32([[1,0,dx],[0,1,0]]); return cv2.warpAffine(img,M,(W,H),borderMode=cv2.BORDER_REFLECT)
def studio_bg(t):
    f=t*FPS; k=sum(1 for c in C if f>=c+18)
    if k<3 and f>=C[k]-18:
        c=C[k]; u=prog(f,c); a,b=k,k+1
    else:
        return shiftx(ST.frame(t,min(k,3),min(k,3),0),18*math.sin(t*0.45))
    # le fond glisse vers la droite avec la canette ; le nouveau goût entre par la gauche
    D=0.55*W; bx=u*(W+2*D)-D
    A=shiftx(ST.frame(t,a,a,0),u*W*0.7+18*math.sin(t*0.45))
    B=shiftx(ST.frame(t,b,b,0),(u-1)*W*0.7+18*math.sin(t*0.45))
    m=np.clip((bx-XX)/D+0.5,0,1); m=m*m*(3-2*m)          # 1 = nouveau goût (à gauche de la frontière)
    img=A*(1-m[...,None])+B*m[...,None]
    sp=math.exp(-((f-c)/7.0)**2)
    kx=int(1+90*sp)|1
    if kx>3: img=cv2.blur(img,(kx,1))                       # flou de mouvement du fond
    ang=3.0*sp                                              # légère bascule
    M=cv2.getRotationMatrix2D((W/2,H*0.5),ang,1.0+0.02*sp); img=cv2.warpAffine(img,M,(W,H),borderMode=cv2.BORDER_REFLECT)
    return img
def text_layer(t):
    f=t*FPS; k=sum(1 for c in C if f>=c)
    t_in=(0 if k==0 else C[k-1]+14)/FPS+(0.9 if k==0 else 0)
    t_out=(C[k]-12)/FPS if k<3 else 99
    L=Image.new('L',(W,420),0); d=ImageDraw.Draw(L)
    small,big=NAMES[k]; words=big.split(' ')
    items=[(small,FS,0)]+[(wd,FB,1) for wd in words]
    y=40; x0=80; xs=x0
    out=0 if t<t_out-0.25 else sm((t-(t_out-0.25))/0.25)
    for i,(wd,fnt,row) in enumerate(items):
        ti=t_in+0.11*i; a=sm((t-ti)/0.28)*(1-out)
        if a<=0: continue
        if row==0: pos=(x0,y)
        else: pos=(x0,y+58+(i-1)*82)
        lay=Image.new('L',(W,420),0); ImageDraw.Draw(lay).text((pos[0],pos[1]+int(30*(1-a))),wd,font=fnt,fill=int(255*a))
        bl=(1-a)*10+out*8
        if bl>0.3: lay=lay.filter(ImageFilter.GaussianBlur(bl))
        L=Image.fromarray(np.maximum(np.asarray(L),np.asarray(lay)))
    return np.asarray(L,np.float32)/255
_c={}
def can(i):
    i=min(i,NF-1)
    if i in _c: return _c[i]
    im=cv2.imread(SRC[i],cv2.IMREAD_UNCHANGED)
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    o=np.dstack([im[:,:,2],im[:,:,1],im[:,:,0],im[:,:,3]]); _c.clear(); _c[i]=o; return o
DUR=NF/FPS
_r=np.random.default_rng(4)
STREAKS=[(H//2*0.5+_r.normal(0,H//2*0.16),_r.uniform(80,300),_r.uniform(0.7,1.3),_r.uniform(0.3,0.9)) for _ in range(16)]
def frame(fi):
    t=fi/FPS; img,acc=background(t)
    # vitesse de rotation (douce) et position cumulée des traînées
    sp=sum(math.exp(-((fi-c)/7.0)**2) for c in C)
    pos=sum(7.0*math.sqrt(math.pi)/2*(1+math.erf((fi-c)/7.0)) for c in C)
    # léger zoom du fond qui suit la caméra pendant les tours (parallaxe)
    z=1+0.03*sp+0.01*math.sin(t*0.6)
    M=cv2.getRotationMatrix2D((W/2,H*0.48),0,z); img=cv2.warpAffine(img,M,(W,H),borderMode=cv2.BORDER_REFLECT)
    img*=1+0.10*sp   # le halo s'illumine au pic du tour
    if sp>0.02:
        st=np.zeros((H//2,W//2),np.float32)
        for k,(y,ln,v,lv) in enumerate(STREAKS):
            x=((pos*v*38+k*137)%(W//2+ln))-ln
            cv2.line(st,(int(x*16),int(y*16)),(int((x+ln)*16),int(y*16)),lv,2,cv2.LINE_AA,4)
        st=cv2.GaussianBlur(st,(0,0),sigmaX=9,sigmaY=1.6); st=cv2.resize(st,(W,H))
        img+=st[...,None]*(acc*0.5+60)*sp*0.55
    c=can(fi); a=c[:,:,3:4]/255
    # ombre douce de la canette sur le fond
    sh=cv2.GaussianBlur(c[:,:,3],(0,0),40)/255; sh=np.roll(sh,(60,40),(0,1)); img*=(1-0.35*sh[...,None])
    img=img*(1-a)+c[:,:,:3]*a
    tl=text_layer(t); y0=100
    glow=cv2.GaussianBlur(tl,(0,0),16); shad=cv2.GaussianBlur(tl,(0,0),22)
    reg=img[y0:y0+420]; reg*=(1-0.55*np.clip(shad*1.6,0,1)[...,None]); reg+=glow[...,None]*acc*0.9; reg[:]=reg*(1-tl[...,None])+255*tl[...,None]
    return np.ascontiguousarray(np.clip(img,0,255).astype(np.uint8))
if __name__=='__main__':
    if len(sys.argv)>2:
        for ts in sys.argv[2:]: cv2.imwrite(f'chk4_{ts}.jpg',frame(int(float(ts)*FPS))[:,:,::-1])
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
    for fi in range(NF): p.stdin.write(frame(fi).tobytes())
    p.stdin.close(); p.wait(); print('ok',NF/FPS)
