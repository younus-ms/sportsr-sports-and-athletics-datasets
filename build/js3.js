/* part 3: overview and series screens */
function kpi(v, l) { return '<div class="kpi"><div class="v">' + v + '</div><div class="l">' + esc(l) + '</div></div>'; }

function renderOverview() {
  var m = DATA.meta, host = document.getElementById('ov-kpis');
  host.innerHTML = [
    kpi(fmt(m.n_datasets), tr('datasets')), kpi(fmt(m.n_analyses), tr('analysesN')),
    kpi(fmt(m.rows), tr('rows')), kpi(fmt(m.cols), tr('cols')),
    kpi(fmt(m.n_quality), tr('qualityN')), kpi(fmt(m.n_sims), tr('sims'))
  ].join('');

  /* rows per dataset */
  var ds = DATA.datasets.slice().sort(function (a, b) { return b.rows - a.rows; });
  barChart(document.getElementById('ov-rows'), {
    labels: ds.map(function (d) { return LANG === 'ar' ? d.key : d.key; }),
    values: ds.map(function (d) { return d.rows; }),
    rotate: true, height: 240, color: '#1f6f8b', yFmt: function (v) { return fmt(v); }
  });

  /* coverage timeline */
  var tl = document.getElementById('ov-time');
  tl.innerHTML = '';
  var w = 720, h = 250, m2 = { t: 8, r: 16, b: 26, l: 150 };
  var svg = chartFrame(tl, w, h);
  var minY = 1888, maxY = 2022;
  function xOf(y) { return m2.l + (w - m2.l - m2.r) * (y - minY) / (maxY - minY); }
  niceTicks(minY, maxY, 8).forEach(function (y) {
    svg.appendChild(sEl('line', { x1: xOf(y), x2: xOf(y), y1: m2.t, y2: h - m2.b, class: 'gridline' }));
    var tx = sEl('text', { x: xOf(y), y: h - m2.b + 14, 'text-anchor': 'middle' }); tx.textContent = y; svg.appendChild(tx);
  });
  var rows = [
    ['english_football', 1888, 2022], ['italian_football', 1929, 2022],
    ['atp_matches_2019', 2018.9, 2019.9], ['wta_matches_2019', 2018.9, 2019.85],
    ['pga_results', 2021.7, 2022.45], ['mlb_teams_2019', 2019, 2019], ['mlb_teams_2024', 2024, 2024],
    ['warriors_2016', 2015.8, 2016.3], ['warriors_2019', 2018.8, 2019.3]
  ];
  rows.forEach(function (r, i) {
    var y = m2.t + 14 + i * 24;
    var bar = sEl('rect', { x: xOf(r[1]), y: y, width: Math.max(3, xOf(r[2]) - xOf(r[1])), height: 13, fill: i < 2 ? '#0d3b66' : '#1f6f8b', rx: 2 });
    var ti = sEl('title', {}); ti.textContent = r[0] + ' ' + r[1] + '–' + r[2]; bar.appendChild(ti);
    svg.appendChild(bar);
    var tx = sEl('text', { x: m2.l - 8, y: y + 11, 'text-anchor': 'end' }); tx.textContent = r[0]; svg.appendChild(tx);
  });

  /* dataset cards */
  var box = document.getElementById('ov-datasets');
  box.innerHTML = DATA.datasets.map(function (d) {
    var nm = LANG === 'ar' ? d.name_ar : d.name_en;
    var what = LANG === 'ar' ? d.what_ar : d.what_en;
    var cov = LANG === 'ar' ? d.cov_ar : d.cov_en;
    var prov = LANG === 'ar' ? d.prov_ar : d.prov_en;
    var cty = LANG === 'ar' ? d.country_ar : d.country_en;
    return '<div class="card"><h4 style="margin-top:0">' + esc(nm) + '</h4>' +
      '<div class="small mono">' + esc(d.file) + ' · ' + fmt(d.rows) + ' ' + tr('rows') + ' · ' + fmt(d.cols) + ' ' + tr('cols') + '</div>' +
      '<p style="margin:8px 0 6px">' + esc(what) + '</p>' +
      '<div class="small"><b>' + esc(tr('coverage')) + ':</b> ' + esc(cov) + '</div>' +
      '<div class="small"><b>' + esc(tr('provenance')) + ':</b> ' + esc(prov) + '</div>' +
      '<div class="small"><b>' + esc(tr('country')) + ':</b> ' + esc(cty) + '</div>' +
      exBlock('ds_' + d.key) + '</div>';
  }).join('');

  /* quality table */
  var q = document.getElementById('ov-quality');
  q.innerHTML = DATA.quality.map(function (x) {
    var t2 = x[LANG] || x.en;
    var cls = x.sev === 'error' ? 'err' : (x.sev === 'gap' ? 'gap' : 'inc');
    var sev = x.sev === 'error' ? tr('err') : (x.sev === 'gap' ? tr('gap') : tr('inc'));
    return '<tr><td class="mono">' + x.id + '</td><td><span class="badge ' + cls + '">' + esc(sev) + '</span></td>' +
      '<td class="mono">' + esc(x.ds) + '</td><td><b>' + esc(t2[0]) + '</b><br>' + esc(t2[1]) + '</td>' +
      '<td class="num">' + fmt(x.rows) + '</td><td>' + esc(LANG === 'ar' ? x.har : x.hen) + '</td></tr>';
  }).join('');
}

