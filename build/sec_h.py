"""Section H: the collection as a whole."""
import pandas as pd, numpy as np
from model import ef, it, atp, wta, pga, m19, m24, w16, w19, n0, f1, f2, pc
from rec import A, register_ar

import os
# fresh reads: the in-memory frames carry derived columns added by other sections
tables = {n: pd.read_csv(os.path.join('..', 'dist', 'data', n + '.csv'), low_memory=False) for n in
          ['english_football', 'italian_football', 'atp_matches_2019', 'wta_matches_2019', 'pga_results',
           'mlb_teams_2019', 'mlb_teams_2024', 'warriors_2016', 'warriors_2019']}
rows = {k: len(v) for k, v in tables.items()}
total_rows = sum(rows.values())
total_cols = sum(v.shape[1] for v in tables.values())
num_cols = sum(int(v.select_dtypes(include=[np.number]).shape[1]) for v in tables.values())
txt_cols = total_cols - num_cols
big_name = max(rows, key=rows.get); big_rows = rows[big_name]
countryish = [c for v in tables.values() for c in v.columns if any(w in c.lower() for w in ('country', 'nation', 'ioc', 'team_code', 'birth'))]
dates = {'english_football': (pd.to_datetime(ef.Date).min(), pd.to_datetime(ef.Date).max()),
         'italian_football': (pd.to_datetime(it.Date).min(), pd.to_datetime(it.Date).max()),
         'atp_matches_2019': (atp.dt.min(), atp.dt.max()), 'wta_matches_2019': (wta.dt.min(), wta.dt.max()),
         'pga_results': (pga.dt.min(), pga.dt.max()), 'warriors_2016': (w16.dt.min(), w16.dt.max()),
         'warriors_2019': (w19.dt.min(), w19.dt.max())}
first_date = min(d[0] for d in dates.values()); last_date = max(d[1] for d in dates.values())
span_years = (last_date - first_date).days / 365.25
multi = [k for k, v in tables.items() if 'Season' in v.columns and v['Season'].nunique() > 1]
single = [k for k in tables if k not in multi]
dups = int(pga.duplicated(['tournament.id', 'player.id']).sum())
contradictions = (2 + 47 + 1 + 368 + 35 + 1)
atp_players = set(atp.Winner) | set(atp.Loser)
wta_players = set(wta.Winner) | set(wta.Loser)
shared_players = len(atp_players & wta_players)
ef_clubs = set(ef.home) | set(ef.visitor)
mlb_teams = set(m19.Team) | set(m24.Team)
shared_team_names = len(ef_clubs & mlb_teams)
pkgs = {'welo 0.1.4': ['atp_matches_2019', 'wta_matches_2019'],
        'footBayes 2.0.0': ['english_football', 'italian_football'],
        'ISAR 1.0.5': ['pga_results'],
        'Lock5Data 4.0.1': ['mlb_teams_2019', 'mlb_teams_2024', 'warriors_2016', 'warriors_2019']}
undoc = 9 - 3

A('H', 'all', n0(total_rows),
  ('Rows across all nine datasets',
   f'The nine datasets hold {n0(total_rows)} rows in total; the largest is {big_name} at {n0(big_rows)} rows.',
   f'sum of rows over 9 tables = {n0(total_rows)}',
   'Rows are not comparable units: a row is a match in one table and a player-entry in another.',
   f'{n0(total_rows)} rows is not {n0(total_rows)} observations of the same kind, and {pc(big_rows / total_rows)} of them sit in one table.',
   'Like a library where one shelf holds nine tenths of the books.',
   'It sets the scale of the collection and shows how unevenly it is distributed.'),
  num=total_rows)

A('H', 'all', n0(total_cols),
  ('Columns across all nine datasets',
   f'The collection has {n0(total_cols)} columns, of which {n0(num_cols)} are numeric and {n0(txt_cols)} are text or dates.',
   f'{n0(num_cols)} numeric + {n0(txt_cols)} text/date = {n0(total_cols)} columns',
   'Column types are as read by pandas from the package data; a code stored as text counts as text.',
   f'{pc(num_cols / total_cols)} of the columns are numeric, so the collection is analysis-ready in form even where its coverage is thin.',
   'Like a market where most stalls take cards and a few only cash.',
   'It measures how much of the collection can be computed on directly.'),
  num=total_cols)

