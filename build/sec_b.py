"""Section B: Italian Serie A 1929/30-2021/22."""
import pandas as pd, numpy as np
from model import it, ef, n0, f1, f2, f3, pc, season_label
from rec import A, register_ar

M = len(it)
G = int(it.totgoal.sum())
gpg = G / M
hw = (it.res == 'H').mean(); dr = (it.res == 'D').mean(); aw = (it.res == 'A').mean()
seasons = sorted(it.Season.unique().astype(int))
dec = it.groupby('decade').apply(lambda d: pd.Series({'n': len(d), 'gpg': d.totgoal.mean(),
                                                     'hw': (d.res == 'H').mean(), 'dr': (d.res == 'D').mean()}))
seas = it.groupby('Season').apply(lambda d: pd.Series({'n': len(d), 'gpg': d.totgoal.mean(), 'teams': d.home.nunique()}))
top_g = seas.gpg.idxmax(); low_g = seas.gpg.idxmin()
zero = ((it.hgoal == 0) & (it.vgoal == 0)).mean()
big = it.sort_values('margin', ascending=False).iloc[0]
club_seasons = it.groupby('home').Season.nunique().sort_values(ascending=False)
gap = [(int(a), int(b)) for a, b in zip(seasons, seasons[1:]) if b - a > 1]
gaps_txt = ', '.join(f'{a + 1}–{b - 1}' for a, b in gap)
g45 = it[it.Season == 1945]; g46 = it[it.Season == 1946]; g47 = it[it.Season == 1947]
juve = it[it.home == 'Juventus']
juve_hw = (juve.res == 'H').mean()
ef70 = ef[(ef.Season >= 1970) & (ef.Season <= 1979)]; it70 = it[(it.Season >= 1970) & (it.Season <= 1979)]
ef70_g = ef70.totgoal.mean(); it70_g = it70.totgoal.mean()
ef10 = ef[(ef.Season >= 2010)]; it10 = it[(it.Season >= 2010)]
ef10_g = ef10.totgoal.mean(); it10_g = it10.totgoal.mean()
peak_hw_dec = dec.hw.idxmax()

A('B', 'italian_football', n0(M),
  ('Matches recorded in the Serie A file',
   f'italian_football holds {n0(M)} top-flight Italian league matches from {season_label(seasons[0])} to {season_label(seasons[-1])}.',
   f'count of rows = {n0(M)} matches',
   'The file covers the first tier only; Serie B and below are not included.',
   f'{len(seasons)} seasons of Serie A are present, with the war seasons missing ({gaps_txt}).',
   'Like a single notebook for the top Italian division, one line per match.',
   'It is the denominator for every Italian figure in this app.'),
  num=M)

A('B', 'italian_football', f3(gpg),
  ('Goals per match in Serie A',
   f'The {n0(G)} goals in {n0(M)} matches average {f3(gpg)} a game.',
   f'{n0(G)} ÷ {n0(M)} = {f3(gpg)} goals per match',
   'Goals come from hgoal and vgoal, which match the printed FT score in every row.',
   f'Serie A averaged {f3(gpg)} goals a match, {f3(gpg - ef.totgoal.mean())} below the English file’s {f3(ef.totgoal.mean())}.',
   'Like a shop with slightly smaller baskets than the one across the border.',
   'It is the Italian baseline that the decade and comparison screens work from.'),
  num=gpg)

A('B', 'italian_football', pc(hw),
  ('Home-win share in Serie A',
   f'{pc(hw)} of {n0(M)} Serie A matches were won by the home side.',
   f'{n0(hw * M)} home wins ÷ {n0(M)} × 100 = {pc(hw)}',
   'The result is rebuilt from the two goal columns, not from a supplied label.',
   f'Italian home advantage at {pc(hw)} is {(hw - (ef.result == "H").mean()) * 100:.1f} points below the English figure of {pc((ef.result == "H").mean())}.',
   'Like the same home-street effect, a little weaker.',
   'The England–Italy gap in home advantage is one of the comparison screen’s findings.'),
  num=hw)

