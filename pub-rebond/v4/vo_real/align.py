# Place each line of the real voice at the line start of the provisional timeline; derive the word cues K.
import json,subprocess,numpy as np,unicodedata,re
SR=48000
W=json.load(open('words.json')); L=json.load(open('../vo/lines.json'))
raw=subprocess.run(['ffmpeg','-v','error','-i','atma.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.float32).copy()
def norm(s): s=unicodedata.normalize('NFD',s.lower());return re.sub(r'[^a-z0-9]','',''.join(c for c in s if unicodedata.category(c)!='Mn'))
# word index where each line starts in the real take
starts=['stop','je','vous','une','et','mais','notre','il','une','un','une','maintenant','ici','qui','qui','qui','le','reste','vous','preuve','envoyez','rebon']
idx=[0,2,10,15,21,25,29,35,42,44,46,48,52,53,55,57,60,64,65,70,72,79]
assert [norm(W[i]['w']) for i in idx]==starts,[W[i]['w'] for i in idx]
# boundaries: quietest 20 ms point between the end of the last word of a line and the next line's first word (search +-.18 s)
env=np.sqrt(np.convolve(a**2,np.ones(int(.02*SR))/int(.02*SR),mode='same'))
def quiet(t0,t1):
    i0,i1=int(max(0,t0)*SR),int(t1*SR)
    if i1<=i0+1: return t0
    return (i0+int(np.argmin(env[i0:i1])))/SR
cuts=[0.0]
for n in range(1,len(idx)):
    pe=W[idx[n]-1]['e'];ns=W[idx[n]]['s'];cuts.append(quiet(min(pe,ns)-.18,max(pe,ns)+.12))
cuts.append(len(a)/SR)
segs=[]
for n in range(len(idx)):
    s0,s1=cuts[n],cuts[n+1]
    last=(idx[n+1]-1) if n+1<len(idx) else len(W)-1
    s1=min(s1,W[last]['e']+.22); s0=max(s0,W[idx[n]]['s']-.12)
    first=W[idx[n]]['s']; segs.append((s0,s1,first))
DUR=41.5; out=np.zeros(int(DUR*SR),np.float32); place=[]
prev_end=0
for n,(s0,s1,first) in enumerate(segs):
    tgt=L[n]['t']                        # first word on the old line start
    st=max(tgt-(first-s0),prev_end+.02)
    x=a[int(s0*SR):int(s1*SR)].copy();f=int(.008*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    i=int(st*SR);out[i:i+len(x)]+=x[:len(out)-i];prev_end=st+len(x)/SR
    place.append((s0,st))
def at(wi):
    n=max(k for k in range(len(idx)) if idx[k]<=wi);s0,st=place[n];return round(st+W[wi]['s']-s0,3)
def find(word,line):
    j=idx[line]
    while norm(W[j]['w'])!=word: j+=1
    return at(j)
K=dict(stop=find('stop',0),prouve=find('prouve',1),trente=find('30',1),scroll=find('scrollez',2),aussi=find('aussi',2),
 photo=find('photo',3),posee=find('posee',3),passent=find('passent',3),achete=find('achetent',4),ailleurs=find('ailleurs',4),
 regardez=find('regardez',5),encore=find('encore',5),oeil=find('il',6) if False else find('il',6),suit=find('suit',6),bouge=find('bouge',6),
 empecher=find('empecher',7),boisson=find('boisson',8),parfum=find('parfum',9),appli=find('appui',10),imaginez=find('imaginez',11),
 ici=find('ici',12),tourne=find('tourne',13),brille=find('brille',14),envie=find('envie',15),client=find('client',16),partait=find('partait',16),
 reste=find('reste',17),reste2=find('restes',18),preuve=find('preuve',19),envoyez=find('envoyez',20),produit=find('produit',20),rebond=find('rebon',21))
K['vous']=round((K['regardez']+K['encore'])/2,3); K['fin']=round(place[18][1]-.43,3); K['END']=41.5
json.dump(K,open('K.json','w'),indent=1)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s24le','vo_real.wav'],input=out.tobytes())
for n,(s0,st) in enumerate(place): print(n,round(s0,2),'->',round(st,2),L[n]['txt'])
print(K)
