"""Section E: PGA Tour 2022 season."""
import pandas as pd, numpy as np
from model import pga, n0, f1, f2, f3, pc
from rec import A, register_ar

M = len(pga)
events = pga['tournament.id'].nunique()
players = pga.player.nunique()
cut = (pga.made_cut == 1).mean()
ev = pga.groupby('tournament.name').apply(lambda d: pd.Series({
    'n': len(d), 'toPar': d.toPar.mean(), 'purse': d.purse.iloc[0],
    'cut': (d.made_cut == 1).mean(), 'winners': int((d.pos == 1).sum())}))
hard = ev.toPar.idxmax(); easy = ev.toPar.idxmin()
corr = pga[['sg_total', 'pos']].dropna().corr().iloc[0, 1]
sg_mean = pga.sg_total.mean()
purse_total = pga.groupby('tournament.name').purse.first().sum()
purse_max_name = pga.groupby('tournament.name').purse.first().idxmax()
purse_max = pga.groupby('tournament.name').purse.first().max()
dup = pga[pga.duplicated(['tournament.id', 'player.id'], keep=False)]
miss_finish = int(((pga.made_cut == 1) & pga.Finish.isna()).sum())
odd_finish = int(((pga.made_cut == 0) & pga.Finish.notna() & (pga.Finish != 'CUT')).sum())
no_winner = ev[ev.winners == 0]
field = pga.groupby('tournament.name').size()
strokes_mean = pga.toPar.mean()
top_sg = pga[pga.sg_total.notna()].groupby('player').agg(n=('sg_total', 'size'), sg=('sg_total', 'mean'))
top_sg = top_sg[top_sg.n >= 8].sort_values('sg', ascending=False)
putt = pga[['sg_putt', 'pos']].dropna().corr().iloc[0, 1]
date_min = pga.dt.min(); date_max = pga.dt.max()
cut_line_rows = pga[pga.made_cut == 1]

A('E', 'pga_results', n0(M),
  ('Player-tournament rows in the PGA file',
   f'pga_results holds {n0(M)} player-tournament rows covering {events} events and {players} players.',
   f'rows = {n0(M)}; events = {events}; players = {players}',
   'One row is one player in one event, not one shot; a player who missed the cut still has a row.',
   f'{n0(M)} rows over {events} events average {f1(M / events)} players per event, so the file is a set of tournament fields rather than a shot-level log.',
   'Like a register of who entered each tournament and how they finished.',
   'It is the denominator for every golf figure here.'),
  num=M)

A('E', 'pga_results', f'{date_min:%d %b %Y} – {date_max:%d %b %Y}',
  ('Date span of the 2022 PGA season',
   f'The events run from {date_min:%d %B %Y} to {date_max:%d %B %Y}, although every row is labelled season 2022.',
   f'min(date) = {date_min:%Y-%m-%d}; max(date) = {date_max:%Y-%m-%d}; distinct season labels = {pga.season.nunique()}',
   'The PGA season spans two calendar years, so the season label is not the calendar year of the event.',
   f'{int((pga.dt.dt.year == 2021).sum())} rows belong to events played in 2021 under the 2022 season label, so filtering by calendar year would drop the first months of the season.',
   'Like a school year that starts in autumn and is named after the following spring.',
   'It is a coverage trap for anyone slicing the file by date rather than by season.'),
  num=int(pga.dt.dt.year.min()))

A('E', 'pga_results', pc(cut),
  ('Share of player-entries that made the cut',
   f'{pc(cut)} of {n0(M)} player-entries made the cut ({n0(cut * M)} entries).',
   f'{n0(cut * M)} ÷ {n0(M)} × 100 = {pc(cut)}',
   'made_cut is the printed flag; a player who withdrew before the cut is counted as not making it.',
   f'About six entries in ten survive to the weekend, so four in ten leave after two rounds.',
   'Like a market where four stalls in ten pack up on the first day.',
   'It is the base rate for the cut simulation and the reason the file has so many empty finishing positions.'),
  num=cut)

