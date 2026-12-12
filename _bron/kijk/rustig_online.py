"""Rustig profiel ook online (zelfde rust als in Word/PDF): Het idee zonder gekleurd kader, denkvragen en
kijkvragen in een wit kader met een dunne grijze rand en een grijs label, knop 'Toon de redenering' ingetogen.
Ken dit (gekleurde rand links) en één Let op (oranje) blijven. Idempotent (<style id="rustig-online">)."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
CSS = ('<style id="rustig-online">'
       'div.idee{background:none!important;border-left:0!important;border-radius:0!important;padding:0!important;margin:6px 0 10px!important}'
       'div.idee>b:first-child{color:inherit!important}'
       '.denk{border:1px solid #d5dbe1!important;border-radius:8px!important}'
       '.denk .vraag{background:#fff!important}'
       '.denk .vraag .kop{color:#64748b!important;font-weight:600!important;text-transform:none!important;letter-spacing:0!important;font-size:13px!important}'
       '.denk .vraag .kop::before{content:"💡 ";font-size:12px}'
       '.denk .onder{border-top:1px solid #eef1f4}'
       '.denk button{background:#fff!important;color:#2F6FB0!important;border:1px solid #c9d6e3!important;font-weight:600}'
       '.kijk{background:#fff!important;border-left:3px solid #cbd5e1!important}'
       '.kijk-z{color:#475569!important}'
       '</style>')
n = 0
for f in sorted(R.glob('cursus-*.html')):
    s = f.read_text(encoding='utf-8')
    s2 = re.sub(r'<style id="rustig-online">.*?</style>', '', s, flags=re.S)
    if '</head>' not in s2:
        continue
    s2 = s2.replace('</head>', CSS + '</head>', 1)
    if s2 != s:
        f.write_text(s2, encoding='utf-8'); n += 1
print('rustig online:', n, 'pagina\'s')
