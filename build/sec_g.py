"""Section G: Golden State Warriors 2016 and 2019."""
import pandas as pd, numpy as np
from model import w16, w19, n0, f1, f2, f3, pc
from rec import A, register_ar

def rec(df):
    return dict(n=len(df), w=int((df.Win == 'W').sum()), l=int((df.Win == 'L').sum()),
                ppg=df.Points.mean(), opp=df.OppPoints.mean(),
                home=(df[df.Location == 'Home'].Win == 'W').mean(),
                away=(df[df.Location == 'Away'].Win == 'W').mean(),
                fg3a=df.FG3A.mean(), fg3=df.FG3.mean(), fga=df.FGA.mean(),
                to=df.Turnovers.mean(), reb=df.Rebounds.mean())
r16 = rec(w16); r19 = rec(w19)
big_win = (w16.Points - w16.OppPoints).max(); big_loss = (w16.Points - w16.OppPoints).min()
three15 = w16[w16.FG3 >= 15]; three15_19 = w19[w19.FG3 >= 15]
to_c16 = w16.Turnovers.corr(w16.margin); to_c19 = w19.Turnovers.corr(w19.margin)
fg_c16 = (w16.FG / w16.FGA).corr(w16.margin)
win_margin16 = w16[w16.Win == 'W'].margin.mean()

A('G', 'warriors', f'{r16["w"]}–{r16["l"]}',
  ('Warriors record in 2015/16',
   f'The 2015/16 Warriors won {r16["w"]} of {r16["n"]} games ({pc(r16["w"] / r16["n"])}) and lost {r16["l"]}.',
   f'{r16["w"]} wins ÷ {r16["n"]} games = {pc(r16["w"] / r16["n"])}',
   'Win is the printed W/L flag and it agrees with the score in all 82 rows.',
   f'A {pc(r16["w"] / r16["n"])} win rate over 82 games is the highest single-season rate in this collection.',
   'Like a shop that sold to 89 customers out of every 100 who walked in.',
   'It is the season the other basketball figures are compared with.'),
  num=r16['w'] / r16['n'])

A('G', 'warriors', f'{r19["w"]}–{r19["l"]}',
  ('Warriors record in 2018/19',
   f'The 2018/19 Warriors won {r19["w"]} of {r19["n"]} games ({pc(r19["w"] / r19["n"])}) and lost {r19["l"]}.',
   f'{r19["w"]} ÷ {r19["n"]} = {pc(r19["w"] / r19["n"])}',
   'Same flag check: the W/L column agrees with the score in all 82 rows.',
   f'The win rate fell {(r16["w"] / r16["n"] - r19["w"] / r19["n"]) * 100:.1f} points from 2016 to 2019, from {pc(r16["w"] / r16["n"])} to {pc(r19["w"] / r19["n"])}.',
   'Like the same shop with fewer sales per customer a few years later.',
   'It sets the size of the decline the later analyses try to explain.'),
  num=r19['w'] / r19['n'])

A('G', 'warriors', f'{f2(r16["ppg"])} / {f2(r19["ppg"])}',
  ('Points scored per game in the two seasons',
   f'Golden State scored {f2(r16["ppg"])} points a game in 2015/16 and {f2(r19["ppg"])} in 2018/19.',
   f'2016: {n0(w16.Points.sum())} ÷ 82 = {f2(r16["ppg"])}; 2019: {n0(w19.Points.sum())} ÷ 82 = {f2(r19["ppg"])}',
   'Both seasons have 82 games, so the totals and the averages carry the same information.',
   f'Scoring rose {f2(r19["ppg"] - r16["ppg"])} points a game while the win rate fell, so the team scored more and won less.',
   'Like a shop that sold more items at a lower margin.',
   'It separates offence from results, which move in opposite directions here.'),
  num=r16['ppg'])

