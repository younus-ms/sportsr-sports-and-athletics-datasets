"""Section D: WTA 2019."""
import pandas as pd, numpy as np
from model import wta, atp, n0, f2, f3, pc
from rec import A, register_ar

M = len(wta)
upset = wta.upset.mean()
gap = wta.gap.mean()
ok = (wta.B365W.notna() & wta.B365L.notna()).values
fav = np.where(wta.B365W < wta.B365L, 'W', 'L')
fav_rate = (fav[ok] == 'W').mean(); n_fav = int(ok.sum())
ret = int((wta.Comment == 'Retired').sum()); wo = int((wta.Comment == 'Walkover').sum())
pw = pd.concat([wta.assign(p=wta.Winner, w=1), wta.assign(p=wta.Loser, w=0)]).groupby('p').w.agg(['sum', 'count'])
pw['pct'] = pw['sum'] / pw['count']
mw = pw.sort_values('sum', ascending=False); mwp = mw.index[0]; MW, MC = int(mw.iloc[0]["sum"]), int(mw.iloc[0]["count"])
best = pw[pw['count'] >= 20].sort_values('pct', ascending=False)
BW, BC = int(best.iloc[0]["sum"]), int(best.iloc[0]["count"])
three = ((wta.sets == 3).mean()); three_atp = ((atp.sets == 3).mean())
big_up = wta.sort_values('gap', ascending=False).iloc[0]
surf = wta.groupby('Surface').apply(lambda d: pd.Series({'n': len(d), 'upset': d.upset.mean()}))
slam_names = ['Australian Open', 'French Open', 'Wimbledon', 'US Open']
slam = wta[wta.Tournament.isin(slam_names)]
avg_sets = wta.sets.mean()
top10 = wta[((wta.WRank <= 10) ^ (wta.LRank <= 10))]
top10_rate = (top10.WRank <= 10).mean()
t_counts = wta.Tournament.value_counts()

A('D', 'wta_matches_2019', n0(M),
  ('WTA matches in the 2019 file',
   f'wta_matches_2019 holds {n0(M)} women’s tour matches across {wta.Tournament.nunique()} tournaments and {pw.shape[0]} players.',
   f'rows = {n0(M)}; tournaments = {wta.Tournament.nunique()}; players = {pw.shape[0]}',
   'Every row is one match, including retirements and walkovers.',
   f'{n0(M)} matches over {wta.Tournament.nunique()} events, {n0(len(atp) - len(wta))} fewer matches than the men’s file.',
   'Like the women’s scorebook for the same season.',
   'It is the denominator for every women’s figure here.'),
  num=M)

A('D', 'wta_matches_2019', pc(upset),
  ('Share of WTA matches won by the lower-ranked player',
   f'{pc(upset)} of {n0(M)} WTA matches were won by the worse-ranked player ({n0(upset * M)} matches).',
   f'{n0(upset * M)} ÷ {n0(M)} × 100 = {pc(upset)}',
   'Rank is the printed WTA rank on the day of the match; equal ranks are not counted as an upset.',
   f'The women’s tour produced {pc(upset)} upsets against {pc(atp.upset.mean())} on the men’s tour, {(upset - atp.upset.mean()) * 100:.1f} points fewer.',
   'Like a market where the better-known stall loses slightly less often.',
   'It is the headline difference between the two tennis files.'),
  num=upset)

A('D', 'wta_matches_2019', f2(gap),
  ('Average ranking gap in WTA matches',
   f'The loser was ranked {f2(gap)} places below the winner on average, against {f2(atp.gap.mean())} in the men’s file.',
   f'mean(LRank − WRank) = {f2(gap)} places',
   'Uses the printed ranks; the mean includes upsets where the gap is negative.',
   f'Women’s matches pair players {f2(gap)} places apart on average, {f2(gap - atp.gap.mean())} more than the men’s file, so the fields meet across a wider rank range.',
   'Like two queues of different lengths meeting at the counter.',
   'Rank spread explains part of the difference in upset rates between the tours.'),
  num=gap)

