# Oefening "Van pijlen naar zinnen": een redenering met pijlen omzetten naar correct Nederlands met verbindingswoorden.
# Per cursuspagina twee ketens met een modelantwoord. Wordt gebruikt door nieuw_formaat.pagina().

VERBIND = '''<p>In een redenering schrijf je vaak pijlen: <i>vaker botsen → grotere druk</i>. Dat is een goede kladversie. In een antwoord schrijf je volzinnen met <b>verbindingswoorden</b>.</p>
<table class="vb grid"><tr><th>oorzaak</th><td><b>omdat</b>, <b>doordat</b> (werkwoord achteraan) · <b>want</b> (gewone volgorde)</td></tr>
<tr><th>gevolg</th><td><b>dus</b>, <b>daardoor</b>, <b>daarom</b> (werkwoord meteen erna) · <b>zodat</b> (werkwoord achteraan)</td></tr>
<tr><th>voorwaarde</th><td><b>als</b> … , <b>dan</b> …</td></tr>
<tr><th>volgorde</th><td><b>eerst</b>, <b>daarna</b>, <b>ten slotte</b></td></tr>
<tr><th>tegenstelling</th><td><b>maar</b>, <b>toch</b></td></tr></table>
<p><i>vaker botsen → grotere druk</i> wordt: "<b>Doordat</b> de deeltjes vaker botsen, wordt de druk groter." of "De deeltjes botsen vaker. <b>Daardoor</b> wordt de druk groter."</p>'''

