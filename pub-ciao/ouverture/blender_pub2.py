# Pub Rebond Motion v2 : textes marketing + zooms sur l'écran Blender, étapes Modeling / Shading / Lumière / Rendu
import os,sys,math,subprocess,numpy as np,cv2
import blender_pub as B
from blender_pub import *            # helpers UI, laptop, caméra
from PIL import Image,ImageDraw,ImageFont,ImageFilter
V=B.V; S=B.S
_full0=B.full
STATE={'noise':0.0,'seed':0}
def full_fx(i):
    img=_full0(i)
    a=STATE['noise']
    if a>0.002:
        rng=np.random.default_rng(STATE['seed'])
        h,w=img.shape[:2]
        n=rng.standard_normal((h//2,w//2,1)).astype(np.float32)
        n=cv2.resize(n,(w,h),interpolation=cv2.INTER_NEAREST)[...,None]
        sp=(rng.random((h//2,w//2))>1-0.02*a).astype(np.float32); sp=cv2.resize(sp,(w,h),interpolation=cv2.INTER_NEAREST)[...,None]
        img=img*(1+0.9*a*n)+sp*255*a
        img=cv2.GaussianBlur(img,(0,0),0.6*a+0.01)
    return img
B.full=full_fx
def spin_i(fi):
    TF_=19.4
    if fi<int(TF_*30)-60: return min(66,fi*0.3)
    return max(0,fi-520) if fi>=int(TF_*30)-60 else 66

# ---------- temps ----------
TM,TS,TL,TR,TI,TD,TF,TE=6.2,8.8,11.4,14.0,16.4,18.2,19.4,22.4
END=25.0
def mode_at(t):
    if t<TM: return 'open'
    if t<TS: return 'model'
    if t<TL: return 'shade'
    if t<TR: return 'light'
    return 'render'
STARTS={'open':0,'model':TM,'shade':TS,'light':TL,'render':TR}
PREV={'model':'open','shade':'model','light':'shade','render':'light'}
TABOF={'open':'Layout','model':'Modeling','shade':'Shading','light':'Layout','render':'Rendering'}

# ---------- nœuds (Shading) ----------
NODE_Y0=652
LBL=cv2.cvtColor(cv2.imread('../can/label.png'),cv2.COLOR_BGR2RGB)
LBL=cv2.resize(LBL,(230,int(230*LBL.shape[0]/LBL.shape[1])),interpolation=cv2.INTER_AREA)
def bez(d,p0,p1,prog,col,w=4):
    if prog<=0: return
    n=40; pts=[]
    for k in range(int(n*cl(prog))+1):
        s=k/n; c1=(p0[0]+(p1[0]-p0[0])*0.5,p0[1]); c2=(p1[0]-(p1[0]-p0[0])*0.5,p1[1])
        x=(1-s)**3*p0[0]+3*(1-s)**2*s*c1[0]+3*(1-s)*s*s*c2[0]+s**3*p1[0]
        y=(1-s)**3*p0[1]+3*(1-s)**2*s*c1[1]+3*(1-s)*s*s*c2[1]+s**3*p1[1]
        pts.append((x,y))
    if len(pts)>1: d.line(pts,fill=col,width=w,joint='curve')
def node(d,x,y,w,title,hcol,rows,q,sel=False):
    if q<=0: return {}
    y+= (1-q)*40
    h=50+len(rows)*38+14
    rr(d,(x-3,y-3,x+w+3,y+h+3),10,(255,255,255) if sel else (20,20,20))
    rr(d,(x,y,x+w,y+h),9,(62,62,62)); rr(d,(x,y,x+w,y+40),9,hcol); d.rectangle((x,y+30,x+w,y+40),fill=hcol)
    d.text((x+14,y+8),title,font=UFm,fill=(235,235,235))
    socks={}
    for i,(lab,side,sc,val) in enumerate(rows):
        yy=y+56+i*38
        if val is not None:
            rr(d,(x+14,yy-4,x+w-14,yy+28),6,(84,84,84)); d.text((x+26,yy),lab,font=UFs,fill=C_TXT)
            tw=d.textlength(val,font=UFs); d.text((x+w-26-tw,yy),val,font=UFs,fill=(255,255,255))
        else:
            tw=d.textlength(lab,font=UFs); d.text((x+w-20-tw if side=='o' else x+24,yy),lab,font=UFs,fill=C_TXT)
        px=x+w if side=='o' else x; d.ellipse((px-8,yy+4,px+8,yy+20),fill=sc,outline=(20,20,20))
        socks[lab]=(px,yy+12)
    return socks
def node_editor(d,u,im):
    x0,y0,x1,y1=VX0,NODE_Y0,VX1,VY1
    rr(d,(x0,y0,x1,y1),8,(29,29,29))
    for gx in range(x0+20,x1,40):
        for gy in range(y0+60,y1,40): d.point((gx,gy),fill=(60,60,60))
    rr(d,(x0,y0,x1,y0+VH),8,C_HDR); x=x0+20
    for s in ['Object ▾','View','Select','Add','Node','Use Nodes ☑','Slot 1 ▾','Label ▾']: d.text((x,y0+11),s,font=UFn,fill=C_TXT); x+=d.textlength(s,font=UFn)+30
    q=[V.out_back(cl((u-0.25-k*0.18)/0.4),1.3) for k in range(4)]
    a=node(d,120,y0+90,300,'Image Texture',(121,66,32),[('Color','o',(199,199,41),None),('Alpha','o',(160,160,160),None)],q[0])
    if q[0]>0.3:
        lim=Image.fromarray(LBL[:min(LBL.shape[0],210)]); im.paste(lim,(int(155),int(y0+90+(1-q[0])*40+140)))
    b=node(d,560,y0+120,330,'Image Texture',(121,66,32),[('Color','o',(199,199,41),None),('Roughness map','o',(160,160,160),None)],q[1])
    c=node(d,1000,y0+70,380,'Principled BSDF',(39,103,66),[('BSDF','o',(99,199,99),None),('Base Color','i',(199,199,41),None),('Metallic','i',(160,160,160),'1.000'),('Roughness','i',(160,160,160),None),('Coat Weight','i',(160,160,160),'0.250'),('IOR','i',(160,160,160),'1.500')],q[2],sel=True)
    o=node(d,1490,y0+110,300,'Material Output',(130,30,30),[('Surface','i',(99,199,99),None),('Volume','i',(99,199,99),None)],q[3])
    if a and c: bez(d,a['Color'],c['Base Color'],(u-1.0)/0.5,(199,199,41))
    if b and c: bez(d,b['Color'],c['Roughness'],(u-1.25)/0.5,(160,160,160))
    if c and o: bez(d,c['BSDF'],o['Surface'],(u-1.5)/0.5,(99,199,99))

# ---------- contenus vue 3D ----------
vw,vh=B.vw,B.vh
_vy,_vx=B._vy,B._vx
def can_rgba(i,hfrac=1.12,yc=0.5):
    c=S.can(int(i)%len(S.SRC)); s=vh*hfrac/c.shape[0]
    c=cv2.resize(c,(int(c.shape[1]*s),int(c.shape[0]*s)),interpolation=cv2.INTER_AREA)
    return c
def paste(img,c,xc,yc,mul=None):
    h_,w_=c.shape[:2]; x0=int(xc-w_/2); y0=int(yc-h_/2)
    ya,yb=max(0,y0),min(img.shape[0],y0+h_); xa,xb=max(0,x0),min(img.shape[1],x0+w_)
    sub=c[ya-y0:yb-y0,xa-x0:xb-x0]; al=sub[:,:,3:4]/255; rgb=sub[:,:,:3] if mul is None else sub[:,:,:3]*mul
    img[ya:yb,xa:xb]=img[ya:yb,xa:xb]*(1-al)+rgb*al
    return img
def vp_material(t,i):
    r=np.sqrt(((_vx-vw/2)/vw)**2+((_vy-vh*0.4)/vh)**2)
    img=(np.array([150,150,155],np.float32)-np.array([70,70,72],np.float32)*np.clip(r*1.6,0,1)[...,None]).astype(np.float32)
    img=np.broadcast_to(img,(vh,vw,3)).copy()
    hh=NODE_Y0-(VY0+VH)
    c=can_rgba(i,hfrac=hh*1.25/vh)
    return paste(img,c,vw*0.5,hh*0.5)
LIGHTS=[('Area.Left',(0.24,0.40),TL+0.5,(255,240,220)),('Area.Right',(0.78,0.34),TL+1.0,(230,235,255)),('Rim.Violet',(0.62,0.14),TL+1.5,(190,120,255))]
def light_on(k,t): return sm5((t-LIGHTS[k][2])/0.45)
def vp_light(t,i):
    img=np.empty((vh,vw,3),np.float32); y=(_vy[:,:1]/vh)[...,None]
    img[:]=np.array([22,22,25],np.float32)*(1-y)+np.array([12,12,14],np.float32)*y
    on=[light_on(k,t) for k in range(3)]
    for k,(n,(lx,ly),t0,col) in enumerate(LIGHTS):        # lueur de chaque lampe dans la scène
        g=np.exp(-(((_vx-lx*vw)/(vw*0.25))**2+((_vy-ly*vh)/(vh*0.35))**2))[...,None]
        img+=g*np.array(col,np.float32)*0.12*on[k]
    c=can_rgba(i)
    mul=0.10+0.55*on[0]+0.40*on[1]
    img=paste(img,c,vw/2,vh/2,mul=np.array([1,1,1],np.float32)*mul+np.array([0.10,-0.02,0.25],np.float32)*on[2])
    return img
def vp_for(m,t,fi):
    i=spin_i(fi)
    if m=='open' or m=='render': return B.vp_rendered(i,t)
    if m=='model': u=t-TM; return B.vp_solid(t,min(len(B.CLAY)-1,u*30*0.55),edit=True,yaw=0.15*math.sin(u*0.6))
    if m=='shade': return vp_material(t,i)
    if m=='light': return vp_light(t,i)

def ui2(t,fi):
    m=mode_at(t); u=t-STARTS[m]; i=spin_i(fi)
    STATE['noise']=0.0
    if m=='render':
        p=sm5((t-TR-0.4)/2.0); STATE['noise']=1-p; STATE['seed']=fi
        samp=max(1,int(64*p**1.6))
    im=Image.new('RGB',(UW,UH),C_SEP); d=ImageDraw.Draw(im)
    topbar(d,TABOF[m]); area(d,(VX0,VY0,VX1,VY1))
    outliner(d,{'open':'Camera','model':'Can','shade':'Can','light':LIGHTS[min(2,max(0,int((u-0.3)/0.5)))][0],'render':'Camera'}[m])
    px,py,px1=props_frame(d,{'open':2,'model':6,'shade':8,'light':7,'render':1}[m])
    W_=px1-px
    if m=='open':
        y=panel(d,px,py,px1,'Lens'); field(d,px,y,W_,'Focal Length','85 mm'); y+=46
        field(d,px,y,W_,'Shift X','0 m'); y+=46; field(d,px,y,W_,'Shift Y','0 m'); y+=60
        y=panel(d,px,y,px1,'Depth of Field'); field(d,px,y,W_,'Focus Object','Can'); y+=46; field(d,px,y,W_,'F-Stop','4.0')
    elif m=='model':
        rr(d,(px,py,px1,py+40),6,(58,58,58)); d.text((px+14,py+7),'Add Modifier  ▾',font=UFm,fill=C_TXT); y=py+56
        for k,(name,rows) in enumerate([('Bevel',[('Amount','0.6 mm',0.35),('Segments','3',0.3)]),('Subdivision Surface',[('Levels Viewport','2',0.5),('Render','3',0.75)]),('Weighted Normal',[('Weight','50',0.5)])]):
            q=V.out_back(cl((u-0.5-k*0.35)/0.45),1.2)
            if q<=0: continue
            xo=(1-q)*260; rr(d,(px+xo,y,px1+xo,y+44),6,(66,66,66)); d.text((px+16+xo,y+9),'▾  '+name,font=UFm,fill=C_TXT); y+=52
            for lab,val,fv in rows: field(d,px+16+xo,y,W_-16,lab,val,fill=fv*sm5(cl((u-0.8-k*0.35)/0.8))); y+=44
            y+=14
    elif m=='shade':
        y=panel(d,px,py,px1,'Surface'); field(d,px,y,W_,'Surface','Principled BSDF'); y+=46
        field(d,px,y,W_,'Base Color','label.png'); y+=46
        field(d,px,y,W_,'Metallic','1.000',fill=sm5(cl((u-0.6)/0.6))); y+=46
        field(d,px,y,W_,'Roughness',f'{0.5-0.36*sm5(cl((u-0.9)/0.6)):.3f}',fill=0.5-0.36*sm5(cl((u-0.9)/0.6))); y+=46
        field(d,px,y,W_,'Coat Weight','0.250',fill=0.25*sm5(cl((u-1.2)/0.6))); y+=60
        y=panel(d,px,y,px1,'Settings'); field(d,px,y,W_,'Blend Mode','Opaque')
    elif m=='light':
        k=min(2,max(0,int((u-0.3)/0.5))); n,_,t0,col=LIGHTS[k]
        y=panel(d,px,py,px1,'Light');
        for j,s in enumerate(['Point','Sun','Spot','Area']):
            bw=(W_-12)/4; rr(d,(px+j*(bw+4),y,px+j*(bw+4)+bw,y+36),6,C_BLUE if s=='Area' else C_FIELD); d.text((px+j*(bw+4)+bw/2-d.textlength(s,font=UFs)/2,y+7),s,font=UFs,fill=C_TXT)
        y+=50; rr(d,(px,y,px1,y+36),6,tuple(int(c) for c in col)); d.text((px+14,y+7),'Color',font=UFs,fill=(30,30,30)); y+=46
        pw=int({0:1200,1:800,2:450}[k]*light_on(k,t)); field(d,px,y,W_,'Power',f'{pw} W',fill=pw/1500); y+=46
        field(d,px,y,W_,'Shape','Rectangle'); y+=46; field(d,px,y,W_,'Size X','0.40 m'); y+=46; field(d,px,y,W_,'Size Y','1.20 m')
    else:
        y=panel(d,px,py,px1,'Render'); field(d,px,y,W_,'Render Engine','Cycles'); y+=46; field(d,px,y,W_,'Device','CPU'); y+=60
        y=panel(d,px,y,px1,'Sampling'); field(d,px,y,W_,'Max Samples','64'); y+=46; field(d,px,y,W_,'Noise Threshold','0.01'); y+=46
        field(d,px,y,W_,'Denoise','OpenImageDenoise'); y+=60
        y=panel(d,px,y,px1,'Output'); field(d,px,y,W_,'Resolution','1080 × 1920'); y+=46; field(d,px,y,W_,'Frame Rate','30 fps')
    # vue 3D (avec fondu flou quand on change d'étape)
    vp=vp_for(m,t,fi)
    if m in PREV and u<0.32:
        pv=vp_for(PREV[m],t,fi); q=sm5(u/0.32)
        vp=cv2.GaussianBlur(pv,(0,0),1+16*q)*(1-q)+cv2.GaussianBlur(vp,(0,0),1+16*(1-q))*q
    a=np.asarray(im,np.float32); a[VY0+VH:VY1,VX0:VX1]=vp; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    cam_view=m in ('open','render')
    vp_header(d,'Edit Mode' if m=='model' else 'Object Mode',{'open':3,'model':1,'shade':2,'light':3,'render':3}[m])
    toolbar(d,TOOLS_EDIT if m=='model' else TOOLS_OBJ,8 if m=='model' else (3 if m=='light' else 0))
    nav_gizmo(d,t,-0.6+(0.15*math.sin(u*0.6) if m=='model' else 0))
    tx,ty=VX0+90,VY0+VH+14
    if cam_view:
        d.text((tx,ty),'Camera Perspective',font=UFn,fill=C_TXT); d.text((tx,ty+28),'(1) Collection | Camera',font=UFn,fill=C_TXT)
        if m=='render':
            s=f'Sample {samp}/64' if samp<64 else 'Denoising…' if (t-TR)<2.8 else 'Finished'
            d.text((tx,ty+60),s,font=UFb,fill=(255,255,255)); d.text((tx,ty+90),f'Time {0:02d}:{min(59,int((t-TR)*21)):02d}.{int((t*100)%100):02d}',font=UFs,fill=C_TXT)
        x0,y0,x1,y1=CAMR; d.rectangle((x0-1,y0-1,x1+1,y1+1),outline=(0,0,0),width=2); d.rectangle((x0,y0,x1,y1),outline=(230,230,230),width=1)
        d.polygon([((x0+x1)/2-26,y0-10),((x0+x1)/2+26,y0-10),((x0+x1)/2,y0-36)],outline=(220,220,220)); d.text((x0+8,y0-30),'Camera',font=UFs,fill=(200,200,200))
    elif m=='model':
        n=int(3840*sm5(cl(u/2.2))); fc=int(3680*sm5(cl(u/2.2)))
        d.text((tx,ty),'User Perspective',font=UFn,fill=C_TXT); d.text((tx,ty+28),'(1) Can',font=UFn,fill=C_TXT)
        for j,(k_,v_) in enumerate([('Objects','1 / 9'),('Vertices',f'{n:,}'),('Edges',f'{int(n*1.96):,}'),('Faces',f'{fc:,}'),('Triangles',f'{fc*2:,}')]):
            d.text((tx,ty+70+j*28),k_,font=UFs,fill=C_TXT); d.text((tx+130,ty+70+j*28),v_,font=UFs,fill=C_TXT)
    elif m=='shade':
        d.text((tx,ty),'User Perspective',font=UFn,fill=(30,30,30)); d.text((tx,ty+28),'(1) Can  ·  Material Preview',font=UFn,fill=(30,30,30))
        node_editor(d,u,im)
    elif m=='light':
        d.text((tx,ty),'User Perspective',font=UFn,fill=C_TXT); d.text((tx,ty+28),'(1) Collection | Lights',font=UFn,fill=C_TXT)
        for k,(n,(lx,ly),t0,col) in enumerate(LIGHTS):
            o=light_on(k,t); X=VX0+lx*vw; Y=VY0+VH+ly*vh
            c=tuple(int(40+(cc-40)*o) for cc in col) if o>0 else (10,10,10)
            pts=[(X-34,Y-60),(X+34,Y-50),(X+34,Y+60),(X-34,Y+50)]
            d.polygon(pts,outline=(0,0,0)); d.line(pts+[pts[0]],fill=c,width=3)
            cx_=VX0+vw/2; cy_=VY0+VH+vh/2
            for s_ in range(0,10,2):                                   # direction (pointillés)
                a0=s_/10; a1=(s_+1)/10; d.line((X+(cx_-X)*a0*0.6,Y+(cy_-Y)*a0*0.6,X+(cx_-X)*a1*0.6,Y+(cy_-Y)*a1*0.6),fill=c,width=2)
            if 0<t-t0<0.5:
                r=20+120*V.out_expo((t-t0)/0.5); d.ellipse((X-r,Y-r,X+r,Y+r),outline=tuple(int(cc) for cc in col),width=3)
            d.text((X+44,Y-62),n,font=UFs,fill=C_TXT)
    timeline(d,1+i%270,[1,56,78,100,150,222,270])
    statusbar(d,'Can  |  Verts 3,840  |  Faces 3,680  |  Objects 1/9')
    # curseur : va à l'onglet, clique, puis travaille dans la zone
    def tb(name,t0): return (t0,(tab_x(name),24))
    CP=[(0.0,(1500,700)),(TM-0.9,(1500,700)),tb('Modeling',TM-0.1),tb('Modeling',TM+0.2),(TM+1.2,(980,520)),(TS-1.0,(2100,820)),
        tb('Shading',TS-0.1),tb('Shading',TS+0.2),(TS+1.3,(1260,850)),(TL-1.0,(1300,1000)),
        tb('Layout',TL-0.1),tb('Layout',TL+0.2),(TL+0.6,(500,560)),(TL+1.1,(1550,500)),(TL+1.6,(1200,240)),(TR-1.0,(1000,700)),
        tb('Rendering',TR-0.1),tb('Rendering',TR+0.2),(TR+1.2,(1450,760)),(TD,(1400,820))]
    cx,cy=path_at(CP,t); cursor(d,cx,cy,[TM,TS,TL,TR,TL+0.5,TL+1.0,TL+1.5],t)
    return np.asarray(im,np.float32),cam_view

# ---------- caméra : ouverture puis images clés de cadrage ----------
def T(u,v): return spt(u,v)
FULLD=1500*((CAMR[3]-CAMR[1])/UH*SH)/H
KEYS=[  # t, dist, cible, yaw, pitch
 (5.9, 2.05,T(0.50,0.50),-7,-9),
 (6.5, 2.05,T(0.50,0.50),-6,-9),
 (7.5, 1.30,T(0.40,0.40),-4,-8),
 (8.8, 1.25,T(0.43,0.40),-2,-8),
 (9.6, 1.30,T(0.42,0.62),-3,-7),
 (11.3,1.22,T(0.47,0.61),-1,-7),
 (12.1,1.35,T(0.40,0.40),-5,-9),
 (13.9,1.28,T(0.42,0.39),-3,-9),
 (14.7,1.30,T(0.39,0.42),-2,-10),
 (16.4,1.22,T(0.39,0.42),0,-10),
 (17.2,2.00,T(0.50,0.50),-6,-9),
 (18.2,1.85,T(0.48,0.48),-4,-10),
 (TF,  FULLD,CAMC,0,-12)]
def camera2(t):
    if t<KEYS[0][0]:
        T1,T2,T3,T4=1.8,4.3,4.6,5.9
        if t<T2:
            q=sm5((t-T1)/(T2-T1)) if t>=T1 else 0.0
            dist=B.D0*(1-0.015*min(t,T1)/T1)*(1-q)+3.1*q
            tgt=CAMC*(1-q)+LC*q; yaw=math.radians(-16*q); pitch=-math.radians(12+16*q); f=B.F0*(1-q)+1500*q
        else:
            q=sm5((t-T3)/(T4-T3)); dr=0.04*math.sin((t-T2)*0.9)
            dist=lerp(3.1+dr,KEYS[0][1],q); tgt=LC*(1-q)+KEYS[0][2]*q
            yaw=math.radians(lerp(-16,KEYS[0][3],q)); pitch=math.radians(lerp(-28,KEYS[0][4],q)); f=1500
        return cam_for(dist,yaw,pitch,tgt)+(f,)
    if t>=TF: return cam_for(FULLD,0,math.radians(-12),CAMC)+(1500,)
    for a,b in zip(KEYS,KEYS[1:]):
        if t<=b[0]:
            q=sm5((t-a[0])/(b[0]-a[0]))
            if b[0]==TF: q=cl((t-a[0])/(b[0]-a[0])); q=q*q*q*(q*(6*q-15)+10)
            dist=math.exp(lerp(math.log(a[1]),math.log(b[1]),q))      # zoom perçu régulier
            tgt=a[2]*(1-q)+b[2]*q
            br=0 if b[0]==TF else 1
            yaw=math.radians(lerp(a[3],b[3],q)+0.6*br*math.sin(t*0.5)); pitch=math.radians(lerp(a[4],b[4],q)+0.4*br*math.sin(t*0.37))
            return cam_for(dist,yaw,pitch,tgt)+(1500,)

# ---------- textes : carte de verre sombre, mots qui montent ----------
TXT=[(0.25,1.65,["Ça, c'est une canette","Ciao Energy."]),
     (2.0,3.1,["Enfin… pas vraiment."]),
     (3.25,4.6,["C'est de la 3D.","Faite de A à Z."]),
     (5.0,6.3,["Vous avez une idée ?"]),
     (7.0,8.6,["On la modélise."]),
     (9.4,11.0,["On lui donne","vos couleurs."]),
     (12.0,13.6,["On la met en lumière."]),
     (14.6,16.2,["Et on la rend","plus vraie que nature."]),
     (16.6,18.1,["Pas d'idée ?","On la trouve ensemble."]),
     (19.8,22.2,["Vous imaginez.","On s'occupe du reste."])]
FT=F('Inter-Black.otf',74); LH=92
def text_fx(img,t):
    for t0,t1,lines in TXT:
        if not (t0<=t<=t1+0.01): continue
        a_in=V.out_expo((t-t0)/0.5); a_out=1-sm5((t-(t1-0.3))/0.3)
        A=a_in*a_out
        if A<=0: continue
        tmp=ImageDraw.Draw(Image.new('L',(1,1)))
        wmax=max(tmp.textlength(s,font=FT) for s in lines)
        cw,ch=int(wmax+100),int(len(lines)*LH+60)
        x0=int((W-cw)/2); y0=int(190-(1-a_in)*30-(1-a_out)*20)
        # verre : flou de ce qu'il y a derrière + teinte
        sc=0.94+0.06*a_in
        cw2,ch2=int(cw*sc),int(ch*sc); xa,ya=int(W/2-cw2/2),int(y0+ch/2-ch2/2)
        m=np.zeros((H,W),np.float32); cv2.rectangle(m,(xa,ya),(xa+cw2,ya+ch2),1.0,-1)
        m=cv2.GaussianBlur(m,(0,0),3)
        reg=cv2.GaussianBlur(img[max(0,ya-60):ya+ch2+60],(0,0),22)
        bl=img.copy(); bl[max(0,ya-60):ya+ch2+60]=reg
        glass=bl*0.45+np.array([22,10,44],np.float32)*0.55
        sh=cv2.GaussianBlur(m,(0,0),28)*0.35*A
        img=img*(1-sh[...,None])
        img=img*(1-m[...,None]*A)+glass*m[...,None]*A
        L=Image.new('L',(W,H),0); d=ImageDraw.Draw(L)
        k=0
        for li,s in enumerate(lines):
            lw=d.textlength(s,font=FT); x=(W-lw)/2; y=y0+30+li*LH
            for wd in s.split(' '):
                q=V.out_expo((t-t0-0.08-k*0.06)/0.45)
                if q>0:
                    tl=Image.new('L',(W,H),0); ImageDraw.Draw(tl).text((x,y+(1-q)*26),wd,font=FT,fill=int(255*q))
                    L=Image.fromarray(np.maximum(np.asarray(L),np.asarray(tl)))
                x+=d.textlength(wd+' ',font=FT); k+=1
        tl=np.asarray(L,np.float32)/255*a_out
        img=img*(1-tl[...,None])+255*tl[...,None]
    return img

# ---------- fin ----------
def end_card(f):
    t=f/FPS; img=V.objects(V.dark_bg(t),t,appear=f/14)
    l=V.L(); fn=V.FB(150)
    for row,word in enumerate(['REBOND','MOTION']):
        tw=l.d.textlength(word,font=fn); x=(W-tw)/2
        for k,ch in enumerate(word):
            q=(f-(row*10+k*2.2))/18; cw=l.d.textlength(ch,font=fn)
            if q>0: l.d.text((x,700+row*165-int(700*(1-B.V.M.out_bounce(q)))),ch,font=fn,fill=(255,255,255,255))
            x+=cw
    V.pill(l,540,1110,"Votre marque, c'est la prochaine ?",V.FD(44),(f-40)/12,fill=(255,255,255),tc=(40,20,80))
    V.pill(l,540,1230,'Vidéos 3D · Motion design',V.FS(36),(f-50)/12,fill=(60,30,120),tc=(255,255,255),outline=(150,120,240))
    a=cl((f-62)/10)
    if a>0:
        fn3=F('Inter-Medium.otf',30); s='Concept – pub non officielle'; tw=l.d.textlength(s,font=fn3)
        l.d.text(((W-tw)/2,1780),s,font=fn3,fill=(220,220,220,int(150*a)))
    return V.layer_on(img,l,0.3)

N=int(END*FPS)
def body(fi):
    t=fi/FPS
    if t>=TF:
        STATE['noise']=0.0; return B.full(spin_i(fi))*1.0
    uiimg,cv=ui2(t,fi)
    cam,R,f=camera2(t)
    bg=V.objects(V.light_bg(t),t,appear=(t-2.6)/0.8)
    return B.laptop(bg,uiimg,cam,R,f,cv,spin_i(fi))
def frame(fi):
    t=fi/FPS
    if t>=TE:
        g=fi-int(TE*FPS); img=end_card(g)
        if g<8:
            q=sm5(g/8); prev=body(fi)
            img=cv2.GaussianBlur(prev,(0,0),1+20*q)*(1-q)+cv2.GaussianBlur(img,(0,0),1+20*(1-q))*q
        return img
    return text_fx(body(fi),t)
if __name__=='__main__':
    os.makedirs('chk',exist_ok=True)
    if sys.argv[1]=='x':
        for ts in sys.argv[2:]: cv2.imwrite(f'chk/b2_{ts}.jpg',np.clip(frame(int(float(ts)*FPS)),0,255).astype(np.uint8)[:,:,::-1])
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
    for fi in range(N): p.stdin.write(np.ascontiguousarray(np.clip(frame(fi),0,255).astype(np.uint8)).tobytes())
    p.stdin.close(); p.wait(); print('ok',N/FPS)
