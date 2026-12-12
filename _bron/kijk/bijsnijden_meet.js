// Meet per figuur op schaal (figure.opschaal) de inhoud: oefening + oplossing samen, zonder grondstroken over de hele breedte.
// Uitvoer: JSON met per pagina een lijst [x0, y0, w, h, dx, dy] in documentvolgorde. Gebruikt door bijsnijden.py.
const { chromium } = require('playwright');
const pags = process.argv.slice(2);
const MARGE = 30;   // 0,75 cm
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1000, height: 1200 } });
  const uit = {};
  for (const n of pags) {
    await p.goto('file:///home/claude/toolswetenschappen/' + n + '.html?leerkracht'); await p.waitForTimeout(700);
    uit[n] = await p.evaluate((MARGE) => {
      document.querySelectorAll('.redenering, figure.oplfig, details').forEach(e => { e.hidden = false; e.style.display = 'block'; if (e.tagName === 'DETAILS') e.open = true; });
      const svgs = [...document.querySelectorAll('figure.opschaal svg')].filter(s => !s.parentElement.closest('svg'));
      const meet = svg => {
        const v = svg.getAttribute('viewBox').split(/\s+/).map(Number);
        let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9, t0 = 1e9, u0 = 1e9, t1 = -1e9, u1 = -1e9;
        for (const c of svg.querySelectorAll('rect, path, circle, ellipse, line, polygon, polyline, text, image')) {
          if (c.closest('defs, marker, pattern, g.schaallijn')) continue;
          let bb; try { bb = c.getBBox(); } catch (e) { continue; }
          if (!bb.width && !bb.height) continue;
          // naar de coördinaten van het hele tekenvlak (groepen met transform)
          const M = svg.getScreenCTM().inverse().multiply(c.getScreenCTM());
          const hoek = [[bb.x, bb.y], [bb.x + bb.width, bb.y], [bb.x, bb.y + bb.height], [bb.x + bb.width, bb.y + bb.height]].map(([x, y]) => { const q = svg.createSVGPoint(); q.x = x; q.y = y; return q.matrixTransform(M); });
          const X0 = Math.min(...hoek.map(q => q.x)), Y0 = Math.min(...hoek.map(q => q.y)), X1 = Math.max(...hoek.map(q => q.x)), Y1 = Math.max(...hoek.map(q => q.y));
          if (c.tagName !== 'text' && (X1 - X0 >= 0.9 * v[2] || Y1 - Y0 >= 0.9 * v[3])) continue;     // grond, plafond, achtergrond
          const pijl = c.getAttribute('marker-end') || c.getAttribute('marker-start') ? 12 : 0;   // pijlpunt als marker
          if (c.tagName === 'text') { t0 = Math.min(t0, X0); u0 = Math.min(u0, Y0); t1 = Math.max(t1, X1); u1 = Math.max(u1, Y1); }
          x0 = Math.min(x0, X0 - pijl); y0 = Math.min(y0, Y0 - pijl); x1 = Math.max(x1, X1 + pijl); y1 = Math.max(y1, Y1 + pijl);
        }
        return { v, bb: [x0, y0, x1, y1], tb: [t0, u0, t1, u1] };
      };
      const m = svgs.map(meet);
      // oefening en oplossing in dezelfde .oef krijgen hetzelfde kader
      const groep = svgs.map((s, i) => { const o = s.closest('.oef'); return o ? o : s; });
      const out = [];
      svgs.forEach((s, i) => {
        let [x0, y0, x1, y1] = m[i].bb;
        svgs.forEach((t, j) => { if (j !== i && groep[j] === groep[i] && m[j].bb[0] < 1e8) { const b2 = m[j].bb; x0 = Math.min(x0, b2[0]); y0 = Math.min(y0, b2[1]); x1 = Math.max(x1, b2[2]); y1 = Math.max(y1, b2[3]); } });
        const v = m[i].v;
        if (x0 > 1e8) { out.push(null); return; }
        // binnen het huidige tekenvlak blijven; alleen een tekst die erbuiten valt, mag het vlak vergroten
        const T = m[i].tb;
        x0 = Math.max(Math.min(v[0], T[0] - 4), x0 - MARGE); y0 = Math.max(Math.min(v[1], T[1] - 4), y0 - MARGE);
        x1 = Math.min(Math.max(v[0] + v[2], T[2] + 4), x1 + MARGE); y1 = Math.min(Math.max(v[1] + v[3], T[3] + 4), y1 + MARGE);
        // schaallijntje links onder de tekening
        let dx = null, dy = null;
        const g = s.querySelector('g.schaallijn');
        if (g) { const r = g.querySelector('rect'); const rx = +r.getAttribute('x'), ry = +r.getAttribute('y'), rh = +r.getAttribute('height');
          const tx = x0 + 6, ty = y1 - MARGE + 10; dx = tx - rx; dy = ty - ry; y1 = Math.max(y1, ty + rh + 16); }
        out.push([x0, y0, x1 - x0, y1 - y0, dx, dy].map(z => z === null ? null : Math.round(z)));
      });
      return out;
    }, MARGE);
  }
  console.log(JSON.stringify(uit)); await b.close();
})();
