# The First 180 Days: rules for the video agent

Channel: The First 180 Days (Instagram / TikTok, @first180days). Audience: English-speaking parents of babies 0–6 months.
Site: https://first180days.higgsfield.app

**Main goal of every video:** not only views. The video must bring people to the site through a **code word** in the comments. The viewer comments the word, we DM them the link to the free guide, they leave an email. The bio link brings few clicks; the main flow is the code word.

## Rule 1. One video = one topic = one code word = one tag
| Topic | Word | Link tag |
|---|---|---|
| Sleep, settling, nights | SLEEP | `?src=ig_sleep` |
| Colic, crying, gas | COLIC | `?src=ig_colic` |
| Feeding, spit-up | FEED | `?src=ig_feed` |
| Tummy time | TUMMY | `?src=ig_tummy` |
| Crying, how to calm | CALM | `?src=ig_calm` |
| Development by month | MONTHS | `?src=ig_months` |
| When to call the doctor | DOCTOR | `?src=ig_doctor` |
| **New:** newborn safety, dangerous mistakes | SAFE | `?src=ig_safe` |

TikTok tags start with `tt_` instead of `ig_` (e.g. `?src=tt_sleep`). New topic: invent a new short word + tag in the same pattern and report them.

### Words already in published videos (voice says these, so the DM bot must accept them)
| Video | Spoken word | Maps to | Status |
|---|---|---|---|
| sci-hungry | HUNGRY | FEED → `ig_feed` / `tt_feed` | alias |
| sci-spit | SPIT | FEED → `ig_feed` / `tt_feed` | alias |
| sci-nap | NAP | SLEEP → `ig_sleep` / `tt_sleep` | alias |
| dad-scream, dad-scared | DAD | new topic "dads / partner" → `ig_dad` / `tt_dad` | new word |
| dad-hold | HOLD | new topic "holding a newborn" → `ig_hold` / `tt_hold` | new word |
| pain-cry | CRY | CALM → `ig_calm` | alias |
| pain-sleep | SLEEP | SLEEP → `ig_sleep` | table word |
| pain-milk | MILK | FEED → `ig_feed` | alias |
| ugc-hiccups | HICCUP | FEED → `ig_feed` | alias |
| ugc-grunting | GRUNT | COLIC → `ig_colic` | alias |

From now on new videos use only the table words (or a reported new word).

## Rule 2. The code-word call appears in four places
1. Voice or text in the last 2–3 s: "Comment SLEEP and I'll send you the free guide".
2. Big on-screen text at the end, held ≥ 2 s (`tools/combo/end_card.py in.mp4 out.mp4 WORD`, 3.5 s).
3. First line of the caption: "💬 Comment SLEEP and I'll DM you our free 0–6 month sleep guide".
4. Pinned comment from our account: "Comment SLEEP 👇 and I'll send the free guide to your DMs 💛".
No voice → on-screen text + caption.

## Rule 3. Caption template
```
💬 Comment [WORD] and I'll DM you our free 0–6 month guide
[1–2 lines of value: the main idea of the video]
Based on AAP / CDC / WHO / NHS guidance. Not medical advice: always check with your pediatrician.
[5–8 hashtags: 2–3 broad + 3–5 niche]
```

## Rule 4. Safety and trust
_The instruction was cut off here; waiting for the rest._