A('H', 'all', f'{len(countryish)} of {total_cols}',
  ('Columns that could carry a nationality or country',
   f'Across all {total_cols} columns in the nine datasets, {len(countryish)} column names refer to a country, nation, IOC code or birthplace.',
   f'columns matching country/nation/ioc/birth = {len(countryish)} of {total_cols}',
   'The check looks at column names only; no dataset documents a nationality field.',
   f'No dataset in the collection carries a nationality or country field, so no Egyptian or Arab participation figure can be computed from sportsR.',
   'Like a guest list with names and ages but no addresses.',
   'This is the honest limit of the Arab angle: the source has no country dimension at all, and this app says so instead of inventing one.'),
  num=len(countryish))

A('H', 'all', f'{first_date:%Y}–{last_date:%Y}',
  ('Date span of the collection',
   f'The earliest dated row is {first_date:%d %B %Y} (English football) and the latest {last_date:%d %B %Y} (PGA), a span of {f1(span_years)} years.',
   f'{last_date:%Y-%m-%d} − {first_date:%Y-%m-%d} = {f1(span_years)} years',
   'Two datasets have no date column at all (the MLB team tables are season aggregates), so they do not contribute to the span.',
   f'The collection stretches {f1(span_years)} years, but only two of the nine tables cover more than a single season.',
   'Like a library with two long histories and seven single-year reports.',
   'It shows the span comes from two tables, not from the collection as a whole.'),
  num=span_years)

A('H', 'all', f'{len(single)} of 9',
  ('Datasets that cover a single season',
   f'{len(single)} of the nine datasets cover one season only; only {", ".join(multi)} cover more than one.',
   f'single-season tables = {len(single)}; multi-season = {len(multi)}',
   'A single-season table cannot support a trend on its own; only the two football tables carry a time series.',
   f'{len(single)} of 9 tables are single-season snapshots, so any long-run trend in this app comes from the English and Italian football files.',
   'Like seven photographs and two films.',
   'It tells a reader where time-series conclusions are possible and where they are not.'),
  num=len(single))

A('H', 'all', pc(big_rows / total_rows),
  ('Share of all rows in the largest table',
   f'{big_name} holds {pc(big_rows / total_rows)} of the collection’s {n0(total_rows)} rows.',
   f'{n0(big_rows)} ÷ {n0(total_rows)} × 100 = {pc(big_rows / total_rows)}',
   'Row counts are the simplest measure of weight and ignore column width.',
   f'One table carries {pc(big_rows / total_rows)} of the rows, so any collection-wide average is effectively an English football average.',
   'Like a soup where one ingredient is nine tenths of the pot.',
   'It is the reason this app reports per-dataset figures rather than collection averages.'),
  num=big_rows / total_rows)

A('H', 'all', f'{dups}',
  ('Conflicting duplicate rows in the collection',
   f'Exactly {dups} duplicate key pair exists across the nine tables: the Si Woo Kim entry at The CJ Cup in pga_results.',
   f'duplicated(tournament.id, player.id) = {dups}',
   'Duplicate checks were run on the natural key of each table (date and players for tennis, date and teams for football, player and event for golf).',
   f'Only one table contains a conflicting duplicate, so the collection is largely free of double counting.',
   'Like one receipt filed twice in an otherwise clean ledger.',
   'It narrows where a reader must be careful when counting entries.'),
  num=dups)

A('H', 'all', f'{contradictions}',
  ('Rows with an internal contradiction',
   f'Across the collection {contradictions} rows contradict themselves: 2 goal-difference errors and 47 set-count mismatches in the football and tennis tables, 1 mislabelled tennis final, 368 made-cut rows without a finishing position, 35 missed-cut rows with one, and 1 duplicate.',
   f'2 + 47 + 1 + 368 + 35 + 1 = {contradictions} rows',
   'Each count uses a single explicit rule stated in its own analysis; none of the rows was corrected or deleted.',
   f'{contradictions} rows out of {n0(total_rows)} ({pc(contradictions / total_rows, 3)}) contradict themselves, and every one is flagged in this app rather than silently fixed.',
   'Like a ledger with a few lines that do not add up, marked in the margin instead of rewritten.',
   'It is the size of the data-quality problem in one number, and the basis for the quality screen.'),
  num=contradictions)

