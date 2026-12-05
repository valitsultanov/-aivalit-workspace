#!/usr/bin/env python3
"""Build a vertical 9:16 'story + anatomy' short from a JSON spec.

Usage: python3 combo.py spec.json

Spec keys (paths are relative to the spec file unless absolute):
  out        output mp4
  src_dir    folder with the source clips (default: spec folder)
  music      music file (optional), music_vol (default 0.55)
  segments   list of {src, start, dur, layout, audio, y, crop, w}
             layout: "full"  - fill 1080x1920
                     "box"   - scale to width w (default 1080), place at y over a blurred copy
                     "crop"  - crop (ffmpeg w:h:x:y) then like box
             audio:  volume of the clip's own sound (0 = mute)
             flash:  true -> short white flash at the start of the segment
  captions   list of {t0, t1, text, style}  style: Top | Bot | CTA | Note | Big
  hud        list of {t0, t1, kicker, title, y}   anatomy-style chapter title (mono kicker + serif title)
  callouts   list of {t0, t1, x, y, lx, ly, label}  dot at (x,y), label pill at (lx,ly), line between
  numbers    list of {t0, t1, x, y, text}  big orange mono number (e.g. "20 teeth")
  progress   true -> thin orange progress bar at the very top
"""
import json, math, os, subprocess, sys

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
ORANGE = "&H3C8CFF&"  # BGR of #FF8C3C


def ts(t):
    t = max(0.0, t)
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def esc(s):
    return s.replace("\n", "\\N")


def colorize(s):
    # *word* -> orange
    out, on = "", False
    for ch in s:
        if ch == "*":
            out += "{\\c" + ("&HFFFFFF&" if on else ORANGE) + "}"
            on = not on
        else:
            out += ch
    return out


HEADER = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Top,Inter,78,&H00FFFFFF,&H00FFFFFF,&H00201814,&H96000000,-1,0,0,0,100,100,0,0,1,5,3,8,70,70,250,1
Style: Big,Inter,96,&H00FFFFFF,&H00FFFFFF,&H00201814,&H96000000,-1,0,0,0,100,100,0,0,1,6,3,8,60,60,230,1
Style: Bot,Inter,64,&H00FFFFFF,&H00FFFFFF,&H00201814,&H96000000,-1,0,0,0,100,100,0,0,1,4,2,2,60,60,70,1
Style: CTA,Inter,58,&H00FFFFFF,&H00FFFFFF,&H003080F0,&H00000000,-1,0,0,0,100,100,0,0,3,18,0,2,80,80,200,1
Style: Note,Inter,34,&H00FFFFFF,&H00FFFFFF,&H00201814,&H96000000,0,0,0,0,100,100,0,0,1,2,1,2,60,60,120,1
Style: Kicker,JetBrains Mono,34,&H003C8CFF,&H003C8CFF,&H00141414,&H80000000,-1,0,0,0,100,100,3,0,1,2,1,7,0,0,0,1
Style: HTitle,Instrument Serif,84,&H00FFFFFF,&H00FFFFFF,&H00141414,&H80000000,0,0,0,0,100,100,0,0,1,2,2,7,0,0,0,1
Style: Label,JetBrains Mono,34,&H00FFFFFF,&H00FFFFFF,&H00141414,&H00000000,-1,0,0,0,100,100,2,0,3,10,0,5,0,0,0,1
Style: Num,JetBrains Mono,140,&H003C8CFF,&H003C8CFF,&H00141414,&H00000000,-1,0,0,0,100,100,0,0,3,14,0,5,0,0,0,1
Style: Draw,Inter,20,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def line_shape(x1, y1, x2, y2, th=2.5):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L * th / 2, dx / L * th / 2
    p = [(x1 + nx, y1 + ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)]
    return "m {:.0f} {:.0f} l {:.0f} {:.0f} {:.0f} {:.0f} {:.0f} {:.0f}".format(*[c for pt in p for c in pt])