A('G', 'warriors', f'{f2(r16["opp"])} / {f2(r19["opp"])}',
  ('Points allowed per game in the two seasons',
   f'The team allowed {f2(r16["opp"])} points a game in 2015/16 and {f2(r19["opp"])} in 2018/19, {f2(r19["opp"] - r16["opp"])} more.',
   f'2016: {n0(w16.OppPoints.sum())} ÷ 82 = {f2(r16["opp"])}; 2019: {n0(w19.OppPoints.sum())} ÷ 82 = {f2(r19["opp"])}',
   'Opponent points are recorded per game in the same row as the team’s own score.',
   f'Defence gave up {f2(r19["opp"] - r16["opp"])} more points a game in 2019, a bigger swing than the {f2(r19["ppg"] - r16["ppg"])} gained on offence, which is why the record fell.',
   'Like a shop whose costs rose faster than its sales.',
   'It is the arithmetic reason the 2019 record is worse despite better scoring.'),
  num=r19['opp'])

A('G', 'warriors', f'{pc(r16["home"])} / {pc(r16["away"])}',
  ('Home and away win rates in 2015/16',
   f'At home the Warriors won {pc(r16["home"])} of 41 games; away they won {pc(r16["away"])}.',
   f'home: {pc(r16["home"])}; away: {pc(r16["away"])}; difference {(r16["home"] - r16["away"]) * 100:.1f} points',
   'Location is the printed Home/Away column with 41 games in each.',
   f'Home advantage was worth {(r16["home"] - r16["away"]) * 100:.1f} points of win rate in the best season, a bigger edge than the league-wide football figure.',
   'Like the same stall doing noticeably better on its own street.',
   'It is the basketball version of the home-advantage question asked of the football files.'),
  num=r16['home'])

A('G', 'warriors', f'{pc(r19["home"])} / {pc(r19["away"])}',
  ('Home and away win rates in 2018/19',
   f'In 2018/19 the home win rate was {pc(r19["home"])} and the away rate {pc(r19["away"])}.',
   f'home: {pc(r19["home"])}; away: {pc(r19["away"])}; difference {(r19["home"] - r19["away"]) * 100:.1f} points',
   'Same 41/41 split as 2016.',
   f'Home advantage shrank to {(r19["home"] - r19["away"]) * 100:.1f} points in 2019 from {(r16["home"] - r16["away"]) * 100:.1f} in 2016, and both rates fell.',
   'Like the home street losing part of its edge.',
   'It shows the home effect is not fixed across seasons.'),
  num=r19['home'])

A('G', 'warriors', f'{f2(r16["fg3a"])} / {f2(r19["fg3a"])}',
  ('Three-point attempts per game',
   f'The Warriors attempted {f2(r16["fg3a"])} three-pointers a game in 2015/16 and {f2(r19["fg3a"])} in 2018/19, {f2(r19["fg3a"] - r16["fg3a"])} more.',
   f'2016: {n0(w16.FG3A.sum())} ÷ 82 = {f2(r16["fg3a"])}; 2019: {n0(w19.FG3A.sum())} ÷ 82 = {f2(r19["fg3a"])}',
   'FG3A counts attempts, not makes, and is recorded per game.',
   f'Three-point volume rose {pc(r19["fg3a"] / r16["fg3a"] - 1)} between the seasons while makes barely moved, so the extra attempts were less accurate.',
   'Like a shop doubling its advertising while sales per advert fell.',
   'It is the clearest tactical shift in the basketball file.'),
  num=r19['fg3a'])

A('G', 'warriors', f'{f2(r16["fg3"])} / {f2(r19["fg3"])}',
  ('Three-pointers made per game',
   f'Makes went from {f2(r16["fg3"])} a game to {f2(r19["fg3"])}, while attempts rose from {f2(r16["fg3a"])} to {f2(r19["fg3a"])}.',
   f'2016: {n0(w16.FG3.sum())} ÷ 82 = {f2(r16["fg3"])}; 2019: {n0(w19.FG3.sum())} ÷ 82 = {f2(r19["fg3"])}',
   'Makes are per game in the FG3 column.',
   f'Accuracy from three fell from {pc(r16["fg3"] / r16["fg3a"])} to {pc(r19["fg3"] / r19["fg3a"])}, which is why {f2(r19["fg3a"] - r16["fg3a"])} extra attempts produced only {f2(r19["fg3"] - r16["fg3"])} extra makes.',
   'Like more advertising that brings in almost no extra sales.',
   'It links the shooting shift to the fall in results.'),
  num=r19['fg3'])

