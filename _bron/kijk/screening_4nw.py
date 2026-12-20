"""Vakinhoudelijke screening fysica 4NW (december 2026): verbeteringen in de cursuspagina's
en in de bronbestanden. Idempotent: slaat over wat al vervangen is."""
import glob, re
from pathlib import Path
R = Path(__file__).resolve().parents[2]

# --- figuur: vat met drie gaatjes op een sokkel (fysisch juist: het onderste gaatje spuit het hardst
#     en, omdat de grond ver onder het vat ligt, ook het verst; worp x = 2·√(d·valhoogte)) ---
def vat_svg():
    F = 'font-family="Atkinson Hyperlegible,sans-serif"'
    opp, grond = 30, 210          # wateroppervlak en grond (px)
    st = ['<svg viewBox="0 0 600 230" width="600" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="600" height="230" fill="#fff"/>',
          f'<rect x="0" y="{grond}" width="600" height="20" fill="#eef2f7"/>',
          f'<rect x="125" y="110" width="80" height="{grond-110}" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>',
          f'<text x="165" y="165" text-anchor="middle" font-size="12" {F} fill="#475569">sokkel</text>',
          '<rect x="120" y="20" width="90" height="90" fill="#fff" stroke="#475569" stroke-width="3"/>',
          f'<rect x="121.5" y="{opp}" width="87" height="{110-opp-1.5}" fill="#cfe5f7"/>']
    for d in (15, 40, 65):
        y = opp + d; x = 2 * (d * (grond - y)) ** .5
        st.append(f'<circle cx="210" cy="{y}" r="3.5" fill="#1e5a8a"/><path d="M212,{y} Q{212 + x/2:.1f},{y} {212 + x:.1f},{grond}" fill="none" stroke="#3b82c4" stroke-width="3"/>')
    st.append(f'<text x="165" y="14" text-anchor="middle" font-size="13" {F} fill="#1e5a8a">water</text>')
    for i, t in enumerate(['Hoe dieper het gaatje,', 'hoe harder het water eruit spuit:', 'de hydrostatische druk', 'neemt toe met de diepte.']):
        st.append(f'<text x="470" y="{60 + 20*i}" text-anchor="middle" font-size="14" {F} fill="#1D2A36">{t}</text>')
    return ''.join(st) + '</svg>'

# --- figuur: ijs → stoom, het waterstuk minder steil dan het ijsstuk (c water ≈ 2 × c ijs) ---
IJS_OUD = 'points="60,250 110,210 240,210 300,90 540,90 590,50"'
IJS_NIEUW = 'points="60,250 90,210 170,210 470,90 560,90 590,66"'
IJS_LABELS = [('<text x="85.0" y="220.0"', '<text x="100.0" y="244.0"'), ('<text x="175.0" y="200.0"', '<text x="130.0" y="200.0"'),
              ('<text x="270.0" y="140.0"', '<text x="330.0" y="168.0"'), ('<text x="420.0" y="80.0"', '<text x="515.0" y="80.0"'),
              ('<text x="565.0" y="60.0"', '<text x="572.0" y="56.0"')]

