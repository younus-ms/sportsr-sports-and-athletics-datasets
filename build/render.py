# -*- coding: utf-8 -*-
"""Renders dist/index.html from the payload, the CSS and the JS parts."""
import json, os, hashlib

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(BASE, 'build')
DIST = os.path.join(BASE, 'dist')

def read(p):
    with open(os.path.join(B, p), encoding='utf-8') as fh:
        return fh.read()

payload = json.load(open(os.path.join(B, 'payload.json'), encoding='utf-8'))
css = read('app.css')
js = '\n'.join(read('js%d.js' % i) for i in range(1, 7))

def ex(key):
    return '<div data-ex="%s"></div>' % key

NAV = [('overview', 'overview'), ('series', 'series'), ('comparison', 'comparison'),
       ('simulation', 'simulation'), ('analyses', 'analyses'), ('sources', 'sources'), ('method', 'method')]

def select(id_, opts):
    return '<select id="%s">%s</select>' % (id_, ''.join('<option value="%s">%s</option>' % (v, t) for v, t in opts))

html = []
A = html.append

A('<!DOCTYPE html>')
A('<html lang="ar" dir="rtl"><head><meta charset="utf-8">')
A('<meta name="viewport" content="width=device-width,initial-scale=1">')
A('<title>sportsR — تحليل بيانات الرياضة / sportsR data analysis</title>')
A('<style>%s</style></head><body>' % css)

# header
A('<header class="top"><div class="wrap">')
A('<div class="brandrow"><div class="brand"><span data-x="h1"></span><small data-x="sub"></small></div>')
A('<div class="controls">'
  '<button class="langbtn" data-lang="ar" type="button">العربية</button>'
  '<button class="langbtn" data-lang="en" type="button">English</button></div></div>')
A('<div class="chips">')
for k in ['n_datasets', 'n_analyses', 'n_sims', 'qualityN']:
    A('<span class="chip" id="chip-%s"></span>' % k)
A('<span class="chip mono">sportsR 0.1.0 · GPL-3</span>')
A('</div></div></header>')

# nav
A('<nav class="tabs"><div class="wrap">')
for k, _ in NAV:
    A('<button type="button" data-go="%s" data-t="%s"></button>' % (k, k))
A('</div></nav><main><div class="wrap">')

# ---------------- overview ----------------
A('<section class="screen on" id="scr-overview">')
A('<h2 data-x="ov_h"></h2><p class="lead" data-x="overview_lead"></p>')
A('<div class="notice"><b data-x="overview_notice_title"></b><br><span data-x="overview_notice"></span></div>')
A('<div class="grid g4" id="ov-kpis" style="margin:14px 0"></div>')
A('<p class="small" data-x="kpi_note"></p>')
A('<div class="card"><h3 data-x="ov_rows_t"></h3><div class="chart" id="ov-rows"></div>%s</div>' % ex('chart_rows'))
A('<div class="card"><h3 data-x="ov_time_t"></h3><div class="chart" id="ov-time"></div>%s</div>' % ex('chart_time'))
A('<h3 data-x="ov_ds_t"></h3><div class="grid g2" id="ov-datasets"></div>')
A('<div class="card"><h3 data-x="ov_q_t"></h3><p class="small" data-x="quality_intro"></p>')
A('<div class="tblwrap"><table><thead><tr><th>#</th><th data-t="sev"></th><th data-t="dset"></th><th data-t="problem"></th>'
  '<th class="num" data-t="affected"></th><th data-t="handling"></th></tr></thead><tbody id="ov-quality"></tbody></table></div>')
A(ex('quality_table') + '</div>')
A(ex('screen_overview') + '</section>')

# ---------------- series ----------------
A('<section class="screen" id="scr-series">')
A('<h2 data-x="series_h"></h2><p class="lead" data-x="series_lead"></p>')
A('<div class="card"><h3 data-x="series_c1"></h3>')
A('<div class="filters"><div class="field"><label data-x="lbl_ds"></label>')
A(select('series-ds', [('ef', 'England'), ('it', 'Italy'), ('atp', 'ATP 2019'), ('wta', 'WTA 2019'), ('nba', 'Warriors'), ('pga', 'PGA 2022')]))
A('</div><div class="field"><label data-x="lbl_metric"></label>')
A(select('series-metric', [('gpg', 'Goals per match'), ('hw', 'Home-win share')]))
A('</div></div><div class="chart" id="chart-main"></div>%s' % ex('chart_series_main'))
A('<p class="small" data-x="series_ctrl"></p>' + ex('series_ctrl') + '</div>')
for cid, key, hk in [('chart-decades', 'series_c2', 'chart_decades'), ('chart-months', 'series_c3', 'chart_months'),
                      ('chart-tiers', 'series_c4', 'chart_tiers'), ('chart-nba2', 'series_c5', 'chart_nba'),
                      ('chart-pga2', 'series_c6', 'chart_pga')]:
    A('<div class="card"><h3 data-x="%s"></h3><div class="chart" id="%s"></div>%s</div>' % (key, cid, ex(hk)))
