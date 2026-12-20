# Chemie 3de jaar · T2 H4 ionvorming, T3 H1-H2 samenstelling en bindingen, T4 H1-H2 de chemische reactie (juni), nieuw formaat.
# Wordt uitgevoerd aan het einde van chemie3_nieuw.py (zelfde naamruimte: pagina, kader, oef, D, g ...).
# Figuren: eigen tekeningen (atomen, deeltjesmodel, energiediagram) en enkele figuren uit de tools (chemfig/t34.json).
import json
TF = json.load(open('/home/claude/cursus/chemfig/t34.json', encoding='utf-8'))
figuur, ttabel, vk_, oef_fig, svg, t, D = g['figuur'], g['ttabel'], g['vk'], g['oef_fig'], g['svg'], g['t'], g['D']
INK, ELEK, VAL, ROOD = g['INK'], g['ELEK'], g['VAL'], g['ROOD']
T3 = 'Chemie 3de jaar · Thema 3 Chemische samenstelling van stoffen · Hoofdstuk '
T4 = 'Chemie 3de jaar · Thema 4 De chemische reactie · Hoofdstuk '
def tf(naam, breed=560):
    return re.sub(r'<svg\b', f'<svg style="width:100%;max-width:{breed}px;height:auto"', TF[naam], count=1)

# ------------------------------------------------------------------ tekenhulp
def e_plaatsen(cx, cy, r, cnt, binnen, s=1.0):
    """elektronen op een schil zoals in de klas: K-schil als paar bovenaan; andere schillen
    in de volgorde boven, rechts, onder, links, en dan opnieuw (paren). Gespreid over de hele schil."""
    per = [0, 0, 0, 0]
    for k in range(cnt):
        per[0 if binnen else k % 4] += 1
    uit = []
    for j, n_ in enumerate(per):
        for m in range(n_):
            d = (m - (n_ - 1) / 2) * 11 * s / r
            a = math.radians(-90 + 90 * j) + d
            uit.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return uit

def atoom(z, sch, cx, cy, s=0.8, onder='', leeg=False, lading=''):
    """schillenmodel met een vrije verdeling sch (ook voor ionen); leeg=True: alleen schillen en kern"""
    R = [r * s for r in (0, 34, 54, 74, 94)]
    o = ''
    for i in range(1, len(sch) + 1):
        o += f'<circle cx="{cx}" cy="{cy}" r="{R[i]:.1f}" fill="none" stroke="#94a3b8" stroke-width="1.6"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="{20*s:.1f}" fill="#fee2e2" stroke="{INK}" stroke-width="1.4"/>' + t(cx, cy + 4, f'{z} p⁺', ROOD, size=10 * s + 2)
    if not leeg:
        for i, cnt in enumerate(sch):
            buiten = i == len(sch) - 1
            kl = VAL if buiten else ELEK
            for ex, ey in e_plaatsen(cx, cy, R[i+1], cnt, i == 0, s):
                o += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{5*s:.1f}" fill="{kl}" stroke="{INK}" stroke-width="1"/>'
    if lading:
        o += t(cx + R[len(sch)] * 0.8 + 8, cy - R[len(sch)] * 0.8, lading, ROOD, 'start', 18)
    if onder:
        o += t(cx, cy + R[len(sch)] + 22, onder, INK, size=13)
    return o
def pijl(x1, y1, x2, y2, kleur=INK, b=2.5):
    a = math.atan2(y2 - y1, x2 - x1)
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - 9*math.cos(a):.1f}" y2="{y2 - 9*math.sin(a):.1f}" stroke="{kleur}" stroke-width="{b}"/>'
            + f'<path d="M{x2},{y2} L{x2 - 12*math.cos(a - .4):.1f},{y2 - 12*math.sin(a - .4):.1f} L{x2 - 12*math.cos(a + .4):.1f},{y2 - 12*math.sin(a + .4):.1f}Z" fill="{kleur}"/>')
def ionpaar(z, sch_a, sch_i, lab_a, lab_i, lading, w=640, h=230, s=0.75):
    return svg(atoom(z, sch_a, 150, 105, s, lab_a) + pijl(270, 105, 370, 105) + t(320, 92, 'wordt', INK, size=12)
               + atoom(z, sch_i, 490, 105, s, lab_i, lading=lading), w, h)
def leeg_paar(z, n_a, n_i, lab_a, lab_i, w=640, h=230, s=0.75):
    return svg(atoom(z, [0] * n_a, 150, 105, s, lab_a, leeg=True) + pijl(270, 105, 370, 105)
               + atoom(z, [0] * n_i, 490, 105, s, lab_i, leeg=True), w, h)

KL = {'H': ('#ffffff', INK), 'O': ('#ef4444', '#fff'), 'C': ('#3f3f46', '#fff'), 'N': ('#3b82f6', '#fff'), 'Cl': ('#22c55e', '#fff'),
      'Na': ('#a855f7', '#fff'), 'Fe': ('#b45309', '#fff'), 'S': ('#eab308', INK), 'Mg': ('#94a3b8', INK), 'Cu': ('#c2410c', '#fff')}
def bol(x, y, el, r=15):
    f, tk = KL[el]
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="1.3"/>'
            + t(x, y + r * 0.33, el, tk, size=r * 0.8 + 1))
VORM = {'H2': [(-11, 0, 'H'), (11, 0, 'H')], 'O2': [(-12, 0, 'O'), (12, 0, 'O')], 'Cl2': [(-12, 0, 'Cl'), (12, 0, 'Cl')], 'N2': [(-12, 0, 'N'), (12, 0, 'N')],
        'H2O': [(0, -4, 'O'), (-18, 10, 'H'), (18, 10, 'H')], 'CO2': [(-24, 0, 'O'), (0, 0, 'C'), (24, 0, 'O')], 'HCl': [(-11, 0, 'H'), (13, 0, 'Cl')],
        'CH4': [(0, 0, 'C'), (0, -22, 'H'), (0, 22, 'H'), (-22, 0, 'H'), (22, 0, 'H')], 'NH3': [(0, -2, 'N'), (-20, 12, 'H'), (20, 12, 'H'), (0, -24, 'H')]}
def deeltje(x, y, f, r=13):
    vorm = VORM[f]
    # eerst H (achteraan), dan de rest
    return ''.join(bol(x + dx, y + dy, el, r) for dx, dy, el in sorted(vorm, key=lambda v: v[2] != 'H'))
def fig_reactiemodel():
    """modelvoorstelling: 2 H2 + O2 -> 2 H2O, met reagentia, reactiepijl en reactieproducten"""
    o = doos(20, 40, 250, 150, deeltje(80, 85, 'H2') + deeltje(80, 145, 'H2') + deeltje(200, 115, 'O2'))
    o += doos(370, 40, 250, 150, deeltje(450, 108, 'H2O') + deeltje(550, 128, 'H2O'))
    o += t(80, 180, 'H₂', '#475569', size=12) + t(200, 150, 'O₂', '#475569', size=12) + t(450, 150, 'H₂O', '#475569', size=12) + t(550, 170, 'H₂O', '#475569', size=12)
    o += f'<line x1="285" y1="115" x2="345" y2="115" stroke="{INK}" stroke-width="3"/><path d="M357,115 l-14,-8 v16 z" fill="{INK}"/>'
    o += t(320, 100, 'reactiepijl', INK, size=13)
    o += t(320, 140, 'reageert tot', '#475569', size=11, w=600)
    o += t(145, 26, 'reagentia', ROOD, size=15) + t(495, 26, 'reactieproducten', ROOD, size=15)
    o += t(145, 214, '2 H₂ + O₂', INK, size=17) + t(495, 214, '2 H₂O', INK, size=17)
    o += t(145, 236, '4 H-atomen en 2 O-atomen', '#475569', size=12, w=600) + t(495, 236, '4 H-atomen en 2 O-atomen', '#475569', size=12, w=600)
    o += t(320, 268, 'De bindingen tussen de atomen breken. De atomen hergroeperen tot nieuwe moleculen.', INK, size=13, w=600)
    o += t(320, 286, 'Er gaan geen atomen verloren en er komen er geen bij.', INK, size=13, w=600)
    return svg(o, 640, 300)
def doos(x, y, w, h, inhoud, titel='', onder=''):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>' + inhoud
    if titel: o += t(x + w / 2, y + h + 22, titel, INK, size=14)
    if onder: o += t(x + w / 2, y + h + 40, onder, '#475569', size=12, w=500)
    return o
def rooster(x, y, el, n=3, m=4, d=30, r=13):
    return ''.join(bol(x + j * d, y + i * d, el, r) for i in range(n) for j in range(m))
def zoutrooster(x, y, n=3, m=4, d=30):
    o = ''
    for i in range(n):
        for j in range(m):
            na = (i + j) % 2 == 0
            o += bol(x + j * d, y + i * d, 'Na' if na else 'Cl', 11 if na else 14)
    return o

def fig_stoffen():
    o = doos(20, 20, 140, 120, ''.join(deeltje(x, y, 'O2') for x, y in [(55, 55), (120, 50), (70, 108), (125, 110)]), 'zuurstofgas: O₂', 'enkelvoudig')
    o += doos(180, 20, 140, 120, rooster(205, 45, 'Fe', 3, 4, 30), 'ijzer: Fe', 'enkelvoudig')
    o += doos(340, 20, 140, 120, ''.join(deeltje(x, y, 'H2O') for x, y in [(375, 55), (445, 55), (380, 110), (445, 112)]), 'water: H₂O', 'samengesteld')
    o += doos(500, 20, 140, 120, ''.join(deeltje(x, y, 'CO2') for x, y in [(545, 52), (600, 85), (545, 118)]), 'koolstofdioxide: CO₂', 'samengesteld')
    return svg(o, 660, 205)
def fig_elektrolyse():
    o = doos(20, 20, 200, 130, ''.join(deeltje(x, y, 'H2O') for x, y in [(60, 55), (130, 50), (185, 70), (70, 115), (150, 118)]), 'water (H₂O)')
    o += pijl(240, 85, 340, 85, '#0f766e') + t(290, 72, 'elektrische', INK, size=11) + t(290, 108, 'energie', INK, size=11)
    o += doos(360, 20, 260, 130, ''.join(deeltje(x, y, 'H2') for x, y in [(400, 50), (470, 55), (540, 48), (420, 120), (500, 118)])
              + ''.join(deeltje(x, y, 'O2') for x, y in [(590, 90), (450, 88)]), 'waterstofgas (H₂) + zuurstofgas (O₂)')
    return svg(o, 640, 185)
def fig_ionbinding():
    o = atoom(11, [2, 8, 1], 130, 110, 0.7, 'natriumatoom 2/8/1') + atoom(17, [2, 8, 7], 380, 110, 0.7, 'chlooratoom 2/8/7')
    o += f'<path d="M138,{110-74*0.7:.0f} C 200,0 300,20 {380-74*0.7-6:.0f},{104}" fill="none" stroke="{ROOD}" stroke-width="2" stroke-dasharray="6 4"/>'
    o += t(255, 38, '1 elektron', ROOD, size=12)
    o += doos(500, 40, 140, 140, zoutrooster(527, 70, 4, 4, 28), 'NaCl', 'Na⁺ en Cl⁻')
    return svg(o, 660, 240)
