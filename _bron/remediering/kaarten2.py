# Remediëring: kaarten voor het 2de en 3de trimester (en 3ASO fysica). Uitgevoerd in bouw_rem.py na K en V.
# Zelfde vorm als K: (id, groep, titel, cursus, strategie dag 1, opdracht dag 1, tool, oefeningen dag 2, extra tool)
K += [
 # ---------------- Fysica 3de jaar (3NW)
 ('zw-wrijving-veer', 'Fysica 3de jaar', 'Rekenen, zwaartekracht, wrijving en veerkracht', 'cursus-zwaartekracht-wrijving-veer.html', 'schema',
  'Teken een boek op een tafel en duid F_z, F_N en F_G aan: in welk punt, op welk voorwerp. Teken daarna een kist die over de vloer schuift, met de wrijvingskracht. Schrijf bij elke kracht wie ze uitoefent.',
  ('krachten.html#zw4', 'Krachten · drie krachten'), [11, 17, 23, 27], ('krachten.html#oef', 'Oefenen in de tool')),
 ('krachtmoment', 'Fysica 3de jaar', 'Krachtmoment en evenwicht', 'cursus-krachtmoment.html', 'redenering',
  'Leg uit waarom je een deur makkelijker opent als je ver van de scharnieren duwt. Gebruik de woorden kracht, krachtarm, draaipunt en moment. Leg daarna uit wanneer een wip in evenwicht is.',
  ('krachten.html#km3', 'Krachten · de wip'), [2, 4, 5], ('krachten.html#oef', 'Oefenen in de tool')),
 ('snelheid-3nw', 'Fysica 3de jaar', 'Snelheid', 'cursus-snelheid.html', 'schema',
  'Teken een x(t)-grafiek van een wandeling: 10 s stilstaan, dan 20 s aan 2 m/s, dan 10 s aan 4 m/s. Teken eronder de v(t)-grafiek. Schrijf bij elk stuk de soort beweging.',
  ('snelheid-afgelegde-weg.html#s2', 'Snelheid · x(t)-grafiek'), [2, 3, 4, 7], ('snelheid-afgelegde-weg.html', 'Oefenen in de tool')),
 # ---------------- Fysica 4de jaar
 ('energie-behoud', 'Fysica 4de jaar', 'Behoud van energie', 'cursus-energie-behoud.html', 'redenering',
  'Een bal valt van 2 m hoog. Leg uit welke energie verandert in welke, bovenaan, halfweg en net voor de grond. Gebruik de woorden gravitationele potentiële energie, kinetische energie, behoud en wrijving.',
  ('energie-vermogen.html#s9', 'Energie · energiebehoud'), [3, 4, 6, 9], ('energie-vermogen.html#s10', 'Oefenen in de tool')),
 ('warmte', 'Fysica 4de jaar', 'Warmte', 'cursus-warmte.html', 'toets',
  'Schrijf met je cursus dicht: het verschil tussen warmte en temperatuur, de formule Q = c · m · ΔT met de eenheden, en de drie manieren van warmtetransport met een voorbeeld. Kijk na en verbeter in het groen.',
  ('warmte-gassen.html#w2', 'Warmte · opwarmen'), [3, 4, 6, 7], ('warmte-gassen.html#oef', 'Oefenen in de tool')),
 ('faseovergangen', 'Fysica 4de jaar', 'Faseovergangen', 'cursus-faseovergangen.html', 'schema',
  'Teken de opwarmcurve van ijs van −20 °C tot stoom van 120 °C. Benoem elk stuk: opwarmen of faseovergang. Schrijf bij elk stuk de formule die je gebruikt.',
  ('warmte-gassen.html#f1', 'Warmte · faseovergangen'), [1, 4, 5, 7], ('warmte-gassen.html#oef', 'Oefenen in de tool')),
 ('gaswetten', 'Fysica 4de jaar', 'Gaswetten', 'cursus-gaswetten.html', 'redenering',
  'Leg met het deeltjesmodel uit waarom de druk in een band stijgt als hij warm wordt. Leg daarna uit waarom je bij de gaswetten in kelvin rekent.',
  ('warmte-gassen.html#g1', 'Gassen · gaswetten'), [3, 4, 5, 6], ('warmte-gassen.html#oef', 'Oefenen in de tool')),
 ('lading-stroom', 'Fysica 4de jaar', 'Lading, stroom en spanning', 'cursus-lading-stroom.html', 'toets',
  'Schrijf met je cursus dicht de formules voor stroomsterkte en spanning, met de eenheden. Teken een eenvoudige kring en duid de stroomzin aan. Kijk na en verbeter in het groen.',
  ('elektriciteit.html#e2', 'Elektriciteit · stroom'), [2, 3, 4, 5], ('elektriciteit.html#oef', 'Oefenen in de tool')),
 ('stroomkring', 'Fysica 4de jaar', 'De stroomkring en de wet van Ohm', 'cursus-stroomkring.html', 'schema',
  'Teken een kring met een batterij, een lamp, een ampèremeter en een voltmeter. Schrijf bij elke meter waarom hij in serie of parallel staat. Schrijf de wet van Ohm met de eenheden.',
  ('elektriciteit.html#e5', 'Elektriciteit · meters'), [1, 2, 3, 5], ('elektriciteit.html#oef', 'Oefenen in de tool')),
 ('schakelingen-4nw', 'Fysica 4de jaar', 'Serie- en parallelschakeling', 'cursus-schakelingen-4nw.html', 'redenering',
  'Leg uit wat er gebeurt met de stroom en de spanning als je een lamp bijplaatst: eens in serie, eens parallel. Gebruik de woorden substitutieweerstand, stroomsterkte en spanning.',
  ('elektriciteit.html#e8', 'Elektriciteit · schakelingen'), [1, 3, 4, 5], ('elektriciteit.html#oef', 'Oefenen in de tool')),
 # ---------------- Fysica 5de jaar
 ('magnetisme', 'Fysica 5de jaar', 'Magnetisme', 'cursus-magnetisme.html', 'schema',
  'Teken het veld rond een staafmagneet en rond een spoel met stroom. Duid de noordpool en de zuidpool aan en de zin van de veldlijnen. Schrijf erbij hoe je met je rechterhand de noordpool van de spoel vindt.',
  ('elektromagnetisme.html#m2', 'Elektromagnetisme · veldlijnen'), [1, 3, 5, 6], ('elektromagnetisme.html#oef', 'Oefenen in de tool')),
 ('lorentzkracht', 'Fysica 5de jaar', 'Lorentzkracht', 'cursus-lorentzkracht.html', 'redenering',
  'Leg uit hoe een elektromotor draait. Gebruik de woorden magnetisch veld, stroom, lorentzkracht en rechterhandregel. Leg ook uit wat er verandert als je de stroom omkeert.',
  ('elektromagnetisme.html#k1', 'Elektromagnetisme · lorentzkracht'), [1, 2, 4, 6], ('elektromagnetisme.html#oef', 'Oefenen in de tool')),
 ('inductie', 'Fysica 5de jaar', 'Elektromagnetische inductie', 'cursus-inductie.html', 'redenering',
  'Leg uit wanneer er een inductiestroom ontstaat in een spoel. Leg daarna met de wet van Lenz uit in welke zin die stroom loopt als je een noordpool nadert. Gebruik de woorden flux, verandering en tegenwerken.',
  ('elektromagnetisme.html#i1', 'Elektromagnetisme · inductie'), [1, 3, 5, 2], ('elektromagnetisme.html#oef', 'Oefenen in de tool')),
 ('atoommodel', 'Fysica 5de jaar', 'Het atoom en de kern', 'cursus-atoommodel.html', 'toets',
  'Schrijf met je cursus dicht: de deeltjes in de kern, wat A en Z betekenen, en hoe een atoom licht uitzendt. Kijk na en verbeter in het groen.',
  ('kernfysica.html#a1', 'Kernfysica · het atoom'), [3, 4, 6, 7], ('kernfysica.html#oef', 'Oefenen in de tool')),
 ('kernverval', 'Fysica 5de jaar', 'Kernverval', 'cursus-kernverval.html', 'schema',
  'Maak een tabel van α-, β⁻- en γ-verval: wat komt eruit, wat gebeurt er met het massagetal en het atoomnummer, hoe diep dringt het door. Schrijf bij elke soort één vervalvergelijking.',
  ('kernfysica.html#v1', 'Kernfysica · verval'), [2, 3, 4, 1], ('kernfysica.html#oef', 'Oefenen in de tool')),
 ('radioactiviteit', 'Fysica 5de jaar', 'Toepassingen van radioactiviteit', 'cursus-radioactiviteit.html', 'redenering',
  'Leg het verschil uit tussen bestraling en besmetting, met een voorbeeld van elk. Leg daarna uit hoe je met koolstof-14 de ouderdom van een bot bepaalt.',
  ('kernfysica.html#r4', 'Kernfysica · dosis'), [3, 4, 5, 6], ('kernfysica.html#oef', 'Oefenen in de tool')),
 # ---------------- Fysica 3ASO
 ('krachten-3aso', 'Fysica 3ASO', 'Krachten', 'cursus-krachten-3aso.html', 'schema',
  'Teken een doos met een duwkracht van 60 N naar rechts, op schaal (1 cm ≙ 20 N), met een schaallijn van 1 cm. Teken daarna een boek op een tafel met F_z, F_N en F_G. Schrijf bij elke kracht wie ze uitoefent en op wat.',
  ('krachten-beweging-3aso.html#s0b', 'Krachten · tekenen op schaal'), [12, 13, 24, 1], ('krachten-3aso.html#oef', 'Oefenen in de tool')),
 ('traagheid-3aso', 'Fysica 3ASO', 'Kracht en beweging', 'cursus-krachten-3aso.html', 'redenering',
  'Leg in vier stappen (vóór, wat verandert er, traagheid, gevolg) uit waarom je in een bus naar voren valt als hij remt, en naar achteren als hij vertrekt. Leg daarna uit wat er gebeurt met een kar als de resulterende kracht mee, tegen of 0 N is.',
  ('krachten-beweging-3aso.html#s3', 'Kracht en beweging · de slee'), [19, 1, 2, 3], ('krachten-beweging-3aso.html#s6', 'Bekijk de voorbeelden in de tool')),
 ('snelheid-3aso', 'Fysica 3ASO', 'Snelheid', 'cursus-snelheid-3aso.html', 'schema',
  'Teken een x(t)-grafiek: 10 s stilstaan op 100 m, dan 20 s aan 5 m/s. Teken eronder de v(t)-grafiek. Schrijf bij elk stuk: stilstand of ERB.',
  ('snelheid-3aso.html#s3', 'Snelheid · grafieken'), [5, 1, 2, 3], ('snelheid-3aso.html', 'Oefenen in de tool')),
 # ---------------- Chemie 3de jaar
 ('chemie-ionvorming', 'Chemie 3de jaar', 'Ionvorming', 'cursus-chemie-ionvorming.html', 'schema',
  'Teken het schillenmodel van natrium en van chloor. Teken met een pijl hoe één elektron overgaat. Teken daarna de twee ionen en schrijf de lading erbij.',
  ('chemie-ionvorming.html#lesA', 'Ionvorming · ionen bouwen'), [1, 3, 4, 5], ('chemie-ionvorming.html', 'Oefenen in de tool')),
 ('chemie-samenstelling', 'Chemie 3de jaar', 'Samenstelling van stoffen', 'cursus-chemie-samenstelling.html', 'toets',
  'Schrijf met je cursus dicht: het verschil tussen een enkelvoudige en een samengestelde stof, met twee voorbeelden, en wat de index en de coëfficiënt in 3 H₂O betekenen. Kijk na en verbeter in het groen.',
  ('chemie-samenstelling.html#lesB', 'Samenstelling · formules lezen'), [2, 3, 6, 7], ('chemie-samenstelling.html', 'Oefenen in de tool')),
 ('chemie-bindingen', 'Chemie 3de jaar', 'Chemische bindingen', 'cursus-chemie-bindingen.html', 'schema',
  'Maak een tabel met de ionbinding, de atoombinding en de metaalbinding: tussen welke atomen, wat gebeurt er met de elektronen, één voorbeeld.',
  ('chemie-samenstelling.html#lesC', 'Bindingen'), [1, 2, 3], ('chemie-samenstelling.html', 'Oefenen in de tool')),
 ('chemie-reactiewetten', 'Chemie 3de jaar', 'Reactiewetten', 'cursus-chemie-reactiewetten.html', 'elkaar',
  'Balanceer door elkaar: Mg + O₂ → MgO, H₂ + Cl₂ → HCl en Zn + HCl → ZnCl₂ + H₂. Tel telkens de atomen links en rechts. Schrijf erbij welke wet je gebruikt.',
  ('chemie-reactie.html#lesB', 'Reacties · balanceren'), [3, 4, 5, 7], ('chemie-reactie.html', 'Oefenen in de tool')),
 ('chemie-energie', 'Chemie 3de jaar', 'Energie bij reacties', 'cursus-chemie-energie.html', 'schema',
  'Teken een energiediagram van een exo-energetische en van een endo-energetische reactie. Duid de reagentia, de reactieproducten en de pijl aan. Schrijf bij elk één voorbeeld.',
  ('chemie-reactie.html#lesC', 'Reacties · energie'), [1, 2, 3, 4], ('chemie-reactie.html', 'Oefenen in de tool')),
 # ---------------- Biologie 3de jaar
 ('bio-klieren', 'Biologie 3de jaar', 'Reactie door klieren', 'cursus-klieren.html', 'schema',
  'Maak een tabel met exocriene en endocriene klieren: waar gaat de stof naartoe, twee voorbeelden van elk. Schrijf er de definitie van een hormoon onder.',
  ('biologie-klieren.html#lesB', 'Klieren · exocrien'), [1, 3, 5, 2], ('biologie-klieren.html#lesE', 'Oefen alle lesdoelen')),
 ('bio-zenuwstelsel', 'Biologie 3de jaar', 'Het zenuwstelsel', 'cursus-zenuwstelsel.html', 'schema',
  'Teken een neuron en benoem de delen. Teken daarna een synaps en leg in drie zinnen uit hoe de impuls de synaptische spleet oversteekt.',
  ('biologie-zenuwstelsel.html#lesB', 'Zenuwstelsel · neuron en synaps'), [1, 3, 4, 5], ('biologie-zenuwstelsel.html#lesE', 'Oefen alle lesdoelen')),
 ('bio-coordinatie', 'Biologie 3de jaar', 'Coördinatie van reacties', 'cursus-coordinatie.html', 'redenering',
  'Leg uit wat er gebeurt als je je hand op een hete pan legt. Gebruik de woorden receptor, sensorisch neuron, ruggenmerg, motorisch neuron en reflex. Leg daarna uit hoe insuline de bloedsuikerspiegel regelt.',
  ('biologie-zenuwstelsel.html#lesC', 'Coördinatie · reflex'), [1, 3, 4, 5], ('biologie-zenuwstelsel.html#lesD', 'Bekijk de bloedsuikerspiegel in de tool')),
]

