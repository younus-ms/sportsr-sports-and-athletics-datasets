# sportsR — بيانات الرياضة والألعاب، محلَّلة

**أسئلة يجيبها:** هل ما زالت الأرض تفوز؟ وهل تراجع الحضور؟
**Questions it answers:** Is home advantage fading, and is attendance falling?

**حزمة `sportsR` 0.1.0 من CRAN، تسع بيانات، وكل رقم في هذا التطبيق معاد حسابه من الملفات الأصلية.**

هذا مجلد مشروع واحد داخل مجلد «البيانات المفتوحة»: تطبيق تحليل واحد يعمل دون إنترنت، بالعربية والإنجليزية، مع واجهة كاملة من اليمين إلى اليسار، ورسوم SVG مكتوبة يدوياً، وصفر مكتبات خارجية وصفر اتصالات بالشبكة وقت التشغيل.

## ما يحتويه المجلد

| الملف | ما هو |
|---|---|
| `index.html` | التطبيق كله في ملف واحد: البيانات والتحليلات مدمجة (342 كيلوبايت). افتحه بأي متصفح، بلا خادم وبلا إنترنت. |
| `README.md` | هذا الملف: عربي ثم إنجليزي. |
| `LOG.md` | سجل البناء: الخطوات والقرارات ونتائج التحقق. |
| `CODE-GUIDE.md` | دليل الكود: أين يعيش كل جزء وكيف تعدّله. |
| `source.zip` | ملفات المصدر الأصلية (`.rda`)، والحزمة كما نُزّلت، والبيانات المستخرجة CSV، وسكربتات البناء، وسكربتات التحقق، و`fetch.sh`. |
| `screenshots/` | صور حقيقية لكل شاشة في اللغتين (`<screen>-ar.png` و`<screen>-en.png`). |

## الشاشات السبع

1. **نظرة عامة** — ما تحتويه المجموعة، بطاقة لكل جدول، وجدول بكل مشاكل البيانات العشرين وكيف عولجت.
2. **السلاسل الزمنية** — الأهداف لكل مباراة ونسبة فوز الأرض عبر 123 موسماً إنجليزياً و91 موسماً إيطالياً، ومباريات التنس بالشهر، وسجل مباريات ووريورز، وبطولات PGA.
3. **المقارنة** — إنجلترا مقابل إيطاليا، ATP مقابل WTA، MLB 2024 مقابل 2019، ووريورز 2019 مقابل 2016، والدرجات الإنجليزية الأربع.
4. **المحاكاة** — أربع محاكاات: بطولة تنس إقصائية، موسم كرة قدم ببواسون، تسجيل سلة من معدلات التسديد، وخط تصفية غولف. كل مخرج موسوم «مقيس» أو «متوقع»، وكل واحدة تطبع حساباً عكسياً من هدف.
5. **التحليلات** — 125 تحليلاً مرقّماً في ثمانية أقسام، كل واحد بأرقامه ومعادلته بالأرقام الحقيقية وافتراضه واستنتاجه.
6. **المصادر** — الإصدار والرخصة كما نُشرت والاقتباس والروابط ومصدر كل جدول وبصمات MD5.
7. **المنهج** — خط البناء والتعريفات وجدول التحقق المستقل والحدود.

## اللغة

زر اللغة في الأعلى يبدّل بين العربية والإنجليزية، ويحفظ اختيارك في المتصفح (`localStorage`). الافتراضي عربي، والاتجاه يتغير تلقائياً إلى RTL.

## البيانات

| الجدول | الصفوف | التغطية | المصدر |
|---|---|---|---|
| `english_football` | 203,956 | 1888/89–2021/22 | footBayes 2.0.0 (GPL-2) |
| `italian_football` | 27,684 | 1929/30–2021/22 | footBayes 2.0.0 (GPL-2) |
| `atp_matches_2019` | 2,610 | 2018-12-31–2019-11-17 | welo 0.1.4 (GPL-3) |
| `wta_matches_2019` | 2,472 | 2018-12-30–2019-11-03 | welo 0.1.4 (رخصة غير مذكورة) |
| `pga_results` | 3,676 | 2021-09-20–2022-06-05 | ISAR 1.0.5 (رخصة غير مذكورة) |
| `mlb_teams_2019` / `2024` | 30 + 30 | موسم واحد لكل جدول | Lock5Data 4.0.1 (رخصة غير مذكورة) |
| `warriors_2016` / `2019` | 82 + 82 | موسم واحد لكل جدول | Lock5Data 4.0.1 (رخصة غير مذكورة) |

**الرخصة:** الحزمة `sportsR` مرخّصة **GPL-3** كما نُشرت، وتنص على أن كل بيانات تحتفظ برخصة مصدرها الأصلي؛ وملف الرخص في الحزمة يذكر رخصة ثلاث بيانات فقط من تسع ويترك الست الأخرى فارغة، والتطبيق ينقل ذلك كما هو ولا يخمّن.

## بُعد البلد: لا يوجد

لا يحمل أي من الجداول التسعة حقلاً للجنسية أو البلد أو الرمز الأولمبي، في أي من أعمدته الـ216. لذلك **لا يوجد رقم لمشاركة مصرية أو عربية يمكن لهذا المصدر أن يدعمه**، والتطبيق يقول ذلك صريحاً في شاشتي النظرة العامة والمصادر بدل اختراع زاوية. الإشارة الجغرافية الوحيدة هي أسماء أربعة أندية ويلزية داخل ملف الكرة الإنجليزية، وهي مستنتجة من الأسماء لا مقيسة، ومعلّمة بذلك.