A('E', 'pga_results', f'{f2(float(ev.toPar.loc[hard]))} ({hard})',
  ('Hardest event by average score to par',
   f'{hard} averaged {f2(float(ev.toPar.loc[hard]))} strokes over par across {n0(int(ev.n.loc[hard]))} entries, the highest in the file.',
   f'mean(strokes − hole_par) for {hard} = {f2(float(ev.toPar.loc[hard]))}',
   'hole_par is the par for the event as recorded; the average covers every entry, including players who missed the cut.',
   f'{hard} played {f2(float(ev.toPar.loc[hard]))} over par on average, {f2(float(ev.toPar.loc[hard]) - strokes_mean)} strokes harder than the field average of {f2(strokes_mean)}.',
   'Like the shop where every customer spends more than elsewhere.',
   'It shows the courses in the file differ by several strokes, which a single scoring average would hide.'),
  num=float(ev.toPar.loc[hard]))

A('E', 'pga_results', f'{f2(float(ev.toPar.loc[easy]))} ({easy})',
  ('Easiest event by average score to par',
   f'{easy} averaged {f2(float(ev.toPar.loc[easy]))} strokes to par across {n0(int(ev.n.loc[easy]))} entries, the lowest in the file.',
   f'mean(strokes − hole_par) for {easy} = {f2(float(ev.toPar.loc[easy]))}',
   'A small field of invited players makes this event unlike an open field event.',
   f'{easy} played {f2(float(ev.toPar.loc[easy]))} under par on average with only {n0(int(ev.n.loc[easy]))} entries, {f2(strokes_mean - float(ev.toPar.loc[easy]))} strokes easier than the field average.',
   'Like a market day with only invited guests.',
   'It is the clearest example of a field-composition effect in the golf file.'),
  num=float(ev.toPar.loc[easy]))

A('E', 'pga_results', f'{corr:.3f}',
  ('Correlation between strokes gained and finishing position',
   f'Across {n0(int(pga[["sg_total", "pos"]].dropna().shape[0]))} entries with both values, strokes gained total and finishing position correlate at {corr:.3f}.',
   f'Pearson r(sg_total, pos) over {n0(int(pga[["sg_total", "pos"]].dropna().shape[0]))} rows = {corr:.3f}',
   'Position is a rank, so a strong negative correlation means more strokes gained goes with a lower (better) finishing number.',
   f'The correlation of {corr:.3f} is the strongest relationship in the whole collection: strokes gained explains most of where a player finishes.',
   'Like a shop whose sales ranking is almost entirely explained by one product line.',
   'It justifies using strokes gained as the driver of the golf simulation.'),
  num=corr)

A('E', 'pga_results', f'{f2(sg_mean)}',
  ('Average strokes gained per entry',
   f'The field averages {f2(sg_mean)} strokes gained per entry across {n0(int(pga.sg_total.notna().sum()))} entries with a value.',
   f'sum(sg_total) ÷ count(sg_total) = {f2(sg_mean)}',
   'Strokes gained is measured against the field, so a value near zero is expected; the negative average reflects that the players with values are a subset.',
   f'The average is {f2(sg_mean)}, slightly below zero, so the entries carrying a strokes-gained value are marginally worse than the baseline they are measured against.',
   'Like an average that is measured against the room rather than against zero.',
   'It warns that strokes gained is a relative measure, not an absolute score.'),
  num=sg_mean)

A('E', 'pga_results', f'${f1(purse_total)}m',
  ('Total prize money in the file',
   f'The {events} events carry ${f1(purse_total)}m of prize money between them, from ${f1(pga.groupby("tournament.name").purse.first().min())}m to ${f1(purse_max)}m.',
   f'sum of one purse per event = {f1(purse_total)} ($m)',
   'Purse is recorded in millions of dollars once per event; the total adds each event once.',
   f'The file covers ${f1(purse_total)}m in purses, and the largest single purse is ${f1(purse_max)}m at {purse_max_name}.',
   'Like adding up the prize shelf of every shop in the market.',
   'It gives the money dimension of the season that the file does record.'),
  num=purse_total)

