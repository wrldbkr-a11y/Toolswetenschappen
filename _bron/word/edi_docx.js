// Kort lesoverzicht per jaar (Breinproof_EDI_<naam>.docx), uit edi/<naam>.json (gemaakt door edi_data.py).
// Gebruik (in /home/claude/word): node edi_docx.js Fysica_4NW
const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle,
  AlignmentType, HeadingLevel, LevelFormat, Footer, PageNumber, PageBreak } = require('docx');

const naam = process.argv[2];
const D = JSON.parse(fs.readFileSync(`edi/${naam}.json`, 'utf8'));
const F = 'Arial', NAVY = '1F3A5F', DIM = '51606E', W = 9638;
const titel = { Fysica_3NW: 'Fysica 3NW', Fysica_4NW: 'Fysica 4NW', Fysica_5Wet: 'Fysica 5Wet', Natuurwetenschappen_3ASO: 'Natuurwetenschappen 3ASO' }[naam] || naam;

const run = (t, o = {}) => new TextRun({ text: t, font: F, size: o.size || 18, bold: o.b, italics: o.i, color: o.c });
const par = (kids, o = {}) => new Paragraph({ spacing: { after: o.after ?? 40 }, keepNext: o.keepNext, children: Array.isArray(kids) ? kids : [run(kids, o)] });
const bullet = t => new Paragraph({ numbering: { reference: 'b', level: 0 }, spacing: { after: 20 }, children: [run(t)] });
const rand = { style: BorderStyle.SINGLE, size: 4, color: 'D5DDE5' };
const randen = { top: rand, bottom: rand, left: rand, right: rand };
const cel = (kids, w, fill) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders: randen,
  margins: { top: 80, bottom: 80, left: 120, right: 120 }, ...(fill ? { shading: { fill, type: ShadingType.CLEAR, color: 'auto' } } : {}), children: kids });
const tabel = (rijen, ws) => new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: ws,
  rows: rijen.map((r, i) => new TableRow({ cantSplit: true, children: r.map((k, j) => cel(k, ws[j], j === 0 ? 'F1F5F9' : null)) })) });
const kop = t => [par([run(t, { b: true })], { after: 0 })];

const doc = [];
doc.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [run(`Breinproof + EDI – ${titel}`, { size: 34, b: true, c: NAVY })] }));
doc.push(par(`Kort lesoverzicht per hoofdstuk, automatisch gemaakt uit de cursus. De volledige wisbordvragen, het oefenplan en de toetsvraag bij het voorbeeld staan per deel in de leerkrachtversie van de cursus.`, { c: DIM, after: 160 }));
doc.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: [run('Hoe de kaders samenvallen', { size: 24, b: true, c: NAVY })] }));
const K = [['EDI-fase', 'Breinprincipe', 'Leidraad', 'Wat je doet'],
  ['Lesdoel', 'Focus', 'A7 feed up', 'Eén doel per les, in leerlingentaal, zichtbaar op het bord.'],
  ['Voorkennis activeren', 'Voortbouwen', 'A1 voortbouwen op ideeën', 'Conceptcartoon "Wat denk jij?" en "Weet je nog?". Maak preconcepten zichtbaar.'],
  ['Lesopener', 'Emotie', 'Inleiding: engagement', 'Verrassing of herkenbare situatie uit hun leven (Voorbeeld).'],
  ['Ik doe', 'Zintuiglijk rijk', 'A3 modellen, A6 taal', 'Demo + tekening + hardop denken. Vaktaal expliciet (De basis).'],
  ['Wij doen', 'Creatie (samen)', 'A2 zelfregulatie', 'Stap voor stap samen. Leerlingen verwoorden de stappen met de vakwoorden. Daarna N1: wat is hetzelfde, wat is anders?'],
  ['Check', 'Focus', 'A7 feedback', 'Iedereen antwoordt op het wisbord. Minder dan ± 80 % juist → opnieuw wij doen.'],
  ['Jij doet', 'Creatie', 'A4 geheugen, A5 practica', 'Zelfstandig: eerst een bekende situatie, enkele weken later een nieuwe (N2). Test jezelf controleert alleen de basis.'],
  ['Terugblik', 'Herhalen', 'A4 ophalen', 'Retrievalvragen, gespreid over het jaar. Terug naar de cartoon.']];
const kw = [1900, 1700, 2100, 3938];
doc.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: kw, rows: K.map((r, i) => new TableRow({ cantSplit: true, tableHeader: i === 0,
  children: r.map((t, j) => cel([par([run(t, { b: i === 0 || j === 0, size: 17 })], { after: 0 })], kw[j], i === 0 ? 'E2E8F0' : null)) })) }));
