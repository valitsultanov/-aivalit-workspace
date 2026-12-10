"""Synthesize THE GAME X sound kit (royalty-free, made from scratch): music bed + SFX -> public/sfx/*.wav"""
import numpy as np, wave, os
SR = 44100
OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'sfx')
rng = np.random.default_rng(7)

def save(name, x, stereo=False):
    x = np.clip(x / (np.max(np.abs(x)) + 1e-9) * 0.89, -1, 1)
    d = (x * 32767).astype(np.int16)
    with wave.open(os.path.join(OUT, name), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

def t(sec): return np.arange(int(SR * sec)) / SR
def env(n, a, r):
    e = np.ones(n); A = int(SR * a); R = int(SR * r)
    e[:A] = np.linspace(0, 1, A); e[-R:] *= np.exp(-np.linspace(0, 6, R)); return e
def lowpass(x, k):  # moving-average cascade
    for _ in range(3): x = np.convolve(x, np.ones(k) / k, mode='same')
    return x

# whoosh: noise band sweeping
n = t(0.45); x = rng.standard_normal(len(n))
x = lowpass(x, 6) - lowpass(x, 40); x *= np.sin(np.pi * n / n[-1]) ** 2
save('whoosh.wav', x)
# pop: pitched blip
n = t(0.18); f = 900 * np.exp(-n * 18) + 300
save('pop.wav', np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-n * 25))
# ding: loop closed (two bell partials)
n = t(0.9); save('ding.wav', (np.sin(2*np.pi*1318*n) + 0.5*np.sin(2*np.pi*1976*n) + 0.3*np.sin(2*np.pi*2637*n)) * np.exp(-n * 5))
# stamp: punchy thud + noise
n = t(0.35); save('stamp.wav', np.sin(2*np.pi*(60 + 120*np.exp(-n*30))*n) * np.exp(-n*12) + 0.4*lowpass(rng.standard_normal(len(n)), 3) * np.exp(-n*40))
# riser: hook build-up
n = t(1.4); f = 200 + 1400 * (n / n[-1]) ** 2
save('riser.wav', (np.sin(2*np.pi*np.cumsum(f)/SR) * 0.4 + 0.6 * lowpass(rng.standard_normal(len(n)), 4)) * (n / n[-1]) ** 2)
# type: soft key tick
n = t(0.05); save('tick.wav', rng.standard_normal(len(n)) * np.exp(-n * 120))

# music bed: 112 bpm, 8 bars, minor-ish pad + sub + kick + hat, loops seamlessly
bpm = 112; beat = 60 / bpm; bars = 8; L0 = int(SR * beat * 4 * bars); L = L0 + SR * 2; bed = np.zeros(L)
def add(sig, at):
    i = int(at * SR); j = min(L, i + len(sig)); bed[i:j] += sig[:j - i]
kick_n = t(0.4); kick = np.sin(2*np.pi*np.cumsum(45 + 110*np.exp(-kick_n*25))/SR) * np.exp(-kick_n*9)
hat_n = t(0.06); hat = (lowpass(rng.standard_normal(len(hat_n)), 1) - lowpass(rng.standard_normal(len(hat_n)), 4)) * np.exp(-hat_n*70)
chords = [[110, 130.8, 164.8], [87.3, 110, 130.8], [65.4, 98, 130.8], [98, 123.5, 146.8]]  # Am F C G
for b in range(bars):
    ch = chords[b % 4]; n = t(beat * 4 + 0.9)
    e = np.minimum(1, n / 0.25) * np.clip((beat * 4 + 0.9 - n) / 0.9, 0, 1)
    pad = sum(np.sin(2*np.pi*f2*n) + 0.3*np.sin(2*np.pi*f2*2.003*n) for f2 in ch) * e * 0.12
    sub = np.sin(2*np.pi*ch[0]/2*n) * e * 0.35
    add(pad + sub, b * beat * 4)
    if b == 0:  # wrap the tail of the last bar into the start for a seamless loop
        pass
    for q in range(4):
        add(kick * 0.8, (b * 4 + q) * beat)
        add(hat * 0.25, (b * 4 + q + 0.5) * beat)
    # arp pluck
    for s in range(8):
        n2 = t(0.25); add(np.sin(2*np.pi*ch[s % 3]*4*n2) * np.exp(-n2*14) * 0.08, (b * 4 + s * 0.5) * beat)
bed[:L - L0] += bed[L0:]; bed = bed[:L0]
save('bed.wav', bed)
print('ok', sorted(os.listdir(OUT)))
