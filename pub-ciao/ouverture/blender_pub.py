# Pub Rebond Motion (fausse pub Ciao) : la canette -> on sort de l'écran -> loin -> petit zoom -> interface Blender qui explique
import os,sys,math,subprocess,glob,numpy as np,cv2
os.environ.setdefault('BG','studio'); os.environ.setdefault('S4DIR','../can/s4_final')
import promo_v3 as V
S=V.S
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
cl=V.cl
def sm5(x): x=cl(x); return x*x*x*(x*(6*x-15)+10)
def ease_io(x): x=cl(x); return 0.5-0.5*math.cos(math.pi*x)
def lerp(a,b,q): return a+(b-a)*q
def F(n,s): return ImageFont.truetype('/usr/share/fonts/opentype/inter/'+n,s)
_ntl=np.zeros((420,W),np.float32); S.text_layer=lambda t:_ntl          # pas de texte : l'utilisateur ajoute les siens
_fc={}
def full(i):                                   # image finale plein écran (canette + fond studio)
    i=int(i)%len(S.SRC)
    if i not in _fc:
        _fc.clear(); _fc[i]=S.frame(i).astype(np.float32)
    return _fc[i]
CLAY=sorted(glob.glob('../can/clay_seq/w_*.png'))
def clay(i):
    im=cv2.imread(CLAY[min(int(i),len(CLAY)-1)],cv2.IMREAD_UNCHANGED).astype(np.float32)
    return np.dstack([im[:,:,2],im[:,:,1],im[:,:,0],im[:,:,3]])

# ================= interface Blender (thème sombre par défaut) =================
UW,UH=2400,1500
TOPH=44
VX0,VY0,VX1,VY1=4,TOPH+4,1876,1156             # zone 3D (en-tête compris)
VH=44                                          # hauteur en-tête de la vue 3D
RX0=1882                                       # colonne de droite
TY0=1162; SBY=UH-34                            # timeline / barre d'état
CAMR=(675,VY0+VH+64,1205,VY0+VH+64+942)        # cadre caméra 9:16 dans la vue
UFn=F('Inter-Regular.otf',20); UFm=F('Inter-Medium.otf',20); UFs=F('Inter-Regular.otf',17); UFb=F('Inter-SemiBold.otf',20)
C_SEP=(22,22,22); C_HDR=(48,48,48); C_BG=(42,42,42); C_TXT=(225,225,225); C_DIM=(150,150,150)
C_FIELD=(84,84,84); C_BLUE=(71,114,179); C_SEL=(255,160,40)
def rr(d,box,r,fill,outline=None,w=1): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=w)
def area(d,box,hdr=True): rr(d,box,8,C_BG); (rr(d,(box[0],box[1],box[2],box[1]+VH),8,C_HDR) if hdr else None)
def blender_logo(d,x,y,s=26):
    d.ellipse((x+s*0.32,y+s*0.18,x+s*1.0,y+s*0.86),fill=(232,125,13)); d.ellipse((x+s*0.52,y+s*0.36,x+s*0.84,y+s*0.68),fill=(40,40,40))
    d.ellipse((x+s*0.6,y+s*0.44,x+s*0.78,y+s*0.62),fill=(70,130,210))
    d.polygon([(x,y+s*0.3),(x+s*0.45,y+s*0.3),(x+s*0.45,y+s*0.5)],fill=(232,125,13))
TABS=['Layout','Modeling','Sculpting','UV Editing','Texture Paint','Shading','Animation','Rendering','Compositing','Geometry Nodes','Scripting']
TABX=[]
def topbar(d,tab):
    d.rectangle((0,0,UW,TOPH),fill=(35,35,35)); blender_logo(d,12,9)
    x=58
    for s in ['File','Edit','Render','Window','Help']: d.text((x,11),s,font=UFn,fill=C_TXT); x+=d.textlength(s,font=UFn)+26
    x+=14; TABX.clear()
    for s in TABS:
        tw=d.textlength(s,font=UFn); act=(s==tab)
        if act: rr(d,(x-10,6,x+tw+10,TOPH),6,(66,66,66))
        d.text((x,11),s,font=UFn,fill=(255,255,255) if act else (190,190,190)); TABX.append((s,x+tw/2)); x+=tw+30
    d.text((UW-330,11),'Scene',font=UFn,fill=C_TXT); d.text((UW-180,11),'ViewLayer',font=UFn,fill=C_TXT)
