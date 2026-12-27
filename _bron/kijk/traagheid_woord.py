# Traagheid: één vaste verwoording per richting (december 2026, idempotent).
# 3ASO en 3BW: "blijven doen wat het deed" + zeg wat. 3NW: het vakwoord "bewegingstoestand behouden" + zeg wat.
# Draai na leefwereld.py, cartoon.py, ketting2.py en waarfout.py, vóór lettertype.py en benamingen.py.
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..') + '/'
A, N = 'cursus-krachten-3aso.html', 'cursus-krachten-beweging.html'
ZEG = ' <b>Zeg altijd wat</b>: stilstaan, of met dezelfde snelheid rechtdoor bewegen.'
OPDR = '<div class="tekst">Leg uit in vier stappen: vóór, wat verandert er, traagheid, gevolg.'
D = 'De <b>bewegingstoestand</b> is hoe snel een voorwerp beweegt <b>en</b> in welke richting.'
def beide(old, a, n): return [(A, old, a), (N, old, n)]
W = [
 # De basis
 *beide('Elk voorwerp verzet zich tegen een verandering van zijn snelheid: het wil blijven <b>stilstaan</b>, of <b>even snel rechtdoor</b> blijven bewegen.',
  'Door zijn <b>traagheid</b> wil een voorwerp <b>blijven doen wat het deed</b>: blijven <b>stilstaan</b>, of <b>even snel rechtdoor</b> blijven bewegen.',
  'Door zijn <b>traagheid</b> wil een voorwerp zijn <b>bewegingstoestand behouden</b>: het wil blijven doen wat het deed. Het blijft <b>stilstaan</b>, of het blijft <b>even snel rechtdoor</b> bewegen, zolang de resulterende kracht nul is.'),
 # de vier stappen
 *beide('<li><b>Vóór</b>: hoe beweeg jij samen met het voertuig? (zelfde snelheid)</li>',
  '<li><b>Vóór</b>: wat doet je lichaam? Het beweegt even snel als het voertuig, of het staat ook stil.</li>',
  '<li><b>Vóór</b>: wat is je bewegingstoestand? Je beweegt even snel als het voertuig, of je staat ook stil.</li>'),
 *beide('<li><b>Wat verandert er?</b> Het voertuig gaat sneller, trager of draait.</li>',
  '<li><b>Wat verandert er?</b> Het voertuig gaat sneller, gaat trager of draait.</li>',
  '<li><b>Wat verandert er?</b> De bewegingstoestand van het voertuig: het gaat sneller, gaat trager of draait.</li>'),
 *beide('<li><b>Traagheid</b>: jij wil met <b>dezelfde snelheid</b> verder bewegen.</li>',
  '<li><b>Traagheid</b>: je lichaam wil blijven doen wat het deed.' + ZEG + '</li>',
  '<li><b>Traagheid</b>: je lichaam wil zijn <b>bewegingstoestand behouden</b>.' + ZEG + '</li>'),
 # voorbeeld van de bus
 *beide('<li>De bus rijdt 50 km/h. Jij rijdt mee, dus ook jij beweegt met 50 km/h.</li>',
  '<li><b>Vóór</b>: de bus rijdt 50 km/h rechtdoor. Jij rijdt mee, dus je lichaam beweegt ook met 50 km/h rechtdoor.</li>',
  '<li><b>Vóór</b>: de bus rijdt 50 km/h rechtdoor. Jij rijdt mee, dus jij hebt dezelfde bewegingstoestand: ook 50 km/h rechtdoor.</li>'),
 *beide('<li>De bus remt: de bus gaat trager rijden.</li>',
  '<li><b>Wat verandert er?</b> De bus remt: de bus gaat trager.</li>',
  '<li><b>Wat verandert er?</b> De bus remt: de bewegingstoestand van de bus verandert. De bus gaat trager.</li>'),
 *beide('<li>Door je traagheid wil jij met dezelfde snelheid van 50 km/h verder bewegen.</li>',
  '<li><b>Traagheid</b>: je lichaam wil <b>blijven doen wat het deed</b>: met 50 km/h rechtdoor bewegen.</li>',
  '<li><b>Traagheid</b>: je lichaam wil zijn <b>bewegingstoestand behouden</b>: met 50 km/h rechtdoor bewegen.</li>'),
 *beide('<li>Daarom ga je naar voren, ten opzichte van de bus.</li>',
  '<li><b>Gevolg</b>: daarom ga je naar voren, ten opzichte van de bus.</li>', '<li><b>Gevolg</b>: daarom ga je naar voren, ten opzichte van de bus.</li>'),
 # paraplu en hamer
 *beide('Traagheid: de druppels behouden hun snelheid.', 'Traagheid: de druppels willen blijven doen wat ze deden: naar beneden bewegen.', 'Traagheid: de druppels willen hun bewegingstoestand behouden: naar beneden bewegen.'),
 (A, 'Traagheid: de kop behoudt zijn snelheid.', 'Traagheid: de kop wil blijven doen wat hij deed: naar beneden bewegen.'),
 (N, 'Traagheid: de kop behoudt zijn snelheid en beweegt nog even verder naar beneden.', 'Traagheid: de kop wil zijn bewegingstoestand behouden en beweegt nog even verder naar beneden.'),
 # Test jezelf 3ASO
 (A, 'Door je traagheid wil je even snel verder bewegen; de bus stopt onder je.', 'Vóór: je lichaam beweegt even snel als de bus. De bus remt. Door je traagheid wil je lichaam blijven doen wat het deed: even snel rechtdoor bewegen. Daarom ga je naar voren ten opzichte van de bus.'),
 (A, 'Het is een eigenschap van een voorwerp: het verzet zich tegen een verandering van beweging.', 'Het is een eigenschap: een voorwerp wil blijven doen wat het deed.'),
 # oefening in vier stappen
 *beide(OPDR + '<ol', OPDR + ' Zeg bij traagheid ook wat het lichaam deed: stilstaan of bewegen, en hoe snel.<ol',
  OPDR + ' Gebruik het woord <b>bewegingstoestand</b>. Zeg bij traagheid ook wat het lichaam deed: stilstaan of bewegen, en hoe snel.<ol'),
 *beide('de tram staat stil en jij ook: jouw snelheid is 0 km/h', 'de tram staat stil en jij ook', 'de tram staat stil en jij ook: jullie hebben dezelfde bewegingstoestand'),
 *beide('de tram vertrekt: hij gaat sneller rijden', 'de tram vertrekt', 'de tram vertrekt: de bewegingstoestand van de tram verandert'),
 *beide('jij wil blijven stilstaan, met dezelfde snelheid van 0 km/h', 'je lichaam wil blijven doen wat het deed: stilstaan', 'je lichaam wil zijn bewegingstoestand behouden: stilstaan'),
 *beide('de fiets en de fietser rijden samen 20 km/h</li>', 'de fiets en de fietser rijden samen 20 km/h rechtdoor</li>', 'de fiets en de fietser rijden samen 20 km/h rechtdoor: ze hebben dezelfde bewegingstoestand</li>'),
 (N, 'de fiets stopt plots tegen het paaltje</li>', 'de fiets stopt plots tegen het paaltje: de bewegingstoestand van de fiets verandert</li>'),
 *beide('de fietser wil met 20 km/h verder bewegen', 'het lichaam van de fietser wil blijven doen wat het deed: met 20 km/h rechtdoor bewegen', 'het lichaam van de fietser wil zijn bewegingstoestand behouden: met 20 km/h rechtdoor bewegen'),
 *beide('Traagheid is geen kracht: je wil gewoon je snelheid behouden.', 'Traagheid is geen kracht: je lichaam wil blijven doen wat het deed.', 'Traagheid is geen kracht: je lichaam wil zijn bewegingstoestand behouden.'),
 (N, '<div class="besluit">Traagheid: een voorwerp wil blijven doen wat het deed.</div>', '<div class="besluit">Traagheid: een voorwerp wil zijn bewegingstoestand behouden.</div>'),
 # 3ASO: andere oplossingen, cartoon, herhaling
 (A, 'de puck wil zijn snelheid behouden', 'de puck wil blijven doen wat hij deed: even snel rechtdoor glijden'),
 (A, 'Door zijn traagheid wil hij zijn snelheid behouden.', 'Door zijn traagheid wil hij blijven doen wat hij deed: even snel rechtdoor rollen.'),
 (A, 'Eerst weet je dat hij zijn snelheid wil behouden;', 'Eerst weet je dat hij even snel rechtdoor wil blijven rollen;'),
 (A, 'Door zijn traagheid behoudt de bal zijn snelheid.', 'Door zijn traagheid wil de bal blijven doen wat hij deed: rechtdoor rollen.'),
 (A, '<div class="besluit">Traagheid: een voorwerp behoudt zijn snelheid.</div>', '<div class="besluit">Traagheid: een voorwerp wil blijven doen wat het deed.</div>'),
 (A, 'De auto stopt, jij wil je snelheid behouden.', 'De auto stopt, je lichaam wil even snel rechtdoor blijven bewegen.'),
 (A, 'je lichaam behoudt zijn bewegingstoestand.', 'je lichaam wil blijven doen wat het deed: even snel rechtdoor bewegen.'),
 (A, 'Gebruik de woorden: <b>traagheid, bewegingstoestand, snelheid</b>.', 'Gebruik de woorden: <b>traagheid, snelheid, blijven doen wat het deed</b>. Zeg ook wat je lichaam deed.'),
 (A, 'je lichaam wil zijn bewegingstoestand behouden en even snel verder gaan.', 'je lichaam wil blijven doen wat het deed: even snel rechtdoor bewegen.'),
 (A, 'Een voorwerp wil zijn bewegingstoestand behouden: in rust blijven, of even snel rechtdoor verder bewegen.', 'Een voorwerp wil blijven doen wat het deed: blijven stilstaan, of even snel rechtdoor blijven bewegen.'),
 (A, '<td>een voorwerp wil zijn snelheid behouden; geen kracht, maar een eigenschap</td>', '<td>een voorwerp wil blijven doen wat het deed: stilstaan, of even snel rechtdoor bewegen; geen kracht, maar een eigenschap</td>'),
 (A, '<b>Traagheid</b>: een voorwerp wil zijn snelheid behouden.', '<b>Traagheid</b>: een voorwerp wil blijven doen wat het deed: stilstaan, of even snel rechtdoor bewegen.'),
 # 3NW: definitie, inleiding, wisbord, begrippen, kern
 (N, 'of van een verandering in <b>bewegingstoestand</b> (dynamisch effect) van een voorwerp.</p></div>', 'of van een verandering in <b>bewegingstoestand</b> (dynamisch effect) van een voorwerp.</p><p>' + D + '</p></div>'),
 (N, '>Een voorwerp wil zijn snelheid behouden: dat is traagheid.', '>Een voorwerp wil zijn bewegingstoestand behouden: dat is traagheid.'),
 (N, '→ een voorwerp wil zijn snelheid behouden</span>', '→ een voorwerp wil zijn bewegingstoestand behouden</span>'),
 (N, 'je lichaam wil met 50 km/h verder bewegen.', 'je lichaam wil zijn bewegingstoestand behouden: met 50 km/h rechtdoor bewegen.'),
 (N, 'Door je traagheid behoud je je snelheid: je gaat even snel verder, terwijl de tram trager gaat.', 'Door je traagheid wil je lichaam zijn bewegingstoestand behouden: je gaat even snel rechtdoor verder, terwijl de tram trager gaat.'),
 (N, 'Door zijn traagheid behoudt de bal zijn snelheid; de wrijving remt hem af.', 'Door zijn traagheid wil de bal zijn bewegingstoestand behouden; de wrijving remt hem af.'),
 (N, 'jij wil je snelheid behouden; de gordel', 'je lichaam wil zijn bewegingstoestand behouden; de gordel'),
 (N, '<div class="besluit">Traagheid: een voorwerp behoudt zijn snelheid tot een resulterende kracht die verandert.</div>', '<div class="besluit">Traagheid: een voorwerp behoudt zijn bewegingstoestand tot een resulterende kracht die verandert.</div>'),
 (N, 'De doos wil haar snelheid behouden (traagheid)', 'De doos wil haar bewegingstoestand behouden (traagheid)'),
 (N, 'ze wil door haar traagheid haar snelheid behouden', 'ze wil door haar traagheid haar bewegingstoestand behouden'),
 (N, '<li>De doos behoudt door haar traagheid haar snelheid en schuift naar voren.</li>', '<li>De doos wil door haar traagheid haar bewegingstoestand behouden en schuift naar voren.</li>'),
 (N, '<tr><th style="text-align:left;white-space:nowrap">traagheid</th><td>een voorwerp wil zijn snelheid behouden</td></tr>',
  '<tr><th style="text-align:left;white-space:nowrap">bewegingstoestand</th><td>hoe snel een voorwerp beweegt en in welke richting</td></tr><tr><th style="text-align:left;white-space:nowrap">traagheid</th><td>een voorwerp wil zijn bewegingstoestand behouden; geen kracht, maar een eigenschap</td></tr>'),
 (N, '<p><b>Traagheid</b>: een voorwerp wil zijn snelheid behouden.', '<p>' + D + ' <b>Traagheid</b>: een voorwerp wil zijn bewegingstoestand behouden.'),
]
txt = {f: open(R + f, encoding='utf-8').read() for f in (A, N)}
mis = 0
for f, oud, nieuw in W:
    if nieuw in txt[f] and (oud not in txt[f] or oud in nieuw): continue
    n = txt[f].count(oud)
    if n != 1: mis += 1; print('LET OP', n, f, oud[:90])
    txt[f] = txt[f].replace(oud, nieuw)
for f in txt: open(R + f, 'w', encoding='utf-8').write(txt[f])
print('klaar,', mis, 'afwijkingen')
