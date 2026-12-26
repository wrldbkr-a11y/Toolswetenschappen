"""Inhoud voor leerplan_3aso.py: lesdoelen, basisoefeningen, wijzigingen en nieuwe oefeningen (3ASO, leerplan II-Nat'-d)."""
from leerplan_3aso_wijzig import WIJZIG, NIEUW_OEF

B = lambda t: f'<b>{t}</b>'

DOELEN = {
 # Regel: één werkwoord en één ding per lesdoel; toetsbaar; leerlingentaal. Het werkwoord volgt het leerplandoel.
 # ---------------- chemie ----------------
 'cursus-chemie-wetenschap': {'lesdoelen': [
    f'uitleggen wat je in de chemie bestudeert: de {B("samenstelling")}, de {B("eigenschappen")} en de {B("omzettingen")} van stoffen',
    f'met een voorbeeld uitleggen of iets een {B("fysisch")} of een {B("chemisch verschijnsel")} is',
    f'uitleggen wat een {B("gevarensymbool")} op een etiket betekent',
    f'een {B("H-zin")} of een {B("P-zin")} indelen als gevaar of voorzorg',
    f'uitleggen hoe je een product in het labo of thuis {B("veilig")} gebruikt']},
 'cursus-chemie-mengsels': {'lesdoelen': [
    f'met het deeltjesmodel een {B("zuivere stof")} en een {B("mengsel")} onderscheiden',
    f'de {B("bestanddelen")} van een mengsel noemen',
    f'uitleggen waarom een mengsel {B("homogeen")} of {B("heterogeen")} is',
    f'een mengsel indelen bij de juiste soort ({B("oplossing")}, {B("suspensie")}, {B("emulsie")} …) met de aggregatietoestand van de bestanddelen',
    f'uitleggen wat een {B("stofeigenschap")} is',
    f'met de kooktemperatuur aantonen of een stof zuiver is',
    f'een {B("stofeigenschap")} en een {B("voorwerpseigenschap")} onderscheiden']},
 'cursus-chemie-scheidingstechnieken': {'lesdoelen': [
    f'uitleggen dat een {B("scheidingstechniek")} een verschil in {B("stofeigenschap")} gebruikt',
    f'bij een mengsel uitleggen in welke stofeigenschap de stoffen verschillen (deeltjesgrootte, massadichtheid, kooktemperatuur, oplosgedrag)',
    f'bij een mengsel de juiste scheidingstechniek kiezen',
    f'zeggen wat er met elke stof gebeurt bij een scheiding',
    f'met een eenvoudige proef een mengsel scheiden en zelf een besluit trekken',
    f'bij een voorbeeld uit het dagelijks leven de scheidingstechniek herkennen']},
 'cursus-chemie-atomen-elementen': {'lesdoelen': [
    f'uitleggen waarom het {B("atoommodel")} een {B("dynamisch")} model is',
    f'de atoommodellen van {B("Dalton")}, {B("Thomson")}, {B("Rutherford")} en {B("Bohr")} beschrijven',
    f'de atoommodellen in de juiste volgorde zetten',
    f'uitleggen waarom een atoommodel vervangen werd',
    f'het {B("chemisch symbool")} geven bij de naam van een element, en omgekeerd']},
 'cursus-chemie-atoombouw': {'lesdoelen': [
    f'met het {B("atoommodel van Bohr")} de bouw van een atoom beschrijven: {B("kern")} en {B("elektronenmantel")}',
    f'de {B("elementaire deeltjes")} (proton, neutron, elektron) en hun plaats en lading geven',
    f'voor de eerste 18 elementen de {B("elektronenconfiguratie")} tekenen',
    f'voor de eerste 18 elementen de elektronenconfiguratie noteren (2/8/1)',
    f'uitleggen wat {B("valentie-elektronen")} zijn',
    f'uitleggen dat de schillen {B("energieniveaus")} zijn',
    f'de valentie-elektronen tekenen met het {B("elektron-stipmodel")}',
    f'met het {B("atoomnummer Z")} het aantal protonen en elektronen bepalen',
    f'met het atoomnummer en het {B("massagetal A")} het aantal neutronen bepalen',
    f'een element voorstellen met atoomnummer en massagetal',
    f'met een berekening het verband aantonen tussen de {B("absolute")} en de {B("relatieve atoommassa")}']},
 'cursus-chemie-pse': {'lesdoelen': [
    f'uitleggen hoe het {B("PSE")} gerangschikt is: volgens toenemend atoomnummer',
    f'aanduiden waar de {B("metalen")}, de {B("niet-metalen")} en de {B("edelgassen")} staan',
    f'met het PSE het verband uitleggen tussen het {B("groepsnummer")} en het aantal valentie-elektronen',
    f'met het PSE het verband uitleggen tussen het {B("periodenummer")} en het aantal schillen',
    f'met het PSE de bouw van een atoom afleiden, en omgekeerd',
    f'met het PSE voorspellen welke elementen op dezelfde manier reageren',
    f'uitleggen wat een hoge of lage {B("elektronegativiteit")} betekent',
    f'uitleggen wat de {B("edelgasconfiguratie")} is en waarom edelgassen (bijna) niet reageren']},
 'cursus-chemie-ionvorming': {'lesdoelen': [
    f'met het atoommodel uitleggen waarom een atoom een {B("ion")} vormt',
    f'met het PSE voorspellen of een atoom elektronen afgeeft of opneemt',
    f'de naam en de notatie van een ion geven',
    f'het aantal protonen en elektronen van een ion bepalen']},
 'cursus-chemie-samenstelling': {'lesdoelen': [
    f'met het deeltjesmodel een {B("enkelvoudige")} en een {B("samengestelde stof")} onderscheiden',
    f'de naam geven bij de formule van een enkelvoudige stof, en omgekeerd ({B("zuurstofgas")}, {B("ozon")}, {B("stikstofgas")}, {B("waterstofgas")} …)',
    f'het verschil uitleggen tussen een {B("analyse")} en een {B("synthese")}',
    f'met het {B("toestel van Hofmann")} uitleggen dat water een samengestelde stof is',
    f'de betekenis van de {B("index")} in een formule uitleggen',
    f'het verschil uitleggen tussen een {B("index")} en een {B("coëfficiënt")}',
    f'met de formule of de naam een stof indelen als enkelvoudig of samengesteld']},
 'cursus-chemie-bindingen': {'lesdoelen': [
    f'een {B("ionbinding")} opstellen als streven naar de edelgasconfiguratie',
    f'een {B("atoombinding")} opstellen als streven naar de edelgasconfiguratie',
    f'een {B("metaalbinding")} opstellen als streven naar de edelgasconfiguratie',
    f'de {B("Lewisstructuur")} van een binaire stof opstellen',
    f'met het PSE een stof indelen als {B("ionverbinding")} of {B("covalente verbinding")}',
    f'het {B("rooster")} van een stof herkennen: ionrooster, molecuulrooster, atoomrooster of metaalrooster',
    f'de {B("chemische formule")} van een binaire stof opstellen',
    f'de {B("systematische naam")} van een binaire stof vormen uit de formule, en omgekeerd',
    f'uitleggen of een atoombinding {B("polair")} of {B("apolair")} is']},
 'cursus-chemie-reactiewetten': {'lesdoelen': [
    f'in een {B("reactievergelijking")} de {B("reagentia")} en de {B("reactieproducten")} aanduiden',
    f'uitleggen wat de {B("wet van behoud van massa")} zegt',
    f'met de wet van behoud van massa voorspellen wat een weegschaal aangeeft bij een open en een gesloten ruimte',
    f'uitleggen wat de {B("wet van behoud van atomen")} zegt',
    f'een reactievergelijking {B("balanceren")}',
    f'uitleggen waarom je bij het balanceren alleen {B("coëfficiënten")} mag aanpassen']},
 'cursus-chemie-energie': {'lesdoelen': [
    f'met een waarneming uitleggen of een reactie {B("exo-energetisch")} of {B("endo-energetisch")} is',
    f'uit een {B("energiediagram")} afleiden of een reactie exo- of endo-energetisch is',
    f'een energiediagram tekenen bij een gegeven reactie']},
 # ---------------- biologie ----------------
 'cursus-waterhuishouding-planten': {'lesdoelen': [
    f'met een voorbeeld uitleggen wat {B("waterhuishouding")} bij planten is',
    f'de {B("plantenorganen")} en hun functie geven',
    f'uitleggen waarom {B("wortelhaartjes")} veel water kunnen opnemen',
    f'uitleggen hoe water via de {B("houtvaten")} opwaarts gaat',
    f'uitleggen hoe {B("assimilaten")} via de {B("zeefvaten")} vervoerd worden',
    f'met de woorden {B("turgor")} en {B("sluitcellen")} uitleggen hoe een {B("huidmondje")} opengaat en sluit',
    f'uitleggen hoe een plant met {B("negatieve feedback")} reageert op te weinig water']},
 'cursus-homeostase': {'lesdoelen': [
    f'met een voorbeeld aantonen dat een plant of dier als een {B("systeem")} werkt: prikkel opvangen, verwerken, reageren',
    f'uitleggen wat een {B("prikkel")} is',
    f'voorbeelden geven van prikkels uit het {B("intern")} en het {B("extern milieu")}',
    f'uitleggen wat {B("homeostase")} is, met een voorbeeld uit je lichaam',
    f'een {B("feedbacksysteem")} voorstellen in een schema',
    f'met een grafiek uitleggen hoe {B("negatieve feedback")} werkt',
    f'het verschil uitleggen tussen {B("negatieve")} en {B("positieve feedback")}',
    f'met een voorbeeld bij een plant en bij een dier illustreren hoe feedback zorgt voor homeostase']},
 'cursus-receptoren': {'lesdoelen': [
    f'uitleggen welke {B("receptor")} welke prikkel opvangt: foto-, mechano-, thermo-, chemo- en pijnreceptoren',
    f'uitleggen dat een receptor een prikkel omzet in een {B("impuls")}',
    f'met een voorbeeld uitleggen wat een {B("prikkeldrempel")} is',
    f'met een voorbeeld uitleggen wat {B("prikkelgewenning")} is',
    f'uitleggen wat er met de prikkeldrempel gebeurt bij prikkelgewenning',
    f'uitleggen wat een {B("prikkelfilter")} is en waar die werkt']},
 'cursus-oog': {
    'lesdoelen': [
        f'de {B("delen van het oog")} aanduiden en hun functie geven',
        f'de bouw van het {B("netvlies")} uitleggen: zenuwcellen, fotoreceptoren, pigmentcellen'],
    'lesdoelen_d2': [
        f'de {B("weg van het licht")} in het oog uitleggen en op een tekening aanduiden',
        f'uitleggen hoe de {B("lens van vorm verandert")} om scherp te zien dichtbij en veraf',
        f'{B("staafjes")} en {B("kegeltjes")} vergelijken: plaats, aantal en wat ze waarnemen',
        f'uitleggen hoe je {B("kleuren")} ziet met drie soorten kegeltjes',
        f'uitleggen dat het beeld ontstaat in de {B("hersenen")}',
        f'uitleggen wat een {B("optische illusie")} is']},
 'cursus-receptoren-organismen': {'lesdoelen': [
    f'met een voorbeeld uitleggen hoe een {B("dier")} een prikkel opvangt met een receptor',
    f'met een voorbeeld uitleggen hoe een {B("plant")} een prikkel opvangt en erop reageert']},
 'cursus-reageren': {'lesdoelen': [
    f'bij een voorbeeld het schema prikkel → receptor → verwerking → effector → effect invullen',
    f'uitleggen of een reactie {B("bewust")} of {B("onbewust")} is',
    f'uitleggen of je met een {B("spier")} of met een {B("klier")} reageert']},
 'cursus-spieren': {'lesdoelen': [
    f'de functie van {B("spieren")}, {B("pezen")} en {B("gewrichten")} uitleggen',
    f'{B("dwarsgestreepte spieren")}, {B("gladde spieren")} en de {B("hartspier")} vergelijken',
    f'de drie soorten spierweefsel herkennen op een afbeelding',
    f'met voorbeelden het verschil in aansturing illustreren tussen dwarsgestreepte spieren ({B("bewust")}) en gladde spieren ({B("onbewust")})',
    f'met biceps en triceps uitleggen hoe {B("antagonisten")} samenwerken',
    f'uitleggen hoe de kringspieren van de slokdarm voedsel verder duwen']},
 'cursus-klieren': {'lesdoelen': [
    f'{B("exocriene")} en {B("endocriene klieren")} vergelijken: met of zonder afvoerbuis',
    f'uitleggen waar een exocriene en een endocriene klier hun stof naartoe sturen',
    f'twee {B("exocriene klieren")} met hun klierafscheiding en functie geven',
    f'twee {B("endocriene klieren")} met hun hormoon en functie geven']},
 'cursus-zenuwstelsel': {
    'lesdoelen_d2': [
        f'het verschil uitleggen tussen het {B("centrale")} en het {B("perifere zenuwstelsel")}',
        f'de grote {B("delen van de hersenen")} en het {B("ruggenmerg")} aanduiden en hun taak geven'],
    'lesdoelen_d4': [
        f'de {B("delen van het neuron")} aanduiden en hun functie geven',
        f'de {B("soorten neuronen")} herkennen aan hun plaats in de reflexboog',
        f'uitleggen hoe een impuls binnen een neuron geleid wordt ({B("elektrisch")})',
        f'uitleggen hoe een impuls over een {B("synaps")} doorgegeven wordt ({B("chemisch")})']},
 'cursus-coordinatie': {'lesdoelen_d3': [
    f'het verschil uitleggen tussen informatie via het {B("zenuwstelsel")} en via het {B("hormoonstelsel")}',
    f'uitleggen hoe de {B("alvleesklier")} de {B("bloedsuikerspiegel")} normaal houdt']},
 # ---------------- fysica ----------------
 'cursus-krachten-3aso': {
    'lesdoelen': [
        f'een meetresultaat noteren met het juiste symbool en de {B("SI-eenheid")}',
        f'een eenheid omzetten naar een {B("afgeleide eenheid")} en omgekeerd',
        f'een meetresultaat noteren met het juiste aantal {B("beduidende cijfers")}, passend bij het meetinstrument',
        f'rekenen met de {B("wetenschappelijke notatie")}'],
    'lesdoelen_d2': [
        f'in een situatie aantonen of een kracht een {B("statisch")} of een {B("dynamisch effect")} heeft',
        f'de vier kenmerken van een kracht als {B("vector")} geven',
        f'een kracht {B("tekenen op schaal")}'],
    'lesdoelen_d4': [
        f'aantonen hoe een resulterende kracht de {B("bewegingstoestand")} verandert: sneller, trager of van richting',
        f'het {B("traagheidsbeginsel")} uitleggen in vier stappen',
        f'de {B("snelheidsvector")} even later tekenen',
        f'de {B("wrijvingskracht")} als vector tekenen'],
    'lesdoelen_d7': [
        f'uitleggen dat de {B("zwaartekracht")} werkt in het {B("zwaarteveld")} van een hemellichaam',
        f'F<sub>z</sub> als vector tekenen',
        f'met de formule {B("F<sub>z</sub> = m · g")} de zwaartekracht berekenen',
        f'de formule F<sub>z</sub> = m · g omvormen om de massa of de zwaarteveldsterkte te berekenen',
        f'uitleggen wat er met de zwaartekracht gebeurt als de massa verdubbelt',
        f'het verschil uitleggen tussen {B("massa")} en {B("gewicht")}',
        f'in een situatie de {B("zwaartekracht")}, de {B("normaalkracht")} en het {B("gewicht")} onderscheiden'],
    'lesdoelen_d10': [
        f'uitleggen wat {B("veerkracht")} is',
        f'het verband tussen veerkracht, veerconstante en uitrekking in woorden uitleggen',
        f'met de formule {B("F<sub>v</sub> = k · Δl")} de veerkracht berekenen',
        f'de formule F<sub>v</sub> = k · Δl omvormen om de veerconstante of de uitrekking te berekenen']},
 'cursus-snelheid-3aso': {
    'lesdoelen': [
        f'het verschil uitleggen tussen {B("positie")}, {B("verplaatsing")}, {B("tijdstip")} en {B("tijdsverloop")}',
        f'uitleggen wat een {B("puntmassa")} en een {B("baan")} is'],
    'lesdoelen_d3': [
        f'uitleggen wat {B("snelheid")} is',
        f'het verschil uitleggen tussen {B("gemiddelde")} en {B("ogenblikkelijke snelheid")}',
        f'een snelheid omzetten van m/s naar km/h en omgekeerd',
        f'een {B("eenparig rechtlijnige beweging")} (ERB) herkennen en uitleggen waarom het een ERB is',
        'met de formule v = <span class="fr"><span>Δx</span><span>Δt</span></span> de snelheid berekenen',
        f'de formule <b>omvormen</b> om de verplaatsing of het tijdsverloop te berekenen',
        f'de {B("x(t)-grafiek")} van een ERB tekenen en aflezen',
        f'de {B("v(t)-grafiek")} van een ERB tekenen en aflezen',
        f'het verband uitleggen tussen de {B("helling")} van de x(t)-grafiek en de snelheid',
        f'uitleggen wat het {B("differentiequotiënt")} Δx/Δt betekent in een grafiek',
        f'uit een v(t)-grafiek afleiden of een voorwerp {B("versnelt")}, {B("vertraagt")} of even snel beweegt']},
}