A('B', 'italian_football', pc(dr),
  ('Draw rate in Serie A',
   f'{pc(dr)} of Serie A matches ended level ({n0(dr * M)} of {n0(M)}).',
   f'{n0(dr * M)} draws ÷ {n0(M)} × 100 = {pc(dr)}',
   'Draws are matches where hgoal equals vgoal.',
   f'Serie A draws {pc(dr)} of matches against {pc((ef.result == "D").mean())} in England, {(dr - (ef.result == "D").mean()) * 100:.1f} points more often.',
   'Like a market where more deals close with nobody winning.',
   'A higher draw rate changes how many points a season yields and how a table looks.'),
  num=dr)

A('B', 'italian_football', f3(float(dec.gpg.loc[1920])),
  ('Goals per match in the first Serie A decade',
   f'The 1920s rows ({n0(int(dec.n.loc[1920]))} matches, {season_label(seasons[0])} onwards) average {f3(float(dec.gpg.loc[1920]))} goals a match.',
   f'{n0(int(dec.n.loc[1920]))} matches in the 1920s, {f3(float(dec.gpg.loc[1920]))} goals each',
   'The 1920s decade holds only the first two seasons in the file, so it is a small sample.',
   f'The earliest Serie A decade scored {f3(float(dec.gpg.loc[1920]))} a match, the highest decade average in the Italian file.',
   'Like the first years of a shop when every customer bought more.',
   'It anchors the long-run fall in Italian scoring.'),
  num=float(dec.gpg.loc[1920]))

A('B', 'italian_football', f3(float(dec.gpg.loc[1970])),
  ('Goals per match in the 1970s',
   f'The 1970s ({n0(int(dec.n.loc[1970]))} matches) average {f3(float(dec.gpg.loc[1970]))} goals, the lowest decade in the file.',
   f'{n0(int(dec.n.loc[1970]))} matches, {f3(float(dec.gpg.loc[1970]))} goals each',
   'Decades use the season start year; the 1970s rows are complete seasons.',
   f'Italian scoring bottomed in the 1970s at {f3(float(dec.gpg.loc[1970]))} a match, {f3(float(dec.gpg.loc[1920]) - float(dec.gpg.loc[1970]))} below the 1920s.',
   'Like a shop that tightened its measures for a decade.',
   'The 1970s trough is the low point against which the modern recovery is read.'),
  num=float(dec.gpg.loc[1970]))

A('B', 'italian_football', f3(float(seas.loc[low_g, 'gpg'])) + f' ({season_label(low_g)})',
  ('Lowest-scoring Serie A season',
   f'{season_label(low_g)} produced {f3(float(seas.loc[low_g, "gpg"]))} goals a match over {n0(int(seas.loc[low_g, "n"]))} matches.',
   f'{season_label(low_g)}: goals ÷ {n0(int(seas.loc[low_g, "n"]))} matches = {f3(float(seas.loc[low_g, "gpg"]))}',
   'The season had 16 clubs, so its match count is smaller than a modern season.',
   f'{season_label(low_g)} is the leanest season in Serie A at {f3(float(seas.loc[low_g, "gpg"]))} goals a match.',
   'Like the year the market was emptiest.',
   'It marks the floor of the Italian scoring range.'),
  num=float(seas.loc[low_g, 'gpg']))

A('B', 'italian_football', f3(float(seas.loc[top_g, 'gpg'])) + f' ({season_label(top_g)})',
  ('Highest-scoring Serie A season',
   f'{season_label(top_g)} produced {f3(float(seas.loc[top_g, "gpg"]))} goals a match over {n0(int(seas.loc[top_g, "n"]))} matches.',
   f'{season_label(top_g)}: goals ÷ {n0(int(seas.loc[top_g, "n"]))} matches = {f3(float(seas.loc[top_g, "gpg"]))}',
   'Post-war seasons had larger leagues, so the match count is higher than in the 1970s.',
   f'{season_label(top_g)} is the highest-scoring season at {f3(float(seas.loc[top_g, "gpg"]))}, {f3(float(seas.loc[top_g, "gpg"]) - float(seas.loc[low_g, "gpg"]))} above the lowest.',
   'Like the year the market was fullest.',
   'Together with the lowest season it brackets Italian scoring.'),
  num=float(seas.loc[top_g, 'gpg']))

A('B', 'italian_football', pc(zero),
  ('Share of goalless draws in Serie A',
   f'{n0(zero * M)} of {n0(M)} Serie A matches finished 0-0 ({pc(zero)}).',
   f'{n0(zero * M)} ÷ {n0(M)} × 100 = {pc(zero)}',
   'Counts matches where both goal columns are zero.',
   f'Goalless draws are {pc(zero)} in Italy against {pc((ef.FT == "0-0").mean())} in England.',
   'Like two shops that both shut early on the same days.',
   'It is the clearest single number behind Serie A’s reputation for tight games.'),
  num=zero)

