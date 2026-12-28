# Cursus fysica 3NW · Thema 2 Krachten · Hoofdstuk 7 Krachtmoment (7.1 moment van een kracht, 7.2 statisch evenwicht).
# Wordt uitgevoerd aan het einde van nw3_krachten2.py (zelfde naamruimte: pagina, svg, t, pijl, punt, label, rooster, doos, HK, oef_fig, oef ...).
import math
D7 = lambda idee, vb, test, wb, letop=None, **kw: dict(idee=idee, vb=vb, test=test, wb=wb, letop=letop, **kw)
GRIJS7 = '#64748b'
def vec(x1, y1, x2, y2, k): return pijl(x1, y1, x2, y2, k, 2.5)          # vectoren: dunne lijn
def lijn7(x1, y1, x2, y2, k=INK, b=2, dash=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{k}" stroke-width="{b}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def draaipunt(x, y): return f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{INK}" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="2.5" fill="{INK}"/>'
def maat(x1, y1, x2, y2, s, k=G, boven=True):
    """maatpijl met tekst (krachtarm)"""
    o = lijn7(x1, y1, x2, y2, k, 1.8)
    for (a, b) in ((x1, y1), (x2, y2)):
        dx, dy = (y2 - y1), -(x2 - x1); L = math.hypot(dx, dy) or 1
        o += lijn7(a - 6 * dx / L, b - 6 * dy / L, a + 6 * dx / L, b + 6 * dy / L, k, 1.8)
    return o + t((x1 + x2) / 2, (y1 + y2) / 2 + (-8 if boven else 20), s, k, 'middle', 14)

# ---------------- figuren
def schema_hefboom(soort):
    """A: draaipunt tussen; B: last tussen; C: uitgeoefende kracht tussen"""
    w, h = 200, 150; y = 75; x1, x2 = 20, 180
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + f'<rect x="{x1}" y="{y-5}" width="{x2-x1}" height="10" rx="3" fill="#cbd5e1" stroke="{INK}" stroke-width="1.5"/>'
    dp, last, kr = {'A': (70, 20, 175), 'B': (25, 90, 175), 'C': (25, 175, 90)}[soort]
    o += f'<path d="M{dp},{y+5} l-12,22 l24,0z" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    o += vec(last, y - 5, last, y + 45, R) if soort != 'A' else vec(last, y + 5, last, y + 50, R)
    if soort == 'A': o += vec(kr, y - 50, kr, y - 5, B)
    else: o += vec(kr, y + 50, kr, y + 5, B)
    o += t(last, y + 66 if soort == 'A' else y + 62, 'last', R, 'middle', 12) + t(kr, y - 56 if soort == 'A' else y + 66, 'kracht', B, 'middle', 12)
    o += t(10, 16, soort, INK, 'start', 16)
    return f'<g>{o}</g>'
def schema_rij():
    o = ''.join(f'<g transform="translate({i*210},0)">{schema_hefboom(s_)}</g>' for i, s_ in enumerate('ABC'))
    return svg(o, 620, 150)

def sleutel(hoek=90, opl=True, r_txt='r = 0,25 m', F_hok=4):
    """steeksleutel vanaf de bout (draaipunt) naar rechts; kracht op het uiteinde onder hoek α met de sleutel"""
    w, h = 600, 300
    X0, Y0, L = 120, 110, 320
    o = rooster(w, h) + f'<path d="M{X0-22},{Y0-16} h22 v-10 h18 v52 h-18 v-10 h-22 z" fill="#cbd5e1" stroke="{INK}" stroke-width="1.5"/>'
    o += f'<rect x="{X0}" y="{Y0-9}" width="{L+20}" height="18" rx="9" fill="#94a3b8" stroke="{INK}" stroke-width="1.5"/>' + draaipunt(X0, Y0)
    xa, ya = X0 + L, Y0
    o += punt(xa, ya, INK, 4)
    a = math.radians(hoek)
    fx, fy = xa - math.cos(a) * F_hok * HK, ya + math.sin(a) * F_hok * HK      # kracht naar beneden, schuin naar links bij hoek < 90°
    o += vec(xa, ya, fx, fy, B) + label(fx + 8, fy + 4, 'F', '', B)
    if opl:
        if hoek == 90:
            o += maat(X0, Y0 + 40, xa, Y0 + 40, r_txt, G, False)
        else:
            # werklijn en loodrechte afstand
            ux, uy = (fx - xa), (fy - ya); Lw = math.hypot(ux, uy); ux, uy = ux / Lw, uy / Lw
            o += lijn7(xa - ux * 260, ya - uy * 260, xa + ux * 160, ya + uy * 160, GRIJS7, 1.5, '6 4')
            s_ = (X0 - xa) * ux + (Y0 - ya) * uy; px, py = xa + s_ * ux, ya + s_ * uy
            o += maat(X0, Y0, px, py, 'krachtarm', G) + t(xa - 6, ya - 18, 'α', INK, 'middle', 14)
    return svg(o, w, h)

def hefboom(links, rechts, opl=False, w=640, h=300, dp=320, schaal=10):
    """lat met draaipunt; links/rechts = lijst (afstand in hokjes, massa kg); F_G = m · 10 N/kg op het ophangpunt"""
    Y = 90
    o = rooster(w, h) + f'<rect x="{dp - 10*HK - 10}" y="{Y-6}" width="{20*HK + 20}" height="12" rx="3" fill="#d6b88f" stroke="#7c2d12" stroke-width="1.5"/>'
    o += f'<path d="M{dp},{Y+6} l-18,34 h36 z" fill="#94a3b8" stroke="{INK}" stroke-width="1.5"/>' + draaipunt(dp, Y)
    for zijde, lst in ((-1, links), (1, rechts)):
        for d, m in lst:
            x = dp + zijde * d * HK
            o += lijn7(x, Y + 6, x, Y + 60, INK, 1.5) + f'<rect x="{x-16}" y="{Y+60}" width="32" height="34" rx="4" fill="#475569"/>' + t(x, Y + 82, f'{m} kg', '#fff', 'middle', 11)
            o += punt(x, Y, INK, 4)
            if opl:
                n = m * 10 / schaal
                o += vec(x, Y, x, Y + n * HK, R) + label(x + 6, Y + n * HK - 4, 'F', 'G', R)
                o += maat(dp, Y - 26 - (10 if zijde < 0 else 0), x, Y - 26 - (10 if zijde < 0 else 0), f'{d * 0.1:.1f} m'.replace('.', ','), G)
    return svg(o, w, h)

def kast(hoek, w=300, h=260, titel=''):
    """kast kantelt rond de rechteronderhoek; verticale lijn door Z"""
    a = math.radians(hoek); P = (190, 220); B_, H_ = 70, 150
    def rot(x, y):  # (x,y) relatief tov kantelhoek, kast staat links van P
        return P[0] + x * math.cos(a) + y * math.sin(a), P[1] - (-x * math.sin(a) + y * math.cos(a))
    pts = [rot(0, 0), rot(-B_, 0), rot(-B_, H_), rot(0, H_)]
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + lijn7(10, 220, w - 10, 220, INK, 2)
    o += '<polygon points="' + ' '.join(f'{x:.0f},{y:.0f}' for x, y in pts) + '" fill="#e7c9a9" stroke="#7c2d12" stroke-width="2"/>'
    zx, zy = rot(-B_ / 2, H_ / 2)
    o += punt(zx, zy, INK, 5) + t(zx - 12, zy - 6, 'Z', INK, 'end', 14) + lijn7(zx, zy, zx, 220, R, 2, '6 4')
    o += punt(P[0], P[1], G, 5) + t(P[0] + 8, 238, 'kantelpunt', G, 'start', 12)
    if titel: o += t(w / 2, 254, titel, INK, 'middle', 13)
    return svg(o, w, h)
def kasten():
    st = '<svg style="width:100%;height:auto" '
    vakjes = [kast(hk, titel=ti).replace('<svg ', st, 1) for hk, ti in ((12, 'de lijn valt binnen het steunvlak: terug'), (34, 'de lijn valt erbuiten: de kast valt om'))]
    return '<div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center">' + ''.join('<div style="flex:1;min-width:220px;max-width:300px">' + v + '</div>' for v in vakjes) + '</div>'

def deur(opl=False):
    """bovenaanzicht van een deur met scharnier; kracht schuin op de klink"""
    o = rooster(600, 260) + f'<rect x="80" y="110" width="420" height="16" fill="#d6b88f" stroke="#7c2d12" stroke-width="1.5"/>' + draaipunt(80, 118) + t(80, 150, 'scharnier', INK, 'middle', 12)
    o += punt(460, 118, INK, 4) + t(460, 100, 'klink', INK, 'middle', 12)
    o += vec(460, 118, 460 - 1 * HK, 118 + 4 * HK, B) + label(436, 210, 'F', '', B, 'end')
    if opl:
        ux, uy = -1 / math.sqrt(17), 4 / math.sqrt(17)
        o += lijn7(460 - ux * 120, 118 - uy * 120, 460 + ux * 160, 118 + uy * 160, GRIJS7, 1.5, '6 4')
        s_ = (80 - 460) * ux + (118 - 118) * uy; px, py = 460 + s_ * ux, 118 + s_ * uy
        o += maat(80, 118, px, py, 'krachtarm', G)
    return svg(o, 600, 260)

# ---------------- delen
km1 = f'''<p>Je draait een bout los met een sleutel. Hoe sterk een kracht doet <b>draaien</b>, hangt niet alleen af van de kracht. Ook de plaats en de richting van de kracht tellen.</p>
{kader('Definities', '<ul><li>Een <b>hefboom</b> is een staaf die kan draaien rond een <b>draaipunt</b>.</li><li>De <b>krachtarm r</b> is de <b>loodrechte afstand</b> van het draaipunt tot de <b>werklijn</b> van de kracht.</li><li>Het <b>krachtmoment M</b> is het product van de kracht en de krachtarm. Het bepaalt het draaieffect. Eenheid: <b>N · m</b>.</li></ul>')}
{kader('Formules', '<p>M = F · r&emsp;(F loodrecht op de hefboom)&emsp;&emsp;M = F · r · sin α&emsp;(F onder een hoek α)</p><p>Omvormen: F = M / r&emsp;&emsp;r = M / F</p>')}
{figuur(sleutel(90), 'De kracht staat loodrecht op de sleutel: de krachtarm is de lengte van de sleutel.')}
{figuur(sleutel(55), 'Een schuine kracht: de krachtarm is de loodrechte afstand van het draaipunt tot de werklijn (stippellijn). Hij is korter, dus het moment is kleiner.')}
<p>Voorbeelden van hefbomen: een wip, een schaar, een flesopener, een deurklink, een kruiwagen, een steeksleutel. Met een <b>lange krachtarm</b> heb je een <b>kleinere kracht</b> nodig voor hetzelfde moment.</p>
{tool('krachten.html#km1', 'Draai de bout los in de tool')}'''
km2 = f'''<p>Een kracht kan een voorwerp <b>in wijzerzin</b> of <b>tegen wijzerzin</b> doen draaien. Het <b>resulterend moment</b> bepaalt welke draaibeweging het voorwerp maakt.</p>
{kader('Momentenbalans', '<p>Een voorwerp draait niet (het is in evenwicht) als de som van de momenten in wijzerzin gelijk is aan de som van de momenten tegen wijzerzin:</p><p>M<sub>tegen wijzerzin</sub> = M<sub>wijzerzin</sub>&emsp;&emsp;F<sub>1</sub> · r<sub>1</sub> = F<sub>2</sub> · r<sub>2</sub></p>')}
{figuur(hefboom([(6, 2)], [(4, 3)], True), 'Links: 20 N op 0,6 m geeft 12 N · m tegen wijzerzin. Rechts: 30 N op 0,4 m geeft 12 N · m in wijzerzin. De lat is in evenwicht. (Schaal: 1 hokje ≙ 10 N.)')}
<p>Is één kant groter, dan draait de lat naar die kant. Het gewicht F<sub>G</sub> van een massa werkt op de lat, in het ophangpunt.</p>
{tool('krachten.html#km3', 'Breng de wip in evenwicht in de tool')}
{denk('denk_1', 'Een kind van 20 kg zit op 2,0 m van het draaipunt van een wip. Waar moet een kind van 40 kg zitten voor evenwicht?', [
  ('Balans', 'F<sub>1</sub> · r<sub>1</sub> = F<sub>2</sub> · r<sub>2</sub>; g staat aan beide kanten en valt weg.'), ('Rekenen', '20 kg · 2,0 m = 40 kg · r<sub>2</sub> → r<sub>2</sub> = 1,0 m')], 'Op 1,0 m: dubbel zo zwaar, half zo ver.')}'''
km3 = f'''{kader('Stabiel en labiel evenwicht', '<ul><li>Het <b>steunpunt</b> of het <b>steunvlak</b> is waar het lichaam op rust.</li><li><b>Stabiel evenwicht</b>: duw je het lichaam een beetje uit evenwicht, dan keert het terug.</li><li><b>Labiel evenwicht</b>: duw je het een beetje, dan valt het verder weg.</li></ul>')}
{kasten()}
<p>Volg de <b>verticale lijn door het zwaartepunt Z</b>. Valt die lijn <b>binnen het steunvlak</b>, dan valt het lichaam terug. Valt ze <b>erbuiten</b>, dan valt het om: de zwaartekracht maakt dan een moment rond het kantelpunt.</p>
{kader('Stabiliteit vergroten', '<p>Een lichaam staat stabieler als het <b>zwaartepunt lager</b> ligt en het <b>steunvlak groter</b> is.</p><p>Voorbeelden: zware spullen onderaan in een kast, je voeten uit elkaar in de tram, een brede voet onder een lamp.</p>')}
<p><b>Uitbreiding.</b> Een lichaam is pas helemaal in evenwicht als het niet verschuift én niet draait: de vectoriële som van de krachten is nul, én de som van de momenten is nul.</p>
{tool('krachten.html#ev1', 'Kantel de kast in de tool')}'''

k7_oef = [
 oef('opl_x', 0, 'Hefbomen in het dagelijks leven', 'Bij een hefboom werken een <b>last</b> en een <b>uitgeoefende kracht</b> (de kracht die jij uitoefent). Je ziet drie schema’s: het draaipunt, de last of de uitgeoefende kracht ligt in het midden.' + figuur(schema_rij(), 'A: draaipunt in het midden · B: last in het midden · C: uitgeoefende kracht in het midden') + 'Neem de tabel over. Noteer bij elk voorbeeld waar het draaipunt, de last en de uitgeoefende kracht liggen, welk schema past, en of je wint of verliest aan kracht. Leg uit met de krachtarmen.<ol class="deelvragen" type="a"><li>Een koevoet tilt een zware steen op. De koevoet steunt vlak bij de steen.</li><li>Een kruiwagen met zand.</li><li>Een notenkraker.</li><li>Een pincet.</li><li>Een schaar die karton knipt, dicht bij het scharnier.</li><li>Je onderarm tilt een boek. De biceps trekt aan de onderarm, net voor de elleboog.</li></ol>', [
   ('a', 'draaipunt: het steunpunt; last: de steen; kracht: jouw hand aan het andere uiteinde → A. Je wint aan kracht: de krachtarm van je hand is veel groter dan die van de steen.'),
   ('b', 'draaipunt: de as van het wiel; last: het zand in het midden; kracht: je handen aan de handvatten → B. Je wint aan kracht.'),
   ('c', 'draaipunt: het scharnier; last: de noot in het midden; kracht: je hand aan de uiteinden → B. Je wint aan kracht.'),
   ('d', 'draaipunt: het scharnier achteraan; kracht: je vingers in het midden; last: aan de punt → C. Je verliest aan kracht, maar je kan heel precies werken.'),
   ('e', 'draaipunt: het scharnier; last: het karton; kracht: je hand aan de handvatten → A. Je wint aan kracht, want het karton zit dicht bij het scharnier.'),
   ('f', 'draaipunt: de elleboog; kracht: de biceps, dicht bij de elleboog; last: het boek in je hand → C. Je verliest aan kracht: de biceps moet veel harder trekken dan het gewicht van het boek. Je hand beweegt wel veel verder dan de spier.')],
   'Je wint aan kracht als de krachtarm van de uitgeoefende kracht groter is dan de krachtarm van de last.'),
 oef_fig('opl_x', 0, 'Tekenen: is de lat in evenwicht?', 'Aan een lat hangen twee massa’s (zwaarteveldsterkte: 10 N/kg). Teken het gewicht F<sub>G</sub> van elke massa op de lat, in het ophangpunt. Schaal: 1 hokje ≙ 10 N. Duid de krachtarmen aan. Is de lat in evenwicht? Zo niet: naar welke kant draait ze?',
   hefboom([(8, 3)], [(5, 4)]), [('F<sub>G</sub>', 'links 30 N (3 hokjes), rechts 40 N (4 hokjes), naar beneden vanuit de ophangpunten'), ('Krachtarmen', 'links 0,8 m, rechts 0,5 m (1 hokje = 0,1 m)'),
    ('Momenten', 'links 30 N · 0,8 m = 24 N · m tegen wijzerzin; rechts 40 N · 0,5 m = 20 N · m in wijzerzin')], 'Niet in evenwicht: de lat draait tegen wijzerzin (links zakt).', hefboom([(8, 3)], [(5, 4)], True)),
 oef_fig('opl_x', 0, 'Tekenen: de krachtarm bij een deur', 'Je duwt schuin op de klink van een deur (bovenaanzicht). Teken de werklijn van de kracht en de krachtarm. Is het moment groter of kleiner dan wanneer je loodrecht duwt?', deur(),
   [('Werklijn', 'verleng de pijl in beide richtingen (stippellijn)'), ('Krachtarm', 'de loodrechte afstand van het scharnier tot de werklijn'), ('Vergelijken', 'korter dan de afstand tot de klink: het moment is kleiner')],
   'Duw loodrecht op de deur: dan is de krachtarm het grootst.', deur(True)),
 oef('opl_x', 0, 'Rekenen: een bout losdraaien', '<ol class="deelvragen" type="a"><li>Je duwt met 80 N loodrecht op een sleutel van 0,25 m. Bereken het krachtmoment.</li><li>Er is 30 N · m nodig. Hoeveel kracht moet je loodrecht uitoefenen op een sleutel van 0,40 m?</li><li>Je duwt met 120 N onder een hoek van 60° op een sleutel van 0,25 m. Bereken het krachtmoment.</li></ol>', [
   ('a', 'M = F · r = 80 N · 0,25 m = 20 N · m'), ('b', 'F = M / r = 30 N · m / 0,40 m = 75 N'), ('c', 'M = F · r · sin α = 120 N · 0,25 m · sin 60° = 25,98 N · m'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 25,98 N · m ≈ 26 N · m')], 'Een langere sleutel vraagt minder kracht.'),
 oef('opl_x', 0, 'Rekenen: de wip', 'Op een wip zit Rayan (30 kg) op 1,5 m van het draaipunt. Lina (45 kg) gaat aan de andere kant zitten. Op welke afstand moet ze zitten voor evenwicht?', [
   ('Balans', 'm<sub>1</sub> · g · r<sub>1</sub> = m<sub>2</sub> · g · r<sub>2</sub>; g valt weg'), ('Rekenen', 'r<sub>2</sub> = 30 kg · 1,5 m / 45 kg = 1,0 m')], 'Lina zit op 1,0 m.'),
 oef('opl_x', 0, 'Rekenen: twee kinderen aan één kant', 'Op een wip zitten links Sara (30 kg) op 1,5 m van het draaipunt en haar broer (20 kg) op 0,50 m. Rechts gaat haar vader (50 kg) zitten. Op welke afstand van het draaipunt moet hij zitten voor evenwicht? Schrijf eerst de momentenbalans in letters.', [
   ('Momenten links', 'beide kinderen doen de wip tegen wijzerzin draaien: m<sub>1</sub> · g · r<sub>1</sub> + m<sub>2</sub> · g · r<sub>2</sub>'),
   ('Balans', 'm<sub>1</sub> · g · r<sub>1</sub> + m<sub>2</sub> · g · r<sub>2</sub> = m<sub>3</sub> · g · r<sub>3</sub>: g staat in elke term en valt weg'),
   ('Letters', 'r<sub>3</sub> = (m<sub>1</sub> · r<sub>1</sub> + m<sub>2</sub> · r<sub>2</sub>) / m<sub>3</sub>'), ('Getallen', 'r<sub>3</sub> = (30 kg · 1,5 m + 20 kg · 0,50 m) / 50 kg = 55 kg · m / 50 kg = 1,1 m')], 'De vader zit op 1,1 m van het draaipunt.'),
 oef('opl_x', 0, 'Rekenen: waar duw je op de deur?', 'Om een zware deur te openen, is een moment van 12 N · m nodig.<ol class="deelvragen" type="a"><li>Je duwt loodrecht op de deur met 30 N. Op welke afstand van het scharnier moet je minstens duwen?</li><li>Een kind duwt loodrecht met maar 8,0 N. De deur is 0,90 m breed. Lukt het? Leg uit.</li></ol>', [
   ('a', 'r = M / F = 12 N · m / 30 N = 0,40 m'), ('b', 'r = M / F = 12 N · m / 8,0 N = 1,5 m: dat is breder dan de deur. Het kind kan de deur niet openen, ook niet aan de klink.')], 'a) minstens 0,40 m · b) nee: de nodige krachtarm is groter dan de deur.'),
 oef('opl_x', 0, 'Rekenen: een kracht onder een hoek', 'Je trekt met een touw aan het uiteinde van een slagboom van 1,2 m. Je trekt met 50 N, onder een hoek van 30° met de slagboom.<ol class="deelvragen" type="a"><li>Bereken het moment van je kracht.</li><li>Hoe groot moet een kracht loodrecht op de slagboom zijn voor hetzelfde moment?</li><li>Onder welke hoek moet je trekken voor het grootste moment? Leg uit.</li></ol>', [
   ('a', 'M = F · r · sin α = 50 N · 1,2 m · sin 30° = 30 N · m'), ('b', 'F = M / r = 30 N · m / 1,2 m = 25 N'), ('c', 'onder 90°: dan is sin α = 1 en de krachtarm het grootst.')], 'Schuin trekken geeft een kleiner moment dan loodrecht trekken.'),
 oef('opl_x', 0, 'Stabiel of labiel?', '<ol class="deelvragen" type="a"><li>Een potlood dat op zijn punt staat.</li><li>Een schommel die stilhangt.</li><li>Een lege, hoge boekenkast of dezelfde kast met zware boeken onderaan: welke is stabieler?</li><li>Waarom sta je in een rijdende tram met je voeten uit elkaar?</li></ol>', [
   ('a', 'labiel: een klein duwtje en het valt'), ('b', 'stabiel: hij keert terug'), ('c', 'de kast met boeken onderaan: het zwaartepunt ligt lager'), ('d', 'je steunvlak wordt groter: je staat stabieler')], 'Laag zwaartepunt en groot steunvlak = stabiel.'),
 oef('opl_x', 0, 'Redeneren: een schaar', 'Waarom knip je karton makkelijker dicht bij het scharnier van de schaar dan aan de punt?', [
   ('Moment', 'Je hand maakt een vast moment: F<sub>hand</sub> · r<sub>hand</sub>.'), ('Karton', 'Dicht bij het scharnier is de krachtarm van het karton klein: de kracht op het karton is dan groot.')],
   'Kleine krachtarm aan de kant van het karton = grote kracht op het karton.')]
k7_sam = '''<p><b>Hefboom</b>: staaf die draait rond een draaipunt. <b>Krachtarm r</b>: loodrechte afstand van het draaipunt tot de werklijn. <b>Krachtmoment</b> M = F · r (of F · r · sin α), in N · m.</p>
<p><b>Momentenbalans</b>: geen draaiing als M<sub>tegen wijzerzin</sub> = M<sub>wijzerzin</sub>. Het resulterend moment bepaalt de draaizin.</p>
<p><b>Stabiel</b> evenwicht: het lichaam keert terug. <b>Labiel</b>: het valt verder weg. Valt de verticale lijn door Z buiten het steunvlak, dan valt het om. Stabieler: laag zwaartepunt, groot steunvlak.</p>'''
C7 = dict(delen=[
 D7('Hoe sterk een kracht doet draaien, hangt af van de kracht én van de krachtarm: de loodrechte afstand tot het draaipunt.',
   ('Een bout losdraaien', 'Je duwt met 150 N loodrecht op het uiteinde van een sleutel van 0,20 m. Hoe groot is het krachtmoment?',
    [('Krachtarm', 'de kracht staat loodrecht op de sleutel: r = 0,20 m, de lengte van de sleutel.'), ('Formule', 'M = F · r.'), ('Rekenen', 'M = 150 N · 0,20 m = 30 N · m.')]),
   [('Waarom gaat een deur moeilijk open als je vlak bij het scharnier duwt?', 'De krachtarm is klein, dus het moment is klein.'), ('Je duwt met 30 N loodrecht op een deur, op 0,80 m van het scharnier. Bereken het moment van die kracht.', 'M = F · r = 30 N · 0,80 m = 24 N · m.')],
   ([('Wat is een werklijn?', 'de rechte waarop de kracht ligt')], [('Eenheid van krachtmoment?', 'N · m'), ('Dubbele krachtarm: moment?', 'dubbel', 'half')], [('M = …', 'F · r')]),
   'De krachtarm is de <b>loodrechte</b> afstand tot de <b>werklijn</b>, niet zomaar de afstand tot het aangrijpingspunt.'),
 D7('Een voorwerp draait niet als de momenten in wijzerzin en tegen wijzerzin even groot zijn.',
   ('Een balans', 'Links hangt 2,0 kg op 0,30 m van het draaipunt. Rechts hangt 1,5 kg. Waar moet die hangen voor evenwicht?',
    [('Draaizin', 'links: tegen wijzerzin, rechts: in wijzerzin.'), ('Balans', 'F<sub>1</sub> · r<sub>1</sub> = F<sub>2</sub> · r<sub>2</sub>: 2,0 kg · 9,81 N/kg · 0,30 m = 1,5 kg · 9,81 N/kg · r<sub>2</sub>.'), ('Rekenen', 'r<sub>2</sub> = 2,0 kg · 0,30 m / 1,5 kg = 0,40 m, want g valt weg.')]),
   [('Wanneer draait een wip naar links?', 'Als het moment tegen wijzerzin groter is dan het moment in wijzerzin.'), ('Op een wip zit links een kind van 30 kg op 1,6 m van het draaipunt. Waar moet een kind van 40 kg rechts zitten voor evenwicht?', 'Momentenbalans: 30 · 1,6 = 40 · r, dus r = 1,2 m.')],
   ([('F<sub>z</sub> van 2 kg (zwaarteveldsterkte: 10 N/kg)?', '20 N')], [('20 N op 0,5 m tegen 10 N op … voor evenwicht?', '1,0 m'), ('Groter moment links: draaizin?', 'tegen wijzerzin')], [('Momentenbalans = …', 'M<sub>tegen wijzerzin</sub> = M<sub>wijzerzin</sub>')]),
   'Vergelijk <b>momenten</b>, niet krachten. Een kleine kracht ver weg kan een grote kracht dichtbij in evenwicht houden.'),
 D7('Valt de verticale lijn door het zwaartepunt binnen het steunvlak, dan blijft een lichaam staan. Hoe lager het zwaartepunt en hoe breder het steunvlak, hoe stabieler.',
   ('Een volle bus', 'Waarom mag een dubbeldekbus bovenaan geen zware lading vervoeren?',
    [('Zwaartepunt', 'zware lading boven brengt het zwaartepunt hoger.'), ('Kantelen', 'in een bocht helt de bus; de verticale lijn door Z valt dan sneller buiten het steunvlak.'), ('Besluit', 'de bus wordt minder stabiel en kan omvallen.')]),
   [('Wat is het verschil tussen stabiel en labiel evenwicht?', 'Stabiel: het lichaam keert terug na een duwtje. Labiel: het valt verder weg.'), ('Noem twee manieren om een lichaam stabieler te maken.', 'Het zwaartepunt lager leggen en het steunvlak groter maken.')],
   ([('Wat is het zwaartepunt?', 'het aangrijpingspunt van de zwaartekracht')], [('Lijn door Z buiten het steunvlak?', 'valt om', 'valt terug'), ('Breder steunvlak: stabieler?', 'ja')], [('Labiel = …', 'na een duwtje valt het verder weg')]))],
 uitd=[('Uitdaging · De kruiwagen', 'In een kruiwagen ligt 60 kg zand. Het zwaartepunt van het zand ligt 0,40 m achter de as van het wiel. Je tilt aan de handvatten, 1,2 m achter de as. Hoeveel kracht moet je naar boven uitoefenen? Waarom is een kruiwagen handig?',
        [('Draaipunt', 'de as van het wiel'), ('Momenten', 'zand: 60 · 9,81 · 0,40 = 235 N · m; jij: F · 1,2 m'), ('Balans', 'F = 235 N · m / 1,2 m = 196 N ≈ 2,0 · 10² N'), ('Handig', 'je tilt maar een derde van het gewicht van het zand, dankzij je lange krachtarm')],
        'Ongeveer 2,0 · 10² N.', 'Zoek eerst het draaipunt. Bepaal dan de krachtarm van elke kracht. Stel tot slot de momentenbalans op.'),
       ('Uitdaging · De bouwkraan', 'Een bouwkraan heft een last van 1000 kg op 20 m van de toren. Aan de andere kant hangt een tegengewicht op 5,0 m. Hoe zwaar moet het tegengewicht zijn? Waarom staat de kraan op een brede, zware voet?',
        [('Balans', 'm · 5,0 m = 1000 kg · 20 m → m = 4000 kg'), ('Voet', 'een groot steunvlak en een laag zwaartepunt: de verticale lijn door Z blijft binnen het steunvlak, ook als de last schommelt')],
        'Een tegengewicht van 4000 kg.', 'Gebruik de momentenbalans en wat je weet over stabiliteit.'),
       ('Uitdaging · Fietsen', 'Je duwt met 300 N verticaal op de trapper (trapperarm 0,17 m). Bereken het moment als de trapper horizontaal staat, en als hij 30° onder de horizontale staat. Waarom trap je bijna niets als de trapper helemaal onderaan staat?',
        [('Horizontaal', 'M = 300 N · 0,17 m = 51 N · m'), ('30° lager', 'de hoek tussen kracht en trapperarm is 60°: M = 300 N · 0,17 m · sin 60° = 44,17 N · m'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 44,17 N · m ≈ 44 N · m'), ('Onderaan', 'de werklijn gaat door de as: de krachtarm is 0, het moment ook')],
        'Het moment is het grootst als de trapper horizontaal staat.', None)],
 begrip=[('hefboom', 'staaf die kan draaien rond een draaipunt'), ('draaipunt', 'punt waarrond een voorwerp draait'), ('werklijn', 'rechte waarop een kracht ligt'),
         ('krachtarm', 'loodrechte afstand van het draaipunt tot de werklijn'), ('krachtmoment', 'M = F · r; draaieffect van een kracht (N · m)'),
         ('momentenbalans', 'M<sub>tegen wijzerzin</sub> = M<sub>wijzerzin</sub>: het voorwerp draait niet'), ('steunpunt / steunvlak', 'waar een lichaam op rust'),
         ('stabiel evenwicht', 'na een duwtje keert het lichaam terug'), ('labiel evenwicht', 'na een duwtje valt het lichaam verder weg')])
k7_LD = ('<p>Na dit hoofdstuk kan je:</p><ul class="doelen">' + ''.join(f'<li>{x}</li>' for x in [
    'het concept <b>hefboom</b> uitleggen, voorbeelden geven en de kracht en de <b>krachtarm</b> aanduiden;', 'uitleggen wat het <b>moment</b> van een kracht is en wanneer een lichaam in evenwicht is;',
    'met het <b>resulterend moment</b> uitleggen en schetsen welke draaibeweging een lichaam maakt;', 'M = F · r en M = F · r · sin α gebruiken en omvormen;',
    'de <b>momentenbalans</b> toelichten en er een kracht of krachtarm mee berekenen;', 'met het zwaartepunt en het steunpunt het verschil uitleggen tussen <b>stabiel</b> en <b>labiel</b> evenwicht;',
    'het steunpunt of steunvlak tekenen en de factoren geven die de <b>stabiliteit</b> vergroten.']) + '</ul>')
k7_VK = ('<p>Dit moet je al kennen. Twijfel je? Herhaal het dan eerst.</p><ul><li>Een kracht als <b>vector</b> tekenen op schaal, met de <b>werklijn</b>.</li><li><b>Zwaartekracht</b> F<sub>z</sub> = m · g in het <b>zwaartepunt</b>; het <b>gewicht</b> F<sub>G</sub> werkt op de steun of het ophangpunt (hoofdstuk 4).</li>'
         '<li>De <b>resulterende kracht</b> en evenwicht van krachten (hoofdstuk 2 en 3).</li><li><b>sin α</b> met je rekenmachine (wiskunde).</li><li>Een formule omvormen.</li></ul>')
k7_oefs = ('<p>Maak deze oefeningen <b>op papier</b>. Tekenoefeningen maak je op de figuur of op ruitjespapier, met een lat en een potlood. De oplossingen verschijnen hier nadat we de oefeningen in de les besproken hebben.</p>'
           '<p><button class="knop licht" data-print="oef">🖨 Druk de oefeningen af</button></p>' + ''.join(k7_oef))
_n7 = [0]
def _nr7(m):
    _n7[0] += 1; return f'<div class="oef" data-vrij="opl_{_n7[0]}">' + m.group(1) + f'<span class="nr">{_n7[0]}</span>'
k7_oefs = re.sub(r'<div class="oef" data-vrij="opl_\w+">(\s*<div class="titel">)<span class="nr">\d+</span>', _nr7, k7_oefs) + tool('krachten.html#oef', 'Oefen verder in de tool')
pagina('cursus-krachtmoment.html', 'Fysica 3de jaar · Thema 2 Krachten · Hoofdstuk 7', 'Krachtmoment',
       'Werk dit hoofdstuk samen met de tool <a href="krachten.html#km1">Krachten</a> (Krachtmoment). Oefeningen maak je op papier. De oplossingen staan online, zodra ze in de les besproken zijn.',
       k7_LD, k7_VK, [('Moment van een kracht', km1), ('Draaizin en momentenbalans', km2), ('Statisch evenwicht', km3)], k7_oefs, kader('Samenvatting', k7_sam), C7, eerste=False)
