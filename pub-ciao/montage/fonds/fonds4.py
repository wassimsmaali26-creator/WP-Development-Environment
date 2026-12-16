import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); r=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.48)/H)**2)
# couleurs mesurées sur la photo du pack (pastille, canette)
F=[('Abricot Framboise',(152,13,54),(190,14,53)),('Double Litchi',(74,21,113),(53,11,93)),
   ('Pêche Blanche',(214,75,33),(177,53,3)),('Pomme Rhubarbe',(223,27,120),(139,4,63))]
FT=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',60)
out=[]
for i,(n,c1,c2) in enumerate(F):
    rng=np.random.default_rng(i)
    c1=np.array(c1,np.float32); c2=np.array(c2,np.float32)
    dark=c2*0.18
    glow=np.exp(-r*r*5)[...,None]
    img=dark+(c1*0.85-dark)*glow
    bub=np.zeros((H,W),np.float32)
    for k in range(230):
        x,y=rng.uniform(0,W),rng.uniform(0,H); rr=rng.choice([3,5,8,14,22],p=[.35,.3,.2,.1,.05])
        cv2.circle(bub,(int(x),int(y)),int(rr),float(rng.uniform(.3,1)),max(1,int(rr*0.18)),cv2.LINE_AA)
        cv2.circle(bub,(int(x-rr*0.35),int(y-rr*0.35)),max(1,int(rr*0.2)),1.0,-1,cv2.LINE_AA)
    img+=cv2.GaussianBlur(bub,(0,0),1.2)[...,None]*np.clip(c1*1.4+60,0,255)*0.45
    img+=rng.normal(0,4,(H,W,1)).astype(np.float32)
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8)); im.save(f'fond_{i}.png')
    s=im.resize((W//3,H//3)); ImageDraw.Draw(s).text((16,16),n,font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',26),fill=(255,255,255)); out.append(s)
S=Image.new('RGB',(4*(W//3),H//3))
for i,s in enumerate(out): S.paste(s,(i*(W//3),0))
S.save('fonds_4gouts.jpg',quality=90)
