#!/usr/bin/env python3
"""Voorkennis, 'Weet je nog?' (herhaling) en 'Voorspel eerst' in de fysicatools.

    python3 _bron/herhaal.py        (vanuit de map van de repo; veilig om opnieuw te draaien)

Draai dit NA _bron/aso/bouw_3aso.py en _bron/ev/potentiaal.py: die maken bestanden opnieuw.

Per tool (DATA):
  vk   lijst met voorkennis (HTML), of None als de tool al een vak Voorkennis heeft
  wjn  drie vragen over vorige lessen: (vraag, [opties], index juist, uitleg). Zie WJN onderaan: haalbaar, moeilijker en nodig, ander hoofdstuk.
  vs   voorspelvragen: (kopteksttekst, vraag, [opties], index juist, uitleg)
       Het vak komt net onder de kop (h2/h3/h4) waarvan de tekst begint met kopteksttekst.
Het blok wordt in de browser onder de lesdoelen gezet (of onder de titel).
Leidraad wetenschappen: aanbeveling 1 (voortbouwen, misconcepties) en 4 (kennis ophalen). Breinprincipes: voortbouwen, herhalen.
"""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
BEGIN, EINDE = '<!--herhaal-->', '<!--/herhaal-->'

REKENEN = dict(
    vk=['Rekenen met kommagetallen en breuken (wiskunde).', 'Machten van 10: 10³ = 1000 en 10⁻² = 0,01 (wiskunde).'],
    wjn=[('Hoeveel is 10³?', ['1000', '300', '30'], 0, '10³ = 10 · 10 · 10 = 1000.'),
         ('Hoeveel is 0,25 · 100?', ['25', '2,5', '250'], 0, 'Maal 100: de komma schuift twee plaatsen naar rechts.'),
         ('In welke eenheid druk je een massa uit?', ['kilogram (kg)', 'newton (N)', 'meter (m)'], 0, 'Massa meet je in kg. Newton is de eenheid van kracht.')])
KRACHTBEW = dict(
    vk=['Eenheden omzetten en de SI-eenheden kg, m en s (hoofdstuk 1).', 'Wetenschappelijke notatie (hoofdstuk 1).'],
    wjn=[('Wat is de SI-eenheid van massa?', ['kilogram (kg)', 'gram (g)', 'newton (N)'], 0, 'De SI-eenheid van massa is de kilogram.'),
         ('Hoe schrijf je 2500 in wetenschappelijke notatie?', ['2,5 · 10³', '25 · 10²', '2,5 · 10²'], 0, 'Eén cijfer voor de komma: 2,5. De komma schoof 3 plaatsen: 10³.'),
         ('Hoeveel m is 1,2 km?', ['1200 m', '120 m', '12 m'], 0, '1 km = 1000 m, dus 1,2 km = 1200 m.')])
SNELHEID = dict(
    vk=['Eenheden omzetten: km naar m, h naar s (thema 2, hoofdstuk 1).', 'Een grafiek aflezen: welke waarde hoort bij welk tijdstip (wiskunde).'],
    wjn=[('Hoeveel seconden zitten er in 1 uur?', ['3600 s', '60 s', '360 s'], 0, '1 h = 60 min = 60 · 60 s = 3600 s.'),
         ('Hoeveel m is 2,4 km?', ['2400 m', '240 m', '24 m'], 0, '1 km = 1000 m.'),
         ('De resulterende kracht op een rijdende tram is 0 N. Wat doet de tram?', ['Hij rijdt verder met dezelfde snelheid.', 'Hij stopt.', 'Hij versnelt.'], 0, 'Traagheid: als F<sub>r</sub> = 0 N, blijft de bewegingstoestand gelijk.')])

