"""Builds the JSON payload embedded in index.html."""
import json, os, hashlib, datetime
import pandas as pd, numpy as np
import model
from text import TEXT, HELP
from model import ef, it, atp, wta, pga, m19, m24, w16, w19, n0, f1, f2, f3, pc, md5

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, 'raw')

# ---------------- datasets ----------------
def coverage(df, col=None, fmt='%Y-%m-%d'):
    if col and col in df.columns:
        s = pd.to_datetime(df[col], errors='coerce')
        return s.min().strftime(fmt), s.max().strftime(fmt)
    return None, None

META = json.load(open(os.path.join(BASE, 'build', 'extract_meta.json')))
def mrows(*keys):
    return sum(META[k]['rows'] for k in keys)
def mcols(*keys):
    return sum(META[k]['cols'] for k in keys)

DATASETS = [
 dict(key='english_football', file='english_football.csv', rows=mrows('english_football'), cols=mcols('english_football'),
      name_en='English league football 1888/89–2021/22', name_ar='الدوري الإنجليزي 1888/89–2021/22',
      sport_en='Football (association)', sport_ar='كرة القدم',
      what_en='203,956 league results for the top four tiers of the English league, one row per match, with date, season, both clubs, final score, goals, division, tier and result.',
      what_ar='203,956 نتيجة دوري في الدرجات الأربع الأولى من الكرة الإنجليزية، صف لكل مباراة، بالتاريخ والموسم والناديين والنتيجة النهائية والأهداف والدرجة والتصنيف والنتيجة.',
      cov_en='1888-09-08 to 2022-05-22, 123 seasons', cov_ar='من 1888-09-08 إلى 2022-05-22، 123 موسماً',
      prov_en='Data taken from the footBayes package version 2.0.0 (dataset "england"), renamed; licence GPL-2 as stated in the package licence file.',
      prov_ar='البيانات مأخوذة من حزمة footBayes إصدار 2.0.0 (البيانات «england») بعد تغيير الاسم؛ ورخصتها GPL-2 كما ورد في ملف الرخص بالحزمة.',
      country_en='No nationality or country field. Club names are the only geographic signal.', country_ar='لا يوجد حقل جنسية أو بلد. أسماء الأندية هي الإشارة الجغرافية الوحيدة.'),
 dict(key='italian_football', file='italian_football.csv', rows=mrows('italian_football'), cols=mcols('italian_football'),
      name_en='Italian Serie A 1929/30–2021/22', name_ar='الدوري الإيطالي (سيري آ) 1929/30–2021/22',
      sport_en='Football (association)', sport_ar='كرة القدم',
      what_en='27,684 Serie A results, one row per match, with date, season, both clubs, final score and goals.',
      what_ar='27,684 نتيجة في سيري آ، صف لكل مباراة، بالتاريخ والموسم والناديين والنتيجة والأهداف.',
      cov_en='1929-10-06 to 2022-05-22, 91 seasons, war seasons missing', cov_ar='من 1929-10-06 إلى 2022-05-22، 91 موسماً، مع غياب مواسم الحرب',
      prov_en='Data taken from the footBayes package version 2.0.0 (dataset "italy"), renamed; licence GPL-2 as stated in the package licence file.',
      prov_ar='البيانات مأخوذة من حزمة footBayes إصدار 2.0.0 (البيانات «italy») بعد تغيير الاسم؛ ورخصتها GPL-2 كما ورد في ملف الرخص بالحزمة.',
      country_en='No nationality or country field.', country_ar='لا يوجد حقل جنسية أو بلد.'),
 dict(key='atp_matches_2019', file='atp_matches_2019.csv', rows=mrows('atp_matches_2019'), cols=mcols('atp_matches_2019'),
      name_en='ATP men’s tour 2019', name_ar='جولة ATP للرجال 2019',
      sport_en='Tennis', sport_ar='تنس',
      what_en='2,610 men’s tour match results: tournament, date, surface, round, winner and loser, both rankings and ranking points, set scores, status, and pre-match Bet365 and Pinnacle prices.',
      what_ar='2,610 نتيجة مباراة في جولة الرجال: البطولة والتاريخ والأرضية والدور والفائز والخاسر وتصنيف كل لاعب ونقاطه ونتائج المجموعات والحالة وأسعار Bet365 وPinnacle قبل المباراة.',
      cov_en='2018-12-31 to 2019-11-17, 66 tournaments', cov_ar='من 2018-12-31 إلى 2019-11-17، 66 بطولة',
      prov_en='Data taken from the welo package version 0.1.4 (dataset "atp_2019"), renamed; licence GPL-3 as stated in the package licence file.',
      prov_ar='البيانات مأخوذة من حزمة welo إصدار 0.1.4 (البيانات «atp_2019») بعد تغيير الاسم؛ ورخصتها GPL-3 كما ورد في ملف الرخص.',
      country_en='No nationality or country field: the upstream tennis tables usually carry IOC codes, this copy does not.', country_ar='لا يوجد حقل جنسية أو بلد: جداول التنس الأصلية تحمل عادة رموزاً أولمبية، وهذه النسخة لا تحملها.'),
 dict(key='wta_matches_2019', file='wta_matches_2019.csv', rows=mrows('wta_matches_2019'), cols=mcols('wta_matches_2019'),
      name_en='WTA women’s tour 2019', name_ar='جولة WTA للسيدات 2019',
      sport_en='Tennis', sport_ar='تنس',
      what_en='2,472 women’s tour match results with the same fields as the men’s file, minus the Pinnacle prices.',
      what_ar='2,472 نتيجة مباراة في جولة السيدات بالحقول نفسها كملف الرجال، دون أسعار Pinnacle.',
      cov_en='2018-12-30 to 2019-11-03, 58 tournaments', cov_ar='من 2018-12-30 إلى 2019-11-03، 58 بطولة',
      prov_en='Data taken from the welo package version 0.1.4, renamed. No licence is stated for this dataset in the package licence file.',
      prov_ar='البيانات مأخوذة من حزمة welo إصدار 0.1.4 بعد تغيير الاسم. ولا تذكر رخصة هذه البيانات في ملف الرخص بالحزمة.',
      country_en='No nationality or country field.', country_ar='لا يوجد حقل جنسية أو بلد.'),
 dict(key='pga_results', file='pga_results.csv', rows=mrows('pga_results'), cols=mcols('pga_results'),
      name_en='PGA Tour 2022 season (player-event rows)', name_ar='جولة PGA موسم 2022 (صفوف لاعب–بطولة)',
      sport_en='Golf', sport_ar='غولف',
      what_en='3,676 player-event rows for 32 events: strokes, par, rounds, cut flag, finishing position, DraftKings/FanDuel/SuperDraft fantasy points and strokes gained by category, plus course, date and purse.',
      what_ar='3,676 صفاً لكل لاعب في بطولة عبر 32 بطولة: الضربات والبار والجولات وعلم التصفية ومركز النهاية ونقاط الفانتازي والضربات المكتسبة حسب الفئة، مع الملعب والتاريخ والجائزة.',
      cov_en='2021-09-20 to 2022-06-05, all rows labelled season 2022', cov_ar='من 2021-09-20 إلى 2022-06-05، وكل الصفوف مسمّاة موسم 2022',
      prov_en='Data taken from the ISAR package version 1.0.5, renamed. No licence is stated for this dataset in the package licence file.',
      prov_ar='البيانات مأخوذة من حزمة ISAR إصدار 1.0.5 بعد تغيير الاسم. ولا تذكر رخصة هذه البيانات في ملف الرخص بالحزمة.',
      country_en='No nationality or country field.', country_ar='لا يوجد حقل جنسية أو بلد.'),
 dict(key='mlb_teams', file='mlb_teams_2019.csv / mlb_teams_2024.csv', rows=mrows('mlb_teams_2019', 'mlb_teams_2024'), cols=mcols('mlb_teams_2019', 'mlb_teams_2024'),
      name_en='MLB team seasons 2019 and 2024', name_ar='مواسم أندية MLB 2019 و2024',
      sport_en='Baseball', sport_ar='بيسبول',
      what_en='Two 30-row tables of season totals per club: wins, runs, hits, doubles, triples, home runs, RBI, steals, walks, strikeouts and batting average.',
      what_ar='جدولان من 30 صفاً لكل نادٍ بإجماليات الموسم: انتصارات ونقاط وضربات وثنائيات وثلاثيات وهوم رن وRBI وسرقات ومشي واسترايك أوت ومتوسط ضرب.',
      cov_en='One season per table (2019 and 2024)', cov_ar='موسم واحد لكل جدول (2019 و2024)',
      prov_en='Both tables are taken from the Lock5Data package version 4.0.1. No licence is stated for them in the package licence file.',
      prov_ar='الجدولان مأخوذان من حزمة Lock5Data إصدار 4.0.1. ولا تذكر رخصتهما في ملف الرخص بالحزمة.',
      country_en='No nationality or country field; clubs are identified by US city names.', country_ar='لا يوجد حقل جنسية أو بلد؛ والأندية معروفة بأسماء مدن أمريكية.'),
 dict(key='warriors', file='warriors_2016.csv / warriors_2019.csv', rows=mrows('warriors_2016', 'warriors_2019'), cols=mcols('warriors_2016', 'warriors_2019'),
      name_en='Golden State Warriors 2015/16 and 2018/19 game logs', name_ar='سجلات مباريات غولدن ستايت ووريورز 2015/16 و2018/19',
      sport_en='Basketball', sport_ar='كرة سلة',
      what_en='Two 82-row game logs for one NBA club: opponent, home or away, result, points for and against, and the full box score for both sides.',
      what_ar='سجلان من 82 مباراة لنادٍ واحد في NBA: الخصم والأرض والنتيجة والنقاط مع وضد، وصندوق الإحصاء الكامل للفريقين.',
      cov_en='2015-10-27 to 2016-04-13 and 2018-10-16 to 2019-04-10', cov_ar='من 2015-10-27 إلى 2016-04-13 ومن 2018-10-16 إلى 2019-04-10',
      prov_en='Both logs are taken from the Lock5Data package version 4.0.1. No licence is stated for them in the package licence file.',
      prov_ar='السجلان مأخوذان من حزمة Lock5Data إصدار 4.0.1. ولا تذكر رخصتهما في ملف الرخص بالحزمة.',
      country_en='No nationality or country field.', country_ar='لا يوجد حقل جنسية أو بلد.'),
]

