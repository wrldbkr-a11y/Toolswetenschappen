# Zet in de cursuspagina's een vak "Zelfstandig met de tool" (of "Met de tool, begeleid") na de juiste toolknop.
# Zelfstandig: de tool geeft zelf feedback (nieuwe opgaven, controle). Begeleid: de tool toont iets;
# de leerkracht start kort klassikaal, daarna werken de leerlingen met een voorspel-en-controleeropdracht.
# Idempotent: oude vakken (tussen <!--zelfst--> en <!--/zelfst-->) worden eerst verwijderd.
# Uitvoeren na planning.py en vóór lettertype.py.
import re, os, html

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HIER, '..', '..'))

def oefen(onderwerp, n=8):
    return ('Z', [f'Open "Oefenen" in de tool en kies {onderwerp}.', f'Maak minstens {n} vragen. Reken eerst op papier, vul dan in.',
                  'Fout? Kijk naar de uitwerking en probeer een nieuwe vraag van dezelfde soort.'],
            'je score en één vraag die je eerst fout had: wat deed je verkeerd?')

D = {
 # ---------------- 3NW
 'krachten-beweging': {
  'krachten-beweging.html#s0b': ('Z', ['Kies "Tekenen" en teken 4 krachten op schaal. Controleer telkens.', 'Kies daarna "Grootte aflezen" en maak er 4.'],
                                 'de schaal van één opgave en hoe lang de pijl dan moest zijn.'),
  'krachten-beweging.html#s7': ('Z', ['Maak minstens 6 opgaven.', 'Bepaal telkens eerst de resulterende kracht. Pas dan kies je wat er met de snelheid gebeurt.'],
                                'je score en één opgave die je fout had: welke kracht vergat je?')},
 'krachtmoment': {
  'krachten.html#km3': ('B', ['Zet links 30 kg op 2,0 m van het draaipunt.', 'Voorspel eerst: op welke afstand moet 40 kg rechts zitten? Schrijf je antwoord op.', 'Controleer in de tool. Doe hetzelfde met 20 kg rechts.'],
                        'je twee voorspellingen en of ze klopten.'),
  'krachten.html#oef': oefen('het onderwerp "krachtmoment"')},
 'zwaartekracht-wrijving-veer': {
  'krachten.html#ve1': ('B', ['Hang een kleine massa aan de veer en haal ze er weer af.', 'Doe hetzelfde met een heel grote massa.'],
                        'bij welke massa was de vervorming elastisch en bij welke plastisch? Hoe zie je dat?'),
  'krachten.html#oef': oefen('een onderwerp van dit hoofdstuk (zwaartekracht, wrijving of veerkracht)')},
 'snelheid': {
  'snelheid-afgelegde-weg.html#s4': ('Z', ['Maak 3 opgaven met een x(t)-grafiek en 3 met een v(t)-grafiek. Controleer telkens.', 'Maak daarna 5 vragen bij "Rekenen oefenen".'],
                                     'één grafiek die je fout las en wat je nu anders doet.')},
 'lenzen': {
  'optica.html#s10': ('B', ['Zet het voorwerp ver van de lens. Schuif het daarna stap voor stap dichter.', 'Voorspel bij elke plaats eerst: reëel of virtueel? Vergroot of verkleind? Kijk dan in de tool.'],
                      'bij welke plaats van het voorwerp het beeld virtueel wordt.')},
 'weerkaatsing': {
  'optica.html#s12': ('B', ['Klik stap voor stap verder.', 'Teken na elke stap dezelfde straal in je eigen schets van het potlood.'],
                      'waarom je de weerkaatste stralen achter de spiegel moet verlengen.')},
 # ---------------- 4NW
 'archimedes': {
  'druk.html#s9': ('B', ['Kies een voorwerp en een vloeistof. Voorspel: zinkt, zweeft of drijft het?', 'Laat het los en controleer. Doe dit voor drie voorwerpen.'],
                   'je regel: wanneer zinkt een voorwerp? Gebruik het woord "massadichtheid".'),
  'druk.html#s12': oefen('het onderdeel "archimedeskracht"')},
 'druk-gassen': {'druk.html#s12': oefen('het onderdeel "gassen"')},
 'druk-vaste-stoffen': {'druk.html#s12': oefen('het onderdeel "vaste stoffen"')},
 'druk-vloeistoffen': {
  'druk.html#s6': ('B', ['Kies een vloeistof en zet de druksonde op een diepte. Lees de druk af.', 'Voorspel: wat gebeurt er met de druk als je twee keer zo diep gaat? En in een ander vat? Controleer.'],
                   'waar de hydrostatische druk wel en niet van afhangt.'),
  'druk.html#s12': oefen('het onderdeel "vloeistoffen"')},
 'warmte': {
  'warmte-gassen.html#w4': ('B', ['Kies een blokje en een hoeveelheid water.', 'Voorspel: ligt de eindtemperatuur dichter bij die van het blokje of bij die van het water? Controleer.'],
                            'waarom de eindtemperatuur dichter bij die van het water ligt.'),
  'warmte-gassen.html#oef': oefen('het hoofdstuk "warmte"')},
 'faseovergangen': {'warmte-gassen.html#oef': oefen('het hoofdstuk "faseovergangen"')},
 'gaswetten': {'warmte-gassen.html#oef': oefen('het hoofdstuk "gassen"')},
 'lading-stroom': {'elektriciteit.html#oef': oefen('het hoofdstuk over lading en stroom')},
 'stroomkring': {
  'elektriciteit.html#e6': ('B', ['Kies een weerstand en verhoog de spanning stap voor stap. Lees telkens de stroomsterkte af.', 'Voorspel: wat gebeurt er met de stroomsterkte bij een twee keer zo grote weerstand? Controleer.'],
                            'de wet van Ohm in één zin, in je eigen woorden.'),
  'elektriciteit.html#oef': oefen('het hoofdstuk over de stroomkring')},
 'schakelingen-4nw': {'elektriciteit.html#oef': oefen('het hoofdstuk "schakelingen"')},
 'energie-behoud': {
  'energie-vermogen.html#s9c': ('B', ['Laat de skater rijden zonder wrijving. Voorspel eerst: hoe hoog komt hij aan de overkant?', 'Zet de wrijving aan. Voorspel en controleer opnieuw.'],
                                'waar de energie naartoe gaat als er wrijving is.'),
  'energie-vermogen.html#s10': oefen('een onderdeel van dit hoofdstuk')},
 'arbeid-vermogen': {'energie-vermogen.html#s10': oefen('een onderdeel over arbeid en vermogen')},
 'energie-systemen': {'energie-vermogen.html#s10': oefen('een onderdeel over systemen en energieomzettingen')},
 # ---------------- 5Wet
 'coulomb': {'krachten-op-ladingen.html': ('Z', ['Kies een oefening en werk ze stap voor stap af: eerst de analyse, dan de berekening.', 'Maak minstens 4 oefeningen, ook één met meer dan twee ladingen.'],
                                         'één fout die je maakte bij de richting of de zin van de kracht.')},
 'schakelingen': {
  'schakelingen.html#gemengd': ('B', ['Volg de stappen: eerst van binnen naar buiten tot je de substitutieweerstand hebt.', 'Daarna van buiten naar binnen: de stroom en de spanning over elke weerstand.'],
                                'de volgorde van de stappen, in je eigen woorden.'),
  'schakelingen.html#oefenen': ('Z', ['Los minstens 4 nieuwe opgaven op. Reken eerst op papier.', 'Controleer. Fout? Kijk naar de oplossing en zoek de stap waar het misging.'],
                                'de stap waar je het vaakst een fout maakt.')},
 'magnetisme': {'elektromagnetisme.html#oef': oefen('het hoofdstuk over magnetisme')},
 'lorentzkracht': {
  'elektromagnetisme.html#k3': ('B', ['Kies een proton. Voorspel met de rechterhandregel: buigt het naar boven of naar beneden? Controleer.', 'Doe hetzelfde met een elektron en een alfadeeltje.'],
                                'waarom een elektron de andere kant op buigt dan een proton.'),
  'elektromagnetisme.html#oef': oefen('het hoofdstuk over de lorentzkracht')},
 'inductie': {
  'elektromagnetisme.html#i1': ('B', ['Voorspel eerst: wat gebeurt er met de spanning als je de magneet stil houdt? En als je hem snel beweegt?', 'Controleer in de tool. Draai daarna de magneet om (Z-pool naar de spoel).'],
                                'wanneer er een inductiespanning is en wanneer niet.'),
  'elektromagnetisme.html#i5': ('B', ['Laat de generator traag draaien. Kijk naar de stand van de winding als de spanning het grootst is.', 'Verhoog het toerental. Voorspel eerst wat er met de spanning gebeurt.'],
                                'in welke stand de spanning het grootst is, en waarom.'),
  'elektromagnetisme.html#oef': oefen('het hoofdstuk over inductie')},
 'atoommodel': {'kernfysica.html#oef': oefen('het hoofdstuk over het atoommodel')},
 'kernverval': {
  'kernfysica.html#v5': ('B', ['Start met 400 kernen. Noteer na elke halveringstijd hoeveel kernen er over zijn.', 'Voorspel eerst: hoeveel blijven er na 3 halveringstijden? Controleer.'],
                         'waarom het nooit precies de helft is.'),
  'kernfysica.html#oef': oefen('het hoofdstuk over kernverval')},
 'radioactiviteit': {'kernfysica.html#oef': oefen('het hoofdstuk over radioactiviteit')},
}

