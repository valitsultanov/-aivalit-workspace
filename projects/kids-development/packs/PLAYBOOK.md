# Daily pack: Hook × Meat × CTA (Hormozi formula)

**Idea:** one strong ad = **hook** (first 3 s) × **meat** (the body: hologram + tips) × **CTA**. The hook decides 80% of the result, so we test many hooks on proven meat rather than making new videos from scratch.

- **Meat (3–5):** our finished videos 01–12, minus their hook. Credits are already spent, so each re-cut costs 0 credits.
- **Hooks (50):** new text plus one of 4 visual types: original scene / hologram / result-first (the happy ending at the start) / still with zoom (POV). The bank is in `HOOKS.md`.
- **CTA (1–3):** C1 "The 0–6 month guide → link in bio" · C2 "Save this · full guide in bio" · C3 "Follow for more · guide in bio".

## Daily cycle (about 15 videos)
1. **Morning:** I build the pack, `python3 tools/combo/variants.py packs/day-NN.json` (3 meats × 5 hooks, CTAs rotated). The hook is 3 s, not the old 4.8 s; shorter means a better 3-second hold.
2. **Post:** 3–5 videos a day per account (TikTok + Reels + Shorts). Use the captions from `series/tiktok-captions.md`.
3. **After 48 h:** fill in `day-NN/tracker.csv`: views, average watch time, 3s hold %, saves, link clicks.
4. **Rules:**
   - **Hook:** 3s hold < 60% means the hook is dead. A hook in the top 20% by views and hold means take its type and wording to other meats.
   - **Meat:** if the average watch time is good but saves and clicks are low, the meat is weak; replace it or add a stronger tip.
   - **CTA:** compare link_clicks/views across CTAs for the same meat. After about 30 videos, keep 1–2 CTAs.
5. **Next day:** 60% of hooks are variations on the winners, 40% are new types from the bank. A winning meat gets new hooks first.
6. **Once a week:** make 1–2 new meats (new topics) from the most commented questions.

Files: `day-NN.json` is the pack recipe; `day-NN/specs/` holds the specs for each video; `day-NN/tracker.csv` is the results table. The mp4 files are not stored in git (they are too heavy); they are sent in chat and can be rebuilt with one command while the sources are in the scratchpad (the Higgsfield job ids are in the series READMEs).
