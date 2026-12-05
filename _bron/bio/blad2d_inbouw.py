"""Zet de eigen bladdoorsnede (img/bio-blad-doorsnede.svg, met nerf) in de cursus en in de tool.
Vervangt de tekening van Zephyris. Idempotent: zoekt de figuur via de figcaption."""
import json, re, pathlib, base64
R = pathlib.Path(__file__).resolve().parents[2]
d = json.loads((R / '_bron/bio/blad2d.json').read_text()); W, H, P = d['w'], d['h'], d['punten']
LINKS = ['waslaagje', 'dekweefsel', 'vulweefsel (dicht)', 'intercellulaire ruimte', 'vulweefsel (los)']
RECHTS = ['houtvaten', 'nerf (vaatbundel)', 'zeefvaten', 'sluitcellen', 'huidmondje']
CAP = '<figcaption>Dwarsdoorsnede van een blad met een nerf. Houtvaten rood, zeefvaten blauw.</figcaption>'
def label(naam, x, y, ly, kant):
    lx = -14 if kant == 'l' else W + 14; ex = 0 if kant == 'l' else W
    anch = 'end' if kant == 'l' else 'start'
    return (f'<path d="M{x},{y} L{ex - 6 if kant == "l" else ex + 6},{ly}" fill="none" stroke="#1D2A36" stroke-width="1.8"/>'
            f'<circle cx="{x}" cy="{y}" r="5" fill="#1D2A36"/>'
            f'<text x="{lx}" y="{ly + 8}" text-anchor="{anch}" font-size="24" font-weight="700" fill="#1D2A36" stroke="#fff" stroke-width="5" paint-order="stroke">{naam}</text>')
def ly_reeks(namen):
    ys = sorted((P[n][1], n) for n in namen); out = {}; vorig = -99
    for y, n in ys: y = max(y, vorig + 46); out[n] = y; vorig = y
    return out
def figuur():
    s = f'<svg viewBox="-280 0 {W + 560} {H}" width="640" xmlns="http://www.w3.org/2000/svg" font-family="Atkinson Hyperlegible,sans-serif"><image href="img/bio-blad-doorsnede.svg" x="0" y="0" width="{W}" height="{H}"/>'
    for namen, k in [(LINKS, 'l'), (RECHTS, 'r')]:
        ly = ly_reeks(namen)
        for n in namen: s += label(n, round(P[n][0]), round(P[n][1]), ly[n], k)
    return '<figure class="figuur">' + s + '</svg>' + CAP + '</figure>'
f = R / 'cursus-waterhuishouding-planten.html'; s = f.read_text(encoding='utf-8')
s = re.sub(r'<figure class="figuur"><svg[^>]*>(?:(?!</figure>).)*?(?:Zephyris|Dwarsdoorsnede van een blad met een nerf)(?:(?!</figure>).)*?</figure>', lambda m: figuur(), s, count=1, flags=re.S)
s = s.replace('<tr><td>vaatbundels</td><td>de <b>nerven</b> van het blad: ze brengen water aan en voeren assimilaten af.</td></tr>',
              '<tr><td>vaatbundels</td><td>de <b>nerven</b> van het blad. Bovenaan liggen de <b>houtvaten</b>: ze brengen water aan. Onderaan liggen de <b>zeefvaten</b>: ze voeren assimilaten af.</td></tr>')
