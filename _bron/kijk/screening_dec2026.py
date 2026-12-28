# Verbeteringen na de vakinhoudelijke screening (december 2026) van biologie, chemie en fysica 3ASO
# (deels ook 3NW: dezelfde tekst op de 3NW-pagina's). Idempotent: vervangt alleen wat nog in de oude vorm staat.
# Past de cursuspagina's aan én de bronbestanden in _bron die dezelfde tekst bevatten (anders komt de fout terug).
import glob, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]

P = [
# ---------------- biologie ----------------
('oog', 'Door de pijlpunten verwerken je hersenen lijn A als langer.',
        'Door de pijlpunten verwerken je hersenen lijn A als korter en lijn B als langer.'),
('oog', 'Ook bij het nabeeld maken je <b>hersenen</b> het beeld: ze kleuren zelf een zwart-wittekening in.',
        'Ook bij het nabeeld maken je <b>hersenen</b> het beeld: de vermoeide kegeltjes geven minder impulsen, en je hersenen maken daar een kleur van die er in werkelijkheid niet is.'),
('oog', 'de druppels laten de spiertjes van de iris ontspannen, dus de pupil blijft groot.',
        'de druppels verlammen de kringspier van de iris, die de pupil kleiner maakt; daardoor blijft de pupil groot.'),
('waterhuishouding-planten', '2. Waarom is de bloem het enige orgaan dat geen rol speelt in de waterhuishouding?',
        '2. Welke rol speelt de bloem in de waterhuishouding, vergeleken met wortel, stengel en blad?'),
('waterhuishouding-planten', 'De bloem zorgt voor de voortplanting. Water opnemen, vervoeren en afgeven doen wortel, stengel en blad.',
        'Een kleine rol: de bloem dient vooral voor de voortplanting. Ze heeft wel water nodig en verliest ook wat water. Water opnemen, vervoeren en afgeven doen vooral wortel, stengel en blad.'),
('waterhuishouding-planten', '<b>Assimilaten</b> zijn de <b>suikers die de plant maakt</b> bij de fotosynthese.',
        '<b>Assimilaten</b> zijn de <b>stoffen die de plant zelf maakt</b>, vertrekkend van de glucose uit de fotosynthese: suikers, zetmeel, vetten en eiwitten.'),
('waterhuishouding-planten', '<span class="stap">2</span> de suikers die de plant maakt bij de fotosynthese',
        '<span class="stap">2</span> suikers, zetmeel, vetten en eiwitten: stoffen die de plant zelf maakt, vertrekkend van de glucose uit de fotosynthese'),
('waterhuishouding-planten', 'suikers die de plant maakt bij de fotosynthese</td>',
        'stoffen die de plant zelf maakt uit de glucose van de fotosynthese (suikers, zetmeel, vetten, eiwitten)</td>'),
('waterhuishouding-planten', 'Assimilaten gaan in de zeefvaten vooral naar beneden.',
        'Assimilaten gaan in de zeefvaten naar de plaatsen waar de plant ze nodig heeft of opslaat, vaak naar beneden.'),
('waterhuishouding-planten', 'assimilaten via de zeefvaten, vooral neerwaarts</div>',
        'assimilaten via de zeefvaten, naar beneden en naar boven</div>'),
('waterhuishouding-planten', 'Water gaat omhoog, assimilaten gaan vooral naar beneden.',
        'Water gaat omhoog, assimilaten gaan naar alle delen die ze nodig hebben.'),
('waterhuishouding-planten', 'Een groot deel gaat naar de wortel en wordt daar opgeslagen, bv. als zetmeel: <b>neerwaarts transport</b>. Een deel gaat naar de bloem en later naar zaden en vruchten.',
        'Een deel gaat naar beneden, naar de wortel of een knol, en wordt daar opgeslagen, bv. als zetmeel: <b>neerwaarts transport</b>. Een ander deel gaat naar boven: naar groeitoppen, jonge bladeren, bloemen en vruchten.'),
('waterhuishouding-planten', 'assimilaten (suikers), vooral naar beneden', 'assimilaten (suikers), naar beneden en naar boven'),
('waterhuishouding-planten', 'assimilaten van blad naar wortel</td>', 'assimilaten van het blad naar beneden (wortel, knol); ze gaan ook naar boven (bloem, vrucht)</td>'),
('homeostase', 'Het regelcentrum (de hersenen) vergelijkt met de normale waarde en stuurt een signaal.',
        'Een regelcentrum (bv. de hersenen bij de lichaamstemperatuur, de alvleesklier bij de bloedsuiker) vergelijkt met de normale waarde en stuurt een signaal.'),
('homeostase', 'rijpe appels maken etheen; dat laat ander fruit sneller rijpen',
        'een rijpende vrucht maakt etheen (ethyleen); etheen zet de vrucht en fruit in de buurt aan om nog meer etheen te maken, zodat het rijpen steeds sneller gaat'),
('homeostase', 'te weinig water (dorst)', 'te weinig water'),
('klieren', 'Planten hebben geen klieren, maar hun cellen maken wel <b>plantenhormonen</b>. Een rijpe banaan geeft het gas <b>ethyleen</b> af.',
        'Planten hebben geen hormoonklieren: gewone cellen, verspreid in de plant, maken <b>plantenhormonen</b>. Een rijpe banaan geeft het gas <b>etheen</b> af (ook <b>ethyleen</b> genoemd).'),
('klieren', '2. Hebben planten klieren? Hoe maken ze dan hormonen?', '2. Hebben planten hormoonklieren? Hoe maken ze dan hormonen?'),
('receptoren-organismen', 'Planten vangen prikkels op en reageren door te <b>groeien</b>: een <b>tropisme</b>.',
        'Planten vangen prikkels op en reageren meestal door te <b>groeien</b>: een <b>tropisme</b>. Sommige planten reageren snel, doordat cellen water verliezen of opnemen (turgor): het kruidje-roer-mij-niet en de venusvliegenval.'),
('receptoren-organismen', 'Een plant heeft geen zenuwstelsel en geen spieren. Ze reageert traag, door anders te groeien.',
        'Een plant heeft geen zenuwstelsel en geen spieren. Ze reageert meestal traag, door anders te groeien. Snelle bewegingen (kruidje-roer-mij-niet, venusvliegenval) komen door een verandering van turgor, niet door groei.'),
('receptoren-organismen', '<td>de blaadjes vouwen dicht</td>', '<td>de blaadjes vouwen snel dicht (turgor, geen groei)</td>'),
('receptoren-organismen', '<td>de val klapt dicht</td>', '<td>de val klapt snel dicht (geen groei)</td>'),
('spieren', 'nu laat de triceps langzaam los; om de arm echt te buigen trekt de biceps samen.',
        'je lichaamsgewicht buigt je armen; de triceps laat langzaam los en remt de beweging af.'),
('spieren', '"Ontspannen" betekent: ze wordt door haar antagonist uitgerekt.',
        '"Ontspannen" betekent: de spier trekt niet meer samen. Ze kan dan uitgerekt worden door haar antagonist of door de zwaartekracht.'),
('spieren', 'Je armspieren zijn skeletspieren: die stuur je bewust.', 'Je armspieren zijn skeletspieren: die kan je bewust sturen (maar ze werken ook bij reflexen).'),
('spieren', '<td>bewust (je kan ze sturen)</td>', '<td>willekeurig: je kán ze bewust sturen (ook bij reflexen)</td>'),
('spieren', 'die het voedsel door de slokdarm (en de darmen) naar de maag duwt.', 'die het voedsel door de slokdarm naar de maag duwt (en verder door de darmen).'),
('spieren', 'In de wand van de slokdarm liggen twee lagen <b>gladde spieren</b>:', 'In de wand van de slokdarm liggen twee lagen spieren, vooral <b>gladde spieren</b>:'),
('spieren', '<span class="stap">d</span> onbewust; gladde spieren</li>', '<span class="stap">d</span> onbewust; vooral gladde spieren</li>'),
('coordinatie', '<td>hartslag, ademhaling, vertering, zweten</td>', '<td>hartslag, vertering, zweten, pupilgrootte</td>'),
('coordinatie', 'je hart klopt sneller en je ademt dieper, zonder dat je erover nadenkt: autonoom.',
        'je hart klopt sneller en je zweet, zonder dat je erover nadenkt: autonoom.'),
('coordinatie', 'vanzelf, organen (hart, ademhaling, vertering).', 'vanzelf, organen (hart, vertering, zweetklieren). De ademhaling gaat vanzelf (hersenstam), maar je kan ze ook bewust sturen.'),
('coordinatie', 'Het animale zenuwstelsel stuur je zelf.', 'Het animale zenuwstelsel kan je zelf sturen.'),
('coordinatie', '<span class="uitbr" style="display:inline-block;font-size:.72em;font-weight:700;color:#475569;border:1px solid #94a3b8;border-radius:6px;padding:1px 7px;margin-left:8px;vertical-align:middle">Uitbreiding · niet voor de toets</span></div><p>Bij <b>diabetes</b>',
        '</div><p>Bij <b>diabetes</b>'),
('coordinatie', 'De impuls gaat via het ruggenmerg naar de <b>grote hersenen</b>.',
        'De impuls gaat naar de <b>grote hersenen</b>: vanuit romp en ledematen via het ruggenmerg, vanuit oog en oor rechtstreeks via een zenuw.'),
('zenuwstelsel', 'Zo is het CZS beschermd <span class="uitbr" style="display:inline-block;font-size:.72em;font-weight:700;color:#475569;border:1px solid #94a3b8;border-radius:6px;padding:1px 7px;margin-left:8px;vertical-align:middle">Uitbreiding · niet voor de toets</span>',
        'Zo is het CZS beschermd'),
('zenuwstelsel', 'je ademhalingsstelsel ademt sneller, je bloedvatenstelsel pompt sneller.', 'je ademt sneller en je hart pompt sneller (bloedsomloop).'),
('zenuwstelsel', 'Welke vier dingen beschermen haar hersenen?', 'Welke vier dingen beschermen haar centraal zenuwstelsel?'),
('zenuwstelsel', '<b>Opnieuw elektrisch:</b> de neurotransmitter bindt op de receptoren;',
        '<b>Opnieuw elektrisch:</b> de neurotransmitter bindt op de receptoreiwitten in het membraan van neuron 2 (dat is iets anders dan een receptor uit thema 2);'),
('zenuwstelsel', 'bindt op de receptoren', 'bindt op de receptoreiwitten'),
# ---------------- chemie ----------------
('chemie-energie', 'Een handwarmer wordt warm als je hem knakt. Een koud kompres wordt koud als je het knakt.',
        'Een handwarmer wordt warm als je het zakje openmaakt. Een koud kompres wordt koud als je het knakt.'),
('chemie-energie', '<b>A</b> Klopt: exo-energetische reactie (handwarmer) en endo-energetische reactie (kompres).',
        '<b>A</b> Klopt: exo-energetische reactie (handwarmer: ijzerpoeder reageert met zuurstofgas) en endo-energetisch proces (kompres: een stof lost op in water, fysisch).'),
('chemie-energie', '<td>een kaars brandt, een batterij, een handwarmer</td><td>een koud kompres, elektrolyse van water, brood bakken</td>',
        '<td>een kaars brandt, een batterij, een handwarmer met ijzerpoeder</td><td>elektrolyse van water, brood bakken, fotosynthese</td>'),
('chemie-energie', '<div class="kop">Leefwereld · Een handwarmer</div><p><b>Je knikt een plaatje in een zakje handwarmer en het wordt warm. Komt de warmte uit een exo- of een endo-energetische reactie?</b></p><p><b>Chemie erachter.</b> Exo-energetisch: bij de reactie komt energie vrij als warmte. De omgeving, je hand, wordt warmer.</p>',
        '<div class="kop">Leefwereld · De barbecue in het park</div><p><b>Op een barbecue gloeit houtskool en je vlees wordt gaar. Komt de warmte uit een exo- of een endo-energetische reactie?</b></p><p><b>Chemie erachter.</b> Exo-energetisch: houtskool reageert met zuurstofgas uit de lucht tot koolstofdioxide. Daarbij komt energie vrij als warmte en licht. Het vlees neemt die warmte op.</p>'),
('chemie-energie', '<li>Een handwarmer wordt warm.</li>', '<li>Een handwarmer met ijzerpoeder wordt warm als je hem openmaakt.</li>'),
('chemie-energie', 'Een koud kompres koelt af als je erop drukt. Teken de lijn van het energiediagram',
        'Water ontleedt alleen zolang er stroom door gaat (elektrolyse). Teken de lijn van het energiediagram'),
('chemie-energie', 'de omgeving koelt af: de reactie neemt energie op</li>', 'je moet energie blijven toevoegen: de reactie neemt energie op</li>'),
('chemie-energie', 'Kies je een exo- of een endo-energetische reactie?', 'Kies je een exo- of een endo-energetisch proces?'),
('chemie-energie', 'een endo-energetische reactie neemt warmte op uit de omgeving, dus ook uit de enkel.',
        'een endo-energetisch proces neemt warmte op uit de omgeving, dus ook uit de enkel (in een koud kompres lost een stof op in water: fysisch).'),
('chemie-energie', '<div class="besluit">Een koud kompres: endo-energetisch.</div>', '<div class="besluit">Een koud kompres: endo-energetisch proces.</div>'),
('chemie-energie', '<p>Een coldpack wordt koud als je het kraakt. Wat voor reactie is dat?</p><ol type="a"><li>exo-energetisch</li><li>endo-energetisch</li><li>geen reactie</li><li>allebei</li></ol>',
        '<p>Een coldpack wordt koud als je het kraakt: een stof lost op in water. Wat voor proces is dat?</p><ol type="a"><li>exo-energetisch</li><li>endo-energetisch</li><li>er wordt geen energie uitgewisseld</li><li>allebei</li></ol>'),
('chemie-energie', 'De reactie neemt warmte op uit de omgeving: het pakje voelt koud.', 'Het oplossen neemt warmte op uit de omgeving: het pakje voelt koud. Er ontstaat geen nieuwe stof: het is een proces, geen reactie.'),
('chemie-energie', 'In de handwarmer verloopt een exo-energetische reactie: ze geeft energie af aan de omgeving. In het kompres verloopt een endo-energetische reactie: ze neemt energie op uit de omgeving, ook uit je hand.',
        'In de handwarmer reageert ijzerpoeder met zuurstofgas: een exo-energetische reactie die energie afgeeft aan de omgeving. In het kompres lost een stof op in water: een endo-energetisch proces (fysisch) dat energie opneemt uit de omgeving, ook uit je hand.'),
('chemie-energie', 'om de activeringsenergie te leveren', 'om eerst wat energie toe te voegen, zodat de reactie start'),
('chemie-pse', 'Wat vertelt één vakje? Het atoomnummer, het symbool, het massagetal en de elektronegativiteit.',
        'Wat vertelt één vakje? Het atoomnummer, het symbool, het massagetal (de relatieve atoommassa, afgerond) en de elektronegativiteit.'),
('chemie-atoombouw', 'Waarom staat in het PSE een relatieve atoommassa van 35,5 en geen geheel getal?',
        'Waarom is de relatieve atoommassa van chloor 35,5 en geen geheel getal? (In het PSE van deze cursus staat ze afgerond: 35.)'),
('chemie-atoombouw', 'Je vindt A<sub>r</sub> in het PSE.', 'Je vindt A<sub>r</sub> in het PSE, afgerond op een geheel getal.'),
('chemie-atoombouw', 'Bij lichte atomen is het aantal neutronen gelijk aan of iets groter dan het aantal protonen.',
        'Bij lichte atomen is het aantal neutronen gelijk aan of iets groter dan het aantal protonen (uitzondering: gewoon waterstof heeft geen neutronen).'),
('chemie-atoombouw', 'Het grootste getal is altijd A.', 'A is nooit kleiner dan Z.'),
('chemie-mengsels', 'Thee met melk alleen lijkt overal gelijk: dat is homogeen.',
        'Thee met melk lijkt met het blote oog overal gelijk, maar onder de microscoop zie je vetbolletjes: ook dat is een heterogeen mengsel.'),
('chemie-mengsels', 'Rook en nevel uit een spuitbus noemen we samen een <b>aerosol</b>.', 'Rook en nevel noemen we samen een <b>aerosol</b> (bv. mist, rook, de nevel uit een spuitbus).'),
('chemie-mengsels', 'Rook en nevel uit een spuitbus samen heten …', 'Rook en nevel samen heten …'),
('chemie-mengsels', '<td>rook of nevel uit een spuitbus</td>', '<td>rook of nevel: vaste deeltjes of druppels in een gas (mist, rook, spuitbus)</td>'),
('chemie-scheidingstechnieken', 'Een <b>homogeen</b> mengsel scheid je met uitdampen, destilleren of extraheren.',
        'Een <b>homogeen</b> mengsel (oplossing) scheid je met uitdampen of destilleren. Met <b>extraheren</b> haal je één bestanddeel uit een mengsel met een oplosmiddel.'),
('chemie-scheidingstechnieken', 'Homogene mengsels scheid je met een verschil in kooktemperatuur (uitdampen, destilleren) of oplosbaarheid (extraheren).',
        'Homogene mengsels scheid je met een verschil in kooktemperatuur (uitdampen, destilleren). Met een verschil in oplosbaarheid haal je één bestanddeel uit een mengsel (extraheren).'),
('chemie-scheidingstechnieken', 'De zwaardere deeltjes zakken naar de bodem', 'De deeltjes met de grootste massadichtheid zakken naar de bodem'),
('chemie-scheidingstechnieken', 'De zwaardere deeltjes worden naar de bodem van het buisje geduwd.', 'De deeltjes met de grootste massadichtheid gaan naar de bodem van het buisje.'),
('chemie-scheidingstechnieken', 'zand zwaarder dan water → zakt', 'zand heeft een grotere massadichtheid dan water → zakt'),
('chemie-scheidingstechnieken', '<td>heterogeen: suspensie (vaste stof in vloeistof)</td><td><b>verschil in massadichtheid</b></td>',
        '<td>heterogeen: suspensie (vaste stof in vloeistof) of vloeistoffen die niet mengen</td><td><b>verschil in massadichtheid</b></td>'),
('chemie-atomen-elementen', 'Lithium is een licht metaal dat veel energie kan opslaan.',
        'In de batterij zitten lithiumionen (Li⁺). Lithium is heel licht: daardoor kan een lichte batterij veel energie leveren.'),
('chemie-ionvorming', 'de lading van een ion van groep 2 en van groep 17.', 'de lading van een ion van groep IIa en van groep VIIa.'),
('chemie-samenstelling', 'Wat is een covalente binding?<details class="kijk-antw"><summary>Antwoord</summary><p>Twee niet-metalen delen elektronen.</p>',
        'Welke deeltjes zitten in de kern van een atoom?<details class="kijk-antw"><summary>Antwoord</summary><p>Protonen en neutronen.</p>'),
('chemie-samenstelling', 'Tussen welke atomen ontstaat een ionbinding?<details class="kijk-antw"><summary>Antwoord</summary><p>Tussen een metaal en een niet-metaal.</p>',
        'Wanneer wordt een atoom een positief ion?<details class="kijk-antw"><summary>Antwoord</summary><p>Als het elektronen afgeeft (meestal een metaal).</p>'),
('chemie-samenstelling', '<p>Een <b>formule</b> zegt welke atomen in één deeltje zitten, en hoeveel.</p>',
        '<p>Een <b>formule</b> zegt welke atomen in één deeltje zitten, en hoeveel. Bij een ionverbinding (zoals NaCl) geeft de formule de verhouding van de ionen.</p>'),
('chemie-samenstelling', '2 CH₄ + 4 O₂ → 2 CO₂ + 4 H₂O', 'CH₄ + 2 O₂ → CO₂ + 2 H₂O'),
('chemie-reactiewetten', 'Weeg je alles samen, ook de gassen, dan is de massa gelijk gebleven.',
        'Massa hout + massa zuurstofgas = massa as + massa gassen.'),
('chemie-reactiewetten', '10 g ijzer en 6 g zwavel reageren volledig tot ijzersulfide.', '14 g ijzer en 8 g zwavel reageren volledig tot ijzersulfide.'),
# ---------------- fysica (3ASO, en waar dezelfde tekst staat ook 3NW) ----------------
('snelheid-3aso snelheid', 'Toch stond de snelheidsmeter geen enkele keer op 55 km/h. Kan dat?', 'Toch stond de snelheidsmeter bijna nooit op 55 km/h. Kan dat?'),
('krachten-3aso zwaartekracht-wrijving-veer', '<p>10<sup>3</sup> = 1000 · 10<sup>0</sup> = 1 · 10<sup>−3</sup> = 0,001</p>',
        '<p>10<sup>3</sup> = 1000;&emsp;10<sup>0</sup> = 1;&emsp;10<sup>−3</sup> = 0,001</p>'),
('krachten-3aso zwaartekracht-wrijving-veer', 'M (mega) = 10<sup>6</sup> · k (kilo) = 10<sup>3</sup> · c (centi) = 10<sup>−2</sup> · m (milli) = 10<sup>−3</sup> · µ (micro) = 10<sup>−6</sup>.',
        'M (mega) = 10<sup>6</sup>;&emsp;k (kilo) = 10<sup>3</sup>;&emsp;c (centi) = 10<sup>−2</sup>;&emsp;m (milli) = 10<sup>−3</sup>;&emsp;µ (micro) = 10<sup>−6</sup>.'),
('krachten-3aso', 'Je gooit een bal recht omhoog. Teken de snelheidsvector op de drie tijdstippen.',
        'Je gooit een bal recht omhoog. Teken de snelheidsvector op de drie tijdstippen. De figuur toont de bal op drie momenten naast elkaar: in werkelijkheid gaat hij langs één verticale lijn.'),
('krachten-3aso krachten-beweging', '<p><b>Een ruimtesonde.</b> Met de motor uit vliegt ze jaren lang even snel rechtdoor: geen kracht nodig om te blijven bewegen.</p>',
        '<p><b>Een ruimtesonde ver van sterren en planeten.</b> Daar is de zwaartekracht bijna nul. Met de motor uit vliegt ze (bijna) even snel rechtdoor: geen kracht nodig om te blijven bewegen.</p>'),
('krachten-3aso zwaartekracht-wrijving-veer', 'Bij <b>omzetten</b> blijft het aantal BC gelijk: 350 g = 0,350 kg (3 BC), niet 0,35 kg.',
        'Bij <b>omzetten</b> blijft het aantal BC gelijk: 352 g = 0,352 kg (3 BC); 0,50 kg = 5,0 · 10<sup>2</sup> g (2 BC), niet 500 g.'),
('krachten-3aso zwaartekracht-wrijving-veer krachten-beweging', '<td>gewicht aan een veer</td><td>statisch</td><td>de zwaartekracht op het gewicht rekt de veer uit</td>',
        '<td>massastuk aan een veer</td><td>statisch</td><td>het massastuk trekt aan de veer: de veer rekt uit</td>'),
('krachten-3aso krachten-beweging', 'Links: een kracht rekt een veer uit (statisch effect).', 'Links: het blokje oefent een kracht uit op de veer en rekt ze uit (statisch effect).'),
('krachten-3aso', 'Een voorwerp verandert pas van beweging (sneller, trager of van richting) als er een kracht op werkt.',
        'Een voorwerp verandert pas van beweging (sneller, trager of van richting) als de resulterende kracht op het voorwerp niet nul is.'),
('krachten-3aso', 'Daarvoor is altijd een kracht nodig.', 'Daarvoor is altijd een resulterende kracht nodig.'),
('krachten-3aso zwaartekracht-wrijving-veer', 'vanuit het ophangpunt naar boven', 'vanuit het punt waar de veer aan het blok vastzit, naar boven'),
('krachten-3aso', 'Op de luchthaven mag een koffer maximaal 23 kg wegen.', 'Op de luchthaven mag een koffer een massa van maximaal 23 kg hebben.'),
('krachten-3aso', 'In welke zin gaat de kar sneller rijden? Waarom?</p><p class="kijk-z"><i>Begin je antwoord zo:</i> “De kar versnelt in de zin van …”</p><details class="kijk-antw"><summary>Toon het antwoord</summary><p>De kar versnelt in de zin van de resulterende kracht, want F₁ is groter dan F₂.</p>',
        'Welke auto gaat even later sneller rijden? Waarom?</p><p class="kijk-z"><i>Begin je antwoord zo:</i> “De … auto gaat sneller, want …”</p><details class="kijk-antw"><summary>Toon het antwoord</summary><p>De bovenste auto gaat sneller, want de resulterende kracht wijst in de zin van de snelheid.</p>'),
('krachten-3aso zwaartekracht-wrijving-veer', 'Noteer tot op de kleinste stap: maatcilinder 64 mL, pipet 1,6 mL.', 'Noteer tot op de kleinste stap: maatcilinder 18 mL, pipet 1,6 mL.'),
('snelheid-3aso', 'Teken de v(t)-grafiek van de wandelaar uit oefening E2.', 'Teken de v(t)-grafiek van de scooter uit oefening 4.'),
('snelheid-3aso snelheid', 'Snelheid zegt hoeveel meter je per seconde aflegt.', 'Snelheid zegt hoeveel meter je je per seconde verplaatst.'),
('snelheid-3aso snelheid', 'de verplaatsing tussen de camera’s gedeeld door het tijdsverloop.', 'de afstand langs de weg tussen de camera’s gedeeld door het tijdsverloop (op een rechte weg is dat de verplaatsing).'),
('snelheid-3aso', 'De 400 m is de weg die je samen hebt afgelegd langs de baan.', 'Je eindpunt valt samen met je beginpunt. De 400 m is de weg die je in totaal hebt afgelegd: de afgelegde weg.'),
('snelheid-3aso snelheid', '<li><b>Verplaatsing Δx</b> = x<sub>2</sub> − x<sub>1</sub>: eindpositie min beginpositie.</li>',
        '<li><b>Verplaatsing Δx</b> = x<sub>2</sub> − x<sub>1</sub>: eindpositie min beginpositie.</li><li><b>Afgelegde weg</b>: de totale lengte van de weg die het voorwerp aflegt (altijd positief). Bij heen en terug is ze groter dan de verplaatsing.</li>'),
('snelheid-3aso snelheid', 'Kijk naar de x(t)-grafiek van de tram (deel 3).', 'Kijk naar de x(t)-grafiek van de tram (deel 2.1).'),
]


