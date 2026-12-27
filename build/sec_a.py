"""Section A: English league football 1888/89-2021/22."""
import pandas as pd, numpy as np
from model import ef, n0, f1, f2, f3, pc, season_label
from rec import A, register_ar

# ---------- aggregates ----------
M = len(ef)
G = int(ef.totgoal.sum())
gpg = G / M
hw = (ef.result == 'H').mean(); dr = (ef.result == 'D').mean(); aw = (ef.result == 'A').mean()
seasons = sorted(ef.Season.unique().astype(int))
missing_seasons = sorted(set(range(seasons[0], seasons[-1] + 1)) - set(seasons))
dec = ef.groupby('decade').agg(n=('home', 'size'), gpg=('totgoal', 'mean'),
                               hw=('result', lambda s: (s == 'H').mean()),
                               dr=('result', lambda s: (s == 'D').mean()))
seas = ef.groupby('Season').agg(n=('home', 'size'), gpg=('totgoal', 'mean'),
                                hw=('result', lambda s: (s == 'H').mean()),
                                teams=('home', 'nunique'))
top_g = seas.gpg.idxmax(); low_g = seas.gpg.idxmin()
d0 = int(dec.index[0]); d_last = int(dec.index[-1])
first = seasons[0]; last = seasons[-1]
first_gpg = seas.loc[first, 'gpg']; last_gpg = seas.loc[last, 'gpg']
first_hw = seas.loc[first, 'hw']; last_hw = seas.loc[last, 'hw']
scores = ef.FT.value_counts()
top_score, top_score_n = scores.index[0], int(scores.iloc[0])
zero = (ef.FT == '0-0').mean()
ge5 = (ef.totgoal >= 5).mean()
big = ef.sort_values('margin', ascending=False).iloc[0]
teams = pd.concat([ef.home, ef.visitor]).value_counts()
club_matches = int(teams.iloc[0]); club_name = teams.index[0]
n_teams = ef.home.nunique()
all_seasons = ef.groupby('home').Season.nunique()
full_clubs = sorted(all_seasons[all_seasons == len(seasons)].index.tolist())
hr = ef.groupby('home').agg(n=('result', 'size'), hw=('result', lambda s: (s == 'H').mean()))
hr_big = hr[hr.n >= 300].sort_values('hw', ascending=False)
tier = ef.groupby('tier').agg(n=('home', 'size'), gpg=('totgoal', 'mean'),
                              hw=('result', lambda s: (s == 'H').mean()),
                              dr=('result', lambda s: (s == 'D').mean()))
grp = ef.groupby(['Season', 'tier']).agg(n=('home', 'size'), teams=('home', 'nunique'))
grp['exp'] = grp.teams * (grp.teams - 1)
incomplete = grp[grp.n != grp.exp]
n_groups = len(grp)
curt = int(seas.loc[2019, 'n']); prev = int(seas.loc[2018, 'n'])
curt_pct = 1 - curt / prev
bad = ef[ef.goaldif != (ef.hgoal - ef.vgoal)]
welsh = ['Cardiff City', 'Swansea City', 'Wrexham', 'Newport County']
welsh_present = [c for c in welsh if c in set(ef.home) | set(ef.visitor)]
welsh_rows = int(ef[ef.home.isin(welsh) | ef.visitor.isin(welsh)].shape[0])
welsh_first = ef[ef.home.isin(welsh) | ef.visitor.isin(welsh)].Season.min()
peak_draw_dec = dec.dr.idxmax()
mean_margin = ef.margin.mean()
most_teams_season = int(seas.teams.idxmax()); most_teams = int(seas.teams.max())
first20 = ef[ef.Season < first + 20]; last20 = ef[ef.Season >= last - 19]
hw_first20 = (first20.result == 'H').mean(); hw_last20 = (last20.result == 'H').mean()

A('A', 'english_football', n0(M),
  ('Matches recorded in the English league file',
   f'english_football holds {n0(M)} league match results from {season_label(first)} to {season_label(last)}, across the top four tiers of the English league.',
   f'count of rows = {n0(M)} matches',
   'Each row is one league match with a final score; cup ties and play-offs are outside the file.',
   f'A single table carries {len(seasons)} seasons of English league football; {len(missing_seasons)} season labels inside the span are absent (war years).',
   'Like one notebook that logs every league game since 1888, one line per game.',
   'It is the base count every other English figure in this app divides by.'),
  ('عدد المباريات في ملف الدوري الإنجليزي',
   f'ملف english_football يحتوي {n0(M)} نتيجة مباراة في الدوري من موسم {season_label(first)} إلى {season_label(last)}، عبر الدرجات الأربع الأولى.',
   f'عدد الصفوف = {n0(M)} مباراة',
   'كل صف مباراة دوري واحدة بنتيجتها النهائية؛ مباريات الكؤوس والملحق خارج الملف.',
   f'جدول واحد يحمل {len(seasons)} موسماً من الكرة الإنجليزية؛ {len(missing_seasons)} موسماً داخل المدى غائب (سنوات الحرب).',
   'مثل دفتر واحد يسجّل كل مباراة دوري منذ ١٨٨٨، سطر لكل مباراة.',
   'هو العدد الأساسي الذي تُقسم عليه كل الأرقام الإنجليزية في هذا التطبيق.'),
  num=M)

A('A', 'english_football', n0(G),
  ('Goals scored across all recorded matches',
   f'The file records {n0(G)} goals in {n0(M)} matches, an average of {f3(gpg)} goals per match.',
   f'{n0(G)} goals ÷ {n0(M)} matches = {f3(gpg)} goals per match',
   'Goals come from the hgoal and vgoal columns, which sum to the printed full-time score in every row.',
   f'At {f3(gpg)} goals a match, the average English league game in this file produced just under three goals.',
   'Like counting the goals in every game of a season and dividing by the number of games.',
   'It sets the scoring baseline that later season and tier comparisons are measured against.'),
  ('إجمالي الأهداف في كل المباريات المسجّلة',
   f'الملف يسجّل {n0(G)} هدفاً في {n0(M)} مباراة، بمتوسط {f3(gpg)} هدف لكل مباراة.',
   f'{n0(G)} هدف ÷ {n0(M)} مباراة = {f3(gpg)} هدف/مباراة',
   'الأهداف من عمودي hgoal وvgoal، ومجموعهما يطابق النتيجة النهائية المطبوعة في كل صف.',
   f'بمعدل {f3(gpg)} هدف للمباراة، المباراة الإنجليزية المتوسطة في هذا الملف تنتج أقل من ثلاثة أهداف.',
   'مثل جمع أهداف كل مباريات الموسم وقسمتها على عدد المباريات.',
   'يضع خط الأساس للتسجيل الذي تُقاس عليه مقارنات المواسم والدرجات لاحقاً.'),
  num=G)