Z = {
 # ---------------- biologie
 'cursus-waterhuishouding-planten.html': [
  ('watertekort → sluitcellen verliezen water → turgor daalt → huidmondjes sluiten → minder verdamping',
   'Bij een watertekort verliezen de sluitcellen water. Daardoor daalt de turgor, zodat de huidmondjes sluiten. Daarom verdampt de plant minder water.'),
  ('wortelhaartjes → grote oppervlakte → veel wateropname',
   'De wortelhaartjes maken de oppervlakte van de wortel groot. Daardoor kan de wortel veel water tegelijk opnemen.')],
 'cursus-homeostase.html': [
  ('bloedsuiker stijgt → alvleesklier maakt insuline → bloedsuiker daalt → negatieve feedback',
   'Als de bloedsuiker stijgt, maakt de alvleesklier insuline. Daardoor daalt de bloedsuiker weer. Omdat de reactie de verandering tegenwerkt, is dit negatieve feedback.'),
  ('weeën → meer oxytocine (hormoon) → sterkere weeën → positieve feedback',
   'De weeën zorgen voor meer oxytocine (een hormoon), en dat hormoon maakt de weeën sterker. Omdat de reactie de verandering versterkt, is dit positieve feedback.')],
 'cursus-receptoren.html': [
  ('prikkel duurt lang → prikkeldrempel stijgt → minder impulsen → je merkt de prikkel niet meer',
   'Omdat de prikkel lang duurt, stijgt de prikkeldrempel. Daardoor stuurt de receptor minder impulsen, zodat je de prikkel niet meer merkt.'),
  ('geluid → mechanoreceptoren → impuls → hersenen',
   'Het geluid prikkelt de mechanoreceptoren in je oor. Die zetten de prikkel om in een impuls, en die impuls gaat naar de hersenen.')],
 'cursus-oog.html': [
  ('weinig licht → pupil wordt groot → meer licht in het oog',
   'Als er weinig licht is, wordt de pupil groot. Zo komt er meer licht in het oog.'),
  ('weinig licht → alleen staafjes werken → staafjes zien geen kleur → alles grijs',
   'Bij weinig licht werken alleen de staafjes. Omdat staafjes geen kleur zien, zie je in het donker alles grijs.')],
 'cursus-receptoren-organismen.html': [
  ('licht van één kant → stengel groeit naar het licht → meer fotosynthese',
   'Doordat het licht van één kant komt, groeit de stengel naar het licht. Daardoor kan de plant meer fotosynthese doen.'),
  ('vleermuis maakt geluid → echo → mechanoreceptoren → vindt de mug',
   'De vleermuis maakt hoge geluiden. Ze vangt de echo op met de mechanoreceptoren in haar oren, zodat ze de mug ook in het donker vindt.')],
 'cursus-reageren.html': [
  ('geur van wafels → chemoreceptoren → hersenen → speekselklieren → speeksel · onbewust',
   'De geur van wafels prikkelt de chemoreceptoren in je neus. Die sturen een impuls naar de hersenen. Daarna maken de speekselklieren speeksel. Dat gebeurt onbewust.'),
  ('hete pot → pijnreceptoren → reflex → hand terug',
   'Als je een hete pot aanraakt, worden je pijnreceptoren geprikkeld. Daardoor trek je je hand terug voor je erover nadenkt: dat is een reflex.')],
 'cursus-spieren.html': [
  ('biceps trekt samen → arm buigt → triceps wordt uitgerekt',
   'Als de biceps samentrekt, buigt de arm. Daardoor wordt de triceps uitgerekt.'),
  ('kringspieren achter de hap trekken samen → slokdarm daar nauw → hap gaat naar de maag',
   'Achter de hap trekken de kringspieren samen, zodat de slokdarm daar nauw wordt. Daardoor wordt de hap naar de maag geduwd.')],
 # ---------------- chemie
 'cursus-chemie-wetenschap.html': [
  ('papier verbrandt → nieuwe stof → chemisch',
   'Als papier verbrandt, ontstaat er een nieuwe stof. Daarom is verbranden een chemisch verschijnsel.'),
  ('suiker lost op → je proeft de suiker nog → geen nieuwe stof → fysisch',
   'Suiker die oplost, blijft suiker, want je proeft ze nog. Er ontstaat dus geen nieuwe stof: oplossen is een fysisch verschijnsel.')],
 'cursus-chemie-mengsels.html': [
  ('melk → vetbolletjes onder de microscoop → heterogeen',
   'Onder een microscoop zie je vetbolletjes in melk. Omdat je de bestanddelen kan zien, is melk een heterogeen mengsel.'),
  ('massa hangt af van de grootte → geen stofeigenschap',
   'De massa hangt af van hoe groot het voorwerp is. Daarom is massa geen stofeigenschap, maar een voorwerpseigenschap.')],
 'cursus-chemie-scheidingstechnieken.html': [
  ('magneet → oplossen en filtreren → uitdampen (zand, zout en ijzer)',
   'Eerst haal je het ijzer eruit met een magneet. Daarna los je het zout op in water en filtreer je het zand eruit. Ten slotte damp je het water uit, zodat het zout overblijft.'),
  ('zand heeft een grotere massadichtheid dan water → zakt naar de bodem → water afgieten → decanteren',
   'Omdat zand een grotere massadichtheid heeft dan water, zakt het naar de bodem. Daarna giet je het water voorzichtig af: dat is decanteren.')],
 'cursus-chemie-atomen-elementen.html': [
  ('bijna alle deeltjes rechtdoor → atoom vooral leeg · een paar terug → kleine, zware kern',
   'Omdat bijna alle deeltjes rechtdoor gingen, besloot Rutherford dat het atoom vooral lege ruimte is. Een paar deeltjes kaatsten terug, dus moest er een kleine, zware kern zijn.'),
  ('nieuw experiment → oud model klopt niet → nieuw model → dynamisch',
   'Als een nieuw experiment iets toont dat het oude model niet kan verklaren, past men het model aan. Daarom noemen we het atoommodel dynamisch.')],
 'cursus-chemie-atoombouw.html': [
  ('5 elektronen → 5 protonen → atoomnummer 5 → boor',
   'Het atoom heeft 5 elektronen. Omdat een neutraal atoom evenveel protonen als elektronen heeft, heeft het ook 5 protonen. Het atoomnummer is dus 5: het is boor.'),
  ('K-schil vol (2) → L-schil vol (8) → 11de elektron op de M-schil',
   'De K-schil is vol met 2 elektronen en de L-schil met 8. Daarom komt het 11de elektron op de M-schil.')],
 'cursus-chemie-pse.html': [
  ('zelfde groep → evenveel valentie-elektronen → zelfde chemische eigenschappen',
   'Natrium en kalium staan in dezelfde groep. Daardoor hebben ze evenveel valentie-elektronen, zodat ze op dezelfde manier reageren.'),
  ('lage elektronegativiteit → geeft een elektron af → edelgasconfiguratie',
   'Natrium heeft een lage elektronegativiteit. Daarom geeft het gemakkelijk een elektron af, zodat het een edelgasconfiguratie krijgt.')],
 # ---------------- fysica 3NW
 'cursus-zien-door-licht.html': [
  ('maan → weerkaatst zonlicht → licht in je oog → je ziet de maan',
   'De maan maakt zelf geen licht, maar ze weerkaatst het licht van de zon. Doordat dat licht in je oog komt, zie je de maan.'),
  ('licht gaat rechtdoor → voorwerp houdt licht tegen → schaduw',
   'Omdat licht rechtdoor gaat, kan het niet om een voorwerp heen. Daardoor ontstaat er achter het voorwerp een schaduw.')],
 'cursus-weerkaatsing.html': [
  ('ruw oppervlak → licht alle kanten op → van overal zichtbaar',
   'Een muur heeft een ruw oppervlak. Daardoor weerkaatst het licht alle kanten op, zodat je de muur van overal ziet.'),
  ('beeld even ver achter de spiegel → afstand tot je beeld = 2 × afstand tot de spiegel',
   'Omdat het beeld even ver achter de spiegel staat als jij ervoor, is de afstand tot je beeld twee keer de afstand tot de spiegel.')],
 'cursus-lichtbreking.html': [
  ('water → lucht: dicht → ijl → van de normaal weg → voorwerp lijkt hoger',
   'Het licht gaat van water naar lucht, dus van dicht naar ijl. Daardoor breekt het van de normaal weg. Omdat je oog de gebroken straal terug verlengt, lijkt het voorwerp hoger te liggen.'),
  ('dicht → ijl en i > g → geen gebroken straal → totale weerkaatsing',
   'Als het licht van dicht naar ijl gaat en de invalshoek groter is dan de grenshoek, is er geen gebroken straal meer. Het licht wordt dan totaal weerkaatst.')],
 'cursus-lenzen.html': [
  ('voorwerp tussen F en 2F → beeld reëel, omgekeerd en vergroot → beamer',
   'Als het voorwerp tussen F en 2F staat, is het beeld reëel, omgekeerd en vergroot. Daarom gebruikt een beamer die positie.'),
  ('voorwerp binnen F → stralen gaan uit elkaar → verlengden snijden → virtueel beeld',
   'Staat het voorwerp binnen F, dan gaan de stralen na de lens uit elkaar. Alleen hun verlengden snijden, dus het beeld is virtueel.')],
 'cursus-krachten-beweging.html': [
  ('remmen → resulterende kracht tegen de beweging → snelheid neemt af',
   'Als een auto remt, werkt de resulterende kracht tegen de beweging in. Daardoor neemt de snelheid af.'),
  ('resulterende kracht = 0 → snelheid verandert niet → rust of ERB',
   'Als de resulterende kracht nul is, verandert de snelheid niet. Het voorwerp blijft dus stilstaan of beweegt even snel rechtdoor.')],
 'cursus-zwaartekracht-wrijving-veer.html': [
  ('volle kast → grotere normaalkracht → grotere maximale statische wrijvingskracht → moeilijker te verschuiven',
   'Een volle kast oefent een grotere kracht uit op de vloer, zodat de normaalkracht groter is. Daardoor is ook de maximale statische wrijvingskracht groter. Daarom is een volle kast moeilijker te verschuiven.'),
  ('wielen blokkeren → banden schuiven → dynamische wrijving → kleiner → langere remweg',
   'Als de wielen blokkeren, schuiven de banden over de weg. Dan werkt de dynamische wrijving, en die is kleiner dan de statische. Daardoor wordt de remweg langer.')],
 # ---------------- fysica 3ASO
 'cursus-krachten-3aso.html': [
  ('volle winkelkar → grotere massa → meer traagheid → moeilijker te stoppen',
   'Een volle winkelkar heeft een grotere massa. Daardoor heeft ze meer traagheid, zodat ze moeilijker te stoppen is.'),
  ('veer verder uitgerekt → grotere veerkracht',
   'Hoe verder je een veer uitrekt, hoe groter de veerkracht. Als je de uitrekking verdubbelt, verdubbelt dus ook de veerkracht.')],
 'cursus-snelheid-3aso.html': [
  ('steilere x(t)-grafiek → meer meter per seconde → grotere snelheid',
   'Hoe steiler de x(t)-grafiek, hoe meer meter het voorwerp per seconde aflegt. Daarom betekent een steilere grafiek een grotere snelheid.'),
  ('tram staat stil → positie verandert niet → horizontaal stuk in de x(t)-grafiek',
   'Als de tram stilstaat, verandert zijn positie niet. Daardoor is de x(t)-grafiek daar een horizontaal stuk.')],
 # ---------------- fysica 4NW
 'cursus-druk-vaste-stoffen.html': [
  ('scherp mes → kleine oppervlakte → grote druk → snijdt makkelijk',
   'Een scherp mes heeft een kleine oppervlakte. Daardoor is de druk groot bij dezelfde kracht, zodat het mes makkelijk snijdt.'),
  ('sneeuwschoenen → grote oppervlakte → kleine druk → je zakt niet weg',
   'Omdat sneeuwschoenen een grote oppervlakte hebben, is de druk op de sneeuw klein. Daarom zak je niet weg.')],
 'cursus-druk-gassen.html': [
  ('temperatuur stijgt → deeltjes sneller → vaker en harder botsen → druk stijgt',
   'Als de temperatuur stijgt, bewegen de deeltjes sneller. Daardoor botsen ze vaker en harder tegen de wand, zodat de druk stijgt.'),
  ('lucht onder zuignap weg → onderdruk → buitenlucht drukt zuignap vast',
   'Onder de zuignap is de lucht weggeduwd, dus daar is er onderdruk. De lucht buiten oefent daardoor een grotere kracht uit en drukt de zuignap vast.')],
 'cursus-druk-vloeistoffen.html': [
  ('dieper → meer water erboven → grotere hydrostatische druk',
   'Hoe dieper je komt, hoe meer water er boven je is. Daardoor is de hydrostatische druk groter.'),
  ('kleine kracht op kleine zuiger → druk overal gelijk (Pascal) → grote kracht op grote zuiger',
   'Je oefent een kleine kracht uit op de kleine zuiger. Omdat de druk volgens Pascal overal even groot is, ontstaat er een grote kracht op de grote zuiger.')],
 'cursus-archimedes.html': [
  ('ondervlak dieper → grotere druk onder dan boven → kracht naar boven',
   'Het ondervlak ligt dieper dan het bovenvlak. Daardoor is de druk onderaan groter, zodat er een kracht naar boven overblijft: de archimedeskracht.'),
  ('zwemblaas groter → volume groter → archimedeskracht groter → vis stijgt',
   'Als de vis zijn zwemblaas groter maakt, wordt zijn volume groter. Daardoor wordt de archimedeskracht groter dan de zwaartekracht, dus de vis stijgt.')],
 'cursus-energie-systemen.html': [
  ('overschot stroom → water omhoog pompen → elektrische energie wordt potentiële energie',
   'Als er een overschot aan stroom is, pompt de centrale water omhoog. Zo wordt de elektrische energie opgeslagen als gravitationele potentiële energie.'),
  ('snelheid × 2 → kinetische energie × 4 → langere remweg',
   'Als de snelheid 2 keer zo groot wordt, wordt de kinetische energie 4 keer zo groot. Daarom is de remweg veel langer.')],
 'cursus-arbeid-vermogen.html': [
  ('kracht loodrecht op verplaatsing → cos 90° = 0 → geen arbeid',
   'Als de kracht loodrecht op de verplaatsing staat, is cos 90° gelijk aan nul. Daardoor levert de kracht geen arbeid.'),
  ('groter vermogen → meer joule per seconde → sneller klaar',
   'Een toestel met een groter vermogen zet meer joule per seconde om. Daardoor is het sneller klaar met dezelfde hoeveelheid energie.')],
 # ---------------- fysica 5Wet
 'cursus-ladingen.html': [
  ('ballon over haar wrijven → elektronen gaan naar de ballon → ballon negatief, haar positief',
   'Als je een ballon over je haar wrijft, gaan er elektronen van je haar naar de ballon. Daardoor wordt de ballon negatief en je haar positief.'),
  ('negatieve staaf bij metalen bol → vrije elektronen weggeduwd → kant bij de staaf positief → aantrekking',
   'De negatieve staaf duwt de vrije elektronen van de bol naar de verre kant. Daardoor wordt de kant bij de staaf positief, zodat de bol aangetrokken wordt.')],
 'cursus-coulomb.html': [
  ('afstand × 2 → r² × 4 → kracht ÷ 4',
   'Als de afstand 2 keer zo groot wordt, wordt r² 4 keer zo groot. Daarom wordt de coulombkracht 4 keer zo klein.'),
  ('tegengestelde ladingen → aantrekking → kracht naar de andere lading toe',
   'Omdat de ladingen een tegengesteld teken hebben, trekken ze elkaar aan. De kracht op elke lading wijst dus naar de andere lading.')],
 'cursus-elektrisch-veld.html': [
  ('negatieve lading → kracht tegen het veld in',
   'Omdat het een negatieve lading is, werkt de kracht tegen de zin van het veld in.'),
  ('auto is een kooi van Faraday → veld binnenin nul → veilig bij onweer',
   'Een auto is een kooi van Faraday, dus binnenin is het elektrisch veld nul. Daardoor zit je veilig tijdens een onweer.')],
 'cursus-potentiaal.html': [
  ('elektron beweegt naar + plaat → veld verricht positieve arbeid → potentiële energie daalt → kinetische energie stijgt',
   'Het elektron beweegt naar de positieve plaat. Daarbij verricht het veld positieve arbeid, zodat de potentiële energie daalt en de kinetische energie stijgt.'),
  ('langs equipotentiaalvlak → potentiaal gelijk → geen arbeid',
   'Als je een lading langs een equipotentiaalvlak verplaatst, blijft de potentiaal gelijk. Daarom kost dat geen arbeid.')],
 'cursus-schakelingen.html': [
  ('extra tak parallel → substitutieweerstand kleiner → totale stroom groter',
   'Als je een extra tak parallel schakelt, wordt de substitutieweerstand kleiner. Daardoor wordt de totale stroom groter.'),
  ('één lampje in serie kapot → kring onderbroken → alle lampjes uit',
   'Als in een serieschakeling één lampje kapotgaat, is de stroomkring onderbroken. Dan gaan alle lampjes uit.')],
 'cursus-klieren.html': [
  ('schrik → bijnier maakt adrenaline → in het bloed → hart klopt sneller',
   'Als je schrikt, maakt de bijnier adrenaline. Dat hormoon gaat in het bloed, zodat je hart sneller klopt.'),
  ('warm → zweetklieren maken zweet → zweet verdampt → je koelt af',
   'Als het warm is, maken de zweetklieren meer zweet. Het zweet verdampt op je huid. Daardoor koel je af.')],
}

