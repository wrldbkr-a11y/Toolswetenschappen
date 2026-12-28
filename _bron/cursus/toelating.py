# Bijlage "Oefenen voor het toelatingsexamen" (fysica, 3de tot 5de jaar): cursus-toelatingsexamen.html
# Wordt uitgevoerd aan het einde van nw4_nieuw.py (na rekenboek.py). Eigen vragen in de stijl van het examen (meerkeuze, inzicht, zonder rekenmachine).
# Online: antwoord in een klapje; Word leerling: zonder antwoord; Word leerkracht: antwoord in een kader (class edi).
def tgraf(pts, xlab, ylab, xt, yt, xmax, ymax, lijnen=None):
    """kleine grafiek: pts in eenheden van de assen; xt/yt: lijst (waarde, label)"""
    W, H, x0, y0 = 300, 200, 50, 170
    X = lambda v: x0 + v / xmax * 230; Y = lambda v: y0 - v / ymax * 145
    o = f'<rect width="{W}" height="{H}" fill="#fff"/>'
    o += f'<line x1="{x0}" y1="{y0}" x2="{x0 + 240}" y2="{y0}" stroke="#1e293b" stroke-width="1.5"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 - 155}" stroke="#1e293b" stroke-width="1.5"/>'
    for v, l in xt: o += f'<line x1="{X(v):.0f}" y1="{y0}" x2="{X(v):.0f}" y2="{y0 + 4}" stroke="#1e293b"/><text x="{X(v):.0f}" y="{y0 + 16}" font-size="11" text-anchor="middle" fill="#1e293b">{l}</text>'
    for v, l in yt: o += f'<line x1="{x0 - 4}" y1="{Y(v):.0f}" x2="{x0}" y2="{Y(v):.0f}" stroke="#1e293b"/><text x="{x0 - 7}" y="{Y(v) + 4:.0f}" font-size="11" text-anchor="end" fill="#1e293b">{l}</text>'
    o += f'<text x="{x0 + 240}" y="{y0 + 28}" font-size="12" text-anchor="end" font-style="italic" fill="#1e293b">{xlab}</text><text x="{x0 + 6}" y="{y0 - 158}" font-size="12" font-style="italic" fill="#1e293b">{ylab}</text>'
    for kl, reeks, naam in (lijnen or [('#2563eb', pts, '')]):
        o += '<polyline fill="none" stroke="' + kl + '" stroke-width="2.5" points="' + ' '.join(f'{X(a):.0f},{Y(b):.0f}' for a, b in reeks) + '"/>'
        if naam: o += f'<text x="{X(reeks[-1][0]) + 4:.0f}" y="{Y(reeks[-1][1]) + 4:.0f}" font-size="12" font-weight="700" fill="{kl}">{naam}</text>'
    return '<figure class="figuur" style="margin:6px 0">' + svg(o, W, H) + '<figcaption></figcaption></figure>'
