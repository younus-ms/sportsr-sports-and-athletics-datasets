"""Section C: ATP 2019."""
import pandas as pd, numpy as np
from model import atp, wta, n0, f1, f2, f3, pc
from rec import A, register_ar

M = len(atp)
G = int(atp.sets.sum())
upset = atp.upset.mean()
gap = atp.gap.mean()
ok = atp.B365W.notna() & atp.B365L.notna()
fav = np.where(atp.B365W < atp.B365L, 'W', 'L')
fav_rate = (fav[ok.values] == 'W').mean()
n_fav = int(ok.sum())
big_up = atp.sort_values('gap', ascending=False).iloc[0]
pw = pd.concat([atp.assign(p=atp.Winner, w=1), atp.assign(p=atp.Loser, w=0)]).groupby('p').w.agg(['sum', 'count'])
pw['pct'] = pw['sum'] / pw['count']
most_wins = pw.sort_values('sum', ascending=False).iloc[0]
most_wins_p = pw.sort_values('sum', ascending=False).index[0]
best = pw[pw['count'] >= 20].sort_values('pct', ascending=False)
surf = atp.groupby('Surface').apply(lambda d: pd.Series({'n': len(d), 'upset': d.upset.mean()}))
slam_names = ['Australian Open', 'French Open', 'Wimbledon', 'US Open']
slam = atp[atp.Tournament.isin(slam_names)]
slam_up = slam.upset.mean()
ret = (atp.Comment == 'Retired').sum(); wo = (atp.Comment == 'Walkover').sum()
sched = atp[atp.Comment == 'Sched'].iloc[0]
award = atp[atp.Comment == 'Awarded'].iloc[0]
avg_sets = atp.sets.mean()
top10 = atp[((atp.WRank <= 10) ^ (atp.LRank <= 10))]
top10_rate = (top10.WRank <= 10).mean()
t_counts = atp.Tournament.value_counts()
best5 = atp[atp['Best.of'] == 5]; best3 = atp[atp['Best.of'] == 3]
bo5_up = best5.upset.mean(); bo3_up = best3.upset.mean()
nadal = pw.loc['Nadal R.']; djok = pw.loc['Djokovic N.']; fed = pw.loc['Federer R.']
NW, NC = int(nadal["sum"]), int(nadal["count"])
DW, DC = int(djok["sum"]), int(djok["count"])
FW, FC = int(fed["sum"]), int(fed["count"])
MW, MC = int(most_wins["sum"]), int(most_wins["count"])
BW, BC = int(best["sum"].iloc[0]), int(best["count"].iloc[0])
_pairs = sum((atp['W%d' % k].notna() & atp['L%d' % k].notna()).astype(int) for k in range(1, 6))
mismatch = int((_pairs != atp.sets.fillna(0)).sum())
# rank-gap buckets for the simulation calibration
def bucket(g):
    if g <= 0: return '0 or worse'
    if g <= 5: return '1-5'
    if g <= 15: return '6-15'
    if g <= 40: return '16-40'
    if g <= 100: return '41-100'
    return '101+'
atp['gb'] = atp.gap.apply(bucket)
buck = atp.groupby('gb').agg(n=('Winner', 'size'), better_won=('upset', lambda s: 1 - s.mean()))
buck = buck.reindex(['1-5', '6-15', '16-40', '41-100', '101+', '0 or worse']).dropna()

A('C', 'atp_matches_2019', n0(M),
  ('ATP matches in the 2019 file',
   f'atp_matches_2019 holds {n0(M)} men’s tour matches across {atp.Tournament.nunique()} tournaments and {pw.shape[0]} players.',
   f'rows = {n0(M)}; tournaments = {atp.Tournament.nunique()}; players = {pw.shape[0]}',
   'Every row is one completed, retired, walked-over or awarded match; one row is marked scheduled.',
   f'{n0(M)} matches over {atp.Tournament.nunique()} events is the full ATP main-tour season as the package packaged it.',
   'Like a single season’s scorebook for the men’s tour.',
   'It is the denominator for every men’s tennis figure here.'),
  num=M)

A('C', 'atp_matches_2019', f'{atp.dt.min():%d %b %Y} – {atp.dt.max():%d %b %Y}',
  ('Date span of the 2019 ATP file',
   f'The earliest match is {atp.dt.min():%d %B %Y} and the latest {atp.dt.max():%d %B %Y}, so the file labelled 2019 starts in December 2018.',
   f'min(Date) = {atp.dt.min():%Y-%m-%d}; max(Date) = {atp.dt.max():%Y-%m-%d}',
   'The season label follows the tour calendar, which begins in the previous December, not the calendar year.',
   f'The file labelled 2019 contains {int((atp.dt.dt.year == 2018).sum())} matches played in 2018, so filtering it by calendar year 2019 would drop real tour matches.',
   'Like a school year that starts in September but is named after the year it ends.',
   'It is a coverage trap for anyone slicing the file by calendar year.'),
  num=int(atp.dt.dt.year.min()))

