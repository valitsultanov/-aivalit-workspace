#!/usr/bin/env python3
"""Parse explainer scripts (A-*.md … H-*.md) -> explainers.json + explainers.csv.

Also: assigns the X-Hero form and a prop per line (for the Remotion renderer),
and fails on stop-list words (token, prices, points…) from 00-BRIEF.md.
Usage: python3 build.py
"""
import csv, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CTA = {
    "IXIA": "Meet Ixia — our AI producer. Link in bio.",
    "CLOSED": "You're already playing. Ready for the next level? Talk to Ixia — link in bio.",
}
# Stop-list (see 00-BRIEF.md §3). Regex, case-insensitive. Checked in spoken + on-screen text.
STOP = [r"\btoken", r"\bcoin\b", r"\bcrypto", r"\bblockchain", r"\$\s?\d", r"11[ ,]?000", r"\b1111\b",
        r"\bpoints\b", r"\bprize", r"guarantee", r"\bbillion views", r"500 ?m", r"china", r"shenzhen"]

# X-Hero form per video: keyword rules on title+VO, then pillar default.
FORM_RULES = [
    ("GOD", r"level (8|eight)|levels eight|level 11|day 111|top levels|after \"successful\"|warrior"),
    ("BOXER", r"48|game over|silence|excuse|motivation is a myth|cruel|fight|scared|self-made"),
    ("BUSINESS", r"business|founder|deal|client|expert|ceo|real estate|company|closed game"),
    ("ATHLETE", r"marathon|\brun\b|sport|health|adventure|athlete|surf|iceland|family"),
    ("AI", r"\bai\b|hollywood|studio|chatbot"),
    ("KARATE", r"mission|proof|skill|next move|33 days"),
]
PILLAR_FORM = {"A": "ORIGINAL", "B": "ATHLETE", "C": "KARATE", "D": "AI", "E": "AI",
               "F": "BUSINESS", "G": "BOXER", "H": "ORIGINAL"}

# Prop per line: first matching keyword in the VISUAL text -> component name.
PROPS = [
    ("ixia", r"\bixia\b"), ("gameover", r"game over|\bburst|hourglass|\b48h\b"), ("gate", r"\bgate|\block(ed)?\b"),
    ("ladder", r"\bladder|\bsteps?\b|\blevels?\b"), ("proof", r"\bproof\b|✓"), ("doors", r"\bdoors?\b"),
    ("crowd", r"\bcrowd|\baudience|\bfollowers?\b|\bpeople\b|\bteam\b|\bfans?\b"),
    ("ring", r"\bring\b|\b33\b|\b111\b|\btimer|\bstopwatch|\bclock|\bcalendar"),
    ("card", r"\bcards?\b|\bmissions?\b"), ("flag", r"\bflag|\bmountain|\bgoal\b|\btrophy"),
    ("phone", r"\bphone|\bvideo|\bcamera|\bfilm|\bepisode|\btv\b|\bscreen|\bthumbnail"),
    ("scales", r"\bscales|\bfair\b"), ("loop", r"\?|\bloop\b"), ("proof", r"\bstamp"),
]


def form_for(v):
    if v.get("form_override"):
        return v["form_override"]
    if v["pillar"] == "B":
        t = (v["title"] + " " + v.get("hook", "")).upper()
        for k, f in (("HAPPINESS", "ORIGINAL"), ("FAMILY", "ATHLETE"), ("MEDIA", "AI"), ("BUSINESS", "BUSINESS"), ("DEAL", "BUSINESS"), ("LIFE", "ATHLETE"), ("ADVENTURE", "ATHLETE")):
            if k in t:
                return f
    text = (v["title"] + " " + " ".join(l["vo"] for l in v["lines"][:-1])).lower()
    if v["pillar"] == "D" and "ixia" in text:
        return "AI"
    if v["pillar"] == "A" and not re.search(FORM_RULES[0][1] + "|" + FORM_RULES[1][1], text):
        return "ORIGINAL"
    for form, rx in FORM_RULES:
        if re.search(rx, text):
            return form
    return PILLAR_FORM[v["pillar"]]


def prop_for(visual):
    low = re.sub(r"@.*$", "", visual).lower()
    for name, rx in PROPS:
        if re.search(rx, low):
            return name
    return "hero"


