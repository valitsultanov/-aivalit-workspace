#!/usr/bin/env python3
"""Сериал «До шести», серия 3 «Свадьба уже завтра» — мокьюментари-режиссура.

Поверх дофаминовой петли (см. SERIES_dofamin.md) добавлен язык докудрамы-«мокьюментари»:
  • холодный старт со стоп-кадром «СТОП. ДАВАЙТЕ ПО ПОРЯДКУ»;
  • «Ранее в сериале» — 3 вспышки из серий 1–2;
  • интервью в камеру (talking heads) с подписями-«плашками» имени;
  • резкие цифровые наезды (snap zoom) со свистом на взглядах в камеру и на коте;
  • счётчик тарелок 12/40 → 40/40, таймер, склейки по 2–4 с.

  python3 scripts/build_series3.py --out reels/S3_do_shesti_ep3.mp4
"""
import argparse, os, tempfile
from build_reel import run, label, cta, esc, F_HEAD, F_BODY, W, H, FPS, ACCENT
from build_drama import split, subs_filter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
D = os.path.join(ROOT, "media", "series3")
S1 = os.path.join(ROOT, "media", "series1")
S2 = os.path.join(ROOT, "media", "series2")
PAIR = os.path.join(ROOT, "examples", "pairs")
BADGE = "СЕРИЯ 3"


def top(timer):
    f = [label(BADGE, 70, 34, F_HEAD, "white", box="0x000000AA").replace("x=(w-text_w)/2", "x=60")]
    if timer:
        f.append(f"drawtext=fontfile={F_HEAD}:text='{esc(timer)}':fontsize=44:fontcolor=white"
                 f":x=w-text_w-60:y=66:box=1:boxcolor={ACCENT}:boxborderw=20")
    return f


def lower_third(name, sub, t0=0.3, t1=3.0):
    en = f":enable='between(t,{t0},{t1})'"
    return [f"drawtext=fontfile={F_HEAD}:text='{esc(name)}':fontsize=48:fontcolor=white"
            f":x=70:y=1230:box=1:boxcolor={ACCENT}:boxborderw=18" + en,
            f"drawtext=fontfile={F_BODY}:text='{esc(sub)}':fontsize=40:fontcolor=white"
            f":x=70:y=1322:box=1:boxcolor=0x000000C8:boxborderw=16" + en]


def counter(text, t0=0.0, t1=99):
    return [f"drawtext=fontfile={F_HEAD}:text='{esc(text)}':fontsize=40:fontcolor=0x1E1A17"
            f":x=60:y=180:box=1:boxcolor=0xFFFFFFE6:boxborderw=16:enable='between(t,{t0},{t1})'"]


def zoom_expr(zooms):
    # каждый наезд: (t0, t1, Z, cx, cy) — резкий наезд за 0.12 с, держим до t1
    if not zooms:
        return None
    zs = "+".join(f"between(it,{a},{b})*(min({z},1+({z}-1)*(it-{a})/0.12)-1)" for a, b, z, _, _ in zooms)
    cx = "+".join(f"between(it,{a},{b})*{x}" for a, b, _, x, _ in zooms) + "+0.5*(1-(" + \
        "+".join(f"between(it,{a},{b})" for a, b, *_ in zooms) + "))"
    cy = "+".join(f"between(it,{a},{b})*{y}" for a, b, _, _, y in zooms) + "+0.5*(1-(" + \
        "+".join(f"between(it,{a},{b})" for a, b, *_ in zooms) + "))"
    return (f"zoompan=z='1+{zs}':x='(iw-iw/zoom)*({cx})':y='(ih-ih/zoom)*({cy})'"
            f":d=1:s={W}x{H}:fps={FPS}")


def whoosh(path):
    if not os.path.exists(path):
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anoisesrc=d=0.4:c=pink:a=0.6:r=48000",
             "-af", "highpass=f=600,lowpass=f=6000,afade=t=in:d=0.18,afade=t=out:st=0.2:d=0.2,"
                    "volume=1.4,aformat=channel_layouts=stereo", path])
    return path


