"""Transfer: zelfde principe, andere verpakking (LPD 1F – verbanden tussen grootheden).

Per gekozen principe één transferreeks (direct → verwoord → verstopt → valstrik) en één sorteeropdracht.
Ze komen IN DE PLAATS van een directe toepassing (zelfde nummer, zelfde plaats): er komt geen oefening bij.
Vaste vraag bovenaan de reeks: Wat verandert er? Wat blijft gelijk? Hoeveel keer?
In de leerkrachtversie: een label LPD 1F (vak .edi).
Idempotent: markers <!--transfer:N--> … <!--/transfer:N-->. Draai na de cursusbouw, vóór lettertype.py.
"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]

VAST = ('<p class="vaste-vraag"><b>Vraag je telkens af:</b> Wat verandert er? Wat blijft gelijk? Hoeveel keer?</p>')


def FR(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


LPD1F = 'LPD 1F – verbanden tussen grootheden'


def lk(tekst, kop=LPD1F):
    return f'<div class="edi"><div class="kop">{kop} (alleen voor de leerkracht)</div><p>{tekst}</p></div>'


def vast(vraag):
    return f'<p class="vaste-vraag"><b>Vraag je telkens af:</b> {vraag}</p>'


def oef(nr, titel, intro, deel, stappen, besluit, lktekst, kop=LPD1F):
    li = ''.join(f'<li>{d}</li>' for d in deel)
    st = ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen)
    return (f'<!--transfer:{nr}--><div class="oef" data-vrij="opl_{nr}">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n'
            f'  <div class="tekst">{intro}<ol class="deelvragen" type="a">{li}</ol>{lk(lktekst, kop)}</div>\n  <div class="onder" style="margin-top:8px"></div>\n'
            f'  <div class="redenering"><ol>{st}</ol><div class="besluit">{besluit}</div></div>\n</div><!--/transfer:{nr}-->')


T = {
    # ---------- Traagheid en resulterende kracht (3NW, Kracht en beweging) ----------
    'cursus-krachten-beweging.html': {
        '18': oef('18', 'Zelfde principe, andere verpakking: resulterende kracht en snelheid',
                  'Vier situaties. Ze lijken verschillend, maar achter elke situatie zit hetzelfde principe. Bereken niets: redeneer.' + VAST,
                  ['De resulterende kracht op een winkelkar is nul. Wat gebeurt er met de snelheid van de kar?',
                   'Een fietser trapt even hard vooruit als de wrijving en de lucht haar samen tegenhouden. Wordt ze sneller, trager, of blijft ze even snel?',
                   'Een trein rijdt op een recht stuk spoor. De snelheidsmeter staat al vijf minuten op 120 km/h. Hoe groot is de resulterende kracht op de trein? Hoe groot is de aandrijfkracht vergeleken met de wrijving?',
                   'Een auto neemt een bocht. De snelheidsmeter blijft op 50 km/h staan. Is de resulterende kracht op de auto nul? Leg uit.'],
                  [('a', 'F<sub>r</sub> = 0 → de snelheid verandert niet. Staat de kar stil, dan blijft ze stilstaan; rijdt ze, dan rijdt ze even snel rechtdoor (traagheid).'),
                   ('b', 'De krachten heffen elkaar op: F<sub>r</sub> = 0 → ze blijft even snel rijden.'),
                   ('c', 'De snelheid blijft gelijk (grootte én richting) → F<sub>r</sub> = 0. De aandrijfkracht is dus even groot als de wrijving.'),
                   ('d', 'Nee. De grootte van de snelheid blijft gelijk, maar de richting verandert. Een verandering van snelheid vraagt een resulterende kracht: die wijst naar de binnenkant van de bocht.')],
                  'F<sub>r</sub> = 0 ↔ de snelheid blijft gelijk in grootte én richting. Verandert de richting, dan is F<sub>r</sub> niet nul.',
                  'Transferreeks: a direct · b verwoord · c verstopt (de leerling moet zelf "snelheid constant → F<sub>r</sub> = 0" zien) · '
                  'd valstrik (de grootte blijft, de richting verandert). Typische fout bij d: "de snelheid is constant, dus F<sub>r</sub> = 0".'),
        '24': oef('24', 'Sorteren: welke situaties horen samen?',
                  'Lees de zes situaties. Je hoeft niets te berekenen. Maak groepen volgens wat de resulterende kracht met de snelheid doet. '
                  'Schrijf bij elke groep in één zin wat de situaties gemeen hebben.',
                  ['Een puck glijdt over ijs, zonder wrijving.',
                   'Je fietst een helling af zonder te trappen. Je gaat steeds sneller.',
                   'Een voetbal rolt uit op het gras.',
                   'Een tram neemt een bocht. De snelheidsmeter blijft op 30 km/h.',
                   'Een parachutist valt met een constante snelheid.',
                   'Een bus vertrekt aan de halte.'],
                  [('groep 1', 'a en e: F<sub>r</sub> = 0, de snelheid blijft gelijk. Let op bij e: er werken wel krachten, maar ze heffen elkaar op.'),
                   ('groep 2', 'b en f: F<sub>r</sub> in de zin van de beweging → sneller.'),
                   ('groep 3', 'c: F<sub>r</sub> tegen de beweging in → trager.'),
                   ('groep 4', 'd: F<sub>r</sub> naar de binnenkant van de bocht → de richting verandert.')],
                  'Niet het voorwerp (puck, fiets, bus) bepaalt de groep, maar wat de resulterende kracht doet.',
                  'Sorteeropdracht: de leerling groepeert volgens het principe, niet volgens het voorwerp. Kan ook als startvraag (wisbordje, 5 min).'),
    },
    # ---------- Evenredigheid (3NW, Veerkracht; ook zwaartekracht en wrijving) ----------
    'cursus-zwaartekracht-wrijving-veer.html': {
        '28': oef('28', 'Zelfde principe, andere verpakking: evenredig',
                  'Vier situaties met een veer. Bereken niets: redeneer met "hoeveel keer".' + VAST,
                  ['De uitrekking van een veer wordt 3 keer groter. Hoeveel keer groter wordt de veerkracht?',
                   'Je hangt aan dezelfde veer een tas die 2 keer zo zwaar is. Wat gebeurt er met de uitrekking?',
                   'Een veer is 10 cm lang zonder blokje. Met één blokje is ze 12 cm lang. Hoe lang is ze met drie dezelfde blokjes?',
                   'Je hangt hetzelfde blokje aan een veer met een 2 keer zo grote veerconstante. Hoeveel keer groter of kleiner wordt de uitrekking?'],
                  [('a', 'F = k · Δl en k blijft gelijk → de veerkracht wordt ook 3 keer groter.'),
                   ('b', 'De kracht wordt 2 keer groter, k blijft gelijk → de uitrekking wordt 2 keer groter.'),
                   ('c', 'De uitrekking is niet 12 cm maar 12 cm − 10 cm = 2 cm. Drie blokjes → 3 keer zo grote kracht → 3 · 2 cm = 6 cm uitrekking. De veer is dus 10 cm + 6 cm = 16 cm lang (niet 36 cm).'),
                   ('d', 'Nu verandert de veerconstante, niet de kracht. Δl = <span class="fr"><span>F</span><span>k</span></span> → de uitrekking wordt 2 keer kleiner (half zo groot).')],
                  'Recht evenredig: wordt de ene grootheid n keer groter, dan wordt de andere ook n keer groter. Kijk telkens welke grootheid verandert.',
                  'Transferreeks: a direct · b verwoord · c verstopt (lengte ≠ uitrekking) · d valstrik (k verandert, niet F: omgekeerd evenredig). '
                  'Typische fouten: bij c 36 cm (lengte × 3), bij d "2 keer groter".'),
        '35': oef('35', 'Sorteren: welke situaties horen samen?',
                  'Lees de zes situaties. Je hoeft niets te berekenen. Maak groepen volgens hoe de gevraagde grootheid verandert. '
                  'Schrijf bij elke groep in één zin wat de situaties gemeen hebben.',
                  ['Je stopt 2 keer zoveel boeken in je rugzak. Wat gebeurt er met de zwaartekracht op de rugzak?',
                   'Je rekt een veer 3 keer zo ver uit. Wat gebeurt er met de veerkracht?',
                   'Je hangt hetzelfde gewicht aan een veer die 2 keer zo stijf is. Wat gebeurt er met de uitrekking?',
                   'Een astronaut vliegt van de aarde naar de maan. Wat gebeurt er met haar massa?',
                   'Dezelfde kast staat op een vloer die 2 keer zo glad is (de wrijvingscoëfficiënt is half zo groot). Wat gebeurt er met de maximale statische wrijvingskracht?',
                   'Je zet een kast die 2 keer zo zwaar is op dezelfde vloer. Wat gebeurt er met de wrijvingscoëfficiënt?'],
                  [('groep 1', 'a, b en e: recht evenredig. De ene grootheid verandert evenveel keer als de andere (2 keer → 2 keer; half → half).'),
                   ('groep 2', 'c: omgekeerd evenredig. Een 2 keer zo grote veerconstante geeft een 2 keer zo kleine uitrekking.'),
                   ('groep 3', 'd en f: verandert niet. De massa hangt niet af van de plaats; de wrijvingscoëfficiënt hangt alleen af van de twee oppervlakken.')],
                  'Zoek altijd eerst: welke grootheid verandert er, en welke formule verbindt ze met de gevraagde grootheid?',
                  'Sorteeropdracht over drie hoofdstukken (zwaartekracht, wrijving, veerkracht). Valstrikken: e (half zo groot is ook evenredig) en f (de coëfficiënt verandert niet).'),
    },
    # ---------- Druk (4NW, Thema 1) ----------
    'cursus-druk-vaste-stoffen.html': {
        '6': oef('6', 'Zelfde principe, andere verpakking: druk',
                 'Vier situaties. Ze lijken verschillend, maar achter elke situatie zit hetzelfde principe. Bereken niets: redeneer met "hoeveel keer".' + VAST,
                 ['De kracht op een oppervlak wordt 3 keer groter. De oppervlakte blijft gelijk. Hoeveel keer groter wordt de druk?',
                  'Je staat eerst op twee voeten, daarna op één voet. Wat gebeurt er met de druk op de vloer?',
                  'Een mes snijdt slecht. Na het slijpen is de rand van het mes 5 keer smaller. Je duwt even hard. Waarom snijdt het nu beter? Hoeveel keer?',
                  'Een baksteen ligt plat op het zand. Je legt er een tweede, dezelfde baksteen naast, ook plat. Wat gebeurt er met de druk op het zand onder de stenen?'],
                 [('a', 'p = ' + FR('F','A') + ' en A blijft gelijk → de druk wordt ook 3 keer groter.'),
                  ('b', 'De kracht (je gewicht) blijft gelijk, de oppervlakte wordt 2 keer kleiner → de kracht wordt meer geconcentreerd → de druk wordt 2 keer groter.'),
                  ('c', 'De kracht blijft gelijk, de oppervlakte wordt 5 keer kleiner → de kracht wordt meer geconcentreerd → de druk wordt 5 keer groter. Een grotere druk snijdt makkelijker.'),
                  ('d', 'De kracht wordt 2 keer groter, maar ze wordt over een 2 keer zo grote oppervlakte verspreid. De druk blijft dus gelijk.')],
                 'De druk is evenredig met de kracht en omgekeerd evenredig met de oppervlakte. Veranderen ze allebei, kijk dan naar allebei.',
                 'Transferreeks: a direct · b verwoord (A halveert) · c verstopt (de leerling moet zelf "smaller → kleinere oppervlakte" zien) · '
                 'd valstrik (F en A veranderen allebei). Typische fout bij d: "dubbel zo zwaar, dus dubbele druk".'),
    },
    'cursus-druk-vloeistoffen.html': {
        '7': oef('7', 'Sorteren: welke situaties horen samen?',
                 'Lees de zes situaties. Je hoeft niets te berekenen. Maak groepen volgens wat er met de druk gebeurt: groter, kleiner of gelijk. '
                 'Schrijf bij elke groep in één zin waarom.',
                 ['Je duikt in een zwembad van 2 m naar 6 m diepte.',
                  'Een kast staat op vier smalle pootjes. Je zet er brede schijven onder.',
                  'Je zet een tweede, even zware doos op een doos die op de vloer staat.',
                  'Je giet water bij in een breed zwembad. Je meet altijd 1 m onder het wateroppervlak.',
                  'Je meet op 1 m diepte in een smal vat en daarna in een breed vat met water.',
                  'Een vrachtwagen met dezelfde lading rijdt op 12 wielen in plaats van op 6.'],
                 [('groter', 'a en c: de diepte wordt groter (a), de kracht wordt groter (c).'),
                  ('kleiner', 'b en f: dezelfde kracht werkt op een grotere oppervlakte.'),
                  ('gelijk', 'd en e: de diepte onder het oppervlak blijft gelijk. De hoeveelheid water en de vorm van het vat spelen geen rol.')],
                 'Niet het voorwerp (vaste stof of vloeistof) bepaalt de groep, maar welke grootheid verandert: kracht, oppervlakte of diepte.',
                 'Sorteeropdracht over twee hoofdstukken (druk in vaste stoffen en in vloeistoffen). Valstrikken: d en e (meer water ≠ meer druk). Kan ook als startvraag (wisbordje, 5 min).'),
    },
    # ---------- Energie (4NW, Thema 2) ----------
    'cursus-energie-systemen.html': {
        '9': oef('9', 'Zelfde principe, andere verpakking: energie',
                 'Vier situaties. Bereken niets: redeneer met "hoeveel keer".' + VAST,
                 ['De snelheid van een fietser wordt 2 keer groter. Hoeveel keer groter wordt haar kinetische energie?',
                  'Een tram rijdt eerst 20 km/h, later 60 km/h. Hoeveel keer meer energie moeten de remmen omzetten om te stoppen?',
                  'Je tilt een doos van de vloer op een tafel van 0,80 m. Daarna til je dezelfde doos van de vloer op een kast van 2,40 m. Hoeveel keer meer energie leveren je spieren?',
                  'Een bestelwagen rijdt 2 keer zo snel als een vrachtwagen. De vrachtwagen heeft een 4 keer zo grote massa. Welke heeft de grootste kinetische energie?'],
                 [('a', 'E<sub>kin</sub> = ½ · m · v²: de snelheid staat in het kwadraat → 2² = 4 keer groter.'),
                  ('b', 'De snelheid wordt 3 keer groter → de kinetische energie 3² = 9 keer. De remmen moeten 9 keer meer energie omzetten.'),
                  ('c', 'De hoogte wordt 3 keer groter, de massa blijft gelijk → E<sub>pot,g</sub> = m · g · h wordt 3 keer groter (niet 9 keer: h staat niet in het kwadraat).'),
                  ('d', 'Bestelwagen: v × 2 → × 4. Vrachtwagen: m × 4 → × 4. Ze hebben evenveel kinetische energie.')],
                 'Kinetische energie: snelheid n keer groter → energie n² keer groter. Massa en hoogte: n keer groter → energie n keer groter.',
                 'Transferreeks: a direct · b verwoord (de leerling moet zelf "× 3" uit 20 → 60 halen) · c verstopt (energie van je spieren = E<sub>pot,g</sub>; '
                 'evenredig, niet kwadratisch) · d valstrik (m en v veranderen allebei). Typische fouten: b "3 keer", c "9 keer", d "de vrachtwagen want die is zwaarder".'),
    },
    'cursus-energie-behoud.html': {
        '14': oef('14', 'Sorteren: welke situaties horen samen?',
                  'Lees de zes situaties. Je hoeft niets te berekenen. Maak groepen volgens hoe de gevraagde grootheid verandert. '
                  'Schrijf bij elke groep in één zin wat de situaties gemeen hebben.',
                  ['Een fietser rijdt 3 keer zo snel. Wat gebeurt er met haar kinetische energie?',
                   'Je tilt een doos 2 keer zo hoog. Wat gebeurt er met de gravitationele potentiële energie?',
                   'Een zware en een lichte bal rollen zonder wrijving van dezelfde helling. Welke is onderaan het snelst?',
                   'Je drukt een veer 2 keer zo ver in. Wat gebeurt er met de elastische potentiële energie?',
                   'Een steen en een kiezel vallen zonder luchtweerstand van dezelfde brug. Welke komt het snelst beneden aan?',
                   'Een lift brengt 2 keer zoveel mensen naar dezelfde verdieping. Wat gebeurt er met de gravitationele potentiële energie?'],
                  [('groep 1', 'a en d: de grootheid staat in het kwadraat (v², Δl²) → 3 keer → 9 keer, 2 keer → 4 keer.'),
                   ('groep 2', 'b en f: evenredig (h, m) → 2 keer → 2 keer.'),
                   ('groep 3', 'c en e: de snelheid onderaan hangt niet af van de massa. In m · g · h = ½ · m · v² valt de massa weg.')],
                  'Niet het voorwerp (fiets, veer, lift) bepaalt de groep, maar hoe de grootheid in de formule staat.',
                  'Sorteeropdracht over twee hoofdstukken (energie in systemen en behoud van energie). Valstrik: c en e (zwaarder ≠ sneller). Vervangt de vroegere meerkeuzevraag 14.'),
    },
    # ---------- 5Wet: verbanden tussen grootheden (Thema 1 en 3) ----------
    'cursus-coulomb.html': {
        '3': oef('3', 'Zelfde principe, andere verpakking: de coulombkracht',
                 'Vier situaties. Bereken niets: redeneer met "hoeveel keer".' + VAST,
                 ['De afstand tussen twee ladingen wordt 3 keer zo groot. Hoeveel keer kleiner wordt de coulombkracht?',
                  'Twee gewreven ballonnen hangen eerst 10 cm uit elkaar, daarna 5 cm. Hoe verandert de kracht waarmee ze elkaar afstoten?',
                  'Een stofdeeltje zweeft eerst 2 mm van een geladen scherm, daarna 6 mm. Het scherm houdt dezelfde lading. Hoeveel keer zwakker trekt het scherm het stofdeeltje nu aan?',
                  'Eén lading wordt 4 keer zo groot. Tegelijk wordt de afstand 2 keer zo groot. Hoe verandert de coulombkracht?'],
                 [('a', 'F = k · Q₁ · Q₂ / r²: de afstand staat in het kwadraat in de noemer → 3² = 9 keer kleiner.'),
                  ('b', 'De afstand halveert → de kracht wordt 2² = 4 keer groter.'),
                  ('c', 'Het scherm en het stofdeeltje gedragen zich als twee ladingen. De afstand wordt 3 keer groter → 9 keer zwakker.'),
                  ('d', 'Lading × 4 → kracht × 4. Afstand × 2 → kracht : 4. Samen: de kracht blijft gelijk.')],
                 'De coulombkracht is evenredig met elke lading en omgekeerd evenredig met het kwadraat van de afstand.',
                 'Transferreeks: a direct · b verwoord (halveren = × ½) · c verstopt (scherm en stof als twee ladingen) · d valstrik (twee grootheden veranderen). '
                 'Typische fouten: a "3 keer", d "2 keer groter" (kwadraat vergeten).'),
    },
    'cursus-lorentzkracht.html': {
        '9': oef('9', 'Sorteren: welke situaties horen samen?',
                 'Lees de zes situaties. Je hoeft niets te berekenen. Maak groepen volgens het verband: de grootheid wordt '
                 'evenredig groter, omgekeerd evenredig kleiner, of omgekeerd evenredig met het kwadraat kleiner. Schrijf bij elke groep in één zin wat de situaties gemeen hebben.',
                 ['De afstand tussen twee ladingen wordt 2 keer zo groot. Wat gebeurt er met de coulombkracht?',
                  'De stroom door een draad in een magnetisch veld wordt 2 keer zo groot. Wat gebeurt er met de lorentzkracht?',
                  'Je meet de magnetische inductie naast een rechte stroomdraad, eerst op 5 cm en dan op 10 cm. Wat gebeurt er met de magnetische inductie?',
                  'Je meet het veld van een puntlading op 2 keer zo grote afstand. Wat gebeurt er met de veldsterkte?',
                  'De afstand tussen twee platen wordt 2 keer zo groot, met dezelfde spanning. Wat gebeurt er met de veldsterkte tussen de platen?',
                  'Een spoel krijgt 2 keer zoveel windingen op dezelfde lengte, met dezelfde stroom. Wat gebeurt er met de magnetische inductie in de spoel?'],
                 [('evenredig', 'b en f: F<sub>L</sub> = B · I · L en B = μ₀ · N · I / L → 2 keer groter.'),
                  ('omgekeerd evenredig', 'c en e: B = μ₀ · I / (2π · r) en E = U / d → 2 keer kleiner.'),
                  ('omgekeerd met het kwadraat', 'a en d: de coulombkracht en het veld van een puntlading → 2² = 4 keer kleiner.')],
                 'Niet het onderwerp (lading, veld of magneet) bepaalt de groep, maar hoe de grootheid in de formule staat.',
                 'Sorteeropdracht over thema 1 en thema 3. Valstrik: c (draad, omgekeerd evenredig, niet kwadratisch) en e (homogeen veld). Vervangt meerkeuzevraag 9.'),
    },
    # ---------- 5Wet: halveren per vaste tijd (Thema 4) ----------
    'cursus-kernverval.html': {
        '4': oef('4', 'Zelfde principe, andere verpakking: halveringstijd',
                 'Vier situaties. Bereken niets ingewikkelds: redeneer met "hoeveel keer gehalveerd".' + VAST,
                 ['Er zijn 3 halveringstijden voorbij. Welk deel van de kernen is er nog over?',
                  'Jodium-131 heeft een halveringstijd van 8,0 dagen. Een patiënt krijgt een dosis met een activiteit van 400 MBq. Hoe groot is de activiteit na 24 dagen?',
                  'Een ziekenhuis bestelt technetium-99m (halveringstijd 6,0 uur). Het transport duurt 12 uur. Bij aankomst moet de activiteit 100 MBq zijn. Hoeveel moet het ziekenhuis bestellen?',
                  'Een labo heeft twee bronnen kobalt-60. Bron P heeft 2 keer zoveel kernen als bron Q. Na hoeveel tijd is bron P gehalveerd, vergeleken met bron Q?'],
                 [('a', '½ · ½ · ½ = ⅛.'),
                  ('b', '24 dagen = 3 halveringstijden → 400 MBq · ⅛ = 50 MBq.'),
                  ('c', '12 uur = 2 halveringstijden → bij aankomst nog ¼. Bestellen: 4 · 100 MBq = 400 MBq.'),
                  ('d', 'Even snel: de halveringstijd hangt niet af van het aantal kernen. Alleen de activiteit van P is 2 keer zo groot.')],
                 'Per halveringstijd halveert de hoeveelheid. Na n halveringstijden blijft (½)ⁿ over, hoeveel je ook had.',
                 'Transferreeks: a direct · b verwoord (activiteit in plaats van kernen) · c verstopt (terugrekenen: × 2 per halveringstijd) · '
                 'd valstrik (een andere grootheid verandert, de halveringstijd niet). Typische fouten: a "⅓", c "200 MBq", d "P duurt 2 keer zo lang".'),
    },
    'cursus-radioactiviteit.html': {
        '8': oef('8', 'Sorteren: welke situaties horen samen?',
                 'Lees de zes situaties. Je hoeft niets te berekenen. Maak groepen: de grootheid halveert telkens in dezelfde tijd, '
                 'neemt elke tijd met evenveel af, of blijft gelijk. Schrijf bij elke groep in één zin waarom.',
                 ['De hoeveelheid C-14 in een bot, na de dood van het dier.',
                  'Een kaars wordt elk uur 2 cm korter.',
                  'De activiteit van technetium-99m in een spuitje in het ziekenhuis.',
                  'Het aantal protonen in een stabiele kern koolstof-12.',
                  'Een vat lekt elke minuut 1 liter water.',
                  'De halveringstijd van een bron jodium-131, als je de bron in twee deelt.'],
                 [('halveert', 'a en c: radioactief verval: per halveringstijd blijft de helft over.'),
                  ('evenveel af', 'b en e: elke minuut of elk uur gaat er hetzelfde stuk af; na een tijd is alles op.'),
                  ('gelijk', 'd en f: een stabiele kern vervalt niet; de halveringstijd hangt niet af van de hoeveelheid.')],
                 'Kijk niet naar het voorwerp, maar naar hoe de hoeveelheid afneemt: met een vaste fractie of met een vast stuk.',
                 'Sorteeropdracht over hoofdstuk 2 en 3. Valstrik: f (de bron wordt kleiner, de halveringstijd niet). Vervangt meerkeuzevraag 8.'),
    },
    # ---------- 3ASO biologie: negatieve feedback (LPD 2B, STEM-concept terugkoppeling) ----------
    'cursus-homeostase.html': {
        '7': oef('7', 'Zelfde principe, andere verpakking: bijsturen',
                 'Vier situaties. Ze lijken verschillend, maar achter elke situatie zit hetzelfde principe.' + vast('Wat verandert er? Wie merkt het op? Wat stuurt bij? Wat blijft gelijk?'),
                 ['Tijdens het sporten stijgt je lichaamstemperatuur tot 38 °C. Wat gebeurt er daarna?',
                  'De thermostaat in de klas staat op 20 °C. Het wordt 18 °C in de klas. Wat gebeurt er?',
                  'Op een hete, droge dag sluit een plant in de volle zon zijn huidmondjes. Leg uit met hetzelfde principe.',
                  'Je hebt koorts. Je temperatuur is 39 °C, en toch heb je het koud en ril je. Werkt het bijsturen dan niet meer?'],
                 [('a', 'Receptoren merken de stijging. Je lichaam stuurt bij: je zweet en je huid wordt warmer van het bloed. De temperatuur daalt terug naar 37 °C.'),
                  ('b', 'De thermometer van de thermostaat merkt de daling. De verwarming gaat aan tot het weer 20 °C is, en dan weer uit.'),
                  ('c', 'De plant verliest te veel water. Door de huidmondjes te sluiten, verdampt er minder water. Zo blijft de hoeveelheid water in de plant in evenwicht.'),
                  ('d', 'Het bijsturen werkt nog, maar de normale waarde is verhoogd. Je lichaam stuurt naar 39 °C: daarom ril je.')],
                 'Negatieve feedback: een verandering wordt opgemerkt, en het systeem stuurt tegengesteld bij, terug naar de normale waarde.',
                 'Transferreeks: a direct · b verwoord (een toestel) · c verstopt (plant, hoofdstuk 1) · d valstrik (de normale waarde verandert). '
                 'Typische fout bij d: "de feedback is kapot". STEM-concept terugkoppeling; komt terug bij de bloedsuikerspiegel (thema 4).',
                 kop='LPD 2B – biologische feedbacksystemen'),
    },
    'cursus-coordinatie.html': {
        '9': oef('9', 'Sorteren: welke situaties horen samen?',
                 'Lees de zes situaties. Je hoeft niets op te zoeken. Maak drie groepen: het lichaam stuurt terug naar normaal, '
                 'het lichaam versterkt een verandering tot iets klaar is, of het is een eenmalige reactie zonder bijsturen. Schrijf bij elke groep in één zin waarom.',
                 ['Na het eten daalt je bloedsuikerspiegel weer.',
                  'Een wonde blijft bloeden tot er genoeg stolsel is, en dan stopt het.',
                  'Je trekt je hand weg van een hete pan.',
                  'Als je het koud hebt, ril je tot je weer warm genoeg bent.',
                  'Je knippert als er een vlieg naar je oog vliegt.',
                  'Na het sporten zweet je tot je weer afgekoeld bent.'],
                 [('terug naar normaal', 'a, d en f: negatieve feedback, het lichaam stuurt tegengesteld bij.'),
                  ('versterken tot het klaar is', 'b: positieve feedback, de verandering wordt sterker tot het doel bereikt is.'),
                  ('eenmalige reactie', 'c en e: een reflex, er is geen waarde die constant moet blijven.')],
                 'Kijk niet naar het orgaan (oog, huid, alvleesklier), maar naar wat er met de verandering gebeurt.',
                 'Sorteeropdracht over thema 1, 3 en 4. Valstrik: c en e (een snelle reactie is nog geen bijsturen) en b (positieve feedback). Vervangt meerkeuzevraag 9.',
                 kop='LPD 2B – biologische feedbacksystemen'),
    },
    # ---------- 3ASO chemie: behoud van stof en massa (LPD 4C, STEM-concept behoud van materie) ----------
    'cursus-chemie-reactiewetten.html': {
        '4': oef('4', 'Zelfde principe, andere verpakking: wat blijft er behouden?',
                 'Vier situaties. Ze lijken verschillend, maar achter elke situatie zit hetzelfde principe.' + vast('Wat verandert er? Wat blijft gelijk? Komt er iets bij, of gaat er iets weg?'),
                 ['10 g ijzer en 6 g zwavel reageren volledig tot ijzersulfide. Hoeveel ijzersulfide ontstaat er?',
                  'Je lost 5 g suiker op in 100 g water. Hoeveel weegt de suikeroplossing?',
                  'Een bruistablet van 4 g bruist in een open glas met 200 g water. Daarna weegt alles samen 203 g. Waar is 1 g naartoe? Wat zou je wegen in een gesloten fles?',
                  'Een ijzeren spijker van 10 g ligt een jaar buiten en roest. Weegt de roestige spijker minder, evenveel of meer dan 10 g?'],
                 [('a', 'De atomen blijven behouden, dus ook de massa: 10 g + 6 g = 16 g ijzersulfide.'),
                  ('b', 'Oplossen is geen reactie, en er gaat niets weg: 5 g + 100 g = 105 g.'),
                  ('c', 'Er ontstaat een gas (koolstofdioxide) dat ontsnapt. In een gesloten fles blijft het gas: je weegt 204 g.'),
                  ('d', 'Meer: zuurstof uit de lucht reageert met het ijzer. Er komt massa bij, al zie je die niet komen.')],
                 'De massa blijft behouden, als je alles meetelt wat erbij komt (uit de lucht) en wat weggaat (een gas).',
                 'Transferreeks: a direct · b verwoord (fysisch: oplossen) · c verstopt (gas ontsnapt) · d valstrik (er komt een reagens bij uit de lucht). '
                 'Typische fouten: c "massa verdwijnt", d "roest maakt lichter". STEM-concept behoud van materie.',
                 kop='LPD 4C – wet van behoud van massa'),
        '11': oef('11', 'Sorteren: welke situaties horen samen?',
                  'Lees de zes situaties. Je hoeft niets te berekenen. Maak twee groepen: dezelfde stoffen blijven, of er ontstaan nieuwe stoffen. '
                  'Schrijf daarna in één zin wat in beide groepen gelijk blijft.',
                  ['Een ijsblokje smelt.',
                   'Suiker lost op in thee.',
                   'Aardgas verbrandt op het fornuis.',
                   'Zout water dampt uit, en het zout blijft achter.',
                   'Een ijzeren hek roest.',
                   'Een ei bakt in de pan.'],
                  [('dezelfde stoffen', 'a, b en d: fysische verschijnselen; de deeltjes blijven dezelfde.'),
                   ('nieuwe stoffen', 'c, e en f: chemische reacties; de atomen worden herschikt tot nieuwe stoffen.'),
                   ('altijd gelijk', 'In beide groepen blijven de atomen en de totale massa gelijk (als je alles meetelt).')],
                  'Kijk niet of iets van vorm verandert, maar of er een nieuwe stof ontstaat. De massa blijft altijd behouden.',
                  'Sorteeropdracht over thema 1 (fysisch of chemisch) en thema 4. Valstrik: a en d (verandering zonder nieuwe stof). Vervangt meerkeuzevraag 11.',
                  kop='LPD 4C – wet van behoud van massa'),
    },
}

CSS = '<style id="transfer-css">.vaste-vraag{margin:6px 0 4px;padding:6px 10px;border-left:3px solid #2F6FB0;background:#f4f8fc}</style>'


def vervang(s, nr, nieuw):
    m = re.search(rf'<!--transfer:{nr}-->.*?<!--/transfer:{nr}-->', s, re.S)
    if m:
        return s[:m.start()] + nieuw + s[m.end():]
    i = s.index(f'<div class="titel"><span class="nr">{nr}</span>')   # alleen een oefening, nooit een kop met hetzelfde nummer
    j = s.rfind('<div class="oef"', 0, i)
    assert j >= 0, (nr, 'geen oefening gevonden')
    k, diep = j, 0
    for t in re.finditer(r'<div\b|</div>', s[j:]):
        diep += 1 if t.group(0) == '<div' else -1
        if diep == 0:
            k = j + t.end(); break
    return s[:j] + nieuw + s[k:]


def schakelaars(s):
    """Elke transferoefening krijgt een schakelaar opl_N in VRIJGAVE (standaard dicht)."""
    for k in re.findall(r'<!--transfer:\w+--><div class="oef" data-vrij="(opl_\w+)"', s):
        if re.search(rf'\b{k}\s*:', s):
            continue
        s = s.replace('const VRIJGAVE = {\n', f'const VRIJGAVE = {{\n  {k}: false,{" " * max(1, 22 - len(k))}// oplossing transferoefening\n', 1)
    return s


n = 0
for pag, oefs in T.items():
    f = R / pag
    s = f.read_text(encoding='utf-8')
    for nr, nieuw in oefs.items():
        s = vervang(s, nr, nieuw); n += 1
    if 'id="transfer-css"' not in s:
        s = s.replace('</head>', CSS + '</head>', 1)
    f.write_text(schakelaars(s), encoding='utf-8')
print(f'transfer: {n} oefeningen')


# ---------- Tekenoefeningen kracht en beweging (situaties aangebracht door S) ----------
F = 'Atkinson Hyperlegible,sans-serif'
U = 40 / 200    # 1 cm = 40 eenheden ≙ 200 N  →  eenheden per newton


def pijl(x1, y1, x2, y2, kl, w=2):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 12
    bx, by = x2 - L * math.cos(a), y2 - L * math.sin(a)
    px, py = 5.5 * math.sin(a), -5.5 * math.cos(a)
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{kl}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x2:.1f},{y2:.1f} L{bx+px:.1f},{by+py:.1f} L{bx-px:.1f},{by-py:.1f}Z" fill="{kl}"/>')


def vlabel(x, y, letter, sub, kl, anchor='middle'):
    t = f'<tspan font-size="10" dy="4">{sub}</tspan>' if sub else ''
    return (f'<text x="{x}" y="{y}" fill="{kl}" font-size="14" font-weight="700" text-anchor="{anchor}" font-family="{F}">{letter}{t}</text>'
            f'<path d="M{x-5 if anchor=="middle" else (x+1 if anchor=="start" else x-11)},{y-15} h9 m-3,-3 l3,3 l-3,3" stroke="{kl}" stroke-width="1.3" fill="none"/>')


def schaal(x, y, tekst='1 cm ≙ 200 N'):
    return (f'<g class="schaallijn"><rect x="{x-4}" y="{y-13}" width="120" height="22" fill="#fff" fill-opacity=".85"/>'
            f'<path d="M{x},{y-3} V{y+3} M{x},{y} H{x+40} M{x+40},{y-3} V{y+3}" stroke="#1D2A36" stroke-width="1.5" fill="none"/>'
            f'<text x="{x+46}" y="{y+4}" font-size="11" fill="#1D2A36" font-family="{F}">{tekst}</text></g>')


BL, RD, PA, GR = '#2563eb', '#dc2626', '#7c3aed', '#16a34a'


def fig19(opl):
    rij = [('a)', 'auto trekt op', 'r', [(800, 'r', 'F', 'm', BL), (300, 'l', 'F', 'w', RD)], (500, 'r'), 'langer', 'sneller'),
           ('b)', 'auto bolt uit', 'r', [(400, 'l', 'F', 'w', RD)], (400, 'l'), 'korter', 'trager'),
           ('c)', 'rijdt naar links', 'l', [(1000, 'l', 'F', 'm', BL), (400, 'r', 'F', 'w', RD)], (600, 'l'), 'langer', 'sneller'),
           ('d)', 'auto staat stil', None, [(600, 'r', 'F', 'm', BL), (200, 'l', 'F', 'w', RD)], (400, 'r'), 'nieuw', 'begint te rijden')]
    W, cx, ox = 760, 370, 650
    o = [f'<svg viewBox="0 0 {W} 530" width="{W}" height="530" xmlns="http://www.w3.org/2000/svg">',
         f'<text x="{cx}" y="24" fill="#64748b" font-size="13" font-weight="700" text-anchor="middle" font-family="{F}">nu</text>',
         f'<text x="{ox}" y="24" fill="#64748b" font-size="13" font-weight="700" text-anchor="middle" font-family="{F}">even later</text>']
    for k, (lt, naam, v, kr, fr, vl, wat) in enumerate(rij):
        y = 92 + k * 112
        o.append(f'<text x="14" y="{y+5}" fill="#1D2A36" font-size="15" font-weight="700" font-family="{F}">{lt}</text>')
        o.append(f'<text x="14" y="{y+24}" fill="#51606E" font-size="11" font-family="{F}">{naam}</text>')
        o.append(f'<rect x="{cx-30}" y="{y-18}" width="60" height="36" rx="4" fill="#e7c9a9" stroke="#7c2d12" stroke-width="1.5"/>')
        o.append(f'<rect x="{ox-68}" y="{y-18}" width="136" height="36" rx="4" fill="none" stroke="#7c2d12" stroke-width="1.5" stroke-dasharray="5 4"/>')
        if v:   # snelheid nu: 2 cm boven het blok
            s = 1 if v == 'r' else -1
            o.append(pijl(cx, y - 34, cx + s * 80, y - 34, PA)); o.append(vlabel(cx + s * 92, y - 30, 'v', '', PA, 'start' if s > 0 else 'end'))
        else:
            o.append(f'<text x="{cx}" y="{y-30}" fill="{PA}" font-size="12" font-weight="700" text-anchor="middle" font-family="{F}">v = 0</text>')
        for N, r, L, sb, kl in kr:
            s = 1 if r == 'r' else -1; e = cx + s * N * U
            o.append(pijl(cx, y, e, y, kl)); o.append(vlabel(e + s * 8, y + 22, L, sb, kl, 'start' if s > 0 else 'end'))
        o.append(f'<circle cx="{cx}" cy="{y}" r="3" fill="#1D2A36"/>')
        if opl:
            N, r = fr; s = 1 if r == 'r' else -1
            o.append(pijl(cx, y + 44, cx + s * N * U, y + 44, GR, 2.4)); o.append(vlabel(cx + s * (N * U + 10), y + 50, 'F', 'r', GR, 'start' if s > 0 else 'end'))
            sv = (1 if v == 'r' else -1) if v else s
            lengte = {'langer': 112, 'korter': 48, 'nieuw': 40}[vl]
            o.append(pijl(ox - sv * lengte / 2, y, ox + sv * lengte / 2, y, PA))
            o.append(f'<text x="{ox}" y="{y+34}" fill="{PA}" font-size="11" font-weight="700" text-anchor="middle" font-family="{F}">{wat}</text>')
        else:
            o.append(f'<circle cx="{ox}" cy="{y}" r="3" fill="#1D2A36"/>')
    o.append(schaal(20, 516)); o.append('</svg>')
    return ''.join(o)


def fig25(opl):
    W, H, cx, cy = 420, 520, 150, 270
    o = [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
         f'<path d="M{cx-70} {cy-34} Q{cx} {cy-92} {cx+70} {cy-34} Z" fill="#eef3f7" stroke="#1D2A36" stroke-width="1.5"/>',
         f'<path d="M{cx-70} {cy-34} L{cx-8} {cy-6} M{cx+70} {cy-34} L{cx+8} {cy-6} M{cx-24} {cy-56} L{cx-4} {cy-6} M{cx+24} {cy-56} L{cx+4} {cy-6}" stroke="#94a3b8" stroke-width="1"/>',
         f'<rect x="{cx-10}" y="{cy-8}" width="20" height="30" rx="6" fill="#e7c9a9" stroke="#7c2d12" stroke-width="1.5"/>',
         pijl(cx, cy, cx, cy - 1000 * U, RD), vlabel(cx + 12, cy - 1000 * U + 10, 'F', 'w', RD, 'start'),
         pijl(cx, cy, cx, cy + 800 * U, BL), vlabel(cx + 12, cy + 800 * U - 4, 'F', 'z', BL, 'start'),
         f'<circle cx="{cx}" cy="{cy}" r="3" fill="#1D2A36"/>',
         pijl(cx - 70, cy - 20, cx - 70, cy + 60, PA), vlabel(cx - 78, cy + 66, 'v', '', PA, 'end'),
         f'<text x="{cx-70}" y="{cy+90}" fill="{PA}" font-size="11" text-anchor="middle" font-family="{F}">nu</text>',
         f'<circle cx="{cx+120}" cy="{cy}" r="3" fill="#1D2A36"/><text x="{cx+120}" y="{cy-16}" fill="#64748b" font-size="12" font-weight="700" text-anchor="middle" font-family="{F}">even later</text>']
    if opl:
        o.append(pijl(cx + 40, cy + 10, cx + 40, cy + 10 - 200 * U, GR, 2.4)); o.append(vlabel(cx + 50, cy + 16 - 200 * U, 'F', 'r', GR, 'start'))
        o.append(pijl(cx + 120, cy, cx + 120, cy + 40, PA)); o.append(f'<text x="{cx+128}" y="{cy+30}" fill="{PA}" font-size="11" font-weight="700" font-family="{F}">korter: trager</text>')
    o.append(schaal(14, H - 14)); o.append('</svg>')
    return ''.join(o)


def tekenoef(nr, titel, tekst, delen, figf, stappen, besluit):
    li = ''.join(f'<li>{d}</li>' for d in delen)
    st = ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen)
    return (f'<!--transfer:{nr}--><div class="oef" data-vrij="opl_{nr}">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n'
            f'  <div class="tekst">{tekst}<ol class="deelvragen" type="a">{li}</ol><figure class="figuur opschaal">{figf(False)}</figure></div>\n  <div class="onder" style="margin-top:8px"></div>\n'
            f'  <div class="redenering"><ol>{st}</ol><div class="besluit">{besluit}</div><figure class="oplfig opschaal">\n{figf(True)}</figure></div>\n</div><!--/transfer:{nr}-->')


T2 = {'cursus-krachten-beweging.html': {
    '19': tekenoef('19', 'Tekenen: wat doen de krachten met de snelheid van een auto?',
                   'Bij elke auto zijn de krachten getekend (1 cm ≙ 200 N). De snelheid nu is paars. Teken eerst de resulterende kracht onder de auto. '
                   'Teken daarna rechts de snelheid even later: langer, korter of even lang? Schrijf erbij: sneller, trager of even snel.', [],
                   fig19,
                   [('a', 'F<sub>r</sub> = 800 N − 300 N = 500 N naar rechts (2,5 cm). Dezelfde zin als v → v langer → sneller.'),
                    ('b', 'Alleen de wrijving: F<sub>r</sub> = 400 N naar links (2 cm). Tegengesteld aan v → v korter, nog naar rechts → trager.'),
                    ('c', 'F<sub>r</sub> = 1000 N − 400 N = 600 N naar links (3 cm). Dezelfde zin als v (naar links) → v langer → sneller.'),
                    ('d', 'F<sub>r</sub> = 600 N − 200 N = 400 N naar rechts (2 cm). De auto stond stil → hij begint naar rechts te rijden: even later een kleine v-pijl naar rechts.')],
                   'F<sub>r</sub> in de zin van v: sneller · F<sub>r</sub> tegen v in: trager · v = 0: het voorwerp begint te bewegen in de zin van F<sub>r</sub>.'),
    '25': tekenoef('25', 'Tekenen: een parachute gaat open',
                   'Een parachutist valt naar beneden. Net op dit moment gaat zijn parachute open. De krachten zijn getekend (1 cm ≙ 200 N).',
                   ['Teken de resulterende kracht.', 'Teken de snelheid even later. Valt hij sneller, trager of even snel?',
                    'Lina zegt: "De resulterende kracht wijst naar boven, dus de parachutist gaat nu naar boven." Klopt dat? Leg uit.'],
                   fig25,
                   [('a', 'F<sub>r</sub> = 1000 N − 800 N = 200 N naar boven (1 cm).'),
                    ('b', 'F<sub>r</sub> is tegengesteld aan v → v wordt korter, maar wijst nog naar beneden: hij valt trager.'),
                    ('c', 'Nee. F<sub>r</sub> verandert de snelheid, niet meteen de richting van de beweging. Hij valt nog naar beneden, maar steeds trager.')],
                   'F<sub>r</sub> naar boven terwijl hij naar beneden valt: hij valt trager (hij gaat niet naar boven).'),
}}

n2 = 0
for pag, oefs in T2.items():
    f = R / pag; s = f.read_text(encoding='utf-8')
    for nr, nieuw in oefs.items():
        s = vervang(s, nr, nieuw); n2 += 1
    f.write_text(schakelaars(s), encoding='utf-8')
print(f'tekenoefeningen: {n2}')
