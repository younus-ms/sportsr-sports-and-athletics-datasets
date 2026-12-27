/* sportsR offline analysis app - part 1: state, language, helpers */
var DATA = JSON.parse(document.getElementById('app-data').textContent);
var LANG = 'ar';
try { var saved = localStorage.getItem('sportsr-lang'); if (saved === 'ar' || saved === 'en') LANG = saved; } catch (e) { }

var T = {
  overview: { en: 'Overview', ar: 'نظرة عامة' },
  series: { en: 'Series', ar: 'السلاسل الزمنية' },
  comparison: { en: 'Comparison', ar: 'المقارنة' },
  simulation: { en: 'Simulation', ar: 'المحاكاة' },
  analyses: { en: 'Analyses', ar: 'التحليلات' },
  sources: { en: 'Sources', ar: 'المصادر' },
  method: { en: 'Method', ar: 'المنهج' },
  langName: { en: 'English', ar: 'العربية' },
  langOther: { en: 'العربية', ar: 'English' },
  datasets: { en: 'datasets', ar: 'بيانات' },
  analysesN: { en: 'numbered analyses', ar: 'تحليلاً مرقّماً' },
  sims: { en: 'simulations', ar: 'محاكاة' },
  rows: { en: 'rows', ar: 'صفاً' },
  cols: { en: 'columns', ar: 'عموداً' },
  qualityN: { en: 'recorded data problems', ar: 'مشكلة بيانات مسجّلة' },
  coverage: { en: 'Coverage', ar: 'التغطية' },
  what: { en: 'What it contains', ar: 'ما تحتويه' },
  provenance: { en: 'Where it comes from', ar: 'من أين جاءت' },
  country: { en: 'Country dimension', ar: 'بُعد البلد' },
  licence: { en: 'Licence', ar: 'الرخصة' },
  dset: { en: 'Dataset', ar: 'البيانات' },
  problem: { en: 'Problem', ar: 'المشكلة' },
  sev: { en: 'Type', ar: 'النوع' },
  affected: { en: 'Rows affected', ar: 'الصفوف المتأثرة' },
  handling: { en: 'How this app handles it', ar: 'كيف يتعامل التطبيق معها' },
  err: { en: 'error', ar: 'خطأ' },
  gap: { en: 'gap', ar: 'فجوة' },
  inc: { en: 'inconsistency', ar: 'تناقض' },
  run: { en: 'Run', ar: 'شغّل' },
  reset: { en: 'Reset', ar: 'إعادة ضبط' },
  target: { en: 'Target', ar: 'الهدف' },
  formula: { en: 'Formula with the numbers in it', ar: 'المعادلة بالأرقام' },
  measured: { en: 'measured', ar: 'مقيس' },
  projected: { en: 'projected', ar: 'متوقع' },
  reverse: { en: 'Reverse calculation', ar: 'الحساب العكسي' },
  output: { en: 'Outputs', ar: 'المخرجات' },
  filterSec: { en: 'Section', ar: 'القسم' },
  all: { en: 'All sections', ar: 'كل الأقسام' },
  search: { en: 'Search the analyses', ar: 'ابحث في التحليلات' },
  measure: { en: 'What it measures', ar: 'ماذا يقيس' },
  analogy: { en: 'An everyday analogy', ar: 'تشبيه من الحياة' },
  where: { en: 'Where the numbers come from', ar: 'من أين جاءت الأرقام' },
  why: { en: 'Why it matters', ar: 'لماذا يهم' },
  detail: { en: 'The figures', ar: 'الأرقام' },
  assumption: { en: 'Assumption', ar: 'الافتراض' },
  conclusion: { en: 'Conclusion', ar: 'الاستنتاج' },
  explain: { en: 'Plain explanation', ar: 'شرح مبسّط' },
  showAll: { en: 'Show all', ar: 'إظهار الكل' },
  none: { en: 'Nothing matches this filter.', ar: 'لا شيء يطابق هذا المرشح.' },
  metric: { en: 'Metric', ar: 'المؤشر' },
  season: { en: 'Season', ar: 'الموسم' },
  check: { en: 'Check', ar: 'الفحص' },
  result: { en: 'Result', ar: 'النتيجة' },
  expected: { en: 'Recomputed independently', ar: 'محسوب مستقلاً' },
  printed: { en: 'Printed by the page', ar: 'المطبوع في الصفحة' },
  status: { en: 'Status', ar: 'الحالة' },
  pass: { en: 'pass', ar: 'ناجح' },
  fail: { en: 'fail', ar: 'فاشل' },
  meta: { en: 'Metadata', ar: 'البيانات الوصفية' },
  value: { en: 'Value', ar: 'القيمة' },
  field: { en: 'Field', ar: 'الحقل' },
  source: { en: 'Source', ar: 'المصدر' },
  fldField: { en: 'Field size', ar: 'حجم المجال' },
  fldDraws: { en: 'Draws', ar: 'عدد السحوبات' },
  fldSeasons: { en: 'Seasons', ar: 'عدد المواسم' },
  fldSpread: { en: 'Strength spread', ar: 'تشوّش القوة' },
  fldTarget: { en: 'Target points', ar: 'النقاط المستهدفة' },
  fld3p: { en: 'Three-point rate', ar: 'نسبة الثلاث' },
  fld3pa: { en: 'Three-point attempts', ar: 'محاولات الثلاث' },
  fldCut: { en: 'Cut to top', ar: 'التصفية لأفضل' },
  fldScore: { en: 'Score to par', ar: 'النتيجة مقابل البار' },
  fldProb: { en: 'Target probability', ar: 'الاحتمال المستهدف' },
};