def tab_x(name):
    for s,x in TABX:
        if s==name: return x
    return 600
def vp_header(d,mode,shading):
    x=VX0+14; y=VY0+10
    rr(d,(x,y-2,x+44,y+28),5,(66,66,66)); d.rectangle((x+14,y+6,x+30,y+20),outline=C_TXT,width=2)
    x+=58; rr(d,(x,y-2,x+170,y+28),5,(66,66,66)); d.text((x+12,y+1),mode,font=UFn,fill=C_TXT); d.text((x+150,y+1),'▾',font=UFs,fill=C_TXT)
    x+=190
    for s in (['View','Select','Add','Object'] if mode=='Object Mode' else ['View','Select','Add','Mesh','Vertex','Edge','Face','UV']):
        d.text((x,y+1),s,font=UFn,fill=C_TXT); x+=d.textlength(s,font=UFn)+24
    # modes d'affichage (fil, solide, matériau, rendu)
    bx=VX1-200
    rr(d,(bx-6,y-2,bx+180,y+28),6,(66,66,66))
    for i in range(4):
        cx=bx+22+i*46; on=(i==shading)
        if on: rr(d,(cx-21,y-2,cx+21,y+28),5,C_BLUE)
        r=9
        if i==0: d.ellipse((cx-r,y+13-r,cx+r,y+13+r),outline=C_TXT,width=2)
        elif i==1: d.ellipse((cx-r,y+13-r,cx+r,y+13+r),fill=(200,200,200))
        elif i==2: d.ellipse((cx-r,y+13-r,cx+r,y+13+r),fill=(200,200,200)); d.ellipse((cx-r+3,y+13-r+3,cx+1,y+13+1),fill=(120,170,230))
        else: d.ellipse((cx-r,y+13-r,cx+r,y+13+r),fill=(235,235,235)); d.pieslice((cx-r,y+13-r,cx+r,y+13+r),90,270,fill=(110,110,110))
    for i in range(3): d.ellipse((bx-140+i*40,y+4,bx-122+i*40,y+22),outline=(170,170,170),width=2)
def nav_gizmo(d,t,yaw):
    gx,gy=VX1-90,VY0+VH+96; R=56
    d.ellipse((gx-R-14,gy-R-14,gx+R+14,gy+R+14),fill=(58,58,58))
    ax=[('X',(230,60,80),yaw),('Y',(130,200,40),yaw+math.pi/2)]
    pts=[]
    for n,c,a in ax:
        pts.append((math.cos(a),-0.35*math.sin(a),n,c)); pts.append((-math.cos(a),0.35*math.sin(a),'',tuple(int(v*0.55) for v in c)))
    pts.append((0,-0.95,'Z',(60,120,230))); pts.append((0,0.95,'',(40,70,130)))
    pts.sort(key=lambda p:-p[1] if p[2]=='' else p[1])
    for x,y,n,c in pts:
        px,py=gx+R*x,gy+R*y
        if n: d.line((gx,gy,px,py),fill=c,width=3)
        r=14 if n else 11; d.ellipse((px-r,py-r,px+r,py+r),fill=c)
        if n: d.text((px-6,py-11),n,font=UFb,fill=(20,20,20))
    for i,_ in enumerate(range(4)):
        y=gy+R+44+i*54; d.ellipse((gx-22,y,gx+22,y+44),fill=(58,58,58)); d.ellipse((gx-7,y+15,gx+7,y+29),outline=(200,200,200),width=2)
