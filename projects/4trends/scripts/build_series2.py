#!/usr/bin/env python3
"""Сериал «До шести», серия 2 «40 тарелок к субботе» — анимация Happy Wan (720p).
Та же структура «дофаминовая петля», что в серии 1 (см. SERIES_dofamin.md):
флешфорвард → крючок с дедлайном 23:00 → микропетли с таймером → кот (сквозной гэг) →
задержка «печатает…» → награда + бонус → ДО/ПОСЛЕ (пара №3) → клиффхэнгер → «Серия 3 →».

  python3 scripts/build_series2.py --out reels/S2_do_shesti_ep2.mp4
"""
import argparse, os, tempfile
from build_reel import run, label, cta, F_HEAD, F_BODY
from build_drama import split
from build_series1 import clip

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
D = os.path.join(ROOT, "media", "series2")
PAIR = os.path.join(ROOT, "examples", "pairs")
BADGE = "СЕРИЯ 2"

SCENES = [
    ("s1.mp4", "20:15", [(0.0, 3.4, "«Алсу, невеста хочет увидеть все тарелки. Сегодня. С фото»"),
                         (3.4, 5.0, "— Сегодня?!")]),
    ("s2.mp4", "20:40", [(0.0, 2.4, "— Мы что, сорок штук снимать будем?"), (2.4, 5.0, "— А куда деваться!")]),
    ("s3.mp4", "21:30", [(0.0, 5.0, "— Барсик! Опять ты!")]),
    ("s4.mp4", "22:30", [(0.0, 5.0, "— Раз… два… три… четыре!")]),
    ("s5.mp4", "22:57", [(2.9, 5.0, "— Ну давай… давай…")]),
    ("s6.mp4", "22:59", [(0.0, 5.0, "— Невеста в восторге! Нас берут в постоянные партнёры!")]),
    "SPLIT",
    ("s7.mp4", None, [(0.0, 3.2, "«Алсу, свадьбу перенесли. На завтра»"), (3.2, 5.0, "— Как… на завтра?")]),
]
FLASH = ("s6.mp4", 0.6, 1.5)
TYPING = (label("печатает…", 1180, 46, F_BODY, "0x1F7A4D", box="0xE7FFDBF5")
          + ":enable='gt(t,1.5)'")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=os.path.join(ROOT, "reels", "S2_do_shesti_ep2.mp4"))
    a = p.parse_args()
    tmp = tempfile.mkdtemp()
    f, ss, dur = FLASH
    clip(os.path.join(D, f), f"{tmp}/flash.mp4", None, [], ss=ss, dur=dur, badge=BADGE)
    parts = [f"{tmp}/flash.mp4"]
    for i, sc in enumerate(SCENES):
        o = f"{tmp}/p{i}.mp4"
        if sc == "SPLIT":
            split(f"{PAIR}/03_syrnaya_tarelka_before.jpg", f"{PAIR}/03_syrnaya_tarelka_after.jpg", 3.0, o)
        else:
            src, timer, subs = sc
            extra = ""
            if i == 0:  # отмотка назад + дедлайн
                extra = (label("3 ЧАСА НАЗАД", 860, 64, F_HEAD, "white", box="0x000000CC") + ":enable='lt(t,1.2)',"
                         + label("ДЕДЛАЙН 23:00", 860, 58, F_HEAD, "white", box="0xE2401CEE")
                         + ":enable='between(t,1.2,3.4)'")
            elif src == "s4.mp4":
                extra = label("ФОТО КАК ЕСТЬ + СЕРВИС", 200, 46, F_HEAD, "white", box="0xE2401CEE")
            elif src == "s5.mp4":
                extra = TYPING
            clip(os.path.join(D, src), o, timer, subs, extra, badge=BADGE)
        parts.append(o)
    cta(f"{tmp}/cta.mp4", 2.5, "Серия 3: свадьба уже завтра", "4trends.app")
    parts.append(f"{tmp}/cta.mp4")
    with open(f"{tmp}/list.txt", "w") as fh:
        fh.writelines(f"file '{x}'\n" for x in parts)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c:v", "libx264",
         "-preset", "medium", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart", a.out])
    print("OK", a.out)


if __name__ == "__main__":
    main()