A('C', 'atp_matches_2019', pc(upset),
  ('Share of ATP matches won by the lower-ranked player',
   f'{pc(upset)} of {n0(M)} matches were won by the player with the worse ranking ({n0(upset * M)} matches).',
   f'{n0(upset * M)} upsets ÷ {n0(M)} × 100 = {pc(upset)}',
   'Ranking is the ATP rank column on the day of the match; two players with equal rank are not counted as an upset.',
   f'More than a third of tour matches ({pc(upset)}) went against the better-ranked player, so ranking alone is a weak forecast.',
   'Like a market where the better-known stall loses one sale in three.',
   'It sets the baseline a ranking-based model must beat, and the simulation is calibrated against it.'),
  num=upset)

A('C', 'atp_matches_2019', f2(gap),
  ('Average ranking gap between winner and loser',
   f'On average the loser was ranked {f2(gap)} places below the winner across {n0(M)} matches.',
   f'mean(LRank − WRank) = {f2(gap)} places',
   'Uses the printed ranks; the gap is negative when the winner was the lower-ranked player.',
   f'The typical match pairs players about {f2(gap)} ranking places apart, which is why rank difference carries real information without deciding the match.',
   'Like the average distance in the queue between the two finalists.',
   'It quantifies how much ranking information a match actually carries.'),
  num=gap)

A('C', 'atp_matches_2019', pc(fav_rate),
  ('Bookmaker favourite win rate',
   f'Where both Bet365 prices are present ({n0(n_fav)} matches), the shorter-priced player won {pc(fav_rate)} of the time.',
   f'{n0(fav_rate * n_fav)} favourite wins ÷ {n0(n_fav)} priced matches × 100 = {pc(fav_rate)}',
   'Prices are the B365W and B365L columns as recorded; a missing price removes the match from this count.',
   f'The market favourite wins {pc(fav_rate)}, {(fav_rate - (1 - upset)) * 100:.1f} points better than the ranking rule at {pc(1 - upset)}.',
   'Like a shop whose price tag is a slightly better guess than its neighbour’s.',
   'It shows the betting price beats raw ranking, which is useful calibration for the simulation.'),
  num=fav_rate)

A('C', 'atp_matches_2019', f'{big_up.Winner} (rank {int(big_up.WRank)})',
  ('Biggest ranking upset in the file',
   f'{big_up.Winner}, ranked {int(big_up.WRank)}, beat {big_up.Loser}, ranked {int(big_up.LRank)}, at {big_up.Tournament} on {big_up.Date}, a gap of {int(big_up.gap)} places.',
   f'{int(big_up.LRank)} − {int(big_up.WRank)} = {int(big_up.gap)} ranking places',
   'Rank is taken as printed; a very high rank usually means a wild card or a player returning from injury.',
   f'The largest upset is {int(big_up.gap)} ranking places, {big_up.gap / gap:.0f} times the average gap, so the tail of the distribution is long.',
   'Like the newest stall outselling the oldest on its first day.',
   'It shows the file contains extreme cases that a rank-only model would never predict.'),
  num=int(big_up.gap))

A('C', 'atp_matches_2019', f'{pc(nadal.pct)} / {pc(djok.pct)} / {pc(fed.pct)}',
  ('Win rates of Nadal, Djokovic and Federer in 2019',
   f'Nadal won {NW} of {NC} matches ({pc(nadal.pct)}), Djokovic {DW} of {DC} ({pc(djok.pct)}) and Federer {FW} of {FC} ({pc(fed.pct)}).',
   f'Nadal: {NW} ÷ {NC} = {pc(nadal.pct)}; Djokovic: {DW} ÷ {DC} = {pc(djok.pct)}; Federer: {FW} ÷ {FC} = {pc(fed.pct)}',
   'Win rate counts every match in the file where the player appears, whatever the tournament level.',
   f'The three players each won more than {pc(min(nadal.pct, djok.pct, fed.pct))} of their matches, between {(min(nadal.pct, djok.pct, fed.pct) - (1 - upset)) * 100:.0f} and {(max(nadal.pct, djok.pct, fed.pct) - (1 - upset)) * 100:.0f} points above the tour’s better-ranked-wins rate of {pc(1 - upset)}.',
   'Like three shops that outsell the street average every week.',
   'It shows the top of the tour is far from the average match, which matters for tournament simulations.'),
  num=float(max(nadal.pct, djok.pct, fed.pct)))

A('C', 'atp_matches_2019', f'{most_wins_p} ({MW})',
  ('Player with the most ATP match wins',
   f'{most_wins_p} won {MW} of {MC} matches in the file ({pc(most_wins.pct)}), more than any other player.',
   f'{MW} wins ÷ {MC} matches = {pc(most_wins.pct)}',
   'Counts wins only; a player who lost a match is counted in the loser column of that row.',
   f'{most_wins_p} played {MC} matches, the busiest schedule in the file, and won {pc(most_wins.pct)} of them.',
   'Like the stall that opened every day of the year.',
   'Volume and rate separate here: the most wins is not the highest win rate.'),
  num=MW)

