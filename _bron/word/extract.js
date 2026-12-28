// Haalt de structuur van een cursuspagina op (leerkrachtweergave) en maakt PNG's van de figuren.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const PAGINAS = process.argv.slice(2);
const UIT = '/home/claude/word/data';
fs.mkdirSync(UIT + '/fig', { recursive: true });

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1200 }, deviceScaleFactor: 2.5 });
  const alles = [];
  for (const naam of PAGINAS) {
    await p.goto('file:///home/claude/toolswetenschappen/' + naam + '.html?leerkracht');
    await p.waitForTimeout(900);
    await p.evaluate(async () => { const L = [...document.images]; L.forEach(i => { i.loading = 'eager'; }); await Promise.all(L.map(i => i.decode().catch(() => {}))); });   // anders verschuift de pagina tijdens het fotograferen
    await p.waitForTimeout(200);
    await p.evaluate(() => document.querySelectorAll('form.codewoord').forEach(x => x.remove()));   // vakje voor het codewoord: alleen online
    // losse schema's (svg buiten een figuur) worden ook een figuur, anders lekt hun tekst ("+ − R₁ R₂") in Word
    await p.evaluate(() => document.querySelectorAll('section svg').forEach(s => {
      if (s.closest('figure, button, .hfd-ic, details, .titel, a, .knop') || s.parentElement.closest('svg')) return;
      for (let e = s.parentElement; e && e.tagName !== 'SECTION'; e = e.parentElement) if (e.tagName !== 'DIV' || e.classList.contains('oef') || e.classList.contains('redenering')) return;
      const r = s.getBoundingClientRect(); if (r.width < 120 || r.height < 60) return;
      // een rij schema's naast elkaar (flex) wordt één figuur
      let box = s;
      const enkelSvg = d => [...d.childNodes].every(c => c.nodeType === 1 ? ((c.tagName === 'DIV' || c.tagName === 'svg') && !c.querySelector('p, table, ol, ul, figure')) : !c.textContent.trim());
      while (box.parentElement && box.parentElement.tagName === 'DIV' && !box.parentElement.classList.length && enkelSvg(box.parentElement)) box = box.parentElement;
      if (box.closest('figure')) return;
      const f = document.createElement('figure'); f.className = 'figuur'; box.parentNode.insertBefore(f, box); f.appendChild(box); }));
    // figuren: svg zonder rand fotograferen
    const figs = await p.$$('figure.figuur');
    const figInfo = [];
    for (let i = 0; i < figs.length; i++) {
      // echte foto: het bestand zelf gebruiken (geen schermafdruk)
      const foto = await figs[i].evaluate(e => { const im = e.classList.contains('foto') && e.querySelector('img'); return im ? { src: im.getAttribute('src'), w: +im.getAttribute('width'), h: +im.getAttribute('height') } : null; });
      if (foto) { figInfo.push({ f: '/home/claude/toolswetenschappen/' + foto.src, w: foto.w, h: foto.h, foto: true }); continue; }
      const el = (await figs[i].$$('svg')).length > 1 ? (await figs[i].$('div') || figs[i]) : await figs[i].$('svg');
      await el.evaluate(e => { e.style.border = 'none'; e.style.background = '#fff'; });
      // rustig: schaallijntje dicht bij de tekening (links onder wat er getekend staat), niet los in de hoek
      if (process.env.RUSTIG) await el.evaluate(svg => { const g = svg.querySelector && svg.querySelector('g.schaallijn'); if (!g) return;
        const v = (svg.getAttribute('viewBox') || '').split(/\s+/).map(Number); if (v.length < 4) return;
        let x0 = 1e9, y1 = -1e9;
        for (const c of svg.querySelectorAll('rect, path, circle, ellipse, line, polygon, polyline, image, text, use')) {
          if (g.contains(c) || c.closest('defs, marker, pattern')) continue;
          let bb; try { bb = c.getBBox(); } catch (e) { continue; }
          if (!bb.width && !bb.height) continue; if (bb.width >= 0.8 * v[2] || bb.height >= 0.8 * v[3]) continue;   // achtergrond, grond
          x0 = Math.min(x0, bb.x); y1 = Math.max(y1, bb.y + bb.height); }
        if (x0 > 1e8) return;
        const r = g.querySelector('rect'); const rx = +r.getAttribute('x'), ry = +r.getAttribute('y'), rh = +r.getAttribute('height'), rw = +r.getAttribute('width');
        const tx = Math.max(v[0] + 4, Math.min(x0 - 4, v[0] + v[2] - rw - 4)), ty = Math.min(y1 + 14, v[1] + v[3] - rh - 2);
        g.setAttribute('transform', `translate(${tx - rx},${ty - ry})`); });
      // schaal: niet in de afbeelding, maar als tekst in Word (aanpasbaar); het lijntje van 1 cm komt ernaast
      const schaal = await el.evaluate(svg => { let t = null; const RE = /^\s*1 cm ≙ [\d .,]+ ?N\s*$/;
        if (!svg.querySelectorAll) return null;
        svg.querySelectorAll('g.schaallijn').forEach(g => { const x = g.querySelector('text'); if (x && RE.test(x.textContent)) { t = t || x.textContent.trim(); g.remove(); } });
        svg.querySelectorAll('text').forEach(x => { if (RE.test(x.textContent)) { t = t || x.textContent.trim(); x.remove(); } });
        // ook een schaallijn met alleen "1 cm" (schaal staat in de opgave): weg uit de afbeelding, het lijntje van 1 cm komt als tekst eronder
        svg.querySelectorAll('g.schaallijn').forEach(g => { t = t || '1 cm'; g.remove(); });
        return t; });
      const f = `${UIT}/fig/${naam}_${i}.png`;
      await el.screenshot({ path: f });
      const bb = await el.boundingBox();
      const vb = await el.evaluate(e => { const v = (e.getAttribute('viewBox') || '').split(/\s+/).map(Number); return { op: !!e.closest('figure.opschaal'), w: v[2] || 0, h: v[3] || 0 }; });
      figInfo.push({ f, w: bb.width, h: bb.height, opschaal: vb.op, vbw: vb.w, vbh: vb.h, schaal });
    }
    // oplossingsfiguren (in redeneringen): los renderen, want ze kunnen verborgen zijn
    const oplHtml = await p.$$eval('figure.oplfig svg', a => a.map(s => s.outerHTML));
    const oplInfo = [];
    if (oplHtml.length) {
      const q = await b.newPage({ deviceScaleFactor: 2.5 });
      for (let i = 0; i < oplHtml.length; i++) {
        await q.setContent('<body style="margin:0;background:#fff">' + oplHtml[i] + '</body>');
        const el = await q.$('svg'); const f = `${UIT}/fig/${naam}_opl${i}.png`;
        await el.screenshot({ path: f }); const bb = await el.boundingBox(); oplInfo.push({ f, w: bb.width, h: bb.height });
      }
      await q.close();
    }
    // label "Uitbreiding · niet voor de toets" in een kop: in Word met een streepje ervoor, anders plakt het aan de titel
    await p.evaluate(() => document.querySelectorAll('span.uitbr').forEach(e => { e.textContent = ' – ' + e.textContent.trim(); }));
    await p.evaluate(v => { window.MET_EDI = v; }, !!process.env.EDI);
    const data = await p.evaluate(() => {
      let oplNr = 0;
      const oplVan = red => { const n = red.querySelectorAll('figure.oplfig').length; const r = []; for (let k = 0; k < n; k++) r.push(oplNr++); return r; };
      const runsVan = (node, fl = {}) => {
        const out = [];
        node.childNodes.forEach(n => {
          if (n.nodeType === 3) { let t = n.textContent.replace(/[ \t\n\r\f]+/g, ' '); if (fl.kl) t = t.replace(/(extra oefening X\d)/g, '$1 (online)'); if (t) out.push({ t, ...fl }); return; }
          if (n.nodeType !== 1) return;
          const tag = n.tagName;
          if (tag === 'BR') { out.push({ br: true }); return; }
          if (['BUTTON', 'SCRIPT', 'OL', 'UL', 'TABLE', 'FIGURE', 'svg'].includes(tag)) return;
          if (n.classList.contains('ww-hulp')) return;   // werkwoorden: staan in Word één keer vooraan
          if (tag === 'DETAILS') {   // antwoord bij Weet je nog? / Kijk en denk: alleen in de leerkrachtversie
            if (window.MET_EDI) { const a = n.querySelector('p'); if (a) out.push({ t: ' Antwoord: ', b: true, ...fl }, ...runsVan(a, fl)); }
            return; }
          if (n.classList && n.classList.contains('fr')) { const k = n.children; out.push({ frac: { t: trim(runsVan(k[0])), n: trim(runsVan(k[1])) }, ...fl }); return; }
          // nuclide: massagetal boven, atoomnummer onder (twee gestapelde spans)
          if (tag === 'SPAN' && /flex-direction:\s*column/.test(n.getAttribute('style') || '') && n.children.length === 2) { out.push({ t: n.children[0].textContent.trim(), ...fl, sup: true }, { t: n.children[1].textContent.trim(), ...fl, sub: true }); return; }
          const f2 = { ...fl };
          if (n.classList && n.classList.contains('route')) { out.push({ br: true }); f2.kl = true; }   // route per lesdoel: klein, op een eigen regel
          if (tag === 'B' || tag === 'STRONG') f2.b = true;
          if (tag === 'I' || tag === 'EM') f2.i = true;
          if (tag === 'SUB') f2.sub = true;
          if (tag === 'SUP') f2.sup = true;
          if (tag === 'A') { f2.link = n.href; }
          out.push(...runsVan(n, f2));
        });
        return out;
      };
      const trim = r => { if (r.length && r[0].t) r[0].t = r[0].t.replace(/^\s+/, ''); const l = r[r.length - 1]; if (l && l.t) l.t = l.t.replace(/\s+$/, ''); return r.filter(x => x.br || x.t || x.frac); };
      let figNr = 0;
      const items = el => {
        const out = []; let inline = [];
        const flush = () => { const r = trim(inline); if (r.length) out.push({ type: 'p', runs: r }); inline = []; };
        el.childNodes.forEach(n => {
          if (n.nodeType === 3) { if (n.textContent.trim()) inline.push({ t: n.textContent.replace(/[ \t\n\r\f]+/g, ' ') }); else if (inline.length && /[ \t]/.test(n.textContent)) inline.push({ t: ' ' }); return; }
          if (n.nodeType !== 1) return;
          const tag = n.tagName, c = n.classList;
          if (['B', 'I', 'STRONG', 'EM', 'SUB', 'SUP', 'SPAN', 'BR'].includes(tag) && !c.contains('stap')) {
            if (tag === 'BR') inline.push({ br: true }); else inline.push(...runsVan({ childNodes: [n] })); return;
          }
          flush();
          if (n.hidden && !c.contains('redenering')) return;
          if (tag === 'STYLE' || tag === 'SCRIPT') return;
          if (c.contains('ww-hulp') || c.contains('kijk-antw') || c.contains('dyn') || c.contains('online')) return;   // online: alleen op het scherm
          if (c.contains('tip-plakje')) { if (window.MET_EDI) { const r = trim(runsVan(n.querySelector('p'))); out.push({ type: 'p', runs: [{ t: 'Tip voor de aanpak (leerkracht): ', i: true, b: true }, ...r], cls: 'tip' }); } return; }
          if (c.contains('edi')) { if (window.MET_EDI) out.push({ type: 'kader', kop: n.querySelector('.kop').textContent, body: items(n) }); return; }
          if (tag === 'P') { if (n.querySelector('button')) return; const r = trim(runsVan(n)); if (r.length) out.push({ type: 'p', runs: r, cls: n.className }); }
          else if (tag === 'H3' || tag === 'H4') out.push({ type: tag.toLowerCase(), t: n.textContent.trim() });
          else if (tag === 'UL' || tag === 'OL') out.push({ type: tag === 'UL' ? 'ul' : 'ol', letters: n.getAttribute('type') === 'a', items: [...n.children].map(li => trim(runsVan(li)).concat(li.hasAttribute('data-enkel5wet') ? [{ t: '  (alleen 5Wet)', b: true }] : [])) });
          else if (tag === 'TABLE') out.push({ type: 'table', kol: n.dataset.kol, span: [...n.querySelectorAll('tr')].map(tr => [...tr.children].map(td => td.colSpan || 1)), grid: n.classList.contains('grid'), rows: [...n.querySelectorAll('tr')].map(tr => [...tr.children].map(td => trim(runsVan(td)))) });
          else if (tag === 'FIGURE') out.push({ type: 'fig', i: figNr++, liggend: n.classList.contains('liggend'), vol: n.classList.contains('vol'), cap: n.querySelector('figcaption') ? trim(runsVan(n.querySelector('figcaption'))) : [] });
          else if (tag === 'A' && c.contains('toolknop')) out.push({ type: 'tool', t: n.textContent.replace('▶', '').trim(), href: n.href });
          else if (c.contains('def')) out.push({ type: 'def', wet: c.contains('wet'), kop: n.querySelector('.kop').textContent, body: items(n) });
          else if (c.contains('vgl')) out.push({ type: 'vgl', runs: trim(runsVan(n.querySelector('.f'))), n: (n.querySelector('.n') || {}).textContent || '' });
          else if (c.contains('voorbeeld') || c.contains('kader') || c.contains('verdieping')) out.push({ type: c.contains('voorbeeld') ? 'vb' : c.contains('kader') ? 'kader' : 'verd', kop: n.querySelector('.kop').textContent, body: items(n) });
          else if (c.contains('kijk')) {   // denkvraag bij een figuur: vraag + zinsbegin, het antwoord staat online
            out.push({ type: 'denk', kijk: true, vraag: trim(runsVan(n.querySelector('.kijk-v'))), zin: n.querySelector('.kijk-z') ? trim(runsVan(n.querySelector('.kijk-z'))) : [], stappen: [], besluit: [], opl: [] });
          }
          else if (c.contains('denk')) {
            const red = n.querySelector('.redenering');
            out.push({ type: 'denk', test: c.contains('testjezelf'), vraag: trim(runsVan(n.querySelector('.vraag p'))), stappen: [...red.querySelectorAll('li')].map(li => ({ stap: li.querySelector('.stap').textContent, runs: trim(runsVan(li)).filter(r => r.t !== li.querySelector('.stap').textContent) })), besluit: trim(runsVan(red.querySelector('.besluit'))), opl: oplVan(red) });
          }
          else if (c.contains('oef')) {
            const red = n.querySelector('.redenering');
            out.push({ type: 'oef', nr: n.querySelector('.titel .nr').textContent, titel: n.querySelector('.titel').textContent.replace(n.querySelector('.titel .nr').textContent, '').trim(), body: items(n.querySelector('.tekst')),
              stappen: [...red.querySelectorAll('li')].map(li => ({ stap: li.querySelector('.stap').textContent, runs: trim(runsVan(li)).filter(r => r.t !== li.querySelector('.stap').textContent) })), besluit: trim(runsVan(red.querySelector('.besluit'))), opl: oplVan(red) });
          }
          else if (c.contains('kop') || c.contains('onder') || c.contains('stappenplan') || c.contains('slotje') || c.contains('gesloten-deel')) return;
          else out.push(...items(n));
        });
        flush();
        return out;
      };
      const secties = [...document.querySelectorAll('section.blok:not(#extra)')].map(s => {
        const h2 = s.querySelector(':scope > h2'), nr = h2.querySelector('.nr');
        const kids = document.createElement('div');
        [...s.children].filter(c => c !== h2).forEach(c => kids.appendChild(c.cloneNode(true)));
        return { id: s.id, nr: nr ? nr.textContent : '', titel: h2.textContent.replace(nr ? nr.textContent : '', '').trim(), body: items(kids) };
      });
      return { titel: document.querySelector('h1').textContent, eyebrow: document.querySelector('.eyebrow').textContent, intro: document.querySelector('.intro').innerText, secties, cornell: CORNELL };
    });
    data.figs = figInfo; data.opl = oplInfo; data.naam = naam;
    if (process.env.EDI) {                         // leerkrachtversie: klas / thuis / toets bij elke oefening (uit _bron/kijk/oefenplan.py)
      let PLAN = {}; try { PLAN = JSON.parse(fs.readFileSync('/home/claude/toolswetenschappen/_bron/kijk/oefenplan_pagina.json', 'utf8')); } catch (e) {}
      const kaart = PLAN[naam.replace(/\.html$/, '')] || {};
      let LPD = {}; try { LPD = JSON.parse(fs.readFileSync('/home/claude/toolswetenschappen/_bron/kijk/lpd_oefening.json', 'utf8')); } catch (e) {}   // leerplandoel + werkwoord (route.py)
      const lpd = LPD[naam.replace(/\.html$/, '')] || {};
      const loop = l => (l || []).forEach(it => { if (it && it.type === 'oef') { if (kaart[it.nr]) it.plan = kaart[it.nr]; if (lpd[it.nr]) it.lpd = lpd[it.nr].join(' · '); } });
      data.secties.forEach(s => loop(s.body));
    }
    alles.push(data);
  }
  fs.writeFileSync(UIT + '/cursus.json', JSON.stringify(alles, null, 1));
  console.log('ok', alles.map(a => a.titel + ':' + a.secties.length + ' secties, ' + a.figs.length + ' fig'));
  await b.close();
})();
