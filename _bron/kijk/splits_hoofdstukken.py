"""Eén cursuspagina met meerdere hoofdstukken: voorkennis, "Weet je nog?" en lesdoelen per hoofdstuk.
Het eerste hoofdstuk gebruikt de bestaande secties voorkennis en lesdoelen (die worden hier overschreven).
De volgende hoofdstukken krijgen secties voorkennis_dN en lesdoelen_dN, vlak vóór hun eerste deel (na de cartoon).
maak_docx.js zet ze bij het juiste hoofdstuk in de jaarcursus. Idempotent (markers <!--hfd:N-->).
"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]


def wjn(vragen):
    li = ''.join(f'<li>{v}<details class="kijk-antw"><summary>Antwoord</summary><p>{a}</p></details></li>' for v, a in vragen)
    return ('<!--wjn--><div class="wjn"><div class="kop">🔁 Weet je nog?</div><p style="margin:0;font-size:.92em;color:#475569">'
            'Drie vragen over vorige hoofdstukken. Antwoord eerst zelf, zonder te kijken. Kijk daarna online na.</p>'
            f'<ol>{li}</ol></div><!--/wjn-->')


def secties(van, vk, vragen, doelen):
    s1 = 'voorkennis' if van == 1 else f'voorkennis_d{van}'
    s2 = 'lesdoelen' if van == 1 else f'lesdoelen_d{van}'
    ul = ''.join(f'<li>{d}</li>' for d in vk)
    dl = ''.join(f'<li>{d}</li>' for d in doelen)
    return (f'<section class="blok" id="{s1}">\n<h2>Voorkennis</h2>\n<p>Dit moet je al kennen. Twijfel je? Herhaal het dan eerst.</p>'
            f'<ul>{ul}</ul>\n{wjn(vragen)}</section>\n'
            f'<section class="blok" id="{s2}">\n<h2>Lesdoelen</h2>\n<p>Na dit hoofdstuk kan je:</p><ul class="doelen">{dl}</ul>\n</section>\n')


H = {'cursus-zwaartekracht-wrijving-veer.html': [
    (1,  # H1 Rekenen in de fysica (eerste hoofdstuk van thema 2: nog geen krachten)
     ['Een <b>grootheid</b> heeft een symbool en een eenheid, bv. lengte l in m.',
      'Rekenen met <b>machten van 10</b> (wiskunde).',
      'Meten met een lat, een maatcilinder en een weegschaal.'],
     [('Hoeveel meter is 1 km? Hoeveel gram is 1 kg?', '1 km = 1000 m en 1 kg = 1000 g.'),
      ('Wat is het verschil tussen een lichtbron en een donker lichaam?', 'Een lichtbron geeft zelf licht. Een donker lichaam geeft zelf geen licht: je ziet het alleen als het licht weerkaatst.'),
      ('Met welk meetinstrument meet je een lengte, een massa en een volume?', 'Een lat of meetlint, een weegschaal en een maatcilinder.')],
     ['meetresultaten weergeven in de SI-eenheid, in wetenschappelijke notatie en met het juiste aantal beduidende cijfers.']),
    (2,  # H4 Zwaartekracht
     ['Een kracht is een <b>vector</b>: aangrijpingspunt, richting, zin, grootte (N).',
      'Een kracht tekenen op schaal.',
      'De <b>resulterende kracht</b> en de <b>traagheidswet</b>: F<sub>r</sub> = 0 → rust of ERB.',
      'Recht evenredig: een rechte door de oorsprong (wiskunde).',
      'Een formule omvormen.'],
     [('Wat zegt de traagheidswet?', 'Is de resulterende kracht 0 N, dan blijft een voorwerp in rust of beweegt het eenparig rechtlijnig verder.'),
      ('Twee krachten van 30 N en 20 N werken in dezelfde richting, maar in tegengestelde zin. Hoe groot is de resulterende kracht?', '30 N − 20 N = 10 N, in de zin van de grootste kracht.'),
      ('Schrijf 0,0035 m in wetenschappelijke notatie.', '3,5 · 10<sup>−3</sup> m.')],
     ['het verschil uitleggen tussen <b>zwaarteveld</b> en <b>zwaartekracht</b>, en F<sub>z</sub> als vector tekenen;',
      'F<sub>z</sub> = m · g gebruiken en omvormen, en de juiste grafiek herkennen;',
      'het verschil uitleggen tussen <b>massa</b>, <b>gewicht</b> en <b>zwaartekracht</b>, en gewichtloosheid uitleggen;',
      'F<sub>N</sub>, F<sub>z</sub> en F<sub>G</sub> in woorden en als vector onderscheiden.']),
    (6,  # H5 Wrijvingskracht
     ['De <b>normaalkracht</b> F<sub>N</sub> (hoofdstuk 4).',
      'De resulterende kracht en wat ze met de snelheid doet (hoofdstuk 3).',
      'Een kracht tekenen op schaal.'],
     [('Een boek van 2,0 kg ligt op een tafel (zwaarteveldsterkte ≈ 10 N/kg). Hoe groot is de normaalkracht op het boek?', '20 N: even groot als de zwaartekracht, maar naar boven.'),
      ('Wat is het verschil tussen massa en gewicht?', 'Massa (kg) is de hoeveelheid stof en is overal gelijk. Gewicht (N) is de kracht die een voorwerp uitoefent op een steun of ophangpunt.'),
      ('Een auto rijdt met een constante snelheid rechtdoor. Hoe groot is de resulterende kracht op de auto?', '0 N: de snelheid verandert niet.')],
     ['statische en dynamische wrijving onderscheiden, het verschil tussen rollen en glijden (rolweerstand en schuifwrijving) uitleggen, en ABS en aquaplaning uitleggen;',
      'F<sub>w,s,max</sub> = μ<sub>s</sub> · F<sub>N</sub> gebruiken en omvormen.']),
    (8,  # H6 Veerkracht
     ['Recht evenredig: een rechte door de oorsprong (wiskunde).',
      'F<sub>z</sub> = m · g (hoofdstuk 4).',
      'Een formule omvormen en eenheden omzetten (cm → m).'],
     [('Zet 15 cm om naar m.', '15 cm = 15 · 10<sup>−2</sup> m = 0,15 m.'),
      ('Een blokje van 300 g hangt stil (zwaarteveldsterkte ≈ 10 N/kg). Hoe groot is de zwaartekracht op het blokje?', '300 g = 0,300 kg; F<sub>z</sub> = 0,300 kg · 10 N/kg = 3,0 N.'),
      ('Waarom moet je harder duwen om een kast in beweging te krijgen dan om ze verder te schuiven?', 'De maximale statische wrijvingskracht is groter dan de dynamische wrijvingskracht.')],
     ['veerkracht tekenen, F<sub>v</sub> = k · Δl gebruiken en omvormen, grafieken interpreteren en uitleggen wanneer de wet van Hooke geldt.']),
],
    'cursus-lading-stroom.html': [
    (1,  # 4NW Thema 4 H1 Elektrische lading
     ['De bouw van een atoom: <b>protonen</b> (+) in de kern, <b>elektronen</b> (−) eromheen (chemie).',
      'De <b>metaalbinding</b>: metalen hebben <b>vrije elektronen</b> (chemie).',
      'Wetenschappelijke notatie: 1,6 · 10<sup>−19</sup>.'],
     [('Waarom moet je bij de gaswetten in kelvin rekenen?', 'De druk en het volume zijn evenredig met de absolute temperatuur.'),
      ('Je halveert het volume van een gas bij constante temperatuur. Wat gebeurt er met de druk?', 'Ze verdubbelt.'),
      ('Wat is de formule van de warmte bij opwarmen?', 'Q = c · m · ΔT.')],
     ['kenmerken van <b>positieve</b> en <b>negatieve ladingen</b> herkennen; de eenheid van lading is de <b>coulomb</b>;',
      'het verschil tussen een <b>geleider</b> en een <b>isolator</b> toelichten, ook met een tekening, en koppelen aan de chemie.']),
    (3,  # 4NW Thema 4 H2 Spanning en stroom
     ['Positieve en negatieve <b>lading</b>, in coulomb (hoofdstuk 1).',
      'Een <b>geleider</b> heeft <b>vrije elektronen</b> (hoofdstuk 1).',
      '<b>Energie</b> in joule (thema 2).',
      'Een formule omvormen.'],
     [('Een ballon heeft na het wrijven een overschot aan elektronen. Is hij positief of negatief geladen?', 'Negatief: elektronen zijn negatief.'),
      ('Waarom geleidt koper elektriciteit en plastic niet?', 'Koper is een metaal en heeft vrije elektronen. In plastic zitten de elektronen vast.'),
      ('Een lamp krijgt 60 J elektrische energie en geeft 3 J licht. Bereken het rendement.', 'η = 3 J : 60 J · 100 % = 5 %.')],
     ['<b>spanning</b> toelichten als energie per lading en de werking van een <b>gelijkspanningsbron</b> beschrijven;',
      '<b>stroom</b> beschrijven als lading in beweging, met de <b>conventionele</b> en de <b>werkelijke stroomzin</b>;',
      'de <b>stroomsterkte</b> toelichten, de formule gebruiken en omvormen.']),
]}

for pag, lijst in H.items():
    f = R / pag; s = f.read_text(encoding='utf-8')
    s = re.sub(r'<!--hfd:\d+-->.*?<!--/hfd-->\n?', '', s, flags=re.S)
    for van, vk, vragen, doelen in lijst:
        blok = f'<!--hfd:{van}-->' + secties(van, vk, vragen, doelen) + '<!--/hfd-->\n'
        if van == 1:   # bestaande secties vervangen
            for sid in ('voorkennis', 'lesdoelen'):
                m = re.search(rf'<section class="blok" id="{sid}">.*?</section>\n?', s, re.S)
                if m: s = s[:m.start()] + s[m.end():]
            m = re.search(r'<section class="blok[^"]*" id="deel1"', s)
            s = s[:m.start()] + blok + s[m.start():]
        else:
            m = re.search(rf'<section class="blok[^"]*" id="deel{van}"', s)
            s = s[:m.start()] + blok + s[m.start():]
    f.write_text(s, encoding='utf-8')
    print(pag, len(lijst), 'hoofdstukken')
