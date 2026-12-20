# Cursus biologie 3de jaar · Thema 4 Coördinatie van reacties op prikkels (juni), nieuw formaat. Staat los van bio3_nieuw.py.
# Gebruik:  cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/bio3_zenuw.py
# Figuren: uit de tool biologie-zenuwstelsel.html (biofig/zenuw.json, stijlen ingebakken). Lichaam en hersenen naar Wikimedia Commons (bron in het onderschrift).
import re, sys, json
B = '/home/claude/toolswetenschappen/_bron/cursus/'
sys.path.insert(0, '/home/claude/cursus')
import bouw as BM
BM.FOOTER = 'Cursus biologie — gemaakt voor klasgebruik, bij de tools op Leerplek wetenschappen.'
g = {'__name__': 'bio4'}
exec(open(B + 'chemie_cursus.py', encoding='utf-8').read().split("maak('cursus-chemie-wetenschap.html'")[0], g)   # helpers (figuur, oef, vk ...)
exec(open(B + 'aso_veer.py', encoding='utf-8').read().split('GX, GY')[0], g)       # EDI_CSS, wisbord, edi
blok, oef, kader, tool, denk = g['blok'], g['oef'], g['kader'], g['tool'], g['denk']
edi, W, EDI_CSS = g['edi'], g['wisbord'], g['EDI_CSS']
figuur, ttabel, vk, oef_fig, tool = g['figuur'], g['ttabel'], g['vk'], g['oef_fig'], g['tool']
AANPAK_SCHEMA = 'zet de stappen in volgorde, bv. prikkel → receptor → sensorisch neuron → CZS → motorisch neuron → effector → reactie.'
AANPAK_LEES = 'de prikkel, de organen en de reactie'
exec(open(B + 'nieuw_formaat.py', encoding='utf-8').read())

ZF = json.load(open('/home/claude/toolswetenschappen/_bron/cursus/biofig/zenuw.json', encoding='utf-8'))
sys.path.insert(0, '/home/claude/toolswetenschappen/_bron/figuren')
import synaps as SYN   # eigen tekening van de synaps (zijaanzicht)
def zf(naam, breed=620, labels=True):
    s = ZF[naam]
    if not labels: s = re.sub(r'<text\b.*?</text>', '', s, flags=re.S)
    return re.sub(r'<svg\b', f'<svg style="width:100%;max-width:{breed}px;height:auto"', s, count=1)
BRON_LICHAAM = '<br><small>Tekening naar <i>Nervous system diagram</i>, Medium69 &amp; Jmarchn, CC BY-SA 4.0, Wikimedia Commons.</small>'
BRON_HERSENEN = '<br><small>Tekening naar <i>Brain human sagittal section</i>, Patrick J. Lynch &amp; C. Carl Jaffe, CC BY 2.5, Wikimedia Commons.</small>'
ZT = 'biologie-zenuwstelsel.html'
T4 = 'Biologie 3de jaar · Thema 4 Coördinatie van reacties op prikkels · Hoofdstuk '
def D(idee, vb, test, wb, letop=None): return dict(idee=idee, vb=vb, test=test, wb=wb, letop=letop)
LD = lambda doelen: '<p>Na dit hoofdstuk kan je:</p><ul class="doelen">' + ''.join(f'<li>{d}</li>' for d in doelen) + '</ul>'
SAM = lambda s: kader('Samenvatting', s)
def oefblok(inhoud, toolref=None):
    s = '''<p>Maak deze oefeningen <b>op papier</b>. Benoem- en tekenoefeningen maak je op de afgedrukte figuur. De oplossingen verschijnen hier nadat we de oefeningen in de les besproken hebben.</p>
<p><button class="knop licht" data-print="oef">🖨 Druk de oefeningen af</button></p>''' + inhoud
    return s + (tool(*toolref) if toolref else '')
OEF = lambda o, ref: oefblok(g['hernummer'](o), ref)
I = lambda: f'Werk dit hoofdstuk samen met de tool <a href="{ZT}">Coördinatie van reacties op prikkels</a>. Oefeningen maak je op papier. De oplossingen staan online, zodra ze in de les besproken zijn.'

# ================================================================== H1-H3 BOUW EN IMPULSEN
a_doelen = ['uitleggen hoe prikkels en reacties <b>gecoördineerd</b> worden door het <b>zenuwstelsel</b> en het <b>hormoonstelsel</b>;',
            'het verschil uitleggen tussen het <b>centrale</b> en het <b>perifere zenuwstelsel</b>;', 'uitleggen hoe de <b>hersenen</b> en het <b>ruggenmerg</b> beschermd worden;',
            'de grote <b>delen van de hersenen</b> benoemen en herkennen;', 'de <b>delen van het neuron</b> herkennen en benoemen;', 'de <b>soorten neuronen</b> benoemen en herkennen;',
            'uitleggen hoe de <b>elektrische impulsgeleiding</b> binnen neuronen verloopt;', 'uitleggen hoe de <b>chemische impulsoverdracht</b> tussen neuronen verloopt.']
a_vk = vk('Het schema <b>prikkel → receptor → verwerking → effector → effect</b> (thema 2 en 3).', '<b>Receptoren</b> (zintuigen) vangen prikkels op (thema 2).',
          '<b>Effectoren</b>: spieren en klieren voeren de reactie uit (thema 3).', '<b>Endocriene klieren</b> geven <b>hormonen</b> af aan het bloed (thema 3, hoofdstuk 3).',
          'De bouw van een <b>cel</b>: celmembraan, cytoplasma en celkern.')
