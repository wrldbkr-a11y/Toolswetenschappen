const fs = require('fs');
const { Math: OMath, MathRun, MathFraction, MathSubScript, MathSuperScript, Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle,
  AlignmentType, LevelFormat, MathRadical, TabStopType, ImageRun, ExternalHyperlink, Footer, Header, PageNumber, TableOfContents, PageBreak, PageOrientation, SectionType, HorizontalPositionRelativeFrom, VerticalPositionRelativeFrom, HorizontalPositionAlign, TextWrappingType, TextWrappingSide, VerticalAlign } = require('docx');

/* naam van elke tool zoals op de tegel van Leerplek wetenschappen (uit index.html) */
const TOOLNAAM = (() => { const m = {}; try {
  const idx = fs.readFileSync('/home/claude/toolswetenschappen/index.html', 'utf8');
  for (const blok of idx.split('{ vak:')) { const t = blok.match(/titel:"([^"]+)"/), o = blok.match(/open:"([^"]+)"/); if (!t || !o) continue;
    const naam = t[1].replace(/\\u00AD/g, ''), f = o[1].split('#')[0];
    if (!m[o[1]]) m[o[1]] = naam; if (!m[f]) m[f] = naam; }
} catch (e) {} return m; })();
const toolNaam = href => { const h = (href || '').split('/').pop(); if (TOOLNAAM[h]) return TOOLNAAM[h];
  const [f, a] = h.split('#'); if (a) { const k = Object.keys(TOOLNAAM).find(x => x.startsWith(f + '#' + a[0])); if (k) return TOOLNAAM[k]; }
  return TOOLNAAM[f] || ''; };

const D = JSON.parse(fs.readFileSync('/home/claude/word/data/cursus.json'));
const UIT = process.argv[2] || '/home/claude/word/Cursus_Elektrostatica_5Wet.docx';
const META = Object.assign({ boven: 'FYSICA 5DE JAAR · THEMA 1', titel: 'Elektrostatica', sub: 'Ladingen · Krachten tussen ladingen · Elektrisch veld · Potentiaal', maker: 'Fysica 5de jaar',
  intro: 'Werk dit hoofdstuk samen met de tools op Leerplek wetenschappen. De nummering van definities, vergelijkingen en figuren loopt per hoofdstuk. Oefeningen maak je op papier, in je schrift. De redeneringen bij de denkvragen en de oplossingen van de oefeningen staan in de bijlage achteraan.' },
  process.argv[3] ? JSON.parse(process.argv[3]) : {});
// Leesbaar voor alle leerlingen: een duidelijke schreefloze letter die op elke computer staat.
const SERIF = 'Arial', SANS = 'Arial';
// Rustige bladspiegel (META.rustig of RUSTIG=1): A4, 2 cm marges, 10 pt broodtekst, rustige kaders en figuren.
const RUSTIG = !!(META.rustig || process.env.RUSTIG);
let FS = null;   // lettergrootte binnen een kader (rustig)
const J = META.jaar ? JSON.parse(fs.readFileSync(META.jaar)) : null;     // jaarcursus: thema's en hoofdstukken
const HL = J ? [null, HeadingLevel.HEADING_1, HeadingLevel.HEADING_2, HeadingLevel.HEADING_3, HeadingLevel.HEADING_4, HeadingLevel.HEADING_5] : null;
const kopNiv = n => J ? HL[n + 1] : [null, HeadingLevel.HEADING_1, HeadingLevel.HEADING_2, HeadingLevel.HEADING_3, HeadingLevel.HEADING_4][n];
const NAVY = '1F3A5F', DIM = '51606E', W = RUSTIG ? 9638 : 9026;

let lijstInstantie = 0;
// Unicode-subscripts en -superscripts (Q₁, r²) worden echte Word-subscripts: sommige Word-versies tonen die tekens in een formule als vreemde tekens.
const SUBS = '₀₁₂₃₄₅₆₇₈₉₊₋', SUPS = '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻', GEWOON = '0123456789+-';
const mathTekst = (t, out) => { let buf = '';
  const flush = () => { if (buf) { out.push(new MathRun(buf.replace(/·/g, '⋅'))); buf = ''; } };
  for (let i = 0; i < t.length; i++) {
    const c = t[i], si = SUBS.indexOf(c), pi = SUPS.indexOf(c);
    if (si < 0 && pi < 0) { buf += c; continue; }
    const rij = si >= 0 ? SUBS : SUPS; let x = '';
    while (i < t.length && rij.indexOf(t[i]) >= 0) { x += GEWOON[rij.indexOf(t[i])]; i++; } i--;
    const base = buf.slice(-1) || ' '; buf = buf.slice(0, -1); flush();
    out.push(si >= 0 ? new MathSubScript({ children: [new MathRun(base)], subScript: [new MathRun(x)] }) : new MathSuperScript({ children: [new MathRun(base)], superScript: [new MathRun(x)] }));
  }
  flush(); };
const mathKids = rs => { const out = []; let buf = '';
  const flush = () => { if (buf) { mathTekst(buf, out); buf = ''; } };
  (rs || []).forEach(r => { if (!r.t) return;
    if (r.sub || r.sup) { const base = buf.slice(-1) || ' '; buf = buf.slice(0, -1); flush();
      out.push(r.sub ? new MathSubScript({ children: [new MathRun(base)], subScript: [new MathRun(r.t)] }) : new MathSuperScript({ children: [new MathRun(base)], superScript: [new MathRun(r.t)] })); }
    else buf += r.t.replace(/\|/g, '\u2223'); });   // | wordt ∣: LibreOffice leest een losse | in een formule als haakje
  flush(); return out; };
// √( breuk ) wordt een echte vierkantswortel in Word
const wortels = rs => { const out = [];
  for (let i = 0; i < (rs || []).length; i++) { const r = rs[i], nx = rs[i + 1], na = rs[i + 2];
    if (r && r.t && /√\(\s*$/.test(r.t) && nx && nx.frac && na && na.t && /^\s*\)/.test(na.t)) {
      const voor = r.t.replace(/√\(\s*$/, ''); if (voor) out.push(Object.assign({}, r, { t: voor }));
      out.push({ wortel: nx.frac }); out.push(Object.assign({}, na, { t: na.t.replace(/^\s*\)/, '') })); i += 2;
    } else out.push(r); }
  return out; };
// Geen los kort woord, teken of haakje op een nieuwe regel: harde spaties
const NB = '\u00a0';
const EENH = '(?:N|m|s|kg|g|mg|J|kJ|W|kW|V|mV|kV|A|mA|Ω|°C|K|Pa|hPa|kPa|bar|C|nC|µC|T|u|eV|MeV|keV|%|cm|mm|km|dm|ml|mL|L|h|min|Hz|mol|N/m|m/s|N/kg|N/C|V/m|km/h|m²|m³|cm²|cm³)';
const RE_EENH = new RegExp('([\\d⁰¹²³⁴⁵⁶⁷⁸⁹]) (?=' + EENH + '[²³]?(?![\\wÀ-ÿ]))', 'g');
const zonderWees = rs => {
  if (!Array.isArray(rs) || !rs.length) return rs;
  const uit = rs.map(r => (r && typeof r.t === 'string') ? Object.assign({}, r, { t: r.t.replace(RE_EENH, '$1' + NB).replace(/(\d) · (?=10)/g, '$1' + NB + '·' + NB).replace(/ ([)\]:;?!%])/g, NB + '$1').replace(/(\S) = (\S{1,8})(?=[\s.,;)]|$)/g, '$1' + NB + '=' + NB + '$2').replace(/^ = /, NB + '=' + NB).replace(/ (\S{1,8})(?=\n)/g, NB + '$1').replace(/ (-|–)(?=\S+$)/, NB + '$1') }) : r);
  // laatste spatie van de alinea hard maken als het laatste stuk kort is
  // vóór een <br>: geen los kort woord op de regel
  for (let i = 0; i < uit.length - 1; i++) if (uit[i + 1] && uit[i + 1].br && uit[i] && typeof uit[i].t === 'string') uit[i] = Object.assign({}, uit[i], { t: uit[i].t.replace(/ (\S{1,8})$/, NB + '$1') });
  // de laatste spaties hard maken tot het slot minstens 12 tekens telt (hoogstens 2 spaties)
  let rest = 0, keer = 0;
  for (let i = uit.length - 1; i >= 0 && keer < 3; i--) {
    const r = uit[i]; if (!r || typeof r.t !== 'string') return uit;
    let t = r.t;
    while (keer < 3) {
      const k = t.lastIndexOf(' ');
      if (k < 0) break;
      if (rest + (t.length - k - 1) >= 12 && keer > 0) { uit[i] = Object.assign({}, r, { t }); return uit; }
      if (rest + (t.length - k - 1) > 24) { uit[i] = Object.assign({}, r, { t }); return uit; }
      t = t.slice(0, k) + NB + t.slice(k + 1); keer++;
      if (rest + (t.length - k - 1) >= 12) { uit[i] = Object.assign({}, r, { t }); return uit; }
    }
    uit[i] = Object.assign({}, r, { t });
    rest += t.length;
  }
  return uit;
};

