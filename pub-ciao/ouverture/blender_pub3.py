# Brouillon 3 : accroche « 90 % vont scroller » + faux scroll, textes en « vous », cartes verre liquide
import os,sys,math,subprocess,numpy as np,cv2
import blender_pub2 as P
from PIL import Image,ImageDraw
V=P.V; B=P.B; F=P.F; cl=P.cl; sm5=P.sm5
W,H,FPS=1080,1920,30
OFF=1.2                                   # tout le brouillon 2 est décalé de 1,2 s
OF=int(OFF*FPS)
P.TE=24.7-OFF                         # plan plein écran plus long (2 cartes)
TE=P.TE+OFF; END=TE+2.6; N=int(END*FPS)
def spin_i(fi2):
    fi=fi2+OF
    if fi<int((P.TF+OFF)*FPS)-60: return min(66,fi*0.25)
    return max(0,fi2-520)
P.spin_i=spin_i
TXT=[(0.2,1.4,["Si je vous montre juste","cette canette…"]),
     (1.5,2.4,["…90 % d'entre vous","vont scroller."]),
     (2.45,3.05,["Attendez."]),
     (3.2,4.6,["Et si je vous montrais","ce qu'il y a derrière ?"]),
     (4.75,6.0,["Cette canette n'existe pas.","C'est de la 3D."]),
     (8.2,9.8,["Votre idée","prend forme."]),
     (10.6,12.2,["Avec vos couleurs."]),
     (13.2,14.8,["Votre produit,","mis en lumière."]),
     (15.8,17.4,["Plus vrai que nature."]),
     (17.8,19.4,["Vous n'avez pas d'idée ?","On vous aide à la trouver."]),
     (20.9,22.2,["Vous parlez.","On vous écoute."]),
     (22.2,23.2,["On s'adapte à vous."]),
     (23.3,24.6,["Alors…","toujours envie de scroller ?"])]
FT=F('Inter-Black.otf',72); LH=90
def rmask(w,h,r):
    m=np.zeros((h,w),np.float32); cv2.rectangle(m,(r,0),(w-r,h),1,-1); cv2.rectangle(m,(0,r),(w,h-r),1,-1)
    for cx,cy in [(r,r),(w-r,r),(r,h-r),(w-r,h-r)]: cv2.circle(m,(cx,cy),r,1,-1,cv2.LINE_AA)
    return m
