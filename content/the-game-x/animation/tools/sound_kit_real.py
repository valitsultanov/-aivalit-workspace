"""THE GAME X sound kit v3: real, professionally recorded sounds and a licensed music track -> public/sfx/*.wav

Every sound here is a real recording from Mixkit (Mixkit Sound Effects Free License / Mixkit Stock Music Free
License: free for commercial and non-commercial video, no attribution required, the raw files may not be
redistributed on their own). The recordings are therefore NOT committed: this script downloads them into
audio/assets/ (gitignored) and writes the trimmed kit into public/sfx/ (gitignored too).
Code only trims, fades and levels; it never generates a sound.

Run with the earshot venv:  /home/user/.venvs/earshot/bin/python -I tools/sound_kit_real.py
Each pick passed `earshot realness` ("real or pro-produced", or "uncertain" leaning real; see CREDITS.md)
and was chosen with `earshot rank` against the slot's description.
"""
import json, os, subprocess, urllib.request, time
import numpy as np, soundfile as sf, soxr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
ASSETS = os.path.join(ROOT, 'audio', 'assets')
OUT = os.path.join(ROOT, 'public', 'sfx')
SR = 44100

# slot -> (category, mixkit id, slug, kind)
PICKS = {
    'whoosh':  ('motion', 1491, 'arrow-whoosh', 'sfx'),
    'whoosh2': ('motion', 3115, 'fast-transitions-swoosh', 'sfx'),
    'whoosh3': ('motion', 1492, 'cinematic-whoosh-fast', 'sfx'),
    'riser':   ('motion', 790, 'cinematic-trailer-riser', 'sfx'),
    'impact':  ('impacts', 2909, 'cool-impact-trailer', 'sfx'),
    'hit_end': ('impacts', 563, 'drum-deep-impact', 'sfx'),
    'stamp':   ('impacts', 2182, 'wood-hard-hit', 'sfx'),
    'pop':     ('ui', 2356, 'dry-pop-up', 'sfx'),
    'ding':    ('ui', 1791, 'cooking-bell-ding', 'sfx'),
    'tick':    ('ui', 2857, 'gear-fast-lock-tap', 'sfx'),
    'logo':    ('ui', 2063, 'completion-of-a-level', 'sfx'),
    'bed':     ('music', 175, 'digital-clouds', 'music'),
}
# per-slot: max length (s), fade-out (s), peak (linear)
SHAPE = {
    'whoosh': (0.9, 0.08, 0.89), 'whoosh2': (0.9, 0.08, 0.89), 'whoosh3': (0.9, 0.08, 0.89),
    'riser': (3.0, 0.02, 0.89), 'impact': (3.0, 0.8, 0.89), 'hit_end': (1.6, 0.4, 0.89),
    'stamp': (0.8, 0.08, 0.89), 'pop': (0.5, 0.05, 0.8), 'ding': (1.6, 0.3, 0.8),
    'tick': (0.25, 0.03, 0.7), 'logo': (2.6, 0.4, 0.85),
}


def path(slot):
    cat, i, slug, kind = PICKS[slot]
    ext = 'mp3' if kind == 'music' else 'wav'
    return os.path.join(ASSETS, cat, f'mk-{i}_{slug}.{ext}')


def fetch(slot):
    cat, i, slug, kind = PICKS[slot]
    p = path(slot)
    if os.path.exists(p) and os.path.getsize(p) > 0:
        return p
    os.makedirs(os.path.dirname(p), exist_ok=True)
    url = (f'https://assets.mixkit.co/music/{i}/{i}.mp3' if kind == 'music'
           else f'https://assets.mixkit.co/active_storage/sfx/{i}/{i}.wav')
    urllib.request.urlretrieve(url, p)
    time.sleep(0.5)
    return p


