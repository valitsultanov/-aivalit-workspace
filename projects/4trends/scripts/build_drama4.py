#!/usr/bin/env python3
"""Склейка мини-драмы «Лена» (Россия, снято с рук): сцены с субтитрами,
в сцене 6 поверх кадра пузырь чата с голосовым подруги → «ДО / ПОСЛЕ» на настоящей
паре №5 (сосиски в тесте) → CTA.

  python3 scripts/build_drama4.py --out reels/D4_lena_sosiski.mp4
"""
import argparse, os, tempfile
from build_reel import run, label, still, cta, esc, balanced, F_HEAD, F_BODY, W, H, FPS, ACCENT
from build_drama import scene, split

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
D = os.path.join(ROOT, "media", "drama4")
PAIR = os.path.join(ROOT, "examples", "pairs")

# (файл сцены, субтитры: список (с, по, текст)); пустой список = сцена с пузырём чата
SCENES = [
    ("s1.mp4", [(0.0, 6.0, "— Ну и как это снимать…")]),
    ("s2.mp4", [(0.0, 3.5, "— Съёмка — от десяти тысяч, плюс выезд"),
                (3.5, 6.0, "— Сколько?! Десять тысяч?..")]),
    ("s3.mp4", [(0.0, 6.0, "«Обязательно купите софтбокс и поставьте свет под 45 градусов»")]),
    ("s4.mp4", [(0.0, 6.0, "— Какой софтбокс… У меня одна люстра жёлтая")]),
    ("s5.mp4", [(0.0, 6.0, "— Всё… Не умею я это…")]),
    ("s6.mp4", []),
    ("s7.mp4", [(0.0, 6.0, "— Ну-ка… Ой. Это что, мои?!")]),
]

# пузырь сообщения (голосовое подруги)
BUBBLE_FROM = "Оля · голосовое"
BUBBLE_TEXT = "Лен, ты видела этот сервис? Я свои торты сфоткала — сразу пять купили! Попробуй"
BUBBLE_T0 = 0.6


def bubble_filter():
    lines = balanced(BUBBLE_TEXT, 24)
    x, y, lh = 90, 300, 62
    h = 130 + lh * len(lines)
    en = f":enable='gte(t,{BUBBLE_T0})'"
    f = [f"drawbox=x={x}:y={y}:w={W - 2 * x}:h={h}:color=0xE7FFDB@0.97:t=fill{en}",
         f"drawtext=fontfile={F_HEAD}:text='{esc(BUBBLE_FROM)}':fontsize=34:fontcolor=0x1F7A4D"
         f":x={x + 36}:y={y + 32}{en}"]
    for i, l in enumerate(lines):
        f.append(f"drawtext=fontfile={F_BODY}:text='{esc(l)}':fontsize=46:fontcolor=0x111111"
                 f":x={x + 36}:y={y + 92 + i * lh}{en}")
    return ",".join(f)


def scene_bubble(src, out):
    vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
          + bubble_filter() + ",format=yuv420p[v]")
    run(["ffmpeg", "-y", "-i", src, "-filter_complex", vf, "-map", "[v]", "-map", "0:a",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-ar", "48000", "-ac", "2", out])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=os.path.join(ROOT, "reels", "D4_lena_sosiski.mp4"))
    a = p.parse_args()
    tmp = tempfile.mkdtemp()
    parts = []
    for i, (f, subs) in enumerate(SCENES):
        o = f"{tmp}/s{i}.mp4"
        if subs:
            scene(os.path.join(D, f), subs, o)
        else:
            scene_bubble(os.path.join(D, f), o)
        parts.append(o)
    before, after = f"{PAIR}/05_sosiski_v_teste_before.jpg", f"{PAIR}/05_sosiski_v_teste_after.jpg"
    split(before, after, 3.0, f"{tmp}/split.mp4"); parts.append(f"{tmp}/split.mp4")
    still(after, 2.0, f"{tmp}/after.mp4",
          [label("ПОСЛЕ", 120, 64, F_HEAD, "white", box=ACCENT),
           label("Сфоткала как есть", 1620, 50, F_BODY, "white", box="0x000000AA")])
    parts.append(f"{tmp}/after.mp4")
    cta(f"{tmp}/cta.mp4", 2.5, "Без съёмки за 10 тысяч и без софтбокса", "4trends.app")
    parts.append(f"{tmp}/cta.mp4")
    with open(f"{tmp}/list.txt", "w") as fh:
        fh.writelines(f"file '{x}'\n" for x in parts)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c:v", "libx264",
         "-preset", "medium", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart", a.out])
    print("OK", a.out)


if __name__ == "__main__":
    main()
