"""Chemische bindingen 3ASO (december 2026): de inoefenbladen van S in de cursus, met oxidatiegetal, polair/apolair en naamgeving van binaire stoffen.
Oef. 3 kruistabel + uitleg, 5 stippen en streepjes, 7 ionbinding in een tabel (kwam in de plaats van een meerkeuzevraag), 9 formule en naam,
10 metaalbinding Al en Na, 11 naam <-> formule. Idempotent. Draai daarna oefenplan.py en route.py. meerkeuze_rest.py en werkwoorden.py niet opnieuw op deze pagina draaien."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]; P = R / 'cursus-chemie-bindingen.html'
INK, BL, RO, GR = '#13201d', '#1d4ed8', '#c2410c', '#94a3b8'
L = '<p class="papier">' + '.' * 145 + '</p>'
def T(x, y, t, s=22, k=INK, a='middle', w=700): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{s}" font-weight="{w}" fill="{k}">{t}</text>'
def lijn(a, b, c, d, k=INK, w=2.4): return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{k}" stroke-width="{w}"/>'
def stip(x, y, k=BL): return f'<circle cx="{x}" cy="{y}" r="3.4" fill="{k}"/>'
def fig(w, h, s, kl='figuur', mw=700): return f'<figure class="{kl}"><svg style="width:100%;max-width:{mw}px;height:auto" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Arial,sans-serif">{s}</svg><figcaption></figcaption></figure>'
def lewis(opl):
    s = ''; X = [230, 385, 520, 665]
    grens = [150, 310, 460, 580, 750]
    for y in (4, 194, 384): s += lijn(4, y, 750, y, GR, 1.2)
    for x in [4] + grens: s += lijn(x, 4, x, 384, GR, 1.2)
    for i, t in enumerate(('Lewisstructuur', 'met stippen')): s += T(14, 92 + 22*i, t, 16, a='start', w=600)
    for i, t in enumerate(('Lewisstructuur', 'met streepjes')): s += T(14, 282 + 22*i, t, 16, a='start', w=600)
    for rij, cy in enumerate((99, 289)):
        def at(x, y, t): return T(x, y + 8, t)
        def paar(x, y, hor, k=BL): return stip(x - 5, y, k) + stip(x + 5, y, k) if hor else stip(x, y - 5, k) + stip(x, y + 5, k)
        def bind(x1, y1, x2, y2):
            if not opl: return ''
            if rij: return lijn(x1, y1, x2, y2)
            mx, my = (x1 + x2)/2, (y1 + y2)/2
            hor = y1 == y2
            return (f'<ellipse cx="{mx}" cy="{my}" rx="{9 if hor else 13}" ry="{13 if hor else 9}" fill="none" stroke="{RO}" stroke-width="1.5"/>' + paar(mx, my, not hor, RO))
        c = X[0]; s += at(c, cy, 'C') + at(c-54, cy, 'H') + at(c+54, cy, 'H') + at(c, cy-54, 'H') + at(c, cy+54, 'H')
        s += bind(c-42, cy, c-13, cy) + bind(c+13, cy, c+42, cy) + bind(c, cy-42, c, cy-13) + bind(c, cy+13, c, cy+42)
        c = X[1]; s += at(c-32, cy, 'O') + at(c+32, cy, 'O')
        if opl:
            if rij: s += lijn(c-18, cy-5, c+18, cy-5) + lijn(c-18, cy+5, c+18, cy+5)
            else: s += f'<ellipse cx="{c}" cy="{cy}" rx="15" ry="14" fill="none" stroke="{RO}" stroke-width="1.5"/>' + paar(c-6, cy, False, RO) + paar(c+6, cy, False, RO)
            for q in (-32, 32): s += paar(c+q, cy-20, True) + paar(c+q, cy+20, True)
        c = X[2]; s += at(c-28, cy, 'H') + at(c+28, cy, 'Cl') + bind(c-16, cy, c+13, cy)
        if opl: s += paar(c+28, cy-20, True) + paar(c+28, cy+20, True) + paar(c+50, cy, False)
        c = X[3]; s += at(c, cy, 'N') + at(c-54, cy, 'H') + at(c+54, cy, 'H') + at(c, cy+54, 'H') + bind(c-42, cy, c-13, cy) + bind(c+13, cy, c+42, cy) + bind(c, cy+13, c, cy+42)
        if opl: s += paar(c, cy-20, True)
    return fig(754, 388, s, 'oplfig' if opl else 'figuur')
def metaal(opl):
    s = ''
    for i, (t, ion, n) in enumerate((('Al · 2/8/3', 'Al³⁺', 3), ('Na · 2/8/1', 'Na⁺', 1))):
        x0 = 5 + i*375; s += T(x0 + 180, 24, t, 17) + f'<rect x="{x0}" y="36" width="360" height="220" rx="8" fill="none" stroke="{GR}" stroke-width="1.4"/>'
        if opl:
            for r in range(2):
                for k in range(3):
                    cx, cy = x0 + 70 + k*110, 96 + r*100
                    s += f'<circle cx="{cx}" cy="{cy}" r="27" fill="#fde8d8" stroke="{RO}" stroke-width="1.6"/>' + T(cx, cy + 6, ion, 17)
                    for dx, dy in ((48, -14), (-6, 47), (40, 42))[:n]: s += stip(cx + dx, cy + dy)
    return fig(745, 262, s, 'oplfig' if opl else 'figuur')
def tab(kop, rijen, hoog=26, kol=''): return f'<table class="vb grid" data-kol="{kol}"><tr>' + ''.join(f'<th>{k}</th>' for k in kop) + '</tr>' + ''.join('<tr>' + ''.join(f'<td style="height:{hoog}px">{c}</td>' for c in r) + '</tr>' for r in rijen) + '</table>'
RIJ = ('groepsnummer', 'oxidatiegetal', 'ion', 'verhouding')
def ion(a, b): return (f'<table class="vb grid" data-kol="36 32 32"><tr><th style="width:36%"></th><th style="width:32%">{a}</th><th style="width:32%">{b}</th></tr>' + ''.join(f'<tr><td>{r}</td><td></td><td></td></tr>' for r in RIJ)
    + '<tr><td>formule</td><td colspan="2"></td></tr><tr><td>systematische naam</td><td colspan="2"></td></tr></table>')
def oef(nr, vrij, titel, tekst, stappen, besluit, na=''):
    return (f'<div class="oef" data-vrij="{vrij}" data-orig="B{nr}" data-soort="basis">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n  <div class="tekst">{tekst}</div>\n  <div class="onder" style="margin-top:8px"></div>\n'
            '  <div class="redenering"><ol>' + ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen) + f'</ol>{na}<div class="besluit">{besluit}</div></div>\n</div>')
def Q(*x): return '<ol class="deelvragen" type="a">' + ''.join(f'<li>{i}</li>' for i in x) + '</ol>'

THEORIE = ('<h3>Polair of apolair?</h3><div class="kader"><div class="kop">De basis · Polaire en apolaire atoombinding</div><p>Trekken de twee atomen (bijna) even hard aan het gemeenschappelijke elektronenpaar, dan is de atoombinding <b>apolair</b>. Trekt één atoom duidelijk harder, dan is ze <b>polair</b>.</p>'
 '<p>Vergelijk de elektronegativiteit (EN) in je PSE. Verschil <b>kleiner dan 0,5</b>: apolair. Verschil <b>0,5 of meer</b>: polair.</p></div>'
 '<table class="vb grid"><tr><th>Binding</th><th>Verschil in EN</th><th>Soort</th></tr><tr><td>O en O (in O₂)</td><td>3,5 − 3,5 = 0</td><td>apolair</td></tr><tr><td>C en H (in CH₄)</td><td>2,5 − 2,1 = 0,4</td><td>apolair</td></tr><tr><td>N en H (in NH₃)</td><td>3,0 − 2,1 = 0,9</td><td>polair</td></tr></table>'
 '<h3>Formule en naam van een binaire stof</h3><div class="kader"><div class="kop">De basis · Een formule opstellen</div><p>Het <b>oxidatiegetal</b> zegt hoeveel elektronen een atoom afgeeft (+) of opneemt (−). Je schrijft het met een Romeins cijfer. In een ionverbinding is het even groot als de lading van het ion. Je vindt het met de groep in het PSE:</p>'
 '<table class="vb grid"><tr><th>Groep</th><th>Ia</th><th>IIa</th><th>IIIa</th><th>VIa</th><th>VIIa</th></tr><tr><td>Oxidatiegetal</td><td>+I</td><td>+II</td><td>+III</td><td>−II</td><td>−I</td></tr><tr><td>Voorbeeld van een ion</td><td>Na⁺</td><td>Mg²⁺</td><td>Al³⁺</td><td>O²⁻</td><td>Cl⁻</td></tr></table>'
 '<p>Bij een <b>ionverbinding</b> is de totale lading <b>nul</b>. Zoek hoeveel ionen van elke soort je nodig hebt. Die aantallen zijn de <b>indexen</b>.</p><p>Bij <b>twee niet-metalen</b> deelt elk atoom zoveel elektronen als het mist voor een volle schil: H mist er 1, O mist er 2, dus <b>H₂O</b>.</p></div>'
 '<div class="kader"><div class="kop">De basis · De systematische naam</div><p>Een <b>binaire stof</b> bestaat uit twee soorten atomen. Zo vorm je de naam:</p><ol><li>Eerst de naam van het <b>eerste</b> element in de formule.</li><li>Dan het <b>tweede</b> element, met <b>-ide</b> op het einde.</li><li>Een <b>telwoord</b> zegt de index: di = 2, tri = 3, tetra = 4. Bij index 1 schrijf je geen telwoord. Uitzondering: CO is koolstof<b>mono</b>oxide.</li></ol>'
 '<table class="vb grid"><tr><th>Tweede element</th><td>fluor</td><td>chloor</td><td>broom</td><td>jood</td><td>zuurstof</td><td>zwavel</td></tr><tr><th>In de naam</th><td><b>fluoride</b></td><td><b>chloride</b></td><td><b>bromide</b></td><td><b>jodide</b></td><td><b>oxide</b></td><td><b>sulfide</b></td></tr></table>'
 '<p>In het dagelijks leven hoor je de naam vaak zonder telwoord: calciumchloride in plaats van calciumdichloride.</p></div>'
 '<p><b>Uitgewerkt voorbeeld · Lithium en zuurstof.</b> Welke formule en welke naam heeft de stof?</p><ol><li><b>Ionen:</b> lithium (groep Ia) geeft 1 elektron af: Li⁺. Zuurstof (groep VIa) neemt 2 elektronen op: O²⁻.</li><li><b>Lading nul:</b> 2 keer 1+ en 1 keer 2− is samen nul. Dus zijn er 2 lithiumionen nodig voor 1 oxide-ion.</li><li><b>Formule:</b> <b>Li₂O</b>. Het metaal staat eerst. Een index 1 schrijf je niet.</li><li><b>Naam:</b> index 2 bij lithium geeft di, zuurstof wordt oxide: <b>dilithiumoxide</b>.</li></ol>'
 '<table class="vb grid"><tr><th></th><th>lithium</th><th>zuurstof</th></tr><tr><td>groepsnummer</td><td>Ia</td><td>VIa</td></tr><tr><td>oxidatiegetal</td><td>+I</td><td>−II</td></tr><tr><td>ion</td><td>Li⁺</td><td>O²⁻</td></tr><tr><td>verhouding</td><td>2</td><td>1</td></tr><tr><td>formule</td><td colspan="2">Li₂O</td></tr><tr><td>systematische naam</td><td colspan="2">dilithiumoxide</td></tr></table>'
 '<p><b>Van naam naar formule · Zwaveldioxide.</b> Zwavel zonder telwoord: 1 S. Dioxide: 2 O. Dus <b>SO₂</b>. Het telwoord geeft je de index: je hoeft niets te berekenen.</p>')

NIEUW = {
'3': oef(3, 'opl_3', 'Welke binding? Leg uit', '<p>Zet een kruisje op de juiste plaats. Leg daarna uit: gebruik metaal en niet-metaal, en bij een atoombinding ook het verschil in elektronegativiteit.</p>'
  + tab(('', 'ion&shy;binding', 'atoombinding met polaire binding(en)', 'atoombinding met apolaire binding(en)', 'metaal&shy;binding', 'Leg uit'), [(x, '', '', '', '', '&nbsp;' * 34) for x in ('O₂', 'MgBr₂', 'NH₃', 'Al', 'Al₂O₃', 'CH₄')], 38, '11 12 22 22 12 21'),
  [('O₂', 'twee gelijke niet-metalen, verschil in EN = 0: atoombinding, apolair'), ('MgBr₂', 'metaal + niet-metaal: ionbinding'), ('NH₃', 'niet-metalen, 3,0 − 2,1 = 0,9: atoombinding, polair'), ('Al', 'een metaal: metaalbinding'), ('Al₂O₃', 'metaal + niet-metaal: ionbinding'), ('CH₄', 'niet-metalen, 2,5 − 2,1 = 0,4: atoombinding, apolair')],
  'Kijk eerst naar metaal of niet-metaal. Pas bij een atoombinding heb je de elektronegativiteit nodig.'),
'5': oef(5, 'opl_N1', 'Lewisstructuur: stippen en streepjes', Q('Teken in de eerste rij de valentie-elektronen van elk atoom als stippen. Omcirkel de elektronen die een binding vormen.', 'Teken in de tweede rij elk gemeenschappelijk elektronenpaar als een streepje. Laat de vrije elektronenparen staan.', 'Controleer bij elk atoom of het de edelgasconfiguratie heeft.') + lewis(False),
  [('a en b', 'zie de tekening: in O₂ delen de atomen twee elektronenparen, dus twee streepjes'), ('c', 'rond C, O, Cl en N telkens 8 elektronen, rond H 2')], 'Een streepje is één paar, dus 2 elektronen.', lewis(True)),
'7': oef(7, 'opl_mc01', 'Ionbinding opstellen in een tabel', '<p>Vul de tabellen aan. Gebruik je PSE.</p>' + ion('natrium', 'chloor') + ion('magnesium', 'zuurstof') + ion('aluminium', 'broom') + ion('aluminium', 'zuurstof') + '<p>Leg bij de laatste stof uit waarom de verhouding 2 op 3 is.</p>' + L * 2,
  [('natrium en chloor', 'Ia en VIIa · +I en −I · Na⁺ en Cl⁻ · 1 en 1 → NaCl, natriumchloride'), ('magnesium en zuurstof', 'IIa en VIa · +II en −II · Mg²⁺ en O²⁻ · 1 en 1 → MgO, magnesiumoxide'), ('aluminium en broom', 'IIIa en VIIa · +III en −I · Al³⁺ en Br⁻ · 1 en 3 → AlBr₃, aluminiumtribromide'), ('aluminium en zuurstof', 'IIIa en VIa · +III en −II · Al³⁺ en O²⁻ · 2 en 3 → Al₂O₃, dialuminiumtrioxide'),
   ('waarom 2 op 3', '2 keer 3+ is 6+, en 3 keer 2− is 6−. Samen is de lading nul.')], 'De totale lading van een ionverbinding is altijd nul.'),
'9': oef(9, 'opl_ww1', 'Formule en naam opstellen', '<p>Je krijgt alleen de twee elementen. Stel de formule op en geef de systematische naam. Gebruik je PSE.</p>'
  + tab(('Elementen', 'Formule', 'Systematische naam'), [(x, '&nbsp;' * 24, '&nbsp;' * 44) for x in ('calcium en chloor', 'natrium en zwavel', 'kalium en broom', 'magnesium en jood', 'aluminium en zwavel')], 30, '30 25 45'),
  [('calcium en chloor', 'Ca²⁺ en Cl⁻, verhouding 1 op 2 → CaCl₂, calciumdichloride'), ('natrium en zwavel', 'Na⁺ en S²⁻, verhouding 2 op 1 → Na₂S, dinatriumsulfide'), ('kalium en broom', 'K⁺ en Br⁻, verhouding 1 op 1 → KBr, kaliumbromide'), ('magnesium en jood', 'Mg²⁺ en I⁻, verhouding 1 op 2 → MgI₂, magnesiumdijodide'), ('aluminium en zwavel', 'Al³⁺ en S²⁻, verhouding 2 op 3 → Al₂S₃, dialuminiumtrisulfide')], 'Eerst de ionen, dan de verhouding, dan pas de naam.'),
'10': oef(10, 'opl_ww2', 'Tekenen: de metaalbinding in aluminium en natrium', Q('Teken in elk kader 6 atomen van het metaal als cirkels. Schrijf in elke cirkel het ion dat ontstaat.', 'Teken alle vrije elektronen als stippen tussen de ionen. Hoeveel zijn het er bij aluminium? En bij natrium?', 'Leg uit wat de ionen samenhoudt.', 'Waarom heeft aluminium meer vrije elektronen dan natrium?', 'Leg uit waarom beide metalen elektrische stroom geleiden.') + metaal(False) + L * 3,
  [('a', 'Al³⁺ en Na⁺: zo blijft telkens 2/8 over, een volle buitenste schil'), ('b', 'aluminium: 6 · 3 = 18 vrije elektronen; natrium: 6 · 1 = 6 vrije elektronen'), ('c', 'De vrije elektronen zijn negatief. Ze bewegen tussen de positieve ionen en trekken die aan: dat is de metaalbinding.'), ('d', 'Een aluminiumatoom heeft 3 valentie-elektronen en geeft ze alle 3 af. Een natriumatoom heeft er maar 1.'), ('e', 'De vrije elektronen horen niet bij één ion. Ze kunnen door het hele metaal bewegen en zo de stroom dragen.')], 'Positieve ionen in een rooster, vrije elektronen ertussen: dat is een metaal.', metaal(True)),
'11': oef(11, 'opl_ww3', 'Van formule naar naam en omgekeerd', '<p>Vul de tabel aan.</p>' + tab(('Formule', 'Systematische naam', 'Systematische naam', 'Formule'), [('CaF₂', '&nbsp;' * 30, 'dikaliumoxide', '&nbsp;' * 16), ('Li₂S', '', 'aluminiumtrichloride', ''), ('NaI', '', 'magnesiumsulfide', ''), ('SO₃', '', 'koolstofdioxide', ''), ('MgBr₂', '', 'koolstoftetrachloride', '')], 30, '14 36 34 16')
  + '<p>Een klasgenoot noemt MgCl₂ "magnesiumdichloor". Wat is er fout? Verbeter.</p>' + L,
  [('naam', 'CaF₂ calciumdifluoride · Li₂S dilithiumsulfide · NaI natriumjodide · SO₃ zwaveltrioxide · MgBr₂ magnesiumdibromide'), ('formule', 'dikaliumoxide K₂O · aluminiumtrichloride AlCl₃ · magnesiumsulfide MgS · koolstofdioxide CO₂ · koolstoftetrachloride CCl₄'), ('klasgenoot', 'Het tweede element krijgt -ide op het einde: chloor wordt chloride. De naam is magnesiumdichloride.')], 'De naam zegt welke elementen (met -ide) en hoeveel (met een telwoord).'),
}
def main():
    t = P.read_text(encoding='utf-8')
    def een(pat, nieuw, fl=re.S):
        nonlocal t
        t, n = re.subn(pat, lambda m: nieuw(m) if callable(nieuw) else nieuw, t, count=1, flags=fl); assert n == 1, pat[:80]
    een(r'<!--ww:formule-->.*?<!--/ww:formule-->', '<!--ww:formule-->' + THEORIE + '<!--/ww:formule-->')
    for nr in ('3', '5', '7', '9'):
        een(r'<div class="oef" [^>]*>\s*<div class="titel"><span class="nr">%s</span>.*?\n?</div></div>\s*</div>' % nr, NIEUW[nr])
    een(r'<div class="oef" [^>]*>\s*<div class="titel"><span class="nr">10</span>.*?<!--/ww:oef-->', NIEUW['10'] + NIEUW['11'] + '<!--/ww:oef-->')
    t = re.sub(r'<table class="vb grid">(?=<tr[^>]*><th[^>]*>Rooster</th>)', '<table class="vb grid" data-kol="20 30 23 27">', t)
    if 'opl_ww3:' not in t: een(r'(  opl_ww2: false,[^\n]*\n)', lambda m: m[1] + m[1].replace('opl_ww2', 'opl_ww3'))
    if 'systematische naam</b> van' not in t:
        een(r'(<li>de <b>chemische formule</b> van een binaire stof opstellen)\.</li></ul>', lambda m: m[1] + ';</li><li>de <b>systematische naam</b> van een binaire stof vormen uit de formule, en omgekeerd;</li><li>uitleggen of een atoombinding <b>polair</b> of <b>apolair</b> is.</li></ul>')
        een(r'(<li>☐ Ik kan de <b>chemische formule</b> van een binaire stof opstellen\..*?</li>)', lambda m: m[1] + ''.join(f'<li>☐ Ik kan {x}.<!--route--><span class="route"></span><!--/route--></li>' for x in ('de <b>systematische naam</b> van een binaire stof vormen uit de formule, en omgekeerd', 'uitleggen of een atoombinding <b>polair</b> of <b>apolair</b> is')))
        een(r'(<p><b>Metaalbinding</b> \(metaal\): positieve metaalionen.*?</p>)<!--/kern-->', lambda m: m[1] + ' <p><b>Polair</b>: verschil in EN 0,5 of meer. <b>Apolair</b>: kleiner dan 0,5.</p> <p><b>Oxidatiegetal</b>: +I (Ia), +II (IIa), +III (IIIa), −II (VIa), −I (VIIa).</p> <p><b>Naam van een binaire stof</b>: eerste element, dan het tweede met <b>-ide</b>. Telwoorden: di 2, tri 3, tetra 4.</p><!--/kern-->')
        rij = lambda a, b: f'<tr><th style="text-align:left;white-space:nowrap">{a}</th><td>{b}</td></tr>'
        een(r'(<tr><th[^>]*>gemeenschappelijk elektronenpaar</th><td>.*?</td></tr>)', lambda m: m[1] + rij('polaire atoombinding', 'atoombinding waarbij één atoom harder aan het elektronenpaar trekt') + rij('apolaire atoombinding', 'atoombinding waarbij de atomen (bijna) even hard trekken') + rij('oxidatiegetal', 'zegt hoeveel elektronen een atoom afgeeft (+) of opneemt (−)') + rij('binaire stof', 'stof uit twee soorten atomen, bv. CaCl₂') + rij('systematische naam', 'naam die zegt welke elementen er zijn en hoeveel, bv. calciumdichloride'))
        een(r'2\. Is H₂ een covalente verbinding\?', '2. Hoe heet Na₂S? Leg uit hoe je aan de naam komt.')
        een(r'<span class="stap">2</span> Nee, H₂ is een enkelvoudige stof, maar er zit wel een atoombinding in\.', '<span class="stap">2</span> Dinatriumsulfide. De index 2 bij natrium geeft di, en zwavel wordt sulfide.')
        een(r'(<span class="wb">Hoeveel elektronen in een gemeenschappelijk elektronenpaar\?</span> <span class="antw">→ 2</span></li>)', lambda m: m[1] + '<li><span class="wb">MgCl₂: naam?</span> <span class="antw">→ magnesiumdichloride</span> <span class="fout">(fout: magnesiumdichloor)</span></li><li><span class="wb">Zwavel als tweede element: hoe eindigt de naam?</span> <span class="antw">→ sulfide</span></li>')
        t = t.replace('Je hebt calciumchloride (CaCl₂)', 'Je hebt calciumdichloride (CaCl₂)')
    t = re.sub(r'<style id="bindingen-css">.*?</style>', '', t); t = t.replace('</head>', '<style id="bindingen-css">.oef .tekst table.vb.grid{border-collapse:collapse}.oef .tekst table.vb.grid :is(td,th){border:1px solid #94a3b8;padding:5px 8px}.oef figure.figuur,.oef figure.oplfig{overflow-x:auto}@media(max-width:600px){table.vb.grid{display:block;overflow-x:auto;max-width:100%}.oef figure svg{min-width:560px}.oef .tekst table.vb.grid{font-size:.88em}}</style></head>', 1)
    P.write_text(t, encoding='utf-8')
if __name__ == '__main__': main(); print('chemische bindingen 3ASO bijgewerkt')
