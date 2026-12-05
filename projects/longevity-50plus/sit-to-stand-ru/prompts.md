# Вставание со стула: промпты

Ролик серии «Движения, которые мы теряем с возрастом». Колено разгибается примерно от 90° (сидя) до почти прямого
(стоя), квадрицепс сокращается и тянет через надколенник.

Две картинки для модели изображений и одно видео для видеомодели. Формат вертикальный 3:4, самый большой размер,
который даёт модель: картинки потом обрезаются, запас пикселей пригодится.

Промпты на английском: модели понимают анатомию по-английски заметно точнее.

---

## Шаг 1. Картинка 1: сидя, колено согнуто под 90°

**Прикрепите оба референса из папки `references/`:**
- `ref-leg-calf-raise.jpg` — правильная анатомия ноги и стиль препарата;
- `ref-composition-push-up.jpg` — компоновка: вертикальный сегмент снизу, горизонтальный уходит вправо.

**Попросите 2 варианта.**

```
Use the first attached photograph as the reference for the specimen: the same wet-dissection museum look, the same colors, lighting and black background, and the same correct human LEG anatomy (glistening deep-red muscle with fibers, ivory cortical bone with spongy marrow, glossy white joint cartilage, a red artery and a pale yellow nerve, yellow fat lobules along the cut edges). Use the second attached photograph only as the reference for the composition: a vertical segment rising from the floor in the left third of the frame, a joint a little above the middle, and a horizontal segment leaving the frame at the right edge. Make a new photograph of ONE human right leg specimen cut lengthwise in a sagittal cutaway, strict side view, facing left, in the seated position. The shin stands vertical in the left third of the frame, showing the tibia cut lengthwise, rising from the bottom edge of the frame (the foot is below the frame and not visible) up to the knee a little above the middle of the frame. At the knee the leg bends at a right angle: the thigh runs horizontally from the knee to the right and leaves the frame at the right edge before the hip. The femur cut lengthwise along the whole thigh. At the front of the knee, at the top-left corner of the bent leg, sits the kneecap (patella), cut in half, glossy white cartilage on its back facing the femur. Along the upper side of the horizontal thigh lies the quadriceps femoris, glistening deep-red, long and stretched over the bent knee, its broad pale quadriceps tendon wrapping over the front of the knee into the kneecap, and from the kneecap the thick pale patellar tendon running down the front of the shin to the bump on the tibia. Along the underside of the thigh the hamstrings, relaxed. Glossy white cartilage between the femur and the tibia inside the knee, the pale meniscus. A red artery and a pale yellow nerve run behind the knee. No foot, no hip, no skin-covered parts, no cut stump inside the frame: the leg leaves the frame at the bottom and at the right edge. Nothing else in the frame: no chair, no stand, no glass, no text, no labels, no people.
```

**Проверить до всего остального:**
- кости: в бедре одна (бедренная), в голени большеберцовая и тонкая малоберцовая сзади-сбоку;
- надколенник спереди колена, а не сзади (в push-up модель сначала нарисовала ногу вместо руки, здесь возможна обратная путаница);
- квадрицепс на верхней стороне бедра, его сухожилие идёт через надколенник к голени;
- бедро уходит за правый край, голень — за нижний, обрубков в кадре нет.

**Кадрирование с прицелом на вторую позу.** Стоя бедро встанет вертикально вверх от колена. Если колено выше
середины кадра, бедро в позе стоя будет уходить за верх слишком рано, и не будет видно, как работает квадрицепс.
Тогда отодвиньте камеру без новой генерации:

```
python ~/.claude/skills/anatomy/kit/reframe.py image1.png image1_wide.png 0.69
```

---

## Шаг 2. Картинка 2: стоя, колено прямое (правка картинки 1)

**Прикрепите картинку 1 (или `image1_wide.png`) и просите только изменение.** Правка сохраняет препарат, свет и
кадр на тех же пикселях. Если сгенерировать с нуля, видео потом будет «переливать» ткани из одной картинки в другую.

```
Edit this exact photograph. Keep the same specimen, the same camera position, framing, scale, lighting, black background and colors. The shin stays exactly where it is, vertical, with the knee in the same spot; only the thigh moves, swinging up around the knee. Straighten the knee completely: the thigh now continues straight up from the knee in one vertical line with the shin and leaves the frame at the top edge, like standing up from a chair. The quadriceps femoris, now on the left side of the vertical thigh (the front of the thigh), is contracted: shorter, thicker and bulging, glistening deep-red, its pale quadriceps tendon pulled taut into the kneecap, the kneecap pulled up and sitting in front of the lower end of the femur, the patellar tendon taut down the front of the shin. The hamstrings on the right side of the thigh (the back) lie long and relaxed. The femur cut lengthwise with its marrow, the glossy white knee cartilage, the meniscus, the tibia, the red artery and the pale yellow nerve all follow the movement. Same wet-dissection museum specimen look, same yellow fat lobules along the cut edges. The empty black space on both sides stays empty, no text, no labels, nothing added.
```

**Проверить:** голень и колено на тех же пикселях, что на картинке 1; изменилось только бедро; надколенник
по-прежнему спереди.

---

## Шаг 3. Видео: картинка 1 → картинка 2 → картинка 1

10 секунд, 3:4. Картинка 1 — первый и последний кадр, картинка 2 — средний.

```
Locked-off static camera on a wet-dissection anatomical specimen of a human leg cut lengthwise, on a black background. The shin stays still and vertical in the same spot, leaving the frame at the bottom edge. The knee smoothly straightens: the thigh swings up around the knee from horizontal, pointing to the right, to straight up in one line with the shin, like standing up from a chair; the quadriceps on the front of the thigh contracts, shortens and bulges while its tendon pulls the kneecap and the patellar tendon pulls taut down the shin. Then the knee smoothly bends back until the thigh lies horizontal again, pointing to the right, like sitting down, and the quadriceps lengthens. One single leg, bones stay rigid and never bend, the knee is the only joint that moves, no foot, no hip, no extra limbs, no other body parts appear, no text, no camera movement, studio lighting stays constant.
```

**Если видеомодель не принимает средний кадр:** сделайте два ролика по 5 секунд (1 → 2 и 2 → 1) и склейте.

---

## Шаг 4. Что прислать мне

- `image1.png` (или `image1_wide.png`, если отодвигали камеру), `image2.png`;
- видео.

Дальше я перекодирую клип, найду точки для слежения, измерю угол колена, плечо рычага надколенникового сухожилия
и укорочение квадрицепса и соберу ролик и страницу.

**Ориентир для проверки замеров.** Плечо рычага разгибателей колена у взрослого обычно около 3,5–5 см. Если замер
сильно выйдет за эти рамки, значит точки поставлены неверно, а не колено «особенное».