def fig_metaal():
    import random
    rnd = random.Random(4); o = '<rect x="20" y="15" width="300" height="160" rx="12" fill="#eef2ff" stroke="#cbd5e1" stroke-width="2"/>'
    for i in range(4):
        for j in range(7):
            x, y = 55 + j * 40, 45 + i * 34
            o += f'<circle cx="{x}" cy="{y}" r="13" fill="#cbd5e1" stroke="{INK}" stroke-width="1.2"/>' + t(x, y + 5, '+', INK, size=14)
    for _ in range(30):
        o += f'<circle cx="{rnd.uniform(35, 305):.0f}" cy="{rnd.uniform(28, 162):.0f}" r="4" fill="{ELEK}" stroke="{INK}" stroke-width=".8"/>'
    o += t(380, 60, 'positieve metaalionen', INK, 'start', 13) + t(380, 80, 'op vaste plaatsen', '#475569', 'start', 12, 500)
    o += f'<circle cx="368" cy="56" r="8" fill="#cbd5e1" stroke="{INK}"/>' + f'<circle cx="368" cy="116" r="4" fill="{ELEK}" stroke="{INK}"/>'
    o += t(380, 120, 'vrije elektronen', INK, 'start', 13) + t(380, 140, 'bewegen tussen de ionen', '#475569', 'start', 12, 500)
    return svg(o, 600, 190)
def fig_balans(coef=True):
    a, b, c = (2, 1, 2) if coef else (1, 1, 1)
    o = ''.join(deeltje(40 + 50 * k, 60, 'H2') for k in range(a)) + t(40 + 50 * a, 66, '+', INK, size=22)
    x0 = 70 + 50 * a
    o += ''.join(deeltje(x0 + 55 * k, 60, 'O2') for k in range(b)) + pijl(x0 + 55 * b, 60, x0 + 55 * b + 60, 60)
    x1 = x0 + 55 * b + 95
    o += ''.join(deeltje(x1 + 55 * k, 60, 'H2O') for k in range(c))
    o += t(40 + 25 * (a - 1), 110, f'{a if a > 1 else ""} H₂', INK, size=15) + t(x0 + 27 * (b - 1), 110, 'O₂', INK, size=15) + t(x1 + 27 * (c - 1), 110, f'{c if c > 1 else ""} H₂O', INK, size=15)
    return svg(o, 520, 130)
def ediag(exo=True, labels=True, pijlen=True, lijn=True, w=420, h=280):
    x0, y0 = 50, 240
    hr, hp = (110, 190) if exo else (180, 100)
    o = pijl(x0, y0, x0, 25) + pijl(x0, y0, 400, y0)
    o += t(28, 135, 'energie', INK, size=13).replace('<text', '<text transform="rotate(-90 28 135)"') + t(330, 268, 'verloop van de reactie', INK, size=13, w=500)
    if not lijn: return svg(o, w, h)
    o += f'<path d="M70,{hr} L150,{hr} C190,{hr} 190,55 230,55 C270,55 270,{hp} 310,{hp} L390,{hp}" fill="none" stroke="#0f766e" stroke-width="3.5"/>'
    if pijlen:
        o += f'<line x1="300" y1="{hr}" x2="390" y2="{hr}" stroke="#94a3b8" stroke-dasharray="5 4"/>' + pijl(360, hr, 360, hp, ROOD)
    if labels:
        o += t(110, hr - 10, 'reagentia', INK, size=13) + t(350, hp + (22 if exo else -10), 'reactieproducten', INK, size=13)
    return svg(o, w, h)

# ================================================================== T2 H4 IONVORMING
i_doelen = ['uitleggen <b>wanneer</b> een ion gevormd wordt;', 'een ion <b>benoemen</b> en de <b>notatie</b> geven.']
i_vk = vk_('De bouw van een atoom: <b>protonen</b>, <b>neutronen</b> en <b>elektronen</b> (hoofdstuk 2).',
           'Het schillenmodel en de <b>valentie-elektronen</b> (hoofdstuk 2).',
           '<b>Groep</b> en <b>periode</b>, <b>metalen</b> en <b>niet-metalen</b> in het PSE (hoofdstuk 3).',
           'De <b>edelgasconfiguratie</b>: een volle buitenste schil (hoofdstuk 3).')
i1 = f'''<p>Een atoom is <b>neutraal</b>: het heeft evenveel protonen (+) als elektronen (−). Veel atomen willen toch een ander aantal elektronen. Ze willen een <b>edelgasconfiguratie</b>.</p>
{kader('Definitie', '<p>Een <b>ion</b> is een geladen deeltje. Het ontstaat als een atoom één of meer elektronen <b>afgeeft</b> of <b>opneemt</b>.</p>')}
{ttabel(['', 'Metaal', 'Niet-metaal'], [
  ['plaats in het PSE', 'links van de trap', 'rechts van de trap'],
  ['valentie-elektronen', '1, 2 of 3', '6 of 7'],
  ['wat gebeurt er?', 'het atoom <b>geeft</b> zijn valentie-elektronen <b>af</b>', 'het atoom <b>neemt</b> 2 of 1 elektronen <b>op</b>'],
  ['gevolg', 'minder elektronen dan protonen: <b>positief ion</b>', 'meer elektronen dan protonen: <b>negatief ion</b>']])}
{figuur(ionpaar(11, [2, 8, 1], [2, 8], 'natriumatoom: 11 p⁺, 11 e⁻', 'natriumion: 11 p⁺, 10 e⁻', '+'), 'Natrium geeft zijn ene valentie-elektron af. De L-schil is nu de buitenste schil, en die is vol, zoals bij neon.')}
{figuur(ionpaar(17, [2, 8, 7], [2, 8, 8], 'chlooratoom: 17 p⁺, 17 e⁻', 'chloride-ion: 17 p⁺, 18 e⁻', '−'), 'Chloor neemt één elektron op. De M-schil is nu vol, zoals bij argon.')}
{kader('Lading van een ion', '<p><b>lading = aantal protonen − aantal elektronen</b></p><p>Het aantal <b>protonen verandert nooit</b>. Alleen het aantal elektronen verandert.</p>')}
{tool('chemie-ionvorming.html#lesA', 'Bouw ionen in de tool')}
{denk('denk_1', 'Magnesium (2/8/2) kan 2 elektronen afgeven of 6 opnemen. Wat doet het? Wat is de lading van het ion?', [
  ('Makkelijkst', 'Twee elektronen afgeven is makkelijker dan zes opnemen.'), ('Na het afgeven', '2/8: een volle buitenste schil, zoals neon.'), ('Lading', '12 protonen − 10 elektronen = +2')],
  'Magnesium geeft 2 elektronen af en wordt een ion met lading 2+.')}'''
i2 = f'''{kader('Notatie van een ion', '<p>Schrijf het <b>symbool</b> van het element. <b>Rechtsboven</b> schrijf je de <b>lading</b>: eerst het getal, dan het teken. Is de lading 1, dan schrijf je de 1 niet.</p><p>Na⁺ · Mg²⁺ · Al³⁺ · Cl⁻ · O²⁻</p>')}
{ttabel(['Groep', 'Valentie-elektronen', 'Wat gebeurt er?', 'Lading', 'Voorbeeld'], [
  ['Ia', '1', '1 elektron afgeven', '1+', 'Na⁺, K⁺'], ['IIa', '2', '2 elektronen afgeven', '2+', 'Mg²⁺, Ca²⁺'], ['IIIa', '3', '3 elektronen afgeven', '3+', 'Al³⁺'],
  ['VIa', '6', '2 elektronen opnemen', '2−', 'O²⁻, S²⁻'], ['VIIa', '7', '1 elektron opnemen', '1−', 'F⁻, Cl⁻'], ['VIIIa', '8', 'niets: de schil is al vol', 'geen ion', '—']])}
{kader('De naam van een ion', '<ul><li><b>Positief ion</b>: naam van het element + <b>ion</b>. Na⁺ = natriumion, Al³⁺ = aluminiumion.</li><li><b>Negatief ion</b>: verkorte naam + <b>-ide-ion</b>. Cl⁻ = chloride-ion, O²⁻ = oxide-ion, S²⁻ = sulfide-ion, F⁻ = fluoride-ion.</li></ul>')}
{tool('chemie-ionvorming.html#lesB', 'Oefen de naam en de notatie in de tool')}'''
def opg_ion(zs, w=640):
    o = ''
    for i, (z, na, ni, lab) in enumerate(zs):
        x = w / len(zs) * (i + .5)
        o += atoom(z, [0] * na, x, 80, 0.62, ELZ_[z]['naam'] + 'atoom', leeg=True) + atoom(z, [0] * ni, x, 250, 0.62, lab, leeg=True)
        o += pijl(x, 145, x, 185)
    return svg(o, w, 340)
ELZ_ = g['ELZ']
def opl_ion(zs, w=640):
    o = ''
    for i, (z, sa, si, lab) in enumerate(zs):
        x = w / len(zs) * (i + .5)
        o += atoom(z, sa, x, 80, 0.62, ELZ_[z]['naam'] + 'atoom') + atoom(z, si, x, 250, 0.62, lab) + pijl(x, 145, x, 185)
    return svg(o, w, 340)
i_oef = (oef_fig('opl_1', 1, 'Tekenen: van atoom naar ion', 'De schillen en de kern zijn voorgetekend. Teken de elektronen in het atoom (boven) en in het ion (onder). Schrijf de notatie van het ion eronder.',
                 opg_ion([(12, 3, 2, 'ion: ...'), (8, 2, 2, 'ion: ...'), (13, 3, 2, 'ion: ...')]),
                 [('Magnesium', '2/8/2 → geeft 2 e⁻ af → 2/8 → Mg²⁺'), ('Zuurstof', '2/6 → neemt 2 e⁻ op → 2/8 → O²⁻'), ('Aluminium', '2/8/3 → geeft 3 e⁻ af → 2/8 → Al³⁺')],
                 'Na de ionvorming is de buitenste schil vol.', opl_ion([(12, [2, 8, 2], [2, 8], 'Mg²⁺'), (8, [2, 6], [2, 8], 'O²⁻'), (13, [2, 8, 3], [2, 8], 'Al³⁺')]))
         + oef_fig('opl_2', 2, 'Tekenen: zoek de fout', 'Bilal tekende een kaliumion (19 p⁺). Wat is er fout? Teken het juiste ion in de lege schillen.',
                   svg(atoom(19, [2, 8, 8, 2], 160, 110, 0.75, 'Bilal: kaliumion K⁺') + atoom(19, [0, 0, 0], 480, 110, 0.75, 'jouw tekening', leeg=True), 640, 230),
                   [('Kalium', '2/8/8/1: 1 valentie-elektron.'), ('Fout', 'Bilal voegde een elektron toe. Een metaal geeft elektronen af.'), ('Juist', 'K⁺: 2/8/8, 19 p⁺ en 18 e⁻.')],
                   'Een metaal geeft af, een niet-metaal neemt op.', svg(atoom(19, [2, 8, 8], 320, 110, 0.75, 'K⁺: 2/8/8', lading='+'), 640, 230))
         + oef('opl_3', 3, 'Welk ion?', 'Geef de notatie en de naam van het ion. Gebruik je PSE.<ol class="deelvragen" type="a"><li>calcium</li><li>fluor</li><li>kalium</li><li>zwavel</li><li>aluminium</li><li>broom</li></ol>', [
             ('a', 'Ca²⁺, calciumion'), ('b', 'F⁻, fluoride-ion'), ('c', 'K⁺, kaliumion'), ('d', 'S²⁻, sulfide-ion'), ('e', 'Al³⁺, aluminiumion'), ('f', 'Br⁻, bromide-ion')],
             'Groep → lading. Negatieve ionen eindigen op -ide-ion.')
         + oef('opl_4', 4, 'Protonen en elektronen tellen', 'Hoeveel protonen en hoeveel elektronen heeft het ion?<ol class="deelvragen" type="a"><li>Na⁺</li><li>O²⁻</li><li>Mg²⁺</li><li>Cl⁻</li></ol>', [
             ('a', '11 p⁺, 10 e⁻'), ('b', '8 p⁺, 10 e⁻'), ('c', '12 p⁺, 10 e⁻'), ('d', '17 p⁺, 18 e⁻')], 'Protonen = Z, dat verandert nooit. Elektronen = Z − lading.')
         + oef('opl_5', 5, 'Lading berekenen', 'Bereken de lading en geef de notatie.<ol class="deelvragen" type="a"><li>13 protonen en 10 elektronen</li><li>16 protonen en 18 elektronen</li><li>20 protonen en 18 elektronen</li></ol>', [
             ('a', '13 − 10 = +3 → Al³⁺'), ('b', '16 − 18 = −2 → S²⁻'), ('c', '20 − 18 = +2 → Ca²⁺')], 'Lading = protonen − elektronen. Het aantal protonen zegt welk element het is.')
         + oef('opl_6', 6, 'Redeneren: argon', 'Waarom vormt argon geen ion? Gebruik het woord edelgasconfiguratie.', [
             ('Argon', '2/8/8: de buitenste schil is al vol.'), ('Gevolg', 'Het hoeft geen elektronen af te geven of op te nemen.')], 'Argon heeft al een edelgasconfiguratie: het vormt geen ion.'))
