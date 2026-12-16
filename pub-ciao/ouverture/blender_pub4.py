# Brouillon 4 : textes façon « Soyez l'onglet qui reste » (blanc net, flou -> net, mot en couleur, ligne grise), fond bleu nuit
import os,sys,math,subprocess,numpy as np,cv2
import blender_pub3 as P3
P=P3.P; V=P.V; B=P.B; F=P.F; cl=P.cl; sm5=P.sm5
from PIL import Image,ImageDraw
W,H,FPS=1080,1920,30
OFF=2.4; OF=int(OFF*FPS); P3.OF=OF; P3.OFF=OFF
TF=P.TF+OFF; TE=25.6; END=29.4; N=int(END*FPS)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def navy(t):
    r=np.sqrt(((xx/W-0.5-0.04*math.sin(t*0.4)))**2+((yy/H-0.45)*0.7)**2)
    g=np.exp(-r*r*6)[...,None]*(1+0.06*math.sin(t*1.1))
    img=np.array([6,6,18],np.float32)+np.array([58,52,170],np.float32)*g
    ln=np.exp(-((yy-H*0.86)/3.0)**2)*np.exp(-((xx-W/2)/(W*0.28))**2)
    img+=ln[...,None]*np.array([140,150,255],np.float32)*0.9
    img+=cv2.GaussianBlur(ln,(0,0),18)[...,None]*np.array([90,100,255],np.float32)*2.5
    return img
V.light_bg=navy
# ---------- textes ----------
FM=F('Inter-SemiBold.otf',70); FSUB=F('Inter-Regular.otf',42)
ACC=(150,155,255); GRAY=(170,172,190)
# (t0, t1, lignes, sous-ligne, y centre ou None=haut, flou de la scène)
TX=[(0.2,1.45,["Si je vous montre juste","cette canette…"],None,330,0),
    (1.5,2.55,["…vous scrollez."],None,330,0),
    (2.7,4.15,["*Avouez,","vous alliez le faire."],"Comme 90 % des gens.",900,1),
    (4.35,5.75,["Mais si je vous montre","ce qu'il y a derrière…"],None,300,0),
    (6.85,8.25,["Cette canette n'existe pas."],"C'est de la 3D.",300,0),
    (9.4,11.0,["Votre idée","prend *forme."],None,250,0),
    (12.0,13.6,["Avec vos *couleurs."],None,250,0),
    (14.6,16.2,["Sous la bonne *lumière."],None,250,0),
    (17.2,18.8,["Plus *vraie que nature."],None,250,0),
    (19.2,20.8,["Pas d'idée ?"],"On la trouve avec vous.",300,0),
    (22.1,23.6,["Vous parlez.","On *écoute."],"Et on s'adapte à vous.",300,0),
    (23.8,25.45,["Alors… toujours envie","de *scroller ?"],None,300,0)]
_lc={}
def line_img(s,fnt,col):
    key=(s,id(fnt),col)
    if key in _lc: return _lc[key]
    d0=ImageDraw.Draw(Image.new('L',(1,1)))
    words=s.split(' '); w=int(sum(d0.textlength(x.lstrip('*')+' ',font=fnt) for x in words))+20; h=int(fnt.size*1.45)
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); x=10
    for wd in words:
        acc=wd.startswith('*'); wd=wd.lstrip('*')
        d.text((x,int(fnt.size*0.15)),wd,font=fnt,fill=(ACC if acc else col)+(255,)); x+=d.textlength(wd+' ',font=fnt)
    a=np.asarray(im,np.float32); _lc[key]=a; return a
def put(img,a,cx,cy,blur,alpha,dx=0,hblur=0):
    if alpha<=0.003: return img
    if blur>0.3: a=cv2.GaussianBlur(a,(0,0),blur)
    if hblur>1: k=int(hblur)|1; a=cv2.blur(a,(k,1))
    h,w=a.shape[:2]; x0=int(cx-w/2+dx); y0=int(cy-h/2)
    xa,xb=max(0,x0),min(W,x0+w); ya,yb=max(0,y0),min(H,y0+h)
    if xa>=xb or ya>=yb: return img
    sub=a[ya-y0:yb-y0,xa-x0:xb-x0]; al=sub[:,:,3:4]/255*alpha
    img[ya:yb,xa:xb]=img[ya:yb,xa:xb]*(1-al)+sub[:,:,:3]*al
    return img
