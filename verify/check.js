const puppeteer = require('.');
const fs = require('fs');
const crypto = require('crypto');

const checks = JSON.parse(fs.readFileSync('.', 'utf8')).checks;
const HTML = '.';

function firstNumber(s) {
  const m = String(s).match(/-?\d[\d,]*(?:\.\d+)?/);
  return m ? parseFloat(m[0].replace(/,/g, '')) : NaN;
}
function pickNumber(s, pick) {
  const all = String(s).match(/-?\d[\d,]*(?:\.\d+)?/g) || [];
  if (!all.length) return NaN;
  const t = pick === 'last' ? all[all.length - 1] : all[0];
  return parseFloat(t.replace(/,/g, ''));
}
function fmtCheck(c, v) {
  if (c.kind === 'rate') return (v * 100).toFixed(c.dp) + '%';
  return v.toFixed(c.dp);
}

(async () => {
  const browser = await puppeteer.launch({
    executablePath: '/usr/bin/google-chrome', headless: 'new',
    args: ['--no-sandbox', '--disable-dev-shm-usage', '--allow-file-access-from-files']
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 1000 });
  const errs = [];
  page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  await page.goto('file://' + HTML, { waitUntil: 'load' });
  await new Promise(r => setTimeout(r, 600));

  /* ---- 1. printed figures ---- */
  const printed = await page.evaluate(ids => {
    const out = {};
    ids.forEach(id => {
      const n = document.getElementById('fig-' + id);
      out[id] = n ? (n.firstChild ? n.firstChild.nodeValue : n.textContent) : null;
    });
    return out;
  }, checks.map(c => c.id));

  const results = checks.map(c => {
    const raw = printed[c.id];
    const got = pickNumber(raw, c.pick);
    const want = (c.kind === 'rate') ? c.value * 100 : c.value;
    const pass = raw !== null && !isNaN(got) && Math.abs(got - want) <= Math.max(0.006, Math.abs(want) * 1e-6 + 0.0005);
    return { id: c.id, en: c.en, expected: fmtCheck(c, c.value), printed: raw === null ? 'MISSING' : String(raw).trim(), pass: pass };
  });

  /* ---- 2. self-test: every screen, control and analysis, both languages ---- */
  const steps = [];
  const SCREENS = ['overview', 'series', 'comparison', 'simulation', 'analyses', 'sources', 'method'];
  for (const lang of ['ar', 'en']) {
    await page.evaluate(l => document.querySelector('.langbtn[data-lang="' + l + '"]').click(), lang);
    await new Promise(r => setTimeout(r, 250));
    for (const s of SCREENS) {
      await page.evaluate(id => document.querySelector('nav.tabs button[data-go="' + id + '"]').click(), s);
      await new Promise(r => setTimeout(r, 120));
      const info = await page.evaluate(id => {
        const sec = document.getElementById('scr-' + id);
        const vis = sec.classList.contains('on');
        return {
          vis: vis,
          nodes: sec.querySelectorAll('*').length,
          charts: sec.querySelectorAll('svg').length,
          tables: sec.querySelectorAll('table').length,
          details: sec.querySelectorAll('details.ex').length
        };
      }, s);
      steps.push({ lang, screen: s, ok: info.vis && info.nodes > 5, nodes: info.nodes, charts: info.charts, tables: info.tables, details: info.details });
    }
    /* analyses: open every explanation and check every card has its five parts */
    const anInfo = await page.evaluate(() => {
      const cards = Array.from(document.querySelectorAll('.analysis'));
      let bad = 0;
      cards.forEach(c => {
        const parts = [c.querySelector('.t'), c.querySelector('.fig'), c.querySelectorAll('dd').length, c.querySelector('.formula'), c.querySelector('details.ex')];
        if (!parts[0] || !parts[1] || parts[2] < 3 || !parts[3] || !parts[4]) bad++;
      });
      document.querySelectorAll('details.ex').forEach(d => { d.open = true; });
      const openNow = document.querySelectorAll('details.ex[open]').length;
      document.querySelectorAll('details.ex').forEach(d => { d.open = false; });
      return { cards: cards.length, bad: bad, openNow: openNow };
    });
    steps.push({ lang, screen: 'analyses-cards', ok: anInfo.bad === 0 && anInfo.cards === 125, cards: anInfo.cards, bad: anInfo.bad, details: anInfo.openNow });
  }

  /* ---- 3. every control actually changes something ---- */
  const controlTests = await page.evaluate(async () => {
    const out = [];
    function fire(id, value) {
      const n = document.getElementById(id);
      if (!n) return false;
      n.value = value;
      n.dispatchEvent(new Event('change'));
      return true;
    }
    const before = document.getElementById('chart-main').innerHTML.length;
    fire('series-ds', 'it');
    out.push({ control: 'series-ds', ok: document.getElementById('chart-main').innerHTML.length !== before });
    const t0 = document.getElementById('t-out').textContent;
    fire('t-field', '16');
    out.push({ control: 't-field', ok: document.getElementById('t-out').textContent !== t0 });
    const f0 = document.getElementById('f-out').textContent;
    fire('f-target', '100');
    out.push({ control: 'f-target', ok: document.getElementById('f-out').textContent !== f0 });
    const n0 = document.getElementById('n-out').textContent;
    fire('n-target', '130');
    out.push({ control: 'n-target', ok: document.getElementById('n-out').textContent !== n0 });
    const p0 = document.getElementById('p-out').textContent;
    fire('p-prob', '0.8');
    out.push({ control: 'p-prob', ok: document.getElementById('p-out').textContent !== p0 });
    const a0 = document.getElementById('an-list').children.length;
    fire('an-sec', 'C');
    out.push({ control: 'an-sec', ok: document.getElementById('an-list').children.length !== a0 && document.getElementById('an-list').children.length > 0 });
    fire('an-sec', 'all');
    const q = document.getElementById('an-q');
    q.value = 'tennis';
    q.dispatchEvent(new Event('input'));
    out.push({ control: 'an-q', ok: document.querySelectorAll('.analysis').length > 0 && document.querySelectorAll('.analysis').length < 125 });
    q.value = '';
    q.dispatchEvent(new Event('input'));
    return out;
  });

  const sha = crypto.createHash('sha256').update(fs.readFileSync(HTML)).digest('hex');
  const passed = results.filter(r => r.pass).length;
  const controlsOk = controlTests.filter(c => c.ok).length;
  const screensOk = steps.filter(s => s.ok).length;
  const summary = `${passed}/${results.length} figures match; ${screensOk}/${steps.length} screen checks ok; ${controlsOk}/${controlTests.length} controls responsive; ${errs.length} JavaScript errors; languages: ar + en`;
  fs.writeFileSync('.', JSON.stringify({
    checks: results, selftest: summary, sha: sha, errors: errs, steps: steps, controls: controlTests
  }, null, 1));
  console.log(summary);
  results.filter(r => !r.pass).forEach(r => console.log('FAIL', r.id, r.en, 'expected', r.expected, 'printed', r.printed));
  controlTests.filter(c => !c.ok).forEach(c => console.log('CONTROL FAIL', c.control));
  steps.filter(s => !s.ok).forEach(s => console.log('SCREEN FAIL', s.lang, s.screen, s.nodes));
  if (errs.length) console.log(errs);
  await browser.close();
})();