DATA = {
 'rekenen-fysica': REKENEN, 'rekenen-fysica-3aso': REKENEN,
 'optica': dict(
    vk=['Een hoek meten en tekenen met je geodriehoek, in graden (wiskunde).', 'Een loodlijn tekenen: een rechte die een hoek van 90° maakt (wiskunde).'],
    wjn=[('Hoeveel graden is een rechte hoek?', ['90°', '180°', '45°'], 0, 'Een rechte hoek is 90°.'),
         ('Hoe staat een loodlijn op een rechte?', ['loodrecht, onder 90°', 'evenwijdig', 'schuin, onder 45°'], 0, 'Een loodlijn maakt een rechte hoek met de rechte.'),
         ('Hoe meet je een hoek nauwkeurig?', ['met de gradenboog van je geodriehoek', 'met de lengte van de benen', 'met je oog'], 0, 'De gradenboog op je geodriehoek geeft de hoek in graden.')],
    vs=[('Breking van een dichte naar een ijle middenstof', 'Een lichtstraal gaat schuin van water naar lucht. Wat doet de straal aan het grensvlak?',
         ['Hij breekt van de normaal weg.', 'Hij breekt naar de normaal toe.', 'Hij gaat rechtdoor.'], 0,
         'Van een optisch dichte naar een optisch ijle middenstof breekt de straal van de normaal weg: de brekingshoek is groter dan de invalshoek.')]),
 'krachten-construeren': dict(
    vk=['Een kracht als vector: aangrijpingspunt, richting, zin en grootte (hoofdstuk 2).', 'Een kracht tekenen met een schaal (hoofdstuk 2).', 'De stelling van Pythagoras (wiskunde).'],
    wjn=[('Hoeveel kenmerken heeft een vector?', ['4', '2', '3'], 0, 'Aangrijpingspunt, richting, zin en grootte.'),
         ('Schaal: 1 cm ≙ 10 N. De pijl is 3,5 cm lang. Hoe groot is de kracht?', ['35 N', '3,5 N', '350 N'], 0, '3,5 · 10 N = 35 N.'),
         ('In een rechthoekige driehoek zijn de rechthoekszijden 3 cm en 4 cm. Hoe lang is de schuine zijde?', ['5 cm', '7 cm', '1 cm'], 0, 'Pythagoras: √(3² + 4²) = √25 = 5 cm.')]),
 'krachten-beweging': dict(KRACHTBEW, vs=[('Traagheid in de bus', 'Je staat in de bus en houdt je niet vast. De bus remt plots. Wat gebeurt er met jou?',
         ['Je valt naar voren.', 'Je valt naar achteren.', 'Je blijft gewoon staan.'], 0,
         'Traagheid: je lichaam wil met dezelfde snelheid verder bewegen. De bus remt, jij niet: je valt naar voren.')]),
 'krachten-beweging-3aso': dict(KRACHTBEW, vs=[('Traagheid in de bus', 'Je staat in de bus en houdt je niet vast. De bus remt plots. Wat gebeurt er met jou?',
         ['Je valt naar voren.', 'Je valt naar achteren.', 'Je blijft gewoon staan.'], 0,
         'Traagheid: je lichaam wil met dezelfde snelheid verder bewegen. De bus remt, jij niet: je valt naar voren.')]),
 'krachten': dict(
    vk=['Een kracht tekenen als vector, met een schaal (hoofdstuk 2).', 'Krachten samenstellen tot een resulterende kracht (hoofdstuk 2).', 'Traagheid en resulterende kracht (hoofdstuk 3).'],
    wjn=[('Waar begint een krachtpijl?', ['in het aangrijpingspunt, op het voorwerp waarop de kracht werkt', 'altijd in het midden van de tekening', 'op het voorwerp dat de kracht uitoefent'], 0, 'Een krachtpijl begint in het aangrijpingspunt, op het voorwerp waarop de kracht werkt.'),
         ('Twee krachten van 30 N en 20 N werken in dezelfde richting en zin. Hoe groot is de resulterende kracht?', ['50 N', '10 N', '36 N'], 0, 'Zelfde richting en zin: F<sub>r</sub> = F₁ + F₂ = 50 N.'),
         ('De resulterende kracht op een voorwerp is 0 N. Wat doet het voorwerp?', ['Het behoudt zijn bewegingstoestand.', 'Het stopt altijd.', 'Het versnelt.'], 0, 'Traagheidswet: bij F<sub>r</sub> = 0 N blijft de bewegingstoestand gelijk.')]),
 'krachten-3aso': dict(
    vk=['Een kracht tekenen als vector, met een schaal (hoofdstuk 2).', 'Traagheid en resulterende kracht (hoofdstuk 3).'],
    wjn=[('Waar begint een krachtpijl?', ['in het aangrijpingspunt, op het voorwerp waarop de kracht werkt', 'altijd in het midden van de tekening', 'op het voorwerp dat de kracht uitoefent'], 0, 'Een krachtpijl begint in het aangrijpingspunt, op het voorwerp waarop de kracht werkt.'),
         ('Schaal: 1 cm ≙ 10 N. De pijl is 3,5 cm lang. Hoe groot is de kracht?', ['35 N', '3,5 N', '350 N'], 0, '3,5 · 10 N = 35 N.'),
         ('De resulterende kracht op een voorwerp is 0 N. Wat doet het voorwerp?', ['Het behoudt zijn bewegingstoestand.', 'Het stopt altijd.', 'Het versnelt.'], 0, 'Traagheid: bij F<sub>r</sub> = 0 N blijft de bewegingstoestand gelijk.')]),
 'snelheid-afgelegde-weg': SNELHEID,
 'snelheid-3aso': dict(SNELHEID, vk=['Eenheden omzetten: km naar m, h naar s (thema 1, hoofdstuk 1).', 'Een grafiek aflezen: welke waarde hoort bij welk tijdstip (wiskunde).']),
 'druk': dict(
    vk=['Zwaartekracht: F<sub>z</sub> = m · g, met g = 9,81 N/kg (3de jaar).', 'Oppervlakte omzetten: 1 cm² = 0,0001 m² (3de jaar).', 'Massadichtheid: ρ = m / V (3de jaar, chemie).'],
    wjn=[('Hoe groot is de zwaartekracht op een tas van 2 kg?', ['19,6 N', '2 N', '0,2 N'], 0, 'F<sub>z</sub> = m · g = 2 kg · 9,81 N/kg = 19,6 N.'),
         ('Hoeveel cm² is 1 m²?', ['10 000 cm²', '100 cm²', '1000 cm²'], 0, '1 m² = 100 cm · 100 cm = 10 000 cm².'),
         ('Een boek ligt op tafel. Welke kracht oefent het boek uit op de tafel?', ['het gewicht F<sub>G</sub>', 'de zwaartekracht F<sub>z</sub>', 'de normaalkracht F<sub>N</sub>'], 0, 'Het gewicht werkt op de steun. De zwaartekracht werkt op het boek zelf, de normaalkracht ook.')]),
 'energie-vermogen': dict(
    vk=['Zwaartekracht F<sub>z</sub> = m · g (3de jaar).', 'Snelheid v = Δx / Δt (3de jaar).', 'Veerkracht F<sub>v</sub> = k · Δl (3de jaar).'],
    wjn=[('Een kracht van 200 N werkt op 0,5 m². Hoe groot is de druk?', ['400 Pa', '100 Pa', '200,5 Pa'], 0, 'p = F / A = 200 N / 0,5 m² = 400 Pa.'),
         ('Een voorwerp drijft op water. Hoe groot is de archimedeskracht?', ['even groot als de zwaartekracht', 'kleiner dan de zwaartekracht', 'nul'], 0, 'Drijven: de archimedeskracht en de zwaartekracht zijn in evenwicht.'),
         ('Een veer met k = 50 N/m rekt 0,1 m uit. Hoe groot is de veerkracht?', ['5 N', '500 N', '0,5 N'], 0, 'F<sub>v</sub> = k · Δl = 50 N/m · 0,1 m = 5 N.')]),
 'warmte-gassen': dict(
    vk=['Het deeltjesmodel: een stof bestaat uit kleine deeltjes die bewegen (chemie).', 'Kinetische energie E<sub>kin</sub> = ½ · m · v² (thema 2).', 'Druk in een gas: botsende deeltjes (thema 1).'],
    wjn=[('De snelheid van een deeltje verdubbelt. Wat gebeurt er met zijn kinetische energie?', ['Ze wordt 4 keer zo groot.', 'Ze wordt 2 keer zo groot.', 'Ze blijft gelijk.'], 0, 'E<sub>kin</sub> = ½ · m · v²: v verdubbelt, v² wordt 4 keer zo groot.'),
         ('Wat zegt de wet van behoud van energie?', ['Energie gaat niet verloren en ontstaat niet uit het niets.', 'Energie verdwijnt na een tijd.', 'Alleen kinetische energie blijft behouden.'], 0, 'Energie wordt alleen omgezet in een andere vorm.'),
         ('Waarom is er druk in een gas?', ['De deeltjes botsen tegen de wand en oefenen een kracht uit.', 'Het gas is zwaar.', 'De deeltjes staan stil.'], 0, 'Al die botsingen samen geven een kracht op de wand. Druk = kracht per oppervlakte.')],
    vs=[('Temperatuur, warmte en thermisch evenwicht', 'Je legt een blok van 80 °C tegen een even groot blok van 10 °C, van dezelfde stof. Welke temperatuur krijgen ze op het einde?',
         ['allebei 45 °C', 'allebei 80 °C', 'allebei 10 °C'], 0,
         'Er stroomt warmte van warm naar koud tot beide even warm zijn. Bij dezelfde stof en massa kom je in het midden uit: 45 °C.')]),
 'elektriciteit': dict(
    vk=['Atoombouw: protonen (+) in de kern, elektronen (−) errond (chemie).', 'Energie en vermogen: P = E / Δt (thema 2).'],
    wjn=[('Welke deeltjes in een atoom hebben een negatieve lading?', ['de elektronen', 'de protonen', 'de neutronen'], 0, 'Elektronen zijn negatief, protonen positief, neutronen neutraal.'),
         ('Een toestel zet 600 J om in 10 s. Hoe groot is het vermogen?', ['60 W', '6000 W', '590 W'], 0, 'P = E / Δt = 600 J / 10 s = 60 W.'),
         ('Wat gebeurt er met de deeltjes als een stof warmer wordt?', ['Ze bewegen sneller.', 'Ze worden groter.', 'Ze bewegen trager.'], 0, 'Hogere temperatuur = grotere gemiddelde bewegingsenergie.')]),
 'ladingen': dict(
    vk=['Atoombouw: protonen en neutronen in de kern, elektronen errond (chemie).', 'Elektrische stroom: bewegende elektronen (4de jaar).'],
    wjn=[('Welke lading heeft een proton?', ['positief', 'negatief', 'geen'], 0, 'Een proton is positief, een elektron negatief.'),
         ('Wat beweegt er in een metalen draad als er stroom loopt?', ['elektronen', 'protonen', 'atoomkernen'], 0, 'In een metaal bewegen de vrije elektronen. De kernen zitten vast.'),
         ('In welke eenheid meet je de stroomsterkte?', ['ampère (A)', 'volt (V)', 'ohm (Ω)'], 0, 'Stroomsterkte in A, spanning in V, weerstand in Ω.')]),
 'elektrostatica': dict(
    vk=['Geleiders en isolatoren (1.1).', 'Gelijke ladingen stoten elkaar af, tegengestelde ladingen trekken elkaar aan (1.1).'],
    wjn=[('Een voorwerp heeft een teveel aan elektronen. Welke lading heeft het?', ['negatief', 'positief', 'neutraal'], 0, 'Elektronen zijn negatief: een teveel maakt het voorwerp negatief.'),
         ('Wat kan vrij bewegen in een geleider?', ['de vrije elektronen', 'de protonen', 'de atoomkernen'], 0, 'In een geleider kunnen de vrije elektronen bewegen. De protonen zitten vast in de kern.'),
         ('Wat doet aarding?', ['Elektronen kunnen van of naar de aarde stromen.', 'Het voorwerp wordt zwaarder.', 'De protonen stromen weg.'], 0, 'Via de aarding kunnen elektronen wegvloeien of toestromen.')]),
 'krachten-op-ladingen': dict(
    vk=['Lading en elementaire lading e = 1,6 · 10⁻¹⁹ C (hoofdstuk 1).', 'Krachten samenstellen als vectoren (3de jaar).'],
    wjn=[('Twee negatieve ladingen liggen dicht bij elkaar. Wat doen ze?', ['Ze stoten elkaar af.', 'Ze trekken elkaar aan.', 'Niets.'], 0, 'Gelijke ladingen stoten elkaar af.'),
         ('Hoeveel coulomb is 5 µC?', ['5 · 10⁻⁶ C', '5 · 10⁻³ C', '5 · 10⁶ C'], 0, 'µ (micro) = 10⁻⁶.'),
         ('Twee krachten van 3 N en 4 N staan loodrecht op elkaar. Hoe groot is de resulterende kracht?', ['5 N', '7 N', '1 N'], 0, 'Pythagoras: √(3² + 4²) = 5 N.')]),
 'elektrisch-veld': dict(
    vk=None,
    wjn=[('De afstand tussen twee ladingen wordt twee keer zo groot. Wat gebeurt er met de coulombkracht?', ['Ze wordt 4 keer zo klein.', 'Ze wordt 2 keer zo klein.', 'Ze blijft gelijk.'], 0, 'F<sub>c</sub> = k · |Q₁| · |Q₂| / r²: dubbele r geeft r² vier keer zo groot.'),
         ('Een lading van +2 µC en een lading van −3 µC liggen naast elkaar. Wat doen ze?', ['Ze trekken elkaar aan.', 'Ze stoten elkaar af.', 'Niets.'], 0, 'Tegengestelde ladingen trekken elkaar aan.'),
         ('De lading Q₁ is groter dan de lading Q₂. Welke lading voelt de grootste kracht?', ['Ze voelen een even grote kracht.', 'Q₁', 'Q₂'], 0, 'De krachten zijn even groot en hebben een tegengestelde zin.')],
    vs=[('Veldlijnen — puntlading', 'Je gaat twee keer zo ver van een puntlading. Wat gebeurt er met de veldsterkte E?',
         ['Ze wordt 4 keer zo klein.', 'Ze wordt 2 keer zo klein.', 'Ze blijft gelijk.'], 0,
         'E = k · Q / r²: twee keer zo ver geeft r² vier keer zo groot, dus E vier keer zo klein. Kijk naar de grafiek onder de tekening.')]),
 'potentiaal': dict(
    vk=['Elektrisch veld: E = F / Q, en in een homogeen veld E = U / d (hoofdstuk 3).', 'Potentiële gravitationele energie E<sub>pot</sub> = m · g · h en arbeid W = F · Δx (4de jaar).'],
    wjn=[('Tussen twee platen staat 100 V. Ze staan 0,05 m uit elkaar. Hoe groot is het elektrisch veld?', ['2000 N/C', '5 N/C', '20 N/C'], 0, 'E = U / d = 100 V / 0,05 m = 2000 N/C.'),
         ('In welke richting werkt de kracht op een proton in een elektrisch veld?', ['in de zin van E', 'tegen E in', 'loodrecht op E'], 0, 'Een positieve lading voelt een kracht mee met E. Een negatieve lading tegen E in.'),
         ('Een kracht van 2 N verplaatst een voorwerp 3 m in de zin van de kracht. Hoe groot is de arbeid?', ['6 J', '1,5 J', '5 J'], 0, 'W = F · Δx = 2 N · 3 m = 6 J.')]),
 'schakelingen': dict(
    vk=['De wet van Ohm: U = R · I (4de jaar).', 'Serie- en parallelschakeling (4de jaar).'],
    wjn=[('Over een weerstand staat 6 V en er loopt 0,2 A. Hoe groot is de weerstand?', ['30 Ω', '1,2 Ω', '0,03 Ω'], 0, 'R = U / I = 6 V / 0,2 A = 30 Ω.'),
         ('Wat is gelijk in een serieschakeling?', ['de stroomsterkte door elke weerstand', 'de spanning over elke weerstand', 'niets'], 0, 'In serie loopt overal dezelfde stroom.'),
         ('Wat is gelijk in een parallelschakeling?', ['de spanning over elke tak', 'de stroomsterkte in elke tak', 'de weerstand van elke tak'], 0, 'In parallel staat over elke tak dezelfde spanning.')]),
 'elektromagnetisme': dict(
    vk=['Elektrische stroom: bewegende lading, in ampère (4de jaar).', 'Veldlijnen bij het elektrisch veld (thema 1).'],
    wjn=[('Waar is een veld het sterkst?', ['waar de veldlijnen dicht bij elkaar liggen', 'waar de veldlijnen ver uit elkaar liggen', 'overal even sterk'], 0, 'Dichte veldlijnen = sterk veld.'),
         ('Kunnen twee veldlijnen elkaar snijden?', ['Nee, nooit.', 'Ja, altijd.', 'Alleen bij een sterk veld.'], 0, 'In elk punt heeft het veld maar één richting.'),
         ('Wat is elektrische stroom?', ['bewegende lading', 'stilstaande lading', 'een soort warmte'], 0, 'Stroom is lading die beweegt, in een metaal: elektronen.')]),
 'kernfysica': dict(
    vk=['Atoombouw: atoomnummer Z = aantal protonen, massagetal A = protonen + neutronen (chemie).', 'De elektronvolt: 1 eV = 1,6 · 10⁻¹⁹ J (thema 1).'],
    wjn=[('Wat is het atoomnummer Z?', ['het aantal protonen', 'het aantal neutronen', 'protonen + neutronen'], 0, 'Z = aantal protonen. Het massagetal A = protonen + neutronen.'),
         ('Een atoom heeft 6 protonen en 8 neutronen. Wat is het massagetal?', ['14', '6', '8'], 0, 'A = 6 + 8 = 14.'),
         ('Waarom stoten de protonen in een kern elkaar af?', ['Ze hebben allemaal een positieve lading.', 'Ze zijn te zwaar.', 'Ze stoten elkaar niet af.'], 0, 'Gelijke ladingen stoten elkaar af. De sterke kernkracht houdt de kern toch samen.')]),
}