function renderSeries() {
  var S = DATA.series;
  var main = document.getElementById('series-ds').value;
  var metric = document.getElementById('series-metric').value;
  var msel = document.getElementById('series-metric');
  msel.parentNode.style.display = (main === 'ef' || main === 'it') ? '' : 'none';
  var host = document.getElementById('chart-main');
  var label = function (v) { return v; };
  if (main === 'ef' || main === 'it') {
    var d = main === 'ef' ? S.ef_gpg : S.it_gpg;
    var hw = main === 'ef' ? S.ef_hw : S.it_hw;
    if (metric === 'gpg') {
      lineChart(host, { x: d.x, series: [{ y: d.y, color: '#c1121f', label: (LANG === 'ar' ? 'أهداف لكل مباراة' : 'Goals per match') }], yFmt: function (v) { return fmt(v, 2); }, xFmt: function (v) { return v; } });
    } else {
      lineChart(host, { x: hw.x, series: [{ y: hw.y, color: '#1f6f8b', label: (LANG === 'ar' ? 'نسبة فوز الأرض' : 'Home-win share') }], yFmt: function (v) { return pct(v, 0); }, xFmt: function (v) { return v; } });
    }
  } else if (main === 'atp' || main === 'wta') {
    var mm = main === 'atp' ? S.atp_month : S.wta_month;
    barChart(host, { labels: mm.x.map(function (v) { return v; }), values: mm.y, color: '#1f6f8b', height: 250, showValues: true, yFmt: function (v) { return fmt(v); } });
  } else if (main === 'nba') {
    lineChart(host, {
      x: S.nba.g, series: [
        { y: S.nba.pts16, color: '#c1121f', label: (LANG === 'ar' ? 'نقاط 2016' : 'Points 2016') },
        { y: S.nba.opp16, color: '#1f6f8b', label: (LANG === 'ar' ? 'نقاط الخصم 2016' : 'Opponent 2016') },
        { y: S.nba.pts19, color: '#e08e0b', label: (LANG === 'ar' ? 'نقاط 2019' : 'Points 2019') },
        { y: S.nba.opp19, color: '#2a7f62', label: (LANG === 'ar' ? 'نقاط الخصم 2019' : 'Opponent 2019') }
      ], yFmt: function (v) { return fmt(v); }, xFmt: function (v) { return v; }
    });
  } else {
    barChart(host, { labels: S.pga_ev.labels, values: S.pga_ev.toPar, rotate: true, height: 280, color: '#0d3b66', yFmt: function (v) { return fmt(v, 1); } });
  }

  /* fixed context charts */
  groupedBars(document.getElementById('chart-decades'), {
    labels: S.it_dec.x.map(function (v) { return v + 's'; }),
    series: [
      { values: S.it_dec.x.map(function (y) { return S.ef_dec.x.indexOf(y) >= 0 ? S.ef_dec.gpg[S.ef_dec.x.indexOf(y)] : null; }), color: '#0d3b66', label: (LANG === 'ar' ? 'إنجلترا' : 'England') },
      { values: S.it_dec.gpg, color: '#c1121f', label: (LANG === 'ar' ? 'إيطاليا' : 'Italy') }
    ], yFmt: function (v) { return fmt(v, 1); }
  });
  groupedBars(document.getElementById('chart-months'), {
    labels: S.atp_month.x.map(function (v) { return v; }),
    series: [
      { values: S.atp_month.y, color: '#0d3b66', label: 'ATP' },
      { values: S.wta_month.y, color: '#c1121f', label: 'WTA' }
    ], yFmt: function (v) { return fmt(v); }
  });
  barChart(document.getElementById('chart-tiers'), {
    labels: S.tier.labels.map(function (v) { return (LANG === 'ar' ? 'الدرجة ' : 'Tier ') + v; }),
    values: S.tier.gpg, color: '#2a7f62', height: 220, showValues: true, yFmt: function (v) { return fmt(v, 2); }
  });
  groupedBars(document.getElementById('chart-nba2'), {
    labels: DATA.comparison.nba.labels, series: [
      { values: DATA.comparison.nba.y2016, color: '#1f6f8b', label: '2015/16' },
      { values: DATA.comparison.nba.y2019, color: '#e08e0b', label: '2018/19' }
    ], rotate: true, yFmt: function (v) { return fmt(v, 1); }
  });
  barChart(document.getElementById('chart-pga2'), {
    labels: DATA.series.pga_sg.labels, values: DATA.series.pga_sg.values, color: '#0d3b66',
    height: 220, showValues: true, yFmt: function (v) { return fmt(v, 3); }
  });
}