A('E', 'pga_results', f'${f1(purse_max)}m',
  ('Largest purse in the season',
   f'{purse_max_name} carries the largest purse at ${f1(purse_max)}m, {purse_max / pga.groupby("tournament.name").purse.first().min():.1f} times the smallest.',
   f'max(purse) = {f1(purse_max)}; min(purse) = {f1(pga.groupby("tournament.name").purse.first().min())}',
   'Purse is per event and in millions of dollars as printed.',
   f'The purse range runs from ${f1(pga.groupby("tournament.name").purse.first().min())}m to ${f1(purse_max)}m, a {purse_max / pga.groupby("tournament.name").purse.first().min():.1f}-fold spread inside one season.',
   'Like one stall in the market paying ten times the prize of another.',
   'It shows prize money is not a proxy for field strength in this file.'),
  num=purse_max)

A('E', 'pga_results', f'{len(dup)} ({dup.iloc[0].player})',
  ('Duplicate player-event row',
   f'{dup.iloc[0].player} appears twice in {dup.iloc[0]["tournament.name"]} on {dup.iloc[0].date}, once with Finish {dup.iloc[0].Finish} and once with Finish {dup.iloc[1].Finish}, both with {int(dup.iloc[0].strokes)} strokes.',
   f'two rows with the same tournament.id and player.id = {len(dup)} pair, conflicting Finish values',
   'Both rows carry identical strokes, so one of the two finishing values is wrong but the score is not in dispute.',
   f'The file contains one conflicting duplicate: the same player and event with two different finishing positions, so counting entries gives {n0(M)} rows but {n0(M - len(dup) // 2)} distinct player-events.',
   'Like a receipt entered twice with two different totals.',
   'It is a real duplicate that inflates any per-event count and must be handled explicitly.'),
  num=len(dup))

A('E', 'pga_results', n0(miss_finish),
  ('Made-cut entries with no finishing position',
   f'{n0(miss_finish)} entries are flagged as making the cut but carry no Finish value.',
   f'rows with made_cut = 1 and Finish empty = {n0(miss_finish)} of {n0(int((pga.made_cut == 1).sum()))}',
   'Finish is a text column; the flag and the text disagree in these rows.',
   f'{n0(miss_finish)} of {n0(int((pga.made_cut == 1).sum()))} made-cut entries ({pc(miss_finish / (pga.made_cut == 1).sum())}) have no finishing position, so any average finish computed from the Finish column silently drops them.',
   'Like a race result that says the runner finished but not where.',
   'It is the largest single gap in the golf file and it biases any average finishing position.'),
  num=miss_finish)

A('E', 'pga_results', n0(odd_finish),
  ('Missed-cut entries with a finishing position',
   f'{n0(odd_finish)} entries are flagged as missing the cut but carry a Finish value other than CUT.',
   f'rows with made_cut = 0 and Finish not CUT and not empty = {n0(odd_finish)}',
   'The flag and the text disagree here in the other direction.',
   f'{n0(odd_finish)} entries contradict the cut flag, so the two finishing fields cannot both be trusted without a rule.',
   'Like a ticket marked "not admitted" with a seat number on it.',
   'It is the mirror image of the missing positions and confirms the finishing fields are unreliable.'),
  num=odd_finish)

A('E', 'pga_results', f'{len(no_winner)} event',
  ('Event with no winner row',
   f'{len(no_winner)} of the {events} events has no row with finishing position 1: {", ".join(no_winner.index.tolist()) if len(no_winner) else "none"}.',
   f'events with zero rows where pos = 1 = {len(no_winner)} of {events}',
   'Position is a numeric column that is empty for most entries; a winner should carry pos = 1.',
   f'One event ({", ".join(no_winner.index.tolist()) if len(no_winner) else "none"}) has no winner row at all, so the file cannot answer who won every event in the season.',
   'Like a tournament report with the champion page torn out.',
   'It is a coverage gap that rules out a complete winners list from this file alone.'),
  num=len(no_winner))

