# Extra oefeningen voor Krachten 3ASO: meer krachten tekenen en meer over resulterende kracht en beweging.
# Uitgevoerd in de naamruimte van aso_krachten.py (na aso_extra.py). Elke opgave verschilt van de theoriefiguur.
P = lambda x1, y1, x2, y2, k: pijl(x1, y1, x2, y2, k, 2.5)
GROND = lambda w, y, kl='#e5e7eb': f'<rect x="0" y="{y}" width="{w}" height="{240 - y}" fill="{kl}"/>'

# ---------- tekenscènes ----------
def sc_trek(opl):
    w, h = 600, 200
    o = rooster(w, h) + GROND(w, 160) + doos(300, 112, 100, 44, '#fca5a5', '#7f1d1d')
    o += '<circle cx="318" cy="162" r="7" fill="#334155"/><circle cx="382" cy="162" r="7" fill="#334155"/>'
    o += f'<path d="M300,132 Q250,128 180,118" fill="none" stroke="#78350f" stroke-width="2.5"/>' + punt(300, 132, INK, 4)
    if opl: o += P(300, 132, 300 - 4 * HK, 132, B) + label(214, 152, 'F', '', B, 'end')
    return svg(o, w, h)

def sc_emmer(opl):
    w, h = 600, 260
    o = rooster(w, h) + GROND(w, 220)
    o += '<path d="M262,140 L338,140 L328,218 L272,218 Z" fill="#93c5fd" stroke="#1e3a8a" stroke-width="2"/>'
    o += '<path d="M266,142 Q300,92 334,142" fill="none" stroke="#334155" stroke-width="3"/>' + punt(300, 118, INK, 4)
    if opl: o += P(300, 118, 300, 118 - 4 * HK, B) + label(308, 46, 'F', '', B)
    return svg(o, w, h)

def sc_aflezen():
    w, h = 600, 200
    o = rooster(w, h) + doos(80, 100, 80, 60, '#fde68a', '#92400e') + punt(160, 130, INK, 4) + P(160, 130, 160 + 6 * HK, 130, B) + label(286, 118, 'F', '1', B)
    o += '<circle cx="440" cy="150" r="26" fill="#86efac" stroke="#166534" stroke-width="2"/>' + punt(440, 150, INK, 4) + P(440, 150, 440, 150 - 3 * HK, R) + label(448, 96, 'F', '2', R)
    return svg(o, w, h)

def auto(x, y, kl='#f87171'):
    return (f'<path d="M{x-34},{y} v-14 q0,-6 6,-6 h12 l10,-12 h24 l12,12 h12 q6,0 6,6 v14 Z" fill="{kl}" stroke="#7f1d1d" stroke-width="2"/>'
            f'<circle cx="{x-20}" cy="{y+2}" r="7" fill="#334155"/><circle cx="{x+22}" cy="{y+2}" r="7" fill="#334155"/>')

def sc_auto(opl):
    w, h = 600, 170
    o = rooster(w, h) + f'<rect x="0" y="130" width="{w}" height="40" fill="#cbd5e1"/>'
    for i, x in enumerate((70, 230, 400)):
        o += auto(x, 124) + punt(x, 110, INK, 4) + t(x, 158, f't<tspan baseline-shift="sub" font-size="10">{i+1}</tspan>', INK, size=13)
        if opl: o += P(x, 110, x + (2 + 2 * i) * HK, 110, ORANJE) + label(x + (2 + 2 * i) * HK + 4, 98, 'v', str(i + 1), ORANJE)
    return svg(o, w, h)

def sc_boot(opl):
    w, h = 600, 230
    o = rooster(w, h) + f'<rect x="0" y="160" width="{w}" height="70" fill="#bfdbfe"/>'
    o += '<path d="M240,140 H360 L340,168 H260 Z" fill="#d6a76c" stroke="#7c2d12" stroke-width="2"/>' + punt(300, 150, INK, 4)
    o += P(300, 146, 300 + 6 * HK, 146, B) + label(426, 140, 'F', '1', B)
    o += P(300, 154, 300 + 4 * HK, 154, G) + label(386, 176, 'F', '2', G)
    o += P(300, 150, 300 - 2 * HK, 150, R) + label(256, 140, 'F', '3', R, 'end')
    if opl: o += punt(300, 80, INK, 4) + P(300, 80, 300 + 8 * HK, 80, '#111827') + label(466, 68, 'F', 'r', '#111827')
    return svg(o, w, h)