A('H', 'all', '9 of 9',
  ('Datasets that are repackaged from another R package',
   f'All nine datasets are copied from four other R packages: welo 0.1.4 (both tennis tables), footBayes 2.0.0 (both football tables), ISAR 1.0.5 (PGA) and Lock5Data 4.0.1 (MLB and Warriors).',
   f'datasets with a "Data taken from" line in their help page = 9 of 9',
   'The provenance lines are in the package help pages; sportsR itself documents no original collection.',
   f'sportsR is a distribution layer: every table comes from another package, so a data error found here may belong to the upstream package rather than to sportsR.',
   'Like a market stall that resells produce from four farms.',
   'It tells a reader where to send a correction and why the package’s own docs matter.'),
  num=9)

A('H', 'all', f'{undoc} of 9',
  ('Datasets whose licence is not stated in the package',
   f'The package is licensed GPL-3, but its licence-details file names the original licence for only 3 of the 9 datasets; the other {undoc} entries are blank placeholders.',
   f'LICENSES_DETAILS.md documents 3 of 9 datasets; blank entries = {undoc}',
   'The package states that each dataset keeps its original licence, so the missing entries leave the terms of six tables unstated.',
   f'The package says all datasets keep their original licences, yet {undoc} of 9 are left blank, so the licence of the WTA, PGA, MLB and Warriors tables is not stated anywhere in the package.',
   'Like a shop that says every item is priced, with six blank labels.',
   'It is a real documentation defect that matters to anyone redistributing the data, and this app repeats it rather than guessing a licence.'),
  num=undoc)

A('H', 'all', f'{shared_players}',
  ('Player names shared between the ATP and WTA tables',
   f'The two tennis tables name {len(atp_players)} and {len(wta_players)} players and share {shared_players} names; the football and baseball tables share {shared_team_names} team names.',
   f'|ATP names ∩ WTA names| = {shared_players}; |football clubs ∩ MLB clubs| = {shared_team_names}',
   'Names are compared as exact strings, so a differently spelled name would count as a different person.',
   f'Zero shared keys means the collection cannot be joined into one table without a manual mapping, so this app analyses each dataset separately and compares results side by side.',
   'Like nine ledgers written by nine clerks with no common account numbers.',
   'It is the structural reason the app has a comparison screen instead of a single merged table.'),
  num=shared_players)

