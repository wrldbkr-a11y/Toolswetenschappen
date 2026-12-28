"""Verklaren met een ketting — 4NW en 5Wet (december 2026, vraag van S).

Per thema één verklaarpatroon als Ken dit (met uitgewerkt voorbeeld), in het eerste hoofdstuk van het thema.
Per hoofdstuk één ketting-oefening met afbouwende steun binnen het thema:
eerste hoofdstuk ordenen (één strook die er niet bij hoort + "Waarom komt … vóór …?"), daarna welke schakel ontbreekt?,
laatste hoofdstuk zelf bouwen (in de klas). Oefeningen K1 (eigen schakelaar opl_k3…). Idempotent. Daarna lettertype.py.
"""
import re
R = '/home/claude/toolswetenschappen/'
_k2 = open(R + '_bron/kijk/ketting2.py', encoding='utf-8').read().split('# ---------------------------------------------------------------- inhoud')[0]
exec(_k2)          # ketting, ken, oef, ordenen, ontbreekt, zelf, LEEG, CSS


def _k3(html):
    return html.replace('data-vrij="opl_k2', 'data-vrij="opl_k3')


L4 = ['<b>Van:</b> wat zie je? Wat verandert er?',
      'Wat gebeurt er met de kracht, de oppervlakte of de deeltjes?',
      'Wordt de druk groter of kleiner?',
      'Een verschil in druk geeft een kracht: in welke zin?',
      '<b>Tot:</b> wat je moet verklaren.']
E4 = ['<b>Van:</b> de begintoestand: wat beweegt, hoe hoog, wat is warm?',
      'Welke energievorm neemt af?',
      'Welke energievorm neemt toe? De totale energie blijft gelijk; een deel wordt warmte.',
      'Wat is daardoor het gevolg voor de snelheid, de hoogte of de temperatuur?',
      '<b>Tot:</b> wat je moet verklaren.']
W4 = ['<b>Van:</b> wat gebeurt er met de temperatuur of de warmte?',
      'Daardoor bewegen de deeltjes sneller of trager.',
      'Daardoor botsen ze vaker of harder, of komen ze los van elkaar.',
      'Gevolg: de druk, de temperatuur of de fase verandert.',
      '<b>Tot:</b> wat je moet verklaren.']
EL4 = ['<b>Van:</b> wat verandert er in de kring: de spanning, de weerstand of het aantal toestellen?',
       'Welke regel of wet gebruik je? (geleider of isolator, wet van Ohm, serie of parallel)',
       'Wat gebeurt er daardoor met de stroomsterkte?',
       'Gevolg: warmte, een lamp die feller brandt, een zekering die springt …',
       '<b>Tot:</b> wat je moet verklaren.']
V5 = ['<b>Van:</b> wat verandert er? (een lading, een afstand, een stroom, een tijd …)',
      'Welke wet of formule hoort erbij?',
      'Hoeveel keer verandert de grootheid? (evenredig, omgekeerd evenredig, met het kwadraat)',
      'Gevolg: wat gebeurt er met de kracht, het veld, de spanning of de hoeveelheid?',
      '<b>Tot:</b> wat je moet verklaren.']