i_sam = '''<p>Een <b>ion</b> is een geladen deeltje. Het ontstaat als een atoom elektronen afgeeft of opneemt, om een <b>edelgasconfiguratie</b> te krijgen.</p>
<p><b>Metalen</b> geven elektronen af: <b>positief ion</b> (Na⁺, Mg²⁺, Al³⁺). <b>Niet-metalen</b> nemen elektronen op: <b>negatief ion</b> (Cl⁻, O²⁻). Edelgassen vormen geen ionen.</p>
<p><b>Lading = protonen − elektronen.</b> Het aantal protonen verandert nooit. Groep Ia → 1+, IIa → 2+, IIIa → 3+, VIa → 2−, VIIa → 1−.</p>
<p><b>Naam</b>: positief ion = element + ion (natriumion); negatief ion = verkorte naam + -ide-ion (chloride-ion, oxide-ion).</p>'''
C['ion'] = dict(delen=[
 D('Een atoom geeft elektronen af of neemt er op, om een volle buitenste schil te krijgen. Dan is het geen neutraal atoom meer, maar een geladen ion.',
   ('Fluor wordt een ion', 'Fluor (Z = 9) heeft de configuratie 2/7. Welk ion vormt het?',
    [('Plaats', 'fluor staat in groep VIIa, rechts van de trap: een niet-metaal.'),
     ('Opnemen', 'met 1 elektron extra is de L-schil vol (2/8), zoals neon. Dat is makkelijker dan 7 afgeven.'),
     ('Lading', '9 protonen − 10 elektronen = −1, want er is één elektron meer dan protonen.')]),
   [('Waarom verandert het aantal protonen niet als een ion ontstaat?', 'Alleen de elektronen in de buitenste schil worden afgegeven of opgenomen. De kern blijft dezelfde.'),
    ('Waarom wordt een metaal een positief ion?', 'Het geeft elektronen af. Dan zijn er meer protonen (+) dan elektronen (−).')],
   ([('Wat is een edelgasconfiguratie?', 'een volle buitenste schil')],
    [('Metaal: afgeven of opnemen?', 'afgeven', 'opnemen'), ('Na⁺: hoeveel elektronen?', '10', '12')],
    [('Lading = …', 'protonen − elektronen', 'elektronen − protonen')]),
   'Geeft een atoom elektronen af, dan wordt het <b>positief</b>, niet negatief. Er blijven meer protonen dan elektronen over.'),
 D('Uit de groep in het PSE haal je de lading van het ion. De naam van een negatief ion eindigt op -ide-ion.',
   ('Zwavel', 'Geef de notatie en de naam van het ion van zwavel.',
    [('Groep', 'zwavel staat in groep VIa: 6 valentie-elektronen.'),
     ('Lading', 'het neemt 2 elektronen op voor een volle schil, dus de lading is 2−.'),
     ('Notatie en naam', 'S²⁻: verkorte naam sulf + -ide-ion = sulfide-ion.')]),
   [('Hoe schrijf je de lading van een ion met lading 1+?', 'Alleen het teken: Na⁺. Het getal 1 schrijf je niet.'),
    ('Wat is het verschil tussen de namen van Na⁺ en Cl⁻?', 'Een positief ion heet zoals het element + ion (natriumion). Een negatief ion krijgt -ide-ion (chloride-ion).')],
   ([('Groep van calcium?', 'IIa')],
    [('Notatie van het ion van calcium?', 'Ca²⁺', 'Ca⁺²'), ('Naam van O²⁻?', 'oxide-ion', 'zuurstofion')],
    [('Waar schrijf je de lading?', 'rechtsboven het symbool, eerst het getal, dan het teken')]),
   'Schrijf eerst het <b>getal</b>, dan het <b>teken</b>: Mg²⁺, niet Mg⁺².')],
 uitd=[('Uitdaging · Een geheim ion', 'Een ion heeft 18 elektronen en lading 2−. Welk element is het? Teken het atoom en het ion in het schillenmodel. Welk edelgas heeft dezelfde configuratie?',
        [('Protonen', 'lading = p − e → −2 = p − 18 → p = 16: zwavel.'), ('Configuratie', 'atoom 2/8/6 → ion 2/8/8.'), ('Edelgas', '2/8/8 is de configuratie van argon.')],
        'Het is het sulfide-ion S²⁻, met de configuratie van argon.',
        'Gebruik de formule lading = protonen − elektronen en reken het aantal protonen uit. Zoek dan het element in het PSE en teken.'),
       ('Uitdaging · Natrium en neon', 'Een natriumion en een neonatoom hebben allebei 10 elektronen (2/8). Zijn ze dan hetzelfde? Leg uit met protonen en lading.',
        [('Natriumion', '11 protonen, 10 elektronen: lading +1.'), ('Neon', '10 protonen, 10 elektronen: neutraal.'), ('Besluit', 'Het aantal protonen bepaalt het element. Ze hebben alleen dezelfde configuratie.')],
        'Zelfde elektronen, ander element: het aantal protonen beslist.', 'Vergelijk de kernen.'),
       ('Uitdaging · Voorspellen', 'Rubidium (Rb) staat in groep Ia, onder kalium. Selenium (Se) staat in groep VIa. Voorspel de notatie en de naam van hun ionen. Leg uit.',
        [('Rubidium', 'groep Ia: 1 valentie-elektron, afgeven → Rb⁺, rubidiumion.'), ('Selenium', 'groep VIa: 6 valentie-elektronen, 2 opnemen → Se²⁻, selenide-ion.')],
        'De groep voorspelt de lading, ook voor elementen die je niet kent.', None)],
 begrip=[('ion', 'geladen deeltje: een atoom dat elektronen afgaf of opnam'), ('positief ion', 'minder elektronen dan protonen; ontstaat uit een metaal'),
         ('negatief ion', 'meer elektronen dan protonen; ontstaat uit een niet-metaal'), ('lading', 'aantal protonen − aantal elektronen'),
         ('edelgasconfiguratie', 'volle buitenste schil'), ('-ide-ion', 'uitgang van de naam van een negatief ion, bv. chloride-ion')])

# ================================================================== T3 H1 SAMENSTELLING
s_doelen = ['met het <b>deeltjesmodel</b> het verschil uitleggen tussen een <b>enkelvoudige</b> en een <b>samengestelde stof</b>;',
            'het verschil uitleggen tussen een <b>analyse</b> en een <b>synthese</b>;',
            'de betekenis van een <b>index</b> beschrijven en <b>chemische formules</b> lezen;',
            'het verschil uitleggen tussen een <b>index</b> en een <b>coëfficiënt</b>;',
            'met de <b>formule</b> of de <b>naam</b> een stof indelen als enkelvoudig of samengesteld.']
s_vk = vk_('Een <b>zuivere stof</b> bestaat uit één soort deeltjes (thema 1).', 'Het verschil tussen een <b>fysisch</b> en een <b>chemisch</b> verschijnsel (thema 1).',
           'De <b>symbolen</b> van de elementen (thema 2).')
s1 = f'''<p>Een zuivere stof bestaat uit één soort deeltjes. Kijk nu naar de <b>atomen in één deeltje</b>.</p>
{kader('Definitie', '<ul><li>Een <b>enkelvoudige stof</b> bestaat uit deeltjes met <b>één soort atomen</b>.</li><li>Een <b>samengestelde stof</b> bestaat uit deeltjes met <b>twee of meer soorten atomen</b>.</li></ul>')}
{figuur(fig_stoffen(), 'Het deeltjesmodel. Elke kleur is één soort atoom.')}
{kader('Enkelvoudig of samengesteld? Kijk naar de formule of de naam', '<ul><li><b>Eén symbool</b> in de formule (O₂, Fe, He): <b>enkelvoudig</b>.</li><li><b>Twee of meer verschillende symbolen</b> (H₂O, NaCl): <b>samengesteld</b>.</li><li>De naam helpt: zuurstof<b>gas</b>, stikstof<b>gas</b> en een metaal zijn enkelvoudig. Natrium<b>chloride</b> en koolstof<b>dioxide</b> zijn samengesteld.</li></ul>')}
{tool('chemie-samenstelling.html#lesA', 'Bekijk het deeltjesmodel van stoffen in de tool')}'''
s2 = f'''{kader('Definitie', '<ul><li>Bij een <b>analyse</b> ontleed je een samengestelde stof in eenvoudigere stoffen.</li><li>Bij een <b>synthese</b> maak je een samengestelde stof uit eenvoudigere stoffen.</li></ul>')}
{figuur(fig_elektrolyse(), 'Elektrolyse van water: een analyse. Met elektrische energie ontleed je water in waterstofgas en zuurstofgas.')}
<p>Een analyse met <b>elektrische energie</b> heet een <b>elektrolyse</b>. Een analyse met <b>warmte</b> heet een <b>thermolyse</b>. Verwarm je suiker sterk, dan blijven zwarte koolstof en waterdamp over. Suiker is dus een samengestelde stof.</p>
<p>Omgekeerd verbrandt waterstofgas met zuurstofgas tot water: dat is een <b>synthese</b>.</p>
{tool('chemie-samenstelling.html#lesA', 'Bekijk analyse en synthese in de tool')}
{denk('denk_1', 'Kan je zuurstofgas (O₂) ontleden in eenvoudigere stoffen?', [
  ('Formule', 'O₂ bevat maar één soort atomen: het is een enkelvoudige stof.'), ('Analyse', 'Een analyse kan alleen bij een samengestelde stof.')], 'Nee: een enkelvoudige stof kan je niet verder ontleden.')}'''
s3 = f'''<p>Een <b>formule</b> zegt welke atomen in één deeltje zitten, en hoeveel. Bij een ionverbinding (zoals NaCl) geeft de formule de verhouding van de ionen.</p>
{figuur(tf('lesB svg[viewBox="0 0 560 170"]', 520), '')}
{kader('Index en coëfficiënt', '<ul><li>De <b>index</b> is het kleine getal <b>rechtsonder</b> een symbool. Hij zegt hoeveel atomen van die soort in <b>één deeltje</b> zitten. Geen index = 1.</li><li>De <b>coëfficiënt</b> is het grote getal <b>vóór</b> de formule. Hij zegt hoeveel <b>deeltjes</b> er zijn. Geen coëfficiënt = 1.</li></ul>')}
{ttabel(['Notatie', 'Deeltjes', 'Atomen per deeltje', 'Atomen in totaal'], [
  ['O₂', '1', '2 O', '2 O'], ['3 O₂', '3', '2 O', '6 O'], ['CO₂', '1', '1 C en 2 O', '1 C en 2 O'], ['2 H₂O', '2', '2 H en 1 O', '4 H en 2 O']])}
{tool('chemie-samenstelling.html#lesB', 'Lees formules met de formulelezer')}'''
def dozen(titels, inhoud=None):
    o = ''
    for i, ti in enumerate(titels):
        x = 15 + i * 210
        o += doos(x, 15, 190, 120, inhoud[i] if inhoud else '', ti)
    return svg(o, 15 + 210 * len(titels), 170)
