# Dolls Gym — 5 рилсов на неделю (формула «узнай себя»)

Формат: 9:16, 25 секунд, кукольная 3D-эстетика (внимание в ленте), закадровый голос на английском.
Формула: **Дай угадаю → Ты уже пробовала → Не получилось (не потому что ленивая) → Вот почему → Значит, ты ищешь → Ответ найден → Вот здесь.**

## Модель: MAGI-2 (выгоднее)

Цены Higgsfield за один ролик 25 с, 9:16, со звуком:

| Модель | Качество | Кредиты |
|---|---|---|
| **MAGI-2** | **1080p** | **62,5** |
| Seedance 2.5 — черновик | 480p (потом доплата за финал) | 75 |
| Seedance 2.5 Flash | 720p | 125 |
| Seedance 2.5 | 720p | 175 |
| Seedance 2.5 | 1080p | 400 |

**Вывод:** MAGI-2 дешевле в 2,8 раза, чем Seedance 2.5 в 720p, и в 6,4 раза, чем в 1080p, при этом сразу даёт 1080p и родной звук. 5 рилсов = **~313 кредитов** (против 875–2000 у Seedance).
Seedance оставляем на случай, если какой-то ролик у MAGI-2 выйдет с кривой анатомией упражнения: переделать только его.

**Как запускать:**
- В `image_references` кладём 2–3 наших кукольных кадра (блондинка с хвостом, девушка с афро, брюнетка с пучком), чтобы героини совпадали с аккаунтом. Стартовый кадр с референсами в MAGI-2 не сочетается: выбираем что-то одно.
- `enhance_prompt: false`, фиксируем `seed`, если серия должна выглядеть одинаково.
- **Текст на экране добавляем в CapCut/Edits**, а не генерируем: видеомодели портят надписи. Тексты ниже даны готовыми.
- Последние 3–4 секунды каждого ролика — плашка CTA: «Comment HOME → free 3-day plan».

---

## Рилс 1 — «К 9 вечера ты всё»

**Ситуация:** хочет тренироваться, но к вечеру сил ноль.

| Время | Кадр | Текст на экране | Голос |
|---|---|---|---|
| 0–3 | Блондинка падает лицом в диван, сумка с плеча | Let me guess… | Let me guess. You want to train, but by 9 pm you're done. |
| 3–8 | Листает фитнес-приложение, 60-минутные тренировки, зевает | You tried: 1-hour workouts | You tried the one-hour programs. |
| 8–12 | Ставит будильник на 6 утра, утром выключает | It didn't stick. You're not lazy. | It didn't stick. Not because you're lazy. |
| 12–16 | Таймер «60 min» лопается как пузырь | The plan was too long for your real life | The plan was built for someone with no job and no evenings. |
| 16–21 | Та же спальня, ставит таймер 20 минут, ягодичный мост у стены | 20 min. Your wall. No jumping. | You need 20 minutes, your bedroom wall, and nothing else. |
| 21–25 | Улыбается в камеру, показывает на экран | Comment HOME → free 3 days | Comment HOME and I'll send you the first 3 days free. |

**Prompt (MAGI-2):**
```
Vertical 9:16, 25 seconds, glossy 3D fashion-doll animation style, soft pastel pink and aqua palette, smooth plastic skin, big expressive eyes, cozy modern apartment, warm evening lamp light, gentle handheld camera. Main character: young blonde doll woman with a high ponytail, pink hoodie and leggings.
0-3s: she walks into the living room at night and drops face-first onto a pink sofa, her bag sliding off her shoulder, comedic sigh.
3-8s: close-up, she lies on the sofa scrolling a phone showing long workout videos, yawns widely.
8-12s: quick cut, bedroom at dawn, alarm clock rings, she slaps it off and pulls the blanket over her head.
12-16s: a floating bubble with a big clock pops in the air with a soft cartoon pop, she looks relieved.
16-21s: same bedroom, evening, she sets a phone timer, lies on a yoga mat with her feet on the wall and does slow controlled glute bridges, hips lifting and lowering, correct form.
21-25s: she sits up, smiles confidently at the camera and points down toward the bottom of the frame.
Audio: warm, friendly female voiceover in American English, conversational and playful: "Let me guess. You want to train, but by 9 pm you're done. You tried the one-hour programs. It didn't stick. Not because you're lazy. The plan was built for someone with no job and no evenings. You need twenty minutes, your bedroom wall, and nothing else. Comment HOME and I'll send you the first three days free." Soft lo-fi beat, sofa thud, alarm ring, bubble pop.
No text, no subtitles, no logos.
```

---

## Рилс 2 — «Потерялась в зале» (продолжение вирусного)

**Ситуация:** купила абонемент, но в зале непонятно, что делать.

