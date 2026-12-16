import numpy as np, cv2, math, subprocess, sys
W,H,FPS=1080,1920,30
S=0.5   # calcul à demi-résolution puis agrandi (fond flou de toute façon)
w,h=int(W*S),int(H*S)
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
G=[[(255,170,90),(230,40,70),(60,0,20)],[(255,120,200),(110,40,190),(20,5,45)],
   [(255,225,120),(245,110,30),(70,20,0)],[(255,190,120),(235,40,140),(60,0,35)]]
ORDER=[1,0,2,3]           # litchi, abricot, pêche, pomme
SEG=2.2; DUR=SEG*4
def grad(c):
    top,mid,bot=[np.array(x,np.float32) for x in c]; t=yy/h
    a=np.clip(t/0.45,0,1)[...,None]; b=np.clip((t-0.45)/0.55,0,1)[...,None]
    return np.where(t[...,None]<0.45, top*(1-a)+mid*a, mid*(1-b)+bot*b), top, mid
GR=[grad(G[i]) for i in ORDER]
rng=np.random.default_rng(5)
# palmes : (x,y,angle,longueur,phase,couche)
PALMS=[(-30,-40,40,560,0.0,0),(w+40,60,145,520,1.3,0),(-60,h*0.80,-28,470,2.1,1),(w+50,h*0.62,200,430,0.7,1),(w*0.5,-90,95,380,2.9,1)]
LEAF=[[(rng.uniform(0.85,1.15),rng.uniform(-0.08,0.08)) for _ in range(34)] for _ in PALMS]
def palm(mask,cx,cy,ang,L,t,ph,leaf):
    sway=0.06*math.sin(t*1.1+ph)+0.025*math.sin(t*2.7+ph*1.7)
    pts=[]
    for k in range(40):
        u=k/39; a=math.radians(ang)+(0.75+sway*3)*u*u+sway
        if k==0: x,y=cx,cy
        else: x,y=pts[-1][0]+L/39*math.cos(a),pts[-1][1]+L/39*math.sin(a)
        pts.append((x,y,a))
    for i in range(len(pts)-1):
        cv2.line(mask,(int(pts[i][0]),int(pts[i][1])),(int(pts[i+1][0]),int(pts[i+1][1])),1.0,max(1,int(4*(1-i/40))+1),cv2.LINE_AA)
    for j,(lm,ja) in enumerate(leaf):
        u=0.08+0.9*j/len(leaf); i=int(u*39); x,y,a=pts[i]
        ll=L*0.36*math.sin(math.pi*min(1,u*1.02))*lm
        flut=0.10*math.sin(t*3.1+ph+j*0.6)
        for s in (-1,1):
            b=a+s*(0.85-0.25*u)+ja+flut*s+0.35   # folioles qui retombent
            # foliole effilée : polygone base large -> pointe
            bx,by=math.cos(b),math.sin(b); nx,ny=-by,bx; wd=max(2,L*0.022*(1-u*0.5))
            tip=(x+ll*bx+ll*0.15*math.cos(b+0.5),y+ll*by+ll*0.15*math.sin(b+0.5))
            mid=(x+ll*0.5*bx,y+ll*0.5*by)
            poly=np.array([(x+nx*wd*0.4,y+ny*wd*0.4),(mid[0]+nx*wd,mid[1]+ny*wd),tip,(mid[0]-nx*wd,mid[1]-ny*wd),(x-nx*wd*0.4,y-ny*wd*0.4)],np.int32)
            cv2.fillPoly(mask,[poly],1.0,cv2.LINE_AA)
NP=140; PX=rng.uniform(0,w,NP); PY=rng.uniform(0,h,NP); PS=rng.uniform(0.6,2.4,NP); PV=rng.uniform(6,22,NP); PPH=rng.uniform(0,6.28,NP)
def frame(fi):
    t=fi/FPS; k=min(int(t/SEG),3); f=np.clip((t-k*SEG-(SEG-0.45))/0.45,0,1); f=f*f*(3-2*f)
    k2=min(k+1,3)
    g0,top0,mid0=GR[k]; g1,top1,mid1=GR[k2]
    img=g0*(1-f)+g1*f; top=top0*(1-f)+top1*f; mid=mid0*(1-f)+mid1*f
    # soleil qui respire + scintille
    sx,sy=w*(0.62+0.02*math.sin(t*0.4)),h*(0.30+0.01*math.sin(t*0.5))
    rs=np.sqrt((xx-sx)**2+(yy-sy)**2); br=1+0.06*math.sin(t*2.3)+0.03*math.sin(t*7.1)
    img=img+np.exp(-(rs/(85*br))**2)[...,None]*np.array([255,240,215])*0.9+np.exp(-(rs/260)**2)[...,None]*top*0.35*br
    # rayons de lumière lents
    ang=np.arctan2(yy-sy,xx-sx); rays=(0.5+0.5*np.sin(ang*9+t*0.35))**6*np.exp(-rs/700)
    img+=rays[...,None]*top*0.25
    # ombres de palmes, 2 couches (proche plus nette)
    for layer,(blur,op) in enumerate([(3.5,0.62),(7,0.45)]):
        m=np.zeros((h,w),np.float32)
        for p,lf in zip(PALMS,LEAF):
            if p[5]==layer: palm(m,p[0],p[1],p[2],p[3],t,p[4],lf)
        m=cv2.GaussianBlur(m,(0,0),blur); img=img*(1-op*m[...,None])
    # particules (pollen / bulles) qui montent et brillent
    py=(PY-PV*t*3)%h; px=PX+8*np.sin(t*0.8+PPH)
    pm=np.zeros((h,w),np.float32)
    for x,y,s,ph in zip(px,py,PS,PPH):
        cv2.circle(pm,(int(x),int(y)),max(1,int(s)),0.5+0.5*math.sin(t*3+ph),-1,cv2.LINE_AA)
    pm=cv2.GaussianBlur(pm,(0,0),1.0); img+=pm[...,None]*(top*0.5+120)
    img=np.clip(img,0,255).astype(np.uint8)
    return cv2.resize(img,(W,H),interpolation=cv2.INTER_CUBIC)
if __name__=='__main__':
    if len(sys.argv)>2:
        for ts in sys.argv[2:]: cv2.imwrite(f'exo_t{ts}.jpg',frame(int(float(ts)*FPS))[:,:,::-1])
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
    for fi in range(int(DUR*FPS)): p.stdin.write(np.ascontiguousarray(frame(fi)).tobytes())
    p.stdin.close(); p.wait(); print('ok')