TOOLS_OBJ=['sel','cur','mov','rot','scl','tr','ann','mea']
TOOLS_EDIT=['sel','cur','mov','rot','scl','tr','ext','ins','bev','loop','knife']
def toolbar(d,tools,act):
    x=VX0+14; y=VY0+VH+20
    rr(d,(x-4,y-4,x+52,y+len(tools)*52+2),8,(50,50,50))
    for i,tl in enumerate(tools):
        yy=y+i*52; on=(i==act)
        rr(d,(x,yy,x+48,yy+48),6,C_BLUE if on else (66,66,66))
        c=(235,235,235); cx,cy=x+24,yy+24
        if tl=='sel': d.rectangle((cx-11,cy-11,cx+11,cy+11),outline=c,width=2)
        elif tl=='cur': d.ellipse((cx-10,cy-10,cx+10,cy+10),outline=(230,90,90),width=3)
        elif tl=='mov': d.line((cx-13,cy,cx+13,cy),fill=c,width=3); d.line((cx,cy-13,cx,cy+13),fill=c,width=3)
        elif tl=='rot': d.arc((cx-12,cy-12,cx+12,cy+12),30,320,fill=c,width=3)
        elif tl=='scl': d.rectangle((cx-12,cy-12,cx+4,cy+4),outline=c,width=2); d.rectangle((cx-2,cy-2,cx+12,cy+12),fill=c)
        elif tl=='ext': d.rectangle((cx-12,cy,cx+12,cy+12),fill=c); d.line((cx,cy,cx,cy-14),fill=(230,200,60),width=3)
        elif tl=='ins': d.rectangle((cx-12,cy-12,cx+12,cy+12),outline=c,width=2); d.rectangle((cx-5,cy-5,cx+5,cy+5),fill=c)
        elif tl=='bev': d.polygon([(cx-12,cy+12),(cx-12,cy-4),(cx-4,cy-12),(cx+12,cy-12),(cx+12,cy+12)],outline=c,width=2)
        elif tl=='loop': d.rectangle((cx-12,cy-12,cx+12,cy+12),outline=c,width=2); d.line((cx-12,cy,cx+12,cy),fill=(230,200,60),width=3)
        elif tl=='knife': d.line((cx-12,cy+12,cx+12,cy-12),fill=c,width=3)
        else: d.line((cx-10,cy+10,cx+10,cy-10),fill=c,width=2); d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=c)
OUT_ROWS=[('Scene Collection',0,'col'),('Collection',1,'col'),('Camera',2,'cam'),('Can',2,'mesh'),('Tab',3,'mesh'),('Area.Left',2,'light'),('Area.Right',2,'light'),('Rim.Violet',2,'light'),('Backdrop',2,'mesh')]
def outliner(d,sel):
    x0,y0,x1,y1=RX0,VY0,UW-4,VY0+470; area(d,(x0,y0,x1,y1))
    d.text((x0+16,y0+10),'Outliner',font=UFm,fill=C_TXT)
    for i,(n,ind,ic) in enumerate(OUT_ROWS):
        y=y0+VH+12+i*40
        if i%2: d.rectangle((x0+4,y-4,x1-4,y+34),fill=(46,46,46))
        if n==sel: d.rectangle((x0+4,y-4,x1-4,y+34),fill=(51,77,128))
        x=x0+20+ind*30
        col={'col':(240,240,240),'cam':(230,120,90),'mesh':(240,160,60),'light':(240,210,90)}[ic]
        if ic=='col': d.rectangle((x,y+6,x+20,y+24),outline=col,width=2)
        elif ic=='cam': d.polygon([(x,y+8),(x+14,y+8),(x+20,y+4),(x+20,y+26),(x+14,y+22),(x,y+22)],fill=col)
        elif ic=='mesh': d.polygon([(x+10,y+3),(x+20,y+9),(x+20,y+22),(x+10,y+28),(x,y+22),(x,y+9)],outline=col,width=2)
        else: d.ellipse((x+3,y+6,x+19,y+22),fill=col); d.line((x+11,y+22,x+11,y+28),fill=col,width=2)
        d.text((x+32,y+3),n,font=UFn,fill=(255,255,255) if n==sel else C_TXT)
        ex=x1-44; d.ellipse((ex,y+8,ex+22,y+22),outline=(200,200,200),width=2); d.ellipse((ex+7,y+11,ex+15,y+19),fill=(200,200,200))
def field(d,x,y,w,label,val,fill=None,lab_w=0):
    rr(d,(x,y,x+w,y+36),6,C_FIELD)
    if fill is not None: rr(d,(x,y,x+max(12,w*cl(fill)),y+36),6,C_BLUE)
    d.text((x+14,y+7),label,font=UFs,fill=C_TXT); tw=d.textlength(val,font=UFs); d.text((x+w-14-tw,y+7),val,font=UFs,fill=(255,255,255))
