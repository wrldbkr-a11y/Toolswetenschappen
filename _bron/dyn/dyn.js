/* Dynamische figuren in de cursussen ("Probeer het").
   Elke <div class="dyn" data-dyn="naam"> wordt hier opgebouwd. Op papier en in Word blijft de vaste figuur staan (de .dyn wordt dan verborgen of overgeslagen). */
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const INK = '#1D2A36', BLAUW = '#2563eb', ROOD = '#dc2626', GROEN = '#059669', GRIJS = '#94a3b8', PAARS = '#7c3aed', ORANJE = '#b45309';
  const komma = (x, d = 1) => (Math.round(x * 10 ** d) / 10 ** d).toFixed(d).replace('.', ',');
  function S(tag, at, ouder) { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (ouder) ouder.appendChild(e); return e; }
  function T(g, x, y, s, o = {}) {
    const e = S('text', { x, y, fill: o.k || INK, 'font-size': o.size || 14, 'font-weight': o.w || 700, 'text-anchor': o.a || 'middle', 'font-family': 'inherit' }, g);
    e.innerHTML = s; return e;
  }
  function pijl(g, x1, y1, x2, y2, k, b = 2.5) {
    const a = Math.atan2(y2 - y1, x2 - x1), L = Math.hypot(x2 - x1, y2 - y1); if (L < 2) return;
    const h = Math.min(11, L * 0.45);
    S('line', { x1, y1, x2: x2 - Math.cos(a) * h * 0.8, y2: y2 - Math.sin(a) * h * 0.8, stroke: k, 'stroke-width': b }, g);
    S('path', { d: `M${x2},${y2} L${x2 - h * Math.cos(a - .38)},${y2 - h * Math.sin(a - .38)} L${x2 - h * Math.cos(a + .38)},${y2 - h * Math.sin(a + .38)}Z`, fill: k }, g);
  }
  function lijn(g, x1, y1, x2, y2, k = INK, b = 2, dash) { const e = S('line', { x1, y1, x2, y2, stroke: k, 'stroke-width': b }, g); if (dash) e.setAttribute('stroke-dasharray', dash); return e; }
  const VEC = s => `${s}<tspan dx="-${s.length * 9}" dy="-11" font-size="12">→</tspan><tspan dy="11"></tspan>`;
  function F(sub) { return `<tspan>F</tspan><tspan dx="-9" dy="-12" font-size="11">→</tspan><tspan dy="16" font-size="10">${sub}</tspan>`; }
  function kader(el, titel, w, h) {
    el.innerHTML = `<div class="dyn-kop">▶ Probeer het · ${titel}</div>`;
    const svg = S('svg', { viewBox: `0 0 ${w} ${h}`, class: 'dyn-svg' }, el);
    const bed = document.createElement('div'); bed.className = 'dyn-bed'; el.appendChild(bed);
    const uit = document.createElement('p'); uit.className = 'dyn-uitleg'; el.appendChild(uit);
    setTimeout(() => opdracht(el, svg, bed, uit));
    return { svg, bed, uit };
  }
  function schuif(bed, label, min, max, stap, waarde, fmt, cb) {
    const w = document.createElement('label'); w.className = 'dyn-schuif';
    w.innerHTML = `<span>${label}</span><input type="range" min="${min}" max="${max}" step="${stap}" value="${waarde}"><output></output>`;
    const i = w.querySelector('input'), o = w.querySelector('output');
    const go = () => { o.textContent = fmt(+i.value); cb(+i.value); };
    i.addEventListener('input', go); bed.appendChild(w); o.textContent = fmt(waarde);
    return i;
  }
  function knop(bed, label, cb) { const b = document.createElement('button'); b.type = 'button'; b.className = 'dyn-knop'; b.textContent = label; b.onclick = cb; bed.appendChild(b); return b; }
  function leeg(g) { while (g.firstChild) g.removeChild(g.firstChild); }


  /* opdracht bij elke figuur: voorspel → probeer → verklaar (keuzes zonder hints; juiste antwoord = index) */
  const OPDR = {
    sleutel: { v: ['Je duwt schuiner op de sleutel: de hoek α wordt kleiner. Wat gebeurt er met het krachtmoment?', ['het wordt groter', 'het wordt kleiner', 'het blijft gelijk'], 1],
      p: 'Zet α op 90°, dan op 45° en dan op 0°. Lees telkens het krachtmoment af.',
      x: ['Waarom is het krachtmoment nul als α = 0°?', 'De werklijn gaat dan door het draaipunt. De krachtarm is 0, dus M = F · 0 = 0 N · m.'] },
    wip: { v: ['Rechts zit 45 kg, links 30 kg op 1,5 m. Waar moet de 45 kg zitten voor evenwicht?', ['verder dan 1,5 m', 'dichter dan 1,5 m', 'ook op 1,5 m'], 1],
      p: 'Zoek met de schuiven de afstand waarbij de wip in evenwicht is. Probeer daarna met 60 kg.',
      x: ['Waarom moet de zwaardere massa dichter bij het draaipunt zitten?', 'Het moment is kracht × krachtarm. Een grotere kracht heeft een kleinere arm nodig voor hetzelfde moment: 45 kg · 1,0 m = 30 kg · 1,5 m.'] },
    kast: { v: ['Welke kast valt het snelst om?', ['een smalle kast met een hoog zwaartepunt', 'een brede kast met een laag zwaartepunt'], 0],
      p: 'Kantel de kast tot ze net omvalt. Maak ze dan breder of laat het zwaartepunt zakken, en probeer opnieuw.',
      x: ['Waarom staat een kast met zware boeken onderaan stabieler?', 'Het zwaartepunt ligt lager. Je moet verder kantelen voor de verticale lijn door Z buiten het steunvlak valt.'] },
    oppervlakte: { v: ['Tussen 20 s en 40 s staat de tram stil. Wat doet de groene oppervlakte dan?', ['ze groeit', 'ze groeit niet', 'ze wordt kleiner'], 1],
      p: 'Schuif langzaam van 0 s naar 60 s. Vergelijk de groene oppervlakte met de positie x rechts.',
      x: ['Waarom stijgt x het snelst tussen 40 s en 60 s?', 'Daar is de snelheid het grootst (20 m/s). Per seconde komt er de meeste oppervlakte bij, dus de meeste meter.'] },
    cirkelbaan: { v: ['Een proton vliegt naar rechts een veld binnen dat het blad in wijst. Naar welke kant buigt het af?', ['naar boven', 'naar beneden', 'het vliegt rechtdoor'], 0],
      p: 'Klik op Start. Wissel daarna naar een elektron en verander de snelheid.',
      x: ['Waarom verandert de grootte van de snelheid niet?', 'F<sub>L</sub> staat altijd loodrecht op v. De kracht verandert alleen de richting en verricht geen arbeid.'] },
    lenz: { v: ['Je duwt de N-pool van de magneet naar de spoel. Welke pool krijgt de kant van de spoel bij de magneet?', ['een noordpool', 'een zuidpool'], 0],
      p: 'Duw de magneet naar de spoel en trek hem weer weg. Probeer traag en snel. Let op de meter.',
      x: ['Waarom is er geen spanning als de magneet stilstaat in de spoel?', 'De flux verandert niet: ΔΦ = 0, dus U<sub>ind</sub> = 0. Alleen een verandering geeft spanning.'] },
    halvering: { v: ['Je start met 100 instabiele kernen. Hoeveel zijn er na 2 halveringstijden over?', ['0', 'ongeveer 25', 'precies 25'], 1],
      p: 'Klik twee keer en noteer het aantal. Klik op ↺ opnieuw en herhaal. Vergelijk je getallen.',
      x: ['Waarom vind je niet telkens precies 25?', 'Verval is toeval (een stochastisch proces). De halveringstijd voorspelt het gemiddelde; hoe meer kernen, hoe beter dat klopt.'] },
    zuiger: { v: ['Je halveert het volume van het gas bij gelijke temperatuur. Wat doet de druk?', ['ze verdubbelt', 'ze halveert', 'ze blijft gelijk'], 0],
      p: 'Schuif van 4,0 L naar 2,0 L en dan naar 1,0 L. Kijk naar het aantal botsingen en naar p.',
      x: ['Waarom stijgt de druk, ook al bewegen de deeltjes niet sneller?', 'Ze botsen vaker tegen de wand. Meer botsingen per seconde op hetzelfde oppervlak geven een grotere kracht, dus een grotere druk.'] },
    evenwicht: { v: ['Een blok van 80 °C raakt een even zwaar blok van 20 °C (zelfde stof). Wat wordt de eindtemperatuur?', ['20 °C', '50 °C', '80 °C'], 1],
      p: 'Breng de blokken in contact. Klik daarna op ↺ opnieuw, maak het koude blok 3 keer zo zwaar en probeer opnieuw.',
      x: ['Waarom ligt de eindtemperatuur lager als het koude blok zwaarder is?', 'De warmte die het warme blok afstaat, verdeelt zich over meer massa (Q<sub>af</sub> = Q<sub>op</sub>). Met 3 keer zoveel massa wordt het 35 °C.'] },
    ionbinding: { v: ['Natrium (2/8/1) en chloor (2/8/7) reageren. Wie geeft een elektron af?', ['natrium', 'chloor'], 0],
      p: 'Klik stap voor stap verder. Volg het oranje elektron en kijk naar de buitenste schil.',
      x: ['Waarom neemt chloor maar één elektron op en niet meer?', 'Met één extra elektron is de buitenste schil vol (2/8/8), zoals bij argon. Een extra elektron is dan niet meer nodig.'] },
  };
  function opdracht(el, svg, bed, uit) {
    const o = OPDR[el.dataset.dyn]; if (!o) return;
    el.classList.add('wacht');
    const d = document.createElement('div'); d.className = 'dyn-opdr';
    d.innerHTML = `<p><b>1 Voorspel.</b> ${o.v[0]}</p><div class="dyn-keuze"></div><p class="dyn-p2" hidden><b>2 Probeer.</b> ${o.p}</p>`;
    el.insertBefore(d, svg);
    const k = d.querySelector('.dyn-keuze');
    o.v[1].map((t, i) => [t, i]).sort(() => Math.random() - .5).forEach(([t, i]) => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'dyn-optie'; b.textContent = t;
      b.onclick = () => { if (!el.classList.contains('wacht')) return; el.classList.remove('wacht'); b.classList.add('gekozen'); d.querySelector('.dyn-p2').hidden = false;
        k.insertAdjacentHTML('beforeend', `<span class="dyn-fb">Jouw voorspelling: <b>${t}</b>. Probeer het nu en kijk of het klopt.</span>`); };
      k.appendChild(b);
    });
    const x = document.createElement('div'); x.className = 'dyn-x'; x.hidden = true;
    x.innerHTML = `<p><b>3 Verklaar.</b> ${o.x[0]}</p><button type="button" class="dyn-knop">Toon de uitleg</button><p class="dyn-antw" hidden>${o.x[1]} <i>Klopte je voorspelling? Het juiste antwoord was: ${o.v[1][o.v[2]]}.</i></p>`;
    el.appendChild(x);
    x.querySelector('button').onclick = e => { x.querySelector('.dyn-antw').hidden = false; e.target.remove(); };
    const toon = () => { if (!el.classList.contains('wacht')) x.hidden = false; };
    bed.addEventListener('input', toon); bed.addEventListener('click', toon);
  }

  const W = {};

  /* 1 · krachtmoment: de krachtarm hangt af van de hoek */
  W.sleutel = el => {
    const { svg, bed, uit } = kader(el, 'verander de hoek en de plaats van je kracht', 620, 300);
    let a = 90, r = 0.25; const Fk = 80, X0 = 110, Y0 = 110;
    const g = S('g', {}, svg);
    function teken() {
      leeg(g);
      for (let x = 0; x <= 620; x += 20) lijn(g, x, 0, x, 300, '#eef2f7', 1);
      for (let y = 0; y <= 300; y += 20) lijn(g, 0, y, 620, y, '#eef2f7', 1);
      S('rect', { x: X0, y: Y0 - 9, width: 320, height: 18, rx: 9, fill: '#cbd5e1', stroke: INK }, g);
      S('circle', { cx: X0, cy: Y0, r: 8, fill: '#fff', stroke: INK, 'stroke-width': 2.5 }, g); S('circle', { cx: X0, cy: Y0, r: 2.5, fill: INK }, g);
      const xa = X0 + r * 1200, ya = Y0, rad = a * Math.PI / 180;
      const ux = -Math.cos(rad), uy = Math.sin(rad), L = 100;
      lijn(g, xa - ux * 400, ya - uy * 400, xa + ux * 250, ya + uy * 250, GRIJS, 1.5, '6 4');
      const s = (X0 - xa) * ux + (Y0 - ya) * uy, px = xa + s * ux, py = ya + s * uy;
      const arm = r * Math.sin(rad);
      if (arm > 0.004) { lijn(g, X0, Y0, px, py, GROEN, 3); T(g, (X0 + px) / 2 - 6, (Y0 + py) / 2 - 8, 'krachtarm', { k: GROEN, size: 13, a: 'end' }); }
      S('circle', { cx: xa, cy: ya, r: 4, fill: INK }, g);
      pijl(g, xa, ya, xa + ux * L, ya + uy * L, BLAUW);
      T(g, xa + ux * L + 16, ya + uy * L + 6, F(''), { k: BLAUW, size: 15 });
      T(g, xa + 18, ya - 16, `α = ${a}°`, { size: 13, a: 'start' });
      uit.innerHTML = `F = ${Fk} N · r = ${komma(r, 2)} m · krachtarm = r · sin α = <b>${komma(arm, 3)} m</b> · M = F · r · sin α = <b>${komma(Fk * arm, 1)} N · m</b>` +
        (a === 0 ? ' · De werklijn gaat door het draaipunt: geen draaieffect.' : a === 90 ? ' · Loodrecht: de krachtarm is het grootst.' : '');
    }
    schuif(bed, 'hoek α', 0, 90, 5, a, v => v + '°', v => { a = v; teken(); });
    schuif(bed, 'afstand r', 0.10, 0.30, 0.01, r, v => komma(v, 2) + ' m', v => { r = v; teken(); });
    teken();
  };

  /* 2 · momentenbalans: de wip */
  W.wip = el => {
    const { svg, bed, uit } = kader(el, 'breng de wip in evenwicht', 640, 290);
    let m2 = 45, r2 = 1.5; const m1 = 30, r1 = 1.5, g9 = 9.81;
    const g = S('g', {}, svg);
    function teken() {
      leeg(g);
      const M1 = m1 * g9 * r1, M2 = m2 * g9 * r2, d = (M2 - M1) / Math.max(M1, M2);
      const hoek = Math.max(-11, Math.min(11, d * 30)), rad = hoek * Math.PI / 180, cx = 320, cy = 140, sc = 100;
      S('path', { d: `M${cx},${cy + 4} l-22,48 h44 z`, fill: GRIJS, stroke: INK }, g);
      const p = x => [cx + x * sc * Math.cos(rad), cy + x * sc * Math.sin(rad)];
      const [ax, ay] = p(-2.6), [bx, by] = p(2.6);
      lijn(g, ax, ay, bx, by, '#a16207', 10);
      S('circle', { cx, cy, r: 7, fill: '#fff', stroke: INK, 'stroke-width': 2.5 }, g);
      [[-r1, m1, ROOD], [r2, m2, BLAUW]].forEach(([x, m, k]) => {
        const [qx, qy] = p(x), hgt = 22 + m * 0.5;
        S('rect', { x: qx - 18, y: qy - 5 - hgt, width: 36, height: hgt, rx: 5, fill: k, opacity: .85 }, g);
        T(g, qx, qy - 5 - hgt / 2 + 5, m + ' kg', { k: '#fff', size: 11 });
        pijl(g, qx, qy, qx, qy + m * g9 / 6, k); T(g, qx + 14, qy + m * g9 / 6, F('G'), { k, size: 13, a: 'start' });
      });
      T(g, 120, 280, `tegen wijzerzin: ${komma(M1, 0)} N · m`, { k: ROOD, size: 13 });
      T(g, 520, 280, `wijzerzin: ${komma(M2, 0)} N · m`, { k: BLAUW, size: 13 });
      const ev = Math.abs(M2 - M1) / M1 < 0.02;
      uit.innerHTML = ev ? '<b>Evenwicht!</b> De momenten in wijzerzin en tegen wijzerzin zijn even groot: m<sub>1</sub> · r<sub>1</sub> = m<sub>2</sub> · r<sub>2</sub>.'
        : (M2 > M1 ? 'Het moment in <b>wijzerzin</b> is groter: de wip draait naar rechts.' : 'Het moment <b>tegen wijzerzin</b> is groter: de wip draait naar links.') + ' Links zit 30 kg op 1,5 m.';
    }
    schuif(bed, 'massa rechts', 10, 60, 5, m2, v => v + ' kg', v => { m2 = v; teken(); });
    schuif(bed, 'afstand rechts', 0.5, 2.5, 0.1, r2, v => komma(v, 1) + ' m', v => { r2 = v; teken(); });
    teken();
  };

  /* 3 · stabiliteit: kantelen of omvallen */
  W.kast = el => {
    const { svg, bed, uit } = kader(el, 'kantel de kast', 560, 280);
    let hoek = 10, b = 80, zh = 80; const H = 170;
    const g = S('g', {}, svg);
    function teken() {
      leeg(g);
      const P = [330, 240], r = hoek * Math.PI / 180;
      const rot = (x, y) => [P[0] + x * Math.cos(r) + y * Math.sin(r), P[1] - (-x * Math.sin(r) + y * Math.cos(r))];
      lijn(g, 20, 240, 540, 240, INK, 2);
      const pts = [rot(0, 0), rot(-b, 0), rot(-b, H), rot(0, H)];
      S('polygon', { points: pts.map(p => p.join(',')).join(' '), fill: '#e7c9a9', stroke: '#7c2d12', 'stroke-width': 2 }, g);
      const [zx, zy] = rot(-b / 2, zh);
      const om = zx > P[0];
      lijn(g, zx, zy, zx, 240, om ? ROOD : GROEN, 2.5, '6 4');
      S('circle', { cx: zx, cy: zy, r: 6, fill: INK }, g); T(g, zx - 12, zy - 6, 'Z', { a: 'end' });
      S('circle', { cx: P[0], cy: P[1], r: 6, fill: GROEN }, g);
      const [sx] = rot(-b, 0); lijn(g, sx, 250, P[0], 250, PAARS, 4); T(g, (sx + P[0]) / 2, 268, 'steunvlak', { k: PAARS, size: 12 });
      const krit = Math.atan((b / 2) / zh) * 180 / Math.PI;
      uit.innerHTML = (om ? '<b style="color:#dc2626">De kast valt om:</b> de lijn door Z valt buiten het steunvlak.' : '<b style="color:#059669">De kast valt terug:</b> de lijn door Z valt binnen het steunvlak.')
        + ` Deze kast valt om vanaf ongeveer ${Math.round(krit)}°. Maak het steunvlak breder of het zwaartepunt lager en kijk wat er verandert.`;
    }
    schuif(bed, 'kantelhoek', 0, 50, 1, hoek, v => v + '°', v => { hoek = v; teken(); });
    schuif(bed, 'breedte', 40, 120, 5, b, v => v > 90 ? 'breed' : v < 60 ? 'smal' : 'normaal', v => { b = v; teken(); });
    schuif(bed, 'hoogte van Z', 40, 140, 5, zh, v => v > 110 ? 'hoog' : v < 60 ? 'laag' : 'midden', v => { zh = v; teken(); });
    teken();
  };

  /* 4 · snelheid: oppervlakte onder v(t) = verplaatsing */
  W.oppervlakte = el => {
    const { svg, bed, uit } = kader(el, 'schuif door de tijd', 660, 270);
    let tt = 30; const vt = t => t < 20 ? 15 : t < 40 ? 0 : 20, xt = t => t < 20 ? 15 * t : t < 40 ? 300 : 300 + 20 * (t - 40);
    const g = S('g', {}, svg);
    function as(x0, ylab, ymax, stap) {
      lijn(g, x0, 220, x0 + 270, 220); lijn(g, x0, 220, x0, 20);
      for (let t = 0; t <= 60; t += 10) T(g, x0 + t * 4.4, 236, t, { size: 11, w: 500 });
      for (let y = 0; y <= ymax; y += stap) { T(g, x0 - 6, 224 - y / ymax * 190, y, { size: 11, w: 500, a: 'end' }); lijn(g, x0, 220 - y / ymax * 190, x0 + 264, 220 - y / ymax * 190, '#eef2f7', 1); }
      T(g, x0 + 270, 254, 't (s)', { size: 12, a: 'end' }); T(g, x0 + 6, 16, ylab, { size: 12, a: 'start' });
    }
    function teken() {
      leeg(g); as(50, 'v (m/s)', 25, 5); as(380, 'x (m)', 800, 200);
      const vy = v => 220 - v / 25 * 190, xy = x => 220 - x / 800 * 190;
      let d = `M50,220`; for (let t = 0; t <= tt; t += 0.5) d += ` L${50 + t * 4.4},${vy(vt(t))}`; d += ` L${50 + tt * 4.4},220 Z`;
      S('path', { d, fill: '#86efac', opacity: .7 }, g);
      let p = ''; for (let t = 0; t <= 60; t += 0.5) p += `${50 + t * 4.4},${vy(vt(t))} `; S('polyline', { points: p, fill: 'none', stroke: BLAUW, 'stroke-width': 3 }, g);
      let q = ''; for (let t = 0; t <= tt; t += 0.5) q += `${380 + t * 4.4},${xy(xt(t))} `; S('polyline', { points: q, fill: 'none', stroke: BLAUW, 'stroke-width': 3 }, g);
      S('circle', { cx: 380 + tt * 4.4, cy: xy(xt(tt)), r: 6, fill: ROOD }, g);
      lijn(g, 50 + tt * 4.4, 20, 50 + tt * 4.4, 220, ROOD, 1.5, '4 4');
      uit.innerHTML = `Op t = ${tt} s: de groene oppervlakte onder v(t) is <b>${xt(tt)} m</b>. Dat is precies de verplaatsing Δx die je in de x(t)-grafiek afleest. Waar v = 0, groeit de oppervlakte niet en blijft x gelijk.`;
    }
    schuif(bed, 'tijd t', 0, 60, 1, tt, v => v + ' s', v => { tt = v; teken(); });
    teken();
  };

  /* 5 · lorentzkracht: cirkelbaan */
  W.cirkelbaan = el => {
    const { svg, bed, uit } = kader(el, 'laat het deeltje vliegen', 620, 320);
    let el_ = false, v = 2, fase = 0, loopt = false, raf;
    const g = S('g', {}, svg);
    function teken() {
      leeg(g);
      for (let x = 30; x < 620; x += 36) for (let y = 25; y < 320; y += 36) { lijn(g, x - 4, y - 4, x + 4, y + 4, '#cbd5e1', 1.5); lijn(g, x - 4, y + 4, x + 4, y - 4, '#cbd5e1', 1.5); }
      T(g, 608, 20, 'B ⊗ (het blad in)', { k: '#64748b', size: 12, a: 'end' });
      // proton: start onderaan de cirkel, naar rechts; F_L naar boven → tegen wijzerzin. Elektron: start bovenaan, buigt naar beneden → in wijzerzin.
      const R = 30 * v, sy = el_ ? 80 : 240, cx = 300, cy = el_ ? sy + R : sy - R;
      S('circle', { cx, cy, r: R, fill: 'none', stroke: el_ ? BLAUW : ROOD, 'stroke-width': 1.5, 'stroke-dasharray': '5 4' }, g);
      const ang = el_ ? -Math.PI / 2 + fase : Math.PI / 2 - fase;
      const px = cx + R * Math.cos(ang), py = cy + R * Math.sin(ang);
      const tx = el_ ? -Math.sin(ang) : Math.sin(ang), ty = el_ ? Math.cos(ang) : -Math.cos(ang);
      pijl(g, px, py, px + tx * 70, py + ty * 70, INK); T(g, px + tx * 70 + 10 * tx, py + ty * 70 + 14, 'v', { size: 15 });
      pijl(g, px, py, px + (cx - px) / R * 55, py + (cy - py) / R * 55, ROOD); T(g, px + (cx - px) / R * 70, py + (cy - py) / R * 70, F('L'), { k: ROOD, size: 14 });
      S('circle', { cx: px, cy: py, r: 9, fill: el_ ? BLAUW : ROOD }, g); T(g, px, py + 5, el_ ? '−' : '+', { k: '#fff', size: 14 });
      uit.innerHTML = `${el_ ? 'Een elektron draait in wijzerzin' : 'Een proton draait tegen wijzerzin'}. F<sub>L</sub> staat altijd <b>loodrecht</b> op v en wijst naar het middelpunt: de richting verandert, de grootte van de snelheid niet. Een grotere snelheid geeft een grotere straal: r = m · v / (Q · B).`;
    }
    function stap() { fase += 0.03 * (3 / v); teken(); if (loopt) raf = requestAnimationFrame(stap); }
    const kn = knop(bed, '▶ Start', () => { loopt = !loopt; kn.textContent = loopt ? '⏸ Pauze' : '▶ Start'; if (loopt) stap(); else cancelAnimationFrame(raf); });
    knop(bed, 'proton / elektron', () => { el_ = !el_; fase = 0; teken(); });
    schuif(bed, 'snelheid', 1, 3, 0.25, v, x => komma(x, 2) + ' × 10⁶ m/s', x => { v = x; teken(); });
    teken();
  };

  /* 6 · inductie: wet van Lenz */
  W.lenz = el => {
    const { svg, bed, uit } = kader(el, 'beweeg de magneet', 620, 250);
    let x = 120, snel = 0, doel = null, raf;
    const g = S('g', {}, svg);
    function teken() {
      leeg(g);
      for (let i = 0; i < 7; i++) S('ellipse', { cx: 360 + i * 22, cy: 110, rx: 8, ry: 44, fill: 'none', stroke: ORANJE, 'stroke-width': 3 }, g);
      lijn(g, 360, 154, 360, 205, ORANJE, 2.5); lijn(g, 492, 154, 492, 205, ORANJE, 2.5); lijn(g, 360, 205, 400, 205, ORANJE, 2.5); lijn(g, 452, 205, 492, 205, ORANJE, 2.5);
      S('circle', { cx: 426, cy: 205, r: 26, fill: '#fff', stroke: INK, 'stroke-width': 2 }, g); T(g, 426, 240, 'spanning', { size: 11, w: 500 });
      const u = Math.max(-1, Math.min(1, snel / 4)), na = -Math.PI / 2 + u * 1.1;
      lijn(g, 426, 205, 426 + 20 * Math.cos(na), 205 + 20 * Math.sin(na), ROOD, 2.5);
      S('rect', { x: x - 80, y: 88, width: 80, height: 44, fill: '#2563eb' }, g); S('rect', { x, y: 88, width: 80, height: 44, fill: '#dc2626' }, g);
      T(g, x - 40, 117, 'Z', { k: '#fff', size: 18 }); T(g, x + 40, 117, 'N', { k: '#fff', size: 18 });
      if (Math.abs(snel) > 0.2) {
        const nadert = snel > 0;
        T(g, 338, 116, nadert ? 'N' : 'Z', { k: nadert ? '#dc2626' : '#2563eb', size: 20 });
        T(g, 426, 40, nadert ? 'de spoel stoot de magneet af' : 'de spoel trekt de magneet aan', { k: GROEN, size: 13 });
      }
      uit.innerHTML = Math.abs(snel) < 0.2 ? 'De magneet staat stil: de flux verandert niet, er is <b>geen</b> inductiespanning.'
        : `De flux ${snel > 0 ? 'stijgt' : 'daalt'}: er ontstaat een inductiespanning. De spoel werkt de beweging <b>tegen</b> (wet van Lenz). Hoe sneller je beweegt, hoe groter de uitslag.`;
    }
    function beweeg(nieuw, v) {
      cancelAnimationFrame(raf); doel = nieuw;
      const st = () => { const d = doel - x; if (Math.abs(d) < Math.abs(v)) { x = doel; snel = 0; teken(); return; } x += Math.sign(d) * Math.abs(v); snel = Math.sign(d) * Math.abs(v); teken(); raf = requestAnimationFrame(st); };
      st();
    }
    let v = 2;
    knop(bed, '→ naar de spoel', () => beweeg(255, v));
    knop(bed, '← weg van de spoel', () => beweeg(100, v));
    schuif(bed, 'snelheid', 1, 4, 1, v, s => ['', 'traag', 'normaal', 'snel', 'heel snel'][s], s => { v = s; });
    teken();
  };

  /* 7 · halveringstijd: toeval */
  W.halvering = el => {
    const { svg, bed, uit } = kader(el, 'laat de kernen vervallen', 640, 275);
    let kern, n = 0, hist;
    const g = S('g', {}, svg);
    function reset() { kern = Array(100).fill(true); n = 0; hist = [100]; teken(); }
    function teken() {
      leeg(g);
      kern.forEach((k, i) => S('circle', { cx: 30 + (i % 10) * 24, cy: 30 + Math.floor(i / 10) * 22, r: 8, fill: k ? '#dc2626' : '#e2e8f0', stroke: k ? '#7f1d1d' : '#cbd5e1' }, g));
      const x0 = 330, y0 = 225;
      lijn(g, x0, y0, 620, y0); lijn(g, x0, y0, x0, 20); T(g, 620, 262, 'aantal halveringstijden', { size: 12, a: 'end' }); T(g, x0 + 60, 16, 'kernen over', { size: 12, a: 'start' });
      for (let i = 0; i <= 6; i++) { T(g, x0 + i * 45, 241, i, { size: 11, w: 500 }); S('circle', { cx: x0 + i * 45, cy: y0 - 100 * 0.5 ** i * 1.85, r: 4, fill: 'none', stroke: GRIJS, 'stroke-width': 2 }, g); }
      hist.forEach((h, i) => { S('circle', { cx: x0 + i * 45, cy: y0 - h * 1.85, r: 5, fill: '#dc2626' }, g); T(g, x0 + i * 45 + 10, y0 - h * 1.85 - 6, h, { size: 11, a: 'start', k: '#dc2626' }); });
      uit.innerHTML = n === 0 ? 'Klik op <b>volgende halveringstijd</b>. Elke rode kern heeft telkens 50 % kans om te vervallen.'
        : `Na ${n} halveringstijd${n > 1 ? 'en' : ''}: <b>${hist[n]}</b> kernen over (verwacht: ${komma(100 * 0.5 ** n, 1)}, grijze bolletjes). Welke kern vervalt is <b>toeval</b>: het is nooit precies de helft. Klik opnieuw en vergelijk.`;
    }
    knop(bed, 'volgende halveringstijd', () => { if (n >= 6) return; kern = kern.map(k => k && Math.random() >= 0.5); n++; hist.push(kern.filter(Boolean).length); teken(); });
    knop(bed, '↺ opnieuw', reset);
    reset();
  };

  /* 8 · gaswet bij constante temperatuur */
  W.zuiger = el => {
    const { svg, bed, uit } = kader(el, 'duw de zuiger in', 640, 230);
    let V = 4, raf, tellen = [], t0 = performance.now();
    const N = 24, ds = Array.from({ length: N }, () => ({ x: 60 + Math.random() * 200, y: 40 + Math.random() * 140, a: Math.random() * 6.28 }));
    const g = S('g', {}, svg);
    function rand() { return 40 + V * 80; }
    function stap() {
      const xr = rand(), nu = performance.now();
      ds.forEach(d => {
        d.x += 3 * Math.cos(d.a); d.y += 3 * Math.sin(d.a);
        if (d.x < 46) { d.x = 46; d.a = Math.PI - d.a; }
        if (d.x > xr - 6) { d.x = xr - 6; d.a = Math.PI - d.a; tellen.push(nu); }
        if (d.y < 36 || d.y > 184) { d.y = Math.max(36, Math.min(184, d.y)); d.a = -d.a; }
      });
      tellen = tellen.filter(t => nu - t < 2000);
      leeg(g);
      S('rect', { x: 40, y: 30, width: xr - 40, height: 160, fill: '#e0f2fe', stroke: INK, 'stroke-width': 3 }, g);
      S('rect', { x: xr, y: 26, width: 14, height: 168, fill: '#94a3b8', stroke: INK }, g); S('rect', { x: xr + 14, y: 102, width: 600 - xr, height: 16, fill: '#94a3b8', stroke: INK }, g);
      ds.forEach(d => S('circle', { cx: d.x, cy: d.y, r: 5, fill: BLAUW }, g));
      const p = 1.0 * 4 / V;
      T(g, 360, 220, `V = ${komma(V, 1)} L · p = ${komma(p, 2)} · 10⁵ Pa · p · V = ${komma(p * V, 1)}`, { size: 13 });
      uit.innerHTML = `Botsingen op de zuiger: ongeveer <b>${Math.round(tellen.length / 2)}</b> per seconde. Kleiner volume → de deeltjes botsen vaker tegen de wand → grotere druk. De temperatuur (de snelheid van de deeltjes) blijft gelijk, dus p · V blijft constant.`;
      raf = requestAnimationFrame(stap);
    }
    schuif(bed, 'volume', 1, 4, 0.5, V, v => komma(v, 1) + ' L', v => { V = v; tellen = []; ds.forEach(d => { if (d.x > rand() - 8) d.x = 46 + Math.random() * (rand() - 60); }); });
    new IntersectionObserver(e => { if (e[0].isIntersecting) { cancelAnimationFrame(raf); stap(); } else cancelAnimationFrame(raf); }).observe(el);
  };

  /* 9 · thermisch evenwicht */
  W.evenwicht = el => {
    const { svg, bed, uit } = kader(el, 'breng twee blokken in contact', 620, 250);
    let T1 = 80, T2 = 20, m2 = 1, loopt = false, raf, tijd = 0;
    const pd = [...Array(24)].map(() => ({ x: Math.random(), y: Math.random(), a: Math.random() * 6.28 }));
    const g = S('g', {}, svg);
    const kl = T => { const f = Math.max(0, Math.min(1, (T - 20) / 60)); return `rgb(${Math.round(37 + f * 183)},${Math.round(99 - f * 61)},${Math.round(235 - f * 197)})`; };
    function teken() {
      leeg(g);
      [[60, T1, 0], [310, T2, 12]].forEach(([x, tc, o]) => {
        S('rect', { x, y: 40, width: 250, height: 150, fill: kl(tc), opacity: .35, stroke: INK, 'stroke-width': 2 }, g);
        pd.slice(o, o + 12).forEach(d => { d.x += (tc / 80) * 0.012 * Math.cos(d.a); d.y += (tc / 80) * 0.012 * Math.sin(d.a); if (d.x < 0 || d.x > 1) d.a = Math.PI - d.a; if (d.y < 0 || d.y > 1) d.a = -d.a; d.x = Math.max(0, Math.min(1, d.x)); d.y = Math.max(0, Math.min(1, d.y));
          S('circle', { cx: x + 12 + d.x * 226, cy: 52 + d.y * 126, r: 6, fill: INK }, g); });
        T(g, x + 125, 214, komma(tc, 1) + ' °C', { size: 16 });
      });
      const dT = T1 - T2;
      if (dT > 0.5) { for (let i = 0; i < 3; i++) S('path', { d: `M296,${105 + i * 9} q5,-5 10,0 t10,0 t10,0`, fill: 'none', stroke: ROOD, 'stroke-width': Math.max(1, dT / 15), 'stroke-linecap': 'round' }, g);
        T(g, 310, 30, 'warmte →', { k: ROOD, size: 13 }); }
      uit.innerHTML = dT > 0.5 ? 'Warmte gaat van het warme naar het koude blok. De deeltjes links vertragen, rechts versnellen. Hoe kleiner het verschil, hoe trager het gaat.'
        : `<b>Thermisch evenwicht</b> bij ${komma(T1, 1)} °C: er gaat geen warmte meer over. Met een zwaarder koud blok ligt de eindtemperatuur lager.`;
    }
    function stap() { const q = (T1 - T2) * 0.01; T1 -= q; T2 += q / m2; tijd++; teken(); raf = requestAnimationFrame(stap); }
    function idle() { teken(); raf = requestAnimationFrame(idle); }
    const kn = knop(bed, '▶ In contact brengen', () => { cancelAnimationFrame(raf); loopt = true; stap(); });
    knop(bed, '↺ opnieuw', () => { cancelAnimationFrame(raf); T1 = 80; T2 = 20; idle(); });
    schuif(bed, 'massa koud blok', 1, 3, 1, m2, v => v + ' × zo zwaar', v => { m2 = v; });
    new IntersectionObserver(e => { if (e[0].isIntersecting) { if (!raf) idle(); } else { cancelAnimationFrame(raf); raf = null; } }).observe(el);
  };

  /* 10 · ionbinding stap voor stap */
  W.ionbinding = el => {
    const { svg, bed, uit } = kader(el, 'volg de elektronen', 640, 260);
    let stap = 0, anim = 0, raf;
    const g = S('g', {}, svg);
    function atoom(cx, cy, z, sch, s = 0.75, lading) {
      const R = [0, 34, 54, 74].map(r => r * s);
      for (let i = 1; i <= sch.length; i++) S('circle', { cx, cy, r: R[i], fill: 'none', stroke: GRIJS, 'stroke-width': 1.5 }, g);
      S('circle', { cx, cy, r: 15, fill: '#fee2e2', stroke: INK }, g); T(g, cx, cy + 4, z + ' p⁺', { k: ROOD, size: 10 });
      sch.forEach((n, i) => {
        const buiten = i === sch.length - 1, per = [0, 0, 0, 0];
        for (let k = 0; k < n; k++) per[i === 0 ? 0 : buiten ? k % 4 : Math.floor(k / 2)]++;
        per.forEach((m, j) => (m === 1 ? [0] : m === 2 ? [-1, 1] : []).forEach(d => {
          const a = (-90 + 90 * j) * Math.PI / 180 + d * 8.5 / R[i + 1];
          S('circle', { cx: cx + R[i + 1] * Math.cos(a), cy: cy + R[i + 1] * Math.sin(a), r: 4.5, fill: buiten ? '#f59e0b' : BLAUW, stroke: INK, 'stroke-width': .8 }, g);
        }));
      });
      if (lading) T(g, cx + R[sch.length] + 10, cy - R[sch.length] * 0.7, lading, { k: ROOD, size: 22, a: 'start' });
    }
    const TXT = ['Natrium (2/8/1) heeft 1 valentie-elektron. Chloor (2/8/7) heeft er 7. Geen van beide heeft een volle buitenste schil.',
      'Natrium geeft zijn ene valentie-elektron af aan chloor: een metaal geeft af, een niet-metaal neemt op.',
      'Nu hebben beide een volle buitenste schil: Na⁺ (2/8) zoals neon, Cl⁻ (2/8/8) zoals argon.',
      'De positieve en de negatieve ionen trekken elkaar aan: dat is de <b>ionbinding</b>. In keukenzout zitten heel veel ionen om en om in een rooster.'];
    function teken() {
      leeg(g);
      if (stap < 3) {
        atoom(170, 130, 11, stap === 2 ? [2, 8] : [2, 8, 1], 0.75, stap === 2 ? '+' : '');
        atoom(450, 130, 17, stap === 2 ? [2, 8, 8] : [2, 8, 7], 0.75, stap === 2 ? '−' : '');
        T(g, 170, 225, stap === 2 ? 'Na⁺' : 'Na', { size: 15 }); T(g, 450, 225, stap === 2 ? 'Cl⁻' : 'Cl', { size: 15 });
        if (stap === 1) {
          const sx = 170, sy = 130 - 74 * 0.75, ex = 450 - 74 * 0.75 - 2, ey = 130, t = Math.min(1, anim);
          const bx = sx + (ex - sx) * t, by = sy + (ey - sy) * t - Math.sin(t * Math.PI) * 60;
          S('path', { d: `M${sx},${sy} Q${(sx + ex) / 2},${sy - 90} ${ex},${ey}`, fill: 'none', stroke: ROOD, 'stroke-dasharray': '6 4', 'stroke-width': 2 }, g);
          S('circle', { cx: bx, cy: by, r: 6, fill: '#f59e0b', stroke: ROOD, 'stroke-width': 2 }, g);
        }
      } else {
        for (let i = 0; i < 4; i++) for (let j = 0; j < 7; j++) {
          const na = (i + j) % 2 === 0, x = 110 + j * 64, y = 50 + i * 50;
          S('circle', { cx: x, cy: y, r: na ? 14 : 20, fill: na ? '#a855f7' : '#22c55e', stroke: INK }, g); T(g, x, y + 5, na ? 'Na⁺' : 'Cl⁻', { k: '#fff', size: 11 });
        }
      }
      uit.innerHTML = `<b>Stap ${stap + 1} van 4.</b> ` + TXT[stap];
    }
    function speel() { anim += 0.02; teken(); if (anim < 1) raf = requestAnimationFrame(speel); }
    knop(bed, '◀ vorige', () => { cancelAnimationFrame(raf); stap = Math.max(0, stap - 1); anim = 1; teken(); });
    knop(bed, 'volgende ▶', () => { cancelAnimationFrame(raf); stap = Math.min(3, stap + 1); anim = 0; if (stap === 1) speel(); else teken(); });
    teken();
  };

  function start() {
    if (navigator.webdriver && !location.search.includes('dyn')) return;   // Word-export: alleen de vaste figuren
    document.querySelectorAll('.dyn[data-dyn]').forEach(el => { const f = W[el.dataset.dyn]; if (f && !el.dataset.klaar) { el.dataset.klaar = 1; try { f(el); } catch (e) { console.error(e); } } });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