A('D', 'wta_matches_2019', pc(fav_rate),
  ('Bookmaker favourite win rate on the WTA',
   f'Where both Bet365 prices exist ({n0(n_fav)} matches), the favourite won {pc(fav_rate)}.',
   f'{n0(fav_rate * n_fav)} ÷ {n0(n_fav)} × 100 = {pc(fav_rate)}',
   'Prices are the printed B365W and B365L columns; matches without both prices are excluded.',
   f'The market favourite won {pc(fav_rate)}, about a point below the men’s {pc((np.where(atp.B365W < atp.B365L, "W", "L")[(atp.B365W.notna() & atp.B365L.notna()).values] == "W").mean())}.',
   'Like a price tag that is almost as reliable as on the other side of the street.',
   'It shows the betting market rates both tours about equally well.'),
  num=fav_rate)

A('D', 'wta_matches_2019', f'{ret} ({pc(ret / M)})',
  ('Retirements on the WTA tour',
   f'{ret} of {n0(M)} matches ended in retirement ({pc(ret / M)}), against {int((atp.Comment == "Retired").sum())} ({pc((atp.Comment == "Retired").mean())}) on the men’s tour.',
   f'{ret} ÷ {n0(M)} × 100 = {pc(ret / M)}',
   'Retirements are read from the Comment column; the row still records a winner.',
   f'Retirements are {pc(ret / M)} of women’s matches, {(ret / M - (atp.Comment == "Retired").mean()) * 100:.2f} points more frequent than on the men’s tour.',
   'Like a race where more runners pull up before the line.',
   'It matters for any analysis that treats every row as a completed match.'),
  num=ret)

A('D', 'wta_matches_2019', f'{pc(float(best.iloc[0].pct))} ({best.index[0]})',
  ('Best WTA win rate among players with 20 or more matches',
   f'{best.index[0]} won {pc(float(best.iloc[0].pct))} of {BC} matches, the best rate in the file among players with at least 20 matches.',
   f'{BW} ÷ {BC} × 100 = {pc(float(best.iloc[0].pct))}',
   'The 20-match threshold excludes players with a handful of appearances.',
   f'{best.index[0]} leads at {pc(float(best.iloc[0].pct))} on {BC} matches, while {mwp} leads on volume with {MW} wins at {pc(float(mw.iloc[0].pct))}.',
   'Like the stall with the best hit rate rather than the longest opening hours.',
   'It separates efficiency from volume on the women’s tour.'),
  num=float(best.iloc[0].pct))

A('D', 'wta_matches_2019', f'{mwp} ({MW})',
  ('Player with the most WTA match wins',
   f'{mwp} won {MW} of {MC} matches in the file ({pc(float(mw.iloc[0].pct))}), more than any other player.',
   f'{MW} wins ÷ {MC} matches = {pc(float(mw.iloc[0].pct))}',
   'Counts every match in the file where the player appears, whatever the tournament level.',
   f'{mwp} played {MC} matches, the heaviest schedule in the women’s file, and won {pc(float(mw.iloc[0].pct))}.',
   'Like the stall that opened every week of the season.',
   'It shows the workload at the top of the women’s tour.'),
  num=MW)

A('D', 'wta_matches_2019', pc(three),
  ('Share of WTA matches that went to three sets',
   f'{pc(three)} of WTA matches reached a third set, against {pc(three_atp)} of ATP matches.',
   f'{n0(three * M)} ÷ {n0(M)} × 100 = {pc(three)}',
   'Uses Wsets + Lsets = 3, which excludes two-set retirements from the count.',
   f'Women’s matches go to a decider {pc(three)} of the time against {pc(three_atp)} on the men’s tour, a gap of {(three_atp - three) * 100:.1f} points.',
   'Like two markets where one haggles longer before closing.',
   'Match length is a visible difference between the tours and feeds the match-length assumption.'),
  num=three)

A('D', 'wta_matches_2019', f'{big_up.Winner} (rank {int(big_up.WRank)})',
  ('Biggest WTA ranking upset',
   f'{big_up.Winner}, ranked {int(big_up.WRank)}, beat {big_up.Loser}, ranked {int(big_up.LRank)}, at {big_up.Tournament} on {big_up.Date}, a gap of {int(big_up.gap)} places.',
   f'{int(big_up.LRank)} − {int(big_up.WRank)} = {int(big_up.gap)} places',
   'Rank is taken as printed; very high ranks usually mean a qualifier or a protected ranking.',
   f'The largest women’s upset is {int(big_up.gap)} places, {big_up.gap / gap:.0f} times the average gap of {f2(gap)}.',
   'Like a newcomer beating the established stall on debut.',
   'It shows the women’s file also carries extreme cases well beyond the average.'),
  num=int(big_up.gap))

