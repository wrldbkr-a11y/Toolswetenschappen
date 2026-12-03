# Voegt dynamische figuren ("Probeer het") toe aan cursuspagina's. Draai dit NA de cursusbouw (de bouw overschrijft de pagina's).
# Gebruik:  python3 /home/claude/toolswetenschappen/_bron/dyn/dynamisch.py
# De vaste figuur blijft staan (papier, Word); de interactieve figuur staat eronder en verdwijnt bij het afdrukken.
import re, os
ROOT = '/home/claude/toolswetenschappen/'
JS = open(os.path.join(os.path.dirname(__file__), 'dyn.js'), encoding='utf-8').read()
CSS = '''<style>
.dyn{margin:6px 0 18px;border:1.5px solid #c7d2fe;border-radius:14px;background:#f8faff;padding:10px 12px}
.dyn-kop{font-weight:800;color:#3730a3;font-size:14px;margin-bottom:4px}
.dyn-svg{width:100%;height:auto;display:block;background:#fff;border-radius:10px}
.dyn-bed{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;margin-top:8px}
.dyn-schuif{display:flex;align-items:center;gap:8px;font-size:14px}.dyn-schuif input{width:150px;accent-color:#4f46e5}.dyn-schuif output{min-width:70px;font-weight:700}
.dyn-knop{border:1.5px solid #4f46e5;background:#fff;color:#3730a3;border-radius:999px;padding:6px 14px;font:inherit;font-size:14px;font-weight:700;cursor:pointer}
.dyn-knop:hover{background:#eef2ff}.dyn-uitleg{margin:8px 0 0;font-size:15px}
@media print{.dyn{display:none!important}}
</style>'''
# pagina → [(soort, anker, widget)]; soort 'fig' = na de figuur met dit onderschrift, 'voor' = vóór deze html
PLAN = {
 'cursus-krachtmoment.html': [('fig', 'Een schuine kracht: de krachtarm', 'sleutel'), ('fig', 'Links: 20 N op 0,6 m', 'wip'), ('voor', '<p>Volg de <b>verticale lijn door het zwaartepunt Z</b>', 'kast')],
 'cursus-snelheid.html': [('fig', 'De groene rechthoek', 'oppervlakte')],
 'cursus-lorentzkracht.html': [('fig', 'Een proton vliegt een veld het blad in binnen', 'cirkelbaan')],
 'cursus-inductie.html': [('fig', 'Duw je de N-pool naar de spoel', 'lenz')],
 'cursus-kernverval.html': [('fig', 'Jodium-131 (T', 'halvering')],
 'cursus-gaswetten.html': [('voor', '<p>T staat altijd in <b>kelvin</b>', 'zuiger')],
 'cursus-warmte.html': [('voor', '<p>Een badkuip met lauw water', 'evenwicht')],
 'cursus-chemie-bindingen.html': [('fig', 'Natrium geeft één elektron af aan chloor', 'ionbinding')],
}
def schoon(s):
    s = re.sub(r'<!--dyn-->.*?<!--/dyn-->', '', s, flags=re.S)
    return re.sub(r'<div class="dyn" data-dyn="\w+"></div>', '', s)
for bestand, lijst in PLAN.items():
    pad = ROOT + bestand
    s = schoon(open(pad, encoding='utf-8').read())
    for soort, anker, w in lijst:
        div = f'<div class="dyn" data-dyn="{w}"></div>'
        if soort == 'fig':
            i = s.find(anker); assert i > 0, (bestand, anker)
            j = s.find('</figure>', i) + len('</figure>')
            s = s[:j] + div + s[j:]
        else:
            assert s.count(anker) == 1, (bestand, anker)
            s = s.replace(anker, div + anker)
    s = s.replace('</head>', '<!--dyn-->' + CSS + '<!--/dyn--></head>', 1)
    s = s.replace('</body>', '<!--dyn--><script>' + JS + '</script><!--/dyn--></body>', 1)
    open(pad, 'w', encoding='utf-8').write(s)
    print('dynamisch:', bestand, len(lijst))