KEN = {
 'cursus-druk-vaste-stoffen': ken('Verklaren met druk', L4, 'Waarom zak je minder diep weg met sneeuwschoenen?',
     'Met gewone schoenen zak je diep in de sneeuw, met sneeuwschoenen bijna niet.',
     ['<b>Van:</b> met sneeuwschoenen zak je minder diep weg.', 'Je gewicht blijft gelijk, maar het wordt over een grotere oppervlakte verdeeld.',
      'Daardoor is de druk op de sneeuw kleiner. <i>Waarom? p = F / A: A groter, F gelijk.</i>', 'De sneeuw kan die kleinere druk dragen.',
      '<b>Tot:</b> je zakt minder diep weg.'],
     'Je gewicht blijft gelijk, maar het wordt verdeeld over een grotere oppervlakte. Daardoor is de druk op de sneeuw kleiner, dus zak je minder diep weg.',
     'Alleen “door de grote oppervlakte” is geen volledige uitleg: je kan nog vragen wat de oppervlakte met de druk doet.'),
 'cursus-energie-systemen': ken('Verklaren met energie', E4, 'Waarom gaat een fiets bergaf steeds sneller?',
     'Je stopt met trappen bovenaan een helling. De fiets rolt naar beneden en gaat steeds sneller.',
     ['<b>Van:</b> de fiets staat bovenaan de helling en rolt naar beneden.', 'De gravitationele potentiële energie neemt af: de fiets komt lager.',
      'De kinetische energie neemt toe. <i>Waarom? De totale energie blijft (bijna) gelijk.</i>', 'Daardoor wordt de snelheid groter.',
      '<b>Tot:</b> de fiets gaat steeds sneller.'],
     'De fiets komt lager, daardoor neemt de potentiële energie af. Die energie wordt kinetische energie, dus wordt de fiets sneller.',
     'Een deel van de energie wordt warmte door wrijving: daarom gaat de fiets niet zo snel als de berekening zonder wrijving zegt.'),
 'cursus-warmte': ken('Verklaren met de deeltjes', W4, 'Waarom zet een spoorstaaf uit in de zomer?',
     'In de zomer worden spoorstaven langer. Daarom laat men een kleine ruimte tussen twee staven.',
     ['<b>Van:</b> de spoorstaaf wordt warmer in de zon.', 'Daardoor trillen de deeltjes in het metaal sneller.',
      'Daardoor duwen ze elkaar verder uit elkaar. <i>Waarom? Een snellere trilling neemt meer plaats in.</i>', 'Gevolg: het metaal neemt meer plaats in.',
      '<b>Tot:</b> de spoorstaaf wordt langer.'],
     'De spoorstaaf wordt warmer, daardoor trillen de deeltjes sneller en duwen ze elkaar verder uit elkaar. Dus wordt de staaf langer.',
     'De deeltjes zelf worden niet groter: ze nemen meer plaats in omdat ze sneller trillen.'),
 'cursus-lading-stroom': ken('Verklaren in een stroomkring', EL4, 'Waarom brandt de lamp niet meer als je een plastic lat in de kring zet?',
     'In een gesloten kring brandt een lamp. Je vervangt een stuk koperdraad door een plastic lat. De lamp brandt niet meer.',
     ['<b>Van:</b> een stuk koperdraad wordt een plastic lat.', 'Plastic is een isolator: er zijn geen vrije elektronen.',
      'Daardoor kunnen er geen ladingen door de lat bewegen: de stroomsterkte wordt nul. <i>Waarom? Stroom is lading die beweegt.</i>', 'Er gaat geen elektrische energie meer naar de lamp.',
      '<b>Tot:</b> de lamp brandt niet meer.'],
     'Plastic is een isolator, dus zijn er geen vrije elektronen. Daardoor kan er geen stroom door de lat, en krijgt de lamp geen energie meer.',
     'De spanningsbron werkt nog: er is wel spanning, maar geen stroom, omdat de kring onderbroken is door een isolator.'),
 'cursus-ladingen': ken('Verklaren met wat verandert', V5, 'Waarom wordt de kracht tussen twee ladingen 4 keer kleiner?',
     'De afstand tussen twee ladingen wordt 2 keer zo groot. Wat gebeurt er met de kracht?',
     ['<b>Van:</b> de afstand wordt 2 keer zo groot.', 'De wet van Coulomb: <span class="fm">F = <span class="fr"><span>k · |Q<sub>1</sub>| · |Q<sub>2</sub>|</span><span>r²</span></span></span>.',
      'De kracht is omgekeerd evenredig met het kwadraat van de afstand: 2² = 4. <i>Waarom? r staat in het kwadraat onder de breukstreep.</i>',
      'Daardoor wordt de kracht 4 keer kleiner.', '<b>Tot:</b> de kracht tussen de ladingen is 4 keer kleiner.'],
     'De afstand wordt 2 keer zo groot. In de wet van Coulomb staat de afstand in het kwadraat onder de breukstreep, dus wordt de kracht 2² = 4 keer kleiner.',
     'Niet “2 keer kleiner”: kijk altijd of de grootheid in het kwadraat staat.'),
}