# ---------------- quality issues ----------------
QUALITY = [
 dict(id='Q1', sev='error', ds='english_football', rows=2,
   en=('Goal difference disagrees with the score', 'Two rows have a goaldif value that is not hgoal − vgoal: Huddersfield Town 4-1 Newport County (1981-01-10, goaldif 2) and Northampton Town 2-0 Chesterfield (1991-03-23, goaldif 1).'),
   ar=('فارق الأهداف يخالف النتيجة', 'صفان فيهما goaldif لا يساوي hgoal − vgoal: هيدرسفيلد 4-1 نيوبورت (1981-01-10، فارق 2) ونورثهامبتون 2-0 تشيسترفيلد (1991-03-23، فارق 1).'),
   hen='The app recomputes the difference from the goal columns everywhere and leaves both rows untouched.', har='التطبيق يعيد حساب الفارق من عمودي الهدفين في كل مكان ويترك الصفين كما هما.'),
 dict(id='Q2', sev='gap', ds='english_football', rows=35,
   en=('Season-and-tier groups short of a full round-robin', '35 of 401 season-and-tier groups hold fewer matches than teams × (teams − 1). Most are the 1952–57 third tier, which was split North and South; the last two seasons are curtailed by the pandemic.'),
   ar=('مجموعات (موسم × درجة) أقل من دوري كامل', '35 من 401 مجموعة تحتوي مباريات أقل من الأندية × (الأندية − 1). معظمها الدرجة الثالثة 1952–57 التي انقسمت شمالاً وجنوباً؛ وآخر موسمين مبتوران بسبب الجائحة.'),
   hen='Every per-season total is reported with its match count, and the split seasons are named rather than pooled.', har='كل إجمالي موسمي يُذكر مع عدد مبارياته، والمواسم المنقسمة تُسمّى بدل دمجها.'),
 dict(id='Q3', sev='gap', ds='english_football', rows=1772,
   en=('The 2019/20 season stops early', '2019/20 holds 1,772 matches against 2,036 in 2018/19 and 2020/21, 12.97% fewer, because tiers 3 and 4 were ended early.'),
   ar=('موسم 2019/20 يتوقف مبكراً', '2019/20 يحتوي 1,772 مباراة مقابل 2,036 في 2018/19 و2020/21، أي أقل بنسبة 12.97%، لأن الدرجتين 3 و4 أُنهيتا مبكراً.'),
   hen='Per-season rates are used for trends, and 2019/20 is labelled incomplete wherever it appears.', har='تُستخدم المعدلات الموسمية للاتجاهات، ويُعلَّم 2019/20 بأنه غير كامل أينما ظهر.'),
 dict(id='Q4', sev='gap', ds='english_football', rows=11,
   en=('War seasons are absent', 'Eleven season labels between 1888 and 2021 have no rows: the First World War years and 1939/40 to 1945/46.'),
   ar=('مواسم الحرب غائبة', 'أحد عشر موسماً بين 1888 و2021 بلا صفوف: سنوات الحرب العالمية الأولى و1939/40 إلى 1945/46.'),
   hen='Time series break at the gaps; nothing is interpolated across them.', har='السلاسل الزمنية تنقطع عند الفجوات، ولا يُستكمل شيء تقديراً.'),
 dict(id='Q5', sev='error', ds='italian_football', rows=348,
   en=('The 1945/46 season is structurally different', 'It holds 348 matches with 25 home clubs because the championship was split into northern and southern groups, so a double round-robin expectation does not apply.'),
   ar=('موسم 1945/46 مختلف بنيوياً', 'يحتوي 348 مباراة بـ25 نادياً مضيفاً لأن البطولة انقسمت إلى مجموعتين شمالية وجنوبية، فمعادلة الذهاب والعودة لا تنطبق.'),
   hen='Flagged in the analysis and excluded from round-robin completeness checks.', har='معلّم في التحليل ومستبعد من فحوص اكتمال الدوري.'),
 dict(id='Q6', sev='gap', ds='italian_football', rows=760,
   en=('Three post-war seasons are short', '1946/47 holds 370 of 380 matches and 1947/48 holds 390 of 462, so their totals are not comparable with a modern season.'),
   ar=('ثلاثة مواسم بعد الحرب ناقصة', '1946/47 يحتوي 370 من 380 مباراة و1947/48 يحتوي 390 من 462، فإجمالياتهما لا تُقارن بموسم حديث.'),
   hen='Reported with expected counts; rates rather than totals are compared.', har='تُذكر مع الأعداد المتوقعة، وتُقارن المعدلات لا الإجماليات.'),
 dict(id='Q7', sev='error', ds='atp_matches_2019', rows=1,
   en=('A played final is labelled "Sched"', 'The 2019 US Open final, Nadal against Medvedev on 2019-09-08, is marked scheduled although five set scores are recorded.'),
   ar=('نهائي لُعب مسجّل «Sched»', 'نهائي أمريكا المفتوحة 2019، نادال ضد ميدفيديف في 2019-09-08، مسجّل كمجدول مع أن خمس نتائج مجموعات موجودة.'),
   hen='The row is kept and flagged; the status column is never used alone to filter completed matches.', har='الصف محفوظ ومعلّم، ولا يُستخدم عمود الحالة وحده لتصفية المباريات المكتملة.'),
 dict(id='Q8', sev='inconsistency', ds='atp_matches_2019', rows=1,
   en=('One match is "Awarded"', 'Ruud against Kyrgios at the 2019 Italian Open is marked awarded with one set each; it counts as a win in every win-rate figure.'),
   ar=('مباراة واحدة «Awarded»', 'رود ضد كيرغيوس في روما 2019 مسجّلة كمنوحة بمجموعة لكل لاعب؛ وتُحتسب فوزاً في كل نسب الفوز.'),
   hen='Kept, flagged, and named in the win-rate analysis that it affects.', har='محفوظة ومعلّمة ومذكورة في تحليل نسب الفوز الذي تتأثر به.'),
 dict(id='Q9', sev='inconsistency', ds='atp_matches_2019', rows=68,
   en=('Set scores and set counts disagree', '68 rows have a Wsets + Lsets total that does not equal the number of printed set scores, mostly retirements with partial sets.'),
   ar=('نتائج المجموعات وعددها متعارضان', '68 صفاً مجموع Wsets + Lsets فيها لا يساوي عدد نتائج المجموعات المطبوعة، وأغلبها انسحابات بمجموعات جزئية.'),
   hen='Set counts are recomputed from the printed scores; the Wsets column is not trusted alone.', har='تُعاد حساب أعداد المجموعات من النتائج المطبوعة، ولا يُوثق بعمود Wsets وحده.'),
 dict(id='Q10', sev='gap', ds='atp_matches_2019', rows=87,
   en=('The "2019" season starts in December 2018', '87 ATP matches and 41 WTA matches in the files were played in December 2018, because the tour season starts before the calendar year.'),
   ar=('موسم «2019» يبدأ في ديسمبر 2018', '87 مباراة ATP و41 مباراة WTA في الملفين لُعبت في ديسمبر 2018، لأن موسم الجولة يبدأ قبل السنة الميلادية.'),
   hen='Slicing by season, never by calendar year; the start dates are printed in the app.', har='التقطيع بالموسم لا بالسنة الميلادية، وتواريخ البداية مطبوعة في التطبيق.'),
 dict(id='Q11', sev='inconsistency', ds='wta_matches_2019', rows=88,
   en=('Retirements are frequent and uneven', '88 WTA matches ended in retirement (3.56%) against 57 on the ATP tour (2.18%), so match-length averages depend on the exclusion rule.'),
   ar=('الانسحابات متكررة وغير متكافئة', '88 مباراة WTA انتهت بانسحاب (3.56%) مقابل 57 في ATP (2.18%)، فمتوسطات طول المباراة تعتمد على قاعدة الاستبعاد.'),
   hen='Averages are reported with the rule stated (walkovers count as zero sets).', har='تُذكر المتوسطات مع القاعدة (المباريات بلا لعب تُحتسب صفر مجموعات).'),
 dict(id='Q12', sev='error', ds='pga_results', rows=2,
   en=('One conflicting duplicate', 'Si Woo Kim appears twice at The CJ Cup (2021-10-17), once with Finish 76 and once with T32, with identical strokes.'),
   ar=('تكرار متعارض واحد', 'Si Woo Kim يظهر مرتين في The CJ Cup (2021-10-17)، مرة بنهاية 76 ومرة بـT32، بالضربات نفسها.'),
   hen='Both rows are kept and the conflict is reported; entry counts are given with and without the duplicate.', har='الصفان محفوظان والتعارض مبلَّغ عنه، وعدد المشاركات يُذكر مع التكرار وبدونه.'),
 dict(id='Q13', sev='gap', ds='pga_results', rows=403,
   en=('Finishing positions are missing or contradictory', '368 entries flagged as making the cut have no Finish value, and 35 entries flagged as missing the cut carry a Finish other than CUT.'),
   ar=('مواضع النهاية غائبة أو متعارضة', '368 مشاركة متجاوزة للتصفية بلا قيمة Finish، و35 مشاركة غير متجاوزة تحمل Finish غير CUT.'),
   hen='Finishing positions are used only where present, with the count of dropped rows printed.', har='تُستخدم مواضع النهاية حيث توجد فقط، مع طباعة عدد الصفوف المستبعدة.'),
 dict(id='Q14', sev='gap', ds='pga_results', rows=1,
   en=('One event has no winner row', 'One of the 32 events has no row with finishing position 1, so a complete winners list cannot be produced from this file.'),
   ar=('بطولة بلا صف فائز', 'واحدة من 32 بطولة لا تحتوي صفاً بمركز 1، فلا يمكن استخراج قائمة فائزين كاملة من هذا الملف.'),
   hen='Stated in the app; no winner is inferred.', har='مذكور في التطبيق، ولا يُستنتج أي فائز.'),
 dict(id='Q15', sev='gap', ds='pga_results', rows=2021,
   en=('The season label is not the calendar year', 'Every row is labelled season 2022 but the events run from September 2021, because the PGA season spans two calendar years.'),
   ar=('تسمية الموسم ليست السنة الميلادية', 'كل صف مسمّى موسم 2022 لكن البطولات تبدأ في سبتمبر 2021، لأن موسم PGA يمتد على سنتين.'),
   hen='Date filters are stated explicitly in the app instead of relying on the season label.', har='مرشحات التاريخ معلنة صراحة في التطبيق بدل الاعتماد على تسمية الموسم.'),
 dict(id='Q16', sev='inconsistency', ds='mlb_teams', rows=60,
   en=('Club keys differ between the two MLB tables', '2019 uses three-letter codes (ARI, ATL) and 2024 full names (Arizona Diamondbacks), so no club name matches across the two tables.'),
   ar=('مفاتيح الأندية مختلفة بين جدولي MLB', '2019 يستخدم رموزاً من ثلاثة أحرف (ARI، ATL) و2024 أسماء كاملة (Arizona Diamondbacks)، فلا يتطابق أي اسم نادٍ بين الجدولين.'),
   hen='No cross-season club join is attempted; comparisons are league totals only.', har='لا يُجرى ربط أندية بين الموسمين؛ والمقارنات إجماليات دوري فقط.'),
 dict(id='Q17', sev='error', ds='mlb_teams', rows=60,
   en=('Wins sum one short of a full season', 'Both tables sum to 2,429 wins against 2,430 implied by 30 clubs playing 162 games, and there is no losses column to locate the gap.'),
   ar=('مجموع الانتصارات أقل بواحد من موسم كامل', 'الجدولان يجمعان 2,429 فوزاً مقابل 2,430 متوقعة من 30 نادياً بـ162 مباراة، ولا يوجد عمود خسائر لتحديد الفرق.'),
   hen='Reported as unresolvable inside the source; nothing is adjusted.', har='يُبلَّغ عنه كأمر غير قابل للحل داخل المصدر، ولا يُعدَّل شيء.'),
 dict(id='Q18', sev='gap', ds='mlb_teams', rows=60,
   en=('Batting average cannot be checked', 'The tables carry BattingAvg but no at-bats, so the average cannot be recomputed from the file.'),
   ar=('متوسط الضرب لا يمكن فحصه', 'الجدولان يحملان BattingAvg دون محاولات الضرب، فلا يمكن إعادة حساب المتوسط من الملف.'),
   hen='Compared across seasons only, and labelled unverifiable inside the file.', har='يُقارن بين الموسمين فقط، ويُعلَّم بأنه غير قابل للتحقق داخل الملف.'),
 dict(id='Q19', sev='gap', ds='all', rows=240622,
   en=('No country dimension anywhere', 'None of the 216 columns in the nine datasets is a nationality, country or IOC field, so no Egyptian or Arab participation figure can be computed.'),
   ar=('لا بُعد بلد في أي بيانات', 'لا يوجد بين 216 عموداً في البيانات التسع أي حقل جنسية أو بلد أو رمز أولمبي، فلا يمكن حساب أي رقم لمشاركة مصرية أو عربية.'),
   hen='Stated on the overview and sources screens; the only geographic signal (four Welsh club names) is labelled as inferred from names.', har='مذكور في شاشتي النظرة العامة والمصادر؛ والإشارة الجغرافية الوحيدة (أسماء أربعة أندية ويلزية) معلّمة كاستنتاج من الأسماء.'),
 dict(id='Q20', sev='gap', ds='all', rows=6,
   en=('Six datasets have no stated licence', 'The package says every dataset keeps its original licence, but LICENSES_DETAILS.md leaves six of nine entries blank, so the terms of the WTA, PGA, MLB and Warriors tables are not stated.'),
   ar=('ست بيانات بلا رخصة مذكورة', 'الحزمة تقول إن كل بيانات تحتفظ برخصتها الأصلية، لكن LICENSES_DETAILS.md يترك ستة مدخلات من تسعة فارغة، فشروط جداول WTA وPGA وMLB وووريورز غير مذكورة.'),
   hen='The licence is quoted exactly as published, blank entries included; no licence is guessed.', har='تُنقل الرخصة كما نُشرت تماماً، بما فيها المدخلات الفارغة، ولا تُخمَّن أي رخصة.'),
]