A('E', 'pga_results', f'{f1(field.mean())} ({int(field.max())})',
  ('Average and largest field size',
   f'Events average {f1(field.mean())} entries, from {int(field.min())} to {int(field.max())}.',
   f'mean entries per event = {f1(field.mean())}; max = {int(field.max())}; min = {int(field.min())}',
   'Field size is the count of rows per event, which includes every player who teed off.',
   f'Field sizes run from {int(field.min())} to {int(field.max())}, a spread that changes the cut maths for each event.',
   'Like a market that varies from a corner shop to a warehouse.',
   'Field size sets how many players can survive a cut and is an input to the simulation.'),
  num=field.mean())

A('E', 'pga_results', f'{f2(strokes_mean)}',
  ('Average score to par across the file',
   f'Entries average {f2(strokes_mean)} strokes relative to par.',
   f'mean(strokes − hole_par) over {n0(M)} rows = {f2(strokes_mean)}',
   'hole_par is the event par as printed; a player who played fewer rounds has a smaller total, which pulls the average toward zero.',
   f'The average is {f2(strokes_mean)} to par, but entries that missed the cut played only two rounds, so the figure mixes different numbers of rounds.',
   'Like averaging the spend of customers who left after the first aisle with those who stayed all day.',
   'It shows why per-round figures are needed before comparing players.'),
  num=strokes_mean)

A('E', 'pga_results', f'{f2(float(top_sg.sg.iloc[0]))} ({top_sg.index[0]})',
  ('Best strokes-gained average with eight or more entries',
   f'{top_sg.index[0]} averaged {f2(float(top_sg.sg.iloc[0]))} strokes gained over {int(top_sg.n.iloc[0])} entries, the best rate in the file with at least eight events.',
   f'{f2(float(top_sg.sg.iloc[0]))} strokes gained per entry over {int(top_sg.n.iloc[0])} entries',
   'The eight-entry threshold keeps a single good week out of the top spot.',
   f'{top_sg.index[0]} gains {f2(float(top_sg.sg.iloc[0]))} strokes per entry, {f2(float(top_sg.sg.iloc[0]) - sg_mean)} better than the field average.',
   'Like the customer who saves more per visit than anyone else.',
   'It turns the strokes-gained column into a player ranking with a stated threshold.'),
  num=float(top_sg.sg.iloc[0]))

A('E', 'pga_results', f'{putt:.3f}',
  ('Correlation between putting and finishing position',
   f'Strokes gained putting correlates with finishing position at {putt:.3f} across {n0(int(pga[["sg_putt", "pos"]].dropna().shape[0]))} entries, against {corr:.3f} for total strokes gained.',
   f'r(sg_putt, pos) = {putt:.3f}; r(sg_total, pos) = {corr:.3f}',
   'Both are Pearson correlations against the same position column.',
   f'Putting alone correlates at {putt:.3f}, weaker than the {corr:.3f} of total strokes gained, so no single part of the game explains a finish as well as the total.',
   'Like one product line explaining part of a shop’s ranking but not all of it.',
   'It shows why the simulation uses total strokes gained rather than putting.'),
  num=putt)

