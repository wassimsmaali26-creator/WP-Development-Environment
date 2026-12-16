# Proto: label peels off can -> flat label squashes into the glowing text card -> text types
import numpy as np, math, os, sys, subprocess, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cv2
W,H,FPS=1080,1920,30
SRC=sorted(glob.glob(os.environ.get('PEELDIR','../can/dive_d')+'/f_*.png'))
FT=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',66)
def ease_out(t): return 1-(1-t)**3
def back_out(t,s=1.4): t-=1; return t*t*((s+1)*t+s)+1
def clamp(x,a=0,b=1): return max(a,min(b,x))
def seg(t,a,b): return clamp((t-a)/(b-a))
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.48)/H)**2)
bg=np.stack([8+26*np.exp(-r*r*9),10+14*np.exp(-r*r*9),28+50*np.exp(-r*r*9)],-1).astype(np.float32)
def load(i):
    im=cv2.imread(SRC[min(i,len(SRC)-1)],cv2.IMREAD_UNCHANGED)
    if im.shape[1]!=W: im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
    rgb=cv2.fastNlMeansDenoisingColored(np.ascontiguousarray(im[:,:,:3]),None,6,6,5,15)
    return np.dstack([rgb[:,:,::-1],im[:,:,3]]).astype(np.float32)
NP=len(SRC); T_P=NP/FPS
last=load(NP-1); ys,xs=np.where(last[:,:,3]>128); BX0,BX1,BY0,BY1=xs.min(),xs.max(),ys.min(),ys.max()
LAB=last[BY0:BY1+1,BX0:BX1+1]; LW,LH=LAB.shape[1],LAB.shape[0]; LCY=(BY0+BY1)/2
T0=T_P+0.05; TM=0.6
LASTF=load(NP-1)          # hold flat, then morph
L1='Tu sais ce que tu bois ?'; T_L1=T0+TM+0.25
DUR=T_L1+len(L1)*0.055+1.5
def rr(w,h,rad,pad):
    m=Image.new('L',(w+2*pad,h+2*pad),0); ImageDraw.Draw(m).rounded_rectangle((pad,pad,pad+w,pad+h),rad,fill=255); return m
_c={}
def frame(fi):
    t=fi/FPS; img=bg.copy()
    if t<T0:
        i=min(fi,NP-1)
        if i not in _c: _c.clear(); _c[i]=load(i)
        c=_c[i]; a=c[:,:,3:4]/255; img=img*(1-a)+c[:,:,:3]*a
        return np.clip(img,0,255).astype(np.uint8)
    p=seg(t,T0,T0+TM); q=ease_out(p)**1.0; q2=back_out(p,1.15)
    w=int(W+(920-W)*q2); h=int(H+(200-H)*q2); rad=int(0+(46-0)*min(1,q))
    w=max(w,40); h=max(h,40); cy=H*0.5
    pad=90; m=rr(w,h,rad,pad); body=np.asarray(m,np.float32)/255
    glow=np.asarray(m.filter(ImageFilter.GaussianBlur(38)),np.float32)/255
    glow2=np.asarray(m.filter(ImageFilter.GaussianBlur(10)),np.float32)/255
    X0=W//2-(w//2+pad); Y0=int(cy)-(h//2+pad)
    M=400; big=np.pad(img,((M,M),(M,M),(0,0)),mode='edge')
    reg=big[M+Y0:M+Y0+h+2*pad,M+X0:M+X0+w+2*pad]
    ap=seg(t,T0+0.12,T0+0.4); pulse=0.85+0.15*math.sin(t*5)
    reg+=(glow[...,None]*0.9*pulse+glow2[...,None]*0.35)*np.array([150,70,255],np.float32)*ap*0.9
    gy=np.linspace(0,1,h+2*pad)[:,None,None]
    fill=np.array([62,30,118],np.float32)*(1-gy)+np.array([96,44,178],np.float32)*gy
    # inside the card: the macro (violet + drops) seen from further away, fading to the flat fill
    sc_=max(1-0.55*q,w/W*1.03,h/H*1.03); lw,lh=int(W*sc_),int(H*sc_)
    mac=cv2.resize(LASTF,(lw,lh),interpolation=cv2.INTER_AREA)
    ox,oy=(lw-w)//2,(lh-h)//2
    sub=np.zeros((h,w,3),np.float32)
    xa,ya=max(0,-ox),max(0,-oy); src=mac[max(0,oy):max(0,oy)+h-2*ya,max(0,ox):max(0,ox)+w-2*xa,:3]
    sub[ya:ya+src.shape[0],xa:xa+src.shape[1]]=src
    fa=ease_out(seg(t,T0+0.15,T0+TM+0.15))
    inner=sub*(1-fa)+fill[pad:pad+h]*fa
    full=np.broadcast_to(fill,(h+2*pad,w+2*pad,3)).copy(); full[pad:pad+h,pad:pad+w]=inner
    reg[:]=reg*(1-body[...,None])+full*body[...,None]
    edge=np.clip(body-np.asarray(rr(max(w-6,4),max(h-6,4),max(rad-3,4),pad+3),np.float32)/255,0,1)
    reg+=edge[...,None]*np.array([200,150,255],np.float32)*0.55*ap
    if t>=T_L1:
        k=min(len(L1),int((t-T_L1)/0.055)+1); s=L1[:k]
        tl=Image.new('L',(w+2*pad,h+2*pad),0); d=ImageDraw.Draw(tl)
        lx=pad+56; ly=pad+h/2-31; d.text((lx,ly),s,font=FT,fill=255)
        if int(t/0.33)%2==0 or k<len(L1):
            cx=lx+d.textlength(s,font=FT)+6; d.rectangle((cx,ly+4,cx+5,ly+70),fill=255)
        tm=np.asarray(tl,np.float32)/255
        tg=np.asarray(tl.filter(ImageFilter.GaussianBlur(14)),np.float32)/255
        reg+=tg[...,None]*np.array([230,110,255],np.float32)*1.6
        reg[:]=reg*(1-tm[...,None])+255*tm[...,None]
    np.clip(reg,0,255,out=reg)
    return np.ascontiguousarray(big[M:M+H,M:M+W].astype(np.uint8))
if __name__=='__main__':
    out=sys.argv[1]
    if len(sys.argv)>2:
        for ts in sys.argv[2:]: Image.fromarray(frame(int(float(ts)*FPS))).save(f'chk_{ts}.png')
        sys.exit()
    N=int(DUR*FPS)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for fi in range(N): p.stdin.write(frame(fi).tobytes())
    p.stdin.close(); p.wait(); print('done',N/FPS)