s_oef = (oef_fig('opl_1', 1, 'Tekenen: het deeltjesmodel', 'Teken het deeltjesmodel in elke doos. Gebruik een andere kleur voor elke soort atoom. Is de stof enkelvoudig of samengesteld?',
                 dozen(['3 H₂O', '2 N₂', '2 CO₂']),
                 [('3 H₂O', '3 deeltjes, elk 2 H en 1 O: samengesteld'), ('2 N₂', '2 deeltjes, elk 2 N: enkelvoudig'), ('2 CO₂', '2 deeltjes, elk 1 C en 2 O: samengesteld')],
                 'De coëfficiënt = aantal deeltjes; de index = atomen in één deeltje.',
                 dozen(['3 H₂O', '2 N₂', '2 CO₂'], [deeltje(60, 50, 'H2O') + deeltje(140, 55, 'H2O') + deeltje(100, 105, 'H2O'),
                                                     deeltje(270, 55, 'N2') + deeltje(330, 100, 'N2'), deeltje(485, 55, 'CO2') + deeltje(535, 105, 'CO2')]))
         + oef_fig('opl_2', 2, 'Tekenen: van tekening naar formule', 'Schrijf onder elke doos de formule met de juiste coëfficiënt. Is de stof enkelvoudig of samengesteld?',
                   dozen(['...', '...', '...'], [deeltje(60, 50, 'O2') + deeltje(140, 55, 'O2') + deeltje(70, 105, 'O2') + deeltje(150, 108, 'O2'),
                                                 deeltje(265, 55, 'CH4') + deeltje(340, 100, 'CH4'), deeltje(470, 50, 'HCl') + deeltje(550, 60, 'HCl') + deeltje(505, 108, 'HCl')]),
                   [('Doos 1', '4 O₂: enkelvoudig'), ('Doos 2', '2 CH₄: samengesteld'), ('Doos 3', '3 HCl: samengesteld')], 'Tel eerst de deeltjes, dan de atomen in één deeltje.',
                   svg(t(110, 30, '4 O₂', INK, size=18) + t(320, 30, '2 CH₄', INK, size=18) + t(530, 30, '3 HCl', INK, size=18), 640, 45))
         + oef('opl_3', 3, 'Formules lezen', 'Hoeveel deeltjes? Hoeveel atomen van elke soort in totaal?<ol class="deelvragen" type="a"><li>4 H₂</li><li>NaCl</li><li>2 NH₃</li><li>3 H₂SO₄</li></ol>', [
             ('a', '4 deeltjes; 8 H'), ('b', '1 deeltje (formule-eenheid); 1 Na en 1 Cl'), ('c', '2 deeltjes; 2 N en 6 H'), ('d', '3 deeltjes; 6 H, 3 S en 12 O')],
             'Totaal = coëfficiënt × index.')
         + oef('opl_4', 4, 'Enkelvoudig of samengesteld?', '<ol class="deelvragen" type="a"><li>He</li><li>CH₄</li><li>Cl₂</li><li>magnesiumoxide</li><li>koper</li><li>stikstofgas</li></ol>', [
             ('a', 'enkelvoudig'), ('b', 'samengesteld'), ('c', 'enkelvoudig'), ('d', 'samengesteld'), ('e', 'enkelvoudig'), ('f', 'enkelvoudig')],
             'Tel de soorten symbolen, of kijk naar de naam.')
         + oef('opl_5', 5, 'Analyse of synthese?', '<ol class="deelvragen" type="a"><li>Koper en zwavel reageren tot kopersulfide.</li><li>Kwikoxide ontleedt bij verwarmen in kwik en zuurstofgas.</li><li>Met stroom ontleed je keukenzout in natrium en chloorgas.</li></ol>', [
             ('a', 'synthese'), ('b', 'analyse door warmte: thermolyse'), ('c', 'analyse door elektrische energie: elektrolyse')],
             'Analyse: één stof wordt meer, eenvoudigere stoffen. Synthese: omgekeerd.')
         + oef('opl_6', 6, 'Redeneren: index of coëfficiënt', 'Yassin schrijft voor "drie watermoleculen" H₆O₃. Wat is er fout?', [
             ('H₆O₃', 'De index verandert het deeltje zelf: dit is één ander deeltje.'), ('Juist', 'Drie deeltjes water: 3 H₂O. Je zet een coëfficiënt vóór de formule.')],
             'Meer deeltjes = coëfficiënt; de index blijft.'))
s_sam = '''<p><b>Enkelvoudige stof</b>: deeltjes met één soort atomen (O₂, Fe). <b>Samengestelde stof</b>: deeltjes met twee of meer soorten atomen (H₂O, CO₂).</p>
<p><b>Analyse</b>: een samengestelde stof ontleden in eenvoudigere stoffen (elektrolyse, thermolyse). <b>Synthese</b>: een samengestelde stof maken uit eenvoudigere stoffen.</p>
<p><b>Index</b> (klein, rechtsonder): atomen van die soort in één deeltje. <b>Coëfficiënt</b> (groot, vooraan): aantal deeltjes. Geen getal = 1.</p>'''
C['samen'] = dict(delen=[
 D('Kijk naar één deeltje. Zit er één soort atoom in, dan is de stof enkelvoudig. Zitten er meer soorten in, dan is ze samengesteld.',
   ('Koolstofdioxide', 'Is koolstofdioxide (CO₂) een enkelvoudige of een samengestelde stof?',
    [('Symbolen tellen', 'in CO₂ staan twee verschillende symbolen: C en O.'), ('Deeltje', 'één deeltje bevat dus twee soorten atomen.'), ('Besluit', 'samengestelde stof. Ook de naam (-dioxide) wijst daarop.')]),
   [('Is zuurstofgas (O₂) een samengestelde stof, want het deeltje heeft twee atomen?', 'Nee. Er zit maar één soort atoom in: het is enkelvoudig.'),
    ('Wat is het verschil tussen een samengestelde stof en een mengsel?', 'Een samengestelde stof heeft één soort deeltjes. Een mengsel heeft twee of meer soorten deeltjes.')],
   ([('Wat is een zuivere stof?', 'één soort deeltjes')],
    [('Fe: enkelvoudig of samengesteld?', 'enkelvoudig'), ('H₂: enkelvoudig of samengesteld?', 'enkelvoudig', 'samengesteld, want 2 atomen')],
    [('Waar kijk je naar?', 'het aantal soorten atomen in één deeltje')]),
   'Tel de <b>soorten</b> atomen, niet het <b>aantal</b> atomen. O₂ heeft 2 atomen, maar die zijn van dezelfde soort.'),
 D('Een samengestelde stof kan je ontleden in eenvoudigere stoffen: een analyse. Omgekeerd maak je ze uit eenvoudigere stoffen: een synthese.',
   ('Suiker verwarmen', 'Je verwarmt suiker sterk. Er blijft een zwarte stof over en er ontsnapt waterdamp. Wat besluit je?',
    [('Wat gebeurt er?', 'uit één stof ontstaan twee nieuwe stoffen: koolstof en water.'), ('Soort', 'een stof wordt ontleed, met warmte: een analyse (thermolyse).'), ('Besluit', 'suiker is een samengestelde stof, want je kan ze ontleden.')]),
   [('Waarom kan je ijzer niet ontleden?', 'IJzer is een enkelvoudige stof: er zit maar één soort atoom in.'),
    ('Wat is het verschil tussen een elektrolyse en een thermolyse?', 'Allebei analyses. Een elektrolyse gebruikt elektrische energie, een thermolyse warmte.')],
   ([('Elektrolyse van water: welke gassen?', 'waterstofgas en zuurstofgas')],
    [('Water maken uit waterstofgas en zuurstofgas: analyse of synthese?', 'synthese', 'analyse')],
    [('Analyse = …', 'een samengestelde stof ontleden in eenvoudigere stoffen')])),
 D('Een formule zegt welke en hoeveel atomen in één deeltje zitten. De index staat rechtsonder, de coëfficiënt vooraan.',
   ('2 CO₂ lezen', 'Hoeveel deeltjes en hoeveel atomen staan er in 2 CO₂?',
    [('Coëfficiënt', 'de 2 vooraan: 2 deeltjes.'), ('Index', 'C heeft geen index (1), O heeft index 2: elk deeltje heeft 1 C en 2 O.'), ('Totaal', '2 × 1 = 2 C en 2 × 2 = 4 O, want je vermenigvuldigt met de coëfficiënt.')]),
   [('Wat verandert er als je de index van een formule verandert?', 'Je maakt een andere stof: H₂O is water, H₂O₂ is waterstofperoxide.'),
    ('Wat betekent een formule zonder coëfficiënt?', 'Eén deeltje.')],
   ([('Wat is het symbool van stikstof?', 'N')],
    [('3 O₂: hoeveel O-atomen?', '6', '5'), ('Index van H in CH₄?', '4')],
    [('Index of coëfficiënt: welke zegt het aantal deeltjes?', 'de coëfficiënt', 'de index')]),
   'Bij <b>H₂O</b> hoort de 2 bij <b>H</b>, niet bij O. Een index geldt alleen voor het symbool er vlak vóór.')],
 uitd=[('Uitdaging · Ammoniak', 'Ammoniak (NH₃) ontleedt in stikstofgas en waterstofgas. Is ammoniak enkelvoudig of samengesteld? Is dit een analyse of een synthese? Teken 2 deeltjes ammoniak en de deeltjes die ontstaan.',
        [('Soort stof', 'NH₃ heeft twee soorten atomen: samengesteld.'), ('Soort reactie', 'één stof ontleedt in eenvoudigere stoffen: analyse.'),
         ('Tekening', '2 NH₃ = 2 N en 6 H → 1 N₂ en 3 H₂.')], 'Ammoniak is samengesteld; het ontleden is een analyse.',
        'Zoek eerst het soort stof met de formule. Beslis dan analyse of synthese. Tel tot slot de atomen om te tekenen.'),
       ('Uitdaging · Mengsel of samengestelde stof?', 'In doos A zitten H₂-deeltjes en O₂-deeltjes door elkaar. In doos B zitten H₂O-deeltjes. Welke doos is een mengsel en welke een samengestelde stof? Kan je de stof in doos B scheiden met een scheidingstechniek?',
        [('Doos A', 'twee soorten deeltjes: een mengsel van twee enkelvoudige stoffen.'), ('Doos B', 'één soort deeltjes met twee soorten atomen: een samengestelde stof.'),
         ('Scheiden', 'nee: water kan je alleen met een chemische reactie (analyse) ontleden.')], 'Een mengsel scheid je fysisch, een samengestelde stof ontleed je chemisch.',
        'Gebruik thema 1 en dit hoofdstuk.'),
       ('Uitdaging · Methaan verbrandt', 'Aardgas (CH₄) verbrandt: CH₄ + 2 O₂ → CO₂ + 2 H₂O. Tel de atomen van elke soort links en rechts. Welke stoffen zijn enkelvoudig, welke samengesteld? Teken één deeltje van elke stof. Is dit een analyse, een synthese of geen van beide?',
        [('Links', 'C: 2; H: 2 · 4 = 8; O: 4 · 2 = 8.'), ('Rechts', 'C: 2; O: 2 · 2 + 4 = 8; H: 4 · 2 = 8: evenveel.'), ('Soort stof', 'O₂ is enkelvoudig; CH₄, CO₂ en H₂O zijn samengesteld.'),
         ('Soort reactie', 'twee stoffen worden twee andere stoffen: geen analyse (één stof wordt meerdere) en geen synthese (meerdere stoffen worden één).')],
        'Links en rechts evenveel atomen; alleen zuurstofgas is enkelvoudig; geen analyse en geen synthese.', None)],
 begrip=[('enkelvoudige stof', 'deeltjes met één soort atomen'), ('samengestelde stof', 'deeltjes met twee of meer soorten atomen'),
         ('analyse', 'een samengestelde stof ontleden in eenvoudigere stoffen'), ('synthese', 'een samengestelde stof maken uit eenvoudigere stoffen'),
         ('elektrolyse', 'analyse met elektrische energie'), ('thermolyse', 'analyse met warmte'), ('formule', 'welke en hoeveel atomen in één deeltje'),
         ('index', 'klein getal rechtsonder: atomen van die soort in één deeltje'), ('coëfficiënt', 'groot getal vooraan: aantal deeltjes')])

