# Cursus fysica 3de jaar (3NW) · Thema 2 Krachten · Hoofdstuk 2 Krachten (+ traagheid en beweging)
import sys, math
sys.argv = ['x']
from bouw import blok, denk, oef, tool, kader, figuur, bouw

def f_vsnel(opl=True):
    """snelheidsvectoren bij vier bewegingstoestanden: telkens drie opeenvolgende posities"""
    B, INK, GRIJS, F = '#2563eb', '#1D2A36', '#64748b', 'font-family="Inter,sans-serif"'
    o = '<rect width="640" height="300" fill="#fff"/>'
    rijen = [('stilstand', [0, 0, 0], 0), ('eenparig (ERB)', [40, 40, 40], 0), ('versnellen', [20, 40, 60], 0), ('vertragen', [60, 40, 20], 0)]
    for k, (naam, lengtes, _) in enumerate(rijen):
        y = 40 + k * 68
        o += f'<text x="20" y="{y + 5}" {F} font-size="14" font-weight="700" fill="{INK}">{naam}</text>'
        for i, L in enumerate(lengtes):
            x = 200 + i * 140
            o += f'<circle cx="{x}" cy="{y}" r="7" fill="#94a3b8" stroke="{INK}"/>'
            if opl and L:
                o += f'<line x1="{x}" y1="{y}" x2="{x + L - 8}" y2="{y}" stroke="{B}" stroke-width="2"/><path d="M{x + L},{y} L{x + L - 10},{y - 5} L{x + L - 10},{y + 5} Z" fill="{B}"/>'
                if i == 0:
                    tx = x + L / 2
                    o += (f'<text x="{tx}" y="{y - 9}" {F} font-size="14" font-weight="700" fill="{B}" text-anchor="middle">v</text>'
                          f'<line x1="{tx - 5}" y1="{y - 24}" x2="{tx + 4}" y2="{y - 24}" stroke="{B}" stroke-width="1.3"/><path d="M{tx + 7},{y - 24} L{tx + 2},{y - 27} L{tx + 2},{y - 21} Z" fill="{B}"/>')
            if opl and not L and i == 1: o += f'<text x="{x}" y="{y - 14}" {F} font-size="12" fill="{GRIJS}" text-anchor="middle">v = 0: geen pijl</text>'
    return f'<svg viewBox="0 0 640 300" width="640" xmlns="http://www.w3.org/2000/svg">{o}</svg>'

# oude delen traagheid en beweging hergebruiken
ns = {}
exec(open('/home/claude/toolswetenschappen/_bron/cursus/oud_krachten.py').read().split("k_oef = f'''")[0].replace('k_cornell = d_cornell', ''), {**globals(), 'figuur': figuur, 'kader': kader, 'tool': tool, 'denk': denk}, ns)
k_traag = ns['k3'].replace("denk('denk_3'", "denk('denk_6'")
k_traag += kader('Ken dit · Zo leg je traagheid uit', '<p>Leg een traagheidsvraag altijd uit in <b>vier stappen</b>:</p><ol><li><b>Vóór</b>: hoe beweeg jij samen met het voertuig? (zelfde snelheid)</li><li><b>Wat verandert er?</b> Het voertuig gaat sneller, trager of draait.</li><li><b>Traagheid</b>: jij wil met <b>dezelfde snelheid</b> verder bewegen.</li><li><b>Gevolg</b>: daarom beweeg je naar voren, naar achteren of opzij, ten opzichte van het voertuig.</li></ol>') + kader('Voorbeeld · Waarom val je naar voren als de bus remt?', '<ol><li>De bus rijdt 50 km/h. Jij rijdt mee, dus ook jij beweegt met 50 km/h.</li><li>De bus remt: de bus gaat trager rijden.</li><li>Door je traagheid wil jij met dezelfde snelheid van 50 km/h verder bewegen.</li><li>Daarom ga je naar voren, ten opzichte van de bus.</li></ol><p>Er duwt dus niemand je naar voren: de bus vertraagt onder je.</p>')
k_beweg_basis = ns['k4'].replace("denk('denk_4'", "denk('denk_7'").replace("denk('denk_5'", "denk('denk_8'")

k_beweg = k_beweg_basis.replace("denk('denk_4'", "denk('denk_7'").replace("denk('denk_5'", "denk('denk_8'") + kader('Ken dit · De snelheidsvector', '<p>De snelheid is ook een <b>vector</b>: een pijl met een aangrijpingspunt (het voorwerp), een richting, een zin en een grootte.</p><ul><li>Stilstand: v = 0, je tekent geen pijl.</li><li>Eenparige beweging: telkens even lange pijlen.</li><li>Versnellen: de pijlen worden langer. Vertragen: de pijlen worden korter.</li><li>Een bocht: de richting van de pijl verandert.</li></ul>') + figuur(f_vsnel(), 'Snelheidsvectoren bij vier bewegingstoestanden. Telkens drie posities na elkaar, met gelijke tijd ertussen.') + kader('Traagheid en resulterende kracht in het dagelijks leven', '<p><b>Gordel en hoofdsteun.</b> Remt de auto plots, dan wil je lichaam even snel verder: de gordel houdt je tegen. Wordt de auto van achter aangereden, dan schiet de auto vooruit en blijft je hoofd achter: daarvoor dient de hoofdsteun.</p><p><b>Ketchup uit de fles.</b> Je beweegt de fles snel naar beneden en stopt plots. De fles stopt, maar de ketchup wil verder bewegen en schiet eruit.</p><p><b>Fietsen aan constante snelheid.</b> De trapkracht is even groot als de wrijving: F<sub>r</sub> = 0, de snelheid blijft gelijk.</p><p><b>Een ruimtesonde ver van sterren en planeten.</b> Daar is de zwaartekracht bijna nul. Met de motor uit vliegt ze (bijna) even snel rechtdoor: geen kracht nodig om te blijven bewegen.</p><p><b>Een auto in een bocht.</b> De wrijving tussen banden en weg wijst naar de binnenkant van de bocht (F<sub>r</sub> loodrecht op v). Op ijs is die te klein: de auto gaat rechtdoor.</p>') + tool('krachten-beweging.html#s6', 'Bekijk de voorbeelden met tekening in de tool')
B, G, R, INK, GRIJS = '#2563eb', '#059669', '#dc2626', '#1D2A36', '#64748b'
F = 'font-family="Inter,sans-serif"'

def svg(inner, w=600, h=200):
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'
def t(x, y, s, kleur=INK, anker='middle', size=14, w=700):
    return f'<text x="{x}" y="{y}" fill="{kleur}" font-size="{size}" font-weight="{w}" text-anchor="{anker}" {F}>{s}</text>'
def pijl(x1, y1, x2, y2, kleur, b=4, dash=''):
    a = math.atan2(y2 - y1, x2 - x1); s = 13
    xa, ya = x2 - s * 0.8 * math.cos(a), y2 - s * 0.8 * math.sin(a)
    d = f' stroke-dasharray="{dash}"' if dash else ''
    kop = f'<path d="M{x2:.1f},{y2:.1f} L{x2 - s*math.cos(a-0.42):.1f},{y2 - s*math.sin(a-0.42):.1f} L{x2 - s*math.cos(a+0.42):.1f},{y2 - s*math.sin(a+0.42):.1f}Z" fill="{kleur}"/>'
    return f'<line x1="{x1}" y1="{y1}" x2="{xa:.1f}" y2="{ya:.1f}" stroke="{kleur}" stroke-width="{b * 0.5}" stroke-linecap="round"{d}/>' + kop