// Rustig: "A / B" in formules wordt een echte breuk met horizontale breukstreep; bij een omvorming met
// meerdere breuken komt elke stap (→) op een eigen regel.
const BR_NUM = '\\d+(?:,\\d+)?(?: · 10(?:[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+|\u0003[^\u0004]*\u0004))?';
const BR_UNIT = '(?:[A-Za-zΩµ°]+(?:/[A-Za-z]+)?[²³]?)';
const BR_VAR = '(?:Δ?[A-Za-z](?:\u0001[^\u0002]+\u0002)?)';
const BR_FAC = `(?:${BR_NUM}(?: ${BR_UNIT})?|${BR_VAR})`;
const BR_TERM = `${BR_FAC}(?: · ${BR_FAC})*`;
const BR_RE = new RegExp(`(?<![\\wΔ,\u0002])(${BR_TERM}) / (${BR_TERM})(?![\\w\u0001])`, 'g');
const breuken = rs => {
  if (!RUSTIG || !Array.isArray(rs) || !rs.some(r => r && typeof r.t === 'string' && r.t.includes(' / '))) return rs;
  let s = ''; const attr = []; const obj = {};
  rs.forEach((r, i) => {
    if (!r || typeof r.t !== 'string' || r.frac || r.wortel || r.br) { obj[s.length] = r; s += '\u0005'; attr.push(null); return; }
    const a = { b: r.b, i: r.i };
    const t = r.sub ? '\u0001' + r.t + '\u0002' : r.sup ? '\u0003' + r.t + '\u0004' : r.t;
    for (const c of t) { s += c; attr.push(a); }
  });
  const naarRuns = (lo, hi) => { const out = []; let cur = null, mode = null;
    for (let k = lo; k < hi; k++) { const c = s[k];
      if (c === '\u0005') { out.push(obj[k]); cur = null; continue; }
      if (c === '\u0001') { mode = 'sub'; cur = null; continue; } if (c === '\u0003') { mode = 'sup'; cur = null; continue; }
      if (c === '\u0002' || c === '\u0004') { mode = null; cur = null; continue; }
      const a = attr[k] || {};
      if (!cur || cur.b !== a.b || cur.i !== a.i) { cur = { t: '', b: a.b, i: a.i, ...(mode ? { [mode]: true } : {}) }; out.push(cur); }
      cur.t += c; }
    return out; };
  const uit = []; let last = 0, m, n = 0; BR_RE.lastIndex = 0;
  while ((m = BR_RE.exec(s))) {
    uit.push(...naarRuns(last, m.index));
    { const v = uit[uit.length - 1]; if (v && typeof v.t === 'string') v.t = v.t.replace(/ $/, '\u00a0'); }   // breuk niet los van het =-teken
    const a0 = m.index, a1 = a0 + m[1].length, b0 = a1 + 3, b1 = b0 + m[2].length;
    uit.push({ frac: { t: naarRuns(a0, a1), n: naarRuns(b0, b1) } }); n++; last = b1;
  }
  if (!n) return rs;
  uit.push(...naarRuns(last, s.length));
  if (n < 2) return uit;
  const met = []; uit.forEach(r => { if (r && typeof r.t === 'string' && !r.sub && !r.sup && r.t.includes(' → ')) {
      r.t.split(' → ').forEach((p, k) => { if (k) met.push({ br: true }, { t: '→ ', b: r.b, i: r.i }); if (p) met.push({ ...r, t: p }); }); }
    else met.push(r); });
  return met; };
const runs = (rs, extra = {}) => wortels(zonderWees(breuken(rs || []))).map(r => r.wortel ? new OMath({ children: [new MathRadical({ children: [new MathFraction({ numerator: mathKids(r.wortel.t), denominator: mathKids(r.wortel.n) })] })] }) : r.frac ? new OMath({ children: [new MathFraction({ numerator: mathKids(r.frac.t), denominator: mathKids(r.frac.n) })] }) : r.br ? new TextRun({ break: 1 }) :
  new TextRun({ text: r.t, bold: r.b || extra.bold, italics: r.i || extra.italics, subScript: r.sub, superScript: r.sup, font: extra.font || SERIF, size: r.kl ? 17 : extra.size || FS || undefined, color: r.kl ? '5B6673' : extra.color }));
const metBreuk = rs => Array.isArray(rs) && breuken(rs).some(r => r && (r.frac || r.wortel));
const par = (rs, o = {}) => new Paragraph({ spacing: metBreuk(rs) ? { before: 60, after: 140 } : RUSTIG ? { after: FS ? 80 : 120, line: FS ? 300 : 324 } : { after: 100, line: 312 }, ...o, children: Array.isArray(rs) && (rs[0] instanceof TextRun || rs[0] instanceof OMath) ? rs : runs(rs, o.run || {}) });

function doos(kinderen, { fill = 'FFFFFF', rand = NAVY, links = 24, stijl = BorderStyle.SINGLE, alle = 'D9D6CC', marge } = {}) {
  const b = { style: stijl, size: 4, color: alle };
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W],
    rows: [new TableRow({ cantSplit: true, children: [new TableCell({ width: { size: W, type: WidthType.DXA },
      shading: { fill, type: ShadingType.CLEAR, color: 'auto' }, margins: marge || (RUSTIG ? { top: 160, bottom: 160, left: 160, right: 160 } : { top: 100, bottom: 100, left: 180, right: 180 }),
      borders: { top: b, bottom: b, right: b, left: { style: BorderStyle.SINGLE, size: links, color: rand } }, children: kinderen })] })] });
}
const ruimte = (pt = 3) => RUSTIG ? new Paragraph({ spacing: { before: 0, after: 0, line: pt * 20, lineRule: 'exact' }, children: [] }) : new Paragraph({ spacing: { after: 60 }, children: [] });
const icoon = (naam, px = 14) => { const p = '/home/claude/word/beeld/' + naam + '.png'; return fs.existsSync(p) ? [new ImageRun({ type: 'png', data: fs.readFileSync(p), transformation: { width: px, height: px }, altText: { title: naam, description: naam, name: naam } }), new TextRun({ text: ' ', size: 17 })] : []; };
// schaal als aanpasbare tekst met een lijntje van precies 1 cm
const SCHAAL_PNG = fs.readFileSync(__dirname + '/schaal_1cm.png');
const schaalPar = (t, links) => new Paragraph({ alignment: links ? undefined : AlignmentType.CENTER, keepNext: false, spacing: { before: 40, after: 120 }, children: [
  new ImageRun({ type: 'png', data: SCHAAL_PNG, transformation: { width: 37.795, height: 11.5 }, altText: { title: 'schaallijn 1 cm', description: '1 cm', name: 'schaal' } }),
  new TextRun({ text: '  ' + t, font: SANS, size: 18 })] });
const klein = (g, f) => { const oud = FS; FS = g; try { return f(); } finally { FS = oud; } };
// kolombreedtes volgens de inhoud: ruime kolommen, Word laat de tekst teruglopen
const kolommen = (rows, nk, tot) => { if (!RUSTIG) return Array.from({ length: nk }, () => Math.floor(tot / nk));
  const lg = Array.from({ length: nk }, (_, k) => Math.max(4, ...rows.map(r => Math.min(60, (r[k] || []).map(x => x.t || (x.frac ? 'xxxx' : '')).join('').length))));
  const woord = Array.from({ length: nk }, (_, k) => Math.max(...rows.map(r => Math.max(0, ...(r[k] || []).map(x => x.t || '').join('').split(/\s+/).map(w => w.length)))));
  const som = lg.reduce((a, b) => a + b, 0); let ws = lg.map((l, k) => Math.max(tot * 0.12, 115 * woord[k] + 420, tot * l / som));
  const f = tot / ws.reduce((a, b) => a + b, 0); ws = ws.map(w => Math.floor(w * f)); ws[nk - 1] += tot - ws.reduce((a, b) => a + b, 0); return ws; };

