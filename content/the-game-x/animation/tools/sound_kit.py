"""THE GAME X sound kit v2: earshot sounds (learned from public-domain recordings) -> public/sfx/*.wav
Run with the earshot venv:  ~/.venvs/earshot/bin/python -I tools/sound_kit.py
Needs audio_src/earshot/*.wav made by `earshot make --sound <family/name> --lufs -16` (see README in this folder)."""
import os, numpy as np, soundfile as sf, soxr
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'audio_src', 'earshot')
OUT = os.path.join(HERE, '..', 'public', 'sfx')
SR = 44100

def load(name):
    x, sr = sf.read(os.path.join(SRC, name + '.wav'), always_2d=True)
    x = x.mean(1)
    return soxr.resample(x, sr, SR) if sr != SR else x

def fade(x, a=0.004, r=0.03):
    x = x.copy(); A, R = int(SR * a), int(SR * r)
    if A: x[:A] *= np.linspace(0, 1, A)
    if R: x[-R:] *= np.linspace(1, 0, R)
    return x

def save(name, x, peak=0.89):
    x = x / (np.abs(x).max() + 1e-9) * peak
    sf.write(os.path.join(OUT, name), x.astype(np.float32), SR, subtype='PCM_16')

def cut(x, start, end=None):
    return x[int(start * SR): int(end * SR) if end else None]

# one-shots. Sync points measured in the source files: swoosh peak 0.853 s, rise_reverse peak 1.338 s.
save('whoosh.wav', fade(cut(load('swoosh_in'), 0.70), 0.02, 0.05))          # peak lands ~0.15 s after the cut
save('pop.wav', fade(load('pop_mouth'), 0, 0.05))
save('ding.wav', fade(load('coin_bright'), 0, 0.08))
_s, _b = load('stamp_press'), load('boom_deep')
_n = max(len(_s), len(_b)); save('stamp.wav', fade(np.pad(_s, (0, _n - len(_s))) * 0.8 + np.pad(_b, (0, _n - len(_b))) * 0.5, 0, 0.04))
save('riser.wav', fade(load('rise_reverse'), 0.05, 0.01))                    # peak at 1.338 s
save('tick.wav', fade(load('tick_wood'), 0, 0.02), peak=0.7)
save('impact.wav', fade(load('boom_deep'), 0, 0.03))
save('logo.wav', fade(load('logo_duo'), 0, 0.3))

# music bed: 112 bpm, 8 bars, Am-F-C-G pad + sub + arp (synth) over an earshot drum-machine groove; seamless loop
bpm = 112; beat = 60 / bpm; bars = 8; L0 = int(SR * beat * 4 * bars); L = L0 + SR * 2
bed = np.zeros(L)
def add(sig, at, g=1.0):
    i = int(at * SR); j = min(L, i + len(sig)); bed[i:j] += sig[:j - i] * g
def t(sec): return np.arange(int(SR * sec)) / SR
kick, snare, hat, clap = (load(n) for n in ('kick_electro', 'snare_electro', 'hat_electro', 'clap_electro'))
kick = fade(kick[:int(SR * 0.45)], 0, 0.1)
chords = [[110, 130.8, 164.8], [87.3, 110, 130.8], [65.4, 98, 130.8], [98, 123.5, 146.8]]  # Am F C G
for b in range(bars):
    ch = chords[b % 4]; n = t(beat * 4 + 0.9)
    e = np.minimum(1, n / 0.25) * np.clip((beat * 4 + 0.9 - n) / 0.9, 0, 1)
    pad = sum(np.sin(2*np.pi*f*n) + 0.3*np.sin(2*np.pi*f*2.003*n) for f in ch) * e * 0.10
    sub = np.sin(2*np.pi*ch[0]/2*n) * e * 0.22
    add(pad + sub, b * beat * 4)
    for s in range(8):
        n2 = t(0.25); add(np.sin(2*np.pi*ch[s % 3]*4*n2) * np.exp(-n2*14) * 0.06, (b * 4 + s * 0.5) * beat)
    q0 = b * 4
    for k in (0, 2.5, 2) if b % 2 else (0, 2):   # four-on-the-floor feel without crowding the voice
        add(kick, (q0 + k) * beat, 0.55)
    for k in (1, 3):
        add(snare, (q0 + k) * beat, 0.22); add(clap, (q0 + k) * beat + 0.004, 0.16)
    for s in range(8):
        add(hat, (q0 + s * 0.5) * beat, 0.10 if s % 2 else 0.06)
    if b == bars - 1:                            # small fill into the loop point
        for s in range(4):
            add(snare, (q0 + 3 + s * 0.25) * beat, 0.08 + 0.04 * s)
bed[:L - L0] += bed[L0:]; bed = bed[:L0]
save('bed.wav', bed, peak=0.8)
print('ok', sorted(os.listdir(OUT)))
