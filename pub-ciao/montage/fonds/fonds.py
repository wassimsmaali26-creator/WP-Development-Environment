import numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920; rng=np.random.default_rng(3)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def card(img,label):
    w,h,pad=920,200,70; m=Image.new('L',(w+2*pad,h+2*pad),0); ImageDraw.Draw(m).rounded_rectangle((pad,pad,pad+w,pad+h),46,fill=255)
    body=np.asarray(m,np.float32)/255; glow=np.asarray(m.filter(ImageFilter.GaussianBlur(38)),np.float32)/255
    X0=W//2-w//2-pad; Y0=H//2-h//2-pad; reg=img[Y0:Y0+h+2*pad,X0:X0+w+2*pad]
    reg+=glow[...,None]*np.array([150,70,255],np.float32)*0.8
    gy=np.linspace(0,1,h+2*pad)[:,None,None]; fill=np.array([62,30,118],np.float32)*(1-gy)+np.array([96,44,178],np.float32)*gy
    reg[:]=reg*(1-body[...,None])+fill*body[...,None]
    t=Image.new('L',(w+2*pad,h+2*pad),0); d=ImageDraw.Draw(t); d.text((pad+56,pad+69),'Tu sais ce que tu bois ?',font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',66),fill=255)
    tm=np.asarray(t,np.float32)/255; tg=np.asarray(t.filter(ImageFilter.GaussianBlur(14)),np.float32)/255
    reg+=tg[...,None]*np.array([230,110,255],np.float32)*1.6; reg[:]=reg*(1-tm[...,None])+255*tm[...,None]
    out=Image.fromarray(np.clip(img,0,255).astype(np.uint8)); ImageDraw.Draw(out).text((40,40),label,font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',64),fill=(255,255,255))
    return out
# A: vagues violettes (tissu)
v=np.zeros((H,W),np.float32)
for k in range(9):
    ph=k*0.7; y0=H*(k/8.0)
    yc=y0+120*np.sin(xx/W*3.2+ph)+60*np.sin(xx/W*7+ph*2)
    v+=np.exp(-((yy-yc)/38)**2)*0.6+np.exp(-((yy-yc-25)/90)**2)*0.25
v=cv2.GaussianBlur(v,(0,0),6); base=np.array([10,6,26],np.float32)
A=base+v[...,None]*np.array([95,45,170],np.float32)
# B: bulles qui montent sur violet profond
r=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.5)/H)**2); B=np.stack([30+40*np.exp(-r*r*6),12+18*np.exp(-r*r*6),70+90*np.exp(-r*r*6)],-1)
bub=np.zeros((H,W),np.float32)
for i in range(260):
    x,y=rng.uniform(0,W),rng.uniform(0,H); rr=rng.choice([3,5,8,14,22],p=[.35,.3,.2,.1,.05])
    cv2.circle(bub,(int(x),int(y)),int(rr),float(rng.uniform(.3,1)),max(1,int(rr*0.18)),cv2.LINE_AA)
    cv2.circle(bub,(int(x-rr*0.35),int(y-rr*0.35)),max(1,int(rr*0.2)),1.0,-1,cv2.LINE_AA)
B+=cv2.GaussianBlur(bub,(0,0),1.2)[...,None]*np.array([200,170,255],np.float32)*0.6
# C: gros plan gouttes floutées (macro de la plongée)
mac=cv2.imread('../../can/dive_d/f_0046.png',cv2.IMREAD_UNCHANGED)
mac=cv2.resize(mac,(W,H))[:,:,:3][:,:,::-1].astype(np.float32); C=cv2.GaussianBlur(mac,(0,0),14)*0.55
# D: dégradé violet -> magenta + grain
g=(xx/W*0.4+yy/H*0.6)[...,None]; D=np.array([40,14,90],np.float32)*(1-g)+np.array([150,40,150],np.float32)*g
D=D*(0.6+0.4*np.exp(-r*r*4))[...,None]+rng.normal(0,7,(H,W,1)).astype(np.float32)
ims=[card(A.copy(),'A'),card(B.copy(),'B'),card(C.copy(),'C'),card(D.copy(),'D')]
S=Image.new('RGB',(4*W//3,H//3)); 
for i,im in enumerate(ims): S.paste(im.resize((W//3,H//3)),(i*W//3,0))
S.save('fonds.jpg',quality=90)
