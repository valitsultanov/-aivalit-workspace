# 4trends: пилот контента

Контент для 4trends.app: сервис превращает фото изделий домашних кулинаров с телефона в кадры «как у фудстилиста».
Стратегия, исследование и сценарии: **[STRATEGY.md](STRATEGY.md)**.

## Готовые рилсы (`reels/`, 1080×1920)

| Файл | Рубрика | Стиль | Модель перехода |
|---|---|---|---|
| `R1_babka_magi2.mp4` | Было / Стало | реализм, реальная пара | MAGI-2 |
| `R1_babka_happywan.mp4` | Было / Стало | реализм, реальная пара | Happy Wan |
| `R1_pirog_happywan.mp4` | Было / Стало | реализм, реальная пара | Happy Wan |
| `R1_rolly_happywan.mp4` | Было / Стало | реализм, реальная пара | Happy Wan |
| `R1_sosiski_happywan.mp4` | Было / Стало | реализм, реальная пара | Happy Wan |
| `R2_ugc_profiteroles.mp4` | Узнала себя? | UGC-скетч с русской речью + сгенерированные до/после | Happy Wan |
| `R3_cinematic_profiteroles.mp4` | 5 часов против 5 секунд | кино-макро + сгенерированные до/после | MAGI-2 |
| `R4_cis_tashkent_dastarkhan.mp4` | **СНГ** · Дастархан | UGC: узбечка в Ташкенте готовит на той → сгенерированный дастархан до/после | Happy Wan |
| `R5_cis_almaty_pirog.mp4` | **СНГ** · Торт на той | UGC: казашка в Алматы → реальная пара (сырный пирог) | Happy Wan |
| `R6_mono_ru_babka.mp4` | **Монолог** · Россия | «руки жирные, всё в муке… а с этим сервисом» → реальная пара (бабка) | NB3 → MAGI-2, селфи в движении |
| `R7_mono_almaty_zapekanka.mp4` | **Монолог** · Алматы | то же, обычная кухня → реальная пара (запеканка) | NB3 → MAGI-2, селфи в движении |
| `R8_mono_tashkent_dastarkhan.mp4` | **Монолог** · Ташкент | то же, той → дастархан до/после | NB3 → MAGI-2, селфи в движении |

| `D1_mama_tort.mp4` | **Мини-драма** · «Торт как вчерашний» | мама и дочка на провинциальной кухне, ссора → объявление → «до/после», субтитры | Happy Wan |
| `CMP_nb3_selfie.mp4` / `CMP_nb3_pov.mp4` | **Тест моделей** · NB3 → MAGI-2 vs Happy Wan | один кадр Nano Banana 3, две модели бок о бок; сначала звук MAGI-2, потом Happy Wan (`scripts/compare_models.py`) | обе |
| `D2_mama_pirog.mp4` | **Мини-драма** · «Всё валится» | дочка снимает маму с рук, пирог едет, мука летит, сын: «На, попробуйте сервис» → настоящая пара №8 до/после | NB3 → Happy Wan 720p |
| `D3_almaty_pletenka.mp4` | **Мини-драма** · Алматы «Клиентка ждёт фото» | муж снимает с рук («дышащая» камера), руки в шоколаде, блик, падает крышка, клиентка сомневается → сервис → «Беру две!» → настоящая пара №2 | NB3 → MAGI-2 |
| `D4_lena_sosiski.mp4` | **Мини-драма** · «Лена» | хмурая кухня, съёмка «от 10 тысяч», курсы с софтбоксом, отчаяние → голосовое подруги про сервис → получилось → настоящая пара №5 | NB3 → MAGI-2 |
| `S1_do_shesti_ep1.mp4` | **Сериал «До шести», серия 1** · Казань · дофаминовая петля | флешфорвард → дедлайн 18:00 с таймером → кот, темно, вспышка → сервис → «Три тарелки?!» → клиффхэнгер «40 тарелок к субботе» → «Серия 2 →»; настоящая пара №3 | NB3 → MAGI-2 |

Тексты монологов: [MONOLOGUES.md](MONOLOGUES.md). Сценарий драмы: [DRAMA_mama_tort.md](DRAMA_mama_tort.md) (сборка: `python3 scripts/build_drama.py`), [DRAMA_mama_pirog.md](DRAMA_mama_pirog.md) (`python3 scripts/build_drama2.py`), [DRAMA_almaty_pletenka.md](DRAMA_almaty_pletenka.md) (`python3 scripts/build_drama3.py`), [DRAMA_lena_sosiski.md](DRAMA_lena_sosiski.md) (`python3 scripts/build_drama4.py`). Сериал по «дофаминовой петле»: [SERIES_dofamin.md](SERIES_dofamin.md) (`python3 scripts/build_series1.py`).

## Исходники

- `examples/do_posle_style3_v3.pdf` — 10 реальных пар «до/после» от команды; `examples/pairs/` — вырезанные из него фото.
- `examples/media_ids.tsv` — ID этих фото в Higgsfield (для повторных генераций).
- `media/` — AI-сырьё: переходы (`v3x_*`), UGC (`v20`, `v22`), кино (`v21`), сгенерированные «плохие» и «хорошие» фото (`gen_*`). `media/jobs.tsv` — ID задач Higgsfield.
- `assets/fonts/` — шрифты сайта (Unbounded, Golos Text, OFL) с латиницей и кириллицей.

## Как пересобрать

```bash
bash scripts/build_all.sh          # все рилсы
python3 scripts/build_reel.py -h   # одна пара: --before --after [--morph] [--intro] --hook --out
```

Генерация идёт через Higgsfield (Happy Wan, MAGI-2, GPT Image 2.6): `start_image` = фото «до», `end_image` = фото «после».
Затраты пилота: около 120 кредитов.
