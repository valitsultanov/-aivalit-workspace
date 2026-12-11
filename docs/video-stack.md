# Нейро-видео стек: 7 инструментов

Контент-конвейер: **референсы → разбор → сценарий → нарезка/сборка → озвучка → публикация**.

## Статус

| Инструмент | Статус в репо | Скилл / где | Что нужно от тебя |
|---|---|---|---|
| **Remotion** (видео кодом) | ✅ установлен | `.claude/skills/remotion-*` (14 скиллов, вход — `remotion-best-practices`) | Node.js; проект Remotion создаёт скилл `remotion-create` |
| **Resemble + Remotion** (AI-озвучка, word-by-word субтитры) | ✅ установлен | `.claude/skills/remotion-resemble-ai` | API-ключ Resemble.ai (платный сервис) |
| **Claude Shorts** (длинное → шортсы) | ✅ установлен | `.claude/skills/shorts` | `bash .claude/skills/shorts/setup.sh` — ставит ffmpeg, faster-whisper, mediapipe, opencv, Remotion. Лучше с GPU |
| **Video Use** (монтаж через агента) | ✅ установлен | `.claude/skills/video-use` | ffmpeg; `pip install requests librosa matplotlib pillow numpy`; ключ ElevenLabs в `.claude/skills/video-use/.env` (`ELEVENLABS_API_KEY=...`, файл в .gitignore) |
| **Blotato** (публикация во все соцсети) | ⏳ нужно подключить | MCP-сервер | Аккаунт + API-ключ Blotato; шаги: help.blotato.com/api/claude-code |
| **Browser Use** (облачный браузер для агента) | ⏳ нужно подключить | MCP-сервер | Аккаунт + API-ключ Browser Use; шаги: docs.browser-use.com → Integrations → Claude Code |
| **Sandcastles** (поиск залетевших роликов) | 🌐 веб-сервис | — | Работа в браузере: находишь 5–10 референсов, ссылки/скрины отдаёшь Claude на разбор |

Версии скиллов Remotion и Resemble зафиксированы в `skills-lock.json`;
обновить: `npx skills update -p`. Shorts и Video Use скопированы из
github.com/AgriciDaniel/claude-shorts и github.com/browser-use/video-use (MIT).

> Ключи API не храним в git и не вставляем в чат. Для Blotato/Browser Use —
> через `claude mcp add ... --header` у себя локально или через секреты окружения.

## Как использовать (пайплайн)

1. **Sandcastles** → 5–10 сильных референсов в нише.
2. **Разбор** → «Разбери эти ролики: хук, конфликт, структура, визуальный приём, CTA»
   (скилл `viral-loop-scripts`, режим аудита — по 4 шагам петли).
3. **Сценарий** → `viral-loop-scripts`, режим «с нуля», 2–3 варианта подачи.
4. **Исходник есть** → `shorts` (нарезать длинное видео) или `video-use` (смонтировать футаж).
5. **Собрать видео из кода** → `remotion-create` / `remotion-best-practices`.
6. **Озвучка + субтитры по словам** → `remotion-resemble-ai`.
7. **Публикация и адаптация под платформы** → Blotato.

## Проверка перед публикацией
- [ ] хук не повторяет описание слово в слово;
- [ ] ролик не выглядит как пересказ референса;
- [ ] CTA понятный;
- [ ] кодовое слово написано как Claude;
- [ ] все ссылки открываются;
- [ ] перед публикацией человек руками проверяет текст, визуал и смысл.

## Sound: earshot + real-sound + foley (installed 2026-12-11)
- `.claude/skills/earshot` — earshot's own skill: make 922 sounds from words (no network), measure, listen (listen extra).
- `.claude/skills/real-sound` — "Real SFX": real licensed recordings for code-made films, cue list → mix → QA → credits.
- `.claude/skills/foley` (ekcheungAI/foley-skill) — CC0 sounds from Openverse, placed on the frame, checked with earshot.
- earshot is installed in a venv: `~/.venvs/earshot/bin/earshot` (`pip install -e "<clone>[measure,images,mcp]"` from github.com/Leonxlnx/earshot).
  The listening commands (timeline, sheet, critique, rank) need the `listen` extra: torch + models from huggingface.co (host not allowed in this environment yet).
- Network hosts added for this: `api.openverse.org`, `cdn.freesound.org` (Openverse anonymous limit ≈ 20 req/min).
- THE GAME X kit: `content/the-game-x/animation/tools/sound_kit.py` builds `public/sfx/*.wav` from `audio_src/earshot/*.wav`.