def clip(src, out, tmp, ss=0.0, dur=5.0, timer=None, subs=(), zooms=(), extra=(), freeze=0.0,
         freeze_text=(), whooshes=(), badge=True):
    v = [f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setpts=PTS-STARTPTS"]
    z = zoom_expr(list(zooms))
    if z:
        v.append(z)
    if freeze:
        v.append(f"tpad=stop_mode=clone:stop_duration={freeze}")
        v.append(f"eq=saturation=0.25:contrast=1.15:enable='gt(t,{dur})'")
        for i, t in enumerate(freeze_text):
            v.append(label(t, 820 + i * 110, 62, F_HEAD, "white", box=ACCENT if i else "0x000000DD")
                     + f":enable='gt(t,{dur + 0.15 + i * 0.45})'")
    v += (top(timer) if badge else []) + list(extra)
    if subs:
        v.append(subs_filter(subs))
    vf = ",".join(v) + ",format=yuv420p[v]"
    total = dur + freeze
    wz = [t for t in whooshes] + ([dur] if freeze else []) + [a for a, *_ in zooms]
    a = f"[0:a]atrim=0:{dur},asetpts=PTS-STARTPTS,apad=whole_dur={total}"
    inputs = ["-ss", str(ss), "-t", str(dur), "-i", src]
    if wz:
        inputs += ["-i", whoosh(os.path.join(tmp, "whoosh.wav"))]
        n = len(wz)
        a += f"[a0];[1:a]asplit={n}" + "".join(f"[w{i}]" for i in range(n)) + ";" + ";".join(
            f"[w{i}]adelay={int(t * 1000)}|{int(t * 1000)}[d{i}]" for i, t in enumerate(wz)) + ";[a0]" + \
            "".join(f"[d{i}]" for i in range(n)) + f"amix=inputs={n + 1}:normalize=0:duration=first"
    a += f",atrim=0:{total},aformat=sample_rates=48000:channel_layouts=stereo[a]"
    run(["ffmpeg", "-y", *inputs, "-filter_complex", vf + ";" + a, "-map", "[v]", "-map", "[a]",
         "-t", str(total), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", out])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=os.path.join(ROOT, "reels", "S3_do_shesti_ep3.mp4"))
    a = p.parse_args()
    tmp = tempfile.mkdtemp()
    parts = []

    def add(name, *args, **kw):
        o = f"{tmp}/{len(parts):02d}_{name}.mp4"
        clip(*args[:1], o, tmp, *args[1:], **kw)
        parts.append(o)

    # 0. Холодный старт: свадьба, Алсу спотыкается с тарелками → стоп-кадр
    add("cold", f"{D}/s0.mp4", 0.3, 1.3, None, (), zooms=[(0.85, 9, 1.4, 0.4, 0.35)],
        freeze=1.6, freeze_text=("СТОП.", "ДАВАЙТЕ ПО ПОРЯДКУ"), badge=False)
    # 1. «Ранее в сериале»
    prev = [label("РАНЕЕ В «ДО ШЕСТИ»", 200, 48, F_HEAD, "white", box="0x000000DD")]
    add("prev1", f"{S1}/s8.mp4", 0.2, 1.1, None, [(0, 2, "«Три тарелки?!»")], extra=prev, whooshes=[0.0], badge=False)
    add("prev2", f"{S2}/s2.mp4", 0.2, 1.1, None, [(0, 2, "«Сорок штук?»")], extra=prev, badge=False)
    add("prev3", f"{S2}/s7.mp4", 0.0, 1.6, None, [(0, 2, "«Свадьбу перенесли. На завтра»")], extra=prev, badge=False)
    # 2. Интервью Алсу + наезд на «нервный глаз»
    add("th_alsu", f"{D}/s1.mp4", 0.0, 5.0, "23:12", [(0.3, 3.2, "— Сорок тарелок. За одну ночь."),
                                                     (3.2, 5.0, "— Я абсолютно спокойна.")],
        zooms=[(4.2, 9, 2.0, 0.45, 0.18)], extra=lower_third("АЛСУ", "сырные тарелки на заказ · не спала 19 ч", 0.2, 2.6))
    # 3. Ночь: Камиля засыпает
    add("night", f"{D}/s2.mp4", 1.5, 3.5, "01:40", [(0.1, 2.0, "— Камиля! Не спать!"), (2.0, 3.5, "— Я не сплю!")],
        extra=counter("12/40"))
    # 4. Интервью Камили
    add("th_kamila", f"{D}/s3.mp4", 0.5, 4.3, "01:41", [(0.1, 3.1, "— Я хотела снять тикток. А снимаю сериал.")],
        zooms=[(3.1, 9, 1.5, 0.62, 0.42)], extra=lower_third("КАМИЛЯ", "сестра · 16 · оператор поневоле", 0.1, 2.4))
    # 5. Кот: противостояние, наезд на кота
    add("cat", f"{D}/s4.mp4", 0.0, 5.0, "03:15", [(0.0, 2.4, "— Барсик. Не смей."), (2.8, 5.0, "— Барсик!!!")],
        zooms=[(2.0, 2.9, 1.6, 0.62, 0.45)], extra=counter("27/40"))
    # 6. Рассвет: 40/40 через сервис
    add("dawn", f"{D}/s5.mp4", 1.0, 4.0, "05:40", [(0.0, 2.2, "— Сорок из сорока!"), (2.2, 4.0, "— Отправила!")],
        extra=counter("40/40") + [label("ФОТО КАК ЕСТЬ + СЕРВИС", 1180, 44, F_HEAD, "white", box="0xE2401CEE")])
    # 7. Доказательство
    o = f"{tmp}/{len(parts):02d}_split.mp4"
    split(f"{PAIR}/03_syrnaya_tarelka_before.jpg", f"{PAIR}/03_syrnaya_tarelka_after.jpg", 2.4, o)
    parts.append(o)
    # 8. Награда: свадьба, гости фоткают тарелки
    add("wedding", f"{D}/s6.mp4", 0.8, 4.2, "14:20", [(1.0, 4.2, "«Девочки, кто делал тарелки? Хочу такие на юбилей!»")],
        extra=[label("СУББОТА · СВАДЬБА", 200, 46, F_HEAD, "white", box="0x000000DD") + ":enable='lt(t,1.6)'"])
    # 9. Поворот: звонок → медленный взгляд в камеру → наезд
    add("stare", f"{D}/s7.mp4", 0.0, 5.0, "14:31", [(0.2, 3.1, "«Алсу, через неделю свадьба на двести человек. И десерты»")],
        zooms=[(3.5, 9, 1.9, 0.5, 0.2)])
    # 10. Финальное интервью — крючок на кроссовер
    add("th_end", f"{D}/s8.mp4", 0.0, 5.0, None, [(0.5, 2.6, "— Десерты я не умею."), (3.2, 5.0, "— Но я знаю, кто умеет.")],
        zooms=[(3.2, 9, 1.4, 0.5, 0.33)])
    cta(f"{tmp}/cta.mp4", 2.5, "Серия 4: кто умеет десерты?", "4trends.app")
    parts.append(f"{tmp}/cta.mp4")

    with open(f"{tmp}/list.txt", "w") as fh:
        fh.writelines(f"file '{x}'\n" for x in parts)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c:v", "libx264",
         "-preset", "medium", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", a.out])
    print("OK", a.out)


if __name__ == "__main__":
    main()