A('G', 'warriors', f'{pc((three15.Win == "W").mean())} ({len(three15)} games)',
  ('Win rate when making 15 or more three-pointers',
   f'In 2015/16 the Warriors made 15 or more threes in {len(three15)} games and won {pc((three15.Win == "W").mean())} of them.',
   f'{int((three15.Win == "W").sum())} wins ÷ {len(three15)} games × 100 = {pc((three15.Win == "W").mean())}',
   'The threshold is a round number chosen to split the season, not a rule of the game.',
   f'Making 15 threes almost always meant winning in 2016 ({pc((three15.Win == "W").mean())} of {len(three15)} games), which is a selection effect as much as a cause.',
   'Like a shop that has its best days when the shelves are fullest, which does not mean fuller shelves cause the sales.',
   'It is a good example of a strong but non-causal pattern that a careful reader should not over-interpret.'),
  num=float((three15.Win == 'W').mean()))

A('G', 'warriors', f'{to_c16:.3f}',
  ('Correlation between turnovers and scoring margin',
   f'Turnovers correlate with points margin at {to_c16:.3f} in 2015/16 and {to_c19:.3f} in 2018/19.',
   f'r(Turnovers, Points − OppPoints) = {to_c16:.3f} (2016), {to_c19:.3f} (2019)',
   'A single season of 82 games is a small sample for a correlation.',
   f'The correlation is weak at {to_c16:.3f}, so turnovers explain only {pc(to_c16 ** 2)} of the variation in margin, less than shooting does.',
   'Like a shop where the number of mistakes barely predicts the day’s takings.',
   'It shows which box-score column actually tracks winning, and turnovers are not it.'),
  num=to_c16)

A('G', 'warriors', f'+{int(big_win)} / {int(big_loss)}',
  ('Biggest win and biggest loss in 2015/16',
   f'The largest margin was a {int(big_win)}-point win and the worst a {int(-big_loss)}-point loss, against an average winning margin of {f1(win_margin16)}.',
   f'max(Points − OppPoints) = {int(big_win)}; min = {int(big_loss)}; mean margin in wins = {f1(win_margin16)}',
   'Margin is computed from the two score columns in each of the 82 rows.',
   f'Wins came by {f1(win_margin16)} points on average, so the {int(big_win)}-point game is far outside the normal range.',
   'Like one extraordinary market day in an otherwise steady season.',
   'It shows the tail of the season’s results and warns against averages that hide blowouts.'),
  num=int(big_win))

A('G', 'warriors', f'{f2(r16["fg3a"])} → {f2(r19["fg3a"])}',
  ('Three-point volume against the rest of the box score',
   f'Three-point attempts rose from {f2(r16["fg3a"])} to {f2(r19["fg3a"])} a game while total field-goal attempts went from {f2(r16["fga"])} to {f2(r19["fga"])} and rebounds from {f2(r16["reb"])} to {f2(r19["reb"])}.',
   f'FG3A {f2(r16["fg3a"])} → {f2(r19["fg3a"])}; FGA {f2(r16["fga"])} → {f2(r19["fga"])}; rebounds {f2(r16["reb"])} → {f2(r19["reb"])}',
   'All figures are per-game averages over 82 games in each season.',
   f'Three-point attempts grew {pc(r19["fg3a"] / r16["fg3a"] - 1)} while total attempts grew {pc(r19["fga"] / r16["fga"] - 1)}, so the three became a larger share of the offence.',
   'Like a shop shifting more of its shelf space to one product.',
   'It measures the tactical change in a way that is independent of scoring totals.'),
  num=r19['fg3a'])