## التحقق

- **43 رقماً** أعيد حسابها بسكربت مستقل (`source.zip/verify/recompute.py`) يقرأ ملفات `.rda` مباشرة ولا يشارك التطبيق أي كود، ثم قُرئت من الصفحة المعروضة في كروم بلا واجهة وقورنت: **43/43 مطابقة**.
- **اختبار ذاتي** نقر على الشاشات السبع وكل متحكم وكل تحليل باللغتين: **16/16 فحص شاشة، 7/7 متحكمات مستجيبة، صفر خطأ JavaScript**.
- إعادة تنزيل الملفات المرفوعة ومقارنتها بالنسخ المختبرة بايت ببايت.

## الحدود

- لا بُعد بلد في المصدر (أعلاه).
- جداول MLB بلا عمود خسائر أو محاولات ضرب، فلا يمكن مطابقة الانتصارات ولا إعادة حساب متوسط الضرب.
- ست بيانات بلا رخصة مذكورة في الحزمة.
- بطولة PGA واحدة بلا صف فائز، فلا قائمة فائزين كاملة من هذا الملف.
- مواسم التنس والغولف مسمّاة بسنة الجولة التي تبدأ قبل السنة الميلادية؛ التطبيق يستخدم التواريخ لا التسميات.
- صفان في الكرة الإنجليزية بعمود فارق أهداف خاطئ (النتيجتان متسقتان).

---

# sportsR — sports and athletics datasets, analysed

**The `sportsR` 0.1.0 package from CRAN: nine tables, and every number in this app recomputed from the raw files.**

One project folder inside the Open Data folder: a single offline analysis app, Arabic and English, full RTL, hand-written SVG charts, no external libraries and no network calls at runtime.

## What is in the folder

| File | What it is |
|---|---|
| `index.html` | The whole app in one file with data and analyses embedded (342 KB). Open it in any browser; no server, no internet. |
| `README.md` | This file: Arabic then English. |
| `LOG.md` | Build log: steps, decisions, verification results. |
| `CODE-GUIDE.md` | Code guide: where each part lives and how to change it. |
| `source.zip` | The raw `.rda` files, the downloaded tarball, extracted CSVs, build scripts, verification scripts and `fetch.sh`. |
| `screenshots/` | Real screenshots of every screen in both languages. |

## The seven screens

1. **Overview** — what the collection holds, one card per table, and a table of all 20 recorded data problems with how each is handled.
2. **Series** — goals per match and home-win share across 123 English and 91 Italian seasons, tennis matches by month, the Warriors game log, and PGA events.
3. **Comparison** — England against Italy, ATP against WTA, MLB 2024 against 2019, Warriors 2019 against 2016, and the four English tiers.
4. **Simulation** — four models: a tennis knockout, a Poisson football season, basketball scoring from shooting rates, and a golf cut line. Every output is tagged measured or projected, and each prints a reverse calculation from a target.
5. **Analyses** — 125 numbered analyses in eight sections, each with its figures, its formula with the real numbers in it, its assumption and its conclusion.
6. **Sources** — version, licence exactly as published, citation, URLs, per-table provenance and MD5 checksums.
7. **Method** — pipeline, definitions, the independent verification table and the limits.

## Language

The button in the header switches Arabic and English and remembers the choice in the browser. Arabic is the default and the direction switches to RTL automatically.

## The data

See the table above. Rows, coverage and provenance are identical in both languages.

**Licence:** `sportsR` is published under **GPL-3**. The package states that every dataset keeps its original licence, but its licence file names the original licence for only three of the nine and leaves the other six blank; this app repeats that rather than guessing.

## Country dimension: none

None of the nine tables carries a nationality, country or IOC field in any of its 216 columns. There is therefore **no Egyptian or Arab participation figure this source can support**, and the app says so on the overview and sources screens instead of inventing an angle. The only geographic signal is four Welsh club names in the English football file, inferred from names rather than measured, and labelled as such.

## Verification

- **43 figures** recomputed by an independent script that reads the `.rda` files directly and shares no code with the app, then read back from the rendered page in headless Chrome: **43/43 match**.
- **Self-test** clicking all seven screens, every control and every analysis in both languages: **16/16 screen checks, 7/7 controls responsive, zero JavaScript errors**.
- Uploaded files re-downloaded and compared byte for byte with the tested copies.

## Limits

- No country dimension in the source (above).
- The MLB tables have no losses or at-bats column, so wins cannot be reconciled and batting average cannot be recomputed.
- Six datasets have no stated licence in the package.
- One PGA event has no winner row, so a full winners list is not possible from this file.
- Tennis and golf seasons are labelled by tour year, which starts before the calendar year; the app uses dates, not labels.
- Two English football rows carry a wrong goal-difference column; the scores themselves are consistent.

## لينكس / Linux

```bash
bash run.sh
```

البيانات غير مضمّنة هنا، فالسكربت يتأكد من بايثون ويترجم سكربتات البناء ويطبع أمر البناء `python3 build/extract.py` بعد تنزيل البيانات من المصدر.

```bash
bash run.sh
```

The data is not included, so the script checks python3, compiles the build scripts and prints the build command `python3 build/extract.py` to run after fetching the data from the source.
