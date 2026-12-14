# "One second before" safety reel builder.
# Usage: python3 danger_build.py spec.json
# segs may carry "vid" (one clip: plays, then freezes + flash + boom) or "vids" (fast montage).
# spec: {"out":..., "word":"SAFE", "bed":drone.mp3, "riser":..., "boom":...,
#        "segs":[{"img":..., "voice":..., "kind":"hook|mistake|end", "label":..., "title":..., "fix":...}]}
import json, subprocess, sys, os
S = json.load(open(sys.argv[1]))
W, H, FPS = 1080, 1920, 30
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
TMP = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "_danger_tmp")
os.makedirs(TMP, exist_ok=True)

def run(c): subprocess.run(c, check=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]).decode())
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def esc(s): return s.replace("{","(").replace("}",")")

HEAD = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Label,Inter,54,&H00FFFFFF,&H00FFFFFF,&H002020E0,&H002020E0,-1,0,0,0,100,100,2,0,3,16,0,8,60,60,250,1
Style: Title,Inter,92,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,8,70,70,360,1
Style: Hook,Inter,120,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,-1,0,0,0,100,100,0,0,1,8,3,8,60,60,300,1
Style: Fix,Inter,70,&H00FFFFFF,&H00FFFFFF,&H0050B030,&H0050B030,-1,0,0,0,100,100,0,0,3,20,0,2,70,70,300,1
Style: Tag,Inter,62,&H00FFFFFF,&H00FFFFFF,&H002020E0,&H002020E0,-1,0,0,0,100,100,0,0,3,18,0,2,70,70,520,1
Style: Small,Inter,64,&H00FFFFFF,&H00FFFFFF,&H00141414,&H80000000,-1,0,0,0,100,100,0,0,1,5,2,5,60,60,0,1
Style: Big,Inter,170,&H001E8CFF,&H001E8CFF,&H00141414,&H80000000,-1,0,0,0,100,100,0,0,1,8,3,5,40,40,0,1
Style: Ring,Inter,20,&HFF000000,&HFF000000,&H002020FF,&H00000000,0,0,0,0,100,100,0,0,1,14,0,7,0,0,0,1
Style: Lbl,Inter,26,&H99FFFFFF,&H99FFFFFF,&H64000000,&H64000000,0,0,0,0,100,100,0,0,3,6,0,9,40,40,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