# uitgebreide voorkennis, met links naar de tool waar die leerstof staat
def L(f,t): return f'<a href="{f}.html">{t}</a>'
FO='Een formule omvormen ('+L('formuleredeneertool','Formules omvormen')+').'
VK={
'rekenen-fysica':['Rekenen met kommagetallen, breuken en procenten (wiskunde).','Machten van 10: 10³ = 1000, 10⁻² = 0,01 (wiskunde).','Een onbekende berekenen uit een vergelijking (wiskunde).','Eenheden uit het dagelijks leven: m, kg, s, L.'],
'optica':['Een hoek meten en tekenen met de geodriehoek, in graden (wiskunde).','Een loodlijn tekenen (90°) en evenwijdige rechten tekenen (wiskunde).','Gelijkvormige driehoeken (wiskunde), voor de vergrotingsfactor.','Je ziet iets als er licht in je oog komt (1ste graad).',FO],
'krachten-construeren':['Een kracht als vector: aangrijpingspunt, richting, zin en grootte (hoofdstuk 2, '+L('krachten-beweging','Traagheid, resulterende kracht en beweging')+').','Een kracht tekenen en aflezen met een schaal (hoofdstuk 2).','Evenwijdige rechten tekenen met de geodriehoek (wiskunde).','De stelling van Pythagoras (wiskunde).'],
'krachten-beweging':['SI-eenheden en eenheden omzetten (hoofdstuk 1, '+L('rekenen-fysica','Rekenen in de fysica')+').','Massa in kilogram (kg), kracht in newton (N) (1ste graad).','Een hoek en evenwijdige rechten tekenen met de geodriehoek (wiskunde).','Sneller, trager of even snel bewegen herkennen (dagelijks leven).'],
'krachten':['Een kracht tekenen als vector, met een schaal (hoofdstuk 2).','Krachten samenstellen en ontbinden (hoofdstuk 2, '+L('krachten-construeren','Krachten samenstellen en ontbinden')+').','Traagheid en resulterende kracht (hoofdstuk 3, '+L('krachten-beweging','Traagheid')+').','Massa en massadichtheid (1ste graad, chemie).','Recht evenredig: een rechte door de oorsprong (wiskunde).',FO],
'snelheid-afgelegde-weg':['Eenheden omzetten: km en m, h en s (thema 2, '+L('rekenen-fysica','Rekenen in de fysica')+').','Traagheid: bij F<sub>r</sub> = 0 N blijft de snelheid gelijk (thema 2, '+L('krachten-beweging','Traagheid')+').','Een vector: richting en zin (thema 2).','Een grafiek aflezen en de helling van een rechte (wiskunde).',FO],
'druk':['F<sub>z</sub> = m · g, gewicht en normaalkracht (3de jaar, '+L('krachten','Krachten')+').','Oppervlakte en volume omzetten: cm² en m², cm³ en m³ (3de jaar, '+L('rekenen-fysica','Rekenen in de fysica')+').','Massadichtheid ρ = m / V (chemie).','Deeltjesmodel en aggregatietoestanden (chemie).','Krachtenbalans en resulterende kracht (3de jaar).',FO],
'energie-vermogen':['F<sub>z</sub> = m · g en veerkracht F<sub>v</sub> = k · Δl (3de jaar, '+L('krachten','Krachten')+').','Snelheid v = Δx / Δt, km/h en m/s (3de jaar, '+L('snelheid-afgelegde-weg','Snelheid')+').','Een kracht ontbinden in componenten (3de jaar, '+L('krachten-construeren','Krachten samenstellen en ontbinden')+').','Kwadraten en vierkantswortels (wiskunde).',FO],
'warmte-gassen':['Deeltjesmodel en aggregatietoestanden (chemie).','Energievormen, E<sub>kin</sub> en de wet van behoud van energie (thema 2, '+L('energie-vermogen','Energie')+').','Druk in een gas door botsende deeltjes (thema 1, '+L('druk','Druk')+').','Recht en omgekeerd evenredig (wiskunde).',FO],
'elektriciteit':['Atoombouw: protonen, neutronen, elektronen en valentie-elektronen (chemie).','Metalen en niet-metalen (chemie).','Energie en vermogen P = E / Δt (thema 2, '+L('energie-vermogen','Energie')+').','Warmte en temperatuur (thema 3, '+L('warmte-gassen','Warmte en gassen')+').','Recht evenredig: een rechte door de oorsprong (wiskunde).',FO],
'ladingen':['Atoombouw en ionvorming: elektronen afgeven of opnemen (chemie, '+L('chemie-ionvorming','Ionvorming')+').','Stroom, spanning, geleiders en isolatoren (4de jaar, '+L('elektriciteit','Elektriciteit')+').','Machten van 10 en wetenschappelijke notatie ('+L('rekenen-fysica','Rekenen in de fysica')+').'],
'elektrostatica':['Lading, elementaire lading, geleiders en isolatoren (1.1, '+L('ladingen','Ladingen en elektrostatica')+').','Gelijke ladingen stoten af, tegengestelde ladingen trekken aan (1.1).','Aarding (1.1).'],
'krachten-op-ladingen':['Lading in coulomb, µC omzetten naar C (hoofdstuk 1, '+L('ladingen','Ladingen')+').','Kracht als vector, krachten samenstellen en ontbinden (3de jaar, '+L('krachten-construeren','Krachten samenstellen en ontbinden')+').','De stelling van Pythagoras (wiskunde).','Machten van 10 met je rekentoestel ('+L('rekenen-fysica','Rekenen in de fysica')+').',FO],
'elektrisch-veld':['Zwaarteveld en zwaartekracht (3de jaar, tab Voorkennis).','De wet van Coulomb (hoofdstuk 2, '+L('krachten-op-ladingen','Krachten op ladingen')+').','Vectoren samenstellen (3de jaar, '+L('krachten-construeren','Krachten samenstellen')+').','Spanning U in volt (4de jaar, '+L('elektriciteit','Elektriciteit')+').','Geleiders hebben vrije elektronen; in isolatoren treedt polarisatie op (hoofdstuk 1).'],
'potentiaal':['E = F / Q en in een homogeen veld E = U / d (hoofdstuk 3, '+L('elektrisch-veld','Elektrisch veld')+').','E<sub>pot</sub> = m · g · h, E<sub>kin</sub> en behoud van energie (4de jaar, '+L('energie-vermogen','Energie')+').','Arbeid W = F · Δx (4de jaar).','Spanning U in volt (4de jaar).'],
'schakelingen':['De wet van Ohm: U = R · I (4de jaar, '+L('elektriciteit','Elektriciteit')+').','Serie en parallel: hoe stroom en spanning zich verdelen (4de jaar).','Een ampèremeter en een voltmeter aansluiten (4de jaar).','Breuken optellen: 1/R₁ + 1/R₂ (wiskunde).',FO],
'elektromagnetisme':['Stroom, spanning en weerstand (4de jaar, '+L('elektriciteit','Elektriciteit')+').','Veldlijnen en veldsterkte (thema 1, '+L('elektrisch-veld','Elektrisch veld')+').','Een magneet heeft een noord- en een zuidpool (1ste graad).','Kracht als vector (3de jaar).','Energieomzetting en vermogen (4de jaar, '+L('energie-vermogen','Energie')+').'],
'kernfysica':['Atoomnummer Z, massagetal A en isotopen (chemie, '+L('chemie-atoombouw','Bouw van het atoom')+').','Gelijke ladingen stoten elkaar af (thema 1, '+L('krachten-op-ladingen','Krachten op ladingen')+').','Energie en de elektronvolt: 1 eV = 1,6 · 10⁻¹⁹ J (thema 1, '+L('potentiaal','Potentiaal')+').','Machten van 10 en halveren: ½, ¼, ⅛ … (wiskunde).'],
'rekenen-fysica-3aso':['Rekenen met kommagetallen, breuken en procenten (wiskunde).','Machten van 10: 10³ = 1000, 10⁻² = 0,01 (wiskunde).','Een onbekende berekenen uit een vergelijking (wiskunde).','Eenheden uit het dagelijks leven: m, kg, s, L.'],
'krachten-beweging-3aso':['SI-eenheden en eenheden omzetten (hoofdstuk 1, '+L('rekenen-fysica-3aso','Rekenen in de fysica')+').','Massa in kilogram (kg), kracht in newton (N) (1ste graad).','Een hoek en evenwijdige rechten tekenen met de geodriehoek (wiskunde).','Sneller, trager of even snel bewegen herkennen (dagelijks leven).'],
'krachten-3aso':['Een kracht tekenen als vector, met een schaal (hoofdstuk 2, '+L('krachten-beweging-3aso','Traagheid, resulterende kracht en beweging')+').','Traagheid en resulterende kracht (hoofdstuk 3).','Massa in kilogram (1ste graad).','Recht evenredig: een rechte door de oorsprong (wiskunde).',FO],
'snelheid-3aso':['Eenheden omzetten: km en m, h en s (thema 1, '+L('rekenen-fysica-3aso','Rekenen in de fysica')+').','Traagheid: bij F<sub>r</sub> = 0 N blijft de snelheid gelijk (thema 1, '+L('krachten-beweging-3aso','Traagheid')+').','Een grafiek aflezen (wiskunde).',FO],
}
for _k, _v in VK.items():
    DATA[_k] = dict(DATA[_k], vk=_v)