a1 = f'''<p>Je lichaam reageert de hele tijd op prikkels. Twee stelsels zorgen ervoor dat alle organen goed samenwerken: ze <b>coördineren</b> de reacties.</p>
{figuur(zf('sys', 640), 'Het zenuwstelsel en het hormoonstelsel verwerken de prikkel en sturen de effector aan.')}
{ttabel(['', 'Zenuwstelsel', 'Hormoonstelsel'], [['hoe?', '<b>elektrische impulsen</b> via zenuwen', '<b>hormonen</b> via het bloed'],
  ['snelheid', 'snel, effect kort', 'trager, effect duurt langer'], ['voorbeeld', 'je trekt je hand meteen terug van een hete pan', 'na schrik blijft je hart nog even snel kloppen']])}
{tool(ZT + '#lesA', 'Bekijk het schema in de tool')}'''
a2 = f'''{figuur(zf('lichaam', 300), 'Het zenuwstelsel. Geel: het centrale zenuwstelsel. Blauw: de zenuwen van het perifere zenuwstelsel.' + BRON_LICHAAM)}
{kader('Centraal en perifeer zenuwstelsel', '<ul><li>Het <b>centrale zenuwstelsel (CZS)</b>: de <b>hersenen</b> en het <b>ruggenmerg</b>. Hier wordt informatie verwerkt en worden bevelen gegeven.</li><li>Het <b>perifere zenuwstelsel (PZS)</b>: alle <b>zenuwen</b>. Ze verbinden het CZS met de zintuigen, de spieren en de klieren.</li></ul>')}
{kader('Zo is het CZS beschermd', '<ul><li>De <b>schedel</b> rond de hersenen.</li><li>De <b>wervelkolom</b> rond het ruggenmerg.</li><li>De <b>hersenvliezen</b>: drie vliezen rond hersenen en ruggenmerg.</li><li>Het <b>hersenvocht</b> tussen de vliezen vangt schokken op.</li></ul>')}
<p>Daarom draag je een <b>helm</b> op de fiets of de step: de schedel alleen beschermt niet genoeg bij een harde val.</p>
{tool(ZT + '#lesA', 'Bekijk het CZS en het PZS in de tool')}'''
a3 = f'''{figuur(zf('br', 520), 'Doorsnede van de hersenen, van opzij gezien. De neus zit links.' + BRON_HERSENEN)}
{ttabel(['Deel', 'Functie'], [
  ['<b>grote hersenen</b>', 'het grootste deel: <b>denken</b>, <b>onthouden</b>, bewust <b>waarnemen</b>, bevelen voor <b>bewuste bewegingen</b>'],
  ['<b>hersenbalk</b>', 'een brede band zenuwvezels die de <b>linker- en de rechterhelft</b> van de grote hersenen verbindt'],
  ['<b>kleine hersenen</b>', '<b>evenwicht</b> en <b>vloeiende, gecoördineerde</b> bewegingen'],
  ['<b>hersenstam</b>', 'verbindt de hersenen met het ruggenmerg; regelt <b>vanzelf</b> de ademhaling, de hartslag en reflexen zoals slikken, hoesten en knipperen'],
  ['<b>ruggenmerg</b>', 'geleidt impulsen tussen hersenen en lichaam; regelt <b>reflexen</b> zoals de kniepeesreflex']])}
{tool(ZT + '#lesA', 'Klik op de delen van de hersenen in de tool')}'''
a4 = f'''<p>Het zenuwstelsel bestaat uit miljarden <b>neuronen</b> (zenuwcellen). Een <b>zenuw</b> is een bundel van uitlopers van heel veel neuronen.</p>
{figuur(zf('neu', 640), 'Een neuron.')}
{ttabel(['Deel', 'Functie'], [['<b>dendrieten</b>', 'korte, vertakte uitlopers: ze <b>ontvangen</b> impulsen'], ['<b>cellichaam</b> met <b>celkern</b>', 'het centrum van de cel'],
  ['<b>axon</b>', 'lange uitloper: geleidt de impuls <b>weg</b> van het cellichaam'], ['<b>myelineschede</b>', 'vetlaagje rond het axon: isoleert en maakt de geleiding <b>sneller</b>'],
  ['<b>eindknopjes</b>', 'geven de impuls <b>door</b> aan de volgende cel']])}
{figuur(zf('tn', 640), 'Drie soorten neuronen werken samen.')}
{ttabel(['Soort', 'Wat doet het?'], [['<b>sensorisch neuron</b> (gevoelszenuwcel)', 'brengt de impuls van een <b>receptor</b> naar het <b>CZS</b>'],
  ['<b>schakelneuron</b>', 'ligt in het <b>CZS</b>; verbindt neuronen met elkaar'], ['<b>motorisch neuron</b> (bewegingszenuwcel)', 'brengt de impuls van het <b>CZS</b> naar een <b>effector</b>: een spier of een klier']])}
{tool(ZT + '#lesB', 'Stuur een impuls door een neuron in de tool')}'''
a5 = f'''{kader('Elektrische impulsgeleiding', '<p>Binnen een neuron loopt een kleine <b>elektrische impuls</b> als een golf over het membraan: van de <b>dendrieten</b> via het <b>cellichaam</b> en het <b>axon</b> naar de <b>eindknopjes</b>. Met een myelineschede springt de impuls van opening tot opening: tot ongeveer 100 m/s.</p>')}
{figuur(zf('ov', 640), 'Twee neuronen. Tussen het eindknopje van neuron 1 en neuron 2 zit een synaps.')}
<p>Neuronen raken elkaar niet. Tussen een eindknopje en de volgende cel zit een smalle spleet: de <b>synaptische spleet</b>. Een elektrische impuls kan daar niet over.</p>
{figuur(SYN.figuur('labels', 520), 'De synaps, ingezoomd.')}
{kader('Chemische impulsoverdracht in de synaps', '<ol><li>De elektrische impuls komt aan in het <b>eindknopje</b>.</li><li><b>Blaasjes</b> laten <b>neurotransmitter</b> vrij in de synaptische spleet.</li><li>De neurotransmitter bindt op de <b>receptoren</b> van het volgende neuron.</li><li>Daar ontstaat een <b>nieuwe elektrische impuls</b>.</li></ol>')}
{tool(ZT + '#lesB', 'Bekijk de synaps stap voor stap in de tool')}
{denk('denk_1', 'Waarom gaat een impuls in een neuron maar in één richting: van dendriet naar eindknopje?', [
  ('Synaps', 'Alleen het eindknopje heeft blaasjes met neurotransmitter.'), ('Receptoren', 'Alleen het volgende neuron heeft receptoren voor de neurotransmitter.')], 'De overdracht kan alleen van eindknopje naar volgend neuron: één richting.')}'''