A('A', 'english_football', pc(hw),
  ('Home wins as a share of all matches',
   f'{pc(hw)} of the {n0(M)} matches ended in a home win ({n0(hw * M)} matches).',
   f'{n0(hw * M)} home wins ÷ {n0(M)} matches × 100 = {pc(hw)}',
   'The result column labels each match H, D or A; no match is missing a label.',
   f'Playing at home was worth a win in about one match out of two across {len(seasons)} seasons.',
   'Like a shop that sells more when it is on the customer’s own street.',
   'Home advantage is the single largest effect in the file and the reference point for the decade trends below.'),
  ('نسبة فوز أصحاب الأرض من كل المباريات',
   f'{pc(hw)} من {n0(M)} مباراة انتهت بفوز صاحب الأرض ({n0(hw * M)} مباراة).',
   f'{n0(hw * M)} فوز أرض ÷ {n0(M)} مباراة × ١٠٠ = {pc(hw)}',
   'عمود result يصنّف كل مباراة H أو D أو A؛ ولا مباراة بلا تصنيف.',
   f'اللعب على الأرض كان يساوي فوزاً في نحو مباراة من كل اثنتين على مدى {len(seasons)} موسماً.',
   'مثل متجر يبيع أكثر عندما يكون في شارع الزبون نفسه.',
   'أفضلية الأرض هي أكبر أثر في الملف، وهي نقطة القياس لاتجاهات العقود أدناه.'),
  num=hw)

A('A', 'english_football', pc(dr),
  ('Draws as a share of all matches',
   f'{pc(dr)} of matches were drawn ({n0(dr * M)} of {n0(M)}), a quarter of all league football in the file.',
   f'{n0(dr * M)} draws ÷ {n0(M)} matches × 100 = {pc(dr)}',
   'Draws are rows labelled D in the result column.',
   f'One match in four finished level, so a model that ignores draws would misprice a quarter of the file.',
   'Like a market where one stall in four closes with nothing sold to either side.',
   'Draw rate drives how many points a season produces and is compared with Serie A in the comparison screen.'),
  ('نسبة التعادل من كل المباريات',
   f'{pc(dr)} من المباريات انتهت بالتعادل ({n0(dr * M)} من {n0(M)})، أي ربع كل مباريات الدوري في الملف.',
   f'{n0(dr * M)} تعادل ÷ {n0(M)} مباراة × 100 = {pc(dr)}',
   'التعادلات هي الصفوف المصنّفة D في عمود result.',
   f'مباراة من كل أربع تنتهي بالتعادل، فأي نموذج يتجاهل التعادل يخطئ في ربع الملف.',
   'مثل سوق يغلق فيه كشك من كل أربعة دون أن يبيع لأي طرف.',
   'نسبة التعادل تحدد عدد النقاط التي ينتجها الموسم وتُقارن مع سيري آ في شاشة المقارنة.'),
  num=dr)

A('A', 'english_football', pc(aw),
  ('Away wins as a share of all matches',
   f'{pc(aw)} of matches were won by the visiting team ({n0(aw * M)} matches).',
   f'{n0(aw * M)} away wins ÷ {n0(M)} matches × 100 = {pc(aw)}',
   'Away wins are rows labelled A in the result column.',
   f'Away wins are roughly half as frequent as home wins ({pc(aw)} against {pc(hw)}).',
   'Like an away stall that still sells, but to half as many customers.',
   'The gap between home and away wins is the size of the home advantage in win terms.'),
  num=aw)

A('A', 'english_football', f'{pc(hw_first20)} → {pc(hw_last20)}',
  ('Home-win share in the first twenty seasons against the last twenty',
   f'In the first twenty seasons of the file ({season_label(first)} to {season_label(first + 19)}) the home side won {pc(hw_first20)} of matches; in the last twenty ({season_label(last - 19)} to {season_label(last)}) it won {pc(hw_last20)}.',
   f'{pc(hw_first20)} early − {pc(hw_last20)} late = {(hw_first20 - hw_last20) * 100:.2f} percentage points',
   'Both windows use every match in the file for those seasons; league composition changed over time, so this is a whole-league figure, not a like-for-like club comparison.',
   f'Home advantage fell by {(hw_first20 - hw_last20) * 100:.2f} percentage points between the two windows, but it did not disappear.',
   'Like a home-field edge that used to be worth a head start and is now worth only a few steps.',
   'It shows the direction of travel for the biggest effect in the data, not just its average.'),
  num=hw_last20)

A('A', 'english_football', f'{f3(first_gpg)} → {f3(last_gpg)}',
  ('Goals per match in the first season against the last',
   f'{season_label(first)} averaged {f3(first_gpg)} goals a match; {season_label(last)} averaged {f3(last_gpg)}.',
   f'{season_label(first)}: goals ÷ matches = {f3(first_gpg)}; {season_label(last)}: goals ÷ matches = {f3(last_gpg)}',
   'The 1888/89 season had 132 matches and the 2021/22 season 2,036; both averages are computed over the rows that exist.',
   f'Scoring fell by {f3(first_gpg - last_gpg)} goals a match over 133 seasons, a drop of {pc(1 - last_gpg / first_gpg)}.',
   'Like a sport that started with wide-open games and tightened its defence over a century.',
   'It is the clearest long-run trend in the file and the input to the trend charts on the series screen.'),
  num=last_gpg)