function inKader(b, ctx) { const o = ctx.inKader; ctx.inKader = true; try { return blokken(b, ctx); } finally { ctx.inKader = o; } }
function blokken(items, ctx) {
  const out = [];
  const BIJ = ['fig', 'def', 'vb', 'kader', 'verd', 'denk', 'table', 'ul', 'ol', 'vgl', ...(RUSTIG ? ['oef', 'tool'] : [])];
  items.forEach((it, ix) => {
    const nx = items[ix + 1] || {};
    const kijkNa = nx.type === 'p' && /kijk/.test(nx.cls || '');
    const samen = ctx.houdSamen && ix < items.length - 1;   // oefening: niet over twee pagina's
    switch (it.type) {
      case 'p': if (RUSTIG && it.runs && it.runs[0] && /^(Uitgewerkt voorbeeld|Voorbeeld)/.test(it.runs[0].t || '')) { out.push(new Paragraph({ keepNext: true, keepLines: true, spacing: { before: 180, after: 100, line: 324 }, children: [...icoon('potlood'), ...runs(it.runs)] })); ctx.eersteNaKop = false; break; }
        { const tk = (it.runs || []).map(r => r.t || '').join('').trim(), inleiding = /[:?]$/.test(tk) || tk.length <= 120;
          out.push(par(it.runs, (samen || (BIJ.includes(nx.type) && inleiding) || kijkNa || /kijk-v/.test(it.cls || '') || ctx.eersteNaKop) ? { keepNext: true, keepLines: true } : { keepLines: true })); ctx.eersteNaKop = false; break; }
      case 'h3': out.push(new Paragraph({ heading: kopNiv(3), keepNext: true, children: [new TextRun({ text: it.t })] })); break;
      case 'h4': out.push(new Paragraph({ heading: kopNiv(4), keepNext: true, children: [new TextRun({ text: it.t })] })); break;
      case 'ul': {
        const ref0 = ctx.doelen ? 'vink' : 'bol', check = li => li[0] && /^☐ /.test(li[0].t || '');   // checklist: één vakje, geen bolletje ervoor
        it.items.forEach((li, k) => { let ref = ref0; if (check(li)) { ref = 'vink'; li = [{ ...li[0], t: li[0].t.slice(2) }, ...li.slice(1)]; } out.push(new Paragraph({ keepLines: true, keepNext: (it.items.length <= 8 && k < it.items.length - 1) || samen, numbering: { reference: ref, level: 0 }, spacing: metBreuk(li) ? { before: 40, after: 100 } : { after: RUSTIG ? 60 : 60, line: RUSTIG ? (FS ? 290 : 312) : 300 }, children: runs(li) })); });
        break; }
      case 'ol': {
        const inst = ++lijstInstantie;
        it.items.forEach((li, k) => out.push(new Paragraph({ keepLines: true, keepNext: (it.items.length <= 8 && k < it.items.length - 1) || samen || (ctx.houdSamen && k < it.items.length - 1), numbering: { reference: it.letters ? 'letter' : 'cijfer', level: 0, instance: inst }, spacing: metBreuk(li) ? { before: 40, after: 100 } : { after: 60, line: 300 }, children: runs(li) })));
        break; }
      case 'table': {
        const nk = Math.max(...it.rows.map(r => r.length));
        if (nk > 2 || it.grid) {   // echte tabel met rasterlijnen; eerste rij als kop
          const rand = { style: BorderStyle.SINGLE, size: 4, color: 'B8C2CC' };
          const TW = ctx.inKader && RUSTIG ? W - 340 : W;   // in een kader: binnen de marges
          const vast = it.kol ? it.kol.split(' ').map(Number) : null;   // data-kol="36 32 32": vaste breedtes in %
          const ws = vast ? vast.map(x => Math.floor(TW * x / 100)) : kolommen(it.rows, nk, TW); if (RUSTIG) out.push(new Paragraph({ keepNext: true, spacing: { before: 0, after: 0, line: 200, lineRule: 'exact' }, children: [] }));   // ruimte vóór de tabel, vast aan de kop erboven
          
          const cellen = ri => { const sp = (it.span || [])[ri] || [], c = []; let k = 0; it.rows[ri].forEach((_, i) => { const n = Math.min(sp[i] || 1, nk - k); if (n < 1) return; c.push([ws.slice(k, k + n).reduce((a, b) => a + b, 0), i, n]); k += n; }); while (k < nk) { c.push([ws[k], c.length, 1]); k++; } return c; };
          out.push(new Table({ width: { size: TW, type: WidthType.DXA }, columnWidths: ws,
            rows: it.rows.map((r, ri) => new TableRow({ cantSplit: true, tableHeader: ri === 0, children: cellen(ri).map(([w, k, sp]) => new TableCell({ width: { size: w, type: WidthType.DXA }, columnSpan: sp > 1 ? sp : undefined,
              borders: { top: rand, bottom: rand, left: rand, right: rand }, shading: ri === 0 ? { type: ShadingType.CLEAR, fill: 'E8EEF4', color: 'auto' } : undefined,
              margins: RUSTIG ? { top: 120, bottom: 120, left: 160, right: 160 } : { top: 30, bottom: 30, left: 70, right: 70 }, children: [new Paragraph({ spacing: RUSTIG ? { after: 0, line: 300 } : undefined, keepNext: ri < it.rows.length - 1 && (it.rows.length <= 8 || ri === 0), children: runs(r[k] || [], Object.assign({ size: RUSTIG ? 18 : 19 }, ri === 0 ? { bold: true, color: NAVY } : {})) })] })) })) }));
          out.push(RUSTIG ? ruimte(10) : ruimte()); break;
        }
        const ws = RUSTIG ? kolommen(it.rows.map(x => x.slice(0, 2)), 2, W) : [1900, W - 1900]; if (RUSTIG) out.push(new Paragraph({ keepNext: true, spacing: { before: 0, after: 0, line: 200, lineRule: 'exact' }, children: [] }));   // ruimte vóór de tabel, vast aan de kop erboven
          
        out.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: ws,
          rows: it.rows.map((r, ri) => new TableRow({ cantSplit: true, children: r.slice(0, 2).map((c, k) => new TableCell({ width: { size: ws[k], type: WidthType.DXA },
            borders: { top: geen, bottom: geen, left: geen, right: geen },
            margins: RUSTIG ? { top: 120, bottom: 120, left: 160, right: 160 } : { top: 20, bottom: 20, left: 60, right: 60 }, children: [new Paragraph({ spacing: RUSTIG ? { after: 0, line: 300 } : undefined, keepNext: ri < it.rows.length - 1 && (it.rows.length <= 8 || ri === 0), children: runs(c, Object.assign(RUSTIG ? { size: 18 } : {}, k === 0 ? { bold: true, color: NAVY } : {})) })] })) })) }));
        out.push(RUSTIG ? ruimte(10) : ruimte()); break; }
      case 'fig': {
        const f = ctx.figs[it.i];
        if (it.liggend) {   // aparte liggende pagina, zo groot mogelijk
          const sch = Math.min(1000 / f.w, 600 / f.h);
          out.push({ __liggend: [new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 60 }, children: [new ImageRun({ type: 'png', data: fs.readFileSync(f.f), transformation: { width: Math.round(f.w * sch), height: Math.round(f.h * sch) }, altText: { title: 'figuur', description: (it.cap || []).map(r => r.t || '').join(''), name: 'figuur' } })] }),
            new Paragraph({ alignment: AlignmentType.CENTER, children: runs(it.cap, { size: 19, color: DIM }) })] });
          break; }
        // tekening op schaal: 20 eenheden = 0,5 cm op papier (1 cm = 37,8 px bij 96 dpi)
        if (f.opschaal && f.vbw) { const k = 0.5 * 37.795 / 20; f.w = f.vbw * k; f.h = f.vbh * k; }
        if (f.foto) {   // foto: 7,5 cm breed, hoogstens 6 cm hoog
          const cm = 37.795, k = Math.min(7.5 * cm / f.w, 6 * cm / f.h);
          out.push(new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 120, after: 60 }, children: [new ImageRun({ type: 'jpg', data: fs.readFileSync(f.f), transformation: { width: Math.round(f.w * k), height: Math.round(f.h * k) }, altText: { title: 'foto', description: (it.cap || []).map(r => r.t || '').join(''), name: 'foto' } })] }));
          out.push(new Paragraph({ alignment: AlignmentType.CENTER, keepLines: true, keepNext: samen, spacing: { after: 160, line: 250 }, children: runs(it.cap, { size: 16, color: DIM }) }));
          break; }
        const maxw = 590; let sch = (f.opschaal && f.vbw) ? 1 : Math.min(1, maxw / f.w);
        if (RUSTIG && !(f.opschaal && f.vbw)) {   // standaard 8–11 cm breed, hoogstens 11 cm hoog; brede detailfiguren tot de volle breedte
          const cm = 37.795, breed = f.w / f.h >= 2.2 && f.w > 11 * cm, doel = breed ? Math.min(f.w, 17 * cm) : Math.min(Math.max(f.w, 8 * cm), 11 * cm);
          sch = Math.min(doel / f.w, 11 * cm / f.h, f.w < 5 * cm ? 1.6 : 9); }
        if (RUSTIG && it.vol) { const cm = 37.795; sch = Math.min(16 * cm / f.w, 12 * cm / f.h); }   // figuur.vol (bv. conceptcartoon): volle breedte, tekst leesbaar
        out.push(new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: RUSTIG ? { before: 180, after: 80 } : { before: 120, after: 40 },
          children: [new ImageRun({ type: 'png', data: fs.readFileSync(f.f), transformation: { width: Math.round(f.w * sch), height: Math.round(f.h * sch) }, altText: { title: 'figuur', description: (it.cap || []).map(r => r.t || '').join(''), name: 'figuur' } })] }));
        if (f.schaal) out.push(schaalPar(f.schaal));
        out.push(new Paragraph({ alignment: RUSTIG ? AlignmentType.CENTER : undefined, keepNext: kijkNa || samen, keepLines: true, spacing: { after: kijkNa ? 80 : RUSTIG ? 180 : 200, line: RUSTIG ? 260 : undefined }, children: runs(it.cap, { size: RUSTIG ? 17 : 19, color: DIM }) }));
        break; }
      case 'tool': out.push(new Paragraph({ spacing: RUSTIG ? { before: 60, after: 120 } : { after: 100 }, children: [new TextRun({ text: 'Online: ', font: SANS, size: RUSTIG ? 17 : 19, color: DIM }), new ExternalHyperlink({ link: it.href.replace('file:///home/claude/toolswetenschappen/', 'https://wrldbkr-a11y.github.io/Toolswetenschappen/'), children: [new TextRun({ text: it.t, style: 'Hyperlink', font: SANS, size: RUSTIG ? 17 : 19 })] }), ...(toolNaam(it.href) ? [new TextRun({ text: ` · op Leerplek wetenschappen: tool${NB}«${toolNaam(it.href).replace(/ (?=\S+$)/, NB)}»`, font: SANS, size: RUSTIG ? 17 : 19, color: DIM })] : [])] })); break;
      case 'vgl': out.push(new Paragraph({ tabStops: [{ type: TabStopType.CENTER, position: W / 2 }, { type: TabStopType.RIGHT, position: W }], spacing: { before: 120, after: 160 },
        children: [new TextRun({ text: '\t', font: SERIF }), ...runs(it.runs, { size: 26 }), new TextRun({ text: '\t' + it.n, font: SERIF, color: DIM })] })); break;
      case 'def': if (RUSTIG) out.push(ruimte(4));
        out.push(doos([new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: it.kop, bold: true, font: SANS, color: it.wet ? '8A2B2B' : NAVY, size: RUSTIG ? 19 : 20 })] }), ...(RUSTIG ? klein(19, () => inKader(it.body, ctx)) : inKader(it.body, ctx))],
        RUSTIG ? { fill: 'F7F9FB', rand: it.wet ? '8A2B2B' : NAVY, links: 18, alle: 'D5DDE5' } : { fill: 'FFFFFF', rand: it.wet ? '8A2B2B' : NAVY })); out.push(RUSTIG ? ruimte(10) : ruimte()); break;
      case 'vb': out.push(doos([new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: it.kop, bold: true, font: SANS, size: 20 })] }), ...inKader(it.body, ctx)], { fill: 'F6F5F1', rand: 'B8B3A3', links: 4 })); out.push(RUSTIG ? ruimte(10) : ruimte()); break;
      case 'kader': if (RUSTIG && /^Voorbeeld/i.test(it.kop || '')) {   // voorbeeld: geen kader, alleen een dunne lijn links en een potloodje
          const geen = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
          out.push(ruimte(4));
          out.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W], rows: [new TableRow({ cantSplit: true, children: [new TableCell({ width: { size: W, type: WidthType.DXA }, margins: { top: 40, bottom: 40, left: 200, right: 0 },
            borders: { top: geen, bottom: geen, right: geen, left: { style: BorderStyle.SINGLE, size: 12, color: 'B7C0C8' } },
            children: [new Paragraph({ spacing: { after: 60 }, children: [...icoon('potlood'), new TextRun({ text: it.kop, bold: true, font: SANS, color: '4F6475', size: 19 })] }), ...inKader(it.body, ctx)] })] })] }));
          out.push(ruimte(10)); break; }
        if (RUSTIG) out.push(new Paragraph({ keepNext: true, spacing: { before: 0, after: 0, line: 80, lineRule: 'exact' }, children: [] }));   // kop + kader samen
        out.push(doos([new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: it.kop, bold: true, font: SANS, color: NAVY, size: RUSTIG ? 19 : 20 })] }), ...(RUSTIG ? klein(19, () => inKader(it.body, ctx)) : inKader(it.body, ctx))],
        RUSTIG ? { fill: 'F7F9FB', rand: NAVY, links: 18, alle: 'D5DDE5' } : { fill: 'EAEFF5' })); out.push(RUSTIG ? ruimte(10) : ruimte()); break;
      case 'verd': out.push(doos([new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: it.kop.toUpperCase(), bold: true, font: SANS, color: '6B5D33', size: 18 })] }), ...inKader(it.body, ctx)], { fill: 'FBF8F0', rand: '8A7F63', stijl: BorderStyle.DASHED, alle: '8A7F63', links: 4 })); out.push(RUSTIG ? ruimte(10) : ruimte()); break;
      case 'denk': {
        if (it.test) {   // Test jezelf: het checkmoment voor het lesdoel, eigen label, geen nummer
          ctx.bijlage.push({ soort: 'test', it });
          out.push(ruimte(4));
          out.push(doos([new Paragraph({ spacing: { after: 40 }, children: [new TextRun({ text: '✓ Test jezelf', bold: true, font: SANS, color: '1E293B', size: 18 })] }),
            klein(19, () => par(it.vraag)), new Paragraph({ children: [new TextRun({ text: 'Antwoord zonder in je cursus te kijken. De antwoorden staan online in de cursus.', italics: true, font: SERIF, size: 17, color: '7A848E' })] })],
            { fill: 'FFFFFF', rand: '334155', links: 18, alle: 'CBD5E1', marge: { top: 120, bottom: 120, left: 160, right: 160 } })); out.push(ruimte(10)); break; }
        const nr = ++ctx.denk; ctx.bijlage.push({ soort: 'denk', nr, it });
        const hint = META.geenBijlage ? 'Denk eerst zelf na. De redenering staat online in de cursus.' : 'Denk eerst zelf na. De redenering staat in de bijlage achteraan.';
        if (RUSTIG) { const zacht = 'E3E6EA';   // ingetogen: wit, dunne grijze rand, klein lampje; De basis blijft het anker
          const lamp = '/home/claude/word/beeld/lamp.png';
          out.push(ruimte(4));
          out.push(doos([new Paragraph({ spacing: { after: 40 }, children: [...(fs.existsSync(lamp) ? [new ImageRun({ type: 'png', data: fs.readFileSync(lamp), transformation: { width: 14, height: 14 }, altText: { title: 'lampje', description: 'denkvraag', name: 'lampje' } }), new TextRun({ text: ' ', size: 17 })] : []),
              new TextRun({ text: `Denkvraag ${nr}`, bold: true, font: SANS, color: '6B7580', size: 17 })] }),
            klein(19, () => par(it.vraag)), ...(it.zin && it.zin.length ? [klein(19, () => par(it.zin))] : []), new Paragraph({ children: [new TextRun({ text: it.kijk ? hint.replace('De redenering staat', 'Het antwoord staat') : hint, italics: true, font: SERIF, size: 17, color: '7A848E' })] })],
            { fill: 'FFFFFF', rand: zacht, links: 4, alle: zacht, marge: { top: 120, bottom: 120, left: 160, right: 160 } })); out.push(ruimte(10)); break; }
        out.push(doos([new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: `DENKVRAAG ${nr}`, bold: true, font: SANS, color: '9A5B00', size: 18 })] }),
          par(it.vraag), new Paragraph({ children: [new TextRun({ text: hint, italics: true, font: SERIF, size: 19, color: DIM })] })],
          { fill: 'FFF4D6', rand: '9A5B00', alle: 'F2D9A0' })); out.push(ruimte()); break; }
      case 'oef': {
        ctx.bijlage.push({ soort: 'oef', it });
        out.push(new Paragraph({ keepNext: true, spacing: { before: 200, after: 60 }, children: [new TextRun({ text: `Oefening ${it.nr} · ${it.titel}`, bold: true, font: SANS, color: NAVY, size: RUSTIG ? 21 : 22 }),
          ...(it.plan ? [new TextRun({ text: `   [${{ kern: 'in de klas · kern', klas: 'in de klas', thuis: 'thuis', extra: 'extra · wie klaar is', toets: 'toets / examen', basis: 'snelle zelftest' }[it.plan]}${it.lpd ? ' · ' + it.lpd : ''}]`, bold: true, font: SANS, color: '7C3AED', size: 18 })] : [])] }));
        // rustig: een smalle, niet te hoge tekening op schaal (≤ 8,5 cm breed, ≤ 7 cm hoog) komt rechts naast de tekst, met tekstomloop (geen tabel)
        const fi = it.body.findIndex(b => b.type === 'fig'), ff = fi >= 0 ? ctx.figs[it.body[fi].i] : null;
        const nFig = it.body.filter(b => b.type === 'fig').length, cmE = 360000;
        if (RUSTIG && ff && nFig === 1 && ff.opschaal && ff.vbw && ff.vbw * 0.5 / 20 <= 8.5 && ff.vbh * 0.5 / 20 <= 7) {   // hogere tekeningen staan gecentreerd op een eigen regel (verspringt niet)
          const wcm = ff.vbw * 0.5 / 20, hcm = ff.vbh * 0.5 / 20, kpx = 37.795;
          const titel = out[out.length - 1];
          out.pop();
          out.push(new Paragraph({ keepNext: true, spacing: { before: 200, after: 60 }, children: [
            new ImageRun({ type: 'png', data: fs.readFileSync(ff.f), transformation: { width: Math.round(wcm * kpx), height: Math.round(hcm * kpx) },
              floating: { horizontalPosition: { relative: HorizontalPositionRelativeFrom.MARGIN, align: HorizontalPositionAlign.RIGHT },
                verticalPosition: { relative: VerticalPositionRelativeFrom.PARAGRAPH, offset: 0 }, allowOverlap: false, lockAnchor: true,
                wrap: { type: TextWrappingType.SQUARE, side: TextWrappingSide.LEFT }, margins: { left: 0.3 * cmE, bottom: 0.2 * cmE } },
              altText: { title: 'figuur', description: 'tekening op schaal', name: 'figuur' } }),
            new TextRun({ text: `Oefening ${it.nr} · ${it.titel}`, bold: true, font: SANS, color: NAVY, size: 21 }),
            ...(it.plan ? [new TextRun({ text: `   [${{ kern: 'in de klas · kern', klas: 'in de klas', thuis: 'thuis', extra: 'extra · wie klaar is', toets: 'toets / examen', basis: 'snelle zelftest' }[it.plan]}${it.lpd ? ' · ' + it.lpd : ''}]`, bold: true, font: SANS, color: '7C3AED', size: 18 })] : [])] }));
          const rest = it.body.filter((b, k) => k !== fi && !(k === fi + 1 && b.type === 'p' && !(b.runs || []).length));
          if (ff.schaal) out.push(schaalPar(ff.schaal, true));
          const oud = ctx.houdSamen; ctx.houdSamen = true; out.push(...blokken(rest, ctx)); ctx.houdSamen = oud;
          out.push(new Paragraph({ spacing: { before: 0, after: 0 }, children: [new TextRun({ text: '§§WISSEN§§', size: 2 })] }));   // wordt een regeleinde 'onder de tekening' (w:clear=all)
          break;
        }
        const kort = it.body.reduce((n, b) => n + (b.items ? b.items.length : b.type === 'fig' ? 6 : 1), 0) <= 12;   // lange oefening mag splitsen: anders verspringt alles
        const oud = ctx.houdSamen; ctx.houdSamen = kort; out.push(...blokken(it.body, ctx)); ctx.houdSamen = oud; break; }
      default: break;
    }
  });
  return out;
}