A(ex('screen_series') + '</section>')

# ---------------- comparison ----------------
A('<section class="screen" id="scr-comparison">')
A('<h2 data-x="cmp_h"></h2><p class="lead" data-x="comparison_lead"></p>')
for cid, key, hk in [('cmp-gpg', 'cmp1', 'chart_decades'), ('cmp-hw', 'cmp2', 'chart_decades'),
                     ('cmp-tennis', 'cmp3', 'screen_comparison'), ('cmp-mlb', 'cmp4', 'cmp_mlb'),
                     ('cmp-nba', 'cmp5', 'chart_nba'), ('cmp-tier', 'cmp6', 'chart_tiers')]:
    A('<div class="card"><h3 data-x="%s"></h3><div class="chart" id="%s"></div>%s</div>' % (key, cid, ex(hk)))
A('<div class="card"><h3 data-x="cmp_table"></h3><div class="tblwrap"><table><thead><tr><th></th>'
  '<th class="num">England</th><th class="num">Italy</th></tr></thead><tbody id="cmp-table"></tbody></table></div></div>')
A(ex('screen_comparison') + '</section>')

# ---------------- simulation ----------------
A('<section class="screen" id="scr-simulation">')
A('<h2 data-x="sim_h"></h2><p class="lead" data-x="sim_lead"></p><p class="small" data-x="sim_note"></p>')
SIMS = [
 ('sim1_t', 'tennis', [('t-field', 'fldField', '<option>16</option><option selected>32</option><option>64</option>'),
                       ('t-sims', 'fldDraws', '<option>500</option><option selected>2000</option><option>5000</option>')], 'btn-run-tennis', 't-out'),
 ('sim2_t', 'football', [('f-seasons', 'fldSeasons', '<option>100</option><option selected>500</option><option>1000</option>'),
                         ('f-spread', 'fldSpread', '<input type="number" id="f-spread" value="0.35" min="0" max="1" step="0.05">'),
                         ('f-target', 'fldTarget', '<input type="number" id="f-target" value="90" min="40" max="120" step="1">')], 'btn-run-foot', 'f-out'),
 ('sim3_t', 'nba', [('n-3p', 'fld3p', '<input type="number" id="n-3p" value="0.38" min="0.15" max="0.5" step="0.01">'),
                    ('n-3pa', 'fld3pa', '<input type="number" id="n-3pa" value="34" min="10" max="60" step="1">'),
                    ('n-target', 'fldTarget', '<input type="number" id="n-target" value="120" min="90" max="140" step="1">')], 'btn-run-nba', 'n-out'),
 ('sim4_t', 'pga', [('p-field', 'fldField', '<input type="number" id="p-field" value="120" min="60" max="160" step="1">'),
                    ('p-cut', 'fldCut', '<input type="number" id="p-cut" value="65" min="30" max="90" step="1">'),
                    ('p-target', 'fldScore', '<input type="number" id="p-target" value="-2" min="-15" max="15" step="1">'),
                    ('p-prob', 'fldProb', '<input type="number" id="p-prob" value="0.9" min="0.5" max="0.99" step="0.01">')], 'btn-run-pga', 'p-out'),
]
for title_key, _, fields, btn, out in SIMS:
    A('<div class="card"><h3 data-x="%s"></h3><div class="filters">' % title_key)
    for fid, label, control in fields:
        if control.startswith('<option'):
            A('<div class="field"><label data-t="%s"></label><select id="%s">%s</select></div>' % (label, fid, control))
        else:
            A('<div class="field"><label data-t="%s"></label>%s</div>' % (label, control))
    A('<button class="primary" id="%s" type="button" data-t="run"></button></div>' % btn)
    A('<div id="%s"></div>%s</div>' % (out, ex('screen_simulation')))
A('</section>')

# ---------------- analyses ----------------
A('<section class="screen" id="scr-analyses">')
A('<h2 data-x="an_h"></h2><p class="lead" data-x="analyses_lead"></p>')
A('<div class="card"><div class="filters"><div class="field"><label data-t="filterSec"></label><select id="an-sec">')
A('</select></div><div class="field"><label data-t="search"></label>')
A('<input type="search" id="an-q" placeholder="…" style="min-width:240px"></div>')
A('<div class="field"><label>&nbsp;</label><span class="badge"><b id="an-count">0</b> / %d</span></div></div>' % len(payload['analyses']))
A(ex('an_filters') + '</div>')
A('<div id="an-list"></div>')
A(ex('screen_analyses') + '</section>')