doc.push(par('', { after: 120 }));
doc.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: [run('Vaste afspraken', { size: 24, b: true, c: NAVY })] }));
['Start elke les met drie retrievalvragen: één van de vorige les, één van een paar weken geleden, één van een vorig hoofdstuk. Antwoord op het wisbord, zonder punten.',
 'Bij elke check antwoorden alle leerlingen tegelijk. Geen handen omhoog.',
 'In elke vraag staat het vakwoord, nooit een symbool: "Bereken de veerconstante", niet "Bereken k".',
 'Nieuwe situaties: N1 maak je samen, vóór de toets. N2 maken leerlingen alleen, enkele weken later; bespreek ze pas als iedereen het zelf probeerde. Lukt N2 nog niet, dan is het niveau van het proefwerk nog niet bereikt.',
 'Toets en proefwerk hebben dezelfde soorten vragen: ± 25 % basis, ± 40 % bekende situatie, ± 35 % nieuwe situatie (op een toets ± 20 %, met een aparte deelscore).',
 'Antwoorden in volledige zinnen, met de vakwoorden uit De basis en het verband met de formule.',
 'Koppel aan de menukaart leerstrategieën van de school: Toets jezelf (Test jezelf), Spreiden (Weet je nog?), Leg de redenering uit (de ketting), Schema of tekening (ik doe), Leer uit je fouten (Let op en remediëring).'].forEach(t => doc.push(bullet(t)));

const w2 = [2300, 7338];
for (const th of D.themas) {
  doc.push(new Paragraph({ children: [new PageBreak()] }));
  doc.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: [run(`${th.vak ? th.vak + ' – ' : ''}${th.nr} – ${th.titel}`, { size: 30, b: true, c: NAVY })] }));
  for (const h of th.hfd) {
    doc.push(new Paragraph({ heading: HeadingLevel.HEADING_2, keepNext: true, children: [run(`${h.nr}. ${h.titel}`, { size: 24, b: true, c: NAVY })] }));
    const rijen = [];
    if (h.doelen.length) rijen.push([kop('Lesdoelen'), h.doelen.map(d => bullet(d.charAt(0).toUpperCase() + d.slice(1) + '.'))]);
    if (h.cartoon) rijen.push([kop('Wat denk jij?'), [par(h.cartoon, { after: 0 })]]);
    h.delen.forEach((d, i) => {
      const k = [];
      if (d.check && d.check.vraag) k.push(par([run('Check: ', { b: true }), run(d.check.vraag + ' '), run('→ ' + d.check.antw, { c: '047857' })]));
      if (d.check && d.check.fout) k.push(par([run('Typische fout: ', { b: true }), run(d.check.fout, { c: 'B45309' })]));
      if (d.letop) k.push(par([run('Let op: ', { b: true }), run(d.letop)]));
      if (d.leefwereld) k.push(par([run('Voorbeeld: ', { b: true }), run(d.leefwereld)]));
      if (!k.length) k.push(par('–'));
      rijen.push([kop(`Deel ${i + 1}`).concat([par(d.titel, { c: DIM, after: 0 })]), k]);
    });
    if ((h.nieuw || []).length) rijen.push([kop('Nieuwe situatie'), h.nieuw.map(n => par([run(`${n.nr} · ${n.titel}. `, { b: true }),
      run(n.nr.slice(1) % 2 ? `Samen in de klas (wij doen). ${n.verg}` : 'Alleen, enkele weken later (jij doet), zonder cursus.')]))]);
    const p = h.oefenplan, s = (l, x) => x.length ? [run(l, { b: true }), run(x.join(', ') + '   ')] : [];
    if (p.klas.length + p.thuis.length + p.toets.length) rijen.push([kop('Oefenplan'), [par([...s('In de klas: ', p.klas), ...s('Thuis: ', p.thuis), ...s('Toets: ', p.toets), ...s('Extra (wie klaar is): ', p.extra || [])], { after: 0 })]]);
    doc.push(tabel(rijen, w2));
    doc.push(par('', { after: 80 }));
  }
}

const d = new Document({
  styles: { default: { document: { run: { font: F, size: 18 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', run: { font: F, size: 34, bold: true }, paragraph: { spacing: { before: 0, after: 120 }, keepNext: true } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', run: { font: F, size: 30, bold: true }, paragraph: { spacing: { before: 0, after: 160 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', run: { font: F, size: 24, bold: true }, paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, outlineLevel: 1 } }] },
  numbering: { config: [{ reference: 'b', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 240 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } },
    footers: { default: new Footer({ children: [new Paragraph({ children: [run(`Lesoverzicht ${titel}   ·   `, { size: 16, c: DIM }), new TextRun({ children: [PageNumber.CURRENT], font: F, size: 16, color: DIM })] })] }) },
    children: doc }] });
Packer.toBuffer(d).then(b => { fs.writeFileSync(`Breinproof_EDI_${naam}.docx`, b); console.log('ok', naam); });