def circle(r):
    k = 0.5523 * r
    return (f"m 0 {-r} b {k:.1f} {-r} {r} {-k:.1f} {r} 0 b {r} {k:.1f} {k:.1f} {r} 0 {r} "
            f"b {-k:.1f} {r} {-r} {k:.1f} {-r} 0 b {-r} {-k:.1f} {-k:.1f} {-r} 0 {-r}")


def build_ass(spec, path):
    ev = []
    for c in spec.get("captions", []):
        fad = c.get("fad", "{\\fad(150,100)}")
        ev.append(f"Dialogue: 2,{ts(c['t0'])},{ts(c['t1'])},{c.get('style','Top')},,0,0,0,,{fad}{colorize(esc(c['text']))}")
    for h in spec.get("hud", []):
        y = h.get("y", 300); x = h.get("x", 50)
        ev.append(f"Dialogue: 1,{ts(h['t0'])},{ts(h['t1'])},Kicker,,0,0,0,,{{\\pos({x},{y})\\fad(200,150)}}{esc(h['kicker'])}")
        ev.append(f"Dialogue: 1,{ts(h['t0']+0.1)},{ts(h['t1'])},HTitle,,0,0,0,,{{\\pos({x},{y+40})\\fad(250,150)}}{esc(h['title'])}")
    for c in spec.get("callouts", []):
        t0, t1 = c["t0"], c["t1"]
        x, y, lx, ly = c["x"], c["y"], c["lx"], c["ly"]
        ev.append(f"Dialogue: 1,{ts(t0)},{ts(t1)},Draw,,0,0,0,,{{\\pos(0,0)\\fad(250,150)\\c&HFFFFFF&\\alpha&H30&\\p1}}{line_shape(x, y, lx, ly)}{{\\p0}}")
        ev.append(f"Dialogue: 1,{ts(t0)},{ts(t1)},Draw,,0,0,0,,{{\\pos({x},{y})\\an7\\fad(150,150)\\bord3\\3c&H141414&\\c{ORANGE}\\p1}}{circle(9)}{{\\p0}}")
        ev.append(f"Dialogue: 1,{ts(t0)},{ts(t1)},Draw,,0,0,0,,{{\\pos({x},{y})\\an7\\fad(150,150)\\c{ORANGE}\\alpha&HA0&\\t(0,600,\\fscx250\\fscy250\\alpha&HFF&)\\p1}}{circle(9)}{{\\p0}}")
        ev.append(f"Dialogue: 3,{ts(t0+0.15)},{ts(t1)},Label,,0,0,0,,{{\\pos({lx},{ly})\\fad(200,150)}}{esc(c['label'])}")
    for n in spec.get("numbers", []):
        ev.append(f"Dialogue: 3,{ts(n['t0'])},{ts(n['t1'])},Num,,0,0,0,,{{\\pos({n['x']},{n['y']})\\fad(150,150)\\fscx60\\fscy60\\t(0,220,\\fscx100\\fscy100)}}{esc(n['text'])}")
    ev += spec.get("_extra", [])
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEADER + "\n".join(ev) + "\n")