P = [
# M1 · gaatjes
('druk-vloeistoffen', 'Een vat met drie gaatjes: uit het onderste gaatje spuit het water het verst.',
 'Een vat met drie gaatjes, hoog op een sokkel: uit het onderste gaatje spuit het water het hardst.'),
('druk-vloeistoffen', 'Waarom spuit het water uit het onderste gaatje het verst?', 'Waarom spuit het water uit het onderste gaatje het hardst?'),
('druk-vloeistoffen', 'Uit welk gaatje spuit het water het verst? Leg uit.', 'Uit welk gaatje spuit het water het hardst? Leg uit.'),
# L5 · deeltjesmodel bij hydrostatische druk
('druk-vloeistoffen', 'de druk in een vloeistof die ontstaat door het gewicht van de vloeistof boven dat punt.</p></div>',
 'de druk in een vloeistof die ontstaat door het gewicht van de vloeistof boven dat punt.</p><p><b>Met het deeltjesmodel:</b> de deeltjes onderaan dragen het gewicht van alle deeltjes erboven. Ze worden dichter tegen elkaar en tegen de wand geduwd en botsen harder. Hoe dieper, hoe meer deeltjes erboven: daardoor is de druk groter.</p></div>'),
# M2 · polarisatie bij een isolator
('lading-stroom', 'Bij een <b>plastic bol</b> kunnen de elektronen niet weg.</p>',
 'Bij een <b>plastic bol</b> kunnen de elektronen niet weg. Toch wordt ook een isolator aangetrokken, maar zwakker: in elk atoom of molecule verschuiven de elektronen een klein beetje naar de andere kant. Dat heet <b>polarisatie</b>. De kant bij de staaf wordt een beetje positief. Zo trekt een geladen ballon de muur aan, en een geladen kam papiersnippers.</p>'),
# M3 · weerstand in plaats van lampje
('stroomkring', '<b>Uitgewerkt voorbeeld · Een lampje.</b> Over een lampje staat 6,0 V.', '<b>Uitgewerkt voorbeeld · Een weerstand.</b> Over een weerstand staat 6,0 V.'),
('stroomkring', '<li><b>Controle:</b> halve spanning, halve stroom: recht evenredig.</li></ol>',
 '<li><b>Controle:</b> halve spanning, halve stroom: recht evenredig.</li></ol><p><i>Bij een gloeilamp klopt dit niet: bij een kleinere spanning wordt de draad kouder, R kleiner en I groter dan 0,15 A (zie U2).</i></p>'),
# L9 · joule-effect
('stroomkring', '<li>Ongewenst: lampen, computers, elektrische leidingen.</li>',
 '<li>Ongewenst: ledlampen, computers, elektrische leidingen.</li><li>Een gloeilamp heeft het joule-effect nodig om licht te geven, maar ± 95 % van de energie wordt warmte.</li>'),
# L1 · Let op omzetten
('druk-vaste-stoffen', 'Van cm² naar m² deel je door <b>10 000</b>, niet door 100. Vergeet je dat, dan is je druk 10 000 keer te klein.',
 'Van cm² naar m² deel je door <b>10 000</b>, niet door 100. Vergeet je om te zetten, dan is je druk 10 000 keer te klein. Deel je door 100, dan is hij 100 keer te klein.'),
# L3 · normdruk overal 1013 hPa
('gaswetten', '<p><b>Normomstandigheden</b>: 0 °C (273 K) en 101 325 Pa.', '<p><b>Normomstandigheden</b>: 0 °C (273 K) en 1013 hPa = 1,013 · 10⁵ Pa.'),
('gaswetten', '<span class="fr"><span>1 · 8,31 · 273</span><span>101 325</span></span>', '<span class="fr"><span>1 · 8,31 · 273</span><span>1,013 · 10⁵</span></span>'),
('gaswetten', '<td>0 °C en 101 325 Pa</td>', '<td>0 °C en 1013 hPa</td>'),
# L4 · Weet je nog in H2 zonder vooruitverwijzing
('druk-gassen', '<li>Waarvan hangt de hydrostatische druk af?<details class="kijk-antw"><summary>Antwoord</summary><p>Van de massadichtheid van de vloeistof, van g en van de diepte.</p></details></li>',
 '<li>Wat betekent drukverlagend? Geef een voorbeeld.<details class="kijk-antw"><summary>Antwoord</summary><p>De druk wordt kleiner doordat dezelfde kracht over een grotere oppervlakte verspreid wordt. Bv. sneeuwschoenen, de brede banden van een tractor.</p></details></li>'),
# L8 · latente warmte in de energieboekhouding
('faseovergangen', 'zonder dat de temperatuur verandert: de <b>afstand</b> tussen de deeltjes verandert.</li>',
 'zonder dat de temperatuur verandert: de <b>afstand</b> tussen de deeltjes verandert. De energie wordt opgeslagen als energie tussen de deeltjes (ze trekken elkaar aan): de bewegingsenergie blijft gelijk.</li>'),
('faseovergangen', IJS_OUD, IJS_NIEUW),
# L2 · kader klopt nu met de figuur
# Te controleren 2 · U3 eenduidig koper
('warmte', 'Een metalen blokje van 0,10 kg en 95 °C komt in 0,20 kg water van 20 °C in een geïsoleerd vat. De eindtemperatuur is 23 °C.',
 'Een metalen blokje van 0,200 kg en 95,0 °C komt in 0,250 kg water van 20,0 °C in een geïsoleerd vat. De eindtemperatuur is 25,2 °C.'),
('warmte', '<span class="stap">Opgenomen</span> Q<sub>op</sub> = 4186 J/(kg·°C) · 0,20 kg · 3 °C = 2,5 · 10³ J</li><li><span class="stap">Afgestaan</span> c · 0,10 kg · 72 °C = 2,5 · 10³ J</li><li><span class="stap">c</span> c = <span class="fr"><span>2,5 · 10³ J</span><span>7,2 kg·°C</span></span> = 347,2 J/(kg·°C), het dichtst bij koper (390)</li><li><span class="stap">Afronden</span> het gegeven met de minste beduidende cijfers heeft er 2: 347,2 J/(kg·°C) ≈ 3,5 · 10² J/(kg·°C)</li></ol><div class="besluit">Waarschijnlijk koper.</div>',
 '<span class="stap">Opgenomen</span> Q<sub>op</sub> = 4186 J/(kg·°C) · 0,250 kg · 5,2 °C = 5,44 · 10³ J</li><li><span class="stap">Afgestaan</span> c · 0,200 kg · 69,8 °C = 5,44 · 10³ J</li><li><span class="stap">c</span> c = <span class="fr"><span>5,44 · 10³ J</span><span>13,96 kg·°C</span></span> = 389,8 J/(kg·°C)</li><li><span class="stap">Afronden</span> ΔT = 5,2 °C heeft 2 beduidende cijfers: c ≈ 3,9 · 10² J/(kg·°C), dat is koper (390)</li></ol><div class="besluit">Het metaal is koper.</div>'),
# Te controleren 3 · toolopdracht warmtebalans
# Te controleren 1 · fietspomp: overdruk en totale druk
('archimedes', 'Een fietspomp met een zuiger van 4,0 cm² duwt met 80 N. a) Bereken de druk in de pomp. b) Is dat overdruk of onderdruk?',
 'Je duwt met 80 N op de zuiger van een fietspomp (4,0 cm²). a) Bereken de overdruk die je zo maakt. b) Hoe groot is de totale druk in de pomp?'),
('archimedes', '= 2,0 · 10⁵ Pa</li><li><span class="stap">b</span> overdruk: groter dan de luchtdruk (1,0 · 10⁵ Pa)</li></ol><div class="besluit">p = 2,0 · 10⁵ Pa, overdruk.</div>',
 '= 2,0 · 10⁵ Pa</li><li><span class="stap">b</span> De buitenlucht oefent ook een kracht uit op de zuiger: p = p<sub>0</sub> + 2,0 · 10⁵ Pa = 1,0 · 10⁵ Pa + 2,0 · 10⁵ Pa = 3,0 · 10⁵ Pa</li></ol><div class="besluit">Overdruk 2,0 · 10⁵ Pa; totale druk 3,0 · 10⁵ Pa (3 bar).</div>'),
('warmte', '✍ Noteer: waarom de eindtemperatuur dichter bij die van het water ligt.', '✍ Noteer: waarom de eindtemperatuur dichter bij die van het voorwerp met de grootste warmtecapaciteit ligt (meestal het water).'),
]


