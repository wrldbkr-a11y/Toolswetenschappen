"""Verklaren met een ketting — uitbreiding naar fysica 3NW (2de en 3de trimester) en 3ASO (fysica, biologie, chemie).

Per thema één verklaarpatroon (Ken dit + uitgewerkt voorbeeld als ketting), daarna kort oefenen:
ordenen (met één strook die er niet bij hoort + "Waarom komt … vóór …?"), welke schakel ontbreekt?,
in 3NW ook zelf bouwen als uitdaging; wisbordvraag; Terug naar de cartoon met één open schakel.
3ASO: lichte versie (geen zelf bouwen). Zie CLAUDE.md §11. Idempotent (markeringen). Gebruikt de stijl
(<style id="ketting">) en de helpers van ketting.py. Draai na ketting.py; daarna _bron/lettertype.py.
"""
import re
R = '/home/claude/toolswetenschappen/'
LEEG = '…………………………………………………………………………'
CSS = open(R + '_bron/kijk/ketting.py', encoding='utf-8').read().split("CSS = '''")[1].split("'''")[0]

def ketting(items):
    return '<ol class="ketting">' + ''.join(f'<li{" class=\"leeg\"" if t.startswith("…") else ""}>{t}</li>' for t in items) + '</ol>'

def ken(titel, items, voorbeeld_titel, voorbeeld_vraag, vb_items, zinnen, let_op):
    return (f'<!--ketting2-ken--><div class="kader"><div class="kop">Ken dit · {titel}</div>'
            '<p>Een verklaring is een <b>ketting</b>: van wat de vraag geeft (<b>van</b>) tot wat je moet verklaren (<b>tot</b>). '
            'Elke schakel is één stap. Tussen twee schakels staat <b>daardoor</b>.</p>' + ketting(items) +
            '<p><b>Controleer:</b> kan je tussen twee schakels nog “waarom?” vragen? Dan ontbreekt er een schakel.</p></div>'
            f'<p><b>Uitgewerkt voorbeeld · {voorbeeld_titel}</b> {voorbeeld_vraag}</p>' + ketting(vb_items) +
            f'<p><i>In zinnen:</i> {zinnen}</p><p><i>{let_op}</i></p>')

def oef(nr, titel, tekst, stappen, besluit):
    red = ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen)
    return (f'<div class="oef" data-vrij="opl_k2{nr.lower()}">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n'
            f'  <div class="tekst">{tekst}</div>\n  <div class="onder" style="margin-top:8px"></div>\n'
            f'  <div class="redenering"><ol>{red}</ol><div class="besluit">{besluit}</div></div>\n</div>')

def ordenen(nr, vraag, stroken, volgorde, schrap, waarom_vraag, waarom_antw, besluit):
    t = (f'{vraag} De schakels staan door elkaar. Eén schakel hoort er niet bij. Zet de letters in de juiste volgorde en schrap de schakel die er niet bij hoort.'
         '<ol class="deelvragen" type="a">' + ''.join(f'<li>{x}</li>' for x in stroken) + '</ol>'
         '<p>Volgorde: ……… → ……… → ……… → ……… → ………      Schrap: ………</p>'
         f'<p>{waarom_vraag}</p><p class="papier">.................................................................................................................................................</p>')
    return oef(nr, 'Ketting: in de juiste volgorde', t, [('volgorde', volgorde), ('schrap', schrap), ('waarom', waarom_antw)], besluit)

def ontbreekt(nr, vraag, items, antw, besluit):
    return oef(nr, 'Ketting: welke schakel ontbreekt?', f'{vraag} Er ontbreekt één schakel. Schrijf ze op de lege plaats.' + ketting(items), [('ontbreekt', antw)], besluit)