# ================================================================== T3 H2 BINDINGEN
b_doelen = ['uitleggen hoe een <b>ionbinding</b>, een <b>atoombinding</b> en een <b>metaalbinding</b> tot stand komen;',
            'met het <b>PSE</b> samengestelde stoffen indelen als <b>ionverbinding</b> of <b>covalente verbinding</b>.']
b_vk = vk_('<b>Metalen</b> en <b>niet-metalen</b> in het PSE, en de <b>valentie-elektronen</b> (thema 2).', 'De <b>edelgasconfiguratie</b> (thema 2).',
           '<b>Ionvorming</b>: metalen geven elektronen af, niet-metalen nemen er op (thema 2, hoofdstuk 4).', 'Een <b>formule</b> lezen (hoofdstuk 1).')
b1 = f'''<p>Atomen binden met elkaar om een <b>edelgasconfiguratie</b> te krijgen: een volle buitenste schil. Welke binding het wordt, lees je af in het PSE.</p>
{ttabel(['Atomen', 'Binding', 'Wat gebeurt er?', 'Voorbeeld'], [
  ['metaal + niet-metaal', '<b>ionbinding</b>', 'het metaal geeft elektronen <b>af</b> aan het niet-metaal', 'NaCl, MgO'],
  ['niet-metaal + niet-metaal', '<b>atoombinding</b>', 'de atomen <b>delen</b> elektronen', 'H₂O, CO₂, Cl₂'],
  ['metaal + metaal', '<b>metaalbinding</b>', 'de atomen geven elektronen af; die bewegen <b>vrij</b> tussen de ionen', 'Fe, Cu']])}
{figuur(fig_ionbinding(), 'Natrium geeft één elektron af aan chloor. Er ontstaan Na⁺ en Cl⁻. Die trekken elkaar aan: zo ontstaat keukenzout.')}
{kader('Ionbinding', '<p>Een <b>ionbinding</b> is de aantrekking tussen <b>positieve</b> en <b>negatieve ionen</b>. Het metaal geeft elektronen af, het niet-metaal neemt ze op. Een stof met ionbindingen is een <b>ionverbinding</b>.</p>')}
<p>In keukenzout zitten heel veel Na⁺- en Cl⁻-ionen om en om in een <b>ionrooster</b>. De formule NaCl zegt: evenveel Na⁺ als Cl⁻.</p>
{tool('chemie-samenstelling.html#lesC', 'Bekijk de ionbinding in de tool')}'''
b2 = f'''{kader('Atoombinding', '<p>Bij een <b>atoombinding</b> <b>delen</b> twee niet-metaalatomen elektronen. Elk atoom levert één elektron: samen vormen ze een <b>gemeenschappelijk elektronenpaar</b>. Een stof met atoombindingen is een <b>covalente verbinding</b> (of een enkelvoudige stof zoals H₂).</p>')}
{figuur(tf('ab-svg', 420), 'Twee waterstofatomen delen hun elektron. Zo heeft elk atoom 2 elektronen in de K-schil, zoals helium.')}
<p>Bij een atoombinding <b>ontstaan geen ionen</b>. Er wordt niets afgegeven: de elektronen zijn van de twee atomen samen. Zo ontstaan <b>moleculen</b>, zoals H₂, Cl₂, H₂O en CO₂.</p>
{tool('chemie-samenstelling.html#lesC', 'Bekijk de atoombinding in de tool')}
{denk('denk_1', 'Waarom vormen chloor en waterstof (HCl) geen ionbinding?', [
  ('PSE', 'Waterstof en chloor zijn allebei niet-metalen.'), ('Gevolg', 'Geen van beide geeft makkelijk elektronen af: ze delen een elektronenpaar.')], 'Twee niet-metalen: een atoombinding. HCl is een covalente verbinding.')}'''
b3 = f'''{kader('Metaalbinding', '<p>In een metaal geven alle atomen hun valentie-elektronen af. Er blijven <b>positieve metaalionen</b> op vaste plaatsen. De elektronen bewegen <b>vrij</b> tussen de ionen en houden ze samen: dat is de <b>metaalbinding</b>.</p>')}
{figuur(fig_metaal(), 'Een metaalrooster: positieve ionen in een zee van vrije elektronen.')}
<p>Door die <b>vrije elektronen</b> geleiden metalen goed elektrische stroom en warmte. Een koperdraad in een kabel is daar een voorbeeld van.</p>
{tool('chemie-samenstelling.html#lesC', 'Bekijk de metaalbinding in de tool')}'''
b_oef = (oef_fig('opl_1', 1, 'Tekenen: ionbinding', 'De schillen en de kernen zijn voorgetekend. Teken de elektronen van een magnesiumatoom en een zuurstofatoom. Teken met een pijl hoe de elektronen overgaan. Teken daarna de twee ionen en schrijf hun notatie.',
                 svg(atoom(12, [0, 0, 0], 130, 100, 0.65, 'magnesiumatoom', leeg=True) + atoom(8, [0, 0], 400, 100, 0.65, 'zuurstofatoom', leeg=True)
                     + atoom(12, [0, 0], 130, 300, 0.65, 'ion: ...', leeg=True) + atoom(8, [0, 0], 400, 300, 0.65, 'ion: ...', leeg=True), 560, 400),
                 [('Magnesium', '2/8/2 → geeft 2 e⁻ af → Mg²⁺ (2/8)'), ('Zuurstof', '2/6 → neemt 2 e⁻ op → O²⁻ (2/8)'), ('Binding', 'Mg²⁺ en O²⁻ trekken elkaar aan: ionbinding, MgO')],
                 'Metaal + niet-metaal: het metaal geeft elektronen af aan het niet-metaal.',
                 svg(atoom(12, [2, 8, 2], 130, 100, 0.65, 'Mg 2/8/2') + atoom(8, [2, 6], 400, 100, 0.65, 'O 2/6') + pijl(190, 80, 350, 80, ROOD) + t(270, 70, '2 e⁻', ROOD, size=13)
                     + atoom(12, [2, 8], 130, 300, 0.65, 'Mg²⁺', lading='2+') + atoom(8, [2, 8], 400, 300, 0.65, 'O²⁻', lading='2−'), 560, 400))
         + oef_fig('opl_2', 2, 'Tekenen: atoombinding', 'Teken in het deeltjesmodel 2 moleculen chloorgas (Cl₂) en 2 moleculen waterstofchloride (HCl). Duid bij één molecule HCl het gemeenschappelijke elektronenpaar aan met twee bolletjes tussen de atomen.',
                   dozen(['2 Cl₂', '2 HCl']),
                   [('2 Cl₂', '2 deeltjes van 2 groene atomen'), ('2 HCl', '2 deeltjes van 1 H en 1 Cl'), ('Elektronenpaar', 'tussen H en Cl: elk atoom levert 1 elektron')],
                   'Twee niet-metalen delen een elektronenpaar.', dozen(['2 Cl₂', '2 HCl'], [deeltje(60, 55, 'Cl2') + deeltje(140, 100, 'Cl2'), deeltje(270, 55, 'HCl') + deeltje(340, 100, 'HCl')]))
         + oef('opl_3', 3, 'Welke binding?', 'Welke binding zit in de stof? Gebruik je PSE.<ol class="deelvragen" type="a"><li>KCl</li><li>CH₄</li><li>Cu</li><li>CaO</li><li>O₂</li><li>NH₃</li></ol>', [
             ('a', 'K metaal + Cl niet-metaal: ionbinding'), ('b', 'twee niet-metalen: atoombinding'), ('c', 'metaal: metaalbinding'), ('d', 'ionbinding'), ('e', 'atoombinding'), ('f', 'atoombinding')],
             'Metaal + niet-metaal = ion; niet-metaal + niet-metaal = atoom; metaal + metaal = metaal.')
         + oef('opl_4', 4, 'Ionverbinding of covalente verbinding?', '<ol class="deelvragen" type="a"><li>natriumchloride</li><li>water</li><li>magnesiumoxide</li><li>koolstofdioxide</li></ol>', [
             ('a', 'ionverbinding'), ('b', 'covalente verbinding'), ('c', 'ionverbinding'), ('d', 'covalente verbinding')], 'Zoek in het PSE of er een metaal in zit.')
         + oef('opl_5', 5, 'Redeneren: koperdraad', 'Waarom gebruikt men koper in elektrische kabels? Gebruik het woord metaalbinding.', [
             ('Metaalbinding', 'In koper zitten positieve ionen en vrije elektronen.'), ('Geleiden', 'De vrije elektronen kunnen bewegen: ze geleiden stroom.')], 'Door de vrije elektronen van de metaalbinding geleidt koper goed.'))