# ---------- chemie en biologie 3de jaar: de lessites hebben al een vak Voorkennis (vk=None) ----------
DATA.update({
 'chemie-stoffen': dict(vk=None, wjn=[
   ('Welke drie aggregatietoestanden bestaan er?', ['vast, vloeibaar en gas', 'warm, lauw en koud', 'zwaar, licht en leeg'], 0, 'Een stof kan vast, vloeibaar of gasvormig zijn.'),
   ('Waaruit bestaan alle stoffen?', ['uit heel kleine deeltjes', 'uit water', 'uit lucht'], 0, 'Het deeltjesmodel: alle stoffen bestaan uit heel kleine deeltjes.'),
   ('Wat draag je altijd in het labo?', ['een veiligheidsbril en een labojas', 'een pet en een sjaal', 'niets speciaals'], 0, 'De bril beschermt je ogen, de labojas je kleren en je huid.')]),
 'chemie-mengsels': dict(vk=None, wjn=[
   ('Water bevriest tot ijs. Wat voor verschijnsel is dat?', ['een fysisch verschijnsel', 'een chemisch verschijnsel'], 0, 'Er ontstaat geen nieuwe stof: ijs is nog altijd water.'),
   ('Hout verbrandt. Wat voor verschijnsel is dat?', ['een chemisch verschijnsel', 'een fysisch verschijnsel'], 0, 'Er ontstaan nieuwe stoffen, zoals as en rook.'),
   ('Wat betekent een gevarenpictogram met een vlam?', ['ontvlambaar', 'giftig', 'bijtend'], 0, 'De vlam betekent: de stof brandt makkelijk.')]),
 'chemie-scheidingstechnieken': dict(vk=None, wjn=[
   ('Zand in water is een ...', ['heterogeen mengsel (suspensie)', 'homogeen mengsel (oplossing)', 'zuivere stof'], 0, 'Je ziet de zandkorrels: het mengsel is heterogeen.'),
   ('Suiker opgelost in water is een ...', ['homogeen mengsel (oplossing)', 'suspensie', 'emulsie'], 0, 'Je ziet de suiker niet meer: het mengsel is homogeen.'),
   ('Olie en water samen geschud is een ...', ['emulsie', 'oplossing', 'schuim'], 0, 'Twee vloeistoffen die niet mengen: een emulsie.')]),
 'chemie-atoommodellen': dict(vk=None, wjn=[
   ('Met welke techniek haal je zand uit water?', ['filtreren', 'destilleren', 'indampen'], 0, 'De zandkorrels blijven in de filter, het water loopt erdoor.'),
   ('Hoe haal je het zout terug uit zout water?', ['indampen', 'filtreren', 'decanteren'], 0, 'Het water verdampt, het zout blijft achter.'),
   ('Destilleren scheidt stoffen op basis van ...', ['hun kooktemperatuur', 'hun kleur', 'hun deeltjesgrootte'], 0, 'De stof met de laagste kooktemperatuur verdampt eerst.')]),
 'chemie-atoombouw': dict(vk=None, wjn=[
   ('Wat is het symbool van natrium?', ['Na', 'N', 'S'], 0, 'Na komt van het Latijnse natrium. N is stikstof, S is zwavel.'),
   ('Welk atoommodel heeft een kern met elektronen in schillen?', ['het model van Bohr', 'het model van Dalton', 'het model van Thomson'], 0, 'Bohr plaatste de elektronen in schillen rond de kern.'),
   ('Wat is een model?', ['een vereenvoudigde voorstelling van de werkelijkheid', 'een exacte kopie van de werkelijkheid', 'een foto van een atoom'], 0, 'Een model laat het belangrijkste zien en laat details weg.')]),
 'chemie-pse': dict(vk=None, wjn=[
   ('Een atoom heeft atoomnummer 11. Hoeveel protonen heeft het?', ['11', '22', '12'], 0, 'Het atoomnummer is het aantal protonen.'),
   ('Een atoom heeft massagetal 23 en atoomnummer 11. Hoeveel neutronen heeft het?', ['12', '11', '34'], 0, 'Neutronen = massagetal − atoomnummer = 23 − 11 = 12.'),
   ('Hoe heten de elektronen op de buitenste schil?', ['valentie-elektronen', 'protonen', 'neutronen'], 0, 'Dat zijn de valentie-elektronen. Protonen en neutronen zitten in de kern.')]),
 'chemie-ionvorming': dict(vk=None, wjn=[
   ('Wat hebben elementen in dezelfde groep gemeenschappelijk?', ['hetzelfde aantal valentie-elektronen', 'hetzelfde aantal neutronen', 'dezelfde massa'], 0, 'Daarom reageren ze op dezelfde manier.'),
   ('Natrium staat in groep I. Hoeveel valentie-elektronen heeft het?', ['1', '8', '11'], 0, 'Het groepsnummer geeft het aantal valentie-elektronen.'),
   ('Waar staan de edelgassen in het PSE?', ['in groep VIII, helemaal rechts', 'in groep I, helemaal links', 'in het midden'], 0, 'Edelgassen hebben een volle buitenste schil.')]),
 'chemie-samenstelling': dict(vk=None, wjn=[
   ('Een natriumatoom geeft 1 elektron af. Welk ion ontstaat?', ['Na⁺', 'Na⁻', 'Na²⁺'], 0, 'Eén elektron minder: één positieve lading te veel.'),
   ('Een chlooratoom neemt 1 elektron op. Welk ion ontstaat?', ['Cl⁻', 'Cl⁺', 'Cl²⁻'], 0, 'Eén elektron meer: één negatieve lading te veel.'),
   ('Waarom vormen atomen ionen?', ['om een volle buitenste schil te krijgen, zoals een edelgas', 'om zwaarder te worden', 'om meer protonen te krijgen'], 0, 'Met een edelgasconfiguratie is het deeltje stabiel.')]),
 'chemie-reactie': dict(vk=None, wjn=[
   ('Wat betekent de 2 in H₂O?', ['Er zitten 2 waterstofatomen in één molecule.', 'Er zijn 2 moleculen water.', 'Water weegt 2 g.'], 0, 'Het kleine cijfer achteraan is de index: het aantal atomen in één deeltje.'),
   ('Uit welke atomen bestaat een molecule CO₂?', ['1 koolstofatoom en 2 zuurstofatomen', '2 koolstofatomen en 1 zuurstofatoom', '1 koperatoom en 2 zuurstofatomen'], 0, 'C is koolstof, O is zuurstof. Co zou kobalt zijn, Cu is koper.'),
   ('Welke binding ontstaat tussen een metaal en een niet-metaal?', ['een ionbinding', 'een atoombinding', 'een metaalbinding'], 0, 'Het metaal geeft elektronen af, het niet-metaal neemt ze op.')]),
 'biologie-klieren': dict(vk=None, wjn=[
   ('Wat doet een effector?', ['Hij voert de reactie uit.', 'Hij vangt de prikkel op.', 'Hij verwerkt de impuls.'], 0, 'De receptor vangt op, het zenuwstelsel verwerkt, de effector voert uit.'),
   ('Wat komt in het schema na de receptor?', ['de verwerking', 'de effector', 'het effect'], 0, 'Prikkel → receptor → verwerking → effector → effect.'),
   ('Welke receptoren vangen licht op?', ['fotoreceptoren', 'mechanoreceptoren', 'thermoreceptoren'], 0, 'Foto = licht. Mechano = druk of beweging, thermo = temperatuur.')]),
 'biologie-zenuwstelsel': dict(vk=None, wjn=[
   ('Hoe heet de stof die een endocriene klier in het bloed afgeeft?', ['een hormoon', 'zweet', 'speeksel'], 0, 'Endocriene klieren geven hormonen af aan het bloed.'),
   ('Hoe geeft een exocriene klier haar product af?', ['via een afvoerbuis', 'rechtstreeks in het bloed', 'via de zenuwen'], 0, 'Exo = naar buiten: via een afvoerbuis, bv. zweet naar de huid.'),
   ('Welke klier is een exocriene klier?', ['een zweetklier', 'de schildklier', 'de hypofyse'], 0, 'De schildklier en de hypofyse zijn endocriene klieren.')]),
 'biologie-prikkels': dict(vk=None,
   vkd=[('p1', ['De delen van een plantencel: celwand, celmembraan, cytoplasma, celkern, vacuole en bladgroenkorrels.', 'Cellen vormen weefsels, weefsels vormen organen.', 'Fotosynthese: met licht maakt de plant glucose en zuurstof uit koolstofdioxide en water.', 'Osmose: water gaat door een membraan naar de kant met de meeste opgeloste stoffen.']),
        ('f1', ['Je lichaamstemperatuur is ongeveer 37 °C.', 'Huidmondjes gaan open en dicht (thema 1).', 'Een grafiek lezen: wat staat er op de horizontale en op de verticale as?']),
        ('r1', ['Een prikkel is een verandering in het extern of intern milieu.', 'Het schema prikkel → receptor → verwerking → effector → effect.']),
        ('e1', ['Effectoren: spieren en klieren voeren de reactie uit.', 'Je skelet bestaat uit botten.'])],
   wjn=[('Welk deel van een plantencel zorgt voor de fotosynthese?', ['de bladgroenkorrels', 'de celkern', 'de vacuole'], 0, 'In de bladgroenkorrels zit bladgroen, dat licht opvangt.'),
        ('Wat maakt een plant bij fotosynthese?', ['glucose en zuurstof', 'koolstofdioxide en water', 'alleen water'], 0, 'Koolstofdioxide en water zijn de grondstoffen, glucose en zuurstof de producten.'),
        ('Bij osmose gaat water door een membraan naar ...', ['de kant met de meeste opgeloste stoffen', 'de kant met de minste opgeloste stoffen', 'beide kanten evenveel'], 0, 'Water gaat naar de kant waar het meest opgelost zit.')]),
})

