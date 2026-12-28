"""Gerichte extra oefeningen waar een lesdoel uit het leerstofoverzicht geen of bijna geen oefening had (december 2026).

5Wet: elektronvolt omrekenen, grafieken in een homogeen veld, grafiek van de veldsterkte, motor of generator.
4NW: veiligheid in een elektrische installatie, spanning als energie per lading, ideaal en reëel gas / molair volume.
Elke oefening komt na de laatste genummerde oefening van de pagina en krijgt het volgende nummer,
met een eigen schakelaar in VRIJGAVE (opl_x<nr>, standaard dicht). Idempotent (markering per oefening).
Draai na optica_2027.py en rustig_online.py; daarna _bron/lettertype.py.
"""
import re
R = '/home/claude/toolswetenschappen/'

def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'

def oef(nr, titel, tekst, stappen, besluit, sleutel):
    red = ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen)
    return (f'<!--extra:{sleutel}--><div class="oef" data-vrij="opl_x{nr}">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n'
            f'  <div class="tekst">{tekst}</div>\n  <div class="onder" style="margin-top:8px"></div>\n'
            f'  <div class="redenering"><ol>{red}</ol><div class="besluit">{besluit}</div></div>\n</div>')

def deelvragen(*v):
    return '<ol class="deelvragen" type="a">' + ''.join(f'<li>{x}</li>' for x in v) + '</ol>'

