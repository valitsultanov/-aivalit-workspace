# Breakdown of the reference: "expert UGC with props" (88 s, a supplement ad)

Sources: Higgsfield analysis (transcript, shots), plus my own measurements of the audio and cuts (ffmpeg + librosa).

## 1. Script (structure with timings)
| Time | Block | What he says / does |
|---|---|---|
| 0–6 s | **Hook: pain + "secret knowledge"** | "If your belly looks 9 months pregnant after every meal… nobody's gonna tell you this except me." Two torso mannequins, he squeezes the "belly". |
| 6–14 s | **Myth-busting** | "This is not fat. This is not what you're eating… eat less, move more — none of that touches the cause." |
| 14–24 s | **Live demo** | He makes the drink on camera: water, powder, lemon. Hands and props fill the frame. |
| 24–31 s | **Mechanism** | "breaks down the buildup… forces your system to flush it out" (pseudo-science). |
| 31–40 s | **Future pacing** | Pulls the waistband out: "People are gonna ask what surgery you had". |
| 41–66 s | **Product + "my clients"** | Two capsules every morning, "my clients come back telling me…". |
| 66–76 s | **Trust + scarcity** | "the only brand I trust… third-party tested… if you see it in stock, consider yourself lucky". |
| 76–88 s | **CTA ×3** | Amazon search, link in bio, **"Comment TEA and I'll send you the recipe — but you must be following me."** |

## 2. Why it feels "real and expert" (measured)
- **Pace without dead air:** about 2.6 words/s, and only **9 pauses longer than 0.25 s in 88 s**. Speech runs continuously, pauses are 0.3–0.4 s and only between blocks.
- **Lively intonation, no shouting:** median pitch 127 Hz, range **8–12 semitones** (in the hook it widens to 11.7). Pitch drops on "technical" claims (authority) and rises on the hook and CTA. Loudness is even (range about 14 dB).
- **Long takes:** only **5 cuts in 88 s** (15, 24, 32, 41, 67 s). One location (kitchen). No B-roll, no music. That is what "real" looks like: like one person filming themselves.
- **Props = visual proof:** mannequins, the drink being made, loose trousers, the bottle "in your face". Every abstract claim has an object in his hands.
- **Camera:** selfie at arm's length / phone on a stand, daylight from the window, a slightly "cheap" picture (480p).
- **Speech:** colloquial ("gonna", "you didn't do none of that"), addresses "you", confident "I tell all my clients".
- **Captions:** word-by-word karaoke in a serif font, white with an outline, in the centre of the frame.
- **Verdict from the analysis:** filmed live (hand physics, liquid, fabric).

## 3. What we take, and what we don't
**We take:** pain hook + "nobody tells you" → myth-busting → **demo with props** → mechanism (our holograms instead of words) → what changes → safety → **comment keyword**. Plus the pace with no dead air, long takes, selfie / phone on a shelf, daylight, word-by-word captions, no music.

**We don't take (this is a must):**
- Pseudo-science and promises ("flushes out the buildup", "going down for good"). We keep the mechanism honest: immature gut, air, the sphincter, and so on.
- Fake credentials and "my clients / patients". Our presenter is a **mom-educator who explains the science**, not a doctor or nurse. She does not say "I prescribe" or "my patients".
- Fake scarcity ("consider yourself lucky").
- **AI label:** a realistic AI presenter must be marked as AI-generated (the TikTok "AI-generated content" toggle, the Meta "AI info" label). Otherwise there is a risk of the video being removed and of losing parents' trust. The ideal is a real person (you or a hired mom-creator) reading our script; AI is for tests and scaling.

## 4. Our template (45–60 s)
1. **Hook 0–5 s:** "If your baby [specific pain]… nobody's gonna explain this part." A prop in hand.
2. **Myth 5–12 s:** "It's not [common belief]. It's [real cause]."
3. **Mechanism 12–22 s:** the presenter shows a prop (plush model / doll), then a 3–4 s **cut-in of our hologram** with captions.
4. **Demo 22–38 s:** she shows it on a doll, step by step, with numbers ("hold for three seconds").
5. **Safety 38–44 s:** when to call the pediatrician.
6. **CTA 44–52 s:** "Comment GAS and I'll send you our 0–6 month guide (follow so I can message you)."

Technique: presenter = a fixed character (one reference image), Seedance 2.5 with native speech (omni_reference + start_image, a 25–30 s monologue in one clip), 2 takes per video (selfie + phone on a shelf), cut-ins of our holograms, word-by-word captions, no music.

