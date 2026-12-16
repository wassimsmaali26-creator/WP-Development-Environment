# Opening V1: can spin + shrink -> violet glowing rectangle -> SMS-style text (type / delete / retype)
import numpy as np, math, os, sys, subprocess, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cv2
W,H,FPS=1080,1920,30
SPIN=sorted(glob.glob(os.environ.get('SPINDIR','../can/hero')+'/f_*.png'))
F='/usr/share/fonts/opentype/inter/'
FT=ImageFont.truetype(F+'Inter-Bold.otf',66)
def ease_in(t): return t*t*t
def ease_out(t): return 1-(1-t)**3
def back_out(t,s=1.4): t-=1; return t*t*((s+1)*t+s)+1
def clamp(x,a=0,b=1): return max(a,min(b,x))
def seg(t,a,b): return clamp((t-a)/(b-a))
# background: navy radial
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.48)/H)**2)
bg=np.stack([8+26*np.exp(-r*r*9),10+14*np.exp(-r*r*9),28+50*np.exp(-r*r*9)],-1).astype(np.float32)
_cache={}
def can_frame(i):
    i=min(i,len(SPIN)-1)
    if i in _cache: return _cache[i]
    im=cv2.imread(SPIN[i],cv2.IMREAD_UNCHANGED)
    if im.shape[1]!=W: im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
    hh=3 if i<=45 else 8
    rgb=cv2.fastNlMeansDenoisingColored(np.ascontiguousarray(im[:,:,:3]),None,hh,hh,5,15)
    out=np.dstack([rgb[:,:,::-1],im[:,:,3]]); _cache.clear(); _cache[i]=out; return out
# --- text timeline (seconds)
L1='Tu sais ce que tu bois ?'; L2='au moins ?'; L3="Moi, je vais t'expliquer."
T_L1,T_L2=3.65,4.85; T_CUR=5.9; T_DEL=6.45
full=L1+'\n'+L2; n=len(full)
# deletion: accelerating backspace
dels=[];t=T_DEL;dt=0.09
for k in range(n): dels.append(t); t+=dt; dt=max(0.022,dt*0.9)
T_EMPTY=t; T_TYPE=T_EMPTY+0.45
rng=np.random.default_rng(2); types=[];t=T_TYPE
for ch in L3: types.append(t); t+=0.05+0.03*rng.random()+(0.12 if ch in ',' else 0)
T_END=t+1.4
DUR=T_END
def text_at(t):
    if t<T_L1: return '',0
    if t<T_DEL:
        s=L1 if t<T_L2 else full
        return s,0
    k=sum(1 for d in dels if t>=d)
    if k<n: return full[:n-k],1
    m=sum(1 for d in types if t>=d)
    return L3[:m],2
def rrect_mask(w,h,rad,pad):
    m=Image.new('L',(w+2*pad,h+2*pad),0); ImageDraw.Draw(m).rounded_rectangle((pad,pad,pad+w,pad+h),rad,fill=255); return m
