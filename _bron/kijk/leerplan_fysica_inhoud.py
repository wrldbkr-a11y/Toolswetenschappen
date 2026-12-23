"""Toetsbare lesdoelen fysica 3NW, 4NW (II-NatS-d) en 5Wet (III-NatS-d), december 2026.
Eén werkwoord en één ding per lesdoel; het werkwoord volgt het leerplandoel. Gebruik: python3 leerplan_3aso.py leerplan_fysica_inhoud"""
from leerplan_3aso_wijzig import IDEE, LETOP, UITBR, ken, voorbeeld, oef, _voor_test

B = lambda t: f'<b>{t}</b>'
FR = lambda a, b: f'<span class="fr"><span>{a}</span><span>{b}</span></span>'

DOELEN = {
 # ================= 4NW =================
 'cursus-druk-vaste-stoffen': {'lesdoelen': [
    f'uitleggen wat {B("druk")} is: de kracht per oppervlakte',
    f'met de formule {B("p = " + FR("F", "A"))} de druk berekenen',
    'de formule van druk omvormen om de kracht of de oppervlakte te berekenen',
    'met de kracht en de oppervlakte verklaren waarom een voorwerp drukverhogend of drukverlagend is (bv. een mes, rupsbanden)',
    'beredeneren wat er met de druk gebeurt als de kracht of de oppervlakte een aantal keer groter of kleiner wordt']},
 'cursus-druk-gassen': {'lesdoelen': [
    f'met het deeltjesmodel uitleggen hoe de {B("druk in een gas")} ontstaat',
    'met de luchtdruk verklaren waarom een kaartje onder een omgekeerd glas water blijft hangen',
    'met de luchtdruk verklaren hoe een zuignap werkt',
    'met het deeltjesmodel verklaren waarom de druk van een ingesloten gas stijgt bij een hogere temperatuur',
    f'uitleggen waarvan de grootte van de {B("luchtdruk")} afhangt',
    'de kracht berekenen die een gas op een oppervlak uitoefent',
    f'uitleggen wat een {B("barometer")} en een {B("manometer")} meten',
    f'het verschil uitleggen tussen {B("overdruk")} en {B("onderdruk")} en een toepassing indelen',
    f'met de {B("normdruk")} rekenen in toepassingen']},
 'cursus-druk-vloeistoffen': {'lesdoelen': [
    f'met het deeltjesmodel uitleggen hoe {B("hydrostatische druk")} ontstaat',
    'uitleggen waarom de hydrostatische druk afhangt van de diepte en de massadichtheid, en niet van de vorm van het vat',
    'van een tekening van een proefopstelling afleiden welke factor onderzocht wordt',
    'beredeneren wat er met de hydrostatische druk gebeurt als één factor verandert',
    f'met de formule {B("p<sub>h</sub> = ρ · g · h")} de hydrostatische druk berekenen',
    'de formule p<sub>h</sub> = ρ · g · h omvormen om ρ, g of h te berekenen',
    f'uitleggen dat de {B("totale druk")} in een vloeistof de som is van de hydrostatische druk en de luchtdruk, en die druk berekenen',
    'met een open U-buis de gasdruk berekenen',
    f'met het {B("beginsel van Pascal")} verklaren hoe een hydraulisch systeem een kracht vergroot',
    'met een hydraulisch systeem krachten en oppervlakten berekenen']},
 'cursus-archimedes': {'lesdoelen': [
    f'uitleggen dat de {B("archimedeskracht")} ontstaat door het drukverschil tussen de onder- en de bovenkant van een voorwerp',
    'de archimedeskracht als vector tekenen',
    f'met de formule {B("F<sub>A</sub> = ρ<sub>vl</sub> · g · V<sub>ond</sub>")} de archimedeskracht berekenen',
    'de formule voor de archimedeskracht omvormen om ρ, g of V te berekenen',
    'de formule voor de archimedeskracht verklaren met een tekening',
    'met een krachtenbalans verklaren wanneer een voorwerp zinkt, zweeft, stijgt of drijft',
    'met de massadichtheden van voorwerp en vloeistof voorspellen of een voorwerp zinkt, zweeft of drijft',
    'uitleggen hoe een vis kan zinken, zweven of stijgen',
    'de wet van Archimedes bij gassen gebruiken om te verklaren wanneer een voorwerp in een gas daalt, zweeft of opstijgt']},
 'cursus-energie-systemen': {'lesdoelen': [
    f'het verschil uitleggen tussen een {B("open")}, een {B("gesloten")} en een {B("geïsoleerd systeem")}',
    'uitleggen waarom een zwaarteveld, een magnetisch veld en een elektrisch veld potentiële energie bevatten',
    f'bij een voorbeeld uit het dagelijks leven een {B("energiebalans")} (blokschema) opstellen van de energieomzetting',
    'uitleggen hoe een waterreservoir op een heuvel energie kan opslaan',
    f'met de formules voor {B("gravitationele potentiële")}, {B("kinetische")} en {B("elastische potentiële energie")} de energie berekenen',
    'de formules voor gravitationele potentiële, kinetische en elastische potentiële energie omvormen']},
 'cursus-arbeid-vermogen': {'lesdoelen': [
    f'uitleggen wat de {B("arbeid")} is die een kracht levert op een voorwerp',
    f'met de formule {B("W = F · Δx")} de arbeid berekenen',
    'de formule voor arbeid omvormen om de kracht of de verplaatsing te berekenen',
    f'met het {B("arbeid-energietheorema")} een snelheid of een kracht berekenen',
    f'uitleggen wat {B("vermogen")} is',
    f'met de formule {B("P = " + FR("E", "Δt"))} het vermogen berekenen',
    'de formule voor vermogen omvormen om het tijdsverloop of de energie te berekenen']},
 'cursus-energie-behoud': {'lesdoelen': [
    'een kwalitatieve energiebalans opstellen bij een omzetting van energievormen',
    f'uitleggen wat {B("behoud van energie")} in een geïsoleerd systeem betekent',
    'met het behoud van energie een onbekende grootheid berekenen',
    f'uitleggen wat {B("energiedissipatie")} is en de gedissipeerde energie berekenen',
    f'uitleggen wat het {B("rendement")} is',
    'met de formule voor het rendement het rendement berekenen en de formule omvormen']},
 'cursus-warmte': {'lesdoelen': [
    f'het verschil uitleggen tussen {B("warmte")}, {B("temperatuur")} en {B("thermische energie")}',
    'met het deeltjesmodel uitleggen dat temperatuur een maat is voor de beweging van de deeltjes',
    f'uitleggen hoe {B("thermisch evenwicht")} ontstaat',
    f'uitleggen wat het {B("absolute nulpunt")} en {B("cohesiekracht")} zijn',
    'een temperatuur omzetten van °C naar K en omgekeerd',
    f'{B("geleiding")}, {B("convectie")} en {B("straling")} verklaren met het deeltjesmodel',
    f'uitleggen wat de {B("(specifieke) warmtecapaciteit")} betekent',
    'met de formule Q = c · m · ΔT een warmtehoeveelheid berekenen en de formule omvormen',
    f'met de {B("warmtebalans")} in een geïsoleerd systeem een eindtemperatuur of een massa berekenen']},
 'cursus-faseovergangen': {'lesdoelen': [
    f'het verschil uitleggen tussen {B("merkbare")} en {B("latente warmte")} en het op een grafiek aanduiden',
    'met het deeltjesmodel verklaren waarom de temperatuur tijdens een faseovergang constant blijft',
    'uitleggen wat de grote latente warmte van water betekent en een gevolg geven',
    f'de zes {B("faseovergangen")} benoemen en op een grafiek aanduiden',
    'het smeltpunt aflezen op een opwarmingsgrafiek',
    'de warmte bij een faseovergang berekenen',
    'een warmtebalans met een faseovergang opstellen en oplossen']},
 'cursus-gaswetten': {'lesdoelen': [
    f'met de gaswet bij constante temperatuur ({B("Boyle")}) een druk of een volume berekenen',
    'met de gaswet bij constant volume en bij constante druk een grootheid berekenen',
    'de grafieken van de gaswetten interpreteren',
    f'de toestandsgrootheden en de {B("stofhoeveelheid")} van een ideaal gas uitleggen',
    f'met condensatie het verschil uitleggen tussen een {B("reëel")} en een {B("ideaal gas")}',
    f'met de {B("algemene gaswet")} en de {B("ideale gaswet")} een grootheid berekenen',
    f'het {B("molair volume")} afleiden in normomstandigheden',
    'verschijnselen uit het dagelijks leven verklaren met het deeltjesmodel']},
 'cursus-lading-stroom': {
    'lesdoelen': [
        f'de kenmerken van positieve en negatieve {B("ladingen")} uitleggen; de eenheid van lading is de coulomb',
        f'het verschil uitleggen tussen een {B("geleider")} en een {B("isolator")}, ook met een tekening en met de chemie'],
    'lesdoelen_d3': [
        f'{B("spanning")} uitleggen als energie per lading',
        'uitleggen hoe een gelijkspanningsbron werkt',
        f'{B("stroom")} uitleggen als lading in beweging, met de conventionele en de werkelijke stroomzin',
        f'met de formule {B("I = " + FR("Q", "Δt"))} de stroomsterkte berekenen en de formule omvormen']},
 'cursus-stroomkring': {'lesdoelen': [
    f'uitleggen wat {B("weerstand")} is',
    'een voltmeter en een ampèremeter juist aansluiten',
    f'uitleggen wat de {B("wet van Ohm")} zegt',
    f'met de formule {B("U = R · I")} de spanning, de weerstand of de stroomsterkte berekenen',
    'uit gemeten waarden van U en I het verband afleiden en de weerstand bepalen',
    'grafieken met U, I en R interpreteren',
    f'uitleggen wat {B("geleidbaarheid")} is en de formule interpreteren',
    f'verklaren waardoor {B("kortsluiting")}, {B("overbelasting")} en {B("elektrocutie")} ontstaan',
    f'verklaren hoe een {B("automatische zekering")}, een {B("aarding")} en een {B("verliesstroomschakelaar")} beschermen',
    f'met de formule {B("P = U · I")} het elektrisch vermogen van een toestel berekenen',
    f'met de formule {B("E = P · Δt")} de elektrische energie berekenen in J en in kWh',
    f'met het {B("joule-effect")} verklaren waarom een leiding warm wordt en waarom men hoogspanning gebruikt voor het transport']},
 'cursus-schakelingen-4nw': {'lesdoelen': [
    f'een {B("serie-")} en een {B("parallelschakeling")} herkennen en hun eigenschappen uitleggen',
    f'de {B("substitutieweerstand")} van een serie- en een parallelschakeling berekenen',
    'met de formule van de substitutieweerstand verklaren hoe de totale weerstand verandert als je een weerstand bijplaatst',
    'in een eenvoudige gemengde schakeling de stromen en de spanningen berekenen']},
 # ================= 3NW =================
 'cursus-zien-door-licht': {'lesdoelen': [
    f'{B("lichtbronnen")} (natuurlijk en kunstmatig) en {B("donkere lichamen")} onderscheiden',
    f'met voorbeelden uitleggen wat een {B("optische middenstof")} is',
    'uitleggen en tekenen hoe licht zich rechtlijnig voortplant in een optische middenstof',
    'uitleggen dat de stralengang omkeerbaar is',
    'de drie soorten lichtbundels (divergerend, convergerend, evenwijdig) herkennen en tekenen',
    f'{B("schaduwvorming")} uitleggen met de rechtlijnige voortplanting van licht',
    'uit een tekening van zon, maan en aarde afleiden of er een (gedeeltelijke) zons- of maansverduistering is',
    'uitleggen waarom er een (gedeeltelijke) zonsverduistering plaatsvindt']},
 'cursus-weerkaatsing': {'lesdoelen': [
    'uitleggen wanneer je een lichtbron en wanneer je een donker lichaam ziet (absorptie en weerkaatsing)',
    f'de begrippen {B("invalshoek")}, {B("weerkaatsingshoek")}, {B("invalspunt")} en {B("normaal")} uitleggen en aanduiden op een tekening',
    f'de {B("wetten van de weerkaatsing")} uitleggen',
    'de stralengang tekenen bij weerkaatsing op een vlakke spiegel',
    f'het verschil uitleggen tussen {B("regelmatige")} en {B("diffuse weerkaatsing")} en het tekenen',
    'bij een voorwerp uitleggen hoe je ziet of het een regelmatig of een onregelmatig oppervlak heeft',
    'uitleggen waarom een voorwerp een bepaalde kleur heeft (opslorpen en weerkaatsen)',
    'het beeld van een voorwerp (een potlood) in een vlakke spiegel construeren',
    'de kenmerken van het beeld bij een vlakke spiegel bepalen uit de constructie',
    f'met een voorbeeld uit het verkeer uitleggen wat de {B("dode hoek")} van een spiegel is']},
 'cursus-lichtbreking': {'lesdoelen': [
    f'uitleggen wat {B("lichtbreking")} is en wanneer ze optreedt',
    'de stralengang tekenen bij de overgang van een optisch ijle naar een optisch dichte middenstof en omgekeerd',
    'met de juiste termen beschrijven wat er met een lichtstraal gebeurt bij breking (bv. "breekt naar de normaal toe")',
    'uitleggen hoe de brekingshoek verandert als de invalshoek groter wordt',
    f'de {B("schijnbare verhoging")} van een voorwerp in water verklaren met een tekening',
    f'uitleggen wanneer {B("totale weerkaatsing")} optreedt (Î vergelijken met Ĝ)',
    'de stralengang tekenen bij totale weerkaatsing']},
 'cursus-lenzen': {'lesdoelen': [
    'de drie hoofdstralen tekenen bij een bolle lens',
    'het beeld construeren bij een bolle lens',
    'de kenmerken van het beeld (stand, grootte, aard) bepalen uit de constructie en er een toepassing bij geven',
    'op een tekening het voorwerp en het beeld meten en zeggen hoeveel keer het beeld groter of kleiner is (de vergrotingsfactor)']},
 'cursus-krachten-beweging': {'lesdoelen': [
    f'in een situatie aantonen of een kracht een {B("statisch")} of een {B("dynamisch effect")} heeft',
    'een kracht definiëren als mogelijke oorzaak van vormverandering of van verandering in bewegingstoestand',
    f'een kracht voorstellen als {B("vector")} met de 4 kenmerken',
    'een kracht tekenen op schaal en met de schaal de grootte van een kracht bepalen',
    f'met een tekening of een berekening de {B("resulterende kracht")} bepalen van krachten met hetzelfde aangrijpingspunt',
    f'een kracht {B("ontbinden")} volgens twee gegeven richtingen',
    f'uitleggen wat {B("traagheid")} is en het traagheidsbeginsel toepassen in vier stappen',
    'uit de resulterende kracht afleiden of de snelheid toeneemt, afneemt, gelijk blijft of van richting verandert',
    'de snelheidsvector even later tekenen']},
 'cursus-zwaartekracht-wrijving-veer': {
    'lesdoelen': [
        'een meetresultaat noteren in de SI-eenheid en in wetenschappelijke notatie',
        'een meetresultaat noteren met het juiste aantal beduidende cijfers'],
    'lesdoelen_d2': [
        f'het verschil uitleggen tussen {B("zwaarteveld")} en {B("zwaartekracht")}, ook op andere hemellichamen',
        'F<sub>z</sub> als vector tekenen',
        f'met de formule {B("F<sub>z</sub> = m · g")} de zwaartekracht berekenen en de formule omvormen',
        'de grafiek van F<sub>z</sub> tegen m herkennen en interpreteren',
        f'het verschil uitleggen tussen {B("massa")}, {B("gewicht")} en {B("zwaartekracht")}',
        f'{B("gewichtloosheid")} uitleggen',
        'F<sub>N</sub>, F<sub>z</sub> en F<sub>G</sub> onderscheiden in woorden en als vector'],
    'lesdoelen_d6': [
        f'{B("statische")} en {B("dynamische wrijving")} onderscheiden',
        'het verschil uitleggen tussen rollen en glijden (rolweerstand en schuifwrijving)',
        'met wrijving verklaren hoe ABS werkt en wat aquaplaning is',
        f'met de formule {B("F<sub>w,s,max</sub> = μ<sub>s</sub> · F<sub>N</sub>")} de maximale statische wrijving berekenen en de formule omvormen'],
    'lesdoelen_d8': [
        'de veerkracht als vector tekenen',
        'uitleggen wat een waarde van de veerconstante betekent',
        f'met de formule {B("F<sub>v</sub> = k · Δl")} de veerkracht berekenen en de formule omvormen',
        'een grafiek van de veerkracht tegen de uitrekking interpreteren',
        'uitleggen wanneer de wet van Hooke geldt']},
 'cursus-krachtmoment': {'lesdoelen': [
    f'het concept {B("hefboom")} uitleggen met voorbeelden',
    'bij een hefboom de kracht en de krachtarm aanduiden',
    f'uitleggen wat het {B("moment van een kracht")} is',
    'uitleggen wanneer een lichaam in evenwicht is',
    'met het resulterend moment uitleggen welke draaibeweging een lichaam maakt',
    'met M = F · r en M = F · r · sin α het moment berekenen en de formules omvormen',
    f'met de {B("momentenbalans")} een kracht of een krachtarm berekenen',
    f'met het zwaartepunt en het steunpunt het verschil uitleggen tussen {B("stabiel")} en {B("labiel evenwicht")}',
    'het steunpunt of steunvlak tekenen en de factoren geven die de stabiliteit vergroten']},
 'cursus-snelheid': {'lesdoelen': [
    'het verschil uitleggen tussen puntmassa, baan, positie, tijdstip, verplaatsing en tijdsverloop',
    f'uitleggen wat {B("snelheid")} is',
    'een snelheid omzetten van m/s naar km/h en omgekeerd',
    f'het verschil uitleggen tussen {B("gemiddelde")} en {B("ogenblikkelijke snelheid")}',
    f'een {B("eenparig rechtlijnige beweging")} (ERB) herkennen en uitleggen waarom het een ERB is',
    'met de formule v = ' + FR('Δx', 'Δt') + ' de snelheid berekenen',
    'de formule omvormen om de verplaatsing of het tijdsverloop te berekenen',
    'de x(t)-grafiek en de v(t)-grafiek van een ERB tekenen',
    'het verband uitleggen tussen de helling van de x(t)-grafiek en de snelheid',
    'het differentiequotiënt Δx/Δt uitleggen',
    'een x(t)- en een v(t)-grafiek interpreteren naar bewegingstoestanden',
    'een x(t)-grafiek omzetten naar een v(t)-grafiek',
    'de oppervlakte onder de v(t)-grafiek interpreteren als een verplaatsing']},
 # ================= 5Wet =================
 'cursus-ladingen': {'lesdoelen': [
    'verklaren waarom een voorwerp positief of negatief geladen is',
    f'met een voorbeeld het principe van de {B("tribo-elektrische reeks")} uitleggen',
    f'de grootte van de {B("elementaire lading")} gebruiken en uitleggen waar ze voorkomt in het atoom',
    f'het verschil uitleggen tussen {B("geleiders")} en {B("isolatoren")}',
    f'uitleggen wat {B("aarding")} is en wat er gebeurt bij een positief en een negatief geladen voorwerp',
    'uitleggen wat er gebeurt bij een bliksemontlading',
    'uitleggen hoe je een neutraal voorwerp laadt door wrijving, contact en influentie',
    f'het begrip {B("polarisatie")} uitleggen met een tekening',
    'de beweging van de ladingen bij wrijving, contact en influentie tekenen',
    'de werking van een fotokopieertoestel en van een stofdoekje uitleggen met de correcte vakwoorden']},
 'cursus-coulomb': {'lesdoelen': [
    'de richting en de zin bepalen van de coulombkracht tussen twee ladingen',
    f'met de {B("wet van Coulomb")} de grootte van de kracht tussen twee ladingen berekenen',
    'de formule van Coulomb omvormen om een lading of een afstand te berekenen',
    'redeneervragen oplossen over de coulombkracht als een lading of de afstand verandert',
    'de resulterende coulombkracht berekenen bij meerdere ladingen op één lijn',
    'bij drie ladingen die niet op één lijn liggen de resulterende coulombkracht op één lading tekenen']},
 'cursus-elektrisch-veld': {'lesdoelen': [
    'de elektrische veldvector tekenen van een positieve of negatieve bronlading in een punt',
    'uitleggen waarom de kracht op een negatieve lading tegen het veld in wijst',
    f'de grootte van een {B("radiaal")} en een {B("homogeen elektrisch veld")} berekenen',
    'redeneervragen oplossen over de grootte van het elektrisch veld',
    'met de kenmerken van veldlijnen veldlijnen tekenen',
    'het elektrisch veld in een punt op een gegeven veldlijn tekenen',
    'de veldlijnen tekenen rond één of meer puntladingen, rond een bolvormige geleider en in een homogeen veld',
    'de grafieken van de veldsterkte bij een radiaal en een homogeen veld tekenen',
    f'het gedrag van geleiders en isolatoren in een elektrisch veld verklaren ({B("kooi van Faraday")})',
    'met twee voorbeelden illustreren hoe een kooi van Faraday beschermt']},
 'cursus-potentiaal': {'lesdoelen': [
    'de analogie uitleggen tussen E<sub>pot,g</sub> = m · g · h en E<sub>pot,E</sub> = Q · E · d',
    'het verband uitleggen tussen potentiële elektrische energie en de arbeid van het elektrisch veld',
    'de potentiële elektrische energie berekenen in een homogeen veld, voor een positieve en een negatieve lading',
    f'uitleggen dat de {B("elektrische potentiaal")} de potentiële energie per lading is',
    'de elektrische potentiaal berekenen in een homogeen veld',
    'het verband uitleggen tussen veld, energie en potentiaal en de grafieken tekenen',
    f'uitleggen wat een {B("equipotentiaaloppervlak")} is en het tekenen in een homogeen veld',
    f'uitleggen dat {B("spanning")} een potentiaalverschil is en ze berekenen in een homogeen veld',
    'met het potentiaalverschil de verandering van de kinetische energie van een lading berekenen',
    f'uitleggen wat de eenheid {B("elektronvolt")} (eV) betekent en ermee rekenen']},
 'cursus-schakelingen': {'lesdoelen': [
    'de wet van Ohm gebruiken in een gemengde schakeling',
    'de substitutieweerstand van een gemengde schakeling berekenen',
    'met de stroom- en spanningsverdeling U, I en R van elke weerstand in een gemengde schakeling berekenen']},
 'cursus-magnetisme': {'lesdoelen': [
    'de krachtwerking tussen magneetpolen uitleggen',
    'het verband uitleggen tussen de magnetische veldlijnen en de sterkte van het magnetisch veld (B)',
    'de veldlijnen tekenen bij een permanente magneet en bij het aardmagnetisch veld',
    'het ontstaan van weissgebieden uitleggen met de spin en het verband leggen tussen magnetisme en bewegende lading',
    f'{B("magnetische influentie")} bij ferromagnetische stoffen uitleggen',
    'uitleggen wat magnetische inductie en magnetische permeabiliteit zijn',
    'met de rechterhandregel de veldlijnen tekenen bij een rechte geleider en een spoel',
    'met de formules de magnetische inductie B berekenen bij een rechte geleider en een spoel',
    'het verschil uitleggen tussen een permanente magneet en een elektromagneet, met toepassingen']},
 'cursus-lorentzkracht': {'lesdoelen': [
    'de lorentzkracht op een stroomvoerende geleider tekenen met de rechterhandregel',
    'de lorentzkracht op een stroomvoerende geleider berekenen',
    'toepassingen van de lorentzkracht uitleggen (luidspreker, noorderlicht)',
    'de lorentzkracht op een bewegende lading tekenen en berekenen',
    'de baan van een geladen deeltje in een magnetisch veld tekenen',
    'de Hall-sensor en de magnetische schermwerking van de aarde uitleggen',
    'de krachtwerking op een winding en de werking van een gelijkstroommotor uitleggen']},
 'cursus-inductie': {'lesdoelen': [
    f'uitleggen wat de {B("magnetische flux")} is',
    f'de {B("inductiewet van Faraday")} uitleggen',
    'met de wet van Faraday de inductiespanning berekenen bij een veranderende flux',
    f'met de {B("wet van Lenz")} de polariteit en de zin van de inductiestroom bepalen',
    'de inductie bij een bewegende geleider in een homogeen veld verklaren, ook met de lorentzkracht',
    f'uitleggen wat {B("wervelstromen")} zijn en toepassingen herkennen',
    'de werking van een transformator verklaren',
    'uitleggen hoe een generator wisselspanning opwekt',
    'het verschil uitleggen tussen een motor en een generator']},
 'cursus-atoommodel': {'lesdoelen': [
    'de bouw van een atoom en zijn kern beschrijven met protonen, neutronen en elektronen',
    'een kern beschrijven met het protonental, het neutronental en het nucleonental',
    'rekenen met atomaire eenheden (u en eV)',
    'het foto-elektrisch effect verklaren met fotonen',
    'de energie van een foton berekenen (E = h · f)',
    'met het model van Bohr emissie, absorptie en het lijnenspectrum van een element uitleggen',
    'uitleggen dat deeltjes ook golven zijn en waarom we spreken van een elektronenwolk']},
 'cursus-kernverval': {'lesdoelen': [
    'de (in)stabiliteit van kernen verklaren: sterke interactie tegenover elektrische afstoting',
    'op een nuclidenkaart de evolutie naar de stabiliteitsvallei aanduiden',
    'α-, β⁻- en β⁺-verval, elektronenvangst en γ-straling uitleggen op het niveau van de kerndeeltjes',
    f'het {B("massadefect")} berekenen',
    f'de {B("rustenergie")} berekenen met E = m · c²',
    f'de (specifieke) {B("bindingsenergie")} berekenen',
    'met een grafiek uitleggen dat kernen evolueren naar een hoge specifieke bindingsenergie (Fe-56)',
    'een vervalreeks opstellen met de isotopentabel',
    f'de {B("halveringstijd")} grafisch en met een berekening gebruiken',
    'het ioniserend en doordringend vermogen van α-, β- en γ-straling vergelijken',
    f'uitleggen wat {B("activiteit")} is en hoe je straling waarneemt']},
 'cursus-radioactiviteit': {'lesdoelen': [
    'voorbeelden geven van natuurlijke en kunstmatige radioactiviteit',
    f'het verschil uitleggen tussen {B("bestraling")} en {B("besmetting")}',
    'het verschil uitleggen tussen geabsorbeerde, equivalente en effectieve dosis',
    'uit een gegeven dosis en blootstellingsduur het risico inschatten en vergelijken met de natuurlijke achtergrond',
    'uitleggen hoe je je beschermt tegen ioniserende straling (afstand, afscherming, tijd)',
    'met de halveringstijd de ouderdom van een voorwerp bepalen',
    f'het verschil uitleggen tussen {B("kernfusie")} en {B("kernsplijting")}, met toepassingen',
    'berekenen dat de totale rustenergie daalt bij kernsplijting',
    'de beperkingen van een fusiereactor uitleggen',
    'de wisselwerking analyseren tussen kernfysica en de samenleving (energie, geneeskunde, wapens)',
    f'de {B("effecten")} van ioniserende straling op organismen beschrijven',
    f'de veiligheid van een kerncentrale en het omgaan met {B("radioactief afval")} beschrijven']},
}