const kids = [];
if (J && META.voorblad && fs.existsSync(META.voorblad)) {
  kids.push({ __voorblad: [new Paragraph({ spacing: { before: 0, after: 0 }, children: [new ImageRun({ type: 'png', data: fs.readFileSync(META.voorblad), transformation: { width: 794, height: 1123 },
    floating: { horizontalPosition: { relative: HorizontalPositionRelativeFrom.PAGE, offset: 0 }, verticalPosition: { relative: VerticalPositionRelativeFrom.PAGE, offset: 0 }, wrap: { type: TextWrappingType.NONE }, behindDocument: true },
    altText: { title: 'voorblad', description: 'Voorblad van de cursus ' + META.titel, name: 'voorblad' } })] })] });
}
if (J) {
  const KL = J.kleur.replace('#', ''), geen0 = { style: BorderStyle.SINGLE, size: 4, color: 'E2E8F0' }, rl = { top: geen0, bottom: geen0, left: geen0, right: geen0 };
  kids.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W], rows: [new TableRow({ children: [new TableCell({ width: { size: W, type: WidthType.DXA }, borders: rl,
    shading: { fill: KL, type: ShadingType.CLEAR, color: 'auto' }, margins: { top: 900, bottom: 700, left: 500, right: 500 }, children: [
      new Paragraph({ spacing: { after: 120 }, children: [new TextRun({ text: META.boven, font: SANS, bold: true, color: 'FFFFFF', size: 24, characterSpacing: 30 })] }),
      new Paragraph({ spacing: { after: 160 }, children: [new TextRun({ text: META.titel, font: SANS, bold: true, color: 'FFFFFF', size: 80 })] }),
      new Paragraph({ children: [new TextRun({ text: 'Cursus voor het hele schooljaar', font: SERIF, color: 'FFFFFF', size: 28 })] })] })] })] }));
  kids.push(new Paragraph({ spacing: { after: 500 }, children: [] }));
  const n = J.themas.length, cw = Math.floor(W / n);
  kids.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: Array(n).fill(cw), borders: { top: geen0, bottom: geen0, left: geen0, right: geen0, insideHorizontal: geen0, insideVertical: geen0 },
    rows: [new TableRow({ children: J.themas.map(T => new TableCell({ width: { size: cw, type: WidthType.DXA }, borders: rl, margins: { left: 80, right: 80 }, children: [
      new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: 'png', data: fs.readFileSync(T.icoon), transformation: { width: 84, height: 84 }, altText: { title: T.titel, description: T.titel, name: T.titel } })] }),
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 60 }, children: [new TextRun({ text: T.nr, font: SANS, bold: true, color: KL, size: 19 })] }),
      new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: T.titel, font: SANS, size: 20 })] })] })) })] }));
  kids.push(new Paragraph({ spacing: { after: 500 }, children: [] }));
  kids.push(par([{ t: META.intro }]));
  kids.push(new Paragraph({ spacing: { before: 700 }, children: [new TextRun({ text: 'Naam: ______________________________     Klas: ________', font: SANS, size: 22 })] }));
  kids.push(new Paragraph({ spacing: { before: 900, after: 60 }, children: [new TextRun({ text: 'Gemaakt door de vakgroep wetenschappen · Maria Assumpta Lyceum · ontwikkeld met hulp van AI', font: SANS, size: 17, color: DIM })] }));
  kids.push(new Paragraph({ children: [new TextRun({ text: 'Licentie: CC BY-NC-SA 4.0. Je mag dit materiaal gebruiken en aanpassen, niet commercieel, met naamsvermelding en onder dezelfde licentie.', font: SANS, size: 17, color: DIM })] }));
  // ---------- inhoudstafel meteen na de titelpagina (makkelijk te vinden)
  kids.push(new Paragraph({ children: [new PageBreak()] }));
  kids.push(new Paragraph({ spacing: { after: 200 }, children: [new TextRun({ text: 'Inhoud', font: SANS, bold: true, size: 32, color: NAVY })] }));
  kids.push(new TableOfContents('Inhoud', { hyperlink: true, headingStyleRange: '1-2' }));
  var TOC_GEDAAN = true;
  // ---------- Zo werkt deze cursus
  const T2 = (t, o = {}) => new TextRun({ text: t, font: SANS, ...o });
  const kopZW = t => new Paragraph({ keepNext: true, spacing: { before: 280, after: 120 }, children: [T2(t, { bold: true, size: 26, color: KL })] });
  const tekst = (t, o = {}) => new Paragraph({ spacing: RUSTIG ? { after: 120, line: 324 } : { after: 100, line: 300 }, children: [new TextRun({ text: t, font: SERIF, size: RUSTIG ? 20 : 22, ...o })] });
  const rand0 = { style: BorderStyle.SINGLE, size: 4, color: 'C9CFD6' }, rr = { top: rand0, bottom: rand0, left: rand0, right: rand0 };
  const tabelZW = (ws, kop, rijen) => new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: ws, rows: [
    new TableRow({ tableHeader: true, children: kop.map((k, i) => new TableCell({ width: { size: ws[i], type: WidthType.DXA }, borders: rr, shading: { fill: 'E7EBF0', type: ShadingType.CLEAR, color: 'auto' }, margins: { top: 60, bottom: 60, left: 100, right: 100 }, children: [new Paragraph({ children: [T2(k, { bold: true, size: 20 })] })] })) }),
    ...rijen.map(r => new TableRow({ cantSplit: true, children: r.map((c, i) => new TableCell({ width: { size: ws[i], type: WidthType.DXA }, borders: rr, margins: { top: 60, bottom: 60, left: 100, right: 100 },
      children: [new Paragraph({ children: i === 0 ? [T2(c, { bold: true, size: 20 })] : [new TextRun({ text: c, font: SERIF, size: 20 })] })] })) }))] });
  kids.push(new Paragraph({ children: [new PageBreak()] }));
  kids.push(new Paragraph({ spacing: { after: 120 }, children: [T2('Zo werkt deze cursus', { bold: true, size: 40, color: '1D2A36' })] }));
  kids.push(tekst('Je leert met drie onderdelen. Elk onderdeel heeft een eigen taak. Gebruik ze samen.'));
  kids.push(tabelZW([2000, 3700, W - 5700], ['Onderdeel', 'Wat vind je er?', 'Wanneer gebruik je het?'], [
    ['Deze cursus (papier)', 'Alle leerstof, uitgewerkte voorbeelden en oefeningen. Dit is je naslagwerk.', 'In de les en thuis: lezen, markeren, oefeningen maken in je schrift.'],
    ['De online cursus', 'Dezelfde leerstof, plus figuren die bewegen, denkvragen met het antwoord en de oplossingen van de oefeningen.', 'Na de les: je antwoorden verbeteren en figuren uitproberen (eerst voorspellen, dan proberen, dan verklaren).'],
    ['De tools', 'Oefenen met meteen feedback. Je krijgt telkens nieuwe opgaven.', 'Tijdens het jaar en voor de toets: oefenen tot het lukt.']]));
  kids.push(tekst('Je vindt de online cursus en de tools op Leerplek wetenschappen. De oplossingen staan online. Ze openen met het codewoord dat je van je leerkracht krijgt.', { size: 20, color: DIM }));
  { const qr = require('path').join(__dirname, 'qr_leerplek.png');
    if (fs.existsSync(qr)) {
      kids.push(new Paragraph({ spacing: { before: 120, after: 60 }, children: [new ImageRun({ type: 'png', data: fs.readFileSync(qr), transformation: { width: 110, height: 110 }, altText: { title: 'QR-code', description: 'QR-code naar Leerplek wetenschappen', name: 'qr' } })] }));
      kids.push(tekst('Scan de code of ga naar wrldbkr-a11y.github.io/Toolswetenschappen. Zie je in de cursus \u25B6 Oefen in de tool …? Kies op Leerplek wetenschappen je richting en je jaar. Klik dan op de tool met die naam. De online cursus heeft dezelfde leerstof als deze papieren cursus: niets meer, niets minder.', { size: 20 }));
    } }
  kids.push(kopZW('Zo is elk deel opgebouwd'));
  kids.push(tabelZW([2400, W - 2400], ['Onderdeel', 'Wat doe je ermee?'], [
    
    
    ['De basis', 'Definities, regels en formules. De basis ken je precies. Je hebt ze nodig om te kunnen uitleggen, tekenen en rekenen. Dat vraagt de toets ook.'],
    ['Uitgewerkt voorbeeld', 'Een opgave die volledig is opgelost. Bij elke stap staat waarom.'],
    ['Let op', 'Een fout die veel leerlingen maken. Zo maak jij ze niet.'],
    ['Voorbeeld', 'Een toepassing, vaak uit je eigen leven. Begint het voorbeeld met een vraag? Denk dan eerst zelf na. Zo’n vraag kan ook op de toets komen.'],
    
    ['Test jezelf', 'Twee vragen. Antwoord zonder in de tekst te kijken. Zo weet je of je de basis kent.'],
    ['Denkvraag', 'Denk eerst zelf na, soms met een figuur erbij. Het antwoord vind je online.']]));
  kids.push(kopZW('Aan het einde van elk hoofdstuk'));
  kids.push(tabelZW([2400, W - 2400], ['Onderdeel', 'Wat doe je ermee?'], [
    ['Oefeningen', 'Maak ze in je schrift. Bij tekenoefeningen werk je op schaal in cm, met een schaallijn van 1 cm.'],
    ['Van pijlen naar zinnen', 'Schrijf een redenering als een goede zin, met omdat, daardoor of zodat.'],
    ['Uitdagingen', 'Moeilijkere opgaven die leerstof combineren. Een tip staat online, achter een klapje: probeer eerst zelf.'],
    ['Nieuwe situatie (N)', 'Een situatie die je nog niet zag, met een principe dat je wel kent. Zulke vragen komen ook op de toets en het proefwerk.'],
    ['Begrippenlijst', 'De begrippen van het hoofdstuk: begrijpen en gebruiken, niet van buiten leren.'], ['Wat moet je kennen en kunnen?', 'De basis die je precies kent, de lesdoelen als checklist, wat niet voor de toets is en hoe je studeert.']]));
  if (META.werkwoorden && META.werkwoorden.length) {   // werkwoorden van de lesdoelen (lesdoelen_taal.py → werkwoorden_leerling.json)
    kids.push(kopZW('Wat moet je doen bij een lesdoel?'));
    kids.push(tekst('Elk lesdoel begint met “Ik kan …”. Zoek het werkwoord: het zegt wat je moet doen, ook op de toets.'));
    kids.push(tabelZW([2400, W - 2400], ['Werkwoord', 'Dit doe je'], META.werkwoorden)); }
  kids.push(new Paragraph({ pageBreakBefore: true, keepNext: true, spacing: { after: 120 }, children: [T2('Zo ga je aan de slag met deze cursus', { bold: true, size: 26, color: KL })] }));
  kids.push(tabelZW([2400, W - 2400], ['Wanneer?', 'Wat doe je?'], [
    ['Start van een hoofdstuk', 'Lees de vraag bij de cartoon. Schrijf eerst je eigen idee op: “Ik denk dat …, omdat …”. Kies pas daarna een mening. Fout zijn mag: zo leer je.'],
    ['In de les', 'Doe mee met de vragen op je wisbordje. Bij een denkvraag of een voorbeeld met een vraag denk je eerst zelf na, vóór je verder leest.'],
    ['Na de les (thuis, ± 20 minuten)', '1. Lees het deel opnieuw. 2. Dek het vak “De basis” af en zeg ze op. 3. Maak Test jezelf zonder te kijken (toets jezelf). 4. Maak de oefeningen die je leerkracht opgeeft, in je schrift. 5. Verbeter ze online als de oplossingen er staan. Schrijf bij een fout waarom het fout was (leer uit je fouten).'],
    ['Elke week (± 10 minuten)', 'Herhaal een ouder hoofdstuk, een beetje per keer (spreiden): een vraag van “Weet je nog?”, een denkvraag of een oefening uit de gemengde reeks (oefen door elkaar).'],
    ['Voor de toets', 'Vertrek van de lesdoelen (vertrek van doelen) en vink ze af met “Beheers ik het echt?”. Wat nog niet lukt, oefen je in de tool. Leg de voorbeelden uit het dagelijks leven uit in je eigen woorden: zo’n vraag kan op de toets komen. Maak de remediëring als je leerkracht ze geeft.'],
    ['Na de toets', 'Zoek je fouten op en noteer ze in je foutenlogboek. Kies één ding dat je volgende keer anders doet.'],
    ['Altijd', 'Leg een redenering uit in je eigen woorden, hardop of op papier (leg de redenering uit). Maak een schema of een tekening.'],
    ['Loop je vast?', 'Lees de basis en het uitgewerkt voorbeeld opnieuw. Bekijk het deel in de tool. Stel je vraag in de les: zo leer je.']]));
  kids.push(kopZW('Beheers ik het echt?'));
  kids.push(tekst('Test jezelf juist? Dat is een goed begin, maar nog geen bewijs. Je beheerst een lesdoel pas als je alle vijf kan aanvinken:'));
  ['Ik kan het zonder te kijken.', 'Ik kan het nog na een week, zonder eerst te herhalen.', 'Ik kan het in een oefening die ik nog niet gezien heb.', 'Ik kan het uitleggen aan iemand anders, met de juiste vaktaal en het waarom.', 'Ik vind de fout in een fout antwoord.']
    .forEach((x, k) => kids.push(RUSTIG ? new Paragraph({ keepNext: k < 4, numbering: { reference: 'vink', level: 0 }, spacing: { after: 60, line: 312 }, children: [new TextRun({ text: x, font: SERIF, size: 20 })] }) : new Paragraph({ keepNext: k < 4, spacing: { after: 60 }, indent: { left: 360 }, children: [T2('☐  ', { size: 22 }), new TextRun({ text: x, font: SERIF, size: 22 })] })));
  kids.push(tekst('Twijfel je bij een vakje? Dan weet je wat je nog moet oefenen.', { size: 20, color: DIM }));
} else {
// titelpagina
kids.push(new Paragraph({ spacing: { before: 2400, after: 120 }, children: [new TextRun({ text: META.boven, font: SANS, bold: true, color: NAVY, size: 22 })] }));
kids.push(new Paragraph({ spacing: { after: 240 }, children: [new TextRun({ text: META.titel, font: SANS, bold: true, size: 64, color: '1D2A36' })] }));
kids.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: NAVY, space: 6 } }, spacing: { after: 240 }, children: [new TextRun({ text: META.sub, font: SERIF, size: 26, color: DIM })] }));
kids.push(par([{ t: META.intro }]));
kids.push(new Paragraph({ spacing: { before: 600, after: 60 }, children: [new TextRun({ text: 'Gemaakt door de vakgroep wetenschappen · Maria Assumpta Lyceum · ontwikkeld met hulp van AI', font: SANS, size: 18, color: DIM })] }));
kids.push(new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: 'Licentie: CC BY-NC-SA 4.0. Je mag dit materiaal gebruiken en aanpassen, niet commercieel, met naamsvermelding en onder dezelfde licentie.', font: SANS, size: 18, color: DIM })] }));
kids.push(new Paragraph({ spacing: { before: 600 }, children: [new TextRun({ text: 'Naam: ______________________________     Klas: ________', font: SANS, size: 22 })] }));
}
if (typeof TOC_GEDAAN === 'undefined') {
kids.push(new Paragraph({ children: [new PageBreak()] }));
kids.push(new Paragraph({ spacing: { after: 200 }, children: [new TextRun({ text: 'Inhoud', font: SANS, bold: true, size: 32, color: NAVY })] }));
kids.push(new TableOfContents('Inhoud', { hyperlink: true, headingStyleRange: '1-2' }));
}