CSS = '''<style>
.hh{max-width:1180px;margin:14px auto 0;padding:0 24px;display:grid;gap:10px}
.hh-vk{background:#EEF4FB;border-left:4px solid #64748B;border-radius:0 10px 10px 0;padding:10px 14px;font-size:14.5px;line-height:1.5}
.hh-vk b{display:block;margin-bottom:2px}.hh-vk a{color:#245A91;font-weight:600}.hh-vk ul{margin:0;padding-left:20px}
.hh-wjn{border:1px solid #c9d6e3;border-radius:10px;padding:8px 14px;background:#fff}
.hh-wjn>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:10px;font-weight:700}
.hh-wjn>summary::-webkit-details-marker{display:none}
.hh-pijl{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:#64748B;color:#fff;font-size:12px;transition:transform .2s}
.hh-wjn[open] .hh-pijl{transform:rotate(90deg)}
.hh-hint{font-weight:500;font-size:13px;opacity:.75}
.hh-v{margin:12px 0 4px;font-weight:600;font-size:14.5px}
.hh-o{display:flex;flex-wrap:wrap;gap:6px}
.hh-o button{padding:7px 11px;border:1px solid #D3DCE5;border-radius:8px;background:#fff;font:inherit;font-size:14px;cursor:pointer;text-align:left}
.hh-o button.goed{background:#E8F5EC;border-color:#1F7A4A}.hh-o button.fout{background:#FDECEC;border-color:#c0392b}
.hh-u{font-size:14px;line-height:1.5;margin-top:6px}.hh-u b.j{color:#1F7A4A}.hh-u b.n{color:#b42318}
.hh-vs{background:#F5F3FF;border-left:4px solid #7C3AED;border-radius:0 10px 10px 0;padding:10px 14px;margin:10px 0;font-size:14.5px;line-height:1.5}
.hh-vs .kop{display:block;font-size:11.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#6D28D9;margin-bottom:2px}
.hh-vs .hh-o{margin-top:6px}
.hh-vs .toon{margin-top:8px;padding:6px 10px;border-radius:8px;border:1px solid #7C3AED;background:#fff;color:#6D28D9;font:inherit;font-weight:600;cursor:pointer}
body.bord .hh{display:none}
@media print{.hh-wjn,.hh-vs{display:none}}
</style>'''

JS = r'''<script>
(function(){
  const D=JSON.parse(document.getElementById('hh-data').textContent);
  function knoppen(opts){ const v=opts.map((o,j)=>j); for(let i=v.length-1;i>0;i--){ const r=Math.floor(Math.random()*(i+1)); [v[i],v[r]]=[v[r],v[i]]; }
    return v.map((j,p)=>'<button type="button" data-j="'+j+'">'+'ABC'[p]+'. '+opts[j]+'</button>').join(''); }
  function vraagHTML(q,i,pre){ return '<p class="hh-v">'+q[0]+'</p><div class="hh-o" data-k="'+pre+i+'">'+knoppen(q[1])+'</div><div class="hh-u"></div>'; }
  const blok=document.createElement('section'); blok.className='hh';
  let h='';
  if(D.vk) h+='<div class="hh-vk"><b>Kort opgefrist: dit moet je al kennen</b><ul>'+D.vk.map(x=>'<li>'+x+'</li>').join('')+'</ul></div>';
  if(D.wjn&&D.wjn.length) h+='<details class="hh-wjn"><summary><span class="hh-pijl">▶</span>Weet je nog? <span class="hh-hint">'+D.wjn.length+' korte vragen over vorige lessen</span></summary>'+D.wjn.map((q,i)=>vraagHTML(q,i,'w')).join('')+'</details>';
  blok.innerHTML=h;
  const ld3=document.getElementById('ld3'), vkVak=!D.vk&&document.querySelector('#voorkennis,[data-vak="vk"]');
  const anker=vkVak||document.querySelector('.ldnw-wrap')||(ld3&&ld3.parentElement)||document.querySelector('header');
  if(vkVak) blok.setAttribute('style','max-width:none;margin:0 0 16px;padding:0;display:grid;gap:10px');
  else if(anker&&anker.getAttribute('style')) blok.setAttribute('style',anker.getAttribute('style')+';display:grid;gap:10px');
  (D.vkd||[]).forEach(([id,items])=>{ const sec=document.getElementById(id); if(!sec) return; const d=document.createElement('div'); d.className='hh-vk'; d.style.margin='0 0 12px';
    d.innerHTML='<b>Kort opgefrist: dit moet je al kennen</b><ul>'+items.map(x=>'<li>'+x+'</li>').join('')+'</ul>'; const kop=sec.querySelector('.scene-head'); (kop||sec.firstElementChild).insertAdjacentElement('afterend',d); });
  if(h&&anker) anker.insertAdjacentElement('afterend',blok);
  blok.addEventListener('click',e=>{ const b=e.target.closest('.hh-o button'); if(!b) return; const box=b.parentNode; if(box.dataset.klaar) return; box.dataset.klaar=1;
    const q=D.wjn[+box.dataset.k.slice(1)], ok=+b.dataset.j===q[2];
    [...box.children].forEach(x=>{ if(+x.dataset.j===q[2]) x.classList.add('goed'); else if(x===b) x.classList.add('fout'); });
    box.nextElementSibling.innerHTML=(ok?'<b class="j">Juist!</b> ':'<b class="n">Niet juist.</b> ')+q[3]; });
  (D.vs||[]).forEach(v=>{
    const kop=[...document.querySelectorAll('h2,h3,h4')].find(x=>x.textContent.trim().startsWith(v[0])); if(!kop) return;
    const d=document.createElement('div'); d.className='hh-vs';
    d.innerHTML='<span class="kop">Voorspel eerst</span>'+v[1]+'<div class="hh-o">'+knoppen(v[2])+'</div><div class="hh-u"></div>';
    kop.insertAdjacentElement('afterend',d);
    const box=d.querySelector('.hh-o'), u=d.querySelector('.hh-u');
    box.addEventListener('click',e=>{ const b=e.target.closest('button'); if(!b||box.dataset.klaar) return; box.dataset.klaar=1; b.classList.add('gekozen'); b.style.borderColor='#7C3AED'; b.style.background='#EDE9FE';
      u.innerHTML='Je koos <b>'+b.textContent.charAt(0)+'</b>. Probeer het nu uit hieronder. Klopte je voorspelling? <button type="button" class="toon">Toon de uitleg</button>';
      u.querySelector('.toon').onclick=()=>{ [...box.children].forEach(x=>{ if(+x.dataset.j===v[3]) x.classList.add('goed'); else if(x===b) x.classList.add('fout'); });
        u.innerHTML=(+b.dataset.j===v[3]?'<b class="j">Juist voorspeld!</b> ':'<b class="n">Niet wat je dacht.</b> ')+v[4]; }; });
  });
})();
</script>'''