def opg_neuron():
    return zf('neu', 640, labels=False)
a_oef = (oef_fig('opl_1', 1, 'Benoemen: het neuron', 'Benoem de vijf delen van het neuron bij de lijnen. Teken met een pijl in welke richting de impuls loopt.', opg_neuron(),
                 [('Delen', 'dendrieten, celkern (in het cellichaam), myelineschede, axon, eindknopjes'), ('Richting', 'van de dendrieten naar de eindknopjes')],
                 'Dendrieten ontvangen, het axon geleidt, de eindknopjes geven door.', zf('neu', 640))
         + oef_fig('opl_2', 2, 'Benoemen: de hersenen', 'Vul de namen in de lege kaders in: grote hersenen, hersenbalk, hersenstam, kleine hersenen, ruggenmerg. Kleur het deel dat je evenwicht regelt.', zf('br', 460, labels=False),
                   [('Linksboven', 'grote hersenen'), ('Midden', 'hersenbalk'), ('Links onder', 'hersenstam'), ('Rechts onder', 'kleine hersenen'), ('Onderaan', 'ruggenmerg'), ('Evenwicht', 'de kleine hersenen')],
                   'Kleine hersenen = evenwicht.', zf('br', 460))
         + oef_fig('opl_3', 3, 'Benoemen: de synaps', 'Schrijf bij 1 tot 4 de juiste naam: eindknopje, synaptische spleet, receptor, volgend neuron. Schrijf daarna in vier stappen hoe de impuls wordt doorgegeven.', SYN.figuur('nummers', 460),
                   [('1', 'eindknopje'), ('2', 'synaptische spleet'), ('3', 'receptor'), ('4', 'volgend neuron'), ('Stap 1', 'een elektrische impuls komt in het eindknopje'), ('Stap 2', 'blaasjes laten neurotransmitter vrij in de synaptische spleet'), ('Stap 3', 'de neurotransmitter bindt op de receptoreiwitten'), ('Stap 4', 'in het volgende neuron ontstaat een nieuwe elektrische impuls')],
                   'In de synaps gaat de overdracht chemisch.', SYN.figuur('labels', 460))
         + oef('opl_4', 4, 'CZS of PZS?', '<ol class="deelvragen" type="a"><li>ruggenmerg</li><li>de zenuw in je arm</li><li>kleine hersenen</li><li>de zenuw van je oog naar je hersenen</li></ol>', [
             ('a', 'CZS'), ('b', 'PZS'), ('c', 'CZS'), ('d', 'PZS')], 'CZS = hersenen en ruggenmerg; PZS = alle zenuwen.')
         + oef('opl_5', 5, 'Welk neuron?', '<ol class="deelvragen" type="a"><li>Brengt de impuls van je huid naar je ruggenmerg.</li><li>Ligt in je ruggenmerg tussen twee andere neuronen.</li><li>Brengt de impuls naar je beenspier.</li></ol>', [
             ('a', 'sensorisch neuron'), ('b', 'schakelneuron'), ('c', 'motorisch neuron')], 'Sensorisch naar het CZS, motorisch van het CZS weg.')
         + oef('opl_6', 6, 'Redeneren: een val op het hoofd', 'Bij een val met de step botst Imane met haar hoofd op de grond. Welke vier dingen beschermen haar centraal zenuwstelsel? Welke bescherming kan ze zelf toevoegen?', [
             ('Lichaam', 'schedel, hersenvliezen, hersenvocht (vangt de schok op)'), ('Zelf', 'een helm dragen')], 'Schedel, hersenvliezen en hersenvocht; een helm helpt extra.'))
