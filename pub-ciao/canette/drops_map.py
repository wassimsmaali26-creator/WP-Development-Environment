# Condensation as a height map in label UV space (same layout as label.png): big drops, drip trails, micro mist.
import numpy as np, math
from PIL import Image, ImageFilter
W,H=6000,4572          # 2x label res: 36 px/mm
PXMM=36.0
rng=np.random.default_rng(11)
h=np.zeros((H,W),np.float32)
def stamp(cx,cy,rx,ry,amp=1.0):
    x0,x1=int(cx-rx-2),int(cx+rx+3); y0,y1=int(cy-ry-2),int(cy+ry+3)
    ys,xs=np.mgrid[y0:y1,x0:x1]; d=((xs-cx)/rx)**2+((ys-cy)/ry)**2
    cap=np.sqrt(np.clip(1-d,0,1))*amp
    xs%=W; yy=np.clip(ys,0,H-1)
    h[yy,xs]=np.maximum(h[yy,xs],cap)
occ=[]
def place(n,rmin,rmax,shape=1.0,elong=1.15,amp=1.0,tries=4):
    c=0
    for i in range(n):
        r=rmin*math.exp(rng.random()**shape*math.log(rmax/rmin))
        cx,cy=rng.uniform(0,W),rng.uniform(int(4*PXMM),H-int(3*PXMM))
        stamp(cx,cy,r,r*elong,amp*min(1,0.4+r/(rmax))); c+=1
    return c
# micro mist first, then medium, then big drops on top
place(60000,0.05*PXMM,0.16*PXMM,amp=0.6,elong=1.0)
place(9000,0.18*PXMM,0.45*PXMM,amp=0.8,elong=1.05)
place(1300,0.5*PXMM,1.7*PXMM,shape=1.8,elong=1.18)
# drip trails: a thin channel ending in a heavy bead, wiping the mist on its path
for k in range(18):
    cx=rng.uniform(0,W); y0=rng.uniform(H*0.05,H*0.55); L=rng.uniform(10,45)*PXMM; w=rng.uniform(0.35,0.6)*PXMM
    ys=np.arange(int(y0),int(min(H-10,y0+L)))
    xs=cx+np.cumsum(rng.normal(0,0.25,len(ys)))
    for y,x in zip(ys[::2],xs[::2]):
        x0,x1=int(x-w*2.2),int(x+w*2.2)+1; h[y:y+2,np.arange(x0,x1)%W]=0     # wipe
    for y,x in zip(ys[::2],xs[::2]): stamp(x,y,w,w*1.6,0.55)
    stamp(xs[-1],ys[-1]+w*2,w*2.3,w*2.9,1.0)
h=np.asarray(Image.fromarray((h*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7)))
Image.fromarray(h).save('drops_h.png')
Image.fromarray(((h>8)*255).astype(np.uint8)).save('drops_mask.png')
print('ok',h.mean())