const bijlagen = [];
const img = (f, w, h, alt) => new ImageRun({ type: 'png', data: fs.readFileSync(f), transformation: { width: w, height: h }, altText: { title: alt, description: alt, name: alt } });
// geen onzichtbare tabellen: elke tabel heeft een dunne, lichte rand, zodat je in Word ziet wat een tabel is
const geen = { style: BorderStyle.SINGLE, size: 4, color: 'E2E8F0' };
const randLoos = { top: geen, bottom: geen, left: geen, right: geen };
if (J) {
  const KL = (J.kleur || '#2F6FB0').replace('#', '');
  const tint = (h, f) => h.match(/../g).map(c => Math.round(parseInt(c, 16) + (255 - parseInt(c, 16)) * f).toString(16).padStart(2, '0')).join('').toUpperCase();
  const LT = tint(KL, .9), MT = tint(KL, .75);
  const cel = (w, kinderen, o = {}) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders: randLoos, ...o, children: kinderen });
  const tabel = (ws, rijen) => new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: ws, borders: { top: geen, bottom: geen, left: geen, right: geen, insideHorizontal: geen, insideVertical: geen }, rows: rijen });
  const ctxVan = {};
  J.themas.forEach(T => {
    // ---- voorblad van het thema (eigen sectie, zonder koptekst)
    kids.push({ __sectie: { kop: '' } });
    kids.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W], rows: [new TableRow({ children: [new TableCell({ width: { size: W, type: WidthType.DXA }, borders: randLoos,
      shading: { fill: KL, type: ShadingType.CLEAR, color: 'auto' }, margins: { top: 500, bottom: 500, left: 400, right: 400 }, children: [
        new Paragraph({ spacing: { after: 80 }, children: [new TextRun({ text: J.kopTekst.toUpperCase(), font: SANS, bold: true, color: 'FFFFFF', size: 24, characterSpacing: 30 })] }),
        new Paragraph({ heading: HeadingLevel.HEADING_1, spacing: { after: 0 }, children: [new TextRun({ text: `${T.nr} · ${T.titel}`, color: 'FFFFFF' })] })] })] })] }));
    kids.push(new Paragraph({ spacing: { after: 360 }, children: [] }));
    // icoon, vraag en idee als gewone alinea's (geen layouttabel)
    kids.push(new Paragraph({ spacing: { after: 160 }, children: [img(T.icoon, 120, 120, T.titel)] }));
    kids.push(new Paragraph({ spacing: { after: 160 }, children: [new TextRun({ text: T.vraag, italics: true, font: SERIF, size: 34, color: '1D2A36' })] }));
    kids.push(new Paragraph({ spacing: { after: 100, line: 312 }, children: [new TextRun({ text: T.idee, font: SERIF, size: 23 })] }));
    kids.push(new Paragraph({ spacing: { after: 300 }, children: [] }));
    if (T.kent) kids.push(doos([new Paragraph({ spacing: { after: 40 }, children: [new TextRun({ text: 'Dit ken je al', bold: true, font: SANS, color: '1E5AA8', size: 20 })] }),
      new Paragraph({ children: [new TextRun({ text: T.kent.charAt(0).toUpperCase() + T.kent.slice(1) + '.', font: SERIF })] })], { fill: 'EAF2FC', rand: '1E5AA8', alle: 'C9DBF2' }));
    kids.push(new Paragraph({ spacing: { before: 360, after: 160 }, children: [new TextRun({ text: 'In dit thema', font: SANS, bold: true, size: 26, color: KL })] }));
    kids.push(tabel([700, W - 700], T.hfd.map(c => new TableRow({ cantSplit: true, children: [
      cel(700, [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: String(c.nr), font: SANS, bold: true, color: 'FFFFFF', size: 28 })] })], { shading: { fill: KL, type: ShadingType.CLEAR, color: 'auto' }, verticalAlign: 'center', margins: { top: 80, bottom: 80 } }),
      cel(W - 700, [new Paragraph({ children: [new TextRun({ text: c.titel, font: SANS, bold: true, size: 23 })] }),
        new Paragraph({ children: [new TextRun({ text: c.wat, font: SERIF, size: 20, color: DIM })] })], { shading: { fill: LT, type: ShadingType.CLEAR, color: 'auto' }, margins: { left: 200, top: 80, bottom: 80 } })] }))));
    // ---- hoofdstukken: elk een eigen sectie
    T.hfd.forEach(c => {
      const H = D.find(x => x.naam === c.page); if (!H) throw new Error('pagina ontbreekt: ' + c.page);
      const ctx = ctxVan[c.page] || (ctxVan[c.page] = { figs: H.figs, denk: 0, bijlage: [] });
      kids.push({ __sectie: { kop: `${J.kopTekst} · ${T.nr} ${T.titel}` } });
      kids.push(tabel([1500, W - 1500], [new TableRow({ cantSplit: true, children: [
        cel(1500, [new Paragraph({ alignment: AlignmentType.CENTER, children: [img(c.icoon, 72, 72, c.titel)] })], { shading: { fill: MT, type: ShadingType.CLEAR, color: 'auto' }, verticalAlign: 'center', margins: { top: 160, bottom: 160 } }),
        cel(W - 1500, [
          new Paragraph({ spacing: { after: 40 }, children: [new TextRun({ text: `${T.nr.toUpperCase()} · HOOFDSTUK ${c.nr}`, font: SANS, bold: true, color: KL, size: 19, characterSpacing: 20 })] }),
          new Paragraph({ heading: HeadingLevel.HEADING_2, spacing: { after: 60 }, children: [new TextRun(`Hoofdstuk ${c.nr} · ${c.titel}`)] }),
          new Paragraph({ children: [new TextRun({ text: c.wat.charAt(0).toUpperCase() + c.wat.slice(1), font: SERIF, size: 21, color: DIM })] })],
          { shading: { fill: LT, type: ShadingType.CLEAR, color: 'auto' }, margins: { left: 260, top: 200, bottom: 200, right: 200 }, borders: { top: geen, bottom: geen, right: geen, left: { style: BorderStyle.SINGLE, size: 36, color: KL } } })] })]));
      kids.push(new Paragraph({ spacing: { after: 200 }, children: [] }));
      const deelNr = id => { const m = /^(?:deel|oefeningen_d)(\d+)$/.exec(id); return m ? +m[1] : null; };   // oefeningen_dN: oefeningen na deel N
      const voor = ['voorkennis', 'lesdoelen'], na = ['oefeningen', 'begrippen', 'samenvatting'];
      const kies = H.secties.filter(S => S.id !== 'cornell' && (
        (c.eerste && voor.includes(S.id)) || (deelNr(S.id) !== null && deelNr(S.id) >= c.van && deelNr(S.id) <= c.tot) || (c.laatste && na.includes(S.id)) ||
        S.id === 'cartoon_d' + c.van || S.id === 'cartoonterug_d' + c.van || S.id === 'voorkennis_d' + c.van || S.id === 'lesdoelen_d' + c.van));   // cartoon, voorkennis en lesdoelen van dit hoofdstuk   // conceptcartoon bij de start en het slot van dit hoofdstuk
      kies.forEach(S => {
        kids.push(new Paragraph({ heading: HeadingLevel.HEADING_3, keepNext: true, pageBreakBefore: S.id.startsWith('oefeningen'), children: [new TextRun((S.nr ? S.nr + '  ' : '') + S.titel)] }));
        ctx.doelen = /^(lesdoelen|voorkennis)/.test(S.id); ctx.eersteNaKop = true;
        const hs = ctx.houdSamen; if (S.id.startsWith('cartoonterug')) ctx.houdSamen = true;   // slot van de cartoon: één blok, niet over twee pagina's
        kids.push(...blokken(S.body, ctx)); ctx.houdSamen = hs;
      });
    });
  });
} else {
// kop per hoofdstuk: standaard 'Hoofdstuk n', of uit de eyebrow ('Thema 2 · Hoofdstuk 1') als META.kopUitEyebrow
const kopVan = (H, h) => { if (META.vasteKop) return META.vasteKop; if (META.kopUitEyebrow) { const m = H.eyebrow.match(/Thema (\d+).*Hoofdstuk (\d+)/); if (m) return `Thema ${m[1]} · Hoofdstuk ${m[2]}`; } return `Hoofdstuk ${h}`; };
D.forEach((H, hi) => {
  const h = hi + 1;
  const ctx = { h, figs: H.figs, denk: 0, bijlage: [] };
  kids.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun(`${kopVan(H, h)} · ${H.titel}`)] }));
  kids.push(new Paragraph({ spacing: { after: 200 }, children: [new TextRun({ text: H.eyebrow, font: SANS, size: 18, color: DIM })] }));
  H.secties.forEach(S => {
    if (S.id === 'cornell') return;
    kids.push(new Paragraph({ heading: HeadingLevel.HEADING_2, keepNext: true, pageBreakBefore: S.id.startsWith('oefeningen'), children: [new TextRun((S.nr ? S.nr + '  ' : '') + S.titel)] }));
    ctx.doelen = /^(lesdoelen|voorkennis)/.test(S.id);
    const hs = ctx.houdSamen; if (S.id.startsWith('cartoonterug')) ctx.houdSamen = true;
    kids.push(...blokken(S.body, ctx)); ctx.houdSamen = hs;
  });
  bijlagen.push({ h, kop: kopVan(H, h), titel: H.titel, items: ctx.bijlage, opl: H.opl || [] });
});
}