a_sam = '''<p>Het <b>zenuwstelsel</b> (snel, elektrische impulsen via zenuwen) en het <b>hormoonstelsel</b> (trager, hormonen via het bloed) coördineren de reacties op prikkels.</p>
<p><b>CZS</b> = hersenen + ruggenmerg; <b>PZS</b> = alle zenuwen. Bescherming: schedel, wervelkolom, hersenvliezen, hersenvocht.</p>
<p><b>Hersenen</b>: grote hersenen (denken, bewuste bewegingen), hersenbalk (verbindt de twee helften), kleine hersenen (evenwicht), hersenstam (ademhaling, hartslag, reflexen).</p>
<p><b>Neuron</b>: dendrieten → cellichaam → axon (myelineschede) → eindknopjes. Sensorisch neuron → schakelneuron → motorisch neuron.</p>
<p><b>Impulsgeleiding</b> in een neuron is elektrisch. <b>Impulsoverdracht</b> in de synaps is chemisch: neurotransmitter door de synaptische spleet naar de receptoren.</p>'''
C_a = dict(delen=[
 D('Twee stelsels zorgen dat je lichaam juist reageert: het zenuwstelsel is snel, het hormoonstelsel trager maar langer.',
   ('Een hete pan', 'Je raakt een hete pan aan. Welk stelsel reageert?',
    [('Prikkel', 'de hitte; de receptoren in je huid vangen ze op.'), ('Snel', 'je hand moet meteen weg, dus het zenuwstelsel stuurt een elektrische impuls.'), ('Reactie', 'je armspier trekt je hand terug.')]),
   [('Waarom duurt het effect van een hormoon langer dan dat van een impuls?', 'Het hormoon blijft een tijd in het bloed en werkt op de doelorganen.'),
    ('Langs welke weg gaat een hormoon?', 'Via het bloed.')],
   ([('Noem een effector.', 'een spier of een klier')], [('Welk stelsel is het snelst?', 'het zenuwstelsel'), ('Hormonen via …?', 'het bloed', 'de zenuwen')],
    [('Wat betekent coördineren?', 'ervoor zorgen dat alles goed samenwerkt')])),
 D('De hersenen en het ruggenmerg vormen het centrale zenuwstelsel. Alle zenuwen samen vormen het perifere zenuwstelsel.',
   ('Een zenuw in je been', 'Hoort de zenuw in je been bij het CZS of het PZS?',
    [('CZS', 'alleen de hersenen en het ruggenmerg.'), ('Zenuw', 'de zenuw verbindt het ruggenmerg met je beenspieren.'), ('Besluit', 'het PZS, want het is een zenuw.')]),
   [('Waarom is het hersenvocht belangrijk?', 'Het vangt schokken op en beschermt zo de hersenen.'), ('Wat doet het CZS?', 'Informatie verwerken en bevelen geven.')],
   ([('Wat beschermt je hersenen?', 'de schedel')], [('Ruggenmerg: CZS of PZS?', 'CZS', 'PZS'), ('Wat ligt rond het ruggenmerg?', 'de wervelkolom')],
    [('PZS = …', 'alle zenuwen')]),
   'Het <b>ruggenmerg</b> is geen zenuw: het hoort bij het <b>CZS</b>.'),
 D('Elk deel van de hersenen heeft een eigen taak: denken, evenwicht of de automatische functies.',
   ('Dronken fietsen', 'Wie te veel alcohol drinkt, wankelt en valt. Welk deel van de hersenen werkt dan slecht?',
    [('Symptoom', 'evenwicht en vloeiende bewegingen lukken niet.'), ('Functie', 'dat regelen de kleine hersenen.'), ('Besluit', 'alcohol verstoort de kleine hersenen.')]),
   [('Waarom is een letsel aan de hersenstam zo gevaarlijk?', 'De hersenstam regelt de ademhaling en de hartslag.'),
    ('Wat verbindt de hersenbalk?', 'De linker- en de rechterhelft van de grote hersenen.')],
   ([('Wat is het grootste deel van de hersenen?', 'de grote hersenen')], [('Evenwicht: welk deel?', 'kleine hersenen', 'grote hersenen'), ('Ademhaling: welk deel?', 'hersenstam')],
    [('Waar vertrekken bevelen voor bewuste bewegingen?', 'in de grote hersenen')]),
   'De <b>kleine hersenen</b> zijn niet ‘minder belangrijk’: ze regelen je <b>evenwicht</b>.'),
 D('Een neuron ontvangt impulsen met de dendrieten en geeft ze door via het axon en de eindknopjes. Drie soorten neuronen werken samen.',
   ('Een naald', 'Je prikt je vinger aan een naald. Volg de impuls door de neuronen.',
    [('Receptor', 'de pijnreceptor in je vinger maakt een impuls.'), ('Sensorisch neuron', 'brengt de impuls naar het CZS.'),
     ('Schakelneuron', 'in het CZS geeft het de impuls door, want het verbindt neuronen.'), ('Motorisch neuron', 'brengt het bevel naar je armspier: je trekt je hand weg.')]),
   [('Wat doet de myelineschede?', 'Ze isoleert het axon en maakt de geleiding sneller.'),
    ('Wat is het verschil tussen een sensorisch en een motorisch neuron?', 'Sensorisch: van receptor naar CZS. Motorisch: van CZS naar effector.')],
   ([('Wat is een zenuw?', 'een bundel uitlopers van veel neuronen')], [('Welk deel ontvangt impulsen?', 'de dendrieten', 'het axon'), ('Waar ligt een schakelneuron?', 'in het CZS')],
    [('Volgorde?', 'sensorisch → schakel → motorisch')]),
   'Een <b>neuron</b> is één cel. Een <b>zenuw</b> is een bundel van uitlopers van heel veel neuronen.'),
 D('Binnen een neuron gaat een impuls elektrisch. Tussen twee neuronen, in de synaps, gaat hij chemisch.',
   ('Van neuron 1 naar neuron 2', 'Hoe geraakt een impuls van het ene neuron in het volgende?',
    [('Elektrisch', 'de impuls loopt over het axon naar het eindknopje.'), ('Chemisch', 'in de synaps komen neurotransmitters vrij, want een elektrische impuls kan niet over de spleet.'),
     ('Opnieuw elektrisch', 'de neurotransmitter bindt op de receptoreiwitten; in neuron 2 start een nieuwe impuls.')]),
   [('Waarom kan een elektrische impuls niet over de synaptische spleet?', 'De neuronen raken elkaar niet; de spleet onderbreekt de elektrische geleiding.'),
    ('Waarom gaat een impuls sneller in een axon met myelineschede?', 'De impuls springt van opening tot opening.')],
   ([('Wat is een synaps?', 'de plaats waar een neuron een impuls doorgeeft aan de volgende cel')],
    [('In de synaps: elektrisch of chemisch?', 'chemisch', 'elektrisch'), ('Waar bindt de neurotransmitter?', 'op de receptoren van het volgende neuron')],
    [('Welke stof gaat door de spleet?', 'neurotransmitter')]),
   'Schrijf <b>synaptische spleet</b>. De impuls gaat er <b>chemisch</b> over, niet elektrisch.')],
 uitd=[('Uitdaging · Een penalty', 'Bilal neemt een penalty. Hij ziet de keeper naar links duiken en schiet rechts. Beschrijf de weg van de informatie: welke receptoren, welke soorten neuronen, welk deel van de hersenen, welke effector?',
        [('Receptor', 'de lichtreceptoren in zijn ogen zien de keeper.'), ('Naar het CZS', 'sensorische neuronen naar de grote hersenen.'), ('Verwerking', 'de grote hersenen beslissen: rechts schieten. Schakelneuronen geven door.'),
         ('Effector', 'motorische neuronen naar de beenspieren; de kleine hersenen zorgen voor een vloeiende beweging.')],
        'Ogen → sensorisch → grote hersenen → motorisch → beenspieren.',
        'Gebruik het schema prikkel → receptor → verwerking → effector → effect. Zet bij elke pijl het juiste neuron. Denk ook aan het evenwicht.'),
       ('Uitdaging · Een gif in de synaps', 'Sommige slangengiffen blokkeren de receptoren van de spier in de synaps. Wat gebeurt er met de impuls? Waarom kan het slachtoffer niet meer bewegen?',
        [('Normaal', 'neurotransmitter bindt op de receptoreiwitten van de spier: nieuwe impuls, de spier trekt samen.'), ('Met gif', 'de receptoren zijn bezet: de neurotransmitter kan niet binden.'), ('Gevolg', 'geen nieuwe impuls in de spier: de spier trekt niet samen.')],
        'De overdracht in de synaps stopt.', 'Volg de vier stappen van de chemische overdracht.'),
       ('Uitdaging · Myelineschede', 'Bij de ziekte MS raakt de myelineschede beschadigd. Voorspel wat er met de impulsen gebeurt en welk gevolg dat heeft voor het bewegen.',
        [('Myelineschede', 'isoleert en maakt de geleiding sneller.'), ('Beschadigd', 'de impulsen gaan trager of komen niet goed aan.'), ('Gevolg', 'bewegingen gaan trager of minder goed.')],
        'Zonder goede myelineschede gaan impulsen trager.', None)],
 begrip=[('zenuwstelsel', 'coördineert via elektrische impulsen; snel'), ('hormoonstelsel', 'coördineert via hormonen in het bloed; trager, langer'),
         ('centraal zenuwstelsel (CZS)', 'hersenen en ruggenmerg'), ('perifeer zenuwstelsel (PZS)', 'alle zenuwen'), ('hersenvliezen', 'drie vliezen rond hersenen en ruggenmerg'),
         ('hersenvocht', 'vocht tussen de vliezen; vangt schokken op'), ('grote hersenen', 'denken, onthouden, bewuste bewegingen'), ('hersenbalk', 'verbindt de twee helften van de grote hersenen'),
         ('kleine hersenen', 'evenwicht en vloeiende bewegingen'), ('hersenstam', 'ademhaling, hartslag, reflexen'), ('neuron', 'zenuwcel'), ('dendrieten', 'ontvangen impulsen'),
         ('axon', 'lange uitloper; geleidt de impuls weg van het cellichaam'), ('myelineschede', 'vetlaagje rond het axon; sneller'), ('eindknopjes', 'geven de impuls door'),
         ('sensorisch neuron', 'van receptor naar CZS'), ('schakelneuron', 'in het CZS, verbindt neuronen'), ('motorisch neuron', 'van CZS naar effector'),
         ('synaps', 'plaats van overdracht tussen neuron en volgende cel'), ('synaptische spleet', 'smalle spleet in de synaps'), ('neurotransmitter', 'stof die de impuls chemisch doorgeeft')])