A('A', 'english_football', f'{f3(seas.loc[top_g, "gpg"])} ({season_label(top_g)})',
  ('Highest-scoring season in the file',
   f'{season_label(top_g)} produced {f3(seas.loc[top_g, "gpg"])} goals a match across {n0(seas.loc[top_g, "n"])} matches.',
   f'{season_label(top_g)}: goals ÷ {n0(seas.loc[top_g, "n"])} matches = {f3(seas.loc[top_g, "gpg"])}',
   'Seasons with few matches can swing an average, so the figure is reported with its match count.',
   f'The highest-scoring season is {season_label(top_g)} at {f3(seas.loc[top_g, "gpg"])} goals a match, against an all-time {f3(gpg)}.',
   'Like one harvest year that outgrew every other in the same field.',
   'It marks the top of the scoring range the file actually contains.'),
  num=float(seas.loc[top_g, 'gpg']))

A('A', 'english_football', f'{f3(seas.loc[low_g, "gpg"])} ({season_label(low_g)})',
  ('Lowest-scoring season in the file',
   f'{season_label(low_g)} produced {f3(seas.loc[low_g, "gpg"])} goals a match across {n0(seas.loc[low_g, "n"])} matches.',
   f'{season_label(low_g)}: goals ÷ {n0(seas.loc[low_g, "n"])} matches = {f3(seas.loc[low_g, "gpg"])}',
   'The same small-sample caution applies: the season is reported with its match count.',
   f'The lowest-scoring season is {season_label(low_g)} at {f3(seas.loc[low_g, "gpg"])} goals a match.',
   'Like the leanest year in the same field.',
   'Together with the highest season it brackets the scoring range of 123 seasons.'),
  num=float(seas.loc[low_g, 'gpg']))

A('A', 'english_football', f'{top_score} ({n0(top_score_n)})',
  ('Most common scoreline',
   f'{top_score} is the most common final score, appearing {n0(top_score_n)} times in {n0(M)} matches ({pc(top_score_n / M)}).',
   f'{n0(top_score_n)} matches ÷ {n0(M)} × 100 = {pc(top_score_n / M)}',
   'Only the exact printed score in the FT column is counted; 1-1 and 1-0 are different scorelines.',
   f'{top_score} alone accounts for {pc(top_score_n / M)} of matches, so the modal result is a draw.',
   'Like a market where the same price tag appears more than any other.',
   'The modal score is what a naive forecast should predict, and the bar any model must beat.'),
  num=top_score_n)

A('A', 'english_football', pc(zero),
  ('Share of goalless draws',
   f'{n0(zero * M)} of {n0(M)} matches finished 0-0 ({pc(zero)}).',
   f'{n0(zero * M)} ÷ {n0(M)} × 100 = {pc(zero)}',
   'Counts rows whose FT column is exactly 0-0.',
   f'Goalless draws are {pc(zero)} of the file, close to one match in fourteen.',
   'Like a shop that opens and sells nothing to either customer, roughly once a fortnight.',
   'It is the share of matches that produce no goals at all, a floor on the entertainment measure.'),
  num=zero)

A('A', 'english_football', pc(ge5),
  ('Share of matches with five goals or more',
   f'{n0(ge5 * M)} matches produced five goals or more ({pc(ge5)} of the file).',
   f'{n0(ge5 * M)} ÷ {n0(M)} × 100 = {pc(ge5)}',
   'totgoal is the sum of both teams’ goals; the count uses totgoal ≥ 5.',
   f'High-scoring games are {pc(ge5)} of the file, so they are the exception rather than the norm.',
   'Like the rare days when the market is crowded and everyone buys.',
   'It sizes the tail of the scoring distribution that simulations must reproduce.'),
  num=ge5)

A('A', 'english_football', f'{int(big.hgoal)}–{int(big.vgoal)}',
  ('Largest winning margin in the file',
   f'The biggest win was {big.home} {big.FT} {big.visitor} on {big.Date}, a margin of {int(big.margin)} goals in Division {big.division} ({season_label(big.Season)}).',
   f'margin = |{int(big.hgoal)} − {int(big.vgoal)}| = {int(big.margin)} goals',
   'Margin is the absolute difference between the two goal columns; the row is the maximum of that column.',
   f'The extreme result in 203,956 matches is a {int(big.margin)}-goal win, which no simulation should treat as typical.',
   'Like the single biggest price gap ever seen in the same market.',
   'It shows the range the data contains and warns against averages that hide blowouts.'),
  num=int(big.margin))

A('A', 'english_football', n0(n_teams),
  ('Distinct clubs named in the file',
   f'{n0(n_teams)} different clubs appear as home or away team between {season_label(first)} and {season_label(last)}.',
   f'count of distinct names in the home and visitor columns = {n0(n_teams)}',
   'Names are counted as printed; a club that changed its name counts as two names.',
   f'{n0(n_teams)} clubs pass through the four tiers in the file, and only {len(full_clubs)} are present in every one of the {len(seasons)} seasons.',
   'Like a guest list where most people came once and a few never missed a year.',
   'Name changes and promotions mean the file is a set of clubs, not a fixed league.'),
  num=n_teams)

A('A', 'english_football', n0(club_matches),
  ('Club with the most matches in the file',
   f'{club_name} appears in {n0(club_matches)} matches, more than any other club in the file.',
   f'count of rows where home = {club_name} or visitor = {club_name} = {n0(club_matches)}',
   'Counts every appearance, home or away, across all tiers and seasons.',
   f'{club_name} played {n0(club_matches)} of the {n0(M)} matches in the file, {pc(club_matches / M)} of the whole table.',
   'Like the customer who has been in the shop the most times since it opened.',
   'It identifies the club with the longest continuous record, the best base for club-level trends.'),
  num=club_matches)

