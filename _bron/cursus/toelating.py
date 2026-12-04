# Bijlage "Oefenen voor het toelatingsexamen" (fysica, 3de tot 5de jaar): cursus-toelatingsexamen.html
# Wordt uitgevoerd aan het einde van nw4_nieuw.py (na rekenboek.py). Eigen vragen in de stijl van het examen (meerkeuze, inzicht, zonder rekenmachine).
# Online: antwoord in een klapje; Word leerling: zonder antwoord; Word leerkracht: antwoord in een kader (class edi).
TV = {3: [
 ('Hoeveel m/s is 3,6 km/h?', ['1,0 m/s', '3,6 m/s', '13 m/s', '0,36 m/s'], 0, 'Van km/h naar m/s deel je door 3,6. Typische fout: vermenigvuldigen met 3,6 (C).', 'snelheid', 1),
 ('Hoeveel is (2 · 10³) · (3 · 10⁻⁵)?', ['6 · 10⁻²', '6 · 10⁻¹⁵', '5 · 10⁻²', '6 · 10⁸'], 0, 'Getallen vermenigvuldigen (2 · 3 = 6), exponenten optellen (3 − 5 = −2). Typische fout: exponenten vermenigvuldigen (B).', 'zwaartekracht-wrijving-veer', 2),
 ('Een lichtstraal maakt een hoek van 40° met een vlakke spiegel. Hoe groot is de hoek tussen de invallende en de teruggekaatste straal?', ['80°', '100°', '40°', '50°'], 1, 'De invalshoek meet je vanaf de normaal: 90° − 40° = 50°. De teruggekaatste straal maakt ook 50°: samen 100°. Typische fout: vanaf de spiegel meten (A).', 'weerkaatsing', None),
 ('Een lichtstraal gaat schuin van lucht naar water. Wat gebeurt er?', ['De straal breekt naar de normaal toe.', 'De straal breekt van de normaal weg.', 'De straal breekt niet.', 'Er is totale weerkaatsing.'], 0, 'Van ijl naar dicht breekt licht naar de normaal toe. Totale weerkaatsing kan alleen van dicht naar ijl.', 'lichtbreking', None),
 ('Een voorwerp staat in 2F voor een bolle lens. Welk beeld ontstaat?', ['reëel, omgekeerd, even groot', 'virtueel, rechtop, vergroot', 'reëel, omgekeerd, verkleind', 'er ontstaat geen beeld'], 0, 'In 2F ontstaat het beeld in 2F aan de andere kant: reëel, omgekeerd en even groot.', 'lenzen', None),
 ('Op één punt werken een kracht van 6 N en een kracht van 8 N, in een willekeurige richting. Welke resulterende kracht is NIET mogelijk?', ['1 N', '2 N', '10 N', '14 N'], 0, 'De resulterende kracht ligt tussen 8 − 6 = 2 N (tegengesteld) en 8 + 6 = 14 N (zelfde zin). 10 N hoort bij loodrechte krachten. 1 N kan niet.', 'krachten-beweging', None),
 ('Een puck glijdt zonder wrijving over ijs met 5 m/s. Welke kracht is nodig om die snelheid te behouden?', ['geen kracht', 'een kracht in de bewegingszin', 'een kracht die evenredig is met de snelheid', 'een kracht van 5 N'], 0, 'Traagheid: zonder resulterende kracht blijft de snelheid gelijk. Typische fout: denken dat beweging een kracht nodig heeft (B).', 'krachten-beweging', None),
 ('Een astronaut van 60 kg staat op de maan (zwaarteveldsterkte 1,6 N/kg). Wat is zijn massa, en hoe groot is de zwaartekracht op hem?', ['60 kg en 96 N', '10 kg en 96 N', '60 kg en 600 N', '96 kg en 60 N'], 0, 'De massa blijft 60 kg. F<sub>z</sub> = m · g = 60 · 1,6 = 96 N.', 'zwaartekracht-wrijving-veer', 10),
 ('Een veer rekt 4,0 cm uit bij een kracht van 2,0 N. Welke kracht rekt ze 10 cm uit?', ['5,0 N', '0,80 N', '20 N', '8,0 N'], 0, 'Recht evenredig: 10 cm is 2,5 keer 4,0 cm, dus de kracht is 2,5 · 2,0 = 5,0 N.', 'zwaartekracht-wrijving-veer', 10),
 ('Een fietser legt 600 m af in 2,0 min. Hoe groot is zijn gemiddelde snelheid?', ['5,0 m/s', '300 m/s', '18 m/s', '1,2 km/h'], 0, 'Eerst 2,0 min = 120 s. v = 600 / 120 = 5,0 m/s. Typische fout: delen door 2 (minuten) (B).', 'snelheid', 1)],
 4: [
 ('Een kracht van 50 N werkt loodrecht op een oppervlak van 25 cm². Hoe groot is de druk?', ['2,0 · 10⁴ Pa', '2,0 Pa', '2,0 · 10² Pa', '1,25 · 10³ Pa'], 0, '25 cm² = 25 · 10⁻⁴ m². p = 50 / (25 · 10⁻⁴) = 2,0 · 10⁴ Pa. Typische fout: niet omzetten (B).', 'druk-vaste-stoffen', 1),
 ('Op 5 m diepte in water is de hydrostatische druk p. Op welke diepte is de hydrostatische druk 2p?', ['10 m', '7,1 m', '20 m', '25 m'], 0, 'p = ρ · g · h is recht evenredig met h: dubbele druk, dubbele diepte.', 'druk-vloeistoffen', 10),
 ('Bij een hydraulische pers is de kleine zuiger 2 cm² en de grote zuiger 200 cm². Je duwt met 10 N op de kleine zuiger. Hoe groot is de kracht op de grote zuiger?', ['1000 N', '100 N', '10 N', '0,1 N'], 0, 'De druk is overal even groot. De oppervlakte is 100 keer groter, dus ook de kracht: 1000 N.', 'druk-vloeistoffen', 6),
 ('Een blok van 2,0 dm³ zit helemaal onder water (g = 10 N/kg). Hoe groot is de archimedeskracht?', ['20 N', '2,0 N', '200 N', '2,0 · 10⁴ N'], 0, 'V = 2,0 · 10⁻³ m³. F<sub>A</sub> = 1000 · 10 · 2,0 · 10⁻³ = 20 N. Typische fout: 2,0 dm³ = 2,0 m³ (D).', 'archimedes', 1),
 ('Een bal van 0,50 kg valt van 5,0 m hoog, zonder luchtweerstand (g = 10 N/kg). Hoeveel kinetische energie heeft hij vlak boven de grond?', ['25 J', '2,5 J', '50 J', '250 J'], 0, 'Alle gravitationele energie wordt kinetische energie: m · g · h = 0,50 · 10 · 5,0 = 25 J.', 'energie-behoud', 7),
 ('Een auto versnelt van 30 km/h naar 60 km/h. Hoe verandert zijn kinetische energie?', ['4 keer zo groot', '2 keer zo groot', '√2 keer zo groot', '8 keer zo groot'], 0, 'E<sub>kin</sub> = ½ · m · v²: dubbele snelheid, vier keer de energie. Typische fout: recht evenredig denken (B).', 'energie-systemen', 10),
 ('Een motor krijgt 800 J en levert 200 J nuttige energie. Hoe groot is het rendement?', ['25 %', '75 %', '400 %', '20 %'], 0, 'η = 200 / 800 = 0,25. Typische fout: het verlies als rendement nemen (B).', 'energie-behoud', None),
 ('Je geeft dezelfde hoeveelheid warmte aan 2 kg water en aan 1 kg water. Hoe groot is de temperatuurstijging van de 2 kg, vergeleken met die van de 1 kg?', ['half zo groot', 'twee keer zo groot', 'even groot', 'vier keer kleiner'], 0, 'Q = c · m · ΔT: bij dezelfde Q en c is ΔT omgekeerd evenredig met m.', 'warmte', 6),
 ('Een gas in een gesloten vat met constant volume wordt opgewarmd van 27 °C tot 327 °C. Wat gebeurt er met de druk?', ['Ze wordt 2 keer zo groot.', 'Ze wordt 12 keer zo groot.', 'Ze wordt 1,1 keer zo groot.', 'Ze blijft gelijk.'], 0, 'Reken in kelvin: van 300 K naar 600 K, dus de druk verdubbelt. Typische fout: rekenen met °C (B).', 'gaswetten', 6),
 ('Twee weerstanden van 6 Ω staan parallel op een spanning van 6 V. Hoe groot is de totale stroomsterkte?', ['2 A', '0,5 A', '1 A', '12 A'], 0, 'Parallel: R = 3 Ω, dus I = 6 / 3 = 2 A. Of: elke tak 1 A, samen 2 A. Typische fout: in serie rekenen (B).', 'schakelingen-4nw', 5)],
 5: [
 ('De afstand tussen twee ladingen halveert en één lading verdubbelt. Hoe verandert de coulombkracht?', ['8 keer zo groot', '4 keer zo groot', '2 keer zo groot', 'gelijk'], 0, 'F = k · Q₁ · Q₂ / r²: × 2 door de lading en × 4 door de halve afstand: × 8.', 'coulomb', 10),
 ('Een lading +4q ligt in x = 0 cm en een lading +q in x = 3 cm. Waar tussen de ladingen is het elektrisch veld nul?', ['x = 2 cm', 'x = 1 cm', 'x = 1,5 cm', 'x = 6 cm'], 0, 'Wortel trekken: 2 / x = 1 / (3 − x), dus x = 2 cm, dichter bij de kleinste lading. Typische fout: het midden kiezen (C).', 'elektrisch-veld', 11),
 ('Twee evenwijdige platen staan 2,0 cm uit elkaar met een spanning van 100 V. Hoe groot is het elektrisch veld?', ['5,0 · 10³ N/C', '2,0 · 10² N/C', '50 N/C', '2,0 N/C'], 0, 'E = U / d = 100 / 0,020 = 5,0 · 10³ N/C. Typische fout: d in cm laten (C).', 'potentiaal', 1),
 ('Een elektron wordt vanuit rust versneld door een spanning van 1000 V. Hoeveel kinetische energie krijgt het?', ['1000 eV', '1,6 · 10⁻¹⁹ J', '1000 J', '6,25 · 10²¹ eV'], 0, 'E = Q · U = 1 e · 1000 V = 1000 eV (= 1,6 · 10⁻¹⁶ J).', 'potentiaal', 9),
 ('Een weerstand van 4 Ω staat in serie met twee parallelle weerstanden van 6 Ω en 3 Ω. De bronspanning is 12 V. Hoe groot is de totale stroom?', ['2 A', '1 A', '0,92 A', '3 A'], 0, 'Parallel: 6 · 3 / (6 + 3) = 2 Ω; totaal 6 Ω; I = 12 / 6 = 2 A. Typische fout: alles in serie, 13 Ω (C).', 'schakelingen', 5),
 ('Een lange rechte draad voert een stroom. Je gaat twee keer zo ver van de draad. Wat gebeurt er met de magnetische inductie?', ['Ze wordt 2 keer zo klein.', 'Ze wordt 4 keer zo klein.', 'Ze wordt 2 keer zo groot.', 'Ze blijft gelijk.'], 0, 'B is omgekeerd evenredig met de afstand (niet met het kwadraat). Typische fout: denken zoals bij Coulomb (B).', 'magnetisme', 10),
 ('Een proton en een elektron vliegen met dezelfde snelheid loodrecht in hetzelfde magnetisch veld. Wat klopt?', ['Ze draaien in tegengestelde zin; het elektron beschrijft een kleinere cirkel.', 'Ze draaien in dezelfde zin met dezelfde straal.', 'Ze draaien in tegengestelde zin met dezelfde straal.', 'Het elektron gaat rechtdoor.'], 0, 'Tegengestelde lading: tegengestelde kracht. De straal r = m · v / (Q · B) is evenredig met de massa: het elektron is veel lichter.', 'lorentzkracht', 9),
 ('Je duwt de noordpool van een magneet naar een spoel. Welke pool krijgt de kant van de spoel naar de magneet toe?', ['een noordpool', 'een zuidpool', 'geen pool', 'dat hangt af van de snelheid'], 0, 'Wet van Lenz: de inductiestroom werkt de nadering tegen, dus de spoel stoot af met een noordpool.', 'inductie', None),
 ('Een radioactieve stof heeft een halveringstijd van 8 dagen. Welk deel is er na 24 dagen nog over?', ['1/8', '1/3', '1/24', '1/6'], 0, '24 dagen = 3 halveringstijden: ½ · ½ · ½ = 1/8. Typische fout: lineair denken (B).', 'kernverval', 2),
 ('Radium-226 (atoomnummer 88) zendt een α-deeltje uit. Welke kern ontstaat?', ['radon-222 (atoomnummer 86)', 'radon-224 (atoomnummer 86)', 'radium-222 (atoomnummer 88)', 'francium-226 (atoomnummer 87)'], 0, 'Een α-deeltje is een heliumkern: het massagetal daalt met 4, het atoomnummer met 2.', 'kernverval', None)]}

