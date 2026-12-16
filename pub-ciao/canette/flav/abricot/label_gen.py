# Label v2: positions measured on the reference photo (18 px/mm). u around the can, row 0 = top (z=130 mm), H rows down to z=6.5 mm.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np, math
W,H=3000,2286
F='/usr/share/fonts/opentype/inter/'
def font(n,s): return ImageFont.truetype(F+n,s)
JB=None
import glob
jb=['/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf']
def mono(s): return ImageFont.truetype(jb[0],s) if jb else font('Inter-Medium.otf',s)
VI=(150, 12, 44); MAG=(255, 128, 160); WHITE=(240,238,246); LEGAL=(190, 60, 90)
rng=np.random.default_rng(3)
def lowfreq(h,w,scale,amp):
    n=rng.normal(size=(max(2,h//scale),max(2,w//scale)))
    im=Image.fromarray(((n-n.min())/(np.ptp(n)+1e-9)*255).astype('uint8')).resize((w,h),Image.BICUBIC).filter(ImageFilter.GaussianBlur(scale/3))
    return (np.asarray(im)/255.0-0.5)*2*amp
base=np.zeros((H,W,3))+np.array(VI,float)
base+=lowfreq(H,W,60,3)[:,:,None]
img=Image.fromarray(np.clip(base,0,255).astype('uint8'))
rough=Image.new('L',(W,H),85)     # violet ink: satin
metal=Image.new('L',(W,H),190)    # metallic ink over alu
FX=2250
def fill_mask(mask,fill,u0,r0,rgh,mtl):
    if isinstance(fill,tuple): src=Image.new('RGB',mask.size,fill)
    else: src=fill
    img.paste(src,(u0,r0),mask); rough.paste(Image.new('L',mask.size,rgh),(u0,r0),mask); metal.paste(Image.new('L',mask.size,mtl),(u0,r0),mask)
def text_mask(txt,fnt,track=0):
    if track:
        ws=[fnt.getbbox(c)[2] if c!=' ' else fnt.getbbox('n')[2] for c in txt]; tw=sum(ws)+track*(len(txt)-1)+80
    else: tw=fnt.getbbox(txt)[2]+80
    m=Image.new('L',(int(tw),int(fnt.size*1.6)),0); d=ImageDraw.Draw(m)
    if track:
        x=40
        for c,w in zip(txt,ws): d.text((x,10),c,font=fnt,fill=255); x+=w+track
    else: d.text((40,10),txt,font=fnt,fill=255)
    return m.crop(m.getbbox())
def place_vertical(mask,u0,u1,r0,r1,fill,rgh=90,mtl=200,keep_aspect_h=False):
    """reading frame text -> rotated clockwise: reads top->bottom, letter tops toward +u. Fits rows r0..r1, u0..u1."""
    m=mask.resize((r1-r0,u1-u0),Image.LANCZOS).rotate(-90,expand=True,resample=Image.BICUBIC)
    fill_mask(m,fill,FX+u0,r0,rgh,mtl)
def place_h(mask,u0,u1,r0,r1,fill,rgh=90,mtl=200):
    m=mask.resize((u1-u0,r1-r0),Image.LANCZOS); fill_mask(m,fill,FX+u0,r0,rgh,mtl)
# ---------------- mapping: reference photo (rotated, can top at X=12, bottom X=2236, centre Y=420.5, R=376.5 px) -> label
def ROW(X): return (131-134*(2236-X)/2224)*18
def U(Y): return math.degrees(math.asin(max(-1,min(1,(420.5-Y)/376.5))))*3000/360
def to_lab(pts,cx0=100,cy0=40,n=24):
    out=[]
    for i in range(len(pts)):
        (x0,y0),(x1,y1)=pts[i],pts[(i+1)%len(pts)]
        for k in range(n):
            t=k/n; X=x0+(x1-x0)*t+cx0; Y=y0+(y1-y0)*t+cy0
            out.append((FX+U(Y)*1.0,ROW(X)))
    return out
SS=2
cm=Image.new('L',(W*SS,H*SS),0); dc=ImageDraw.Draw(cm)
def poly(pts,f,**k): dc.polygon([(x*SS,y*SS) for x,y in to_lab(pts,**k)],fill=f)
def stroke(path,w0,w1,f=0):  # tapered stroke along a polyline (crop coords), widths in crop px
    L_=[];R_=[];n=len(path)
    for i,(x,y) in enumerate(path):
        a=path[max(i-1,0)];b=path[min(i+1,n-1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1
        nx,ny=-dy/l,dx/l;w=(w0+(w1-w0)*i/(n-1))/2
        L_.append((x+nx*w,y+ny*w));R_.append((x-nx*w,y-ny*w))
    poly(L_+R_[::-1],f)
SLAB=[(22,300),(30,250),(50,190),(100,140),(200,100),(300,75),(400,60),(500,55),(700,52),(1000,52),(1300,52),(1550,52),(1650,62),(1725,85),(1762,125),(1772,170),(1765,230),(1745,290),(1700,350),(1600,415),(1500,438),(1400,442),(400,442),(250,436),(150,425),(100,400),(50,350)]
poly(SLAB,255)
poly([(450,92),(350,120),(250,165),(190,210),(160,260),(165,282),(200,305),(300,305),(400,280),(500,240),(440,225),(380,212),(348,195),(345,170),(365,145),(410,118)],0)   # C counter
stroke([(692,48),(600,130),(540,185),(500,240),(460,300),(425,370),(398,446)],22,52)              # I left slit
stroke([(570,192),(670,165),(775,146)],28,22)                                                   # I crossbar
stroke([(935,30),(850,90),(780,150),(725,250),(675,350),(628,446)],24,48)                       # I right slit
poly([(903,444),(912,380),(932,322),(962,292),(995,292),(1008,322),(1005,380),(995,444)],0)     # A arch
poly([(905,262),(1000,200),(1090,140),(1100,95),(1200,82),(1328,48),(1232,98),(1135,122),(1112,150),(1012,215)],0)  # A lightning
poly([(1145,446),(1205,195),(1226,212),(1247,300),(1254,446)],0)                                # A/O gap
ell=[(1502+152*math.cos(t)*math.cos(-0.478)-72*math.sin(t)*math.sin(-0.478),212+152*math.cos(t)*math.sin(-0.478)+72*math.sin(t)*math.cos(-0.478)) for t in np.linspace(0,2*math.pi,48,endpoint=False)]
poly(ell,0)                                                                                     # O counter
cm=cm.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(5)).point(lambda v: 0 if v<105 else 255 if v>150 else int((v-105)*255/45))
def silver(size):
    w,h=size; a=226+lowfreq(h,w,40,9)+lowfreq(h,w,8,2.5)
    return Image.fromarray(np.clip(np.stack([a*0.985,a*0.985,a*1.01],-1),0,255).astype('uint8'))
img.paste(silver(cm.size),(0,0),cm); rough.paste(Image.new('L',cm.size,46),(0,0),cm); metal.paste(Image.new('L',cm.size,255),(0,0),cm)
def box(X0,X1,Y0,Y1): return int(FX+U(Y1)),int(FX+U(Y0)),int(ROW(X0)),int(ROW(X1))   # -> u0,u1,r0,r1 (absolute u)
def vbox(mask,X0,X1,Y0,Y1,fill,**k):
    u0,u1,r0,r1=box(X0,X1,Y0,Y1); place_vertical(mask,u0-FX,u1-FX,r0,r1,fill,**k)
# ---------------- side texts (boxes measured on the photo)
wide=lambda t,s: text_mask(t,font('Inter-Black.otf',s))
vbox(wide('GOÛT ABRICOT',160),722,1610,598,686,MAG)
vbox(wide('FRAMBOISE',160),944,1610,690,737,MAG)
vbox(text_mask('& caféine',mono(90),track=22),346,665,672,705,MAG)
vbox(text_mask('guarana',mono(90),track=22),405,665,707,737,MAG)
vbox(text_mask('faible en',mono(90),track=22),1735,1998,672,705,MAG)
vbox(text_mask('calories',mono(90),track=22),1760,1998,707,737,MAG)
en=text_mask('ENERGY',font('Inter-BlackItalic.otf',300))
en=en.transform((en.width+60,en.height),Image.AFFINE,(1,0.18,-0.18*en.height,0,1,0),Image.BICUBIC); en=en.crop(en.getbbox())
u0,u1,r0,r1=box(1858,2013,52,556); place_h(en,u0-FX,u1-FX+40,r0,r1,MAG,rgh=85,mtl=180)
u0,u1,r0,r1=box(2036,2074,150,431); place_h(text_mask('250ml / Zero Bullshit',font('Inter-Regular.otf',120)),u0-FX,u1-FX,r0,r1,WHITE,rgh=120,mtl=60)
m=Image.new('L',(150,140),0); dm=ImageDraw.Draw(m)
dm.ellipse((20,50,110,120),fill=255); dm.ellipse((70,15,125,65),fill=255); dm.polygon([(120,35),(148,45),(118,52)],fill=255)
dm.polygon([(25,80),(0,40),(55,70)],fill=255); dm.ellipse((95,30,103,38),fill=0)
u0,u1,r0,r1=box(132,267,653,727); fill_mask(m.rotate(-90,expand=True).resize((u1-u0,r1-r0)),WHITE,u0,r0,120,60)
lg=text_mask('INGRÉDIENTS : EAU GAZÉIFIÉE, SUCRE DE CANNE, ARÔMES NATURELS, CAFÉINE, EXTRAIT DE GUARANA, STEVIA. ',font('Inter-Medium.otf',60))
for Yc in (752,772): vbox(lg,60,2180,Yc,Yc+14,LEGAL,rgh=90,mtl=200)
# ---------------- back side (u ~ 0.08-0.4)
d=ImageDraw.Draw(img); BX=230; fb=font('Inter-BlackItalic.otf',118); fst=font('Inter-Medium.otf',50)
yy=140
for s_ in ['RECETTE','OPTIMALE,','ENERGY DRINK','PARFAITE.']: d.text((BX,yy),s_,font=fb,fill=MAG);yy+=118
yy+=40
for a,b in [('MOINS DE SUCRES','11G DE SUCRES'),('ARÔMES NATURELS','ARÔMES ARTIFICIELS'),('CAFÉINE ISSUE DE GRAINS DE CAFÉ','CAFÉINE ARTIFICIELLE'),('STEVIA','ASPARTAME SUCRALOSE')]:
    d.text((BX,yy),a,font=font('Inter-Black.otf',70),fill=MAG)
    d.text((BX,yy+86),b,font=fst,fill=WHITE);w=d.textlength(b,font=fst);d.line((BX,yy+116,BX+w,yy+116),fill=WHITE,width=5);yy+=200
d.text((BX,yy+20),'EMBOUTEILLÉ',font=fb,fill=MAG);d.text((BX,yy+138),'EN FRANCE',font=fb,fill=MAG)
d.rectangle((BX+880,H-600,BX+1060,H-150),fill=(245,245,250))
for k in range(38):
    xx=BX+895+k*4.1
    if (k*7)%5<3: d.rectangle((xx,H-580,xx+2.5,H-200),fill=(20,20,30))
img=img.filter(ImageFilter.GaussianBlur(0.5))
img.save('label.png'); rough.save('label_rough.png'); metal.save('label_metal.png')
img.crop((FX-750,0,W,H)).save('label_front.png')
print('ok',img.size,'mono' if jb else 'no-mono')
