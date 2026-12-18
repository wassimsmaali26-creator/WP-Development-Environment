# Rebond Motion v4 — "La preuve, c'est vous". SFX on the word cues (K), music edit of Mixkit "Sleepy Cat",
# voice: Atma (ElevenLabs), placed line by line. Each word acts on screen AND has its sound.
import json, subprocess, os, numpy as np
BANK=os.path.expanduser('~/.cache/banque-sons/sfx-kit'); HERE=os.path.dirname(os.path.abspath(__file__))
S={s['id']:s for s in json.load(open(BANK+'/sounds.json'))['sounds']}
SR=48000; DUR=41.5
K=dict(stop=0.15,prouve=1.67,trente=2.61,scroll=3.919,aussi=5.119,photo=6.046,posee=6.246,passent=7.266,achete=8.448,ailleurs=8.968,regardez=10.008,encore=10.868,oeil=12.396,suit=12.556,bouge=13.196,empecher=14.522,boisson=15.422,parfum=16.908,appli=18.487,imaginez=21.134,ici=22.34,tourne=23.381,brille=24.372,envie=25.448,client=26.626,partait=27.046,reste=28.065,reste2=31.05,preuve=33.082,envoyez=34.356,produit=35.756,rebond=36.75,vous=10.438,fin=30.254)
def load(path,extra=[]):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,*extra,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
C=[]
def c(t,i,g=0,rate=1.0): C.append((t,i,g,rate))
k=K
# Stop. — the orb falls and lands, then beats like a heart until the scroll
c(k['stop']-.25,'whoosh-fast-soft',-12); c(k['stop'],'impact-light-firm',-4); c(k['stop'],'bass-808-short',-6)
for b in (1.15,2.15,3.15): c(b,'bass-808-short',-13,.94); c(b+.22,'bass-808-short',-19,.94)
c(k['prouve'],'pop-small-in',-9); c(k['trente'],'time-clock-fast',-13)
# the feed
c(k['scroll'],'swipe-fast-soft',-6)
for j in range(9): c(k['scroll']+.12+j*.2*(1+j*.08),'click-tap-soft',-15-j*.4,1.05)
c(k['aussi'],'reverse-whoosh-short-soft',-9); c(k['aussi']+.05,'swish-soft',-12)
c(k['photo'],'click-snap-soft',-7); c(k['posee'],'tone-ding-low',-13)
c(k['passent'],'whoosh-fast-medium',-6)
c(k['achete'],'pop-medium-in',-7); c(k['ailleurs'],'swipe-fast-firm',-6)
# into the drop
c(k['regardez']-1.0,'reverse-whoosh-medium-strong',-9)
c(k['regardez'],'boom-hit-strong',-3); c(k['regardez'],'impact-deep-hard',-7); c(k['regardez']+.04,'shimmer-medium-sparkle',-11)
c(k['vous'],'whoosh-slow-soft',-13); c(k['encore'],'pop-medium-in',-9); c(k['encore']+.05,'time-clock',-11)
# the eye follows the orb
c(k['oeil']-.25,'appear-materialise',-9)
for u in (.45,.9,1.3,1.7,2.2,2.6): c(k['oeil']+u-.08,'swish-soft',-12-u*1.5,1.0+u*.05)
c(k['empecher'],'zip-out-medium',-10); c(k['empecher']+.35,'move-bounce',-8)
# boisson / parfum / appli morphs
c(k['boisson']-.3,'transform-morph',-8); c(k['boisson'],'pop-large-in',-6)
c(k['parfum']-.2,'transform-morph',-8); c(k['parfum']+.05,'shimmer-short-soft',-10)
c(k['appli']-.2,'transform-morph',-8); c(k['appli']+.4,'click-toggle-on-medium',-9); c(k['appli']+.9,'notification-message-out-soft',-11)
# the light world: imagine yours
c(k['imaginez']-.15,'whoosh-medium-soft',-6); c(k['imaginez']+.7,'zip-in-medium',-11)
c(k['ici']-.25,'whoosh-fast-soft',-10); c(k['ici']+.2,'impact-light-soft',-5); c(k['ici']+.24,'pop-small-bubble',-8)
c(k['tourne'],'swish-soft',-8); c(k['tourne']+.3,'swish-soft',-11,1.1)
c(k['brille'],'shimmer-medium-sparkle',-7)
c(k['envie'],'tone-ding-high',-10); c(k['envie']+.05,'pop-small-bubble',-12)
c(k['client'],'transform-shrink',-10); c(k['partait'],'swipe-medium-soft',-8)
c(k['reste'],'move-bounce',-7); c(k['reste']+.05,'impact-light-firm',-7); c(k['reste']+.5,'notification-success-soft',-9)
# the proof: music stops, the clock ticks, freezes on 0:31
for j in range(3): c(k['fin']+.12+j*.25,'time-clock',-10)
c(k['reste2'],'click-latch-medium',-4); c(k['reste2']+.03,'tone-ding-mid',-10)
c(k['preuve'],'impact-light-firm',-4); c(k['preuve']+.02,'boom-hit-soft',-9); c(k['preuve']+.1,'shimmer-short-soft',-12)
# send a photo
c(k['envoyez'],'pop-medium-in',-8); c(k['envoyez']+.9,'notification-message-out-clear',-8)
c(k['produit']-.4,'whoosh-fast-soft',-9); c(k['produit'],'transform-morph',-9); c(k['produit']+.05,'pop-small-in',-8)
# Rebond Motion: three decaying bounces, the orb lands as the dot of the i
c(k['rebond']-.3,'whoosh-fast-soft',-10)
for u,g in ((0,-4),(.42,-9),(.74,-14),(.96,-19)): c(k['rebond']+u,'impact-light-soft',g,1+u*.12)
c(k['rebond']+1.5,'tone-ding-high',-9); c(k['rebond']+1.55,'sting-warm-long',-12)
c(k['rebond']+1.6,'pop-small-in',-11)
for j in range(14): c(k['rebond']+1.9+j*1.1/14,'keyboard-letter-soft',-17,0.95+0.1*((j*7)%3)/2)