def frame(fi):
    t=fi/FPS
    M=240; img=np.pad(bg,((M,M),(M,M),(0,0)),mode='edge').copy()
    # ---- can phase: hero frames at full size, light streaks while spinning, then ultra-fast shrink with zoom blur
    SPIN_END=78/30; SHR=0.26
    if t<SPIN_END+SHR+0.05:
        ci=min(int(round(t*FPS)),78); c=can_frame(ci).astype(np.float32)
        # streaks behind the can (grow with spin speed, die during the shrink)
        sp=seg(t,1.45,SPIN_END)**1.5*(1-seg(t,SPIN_END,SPIN_END+0.15))
        if sp>0.01:
            st=np.zeros((H,W),np.float32); rs=np.random.default_rng(fi)
            for k in range(26):
                y=int(H*0.5+rs.normal(0,H*0.16)); x0=int(rs.uniform(-200,W)); L=int(rs.uniform(200,900)); th=int(rs.uniform(2,7))
                cv2.line(st,(x0,y),(x0+L,y-int(L*0.23)),float(rs.uniform(0.4,1.0)),th)
            st=cv2.blur(st,(41,3))
            col=np.array([170,95,255],np.float32)
            img[M:M+H,M:M+W]+=st[...,None]*col*sp*0.9
        if t<SPIN_END:
            s_=1.0; cx,cy=W/2,H/2
        else:
            p=seg(t,SPIN_END,SPIN_END+SHR); s_=0.06**(p**1.25); cx,cy=W/2+(1-p)*0,H/2
        fade=1-seg(t,SPIN_END+SHR-0.05,SPIN_END+SHR+0.03)
        copies=[(s_,1.0)] if t<SPIN_END else [(s_*(1+0.07*k*seg(t,SPIN_END,SPIN_END+SHR*0.6)),0.55**k) for k in range(6)]
        wsum=sum(w_ for _,w_ in copies)
        for sc_,w_ in copies:
            ch,cw=c.shape[:2]; nw,nh=max(2,int(cw*sc_)),max(2,int(ch*sc_))
            cs=cv2.resize(c,(nw,nh),interpolation=cv2.INTER_AREA if sc_<1 else cv2.INTER_LINEAR)
            x0=M+int(cx-nw/2); y0=M+int(cy-nh/2)
            xa,ya=max(0,x0),max(0,y0); xb,yb=min(W+2*M,x0+nw),min(H+2*M,y0+nh)
            sub=cs[ya-y0:yb-y0,xa-x0:xb-x0]; a=sub[:,:,3:4]/255*fade*(w_/wsum if len(copies)>1 else 1)
            img[ya:yb,xa:xb]=img[ya:yb,xa:xb]*(1-a)+sub[:,:,:3]*a
    # ---- rectangle phase: starts as the small can's silhouette, grows into a wide glowing card
    T0=SPIN_END+SHR-0.06
    if t>=T0:
        p=seg(t,T0+0.06,T0+0.5); q=back_out(p,1.25) if p<1 else 1
        s,_=text_at(t); lines=max(1,s.count('\n')+1) if t>=T_L2 else 1
        target_h=200 if t<T_L2-0.05 else 200+ease_out(seg(t,T_L2-0.05,T_L2+0.25))*86
        if t>=T_DEL:
            k=sum(1 for d in dels if t>=d)
            if n-k<=len(L1): target_h=200+86*(1-ease_out(seg(t,dels[len(L2)],dels[len(L2)]+0.2)))
        w=int(40+(920-40)*q); h=int(120+(target_h-120)*q); rad=int(20+(46-20)*q)
        appear=seg(t,T0,T0+0.08)
        pad=90; m=rrect_mask(w,h,rad,pad)
        glow=np.asarray(m.filter(ImageFilter.GaussianBlur(38)),np.float32)/255
        glow2=np.asarray(m.filter(ImageFilter.GaussianBlur(10)),np.float32)/255
        body=np.asarray(m,np.float32)/255
        pulse=0.85+0.15*math.sin(t*5)
        X0=M+W//2-(w//2+pad); Y0=M+int(H*0.5)-(h//2+pad)
        reg=img[Y0:Y0+h+2*pad,X0:X0+w+2*pad]
        gc=np.array([150,70,255],np.float32)
        reg+= (glow[...,None]*0.9*pulse+glow2[...,None]*0.35)*gc*appear*0.9
        gy=np.linspace(0,1,h+2*pad)[:,None,None]
        fill=np.array([62,30,118],np.float32)*(1-gy)+np.array([96,44,178],np.float32)*gy
        reg[:]=reg*(1-body[...,None]*appear)+fill*body[...,None]*appear
        # thin bright border
        edge=np.clip(body-np.asarray(rrect_mask(w-6,h-6,max(rad-3,4),pad+3),np.float32)/255,0,1)
        reg+=edge[...,None]*np.array([200,150,255],np.float32)*0.55*appear
        np.clip(reg,0,255,out=reg)
        # ---- text with glow + cursor
        if t>=T_L1:
            tl=Image.new('L',(w+2*pad,h+2*pad),0); d=ImageDraw.Draw(tl)
            lines=s.split('\n') if s else ['']
            lx=pad+56; ly=pad+h/2-(len(lines)*86-24)/2
            pop=ease_out(seg(t,T_L1,T_L1+0.25)); a_txt=pop
            for i,l in enumerate(lines):
                al=1.0
                if i==1 and t<T_L2+0.25: al=ease_out(seg(t,T_L2,T_L2+0.25))
                d.text((lx,ly+i*86),l,font=FT,fill=int(255*al))
            # cursor
            if t>=T_CUR:
                blink=(int((t-T_CUR)/0.33)%2==0) or (T_DEL<=t<T_EMPTY) or (t>=T_TYPE and t<types[-1]+0.1)
                if blink:
                    last=lines[-1]; cx=lx+d.textlength(last,font=FT)+6; cy=ly+(len(lines)-1)*86
                    d.rectangle((cx,cy+4,cx+5,cy+70),fill=255)
            tm=np.asarray(tl,np.float32)/255*a_txt
            tg=np.asarray(tl.filter(ImageFilter.GaussianBlur(14)),np.float32)/255*a_txt
            tg2=np.asarray(tl.filter(ImageFilter.GaussianBlur(4)),np.float32)/255*a_txt
            reg+=tg[...,None]*np.array([230,110,255],np.float32)*1.6+tg2[...,None]*np.array([255,190,255],np.float32)*0.6
            reg[:]=reg*(1-tm[...,None])+255*tm[...,None]
            np.clip(reg,0,255,out=reg)
    return np.ascontiguousarray(np.clip(img[M:M+H,M:M+W],0,255).astype(np.uint8))
if __name__=='__main__':
    out=sys.argv[1]; only=sys.argv[2:] 
    if only:
        for ts in only: Image.fromarray(frame(int(float(ts)*FPS))).save(f'chk_{ts}.png')
        sys.exit()
    NFR=int(DUR*FPS)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for fi in range(NFR): p.stdin.write(frame(fi).tobytes())
    p.stdin.close(); p.wait(); print('done',NFR/FPS,'s')
