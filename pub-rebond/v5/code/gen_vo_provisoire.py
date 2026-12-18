# Voix provisoire v5 (Piper local). Lignes + pause après chaque ligne (s).
import subprocess,json,wave,sys
M='/tmp/claude-0/s/210313266078/scratchpad/tts/fr_FR-siwis-medium.onnx'
L=[("Vous scrollez.",.45),("Pub.",.18),("Pub.",.18),("Pub.",.4),("Même logo.",.12),("Même promo.",.12),("Même photo.",.45),
("Résultat ?",.25),("Personne ne s'arrête.",.35),("Avouez, vous faites pareil.",.9),("Sauf ici.",.5),
("Une accroche, avant le logo.",.35),("Une image qui bouge.",.35),("Un message qui parle de vous.",.45),
("Et là, le pouce s'arrête.",1.0),("Rebond Motion.",.3),("Votre pub. Pas celle de tout le monde.",1.6)]
SR=22050
def tts(txt,i):
    raw=f'l{i:02d}_raw.wav';out=f'l{i:02d}.wav'
    subprocess.run(['python3','-m','piper','-m',M,'-f',raw,'--length-scale','0.95'],input=txt.encode(),check=True,capture_output=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i',raw,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar',str(SR),'-ac','1',out],check=True)
    w=wave.open(out);n=w.getnframes();d=w.readframes(n);w.close();return d,n/SR
T=0.15;segs=[];buf=bytearray(b'\0\0'*int(T*SR))
for i,(txt,p) in enumerate(L):
    if p is None: p=0
    if 'NN' in txt:
        # le chrono s'arrête sur « resté » : viser 31,2 s pour ce mot (~0,45 s après le début de la ligne)
        tgt=31.2-0.45
        if T<tgt: buf+=b'\0\0'*int((tgt-T)*SR);T=tgt
        N=int(T+0.45); txt=txt.replace('NN',{30:'trente',31:'trente et une',32:'trente-deux',33:'trente-trois'}.get(N,str(N)))
    d,du=tts(txt,i);segs.append(dict(i=i,t=round(T,3),dur=round(du,3),txt=txt));buf+=d;T+=du
    if L[i][1] is None: pass
    buf+=b'\0\0'*int(p*SR);T+=p
w=wave.open('vo_raw.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(bytes(buf));w.close()
json.dump(segs,open('lines.json','w'),ensure_ascii=False,indent=1)
for s in segs: print(f"{s['t']:6.2f} {s['dur']:5.2f} {s['txt']}")
print('total',round(T,2))
