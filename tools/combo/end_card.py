# Big end-screen CTA: "Comment WORD / for the free guide" over the last N seconds.
# Usage: python3 end_card.py in.mp4 out.mp4 WORD [seconds=3.5]
import sys, subprocess
src, out, word = sys.argv[1], sys.argv[2], sys.argv[3]
sec = float(sys.argv[4]) if len(sys.argv) > 4 else 3.5
fonts = "/home/user/-aivalit-workspace/tools/combo/fonts"
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]).decode())
t0 = max(0, dur - sec)
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Box,Inter,10,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: Small,Inter,64,&H00FFFFFF,&H00FFFFFF,&H00141414,&H80000000,-1,0,0,0,100,100,0,0,1,5,2,5,60,60,0,1
Style: Big,Inter,170,&H001E8CFF,&H001E8CFF,&H00141414,&H80000000,-1,0,0,0,100,100,0,0,1,8,3,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,{ts(t0)},{ts(dur)},Box,,0,0,0,,{{\\fad(200,0)\\p1\\1c&H000000&\\1a&H50&}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}
Dialogue: 1,{ts(t0)},{ts(dur)},Small,,0,0,0,,{{\\fad(200,0)\\pos(540,560)}}Comment
Dialogue: 1,{ts(t0)},{ts(dur)},Big,,0,0,0,,{{\\fad(200,0)\\pos(540,720)}}{word}
Dialogue: 1,{ts(t0)},{ts(dur)},Small,,0,0,0,,{{\\fad(200,0)\\pos(540,880)}}for the free 0–6 month guide
"""
open(out + ".ass", "w").write(ass)
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-vf",f"ass={out}.ass:fontsdir={fonts}",
  "-c:v","libx264","-crf","18","-preset","fast","-c:a","copy",out],check=True)