NAAMR = {1: 'eenheden omzetten', 2: 'machten van 10', 5: 'kwadraten en breuken', 6: 'vergelijken', 7: 'schatten', 9: 'rekenen met letters', 10: 'evenredigheid', 11: 'veld nul'}
def vraagblok(nr, v, jaar):
    import random, re as _re
    q, opties, juist, uitleg, hfd, r = v
    volg = list(range(4)); random.Random(jaar * 100 + nr).shuffle(volg)     # vaste, maar gemengde volgorde
    nieuw = {oud: i for i, oud in enumerate(volg)}
    letters = 'abcd'
    opties = [opties[o] for o in volg]; juist = nieuw[juist]
    uitleg = _re.sub(r'\(([A-D])\)', lambda m: '(' + letters[nieuw['ABCD'.index(m.group(1))]] + ')', uitleg)
    ol = '<ol type="a" class="mc">' + ''.join(f'<li>{o}</li>' for o in opties) + '</ol>'
    verw = f'Herhaal: <a href="cursus-{hfd}.html">cursus</a>' + (f' · <a href="cursus-rekenen-redeneren.html#deel{r}">rekenboekje deel {r} ({NAAMR[r]})</a>' if r else '')
    antw = f'<p><b>Antwoord {letters[juist]}.</b> {uitleg}</p><p style="font-size:.92em;color:#475569">{verw}</p>'
    return (f'<div class="tvraag" style="margin:0 0 18px;padding-bottom:10px;border-bottom:1px solid #e2e8f0"><p><b>{nr}.</b> {q}</p>{ol}'
            f'<details class="kijk-antw"><summary>Toon het antwoord</summary>{antw}</details>'
            f'<div class="edi" style="display:none"><div class="kop">Antwoord (leerkracht)</div>{antw}</div></div>')
