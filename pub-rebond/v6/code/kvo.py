import sys,json,numpy as np,onnxruntime as ort,wave,espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer import phonemize
V=json.load(open('koko/tok.json'))['model']['vocab']; S=ort.InferenceSession('koko/m.onnx'); st=np.fromfile('koko/siwis.bin',np.float32).reshape(-1,1,256)
def say(t,speed=1.0):
    p=phonemize(t,language='fr-fr',backend='espeak',strip=True,preserve_punctuation=True,with_stress=True)
    ids=[V[c] for c in p if c in V]
    a=S.run(None,{'input_ids':np.array([[0]+ids+[0]],np.int64),'style':st[len(ids)],'speed':np.array([speed],np.float32)})[0].ravel()
    w=np.where(np.abs(a)>.012)[0]; return a[max(0,w[0]-240):w[-1]+1200]
# (ligne, pause après)
L=[("Suivez la balle.",.42),("Un rebond. Elle écrit.",.34),("Un rebond. Elle montre.",.34),("Un rebond. Elle vend.",.5),
("Regardez-vous.",.22),("Vous la suivez encore.",.55),
("Maintenant, imaginez votre produit à sa place.",.6),
("Vous m'envoyez vos images.",.25),("Je coupe.",.16),("J'anime.",.16),("Je cale chaque son.",.4),
("Et votre pub est prête à poster.",.55),("Rebond Motion.",.3),("Votre pub.",.12),("Pas celle de tout le monde.",.3)]
if __name__=='__main__':
    T=.25;buf=[np.zeros(int(T*24000),np.float32)];seg=[]
    for t,p in L:
        a=say(t,1.06);seg.append(dict(t=round(T,3),d=round(len(a)/24000,3),txt=t));buf+=[a,np.zeros(int(p*24000),np.float32)];T+=len(a)/24000+int(p*24000)/24000
    x=np.concatenate(buf);x=x/np.abs(x).max()*.9
    w=wave.open('ad/vo.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
    json.dump(seg,open('ad/lines.json','w'),ensure_ascii=False)
    for s in seg:print(s)
    print(T)
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    r=resample_poly(x,2,3).astype(np.float32)
    m=WhisperModel("small",device="cpu",compute_type="int8")
    for s in m.transcribe(r,language="fr",word_timestamps=True)[0]: print(' '.join(f"{w.start:.2f}:{w.word.strip()}" for w in s.words))