def lijn(x1, y1, x2, y2, kleur='#94a3b8', b=1.6, dash='6 5'):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{kleur}" stroke-width="{b}" stroke-dasharray="{dash}"/>'
def punt(x, y, kleur=INK, r=5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{kleur}"/>'
def sub(x):
    return f'<tspan baseline-shift="sub" font-size="10">{x}</tspan>'
CM = 24  # px per cm op de tekening (1 cm ≙ 10 N)

# ---------- figuren ----------
fig_effect = svg(
    '<rect width="600" height="200" fill="#fff"/>'
    # statisch: veer
    + t(150, 22, 'statisch effect: vorm verandert') +
    '<rect x="60" y="45" width="180" height="10" fill="#94a3b8"/>'
    '<path d="M150,55 l0,10 l-14,6 l28,8 l-28,8 l28,8 l-28,8 l28,8 l-14,6 l0,10" fill="none" stroke="#475569" stroke-width="3"/>'
    '<rect x="130" y="127" width="40" height="28" fill="#e7c9a9" stroke="#7c2d12" stroke-width="2"/>'
    + pijl(150, 141, 150, 190, R) + punt(150, 141, INK, 3.5) + t(165, 184, 'F', R, 'start') + t(150, 198, '', INK) +
    # dynamisch: bal
    t(450, 22, 'dynamisch effect: beweging verandert') +
    '<line x1="330" y1="150" x2="580" y2="150" stroke="#94a3b8" stroke-width="2"/>'
    '<circle cx="390" cy="132" r="18" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>'
    + pijl(390, 132, 460, 132, R) + t(440, 122, 'F', R) +
    '<circle cx="520" cy="132" r="18" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/>'
    + pijl(480, 175, 560, 175, B, 3) + t(520, 196, 'de bal begint te bewegen', B, 'middle', 12, 600), 600, 200)

fig_vector = svg(
    '<rect width="600" height="150" fill="#fff"/>' + lijn(30, 80, 580, 80) +
    punt(90, 80) + pijl(90, 80, 90 + 3.5 * CM * 3, 80, B, 5) +
    t(90, 108, 'aangrijpingspunt') + t(250, 64, 'lengte = grootte (1 cm ≙ 10 N)', B) +
    t(355, 108, 'zin: naar rechts') + t(510, 108, 'richting: horizontaal', GRIJS, 'middle', 13), 600, 150)

def kopstaart(F1, F2, titel, gegeven_tekst, res_tekst):
    # F1 naar rechts, F2 naar rechts (>0) of naar links (<0), zelfde aangrijpingspunt
    x0, s = 70, 0.08 * CM * 10 / 10  # 1 N -> 2,4 px (1 cm ≙ 10 N)
    s = CM / 10
    o = t(300, 20, titel)
    # gegeven
    o += t(130, 50, 'gegeven', GRIJS, 'middle', 12, 600)
    ox = 150 if F2 < 0 else 60
    dy = 0 if F2 < 0 else 5
    o += pijl(ox, 85 - dy, ox + F1 * s, 85 - dy, B) + t(ox + F1 * s / 2, 72, f'F₁ = {F1} N', B, 'middle', 13)
    o += pijl(ox, 85 + dy, ox + F2 * s, 85 + dy, G) + t(ox + F2 * s / 2, 112, f'F₂ = {abs(F2)} N', G, 'middle', 13) + f'<line x1="{ox}" y1="{85-dy-6}" x2="{ox}" y2="{85+dy+6}" stroke="{INK}" stroke-width="3"/>' + punt(ox, 85, INK, 4)
    # constructie
    cx = 350
    o += t(470, 50, 'kop-staart', GRIJS, 'middle', 12, 600)
    o += pijl(cx, 75, cx + F1 * s, 75, B) + pijl(cx + F1 * s, 92, cx + F1 * s + F2 * s, 92, G) + punt(cx, 75) + t(cx + F1 * s / 2, 66, 'F₁', B, 'middle', 13) + t(cx + F1 * s + F2 * s / 2, 110, 'F₂', G, 'middle', 13)
    o += lijn(cx + F1 * s, 70, cx + F1 * s, 98, '#94a3b8', 1.2, '3 3')
    Fr = F1 + F2
    o += pijl(cx, 130, cx + Fr * s, 130, R, 5) + punt(cx, 130) + t(cx + Fr * s / 2, 156, res_tekst, R, 'middle', 13)
    o += t(130, 156, gegeven_tekst, GRIJS, 'middle', 12, 600)
    return svg('<rect width="600" height="170" fill="#fff"/>' + o, 600, 170)

fig_zelfde = kopstaart(40, 30, 'Zelfde richting, zelfde zin', 'beide naar rechts', 'Fr = 40 N + 30 N = 70 N')
fig_tegen = kopstaart(60, -25, 'Zelfde richting, tegengestelde zin', 'F₁ naar rechts, F₂ naar links', 'Fr = 60 N − 25 N = 35 N, naar rechts')

fig_evenwicht = svg(
    '<rect width="600" height="150" fill="#fff"/>' + t(300, 20, 'Even grote, tegengestelde krachten: evenwicht') +
    '<line x1="120" y1="85" x2="480" y2="85" stroke="#a16207" stroke-width="4"/>'
    + punt(300, 85) + pijl(300, 85, 300 + 50 * CM / 10, 85, B) + pijl(300, 85, 300 - 50 * CM / 10, 85, G) +
    t(300 + 25 * CM / 10, 72, 'F₁ = 50 N', B, 'middle', 13) + t(300 - 25 * CM / 10, 72, 'F₂ = 50 N', G, 'middle', 13) +
    t(300, 125, 'Fr = 50 N − 50 N = 0 N', R), 600, 150)

def parall(F1, F2, hoek, titel, uitleg):
    s = CM / 10; ox, oy = 110, 170
    a = math.radians(hoek)
    p1 = (ox + F1 * s, oy); p2 = (ox + F2 * s * math.cos(a), oy - F2 * s * math.sin(a))
    pr = (p1[0] + p2[0] - ox, p1[1] + p2[1] - oy)
    o = t(300, 20, titel)
    o += lijn(*p1, *pr) + lijn(*p2, *pr)
    o += pijl(ox, oy, *p1, B) + pijl(ox, oy, *p2, G) + pijl(ox, oy, *pr, R, 5) + punt(ox, oy)
    o += t(p1[0] / 2 + ox / 2, oy + 22, 'F₁', B) + t(p2[0] / 2 + ox / 2 - 16, (p2[1] + oy) / 2, 'F₂', G, 'end')
    o += t((pr[0] + ox) / 2 - 14, (pr[1] + oy) / 2 - 10, 'Fr', R, 'end')
    o += t(ox - 8, oy + 20, 'O', INK, 'end', 13)
    if hoek == 90: o += f'<rect x="{ox}" y="{oy-12}" width="12" height="12" fill="none" stroke="{INK}"/>'
    for k, regel in enumerate(uitleg):
        o += t(400, 70 + 22 * k, regel, INK, 'start', 13, 500)
    return svg('<rect width="600" height="200" fill="#fff"/>' + o, 600, 200)

fig_lood = parall(40, 30, 90, 'Loodrechte krachten: parallellogram (hier een rechthoek)',
                  ['1. teken F₁ en F₂ vanuit O', '2. hulplijnen evenwijdig', '   met F₁ en F₂', '3. diagonaal vanuit O = Fr', '4. Fr = √(40² + 30²) = 50 N'])
fig_schuin = parall(50, 50, 60, 'Schuine krachten: parallellogrammethode',
                    ['F₁ = F₂ = 50 N, hoek 60°', 'diagonaal meten: 8,7 cm', 'Fr ≈ 87 N', '(schaal 1 cm ≙ 10 N)'])

def fig_ontbind():
    s = CM / 10; ox, oy = 120, 170; Fv = 50; a = math.radians(30)
    px, py = ox + Fv * s * math.cos(a), oy - Fv * s * math.sin(a)
    o = t(300, 20, 'Een koffer trekken: de kracht ontbinden in Fx en Fy')
    o += lijn(ox - 20, oy, ox + 200, oy, '#cbd5e1', 1.2, '') + lijn(ox, oy + 15, ox, oy - 120, '#cbd5e1', 1.2, '')
    o += lijn(px, py, px, oy) + lijn(px, py, ox, py)
    o += pijl(ox, oy, px, py, R, 5) + pijl(ox, oy, px, oy, B) + pijl(ox, oy, ox, py, G) + punt(ox, oy)
    o += t(px + 8, py - 4, 'F = 50 N', R, 'start') + t((ox + px) / 2, oy + 22, 'Fx ≈ 43 N', B) + t(ox - 10, (oy + py) / 2 + 4, 'Fy ≈ 25 N', G, 'end')
    for k, regel in enumerate(['1. teken de twee richtingen door O', '2. trek vanuit de kop van F', '   hulplijnen evenwijdig', '   met die richtingen', '3. de componenten lopen van O', '   tot de snijpunten', '4. meet en zet om met de schaal']):
        o += t(370, 62 + 21 * k, regel, INK, 'start', 13, 500)
    return svg('<rect width="600" height="200" fill="#fff"/>' + o, 600, 200)
fig_ontb = fig_ontbind()


# ---------- tekenoefeningen op ruitjes (samenstellen en ontbinden) ----------
HK = 20  # px per hokje (1 hokje = 0,5 cm)
def rooster(w, h):
    r = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke="#dbe4ee" stroke-width="1"/>' for x in range(0, w + 1, HK))
    r += ''.join(f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="#dbe4ee" stroke-width="1"/>' for y in range(0, h + 1, HK))
    return f'<rect width="{w}" height="{h}" fill="#fff"/>' + r
def oplfig(code, onder=''):
    return f'<figure class="oplfig">{code}<figcaption>{onder}</figcaption></figure>'
def oef_fig(id, nr, titel, tekst, opgave, stappen, besluit, oplossing):
    h = oef(id, nr, titel, tekst + figuur(opgave, ''), stappen, besluit)
    return h.replace('<div class="besluit">', oplfig(oplossing) + '<div class="besluit">', 1)
V_KL = '#7c3aed'
def vlab(x, y, anker):
    cx = x - 4.5 if anker == 'end' else (x + 4.5 if anker == 'start' else x)
    return t(x, y, 'v', V_KL, anker, 15, 700) + f'<line x1="{cx-5}" y1="{y-14}" x2="{cx+4}" y2="{y-14}" stroke="{V_KL}" stroke-width="1.3"/><path d="M{cx+6},{y-14} l-4,-2.5 v5z" fill="{V_KL}"/>'
def _auto(x, y):
    return (f'<rect x="{x-45}" y="{y-22}" width="90" height="34" rx="8" fill="#bfdbfe" stroke="#1e3a8a" stroke-width="1.5"/>'
            f'<rect x="{x-20}" y="{y-36}" width="45" height="16" rx="5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.5"/>'
            f'<circle cx="{x-25}" cy="{y+14}" r="8" fill="#334155"/><circle cx="{x+25}" cy="{y+14}" r="8" fill="#334155"/>')
def f_rbew():
    """drie auto's die al naar rechts rijden: sneller, even snel, trager"""
    rij = [('3000 N', 3, '1000 N', 1, 'F_r = 2000 N, mee met v', 'sneller'),
           ('2000 N', 2, '2000 N', 2, 'F_r = 0 N', 'even snel (ERB)'),
           ('1000 N', 1, '2500 N', 2.5, 'F_r = 1500 N, tegen v in', 'trager')]
    o = '<rect width="600" height="330" fill="#fff"/>'
    for i, (fm, m, fw, w, fr, eff) in enumerate(rij):
        y = 70 + i * 105; x = 180
        o += f'<line x1="20" y1="{y+22}" x2="360" y2="{y+22}" stroke="#cbd5e1" stroke-width="2"/>' + _auto(x, y)
        o += pijl(x - 20, y - 50, x + 40, y - 50, V_KL) + vlab(x - 30, y - 45, 'end')
        o += punt(x, y - 5, INK, 3.5) + pijl(x, y - 5, x + m * 50, y - 5, B) + pijl(x, y - 5, x - w * 50, y - 5, R)
        o += t(x + m * 50 + 6, y - 1, fm, B, 'start', 12, 600) + t(x - w * 50 - 6, y - 1, fw, R, 'end', 12, 600)
        o += t(410, y - 12, fr.replace('F_r', 'F' + sub('r')), INK, 'start', 13, 600) + t(410, y + 10, '→ ' + eff, V_KL, 'start', 14, 700)
    o += t(300, 322, 'blauw: motorkracht · rood: wrijving · paars: snelheid v', GRIJS, size=12, w=500)
    return svg(o, 600, 330)
def f_rbew_oef(opl):
    """3NW: twee krachten en een (eventuele) beginsnelheid; leerling tekent F_r en v even later (1 hokje = 10 N)"""
    gev = [('a', 1, 6, 2, 6), ('b', 1, 3, 5, 2), ('c', -1, 4, 4, -4), ('d', 0, 5, 2, 3)]   # v nu (zin), F1, F2, v later (hokjes)
    w, h = 640, 470
    o = rooster(w, h) + schaalbalk(40, 24, '≙ 10 N') + t(200, 28, 'nu', GRIJS, 'middle', 13, 700) + t(500, 28, 'even later', GRIJS, 'middle', 13, 700)
    for i, (l, vz, f1, f2, v2) in enumerate(gev):
        y = 95 + i * 108; x = 200; xl = 500
        o += t(20, y + 5, l + ')', INK, 'start', 15, 700)
        o += f'<rect x="{x-30}" y="{y-20}" width="60" height="40" fill="#e7c9a9" stroke="#7c2d12" stroke-width="1.5"/>'
        o += f'<rect x="{xl-30}" y="{y-20}" width="60" height="40" fill="none" stroke="#7c2d12" stroke-width="1.5" stroke-dasharray="5 4"/>'
        if vz:
            o += pijl(x, y - 35, x + 80 * vz, y - 35, V_KL) + vlab(x - 8 * vz, y - 30, 'end' if vz > 0 else 'start')
        else:
            o += t(x, y - 30, 'v = 0 (stilstand)', V_KL, 'middle', 12, 700)
        o += punt(x, y, INK, 3.5) + pijl(x, y, x + f1 * HK, y, B) + pijl(x, y, x - f2 * HK, y, R)
        o += t(x + f1 * HK + 6, y + 18, 'F' + sub('1'), B, 'start', 14, 700) + t(x - f2 * HK - 6, y + 18, 'F' + sub('2'), R, 'end', 14, 700)
        if opl:
            fr = f1 - f2
            if fr:
                o += punt(x, y + 32, INK, 3.5) + pijl(x, y + 32, x + fr * HK, y + 32, '#111827') + t(x + fr * HK + (6 if fr > 0 else -6), y + 46, 'F' + sub('r'), '#111827', 'start' if fr > 0 else 'end', 14, 700)
            else:
                o += t(x, y + 45, 'F' + sub('r') + ' = 0 N', '#111827', 'middle', 13, 700)
            sz = 1 if v2 > 0 else -1
            o += pijl(xl, y - 35, xl + v2 * 20, y - 35, V_KL) + vlab(xl - 8 * sz, y - 30, 'end' if sz > 0 else 'start')
    return svg(o, w, h)
k_rbew_nw = kader('Ken dit · Wat doet F<sub>r</sub> met een voorwerp dat al beweegt?', '<ol><li>Kijk naar de zin van de <b>snelheid v</b>.</li><li>Bepaal de <b>resulterende kracht</b> F<sub>r</sub>: grootte en zin.</li><li>Vergelijk: F<sub>r</sub> in <b>dezelfde zin</b> als v → het voorwerp gaat <b>sneller</b>. F<sub>r</sub> in <b>tegengestelde zin</b> → <b>trager</b>. F<sub>r</sub> = 0 → <b>even snel</b> verder.</li></ol>') + '<p><b>Uitgewerkt voorbeeld · Een auto die al rijdt.</b> Een auto rijdt naar rechts. Op de auto werken de motorkracht en de wrijving. Wat gebeurt er met de snelheid?</p>' + figuur(f_rbew(), 'Drie keer dezelfde auto die naar rechts rijdt, met andere krachten.') + '<ol><li><b>Snelheid:</b> v wijst naar rechts. <i>Waarom?</i> Je vergelijkt straks F<sub>r</sub> met v.</li><li><b>F<sub>r</sub> bovenaan:</b> 3000 N − 1000 N = 2000 N naar rechts. <i>Waarom aftrekken?</i> De krachten hebben een tegengestelde zin.</li><li><b>Vergelijken:</b> F<sub>r</sub> en v hebben dezelfde zin → de auto gaat sneller. In het midden is F<sub>r</sub> = 0 → even snel. Onderaan wijst F<sub>r</sub> naar links, tegen v in → trager.</li></ol>' + '<div style="background:#FFF7ED;border-left:4px solid #D97706;border-radius:0 8px 8px 0;padding:8px 12px;margin:12px 0"><b style="color:#B45309">Let op.</b> F<sub>r</sub> naar links betekent <b>niet</b> dat het voorwerp naar links beweegt. De auto onderaan rijdt nog altijd naar rechts, maar <b>trager</b>.</div>'
k_beweg += k_rbew_nw
def f_rbew_aso():
    """3ASO: F_r en v gegeven; v op een later moment langer, even lang of korter"""
    rij = [(1, 2, 3, 'F_r mee met v', 'langer → sneller'), (0, 2, 2, 'F_r = 0 N', 'even lang → even snel'), (-1, 2, 1, 'F_r tegen v in', 'korter → trager')]
    o = '<rect width="600" height="345" fill="#fff"/>' + t(130, 22, 'nu', GRIJS, 'middle', 13, 600) + t(330, 22, 'even later', GRIJS, 'middle', 13, 600)
    for i, (fr, v1, v2, a, b) in enumerate(rij):
        y = 100 + i * 100
        o += f'<line x1="20" y1="{y+22}" x2="440" y2="{y+22}" stroke="#cbd5e1" stroke-width="2"/>'
        for x, v in ((130, v1), (330, v2)):
            o += _auto(x, y) + pijl(x, y - 50, x + v * 30, y - 50, V_KL) + vlab(x - 8, y - 45, 'end')
        if fr:
            o += punt(130, y - 5, INK, 3.5) + pijl(130, y - 5, 130 + fr * 70, y - 5, '#111827') + t(130 + fr * 76, y - 10, 'F' + sub('r'), '#111827', 'start' if fr > 0 else 'end', 14, 700)
        else:
            o += t(78, y + 2, 'F' + sub('r') + ' = 0 N', '#111827', 'end', 12, 700)
        o += t(455, y - 14, a.replace('F_r', 'F' + sub('r')), INK, 'start', 13, 600) + t(455, y + 8, b, V_KL, 'start', 13, 700)
    o += t(300, 338, 'paars: snelheid v · zwart: resulterende kracht', GRIJS, size=12, w=500)
    return svg(o, 600, 345)
def f_vbew_oef(opl):
    """3ASO-oefening: v en F_r gegeven, leerling tekent v even later"""
    gev = [('a', 4, 1, 6), ('b', 4, -1, 2), ('c', -3, 0, -3)]
    w, h = 600, 360
    o = rooster(w, h) + t(170, 24, 'nu', GRIJS, 'middle', 13, 700) + t(430, 24, 'even later', GRIJS, 'middle', 13, 700)
    for i, (l, v1, fr, v2) in enumerate(gev):
        y = 100 + i * 105
        o += t(24, y + 5, l + ')', INK, 'start', 15, 700)
        for x, dash in ((170, ''), (430, ' stroke-dasharray="5 4"')):
            o += f'<rect x="{x-30}" y="{y-20}" width="60" height="40" fill="{"#e7c9a9" if not dash else "none"}" stroke="#7c2d12" stroke-width="1.5"{dash}/>'
        o += pijl(170, y - 35, 170 + v1 * HK, y - 35, V_KL) + vlab(170 - (8 if v1 > 0 else -8), y - 30, 'end' if v1 > 0 else 'start')
        if fr:
            o += punt(170, y, INK, 3.5) + pijl(170, y, 170 + fr * 60, y, '#111827') + t(170 + fr * 66, y + 18, 'F' + sub('r'), '#111827', 'start' if fr > 0 else 'end', 14, 700)
        else:
            o += t(170, y + 40, 'F' + sub('r') + ' = 0 N', '#111827', 'middle', 13, 700)
        if opl:
            o += pijl(430, y - 35, 430 + v2 * HK, y - 35, V_KL) + vlab(430 - (8 if v2 > 0 else -8), y - 30, 'end' if v2 > 0 else 'start')
    return svg(o, w, h)
k_rbew_aso = kader('Ken dit · Wat doet F<sub>r</sub> met de snelheid?', '<ul><li>F<sub>r</sub> in <b>dezelfde zin</b> als v → de snelheidsvector wordt <b>langer</b>: het voorwerp gaat <b>sneller</b>.</li><li>F<sub>r</sub> in <b>tegengestelde zin</b> → de snelheidsvector wordt <b>korter</b>: het voorwerp gaat <b>trager</b>.</li><li>F<sub>r</sub> = 0 → de snelheidsvector blijft <b>even lang</b>: het voorwerp gaat <b>even snel</b> verder.</li></ul>') + '<p><b>Uitgewerkt voorbeeld · Een auto die al rijdt.</b> Een auto rijdt naar rechts. De resulterende kracht is gegeven. Hoe teken je de snelheid even later?</p>' + figuur(f_rbew_aso(), 'Drie keer dezelfde auto die naar rechts rijdt, met een andere resulterende kracht.') + '<ol><li><b>Kijk naar v:</b> v wijst naar rechts. <i>Waarom?</i> Je vergelijkt F<sub>r</sub> met v.</li><li><b>Vergelijk de zin:</b> bovenaan wijst F<sub>r</sub> mee met v, onderaan tegen v in, in het midden is er geen F<sub>r</sub>.</li><li><b>Besluit:</b> bovenaan teken je v even later langer (sneller), in het midden even lang (even snel), onderaan korter (trager).</li></ol><div style="background:#FFF7ED;border-left:4px solid #D97706;border-radius:0 8px 8px 0;padding:8px 12px;margin:12px 0"><b style="color:#B45309">Let op.</b> F<sub>r</sub> naar links betekent <b>niet</b> dat de auto naar links rijdt. De auto onderaan rijdt nog naar rechts, maar <b>trager</b>.</div>'
def V(ox, oy, dx, dy):  # hokjes -> pixels (dy positief = omhoog)
    return ox + dx * HK, oy - dy * HK
def schaalbalk(x, y, tekst):
    return f'<line x1="{x}" y1="{y}" x2="{x + HK}" y2="{y}" stroke="{INK}" stroke-width="2"/><line x1="{x}" y1="{y-5}" x2="{x}" y2="{y+5}" stroke="{INK}" stroke-width="2"/><line x1="{x+HK}" y1="{y-5}" x2="{x+HK}" y2="{y+5}" stroke="{INK}" stroke-width="2"/>' + t(x + HK + 8, y + 5, tekst, INK, 'start', 13, 600)
def lbl(x, y, s_, kleur, anker='start'):
    return t(x, y, s_, kleur, anker, 14, 700)
def paral(ox, oy, a, b, opl):
    """twee krachten a, b (hokjes) vanuit O; opl: hulplijnen + Fr"""
    p1, p2 = V(ox, oy, *a), V(ox, oy, *b); pr = V(ox, oy, a[0] + b[0], a[1] + b[1])
    o = ''
    if opl and (a[0] + b[0], a[1] + b[1]) != (0, 0):
        o += lijn(*p1, *pr, '#94a3b8', 1.4, '5 4') + lijn(*p2, *pr, '#94a3b8', 1.4, '5 4') + pijl(ox, oy, *pr, R)
    o += pijl(ox, oy, *p1, B) + pijl(ox, oy, *p2, G) + punt(ox, oy, INK, 4)
    return o, p1, p2, pr


# kenmerken vergelijken: zes krachten op een blokje
KENM = [('a', (4, 0)), ('b', (0, 4)), ('c', (-4, 0)), ('d', (6, 0)), ('e', (0, -4)), ('f', (-6, 0))]
def f_kenm():
    w, h = 600, 360; o = rooster(w, h)
    for k, (letter, (dx, dy)) in enumerate(KENM):
        cx = 100 + (k % 3) * 200; cy = 90 + (k // 3) * 170
        o += f'<rect x="{cx-14}" y="{cy-14}" width="28" height="28" fill="#e7c9a9" stroke="#7c2d12" stroke-width="2"/>'
        o += pijl(cx, cy, *V(cx, cy, dx, dy), B) + punt(cx, cy, INK, 4) + t(cx - 85, cy - 60, letter, INK, 'start', 16, 700)
    o += schaalbalk(470, 346, '≙ 10 N')
    return svg(o, w, h)

# 9 · loodrecht: twee kinderen trekken een slee over het ijs (bovenaanzicht)
def f_lood(opl):
    w, h = 600, 260; ox, oy = 200, 200
    o = rooster(w, h) + f'<rect x="{ox-50}" y="{oy-20}" width="50" height="40" rx="6" fill="#e7c9a9" stroke="#7c2d12" stroke-width="2"/>'
    g, p1, p2, pr = paral(ox, oy, (8, 0), (0, 6), opl); o += g
    o += lbl(p1[0] - 6, p1[1] + 24, 'F₁', B, 'end') + lbl(p2[0] + 8, p2[1] + 14, 'F₂', G)
    if opl: o += lbl(pr[0] + 8, pr[1] + 4, 'Fr', R)
    o += schaalbalk(440, 240, '≙ 5 N')
    return svg(o, w, h)

# 10 · situatieblad: zelfde F1 en F2 (50 N), steeds grotere hoek
SIT = [('a', (3, 4)), ('b', (0, 5)), ('c', (-3, 4)), ('d', (-5, 0))]
def f_sit(opl):
    w, h = 600, 400; o = rooster(w, h)
    for k, (letter, b) in enumerate(SIT):
        cx = 150 + (k % 2) * 300; cy = 160 + (k // 2) * 200 - (20 if k < 2 else 0)
        ox = cx - 30
        g, p1, p2, pr = paral(ox, cy, (5, 0), b, opl); o += g
        o += t(cx - 130, cy - 120 + (20 if k < 2 else 0), letter, INK, 'start', 16, 700)
        o += lbl(p1[0] - 4, p1[1] + 22, 'F₁', B, 'end') + lbl(p2[0] + (8 if b[0] >= 0 else -8), p2[1] + 4, 'F₂', G, 'start' if b[0] >= 0 else 'end')
        if opl and b != (-5, 0): o += lbl(pr[0] + 8, pr[1] + 4, 'Fr', R)
        if opl and b == (-5, 0): o += t(ox, cy + 30, 'Fr = 0 N', R, 'middle', 13)
    o += schaalbalk(470, 18, '≙ 10 N')
    return svg(o, w, h)

# 11 · twee sleepboten trekken een schip (bovenaanzicht)
def f_boten(opl):
    w, h = 600, 260; ox, oy = 240, 130
    o = rooster(w, h) + f'<path d="M{ox},{oy} q-30,-28 -200,-28 l0,56 q170,0 200,-28z" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>'
    g, p1, p2, pr = paral(ox, oy, (4, 3), (4, -3), opl); o += g
    o += lbl(p1[0] + 6, p1[1], 'F₁', B) + lbl(p2[0] + 6, p2[1] + 14, 'F₂', G)
    if opl: o += lbl(pr[0] + 8, pr[1] + 5, 'Fr', R)
    o += schaalbalk(440, 240, '≙ 1000 N')
    return svg(o, w, h)

# 12 · ontbinden langs twee schuine richtingen
def f_ontb_schuin(opl):
    w, h = 600, 280; ox, oy = 180, 230
    o = rooster(w, h)
    o += lijn(ox - 120, oy, ox + 300, oy, INK, 1.4, '6 5') + t(ox + 300, oy - 8, 'a', INK, 'end', 15)
    e = V(ox, oy, 5, 10); b0 = V(ox, oy, -1, -2)
    o += lijn(*b0, *e, INK, 1.4, '6 5') + t(e[0] + 8, e[1] + 14, 'b', INK, 'start', 15)
    pF = V(ox, oy, 6, 4); o += pijl(ox, oy, *pF, R) + lbl(pF[0] + 8, pF[1] + 4, 'F', R) + punt(ox, oy, INK, 4)
    if opl:
        pa = V(ox, oy, 4, 0); pb = V(ox, oy, 2, 4)
        o += lijn(*pF, *pa, '#94a3b8', 1.4, '4 4') + lijn(*pF, *pb, '#94a3b8', 1.4, '4 4')
        o += pijl(ox, oy, *pa, B) + pijl(ox, oy, *pb, G) + lbl(pa[0] - 4, pa[1] + 22, 'Fa', B, 'end') + lbl(pb[0] - 10, pb[1] + 4, 'Fb', G, 'end')
    o += schaalbalk(440, 260, '≙ 5 N')
    return svg(o, w, h)

# 13 · een bolderkar trekken: zelf een schaal kiezen
def f_bolder(opl):
    w, h = 600, 300; ox, oy = 200, 220
    o = rooster(w, h) + '<rect x="0" y="260" width="600" height="40" fill="#d6d3d1" opacity=".55"/>'
    o += f'<rect x="{ox-150}" y="{oy-10}" width="140" height="34" rx="4" fill="#93c5fd" stroke="#1e3a8a" stroke-width="2"/>'
    o += f'<circle cx="{ox-125}" cy="250" r="10" fill="#475569"/><circle cx="{ox-35}" cy="250" r="10" fill="#475569"/>'
    o += f'<line x1="{ox-10}" y1="{oy+7}" x2="{ox}" y2="{oy}" stroke="#1e3a8a" stroke-width="3"/>'
    e = V(ox, oy, 14, 10.5); o += lijn(ox, oy, *e, '#a16207', 2.2, '') + t(e[0] - 6, e[1] + 22, 'touw', '#a16207', 'end', 13, 600) + punt(ox, oy, INK, 4) + t(ox - 6, oy - 10, 'A', INK, 'end', 14)
    if opl:
        pF = (ox + 9.6 * HK, oy - 7.2 * HK); px = (pF[0], oy); py = (ox, pF[1])
        o += lijn(*pF, *px, '#94a3b8', 1.4, '4 4') + lijn(*pF, *py, '#94a3b8', 1.4, '4 4')
        o += pijl(ox, oy, *pF, R) + pijl(ox, oy, *px, B) + pijl(ox, oy, *py, G)
        o += lbl(pF[0] + 8, pF[1] + 4, 'F', R) + lbl((ox + px[0]) / 2, oy + 24, 'Fx', B, 'middle') + lbl(ox - 10, (oy + py[1]) / 2, 'Fy', G, 'end')
    return svg(o, w, h)

# 14 · een lamp aan twee kabels: evenwicht
def f_lamp(opl):
    w, h = 600, 340; ox, oy = 300, 160
    o = rooster(w, h) + '<rect x="0" y="0" width="600" height="20" fill="#d6d3d1"/>'
    l1 = V(ox, oy, -6, 8); l2 = V(ox, oy, 6, 8)
    o += f'<line x1="{ox}" y1="{oy}" x2="{l1[0]}" y2="{max(l1[1],20)}" stroke="#475569" stroke-width="2"/><line x1="{ox}" y1="{oy}" x2="{l2[0]}" y2="{max(l2[1],20)}" stroke="#475569" stroke-width="2"/>'
    o += f'<path d="M{ox-18},{oy+4} q18,-26 36,0 z" fill="#fde68a" stroke="#a16207" stroke-width="2"/>'
    o += pijl(ox, oy, *V(ox, oy, 0, -6), PAARS_) + lbl(ox + 8, oy + 6 * HK - 4, 'Fz', PAARS_) + punt(ox, oy, INK, 4)
    if opl:
        pk = V(ox, oy, 0, 6); a1 = V(ox, oy, -2.25, 3); a2 = V(ox, oy, 2.25, 3)
        o += lijn(*pk, *a1, '#94a3b8', 1.4, '4 4') + lijn(*pk, *a2, '#94a3b8', 1.4, '4 4')
        o += pijl(ox, oy, *pk, R) + lbl(ox + 8, pk[1] + 4, 'Fk', R)
        o += pijl(ox, oy, *a1, B) + pijl(ox, oy, *a2, G) + lbl(a1[0] - 8, a1[1] + 14, 'F₁', B, 'end') + lbl(a2[0] + 8, a2[1] + 14, 'F₂', G)
    o += schaalbalk(440, 320, '≙ 10 N')
    return svg(o, w, h)
PAARS_ = '#7c3aed'

# ---------- tekst ----------
lesdoelen = '''<p>Na dit hoofdstuk kan je:</p><ul class="doelen">
<li>het <b>statisch</b> en <b>dynamisch effect</b> van een kracht herkennen en noteren in concrete situaties;</li>
<li>een kracht definiëren als mogelijke oorzaak van <b>vormverandering</b> of van verandering in <b>bewegingstoestand</b>;</li>
<li>een kracht voorstellen als <b>vector</b> en de 4 kenmerken benoemen;</li>
<li>krachten tekenen als vectoren met een <b>schaal</b>, en met de schaal de <b>grootte</b> van een vector bepalen;</li>
<li>met een tekening of berekening de <b>resulterende kracht</b> bepalen van krachten met hetzelfde aangrijpingspunt, met dezelfde en/of verschillende richting en zin;</li>
<li>een kracht <b>ontbinden</b> volgens zijn componenten;</li>
<li>uitleggen wat <b>traagheid</b> is en de <b>traagheidswet</b> toepassen;</li>
<li>uit de resulterende kracht afleiden of de snelheid van een voorwerp <b>toeneemt, afneemt, gelijk blijft of van richting verandert</b>, en de snelheidsvector even later tekenen.</li></ul>'''

voorkennis = '<p>Dit moet je al kennen. Twijfel je? Herhaal het dan eerst.</p><ul><li><b>Grootheden en eenheden</b>: elke grootheid heeft een symbool en een SI-eenheid, bv. massa m in kg, kracht F in N (hoofdstuk Rekenen in de fysica).</li><li>Sneller, trager of even snel bewegen herkennen (dagelijks leven).</li><li>Met een <b>lat</b> lengtes meten en met een <b>geodriehoek</b> hoeken meten en evenwijdige lijnen tekenen.</li><li><b>Stelling van Pythagoras</b> (wiskunde): in een rechthoekige driehoek is c² = a² + b².</li></ul>'

d1 = f'''<p>Je ziet een kracht niet. Je ziet wel wat ze doet: haar <b>effect</b>.</p>
{figuur(fig_effect, 'Links: het blokje oefent een kracht uit op de veer en rekt ze uit (statisch effect). Rechts: een kracht zet een bal in beweging (dynamisch effect).')}
<table class="vb"><tr><td>Statisch effect</td><td>de <b>vorm</b> van het voorwerp verandert: uitrekken, indrukken, buigen</td></tr>
<tr><td>Dynamisch effect</td><td>de <b>bewegingstoestand</b> verandert: het voorwerp vertrekt, gaat sneller of trager, stopt of verandert van richting</td></tr></table>
<table class="vb"><tr><td>massastuk aan een veer</td><td>statisch</td><td>het massastuk trekt aan de veer: de veer rekt uit</td></tr>
<tr><td>spons indrukken</td><td>statisch</td><td>je hand drukt de spons in</td></tr>
<tr><td>plank buigt door</td><td>statisch</td><td>het gewicht van een persoon buigt de plank</td></tr>
<tr><td>bal wegtrappen</td><td>dynamisch</td><td>de bal lag stil en beweegt daarna: de snelheid wordt groter</td></tr>
<tr><td>fietser remt</td><td>dynamisch</td><td>de remkracht maakt de fiets trager</td></tr>
<tr><td>magneet en knikker</td><td>dynamisch</td><td>de magneet trekt een rollende stalen knikker opzij: de richting verandert</td></tr></table>
{kader('Definitie', '<p>Een <b>kracht</b> is de oorzaak van een <b>vormverandering</b> (statisch effect) of van een verandering in <b>bewegingstoestand</b> (dynamisch effect) van een voorwerp.</p>')}
<p>Soms zie je beide effecten tegelijk: een tennisbal die tegen het racket botst, wordt even platgedrukt (statisch) en vliegt terug (dynamisch).</p>
{tool('krachten-beweging.html#s0', 'Bekijk effecten van krachten in de tool')}
{denk('denk_1', 'Je duwt met al je kracht tegen de muur van de klas. De muur beweegt niet en je ziet niets veranderen. Werkt er dan wel een kracht?', [
  ('Is er een dynamisch effect?', 'Nee: de muur verandert niet van bewegingstoestand.'),
  ('Is er een statisch effect?', 'Ja, maar heel klein: de muur wordt een heel klein beetje ingedrukt. Je voelt het effect ook in je eigen handen, die platgedrukt worden.'),
  ('Besluit', 'Een kracht werkt ook als je het effect niet goed ziet.'),
], 'Ja, er werkt een kracht. Het effect is statisch en heel klein.')}'''

d2 = f'''<p>Een kracht heeft niet alleen een <b>grootte</b>, maar ook een <b>richting</b> en een <b>zin</b>. Daarom stellen we een kracht voor met een pijl: een <b>vector</b>. Het symbool is <b>F</b> met een pijltje erboven; de eenheid is de <b>newton (N)</b>.</p>
{figuur(fig_vector, 'De vier kenmerken van een krachtvector.')}
{kader('Kenmerken van een kracht', '<p><b>Aangrijpingspunt</b>: het punt waar de kracht op het voorwerp werkt. Daar begint de pijl.<br><b>Richting</b>: de rechte waarop de pijl ligt (horizontaal, verticaal, schuin onder een hoek …).<br><b>Zin</b>: naar welke kant de pijl wijst (naar links, naar boven …).<br><b>Grootte</b>: hoe groot de kracht is, in N. Op de tekening is dat de lengte van de pijl, op schaal.</p>')}
<h3>Een kracht tekenen op schaal</h3>
<ol><li>Kies een <b>schaal</b>, bv. 1 cm ≙ 10 N (lees: 1 cm stelt 10 N voor).</li>
<li>Bereken de <b>lengte</b>: grootte gedeeld door de schaalwaarde. 35 N : 10 N = 3,5 → 3,5 cm.</li>
<li>Duid het <b>aangrijpingspunt</b> aan met een stip.</li>
<li>Teken vanuit dat punt de pijl in de juiste <b>richting</b> en <b>zin</b>, met de berekende lengte.</li>
<li>Schrijf het symbool en de grootte bij de pijl: F = 35 N.</li></ol>
<p>De <b>zwaartekracht</b> teken je altijd vanuit het midden (zwaartepunt) van het voorwerp, verticaal naar beneden.</p>
<h3>De grootte aflezen</h3>
<p>Omgekeerd kan je uit een tekening de grootte bepalen: <b>meet de lengte</b> van de pijl en <b>vermenigvuldig</b> met de schaal. Een pijl van 4,2 cm met de schaal 1 cm ≙ 20 N stelt 4,2 · 20 N = 84 N voor.</p>
{tool('krachten-beweging.html#s0b', 'Oefen: een kracht tekenen op schaal')}
{denk('denk_2', 'Je tekent een kracht van 35 N met de schaal 1 cm ≙ 10 N. Je buur kiest 1 cm ≙ 5 N. Wie tekent de langste pijl? Hoe lang zijn beide pijlen?', [
  ('Schaal 1 cm ≙ 10 N', '35 N : 10 N = 3,5 → 3,5 cm'), ('Schaal 1 cm ≙ 5 N', '35 N : 5 N = 7 → 7,0 cm'),
  ('Vergelijk', 'Met een kleinere schaalwaarde wordt de pijl langer. De kracht zelf blijft even groot.')], 'De buur tekent een pijl van 7,0 cm, jij een pijl van 3,5 cm. Het is dezelfde kracht.')}'''

d3 = f'''<p>Werken er twee of meer krachten in hetzelfde aangrijpingspunt, dan kan je ze vervangen door <b>één kracht</b> die hetzelfde effect heeft: de <b>resulterende kracht F<sub>r</sub></b> (of krachtensom). Dat noem je krachten <b>samenstellen</b>.</p>
<h3>Krachten met dezelfde zin</h3>
{figuur(fig_zelfde, 'Kop-staartmethode: teken F₂ verder vanaf de kop van F₁. F<sub>r</sub> loopt van het begin van F₁ tot de kop van F₂.')}
<p>Tel de groottes op: <b>F<sub>r</sub> = F₁ + F₂</b>. F<sub>r</sub> heeft dezelfde richting en zin als de twee krachten.</p>
<p><b>Voorbeeld.</b> Twee leerlingen duwen een kast naar rechts, met 40 N en 30 N. F<sub>r</sub> = 40 N + 30 N = <b>70 N naar rechts</b>.</p>
{tool('krachten-construeren.html#1.1', 'In de tool: Krachten met dezelfde zin')}
<h3>Krachten met tegengestelde zin</h3>
{figuur(fig_tegen, 'Ook hier kop-staart: F₂ begint aan de kop van F₁ en wijst terug. F<sub>r</sub> loopt van het begin van F₁ tot de kop van F₂.')}
<p>Trek de kleinste grootte af van de grootste: <b>F<sub>r</sub> = F₁ − F₂</b> (F₁ is de grootste). F<sub>r</sub> heeft dezelfde richting en de <b>zin van de grootste kracht</b>.</p>
<p><b>Voorbeeld.</b> Een fietser trapt met een kracht van 60 N naar voor. Wind en wrijving werken samen met 25 N naar achter. F<sub>r</sub> = 60 N − 25 N = <b>35 N naar voor</b>.</p>
<p><b>Voorbeeld.</b> Een sleepboot op het kanaal in Brussel trekt een schip met 8000 N naar het noorden. De stroming en het water werken met 3000 N naar het zuiden. F<sub>r</sub> = 8000 N − 3000 N = <b>5000 N naar het noorden</b>.</p>
{figuur(fig_evenwicht, 'Zijn de twee tegengestelde krachten even groot, dan is de resulterende kracht nul.')}
<p>Zijn de tegengestelde krachten <b>even groot</b>, dan is <b>F<sub>r</sub> = 0</b>. De krachten zijn in <b>evenwicht</b>: bv. een boek op tafel (de zwaartekracht naar beneden en de kracht van de tafel naar boven) of twee even sterke teams bij touwtrekken.</p>
{tool('krachten-construeren.html#1.2', 'In de tool: Krachten met tegengestelde zin')}
<h3>Loodrecht en niet-loodrecht op elkaar staande krachten</h3>
{figuur(fig_lood, 'Twee loodrechte krachten: het parallellogram is een rechthoek. Bereken F<sub>r</sub> met Pythagoras.')}
<p>Gebruik de <b>parallellogrammethode</b>: teken beide krachten vanuit hetzelfde punt O. Teken met je geodriehoek door de kop van elke kracht een hulplijn evenwijdig met de andere kracht. De <b>diagonaal vanuit O</b> is F<sub>r</sub>. Meet de lengte en zet om met de schaal. Meet ook de hoek als je de richting moet geven.</p>
<p>Staan de krachten <b>loodrecht</b> op elkaar, dan kan je F<sub>r</sub> ook berekenen met de <b>stelling van Pythagoras</b>: <b>F<sub>r</sub> = √(F₁² + F₂²)</b>. Bv. 40 N en 30 N: F<sub>r</sub> = √(1600 + 900) = √2500 = 50 N.</p>
{figuur(fig_schuin, 'Twee schuine krachten van 50 N met een hoek van 60°: F<sub>r</sub> meet je op de tekening.')}
<p>Staan de krachten <b>niet loodrecht</b>, dan bepaal je F<sub>r</sub> met de tekening. F<sub>r</sub> is dan kleiner dan F₁ + F₂: de krachten werken maar voor een deel samen.</p>
{tool('krachten-construeren.html#2.1', 'In de tool: Loodrecht op elkaar staande krachten')} {tool('krachten-construeren.html#2.2', 'In de tool: Niet-loodrecht op elkaar staande krachten')}
{kader('Overzicht: krachten samenstellen', '<p><b>Zelfde richting, zelfde zin</b>: F<sub>r</sub> = F₁ + F₂, zelfde zin.<br><b>Zelfde richting, tegengestelde zin</b>: F<sub>r</sub> = F₁ − F₂, zin van de grootste. Even groot: F<sub>r</sub> = 0 (evenwicht).<br><b>Loodrecht</b>: parallellogram, F<sub>r</sub> = √(F₁² + F₂²).<br><b>Niet-loodrecht</b>: parallellogram, F<sub>r</sub> meten op de tekening.</p>')}
{denk('denk_3', 'Nora en Ilias trekken aan hetzelfde touw, elk met 100 N, maar in tegengestelde zin. Hoe groot is de resulterende kracht? Gebeurt er dan niets met het touw?', [
  ('Bereken F<sub>r</sub>', '100 N − 100 N = 0 N: de krachten zijn in evenwicht.'),
  ('Dynamisch effect?', 'Nee: het touw beweegt niet, want F<sub>r</sub> = 0.'),
  ('Statisch effect?', 'Ja: het touw staat strak gespannen en rekt een beetje uit. Elke kracht apart heeft een effect op de vorm.'),
], 'F<sub>r</sub> = 0: geen verandering van beweging, maar het touw wordt wel uitgerekt.')}
{denk('denk_4', 'Twee krachten van 30 N en 40 N werken op hetzelfde voorwerp. Hoe groot kan de resulterende kracht zijn? Wat is de kleinste en de grootste waarde?', [
  ('Grootste', 'Zelfde richting en zin: 30 N + 40 N = 70 N.'), ('Kleinste', 'Zelfde richting, tegengestelde zin: 40 N − 30 N = 10 N.'), ('Daartussen', 'Bij elke andere hoek ligt F<sub>r</sub> tussen 10 N en 70 N. Loodrecht: √(30² + 40²) = 50 N.')], 'F<sub>r</sub> ligt tussen 10 N en 70 N, afhankelijk van de hoek tussen de krachten.')}'''

d4 = f'''<p><b>Ontbinden</b> is het omgekeerde van samenstellen: je vervangt één kracht door <b>twee krachten</b> (de <b>componenten</b>) die samen hetzelfde effect hebben. Meestal ontbind je volgens twee loodrechte richtingen, bv. horizontaal en verticaal.</p>
{figuur(fig_ontb, 'Ontbinden: de kracht F is de diagonaal; de componenten zijn de zijden van het parallellogram.')}
<p>Je trekt een koffer met wieltjes met een kracht van 50 N, schuin omhoog onder 30° met de grond. Alleen de <b>horizontale component</b> F<sub>x</sub> ≈ 43 N trekt de koffer <b>vooruit</b>. De <b>verticale component</b> F<sub>y</sub> ≈ 25 N tilt de koffer een beetje <b>op</b>. Controle met Pythagoras: √(43² + 25²) ≈ 50 N. Hoe schuiner je trekt, hoe kleiner F<sub>x</sub>.</p>
<h3>Ontbinden in het dagelijks leven</h3>
<p>Vaak werkt maar één component van een kracht mee. Kijk welk deel van de kracht nuttig is.</p>
<table class="vb"><tr><td>Een grasmaaier duwen</td><td>Je duwt schuin naar beneden langs de stang. F<sub>x</sub> duwt de maaier vooruit. F<sub>y</sub> is naar de grond gericht: dat helpt niet om vooruit te gaan.</td></tr>
<tr><td>Een slee op een helling</td><td>De zwaartekracht wijst recht naar beneden. Je ontbindt ze langs de helling (de slee glijdt naar beneden) en loodrecht op de helling (naar de helling toe). Hoe steiler de helling, hoe groter de component langs de helling.</td></tr>
<tr><td>Een lamp aan twee kabels</td><td>Je ontbindt de zwaartekracht op de lamp in de richting van elke kabel. De kabel die het steilst hangt, moet het meest dragen.</td></tr>
<tr><td>Natte was aan een waslijn</td><td>Hangt de waslijn bijna horizontaal, dan zijn de krachten in de lijn veel groter dan het gewicht van de was. Daarom kan een strak gespannen waslijn knappen.</td></tr></table>
<p>De gegeven richtingen hoeven dus niet loodrecht te zijn (de lamp, de waslijn): je kan een kracht volgens elke twee richtingen ontbinden met dezelfde methode.</p>
<p><b>Zo ontbind je een kracht.</b> De gegeven richtingen zijn gestippelde lijnen door het aangrijpingspunt. Teken vanaf de <b>kop van F</b> hulplijnen evenwijdig met de gegeven richtingen. Teken de componenten vanuit het <b>aangrijpingspunt</b> tot de snijpunten. Meet hun lengte en reken om met de schaal.</p>
{tool('krachten-construeren.html#3.1', 'In de tool: Loodrecht op elkaar staande componenten')} {tool('krachten-construeren.html#3.2', 'In de tool: Niet-loodrecht op elkaar staande componenten')}
{denk('denk_5', 'Je trekt een slee met een touw. Eerst hou je het touw bijna horizontaal, daarna trek je het touw steil omhoog, telkens met 50 N. Wanneer gaat de slee het best vooruit?', [
  ('Ontbind de kracht', 'Ontbind je trekkracht in een horizontale en een verticale component.'),
  ('Bijna horizontaal', 'Bijna de hele kracht is horizontaal: een grote component vooruit.'),
  ('Steil omhoog', 'Een groot deel van de kracht is verticaal. De horizontale component is klein.'),
], 'Met het touw bijna horizontaal is de horizontale component het grootst: de slee gaat dan het best vooruit.')}'''

oefs = f'''<p>Maak deze oefeningen <b>op papier</b>. Bij constructies gebruik je een lat en een geodriehoek. De oplossingen verschijnen hier nadat we de oefeningen in de les besproken hebben.</p>
<p><button class="knop licht" data-print="oef">🖨 Druk de oefeningen af</button></p>
{oef('opl_1', 1, 'Statisch of dynamisch?', 'Is het effect van de kracht statisch, dynamisch of allebei? Leg kort uit.<ol class="deelvragen" type="a"><li>Je knijpt in een stressbal.</li><li>Een doelman vangt een bal.</li><li>Een tram van de MIVB remt voor een halte.</li><li>Een pijl wordt afgeschoten met een boog.</li><li>Een auto botst tegen een paal.</li><li>Een fietser neemt een bocht.</li></ol>', [
  ('a', 'statisch: de vorm verandert'), ('b', 'dynamisch: de bal stopt'), ('c', 'dynamisch: de tram vertraagt'), ('d', 'allebei: de boog vervormt en de pijl begint te bewegen'), ('e', 'allebei: de auto krijgt een deuk en stopt'), ('f', 'dynamisch: de richting verandert')], 'Vorm verandert: statisch. Bewegingstoestand verandert: dynamisch.')}
{oef('opl_2', 2, 'Kenmerken', 'Je trekt aan een touw dat vastzit aan een kar, met een kracht van 80 N horizontaal naar rechts. Noteer de vier kenmerken van die kracht.', [
  ('Aangrijpingspunt', 'het punt waar het touw aan de kar vastzit'), ('Richting', 'horizontaal'), ('Zin', 'naar rechts'), ('Grootte', '80 N')], 'Aangrijpingspunt, richting, zin en grootte.')}
{oef('opl_3', 3, 'Tekenen op schaal', 'Teken op schaal.<ol class="deelvragen" type="a"><li>Een kracht van 250 N horizontaal naar links. Schaal: 1 cm ≙ 50 N.</li><li>Je duwt een kast met een kracht van 60 N horizontaal naar rechts. Schaal: 1 cm ≙ 20 N.</li></ol>', [
  ('a', '250 N : 50 N = 5 → een pijl van 5,0 cm naar links'), ('b', '60 N : 20 N = 3 → een pijl van 3,0 cm horizontaal naar rechts, vanuit het punt waar je tegen de kast duwt')], 'Lengte = grootte : schaalwaarde.')}
{oef('opl_4', 4, 'Grootte aflezen', 'Bepaal de grootte van de kracht.<ol class="deelvragen" type="a"><li>Een pijl van 4,5 cm. Schaal: 1 cm ≙ 50 N.</li><li>Een pijl van 3,2 cm. Schaal: 1 cm ≙ 5 N.</li><li>Een pijl van 6,0 cm. Schaal: 1 cm ≙ 0,5 N.</li></ol>', [
  ('a', '4,5 · 50 N = 225 N'), ('b', '3,2 · 5 N = 16 N'), ('c', '6,0 · 0,5 N = 3,0 N')], 'Grootte = lengte · schaalwaarde.')}
{oef('opl_4b', 4, 'Kenmerken vergelijken', 'Op elke tekening werkt een kracht op een blokje. Het aangrijpingspunt is telkens het midden van het blokje.' + figuur(f_kenm(), '') + '<ol class="deelvragen" type="a"><li>Welke krachten hebben dezelfde richting als kracht a?</li><li>Welke krachten hebben dezelfde zin als kracht a?</li><li>Welke krachten hebben dezelfde grootte als kracht a? Hoe groot is die?</li><li>Welke twee krachten verschillen alleen in zin? Er zijn twee paren.</li><li>Hoe groot is kracht f?</li></ol>', [
  ('a', 'c, d en f: ook horizontaal.'), ('b', 'alleen d: ook naar rechts.'), ('c', 'b, c en e: ook 4 hokjes, dus 40 N.'), ('d', 'a en c (horizontaal, 40 N), b en e (verticaal, 40 N).'), ('e', '6 hokjes · 10 N = 60 N.')],
  'Richting = de rechte (horizontaal, verticaal …). Zin = naar welke kant op die rechte.')}
{oef('opl_5', 5, 'Zelfde zin', 'Twee krachten van 30 N en 50 N werken op hetzelfde punt, in dezelfde richting en zin. Construeer F<sub>r</sub> met de schaal 1 cm ≙ 10 N en bereken F<sub>r</sub>.', [
  ('Constructie', 'F₁ = 3,0 cm, F₂ = 5,0 cm kop aan staart: F<sub>r</sub> = 8,0 cm.'), ('Berekening', 'F<sub>r</sub> = 30 N + 50 N = 80 N')], 'F<sub>r</sub> = 80 N, in dezelfde zin als beide krachten.')}
{oef('opl_6', 6, 'Tegengestelde zin', 'Op een kar werkt een kracht van 70 N naar rechts en een kracht van 25 N naar links, in hetzelfde punt. Construeer F<sub>r</sub> (1 cm ≙ 10 N) en bereken F<sub>r</sub>. Welke zin heeft F<sub>r</sub>?', [
  ('Constructie', 'F₁ = 7,0 cm naar rechts; vanaf de kop F₂ = 2,5 cm terug naar links. F<sub>r</sub> loopt van het begin van F₁ tot de kop van F₂: 4,5 cm.'),
  ('Berekening', 'F<sub>r</sub> = 70 N − 25 N = 45 N'), ('Zin', 'de zin van de grootste kracht: naar rechts')], 'F<sub>r</sub> = 45 N naar rechts.')}
{oef('opl_7', 7, 'Tegengestelde zin in het dagelijks leven', 'Bepaal telkens F<sub>r</sub> (grootte en zin).<ol class="deelvragen" type="a"><li>Een lift wordt met 12 000 N omhoog getrokken. De zwaartekracht op de lift is 10 000 N.</li><li>Een parachutist: zwaartekracht 800 N naar beneden, luchtweerstand 800 N naar boven.</li><li>Een duwbak op het kanaal: de motor duwt met 6000 N vooruit, het water remt met 7500 N.</li></ol>', [
  ('a', 'F<sub>r</sub> = 12 000 N − 10 000 N = 2000 N omhoog'), ('b', 'F<sub>r</sub> = 800 N − 800 N = 0 N: evenwicht'), ('c', 'F<sub>r</sub> = 7500 N − 6000 N = 1500 N naar achter')], 'Trek af en neem de zin van de grootste kracht.')}
{oef('opl_8', 8, 'Touwtrekken', 'Team A trekt met 4 kinderen van elk 150 N naar links. Team B trekt met 3 kinderen van elk 180 N naar rechts. Bereken de resulterende kracht op het touw. Welk team wint?', [
  ('Team A', '4 · 150 N = 600 N naar links'), ('Team B', '3 · 180 N = 540 N naar rechts'), ('F<sub>r</sub>', '600 N − 540 N = 60 N naar links')], 'F<sub>r</sub> = 60 N naar links: team A wint.')}
{oef_fig('opl_9', 9, 'Loodrechte krachten', 'Twee kinderen trekken een slee over het ijs. Je ziet de slee van boven. Teken op de figuur met lat en geodriehoek. Begin elke pijl in het aangrijpingspunt.<ol class="deelvragen" type="a"><li>Lees de grootte van de krachten F₁ en F₂ af met de schaal.</li><li>Construeer de resulterende kracht met de parallellogrammethode.</li><li>Meet de resulterende kracht en controleer met de stelling van Pythagoras.</li></ol>', f_lood(False), [
  ('a', 'F₁: 8 hokjes · 5 N = 40 N. F₂: 6 hokjes · 5 N = 30 N.'), ('b', 'Hulplijnen vanaf de kop van elke kracht, evenwijdig met de andere kracht. De diagonaal vanuit het aangrijpingspunt is F<sub>r</sub>.'),
  ('c', 'F<sub>r</sub> = 10 hokjes · 5 N = 50 N. Pythagoras: √(40² + 30²) = √2500 = 50 N.')], 'F<sub>r</sub> = 50 N, schuin tussen beide krachten in.', f_lood(True))}
{oef_fig('opl_10', 10, 'Welke hoek geeft de grootste resulterende kracht?', 'Op elke tekening werken twee krachten van 50 N op hetzelfde punt. Alleen de hoek tussen de krachten verschilt. Teken op de figuur met lat en geodriehoek. Begin elke pijl in het aangrijpingspunt.<ol class="deelvragen" type="a"><li>Construeer telkens de resulterende kracht.</li><li>Meet telkens de grootte van de resulterende kracht.</li><li>Vul aan: hoe groter de hoek tussen de krachten, hoe … de resulterende kracht.</li><li>Bij welke hoek is de resulterende kracht 0 N? Hoe noem je die situatie?</li></ol>', f_sit(False), [
  ('a', 'F<sub>r</sub> ≈ 9 hokjes ≙ 89 N'), ('b', 'F<sub>r</sub> ≈ 7,1 hokjes ≙ 71 N'), ('c', 'F<sub>r</sub> ≈ 4,5 hokjes ≙ 45 N'), ('d', 'F<sub>r</sub> = 0 N'),
  ('Besluit', 'hoe groter de hoek, hoe kleiner de resulterende kracht. Bij 180° en even grote krachten is F<sub>r</sub> = 0 N: evenwicht.')], 'Twee krachten van 50 N geven samen hoogstens 100 N (hoek 0°) en minstens 0 N (hoek 180°).', f_sit(True))}
{oef_fig('opl_11', 11, 'Twee sleepboten', 'Twee sleepboten trekken een vrachtschip de haven uit. Je ziet het schip van boven. Teken op de figuur met lat en geodriehoek. Begin elke pijl in het aangrijpingspunt.<ol class="deelvragen" type="a"><li>Lees de grootte van de krachten F₁ en F₂ af.</li><li>Construeer de resulterende kracht en bepaal haar grootte.</li><li>In welke richting vaart het schip weg?</li><li>Waarom is de resulterende kracht kleiner dan 5000 N + 5000 N?</li></ol>', f_boten(False), [
  ('a', 'F₁ en F₂ zijn elk 5 hokjes lang (schuin: tel 4 hokjes opzij en 3 omhoog of omlaag, en meet): 5 · 1000 N = 5000 N.'), ('b', 'F<sub>r</sub> = 8 hokjes ≙ 8000 N, horizontaal naar rechts.'),
  ('c', 'rechtdoor, in de richting van F<sub>r</sub>: de dwarse delen van F₁ en F₂ heffen elkaar op.'), ('d', 'de krachten staan onder een hoek. Alleen bij dezelfde richting en zin mag je de groottes optellen.')], 'F<sub>r</sub> = 8000 N, recht vooruit.', f_boten(True))}
{oef_fig('opl_12', 12, 'Ontbinden langs schuine richtingen', 'Ontbind de kracht volgens de richtingen a en b. Die richtingen staan niet loodrecht op elkaar. Teken op de figuur met lat en geodriehoek. Begin elke pijl in het aangrijpingspunt.<ol class="deelvragen" type="a"><li>Teken vanaf de punt van de pijl hulplijnen evenwijdig met richting a en met richting b.</li><li>Teken de twee componenten vanuit het aangrijpingspunt tot de snijpunten.</li><li>Meet de componenten en zet om met de schaal.</li></ol>', f_ontb_schuin(False), [
  ('a', 'de hulplijn evenwijdig met b snijdt a; de hulplijn evenwijdig met a snijdt b.'), ('b', 'F<sub>a</sub> loopt langs a, F<sub>b</sub> langs b, allebei vanuit het aangrijpingspunt.'),
  ('c', 'F<sub>a</sub> = 4 hokjes ≙ 20 N; F<sub>b</sub> ≈ 4,5 hokjes ≙ 22 N.')], 'F<sub>a</sub> ≈ 20 N en F<sub>b</sub> ≈ 22 N. Samen hebben ze hetzelfde effect als F (≈ 36 N).', f_ontb_schuin(True))}
{oef_fig('opl_13', 13, 'Een bolderkar trekken', 'Een kind trekt een bolderkar met een kracht van 120 N langs het touw. <ol class="deelvragen" type="a"><li>Kies zelf een schaal, zodat de pijl 8 à 12 hokjes lang wordt. Noteer je schaal (1 hokje ≙ … N).</li><li>Teken de trekkracht in punt A, langs het touw.</li><li>Ontbind de trekkracht in een horizontale en een verticale component. Meet ze en zet om met je schaal.</li><li>Welke component trekt de kar vooruit? Wat doet de andere component?</li></ol>', f_bolder(False), [
  ('a', 'bv. 1 hokje ≙ 10 N: de pijl wordt 120 : 10 = 12 hokjes. Of 1 hokje ≙ 15 N: 8 hokjes.'), ('b', 'de pijl begint in A en ligt op het touw.'),
  ('c', 'bij 1 hokje ≙ 10 N: F<sub>x</sub> ≈ 9,6 hokjes ≙ 96 N en F<sub>y</sub> ≈ 7,2 hokjes ≙ 72 N.'), ('d', 'F<sub>x</sub> trekt de kar vooruit. F<sub>y</sub> tilt de voorkant een beetje op.')], 'F<sub>x</sub> ≈ 96 N vooruit en F<sub>y</sub> ≈ 72 N omhoog. Controle: √(96² + 72²) = 120 N.', f_bolder(True))}
{oef_fig('opl_14', 14, 'Een lamp aan twee kabels', 'Een lamp hangt stil aan twee kabels. De zwaartekracht op de lamp is getekend. Teken op de figuur met lat en geodriehoek. Begin elke pijl in het aangrijpingspunt.<ol class="deelvragen" type="a"><li>De lamp hangt stil. Hoe groot is dan de resulterende kracht op de lamp?</li><li>Teken de kracht die de twee kabels <b>samen</b> op de lamp uitoefenen.</li><li>Ontbind die kracht volgens de richtingen van de twee kabels.</li><li>Hoe groot is de kracht in elke kabel?</li><li>Samen trekken de kabels harder dan 60 N. Hoe komt dat?</li></ol>', f_lamp(False), [
  ('a', 'de lamp hangt stil: F<sub>r</sub> = 0 N.'), ('b', 'F<sub>k</sub> heft F<sub>z</sub> op: 60 N (6 hokjes) verticaal omhoog, in hetzelfde punt.'),
  ('c', 'hulplijnen vanaf de kop van F<sub>k</sub>, evenwijdig met de kabels.'), ('d', 'elke component is ongeveer 3,75 hokjes lang ≙ ongeveer 38 N.'),
  ('e', 'de kabels trekken schuin. Een deel van hun kracht trekt opzij, en die delen heffen elkaar op. Alleen het verticale deel draagt de lamp.')], 'Elke kabel trekt met ongeveer 38 N. Hoe vlakker de kabels hangen, hoe groter die kracht.', f_lamp(True))}
{oef_fig('opl_14', 14, 'Tekenen: snelheidsvectoren', 'Een fietser rijdt van links naar rechts. Je ziet telkens drie posities na elkaar, met gelijke tijd ertussen. Teken bij elke positie de snelheidsvector. Neem 1 hokje ≙ 1 m/s: bij de eenparige beweging rijdt de fietser 4 m/s.', f_vsnel(False), [
  ('Stilstand', 'v = 0 m/s: geen pijl'), ('Eenparig', 'drie even lange pijlen naar rechts (4 hokjes)'), ('Versnellen', 'de pijlen worden langer: bv. 2, 4 en 6 hokjes'), ('Vertragen', 'de pijlen worden korter: bv. 6, 4 en 2 hokjes')],
  'De lengte van de pijl toont de grootte van de snelheid; de zin toont waar de fietser naartoe rijdt.', f_vsnel(True))}
{oef('opl_15', 15, 'Traagheid uitleggen', 'Leg telkens uit met het begrip traagheid.<ol class="deelvragen" type="a"><li>Waarom draag je een gordel in de auto?</li><li>Waarom kan je een tafelkleed snel wegtrekken zonder dat de borden vallen?</li><li>Waarom is een volle winkelkar moeilijker te stoppen dan een lege?</li></ol>', [
  ('a', 'Remt de auto plots, dan wil je lichaam even snel verder bewegen. De gordel houdt je tegen.'), ('b', 'De borden willen blijven stilstaan. Trek je snel, dan hebben ze geen tijd om mee te bewegen.'), ('c', 'De volle kar heeft een grotere massa, dus een grotere traagheid.')], 'Traagheid: een voorwerp wil blijven doen wat het deed.')}
{oef('opl_16', 16, 'Wat gebeurt er met de snelheid?', 'Bepaal telkens F<sub>r</sub> (grootte en zin). Zeg dan of de snelheid toeneemt, afneemt of gelijk blijft.<ol class="deelvragen" type="a"><li>Een auto rijdt rechtdoor. De motorkracht is 2000 N naar voor, de wrijving 2000 N naar achter.</li><li>Een fietser stopt met trappen. Alleen de wrijving van 30 N naar achter werkt nog.</li><li>Een slee staat stil. Een kind trekt met 40 N naar voor, de wrijving is 15 N.</li><li>Een ruimtesonde vliegt ver in de ruimte met uitgeschakelde motor.</li></ol>', [
  ('a', 'F<sub>r</sub> = 0 → snelheid blijft gelijk (ERB).'), ('b', 'F<sub>r</sub> = 30 N naar achter, tegen de beweging → snelheid neemt af.'), ('c', 'F<sub>r</sub> = 40 N − 15 N = 25 N naar voor → de slee begint te bewegen, de snelheid neemt toe.'), ('d', 'F<sub>r</sub> ≈ 0 → de sonde vliegt even snel rechtdoor.')], 'Vergelijk altijd de zin van F<sub>r</sub> met de zin van de beweging.')}
{oef_fig('opl_16', 16, 'Tekenen: wat doen twee krachten met de snelheid?', 'Op elk blok werken twee krachten (1 hokje ≙ 10 N). De snelheid nu is paars getekend. Teken F<sub>r</sub> onder het blok. Teken daarna de snelheid even later in het stippelblok: langer, korter of even lang? Schrijf erbij: sneller, trager of even snel.', f_rbew_oef(False),
  [('a', 'F<sub>r</sub> = 60 N − 20 N = 40 N naar rechts (4 hokjes). Dezelfde zin als v → v langer → sneller.'), ('b', 'F<sub>r</sub> = 50 N − 30 N = 20 N naar links (2 hokjes). Tegengesteld aan v → v korter, nog naar rechts → trager.'), ('c', 'F<sub>r</sub> = 40 N − 40 N = 0 N: geen pijl → v even lang, naar links → even snel.'), ('d', 'F<sub>r</sub> = 50 N − 20 N = 30 N naar rechts (3 hokjes). Het blok stond stil → het begint naar rechts te bewegen: even later een v-pijl naar rechts.')],
  'Eerst F<sub>r</sub>, dan de zin van F<sub>r</sub> vergelijken met de zin van v.', f_rbew_oef(True))}
{oef('opl_16', 16, 'Het beweegt al: wat nu?', 'Bereken telkens de resulterende kracht (grootte en zin). Wordt het voorwerp sneller, trager of blijft het even snel?<ol class="deelvragen" type="a"><li>Een bus rijdt 50 km/h. De motorkracht is 3000 N vooruit, de wrijving 3000 N achteruit.</li><li>Een schaatser glijdt naar rechts en duwt niet meer. De wrijving is 8 N naar links.</li><li>Een kar rolt naar links. Een kind duwt met 40 N naar links. De wrijving is 15 N naar rechts.</li><li>Een bal rolt naar rechts. De wind duwt met 2 N naar links, de wrijving is 1 N naar links.</li><li>Amir zegt over d): "De resulterende kracht wijst naar links, dus de bal rolt nu naar links." Klopt dat? Leg uit.</li></ol>',
  [('a', 'F<sub>r</sub> = 3000 N − 3000 N = 0 N → even snel: de bus blijft 50 km/h rijden'), ('b', 'F<sub>r</sub> = 8 N naar links, tegen v in → trager'), ('c', 'F<sub>r</sub> = 40 N − 15 N = 25 N naar links, mee met v → sneller'), ('d', 'F<sub>r</sub> = 2 N + 1 N = 3 N naar links, tegen v in → trager'), ('e', 'Nee. De bal rolt nog naar rechts, maar trager. Pas als hij stilligt, kan F<sub>r</sub> hem naar links doen bewegen.')],
  'Dezelfde zin: sneller · tegengestelde zin: trager · F<sub>r</sub> = 0: even snel.')}
{oef('opl_16', 16, 'Traagheid in vier stappen', 'Leg uit in vier stappen: vóór, wat verandert er, traagheid, gevolg.<ol class="deelvragen" type="a"><li>Je staat in een tram die stilstaat. De tram vertrekt plots. Waarom val je naar achteren?</li><li>Een fietser rijdt 20 km/h en botst tegen een paaltje. Waarom vliegt hij over zijn stuur?</li></ol>', [
  ('a · vóór', 'de tram staat stil en jij ook: jouw snelheid is 0 km/h'), ('a · verandert', 'de tram vertrekt: hij gaat sneller rijden'), ('a · traagheid', 'jij wil blijven stilstaan, met dezelfde snelheid van 0 km/h'), ('a · gevolg', 'de tram trekt onder je voeten weg: je valt naar achteren, ten opzichte van de tram'),
  ('b · vóór', 'de fiets en de fietser rijden samen 20 km/h'), ('b · verandert', 'de fiets stopt plots tegen het paaltje'), ('b · traagheid', 'de fietser wil met 20 km/h verder bewegen'), ('b · gevolg', 'hij beweegt verder naar voren en vliegt over zijn stuur')],
  'Traagheid is geen kracht: je wil gewoon je snelheid behouden.')}
{oef('opl_17', 17, 'Juist of fout?', 'Juist of fout? Verbeter de foute uitspraken.<ol class="deelvragen" type="a"><li>Een voorwerp dat beweegt, heeft altijd een kracht nodig om te blijven bewegen.</li><li>Als F<sub>r</sub> = 0, dan staat het voorwerp zeker stil.</li><li>Een bal die je weggooit, krijgt een kracht mee van je hand.</li><li>Hoe groter de massa, hoe groter de traagheid.</li></ol>', [
  ('a', 'Fout: om te blijven bewegen is geen kracht nodig. Een kracht is nodig om de snelheid te veranderen.'), ('b', 'Fout: het voorwerp staat stil óf beweegt even snel rechtdoor.'), ('c', 'Fout: de kracht van je hand bestaat alleen zolang je de bal raakt.'), ('d', 'Juist.')], 'Alleen d is juist.')}
{tool('krachten-beweging.html#s7', 'Extra oefenen in de tool')}'''

import re as _re3
_n3 = [0]
def _nr3(m):
    _n3[0] += 1; return f'<div class="oef" data-vrij="opl_{_n3[0]}">' + m.group(1) + f'<span class="nr">{_n3[0]}</span>'
oefs = _re3.sub(r'<div class="oef" data-vrij="opl_\w+">(\s*<div class="titel">)<span class="nr">\d+</span>', _nr3, oefs)
samenv = kader('Samenvatting', '''<p>Een <b>kracht</b> veroorzaakt een vormverandering (<b>statisch effect</b>) of een verandering in bewegingstoestand (<b>dynamisch effect</b>).</p>
<p>Een kracht is een <b>vector</b>: aangrijpingspunt, richting, zin en grootte (N). Lengte op de tekening = grootte : schaalwaarde.</p>
<p><b>Samenstellen</b>: zelfde zin → F<sub>r</sub> = F₁ + F₂; tegengestelde zin → F<sub>r</sub> = F₁ − F₂, zin van de grootste (even groot: evenwicht); verschillende richting → parallellogrammethode (loodrecht: Pythagoras).</p>
<p><b>Ontbinden</b>: één kracht vervangen door twee componenten; de kracht is de diagonaal van het parallellogram.</p>
<p><b>Traagheid</b>: een voorwerp wil zijn snelheid behouden. Meer massa → meer traagheid.</p>
<p><b>Traagheidswet</b>: F<sub>r</sub> = 0 → rust of ERB. F<sub>r</sub> mee met v → sneller; tegen v → trager; loodrecht → bocht.</p>''')

delen = [('Effect van een kracht', d1), ('Een kracht is een vector', d2), ('Krachten samenstellen', d3), ('Krachten ontbinden', d4), ('Traagheid', k_traag), ('Resulterende kracht en beweging', k_beweg)]
blokken = [blok('lesdoelen', '', 'Lesdoelen', lesdoelen), blok('voorkennis', '', 'Voorkennis', voorkennis)]
blokken += [blok(f'deel{i}', i, kop, inh, f'deel{i}') for i, (kop, inh) in enumerate(delen, start=1)]
blokken += [blok('oefeningen', '', 'Oefeningen op papier', oefs, 'oefeningen'), blok('samenvatting', '', 'Samenvatting', samenv, 'samenvatting')]
vrij = [(f'deel{i}', i == 1, kop) for i, (kop, _) in enumerate(delen, start=1)]
vrij += [(f'denk_{i}', False, f'redenering denkvraag {i}') for i in range(1, 9)]
vrij += [('oefeningen', False, 'de oefeningen zelf (opgaven)')] + [(f'opl_{i}', False, f'oplossing oefening {i}') for i in range(1, 15)] + [('samenvatting', False, 'samenvatting')]
bouw('cursus-krachten-beweging.html', 'Fysica 3de jaar · Thema 2 Krachten · Hoofdstuk 2', 'Krachten',
     'Werk dit hoofdstuk samen met de tools <a href="krachten-beweging.html">Krachten en beweging</a> en <a href="krachten-construeren.html">Krachten samenstellen en ontbinden</a>. Oefeningen maak je op papier.',
     blokken, vrij, [])
print('ok')