def load(p, mono=True):
    if p.endswith('.mp3'):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    else:
        x, sr = sf.read(p, always_2d=True)
        if x.shape[1] == 1:
            x = np.repeat(x, 2, 1)
        if sr != SR:
            x = soxr.resample(x, sr, SR)
    return x.mean(1, keepdims=True).repeat(2, 1) if mono else x


def env(x, win=0.01):
    n = int(SR * win)
    e = np.sqrt(np.convolve((x ** 2).mean(1), np.ones(n) / n, 'same'))
    return e


def onset(x, rel_db=-36):
    e = env(x, 0.003)
    thr = e.max() * 10 ** (rel_db / 20)
    i = int(np.argmax(e > thr))
    return max(0, i - int(SR * 0.004))


def fade(x, a=0.003, r=0.05):
    x = x.copy()
    A, R = int(SR * a), min(len(x), int(SR * r))
    if A:
        x[:A] *= np.linspace(0, 1, A)[:, None]
    if R:
        x[-R:] *= np.linspace(1, 0, R)[:, None] ** 2
    return x


def save(name, x, peak):
    x = x / (np.abs(x).max() + 1e-9) * peak
    sf.write(os.path.join(OUT, name + '.wav'), x.astype(np.float32), SR, subtype='PCM_16')


def main():
    os.makedirs(OUT, exist_ok=True)
    sync = {}
    for slot, (maxlen, fo, pk) in SHAPE.items():
        x = load(fetch(slot), mono=slot not in ('riser', 'impact', 'hit_end', 'logo', 'ding'))
        if slot.startswith('whoosh'):
            # keep the apex 0.12 s after the cut so it lands just after the line's first frame
            apex = int(np.argmax(env(x, 0.02)))
            s = max(0, apex - int(SR * 0.12))
        elif slot == 'riser':
            apex = int(np.argmax(env(x, 0.005)))   # the build peaks at its very end
            s = max(0, apex - int(SR * 1.25))
        else:
            s = onset(x)
        y = x[s:s + int(SR * maxlen)]
        y = fade(y, 0.002 if slot not in ('riser',) and not slot.startswith('whoosh') else 0.03, fo)
        save(slot, y, pk)
        if slot == 'riser':
            y = y[:int(SR * 1.27)]
        # sync point: whooshes -> loudness apex; hits -> the transient (5 ms peak in the first 0.6 s)
        w = 0.02 if slot.startswith('whoosh') or slot == 'riser' else 0.005
        lim = len(y) if slot.startswith('whoosh') or slot in ('riser', 'logo') else int(SR * 0.6)
        sync[slot] = {'apex_s': round(int(np.argmax(env(y, w)[:lim])) / SR, 3), 'len_s': round(len(y) / SR, 3)}

    # music: the track's own ending (a hard stop on a bar line) is the end of every video,
    # so each video plays the last N seconds of the track (startFrom computed in Explainer.tsx).
    m = load(fetch('bed'), mono=False)
    e = 20 * np.log10(env(m, 0.01) + 1e-9)
    # the stop: the first moment after 60 s where the level stays 30 dB down for half a second
    W = int(SR * 0.5)
    quiet = e < -30
    stop = next(i for i in range(int(SR * 60), len(e) - W, int(SR * 0.01)) if quiet[i:i + W].all())
    m = m[:stop + int(SR * 0.25)]          # keep the natural decay after the stop
    m = fade(m, 0, 0.2)
    lufs_target = 10 ** (-1.0 / 20)
    m = m / (np.abs(m).max() + 1e-9) * lufs_target
    sf.write(os.path.join(OUT, 'bed.wav'), m.astype(np.float32), SR, subtype='PCM_16')
    sync['bed'] = {'stop_s': round(stop / SR, 3)}
    with open(os.path.join(ROOT, 'src', 'sfx-sync.json'), 'w') as f:
        json.dump(sync, f, indent=1)
    print(json.dumps(sync, indent=1))


if __name__ == '__main__':
    main()