# basisoefeningen (oorspronkelijke nummers); de rest wordt "Extra oefenen". N… = nieuwe oefeningen.
r = lambda a, b: [str(i) for i in range(a, b + 1)]
BASIS = {
 'cursus-chemie-wetenschap': r(1, 8) + ['11'],
 'cursus-chemie-mengsels': r(1, 7) + ['10'],
 'cursus-chemie-scheidingstechnieken': ['1', '2', '5', '6', '7', '8', '11', 'K1', 'K2', 'N1', 'N2', 'N3'],
 'cursus-chemie-atomen-elementen': r(1, 8) + ['11'],
 'cursus-chemie-atoombouw': ['1', '2', '3', '4', '7', '8', '9', '10', '11', '12', '15', 'N1'],
 'cursus-chemie-pse': r(1, 11) + ['14'],
 'cursus-chemie-ionvorming': r(1, 7) + ['10'],
 'cursus-chemie-samenstelling': r(1, 7) + ['10', 'N1', 'N2'],
 'cursus-chemie-bindingen': r(1, 6) + ['9', 'N1', 'N2'],
 'cursus-chemie-reactiewetten': r(1, 9) + ['11', '12'],
 'cursus-chemie-energie': r(1, 5) + ['8'],
 'cursus-waterhuishouding-planten': ['1', '2', '3', '5', '7', '8', '9', '10', '14', 'N1', 'N2'],
 'cursus-homeostase': r(1, 7) + ['11', 'G1', 'K1', 'K2'],
 'cursus-receptoren': r(1, 6) + ['10'],
 'cursus-oog': r(1, 8) + ['12', '13'],
 'cursus-receptoren-organismen': r(1, 4) + ['8'],
 'cursus-reageren': r(1, 4) + ['8'],
 'cursus-spieren': r(2, 8) + ['12'],
 'cursus-klieren': r(2, 7) + ['11'],
 'cursus-zenuwstelsel': r(1, 5) + ['10'],
 'cursus-coordinatie': r(1, 6) + ['9', '10'],
 'cursus-krachten-3aso': [x for x in r(1, 12) + r(15, 23) + r(26, 37) + r(40, 49) + r(52, 57) + ['63', 'K1', 'K2']
                          if x not in {'3', '8', '10', '12', '16', '22', '23', '31', '32', '33', '36', '42', '47', '49'}],
 'cursus-snelheid-3aso': ['1', '2', '7', '8', '9', '10', '11', '12', '13', '17'],
}