## 5. Test #1: gas/colic (`ugc-gas-test.mp4`, 55.7 s)
- **Presenter:** `p1.png` (selfie with the plush gut model) and `p2.png` (phone on a shelf, demo on the doll). Higgsfield jobs 9f0cd25d-b0f2-4d5f-89eb-2bc2b34c1d05 / 99a17851-9059-449d-a16a-9690506af9f4.
- **Speech:** Seedance 2.5, omni_reference + start_image, 720p, 27 s + 29 s (jobs ecfd6e5a-d155-4f15-8622-4557762a8218 / 9f53411d-2e11-4c56-aa9c-f227a231e480), about 400 credits. She said the text almost word for word. Higgsfield rated the lip-sync 3.5/5 (take A) and 4/5 (take B).
- **Edit:** `python3 tools/combo/ugc_build.py spec-gas-test.json`. 3.4 s hologram cut-in over the line "soft and slow" while her voice keeps running, word-by-word serif captions (timings from the transcript), CTA pill at the end, an "AI-generated" label.
- **Known issues:** slight warping of the fingers against the prop (A 14–22 s, B 8–11 s). At the end of B there may be a stumble on "Comment G… GAS" (that's how the transcript reads it): check by ear.

## 6. Cost A/B: talking presenter, same script as take A (2026-12-08)
Same start image (p1, job 9f0cd25d…), same prompt and the same 9 lines. Ratings come from a Higgsfield glance analysis (lip-sync / voice / hands / overall UGC, out of 5).

| Model | Settings | Credits / ~28 s | Lips | Voice | Hands | Overall | Notes | Job |
|---|---|---|---|---|---|---|---|---|
| Seedance 2.5 (test #1) | 720p, omni_reference | ~200 | 3.5–4 | 3.5–4 | ~3 | — | baseline | ecfd6e5a… |
| **MAGI-2** | 1080p, native audio | **70** | 3.6 | 3.7 | 3.0 | 3.4 | follows the prop actions precisely; passed the listening check | e0239597-c9c8-4eb7-bc33-f6795c26f4e8 |
| **Wan 3.0 Prime** | 720p, native audio | 77 | 3 | **4** | 3 | **4** | most natural voice and best overall rating | 856ce21b-0450-4fd3-8714-2d49243e37e3 |
| Wan 2.7 + TTS | 720p, 2×12 s, audio_references (seed_audio "Chloe") | ~47 | 3.4 | 3.6 | 2.8 | 3.5 | we control the text and voice; visible jump at the join (cover it with a cut-in) | 8ab863bc… / f5f5eefe… |
| Kling 4.0 | 720p, image-to-video | 70 | 3 | 3 | 3 | 3 | **repeated a line** ("It's not bad parenting" twice) | 299566b8-36d4-4901-8fc8-0428b58e2d2d |
| Wan 3.0 | 720p, native audio | 42 | 3 | 3 | 3 | 3 | cheapest; sync drifts at the end | b3ccbc65-f5dc-4ef0-85ad-9a168bd28b05 |

**Takeaways**
- MAGI-2 and Wan 3.0 Prime match or beat Seedance at about a third of the cost. Use them as the default for talking takes.
- When the script has to be word-perfect, use Wan 2.7 + TTS (the cheapest route with a controlled voice) and hide the join behind a hologram cut-in.
- Every model still warps the hands while they touch the prop. Keep prop handling short and cover it with a cut-in.

**Realism round** (first 4 lines only, ~12 s):

| Model | Settings | Credits | Lips | Voice | Hands | Overall | Notes | Job |
|---|---|---|---|---|---|---|---|---|
| Cinema Studio 3.0 | 720p, 15 s, native audio | 75 | 3 | **2** | 3 | 3 | **garbled speech** at 5–8 s; looks great, the audio fails | ab046f8a-ea9a-4e63-b17b-a01e0742a1e4 |
| FLUX 3 Video | 720p, 15 s, native audio | 90 | 3.4 | 3.6 | 2.8 | 3.3 | voice goes hushed and synthetic mid-take | ffad655f-1f49-487d-8622-ebfc511d3334 |
| MiniMax H3 + TTS | 2K, 12 s, image_references + audio_references | ~30 | 3.4 | 3.6 | 2.8 | 3.2 | sharpest picture (1440×2560); mouth keeps moving after the audio ends | 69750a43-807d-466b-8ed7-3edb0c9bab45 |

None of the "premium" models beat Wan 3.0 Prime (overall 4/5) or MAGI-2. **Decision: use Wan 3.0 Prime / MAGI-2 for talking takes.** MiniMax H3 is worth keeping for short 2K close-ups with our own voice.
Not tested: Marketing Studio UGC (it only runs through its own avatar/product widget) and Sync Lipsync 3 on a silent take.

## 7. Hiccups video: Seedream 5 Pro frames + MAGI-2 (2026-12-08)
- Start frames generated from a text prompt with `seedream_v5_pro` (35mm f/1.4, real skin, film grain): jobs `fc804f50…` (selfie, felt lungs, baby on back) and `c35742d4…` (baby held upright). Much less plastic than GPT/Soul frames. Keep both frames from the same model: 5.5 and Pro give different faces. Reject frames with a baby sleeping prone (safe-sleep).
- Talking takes on MAGI-2 1080p, 28 s each (~140 cr total): A `28579c89-4e62-45f2-935d-fcadae25170d`, B `3e580f50-26af-46b0-80fa-fbdaf7722401`. Glance ratings 3/3–4/3/3. A was clean; B repeated "arching", removed by a 0.9 s jump cut.
- Final: `ugc-hiccups.mp4` (55 s) from `spec-hiccups.json`, diaphragm hologram cut-in at A 11.4 s.

## 8. Grunting video: one 42 s take on Happy Wan (2026-12-08)
- Start frame: Seedream 5 Pro with the hiccups frames as identity references (`457a9626-99aa-4085-b03d-f09011aeef61`); the phone she held was cropped out (prompting "front-camera selfie" draws the phone into the shot, so ask for "POV from the phone" or crop).
- Talking take: `happy_wan` 720p, 42 s, one take (`4b8b7e15-ca35-4c79-857b-8d8a0adf6e13`, ~115 cr). Glance: lips 4, voice 4, hands 3, baby 3, overall 3; no repeated or missing words. It sat in the queue ~50 min (MAGI-2 ~10 min).
- Final `ugc-grunting.mp4` (42 s) from `spec-grunting.json`, nasal-passage hologram cut-in at 9.8 s. Total ≈ 120 cr, versus ≈ 145 for the two-take MAGI-2 build.