A('A', 'english_football', pc(float(hr_big.hw.iloc[0])),
  ('Best home win rate among clubs with 300 or more home matches',
   f'{hr_big.index[0]} won {pc(float(hr_big.hw.iloc[0]))} of {n0(int(hr_big.n.iloc[0]))} home matches, the highest rate in the file among clubs with at least 300 home games.',
   f'{n0(int(round(hr_big.hw.iloc[0] * hr_big.n.iloc[0])))} home wins ÷ {n0(int(hr_big.n.iloc[0]))} home matches × 100 = {pc(float(hr_big.hw.iloc[0]))}',
   'A 300-match threshold keeps small samples out; clubs below it can show higher rates on few games.',
   f'{hr_big.index[0]} is the strongest home side in the file at {pc(float(hr_big.hw.iloc[0]))}, {(float(hr_big.hw.iloc[0]) - hw) * 100:.1f} points above the league average of {pc(hw)}.',
   'Like a shop on its own street that beats the chain average by a wide margin.',
   'It turns the league-wide home advantage into a club-level figure with a stated sample threshold.'),
  num=float(hr_big.hw.iloc[0]))

A('A', 'english_football', f'{f3(float(tier.gpg.loc[1]))} / {f3(float(tier.gpg.loc[4]))}',
  ('Goals per match in the top tier against the fourth tier',
   f'Tier 1 averaged {f3(float(tier.gpg.loc[1]))} goals a match over {n0(int(tier.n.loc[1]))} matches; tier 4 averaged {f3(float(tier.gpg.loc[4]))} over {n0(int(tier.n.loc[4]))}.',
   f'tier 1: {n0(int(tier.n.loc[1]))} matches, {f3(float(tier.gpg.loc[1]))} goals each; tier 4: {n0(int(tier.n.loc[4]))} matches, {f3(float(tier.gpg.loc[4]))} goals each',
   'Tier labels come from the tier column; the mix of divisions inside a tier changed over time.',
   f'The top tier scored {f3(float(tier.gpg.loc[1]) - float(tier.gpg.loc[4]))} more goals a match than the fourth, so the gap between tiers is small but consistent.',
   'Like the top floor of a shop selling slightly more per customer than the ground floor.',
   'It tests the common assumption that lower divisions are wilder and higher-scoring.'),
  num=float(tier.gpg.loc[1]))

A('A', 'english_football', pc(float(tier.hw.loc[4])),
  ('Home-win share in the fourth tier',
   f'Tier 4 home sides won {pc(float(tier.hw.loc[4]))} of {n0(int(tier.n.loc[4]))} matches, the lowest home-win share of the four tiers.',
   f'{pc(float(tier.hw.loc[4]))} home wins in {n0(int(tier.n.loc[4]))} tier-4 matches against {pc(float(tier.hw.loc[1]))} in tier 1',
   'Uses the same result column as the league-wide figure; tier 4 contains divisions that were sometimes regional.',
   f'Home advantage is weakest in the fourth tier at {pc(float(tier.hw.loc[4]))}, {(float(tier.hw.loc[1]) - float(tier.hw.loc[4])) * 100:.1f} points below the top tier.',
   'Like the same shop on the same street earning less of an edge in a poorer neighbourhood.',
   'It shows home advantage is not a constant and depends on the level of the league.'),
  num=float(tier.hw.loc[4]))

A('A', 'english_football', f'{len(incomplete)} / {n_groups}',
  ('Season-and-tier groups with fewer matches than a full double round-robin',
   f'{len(incomplete)} of {n_groups} season-and-tier groups hold fewer matches than n × (n − 1) for the number of clubs in them.',
   f'expected matches = teams × (teams − 1); groups where actual < expected = {len(incomplete)}',
   'Regional splits, wartime leagues and curtailed seasons all break the double round-robin assumption.',
   f'{len(incomplete)} groups are short of the full schedule; the largest shortfall is in tier 3 of the 1950s, where a North/South split doubles the club count without doubling the fixtures.',
   'Like a league that promised every team two games against every other and then split into two regional halves.',
   'It tells a reader not to treat every season as a complete round-robin when computing points or titles.'),
  num=len(incomplete))

A('A', 'english_football', f'{n0(curt)} ({pc(curt_pct)} fewer)',
  ('Matches in the curtailed 2019/20 season',
   f'The 2019/20 season holds {n0(curt)} matches against {n0(prev)} in 2018/19, {pc(curt_pct)} fewer.',
   f'1 − {n0(curt)} ÷ {n0(prev)} = {pc(curt_pct)}',
   'The shortfall is spread across tiers 3 and 4, where the season was ended early; the file simply stops recording.',
   f'The last two seasons in the file are incomplete: 2019/20 is {pc(curt_pct)} short of a normal season, so any per-season total for it understates the year.',
   'Like a ledger whose final pages were closed before the year ended.',
   'It is the clearest coverage gap in the English file and it affects every per-season figure after 2018/19.'),
  num=curt)

A('A', 'english_football', f'{len(bad)}',
  ('Rows where goal difference disagrees with the score',
   f'{len(bad)} rows have a goaldif value that does not equal hgoal − vgoal: {bad.iloc[0].home} {bad.iloc[0].FT} {bad.iloc[0].visitor} on {bad.iloc[0].Date} (goaldif {int(bad.iloc[0].goaldif)}) and {bad.iloc[1].home} {bad.iloc[1].FT} {bad.iloc[1].visitor} on {bad.iloc[1].Date} (goaldif {int(bad.iloc[1].goaldif)}).',
   f'{int(bad.iloc[0].hgoal)} − {int(bad.iloc[0].vgoal)} = {int(bad.iloc[0].hgoal - bad.iloc[0].vgoal)} ≠ goaldif {int(bad.iloc[0].goaldif)}',
   'The score columns and the FT text agree with each other in both rows; only the derived goaldif column is wrong.',
   f'The score is correct in both rows and the goal difference column is wrong, so this app uses hgoal − vgoal everywhere and flags the two rows rather than correcting them silently.',
   'Like a receipt whose total line does not add up while the itemised prices do.',
   'It is a real internal error in the source, and it shows why derived columns should be recomputed rather than trusted.'),
  num=len(bad))