def text_fx(img,t):
    for t0,t1,lines,sub,yc,sblur in TX:
        if not (t0-0.01<=t<=t1+0.01): continue
        out=sm5((t-(t1-0.32))/0.32)
        if sblur:                                           # la scène se floute et s'assombrit derrière la phrase
            k=sm5((t-t0+0.05)/0.3)*(1-out)
            if k>0.01: img=cv2.GaussianBlur(img,(0,0),1+24*k)*(1-0.55*k)
        n=len(lines)+(1 if sub else 0); lh=96
        ys=[yc-(n-1)*lh/2+i*lh for i in range(n)]
        # ombre douce pour la lisibilité (sans carte)
        sh=np.zeros((H//4,W//4),np.float32)
        for i in range(n): cv2.rectangle(sh,(W//8-110,int(ys[i]/4)-12),(W//8+110,int(ys[i]/4)+12),1,-1)
        sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),14),(W,H))
        vis=sm5((t-t0)/0.35)*(1-out)
        img=img*(1-0.45*vis*sh[...,None])
        for i,s in enumerate(lines):
            q=V.out_expo((t-t0-i*0.2)/0.55)
            if q<=0: continue
            a=line_img(s,FM,(255,255,255))
            first=(i==0)
            img=put(img,a,W/2,ys[i]+(0 if first else 22*(1-q)),blur=14*(1-q)+10*out,alpha=min(1,q*1.4)*(1-out),
                    dx=(-70*(1-q) if first else 0),hblur=(60*(1-q) if first else 0))
        if sub:
            q=V.out_expo((t-t0-0.2*len(lines)-0.25)/0.5)
            if q>0: img=put(img,line_img(sub,FSUB,GRAY),W/2,ys[-1]+8*(1-q)-14,blur=10*(1-q)+8*out,alpha=q*(1-out))
    return img
# ---------- fin : pastille de verre « Rebond Motion » + phrase ----------
FP=F('Inter-SemiBold.otf',40); FT=F('Inter-SemiBold.otf',62)
def end_card(f):
    t=f/FPS; img=navy(t+20)
    # pastille
    q=V.out_expo(f/14)
    name='Rebond Motion'; nch=int(len(name)*cl((f-6)/16))
    pw,ph=420,82; cx,cy=W/2,820
    if q>0:
        x0,y0=int(cx-pw/2),int(cy-ph/2)
        m=np.zeros((H,W),np.float32); cv2.rectangle(m,(x0+41,y0),(x0+pw-41,y0+ph),1,-1)
        cv2.circle(m,(x0+41,y0+41),41,1,-1,cv2.LINE_AA); cv2.circle(m,(x0+pw-41,y0+41),41,1,-1,cv2.LINE_AA)
        m=cv2.GaussianBlur(m,(0,0),1+10*(1-q))*q
        glass=img*0.6+np.array([40,40,80],np.float32)*0.4+np.clip(1-(yy-y0)/(ph*0.6),0,1)[...,None]*30
        rim=np.clip(m-cv2.erode(m,np.ones((3,3),np.uint8)),0,1)
        img=img*(1-m[...,None])+glass*m[...,None]; img+=rim[...,None]*120
        L=Image.new('RGBA',(pw,ph),(0,0,0,0)); d=ImageDraw.Draw(L)
        d.ellipse((22,21,62,61),fill=(110,100,255,255)); d.text((33,22),'R',font=F('Inter-Black.otf',30),fill=(255,255,255,255))
        d.text((80,18),name[:nch],font=FP,fill=(255,255,255,255))
        if (f//8)%2==0 and nch<len(name): d.line((82+d.textlength(name[:nch],font=FP),24,82+d.textlength(name[:nch],font=FP),60),fill=(255,255,255,255),width=3)
        img=put(img,np.asarray(L,np.float32),cx,cy,blur=8*(1-q),alpha=q)
    qa=V.out_expo((f-26)/16)
    if qa>0: img=put(img,line_img('Soyez la pub',FT,(255,255,255)),W/2,960,blur=14*(1-qa),alpha=qa,dx=-60*(1-qa),hblur=50*(1-qa))
    qb=V.out_expo((f-32)/16)
    if qb>0: img=put(img,line_img("qu'on ne *scrolle pas.",FT,(255,255,255)),W/2,1050+18*(1-qb),blur=14*(1-qb),alpha=qb)
    qc=V.out_expo((f-50)/16)
    if qc>0: img=put(img,line_img('Vidéos 3D · Motion design',FSUB,GRAY),W/2,1160,blur=10*(1-qc),alpha=qc)
    qd=cl((f-70)/12)
    if qd>0: img=put(img,line_img('Concept – pub non officielle',F('Inter-Medium.otf',28),(200,200,210)),W/2,1790,blur=0,alpha=0.6*qd)
    return img
def body(fi):
    t=fi/FPS; fi2=fi-OF
    img=P.body(fi2) if fi2>=0 else P.B.full(P3.spin_i(fi2))*1.0
    return P3.scroll(img,t)
def frame(fi):
    t=fi/FPS
    if t>=TE:
        g=fi-int(TE*FPS); img=end_card(g)
        if g<9:
            q=sm5(g/9); prev=body(fi)
            img=cv2.GaussianBlur(prev,(0,0),1+22*q)*(1-q)*(1-0.6*q)+cv2.GaussianBlur(img,(0,0),1+22*(1-q))*q
        return img
    return text_fx(body(fi),t)
if __name__=='__main__':
    os.makedirs('chk',exist_ok=True)
    if sys.argv[1]=='x':
        for ts in sys.argv[2:]: cv2.imwrite(f'chk/b4_{ts}.jpg',np.clip(frame(int(float(ts)*FPS)),0,255).astype(np.uint8)[:,:,::-1])
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
    for fi in range(N): p.stdin.write(np.ascontiguousarray(np.clip(frame(fi),0,255).astype(np.uint8)).tobytes())
    p.stdin.close(); p.wait(); print('ok',N/FPS)