# ================================================================== H4-H5 COÖRDINATIE
b_doelen = ['het verschil uitleggen tussen het <b>animale</b> en het <b>autonome zenuwstelsel</b>;',
            'uitleggen hoe de informatie gaat bij <b>reflexen</b>, via het <b>ruggenmerg</b> of de <b>hersenstam</b>;',
            'uitleggen hoe de informatie gaat bij <b>bewuste bewegingen</b>, via de <b>hersenen</b>;',
            'het verschil uitleggen tussen informatie via het <b>zenuwstelsel</b> en via het <b>hormoonstelsel</b>;',
            'uitleggen hoe de <b>alvleesklier</b> zorgt voor <b>homeostase</b> van de <b>bloedsuikerspiegel</b>;', 'de drie vormen van <b>diabetes</b> benoemen.']
b_vk = vk('Het <b>CZS</b> en het <b>PZS</b>; de delen van de <b>hersenen</b> (hoofdstuk 2).', 'Sensorisch neuron, schakelneuron en motorisch neuron (hoofdstuk 3).',
          '<b>Homeostase</b> en <b>negatieve feedback</b> (thema 1).', '<b>Endocriene klieren</b> en <b>hormonen</b> (thema 3).')
b1 = f'''{ttabel(['', 'Animaal zenuwstelsel', 'Autonoom zenuwstelsel'], [
  ['wat?', 'regelt wat je <b>bewust</b> waarneemt en doet', 'regelt de organen <b>vanzelf</b>, zonder dat je erover nadenkt'],
  ['effectoren', 'de <b>skeletspieren</b>', 'hart, darmen, klieren, bloedvaten'],
  ['wil?', 'je kan het met je <b>wil</b> sturen', 'je kan het <b>niet</b> met je wil sturen'],
  ['voorbeeld', 'je pakt je gsm', 'hartslag, ademhaling, vertering, zweten']])}
{tool(ZT + '#lesC', 'Bekijk het animale en het autonome zenuwstelsel in de tool')}'''
b2 = f'''{kader('Reflex', '<p>Een <b>reflex</b> is een snelle, automatische reactie. Je denkt er niet over na. De impuls gaat via het <b>ruggenmerg</b> of de <b>hersenstam</b>, niet via de grote hersenen. Dat bespaart tijd en beschermt je.</p>')}
{figuur(zf('rb', 660), 'De reflexboog bij een hete pan: receptor → sensorisch neuron → schakelneuron in het ruggenmerg → motorisch neuron → spier.')}
{kader('Bewuste beweging', '<p>Bij een <b>bewuste beweging</b> beslis je zelf. De impuls gaat naar de <b>grote hersenen</b>: vanuit romp en ledematen via het ruggenmerg, vanuit oog en oor rechtstreeks via een zenuw. Daar wordt de informatie verwerkt en vertrekt het bevel naar de spieren. Dat duurt langer.</p>')}
<p>Bij de hete pan trek je je hand al terug vóór je de pijn voelt. De impuls gaat pas daarna verder naar je hersenen.</p>
{tool(ZT + '#lesC', 'Volg de impuls bij een reflex en bij een bewuste beweging')}
{denk('denk_1', 'Waarom is een reflex sneller dan een bewuste beweging?', [
  ('Weg', 'Bij een reflex gaat de impuls alleen tot in het ruggenmerg (of de hersenstam).'), ('Bewust', 'Bij een bewuste beweging moet de impuls naar de grote hersenen en weer terug.')], 'De weg is korter en er is geen bewuste beslissing nodig.')}'''