# ---------------- series ----------------
ef_seas = ef.groupby('Season').agg(n=('home', 'size'), gpg=('totgoal', 'mean'), hw=('result', lambda s: (s == 'H').mean()))
it_seas = it.groupby('Season').apply(lambda d: pd.Series({'n': len(d), 'gpg': d.totgoal.mean(), 'hw': (d.res == 'H').mean()}))
ef_dec = ef.groupby('decade').agg(n=('home', 'size'), gpg=('totgoal', 'mean'), hw=('result', lambda s: (s == 'H').mean()), dr=('result', lambda s: (s == 'D').mean()))
it_dec = it.groupby('decade').apply(lambda d: pd.Series({'n': len(d), 'gpg': d.totgoal.mean(), 'hw': (d.res == 'H').mean(), 'dr': (d.res == 'D').mean()}))
atp_m = atp.dt.dt.month.value_counts().reindex(range(1, 13)).fillna(0).astype(int)
wta_m = wta.dt.dt.month.value_counts().reindex(range(1, 13)).fillna(0).astype(int)
pga_ev = pga.groupby('tournament.name').agg(n=('strokes', 'size'), toPar=('toPar', 'mean'), purse=('purse', 'first'), dt=('dt', 'min')).sort_values('dt')
tier = ef.groupby('tier').agg(n=('home', 'size'), gpg=('totgoal', 'mean'), hw=('result', lambda s: (s == 'H').mean()), dr=('result', lambda s: (s == 'D').mean()))