# ---------------- aanvulling: 3ASO fysica, enkele 3NW/5Wet-pagina's, chemie en biologie 3ASO
D.update({
 'krachten-3aso': {
  'krachten-beweging-3aso.html#s0b': ('Z', ['Teken 4 krachten op schaal. Controleer telkens.', 'Lees daarna 4 krachten af: noteer richting, zin en grootte.'],
                                       'de schaal van één opgave en hoeveel hokjes de pijl moest zijn.'),
  'krachten-beweging-3aso.html#s3': ('B', ['Kijk eerst samen naar de slee: twee krachten in tegengestelde zin.', 'Voorspel bij elke instelling: gaat de slee sneller, trager of blijft hij gelijk?', 'Controleer in de tool.'],
                                      'één situatie waarin je voorspelling fout was, en waarom.'),
  'krachten-3aso.html#oef': oefen('een onderwerp van dit thema (zwaartekracht, gewicht of veerkracht)')},
 'snelheid-3aso': {
  'snelheid-3aso.html#s3': ('B', ['Kies een snelheid en een beginpositie.', 'Voorspel eerst: waar staat het voorwerp na 10 s? Schrijf het op.', 'Controleer met de grafiek in de tool. Doe het opnieuw met een grotere snelheid.'],
                            'hoe de grafiek verandert als de snelheid groter wordt.'),
  'snelheid-3aso.html': oefen('een onderwerp van dit hoofdstuk')},
 'lichtbreking': {
  'optica.html#s5': ('B', ['Kies een invalshoek van 30°.', 'Voorspel: breekt de straal naar de normaal toe of ervan weg? Schrijf het op.', 'Controleer in de tool. Doe hetzelfde van dicht naar ijl.'],
                     'de regel: van ijl naar dicht breekt de straal …')},
 'zien-door-licht': {
  'optica.html#z3': ('B', ['Zet de lamp dichter bij het voorwerp.', 'Voorspel eerst: wordt de schaduw groter of kleiner? Schrijf het op.', 'Controleer in de tool.'],
                     'wat er met de schaduw gebeurt als de lamp dichterbij komt.')},
 'elektrisch-veld': {
  'elektrisch-veld.html#oefen3': oefen('rekenen en redeneren met het elektrisch veld')},
 'ladingen': {
  'ladingen.html#l5': ('B', ['Breng een geladen staaf dicht bij de bol, zonder te raken.', 'Voorspel eerst: welke kant van de bol wordt positief, welke negatief?', 'Controleer in de tool.'],
                       'hoe de ladingen in de bol verschuiven, en waarom.')},
 # chemie 3ASO
 'chemie-wetenschap': {'chemie-stoffen.html#les12': ('Z', ['Oefen met de gevarensymbolen en het etiket.', 'Maak minstens 8 vragen.'], 'één symbool dat je nog verwarde, en wat het betekent.')},
 'chemie-mengsels': {'chemie-mengsels.html#les22': ('Z', ['Oefen de soorten mengsels.', 'Maak minstens 8 vragen.'], 'het verschil tussen een suspensie en een emulsie, met een voorbeeld.')},
 'chemie-scheidingstechnieken': {'chemie-scheidingstechnieken.html#lesov': ('Z', ['Oefen het overzicht en de voorbeelden.', 'Zeg bij elke techniek op welke stofeigenschap ze steunt.'], 'twee technieken die je verwarde, en hoe je ze nu uit elkaar houdt.')},
 'chemie-atomen-elementen': {'chemie-atoommodellen.html#les12': ('Z', ['Leer de symbolen met de tegels.', 'Doe de reeks tot je alles juist hebt.'], 'drie symbolen die je moeilijk vond.')},
 'chemie-atoombouw': {'chemie-atoombouw.html#les22': ('Z', ['Bouw het atoom uit de notatie.', 'Maak minstens 6 atomen.'], 'hoe je het aantal neutronen berekent.')},
 'chemie-pse': {'chemie-pse.html#lesB': ('Z', ['Klik op 6 elementen van verschillende groepen.', 'Zeg telkens eerst zelf: groep, periode, metaal of niet-metaal. Controleer dan.'], 'het verband tussen de groep en het aantal valentie-elektronen.')},
 'chemie-ionvorming': {'chemie-ionvorming.html#lesA': ('Z', ['Bouw 6 ionen.', 'Voorspel eerst: geeft het atoom elektronen af of neemt het er op?'], 'de lading van een ion van groep IIa en van groep VIIa.')},
 'chemie-samenstelling': {'chemie-samenstelling.html#lesB': ('Z', ['Lees 6 formules met de formulelezer.', 'Zeg eerst zelf hoeveel atomen van elke soort er zijn.'], 'het verschil tussen een index en een coëfficiënt.')},
 'chemie-bindingen': {'chemie-samenstelling.html#lesC': ('B', ['Bekijk eerst samen de ionbinding.', 'Voorspel bij NaCl, H₂O en Cu: ionbinding, atoombinding of metaalbinding?', 'Controleer in de tool.'], 'hoe je aan de soorten atomen ziet welke binding het is.')},
 'chemie-reactiewetten': {'chemie-reactie.html#lesB': ('Z', ['Balanceer 6 reacties in de tool.', 'Tel na elke coëfficiënt opnieuw de atomen.'], 'één reactie die eerst niet lukte: wat deed je fout?')},
 'chemie-energie': {'chemie-reactie.html#lesC': ('Z', ['Lees 6 energiediagrammen.', 'Zeg telkens: exo- of endo-energetisch, en waarom.'], 'hoe je in een diagram ziet of energie vrijkomt.')},
 # biologie 3ASO
 'waterhuishouding-planten': {'biologie-prikkels.html#p2': ('Z', ['Duid de delen van het blad aan.', 'Doe het opnieuw tot alles juist is.'], 'de functie van dekweefsel en van vulweefsel.')},
 'homeostase': {'biologie-prikkels.html#f1': ('Z', ['Oefen: intern of extern milieu?', 'Maak minstens 8 vragen.'], 'één voorbeeld van een prikkel uit het interne milieu.')},
 'receptoren': {'biologie-prikkels.html#r2': ('B', ['Kies een prikkel en maak ze stap voor stap sterker.', 'Voorspel eerst: vanaf welke sterkte reageert de receptor?', 'Controleer in de tool.'], 'wat de prikkeldrempel is, in je eigen woorden.')},
 'oog': {'biologie-prikkels.html#r4': ('Z', ['Volg de weg van het licht stap voor stap.', 'Zeg bij elke stap eerst zelf welk deel volgt.'], 'de weg van het licht, van hoornvlies tot netvlies.')},
 'receptoren-organismen': {'biologie-prikkels.html#r8': ('Z', ['Bekijk de receptoren bij dieren en planten.', 'Kies twee dieren en één plant.'], 'welke prikkel elk organisme opvangt.')},
 'reageren': {'biologie-prikkels.html#e1': ('Z', ['Vul het schema in voor 4 situaties.', 'Prikkel → receptor → verwerking → effector → effect.'], 'één situatie in het schema, volledig ingevuld.')},
 'spieren': {'biologie-prikkels.html#e4': ('B', ['Kijk samen naar het buigen van de arm.', 'Voorspel: welke spier trekt samen, welke ontspant?', 'Controleer in de tool. Doe hetzelfde bij het strekken.'], 'wat antagonistische spieren zijn.')},
 'klieren': {'biologie-klieren.html#lesB': ('Z', ['Oefen met de exocriene klieren.', 'Maak minstens 8 vragen.'], 'het verschil tussen een exocriene en een endocriene klier.')},
 'zenuwstelsel': {'biologie-zenuwstelsel.html#lesB': ('B', ['Stuur samen een impuls door een neuron.', 'Voorspel: in welke richting loopt de impuls?', 'Bekijk daarna de synaps stap voor stap.'], 'wat er gebeurt in de synaptische spleet.')},
 'coordinatie': {'biologie-zenuwstelsel.html#lesD': ('B', ['Laat de bloedsuikerspiegel stijgen.', 'Voorspel: welk hormoon komt vrij, en wat doet het?', 'Controleer in de tool. Doe hetzelfde bij een daling.'], 'de rol van insuline en glucagon.')},
})

