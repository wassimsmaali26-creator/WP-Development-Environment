"""V3 mix = V2 music + SFX + ElevenLabs voice-over cut into lines and anchored to the picture."""
import subprocess, wave, numpy as np
SR=48000; DUR=24.15; N=int(DUR*SR)
music=np.load('out/music.npy'); sfx=np.load('out/sfx.npy')
def seg(a,b,tempo=1.0):
    af=f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={tempo},afade=t=in:d=0.01,areverse,afade=t=in:d=0.04,areverse"
    raw=subprocess.run(['ffmpeg','-v','error','-i','assets/vo.mp3','-af',af,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2)
vo=np.zeros((N,2),np.float32)
# (src start, src end, tempo, video start)
lines=[(0.00,6.40,1.12,0.05),    # Un café… / Tirelire arrondit… / et la monnaie part de côté
       (6.95,13.10,1.11,5.66),   # Boulangerie… / En un an… / Jusqu'à ton objectif
       (13.40,14.95,1.0,13.08),  # Lisbonne, c'est payé
       (15.10,15.90,1.0,14.86),  # Sans y penser
       (16.25,17.30,1.0,16.70),  # Ta monnaie grandit
       (17.42,19.75,1.0,19.42)]  # Tirelire, fais grandir ta monnaie
for a,b,tp,at in lines:
    x=seg(a,b,tp)*(1.45 if at==14.86 else 1.0); i=int(at*SR); x=x[:N-i]; vo[i:i+len(x)]+=x
    print(f'{a:5.2f}-{b:5.2f} x{tp} -> {at:5.2f}-{at+len(x)/SR:5.2f}')
# level the voice (rms over speech) to sit on top
sp=np.abs(vo).mean(1)>1e-3; rms=np.sqrt((vo[sp]**2).mean()); vo*=0.16/rms
venv=np.convolve(np.abs(vo).mean(1),np.ones(4800)/4800,'same'); act=np.clip(venv/0.03,0,1)
mix=music*0.55*(1-0.62*act)[:,None]+sfx*0.9*(1-0.6*act)[:,None]+vo
mix=np.tanh(mix*1.05)/np.tanh(1.05)
pcm=(np.clip(mix,-1,1)*32767).astype(np.int16)
with wave.open('out/mix3_raw.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes())
