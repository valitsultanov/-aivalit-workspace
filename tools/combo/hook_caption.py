import sys, subprocess, re
src, out, text = sys.argv[1], sys.argv[2], sys.argv[3]
fonts = "/home/user/-aivalit-workspace/tools/combo/fonts"
def col(s): return re.sub(r"\*([^*]+)\*", r"{\\c&H1E8CFF&}\1{\\c&HFFFFFF&}", s)
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Instrument Serif,124,&H00FFFFFF,&H00FFFFFF,&H00141414,&H80000000,0,0,0,0,100,100,0,0,1,7,3,8,70,70,260,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:30.00,Hook,,0,0,0,,{{\\fad(150,0)}}{col(text)}
"""
open(out + ".ass", "w").write(ass)
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-vf",f"scale=1080:1920,ass={out}.ass:fontsdir={fonts}",
  "-af","loudnorm=I=-16:TP=-1.5","-ar","48000","-c:v","libx264","-crf","17","-preset","fast","-c:a","aac","-b:a","192k",out],check=True)
