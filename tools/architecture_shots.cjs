// Prints docs/architecture/*.html to PNG (2x) and one PDF. Run after build_oracle_setup.py: node tools/architecture_shots.cjs
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const D = path.resolve(__dirname, '../docs/architecture'), b = await chromium.launch(), parts = [];
  for (const f of fs.readdirSync(D).filter(f => f.endsWith('.html')).sort()) {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
    await p.goto('file://' + path.join(D, f)); await p.evaluate(() => document.fonts.ready);
    const h = await p.evaluate(() => document.body.scrollHeight), out = path.join(D, f.replace('.html', ''));
    await p.screenshot({ path: out + '.png', fullPage: true });
    await p.pdf({ path: out + '.pdf', width: '1920px', height: (h + 2) + 'px', printBackground: true });
    console.log(f, h); await p.close();
  }
  await b.close();
})();