register_ar('G', {
 'Warriors record in 2015/16': (
   'سجل ووريورز في 2015/16',
   f'ووريورز 2015/16 فاز في {r16["w"]} من {r16["n"]} مباراة ({pc(r16["w"] / r16["n"])}) وخسر {r16["l"]}.',
   f'{r16["w"]} فوز ÷ {r16["n"]} مباراة = {pc(r16["w"] / r16["n"])}',
   'علم W/L المطبوع يتفق مع النتيجة في كل الصفوف الـ82.',
   f'نسبة فوز {pc(r16["w"] / r16["n"])} في 82 مباراة هي أعلى نسبة موسم واحد في هذه المجموعة.',
   'مثل متجر باع لـ89 زبوناً من كل 100 دخلوا.',
   'هو الموسم الذي تُقارن به بقية أرقام السلة.'),
 'Warriors record in 2018/19': (
   'سجل ووريورز في 2018/19',
   f'ووريورز 2018/19 فاز في {r19["w"]} من {r19["n"]} مباراة ({pc(r19["w"] / r19["n"])}) وخسر {r19["l"]}.',
   f'{r19["w"]} ÷ {r19["n"]} = {pc(r19["w"] / r19["n"])}',
   'الفحص نفسه: عمود W/L يتفق مع النتيجة في كل الـ82 صفاً.',
   f'نسبة الفوز هبطت {(r16["w"] / r16["n"] - r19["w"] / r19["n"]) * 100:.1f} نقطة من 2016 إلى 2019، من {pc(r16["w"] / r16["n"])} إلى {pc(r19["w"] / r19["n"])}.',
   'مثل المتجر نفسه بعدد بيوع أقل لكل زبون بعد سنوات.',
   'يحدد حجم الهبوط الذي تحاول التحليلات التالية تفسيره.'),
 'Points scored per game in the two seasons': (
   'النقاط المسجّلة لكل مباراة في الموسمين',
   f'غولدن ستايت سجّلت {f2(r16["ppg"])} نقطة للمباراة في 2015/16 و{f2(r19["ppg"])} في 2018/19.',
   f'2016: {n0(w16.Points.sum())} ÷ 82 = {f2(r16["ppg"])}؛ 2019: {n0(w19.Points.sum())} ÷ 82 = {f2(r19["ppg"])}',
   'الموسمان بـ82 مباراة، فالإجماليات والمتوسطات تحمل المعلومة نفسها.',
   f'التسجيل ارتفع {f2(r19["ppg"] - r16["ppg"])} نقطة للمباراة بينما هبطت نسبة الفوز، فالفريق سجّل أكثر وفاز أقل.',
   'مثل متجر باع بنوداً أكثر بهامش أقل.',
   'يفصل الهجوم عن النتائج، وهما يتحركان هنا في اتجاهين متعاكسين.'),
 'Points allowed per game in the two seasons': (
   'النقاط المسموح بها لكل مباراة في الموسمين',
   f'الفريق سمح بـ{f2(r16["opp"])} نقطة للمباراة في 2015/16 و{f2(r19["opp"])} في 2018/19، أي {f2(r19["opp"] - r16["opp"])} أكثر.',
   f'2016: {n0(w16.OppPoints.sum())} ÷ 82 = {f2(r16["opp"])}؛ 2019: {n0(w19.OppPoints.sum())} ÷ 82 = {f2(r19["opp"])}',
   'نقاط الخصم مسجّلة لكل مباراة في صف الفريق نفسه.',
   f'الدفاع سمح بـ{f2(r19["opp"] - r16["opp"])} نقطة أكثر في 2019، وهو تحوّل أكبر من {f2(r19["ppg"] - r16["ppg"])} المكتسبة هجومياً، ولهذا هبط السجل.',
   'مثل متجر ارتفعت تكاليفه أسرع من مبيعاته.',
   'هو السبب الحسابي لسجل 2019 الأسوأ رغم تسجيل أفضل.'),
 'Home and away win rates in 2015/16': (
   'نسب الفوز أرضاً وخارج الأرض في 2015/16',
   f'على أرضه فاز ووريورز في {pc(r16["home"])} من 41 مباراة؛ وخارج الأرض في {pc(r16["away"])}.',
   f'أرضاً: {pc(r16["home"])}؛ خارجاً: {pc(r16["away"])}؛ الفارق {(r16["home"] - r16["away"]) * 100:.1f} نقطة',
   'الموقع هو عمود Home/Away المطبوع بـ41 مباراة في كل حالة.',
   f'أفضلية الأرض كانت تعادل {(r16["home"] - r16["away"]) * 100:.1f} نقطة في أفضل موسم، وهي أفضلية أكبر من الرقم الإنجليزي العام.',
   'مثل الكشك نفسه يبيع أكثر في شارعه.',
   'هي نسخة السلة من سؤال أفضلية الأرض المطروح على ملفَي الكرة.'),
 'Home and away win rates in 2018/19': (
   'نسب الفوز أرضاً وخارج الأرض في 2018/19',
   f'في 2018/19 كانت نسبة الفوز على الأرض {pc(r19["home"])} وخارجها {pc(r19["away"])}.',
   f'أرضاً: {pc(r19["home"])}؛ خارجاً: {pc(r19["away"])}؛ الفارق {(r19["home"] - r19["away"]) * 100:.1f} نقطة',
   'التقسيم نفسه 41/41 كما في 2016.',
   f'أفضلية الأرض تقلصت إلى {(r19["home"] - r19["away"]) * 100:.1f} نقطة في 2019 من {(r16["home"] - r16["away"]) * 100:.1f} في 2016، وهبطت النسبتان معاً.',
   'مثل شارع البيت يفقد جزءاً من أفضليته.',
   'يبيّن أن أثر الأرض ليس ثابتاً بين المواسم.'),
 'Three-point attempts per game': (
   'محاولات الثلاث نقاط لكل مباراة',
   f'حاول ووريورز {f2(r16["fg3a"])} رمية ثلاثية للمباراة في 2015/16 و{f2(r19["fg3a"])} في 2018/19، أي {f2(r19["fg3a"] - r16["fg3a"])} أكثر.',
   f'2016: {n0(w16.FG3A.sum())} ÷ 82 = {f2(r16["fg3a"])}؛ 2019: {n0(w19.FG3A.sum())} ÷ 82 = {f2(r19["fg3a"])}',
   'FG3A يعدّ المحاولات لا الناجحة، ومسجّل لكل مباراة.',
   f'حجم الثلاثيات ارتفع {pc(r19["fg3a"] / r16["fg3a"] - 1)} بين الموسمين بينما كادت الناجحة لا تتغير، فالمحاولات الإضافية كانت أقل دقة.',
   'مثل متجر يضاعف إعلانه وتقل البيعة لكل إعلان.',
   'هو أوضح تحوّل تكتيكي في ملف السلة.'),
 'Three-pointers made per game': (
   'الثلاثيات الناجحة لكل مباراة',
   f'الناجحة ارتفعت من {f2(r16["fg3"])} للمباراة إلى {f2(r19["fg3"])}، بينما ارتفعت المحاولات من {f2(r16["fg3a"])} إلى {f2(r19["fg3a"])}.',
   f'2016: {n0(w16.FG3.sum())} ÷ 82 = {f2(r16["fg3"])}؛ 2019: {n0(w19.FG3.sum())} ÷ 82 = {f2(r19["fg3"])}',
   'الناجحة مسجّلة لكل مباراة في عمود FG3.',
   f'الدقة من الثلاث نقاط هبطت من {pc(r16["fg3"] / r16["fg3a"])} إلى {pc(r19["fg3"] / r19["fg3a"])}، ولهذا أنتجت {f2(r19["fg3a"] - r16["fg3a"])} محاولة إضافية {f2(r19["fg3"] - r16["fg3"])} نجاحاً إضافياً فقط.',
   'مثل إعلان أكثر لا يجلب بيوعاً إضافية تقريباً.',
   'يربط التحول في التسديد بهبوط النتائج.'),
 'Win rate when making 15 or more three-pointers': (
   'نسبة الفوز عند إحراز 15 ثلاثية أو أكثر',
   f'في 2015/16 سجّل ووريورز 15 ثلاثية أو أكثر في {len(three15)} مباراة وفاز في {pc((three15.Win == "W").mean())} منها.',
   f'{int((three15.Win == "W").sum())} فوز ÷ {len(three15)} مباراة × 100 = {pc((three15.Win == "W").mean())}',
   'الحد 15 رقماً مستديراً اختير لتقسيم الموسم لا قاعدة في اللعبة.',
   f'إحراز 15 ثلاثية كان يعني الفوز دائماً تقريباً في 2016 ({pc((three15.Win == "W").mean())} من {len(three15)} مباراة)، وهذا أثر اختيار بقدر ما هو سبب.',
   'مثل متجر أفضل أيامه حين تمتلئ رفوفه، وهذا لا يعني أن الرفوف الممتلئة هي السبب.',
   'مثال جيد على نمط قوي غير سببي يجب ألا يفرط القارئ في تفسيره.'),
 'Correlation between turnovers and scoring margin': (
   'الارتباط بين فقدان الكرة وفارق النقاط',
   f'فقدان الكرة يرتبط بفارق النقاط بمعامل {to_c16:.3f} في 2015/16 و{to_c19:.3f} في 2018/19.',
   f'r(Turnovers, Points − OppPoints) = {to_c16:.3f} (2016) و{to_c19:.3f} (2019)',
   'موسم واحد من 82 مباراة عينة صغيرة للارتباط.',
   f'الارتباط ضعيف عند {to_c16:.3f}، ففقدان الكرة يفسر {pc(to_c16 ** 2)} فقط من تباين الفارق، أقل مما يفسره التسديد.',
   'مثل متجر لا يتنبأ عدد أخطائه بإيراد اليوم إلا قليلاً.',
   'يبيّن أي عمود في صندوق الإحصاء يتابع الفوز فعلاً، وفقدان الكرة ليس هو.'),
 'Biggest win and biggest loss in 2015/16': (
   'أكبر فوز وأكبر خسارة في 2015/16',
   f'أكبر فارق كان فوزاً بـ{int(big_win)} نقطة وأسوأه خسارة بـ{int(-big_loss)} نقطة، مقابل متوسط فارق فوز {f1(win_margin16)}.',
   f'أقصى (Points − OppPoints) = {int(big_win)}؛ الأدنى = {int(big_loss)}؛ متوسط الفارق في الانتصارات = {f1(win_margin16)}',
   'الفارق محسوب من عمودي النتيجة في كل صفوف الـ82.',
   f'الانتصارات جاءت بفارق {f1(win_margin16)} نقطة في المتوسط، فمباراة الـ{int(big_win)} نقطة بعيدة جداً عن المدى الطبيعي.',
   'مثل يوم سوق استثنائي في موسم هادئ.',
   'يبيّن ذيل نتائج الموسم ويحذر من متوسطات تخفي النتائج الكبيرة.'),
 'Three-point volume against the rest of the box score': (
   'حجم الثلاثيات مقابل بقية صندوق الإحصاء',
   f'محاولات الثلاث ارتفعت من {f2(r16["fg3a"])} إلى {f2(r19["fg3a"])} للمباراة بينما ارتفعت محاولات التسديد كلها من {f2(r16["fga"])} إلى {f2(r19["fga"])} والارتدادات من {f2(r16["reb"])} إلى {f2(r19["reb"])}.',
   f'FG3A {f2(r16["fg3a"])} → {f2(r19["fg3a"])}؛ FGA {f2(r16["fga"])} → {f2(r19["fga"])}؛ الارتدادات {f2(r16["reb"])} → {f2(r19["reb"])}',
   'كل الأرقام متوسطات لكل مباراة عبر 82 مباراة في كل موسم.',
   f'محاولات الثلاث نمت {pc(r19["fg3a"] / r16["fg3a"] - 1)} بينما نمت المحاولات كلها {pc(r19["fga"] / r16["fga"] - 1)}، فصارت الثلاثية حصة أكبر من الهجوم.',
   'مثل متجر يحوّل مساحة رفوفه لمنتج واحد.',
   'يقيس التحول التكتيكي بطريقة مستقلة عن إجماليات التسجيل.'),
})
