#!/usr/bin/env python3
"""Склейка мини-драмы «Всё валится» (дочка снимает маму, сын приносит сервис):
сцены с субтитрами → «ДО / ПОСЛЕ» на настоящей паре №8 (сырный пирог) → CTA.

  python3 scripts/build_drama2.py --out reels/D2_mama_pirog.mp4
"""
import argparse, os, tempfile
from build_reel import run, label, still, cta, F_HEAD, F_BODY, ACCENT
from build_drama import scene, split

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
D = os.path.join(ROOT, "media", "drama2")
PAIR = os.path.join(ROOT, "examples", "pairs")

# (файл сцены, субтитры: список (с, по, текст))
SCENES = [
    ("s1.mp4", [(0.0, 3.0, "— Мам, давай, щас красиво снимем. Улыбнись!"),
                (3.0, 7.0, "— Подожди, руки в масле… И свет какой-то жёлтый")]),
    ("s2.mp4", [(0.0, 4.0, "— Ой-ой-ой! Держу, держу!"),
                (4.0, 7.0, "— Мам, аккуратно!")]),
    ("s3.mp4", [(0.0, 3.5, "— Да что ж такое! Всё валится!"),
                (3.5, 7.0, "Я печь умею, а не вот это всё!")]),
    ("s4.mp4", [(0.0, 4.3, "— Ну посмотри. Как будто вчерашний. Кто такое купит?"),
                (4.3, 6.0, "— Мам, ну… правда не очень")]),
    ("s5.mp4", [(0.0, 4.5, "— На, попробуйте этот сервис. Хоть мучиться больше не будете"),
                (4.5, 7.0, "— Это ещё что?")]),
    ("s6.mp4", [(0.0, 4.0, "— Ой… Это что, мой пирог?!"),
                (4.0, 7.0, "— Мам, как в журнале!")]),
]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=os.path.join(ROOT, "reels", "D2_mama_pirog.mp4"))
    a = p.parse_args()
    tmp = tempfile.mkdtemp()
    parts = []
    for i, (f, subs) in enumerate(SCENES):
        o = f"{tmp}/s{i}.mp4"; scene(os.path.join(D, f), subs, o); parts.append(o)
    before, after = f"{PAIR}/08_syrny_pirog_before.jpg", f"{PAIR}/08_syrny_pirog_after.jpg"
    split(before, after, 3.0, f"{tmp}/split.mp4"); parts.append(f"{tmp}/split.mp4")
    still(after, 2.0, f"{tmp}/after.mp4",
          [label("ПОСЛЕ", 120, 64, F_HEAD, "white", box=ACCENT),
           label("Сфоткала как есть", 1620, 50, F_BODY, "white", box="0x000000AA")])
    parts.append(f"{tmp}/after.mp4")
    cta(f"{tmp}/cta.mp4", 2.5, "Хватит мучиться с фото. Пеки — остальное сделаем мы", "4trends.app")
    parts.append(f"{tmp}/cta.mp4")
    with open(f"{tmp}/list.txt", "w") as fh:
        fh.writelines(f"file '{x}'\n" for x in parts)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c:v", "libx264",
         "-preset", "medium", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart", a.out])
    print("OK", a.out)


if __name__ == "__main__":
    main()
