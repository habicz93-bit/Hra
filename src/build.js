// Sestavení PDF z HTML zdrojů: node src/build.js [soubor.html ...]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const SRC = __dirname, OUT = path.join(__dirname, '..', 'vystupy');
const JOBS = [
  ['01_spis.html', '01_vysetrovaci_spis.pdf'],
  ['02_formular.html', '02_odpovedni_formular.pdf'],
  ['03_reseni.html', '03_tajne_reseni_MODERATOR.pdf'],
  ['04_manual.html', '04_moderatorsky_manual.pdf'],
  ['05_grafika.html', '05_graficke_podklady/portrety_a_dukazy.pdf'],
  ['06_tv_specifikace.html', '06_tv_finale/specifikace_tv_obrazovek.pdf'],
  ['07_dodatecne_indicie.html', '07_dodatecne_indicie_MODERATOR.pdf'],
];
function inline(html, base) {
  return html.replace(/<!--svg:(.+?)-->/g, (_, rel) => {
    let svg = fs.readFileSync(path.resolve(base, rel), 'utf8');
    return svg.replace(/<\?xml.*?\?>/, '');
  });
}
(async () => {
  const only = process.argv.slice(2);
  const browser = await chromium.launch();
  for (const [src, out] of JOBS) {
    if (only.length && !only.includes(src)) continue;
    const srcPath = path.join(SRC, src);
    if (!fs.existsSync(srcPath)) { console.log('přeskočeno', src); continue; }
    const tmp = path.join(SRC, '.build_' + src);
    fs.writeFileSync(tmp, inline(fs.readFileSync(srcPath, 'utf8'), SRC));
    const page = await browser.newPage();
    await page.goto('file://' + tmp, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    const dest = path.join(OUT, out);
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    await page.pdf({ path: dest, preferCSSPageSize: true, printBackground: true });
    // kontrola přetečení stránek
    const over = await page.evaluate(() => [...document.querySelectorAll('.page')].map((p, i) => {
      const r = p.getBoundingClientRect(); let max = 0;
      p.querySelectorAll('*').forEach(e => { if (e.closest('.runfoot') || e.closest('.runhead')) return; const b = e.getBoundingClientRect(); if (b.height) max = Math.max(max, b.bottom - r.top); });
      return [i + 1, Math.round(max / 3.7795)];
    }).filter(([, mm]) => mm > 297 - 15));
    if (over.length) console.log('  ! přetečení (list, mm):', JSON.stringify(over));
    await page.close(); fs.unlinkSync(tmp);
    console.log('OK', out);
  }
  await browser.close();
})();
