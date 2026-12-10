#!/usr/bin/env python3
"""Сериал «До шести», серия 1 — монтаж по структуре «дофаминовая петля» (см. SERIES_dofamin.md):
флешфорвард из кульминации → крючок с дедлайном → микропетли с тикающим таймером →
«ДО/ПОСЛЕ» (настоящая пара №3) → награда сверх ожидания → клиффхэнгер → «Серия 2 →».

  python3 scripts/build_series1.py --out reels/S1_do_shesti_ep1.mp4
"""
import argparse, os, tempfile
from build_reel import run, label, cta, esc, F_HEAD, F_BODY, W, H, FPS, ACCENT
from build_drama import split, subs_filter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
D = os.path.join(ROOT, "media", "series1")
PAIR = os.path.join(ROOT, "examples", "pairs")

# (файл, таймер на экране или None, субтитры, обрезка (с, по) или None)
SCENES = [
    ("s1.mp4", "17:41", [(1.2, 5.0, "«Алсу, фото тарелки до шести — или беру у другой»")]),
    ("s2.mp4", "17:46", [(0.0, 2.6, "— Это сыр или мыло?"), (2.6, 5.0, "— Не смешно!")]),
    ("s3.mp4", "17:50", [(0.0, 4.0, "— Барсик! Брысь!")]),
    ("s4.mp4", "17:54", [(0.0, 5.0, "— Да темно уже! Всё, не успеваю…")]),
    ("s5.mp4", "17:56", [(0.0, 5.0, "— Подожди! Гузель скидывала сервис — фоткаешь как есть")]),
    ("s6.mp4", "17:58", [(0.0, 4.0, "— Ну давай, давай…")]),
    ("s7.mp4", "17:59", [(0.0, 4.0, "— Ого… Отправляю!")]),
    "SPLIT",
    ("s8.mp4", "18:00", [(0.0, 4.0, "— Сколько?! Три тарелки?!")]),
    ("s9.mp4", None, [(0.0, 5.0, "«Алсу? Это по свадьбе. Нужно сорок тарелок к субботе»")]),
]
FLASH = ("s8.mp4", 0.3, 1.5)  # флешфорвард: кусок кульминации в самом начале


def overlays(timer, extra="", badge="СЕРИЯ 1"):
    f = [label(badge, 70, 34, F_HEAD, "white", box="0x000000AA").replace(
        "x=(w-text_w)/2", "x=60")]
    if timer:
        f.append(f"drawtext=fontfile={F_HEAD}:text='{esc(timer)}':fontsize=44:fontcolor=white"
                 f":x=w-text_w-60:y=66:box=1:boxcolor={ACCENT}:boxborderw=20")
    if extra:
        f.append(extra)
    return ",".join(f)


def clip(src, out, timer, subs, extra="", ss=None, dur=None, badge="СЕРИЯ 1"):
    vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
          + overlays(timer, extra, badge) + ("," + subs_filter(subs) if subs else "") + ",format=yuv420p[v]")
    cut = (["-ss", str(ss)] if ss is not None else []) + (["-t", str(dur)] if dur else [])
    run(["ffmpeg", "-y", *cut, "-i", src, "-filter_complex", vf, "-map", "[v]", "-map", "0:a",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-ar", "48000", "-ac", "2", out])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=os.path.join(ROOT, "reels", "S1_do_shesti_ep1.mp4"))
    a = p.parse_args()
    tmp = tempfile.mkdtemp()
    parts = []
    # 0. флешфорвард
    f, ss, dur = FLASH
    clip(os.path.join(D, f), f"{tmp}/flash.mp4", None, [], ss=ss, dur=dur)
    parts.append(f"{tmp}/flash.mp4")
    for i, sc in enumerate(SCENES):
        o = f"{tmp}/p{i}.mp4"
        if sc == "SPLIT":
            split(f"{PAIR}/03_syrnaya_tarelka_before.jpg", f"{PAIR}/03_syrnaya_tarelka_after.jpg", 3.0, o)
        else:
            src, timer, subs = sc
            extra = ""
            if i == 0:  # отмотка назад после флешфорварда
                extra = label("18 МИНУТ НАЗАД", 860, 64, F_HEAD, "white", box="0x000000CC") + ":enable='lt(t,1.2)'"
            clip(os.path.join(D, src), o, timer, subs, extra)
        parts.append(o)
    cta(f"{tmp}/cta.mp4", 2.5, "Серия 2: 40 тарелок к субботе", "4trends.app")
    parts.append(f"{tmp}/cta.mp4")
    with open(f"{tmp}/list.txt", "w") as fh:
        fh.writelines(f"file '{x}'\n" for x in parts)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c:v", "libx264",
         "-preset", "medium", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart", a.out])
    print("OK", a.out)


if __name__ == "__main__":
    main()
