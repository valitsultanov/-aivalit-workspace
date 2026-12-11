#!/usr/bin/env python3
"""Склейка мини-драмы «Торт как вчерашний»: сцены с вшитыми субтитрами →
«ДО / ПОСЛЕ» (сплит и полноэкранное «после») → карточка CTA.

  python3 scripts/build_drama.py --out reels/D1_mama_tort.mp4
"""
import argparse, os, tempfile
from build_reel import run, label, esc, still, cta, balanced, F_HEAD, F_BODY, W, H, FPS, ACCENT

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
D = os.path.join(ROOT, "media", "drama")

# (файл сцены, субтитры: список (с, по, текст))
SCENES = [
    ("s1.mp4", [(0.0, 6.0, "— Мам, торт очень вкусный… но на фотке он как будто вчерашний")]),
    ("s2.mp4", [(0.0, 3.0, "— Да когда мне ещё фоткать?!"),
                (3.0, 7.0, "Может, мне ещё и фотографом стать? Я вообще-то готовить умею!")]),
    ("s3.mp4", [(0.0, 6.0, "«Без фотографа… после таких фото сразу хочется купить…»")]),
    ("s4.mp4", [(0.0, 4.5, "— Мам, смотри! Можно больше не мучиться. Просто сфоткай как есть"),
                (4.5, 7.0, "— Ну… давай")]),
    ("s5.mp4", [(0.0, 3.5, "— Ну надо же… прям как у фотографа"),
                (3.5, 7.0, "— Вот, смотрите: до и после")]),
]


def subs_filter(subs):
    out = []
    for t0, t1, text in subs:
        lines = balanced(text, 26)
        for i, l in enumerate(lines):
            y = 1480 + i * 70
            out.append(f"drawtext=fontfile={F_BODY}:text='{esc(l)}':fontsize=50:fontcolor=white"
                       f":x=(w-text_w)/2:y={y}:box=1:boxcolor=0x000000B0:boxborderw=18"
                       f":enable='between(t,{t0},{t1})'")
    return ",".join(out)


def scene(src, subs, out):
    vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
          + subs_filter(subs) + ",format=yuv420p[v]")
    run(["ffmpeg", "-y", "-i", src, "-filter_complex", vf, "-map", "[v]", "-map", "0:a",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-ar", "48000", "-ac", "2", out])


def split(before, after, dur, out):
    # экран пополам: сверху ДО, снизу ПОСЛЕ
    h2 = H // 2
    vf = (f"[0:v]scale={W}:{h2}:force_original_aspect_ratio=increase,crop={W}:{h2}[a];"
          f"[1:v]scale={W}:{h2}:force_original_aspect_ratio=increase,crop={W}:{h2}[b];"
          f"[a][b]vstack,fps={FPS},"
          + label("ДО", 40, 60, F_HEAD, "white", box="0x000000AA") + ","
          + label("ПОСЛЕ", h2 + 40, 60, F_HEAD, "white", box=ACCENT) + ",format=yuv420p[v]")
    run(["ffmpeg", "-y", "-loop", "1", "-i", before, "-loop", "1", "-i", after,
         "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-filter_complex", vf,
         "-map", "[v]", "-map", "2:a", "-t", str(dur), "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "18", "-c:a", "aac", out])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=os.path.join(ROOT, "reels", "D1_mama_tort.mp4"))
    a = p.parse_args()
    tmp = tempfile.mkdtemp()
    parts = []
    for i, (f, subs) in enumerate(SCENES):
        o = f"{tmp}/s{i}.mp4"; scene(os.path.join(D, f), subs, o); parts.append(o)
    split(f"{D}/cake_before.jpg", f"{D}/cake_after.jpg", 3.0, f"{tmp}/split.mp4"); parts.append(f"{tmp}/split.mp4")
    still(f"{D}/cake_after.jpg", 2.0, f"{tmp}/after.mp4",
          [label("ПОСЛЕ", 120, 64, F_HEAD, "white", box=ACCENT),
           label("Без фотографа. Просто как есть", 1620, 50, F_BODY, "white", box="0x000000AA")])
    parts.append(f"{tmp}/after.mp4")
    cta(f"{tmp}/cta.mp4", 2.5, "Фото, после которого спрашивают «Сколько стоит?»", "4trends.app"); parts.append(f"{tmp}/cta.mp4")
    with open(f"{tmp}/list.txt", "w") as fh:
        fh.writelines(f"file '{x}'\n" for x in parts)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c:v", "libx264",
         "-preset", "medium", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart", a.out])
    print("OK", a.out)


if __name__ == "__main__":
    main()