def sc_para(opl):
    w, h = 600, 300
    o = rooster(w, h) + '<path d="M220,70 Q300,0 380,70 Q340,58 300,60 Q260,58 220,70 Z" fill="#fca5a5" stroke="#991b1b" stroke-width="2"/>'
    o += '<path d="M222,70 L288,180 M300,60 L300,180 M378,70 L312,180" stroke="#475569" stroke-width="1.5"/>'
    o += doos(276, 180, 48, 40, '#fde68a', '#92400e') + punt(300, 180, INK, 4) + punt(300, 200, INK, 4)
    if opl:
        o += P(300, 200, 300, 200 + 4 * HK, PAARS) + label(308, 290, 'F', 'z', PAARS)
        o += P(300, 180, 300, 180 - 4 * HK, B) + label(292, 112, 'F', 't', B, 'end')
    return svg(o, w, h)

def sc_pot(opl):
    w, h = 600, 260
    o = rooster(w, h) + '<rect x="160" y="150" width="280" height="16" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/><rect x="160" y="166" width="280" height="94" fill="#f1f5f9"/>'
    o += '<path d="M268,100 L332,100 L322,150 L278,150 Z" fill="#c2410c" stroke="#7c2d12" stroke-width="2"/>'
    o += '<path d="M300,100 C292,72 270,60 258,64 C276,70 288,84 296,100 M300,100 C306,70 326,56 342,60 C324,68 310,82 304,100" fill="#16a34a" stroke="#14532d" stroke-width="1.5"/>'
    o += punt(300, 125, INK, 4)
    if opl:
        o += P(300, 125, 300, 125 + 4 * HK, PAARS) + label(306, 218, 'F', 'z', PAARS)
        o += P(282, 150, 282, 150 - 4 * HK, G) + label(274, 80, 'F', 'N', G, 'end')
        o += P(318, 152, 318, 152 + 4 * HK, ORANJE) + label(328, 246, 'F', 'G', ORANJE)
    return svg(o, w, h)

def sc_tas(opl):
    w, h = 600, 260
    o = rooster(w, h) + '<rect x="200" y="0" width="200" height="22" fill="#cbd5e1"/><path d="M300,22 v14 q0,10 -10,10 q-8,0 -8,-8" fill="none" stroke="#334155" stroke-width="3"/>'
    o += '<path d="M282,40 Q300,60 318,40" fill="none" stroke="#7c2d12" stroke-width="3"/>'
    o += '<path d="M262,64 Q300,40 338,64 L346,150 Q300,160 254,150 Z" fill="#a7f3d0" stroke="#065f46" stroke-width="2"/>' + punt(300, 105, INK, 4) + punt(288, 40, INK, 4)
    if opl:
        o += P(300, 105, 300, 105 + 4 * HK, PAARS) + label(306, 196, 'F', 'z', PAARS)
        o += P(288, 40, 288, 40 + 4 * HK, ORANJE) + label(278, 116, 'F', 'G', ORANJE, 'end')
    return svg(o, w, h)

def sc_drukveer(opl):
    w, h = 600, 280
    o = rooster(w, h) + GROND(w, 250, '#d6d3d1')
    o += '<path d="M300,250 v-8 l-16,-6 l32,-8 l-32,-8 l32,-8 l-32,-8 l32,-8 l-16,-6 v-8" fill="none" stroke="#475569" stroke-width="3"/>'
    o += doos(262, 140, 76, 50, '#c4b5fd', '#4c1d95') + punt(300, 190, INK, 4) + punt(300, 165, INK, 4)
    if opl:
        o += P(300, 165, 300, 165 + 4 * HK, PAARS) + label(288, 238, 'F', 'z', PAARS, 'end')
        o += P(300, 190, 300, 190 - 4 * HK, G) + label(310, 104, 'F', 'v', G)
    return svg(o, w, h)

