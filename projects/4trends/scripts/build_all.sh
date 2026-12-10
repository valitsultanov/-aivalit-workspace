#!/usr/bin/env bash
# Пересобрать все пилотные рилсы «Было/Стало» из реальных пар и AI-переходов.
set -euo pipefail
cd "$(dirname "$0")/.."
P=examples/pairs
S="python3 scripts/build_reel.py"
$S --before $P/02_babka_shokolad_before.jpg --after $P/02_babka_shokolad_after.jpg --morph media/v31_babka_magi2.mp4    --hook "Бабка на заказ. Фото — с противня"   --out reels/R1_babka_magi2.mp4
$S --before $P/02_babka_shokolad_before.jpg --after $P/02_babka_shokolad_after.jpg --morph media/v30_babka_happywan.mp4 --hook "Бабка на заказ. Фото — с противня"   --out reels/R1_babka_happywan.mp4
$S --before $P/08_syrny_pirog_before.jpg    --after $P/08_syrny_pirog_after.jpg    --morph media/v32_pirog_happywan.mp4 --hook "Вживую он красивее. Честно"          --out reels/R1_pirog_happywan.mp4
$S --before $P/04_rolly_before.jpg          --after $P/04_rolly_after.jpg          --morph media/v35_rolly_happywan.mp4 --hook "Роллы на заказ. Фото — как получилось" --out reels/R1_rolly_happywan.mp4
$S --before $P/05_sosiski_v_teste_before.jpg --after $P/05_sosiski_v_teste_after.jpg --morph media/v34_sosiski_happywan.mp4 --hook "Сосиски в тесте. Минута в 4trends" --out reels/R1_sosiski_happywan.mp4
# R2: UGC-боль (Happy Wan, русская речь) → сгенерированные до/после профитролей
$S --intro media/v22_ugc_night_ru_happywan.mp4 --before media/gen_before_profiteroles.jpg --after media/gen_after_profiteroles.jpg --hook "Узнала себя?" --after-caption "Ты отвечаешь за вкус. За фото — мы" --out reels/R2_ugc_profiteroles.mp4
# R3: кино-контраст (MAGI-2 макро) → жалкое фото «до» → «после»
$S --intro media/v21_cinematic_profiteroles_magi2.mp4 --before media/gen_before_profiteroles.jpg --after media/gen_after_profiteroles.jpg --hook "5 часов работы. 5 секунд на фото" --after-caption "Твоя работа заслуживает этого кадра" --out reels/R3_cinematic_profiteroles.mp4
# --- СНГ ---
# R4: Ташкент — UGC «на той» → дастархан до/после с AI-переходом
$S --intro media/v41_ugc_tashkent_happywan.mp4 --before media/gen_before_dastarkhan.jpg --after media/gen_after_dastarkhan.jpg --morph media/v52_dastarkhan_happywan.mp4 --hook "Всё утро готовила на той" --after-caption "Тот же телефон. Тот же дастархан" --out reels/R4_cis_tashkent_dastarkhan.mp4
# R5: Алматы — UGC «торт на той» → реальная пара (сырный пирог)
$S --intro media/v40_ugc_almaty_happywan.mp4 --before examples/pairs/08_syrny_pirog_before.jpg --after examples/pairs/08_syrny_pirog_after.jpg --morph media/v32_pirog_happywan.mp4 --hook "Узнала себя?" --after-caption "Ты отвечаешь за вкус. За фото — мы" --out reels/R5_cis_almaty_pirog.mp4
# --- Монологи: понятная боль + «этот сервис» без названия (см. MONOLOGUES.md) ---
$S --intro media/v70_mono_ru_magi2.mp4 --before $P/02_babka_shokolad_before.jpg --after $P/02_babka_shokolad_after.jpg --morph media/v31_babka_magi2.mp4 --hook "Сфоткала как есть" --after-caption "Без фотографа и уборки" --out reels/R6_mono_ru_babka.mp4
$S --intro media/v71_mono_almaty_magi2.mp4 --before $P/06_syrnaya_zapekanka_before.jpg --after $P/06_syrnaya_zapekanka_after.jpg --hook "Сфоткала как есть" --after-caption "Без фотографа и уборки" --out reels/R7_mono_almaty_zapekanka.mp4
$S --intro media/v72_mono_tashkent_magi2.mp4 --before media/gen_before_dastarkhan.jpg --after media/gen_after_dastarkhan.jpg --morph media/v52_dastarkhan_happywan.mp4 --hook "Сфоткала как есть" --after-caption "Красиво, как в журнале" --out reels/R8_mono_tashkent_dastarkhan.mp4