A('B', 'italian_football', f'{int(big.hgoal)}–{int(big.vgoal)}',
  ('Largest win in the Serie A file',
   f'The biggest win is {big.home} {big.FT} {big.visitor} on {big.Date} ({season_label(big.Season)}).',
   f'margin = {int(big.hgoal)} − {int(big.vgoal)} = {int(big.margin)} goals',
   'Margin is recomputed from the goal columns and is the maximum of that column.',
   f'The largest Italian win in {n0(M)} matches is a {int(big.margin)}-goal margin, {f2(it.margin.mean())} goals above the average margin of {f2(it.margin.mean())}.',
   'Like the one day the market was emptied by a single buyer.',
   'It shows the tail of the Italian distribution.'),
  num=int(big.margin))

A('B', 'italian_football', f'{club_seasons.index[0]} ({int(club_seasons.iloc[0])})',
  ('Club with the most Serie A seasons',
   f'{club_seasons.index[0]} appears in {int(club_seasons.iloc[0])} of the {len(seasons)} seasons in the file, more than any other club.',
   f'seasons with {club_seasons.index[0]} as home team = {int(club_seasons.iloc[0])} of {len(seasons)}',
   'Counts seasons in which the club appears as the home team at least once.',
   f'{club_seasons.index[0]} is present in {int(club_seasons.iloc[0])} of {len(seasons)} seasons, {pc(club_seasons.iloc[0] / len(seasons))} of the Italian file.',
   'Like the tenant who never moved out.',
   'It identifies the club whose record best represents the league over time.'),
  num=int(club_seasons.iloc[0]))

A('B', 'italian_football', f'{len(seasons)}',
  ('Seasons present in the Serie A file',
   f'The file holds {len(seasons)} seasons between {season_label(seasons[0])} and {season_label(seasons[-1])}; the seasons {gaps_txt} are absent.',
   f'{season_label(seasons[-1])} − {season_label(seasons[0])} spans {seasons[-1] - seasons[0] + 1} labels; rows exist for {len(seasons)}',
   'Absent seasons are treated as missing, not as seasons with no matches played.',
   f'{seasons[-1] - seasons[0] + 1 - len(seasons)} season labels are missing, all in the Second World War years, so league-wide Italian trends have a gap there.',
   'Like a ledger with a few pages torn out during a war.',
   'Any Italian time series must break at the war gap rather than interpolate through it.'),
  num=len(seasons))

A('B', 'italian_football', n0(len(g45)),
  ('Matches in the 1945/46 season',
   f'The 1945/46 season holds {n0(len(g45))} matches with {g45.home.nunique()} different home clubs, against {n0(len(g46))} matches in 1946/47.',
   f'{n0(len(g45))} matches, {g45.home.nunique()} clubs; a full double round-robin would need {g45.home.nunique() * (g45.home.nunique() - 1)}',
   'The 1945/46 championship was split into northern and southern groups, so the double round-robin formula does not apply.',
   f'The 1945/46 season is structurally different from every other: {g45.home.nunique()} clubs in split groups rather than one table, so its totals are not comparable with a normal season.',
   'Like a league that ran two separate competitions and merged the results.',
   'It is the reason season-by-season Italian totals jump at 1945 and must be read with the group structure in mind.'),
  num=len(g45))

A('B', 'italian_football', f'{n0(len(g46))} / {n0(len(g47))}',
  ('Matches in the two seasons after the war',
   f'1946/47 holds {n0(len(g46))} matches with {g46.home.nunique()} clubs (a full season would need {g46.home.nunique() * (g46.home.nunique() - 1)}); 1947/48 holds {n0(len(g47))} with {g47.home.nunique()} clubs (needs {g47.home.nunique() * (g47.home.nunique() - 1)}).',
   f'1946/47: {n0(len(g46))} vs {g46.home.nunique() * (g46.home.nunique() - 1)} expected; 1947/48: {n0(len(g47))} vs {g47.home.nunique() * (g47.home.nunique() - 1)}',
   'The expected count assumes every club played every other twice, which the post-war reconstruction seasons did not do.',
   f'Both post-war seasons are short of a full round-robin by {g46.home.nunique() * (g46.home.nunique() - 1) - len(g46)} and {g47.home.nunique() * (g47.home.nunique() - 1) - len(g47)} matches, so their totals are not comparable with 380-match modern seasons.',
   'Like a season that was stitched together from unfinished parts.',
   'It confirms the coverage gap is not only the missing war years but also the shape of the first seasons back.'),
  num=len(g46))