VERMOGEN = (
    '<h3>Elektrisch vermogen en energie</h3>'
    + IDEE.format('Hoe groter de spanning en de stroom, hoe meer energie een toestel per seconde omzet.')
    + ken('Elektrisch vermogen en energie', '<ul><li>Het <b>elektrisch vermogen</b> is de elektrische energie die een toestel per seconde omzet: '
          '<b>P = U · I</b> (in W).</li><li>De <b>elektrische energie</b>: <b>E = P · Δt</b>. In J als P in W en Δt in s; '
          'in <b>kWh</b> als P in kW en Δt in h. 1 kWh = 3,6 · 10⁶ J.</li><li>Met de wet van Ohm: <b>P = R · I²</b>. '
          'Het joule-effect stijgt met het kwadraat van de stroom.</li></ul>')
    + voorbeeld('Een waterkoker', 'Een waterkoker werkt op 230 V en er gaat 8,7 A door. Hij staat 3,0 minuten aan. Hoeveel energie zet hij om?', [
        ('Vermogen', 'P = U · I = 230 V · 8,7 A = 2,0 · 10³ W. <i>Waarom?</i> Vermogen is energie per seconde.'),
        ('Energie in J', 'Δt = 3,0 min = 180 s; E = P · Δt = 2,0 · 10³ W · 180 s = 3,6 · 10⁵ J'),
        ('Energie in kWh', 'E = 2,0 kW · 0,050 h = 0,10 kWh'),
        ('Afronden', 'E = 3,6 · 10⁵ J = 0,10 kWh')])
    + '<p><b>Waarom hoogspanning?</b> Een centrale levert een vast vermogen P = U · I. Bij een hoge spanning is de stroom klein. '
      'Het joule-effect in de leidingen (P = R · I²) is dan veel kleiner: er gaat minder energie verloren.</p>'
    + LETOP.format('Een kWh is een eenheid van <b>energie</b>, geen vermogen. Je betaalt voor energie.'))