def pagina(naam):
    return R / f'cursus-{naam}.html'


def bronnen():
    return [Path(p) for p in glob.glob(str(R / '_bron' / '**' / '*.py'), recursive=True) if not p.endswith('screening_dec2026.py')]


if __name__ == '__main__':
    niet = []
    for pags, oud, nieuw in P:
        raak = 0
        for naam in pags.split():
            f = pagina(naam); s = f.read_text(encoding='utf-8')
            if nieuw in s:
                raak += 1
            elif oud in s:
                s = s.replace(oud, nieuw); f.write_text(s, encoding='utf-8'); raak += 1
        for b in bronnen():
            t = b.read_text(encoding='utf-8')
            if oud in t and nieuw not in t:
                b.write_text(t.replace(oud, nieuw), encoding='utf-8'); print('bron:', b.relative_to(R), '|', oud[:50])
        if not raak: niet.append((pags, oud[:70]))
    print(f'{len(P)} verbeteringen, niet gevonden: {len(niet)}')
    for n in niet: print('  ', n)

P2 = [
('snelheid-3aso', '<span class="nr">1</span>Puntmassa en baan', '<span class="nr">1.1</span>Puntmassa en baan'),
('snelheid-3aso', '<span class="nr">1</span>Positie, tijdstip, verplaatsing en tijdsverloop', '<span class="nr">1.2</span>Positie, tijdstip, verplaatsing en tijdsverloop'),
('coordinatie', 'moet tussen <b>0,7 en 1,1 gram per liter</b> blijven', 'moet nuchter tussen <b>0,7 en 1,1 gram per liter</b> blijven (na een maaltijd even hoger)'),
('receptoren-organismen', 'Zonnebloemen draaien mee met de zon.', 'Een kiemplant in een donkere doos groeit naar een gaatje waar licht binnenkomt.'),
('chemie-samenstelling', '<span class="stap">Links</span> C: 2; H: 2 · 4 = 8; O: 4 · 2 = 8.</li><li><span class="stap">Rechts</span> C: 2; O: 2 · 2 + 4 = 8; H: 4 · 2 = 8: evenveel.',
        '<span class="stap">Links</span> C: 1; H: 4; O: 2 · 2 = 4.</li><li><span class="stap">Rechts</span> C: 1; O: 2 + 2 = 4; H: 2 · 2 = 4: evenveel.'),
('chemie-reactiewetten', 'dus ook de massa: 10 g + 6 g = 16 g ijzersulfide.', 'dus ook de massa: 14 g + 8 g = 22 g ijzersulfide.'),
('chemie-mengsels', 'Een blokje kaarsvet en een kaars van 1 kg smelten allebei bij ongeveer 60 °C.', 'Een ijsblokje en een blok ijs van 1 kg smelten allebei bij 0 °C.'),
('chemie-mengsels', 'ze hangt niet af van hoeveel kaarsvet je hebt.', 'ze hangt niet af van hoeveel ijs je hebt.'),
]
if __name__ == '__main__':
    for pags, oud, nieuw in P2:
        for naam in pags.split():
            f = pagina(naam); s = f.read_text(encoding='utf-8')
            if nieuw not in s:
                assert oud in s, (naam, oud[:50]); f.write_text(s.replace(oud, nieuw), encoding='utf-8')
        for b in bronnen():
            t = b.read_text(encoding='utf-8')
            if oud in t and nieuw not in t: b.write_text(t.replace(oud, nieuw), encoding='utf-8'); print('bron:', b.relative_to(R))
    # etheen als vaste naam in klieren (ethyleen alleen bij de eerste vermelding)
    f = pagina('klieren'); s = f.read_text(encoding='utf-8')
    s = s.replace('ethyleen', 'etheen').replace('<b>etheen</b> af (ook <b>etheen</b> genoemd)', '<b>etheen</b> af (ook <b>ethyleen</b> genoemd)').replace('Ethyleen', 'Etheen')
    f.write_text(s, encoding='utf-8')