A('B', 'italian_football', pc(juve_hw),
  ('Juventus home-win rate',
   f'Juventus won {pc(juve_hw)} of its {n0(len(juve))} home matches in the file, against a league home-win rate of {pc(hw)}.',
   f'{n0(juve_hw * len(juve))} ÷ {n0(len(juve))} × 100 = {pc(juve_hw)}',
   'Counts only matches where Juventus is the home team; the club appears in the file under a single name.',
   f'Juventus wins {pc(juve_hw)} at home, {(juve_hw - hw) * 100:.1f} points above the league average, on a sample of {n0(len(juve))} matches.',
   'Like the shop on the busiest corner beating the street average.',
   'It turns the Italian home-advantage figure into a club-level number with a large sample.'),
  num=juve_hw)

A('B', 'italian_football', f'{f3(it70_g)} / {f3(ef70_g)}',
  ('Serie A and the English league in the 1970s',
   f'In the 1970s Serie A averaged {f3(it70_g)} goals a match ({n0(len(it70))} matches) and the English file {f3(ef70_g)} ({n0(len(ef70))} matches).',
   f'Italy: {f3(it70_g)}; England: {f3(ef70_g)}; difference {f3(ef70_g - it70_g)}',
   'Both figures cover the same calendar decade and every tier present in each file, so the English number includes divisions 2 to 4.',
   f'English football scored {f3(ef70_g - it70_g)} goals a match more than Serie A in the 1970s, the widest gap between the two files in any decade.',
   'Like two shops on the same street with very different average baskets.',
   'It isolates the decade when the two leagues diverged most, which the comparison screen plots.'),
  num=it70_g)

A('B', 'italian_football', f'{f3(it10_g)} / {f3(ef10_g)}',
  ('Serie A and the English league since 2010',
   f'Since 2010 Serie A has averaged {f3(it10_g)} goals a match ({n0(len(it10))} matches) and the English file {f3(ef10_g)} ({n0(len(ef10))} matches).',
   f'Italy: {f3(it10_g)}; England: {f3(ef10_g)}; difference {f3(ef10_g - it10_g)}',
   'The English figure again spans all four tiers; the Italian one is the top division only.',
   f'The two leagues have converged: since 2010 the gap is {f3(ef10_g - it10_g)} goals a match against {f3(ef70_g - it70_g)} in the 1970s.',
   'Like two shops that slowly started pricing the same.',
   'It shows the divergence was a period, not a permanent difference between the leagues.'),
  num=it10_g)

A('B', 'italian_football', pc(float(dec.hw.loc[peak_hw_dec])),
  ('Decade with the strongest home advantage in Serie A',
   f'The {int(peak_hw_dec)}s had the highest home-win share in the Italian file at {pc(float(dec.hw.loc[peak_hw_dec]))}, against {pc(hw)} across all seasons.',
   f'{pc(float(dec.hw.loc[peak_hw_dec]))} home wins in the {int(peak_hw_dec)}s against {pc(hw)} all-time',
   'Decades use the season start year and include every match in the file for those seasons.',
   f'Italian home advantage peaked in the {int(peak_hw_dec)}s at {pc(float(dec.hw.loc[peak_hw_dec]))} and has since fallen to {pc(float(dec.hw.loc[2020]))} in the 2020s.',
   'Like a home-street edge that was strongest in one era.',
   'It shows home advantage moves over decades in Italy too, so a single average hides real change.'),
  num=float(dec.hw.loc[peak_hw_dec]))