def zelf(nr, vraag, van, tot, n, stappen, besluit):
    t = (f'{vraag} Vul de ketting aan. Schrijf ze daarna in zinnen met <i>daardoor</i>, <i>dus</i> of <i>omdat</i>.'
         + ketting([f'<b>Van:</b> {van}'] + [LEEG] * n + [f'<b>Tot:</b> {tot}'])
         + '<p class="papier">.................................................................................................................................................</p>' * 3)
    return oef(nr, 'Ketting: bouw ze zelf', t, stappen, besluit)

def terug(van, a, b_open, c, tot, open_pos=2):
    m = [a, c]; m.insert(open_pos - 1, LEEG)
    return ketting([f'<b>Van:</b> {van}'] + [x for x in m if x] + [f'<b>Tot:</b> {tot}'])

# ---------------------------------------------------------------- inhoud
KR_PATROON = ['<b>Van:</b> hoe beweegt het voorwerp eerst? In rust, of met welke snelheid en zin?',
              'Welke krachten werken er op het voorwerp?',
              'De resulterende kracht: is ze nul? Zo niet: wijst ze in de zin van de beweging of ertegen?',
              'Gevolg: resulterende kracht nul: de snelheid blijft (traagheid). In de zin van de beweging: sneller. Tegen de beweging in: trager.',
              '<b>Tot:</b> wat je ziet.']