# ---------------- review fysica 3NW (december 2026) ----------------
P3 = [
# H1 krachtmoment: r is de krachtarm; bij een schuine kracht op afstand l: r = l · sin α
('krachtmoment', '<p>M = F · r&emsp;(F loodrecht op de hefboom)&emsp;&emsp;M = F · r · sin α&emsp;(F onder een hoek α)</p>',
 '<p>M = F · r&emsp;(r = de krachtarm)</p><p>Staat de kracht loodrecht op de hefboom, dan is r de afstand van het draaipunt tot het aangrijpingspunt. Staat de kracht onder een hoek α met de hefboom, op een afstand l van het draaipunt, dan is de krachtarm r = l · sin α, dus <b>M = F · l · sin α</b>.</p>'),
('krachtmoment', 'Krachtmoment</b> M = F · r (of F · r · sin α), in N · m.', 'Krachtmoment</b> M = F · r, in N · m. Schuine kracht op afstand l: r = l · sin α, dus M = F · l · sin α.'),
('krachtmoment', 'F · r · sin α', 'F · l · sin α'),
('krachtmoment', 'Een voorwerp draait niet (het is in evenwicht) als', 'Een voorwerp in rust begint niet te draaien (het is in evenwicht) als'),
('krachtmoment', 'Kind A weegt 2 keer zoveel als kind B.', 'Kind A heeft een 2 keer zo grote massa als kind B.'),
('krachtmoment', 'linksom of rechtsom', 'in wijzerzin of tegen wijzerzin'),
('krachtmoment', 'momenten linksom en rechtsom', 'momenten in wijzerzin en tegen wijzerzin'),
('krachtmoment', '(linksom)', '(tegen wijzerzin)'),
('krachtmoment', '(rechtsom)', '(in wijzerzin)'),
('krachtmoment', 'Het moment linksom is groter', 'Het moment tegen wijzerzin is groter'),
# M1 veerkracht: schaal 1 cm ≙ 1,0 N
('zwaartekracht-wrijving-veer', '= 3,0 N → 3,0 N : 0,5 N = <b>3 cm</b>', '= 3,0 N → 3,0 N : 1,0 N = 3 → <b>3,0 cm</b>'),
('zwaartekracht-wrijving-veer krachten-3aso', 'k = 25 N/m · g ≈ 10 N/kg', 'k = 25 N/m;&emsp;g ≈ 10 N/kg'),
# M3 wrijving bij constante snelheid
('zwaartekracht-wrijving-veer', 'Rijd je even snel rechtdoor, dan heb je bijna geen wrijving nodig: alleen de rolweerstand werkt.',
 'Rijd je even snel rechtdoor, dan moet de band maar een kleine kracht leveren: net genoeg om de luchtweerstand en de rolweerstand op te heffen. Dat is meestal ver onder F<sub>w,s,max</sub>.'),
# L9 definitie wrijving
('zwaartekracht-wrijving-veer', 'de kracht die de beweging van een voorwerp tegenwerkt.', 'de kracht die het schuiven (of het begin van het schuiven) van twee oppervlakken over elkaar tegenwerkt.'),
# L3 hoofdstukverwijzing
('zwaartekracht-wrijving-veer', '>Hoofdstuk 3 · Zwaartekracht, massa en gewicht<', '>Hoofdstuk 4 · Zwaartekracht, massa en gewicht<'),
# L8 BC en g
('zwaartekracht-wrijving-veer krachten-3aso', '55 kg · 9,81 N/kg = <b>540 N</b>', '55 kg · 9,81 N/kg = 539,55 N ≈ <b>5,4 · 10² N</b>'),
('zwaartekracht-wrijving-veer', '200 N &lt; 236 N: de kast blijft staan. Hij moet harder duwen dan 236 N.', '200 N &lt; 2,4 · 10² N: de kast blijft staan. Hij moet harder duwen dan 2,4 · 10² N.'),
('zwaartekracht-wrijving-veer', '200 N < 236 N: de kast blijft staan. Hij moet harder duwen dan 236 N.', '200 N < 2,4 · 10² N: de kast blijft staan. Hij moet harder duwen dan 2,4 · 10² N.'),
('zwaartekracht-wrijving-veer', 'Je laptop (2,0 kg) ligt op je knieën.', 'Je laptop (2,0 kg) ligt op je knieën (zwaarteveldsterkte: 10 N/kg).'),
('zwaartekracht-wrijving-veer krachten-3aso', 'Bij een getal als 1200 weet je het niet.', 'Bij een getal als 1200 weet je het niet. Bij een meting tellen de nullen wel mee tot de kleinste stap van het toestel: 250 g op een keukenweegschaal (stap 1 g) heeft 3 BC.'),
# T2 ABS, T3 proef
('zwaartekracht-wrijving-veer', 'Waarom remt een auto met ABS korter?', 'Waarom kan je met ABS blijven sturen, en waarom is de remweg op asfalt meestal korter?'),
('zwaartekracht-wrijving-veer', 'net voor de fiets schuift: dat is F<sub>w,s,max</sub>.', 'net voor de fiets schuift: dat is ongeveer F<sub>w,s,max</sub> van de achterband (genoeg om ondergronden te vergelijken).'),
# L7 gewicht als voorwerp
('zwaartekracht-wrijving-veer', 'Je hangt hetzelfde gewicht aan een veer', 'Je hangt hetzelfde blokje aan een veer'),
('zwaartekracht-wrijving-veer', 'Twee veren krijgen hetzelfde gewicht.', 'Aan twee veren hangt hetzelfde blokje.'),
# M2 schijnbare verhoging: geen oogpunt O
('lichtbreking', 'Twee lichtstralen vertrekken uit punt V. Je oog is in punt O. Teken het oog in O, de normalen, de gebroken stralen naar het oog, de verlengden en het schijnbare punt V\'.',
 'Twee lichtstralen vertrekken uit punt V. Ze breken aan het wateroppervlak en vallen in je oog, dat van boven kijkt. Teken de normalen, de gebroken stralen (van de normaal weg), de verlengden en het schijnbare punt V\'.'),
# L7 symbolen en woorden
('weerkaatsing', 'ook al geldt i = r?', 'ook al geldt Î = R̂?'),
('lichtbreking', 'Als i groter is dan g, …', 'Als Î groter is dan Ĝ, …'),
('lichtbreking', '<li>ze breekt van de normaal af</li>', '<li>ze breekt van de normaal weg</li>'),
('lichtbreking', 'de stralen breken aan het wateroppervlak van de normaal af, en je ogen verlengen ze rechtdoor',
 'de stralen breken aan het wateroppervlak van de normaal weg, en je hersenen volgen het licht in een rechte lijn terug'),
# T1 fata morgana
('lichtbreking', 'Licht van de lucht wordt vlak boven de weg totaal weerkaatst naar je oog.', 'Licht van de lucht buigt vlak boven de weg zo sterk af dat het terug omhoog gaat, alsof het weerkaatst wordt, naar je oog.'),
# L6 vijf kenmerken
('weerkaatsing', 'Welke vier kenmerken heeft het beeld?', 'Welke vijf kenmerken heeft het beeld?'),
('weerkaatsing', '<span class="stap">2</span> Virtueel, rechtop, even groot, even ver achter de spiegel.', '<span class="stap">2</span> Virtueel, rechtop, even groot, even ver achter de spiegel en spiegelbeeldig.'),
('weerkaatsing', 'vier kenmerken.</span> <span class="antw">→ virtueel, rechtop, even groot, even ver</span>', 'vijf kenmerken.</span> <span class="antw">→ virtueel, rechtop, even groot, even ver, spiegelbeeldig</span>'),
# L5 voorkennis en Test jezelf in H2 krachten
('krachten-beweging', '<li>Waar begint een krachtpijl?<details class="kijk-antw"><summary>Antwoord</summary><p>In het aangrijpingspunt, op het voorwerp waarop de kracht werkt.</p></details></li>',
 '<li>Zet 2,4 km om naar meter.<details class="kijk-antw"><summary>Antwoord</summary><p>k = 10³, dus 2,4 km = 2,4 · 10³ m.</p></details></li>'),
('krachten-beweging', '<li>Geef de vier kenmerken van een vector.<details class="kijk-antw"><summary>Antwoord</summary><p>Aangrijpingspunt, richting, zin en grootte.</p></details></li>',
 '<li>Hoeveel beduidende cijfers heeft 0,0450 m?<details class="kijk-antw"><summary>Antwoord</summary><p>3: de nullen vooraan tellen niet, de laatste 0 wel.</p></details></li>'),
('krachten-beweging', '2. Wat is het verschil tussen een elastische en een plastische vervorming?', '2. Geef een voorbeeld van een statisch en van een dynamisch effect van een kracht.'),
('krachten-beweging', '<span class="stap">2</span> Elastisch: het voorwerp krijgt zijn vorm terug. Plastisch: de vervorming blijft.',
 '<span class="stap">2</span> Statisch: je drukt een spons in (het voorwerp vervormt). Dynamisch: je schopt een bal weg (de bewegingstoestand verandert).'),
# L10/L4/T4 snelheid 3NW
('snelheid', '<span class="nr">1</span>Puntmassa en baan', '<span class="nr">1.1</span>Puntmassa en baan'),
('snelheid', '<span class="nr">1</span>Positie, tijdstip, verplaatsing en tijdsverloop', '<span class="nr">1.2</span>Positie, tijdstip, verplaatsing en tijdsverloop'),
('snelheid', '<span class="nr">2.2</span>De x(t)- en v(t)-grafiek van een ERB', '<span class="nr">2.3</span>De x(t)- en v(t)-grafiek van een ERB'),
('snelheid', '<span class="nr">2.2</span>Bewegingstoestanden en de oppervlakte onder v(t)', '<span class="nr">2.4</span>Bewegingstoestanden en de oppervlakte onder v(t)'),
('snelheid', 'Hoe snel de tram in elk stuk reed, bereken je in 2.2.', 'Hoe snel de tram in elk stuk reed, bereken je in 2.3.'),
('snelheid', '<b>Kijk terug naar de figuur.</b> Hoe zie je in x(t)', '<b>Kijk terug naar de x(t)-grafieken.</b> Hoe zie je in x(t)'),
('snelheid', '<b>Bewegingstoestanden</b>: x(t) steeds steiler = versnellen,', '<b>Bewegingstoestanden</b> (bij beweging vooruit): x(t) steeds steiler = versnellen,'),
]

