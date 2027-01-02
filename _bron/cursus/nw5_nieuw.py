# Cursussen fysica 5Wet in het nieuwe formaat: Thema 1 Elektrostatica (H1-H4) en Thema 2 Gemengde schakelingen (H3).
# Gebruik:  cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/nw5_nieuw.py
# Bestaande inhoud en figuren uit ladingen_cursus.py, coulomb_cursus.py, veld_cursus.py, potentiaal_cursus.py en schakel_cursus.py
# (de oude bouw-aanroepen worden opgevangen); nieuwe inhoud in nw5_inhoud.py. Elektrostatica houdt het eigen sjabloon (sjabloon_ac.html, met nummering).
import re, sys
B_ = '/home/claude/toolswetenschappen/_bron/cursus/'
sys.path.insert(0, '/home/claude/cursus')
import bouw as BM

a = {'__name__': 'aso'}
exec(open(B_ + 'aso_krachten.py', encoding='utf-8').read().split("exec(open('/home/claude/toolswetenschappen/_bron/cursus/aso_extra.py'")[0], a)
blok, oef, kader, tool, denk, figuur = a['blok'], a['oef'], a['kader'], a['tool'], a['denk'], a['figuur']
EDI_CSS, edi, W = a['EDI_CSS'], a['edi'], a['wisbord']
svg, t, pijl, punt, label, rooster = a['svg'], a['t'], a['pijl'], a['punt'], a['label'], a['rooster']
INK, PAARS, G, ORANJE, B, R, HK, oef_fig, oplfig = a['INK'], a['PAARS'], a['G'], a['ORANJE'], a['B'], a['R'], a['HK'], a['oef_fig'], a['oplfig']
AANPAK_SCHEMA = 'maak een schets: teken de ladingen, de krachten of het veld, of het schakelschema. Kies dan de juiste formule en reken in SI-eenheden (C, m, N/C, V, Ω, A).'
AANPAK_LEES = 'de gegevens met hun eenheid en hun teken'
exec(open(B_ + 'nieuw_formaat.py', encoding='utf-8').read())
exec(open(B_ + 'nw5_inhoud.py', encoding='utf-8').read())
def fsub(x):
    if isinstance(x, str): return re.sub(r'(?<![A-Za-z])([FpVEWρURI])_((?:pot,)?[a-zA-Z]+)', r'\1<sub>\2</sub>', x)
    if isinstance(x, (list, tuple)): return type(x)(fsub(y) for y in x)
    if isinstance(x, dict): return {k: fsub(v) for k, v in x.items()}
    return x
C = fsub(C)

SJ_AC = open('/home/claude/cursus/sjabloon_ac.html', encoding='utf-8').read()
SJ_STD = BM.SJABLOON
INTRO_EXTRA = ' De oplossingen staan online, zodra ze in de les besproken zijn.'

def laad(bestand, marker='\nbouw('):
    ns = {'_BOUW': lambda *x, **k: None, '_MAAK': lambda *x, **k: ns.setdefault('_maak', x)}
    src = open(B_ + bestand, encoding='utf-8').read().replace(marker, '\n' + ('_BOUW(' if 'bouw' in marker else '_MAAK('))
    exec(src, ns)
    return ns

def hernummer(html):
    n = [0]
    def f(m):
        n[0] += 1
        return f'<div class="oef" data-vrij="opl_{n[0]}">\n  <div class="titel"><span class="nr">{n[0]}</span>'
    return re.sub(r'<div class="oef" data-vrij="opl_\w+">\s*<div class="titel"><span class="nr">\w+</span>', f, html)

def oef_opl(titel, tekst, stappen, besluit, oplossing):
    return oef('opl_x', 0, titel, tekst, stappen, besluit).replace('<div class="besluit">', oplfig(oplossing) + '<div class="besluit">', 1)

def oefintro(oud):
    m = re.search(r'Maak ook de oefeningen[^<]*', oud)
    ook = (' ' + m.group(0)) if m else ''
    return ('<p>Maak deze oefeningen <b>op papier</b>. Gebruik bij rekenoefeningen: gegeven, gevraagd, formule, oplossing, antwoord met eenheid. '
            'Tekenoefeningen maak je op de figuur, met een lat en een potlood.' + ook + ' De oplossingen verschijnen hier nadat we de oefeningen in de les besproken hebben.</p>'
            '<p><button class="knop licht" data-print="oef">🖨 Druk de oefeningen af</button></p>')

def begrippen_uit(html):
    return re.findall(r'<p><b>(.*?)</b> — (.*?)</p>', html)

# ------------------------------------------------------------------ tekenhulpjes
POSK, NEGK = '#d64550', '#2a6f97'
def lad(x, y, s, r=9):
    k = POSK if s > 0 else NEGK
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{k}"/><path d="M{x-5},{y} H{x+5}" stroke="#fff" stroke-width="2.4"/>'
    return o + (f'<path d="M{x},{y-5} V{y+5}" stroke="#fff" stroke-width="2.4"/>' if s > 0 else '')
