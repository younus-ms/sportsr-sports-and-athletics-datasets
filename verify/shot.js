const puppeteer = require('.');
const fs = require('fs');

const SCREENS = ['overview', 'series', 'comparison', 'simulation', 'analyses', 'sources', 'method'];
const OUT = '.';

(async () => {
  const browser = await puppeteer.launch({
    executablePath: '/usr/bin/google-chrome', headless: 'new',
    args: ['--no-sandbox', '--disable-dev-shm-usage', '--allow-file-access-from-files', '--font-render-hinting=none']
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 1000, deviceScaleFactor: 1 });
  const errs = [];
  page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  await page.goto('file://.', { waitUntil: 'load' });
  await new Promise(r => setTimeout(r, 600));

  for (const lang of ['ar', 'en']) {
    await page.evaluate(l => { document.querySelector('.langbtn[data-lang="' + l + '"]').click(); }, lang);
    await new Promise(r => setTimeout(r, 350));
    for (const s of SCREENS) {
      await page.evaluate(id => { document.querySelector('nav.tabs button[data-go="' + id + '"]').click(); }, s);
      await new Promise(r => setTimeout(r, 250));
      await page.screenshot({ path: `${OUT}/${s}-${lang}.png`, fullPage: true });
    }
  }
  console.log('screenshots done; errors:', errs.length ? errs : 'none');
  await browser.close();
})();
