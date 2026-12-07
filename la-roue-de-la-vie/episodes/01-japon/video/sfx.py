"""Bruitages synthétisés (aucun son téléchargé) : python3 sfx.py cues.json sortie.wav durée
Chaque son est fabriqué ici avec numpy, puis posé à l'instant donné par anim.html (sfxCues)."""
import json, sys, wave
import numpy as np

SR = 48000
rng = np.random.default_rng(7)

def t_(d): return np.arange(int(d * SR)) / SR
def env(n, a=0.005, r=0.1):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    return e * np.exp(-np.arange(n) / (r * SR))
def band(x, lo, hi):  # filtre passe-bande par FFT
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))
def norm(x, peak):
    m = np.max(np.abs(x)) or 1; return x / m * peak
def tone(freq, d, r, partials=((1, 1),)):
    t = t_(d); return sum(a * np.sin(2 * np.pi * freq * k * t) for k, a in partials) * env(len(t), 0.002, r)
BELL = ((1, 1), (2.76, 0.5), (5.4, 0.25), (8.9, 0.1))

def tick(): return norm(band(rng.standard_normal(int(0.012 * SR)), 1500, 6000) * env(int(0.012 * SR), 0.0005, 0.003), 0.35)
def pop():
    t = t_(0.09); f = 420 + 900 * t / 0.09
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.002, 0.03), 0.3)
def ding(): return norm(tone(1318, 1.6, 0.45, BELL) + 0.6 * tone(1975, 1.6, 0.35, BELL), 0.35)
def confetti():
    x = np.zeros(int(1.2 * SR))
    for _ in range(40):
        i = int(rng.random() ** 1.5 * 1.0 * SR); n = int(0.006 * SR)
        x[i:i + n] += band(rng.standard_normal(n), 2000, 9000) * rng.random()
    return norm(x * np.linspace(1, 0.2, len(x)), 0.18)
def whoosh(d=0.4, lo=300, hi=3500, peak=0.25):
    n = int(d * SR); x = band(rng.standard_normal(n), lo, hi)
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return norm(x * e, peak)
def notif(): return norm(tone(1568, 0.25, 0.06) + tone(2093, 0.25, 0.05) * np.r_[np.zeros(int(0.06 * SR)), np.ones(int(0.19 * SR))], 0.25)

def ambience(kind, d, t0):
    n = int(d * SR); x = np.zeros(n); t = np.arange(n) / SR
    def put(y, at):
        i = int(at * SR)
        if 0 <= i < n: y = y[:n - i]; x[i:i + len(y)] += y
    if kind == 'musicbox':  # berceuse douce en gamme pentatonique
        notes = [784, 659, 587, 659, 784, 880, 784, 659, 523, 587, 659, 587]
        for k, f in enumerate(notes * 2): put(0.5 * tone(f * 2, 1.2, 0.5, ((1, 1), (3, 0.15))), k * 0.38)
        return norm(x, 0.07)
    if kind == 'chime':  # carillon d'école (mélodie de Westminster, domaine public)
        for k, f in enumerate([659, 523, 587, 392, 392, 587, 659, 523]): put(tone(f, 1.6, 0.6, BELL), k * 0.45)
        return norm(x, 0.12)
    if kind == 'birds':
        for _ in range(int(d * 1.6)):
            at = rng.random() * d; dd = 0.07 + rng.random() * 0.06; tt = t_(dd)
            f = 3200 + 1800 * np.sin(np.pi * tt / dd) + rng.random() * 800
            put(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / dd), at)
        return norm(x, 0.05)
    if kind == 'sweep':  # coups de balai
        k = 0.0
        while k < d: put(whoosh(0.35, 1500, 7000, 1), k); k += 0.45
        return norm(x, 0.08)
    if kind == 'crickets':
        c = np.sin(2 * np.pi * 4600 * t) * (np.sin(2 * np.pi * 30 * t) > 0.3) * (np.sin(2 * np.pi * 0.9 * t) > 0)
        return norm(c, 0.025)
    if kind == 'clock':
        for k in range(int(d)): put(tick(), k + 0.5)
        return norm(x, 0.08)
    if kind == 'city':
        return norm(band(rng.standard_normal(n), 60, 600) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.2 * t)), 0.06)
    if kind == 'train':  # le shinkansen passe : grondement qui monte puis s'éloigne
        e = np.exp(-((t - 4.0) / 1.6) ** 2)
        return norm(band(rng.standard_normal(n), 40, 900) * e + 0.3 * np.sin(2 * np.pi * 70 * t) * e, 0.12)
    if kind == 'shrine':  # deux claquements de mains puis grande cloche
        for at in (0.2, 0.55): put(norm(band(rng.standard_normal(int(0.05 * SR)), 800, 5000) * env(int(0.05 * SR), 0.0005, 0.01), 1), at)
        put(0.9 * tone(110, 5, 1.8, ((1, 1), (2.1, 0.5), (3.0, 0.3), (4.2, 0.2))), 1.0)
        return norm(x, 0.14)
    if kind == 'traffic':
        x += band(rng.standard_normal(n), 50, 400) * 0.6
        for at in (1.5, 5.0): put(whoosh(1.4, 100, 1200, 1.0) * 1.5, at)
        return norm(x, 0.06)
    if kind == 'furin':  # clochette à vent en verre
        for _ in range(int(d * 0.9)): put(tone(2600 + rng.random() * 900, 1.5, 0.5, BELL), rng.random() * d)
        return norm(x, 0.05)
    if kind == 'quake':  # grondement du séisme
        return norm(band(rng.standard_normal(n), 25, 220) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t)) + band(rng.standard_normal(n), 900, 3000) * 0.08, 0.35)
    if kind == 'snore':
        y = band(rng.standard_normal(n), 80, 400) * np.clip(np.sin(2 * np.pi * 0.7 * t), 0, 1) ** 2
        return norm(y, 0.12)
    if kind == 'metro':  # roulement + « tac-tac » des rails
        x += band(rng.standard_normal(n), 40, 500) * 0.5
        k = 0.3
        while k < d:
            for o in (0, 0.12): put(norm(band(rng.standard_normal(int(0.04 * SR)), 200, 2000) * env(int(0.04 * SR), 0.001, 0.012), 1.0), k + o)
            k += 0.9
        return norm(x, 0.09)
    if kind == 'baby':  # pleurs (voix synthétique qui monte et descend)
        y = np.zeros(n); k = 0.0
        while k < d - 0.3:
            m = int(0.7 * SR); tt = np.arange(m) / SR
            f = 480 + 180 * np.sin(np.pi * tt / 0.7) + 25 * np.sin(2 * np.pi * 7 * tt)
            ph = 2 * np.pi * np.cumsum(f) / SR
            w = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * np.sin(np.pi * tt / 0.7)
            i = int(k * SR); y[i:i + m] += w[:n - i]; k += 0.85
        return norm(y, 0.1)
    if kind == 'steps':
        k = 0.0
        while k < d: put(norm(band(rng.standard_normal(int(0.03 * SR)), 150, 1500) * env(int(0.03 * SR), 0.001, 0.01), 1.0), k); k += 0.35
        return norm(x, 0.07)
    if kind == 'drumroll':
        hits = np.zeros(n); k = 0.0
        while k < d - 0.2:
            put(norm(band(rng.standard_normal(int(0.03 * SR)), 100, 1500) * env(int(0.03 * SR), 0.001, 0.01), 0.5 * (0.3 + 0.7 * k / d)), k)
            k += max(0.05, 0.22 - 0.035 * k)
        return norm(x, 0.08)
    return x

