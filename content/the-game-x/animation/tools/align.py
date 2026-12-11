"""Line timings for voiceovers.
Text is split into phrases at punctuation; audio into speech segments at pauses.
A monotonic DP matches groups of phrases to groups of segments by duration, so
each line starts exactly at a detected pause. Writes src/vo-timing.json."""
import json, re, subprocess, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = {e['id']: e for e in json.load(open(os.path.join(ROOT, '../explainers/explainers.json')))}

def segments(path):
    err = subprocess.run(['ffmpeg', '-i', path, '-af', 'silencedetect=noise=-35dB:d=0.09', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]
    e = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                               capture_output=True, text=True).stdout)
    if len(e) < len(s): e.append(dur)
    segs, t = [], 0.0
    for a, b in zip(s, e):
        if a - t > 0.05: segs.append((t, a))
        t = b
    if dur - t > 0.05: segs.append((t, dur))
    # breaths / clicks shorter than 0.16 s are not words: fold them into silence
    segs = [x for x in segs if x[1] - x[0] >= 0.16]
    return segs, dur

def weight(txt):
    w = re.findall(r"[A-Za-z0-9']+", txt)
    return sum(1 + len(x) / 3.2 for x in w) + 3 * len(re.findall(r'\d', txt)) or 1

def phrases(lines):
    out = []  # (line_index, weight, strong_end)
    for i, l in enumerate(lines):
        parts = [p for p in re.split(r'(?<=[.?!…:;,—–])\s+|\s+[—–]\s+', l) if p.strip()]
        for k, p in enumerate(parts):
            strong = bool(re.search(r'[.?!…:]["”’)]*$', p.strip())) or k == len(parts) - 1
            out.append((i, weight(p), strong))
    return out

def align(vid, path):
    lines = [l['vo'] for l in data[vid]['lines']]
    segs, dur = segments(path)
    P = phrases(lines)
    M, N = len(P), len(segs)
    rate = sum(b - a for a, b in segs) / sum(p[1] for p in P)
    INF = 1e18
    f = [[INF] * (N + 1) for _ in range(M + 1)]
    bk = [[None] * (N + 1) for _ in range(M + 1)]
    f[0][0] = 0
    for i in range(M + 1):
        for j in range(N + 1):
            if f[i][j] >= INF: continue
            for di in range(1, 6):
                if i + di > M: break
                grp = P[i:i + di]
                # merging phrases across a strong end (sentence) is unlikely; across a line is forbidden
                if len({g[0] for g in grp}) > 1: break
                pen_p = sum(2.0 if g[2] else 0.4 for g in grp[:-1])
                pw = sum(g[1] for g in grp) * rate
                for dj in range(1, 6):
                    if j + dj > N: break
                    sd = segs[j + dj - 1][1] - segs[j][0]
                    cost = f[i][j] + abs(sd - pw) + pen_p + 0.6 * (dj - 1)
                    if cost < f[i + di][j + dj]:
                        f[i + di][j + dj] = cost; bk[i + di][j + dj] = (i, j)
    if f[M][N] >= INF:
        return None, dur
    starts = {}
    i, j = M, N
    while i > 0:
        pi, pj = bk[i][j]
        starts[P[pi][0]] = segs[pj][0]  # earliest phrase of line wins (walk goes backwards)
        i, j = pi, pj
    st = [max(0.0, starts[k] - 0.06) for k in range(len(lines))]
    st[0] = 0.0
    return {'starts': [round(x, 3) for x in st], 'end': round(segs[-1][1], 3), 'dur': round(dur, 3)}, dur

out = {}
files = sorted(glob.glob(os.path.join(ROOT, 'public/vo/TGX-*.mp3')))
bad = []
for p in files:
    vid = os.path.basename(p)[:-4]
    r, dur = align(vid, p)
    if r is None:
        bad.append(vid); continue
    out[vid] = r
    if '-v' in sys.argv: print(vid, r['starts'], r['end'])
json.dump(out, open(os.path.join(ROOT, 'src/vo-timing.json'), 'w'))
print('aligned', len(out), 'failed', bad)