def bucket(g):
    g = abs(g)
    if g <= 5: return '1-5'
    if g <= 15: return '6-15'
    if g <= 40: return '16-40'
    if g <= 100: return '41-100'
    return '101+'
for d in (atp, wta):
    d['gb'] = d.gap.apply(bucket)
    d['better_won'] = d.WRank < d.LRank
BUCKETS = ['1-5', '6-15', '16-40', '41-100', '101+']
buck_atp = atp.groupby('gb').apply(lambda d: pd.Series({'n': len(d), 'better': d.better_won.mean()})).reindex(BUCKETS)
buck_wta = wta.groupby('gb').apply(lambda d: pd.Series({'n': len(d), 'better': d.better_won.mean()})).reindex(BUCKETS)

# fit P(better-ranked wins) = 1/(1+exp(-(a + b*ln(1+|gap|)))) by weighted least squares on bucket logits
BUCKETS_MID = {'1-5': 3, '6-15': 10, '16-40': 27, '41-100': 65, '101+': 150}
def fit(df):
    df = df.copy()
    df['gb'] = df.gap.apply(bucket)
    xs, ys, ws = [], [], []
    for bkt, mid in BUCKETS_MID.items():
        d = df[df.gb == bkt]
        if len(d) < 20:
            continue
        p = float(d.better_won.mean())
        p = min(max(p, 1e-3), 1 - 1e-3)
        xs.append(np.log1p(mid)); ys.append(np.log(p / (1 - p))); ws.append(len(d))
    xs = np.array(xs); ys = np.array(ys); ws = np.array(ws, dtype=float)
    W = np.diag(ws)
    X = np.column_stack([np.ones_like(xs), xs])
    beta = np.linalg.solve(X.T @ W @ X, X.T @ W @ ys)
    return float(beta[0]), float(beta[1])

