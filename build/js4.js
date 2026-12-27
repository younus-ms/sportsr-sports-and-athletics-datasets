/* part 4: comparison screen */
function renderComparison() {
  var C = DATA.comparison;
  groupedBars(document.getElementById('cmp-gpg'), {
    labels: C.decades.x.map(function (v) { return v + 's'; }),
    series: [
      { values: C.decades.ef_gpg, color: '#0d3b66', label: (LANG === 'ar' ? 'إنجلترا' : 'England') },
      { values: C.decades.it_gpg, color: '#c1121f', label: (LANG === 'ar' ? 'إيطاليا' : 'Italy') }
    ], yFmt: function (v) { return fmt(v, 2); }
  });
  groupedBars(document.getElementById('cmp-hw'), {
    labels: C.decades.x.map(function (v) { return v + 's'; }),
    series: [
      { values: C.decades.ef_hw, color: '#0d3b66', label: (LANG === 'ar' ? 'إنجلترا' : 'England') },
      { values: C.decades.it_hw, color: '#c1121f', label: (LANG === 'ar' ? 'إيطاليا' : 'Italy') }
    ], yFmt: function (v) { return pct(v, 0); }
  });
  groupedBars(document.getElementById('cmp-tennis'), {
    labels: C.tennis.labels.slice(0, 4), series: [
      { values: C.tennis.atp.slice(0, 4), color: '#0d3b66', label: 'ATP' },
      { values: C.tennis.wta.slice(0, 4), color: '#c1121f', label: 'WTA' }
    ], rotate: true, yFmt: function (v) { return pct(v, 0); }
  });
  var mlbChg = C.mlb.labels.map(function (l, i) { return C.mlb.y2019[i] ? (C.mlb.y2024[i] / C.mlb.y2019[i] - 1) : null; });
  barChart(document.getElementById('cmp-mlb'), {
    labels: C.mlb.labels, values: mlbChg, color: '#b26a00', height: 240, showValues: true,
    yFmt: function (v) { return pct(v, 1); }
  });
  groupedBars(document.getElementById('cmp-nba'), {
    labels: C.nba.labels, series: [
      { values: C.nba.y2016, color: '#1f6f8b', label: '2015/16' },
      { values: C.nba.y2019, color: '#e08e0b', label: '2018/19' }
    ], rotate: true, yFmt: function (v) { return fmt(v, 1); }
  });
  barChart(document.getElementById('cmp-tier'), {
    labels: DATA.series.tier.labels.map(function (v) { return (LANG === 'ar' ? 'الدرجة ' : 'Tier ') + v; }),
    values: DATA.series.tier.hw, color: '#2a7f62', height: 220, showValues: true,
    yFmt: function (v) { return pct(v, 1); }
  });

  var rows = [
    [(LANG === 'ar' ? 'المباريات' : 'Matches'), fmt(DATA.datasets[0].rows), fmt(DATA.datasets[1].rows)],
    [(LANG === 'ar' ? 'الأهداف لكل مباراة' : 'Goals per match'), fmt(DATA.series.ef_gpg.y.reduce(function (a, b) { return a + b; }, 0) / DATA.series.ef_gpg.y.length, 3), fmt(DATA.series.it_gpg.y.reduce(function (a, b) { return a + b; }, 0) / DATA.series.it_gpg.y.length, 3)],
    [(LANG === 'ar' ? 'نسبة فوز الأرض (عقد 2010)' : 'Home-win share (2010s)'), pct(DATA.series.ef_dec.hw[DATA.series.ef_dec.x.indexOf(2010)], 1), pct(DATA.series.it_dec.hw[DATA.series.it_dec.x.indexOf(2010)], 1)],
    [(LANG === 'ar' ? 'نسبة التعادل (عقد 2010)' : 'Draw rate (2010s)'), pct(DATA.series.ef_dec.dr[DATA.series.ef_dec.x.indexOf(2010)], 1), pct(DATA.series.it_dec.dr[DATA.series.it_dec.x.indexOf(2010)], 1)]
  ];
  document.getElementById('cmp-table').innerHTML = rows.map(function (r) {
    return '<tr><td>' + esc(r[0]) + '</td><td class="num">' + r[1] + '</td><td class="num">' + r[2] + '</td></tr>';
  }).join('');
}