b3 = f'''{ttabel(['', 'Zenuwstelsel', 'Hormoonstelsel'], [['boodschapper', 'elektrische impuls (en neurotransmitter)', 'hormoon'], ['weg', 'via zenuwen', 'via het bloed'],
  ['snelheid', 'zeer snel (milliseconden)', 'trager (seconden tot uren)'], ['duur van het effect', 'kort', 'lang'], ['bereik', 'een bepaalde spier of klier', 'alle cellen met de juiste receptor (doelorganen)']])}
{kader('Voorbeeld · Schrik', '<p>Je schrikt van een harde knal in de metro. Je zenuwstelsel laat je meteen opspringen. Tegelijk stuurt het een impuls naar de <b>bijnieren</b>. Die geven <b>adrenaline</b> af aan het bloed: je hart blijft nog een tijd sneller kloppen.</p>')}'''
b4 = f'''<p>De hoeveelheid glucose (suiker) in je bloed moet nuchter tussen <b>0,7 en 1,1 gram per liter</b> blijven (na een maaltijd even hoger). De <b>alvleesklier</b> houdt die <b>bloedsuikerspiegel</b> constant met twee hormonen: <b>homeostase</b>.</p>
{figuur(zf('bsch', 660), 'De regeling van de bloedsuikerspiegel. Het is negatieve feedback: de reactie werkt de verandering tegen.')}
{ttabel(['', 'Insuline', 'Glucagon'], [['wanneer?', 'te veel suiker, bv. na het eten', 'te weinig suiker, bv. na het sporten'],
  ['wat gebeurt er?', 'lever en spieren nemen glucose op en slaan het op als glycogeen', 'de lever zet glycogeen om in glucose en geeft dat af'], ['gevolg', 'de bloedsuikerspiegel <b>daalt</b>', 'de bloedsuikerspiegel <b>stijgt</b>']])}
{kader('Drie vormen van diabetes', '<p>Bij <b>diabetes</b> (suikerziekte) blijft de bloedsuikerspiegel te hoog.</p><ul><li><b>Type 1</b>: de alvleesklier maakt <b>geen insuline</b> meer. Insuline inspuiten of een insulinepomp.</li><li><b>Type 2</b>: de cellen reageren <b>minder goed</b> op insuline. Gezond eten en bewegen helpen.</li><li><b>Zwangerschapsdiabetes</b>: ontstaat tijdens de zwangerschap, verdwijnt meestal na de bevalling.</li></ul>')}
{tool(ZT + '#lesD', 'Laat de bloedsuikerspiegel stijgen en dalen in de tool')}'''
b_oef = (oef_fig('opl_1', 1, 'Tekenen: de reflexboog', 'Benoem de delen bij de lijnen. Teken met pijlen de weg van de impuls, van de prikkel tot de reactie. Nummer de stappen.', zf('rb', 600, labels=False),
                 [('1', 'receptoren in de huid'), ('2', 'sensorisch neuron'), ('3', 'schakelneuron in de grijze stof van het ruggenmerg'), ('4', 'motorisch neuron'), ('5', 'effector: de spier')],
                 'De impuls gaat niet via de hersenen: het is een reflex.', zf('rb', 600))
         + oef_fig('opl_2', 2, 'Tekenen: de bloedsuikerspiegel', 'Schrijf de woorden in de juiste kaders: <i>normale bloedsuikerspiegel · te veel suiker · te weinig suiker · alvleesklier maakt insuline · alvleesklier maakt glucagon · lever en spieren nemen glucose op · lever geeft glucose af · bloedsuikerspiegel daalt · bloedsuikerspiegel stijgt</i>.', zf('bsch', 600, labels=False),
                   [('Te veel suiker', 'alvleesklier maakt insuline → lever en spieren nemen glucose op → spiegel daalt'), ('Te weinig suiker', 'alvleesklier maakt glucagon → lever geeft glucose af → spiegel stijgt')],
                   'Insuline laat dalen, glucagon laat stijgen.', zf('bsch', 600))
         + oef('opl_3', 3, 'Animaal of autonoom?', '<ol class="deelvragen" type="a"><li>Je hart klopt sneller bij het sporten.</li><li>Je typt een bericht.</li><li>Je maag verteert je lunch.</li><li>Je zwaait naar een vriendin.</li></ol>', [
             ('a', 'autonoom'), ('b', 'animaal'), ('c', 'autonoom'), ('d', 'animaal')], 'Kan je het met je wil sturen? Dan is het animaal.')
         + oef('opl_4', 4, 'Reflex of bewuste beweging?', '<ol class="deelvragen" type="a"><li>Je knippert als er iets naar je oog vliegt.</li><li>Je vangt een bal die je ziet aankomen.</li><li>Je onderbeen schiet vooruit bij een tik op je knie.</li><li>Je hoest als je je verslikt.</li></ol>', [
             ('a', 'reflex, via de hersenstam'), ('b', 'bewuste beweging, via de grote hersenen'), ('c', 'reflex, via het ruggenmerg'), ('d', 'reflex, via de hersenstam')], 'Reflex: automatisch, via ruggenmerg of hersenstam.')
         + oef('opl_5', 5, 'Zenuw of hormoon?', 'Welk stelsel herken je? Leg uit.<ol class="deelvragen" type="a"><li>Je trekt je voet terug van een scherpe steen.</li><li>Tijdens de puberteit groei je een paar jaar lang sneller.</li></ol>', [
             ('a', 'zenuwstelsel: snel en kort, één spier'), ('b', 'hormoonstelsel: traag, het effect duurt lang')], 'Snel en kort = zenuw; traag en lang = hormoon.')
         + oef('opl_6', 6, 'Redeneren: diabetes type 1', 'Jonas heeft diabetes type 1. Waarom moet hij insuline inspuiten, en waarom vooral na het eten?', [
             ('Oorzaak', 'Zijn alvleesklier maakt geen insuline.'), ('Na het eten', 'De bloedsuikerspiegel stijgt. Zonder insuline nemen lever en spieren de glucose niet op.')], 'De ingespoten insuline laat de bloedsuikerspiegel dalen.'))