def metaalbol(x, y, r=62):
    return (f'<rect x="{x-5}" y="{y+r}" width="10" height="46" fill="#fde68a" stroke="#92400e"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>')
def aarde(x, y):
    return ''.join(f'<line x1="{x-18+i*6}" y1="{y+i*6}" x2="{x+18-i*6}" y2="{y+i*6}" stroke="{INK}" stroke-width="2.5"/>' for i in range(3))
PLUS4 = [(-24, -22), (24, -22), (-24, 22), (24, 22)]

def f_aarding(opl):
    o = '<rect width="600" height="270" fill="#fff"/>' + metaalbol(150, 110) + metaalbol(450, 110)
    o += t(150, 24, 'vóór het aarden', INK, 'middle', 13) + t(450, 24, 'na het aarden', INK, 'middle', 13)
    for dx, dy in PLUS4: o += lad(150 + dx - 9, 110 + dy, 1) + lad(450 + dx - 9, 110 + dy, 1)
    for dx, dy in PLUS4 + [(0, -44), (-44, 0), (44, 0)]: o += lad(150 + dx + 9, 110 + dy, -1)
    o += f'<path d="M512 110 H560 V236" fill="none" stroke="{INK}" stroke-width="2"/>' + aarde(560, 236)
    if opl:
        for dx, dy in PLUS4: o += lad(450 + dx + 9, 110 + dy, -1)
        o += pijl(572, 140, 572, 210, B, 3) + t(540, 260, '3 elektronen naar de aarde', B, 'end', 12)
    return svg(o, 600, 270)
def f_influentie(opl):
    o = '<rect width="600" height="240" fill="#fff"/>' + '<rect x="40" y="90" width="150" height="40" rx="10" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>'
    o += ''.join(lad(62 + i * 21, 110, -1, 7) for i in range(6)) + t(115, 78, 'negatieve staaf', INK, 'middle', 12) + metaalbol(380, 110)
    # + ladingen (vaste ionen) gelijkmatig over de bol; elke + heeft links zijn eigen elektron,
    # behalve de twee + aan de kant van de staaf: hun elektronen zijn naar de verre kant geduwd
    plus = [(28, -16), (0, -34), (-28, -16), (-28, 16), (0, 34), (28, 16)]
    for dx, dy in plus: o += lad(380 + dx, 110 + dy, 1)
    if opl:
        for dx, dy in plus:
            if dx >= 0: o += lad(380 + dx - 17, 110 + dy, -1)
        o += lad(431, 98, -1) + lad(431, 122, -1)
        o += f'<ellipse cx="431" cy="110" rx="14" ry="27" fill="none" stroke="{B}" stroke-width="1.5" stroke-dasharray="5 4"/>'
        o += pijl(310, 200, 250, 200, R, 3) + t(320, 205, 'de bol wordt aangetrokken', R, 'start', 12)
    return svg(o, 600, 240)
def lijnQ(opl):
    w, h = 600, 200
    o = rooster(w, h) + lad(160, 100, 1, 11) + lad(460, 100, 1, 11) + t(160, 140, 'Q₁ = +2,0 μC', INK, 'middle', 13) + t(460, 140, 'Q₂ = +4,0 μC', INK, 'middle', 13)
    o += f'<line x1="160" y1="170" x2="460" y2="170" stroke="{INK}" stroke-width="1.2"/>' + t(310, 188, '30 cm', INK, 'middle', 12, 600)
    if opl: o += pijl(160, 100, 160 - 4 * HK, 100, B) + label(80, 86, 'F', '21', B, 'end') + pijl(460, 100, 460 + 4 * HK, 100, R) + label(546, 86, 'F', '12', R)
    return svg(o, w, h)
def driehoekQ(opl):
    w, h = 600, 260
    x0, y0 = 360, 180
    o = rooster(w, h) + lad(x0, y0, -1, 11) + t(x0 + 16, y0 + 26, 'Q₃', INK, 'start', 13)
    o += pijl(x0, y0, x0, y0 - 4 * HK, G) + label(x0 + 8, y0 - 4 * HK + 6, 'F', '13', G) + pijl(x0, y0, x0 - 3 * HK, y0, B) + label(x0 - 3 * HK - 4, y0 + 22, 'F', '23', B, 'end')
    if opl:
        o += f'<line x1="{x0-3*HK}" y1="{y0}" x2="{x0-3*HK}" y2="{y0-4*HK}" stroke="#94a3b8" stroke-dasharray="5 4"/><line x1="{x0}" y1="{y0-4*HK}" x2="{x0-3*HK}" y2="{y0-4*HK}" stroke="#94a3b8" stroke-dasharray="5 4"/>'
        o += pijl(x0, y0, x0 - 3 * HK, y0 - 4 * HK, R) + label(x0 - 3 * HK - 6, y0 - 4 * HK - 4, 'F', 'r', R, 'end')
    return svg(o, w, h)