# ---------- hoofdstuk 2 ----------
m2a = oef_fig('opl_x', 0, 'Een trekkracht tekenen', 'Ilyas trekt een kar met een touw naar links. Hij trekt met 60 N, horizontaal. Teken de kracht op de kar (schaal: 1 hokje ≙ 15 N). ' + TEKEN, sc_trek(False),
    [('Aangrijpingspunt', 'waar het touw aan de kar vastzit (de stip)'), ('Richting en zin', 'horizontaal, naar links'), ('Lengte', '60 N : 15 N = 4 hokjes')],
    'Een pijl van 4 hokjes vanuit de stip naar links.', sc_trek(True))
m2b = oef_fig('opl_x', 0, 'Een kracht naar boven', 'Je tilt een emmer water op met 40 N, recht naar boven. Teken die kracht op de emmer (schaal: 1 hokje ≙ 10 N). ' + TEKEN, sc_emmer(False),
    [('Aangrijpingspunt', 'waar je hand het hengsel vastneemt (de stip)'), ('Richting en zin', 'verticaal, naar boven'), ('Lengte', '40 N : 10 N = 4 hokjes')],
    'Een pijl van 4 hokjes vanuit de stip naar boven.', sc_emmer(True))
m2c = oef('opl_x', 0, 'Twee krachten aflezen', 'Schaal: 1 hokje ≙ 50 N. Geef van F<sub>1</sub> en F<sub>2</sub> de richting, de zin en de grootte.' + figuur(sc_aflezen(), ''),
    [('F<sub>1</sub>', 'horizontaal, naar rechts, 6 hokjes · 50 N = 300 N'), ('F<sub>2</sub>', 'verticaal, naar boven, 3 hokjes · 50 N = 150 N')],
    'F<sub>1</sub> = 300 N naar rechts · F<sub>2</sub> = 150 N naar boven')
m2d = oef('opl_x', 0, 'Zelf een schaal kiezen', 'Je wil een kracht van 600 N tekenen. De pijl moet 3 tot 6 hokjes lang zijn. a) Kies een schaal. b) Hoeveel hokjes wordt de pijl? c) Waarom is 1 hokje ≙ 10 N geen goede keuze?',
    [('a', 'bv. 1 hokje ≙ 100 N (ook 150 N of 200 N kan)'), ('b', '600 N : 100 N = 6 hokjes'), ('c', '600 N : 10 N = 60 hokjes: de pijl past niet op je blad')],
    'Kies de schaal zo dat de pijl goed past en niet te klein is.')
m2e = oef('opl_x', 0, 'Statisch, dynamisch of allebei?', 'Welk effect heeft de kracht?<ol class="deelvragen" type="a"><li>Een voetbal botst tegen de paal: hij wordt even platter en kaatst terug.</li><li>Je knijpt in een stressbal.</li><li>Een bowlingbal raakt een kegel, die omvalt.</li></ol>',
    [('a', 'allebei: de vorm verandert (statisch) en de beweging verandert (dynamisch)'), ('b', 'statisch'), ('c', 'dynamisch: de kegel komt in beweging')],
    'Eén kracht kan ook allebei de effecten hebben.')

# ---------- hoofdstuk 3 ----------
m3a = oef_fig('opl_x', 0, 'Snelheidsvectoren van een auto', 'Een auto vertrekt aan een verkeerslicht en gaat steeds sneller. Teken de snelheidsvector op de drie tijdstippen. Begin in de stip.', sc_auto(False),
    [('t₁', 'de auto rijdt nog traag: een korte pijl naar rechts'), ('t₂', 'sneller: een langere pijl'), ('t₃', 'nog sneller: de langste pijl')],
    'Alle pijlen wijzen naar rechts en worden langer.', sc_auto(True))
