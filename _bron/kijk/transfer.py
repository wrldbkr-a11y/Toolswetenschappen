"""Transfer: zelfde principe, andere verpakking (LPD 1F – verbanden tussen grootheden).

Per gekozen principe één transferreeks (direct → verwoord → verstopt → valstrik) en één sorteeropdracht.
Ze komen IN DE PLAATS van een directe toepassing (zelfde nummer, zelfde plaats): er komt geen oefening bij.
Vaste vraag bovenaan de reeks: Wat verandert er? Wat blijft gelijk? Hoeveel keer?
In de leerkrachtversie: een label LPD 1F (vak .edi).
Idempotent: markers <!--transfer:N--> … <!--/transfer:N-->. Draai na de cursusbouw, vóór lettertype.py.
"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]

VAST = ('<p class="vaste-vraag"><b>Vraag je telkens af:</b> Wat verandert er? Wat blijft gelijk? Hoeveel keer?</p>')


def lk(tekst):
    return f'<div class="edi"><div class="kop">LPD 1F – verbanden tussen grootheden (alleen voor de leerkracht)</div><p>{tekst}</p></div>'


def oef(nr, titel, intro, deel, stappen, besluit, lktekst):
    li = ''.join(f'<li>{d}</li>' for d in deel)
    st = ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen)
    return (f'<!--transfer:{nr}--><div class="oef" data-vrij="opl_{nr}">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n'
            f'  <div class="tekst">{intro}<ol class="deelvragen" type="a">{li}</ol>{lk(lktekst)}</div>\n  <div class="onder" style="margin-top:8px"></div>\n'
            f'  <div class="redenering"><ol>{st}</ol><div class="besluit">{besluit}</div></div>\n</div><!--/transfer:{nr}-->')


T = {
    # ---------- Traagheid en resulterende kracht (3NW, Kracht en beweging) ----------
    'cursus-krachten-beweging.html': {
        '18': oef('18', 'Zelfde principe, andere verpakking: resulterende kracht en snelheid',
                  'Vier situaties. Ze lijken verschillend, maar achter elke situatie zit hetzelfde principe. Bereken niets: redeneer.' + VAST,
                  ['De resulterende kracht op een winkelkar is nul. Wat gebeurt er met de snelheid van de kar?',
                   'Een fietser trapt even hard vooruit als de wrijving en de lucht haar samen tegenhouden. Wordt ze sneller, trager, of blijft ze even snel?',
                   'Een trein rijdt op een recht stuk spoor. De snelheidsmeter staat al vijf minuten op 120 km/h. Hoe groot is de resulterende kracht op de trein? Hoe groot is de aandrijfkracht vergeleken met de wrijving?',
                   'Een auto neemt een bocht. De snelheidsmeter blijft op 50 km/h staan. Is de resulterende kracht op de auto nul? Leg uit.'],
                  [('a', 'F<sub>r</sub> = 0 → de snelheid verandert niet. Staat de kar stil, dan blijft ze stilstaan; rijdt ze, dan rijdt ze even snel rechtdoor (traagheid).'),
                   ('b', 'De krachten heffen elkaar op: F<sub>r</sub> = 0 → ze blijft even snel rijden.'),
                   ('c', 'De snelheid blijft gelijk (grootte én richting) → F<sub>r</sub> = 0. De aandrijfkracht is dus even groot als de wrijving.'),
                   ('d', 'Nee. De grootte van de snelheid blijft gelijk, maar de richting verandert. Een verandering van snelheid vraagt een resulterende kracht: die wijst naar de binnenkant van de bocht.')],
                  'F<sub>r</sub> = 0 ↔ de snelheid blijft gelijk in grootte én richting. Verandert de richting, dan is F<sub>r</sub> niet nul.',
                  'Transferreeks: a direct · b verwoord · c verstopt (de leerling moet zelf "snelheid constant → F<sub>r</sub> = 0" zien) · '
                  'd valstrik (de grootte blijft, de richting verandert). Typische fout bij d: "de snelheid is constant, dus F<sub>r</sub> = 0".'),
        '24': oef('24', 'Sorteren: welke situaties horen samen?',
                  'Lees de zes situaties. Je hoeft niets te berekenen. Maak groepen volgens wat de resulterende kracht met de snelheid doet. '
                  'Schrijf bij elke groep in één zin wat de situaties gemeen hebben.',
                  ['Een puck glijdt over ijs, zonder wrijving.',
                   'Je fietst een helling af zonder te trappen. Je gaat steeds sneller.',
                   'Een voetbal rolt uit op het gras.',
                   'Een tram neemt een bocht. De snelheidsmeter blijft op 30 km/h.',
                   'Een parachutist valt met een constante snelheid.',
                   'Een bus vertrekt aan de halte.'],
                  [('groep 1', 'a en e: F<sub>r</sub> = 0, de snelheid blijft gelijk. Let op bij e: er werken wel krachten, maar ze heffen elkaar op.'),
                   ('groep 2', 'b en f: F<sub>r</sub> in de zin van de beweging → sneller.'),
                   ('groep 3', 'c: F<sub>r</sub> tegen de beweging in → trager.'),
                   ('groep 4', 'd: F<sub>r</sub> naar de binnenkant van de bocht → de richting verandert.')],
                  'Niet het voorwerp (puck, fiets, bus) bepaalt de groep, maar wat de resulterende kracht doet.',
                  'Sorteeropdracht: de leerling groepeert volgens het principe, niet volgens het voorwerp. Kan ook als startvraag (wisbordje, 5 min).'),
    },
    # ---------- Evenredigheid (3NW, Veerkracht; ook zwaartekracht en wrijving) ----------
    'cursus-zwaartekracht-wrijving-veer.html': {
        '28': oef('28', 'Zelfde principe, andere verpakking: evenredig',
                  'Vier situaties met een veer. Bereken niets: redeneer met "hoeveel keer".' + VAST,
                  ['De uitrekking van een veer wordt 3 keer groter. Hoeveel keer groter wordt de veerkracht?',
                   'Je hangt aan dezelfde veer een tas die 2 keer zo zwaar is. Wat gebeurt er met de uitrekking?',
                   'Een veer is 10 cm lang zonder blokje. Met één blokje is ze 12 cm lang. Hoe lang is ze met drie dezelfde blokjes?',
                   'Je hangt hetzelfde blokje aan een veer met een 2 keer zo grote veerconstante. Hoeveel keer groter of kleiner wordt de uitrekking?'],
                  [('a', 'F = k · Δl en k blijft gelijk → de veerkracht wordt ook 3 keer groter.'),
                   ('b', 'De kracht wordt 2 keer groter, k blijft gelijk → de uitrekking wordt 2 keer groter.'),
                   ('c', 'De uitrekking is niet 12 cm maar 12 cm − 10 cm = 2 cm. Drie blokjes → 3 keer zo grote kracht → 3 · 2 cm = 6 cm uitrekking. De veer is dus 10 cm + 6 cm = 16 cm lang (niet 36 cm).'),
                   ('d', 'Nu verandert de veerconstante, niet de kracht. Δl = <span class="fr"><span>F</span><span>k</span></span> → de uitrekking wordt 2 keer kleiner (half zo groot).')],
                  'Recht evenredig: wordt de ene grootheid n keer groter, dan wordt de andere ook n keer groter. Kijk telkens welke grootheid verandert.',
                  'Transferreeks: a direct · b verwoord · c verstopt (lengte ≠ uitrekking) · d valstrik (k verandert, niet F: omgekeerd evenredig). '
                  'Typische fouten: bij c 36 cm (lengte × 3), bij d "2 keer groter".'),
        '35': oef('35', 'Sorteren: welke situaties horen samen?',
                  'Lees de zes situaties. Je hoeft niets te berekenen. Maak groepen volgens hoe de gevraagde grootheid verandert. '
                  'Schrijf bij elke groep in één zin wat de situaties gemeen hebben.',
                  ['Je stopt 2 keer zoveel boeken in je rugzak. Wat gebeurt er met de zwaartekracht op de rugzak?',
                   'Je rekt een veer 3 keer zo ver uit. Wat gebeurt er met de veerkracht?',
                   'Je hangt hetzelfde gewicht aan een veer die 2 keer zo stijf is. Wat gebeurt er met de uitrekking?',
                   'Een astronaut vliegt van de aarde naar de maan. Wat gebeurt er met haar massa?',
                   'Dezelfde kast staat op een vloer die 2 keer zo glad is (de wrijvingscoëfficiënt is half zo groot). Wat gebeurt er met de maximale statische wrijvingskracht?',
                   'Je zet een kast die 2 keer zo zwaar is op dezelfde vloer. Wat gebeurt er met de wrijvingscoëfficiënt?'],
                  [('groep 1', 'a, b en e: recht evenredig. De ene grootheid verandert evenveel keer als de andere (2 keer → 2 keer; half → half).'),
                   ('groep 2', 'c: omgekeerd evenredig. Een 2 keer zo grote veerconstante geeft een 2 keer zo kleine uitrekking.'),
                   ('groep 3', 'd en f: verandert niet. De massa hangt niet af van de plaats; de wrijvingscoëfficiënt hangt alleen af van de twee oppervlakken.')],
                  'Zoek altijd eerst: welke grootheid verandert er, en welke formule verbindt ze met de gevraagde grootheid?',
                  'Sorteeropdracht over drie hoofdstukken (zwaartekracht, wrijving, veerkracht). Valstrikken: e (half zo groot is ook evenredig) en f (de coëfficiënt verandert niet).'),
    },
}

CSS = '<style id="transfer-css">.vaste-vraag{margin:6px 0 4px;padding:6px 10px;border-left:3px solid #2F6FB0;background:#f4f8fc}</style>'


def vervang(s, nr, nieuw):
    m = re.search(rf'<!--transfer:{nr}-->.*?<!--/transfer:{nr}-->', s, re.S)
    if m:
        return s[:m.start()] + nieuw + s[m.end():]
    i = s.index(f'<span class="nr">{nr}</span>')
    j = s.rfind('<div class="oef"', 0, i)
    k, diep = j, 0
    for t in re.finditer(r'<div\b|</div>', s[j:]):
        diep += 1 if t.group(0) == '<div' else -1
        if diep == 0:
            k = j + t.end(); break
    return s[:j] + nieuw + s[k:]


n = 0
for pag, oefs in T.items():
    f = R / pag
    s = f.read_text(encoding='utf-8')
    for nr, nieuw in oefs.items():
        s = vervang(s, nr, nieuw); n += 1
    if 'id="transfer-css"' not in s:
        s = s.replace('</head>', CSS + '</head>', 1)
    f.write_text(s, encoding='utf-8')
print(f'transfer: {n} oefeningen')