def platen(xp, xn, w, h, plus_links=True):
    o = rooster(w, h) + f'<rect x="{xp-8}" y="20" width="8" height="{h-40}" fill="{POSK}"/><rect x="{xn}" y="20" width="8" height="{h-40}" fill="{NEGK}"/>'
    o += t(xp - 14, 36, '+', POSK, 'end', 18) + t(xn + 22, 36, '−', NEGK, 'start', 18)
    return o
def f_homogeen(opl):
    w, h = 600, 260
    o = platen(100, 500, w, h)
    for x, y, n in ((200, 70, 'R'), (240, 140, 'P'), (300, 210, 'Q')): o += punt(x, y, INK, 4) + t(x - 8, y - 8, n, INK, 'end', 13)
    o += lad(240, 140, 1, 7) + lad(300, 210, -1, 7)
    if opl:
        o += pijl(200, 70, 200 + 5 * HK, 70, ORANJE) + label(306, 60, 'E', '', ORANJE)
        o += pijl(240, 140, 240 + 4 * HK, 140, R) + label(326, 130, 'F', 'p', R)
        o += pijl(300, 210, 300 - 4 * HK, 210, B) + label(214, 200, 'F', 'e', B, 'end')
    return svg(o, w, h)
def f_radiaal(opl):
    w, h = 600, 320
    o = rooster(w, h) + lad(200, 100, 1, 11) + t(186, 80, '+Q', INK, 'end', 13)
    o += punt(280, 100, INK, 4) + t(280, 92, 'P₁', INK, 'middle', 13) + punt(200, 220, INK, 4) + t(190, 226, 'P₂', INK, 'end', 13)
    if opl: o += pijl(280, 100, 280 + 9 * HK, 100, ORANJE) + label(466, 90, 'E', '1', ORANJE) + pijl(200, 220, 200, 220 + 4 * HK, ORANJE) + label(208, 300, 'E', '2', ORANJE)
    return svg(o, w, h)
def _ev(lad_, x, y):
    ex = ey = 0.0
    for qx, qy, Q in lad_:
        dx, dy = x - qx, y - qy; r2 = max(dx * dx + dy * dy, 1); r3 = r2 ** 1.5
        ex += Q * dx / r3; ey += Q * dy / r3
    return ex, ey
def f_lijnenbeeld(opl):
    """A = +2q (16 lijnen), B = −q: de helft van de lijnen van A eindigt op B"""
    import math
    w, h = 600, 300
    lad_ = [(200, 150, 2), (400, 150, -1)]
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    for i in range(16):
        a = 2 * math.pi * (i + 0.5) / 16; x, y = 200 + 14 * math.cos(a), 150 + 14 * math.sin(a); pts = [(x, y)]
        for _ in range(1500):
            ex, ey = _ev(lad_, x, y); e = math.hypot(ex, ey) or 1
            x += 2 * ex / e; y += 2 * ey / e; pts.append((x, y))
            if not (0 <= x <= w and 0 <= y <= h) or math.hypot(x - 400, y - 150) < 12: break
        o += '<path d="M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts[::2] + [pts[-1]]) + '" fill="none" stroke="#64748b" stroke-width="1.5"/>'
        k = min(len(pts) - 2, 30); (x1, y1), (x2, y2) = pts[k], pts[k + 1]; a2 = math.atan2(y2 - y1, x2 - x1)
        o += f'<path d="M{x2+7*math.cos(a2):.1f},{y2+7*math.sin(a2):.1f} L{x2-7*math.cos(a2-0.45):.1f},{y2-7*math.sin(a2-0.45):.1f} L{x2-7*math.cos(a2+0.45):.1f},{y2-7*math.sin(a2+0.45):.1f}Z" fill="#64748b"/>'
    for (x, y, Q), n in zip(lad_, 'AB'):
        o += (lad(x, y, 1 if Q > 0 else -1, 11) if opl else f'<circle cx="{x}" cy="{y}" r="11" fill="#e2e8f0" stroke="{INK}" stroke-width="1.5"/>') + t(x, y - 20, n, INK, 'middle', 15)
    for x, y, n in ((300, 150, 'P'), (60, 40, 'S')):
        o += f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>' + t(x + 9, y - 9, n, INK, 'start', 14)
    return svg(o, w, h)
