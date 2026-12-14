# SAFE series: newborn safety near-miss reels (code word SAFE, `?src=ig_safe` / `tt_safe`)

Rule: never depict harm to the baby (no falls, drops, hits, shaking). Show motion up to the brink, freeze, then
the fix. Anatomy holograms explain the mechanism on a schematic body, not on a hurt child.

| File | Topic | Length |
|---|---|---|
| safe-5mistakes.mp4 | 5 mistakes (bed edge, sofa dozing, head support, puffy jacket, bath) — stills | 42.7 s |
| safe-5mistakes-dyn.mp4 | same, image-to-video clips, montage hook, freeze+flash | 42.7 s |
| safe-3hurt.mp4 | 3 ways to hurt a newborn without knowing: swaddle/hips, slumped car seat/airway, shaking/brain | 49.2 s |

## safe-3hurt: claims and sources
- Tight swaddle with legs straight raises the risk of hip dysplasia; hips should bend and open ("frog legs").
  International Hip Dysplasia Institute, hip-healthy swaddling; AAP / Pediatrics policy on swaddling.
- Sitting devices (car seats, bouncers, swings) are not for routine sleep; chin-to-chest positioning can obstruct a
  newborn's airway. AAP Safe Sleep policy 2022; CPSC infant sleep product guidance.
- Shaking: the brain moves inside the skull, can bruise, swell and bleed. If crying is too much, put the baby
  safely in the crib, step away, call someone. CDC, Abusive Head Trauma / Preventing shaken baby syndrome.

Build: `python3 tools/combo/danger_build.py spec-safe-3hurt.json` (seq segments = scene clip -> anatomy clip).
Clips: grok_video_v15_lite 5 s, frames seedream_v5_pro; voice seed_audio Faye, rate 35, atempo 1.12.
