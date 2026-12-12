"""Optica 3NW vanaf 2027-2028: korter, zonder berekeningen in het eerste trimester, met kleur.

Afspraken (S, december 2026):
- Weerkaatsing: kleur van een voorwerp erbij (opslorpen en weerkaatsen; nuance: een lichtbron telt kleuren op).
  Gezichtsveld tekenen wordt uitbreiding; voor de toets alleen de dode hoek uitleggen.
- Lichtbreking: totale weerkaatsing kwalitatief; glasvezel en fata morgana worden uitbreiding.
- Lenzen: geen N = B/V, geen omvormen, geen vraagstukken. De vergrotingsfactor: voorwerp en beeld
  op de tekening meten met een lat en zeggen hoeveel keer het beeld groter of kleiner is.
Uitbreiding staat er nog (papier en online), met een label "Uitbreiding · niet voor de toets".
Idempotent: elke vervanging gebeurt alleen als de oude tekst er nog staat; nieuwe blokken hebben markers.
Draai NA kijkvragen.py, rekenverwijzingen.py, meerkeuze_rest.py en herhaling.py (hun inhoud is mee aangepast).
"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
UITBR = '<span class="uitbr" style="display:inline-block;font-size:.72em;font-weight:700;color:#475569;border:1px solid #94a3b8;border-radius:6px;padding:1px 7px;margin-left:8px;vertical-align:middle">Uitbreiding · niet voor de toets</span>'
INK, DIM = '#1D2A36', '#51606E'


def vervang(s, oud, nieuw, naam):
    if nieuw in s:
        return s
    assert s.count(oud) == 1, (naam, oud[:80])
    return s.replace(oud, nieuw)


def blok(s, marker, html, voor):
    """Zet html (met marker) vlak vóór 'voor'; vervangt een eerder blok met dezelfde marker."""
    s = re.sub(rf'<!--{marker}-->.*?<!--/{marker}-->', '', s, flags=re.S)
    assert s.count(voor) == 1, (marker, voor[:60])
    return s.replace(voor, f'<!--{marker}-->{html}<!--/{marker}-->' + voor)


def pijl(x, y0, h, kl, stip=False):
    """Verticale pijl vanaf de hoofdas (y0) met hoogte h (negatief = naar beneden)."""
    y1 = y0 - h
    d = -1 if h > 0 else 1
    st = ' stroke-dasharray="5 4"' if stip else ''
    return (f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1 - d*6}" stroke="{kl}" stroke-width="3"{st}/>'
            f'<path d="M{x} {y1} l-6 {-d*12} h12 z" fill="{kl}"/>')


def lens(x, y0, half=70):
    return (f'<line x1="{x}" y1="{y0-half}" x2="{x}" y2="{y0+half}" stroke="#1d4ed8" stroke-width="2.5"/>'
            f'<path d="M{x} {y0-half-10} l-6 14 h12 z" fill="#1d4ed8"/><path d="M{x} {y0+half+10} l-6 -14 h12 z" fill="#1d4ed8"/>')


def lbl(x, y, t, kl=INK, anchor='middle', w='700'):
    return f'<text x="{x}" y="{y}" fill="{kl}" font-size="13" font-weight="{w}" text-anchor="{anchor}" font-family="Atkinson Hyperlegible,sans-serif">{t}</text>'


def meetfig(hv, hb, v, b, rechtop=False):
    """Voorwerp en beeld zonder stralen, om te meten. Plaatsen kloppen fysisch: beeld/voorwerp = b/v."""
    W, H, y0, xl = 540, 260, 130, 260
    g = [f'<svg viewBox="0 0 {W} {H}" width="{W}" xmlns="http://www.w3.org/2000/svg"><rect width="{W}" height="{H}" fill="#fff"/>',
         f'<line x1="10" y1="{y0}" x2="{W-10}" y2="{y0}" stroke="{INK}" stroke-width="1.5"/>', lens(xl, y0, 100)]
    xv = xl - v
    g += [pijl(xv, y0, hv, '#dc2626'), lbl(xv, y0 - hv - 8, 'voorwerp', '#dc2626')]
    if rechtop:
        xb = xl - b
        g += [pijl(xb, y0, hb, '#2563eb', stip=True), lbl(xb, y0 - hb - 8, 'beeld', '#2563eb')]
    else:
        xb = xl + b
        g += [pijl(xb, y0, -hb, '#2563eb'), lbl(xb, y0 + hb + 18, 'beeld', '#2563eb')]
    return ''.join(g) + '</svg>'


def constructiefig():
    """Constructie met twee hoofdstralen: voorwerp tussen F en 2F, beeld 2 keer zo groot."""
    W, H, y0, xl, f = 600, 230, 100, 300, 60
    xv, hv, xb, hb = xl - 90, 40, xl + 180, 80
    g = [f'<svg viewBox="0 0 {W} {H}" width="{W}" xmlns="http://www.w3.org/2000/svg"><rect width="{W}" height="{H}" fill="#fff"/>',
         f'<line x1="10" y1="{y0}" x2="{W-10}" y2="{y0}" stroke="{INK}" stroke-width="1.5"/>', lens(xl, y0, 90)]
    for x, t in ((xl - 2*f, '2F'), (xl - f, 'F'), (xl + f, "F'"), (xl + 2*f, "2F'")):
        g.append(f'<line x1="{x}" y1="{y0-5}" x2="{x}" y2="{y0+5}" stroke="{INK}" stroke-width="2"/>' + lbl(x, y0 + 20, t))
    g.append(f'<circle cx="{xl}" cy="{y0}" r="3" fill="{INK}"/>' + lbl(xl + 8, y0 - 6, 'O', INK, 'start'))
    oranje = '#f59e0b'
    g.append(f'<polyline points="{xv},{y0-hv} {xl},{y0-hv} {xb},{y0+hb}" fill="none" stroke="{oranje}" stroke-width="2"/>')
    g.append(f'<line x1="{xv}" y1="{y0-hv}" x2="{xb}" y2="{y0+hb}" stroke="{oranje}" stroke-width="2"/>')
    g.append(pijl(xv, y0, hv, '#dc2626') + lbl(xv - 10, y0 - hv + 4, 'V', '#dc2626', 'end'))
    g.append(pijl(xb, y0, -hb, '#2563eb') + lbl(xb + 10, y0 + hb - 4, 'B', '#2563eb', 'start'))
    for x, y1, y2, t, kl, a in ((xv - 34, y0 - hv, y0, 'meet V', '#dc2626', 'end'), (xb + 34, y0, y0 + hb, 'meet B', '#2563eb', 'start')):
        g.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{kl}" stroke-width="1.2"/>'
                 f'<line x1="{x-5}" y1="{y1}" x2="{x+5}" y2="{y1}" stroke="{kl}" stroke-width="1.2"/><line x1="{x-5}" y1="{y2}" x2="{x+5}" y2="{y2}" stroke="{kl}" stroke-width="1.2"/>'
                 + lbl(x + (-8 if a == 'end' else 8), (y1 + y2) / 2 + 4, t, kl, a, '600'))
    return ''.join(g) + '</svg>'


def kleurfig():
    """Evenwijdige bundel wit licht op een rode trui: alleen rood wordt weerkaatst, groen en blauw worden opgeslorpt."""
    W, H, yt = 560, 240, 190
    g = [f'<svg viewBox="0 0 {W} {H}" width="{W}" xmlns="http://www.w3.org/2000/svg"><rect width="{W}" height="{H}" fill="#fff"/>',
         f'<rect x="200" y="{yt}" width="150" height="30" rx="4" fill="#dc2626" stroke="{INK}" stroke-width="1.6"/>', lbl(275, yt + 46, 'rode trui', DIM, 'middle', '600'),
         lbl(95, 38, 'wit licht', DIM, 'middle', '600')]
    dx, dy = 170, 136                                   # zelfde richting voor elke straal: evenwijdig
    for xe, kl in ((240, '#2563eb'), (270, '#16a34a'), (300, '#dc2626')):
        g.append(f'<line x1="{xe-dx}" y1="{yt-dy}" x2="{xe}" y2="{yt}" stroke="{kl}" stroke-width="2.5"/>')
        if kl == '#dc2626':
            g.append(f'<line x1="{xe}" y1="{yt}" x2="{xe+180}" y2="{yt-144}" stroke="{kl}" stroke-width="2.5"/>'
                     f'<path d="M{xe+180} {yt-144} l-14 2 l6 10 z" fill="{kl}"/>')
        else:
            g.append(f'<line x1="{xe-6}" y1="{yt-6}" x2="{xe+6}" y2="{yt+6}" stroke="{kl}" stroke-width="2"/><line x1="{xe-6}" y1="{yt+6}" x2="{xe+6}" y2="{yt-6}" stroke="{kl}" stroke-width="2"/>')
    g.append(f'<ellipse cx="500" cy="38" rx="20" ry="12" fill="#fff" stroke="{INK}" stroke-width="1.6"/><circle cx="496" cy="38" r="5" fill="{INK}"/>' + lbl(500, 68, 'oog', DIM, 'middle', '600'))
    g.append(lbl(385, 162, 'rood: weerkaatst', '#dc2626', 'start', '600'))
    g.append(lbl(385, 180, 'groen, blauw: opgeslorpt (×)', DIM, 'start', '600'))
    return ''.join(g) + '</svg>'


# ======================= WEERKAATSING =======================
f = R / 'cursus-weerkaatsing.html'
s = f.read_text(encoding='utf-8')
KLEUR = ('<h3>Kleur: waarom is een trui rood?</h3>'
         '<div class="idee" style="background:#FEF9C3;border-left:4px solid #CA8A04;border-radius:0 10px 10px 0;padding:10px 14px;margin:6px 0 14px">'
         '<b style="color:#854D0E">Het idee.</b> Een voorwerp maakt zelf geen kleur. Het slorpt een deel van het licht op en weerkaatst de rest. '
         'Wat het weerkaatst, zie je.</div>'
         '<div class="kader"><div class="kop">Ken dit · De kleur van een voorwerp</div>'
         '<p><b>Wit licht</b> (zonlicht, licht van een lamp) bevat <b>alle kleuren</b>.</p>'
         '<p>Een voorwerp <b>slorpt</b> een deel van de kleuren <b>op</b> en <b>weerkaatst</b> de rest. De kleur die je ziet, is de kleur van het '
         '<b>weerkaatste licht</b>.</p><p><b>Wit</b>: alle kleuren worden weerkaatst. <b>Zwart</b>: alle kleuren worden opgeslorpt.</p></div>'
         f'<figure class="figuur">{kleurfig()}<figcaption>Een rode trui in wit licht: rood wordt weerkaatst, de andere kleuren worden opgeslorpt.</figcaption></figure>'
         '<p>Kleur is dus eigenlijk <b>wat overblijft</b>. Een rode trui slorpt alle kleuren op, behalve rood. Schijn je met <b>blauw licht</b> op een rode trui, '
         'dan is er geen rood licht om te weerkaatsen: de trui lijkt <b>zwart</b>. Een groen blad slorpt vooral rood en blauw licht op: '
         'de plant gebruikt die energie voor de fotosynthese.</p>'
         '<p><b>Bij een lichtbron is het anders.</b> Een gsm-scherm maakt zelf licht, met kleine rode, groene en blauwe puntjes. '
         'Daar tel je kleuren <b>op</b>: rood, groen en blauw samen geven wit.</p>')
s = blok(s, 'kleur', KLEUR, '<div class="kijk"><p class="kijk-v"><b>Kijk terug naar de figuur.</b> Waarom zie je jezelf niet in een muur')
s = vervang(s, '2. Waarom verblindt een nat wegdek ’s nachts meer dan een droog?</p>',
            '2. Waarom lijkt een rode trui zwart als je er met blauw licht op schijnt?</p>', 'TJ3 vraag')
s = vervang(s, '<li><span class="stap">2</span> Water maakt het wegdek glad: het licht van koplampen wordt regelmatig weerkaatst, recht in je ogen.</li>',
            '<li><span class="stap">2</span> De trui weerkaatst alleen rood licht. In blauw licht is er geen rood: alles wordt opgeslorpt, dus je ziet zwart.</li>', 'TJ3 antw')
s = vervang(s, '<h2><span class="nr">3</span>Regelmatige en diffuse weerkaatsing</h2>', '<h2><span class="nr">3</span>Regelmatige en diffuse weerkaatsing; kleur</h2>', 'kop3')
# gezichtsveld: uitbreiding, alleen de dode hoek voor de toets
s = vervang(s, '<h2><span class="nr">5</span>Gezichtsveld</h2>', f'<h2><span class="nr">5</span>Gezichtsveld en dode hoek{UITBR}</h2>'
            '<p style="font-size:.95em;color:#475569;margin:4px 0 10px"><b>Voor de toets</b> moet je alleen kunnen uitleggen wat de <b>dode hoek</b> is, '
            'met een voorbeeld uit het verkeer (Test jezelf, vraag 2). Het gezichtsveld tekenen is uitbreiding.</p>', 'kop5')
for nr, t in (('9', 'Gezichtsveld tekenen'), ('10', 'Gezichtsveld bij een kleinere spiegel')):
    s = vervang(s, f'<span class="nr">{nr}</span>{t}</div>', f'<span class="nr">{nr}</span>{t}{UITBR}</div>', 'oef' + nr)
s = vervang(s, '<span class="nr">11</span>Redeneren: gezichtsveld</div>', '<span class="nr">11</span>Redeneren: kleur</div>', 'oef11 titel')
s = vervang(s, '<div class="tekst">Leg uit.<ol class="deelvragen" type="a"><li>Wat gebeurt er met het gezichtsveld als je dichter bij de spiegel gaat staan?</li><li>Een chauffeur van een vrachtwagen ziet een fietser naast zich niet. Waarom?</li><li>Waarom hangt er aan een uitrit van een parking soms een spiegel?</li></ol></div>',
            '<div class="tekst">Leg uit.<ol class="deelvragen" type="a"><li>Een banaan is geel in wit licht. Welk licht weerkaatst ze, en wat gebeurt er met de andere kleuren?</li><li>Welke kleur heeft een wit T-shirt in rood licht?</li><li>Waarom wordt een zwarte auto in de zon warmer dan een witte?</li></ol></div>', 'oef11 tekst')
s = vervang(s, '<li><span class="stap">a</span> Het gezichtsveld wordt groter: O\' komt dichter bij de spiegel, de randen gaan verder open.</li><li><span class="stap">b</span> De fietser zit in de dode hoek: buiten het gezichtsveld van de spiegels.</li><li><span class="stap">c</span> Met de spiegel komt de straat (die je zelf niet ziet) in je gezichtsveld.</li></ol><div class="besluit">Wat buiten het gezichtsveld ligt, zie je niet in de spiegel.</div>',
            '<li><span class="stap">a</span> Ze weerkaatst geel licht; de andere kleuren worden opgeslorpt.</li><li><span class="stap">b</span> Rood: wit weerkaatst alle kleuren, maar er is alleen rood licht.</li><li><span class="stap">c</span> Zwart slorpt alle kleuren op: al die energie warmt de auto op. Wit weerkaatst bijna alles.</li></ol><div class="besluit">Je ziet de kleur van het licht dat een voorwerp weerkaatst.</div>', 'oef11 opl')
s = vervang(s, '<li>aan een voorwerp uitleggen hoe je ziet dat het een regelmatig of een onregelmatig oppervlak heeft;</li>',
            '<li>aan een voorwerp uitleggen hoe je ziet dat het een regelmatig of een onregelmatig oppervlak heeft;</li><li>uitleggen waarom een voorwerp een bepaalde <b>kleur</b> heeft (opslorpen en weerkaatsen);</li>', 'doel kleur')
s = vervang(s, '<li>het <b>gezichtsveld</b> van een spiegel tekenen met het stappenplan, en het belang ervan met voorbeelden aangeven.</li>',
            '<li>met een voorbeeld uit het verkeer uitleggen wat de <b>dode hoek</b> van een spiegel is.</li>', 'doel gezichtsveld')
s = vervang(s, '<p><b>Gezichtsveld</b>: spiegelbeeld O\' van het oog, rechten door de uiteinden van de spiegel.</p>',
            '<p><b>Kleur</b>: een voorwerp slorpt een deel van het licht op en weerkaatst de rest; je ziet de kleur van het weerkaatste licht. Wit: alles weerkaatst. Zwart: alles opgeslorpt.</p>'
            '<p><b>Dode hoek</b>: wat buiten het gezichtsveld van de spiegels valt, ziet de chauffeur niet.</p>', 'samenvatting')
m = re.search(r'(<section class="blok" id="begrippen".*?)(</table>)', s, re.S)
if 'opslorpen</th>' not in m.group(1):
    s = s[:m.start(2)] + ('<tr><th style="text-align:left;white-space:nowrap">opslorpen</th><td>licht verdwijnt in het voorwerp (het wordt warmer)</td></tr>'
                          '<tr><th style="text-align:left;white-space:nowrap">kleur van een voorwerp</th><td>de kleur van het licht dat het voorwerp weerkaatst</td></tr>') + s[m.start(2):]
f.write_text(s, encoding='utf-8')

# ======================= LICHTBREKING =======================
f = R / 'cursus-lichtbreking.html'
s = f.read_text(encoding='utf-8')
s = vervang(s, '<h3>Glasvezel</h3>', f'<h3>Glasvezel{UITBR}</h3>', 'glasvezel')
s = vervang(s, '<h3>Fata morgana</h3>', f'<h3>Fata morgana{UITBR}</h3>', 'fata')
s = vervang(s, '<span class="nr">10</span>Glasvezel en fata morgana</div>', f'<span class="nr">10</span>Glasvezel en fata morgana{UITBR}</div>', 'oef10')
s = vervang(s, '2. Hoe blijft licht in een glasvezel?</p>', '2. Noem de twee voorwaarden voor totale weerkaatsing.</p>', 'TJ q2')
s = vervang(s, '<li><span class="stap">2</span> Het valt telkens met een invalshoek groter dan de grenshoek op de wand: totale weerkaatsing.</li>',
            '<li><span class="stap">2</span> Het licht gaat van dicht naar ijl, en de invalshoek is groter dan de grenshoek.</li>', 'TJ a2')
s = s.replace('<li>een <b>fata morgana</b> verklaren met een tekening;</li><li>de werking van een <b>glasvezelkabel</b> uitleggen.</li>', '')  # lesdoelen: uitbreiding
s = vervang(s, 'Toepassingen: <b>glasvezel</b>, <b>fata morgana</b>.</p>', 'Uitbreiding: glasvezel, fata morgana.</p>', 'samenv')
f.write_text(s, encoding='utf-8')

# ======================= LENZEN =======================
f = R / 'cursus-lenzen.html'
s = f.read_text(encoding='utf-8')
s = vervang(s, '<li>Een formule met een breuk <b>omvormen</b>, bv. a = b / c → b = a · c.</li>', '<li>Met een <b>lat</b> een lengte meten in cm en mm.</li>', 'vk')
s = vervang(s, '<li>met het principe van <b>gelijkvormigheid</b> de vergrotingsfactor van een bolle lens berekenen;</li><li>de formule voor de <b>vergrotingsfactor</b> gebruiken en omvormen om de grootte van beeld of voorwerp, of de beeld- en voorwerpsafstand te berekenen.</li>',
            '<li>op een tekening het voorwerp en het beeld <b>meten</b> en zeggen hoeveel keer het beeld groter of kleiner is (de <b>vergrotingsfactor</b>).</li>', 'doelen')
D3 = ('<section class="blok" id="deel3" data-vrij="deel3">\n<h2><span class="nr">3</span>Vergrotingsfactor</h2>'
      '<div class="edi"><div class="kop">Wisbordvragen (alleen voor de leerkracht)</div><h4>Start</h4><ol><li><span class="wb">Wat betekent "vergroot"?</span> <span class="antw">→ groter dan het voorwerp</span></li></ol>'
      '<h4>Tijdens de uitleg</h4><ol><li><span class="wb">Voorwerp 2 cm, beeld 6 cm: hoeveel keer groter?</span> <span class="antw">→ 3 keer</span></li>'
      '<li><span class="wb">Voorwerp 4 cm, beeld 2 cm: vergroot of verkleind?</span> <span class="antw">→ verkleind, half zo groot</span> <span class="fout">(fout: 2 keer vergroot)</span></li></ol>'
      '<h4>Einde</h4><ol><li><span class="wb">Waar staat het voorwerp als het beeld even groot is?</span> <span class="antw">→ in 2F</span></li></ol></div>'
      '<div class="idee" style="background:#FEF9C3;border-left:4px solid #CA8A04;border-radius:0 10px 10px 0;padding:10px 14px;margin:6px 0 14px"><b style="color:#854D0E">Het idee.</b> '
      'Op je constructie meet je het voorwerp en het beeld. Zo zie je hoeveel keer het beeld groter of kleiner is.</div>'
      '<div class="kader"><div class="kop">Ken dit · Vergrotingsfactor</div><p>De <b>vergrotingsfactor</b> zegt <b>hoeveel keer</b> het beeld groter is dan het voorwerp.</p>'
      '<p>Meet op de tekening met je lat de lengte van het <b>voorwerp</b> en van het <b>beeld</b>. Vergelijk: hoeveel keer past het voorwerp in het beeld?</p>'
      '<p>Groter dan 1: <b>vergroot</b>. Gelijk aan 1: <b>even groot</b>. Kleiner dan 1: <b>verkleind</b>. De vergrotingsfactor heeft geen eenheid.</p></div>\n'
      f'<figure class="figuur">{constructiefig()}<figcaption>Meet het voorwerp V en het beeld B met je lat.</figcaption></figure>\n'
      '<p><b>Uitgewerkt voorbeeld · Hoeveel keer groter?</b> Het voorwerp staat tussen F en 2F. Hoeveel keer groter is het beeld?</p>'
      '<ol><li><b>Meet het voorwerp:</b> V = 2,0 cm.</li><li><b>Meet het beeld:</b> B = 4,0 cm. Meet de lengte van de pijl, ook al staat het beeld omgekeerd, onder de hoofdas.</li>'
      '<li><b>Vergelijk:</b> 4,0 cm is 2 keer 2,0 cm. Het beeld is <b>2 keer zo groot</b>: vergroot.</li>'
      '<li><b>Controle:</b> het voorwerp staat tussen F en 2F, dus het beeld moet vergroot zijn. Klopt.</li></ol>'
      '<div style="background:#FFF7ED;border-left:4px solid #D97706;border-radius:0 8px 8px 0;padding:8px 12px;margin:12px 0"><b style="color:#B45309">Let op.</b> '
      'Meet altijd van de <b>hoofdas</b> tot de <b>top van de pijl</b>, niet vanaf de rand van het blad. Een omgekeerd beeld meet je naar beneden.</div>'
      '<div class="kijk"><p class="kijk-v"><b>Kijk terug naar de figuur.</b> Hoeveel keer groter is het beeld? Waar staat het voorwerp?</p>'
      '<p class="kijk-z"><i>Begin je antwoord zo:</i> “Het beeld is … keer zo groot, want het voorwerp staat …”</p>'
      '<details class="kijk-antw"><summary>Toon het antwoord</summary><p>Het beeld is 2 keer zo groot, want het voorwerp staat tussen F en 2F.</p></details><!--/kijk--></div>'
      '<div class="denk" data-vrij="denk_4">\n  <div class="vraag"><div class="kop">Denkvraag</div><p>Bij een fototoestel is het beeld op de sensor veel kleiner dan het voorwerp. '
      'Is de vergrotingsfactor dan groter of kleiner dan 1? Waar staat het voorwerp?</p></div>\n'
      '  <div class="onder"><div class="redenering"><ol><li><span class="stap">Grootte</span> Het beeld is kleiner dan het voorwerp: de vergrotingsfactor is kleiner dan 1.</li>'
      '<li><span class="stap">Plaats</span> Een verkleind, omgekeerd, reëel beeld krijg je als het voorwerp voorbij 2F staat.</li></ol>'
      '<div class="besluit">Kleiner dan 1: het voorwerp staat voorbij 2F.</div></div></div>\n</div>'
      '<div class="denk" data-vrij="denk_103">\n  <div class="vraag"><div class="kop">Denkvraag</div><p><b>Test jezelf.</b> Kan je dit uitleggen zonder in je cursus te kijken?<br>'
      '1. Hoe vind je op een constructie hoeveel keer het beeld groter is dan het voorwerp?<br>'
      '2. Het voorwerp is 3,0 cm, het beeld is 1,0 cm. Is het beeld vergroot of verkleind? Hoeveel keer?</p></div>\n'
      '  <div class="onder"><div class="redenering"><ol><li><span class="stap">1</span> Meet het voorwerp en het beeld met je lat, van de hoofdas tot de top van de pijl, en vergelijk.</li>'
      '<li><span class="stap">2</span> Verkleind: het beeld is 3 keer kleiner dan het voorwerp.</li></ol>'
      '<div class="besluit">Lukt het niet? Lees het idee en het uitgewerkte voorbeeld opnieuw.</div></div></div>\n</div>\n</section>')
if 'Meet het voorwerp V en het beeld B met je lat.' not in s:
    s = re.sub(r'<section class="blok" id="deel3" data-vrij="deel3">.*?</section>', lambda m: D3, s, count=1, flags=re.S)
else:
    s = re.sub(r'<section class="blok" id="deel3" data-vrij="deel3">.*?</section>', lambda m: D3, s, count=1, flags=re.S)

MEET = 'Meet het voorwerp en het beeld op je tekening. Hoeveel keer groter of kleiner is het beeld?'
s = vervang(s, 'Construeer het beeld. Noteer grootte, aard, stand en een toepassing. Meet de grootte van het beeld en de beeldafstand en bereken de vergrotingsfactor.',
            'Construeer het beeld. Noteer grootte, aard, stand en een toepassing. ' + MEET, 'oef5 t')
s = vervang(s, '<li><span class="stap">N</span> N = b/v = 6/6 = 1</li>', '<li><span class="stap">Meten</span> beeld en voorwerp zijn even lang: vergrotingsfactor 1</li>', 'oef5 N')
s = vervang(s, '<div class="besluit">Omgekeerd, even groot, reëel; N = 1.</div>', '<div class="besluit">Omgekeerd, even groot (vergrotingsfactor 1), reëel.</div>', 'oef5 b')
s = vervang(s, 'Construeer het beeld vanuit de top van de pijl. Noteer grootte, aard, stand en een toepassing. Meet de beeldgrootte en de beeldafstand en bereken de vergrotingsfactor.',
            'Construeer het beeld vanuit de top van de pijl. Noteer grootte, aard, stand en een toepassing. ' + MEET, 'oef6 t')
s = vervang(s, '<li><span class="stap">N</span> B = 1,5 cm, V = 3 cm: N = B / V = 1,5 cm / 3 cm = 0,5 (controle: b / v = 4,5 cm / 9 cm = 0,5)</li>',
            '<li><span class="stap">Meten</span> het beeld is half zo lang als het voorwerp: 2 keer kleiner (vergrotingsfactor 0,5)</li>', 'oef6 N')
s = vervang(s, '<div class="besluit">Omgekeerd, verkleind, reëel; N = 0,5.</div>', '<div class="besluit">Omgekeerd, verkleind (half zo groot), reëel.</div>', 'oef6 b')
s = vervang(s, '<li><span class="stap">N</span> N = 7,5 / 5 = 1,5: B = 2,25 cm</li>', '<li><span class="stap">Meten</span> het beeld is 1,5 keer zo lang als het voorwerp</li>', 'oef7 N')
s = vervang(s, '<li><span class="stap">Grootte</span> vergroot (N = 3)</li>', '<li><span class="stap">Grootte</span> vergroot, 3 keer zo groot</li>', 'oef9 N')

O14 = ('<div class="oef" data-vrij="opl_14">\n  <div class="titel"><span class="nr">14</span>Hoeveel keer groter? Meet!</div>\n'
       '  <div class="tekst">Meet telkens het voorwerp en het beeld met je lat. Hoeveel keer groter of kleiner is het beeld? Is het vergroot, verkleind of even groot?'
       f'<figure class="figuur">{meetfig(36, 108, 80, 240)}<figcaption>a</figcaption></figure>'
       f'<figure class="figuur">{meetfig(90, 30, 210, 70)}<figcaption>b</figcaption></figure>'
       f'<figure class="figuur">{meetfig(60, 60, 120, 120)}<figcaption>c</figcaption></figure>'
       f'<figure class="figuur">{meetfig(36, 90, 48, 120, rechtop=True)}<figcaption>d</figcaption></figure></div>\n'
       '  <div class="onder" style="margin-top:8px"></div>\n'
       '  <div class="redenering"><ol><li><span class="stap">a</span> het beeld is 3 keer zo lang: 3 keer vergroot</li>'
       '<li><span class="stap">b</span> het beeld is 3 keer korter: verkleind (3 keer kleiner)</li>'
       '<li><span class="stap">c</span> even lang: even groot</li>'
       '<li><span class="stap">d</span> het beeld is 2,5 keer zo lang: vergroot (rechtop en virtueel)</li></ol>'
       '<div class="besluit">Groter dan het voorwerp: vergroot. Kleiner: verkleind.</div></div>\n</div>\n')
O15 = ('<div class="oef" data-vrij="opl_15">\n  <div class="titel"><span class="nr">15</span>Waar staat het voorwerp?</div>\n'
       '  <div class="tekst">Je kent het beeld. Waar staat het voorwerp: voorbij 2F, in 2F, tussen F en 2F of tussen F en de lens?'
       '<ol class="deelvragen" type="a"><li>Het beeld is 3 keer zo groot en omgekeerd.</li><li>Het beeld is even groot en omgekeerd.</li>'
       '<li>Het beeld is half zo groot en omgekeerd.</li><li>Het beeld is 3 keer zo groot en rechtop.</li></ol></div>\n'
       '  <div class="onder" style="margin-top:8px"></div>\n'
       '  <div class="redenering"><ol><li><span class="stap">a</span> tussen F en 2F</li><li><span class="stap">b</span> in 2F</li>'
       '<li><span class="stap">c</span> voorbij 2F</li><li><span class="stap">d</span> tussen F en de lens (vergrootglas)</li></ol>'
       '<div class="besluit">Gebruik de vijf posities van deel 2.</div></div>\n</div>\n')
for nr, nieuw in (('14', O14), ('15', O15)):
    i = s.index(f'<div class="oef" data-vrij="opl_{nr}">'); j = s.index('<div class="oef', i + 20)
    s = s[:i] + nieuw + s[j:]
s = vervang(s, 'Het scherm staat 3,0 m van de lens.<ol class="deelvragen" type="a"><li>Bereken de vergrotingsfactor.</li><li>Hoe ver staat het beeldje van de lens?</li></ol>',
            'Het scherm staat 3,0 m van de lens.<ol class="deelvragen" type="a"><li>Is het beeld vergroot of verkleind? Reëel of virtueel?</li><li>Waar staat het beeldje: voorbij 2F, in 2F of tussen F en 2F?</li><li>Waarom zet men het beeldje ondersteboven in de beamer?</li></ol>', 'oef16 t')
s = vervang(s, '<li><span class="stap">Gegeven</span> V = 2,0 cm&emsp;&emsp;B = 1,2 m = 120 cm&emsp;&emsp;b = 3,0 m = 300 cm</li><li><span class="stap">a</span> N = B / V = 120 cm / 2,0 cm = 60</li><li><span class="stap">b</span> v = b / N = 300 cm / 60 = 5,0 cm</li></ol><div class="besluit">N = 60; het beeldje staat 5,0 cm van de lens (tussen F en 2F).</div>',
            '<li><span class="stap">a</span> vergroot (1,2 m tegenover 2,0 cm) en reëel (het staat op een scherm)</li><li><span class="stap">b</span> tussen F en 2F</li><li><span class="stap">c</span> het beeld is omgekeerd; zo staat het op het scherm rechtop</li></ol><div class="besluit">Een beamer: voorwerp tussen F en 2F, beeld vergroot, omgekeerd en reëel.</div>', 'oef16 o')
s = vervang(s, '<p>De vergrotingsfactor van een lens is 2. Wat weet je dan zeker?</p><ol type="a"><li>het voorwerp is 2 keer zo groot als het beeld</li><li>het beeld staat 2 keer zo ver van de lens als het voorwerp</li><li>de brandpuntsafstand is 2 cm</li><li>het beeld staat rechtop</li></ol>',
            '<p>Het beeld is 2 keer zo groot als het voorwerp. Wat weet je dan zeker?</p><ol type="a"><li>het voorwerp staat voorbij 2F</li><li>het voorwerp staat dichter bij de lens dan 2F</li><li>de brandpuntsafstand is 2 cm</li><li>het beeld staat rechtop</li></ol>', 'mc21 t')
s = vervang(s, '<li><span class="stap">Antwoord</span> b) het beeld staat 2 keer zo ver van de lens als het voorwerp</li><li><span class="stap">Waarom</span> N = b/v = B/V. N = 2 betekent b = 2 · v en B = 2 · V.</li></ol><div class="besluit">N zegt hoeveel keer het beeld groter is dan het voorwerp.</div>',
            '<li><span class="stap">Antwoord</span> b) het voorwerp staat dichter bij de lens dan 2F</li><li><span class="stap">Waarom</span> Vergroot krijg je alleen tussen F en 2F of tussen F en de lens. Rechtop is niet zeker: dat geldt alleen tussen F en de lens.</li></ol><div class="besluit">Vergroot: het voorwerp staat dichter bij de lens dan 2F.</div>', 'mc21 o')
s = vervang(s, 'c) Bereken de vergrotingsfactor als het beeld 6,0 cm achter de lens ligt.', 'c) Waar ligt het beeld: tussen F\' en 2F\', in 2F\' of voorbij 2F\'?', 'G3 t')
s = vervang(s, '<li><span class="stap">c</span> N = b / v = 6,0 cm / 12 cm = 0,50</li></ol><div class="besluit">N = 0,50: het beeld is half zo groot.</div>',
            '<li><span class="stap">c</span> tussen F\' en 2F\'</li></ol><div class="besluit">Voorwerp voorbij 2F: beeld tussen F\' en 2F\', omgekeerd, verkleind, reëel.</div>', 'G3 o')
s = vervang(s, 'Construeer het beeld op schaal (1 hokje ≙ 2 cm) en bereken de grootte van het beeld.', 'Construeer het beeld op schaal (1 hokje ≙ 2 cm). Meet hoeveel hokjes hoog het beeld is: hoe groot is het beeld in het echt, en hoeveel keer groter dan de dia?', 'U1 t')
s = vervang(s, 'Construeer dan, en reken pas daarna met de vergrotingsfactor.', 'Construeer dan, en meet pas daarna.', 'U1 tip')
s = vervang(s, '<li><span class="stap">N</span> N = b / v = 60 cm ÷ 12 cm = 5,0.</li><li><span class="stap">B</span> B = N · V = 5,0 · 3,0 cm = 15 cm.</li>',
            '<li><span class="stap">Meten</span> het beeld is 7,5 hokjes hoog: 7,5 · 2 cm = 15 cm, 5 keer zo groot als de dia (3,0 cm).</li>', 'U1 o')
s = vervang(s, '<tr><th style="text-align:left;white-space:nowrap">brandpunt F</th><td>punt waar evenwijdige stralen samenkomen</td></tr>',
            '<tr><th style="text-align:left;white-space:nowrap">brandpunten F en F\'</th><td>F\': punt waar evenwijdige stralen na de lens samenkomen; F ligt aan de kant van het voorwerp</td></tr>', 'begrip F')
s = re.sub(r'(<th style="text-align:left;white-space:nowrap">vergrotingsfactor N</th><td>).*?(</td></tr>)',
           r'<th style="text-align:left;white-space:nowrap">vergrotingsfactor</th><td>hoeveel keer het beeld groter is dan het voorwerp; meet beide op de tekening</td></tr>', s, count=1)
s = vervang(s, '<p><b>Vergrotingsfactor</b>: N = B / V = b / v (gelijkvormige driehoeken). Omvormen: B = N · V, b = N · v.</p>',
            '<p><b>Vergrotingsfactor</b>: meet voorwerp en beeld op de tekening; hoeveel keer is het beeld groter? Meer dan 1: vergroot · 1: even groot · minder dan 1: verkleind.</p>', 'samenv')
f.write_text(s, encoding='utf-8')
print('optica 2027: weerkaatsing, lichtbreking en lenzen bijgewerkt')