ATP_FIT = fit(atp); WTA_FIT = fit(wta)

# measured champion seeds in the 2019 ATP file: winner of each final and that player's rank
_finals = atp[atp.Round == 'The Final']
_top4 = float((_finals.WRank <= 4).mean()) if len(_finals) else None
_top8 = float((_finals.WRank <= 8).mean()) if len(_finals) else None

SERIES = {
 'ef_gpg': {'x': [int(s) for s in ef_seas.index], 'y': [round(float(v), 4) for v in ef_seas.gpg], 'n': [int(v) for v in ef_seas.n]},
 'ef_hw': {'x': [int(s) for s in ef_seas.index], 'y': [round(float(v), 4) for v in ef_seas.hw]},
 'it_gpg': {'x': [int(s) for s in it_seas.index], 'y': [round(float(v), 4) for v in it_seas.gpg], 'n': [int(v) for v in it_seas.n]},
 'it_hw': {'x': [int(s) for s in it_seas.index], 'y': [round(float(v), 4) for v in it_seas.hw]},
 'ef_dec': {'x': [int(i) for i in ef_dec.index], 'gpg': [round(float(v), 3) for v in ef_dec.gpg], 'hw': [round(float(v), 4) for v in ef_dec.hw], 'dr': [round(float(v), 4) for v in ef_dec.dr], 'n': [int(v) for v in ef_dec.n]},
 'it_dec': {'x': [int(i) for i in it_dec.index], 'gpg': [round(float(v), 3) for v in it_dec.gpg], 'hw': [round(float(v), 4) for v in it_dec.hw], 'dr': [round(float(v), 4) for v in it_dec.dr], 'n': [int(v) for v in it_dec.n]},
 'atp_month': {'x': list(range(1, 13)), 'y': [int(v) for v in atp_m]},
 'wta_month': {'x': list(range(1, 13)), 'y': [int(v) for v in wta_m]},
 'nba': {'g': list(range(1, 83)), 'pts16': [int(v) for v in w16.Points], 'opp16': [int(v) for v in w16.OppPoints],
         'pts19': [int(v) for v in w19.Points], 'opp19': [int(v) for v in w19.OppPoints]},
 'pga_ev': {'labels': [str(i) for i in pga_ev.index], 'toPar': [round(float(v), 2) for v in pga_ev.toPar], 'n': [int(v) for v in pga_ev.n], 'purse': [float(v) for v in pga_ev.purse]},
 'tier': {'labels': ['1', '2', '3', '4'], 'gpg': [round(float(tier.gpg.loc[t]), 3) for t in [1, 2, 3, 4]], 'hw': [round(float(tier.hw.loc[t]), 4) for t in [1, 2, 3, 4]], 'n': [int(tier.n.loc[t]) for t in [1, 2, 3, 4]]},
 'pga_sg': {'labels': ['putt', 'arg', 'app', 'ott', 't2g', 'total'],
            'values': [round(float(pga[c].mean()), 3) for c in ['sg_putt', 'sg_arg', 'sg_app', 'sg_ott', 'sg_t2g', 'sg_total']]},
 'buckets': {'labels': BUCKETS,
             'atp': [round(float(v), 4) if pd.notna(v) else None for v in buck_atp.better],
             'wta': [round(float(v), 4) if pd.notna(v) else None for v in buck_wta.better],
             'atp_n': [int(v) for v in buck_atp.n], 'wta_n': [int(v) for v in buck_wta.n]},
}