TV = {3: [
 ('Hoeveel m/s is 3,6 km/h?', ['1,0 m/s', '3,6 m/s', '13 m/s', '0,36 m/s'], 0, 'Van km/h naar m/s deel je door 3,6. Typische fout: vermenigvuldigen met 3,6 (C).', 'snelheid', 1),
 ('Hoeveel is (2 · 10³) · (3 · 10⁻⁵)?', ['6 · 10⁻²', '6 · 10⁻¹⁵', '5 · 10⁻²', '6 · 10⁸'], 0, 'Getallen vermenigvuldigen (2 · 3 = 6), exponenten optellen (3 − 5 = −2). Typische fout: exponenten vermenigvuldigen (B).', 'zwaartekracht-wrijving-veer', 2),
 ('Een lichtstraal maakt een hoek van 40° met een vlakke spiegel. Hoe groot is de hoek tussen de invallende en de teruggekaatste straal?', ['80°', '100°', '40°', '50°'], 1, 'De invalshoek meet je vanaf de normaal: 90° − 40° = 50°. De teruggekaatste straal maakt ook 50°: samen 100°. Typische fout: vanaf de spiegel meten (A).', 'weerkaatsing', None),
 ('Een lichtstraal gaat schuin van lucht naar water. Wat gebeurt er?', ['De straal breekt naar de normaal toe.', 'De straal breekt van de normaal weg.', 'De straal breekt niet.', 'Er is totale weerkaatsing.'], 0, 'Van ijl naar dicht breekt licht naar de normaal toe. Totale weerkaatsing kan alleen van dicht naar ijl.', 'lichtbreking', None),
 ('Een voorwerp staat in 2F voor een bolle lens. Welk beeld ontstaat?', ['reëel, omgekeerd, even groot', 'virtueel, rechtop, vergroot', 'reëel, omgekeerd, verkleind', 'er ontstaat geen beeld'], 0, 'In 2F ontstaat het beeld in 2F aan de andere kant: reëel, omgekeerd en even groot.', 'lenzen', None),
 ('Op één punt werken een kracht van 6 N en een kracht van 8 N, in een willekeurige richting. Welke resulterende kracht is NIET mogelijk?', ['1 N', '2 N', '10 N', '14 N'], 0, 'De resulterende kracht ligt tussen 8 − 6 = 2 N (tegengesteld) en 8 + 6 = 14 N (zelfde zin). 10 N hoort bij loodrechte krachten. 1 N kan niet.', 'krachten-beweging', None),
 ('Een puck glijdt zonder wrijving over ijs met 5 m/s. Welke kracht is nodig om die snelheid te behouden?', ['geen kracht', 'een kracht in de bewegingszin', 'een kracht die evenredig is met de snelheid', 'een kracht van 5 N'], 0, 'Traagheid: zonder resulterende kracht blijft de snelheid gelijk. Typische fout: denken dat beweging een kracht nodig heeft (B).', 'krachten-beweging', None),
 ('Een astronaut van 60 kg staat op de maan (zwaarteveldsterkte 1,6 N/kg). Wat is zijn massa, en hoe groot is de zwaartekracht op hem?', ['60 kg en 96 N', '10 kg en 96 N', '60 kg en 600 N', '96 kg en 60 N'], 0, 'De massa blijft 60 kg. F<sub>z</sub> = m · g = 60 kg · 1,6 N/kg = 96 N.', 'zwaartekracht-wrijving-veer', 10),
 ('Een veer rekt 4,0 cm uit bij een kracht van 2,0 N. Welke kracht rekt ze 10 cm uit?', ['5,0 N', '0,80 N', '20 N', '8,0 N'], 0, 'Recht evenredig: 10 cm is 2,5 keer 4,0 cm, dus de kracht is 2,5 · 2,0 = 5,0 N.', 'zwaartekracht-wrijving-veer', 10),
 ('Een fietser legt 600 m af in 2,0 min. Hoe groot is zijn gemiddelde snelheid?', ['5,0 m/s', '300 m/s', '18 m/s', '1,2 km/h'], 0, 'Eerst 2,0 min = 120 s. v = Δx / Δt = 600 m / 120 s = 5,0 m/s. Typische fout: delen door 2 (minuten) (B).', 'snelheid', 1),
 ('Je ziet de x(t)-grafiek van een fietser. Hoe groot is zijn snelheid tussen 20 s en 40 s?' + tgraf([(0, 0), (20, 100), (40, 100)], 't (s)', 'x (m)', [(0, '0'), (20, '20'), (40, '40')], [(0, '0'), (50, '50'), (100, '100')], 40, 110), ['0 m/s', '5,0 m/s', '2,5 m/s', '100 m/s'], 0, 'Een horizontaal stuk in x(t): de positie verandert niet, dus v = 0 m/s. Typische fout: x aflezen in plaats van de helling (D).', 'snelheid', None),
 ('In welke eenheid druk je de veerconstante uit?', ['N/m', 'N · m', 'kg/m', 'm/N'], 0, 'k = F / Δl: newton gedeeld door meter.', 'zwaartekracht-wrijving-veer', 1),
 ('Een auto rijdt 3 keer zo snel over dezelfde afstand. Hoeveel tijd heeft hij nodig?', ['3 keer minder', '9 keer minder', 'evenveel', '3 keer meer'], 0, 'Δt = Δx / v: bij dezelfde afstand is de tijd omgekeerd evenredig met de snelheid.', 'snelheid', 10),
 ('Je ziet de grafiek van de veerkracht in functie van de uitrekking. Hoe groot is de veerconstante?' + tgraf([(0, 0), (0.10, 20)], 'Δl (m)', 'F (N)', [(0, '0'), (0.05, '0,05'), (0.10, '0,10')], [(0, '0'), (10, '10'), (20, '20')], 0.11, 22), ['200 N/m', '2,0 N/m', '20 N/m', '0,0050 N/m'], 0, 'k = F / Δl = 20 N / 0,10 m = 200 N/m. Typische fout: de cm-gedachte, 20 / 10 (B).', 'zwaartekracht-wrijving-veer', 3),
 ('Je staat 2,0 m voor een vlakke spiegel. Hoe ver ligt je spiegelbeeld van jou?', ['4,0 m', '2,0 m', '1,0 m', '8,0 m'], 0, 'Het beeld ligt even ver achter de spiegel als jij ervoor: 2,0 + 2,0 = 4,0 m. Typische fout: de afstand tot de spiegel (B).', 'weerkaatsing', None)],
 4: [
 ('Een kracht van 50 N werkt loodrecht op een oppervlak van 25 cm². Hoe groot is de druk?', ['2,0 · 10⁴ Pa', '2,0 Pa', '2,0 · 10² Pa', '1,25 · 10³ Pa'], 0, '25 cm² = 25 · 10⁻⁴ m². p = F / A = 50 N / (25 · 10⁻⁴ m²) = 2,0 · 10⁴ Pa. Typische fout: niet omzetten (B).', 'druk-vaste-stoffen', 1),
 ('Op 5 m diepte in water is de hydrostatische druk p. Op welke diepte is de hydrostatische druk 2p?', ['10 m', '7,1 m', '20 m', '25 m'], 0, 'p = ρ · g · h is recht evenredig met h: dubbele druk, dubbele diepte.', 'druk-vloeistoffen', 10),
 ('Bij een hydraulische pers is de kleine zuiger 2 cm² en de grote zuiger 200 cm². Je duwt met 10 N op de kleine zuiger. Hoe groot is de kracht op de grote zuiger?', ['1000 N', '100 N', '10 N', '0,1 N'], 0, 'De druk is overal even groot. De oppervlakte is 100 keer groter, dus ook de kracht: 1000 N.', 'druk-vloeistoffen', 6),
 ('Een blok van 2,0 dm³ zit helemaal onder water (g = 10 N/kg). Hoe groot is de archimedeskracht?', ['20 N', '2,0 N', '200 N', '2,0 · 10⁴ N'], 0, 'V = 2,0 · 10⁻³ m³. F<sub>A</sub> = ρ · g · V = 1000 kg/m³ · 10 N/kg · 2,0 · 10⁻³ m³ = 20 N. Typische fout: 2,0 dm³ = 2,0 m³ (D).', 'archimedes', 1),
 ('Een bal van 0,50 kg valt van 5,0 m hoog, zonder luchtweerstand (g = 10 N/kg). Hoeveel kinetische energie heeft hij vlak boven de grond?', ['25 J', '2,5 J', '50 J', '250 J'], 0, 'Alle gravitationele energie wordt kinetische energie: m · g · h = 0,50 kg · 10 N/kg · 5,0 m = 25 J.', 'energie-behoud', 7),
 ('Een auto versnelt van 30 km/h naar 60 km/h. Hoe verandert zijn kinetische energie?', ['4 keer zo groot', '2 keer zo groot', '√2 keer zo groot', '8 keer zo groot'], 0, 'E<sub>kin</sub> = ½ · m · v²: dubbele snelheid, vier keer de energie. Typische fout: recht evenredig denken (B).', 'energie-systemen', 10),
 ('Een motor krijgt 800 J en levert 200 J nuttige energie. Hoe groot is het rendement?', ['25 %', '75 %', '400 %', '20 %'], 0, 'η = E<sub>nuttig</sub> / E<sub>toe</sub> = 200 J / 800 J = 0,25. Typische fout: het verlies als rendement nemen (B).', 'energie-behoud', None),
 ('Je geeft dezelfde hoeveelheid warmte aan 2 kg water en aan 1 kg water. Hoe groot is de temperatuurstijging van de 2 kg, vergeleken met die van de 1 kg?', ['half zo groot', 'twee keer zo groot', 'even groot', 'vier keer kleiner'], 0, 'Q = c · m · ΔT: bij dezelfde Q en c is ΔT omgekeerd evenredig met m.', 'warmte', 6),
 ('Een gas in een gesloten vat met constant volume wordt opgewarmd van 27 °C tot 327 °C. Wat gebeurt er met de druk?', ['Ze wordt 2 keer zo groot.', 'Ze wordt 12 keer zo groot.', 'Ze wordt 1,1 keer zo groot.', 'Ze blijft gelijk.'], 0, 'Reken in kelvin: van 300 K naar 600 K, dus de druk verdubbelt. Typische fout: rekenen met °C (B).', 'gaswetten', 6),
 ('Twee weerstanden van 6 Ω staan parallel op een spanning van 6 V. Hoe groot is de totale stroomsterkte?', ['2 A', '0,5 A', '1 A', '12 A'], 0, 'Parallel: R = 3 Ω, dus I = U / R = 6 V / 3 Ω = 2 A. Of: elke tak 1 A, samen 2 A. Typische fout: in serie rekenen (B).', 'schakelingen-4nw', 5),
 ('Je ziet de temperatuur van ijs dat gelijkmatig opgewarmd wordt. Wat gebeurt er op het horizontale stuk?' + tgraf([(0, -20), (2, 0), (8, 0), (10, 20)], 'Q (kJ)', 'T (°C)', [(0, '0'), (2, '2'), (8, '8'), (10, '10')], [(0, '0'), (20, '20')], 10.5, 25), ['Het ijs smelt: de warmte maakt de deeltjes los, de temperatuur blijft gelijk.', 'Er wordt geen warmte meer toegevoerd.', 'Het water verdampt.', 'De deeltjes bewegen sneller, maar de thermometer meet dat niet.'], 0, 'Een horizontaal stuk in T(Q) is een faseovergang: latente warmte.', 'faseovergangen', None),
 ('Welke eenheid is gelijk aan 1 J?', ['N · m', 'N/m', 'W/s', 'kg · m/s'], 0, 'W = F · Δx: newton maal meter. (W/s is fout: 1 J = 1 W · s.)', 'arbeid-vermogen', 1),
 ('De remweg van een auto is evenredig met het kwadraat van zijn snelheid. Bij 50 km/h is de remweg 15 m. Hoe groot is hij bij 100 km/h?', ['60 m', '30 m', '45 m', '120 m'], 0, 'Dubbele snelheid: 2² = 4 keer de remweg, 4 · 15 = 60 m. Typische fout: recht evenredig (B).', 'energie-behoud', 10),
 ('Een gas wordt bij constante temperatuur samengedrukt tot de helft van zijn volume. Wat gebeurt er met de druk?', ['Ze wordt 2 keer zo groot.', 'Ze wordt 2 keer zo klein.', 'Ze wordt 4 keer zo groot.', 'Ze blijft gelijk.'], 0, 'Wet van Boyle: p · V is constant, dus de druk is omgekeerd evenredig met het volume.', 'gaswetten', 10),
 ('Je ziet de p(V)-grafiek (druk en volume) van dezelfde hoeveelheid gas bij twee temperaturen. Kromme A hoort bij 27 °C. Wat is de temperatuur van kromme B?' + tgraf(None, 'V (L)', 'p (bar)', [(0, '0'), (2, '2'), (4, '4'), (6, '6')], [(0, '0'), (2, '2'), (4, '4'), (6, '6')], 6.5, 7.5, [('#2563eb', [(6, 0.5), (5, 0.6), (4, 0.75), (3, 1.0), (2.5, 1.2), (2, 1.5), (1.5, 2.0), (1.25, 2.4), (1, 3.0), (0.8, 3.75), (0.7, 4.286)], 'A'), ('#dc2626', [(6, 0.75), (5, 0.9), (4, 1.125), (3, 1.5), (2.5, 1.8), (2, 2.25), (1.5, 3.0), (1.25, 3.6), (1, 4.5), (0.8, 5.625), (0.7, 6.429)], 'B')]), ['177 °C', '40,5 °C', '450 °C', '18 °C'], 0, 'Op één kromme is p · V constant: A: 3 bar · L, B: 4,5 bar · L. T is evenredig met p · V: T<sub>B</sub> = 300 K · 4,5 / 3 = 450 K = 177 °C. Typische fout: rekenen in °C (B) of vergeten terug te zetten naar °C (C).', 'gaswetten', 10),
 ('Twee gesloten vaten met evenveel gas worden opgewarmd. Vat 2 heeft een twee keer zo klein volume als vat 1. Hoe verhoudt de helling van p(T) van vat 2 zich tot die van vat 1?', ['2 keer zo steil', '2 keer zo vlak', 'even steil', '4 keer zo steil'], 0, 'p = (n · R / V) · T: de helling is n · R / V. Half zo groot volume: dubbele helling.', 'gaswetten', 10),
 ('Lamp A staat in serie met twee lampen B en C die parallel staan. Alle lampen zijn gelijk. Je draait lamp C los. Wat gebeurt er met lamp A en met lamp B?', ['A brandt zwakker, B brandt feller.', 'A brandt feller, B brandt zwakker.', 'A en B branden allebei feller.', 'A blijft gelijk, B brandt feller.'], 0, 'Zonder C is er maar één weg: de totale weerstand stijgt van 1,5 · R naar 2 · R, de totale stroom daalt. A krijgt minder stroom: zwakker. B krijgt nu de hele stroom, en dat is meer dan de helft van vroeger: feller. Typische fout: denken dat de bron dezelfde stroom blijft leveren (D).', 'schakelingen-4nw', 6),
 ('Welke uitdrukking heeft als eenheid de watt (W)?', ['F · v', 'F · Δx', 'm · g · h', '½ · m · v²'], 0, 'F · v: N · m/s = J/s = W. De andere drie geven joule (energie).', 'arbeid-vermogen', 1)],
 5: [
 ('De afstand tussen twee ladingen halveert en één lading verdubbelt. Hoe verandert de coulombkracht?', ['8 keer zo groot', '4 keer zo groot', '2 keer zo groot', 'gelijk'], 0, 'F = k · Q₁ · Q₂ / r²: × 2 door de lading en × 4 door de halve afstand: × 8.', 'coulomb', 10),
 ('Een lading +4q ligt in x = 0 cm en een lading +q in x = 3 cm. Waar tussen de ladingen is het elektrisch veld nul?', ['x = 2 cm', 'x = 1 cm', 'x = 1,5 cm', 'x = 6 cm'], 0, 'Wortel trekken: 2 / x = 1 / (3 − x), dus x = 2 cm, dichter bij de kleinste lading. Typische fout: het midden kiezen (C).', 'elektrisch-veld', 11),
 ('Twee evenwijdige platen staan 2,0 cm uit elkaar met een spanning van 100 V. Hoe groot is het elektrisch veld?', ['5,0 · 10³ N/C', '2,0 · 10² N/C', '50 N/C', '2,0 N/C'], 0, 'E = U / d = 100 V / 0,020 m = 5,0 · 10³ N/C. Typische fout: d in cm laten (C).', 'potentiaal', 1),
 ('Een elektron wordt vanuit rust versneld door een spanning van 1000 V. Hoeveel kinetische energie krijgt het?', ['1000 eV', '1,6 · 10⁻¹⁹ J', '1000 J', '6,25 · 10²¹ eV'], 0, 'E = Q · U = 1 e · 1000 V = 1000 eV (= 1,6 · 10⁻¹⁶ J).', 'potentiaal', 9),
 ('Een weerstand van 4 Ω staat in serie met twee parallelle weerstanden van 6 Ω en 3 Ω. De bronspanning is 12 V. Hoe groot is de totale stroom?', ['2 A', '1 A', '0,92 A', '3 A'], 0, 'Parallel: 6 Ω · 3 Ω / (6 Ω + 3 Ω) = 2 Ω; totaal 6 Ω; I = 12 V / 6 Ω = 2 A. Typische fout: alles in serie, 13 Ω (C).', 'schakelingen', 5),
 ('Een lange rechte draad voert een stroom. Je gaat twee keer zo ver van de draad. Wat gebeurt er met de magnetische inductie?', ['Ze wordt 2 keer zo klein.', 'Ze wordt 4 keer zo klein.', 'Ze wordt 2 keer zo groot.', 'Ze blijft gelijk.'], 0, 'B is omgekeerd evenredig met de afstand (niet met het kwadraat). Typische fout: denken zoals bij Coulomb (B).', 'magnetisme', 10),
 ('Een proton en een elektron vliegen met dezelfde snelheid loodrecht in hetzelfde magnetisch veld. Wat klopt?', ['Ze draaien in tegengestelde zin; het elektron beschrijft een kleinere cirkel.', 'Ze draaien in dezelfde zin met dezelfde straal.', 'Ze draaien in tegengestelde zin met dezelfde straal.', 'Het elektron gaat rechtdoor.'], 0, 'Tegengestelde lading: tegengestelde kracht. De straal r = m · v / (Q · B) is evenredig met de massa: het elektron is veel lichter.', 'lorentzkracht', 9),
 ('Je duwt de noordpool van een magneet naar een spoel. Welke pool krijgt de kant van de spoel naar de magneet toe?', ['een noordpool', 'een zuidpool', 'geen pool', 'dat hangt af van de snelheid'], 0, 'Wet van Lenz: de inductiestroom werkt de nadering tegen, dus de spoel stoot af met een noordpool.', 'inductie', None),
 ('Een radioactieve stof heeft een halveringstijd van 8 dagen. Welk deel is er na 24 dagen nog over?', ['1/8', '1/3', '1/24', '1/6'], 0, '24 dagen = 3 halveringstijden: ½ · ½ · ½ = 1/8. Typische fout: lineair denken (B).', 'kernverval', 2),
 ('Radium-226 (atoomnummer 88) zendt een α-deeltje uit. Welke kern ontstaat?', ['radon-222 (atoomnummer 86)', 'radon-224 (atoomnummer 86)', 'radium-222 (atoomnummer 88)', 'francium-226 (atoomnummer 87)'], 0, 'Een α-deeltje is een heliumkern: het massagetal daalt met 4, het atoomnummer met 2.', 'kernverval', None),
 ('Je ziet de I(U)-grafiek van twee weerstanden A en B. Welke weerstand is het grootst?' + tgraf(None, 'U (V)', 'I (A)', [(0, '0'), (6, '6')], [(0, '0'), (1, '1'), (2, '2')], 7, 2.2, [('#2563eb', [(0, 0), (6, 2)], 'A'), ('#dc2626', [(0, 0), (6, 1)], 'B')]), ['B', 'A', 'Ze zijn even groot.', 'Dat kan je niet weten zonder de stroom.'], 0, 'R = U / I: bij dezelfde spanning loopt door B de kleinste stroom, dus heeft B de grootste weerstand. Typische fout: de steilste lijn kiezen (B).', 'schakelingen', None),
 ('Welke eenheid heeft het elektrisch veld?', ['N/C', 'C/N', 'V · m', 'J/C'], 0, 'E = F / Q: newton per coulomb. Dat is ook gelijk aan V/m. J/C is de volt (spanning).', 'elektrisch-veld', 1),
 ('Een elektron wordt vanuit rust versneld door een spanning die 4 keer zo groot is. Hoe verandert zijn eindsnelheid?', ['2 keer zo groot', '4 keer zo groot', '16 keer zo groot', '√2 keer zo groot'], 0, 'Q · U = ½ · m · v²: v is evenredig met √U, en √4 = 2.', 'potentiaal', 9),
 ('Je ziet de activiteit van een radioactieve bron. Hoe groot is de activiteit na 9 dagen?' + tgraf([(0, 800), (1, 635), (2, 504), (3, 400), (4, 317), (5, 252), (6, 200)], 't (dagen)', 'A (Bq)', [(0, '0'), (3, '3'), (6, '6')], [(0, '0'), (400, '400'), (800, '800')], 9.5, 850), ['100 Bq', '200 Bq', '0 Bq', '267 Bq'], 0, 'Uit de grafiek: de halveringstijd is 3 dagen. 9 dagen = 3 halveringstijden: 800 → 400 → 200 → 100 Bq. Typische fout: lineair doortrekken tot 0 (C).', 'kernverval', None),
 ('Welke uitdrukking heeft als eenheid de newton (N)?', ['Q · v · B', 'Q · B', 'B · I', 'v · B'], 0, 'De lorentzkracht op een bewegende lading is F = Q · v · B. Op een draad: B · I · l (met de lengte erbij).', 'lorentzkracht', 1)]}