def has_audio(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    return bool(r.stdout.strip())


def main(spec_path):
    spec = json.load(open(spec_path))
    base = os.path.dirname(os.path.abspath(spec_path))
    rel = lambda p, d=base: p if os.path.isabs(p) else os.path.join(d, p)
    src_dir = rel(spec.get("src_dir", "."))
    out = rel(spec["out"])
    ass = os.path.splitext(out)[0] + ".ass"
    total_est = sum(s["dur"] for s in spec["segments"])
    if spec.get("progress", True):
        spec.setdefault("_extra", []).append(
            f"Dialogue: 4,{ts(0)},{ts(total_est)},Draw,,0,0,0,,{{\\pos(0,0)\\an7\\c{ORANGE}\\fscx0\\t(0,{int(total_est*1000)},\\fscx100)\\p1}}m 0 0 l {W} 0 {W} 8 0 8{{\\p0}}")
    build_ass(spec, ass)

    inputs, fc, vlabels, alabels = [], [], [], []
    t = 0.0
    blur = "scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,eq=brightness={b}"
    for i, s in enumerate(spec["segments"]):
        p = rel(s["src"], src_dir)
        st, du = s.get("start", 0), s["dur"]
        sp = s.get("speed", 1.0)          # <1 = slow motion; dur is the OUTPUT length
        is_img = p.lower().endswith((".png", ".jpg", ".jpeg"))
        inputs += (["-loop", "1", "-t", str(du + 0.5), "-i", p] if is_img else ["-i", p])
        lay = s.get("layout", "full")
        if is_img:
            trim = f"[{i}:v]fps={FPS},trim=0:{du},setpts=PTS-STARTPTS"
        else:
            trim = f"[{i}:v]trim={st}:{st+du*sp},setpts=(PTS-STARTPTS)/{sp}"
        if s.get("zoom"):                 # Ken Burns: {"to":1.25,"x":0.5,"y":0.6} (focus point, 0..1)
            z = s["zoom"]; zt = z.get("to", 1.2); fx, fy = z.get("x", 0.5), z.get("y", 0.5)
            n = int(du * FPS)
            trim += (f",fps={FPS},scale=iw*2:ih*2,zoompan=z='1+({zt}-1)*on/{n}':x='(iw-iw/zoom)*{fx}':y='(ih-ih/zoom)*{fy}'"
                     f":d=1:fps={FPS}:s=WIDTHxHEIGHT")
        if lay == "full":
            fc.append(f"{trim},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,format=yuv420p[v{i}]")
        else:
            w = s.get("w", W); y = s.get("y", 285)
            pre = f",crop={s['crop']}" if lay == "crop" else ""
            fc.append(f"{trim},fps={FPS},split[a{i}][b{i}];[a{i}]{blur.format(W=W, H=H, b=s.get('bg', -0.12))}[bg{i}];"
                      f"[b{i}]{pre.lstrip(',') + ',' if pre else ''}scale={w}:-2[fg{i}];[bg{i}][fg{i}]overlay=({W}-w)/2:{y},setsar=1,format=yuv420p[v{i}]")
        if "WIDTHxHEIGHT" in fc[-1]:
            # zoompan output size = source size (probe)
            r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().split(",")
            fc[-1] = fc[-1].replace("WIDTHxHEIGHT", f"{r[0]}x{r[1]}")
        if s.get("flash"):
            fc[-1] = fc[-1][: -len(f"[v{i}]")] + f",fade=t=in:st=0:d=0.35:color=white[v{i}]"
        vlabels.append(f"[v{i}]")
        vol = s.get("audio", 0)
        if vol and not is_img and has_audio(p) and sp == 1.0:
            ms = int(t * 1000)
            fc.append(f"[{i}:a]atrim={st}:{st+du},asetpts=PTS-STARTPTS,volume={vol},afade=t=in:d=0.15,afade=t=out:st={max(0, du-0.4)}:d=0.4,adelay={ms}:all=1[au{i}]")
            alabels.append(f"[au{i}]")
        t += du
    total = t
    fontsdir = os.path.join(HERE, "fonts")
    vf = f"{''.join(vlabels)}concat=n={len(vlabels)}:v=1:a=0"
    vf += f",ass={ass}:fontsdir={fontsdir}[vout]"
    fc.append(vf)
    n_in = len(spec["segments"])
    if spec.get("music"):
        inputs += ["-i", rel(spec["music"])]
        mv = spec.get("music_vol", 0.55)
        fc.append(f"[{n_in}:a]atrim=0:{total},volume={mv},afade=t=in:d=0.3,afade=t=out:st={total-1.5}:d=1.5[mus]")
        alabels.append("[mus]")
    if alabels:
        fc.append(f"{''.join(alabels)}amix=inputs={len(alabels)}:normalize=0:duration=longest,atrim=0:{total},loudnorm=I=-14:TP=-1.5[aout]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[vout]"]
    if alabels:
        cmd += ["-map", "[aout]", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(f"wrote {out} ({total:.1f}s)")


if __name__ == "__main__":
    main(sys.argv[1])