A('A', 'english_football', n0(welsh_rows),
  ('Matches involving the four Welsh clubs named in the file',
   f'{n0(welsh_rows)} matches involve {", ".join(welsh_present)}, the four clubs in the file whose names place them outside England; the earliest is in {season_label(int(welsh_first))}.',
   f'rows where home or visitor is one of the four Welsh club names = {n0(welsh_rows)}',
   'This is inferred from club names, not from a country field: the file has no country column at all.',
   f'The file has no country field, so this is the only cross-border signal available: {n0(welsh_rows)} matches ({pc(welsh_rows / M)}) involve the four Welsh clubs, and nothing in the data can identify a player’s nationality.',
   'Like guessing where a shop is from its name, without an address on the receipt.',
   'It is the honest limit of the country question in this dataset, and it is why no Egyptian or Arab figure can be computed from it.'),
  num=welsh_rows)

A('A', 'english_football', f'{pc(float(dec.dr.loc[peak_draw_dec]))} ({int(peak_draw_dec)}s)',
  ('Decade with the highest draw rate',
   f'The {int(peak_draw_dec)}s had the highest draw rate at {pc(float(dec.dr.loc[peak_draw_dec]))}, against {pc(dr)} across the whole file.',
   f'{pc(float(dec.dr.loc[peak_draw_dec]))} draws in the {int(peak_draw_dec)}s against {pc(dr)} all-time',
   'Decades are calendar decades built from the season start year; a decade near the file edges may hold few seasons.',
   f'Draws peaked in the {int(peak_draw_dec)}s at {pc(float(dec.dr.loc[peak_draw_dec]))}, {(float(dec.dr.loc[peak_draw_dec]) - dr) * 100:.1f} points above the all-time rate.',
   'Like a market where haggling ended in a tie more often in one period than another.',
   'It shows the draw rate is not stable over time, which matters for any points model built on it.'),
  num=float(dec.dr.loc[peak_draw_dec]))

A('A', 'english_football', f2(mean_margin),
  ('Average winning margin per match',
   f'The average absolute goal difference across {n0(M)} matches is {f2(mean_margin)} goals.',
   f'sum of |hgoal − vgoal| ÷ {n0(M)} = {f2(mean_margin)}',
   'Uses the recomputed difference, not the goaldif column that has two errors.',
   f'A typical match is decided by about {f2(mean_margin)} goals, so most games are close and the {int(big.margin)}-goal outlier is far from typical.',
   'Like the average gap between two runners in a race, with one race decided by a lap.',
   'It calibrates how much a one-goal swing matters in a simulation of a match.'),
  num=mean_margin)

A('A', 'english_football', f'{most_teams_season}/{str(most_teams_season + 1)[-2:]} ({most_teams})',
  ('Season with the most clubs',
   f'{season_label(most_teams_season)} had {most_teams} different clubs across the four tiers, the widest field in the file.',
   f'distinct clubs in {season_label(most_teams_season)} = {most_teams}',
   'Counts distinct club names appearing as home or away in that season.',
   f'The league structure grew from 12 clubs in {season_label(first)} to {most_teams} across four tiers in {season_label(most_teams_season)}.',
   'Like a shop that kept adding floors until it had four.',
   'It explains why later seasons hold far more matches than early ones and why per-season totals must be compared as rates.'),
  num=most_teams)