b_sam = '''<p><b>Animaal zenuwstelsel</b>: bewust, skeletspieren, met je wil. <b>Autonoom zenuwstelsel</b>: vanzelf, organen (hart, vertering, zweetklieren). De ademhaling gaat vanzelf (hersenstam), maar je kan ze ook bewust sturen.</p>
<p><b>Reflex</b>: snel en automatisch, via het <b>ruggenmerg</b> of de <b>hersenstam</b>. <b>Bewuste beweging</b>: via de <b>grote hersenen</b>, trager.</p>
<p><b>Zenuwstelsel</b>: impulsen via zenuwen, snel en kort. <b>Hormoonstelsel</b>: hormonen via het bloed, traag en lang.</p>
<p><b>Bloedsuikerspiegel</b>: de alvleesklier maakt <b>insuline</b> (spiegel daalt) of <b>glucagon</b> (spiegel stijgt). <b>Diabetes</b>: type 1, type 2, zwangerschapsdiabetes.</p>'''
C_b = dict(delen=[
 D('Het animale zenuwstelsel kan je zelf sturen. Het autonome zenuwstelsel werkt vanzelf.',
   ('Trappen oplopen', 'Je loopt de trappen op naar je klas. Welke stelsels zijn aan het werk?',
    [('Bewust', 'je beenspieren bewegen omdat jij dat wil: animaal.'), ('Vanzelf', 'je hart klopt sneller en je zweet, zonder dat je erover nadenkt: autonoom.'), ('Besluit', 'de twee werken tegelijk.')]),
   [('Waarom kan je je hartslag niet met je wil stoppen?', 'De hartslag wordt geregeld door het autonome zenuwstelsel.'), ('Welke effectoren stuurt het animale zenuwstelsel?', 'De skeletspieren.')],
   ([('Noem een skeletspier.', 'biceps, dijspier')], [('Vertering: animaal of autonoom?', 'autonoom'), ('Je gsm pakken?', 'animaal')],
    [('Autonoom = …', 'vanzelf, niet met je wil')])),
 D('Bij een reflex gaat de impuls niet naar de grote hersenen. Daarom reageer je sneller dan je kan nadenken.',
   ('De kniepeesreflex', 'De dokter tikt tegen je knie. Je onderbeen schiet vooruit. Volg de impuls.',
    [('Prikkel', 'de tik rekt de dijspier; receptoren maken een impuls.'), ('Ruggenmerg', 'een sensorisch neuron brengt de impuls naar het ruggenmerg.'),
     ('Terug', 'een motorisch neuron gaat terug naar de dijspier, want de grote hersenen zijn niet nodig.'), ('Reactie', 'de dijspier trekt samen: je onderbeen schiet vooruit.')]),
   [('Waarom is een reflex nuttig?', 'Hij is snel en beschermt je, bv. tegen brandwonden.'), ('Via welke twee delen kan een reflex verlopen?', 'Het ruggenmerg of de hersenstam.')],
   ([('Wat is een prikkel?', 'een verandering in het milieu')], [('Reflex via de grote hersenen?', 'nee, via ruggenmerg of hersenstam', 'ja'), ('Een bal vangen: reflex?', 'nee, bewuste beweging')],
    [('Welk neuron ligt in het ruggenmerg?', 'het schakelneuron')]),
   'Bij een reflex voel je de pijn <b>pas daarna</b>. De impuls gaat later ook naar de hersenen, maar de reactie is dan al gebeurd.'),
 D('Het zenuwstelsel werkt snel en kort, het hormoonstelsel traag en lang. Vaak werken ze samen.',
   ('Een examen', 'Je bent heel zenuwachtig voor een examen. Je handen zweten en je hart bonst nog lang. Welke stelsels?',
    [('Zenuwstelsel', 'stuurt meteen impulsen naar je zweetklieren en je hart.'), ('Hormoonstelsel', 'de bijnieren geven adrenaline af aan het bloed.'), ('Lang', 'de adrenaline blijft een tijd in je bloed, dus je hart bonst nog lang.')]),
   [('Waarom bereikt een hormoon het hele lichaam?', 'Het wordt met het bloed rondgevoerd.'), ('Welk orgaan reageert op een hormoon?', 'Een doelorgaan: cellen met de juiste receptor.')],
   ([('Welke klier maakt adrenaline?', 'de bijnieren')], [('Snel en kort: zenuw of hormoon?', 'zenuw'), ('Weg van een hormoon?', 'het bloed')],
    [('Noem één verschil tussen de twee stelsels.', 'snelheid, weg, duur of bereik')])),
 D('De alvleesklier houdt je bloedsuiker constant: insuline laat hem dalen, glucagon laat hem stijgen.',
   ('Na een broodje', 'Je eet een broodje met choco. Wat gebeurt er met je bloedsuikerspiegel?',
    [('Stijgen', 'glucose uit het broodje komt in je bloed: de spiegel stijgt.'), ('Alvleesklier', 'geeft insuline af aan het bloed.'),
     ('Dalen', 'lever en spieren nemen glucose op: de spiegel daalt weer, want de reactie werkt de verandering tegen.')]),
   [('Waarom is de regeling van de bloedsuikerspiegel negatieve feedback?', 'De reactie werkt de verandering tegen: te hoog wordt lager, te laag wordt hoger.'),
    ('Wat is het verschil tussen diabetes type 1 en type 2?', 'Type 1: geen insuline. Type 2: de cellen reageren minder goed op insuline.')],
   ([('Wat is homeostase?', 'iets constant houden in het lichaam')], [('Na het sporten: welk hormoon?', 'glucagon', 'insuline'), ('Welke klier?', 'de alvleesklier')],
    [('Insuline: spiegel …?', 'daalt')]),
   '<b>Insuline</b> laat de bloedsuikerspiegel <b>dalen</b>, <b>glucagon</b> laat hem <b>stijgen</b>. Haal ze niet door elkaar.')],
 uitd=[('Uitdaging · Ramadan', 'Tijdens de ramadan eet en drinkt Sara overdag niet. Wat gebeurt er in de namiddag met haar bloedsuikerspiegel? Welk hormoon en welk orgaan zorgen dat hij niet te laag wordt? Wat gebeurt er na de iftar?',
        [('Namiddag', 'geen eten: de bloedsuikerspiegel daalt.'), ('Regeling', 'de alvleesklier geeft glucagon af; de lever zet glycogeen om in glucose.'), ('Na de iftar', 'de spiegel stijgt; de alvleesklier geeft insuline af; lever en spieren nemen glucose op.')],
        'Glucagon overdag, insuline na de maaltijd: negatieve feedback.',
        'Gebruik het schema van de bloedsuikerspiegel. Beslis eerst of de spiegel stijgt of daalt. Zoek dan het hormoon en het doelorgaan. Gebruik thema 1 voor het soort feedback.'),
       ('Uitdaging · De hete pan', 'Je trekt je hand terug van een hete pan en roept daarna "Au!". Leg uit waarom de reactie eerst komt en de pijn pas later. Welke delen van het zenuwstelsel zijn betrokken?',
        [('Reflex', 'receptor → sensorisch neuron → schakelneuron in het ruggenmerg → motorisch neuron → armspier.'), ('Later', 'de impuls gaat ook naar de grote hersenen: daar voel je de pijn en beslis je "Au" te roepen.'),
         ('Waarom', 'de weg via het ruggenmerg is korter.')], 'Reflex via het ruggenmerg, de pijn via de grote hersenen.', 'Vergelijk de twee wegen.'),
       ('Uitdaging · Schrikken op straat', 'Een fietser rijdt je bijna omver. Je springt opzij en je hart klopt nog vijf minuten snel. Leg uit welke stelsels (animaal, autonoom, hormonaal) betrokken zijn.',
        [('Opzij springen', 'zenuwstelsel, snel: skeletspieren.'), ('Hart sneller', 'autonoom zenuwstelsel.'), ('Vijf minuten', 'adrenaline van de bijnieren in het bloed: hormoonstelsel, traag en lang.')],
        'Zenuwstelsel en hormoonstelsel werken samen.', None)],
 begrip=[('animaal zenuwstelsel', 'bewust, skeletspieren, met je wil'), ('autonoom zenuwstelsel', 'vanzelf, organen; niet met je wil'), ('reflex', 'snelle, automatische reactie via ruggenmerg of hersenstam'),
         ('reflexboog', 'weg van de impuls bij een reflex'), ('bewuste beweging', 'beweging via de grote hersenen'), ('adrenaline', 'hormoon van de bijnieren bij schrik'),
         ('bloedsuikerspiegel', 'hoeveelheid glucose in het bloed'), ('alvleesklier', 'maakt insuline en glucagon'), ('insuline', 'hormoon: bloedsuikerspiegel daalt'),
         ('glucagon', 'hormoon: bloedsuikerspiegel stijgt'), ('glycogeen', 'opslagvorm van glucose in lever en spieren'), ('diabetes', 'suikerziekte: de bloedsuikerspiegel blijft te hoog')])

pagina('cursus-zenuwstelsel.html', T4 + '1 tot 3', 'Bouw en werking van het zenuwstelsel', I(), LD(a_doelen), a_vk,
       [('Het menselijk organisme als systeem', a1), ('Centraal en perifeer zenuwstelsel', a2), ('De delen van de hersenen', a3), ('Het neuron en de soorten neuronen', a4),
        ('Impulsgeleiding en impulsoverdracht', a5)], OEF(a_oef, (ZT + '#lesE', 'Oefen alle lesdoelen in de tool')), SAM(a_sam), C_a, eerste=True)
pagina('cursus-coordinatie.html', T4 + '4 en 5', 'Coördinatie door het zenuwstelsel en het hormoonstelsel', I(), LD(b_doelen), b_vk,
       [('Animaal en autonoom zenuwstelsel', b1), ('Reflexen en bewuste bewegingen', b2), ('Zenuwstelsel en hormoonstelsel samen', b3), ('De bloedsuikerspiegel en diabetes', b4)],
       OEF(b_oef, (ZT + '#lesE', 'Oefen alle lesdoelen in de tool')), SAM(b_sam), C_b)
