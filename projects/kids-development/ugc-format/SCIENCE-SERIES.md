# Science series: "Why does my baby…?" (2026-12-09)

Viewer path the video must walk: **"I deal with this every day" → "now I understand the science" → "that's me" → "I need this guide".**

Structure (one Happy Wan 720p take, 44 s, plus a hologram J-cut):
1. 0–~15 s: the sharp **"Why does…?"** question as a big caption over an anatomy hologram; her voice explains the science (presenter audio continues under the cut-in).
2. ~15–38 s: cut back to her: the **recognition scene** in second person ("if you're on the couch at 2 a.m. thinking…"), reframed as biology, plus one practical rule and red flags.
3. Last 4 s: CTA keyword → free 0–6 month guide. AI label throughout.

The recognition part is written in second person on purpose: the presenter is AI-generated, so she does not tell invented first-person stories ("with my first baby…"). Viewers recognise themselves in a concrete scene instead.

## 1 · HUNGRY: Why does my newborn want to eat every hour?
Hologram: stomach growing cherry → walnut → egg (`3958f356-0964-4afa-b286-fb448b2563b3`). Frame: sofa + nursing pillow (`69264669…`). Take `fda82ae9-f898-4037-8fe3-c6eeb003c11a`.
> Why does your newborn want to eat every single hour? Here's the science. On day one, their stomach is the size of a cherry.
> By day three, a walnut. By one month, about the size of an egg. And breast milk empties from that tiny stomach in about an
> hour and a half. Tiny tank, emptied fast. So if you're on the couch at two a.m. thinking, didn't I just feed you? That's
> not you, and it's not your milk. That's biology. Watch the diapers, not the clock: six or more wet ones a day means they're
> getting enough. Comment HUNGRY, and I'll send you our free zero-to-six-month guide.

Facts: stomach capacity ~5–7 ml day 1 (cherry), ~22–27 ml day 3 (walnut), ~80–150 ml at 1 month (egg); breast milk gastric emptying is fast (~1–1.5 h); ≥6 wet diapers/day after day 5.

## 2 · SPIT: Why does my baby spit up after every feed?
Hologram: esophagus + stomach, loose ring valve (lower esophageal sphincter) letting milk back up (`cae79bd8-11c6-4f6b-989d-880eb096e9c6`). Frame: kitchen, baby on shoulder, burp cloth (`732af28a…`). Take `a59de8b2-5706-4077-830e-225684c0d584`.
> Why does your baby spit up after every single feed? Here's the science. At the top of the stomach there's a ring of muscle,
> a valve that keeps milk down. In newborns, it's still loose, and the stomach is tiny. So when it fills up, milk slips right
> back out. That valve gets stronger with time, and most babies outgrow spit-up by their first birthday. So if you're changing
> your shirt three times a day and every burp cloth in the house is wet, that's not a broken baby. Happy and gaining weight?
> It's laundry, not a problem. But forceful vomiting, green spit-up, or blood? Call your doctor. Comment SPIT, and I'll send
> you our free zero-to-six-month guide.

Facts: physiological reflux from an immature lower esophageal sphincter; peaks ~4 months, resolves in most by 12 months ("happy spitter"); red flags: projectile/forceful vomiting, bilious (green), blood, poor weight gain (AAP, NASPGHAN).

## 3 · NAP: Why does my baby wake up every 45 minutes?
Hologram: newborn brain cycling between deep-blue slow waves and orange active-sleep flicker (`cb0150d9-735c-466f-b70d-082b5ce14370`). Frame: night, crib (`ca2a5b26…`). Take `a2991ea4-43b6-4137-9b39-8fe95942501d`.
> Why does your baby wake up every forty-five minutes? Here's what's happening in their brain. An adult sleep cycle is about
> ninety minutes. A newborn's is only about fifty. And half of it is light, active sleep, where they twitch, grunt, and wake
> easily. At the end of every cycle, they surface, and look for whatever helped them fall asleep. So if you finally sit down,
> open your phone, and forty-five minutes later they're crying again, that's not bad sleep, and it's not you. That's a newborn
> brain. Cycles get longer around three to four months. Comment NAP, and I'll send you our free zero-to-six-month guide.

Facts: infant sleep cycle ~50–60 min vs ~90 min in adults; ~50% active (REM-like) sleep in newborns; consolidation and longer cycles from ~3–4 months.

## Build log (2026-12-09)
- Takes: Happy Wan 720p 44 s, one take each, no repeats/stutters (glance transcript check). Science part ends at 15.1 s (HUNGRY), 17.1 s (SPIT), 18.7 s (NAP).
- Holograms (12 s) with the burned "Why does…?" question (`tools/combo/hook_caption.py`), slowed with setpts ×1.27 / ×1.43 / ×1.56 to cover the science part, then cut-in at take 0, at=0 (presenter audio continues under it).
- Output: `sci-hungry.mp4`, `sci-spit.mp4`, `sci-nap.mp4` (44 s, 1080×1920), specs `spec-sci-*.json`. CTA pill in the last ~5 s, AI label throughout.
