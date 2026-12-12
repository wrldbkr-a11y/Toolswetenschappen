# Voegt per deel een kijkvraag over één figuur toe ("Kijk terug naar de figuur"), met een zinsbegin (taalsteun) en een antwoord om open te klappen.
# De vraag staat aan het einde van het deel, vóór Test jezelf, zodat het antwoord niet in de tekst er direct onder staat.
# Draai dit NA de cursusbouw en na _bron/dyn/dynamisch.py:  python3 /home/claude/toolswetenschappen/_bron/kijk/kijkvragen.py
# Op papier en in Word staan de vraag en het zinsbegin; het antwoord niet (de Word-export slaat .kijk-antw over).
import re, os, sys, html as H
sys.path.insert(0, os.path.dirname(__file__))
from kijkvragen_inhoud import K
ROOT = '/home/claude/toolswetenschappen/'
CSS = ('<style id="kijk-css">.kijk{margin:-4px 0 16px;border-left:4px solid #0891b2;background:#ecfeff;border-radius:0 10px 10px 0;padding:8px 12px}'
       '.kijk p{margin:3px 0;font-size:15px}.kijk-z{color:#155e75}.kijk-antw summary{cursor:pointer;color:#0e7490;font-weight:700;font-size:14px;margin-top:4px}'
       '.kijk-antw p{background:#fff;border-radius:8px;padding:6px 10px}@media print{.kijk-antw{display:none}}</style>')
per = {}
for p, d, i, v, z, a in K: per.setdefault(p, []).append((d, i, v, z, a))
for p, lijst in per.items():
    pad = ROOT + f'cursus-{p}.html'
    s = open(pad, encoding='utf-8').read()
    s = re.sub(r'<div class="kijk">.*?<!--/kijk--></div>', '', s, flags=re.S).replace(CSS, '')
    for d, i, v, z, a in lijst:
        m = re.search(rf'<section[^>]*id="deel{d}".*?</section>', s, re.S); assert m, (p, d)
        sec = m.group(0)
        figs = [f.end() for f in re.finditer(r'</figure>', sec)]; assert len(figs) > i, (p, d, i)
        blok = (f'<div class="kijk"><p class="kijk-v"><b>Kijk terug naar de figuur.</b> {v}</p><p class="kijk-z"><i>Begin je antwoord zo:</i> “{z}”</p>'
                f'<details class="kijk-antw"><summary>Toon het antwoord</summary><p>{a}</p></details><!--/kijk--></div>')
        j = figs[i]
        # aan het einde van het deel, vóór Test jezelf: zo staat het antwoord niet in de tekst er direct onder
        k = sec.find('<div class="denk"', j)
        j = k if k != -1 else sec.rfind('</section>')
        sec2 = sec[:j] + blok + sec[j:]
        s = s[:m.start()] + sec2 + s[m.end():]
    s = s.replace('</head>', CSS + '</head>', 1)
    open(pad, 'w', encoding='utf-8').write(s)
print('kijkvragen:', len(K), 'in', len(per), 'pagina\'s')