EXTRA = {
 'cursus-potentiaal': [
  ('ev', 'Elektronvolt omrekenen',
   'Gebruik 1 eV = 1,60 · 10<sup>−19</sup> J.' + deelvragen(
     'Een elektron versnelt vanuit rust door een spanning van 200 V. Hoeveel kinetische energie krijgt het, in eV en in J?',
     'Een alfadeeltje (lading 2<i>e</i>) versnelt vanuit rust door een spanning van 5,0 kV. Hoeveel kinetische energie krijgt het, in eV en in J?',
     'Een proton heeft een kinetische energie van 3,2 · 10<sup>−15</sup> J. Hoeveel keV is dat?'),
   [('a', '<i>E</i><sub>kin</sub> = <i>e</i> · <i>U</i> = 1 <i>e</i> · 200 V = 200 eV = 200 · 1,60 · 10<sup>−19</sup> J = 3,20 · 10<sup>−17</sup> J'),
    ('b', '<i>E</i><sub>kin</sub> = 2 <i>e</i> · 5,0 · 10<sup>3</sup> V = 1,0 · 10<sup>4</sup> eV = 1,0 · 10<sup>4</sup> · 1,60 · 10<sup>−19</sup> J = 1,6 · 10<sup>−15</sup> J'),
    ('c', '<i>E</i><sub>kin</sub> = ' + fr('3,2 · 10<sup>−15</sup> J', '1,60 · 10<sup>−19</sup> J/eV') + ' = 2,0 · 10<sup>4</sup> eV = 20 keV')],
   'Lading in <i>e</i> maal spanning in V geeft meteen de energie in eV. Afronden: 2 beduidende cijfers.'),
  ('grafiek', 'Grafieken in een homogeen veld',
   'Twee evenwijdige platen staan 4,0 cm uit elkaar. De spanning tussen de platen is 200 V. De negatieve plaat ligt bij <i>x</i> = 0 cm; daar is de potentiaal 0 V.'
   + deelvragen('Bereken de elektrische veldsterkte tussen de platen.',
                'Schets de grafiek van de elektrische veldsterkte in functie van <i>x</i> (van 0 tot 4,0 cm). Je hoeft geen punten uit te zetten: de vorm en de waarden aan de uiteinden zijn genoeg.',
                'Schets de grafiek van de potentiaal in functie van <i>x</i>.',
                'Schets de grafiek van de potentiële elektrische energie van een proton in functie van <i>x</i>. Hoeveel eV is ze bij de positieve plaat?',
                'Hoe ziet de grafiek van de potentiële elektrische energie eruit voor een elektron? Leg uit.'),
   [('a', '<i>E</i> = ' + fr('<i>U</i>', '<i>d</i>') + ' = ' + fr('200 V', '0,040 m') + ' = 5,0 · 10<sup>3</sup> V/m'),
    ('b', 'Een horizontale lijn op 5,0 · 10<sup>3</sup> V/m: in een homogeen veld is de veldsterkte overal even groot.'),
    ('c', 'Een rechte door de oorsprong, van 0 V (bij <i>x</i> = 0) tot 200 V (bij <i>x</i> = 4,0 cm): <i>V</i> = <i>E</i> · <i>x</i>.'),
    ('d', 'Een rechte door de oorsprong, van 0 tot 200 eV (= 3,2 · 10<sup>−17</sup> J): <i>E</i><sub>pot,E</sub> = <i>Q</i> · <i>V</i>.'),
    ('e', 'Een dalende rechte van 0 tot −200 eV: de lading is negatief, dus <i>Q</i> · <i>V</i> wordt negatief. Een elektron heeft de meeste potentiële energie bij de negatieve plaat.')],
   'Veldsterkte constant, potentiaal en potentiële energie lineair: dat is het kenmerk van een homogeen veld.')],
 'cursus-elektrisch-veld': [
  ('veldgrafiek', 'De grafiek van de veldsterkte',
   'Een puntlading van +4,0 nC staat in lucht (constante van Coulomb: 9,0 · 10<sup>9</sup> N·m²/C²).' + deelvragen(
     'Bereken de elektrische veldsterkte op 2,0 cm en op 4,0 cm van de lading.',
     'Hoeveel keer kleiner is de veldsterkte op dubbele afstand? Waarom?',
     'Schets de grafiek van de veldsterkte in functie van de afstand. Je hoeft geen punten uit te zetten: de vorm is genoeg.',
     'Schets in dezelfde figuur de grafiek voor het homogene veld tussen twee geladen platen. Wat is het verschil?'),
   [('a', 'Op 2,0 cm: <i>E</i> = ' + fr('<i>k</i> · <i>Q</i>', '<i>r</i>²') + ' = ' + fr('9,0 · 10<sup>9</sup> · 4,0 · 10<sup>−9</sup>', '(0,020)²') + ' N/C = 9,0 · 10<sup>4</sup> N/C. Op 4,0 cm: 2,3 · 10<sup>4</sup> N/C.'),
    ('b', '4 keer kleiner: de veldsterkte is omgekeerd evenredig met het kwadraat van de afstand (2² = 4).'),
    ('c', 'Een dalende kromme die steeds vlakker wordt en nooit nul wordt.'),
    ('d', 'Bij het homogene veld een horizontale lijn: de veldsterkte hangt daar niet af van de plaats.')],
   'Radiaal veld: 1/<i>r</i>². Homogeen veld: overal even groot.')],
 'cursus-inductie': [
  ('motorgen', 'Motor of generator?',
   'Zeg bij elk toestel of het werkt als motor of als generator. Noteer de energieomzetting (bv. elektrische energie → kinetische energie).'
   + deelvragen('een fietsdynamo', 'een elektrische step die rijdt', 'een windturbine', 'een ventilator',
                'een elektrische auto die remt en zo zijn batterij oplaadt')
   + '<p>Wat is het verschil tussen een motor en een generator? Schrijf het in één zin met <i>daardoor</i> of <i>omdat</i>.</p>',
   [('a', 'generator: kinetische energie → elektrische energie'), ('b', 'motor: elektrische energie → kinetische energie'),
    ('c', 'generator: kinetische energie (wind) → elektrische energie'), ('d', 'motor: elektrische energie → kinetische energie'),
    ('e', 'generator: kinetische energie → elektrische energie (de motor werkt even als generator)')],
   'Een motor krijgt een stroom en draait daardoor (lorentzkracht). Een generator wordt rondgedraaid; daardoor verandert de flux en ontstaat er een inductiespanning.')],
 'cursus-stroomkring': [
  ('veilig', 'Wat loopt er mis, en wat beschermt je?',
   'Zeg bij elke situatie wat er gebeurt (kortsluiting, overbelasting of elektrocutie) en welk veiligheidssysteem je beschermt (automatische zekering, aarding of verliesstroomschakelaar).'
   + deelvragen('Je sluit een waterkoker, een microgolfoven en een strijkijzer tegelijk aan op één stekkerdoos.',
                'Twee blanke draden in een lamp raken elkaar.',
                'Door een defect raakt een draad de metalen buitenkant van de wasmachine. Iemand raakt de wasmachine aan.',
                'Een haardroger valt in het bad.'),
   [('a', 'overbelasting: de stroomsterkte wordt te groot, de draden worden warm (joule-effect). De automatische zekering schakelt uit.'),
    ('b', 'kortsluiting: de stroom gaat bijna zonder weerstand rond, de stroomsterkte wordt zeer groot. De automatische zekering schakelt uit.'),
    ('c', 'gevaar voor elektrocutie: de stroom kan via de persoon naar de grond. De aarding voert de stroom af en de verliesstroomschakelaar schakelt uit.'),
    ('d', 'elektrocutie: een deel van de stroom gaat via het water en het lichaam naar de grond. De verliesstroomschakelaar merkt het verschil tussen de stroom heen en terug en schakelt meteen uit.')],
   'Zekering: te grote stroom. Verliesstroomschakelaar: stroom die weglekt. Aarding: een veilige weg naar de grond.')],
 'cursus-lading-stroom': [
  ('energieperlading', 'Spanning is energie per lading',
   'Een batterij heeft een spanning van 9,0 V.' + deelvragen(
     'Hoeveel energie krijgt elke coulomb lading die door de batterij gaat?',
     'Hoeveel energie krijgt een lading van 25 C?',
     'Een gsm-lader levert 5,0 V. De gsm verbruikt 1,8 · 10<sup>4</sup> J. Hoeveel lading is er door de lader gegaan?'),
   [('a', '9,0 J: 9,0 V = 9,0 J/C'), ('b', '<i>E</i> = <i>Q</i> · <i>U</i> = 25 C · 9,0 V = 2,3 · 10<sup>2</sup> J'),
    ('c', '<i>Q</i> = ' + fr('<i>E</i>', '<i>U</i>') + ' = ' + fr('1,8 · 10<sup>4</sup> J', '5,0 V') + ' = 3,6 · 10<sup>3</sup> C')],
   'Spanning zegt hoeveel energie één coulomb lading krijgt (of afgeeft): 1 V = 1 J/C.')],
 'cursus-gaswetten': [
  ('molair', 'Molair volume en een echt gas',
   'Normomstandigheden: 0 °C en 1013 hPa. Gebruik voor de gasconstante 8,31 J/(mol·K).' + deelvragen(
     'Bereken het volume van 1,00 mol ideaal gas bij normomstandigheden. Geef je antwoord in liter.',
     'Hoeveel mol gas zit er in een ballon van 5,0 L bij normomstandigheden?',
     'Waterdamp gedraagt zich bij 100 °C en lage druk bijna als een ideaal gas, maar niet meer als je hem sterk samendrukt. Waarom niet?'),
   [('a', '<i>V</i> = ' + fr('<i>n</i> · <i>R</i> · <i>T</i>', '<i>p</i>') + ' = ' + fr('1,00 mol · 8,31 J/(mol·K) · 273 K', '1,013 · 10<sup>5</sup> Pa') + ' = 2,24 · 10<sup>−2</sup> m³ = 22,4 L'),
    ('b', '<i>n</i> = ' + fr('5,0 L', '22,4 L/mol') + ' = 0,22 mol'),
    ('c', 'Sterk samengedrukt komen de deeltjes dicht bij elkaar: de aantrekkingskrachten tussen de deeltjes spelen mee en het gas condenseert. Een ideaal gas heeft geen aantrekkingskrachten en condenseert nooit.')],
   'Elk ideaal gas heeft bij normomstandigheden een molair volume van 22,4 L/mol, welk gas het ook is.')],
}