ZIN = {   # "Van pijlen naar zinnen": een voorbeeld uit het eigen vak in plaats van druk
 'zien-door-licht': ('voorwerp houdt licht tegen → schaduw', '"<b>Doordat</b> het voorwerp het licht tegenhoudt, ontstaat er een schaduw." of "Het voorwerp houdt het licht tegen. <b>Daardoor</b> ontstaat er een schaduw."'),
 'krachten-beweging': ('F<sub>r</sub> tegen v in → trager', '"<b>Doordat</b> de resulterende kracht tegen de snelheid in wijst, gaat de fiets trager." of "De resulterende kracht wijst tegen de snelheid in. <b>Daardoor</b> gaat de fiets trager."'),
 'krachten-3aso': ('F<sub>r</sub> tegen v in → trager', '"<b>Doordat</b> de resulterende kracht tegen de snelheid in wijst, gaat de fiets trager." of "De resulterende kracht wijst tegen de snelheid in. <b>Daardoor</b> gaat de fiets trager."'),
 'ladingen': ('elektronen erbij → negatief geladen', '"<b>Doordat</b> de ballon elektronen krijgt, wordt hij negatief geladen." of "De ballon krijgt elektronen. <b>Daardoor</b> wordt hij negatief geladen."'),
 'waterhuishouding-planten': ('veel water verliezen → huidmondjes dicht', '"<b>Doordat</b> de plant veel water verliest, gaan de huidmondjes dicht." of "De plant verliest veel water. <b>Daardoor</b> gaan de huidmondjes dicht."'),
 'zenuwstelsel': ('impuls in het eindknopje → neurotransmitter vrij', '"<b>Doordat</b> de impuls in het eindknopje aankomt, komt er neurotransmitter vrij." of "De impuls komt in het eindknopje aan. <b>Daardoor</b> komt er neurotransmitter vrij."'),
 'chemie-wetenschap': ('nieuwe stof → chemisch verschijnsel', '"<b>Omdat</b> er een nieuwe stof ontstaat, is het een chemisch verschijnsel." of "Er ontstaat een nieuwe stof. <b>Daarom</b> is het een chemisch verschijnsel."'),
}
ZIN_OUD = ('<i>vaker botsen → grotere druk</i>',
           '"<b>Doordat</b> de deeltjes vaker botsen, wordt de druk groter." of "De deeltjes botsen vaker. <b>Daardoor</b> wordt de druk groter."')

