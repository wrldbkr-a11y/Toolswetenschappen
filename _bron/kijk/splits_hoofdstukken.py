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
     ['het verschil uitleggen tussen <b>zwaarteveld</b> en <b>zwaartekracht</b> (ook op andere hemellichamen), en F<sub>z</sub> als vector tekenen;',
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
     [('Zet 15 cm om naar meter.', '15 cm = 15 · 10<sup>−2</sup> m = 0,15 m.'),
      ('Een blokje van 300 g hangt stil (zwaarteveldsterkte ≈ 10 N/kg). Hoe groot is de zwaartekracht op het blokje?', '300 g = 0,300 kg; F<sub>z</sub> = 0,300 kg · 10 N/kg = 3,0 N.'),
      ('Waarom moet je harder duwen om een kast in beweging te krijgen dan om ze verder te schuiven?', 'De maximale statische wrijvingskracht is groter dan de dynamische wrijvingskracht.')],
     ['veerkracht tekenen, uitleggen wat een waarde van de veerconstante betekent, F<sub>v</sub> = k · Δl gebruiken en omvormen, grafieken interpreteren en uitleggen wanneer de wet van Hooke geldt.']),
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
],
    'cursus-oog.html': [
    (1,  # Biologie T2 H2 Bouw van het oog
     ['<b>Fotoreceptoren</b> vangen licht op (hoofdstuk 1).',
      'Een <b>receptor</b> zet een prikkel om in een impuls (hoofdstuk 1).',
      'Licht gaat rechtdoor in een middenstof.'],
     [('Welke receptor vangt licht op?', 'Een fotoreceptor.'),
      ('Wat is een prikkeldrempel?', 'De kleinste sterkte van een prikkel die een reactie geeft.'),
      ('Wat is prikkelgewenning?', 'Bij een prikkel die blijft duren, reageert de receptor minder.')],
     ['de <b>inwendige delen van het oog</b> benoemen, herkennen en hun functie geven;',
      'de delen van het <b>netvlies</b> benoemen en herkennen: zenuwcellen, fotoreceptoren, pigmentcellen.']),
    (2,  # Biologie T2 H3 Werking van het oog
     ['De <b>delen van het oog</b>: hoornvlies, pupil, lens, glasachtig lichaam, netvlies (hoofdstuk 2).',
      'Een bolle <b>lens</b> maakt een omgekeerd beeld (fysica, optica).',
      'Het <b>netvlies</b> bevat fotoreceptoren (hoofdstuk 2).'],
     [('Wat is de functie van de iris?', 'Ze regelt hoeveel licht er via de pupil binnenkomt.'),
      ('Waar in het oog liggen de fotoreceptoren?', 'In het netvlies.'),
      ('Een prikkel blijft lang duren. Wat gebeurt er met de receptor?', 'Hij reageert minder: prikkelgewenning.')],
     ['op tekeningen de <b>weg van het licht</b> in het oog aanduiden;',
      'uitleggen dat de <b>lens van vorm verandert</b> om scherp te stellen op voorwerpen dichtbij en veraf, en het verband geven tussen de <b>kromming van de lens</b> en een scherp beeld op het netvlies;',
      '<b>staafjes</b> en <b>kegeltjes</b> vergelijken: vorm, aantal, plaats, waarneming en werking;',
      'uitleggen hoe de fotoreceptoren beelden en <b>kleuren</b> opvangen;',
      'uitleggen dat het beeld in de <b>hersenen</b> verwerkt wordt en wat een <b>optische illusie</b> is.']),
],
    'cursus-klieren.html': [
    (1,  # Biologie T3 H3 Reactie door klieren
     ['<b>Effectoren</b>: spieren en klieren voeren een reactie uit (hoofdstuk 1).',
      'Het schema <b>prikkel → receptor → verwerking → effector → effect</b>.',
      '<b>Homeostase</b>: je lichaam houdt bv. de temperatuur constant (thema 1).',
      'Het <b>bloed</b> stroomt door het hele lichaam: via de <b>slagaders</b> van het hart weg, via de <b>aders</b> terug.'],
     [('Wat doen antagonistische spieren?', 'Ze werken tegengesteld: als de ene samentrekt, ontspant de andere.'),
      ('Wat is de functie van een pees?', 'Ze verbindt een spier met een bot.'),
      ('Welk soort spier is de hartspier?', 'Dwarsgestreept, maar werkt onbewust.')],
     ['het verschil uitleggen tussen <b>excretie</b>- en <b>secretieproducten</b>;',
      'uitleggen welke <b>kliertypes</b> bij de mens voorkomen: <b>exocriene</b> en <b>endocriene</b> klieren;',
      'twee voorbeelden geven van <b>exocriene klieren</b>, hun klierafscheiding en hun functie;',
      'twee voorbeelden geven van <b>endocriene klieren</b>, hun hormoon en hun functie.']),
    (5,  # Biologie T3 H4 Reactie bij andere organismen
     ['Een <b>endocriene klier</b> geeft een <b>hormoon</b> af aan het bloed (hoofdstuk 3).',
      'Ook dieren en planten hebben <b>receptoren</b> (thema 2, hoofdstuk 4).'],
     [('Wat is het verschil tussen excretie en secretie?', 'Een excretieproduct is afval dat het lichaam verlaat; een secretieproduct heeft nog een functie.'),
      ('Geef een voorbeeld van een exocriene klier.', 'Bv. een zweetklier of een speekselklier.'),
      ('Wat is fototropie?', 'Een plant groeit naar het licht toe.')],
     ['uitleggen hoe ook <b>dieren</b> (kikker: metamorfose) en <b>planten</b> (banaan: ethyleen) met hormonen reageren.']),
],
    'cursus-zenuwstelsel.html': [
    (1,  # Biologie T4 H1 Het menselijk organisme als systeem
     ['Het schema <b>prikkel → receptor → verwerking → effector → effect</b> (thema 2 en 3).',
      '<b>Receptoren</b> vangen prikkels op (thema 2); <b>effectoren</b> voeren de reactie uit (thema 3).',
      '<b>Endocriene klieren</b> geven <b>hormonen</b> af aan het bloed (thema 3).'],
     [('Wat is een hormoon?', 'Een stof die een klier afgeeft aan het bloed en die elders in het lichaam een effect heeft.'),
      ('Wat is het verschil tussen een endocriene en een exocriene klier?', 'Een endocriene klier geeft af aan het bloed, een exocriene via een afvoerbuis.'),
      ('Welke spier trekt samen als je je arm buigt?', 'De biceps.')],
     ['uitleggen hoe prikkels en reacties <b>gecoördineerd</b> worden door het <b>zenuwstelsel</b> en het <b>hormoonstelsel</b>.']),
    (2,  # Biologie T4 H2 Bouw en functie van het zenuwstelsel
     ['Het <b>zenuwstelsel</b> en het <b>hormoonstelsel</b> coördineren prikkels en reacties (hoofdstuk 1).',
      'Het <b>skelet</b>: schedel en wervelkolom.'],
     [('Welke twee stelsels coördineren je reacties?', 'Het zenuwstelsel en het hormoonstelsel.'),
      ('Welk stelsel werkt het snelst?', 'Het zenuwstelsel.'),
      ('Wat is een effector?', 'Een spier of een klier die de reactie uitvoert.')],
     ['het verschil uitleggen tussen het <b>centrale</b> en het <b>perifere zenuwstelsel</b>;',
      'uitleggen hoe de <b>hersenen</b> en het <b>ruggenmerg</b> beschermd worden;',
      'de grote <b>delen van de hersenen</b> benoemen en herkennen.']),
    (4,  # Biologie T4 H3 Impulsen doorgeven
     ['Het <b>centrale</b> en het <b>perifere zenuwstelsel</b> (hoofdstuk 2).',
      'De bouw van een <b>cel</b>: celmembraan, cytoplasma en celkern.'],
     [('Wat hoort bij het centrale zenuwstelsel?', 'De hersenen en het ruggenmerg.'),
      ('Welk deel van de hersenen regelt het evenwicht?', 'De kleine hersenen.'),
      ('Wat beschermt de hersenen?', 'De schedel, de hersenvliezen en het hersenvocht.')],
     ['de <b>delen van het neuron</b> herkennen en benoemen;',
      'de <b>soorten neuronen</b> benoemen en herkennen;',
      'uitleggen hoe de <b>elektrische impulsgeleiding</b> binnen neuronen verloopt;',
      'uitleggen hoe de <b>chemische impulsoverdracht</b> tussen neuronen verloopt.']),
],
    'cursus-coordinatie.html': [
    (1,  # Biologie T4 H4 Coördinerende rol van het zenuwstelsel
     ['Het <b>CZS</b> en het <b>PZS</b>; de delen van de <b>hersenen</b> (hoofdstuk 2).',
      'Sensorisch neuron, schakelneuron en motorisch neuron (hoofdstuk 3).'],
     [('Wat is de synaptische spleet?', 'De ruimte tussen twee zenuwcellen, waar een neurotransmitter de prikkel overbrengt.'),
      ('Welk neuron brengt een impuls naar een spier?', 'Een motorisch neuron.'),
      ('Wat is het verschil tussen een excretie- en een secretieproduct?', 'Een excretieproduct is afval; een secretieproduct heeft nog een functie.')],
     ['het verschil uitleggen tussen het <b>animale</b> en het <b>autonome zenuwstelsel</b>;',
      'uitleggen hoe de informatie gaat bij <b>reflexen</b>, via het <b>ruggenmerg</b> of de <b>hersenstam</b>;',
      'uitleggen hoe de informatie gaat bij <b>bewuste bewegingen</b>, via de <b>hersenen</b>.']),
    (3,  # Biologie T4 H5 Coördinerende rol van het hormoonstelsel
     ['<b>Homeostase</b> en <b>negatieve feedback</b> (thema 1).',
      '<b>Endocriene klieren</b> en <b>hormonen</b> (thema 3).',
      'Een <b>reflex</b> gaat via het ruggenmerg (hoofdstuk 4).'],
     [('Wat is een reflex?', 'Een snelle, onbewuste reactie via het ruggenmerg of de hersenstam.'),
      ('Wat doet het autonome zenuwstelsel?', 'Het regelt organen zonder dat je het wilt, bv. de hartslag.'),
      ('Wat is negatieve feedback?', 'Het lichaam stuurt een verandering terug, zodat alles in evenwicht blijft.')],
     ['het verschil uitleggen tussen informatie via het <b>zenuwstelsel</b> en via het <b>hormoonstelsel</b>;',
      'uitleggen hoe de <b>alvleesklier</b> zorgt voor <b>homeostase</b> van de <b>bloedsuikerspiegel</b>;',
      'de drie vormen van <b>diabetes</b> benoemen.']),
],
    # ---------------- 3ASO fysica ----------------
    'cursus-krachten-3aso.html': [
    (1,  # H1 Rekenen in de fysica (eerste fysicahoofdstuk van het jaar)
     ['Met een <b>lat</b> een lengte meten in cm en mm.',
      'Rekenen met <b>kommagetallen</b> en een <b>rekenmachine</b> gebruiken.',
      'Een formule invullen: in A = l · b (oppervlakte van een rechthoek) vul je de getallen in plaats van de letters in.'],
     [('Hoeveel centimeter is 1 meter? Hoeveel gram is 1 kilogram?', '1 m = 100 cm en 1 kg = 1000 g.'),
      ('Een rechthoek is 4 m lang en 3 m breed. Bereken de oppervlakte.', 'A = l · b = 4 m · 3 m = 12 m².'),
      ('Hoeveel nullen heeft één miljoen?', 'Zes: 1 000 000.')],
     ['meetresultaten weergeven in de <b>SI-eenheid</b> en in een <b>afgeleide eenheid</b>;',
      'meetresultaten weergeven met het juiste aantal <b>beduidende cijfers</b>;',
      'de <b>wetenschappelijke notatie</b> gebruiken.']),
    (2,  # H2 Krachten
     ['Een meetresultaat is een getal met een eenheid (hoofdstuk 1).',
      'Met een lat een lengte meten in cm.',
      'Krachten uit het dagelijks leven: duwen, trekken, optillen.'],
     [('Wat is de SI-eenheid van massa? En van tijd?', 'De kilogram (kg) en de seconde (s).'),
      ('Schrijf 25 000 m in wetenschappelijke notatie.', '2,5 · 10<sup>4</sup> m.'),
      ('Hoeveel beduidende cijfers heeft 0,050 m?', 'Twee: de 5 en de 0 erachter. De nullen vooraan tellen niet mee.')],
     ['het <b>statisch</b> en <b>dynamisch effect</b> van een kracht aantonen in concrete situaties;',
      'een kracht voorstellen als <b>vector</b> en krachten <b>tekenen op schaal</b>.']),
    (4,  # H3 Kracht en beweging
     ['Een kracht is een <b>vector</b>: aangrijpingspunt, richting, zin en grootte (hoofdstuk 2).',
      'Een kracht tekenen op schaal (hoofdstuk 2).',
      'Snelheid uit het dagelijks leven: hoe snel iets gaat, bv. in km/h.'],
     [('Noem de vier kenmerken van een kracht.', 'Aangrijpingspunt, richting, zin en grootte.'),
      ('Je kneedt deeg. Is dat een statisch of een dynamisch effect?', 'Statisch: de vorm verandert.'),
      ('De schaal is 1 cm ≙ 20 N. Hoe lang teken je een kracht van 60 N?', '60 N : 20 N = 3 → 3 cm.')],
     ['aantonen hoe de <b>bewegingstoestand</b> van een voorwerp verandert;',
      'het <b>traagheidsbeginsel</b> uitleggen en de <b>snelheidsvector</b> tekenen.']),
    (7,  # H4 Zwaartekracht
     ['Een kracht tekenen als vector, op schaal (hoofdstuk 2).',
      'De resulterende kracht en wat ze met de beweging doet (hoofdstuk 3).',
      'Een formule omvormen (hoofdstuk 1).'],
     [('Wat is traagheid?', 'Een voorwerp wil zijn bewegingstoestand behouden: in rust blijven, of even snel rechtdoor verder bewegen.'),
      ('Twee krachten van 30 N trekken in tegengestelde zin aan een doos die stil ligt. Wat doet de doos?', 'Ze blijft stil liggen: de resulterende kracht is 0 N.'),
      ('Zet 450 g om naar kg.', '450 g = 450 · 10<sup>−3</sup> kg = 0,450 kg.')],
     ['uitleggen dat de <b>zwaartekracht</b> werkt in het <b>zwaarteveld</b> van een hemellichaam, het verschil tussen beide geven en F<sub>z</sub> als vector tekenen;',
      'de formule <b>F<sub>z</sub> = m · g</b> gebruiken en omvormen, en het verband tussen zwaartekracht en massa in woorden geven;',
      'het verschil geven tussen <b>massa</b>, <b>zwaartekracht</b>, <b>gewicht</b> en <b>normaalkracht</b>.']),
    (10,  # H5 Veerkracht
     ['F<sub>z</sub> = m · g (hoofdstuk 4).',
      'Een formule omvormen en eenheden omzetten (cm → m).',
      'Een kracht tekenen op schaal.'],
     [('Een blokje van 200 g hangt stil. De zwaarteveldsterkte is 9,81 N/kg. Hoe groot is de zwaartekracht op het blokje?', 'm = 200 g = 0,200 kg; F<sub>z</sub> = 0,200 kg · 9,81 N/kg = 1,96 N.'),
      ('Wat is het verschil tussen massa en gewicht?', 'Massa (kg) is de hoeveelheid stof en is overal gelijk. Gewicht (N) is de kracht die een voorwerp uitoefent op zijn steun of ophangpunt.'),
      ('Zet 12 cm om naar meter.', '12 cm = 12 · 10<sup>−2</sup> m = 0,12 m.')],
     ['uitleggen wat <b>veerkracht</b> is, het verband tussen veerkracht, veerconstante en uitrekking in woorden geven, en de formule <b>F<sub>v</sub> = k · Δl</b> gebruiken en omvormen.']),
    ],
    'cursus-snelheid-3aso.html': [
    (1,  # H1 Basisbegrippen van een beweging
     ['Een getal met een <b>eenheid</b>: 300 m, 20 s. Zonder eenheid betekent een getal niets.',
      'Omzetten: 1 km = 1000 m, 1 h = 60 min = 3600 s.',
      'Zo los je een vraagstuk op (thema Krachten): gegeven, gevraagd, formule, oplossing met eenheden, antwoordzin.'],
     [('Een fiets rijdt even snel rechtdoor. Hoe groot is de resulterende kracht op de fiets?', '0 N: de bewegingstoestand verandert niet.'),
      ('Een auto versnelt. Teken je de snelheidsvector even later langer of korter?', 'Langer: hoe groter de snelheid, hoe langer de pijl.'),
      ('Een veer heeft een veerconstante van 50 N/m. Wat betekent dat?', 'Je hebt 50 N nodig om de veer 1 m uit te rekken.')],
     ['het verschil uitleggen tussen <b>puntmassa</b>, <b>baan</b>, <b>positie</b>, <b>tijdstip</b>, <b>verplaatsing</b> en <b>tijdsverloop</b>.']),
    (3,  # H2 Snelheid
     ['Positie, verplaatsing en tijdsverloop (hoofdstuk 1).',
      'Omzetten: 1 km = 1000 m, 1 h = 3600 s.',
      'Een formule omvormen: uit a = b ÷ c volgt b = a · c en c = b ÷ a.'],
     [('Je beginpositie is 200 m, je eindpositie is 500 m. Hoe groot is je verplaatsing?', 'Δx = 500 m − 200 m = 300 m.'),
      ('"De les duurt 50 minuten." Is dat een tijdstip of een tijdsverloop?', 'Een tijdsverloop.'),
      ('Wanneer mag je een auto zien als een puntmassa?', 'Als de auto klein is tegenover de afstand die hij aflegt.')],
     ['het begrip <b>snelheid</b> uitleggen;',
      'het verschil uitleggen tussen <b>gemiddelde</b> en <b>ogenblikkelijke snelheid</b>;',
      'een <b>eenparig rechtlijnige beweging</b> (ERB) beschrijven en herkennen;',
      'de formule v = Δx / Δt gebruiken en <b>omvormen</b> om Δx of Δt te berekenen;',
      'de <b>x(t)-grafiek</b> en de <b>v(t)-grafiek</b> van een ERB tekenen;',
      'het verband uitleggen tussen de <b>helling</b> van de x(t)-grafiek en de snelheid;',
      'het <b>differentiequotiënt Δx/Δt</b> uitleggen.']),
    ],
}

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