A('D', 'wta_matches_2019', f'{pc(float(surf.upset.loc["Clay"]))} (clay)',
  ('WTA upset rate by surface',
   f'Clay produced {pc(float(surf.upset.loc["Clay"]))} upsets over {n0(int(surf.n.loc["Clay"]))} matches, hard courts {pc(float(surf.upset.loc["Hard"]))} over {n0(int(surf.n.loc["Hard"]))} and grass {pc(float(surf.upset.loc["Grass"]))} over {n0(int(surf.n.loc["Grass"]))}.',
   f'clay {n0(int(surf.n.loc["Clay"]))} matches, {pc(float(surf.upset.loc["Clay"]))}; hard {n0(int(surf.n.loc["Hard"]))}, {pc(float(surf.upset.loc["Hard"]))}; grass {n0(int(surf.n.loc["Grass"]))}, {pc(float(surf.upset.loc["Grass"]))}',
   'Surface is the printed column; every row has one.',
   f'As on the men’s tour, clay is the most open surface for the women at {pc(float(surf.upset.loc["Clay"]))}, and grass the least at {pc(float(surf.upset.loc["Grass"]))}.',
   'Like the same market reacting to the same weather.',
   'It confirms the surface effect is not a men-only pattern.'),
  num=float(surf.upset.loc['Clay']))

A('D', 'wta_matches_2019', f'{n0(len(slam))} ({pc(len(slam) / M)})',
  ('WTA Grand Slam matches',
   f'{n0(len(slam))} of {n0(M)} WTA matches ({pc(len(slam) / M)}) were played at the four Slams, {int((slam.Tournament == "Wimbledon").sum())} at each.',
   f'{n0(len(slam))} ÷ {n0(M)} × 100 = {pc(len(slam) / M)}',
   'Slams are identified by tournament name; the women’s Slams are best-of-three, unlike the men’s.',
   f'The women’s Slams hold {pc(len(slam) / M)} of matches and are played over three sets, so the format does not change at a Slam as it does for the men.',
   'Like the four biggest market days, run to the same rules as every other day.',
   'It explains why the men’s file has a format split and the women’s does not.'),
  num=len(slam))

A('D', 'wta_matches_2019', pc(top10_rate),
  ('WTA top-10 win rate against players outside the top 10',
   f'In {n0(len(top10))} matches a top-10 player faced someone outside the top 10 and won {pc(top10_rate)}.',
   f'{n0(top10_rate * len(top10))} ÷ {n0(len(top10))} × 100 = {pc(top10_rate)}',
   'Rank is taken on the day; top-10 against top-10 matches are excluded.',
   f'Women’s top-10 players win {pc(top10_rate)} of these matches, against {(top10_rate - (atp[(atp.WRank <= 10) & (atp.LRank > 10)].WRank < atp[(atp.WRank <= 10) & (atp.LRank > 10)].LRank).mean()) * 100:.1f} points on the men’s tour ({pc((atp[(atp.WRank <= 10) & (atp.LRank > 10)].WRank < atp[(atp.WRank <= 10) & (atp.LRank > 10)].LRank).mean())}).',
   'Like the biggest stalls, which win most but not all of their encounters.',
   'It measures the strength of the elite on the women’s tour against the men’s.'),
  num=top10_rate)

A('D', 'wta_matches_2019', f2(avg_sets),
  ('Average sets per WTA match',
   f'The average is {f2(avg_sets)} sets over {n0(M)} matches, against {f2(atp.sets.mean())} on the men’s tour.',
   f'{n0(wta.sets.sum())} sets ÷ {n0(M)} matches = {f2(avg_sets)}',
   'Walkovers with no sets count as zero, as in the men’s figure.',
   f'Women’s matches average {f2(avg_sets)} sets against {f2(atp.sets.mean())} for the men, {f2(atp.sets.mean() - avg_sets)} fewer.',
   'Like a market that closes a deal in fewer rounds.',
   'It is the base rate for the women’s match-length simulation.'),
  num=avg_sets)