# ---------------- hoofdstukken 2de en 3de trimester (december 2026)
Z.update({
 'cursus-zenuwstelsel.html': [
  ('impuls komt in het eindknopje → neurotransmitter in de synaptische spleet → bindt op receptoren → nieuwe impuls',
   'Als de impuls in het eindknopje komt, gaat er neurotransmitter in de synaptische spleet. Die bindt op de receptoreiwitten van het volgende neuron. Daardoor ontstaat er een nieuwe impuls.'),
  ('myelineschede → impuls springt → snellere geleiding',
   'Doordat het axon een myelineschede heeft, springt de impuls van opening tot opening. Daardoor gaat de geleiding sneller.')],
 'cursus-coordinatie.html': [
  ('hete pan → impuls via het ruggenmerg → spier trekt samen → hand weg vóór je pijn voelt',
   'Als je een hete pan aanraakt, gaat de impuls via het ruggenmerg meteen naar de spier. Daardoor trek je je hand weg, nog voor je de pijn voelt.'),
  ('na het eten → bloedsuiker stijgt → alvleesklier maakt insuline → bloedsuiker daalt',
   'Na het eten stijgt de bloedsuiker. Daarom maakt de alvleesklier insuline, zodat de bloedsuiker weer daalt.')],
 'cursus-chemie-ionvorming.html': [
  ('natrium heeft 1 valentie-elektron → geeft het af → volle buitenste schil → Na⁺',
   'Omdat natrium maar 1 valentie-elektron heeft, geeft het dat elektron af. Daardoor is de buitenste schil vol en ontstaat Na⁺.'),
  ('chloor heeft 7 valentie-elektronen → neemt 1 elektron op → meer elektronen dan protonen → Cl⁻',
   'Chloor heeft 7 valentie-elektronen, dus neemt het 1 elektron op. Daardoor heeft het meer elektronen dan protonen, zodat het negatief geladen wordt.')],
 'cursus-chemie-samenstelling.html': [
  ('één soort atomen in een deeltje → enkelvoudige stof',
   'Als een deeltje maar één soort atomen bevat, is de stof enkelvoudig.'),
  ('water ontleden met stroom → waterstofgas en zuurstofgas → analyse',
   'Met elektrische stroom ontleed je water in waterstofgas en zuurstofgas. Omdat één stof in eenvoudigere stoffen uiteenvalt, is dit een analyse.')],
 'cursus-chemie-bindingen.html': [
  ('metaal + niet-metaal → metaal geeft elektronen af → ionen → ionbinding',
   'Als een metaal en een niet-metaal reageren, geeft het metaal elektronen af. Daardoor ontstaan ionen, en die trekken elkaar aan: een ionbinding.'),
  ('vrije elektronen in een metaal → kunnen bewegen → metaal geleidt stroom',
   'In een metaal zitten vrije elektronen. Doordat ze kunnen bewegen, geleidt een metaal stroom.')],
 'cursus-chemie-reactiewetten.html': [
  ('gesloten fles → gas kan niet ontsnappen → massa blijft gelijk',
   'Omdat de fles gesloten is, kan het gas niet ontsnappen. Daardoor blijft de massa gelijk.'),
  ('atomen gaan niet verloren → links en rechts evenveel atomen → coëfficiënten aanpassen',
   'Bij een reactie gaan er geen atomen verloren. Daarom moeten er links en rechts evenveel atomen staan, en pas je de coëfficiënten aan.')],
 'cursus-chemie-energie.html': [
  ('reactie geeft energie af → omgeving warmt op → exo-energetisch',
   'Als een reactie energie afgeeft, warmt de omgeving op. Daarom is de reactie exo-energetisch.'),
  ('producten liggen hoger in het diagram → energie opgenomen → endo-energetisch',
   'In het diagram liggen de producten hoger dan de reagentia. Dus heeft de reactie energie opgenomen: ze is endo-energetisch.')],
 'cursus-energie-behoud.html': [
  ('bal valt → gravitationele energie daalt → kinetische energie stijgt → totale energie blijft gelijk',
   'Als de bal valt, daalt zijn gravitationele energie en stijgt zijn kinetische energie. De totale energie blijft gelijk.'),
  ('lamp wordt warm → deel van de energie is niet nuttig → rendement kleiner dan 100 %',
   'Doordat de lamp warm wordt, is een deel van de energie niet nuttig. Daarom is het rendement kleiner dan 100 %.')],
 'cursus-warmte.html': [
  ('warm blok raakt koud blok → warmte gaat van warm naar koud → temperaturen gelijk → thermisch evenwicht',
   'Als een warm blok een koud blok raakt, gaat er warmte van warm naar koud. Dat gaat door tot de temperaturen gelijk zijn: dan is er thermisch evenwicht.'),
  ('water heeft een grote c → warmt traag op → zee houdt het klimaat mild',
   'Water heeft een grote specifieke warmtecapaciteit, dus het warmt traag op en koelt traag af. Daardoor is het klimaat aan zee milder.')],
 'cursus-faseovergangen.html': [
  ('ijs smelt → warmte maakt de deeltjes los → temperatuur blijft 0 °C',
   'Als ijs smelt, maakt de warmte de deeltjes los van elkaar. Daardoor blijft de temperatuur 0 °C, tot alles gesmolten is.'),
  ('zweet verdampt → neemt warmte op uit je huid → je koelt af',
   'Zweet verdampt op je huid en neemt daarbij warmte op uit je huid. Daardoor koel je af.')],
 'cursus-gaswetten.html': [
  ('volume kleiner → deeltjes botsen vaker tegen de wand → druk groter',
   'Als het volume kleiner wordt, botsen de deeltjes vaker tegen de wand. Daardoor wordt de druk groter.'),
  ('gas warmer → deeltjes sneller → harder en vaker botsen → druk groter',
   'Als het gas warmer wordt, bewegen de deeltjes sneller. Ze botsen vaker en harder tegen de wand, zodat de druk stijgt.')],
 'cursus-lading-stroom.html': [
  ('ballon krijgt elektronen → een teveel aan elektronen → negatief geladen',
   'Doordat de ballon elektronen krijgt, heeft hij een teveel aan elektronen. Daarom is hij negatief geladen.'),
  ('metaal heeft vrije elektronen → elektronen kunnen bewegen → geleider',
   'Een metaal heeft vrije elektronen die kunnen bewegen. Daardoor is het een geleider.')],
 'cursus-stroomkring.html': [
  ('grotere spanning → grotere stroom → weerstand constant (wet van Ohm)',
   'Als de spanning groter wordt, wordt ook de stroom groter. Omdat de weerstand constant blijft, geldt de wet van Ohm.'),
  ('te veel toestellen → stroom te groot → zekering onderbreekt de kring',
   'Als er te veel toestellen aanstaan, wordt de stroom te groot. Daardoor onderbreekt de zekering de kring.')],
 'cursus-schakelingen-4nw.html': [
  ('weerstand parallel bijzetten → extra weg voor de stroom → totale weerstand kleiner',
   'Als je een weerstand parallel bijzet, krijgt de stroom een extra weg. Daardoor wordt de totale weerstand kleiner.'),
  ('serieschakeling → één weg → één lamp stuk → alles uit',
   'In een serieschakeling is er maar één weg voor de stroom. Als één lamp stukgaat, gaan dus alle lampen uit.')],
 'cursus-krachtmoment.html': [
  ('langere krachtarm → groter moment → minder kracht nodig',
   'Met een langere krachtarm wordt het moment groter. Daarom heb je minder kracht nodig.'),
  ('lijn door Z valt buiten het steunvlak → zwaartekracht doet draaien → kast valt om',
   'Als de lijn door het zwaartepunt buiten het steunvlak valt, doet de zwaartekracht de kast draaien. Daardoor valt ze om.')],
 'cursus-snelheid.html': [
  ('grafiek steiler → meer meter per seconde → grotere snelheid',
   'Hoe steiler de x(t)-grafiek, hoe meer meter er per seconde bijkomt. Daardoor is de snelheid groter.'),
  ('v = 0 → oppervlakte groeit niet → positie blijft gelijk',
   'Als de snelheid 0 is, groeit de oppervlakte onder de v(t)-grafiek niet. Daarom blijft de positie gelijk.')],
 'cursus-magnetisme.html': [
  ('magneet in de buurt → weissgebieden richten zich → ijzer wordt magnetisch',
   'Als je een magneet in de buurt brengt, richten de weissgebieden in het ijzer zich. Daardoor wordt het ijzer zelf magnetisch.'),
  ('meer windingen en een ijzeren kern → sterker veld → sterke elektromagneet',
   'Met meer windingen en een ijzeren kern wordt het magnetisch veld sterker. Zo maak je een sterke elektromagneet.')],
 'cursus-lorentzkracht.html': [
  ('lorentzkracht loodrecht op v → richting verandert → cirkelbaan',
   'Omdat de lorentzkracht altijd loodrecht op de snelheid staat, verandert alleen de richting. Daardoor beschrijft het deeltje een cirkelbaan.'),
  ('stroom in een winding in een veld → twee tegengestelde krachten → koppel → winding draait',
   'Als er stroom door een winding in een magnetisch veld loopt, werken er twee tegengestelde krachten. Die vormen een koppel, zodat de winding draait.')],
 'cursus-inductie.html': [
  ('magneet beweegt naar de spoel → flux verandert → inductiespanning',
   'Als de magneet naar de spoel beweegt, verandert de flux door de spoel. Daardoor ontstaat er een inductiespanning.'),
  ('inductiestroom → werkt de oorzaak tegen → magneet wordt afgeremd (Lenz)',
   'De inductiestroom werkt de oorzaak van zijn ontstaan tegen. Daarom wordt de magneet afgeremd: dat is de wet van Lenz.')],
 'cursus-atoommodel.html': [
  ('proton = u + u + d → +⅔ + ⅔ − ⅓ → lading +1',
   'Een proton bestaat uit twee up-quarks en één down-quark. Als je hun ladingen optelt, krijg je +1.'),
  ('sterke wisselwerking → houdt de nucleonen samen → kern valt niet uit elkaar',
   'De sterke wisselwerking houdt de nucleonen samen. Daardoor valt de kern niet uit elkaar, ook al stoten de protonen elkaar af.')],
 'cursus-kernverval.html': [
  ('te veel neutronen → neutron wordt proton → β⁻-verval → Z + 1',
   'Als een kern te veel neutronen heeft, wordt een neutron een proton. Dat is β⁻-verval, zodat het atoomnummer met 1 stijgt.'),
  ('α ioniseert sterk → verliest snel zijn energie → dringt weinig door',
   'Omdat α-straling sterk ioniseert, verliest ze snel haar energie. Daardoor dringt ze weinig door.')],
 'cursus-radioactiviteit.html': [
  ('neutron splijt U-235 → 3 nieuwe neutronen → splijten nieuwe kernen → kettingreactie',
   'Als een neutron een U-235-kern splijt, komen er 3 nieuwe neutronen vrij. Die splijten nieuwe kernen. Zo ontstaat een kettingreactie.'),
  ('besmetting → bron in het lichaam → blijft bestralen',
   'Bij besmetting zit de radioactieve stof in je lichaam. Daardoor blijft ze je bestralen, ook als je weggaat.')],
})
