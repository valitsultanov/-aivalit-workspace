#!/usr/bin/env python3
"""Склейка мини-драмы «Клиентка ждёт фото» (Алматы, муж снимает с рук):
сцены с субтитрами → «ДО / ПОСЛЕ» на настоящей паре №2 (шоколадная плетёнка) → CTA.

  python3 scripts/build_drama3.py --out reels/D3_almaty_pletenka.mp4
"""
import argparse, os, tempfile
from build_reel import run, label, still, cta, F_HEAD, F_BODY, ACCENT
from build_drama import scene, split

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
D = os.path.join(ROOT, "media", "drama3")
PAIR = os.path.join(ROOT, "examples", "pairs")

# (файл сцены, субтитры: список (с, по, текст))
SCENES = [
    ("s1.mp4", [(0.0, 2.0, "— Ерлан, глянь, кто там?"),
                (2.0, 6.0, "— Клиентка. «Скиньте фото плетёнки, хочу на той показать»")]),
    ("s2.mp4", [(0.0, 6.0, "— Ну конечно, именно сейчас! Руки в шоколаде…")]),
    ("s3.mp4", [(2.4, 6.0, "— Ой, бай-ау! Ерлан, отойди, свет загораживаешь!")]),
    ("s4.mp4", [(0.0, 3.0, "— Жёлтое всё, пятна какие-то…"),
                (3.0, 6.0, "А она пишет: «А вживую она такая же?»")]),
    ("s5.mp4", [(0.0, 4.0, "— Дай сюда. Вот сервис, сфоткай как есть, он сам сделает красиво"),
                (4.0, 6.0, "— Опять ты со своими приложениями…")]),
    ("s6.mp4", [(0.0, 3.0, "— Отправила… Ой!"),
                (3.0, 6.0, "«Беру две!» Ерлан, две взяли!")]),
]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=os.path.join(ROOT, "reels", "D3_almaty_pletenka.mp4"))
    a = p.parse_args()
    tmp = tempfile.mkdtemp()
    parts = []
    for i, (f, subs) in enumerate(SCENES):
        o = f"{tmp}/s{i}.mp4"; scene(os.path.join(D, f), subs, o); parts.append(o)
    before, after = f"{PAIR}/02_babka_shokolad_before.jpg", f"{PAIR}/02_babka_shokolad_after.jpg"
    split(before, after, 3.0, f"{tmp}/split.mp4"); parts.append(f"{tmp}/split.mp4")
    still(after, 2.0, f"{tmp}/after.mp4",
          [label("ПОСЛЕ", 120, 64, F_HEAD, "white", box=ACCENT),
           label("Сфоткала как есть", 1620, 50, F_BODY, "white", box="0x000000AA")])
    parts.append(f"{tmp}/after.mp4")
    cta(f"{tmp}/cta.mp4", 2.5, "Фото, после которого берут две", "4trends.app")
    parts.append(f"{tmp}/cta.mp4")
    with open(f"{tmp}/list.txt", "w") as fh:
        fh.writelines(f"file '{x}'\n" for x in parts)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c:v", "libx264",
         "-preset", "medium", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart", a.out])
    print("OK", a.out)


if __name__ == "__main__":
    main()
