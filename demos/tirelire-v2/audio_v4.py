"""V3 mix = V2 music + SFX + ElevenLabs voice-over cut into lines and anchored to the picture."""
import subprocess, wave, numpy as np
SR=48000; DUR=24.15; N=int(DUR*SR)
music=np.load('out/music.npy'); sfx=np.load('out/sfx.npy')
def seg(a,b,tempo=1.0):
    af=f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={tempo},afade=t=in:d=0.01,areverse,afade=t=in:d=0.04,areverse"
    raw=subprocess.run(['ffmpeg','-v','error','-i','assets/vo2.mp3','-af',af,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2)
vo=np.zeros((N,2),np.float32)
# (src start, src end, tempo, video start)
# (src start, src end, tempo, video start, gain) -- each line anchored to its visual cue
lines=[(0.00,0.66,1.00, 0.90,1.0),  # Un café.          slam 0.93
       (0.86,1.95,1.08, 1.35,1.0),  # 3,60 euros.       price 1.39
       (2.18,5.20,1.10, 2.26,1.0),  # Tirelire arrondi à 4 euros et la monnaie part de côté (4 -> chip 3.25, monnaie -> caption 4.18)
       (5.62,6.31,1.00, 5.45,1.0),  # Boulangerie       row 5.573
       (6.36,6.90,1.00, 6.05,1.0),  # métro             row 6.037
       (6.97,7.50,1.00, 6.51,1.0),  # ciné              row 6.502
       (7.68,8.80,1.00, 6.98,1.0),  # chaque achat compte
       (9.00,10.52,1.00, 7.98,1.0), # En un an, ça monte vite !  counter
       (10.56,12.02,1.00, 9.58,1.0),# Jusqu'à ton objectif.     ring
       (12.28,13.02,1.00,12.30,1.0),# Lisbonne ?        tension before drop
       (13.08,14.06,1.00,13.17,1.0),# C'est payé !      payé -> 13.47
       (13.98,15.05,1.00,14.80,1.35),# Sans y penser,   Sans -> 14.861 (phrase kept whole: per-word cuts lose the "y")
       (15.16,16.30,1.00,16.68,1.0), # ta monnaie grandit.  grandit -> 17.18
       (16.34,17.12,1.00,19.40,1.0), # Tirelire.        wordmark 19.5
       (17.26,18.75,1.00,19.98,1.0)] # Fais grandir ta monnaie.  tagline 20.0
for a,b,tp,at,g in lines:
    x=seg(a,b,tp)*g; i=int(at*SR); x=x[:N-i]; vo[i:i+len(x)]+=x
    print(f'{a:5.2f}-{b:5.2f} x{tp} -> {at:5.2f}-{at+len(x)/SR:5.2f}')
# level the voice (rms over speech) to sit on top
sp=np.abs(vo).mean(1)>1e-3; rms=np.sqrt((vo[sp]**2).mean()); vo*=0.16/rms
venv=np.convolve(np.abs(vo).mean(1),np.ones(4800)/4800,'same'); act=np.clip(venv/0.03,0,1)
mix=music*0.55*(1-0.62*act)[:,None]+sfx*0.9*(1-0.6*act)[:,None]+vo
mix=np.tanh(mix*1.05)/np.tanh(1.05)
pcm=(np.clip(mix,-1,1)*32767).astype(np.int16)
with wave.open('out/mix4_raw.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes())