def glass_text(img,t):
    for t0,t1,lines in TXT:
        if not (t0<=t<=t1+0.01): continue
        a_in=V.out_expo((t-t0)/0.5); a_out=1-sm5((t-(t1-0.28))/0.28); A=a_in*a_out
        if A<=0: continue
        d0=ImageDraw.Draw(Image.new('L',(1,1)))
        wmax=max(d0.textlength(s,font=FT) for s in lines); FT_=FT; LH_=LH
        if wmax>W-190:
            fs=int(72*(W-190)/wmax); FT_=F('Inter-Black.otf',fs); LH_=int(LH*fs/72); wmax=max(d0.textlength(s,font=FT_) for s in lines)
        sc=0.92+0.08*a_in
        cw,ch=int((wmax+110)*sc),int((len(lines)*LH_+64)*sc)
        x0=int(W/2-cw/2); y0=int(185-(1-a_in)*36+(1-a_out)*-18)
        pad=50; ya,yb=max(0,y0-pad),min(H,y0+ch+pad); xa,xb=max(0,x0-pad),min(W,x0+cw+pad)
        reg=img[ya:yb,xa:xb]
        m=np.zeros(reg.shape[:2],np.float32); r=int(min(48,ch/2)); mm=rmask(cw,ch,r)
        m[y0-ya:y0-ya+ch,x0-xa:x0-xa+cw]=mm
        m=cv2.GaussianBlur(m,(0,0),1.2)
        # effet loupe : le fond est tiré vers les bords (réfraction), puis flouté
        dist=cv2.distanceTransform((m>0.5).astype(np.uint8),cv2.DIST_L2,5)
        e=np.exp(-dist/18.0)*(m>0.5)
        gy,gx=np.gradient(cv2.GaussianBlur(dist,(0,0),6))
        hh,ww=m.shape; yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32)
        ref=cv2.remap(reg,xx-gx*e*26,yy-gy*e*26,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        ref=cv2.GaussianBlur(ref,(0,0),14)
        glass=ref*0.55+np.array([26,14,52],np.float32)*0.45
        # reflet : bord clair en haut, liseré fin tout autour
        top=np.clip(1-(yy-(y0-ya))/(ch*0.55),0,1)**2*(m>0.5)
        glass+=top[...,None]*38
        rim=np.clip(m-cv2.erode(m,np.ones((3,3),np.uint8)),0,1)
        glass=glass*(1-rim[...,None]*0.5)+255*rim[...,None]*0.5
        sh=cv2.GaussianBlur(m,(0,0),26)*0.30
        out=reg*(1-sh[...,None]*A)
        out=out*(1-m[...,None]*A)+glass*m[...,None]*A
        img[ya:yb,xa:xb]=out
        L=Image.new('L',(W,H),0); d=ImageDraw.Draw(L); k=0
        for li,s in enumerate(lines):
            lw=d.textlength(s,font=FT_); x=(W-lw)/2; y=y0+30*sc+li*LH_*sc
            for wd in s.split(' '):
                q=V.out_expo((t-t0-0.08-k*0.06)/0.45)
                if q>0:
                    tl=Image.new('L',(W,H),0); ImageDraw.Draw(tl).text((x,y+(1-q)*24),wd,font=FT_,fill=int(255*q))
                    L=Image.fromarray(np.maximum(np.asarray(L),np.asarray(tl)))
                x+=d.textlength(wd+' ',font=FT_); k+=1
        tl=np.asarray(L,np.float32)/255*a_out
        img=img*(1-tl[...,None])+255*tl[...,None]
    return img
# ---------- faux scroll ----------
S0,S1,S2=1.55,2.32,2.62
_rng=np.random.default_rng(3)
def next_post(t):
    y=np.linspace(0,1,H)[:,None,None]
    img=np.broadcast_to(np.array([24,20,30],np.float32)*(1-y)+np.array([10,10,14],np.float32)*y,(H,W,3)).copy()
    cv2.circle(img,(W//2,int(H*0.42)),300,(90,80,70),-1); img=cv2.GaussianBlur(img,(0,0),40)
    for k in range(3): cv2.rectangle(img,(70,1450+k*70),(70+[700,520,380][k],1480+k*70),(70,70,78),-1)
    for k in range(4): cv2.circle(img,(W-90,900+k*170),40,(80,80,90),-1)
    return img
NP=None
def scroll(img,t):
    global NP
    if not (S0<=t<=S2): return img
    if t<S1: q=((t-S0)/(S1-S0))**2.2; off=-0.46*H*q; v=2.2*q/max(0.05,(t-S0)/(S1-S0))
    else:
        q=(t-S1)/(S2-S1); off=-0.46*H*(1-V.out_back(q,1.6)); v=abs(1-q)*2
    if NP is None: NP=next_post(t)
    o=int(off); out=np.empty_like(img)
    if o<0:
        out[:H+o]=img[-o:]; out[H+o:]=NP[:-o]
    else:
        out[o:]=img[:H-o]; out[:o]=img[:1]
    k=int(1+min(60,abs(v)*18))
    if k>2: out=cv2.blur(out,(1,k))
    return out
def frame(fi):
    t=fi/FPS; fi2=fi-OF
    if t>=TE:
        g=fi-int(TE*FPS); img=P.end_card(g)
        if g<8:
            q=sm5(g/8); prev=P.body(fi2)
            img=cv2.GaussianBlur(prev,(0,0),1+20*q)*(1-q)+cv2.GaussianBlur(img,(0,0),1+20*(1-q))*q
        return img
    img=P.body(max(fi2,0)) if fi2>=0 else P.B.full(spin_i(fi2))*1.0
    img=scroll(img,t)
    return glass_text(img,t)
if __name__=='__main__':
    os.makedirs('chk',exist_ok=True)
    if sys.argv[1]=='x':
        for ts in sys.argv[2:]: cv2.imwrite(f'chk/b3_{ts}.jpg',np.clip(frame(int(float(ts)*FPS)),0,255).astype(np.uint8)[:,:,::-1])
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
    for fi in range(N): p.stdin.write(np.ascontiguousarray(np.clip(frame(fi),0,255).astype(np.uint8)).tobytes())
    p.stdin.close(); p.wait(); print('ok',N/FPS)