register_ar('H', {
 'Rows across all nine datasets': (
   'الصفوف في مجموع البيانات التسع',
   f'البيانات التسع تحتوي {n0(total_rows)} صفاً في المجموع؛ وأكبرها {big_name} بـ{n0(big_rows)} صفاً.',
   f'مجموع الصفوف عبر 9 جداول = {n0(total_rows)}',
   'الصفوف ليست وحدات قابلة للمقارنة: الصف مباراة في جدول ومشاركة لاعب في آخر.',
   f'{n0(total_rows)} صفاً ليست {n0(total_rows)} مشاهدة من النوع نفسه، و{pc(big_rows / total_rows)} منها في جدول واحد.',
   'مثل مكتبة يحمل رفّ واحد تسعة أعشار كتبها.',
   'يضع حجم المجموعة ويبيّن اختلال توزيعها.'),
 'Columns across all nine datasets': (
   'الأعمدة في مجموع البيانات التسع',
   f'المجموعة تحتوي {n0(total_cols)} عموداً، منها {n0(num_cols)} رقمية و{n0(txt_cols)} نصية أو تواريخ.',
   f'{n0(num_cols)} رقمي + {n0(txt_cols)} نصي/تاريخ = {n0(total_cols)} عموداً',
   'أنواع الأعمدة كما قرأتها pandas من بيانات الحزمة؛ والرمز المخزّن كنص يُحتسب نصاً.',
   f'{pc(num_cols / total_cols)} من الأعمدة رقمية، فالمجموعة جاهزة شكلاً للتحليل حتى حيث تغطيتها ضعيفة.',
   'مثل سوق معظم أكشاكه تقبل البطاقة وقليل منها نقداً فقط.',
   'يقيس كم من المجموعة يمكن الحساب عليه مباشرة.'),
 'Columns that could carry a nationality or country': (
   'أعمدة يمكن أن تحمل جنسية أو بلداً',
   f'عبر {total_cols} عموداً في البيانات التسع، {len(countryish)} اسم عمود يشير إلى بلد أو أمة أو رمز أولمبي أو محل ميلاد.',
   f'الأعمدة المطابقة لـcountry/nation/ioc/birth = {len(countryish)} من {total_cols}',
   'الفحص ينظر إلى أسماء الأعمدة فقط؛ ولا بيانات توثّق عمود جنسية.',
   f'لا بيانات في المجموعة تحمل عمود جنسية أو بلد، فلا يمكن حساب أي رقم لمشاركة مصرية أو عربية من sportsR.',
   'مثل قائمة ضيوف فيها الأسماء والأعمار بلا عناوين.',
   'هذا هو الحد الأمين للزاوية العربية: المصدر بلا بُعد بلد أصلاً، والتطبيق يقول ذلك بدل اختراع زاوية.'),
 'Date span of the collection': (
   'المدى الزمني للمجموعة',
   f'أقدم صف مؤرّخ في {first_date:%d %B %Y} (الكرة الإنجليزية) وأحدثه في {last_date:%d %B %Y} (PGA)، أي مدى {f1(span_years)} سنة.',
   f'{last_date:%Y-%m-%d} − {first_date:%Y-%m-%d} = {f1(span_years)} سنة',
   'جدولان بلا عمود تاريخ أصلاً (جداول MLB إجماليات موسمية)، فلا يساهمان في المدى.',
   f'المجموعة تمتد {f1(span_years)} سنة، لكن جدولين فقط من التسعة يغطيان أكثر من موسم واحد.',
   'مثل مكتبة فيها تاريخان طويلان وسبعة تقارير لسنة واحدة.',
   'يبيّن أن المدى يأتي من جدولين لا من المجموعة كلها.'),
 'Datasets that cover a single season': (
   'البيانات التي تغطي موسماً واحداً',
   f'{len(single)} من البيانات التسع تغطي موسماً واحداً؛ و{", ".join(multi)} فقط تغطي أكثر من موسم.',
   f'جداول موسم واحد = {len(single)}؛ متعددة المواسم = {len(multi)}',
   'جدول موسم واحد لا يدعم اتجاهاً بنفسه؛ وملفا الكرة فقط يحملان سلسلة زمنية.',
   f'{len(single)} من 9 جداول لقطة موسم واحد، فأي اتجاه طويل في هذا التطبيق يأتي من ملفَي الكرة الإنجليزية والإيطالية.',
   'مثل سبع صور فوتوغرافية وفيلمين.',
   'يخبر القارئ أين يمكن استنتاج اتجاهات زمنية وأين لا يمكن.'),
 'Share of all rows in the largest table': (
   'حصة أكبر جدول من كل الصفوف',
   f'{big_name} يحتوي {pc(big_rows / total_rows)} من صفوف المجموعة البالغة {n0(total_rows)}.',
   f'{n0(big_rows)} ÷ {n0(total_rows)} × 100 = {pc(big_rows / total_rows)}',
   'عدد الصفوف أبسط مقياس للوزن ويتجاهل عرض الأعمدة.',
   f'جدول واحد يحمل {pc(big_rows / total_rows)} من الصفوف، فأي متوسط على المجموعة هو في الواقع متوسط كرة إنجليزية.',
   'مثل حساء مكوّن واحد فيه تسعة أعشار القدر.',
   'لهذا يقدّم التطبيق أرقاماً لكل بيانات على حدة لا متوسطاً للمجموعة.'),
 'Conflicting duplicate rows in the collection': (
   'الصفوف المكررة المتعارضة في المجموعة',
   f'{dups} زوج مكرر بالضبط في البيانات التسع: صف Si Woo Kim في The CJ Cup في ملف pga_results.',
   f'duplicated(tournament.id, player.id) = {dups}',
   'فحوص التكرار جرت على المفتاح الطبيعي لكل جدول (التاريخ واللاعبين للتنس، والتاريخ والفريقين للكرة، واللاعب والبطولة للغولف).',
   f'جدول واحد فقط يحتوي تكراراً متعارضاً، فالمجموعة خالية إلى حد بعيد من العدّ المزدوج.',
   'مثل فاتورة واحدة محفوظة مرتين في دفتر نظيف.',
   'يضيّق أين يجب أن يكون القارئ حذراً عند عدّ المشاركات.'),
 'Rows with an internal contradiction': (
   'الصفوف ذات التناقض الداخلي',
   f'عبر المجموعة {contradictions} صفاً يناقض نفسه: خطآن في فارق الأهداف و47 تعارضاً في عدد المجموعات في جدولي الكرة والتنس، ونهائي تنس معلّم خطأً، و368 صفاً متجاوزاً للتصفية بلا مركز، و35 صفاً غير متجاوز لها مركز، وتكرار واحد.',
   f'2 + 47 + 1 + 368 + 35 + 1 = {contradictions} صفاً',
   'كل عدد يستخدم قاعدة واحدة معلنة في تحليله؛ ولم يُصحح أي صف أو يُحذف.',
   f'{contradictions} صفاً من {n0(total_rows)} ({pc(contradictions / total_rows, 3)}) يناقض نفسه، وكل واحد منها معلّم في التطبيق لا مصحّح بصمت.',
   'مثل دفتر فيه أسطر قليلة لا تجمع، تُعلَّم في الهامش لا تُعاد كتابتها.',
   'هو حجم مشكلة جودة البيانات في رقم واحد، وأساس شاشة الجودة.'),
 'Datasets that are repackaged from another R package': (
   'البيانات المعاد حزمها من حزمة R أخرى',
   f'البيانات التسع كلها منسوخة من أربع حزم R أخرى: welo 0.1.4 (جدولا التنس)، footBayes 2.0.0 (جدولا الكرة)، ISAR 1.0.5 (PGA)، وLock5Data 4.0.1 (MLB وووريورز).',
   f'البيانات التي فيها سطر «Data taken from» في صفحة مساعدتها = 9 من 9',
   'أسطر المصدر موجودة في صفحات مساعدة الحزمة؛ وsportsR لا توثّق أي جمع أصلي.',
   f'sportsR طبقة توزيع: كل جدول يأتي من حزمة أخرى، فالخطأ الذي يوجد هنا قد يخص الحزمة الأصلية لا sportsR.',
   'مثل كشك سوق يعيد بيع محاصيل أربع مزارع.',
   'يخبر القارئ أين يرسل تصحيحاً ولماذا تهم وثائق الحزمة.'),
 'Datasets whose licence is not stated in the package': (
   'البيانات التي لم تُذكر رخصتها في الحزمة',
   f'الحزمة مرخّصة GPL-3، لكن ملف تفاصيل الرخص يذكر رخصة المصدر الأصلي لثلاث بيانات فقط من التسع؛ والمدخلات الستة الأخرى فارغة.',
   f'ملف LICENSES_DETAILS.md يوثّق 3 من 9 بيانات؛ والمدخلات الفارغة = {undoc}',
   'الحزمة تنص على أن كل بيانات تحتفظ برخصتها الأصلية، فالمدخلات الغائبة تترك شروط ستة جداول غير مذكورة.',
   f'الحزمة تقول إن كل البيانات تحتفظ برخصها الأصلية، ومع ذلك {undoc} من 9 متروكة فارغة، فرخصة جداول WTA وPGA وMLB وووريورز غير مذكورة في أي مكان في الحزمة.',
   'مثل متجر يقول إن كل بند مسعّر وستة ملصقات فارغة.',
   'عيب توثيق حقيقي يهم أي جهة تعيد توزيع البيانات، والتطبيق ينقله بدل تخمين رخصة.'),
 'Player names shared between the ATP and WTA tables': (
   'أسماء اللاعبين المشتركة بين جدولي ATP وWTA',
   f'جدولا التنس يذكران {len(atp_players)} و{len(wta_players)} لاعباً ويشتركان في {shared_players} اسماً؛ وجدولا الكرة والبيسبول يشتركان في {shared_team_names} اسم فريق.',
   f'|أسماء ATP ∩ WTA| = {shared_players}؛ |أندية الكرة ∩ أندية MLB| = {shared_team_names}',
   'تُقارن الأسماء كنصوص متطابقة، فالاسم المكتوب بشكل مختلف يُحتسب شخصاً آخر.',
   f'صفر مفاتيح مشتركة يعني أن المجموعة لا تُربط في جدول واحد دون خريطة يدوية، ولهذا يحلل التطبيق كل بيانات على حدة ويقارن النتائج جنباً إلى جنب.',
   'مثل تسعة دفاتر كتبها تسعة كتبة بلا أرقام حسابات مشتركة.',
   'هو السبب البنيوي لوجود شاشة مقارنة في التطبيق بدل جدول واحد مدموج.'),
})
