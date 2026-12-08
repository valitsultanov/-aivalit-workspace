#!/usr/bin/env python3
"""Assemble a UGC talking-head short: presenter takes + hologram cut-ins (J-cut, presenter audio keeps
running) + word-by-word serif captions aligned to the speech, optional end CTA pill.

Usage: python3 ugc_build.py spec.json

spec:
{
 "out": "ugc.mp4",
 "takes": [ {"src": "a.mp4", "start": 0, "end": 26.5, "text": "If your baby *screams* ..."}, ... ],
 "cutins": [ {"take": 0, "at": 17.2, "dur": 3.5, "src": "holo.mp4", "start": 0.5} ],   # 'at' = seconds inside that take
 "cta": {"t_from_end": 6.0, "text": "Comment GAS for the guide"},
 "label": "AI-generated presenter"       # optional small corner label
}
Words wrapped in *asterisks* are shown orange. The text should be what is actually said; the captions are
distributed over the voiced parts of the take's audio (no speech-recognition model needed).
"""
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920


def run(cmd):
    subprocess.run(cmd, check=True)


def voiced_frames(path, start, end, hop=0.01):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-to", str(end), "-i", path,
                          "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = int(16000 * hop)
    fr = y[: len(y) // n * n].reshape(-1, n)
    db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-6)
    thr = max(np.percentile(db, 30), db.max() - 35)
    v = db > thr
    # close tiny gaps (< 120 ms) so words aren't chopped
    gap = 0
    for i in range(len(v)):
        if v[i]:
            if 0 < gap < 12:
                v[i - gap:i] = True
            gap = 0
        else:
            gap += 1
    return v, hop


def align(words, v, hop):
    weights = np.array([len(w.strip("*.,!?…\"")) + 2.5 for w in words], float)
    idx = np.flatnonzero(v)
    if len(idx) == 0:
        return []
    cum = np.concatenate([[0], np.cumsum(weights)]) / weights.sum() * len(idx)
    out = []
    for k, w in enumerate(words):
        a = idx[min(int(cum[k]), len(idx) - 1)]
        b = idx[min(int(cum[k + 1]) - 1, len(idx) - 1)]
        out.append((w, a * hop, (b + 1) * hop))
    return out


def ass_time(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def main():
    sp = os.path.abspath(sys.argv[1]); base = os.path.dirname(sp)
    S = json.load(open(sp))
    P = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
    tmp = os.path.join(base, "_ugc_tmp"); os.makedirs(tmp, exist_ok=True)
    parts, events, t0 = [], [], 0.0
    for i, tk in enumerate(S["takes"]):
        src, a, b = P(tk["src"]), tk.get("start", 0), tk["end"]
        dur = b - a
        # base take, normalised to 1080x1920
        base_mp4 = os.path.join(tmp, f"take{i}.mp4")
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1"
        cut = [c for c in S.get("cutins", []) if c["take"] == i]
        inputs = ["-ss", str(a), "-to", str(b), "-i", src]
        fc = f"[0:v]{vf}[v0]"
        last = "v0"
        for j, c in enumerate(cut):
            inputs += ["-ss", str(c.get("start", 0)), "-t", str(c["dur"]), "-i", P(c["src"])]
            k = j + 1
            fc += (f";[{k}:v]split[c{k}a][c{k}b];[c{k}a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.25[bg{k}]"
                   f";[c{k}b]scale={W}:-2[fg{k}];[bg{k}][fg{k}]overlay=0:(H-h)/2,fps=30,setpts=PTS-STARTPTS+{c['at']}/TB[ci{k}]"
                   f";[{last}][ci{k}]overlay=0:0:enable='between(t,{c['at']},{c['at'] + c['dur']})':eof_action=pass[v{k}]")
            last = f"v{k}"
        run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", f"[{last}]", "-map", "0:a",
             "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-ar", "48000", "-ac", "2", base_mp4])
        parts.append(base_mp4)
        v, hop = voiced_frames(src, a, b)
        if tk.get("lines"):
            # [{"t0","t1","text"}] in seconds of the source clip: align words inside each line only
            al = []
            for ln in tk["lines"]:
                i0 = max(0, int((ln["t0"] - a) / hop)); i1 = min(len(v), int((ln["t1"] - a) / hop))
                sub = v.copy(); sub[:i0] = False; sub[i1:] = False
                if not sub.any():
                    sub[i0:i1] = True
                al += align(ln["text"].split(), sub, hop)
        else:
            al = align(tk["text"].split(), v, hop)
        # chunk into groups of up to 3 words, break at punctuation
        chunk = []
        def flush():
            if chunk:
                txt = " ".join(w for w, _, _ in chunk)
                events.append((t0 + chunk[0][1], t0 + chunk[-1][2], txt))
                chunk.clear()
        for w, s, e in al:
            chunk.append((w, s, e))
            if len(chunk) == 3 or w[-1] in ".,!?…":
                flush()
        flush()
        t0 += dur
    total = t0
    # captions
    def col(s):
        out, on = "", False
        for ch in s:
            if ch == "*":
                out += "{\\c&H3C8CFF&}" if not on else "{\\c&HFFFFFF&}"; on = not on
            else:
                out += ch
        return out
    ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Word,Instrument Serif,118,&H00FFFFFF,&H00FFFFFF,&H00141414,&H80000000,0,0,0,0,100,100,0,0,1,5,2,5,60,60,0,1
Style: CTA,Inter,58,&H00FFFFFF,&H00FFFFFF,&H003C8CFF,&H003C8CFF,-1,0,0,0,100,100,0,0,3,18,0,2,60,60,230,1
Style: Lbl,Inter,26,&H99FFFFFF,&H99FFFFFF,&H64000000,&H64000000,0,0,0,0,100,100,0,0,3,6,0,9,40,40,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    for k, (s, e, txt) in enumerate(events):
        nxt = events[k + 1][0] if k + 1 < len(events) else e + 0.3
        e2 = min(max(e, s + 0.25), nxt)
        ass += f"Dialogue: 0,{ass_time(s)},{ass_time(e2)},Word,,0,0,0,,{{\\pos({W//2},{int(H*0.60)})\\fad(30,0)}}{col(txt)}\n"
    if S.get("cta"):
        ass += f"Dialogue: 1,{ass_time(total - S['cta']['t_from_end'])},{ass_time(total)},CTA,,0,0,0,,{col(S['cta']['text'])}\n"
    if S.get("label"):
        ass += f"Dialogue: 1,{ass_time(0)},{ass_time(total)},Lbl,,0,0,0,,{S['label']}\n"
    assp = os.path.join(tmp, "cap.ass"); open(assp, "w").write(ass)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    joined = os.path.join(tmp, "joined.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])
    fonts = os.path.join(HERE, "fonts")
    out = P(S["out"])
    run(["ffmpeg", "-v", "error", "-y", "-i", joined, "-vf", f"ass={assp}:fontsdir={fonts}",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    print(f"wrote {out} ({total:.1f}s)")


if __name__ == "__main__":
    main()
