# THE GAME X explainers — sound credits

Sound kit v3 (from Dec 11, 2026): real, professionally recorded sound effects and one licensed music track.
Built by `tools/sound_kit_real.py`, which downloads the originals into `audio/assets/` and writes `public/sfx/`.
**Neither folder is committed:** the licences allow use inside videos but not redistributing the raw files.

| slot | recording | source | licence | earshot realness (p_real) |
|---|---|---|---|---|
| music bed | "Digital Clouds" (Mixkit #175) | https://mixkit.co/free-stock-music/tag/electronic/ | Mixkit Stock Music Free License | n/a (produced music) |
| whoosh | Arrow whoosh (#1491) | https://mixkit.co/free-sound-effects/whoosh/ | Mixkit Sound Effects Free License | 0.93 real |
| whoosh2 | Fast transitions swoosh (#3115) | https://mixkit.co/free-sound-effects/transition/ | Mixkit SFX Free License | 0.99 real |
| whoosh3 | Cinematic whoosh fast transition (#1492) | https://mixkit.co/free-sound-effects/whoosh/ | Mixkit SFX Free License | 0.96 real |
| riser | Cinematic trailer riser (#790) | https://mixkit.co/free-sound-effects/cinematic/ | Mixkit SFX Free License | 0.92 real |
| impact (hook) | Cool impact movie trailer (#2909) | https://mixkit.co/free-sound-effects/transition/ | Mixkit SFX Free License | 0.95 real |
| hit_end | Drum deep impact (#563) | https://mixkit.co/free-sound-effects/cinematic/ | Mixkit SFX Free License | 0.83 real |
| stamp | Wood hard hit (#2182) | https://mixkit.co/free-sound-effects/impact/ | Mixkit SFX Free License | 0.98 real |
| pop | Dry pop up notification alert (#2356) | https://mixkit.co/free-sound-effects/pop/ | Mixkit SFX Free License | 0.94 real |
| ding | Cooking bell ding (#1791) | https://mixkit.co/free-sound-effects/bell/ | Mixkit SFX Free License | 0.71 uncertain, leaning real (CLAP +0.9; a struck metal bell) |
| tick | Gear fast lock tap (#2857) | https://mixkit.co/free-sound-effects/click/ | Mixkit SFX Free License | 0.85 real (crest 29 dB) |
| logo | Completion of a level (#2063) | https://mixkit.co/free-sound-effects/game/ | Mixkit SFX Free License | 0.94 real |

Mixkit licences (https://mixkit.co/license/): free for commercial and personal projects, videos for social media
included, no attribution required. Attribution in a video description is optional: "Music and sound effects: Mixkit".

Picked with `earshot rank` per slot, gated with `earshot realness`. Synced to measured transients (see `src/sfx-sync.json`).
Test mix (TGX-001) `earshot critique`: launch-grade, 23 of 23 scored metrics in range, -15.1 LUFS, -1.1 dBTP.

Older kits: v1 (code-synthesized) in `public/sfx_v1/`, v2 (earshot-made) in `audio_src/earshot/`.
