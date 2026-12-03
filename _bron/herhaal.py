#!/usr/bin/env python3
"""Voorkennis, 'Weet je nog?' (herhaling) en 'Voorspel eerst' in de fysicatools.

    python3 _bron/herhaal.py        (vanuit de map van de repo; veilig om opnieuw te draaien)

Draai dit NA _bron/aso/bouw_3aso.py en _bron/ev/potentiaal.py: die maken bestanden opnieuw.

Per tool (DATA):
  vk   lijst met voorkennis (HTML), of None als de tool al een vak Voorkennis heeft
  wjn  drie korte vragen over vorige lessen: (vraag, [opties], index juist, uitleg)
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
  if(D.vk) h+='<div class="hh-vk"><b>Voorkennis: dit moet je al kennen</b><ul>'+D.vk.map(x=>'<li>'+x+'</li>').join('')+'</ul></div>';
  if(D.wjn&&D.wjn.length) h+='<details class="hh-wjn"><summary><span class="hh-pijl">▶</span>Weet je nog? <span class="hh-hint">'+D.wjn.length+' korte vragen over vorige lessen</span></summary>'+D.wjn.map((q,i)=>vraagHTML(q,i,'w')).join('')+'</details>';
  blok.innerHTML=h;
  const ld3=document.getElementById('ld3'), vkVak=!D.vk&&document.querySelector('#voorkennis,[data-vak="vk"]');
  const anker=vkVak||document.querySelector('.ldnw-wrap')||(ld3&&ld3.parentElement)||document.querySelector('header');
  if(vkVak) blok.setAttribute('style','max-width:none;margin:0 0 16px;padding:0;display:grid;gap:10px');
  else if(anker&&anker.getAttribute('style')) blok.setAttribute('style',anker.getAttribute('style')+';display:grid;gap:10px');
  (D.vkd||[]).forEach(([id,items])=>{ const sec=document.getElementById(id); if(!sec) return; const d=document.createElement('div'); d.className='hh-vk'; d.style.margin='0 0 12px';
    d.innerHTML='<b>Voorkennis: dit moet je al kennen</b><ul>'+items.map(x=>'<li>'+x+'</li>').join('')+'</ul>'; const kop=sec.querySelector('.scene-head'); (kop||sec.firstElementChild).insertAdjacentElement('afterend',d); });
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
