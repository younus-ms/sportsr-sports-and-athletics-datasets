"""Loads the sportsR tables from the extracted CSVs and holds shared helpers."""
import pandas as pd, numpy as np, json, hashlib, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'dist', 'data')
RAW = os.path.join(BASE, 'raw', 'sportsR')

def load(n):
    return pd.read_csv(os.path.join(DATA, n + '.csv'), low_memory=False)

ef = load('english_football')
it = load('italian_football')
atp = load('atp_matches_2019')
wta = load('wta_matches_2019')
pga = load('pga_results')
m19 = load('mlb_teams_2019')
m24 = load('mlb_teams_2024')
w16 = load('warriors_2016')
w19 = load('warriors_2019')

# ---------- derived columns ----------
ef['decade'] = (ef['Season'] // 10 * 10).astype(int)
ef['margin'] = (ef['hgoal'] - ef['vgoal']).abs()
it['res'] = np.where(it['hgoal'] > it['vgoal'], 'H', np.where(it['hgoal'] == it['vgoal'], 'D', 'A'))
it['decade'] = (it['Season'] // 10 * 10).astype(int)
it['totgoal'] = it['hgoal'] + it['vgoal']
it['margin'] = (it['hgoal'] - it['vgoal']).abs()
for d in (atp, wta):
    d['dt'] = pd.to_datetime(d['Date'], format='%d/%m/%Y')
    d['upset'] = d['WRank'] > d['LRank']
    d['sets'] = d['Wsets'] + d['Lsets']
    d['gap'] = d['LRank'] - d['WRank']
pga['dt'] = pd.to_datetime(pga['date'], format='%m/%d/%y')
pga['toPar'] = pga['strokes'] - pga['hole_par']
for d in (w16, w19):
    d['dt'] = pd.to_datetime(d['Date'], format='%m/%d/%Y')
    d['margin'] = d['Points'] - d['OppPoints']

# ---------- formatting ----------
def n0(x):
    return f"{round(float(x)):,}"

def f1(x):
    return f"{float(x):,.1f}"

def f2(x):
    return f"{float(x):,.2f}"

def f3(x):
    return f"{float(x):,.3f}"

def pc(x, dp=2):
    return f"{float(x)*100:,.{dp}f}%"

def ar_num(s):
    """Arabic text keeps Western digits for consistency with the printed figures."""
    return s

def md5(path):
    h = hashlib.md5()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def season_label(s):
    """1888 -> 1888/89"""
    s = int(s)
    return f"{s}/{str(s + 1)[-2:]}"