NAAMR = {1: 'eenheden omzetten', 2: 'machten van 10', 3: 'een formule omvormen', 4: 'een vraagstuk in zes stappen', 5: 'kwadraten en breuken', 6: 'vergelijken', 7: 'schatten', 9: 'rekenen met letters', 10: 'evenredigheid', 11: 'veld nul'}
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
    return (f'<p>{len(TV[j])} vragen over leerstof van het {j}de jaar. Werk <b>zonder rekenmachine</b>. Neem ongeveer 2 minuten per vraag. Schat eerst, kies dan.</p>'
            + ''.join(vraagblok(i, v, j) for i, v in enumerate(TV[j], start=1)))
LEER = 'https://assets.vlaanderen.be/image/upload/v1779172623/leerstof_kiw_2025_finaal_v3_0_yfxg4j.pdf'
VBV = 'https://assets.vlaanderen.be/image/upload/v1727183535/02_Voorbeeldvragen_Fysica_2025_aqikuf.pdf'
FORM = 'https://assets.vlaanderen.be/image/upload/v1763468228/formularium2025_18.09.24_v2_jj9pbp.pdf'
ARCH = 'https://www.vlaanderen.be/onderwijs-en-vorming/toelatingsexamens/voorbereiden/proefexamen'
TB = '<table style="border-collapse:collapse;width:100%;margin:10px 0">'
td = lambda x, b=False: f'<td style="border:1px solid #cbd5e1;padding:6px 8px;vertical-align:top{";font-weight:700;background:#f1f5f9" if b else ""}">{x}</td>'
rij = lambda *c, b=False: '<tr>' + ''.join((f'<th style="border:1px solid #cbd5e1;padding:6px 8px;text-align:left;background:#f1f5f9">{x}</th>' if b else td(x)) for x in c) + '</tr>'
wegwijzer = (
    '<p>De echte examens van vroegere jaren staan gratis online. Ze gaan over de leerstof van het hele secundair. '
    'Jij kent nog niet alles. Kies dus alleen de vragen over onderwerpen die je al gezien hebt.</p>'
    '<h3>Waar vind je wat?</h3>' + TB
    + rij('Wat', 'Waar', 'Waarvoor', b=True)
    + rij('Examens fysica, apart', f'<a href="{ARCH}">archief</a>: 2015 tot 2019', 'Alleen fysicavragen. Het best om mee te starten.')
    + rij('Examens KIW', f'<a href="{ARCH}">archief</a>: 2020 tot 2026', 'Biologie, chemie, fysica en wiskunde samen. Zoek de fysicavragen.')
    + rij('Voorbeeldvragen fysica', f'<a href="{VBV}">pdf</a>', 'Korte reeks om de stijl te leren kennen.')
    + rij('Formularium', f'<a href="{FORM}">pdf</a>', 'Deze formules en constanten krijg je op het examen. Leer ze vinden, niet vanbuiten.')
    + rij('Leerstoflijst', f'<a href="{LEER}">pdf</a>', 'De officiële lijst. Kijk hier wat precies gevraagd wordt.')
    + '</table>'
    '<h3>Welk onderwerp, welk hoofdstuk?</h3>' + TB
    + rij('Onderwerp in het examen', 'Hoofdstuk in deze cursus', 'Jaar', b=True)
    + rij('licht: weerkaatsing, breking, lenzen', 'Zien door weerkaatsing · Lichtbreking · Lenzen', '3de')
    + rij('krachten en beweging', 'Krachten · Kracht en beweging · Snelheid', '3de')
    + rij('druk en archimedeskracht', 'Druk bij vaste stoffen, gassen en vloeistoffen · Archimedeskracht', '4de')
    + rij('arbeid, energie, vermogen', 'Arbeid en vermogen · Behoud van energie en rendement', '4de')
    + rij('warmte en gassen', 'Warmte · Faseovergangen · De gaswetten', '4de')
    + rij('stroomkringen', 'Enkelvoudige stroomkring · Schakelingen · Gemengde schakelingen', '4de en 5de')
    + rij('lading, elektrisch veld, potentiaal', 'Krachten tussen ladingen · Elektrisch veld · Potentiaal', '5de')
    + rij('magnetisme en inductie', 'Magnetische verschijnselen · Kracht op een elektrische stroom · Elektromagnetische inductie', '5de')
    + rij('atoom en kernen', 'Het atoommodel · Verval van kernen', '5de')
    + rij('andere onderwerpen (bv. trillingen en golven)', 'niet in deze cursus: zie de leerstoflijst', 'later')
    + '</table>'
    '<h3>Een plan</h3><ul>'
    '<li><b>3de en 4de jaar:</b> na een thema 2 of 3 echte vragen over dat onderwerp.</li>'
    '<li><b>5de jaar:</b> één keer per maand een examen fysica (2015 tot 2019). Sla de vragen over die je nog niet kent.</li>'
    '<li><b>Later:</b> volledige examens KIW, met de tijd van het echte examen.</li></ul>'
    '<p>Verbeter jezelf. Bij elke fout: welke typische fout maakte je? Herhaal dan het hoofdstuk uit de tabel.</p>')