def props_frame(d,tab_i):
    x0,y0,x1,y1=RX0,VY0+476,UW-4,TY0-6; area(d,(x0,y0,x1,y1),hdr=False)
    rr(d,(x0+4,y0+6,x0+50,y1-6),6,(36,36,36))
    cols=[(200,200,200),(200,200,200),(230,120,90),(140,180,230),(230,150,60),(90,170,230),(240,90,90),(120,200,120),(230,100,160)]
    for i,c in enumerate(cols):
        y=y0+18+i*50
        if i==tab_i: rr(d,(x0+6,y-6,x0+48,y+38),6,(66,66,66))
        d.ellipse((x0+16,y+4,x0+38,y+26),fill=c)
    return x0+62,y0+14,x1-12
def panel(d,x,y,x1,title,open_=1.0):
    rr(d,(x,y,x1,y+40),6,(58,58,58)); d.text((x+14,y+7),('▾ ' if open_>0.5 else '▸ ')+title,font=UFm,fill=C_TXT)
    return y+50
def timeline(d,fr,keys,end=270):
    x0,y0,x1,y1=VX0,TY0,UW-4,SBY-4; area(d,(x0,y0,x1,y1))
    x=x0+16
    for s in ['Playback','Keying','View','Marker']: d.text((x,y0+10),s+' ▾',font=UFn,fill=C_TXT); x+=d.textlength(s,font=UFn)+56
    cx=(x0+x1)/2-60
    for i in range(5): rr(d,(cx+i*44,y0+6,cx+i*44+38,y0+38),5,(66,66,66) if i!=3 else C_BLUE)
    field(d,x1-560,y0+5,130,'',f'{int(fr)}'); field(d,x1-420,y0+5,190,'Start','1'); field(d,x1-220,y0+5,200,'End',str(end))
    gx0,gx1=x0+30,x1-30; gy=y0+VH+8
    d.rectangle((gx0,gy,gx1,gy+36),fill=(36,36,36))
    for k in range(0,end+1,10):
        xx=gx0+(gx1-gx0)*k/end; d.line((xx,gy+36,xx,y1-8),fill=(50,50,50) if k%50 else (58,58,58),width=1)
        if k%50==0: d.text((xx-10,gy+7),str(k),font=UFs,fill=C_DIM)
    ky=gy+90
    d.rectangle((gx0,ky-18,gx1,ky+18),fill=(48,48,48))
    for k in keys:
        xx=gx0+(gx1-gx0)*k/end; d.polygon([(xx,ky-11),(xx+11,ky),(xx,ky+11),(xx-11,ky)],fill=(225,190,70),outline=(20,20,20))
    ph=gx0+(gx1-gx0)*cl(fr/end)
    d.line((ph,gy,ph,y1-8),fill=C_BLUE,width=3); rr(d,(ph-30,gy+2,ph+30,gy+34),6,C_BLUE)
    s=str(int(fr)); d.text((ph-d.textlength(s,font=UFs)/2,gy+7),s,font=UFs,fill=(255,255,255))
def statusbar(d,stats):
    d.rectangle((0,SBY,UW,UH),fill=(35,35,35))
    x=16
    for k,s in [('L','Select'),('M','Pan View'),('R','Context Menu')]:
        rr(d,(x,SBY+7,x+20,SBY+28),4,None,(170,170,170),2); d.text((x+30,SBY+6),s,font=UFs,fill=C_TXT); x+=d.textlength(s,font=UFs)+70
    s=stats+'  |  5.3.1'; d.text((UW-20-d.textlength(s,font=UFs),SBY+6),s,font=UFs,fill=C_TXT)
def cursor(d,x,y,clicks,t):
    for ck in clicks:
        if 0<=t-ck<0.4:
            q=(t-ck)/0.4; r=12+70*V.out_expo(q); a=int(255*(1-q))
            d.ellipse((x-r,y-r,x+r,y+r),outline=(255,255,255),width=4)
    s=1.5
    pts=[(0,0),(0,30),(8,23),(14,36),(19,34),(13,21),(23,21)]
    d.polygon([(x+px*s+2,y+py*s+3) for px,py in pts],fill=(0,0,0))
    d.polygon([(x+px*s,y+py*s) for px,py in pts],fill=(255,255,255),outline=(0,0,0))