b_sam = '''<p>Atomen binden om een <b>edelgasconfiguratie</b> te krijgen. Het PSE zegt welke binding het wordt.</p>
<p><b>Ionbinding</b> (metaal + niet-metaal): het metaal geeft elektronen af, het niet-metaal neemt ze op; + en − ionen trekken elkaar aan. Stof: <b>ionverbinding</b> (NaCl).</p>
<p><b>Atoombinding</b> (niet-metaal + niet-metaal): de atomen delen een <b>gemeenschappelijk elektronenpaar</b>. Stof: <b>covalente verbinding</b> (H₂O, CO₂).</p>
<p><b>Metaalbinding</b> (metaal): positieve metaalionen en <b>vrije elektronen</b>. Daardoor geleiden metalen.</p>'''
C['bind'] = dict(delen=[
 D('Atomen binden om een volle buitenste schil te krijgen. Is het een metaal met een niet-metaal, dan geeft het metaal elektronen af: een ionbinding.',
   ('Kaliumchloride', 'Welke binding zit in KCl? Hoe ontstaat ze?',
    [('PSE', 'kalium staat links van de trap (metaal), chloor rechts (niet-metaal).'), ('Elektronen', 'kalium geeft 1 elektron af aan chloor: K⁺ en Cl⁻, want zo krijgen ze allebei een volle schil.'),
     ('Binding', 'de + en − ionen trekken elkaar aan: een ionbinding. KCl is een ionverbinding.')]),
   [('Waarom trekken Na⁺ en Cl⁻ elkaar aan?', 'Ze hebben een tegengestelde lading: + en − trekken elkaar aan.'),
    ('Hoe weet je met het PSE dat er een ionbinding is?', 'Er zit een metaal (links van de trap) en een niet-metaal (rechts) in de stof.')],
   ([('Wat doet een metaal met zijn valentie-elektronen?', 'afgeven')],
    [('MgO: welke binding?', 'ionbinding'), ('Welke ionen in NaCl?', 'Na⁺ en Cl⁻', 'Na en Cl')],
    [('Ionbinding: tussen welke atomen?', 'metaal en niet-metaal')]),
   'Een ionbinding is <b>geen</b> gedeeld elektronenpaar. De elektronen gaan van het metaal <b>naar</b> het niet-metaal.'),
 D('Twee niet-metalen geven geen elektronen af. Ze delen elk één elektron: een gemeenschappelijk elektronenpaar.',
   ('Water', 'Welke binding is er tussen O en H in water?',
    [('PSE', 'zuurstof en waterstof zijn allebei niet-metalen.'), ('Delen', 'zuurstof (2/6) heeft 2 elektronen tekort; het deelt met elk H-atoom één elektronenpaar.'),
     ('Binding', 'twee atoombindingen. Water is een covalente verbinding.')]),
   [('Ontstaan er ionen bij een atoombinding?', 'Nee. De atomen delen de elektronen, niemand geeft af.'),
    ('Is H₂ een covalente verbinding?', 'Nee, H₂ is een enkelvoudige stof, maar er zit wel een atoombinding in.')],
   ([('Is waterstof een metaal?', 'nee, een niet-metaal')],
    [('CO₂: welke binding?', 'atoombinding', 'ionbinding'), ('Hoeveel elektronen in een gemeenschappelijk elektronenpaar?', '2')],
    [('Atoombinding: wat gebeurt er met de elektronen?', 'ze worden gedeeld')]),
   'Waterstof staat <b>links</b> in het PSE, maar is een <b>niet-metaal</b>. HCl heeft dus een atoombinding.'),
 D('In een metaal geven alle atomen hun valentie-elektronen af. Die vrije elektronen houden de positieve ionen samen.',
   ('Aluminiumfolie', 'Waarom geleidt aluminiumfolie stroom?',
    [('Soort stof', 'aluminium is een metaal: metaalbinding.'), ('Bouw', 'positieve aluminiumionen op vaste plaatsen, met vrije elektronen ertussen.'), ('Gevolg', 'de vrije elektronen kunnen bewegen, dus het metaal geleidt.')]),
   [('Wat houdt de positieve ionen in een metaal samen?', 'De vrije elektronen die tussen de ionen bewegen.'),
    ('Waarom geleidt keukenzout als vaste stof geen stroom, en koper wel?', 'In koper bewegen vrije elektronen. In vast zout zitten de ionen vast en zijn er geen vrije elektronen.')],
   ([('Noem een metaal uit de keuken.', 'aluminium, ijzer, koper')],
    [('Waaruit bestaat een metaalrooster?', 'positieve ionen en vrije elektronen')],
    [('Welke binding geleidt stroom als vaste stof?', 'de metaalbinding')]))],
 uitd=[('Uitdaging · Drie stoffen', 'Je hebt calciumchloride (CaCl₂), ammoniak (NH₃) en ijzer (Fe). Geef bij elke stof de binding, en zeg of het een ionverbinding, een covalente verbinding of een enkelvoudige stof is. Leg met het PSE uit.',
        [('CaCl₂', 'Ca metaal + Cl niet-metaal: ionbinding, ionverbinding.'), ('NH₃', 'N en H niet-metalen: atoombinding, covalente verbinding.'), ('Fe', 'één metaal: metaalbinding, enkelvoudige stof.')],
        'Het PSE beslist: metaal of niet-metaal.',
        'Zoek elk symbool op in het PSE. Noteer metaal of niet-metaal. Kies dan de binding met de tabel uit deel 1. Gebruik ook hoofdstuk 1 voor enkelvoudig of samengesteld.'),
       ('Uitdaging · Aluminiumoxide', 'Aluminium (atoomnummer 13) reageert met zuurstof (atoomnummer 8). Leid met de elektronenconfiguratie af welke ionen ontstaan. Stel de formule van aluminiumoxide op en leg uit waarom het niet AlO is. Controleer dat het geheel neutraal is.',
        [('Aluminium', '2/8/3: geeft 3 elektronen af, wordt Al³⁺.'), ('Zuurstof', '2/6: neemt 2 elektronen op, wordt O²⁻.'),
         ('Formule', 'Al gaat per 3, O per 2: het kleinste gemeenschappelijke veelvoud is 6. Dus 2 Al³⁺ (6 elektronen af) en 3 O²⁻ (6 elektronen op): Al₂O₃.'), ('Controle', '2 · (+3) + 3 · (−2) = 0: neutraal. AlO zou +3 − 2 = +1 geven.')],
        'Al₂O₃: evenveel elektronen afgegeven als opgenomen.', 'Bepaal eerst voor elk atoom hoeveel elektronen het afgeeft of opneemt. Zoek dan hoeveel atomen van elk je nodig hebt.'),
       ('Uitdaging · Zout in water', 'Opgelost keukenzout geleidt stroom, opgeloste suiker niet. Wat zegt dat over de binding in de twee stoffen?',
        [('Zout', 'ionverbinding: in water bewegen de geladen ionen vrij en geleiden ze.'), ('Suiker', 'covalente verbinding: moleculen zonder lading, ze geleiden niet.')],
        'Geladen deeltjes die kunnen bewegen geleiden stroom.', None)],
 begrip=[('ionbinding', 'aantrekking tussen positieve en negatieve ionen (metaal + niet-metaal)'), ('ionverbinding', 'samengestelde stof met ionbindingen, bv. NaCl'),
         ('ionrooster', 'positieve en negatieve ionen om en om'), ('atoombinding', 'twee niet-metaalatomen delen een elektronenpaar'),
         ('gemeenschappelijk elektronenpaar', 'twee elektronen die twee atomen samen delen'), ('covalente verbinding', 'samengestelde stof met atoombindingen, bv. H₂O'),
         ('molecule', 'deeltje van atomen met atoombindingen'), ('metaalbinding', 'positieve metaalionen samengehouden door vrije elektronen'), ('vrije elektronen', 'elektronen die tussen de metaalionen bewegen')])

# ================================================================== T4 H1 REACTIEWETTEN
r_doelen = ['de begrippen <b>reactievergelijking</b>, <b>aflopende reactie</b>, <b>reagentia</b> en <b>reactieproducten</b> gebruiken;',
            'de <b>wet van behoud van massa</b> (Lavoisier) geven en gebruiken;', 'de <b>wet van behoud van atomen</b> geven en gebruiken;',
            'een reactievergelijking <b>uitbalanceren</b>.']
r_vk = vk_('Het verschil tussen een <b>chemisch</b> en een <b>fysisch</b> verschijnsel (thema 1).', 'Formules lezen: <b>index</b> en <b>coëfficiënt</b> (thema 3).',
           'Het <b>deeltjesmodel</b> van een stof (thema 3).')
r1 = f'''<p>Bij een chemische reactie verdwijnen stoffen en ontstaan er <b>nieuwe stoffen</b>. Je schrijft dat op met een <b>reactievergelijking</b>.</p>
{figuur(tf('lesA svg[viewBox="0 0 600 190"]', 560), '')}
<p>Wat gebeurt er met de deeltjes? Kijk naar het <b>model</b>: de atomen blijven dezelfde, maar ze worden anders gegroepeerd.</p>
{figuur(fig_reactiemodel(), 'Modelvoorstelling van de reactie 2 H₂ + O₂ → 2 H₂O: links de reagentia, rechts de reactieproducten.')}
{kader('Reagentia en reactieproducten', '<ul><li>Links van de pijl staan de <b>reagentia</b>: de stoffen die reageren.</li><li>Rechts van de pijl staan de <b>reactieproducten</b>: de stoffen die ontstaan.</li><li>Lees de pijl als ‘<b>reageert tot</b>’.</li></ul>')}
{kader('Aflopende reactie', '<p>Een <b>aflopende reactie</b> verloopt in één richting, tot minstens één reagens volledig op is. Je schrijft één pijl: →.</p>')}
{tool('chemie-reactie.html#lesA', 'Bekijk de reactievergelijking in de tool')}'''
r2 = f'''{kader('Wet van behoud van massa (Lavoisier)', '<p>Bij een chemische reactie is de <b>totale massa van de reagentia</b> gelijk aan de <b>totale massa van de reactieproducten</b>.</p>')}
{figuur(tf('la-svg', 420), 'Azijn en bakpoeder reageren in een gesloten fles. Er ontstaat een gas, maar de massa blijft gelijk.')}
<p>In een <b>open fles</b> lijkt de massa te dalen: het gas (koolstofdioxide) ontsnapt in de lucht. De massa is niet verdwenen, ze zit in het gas.</p>
{tool('chemie-reactie.html#lesA', 'Doe de proef in de tool: open of dicht')}
{denk('denk_1', '56 g ijzer reageert volledig met 32 g zwavel tot ijzersulfide. Hoeveel ijzersulfide ontstaat er?', [
  ('Wet', 'massa reagentia = massa reactieproducten'), ('Invullen', '56 g + 32 g = 88 g')], 'Er ontstaat 88 g ijzersulfide.')}'''
