const puppeteer = require('.');
const fs = require('fs');

(async () => {
  const browser = await puppeteer.launch({
    executablePath: '/usr/bin/google-chrome',
    headless: 'new',
    args: ['--no-sandbox', '--disable-dev-shm-usage', '--allow-file-access-from-files']
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 900, deviceScaleFactor: 1 });
  const errs = [];
  page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  await page.goto('file://.', { waitUntil: 'load' });
  await new Promise(r => setTimeout(r, 800));
  const info = await page.evaluate(() => ({
    dir: document.documentElement.dir,
    analyses: document.querySelectorAll('.analysis').length,
    svgs: document.querySelectorAll('svg').length,
    cards: document.querySelectorAll('.card').length,
    ex: document.querySelectorAll('details.ex').length,
    kpis: document.querySelectorAll('.kpi').length,
    firstFig: (document.querySelector('.analysis .fig') || {}).textContent,
    chips: Array.from(document.querySelectorAll('.chip')).map(c => c.textContent)
  }));
  console.log(JSON.stringify(info, null, 1));
  console.log('errors:', errs.length ? errs : 'none');
  await page.screenshot({ path: '.', fullPage: false });
  await browser.close();
})();
