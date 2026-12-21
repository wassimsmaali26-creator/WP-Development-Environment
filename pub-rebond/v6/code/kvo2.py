import json,re,wave,numpy as np
from kvo import say
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
B=60/124
m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
# texte, index du mot ancre, temps (en battements) où ce mot commence, vitesse
L=[("Suivez la balle.",2,1.9,.95),("Un rebond. Elle écrit.",1,4.8,1.0),("Un rebond. Elle montre.",1,7.8,1.0),("Un rebond. Elle vend.",1,10.8,1.0),
("Regardez-vous.",0,14,.95),("Vous la suivez encore.",0,16,.98),("Maintenant, imaginez votre produit à sa place.",-1,24,.95),
("Vous m'envoyez vos images.",0,27.6,1.0),("Je coupe.",-1,31.9,1.0),("J'anime.",-1,33.9,.95),("Je cale chaque son.",-1,36.9,.97),
("Et votre pub est prête à poster.",0,38.6,1.0),("Rebond Motion.",0,43.9,.92),("Votre pub.",0,47,.95),("Pas celle de tout le monde.",0,49,.98)]
buf=np.zeros(int(29*24000),np.float32);out=[]
for t,a,bt,sp in L:
    x=say(t,sp);x=x/np.abs(x).max()
    y=np.concatenate([np.zeros(4800,np.float32),x,np.zeros(8000,np.float32)])
    w=[z for s in m.transcribe(resample_poly(y,2,3).astype(np.float32),language="fr",word_timestamps=True,initial_prompt=t)[0] for z in s.words]
    ws=[(max(0,z.start-.2),z.word.strip()) for z in w]
    off=ws[a][0]; T=bt*B-off; i=int(T*24000); buf[i:i+len(x)]+=x
    out.append(dict(txt=t,t=round(T,3),end=round(T+len(x)/24000,3),w=[(round(T+s,2),q) for s,q in ws])); print(out[-1],flush=True)
for p,q in zip(out,out[1:]):
    if q['t']<p['end']: print('OVERLAP',p['txt'],p['end'],q['t'])
v=wave.open('ad/vo.wav','wb');v.setnchannels(1);v.setsampwidth(2);v.setframerate(24000);v.writeframes((np.clip(buf*.85,-1,1)*32767).astype(np.int16).tobytes());v.close()
json.dump(out,open('ad/lines.json','w'),ensure_ascii=False)
