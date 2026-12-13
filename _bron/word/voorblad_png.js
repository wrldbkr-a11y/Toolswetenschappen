// Zet beeld/voorblad_<id>.svg om naar png (na voorblad.py). Gebruik: node voorblad_png.js
const {chromium} = require('playwright'); const fs = require('fs'); const BD = '/home/claude/word/beeld/';
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const f of fs.readdirSync(BD).filter(f => /^voorblad_.*\.svg$/.test(f))) {
    const svg = fs.readFileSync(BD + f, 'utf8'); const m = svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
    const w = +m[1], h = +m[2];
    await p.setViewportSize({width: Math.round(w), height: Math.round(h)});
    await p.setContent(`<html><body style="margin:0">${svg.replace('<svg', `<svg width="${w}" height="${h}"`)}</body></html>`);
    await p.waitForTimeout(200);
    await p.screenshot({path: BD + f.replace('.svg', '.png'), clip: {x: 0, y: 0, width: w, height: h}});
  }
  await b.close(); console.log('voorblad png klaar');
})();
