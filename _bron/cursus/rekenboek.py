# Boekje "Rekenen en redeneren in de fysica" (3de tot 5de jaar): cursus-rekenen-redeneren.html
# Wordt uitgevoerd aan het einde van nw4_nieuw.py (zelfde naamruimte: pagina, svg, t, pijl, kader, figuur, oef, tool, hernummer, OEF_INTRO ...).
# Deel A vanaf het 3de jaar, deel B vanaf het 4de jaar, deel C in het 5de jaar; deel 12: redeneerladders voor elke soort vraag.
def ladder(titel, stappen):
    li = ''.join(f'<li><b>{k}</b> {v}</li>' for k, v in stappen)
    return kader('Ken dit · ' + titel, f'<ol class="ladder">{li}</ol>')
def tab(kop, rijen):
    return ('<table class="vb grid"><tr>' + ''.join(f'<td><b>{k}</b></td>' for k in kop) + '</tr>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rijen) + '</table>')
NIV = lambda j: f'<p style="font-size:.9em;color:#475569;margin:0 0 8px">📘 <i>{j}</i></p>'

# ------------------------------------------------------------------ figuren
def f_stolp(na=False):
    import random
    rnd = random.Random(4 if na else 2)
    o = '<rect width="300" height="240" fill="#fff"/>'
    o += '<path d="M40 200 V80 Q40 30 150 30 Q260 30 260 80 V200" fill="#f1f5f9" stroke="#475569" stroke-width="2.5"/>'
    o += '<rect x="20" y="200" width="260" height="12" fill="#94a3b8"/><path d="M150 212 V236" stroke="#475569" stroke-width="6"/>'
    r = 52 if na else 32
    o += f'<circle cx="150" cy="130" r="{r}" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/>'
    for _ in range(14):        # binnen de ballon: altijd evenveel deeltjes
        a = rnd.random() * 6.283; d = rnd.random() * (r - 8)
        o += f'<circle cx="{150 + d * math.cos(a):.0f}" cy="{130 + d * math.sin(a):.0f}" r="3" fill="#b91c1c"/>'
    n = 6 if na else 26        # buiten de ballon, onder de stolp
    k = 0
    while k < n:
        x, y = 50 + rnd.random() * 200, 45 + rnd.random() * 150
        if (x - 150) ** 2 + (y - 130) ** 2 > (r + 8) ** 2:
            o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="#2563eb"/>'; k += 1
    return svg(o, 300, 240)
def f_wand():
    o = '<rect width="600" height="210" fill="#fff"/>'
    o += '<rect x="0" y="0" width="300" height="210" fill="#fef2f2"/>' + t(120, 30, 'binnen de ballon', '#b91c1c', 'middle', 13) + t(470, 30, 'buiten de ballon', '#2563eb', 'middle', 13)
    o += '<path d="M300 30 Q312 110 300 190" stroke="#b91c1c" stroke-width="8" fill="none"/>'
    o += pijl(308, 100, 470, 100, '#b91c1c', 2.5) + t(400, 88, 'F', '#b91c1c', 'middle', 16) + t(400, 125, 'van binnen: groot', '#b91c1c', 'middle', 12)
    o += pijl(304, 140, 250, 140, '#2563eb', 2.5) + t(262, 130, 'F', '#2563eb', 'middle', 16) + t(240, 165, 'van buiten: klein', '#2563eb', 'middle', 12)
    o += t(300, 205, 'een stukje wand van de ballon', INK, 'middle', 12)
    return svg(o, 600, 210)

# ------------------------------------------------------------------ inhoud per deel
r1 = NIV('Vanaf het 3de jaar') + f'''{kader('Ken dit · Omzetten', '<ul><li>Reken altijd in <b>SI-eenheden</b>: m, kg, s, N, Pa, J, W.</li><li>Lengte: 1 km = 1000 m · 1 m = 100 cm = 1000 mm.</li><li>Oppervlakte: 1 m² = 100 cm · 100 cm = <b>10 000 cm²</b>. Volume: 1 m³ = <b>1 000 000 cm³</b> = 1000 L.</li><li>Tijd: 1 h = 60 min = 3600 s. Snelheid: van km/h naar m/s deel je door 3,6.</li></ul>')}
{tab(['Van', 'Naar', 'Hoe?', 'Voorbeeld'], [['cm', 'm', ': 100', '35 cm = 0,35 m'], ['cm²', 'm²', ': 10 000', '25 cm² = 0,0025 m²'], ['cm³', 'm³', ': 1 000 000', '500 cm³ = 0,000 5 m³'], ['g', 'kg', ': 1000', '250 g = 0,250 kg'], ['min', 's', '· 60', '2,5 min = 150 s'], ['km/h', 'm/s', ': 3,6', '72 km/h = 20 m/s']])}'''
r2 = NIV('Vanaf het 3de jaar') + f'''{kader('Ken dit · Zo noteer je een vraagstuk', '<ol><li><b>Gegeven en gevraagd</b>, alles in SI-eenheden.</li><li><b>Formule</b> met letters, eventueel omgevormd.</li><li><b>Invullen</b>: schrijf bij <b>elk getal</b> de <b>eenheid</b>. Bv. F = m · g = 2,5 kg · 9,81 N/kg = 24,525 N.</li><li><b>Afronden</b> pas op het einde: zoveel beduidende cijfers als het gegeven met de minste. Bv. 24,525 N ≈ 25 N (2,5 kg heeft 2 beduidende cijfers). Bij een heel groot of heel klein getal gebruik je de wetenschappelijke notatie: 3 470 000 J ≈ 3,5 · 10⁶ J.</li></ol><p>Bij een redeneervraag (wat gebeurt er als …?) mag je zonder eenheden rekenen.</p>')}
{kader('Ken dit · Wetenschappelijke notatie', '<ul><li>Eén cijfer (niet 0) voor de komma, maal een macht van 10: 2500 = 2,5 · 10³ en 0,004 = 4 · 10⁻³.</li><li>Vermenigvuldigen: tel de exponenten op. 10³ · 10⁴ = 10⁷.</li><li>Delen: trek de exponenten af. 10⁸ : 10³ = 10⁵.</li><li>Voorvoegsels: k = 10³, M = 10⁶, m = 10⁻³, μ = 10⁻⁶, n = 10⁻⁹.</li></ul>')}
<p>Op je rekenmachine tik je 2,5 · 10³ in met de toets <b>EXP</b> of <b>×10ˣ</b>: 2,5 EXP 3. Tik niet "× 10 EXP 3": dan reken je met 10⁴.</p>'''
r3 = NIV('Vanaf het 3de jaar') + f'''{kader('Ken dit · Omvormen met de balans', '<ul><li>Een formule is een <b>balans</b>: wat je links doet, doe je ook rechts.</li><li>Staat de gezochte grootheid in een <b>product</b>? Deel beide kanten door de andere factor.</li><li>Staat ze in een <b>noemer</b>? Vermenigvuldig eerst beide kanten met de noemer.</li><li>Vorm altijd <b>eerst</b> om, met letters. Vul pas daarna getallen in.</li></ul>')}
{tab(['Formule', 'Gezocht', 'Stap', 'Resultaat'], [['F = m · g', 'm', 'deel beide kanten door g', 'm = F / g'], ['p = F / A', 'F', 'vermenigvuldig beide kanten met A', 'F = p · A'], ['p = F / A', 'A', 'eerst · A, dan : p', 'A = F / p'], ['v = Δx / Δt', 'Δt', 'eerst · Δt, dan : v', 'Δt = Δx / v']])}
{tool('formuleredeneertool.html', 'Oefen omvormen in de tool Formules omvormen')}'''
r4 = NIV('Vanaf het 3de jaar') + f'''{ladder('Een rekenvraagstuk in zes stappen', [('Gegeven:', 'schrijf elke grootheid met haar symbool en eenheid. Zet om naar SI.'), ('Gevraagd:', 'welke grootheid zoek je? In welke eenheid?'), ('Formule:', 'welk verband koppelt het gegeven aan het gevraagde?'), ('Omvormen:', 'zet de gezochte grootheid alleen, met letters.'), ('Invullen:', 'vul getallen <b>met eenheden</b> in en reken uit.'), ('Controleren:', 'klopt de eenheid? Is de grootte logisch? Rond af.')])}
<p>Waarom zo uitgebreid? Bij een makkelijke opgave lijkt het overbodig. Bij een moeilijke opgave voorkomt het dat je verdwaalt: je ziet altijd waar je bent.</p>'''
r5 = NIV('Vanaf het 4de jaar') + f'''{kader('Ken dit · Kwadraten, wortels en breuken', '<ul><li>Kwadraat: 3² = 9, (0,2)² = 0,04, (2 · 10³)² = 4 · 10⁶.</li><li>Een getal kleiner dan 1 in het kwadraat wordt <b>kleiner</b>: 0,5² = 0,25.</li><li>Wortel: √16 = 4 en √(4 · 10⁶) = 2 · 10³. Controleer: (2 · 10³)² = 4 · 10⁶.</li><li>Delen door een breuk = vermenigvuldigen met het omgekeerde: 6 : ½ = 6 · 2 = 12.</li><li>Breuken optellen: zelfde noemer. ⅙ + ⅓ = ⅙ + 2/6 = 3/6 = ½.</li></ul>')}
{tab(['Opgave', 'Fout', 'Juist'], [['(3 · 10⁴)²', '3 · 10⁸', '9 · 10⁸'], ['√(9 · 10⁻⁶)', '3 · 10⁻⁶', '3 · 10⁻³'], ['1/6 + 1/3', '2/9', '1/2'], ['12 : 0,5', '6', '24']])}'''
r6 = NIV('Instap in het 3de jaar, uitgebreid vanaf het 4de jaar') + f'''{kader('Ken dit · Twee situaties vergelijken', '<ul><li>Schrijf de formule voor <b>beide</b> situaties.</li><li>Deel de twee formules door elkaar.</li><li><b>Schrap</b> wat in beide situaties gelijk is.</li><li>Wat overblijft, geeft de verhouding: "2 keer zo groot", "4 keer zo klein" …</li></ul>')}
<p>Zo hoef je de getallen niet te kennen. Je ziet meteen welke grootheden ertoe doen.</p>
{kader('Instap 3de jaar · Wat als …?', '<ul><li>F<sub>z</sub> = m · g. Op de maan is de zwaarteveldsterkte 6 keer kleiner. De massa blijft gelijk, dus de zwaartekracht is 6 keer kleiner.</li><li>F<sub>v</sub> = k · Δl. Dezelfde veer rekt 3 keer verder uit, dus de veerkracht is 3 keer groter.</li><li>v = Δx / Δt. Dezelfde afstand in de helft van de tijd, dus de snelheid is 2 keer groter.</li></ul>')}'''
r7 = NIV('Vanaf het 4de jaar') + f'''{kader('Ken dit · Schatten', '<ul><li>Rond af tot een makkelijk getal: g ≈ 10 N/kg, π ≈ 3, 4186 ≈ 4000.</li><li>Reken met machten van 10 en zie de <b>grootteorde</b>.</li><li>Gebruik schatten bij meerkeuzevragen en om je eigen uitkomst te controleren.</li><li>Bij een berekening waar een exact antwoord gevraagd wordt, reken je met de echte waarde (g = 9,81 N/kg).</li></ul>')}'''
r8 = NIV('Vanaf het 4de jaar') + f'''<p>Een ballon zit onder een stolp. Je pompt de lucht onder de stolp weg. De ballon wordt groter. Waarom?</p>
<div style="display:flex;gap:12px;flex-wrap:wrap">{figuur(f_stolp(False), 'Voor het wegpompen: veel deeltjes buiten de ballon.')}{figuur(f_stolp(True), 'Na het wegpompen: binnen evenveel deeltjes, buiten veel minder.')}</div>
{ladder('De verklaringsladder', [('Waarneming:', 'wat zie je? (de ballon wordt groter)'), ('Deeltjes:', 'wat gebeurt er met de deeltjes binnen en buiten? (buiten minder deeltjes, binnen evenveel)'), ('Druk:', 'wat doet dat met de druk binnen en buiten? (buiten minder botsingen per seconde op de wand: lagere druk; binnen dezelfde druk)'), ('Krachten:', 'welke krachten werken op een stukje wand? (de kracht van binnen is groter dan die van buiten: F = p · A)'), ('Gevolg:', 'wat gebeurt er, en wanneer stopt het? (de wand gaat naar buiten tot binnen en buiten weer in evenwicht zijn)')])}
{figuur(f_wand(), 'Stap 4: twee krachten op hetzelfde stukje wand. Beide pijlen beginnen op de wand. De grootste kracht bepaalt waar de wand naartoe gaat.')}
{kader('Ken dit · Woorden per trede', '<ul><li><b>Deeltjes</b>: aantal, botsen, sneller of trager bewegen.</li><li><b>Druk</b>: groter, kleiner, binnen, buiten (in Pa). Druk is <b>geen</b> kracht.</li><li><b>Kracht</b>: op een oppervlak, binnen naar buiten of buiten naar binnen (in N).</li><li>Niet gebruiken: "zuigen", "de druk duwt", "de deeltjes worden groter".</li></ul>')}'''
r9 = NIV('In het 5de jaar') + f'''{kader('Ken dit · Rekenen met letters tot het einde', '<ul><li>Schrijf elke formule met <b>letters</b>. Zet ze gelijk of vul de ene in de andere in (<b>substitutie</b>).</li><li>Werk de formule uit tot de gezochte grootheid alleen staat.</li><li>Kijk naar die formule: welke grootheden vallen weg? Van welke hangt het antwoord af?</li><li>Vul pas op het einde getallen in.</li></ul>')}
<p>Voordeel: je ziet <b>waarom</b> een antwoord zo is. Bij de vrije val valt de massa weg: v = √(2 · g · h). Een zware en een lichte bal komen dus even snel beneden (zonder luchtweerstand). Met getallen zie je dat niet.</p>'''
r10 = NIV('Instap in het 3de jaar (recht en omgekeerd evenredig), kwadratisch vanaf het 4de jaar, uitgebreid in het 5de jaar') + f'''{kader('Ken dit · Evenredigheid', '<ul><li><b>Recht evenredig</b> (y = k · x): x × 2 → y × 2.</li><li><b>Omgekeerd evenredig</b> (y = k / x): x × 2 → y : 2.</li><li><b>Kwadratisch</b> (y = k · x²): x × 2 → y × 4.</li><li><b>Omgekeerd kwadratisch</b> (y = k / x²): x × 2 → y : 4. Zo werken de coulombkracht en het veld van een puntlading.</li></ul>')}
{tab(['Formule', 'Wat verandert?', 'Gevolg'], [['F<sub>z</sub> = m · g (3de jaar)', 'm × 2', 'F<sub>z</sub> × 2'], ['Δt = Δx / v (3de jaar)', 'v × 2, zelfde Δx', 'Δt : 2'], ['F = k · Q₁ · Q₂ / r²', 'r × 3', 'F : 9'], ['E<sub>kin</sub> = ½ · m · v²', 'v × 2', 'E<sub>kin</sub> × 4'], ['p = F / A', 'A × 2', 'p : 2'], ['E = k · Q / r²', 'Q × 2 en r × 2', 'E × 2 : 4 = E : 2']])}'''
r11 = NIV('In het 5de jaar · uitdaging') + f'''{kader('Eerst zonder formule', '<ul><li><b>Zone kiezen</b>: teken in een paar punten de zin van de twee velden. Gelijke tekens: het veld kan alleen nul zijn tussen de ladingen. Tegengestelde tekens: buiten, aan de kant van de kleinste lading.</li><li><b>Verhouding</b>: <span class="fm">E = <span class="fr"><span>k · |Q|</span><span>r²</span></span></span>. Is Q₁ 4 keer zo groot als Q₂, dan moet het punt 2 keer zo ver van Q₁ liggen; bij 9 keer: 3 keer zo ver.</li><li><b>Afstand opdelen</b>: tussen de ladingen is r₁ + r₂ = d; buiten is r₁ − r₂ = d. Verdeel d in de gevonden verhouding.</li></ul>')}
{tab(['Q₁ / Q₂', '1', '4', '9', '16', '3'], [['r₁ / r₂', '1', '2', '3', '4', '√3 ≈ 1,73']])}
{ladder('Waar is de kracht of het veld nul?', [('Schets:', 'teken de twee ladingen op een as. Noem de afstand tussen de ladingen d en de gezochte afstand x.'), ('Zone:', 'kies de zone waar de twee bijdragen een <b>tegengestelde zin</b> hebben. Bij gelijke tekens: tussen de ladingen. Bij tegengestelde tekens: buiten, aan de kant van de <b>kleinste</b> lading.'), ('Gelijkstellen:', 'k · Q₁ / x² = k · Q₂ / (d − x)², met letters. Schrap k.'), ('Wortel:', 'trek aan beide kanten de wortel: √Q₁/x = √Q₂/(d − x). Nu is het een eerstegraadsvergelijking.'), ('Oplossen en controleren:', 'los op naar x. Ligt het punt in de gekozen zone? Ligt het dichter bij de kleinste lading?')])}
<p>Met de wortel vermijd je een vierkantsvergelijking. Dat werkt omdat beide kanten positief zijn.</p>'''
r12 = NIV('3de tot 5de jaar') + f'''<p>Elke soort vraag heeft een eigen ladder: vaste stappen in een vaste volgorde. De laatste stap is altijd <b>controleren</b>.</p>
{tab(['Soort vraag', 'Ladder'], [
 ['Krachten en beweging', 'kies het voorwerp → teken alle krachten (soort, aangrijpingspunt) → resulterende kracht → wat doet de beweging (traagheid)? → controle'],
 ['Rekenvraagstuk', 'gegeven (SI) → gevraagd → formule → omvormen in letters → invullen met eenheden → controle'],
 ['Verklaren met deeltjes', 'waarneming → deeltjes binnen en buiten → druk → krachten op de wand → gevolg en nieuw evenwicht'],
 ['Energie', 'baken het systeem af → energie bij het begin → energie op het einde → wat ging naar buiten? → energiebalans of rendement'],
 ['Elektrische schakeling', 'serie of parallel? → wat is gelijk (stroom of spanning)? → substitutieweerstand → totale stroom → terug verdelen → controle met de bronspanning'],
 ['Optica', 'welke middenstoffen of waar staat het voorwerp? → normaal of hoofdstralen tekenen → regel toepassen → snijpunt → kenmerken van het beeld'],
 ['Rechterhandregel', 'wat beweegt (stroom of lading, + of −)? → zin van het magnetisch veld → hand plaatsen → zin van de kracht → controle: loodrecht'],
 ['Inductie (Lenz)', 'wat verandert er aan de flux? → de inductiestroom werkt die verandering tegen → pool van de spoel → zin van de stroom → gevolg (remmen)'],
 ['Grafiek lezen', 'assen en eenheden → vorm (stijgend, horizontaal, rechte) → betekenis van de helling of de oppervlakte → koppelen aan de situatie'],
 ['Een proef', 'onderzoeksvraag → wat verander je, wat meet je, wat houd je gelijk? → verwachting → resultaat → besluit']])}'''

DELEN = [('Eenheden omzetten', r1), ('Machten van 10 en wetenschappelijke notatie', r2), ('Een formule omvormen', r3), ('Een rekenvraagstuk in zes stappen', r4),
         ('Rekenfit: kwadraten, wortels en breuken', r5), ('Twee situaties vergelijken', r6), ('Schatten met afgeronde getallen', r7), ('Verklaren met deeltjes: de verklaringsladder', r8),
         ('Rekenen met letters tot het einde', r9), ('Evenredigheid: wat als … verdubbelt?', r10), ('Waar is de kracht of het veld nul?', r11), ('Redeneerladders voor elke soort vraag', r12)]

C_rr = dict(delen=[
 D4('Je kan alleen rekenen met grootheden in dezelfde eenheden. Daarom zet je eerst om naar SI-eenheden.',
    ('De druk van een boek', 'Een boek van 1,2 kg ligt op een tafel. Het contactoppervlak is 300 cm². Bereken de druk.',
     [('Omzetten', '300 cm² = 300 : 10 000 = 0,030 m², want 1 m² = 10 000 cm².'), ('Kracht', 'F = m · g = 1,2 kg · 9,81 N/kg = 11,8 N, want het boek duwt met zijn gewicht op de tafel.'), ('Druk', 'p = F / A = 11,8 N / 0,030 m² = 393,3 Pa.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 393,3 Pa ≈ 3,9 · 10² Pa')]),
    [('Hoeveel m² is 40 cm²?', '40 : 10 000 = 0,0040 m².'), ('Hoeveel m/s is 90 km/h?', '90 km/h = <span class="fr"><span>90</span><span>3,6</span></span> m/s = 25 m/s.')],
    ([('Hoeveel cm in 1 m?', '100')], [('Hoeveel cm² in 1 m²?', '10 000', '100'), ('72 km/h in m/s?', '20 m/s')], [('Waarom eerst omzetten?', 'formules werken met SI-eenheden')]),
    letop='1 m² is geen 100 cm², maar 10 000 cm²: je deelt twee keer door 100.'),
 D4('Heel grote en heel kleine getallen schrijf je met een macht van 10. Zo reken je er makkelijk mee.',
    ('Licht naar de maan', 'Licht gaat 3,0 · 10⁸ m/s. De maan staat 3,8 · 10⁸ m ver. Hoe lang doet het licht erover?',
     [('Formule', 'Δt = Δx / v, want v = Δx / Δt.'), ('Getallen', '3,8 : 3,0 = 1,3.'), ('Machten', '10⁸ : 10⁸ = 10⁰ = 1, want je trekt de exponenten af. Dus Δt = 1,3 s.')]),
    [('Schrijf 0,000 45 m in wetenschappelijke notatie.', '4,5 · 10⁻⁴ m.'), ('Hoeveel is (2 · 10³) · (4 · 10⁻⁵)?', '8 · 10⁻² = 0,08.')],
    ([('10³ = ?', '1000')], [('10⁻² = ?', '0,01'), ('μ = ?', '10⁻⁶')], [('10⁶ : 10² = ?', '10⁴')]),
    letop='Tik op je rekenmachine 2,5 EXP 3 voor 2,5 · 10³, niet 2,5 × 10 EXP 3.'),
 D4('Een formule is een balans: wat je aan de ene kant doet, doe je ook aan de andere kant. Zo krijg je de gezochte grootheid alleen.',
    ('Een veer', 'Een veer met veerconstante 50 N/m geeft een veerkracht van 4,0 N. Bereken de uitrekking.',
     [('Formule', 'F<sub>v</sub> = k · Δl.'), ('Omvormen', 'deel beide kanten door k: Δl = F<sub>v</sub> / k, want zo staat Δl alleen.'), ('Invullen', 'Δl = 4,0 N / 50 N/m = 0,080 m = 8,0 cm.')]),
    [('Vorm p = F / A om naar A.', 'A = F / p.'), ('Vorm E<sub>kin</sub> = ½ · m · v² om naar m.', 'm = 2 · E<sub>kin</sub> / v².')],
    ([('F = m · g, m = ?', 'F / g')], [('v = Δx / Δt, Δt = ?', 'Δx / v', 'v · Δx'), ('Wat doe je eerst bij een noemer?', 'vermenigvuldigen met de noemer')], [('Eerst omvormen of eerst invullen?', 'eerst omvormen')]),
    letop='Vul nooit getallen in voor je omgevormd hebt: zo zie je niet meer welke stap je zet.'),
 D4('Een vaste volgorde helpt je bij elk vraagstuk, ook als het moeilijk wordt.',
    ('De lift', 'Een lift met 600 kg gaat in 15 s 30 m omhoog aan constante snelheid. Bereken het vermogen.',
     [('Gegeven', 'm = 600 kg; Δx = h = 30 m; Δt = 15 s; g = 9,81 N/kg.'), ('Gevraagd', 'het vermogen P, in W.'), ('Formule', 'P = W / Δt en W = F · Δx met F = m · g, want bij constante snelheid is de kracht gelijk aan de zwaartekracht.'),
      ('Omvormen', 'P = m · g · h / Δt.'), ('Invullen', 'P = m · g · h / Δt = 600 kg · 9,81 N/kg · 30 m / 15 s = 1,177 · 10⁴ W.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,177 · 10⁴ W ≈ 1,2 · 10⁴ W'), ('Controleren', 'J/s = W klopt; 12 kW is logisch voor een lift.')]),
    [('Welke stap vergeten leerlingen het vaakst?', 'De controle: eenheid en grootte nakijken.'), ('Waarom schrijf je bij het invullen de eenheden erbij?', 'Zo zie je of je in SI rekent en welke eenheid de uitkomst krijgt.')],
    ([('Eerste stap?', 'gegeven')], [('Wanneer zet je om naar SI?', 'bij het gegeven'), ('Laatste stap?', 'controleren')], [('Wat controleer je?', 'eenheid en grootte')])),
 D4('Bij formules met een kwadraat of een wortel gaat het vaak fout in het rekenwerk, niet in de fysica. Oefen dat apart.',
    ('Rekenen met een kwadraat', 'Een auto van 1200 kg rijdt 20 m/s. Bereken de kinetische energie.',
     [('Formule', 'E<sub>kin</sub> = ½ · m · v².'), ('Kwadraat eerst', 'v² = 20² = 400, want het kwadraat hoort alleen bij v.'), ('Uitrekenen', 'E<sub>kin</sub> = ½ · 1200 kg · 400 m²/s² = 2,4 · 10⁵ J.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 2,4 · 10⁵ J')]),
    [('Hoeveel is (4 · 10⁻³)²?', '16 · 10⁻⁶ = 1,6 · 10⁻⁵.'), ('Hoeveel is √(2,5 · 10⁵)?', '√(25 · 10⁴) = 5 · 10² = 500.')],
    ([('5² = ?', '25')], [('0,1² = ?', '0,01', '0,2'), ('√(10⁶) = ?', '10³')], [('6 : ½ = ?', '12')]),
    letop='Bij ½ · m · v² neem je alleen v in het kwadraat, niet m · v.'),
 D4('Vergelijk je twee situaties, dan schrap je wat gelijk blijft. Zo zie je meteen wat het verschil maakt.',
    ('Twee schoenen in de sneeuw', 'Dezelfde persoon staat op gewone schoenen (oppervlakte 300 cm²) en op sneeuwschoenen (oppervlakte 1500 cm²). Hoeveel keer kleiner is de druk op de sneeuwschoenen?',
     [('Twee formules', 'p<sub>1</sub> = F / A<sub>1</sub> en p<sub>2</sub> = F / A<sub>2</sub>.'), ('Delen', 'p<sub>2</sub> / p<sub>1</sub> = A<sub>1</sub> / A<sub>2</sub>, want F is in beide situaties gelijk en valt weg.'), ('Uitrekenen', '300 / 1500 = 1/5: de druk is 5 keer kleiner.')]),
    [('Een fietser rijdt 3 keer zo snel. Hoeveel keer groter wordt zijn kinetische energie?', '9 keer: E<sub>kin</sub> hangt af van v².'), ('Welke grootheid schrap je bij twee voorwerpen die van dezelfde hoogte vallen?', 'g en h; alleen de massa kan verschillen.')],
    ([('Wat schrap je?', 'wat gelijk blijft')], [('A × 2 → p?', 'p : 2'), ('v × 2 → E<sub>kin</sub>?', '× 4', '× 2')], [('Waarom werkt schrappen?', 'het staat boven en onder de breukstreep')])),
 D4('Schatten met ronde getallen toont je de grootteorde. Zo kies je sneller bij meerkeuze en zie je fouten in je eigen berekening.',
    ('Meerkeuze met schatten', 'Hoe groot is de zwaartekracht op een kind van 32 kg? A. 3,3 N   B. 31 N   C. 314 N   D. 3140 N',
     [('Afronden', 'g ≈ 10 N/kg, m ≈ 30 kg.'), ('Schatten', 'F ≈ 30 · 10 = 300 N.'), ('Kiezen', 'het enige antwoord rond 300 N is C (32 · 9,81 = 314 N).')]),
    [('Schat de energie om 2,0 kg water 50 °C op te warmen (c ≈ 4000 J/(kg · °C)).', '≈ 4000 · 2 · 50 = 4 · 10⁵ J.'), ('Je berekent dat een auto 2,5 · 10⁴ m/s rijdt. Wat besluit je?', 'Dat kan niet (90 000 km/h): er zit een fout in je berekening, wellicht in de eenheden.')],
    ([('g ≈ ?', '10 N/kg')], [('Wanneer schat je?', 'bij meerkeuze en ter controle'), ('Is schatten slordig?', 'nee, een bewuste stap')], [('Wanneer reken je exact?', 'als een exacte uitkomst gevraagd is')]),
    letop='Bij een vraagstuk waar een exacte uitkomst gevraagd wordt, reken je met 9,81 N/kg. Schatten is een controle, geen vervanging.'),
 D4('Een verklaring met deeltjes gebeurt op verschillende niveaus: deeltjes, druk en krachten. Houd die niveaus uit elkaar en zet ze in een vaste volgorde.',
    ('De chipszak in het vliegtuig', 'Een dichte chipszak wordt bol in een vliegtuig op grote hoogte. De luchtdruk in de cabine is lager dan op de grond. Verklaar met de ladder.',
     [('Waarneming', 'de zak wordt bol.'), ('Deeltjes', 'in de zak blijven evenveel deeltjes; in de cabine zijn er minder deeltjes per m³.'), ('Druk', 'buiten de zak botsen minder deeltjes per seconde op de wand: lagere druk buiten; binnen blijft de druk gelijk.'),
      ('Krachten', 'F = p · A: op elk stukje wand is de kracht van binnen groter dan die van buiten.'), ('Gevolg', 'de wand gaat naar buiten tot de druk binnen weer gelijk is aan die buiten.')]),
    [('Zoek de fout: "De lage druk buiten zuigt de ballon groter."', 'Lage druk zuigt niet. Binnen is de druk groter, dus is de kracht van binnen op de wand groter dan die van buiten.'), ('Zoek de fout: "Door het wegpompen worden de deeltjes in de ballon groter."', 'De deeltjes veranderen niet. Ze blijven even groot; de ruimte tussen de deeltjes in de ballon wordt groter.')],
    ([('Druk = kracht?', 'nee')], [('Welke trede na de deeltjes?', 'druk'), ('Zuigt lage druk?', 'nee', 'ja')], [('Wanneer stopt de ballon met groeien?', 'als binnen en buiten in evenwicht zijn')]),
    letop='"Zuigen" bestaat niet in de fysica. Op een wand is de kracht van de kant met de grootste druk het grootst. Druk zelf is geen kracht: F = p · A.'),
 D4('Werk je tot het einde met letters, dan zie je van welke grootheden het antwoord afhangt, en welke wegvallen.',
    ('Hangende bolletjes', 'Twee gelijke bolletjes met dezelfde lading Q hangen aan draden. Ze stoten elkaar af tot hun afstand r is. De coulombkracht is in evenwicht met de horizontale component van de spankracht. Druk Q uit met letters als je weet dat F<sub>C</sub> = m · g · tan α.',
     [('Formules', 'F<sub>C</sub> = k · Q² / r² en F<sub>C</sub> = m · g · tan α.'), ('Gelijkstellen', 'k · Q² / r² = m · g · tan α, want beide geven dezelfde kracht.'), ('Omvormen', 'Q² = m · g · tan α · r² / k, dus Q = r · √(m · g · tan α / k).'),
      ('Kijken', 'Q is recht evenredig met r: dubbele afstand bij dezelfde hoek betekent dubbele lading.')]),
    [('Een bal valt van een hoogte h zonder luchtweerstand. Leid af: v = √(2 · g · h). Hangt v af van de massa?', 'm · g · h = ½ · m · v², m valt weg: v = √(2 · g · h). Nee.'), ('Een proton wordt versneld door een spanning. Leid een formule af voor zijn snelheid.', 'Q · U = ½ · m · v², dus v = √(2 · Q · U / m).')],
    ([('Wanneer vul je getallen in?', 'op het einde')], [('Wat is substitutie?', 'een formule in een andere invullen'), ('Wat zie je met letters?', 'van welke grootheden het antwoord afhangt')], [('Hangt v bij de vrije val af van m?', 'nee')]),
    letop='Schrijf geen tussenuitkomsten in getallen op. Elke afronding onderweg maakt je eindantwoord minder nauwkeurig.'),
 D4('Uit de vorm van een formule zie je meteen hoe een grootheid verandert, zonder te rekenen.',
    ('Het veld van een puntlading', 'Een proeflading staat op 20 cm van een puntlading. Je verplaatst ze naar 60 cm. Hoe verandert de veldsterkte?',
     [('Formule', 'E = k · Q / r²: omgekeerd kwadratisch in r.'), ('Factor', 'r × 3, want 60 / 20 = 3.'), ('Gevolg', 'E : 3² = E : 9.')]),
    [('De lading van een puntlading verdubbelt en de afstand verdubbelt ook. Wat gebeurt er met de veldsterkte?', 'E × 2 : 4 = E : 2: de veldsterkte halveert.'), ('Bij een weerstand verdubbelt de spanning. Wat gebeurt er met de stroomsterkte?', 'Ook × 2: I = U / R is recht evenredig met U.')],
    ([('y = k · x, x × 2?', 'y × 2')], [('y = k / x², x × 2?', 'y : 4', 'y : 2'), ('y = k · x², x × 3?', 'y × 9')], [('Coulomb: r : 2?', 'F × 4')])),
 D4('Waar twee ladingen elkaars werking opheffen, zijn twee krachten even groot en tegengesteld. Met letters en een wortel los je dat netjes op.',
    ('Twee positieve ladingen', 'Lading Q₁ (+9,0 nC) ligt op 0 cm en lading Q₂ (+1,0 nC) op 40 cm. Waar tussen de ladingen is het veld nul?',
     [('Zone', 'gelijke tekens: tussen de ladingen, dichter bij de kleinste lading Q₂.'), ('Gelijkstellen', 'k · Q₁ / x² = k · Q₂ / (d − x)²; k valt weg.'), ('Wortel', '√Q₁/x = √Q₂/(d − x), dus 3 / x = 1 / (0,40 − x), want √9 = 3 en √1 = 1.'),
      ('Oplossen', '3 · (0,40 − x) = x, dus 1,2 = 4x en x = 0,30 m.'), ('Controle', '30 cm van Q₁, 10 cm van Q₂: dichter bij de kleinste lading. Klopt.')]),
    [('Waarom mag je de wortel trekken aan beide kanten?', 'Omdat beide kanten positief zijn: zo blijft de gelijkheid behouden.'), ('Lading Q₁ (+4,0 μC) ligt op 0 m en lading Q₂ (+1,0 μC) op 0,30 m. Waar is de kracht op een proeflading nul?', '2 / x = 1 / (0,30 − x), dus x = 0,20 m.')],
    ([('Gelijke tekens: punt waar?', 'tussen de ladingen')], [('Tegengestelde tekens: punt waar?', 'buiten, bij de kleinste lading', 'tussen de ladingen'), ('Wat valt weg?', 'k')], [('Waarom de wortel?', 'geen vierkantsvergelijking nodig')]),
    letop='Ligt je antwoord buiten de zone die je koos, dan klopt de zone of de berekening niet. Controleer altijd.'),
 D4('Voor elke soort vraag bestaat een vaste ladder. Leer de ladder, dan weet je altijd waar je moet beginnen.',
    ('Een lamp in serie met de ladder', 'Waarom brandt een lamp zwakker als je er een tweede, gelijke lamp in serie bij zet? Gebruik de ladder van de schakeling.',
     [('Serie of parallel?', 'serie: er is maar één weg voor de stroom.'), ('Wat is gelijk?', 'de stroom is overal even groot, want de lading kan nergens anders heen.'), ('Vervangingsweerstand', 'twee gelijke weerstanden in serie: R wordt 2 keer zo groot.'),
      ('Totale stroom', 'I = U / R: bij dezelfde bronspanning wordt de stroom 2 keer zo klein.'), ('Controle', 'over elke lamp staat nu de helft van de spanning: samen weer de bronspanning. Minder stroom en minder spanning per lamp: de lamp brandt zwakker.')]),
    [('Welke ladder gebruik je voor "waarom wordt een lamp zwakker als je een tweede lamp in serie zet?"', 'De ladder van de elektrische schakeling.'), ('Welke stap komt bij elke ladder als laatste?', 'Controleren.')],
    ([('Laatste stap van elke ladder?', 'controleren')], [('Ladder bij krachten en beweging: eerste stap?', 'het voorwerp kiezen'), ('Rechterhandregel: wat bepaal je eerst?', 'wat beweegt: stroom of lading, + of −')], [('Waarom een ladder?', 'je weet altijd waar je begint')]))],
 uitd=[('Uitdaging · Een duikklok', 'Een omgekeerde glazen pot met lucht wordt in een aquarium naar beneden geduwd. Het water komt een stukje in de pot. Verklaar met de verklaringsladder. Bereken daarna de druk van de lucht in de pot op 0,50 m diepte (luchtdruk 1,013 · 10⁵ Pa).',
        [('Deeltjes', 'evenveel luchtdeeltjes in de pot, maar het water duwt het volume kleiner.'), ('Druk', 'dieper is de waterdruk groter; de lucht wordt samengedrukt tot de druk binnen gelijk is aan de druk van het water.'),
         ('Krachten', 'op het wateroppervlak in de pot zijn de kracht van de lucht en die van het water in evenwicht.'), ('Berekening', 'p = p<sub>0</sub> + ρ · g · h = 1,013 · 10⁵ Pa + 1000 kg/m³ · 9,81 N/kg · 0,50 m = 1,062 · 10⁵ Pa.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 4: 1,062 · 10⁵ Pa')],
        'De lucht in de pot heeft dezelfde druk als het water op die diepte: 1,062 · 10⁵ Pa.', 'Doorloop eerst de ladder: deeltjes, druk, krachten, gevolg. Gebruik dan p<sub>tot</sub> = p<sub>lucht</sub> + ρ · g · h.'),
       ('Uitdaging · Remweg met letters', 'Een auto remt met een constante remkracht tot stilstand. Leid met letters af hoe de remweg afhangt van de beginsnelheid. Hoeveel keer langer is de remweg bij 50 km/h dan bij 30 km/h?',
        [('Energie', 'de kinetische energie wordt arbeid van de remkracht: ½ · m · v² = F<sub>rem</sub> · Δx.'), ('Omvormen', 'Δx = m · v² / (2 · F<sub>rem</sub>): kwadratisch in v.'), ('Vergelijken', '(50 / 30)² = 2,8: de remweg is 2,8 keer langer.')],
        'De remweg is evenredig met v²: 2,8 keer langer.', 'Stel de energie gelijk aan de arbeid. Kijk dan naar de vorm.'),
       ('Uitdaging · Veld nul bij tegengestelde ladingen', 'Lading Q₁ (+8,0 nC) ligt op 0 m en lading Q₂ (−2,0 nC) op 0,30 m. Waar op de x-as is het veld nul?',
        [('Zone', 'tegengestelde tekens: buiten de ladingen, aan de kant van de kleinste lading, dus rechts van Q₂ (x > 0,30 m).'), ('Gelijkstellen', 'k · 8,0 / x² = k · 2,0 / (x − 0,30)².'),
         ('Wortel', '√8,0 / x = √2,0 / (x − 0,30), en √8,0 = 2 · √2,0, dus 2 / x = 1 / (x − 0,30).'), ('Oplossen', '2x − 0,60 = x, dus x = 0,60 m.')],
        'Het veld is nul in x = 0,60 m, rechts van Q₂.', None)],
 begrip=[('SI-eenheden', 'm, kg, s en de eenheden die ervan afgeleid zijn'), ('wetenschappelijke notatie', 'één cijfer voor de komma maal een macht van 10'), ('omvormen', 'een formule herschrijven tot de gezochte grootheid alleen staat'),
         ('substitutie', 'een formule invullen in een andere formule'), ('schrappen', 'een grootheid die boven en onder de breukstreep staat, wegdelen'), ('recht evenredig', 'x × 2 → y × 2'),
         ('omgekeerd evenredig', 'x × 2 → y : 2'), ('grootteorde', 'de macht van 10 van een uitkomst'), ('verklaringsladder', 'waarneming → deeltjes → druk → krachten → gevolg'), ('redeneerladder', 'vaste stappen in een vaste volgorde voor één soort vraag')])

rr_doelen = ['eenheden omzetten naar SI, ook oppervlakte en volume (3de jaar);', 'rekenen met machten van 10 en de wetenschappelijke notatie (3de jaar);', 'een formule omvormen voor je invult (3de jaar);',
             'een rekenvraagstuk oplossen in zes stappen (3de jaar);', 'rekenen met kwadraten, wortels en breuken (4de jaar);', 'twee situaties vergelijken door te schrappen (instap 3de jaar, 4de jaar);',
             'een uitkomst schatten met afgeronde getallen (4de jaar);', 'een verschijnsel verklaren met deeltjes, druk en krachten, in de juiste volgorde (4de jaar);',
             'met letters rekenen tot het einde en substitueren (5de jaar);', 'met evenredigheid voorspellen hoe een grootheid verandert (instap 3de jaar, 5de jaar);', 'het punt zoeken waar een kracht of veld nul is (5de jaar);',
             'bij elke soort vraag de juiste redeneerladder kiezen.']
rr_oef = [
 oef('opl_x', 0, 'Omzetten en wetenschappelijke notatie', '<ol class="deelvragen" type="a"><li>350 cm² in m²</li><li>2,5 L in m³</li><li>54 km/h in m/s</li><li>Schrijf 0,000 072 m in wetenschappelijke notatie.</li></ol>',
     [('a', '0,035 m²'), ('b', '2,5 · 10⁻³ m³'), ('c', '15 m/s'), ('d', '7,2 · 10⁻⁵ m')], '1 m² = 10 000 cm²; 1 m³ = 1000 L.'),
 oef('opl_x', 0, 'Omvormen', 'Vorm om naar de gevraagde grootheid.<ol class="deelvragen" type="a"><li>p = ρ · g · h, naar de hoogte (h)</li><li>P = E / Δt, naar Δt</li><li>E<sub>kin</sub> = ½ · m · v², naar de snelheid (v)</li><li>F = k · Q₁ · Q₂ / r², naar r</li></ol>',
     [('a', 'h = p / (ρ · g)'), ('b', 'Δt = E / P'), ('c', 'v = √(2 · E<sub>kin</sub> / m)'), ('d', 'r = √(k · Q₁ · Q₂ / F)')], 'Bij een kwadraat trek je op het einde de wortel.'),
 oef('opl_x', 0, 'Rekenfit', '<ol class="deelvragen" type="a"><li>(3 · 10⁴)²</li><li>√(9 · 10⁻⁶)</li><li>1/6 + 1/3</li><li>12 : 0,5</li></ol>', [('a', '9 · 10⁸'), ('b', '3 · 10⁻³'), ('c', '1/2'), ('d', '24')], 'Kwadraat en wortel: ook op de macht van 10.'),
 oef('opl_x', 0, 'Vergelijken en evenredigheid', '<ol class="deelvragen" type="a"><li>De oppervlakte onder een kist wordt 3 keer kleiner. Wat gebeurt er met de druk?</li><li>De snelheid van een bal halveert. Wat gebeurt er met de kinetische energie?</li><li>De afstand tussen twee ladingen wordt 4 keer zo klein. Wat gebeurt er met de coulombkracht?</li></ol>',
     [('a', '3 keer groter'), ('b', '4 keer kleiner'), ('c', '16 keer groter')], 'Kijk naar de vorm van de formule.'),
 oef('opl_x', 0, 'Tekenen: deeltjes en krachten bij de zuignap', 'Een zuignap kleeft op een tegel. Teken (a) de luchtdeeltjes binnen en buiten de zuignap en (b) de krachten van de lucht op de zuignap, met dunne pijlen. Verklaar daarna met de verklaringsladder.',
     [('a', 'onder de zuignap bijna geen deeltjes, buiten veel'), ('b', 'grote kracht van buiten naar de tegel toe, bijna geen kracht van binnen'), ('Ladder', 'minder deeltjes onder de zuignap → lagere druk → kracht van buiten groter → zuignap wordt tegen de tegel gedrukt')],
     'De lucht buiten oefent een grotere kracht uit op de zuignap dan de lucht eronder; er zuigt niets.'),
 oef('opl_x', 0, 'Tekenen: zoek het punt', 'Teken op ruitjes een as met lading Q₁ (+4,0 μC) op 0 hokjes en lading Q₂ (+1,0 μC) op 6 hokjes (1 hokje ≙ 5 cm). Duid de zone aan waar het veld nul kan zijn, en bereken de plaats.',
     [('Zone', 'tussen de ladingen, dichter bij Q₂'), ('Wortel', '2 / x = 1 / (0,30 − x)'), ('Plaats', 'x = 0,20 m = 4 hokjes van Q₁')], 'Het veld is nul op 4 hokjes van Q₁.'),
]
rr_sam = '''<p><b>3de jaar</b>: eerst omzetten naar SI · rekenen met machten van 10 · eerst omvormen, dan invullen · het vraagstuk in zes stappen.</p>
<p><b>4de jaar</b>: rekenfit (kwadraten, wortels, breuken) · vergelijken door te schrappen · schatten met ronde getallen · de verklaringsladder: waarneming → deeltjes → druk → krachten → gevolg.</p>
<p><b>5de jaar</b>: letters tot het einde · evenredigheid · veld of kracht nul: zone → gelijkstellen → wortel → oplossen → controle.</p>
<p><b>Altijd</b>: kies de juiste redeneerladder en eindig met controleren.</p>'''

pagina('cursus-rekenen-redeneren.html', 'Fysica 3de tot 5de jaar · Bij alle hoofdstukken', 'Rekenen en redeneren in de fysica',
       'Dit boekje gebruik je naast je cursus, drie jaar lang. Elk deel is één vaardigheid. In je cursus verwijst een pictogram 🧮 naar het deel dat je nodig hebt. Deel 1 tot 4 heb je nodig vanaf het 3de jaar, deel 5 tot 8 vanaf het 4de jaar, deel 9 tot 11 in het 5de jaar. Van deel 6 en deel 10 is er al een instap in het 3de jaar.' + INTRO_EXTRA,
       LDh(rr_doelen), VKh('Rekenen met kommagetallen en breuken (wiskunde).', 'Een vergelijking oplossen met één onbekende (wiskunde).'),
       DELEN, OEFh(rr_oef, ('formuleredeneertool.html', 'Oefen omvormen in de tool Formules omvormen')), SAMh(rr_sam), C_rr)