COMPARISON = {
 'decades': {'x': [int(i) for i in it_dec.index],
             'ef_gpg': [round(float(ef_dec.gpg.get(i, np.nan)), 3) if i in ef_dec.index else None for i in it_dec.index],
             'it_gpg': [round(float(v), 3) for v in it_dec.gpg],
             'ef_hw': [round(float(ef_dec.hw.get(i, np.nan)), 4) if i in ef_dec.index else None for i in it_dec.index],
             'it_hw': [round(float(v), 4) for v in it_dec.hw]},
 'tennis': {'labels': ['Upset rate', 'Favourite wins', 'Retirements', 'Three-set matches', 'Average sets'],
            'atp': [round(float(atp.upset.mean()), 4), round(float((np.where(atp.B365W < atp.B365L, 'W', 'L')[(atp.B365W.notna() & atp.B365L.notna()).values] == 'W').mean()), 4), round(float((atp.Comment == 'Retired').mean()), 4), round(float((atp.sets == 3).mean()), 4), round(float(atp.sets.mean()), 3)],
            'wta': [round(float(wta.upset.mean()), 4), round(float((np.where(wta.B365W < wta.B365L, 'W', 'L')[(wta.B365W.notna() & wta.B365L.notna()).values] == 'W').mean()), 4), round(float((wta.Comment == 'Retired').mean()), 4), round(float((wta.sets == 3).mean()), 4), round(float(wta.sets.mean()), 3)]},
 'mlb': {'labels': ['Runs', 'Home runs', 'Strikeouts', 'Wins'],
         'y2019': [int(m19.Runs.sum()), int(m19.HomeRuns.sum()), int(m19.Strikeouts.sum()), int(m19.Wins.sum())],
         'y2024': [int(m24.Runs.sum()), int(m24.HomeRuns.sum()), int(m24.Strikeouts.sum()), int(m24.Wins.sum())]},
 'nba': {'labels': ['Points per game', 'Opponent points per game', 'Three-point attempts', 'Three-pointers made'],
         'y2016': [round(float(w16.Points.mean()), 2), round(float(w16.OppPoints.mean()), 2), round(float(w16.FG3A.mean()), 2), round(float(w16.FG3.mean()), 2)],
         'y2019': [round(float(w19.Points.mean()), 2), round(float(w19.OppPoints.mean()), 2), round(float(w19.FG3A.mean()), 2), round(float(w19.FG3.mean()), 2)]},
}

