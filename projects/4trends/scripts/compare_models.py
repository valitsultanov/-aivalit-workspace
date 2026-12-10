#!/usr/bin/env python3
"""Сравнение двух моделей на одном опорном кадре: склейка рядом (A | B) с подписями
и технические метрики (разрешение, fps, битрейт, резкость, «тряска» камеры).

  python3 scripts/compare_models.py --a media/nb3/selfie_magi2.mp4 --la "MAGI-2" \
      --b media/nb3/selfie_happywan.mp4 --lb "Happy Wan" --out reels/CMP_selfie.mp4
"""
import argparse, json, os, subprocess
import numpy as np
from build_reel import run, label, F_HEAD

W, H = 540, 960  # половинки для склейки 1080x960


def probe(path):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "stream=codec_type,width,height,r_frame_rate:format=duration,bit_rate", "-of", "json", path]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    n, d = map(int, v["r_frame_rate"].split("/"))
    return {"res": f'{v["width"]}x{v["height"]}', "fps": round(n / d, 2),
            "dur": round(float(j["format"]["duration"]), 2),
            "kbps": int(int(j["format"].get("bit_rate", 0)) / 1000),
            "audio": any(s["codec_type"] == "audio" for s in j["streams"])}


def frames(path, n=24, w=270, h=480):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-vf",
        f"fps=3,scale={w}:{h},format=gray", "-frames:v", str(n), "-f", "rawvideo", "-"])
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)


def metrics(path):
    f = frames(path)
    lap = lambda x: np.var(x[1:-1, 1:-1] * 4 - x[:-2, 1:-1] - x[2:, 1:-1] - x[1:-1, :-2] - x[1:-1, 2:])
    sharp = float(np.mean([lap(x) for x in f]))
    motion = float(np.mean(np.abs(np.diff(f, axis=0)))) if len(f) > 1 else 0.0
    return {"sharpness": round(sharp, 1), "motion": round(motion, 2)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--a", required=True); p.add_argument("--la", required=True)
    p.add_argument("--b", required=True); p.add_argument("--lb", required=True)
    p.add_argument("--out", required=True)
    a = p.parse_args()
    for path, lab in ((a.a, a.la), (a.b, a.lb)):
        print(lab, {**probe(path), **metrics(path)})
    def side(audio_idx, tag):
        # подпись «· ЗВУК» показывает, чей звук сейчас играет
        la = a.la + (" · ЗВУК" if audio_idx == 0 else ""); lb = a.lb + (" · ЗВУК" if audio_idx == 1 else "")
        vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,"
              + label(la, 30, 36, F_HEAD, "white", box="0x000000AA") + "[l];"
              f"[1:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,"
              + label(lb, 30, 36, F_HEAD, "white", box="0xE2401C") + "[r];"
              f"[l][r]hstack=shortest=1,format=yuv420p[v];[{audio_idx}:a]aresample=48000[a]")
        out = a.out.replace(".mp4", f".{tag}.part.mp4")
        run(["ffmpeg", "-y", "-i", a.a, "-i", a.b, "-filter_complex", vf, "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-c:a", "aac", "-ar", "48000",
             "-shortest", out])
        return out
    parts = [side(0, "a"), side(1, "b")]  # два прохода: сначала звук A, затем звук B
    lst = a.out + ".txt"
    open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in parts))
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", a.out])
    for x in parts + [lst]:
        os.remove(x)
    print("OK", a.out)


if __name__ == "__main__":
    main()
