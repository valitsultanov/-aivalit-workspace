#!/usr/bin/env python3
"""Hook x Meat x CTA variant builder (the "50 hooks x 3-5 meats x 1-3 CTAs" method).

Usage: python3 variants.py pack.json

pack.json:
{
  "out_dir": "day-01",                 # relative to pack.json
  "hook_dur": 3.0,                     # seconds of the new hook
  "ctas": {"C1": "The 0–6 month guide → link in bio", ...},
  "meats": {
    "sleep": {"spec": "/abs/path/spec9.json", "src_dir": "/abs/path"},   # a finished combo spec
    ...
  },
  "variants": [
    {"meat": "sleep", "hook_id": "H01", "type": "pain",
     "text": "Your 4-month-old suddenly\\nwakes up *every hour*?",
     "visual": {"src": "c91.mp4", "start": 0, "layout": "full"},   # any combo.py segment keys (no dur)
     "cta": "C2"},
    ...
  ]
}

For each variant the meat's original hook (segment 0 + captions that start inside it)
is replaced by the new hook; everything else is shifted in time; the CTA caption text
is swapped. Writes <out_dir>/<meat>_<hook_id>_<cta>.mp4 and appends to <out_dir>/tracker.csv.
"""
import copy, csv, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def shift(items, delta, cut):
    out = []
    for it in items or []:
        if it["t0"] < cut:
            continue
        it = dict(it); it["t0"] += delta; it["t1"] += delta
        out.append(it)
    return out


def build_variant(meat, v, hook_dur, cta_text, out_path, tmp_dir):
    spec = json.load(open(meat["spec"]))
    orig = spec["segments"][0]["dur"]
    delta = hook_dur - orig
    seg = dict(v["visual"]); seg["dur"] = hook_dur
    seg.setdefault("audio", 0.6 if seg.get("src", "").endswith(".mp4") and seg.get("layout", "full") == "full" else 0)
    spec["segments"] = [seg] + spec["segments"][1:]
    caps = shift(spec.get("captions"), delta, orig - 0.05)
    for c in caps:
        if c.get("style") == "CTA":
            c["text"] = cta_text
    caps.insert(0, {"t0": 0.0, "t1": hook_dur - 0.05, "style": v.get("style", "Big"), "text": v["text"]})
    spec["captions"] = caps
    for k in ("hud", "callouts", "numbers"):
        if k in spec:
            spec[k] = shift(spec[k], delta, orig - 0.05)
    spec["src_dir"] = meat["src_dir"]
    if spec.get("music") and not os.path.isabs(spec["music"]):
        spec["music"] = os.path.join(meat["src_dir"], spec["music"])
    spec["out"] = os.path.abspath(out_path)
    sp = os.path.join(tmp_dir, os.path.basename(out_path).replace(".mp4", ".json"))
    json.dump(spec, open(sp, "w"), ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(HERE, "combo.py"), sp], check=True,
                   stdout=subprocess.DEVNULL)
    return spec["captions"][-1]["t1"] if caps else None


def main():
    pp = os.path.abspath(sys.argv[1]); base = os.path.dirname(pp)
    pack = json.load(open(pp))
    out_dir = os.path.join(base, pack["out_dir"]); os.makedirs(out_dir, exist_ok=True)
    tmp_dir = os.path.join(out_dir, "specs"); os.makedirs(tmp_dir, exist_ok=True)
    hook_dur = pack.get("hook_dur", 3.0)
    tracker = os.path.join(out_dir, "tracker.csv")
    new = not os.path.exists(tracker)
    only = set(sys.argv[2:])
    with open(tracker, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["file", "meat", "hook_id", "hook_type", "hook_text", "visual", "cta",
                        "posted_on", "platform", "views", "avg_watch_s", "3s_hold_%", "likes",
                        "comments", "saves", "shares", "link_clicks", "notes"])
        for v in pack["variants"]:
            name = f'{v["meat"]}_{v["hook_id"]}_{v["cta"]}.mp4'
            if only and name not in only:
                continue
            out = os.path.join(out_dir, name)
            build_variant(pack["meats"][v["meat"]], v, hook_dur, pack["ctas"][v["cta"]], out, tmp_dir)
            w.writerow([name, v["meat"], v["hook_id"], v.get("type", ""), v["text"].replace("\n", " "),
                        os.path.basename(v["visual"]["src"]), v["cta"]] + [""] * 11)
            print("built", name, flush=True)


if __name__ == "__main__":
    main()