m3b = oef_fig('opl_x', 0, 'Drie krachten op een bootje', 'Twee kinderen trekken een bootje met een touw naar rechts: F<sub>1</sub> = 30 N en F<sub>2</sub> = 20 N. De wind duwt naar links: F<sub>3</sub> = 10 N (schaal: 1 hokje ≙ 5 N). Bereken de resulterende kracht en teken F<sub>r</sub> boven het bootje. Wat gebeurt er met het bootje?', sc_boot(False),
    [('Naar rechts', '30 N + 20 N = 50 N'), ('Resultaat', 'F<sub>r</sub> = 50 N − 10 N = 40 N, naar rechts'), ('Tekening', '40 N : 5 N = 8 hokjes naar rechts'), ('Beweging', 'F<sub>r</sub> wijst naar rechts: het bootje vertrekt of gaat sneller naar rechts')],
    'F<sub>r</sub> = 40 N naar rechts.', sc_boot(True))
m3c = oef_fig('opl_x', 0, 'Even groot, tegengesteld', 'Twee kinderen trekken met even grote krachten aan een kar: F<sub>1</sub> = 40 N naar rechts, F<sub>2</sub> = 40 N naar links (1 hokje ≙ 5 N). a) Hoe groot is de resulterende kracht? b) De kar stond stil. Wat gebeurt er? c) De kar reed al naar rechts. Wat gebeurt er nu?', sc_twee(8, 8, False),
    [('a', 'F<sub>r</sub> = 40 N − 40 N = 0 N: je tekent geen pijl'), ('b', 'de kar blijft stilstaan'), ('c', 'de kar rijdt even snel rechtdoor verder (ERB): traagheid')],
    'F<sub>r</sub> = 0 N: de bewegingstoestand verandert niet.', sc_twee(8, 8, False))
m3d = oef_fig('opl_x', 0, 'Een pakje aan een parachute', 'Een pakje hangt aan een parachute. Het zakt met een constante snelheid. De zwaartekracht op het pakje is 20 N (1 hokje ≙ 5 N). a) Hoe groot is de resulterende kracht? b) Hoe groot is dan de kracht van de touwen op het pakje (F<sub>t</sub>)? c) Teken F<sub>z</sub> en F<sub>t</sub> op het pakje.', sc_para(False),
    [('a', 'constante snelheid in een rechte lijn: F<sub>r</sub> = 0 N (traagheidswet)'), ('b', 'F<sub>t</sub> = F<sub>z</sub> = 20 N, naar boven'), ('c', 'F<sub>z</sub>: 4 hokjes vanuit het midden naar beneden · F<sub>t</sub>: 4 hokjes vanuit de bovenkant naar boven')],
    'Constante snelheid: de krachten heffen elkaar op.', sc_para(True))
m3e = oef('opl_x', 0, 'Wat gebeurt er met de beweging?', 'Vul aan met: sneller, trager, een bocht of niets verandert.<ol class="deelvragen" type="a"><li>Een bal rolt naar rechts. F<sub>r</sub> wijst naar links.</li><li>Een step rijdt rechtdoor. F<sub>r</sub> = 0 N.</li><li>Een raket stijgt op. F<sub>r</sub> wijst naar boven.</li><li>Een fietser rijdt naar het noorden. F<sub>r</sub> wijst naar het oosten.</li><li>Een slee glijdt van een helling. F<sub>r</sub> wijst mee naar beneden langs de helling.</li></ol>',
    [('a', 'trager'), ('b', 'niets verandert'), ('c', 'sneller'), ('d', 'een bocht'), ('e', 'sneller')], 'Vergelijk telkens de zin van F<sub>r</sub> met de zin van de beweging.')
m3f = oef('opl_x', 0, 'Klopt de redenering?', 'Yasmina zegt: "Een ijshockeypuck glijdt over het ijs. Er moet een kracht naar voren op werken, anders zou hij stoppen." Klopt dat? Leg uit met traagheid.',
    [('Fout', 'er is geen kracht naar voren nodig'), ('Traagheid', 'de puck wil zijn snelheid behouden'), ('Waarom stopt hij toch?', 'een kleine wrijving werkt tegen de beweging in: de puck gaat heel traag minder snel')],
    'Voor een constante snelheid is geen kracht nodig.')