r3 = f'''{kader('Wet van behoud van atomen', '<p>Bij een chemische reactie gaan er <b>geen atomen verloren</b> en komen er <b>geen atomen bij</b>. De atomen worden alleen <b>anders gegroepeerd</b>. Links en rechts van de pijl staan evenveel atomen van elke soort.</p>')}
{figuur(fig_balans(), 'Links: 4 H en 2 O. Rechts: 4 H en 2 O. De atomen zijn anders gegroepeerd.')}
<p>Een reactievergelijking die klopt met deze wet, is <b>uitgebalanceerd</b>. Je balanceert met <b>coëfficiënten</b>.</p>
{tool('chemie-reactie.html#lesB', 'Balanceer reacties in de tool')}'''
r_oef = (oef_fig('opl_1', 1, 'Tekenen: atomen tellen', 'Teken het deeltjesmodel van de reagentia en van de reactieproducten: N₂ + 3 H₂ → 2 NH₃. Tel de atomen links en rechts.',
                 dozen(['N₂ + 3 H₂', '2 NH₃']),
                 [('Links', '1 N₂ en 3 H₂: 2 N en 6 H'), ('Rechts', '2 NH₃: 2 N en 6 H')], 'Links en rechts evenveel atomen: de reactie is uitgebalanceerd.',
                 dozen(['N₂ + 3 H₂', '2 NH₃'], [deeltje(60, 50, 'N2') + deeltje(140, 50, 'H2') + deeltje(70, 105, 'H2') + deeltje(150, 105, 'H2'),
                                               deeltje(270, 70, 'NH3') + deeltje(345, 95, 'NH3')]))
         + oef_fig('opl_2', 2, 'Tekenen: balanceer met een tekening', 'Waterstofgas en chloorgas reageren tot waterstofchloride: H₂ + Cl₂ → HCl. Teken de deeltjes. Welke coëfficiënt moet je toevoegen?',
                   dozen(['H₂ + Cl₂', 'HCl']),
                   [('Tellen', 'links 2 H en 2 Cl, rechts 1 H en 1 Cl'), ('Coëfficiënt', 'zet 2 vóór HCl: H₂ + Cl₂ → 2 HCl'), ('Controle', 'links en rechts 2 H en 2 Cl')],
                   'H₂ + Cl₂ → 2 HCl', dozen(['H₂ + Cl₂', '2 HCl'], [deeltje(65, 60, 'H2') + deeltje(140, 95, 'Cl2'), deeltje(270, 55, 'HCl') + deeltje(340, 100, 'HCl')]))
         + oef('opl_3', 3, 'Reagentia en reactieproducten', 'Koolstof verbrandt in zuurstofgas tot koolstofdioxide: C + O₂ → CO₂.<ol class="deelvragen" type="a"><li>Wat zijn de reagentia?</li><li>Wat is het reactieproduct?</li><li>Hoe lees je de vergelijking?</li></ol>', [
             ('a', 'koolstof en zuurstofgas'), ('b', 'koolstofdioxide'), ('c', 'koolstof en zuurstofgas reageren tot koolstofdioxide')], 'Links = reagentia, rechts = reactieproducten.')
         + oef('opl_4', 4, 'Rekenen met Lavoisier', '<ol class="deelvragen" type="a"><li>24 g magnesium reageert volledig met 16 g zuurstofgas. Hoeveel magnesiumoxide ontstaat er?</li><li>Je ontleedt 36 g water. Er ontstaat 4 g waterstofgas. Hoeveel zuurstofgas ontstaat er?</li></ol>', [
             ('a', '24 g + 16 g = 40 g magnesiumoxide'), ('b', '36 g − 4 g = 32 g zuurstofgas')], 'Massa reagentia = massa reactieproducten.')
         + oef('opl_5', 5, 'Uitbalanceren', 'Balanceer.<ol class="deelvragen" type="a"><li>Mg + O₂ → MgO</li><li>Na + Cl₂ → NaCl</li><li>H₂O → H₂ + O₂</li><li>CH₄ + O₂ → CO₂ + H₂O</li></ol>', [
             ('a', '2 Mg + O₂ → 2 MgO'), ('b', '2 Na + Cl₂ → 2 NaCl'), ('c', '2 H₂O → 2 H₂ + O₂'), ('d', 'CH₄ + 2 O₂ → CO₂ + 2 H₂O')], 'Tel, zet een coëfficiënt, tel opnieuw. Verander nooit een index.')
         + oef('opl_6', 6, 'Redeneren: een fout', 'Amira balanceert H₂ + O₂ → H₂O als H₂ + O₂ → H₂O₂. Wat is er fout?', [
             ('Index', 'Ze veranderde de index van O in H₂O.'), ('Gevolg', 'H₂O₂ is waterstofperoxide, een andere stof dan water.')], 'Juist: 2 H₂ + O₂ → 2 H₂O. Balanceer alleen met coëfficiënten.')
         + oef('opl_7', 7, 'Uitbalanceren: oefen verder', 'Balanceer. Zet alleen coëfficiënten. Is een vergelijking al in orde, schrijf dat erbij.<ol class="deelvragen" type="a"><li>H₂ + Cl₂ → HCl</li><li>K + Br₂ → KBr</li><li>Fe + S → FeS</li><li>Ca + O₂ → CaO</li><li>N₂ + H₂ → NH₃</li><li>Al + Cl₂ → AlCl₃</li><li>Al + O₂ → Al₂O₃</li></ol>', [
             ('a', 'H₂ + Cl₂ → 2 HCl'), ('b', '2 K + Br₂ → 2 KBr'), ('c', 'Fe + S → FeS: al in orde (1 Fe en 1 S links en rechts)'), ('d', '2 Ca + O₂ → 2 CaO'),
             ('e', 'N₂ + 3 H₂ → 2 NH₃'), ('f', '2 Al + 3 Cl₂ → 2 AlCl₃ (Cl: 3 · 2 = 6 links, 2 · 3 = 6 rechts)'), ('g', '4 Al + 3 O₂ → 2 Al₂O₃ (O: 3 · 2 = 6 links, 2 · 3 = 6 rechts)')],
             'Tel na elke coëfficiënt opnieuw. Bij f en g: zoek een getal dat in 2 én in 3 past (6).')
         + oef('opl_8', 8, 'Uitbalanceren: metaal in zoutzuur', 'Een metaal reageert met waterstofchloride (HCl). Er ontstaat een zout en waterstofgas. Balanceer.<ol class="deelvragen" type="a"><li>Zn + HCl → ZnCl₂ + H₂</li><li>Mg + HCl → MgCl₂ + H₂</li><li>H₂O₂ → H₂O + O₂ (waterstofperoxide valt uiteen)</li></ol>', [
             ('a', 'Zn + 2 HCl → ZnCl₂ + H₂: rechts 2 Cl en 2 H, dus links 2 HCl'), ('b', 'Mg + 2 HCl → MgCl₂ + H₂'),
             ('c', '2 H₂O₂ → 2 H₂O + O₂: O staat rechts twee keer. Tel ze samen: 2 · 1 + 2 = 4, links 2 · 2 = 4')],
             'Staat een atoom rechts in twee stoffen, tel dan beide samen.'))
r_sam = '''<p>Een <b>reactievergelijking</b>: <b>reagentia</b> → <b>reactieproducten</b>. Lees: ‘reageert tot’. Een <b>aflopende reactie</b> loopt in één richting, tot een reagens op is.</p>
<p><b>Wet van behoud van massa</b> (Lavoisier): massa reagentia = massa reactieproducten.</p>
<p><b>Wet van behoud van atomen</b>: geen atomen verloren, geen atomen bij; ze worden anders gegroepeerd.</p>
<p><b>Uitbalanceren</b>: tel de atomen, zet coëfficiënten, tel opnieuw. Verander nooit een index.</p>'''
C['wet4'] = dict(delen=[
 D('Een reactievergelijking toont welke stoffen reageren (links) en welke stoffen ontstaan (rechts).',
   ('Een reactievergelijking lezen', 'Lees: 2 H₂ + O₂ → 2 H₂O.',
    [('Links', 'de reagentia: waterstofgas en zuurstofgas, want die reageren.'), ('Pijl', '‘reageert tot’.'), ('Rechts', 'het reactieproduct: water, want dat ontstaat.')]),
   [('Wat is een aflopende reactie?', 'Een reactie in één richting, tot minstens één reagens volledig op is.'),
    ('Waarom is een reactie een chemisch verschijnsel?', 'Er ontstaan nieuwe stoffen.')],
   ([('Wat is een chemisch verschijnsel?', 'er ontstaat een nieuwe stof')],
    [('Waar staan de reagentia?', 'links van de pijl', 'rechts'), ('Hoe lees je →?', 'reageert tot', 'is gelijk aan')],
    [('Reactieproducten = …', 'de stoffen die ontstaan')]),
   'De pijl is <b>geen</b> gelijkheidsteken. Links en rechts staan <b>andere stoffen</b>.'),
 D('Bij een reactie verdwijnt er geen massa en komt er geen massa bij. De massa van de reagentia is gelijk aan die van de reactieproducten.',
   ('Hout verbranden', 'Een blok hout van 500 g verbrandt. Er blijft 20 g as over. Is er massa verdwenen?',
    [('Wat ontstaat er?', 'as, maar ook gassen: koolstofdioxide en waterdamp.'), ('Waar is de massa?', 'de gassen ontsnappen in de lucht, daarom weegt de as minder.'),
     ('Besluit', 'er is geen massa verdwenen. Ook de zuurstof uit de lucht reageert mee.')]),
   [('Waarom daalt de massa in een open fles met azijn en bakpoeder?', 'Het gas dat ontstaat, ontsnapt. In een gesloten fles blijft de massa gelijk.'),
    ('Wat zegt de wet van Lavoisier?', 'De totale massa van de reagentia is gelijk aan de totale massa van de reactieproducten.')],
   ([('Wat ontstaat er als azijn en bakpoeder reageren?', 'een gas (koolstofdioxide)')],
    [('10 g + 5 g reageren volledig: massa producten?', '15 g'), ('Open fles: daalt de massa?', 'ja, het gas ontsnapt', 'nee')],
    [('Wet van Lavoisier = …', 'behoud van massa')]),
   'Een <b>open</b> fles lijkt de wet te breken. Het gas ontsnapt: weeg in een <b>gesloten</b> fles.'),
 D('Atomen verdwijnen niet en komen er niet bij. Ze worden anders gegroepeerd. Daarom balanceer je met coëfficiënten.',
   ('Balanceer Na + Cl₂ → NaCl', 'Maak de reactievergelijking kloppend.',
    [('Tellen', 'links 1 Na en 2 Cl; rechts 1 Na en 1 Cl: Cl klopt niet.'), ('Cl gelijk maken', 'zet 2 vóór NaCl: nu rechts 2 Na en 2 Cl.'),
     ('Na gelijk maken', 'zet 2 vóór Na: 2 Na + Cl₂ → 2 NaCl. Tel opnieuw: alles klopt.')]),
   [('Waarom mag je bij het balanceren geen index veranderen?', 'Dan maak je een andere stof.'),
    ('Wat verandert er bij een reactie aan de atomen?', 'Alleen hoe ze gegroepeerd zijn. Het aantal van elke soort blijft gelijk.')],
   ([('2 H₂O: hoeveel H-atomen?', '4')],
    [('H₂ + O₂ → H₂O: welk atoom klopt niet?', 'O'), ('Wat zet je om te balanceren?', 'coëfficiënten', 'indexen')],
    [('Wet van behoud van atomen = …', 'links en rechts evenveel atomen van elke soort')]),
   'Je mag <b>alleen coëfficiënten</b> toevoegen. Verander je een index, dan schrijf je een andere stof.') | dict(
   stappen=('Uitbalanceren', [('Tel', 'de atomen van elke soort links en rechts van de pijl. Maak een tabel.'), ('Kies', 'een atoomsoort die niet klopt en zet een coëfficiënt vóór de formule.'),
                              ('Tel opnieuw', 'alle atomen. Herhaal tot alles gelijk is.'), ('Controleer', 'heb je geen index veranderd?')]))],
 uitd=[('Uitdaging · Verbranden van aardgas', 'Aardgas (CH₄) verbrandt met zuurstofgas tot koolstofdioxide en water. Schrijf de reactievergelijking en balanceer ze. Benoem de reagentia en de reactieproducten.',
        [('Vergelijking', 'CH₄ + O₂ → CO₂ + H₂O'), ('Balanceren', 'H: 4 links → 2 H₂O; O: rechts 2 + 2 = 4 → 2 O₂'), ('Resultaat', 'CH₄ + 2 O₂ → CO₂ + 2 H₂O; reagentia: aardgas en zuurstofgas; producten: koolstofdioxide en water')],
        'CH₄ + 2 O₂ → CO₂ + 2 H₂O',
        'Schrijf eerst de formules van alle stoffen. Balanceer dan eerst C, dan H, en O als laatste, want O zit in twee producten.'),
       ('Uitdaging · Massa en atomen', '12 g koolstof verbrandt volledig met zuurstofgas: C + O₂ → CO₂. Er ontstaat 44 g koolstofdioxide. Hoeveel zuurstofgas reageerde? Toon met de wet van behoud van atomen dat de vergelijking klopt.',
        [('Massa', '44 g − 12 g = 32 g zuurstofgas.'), ('Atomen', 'links 1 C en 2 O, rechts 1 C en 2 O.')], '32 g zuurstofgas; de vergelijking is uitgebalanceerd.',
        'Gebruik de twee wetten.'),
       ('Uitdaging · Een open of een gesloten bekerglas', 'Je laat een bruistablet reageren in water, één keer in een open bekerglas en één keer in een gesloten fles. Je weegt voor en na. Voorspel de resultaten en leg uit.',
        [('Gesloten', 'de massa blijft gelijk: wet van Lavoisier.'), ('Open', 'de massa daalt: het gas (koolstofdioxide) ontsnapt.'), ('Besluit', 'de wet geldt altijd; in een open glas weeg je het gas niet mee.')],
        'Massa verdwijnt niet, ze kan wel ontsnappen.', None)],
 begrip=[('reactievergelijking', 'reagentia → reactieproducten'), ('reagentia', 'stoffen die reageren, links van de pijl'), ('reactieproducten', 'stoffen die ontstaan, rechts van de pijl'),
         ('aflopende reactie', 'reactie in één richting, tot een reagens op is'), ('wet van behoud van massa (Lavoisier)', 'massa reagentia = massa reactieproducten'),
         ('wet van behoud van atomen', 'links en rechts evenveel atomen van elke soort'), ('uitbalanceren', 'coëfficiënten zetten tot de atomen kloppen')])

# ================================================================== T4 H2 ENERGIE
e_doelen = ['het onderscheid tussen <b>exo-energetische</b> en <b>endo-energetische</b> reacties uitleggen vanuit gegeven energie-uitwisselingen;',
            'uit een <b>energiediagram</b> afleiden of een reactie endo- of exo-energetisch is.']