def success():  # petit arpège qui monte
    out = np.zeros(int(0.9 * SR))
    for i, f in enumerate([784, 988, 1175, 1568]):
        y = tone(f, 0.5, 0.15, ((1, 1), (2, 0.3))); k = int(i * 0.07 * SR); out[k:k + len(y)] += y
    return norm(out, 0.2)

def crow_snd():  # « Croa ! croa ! »
    out = np.zeros(int(0.6 * SR))
    for o in (0, 0.3):
        tt = t_(0.22); f = 620 - 200 * tt / 0.22
        y = band(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + 0.3 * rng.standard_normal(len(tt)), 500, 2500) * np.sin(np.pi * tt / 0.22)
        i = int(o * SR); out[i:i + len(y)] += y
    return out

def main():
    cues = json.load(open(sys.argv[1])); out = sys.argv[2]; dur = float(sys.argv[3])
    mix = np.zeros(int(dur * SR) + SR)
    one = {'tick': tick, 'pop': pop, 'ding': ding, 'confetti': confetti, 'whoosh': whoosh, 'notif': notif,
           'strike': lambda: whoosh(0.22, 2500, 9000, 0.25),
           'stamp': lambda: norm(band(rng.standard_normal(int(0.25 * SR)), 40, 400) * env(int(0.25 * SR), 0.001, 0.06) + 0.6 * tone(70, 0.25, 0.08), 0.45),
           'success': success,
           'hanko': lambda: norm(band(rng.standard_normal(int(0.3 * SR)), 30, 600) * env(int(0.3 * SR), 0.001, 0.05) + tone(55, 0.3, 0.1), 0.55),
           'crow': lambda: norm(crow_snd(), 0.3),
           'doorchime': lambda: norm(tone(988, 0.9, 0.3, BELL) + np.r_[np.zeros(int(0.35 * SR)), tone(784, 0.55, 0.3, BELL)], 0.15)}
    for c in cues:
        y = one[c['type']]() if c['type'] in one else ambience(c['type'], c['end'] - c['t'], c['t'])
        if c['type'] not in one:  # fondu d'entrée et de sortie des ambiances
            f = min(len(y) // 2, int(0.3 * SR)); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
        i = int(c['t'] * SR); mix[i:i + len(y)] += y[:len(mix) - i]
    mix = mix[:int(dur * SR)]
    mix = np.tanh(mix * 1.2) / 1.2  # évite la saturation
    stereo = (np.repeat(mix[:, None], 2, axis=1) * 32767).astype(np.int16)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(stereo.tobytes())

main()
