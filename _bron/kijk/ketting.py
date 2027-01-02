"""Verklaren met een ketting (verklaarpatroon) — eerste uitwerking: lichtweg in cursus-lichtbreking (3NW).

Een verklaring is een ketting: van (gegeven in de vraag) → schakels → tot (wat je moet verklaren).
Elke schakel is één stap; tussen twee schakels staat "daardoor". Waarom-test: kan je tussen twee
schakels nog "waarom?" vragen, dan ontbreekt er een schakel.

Voegt toe (idempotent, met markeringen):
- deel 2: Ken dit · Verklaren met de lichtweg + het uitgewerkte voorbeeld als ketting + wisbordvraag "welke schakel ontbreekt?";
- oefeningen 16-18 vóór de uitdagingen: ordenen (met één strook die er niet bij hoort), ontbrekende schakel, zelf bouwen;
- Terug naar de cartoon: eerst de ketting, dan de zinnen.
Draai na cartoon.py, optica_2027.py en rustig_online.py; daarna _bron/lettertype.py.
"""
import re, sys
P = '/home/claude/toolswetenschappen/cursus-lichtbreking.html'
s = open(P, encoding='utf-8').read()

CSS = '''<style id="ketting">
ol.ketting{list-style:none;padding:0;margin:10px 0 14px;max-width:600px}
ol.ketting>li{border:1px solid #cbd5e1;border-radius:8px;padding:6px 12px;background:#fff;margin:0}
ol.ketting>li+li{margin-top:24px;position:relative}
ol.ketting>li+li::before{content:"↓ daardoor";position:absolute;top:-21px;left:16px;font-size:.84em;color:#64748b}
ol.ketting>li.leeg{color:#94a3b8;overflow:hidden}
@media print{ol.ketting>li{break-inside:avoid}}
</style>'''
if 'id="ketting"' not in s:
    s = s.replace('</head>', CSS + '\n</head>', 1)

def ketting(items):
    return '<ol class="ketting">' + ''.join(f'<li{" class=\"leeg\"" if t.startswith("…") else ""}>{t}</li>' for t in items) + '</ol>'

LEEG = '…………………………………………………………………………'

# 1. deel 2: patroon + uitgewerkt voorbeeld als ketting
oud = re.search(r'<p><b>Uitgewerkt voorbeeld · Waarom lijkt de munt hoger\?</b>.*?</ol>', s, re.S)
if oud and '<!--ketting-d2-->' not in s:
    nieuw = ('<!--ketting-d2--><div class="kader"><div class="kop">Ken dit · Verklaren met de lichtweg</div>'
             '<p>Een verklaring is een <b>ketting</b>. Je start bij wat de vraag geeft (<b>van</b>) en je eindigt bij wat je moet verklaren (<b>tot</b>). '
             'Elke schakel is één stap. Tussen twee schakels staat <b>daardoor</b>.</p>'
             + ketting(['<b>Van:</b> het licht vertrekt van het voorwerp.',
                        'Het licht breekt of weerkaatst op het grensvlak.',
                        'Het licht komt in je oog.',
                        'Je hersenen volgen het licht in een rechte lijn terug: ze gaan ervan uit dat licht rechtdoor gaat.',
                        '<b>Tot:</b> je ziet het voorwerp op een andere plaats: een virtueel beeld.'])
             + '<p><b>Controleer:</b> kan je tussen twee schakels nog “waarom?” vragen? Dan ontbreekt er een schakel.</p></div>'
             '<p><b>Uitgewerkt voorbeeld · Waarom lijkt de munt hoger?</b> Een munt ligt op de bodem van een glas water. Waarom zie je hem hoger dan hij ligt?</p>'
             + ketting(['<b>Van:</b> licht van de munt gaat van water naar lucht. <i>Dat staat in de vraag.</i>',
                        'Het licht breekt van de normaal weg. <i>Waarom? Van dicht naar ijl.</i>',
                        'De gebroken stralen komen in je oog.',
                        'Je oog volgt de stralen in een rechte lijn terug. <i>Het oog weet niet dat het licht brak.</i>',
                        '<b>Tot:</b> de verlengden snijden hoger, in V\'. Daar zie je de munt.'])
             + '<p><i>In zinnen:</i> Het licht van de munt gaat van water naar lucht. Daardoor breekt het van de normaal weg. '
               'De gebroken stralen komen in je oog. Omdat je oog ze in een rechte lijn terug volgt, zie je de munt hoger, in V\'.</p>'
               '<p><i>Alleen “door breking” is geen volledige uitleg: je kan nog vragen waarom je de munt dan hoger ziet.</i></p>')
    s = s[:oud.start()] + nieuw + s[oud.end():]