register_ar('B', {
 'Matches recorded in the Serie A file': (
   'المباريات المسجّلة في ملف سيري آ',
   f'ملف italian_football يحتوي {n0(M)} مباراة في الدرجة الأولى الإيطالية من موسم {season_label(seasons[0])} إلى {season_label(seasons[-1])}.',
   f'عدد الصفوف = {n0(M)} مباراة',
   'الملف يغطي الدرجة الأولى فقط؛ الدرجة الثانية وما تحتها غير مشمولة.',
   f'{len(seasons)} موسماً من سيري آ موجودة، مع غياب مواسم الحرب ({gaps_txt}).',
   'مثل دفتر واحد للدرجة الأولى الإيطالية، سطر لكل مباراة.',
   'هو المقام لكل رقم إيطالي في هذا التطبيق.'),
 'Goals per match in Serie A': (
   'الأهداف لكل مباراة في سيري آ',
   f'{n0(G)} هدفاً في {n0(M)} مباراة بمتوسط {f3(gpg)} للمباراة.',
   f'{n0(G)} ÷ {n0(M)} = {f3(gpg)} هدف/مباراة',
   'الأهداف من hgoal وvgoal، وهما يطابقان النتيجة المطبوعة في كل صف.',
   f'سيري آ سجّلت {f3(gpg)} هدفاً للمباراة، أي {f3(gpg - ef.totgoal.mean())} أقل من {f3(ef.totgoal.mean())} في الملف الإنجليزي.',
   'مثل متجر سلاله أصغر قليلاً من المتجر المجاور.',
   'هو خط الأساس الإيطالي الذي تعمل عليه شاشتا السلاسل والمقارنة.'),
 'Home-win share in Serie A': (
   'نسبة فوز أصحاب الأرض في سيري آ',
   f'{pc(hw)} من {n0(M)} مباراة في سيري آ فاز بها صاحب الأرض.',
   f'{n0(hw * M)} فوز أرض ÷ {n0(M)} × 100 = {pc(hw)}',
   'النتيجة معاد بناؤها من عمودي الهدفين لا من تصنيف جاهز.',
   f'أفضلية الأرض الإيطالية عند {pc(hw)} أقل بـ{(hw - (ef.result == "H").mean()) * 100:.1f} نقطة من الرقم الإنجليزي {pc((ef.result == "H").mean())}.',
   'مثل أثر الشارع نفسه لكن أضعف قليلاً.',
   'الفارق الإنجليزي–الإيطالي في أفضلية الأرض أحد نتائج شاشة المقارنة.'),
 'Draw rate in Serie A': (
   'نسبة التعادل في سيري آ',
   f'{pc(dr)} من مباريات سيري آ انتهت بالتعادل ({n0(dr * M)} من {n0(M)}).',
   f'{n0(dr * M)} تعادل ÷ {n0(M)} × 100 = {pc(dr)}',
   'التعادلات هي المباريات التي يتساوى فيها hgoal وvgoal.',
   f'سيري آ تتعادل في {pc(dr)} من المباريات مقابل {pc((ef.result == "D").mean())} في إنجلترا، أي {(dr - (ef.result == "D").mean()) * 100:.1f} نقطة أكثر.',
   'مثل سوق تُغلق فيه صفقات أكثر دون رابح.',
   'نسبة التعادل الأعلى تغيّر عدد النقاط في الموسم وشكل الجدول.'),
 'Goals per match in the first Serie A decade': (
   'الأهداف لكل مباراة في أول عقد لسيري آ',
   f'صفوف العشرينيات ({n0(int(dec.n.loc[1920]))} مباراة، من {season_label(seasons[0])}) بمتوسط {f3(float(dec.gpg.loc[1920]))} هدفاً للمباراة.',
   f'{n0(int(dec.n.loc[1920]))} مباراة في العشرينيات بمعدل {f3(float(dec.gpg.loc[1920]))}',
   'عقد العشرينيات يحتوي أول موسمين في الملف فقط، فهو عينة صغيرة.',
   f'أقدم عقد في سيري آ سجّل {f3(float(dec.gpg.loc[1920]))} للمباراة، وهو أعلى متوسط عقد في الملف الإيطالي.',
   'مثل سنوات المتجر الأولى حين كان كل زبون يشتري أكثر.',
   'يثبّت الهبوط الطويل في التسجيل الإيطالي.'),
 'Goals per match in the 1970s': (
   'الأهداف لكل مباراة في السبعينيات',
   f'السبعينيات ({n0(int(dec.n.loc[1970]))} مباراة) بمتوسط {f3(float(dec.gpg.loc[1970]))} هدفاً، وهو أدنى عقد في الملف.',
   f'{n0(int(dec.n.loc[1970]))} مباراة بمعدل {f3(float(dec.gpg.loc[1970]))}',
   'العقود مبنية على سنة بداية الموسم، وصفوف السبعينيات مواسم كاملة.',
   f'التسجيل الإيطالي بلغ أدنى مستوى في السبعينيات عند {f3(float(dec.gpg.loc[1970]))}، أي {f3(float(dec.gpg.loc[1920]) - float(dec.gpg.loc[1970]))} أقل من العشرينيات.',
   'مثل متجر ضيّق مقاييسه لعقد كامل.',
   'قاع السبعينيات هو النقطة التي تُقرأ منها العودة الحديثة.'),
 'Lowest-scoring Serie A season': (
   'أقل موسم تسجيلاً في سيري آ',
   f'موسم {season_label(low_g)} أنتج {f3(float(seas.loc[low_g, "gpg"]))} هدفاً للمباراة في {n0(int(seas.loc[low_g, "n"]))} مباراة.',
   f'{season_label(low_g)}: أهداف ÷ {n0(int(seas.loc[low_g, "n"]))} مباراة = {f3(float(seas.loc[low_g, "gpg"]))}',
   'الموسم كان بـ16 نادياً، فعدد مبارياته أقل من موسم حديث.',
   f'{season_label(low_g)} أضعف موسم في سيري آ بمعدل {f3(float(seas.loc[low_g, "gpg"]))} هدفاً للمباراة.',
   'مثل السنة التي كان فيها السوق أفرغ ما يكون.',
   'يحدد أرضية نطاق التسجيل الإيطالي.'),
 'Highest-scoring Serie A season': (
   'أعلى موسم تسجيلاً في سيري آ',
   f'موسم {season_label(top_g)} أنتج {f3(float(seas.loc[top_g, "gpg"]))} هدفاً للمباراة في {n0(int(seas.loc[top_g, "n"]))} مباراة.',
   f'{season_label(top_g)}: أهداف ÷ {n0(int(seas.loc[top_g, "n"]))} مباراة = {f3(float(seas.loc[top_g, "gpg"]))}',
   'مواسم ما بعد الحرب كانت بدوريات أكبر، فعدد المباريات أعلى من السبعينيات.',
   f'{season_label(top_g)} أعلى موسم تسجيلاً عند {f3(float(seas.loc[top_g, "gpg"]))}، أي {f3(float(seas.loc[top_g, "gpg"]) - float(seas.loc[low_g, "gpg"]))} فوق الأدنى.',
   'مثل السنة التي كان فيها السوق أمتلأ ما يكون.',
   'مع أقل موسم يحددان نطاق التسجيل الإيطالي.'),
 'Share of goalless draws in Serie A': (
   'نسبة التعادل السلبي في سيري آ',
   f'{n0(zero * M)} من {n0(M)} مباراة في سيري آ انتهت 0-0 ({pc(zero)}).',
   f'{n0(zero * M)} ÷ {n0(M)} × 100 = {pc(zero)}',
   'تُحتسب المباريات التي يكون فيها عمودا الهدفين صفراً.',
   f'التعادل السلبي {pc(zero)} في إيطاليا مقابل {pc((ef.FT == "0-0").mean())} في إنجلترا.',
   'مثل متجرين يغلقان مبكراً في الأيام نفسها.',
   'هو أوضح رقم واحد وراء سمعة سيري آ بالمباريات المغلقة.'),
 'Largest win in the Serie A file': (
   'أكبر فوز في ملف سيري آ',
   f'أكبر فوز هو {big.home} {big.FT} {big.visitor} في {big.Date} ({season_label(big.Season)}).',
   f'الفارق = {int(big.hgoal)} − {int(big.vgoal)} = {int(big.margin)} هدفاً',
   'الفارق محسوب من عمودي الهدفين وهو أقصى قيمة في العمود.',
   f'أكبر فوز إيطالي في {n0(M)} مباراة بفارق {int(big.margin)} أهداف، أي {f2(big.margin - it.margin.mean())} فوق متوسط الفارق {f2(it.margin.mean())}.',
   'مثل اليوم الذي أفرغ فيه مشترٍ واحد السوق.',
   'يبيّن ذيل التوزيع الإيطالي.'),
 'Club with the most Serie A seasons': (
   'النادي الأكثر مواسماً في سيري آ',
   f'{club_seasons.index[0]} ظهر في {int(club_seasons.iloc[0])} من {len(seasons)} موسماً في الملف، أكثر من أي نادٍ آخر.',
   f'المواسم التي ظهر فيها {club_seasons.index[0]} كفريق أرض = {int(club_seasons.iloc[0])} من {len(seasons)}',
   'تُحتسب المواسم التي ظهر فيها النادي كفريق أرض مرة واحدة على الأقل.',
   f'{club_seasons.index[0]} موجود في {int(club_seasons.iloc[0])} من {len(seasons)} موسماً، أي {pc(club_seasons.iloc[0] / len(seasons))} من الملف الإيطالي.',
   'مثل المستأجر الذي لم ينتقل أبداً.',
   'يحدد النادي الذي يمثل سجل الدوري عبر الزمن أفضل تمثيل.'),
 'Seasons present in the Serie A file': (
   'المواسم الموجودة في ملف سيري آ',
   f'الملف يحتوي {len(seasons)} موسماً بين {season_label(seasons[0])} و{season_label(seasons[-1])}؛ والمواسم {gaps_txt} غائبة.',
   f'من {season_label(seasons[0])} إلى {season_label(seasons[-1])} مدى {seasons[-1] - seasons[0] + 1} موسماً؛ والصفوف موجودة لـ{len(seasons)}',
   'المواسم الغائبة تُعامل كغياب لا كمواسم بلا مباريات.',
   f'{seasons[-1] - seasons[0] + 1 - len(seasons)} موسماً غائب، كلها في سنوات الحرب العالمية الثانية، فالاتجاهات الإيطالية فيها فجوة هناك.',
   'مثل دفتر تمزقت منه صفحات أثناء حرب.',
   'أي سلسلة زمنية إيطالية يجب أن تنقطع عند فجوة الحرب لا أن تُستكمل تقديراً.'),
 'Matches in the 1945/46 season': (
   'مباريات موسم 1945/46',
   f'موسم 1945/46 يحتوي {n0(len(g45))} مباراة بـ{g45.home.nunique()} نادياً مضيفاً، مقابل {n0(len(g46))} مباراة في 1946/47.',
   f'{n0(len(g45))} مباراة و{g45.home.nunique()} نادياً؛ والدوري الكامل يحتاج {g45.home.nunique() * (g45.home.nunique() - 1)}',
   'بطولة 1945/46 كانت مقسّمة إلى مجموعتين شمالية وجنوبية، فمعادلة الذهاب والعودة لا تنطبق.',
   f'موسم 1945/46 مختلف بنيوياً عن كل المواسم: {g45.home.nunique()} نادياً في مجموعات منفصلة لا في جدول واحد، فإجمالياته لا تُقارن بموسم عادي.',
   'مثل دوري أدار مسابقتين منفصلتين ثم دمج النتائج.',
   'هو سبب القفزة في الإجماليات الإيطالية عند 1945، ويجب قراءتها مع بنية المجموعات.'),
 'Matches in the two seasons after the war': (
   'مباريات الموسمين بعد الحرب',
   f'موسم 1946/47 يحتوي {n0(len(g46))} مباراة بـ{g46.home.nunique()} نادياً (الموسم الكامل يحتاج {g46.home.nunique() * (g46.home.nunique() - 1)})؛ وموسم 1947/48 يحتوي {n0(len(g47))} بـ{g47.home.nunique()} نادياً (يحتاج {g47.home.nunique() * (g47.home.nunique() - 1)}).',
   f'1946/47: {n0(len(g46))} مقابل {g46.home.nunique() * (g46.home.nunique() - 1)} متوقعة؛ 1947/48: {n0(len(g47))} مقابل {g47.home.nunique() * (g47.home.nunique() - 1)}',
   'العدد المتوقع يفترض أن كل نادٍ لعب مع كل نادٍ مرتين، وهو ما لم يحدث في مواسم إعادة البناء.',
   f'الموسمان بعد الحرب أقل من دوري كامل بـ{g46.home.nunique() * (g46.home.nunique() - 1) - len(g46)} و{g47.home.nunique() * (g47.home.nunique() - 1) - len(g47)} مباراة، فإجمالياتهما لا تُقارن بالمواسم الحديثة ذات 380 مباراة.',
   'مثل موسم جُمّع من أجزاء غير مكتملة.',
   'يؤكد أن فجوة التغطية ليست المواسم الغائبة فقط بل شكل أول المواسم العائدة.'),
 'Juventus home-win rate': (
   'نسبة فوز يوفنتوس على أرضه',
   f'يوفنتوس فاز في {pc(juve_hw)} من {n0(len(juve))} مباراة على أرضه، مقابل نسبة {pc(hw)} للدوري.',
   f'{n0(juve_hw * len(juve))} ÷ {n0(len(juve))} × 100 = {pc(juve_hw)}',
   'تُحتسب فقط المباريات التي يكون فيها يوفنتوس الفريق المضيف، والنادي يظهر في الملف باسم واحد.',
   f'يوفنتوس يفوز في {pc(juve_hw)} على أرضه، أي {(juve_hw - hw) * 100:.1f} نقطة فوق متوسط الدوري، على عينة {n0(len(juve))} مباراة.',
   'مثل الكشك في أكثر الزوايا ازدحاماً يتجاوز متوسط الشارع.',
   'يحوّل رقم أفضلية الأرض الإيطالية إلى رقم نادٍ بعينة كبيرة.'),
 'Serie A and the English league in the 1970s': (
   'سيري آ والدوري الإنجليزي في السبعينيات',
   f'في السبعينيات سجّلت سيري آ {f3(it70_g)} هدفاً للمباراة ({n0(len(it70))} مباراة) والملف الإنجليزي {f3(ef70_g)} ({n0(len(ef70))} مباراة).',
   f'إيطاليا: {f3(it70_g)}؛ إنجلترا: {f3(ef70_g)}؛ الفرق {f3(ef70_g - it70_g)}',
   'الرقمان يغطيان العقد الميلادي نفسه وكل درجة موجودة في كل ملف، فالرقم الإنجليزي يضم الدرجات 2 إلى 4.',
   f'الكرة الإنجليزية سجّلت {f3(ef70_g - it70_g)} هدفاً أكثر من سيري آ في السبعينيات، وهو أوسع فارق بين الملفين في أي عقد.',
   'مثل متجرين في الشارع نفسه بسلال مختلفة جداً.',
   'يعزل العقد الذي تباعد فيه الدوريَان أكثر، وهو ما ترسمه شاشة المقارنة.'),
 'Serie A and the English league since 2010': (
   'سيري آ والدوري الإنجليزي منذ 2010',
   f'منذ 2010 سجّلت سيري آ {f3(it10_g)} هدفاً للمباراة ({n0(len(it10))} مباراة) والملف الإنجليزي {f3(ef10_g)} ({n0(len(ef10))} مباراة).',
   f'إيطاليا: {f3(it10_g)}؛ إنجلترا: {f3(ef10_g)}؛ الفرق {f3(ef10_g - it10_g)}',
   'الرقم الإنجليزي يضم الدرجات الأربع والرقم الإيطالي الدرجة الأولى فقط.',
   f'الدوريَان تقاربا: منذ 2010 الفارق {f3(ef10_g - it10_g)} هدفاً للمباراة مقابل {f3(ef70_g - it70_g)} في السبعينيات.',
   'مثل متجرين بدآ يتساويان في الأسعار تدريجياً.',
   'يبيّن أن التباعد كان فترة لا فرقاً دائماً بين الدوريَين.'),
 'Decade with the strongest home advantage in Serie A': (
   'العقد صاحب أقوى أفضلية أرض في سيري آ',
   f'عقد {int(peak_hw_dec)} شهد أعلى نسبة فوز لأصحاب الأرض في الملف الإيطالي عند {pc(float(dec.hw.loc[peak_hw_dec]))} مقابل {pc(hw)} لكل المواسم.',
   f'{pc(float(dec.hw.loc[peak_hw_dec]))} فوز أرض في عقد {int(peak_hw_dec)} مقابل {pc(hw)} إجمالاً',
   'العقود مبنية على سنة بداية الموسم وتضم كل مباريات الملف في تلك المواسم.',
   f'أفضلية الأرض الإيطالية بلغت ذروتها في عقد {int(peak_hw_dec)} عند {pc(float(dec.hw.loc[peak_hw_dec]))} ثم هبطت إلى {pc(float(dec.hw.loc[2020]))} في العشرينيات.',
   'مثل أفضلية شارع كانت أقوى في حقبة بعينها.',
   'يبيّن أن أفضلية الأرض تتحرك عبر العقود في إيطاليا أيضاً، فالمتوسط الواحد يخفي تغيراً حقيقياً.'),
})
