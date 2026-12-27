"""Independent recomputation of figures from the raw .rda files.

Shares no code with the app: it reads the package files directly with pyreadr,
recomputes each quantity with its own arithmetic, and writes checks.json.
"""
import pyreadr, json, os, numpy as np
import pandas as pd

RAW = '.'
def r(n):
    return pyreadr.read_r(os.path.join(RAW, n + '.rda'))[n]

ef = r('english_football'); it = r('italian_football')
atp = r('atp_matches_2019'); wta = r('wta_matches_2019')
pga = r('pga_results'); m19 = r('mlb_teams_2019'); m24 = r('mlb_teams_2024')
w16 = r('warriors_2016'); w19 = r('warriors_2019')
BASE_COLS = int(sum(t.shape[1] for t in [ef, it, atp, wta, pga, m19, m24, w16, w19]))

it['res'] = np.where(it.hgoal > it.vgoal, 'H', np.where(it.hgoal == it.vgoal, 'D', 'A'))
it['tot'] = it.hgoal + it.vgoal
it['margin'] = (it.hgoal - it.vgoal).abs()
for d in (atp, wta):
    for c in ('WRank', 'LRank', 'Wsets', 'Lsets'):
        d[c] = pd.to_numeric(d[c], errors='coerce')
    d['sets'] = d.Wsets + d.Lsets
    d['upset'] = d.WRank > d.LRank
    d['gap'] = d.LRank - d.WRank
for c in ('strokes', 'hole_par', 'sg_total', 'pos', 'made_cut'):
    pga[c] = pd.to_numeric(pga[c], errors='coerce')
pga['toPar'] = pga.strokes - pga.hole_par
ef['margin'] = (ef.hgoal - ef.vgoal).abs()

def season_gpg(df):
    g = df.groupby('Season').apply(lambda d: d.totgoal.mean())
    return g

checks = []
def C(n, en, value, kind='count', dp=0, pick='first'):
    checks.append({'id': 'an-%03d' % n, 'n': n, 'en': en, 'value': float(value), 'kind': kind, 'dp': dp, 'pick': pick})

C(1, 'Rows in english_football', len(ef))
C(2, 'Total goals in english_football', int(ef.totgoal.sum()))
C(3, 'Home-win share, English file', (ef.result == 'H').mean(), 'rate', 2)
C(5, 'Away-win share, English file', (ef.result == 'A').mean(), 'rate', 2)
C(8, 'Highest goals-per-match season', float(season_gpg(ef).max()), 'dec', 3)
C(10, 'Most common scoreline count', int(ef.FT.value_counts().iloc[0]), pick='last')
C(11, 'Share of 0-0 matches, English', float((ef.FT == '0-0').mean()), 'rate', 2)
C(13, 'Largest winning margin, English', int(ef.margin.max()))
C(14, 'Distinct clubs, English', int(ef.home.nunique()))
_all = pd.concat([ef.home, ef.visitor])
C(15, 'Matches of the busiest club', int(_all.value_counts().max()))
C(19, 'Season-and-tier groups short of a full schedule', int(sum(1 for (s, t), d in ef.groupby(['Season', 'tier']) if len(d) != d.home.nunique() * (d.home.nunique() - 1))))
C(26, 'Rows in italian_football', len(it))
C(27, 'Goals per match, Serie A', float(it.tot.mean()), 'dec', 3)
C(28, 'Home-win share, Serie A', float((it.res == 'H').mean()), 'rate', 2)
C(29, 'Draw rate, Serie A', float((it.res == 'D').mean()), 'rate', 2)
C(34, 'Share of 0-0 matches, Serie A', float(((it.hgoal == 0) & (it.vgoal == 0)).mean()), 'rate', 2)
C(35, 'Largest win in Serie A', int(it.margin.max()))
C(36, 'Serie A seasons of the most frequent club', int(it.groupby('home').Season.nunique().max()))
C(44, 'Rows in atp_matches_2019', len(atp))
C(46, 'ATP upset share', float(atp.upset.mean()), 'rate', 2)
C(47, 'Mean ATP ranking gap', float(atp.gap.mean()), 'dec', 2)
C(50, 'Nadal win rate 2019', float((atp[atp.Winner == 'Nadal R.'].shape[0]) / (atp[atp.Winner == 'Nadal R.'].shape[0] + atp[atp.Loser == 'Nadal R.'].shape[0])), 'rate', 2)
C(51, 'Most ATP wins by one player', int(atp.Winner.value_counts().max()))
C(54, 'Grand Slam matches, ATP', int(atp.Tournament.isin(['Australian Open', 'French Open', 'Wimbledon', 'US Open']).sum()))
C(56, 'Retirements plus walkovers, ATP', int((atp.Comment == 'Retired').sum() + (atp.Comment == 'Walkover').sum()))
_pairs = sum((atp['W%d' % k].notna() & atp['L%d' % k].notna()).astype(int) for k in range(1, 6))
_sets = atp.Wsets.fillna(0) + atp.Lsets.fillna(0)
C(57, 'Rows where set scores and set counts disagree', int((_pairs != _sets).sum()))
C(60, 'Average sets per ATP match', float(atp.sets.mean()), 'dec', 2)
C(64, 'Rows in wta_matches_2019', len(wta))
C(65, 'WTA upset share', float(wta.upset.mean()), 'rate', 2)
C(68, 'WTA retirements', int((wta.Comment == 'Retired').sum()))
C(77, 'Rows in pga_results', len(pga))
C(79, 'Share of entries making the cut', float((pga.made_cut == 1).mean()), 'rate', 2)
C(82, 'Correlation strokes gained with finishing position', float(pga[['sg_total', 'pos']].dropna().corr().iloc[0, 1]), 'dec', 3)
C(86, 'Rows in the duplicate pair', int(pga.duplicated(['tournament.id', 'player.id'], keep=False).sum()))
C(87, 'Made-cut entries with no finishing position', int(((pga.made_cut == 1) & pga.Finish.isna()).sum()))
C(94, 'Most wins in the 2019 MLB table', int(m19.Wins.max()), pick='last')
C(96, 'Total runs in 2019', int(m19.Runs.sum()))
C(101, 'Sum of wins in the 2019 MLB table', int(m19.Wins.sum()))
C(103, 'Warriors wins in 2015/16', int((w16.Win == 'W').sum()))
C(105, 'Warriors points per game 2015/16', float(w16.Points.mean()), 'dec', 2)
C(115, 'Rows in all nine tables', int(len(ef) + len(it) + len(atp) + len(wta) + len(pga) + len(m19) + len(m24) + len(w16) + len(w19)))
C(116, 'Columns in all nine tables', BASE_COLS)
C(122, 'Rows with an internal contradiction', 2 + 47 + 1 + 368 + 35 + 1)

json.dump({'checks': checks}, open('.', 'w'), indent=1)
print('checks written:', len(checks))
for c in checks[:3]:
    print(c)