def path_at(P,t):
    if t<=P[0][0]: return P[0][1]
    for (t0,p0),(t1,p1) in zip(P,P[1:]):
        if t<=t1:
            q=sm5((t-t0)/(t1-t0)); return (lerp(p0[0],p1[0],q),lerp(p0[1],p1[1],q))
    return P[-1][1]

# ---------- contenus de la vue 3D ----------
vw,vh=VX1-VX0,VY1-VY0-VH
_vy,_vx=np.mgrid[0:vh,0:vw].astype(np.float32)
def vp_rendered(fi,t):
    """vue caméra en mode Rendu : la scène autour, cadre caméra, hors-cadre assombri"""
    cx0,cy0,cx1,cy1=[CAMR[0]-VX0,CAMR[1]-VY0-VH,CAMR[2]-VX0,CAMR[3]-VY0-VH]
    cw,ch=cx1-cx0,cy1-cy0
    r=np.sqrt(((_vx-(cx0+cw/2))/cw)**2+((_vy-(cy0+ch*0.46))/ch*0.62*1.78)**2)
    br=1+0.08*math.sin(t*1.3)
    g=np.exp(-r*r*1.1)*br
    dk=np.array([12,5,26],np.float32); hl=np.array([120,60,200],np.float32)
    img=dk+(hl-dk)*g[...,None]
    fl=_vy>cy0+ch*0.80; img=np.where(fl[...,None],img*0.5,img)
    img*=0.5                                                 # passe-partout
    fr=cv2.resize(full(fi),(cw,ch),interpolation=cv2.INTER_AREA)
    img[cy0:cy1,cx0:cx1]=fr
    return img
def vp_solid(t,ci,edit=True,yaw=0.0):
    img=np.empty((vh,vw,3),np.float32); y=(_vy[:,:1]/vh)[...,None]
    img[:]=np.array([61,61,61],np.float32)*(1-y)+np.array([48,48,48],np.float32)*y
    L=Image.new('RGBA',(vw,vh),(0,0,0,0)); d=ImageDraw.Draw(L)
    hz=vh*0.30; cx=vw/2
    for k in range(-30,31):                                   # grille au sol
        a=int(60*max(0,1-abs(k)/30))
        x2=cx+k*260+yaw*400; d.line((cx+k*14+yaw*30,hz,x2,vh),fill=(90,90,90,a),width=1)
    for j in range(1,26):
        yy=hz+(vh-hz)*(j/26)**2.2; d.line((0,yy,vw,yy),fill=(90,90,90,int(20+40*j/26)),width=1)
    d.line((0,hz+(vh-hz)*0.22,vw,hz+(vh-hz)*0.22),fill=(200,60,80,200),width=3)
    d.line((cx+yaw*30,hz,cx+yaw*400,vh),fill=(130,200,40,200),width=3)
    a=np.asarray(L,np.float32); img=img*(1-a[:,:,3:4]/255)+a[:,:,:3]*(a[:,:,3:4]/255)
    c=clay(ci); s=vh*1.12/c.shape[0]
    c=cv2.resize(c,(int(c.shape[1]*s),int(c.shape[0]*s)),interpolation=cv2.INTER_CUBIC)
    h_,w_=c.shape[:2]; x0=int(vw/2-w_/2); y0=int(vh*0.50-h_/2)
    ya,yb=max(0,y0),min(vh,y0+h_); sub=c[ya-y0:yb-y0]
    al=sub[:,:,3:4]/255
    if edit:                                                  # contour orange de l'objet actif
        m=(sub[:,:,3]>40).astype(np.uint8); e=cv2.dilate(m,np.ones((5,5),np.uint8))-m
        reg=img[ya:yb,x0:x0+w_]; reg[e>0]=(255,160,40)
    img[ya:yb,x0:x0+w_]=img[ya:yb,x0:x0+w_]*(1-al)+sub[:,:,:3]*al
    return img

