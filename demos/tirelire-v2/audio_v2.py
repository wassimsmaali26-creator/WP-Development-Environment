"""V2 mix: Cat Walk (Mixkit) cut on the beat grid + SFX Kit sounds placed on their sync points."""
import json, subprocess, wave, os
import numpy as np

SR = 48000
DUR = 24.15
KIT = os.path.expanduser('~/.cache/banque-sons/sfx-kit')
meta = {s['id']: s for s in json.load(open(f'{KIT}/sounds.json'))['sounds']}


def load(path, start=0.0, dur=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(start), '-i', path]
    if dur:
        cmd += ['-t', str(dur)]
    cmd += ['-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


N = int(DUR * SR)
music = np.zeros((N, 2), np.float32)
sfx = np.zeros((N, 2), np.float32)

# ---------- music: song 16.506 s -> video 0 (drop 29.506 -> 13.003) ----------
m = load('assets/cat-walk.mp3', 16.506, DUR)[:N]
music[:len(m)] = m
t = np.arange(N) / SR
env = np.ones(N)
env *= np.clip(t / 0.25, 0, 1)                       # tiny fade in
env *= np.clip((DUR - t) / 1.6, 0, 1) ** 1.5           # fade out on the logo hold
# pre-drop suck: dip the music under the risers for the last beat before the drop
env *= 1 - 0.75 * np.clip((t - 12.54) / 0.4, 0, 1) * (t < 13.003)
music *= env[:, None].astype(np.float32)


def put(sid, at, gain=1.0):
    """place sound `sid` so that its sync point lands on video time `at`"""
    s = meta[sid]
    a = load(f"{KIT}/{s['file']}")
    start = at - s['sync']['at']
    i = int(round(start * SR))
    if i < 0:
        a = a[-i:]; i = 0
    a = a[: max(0, N - i)]
    sfx[i:i + len(a)] += a * gain


B = 0.4644
# S1 hook
put('reverse-whoosh-short-strong', 0.46, .7)
put('impact-heavy-hard', 0.464, .8)
put('money-coin-spin', 1.6, .25)
put('swish-hard', 0.93, .5); put('impact-medium-hard', 0.93, .6)
put('swish-medium', 1.10, .45); put('impact-medium-firm', 1.10, .5)
put('impact-heavy-firm', 1.39, .7); put('data-countup-short', 1.40, .5)
put('move-zoom-in', 1.90, .8); put('shimmer-short-bright', 1.90, .4)
# S2 card
put('whoosh-medium-medium', 2.05, .55)
put('money-card-tap', 2.32, .9)
put('click-toggle-on-firm', 2.79, .9)
put('data-countup-short', 3.02, .55)
put('pop-large-in', 3.25, .8); put('zip-in-hard', 3.30, .45)
# S3 coin flight into the phone
put('pop-medium-out', 3.70, .5)
put('whoosh-slow-medium', 4.18, .6)
put('whoosh-medium-soft', 4.10, .35)
put('swish-soft', 4.18, .35); put('swish-soft', 4.40, .3)
put('money-coin-drop', 4.64, .9); put('impact-medium-soft', 4.64, .5)
# S4 transactions on the beats
for i, s in enumerate([5.573, 6.037, 6.502, 6.966]):
    put('swipe-fast-firm', s, .55)
    put(f'tone-step-{i + 1}', s + 0.18, .55)
    put('data-tick', s + 0.18, .5)
put('swish-medium', 5.573, .4); put('swish-hard', 6.037, .4)
put('whoosh-slow-soft', 7.7, .35)
put('data-countup-long', 7.43, .55)
put('data-number-land', 9.0, .8)
# S5 whip + ring
put('whoosh-fast-hard', 9.30, .8)
put('swish-soft', 9.5, .35)
put('impact-light-firm', 9.75, .6); put('impact-light-firm', 10.0, .6)
put('data-progress-long', 9.75, .55)
put('notification-success-chime', 11.15, .6); put('impact-medium-hard', 11.15, .55)
# S6 build into the drop
put('riser-2s-strong', 13.003, .55)
put('reverse-whoosh-long-strong', 13.003, .6)
# S7 drop
put('boom-drop-strong', 13.003, .9)
put('cinematic-drum-big', 13.003, .7)
put('money-coins-pour', 13.05, .7)
put('impact-heavy-hard', 13.467, .7)
# S8 statement
for s, sw in [(14.861, 'swish-hard'), (15.325, 'swish-medium'), (15.79, 'swish-hard')]:
    put(sw, s + 0.04, .5); put('impact-medium-firm', s, .55)
put('swish-soft', 16.75, .4); put('impact-heavy-firm', 17.18, .6)
put('swish-medium', 17.55, .4); put('shimmer-short-bright', 18.0, .35)
put('move-zoom-in', 18.58, .7)
# S9 logo
put('whoosh-medium-soft', 18.85, .45)
put('money-coin-drop', 19.04, .9)
put('boom-hit-medium', 19.04, .75)
put('sting-bright-long', 19.06, .55)
put('shimmer-medium-soft', 19.5, .4)
put('swish-soft', 20.0, .3)
put('click-hover-soft', 20.9, .4)

np.save('out/music.npy',music);np.save('out/sfx.npy',sfx)
# ---------- mix ----------
# sidechain-ish: music ducks 4 dB under dense SFX
sfx_env = np.convolve(np.abs(sfx).mean(1), np.ones(2400) / 2400, 'same')
duck = 1 - 0.37 * np.clip(sfx_env / 0.08, 0, 1)
mix = music * 0.55 * duck[:, None] + sfx * 0.9
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
os.makedirs('out', exist_ok=True)
with wave.open('out/mix_raw.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', len(pcm) / SR)