// bijlage (niet bij META.geenBijlage: dan staan redeneringen en oplossingen alleen online)
if (!META.geenBijlage) {
kids.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun('Bijlage · Redeneringen en oplossingen')] }));
kids.push(par([{ t: 'Kijk pas hier nadat je zelf hebt nagedacht en de oefening hebt gemaakt.', i: true }]));
bijlagen.forEach(B => {
  kids.push(new Paragraph({ heading: HeadingLevel.HEADING_2, keepNext: true, children: [new TextRun(`${B.kop} · ${B.titel}`)] }));
  B.items.forEach(x => {
    const kop = x.soort === 'test' ? 'Test jezelf' : x.soort === 'denk' ? `Denkvraag ${x.nr}` : `Oefening ${x.it.nr} · ${x.it.titel}`;
    kids.push(new Paragraph({ keepNext: true, spacing: { before: 160, after: 40 }, children: [new TextRun({ text: kop, bold: true, font: SANS, color: NAVY, size: 21 })] }));
    x.it.stappen.forEach(s => kids.push(new Paragraph({ spacing: { after: 40, line: 312 }, indent: { left: 280 }, children: [new TextRun({ text: s.stap + ': ', bold: true, font: SERIF }), ...runs(s.runs.map((r, i) => i === 0 && r.t ? { ...r, t: r.t.replace(/^\s+/, '') } : r))] })));
    (x.it.opl || []).forEach(k => { const f = B.opl[k]; if (!f) return;
      if (f.w > 1000) { const s2 = Math.min(1000 / f.w, 600 / f.h); kids.push({ __liggend: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: 'png', data: fs.readFileSync(f.f), transformation: { width: Math.round(f.w * s2), height: Math.round(f.h * s2) }, altText: { title: 'oplossing', description: 'oplossing', name: 'oplossing' } })] })] }); return; }
      const sch = Math.min(1, 520 / f.w);
      kids.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 60, after: 60 }, children: [new ImageRun({ type: 'png', data: fs.readFileSync(f.f), transformation: { width: Math.round(f.w * sch), height: Math.round(f.h * sch) }, altText: { title: 'oplossing', description: 'oplossing', name: 'oplossing' } })] })); });
    if (x.it.besluit && x.it.besluit.length) kids.push(new Paragraph({ spacing: { after: 80 }, indent: { left: 280 }, children: [new TextRun({ text: '→ ', bold: true, font: SERIF, color: '1F7A4A' }), ...runs(x.it.besluit, { bold: true, color: '1F7A4A' })] }));
  });
});
}