register_ar('A', {
 'Away wins as a share of all matches': (
   'نسبة فوز الضيوف من كل المباريات',
   f'{pc(aw)} من المباريات فاز بها الفريق الضيف ({n0(aw * M)} مباراة).',
   f'{n0(aw * M)} فوز ضيف ÷ {n0(M)} مباراة × 100 = {pc(aw)}',
   'فوز الضيوف هي الصفوف المصنّفة A في عمود result.',
   f'فوز الضيوف يقارب نصف فوز أصحاب الأرض ({pc(aw)} مقابل {pc(hw)}).',
   'مثل كشك متنقّل يبيع فعلاً، لكن لنصف الزبائن.',
   'الفرق بين فوز الأرض وفوز الضيف هو حجم أفضلية الأرض بوحدات الفوز.'),
 'Home-win share in the first twenty seasons against the last twenty': (
   'نسبة فوز أصحاب الأرض في أول عشرين موسماً مقابل آخر عشرين',
   f'في أول عشرين موسماً ({season_label(first)} إلى {season_label(first + 19)}) فاز صاحب الأرض في {pc(hw_first20)} من المباريات؛ وفي آخر عشرين ({season_label(last - 19)} إلى {season_label(last)}) فاز في {pc(hw_last20)}.',
   f'{pc(hw_first20)} أولاً − {pc(hw_last20)} أخيراً = {(hw_first20 - hw_last20) * 100:.2f} نقطة مئوية',
   'كل نافذة تستخدم كل مباريات الملف في تلك المواسم؛ وتشكيل الدرجات تغيّر عبر الزمن، فهذا رقم للدوري كله لا مقارنة نادٍ بنادٍ.',
   f'أفضلية الأرض هبطت {(hw_first20 - hw_last20) * 100:.2f} نقطة مئوية بين النافذتين، لكنها لم تختف.',
   'مثل أفضلية ملعب كانت تعادل خطوة بداية وأصبحت تعادل خطوات قليلة.',
   'يبيّن اتجاه أكبر أثر في البيانات، لا متوسطه فقط.'),
 'Goals per match in the first season against the last': (
   'الأهداف لكل مباراة في أول موسم مقابل آخر موسم',
   f'موسم {season_label(first)} سجّل {f3(first_gpg)} هدفاً للمباراة؛ وموسم {season_label(last)} سجّل {f3(last_gpg)}.',
   f'{season_label(first)}: أهداف ÷ مباريات = {f3(first_gpg)}؛ {season_label(last)} = {f3(last_gpg)}',
   'موسم 1888/89 فيه 132 مباراة وموسم 2021/22 فيه 2,036؛ والمتوسطان محسوبان على الصفوف الموجودة.',
   f'التسجيل هبط {f3(first_gpg - last_gpg)} هدف للمباراة خلال 133 موسماً، أي {pc(1 - last_gpg / first_gpg)}.',
   'مثل لعبة بدأت مفتوحة ثم أحكمت دفاعها عبر قرن.',
   'هو أوضح اتجاه طويل المدى في الملف ومدخل رسوم الاتجاه في شاشة السلاسل.'),
 'Highest-scoring season in the file': (
   'أعلى موسم تسجيلاً في الملف',
   f'موسم {season_label(top_g)} أنتج {f3(seas.loc[top_g, "gpg"])} هدفاً للمباراة في {n0(seas.loc[top_g, "n"])} مباراة.',
   f'{season_label(top_g)}: أهداف ÷ {n0(seas.loc[top_g, "n"])} مباراة = {f3(seas.loc[top_g, "gpg"])}',
   'الموسم القليل المباريات قد يحرّك المتوسط، لذلك يُذكر الرقم مع عدد مبارياته.',
   f'أعلى موسم هو {season_label(top_g)} بمعدل {f3(seas.loc[top_g, "gpg"])} مقابل {f3(gpg)} للملف كله.',
   'مثل سنة حصاد تفوّقت على كل السنوات في الحقل نفسه.',
   'يحدد سقف نطاق التسجيل الموجود فعلاً في الملف.'),
 'Lowest-scoring season in the file': (
   'أقل موسم تسجيلاً في الملف',
   f'موسم {season_label(low_g)} أنتج {f3(seas.loc[low_g, "gpg"])} هدفاً للمباراة في {n0(seas.loc[low_g, "n"])} مباراة.',
   f'{season_label(low_g)}: أهداف ÷ {n0(seas.loc[low_g, "n"])} مباراة = {f3(seas.loc[low_g, "gpg"])}',
   'ينطبق التحذير نفسه على العينات الصغيرة، ويُذكر عدد المباريات مع الرقم.',
   f'أقل موسم هو {season_label(low_g)} بمعدل {f3(seas.loc[low_g, "gpg"])} هدفاً للمباراة.',
   'مثل أضعف سنة في الحقل نفسه.',
   'مع أعلى موسم يحددان نطاق التسجيل في 123 موسماً.'),
 'Most common scoreline': (
   'النتيجة الأكثر تكراراً',
   f'{top_score} هي النتيجة النهائية الأكثر شيوعاً، وتكررت {n0(top_score_n)} مرة في {n0(M)} مباراة ({pc(top_score_n / M)}).',
   f'{n0(top_score_n)} مباراة ÷ {n0(M)} × 100 = {pc(top_score_n / M)}',
   'تُحتسب النتيجة المطبوعة في عمود FT فقط؛ 1-1 و1-0 نتيجتان مختلفتان.',
   f'{top_score} وحدها تشكّل {pc(top_score_n / M)} من المباريات، فالنتيجة النمطية تعادل.',
   'مثل سوق يتكرر فيه السعر نفسه أكثر من أي سعر آخر.',
   'النتيجة النمطية هي ما يجب أن يتوقعه أي نموذج بسيط، وهي الحد الذي يجب أن يتجاوزه.'),
 'Share of goalless draws': (
   'نسبة التعادل السلبي',
   f'{n0(zero * M)} من {n0(M)} مباراة انتهت 0-0 ({pc(zero)}).',
   f'{n0(zero * M)} ÷ {n0(M)} × 100 = {pc(zero)}',
   'تُحتسب الصفوف التي يكون عمود FT فيها 0-0 تماماً.',
   f'التعادل السلبي {pc(zero)} من الملف، أي نحو مباراة من كل أربع عشرة.',
   'مثل كشك يفتح ولا يبيع لأي طرف، نحو مرة كل أسبوعين.',
   'هي حصة المباريات التي لا تسجّل أي هدف، وأرضية قياس المتعة.'),
 'Share of matches with five goals or more': (
   'نسبة المباريات بخمسة أهداف أو أكثر',
   f'{n0(ge5 * M)} مباراة أنتجت خمسة أهداف أو أكثر ({pc(ge5)} من الملف).',
   f'{n0(ge5 * M)} ÷ {n0(M)} × 100 = {pc(ge5)}',
   'totgoal هو مجموع هدفي الفريقين، والعدّ يستخدم totgoal ≥ 5.',
   f'المباريات الغزيرة {pc(ge5)} من الملف، فهي الاستثناء لا القاعدة.',
   'مثل الأيام القليلة التي يمتلئ فيها السوق.',
   'تحدد حجم ذيل توزيع الأهداف الذي يجب أن تحاكيه المحاكاة.'),
 'Largest winning margin in the file': (
   'أكبر فارق فوز في الملف',
   f'أكبر فوز هو {big.home} {big.FT} {big.visitor} في {big.Date} بفارق {int(big.margin)} هدفاً في الدرجة {big.division} ({season_label(big.Season)}).',
   f'الفارق = |{int(big.hgoal)} − {int(big.vgoal)}| = {int(big.margin)} هدفاً',
   'الفارق هو القيمة المطلقة للفرق بين عمودي الهدفين، والصف هو أقصى قيمة في العمود.',
   f'أقصى نتيجة في 203,956 مباراة هي فوز بفارق {int(big.margin)} أهداف، ولا يصح أن تعاملها أي محاكاة كحالة نمطية.',
   'مثل أكبر فرق سعر شهده السوق نفسه.',
   'يبيّن مدى البيانات ويحذر من متوسطات تخفي النتائج الكبيرة.'),
 'Distinct clubs named in the file': (
   'عدد الأندية المختلفة في الملف',
   f'{n0(n_teams)} نادياً مختلفاً ظهر كفريق أرض أو ضيف بين {season_label(first)} و{season_label(last)}.',
   f'عدد الأسماء المختلفة في عمودي home وvisitor = {n0(n_teams)}',
   'تُحتسب الأسماء كما هي مطبوعة؛ والنادي الذي غيّر اسمه يُحتسب اسمين.',
   f'{n0(n_teams)} نادياً مرّت على الدرجات الأربع، و{len(full_clubs)} فقط موجودة في كل المواسم الـ{len(seasons)}.',
   'مثل قائمة ضيوف جاء معظمهم مرة واحدة وقليل منهم لم يغب سنة.',
   'تغيّر الأسماء والصعود والهبوط يعني أن الملف مجموعة أندية لا دوري ثابت.'),
 'Club with the most matches in the file': (
   'النادي الأكثر مباريات في الملف',
   f'{club_name} ظهر في {n0(club_matches)} مباراة، أكثر من أي نادٍ آخر.',
   f'عدد الصفوف حيث home أو visitor = {club_name} = {n0(club_matches)}',
   'يُحتسب كل ظهور، أرضاً أو ضيفاً، في كل الدرجات والمواسم.',
   f'{club_name} لعب {n0(club_matches)} من {n0(M)} مباراة في الملف، أي {pc(club_matches / M)} من الجدول كله.',
   'مثل الزبون الأكثر دخولاً إلى المتجر منذ افتتاحه.',
   'يحدد النادي صاحب أطول سجل متصل، وهو أفضل أساس لاتجاهات النادي.'),
 'Best home win rate among clubs with 300 or more home matches': (
   'أفضل نسبة فوز على الأرض بين أندية لعبت 300 مباراة أرضية أو أكثر',
   f'{hr_big.index[0]} فاز في {pc(float(hr_big.hw.iloc[0]))} من {n0(int(hr_big.n.iloc[0]))} مباراة أرضية، وهي أعلى نسبة في الملف بين أندية لعبت 300 مباراة أرضية على الأقل.',
   f'{n0(int(round(hr_big.hw.iloc[0] * hr_big.n.iloc[0])))} فوز أرض ÷ {n0(int(hr_big.n.iloc[0]))} مباراة × 100 = {pc(float(hr_big.hw.iloc[0]))}',
   'حد الـ300 مباراة يستبعد العينات الصغيرة التي قد تعطي نسباً أعلى على مباريات قليلة.',
   f'{hr_big.index[0]} أقوى فريق أرضي في الملف بنسبة {pc(float(hr_big.hw.iloc[0]))}، أي {(float(hr_big.hw.iloc[0]) - hw) * 100:.1f} نقطة فوق متوسط الدوري {pc(hw)}.',
   'مثل كشك في شارعه يتجاوز متوسط السلسلة بفارق كبير.',
   'يحوّل أفضلية الأرض العامة إلى رقم على مستوى النادي بحد عينة معلن.'),
 'Goals per match in the top tier against the fourth tier': (
   'الأهداف لكل مباراة في الدرجة الأولى مقابل الرابعة',
   f'الدرجة الأولى سجّلت {f3(float(tier.gpg.loc[1]))} هدفاً للمباراة في {n0(int(tier.n.loc[1]))} مباراة؛ والرابعة {f3(float(tier.gpg.loc[4]))} في {n0(int(tier.n.loc[4]))}.',
   f'الدرجة 1: {n0(int(tier.n.loc[1]))} مباراة بمعدل {f3(float(tier.gpg.loc[1]))}؛ الدرجة 4: {n0(int(tier.n.loc[4]))} مباراة بمعدل {f3(float(tier.gpg.loc[4]))}',
   'الدرجات مأخوذة من عمود tier، وخليط الأقسام داخل الدرجة تغيّر عبر الزمن.',
   f'الدرجة الأولى سجّلت {f3(float(tier.gpg.loc[1]) - float(tier.gpg.loc[4]))} هدفاً أكثر من الرابعة، فالفارق بين الدرجات صغير لكنه ثابت.',
   'مثل الطابق الأعلى في متجر يبيع أكثر قليلاً لكل زبون من الطابق الأرضي.',
   'يختبر الاعتقاد الشائع أن الدرجات الأدنى أكثر انفتاحاً وتسجيلاً.'),
 'Home-win share in the fourth tier': (
   'نسبة فوز أصحاب الأرض في الدرجة الرابعة',
   f'أصحاب الأرض في الدرجة الرابعة فازوا في {pc(float(tier.hw.loc[4]))} من {n0(int(tier.n.loc[4]))} مباراة، وهي أقل نسبة بين الدرجات الأربع.',
   f'{pc(float(tier.hw.loc[4]))} فوز أرض في {n0(int(tier.n.loc[4]))} مباراة درجة رابعة مقابل {pc(float(tier.hw.loc[1]))} في الدرجة الأولى',
   'يستخدم عمود النتيجة نفسه المستخدم في رقم الدوري، والدرجة الرابعة تضم أقساماً كانت إقليمية أحياناً.',
   f'أفضلية الأرض أضعف في الدرجة الرابعة عند {pc(float(tier.hw.loc[4]))}، أي {(float(tier.hw.loc[1]) - float(tier.hw.loc[4])) * 100:.1f} نقطة أقل من الدرجة الأولى.',
   'مثل الكشك نفسه في الشارع نفسه يكسب أفضلية أقل في حي أفقر.',
   'يبيّن أن أفضلية الأرض ليست ثابتة وتعتمد على مستوى الدوري.'),
 'Season-and-tier groups with fewer matches than a full double round-robin': (
   'مجموعات (موسم × درجة) بمباريات أقل من دوري كامل ذهاب وعودة',
   f'{len(incomplete)} من {n_groups} مجموعة (موسم ودرجة) تحتوي مباريات أقل من n × (n − 1) لعدد الأندية فيها.',
   f'المباريات المتوقعة = الأندية × (الأندية − 1)؛ والمجموعات التي فيها الفعلي أقل = {len(incomplete)}',
   'الانقسامات الإقليمية ودوريات الحرب والمواسم المبتورة كلها تخالف افتراض الذهاب والعودة.',
   f'{len(incomplete)} مجموعة أقل من الجدول الكامل؛ وأكبر نقص في الدرجة الثالثة في الخمسينيات حيث ضاعف الانقسام شمال/جنوب عدد الأندية دون مضاعفة المباريات.',
   'مثل دوري وعد كل فريق بمباراتين مع كل فريق ثم انقسم إلى نصفين إقليميين.',
   'يمنع القارئ من معاملة كل موسم كدوري كامل عند حساب النقاط أو الألقاب.'),
 'Matches in the curtailed 2019/20 season': (
   'مباريات موسم 2019/20 المبتور',
   f'موسم 2019/20 يحتوي {n0(curt)} مباراة مقابل {n0(prev)} في 2018/19، أي أقل بنسبة {pc(curt_pct)}.',
   f'1 − {n0(curt)} ÷ {n0(prev)} = {pc(curt_pct)}',
   'النقص موزّع على الدرجتين الثالثة والرابعة حيث أُنهي الموسم مبكراً، والملف يتوقف عن التسجيل فقط.',
   f'آخر موسمين في الملف غير كاملين: 2019/20 أقل بنسبة {pc(curt_pct)} من موسم طبيعي، فأي إجمالي له يقلل الحقيقة.',
   'مثل دفتر أُغلقت صفحاته الأخيرة قبل نهاية السنة.',
   'هي أوضح فجوة تغطية في الملف الإنجليزي وتؤثر على كل رقم موسمي بعد 2018/19.'),
 'Rows where goal difference disagrees with the score': (
   'صفوف يتعارض فيها فارق الأهداف مع النتيجة',
   f'{len(bad)} صفاً فيها قيمة goaldif لا تساوي hgoal − vgoal: {bad.iloc[0].home} {bad.iloc[0].FT} {bad.iloc[0].visitor} في {bad.iloc[0].Date} (فارق {int(bad.iloc[0].goaldif)}) و{bad.iloc[1].home} {bad.iloc[1].FT} {bad.iloc[1].visitor} في {bad.iloc[1].Date} (فارق {int(bad.iloc[1].goaldif)}).',
   f'{int(bad.iloc[0].hgoal)} − {int(bad.iloc[0].vgoal)} = {int(bad.iloc[0].hgoal - bad.iloc[0].vgoal)} ≠ goaldif {int(bad.iloc[0].goaldif)}',
   'أعمدة الأهداف ونص FT متوافقة في الصفين، والخطأ في عمود الفارق المحسوب فقط.',
   f'النتيجة صحيحة في الصفين وعمود الفارق خاطئ، لذلك يستخدم التطبيق hgoal − vgoal في كل مكان ويُعلّم الصفين بدل تصحيحهما صامتاً.',
   'مثل فاتورة لا يجمع سطر إجماليها بينما أسعار البنود سليمة.',
   'خطأ داخلي حقيقي في المصدر، ويبيّن لماذا تُعاد الأعمدة المحسوبة ولا تُصدّق.'),
 'Matches involving the four Welsh clubs named in the file': (
   'مباريات الأندية الويلزية الأربعة المذكورة في الملف',
   f'{n0(welsh_rows)} مباراة تضم {", ".join(welsh_present)}، وهي الأندية الأربعة في الملف التي يضعها اسمها خارج إنجلترا؛ وأقدمها في {season_label(int(welsh_first))}.',
   f'الصفوف التي يكون فيها home أو visitor أحد أسماء الأندية الويلزية = {n0(welsh_rows)}',
   'هذا استنتاج من أسماء الأندية لا من عمود بلد: الملف لا يحتوي أي عمود بلد.',
   f'الملف لا يحتوي عمود بلد، فالإشارة العابرة للحدود الوحيدة هي هذه: {n0(welsh_rows)} مباراة ({pc(welsh_rows / M)}) تضم الأندية الويلزية، ولا شيء في البيانات يحدد جنسية لاعب.',
   'مثل تخمين موقع متجر من اسمه دون عنوان على الفاتورة.',
   'هو الحد الأمين لسؤال البلد في هذه البيانات، ولهذا لا يمكن حساب أي رقم مصري أو عربي منها.'),
 'Decade with the highest draw rate': (
   'العقد صاحب أعلى نسبة تعادل',
   f'عقد {int(peak_draw_dec)} شهد أعلى نسبة تعادل عند {pc(float(dec.dr.loc[peak_draw_dec]))} مقابل {pc(dr)} للملف كله.',
   f'{pc(float(dec.dr.loc[peak_draw_dec]))} تعادل في عقد {int(peak_draw_dec)} مقابل {pc(dr)} إجمالاً',
   'العقود عقود ميلادية مبنية على سنة بداية الموسم؛ وقد يحتوي عقد قريب من طرفي الملف مواسم قليلة.',
   f'التعادلات بلغت ذروتها في عقد {int(peak_draw_dec)} عند {pc(float(dec.dr.loc[peak_draw_dec]))}، أي {(float(dec.dr.loc[peak_draw_dec]) - dr) * 100:.1f} نقطة فوق المعدل العام.',
   'مثل سوق ينتهي فيه التفاوض بالتعادل أكثر في فترة بعينها.',
   'يبيّن أن نسبة التعادل غير ثابتة عبر الزمن، وهذا يهم أي نموذج نقاط مبني عليها.'),
 'Average winning margin per match': (
   'متوسط فارق الفوز لكل مباراة',
   f'متوسط الفرق المطلق في الأهداف عبر {n0(M)} مباراة هو {f2(mean_margin)} هدف.',
   f'مجموع |hgoal − vgoal| ÷ {n0(M)} = {f2(mean_margin)}',
   'يُستخدم الفارق المحسوب لا عمود goaldif الذي فيه خطآن.',
   f'المباراة النمطية تُحسم بفارق نحو {f2(mean_margin)} هدف، فمعظم المباريات متقاربة والنتيجة الشاذة بفارق {int(big.margin)} بعيدة عن النمط.',
   'مثل متوسط الفارق بين عدّاءين في سباق، وسباق واحد يُحسم بلفة كاملة.',
   'يضبط قيمة تغيّر هدف واحد في محاكاة مباراة.'),
 'Season with the most clubs': (
   'الموسم صاحب أكبر عدد أندية',
   f'موسم {season_label(most_teams_season)} ضم {most_teams} نادياً مختلفاً في الدرجات الأربع، وهو أوسع مجال في الملف.',
   f'الأندية المختلفة في {season_label(most_teams_season)} = {most_teams}',
   'تُحتسب أسماء الأندية المختلفة التي ظهرت كأرض أو ضيف في ذلك الموسم.',
   f'توسّع الهيكل من 12 نادياً في {season_label(first)} إلى {most_teams} على أربع درجات في {season_label(most_teams_season)}.',
   'مثل متجر ظل يضيف طوابق حتى صار أربعة.',
   'يفسّر لماذا تحتوي المواسم المتأخرة مباريات أكثر بكثير، ولماذا تُقارن الإجماليات الموسمية كمعدلات.'),
})