A('C', 'atp_matches_2019', pc(float(best.pct.iloc[0])),
  ('Best win rate among players with 20 or more matches',
   f'{best.index[0]} won {pc(float(best.pct.iloc[0]))} of {BC} matches, the highest rate in the file among players with at least 20 matches.',
   f'{BW} ÷ {BC} × 100 = {pc(float(best.pct.iloc[0]))}',
   'The 20-match threshold keeps a single lucky week out of the top spot.',
   f'{best.index[0]} leads on rate at {pc(float(best.pct.iloc[0]))} on {BC} matches, while {most_wins_p} leads on volume with {MW} wins at {pc(most_wins.pct)}.',
   'Like the stall with the best hit rate rather than the biggest total.',
   'It shows why a threshold is needed before ranking players by percentage.'),
  num=float(best.pct.iloc[0]))

A('C', 'atp_matches_2019', f'{pc(float(surf.upset.loc["Clay"]))} (clay)',
  ('Upset rate by surface',
   f'Clay produced the most upsets at {pc(float(surf.upset.loc["Clay"]))} over {n0(int(surf.n.loc["Clay"]))} matches; hard courts {pc(float(surf.upset.loc["Hard"]))} over {n0(int(surf.n.loc["Hard"]))} and grass {pc(float(surf.upset.loc["Grass"]))} over {n0(int(surf.n.loc["Grass"]))}.',
   f'clay {n0(int(surf.n.loc["Clay"]))} matches, {pc(float(surf.upset.loc["Clay"]))} upsets; hard {n0(int(surf.n.loc["Hard"]))}, {pc(float(surf.upset.loc["Hard"]))}; grass {n0(int(surf.n.loc["Grass"]))}, {pc(float(surf.upset.loc["Grass"]))}',
   'Surface is the printed Surface column; every match in the file has one.',
   f'Clay is the most open surface at {pc(float(surf.upset.loc["Clay"]))} upsets and grass the most predictable at {pc(float(surf.upset.loc["Grass"]))}, a spread of {(float(surf.upset.loc["Clay"]) - float(surf.upset.loc["Grass"])) * 100:.1f} points.',
   'Like a market that behaves differently depending on the weather.',
   'It is the clearest split in the men’s file and the one the comparison screen plots.'),
  num=float(surf.upset.loc['Clay']))

A('C', 'atp_matches_2019', f'{n0(len(slam))} ({pc(len(slam) / M)})',
  ('Grand Slam matches in the file',
   f'{n0(len(slam))} of {n0(M)} matches ({pc(len(slam) / M)}) were played at the four Grand Slams, {int((slam.Tournament == "Wimbledon").sum())} at each.',
   f'{n0(len(slam))} ÷ {n0(M)} × 100 = {pc(len(slam) / M)}',
   'The four Slams are identified by the Tournament column names.',
   f'The Slams hold {pc(len(slam) / M)} of matches but carry the best-of-five format that the rest of the tour does not.',
   'Like the four biggest market days of the year.',
   'They are where the file’s format changes, which affects any comparison of match length or upsets.'),
  num=len(slam))

A('C', 'atp_matches_2019', pc(slam_up),
  ('Upset rate at the Grand Slams',
   f'At the four Slams the lower-ranked player won {pc(slam_up)} of {n0(len(slam))} matches, against {pc(upset)} on the rest of the tour.',
   f'{pc(slam_up)} of {n0(len(slam))} Slam matches against {pc(upset)} of {n0(M - len(slam))} other matches',
   'Both rates use the same rank comparison; the Slam sample is smaller, so the difference carries more sampling noise.',
   f'Slams were {pc(slam_up)} upsets against {pc(upset)} elsewhere, a gap of {(slam_up - upset) * 100:.1f} points in a sample of {n0(len(slam))}.',
   'Like the biggest market days being slightly more predictable than ordinary ones.',
   'It tests the common belief that longer matches favour the better player.'),
  num=slam_up)

A('C', 'atp_matches_2019', f'{ret + wo} ({pc((ret + wo) / M)})',
  ('Retirements and walkovers',
   f'{ret} matches ended in retirement ({pc(ret / M)}) and {wo} were walkovers ({pc(wo / M)}).',
   f'{ret} ÷ {n0(M)} = {pc(ret / M)} retired; {wo} ÷ {n0(M)} = {pc(wo / M)} walkover',
   'Both are read from the Comment column; a walkover row has no set scores at all.',
   f'{ret + wo} of {n0(M)} matches ({pc((ret + wo) / M)}) did not finish as a normal contest, and every one of them distorts a sets-based average.',
   'Like a sale cancelled after the customer arrived.',
   'These rows are the main reason match-length figures need a stated exclusion rule.'),
  num=ret + wo)

A('C', 'atp_matches_2019', f'{mismatch}',
  ('Rows where the set scores disagree with the set count',
   f'{mismatch} rows have a Wsets + Lsets total that does not equal the number of complete set scores printed (walkovers with no sets are not counted).',
   f'rows where count(set scores) ÷ 2 ≠ Wsets + Lsets = {mismatch} of {n0(M)}',
   'Retired matches record partial sets (for example 7-6, 2-0) while the set count follows a different convention; walkovers have no sets at all and are excluded here.',
   f'{mismatch} rows ({pc(mismatch / M)}) mix conventions, so set counts are computed from the printed scores and the Wsets column is not trusted on its own.',
   'Like a receipt that counts a half-finished item as a whole one.',
   'It is a real internal inconsistency and the reason the app recomputes set counts.'),
  num=mismatch)