# ---------- écran complet selon l'étape ----------
STEP_T=[('open',0.0),('model',5.6)]
def ui(t,fi):
    """renvoie l'image UI (UW x UH, float) + la vue 3D est en mode caméra ?"""
    im=Image.new('RGB',(UW,UH),C_SEP); d=ImageDraw.Draw(im)
    tm=5.7                                                    # clic sur l'onglet Modeling
    mode='model' if t>=tm else 'open'
    topbar(d,'Modeling' if mode=='model' else 'Layout')
    area(d,(VX0,VY0,VX1,VY1))
    outliner(d,'Can' if mode=='model' else 'Camera')
    px,py,px1=props_frame(d,6 if mode=='model' else 2)
    if mode=='open':
        y=panel(d,px,py,px1,'Lens')
        field(d,px,y,px1-px,'Focal Length','85 mm'); y+=46
        field(d,px,y,px1-px,'Shift X','0 m'); y+=46; field(d,px,y,px1-px,'Shift Y','0 m'); y+=60
        y=panel(d,px,y,px1,'Depth of Field')
        field(d,px,y,px1-px,'Focus Object','Can'); y+=46; field(d,px,y,px1-px,'F-Stop','4.0')
    else:
        u=t-tm
        rr(d,(px,py,px1,py+40),6,(58,58,58)); d.text((px+14,py+7),'Add Modifier  ▾',font=UFm,fill=C_TXT)
        y=py+56
        mods=[('Bevel',[('Amount','0.6 mm',0.35),('Segments','3',0.3)]),('Subdivision Surface',[('Levels Viewport','2',0.5),('Render','3',0.75)]),('Weighted Normal',[('Weight','50',0.5)])]
        for k,(name,rows) in enumerate(mods):
            q=V.out_back(cl((u-0.5-k*0.35)/0.45),1.2)
            if q<=0: continue
            xo=(1-q)*260
            rr(d,(px+xo,y,px1+xo,y+44),6,(66,66,66)); d.text((px+16+xo,y+9),'▾  '+name,font=UFm,fill=C_TXT)
            d.text((px1-40+xo,y+8),'×',font=UFm,fill=C_DIM)
            y+=52
            for lab,val,fv in rows:
                f2=fv*sm5(cl((u-0.8-k*0.35)/0.8))
                field(d,px+16+xo,y,px1-px-16,lab,val,fill=f2); y+=44
            y+=14
    # contenu de la vue 3D
    cam_view=(mode=='open')
    if cam_view: vp=vp_rendered(fi,t); vp_header(d,'Object Mode',3)
    else:
        u=t-tm; ci=min(len(CLAY)-1,u*30*0.55)
        vp=vp_solid(t,ci,edit=True,yaw=0.15*math.sin(u*0.6)); vp_header(d,'Edit Mode',1)
        if u<0.3:                                             # bascule de vue : léger flou
            prev=vp_rendered(fi,t); q=u/0.3
            vp=cv2.GaussianBlur(prev,(0,0),1+14*q)*(1-q)+cv2.GaussianBlur(vp,(0,0),1+14*(1-q))*q
    a=np.asarray(im,np.float32); a[VY0+VH:VY1,VX0:VX1]=vp; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    toolbar(d,TOOLS_EDIT if not cam_view else TOOLS_OBJ,8 if not cam_view else 0)
    nav_gizmo(d,t,-0.6+(0 if cam_view else 0.15*math.sin((t-tm)*0.6)))
    tx,ty=VX0+90,VY0+VH+14
    if cam_view:
        d.text((tx,ty),'Camera Perspective',font=UFn,fill=C_TXT); d.text((tx,ty+28),'(1) Collection | Camera',font=UFn,fill=C_TXT)
        x0,y0,x1,y1=CAMR; d.rectangle((x0-1,y0-1,x1+1,y1+1),outline=(0,0,0),width=2); d.rectangle((x0,y0,x1,y1),outline=(230,230,230),width=1)
        d.polygon([((x0+x1)/2-26,y0-10),((x0+x1)/2+26,y0-10),((x0+x1)/2,y0-36)],outline=(220,220,220))
        d.text((x0+8,y0-30),'Camera',font=UFs,fill=(200,200,200))
    else:
        u=t-tm; n=int(3840*sm5(cl(u/2.2))); fcs=int(3680*sm5(cl(u/2.2)))
        d.text((tx,ty),'User Perspective',font=UFn,fill=C_TXT); d.text((tx,ty+28),'(1) Can',font=UFn,fill=C_TXT)
        for i,(k,v) in enumerate([('Objects','1 / 9'),('Vertices',f'{n:,}'),('Edges',f'{int(n*1.96):,}'),('Faces',f'{fcs:,}'),('Triangles',f'{fcs*2:,}')]):
            d.text((tx,ty+70+i*28),k,font=UFs,fill=C_TXT); d.text((tx+130,ty+70+i*28),v,font=UFs,fill=C_TXT)
    fr=1+int(fi)%270
    timeline(d,fr,[1,56,78,100,150,222,270])
    statusbar(d,'Can  |  Verts 3,840  |  Faces 3,680  |  Objects 1/9')
    # curseur
    CP=[(0.0,(1500,700)),(4.6,(1500,700)),(5.5,(tab_x('Modeling'),24)),(5.9,(tab_x('Modeling'),24)),(6.8,(1260,520)),(8.5,(1380,640))]
    cx,cy=path_at(CP,t); cursor(d,cx,cy,[5.6],t)
    return np.asarray(im,np.float32),cam_view