function tr(k) { var e = T[k]; return e ? (e[LANG] || e.en) : k; }

function fmt(x, dp) {
  if (x === null || x === undefined || isNaN(x)) return '—';
  var d = (dp === undefined) ? 0 : dp;
  return Number(x).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
}
function pct(x, dp) { return fmt(Number(x) * 100, (dp === undefined) ? 2 : dp) + '%'; }

function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]; }); }

function el(tag, cls, html) {
  var n = document.createElement(tag);
  if (cls) n.className = cls;
  if (html !== undefined) n.innerHTML = html;
  return n;
}

/* plain-explanation block: 4 parts, both languages come from DATA.help */
function exBlock(key, fallback) {
  var h = (DATA.help && DATA.help[key]) ? DATA.help[key][LANG] : null;
  if (!h && fallback) h = fallback;
  if (!h) return '';
  var rows = [[tr('measure'), h.m], [tr('analogy'), h.a], [tr('where'), h.s], [tr('why'), h.w]];
  var body = rows.map(function (r) { return '<div><b>' + esc(r[0]) + ':</b> ' + esc(r[1]) + '</div>'; }).join('');
  return '<details class="ex"><summary>' + esc(tr('explain')) + '</summary><div class="body">' + body + '</div></details>';
}

function applyLang(l) {
  LANG = (l === 'en') ? 'en' : 'ar';
  try { localStorage.setItem('sportsr-lang', LANG); } catch (e) { }
  document.documentElement.lang = LANG;
  document.documentElement.dir = (LANG === 'ar') ? 'rtl' : 'ltr';
  document.querySelectorAll('[data-t]').forEach(function (n) { n.textContent = tr(n.getAttribute('data-t')); });
  document.querySelectorAll('[data-tp]').forEach(function (n) { n.setAttribute('placeholder', tr(n.getAttribute('data-tp'))); });
  document.querySelectorAll('.langbtn').forEach(function (b) {
    b.classList.toggle('on', b.getAttribute('data-lang') === LANG);
  });
  document.querySelectorAll('[data-x]').forEach(function (n) {
    var k = n.getAttribute('data-x'), v = DATA.text[LANG][k];
    if (v !== undefined) n.innerHTML = v;
  });
  document.querySelectorAll('[data-ex]').forEach(function (n) {
    n.innerHTML = exBlock(n.getAttribute('data-ex'));
  });
  var chips = {
    'chip-n_datasets': fmt(DATA.meta.n_datasets) + ' ' + tr('datasets'),
    'chip-n_analyses': fmt(DATA.meta.n_analyses) + ' ' + tr('analysesN'),
    'chip-n_sims': fmt(DATA.meta.n_sims) + ' ' + tr('sims'),
    'chip-qualityN': fmt(DATA.meta.n_quality) + ' ' + tr('qualityN')
  };
  Object.keys(chips).forEach(function (id) {
    var n = document.getElementById(id);
    if (n) n.textContent = chips[id];
  });
  renderAll();
}

function go(id) {
  document.querySelectorAll('section.screen').forEach(function (s) { s.classList.toggle('on', s.id === 'scr-' + id); });
  document.querySelectorAll('nav.tabs button').forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-go') === id); });
  window.scrollTo(0, 0);
}

/* seeded RNG so every run of the page prints the same numbers */
function mulberry32(a) {
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    var t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}
function poisson(rnd, lambda) {
  var L = Math.exp(-lambda), k = 0, p = 1;
  do { k++; p *= rnd(); } while (p > L);
  return k - 1;
}
