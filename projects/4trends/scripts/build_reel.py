#!/usr/bin/env python3
"""Собирает вертикальный рилс 1080x1920 для 4trends из реальной пары «до/после»
и (необязательно) AI-ролика трансформации.

Структура ролика (~9-11 с):
  1. ДО      — фото «до», лёгкий наезд, плашка с хуком (1.8 с)
  2. МАГИЯ   — AI-видео трансформации (Happy Wan / MAGI-2), если передано
  3. ПОСЛЕ   — фото «после», плашка «ПОСЛЕ» (2.2 с)
  4. CTA     — карточка бренда: оффер + адрес сайта (2.0 с)

Пример:
  python3 build_reel.py --before ../examples/pairs/02_babka_shokolad_before.jpg \
      --after ../examples/pairs/02_babka_shokolad_after.jpg \
      --morph ../media/v30_babka_happywan.mp4 \
      --hook "Бабка на заказ. Фото — с противня" --out ../reels/babka.mp4
"""
import argparse, os, subprocess, tempfile, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "assets", "fonts")
F_HEAD = os.path.join(FONTS, "Unbounded-800.ttf")
F_BODY = os.path.join(FONTS, "GolosText-600.ttf")
W, H, FPS = 1080, 1920, 30
ACCENT = "0xE2401C"  # красный акцент «ПОСЛЕ» как в примерах


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def balanced(text, width):
    """Перенос на строки примерно равной длины, без одиноких слов в конце."""
    if len(text) <= width:
        return [text]
    n = -(-len(text) // width)
    return textwrap.wrap(text, -(-len(text) // n) + 3)


def label(text, y, size, font, color="white", box=None):
    b = f":box=1:boxcolor={box}:boxborderw=28" if box else ""
    return (f"drawtext=fontfile={font}:text='{esc(text)}':fontsize={size}:fontcolor={color}"
            f":x=(w-text_w)/2:y={y}{b}")


def still(img, dur, out, overlays, zoom=True):
    # заполняем 9:16: размытый фон + фото целиком по центру, медленный наезд
    z = f"zoompan=z='1+0.0006*on':d={int(dur*FPS)}:s={W}x{H}:fps={FPS}" if zoom else f"fps={FPS}"
    vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.08[bg];"
          f"[0:v]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];"
          f"[bg][fg]overlay=(W-w)/2:(H-h)/2,{z}" + "".join("," + o for o in overlays) + ",format=yuv420p[v]")
    run(["ffmpeg", "-y", "-loop", "1", "-i", img, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", vf, "-map", "[v]", "-map", "1:a", "-t", str(dur), "-r", str(FPS),
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-shortest", out])


def norm_video(src, out):
    run(["ffmpeg", "-y", "-i", src, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},format=yuv420p[v]",
         "-map", "[v]", "-map", "0:a?", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
         "-c:a", "aac", "-ar", "48000", "-ac", "2", "-shortest", out])


def cta(out, dur, offer, site):
    lines = textwrap.wrap(offer, 18)
    ov = [label(l, 700 + i * 92, 70, F_HEAD) for i, l in enumerate(lines)]
    ov += [label("Первое изделие — бесплатно", 1120, 50, F_BODY, "0xFFE8DC"),
           label(site, 1300, 64, F_HEAD, "white", box=ACCENT)]
    vf = f"color=c=0x1E1A17:s={W}x{H}:r={FPS}:d={dur}," + ",".join(ov) + ",format=yuv420p"
    run(["ffmpeg", "-y", "-f", "lavfi", "-i", vf, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
         "-t", str(dur), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-shortest", out])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--before", required=True)
    p.add_argument("--after", required=True)
    p.add_argument("--morph", help="AI-ролик трансформации (mp4)")
    p.add_argument("--intro", help="ролик-скетч перед «ДО» (UGC-боль), mp4")
    p.add_argument("--hook", default="Готовишь 5 часов. Фотографируешь 5 секунд")
    p.add_argument("--after-caption", default="Тот же телефон. То же изделие")
    p.add_argument("--offer", default="Фото, после которого спрашивают «Сколько стоит?»")
    p.add_argument("--site", default="4trends.app")
    p.add_argument("--out", required=True)
    a = p.parse_args()

    tmp = tempfile.mkdtemp()
    parts = []
    if a.intro:
        norm_video(a.intro, f"{tmp}/0.mp4"); parts.append(f"{tmp}/0.mp4")
    # ломаем по предложениям, потом по ширине — чтобы «— с противня» не отрывалось от «Фото»
    hook = [l for s in a.hook.replace(". ", ".\n").split("\n") for l in balanced(s, 20)]
    ov = [label("ДО", 120, 64, F_HEAD, "white", box="0x00000099")]
    ov += [label(l, 1540 + i * 84, 60, F_HEAD, "white", box="0x000000AA") for i, l in enumerate(hook)]
    still(a.before, 1.8, f"{tmp}/1.mp4", ov); parts.append(f"{tmp}/1.mp4")
    if a.morph:
        norm_video(a.morph, f"{tmp}/2.mp4"); parts.append(f"{tmp}/2.mp4")
    ov = [label("ПОСЛЕ", 120, 64, F_HEAD, "white", box=ACCENT),
          label(a.after_caption, 1620, 50, F_BODY, "white", box="0x000000AA")]
    still(a.after, 2.2, f"{tmp}/3.mp4", ov); parts.append(f"{tmp}/3.mp4")
    cta(f"{tmp}/4.mp4", 2.0, a.offer, a.site); parts.append(f"{tmp}/4.mp4")

    with open(f"{tmp}/list.txt", "w") as f:
        f.writelines(f"file '{x}'\n" for x in parts)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart", a.out])
    print("OK", a.out)


if __name__ == "__main__":
    main()
