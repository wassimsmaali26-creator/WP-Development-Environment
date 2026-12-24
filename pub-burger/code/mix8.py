import subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;END=37;N=int(SR*END);tt=np.arange(N)/SR
def load(p,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def lu(x):
    r=subprocess.run(['ffmpeg','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode();return float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
flt=lambda x,f,k,n=2:sosfilt(butter(n,f,k,fs=SR,output='sos'),x,axis=0)
R={};real=lambda n:R.setdefault(n,load(f'../sfx/real/{n}.ogg'))
X=np.zeros((N+SR*12,2));used=set()
# place l'extrait [a,b] du son n pour que son pic tombe pile sur t ; niveau = crete en dB
def hit(t,n,db,a=0,b=None,rate=1.,pre=None,fo=.05,hp=None,lp=None):
    x=real(n)[int(a*SR):int(b*SR) if b else None].copy()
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
    x=x[:N]/np.sqrt((x**2).mean());X[:N]+=x*10**(db/20)*np.interp(tt,[p for p,_ in env],[v for _,v in env])[:,None];used.add(n)
C=lambda c:np.interp(c,[5.05,7.4,8.2,10.2,11,12.4,14.4],[24,26,27,28.5,29.2,30.4,33])
# ---------- whooshs doux : banque CC0 (sfx-kit, editin). Pic cale sur le vrai mouvement mesure, passage gauche/droite suivi
import os
from scipy.signal import fftconvolve
BQ=os.path.expanduser('~/.cache/banque-sons/');KIT=BQ+'sfx-kit/sounds/';ED=BQ+'editin/sounds/whooshes/'
SF={'lent':KIT+'whooshes/whoosh-slow-soft.wav','moyen':KIT+'whooshes/whoosh-medium-soft.wav','court':KIT+'whooshes/whoosh-fast-soft.wav','frole':KIT+'swishes-and-zips/swish-soft.wav','souffle':ED+'whoosh-breathy.wav','clair':ED+'whoosh-bright-space.wav','grave':ED+'whoosh-transition.wav','rond':ED+'whoosh-wet-transition.wav','monte':KIT+'reverse-whooshes/reverse-whoosh-long-soft.wav','monte2':KIT+'reverse-whooshes/reverse-whoosh-medium-soft.wav'}
W=np.zeros((N+SR*12,2));EV=[]
# version moderee : seulement le vol et les grands mouvements
GARDE={1.04,1.10,3.52,3.60,4.52,4.60,4.84,4.87,5.22,5.25,6.50,7.06,7.69,7.85,9.0,9.31,11.06,12.57,15.44,17.15,21.15,23.10,25.15,29.15,31.44,31.46,32.73,33.5,34.04}
def doux(t,n,db,p0=0.,p1=0.,rate=1.,lp=6500,tp=.5,large=0.,ok=0):
    if not ok and round(t,2) not in GARDE:return
    if 3<t<8.6:db-=5.5
    x=R.setdefault('s_'+n,load(SF[n]));mid=x.mean(1);sd=(x[:,0]-x[:,1])/2
    if rate!=1:i=np.arange(0,len(mid)-1,rate);mid=np.interp(i,np.arange(len(mid)),mid);sd=np.interp(i,np.arange(len(sd)),sd)
    e=np.sqrt(np.convolve(mid**2,np.ones(2400)/2400,'same'));pk=int(e.argmax());g=10**(db/20)/e[pk];mid,sd=mid*g,sd*g
    u=(np.arange(len(mid))-pk)/SR;k=np.exp(-(u/.16)**2);mid=flt(mid,1400,'low')*(1-k)+flt(mid,lp,'low')*k  # s'eclaircit en passant pres de nous
    q=np.clip(u/(tp*.5)+.5,0,1);q=q*q*(3-2*q);p=p0+(p1-p0)*q;a=(p+1)*np.pi/4;y=np.stack([np.cos(a)*mid+(.5+large)*sd,np.sin(a)*mid-(.5+large)*sd],1)*1.2
    f=min(len(y)//2,480);y[:f]*=np.linspace(0,1,f)[:,None];y[-f:]*=np.linspace(1,0,f)[:,None]
    s=int(t*SR)-pk
    if s<0:y=y[-s:];s=0
    W[s:s+len(y)]+=y[:len(W)-s];EV.append((t,n))
# ouverture du burger
hit(1.0,'swoosh',-11);hit(1.02,'boom',-3,b=3.0,fo=1);hit(1.05,'splash',-11,b=.9);hit(1.1,'bass',-9,b=3,fo=1.5)
doux(1.04,'lent',-19,-.1,-.8);doux(1.10,'clair',-21,.1,.8);doux(1.95,'souffle',-25,.3,-.3,rate=.9)
# --- le vol : on avance, tomates, anneau, demi-tour, salade, oignons, retour
bed('duct',4,[(2.7,0),(3.4,1),(4.6,1.2),(5.4,.8),(7.6,.8),(8.6,1.2),(9,0)],-28)
hit(4.55,'bass',-13,b=2,fo=1);hit(4.85,'boom',-13,b=1.6,rate=1.2,fo=.8);hit(4.2,'splash',-18,b=.9);hit(7.15,'splash',-20,b=.9,rate=1.2)
doux(3.52,'souffle',-20,0,0,rate=.95);doux(3.60,'grave',-21,0,0,rate=1.1)
doux(4.04,'moyen',-20,-.2,-.9);doux(4.27,'court',-24,0,.3)
doux(4.52,'lent',-18,-.2,-1,rate=1.05,tp=.4);doux(4.60,'clair',-19,.2,1,rate=1.05,tp=.4)
doux(4.84,'rond',-18.5,0,0,rate=1.15,large=.5);doux(4.84,'moyen',-19,-1,-.6,rate=.9);doux(4.87,'moyen',-19,1,.6,rate=.95)
doux(5.22,'lent',-16,-1,1,rate=1.1,tp=.55);doux(5.25,'grave',-19,-.6,.6,rate=1.25)
doux(6.14,'moyen',-19,-.8,.8,rate=.88,tp=.6);doux(6.50,'souffle',-18,-.3,.4,rate=.95,tp=1.);doux(6.83,'moyen',-18,-.9,.9,rate=1.)
doux(7.06,'lent',-18,-1,1,rate=1.05,tp=.45);doux(7.14,'clair',-20,-.5,.7,rate=1.1)
doux(7.69,'souffle',-19,.4,-.2,rate=1.05);doux(7.85,'grave',-20,0,0,rate=.95);doux(9.0,'monte',-20,0,0)
# --- tout est en 3D
hit(9.0,'impact',-9,a=1.0,b=4,pre=.05,fo=1.5);hit(9.0,'boom',-7,b=2,fo=1);hit(9.5,'mpop',-12);hit(10.0,'boom',-9,b=1.2,rate=1.25,fo=.6)
doux(9.31,'lent',-21,0,0);doux(9.36,'grave',-23,0,0,rate=1.2);doux(10.02,'court',-22,-.3,.3)
# --- le curseur avant / apres : le son suit son sens
doux(11.06,'moyen',-25.5,-.7,.3);hit(11.5,'mpop',-11);hit(12,'mpop',-11,rate=1.12)
for t,a,b in((12.04,-.2,.5),(12.57,.6,-.6),(13.08,-.6,.4),(13.58,.4,-.1)):doux(t,'moyen' if t!=13.08 else 'court',{12.57:-30,13.08:-15.5}.get(t,-18.5),a,b,rate=1.1,tp=.3)
hit(14,'hit1',-4,a=.9,b=3.5,pre=.5,fo=1);hit(14,'boom',-5,b=2,fo=1);doux(14.1,'moyen',-19,.2,-.8)
# --- on sort de l'ecran, puis les etapes Blender
hit(15.44,'whoosh15',-10,a=1.4,b=4,pre=.7,fo=1);hit(15.85,'bass',-11,b=2,fo=1);doux(15.44,'lent',-16,0,0);doux(15.5,'clair',-20,-.6,.6);doux(16.4,'court',-24)
for k in range(12):hit(17+k*.5,'uiclick' if k%4 else 'key',-9 if k%4 else -6,rate=1+.03*(k%4));
for t in(17,19,21,23):hit(t+.03,'boom',-16,b=.8,rate=1.5,fo=.4)
for t,n,a,b,d in((17.15,'lent',-.6,.6,-17),(19.10,'moyen',-.4,.4,-19),(21.15,'lent',.7,-.7,-17),(23.10,'lent',-.8,.8,-16.5)):doux(t,n,d,a,b,rate=1.1)
doux(18.0,'court',-23,.3,-.3);doux(20.0,'frole',-21,-.3,.3);doux(22.0,'court',-19,-.4,.3);doux(23.65,'moyen',-20,.5,-.5);doux(24.40,'moyen',-18,-.5,.6)
doux(25.15,'lent',-16.5,.3,-.3);doux(25.2,'grave',-20,0,0,rate=1.2);hit(25.5,'mpop',-10);doux(26.17,'moyen',-18,-.4,.4)
for k in range(6):
    hit(26+k*.5,'shutter',-9,a=0,b=.35,rate=1+.03*k)
    if k:doux(26.1+k*.5,('moyen','court')[k%2],(-18.5,-16)[k%2],(-.8,.8)[k%2],(.8,-.8)[k%2],rate=1.+.04*k,tp=.3)
# --- les exemples : la carte sort de l'ecran, se transforme, trois lampes, camera
for i,t in enumerate((17.68,19.68,21.68,23.68)):
    hit(t+.10,'mpop',-12,rate=.82+.07*i);doux(t+.06,'moyen',-21,(-.5,.5)[i%2],0,rate=1.1,ok=1)
for t in(18.14,20.14):doux(t,'court',-20.5,-.2,.2,rate=.9,ok=1)
for k,t in enumerate((22.0,22.25,22.5)):hit(t,'click',-9,rate=.9+.1*k);hit(t+.01,'bass',-15+k,b=.5,rate=1.2+.15*k,fo=.3)
doux(24.3,'souffle',-21,-.6,.6,rate=1.1,ok=1)
# --- le steak, le couloir de lumiere, l'ecran blanc
doux(29.0,'monte2',-20);hit(29,'slam',-5,a=.6,b=5.5,pre=1.9,fo=1.8);hit(29.35,'hob',-7,a=1.2,b=3.5,pre=.35,fo=1);doux(29.15,'lent',-16.5,.3,-.3);doux(30.02,'court',-18.5,-.2,.3);doux(30.5,'souffle',-23,.3,-.3)
bed('steak2',.4,[(28.9,0),(29.4,.7),(30.2,1),(31.2,1),(32.1,0)],-21);bed('steak',3,[(29.2,0),(29.8,1),(31.3,1),(32,0)],-26)
doux(31.44,'lent',-15.5,1,-1,rate=1.15,tp=.4);doux(31.46,'grave',-19,.5,-.5,rate=1.3);doux(32.25,'moyen',-17.5,.8,-.8);doux(32.73,'souffle',-18,0,0,rate=1.1)
bed('duct',4,[(31.5,0),(32.3,1),(33.2,1.5),(33.5,0)],-27);hit(33.45,'whoosh15',-7,a=1.4,b=4.2,pre=1.5,fo=1);doux(33.5,'monte',-17);hit(33.5,'impact',-7,a=1.0,b=5,pre=.05,fo=2);hit(33.52,'boom',-4,b=3,fo=1.5)
for k,t in enumerate((34,34.5,35)):hit(t,'mpop',-9,rate=.8+.12*k);hit(t,'bass',-13,b=.8,fo=.4);doux(t+.04,('moyen','moyen','court')[k],-20,(-.6,.6,-.3)[k],0,rate=1+.06*k)
hit(35.5,'boom',-7,b=2,fo=1.2);hit(35.5,'plop',-10);doux(35.54,'moyen',-20,.6,.1);hit(36,'mpop',-12,rate=1.3)
# petite piece douce autour des whooshs
n_=int(.9*SR);ir=np.random.default_rng(5).standard_normal((n_,2))*np.exp(-np.arange(n_)/(.16*SR))[:,None];ir=flt(ir,3000,'low');ir/=np.sqrt((ir**2).sum(0))
W=W[:N];W=W+.22*np.stack([fftconvolve(W[:,k],ir[:,k])[:N] for k in(0,1)],1);W=flt(W,70,'high')
X=X[:N]
# musique 121 -> 120 : on cale le premier temps, puis on decoupe par mesures
m=load('../mus/132.mp3','atempo=0.9917355');mo=m.mean(1);h=240;e=np.sqrt((flt(mo,150,'low')[:len(mo)//h*h].reshape(-1,h)**2).mean(1));o=np.maximum(0,np.diff(e));per=SR*.5/h
ph=max(range(int(per)),key=lambda p:sum(o[int(round(p+k*per))] for k in range(8,110)));b0=ph*h/SR
lv=[round(float(20*np.log10(np.sqrt((m[int((b0+i*2)*SR):int((b0+i*2+2)*SR)]**2).mean())+1e-6)),1) for i in range(28)];print('phase',round(b0,3),'mesures',lv)
bar=lambda n,t0,t1:(b0+n*2,t0,t1)
Y=np.zeros((N,2))
def put(src,t0,t1,g=0,lp=None):
    x=m[int(src*SR):int((src+t1-t0)*SR)].copy()
    if lp:x=flt(x,lp,'low')
    k=int(.012*SR);x[:k]*=np.linspace(0,1,k)[:,None];x[-k:]*=np.linspace(1,0,k)[:,None];s=int(t0*SR);x=x[:N-s];Y[s:s+len(x)]+=x*10**(g/20)
D=next(i for i in range(3,20) if lv[i]>lv[0]+3.5)
B=lambda n:b0+2*n
put(B(0),0,.94,-9,300);put(B(0)+1,1,3,-3,900);put(B(1),3,5,-3,1000);put(B(2),5,7,-3,1300);put(B(3),7,8.92,-2.5,2000);put(B(0)+1,9,11,-3,1100)
put(B(2)+1.5,11,13.94,-2,1500);put(B(1),15,17,-2,700);put(B(2),17,25,0);put(B(1),25,26,-3,500);put(B(D-2),26,28.75,1)
put(B(D),29,33.42,-3);put(B(0),33.5,35.44,-7,900);put(B(1),35.5,37,-5,1600);Y*=np.interp(tt,[0,35.8,36.95],[1,1,0])[:,None]
v=load('vo5.wav');v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];v=flt(v,95,'high');v=v+.2*flt(v,4000,'high')
rv=np.random.default_rng(1).standard_normal((int(.35*SR),2))*np.exp(-np.arange(int(.35*SR))/(.07*SR))[:,None]
from scipy.signal import fftconvolve
w=np.stack([fftconvolve(v[:,k],rv[:,k])[:N] for k in(0,1)],1);v=v+w*.10*np.abs(v).max()/np.abs(w).max()*2
e=np.convolve(np.abs(v[:,0]),np.ones(4800)/4800,'same');dk=np.convolve(np.where(e>.012,.5,1),np.ones(9600)/9600,'same')[:,None]
v*=10**((-16-lu(v))/20);Y*=10**((-18-lu(Y))/20)*dk;X*=10**((-19.5-lu(X))/20)*(.55+.45*dk)
GW=float(os.environ.get('GW','-18.5'));W*=10**(float(os.environ['GAIN'])/20)*(.45+.55*dk)
ew=np.sqrt(np.convolve((W**2).mean(1),np.ones(4800)/4800,'same'));dw=1-.32*np.clip(ew/10**(-20/20),0,1)[:,None];Y*=dw;X*=1-(1-dw)*.6
np.savez('bus8.npz',v=v.astype(np.float32),Y=Y.astype(np.float32),X=X.astype(np.float32),W=W.astype(np.float32),ev=np.array(EV,dtype=object))
y=v+Y+X+W
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-14dB:ratio=2:attack=12:release=140,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','mix8.wav'],input=y.astype(np.float32).tobytes())
z=load('mix8.wav');print('LUFS',lu(z),'pic',round(float(20*np.log10(np.abs(z).max())),1));print([int(round(float(20*np.log10(np.sqrt((z[int(a*SR):int((a+1)*SR)]**2).mean())+1e-9)))) for a in range(37)]);print(sorted(used))