PAGINAS = {
 'cursus-krachten-beweging': dict(
   deel='deel6', oefsectie='oefeningen', terugsectie='cartoonterug_d5',
   ken=ken('Verklaren met kracht en beweging', KR_PATROON, 'Waarom stopt een fietser die niet meer trapt?',
           'Een fietser rijdt op een vlakke weg en stopt met trappen. Na een tijd staat hij stil.',
           ['<b>Van:</b> de fietser rijdt en stopt met trappen. <i>Dat staat in de vraag.</i>',
            'Er werkt geen trapkracht meer. De weg en de lucht oefenen een wrijvingskracht uit, tegen de beweging in. <i>Zwaartekracht en normaalkracht heffen elkaar op.</i>',
            'De resulterende kracht wijst naar achter, tegen de beweging in.',
            'Daardoor wordt de fiets trager. <i>Waarom? Een resulterende kracht tegen de beweging in vertraagt.</i>',
            '<b>Tot:</b> de fietser staat stil.'],
           'De fietser stopt met trappen, maar de wrijving van de weg en de lucht werkt tegen de beweging in. Daardoor wijst de resulterende kracht naar achter. Dus wordt de fiets trager, tot hij stilstaat.',
           'Alleen “door de wrijving” is geen volledige uitleg: je kan nog vragen wat de wrijving met de snelheid doet.'),
   wisbord=('Welke schakel ontbreekt? Geen kracht meer naar voor → wrijving tegen de beweging in → … → de bal stopt.',
            '→ de resulterende kracht wijst naar achter: de bal wordt trager', '(fout: “de kracht van de trap is op”)'),
   oefs=[ordenen('K1', 'Een parachutist springt uit een vliegtuig. Waarom valt hij eerst steeds sneller?',
                 ['Hij valt steeds sneller.', 'De luchtweerstand is in het begin nog klein.', 'Op de parachutist werken de zwaartekracht en de luchtweerstand.',
                  'De resulterende kracht wijst naar beneden, in de zin van de beweging.', 'De zwaartekracht wordt groter naarmate hij sneller valt.',
                  'Hij springt uit het vliegtuig en begint te vallen.'],
                 'f → c → b → d → a', 'e: de zwaartekracht blijft even groot; de luchtweerstand verandert.',
                 'Waarom komt b vóór d?', 'Pas als je weet dat de luchtweerstand kleiner is dan de zwaartekracht, weet je dat de resulterende kracht naar beneden wijst.',
                 'Krachten → resulterende kracht → gevolg voor de snelheid: hetzelfde patroon als bij de fietser.'),
         ontbreekt('K2', 'Je staat in de tram en houdt je niet vast. De tram remt plots en je valt naar voren.',
                   ['<b>Van:</b> je rijdt mee met de tram, even snel als de tram.', 'De tram remt: de remkracht werkt op de tram, niet op jou.',
                    'Op jou werkt (bijna) geen kracht naar achter: de resulterende kracht op jou is nul.', LEEG,
                    '<b>Tot:</b> je valt naar voren tegenover de tram.'],
                   'Door je traagheid behoud je je snelheid: je gaat even snel verder, terwijl de tram trager gaat.',
                   'Niemand duwt je naar voren: traagheid is geen kracht.')],
   uitdaging=zelf('K3', 'Een auto rijdt met een constante snelheid van 120 km/h op de autosnelweg. De motor blijft de hele tijd werken. Toch gaat de auto niet steeds sneller.',
                  'de motor zorgt voor een kracht naar voor.', 'de auto rijdt met een constante snelheid.', 3,
                  [('2', 'De luchtweerstand en de wrijving werken naar achter, en zijn bij 120 km/h even groot als de kracht naar voor.'),
                   ('3', 'Daardoor is de resulterende kracht nul.'), ('4', 'Door zijn traagheid behoudt de auto zijn snelheid: hij wordt niet sneller en niet trager.')],
                  'Een kracht is niet nodig om te blijven bewegen, wel om de snelheid te veranderen.'),
   terug=('Wie heeft gelijk?', terug('na de trap rolt de bal verder.', 'Er werkt geen kracht meer naar voor. Door zijn traagheid wil de bal even snel verder rollen.',
                                     None, 'Het gras en de lucht oefenen een wrijvingskracht uit, tegen de beweging in.', 'de bal stopt.', open_pos=3))),
 'cursus-zwaartekracht-wrijving-veer': dict(
   deel='deel6', oefsectie='oefeningen', terugsectie='cartoonterug_d6',
   ken=('<!--ketting2-ken--><p class="kijk-v"><b>Verklaren met de ketting.</b> Ook bij wrijving gebruik je de ketting van kracht en beweging: '
        'eerst de beweging, dan de krachten, dan de resulterende kracht, dan het gevolg voor de snelheid.</p>'),
   wisbord=('Welke schakel ontbreekt? De kast staat stil → je duwt harder dan de maximale statische wrijvingskracht → … → de kast schuift.',
            '→ de resulterende kracht is niet meer nul', '(fout: “de wrijving verdwijnt”)'),
   oefs=[ontbreekt('K1', 'Een auto zonder ABS remt hard en de wielen blokkeren. De remweg wordt langer.',
                   ['<b>Van:</b> de auto remt hard, de wielen blokkeren.', 'De banden glijden over de weg: er werkt een dynamische wrijvingskracht.', LEEG,
                    'Daardoor oefent de weg een kleinere remkracht uit op de auto.', '<b>Tot:</b> de remweg wordt langer.'],
                   'De dynamische wrijvingskracht is kleiner dan de maximale statische wrijvingskracht.',
                   'ABS laat de wielen net blijven draaien: dan werkt de (grotere) statische wrijvingskracht.')],
   uitdaging=zelf('K2', 'Een auto rijdt door een dikke laag water op de weg. De bestuurder draait aan het stuur, maar de auto rijdt rechtdoor (aquaplaning).',
                  'er komt een laag water tussen de banden en de weg.', 'de auto rijdt rechtdoor, ook al draait de bestuurder aan het stuur.', 3,
                  [('2', 'De banden raken de weg bijna niet meer.'), ('3', 'Daardoor wordt de wrijvingskracht van de weg op de banden heel klein: er is geen kracht om van richting te veranderen.'),
                   ('4', 'Door zijn traagheid behoudt de auto zijn bewegingstoestand.')],
                  'Zonder wrijvingskracht geen bocht: om van richting te veranderen, is een kracht nodig.'),
   terug=('Wie heeft gelijk?', terug('de kast staat stil en je begint te duwen.', 'Zolang ze stilstaat, is de statische wrijvingskracht even groot als je duwkracht: de resulterende kracht is nul.',
                                     None, 'Je duwt harder dan de maximale statische wrijvingskracht: de kast komt in beweging.', 'je hoeft minder hard te duwen om de kast te laten schuiven.', open_pos=3))),
 'cursus-krachtmoment': dict(
   deel='deel2', oefsectie='oefeningen', terugsectie='cartoonterug_d1',
   ken=ken('Verklaren met draaien', ['<b>Van:</b> rond welk punt kan het voorwerp draaien? Dat is de draaias.',
            'Welke krachten werken er, en hoe groot is hun arm?', 'Moment = kracht · arm. Draait elk moment linksom of rechtsom?',
            'Vergelijk: zijn de momenten linksom en rechtsom even groot?', '<b>Tot:</b> evenwicht, of het voorwerp draait in de zin van het grootste moment.'],
           'Welke kant van de wip gaat naar beneden?',
           'Op een wip oefent kind A een kracht van 300 N uit, op 2,0 m van het steunpunt. Kind B oefent aan de andere kant een kracht van 400 N uit, op 1,0 m.',
           ['<b>Van:</b> de wip draait rond het steunpunt.', 'Kind A: 300 N met een arm van 2,0 m. Kind B: 400 N met een arm van 1,0 m.',
            'Moment A = 300 N · 2,0 m = 600 N·m (linksom). Moment B = 400 N · 1,0 m = 400 N·m (rechtsom).',
            'Het moment linksom is groter. <i>Waarom telt dat? Het grootste moment bepaalt de draaizin.</i>',
            '<b>Tot:</b> de wip draait linksom: de kant van kind A gaat naar beneden.'],
           'De wip draait rond het steunpunt. Kind A oefent een kleinere kracht uit, maar met een grotere arm. Daardoor is het moment van A groter dan dat van B. Dus draait de wip naar de kant van A.',
           'Alleen “het zwaarste kind wint” klopt niet: de arm telt mee.'),
   wisbord=('Welke schakel ontbreekt? Klink ver van de scharnieren → … → je hebt weinig kracht nodig.',
            '→ grote arm: hetzelfde moment met een kleinere kracht', '(fout: “de deur is daar lichter”)'),
   oefs=[ordenen('K1', 'Waarom draai je een vastzittende moer makkelijker los met een lange sleutel?',
                 ['Je hebt minder kracht nodig om de moer los te draaien.', 'De moer draait rond haar middelpunt: dat is de draaias.',
                  'Met een lange sleutel is de arm van je kracht groter.', 'Een lange sleutel is zwaarder, dus helpt hij zelf mee.',
                  'Moment = kracht · arm: voor hetzelfde moment volstaat een kleinere kracht.'],
                 'b → c → e → a', 'd: het gewicht van de sleutel doet er hier niet toe; de arm wel.',
                 'Waarom komt c vóór e?', 'Je moet eerst weten dat de arm groter is, voor je kan besluiten dat een kleinere kracht volstaat.',
                 'Draaias → arm → moment → gevolg.'),
         ontbreekt('K2', 'De last aan een bouwkraan schuift verder van de toren weg. Het tegengewicht blijft op zijn plaats. De kraan dreigt te kantelen.',
                   ['<b>Van:</b> de last schuift verder van de toren weg.', 'De kracht van de last op de kraan blijft even groot.', LEEG,
                    'Daardoor wordt het moment van de last groter dan het moment van het tegengewicht.', '<b>Tot:</b> de kraan dreigt te kantelen naar de kant van de last.'],
                   'De krachtarm van de last wordt groter.',
                   'Het moment hangt af van de kracht én van de arm. Hier verandert alleen de arm.')],
   uitdaging=zelf('K3', 'Met een koevoet (een lange ijzeren staaf) til je een zware steen op met een kleine kracht.',
                  'je oefent een kracht uit op het lange uiteinde van de koevoet; die draait rond een steunpunt vlak bij de steen.', 'je tilt de zware steen op met een kleine kracht.', 3,
                  [('2', 'Jouw kracht heeft een grote arm, de kracht van de steen een kleine arm.'), ('3', 'Moment = kracht · arm: met een kleine kracht maak je toch een groot moment.'),
                   ('4', 'Is jouw moment groter dan het moment van de steen, dan draait de koevoet en gaat de steen omhoog.')],
                  'Een hefboom ruilt kracht voor arm.'),
   terug=('Wie heeft gelijk?', terug('de deur draait rond de scharnieren: dat is de draaias.', 'Je oefent een kracht uit op de klink.',
                                     None, 'Het moment is kracht maal arm.', 'de klink zit ver van de scharnieren.', open_pos=3))),
 'cursus-krachten-3aso': dict(
   deel='deel6', oefsectie='oefeningen_d6', terugsectie='cartoonterug_d4', licht=True,
   ken=ken('Verklaren met kracht en beweging', ['<b>Van:</b> hoe beweegt het voorwerp eerst? In rust, of met welke snelheid?',
            'De resulterende kracht (gegeven): is ze nul? Zo niet: wijst ze in de zin van de beweging of ertegen?',
            'Gevolg: resulterende kracht nul: de snelheid blijft (traagheid). In de zin van de beweging: sneller. Tegen de beweging in: trager.',
            '<b>Tot:</b> wat je ziet.'],
           'Waarom stopt een fietser die niet meer trapt?', 'Een fietser stopt met trappen. Na een tijd staat hij stil.',
           ['<b>Van:</b> de fietser rijdt en stopt met trappen.', 'De resulterende kracht op de fiets wijst naar achter, tegen de beweging in. <i>Dat komt door de wrijving.</i>',
            'Daardoor wordt de fiets trager. <i>Waarom? Een resulterende kracht tegen de beweging in vertraagt.</i>', '<b>Tot:</b> de fietser staat stil.'],
           'De fietser stopt met trappen. De resulterende kracht wijst naar achter, tegen de beweging in. Daardoor wordt de fiets trager, tot hij stilstaat.',
           'De 4 stappen van traagheid (vóór, verandering, traagheid, gevolg) zijn ook een ketting.'),
   wisbord=('Welke schakel ontbreekt? De bal rolt → de resulterende kracht wijst naar achter → … → de bal stopt.',
            '→ tegen de beweging in: de bal wordt trager', '(fout: “de kracht is op”)'),
   oefs=[ordenen('K1', 'Een skateboarder stopt met afduwen. Waarom rolt hij nog een eind verder?',
                 ['Hij rolt nog een eind verder.', 'De skateboarder rolt en stopt met afduwen.', 'Door zijn traagheid wil hij zijn snelheid behouden.',
                  'Er werkt geen kracht meer naar voor, dus hij stopt meteen.', 'De resulterende kracht is klein: zijn snelheid verandert maar langzaam.'],
                 'b → c → e → a', 'd: om te blijven bewegen is geen kracht nodig.',
                 'Waarom komt c vóór e?', 'Eerst weet je dat hij zijn snelheid wil behouden; daarna kijk je hoeveel de kleine resulterende kracht die snelheid verandert.',
                 'Traagheid: zonder (grote) resulterende kracht blijft de snelheid (bijna) gelijk.'),
         ontbreekt('K2', 'Een auto trekt op aan een verkeerslicht.',
                   ['<b>Van:</b> de auto staat stil aan het verkeerslicht.', 'De resulterende kracht op de auto wijst naar voor, in de zin van de beweging.', LEEG,
                    '<b>Tot:</b> de auto rijdt steeds sneller weg.'],
                   'Daardoor wordt de snelheid van de auto groter.', 'Resulterende kracht in de zin van de beweging: sneller.')],
   terug=('Wie heeft gelijk?', ketting(['<b>Van:</b> je rijdt mee met de tram, even snel als de tram.', 'De tram remt.', LEEG,
                                        '<b>Tot:</b> je valt naar voren tegenover de tram.']))),
 'cursus-homeostase': dict(
   deel='deel3', oefsectie='oefeningen', terugsectie='cartoonterug_d1', licht=True,
   ken=ken('Verklaren met bijsturen (negatieve feedback)', ['<b>Van:</b> een waarde in je lichaam wijkt af van de normale waarde.',
            'Receptoren merken de verandering.', 'Een regelcentrum (bv. de hersenen bij de lichaamstemperatuur, de alvleesklier bij de bloedsuiker) vergelijkt met de normale waarde en stuurt een signaal.',
            'Effectoren (spieren of klieren) reageren.', '<b>Tot:</b> de waarde gaat terug naar de normale waarde.'],
           'Waarom zweet je als je sport?', 'Tijdens het sporten word je warm en begin je te zweten.',
           ['<b>Van:</b> door het sporten stijgt je lichaamstemperatuur boven 37 °C.', 'Receptoren in je huid en je hersenen merken de stijging.',
            'Je hersenen sturen een signaal naar je zweetklieren.', 'Je zweetklieren maken zweet. Het zweet verdampt en neemt warmte mee. <i>Waarom koelt dat af? Verdampen vraagt warmte.</i>',
            '<b>Tot:</b> je temperatuur daalt terug naar 37 °C.'],
           'Door het sporten stijgt je temperatuur. Receptoren merken dat. Daardoor sturen je hersenen een signaal naar je zweetklieren. Je zweet, en omdat het zweet verdampt, daalt je temperatuur terug naar 37 °C.',
           'Alleen “omdat het warm is” is geen volledige uitleg: je kan nog vragen hoe je lichaam dat merkt en wat het doet.'),
   wisbord=('Welke schakel ontbreekt? Je temperatuur daalt → receptoren merken het → … → je spieren rillen.',
            '→ je hersenen sturen een signaal naar je spieren', '(fout: “je spieren voelen de kou”)'),
   oefs=[ordenen('K1', 'Waarom blijft de hoeveelheid suiker in je bloed ongeveer gelijk, ook na een maaltijd?',
                 ['De alvleesklier maakt insuline.', 'Na de maaltijd stijgt de hoeveelheid suiker in je bloed.', 'De hoeveelheid suiker in je bloed daalt terug naar de normale waarde.',
                  'Insuline zorgt ervoor dat de lever en de spieren suiker opnemen.', 'Je lichaam breekt alle suiker af, want suiker in je bloed is slecht.',
                  'Cellen in de alvleesklier merken dat er te veel suiker in je bloed is.'],
                 'b → f → a → d → c', 'e: je lichaam heeft suiker nodig; het stuurt bij naar de normale waarde, het haalt niet alles weg.',
                 'Waarom komt f vóór a?', 'De alvleesklier maakt pas insuline als ze merkt dat er te veel suiker is: eerst meten, dan bijsturen.',
                 'Afwijking → meten → signaal → reactie → terug naar normaal: negatieve feedback.'),
         ontbreekt('K2', 'Het vriest. Je begint te rillen.',
                   ['<b>Van:</b> je lichaamstemperatuur daalt een beetje.', 'Receptoren merken de daling.', LEEG,
                    'Je spieren trekken snel samen: je rilt, en dat maakt warmte.', '<b>Tot:</b> je temperatuur stijgt terug naar 37 °C.'],
                   'Je hersenen sturen een signaal naar je spieren.', 'Zonder regelcentrum geen reactie: de receptor alleen doet niets.')],
   terug=('Wie heeft gelijk?', ketting(['<b>Van:</b> het is 35 °C: je lichaamstemperatuur stijgt.', 'Receptoren merken de stijging.', LEEG,
                                        'Je zweet. Het zweet verdampt en neemt warmte mee.', '<b>Tot:</b> je temperatuur blijft rond 37 °C.']))),
 'cursus-chemie-scheidingstechnieken': dict(
   deel='deel1', oefsectie='oefeningen', terugsectie='cartoonterug_d1', licht=True,
   ken=ken('Verklaren met scheiden', ['<b>Van:</b> welk mengsel heb je, en welke stof wil je eruit halen?',
            'In welke eigenschap verschillen de stoffen? Bijvoorbeeld deeltjesgrootte, kookpunt, dichtheid of oplosbaarheid.',
            'Kies de scheidingstechniek die dat verschil gebruikt.', 'Wat gebeurt er met elke stof?', '<b>Tot:</b> de stoffen zijn gescheiden.'],
           'Hoe krijg je zout terug uit zout water?', 'Je lost zout op in water. Je wil het zout terug.',
           ['<b>Van:</b> het zout is opgelost in water: een homogeen mengsel.', 'Water verdampt bij verwarmen, zout niet. <i>Ze verschillen in kookpunt.</i>',
            'Je kiest uitdampen, in een bekerglas.', 'Het water verdampt, het zout blijft achter.', '<b>Tot:</b> je hebt het zout terug.'],
           'Het zout is opgelost in water. Water verdampt bij verwarmen, zout niet. Daardoor kan je uitdampen: het water verdampt en het zout blijft achter in het bekerglas.',
           'Filtreren werkt hier niet: de opgeloste zoutdeeltjes gaan door de filter.'),
   wisbord=('Welke schakel ontbreekt? Zand in water → … → je filtreert → het zand blijft in de filter.',
            '→ de zandkorrels zijn groter dan de gaatjes van de filter (deeltjesgrootte)', '(fout: “zand is zwaarder”)'),
   oefs=[ordenen('K1', 'Hoe scheid je een mengsel van zand en zout?',
                 ['Je filtreert: het zand blijft als residu in de filter.', 'Je hebt een mengsel van zand en zout en wil beide stoffen apart.',
                  'Je dampt het filtraat uit in een bekerglas: het zout blijft achter.', 'Je lost het mengsel op in water: het zout lost op, het zand niet.',
                  'Je filtreert: het zout blijft in de filter, want zoutkorrels zijn groot.'],
                 'b → d → a → c', 'e: opgelost zout gaat door de filter; alleen het zand blijft achter.',
                 'Waarom komt d vóór a?', 'Pas als het zout opgelost is, verschillen zand en zout in deeltjesgrootte: dan kan de filter ze scheiden.',
                 'Mengsel → verschil in eigenschap → techniek → wat gebeurt er met elke stof.'),
         ontbreekt('K2', 'In een fles zitten olie en water door elkaar. Na een tijd liggen ze in twee lagen.',
                   ['<b>Van:</b> olie en water zitten door elkaar in een fles.', 'Olie en water verschillen in dichtheid: olie heeft een kleinere dichtheid.', LEEG,
                    'Je giet de olie voorzichtig af: dat is decanteren.', '<b>Tot:</b> olie en water zijn gescheiden.'],
                   'De olie drijft boven op het water: er ontstaan twee lagen.', 'Verschil in dichtheid → lagen → decanteren.')],
   terug=('Wie heeft gelijk?', ketting(['<b>Van:</b> het zout is opgelost in water.', 'Filtreren werkt niet: de opgeloste zoutdeeltjes gaan door de filter.', LEEG,
                                        'Het water verdampt, het zout blijft achter.', '<b>Tot:</b> je hebt het zout terug.']))),
}