V.update({
'zw-wrijving-veer': [
 (2, 'Een astronaut heeft op aarde een massa van 80 kg. Wat is zijn massa op de maan? Is de zwaartekracht op de maan groter of kleiner? Leg uit.', 'De massa blijft 80 kg. De zwaartekracht is kleiner, want de zwaarteveldsterkte op de maan is kleiner (1,6 N/kg).'),
 (3, 'Een kist staat op een helling en schuift niet. Welke kracht houdt ze tegen? Wat gebeurt er als je de helling steiler maakt? Leg uit.', 'De statische wrijvingskracht. Bij een steilere helling moet de wrijving groter worden. Wordt ze groter dan de maximale statische wrijving, dan schuift de kist.'),
 ('mc', 'Een veer met k = 200 N/m wordt 5,0 cm uitgerekt. Hoe groot is de veerkracht?', ['1000 N', '10 N', '40 N', '0,25 N'], 1, 'F_v = k · Δl = 200 N/m · 0,050 m = 10 N. Zet de uitrekking eerst om naar meter.')],
'krachtmoment': [
 (2, 'Je draait een bout los met een sleutel van 20 cm en een kracht van 50 N, loodrecht op de sleutel. Bereken het moment.', 'M = F · r = 50 N · 0,20 m = 10 N · m.'),
 (3, 'Op een wip zit een kind van 30 kg op 2,0 m van het draaipunt. Waar moet een kind van 40 kg zitten voor evenwicht? Leg uit.', 'Moment links = moment rechts: 30 · 2,0 = 40 · r, dus r = 1,5 m. Het zwaardere kind zit dichter bij het draaipunt.'),
 ('mc', 'Wanneer is een lichaam in rust in statisch evenwicht?', ['Als er geen krachten werken.', 'Als de som van de krachten nul is en de som van de momenten nul is.', 'Als alleen de som van de krachten nul is.', 'Als alle krachten even groot zijn.'], 1, 'Is alleen de som van de krachten nul, dan kan het lichaam nog draaien, zoals een stuur.')],
'snelheid-3nw': [
 (2, 'Een tram rijdt 600 m in 1,5 min. Bereken de gemiddelde snelheid in m/s en in km/h.', 'v = 600 m / 90 s = 6,7 m/s; 6,7 m/s = 6,7 · 3,6 km/h = 24 km/h.'),
 (3, 'Twee x(t)-grafieken zijn rechten. De ene is steiler dan de andere. Wat zegt dat over de snelheid? Wat betekent een horizontaal stuk?', 'Steiler = grotere snelheid (grotere helling Δx/Δt). Horizontaal = de positie verandert niet: stilstand.'),
 ('mc', 'In een v(t)-grafiek is de oppervlakte onder de lijn …', ['de snelheid', 'de verplaatsing', 'de tijd', 'de versnelling'], 1, 'Oppervlakte = v · Δt = Δx: de verplaatsing.')],
'energie-behoud': [
 (2, 'Een appel van 0,20 kg valt van 1,8 m. Bereken de snelheid net voor de grond (zonder wrijving).', 'm · g · h = ½ · m · v² → v = √(2 · 9,81 · 1,8) = 5,9 m/s.'),
 (3, 'Een stuiterbal komt na elke bots minder hoog. Is de wet van behoud van energie dan fout? Leg uit.', 'Nee. De totale energie blijft gelijk, maar bij elke bots wordt een deel omgezet in warmte en geluid. Die energie is niet nuttig voor de beweging.'),
 ('mc', 'Een lamp krijgt 60 J elektrische energie en geeft 6 J licht. Wat is het rendement?', ['6 %', '10 %', '54 %', '90 %'], 1, 'η = nuttige energie / toegevoerde energie = 6 J / 60 J = 0,10 = 10 %.')],
'warmte': [
 (2, 'Bereken de warmte om 2,0 kg water op te warmen van 20 °C tot 70 °C (c = 4186 J/(kg·°C)).', 'Q = c · m · ΔT = 4186 · 2,0 · 50 = 4,2 · 10⁵ J.'),
 (3, 'Een metalen lepel en een houten lepel liggen even lang in hete soep. Waarom voelt de metalen lepel warmer aan? Gebruik het woord geleiding.', 'Metaal is een goede warmtegeleider: de warmte gaat snel van de soep naar je hand. Hout geleidt slecht.'),
 ('mc', 'Welke vorm van warmtetransport is er bij de zon die de aarde verwarmt?', ['geleiding', 'stroming', 'straling', 'verdamping'], 2, 'Tussen zon en aarde is er geen stof: alleen straling kan warmte overbrengen.')],
'faseovergangen': [
 (2, 'Waarom blijft de temperatuur 0 °C zolang ijs smelt, ook al warm je verder op?', 'De toegevoegde warmte gaat naar het smelten (latente warmte): de deeltjes komen los uit hun rooster, maar bewegen niet sneller.'),
 (3, 'Je zweet bij het sporten. Leg uit waarom dat je lichaam afkoelt.', 'Zweet verdampt. Verdampen vraagt warmte, die komt van je huid. Zo verliest je lichaam warmte.'),
 ('mc', 'Hoe heet de overgang van gas naar vast?', ['sublimeren', 'desublimeren', 'condenseren', 'stollen'], 1, 'Gas → vast heet desublimeren (bv. ijsbloemen op een autoruit in de winter). Vast → gas is sublimeren.')],
'gaswetten': [
 (2, 'Een gas heeft bij constante temperatuur 2,0 L en 1,0 · 10⁵ Pa. Je drukt het samen tot 1,0 L. Hoe groot is de druk?', 'p · V is constant: p₂ = 1,0 · 10⁵ Pa · 2,0 L / 1,0 L = 2,0 · 10⁵ Pa.'),
 (3, 'Een spuitbus mag niet in de zon liggen. Leg uit met het deeltjesmodel.', 'Bij hogere temperatuur bewegen de deeltjes sneller en botsen ze vaker en harder tegen de wand. De druk stijgt: de bus kan ontploffen.'),
 ('mc', 'Bij constant volume verdubbelt de absolute temperatuur. Wat doet de druk?', ['halveert', 'blijft gelijk', 'verdubbelt', 'wordt 4 keer zo groot'], 2, 'p/T is constant bij constant volume: dubbele T geeft dubbele p.')],
'lading-stroom': [
 (2, 'Door een lamp gaat 0,50 A. Hoeveel lading gaat er in 2,0 min door de lamp?', 'Q = I · Δt = 0,50 A · 120 s = 60 C.'),
 (3, 'Een batterij van 9 V en een van 1,5 V geven elk 1 C lading. Welke geeft meer energie? Leg uit met de betekenis van spanning.', 'De 9 V-batterij: spanning is energie per lading. 1 C krijgt 9 J tegenover 1,5 J.'),
 ('mc', 'In welke zin loopt de conventionele stroom buiten de bron?', ['van − naar +', 'van + naar −', 'in beide zinnen', 'er loopt geen stroom'], 1, 'Afspraak: de conventionele stroom loopt buiten de bron van de pluspool naar de minpool.')],
'stroomkring': [
 (2, 'Over een weerstand staat 6,0 V en er gaat 0,30 A door. Bereken de weerstand.', 'R = U / I = 6,0 V / 0,30 A = 20 Ω.'),
 (3, 'Waarom zet je een ampèremeter in serie en een voltmeter parallel? Leg uit.', 'De ampèremeter meet de stroom die door het onderdeel gaat: de stroom moet erdoor, dus in serie. De voltmeter meet het spanningsverschil over het onderdeel: parallel, over de twee aansluitingen.'),
 ('mc', 'Wat gebeurt er bij kortsluiting?', ['de stroom wordt nul', 'de stroom wordt heel groot', 'de spanning wordt groter', 'de lamp brandt feller'], 1, 'Bij kortsluiting gaat de stroom langs een weg met bijna geen weerstand: de stroom wordt heel groot.')],
'schakelingen-4nw': [
 (2, 'R₁ = 10 Ω en R₂ = 30 Ω staan in serie op 12 V. Bereken de stroomsterkte.', 'R_s = 40 Ω; I = 12 V / 40 Ω = 0,30 A.'),
 (3, 'Je plaatst een extra lamp parallel bij een lamp in huis. Wat gebeurt er met de stroom uit het stopcontact en met de helderheid van de eerste lamp? Leg uit.', 'De stroom uit het stopcontact wordt groter (extra tak). De eerste lamp brandt even fel: over elke tak staat dezelfde spanning.'),
 ('mc', 'Twee weerstanden van 20 Ω staan parallel. Hoe groot is de substitutieweerstand?', ['40 Ω', '20 Ω', '10 Ω', '5 Ω'], 2, 'Twee gelijke weerstanden parallel: de helft, 10 Ω. Parallel is altijd kleiner dan de kleinste.')],
'magnetisme': [
 (2, 'Hoe lopen de veldlijnen buiten een staafmagneet? En binnenin?', 'Buiten van N naar Z, binnenin van Z naar N: het zijn gesloten lijnen.'),
 (3, 'Je verdubbelt de stroom in een spoel en ook het aantal windingen per meter. Wat gebeurt er met de magnetische inductie? Leg uit.', 'B = μ₀ · n · I: beide verdubbelen, dus B wordt 4 keer zo groot.'),
 ('mc', 'Een kompasnaald staat naast een draad met stroom. Hoe staat de naald?', ['evenwijdig met de draad', 'raakt aan cirkels rond de draad', 'altijd naar het noorden', 'loodrecht naar de draad toe'], 1, 'De veldlijnen rond een rechte draad zijn cirkels: de naald staat raak aan die cirkels.')],
'lorentzkracht': [
 (2, 'Een draad van 0,10 m met 2,0 A ligt loodrecht in een veld van 0,50 T. Bereken de lorentzkracht.', 'F_L = B · I · l = 0,50 T · 2,0 A · 0,10 m = 0,10 N.'),
 (3, 'Een elektron en een proton gaan met dezelfde snelheid een magnetisch veld in. Buigen ze naar dezelfde kant? Leg uit.', 'Nee: hun lading is tegengesteld, dus de lorentzkracht heeft een tegengestelde zin. Ze buigen naar de andere kant.'),
 ('mc', 'Bij de rechterhandregel wijst de middelvinger naar …', ['de stroom I', 'het veld B', 'de lorentzkracht F_L', 'de noordpool'], 2, 'Duim = I, wijsvinger = B, middelvinger = F_L.')],
'inductie': [
 (2, 'Wanneer ontstaat er een inductiespanning in een spoel?', 'Als de magnetische flux door de spoel verandert: magneet bewegen, veld sterker of zwakker maken, of de spoel draaien.'),
 (3, 'Een magneet valt traag door een koperen buis. Leg uit met de wet van Lenz.', 'In de buis ontstaan wervelstromen. Hun veld werkt de oorzaak (de vallende magneet) tegen: de magneet wordt afgeremd.'),
 ('mc', 'Je houdt een magneet stil in een spoel. Wat meet de voltmeter?', ['een grote spanning', '0 V', 'een spanning die steeds wisselt', 'de spanning van de magneet'], 1, 'Geen verandering van flux, dus geen inductiespanning.')],
'atoommodel': [
 (2, 'Een kern heeft A = 23 en Z = 11. Hoeveel protonen en neutronen?', '11 protonen en 23 − 11 = 12 neutronen.'),
 (3, 'Waarom zendt elk element een eigen lijnenspectrum uit? Leg uit met energieniveaus.', 'De energieniveaus verschillen per element. Een elektron dat terugvalt, zendt een foton uit met precies het energieverschil: elk element heeft zo eigen kleuren.'),
 ('mc', 'Wat toonde het goudfolie-experiment van Rutherford aan?', ['Elektronen bestaan.', 'Een atoom heeft een kleine, zware, positieve kern.', 'Atomen zijn ondeelbaar.', 'Licht is een golf.'], 1, 'De meeste deeltjes gingen rechtdoor, enkele kaatsten terug: er is een kleine, zware, positieve kern.')],
'kernverval': [
 (2, 'Radium-226 (Z = 88) vervalt door α-verval. Wat zijn A en Z van de dochterkern?', 'A = 222, Z = 86 (radon).'),
 (3, 'Een bron heeft een halveringstijd van 5 dagen. Na hoeveel dagen is er nog ⅛ over? Leg uit.', '½ → ¼ → ⅛: drie halveringstijden, dus 15 dagen.'),
 ('mc', 'Welke straling wordt tegengehouden door een blad papier?', ['α', 'β⁻', 'γ', 'alle drie'], 0, 'α-deeltjes zijn groot en zwaar: papier houdt ze tegen.')],
'radioactiviteit': [
 (2, 'Wat is het verschil tussen bestraling en besmetting?', 'Bij bestraling word je getroffen door straling van een bron buiten je lichaam. Bij besmetting komt radioactieve stof op of in je lichaam.'),
 (3, 'Waarom gebruikt men in een kerncentrale geen fusie maar fissie? Wat is het verschil?', 'Fissie: een zware kern splitst. Fusie: lichte kernen smelten samen. Fusie vraagt enorme temperaturen die nog niet stabiel haalbaar zijn op aarde.'),
 ('mc', 'In welke eenheid druk je de equivalente dosis uit?', ['gray (Gy)', 'sievert (Sv)', 'becquerel (Bq)', 'joule (J)'], 1, 'De equivalente dosis houdt rekening met de soort straling: in sievert.')],
'krachten-3aso': [
 (2, 'Teken in gedachten een kracht van 80 N met de schaal 1 cm ≙ 20 N. Hoe lang is de pijl?', '80 N : 20 N = 4 → 4 cm.'),
 (3, 'Een fles van 1,5 kg staat op een tafel. Geef de drie krachten: wie oefent ze uit, op wat, en hoe groot (zwaarteveldsterkte: 10 N/kg)?', 'F_z: door de aarde op de fles, 15 N. F_N: door de tafel op de fles, 15 N omhoog. F_G: door de fles op de tafel, 15 N omlaag.'),
 ('mc', 'Je knijpt in een stressbal. Welk effect heeft de kracht?', ['statisch', 'dynamisch', 'allebei', 'geen'], 0, 'De vorm verandert: statisch effect.')],
'traagheid-3aso': [
 (2, 'Waarom draag je een gordel in de auto? Gebruik het woord traagheid.', 'Remt de auto, dan wil je lichaam door traagheid even snel verder. De gordel houdt je tegen.'),
 (3, 'Op een kar werken 40 N naar rechts en 40 N naar links. De kar rijdt al naar rechts. Wat gebeurt er? Leg uit.', 'F_r = 0 N. De kar behoudt haar bewegingstoestand: ze rijdt even snel rechtdoor (traagheid).'),
 ('mc', 'Een fietser rijdt naar rechts. De resulterende kracht wijst naar links. Wat gebeurt er?', ['hij gaat sneller', 'hij gaat trager', 'hij maakt een bocht', 'er verandert niets'], 1, 'F_r tegen de bewegingszin in: trager.')],
'snelheid-3aso': [
 (2, 'Zet 54 km/h om naar m/s.', '54 km/h = <span class="fr"><span>54</span><span>3,6</span></span> m/s = 15 m/s.'),
 (3, 'Een bus rijdt 30 km in 40 min. Is 45 km/h ook zijn snelheid aan een rood licht? Leg uit.', 'Nee: 45 km/h is de gemiddelde snelheid. Aan het rood licht is de ogenblikkelijke snelheid 0 km/h.'),
 ('mc', 'Hoe zie je in een x(t)-grafiek dat een voorwerp stilstaat?', ['een schuine lijn', 'een horizontale lijn', 'een verticale lijn', 'een lijn door de oorsprong'], 1, 'De positie verandert niet: een horizontaal stuk.')],
'chemie-ionvorming': [
 (2, 'Welk ion vormt magnesium (groep 2)? Leg uit met de valentie-elektronen.', 'Mg geeft 2 valentie-elektronen af en krijgt een edelgasconfiguratie: Mg²⁺.'),
 (3, 'Een leerling schrijft Cl⁺ voor het ion van chloor. Wat is er fout? Leg uit.', 'Chloor heeft 7 valentie-elektronen en neemt er één op: het wordt negatief, Cl⁻.'),
 ('mc', 'Hoeveel elektronen heeft het ion O²⁻? (Z = 8)', ['6', '8', '10', '16'], 2, '8 elektronen + 2 opgenomen = 10 elektronen.')],
'chemie-samenstelling': [
 (2, 'Is O₂ een enkelvoudige of een samengestelde stof? En CO₂? Leg uit.', 'O₂ is enkelvoudig: één soort atomen. CO₂ is samengesteld: twee soorten atomen.'),
 (3, 'Hoeveel atomen van elke soort zitten er in 2 H₂SO₄?', 'H: 2 · 2 = 4, S: 2 · 1 = 2, O: 2 · 4 = 8.'),
 ('mc', 'Water ontleden in waterstofgas en zuurstofgas is …', ['een synthese', 'een analyse', 'een fysisch verschijnsel', 'een mengsel scheiden'], 1, 'Een samengestelde stof ontleden in eenvoudigere stoffen is een analyse.')],
'chemie-bindingen': [
 (2, 'Welke binding zit er in NaCl, in H₂O en in koper?', 'NaCl: ionbinding (metaal + niet-metaal). H₂O: atoombinding (niet-metalen). Koper: metaalbinding.'),
 (3, 'Waarom geleidt een koperdraad elektrische stroom? Leg uit met de metaalbinding.', 'In een metaal bewegen vrije elektronen tussen de positieve metaalionen. Die elektronen kunnen de stroom dragen.'),
 ('mc', 'Bij een atoombinding …', ['geven atomen elektronen af', 'delen twee atomen een elektronenpaar', 'trekken ionen elkaar aan', 'bewegen vrije elektronen'], 1, 'Twee niet-metaalatomen delen een gemeenschappelijk elektronenpaar.'),
 (3, 'Stel de formule op van magnesium en chloor. Geef ook de systematische naam.', 'Mg²⁺ en Cl⁻, verhouding 1 op 2: MgCl₂. Eerst magnesium, dan di (index 2) en chloride: magnesiumdichloride.')],
'chemie-reactiewetten': [
 (2, 'Balanceer: Na + Cl₂ → NaCl.', '2 Na + Cl₂ → 2 NaCl.'),
 (3, '12 g magnesium reageert volledig met zuurstofgas. Er ontstaat 20 g magnesiumoxide. Hoeveel zuurstofgas reageerde? Welke wet gebruik je?', 'Wet van behoud van massa (Lavoisier): 20 g − 12 g = 8 g zuurstofgas.'),
 ('mc', 'Wat mag je NIET veranderen om te balanceren?', ['de coëfficiënt', 'de index', 'het aantal deeltjes', 'de volgorde van de stoffen'], 1, 'De index verandert de stof zelf. Balanceren doe je alleen met coëfficiënten.')],
'chemie-energie': [
 (2, 'Een koud kompres wordt koud als je erop drukt. Is de reactie exo- of endo-energetisch? Leg uit.', 'Endo-energetisch: de reactie neemt energie op uit de omgeving, daardoor wordt het kompres koud.'),
 (3, 'In een energiediagram liggen de reactieproducten lager dan de reagentia. Wat betekent dat? Geef een voorbeeld.', 'De reactie geeft energie af: exo-energetisch. Bijvoorbeeld een verbranding.'),
 ('mc', 'Welke reactie is exo-energetisch?', ['ijs dat smelt', 'aardgas dat verbrandt', 'fotosynthese', 'een koud kompres'], 1, 'Verbranding geeft warmte en licht af: exo-energetisch.')],
'bio-klieren': [
 (2, 'Wat is het verschil tussen excretie en secretie? Geef van elk een voorbeeld.', 'Excretie: afvalstoffen verwijderen (urine). Secretie: nuttige stoffen maken en afgeven (speeksel, hormonen).'),
 (3, 'De alvleesklier is zowel exocrien als endocrien. Leg uit.', 'Ze geeft verteringssappen via een afvoerbuis aan de darm (exocrien) en insuline en glucagon aan het bloed (endocrien).'),
 ('mc', 'Een endocriene klier geeft haar stoffen af aan …', ['de huid', 'het bloed', 'de darm', 'een afvoerbuis'], 1, 'Endocriene klieren hebben geen afvoerbuis: hormonen gaan in het bloed.')],
'bio-zenuwstelsel': [
 (2, 'Wat hoort bij het centraal zenuwstelsel en wat bij het perifeer zenuwstelsel?', 'CZS: hersenen en ruggenmerg. PZS: de zenuwen naar en van de rest van het lichaam.'),
 (3, 'Een sensorisch neuron is beschadigd. Wat merk je als iemand je hand aanraakt? Leg uit.', 'Je voelt niets: de impuls van de receptor bereikt het centraal zenuwstelsel niet.'),
 ('mc', 'Wat steekt de synaptische spleet over?', ['een elektrische impuls', 'een neurotransmitter', 'een hormoon in het bloed', 'een zenuwcel'], 1, 'Het eerste neuron geeft een neurotransmitter af die naar het volgende neuron gaat.')],
'bio-coordinatie': [
 (2, 'Wat is het verschil tussen een reflex en een bewuste beweging?', 'Een reflex gaat snel en onbewust via het ruggenmerg. Een bewuste beweging gaat via de hersenen en duurt langer.'),
 (3, 'Na een maaltijd stijgt de bloedsuikerspiegel. Leg uit hoe het lichaam die terug laat dalen. Is dat negatieve of positieve feedback?', 'De alvleesklier geeft insuline af. Cellen nemen suiker op, de lever slaat suiker op. De spiegel daalt: negatieve feedback.'),
 ('mc', 'Welk stelsel werkt meestal het snelst?', ['het hormoonstelsel', 'het zenuwstelsel', 'ze zijn even snel', 'het spierstelsel'], 1, 'Impulsen langs zenuwen gaan veel sneller dan hormonen via het bloed.')],
})
