import sys; sys.path.insert(0,'fonds')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import exo_anim
W,H=1080,1920
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); r=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.48)/H)**2)
can=cv2.imread('../can/s4_final/f_0050.png',cv2.IMREAD_UNCHANGED); can=cv2.resize(can,(W,H),interpolation=cv2.INTER_AREA)
rgb=can[:,:,2::-1].astype(np.float32); a=can[:,:,3:4].astype(np.float32)/255
def comp(bg,refl=False):
    bg=bg.astype(np.float32).copy()
    sh=cv2.GaussianBlur(a[...,0],(0,0),40); bg*=1-0.45*np.roll(sh,(40,25),(0,1))[...,None]
    if refl:
        ys,_=np.nonzero(a[...,0]>0.5); y1=ys.max()
        fr=rgb[::-1]; fa=a[::-1]; sh2=2*y1-H
        fr=np.roll(fr,sh2,0); fa=np.roll(fa,sh2,0)
        fade=np.clip(1-(yy-y1)/260,0,1)[...,None]*(yy>y1)[...,None]
        fa=cv2.GaussianBlur(fa[...,0],(0,0),3)[...,None]*fade*0.35
        bg=bg*(1-fa)+fr*fa
    return np.clip(bg*(1-a)+rgb*a,0,255).astype(np.uint8)
# 1 exotique animé
b1=exo_anim.frame(50).astype(np.float32)
if b1.shape[:2]!=(H,W): b1=cv2.resize(b1,(W,H))
# 2 bulles
b2=np.asarray(Image.open('fonds/fond_1.png').convert('RGB'),np.float32)
# 3 vagues soyeuses violet
v=np.zeros((H,W),np.float32)
for k in range(9):
    ph=k*0.7; y0=H*(k/8.0); yc=y0+120*np.sin(xx/W*3.2+ph)+60*np.sin(xx/W*7+ph*2)
    v+=np.exp(-((yy-yc)/38)**2)*0.6+np.exp(-((yy-yc-25)/90)**2)*0.25
v=cv2.GaussianBlur(v,(0,0),6); b3=np.array([14,6,30],np.float32)+v[...,None]*np.array([120,50,200],np.float32)
# 4 studio premium : dégradé + halo + sol reflet
g=np.exp(-r*r*5)[...,None]; b4=np.array([12,5,26],np.float32)*(1-g)+np.array([120,60,200],np.float32)*g
floor=(yy>H*0.83)[...,None]; b4=np.where(floor,b4*0.55,b4)
L=[('1  Exotique animé',b1,False),('2  Bulles',b2,False),('3  Vagues soyeuses',b3,False),('4  Studio premium',b4,True)]
ft=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',30)
S=Image.new('RGB',(4*(W//3)+30,H//3+60),(16,16,16)); d=ImageDraw.Draw(S)
for i,(n,b,rf) in enumerate(L):
    im=Image.fromarray(comp(b,rf)).resize((W//3,H//3),Image.LANCZOS)
    S.paste(im,(i*(W//3+10),60)); d.text((i*(W//3+10)+8,14),n,font=ft,fill=(255,255,255))
S.save('planche_fonds.jpg',quality=92)
