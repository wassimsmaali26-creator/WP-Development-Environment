import subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;END=45;N=int(SR*END);tt=np.arange(N)/SR
def load(p,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def lu(x):
    r=subprocess.run(['ffmpeg','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
flt=lambda x,f,k,n=2:sosfilt(butter(n,f,k,fs=SR,output='sos'),x,axis=0)
R={};real=lambda n:R.setdefault(n,load(f'../sfx/real/{n}.ogg'))
X=np.zeros((N+SR*12,2));G=np.zeros((N+SR*12,2));used=set();BRUT=0
MT=lambda t:t if BRUT or t<17 else t+8
# place l'extrait [a,b] du son n pour que son pic tombe pile sur t ; niveau = crete en dB
def hit(t,n,db,a=0,b=None,rate=1.,pre=None,fo=.05,hp=None,lp=None):
    t=MT(t);x=real(n)[int(a*SR):int(b*SR) if b else None].copy()
    if rate!=1:i=np.arange(0,len(x)-1,rate);x=np.stack([np.interp(i,np.arange(len(x)),x[:,k]) for k in(0,1)],1)
    pk=int(np.abs(x).max(1).argmax());
    if pre is not None:s0=max(0,pk-int(pre*SR));x=x[s0:];pk-=s0
    x*=10**(db/20)/np.abs(x).max();k=min(len(x),int(fo*SR));x[-k:]*=np.linspace(1,0,k)[:,None];q=min(96,len(x));x[:q]*=np.linspace(0,1,q)[:,None]
    if hp:x=flt(x,hp,'high')
    if lp:x=flt(x,lp,'low')
    s=int(t*SR)-pk
    if s<0:x=x[-s:];s=0
    X[s:s+len(x)]+=x[:len(X)-s];used.add(n)
def bed(n,a,env,db):
    x=real(n)[int(a*SR):]
    if len(x)<N:x=np.concatenate([x]*(N//len(x)+1))
    x=x[:N]/np.sqrt((x**2).mean());X[:N]+=x*10**(db/20)*np.interp(tt,[MT(p) for p,_ in env],[v for _,v in env])[:,None];used.add(n)
C=lambda c:np.interp(c,[5.05,7.4,8.2,10.2,11,12.4,14.4],[24,26,27,28.5,29.2,30.4,33])
# ---------- whooshs doux : banque CC0 (sfx-kit, editin). Pic cale sur le vrai mouvement mesure, passage gauche/droite suivi
import os
from scipy.signal import fftconvolve
BQ=os.path.expanduser('~/.cache/banque-sons/');KIT=BQ+'sfx-kit/sounds/';ED=BQ+'editin/sounds/whooshes/'
POP='pops/pop-medium-in'
SF={'lent':KIT+'whooshes/whoosh-slow-soft.wav','moyen':KIT+'whooshes/whoosh-medium-soft.wav','court':KIT+'whooshes/whoosh-fast-soft.wav','frole':KIT+'swishes-and-zips/swish-soft.wav','souffle':ED+'whoosh-breathy.wav','clair':ED+'whoosh-bright-space.wav','grave':ED+'whoosh-transition.wav','rond':ED+'whoosh-wet-transition.wav','monte':KIT+'reverse-whooshes/reverse-whoosh-long-soft.wav','monte2':KIT+'reverse-whooshes/reverse-whoosh-medium-soft.wav'}
W=np.zeros((N+SR*12,2));EV=[]
# version moderee : seulement le vol et les grands mouvements
GARDE={1.04,1.10,3.52,3.60,4.52,4.60,4.84,4.87,5.22,5.25,6.50,7.06,7.69,7.85,9.0,9.31,11.06,12.57,15.44,17.15,21.15,23.10,25.15,29.15,31.44,31.46,32.73,33.5,34.04}
def doux(t,n,db,p0=0.,p1=0.,rate=1.,lp=6500,tp=.5,large=0.,ok=0):
    if not ok and round(t,2) not in GARDE:return
    if 3<t<8.6:db-=5.5
    t=MT(t)
    x=R.setdefault('s_'+n,load(SF[n]));mid=x.mean(1);sd=(x[:,0]-x[:,1])/2
    if rate!=1:i=np.arange(0,len(mid)-1,rate);mid=np.interp(i,np.arange(len(mid)),mid);sd=np.interp(i,np.arange(len(sd)),sd)
    e=np.sqrt(np.convolve(mid**2,np.ones(2400)/2400,'same'));pk=int(e.argmax());g=10**(db/20)/e[pk];mid,sd=mid*g,sd*g
    u=(np.arange(len(mid))-pk)/SR;k=np.exp(-(u/.16)**2);mid=flt(mid,1400,'low')*(1-k)+flt(mid,lp,'low')*k  # s'eclaircit en passant pres de nous
    q=np.clip(u/(tp*.5)+.5,0,1);q=q*q*(3-2*q);p=p0+(p1-p0)*q;a=(p+1)*np.pi/4;y=np.stack([np.cos(a)*mid+(.5+large)*sd,np.sin(a)*mid-(.5+large)*sd],1)*1.2
    f=min(len(y)//2,480);y[:f]*=np.linspace(0,1,f)[:,None];y[-f:]*=np.linspace(1,0,f)[:,None]
    s=int(t*SR)-pk
    if s<0:y=y[-s:];s=0
    W[s:s+len(y)]+=y[:len(W)-s];EV.append((t,n))

# ================= VERSION « QUI VIBRE » =================
S2='/tmp/claude-0/s/569028874983/scratchpad/son2/';KT=KIT
FS=lambda k:R.setdefault('f'+str(k),load(S2+f'fs/{k}.ogg'))
def src(n):
    if isinstance(n,int):used.add(f'freesound:{n}');return FS(n)
    if '/' in n:used.add('kit:'+n);return R.setdefault('k'+n,load(KT+n+'.wav'))
    used.add(n);return real(n)
# pose : debut du son a l'instant T (film) ; niveau en dB RMS des 100 ms les plus forts ; pan ; bus X (impacts) ou G (matieres)
def pose(T,n,db,a=0,b=None,rate=1.,fi=.004,fo=.08,pan=0,hp=None,lp=None,bus=None,pic=False):
    x=src(n)[int(a*SR):int(b*SR) if b else None].copy()
    if rate!=1:i=np.arange(0,len(x)-1,rate);x=np.stack([np.interp(i,np.arange(len(x)),x[:,k]) for k in(0,1)],1)
    if hp:x=flt(x,hp,'high')
    if lp:x=flt(x,lp,'low')
    e=np.sqrt(np.convolve((x**2).mean(1),np.ones(4800)/4800,'same'));x*=10**(db/20)/(e.max()+1e-9)
    k=max(2,min(len(x)//2,int(fi*SR)));x[:k]*=np.linspace(0,1,k)[:,None];k=max(2,min(len(x)//2,int(fo*SR)));x[-k:]*=(np.linspace(1,0,k)**1.5)[:,None]
    g=np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.414;x*=g
    s=int(T*SR)-(int(np.abs(x).max(1).argmax()) if pic else 0)
    if s<0:x=x[-s:];s=0
    q=G if bus is None else bus;q[s:s+len(x)]+=x[:len(q)-s]
FOOD={}
# --- 0 a 1 s : le steak gresille tout pres (accroche), aspiration, puis tout s'ouvre
siz=723879
pose(0,siz,-21,a=23.5,b=24.62,fi=.01,fo=.10,hp=180,pan=-.85);pose(0,siz,-21,a=26.1,b=27.22,fi=.01,fo=.10,hp=180,pan=.85)
pose(1.0,'reverse-whooshes/reverse-whoosh-medium-soft',-21,pic=True,lp=7000)
pose(1.0,710368,-6,b=1.5,fo=.8,pic=True,bus=X);pose(1.0,'boom',-10,b=1.2,fo=.8,pic=True,bus=X)
pose(1.02,453389,-14,a=5.745,b=6.55,fo=.25);pose(1.10,382042,-17,a=.918,b=2.3,fo=.5,pan=.35);hit(1.05,'splash',-15,b=.9)
doux(1.04,'lent',-19,-.1,-.8);doux(1.10,'clair',-21,.1,.8)
# --- le vol : chaque aliment a son vrai son quand on le frole
bed('duct',4,[(2.7,0),(3.4,1),(4.6,1.2),(5.4,.8),(7.6,.8),(8.6,1.2),(9,0)],-31)
doux(3.52,'souffle',-21,0,0,rate=.95);doux(3.60,'grave',-22,0,0,rate=1.1)
pose(3.98,271666,-18,a=.025,b=.8,fo=.25,pan=-.55);pose(4.16,684877,-19,a=5.85,b=6.5,fo=.25,pan=.5)          # tomates : juteux
doux(4.52,'lent',-19,-.2,-1,rate=1.05,tp=.4);doux(4.60,'clair',-20,.2,1,rate=1.05,tp=.4)
pose(4.86,339052,-16,a=.486,b=1.3,fo=.3);doux(4.84,'rond',-19,0,0,rate=1.15,large=.5)                       # oignon : craquant
doux(5.36,'court',-12,-1,1,rate=1.,tp=.35,ok=1);doux(5.25,'grave',-20,-.6,.6,rate=1.25)
pose(5.72,412531,-16,a=.161,b=1.1,fo=.35,pan=-.35);pose(6.55,382042,-19,a=4.212,b=5.8,fo=.6,pan=.4)          # salade : croquant
doux(7.06,'lent',-19,-1,1,rate=1.05,tp=.45);doux(7.69,'souffle',-20,.4,-.2,rate=1.05);doux(7.85,'grave',-21,0,0,rate=.95)
hit(4.55,'bass',-15,b=2,fo=1)
# --- revelation : silence, puis tout tombe
pose(9.0,'reverse-whooshes/reverse-whoosh-medium-soft',-19,pic=True)
pose(9.0,751345,-6,b=2.2,fo=1.3,pic=True,bus=X);pose(9.0,476286,-11,a=5.6,b=7.4,fo=1,pic=True,lp=160,bus=X)
hit(10.0,'bass',-13,b=1.2,rate=1.1,fo=.6)
# --- le curseur : tension qui monte jusqu'a « Aucun »
doux(11.06,'moyen',-25.5,-.7,.3);hit(11.5,'mpop',-17);hit(12,'mpop',-17,rate=1.12)
for t,a,b in((12.57,.6,-.6),):doux(t,'moyen',-28,a,b,rate=1.1,tp=.3)
for k in range(5):pose(11.0+k*.5+(0 if k<4 else 0),451948,-19+k*1.2,a=1.0,b=1.45,fo=.15,lp=300,bus=X)                # coeur
pose(13.98,'risers-and-fallers/riser-2s-strong',-17,pic=True,b=None,hp=120)
pose(14.0,749466,-5,b=1.25,fo=.75,pic=True,bus=X);pose(14.0,710368,-6,b=1.35,fo=.7,pic=True,bus=X)
# --- on sort de l'ecran
hit(15.44,'whoosh15',-11,a=1.4,b=4,pre=.7,fo=1);hit(15.85,'bass',-12,b=2,fo=1);doux(15.44,'lent',-17,0,0)
# --- les 4 etapes : clic, note sourde (a eviter), note claire + vrai son de la matiere (a faire)
BRUT=1
for i in range(4):
    T0=17+4*i;hit(T0,'uiclick',-14);doux(T0+.13,'moyen',-16,(-.5,.5)[i%2],(.5,-.5)[i%2],rate=1.1,ok=1)
    pose(T0+.625,'impacts/impact-medium-firm',(-14,-7,-13,-7)[i],fo=.2,lp=(1400,3500,1400,3500)[i],pic=True);pose(T0+1.79,POP,-15,fo=.1,pic=True);pose(T0+1.79,'impacts/impact-light-firm',-17,fo=.1,pic=True)
    doux(T0+1.88,'court',-19,-.25,.25,rate=1.05,ok=1)                  # la camera glisse sur « a faire »
BRUT=0
pose(18.80,453389,-22,a=.638,b=1.6,fo=.4,hp=250)                      # forme : une vraie croute
pose(21.64,684877,-24,a=9.427,b=9.8,fo=.12)                           # chocolat : mou
pose(22.80,587177,-22,a=10.9,b=13.4,fi=.03,fo=.9,hp=220,pan=-.8);pose(22.80,587177,-22,a=1.9,b=4.4,fi=.03,fo=.9,hp=220,pan=.8)              # steak : ca grille
pose(25.62,718594,-16,a=.52,b=1.4,fo=.3)                              # flash de face
pose(26.79,188194,-15,a=20.575,b=21.3,fo=.3)                          # projecteur de cote
pose(29.62,'mechanical/mechanical-shutter-light',-18,fo=.1);pose(30.79,'mechanical/mechanical-shutter-heavy',-16,fo=.2)
# --- a vous : un vrai son par produit, pile sur l'image
doux(25.15,'moyen',-16,.3,-.3)
hit(25.5,'mpop',-18)
pose(34.05,734602,-14,a=.249,b=.78,fo=.12);pose(34.55,88502,-15,a=5.679,b=6.12,fo=.08,pan=-.2);pose(35.05,380414,-16,a=0,b=.62,fo=.25,rate=1.5,pan=.2)
pose(35.55,181784,-15,a=1.809,b=2.45,rate=1.35,fo=.06,pan=-.15);pose(36.05,'mechanical/mechanical-latch-light',-16,fo=.1,pan=.15);pose(36.5,60814,-10,b=.42,fo=.12,bus=X)
for k in range(6):pose(34+k*.5,'impacts/impact-light-firm',-20+k*.7,fo=.12)
pose(36.98,'risers-and-fallers/riser-2s-strong',-16,pic=True,hp=120)
# --- le steak tombe dans la poele : le plus gros moment
pose(37.0,710368,-5,b=1.5,fo=.8,pic=True,bus=X);hit(29,'slam',-7,a=.6,b=5.5,pre=.4,fo=1.8);hit(29.35,'hob',-10,a=1.2,b=3.5,pre=.35,fo=1)
pose(37.06,587177,-16,a=10.75,b=13.75,fi=.02,fo=1.2,hp=160,pan=-.85);pose(37.06,587177,-16,a=1.55,b=4.55,fi=.02,fo=1.2,hp=160,pan=.85);pose(37.5,siz,-19,a=8.2,b=11.4,fi=.4,fo=1.2,hp=160,pan=-.5);pose(37.5,siz,-19,a=28,b=31.2,fi=.4,fo=1.2,hp=160,pan=.5)
# --- couloir de lumiere, ecran blanc, nom
pose(39.5,188194,-9,a=20.575,b=21.3,fo=.3);pose(39.5,749466,-9,b=1.2,fo=.7,pic=True,bus=X);bed('neon',.5,[(31.4,0),(31.6,1),(33.1,1),(33.4,0)],-33)
doux(31.44,'lent',-16.5,1,-1,rate=1.15,tp=.4);doux(32.73,'souffle',-19,0,0,rate=1.1)
bed('duct',4,[(31.5,0),(32.3,1),(33.2,1.5),(33.5,0)],-29);hit(33.45,'whoosh15',-9,a=1.4,b=4.2,pre=1.5,fo=1)
pose(41.5,751345,-9,b=3.6,fo=2,pic=True,bus=X);pose(41.5,476286,-13,a=5.6,b=7.4,fo=1,pic=True,lp=160,bus=X)
hit(35.5,'bass',-17,b=1,fo=.6)
pose(43.7,siz,-25,a=22.2,b=23.5,fi=1.0,fo=.01,hp=180,pan=-.85);pose(43.7,siz,-25,a=24.8,b=26.1,fi=1.0,fo=.01,hp=180,pan=.85)                 # la fin rejoint le debut : boucle parfaite sur TikTok
# petite piece douce autour des whooshs
n_=int(.9*SR);ir=np.random.default_rng(5).standard_normal((n_,2))*np.exp(-np.arange(n_)/(.16*SR))[:,None];ir=flt(ir,3000,'low');ir/=np.sqrt((ir**2).sum(0))
W=W[:N];W=W+.22*np.stack([fftconvolve(W[:,k],ir[:,k])[:N] for k in(0,1)],1);W=flt(W,70,'high');X=X[:N];G=G[:N]
# ================= MUSIQUE : Sense (Diego Nava), 120 bpm pile, rien d'etire =================
m=load(S2+'mus/492.mp3');O0=.0145;Y=np.zeros((N,2))
def put(t0,t1,s0,g=0,fo=.012,fi=.006,hp=None,lp=None):
    x=m[int((s0+O0)*SR):int((s0+O0+t1-t0)*SR)].copy()
    if hp:x=flt(x,hp,'high')
    if lp:x=flt(x,lp,'low')
    k=int(fi*SR);x[:k]*=np.linspace(0,1,k)[:,None];k=int(fo*SR);x[-k:]*=np.linspace(1,0,k)[:,None];s=int(t0*SR);x=x[:N-s];Y[s:s+len(x)]+=x*10**(g/20)
put(0,.93,15,-4)                    # l'attente
put(1,8.90,16,0)                    # DROP 1 : le burger explose
put(9.0,13,64,1.5)                  # plus de basse : on doute
put(13,13.90,35,1)                  # roulement
put(15,16.97,70,0)                  # la musique revient par le haut
put(17,33,72,-2)                    # DROP 2 : on explique, la basse reste
put(33,35,32,0);put(35,36.90,34,1)  # cassure puis roulement
put(37,41,36,.8)                    # DROP 3 : le steak
put(41,41.42,32,-2)
put(41.52,45,0,1,fo=1.6)            # la melodie seule sur le nom
# la basse descend a 37 Hz : un telephone ne la sort pas. On ajoute ses harmoniques (80 a 400 Hz)
lo=flt(m*0+m,110,'low',4);import scipy.signal as sg
L=sosfilt(butter(4,115,'low',fs=SR,output='sos'),Y,axis=0);Hh=Y-L
u=L.mean(1);pk=np.percentile(np.abs(u[np.abs(u)>1e-3]),97);sat=np.tanh(2.6*u/pk)+.35*np.abs(np.tanh(1.8*u/pk));sat=sosfilt(butter(3,[85,420],'band',fs=SR,output='sos'),sat)
rl=np.sqrt((u[u!=0]**2).mean());sat*=rl/np.sqrt((sat[sat!=0]**2).mean())*10**(float(os.environ.get('HARM','-9.5'))/20)
# ================= VOIX =================
v=load('vo7.wav');v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];v=flt(v,95,'high');v=v+.25*flt(v,4000,'high')
rv=np.random.default_rng(1).standard_normal((int(.35*SR),2))*np.exp(-np.arange(int(.35*SR))/(.07*SR))[:,None];w=np.stack([fftconvolve(v[:,k],rv[:,k])[:N] for k in(0,1)],1);v=v+w*.10*np.abs(v).max()/np.abs(w).max()*2
e=np.convolve(np.abs(v[:,0]),np.ones(2400)/2400,'same');on=(e>.012).astype(float)
k_=np.hanning(int(.22*SR));on=np.clip(np.convolve(on,k_/k_.sum(),'same')*1.35,0,1)[:,None]
v*=10**((-16-lu(v))/20)
MU=10**((float(os.environ.get('MUS','-13.5'))-lu(Y))/20);L*=MU*.86;Hh*=MU;
mi,si=(Hh[:,0]+Hh[:,1])/2,(Hh[:,0]-Hh[:,1])/2;hs=flt(mi,350,'high');d_=int(.011*SR);si=si*1.9+.42*np.concatenate([np.zeros(d_),hs[:-d_]])*np.ones(len(si));Hh=np.stack([mi+si,mi-si],1);sat=sat[:,None]*MU
duck=lambda d:10**(-d*on/20)
Y=Hh*duck(6.5)+L*duck(1.5)+sat*duck(4)
X=X*10**(-4.5/20)*duck(2.5);G=G*duck(3);W=W*10**(1/20)*duck(5)
fb=butter(3,[300,4000],'band',fs=SR,output='sos');vb=sosfilt(fb,v.mean(1));rb=sosfilt(fb,(Y+X+W+G).mean(1));dB=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9);cr=np.zeros(N)
import json
for n_,a_,b_ in json.load(open('voix2/L.json')):
    i,j=int(a_*SR),int((b_-.1)*SR);g_=dB(vb[i:j])-dB(rb[i:j]);c_=min(10,max(0,7.5-g_))
    if c_>.3:cr[max(0,i-2400):j]=np.maximum(cr[max(0,i-2400):j],c_)
    print(n_,'ecart',round(g_,1),'->',round(g_+c_,1),end=' | ')
print();k_=np.hanning(4800);cr=np.convolve(cr,k_/k_.sum(),'same');gd=10**(-cr/20)[:,None]
hb=lambda q:q-sosfilt(butter(2,130,'low',fs=SR,output='sos'),q,axis=0)
# le creux ne touche pas la basse : elle continue de vibrer sous la voix
def creux(q):b_=sosfilt(butter(2,130,'low',fs=SR,output='sos'),q,axis=0);return b_+(q-b_)*gd
Y,X,W,G=creux(Y),creux(X),creux(W),creux(G)
# ---- relief : calme / explosion. Gains par passage (dB) sur tout sauf la voix, puis un vrai trou juste avant chaque impact
AU=[(0,-2),(.9,1),(.99,4.5),(3.2,3),(3.6,.5),(8.9,.5),(8.99,1),(9.7,0),(10.4,-5),(12.6,-5),(13.9,0),(13.99,2),(14.6,-3),(15.2,-1.5),(16.9,-1),(17,.5),(18,-1.5),(32.8,-1.5),(33.1,-4),(34,-1.5),(36.9,1),(37,4.5),(40.9,3),(41.45,1),(41.5,1),(42.6,-2.5),(45,-3)]
ga=10**(np.interp(tt,[a for a,_ in AU],[b for _,b in AU])/20)
for t_ in(1.0,9.0,14.0,37.0,39.5,41.5):
    ga*=1-np.interp(tt,[t_-.115,t_-.085,t_-.008,t_-.002],[0,1,1,0])
ga=ga[:,None];Y,X,W,G=Y*ga,X*ga,W*ga,G*ga
gv=10**(np.interp(tt,[0,9.3,10.4,14,14.2,15,45],[0,0,-1.5,-1.5,0,0,0])/20)[:,None];v=v*gv
np.savez('bus12.npz',v=v.astype(np.float32),Y=Y.astype(np.float32),X=X.astype(np.float32),W=W.astype(np.float32),G=G.astype(np.float32))
y=v+Y+X+W+G;y=flt(y,26,'high');import soundfile as sf;sf.write('brut12.wav',y/max(1,np.abs(y).max()/.98),SR,subtype='FLOAT')
print('niveaux LUFS',{n:round(lu(q),1) for n,q in(('voix',v),('musique',Y),('impacts',X),('matieres',G),('whooshs',W))});print(sorted(used))