DROP = {"icon", "generic", "sheet", "figure", "bubble", "fake", "a", "the", "big", "small"}


def _quoted(visual):
    return [q.strip() for q in re.findall(r'"([^"]{1,30})"', visual) if q.strip() not in ("?", "?!")]


def _segments(vo):
    rx = r"(?<=[.!…?])\s+" if '"' in vo else r"(?<=[.!…?])\s+|,\s+"
    return [p.strip(" .,…—-") for p in re.split(rx, vo) if p.strip(" .,…—-")]


NEG = r"\b(?:not|no|isn't|aren't|won't|don't|doesn't|never)\s+(?:a |an |the |by |to |more |about )?([A-Za-z][\w'-]+)"


def _cross_word(vo, visual, q):
    if q and q[0] == q[0].upper():
        return q[0]
    head = re.split(r"\s+crossed out", visual, flags=re.I)[0]
    head = re.split(r"[;,:]", head)[-1]
    words = [w for w in head.split() if w.lower() not in DROP and re.match(r"[\w$-]", w)]
    if 1 <= len(words) <= 2:
        return " ".join(words)
    if m := re.search(NEG, vo, re.I):
        return m[1]
    return None


def scene_for(vo, visual, prop, video_lines, nmax):
    """Pick a parametric scene filled with this line's own words (None = keep prop/hero)."""
    if m := re.search(r"@(\w+)(?::(.+))?$", visual):
        t, arg = m[1], [x.strip() for x in (m[2] or "").split("/")]
        if t == "hero":
            return None
        if t in ("cross", "quote", "button", "viewer"):
            return {"type": t, "text": arg[0]}
        if t == "stat":
            return {"type": t, "text": arg[0], **({"sub": arg[1]} if len(arg) > 1 else {})}
        if t == "versus":
            return {"type": t, "a": arg[0], "b": arg[1]}
        if t == "steps":
            return {"type": t, "n": int(arg[0]), "k": int(arg[1]), "text": arg[2] if len(arg) > 2 else None}
        if t in ("list", "bars"):
            return {"type": t, "items": arg, "k": 1}
    low = visual.lower()
    q = _quoted(visual)
    if prop == "ixia":
        return None
    if low.startswith("viewer voice"):
        return {"type": "viewer", "text": vo}
    if "crossed out" in low or "✗" in visual:
        t = _cross_word(vo, visual, q)
        if t:
            return {"type": "cross", "text": t.upper()[:24]}
    if "button" in low and q:
        return {"type": "button", "text": q[0].upper()}
    if m := re.search(r"\b([A-Z][A-Z0-9 ]{1,14}?)\s+vs\.?\s+([A-Z][A-Z0-9 ]{1,14})\b", visual):
        return {"type": "versus", "a": m[1].strip(), "b": m[2].strip()}
    seg_vo = vo.strip(" .…")
    short = seg_vo if len(seg_vo.split()) <= 3 and ":" not in seg_vo else None
    if m := re.search(r"\b(path|road|line) with (\d+) (stones|steps|stops)", low):
        return {"type": "steps", "n": int(m[2]), "k": 1, "text": None}
    if m := re.search(r"\b(stone|arrow|slot|step|line|door) (\d+)\b", low):
        k = int(m[2])
        lab = vo.split(":")[0] if ":" in vo and len(vo.split(":")[0].split()) <= 3 else short
        return {"type": "steps", "n": max(nmax, k), "k": k, "text": (lab or "").upper()[:22] or None}
    if re.fullmatch(r'["“].+["”][.!?]?', vo.strip()):
        return {"type": "quote", "text": vo.strip().strip('"“”')}
    if prop not in ("hero", "loop"):
        return None
    if "bars" in low:
        return {"type": "bars", "items": ["LIFE", "MEDIA", "BUSINESS"], "k": 1}
    if q and len(q[0]) <= 18 and q[0] == q[0].upper():
        return {"type": "stat", "text": q[0]}
    if m := re.search(r"\b(\d+)\s*(to|–|-)\s*(\d+)\b", vo):
        return {"type": "stat", "text": f"{m[1]}–{m[3]}"}
    if m := re.search(r"\b(\d+)\s*(hours?|days?|km|minutes?|weeks?|missions?|games?)\b", vo, re.I):
        return {"type": "stat", "text": m[1], "sub": m[2].upper()}
    seg = _segments(vo)
    if len(seg) >= 3 and all(len(x.split()) <= 5 for x in seg):
        return {"type": "list", "items": seg[:5]}
    if len(seg) == 2 and all(len(x.split()) <= 4 for x in seg):
        a, b = seg
        fa, fb = a.split()[0].lower(), b.split()[0].lower()
        if fa == fb or fa in ("same", "like") or fb in ("not", "no") or fa in ("not", "no"):
            return {"type": "versus", "a": a.upper(), "b": b.upper()}
    return None