# ---------------- sources ----------------
A('<section class="screen" id="scr-sources">')
A('<h2 data-x="src_h"></h2><p class="lead" data-x="sources_lead"></p>')
A('<div class="notice info"><b data-x="country_t"></b><br><span data-x="country_body"></span></div>')
A('<div class="card"><h3 data-x="licence_t"></h3><div id="src-licence"></div>%s</div>' % ex('screen_sources'))
A('<div class="card"><h3 data-x="cite_t"></h3><p class="mono" id="src-cite"></p></div>')
A('<div class="card"><h3 data-x="urls_t"></h3><div class="tblwrap"><table><tbody id="src-urls"></tbody></table></div></div>')
A('<div class="card"><h3 data-x="prov_t"></h3><div class="tblwrap"><table><thead><tr><th>Table</th><th>Provenance</th></tr></thead><tbody id="src-prov"></tbody></table></div></div>')
A('<div class="card"><h3 data-x="md5_t"></h3><div class="tblwrap"><table><tbody id="src-md5"></tbody></table></div></div>')
A('<div class="card"><h3 data-x="meta_t"></h3><div class="tblwrap"><table><tbody id="src-meta"></tbody></table></div></div>')
A('</section>')

# ---------------- method ----------------
A('<section class="screen" id="scr-method">')
A('<h2 data-x="meth_h"></h2><p class="lead" data-x="method_lead"></p>')
A('<div class="card"><h3 data-x="pipe_t"></h3><ul class="tight" data-x="pipe_steps"></ul></div>')
A('<div class="card"><h3 data-x="def_t"></h3><ul class="tight" data-x="defs"></ul></div>')
A('<div class="card"><h3 data-x="verify_t"></h3><p class="small" data-x="verify_intro"></p>')
A('<div class="tblwrap"><table><thead><tr><th>#</th><th>Check</th><th class="num" data-t="expected"></th>'
  '<th class="num" data-t="printed"></th><th data-t="status"></th></tr></thead><tbody id="meth-verify"></tbody></table></div></div>')
A('<div class="card"><h3 data-x="selftest_t"></h3><p class="mono" id="meth-selftest"></p>')
A('<p class="small"><b data-x="sha_t"></b> <span class="mono" id="meth-sha"></span></p></div>')
A('<div class="card"><h3 data-x="limits_t"></h3><ul class="tight" data-x="limits"></ul></div>')
A('<div class="card"><h3 data-x="howto_t"></h3><p data-x="howto"></p></div>')
A(ex('screen_method') + '</section>')

A('</div></main>')
A('<footer><div class="wrap"><span data-x="foot"></span></div></footer>')

# payload + script
A('<script id="app-data" type="application/json">__PAYLOAD__</script>')
A('<script>__JS__</script>')
A('</body></html>')


# shell strings that are not in the payload text yet
EXTRA = {
 'en': {
  'h1': 'sportsR — sports and athletics datasets, analysed',
  'sub': 'Nine tables from one CRAN package · offline, bilingual, every number recomputed',
  'ov_h': 'What the collection holds',
  'ov_rows_t': 'Rows per table',
  'ov_time_t': 'What each table covers in time',
  'ov_ds_t': 'The nine tables',
  'ov_q_t': 'Data problems and how they are handled',
  'series_h': 'Series over time',
  'cmp_h': 'Comparisons',
  'sim_h': 'Simulations',
  'an_h': 'Numbered analyses',
  'src_h': 'Sources, licence and provenance',
  'meth_h': 'Method and verification',
  'lbl_ds': 'Dataset',
  'lbl_metric': 'Measure',
  'foot': 'Built from the CRAN source package sportsR 0.1.0 (GPL-3). Data as published; no value corrected or invented. This file makes no network calls.'
 },
 'ar': {
  'h1': 'sportsR — بيانات الرياضة والألعاب، محلَّلة',
  'sub': 'تسع بيانات من حزمة CRAN واحدة · دون إنترنت، بلغتين، وكل رقم معاد حسابه',
  'ov_h': 'ما تحتويه المجموعة',
  'ov_rows_t': 'الصفوف في كل جدول',
  'ov_time_t': 'ما يغطيه كل جدول زمنياً',
  'ov_ds_t': 'الجداول التسعة',
  'ov_q_t': 'مشاكل البيانات وكيفية معالجتها',
  'series_h': 'السلاسل الزمنية',
  'cmp_h': 'المقارنات',
  'sim_h': 'المحاكاة',
  'an_h': 'تحليلات مرقّمة',
  'src_h': 'المصادر والرخصة ومصدر البيانات',
  'meth_h': 'المنهج والتحقق',
  'lbl_ds': 'البيانات',
  'lbl_metric': 'المؤشر',
  'foot': 'بُني من حزمة المصدر sportsR 0.1.0 على CRAN (GPL-3). البيانات كما نُشرت؛ لم يُصحح أو يُخترع أي رقم. هذا الملف لا يجري أي اتصال بالشبكة.'
 }
}
for lang in ('en', 'ar'):
    payload['text'][lang].update(EXTRA[lang])

out = '\n'.join(html)
out = out.replace('__JS__', js).replace('__PAYLOAD__', json.dumps(payload, ensure_ascii=False).replace('</', '<\\/'))
with open(os.path.join(DIST, 'index.html'), 'w', encoding='utf-8') as fh:
    fh.write(out)
print('index.html', len(out.encode('utf-8')), 'bytes')
