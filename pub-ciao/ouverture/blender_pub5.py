# Brouillon 5 : nouveau texte (conseil) + éléments « verre liquide » comme la vidéo de référence
import os,sys,math,subprocess,numpy as np,cv2
import blender_pub4 as P4
P3=P4.P3; P=P4.P; V=P.V; B=P.B; F=P.F; cl=P.cl; sm5=P.sm5
from PIL import Image,ImageDraw
W,H,FPS=1080,1920,30
OFF=0.8; OF=int(OFF*FPS); P3.OF=OF; P3.OFF=OFF
P3.S0,P3.S1,P3.S2=0.68,1.18,1.46                 # faux scroll
TF=P.TF+OFF; TE=26.0; END=29.8; N=int(END*FPS)
line_img,put=P4.line_img,P4.put
FM=F('Inter-Medium.otf',74); FSUB=P4.FSUB; GRAY=P4.GRAY
FPILL=F('Inter-Medium.otf',40); FSEARCH=F('Inter-Medium.otf',44)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def navy(t):
    r=np.sqrt(((xx/W-0.5-0.04*math.sin(t*0.4)))**2+((yy/H-0.47)*0.7)**2)
    g=np.exp(-r*r*7)[...,None]*(1+0.06*math.sin(t*1.1))
    img=np.array([4,6,16],np.float32)+np.array([28,40,135],np.float32)*g
    ln=np.exp(-((yy-H*0.86)/3.0)**2)*np.exp(-((xx-W/2)/(W*0.26))**2)
    img+=ln[...,None]*np.array([130,150,255],np.float32)*0.9
    img+=cv2.GaussianBlur(ln,(0,0),18)[...,None]*np.array([60,90,255],np.float32)*2.2
    return img
V.light_bg=navy

# ---------- verre liquide ----------
def pill_mask(w,h):
    r=h//2; m=np.zeros((h,w),np.float32)
    cv2.rectangle(m,(r,0),(w-r,h-1),1,-1); cv2.circle(m,(r,r),r,1,-1,cv2.LINE_AA); cv2.circle(m,(w-r-1,r),r,1,-1,cv2.LINE_AA)
    return m
def glass_pill(img,cx,cy,w,h,a,sel=False,scale=1.0):
    if a<=0.003: return img
    w=int(w*scale); h=int(h*scale); x0=int(cx-w/2); y0=int(cy-h/2); pad=60
    xa,xb=max(0,x0-pad),min(W,x0+w+pad); ya,yb=max(0,y0-pad),min(H,y0+h+pad)
    reg=img[ya:yb,xa:xb]; hh,ww=reg.shape[:2]
    m=np.zeros((hh,ww),np.float32); m[y0-ya:y0-ya+h,x0-xa:x0-xa+w]=pill_mask(w,h)
    # ombre portée douce
    sh=cv2.GaussianBlur(np.roll(m,10,0),(0,0),18)*0.45*a
    reg=reg*(1-sh[...,None])
    bl=cv2.GaussianBlur(reg,(0,0),16)
    glass=bl*0.62+np.array([34,42,104],np.float32)*0.38+10
    if sel: glass+=np.array([30,50,140],np.float32)*0.35
    ly=(np.arange(hh,dtype=np.float32)[:,None]-(y0-ya))/h
    glass+=(np.clip(1-ly/0.5,0,1)**2*22)[...,None]                      # reflet du haut
    glass-=(np.clip((ly-0.6)/0.4,0,1)*10)[...,None]                      # bas un peu plus sombre
    k=np.ones((3,3),np.uint8); rim=np.clip(m-cv2.erode(m,k,iterations=2),0,1)
    rimc=(0.55*np.clip(1-ly,0.25,1))[...,None]*255
    glass=glass*(1-rim[...,None]*0.6)+rimc*rim[...,None]*0.6/0.55*0.55
    mm=m[...,None]*a
    img[ya:yb,xa:xb]=reg*(1-mm)+glass*mm
    return img
def app_icon(sz=44,letter='R'):
    im=Image.new('RGBA',(sz,sz),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i in range(sz):                                                  # dégradé bleu-violet
        c=(int(70+40*i/sz),int(80-20*i/sz),int(235-10*i/sz),255); d.line((0,i,sz,i),fill=c)
    m=Image.new('L',(sz,sz),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sz-1,sz-1),int(sz*0.26),fill=255); im.putalpha(m)
    f=F('Inter-Bold.otf',int(sz*0.55)); tw=d.textlength(letter,font=f); ImageDraw.Draw(im).text(((sz-tw)/2,sz*0.17),letter,font=f,fill=(255,255,255,255))
    return np.asarray(im,np.float32)