// formularium achteraan (MD 06.40): alle formules per hoofdstuk, het groeit mee met de cursus
if (META.formularium) {
  const F = META.formularium;
  const rand = { style: BorderStyle.SINGLE, size: 4, color: 'D3DCE5' }, geen = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
  const RB = { top: rand, bottom: rand, left: geen, right: geen };
  const ws = [500, 3300, 3300, 1926];
  const cel = (kids, w) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders: RB, margins: { top: 80, bottom: 80, left: 80, right: 80 }, verticalAlign: VerticalAlign.CENTER,
    children: [new Paragraph({ spacing: { after: 0 }, children: kids })] });
  kids.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun(`Formularium ${F.naam}`)] }));
  kids.push(par([{ t: 'Alle formules van het jaar, per hoofdstuk. Na elk hoofdstuk komen er formules bij. Vink aan wat je al gezien hebt. Gebruik het formularium om te oefenen en om een formule terug te vinden. Weet ook wat elke letter betekent en in welke eenheid je ze schrijft.' }]));
  F.hfd.forEach(h => {
    kids.push(new Paragraph({ keepNext: true, spacing: { before: 200, after: 60 }, children: [new TextRun({ text: h.titel, bold: true, font: SANS, color: NAVY, size: 21 })] }));
    kids.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: ws, rows: h.rijen.map((r, i) => new TableRow({ cantSplit: true, children: [
      cel([new TextRun({ text: '☐', font: SANS, size: 20 })], ws[0]),
      cel([new TextRun({ text: r.g, font: SANS, size: 19 })], ws[1]),
      cel(runs(r.f, { bold: true, size: 20 }), ws[2]),
      cel([new TextRun({ text: r.e, font: SANS, size: 18, color: DIM })], ws[3])] })) }));
  });
}