# ---------- hoofdstuk 4 ----------
m4a = oef_fig('opl_x', 0, 'Een bloempot op de vensterbank', 'Een bloempot van 1,2 kg staat op een vensterbank (g ≈ 10 N/kg). Bereken de zwaartekracht en teken F<sub>z</sub>, F<sub>N</sub> en F<sub>G</sub> (schaal: 1 hokje ≙ 3 N). ' + TEKEN, sc_pot(False),
    [('Grootte', 'F<sub>z</sub> = 1,2 kg · 10 N/kg = 12 N = F<sub>N</sub> = F<sub>G</sub> → 12 : 3 = 4 hokjes'), ('F<sub>z</sub>', 'op de pot, vanuit het midden, naar beneden'),
     ('F<sub>N</sub>', 'op de pot, vanuit het contactvlak, naar boven'), ('F<sub>G</sub>', 'op de vensterbank, vanuit het contactvlak, naar beneden')],
    'Drie pijlen van 4 hokjes, dicht bij elkaar.', sc_pot(True))
m4b = oef_fig('opl_x', 0, 'Een tas aan een haak', 'Een boodschappentas van 4,0 kg hangt aan een haak (g ≈ 10 N/kg). Teken F<sub>z</sub> en F<sub>G</sub> (schaal: 1 hokje ≙ 10 N). Op welk voorwerp werkt elke kracht?', sc_tas(False),
    [('Grootte', 'F<sub>z</sub> = F<sub>G</sub> = 4,0 kg · 10 N/kg = 40 N → 4 hokjes'), ('F<sub>z</sub>', 'werkt op de tas, vanuit het midden, naar beneden'), ('F<sub>G</sub>', 'werkt op de haak, vanuit het ophangpunt, naar beneden')],
    'F<sub>z</sub> op de tas, F<sub>G</sub> op de haak.', sc_tas(True))
m4c = oef('opl_x', 0, 'Op andere planeten', 'Een robot heeft een massa van 60 kg. Bereken de zwaartekracht op de robot op aarde (9,81 N/kg), op Mars (3,71 N/kg) en op Jupiter (24,8 N/kg). Waar is de massa het grootst?',
    [('Aarde', '60 kg · 9,81 N/kg = 588,6 N ≈ 5,9 · 10² N'), ('Mars', '60 kg · 3,71 N/kg = 222,6 N ≈ 2,2 · 10² N'), ('Jupiter', '60 kg · 24,8 N/kg = 1488 N ≈ 1,5 · 10³ N'), ('Massa', 'overal 60 kg')],
    'De zwaartekracht verschilt, de massa blijft 60 kg.')

# ---------- hoofdstuk 5 ----------
m5a = oef_fig('opl_x', 0, 'Een blok op een veer', 'Een blok ligt stil op een veer. De veer wordt 2,0 cm ingedrukt. De veerconstante is 200 N/m. a) Bereken de veerkracht. b) Hoe groot is de zwaartekracht op het blok? c) Teken F<sub>v</sub> en F<sub>z</sub> op het blok (schaal: 1 hokje ≙ 1 N).', sc_drukveer(False),
    [('a', 'F<sub>v</sub> = k · Δl = 200 N/m · 0,020 m = 4,0 N'), ('b', 'het blok ligt stil: F<sub>z</sub> = F<sub>v</sub> = 4,0 N'), ('c', 'F<sub>v</sub>: 4 hokjes vanuit de onderkant naar boven · F<sub>z</sub>: 4 hokjes vanuit het midden naar beneden')],
    'F<sub>v</sub> = F<sub>z</sub> = 4,0 N', sc_drukveer(True))