OEF = {
 # ---------- 4NW thema 1: druk
 'cursus-druk-vaste-stoffen': ordenen('K1', 'Waarom snijdt een scherp mes beter dan een bot mes?',
     ['Het mes snijdt gemakkelijk door de tomaat.', 'Je duwt met dezelfde kracht op beide messen.', 'Bij een scherp mes is de oppervlakte van de rand heel klein.',
      'Daardoor is de druk op de tomaat heel groot.', 'Een scherp mes is zwaarder dan een bot mes.', 'Je snijdt een tomaat met een scherp mes.'],
     'f → b → c → d → a', 'e: de massa van het mes verandert niet door het slijpen.', 'Waarom komt c vóór d?',
     'Pas als je weet dat de oppervlakte kleiner is, weet je dat de druk groter wordt (p = F / A).', 'Kracht gelijk, oppervlakte kleiner → druk groter.'),
 'cursus-druk-gassen': ontbreekt('K1', 'Je drukt een zuignap tegen een glazen wand. Hij blijft hangen.',
     ['<b>Van:</b> je drukt de lucht onder de zuignap weg.', 'Onder de zuignap zitten nog maar weinig luchtdeeltjes.', 'Daardoor is de druk onder de zuignap kleiner dan de luchtdruk buiten.',
      LEEG, '<b>Tot:</b> de zuignap blijft hangen.'],
     'Door het drukverschil duwt de buitenlucht de zuignap tegen de wand: de kracht van buiten is groter dan die van binnen.', 'Niet de zuignap “zuigt”: de buitenlucht duwt.'),
 'cursus-druk-vloeistoffen': ontbreekt('K1', 'Als je diep duikt in het zwembad, doen je oren pijn.',
     ['<b>Van:</b> je duikt dieper.', LEEG, 'Daardoor is de druk van het water op je trommelvlies groter dan de druk van de lucht erachter.',
      'Het drukverschil geeft een kracht naar binnen op je trommelvlies.', '<b>Tot:</b> je oren doen pijn.'],
     'Hoe dieper, hoe meer water boven je: de hydrostatische druk wordt groter (p<sub>h</sub> = ρ · g · h).', 'Diepte groter → hydrostatische druk groter.'),
 'cursus-archimedes': zelf('K1', 'Een ballon gevuld met helium stijgt op in de lucht.', 'de ballon is gevuld met helium.', 'de ballon stijgt.', 3,
     [('2', 'Helium heeft een kleinere massadichtheid dan lucht: de ballon is lichter dan de lucht die hij verplaatst.'),
      ('3', 'Daardoor is de archimedeskracht van de lucht groter dan de zwaartekracht op de ballon.'), ('4', 'De resulterende kracht wijst naar boven.')],
     'Archimedeskracht groter dan zwaartekracht → resulterende kracht naar boven → stijgen.'),
 # ---------- 4NW thema 2: energie
 'cursus-energie-systemen': ordenen('K1', 'Een bal valt van een tafel. Waarom gaat hij steeds sneller?',
     ['De bal gaat steeds sneller.', 'De bal komt lager: de gravitationele potentiële energie neemt af.', 'De kinetische energie neemt toe.',
      'Daardoor wordt de snelheid groter.', 'De bal verliest massa tijdens de val.', 'De bal valt van de tafel.'],
     'f → b → c → d → a', 'e: de massa blijft gelijk.', 'Waarom komt b vóór c?',
     'De kinetische energie kan pas toenemen als een andere vorm afneemt: de totale energie blijft gelijk.', 'Potentiële energie → kinetische energie → snelheid.'),
 'cursus-arbeid-vermogen': ontbreekt('K1', 'Een kraan heft een balk op. Een sterkere motor doet hetzelfde werk in de helft van de tijd.',
     ['<b>Van:</b> beide motoren heffen dezelfde balk even hoog op.', 'Ze leveren dus dezelfde arbeid: W = F · Δx.', LEEG,
      '<b>Tot:</b> de sterkere motor heeft een 2 keer zo groot vermogen.'],
     'De sterkere motor doet dat in de helft van de tijd: P = W / Δt, Δt 2 keer kleiner.', 'Zelfde arbeid, minder tijd → groter vermogen.'),
 'cursus-energie-behoud': zelf('K1', 'Een karretje van een achtbaan rijdt van de eerste top naar beneden. De tweede top is even hoog, maar het karretje haalt hem niet.',
     'het karretje start op de eerste top.', 'het karretje haalt de tweede, even hoge top niet.', 3,
     [('2', 'Bij het naar beneden rijden wordt potentiële energie kinetische energie.'), ('3', 'Door wrijving wordt een deel van de energie warmte (energiedissipatie).'),
      ('4', 'Daardoor is er minder kinetische energie over om weer even hoog te komen.')], 'De totale energie blijft gelijk, maar een deel wordt warmte.'),
 # ---------- 4NW thema 3: warmte en gassen
 'cursus-warmte': ordenen('K1', 'Een metalen lepel staat in hete soep. Waarom wordt het handvat warm?',
     ['Het handvat wordt warm.', 'De deeltjes onderaan in de lepel trillen sneller door de hete soep.', 'Ze botsen tegen de deeltjes ernaast en geven energie door.',
      'Zo trillen ook de deeltjes hogerop sneller.', 'Er stroomt hete soep door de lepel naar boven.', 'De lepel staat in de hete soep.'],
     'f → b → c → d → a', 'e: in een vaste stof is er geen stroming; de energie gaat door geleiding.', 'Waarom komt c vóór d?',
     'De deeltjes hogerop kunnen pas sneller trillen als ze energie krijgen van de deeltjes ernaast.', 'Geleiding: deeltjes geven trillingsenergie door.'),
 'cursus-faseovergangen': ontbreekt('K1', 'Na het sporten zweet je. Het zweet koelt je af.',
     ['<b>Van:</b> er ligt zweet op je huid.', 'Het zweet verdampt.', LEEG, '<b>Tot:</b> je huid koelt af.'],
     'Om te verdampen hebben de deeltjes energie nodig om los te komen (latente warmte): die energie halen ze uit je huid.', 'Verdampen kost warmte.'),
 'cursus-gaswetten': zelf('K1', 'In de winter is de bandenspanning van je fiets lager dan in de zomer.', 'het wordt kouder.', 'de druk in de band daalt.', 3,
     [('2', 'De luchtdeeltjes in de band bewegen trager.'), ('3', 'Daardoor botsen ze minder vaak en minder hard tegen de wand.'),
      ('4', 'Bij (bijna) constant volume daalt de druk mee met de absolute temperatuur.')], 'Temperatuur lager → deeltjes trager → minder botsingen → lagere druk.'),
 # ---------- 4NW thema 4: elektriciteit
 'cursus-lading-stroom': ordenen('K1', 'Waarom geleidt een koperdraad wel en een plastic draad niet?',
     ['Een koperdraad geleidt de stroom.', 'Koper is een metaal: het heeft vrije elektronen.', 'Door de spanning bewegen de vrije elektronen in één richting.',
      'Daardoor is er een stroom: lading in beweging.', 'Koper is zwaarder dan plastic.', 'Je sluit een koperdraad aan op een batterij.'],
     'f → b → c → d → a', 'e: de massa bepaalt niet of iets geleidt.', 'Waarom komt b vóór c?',
     'Zonder vrije elektronen is er niets dat kan bewegen: dan helpt een spanning niet.', 'Vrije ladingen + spanning → stroom.'),
 'cursus-stroomkring': ontbreekt('K1', 'Je zet een waterkoker, een strijkijzer en een microgolfoven aan op dezelfde kring. De zekering springt.',
     ['<b>Van:</b> je zet drie toestellen tegelijk aan.', 'De toestellen staan parallel: elk toestel trekt zijn eigen stroom.', LEEG,
      'De stroom is groter dan 16 A.', '<b>Tot:</b> de zekering springt.'],
     'Daardoor is de totale stroom in de leiding de som van de stromen van de toestellen.', 'Meer toestellen parallel → grotere totale stroom → overbelasting.'),
 'cursus-schakelingen-4nw': zelf('K1', 'In je kamer brandt een lamp. Je zet een tweede lamp aan. De eerste lamp brandt even fel als ervoor.',
     'je zet een tweede lamp aan.', 'de eerste lamp brandt even fel.', 3,
     [('2', 'De lampen in huis staan parallel.'), ('3', 'Daardoor staat over elke lamp dezelfde spanning van 230 V.'),
      ('4', 'De stroom door de eerste lamp verandert dus niet (I = U / R).')], 'Parallel: zelfde spanning over elke tak.'),
 # ---------- 5Wet elektrostatica
 'cursus-ladingen': ordenen('K1', 'Je wrijft een ballon over je trui. Daarna kleeft de ballon aan de muur.',
     ['De ballon kleeft aan de muur.', 'Door het wrijven krijgt de ballon extra elektronen: hij is negatief geladen.', 'In de muur gaan de ladingen een beetje verschuiven: de muur wordt gepolariseerd.',
      'De positieve kant van de muur ligt dichter bij de ballon: de aantrekking is groter dan de afstoting.', 'De ballon wordt door het wrijven warm en kleverig.', 'Je wrijft de ballon over je trui.'],
     'f → b → c → d → a', 'e: de ballon kleeft door elektrische krachten, niet door warmte.', 'Waarom komt c vóór d?',
     'Pas als de ladingen in de muur verschoven zijn, ligt de positieve kant dichterbij.', 'Lading → polarisatie → aantrekking.'),
 'cursus-coulomb': ontbreekt('K1', 'De lading van één bolletje wordt 3 keer zo groot. Wat gebeurt er met de kracht tussen de twee bolletjes?',
     ['<b>Van:</b> één lading wordt 3 keer zo groot.', 'Wet van Coulomb: <span class="fm">F = <span class="fr"><span>k · |Q<sub>1</sub>| · |Q<sub>2</sub>|</span><span>r²</span></span></span>.', LEEG, '<b>Tot:</b> de kracht wordt 3 keer zo groot.'],
     'De kracht is recht evenredig met elke lading: 3 keer zoveel lading geeft 3 keer zoveel kracht.', 'Recht evenredig: zelfde factor.'),
 'cursus-elektrisch-veld': ontbreekt('K1', 'Je meet het veld van een puntlading op 3 keer zo grote afstand.',
     ['<b>Van:</b> de afstand wordt 3 keer zo groot.', '<span class="fm">E = <span class="fr"><span>k · |Q|</span><span>r²</span></span></span>.', LEEG, '<b>Tot:</b> het veld is 9 keer zwakker.'],
     'Het veld is omgekeerd evenredig met het kwadraat van de afstand: 3² = 9.', 'Kwadraat onder de breukstreep → factor in het kwadraat.'),
 'cursus-potentiaal': ontbreekt('K1', 'Een elektron wordt versneld tussen twee platen. Je maakt de spanning 2 keer zo groot.',
     ['<b>Van:</b> de spanning wordt 2 keer zo groot.', 'Het elektrisch veld levert arbeid: W = Q · U.', 'De arbeid wordt 2 keer zo groot.', LEEG,
      '<b>Tot:</b> het elektron komt met een grotere snelheid aan.'],
     'Daardoor wordt de kinetische energie van het elektron 2 keer zo groot (ΔE<sub>kin</sub> = Q · U).', 'Spanning → arbeid → kinetische energie.'),
 'cursus-schakelingen': zelf('K1', 'In een gemengde schakeling plaats je een extra weerstand parallel met weerstand R<sub>2</sub>. De stroom uit de bron wordt groter.',
     'er komt een weerstand parallel bij weerstand R<sub>2</sub>.', 'de stroom uit de bron wordt groter.', 3,
     [('2', 'Parallel wordt de substitutieweerstand van die tak kleiner dan de kleinste weerstand.'), ('3', 'Daardoor wordt de totale weerstand van de kring kleiner.'),
      ('4', 'Bij dezelfde bronspanning wordt de stroom groter: I = U / R.')], 'Parallel bijplaatsen → kleinere totale weerstand → grotere stroom.'),
 # ---------- 5Wet elektromagnetisme
 'cursus-magnetisme': ordenen('K1', 'Je maakt de stroom door een elektromagneet 2 keer zo groot. Een spijker wordt sterker aangetrokken.',
     ['De spijker wordt sterker aangetrokken.', 'De stroom door de spoel wordt 2 keer zo groot.', 'B in een spoel is recht evenredig met de stroom: B wordt 2 keer zo groot.',
      'Daardoor wordt de spijker sterker gemagnetiseerd (magnetische influentie).', 'De spoel wordt 2 keer zo lang.', 'Je draait de bronspanning hoger.'],
     'f → b → c → d → a', 'e: de lengte van de spoel verandert niet.', 'Waarom komt c vóór d?',
     'Eerst wordt het veld sterker, pas daardoor wordt de spijker sterker gemagnetiseerd.', 'Stroom → veld → influentie → kracht.'),
 'cursus-lorentzkracht': ontbreekt('K1', 'Een stroomvoerende staaf ligt tussen de polen van een magneet en rolt naar rechts. Je keert de stroom om.',
     ['<b>Van:</b> de stroomzin wordt omgekeerd.', 'Rechterhandregel: duim = I, wijsvinger = B, middelvinger = F<sub>L</sub>.', LEEG,
      '<b>Tot:</b> de staaf rolt naar links.'],
     'Daardoor draait de lorentzkracht om: ze wijst in de tegengestelde zin.', 'Stroom omkeren → kracht omkeren.'),
 'cursus-inductie': zelf('K1', 'Je duwt een magneet sneller in een spoel. De gemeten spanning is groter.', 'je beweegt de magneet sneller.', 'de spanning over de spoel is groter.', 3,
     [('2', 'De magnetische flux door de spoel verandert sneller.'), ('3', 'Wet van Faraday: de inductiespanning is evenredig met de verandering van de flux per seconde.'),
      ('4', 'Twee keer zo snel geeft twee keer zoveel verandering per seconde, dus twee keer zoveel spanning.')], 'Snellere fluxverandering → grotere inductiespanning.'),
 # ---------- 5Wet kernfysica
 'cursus-atoommodel': ordenen('K1', 'Rood licht maakt geen elektronen vrij uit een zinkplaat, uv-licht wel.',
     ['Uv-licht maakt elektronen vrij, rood licht niet.', 'Licht bestaat uit fotonen met energie E = h · f.', 'Uv-licht heeft een hogere frequentie dan rood licht.',
      'Daardoor heeft één uv-foton genoeg energie om een elektron los te maken, een rood foton niet.', 'Rood licht is minder fel dan uv-licht.', 'Je schijnt rood en uv-licht op een zinkplaat.'],
     'f → b → c → d → a', 'e: ook heel fel rood licht maakt geen elektronen vrij; de frequentie telt, niet de felheid.', 'Waarom komt c vóór d?',
     'Pas als je weet dat de frequentie hoger is, weet je dat de energie van één foton groter is.', 'Frequentie → energie per foton → elektron los of niet.'),
 'cursus-kernverval': ontbreekt('K1', 'Een radioactieve stof heeft een halveringstijd van 8 dagen. Na 24 dagen is er nog 1/8 over.',
     ['<b>Van:</b> er gaan 24 dagen voorbij.', '24 dagen = 3 halveringstijden.', LEEG, '<b>Tot:</b> er is nog 1/8 van de kernen over.'],
     'Na elke halveringstijd is er nog de helft over: ½ · ½ · ½ = 1/8.', 'Halveren per vaste tijd, niet evenveel afnemen.'),
 'cursus-radioactiviteit': zelf('K1', 'Een technicus gaat 2 keer zo ver van een gammabron staan. Hij krijgt veel minder straling.',
     'de afstand tot de bron wordt 2 keer zo groot.', 'de technicus krijgt een veel kleinere dosis.', 3,
     [('2', 'De straling verspreidt zich over een bol: de oppervlakte groeit met het kwadraat van de afstand.'), ('3', 'Daardoor is de intensiteit 2² = 4 keer kleiner.'),
      ('4', 'In dezelfde tijd krijgt hij dus ongeveer 4 keer minder dosis.')], 'Afstand houden is een goede bescherming.'),
}


