// Apart bestand voor de leerkracht: PSE 3de jaar (kleur, leeg, blind), elk op een liggend blad.
// Eerst: node pse_png.js   Gebruik: node pse_bijlage.js  -> /home/claude/word/PSE_3de_jaar.docx
const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, ImageRun, AlignmentType, PageOrientation, PageBreak } = require('docx');
const B = '/home/claude/word/beeld/pse_';
const bladen = [['kleur', 'Periodiek systeem van de elementen'], ['leeg', 'Periodiek systeem van de elementen · leeg'],
  ['blind', 'Periodiek systeem van de elementen · blind (voor toetsen)']];
const kids = [];
bladen.forEach(([n, t], i) => {
  kids.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 120 }, pageBreakBefore: i > 0, children: [new TextRun({ text: t, font: 'Calibri', bold: true, size: 28 })] }));
  kids.push(new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: 'png', data: fs.readFileSync(B + n + '.png'), transformation: { width: 980, height: 560 } })] }));
});
const doc = new Document({ creator: 'Chemie 3de jaar', title: 'PSE 3de jaar', sections: [{
  properties: { page: { size: { width: 11906, height: 16838, orientation: PageOrientation.LANDSCAPE }, margin: { top: 900, bottom: 900, left: 900, right: 900 } } }, children: kids }] });
Packer.toBuffer(doc).then(b => { fs.writeFileSync('/home/claude/word/PSE_3de_jaar.docx', b); console.log('ok PSE_3de_jaar.docx'); });