def jaarblok(j):
    return (f'<p>Tien vragen over leerstof van het {j}de jaar. Werk <b>zonder rekenmachine</b>. Neem ongeveer 2 minuten per vraag. Schat eerst, kies dan.</p>'
            + ''.join(vraagblok(i, v, j) for i, v in enumerate(TV[j], start=1)))
tv_delen = [('Vragen uit het 3de jaar', jaarblok(3)), ('Vragen uit het 4de jaar', jaarblok(4)), ('Vragen uit het 5de jaar', jaarblok(5))]
tv_c = dict(delen=[None, None, None], uitd=[], begrip=[('KIW', 'Kennis en Inzicht in de Wetenschappen: het wetenschapsdeel van het toelatingsexamen'), ('afleider', 'een fout antwoord dat lijkt op een juist antwoord, vaak door een typische fout'),
                                                        ('schatten', 'rekenen met afgeronde getallen om de grootteorde te zien')])
ARCH = 'https://www.vlaanderen.be/onderwijs-en-vorming/toelatingsexamens/voorbereiden/proefexamen'
tv_oef = (f'<p>Oefen daarna met <b>echte examenvragen</b> van vroegere jaren. Die staan gratis online in het '
          f'<a href="{ARCH}">archief van de toelatingsexamens</a> (Vlaamse overheid). Doe het in examenomstandigheden: alle vragen fysica in één keer, zonder rekenmachine.</p>')
pagina('cursus-toelatingsexamen.html', 'Fysica 3de tot 5de jaar · Extra', 'Oefenen voor het toelatingsexamen',
       'Wil je arts, tandarts of dierenarts worden? Dan leg je een toelatingsexamen af. Het deel fysica bestaat uit meerkeuzevragen die vooral <b>inzicht</b> toetsen. '
       'Deze bijlage is extra: dertig eigen vragen in die stijl, per jaar. Bij elk antwoord staat welk hoofdstuk en welk deel van het rekenboekje je kan herhalen.',
       LDh(['meerkeuzevragen over fysica oplossen zonder rekenmachine;', 'schatten en evenredigheid gebruiken om snel het juiste antwoord te kiezen;', 'afleiders herkennen: antwoorden die uit een typische fout komen.']),
       VKh('De leerstof fysica van het jaar (of de jaren) dat je oefent.', 'Het boekje <a href="cursus-rekenen-redeneren.html">Rekenen en redeneren in de fysica</a>.'),
       tv_delen, tv_oef, SAMh('<p>Werk zonder rekenmachine · schat eerst · zoek de afleider: welke typische fout geeft dit antwoord? · herhaal het hoofdstuk en het deel van het rekenboekje bij elke fout.</p>'), tv_c)