# het patroon over de stroomkring staat bij de stroom (deel 2.2), niet bij de lading (screening 4NW)
KEN_DEEL = {'cursus-lading-stroom': 'deel4'}


def sectie(s, sid):
    i = s.index(f'id="{sid}"'); i = s.rindex('<section', 0, i); j = s.index('</section>', i)
    return i, j


for pag, oefhtml in OEF.items():
    p = R + pag + '.html'
    s = open(p, encoding='utf-8').read()
    if 'id="ketting"' not in s:
        s = s.replace('</head>', '<style id="ketting">' + CSS.split('<style id="ketting">', 1)[1] + '\n</head>', 1)
    if pag in KEN and '<!--ketting2-ken-->' not in s:
        i, j = sectie(s, KEN_DEEL.get(pag, 'deel1'))
        k = min(x for x in (s.find('<div class="kijk"', i, j), s.find('<div class="denk', i, j), j) if x > 0)
        s = s[:k] + KEN[pag] + s[k:]
    if '<!--ketting3-oef-->' not in s:
        i, j = sectie(s, 'oefeningen')
        u = s.find('Uitdagingen</h3>', i, j)
        k = s.rindex('<h3', i, u) if u > 0 else j
        s = s[:k] + '<!--ketting3-oef-->' + _k3(oefhtml) + s[k:]
    for m in re.findall(r'data-vrij="(opl_k3[a-z0-9]+)"', s):
        if f'  {m}:' not in s:
            s = s.replace('  samenvatting: false,', f'  {m}: false,            // oplossing ketting-oefening\n  samenvatting: false,', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print(pag, s.count('class="ketting"'), 'kettingen')
