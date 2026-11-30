# مرسى: فندق تفاعلي مبني في Blender

صفحة فيها برج فندق على البحر وقت الغروب. تمرّر الماوس على البرج فيضيء الدور، وتضغط فتطير الكاميرا لعند البرج وتدخل الجناح من الزجاج. بعدها السكرول يحرك الكاميرا داخل الجناح: الصالة، ثم غرفة النوم، ثم الحمام. وفي آخر الصفحة نموذج حجز.

## التشغيل

افتح `hotel/index.html` في المتصفح مباشرة، أو فعّل GitHub Pages على المستودع وافتح `/hotel/`.

## مكونات المجلد

| الملف | الوظيفة |
|---|---|
| `index.html` | الصفحة كاملة (HTML + CSS + JS بدون مكتبات) |
| `assets/hero.webp` | صورة البرج 1920×1080 |
| `assets/frames/f_000.webp` … `f_199.webp` | لقطات الفيديو: 0–55 الطيران والدخول، 55–199 جولة الجناح |
| `blender/hotel_scene.py` | سكربت Blender اللي يبني المشهد كامل ويرندره |
| `blender/ph_fetch.py` | ينزّل الأثاث والخامات والسماء من Poly Haven |
| `blender/export_web.sh` | يحوّل الرندر لصيغة WebP ويحدّث حدود الأدوار في الصفحة |

## كيف انبنى المشهد

- **Blender 5.3** يشتغل كمكتبة Python (`pip install bpy`) بدون واجهة.
- البرج: 22 دور، كل دور بلكونته منحنية بشكل مختلف، والزجاج والأعمدة والغرف خلف الزجاج كلها مولّدة بالكود.
- الجناح (140 م²): الجدران والكنبة والسرير والحوض مبنية بالكود. الكرسيان والطاولات واللمبات والنباتات والمزهريات من Poly Haven.
- الإضاءة: سماء غروب حقيقية (HDRI) من Poly Haven، وإضاءة داخلية دافئة.
- الرندر: Cycles على المعالج. صورة البرج بـ 64 عينة، ولقطات الجولة بـ 16 عينة مع إزالة التشويش (OpenImageDenoise).

## إعادة البناء

```bash
pip install bpy                                   # Blender 5.3
python3 blender/ph_fetch.py ./assets_src          # الأثاث والخامات والسماء
python blender/hotel_scene.py -- --assets ./assets_src --out ./out --mode hero --res 1920x1080 --samples 64
python blender/hotel_scene.py -- --assets ./assets_src --out ./out/frames --mode anim --res 1280x720 --samples 16
bash blender/export_web.sh ./out ./out/frames
```

لتجربة لقطات معينة قبل الرندر الكامل: `--mode stills --frames 0,55,120,199 --res 640x360 --samples 8`.
لفتح المشهد في Blender وتعديله بيدك: `--mode save` يطلّع `hotel.blend`.

## التعديل

- **الاسم والنصوص والأسعار:** داخل `index.html`.
- **أنواع الأدوار** (ديلوكس، جناح، ملكي): في الدالة `floorInfo` داخل `index.html`.
- **مسار الكاميرا:** في القائمة `TOUR` داخل `hotel_scene.py`. كل سطر فيه رقم اللقطة، ومكان الكاميرا، والنقطة اللي تطالعها.
- **أماكن الأثاث:** في الدالة `build_suite` داخل `hotel_scene.py`.

## ملاحظات

- كل الأدوار تفتح نفس الجناح النموذجي في الدور 12.
- نموذج الحجز تجريبي: يعرض ملخص الطلب ولا يرسله. يحتاج ربط بواتساب أو بريد أو نظام حجوزات.
- على الجوال بالطول، الصورة تنقص من الجانبين، ومكانها محسوب بحيث يبقى البرج ظاهر.

## مصادر الأثاث والخامات

كلها من [Poly Haven](https://polyhaven.com) برخصة CC0 (مجانية حتى للاستخدام التجاري):
mid_century_lounge_chair، modern_arm_chair_01، modern_ceiling_lamp_01، modern_wooden_cabinet، modern_coffee_table_01، side_table_01، potted_plant_02، ceramic_vase_01، ceramic_vase_03،
herringbone_parquet، marble_01، smoked_walnut_veneer، velour_velvet، rough_linen، beige_wall_001، kloppenheim_06_puresky.
