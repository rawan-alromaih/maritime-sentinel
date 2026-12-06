# ب2 | معايرة السيناريوهات من الهجمات الحقيقية

المصدر: Crime at Sea، 7,511 هجوم (1993–2020) من بيانات IMB.
Benden, P., Feng, A., Howell, C., & Dalla Riva, G. V. (2021). Crime at Sea: A Global Database of Maritime Pirate Attacks (1993–2020). *Journal of Open Humanities Data*. https://doi.org/10.5334/johd.39

الملفات: `b2_analysis.py` (التحليل) و `attack_calibration.json` (النتائج).

## الجدول (للتقرير العربي)

| البند | النتيجة | السجلات المعروفة |
|---|---|---|
| حالة السفينة | راسية 49.7%، ماشية 40.4%، في الرصيف 9.9% | 6,595 |
| نتيجة الهجوم على السفن الماشية | محاولة فاشلة 52.6%، صعود 32.6%، اختطاف 14.6% | — |
| نتيجة الهجوم على السفن الراسية | محاولة 13.0%، صعود 85.3%، اختطاف 1.6% | — |
| وقت الهجوم | 68.9% في الليل (6 مساءً – 6 صباحًا)، وأعلى فترة 12 – 6 صباحًا (41.1%) | 1,149 |
| أنواع السفن المستهدفة | ناقلات 39.5%، بضائع سائبة 27.7%، حاويات 10.2%، قاطرات ودعم بحري 8.1%، بضائع عامة 7.8%، صيد 2.3%، أخرى 4.3% | 1,173 |
| بُعد هجمات السفن الماشية عن الساحل | الوسيط 42 كم، و 90% منها خلال 387 كم | 2,664 |

ملاحظة: الوقت ناقص في أغلب السجلات (85%) وبعضه بتوقيت محلي وبعضه UTC، ونوع السفينة ناقص في 84%. فالنسب تقريبية.

## Table (English report)

| Item | Result | Known records |
|---|---|---|
| Vessel status | Anchored 49.7%, underway 40.4%, berthed 9.9% | 6,595 |
| Outcome, underway ships | Attempted 52.6%, boarded 32.6%, hijacked 14.6% | — |
| Outcome, anchored ships | Attempted 13.0%, boarded 85.3%, hijacked 1.6% | — |
| Time of attack | 68.9% at night (18:00–06:00); peak 00:00–06:00 (41.1%) | 1,149 |
| Targeted vessel types | Tankers 39.5%, bulk carriers 27.7%, containers 10.2%, tugs/offshore 8.1%, general cargo 7.8%, fishing 2.3%, other 4.3% | 1,173 |
| Shore distance, underway attacks | Median 42 km; 90% within 387 km | 2,664 |

Time is missing in 85% of records and mixes local time and UTC; vessel type is missing in 84%. Percentages are approximate.

## وش نستفيد منه في السيناريوهات

- **40% من الهجمات على سفن ماشية**، وهذي الحالة اللي يغطيها نظامنا (السفينة ماشية 10 عقد في التقييم).
- **أغلب الهجمات ليلية (69%)**: يدعم إضافة سيناريو الهجوم الليلي مع فقد قراءات الرادار (ب1، رقم 4).
- **نص الهجمات على السفن الماشية فشلت (52.6%)**: الإنذار المبكر يفرق فعلًا، وهذي جملة قوية للعرض.
- **الناقلات والبضائع السائبة ثلثين السفن المستهدفة**: نفس نوع السفينة اللي نفترضها في الديمو.
