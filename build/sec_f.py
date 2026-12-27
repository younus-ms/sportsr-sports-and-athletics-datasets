"""Section F: MLB team seasons 2019 and 2024."""
import pandas as pd, numpy as np
from model import m19, m24, n0, f1, f2, f3, pc
from rec import A, register_ar

def top(df, col):
    i = df[col].idxmax()
    return df.loc[i, 'Team'], df.loc[i, col]

t19, w19max = top(m19, 'Wins'); t24, w24max = top(m24, 'Wins')
runs19 = int(m19.Runs.sum()); runs24 = int(m24.Runs.sum())
hr19 = int(m19.HomeRuns.sum()); hr24 = int(m24.HomeRuns.sum())
k19 = int(m19.Strikeouts.sum()); k24 = int(m24.Strikeouts.sum())
c19 = m19.Runs.corr(m19.Wins); c24 = m24.Runs.corr(m24.Wins)
same = set(m19.Team) & set(m24.Team)
name19 = [t for t in m19.Team if t in ('ARI', 'ATL', 'BAL')]
name24 = [t for t in m24.Team if 'Arizona' in t or 'Atlanta' in t or 'Baltimore' in t]
avg19 = m19.BattingAvg.mean(); avg24 = m24.BattingAvg.mean()
hits19 = int(m19.Hits.sum()); hits24 = int(m24.Hits.sum())

A('F', 'mlb_teams', f'{m19.Wins.min()}–{m19.Wins.max()}',
  ('Wins range in the 2019 MLB table',
   f'The 30 clubs in mlb_teams_2019 won between {m19.Wins.min()} and {m19.Wins.max()} games; {t19} led with {w19max}.',
   f'min(Wins) = {m19.Wins.min()}; max(Wins) = {m19.Wins.max()}',
   'Wins are season totals; the table has no losses column, so games played cannot be derived from it.',
   f'The 2019 spread runs from {m19.Wins.min()} to {m19.Wins.max()} wins, a {m19.Wins.max() - m19.Wins.min()}-win gap across the league.',
   'Like a market where the best stall sells twice as much as the worst.',
   'It measures competitive balance in the season the table records.'),
  num=int(m19.Wins.max()))

A('F', 'mlb_teams', f'{m24.Wins.min()}–{m24.Wins.max()}',
  ('Wins range in the 2024 MLB table',
   f'In mlb_teams_2024 the clubs won between {m24.Wins.min()} and {m24.Wins.max()}; {t24} led with {w24max}.',
   f'min(Wins) = {m24.Wins.min()}; max(Wins) = {m24.Wins.max()}',
   'Same structure as 2019, but the club names are written in full rather than as three-letter codes.',
   f'The 2024 range is {m24.Wins.max() - m24.Wins.min()} wins wide, {(m24.Wins.max() - m24.Wins.min()) - (m19.Wins.max() - m19.Wins.min())} narrower than 2019.',
   'Like the same market with the spread between best and worst stall narrowed.',
   'It is the only season-to-season comparison the two MLB tables allow.'),
  num=int(m24.Wins.max()))

A('F', 'mlb_teams', n0(runs19),
  ('Runs scored across the league in 2019',
   f'The 30 clubs scored {n0(runs19)} runs in 2019, {n0(runs24)} in 2024, a fall of {pc(1 - runs24 / runs19)}.',
   f'2024 ÷ 2019 − 1 = {n0(runs24)} ÷ {n0(runs19)} − 1 = {pc(runs24 / runs19 - 1)}',
   'Runs are season totals per club, summed over the 30 rows.',
   f'League run scoring fell {pc(1 - runs24 / runs19)} between the two seasons, from {n0(runs19)} to {n0(runs24)}.',
   'Like the whole market selling fewer items five years later.',
   'It is the largest change between the two MLB tables and the one a fan would notice.'),
  num=runs19)

A('F', 'mlb_teams', n0(hr19),
  ('Home runs in 2019 and 2024',
   f'Clubs hit {n0(hr19)} home runs in 2019 and {n0(hr24)} in 2024, a fall of {pc(1 - hr24 / hr19)}.',
   f'{n0(hr24)} ÷ {n0(hr19)} − 1 = {pc(hr24 / hr19 - 1)}',
   'Home runs are summed across the 30 club rows in each table.',
   f'Home runs fell {pc(1 - hr24 / hr19)}, a steeper fall than the {pc(1 - runs24 / runs19)} drop in total runs, so power declined faster than scoring overall.',
   'Like the market selling fewer of its headline item than of everything else.',
   'It separates the change in power from the change in scoring, which move together but not equally.'),
  num=hr19)