# ================= ordinateur portable en 3D =================
def rot(yaw,pitch):
    cy,sy,cp,sp=math.cos(yaw),math.sin(yaw),math.cos(pitch),math.sin(pitch)
    Ry=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]); Rx=np.array([[1,0,0],[0,cp,-sp],[0,sp,cp]]); return Rx@Ry
def project(P,cam,R,f):
    Q=(R@(np.atleast_2d(P)-cam).T).T; return np.stack([W/2+f*Q[:,0]/Q[:,2],H/2-f*Q[:,1]/Q[:,2]],1)
SW,SH=1.6,1.0; TILT=math.radians(12)
def spt(u,v):
    x=(u-0.5)*SW; h=(1-v)*SH; return np.array([x,h*math.cos(TILT),h*math.sin(TILT)])
def upt(x,y): return spt(x/UW,y/UH)
def cam_for(dist,yaw,pitch,target):
    R=rot(yaw,pitch); fwd=R.T@np.array([0,0,1.0]); return target-fwd*dist,R
def warp_to(src,dst_pts,img):
    h,w=src.shape[:2]
    Mh=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(dst_pts))
    out=cv2.warpPerspective(src,Mh,(W,H),flags=cv2.INTER_LINEAR)
    m=cv2.warpPerspective(np.ones((h,w),np.float32),Mh,(W,H),flags=cv2.INTER_LINEAR)[...,None]
    return img*(1-m)+out*m
def poly(d,P,cam,R,f,fill):
    d.polygon([tuple(p) for p in project(np.array(P),cam,R,f)],fill=fill)
