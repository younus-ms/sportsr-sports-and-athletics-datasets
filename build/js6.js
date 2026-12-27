/* part 6: analyses, sources, method, init */
function analysisCard(r) {
  var x = r[LANG] || r.en;
  var dsname = r.ds;
  var src = (LANG === 'ar')
    ? 'من ملف ' + dsname + ' في حزمة sportsR 0.1.0؛ الصفوف المستخدمة مذكورة في التفصيل أعلاه.'
    : 'From the ' + dsname + ' table in sportsR 0.1.0; the rows used are named in the figures line above.';
  var ex = '<details class="ex"><summary>' + esc(tr('explain')) + '</summary><div class="body">' +
    '<div><b>' + esc(tr('measure')) + ':</b> ' + esc(x.t) + '</div>' +
    '<div><b>' + esc(tr('analogy')) + ':</b> ' + esc(x.m) + '</div>' +
    '<div><b>' + esc(tr('where')) + ':</b> ' + esc(src) + '</div>' +
    '<div><b>' + esc(tr('why')) + ':</b> ' + esc(x.w) + '</div></div></details>';
  return '<div class="analysis" data-sec="' + r.sec + '" data-id="' + r.id + '">' +
    '<div class="head"><span class="n">' + r.n + '</span><p class="t">' + esc(x.t) + '</p>' +
    '<div class="fig" id="fig-' + r.id + '">' + esc(r.value) + '<small>' + esc(r.ds) + '</small></div></div>' +
    '<dl>' +
    '<dt>' + esc(tr('detail')) + '</dt><dd>' + esc(x.d) + '</dd>' +
    '<dt>' + esc(tr('assumption')) + '</dt><dd>' + esc(x.a) + '</dd>' +
    '<dt>' + esc(tr('conclusion')) + '</dt><dd>' + esc(x.c) + '</dd>' +
    '</dl>' +
    '<div class="formula" dir="auto">' + esc(x.f) + '</div>' + ex + '</div>';
}
function buildSectionSelect() {
  var sel = document.getElementById('an-sec');
  var cur = sel.value || 'all';
  var html = '<option value="all">' + esc(tr('all')) + '</option>';
  DATA.sections.forEach(function (s) {
    html += '<option value="' + s.k + '">' + s.k + ' — ' + esc(LANG === 'ar' ? s.ar : s.en) + '</option>';
  });
  sel.innerHTML = html;
  sel.value = cur;
}
function renderAnalyses() {
  buildSectionSelect();
  var sec = document.getElementById('an-sec').value;
  var q = document.getElementById('an-q').value.trim().toLowerCase();
  var host = document.getElementById('an-list');
  var out = '', count = 0;
  DATA.sections.forEach(function (s) {
    var items = DATA.analyses.filter(function (r) {
      if (r.sec !== s.k) return false;
      if (sec !== 'all' && r.sec !== sec) return false;
      if (!q) return true;
      var x = r[LANG] || r.en;
      return (x.t + ' ' + x.d + ' ' + x.c + ' ' + r.value).toLowerCase().indexOf(q) >= 0;
    });
    if (!items.length) return;
    count += items.length;
    out += '<div class="sectionhead"><span class="k">' + s.k + '</span><h3>' + esc(LANG === 'ar' ? s.ar : s.en) + '</h3>' +
      '<span class="c">' + fmt(items.length) + ' ' + esc(tr('analysesN')) + ' · ' + esc(s.ds) + '</span></div>';
    out += items.map(analysisCard).join('');
  });
  host.innerHTML = out || '<div class="card">' + esc(tr('none')) + '</div>';
  document.getElementById('an-count').textContent = fmt(count);
}
function renderSources() {
  var S = DATA.sources;
  document.getElementById('src-licence').innerHTML =
    '<div class="formula" style="white-space:pre-wrap">' + esc(S.licence_text) + '</div>' +
    '<p class="small" style="margin-top:8px">' + esc(S.licence_note) + '</p>';
  document.getElementById('src-cite').textContent = S.citation;
  document.getElementById('src-urls').innerHTML = S.urls.map(function (u) {
    return '<tr><td>' + esc(u[0]) + '</td><td class="mono"><a href="' + esc(u[1]) + '" target="_blank" rel="noopener">' + esc(u[1]) + '</a></td></tr>';
  }).join('');
  document.getElementById('src-prov').innerHTML = DATA.datasets.map(function (d) {
    return '<tr><td class="mono">' + esc(d.key) + '</td><td>' + esc(LANG === 'ar' ? d.prov_ar : d.prov_en) + '</td></tr>';
  }).join('');
  document.getElementById('src-md5').innerHTML = Object.keys(S.md5).map(function (k) {
    return '<tr><td class="mono">data/' + esc(k) + '.rda</td><td class="mono">' + esc(S.md5[k]) + '</td></tr>';
  }).join('') + '<tr><td class="mono">sportsR_0.1.0.tar.gz</td><td class="mono">' + esc(S.tarball_md5) + '</td></tr>';
  document.getElementById('src-meta').innerHTML =
    [['package', S.package], ['published', S.published], ['maintainer', S.maintainer], ['licence', S.licence], ['DOI', S.doi], ['fetched', S.fetched]]
      .map(function (r) { return '<tr><td>' + esc(r[0]) + '</td><td class="mono">' + esc(r[1]) + '</td></tr>'; }).join('');
}
function renderMethod() {
  var V = DATA.verify || { checks: [], selftest: null, sha: null };
  var rows = (V.checks || []).map(function (c) {
    return '<tr><td class="mono">' + esc(c.id) + '</td><td>' + esc(c.en) + '</td><td class="num">' + esc(c.expected) + '</td><td class="num">' + esc(c.printed) + '</td><td>' +
      (c.pass ? '<span class="badge ok">' + esc(tr('pass')) + '</span>' : '<span class="badge err">' + esc(tr('fail')) + '</span>') + '</td></tr>';
  }).join('');
  document.getElementById('meth-verify').innerHTML = rows || '<tr><td colspan="5">—</td></tr>';
  document.getElementById('meth-selftest').textContent = V.selftest || '—';
  document.getElementById('meth-sha').textContent = V.sha || '—';
}
function renderAll() {
  renderOverview();
  renderSeries();
  renderComparison();
  renderSim();
  renderAnalyses();
  renderSources();
  renderMethod();
}
function init() {
  document.querySelectorAll('nav.tabs button').forEach(function (b) {
    b.addEventListener('click', function () { go(b.getAttribute('data-go')); });
  });
  document.querySelectorAll('.langbtn').forEach(function (b) {
    b.addEventListener('click', function () { applyLang(b.getAttribute('data-lang')); });
  });
  document.getElementById('series-ds').addEventListener('change', renderSeries);
  document.getElementById('series-metric').addEventListener('change', renderSeries);
  document.getElementById('an-sec').addEventListener('change', renderAnalyses);
  document.getElementById('an-q').addEventListener('input', renderAnalyses);
  ['t-field', 't-sims'].forEach(function (id) { document.getElementById(id).addEventListener('change', runTennis); });
  ['f-seasons', 'f-spread', 'f-target'].forEach(function (id) { document.getElementById(id).addEventListener('change', runFootball); });
  ['n-3p', 'n-3pa', 'n-target'].forEach(function (id) { document.getElementById(id).addEventListener('change', runNBA); });
  ['p-field', 'p-cut', 'p-target', 'p-prob'].forEach(function (id) { document.getElementById(id).addEventListener('change', runPGA); });
  document.getElementById('btn-run-tennis').addEventListener('click', runTennis);
  document.getElementById('btn-run-foot').addEventListener('click', runFootball);
  document.getElementById('btn-run-nba').addEventListener('click', runNBA);
  document.getElementById('btn-run-pga').addEventListener('click', runPGA);
  go('overview');
  applyLang(LANG);
}
document.addEventListener('DOMContentLoaded', init);