parts = []
for i, sg in enumerate(S["segs"]):
    v = sg["voice"]; d = sg.get("vdelay", 0) + dur(v) + sg.get("pad", 0.3)
    n = int(round(d * FPS))
    kind = sg["kind"]
    # motion: slow push-in; hook gets a faster push + shake; mistakes get red tint + vignette
    if kind == "hook":
        zp = f"zoompan=z='1.0+0.25*on/{n}':x='iw/2-(iw/zoom/2)+8*sin(on*1.7)':y='ih/2-(ih/zoom/2)+8*cos(on*1.3)':d={n}:s={W}x{H}:fps={FPS}"
        grade = ",colorbalance=rs=0.18:gs=-0.05:bs=-0.08,vignette=PI/3.2"
    elif kind == "mistake":
        zp = f"zoompan=z='1.0+0.12*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS}"
        grade = ",colorbalance=rs=0.14:gs=-0.04:bs=-0.06,vignette=PI/3.6"
    else:
        zp = f"zoompan=z='1.0+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS}"
        grade = ""
    # texts
    ev = []
    if kind == "hook":
        ev.append(f"Dialogue: 1,{ts(0)},{ts(d)},Hook,,0,0,0,,{{\\fad(80,0)}}{esc(sg['title'])}")
        if sg.get("ring"):
            rx, ry = sg["ring"]
            ring = "m -130 0 b -130 -72 -72 -130 0 -130 b 72 -130 130 -72 130 0 b 130 72 72 130 0 130 b -72 130 -130 72 -130 0"
            for k in range(int(d / 0.5)):
                a, b = k * 0.5, k * 0.5 + 0.5
                ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Ring,,0,0,0,,{{\\an7\\pos({rx},{ry})\\p1\\1a&HFF&\\3c&H2020FF&\\3a&H00&\\bord14\\shad0\\fscx100\\fscy100\\t(0,500,\\fscx125\\fscy125\\3a&HA0&)}}{ring}{{\\p0}}")
        if sg.get("sub"):
            ev.append(f"Dialogue: 1,{ts(1.6)},{ts(d)},Title,,0,0,0,,{{\\fad(120,0)\\pos(540,1500)\\an5}}{esc(sg['sub'])}")
    elif kind == "mistake":
        ev.append(f"Dialogue: 1,{ts(0)},{ts(d)},Label,,0,0,0,,{esc(sg['label'])}")
        ev.append(f"Dialogue: 1,{ts(0.15)},{ts(d)},Title,,0,0,0,,{{\\fad(120,0)}}{esc(sg['title'])}")
        ev.append(f"Dialogue: 1,{ts(max(0.8, d-sg.get('fix_len',2.3)))},{ts(d)},Fix,,0,0,0,,{{\\fad(150,0)}}{esc(sg['fix'])}")
    else:
        ev.append(f"Dialogue: 1,{ts(0)},{ts(max(0.5,d-3.2))},Title,,0,0,0,,{{\\fad(150,150)}}{esc(sg['title'])}")
        t0 = max(0.5, d - 3.2)
        ev.append(f"Dialogue: 0,{ts(t0)},{ts(d)},Lbl,,0,0,0,,{{\\p1\\1c&H000000&\\1a&H50&\\an7\\pos(0,0)}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}")
        ev.append(f"Dialogue: 1,{ts(t0)},{ts(d)},Small,,0,0,0,,{{\\fad(150,0)\\pos(540,560)}}Comment")
        ev.append(f"Dialogue: 1,{ts(t0)},{ts(d)},Big,,0,0,0,,{{\\fad(150,0)\\pos(540,720)}}{S['word']}")
        ev.append(f"Dialogue: 1,{ts(t0)},{ts(d)},Small,,0,0,0,,{{\\fad(150,0)\\pos(540,880)}}for the free newborn safety guide")
    ev.append(f"Dialogue: 2,{ts(0)},{ts(d)},Lbl,,0,0,0,,{S.get('label','AI-generated')}")
    ass = os.path.join(TMP, f"s{i}.ass"); open(ass, "w").write(HEAD + "\n".join(ev) + "\n")
    out = os.path.join(TMP, f"s{i}.mp4")
    flash = ",fade=t=in:st=0:d=0.12:color=white" if kind == "mistake" else ""
    seq = sg.get("seq")
    vids = [q["vid"] for q in seq] if seq else (sg.get("vids") or ([sg["vid"]] if sg.get("vid") else []))
    tf = None
    if seq:
        # scene -> anatomy: clips in order, white flash + boom on each cut, last clip freezes to fill
        cuts, t, chain = [], 0.0, ""
        for k, q in enumerate(seq):
            st = q.get("start", 0.0); last = k == len(seq) - 1
            ln = (dur(q["vid"]) - st - 0.05) if last else q["len"]
            if last: ln = min(ln, d - t)
            g = grade.lstrip(",") if q.get("grade", True) and grade else "null"
            if q.get("gray"): g = "hue=s=0,eq=brightness=-0.10:contrast=1.1,vignette=PI/3"
            chain += (f"[{k}:v]trim=start={st:.3f}:duration={ln:.3f},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,"
                      f"crop={W}:{H},fps={FPS},setsar=1,{g}" + (f",tpad=stop_mode=clone:stop_duration={d:.3f}" if last else "") + f"[m{k}];")
            if k: cuts.append(t)
            if q.get("tag"):
                ev.insert(0, f"Dialogue: 1,{ts(t+0.1)},{ts(min(d, t+ln) if not last else d)},Tag,,0,0,0,,{{\\fad(100,0)}}{esc(q['tag'])}")
            t += ln
        src = chain + "".join(f"[m{k}]" for k in range(len(seq))) + f"concat=n={len(seq)}:v=1:a=0,trim=0:{d:.3f}[raw];[raw]"
        fl = "+".join(f"between(t,{c:.3f},{c+0.1:.3f})" for c in cuts) or "0"
        vf = f"drawbox=x=0:y=0:w={W}:h={H}:color=white@0.85:t=fill:enable='{fl}',ass={ass}:fontsdir={FONTS},format=yuv420p"
        vf_full = src + vf
        tf = cuts[0] if cuts else None
        open(ass, "w").write(HEAD + "\n".join(ev) + "\n")
    elif vids:
        # real motion: play the clip(s), then freeze on the tense frame with a flash + boom
        flash = ""
        if len(vids) > 1:  # montage: fast cuts, last part of each clip
            cut = d / len(vids)
            chain = "".join(f"[{k}:v]trim=start={max(0,dur(x)/2-cut/2):.3f}:duration={cut:.3f},setpts=PTS-STARTPTS,"
                            f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1[m{k}];"
                            for k, x in enumerate(vids))
            src = chain + "".join(f"[m{k}]" for k in range(len(vids))) + f"concat=n={len(vids)}:v=1:a=0[raw];[raw]"
        else:
            tf = min(dur(vids[0]) - 0.1, max(1.5, d - sg.get("fix_len", 2.3)))
            if kind == "end": tf = min(dur(vids[0]) - 0.1, d)
            src = (f"[0:v]trim=0:{tf:.3f},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,"
                   f"crop={W}:{H},fps={FPS},setsar=1,tpad=stop_mode=clone:stop_duration={d:.3f}[raw];[raw]")
            if kind == "mistake":
                # punch-in zoom on freeze + white flash
                flash = (f",scale=w='{W}*(1+0.08*gte(t,{tf:.3f}))':h='{H}*(1+0.08*gte(t,{tf:.3f}))':eval=frame,crop={W}:{H},"
                         f"drawbox=x=0:y=0:w={W}:h={H}:color=white@0.85:t=fill:enable='between(t,{tf:.3f},{tf+0.1:.3f})'")
        vf = f"{grade.lstrip(',') or 'null'}{flash},ass={ass}:fontsdir={FONTS},format=yuv420p"
        vf_full = src + vf
    else:
        vf = (f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},{zp}{grade}{flash},"
              f"ass={ass}:fontsdir={FONTS},format=yuv420p")
        vf_full = f"[0:v]{vf}"
    # audio: voice (delayed a bit on mistakes so the boom lands first) + boom on mistakes + riser on hook
    vdelay = 250 if (kind == "mistake" and not vids) else 0
    vdelay = int(sg.get("vdelay", vdelay / 1000) * 1000)
    if vids: inputs = sum((["-i", x] for x in vids), [])
    else: inputs = ["-loop","1","-framerate",str(FPS),"-t",f"{d:.3f}","-i",sg["img"]]
    nv = len(vids) or 1
    inputs += ["-i", v]
    af = f"[{nv}:a]aresample=48000,adelay={vdelay}|{vdelay},apad,atrim=0:{d:.3f}[va]"
    mix = ["[va]"]
    if kind == "mistake":
        bd = int((tf or 0) * 1000)
        inputs += ["-i", S["boom"]]; af += f";[{nv+1}:a]aresample=48000,volume=0.9,adelay={bd}|{bd},apad,atrim=0:{d:.3f}[bm]"; mix.append("[bm]")
    if kind == "hook":
        inputs += ["-i", S["riser"]]; af += f";[{nv+1}:a]aresample=48000,volume=0.8,apad,atrim=0:{d:.3f}[rs]"; mix.append("[rs]")
    af += f";{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first[a]"
    run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",f"{vf_full}[v];{af}","-map","[v]","-map","[a]",
         "-t",f"{d:.3f}","-c:v","libx264","-crf","18","-preset","fast","-r",str(FPS),"-c:a","aac","-ar","48000","-ac","2",out])
    parts.append(out)

lst = os.path.join(TMP, "list.txt")
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
joined = os.path.join(TMP, "joined.mp4")
run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy",joined])
T = dur(joined)
run(["ffmpeg","-v","error","-y","-i",joined,"-stream_loop","-1","-i",S["bed"],"-filter_complex",
     f"[1:a]aresample=48000,volume=0.22,atrim=0:{T:.3f}[b];[0:a][b]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5[a]",
     "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000",S["out"]])
print(f"wrote {S['out']} ({T:.1f}s)")