def pagina(naam):
    return R / f'cursus-{naam}.html'


def bronnen():
    return [Path(p) for p in glob.glob(str(R / '_bron' / '**' / '*.py'), recursive=True) if not p.endswith('screening_4nw.py')]


if __name__ == '__main__':
    niet = []
    for naam, oud, nieuw in P:
        f = pagina(naam); s = f.read_text(encoding='utf-8')
        if nieuw in s: continue
        if oud in s: f.write_text(s.replace(oud, nieuw), encoding='utf-8')
        else: niet.append((naam, oud[:60]))
        for b in bronnen():
            t = b.read_text(encoding='utf-8')
            if oud in t and nieuw not in t: b.write_text(t.replace(oud, nieuw), encoding='utf-8'); print('bron:', b.relative_to(R))
    # labels bij de ijs-figuur
    f = pagina('faseovergangen'); s = f.read_text(encoding='utf-8')
    if IJS_NIEUW in s:
        i = s.find(IJS_NIEUW); j = s.find('</svg>', i)
        stuk = s[i:j]
        for a, b in IJS_LABELS: stuk = stuk.replace(a, b)
        s = s[:i] + stuk + s[j:]; f.write_text(s, encoding='utf-8')
    # gaatjes-figuur vervangen
    f = pagina('druk-vloeistoffen'); s = f.read_text(encoding='utf-8')
    i = s.find('hoog op een sokkel: uit het onderste gaatje')
    if i > 0:
        a = s.rfind('<svg', 0, i); b = s.find('</svg>', a) + 6
        s = s[:a] + vat_svg() + s[b:]; f.write_text(s, encoding='utf-8')
    # L7 · nummering delen per hoofdstuk (zoals het leerstofoverzicht)
    f = pagina('lading-stroom'); s = f.read_text(encoding='utf-8')
    kaart = {'1': '1.1', '2': '1.2', '3': '2.1', '4': '2.2'}
    s = re.sub(r'(<h2[^>]*><span class="nr">)(\d)(</span>)', lambda m: m.group(1) + kaart.get(m.group(2), m.group(2)) + m.group(3), s)
    s = re.sub(r'Het antwoord valt in deel (\d) ', lambda m: f'Het antwoord valt in deel {kaart.get(m.group(1), m.group(1))} ', s)
    f.write_text(s, encoding='utf-8')
    print(f'{len(P)} verbeteringen, niet gevonden: {len(niet)}')
    for n in niet: print('  ', n)