# ---------- 'Weet je nog?' (december 2026): vervangt de vroegere vragen hierboven ----------
# Per tool drie vragen, met een bedoeling:
#   1. haalbaar: de meeste leerlingen kennen het (succeservaring, maar geen weggever);
#   2. moeilijker en nodig voor de nieuwe leerstof: vaak een typische fout of een omzetting;
#   3. "Uit een ander hoofdstuk": gespreide herhaling van iets wat verder terug ligt.
# Zo voelen leerlingen dat ze iets kennen, zonder een vals gevoel van beheersing.
A = 'Uit een ander hoofdstuk: '
WJN = {
 'optica': [
  ('Hoeveel graden is een rechte hoek?', ['90°', '180°', '45°'], 0, 'Een rechte hoek is 90°. De normaal staat onder 90° op het oppervlak.'),
  ('Een lichtstraal maakt een hoek van 35° met een spiegel. Hoe groot is de hoek met de loodlijn op de spiegel?', ['55°', '35°', '145°'], 0, '90° − 35° = 55°. In de optica meet je hoeken altijd vanaf de normaal, niet vanaf de spiegel.'),
  ('Je ziet een boek op tafel. Hoe komt het licht in je oog?', ['Het boek weerkaatst licht van een lichtbron naar je oog.', 'Je ogen zenden licht uit naar het boek.', 'Het boek geeft zelf licht.'], 0, 'Je ziet een voorwerp doordat er licht van dat voorwerp in je oog komt. Je ogen zenden geen licht uit.')],
 'rekenen-fysica': [
  ('Hoeveel m is 15 cm?', ['0,15 m', '1,5 m', '150 m'], 0, '1 m = 100 cm, dus deel door 100: 0,15 m.'),
  ('Hoeveel is 3,0 · 10⁸ : 10³?', ['3,0 · 10⁵', '3,0 · 10¹¹', '0,3 · 10⁸'], 0, 'Bij delen trek je de exponenten af: 10⁸ : 10³ = 10⁵.'),
  (A + 'een lichtstraal valt onder 30° met de normaal op een spiegel. Hoe groot is de terugkaatsingshoek?', ['30°', '60°', '90°'], 0, 'Hoek van inval = hoek van terugkaatsing, allebei gemeten vanaf de normaal.')],
 'rekenen-fysica-3aso': [
  ('Hoeveel m is 15 cm?', ['0,15 m', '1,5 m', '150 m'], 0, '1 m = 100 cm, dus deel door 100: 0,15 m.'),
  ('Hoeveel is 3,0 · 10⁸ : 10³?', ['3,0 · 10⁵', '3,0 · 10¹¹', '0,3 · 10⁸'], 0, 'Bij delen trek je de exponenten af: 10⁸ : 10³ = 10⁵.'),
  ('Wiskunde: los op: 4 · x = 20.', ['x = 5', 'x = 16', 'x = 80'], 0, 'Deel beide kanten door 4. Zo vorm je straks ook formules om.')],
 'krachten-construeren': [
  ('Schaal: 1 cm ≙ 20 N. Hoe lang teken je een kracht van 70 N?', ['3,5 cm', '7 cm', '1,4 cm'], 0, '70 : 20 = 3,5 cm.'),
  ('Twee krachten van 30 N en 40 N werken op hetzelfde punt, in tegengestelde zin. Hoe groot is de resulterende kracht?', ['10 N', '70 N', '50 N'], 0, 'Op één lijn in tegengestelde zin trek je af: 40 − 30 = 10 N. 50 N geldt alleen als ze loodrecht op elkaar staan.'),
  (A + 'hoeveel m is 0,045 km?', ['45 m', '4,5 m', '450 m'], 0, '1 km = 1000 m, dus maal 1000: 45 m.')],
 'krachten-beweging': [
  ('Twee krachten van 3 N en 4 N staan loodrecht op elkaar. Hoe groot is de resulterende kracht?', ['5 N', '7 N', '1 N'], 0, 'Loodrecht: stelling van Pythagoras. √(3² + 4²) = 5 N.'),
  ('Een kracht van 60 N wijst schuin omhoog, onder 30° met de horizontale. Welke component is het grootst?', ['de horizontale', 'de verticale', 'ze zijn even groot'], 0, 'De kracht ligt dichter bij de horizontale, dus de horizontale component is het grootst (52 N tegen 30 N).'),
  (A + 'waarom lijkt een rietje in een glas water geknakt?', ['Licht breekt als het van water naar lucht gaat.', 'Het water duwt het rietje krom.', 'Licht weerkaatst op het water.'], 0, 'Licht breekt aan het scheidingsoppervlak. Je ogen volgen de stralen terug in een rechte lijn.')],
 'krachten-beweging-3aso': [
  ('Hoeveel kg is 350 g?', ['0,35 kg', '3,5 kg', '35 kg'], 0, '1 kg = 1000 g, dus deel door 1000.'),
  ('Op een kaart is 1 cm ≙ 50 m. Hoe lang is een weg van 4,5 cm op de kaart?', ['225 m', '45 m', '90 m'], 0, '4,5 · 50 = 225 m. Met een schaal teken je straks ook krachten.'),
  ('Een astronaut gaat naar de maan. Wat blijft gelijk?', ['zijn massa', 'zijn gewicht', 'zijn massa en zijn gewicht'], 0, 'Massa is de hoeveelheid stof: die blijft gelijk. De zwaartekracht op de maan is kleiner.')],
 'krachten': [
  ('Hoeveel N is 2,5 kN?', ['2500 N', '250 N', '25 N'], 0, 'k = kilo = 1000.'),
  ('Een tram rijdt aan constante snelheid rechtdoor. Wat weet je over de krachten op de tram?', ['De resulterende kracht is 0 N.', 'De trekkracht is groter dan de wrijving.', 'Er werkt geen enkele kracht.'], 0, 'Constante snelheid = geen verandering van beweging, dus F<sub>r</sub> = 0 N. Trekkracht en wrijving zijn even groot.'),
  (A + 'een voorwerp staat tussen F en 2F voor een bolle lens. Wat voor beeld krijg je?', ['vergroot en omgekeerd', 'verkleind en omgekeerd', 'vergroot en rechtop'], 0, 'Tussen F en 2F: een reëel beeld voorbij 2F, vergroot en omgekeerd (zoals een beamer).')],
 'krachten-3aso': [
  ('Op een doos werken 20 N naar links en 35 N naar rechts. Hoe groot is de resulterende kracht?', ['15 N naar rechts', '55 N naar rechts', '15 N naar links'], 0, 'Tegengestelde zin: aftrekken. De grootste kracht bepaalt de zin.'),
  ('Een auto rijdt rechtdoor aan constante snelheid. Hoe groot is de resulterende kracht?', ['0 N', 'groter dan 0 N, in de rijzin', 'dat hangt af van de snelheid'], 0, 'Traagheid: bij constante snelheid is F<sub>r</sub> = 0 N. Je hebt geen resulterende kracht nodig om te blijven bewegen.'),
  (A + 'hoe schrijf je 0,004 in wetenschappelijke notatie?', ['4 · 10⁻³', '4 · 10³', '0,4 · 10⁻²'], 0, 'Eén cijfer voor de komma. De komma schuift 3 plaatsen naar rechts: 10⁻³.')],
 'snelheid-afgelegde-weg': [
  ('Een bal rolt zonder wrijving over een vlakke vloer. Wat doet zijn snelheid?', ['Die blijft gelijk.', 'Die daalt tot 0.', 'Die stijgt.'], 0, 'Geen resulterende kracht, dus geen verandering van snelheid: een eenparige beweging.'),
  ('Hoeveel m/s is 36 km/h?', ['10 m/s', '36 m/s', '129,6 m/s'], 0, 'Van km/h naar m/s deel je door 3,6.'),
  (A + 'een veer met k = 200 N/m rekt 5 cm uit. Hoe groot is de veerkracht?', ['10 N', '1000 N', '40 N'], 0, 'Eerst omzetten: 5 cm = 0,05 m. F = 200 · 0,05 = 10 N.')],
 'snelheid-3aso': [
  ('Hoeveel s is 2,5 min?', ['150 s', '25 s', '250 s'], 0, '1 min = 60 s, dus 2,5 · 60 = 150 s.'),
  ('Een bal rolt zonder wrijving over een vlakke vloer. Wat doet zijn snelheid?', ['Die blijft gelijk.', 'Die daalt tot 0.', 'Die stijgt.'], 0, 'Geen resulterende kracht, dus geen verandering van snelheid: een eenparige beweging.'),
  (A + 'een veer rekt 2 cm uit bij 4 N. Hoeveel rekt ze uit bij 10 N?', ['5 cm', '8 cm', '20 cm'], 0, 'Per 2 N rekt ze 1 cm uit. 10 N geeft 5 cm: recht evenredig.')],
 'druk': [
  ('Een rugzak heeft een massa van 8,0 kg. Hoe groot is de zwaartekracht? (g = 9,81 N/kg)', ['78 N', '8,0 N', '0,82 N'], 0, 'F<sub>z</sub> = m · g = 8,0 · 9,81 = 78 N.'),
  ('Hoeveel m² is 25 cm²?', ['0,0025 m²', '0,25 m²', '0,025 m²'], 0, '1 m² = 10 000 cm² (100 · 100). 25 : 10 000 = 0,0025 m². Een typische fout bij druk!'),
  (A + 'een fietser legt 300 m af in 1 min. Hoe groot is zijn snelheid?', ['5 m/s', '300 m/s', '18 m/s'], 0, 'Eerst 1 min = 60 s. v = 300 : 60 = 5 m/s (dat is 18 km/h).')],
 'energie-vermogen': [
  ('Je tilt een doos van 5,0 kg op aan constante snelheid. Hoe groot is de kracht die je uitoefent? (g = 9,81 N/kg)', ['49 N', '5,0 N', '98 N'], 0, 'Constante snelheid: je kracht is even groot als de zwaartekracht, 5,0 · 9,81 = 49 N.'),
  ('Een ijzeren en een houten blok hebben hetzelfde volume en zijn helemaal onder water. Op welk blok werkt de grootste archimedeskracht?', ['even groot', 'op het ijzeren blok', 'op het houten blok'], 0, 'De archimedeskracht hangt af van het verplaatste volume vloeistof, niet van het materiaal.'),
  (A + 'een auto rijdt 90 km/h. Hoeveel m legt hij af in 10 s?', ['250 m', '900 m', '25 m'], 0, '90 km/h = 25 m/s. Δx = 25 · 10 = 250 m.')],
 'warmte-gassen': [
  ('Een lamp krijgt 60 J en geeft 6 J licht. Hoe groot is het rendement?', ['10 %', '90 %', '54 %'], 0, 'η = nuttig / toegevoerd = 6 / 60 = 0,10 = 10 %.'),
  ('Een bal van 0,50 kg valt van 2,0 m hoog. Hoeveel gravitationele energie wordt omgezet? (g = 9,81 N/kg)', ['9,8 J', '1,0 J', '98 J'], 0, 'E<sub>g</sub> = m · g · h = 0,50 · 9,81 · 2,0 = 9,8 J.'),
  (A + 'hoe groot is de druk van het water op 2,0 m diepte? (ρ = 1000 kg/m³, g = 9,81 N/kg)', ['19 620 Pa', '2000 Pa', '19,6 Pa'], 0, 'p = ρ · g · h = 1000 · 9,81 · 2,0 = 19 620 Pa.')],
 'elektriciteit': [
  ('Hoe verschilt een Na⁺-ion van een natriumatoom?', ['Het ion heeft één elektron minder.', 'Het ion heeft één proton meer.', 'Het ion heeft één neutron minder.'], 0, 'Bij ionvorming veranderen alleen de elektronen. Ook bij elektrische lading draait alles om elektronen.'),
  ('Een waterkoker van 2000 W staat 3,0 min aan. Hoeveel energie zet hij om?', ['360 000 J', '6000 J', '667 J'], 0, 'Eerst 3,0 min = 180 s. E = P · Δt = 2000 · 180 = 360 000 J.'),
  (A + 'waarom stijgt de temperatuur niet terwijl ijs smelt?', ['De warmte maakt de deeltjes los van elkaar.', 'Het ijs neemt geen warmte op.', 'De warmte gaat verloren naar de lucht.'], 0, 'Tijdens het smelten gaat de warmte naar het losmaken van de deeltjes (latente warmte).')],
 'ladingen': [
  ('In welke eenheid meet je lading?', ['coulomb (C)', 'ampère (A)', 'volt (V)'], 0, 'Lading meet je in coulomb. Ampère is de eenheid van stroomsterkte.'),
  ('Een metalen bol is positief geladen. Wat is er gebeurd?', ['Hij heeft elektronen verloren.', 'Hij heeft protonen gekregen.', 'Hij heeft elektronen gekregen.'], 0, 'Protonen zitten vast in de kernen. Alleen elektronen verplaatsen: een tekort aan elektronen geeft een positieve lading.'),
  (A + 'een gas wordt in een gesloten fles opgewarmd. Wat gebeurt er met de druk?', ['Die stijgt.', 'Die daalt.', 'Die blijft gelijk.'], 0, 'De deeltjes bewegen sneller en botsen vaker en harder tegen de wand.')],
 'elektrostatica': [
  ('Waarom kunnen elektronen in een metaal bewegen, maar in plastic niet?', ['Een metaal heeft vrije elektronen.', 'In plastic zitten geen elektronen.', 'Plastic heeft vrije protonen.'], 0, 'In een geleider zijn de buitenste elektronen vrij. In een isolator zitten ze vast.'),
  ('Een geladen geleider raakt de aarde. Wat gebeurt er?', ['Elektronen stromen van of naar de aarde tot de geleider neutraal is.', 'Protonen stromen naar de aarde.', 'Er gebeurt niets, want de aarde is neutraal.'], 0, 'De aarde is zo groot dat ze elektronen kan opnemen of afgeven zonder zelf merkbaar geladen te worden.'),
  (A + 'een lamp van 60 W brandt 2,0 h. Hoeveel energie is dat in kWh?', ['0,12 kWh', '120 kWh', '30 kWh'], 0, 'E = P · Δt = 0,060 kW · 2,0 h = 0,12 kWh.')],
 'krachten-op-ladingen': [
  ('Hoeveel C is 3,2 nC?', ['3,2 · 10⁻⁹ C', '3,2 · 10⁻⁶ C', '3,2 · 10⁻³ C'], 0, 'n = nano = 10⁻⁹. µ = 10⁻⁶, m = 10⁻³.'),
  ('Een kracht van 10 N maakt een hoek van 30° met de x-as. Hoe groot is de x-component?', ['8,7 N', '5,0 N', '10 N'], 0, 'F<sub>x</sub> = F · cos 30° = 8,7 N. Bij twee of drie ladingen ontbind je zo de krachten.'),
  (A + 'twee krachten van 3,0 N en 4,0 N staan loodrecht op elkaar. Hoe groot is de resulterende kracht?', ['5,0 N', '7,0 N', '1,0 N'], 0, 'Pythagoras: √(3,0² + 4,0²) = 5,0 N.')],
 'elektrisch-veld': [
  ('Twee negatieve ladingen liggen dicht bij elkaar. Wat doen ze?', ['Ze stoten elkaar af.', 'Ze trekken elkaar aan.', 'Ze oefenen geen kracht uit.'], 0, 'Gelijke ladingen stoten elkaar af.'),
  ('De afstand tussen twee ladingen wordt drie keer zo groot. Wat gebeurt er met de coulombkracht?', ['Ze wordt 9 keer zo klein.', 'Ze wordt 3 keer zo klein.', 'Ze wordt 9 keer zo groot.'], 0, 'F is omgekeerd evenredig met r²: 3² = 9 keer kleiner. Het veld van een puntlading gedraagt zich net zo.'),
  (A + 'een astronaut zweeft in een ruimtestation op 400 km hoogte. Hoe groot is de zwaartekracht op hem?', ['bijna even groot als op aarde', '0 N', 'veel groter dan op aarde'], 0, 'Op 400 km is g nog ongeveer 8,7 N/kg. Hij zweeft omdat hij samen met het station valt.')],
 'potentiaal': [
  ('In een homogeen veld van 2000 N/C ligt een lading van 3,0 µC. Hoe groot is de elektrische kracht?', ['6,0 · 10⁻³ N', '6,0 · 10³ N', '667 N'], 0, 'F = Q · E = 3,0 · 10⁻⁶ · 2000 = 6,0 · 10⁻³ N.'),
  ('Een kracht van 5,0 N verplaatst een voorwerp 2,0 m loodrecht op de kracht. Hoe groot is de arbeid?', ['0 J', '10 J', '2,5 J'], 0, 'Een kracht loodrecht op de verplaatsing levert geen arbeid. Daarom is de potentiaal gelijk langs een equipotentiaalvlak.'),
  (A + 'een steen van 2,0 kg ligt 3,0 m hoog. Hoeveel gravitationele energie heeft hij? (g = 9,81 N/kg)', ['59 J', '6,0 J', '0,67 J'], 0, 'E<sub>g</sub> = m · g · h = 59 J. De elektrische potentiële energie werkt op dezelfde manier.')],
 'schakelingen': [
  ('Over een weerstand van 40 Ω staat 12 V. Hoe groot is de stroomsterkte?', ['0,30 A', '480 A', '3,3 A'], 0, 'I = U / R = 12 / 40 = 0,30 A.'),
  ('Twee lampjes staan in serie op 9,0 V. Over het eerste staat 6,0 V. Hoeveel staat er over het tweede?', ['3,0 V', '9,0 V', '6,0 V'], 0, 'In serie verdeelt de spanning zich: 9,0 − 6,0 = 3,0 V.'),
  (A + 'tussen twee punten staat 5,0 V. Hoeveel energie krijgt een lading van 2,0 C?', ['10 J', '2,5 J', '0,40 J'], 0, 'E = Q · U = 2,0 · 5,0 = 10 J. Spanning is energie per coulomb.')],
 'elektromagnetisme': [
  ('Waar is een veld het sterkst?', ['waar de veldlijnen dicht bij elkaar liggen', 'waar de veldlijnen ver uit elkaar liggen', 'overal even sterk'], 0, 'Dichte veldlijnen = sterk veld. Dat geldt ook voor magnetische velden.'),
  ('Elektronen bewegen in een draad naar rechts. In welke zin loopt de stroom?', ['naar links', 'naar rechts', 'er loopt geen stroom'], 0, 'De afgesproken stroomzin is die van positieve lading: tegengesteld aan de elektronen. Gebruik die bij de rechterhandregel.'),
  (A + 'twee weerstanden van 6 Ω staan parallel. Hoe groot is de substitutieweerstand?', ['3 Ω', '12 Ω', '6 Ω'], 0, '1/R = 1/6 + 1/6 = 2/6, dus R = 3 Ω. Parallel wordt de weerstand kleiner.')],
 'kernfysica': [
  ('C-12 en C-14 zijn isotopen. Wat is het verschil?', ['C-14 heeft 2 neutronen meer.', 'C-14 heeft 2 protonen meer.', 'C-14 heeft 2 elektronen meer.'], 0, 'Isotopen: zelfde aantal protonen, ander aantal neutronen.'),
  ('Een elektron doorloopt een spanning van 100 V. Hoeveel energie krijgt het?', ['1,6 · 10⁻¹⁷ J', '100 J', '1,6 · 10⁻²¹ J'], 0, 'E = Q · U = 1,60 · 10⁻¹⁹ · 100 = 1,6 · 10⁻¹⁷ J = 100 eV.'),
  (A + 'twee protonen in een kern liggen maar 2 · 10⁻¹⁵ m uit elkaar. Wat weet je over de coulombkracht tussen hen?', ['Ze is heel groot en afstotend.', 'Ze is heel klein, want protonen zijn klein.', 'Ze is aantrekkend.'], 0, 'Bij zo een kleine r is de afstoting enorm. Er is dus een nog sterkere kracht nodig om de kern bij elkaar te houden.')],
 # ---- chemie
 'chemie-stoffen': [
  ('Welke drie aggregatietoestanden bestaan er?', ['vast, vloeibaar en gas', 'vast, zacht en hard', 'ijs, water en lucht'], 0, 'Een stof is vast, vloeibaar of gasvormig.'),
  ('Water verdampt. Wat gebeurt er met de waterdeeltjes zelf?', ['Ze blijven dezelfde deeltjes, maar liggen verder uit elkaar.', 'Ze worden groter.', 'Ze veranderen in luchtdeeltjes.'], 0, 'Bij verdampen verandert alleen de afstand en de beweging van de deeltjes, niet de deeltjes zelf.'),
  ('Wiskunde: hoeveel mL is 0,25 L?', ['250 mL', '25 mL', '2,5 mL'], 0, '1 L = 1000 mL. In het labo meet je vaak in mL.')],
 'chemie-mengsels': [
  ('Hout verbrandt. Wat voor verschijnsel is dat?', ['een chemisch verschijnsel', 'een fysisch verschijnsel', 'een mengsel'], 0, 'Er ontstaan nieuwe stoffen: as, rook en gassen.'),
  ('Suiker lost op in thee. Is dat een chemisch verschijnsel?', ['Nee, de suiker is er nog: een fysisch verschijnsel.', 'Ja, want de suiker verdwijnt.', 'Ja, want er ontstaat een nieuwe stof.'], 0, 'De suiker is niet verdwenen: je proeft ze nog. Er ontstaat geen nieuwe stof.'),
  (A + 'waarom ruik je in het labo nooit rechtstreeks aan een stof?', ['De damp kan giftig of bijtend zijn.', 'Je kan de stof zo vervuilen.', 'Dat is alleen bij vaste stoffen gevaarlijk.'], 0, 'Waaier de geur met je hand naar je neus. Zo adem je maar een klein beetje in.')],
 'chemie-scheidingstechnieken': [
  ('Zand in water is een ...', ['heterogeen mengsel (suspensie)', 'homogeen mengsel (oplossing)', 'zuivere stof'], 0, 'Je ziet de zandkorrels: het is heterogeen.'),
  ('Zout water is helder. Is het een zuivere stof?', ['Nee, het is een homogeen mengsel.', 'Ja, want je ziet maar één fase.', 'Ja, want water is een zuivere stof.'], 0, 'Helder betekent niet zuiver. Er zitten twee stoffen in: water en zout.'),
  (A + 'hoe herken je een chemisch verschijnsel?', ['Er ontstaan nieuwe stoffen.', 'De stof verandert van aggregatietoestand.', 'De stof wordt warm.'], 0, 'Smelten of verdampen is fysisch. Alleen bij nieuwe stoffen is het chemisch.')],
 'chemie-atoommodellen': [
  ('Hoe haal je het zout terug uit zout water?', ['indampen', 'filtreren', 'decanteren'], 0, 'Bij indampen verdampt het water en blijft het zout achter.'),
  ('Je wil alcohol en water scheiden. Welke techniek gebruik je?', ['destilleren', 'filtreren', 'decanteren'], 0, 'Alcohol en water mengen volledig. Ze verschillen wel in kooktemperatuur.'),
  (A + 'is lucht een zuivere stof of een mengsel?', ['een homogeen mengsel', 'een zuivere stof', 'een heterogeen mengsel'], 0, 'Lucht bestaat uit stikstofgas, zuurstofgas en andere gassen, overal goed gemengd.')],
 'chemie-atoombouw': [
  ('Wat is het symbool van natrium?', ['Na', 'N', 'So'], 0, 'Natrium komt van het Latijnse natrium: Na.'),
  ('Waarom paste Rutherford het atoommodel aan?', ['Bijna alle alfadeeltjes gingen door goudfolie, maar enkele botsten terug: er is een kleine, zware kern.', 'Hij zag elektronen in schillen.', 'Atomen bleken uit quarks te bestaan.'], 0, 'Een model wordt aangepast als een proef iets toont wat het oude model niet verklaart.'),
  (A + 'met welke techniek scheid je de kleurstoffen in inkt?', ['chromatografie', 'filtreren', 'indampen'], 0, 'De kleurstoffen bewegen verschillend snel mee met het loopmiddel.')],
 'chemie-pse': [
  ('Een atoom heeft atoomnummer 11. Hoeveel protonen heeft het?', ['11', '23', '12'], 0, 'Atoomnummer = aantal protonen.'),
  ('Hoeveel valentie-elektronen heeft zwavel (atoomnummer 16)?', ['6', '8', '2'], 0, 'Verdeling over de schillen: 2, 8, 6. De buitenste schil heeft 6 elektronen.'),
  (A + 'is een zuivere stof altijd een element?', ['Nee, water is een zuivere stof maar geen element.', 'Ja, altijd.', 'Nee, een element is altijd een mengsel.'], 0, 'Een zuivere stof kan enkelvoudig (één soort atomen) of samengesteld zijn.')],
 'chemie-ionvorming': [
  ('Natrium staat in groep I. Hoeveel valentie-elektronen heeft het?', ['1', '11', '8'], 0, 'Het groepsnummer (I tot VIII) geeft het aantal valentie-elektronen.'),
  ('Hoeveel valentie-elektronen heeft magnesium (atoomnummer 12)?', ['2', '12', '8'], 0, 'Verdeling: 2, 8, 2. Met 2 valentie-elektronen staat magnesium in groep II.'),
  (A + 'een atoom heeft 20 protonen en 20 neutronen. Wat is het massagetal?', ['40', '20', '60'], 0, 'Massagetal = protonen + neutronen.')],
 'chemie-samenstelling': [
  ('Een natriumatoom geeft 1 elektron af. Welk ion ontstaat?', ['Na⁺', 'Na⁻', 'Na²⁺'], 0, 'Eén elektron (−) minder: het ion is positief.'),
  ('Welk ion vormt magnesium?', ['Mg²⁺', 'Mg²⁻', 'Mg⁺'], 0, 'Magnesium heeft 2 valentie-elektronen en geeft ze allebei af.'),
  (A + 'hoe scheid je ijzervijlsel en zand?', ['met een magneet', 'door te filtreren', 'door te destilleren'], 0, 'IJzer is magnetisch, zand niet.')],
 'chemie-reactie': [
  ('Wat betekent de 2 in H₂O?', ['Er zitten 2 waterstofatomen in één molecule.', 'Er zijn 2 moleculen water.', 'Er zitten 2 zuurstofatomen in één molecule.'], 0, 'De index hoort bij het atoom ervoor.'),
  ('Hoeveel atomen zitten er in 2 CO₂?', ['6', '3', '4'], 0, 'Eén CO₂ heeft 3 atomen. De 2 vooraan (coëfficiënt) geeft 2 moleculen: 6 atomen.'),
  (A + 'wat is het verschil tussen een atoom en een ion?', ['Een ion heeft meer of minder elektronen dan protonen.', 'Een ion heeft meer protonen.', 'Een ion heeft geen kern.'], 0, 'Een ion is een atoom dat elektronen heeft afgegeven of opgenomen.')],
 # ---- biologie
 'biologie-prikkels': [
  ('Wat maakt een plant bij fotosynthese?', ['glucose en zuurstofgas', 'water en koolstofdioxide', 'alleen zuurstofgas'], 0, 'Met licht maakt een plant uit water en koolstofdioxide glucose en zuurstofgas.'),
  ('Een plantencel komt in zout water. Wat gebeurt er?', ['De cel verliest water en krimpt.', 'De cel neemt water op en zwelt.', 'Er gebeurt niets.'], 0, 'Osmose: water gaat naar de kant met de meeste opgeloste stoffen, hier naar buiten.'),
  ('Uit een ander vak (fysica): waarom zie je een blad groen?', ['Het blad weerkaatst vooral groen licht.', 'Het blad zendt zelf groen licht uit.', 'Het blad neemt alleen groen licht op.'], 0, 'Bladgroen neemt rood en blauw licht op voor de fotosynthese. Groen wordt weerkaatst.')],
 'biologie-klieren': [
  ('Welke receptoren vangen licht op?', ['fotoreceptoren', 'thermoreceptoren', 'mechanoreceptoren'], 0, 'Foto = licht.'),
  ('Je trekt je hand weg van een hete pan. Wat is hier de effector?', ['de armspier', 'de huid', 'de hersenen'], 0, 'De effector voert de reactie uit: de spier trekt je arm weg. De huid bevat de receptoren.'),
  (A + 'wat doet de lens in je oog als je naar iets dichtbij kijkt?', ['Ze wordt boller.', 'Ze wordt platter.', 'Ze verandert niet.'], 0, 'Een bollere lens breekt het licht sterker, zodat het beeld scherp op het netvlies valt.')],
 'biologie-zenuwstelsel': [
  ('Hoe heet de stof die een endocriene klier in het bloed afgeeft?', ['een hormoon', 'een enzym', 'zweet'], 0, 'Endocriene klieren geven hormonen af in het bloed.'),
  ('Waarom komt adrenaline overal in je lichaam terecht?', ['Ze wordt in het bloed afgegeven.', 'Ze gaat via de zenuwen.', 'Alle cellen maken adrenaline.'], 0, 'Het bloed brengt het hormoon overal. Alleen cellen met de juiste receptor reageren.'),
  (A + 'wat is negatieve feedback?', ['De reactie werkt de verandering tegen.', 'De reactie versterkt de verandering.', 'Er volgt geen reactie.'], 0, 'Zo blijft bv. je lichaamstemperatuur rond 37 °C.')],
}
for _k, _w in WJN.items():
    if _k in DATA: DATA[_k] = dict(DATA[_k], wjn=_w)

def blok(naam):
    d = DATA[naam]
    data = {'vk': d.get('vk'), 'wjn': [list(q) for q in d.get('wjn', [])], 'vs': [list(v) for v in d.get('vs', [])], 'vkd': [list(x) for x in d.get('vkd', [])]}
    return (BEGIN + '\n' + CSS + '\n<script type="application/json" id="hh-data">' +
            json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + '</script>\n' + JS + '\n' + EINDE + '\n')


def toepassen(s, naam):
    s = re.sub(re.escape(BEGIN) + r'.*?' + re.escape(EINDE) + r'\n?', '', s, flags=re.S)
    if naam not in DATA:
        return s
    i = s.rfind('</body>')
    return s[:i] + blok(naam) + s[i:]


if __name__ == '__main__':
    n = 0
    for naam in DATA:
        f = ROOT / (naam + '.html')
        s = f.read_text(encoding='utf-8'); t = toepassen(s, naam)
        if t != s:
            f.write_text(t, encoding='utf-8'); n += 1
    print('herhaling in', n, 'bestanden')
