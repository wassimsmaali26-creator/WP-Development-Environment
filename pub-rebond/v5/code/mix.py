# Rebond Motion v5 — « La pub ratée ». Bruitages sur les mots (K), musique provisoire Mixkit (mk132, techno),
# drop sur « ici », silence total avant « Rebond Motion ». Voix provisoire Piper (remplacer par la voix Atma).
import json, subprocess, os, numpy as np
from scipy.signal import lfilter
BANK=os.path.expanduser('~/.cache/banque-sons/sfx-kit'); HERE=os.path.dirname(os.path.abspath(__file__))
S={s['id']:s for s in json.load(open(BANK+'/sounds.json'))['sounds']}
GLASS=os.path.join(HERE,'../v5/sfx/mk759_glass_break.wav')   # Mixkit SFX 759
SR=48000
K=json.load(open(os.path.join(HERE,'K.json'))); DUR=K['END']; k=K
def load(path,extra=[]):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,*extra,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
C=[]
def c(t,i,g=0,rate=1.0): C.append((t,i,g,rate))
# P1 feed
c(k['scroll']-.05,'swipe-fast-firm',-5)
for j in range(5): c(k['scroll']+.15+j*.17*(1+j*.15),'click-tap-soft',-15,1.05)
# P2-4 « Pub. » x3: flat bass thuds, rising pitch
for n,key in enumerate(('pub1','pub2','pub3')): c(k[key],'bass-808-short',-5,1+.03*n); c(k[key],'click-snap-soft',-14)
# P5-7 « Même … »: snap zoom
for key in ('logo','promo','photo'): c(k[key]-.06,'whoosh-fast-medium',-8); c(k[key]+.02,'click-snap-soft',-9)
# P8-10 street, nobody stops, avouez
c(k['resultat'],'bass-rumble-medium',-8); c(k['resultat'],'digital-glitch-subtle',-14)
for j in range(3): c(k['personne']+.2+j*.3,'swipe-fast-soft',-13)
c(k['arrete'],'bass-808-short',-9,.9)
c(k['avouez'],'whoosh-fast-soft',-13)
c(k['ici']-1.0,'riser-1s-strong',-8)
# P11 « Sauf ici. » : the drop
c(k['ici'],'boom-hit-strong',-2); c(k['ici'],'bass-sub-drop-medium',-5); c(k['ici']+.03,'shimmer-medium-sparkle',-11)
# P12-14 the three rules
c(k['accroche'],'pop-medium-in',-10); c(k['avant']-.05,'whoosh-fast-soft',-6); c(k['avant']+.05,'pop-medium-in',-8)
c(k['image'],'pop-small-in',-11); c(k['bouge']-.25,'transform-morph',-7); c(k['bouge'],'shimmer-short-soft',-9)
c(k['message'],'pop-small-in',-12); c(k['message']+.75,'click-latch-medium',-7); c(k['vous'],'impact-light-firm',-5); c(k['vous'],'bass-808-short',-12)
# P15 the thumb stops
c(k['et'],'swipe-medium-soft',-6); c(k['pouce']-.3,'riser-1s-soft',-12); c(k['arrete2'],'click-snap-soft',-5); c(k['arrete2'],'impact-light-soft',-8)
# P17-19 logo: bounces, the orb lands as the dot of the i, one warm low note
for u,g in ((0,-4),(.42,-9),(.74,-14),(.96,-19)): c(k['rebond']+u,'impact-light-soft',g,1+u*.12)
c(k['rebond'],'bass-sub-drop-long',-10); c(k['rebond']+1.5,'tone-ding-low',-9); c(k['rebond']+1.5,'sting-warm-long',-13)
c(k['votre'],'pop-small-in',-14); c(k['pas'],'pop-small-in',-15)
for j in range(14): c(k['pas']+1.3+j*1.1/14,'keyboard-letter-soft',-18,0.95+0.1*((j*7)%3)/2)

def rs(a,rate):
    if rate==1.0: return a
    n=int(len(a)/rate);x=np.linspace(0,len(a)-1,n);return np.stack([np.interp(x,np.arange(len(a)),a[:,ch]) for ch in (0,1)],1).astype(np.float32)
cache={}; N=int(SR*DUR)
sfx=np.zeros((N+SR*4,2),np.float32)
def put(a,t,g):
    st=max(0,int(round(t*SR)));seg=a*(10**(g/20));e=min(len(sfx),st+len(seg));sfx[st:e]+=seg[:e-st]
for t,i,g,rate in C:
    s=S[i];a=cache.get(i)
    if a is None: a=cache[i]=load(BANK+'/'+s['file'])
    put(rs(a,rate),t-s['sync']['at']/rate,g)
gl=load(GLASS); put(gl,k['ici']-np.argmax(np.abs(gl[:,0])>.3*np.abs(gl[:,0]).max())/SR,-3)   # glass: its first loud transient on « ici »
sfx=sfx[:N]
# ---- music: bar line 15.673 (the track's drop) on « ici »; lowpass before; hard stop on « s'arrête »; silence; tail
src=load(os.path.join(HERE,'../v4/music_dl/mk132.mp3')); tt=np.arange(N)/SR
off=15.673-k['ici']; mus=src[np.clip(((tt+off)*SR).astype(int),0,len(src)-1)]
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR);y=np.zeros_like(x)
    for ch in (0,1): y[:,ch]=lfilter([1-a],[1,-a],lfilter([1-a],[1,-a],x[:,ch]))
    return y
w=(tt<k['ici']).astype(float); sm=int(.02*SR); w=np.convolve(w,np.ones(sm)/sm,mode='same')
mus=mus*(1-w)[:,None]+lp(mus,500)*w[:,None]*1.5
env=np.clip(tt/.4,0,1)*np.where((tt>k['sauf']-.45)&(tt<k['ici']),.45,1.0)     # holds its breath before the drop
env*=np.clip((k['arrete2']+.05-tt)/.04,0,1)                                    # hard stop, then silence
mus*=env[:,None]
# ---- voice (provisional, already on the timeline)
vo=load(os.path.join(HERE,'vo.wav'))[:N]; vo=np.pad(vo,((0,N-len(vo)),(0,0)))
lv=np.sqrt(np.convolve(vo[:,0]**2,np.ones(int(.05*SR))/int(.05*SR),mode='same'))
duck=np.where(lv>.01,10**(-4/20),1.0); sm=int(.12*SR); duck=np.convolve(duck,np.ones(sm)/sm,mode='same').astype(np.float32)
def lufs(x):
    r=subprocess.run(['ffmpeg','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    return float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
vo*=10**((-16-lufs(vo))/20)                      # voice at -16 LUFS
mus*=10**((-23-lufs(mus))/20)*duck[:,None]       # music ~9 dB under the voice
sfx*=10**(10/20)*(0.75+0.25*duck)[:,None]
silent=(tt>=k['arrete2']+.5)&(tt<k['rebond']-.02); sfx[silent]=0   # the one second of total silence
def wr(name,x):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',os.path.join(HERE,name)],input=np.clip(x,-1,1).astype(np.float32).tobytes())
wr('out/sfx.wav',sfx); wr('out/music.wav',mus); wr('out/vo_mix.wav',vo); m=sfx+mus+vo; wr('out/mix_raw.wav',m*(.89/max(1e-9,np.abs(m).max())))
print(len(C)+1,'cues')