| Время | Кадр | Текст на экране | Голос |
|---|---|---|---|
| 0–3 | Девушка с афро стоит перед огромным тренажёром, крутит головой | Let me guess… | Let me guess. You bought a gym membership… |
| 3–8 | Садится на тренажёр задом наперёд, качки смотрят | You tried the gym | …and spent 20 minutes pretending to know this machine. |
| 8–12 | Уходит на беговую дорожку, просто идёт, в телефоне | It didn't stick. You're not lazy. | You stopped going. Not because you're lazy. |
| 12–16 | Крупно: озадаченное лицо, вопросительные знаки над головой | Nobody showed you what to do | Nobody gave you a plan you actually understand. |
| 16–21 | Дома у стены: приседание у стены, отжимание от стены | 6 moves. Your wall. 20 min. | Six simple moves at your wall. You always know the next step. |
| 21–25 | Подмигивает в камеру | Comment HOME → free 3 days | Comment HOME, the first 3 days are free. |

**Prompt (MAGI-2):**
```
Vertical 9:16, 25 seconds, glossy 3D fashion-doll animation style, pastel pink and aqua palette, smooth plastic skin, big expressive eyes, playful comedic timing. Main character: young doll woman with deep brown skin and a voluminous afro, aqua sports bra and pink leggings.
0-3s: bright gym, she stands in front of a huge complicated chrome exercise machine, tilting her head left and right, confused.
3-8s: she sits on the machine facing the wrong way and pulls a handle awkwardly; in the background muscular doll guys glance over; she freezes and smiles nervously.
8-12s: she gives up and walks slowly on a treadmill while scrolling her phone, bored.
12-16s: close-up of her puzzled face, cartoon question marks float around her head and fade away.
16-21s: cozy pastel bedroom, she stands with her back against the wall and slides down into a wall sit, then turns and does slow wall push-ups, correct form, calm and confident.
21-25s: she steps toward the camera, winks and points down toward the bottom of the frame.
Audio: playful female voiceover in American English, light humor: "Let me guess. You bought a gym membership and spent twenty minutes pretending to know this machine. You stopped going. Not because you're lazy. Nobody gave you a plan you actually understand. Six simple moves at your wall. You always know the next step. Comment HOME, the first three days are free." Upbeat pop beat, gym clanks, cartoon question-mark pings.
No text, no subtitles, no logos.
```

---

## Рилс 3 — «400 сохранённых тренировок»

**Ситуация:** сохраняет рилсы с тренировками и ни одну не делает.

| Время | Кадр | Текст на экране | Голос |
|---|---|---|---|
| 0–3 | Брюнетка с пучком на кровати быстро жмёт «сохранить» | Let me guess… | Let me guess. You have 400 saved workouts. |
| 3–8 | Папка «Saved» растёт, иконки сыпятся из телефона | You tried saving them all | You saved every reel that said "best glute workout". |
| 8–12 | Гора иконок погребает её, торчит только пучок | You did zero. You're not lazy. | And did none of them. Not because you're lazy. |
| 12–16 | Выбирается, держит две карточки, мечется | Too many choices = no start | 400 options means you never know where to start. |
| 16–21 | Одна аккуратная карточка «Day 1», делает выпад назад и планку | One plan. Day 1 → Day 21 | One plan. Day 1 to day 21. Just open and press play. |
| 21–25 | Удаляет папку свайпом, смеётся в камеру | Comment HOME → free 3 days | Comment HOME, I'll send you day 1 to 3 free. |

**Prompt (MAGI-2):**
```
Vertical 9:16, 25 seconds, glossy 3D fashion-doll animation style, pastel pink and aqua palette, smooth plastic skin, big expressive eyes, whimsical surreal touches. Main character: young brunette doll woman with a messy high bun, oversized pink t-shirt and aqua leggings.
0-3s: she sits cross-legged on a pink bed, rapidly tapping her phone screen with a focused face.
3-8s: dozens of small glowing pastel square tiles fly out of her phone and pile up around her like confetti.
8-12s: the pile grows into a huge mountain of tiles that buries her, only her bun sticks out on top, comedic beat.
12-16s: she climbs out, holding two tiles, looking back and forth between them, overwhelmed.
16-21s: the tiles vanish, a single neat pastel card floats in front of her; she puts down a yoga mat and does slow reverse lunges, then holds a forearm plank with a straight body line, correct form.
21-25s: she swipes the air with one hand as if deleting something, laughs and points down toward the bottom of the frame.
Audio: friendly teasing female voiceover in American English: "Let me guess. You have four hundred saved workouts. You saved every reel that said best glute workout, and did none of them. Not because you're lazy. Four hundred options means you never know where to start. One plan. Day one to day twenty-one. Just open and press play. Comment HOME, I'll send you days one to three free." Light bubbly beat, tap sounds, soft whoosh, tiles tumbling.
No text, no subtitles, no logos.
```