def parse(path):
    out, cur = [], None
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if m := re.match(r"## (TGX-\d{3}) \| (.+)", line):
            cur = {"id": m[1], "title": m[2].strip(), "lines": []}
            out.append(cur)
        elif cur is None:
            continue
        elif line.startswith("pillar:"):
            for kv in line.split("|"):
                k, _, val = kv.partition(":")
                cur["form_override" if k.strip() == "form" else k.strip()] = val.strip()
            cur["len"] = int(cur["len"])
        elif line.startswith("hook:"):
            cur["hook"] = line[5:].strip()
        elif line.startswith("- "):
            vo, _, vis = line[2:].partition("||")
            cur["lines"].append({"vo": vo.strip(), "visual": vis.strip(), "prop": prop_for(vis)})
        elif line.startswith("comment:"):
            cur["comment"] = line[8:].strip()
        elif line.startswith("caption:"):
            cur["caption"] = line[8:].strip()
    return out


def main():
    vids = []
    for f in sorted(glob.glob(os.path.join(HERE, "[A-H]-*.md"))):
        vids += parse(f)
    errors = []
    ids = [v["id"] for v in vids]
    if len(vids) != 100 or len(set(ids)) != 100:
        errors.append(f"expected 100 unique ids, got {len(vids)} / {len(set(ids))}")
    for v in vids:
        for k in ("pillar", "len", "emotion", "trigger", "cta", "accent", "hook", "comment", "caption"):
            if k not in v:
                errors.append(f"{v['id']}: missing {k}")
        if not 5 <= len(v["lines"]) <= 10:
            errors.append(f"{v['id']}: {len(v['lines'])} lines")
        spoken = " ".join([v.get("hook", ""), v["title"], v.get("comment", ""), v.get("caption", "")]
                          + [l["vo"] for l in v["lines"]])
        for rx in STOP:
            if m := re.search(rx, spoken, re.I):
                errors.append(f"{v['id']}: stop-list hit '{m[0]}'")
        v["form"] = form_for(v)
        v["cta_text"] = CTA.get(v.get("cta"), "")
        v["words"] = sum(len(l["vo"].split()) for l in v["lines"])
        nmax = 4
        for l in v["lines"]:
            for mm in re.finditer(r"\b(?:stone|arrow|slot|step|line|door) (\d+)\b|with (\d+) (?:stones|steps)", l["visual"].lower()):
                nmax = max(nmax, int(mm[1] or mm[2]))
        for i, l in enumerate(v["lines"]):
            last = i == len(v["lines"]) - 1
            l["scene"] = None if last else scene_for(l["vo"], l["visual"], l["prop"], v["lines"], nmax)
    if errors:
        print("\n".join(errors)); sys.exit(1)
    from collections import Counter
    sc = Counter((l["scene"] or {}).get("type", l["prop"]) for v in vids for l in v["lines"])
    print("scenes:", dict(sc.most_common()))
    json.dump(vids, open(os.path.join(HERE, "explainers.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, "explainers.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "pillar", "title", "hook", "form", "len_s", "words", "emotion", "trigger", "cta",
                    "script_vo", "visuals", "comment_prompt", "caption"])
        for v in vids:
            w.writerow([v["id"], v["pillar"], v["title"], v["hook"], v["form"], v["len"], v["words"], v["emotion"],
                        v["trigger"], v["cta"], "\n".join(l["vo"] for l in v["lines"]),
                        "\n".join(l["visual"] for l in v["lines"]), v["comment"], v["caption"]])
    from collections import Counter
    print(f"OK: {len(vids)} explainers")
    print("forms:", dict(Counter(v["form"] for v in vids)))
    print("cta:", dict(Counter(v["cta"] for v in vids)), "| words avg:", sum(v["words"] for v in vids) // len(vids))


if __name__ == "__main__":
    main()