def f_twee_E(opl):
    w, h = 600, 290
    q1, p_, q2 = (120, 90), (360, 90), (360, 250)
    o = rooster(w, h) + lad(*q1, 1, 11) + t(q1[0], q1[1] + 30, 'Q₁ = +12 nC', INK, 'middle', 13) + lad(*q2, -1, 11) + t(q2[0] + 18, q2[1] + 5, 'Q₂ = −4,0 nC', INK, 'start', 13)
    o += punt(*p_, INK, 4) + t(p_[0] - 8, p_[1] - 10, 'P', INK, 'end', 14)
    o += f'<line x1="{q1[0]}" y1="50" x2="{p_[0]}" y2="50" stroke="{INK}" stroke-dasharray="4 3"/>' + t(240, 42, '30 cm', INK, 'middle', 12, 600)
    o += f'<line x1="330" y1="{p_[1]}" x2="330" y2="{q2[1]}" stroke="{INK}" stroke-dasharray="4 3"/>' + t(322, 175, '20 cm', INK, 'end', 12, 600)
    o += pijl(*p_, p_[0] + 4 * HK, p_[1], ORANJE) + label(p_[0] + 4 * HK + 6, p_[1] - 4, 'E', '1', ORANJE)
    o += pijl(*p_, p_[0], p_[1] + 3 * HK, ORANJE) + label(p_[0] + 8, p_[1] + 3 * HK + 4, 'E', '2', ORANJE)
    if opl:
        o += f'<line x1="{p_[0]+4*HK}" y1="{p_[1]}" x2="{p_[0]+4*HK}" y2="{p_[1]+3*HK}" stroke="#94a3b8" stroke-dasharray="5 4"/><line x1="{p_[0]}" y1="{p_[1]+3*HK}" x2="{p_[0]+4*HK}" y2="{p_[1]+3*HK}" stroke="#94a3b8" stroke-dasharray="5 4"/>'
        o += pijl(*p_, p_[0] + 4 * HK, p_[1] + 3 * HK, R) + label(p_[0] + 4 * HK + 8, p_[1] + 3 * HK + 10, 'E', 'r', R)
    return svg(o, w, h)
def f_equi(opl):
    w, h = 600, 260
    o = rooster(w, h) + f'<rect x="132" y="20" width="8" height="220" fill="{NEGK}"/><rect x="460" y="20" width="8" height="220" fill="{POSK}"/>' + t(126, 36, '−', NEGK, 'end', 18) + t(476, 36, '+', POSK, 'start', 18)
    o += t(300, 254, 'afstand tussen de platen: 4,0 cm · spanning: 2000 V', INK, 'middle', 12, 600)
    if opl:
        for i, v in enumerate((500, 1000, 1500), start=1):
            x = 140 + i * 80
            o += f'<line x1="{x}" y1="30" x2="{x}" y2="226" stroke="{PAARS}" stroke-width="1.6" stroke-dasharray="6 4"/>' + t(x, 18, f'{v} V', PAARS, 'middle', 11, 700)
        o += pijl(440, 130, 160, 130, ORANJE) + label(300, 120, 'E', '', ORANJE)
    return svg(o, w, h)
def f_eldeeltjes(opl):
    w, h = 600, 240
    o = rooster(w, h) + f'<rect x="92" y="20" width="8" height="200" fill="{NEGK}"/><rect x="500" y="20" width="8" height="200" fill="{POSK}"/>' + t(86, 36, '−', NEGK, 'end', 18) + t(516, 36, '+', POSK, 'start', 18)
    o += lad(260, 80, -1, 8) + t(260, 62, 'elektron', INK, 'middle', 12) + lad(340, 170, 1, 8) + t(340, 200, 'proton', INK, 'middle', 12)
    if opl: o += pijl(260, 80, 260 + 4 * HK, 80, B) + label(346, 70, 'F', 'e', B) + pijl(340, 170, 340 - 4 * HK, 170, R) + label(254, 160, 'F', 'p', R, 'end')
    return svg(o, w, h)

# ------------------------------------------------------------------ tekenoefeningen per pagina
T = {}
T['ladingen'] = [
 oef_fig('opl_x', 0, 'Tekenen: aarding', 'Een metalen bol op een isolerend voetje is negatief geladen (links). Je verbindt hem met de aarde. Rechts staan de + ladingen al getekend.<ol class="deelvragen" type="a"><li>Teken de elektronen in de bol na het aarden.</li><li>Teken met een pijl langs de draad in welke zin de elektronen bewegen. Hoeveel elektronen zijn het?</li></ol>', f_aarding(False),
   [('a', 'Na het aarden is de bol neutraal: evenveel − als +. Teken 4 elektronen, elk bij een +.'), ('b', 'De 3 overtollige elektronen stromen van de bol naar de aarde. De + ladingen bewegen niet.')],
   'Na het aarden: 4 + en 4 −. Er stromen 3 elektronen naar de aarde.', f_aarding(True)),
 oef_fig('opl_x', 0, 'Tekenen: influentie', 'Je brengt een negatieve staaf dicht bij een neutrale metalen bol (niet aanraken). De + ladingen van de bol staan al getekend. De staaf duwt 2 elektronen naar de verre kant.<ol class="deelvragen" type="a"><li>Teken alle elektronen van de bol.</li><li>Wordt de bol aangetrokken of afgestoten? Verklaar.</li></ol>', f_influentie(False),
   [('a', 'De bol is neutraal: 6 elektronen. 4 blijven bij hun +; 2 worden naar de rechterkant geduwd. Links blijven 2 + zonder partner.'),
    ('b', 'Aangetrokken: de + kant zonder partner ligt dichter bij de staaf dan de 2 weggeduwde elektronen. De aantrekking is groter dan de afstoting.')],
   'Influentie: de elektronen verschuiven naar de verre kant; de bol wordt aangetrokken.', f_influentie(True))]