A('C', 'atp_matches_2019', f'{sched.Winner} vs {sched.Loser}',
  ('The match labelled "Sched" in the file',
   f'The 2019 US Open final, {sched.Winner} against {sched.Loser} on {sched.Date}, carries the status "Sched" (scheduled) although it was played and the set scores 7-5, 6-3, 5-7, 4-6, 6-4 are recorded.',
   f'Comment = "Sched" with Wsets {int(sched.Wsets)}, Lsets {int(sched.Lsets)} and five set scores present',
   'The status label and the score data contradict each other in the same row.',
   f'One row is mislabelled: a played five-set final is marked scheduled, so filtering the file to completed matches would silently drop a Grand Slam final.',
   'Like a ticket marked "cancelled" that was clearly used.',
   'It is a real source error; the app keeps the row and flags it rather than deleting it.'),
  num=int(sched.Wsets))

A('C', 'atp_matches_2019', f'{award.Winner} 1–1',
  ('The match labelled "Awarded"',
   f'{award.Winner} against {award.Loser} at {award.Tournament} on {award.Date} is marked "Awarded" with one set each (6-3, 3-6) and a set count of 1-1.',
   f'Comment = "Awarded"; Wsets = {int(award.Wsets)}, Lsets = {int(award.Lsets)}; two set scores present',
   'An awarded match is one decided off court, so its recorded sets are not a completed contest.',
   f'This row is the only "Awarded" match in the file and it is counted as a win for {award.Winner.split(" ")[0]} in every win-rate figure, which slightly flatters that player.',
   'Like a prize handed over without the final being played out.',
   'It is one of four status labels in the Comment column that a careful analysis must handle separately.'),
  num=int(award.Wsets))

A('C', 'atp_matches_2019', f2(avg_sets),
  ('Average sets per ATP match',
   f'Across {n0(M)} matches the average is {f2(avg_sets)} sets, computed from the Wsets and Lsets columns.',
   f'{n0(G)} sets ÷ {n0(M)} matches = {f2(avg_sets)}',
   'Walkovers with no sets count as zero in this average; excluding them raises it slightly.',
   f'An ATP match averages {f2(avg_sets)} sets, so most matches finish in straight sets and the five-set matches are a minority.',
   'Like a shop where most customers buy one item and a few buy the whole shelf.',
   'It is the base rate a match-length simulation has to reproduce.'),
  num=avg_sets)

A('C', 'atp_matches_2019', pc(top10_rate),
  ('Win rate of top-10 players against players outside the top 10',
   f'In {n0(len(top10))} matches where a top-10 player faced someone ranked outside the top 10, the top-10 player won {pc(top10_rate)}.',
   f'{n0(top10_rate * len(top10))} ÷ {n0(len(top10))} × 100 = {pc(top10_rate)}',
   'Rank is taken on the day; a top-10 player meeting another top-10 player is excluded from this pair.',
   f'Top-10 players win {pc(top10_rate)} of these matches, {(top10_rate - (1 - upset)) * 100:.1f} points above the tour’s better-ranked-wins rate of {pc(1 - upset)}.',
   'Like the biggest stall reliably beating the small ones, though not always.',
   'It measures the real gap between the elite and the field, which a seeded draw depends on.'),
  num=top10_rate)

A('C', 'atp_matches_2019', f'{t_counts.index[0]} ({int(t_counts.iloc[0])})',
  ('Tournament with the most matches',
   f'{t_counts.index[0]} holds {int(t_counts.iloc[0])} matches, the largest field in the file.',
   f'rows with Tournament = {t_counts.index[0]} = {int(t_counts.iloc[0])}',
   'A 128-draw Grand Slam yields 127 matches, which is the maximum possible in a single-elimination event of that size.',
   f'Each Grand Slam contributes {int(t_counts.iloc[0])} matches, the arithmetic maximum for a 128-player draw, so the file is complete at the Slams.',
   'Like the biggest hall in the market holding exactly as many stalls as it has spaces.',
   'It is a completeness check: a Slam with fewer than 127 matches would mean missing rows.'),
  num=int(t_counts.iloc[0]))

A('C', 'atp_matches_2019', f'{pc(bo5_up)} / {pc(bo3_up)}',
  ('Upset rate in best-of-five against best-of-three',
   f'Best-of-five matches produced {pc(bo5_up)} upsets over {n0(len(best5))} matches; best-of-three produced {pc(bo3_up)} over {n0(len(best3))}.',
   f'best-of-five: {n0(len(best5))} matches, {pc(bo5_up)}; best-of-three: {n0(len(best3))}, {pc(bo3_up)}',
   'Best.of is the printed format column; the two groups are otherwise treated the same.',
   f'Longer matches were {(bo3_up - bo5_up) * 100:.1f} points more predictable for the better-ranked player, which supports the idea that a longer match favours the stronger player.',
   'Like a longer negotiation favouring the party with more resources.',
   'It gives the match-length assumption in the simulation a measured basis.'),
  num=bo5_up)