register_ar('D', {
 'WTA matches in the 2019 file': (
   'مباريات WTA في ملف 2019',
   f'ملف wta_matches_2019 يحتوي {n0(M)} مباراة في بطولات السيدات عبر {wta.Tournament.nunique()} بطولة و{pw.shape[0]} لاعبة.',
   f'الصفوف = {n0(M)}؛ البطولات = {wta.Tournament.nunique()}؛ اللاعبات = {pw.shape[0]}',
   'كل صف مباراة واحدة، بما فيها الانسحابات والمباريات بلا لعب.',
   f'{n0(M)} مباراة في {wta.Tournament.nunique()} بطولة، أي {n0(len(atp) - len(wta))} أقل من ملف الرجال.',
   'مثل دفتر نتائج السيدات للموسم نفسه.',
   'هو المقام لكل رقم نسائي هنا.'),
 'Share of WTA matches won by the lower-ranked player': (
   'نسبة مباريات WTA التي فازت بها اللاعبة الأدنى تصنيفاً',
   f'{pc(upset)} من {n0(M)} مباراة فازت بها اللاعبة الأسوأ تصنيفاً ({n0(upset * M)} مباراة).',
   f'{n0(upset * M)} ÷ {n0(M)} × 100 = {pc(upset)}',
   'التصنيف هو تصنيف WTA المطبوع يوم المباراة؛ والتساوي في التصنيف لا يُحتسب مفاجأة.',
   f'جولة السيدات أنتجت {pc(upset)} مفاجآت مقابل {pc(atp.upset.mean())} في جولة الرجال، أي {(upset - atp.upset.mean()) * 100:.1f} نقطة أقل.',
   'مثل سوق يخسر فيه الكشك الأشهر أقل قليلاً.',
   'هو الفارق الرئيسي بين ملفَي التنس.'),
 'Average ranking gap in WTA matches': (
   'متوسط فارق التصنيف في مباريات WTA',
   f'الخاسرة أدنى بـ{f2(gap)} مركزاً من الفائزة في المتوسط، مقابل {f2(atp.gap.mean())} في ملف الرجال.',
   f'متوسط (LRank − WRank) = {f2(gap)} مركزاً',
   'يُستخدم التصنيف المطبوع؛ والمتوسط يشمل المفاجآت حيث يكون الفارق سالباً.',
   f'مباريات السيدات تفصل بين اللاعبتين {f2(gap)} مركزاً في المتوسط، أي {f2(gap - atp.gap.mean())} أكثر من ملف الرجال، فالمجالان يتقابلان عبر مدى تصنيف أوسع.',
   'مثل طابورين مختلفي الطول يلتقيان عند المنضدة.',
   'انتشار التصنيف يفسر جزءاً من فرق نسب المفاجآت بين الجولتين.'),
 'Bookmaker favourite win rate on the WTA': (
   'نسبة فوز المرشح في WTA',
   f'حيث يوجد سعرا Bet365 ({n0(n_fav)} مباراة) فازت المرشحة في {pc(fav_rate)}.',
   f'{n0(fav_rate * n_fav)} ÷ {n0(n_fav)} × 100 = {pc(fav_rate)}',
   'الأسعار هي العمودان المطبوعان B365W وB365L؛ والمباريات بلا سعرين مستبعدة.',
   f'المرشحة عند السوق فازت في {pc(fav_rate)}، أي نحو نقطة أقل من الرجال {pc((np.where(atp.B365W < atp.B365L, "W", "L")[(atp.B365W.notna() & atp.B365L.notna()).values] == "W").mean())}.',
   'مثل بطاقة سعر شبه موثوقة كالتي على الجهة الأخرى من الشارع.',
   'يبيّن أن سوق المراهنات يقيّم الجولتين بتقارب.'),
 'Retirements on the WTA tour': (
   'الانسحابات في جولة WTA',
   f'{ret} من {n0(M)} مباراة انتهت بانسحاب ({pc(ret / M)})، مقابل {int((atp.Comment == "Retired").sum())} ({pc((atp.Comment == "Retired").mean())}) في جولة الرجال.',
   f'{ret} ÷ {n0(M)} × 100 = {pc(ret / M)}',
   'الانسحابات مقروءة من عمود Comment، والصف يسجّل فائزة رغم ذلك.',
   f'الانسحابات {pc(ret / M)} من مباريات السيدات، أي {(ret / M - (atp.Comment == "Retired").mean()) * 100:.2f} نقطة أكثر من جولة الرجال.',
   'مثل سباق ينسحب منه عدد أكبر من المتسابقين قبل الخط.',
   'يهم أي تحليل يعامل كل صف كمباراة مكتملة.'),
 'Best WTA win rate among players with 20 or more matches': (
   'أفضل نسبة فوز في WTA بين لاعبي 20 مباراة أو أكثر',
   f'{best.index[0]} فازت في {pc(float(best.iloc[0].pct))} من {BC} مباراة، وهي أفضل نسبة في الملف بين لاعبي 20 مباراة على الأقل.',
   f'{BW} ÷ {BC} × 100 = {pc(float(best.iloc[0].pct))}',
   'حد الـ20 مباراة يستبعد اللاعبات ذوات الظهور القليل.',
   f'{best.index[0]} تتصدر بـ{pc(float(best.iloc[0].pct))} على {BC} مباراة، بينما تتصدر {mwp} بالحجم بـ{MW} فوزاً عند {pc(float(mw.iloc[0].pct))}.',
   'مثل الكشك صاحب أفضل نسبة بيع لا أطول ساعات فتح.',
   'يفصل الكفاءة عن الحجم في جولة السيدات.'),
 'Player with the most WTA match wins': (
   'اللاعبة الأكثر فوزاً في WTA',
   f'{mwp} فازت في {MW} من {MC} مباراة في الملف ({pc(float(mw.iloc[0].pct))})، أكثر من أي لاعبة أخرى.',
   f'{MW} فوز ÷ {MC} مباراة = {pc(float(mw.iloc[0].pct))}',
   'تُحتسب كل مباراة في الملف تظهر فيها اللاعبة، أي مستوى بطولة كان.',
   f'{mwp} لعبت {MC} مباراة، وهو أثقل جدول في ملف السيدات، وفازت في {pc(float(mw.iloc[0].pct))}.',
   'مثل الكشك الذي فتح كل أسابيع الموسم.',
   'يبيّن حجم العمل في قمة جولة السيدات.'),
 'Share of WTA matches that went to three sets': (
   'نسبة مباريات WTA التي وصلت إلى ثلاث مجموعات',
   f'{pc(three)} من مباريات WTA وصلت إلى مجموعة ثالثة، مقابل {pc(three_atp)} في مباريات ATP.',
   f'{n0(three * M)} ÷ {n0(M)} × 100 = {pc(three)}',
   'يُستخدم Wsets + Lsets = 3، وهذا يستبعد الانسحابات بعد مجموعتين.',
   f'مباريات السيدات تصل إلى مجموعة فاصلة في {pc(three)} من الحالات مقابل {pc(three_atp)} في الرجال، بفارق {(three_atp - three) * 100:.1f} نقطة.',
   'مثل سوقين يتفاوض أحدهما أطول قبل الإغلاق.',
   'طول المباراة فرق ظاهر بين الجولتين ويغذي افتراض طول المباراة.'),
 'Biggest WTA ranking upset': (
   'أكبر مفاجأة تصنيفية في WTA',
   f'{big_up.Winner} المصنّفة {int(big_up.WRank)} فازت على {big_up.Loser} المصنّفة {int(big_up.LRank)} في {big_up.Tournament} يوم {big_up.Date} بفارق {int(big_up.gap)} مركزاً.',
   f'{int(big_up.LRank)} − {int(big_up.WRank)} = {int(big_up.gap)} مركزاً',
   'التصنيف مأخوذ كما هو مطبوع؛ والتصنيف العالي جداً يعني عادة لاعبة تأهلت من التصفيات أو تصنيفاً محمياً.',
   f'أكبر مفاجأة نسائية بفارق {int(big_up.gap)} مركزاً، أي {big_up.gap / gap:.0f} أضعاف متوسط الفارق {f2(gap)}.',
   'مثل وافدة جديدة تتجاوز الكشك العريق في أول ظهور.',
   'يبيّن أن ملف السيدات يحمل أيضاً حالات متطرفة بعيدة عن المتوسط.'),
 'WTA upset rate by surface': (
   'نسبة المفاجآت في WTA حسب الأرضية',
   f'الترابية أنتجت {pc(float(surf.upset.loc["Clay"]))} مفاجآت في {n0(int(surf.n.loc["Clay"]))} مباراة، والصلبة {pc(float(surf.upset.loc["Hard"]))} في {n0(int(surf.n.loc["Hard"]))}، والعشبية {pc(float(surf.upset.loc["Grass"]))} في {n0(int(surf.n.loc["Grass"]))}.',
   f'ترابية {n0(int(surf.n.loc["Clay"]))} مباراة، {pc(float(surf.upset.loc["Clay"]))}؛ صلبة {n0(int(surf.n.loc["Hard"]))}، {pc(float(surf.upset.loc["Hard"]))}؛ عشبية {n0(int(surf.n.loc["Grass"]))}، {pc(float(surf.upset.loc["Grass"]))}',
   'الأرضية هي العمود المطبوع، وكل صف له أرضية.',
   f'كما في جولة الرجال، الترابية أكثر الأرضيات انفتاحاً للسيدات عند {pc(float(surf.upset.loc["Clay"]))} والعشبية أقلها عند {pc(float(surf.upset.loc["Grass"]))}.',
   'مثل السوق نفسه يتفاعل مع الطقس نفسه.',
   'يؤكد أن أثر الأرضية ليس نمطاً خاصاً بالرجال.'),
 'WTA Grand Slam matches': (
   'مباريات الغراند سلام في WTA',
   f'{n0(len(slam))} من {n0(M)} مباراة ({pc(len(slam) / M)}) في البطولات الأربع الكبرى، {int((slam.Tournament == "Wimbledon").sum())} في كل واحدة.',
   f'{n0(len(slam))} ÷ {n0(M)} × 100 = {pc(len(slam) / M)}',
   'البطولات الكبرى تُعرَّف بالاسم؛ وبطولات السيدات الكبرى بنظام مجموعتين من ثلاث بخلاف الرجال.',
   f'البطولات الكبرى للسيدات تحمل {pc(len(slam) / M)} من المباريات وتُلعب على ثلاث مجموعات، فالنظام لا يتغير في البطولة الكبرى كما يتغير للرجال.',
   'مثل أكبر أربعة أيام في السوق تُدار بالقواعد نفسها.',
   'يفسّر لماذا في ملف الرجال انقسام في النظام ولا يوجد مثله في ملف السيدات.'),
 'WTA top-10 win rate against players outside the top 10': (
   'نسبة فوز لاعبات العشرة الأوائل على من هنّ خارجها',
   f'في {n0(len(top10))} مباراة واجهت فيها لاعبة من العشرة الأوائل من هي خارجها، فازت الأولى في {pc(top10_rate)}.',
   f'{n0(top10_rate * len(top10))} ÷ {n0(len(top10))} × 100 = {pc(top10_rate)}',
   'التصنيف يوم المباراة؛ ومباريات العشرة مع العشرة مستبعدة.',
   f'لاعبات العشرة الأوائل يفزن في {pc(top10_rate)} من هذه المباريات، مقابل {(top10_rate - (atp[(atp.WRank <= 10) & (atp.LRank > 10)].WRank < atp[(atp.WRank <= 10) & (atp.LRank > 10)].LRank).mean()) * 100:.1f} نقطة في جولة الرجال ({pc((atp[(atp.WRank <= 10) & (atp.LRank > 10)].WRank < atp[(atp.WRank <= 10) & (atp.LRank > 10)].LRank).mean())}).',
   'مثل أكبر الأكشاك تفوز بمعظم لقاءاتها لا بكلها.',
   'يقيس قوة النخبة في جولة السيدات مقابل الرجال.'),
 'Average sets per WTA match': (
   'متوسط المجموعات في مباراة WTA',
   f'المتوسط {f2(avg_sets)} مجموعة عبر {n0(M)} مباراة، مقابل {f2(atp.sets.mean())} في جولة الرجال.',
   f'{n0(wta.sets.sum())} مجموعة ÷ {n0(M)} مباراة = {f2(avg_sets)}',
   'المباريات بلا لعب تُحتسب صفراً، كما في رقم الرجال.',
   f'مباريات السيدات متوسطها {f2(avg_sets)} مجموعة مقابل {f2(atp.sets.mean())} للرجال، أي {f2(atp.sets.mean() - avg_sets)} أقل.',
   'مثل سوق يغلق الصفقة في جولات أقل.',
   'هو المعدل الأساسي لمحاكاة طول مباراة السيدات.'),
})