# ---------------- simulations ----------------
_t1 = ef[(ef.Season == 2021) & (ef.tier == 1)]
_pts = {}
for _, r in _t1.iterrows():
    h, v = r['home'], r['visitor']
    _pts.setdefault(h, 0); _pts.setdefault(v, 0)
    if r['hgoal'] > r['vgoal']:
        _pts[h] += 3
    elif r['hgoal'] == r['vgoal']:
        _pts[h] += 1; _pts[v] += 1
    else:
        _pts[v] += 3
_champ_points = max(_pts.values())

SIM = {
 'tennis': {'a': ATP_FIT[0], 'b': ATP_FIT[1], 'a_wta': WTA_FIT[0], 'b_wta': WTA_FIT[1],
            'measured_upset': round(float(atp.upset.mean()), 4),
            'measured_gap': round(float(atp.gap.mean()), 2),
            'n_matches': int(len(atp)), 'n_tournaments': int(atp.Tournament.nunique()),
            'field': 32, 'measured_top4': _top4, 'measured_top8': _top8,
            'n_finals': int(len(_finals))},
 'football': {'home': round(float(ef[(ef.Season == 2021) & (ef.tier == 1)].hgoal.mean()), 4),
              'away': round(float(ef[(ef.Season == 2021) & (ef.tier == 1)].vgoal.mean()), 4),
              'measured_gpg': round(float(ef[(ef.Season == 2021) & (ef.tier == 1)].totgoal.mean()), 4),
              'measured_hw': round(float((ef[(ef.Season == 2021) & (ef.tier == 1)].result == 'H').mean()), 4),
              'measured_champion_points': int(_champ_points),
              'season': '2021/22 tier 1', 'teams': 20, 'matches_per_season': 380},
 'nba': {'fga': round(float(w16.FGA.mean()), 2), 'fg3a': round(float(w16.FG3A.mean()), 2), 'fta': round(float(w16.FTA.mean()), 2),
         'fg3': round(float(w16.FG3.mean()), 2), 'ft': round(float(w16.FT.mean()), 2), 'fg': round(float(w16.FG.mean()), 2),
         'measured_ppg': round(float(w16.Points.mean()), 2), 'measured_opp': round(float(w16.OppPoints.mean()), 2),
         'measured_fg_pct': round(float((w16.FG.sum() / w16.FGA.sum())), 4),
         'measured_3p_pct': round(float((w16.FG3.sum() / w16.FG3A.sum())), 4),
         'measured_ft_pct': round(float((w16.FT.sum() / w16.FTA.sum())), 4)},
 'pga': {'entries': int(len(pga)), 'events': int(pga['tournament.id'].nunique()),
         'mean': round(float(pga.toPar.mean()), 3), 'sd': round(float(pga.toPar.std()), 3),
         'cut_rate': round(float((pga.made_cut == 1).mean()), 4),
         'field': int(pga.groupby('tournament.name').size().median()),
         'cut_rule': 65,
         'cut_scores': [int(x) for x in pga[pga.made_cut == 1].groupby('tournament.name').toPar.max().dropna().round(0).astype(int)],
         'made_scores': [float(x) for x in pga[pga.made_cut == 1].toPar.dropna().round(1)],
         'miss_scores': [float(x) for x in pga[pga.made_cut == 0].toPar.dropna().round(1)]},
}

