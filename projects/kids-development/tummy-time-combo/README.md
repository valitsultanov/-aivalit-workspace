# Tummy time: combined film (MAGI-2 story + anatomy skill), EN

`tummy-time-combo.mp4`: 33 s, 1080×1920 (Reels/TikTok/Shorts), English captions, music, CTA for the guide
"Tummy Time Without Tears".

## Structure
| Time | Scene | Source |
|---|---|---|
| 0–4.5 | Crying baby on the mat: "Your baby HATES tummy time?" | MAGI-2 9:16, start frame s1 |
| 4.5–8 | Worried mum: "It's not stubbornness. It's physics." | MAGI-2 9:16, s2 |
| 8–12.5 | A scan beam turns the real arm into anatomy | MAGI-2 3:4, start = real arm, end = anatomy pose 1 |
| 12.5–19.5 | Triceps, elbow 90° → 175°, −14 mm | anatomy-skill film (`../baby-push-up-anatomy`), 1.5–8.5 s |
| 19.5–23.5 | Lever: "It pulls 7× the push" | anatomy-skill film, 17.5–21.5 s |
| 23.5–29 | Towel under the chest + toy → baby pushes up | MAGI-2 9:16, s5 |
| 29–33 | Happy baby + CTA "link in bio" + safety note | MAGI-2 16:9, shown as a square card |

## Higgsfield jobs
- Images (gpt_image_2_6, high, 2k):
  - s1 `851826ce-e53d-4edd-a5c7-f9be6eb484e3`
  - s2 `81f6eaa3-5338-4894-bd57-b14e072d3440`
  - s5 `8bb90838-0a09-495e-9e7b-5c8e7990681f`
  - s6 `dee21af1-f17e-467b-be71-3041ebab9591`
  - real arm `6f8085ff-19bc-4228-a4d4-83da6245a60b`. It is an edit of anatomy pose 1, so the framing matches.
  - s2, s5 and s6 were made with s1 as a reference: same baby, same room.
- MAGI-2 videos:
  - v1 `7b3f7c7e-f59e-462c-80ad-bd969faa53f1`
  - v2 `d65377f7-a2f8-4a1a-9627-bc88caf1610c`
  - v3 `059d0ce7-299b-41d7-b08d-3d13c292d7d5`
  - v5 `072313f6-3544-4103-b07c-82c845f48050`
  - v6h `ef467185-3f72-48b7-a658-1c8345440ec9`
- Music: elevenlabs_music_v2_5, `740e0a0e-f2e3-41ac-a95c-9c7911fa914d`

## Lessons
- MAGI-2 does **not** take the aspect ratio from the start frame: without `aspect_ratio` it outputs 16:9 and zooms in.
  Always pass `aspect_ratio` ("9:16" for the story, "3:4" to match the anatomy film).
- MAGI-2 accepts a start plus end frame. That makes the "real → anatomy" transition: end frame = the skill's pose 1.
- The safety filter is erratic on babies: the same frame passed in 16:9 and was flagged twice in 9:16. Keep a fallback (a square card).
- Cost: about 150 credits, including the 16:9 re-runs and the flagged attempts. A clean run would be about 80.

Rebuild: `bash build.sh <dir with v1 v2 v3 v5 v6h .mp4, film.mp4, music.mp3>`