def sectie(s, sid):
    i = s.index(f'id="{sid}"'); i = s.rindex('<section', 0, i); j = s.index('</section>', i)
    return i, j

for pag, c in PAGINAS.items():
    p = R + pag + '.html'
    s = open(p, encoding='utf-8').read()
    if 'id="ketting"' not in s:
        s = s.replace('</head>', '<style id="ketting">' + CSS.split('<style id="ketting">', 1)[1] + '\n</head>', 1)
    # Ken dit + uitgewerkt voorbeeld, vóór de kijkvraag of de denkvragen van het deel
    i, j = sectie(s, c['deel'])
    if '<!--ketting2-ken-->' not in s[i:j]:
        k = min(x for x in (s.find('<div class="kijk"', i, j), s.find('<div class="denk"', i, j), j) if x > 0)
        s = s[:k] + c['ken'] + s[k:]
    # wisbordvraag (einde)
    i, j = sectie(s, c['deel'])
    v, a, f = c['wisbord']
    if v not in s:
        e = s.find('<h4>Einde</h4>', i, j)
        if e > 0:
            k = s.index('</ol>', e)
            s = s[:k] + f'<li><span class="wb">{v}</span> <span class="antw">{a}</span> <span class="fout">{f}</span></li>' + s[k:]
    # oefeningen: vóór de uitdagingen (of op het einde van de sectie); zelf bouwen (3NW) als laatste uitdaging
    i, j = sectie(s, c['oefsectie'])
    if '<!--ketting2-oef-->' not in s[i:j]:
        u = s.find('<h3 style="margin-top:28px">Uitdagingen</h3>', i, j)
        k = u if u > 0 else j
        s = s[:k] + '<!--ketting2-oef-->' + ''.join(c['oefs']) + s[k:]
    if c.get('uitdaging'):
        i, j = sectie(s, c['oefsectie'])
        if '<!--ketting2-uitd-->' not in s[i:j]:
            s = s[:j] + '<!--ketting2-uitd-->' + c['uitdaging'] + s[j:]
    # VRIJGAVE
    for m in re.findall(r'data-vrij="(opl_k2[a-z0-9]+)"', s):
        if f'  {m}:' not in s:
            s = s.replace('  samenvatting: false,', f'  {m}: false,            // oplossing ketting-oefening\n  samenvatting: false,', 1)
    # Terug naar de cartoon
    i, j = sectie(s, c['terugsectie'])
    if '<!--ketting2-terug-->' not in s[i:j]:
        t = s[i:j]
        t2 = re.sub(r'Wie heeft gelijk\? Leg uit in 3 à 4 zinnen\. (Gebruik de woorden: <b>[^<]*</b>\.)</p><p><i>Zinsbegin:</i>[^<]*</p>',
                    lambda m: ('<!--ketting2-terug-->Wie heeft gelijk? <b>Vul eerst de ketting aan</b>: welke schakel ontbreekt? Schrijf ze daarna in 3 à 4 zinnen. '
                               + m.group(1) + '</p>' + c['terug'][1] + '<p><i>Zinsbegin:</i> … heeft gelijk, want … · <i>Verbindingswoorden:</i> daardoor · dus · omdat</p>'), t, count=1)
        s = s[:i] + t2 + s[j:]
    open(p, 'w', encoding='utf-8').write(s)
    print(pag, s.count('class="ketting"'), 'kettingen')

# lichtbreking: ook daar een waarom-vraag bij het ordenen
p = R + 'cursus-lichtbreking.html'; s = open(p, encoding='utf-8').read()
a = '<p>Volgorde: ……… → ……… → ……… → ……… → ………      Schrap: ………</p>'
if 'Waarom komt e vóór f?' not in s and a in s:
    s = s.replace(a, a + '<p>Waarom komt e vóór f?</p><p class="papier">.................................................................................................................................................</p>', 1)
    s = s.replace("<li><span class=\"stap\">schrap</span> d: een spiegel weerkaatst het licht, het licht breekt niet.</li>",
                  "<li><span class=\"stap\">schrap</span> d: een spiegel weerkaatst het licht, het licht breekt niet.</li><li><span class=\"stap\">waarom</span> Het licht moet eerst weerkaatsen op de spiegel, pas dan gaat het naar je oog.</li>", 1)
    open(p, 'w', encoding='utf-8').write(s)