ICON=app_icon()
def chapter_pill(img,t,t0,t1,txt,cy):
    a=V.out_expo((t-t0)/0.45)*(1-sm5((t-(t1-0.3))/0.3))
    if a<=0: return img
    tw=ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=FPILL)
    img=glass_pill(img,W/2,cy,tw+64,76,a,scale=0.94+0.06*a)
    return put(img,line_img(txt,FPILL,(255,255,255)),W/2,cy+2,blur=8*(1-a),alpha=a)
def search_bar(img,t,t0,t1,query,cy):
    a=V.out_expo((t-t0)/0.45)*(1-sm5((t-(t1-0.3))/0.3))
    if a<=0: return img
    bw,bh=880,108; img=glass_pill(img,W/2,cy,bw,bh,a,scale=0.95+0.05*a)
    n=int(len(query)*cl((t-t0-0.35)/0.9)); s=query[:n]
    L=Image.new('RGBA',(bw,bh),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.text((40,28),'+',font=F('Inter-Light.otf',46),fill=(200,205,230,255))
    d.text((96,27),s,font=FSEARCH,fill=(240,242,255,255))
    if int(t*2.2)%2==0 or n<len(query):
        cx=98+d.textlength(s,font=FSEARCH); d.line((cx,32,cx,80),fill=(230,235,255,255),width=3)
    done=sm5((t-t0-1.35)/0.3)
    if done>0:
        r=int(30*(0.6+0.4*done)); bx,by=bw-62,bh//2
        d.ellipse((bx-r-8,by-r-8,bx+r+8,by+r+8),fill=(70,110,255,int(70*done)))
        d.ellipse((bx-r,by-r,bx+r,by+r),fill=(80,120,255,int(255*done)))
        d.line((bx-10,by,bx+10,by),fill=(255,255,255,int(255*done)),width=4); d.line((bx+2,by-8,bx+10,by),fill=(255,255,255,int(255*done)),width=4); d.line((bx+2,by+8,bx+10,by),fill=(255,255,255,int(255*done)),width=4)
    return put(img,np.asarray(L,np.float32),W/2,cy,blur=6*(1-a),alpha=a)

# ---------- texte principal (blanc net, comme la référence) ----------
# (t0, t1, lignes, sous-ligne, y, délai entre lignes)
TX=[(0.05,1.46,["Juste une canette…","…vous alliez *scroller."],None,330,0.62),
    (1.55,2.6,["Elle n'a jamais été","*photographiée."],None,330,0.2),
    (2.72,4.1,["Voici tout ce qu'il","y a derrière."],None,300,0.2),
    (4.25,5.6,["Pas de shooting.","Pas de studio."],"Juste votre idée.",300,0.35),
    (7.8,9.4,["D'abord, la *forme."],None,340,0.2),
    (10.2,11.8,["Ensuite, vos *couleurs."],None,340,0.2),
    (12.8,14.4,["Puis la bonne *lumière."],None,340,0.2),
    (15.4,17.0,["Jusqu'au moindre *reflet."],None,340,0.2),
    (17.4,18.95,["Vous n'avez pas","encore d'idée ?"],None,250,0.2),
    (20.5,22.2,["Un goût, une couleur,","une *envie."],"On s'adapte.",330,0.2),
    (22.4,24.0,["Vous parlez.","On *écoute."],None,330,0.25),
    (24.2,25.85,["Alors… toujours envie","de *scroller ?"],None,330,0.2)]
CHAP=[(7.7,9.4,'1 · Forme'),(10.1,11.8,'2 · Couleurs'),(12.7,14.4,'3 · Lumière'),(15.3,17.0,'4 · Rendu')]
def text_fx(img,t):
    for t0,t1,lines,sub,yc,dl in TX:
        if not (t0-0.01<=t<=t1+0.01): continue
        out=sm5((t-(t1-0.3))/0.3); lh=96
        n=len(lines)+(1 if sub else 0); ys=[yc-(n-1)*lh/2+i*lh for i in range(n)]
        sh=np.zeros((H//4,W//4),np.float32)
        for i in range(n): cv2.rectangle(sh,(W//8-115,int(ys[i]/4)-12),(W//8+115,int(ys[i]/4)+12),1,-1)
        sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),14),(W,H)); vis=sm5((t-t0)/0.3)*(1-out)
        img=img*(1-0.45*vis*sh[...,None])
        for i,s in enumerate(lines):
            q=V.out_expo((t-t0-i*dl)/0.5)
            if q<=0: continue
            first=(i==0)
            img=put(img,line_img(s,FM,(255,255,255)),W/2,ys[i]+(0 if first else 22*(1-q)),blur=14*(1-q)+10*out,alpha=min(1,q*1.4)*(1-out),
                    dx=(-70*(1-q) if first else 0),hblur=(60*(1-q) if first else 0))
        if sub:
            q=V.out_expo((t-t0-dl*len(lines)-0.25)/0.5)
            if q>0: img=put(img,line_img(sub,FSUB,GRAY),W/2,ys[-1]+8*(1-q)-14,blur=10*(1-q)+8*out,alpha=q*(1-out))
    for t0,t1,s in CHAP: img=chapter_pill(img,t,t0,t1,s,215)
    img=search_bar(img,t,17.55,18.95,'une idée pour ma marque',420)
    q=V.out_expo((t-18.4)/0.5)*(1-sm5((t-18.65)/0.3))
    if q>0: img=put(img,line_img('On la cherche avec vous.',FSUB,GRAY),W/2,540,blur=10*(1-q),alpha=q)
    return img
MENT=line_img('Concept – pub non officielle',F('Inter-Medium.otf',24),(225,225,235))
def mention(img,a=0.5): return put(img,MENT,W/2,1862,blur=0,alpha=a)

# ---------- fin ----------
FT=F('Inter-SemiBold.otf',66)
def end_card(f):
    t=f/FPS; img=navy(t+20)
    q=V.out_expo(f/14)
    name='Rebond Motion'; nch=int(len(name)*cl((f-5)/15))
    pw,ph=470,96; cy=800
    img=glass_pill(img,W/2,cy,pw,ph,q,scale=0.94+0.06*q)
    if q>0:
        L=Image.new('RGBA',(pw,ph),(0,0,0,0)); d=ImageDraw.Draw(L)
        L.alpha_composite(Image.fromarray(ICON.astype(np.uint8)),(26,26))
        d.text((88,22),name[:nch],font=FPILL,fill=(255,255,255,255))
        if nch<len(name) and (f//6)%2==0:
            x=90+d.textlength(name[:nch],font=FPILL); d.line((x,28,x,68),fill=(255,255,255,255),width=3)
        d.text((pw-52,24),'×',font=F('Inter-Regular.otf',36),fill=(160,165,190,255))
        img=put(img,np.asarray(L,np.float32),W/2,cy,blur=8*(1-q),alpha=q)
    qa=V.out_expo((f-24)/16)
    if qa>0: img=put(img,line_img('Votre produit mérite',FT,(255,255,255)),W/2,950,blur=14*(1-qa),alpha=qa,dx=-60*(1-qa),hblur=50*(1-qa))
    qb=V.out_expo((f-31)/16)
    if qb>0: img=put(img,line_img("qu'on *s'arrête.",FT,(255,255,255)),W/2,1045+18*(1-qb),blur=14*(1-qb),alpha=qb)
    qc=V.out_expo((f-48)/16)
    if qc>0: img=put(img,line_img('Vidéos 3D pour les marques',FSUB,GRAY),W/2,1160,blur=10*(1-qc),alpha=qc)
    return mention(img,0.55)
def body(fi):
    t=fi/FPS; fi2=fi-OF
    img=P.body(fi2) if fi2>=0 else P.B.full(P3.spin_i(fi2))*1.0
    return P3.scroll(img,t)
def frame(fi):
    t=fi/FPS
    if t>=TE:
        g=fi-int(TE*FPS); img=end_card(g)
        if g<9:
            q=sm5(g/9); prev=mention(body(fi))
            img=cv2.GaussianBlur(prev,(0,0),1+22*q)*(1-q)*(1-0.6*q)+cv2.GaussianBlur(img,(0,0),1+22*(1-q))*q
        return img
    return mention(text_fx(body(fi),t))
if __name__=='__main__':
    os.makedirs('chk',exist_ok=True)
    if sys.argv[1]=='x':
        for ts in sys.argv[2:]: cv2.imwrite(f'chk/b5_{ts}.jpg',np.clip(frame(int(float(ts)*FPS)),0,255).astype(np.uint8)[:,:,::-1])
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
    for fi in range(N): p.stdin.write(np.ascontiguousarray(np.clip(frame(fi),0,255).astype(np.uint8)).tobytes())
    p.stdin.close(); p.wait(); print('ok',N/FPS)
