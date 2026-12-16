import numpy as np, cv2, math
W,H=1080,1920; S=0.5; w,h=int(W*S),int(H*S)
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
# (fond sombre, halo) par goût : litchi, abricot, pêche, pomme
COL=[((12,5,26),(120,60,200)),((24,4,10),(196,36,66)),((26,9,2),(226,104,30)),((24,3,15),(206,38,126))]
FLOOR=0.80
rng=np.random.default_rng(11)
DUST=[(rng.uniform(0,1),rng.uniform(0,1),rng.uniform(0.6,2.2),rng.uniform(0,6.28),rng.uniform(0.2,1)) for _ in range(70)]
def frame(t,a,b,wt):
    dk=np.array(COL[a][0],np.float32)*(1-wt)+np.array(COL[b][0],np.float32)*wt
    hl=np.array(COL[a][1],np.float32)*(1-wt)+np.array(COL[b][1],np.float32)*wt
    br=1+0.08*math.sin(t*1.3)+0.04*math.sin(t*3.1)          # halo qui respire
    cx=0.5+0.03*math.sin(t*0.5); cy=0.46+0.02*math.sin(t*0.37)
    r=np.sqrt(((xx/w-cx))**2+((yy/h-cy)*0.62)**2)
    g=np.exp(-r*r*9)*br
    img=dk+(hl-dk)*g[...,None]
    # faisceau diagonal qui glisse lentement
    u=(xx/w*0.75+yy/h*0.45)-(0.15+0.5*((t*0.09)%1.6))
    beam=np.exp(-(u/0.07)**2)*0.22*(1-yy/h*0.6)
    img+=beam[...,None]*(hl*0.6+70)
    # sol : plus sombre, ligne d'horizon brillante, flaque de lumière sous la canette
    fy=yy/h; floor=(fy>FLOOR)
    img=np.where(floor[...,None],img*0.5,img)
    img+=(np.exp(-((fy-FLOOR)/0.004)**2)*0.35)[...,None]*hl
    pool=np.exp(-(((xx/w-cx)/0.32)**2+((fy-0.9)/0.07)**2))*floor*0.45
    img+=pool[...,None]*hl
    # poussières dans la lumière
    d=np.zeros((h,w),np.float32)
    for x,y,s,ph,lv in DUST:
        px=(x+0.012*math.sin(t*0.7+ph))*w; py=((y-t*0.012*s)%1)*h*FLOOR
        cv2.circle(d,(int(px*16),int(py*16)),int(max(1,s)*16),lv*(0.6+0.4*math.sin(t*2+ph)),-1,cv2.LINE_AA,4)
    d=cv2.GaussianBlur(d,(0,0),1.5)
    img+=d[...,None]*(hl*0.5+120)*np.exp(-r*r*3)[...,None]
    img=cv2.resize(img,(W,H),interpolation=cv2.INTER_LINEAR)
    img+=np.random.default_rng(int(t*30)).normal(0,3,(H,W,1)).astype(np.float32)
    return img