register_ar('E', {
 'Player-tournament rows in the PGA file': (
   'صفوف لاعب–بطولة في ملف PGA',
   f'ملف pga_results يحتوي {n0(M)} صفاً لكل لاعب في بطولة، تغطي {events} بطولة و{players} لاعباً.',
   f'الصفوف = {n0(M)}؛ البطولات = {events}؛ اللاعبون = {players}',
   'الصف هو لاعب في بطولة لا ضربة واحدة؛ واللاعب الذي لم يتجاوز التصفية له صف أيضاً.',
   f'{n0(M)} صفاً في {events} بطولة بمتوسط {f1(M / events)} لاعباً لكل بطولة، فالملف سجلات مشاركين لا سجل ضربات.',
   'مثل سجل من دخل كل بطولة وكيف انتهى.',
   'هو المقام لكل رقم غولف هنا.'),
 'Date span of the 2022 PGA season': (
   'المدى الزمني لموسم PGA 2022',
   f'البطولات تمتد من {date_min:%d %B %Y} إلى {date_max:%d %B %Y}، مع أن كل صف مسمّى موسم 2022.',
   f'min(date) = {date_min:%Y-%m-%d}؛ max(date) = {date_max:%Y-%m-%d}؛ عدد تسميات الموسم = {pga.season.nunique()}',
   'موسم PGA يمتد على سنتين ميلاديتين، فتسمية الموسم ليست سنة البطولة.',
   f'{int((pga.dt.dt.year == 2021).sum())} صفاً يخص بطولات لُعبت في 2021 تحت تسمية موسم 2022، فالتصفية بالسنة الميلادية تحذف أول شهور الموسم.',
   'مثل سنة دراسية تبدأ في الخريف وتُسمّى بالربيع التالي.',
   'فخ تغطية لكل من يقطّع الملف بالتاريخ بدل الموسم.'),
 'Share of player-entries that made the cut': (
   'نسبة المشاركات التي تجاوزت التصفية',
   f'{pc(cut)} من {n0(M)} مشاركة تجاوزت التصفية ({n0(cut * M)} مشاركة).',
   f'{n0(cut * M)} ÷ {n0(M)} × 100 = {pc(cut)}',
   'made_cut هو العلم المطبوع؛ واللاعب الذي انسحب قبل التصفية يُحتسب غير متجاوز.',
   f'نحو ست مشاركات من عشر تصل إلى نهاية الأسبوع، أي أربع من عشر تغادر بعد جولتين.',
   'مثل سوق يغلق فيه أربعة أكشاك من عشرة في اليوم الأول.',
   'هو المعدل الأساسي لمحاكاة التصفية وسبب كثرة مواضع النهاية الفارغة في الملف.'),
 'Hardest event by average score to par': (
   'أصعب بطولة بمتوسط النتيجة مقابل البار',
   f'{hard} سجّلت {f2(float(ev.toPar.loc[hard]))} ضربة فوق البار في المتوسط عبر {n0(int(ev.n.loc[hard]))} مشاركة، وهو الأعلى في الملف.',
   f'متوسط (strokes − hole_par) لـ{hard} = {f2(float(ev.toPar.loc[hard]))}',
   'hole_par هو بار البطولة كما هو مسجّل، والمتوسط يشمل كل مشاركة بما فيها من لم يتجاوز التصفية.',
   f'{hard} سجّلت {f2(float(ev.toPar.loc[hard]))} فوق البار، أي {f2(float(ev.toPar.loc[hard]) - strokes_mean)} ضربة أصعب من متوسط المجال {f2(strokes_mean)}.',
   'مثل المتجر الذي يشتري منه كل زبون أكثر من غيره.',
   'يبيّن أن ملاعب الملف تختلف بعدة ضربات، وهو ما يخفيه متوسط واحد.'),
 'Easiest event by average score to par': (
   'أسهل بطولة بمتوسط النتيجة مقابل البار',
   f'{easy} سجّلت {f2(float(ev.toPar.loc[easy]))} ضربة مقابل البار في المتوسط عبر {n0(int(ev.n.loc[easy]))} مشاركة، وهو الأدنى في الملف.',
   f'متوسط (strokes − hole_par) لـ{easy} = {f2(float(ev.toPar.loc[easy]))}',
   'المجال الصغير من اللاعبين المدعوين يجعل هذه البطولة مختلفة عن بطولة مفتوحة.',
   f'{easy} سجّلت {f2(float(ev.toPar.loc[easy]))} تحت البار في المتوسط بـ{n0(int(ev.n.loc[easy]))} مشاركة فقط، أي أسهل من متوسط المجال بـ{f2(strokes_mean - float(ev.toPar.loc[easy]))} ضربة.',
   'مثل يوم سوق بدعوات فقط.',
   'هو أوضح مثال على أثر تركيب المجال في ملف الغولف.'),
 'Correlation between strokes gained and finishing position': (
   'الارتباط بين الضربات المكتسبة ومركز النهاية',
   f'عبر {n0(int(pga[["sg_total", "pos"]].dropna().shape[0]))} مشاركة فيها القيمتان، يرتبط مجموع الضربات المكتسبة بمركز النهاية بمعامل {corr:.3f}.',
   f'ارتباط بيرسون r(sg_total, pos) عبر {n0(int(pga[["sg_total", "pos"]].dropna().shape[0]))} صفاً = {corr:.3f}',
   'المركز رتبة، فالارتباط السالب القوي يعني أن ضربات مكتسبة أكثر تقابل رقماً أصغر (أفضل) في النهاية.',
   f'الارتباط {corr:.3f} هو أقوى علاقة في المجموعة كلها: الضربات المكتسبة تفسر معظم ما يحدد مركز اللاعب.',
   'مثل كشك يفسر منتج واحد معظم ترتيبه في السوق.',
   'يبرر استخدام الضربات المكتسبة محركاً لمحاكاة الغولف.'),
 'Average strokes gained per entry': (
   'متوسط الضربات المكتسبة لكل مشاركة',
   f'المجال يسجّل {f2(sg_mean)} ضربة مكتسبة في المتوسط عبر {n0(int(pga.sg_total.notna().sum()))} مشاركة لها قيمة.',
   f'مجموع sg_total ÷ عدد sg_total = {f2(sg_mean)}',
   'الضربات المكتسبة تُقاس مقابل المجال، فالقيمة قرب الصفر متوقعة؛ والمتوسط السالب يعكس أن اللاعبين ذوي القيم مجموعة جزئية.',
   f'المتوسط {f2(sg_mean)}، أقل قليلاً من الصفر، فالمشاركات التي تحمل قيمة ضربات مكتسبة أضعف هامشياً من الأساس الذي تُقاس عليه.',
   'مثل متوسط يُقاس مقابل القاعة لا مقابل الصفر.',
   'يحذر من أن الضربات المكتسبة مقياس نسبي لا نتيجة مطلقة.'),
 'Total prize money in the file': (
   'إجمالي الجوائز في الملف',
   f'البطولات الـ{events} تحمل ${f1(purse_total)} مليون من الجوائز، من ${f1(pga.groupby("tournament.name").purse.first().min())} مليون إلى ${f1(purse_max)} مليون.',
   f'مجموع جائزة واحدة لكل بطولة = {f1(purse_total)} (مليون دولار)',
   'الجائزة مسجّلة بالمليون دولار مرة لكل بطولة، والإجمالي يضيف كل بطولة مرة واحدة.',
   f'الملف يغطي ${f1(purse_total)} مليون جوائز، وأكبر جائزة ${f1(purse_max)} مليون في {purse_max_name}.',
   'مثل جمع رفوف الجوائز لكل أكشاك السوق.',
   'يعطي بُعد المال في الموسم الذي يسجّله الملف فعلاً.'),
 'Largest purse in the season': (
   'أكبر جائزة في الموسم',
   f'{purse_max_name} تحمل أكبر جائزة عند ${f1(purse_max)} مليون، أي {purse_max / pga.groupby("tournament.name").purse.first().min():.1f} أضعاف الأصغر.',
   f'أقصى جائزة = {f1(purse_max)}؛ أدنى جائزة = {f1(pga.groupby("tournament.name").purse.first().min())}',
   'الجائزة لكل بطولة وبالمليون دولار كما هي مطبوعة.',
   f'مدى الجوائز من ${f1(pga.groupby("tournament.name").purse.first().min())} مليون إلى ${f1(purse_max)} مليون، أي فرق {purse_max / pga.groupby("tournament.name").purse.first().min():.1f} أضعاف داخل موسم واحد.',
   'مثل كشك في السوق يدفع عشرة أضعاف جائزة آخر.',
   'يبيّن أن المال ليس بديلاً عن قوة المجال في هذا الملف.'),
 'Duplicate player-event row': (
   'صف لاعب–بطولة مكرر',
   f'{dup.iloc[0].player} يظهر مرتين في {dup.iloc[0]["tournament.name"]} يوم {dup.iloc[0].date}، مرة بنهاية {dup.iloc[0].Finish} ومرة بنهاية {dup.iloc[1].Finish}، وكلتاهما بـ{int(dup.iloc[0].strokes)} ضربة.',
   f'صفان بالمعرّفين نفسيهما tournament.id وplayer.id = {len(dup)} زوج، بقيمتي نهاية متعارضتين',
   'الصفان يحملان الضربات نفسها، فأحد رقمي النهاية خاطئ والنتيجة نفسها غير متنازع عليها.',
   f'الملف يحتوي تكراراً متعارضاً واحداً: اللاعب والبطولة نفساهما بمركزين مختلفين، فعدّ المشاركات يعطي {n0(M)} صفاً لكن {n0(M - len(dup) // 2)} مشاركة مختلفة.',
   'مثل فاتورة أُدخلت مرتين بإجماليين مختلفين.',
   'تكرار حقيقي يضخم أي عدّ لكل بطولة ويجب معالجته صراحة.'),
 'Made-cut entries with no finishing position': (
   'مشاركات تجاوزت التصفية بلا مركز نهاية',
   f'{n0(miss_finish)} مشاركة معلّمة بأنها تجاوزت التصفية لكنها بلا قيمة Finish.',
   f'الصفوف التي فيها made_cut = 1 وFinish فارغ = {n0(miss_finish)} من {n0(int((pga.made_cut == 1).sum()))}',
   'Finish عمود نصي، والعلم والنص يتعارضان في هذه الصفوف.',
   f'{n0(miss_finish)} من {n0(int((pga.made_cut == 1).sum()))} مشاركة متجاوزة ({pc(miss_finish / (pga.made_cut == 1).sum())}) بلا مركز نهاية، فأي متوسط نهاية محسوب من العمود يحذفها بصمت.',
   'مثل نتيجة سباق تقول إن المتسابق أكمل ولا تقول في أي مركز.',
   'أكبر فجوة منفردة في ملف الغولف وهي تحيّز أي متوسط لمركز النهاية.'),
 'Missed-cut entries with a finishing position': (
   'مشاركات لم تتجاوز التصفية ولها مركز نهاية',
   f'{n0(odd_finish)} مشاركة معلّمة بأنها لم تتجاوز التصفية لكنها تحمل قيمة Finish غير CUT.',
   f'الصفوف التي فيها made_cut = 0 وFinish ليست CUT وليست فارغة = {n0(odd_finish)}',
   'العلم والنص يتعارضان هنا في الاتجاه المعاكس.',
   f'{n0(odd_finish)} مشاركة تخالف علم التصفية، فلا يمكن الوثوق بحقلي النهاية معاً دون قاعدة.',
   'مثل تذكرة مكتوب عليها «لم يُسمح بالدخول» وعليها رقم مقعد.',
   'هو الصورة المقابلة للمواضع الغائبة ويؤكد أن حقلي النهاية غير موثوقين.'),
 'Event with no winner row': (
   'بطولة بلا صف فائز',
   f'{len(no_winner)} من {events} بطولة لا تحتوي صفاً بمركز نهاية 1: {", ".join(no_winner.index.tolist()) if len(no_winner) else "لا شيء"}.',
   f'البطولات التي فيها صفر صفوف بـpos = 1 = {len(no_winner)} من {events}',
   'المركز عمود رقمي فارغ في معظم المشاركات، والفائز يجب أن يحمل pos = 1.',
   f'بطولة واحدة ({", ".join(no_winner.index.tolist()) if len(no_winner) else "لا شيء"}) بلا صف فائز، فالملف لا يستطيع الإجابة من فاز بكل بطولة في الموسم.',
   'مثل تقرير بطولة تمزقت منه صفحة البطل.',
   'فجوة تغطية تمنع استخراج قائمة فائزين كاملة من هذا الملف وحده.'),
 'Average and largest field size': (
   'متوسط حجم المجال وأكبره',
   f'البطولات بمتوسط {f1(field.mean())} مشاركة، من {int(field.min())} إلى {int(field.max())}.',
   f'متوسط المشاركات لكل بطولة = {f1(field.mean())}؛ الأقصى = {int(field.max())}؛ الأدنى = {int(field.min())}',
   'حجم المجال هو عدد الصفوف لكل بطولة ويشمل كل من بدأ اللعب.',
   f'أحجام المجالات من {int(field.min())} إلى {int(field.max())}، وهذا الانتشار يغيّر حساب التصفية في كل بطولة.',
   'مثل سوق يتفاوت من كشك زاوية إلى مستودع.',
   'حجم المجال يحدد كم لاعباً يمكن أن يبقى بعد التصفية وهو مدخل للمحاكاة.'),
 'Average score to par across the file': (
   'متوسط النتيجة مقابل البار في الملف',
   f'المشاركات تسجّل {f2(strokes_mean)} ضربة مقابل البار في المتوسط.',
   f'متوسط (strokes − hole_par) عبر {n0(M)} صفاً = {f2(strokes_mean)}',
   'hole_par هو بار البطولة كما هو مطبوع؛ ومن لعب جولات أقل له إجمالي أصغر، وهذا يجرّ المتوسط نحو الصفر.',
   f'المتوسط {f2(strokes_mean)} مقابل البار، لكن من لم يتجاوز التصفية لعب جولتين فقط، فالرقم يخلط أعداداً مختلفة من الجولات.',
   'مثل متوسط إنفاق زبائن غادروا بعد الرف الأول مع من بقوا اليوم كله.',
   'يبيّن لماذا تلزم أرقام لكل جولة قبل مقارنة اللاعبين.'),
 'Best strokes-gained average with eight or more entries': (
   'أفضل متوسط ضربات مكتسبة بثماني مشاركات أو أكثر',
   f'{top_sg.index[0]} سجّل {f2(float(top_sg.sg.iloc[0]))} ضربة مكتسبة في المتوسط عبر {int(top_sg.n.iloc[0])} مشاركة، وهو أفضل معدل في الملف بثماني بطولات على الأقل.',
   f'{f2(float(top_sg.sg.iloc[0]))} ضربة مكتسبة لكل مشاركة عبر {int(top_sg.n.iloc[0])} مشاركة',
   'حد الثماني مشاركات يبعد الأسبوع الجيد الواحد عن القمة.',
   f'{top_sg.index[0]} يكسب {f2(float(top_sg.sg.iloc[0]))} ضربة لكل مشاركة، أي {f2(float(top_sg.sg.iloc[0]) - sg_mean)} أفضل من متوسط المجال.',
   'مثل الزبون الذي يوفّر أكثر من غيره في كل زيارة.',
   'يحوّل عمود الضربات المكتسبة إلى ترتيب لاعبين بحد أدنى معلن.'),
 'Correlation between putting and finishing position': (
   'الارتباط بين الإدخال (البتنج) ومركز النهاية',
   f'الضربات المكتسبة في الإدخال ترتبط بمركز النهاية بمعامل {putt:.3f} عبر {n0(int(pga[["sg_putt", "pos"]].dropna().shape[0]))} مشاركة، مقابل {corr:.3f} لمجموع الضربات المكتسبة.',
   f'r(sg_putt, pos) = {putt:.3f}؛ r(sg_total, pos) = {corr:.3f}',
   'كلاهما ارتباط بيرسون مقابل عمود المركز نفسه.',
   f'الإدخال وحده يرتبط بـ{putt:.3f}، أضعف من {corr:.3f} لمجموع الضربات المكتسبة، فلا جزء واحد من اللعبة يفسر النهاية كالمجموع.',
   'مثل منتج واحد يفسر جزءاً من ترتيب المتجر لا كله.',
   'يبيّن لماذا تستخدم المحاكاة مجموع الضربات المكتسبة لا الإدخال.'),
})