---

## Рилс 4 — «С понедельника»

**Ситуация:** каждый понедельник начинает заново и к среде бросает.

| Время | Кадр | Текст на экране | Голос |
|---|---|---|---|
| 0–3 | Блондинка обводит понедельник в календаре сердечком | Let me guess… | Let me guess. You start again every Monday. |
| 3–8 | Понедельник: бегает, прыгает, полная энергия | You tried going all in | You go all in: jumping, sweating, 7 days a week. |
| 8–12 | Среда: колени ноют, падает на кровать; лист календаря улетает | By Wednesday it's over. You're not lazy. | By Wednesday it's over. Not because you're lazy. |
| 12–16 | Календарь листается назад к понедельнику, она закатывает глаза | Too hard, too fast | You started too hard, too fast. |
| 16–21 | Спокойно: боковые подъёмы ноги у стены, отметка в календаре, потом ещё одна | Gentle. 21 days. No jumping. | Gentle 20-minute days, no jumping, 21 days in a row. |
| 21–25 | Календарь с рядом отметок, она гордо показывает | Comment HOME → free 3 days | Comment HOME, start with 3 free days. |

**Prompt (MAGI-2):**
```
Vertical 9:16, 25 seconds, glossy 3D fashion-doll animation style, pastel pink and aqua palette, smooth plastic skin, big expressive eyes, bright cheerful lighting. Main character: young blonde doll woman with a high ponytail, aqua crop top and pink leggings.
0-3s: close-up, she draws a big pink heart around Monday on a wall calendar with a marker, determined face.
3-8s: she does energetic jumping jacks and high knees in her living room, sweating, very intense and over-enthusiastic.
8-12s: she limps to the bed holding her knee and collapses dramatically; a calendar page tears off and flutters away.
12-16s: the calendar pages flip backwards on their own back to Monday; she rolls her eyes at the camera.
16-21s: calm evening light, she stands sideways next to the wall with one hand on it and slowly lifts her outer leg to the side, controlled standing side leg lifts, correct form; a small aqua check mark appears on the calendar, then another.
21-25s: she stands proudly next to the calendar covered in check marks and points down toward the bottom of the frame.
Audio: upbeat, knowing female voiceover in American English: "Let me guess. You start again every Monday. You go all in: jumping, sweating, seven days a week. By Wednesday it's over. Not because you're lazy. You started too hard, too fast. Gentle twenty-minute days, no jumping, twenty-one days in a row. Comment HOME, start with three free days." Energetic beat that slows down into a calm groove, marker squeak, paper flutter, soft chime for each check mark.
No text, no subtitles, no logos.
```

---

## Рилс 5 — «Прыжки, колени и соседи снизу»

**Ситуация:** домашние HIIT-тренировки с прыжками: больно коленям, стучат соседи.

| Время | Кадр | Текст на экране | Голос |
|---|---|---|---|
| 0–3 | Девушка с афро прыгает берпи, люстра внизу трясётся | Let me guess… | Let me guess. You tried home workouts… |
| 3–8 | Сосед снизу стучит шваброй в потолок; она замирает в прыжке | You tried HIIT at home | …full of jumping. Your knees hated it. Your neighbors too. |
| 8–12 | Садится на пол, держится за колено, вздыхает | You quit. You're not lazy. | So you quit. Not because you're lazy. |
| 12–16 | Крупно: пол с волнами вибрации, иконка «колено» мигает | Jumping isn't the only way | Nobody told you that you can train without a single jump. |
| 16–21 | Тихо: ролл-даун у стены, «ангел» у стены, сосед внизу спокойно пьёт чай | Silent. Knee-friendly. Your wall. | Quiet, knee-friendly moves at your wall. 20 minutes. |
| 21–25 | Подносит палец к губам «тсс», потом показывает вниз | Comment HOME → free 3 days | Comment HOME, the first 3 days are free. |

**Prompt (MAGI-2):**
```
Vertical 9:16, 25 seconds, glossy 3D fashion-doll animation style, pastel pink and aqua palette, smooth plastic skin, big expressive eyes, comedic split-level framing. Main character: young doll woman with deep brown skin and a voluminous afro, pink sports set.
0-3s: cutaway view of two apartments stacked vertically; upstairs she does fast burpees and jump squats; downstairs the ceiling lamp shakes.
3-8s: downstairs a grumpy older doll neighbor knocks on the ceiling with a broom handle; upstairs she freezes mid-jump with wide eyes.
8-12s: she sits down on the floor holding her knee, sighs and drops her head.
12-16s: close-up of the wooden floor with visible cartoon vibration waves that slowly calm down and disappear.
16-21s: quiet pastel bedroom, she stands with her back to the wall and slowly rolls down vertebra by vertebra, then does slow wall angels sliding her arms up the wall, correct form; downstairs the neighbor calmly sips tea and smiles.
21-25s: she brings a finger to her lips in a playful "shh" gesture, smiles and points down toward the bottom of the frame.
Audio: witty female voiceover in American English: "Let me guess. You tried home workouts full of jumping. Your knees hated it. Your neighbors too. So you quit. Not because you're lazy. Nobody told you that you can train without a single jump. Quiet, knee-friendly moves at your wall. Twenty minutes. Comment HOME, the first three days are free." Bouncy beat with thumps, broom knocks, then soft calm lo-fi, a teacup clink.
No text, no subtitles, no logos.
```