// foutenlogboek achteraan de jaarcursus (leerlingenversie)
if (META.jaar && !process.env.EDI) {
  const rand = { style: BorderStyle.SINGLE, size: 4, color: '8A99A8' };
  const R4 = { top: rand, bottom: rand, left: rand, right: rand };
  const cel = (t, w, kop) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders: R4, margins: { top: 40, bottom: 40, left: 60, right: 60 },
    shading: kop ? { type: ShadingType.CLEAR, fill: 'EEF2F6', color: 'auto' } : undefined,
    children: [new Paragraph({ children: [new TextRun({ text: t, font: SANS, size: kop ? 17 : 19, bold: !!kop })] })] });
  const ws = [1000, 2300, 450, 450, 450, 450, 1426, 2500];
  const kopRij = ['Datum', 'Vak en hoofdstuk', 'A', 'B', 'C', 'D', 'Code die het vaakst terugkomt', 'Mijn actie voor de volgende toets'];
  // één foutenlogboek per examen, telkens over twee bladzijden
  ['december', 'juni'].forEach(EX => {
  kids.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun(`Mijn foutenlogboek · examen ${EX}`)] }));
  kids.push(par([{ t: 'Vul na elke toets één rij in. Neem het voorblad van je toets. Tel je streepjes per groep en schrijf de totalen hieronder. Schrijf ook de code die het vaakst terugkomt, en je actie.' }]));
  [['A', 'Kennen en begrijpen: de leerstof, definities, begrippen, verklaren'], ['B', 'Vraag en informatie begrijpen: de vraag lezen, gegevens herkennen'],
   ['C', 'Oplossen en tekenen: formules, omvormen, eenheden, berekenen, tekenen'], ['D', 'Communiceren: vaktaal, zinsbouw, spelling']].forEach(([l, t]) =>
    kids.push(new Paragraph({ spacing: { after: 30 }, children: [new TextRun({ text: l + ' · ', bold: true, font: SANS, size: 19 }), new TextRun({ text: t, font: SANS, size: 19 })] })));
  kids.push(ruimte());
  kids.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: ws, rows: [
    new TableRow({ tableHeader: true, children: kopRij.map((t, i) => cel(t, ws[i], true)) }),
    ...Array.from({ length: 20 }, () => new TableRow({ height: { value: 560, rule: 'atLeast' }, cantSplit: true, children: ws.map(w => cel('', w)) }))] }));
  kids.push(new Paragraph({ heading: HeadingLevel.HEADING_2, keepNext: true, spacing: { before: 280 }, children: [new TextRun(`Vóór het examen van ${EX}`)] }));
  kids.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [3600, 5426], rows: [
    'Welke groep komt het meest terug?', 'Welke code komt het meest terug?', 'Wat doe ik daarom anders bij het studeren en tijdens het examen?'].map(t =>
      new TableRow({ height: { value: 800, rule: 'atLeast' }, cantSplit: true, children: [cel(t, 3600, true), cel('', 5426)] })) }));
  });
}

// PSE als los blad achteraan (recto: in kleur, verso: leeg), begint op een rechterpagina
if (META.pse) {
  const blad = (f, titel) => [new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 120 }, children: [new TextRun({ text: titel, font: SANS, bold: true, size: 28, color: '1D2A36' })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: 'png', data: fs.readFileSync(f), transformation: { width: 980, height: 560 } })] })];
  kids.push({ __pse: [...blad(META.pse[0], 'Periodiek systeem van de elementen'), new Paragraph({ children: [new PageBreak()] }), ...blad(META.pse[1], 'Periodiek systeem van de elementen · leeg')] });
}

const nummer = (ref, fmt, text) => ({ reference: ref, levels: [{ level: 0, format: fmt, text, alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 500, hanging: 320 } }, run: fmt === LevelFormat.BULLET ? { font: 'Segoe UI Symbol' } : {} } }] });
const doc = new Document({
  creator: META.maker, title: META.titel,
  features: { updateFields: true },
  styles: {
    default: { document: { run: { font: SERIF, size: RUSTIG ? 20 : 22, color: '1D2A36' }, paragraph: { widowControl: true } } },
    paragraphStyles: [
      ...(J && RUSTIG ? [   // rustig: 16 / 13 / 12 pt, nooit los onderaan een pagina
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 44, bold: true, color: '1D2A36' }, paragraph: { spacing: { after: 120 }, keepNext: true, keepLines: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 32, bold: true, color: '1D2A36' }, paragraph: { spacing: { after: 80 }, keepNext: true, keepLines: true, outlineLevel: 1 } },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 26, bold: true, color: NAVY }, paragraph: { spacing: { before: 440, after: 180 }, keepNext: true, keepLines: true, outlineLevel: 2, border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: 'DDE3E9', space: 3 } } } },
      { id: 'Heading4', name: 'Heading 4', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 24, bold: true, color: '1D2A36' }, paragraph: { spacing: { before: 320, after: 120 }, keepNext: true, keepLines: true, outlineLevel: 3 } },
      { id: 'Heading5', name: 'Heading 5', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 21, bold: true, color: DIM }, paragraph: { spacing: { before: 240, after: 80 }, keepNext: true, keepLines: true, outlineLevel: 4 } }] : (J ? [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 56, bold: true, color: '1D2A36' }, paragraph: { spacing: { after: 120 }, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 40, bold: true, color: '1D2A36' }, paragraph: { spacing: { after: 80 }, outlineLevel: 1 } },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 30, bold: true, color: NAVY }, paragraph: { spacing: { before: 320, after: 140 }, outlineLevel: 2, border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: 'D9D6CC', space: 4 } } } },
      { id: 'Heading4', name: 'Heading 4', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 24, bold: true, color: '1D2A36' }, paragraph: { spacing: { before: 240, after: 100 }, outlineLevel: 3 } },
      { id: 'Heading5', name: 'Heading 5', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 22, bold: true, color: DIM }, paragraph: { spacing: { before: 180, after: 80 }, outlineLevel: 4 } }] : [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 40, bold: true, color: '1D2A36' }, paragraph: { spacing: { after: 80 }, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 30, bold: true, color: NAVY }, paragraph: { spacing: { before: 320, after: 140 }, outlineLevel: 1, border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: 'D9D6CC', space: 4 } } } },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 24, bold: true, color: '1D2A36' }, paragraph: { spacing: { before: 240, after: 100 }, outlineLevel: 2 } },
      { id: 'Heading4', name: 'Heading 4', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: SANS, size: 22, bold: true, color: DIM }, paragraph: { spacing: { before: 180, after: 80 }, outlineLevel: 3 } }]))] },
  numbering: { config: [nummer('bol', LevelFormat.BULLET, '•'), nummer('vink', LevelFormat.BULLET, '☐'), nummer('cijfer', LevelFormat.DECIMAL, '%1.'), nummer('letter', LevelFormat.LOWER_LETTER, '%1.')] },
  sections: secties()
});
function secties() {
  const kop = () => ({ default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: META.maker + ' · ' + META.titel, font: SANS, size: 16, color: '8A96A3' })] })] }) });
  const voet = () => RUSTIG ? { default: new Footer({ children: [new Paragraph({ tabStops: [{ type: TabStopType.RIGHT, position: W }], border: { top: { style: BorderStyle.SINGLE, size: 4, color: 'E1E6EB', space: 6 } }, children: [new TextRun({ text: META.maker, font: SANS, size: 16, color: '8A96A3' }), new TextRun({ text: '\t', font: SANS, size: 16 }), new TextRun({ children: [PageNumber.CURRENT], font: SANS, size: 17, color: '6B7885' })] })] }) }
    : { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], font: SANS, size: 18, color: '8A96A3' })] })] }) };
  const staand = { page: { size: { width: 11906, height: 16838 }, margin: RUSTIG ? { top: 1134, bottom: 1134, left: 1134, right: 1134, header: 567, footer: 567 } : { top: 1300, bottom: 1200, left: 1440, right: 1440 } } };
  const liggend = { page: { size: { width: 11906, height: 16838, orientation: PageOrientation.LANDSCAPE }, margin: { top: 900, bottom: 900, left: 900, right: 900 } } };
  const uit = []; let huidig = []; let kopNu = META.maker + ' · ' + META.titel;
  const kopT = () => ({ default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: RUSTIG ? kopNu.replace(META.maker + ' · ', '') : kopNu, font: SANS, size: 16, color: '9AA5B0' })] })] }) });
  for (const k of kids) {
    if (k && k.__voorblad) {   // voorblad: afbeelding over het hele blad, zonder kop- of voettekst
      const leeg = { default: new Header({ children: [new Paragraph('')] }) }, leegV = { default: new Footer({ children: [new Paragraph('')] }) };
      uit.push({ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 0, bottom: 0, left: 0, right: 0, header: 0, footer: 0 } } }, headers: leeg, footers: leegV, children: k.__voorblad });
      continue;
    }
    if (k && k.__sectie) {
      if (huidig.length) uit.push({ properties: staand, headers: kopT(), footers: voet(), children: huidig });
      kopNu = k.__sectie.kop; huidig = []; continue;
    }
    if (k && k.__pse) {
      uit.push({ properties: staand, headers: kopT(), footers: voet(), children: huidig.length ? huidig : [new Paragraph('')] });
      const leeg = { default: new Header({ children: [new Paragraph('')] }) }, leegV = { default: new Footer({ children: [new Paragraph('')] }) };
      uit.push({ properties: { ...liggend, type: SectionType.ODD_PAGE }, headers: leeg, footers: leegV, children: k.__pse });
      huidig = []; continue;
    }
    if (k && k.__liggend) {
      uit.push({ properties: staand, headers: kopT(), footers: voet(), children: huidig.length ? huidig : [new Paragraph('')] });
      uit.push({ properties: liggend, headers: kopT(), footers: voet(), children: k.__liggend });
      huidig = [];
    } else huidig.push(k);
  }
  if (huidig.length || !kids.length || !kids[kids.length - 1].__pse) uit.push({ properties: staand, headers: kopT(), footers: voet(), children: huidig.length ? huidig : [new Paragraph('')] });
  return uit;
}
Packer.toBuffer(doc).then(b => { fs.writeFileSync(UIT, b); console.log('ok', UIT); });