T['coulomb'] = [
 oef_fig('opl_x', 0, 'Tekenen: twee ladingen', 'Lading Q₁ (+2,0 μC) en lading Q₂ (+4,0 μC) liggen 30 cm uit elkaar.<ol class="deelvragen" type="a"><li>Bereken de coulombkracht.</li><li>Teken de kracht op elke lading. Schaal: 1 hokje ≙ 0,20 N.</li></ol>', lijnQ(False),
   [('a', 'F = k · |Q₁| · |Q₂| / r² = 8,99 · 10⁹ N·m²/C² · 2,0 · 10⁻⁶ C · 4,0 · 10⁻⁶ C / (0,30 m)² = 0,7991 N'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,7991 N ≈ 0,80 N'), ('b', 'gelijke ladingen stoten af: op Q₁ 4 hokjes naar links, op Q₂ 4 hokjes naar rechts, elk vanuit de lading')],
   'Twee even lange pijlen van 4 hokjes, weg van elkaar.', lijnQ(True)),
 oef_fig('opl_x', 0, 'Tekenen: de resulterende kracht', 'Op lading Q₃ werken twee coulombkrachten (getekend). Schaal: 1 hokje ≙ 0,10 N.<ol class="deelvragen" type="a"><li>Lees de grootte van beide krachten af.</li><li>Teken de resulterende kracht met de parallellogrammethode.</li><li>Bereken de grootte van de resulterende kracht.</li></ol>', driehoekQ(False),
   [('a', 'F₁₃ = 4 hokjes = 0,40 N · F₂₃ = 3 hokjes = 0,30 N'), ('b', 'Vul het parallellogram aan met twee stippellijnen; de diagonaal vanuit Q₃ is F<sub>r</sub>.'), ('c', 'F<sub>r</sub> = √(0,40² + 0,30²) = 0,50 N (5 hokjes)')],
   'F<sub>r</sub> = 0,50 N, schuin naar linksboven.', driehoekQ(True))]
T['veld'] = [
 oef_fig('opl_x', 0, 'Lezen: een veldlijnenbeeld', 'Het veldlijnenbeeld hoort bij twee ladingen A en B.<ol class="deelvragen" type="a"><li>Welk teken heeft A? En B? Hoe zie je dat?</li><li>Welke lading is het grootst? Hoe zie je dat?</li><li>Is het veld sterker in P of in S? Leg uit.</li></ol>', f_lijnenbeeld(False),
   [('a', 'de veldlijnen vertrekken uit A: A is positief · ze komen aan in B: B is negatief'), ('b', 'uit A vertrekken 16 lijnen, in B komen er maar 8 aan: A is twee keer zo groot'), ('c', 'in P liggen de veldlijnen dichter bij elkaar dan in S: het veld is sterker in P')],
   'A is positief en het grootst; het veld is het sterkst waar de lijnen het dichtst liggen.', f_lijnenbeeld(True)),
 oef('opl_x', 0, 'Een onbekende lading', 'Lading Q₁ (+3,0 nC) en een onbekende lading Q₂ liggen 9,0 cm van elkaar. Punt P ligt tussen beide, op 3,0 cm van lading Q₁. Het resulterende veld in punt P is 1,5 · 10⁴ N/C en wijst naar lading Q₁.<ol class="deelvragen" type="a"><li>Noteer de gegevens in de figuur en maak een vectoranalyse in punt P. Leid af welk teken de onbekende lading heeft.</li><li>Bereken de grootte van de onbekende lading.</li></ol>', [
   ('a · E₁', 'E₁ wijst weg van Q₁, dus naar Q₂. Het resulterende veld wijst naar Q₁: tegengesteld aan E₁.'),
   ('a · besluit', 'E₂ moet naar Q₁ wijzen en groter zijn dan E₁. Een veld dat weg van Q₂ wijst, hoort bij een positieve lading: Q₂ is positief.'),
   ('b · E₁', 'E₁ = k · |Q₁| / r₁² = 8,99 · 10⁹ N·m²/C² · 3,0 · 10⁻⁹ C / (0,030 m)² = 2,997 · 10⁴ N/C'),
   ('b · E₂', 'tegengestelde zin: E₂ = E<sub>r</sub> + E₁ = 1,5 · 10⁴ N/C + 2,997 · 10⁴ N/C = 4,497 · 10⁴ N/C'),
   ('b · Q₂', '|Q₂| = E₂ · r₂² / k = 4,497 · 10⁴ N/C · (0,060 m)² / 8,99 · 10⁹ N·m²/C² = 1,80 · 10⁻⁸ C'),
   ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,80 · 10⁻⁸ C ≈ 1,8 · 10⁻⁸ C')],
   'Q₂ = +18 nC: het resulterende veld wijst van Q₂ weg, dus E₂ is groter dan E₁.'),
 oef('opl_x', 0, 'Waar is het veld nul?', 'Werk met de ladder: zone, verhouding of gelijkstellen, wortel, oplossen, controle.<ol class="deelvragen" type="a"><li>Lading Q₁ (+2,0 nC) ligt op 0 cm en lading Q₂ (+8,0 nC) op 15 cm. Waar tussen de ladingen is het elektrisch veld nul?</li><li>Lading Q₁ (−4,0 nC) ligt op 0 cm en lading Q₂ (+1,0 nC) op 10 cm. Waar op de x-as is het elektrisch veld nul?</li></ol>',
   [('a · zone', 'gelijke tekens: tussen de ladingen, dichter bij de kleinste lading Q₁.'), ('a · oplossen', 'k · 2,0 / x² = k · 8,0 / (0,15 − x)²; wortel: 1/x = 2/(0,15 − x), dus 0,15 − x = 2x en x = 0,050 m.'),
    ('b · zone', 'tegengestelde tekens: buiten de ladingen, aan de kant van de kleinste lading Q₂, dus rechts van x = 10 cm.'), ('b · oplossen', 'k · 4,0 / x² = k · 1,0 / (x − 0,10)²; wortel: 2/x = 1/(x − 0,10), dus 2x − 0,20 = x en x = 0,20 m.'),
    ('Controle', 'a: 5 cm van Q₁ en 10 cm van Q₂ (verhouding 1 : 2, want 8,0 / 2,0 = 4 = 2²). b: 20 cm van Q₁ en 10 cm van Q₂ (verhouding 2 : 1, want 4,0 / 1,0 = 4).')],
   'a: x = 5,0 cm · b: x = 20 cm, rechts van Q₂.'),
 oef_fig('opl_x', 0, 'Tekenen: een homogeen veld', 'Tussen de platen is het veld 2,5 · 10⁴ N/C. In P ligt een proton, in Q een elektron.<ol class="deelvragen" type="a"><li>Teken het veld in R. Schaal: 1 hokje ≙ 5,0 · 10³ N/C.</li><li>Bereken de kracht op het proton en op het elektron.</li><li>Teken beide krachten. Schaal: 1 hokje ≙ 1,0 · 10⁻¹⁵ N.</li></ol>', f_homogeen(False),
   [('a', 'Van de + plaat naar de − plaat: 5 hokjes naar rechts, vanuit R'), ('b', 'F = |Q| · E = 1,602 · 10⁻¹⁹ C · 2,5 · 10⁴ N/C = 4,005 · 10⁻¹⁵ N, voor beide even groot'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 4,005 · 10⁻¹⁵ N ≈ 4,0 · 10⁻¹⁵ N'),
    ('c', 'proton: 4 hokjes mee met het veld (naar rechts) · elektron: 4 hokjes tegen het veld in (naar links)')], 'Even grote krachten, tegengestelde zin.', f_homogeen(True)),
 oef_fig('opl_x', 0, 'Tekenen: een radiaal veld', 'Een lading van +4,0 nC ligt in de stip. Eén hokje is 2,5 cm. P₁ ligt 10 cm rechts, P₂ 15 cm onder de lading.<ol class="deelvragen" type="a"><li>Bereken het veld in P₁ en in P₂.</li><li>Teken beide veldvectoren. Schaal: 1 hokje ≙ 400 N/C.</li></ol>', f_radiaal(False),
   [('a', 'P₁: E = 8,99 · 10⁹ N·m²/C² · 4,0 · 10⁻⁹ C / (0,10 m)² = 3,6 · 10³ N/C · P₂: E = 8,99 · 10⁹ N·m²/C² · 4,0 · 10⁻⁹ C / (0,15 m)² = 1,6 · 10³ N/C'),
    ('b', 'P₁: 9 hokjes naar rechts · P₂: 4 hokjes naar beneden. Beide weg van de positieve lading, vanuit het punt.')],
   'Het veld wijst weg van de positieve lading en wordt snel kleiner met de afstand.', f_radiaal(True)),
 oef_fig('opl_x', 0, 'Tekenen: het veld van twee ladingen', 'In punt P zijn de velden van lading Q₁ en lading Q₂ al getekend. Schaal: 1 hokje ≙ 3,0 · 10² N/C.<ol class="deelvragen" type="a"><li>Bereken de veldsterkte van lading Q₁ en van lading Q₂ in punt P. Klopt de lengte van de pijlen?</li><li>Teken het resulterende veld in P.</li><li>Bereken de grootte van het resulterende veld.</li></ol>', f_twee_E(False),
   [('a · Q₁', 'E₁ = 8,99 · 10⁹ N·m²/C² · 12 · 10⁻⁹ C / (0,30 m)² = 1,2 · 10³ N/C: 4 hokjes, weg van Q₁'), ('a · Q₂', 'E₂ = 8,99 · 10⁹ N·m²/C² · 4,0 · 10⁻⁹ C / (0,20 m)² = 9,0 · 10² N/C: 3 hokjes, naar Q₂ toe'),
    ('b', 'vul het parallellogram aan met twee stippellijnen; de diagonaal vanuit P is E<sub>r</sub>'), ('c', 'de velden staan loodrecht op elkaar: E<sub>r</sub> = √((1,2 · 10³ N/C)² + (9,0 · 10² N/C)²) = 1500 N/C (5 hokjes)'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,5 · 10³ N/C')],
   'E<sub>r</sub> = 1,5 · 10³ N/C, schuin naar rechtsonder.', f_twee_E(True))]
T['potentiaal'] = [
 oef_fig('opl_x', 0, 'Tekenen: equipotentiaalvlakken', 'Tussen twee platen op 4,0 cm staat een spanning van 2000 V.<ol class="deelvragen" type="a"><li>Teken de equipotentiaalvlakken van 500 V, 1000 V en 1500 V. Schrijf de potentiaal erbij.</li><li>Teken een veldlijn met de zin van het veld.</li><li>Bereken de veldsterkte.</li></ol>', f_equi(False),
   [('a', 'V = E · d stijgt gelijkmatig van 0 V (− plaat) tot 2000 V (+ plaat): elke 500 V is 1,0 cm verder, dus om de 4 hokjes een vlak evenwijdig aan de platen.'),
    ('b', 'loodrecht op de vlakken, van de + plaat naar de − plaat'), ('c', 'E = U / d = 2000 V / 0,040 m = 5 · 10⁴ N/C'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 5,0 · 10⁴ N/C')],
   'Equipotentiaalvlakken op gelijke afstanden, loodrecht op de veldlijnen.', f_equi(True)),
 oef_fig('opl_x', 0, 'Tekenen: een elektron en een proton tussen de platen', 'Tussen de platen is het veld 5,0 · 10⁴ N/C. Een elektron en een proton liggen eerst stil.<ol class="deelvragen" type="a"><li>Bereken de kracht op elk deeltje.</li><li>Teken beide krachten. Schaal: 1 hokje ≙ 2,0 · 10⁻¹⁵ N.</li><li>Neemt de potentiële energie van elk deeltje toe of af als je ze loslaat?</li></ol>', f_eldeeltjes(False),
   [('a', 'F = |Q| · E = 1,602 · 10⁻¹⁹ C · 5,0 · 10⁴ N/C = 8,01 · 10⁻¹⁵ N'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 8,01 · 10⁻¹⁵ N ≈ 8,0 · 10⁻¹⁵ N'), ('b', 'elektron: 4 hokjes naar de + plaat · proton: 4 hokjes naar de − plaat'),
    ('c', 'Bij beide neemt de potentiële energie af: het veld verricht positieve arbeid en ze winnen kinetische energie.')], 'Een vrije lading beweegt altijd zo dat haar potentiële energie daalt.', f_eldeeltjes(True))]

# ------------------------------------------------------------------ elektrostatica (H1-H4)
PAG = [('ladingen_cursus.py', 'ladingen', 1, 'cursus-ladingen.html', 'Fysica 5de jaar · Thema 1 Elektrostatica · Hoofdstuk 1', 'Ladingen',
        'Werk dit hoofdstuk samen met de tool <a href="ladingen.html">Ladingen</a>. Oefeningen maak je op papier.'),
       ('coulomb_cursus.py', 'coulomb', 2, 'cursus-coulomb.html', 'Fysica 5de jaar · Thema 1 Elektrostatica · Hoofdstuk 2', 'Krachten tussen ladingen',
        'Werk dit hoofdstuk samen met de tool <a href="krachten-op-ladingen.html">Krachten op ladingen</a>. Oefeningen maak je op papier.'),
       ('veld_cursus.py', 'veld', 3, 'cursus-elektrisch-veld.html', 'Fysica 5de jaar · Thema 1 Elektrostatica · Hoofdstuk 3', 'Elektrisch veld',
        'Werk dit hoofdstuk samen met de tool <a href="elektrisch-veld.html">Elektrisch veld</a>. Oefeningen maak je op papier.'),
       ('potentiaal_cursus.py', 'potentiaal', 4, 'cursus-potentiaal.html', 'Fysica 5de jaar · Thema 1 Elektrostatica · Hoofdstuk 4', 'Potentiaal',
        'Werk dit hoofdstuk samen met de tool <a href="potentiaal.html">Potentiaal</a>. Oefeningen maak je op papier.')]
BM.FOOTER = 'Cursus fysica 5de jaar — gemaakt voor klasgebruik, bij de tools op Leerplek wetenschappen.'
for i, (bron, k, hfst, bestand, eyebrow, titel, intro) in enumerate(PAG):
    ns = laad(bron)
    oefs = ns['oefs'].split('</button></p>', 1)[1]
    oefs = oefintro(ns['oefs']) + hernummer(oefs + ''.join(T[k]))
    c = dict(C[k]); c['begrip'] = sorted(begrippen_uit(ns['begrippen']) + c['extra'], key=lambda x: re.sub('<[^>]+>', '', x[0]).lower())
    BM.SJABLOON = SJ_AC.replace('{{HFST}}', str(hfst))
    pagina(bestand, eyebrow, titel, intro + INTRO_EXTRA, ns['lesdoelen'], ns['voorkennis'], [(tt, inh) for _, _, tt, inh in ns['delen']],
           oefs, ns['samenv'], c, eerste=(i == 0), cornell=ns['cvr'], nrs=[n for _, n, _, _ in ns['delen']])

# ------------------------------------------------------------------ gemengde schakelingen (thema 2, H3)
ns = laad('schakel_cursus.py', '\nmaak(')
bestand, eyebrow, titel, intro, doelen, voork, delen, oefs, samenv, toolref = ns['_maak']
schema, S_, P_, R_ = ns['schema'], ns['S'], ns['P'], ns['R']
T5 = [oef_opl('Tekenen: een schakelschema', 'Teken het schakelschema: een bron van 12 V, eerst de weerstanden R₁ en R₂ parallel, daarna weerstand R₃ in serie. Duid aan waar je een ampèremeter zet om alleen de stroomsterkte door weerstand R₂ te meten, en waar een voltmeter de spanning over weerstand R₃ meet.',
              [('Schema', 'na de bron twee takken naast elkaar met R₁ en R₂; die komen weer samen; daarna R₃, terug naar de bron.'), ('Ampèremeter', 'in serie in de tak van R₂: alleen daar loopt de stroom door R₂.'),
               ('Voltmeter', 'parallel over R₃: de twee aansluitingen links en rechts van R₃.')], 'Ampèremeter in serie, voltmeter parallel.', schema(S_(P_(R_('R1'), R_('R2')), R_('R3')), '12 V')),
      oef_opl('Tekenen: twee takken met elk twee weerstanden', 'Een bron van 6,0 V heeft twee takken. In de eerste tak staan de weerstanden R₁ en R₂ in serie (elk 10 Ω), in de tweede tak de weerstanden R₃ en R₄ in serie (elk 5,0 Ω). Teken het schakelschema en bereken de substitutieweerstand en de totale stroomsterkte.',
              [('Schema', 'twee takken parallel; in de eerste tak R₁ en R₂ na elkaar, in de tweede R₃ en R₄ na elkaar.'), ('Takken', 'R<sub>12</sub> = 20 Ω · R<sub>34</sub> = 10 Ω'),
               ('R<sub>s</sub>', '20 · 10 / 30 = 6,7 Ω'), ('I', '6,0 / 6,7 = 0,90 A')], 'R<sub>s</sub> = 6,7 Ω en I = 0,90 A.', schema(P_(S_(R_('R1', '10 Ω'), R_('R2', '10 Ω')), S_(R_('R3', '5 Ω'), R_('R4', '5 Ω'))), '6 V'))]
oefs = oefintro('') + hernummer(oefs + ''.join(T5)) + tool(*toolref)
c = dict(C['schakelingen']); c['begrip'] = c['extra']
BM.SJABLOON = SJ_STD
LD = '<p>Na dit hoofdstuk kan je:</p><ul class="doelen">' + ''.join(f'<li>{d}</li>' for d in doelen) + '</ul>'
pagina(bestand, eyebrow, titel, intro + INTRO_EXTRA, LD, voork, delen, oefs, kader('Samenvatting', samenv), c)

# ---- Thema 3 Elektromagnetisme en Thema 4 Kernfysica
exec(open(B_ + 'nw5_t34.py', encoding='utf-8').read())