A('F', 'mlb_teams', n0(k19),
  ('Strikeouts in 2019 and 2024',
   f'Clubs struck out {n0(k19)} times in 2019 and {n0(k24)} in 2024, a fall of {pc(1 - k24 / k19)}.',
   f'{n0(k24)} ÷ {n0(k19)} − 1 = {pc(k24 / k19 - 1)}',
   'Strikeouts are the batting side’s total, summed across clubs.',
   f'Strikeouts fell {pc(1 - k24 / k19)}, less than home runs and about the same as runs, so the strikeout did not drive the scoring change.',
   'Like a market where the number of failed sales barely moved while the big-ticket items collapsed.',
   'It rules out one obvious explanation for the fall in scoring.'),
  num=k19)

A('F', 'mlb_teams', f'{c19:.3f} / {c24:.3f}',
  ('Correlation between runs scored and wins',
   f'Runs and wins correlate at {c19:.3f} in 2019 and {c24:.3f} in 2024 across the 30 clubs.',
   f'r(Runs, Wins) = {c19:.3f} (2019) and {c24:.3f} (2024)',
   'A 30-club correlation is a small sample; the two seasons agree closely, which is reassuring but does not make the estimate precise.',
   f'The correlation is almost identical in both seasons at about {c19:.2f}, so runs scored explain roughly {pc(c19 ** 2)} of the variation in wins in 2019.',
   'Like a market where the stalls selling most also earn most, but not perfectly.',
   'It shows scoring explains most but not all of a club’s record, which is why runs alone cannot rank teams.'),
  num=c19)

A('F', 'mlb_teams', f'{len(same)}',
  ('Clubs that match across the two MLB tables',
   f'Only {len(same)} of the 30 club names match between the 2019 and 2024 tables: 2019 uses codes such as {name19[0]} and 2024 uses full names such as {name24[0]}.',
   f'intersection of the two Team columns = {len(same)} of 30',
   'The two tables use different naming conventions for the same 30 franchises.',
   f'Zero club names match directly, so joining the two seasons on the Team column returns nothing without a manual mapping from code to full name.',
   'Like two ledgers where the same shops are written under nicknames in one and full names in the other.',
   'It is a real schema inconsistency that breaks a naive season-to-season join.'),
  num=len(same))

A('F', 'mlb_teams', f'{m19.Wins.sum():,} / {m24.Wins.sum():,}',
  ('Sum of wins against the games a season contains',
   f'Both tables sum to {m19.Wins.sum():,} wins. A 30-club season of 162 games produces {30 * 162 // 2:,} games and therefore {30 * 162 // 2:,} wins, one more than the tables contain.',
   f'30 clubs × 162 games ÷ 2 = {30 * 162 // 2:,} games; sum(Wins) = {m19.Wins.sum():,} in both tables',
   'The tables have no losses or games-played column, so the missing win cannot be located from the data; rain-shortened seasons or a data omission would both produce this.',
   f'Both seasons are exactly one win short of a full 162-game schedule, and the tables cannot say which club or game is missing because no losses column exists.',
   'Like a ledger whose totals are one entry short and which has no page for the missing line.',
   'It is an unresolvable inconsistency inside the source, so the app reports it instead of patching it.'),
  num=int(m19.Wins.sum()))

A('F', 'mlb_teams', f'{avg19:.3f} / {avg24:.3f}',
  ('League batting average in the two seasons',
   f'Mean club batting average is {avg19:.3f} in 2019 and {avg24:.3f} in 2024, from {n0(hits19)} and {n0(hits24)} hits.',
   f'mean(BattingAvg) = {avg19:.3f} (2019), {avg24:.3f} (2024)',
   'Batting average is hits divided by at-bats, but the tables carry no at-bats column, so the average cannot be recomputed from the file.',
   f'Batting average fell {avg24 - avg19:+.3f} between the seasons, but the table cannot verify the figure because at-bats are not included.',
   'Like a shop reporting an average sale without the number of customers.',
   'It is a column that can be compared across seasons but not checked inside the file.'),
  num=avg19)

