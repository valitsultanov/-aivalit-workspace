# Pain series: top-3 parent pains, 0–6 months (2026-12-09)

Why these three: across parent surveys and research, the main reasons parents seek help in the first months are
**crying, sleep and feeding** (a systematic review: up to a third of parents seek help, mainly for crying, spitting up and
interrupted sleep; feeding "is my baby getting enough" tops fear lists; interrupted sleep is the #1 sleep complaint at 4 months).
Sources: PMC9113474 (Vilar-Compte 2022), tandfonline 10.1080/15402002.2022.2156867, talker.news 2022 Google-search study, The Bump.

Format: 2–4 s **pain hook clip** (real-looking crying baby, its own crying audio, big caption with the pain), then the same
presenter (Seedream 5 Pro frame) in ONE Happy Wan 720p take (~38 s), hologram/b-roll optional, CTA keyword, AI label.
Cost per video ≈ 2.5 (frame) + ~11 (hook 4 s) + ~105 (38 s take) ≈ 120 credits.

## 1 · CRY — evening screaming
Hook caption: `*Screaming* every evening and *nothing* works?`
> If your baby screams every evening and nothing works, this is for you. You're not doing anything wrong. Crying peaks
> around six weeks, and it's often worst in the evening, because their brain can't filter all the noise and light yet.
> What helps: swaddle, hold them on their side, shush loud near the ear, and sway. Lights down, noise down. And if you're
> about to lose it, lay baby on their back in the crib and step away for five minutes. That's okay. Fever, vomiting, or a
> weak, high-pitched cry? Call your doctor. Comment CRY for our free zero-to-six-month guide.

Facts: crying peaks ~6–8 weeks, evening clustering (PURPLE crying); 5 S's (side/stomach position is only for soothing in
arms, sleep always on back); "put baby down safely and walk away" is the AAP/NHS shaken-baby prevention advice.

## 2 · SLEEP — wakes the second you put them down
Hook caption: `Wakes up the *second* you put them down?`
> Your baby falls asleep in your arms, and the second you put them down, they wake up screaming. Sound familiar? It's not
> a bad habit. Newborns start in light sleep for about twenty minutes, so they feel every move. Wait until their arms go
> floppy. Warm the sheet with your hand first, lay them down feet first, and keep your hand on their chest for a minute.
> Most babies get better at this after three to four months. And always on their back, in an empty crib. Comment SLEEP
> for our free zero-to-six-month guide.

Facts: newborns enter sleep through active/REM sleep (~20 min) before deep sleep; "floppy arm" test; back to sleep, bare crib (AAP).

## 3 · MILK — is my baby getting enough?
Hook caption: `Crying *after* every feed? Is it *enough*?`
> Your baby cries after feeding, wants to eat every hour, and you're scared they're not getting enough. Here's how to
> know. Count wet diapers: by day five, six or more a day. Check the weight: back to birth weight by about two weeks. And
> after a feed, a full baby has relaxed, open hands. Evening cluster feeding is normal, that's how they build your supply.
> But fewer wet diapers, dark pee, or a baby too sleepy to eat? Call your pediatrician today. Comment MILK for our free
> zero-to-six-month guide.

Facts: ≥6 wet diapers/day from day 5–6; regain birth weight by 10–14 days; relaxed hands = satiety cue; cluster feeding normal (AAP, NHS, La Leche League).

## Build log (2026-12-09)
- Frames (Seedream 5 Pro, identity refs = grunting/hiccups frames): CRY `dab3547e…` (evening lamp), SLEEP `ca2a5b26…` (night, crib), MILK `d6652388…` (day, sofa). Prompting "shot from the phone's point of view, no phone visible" kept the phone out.
- Hook clips, Happy Wan 4 s 720p text-to-video with crying audio: `d6f172af…` (screaming in arms), `6995a7ac…` (put down → wakes), `439659a9…` (hungry rooting). Pain caption burned in with `tools/combo/hook_caption.py`, audio loudnormed.
- Talking takes, Happy Wan 720p: CRY 40 s `67afb0f3-8c09-4d67-b9f1-b1a7e7172605`, SLEEP 38 s `749038ad-73b6-45fd-8335-8bd90ce658f1`, MILK 38 s `5075847c-ed68-481c-b932-f4b369d3b5b5`. All three verbatim, no repeats (glance: lips 3, voice 3–4). Render ~30–35 min each, in parallel.
- Finals: `pain-cry.mp4` (44 s), `pain-sleep.mp4` (42 s), `pain-milk.mp4` (42 s); specs `spec-*.json`. Total spend ≈ 360 cr.