s = s.replace('Het waslaagje zit op het bovenste dekweefsel, omdat', 'Het dikste waslaagje zit op het bovenste dekweefsel, omdat')
f.write_text(s, encoding='utf-8')
# tool: 2D-figuur vervangen, 3D-knoppen weg
t = R / 'biologie-prikkels.html'; s = t.read_text(encoding='utf-8')
uri = 'data:image/svg+xml;base64,' + base64.b64encode((R / 'img/bio-blad-doorsnede.svg').read_bytes()).decode()
s = re.sub(r'(const IMG=\{"blad": ")[^"]*(")', lambda m: m.group(1) + uri + m.group(2), s, count=1)
INFO = {'waslaagje': 'Dun, doorzichtig laagje op het dekweefsel. Het laat geen water door en <b>beperkt de verdamping</b>. Bovenaan is het dikker.',
        'dekweefsel': 'Eén laag doorzichtige cellen aan de boven- en onderkant. Het <b>beschermt</b> het blad en laat het licht door.',
        'vulweefsel (dicht)': 'Lange cellen <b>dicht tegen elkaar</b>, vol bladgroenkorrels. Hier gebeurt de meeste <b>fotosynthese</b>.',
        'vulweefsel (los)': 'Ronde cellen met bladgroenkorrels, <b>los</b> van elkaar.',
        'intercellulaire ruimte': 'De ruimte tussen de cellen van het losse vulweefsel. Daarin verspreiden <b>CO₂, O₂ en waterdamp</b> zich.',
        'nerf (vaatbundel)': 'Een <b>nerf</b> is een vaatbundel in het blad. Een ring van cellen houdt de vaten samen.',
        'houtvaten': '<b>Houtvaten</b> (rood) liggen bovenaan in de nerf. Ze brengen <b>water en mineralen</b> aan.',
        'zeefvaten': '<b>Zeefvaten</b> (blauw) liggen onderaan in de nerf. Ze voeren de <b>assimilaten</b> af.',
        'sluitcellen': 'Twee boonvormige cellen rond het huidmondje. Ze kunnen het huidmondje <b>openen en sluiten</b>.',
        'huidmondje': 'De opening tussen twee sluitcellen. Langs hier <b>komt CO₂ binnen</b> en gaan <b>O₂ en waterdamp naar buiten</b>.'}
pts = ','.join("{naam:'%s',x:%d,y:%d,kant:'%s',info:'%s'}" % (n, round(P[n][0]), round(P[n][1]), 'l' if n in LINKS else 'r', INFO[n]) for n in LINKS + RECHTS)
s = re.sub(r"labelFig\(\{wrap:'fig-blad',ctl:'ctl-blad',img:IMG\.blad,[^\n]*\n  punten:\[.*?\],noot:'[^']*'\}\);",
           lambda m: "labelFig({wrap:'fig-blad',ctl:'ctl-blad',img:IMG.blad,w:%d,h:%d,ml:300,mr:300,fs:24,r:22,gap:44,\n  punten:[%s],noot:'Houtvaten rood, zeefvaten blauw.'});" % (W, H, pts), s, count=1, flags=re.S)
s = s.replace('<button class="btn on" id="blad-2d">', '<button class="btn on" id="blad-2d" style="display:none">').replace('<button class="btn" id="blad-3d">', '<button class="btn" id="blad-3d" style="display:none">')
s = s.replace('Bladdoorsnede: Zephyris (Richard Wheeler), Wikimedia Commons, CC BY-SA 3.0. ', '')
t.write_text(s, encoding='utf-8')
print('blad2d ingebouwd')
# samenvattende tekening: vatenstelsel van wortel tot blad (in de samenvatting van het hoofdstuk)
f = R / 'cursus-waterhuishouding-planten.html'; s = f.read_text(encoding='utf-8')
FIG = ('<figure class="figuur" id="fig-vatenstelsel"><svg viewBox="0 0 1000 1000" width="620" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Het vatenstelsel van een plant"><image href="img/bio-vatenstelsel.svg" x="0" y="0" width="1000" height="1000"/></svg>'
       '<figcaption>Het vatenstelsel van een plant: de houtvaten (rood) en de zeefvaten (blauw) lopen van de wortel, door de stengel, tot in het blad.</figcaption></figure>')
s = re.sub(r'<figure class="figuur" id="fig-vatenstelsel">.*?</figure>', '', s, flags=re.S)
i = s.find('id="samenvatting"'); j = s.find('</h2>', i) + 5
s = s[:j] + FIG + s[j:]
f.write_text(s, encoding='utf-8'); print('vatenstelsel in de samenvatting')