SOURCES = {
 'package': 'sportsR 0.1.0',
 'cran_page': 'https://cran.r-project.org/web/packages/sportsR/index.html',
 'tarball': 'https://cran.r-project.org/src/contrib/sportsR_0.1.0.tar.gz',
 'github': 'https://github.com/lightbluetitan/sportsr',
 'site': 'https://lightbluetitan.github.io/sportsr/',
 'doi': '10.32614/CRAN.package.sportsR',
 'published': '2026-08-26',
 'maintainer': 'Renzo Caceres Rossi <arenzocaceresrossi@gmail.com>',
 'licence': 'GPL-3',
 'licence_text': 'This package, sportsR, is licensed under the GNU General Public License Version 3 (GPL-3). ... The sportsR package, including all its data files (.rda) and code files, is licensed under the GNU General Public License, version 3 or later (GPL-3). (c) 2026 Renzo Caceres Rossi. All rights reserved under the GPL-3.',
 'licence_note': 'The package also states: "All datasets in this package are provided under the same licenses as their original sources." Its licence file names GPL-2 for english_football and italian_football (from footBayes) and GPL-3 for atp_matches_2019 (from welo); the other six entries are blank.',
 'citation': 'Caceres Rossi, R. (2026). sportsR: A Comprehensive Collection of Sports and Athletics Datasets. R package version 0.1.0. https://github.com/lightbluetitan/sportsr',
 'fetched': '2026-12-27',
 'md5': {n: md5(os.path.join(BASE, 'raw', 'sportsR', 'data', n + '.rda')) for n in
         ['atp_matches_2019', 'english_football', 'italian_football', 'mlb_teams_2019', 'mlb_teams_2024',
          'pga_results', 'warriors_2016', 'warriors_2019', 'wta_matches_2019']},
 'tarball_md5': md5(os.path.join(BASE, 'raw', 'sportsR_0.1.0.tar.gz')),
 'urls': [
   ('CRAN package page', 'https://cran.r-project.org/web/packages/sportsR/index.html'),
   ('Package source tarball', 'https://cran.r-project.org/src/contrib/sportsR_0.1.0.tar.gz'),
   ('Source repository', 'https://github.com/lightbluetitan/sportsr'),
   ('Package website and vignette', 'https://lightbluetitan.github.io/sportsr/'),
   ('Reference manual', 'https://cran.r-project.org/web/packages/sportsR/sportsR.pdf'),
   ('DOI', 'https://doi.org/10.32614/CRAN.package.sportsR'),
 ],
}

def build():
    import rec, sec_a, sec_b, sec_c, sec_d, sec_e, sec_f, sec_g, sec_h
    analyses = rec.finalize()
    payload = {
        'meta': {'title_en': 'sportsR: sports and athletics datasets, analysed',
                 'title_ar': 'حزمة sportsR: بيانات الرياضة والألعاب، محلَّلة',
                 'subtitle_en': 'Nine datasets from one CRAN package, rebuilt as one offline bilingual analysis tool',
                 'subtitle_ar': 'تسع بيانات من حزمة CRAN واحدة، أُعيد بناؤها أداة تحليل ثنائية اللغة تعمل دون إنترنت',
                 'version': '1.0', 'built': '2026-12-27',
                 'rows': sum(d['rows'] for d in DATASETS), 'cols': sum(d['cols'] for d in DATASETS),
                 'n_cards': len(DATASETS),
                 'n_analyses': len(analyses), 'n_sims': 4, 'n_quality': len(QUALITY),
                 'n_datasets': 9},
        'datasets': DATASETS, 'quality': QUALITY, 'series': SERIES, 'comparison': COMPARISON,
        'analyses': analyses, 'sim': SIM, 'sources': SOURCES,
        'text': TEXT, 'help': HELP,
        'sections': [{'k': k, 'ar': a, 'en': e, 'ds': d} for k, a, e, d in __import__('rec').SECTIONS],
    }
    data_sha = hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False, default=str).encode('utf-8')).hexdigest()
    vpath = os.path.join(BASE, 'build', 'verify.json')
    if os.path.exists(vpath):
        with open(vpath) as fh:
            v = json.load(fh)
        v['sha'] = data_sha
        payload['verify'] = v
    out = os.path.join(BASE, 'build', 'payload.json')
    with open(out, 'w') as fh:
        json.dump(payload, fh, ensure_ascii=False, default=lambda o: (None if pd.isna(o) else float(o)))
    print('payload written', os.path.getsize(out), 'bytes;', len(analyses), 'analyses')
    return payload

if __name__ == '__main__':
    build()