tv_delen = [('Vragen uit het 3de jaar', jaarblok(3)), ('Vragen uit het 4de jaar', jaarblok(4)), ('Vragen uit het 5de jaar', jaarblok(5)), ('Wegwijzer naar de echte examens', wegwijzer)]
tv_c = dict(delen=[None, None, None, None], uitd=[], begrip=[('KIW', 'Kennis en Inzicht in de Wetenschappen: het wetenschapsdeel van het toelatingsexamen'), ('afleider', 'een fout antwoord dat lijkt op een juist antwoord, vaak door een typische fout'),
                                                        ('schatten', 'rekenen met afgeronde getallen om de grootteorde te zien')])
tv_oef = (f'<p>Oefen daarna met <b>echte examenvragen</b> van vroegere jaren: zie de wegwijzer hierboven. Doe het in examenomstandigheden: alle vragen fysica in één keer, zonder rekenmachine.</p>')
pagina('cursus-toelatingsexamen.html', 'Fysica 3de tot 5de jaar · Extra', 'Oefenen voor het toelatingsexamen',
       'Wil je arts, tandarts of dierenarts worden? Dan leg je een toelatingsexamen af. Het deel fysica bestaat uit meerkeuzevragen die vooral <b>inzicht</b> toetsen. '
       'Deze bijlage is extra: eigen vragen in die stijl, ongeveer vijftien per jaar. Bij elk antwoord staat welk hoofdstuk en welk deel van het rekenboekje je kan herhalen.',
       LDh(['meerkeuzevragen over fysica oplossen zonder rekenmachine;', 'schatten en evenredigheid gebruiken om snel het juiste antwoord te kiezen;', 'afleiders herkennen: antwoorden die uit een typische fout komen;', 'echte examenvragen kiezen die passen bij de leerstof die je al kent.']),
       VKh('De leerstof fysica van het jaar (of de jaren) dat je oefent.', 'Het boekje <a href="cursus-rekenen-redeneren.html">Rekenen en redeneren in de fysica</a>.'),
       tv_delen, tv_oef, SAMh('<p>Werk zonder rekenmachine · schat eerst · zoek de afleider: welke typische fout geeft dit antwoord? · herhaal het hoofdstuk en het deel van het rekenboekje bij elke fout.</p>'), tv_c)