def rs(a,rate):
    if rate==1.0: return a
    n=int(len(a)/rate);x=np.linspace(0,len(a)-1,n);return np.stack([np.interp(x,np.arange(len(a)),a[:,ch]) for ch in (0,1)],1).astype(np.float32)
cache={}; N=int(SR*DUR)
sfx=np.zeros((N+SR*4,2),np.float32)
for t,i,g,rate in C:
    s=S[i];a=cache.get(i)
    if a is None: a=cache[i]=load(BANK+'/'+s['file'])
    a=rs(a,rate);st=max(0,int(round((t-s['sync']['at']/rate)*SR)))
    seg=a*(10**(g/20));e=min(len(sfx),st+len(seg));sfx[st:e]+=seg[:e-st]
sfx=sfx[:N]
# ---- music: source beat 10.747 on "regardez" (9.74); after the stop, restart at 34.2 on a source beat (35.443)
MU=os.path.join(HERE,'../v4/music_dl/mk135.mp3')
src=load(MU); tt=np.arange(N)/SR
def take(off):
    idx=np.clip(((tt+off)*SR).astype(int),0,len(src)-1);return src[idx]
mus=np.where((tt<K['envoyez'])[:,None],take(10.747-K['regardez']),take(35.443-K['envoyez']))
# underwater (lowpass) before the drop and in the 20.2-23 breakdown: two versions crossfaded
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR);y=np.zeros_like(x)
    from scipy.signal import lfilter
    for ch in (0,1): y[:,ch]=lfilter([1-a],[1,-a],lfilter([1-a],[1,-a],x[:,ch]))
    return y
wet=lp(mus,420)
w=np.ones(N); w[tt>=k['regardez']]=0
dip=(tt>=20.1)&(tt<23.0); w[dip]=1
sm=int(.06*SR); w=np.convolve(w,np.ones(sm)/sm,mode='same')
mus=mus*(1-w)[:,None]+wet*w[:,None]*1.6
env=np.clip((tt-1.0)/1.2,0,1)                                  # silent on "Stop.", fades in underwater
env*=np.where(dip,10**(-4/20),1.0)
env*=np.clip((k['fin']-tt)/.03,0,1)+np.clip((tt-k['envoyez'])/.04,0,1)*(tt>=k['envoyez'])   # hard stop / restart
env=np.clip(env,0,1)
env*=np.clip((DUR-.3-tt)/2.8,0,1)                              # tail into silence
# ---- voice (provisional): already placed on the film timeline
vo=load(os.path.join(HERE,'../v4/vo_real/vo_real.wav'))[:N]; vo=np.pad(vo,((0,N-len(vo)),(0,0)))
lv=np.sqrt(np.convolve(vo[:,0]**2,np.ones(int(.05*SR))/int(.05*SR),mode='same'))
duck=np.where(lv>.01,10**(-6/20),1.0); sm=int(.12*SR); duck=np.convolve(duck,np.ones(sm)/sm,mode='same').astype(np.float32)
mus=mus*env[:,None]*0.5*duck[:,None]
sfx=sfx*(0.75+0.25*duck)[:,None]*10**(11/20)
vo*=10**(9.8/20)
def wr(name,x):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',os.path.join(HERE,name)],input=np.clip(x,-1,1).astype(np.float32).tobytes())
os.makedirs(os.path.join(HERE,'out'),exist_ok=True)
wr('out/sfx.wav',sfx); wr('out/music.wav',mus); wr('out/vo.wav',vo); wr('out/mix_raw.wav',(sfx+mus+vo)*0.6)
print(len(C),'cues')