# 2. wisbordvraag einde deel 2
d2 = s.index('id="deel2"')
w_oud = '<li><span class="wb">Visser met speer: hoger of lager richten?</span> <span class="antw">→ lager</span></li></ol>'
w_new = ('<li><span class="wb">Visser met speer: hoger of lager richten?</span> <span class="antw">→ lager</span></li>'
         '<li><span class="wb">Welke schakel ontbreekt? Licht breekt van de normaal weg → komt in je oog → … → je ziet de munt hoger.</span> '
         '<span class="antw">→ je oog volgt het licht in een rechte lijn terug</span> <span class="fout">(fout: nog eens “door breking”)</span></li></ol>')
if 'Welke schakel ontbreekt? Licht breekt' not in s:
    i = s.index(w_oud, d2); s = s[:i] + w_new + s[i + len(w_oud):]

# 3. oefeningen 16-18
def oef(nr, titel, tekst, stappen, besluit):
    red = ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen)
    return (f'<div class="oef" data-vrij="opl_k{nr}">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n'
            f'  <div class="tekst">{tekst}</div>\n  <div class="onder" style="margin-top:8px"></div>\n'
            f'  <div class="redenering"><ol>{red}</ol><div class="besluit">{besluit}</div></div>\n</div>')

OEF = ('<!--ketting-oef-->'
 + oef(16, 'Ketting: in de juiste volgorde',
       'Waarom zie je jezelf <b>achter</b> de spiegel? De schakels staan door elkaar. Eén schakel hoort er niet bij. '
       'Zet de letters in de juiste volgorde. Schrap de schakel die er niet bij hoort.'
       '<ol class="deelvragen" type="a"><li>Je oog volgt het licht in een rechte lijn terug.</li>'
       '<li>Het licht van je neus gaat naar de spiegel.</li><li>Je ziet je neus achter de spiegel.</li>'
       '<li>Het licht breekt in de spiegel van de normaal weg.</li>'
       '<li>Het licht weerkaatst: de weerkaatsingshoek is even groot als de invalshoek.</li>'
       '<li>Het weerkaatste licht komt in je oog.</li></ol>'
       '<p>Volgorde: ……… → ……… → ……… → ……… → ………      Schrap: ………</p>',
       [('volgorde', 'b → e → f → a → c'), ('schrap', 'd: een spiegel weerkaatst het licht, het licht breekt niet.')],
       'Het is hetzelfde patroon als bij breking: van het voorwerp, via het grensvlak, naar je oog, en je oog volgt het licht rechtdoor terug.')
 + oef(17, 'Ketting: welke schakel ontbreekt?',
       'Een zwembad lijkt minder diep dan het is. Een leerling maakte deze ketting. Er ontbreekt één schakel. Schrijf ze op de lege plaats.'
       + ketting(['<b>Van:</b> licht van de bodem gaat van water naar lucht.', 'Het licht breekt van de normaal weg.',
                  'Het licht komt in je oog.', LEEG, '<b>Tot:</b> de bodem lijkt hoger: het zwembad lijkt minder diep.']),
       [('ontbreekt', 'Je oog volgt het licht in een rechte lijn terug.')],
       'Zonder die schakel is de uitleg niet af: je kan nog vragen waarom je de bodem dan hoger ziet.')
 + '<!--/ketting-oef-->')
OEF_U = ('<!--ketting-u4-->'
 + oef('U4', 'Ketting: bouw ze zelf',
       'Je kijkt van onderen schuin naar het wateroppervlak van een aquarium. Het oppervlak werkt als een spiegel: je ziet de vissen erin. '
       'Vul de ketting aan. Schrijf ze daarna in zinnen met <i>daardoor</i>, <i>dus</i> of <i>omdat</i>.'
       + ketting(['<b>Van:</b> licht van een vis gaat schuin naar het wateroppervlak, van water naar lucht.', LEEG, LEEG, LEEG,
                  '<b>Tot:</b> je ziet de vis in het wateroppervlak, zoals in een spiegel.'])
       + '<p class="papier">.................................................................................................................................................</p>'
         '<p class="papier">.................................................................................................................................................</p>'
         '<p class="papier">.................................................................................................................................................</p>',
       [('2', 'De invalshoek is groter dan de grenshoek. Daardoor is er geen gebroken straal: het licht wordt totaal weerkaatst.'),
        ('3', 'Het weerkaatste licht komt in je oog.'), ('4', 'Je oog volgt het licht in een rechte lijn terug.')],
       'Het licht gaat van water naar lucht en valt zo schuin in dat de invalshoek groter is dan de grenshoek. Daardoor wordt het totaal weerkaatst. '
       'Het weerkaatste licht komt in je oog. Omdat je oog het licht rechtdoor terug volgt, zie je de vis in het wateroppervlak.')
 + '<!--/ketting-u4-->')
