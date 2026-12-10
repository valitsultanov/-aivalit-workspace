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
    low = visual.lower()
    for name, rx in PROPS:
        if re.search(rx, low):
            return name
    return "hero"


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
    if errors:
        print("\n".join(errors)); sys.exit(1)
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
