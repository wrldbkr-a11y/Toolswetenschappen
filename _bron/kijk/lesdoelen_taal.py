"""Lesdoelen in leerlingentaal (december 2026): één werkwoord en één ding per lesdoel, de leerling ziet wat hij moet maken. Vaktermen en het niveau van het leerplan blijven.
Alle cursussen (chemie 3ASO hier, de rest in lesdoelen_taal_inhoud.py). Schrijft de lijst bij Lesdoelen en de checklist (Wat moet je kennen en kunnen?), en zet onder de lesdoelen een uitklapper met de werkwoorden van dat hoofdstuk.
Volgorde en aantal zijn die van route_inhoud.py en perdoel.py. Idempotent. Daarna route.py en bouw_rem.py. De lijst WERKWOORDEN staat ook vooraan in Word (via werkwoorden_leerling.json)."""
import re, json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
WERKWOORDEN = [   # in de lijst vooraan in Word komen er per cursus hoogstens 8, de moeilijkste eerst (volgorde = voorrang)
 ('Uitleggen', 'uitleggen', 'Je zegt in eigen zinnen wat iets betekent, hoe iets werkt of waarom je iets kiest. Je gebruikt de vakwoorden.'),
 ('Verklaren', 'verklaren', 'Je zegt waarom iets gebeurt: eerst de oorzaak, dan het gevolg. Gebruik “omdat” of “daardoor”.'),
 ('Illustreren', 'illustreren', 'Je geeft zelf een voorbeeld en zegt waarom het past.'),
 ('Aantonen', 'aantonen', 'Je bewijst dat iets klopt met een berekening, een meting of een waarneming.'),
 ('Analyseren', 'analyseren', 'Je zoekt verbanden in de gegevens en trekt zelf een besluit.'),
 ('Afleiden', 'afleiden', 'Je gebruikt wat je krijgt (een tekening, een grafiek, een formule) om zelf het antwoord te vinden.'),
 ('Voorspellen', 'voorspellen', 'Je zegt vooraf wat er zal gebeuren en waarom je dat denkt.'),
 ('Opstellen', 'opstellen', 'Je maakt iets zelf, stap voor stap. Bijvoorbeeld een formule of een schema.'),
 ('Construeren', 'construeren', 'Je tekent heel precies, met een lat en met vaste regels.'),
 ('Omvormen', 'omvormen', 'Je schrijft de formule zo dat de gevraagde grootheid alleen staat.'),
 ('Vergelijken', 'vergelijken', 'Je zegt wat hetzelfde is en wat verschilt.'),
 ('Beschrijven', 'beschrijven', 'Je zegt in eigen zinnen hoe iets eruitziet of wat er gebeurt. Je moet niet zeggen waarom.'),
 ('Bepalen', 'bepalen', 'Je zoekt het antwoord met een tekening, een meting of een berekening.'),
 ('Benoemen', 'benoemen', 'Je geeft de juiste naam.'),
 ('Aflezen', 'aflezen', 'Je haalt informatie uit een figuur, een grafiek of een tabel.')]
ASO_BIO = 'waterhuishouding-planten homeostase receptoren oog receptoren-organismen reageren spieren klieren zenuwstelsel coordinatie'
CURSUS = {   # id van de Word-cursus: pagina's (chemie-3aso: alle chemiepagina's)
 'biologie-3aso': ASO_BIO, 'fysica-3aso': 'krachten-3aso snelheid-3aso',
 'fysica-3nw': 'zien-door-licht weerkaatsing lichtbreking lenzen zwaartekracht-wrijving-veer krachten-beweging krachtmoment snelheid',
 'fysica-4nw': 'druk-vaste-stoffen druk-gassen druk-vloeistoffen archimedes energie-systemen arbeid-vermogen energie-behoud warmte faseovergangen gaswetten lading-stroom stroomkring schakelingen-4nw',
 'fysica-5wet': 'ladingen coulomb elektrisch-veld potentiaal schakelingen magnetisme lorentzkracht inductie atoommodel kernverval radioactiviteit'}