if '<!--ketting-oef-->' not in s:
    k = s.index('<h3 style="margin-top:28px">Uitdagingen</h3>')
    s = s[:k] + OEF + s[k:]
# zelf bouwen is zwaar: als uitdaging (in de klas of als extra), niet als thuisoefening
if '<!--ketting-u4-->' not in s:
    k = s.index('<section', s.index('data-vrij="opl_u3"'))
    k = s.rindex('</section>', 0, k)
    s = s[:k] + OEF_U + s[k:]

# 4. Terug naar de cartoon: eerst de ketting, dan de zinnen
t0 = s.index('id="cartoonterug_d1"')
a = re.compile(r'<p>Kijk opnieuw naar de cartoon bij de start van dit hoofdstuk\. Wie heeft gelijk\? Leg uit in 3 à 4 zinnen\. Gebruik de woorden: (<b>[^<]*</b>)\.</p><p><i>Zinsbegin:</i>[^<]*</p>')
m = a.search(s, t0)
if m and '<!--ketting-terug-->' not in s:
    nieuw = ('<!--ketting-terug--><p>Kijk opnieuw naar de cartoon bij de start van dit hoofdstuk. Wie heeft gelijk? '
             '<b>Vul eerst de ketting aan</b>: welke schakel ontbreekt? Schrijf ze daarna in 3 à 4 zinnen. Gebruik de woorden: ' + m.group(1) + '.</p>'
             + ketting(['<b>Van:</b> licht van het stuk rietje onder water gaat naar de lucht.',
                        'Het licht breekt aan het wateroppervlak van de normaal weg.', 'Het licht komt in je oog.', LEEG,
                        '<b>Tot:</b> het rietje lijkt geknikt.'])
             + '<p><i>Zinsbegin:</i> … heeft gelijk, want … · <i>Verbindingswoorden:</i> daardoor · dus · omdat</p>')
    s = s[:m.start()] + nieuw + s[m.end():]

# 5. het beeld ontstaat in de hersenen: zij gaan ervan uit dat licht rechtdoor gaat (niet "het oog volgt")
VERV = [("Je oog volgt de stralen in een rechte lijn terug. <i>Het oog weet niet dat het licht brak.</i>",
         "Je hersenen volgen de stralen in een rechte lijn terug. <i>Ze gaan ervan uit dat licht rechtdoor gaat.</i>"),
        ("Je oog volgt het licht in een rechte lijn terug", "Je hersenen volgen het licht in een rechte lijn terug"),
        ("je oog volgt het licht in een rechte lijn terug", "je hersenen volgen het licht in een rechte lijn terug"),
        ("Je oog volgt de gebroken straal terug", "Je hersenen volgen de gebroken straal terug"),
        ("Je oog verlengt", "Je hersenen verlengen"), ("je oog verlengt", "je hersenen verlengen"),
        ("Omdat je oog de gebroken straal terug verlengt", "Omdat je hersenen de gebroken straal terug verlengen"),
        ("Omdat je oog het licht rechtdoor terug volgt", "Omdat je hersenen het licht rechtdoor terug volgen"),
        ("Omdat je oog ze in een rechte lijn terug volgt", "Omdat je hersenen ze in een rechte lijn terug volgen"),
        ("en je oog volgt het licht rechtdoor terug", "en je hersenen volgen het licht rechtdoor terug"),
        ("Je oog denkt dat licht rechtdoor gaat", "Je hersenen gaan ervan uit dat licht rechtdoor gaat"),
        ("Je ogen volgen de gebroken stralen", "Je hersenen volgen de gebroken stralen"),
        ("Je ogen volgen de stralen", "Je hersenen volgen de stralen")]
for a, b in VERV: s = s.replace(a, b)

# 6. schakelaars voor de nieuwe oplossingen in VRIJGAVE (standaard dicht)
if 'opl_k16:' not in s:
    s = s.replace("  samenvatting: false,", "  opl_k16: false,            // oplossing oefening 16 (ketting ordenen)\n  opl_k17: false,            // oplossing oefening 17 (ontbrekende schakel)\n  opl_kU4: false,            // oplossing uitdaging 4 (ketting zelf bouwen)\n  samenvatting: false,", 1)

open(P, 'w', encoding='utf-8').write(s)
print('ok', s.count('class="ketting"'), 'kettingen')