STIJL = ('<style id="zelfst-stijl">.zelfst{border:2px solid #0f766e;border-radius:10px;padding:10px 14px;margin:10px 0;background:#f0fdfa}'
         '.zelfst.begeleid{border-color:#4338ca;background:#eef2ff}.zelfst .kop{font-weight:700;margin-bottom:4px}'
         '.zelfst .uitleg{font-size:.9em;color:#475569;margin:0 0 6px}.zelfst ol{margin:4px 0 6px 20px;padding:0}.zelfst .noteer{margin:4px 0 0}</style>')

def vak(niveau, stappen, noteer):
    z = niveau == 'Z'
    kop = '🧭 Zelfstandig met de tool' if z else '🧭 Met de tool, begeleid'
    uitleg = ('Je werkt alleen. Lukt het niet? Kijk eerst terug in je cursus, vraag het dan aan je buur.' if z else
              'Je leerkracht toont eerst kort hoe het werkt. Daarna werk je zelf. Voorspel altijd eerst, en kijk dan pas in de tool.')
    return (f'<!--zelfst--><div class="zelfst{"" if z else " begeleid"}"><div class="kop">{kop}</div><p class="uitleg">{uitleg}</p>'
            f'<ol>{"".join(f"<li>{html.escape(s, quote=False)}</li>" for s in stappen)}</ol><p class="noteer">✍ Noteer: {html.escape(noteer, quote=False)}</p></div><!--/zelfst-->')

totaal = 0
for pagina, plekken in D.items():
    pad = os.path.join(ROOT, f'cursus-{pagina}.html')
    s = open(pad, encoding='utf-8').read()
    s = re.sub(r'<!--zelfst-->.*?<!--/zelfst-->', '', s, flags=re.S)
    s = s.replace(STIJL, '')
    for href, (niveau, stappen, noteer) in plekken.items():
        m = re.search(r'<a class="toolknop" href="' + re.escape(href) + r'"[^>]*>.*?</a>', s, re.S)
        if not m:
            print('niet gevonden:', pagina, href); continue
        s = s[:m.end()] + vak(niveau, stappen, noteer) + s[m.end():]; totaal += 1
    s = s.replace('</head>', STIJL + '</head>', 1)
    open(pad, 'w', encoding='utf-8').write(s)
print('zelfstandig-vakken:', totaal)