e_vk = vk_('Een <b>reactievergelijking</b>: reagentia en reactieproducten (hoofdstuk 1).', 'Vormen van <b>energie</b>: warmte, licht, elektrische energie.', 'Een <b>grafiek</b> lezen: wat staat er op elke as?')
e1 = f'''<p>Bij elke chemische reactie wordt er <b>energie uitgewisseld</b> met de omgeving: warmte, licht of elektrische energie.</p>
{ttabel(['', 'Exo-energetisch', 'Endo-energetisch'], [
  ['energie', 'de reactie <b>geeft</b> energie <b>af</b> aan de omgeving', 'de reactie <b>neemt</b> energie <b>op</b> uit de omgeving'],
  ['wat merk je?', 'de omgeving warmt op, of er komt licht of stroom vrij', 'de omgeving koelt af, of je moet energie blijven toevoegen'],
  ['voorbeelden', 'een kaars brandt, een batterij, een handwarmer', 'een koud kompres, elektrolyse van water, brood bakken']])}
{kader('Onthoud', '<p><b>Exo</b> = naar buiten: energie gaat <b>uit</b> de reactie. <b>Endo</b> = naar binnen: energie gaat <b>in</b> de reactie.</p>')}
{tool('chemie-reactie.html#lesC', 'Bekijk reacties met energie in de tool')}'''
e2 = f'''<p>Een <b>energiediagram</b> vergelijkt de energie van de <b>reagentia</b> met de energie van de <b>reactieproducten</b>.</p>
{figuur(ediag(True), 'Exo-energetisch: de reactieproducten liggen <b>lager</b>. Het verschil (rode pijl) is afgegeven aan de omgeving.')}
{figuur(ediag(False), 'Endo-energetisch: de reactieproducten liggen <b>hoger</b>. Het verschil is opgenomen uit de omgeving.')}
{kader('Zo lees je een energiediagram', '<ul><li>Producten <b>lager</b> dan reagentia: energie afgegeven → <b>exo-energetisch</b>.</li><li>Producten <b>hoger</b> dan reagentia: energie opgenomen → <b>endo-energetisch</b>.</li></ul>')}
{tool('chemie-reactie.html#lesC', 'Lees energiediagrammen in de tool')}'''
e_oef = (oef_fig('opl_1', 1, 'Tekenen: een energiediagram afwerken', 'Teken bij elk diagram een pijl van het niveau van de reagentia naar het niveau van de reactieproducten. Schrijf erbij: exo- of endo-energetisch.',
                 ediag(True, True, False),
                 [('Diagram', 'producten lager dan reagentia: pijl naar beneden'), ('Besluit', 'energie afgegeven: exo-energetisch')], 'Producten lager = exo.', ediag(True))
         + oef_fig('opl_2', 2, 'Tekenen: zelf een diagram', 'Water ontleedt alleen zolang er stroom door gaat (elektrolyse). Teken de lijn van het energiediagram: de reagentia en de reactieproducten. Zet de labels en de pijl.',
                   ediag(True, False, False, False),
                   [('Wat merk je?', 'de omgeving koelt af: de reactie neemt energie op'), ('Diagram', 'reactieproducten hoger dan reagentia')], 'Endo-energetisch: producten hoger.', ediag(False))
         + oef('opl_3', 3, 'Exo of endo?', '<ol class="deelvragen" type="a"><li>Een gasvuur brandt.</li><li>Een handwarmer met ijzerpoeder wordt warm als je hem openmaakt.</li><li>Water ontleedt met stroom.</li><li>Een ei bakt alleen zolang de pan op het vuur staat.</li></ol>', [
             ('a', 'exo: warmte en licht'), ('b', 'exo: warmte'), ('c', 'endo: elektrische energie opgenomen'), ('d', 'endo: je moet energie blijven toevoegen')],
             'Geeft de reactie energie af (exo) of neemt ze energie op (endo)?')
         + oef('opl_4', 4, 'Redeneren: de batterij', 'In een batterij gebeurt een reactie. Is die exo- of endo-energetisch? Leg uit.', [
             ('Energie', 'De batterij levert elektrische energie aan de omgeving (een lamp).'), ('Besluit', 'Energie gaat naar buiten.')], 'Exo-energetisch.'))
e_sam = '''<p>Bij elke reactie wordt <b>energie uitgewisseld</b> met de omgeving: warmte, licht of elektrische energie.</p>
<p><b>Exo-energetisch</b>: de reactie geeft energie af; de omgeving warmt op. Energiediagram: producten <b>lager</b> dan reagentia.</p>
<p><b>Endo-energetisch</b>: de reactie neemt energie op; de omgeving koelt af of je moet energie toevoegen. Energiediagram: producten <b>hoger</b>.</p>'''
C['energie'] = dict(delen=[
 D('Een reactie geeft energie af aan de omgeving (exo) of neemt energie op uit de omgeving (endo).',
   ('Een kaars', 'Een kaars brandt. Is dat exo- of endo-energetisch?',
    [('Wat merk je?', 'je voelt warmte en je ziet licht.'), ('Richting', 'de energie gaat van de reactie naar de omgeving.'), ('Besluit', 'exo-energetisch.')]),
   [('Waarom is brood bakken endo-energetisch?', 'Het brood moet de hele tijd warmte opnemen van de oven. Zonder warmte stopt de reactie.'),
    ('Noem twee vormen van energie die een reactie kan afgeven.', 'Warmte, licht of elektrische energie.')],
   ([('Noem een vorm van energie.', 'warmte, licht, elektrische energie')],
    [('Omgeving warmt op: exo of endo?', 'exo', 'endo'), ('Koud kompres: exo of endo?', 'endo')],
    [('Exo = …', 'energie afgegeven aan de omgeving')]),
   'Bij <b>endo</b> koelt de <b>omgeving</b> af. De reactie zelf neemt de energie op.'),
 D('Een energiediagram toont of de reactieproducten meer of minder energie hebben dan de reagentia.',
   ('Een diagram lezen', 'In een energiediagram liggen de reactieproducten hoger dan de reagentia. Welke soort reactie?',
    [('Vergelijk', 'de producten hebben meer energie dan de reagentia.'), ('Waar komt die vandaan?', 'uit de omgeving: de reactie nam energie op.'), ('Besluit', 'endo-energetisch.')]),
   [('Wat stelt de rode pijl in een energiediagram voor?', 'De energie die afgegeven of opgenomen wordt.'),
    ('Waarom ligt de lijn van de reactieproducten lager bij een verbranding?', 'Bij een verbranding komt energie vrij: de reactieproducten hebben minder energie dan de reagentia. De reactie is exo-energetisch.')],
   ([('Wat staat op de verticale as?', 'energie')],
    [('Producten lager: exo of endo?', 'exo', 'endo'), ('Pijl naar boven: exo of endo?', 'endo')],
    [('Waarmee vergelijk je de producten?', 'met de reagentia')]),
   'Kijk naar het <b>begin</b> en het <b>einde</b> van de lijn, niet naar de top in het midden.')],
 uitd=[('Uitdaging · Twee reacties met water', 'Bij de elektrolyse van water ontstaan waterstofgas en zuurstofgas. Bij de verbranding van waterstofgas ontstaat water, met een knal. Welke reactie is exo, welke endo? Teken voor beide een energiediagram.',
        [('Elektrolyse', 'neemt elektrische energie op: endo; producten hoger.'), ('Verbranding', 'geeft warmte en geluid af: exo; producten lager.'), ('Verband', 'de reacties zijn elkaars omgekeerde: wat de ene opneemt, geeft de andere af.')],
        'Elektrolyse endo, verbranding exo.',
        'Bepaal bij elke reactie eerst wat je merkt (energie erin of eruit). Teken daarna de niveaus: reagentia links, producten rechts.'),
       ('Uitdaging · Handwarmer of koud kompres?', 'Je wil een pakje maken voor een sporter met een verstuikte enkel. Kies je een exo- of een endo-energetisch proces? Leg uit wat er met de energie gebeurt en hoe het energiediagram eruitziet.',
        [('Doel', 'de enkel afkoelen.'), ('Keuze', 'een endo-energetisch proces neemt warmte op uit de omgeving, dus ook uit de enkel (in een koud kompres lost een stof op in water: fysisch).'), ('Diagram', 'producten hoger dan reagentia.')],
        'Een koud kompres: endo-energetisch.', 'Denk aan wat de omgeving voelt.'),
       ('Uitdaging · De handwarmer', 'In een handwarmer zit ijzerpoeder. Als je de verpakking opent, reageert het met zuurstofgas uit de lucht tot ijzeroxide en wordt het warm. Is de reactie exo- of endo-energetisch? Waarom werkt de handwarmer pas na het openen? Je weegt de handwarmer voor en na gebruik: is hij zwaarder, lichter of even zwaar? Leg uit met de wet van behoud van massa.',
        [('Energie', 'de handwarmer wordt warm: de reactie geeft energie af, exo-energetisch.'), ('Openen', 'zuurstofgas is een reagens: zonder lucht kan de reactie niet doorgaan.'),
         ('Massa', 'zuurstof uit de lucht wordt opgenomen in het ijzeroxide. Het systeem is niet gesloten: de handwarmer wordt zwaarder.'), ('Behoud', 'ijzer + opgenomen zuurstof = ijzeroxide: in totaal gaat er geen massa verloren.')],
        'Exo-energetisch; na gebruik is de handwarmer zwaarder, want hij nam zuurstof op uit de lucht.', None)],
 begrip=[('exo-energetische reactie', 'geeft energie af aan de omgeving'), ('endo-energetische reactie', 'neemt energie op uit de omgeving'),
         ('energiediagram', 'vergelijkt de energie van reagentia en reactieproducten'), ('energie-uitwisseling', 'energie (warmte, licht, elektrische energie) gaat naar of uit de omgeving')])

# ------------------------------------------------------------------ pagina's
T2_ = g['T2']
P2 = lambda bestand, eyebrow, titel, tool_, naam, doelen, vk__, delen, oefs, sam, c, pse=False: pagina(
    bestand, eyebrow, titel, I(tool_, naam, pse), LD(doelen), vk__, delen, OEF(oefs, (tool_, 'Oefen verder in de tool')), SAM(sam), c)
P2('cursus-chemie-ionvorming.html', T2_ + '4', 'Ionvorming', 'chemie-ionvorming.html', 'Ionvorming', i_doelen, i_vk,
   [('Wanneer ontstaat een ion?', i1), ('Naam en notatie van een ion', i2)], i_oef, i_sam, C['ion'], pse=True)
P2('cursus-chemie-samenstelling.html', T3 + '1', 'Enkelvoudige en samengestelde stoffen', 'chemie-samenstelling.html', 'Chemische samenstelling van stoffen', s_doelen, s_vk,
   [('Enkelvoudige en samengestelde stoffen', s1), ('Analyse en synthese', s2), ('Formules lezen: index en coëfficiënt', s3)], s_oef, s_sam, C['samen'])
P2('cursus-chemie-bindingen.html', T3 + '2', 'Chemische bindingen', 'chemie-samenstelling.html#lesC', 'Chemische samenstelling van stoffen', b_doelen, b_vk,
   [('Waarom binden atomen? De ionbinding', b1), ('De atoombinding', b2), ('De metaalbinding', b3)], b_oef, b_sam, C['bind'], pse=True)
P2('cursus-chemie-reactiewetten.html', T4 + '1', 'Chemische reactiewetten', 'chemie-reactie.html', 'De chemische reactie', r_doelen, r_vk,
   [('De reactievergelijking', r1), ('Wet van behoud van massa', r2), ('Wet van behoud van atomen en uitbalanceren', r3)], r_oef, r_sam, C['wet4'])
P2('cursus-chemie-energie.html', T4 + '2', 'Energie bij chemische reacties', 'chemie-reactie.html#lesC', 'De chemische reactie', e_doelen, e_vk,
   [('Exo- en endo-energetische reacties', e1), ('Het energiediagram', e2)], e_oef, e_sam, C['energie'])