m5b = oef('opl_x', 0, 'Hoeveel rekt de veer uit?', 'Een veer heeft een veerconstante van 80 N/m. a) Je hangt er een gewichtje aan dat met 2,4 N trekt. Bereken de uitrekking in cm. b) Je hangt er twee zulke gewichtjes aan. Hoeveel wordt de uitrekking nu? Leg uit zonder te rekenen.',
    [('a', 'Δl = F<sub>v</sub> / k = 2,4 N / 80 N/m = 0,030 m = 3,0 cm'), ('b', '6,0 cm: de veerkracht en de uitrekking zijn recht evenredig')],
    'a) 3,0 cm · b) 6,0 cm')

m3g = oef('opl_x', 0, 'Traagheid in vier stappen', 'Leg uit in vier stappen: vóór, wat verandert er, traagheid, gevolg.<ol class="deelvragen" type="a"><li>Je staat in een tram die stilstaat. De tram vertrekt plots. Waarom val je naar achteren?</li><li>Een fietser rijdt 20 km/h en botst tegen een paaltje. Waarom vliegt hij over zijn stuur?</li></ol>',
    [('a · vóór', 'de tram staat stil en jij ook: jouw snelheid is 0 km/h'), ('a · verandert', 'de tram vertrekt: hij gaat sneller rijden'), ('a · traagheid', 'jij wil blijven stilstaan, met dezelfde snelheid van 0 km/h'), ('a · gevolg', 'de tram trekt onder je voeten weg: je valt naar achteren, ten opzichte van de tram'),
     ('b · vóór', 'de fiets en de fietser rijden samen 20 km/h'), ('b · verandert', 'de fiets stopt plots tegen het paaltje'), ('b · traagheid', 'de fietser wil met 20 km/h verder bewegen'), ('b · gevolg', 'hij beweegt verder naar voren en vliegt over zijn stuur')],
    'Traagheid is geen kracht: je wil gewoon je snelheid behouden.')

f_vbew_oef = _ns['f_vbew_oef']
m3h = oef_fig('opl_x', 0, 'Tekenen: de snelheid even later', 'Elk blok beweegt al. De snelheid v (paars) en de resulterende kracht F<sub>r</sub> (zwart) zijn getekend. Teken de snelheid v even later in het stippelblok: langer, even lang of korter? Schrijf erbij: sneller, trager of even snel.', f_vbew_oef(False),
  [('a', 'F<sub>r</sub> wijst mee met v → v langer (bv. 6 hokjes naar rechts) → sneller'), ('b', 'F<sub>r</sub> wijst tegen v in → v korter (bv. 2 hokjes), nog altijd naar rechts → trager'), ('c', 'F<sub>r</sub> = 0 N → v even lang: 3 hokjes naar links → even snel')],
  'Vergelijk de zin van F<sub>r</sub> met de zin van v.', f_vbew_oef(True))
m3i = oef('opl_x', 0, 'Het beweegt al: wat nu?', 'Wordt de snelheidsvector langer, korter of blijft hij even lang? Gaat het voorwerp sneller, trager of even snel?<ol class="deelvragen" type="a"><li>Een bus rijdt 50 km/h. De resulterende kracht is 0 N.</li><li>Een schaatser glijdt naar rechts. De resulterende kracht wijst naar links.</li><li>Een kar rolt naar links. De resulterende kracht wijst naar links.</li><li>Een bal rolt naar rechts. De resulterende kracht wijst naar links.</li><li>Amir zegt over d): "De resulterende kracht wijst naar links, dus de bal rolt nu naar links." Klopt dat? Leg uit.</li></ol>',
  [('a', 'even lang → even snel: de bus blijft 50 km/h rijden'), ('b', 'tegengestelde zin → korter → trager'), ('c', 'dezelfde zin → langer → sneller'), ('d', 'tegengestelde zin → korter → trager'), ('e', 'Nee. De bal rolt nog naar rechts, maar trager. De resulterende kracht verandert de snelheid, niet meteen de zin van de beweging.')],
  'Dezelfde zin: langer en sneller · tegengestelde zin: korter en trager · F<sub>r</sub> = 0: even lang en even snel.')