BADGE = ('<span class="uitbr" style="display:inline-block;font-size:.72em;font-weight:700;color:#475569;border:1px solid #94a3b8;'
         'border-radius:6px;padding:1px 7px;margin-left:8px;vertical-align:middle">Uitbreiding · niet voor de toets</span>')


def _uitbr_h2(deel):
    import re
    def f(s):
        m = re.search(r'(<section class="blok" id="%s"[^>]*>\s*<h2>.*?)(</h2>)' % deel, s, re.S)
        if not m or 'class="uitbr"' in m.group(1): return s
        return s[:m.end(1)] + BADGE + s[m.end(1):]
    return f


def _uitbr_h3(titel):
    def f(s):
        o = f'<h3>{titel}</h3>'
        return s.replace(o, f'<h3>{titel}{BADGE}</h3>', 1) if o in s else s
    return f


WIJZIG = {
 'cursus-stroomkring': [_voor_test('deel3', VERMOGEN)],
 # cursus-atoommodel: deel 5 en 6 zijn 'alleen 5Wet' (screening 5Wet, december 2026)
 'cursus-zien-door-licht': [_uitbr_h3('Licht is een vorm van straling')],
}
NIEUW_OEF = {
 'cursus-stroomkring': [
    ('12', 'x11', oef('12', 'Rekenen: vermogen en energie',
        'Een strijkijzer werkt op 230 V en heeft een vermogen van 1800 W. Je strijkt 45 minuten.'
        '<ol class="deelvragen" type="a"><li>Bereken de stroomsterkte.</li><li>Bereken de energie in kWh.</li>'
        '<li>Eén kWh kost 0,30 euro. Wat kost het strijken?</li></ol>',
        [('a', 'I = ' + FR('P', 'U') + ' = ' + FR('1800 W', '230 V') + ' = 7,8 A'),
         ('b', 'E = P · Δt = 1,8 kW · 0,75 h = 1,4 kWh'),
         ('c', '1,4 kWh · 0,30 euro/kWh = 0,41 euro')], 'Vermogen in kW en tijd in h geeft energie in kWh.', lijnen=5)),
    ('13', '12', oef('13', 'Redeneren: waarom hoogspanning?',
        'Een windmolen levert 3,0 MW aan het net. Vergelijk transport op 10 kV en op 150 kV.'
        '<ol class="deelvragen" type="a"><li>Bereken de stroomsterkte in de leiding in beide gevallen.</li>'
        '<li>Hoeveel keer kleiner is het joule-effect in de leiding bij 150 kV? Leg uit met P = R · I².</li></ol>',
        [('a', 'I = ' + FR('P', 'U') + ': ' + FR('3,0 · 10⁶ W', '10 · 10³ V') + ' = 300 A; ' + FR('3,0 · 10⁶ W', '150 · 10³ V') + ' = 20 A'),
         ('b', 'de stroom is 15 keer kleiner, het joule-effect 15² = 225 keer kleiner')],
        'Hoge spanning, kleine stroom, weinig verlies.', lijnen=4))],
}