---

## Подпись к рилсам (шаблон)

```
Let me guess: you've tried [ситуация рилса] and it didn't stick.
Not because you're lazy. The plan just didn't fit your life.

20 minutes · your bedroom wall · no jumping.
Comment HOME and I'll DM you the first 3 days free 💗

#homeworkout #wallpilates #beginnerworkout #glutesworkout #workoutforwomen
```

## График на неделю

| День | Рилс | Сторис в тот же день |
|---|---|---|
| Пн | 4 — «С понедельника» (тема дня) | Опрос: «Ты тоже начинаешь с понедельника?» |
| Вт | 1 — «К 9 вечера ты всё» | Ссылка на сайт `?src=r1` |
| Чт | 2 — «Потерялась в зале» | Репост + ссылка `?src=r2` |
| Пт | 5 — «Прыжки и соседи» | Ссылка `?src=r5` |
| Вс | 3 — «400 сохранённых» | Ссылка `?src=r3` + итоги недели |

Метрика победителя: досмотры до 21-й секунды (где CTA) + число комментариев HOME. Лучший рилс → делаем 2 вариации хука на следующую неделю.

## Базовое описание (одно на все рилсы, меняется только первая строка)

```
{ХУК}

Not because you're lazy. The plan just wasn't built for your real life.

✨ 20 minutes
🧱 just your bedroom wall
🤫 no jumping, knee-friendly
📅 21 days, you always know what's next

Comment HOME and I'll DM you the first 3 days free 💗
Full plan in bio.

#homeworkout #wallpilates #workoutforwomen #beginnerworkout #glutesworkout #athomeworkout #nojumpworkout #fitnessmotivation
```

Хуки:
1. Let me guess: by 9 pm you're done 😮‍💨
2. Let me guess: you paid for the gym and spent 20 min pretending to know the machines 🙃
3. Let me guess: 400 saved workouts, zero done 📲
4. Let me guess: you're starting again on Monday 📆
5. Let me guess: your knees and your neighbors hate jumping workouts 🧹

---

## Рилс 6 — «Зал → видео → пицца → решение» (30 с, MAGI-2, 75 кр)

Job: c046f9a5-d128-49bd-bb3e-df8d6f7ec71c

| Время | Кадр | Текст на экране | Голос |
|---|---|---|---|
| 0–4 | Блондинка входит в зал, все оборачиваются, она сжимается | POV: first day at the gym | She walked into the gym and everyone was watching. |
| 4–9 | Жмёт ногами руками, запутывается в тросе; вокруг хихикают | I have no idea what I'm doing | She had no idea how these machines work. |
| 9–12 | Убегает, захлопывает дверь дома | | So she ran home. |
| 12–17 | Видео на ноутбуке, падает на бёрпи, второе видео — теряет равновесие | Video #1… video #2… | Tried one video. Then another. Nothing worked. |
| 17–21 | Диван, телефон, пицца, грустное лицо, часы крутятся | So… pizza 🍕 | So… pizza. Sound familiar? |
| 21–27 | Таймер 20 мин, мост у стены, календарь в галочках, уверенная у зеркала | 20 min · your wall · 21 days | Twenty minutes a day, at her bedroom wall. In 7 days you'll feel it. In 21 days you'll see it. |
| 27–30 | Улыбается, показывает вниз | Comment HOME → 3 days free | Stop scaring yourself. Start today. First 3 days free. Comment HOME. |

Обещание смягчено: «через 7 дней почувствуешь, через 21 — увидишь» вместо «тело изменится за 20 дней». Программа 21 день, не 20.

Описание:
```
POV: first day at the gym 🫣 → YouTube → pizza 🍕

Sound familiar? It's not you. You just never had a plan that fits your life.

✨ 20 minutes a day
🧱 just your bedroom wall
🤫 no jumping, no gym stares
📅 in 7 days you'll feel it, in 21 you'll see it

Stop scaring yourself. Start today.
Comment HOME and I'll DM you the first 3 days free 💗

#homeworkout #wallpilates #gymanxiety #workoutforwomen #beginnerworkout #athomeworkout
```