if __name__ == '__main__':
    for pags, oud, nieuw in P3:
        for naam in pags.split():
            f = pagina(naam); s = f.read_text(encoding='utf-8')
            if oud in s and (nieuw not in s or oud not in nieuw):
                f.write_text(s.replace(oud, nieuw), encoding='utf-8')
            elif oud not in s and nieuw not in s:
                print('NIET GEVONDEN', naam, oud[:60])
    for naam, (pijl, zin) in ZIN.items():
        f = pagina(naam); s = f.read_text(encoding='utf-8')
        s = s.replace(ZIN_OUD[0], f'<i>{pijl}</i>').replace(ZIN_OUD[1], zin)
        f.write_text(s, encoding='utf-8')
    # delen per hoofdstuk nummeren (Thema 2 van 3NW): hoofdstuk.deel, zoals het leerstofoverzicht
    NR = {'zwaartekracht-wrijving-veer': {'1': '1.1', '2': '4.1', '3': '4.2', '4': '4.3', '5': '4.4', '6': '5.1', '7': '5.2', '8': '6.1'},
          'krachten-beweging': {'1': '2.1', '2': '2.2', '3': '2.3', '4': '2.4', '5': '3.1', '6': '3.2'},
          'krachtmoment': {'1': '7.1', '2': '7.2', '3': '7.3'}}
    import re
    for naam, kaart in NR.items():
        f = pagina(naam); s = f.read_text(encoding='utf-8')
        s = re.sub(r'(<h2[^>]*><span class="nr">)(\d)(</span>)', lambda m: m.group(1) + kaart.get(m.group(2), m.group(2)) + m.group(3), s)
        s = re.sub(r'Het antwoord valt in deel (\d) ', lambda m: f'Het antwoord valt in deel {kaart.get(m.group(1), m.group(1))} ', s)
        f.write_text(s, encoding='utf-8')