for pag, lijst in EXTRA.items():
    p = R + pag + '.html'
    s = open(p, encoding='utf-8').read()
    for sleutel, titel, tekst, stappen, besluit in lijst:
        if f'<!--extra:{sleutel}-->' in s:
            continue
        o0 = s.index('id="oefeningen"')
        nums = [(int(m.group(1)), m.start()) for m in re.finditer(r'<div class="oef"[^>]*>\s*<div class="titel"><span class="nr">(\d+)</span>', s[o0:])]
        hoog, start = max(nums)
        start += o0
        kand = [i for i in (s.find('<div class="oef"', start + 10), s.find('<h3', start + 10), s.find('</section>', start + 10), s.find('<!--extra:', start + 10)) if i > 0]
        k = min(kand)
        nr = hoog + 1
        s = s[:k] + oef(nr, titel, tekst, stappen, besluit, sleutel) + s[k:]
        regel = f"  opl_x{nr}: false,{' ' * max(1, 12 - len(str(nr)))}// oplossing oefening {nr} ({titel.lower()})\n"
        if f'opl_x{nr}:' not in s:
            s = s.replace('  samenvatting: false,', regel + '  samenvatting: false,', 1) if '  samenvatting: false,' in s else s.replace('const VRIJGAVE = {\n', 'const VRIJGAVE = {\n' + regel, 1)
        print(pag, 'oefening', nr, titel)
    open(p, 'w', encoding='utf-8').write(s)
