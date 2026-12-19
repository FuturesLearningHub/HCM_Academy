/* Step start times for "Watch this step" links: for every scene, the narration segment start in which each mark() falls.
   usage: node tools/video/marks.cjs [scene ...]   -> updates tools/video/marks.json { scene: [t1, t2, ...] } (seconds) */
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const out = __dirname + '/marks.json';
  const all = fs.existsSync(out) ? JSON.parse(fs.readFileSync(out, 'utf8')) : {};
  let scenes = process.argv.slice(2);
  if (!scenes.length) scenes = fs.readdirSync(__dirname).filter(f => f.endsWith('.html')).map(f => f.slice(0, -5));
  const b = await chromium.launch({ timeout: 300000 });
  for (const scene of scenes){
    const nj = __dirname + '/narration/' + scene + '.json';
    if (!fs.existsSync(nj)) continue;
    const cl = JSON.parse(fs.readFileSync(nj, 'utf8')).clips;
    if (!cl || cl.some(c => !c)) { console.log('skip ' + scene + ' (clips not cut)'); continue; }
    const p = await b.newPage({ viewport:{ width:1920, height:1080 } }); p.setDefaultTimeout(120000);
    await p.addInitScript(d => { window.HCM_NARR = d; }, cl.map(c => c[1] - c[0]));
    try {
      await p.goto('file://' + __dirname + '/' + scene + '.html?capture&still'); await p.waitForFunction(() => window.__ready);
      const r = await p.evaluate(() => ({ marks: window.__marks, segs: window.__segs }));
      const ns = Object.keys(r.marks).map(Number).sort((a, c) => a - c);
      all[scene] = ns.map(n => { const t = r.marks[n].t; const s = r.segs.filter(x => x <= t + 1e-6); return Math.max(0, Math.floor((s.length ? s[s.length - 1] : 0) * 10) / 10); });
      console.log(scene + ' ' + ns.length);
    } catch (e) { console.log('fail ' + scene + ' ' + e.message.split('\n')[0]); }
    await p.close();
  }
  await b.close();
  fs.writeFileSync(out, JSON.stringify(all, null, 0).replace(/\],"/g, '],\n"'));
})();