def laptop(bg,uiimg,cam,R,f,cam_view,fi):
    img=bg
    base=[[-0.86,0,0.0],[0.86,0,0.0],[0.86,0,-1.16],[-0.86,0,-1.16]]
    bp=project(np.array(base),cam,R,f)
    sh=np.zeros((H,W),np.float32); cv2.fillConvexPoly(sh,(bp+np.array([0,30])).astype(np.int32),1.0); sh=cv2.GaussianBlur(sh,(0,0),45)
    img=img*(1-0.32*sh[...,None])
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    # tranche avant (épaisseur) puis dessus
    poly(d,[[-0.86,0,0],[0.86,0,0],[0.86,-0.035,0.0],[-0.86,-0.035,0.0]],cam,R,f,(150,150,158,255))
    poly(d,base,cam,R,f,(200,200,208,255))
    poly(d,[[-0.74,0.001,-0.10],[0.74,0.001,-0.10],[0.74,0.001,-0.62],[-0.74,0.001,-0.62]],cam,R,f,(72,72,78,255))
    for r in range(5):
        for c in range(14):
            x0=-0.72+c*0.1035; z0=-0.12-r*0.099
            poly(d,[[x0+0.005,0.002,z0-0.005],[x0+0.098,0.002,z0-0.005],[x0+0.098,0.002,z0-0.094],[x0+0.005,0.002,z0-0.094]],cam,R,f,(34,34,38,255))
    poly(d,[[-0.27,0.001,-0.70],[0.27,0.001,-0.70],[0.27,0.001,-1.09],[-0.27,0.001,-1.09]],cam,R,f,(182,182,190,255))
    # charnière + coque écran
    poly(d,[spt(-0.02,1.0)+[0,-0.02,0],spt(1.02,1.0)+[0,-0.02,0],spt(1.02,1.035),spt(-0.02,1.035)],cam,R,f,(120,120,128,255))
    poly(d,[spt(-0.025,-0.04),spt(1.025,-0.04),spt(1.025,1.03),spt(-0.025,1.03)],cam,R,f,(14,14,17,255))
    a=np.asarray(L,np.float32); al=a[:,:,3:4]/255; img=img*(1-al)+a[:,:,:3]*al
    sp=project(np.array([spt(0,0),spt(1,0),spt(1,1),spt(0,1)]),cam,R,f)
    img=warp_to(uiimg,sp,img)
    if cam_view:                                              # cadre caméra en pleine résolution
        x0,y0,x1,y1=CAMR; cp=project(np.array([upt(x0,y0),upt(x1,y0),upt(x1,y1),upt(x0,y1)]),cam,R,f)
        if (cp[1,0]-cp[0,0])>200: img=warp_to(full(fi),cp,img)
    g=np.zeros((H,W),np.float32); cv2.fillConvexPoly(g,np.int32(sp),1.0)
    xx=np.arange(W,dtype=np.float32)[None,:]; refl=np.clip(1-np.abs((xx-W*0.28)/(W*0.22)),0,1)*0.05
    return img+(g*refl)[...,None]*255

# ================= caméra =================
CAMC=upt((CAMR[0]+CAMR[2])/2,(CAMR[1]+CAMR[3])/2)
F0=1900; D0=F0*((CAMR[3]-CAMR[1])/UH*SH)/H          # distance où le cadre caméra remplit l'image
LC=np.array([0.10,0.40,-0.34]); SCRC=spt(0.5,0.5)
MIDT=spt(0.50,0.50)
def camera(t):
    T1,T2,T3,T4=0.7,3.2,3.9,5.2                            # départ du recul, loin, départ du zoom, cadrage de travail
    if t<T2:
        q=sm5((t-T1)/(T2-T1)); q2=q
        dist=D0*(1-0.012*min(t,T1)/T1)*(1-q)+3.1*q if t>=T1 else D0*(1-0.012*t/T1)
        tgt=CAMC*(1-q)+LC*q
        yaw=math.radians(-16*q); pitch=-math.radians(12+16*q); f=F0*(1-q)+1500*q
    else:
        q=sm5((t-T3)/(T4-T3))
        dr=0.04*math.sin((t-T2)*0.9)
        dist=lerp(3.1+dr,2.05,q); tgt=LC*(1-q)+MIDT*q
        yaw=math.radians(lerp(-16+2*math.sin((t-T2)*0.7),-7+1.5*math.sin(t*0.45),q))
        pitch=-math.radians(lerp(28,9+1*math.sin(t*0.37),q)); f=1500
    return cam_for(dist,yaw,pitch,tgt)+(f,)

N=int(9.5*FPS)
def frame(fi):
    t=fi/FPS
    uiimg,cv=ui(t,fi)
    cam,R,f=camera(t)
    bg=V.objects(V.light_bg(t),t,appear=(t-1.4)/0.8)
    img=laptop(bg,uiimg,cam,R,f,cv,fi)
    return img
if __name__=='__main__':
    os.makedirs('chk',exist_ok=True)
    if sys.argv[1]=='x':
        for ts in sys.argv[2:]: cv2.imwrite(f'chk/bp_{ts}.jpg',np.clip(frame(int(float(ts)*FPS)),0,255).astype(np.uint8)[:,:,::-1])
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
    for fi in range(N): p.stdin.write(np.ascontiguousarray(np.clip(frame(fi),0,255).astype(np.uint8)).tobytes())
    p.stdin.close(); p.wait(); print('ok',N/FPS)