D = {
'chemie-wetenschap': ['bij een voorbeeld uitleggen of het een *fysisch* of een *chemisch verschijnsel* is', 'uitleggen voor welk gevaar een *gevarensymbool* waarschuwt', 'zeggen of een zin op een etiket een *H-zin* (gevaar) of een *P-zin* (voorzorg) is', 'uitleggen hoe je een product in het labo of thuis *veilig* gebruikt'],
'chemie-mengsels': ['uitleggen of iets een *zuivere stof* of een *mengsel* is, met het woord deeltjes', 'zeggen uit welke stoffen een mengsel bestaat (de *bestanddelen*)', 'uitleggen waarom een mengsel *homogeen* of *heterogeen* is', 'zeggen welk soort mengsel iets is (*oplossing*, *suspensie*, *emulsie* …): kijk of de bestanddelen vast, vloeibaar of gas zijn', 'uitleggen wat een *stofeigenschap* is', 'met de kooktemperatuur aantonen of een stof zuiver is', 'het verschil uitleggen tussen een *stofeigenschap* en een *voorwerpseigenschap*'],
'chemie-scheidingstechnieken': ['met een voorbeeld illustreren dat een *scheidingstechniek* een verschil in *stofeigenschap* gebruikt', 'bij een mengsel uitleggen in welke stofeigenschap de stoffen verschillen (deeltjesgrootte, massadichtheid, kooktemperatuur, oplosgedrag)', 'bij een mengsel de juiste scheidingstechniek kiezen', 'de *onderdelen* van een opstelling benoemen (bv. trechter, filtraat)', 'beschrijven waar elke stof naartoe gaat bij een scheiding', 'met een eenvoudige proef zelf een mengsel scheiden en een besluit schrijven', 'bij een voorbeeld uit het dagelijks leven zeggen welke scheidingstechniek je gebruikt'],
'chemie-atomen-elementen': ['uitleggen wat het betekent dat het *atoommodel* een *dynamisch* model is', 'beschrijven hoe een atoom eruitziet volgens *Dalton*, *Thomson*, *Rutherford* en *Bohr*', 'de atoommodellen in de juiste volgorde zetten, van oud naar nieuw', 'verklaren waarom een atoommodel vervangen werd door een nieuw model', 'het *chemisch symbool* schrijven bij de naam van een element, en de naam bij het symbool'],
'chemie-atoombouw': ['beschrijven hoe een atoom opgebouwd is volgens het *atoommodel van Bohr*: *kern* en *elektronenmantel*', 'de plaats en de lading geven van een proton, een neutron en een elektron (de *elementaire deeltjes*)', 'bij de eerste 18 elementen de elektronen op de schillen tekenen (de *elektronenconfiguratie*)', 'bij de eerste 18 elementen de elektronenconfiguratie met cijfers schrijven, zoals 2/8/1', 'uitleggen wat *valentie-elektronen* zijn', 'uitleggen waarom we de schillen *energieniveaus* noemen', 'de valentie-elektronen als stippen rond het symbool tekenen (het *elektron-stipmodel*)', 'met het *atoomnummer Z* zeggen hoeveel protonen en elektronen een atoom heeft', 'met het atoomnummer en het *massagetal A* berekenen hoeveel neutronen een atoom heeft', 'het symbool van een element schrijven met het massagetal en het atoomnummer erbij', 'met een berekening aantonen wat het verband is tussen de *absolute* en de *relatieve atoommassa*'],
'chemie-pse': ['uitleggen in welke volgorde de elementen in het *PSE* staan', 'in het PSE aanduiden waar de *metalen*, de *niet-metalen* en de *edelgassen* staan', 'uitleggen wat het *groepsnummer* zegt over het aantal valentie-elektronen', 'uitleggen wat het *periodenummer* zegt over het aantal schillen', 'in het PSE aflezen hoeveel schillen en valentie-elektronen een atoom heeft, en omgekeerd', 'met het PSE voorspellen welke elementen op dezelfde manier reageren', 'uitleggen wat een hoge of een lage *elektronegativiteit* betekent', 'verklaren waarom edelgassen (bijna) niet reageren, met het woord *edelgasconfiguratie*'],
'chemie-ionvorming': ['met het atoommodel verklaren waarom een atoom een *ion* vormt', 'met het PSE voorspellen of een atoom elektronen afgeeft of opneemt', 'de notatie en de naam van een ion geven', 'berekenen hoeveel protonen en elektronen een ion heeft'],
'chemie-samenstelling': ['een *enkelvoudige* en een *samengestelde stof* tekenen met het deeltjesmodel', 'de naam geven bij de formule van een enkelvoudige stof, en omgekeerd (*zuurstofgas*, *ozon*, *stikstofgas*, *waterstofgas* …)', 'het verschil uitleggen tussen een *analyse* en een *synthese*', 'met het *toestel van Hofmann* aantonen dat water een samengestelde stof is', 'uitleggen wat de *index* in een formule betekent', 'het verschil uitleggen tussen een *index* en een *coëfficiënt*', 'met de formule of de naam zeggen of een stof enkelvoudig of samengesteld is'],
'chemie-bindingen': ['tekenen hoe een metaal elektronen afgeeft aan een niet-metaal, tot ze allebei de edelgasconfiguratie hebben (*ionbinding*)', 'tekenen hoe twee niet-metalen elektronen delen, tot ze allebei de edelgasconfiguratie hebben (*atoombinding*)', 'tekenen hoe een metaal opgebouwd is: positieve ionen met vrije elektronen ertussen (*metaalbinding*)', 'de *Lewisstructuur* tekenen van een stof met atoombindingen', 'met het PSE uitleggen of een stof een *ionverbinding* of een *covalente verbinding* is', 'uitleggen welk *rooster* een stof heeft: ionrooster, molecuulrooster, atoomrooster of metaalrooster', 'de *chemische formule* van een binaire stof opstellen als je alleen de twee elementen krijgt', 'de *systematische naam* van een binaire stof geven bij de formule, en de formule bij de naam', 'uitleggen waarom een atoombinding *polair* of *apolair* is'],
'chemie-reactiewetten': ['in een *reactievergelijking* zeggen wat de *reagentia* en wat de *reactieproducten* zijn', 'uitleggen wat de *wet van behoud van massa* betekent', 'met de wet van behoud van massa voorspellen wat een weegschaal aangeeft na een reactie, in een open en in een gesloten ruimte', 'uitleggen wat de *wet van behoud van atomen* betekent', 'een reactievergelijking *balanceren*, zodat links en rechts evenveel atomen van elke soort staan', 'uitleggen waarom je bij het balanceren alleen *coëfficiënten* mag aanpassen'],
'chemie-energie': ['met een waarneming uitleggen of een reactie *exo-energetisch* of *endo-energetisch* is', 'op een *energiediagram* aflezen of een reactie exo- of endo-energetisch is', 'zelf een energiediagram tekenen bij een reactie']}
CSS = '<style id="ww-css">.ww-hulp{margin:12px 0 0;font-size:.95em}.ww-hulp summary{cursor:pointer;color:#2F6FB0;font-weight:600}.ww-hulp dl{margin:8px 0 0}.ww-hulp dt{font-weight:700}.ww-hulp dd{margin:0 0 6px}@media(max-width:600px){main table{display:block;overflow-x:auto;max-width:100%}}</style>'
def main():
    import sys; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from lesdoelen_taal_inhoud import D as D2; D.update(D2)
    for p, L in D.items():
        f = R / f'cursus-{p}.html'; t = f.read_text(encoding='utf-8'); B = [re.sub(r'\*(.+?)\*', r'<b>\1</b>', x) for x in L]
        t = re.sub(r'<!--wwh-->.*?<!--/wwh-->', '', t, flags=re.S); t = re.sub(r'<style id="ww-css">.*?</style>', '', t)
        UL = lambda k: [m for m in re.finditer(r'(<ul class="%s"[^>]*>)(.*?)</ul>' % k, t, re.S)]
        LI = lambda m: re.findall(r'<li([^>]*)>(.*?)</li>', m[2], re.S)
        a = UL('doelen')
        while sum(len(LI(m)) for m in a) > len(L): a = a[1:]      # een eerste lijst met voorkennis hoort er niet bij
        k = UL('kunnen'); assert len(k) == 1 and sum(len(LI(m)) for m in a) == len(LI(k[0])) == len(L), (p, [len(LI(m)) for m in a], len(LI(k[0])), len(L))
        n, vv = 0, []
        for m in a:
            li = LI(m); deel = B[n:n + len(li)]; rauw = L[n:n + len(li)]; n += len(li)
            hier = [(w, u) for w, v, u in WERKWOORDEN if any(re.search(r'\b' + v + r'\b', x) for x in rauw)]
            hulp = '' if not hier else '<!--wwh--><details class="ww-hulp"><summary>Wat moet je doen bij deze werkwoorden?</summary><dl>' + ''.join(f'<dt>{w}</dt><dd>{u}</dd>' for w, u in hier) + '</dl></details><!--/wwh-->'
            vv.append((m[0], m[1] + ''.join(f'<li{at}>{x}{"." if i == len(deel) - 1 else ";"}</li>' for i, (x, (at, _)) in enumerate(zip(deel, li))) + '</ul>' + hulp))
        li = LI(k[0]); ro = [re.search(r'<!--route-->.*?<!--/route-->', x, re.S)[0] for _, x in li]
        vv.append((k[0][0], k[0][1] + ''.join(f'<li{at}>☐ Ik kan {x}.{r}</li>' for x, r, (at, _) in zip(B, ro, li)) + '</ul>'))
        for oud, nieuw in vv: assert t.count(oud) == 1, p; t = t.replace(oud, nieuw)
        t = t.replace('</head>', CSS + '</head>', 1); f.write_text(t, encoding='utf-8')
    uit = {}
    for c, ps in {'chemie-3aso': ' '.join(p for p in D if p.startswith('chemie-')), **CURSUS}.items():
        alles = ' | '.join(x for p in ps.split() for x in D[p])
        uit[c] = [[w, u] for w, v, u in WERKWOORDEN if re.search(r'\b' + v + r'\b', alles)][:8]
    (R / '_bron/word/werkwoorden_leerling.json').write_text(json.dumps(uit, ensure_ascii=False, indent=0), encoding='utf-8')
    print({c: [w for w, _ in x] for c, x in uit.items()})
if __name__ == '__main__': main(); print(len(D), 'hoofdstukken,', sum(map(len, D.values())), 'lesdoelen in leerlingentaal')