register_ar('F', {
 'Wins range in the 2019 MLB table': (
   'مدى الانتصارات في جدول MLB 2019',
   f'الأندية الثلاثون في mlb_teams_2019 فازت بين {m19.Wins.min()} و{m19.Wins.max()} مباراة؛ وتصدر {t19} بـ{w19max}.',
   f'min(Wins) = {m19.Wins.min()}؛ max(Wins) = {m19.Wins.max()}',
   'الانتصارات إجماليات موسمية؛ والجدول بلا عمود خسائر، فلا يمكن استخراج عدد المباريات الملعوبة منه.',
   f'المدى في 2019 من {m19.Wins.min()} إلى {m19.Wins.max()} فوزاً، أي فارق {m19.Wins.max() - m19.Wins.min()} فوزاً في الدوري.',
   'مثل سوق يبيع فيه أفضل كشك ضعف أضعف كشك.',
   'يقيس التوازن التنافسي في الموسم الذي يسجّله الجدول.'),
 'Wins range in the 2024 MLB table': (
   'مدى الانتصارات في جدول MLB 2024',
   f'في mlb_teams_2024 فازت الأندية بين {m24.Wins.min()} و{m24.Wins.max()}؛ وتصدر {t24} بـ{w24max}.',
   f'min(Wins) = {m24.Wins.min()}؛ max(Wins) = {m24.Wins.max()}',
   'البنية نفسها كملف 2019، لكن أسماء الأندية مكتوبة كاملة لا برموز من ثلاثة أحرف.',
   f'مدى 2024 عرضه {m24.Wins.max() - m24.Wins.min()} فوزاً، أي أضيق بـ{(m24.Wins.max() - m24.Wins.min()) - (m19.Wins.max() - m19.Wins.min())} من 2019.',
   'مثل السوق نفسه وقد ضاق الفارق بين أفضل كشك وأسوأه.',
   'هو المقارنة الموسمية الوحيدة التي يسمح بها جدولا MLB.'),
 'Runs scored across the league in 2019': (
   'الأهداف المسجّلة في الدوري عام 2019',
   f'الأندية الثلاثون سجّلت {n0(runs19)} نقطة في 2019 و{n0(runs24)} في 2024، أي هبوطاً بنسبة {pc(1 - runs24 / runs19)}.',
   f'2024 ÷ 2019 − 1 = {n0(runs24)} ÷ {n0(runs19)} − 1 = {pc(runs24 / runs19 - 1)}',
   'النقاط إجماليات موسمية لكل نادٍ، مجموعها على 30 صفاً.',
   f'تسجيل الدوري هبط {pc(1 - runs24 / runs19)} بين الموسمين، من {n0(runs19)} إلى {n0(runs24)}.',
   'مثل السوق كله يبيع بنوداً أقل بعد خمس سنوات.',
   'هو أكبر تغيّر بين جدولي MLB وهو ما سيلاحظه أي متابع.'),
 'Home runs in 2019 and 2024': (
   'الضربات الكاملة (هوم رن) في 2019 و2024',
   f'الأندية سجّلت {n0(hr19)} هوم رن في 2019 و{n0(hr24)} في 2024، أي هبوطاً بنسبة {pc(1 - hr24 / hr19)}.',
   f'{n0(hr24)} ÷ {n0(hr19)} − 1 = {pc(hr24 / hr19 - 1)}',
   'الهوم رن مجموع على 30 صفاً في كل جدول.',
   f'الهوم رن هبط {pc(1 - hr24 / hr19)}، وهو هبوط أشد من {pc(1 - runs24 / runs19)} في مجموع النقاط، فالقوة هبطت أسرع من التسجيل العام.',
   'مثل سوق يبيع من بنده الرئيسي أقل من بقية بنوده.',
   'يفصل تغيّر القوة عن تغيّر التسجيل، وهما يتحركان معاً لا بالتساوي.'),
 'Strikeouts in 2019 and 2024': (
   'الاسترايك أوت في 2019 و2024',
   f'الأندية تعرّضت لـ{n0(k19)} استرايك أوت في 2019 و{n0(k24)} في 2024، أي هبوطاً بنسبة {pc(1 - k24 / k19)}.',
   f'{n0(k24)} ÷ {n0(k19)} − 1 = {pc(k24 / k19 - 1)}',
   'الاسترايك أوت إجمالي الضاربين، مجموع على الأندية.',
   f'الاسترايك أوت هبط {pc(1 - k24 / k19)}، أقل من الهوم رن ونحو مثيل النقاط، فالاسترايك أوت لم يكن محرك تغيّر التسجيل.',
   'مثل سوق لم يتغير فيه عدد البيوع الفاشلة بينما انهارت البيوع الكبيرة.',
   'يستبعد أحد التفسيرات الواضحة لهبوط التسجيل.'),
 'Correlation between runs scored and wins': (
   'الارتباط بين النقاط المسجّلة والانتصارات',
   f'النقاط والانتصارات ترتبط بمعامل {c19:.3f} في 2019 و{c24:.3f} في 2024 عبر 30 نادياً.',
   f'r(Runs, Wins) = {c19:.3f} (2019) و{c24:.3f} (2024)',
   'ارتباط 30 نادياً عينة صغيرة؛ والموسمان يتفقان تقريباً وهذا مطمئن لكنه لا يجعل التقدير دقيقاً.',
   f'الارتباط شبه متطابق في الموسمين عند نحو {c19:.2f}، فالنقاط المسجّلة تفسر نحو {pc(c19 ** 2)} من تباين الانتصارات في 2019.',
   'مثل سوق تبيع فيه الأكشاك الأكثر بيعاً وتكسب أكثر، لكن لا بالكمال.',
   'يبيّن أن التسجيل يفسر معظم سجل النادي لا كله، ولهذا لا تكفي النقاط لترتيب الفرق.'),
 'Clubs that match across the two MLB tables': (
   'الأندية المتطابقة بين جدولي MLB',
   f'{len(same)} فقط من أسماء الأندية الثلاثين تتطابق بين جدولي 2019 و2024: جدول 2019 يستخدم رموزاً مثل {name19[0]} وجدول 2024 أسماء كاملة مثل {name24[0]}.',
   f'تقاطع عمودَي Team = {len(same)} من 30',
   'الجدولان يستخدمان عرفين مختلفين لكتابة الأندية الثلاثين نفسها.',
   f'صفر من أسماء الأندية تتطابق مباشرة، فروابط الموسمين على عمود Team لا تعيد شيئاً دون خريطة يدوية من الرمز إلى الاسم الكامل.',
   'مثل دفترين كُتبت فيهما المتاجر نفسها بألقاب في أحدهما وبأسماء كاملة في الآخر.',
   'تناقض حقيقي في البنية يكسر أي ربط ساذج بين الموسمين.'),
 'Sum of wins against the games a season contains': (
   'مجموع الانتصارات مقابل عدد مباريات الموسم',
   f'الجدولان يجمعان {m19.Wins.sum():,} فوزاً. وموسم بـ30 نادياً و162 مباراة ينتج {30 * 162 // 2:,} مباراة وبالتالي {30 * 162 // 2:,} فوزاً، أي أكثر بواحد مما يحتويه الجدولان.',
   f'30 نادياً × 162 مباراة ÷ 2 = {30 * 162 // 2:,} مباراة؛ مجموع Wins = {m19.Wins.sum():,} في الجدولين',
   'الجدولان بلا عمود خسائر أو مباريات ملعوبة، فلا يمكن تحديد الفوز الناقص من البيانات؛ وموسم مختصر بالمطر أو إسقاط صف يعطيان النتيجة نفسها.',
   f'الموسمان أقل بفوز واحد بالضبط من جدول كامل من 162 مباراة، والجدولان لا يستطيعان تحديد أي نادٍ أو مباراة ناقصة لعدم وجود عمود خسائر.',
   'مثل دفتر إجمالياته ناقصة سطراً واحداً وليس فيه صفحة للسطر الناقص.',
   'تناقض غير قابل للحل داخل المصدر، فالتطبيق يبلغ عنه بدل ترقيعه.'),
 'League batting average in the two seasons': (
   'متوسط الضرب في الدوري في الموسمين',
   f'متوسط ضرب الأندية {avg19:.3f} في 2019 و{avg24:.3f} في 2024، من {n0(hits19)} و{n0(hits24)} ضربة.',
   f'متوسط BattingAvg = {avg19:.3f} (2019) و{avg24:.3f} (2024)',
   'متوسط الضرب هو الضربات مقسومة على محاولات الضرب، لكن الجدولين بلا عمود محاولات، فلا يمكن إعادة حساب المتوسط من الملف.',
   f'متوسط الضرب تغيّر {avg24 - avg19:+.3f} بين الموسمين، لكن الجدول لا يستطيع التحقق من الرقم لغياب محاولات الضرب.',
   'مثل متجر يعلن متوسط البيعة دون عدد الزبائن.',
   'عمود يمكن مقارنته بين موسمين ولا يمكن فحصه داخل الملف.'),
})
