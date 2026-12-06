# Baby push-up, inside (anatomy skill test, EN)

A 30 s film for parents: what the triceps and elbow do when a 3–6 month baby pushes up on straight arms in tummy time.
It was made with the `anatomy` skill (Nyxera0x/anatomy) and the MAGI-2 model in Higgsfield.

- `baby-push-up.mp4`: the finished film, 1080×1350, 30 s, with sound
- `frames/`: stills
- `model/`: the skill model (copy it into `~/.claude/skills/anatomy/models/baby-push-up` and run
  `ANATOMY_OUT=<abs path> python3 kit/make.py baby-push-up`)
- `prompts.md`: every image and video prompt

## Pipeline
1. **Image 1** (gpt_image_2_6, 2k, 3:4): a translucent X-ray-hologram baby arm, elbow at 90°, hand on a play mat.
   We do not use the skill's wet dissection on a baby: it was flagged, and it would not suit parents anyway.
2. **Image 2**: an edit of image 1 with the arm straight.
3. **Video**: MAGI-2 with `start_image` = pose 1 and `end_image` = pose 2, 5 s, 1080p (12.5 credits).
   It was cut with ffmpeg into a 10 s loop (bent → straight → bent) on the skill's push-up timing.
4. **Tracking** (`track.py`, OpenCV LK):
   - forearm and upper arm as rigid bodies; scale ulna ≈ 70 mm.
   - Measured: elbow **90° → 175°**, triceps shortens **14 mm**, tendon lever **0.8–1.0 cm**,
     the triceps pulls **6.5–8.8×** the force on the hand.
5. **Film**: `kit/make.py`, 7 chapters in English; the last one is "HOW TO HELP: Tummy time, every day".

## Cost
About 35 credits: 3 image pairs plus 1 MAGI clip.

## Known issues
- On the tissue map a bokeh light spot is painted as muscle. The fix is to mask out the background in `prep.py lit()`.
- The numbers are a picture of the model, not baby biomechanics. In the guide's text, present them as an illustration.