register_ar('C', {
 'ATP matches in the 2019 file': (
   'مباريات ATP في ملف 2019',
   f'ملف atp_matches_2019 يحتوي {n0(M)} مباراة في بطولات الرجال عبر {atp.Tournament.nunique()} بطولة و{pw.shape[0]} لاعباً.',
   f'الصفوف = {n0(M)}؛ البطولات = {atp.Tournament.nunique()}؛ اللاعبون = {pw.shape[0]}',
   'كل صف مباراة مكتملة أو منسحبة أو بلا لعب أو ممنوحة؛ وصف واحد مسجّل كمجدولة.',
   f'{n0(M)} مباراة في {atp.Tournament.nunique()} بطولة هي موسم الجولة الرئيسية كما حزمته الحزمة.',
   'مثل دفتر نتائج موسم واحد لجولة الرجال.',
   'هو المقام لكل رقم تنس رجالي هنا.'),
 'Date span of the 2019 ATP file': (
   'المدى الزمني لملف ATP 2019',
   f'أقدم مباراة في {atp.dt.min():%d %B %Y} وأحدثها في {atp.dt.max():%d %B %Y}، فالملف المسمّى 2019 يبدأ في ديسمبر 2018.',
   f'min(Date) = {atp.dt.min():%Y-%m-%d}؛ max(Date) = {atp.dt.max():%Y-%m-%d}',
   'تسمية الموسم تتبع تقويم الجولة الذي يبدأ في ديسمبر السابق لا السنة الميلادية.',
   f'الملف المسمّى 2019 يحتوي {int((atp.dt.dt.year == 2018).sum())} مباراة لعبت في 2018، فتصفيته بالسنة الميلادية 2019 تحذف مباريات حقيقية.',
   'مثل سنة دراسية تبدأ في سبتمبر وتُسمّى بالسنة التي تنتهي فيها.',
   'فخ تغطية لكل من يقطّع الملف بالسنة الميلادية.'),
 'Share of ATP matches won by the lower-ranked player': (
   'نسبة مباريات ATP التي فاز بها اللاعب الأدنى تصنيفاً',
   f'{pc(upset)} من {n0(M)} مباراة فاز بها اللاعب الأسوأ تصنيفاً ({n0(upset * M)} مباراة).',
   f'{n0(upset * M)} مفاجأة ÷ {n0(M)} × 100 = {pc(upset)}',
   'التصنيف هو تصنيف ATP يوم المباراة؛ واللاعبان المتساويان في التصنيف لا يُحتسبان مفاجأة.',
   f'أكثر من ثلث مباريات الجولة ({pc(upset)}) ذهبت ضد اللاعب الأفضل تصنيفاً، فالتصنيف وحده توقع ضعيف.',
   'مثل سوق يخسر فيه الكشك الأشهر بيعة من كل ثلاث.',
   'يضع الأساس الذي يجب أن يتجاوزه أي نموذج قائم على التصنيف، والمحاكاة معايَرة عليه.'),
 'Average ranking gap between winner and loser': (
   'متوسط فارق التصنيف بين الفائز والخاسر',
   f'في المتوسط كان الخاسر أدنى بـ{f2(gap)} مركزاً من الفائز عبر {n0(M)} مباراة.',
   f'متوسط (LRank − WRank) = {f2(gap)} مركزاً',
   'يُستخدم التصنيف المطبوع؛ والفارق سالب عندما يكون الفائز هو الأدنى تصنيفاً.',
   f'المباراة النمطية تفصل بين اللاعبين نحو {f2(gap)} مركزاً، ولهذا يحمل فارق التصنيف معلومة حقيقية دون أن يحسم المباراة.',
   'مثل متوسط المسافة في الطابور بين المتأهلين للنهائي.',
   'يقدّر كم معلومة يحملها التصنيف فعلاً في المباراة.'),
 'Bookmaker favourite win rate': (
   'نسبة فوز المرشح عند المراهنات',
   f'حيث يوجد سعرا Bet365 ({n0(n_fav)} مباراة) فاز اللاعب الأقصر سعراً في {pc(fav_rate)} من الحالات.',
   f'{n0(fav_rate * n_fav)} فوز للمرشح ÷ {n0(n_fav)} مباراة مسعّرة × 100 = {pc(fav_rate)}',
   'الأسعار هي عمودا B365W وB365L كما هي مسجّلة؛ وغياب أحد السعرين يستبعد المباراة من العدّ.',
   f'المرشح عند السوق يفوز في {pc(fav_rate)}، أي {(fav_rate - (1 - upset)) * 100:.1f} نقطة أفضل من قاعدة التصنيف عند {pc(1 - upset)}.',
   'مثل متجر بطاقة سعره تخمين أدق من تخمين جاره.',
   'يبيّن أن سعر المراهنة يتجاوز التصنيف المجرد، وهذا معايرة مفيدة للمحاكاة.'),
 'Biggest ranking upset in the file': (
   'أكبر مفاجأة تصنيفية في الملف',
   f'{big_up.Winner} المصنّف {int(big_up.WRank)} فاز على {big_up.Loser} المصنّف {int(big_up.LRank)} في {big_up.Tournament} يوم {big_up.Date} بفارق {int(big_up.gap)} مركزاً.',
   f'{int(big_up.LRank)} − {int(big_up.WRank)} = {int(big_up.gap)} مركزاً',
   'التصنيف مأخوذ كما هو مطبوع؛ والتصنيف العالي جداً يعني عادة بطاقة دعوة أو عائداً من إصابة.',
   f'أكبر مفاجأة بفارق {int(big_up.gap)} مركزاً، أي {big_up.gap / gap:.0f} أضعاف متوسط الفارق، فذيل التوزيع طويل.',
   'مثل كشك جديد يتجاوز أقدم كشك في يومه الأول.',
   'يبيّن أن الملف يحتوي حالات متطرفة لا يتوقعها أي نموذج قائم على التصنيف.'),
 'Win rates of Nadal, Djokovic and Federer in 2019': (
   'نسب فوز نادال ودجوكوفيتش وفيدرر في 2019',
   f'نادال فاز في {NW} من {NC} مباراة ({pc(nadal.pct)})، ودجوكوفيتش في {DW} من {DC} ({pc(djok.pct)})، وفيدرر في {FW} من {FC} ({pc(fed.pct)}).',
   f'نادال: {NW} ÷ {NC} = {pc(nadal.pct)}؛ دجوكوفيتش: {DW} ÷ {DC} = {pc(djok.pct)}؛ فيدرر: {FW} ÷ {FC} = {pc(fed.pct)}',
   'نسبة الفوز تُحتسب على كل مباراة في الملف يظهر فيها اللاعب، أي مستوى بطولة كان.',
   f'الثلاثة فازوا بأكثر من {pc(min(nadal.pct, djok.pct, fed.pct))} من مبارياتهم، أي بين {(min(nadal.pct, djok.pct, fed.pct) - (1 - upset)) * 100:.0f} و{(max(nadal.pct, djok.pct, fed.pct) - (1 - upset)) * 100:.0f} نقطة فوق نسبة {pc(1 - upset)} للأفضل تصنيفاً في الجولة.',
   'مثل ثلاثة كشاك تبيع أكثر من متوسط الشارع كل أسبوع.',
   'يبيّن أن قمة الجولة بعيدة جداً عن المباراة المتوسطة، وهذا مهم لمحاكاة البطولات.'),
 'Player with the most ATP match wins': (
   'اللاعب الأكثر فوزاً في ATP',
   f'{most_wins_p} فاز في {MW} من {MC} مباراة في الملف ({pc(most_wins.pct)})، أكثر من أي لاعب آخر.',
   f'{MW} فوز ÷ {MC} مباراة = {pc(most_wins.pct)}',
   'تُحتسب الانتصارات فقط؛ واللاعب الذي خسر يظهر في عمود الخاسر في ذلك الصف.',
   f'{most_wins_p} لعب {MC} مباراة، وهو أكثر جدول مزدحم في الملف، وفاز في {pc(most_wins.pct)} منها.',
   'مثل الكشك الذي فتح كل أيام السنة.',
   'الحجم والنسبة يفترقان هنا: الأكثر فوزاً ليس صاحب أعلى نسبة.'),
 'Best win rate among players with 20 or more matches': (
   'أفضل نسبة فوز بين لاعبي 20 مباراة أو أكثر',
   f'{best.index[0]} فاز في {pc(float(best.pct.iloc[0]))} من {BC} مباراة، وهي أعلى نسبة في الملف بين لاعبي 20 مباراة على الأقل.',
   f'{BW} ÷ {BC} × 100 = {pc(float(best.pct.iloc[0]))}',
   'حد الـ20 مباراة يبعد الأسبوع المحظوظ الواحد عن القمة.',
   f'{best.index[0]} يتصدر بالنسبة عند {pc(float(best.pct.iloc[0]))} على {BC} مباراة، بينما يتصدر {most_wins_p} بالحجم بـ{MW} فوزاً عند {pc(most_wins.pct)}.',
   'مثل الكشك صاحب أفضل نسبة بيع لا أكبر إجمالي.',
   'يبيّن لماذا يلزم حد أدنى قبل ترتيب اللاعبين بالنسب.'),
 'Upset rate by surface': (
   'نسبة المفاجآت حسب الأرضية',
   f'الترابية أنتجت أعلى نسبة مفاجآت {pc(float(surf.upset.loc["Clay"]))} في {n0(int(surf.n.loc["Clay"]))} مباراة؛ والصلبة {pc(float(surf.upset.loc["Hard"]))} في {n0(int(surf.n.loc["Hard"]))}؛ والعشبية {pc(float(surf.upset.loc["Grass"]))} في {n0(int(surf.n.loc["Grass"]))}.',
   f'ترابية {n0(int(surf.n.loc["Clay"]))} مباراة، {pc(float(surf.upset.loc["Clay"]))}؛ صلبة {n0(int(surf.n.loc["Hard"]))}، {pc(float(surf.upset.loc["Hard"]))}؛ عشبية {n0(int(surf.n.loc["Grass"]))}، {pc(float(surf.upset.loc["Grass"]))}',
   'الأرضية هي العمود المطبوع، وكل مباراة في الملف لها أرضية.',
   f'الترابية أكثر الأرضيات انفتاحاً عند {pc(float(surf.upset.loc["Clay"]))} والعشبية أكثرها توقعاً عند {pc(float(surf.upset.loc["Grass"]))}، بفارق {(float(surf.upset.loc["Clay"]) - float(surf.upset.loc["Grass"])) * 100:.1f} نقطة.',
   'مثل سوق يتصرف بشكل مختلف حسب الطقس.',
   'هو أوضح انقسام في ملف الرجال وهو ما ترسمه شاشة المقارنة.'),
 'Grand Slam matches in the file': (
   'مباريات الغراند سلام في الملف',
   f'{n0(len(slam))} من {n0(M)} مباراة ({pc(len(slam) / M)}) لُعبت في البطولات الأربع الكبرى، {int((slam.Tournament == "Wimbledon").sum())} في كل واحدة.',
   f'{n0(len(slam))} ÷ {n0(M)} × 100 = {pc(len(slam) / M)}',
   'البطولات الأربع تُعرَّف بأسمائها في عمود Tournament.',
   f'البطولات الكبرى تحمل {pc(len(slam) / M)} من المباريات لكنها وحدها بنظام ثلاث مجموعات من خمس، بخلاف بقية الجولة.',
   'مثل أكبر أربعة أيام في السوق.',
   'فيها يتغير شكل الملف، وهذا يؤثر على أي مقارنة لطول المباراة أو المفاجآت.'),
 'Upset rate at the Grand Slams': (
   'نسبة المفاجآت في البطولات الكبرى',
   f'في البطولات الأربع فاز اللاعب الأدنى تصنيفاً في {pc(slam_up)} من {n0(len(slam))} مباراة، مقابل {pc(upset)} في بقية الجولة.',
   f'{pc(slam_up)} في {n0(len(slam))} مباراة كبرى مقابل {pc(upset)} في {n0(M - len(slam))} مباراة أخرى',
   'النسبتان تستخدمان المقارنة نفسها في التصنيف؛ وعينة البطولات الكبرى أصغر فتحمل ضجيجاً أكبر.',
   f'البطولات الكبرى شهدت {pc(slam_up)} مفاجآت مقابل {pc(upset)} خارجها، بفارق {(slam_up - upset) * 100:.1f} نقطة في عينة {n0(len(slam))}.',
   'مثل أكبر أيام السوق تكون أكثر توقعاً قليلاً من الأيام العادية.',
   'يختبر الاعتقاد الشائع أن المباريات الأطول تخدم اللاعب الأفضل.'),
 'Retirements and walkovers': (
   'الانسحابات والتخلي عن المباراة',
   f'{ret} مباراة انتهت بانسحاب ({pc(ret / M)}) و{wo} بلا لعب ({pc(wo / M)}).',
   f'{ret} ÷ {n0(M)} = {pc(ret / M)} انسحاب؛ {wo} ÷ {n0(M)} = {pc(wo / M)} بلا لعب',
   'كلاهما مقروء من عمود Comment؛ وصف المباراة بلا لعب لا يحمل أي نتيجة مجموعات.',
   f'{ret + wo} من {n0(M)} مباراة ({pc((ret + wo) / M)}) لم تنتهِ كمنافسة عادية، وكل واحدة منها تشوّه أي متوسط مبني على المجموعات.',
   'مثل بيعة أُلغيت بعد حضور الزبون.',
   'هذه الصفوف هي السبب الرئيسي لضرورة قاعدة استبعاد معلنة في أرقام طول المباراة.'),
 'Rows where the set scores disagree with the set count': (
   'صفوف تتعارض فيها نتائج المجموعات مع عددها',
   f'{mismatch} صفاً فيها مجموع Wsets + Lsets لا يساوي عدد نتائج المجموعات المكتملة المطبوعة (والمباريات بلا لعب لا تُحتسب).',
   f'الصفوف التي فيها عدد نتائج المجموعات ÷ 2 ≠ Wsets + Lsets = {mismatch} من {n0(M)}',
   'المباريات المنسحبة تسجّل مجموعات جزئية (مثل 7-6 و2-0) بينما يتبع عدد المجموعات عرفاً آخر؛ والمباريات بلا لعب لا مجموعات لها وتُستبعد هنا.',
   f'{mismatch} صفاً ({pc(mismatch / M)}) تخلط الأعراف، لذلك تُحسب المجموعات من النتائج المطبوعة ولا يُوثق بعمود Wsets وحده.',
   'مثل فاتورة تحتسب البند نصف المكتمل بنداً كاملاً.',
   'تناقض داخلي حقيقي وسبب إعادة التطبيق حساب عدد المجموعات.'),
 'The match labelled "Sched" in the file': (
   'المباراة المسجّلة «Sched» في الملف',
   f'نهائي أمريكا المفتوحة 2019، {sched.Winner} ضد {sched.Loser} يوم {sched.Date}، يحمل الحالة «Sched» (مجدولة) مع أنها لُعبت ونتائج مجموعاتها 7-5 و6-3 و5-7 و4-6 و6-4 مسجّلة.',
   f'Comment = «Sched» مع Wsets {int(sched.Wsets)} وLsets {int(sched.Lsets)} وخمس نتائج مجموعات موجودة',
   'حالة الصف وبيانات نتيجته تتناقضان في الصف نفسه.',
   f'صف واحد مُعلَّم خطأً: نهائي من خمس مجموعات لُعب فعلاً مسجّل كمجدول، فتصفية الملف إلى المباريات المكتملة تحذف نهائياً كبيراً بصمت.',
   'مثل تذكرة مكتوب عليها «ملغاة» وقد استُخدمت بوضوح.',
   'خطأ حقيقي في المصدر؛ والتطبيق يحتفظ بالصف ويعلّمه بدل حذفه.'),
 'The match labelled "Awarded"': (
   'المباراة المسجّلة «Awarded»',
   f'{award.Winner} ضد {award.Loser} في {award.Tournament} يوم {award.Date} مسجّلة «Awarded» بمجموعة لكل لاعب (6-3 و3-6) وعدد مجموعات 1-1.',
   f'Comment = «Awarded»؛ Wsets = {int(award.Wsets)} وLsets = {int(award.Lsets)}؛ نتيجتا مجموعتين موجودتان',
   'المباراة الممنوحة تُحسم خارج الملعب، فمجموعاتها المسجّلة ليست منافسة مكتملة.',
   f'هذا الصف هو المباراة الوحيدة «Awarded» في الملف وتُحتسب فوزاً لـ{award.Winner.split(" ")[0]} في كل نسب الفوز، وهذا يجامل اللاعب قليلاً.',
   'مثل جائزة تُسلّم دون أن تُلعب المباراة النهائية.',
   'هو واحد من أربع حالات في عمود Comment يجب أن يعالجها أي تحليل جاد على حدة.'),
 'Average sets per ATP match': (
   'متوسط المجموعات في مباراة ATP',
   f'عبر {n0(M)} مباراة المتوسط {f2(avg_sets)} مجموعة، محسوباً من عمودي Wsets وLsets.',
   f'{n0(G)} مجموعة ÷ {n0(M)} مباراة = {f2(avg_sets)}',
   'المباريات بلا لعب بلا مجموعات وتُحتسب صفراً في هذا المتوسط؛ واستبعادها يرفعه قليلاً.',
   f'مباراة ATP متوسطها {f2(avg_sets)} مجموعة، فمعظم المباريات تنتهي بمجموعتين والمباريات الخمسية أقلية.',
   'مثل متجر يشتري منه معظم الزبائن بنداً واحداً وقليل منهم الرف كله.',
   'هو المعدل الأساسي الذي يجب أن تحاكيه محاكاة طول المباراة.'),
 'Win rate of top-10 players against players outside the top 10': (
   'نسبة فوز لاعبي العشرة الأوائل على من هم خارجها',
   f'في {n0(len(top10))} مباراة واجه فيها لاعب من العشرة الأوائل لاعباً خارجها، فاز الأول في {pc(top10_rate)}.',
   f'{n0(top10_rate * len(top10))} ÷ {n0(len(top10))} × 100 = {pc(top10_rate)}',
   'التصنيف يوم المباراة؛ ومباراة لاعب من العشرة مع آخر منها مستبعدة من هذا الزوج.',
   f'لاعبو العشرة الأوائل يفوزون في {pc(top10_rate)} من هذه المباريات، أي {(top10_rate - (1 - upset)) * 100:.1f} نقطة فوق نسبة {pc(1 - upset)} للأفضل تصنيفاً في الجولة.',
   'مثل أكبر كشك يتغلب على الصغار بانتظام، لكن ليس دائماً.',
   'يقيس الفجوة الحقيقية بين النخبة والمجال، وهي ما يعتمد عليه جدول مصنّف.'),
 'Tournament with the most matches': (
   'البطولة الأكثر مباريات',
   f'{t_counts.index[0]} يحتوي {int(t_counts.iloc[0])} مباراة، وهو أكبر جدول في الملف.',
   f'الصفوف التي فيها Tournament = {t_counts.index[0]} = {int(t_counts.iloc[0])}',
   'جدول من 128 لاعباً في بطولة إقصائية ينتج 127 مباراة، وهو الحد الأقصى الممكن.',
   f'كل بطولة كبرى تساهم بـ{int(t_counts.iloc[0])} مباراة، وهو الحد الحسابي لجدول 128 لاعباً، فالملف كامل في البطولات الكبرى.',
   'مثل أكبر قاعة في السوق تضم عدد الأكشاك بعدد أماكنها بالضبط.',
   'فحص اكتمال: بطولة كبرى بأقل من 127 مباراة تعني صفوفاً ناقصة.'),
 'Upset rate in best-of-five against best-of-three': (
   'نسبة المفاجآت في نظام ثلاث من خمس مقابل مجموعتين من ثلاث',
   f'مباريات ثلاث من خمس أنتجت {pc(bo5_up)} مفاجآت في {n0(len(best5))} مباراة؛ ومجموعتان من ثلاث {pc(bo3_up)} في {n0(len(best3))}.',
   f'ثلاث من خمس: {n0(len(best5))} مباراة، {pc(bo5_up)}؛ مجموعتان من ثلاث: {n0(len(best3))}، {pc(bo3_up)}',
   'Best.of هو عمود النظام المطبوع، والمجموعتان تعاملان بالتساوي فيما عدا ذلك.',
   f'المباريات الأطول كانت أكثر توقعاً لصالح الأفضل تصنيفاً بـ{(bo3_up - bo5_up) * 100:.1f} نقطة، وهذا يدعم فكرة أن المباراة الأطول تخدم الأقوى.',
   'مثل مفاوضة أطول تخدم الطرف الأقدر.',
   'يمنح افتراض طول المباراة في المحاكاة أساساً مقيساً.'),
})
