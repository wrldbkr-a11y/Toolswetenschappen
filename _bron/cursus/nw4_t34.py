# Cursus fysica 4NW · Thema 2 H3 (behoud van energie en rendement), Thema 3 Warmte en gassen (H1-H3), Thema 4 Elektriciteit (H1-H4).
# Wordt uitgevoerd aan het einde van nw4_nieuw.py (zelfde naamruimte: pagina, svg, t, pijl, punt, label, rooster, HK, oef_fig, oef_opl, hernummer, keten, OEF_INTRO ...).
import math, re, sys as _sys
_sys.path.insert(0, '/home/claude/toolswetenschappen/_bron/kijk')
from draden import fix as _draden
_svg_oud = svg
svg = lambda *a, **k: _draden(_svg_oud(*a, **k))   # draden sluiten aan op de onderdelen
def ttabel(kop, rijen):
    h = '<table class="vb grid"><tr>' + ''.join(f'<td><b>{k}</b></td>' for k in kop) + '</tr>'
    return h + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rijen) + '</table>'
def D4(idee, vb, test, wb, letop=None, **kw): return dict(idee=idee, vb=vb, test=test, wb=wb, letop=letop, **kw)
LDh = lambda doelen: '<p>Na dit hoofdstuk kan je:</p><ul class="doelen">' + ''.join(f'<li>{d}</li>' for d in doelen) + '</ul>'
VKh = lambda *p: '<p>Dit moet je al kennen. Twijfel je? Herhaal het dan eerst.</p><ul>' + ''.join(f'<li>{x}</li>' for x in p) + '</ul>'
SAMh = lambda s: kader('Samenvatting', s)
def OEFh(lijst, toolref): return OEF_INTRO + hernummer(''.join(lijst)) + tool(*toolref)
INTRO = lambda href, naam: f'Werk dit hoofdstuk samen met de tool <a href="{href}">{naam}</a>. Oefeningen maak je op papier.' + INTRO_EXTRA
T2e, T3e, T4e = ('Fysica 4de jaar · Thema 2 Energie en vermogen · Hoofdstuk ', 'Fysica 4de jaar · Thema 3 Warmte en gassen · Hoofdstuk ', 'Fysica 4de jaar · Thema 4 Elektriciteit · Hoofdstuk ')
BL, RD, GR, GRIJS = '#2563eb', '#dc2626', '#059669', '#64748b'
def lijnx(x1, y1, x2, y2, k=INK, b=2, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{k}" stroke-width="{b}"{d}/>'
def golfjes(x, y, k=RD, n=3):
    """warmte: drie kleine horizontale golflijntjes"""
    return ''.join(f'<path d="M{x},{y + i*8} q5,-5 10,0 t10,0 t10,0" fill="none" stroke="{k}" stroke-width="2" stroke-linecap="round"/>' for i in range(n))

# ------------------------------------------------------------------ figuren
def tq_graf(reeksen, xmax, ymin, ymax, xt, yt, xlab='Q (kJ)', ylab='T (°C)', w=600, h=300):
    """T(Q)-grafiek met raster; reeksen: [(kleur, [(Q, T), ...], naam)]"""
    x0, y0, bw, bh = 64, 250, 480, 215
    X = lambda q: x0 + q / xmax * bw; Y = lambda T: y0 - (T - ymin) / (ymax - ymin) * bh
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    for v in xt: o += f'<line x1="{X(v):.1f}" y1="{y0}" x2="{X(v):.1f}" y2="{y0-bh}" stroke="#e2e8f0"/>' + t(X(v), y0 + 18, str(v).replace('.', ','), INK, 'middle', 12, 600)
    for v in yt: o += f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x0+bw}" y2="{Y(v):.1f}" stroke="#e2e8f0"/>' + t(x0 - 8, Y(v) + 4, str(v), INK, 'end', 12, 600)
    o += f'<line x1="{x0}" y1="{y0}" x2="{x0+bw+10}" y2="{y0}" stroke="{INK}" stroke-width="1.6"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-bh-10}" stroke="{INK}" stroke-width="1.6"/>'
    o += t(x0 + bw + 8, y0 + 38, xlab, INK, 'end', 13) + t(x0 + 6, y0 - bh - 14, ylab, INK, 'start', 13)
    for kl, pts, naam in reeksen:
        o += f'<polyline fill="none" stroke="{kl}" stroke-width="3" points="' + ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in pts) + '"/>'
        a, b = pts[-1]; o += t(X(a) + 8, Y(b) + 5, naam, kl, 'start', 15)
    return svg(o, w, h)

def wip(links, rechts, kop_l='toestand 1', kop_r='toestand 2', w=600, h=230):
    """energiebalans als wip: links de energievormen in toestand 1, rechts in toestand 2; evenwicht = E1 = E2"""
    KL = {'pot,g': ('#dbeafe', '#1e40af', '(hoogte)'), 'kin': ('#fef3c7', '#92400e', '(snelheid)'), 'therm': ('#fee2e2', '#991b1b', '(wrijving)'), 'pot,el': ('#dcfce7', '#166534', '(veer)')}
    yb = 150
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    o += f'<path d="M300,{yb+6} l-26,46 l52,0z" fill="#cbd5e1" stroke="{INK}" stroke-width="2"/>'
    o += f'<rect x="40" y="{yb-4}" width="520" height="10" rx="4" fill="#a16207"/>'
    for x0, lijst in ((60, links), (340, rechts)):
        for i, e in enumerate(lijst):
            f, k, uitleg = KL[e]; y = yb - 6 - 34 * (i + 1)
            o += f'<rect x="{x0}" y="{y}" width="200" height="30" rx="6" fill="{f}" stroke="{k}" stroke-width="1.5"/>'
            o += t(x0 + 100, y + 20, f'E<tspan baseline-shift="sub" font-size="10">{e}</tspan> {uitleg}', k, 'middle', 13)
    o += t(160, yb + 34, kop_l, INK, 'middle', 13, 600) + t(440, yb + 34, kop_r, INK, 'middle', 13, 600)
    o += t(300, h - 6, 'de wip blijft in evenwicht: E₁ = E₂', GRIJS, 'middle', 12, 600)
    return svg(o, w, h)

def f_helling_c(opl=False, w=600, h=260):
    """oefening: van A (1,25 m) naar C (0,45 m) op de helling"""
    o = rooster(w, h) + '<path d="M40 60 Q200 60 300 200 L560 200 L560 240 L40 240 Z" fill="#e7e5e4" stroke="#57534e" stroke-width="2"/>'
    o += '<circle cx="62" cy="46" r="14" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>' + t(62, 22, 'A', INK, size=14)
    o += '<circle cx="270" cy="139" r="14" fill="#fcd34d" stroke="#92400e" stroke-width="2" stroke-dasharray="4 3"/>' + t(292, 128, 'C', INK, 'start', 14)
    o += lijnx(20, 60, 20, 200, GRIJS, 1.5) + t(28, 135, 'h = 1,25 m', GRIJS, 'start', 13, 600)
    o += lijnx(286, 150, 330, 150, GRIJS, 1.2, '4 3') + lijnx(330, 150, 330, 200, GRIJS, 1.5) + t(338, 182, '0,45 m', GRIJS, 'start', 13, 600)
    if opl:
        o += t(62, 92, 'E<tspan baseline-shift="sub" font-size="10">pot,g</tspan> = 4,9 J', RD, 'start', 13)
        o += t(400, 110, 'E<tspan baseline-shift="sub" font-size="10">pot,g</tspan> = 1,8 J', RD, 'start', 13) + t(400, 130, 'E<tspan baseline-shift="sub" font-size="10">kin</tspan> = 3,1 J', BL, 'start', 13)
    return svg(o, w, h)
def f_helling(opl=False, w=600, h=260, spiegel=False, hoogte='1,8 m', E='8,8 J'):
    if spiegel:   # helling rechts, de bal rolt naar links (oefening: bewust anders dan de theorie)
        o = rooster(w, h) + f'<g transform="translate({w},0) scale(-1,1)"><path d="M40 60 Q200 60 300 200 L560 200 L560 240 L40 240 Z" fill="#e7e5e4" stroke="#57534e" stroke-width="2"/>'
        o += '<circle cx="62" cy="46" r="14" fill="#f59e0b" stroke="#92400e" stroke-width="2"/><circle cx="430" cy="186" r="14" fill="#fcd34d" stroke="#92400e" stroke-width="2" stroke-dasharray="4 3"/></g>'
        o += t(w - 62, 22, 'A', INK, size=14) + t(w - 430, 162, 'B', INK, size=14) + lijnx(w - 20, 60, w - 20, 200, GRIJS, 1.5) + t(w - 90, 28, f'h = {hoogte}', GRIJS, 'end', 13, 600)
        if opl:
            o += t(w - 62, 92, f'E<tspan baseline-shift="sub" font-size="10">pot,g</tspan> = {E}', RD, 'end', 13) + t(w - 430, 228, f'E<tspan baseline-shift="sub" font-size="10">kin</tspan> = {E}', BL, 'middle', 13)
        return svg(o, w, h)
    o = rooster(w, h) + '<path d="M40 60 Q200 60 300 200 L560 200 L560 240 L40 240 Z" fill="#e7e5e4" stroke="#57534e" stroke-width="2"/>'
    o += '<circle cx="62" cy="46" r="14" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>' + t(62, 22, 'A', INK, size=14)
    o += '<circle cx="430" cy="186" r="14" fill="#fcd34d" stroke="#92400e" stroke-width="2" stroke-dasharray="4 3"/>' + t(430, 162, 'B', INK, size=14)
    o += lijnx(20, 60, 20, 200, GRIJS, 1.5) + t(28, 135, 'h = 1,8 m', GRIJS, 'start', 13, 600)
    if opl:
        o += t(62, 92, 'E<tspan baseline-shift="sub" font-size="10">pot,g</tspan> = 8,8 J', RD, 'start', 13) + t(430, 228, 'E<tspan baseline-shift="sub" font-size="10">kin</tspan> = 8,8 J', BL, 'middle', 13)
    return svg(o, w, h)
def sankey(totaal, nuttig, lab_in, lab_nut, lab_af, w=600, h=230, leeg=False):
    """energiestroomdiagram: breedte van de pijl ∝ energie"""
    sch = 120 / totaal; bt, bn = totaal * sch, nuttig * sch; bd = bt - bn
    y0 = 40
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    o += f'<path d="M30 {y0} H300 V{y0 + bt} H30 Z" fill="#fde68a" stroke="#92400e" stroke-width="1.5"/>'
    o += f'<path d="M300 {y0} H500 L540 {y0 + bn/2} L500 {y0 + bn} H300 Z" fill="#bfdbfe" stroke="#1e40af" stroke-width="1.5"/>'
    o += f'<path d="M300 {y0 + bn} Q{340 + bd/2} {y0 + bn} {340 + bd/2} {y0 + bt + 30} L{340 + bd/2 + 10} {y0 + bt + 30} L{340 + bd/4} {y0 + bt + 55} L{340 - 10} {y0 + bt + 30} L340 {y0 + bt + 30} Q340 {y0 + bt} 300 {y0 + bt} Z" fill="#fecaca" stroke="#991b1b" stroke-width="1.5"/>'
    if not leeg:
        o += t(165, y0 + bt / 2 + 5, lab_in, INK, size=13) + t(420, (y0 + bn / 2 + 5) if bn > 18 else y0 - 8, lab_nut, INK, size=13) + t(345 + bd, y0 + bt + 50, lab_af, INK, 'start', 13)
    return svg(o, w, h)
def f_pan(opl=False, w=600, h=280):
    o = rooster(w, h) + '<path d="M160 70 V220 H440 V70" fill="#dbeafe" stroke="#334155" stroke-width="3"/>' + t(300, 60, 'water', INK, size=13)
    o += '<rect x="230" y="226" width="140" height="14" rx="4" fill="#475569"/>' + t(300, 268, 'kookplaat', INK, size=13) + golfjes(285, 244)
    if opl:
        o += pijl(300, 205, 300, 100, RD) + pijl(300, 100, 190, 100, RD) + pijl(190, 100, 190, 205, BL) + pijl(190, 205, 290, 205, BL)
        o += pijl(310, 100, 410, 100, RD) + pijl(410, 100, 410, 205, BL) + pijl(410, 205, 310, 205, BL)
        o += t(300, 140, 'warm', RD, size=12) + t(190, 150, 'koud', BL, 'end', 12)
    return svg(o, w, h)
def f_kamer(opl=False, w=600, h=280):
    """klaslokaal: radiator links onder, koud raam rechts"""
    o = rooster(w, h) + '<rect x="60" y="30" width="480" height="220" fill="#f8fafc" stroke="#334155" stroke-width="3"/>'
    o += '<rect x="70" y="190" width="40" height="50" rx="3" fill="#fca5a5" stroke="#991b1b" stroke-width="2"/>' + ''.join(f'<line x1="{x}" y1="194" x2="{x}" y2="236" stroke="#991b1b" stroke-width="1.5"/>' for x in (80, 90, 100)) + t(90, 268, 'radiator', INK, size=12)
    o += '<rect x="534" y="70" width="12" height="110" fill="#bae6fd" stroke="#0369a1" stroke-width="2"/>' + t(560, 60, 'koud raam', INK, 'end', 12)
    if opl:
        o += pijl(90, 180, 90, 60, RD) + pijl(100, 50, 500, 50, RD) + pijl(515, 60, 515, 220, BL) + pijl(505, 232, 125, 232, BL)
        o += t(300, 42, 'warme lucht stijgt en stroomt naar het raam', RD, 'middle', 12) + t(300, 222, 'koude lucht daalt en stroomt terug naar de radiator', BL, 'middle', 12)
    return svg(o, w, h)
def f_tq(labels=True, w=620, h=320, afkoelen=False):
    """opwarmen van ijs tot stoom (niet op schaal); afkoelen: van stoom tot ijs"""
    x0, y0 = 60, 270
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + pijl(x0, y0, x0, 20, INK, 3) + pijl(x0, y0, 600, y0, INK, 3)
    o += t(48, 30, 'T (°C)', INK, 'end', 13) + t(590, 298, 'afgestane warmte Q (J)' if afkoelen else 'Q (J)', INK, 'end', 13)
    P = [(x0, 50), (110, 90), (350, 90), (410, 210), (540, 210), (590, 250)] if afkoelen else [(x0, 250), (110, 210), (240, 210), (300, 90), (540, 90), (590, 50)]
    o += '<polyline points="' + ' '.join(f'{a},{b}' for a, b in P) + f'" fill="none" stroke="{RD}" stroke-width="3"/>'
    for y, s in [(250, '−20'), (210, '0'), (90, '100')]:
        o += lijnx(x0 - 5, y, x0, y, INK, 2) + t(x0 - 9, y + 5, s, INK, 'end', 12) + lijnx(x0, y, 600, y, '#cbd5e1', 1, '4 4')
    if labels:
        for (a, b), (c, d), s in zip(P, P[1:], ['ijs', 'smelten', 'water', 'verdampen', 'stoom']):
            o += t((a + c) / 2, (b + d) / 2 - 10, s, INK, 'middle', 12)
    else:
        for (a, b), (c, d), s in zip(P, P[1:], 'ABCDE'):
            o += t((a + c) / 2, (b + d) / 2 - 10, s, BL, 'middle', 14)
    return svg(o, w, h)
def f_fasen(namen=True, w=600, h=300, pos=None):
    pos = pos or {'vast': (110, 240), 'vloeibaar': (490, 240), 'gas': (300, 50)}
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    for k, (x, y) in pos.items():
        o += f'<rect x="{x - 60}" y="{y - 22}" width="120" height="44" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>' + t(x, y + 6, k, INK, size=15)
    PJ = [('vast', 'vloeibaar', 'smelten', RD, 0), ('vloeibaar', 'vast', 'stollen', BL, 1), ('vloeibaar', 'gas', 'verdampen', RD, 0), ('gas', 'vloeibaar', 'condenseren', BL, 1),
          ('vast', 'gas', 'sublimeren', RD, 0), ('gas', 'vast', 'desublimeren', BL, 1)]
    for a, b, n, k, terug in PJ:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        p_, q_ = sorted([a, b]); (px, py), (qx, qy) = pos[p_], pos[q_]; cl = math.hypot(qx - px, qy - py)
        nx, ny = -(qy - py) / cl, (qx - px) / cl          # vaste normaal per paar
        s = 16 if a == p_ else -16
        ax, ay, bx, by = x1 + ux * 70 + nx * s, y1 + uy * 40 + ny * s, x2 - ux * 70 + nx * s, y2 - uy * 40 + ny * s
        o += pijl(ax, ay, bx, by, k, 4)
        mx, my = (ax + bx) / 2 + nx * s * 1.9, (ay + by) / 2 + ny * s * 1.9
        o += t(mx, my + 4, n if namen else '…………', k, 'middle', 12)
    return svg(o, w, h)
def f_keten(opl=False, w=640, h=200):
    """een ijsblok smelt, het water verdampt, de damp wordt ijs op een koude ruit"""
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    vakken = [('ijsblok', 'vast'), ('water', 'vloeibaar'), ('waterdamp', 'gas'), ('ijs op de ruit', 'vast')]
    for i, (n, toest) in enumerate(vakken):
        x = 20 + i * 160
        o += f'<rect x="{x}" y="50" width="120" height="50" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>' + t(x + 60, 80, n, INK, size=14) + t(x + 60, 118, toest, GRIJS, 'middle', 12)
        if i < 3:
            o += pijl(x + 124, 75, x + 156, 75, INK, 3)
            if opl:
                naam, opn = [('smelten', True), ('verdampen', True), ('desublimeren', False)][i]
                o += t(x + 140, 38, naam, RD if opn else BL, 'middle', 12) + t(x + 140, 150, 'neemt op' if opn else 'staat af', RD if opn else BL, 'middle', 12)
            else:
                o += t(x + 140, 38, '…………', GRIJS, 'middle', 12) + t(x + 140, 150, '…………', GRIJS, 'middle', 12)
    return svg(o, w, h)
def f_zuiger(opl=False, w=600, h=260):
    # de zuiger zit IN de buis (de buis loopt verder dan de zuiger), anders kan hij niet inschuiven
    o = rooster(w, h) + '<rect x="80" y="60" width="280" height="140" fill="#e0f2fe"/><path d="M470,60 H80 V200 H470" fill="none" stroke="#334155" stroke-width="3"/><rect x="360" y="62" width="18" height="136" fill="#94a3b8" stroke="#334155" stroke-width="2"/><rect x="378" y="122" width="150" height="16" fill="#94a3b8" stroke="#334155" stroke-width="2"/>'
    import random
    r = random.Random(3)
    for _ in range(18): o += f'<circle cx="{r.uniform(95, 350):.0f}" cy="{r.uniform(75, 185):.0f}" r="5" fill="{BL}"/>'
    o += punt(360, 80, INK, 4) + t(230, 230, 'gas', INK, size=13)
    if opl: o += pijl(360, 80, 360 + 6 * HK, 80, RD) + label(360 + 6 * HK + 6, 72, 'F', 'gas', RD)
    return svg(o, w, h)
def f_grafiek(soort, w=320, h=230):
    x0, y0 = 50, 190
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + pijl(x0, y0, x0, 15, INK, 3) + pijl(x0, y0, w - 15, y0, INK, 3)
    if soort == 'pV':
        o += '<path d="M' + ' L'.join(f'{x0 + v*230:.0f},{y0 - 170*0.12/v:.0f}' for v in [i / 100 for i in range(12, 101, 2)]) + f'" fill="none" stroke="{RD}" stroke-width="3"/>'
        o += t(x0 - 8, 25, 'p', INK, 'end', 14) + t(w - 15, y0 + 22, 'V', INK, 'end', 14) + t(180, 60, 'T constant', GRIJS, 'start', 12, 500)
    elif soort == 'pT':
        o += lijnx(x0, y0, w - 40, 40, RD, 3) + t(x0 - 8, 25, 'p', INK, 'end', 14) + t(w - 15, y0 + 22, 'T (K)', INK, 'end', 14) + t(x0, y0 + 18, '0', INK, 'middle', 12) + t(150, 60, 'V constant', GRIJS, 'start', 12, 500)
    elif soort == 'VT':
        o += lijnx(x0, y0, w - 40, 40, RD, 3) + t(x0 - 8, 25, 'V', INK, 'end', 14) + t(w - 15, y0 + 22, 'T (K)', INK, 'end', 14) + t(x0, y0 + 18, '0', INK, 'middle', 12) + t(150, 60, 'p constant', GRIJS, 'start', 12, 500)
    elif soort == 'IU':
        for R_, k in [(2, RD), (1, BL)]:
            o += lijnx(x0, y0, x0 + 160 * R_ / 2 + 80, y0 - (160 * R_ / 2 + 80) / R_ * 0.6 * 1.2, k, 3)
        o += t(x0 - 8, 25, 'I (A)', INK, 'end', 13) + t(w - 15, y0 + 22, 'U (V)', INK, 'end', 13) + t(150, 70, 'A', BL, 'start', 13) + t(260, 120, 'B', RD, 'start', 13)
    elif soort == 'UI':
        for R_, k in [(2, RD), (1, BL)]:
            o += lijnx(x0, y0, x0 + 160 / R_ + 80, y0 - (160 / R_ + 80) * R_ * 0.6, k, 3)
        o += t(x0 - 8, 25, 'U (V)', INK, 'end', 13) + t(w - 15, y0 + 22, 'I (A)', INK, 'end', 13) + t(150, 52, 'R groot', RD, 'start', 12) + t(225, 115, 'R klein', BL, 'start', 12)
    return svg(o, w, h)
def grafieken2(*svgs):
    return '<figure class="figuur"><div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center">' + ''.join(f'<div style="flex:1;min-width:260px;max-width:420px">{x}</div>' for x in svgs) + '</div><figcaption>Links: p(V) bij twee temperaturen. Rechts: p(T) bij twee volumes.</figcaption></figure>'
def grafieken(*soorten):
    return '<div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center">' + ''.join(f'<div style="flex:1;min-width:220px;max-width:320px">{re.sub(r"<svg ", "<svg style=\"width:100%;height:auto\" ", f_grafiek(s), count=1)}</div>' for s in soorten) + '</div>'

# schakelschema's: bron, weerstand, lamp, meter
def bron(x, y):   # verticaal, + boven
    return lijnx(x - 16, y - 5, x + 16, y - 5, INK, 2.5) + lijnx(x - 8, y + 5, x + 8, y + 5, INK, 5) + t(x + 24, y - 2, '+', INK, 'start', 14) + t(x + 24, y + 16, '−', INK, 'start', 14)
def weerst(x, y, naam='', hor=True):
    r = f'<rect x="{x - 22}" y="{y - 9}" width="44" height="18" fill="#fff" stroke="{INK}" stroke-width="2"/>' if hor else f'<rect x="{x - 9}" y="{y - 22}" width="18" height="44" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    return r + (t(x, y - 16, naam, INK, 'middle', 13) if hor and naam else (t(x + 16, y + 5, naam, INK, 'start', 13) if naam else ''))
def meter(x, y, s):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="#fff" stroke="{INK}" stroke-width="2"/>' + t(x, y + 5, s, INK, 'middle', 14)
def kring_serie(meters=False, vx=230, w=560, h=240, lamp=False):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + lijnx(80, 40, 480, 40) + lijnx(480, 40, 480, 200) + lijnx(480, 200, 80, 200) + lijnx(80, 200, 80, 40)
    o += f'<rect x="70" y="105" width="20" height="30" fill="#fff"/>' + bron(80, 120) + f'<rect x="200" y="30" width="60" height="20" fill="#fff"/>' + weerst(230, 40, 'R₁')
    o += (f'<rect x="340" y="24" width="40" height="32" fill="#fff"/>' + lampje(360, 40, 'L')) if lamp else (f'<rect x="330" y="30" width="60" height="20" fill="#fff"/>' + weerst(360, 40, 'R₂'))
    if meters:
        o += f'<rect x="460" y="105" width="40" height="30" fill="#fff"/>' + meter(480, 120, 'A')
        o += lijnx(vx - 30, 40, vx - 30, 100, INK) + lijnx(vx + 30, 40, vx + 30, 100, INK) + lijnx(vx - 30, 100, vx - 15, 100) + lijnx(vx + 15, 100, vx + 30, 100) + meter(vx, 100, 'V')
    return svg(o, w, h)
def lampje(x, y, naam=''):
    r = 14
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    o += lijnx(x - 10, y - 10, x + 10, y + 10, INK, 2) + lijnx(x - 10, y + 10, x + 10, y - 10, INK, 2)
    return o + (t(x, y - 20, naam, INK, 'middle', 14) if naam else '')
def kring_gemengd(namen=('R₁', 'R₂', 'R₃'), lampen=False, schakelaar=None, w=560, h=250):
    """element 1 in serie met (2 parallel 3); schakelaar: None, 'open' of 'dicht' in de tak van element 3"""
    el = (lambda x, y, n: f'<rect x="{x-18}" y="{y-16}" width="36" height="32" fill="#fff"/>' + lampje(x, y, n)) if lampen else \
         (lambda x, y, n: f'<rect x="{x-26}" y="{y-12}" width="52" height="24" fill="#fff"/>' + weerst(x, y, n))
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    o += lijnx(80, 40, 310, 40) + lijnx(310, 40, 310, 130) + lijnx(310, 40, 470, 40) + lijnx(310, 130, 470, 130) + lijnx(470, 40, 470, 210) + lijnx(470, 210, 80, 210) + lijnx(80, 210, 80, 40)
    o += f'<rect x="70" y="110" width="20" height="30" fill="#fff"/>' + bron(80, 125)
    o += el(190, 40, namen[0]) + el(390, 40, namen[1]) + el(360, 130, namen[2])
    if schakelaar:
        o += f'<rect x="405" y="120" width="40" height="20" fill="#fff"/>' + f'<circle cx="410" cy="130" r="3" fill="{INK}"/><circle cx="440" cy="130" r="3" fill="{INK}"/>'
        o += lijnx(410, 130, 438, 116 if schakelaar == 'open' else 130, INK, 2.5) + t(425, 156, 'S', INK, 'middle', 13)
    for x, y in ((310, 40), (470, 40), (310, 130), (470, 130)):
        o += f'<circle cx="{x}" cy="{y}" r="3.5" fill="{INK}"/>' if (x, y) in ((310, 40), (470, 40)) else ''
    return svg(o, w, h)
def kring_vrij(soort, w=560, h=260):
    """oplossingsschema's voor de tekenoefeningen, bewust anders dan de theorie"""
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    if soort == 'serie':   # batterij, lamp, weerstand, schakelaar, ampèremeter in serie
        o += lijnx(80, 40, 480, 40) + lijnx(480, 40, 480, 210) + lijnx(480, 210, 80, 210) + lijnx(80, 210, 80, 40)
        o += f'<rect x="70" y="110" width="20" height="30" fill="#fff"/>' + bron(80, 125)
        o += f'<rect x="170" y="24" width="40" height="32" fill="#fff"/>' + lampje(190, 40, 'L') + f'<rect x="300" y="30" width="60" height="20" fill="#fff"/>' + weerst(330, 40, 'R')
        o += f'<rect x="460" y="110" width="40" height="30" fill="#fff"/>' + meter(480, 125, 'A')
        o += f'<rect x="250" y="200" width="60" height="20" fill="#fff"/><circle cx="260" cy="210" r="3" fill="{INK}"/><circle cx="300" cy="210" r="3" fill="{INK}"/>' + lijnx(260, 210, 296, 194, INK, 2.5) + t(280, 236, 'S', INK, 'middle', 13)
        o += pijl(120, 40, 150, 40, RD, 2) + t(135, 30, 'I', RD, 'middle', 13)
    else:                 # drie weerstanden parallel, A in de hoofdleiding, V over R₃
        o += lijnx(80, 40, 470, 40) + lijnx(80, 220, 470, 220) + lijnx(80, 40, 80, 220)
        o += f'<rect x="70" y="115" width="20" height="30" fill="#fff"/>' + bron(80, 130) + f'<rect x="125" y="25" width="40" height="30" fill="#fff"/>' + meter(145, 40, 'A')
        for x, n in [(230, 'R₁'), (330, 'R₂'), (430, 'R₃')]:
            o += lijnx(x, 40, x, 220) + f'<rect x="{x - 12}" y="105" width="24" height="50" fill="#fff"/>' + weerst(x, 130, n, hor=False)
        o += lijnx(430, 80, 510, 80) + lijnx(510, 80, 510, 115) + lijnx(510, 145, 510, 180) + lijnx(510, 180, 430, 180) + meter(510, 130, 'V')
        for x, y in ((430, 80), (430, 180)): o += f'<circle cx="{x}" cy="{y}" r="3.5" fill="{INK}"/>'
    return svg(o, w, h)
def kring_gemengd2(namen=('R₁', 'R₂', 'R₃'), w=560, h=250):
    """(R₂ // R₃) eerst, daarna R₁ in serie: gespiegelde opbouw van kring_gemengd"""
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    o += lijnx(80, 40, 150, 40) + lijnx(150, 40, 150, 130) + lijnx(150, 40, 310, 40) + lijnx(150, 130, 310, 130) + lijnx(310, 40, 310, 130) + lijnx(310, 40, 470, 40) + lijnx(470, 40, 470, 210) + lijnx(470, 210, 80, 210) + lijnx(80, 210, 80, 40)
    o += f'<rect x="70" y="110" width="20" height="30" fill="#fff"/>' + bron(80, 125)
    for x, y, n in ((230, 40, namen[1]), (230, 130, namen[2]), (390, 40, namen[0])):
        o += f'<rect x="{x-26}" y="{y-12}" width="52" height="24" fill="#fff"/>' + weerst(x, y, n)
    for x, y in ((150, 40), (310, 40)): o += f'<circle cx="{x}" cy="{y}" r="3.5" fill="{INK}"/>'
    return svg(o, w, h)
def kring_parallel(w=560, h=260):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + lijnx(80, 40, 400, 40) + lijnx(80, 220, 400, 220) + lijnx(80, 40, 80, 220)
    o += f'<rect x="70" y="115" width="20" height="30" fill="#fff"/>' + bron(80, 130)
    for x, n in [(260, 'R₁'), (400, 'R₂')]:
        o += lijnx(x, 40, x, 220) + f'<rect x="{x - 12}" y="105" width="24" height="50" fill="#fff"/>' + weerst(x, 130, n, hor=False)
    return svg(o, w, h)
def f_glas(opl=False, w=600, h=240):
    """glazen staaf en zijden doek: elektronen gaan van het glas naar de zijde"""
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    o += '<rect x="60" y="100" width="300" height="34" rx="17" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>' + t(210, 165, 'glazen staaf', INK, size=13)
    o += '<path d="M420 70 Q470 50 530 80 Q560 140 520 190 Q470 210 430 185 Q400 130 420 70 Z" fill="#f5d0fe" stroke="#86198f" stroke-width="2"/>' + t(480, 225, 'zijden doek', INK, size=13)
    if opl:
        for i in range(8): o += t(90 + i * 34, 123, '+', RD, 'middle', 18)
        for x, y in ((445, 95), (490, 85), (525, 110), (440, 140), (485, 135), (525, 155), (455, 180), (500, 180)): o += t(x, y, '−', BL, 'middle', 20)
    return svg(o, w, h)
def f_ballon(opl=False, w=600, h=260):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    o += '<path d="M60 230 Q60 120 120 100 L240 100 Q300 120 300 230 Z" fill="#fde68a" stroke="#92400e" stroke-width="2"/>' + t(180, 250, 'trui', INK, size=13)
    o += '<ellipse cx="440" cy="120" rx="70" ry="86" fill="#fecaca" stroke="#991b1b" stroke-width="2"/><path d="M440 206 L432 220 H448 Z" fill="#991b1b"/>' + t(440, 245, 'ballon', INK, size=13)
    if opl:
        for i, (x, y) in enumerate([(110, 140), (170, 130), (230, 140), (100, 190), (160, 185), (220, 190), (275, 185), (135, 220), (195, 222), (255, 220)]):
            o += t(x, y, '+', RD, 'middle', 18) if i < 6 else t(x, y, '+', RD, 'middle', 18)
        for ang in range(0, 360, 36):
            a = math.radians(ang); o += t(440 + 52 * math.cos(a), 125 + 64 * math.sin(a), '−', BL, 'middle', 20)
    return svg(o, w, h)

# ================================================================== T2 H3 BEHOUD VAN ENERGIE EN RENDEMENT
eb_doelen = ['kwalitatief de <b>energiebalans</b> opstellen bij een omzetting van energievormen;', 'het <b>behoud van energie</b> in een geïsoleerd systeem omschrijven;',
             'een onbekende grootheid berekenen met het <b>behoud van energie</b>;', '<b>energiedissipatie</b> omschrijven als het verlies aan nuttige energie en berekenen;',
             'het <b>rendement</b> omschrijven, de formule gebruiken en omvormen.']
eb_vk = VKh('Vormen van energie en <b>energieomzettingen</b> (hoofdstuk 1).', 'Open, gesloten en <b>geïsoleerd systeem</b> (hoofdstuk 1).',
            'E<sub>pot,g</sub> = m · g · h&emsp;&emsp;E<sub>kin</sub> = ½ · m · v² (hoofdstuk 1), met g = 9,81 N/kg.', '<b>Vermogen</b>: P = E / Δt (hoofdstuk 2).', 'Een vierkantswortel berekenen met je rekenmachine.')
eb1 = f'''{kader('Wet van behoud van energie', '<p>Energie gaat nooit verloren en ontstaat nooit uit het niets. Ze wordt alleen <b>omgezet</b> van de ene vorm in de andere. In een <b>geïsoleerd systeem</b> blijft de <b>totale energie constant</b>.</p>')}
{kader('Energiebalans', '<p>toegevoerde energie = nuttige energie + niet-nuttige energie</p><p>De niet-nuttige energie is bijna altijd <b>thermische energie</b>. Ze gaat niet verloren, maar je kan ze moeilijk nog gebruiken.</p>')}
{figuur(keten(['elektrische|energie', 'stralings-|energie'], ['lamp'], '+ thermische energie'), 'Een lamp zet elektrische energie om in licht (nuttig) en warmte (niet nuttig).')}
{tool('energie-vermogen.html#s4', 'Bekijk energieomzettingen en energiebalansen in de tool')}'''
eb2 = f'''<p>Zonder wrijving wordt gravitationele energie volledig kinetische energie, en omgekeerd.</p>
{kader('Rekenen met behoud van energie', '<p>E<sub>begin</sub> = E<sub>eind</sub></p><p>E<sub>pot,g,1</sub> + E<sub>kin,1</sub> = E<sub>pot,g,2</sub> + E<sub>kin,2</sub></p><p>Met wrijving: E<sub>begin</sub> = E<sub>eind</sub> + E<sub>therm</sub></p>')}
{figuur(f_helling(True), 'Een bal rolt zonder wrijving van A naar B. Bovenaan: alleen gravitationele energie. Onderaan: alleen kinetische energie, even groot.')}
{figuur(wip(['pot,g'], ['kin']), 'De energiebalans als een wip. Links staat de energie in toestand 1 (bovenaan), rechts in toestand 2 (onderaan). De wip blijft in evenwicht: de totale energie is links en rechts even groot.')}
{figuur(wip(['pot,g', 'kin'], ['kin', 'therm']), 'Met wrijving: een deel van de energie wordt thermische energie. Die blokjes zet je ook op de wip, aan de kant van toestand 2.')}
{kader('Zo pak je het aan', '<ol><li><b>Schets</b> de situatie. Duid toestand 1 en toestand 2 aan, met de hoogte en de snelheid.</li><li><b>Wip</b>: welke energievormen zijn er in toestand 1, welke in toestand 2? Is er wrijving, zet dan E<sub>therm</sub> bij toestand 2.</li><li><b>Vergelijking</b>: schrijf E<sub>1</sub> = E<sub>2</sub> voluit met de energievormen van de wip. Laat weg wat nul is.</li><li><b>Formules</b> invullen in letters. Staat m in elke term? Schrap m. Vorm om naar de onbekende.</li><li>Pas dan <b>getallen</b> invullen. Controleer de eenheid.</li></ol>')}
<p>Valt een voorwerp vanuit rust van een hoogte h, dan volgt uit m · g · h = ½ · m · v² dat <b>v = √(2 · g · h)</b>. De massa valt weg.</p>
{tool('energie-vermogen.html#s9c', 'Laat de skater rijden in de halfpipe')}
{denk('denk_1', 'Een zware en een lichte bal rollen zonder wrijving van dezelfde hoogte. Welke is onderaan het snelst?', [
  ('Behoud', 'm · g · h = ½ · m · v²'), ('Massa', 'De massa staat links en rechts: ze valt weg. v = √(2 · g · h).')], 'Ze zijn even snel: de snelheid hangt alleen af van de hoogte.')}'''
eb3 = f'''{kader('Energiedissipatie', '<p><b>Energiedissipatie</b> is het verlies aan nuttige energie. Die energie verdwijnt niet, maar wordt omgezet in een vorm die je niet kan gebruiken, meestal thermische energie.</p><p>E<sub>dissipatie</sub> = E<sub>toegevoerd</sub> − E<sub>nuttig</sub></p>')}
{kader('Rendement', '<p>Het <b>rendement</b> η (eta) zegt welk deel van de toegevoerde energie nuttig is.</p><p>η = E<sub>nuttig</sub> / E<sub>toegevoerd</sub> · 100 %&emsp;&emsp;of&emsp;&emsp;η = P<sub>nuttig</sub> / P<sub>toegevoerd</sub> · 100 %</p><p>Omvormen: E<sub>nuttig</sub> = η · E<sub>toegevoerd</sub>&emsp;&emsp;E<sub>toegevoerd</sub> = E<sub>nuttig</sub> / η</p><p>Reken met η als kommagetal: 80 % = 0,80.</p>')}
{figuur(sankey(100, 40, '100 J elektrisch', '40 J licht', '60 J warmte'), 'Energiestroomdiagram van een ledlamp. De breedte van de pijl toont hoeveel energie. Rendement: 40 %.')}
{tool('energie-vermogen.html#s9', 'Vergelijk het rendement van toestellen in de tool')}'''
eb_oef = [
 oef_opl('Tekenen: energiestroomdiagram van een gloeilamp', 'Een oude gloeilamp krijgt 60 J elektrische energie. Ze geeft 3 J licht. Teken het energiestroomdiagram: de breedte van elke pijl past bij de energie. Bereken het rendement.',
   [('Pijlen', 'in: 60 J elektrisch; nuttig: 3 J licht (heel smal); niet nuttig: 57 J warmte (breed)'), ('Rendement', 'η = E<sub>nuttig</sub> / E<sub>toe</sub> · 100 % = 3 J / 60 J · 100 % = 5 %'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 1: 5 %')], 'Een gloeilamp is vooral een kachel: 95 % wordt warmte.',
   sankey(60, 3, '60 J elektrisch', '3 J licht', '57 J warmte')),
 oef_fig('opl_x', 0, 'Tekenen: de bal halverwege de helling', 'Een bal van 0,40 kg vertrekt vanuit rust in A, 1,25 m hoog. Er is geen wrijving. Punt C ligt op de helling, 0,45 m hoog.<ol class="deelvragen" type="a"><li>Welke energie heeft de bal in A? En in C? Let op: in C heeft hij er twee.</li><li>Bereken de snelheid in C.</li></ol>', f_helling_c(False),
   [('a', 'A: alleen E<sub>pot,g</sub> = 0,40 kg · 9,81 N/kg · 1,25 m = 4,9 J · C: E<sub>pot,g</sub> = 0,40 kg · 9,81 N/kg · 0,45 m = 1,8 J én E<sub>kin</sub>'), ('Wip', 'links E<sub>pot,g,A</sub>, rechts E<sub>pot,g,C</sub> + E<sub>kin,C</sub>'), ('Vergelijking', 'E<sub>1</sub> = E<sub>2</sub>'), ('Voluit', 'm · g · h<sub>A</sub> = m · g · h<sub>C</sub> + ½ · m · v²'), ('Kinetisch', 'E<sub>kin,C</sub> = 4,9 J − 1,8 J = 3,1 J'), ('b', 'v = √(2 · E<sub>kin</sub> / m) = √(2 · 3,1 J / 0,40 kg) = 3,937 m/s'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 3,937 m/s ≈ 3,9 m/s')],
   'v<sub>C</sub> = 3,9 m/s: minder dan onderaan, want een deel van de energie is nog potentiële energie.', f_helling_c(True)),
 oef('opl_x', 0, 'Energiebalans', 'Stel de energiebalans op in woorden. Wat is nuttig, wat niet?<ol class="deelvragen" type="a"><li>een waterkoker</li><li>een gsm-oplader</li><li>een fietser die bergop rijdt</li></ol>', [
   ('a', 'elektrisch → thermisch in het water (nuttig) + thermisch naar de omgeving (niet nuttig)'), ('b', 'elektrisch → chemisch in de batterij (nuttig) + thermisch (de oplader wordt warm)'),
   ('c', 'chemisch → gravitationeel en kinetisch (nuttig) + thermisch (lichaamswarmte, wrijving)')], 'Toegevoerd = nuttig + niet nuttig.'),
 oef('opl_x', 0, 'Rekenen: een appel valt', 'Een appel valt van 2,5 m hoog uit een boom. Verwaarloos de luchtweerstand. Met welke snelheid raakt hij de grond?', [
   ('Schets', 'toestand 1: in de boom, h<sub>1</sub> = 2,5 m, v<sub>1</sub> = 0. Toestand 2: net boven de grond, h<sub>2</sub> = 0.'), ('Wip', 'links E<sub>pot,g</sub>, rechts E<sub>kin</sub>'),
   ('Vergelijking', 'm · g · h<sub>1</sub> = ½ · m · v<sub>2</sub>² → schrap m → v<sub>2</sub> = √(2 · g · h<sub>1</sub>)'), ('Getallen', 'v<sub>2</sub> = √(2 · 9,81 N/kg · 2,5 m) = 7,004 m/s'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 7,004 m/s ≈ 7,0 m/s')], 'v = 7,0 m/s.'),
 oef('opl_x', 0, 'Rekenen: een bal omhoog gooien', 'Je gooit een bal van 0,20 kg recht omhoog met een snelheid van 8,0 m/s. Verwaarloos de luchtweerstand. Hoe hoog komt de bal boven het punt waar je hem loslaat? Teken eerst de wip.', [
   ('Schets', 'toestand 1: bij het loslaten, h<sub>1</sub> = 0, v<sub>1</sub> = 8,0 m/s. Toestand 2: in het hoogste punt, v<sub>2</sub> = 0.'), ('Wip', 'links E<sub>kin</sub>, rechts E<sub>pot,g</sub>'),
   ('Vergelijking', '½ · m · v<sub>1</sub>² = m · g · h<sub>2</sub> → schrap m → h<sub>2</sub> = v<sub>1</sub>² / (2 · g)'), ('Getallen', 'h<sub>2</sub> = 8,0² / (2 · 9,81) = 3,3 m')], 'De bal komt 3,3 m hoog. De massa had je niet nodig.'),
 oef('opl_x', 0, 'Rekenen: de achtbaan', 'Een karretje van een achtbaan rijdt in punt A, 30 m hoog, met een snelheid van 4,0 m/s. Verwaarloos de wrijving.<ol class="deelvragen" type="a"><li>Teken de wip voor A (toestand 1) en B (toestand 2). Punt B ligt 12 m hoog.</li><li>Bereken de snelheid in B. De massa van het karretje is niet gegeven.</li></ol>', [
   ('a', 'links E<sub>pot,g</sub> en E<sub>kin</sub>, rechts ook E<sub>pot,g</sub> en E<sub>kin</sub>.'),
   ('Vergelijking', 'm · g · h<sub>1</sub> + ½ · m · v<sub>1</sub>² = m · g · h<sub>2</sub> + ½ · m · v<sub>2</sub>²'),
   ('Letters', 'm staat in elke term: schrap m. v<sub>2</sub>² = v<sub>1</sub>² + 2 · g · (h<sub>1</sub> − h<sub>2</sub>)'),
   ('Getallen', 'v<sub>2</sub> = √(4,0² + 2 · 9,81 · 18) = √369 = 19 m/s')], 'v<sub>B</sub> ≈ 19 m/s. Je hebt de massa niet nodig, want ze valt weg.'),
 oef('opl_x', 0, 'Rekenen: een speelgoedpistool', 'In een speelgoedpistool zit een veer met veerconstante 200 N/m. Je drukt ze 5,0 cm in. Ze schiet een balletje van 10 g horizontaal weg. Verwaarloos de wrijving. Bereken de snelheid van het balletje. Teken eerst de wip.', [
   ('Wip', 'links (ingedrukte veer) E<sub>pot,el</sub>, rechts (balletje vertrekt) E<sub>kin</sub>'),
   ('Vergelijking', '½ · k · Δl² = ½ · m · v² → v = √(k · Δl² / m) = Δl · √(k / m)'),
   ('Getallen', 'Δl = 0,050 m, m = 0,010 kg: v = Δl · √(k / m) = 0,050 m · √(200 N/m / 0,010 kg) = 7,071 m/s'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 7,071 m/s ≈ 7,1 m/s')], 'v = 7,1 m/s.'),
 oef('opl_x', 0, 'Redeneren: de stuiterbal', 'Een stuiterbal valt vanuit rust van 2,0 m hoog. Bij elke botsing met de grond wordt 25 % van zijn energie thermische energie. Verwaarloos de luchtweerstand.<ol class="deelvragen" type="a"><li>Teken de wip voor toestand 1 (de bal op 2,0 m) en toestand 2 (het hoogste punt na de eerste botsing).</li><li>Hoe hoog komt de bal na de eerste botsing?</li><li>En na de tweede botsing?</li></ol>', [
   ('a', 'links E<sub>pot,g</sub>, rechts E<sub>pot,g</sub> en E<sub>therm</sub> (25 % van het begin).'),
   ('b', 'Er blijft 75 % over: m · g · h<sub>2</sub> = 0,75 · m · g · h<sub>1</sub> → h<sub>2</sub> = 0,75 · 2,0 m = 1,5 m. De hoogte is evenredig met de energie.'),
   ('c', 'h<sub>3</sub> = 0,75 · 1,5 m = 1,1 m')], 'Na elke botsing is de hoogte 75 % van de vorige.'),
 oef('opl_x', 0, 'Rekenen: rendement van een motor', 'Een elektrische motor krijgt 500 J. Hij levert 400 J arbeid.<ol class="deelvragen" type="a"><li>Bereken het rendement.</li><li>Bereken de energiedissipatie. In welke vorm?</li><li>Een andere motor met rendement 85 % moet 680 J leveren. Hoeveel energie moet je toevoeren?</li></ol>', [
   ('a', 'η = 400 J / 500 J · 100 % = 80 %'), ('b', '500 J − 400 J = 100 J, vooral thermische energie'), ('c', 'E<sub>toegevoerd</sub> = 680 J / 0,85 = 800 J'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 8,0 · 10² J')], 'η = 80 %; 100 J dissipatie; 800 J.'),
 oef('opl_x', 0, 'Redeneren: de skater met wrijving', 'Een skater start zonder snelheid op 3,0 m hoogte in een halfpipe. Aan de overkant komt hij maar tot 2,4 m. Hij weegt 50 kg.<ol class="deelvragen" type="a"><li>Waar is de energie gebleven?</li><li>Hoeveel energie werd thermische energie?</li></ol>', [
   ('a', 'De wrijving zette een deel om in thermische energie. Ze is niet verdwenen.'), ('b', 'E<sub>therm</sub> = m · g · (h<sub>1</sub> − h<sub>2</sub>) = 50 · 9,81 · 0,6 = 2,9 · 10² J')], 'Er werd 2,9 · 10² J thermische energie.')]
eb_sam = '''<p><b>Wet van behoud van energie</b>: energie gaat niet verloren en ontstaat niet uit het niets; ze wordt omgezet. In een geïsoleerd systeem blijft de totale energie constant.</p>
<p><b>Energiebalans</b>: toegevoerd = nuttig + niet nuttig. Rekenen: E<sub>begin</sub> = E<sub>eind</sub> (+ E<sub>therm</sub> bij wrijving). Vrije val vanuit rust: v = √(2 · g · h).</p>
<p><b>Energiedissipatie</b> = toegevoerd − nuttig. <b>Rendement</b>: η = E<sub>nuttig</sub> / E<sub>toegevoerd</sub> · 100 % (ook met vermogens). Altijd kleiner dan 100 %.</p>'''
C_eb = dict(delen=[
 D4('Energie kan je niet maken of vernietigen, alleen omzetten. Wat je toevoert, komt er altijd weer uit: deels nuttig, deels als warmte.',
   ('Een broodrooster', 'Stel de energiebalans op van een broodrooster.',
    [('Toegevoerd', 'elektrische energie uit het stopcontact.'), ('Nuttig', 'thermische energie in het brood, want daarvoor gebruik je het toestel.'), ('Niet nuttig', 'thermische energie naar de lucht en het toestel zelf. Samen even groot als de toegevoerde energie.')]),
   [('Waarom is energie die als warmte "verloren" gaat niet echt verdwenen?', 'Ze zit nog in de omgeving als thermische energie, maar je kan ze moeilijk gebruiken.'),
    ('Wanneer blijft de totale energie van een systeem constant?', 'Als het systeem geïsoleerd is: er gaat geen energie in of uit.')],
   ([('Noem drie energievormen.', 'bv. kinetisch, thermisch, elektrisch')], [('Toegevoerd = …', 'nuttig + niet nuttig'), ('Niet-nuttige energie is meestal …?', 'thermische energie')],
    [('Kan een toestel meer energie geven dan het krijgt?', 'nee', 'ja, als het efficiënt is')]),
   'Energie gaat <b>niet verloren</b>. Ze wordt <b>omgezet</b>, soms in een vorm die je niet kan gebruiken.'),
 D4('Zonder wrijving wordt hoogte-energie volledig bewegingsenergie. Zo bereken je een snelheid of een hoogte.',
   ('Een bal valt', 'Een bal valt vanuit rust van 5,0 m. Hoe snel is hij net voor de grond?',
    [('Schets', 'toestand 1: bovenaan, h<sub>1</sub> = 5,0 m en v<sub>1</sub> = 0. Toestand 2: net boven de grond, h<sub>2</sub> = 0. Waarom: zo zie je welke energie er in elke toestand is.'),
     ('Wip', 'links (toestand 1) alleen E<sub>pot,g</sub>, rechts (toestand 2) alleen E<sub>kin</sub>. Geen luchtweerstand: geen E<sub>therm</sub>.'),
     ('Vergelijking', 'E<sub>1</sub> = E<sub>2</sub>. Waarom: zonder wrijving blijft de totale energie gelijk.'), ('Voluit', 'm · g · h<sub>1</sub> = ½ · m · v<sub>2</sub>²'),
     ('Letters', 'm staat links en rechts: schrap m. v<sub>2</sub> = √(2 · g · h<sub>1</sub>). Waarom: eerst omvormen, dan pas getallen.'),
     ('Getallen', 'v<sub>2</sub> = √(2 · 9,81 N/kg · 5,0 m) = 9,905 m/s'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 9,905 m/s ≈ 9,9 m/s')]),
   [('Waarom hangt de snelheid onderaan niet af van de massa?', 'De massa staat aan beide kanten van m · g · h = ½ · m · v² en valt weg.'),
    ('Een bal valt van 5,0 m hoog, zonder luchtweerstand. Bereken zijn snelheid vlak boven de grond.', 'm · g · h = ½ · m · v², dus v = √(2 · g · h) = √(2 · 9,81 N/kg · 5,0 m) = 9,9 m/s.')],
   ([('Formule van E<sub>kin</sub>?', '½ · m · v²')], [('Halverwege de val: welke energie?', 'de helft E<sub>pot,g</sub>, de helft E<sub>kin</sub>'), ('Dubbele hoogte: dubbele snelheid?', 'nee, √2 keer', 'ja')],
    [('Behoud: E<sub>begin</sub> = …', 'E<sub>eind</sub>')]),
   'De snelheid is <b>niet</b> evenredig met de hoogte: bij dubbele hoogte is v maar √2 ≈ 1,4 keer zo groot.'),
 D4('Geen toestel zet alles om in nuttige energie. Het rendement zegt welk deel nuttig is.',
   ('Een ledlamp', 'Een ledlamp krijgt 10 J per seconde en geeft 4 J licht. Bereken het rendement en de energiedissipatie.',
    [('Formule', 'η = E<sub>nuttig</sub> / E<sub>toegevoerd</sub> · 100 %.'), ('Invullen', 'η = 4 J / 10 J · 100 % = 40 %.'), ('Dissipatie', '10 J − 4 J = 6 J per seconde wordt thermische energie.')]),
   [('Waarom is het rendement altijd kleiner dan 100 %?', 'Bij elke omzetting ontstaat ook thermische energie die je niet kan gebruiken.'),
    ('Een motor krijgt 2000 J en levert 500 J nuttige energie. Bereken het rendement en de energie die als warmte verloren gaat.', 'η = 500 J / 2000 J = 0,25 = 25 %. Als warmte gaat 2000 J − 500 J = 1500 J verloren.')],
   ([('Wat is nuttige energie bij een lamp?', 'licht (stralingsenergie)')], [('η = …', 'E<sub>nuttig</sub> / E<sub>toegevoerd</sub> · 100 %', 'E<sub>toegevoerd</sub> / E<sub>nuttig</sub>'), ('80 % als kommagetal?', '0,80')],
    [('Dissipatie = …', 'toegevoerd − nuttig')]),
   'Reken je met η in een formule, gebruik dan het <b>kommagetal</b>: 80 % = 0,80.')],
 uitd=[('Uitdaging · De pompcentrale van Coo', 'De pompcentrale pompt ’s nachts 1,0 · 10⁶ kg water 250 m omhoog. Overdag stroomt het terug. De turbine heeft een rendement van 85 %. Hoeveel elektrische energie levert het water overdag? Hoeveel wordt thermische energie?',
        [('Opgeslagen', 'E<sub>pot,g</sub> = m · g · h = 1,0 · 10⁶ kg · 9,81 N/kg · 250 m = 2,5 · 10⁹ J'), ('Nuttig', 'E<sub>elek</sub> = 0,85 · 2,5 · 10⁹ J = 2,1 · 10⁹ J'), ('Dissipatie', 'E<sub>therm</sub> = 2,5 · 10⁹ J − 2,1 · 10⁹ J = 4 · 10⁸ J thermisch'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 1: 4 · 10⁸ J')],
        'Ongeveer 2,1 · 10⁹ J elektrische energie.', 'Bereken eerst de opgeslagen energie met hoofdstuk 1. Gebruik daarna het rendement. Controleer met de energiebalans.'),
       ('Uitdaging · Remmen op de fiets', 'Je fietst met 6,0 m/s (jij + fiets: 70 kg) en remt tot stilstand. Hoeveel energie wordt thermische energie in de remmen? Wat merk je daarvan?',
        [('Begin', 'E<sub>kin</sub> = ½ · m · v² = ½ · 70 kg · (6,0 m/s)² = 1,3 · 10³ J'), ('Eind', 'E<sub>kin</sub> = 0: alles werd thermische energie'), ('Merkbaar', 'de remblokken en de velg worden warm')], '1,3 · 10³ J wordt warmte.', 'Gebruik behoud van energie.'),
       ('Uitdaging · Twee lampen vergelijken', 'Een gloeilamp van 60 W en een ledlamp van 8,0 W geven evenveel licht. Het rendement van de gloeilamp is 5,0 %. Bereken het rendement van de ledlamp. Hoeveel energie bespaar je per uur?',
        [('Licht', 'P<sub>nuttig</sub> = 0,050 · 60 W = 3,0 W (voor beide lampen)'), ('Rendement led', 'η = 3,0 W / 8,0 W · 100 % = 38 %'), ('Besparing', '(60 W − 8,0 W) · 3600 s = 1,872 · 10⁵ J per uur'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,872 · 10⁵ J ≈ 1,9 · 10⁵ J')],
        'De ledlamp heeft een rendement van 38 % en bespaart 1,9 · 10⁵ J per uur.', None)],
 begrip=[('wet van behoud van energie', 'energie gaat niet verloren en ontstaat niet uit het niets'), ('energiebalans', 'toegevoerde energie = nuttige + niet-nuttige energie'),
         ('geïsoleerd systeem', 'wisselt geen energie en geen materie uit'), ('energiedissipatie', 'verlies aan nuttige energie, meestal als thermische energie'),
         ('rendement η', 'deel van de toegevoerde energie dat nuttig is, in %'), ('energiestroomdiagram', 'tekening met pijlen; de breedte toont de hoeveelheid energie')])

# ================================================================== T3 H1 WARMTE
w_doelen = ['het verschil omschrijven tussen <b>warmte</b>, <b>temperatuur</b> en <b>thermische energie</b>;', 'het ontstaan van <b>thermisch evenwicht</b> uitleggen;',
            'de begrippen <b>absolute nulpunt</b> en <b>cohesiekracht</b> omschrijven en de <b>absolute temperatuur</b> berekenen;',
            '<b>geleiding</b>, <b>convectie</b> en <b>straling</b> verklaren met het deeltjesmodel;',
            'de <b>(specifieke) warmtecapaciteit</b> interpreteren, de formule gebruiken en omvormen;', 'de <b>warmtebalans</b> in een geïsoleerd systeem omschrijven en ermee rekenen.']
w_vk = VKh('Het <b>deeltjesmodel</b>: alle stoffen bestaan uit deeltjes die bewegen.', '<b>Kinetische energie</b>: hoe sneller, hoe meer energie (thema 2).',
           'De <b>wet van behoud van energie</b> en een <b>geïsoleerd systeem</b> (thema 2).', 'Een formule <b>omvormen</b>.')
w1 = f'''{kader('Definities', '<ul><li><b>Temperatuur</b>: een maat voor de <b>gemiddelde</b> bewegingsenergie van de deeltjes.</li><li><b>Thermische energie</b>: de <b>totale</b> bewegingsenergie van alle deeltjes.</li><li><b>Warmte Q</b>: energie die overgaat van een warm naar een koud voorwerp door een temperatuurverschil (in J).</li><li><b>Thermisch evenwicht</b>: beide voorwerpen hebben dezelfde temperatuur; er gaat geen warmte meer over.</li></ul>')}
<p>Een badkuip met lauw water heeft een lagere temperatuur dan een kop hete thee, maar veel meer thermische energie: er zijn veel meer deeltjes.</p>
{tool('warmte-gassen.html#w1', 'Breng twee blokken in contact in de tool')}'''
w2 = f'''{kader('Absolute nulpunt en kelvin', '<p>Hoe kouder, hoe trager de deeltjes. Bij <b>−273 °C</b> bewegen ze (bijna) niet meer: het <b>absolute nulpunt</b>, 0 K.</p><p>T = t + 273&emsp;&emsp;t = T − 273&emsp;(T in K, t in °C)</p><p>Een temperatuur<b>verschil</b> is in °C en in K even groot: ΔT = 10 °C = 10 K.</p>')}
{kader('Cohesiekracht', '<p>De <b>cohesiekracht</b> is de aantrekkingskracht tussen de deeltjes van <b>dezelfde stof</b>. In een vaste stof is ze groot, in een gas bijna nul.</p>')}
{tool('warmte-gassen.html#w1k', 'Bekijk de kelvinschaal in de tool')}'''
w3 = f'''{ttabel(['Manier', 'Wat doen de deeltjes?', 'Voorbeeld'], [
  ['<b>geleiding</b>', 'deeltjes botsen en geven energie door aan hun buren; ze blijven op hun plaats', 'de steel van een pan wordt warm'],
  ['<b>convectie</b>', 'warme deeltjes <b>verplaatsen</b> zich in een vloeistof of gas: warm stijgt, koud daalt', 'water in een kookpot, een radiator die de kamer verwarmt'],
  ['<b>straling</b>', 'energie gaat over als straling, ook door vacuüm, <b>zonder</b> deeltjes', 'de zon, een vuurtje, een warmtelamp']])}
{figuur(f_pan(True), 'Convectie in een kookpot: warm water stijgt in het midden, koud water daalt langs de zijkant.')}
{tool('warmte-gassen.html#w2', 'Bekijk geleiding, convectie en straling in de tool')}'''
w4 = f'''{kader('Specifieke warmtecapaciteit', '<p>Q = c · m · ΔT</p><p><b>c</b>: de warmte die nodig is om <b>1 kg</b> van een stof <b>1 °C</b> op te warmen, in J/(kg · °C).</p><p>Omvormen: c = Q / (m · ΔT)&emsp;&emsp;m = Q / (c · ΔT)&emsp;&emsp;ΔT = Q / (c · m)</p>')}
{kader('Warmtecapaciteit', '<p>C = c · m (in J/°C): de warmte om een <b>voorwerp</b> 1 °C op te warmen.</p>')}
{ttabel(['Stof', 'water', 'aluminium', 'glas', 'ijzer', 'koper', 'lood'], [['c in J/(kg · °C)', '4186', '900', '840', '450', '390', '130']])}
<p><b>Water</b> heeft een heel grote <b>specifieke warmtecapaciteit</b>: 4186 J/(kg · °C). Water heeft veel warmte nodig om op te warmen en geeft veel warmte af als het afkoelt. Daarom is het klimaat aan zee milder, koelt water de motor van een auto en blijft een warmwaterkruik lang warm.</p>
<h3>Warmtecapaciteit aflezen uit een grafiek</h3>
<p>Je geeft twee voorwerpen evenveel warmte. Het voorwerp met de <b>kleinste</b> warmtecapaciteit wordt het <b>warmst</b>: het heeft minder warmte nodig per graad.</p>
{figuur(tq_graf([('#dc2626', [(0, 20), (10, 60)], 'A'), ('#2563eb', [(0, 20), (20, 40)], 'B')], 20, 20, 60, [0, 5, 10, 15, 20], [20, 30, 40, 50, 60]), 'A stijgt steiler dan B: bij dezelfde warmte wordt A warmer. A heeft de kleinste warmtecapaciteit.')}
{kader('Zo lees je de grafiek', '<p>Steile lijn → weinig warmte per graad → <b>kleine</b> warmtecapaciteit. Vlakke lijn → <b>grote</b> warmtecapaciteit.</p><p>Berekenen: lees een punt af en gebruik C = Q / ΔT. Hebben de voorwerpen dezelfde massa, dan geldt hetzelfde voor c.</p><p>Staat de tijd op de horizontale as, met dezelfde warmtebron? Dan lees je de grafiek op dezelfde manier: meer tijd is meer warmte.</p>')}
<p>Water heeft een <b>heel grote</b> c: het warmt traag op en koelt traag af. Daarom is het klimaat aan zee zachter, en gebruikt men water in de centrale verwarming en als koelvloeistof.</p>
{tool('warmte-gassen.html#w3', 'Reken met de specifieke warmtecapaciteit in de tool')}'''
w5 = f'''{kader('Warmtebalans', '<p>In een <b>geïsoleerd systeem</b> is de afgestane warmte gelijk aan de opgenomen warmte:</p><p>Q<sub>af</sub> = Q<sub>op</sub>&emsp;&emsp;c<sub>1</sub> · m<sub>1</sub> · (t<sub>1</sub> − t<sub>e</sub>) = c<sub>2</sub> · m<sub>2</sub> · (t<sub>e</sub> − t<sub>2</sub>)</p><p>Dat is de wet van behoud van energie.</p>')}
<p>Zet het warme voorwerp links (het staat af: t<sub>1</sub> − t<sub>e</sub>) en het koude rechts (het neemt op: t<sub>e</sub> − t<sub>2</sub>). Zo zijn beide kanten positief.</p>
{tool('warmte-gassen.html#w4', 'Maak een warmtebalans in de tool')}'''
w_oef = [
 oef_fig('opl_x', 0, 'Tekenen: convectie in de klas', 'De radiator staat aan en het raam is koud. Teken met pijlen hoe de lucht stroomt. Kleur warme lucht rood en koude lucht blauw. Leg uit waarom de warme lucht stijgt.', f_kamer(False),
   [('Stroming', 'boven de radiator stijgt de lucht, langs het plafond naar het raam, aan het raam daalt ze, langs de vloer terug naar de radiator'), ('Waarom', 'warme lucht zet uit: ze heeft een kleinere dichtheid en stijgt; koude lucht daalt')],
   'Convectie: de deeltjes verplaatsen zich zelf.', f_kamer(True)),
 oef_opl('Tekenen: deeltjes bij twee temperaturen', 'Teken twee dozen met elk 8 deeltjes van hetzelfde gas: één bij 20 °C en één bij 80 °C. Teken bij elk deeltje een snelheidspijl. Wat is het verschil?',
   [('20 °C', 'korte snelheidspijlen in alle richtingen'), ('80 °C', 'langere pijlen: de deeltjes bewegen gemiddeld sneller')], 'Hogere temperatuur = grotere gemiddelde bewegingsenergie.',
   svg(''.join(f'<rect x="{x0}" y="20" width="240" height="160" rx="8" fill="#f8fafc" stroke="#475569" stroke-width="2"/>' for x0 in (20, 320))
       + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{BL}"/>' + pijl(x, y, x + L * math.cos(a), y + L * math.sin(a), RD, 2.5)
                 for x0, L in ((20, 18), (320, 40)) for (x, y, a) in [(x0 + 40, 50, 0.3), (x0 + 120, 60, 2.5), (x0 + 190, 50, 1.9), (x0 + 60, 120, -1.2), (x0 + 130, 130, 0.9), (x0 + 200, 140, 3.6), (x0 + 90, 90, 4.4), (x0 + 170, 100, 5.5)])
       + t(140, 200, '20 °C', INK, size=13) + t(440, 200, '80 °C', INK, size=13), 580, 210)),
 oef('opl_x', 0, 'Kelvin en graden Celsius', 'Zet om.<ol class="deelvragen" type="a"><li>25 °C</li><li>−18 °C (diepvries)</li><li>300 K</li><li>Een temperatuurstijging van 15 °C, in K</li></ol>', [
   ('a', '298 K'), ('b', '255 K'), ('c', '27 °C'), ('d', '15 K')], 'T = t + 273; een verschil is in °C en K gelijk.'),
 oef('opl_x', 0, 'Rekenen: water opwarmen', 'Je warmt 1,5 kg water op van 20 °C tot 100 °C.<ol class="deelvragen" type="a"><li>Hoeveel warmte is nodig?</li><li>Hoeveel warmte heb je nodig om evenveel ijzer even sterk op te warmen?</li></ol>', [
   ('a', 'Q = c · m · ΔT = 4186 J/(kg·°C) · 1,5 kg · 80 °C = 5,0 · 10⁵ J'), ('b', 'Q = 450 J/(kg·°C) · 1,5 kg · 80 °C = 5,4 · 10⁴ J: bijna 10 keer minder'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 5,4 · 10⁴ J')], 'Water heeft veel meer warmte nodig dan ijzer.'),
 oef('opl_x', 0, 'Rekenen: een onbekende stof', 'Een blok van 0,50 kg neemt 9,0 kJ op en warmt 20 °C op. Bereken de specifieke warmtecapaciteit. Welke stof kan het zijn?', [
   ('Formule', 'c = Q / (m · ΔT)'), ('Invullen', 'c = Q / (m · ΔT) = 9000 J / (0,50 kg · 20 °C) = 900 J/(kg·°C)'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 9,0 · 10² J/(kg·°C)')], 'Het is waarschijnlijk aluminium.'),
 oef('opl_x', 0, 'Grafiek: welk blokje heeft de grootste warmtecapaciteit?', 'Drie blokjes van 0,50 kg (A, B en C) krijgen warmte. Ze starten bij 20 °C.' + figuur(tq_graf([('#dc2626', [(0, 20), (9, 60)], 'A'), ('#2563eb', [(0, 20), (18, 60)], 'B'), ('#059669', [(0, 20), (2.6, 60)], 'C')], 20, 20, 60, [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20], [20, 30, 40, 50, 60]), '') + '<ol class="deelvragen" type="a"><li>Welk blokje heeft de grootste warmtecapaciteit? Welk de kleinste? Leg uit met de grafiek.</li><li>Lees af hoeveel warmte blokje B nodig heeft om tot 60 °C op te warmen. Bereken de warmtecapaciteit van B.</li><li>Bereken de specifieke warmtecapaciteit van B. Van welk metaal is het blokje? Gebruik de tabel.</li><li>Je geeft elk blokje 2,6 kJ. Welk blokje is dan het warmst?</li></ol>', [
   ('a', 'B is het minst steil: de grootste warmtecapaciteit. C is het steilst: de kleinste.'),
   ('b', 'B: 18 kJ voor ΔT = 40 °C. C = Q / ΔT = 18 000 J / 40 °C = 450 J/°C.'),
   ('c', 'c = C / m = 450 J/°C / 0,50 kg = 900 J/(kg·°C): aluminium.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 9,0 · 10² J/(kg·°C)'),
   ('d', 'C: het heeft de kleinste warmtecapaciteit en is dan al 60 °C.')], 'Steil = kleine warmtecapaciteit, vlak = grote warmtecapaciteit.'),
 oef('opl_x', 0, 'Rekenen: warmtebalans', 'Je legt een koperen blokje van 0,20 kg en 100 °C in 0,30 kg water van 20 °C, in een geïsoleerd vat. Bereken de eindtemperatuur.', [
   ('Balans', 'Q<sub>af</sub> = Q<sub>op</sub>: 390 J/(kg·°C) · 0,20 kg · (100 °C − t<sub>e</sub>) = 4186 J/(kg·°C) · 0,30 kg · (t<sub>e</sub> − 20 °C)'), ('Uitwerken', '7800 − 78 t<sub>e</sub> = 1256 t<sub>e</sub> − 25 116 → 1334 t<sub>e</sub> = 32 916'), ('Resultaat', 't<sub>e</sub> = 24,7 °C')],
   't<sub>e</sub> ≈ 25 °C: het water verandert weinig, want c van water is groot.')]
w_sam = '''<p><b>Temperatuur</b>: gemiddelde bewegingsenergie van de deeltjes. <b>Thermische energie</b>: totale bewegingsenergie. <b>Warmte Q</b>: energie die door een temperatuurverschil van warm naar koud gaat, tot <b>thermisch evenwicht</b>.</p>
<p><b>Absolute nulpunt</b>: 0 K = −273 °C. T = t + 273. <b>Cohesiekracht</b>: aantrekking tussen deeltjes van dezelfde stof.</p>
<p><b>Geleiding</b> (botsingen, deeltjes blijven op hun plaats), <b>convectie</b> (warme deeltjes verplaatsen zich), <b>straling</b> (zonder deeltjes).</p>
<p><b>Q = c · m · ΔT</b>; warmtecapaciteit C = c · m. Water: c = 4186 J/(kg · °C), heel groot. <b>Warmtebalans</b>: Q<sub>af</sub> = Q<sub>op</sub>.</p>'''
C_w = dict(delen=[
 D4('Temperatuur zegt hoe snel de deeltjes gemiddeld bewegen. Warmte is energie die van warm naar koud stroomt, tot alles even warm is.',
   ('Een blikje in de koelkast', 'Je zet een blikje van 25 °C in de koelkast van 5 °C. Wat gebeurt er?',
    [('Richting', 'warmte gaat van het warme blikje naar de koude lucht, want warmte stroomt van warm naar koud.'), ('Deeltjes', 'de deeltjes in het blikje bewegen trager: de temperatuur daalt.'), ('Einde', 'bij 5 °C is er thermisch evenwicht: er gaat geen warmte meer over.')]),
   [('Waarom heeft een zwembad meer thermische energie dan een kop hete thee?', 'Het zwembad heeft veel meer deeltjes. Thermische energie is de totale bewegingsenergie.'),
    ('Wanneer stopt de warmtestroom tussen twee voorwerpen?', 'Als ze dezelfde temperatuur hebben: thermisch evenwicht.')],
   ([('Waaruit bestaat een stof?', 'uit bewegende deeltjes')], [('Warmte gaat van … naar …', 'warm naar koud', 'koud naar warm'), ('Temperatuur = …', 'gemiddelde bewegingsenergie')],
    [('Is warmte hetzelfde als temperatuur?', 'nee, warmte is energie die overgaat')]),
   'Er stroomt geen "kou" naar binnen. Het is <b>warmte</b> die naar buiten gaat.'),
 D4('Kouder dan −273 °C kan niet: dan bewegen de deeltjes (bijna) niet meer. Vanaf daar tel je in kelvin.',
   ('Kelvin', 'Een kamer is 21 °C. Hoeveel kelvin is dat?',
    [('Formule', 'T = t + 273, want 0 K ligt 273 graden onder 0 °C.'), ('Invullen', 'T = 21 °C + 273 = 294 K.'), ('Controle', 'kelvin is nooit negatief.')]),
   [('Waarom bestaan er geen negatieve temperaturen in kelvin?', '0 K is de laagst mogelijke temperatuur: de deeltjes hebben dan de kleinste bewegingsenergie.'),
    ('Waarom is een vaste stof vast?', 'De cohesiekracht tussen de deeltjes is groot: ze houden elkaar op hun plaats.')],
   ([('0 °C in kelvin?', '273 K')], [('−273 °C = …', '0 K'), ('ΔT = 5 °C in K?', '5 K', '278 K')], [('Cohesiekracht: tussen welke deeltjes?', 'deeltjes van dezelfde stof')]),
   'Een temperatuur<b>verschil</b> zet je niet om: 10 °C verschil is 10 K verschil, niet 283 K.'),
 D4('Warmte gaat op drie manieren: deeltjes botsen (geleiding), deeltjes verplaatsen zich (convectie) of straling zonder deeltjes.',
   ('Een radiator', 'Hoe verwarmt een radiator een hele kamer?',
    [('Geleiding', 'het hete water geeft warmte door aan het metaal van de radiator.'), ('Convectie', 'de lucht bij de radiator wordt warm, zet uit en stijgt; koude lucht komt in de plaats.'), ('Straling', 'je voelt ook warmte als je er dichtbij staat.')]),
   [('Waarom kan warmte van de zon de aarde bereiken door de ruimte?', 'Door straling: daar zijn geen deeltjes nodig.'), ('Waarom is convectie niet mogelijk in een vaste stof?', 'De deeltjes kunnen zich niet verplaatsen.')],
   ([('Welke stoffen geleiden goed?', 'metalen')], [('Warm water stijgt: welke manier?', 'convectie'), ('Zon: welke manier?', 'straling', 'convectie')], [('Geleiding: verplaatsen de deeltjes zich?', 'nee')]),
   'Bij <b>convectie</b> verplaatsen de deeltjes zich zelf. Bij <b>geleiding</b> blijven ze op hun plaats.'),
 D4('Hoeveel warmte je nodig hebt, hangt af van de soort stof (c), de massa en de temperatuurstijging.',
   ('Pasta koken', 'Hoeveel warmte heb je nodig om 2,0 kg water van 15 °C tot 100 °C op te warmen?',
    [('Gegeven', 'c = 4186 J/(kg·°C), m = 2,0 kg, ΔT = 100 °C − 15 °C = 85 °C.'), ('Formule', 'Q = c · m · ΔT.'), ('Invullen', 'Q = 4186 J/(kg·°C) · 2,0 kg · 85 °C = 7,116 · 10⁵ J.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 7,116 · 10⁵ J ≈ 7,1 · 10⁵ J')]),
   [('Aluminium heeft een specifieke warmtecapaciteit van 900 J/(kg · °C). Wat betekent dat?', 'Je hebt 900 J nodig om 1 kg aluminium 1 °C op te warmen.'), ('Bereken de warmte die nodig is om 2,0 kg water van 20 °C tot 70 °C op te warmen (specifieke warmtecapaciteit: 4186 J/(kg · °C)).', 'Q = c · m · ΔT = 4186 J/(kg·°C) · 2,0 kg · 50 °C = 4,2 · 10⁵ J.')],
   ([('Eenheid van warmte?', 'joule (J)')], [('Dubbele massa: hoeveel warmte?', 'dubbel'), ('C = …', 'c · m')], [('Welke stof warmt het traagst op: water of ijzer?', 'water')]),
   '<b>c</b> hoort bij een <b>stof</b>, <b>C</b> bij een <b>voorwerp</b>.'),
 D4('In een geïsoleerd systeem gaat geen warmte verloren: wat het warme voorwerp afgeeft, neemt het koude op.',
   ('Thee afkoelen', 'Je giet 0,20 kg thee van 90 °C bij 0,10 kg water van 15 °C. Wat is de eindtemperatuur? (c thee = c water)',
    [('Balans', 'Q<sub>af</sub> = Q<sub>op</sub>, want het systeem is geïsoleerd.'), ('Invullen', '4186 J/(kg·°C) · 0,20 kg · (90 °C − t<sub>e</sub>) = 4186 J/(kg·°C) · 0,10 kg · (t<sub>e</sub> − 15 °C). c valt weg.'), ('Oplossen', '18 − 0,20 t<sub>e</sub> = 0,10 t<sub>e</sub> − 1,5 → t<sub>e</sub> = 65 °C.')]),
   [('Waarom ligt de eindtemperatuur altijd tussen de twee begintemperaturen?', 'Het warme voorwerp staat warmte af en koelt af, het koude neemt warmte op en warmt op, tot ze dezelfde temperatuur hebben: thermisch evenwicht.'), ('Je mengt in een geïsoleerd vat 1,0 kg water van 80 °C met 1,0 kg water van 20 °C. Bereken de eindtemperatuur.', 'Q<sub>af</sub> = Q<sub>op</sub>: 4186 · 1,0 · (80 − T) = 4186 · 1,0 · (T − 20), dus T = 50 °C.')],
   ([('Behoud van energie: wat betekent het?', 'energie gaat niet verloren')], [('Q<sub>af</sub> = …', 'Q<sub>op</sub>'), ('Eindtemperatuur 120 °C bij 90 °C en 15 °C?', 'onmogelijk')], [('Wie staat warmte af?', 'het warme voorwerp')]),
   'Schrijf het verschil zo dat het <b>positief</b> is: (t<sub>1</sub> − t<sub>e</sub>) voor het warme, (t<sub>e</sub> − t<sub>2</sub>) voor het koude voorwerp.')],
 uitd=[('Uitdaging · De douche', 'Je douchet 5 minuten. Er stroomt 40 kg water door, van 10 °C tot 40 °C. Een elektrische boiler heeft een rendement van 90 %. Hoeveel elektrische energie gebruikt hij? Hoe lang moet een waterkoker van 2000 W werken om evenveel energie te gebruiken?',
        [('Warmte', 'Q = 4186 J/(kg·°C) · 40 kg · 30 °C = 5,0 · 10⁶ J'), ('Elektrisch', 'E = Q / η = 5,0 · 10⁶ J / 0,90 = 5,6 · 10⁶ J'), ('Waterkoker', 'Δt = E / P = 5,6 · 10⁶ J / 2000 W = 2800 s ≈ 47 min'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 2,8 · 10³ s')],
        'Eén douche ≈ 47 minuten waterkoker.', 'Bereken eerst de warmte met Q = c · m · ΔT. Gebruik dan het rendement (thema 2) en tot slot P = E / Δt.'),
       ('Uitdaging · Het zeeklimaat', 'In de zomer is het aan zee overdag koeler dan in het binnenland, en ’s nachts minder koud. Leg uit met de specifieke warmtecapaciteit van water en van zand (830 J/(kg · °C)).',
        [('Overdag', 'water heeft een veel grotere c: het warmt trager op dan het land en koelt de lucht.'), ('’s Nachts', 'het water koelt traag af en geeft warmte aan de lucht.')], 'Zee dempt de temperatuurschommelingen.', 'Vergelijk de c-waarden.'),
       ('Uitdaging · Een onbekend metaal', 'Een metalen blokje van 0,200 kg en 95,0 °C komt in 0,250 kg water van 20,0 °C in een geïsoleerd vat. De eindtemperatuur is 25,2 °C. Bereken de specifieke warmtecapaciteit van het metaal. Welk metaal is het?',
        [('Opgenomen', 'Q<sub>op</sub> = 4186 J/(kg·°C) · 0,20 kg · 3 °C = 2,5 · 10³ J'), ('Afgestaan', 'c · 0,10 kg · 72 °C = 2,5 · 10³ J'), ('c', 'c = 2,5 · 10³ J / 7,2 kg·°C = 347,2 J/(kg·°C), het dichtst bij koper (390)'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 347,2 J/(kg·°C) ≈ 3,5 · 10² J/(kg·°C)')],
        'Waarschijnlijk koper.', None)],
 begrip=[('temperatuur', 'maat voor de gemiddelde bewegingsenergie van de deeltjes'), ('thermische energie', 'totale bewegingsenergie van alle deeltjes'), ('warmte Q', 'energie die door een temperatuurverschil overgaat'),
         ('thermisch evenwicht', 'gelijke temperatuur; geen warmte meer'), ('absolute nulpunt', '0 K = −273 °C'), ('absolute temperatuur T', 'temperatuur in kelvin'),
         ('cohesiekracht', 'aantrekkingskracht tussen deeltjes van dezelfde stof'), ('geleiding', 'warmte door botsingen; deeltjes blijven op hun plaats'), ('convectie', 'warmte door verplaatsing van deeltjes in een vloeistof of gas'),
         ('straling', 'warmte zonder deeltjes'), ('specifieke warmtecapaciteit c', 'warmte om 1 kg van een stof 1 °C op te warmen'), ('warmtecapaciteit C', 'warmte om een voorwerp 1 °C op te warmen'),
         ('warmtebalans', 'in een geïsoleerd systeem: Q<sub>af</sub> = Q<sub>op</sub>')])

# ================================================================== T3 H2 FASEOVERGANGEN
f_doelen = ['het verschil tussen <b>merkbare warmte</b> en <b>latente warmte</b> verklaren en grafisch aantonen;', 'de grootte van de latente warmte van water en de gevolgen ervan uitleggen;',
            'de faseovergangen <b>smelten</b>, <b>stollen</b>, <b>verdampen</b>, <b>condenseren</b>, <b>sublimeren</b> en <b>desublimeren</b> benoemen, ook op een grafiek;', 'het <b>smeltpunt</b> herkennen;',
            'de warmte bij een faseovergang berekenen en de <b>warmtebalans</b> met een faseovergang opstellen.']
f_vk = VKh('Q = c · m · ΔT en de <b>warmtebalans</b> Q<sub>af</sub> = Q<sub>op</sub> (hoofdstuk 1).', 'De <b>aggregatietoestanden</b>: vast, vloeibaar, gas.', 'De <b>cohesiekracht</b> tussen deeltjes (hoofdstuk 1).')
f1 = f'''{kader('Merkbare en latente warmte', '<ul><li><b>Merkbare warmte</b> doet de <b>temperatuur</b> veranderen: de deeltjes bewegen sneller of trager.</li><li><b>Latente warmte</b> veroorzaakt een <b>faseovergang</b>, zonder dat de temperatuur verandert: de <b>afstand</b> tussen de deeltjes verandert. De energie wordt opgeslagen als energie tussen de deeltjes (ze trekken elkaar aan): de bewegingsenergie blijft gelijk.</li></ul>')}
{figuur(f_tq(), 'Je warmt 1 kg ijs van −20 °C gelijkmatig op (niet op schaal). Op de schuine stukken: merkbare warmte. Op de horizontale stukken: latente warmte.')}
<p>Op het horizontale stuk bij 0 °C smelt het ijs: dat is het <b>smeltpunt</b>. Bij 100 °C kookt het water.</p>
<h3>Smeltwarmte aflezen uit een grafiek</h3>
<p>De <b>lengte</b> van het horizontale stuk is de warmte die nodig is om de stof te laten smelten. Hoe langer het stuk, hoe meer warmte.</p>
{figuur(tq_graf([('#dc2626', [(0, 20), (4, 60), (10, 60), (14, 90)], 'A'), ('#2563eb', [(0, 10), (3, 40), (15, 40), (18, 70)], 'B')], 18, 0, 90, [0, 2, 4, 6, 8, 10, 12, 14, 16, 18], [0, 20, 40, 60, 80]), '0,10 kg van stof A en 0,10 kg van stof B. A smelt bij 60 °C en heeft 6 kJ nodig om te smelten. B smelt bij 40 °C en heeft 12 kJ nodig: B heeft de grootste smeltwarmte.')}
{kader('Zo lees je de grafiek', '<p>Hoogte van het horizontale stuk → het <b>smeltpunt</b>.</p><p>Lengte van het horizontale stuk → de warmte om te smelten. Bij dezelfde massa: langer stuk → <b>grotere smeltwarmte</b>. Berekenen: L<sub>s</sub> = Q / m.</p><p>De schuine stukken vóór en na het smelten mag je vergelijken zoals bij warmtecapaciteit: is het stuk na het smelten minder steil, dan heeft de vloeistof een grotere c dan de vaste stof. Zo is het bij water en ijs.</p>')}
{tool('warmte-gassen.html#f1', 'Warm ijs op tot stoom in de tool')}'''
f2 = f'''{figuur(f_fasen(), 'De zes faseovergangen. Rood: de stof neemt warmte op. Blauw: de stof staat warmte af.')}
{kader('Rekenen met latente warmte', '<p>Q = m · L</p><p>L is de latente warmte per kilogram. Water: smelten L<sub>s</sub> = 334 kJ/kg, verdampen L<sub>v</sub> = 2257 kJ/kg.</p>')}
<p>Om water te laten verdampen, heb je bijna 7 keer zoveel energie nodig als om het te smelten. Daarom koelt zweten je zo goed af, en verbrandt stoom je erger dan kokend water.</p>
{tool('warmte-gassen.html#f2', 'Klik op de faseovergangen in de tool')}'''
f3 = f'''{kader('Warmtebalans met een faseovergang', '<p>Q<sub>af</sub> = Q<sub>op</sub>, maar tel ook de latente warmte mee.</p><p>IJs van 0 °C in water: c<sub>w</sub> · m<sub>w</sub> · (t<sub>w</sub> − t<sub>e</sub>) = m<sub>ijs</sub> · L<sub>s</sub> + c<sub>w</sub> · m<sub>ijs</sub> · (t<sub>e</sub> − 0)</p>')}
<p>Het ijs neemt eerst warmte op om te <b>smelten</b> (latente warmte), daarna om als water <b>op te warmen</b> (merkbare warmte).</p>
{tool('warmte-gassen.html#f2', 'Leg ijsblokjes in je drankje in de tool')}'''
f_oef = [
 oef_fig('opl_x', 0, 'Grafiek: benoem de stukken', 'De grafiek toont hoe 1 kg stoom afkoelt tot ijs. Schrijf bij elk stuk A tot E wat er gebeurt en of het merkbare of latente warmte is. Duid het stolpunt aan.', f_tq(False, afkoelen=True),
   [('A', 'stoom koelt af (merkbaar)'), ('B', 'condenseren bij 100 °C (latent)'), ('C', 'water koelt af (merkbaar)'), ('D', 'stollen bij 0 °C (latent)'), ('E', 'ijs koelt af (merkbaar)'), ('Stolpunt', '0 °C, het horizontale stuk D')],
   'Horizontaal = latente warmte, schuin = merkbare warmte. Bij afkoelen staat de stof warmte af.', f_tq(False, afkoelen=True).replace('>A<', '>A stoom<').replace('>B<', '>B condenseren<').replace('>C<', '>C water<').replace('>D<', '>D stollen<').replace('>E<', '>E ijs<')),
 oef('opl_x', 0, 'Grafiek: welke stof heeft de grootste smeltwarmte?', 'Je warmt 0,20 kg van stof A en 0,20 kg van stof B gelijkmatig op.' + figuur(tq_graf([('#dc2626', [(0, 20), (5, 80), (17, 80), (23, 110)], 'A'), ('#2563eb', [(0, 10), (3, 50), (27, 50), (30, 90)], 'B')], 30, 0, 110, [0, 5, 10, 15, 20, 25, 30], [0, 20, 40, 60, 80, 100]), '') + '<ol class="deelvragen" type="a"><li>Wat is het smeltpunt van A en van B?</li><li>Welke stof heeft de grootste smeltwarmte? Leg uit met de grafiek.</li><li>Lees af hoeveel warmte A nodig heeft om te smelten. Bereken de smeltwarmte van A.</li><li>Heeft vloeibare stof A een grotere of een kleinere specifieke warmtecapaciteit dan vaste stof A? Leg uit.</li></ol>', [
   ('a', 'A: 80 °C, B: 50 °C (de hoogte van het horizontale stuk).'),
   ('b', 'B: het horizontale stuk is langer (24 kJ tegen 12 kJ) bij dezelfde massa.'),
   ('c', 'Q = 17 kJ − 5 kJ = 12 kJ. L<sub>s</sub> = Q / m = 12 000 J / 0,20 kg = 6 · 10⁴ J/kg.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 6,0 · 10⁴ J/kg'),
   ('d', 'groter: na het smelten is de lijn minder steil (6 kJ voor 30 °C, tegen 5 kJ voor 60 °C ervoor). Er is meer warmte per graad nodig.')], 'Horizontaal stuk: hoogte = smeltpunt, lengte = smeltwarmte.'),
 oef_fig('opl_x', 0, 'Tekenen: van ijsblok tot ijs op de ruit', 'Een ijsblok smelt in een pan. Het water verdampt. In de winter wordt waterdamp in de lucht meteen een laagje ijs op een koude autoruit, zonder dat er eerst water was. Schrijf boven elke pijl de naam van de faseovergang. Schrijf eronder of de stof warmte opneemt of afstaat.', f_keten(False),
   [('1', 'vast → vloeibaar: smelten, de stof neemt warmte op'), ('2', 'vloeibaar → gas: verdampen, neemt warmte op'), ('3', 'gas → vast, zonder vloeistof ertussen: desublimeren, de stof staat warmte af aan de koude ruit')],
   'Naar een toestand met meer beweging: warmte opnemen. Naar minder beweging: warmte afstaan.', f_keten(True)),
 oef('opl_x', 0, 'Welke faseovergang?', '<ol class="deelvragen" type="a"><li>Je komt in de winter binnen en je bril wordt nat en wazig.</li><li>In de winter zit er een laagje ijs op de autoruit, zonder dat het geregend heeft.</li><li>Een plas droogt op.</li><li>Kaarsvet wordt hard.</li><li>Droog ijs (vast CO₂) verdwijnt zonder vloeistof.</li></ol>', [
   ('a', 'condenseren'), ('b', 'desublimeren'), ('c', 'verdampen'), ('d', 'stollen'), ('e', 'sublimeren')], 'Kijk van welke toestand naar welke toestand.'),
 oef('opl_x', 0, 'Rekenen: ijs smelten', 'Hoeveel warmte heb je nodig om 250 g ijs van 0 °C te smelten? En om daarna het water tot 20 °C op te warmen?', [
   ('Smelten', 'Q = m · L<sub>s</sub> = 0,250 kg · 334 000 J/kg = 8,35 · 10⁴ J'), ('Opwarmen', 'Q = 4186 J/(kg·°C) · 0,250 kg · 20 °C = 2,093 · 10⁴ J'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 2,093 · 10⁴ J ≈ 2,1 · 10⁴ J'), ('Samen', '1,04 · 10⁵ J')], 'Smelten kost 4 keer meer dan opwarmen tot 20 °C.'),
 oef('opl_x', 0, 'Rekenen: water verdampen', 'Een waterkoker brengt 0,50 kg water op 100 °C. Hoeveel energie extra is nodig om al het water te laten verdampen?', [
   ('Formule', 'Q = m · L<sub>v</sub>'), ('Invullen', 'Q = m · L<sub>v</sub> = 0,50 kg · 2 257 000 J/kg = 1,129 · 10⁶ J'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,129 · 10⁶ J ≈ 1,1 · 10⁶ J')], 'Q = 1,1 · 10⁶ J.'),
 oef('opl_x', 0, 'Rekenen: ijsblokjes in je drankje', 'Je doet 40 g ijs van 0 °C in 0,30 kg cola van 25 °C (c = c water). Al het ijs smelt. Bereken de eindtemperatuur.', [
   ('Balans', '4186 J/(kg·°C) · 0,30 kg · (25 °C − t<sub>e</sub>) = 0,040 kg · 334 000 J/kg + 4186 J/(kg·°C) · 0,040 kg · t<sub>e</sub>'), ('Uitwerken', '31 395 − 1256 t<sub>e</sub> = 13 360 + 167 t<sub>e</sub>'), ('Resultaat', 't<sub>e</sub> = 18 035 / 1423 = 12,7 °C')], 't<sub>e</sub> ≈ 13 °C.')]
f_sam = '''<p><b>Merkbare warmte</b>: de temperatuur verandert. <b>Latente warmte</b>: een faseovergang, de temperatuur blijft gelijk; de afstand tussen de deeltjes verandert.</p>
<p>Warmte opnemen: <b>smelten</b>, <b>verdampen</b>, <b>sublimeren</b>. Warmte afstaan: <b>stollen</b>, <b>condenseren</b>, <b>desublimeren</b>. Op een T(Q)-grafiek: horizontaal stuk = faseovergang.</p>
<p><b>Q = m · L</b>. Water: L<sub>s</sub> = 334 kJ/kg, L<sub>v</sub> = 2257 kJ/kg. Warmtebalans: tel de latente warmte mee.</p>'''
C_f = dict(delen=[
 D4('Tijdens het smelten of koken stijgt de temperatuur niet. De energie maakt de deeltjes los van elkaar.',
   ('Kokend water', 'Je laat water koken. Het vuur blijft aan, maar de thermometer blijft op 100 °C. Waar gaat de energie naartoe?',
    [('Temperatuur', 'die blijft gelijk: de deeltjes bewegen niet sneller.'), ('Energie', 'de warmte wordt gebruikt om de deeltjes los te maken van elkaar (tegen de cohesiekracht in).'), ('Soort', 'latente warmte: het water verdampt.')]),
   [('Wat verandert er aan de deeltjes bij latente warmte?', 'De afstand tussen de deeltjes, niet hun snelheid.'), ('Hoe herken je een faseovergang op een T(Q)-grafiek?', 'Aan een horizontaal stuk.')],
   ([('Bij welke temperatuur smelt ijs?', '0 °C')], [('Schuin stuk: merkbaar of latent?', 'merkbaar'), ('Horizontaal stuk?', 'latent', 'merkbaar')], [('Latente warmte: temperatuur …', 'blijft gelijk')]),
   'Op een horizontaal stuk krijgt de stof <b>wel</b> warmte. Alleen de temperatuur verandert niet.'),
 D4('Er zijn zes faseovergangen. Naar een losser toestand neemt de stof warmte op, terug staat ze warmte af.',
   ('Zweten', 'Waarom koel je af als je zweet?',
    [('Faseovergang', 'het zweet verdampt op je huid.'), ('Warmte', 'verdampen kost veel latente warmte (L<sub>v</sub> = 2257 kJ/kg).'), ('Gevolg', 'die warmte komt uit je huid: je koelt af.')]),
   [('Waarom verbrandt stoom van 100 °C erger dan water van 100 °C?', 'Stoom condenseert op je huid en geeft dan ook nog de grote latente warmte af.'), ('Bereken de warmte die nodig is om 0,20 kg ijs van 0 °C te smelten (smeltwarmte 3,34 · 10⁵ J/kg).', 'Q = m · smeltwarmte = 0,20 kg · 3,34 · 10⁵ J/kg = 6,7 · 10⁴ J.')],
   ([('Noem de drie aggregatietoestanden.', 'vast, vloeibaar, gas')], [('Gas → vloeistof?', 'condenseren'), ('Gas → vast?', 'desublimeren', 'stollen')], [('Neemt verdampen warmte op of staat het af?', 'neemt op')]),
   '<b>Verdampen</b> neemt warmte op, ook al voelt het koud aan. Je voelt koude omdat de warmte uit je huid gaat.'),
 D4('Bij een warmtebalans met ijs tel je twee dingen: de warmte om het ijs te smelten en de warmte om het smeltwater op te warmen.',
   ('IJs in water', '20 g ijs van 0 °C in 0,20 kg water van 30 °C. Smelt al het ijs?',
    [('Smelten kost', 'Q = 0,020 kg · 334 000 J/kg = 6680 J.'), ('Water kan geven tot 0 °C', 'Q = 4186 J/(kg·°C) · 0,20 kg · 30 °C = 25 116 J.'), ('Besluit', '25 116 J > 6680 J: al het ijs smelt, en de eindtemperatuur ligt boven 0 °C.')]),
   [('Waarom kijk je eerst of al het ijs kan smelten?', 'Is er niet genoeg warmte, dan blijft er ijs over en is de eindtemperatuur 0 °C.'), ('Welke twee termen staan bij Q<sub>op</sub> van het ijs?', 'm · L<sub>s</sub> (smelten) en c · m · (t<sub>e</sub> − 0) (opwarmen).')],
   ([('Formule latente warmte?', 'Q = m · L')], [('L<sub>s</sub> van water?', '334 kJ/kg'), ('Te weinig warmte: t<sub>e</sub> = ?', '0 °C')], [('Warmtebalans = …', 'Q<sub>af</sub> = Q<sub>op</sub>')]),
   'Vergeet het <b>opwarmen van het smeltwater</b> niet: na het smelten is het ijs water van 0 °C.')],
 uitd=[('Uitdaging · Hoeveel ijs smelt er?', 'Je legt 200 g ijs van 0 °C in 0,10 kg water van 40 °C. Smelt al het ijs? Zo niet: hoeveel ijs smelt er, en wat is de eindtemperatuur?',
        [('Nodig', '0,200 · 334 000 = 66 800 J om alles te smelten'), ('Beschikbaar', '4186 · 0,10 · 40 = 16 744 J tot 0 °C'), ('Gesmolten', 'm = 16 744 / 334 000 = 0,050 kg = 50 g; t<sub>e</sub> = 0 °C')],
        '50 g ijs smelt, de eindtemperatuur is 0 °C.', 'Vergelijk eerst de warmte die het water kan geven met de warmte die nodig is om al het ijs te smelten. Beslis dan welke formule je gebruikt.'),
       ('Uitdaging · Stoom of kokend water?', 'Bereken hoeveel warmte 10 g kokend water (100 °C) afgeeft als het afkoelt tot 37 °C op je huid. Doe hetzelfde voor 10 g stoom van 100 °C. Leg het verschil uit.',
        [('Water', '4186 J/(kg·°C) · 0,010 kg · 63 °C = 2,6 · 10³ J'), ('Stoom', '0,010 kg · 2 257 000 J/kg + 2,6 · 10³ J = 2,517 · 10⁴ J'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 2,517 · 10⁴ J ≈ 2,5 · 10⁴ J'), ('Verschil', 'stoom geeft eerst zijn latente warmte af bij het condenseren: bijna 10 keer meer')],
        'Stoom geeft 10 keer meer warmte af.', 'Denk aan condenseren.'),
       ('Uitdaging · Een grafiek lezen', 'Een stof wordt gelijkmatig opgewarmd. De grafiek heeft een horizontaal stuk bij 80 °C en een tweede bij 218 °C. Het eerste stuk is korter dan het tweede. Wat gebeurt er op elk stuk? Welke latente warmte is het grootst?',
        [('80 °C', 'smelten: dat is het smeltpunt'), ('218 °C', 'verdampen: het kookpunt'), ('Grootst', 'het langste stuk kost de meeste warmte: de latente warmte van verdampen')], 'Verdampen kost meer energie dan smelten.', None)],
 begrip=[('merkbare warmte', 'warmte die de temperatuur doet veranderen'), ('latente warmte', 'warmte die een faseovergang veroorzaakt, bij gelijke temperatuur'), ('faseovergang', 'overgang tussen vast, vloeibaar en gas'),
         ('smelten / stollen', 'vast → vloeibaar / vloeibaar → vast'), ('verdampen / condenseren', 'vloeibaar → gas / gas → vloeibaar'), ('sublimeren / desublimeren', 'vast → gas / gas → vast'),
         ('smeltpunt', 'temperatuur waarbij een stof smelt'), ('L', 'latente warmte per kg: Q = m · L')])

# ================================================================== T3 H3 GASWETTEN
g_doelen = ['de gaswet bij <b>constante temperatuur</b>, bij <b>constant volume</b> en bij <b>constante druk</b> gebruiken en omvormen;', 'de grafieken van de gaswetten interpreteren;',
            'de <b>toestandsgrootheden</b> en de <b>stofhoeveelheid</b> van een ideaal gas omschrijven;', 'het verschil tussen een <b>reëel</b> en een <b>ideaal gas</b> uitleggen met condensatie;',
            'de <b>algemene gaswet</b> en de <b>ideale gaswet</b> gebruiken en omvormen;', 'het <b>molair volume</b> afleiden in normomstandigheden;', 'verschijnselen uit het dagelijks leven verklaren met het deeltjesmodel.']
g_vk = VKh('<b>Druk</b>: p = F / A, in Pa (thema 1). 1 bar = 10⁵ Pa.', '<b>Absolute temperatuur</b>: T = t + 273 (hoofdstuk 1).', 'Volume omzetten: 1 m³ = 1000 dm³ = 1000 L.',
           'Recht en omgekeerd evenredig verband.')

def phet_onderzoek(titel, url, knop, vraag, voorspel, variabelen, stappen, noteer, besluit):
    """onderzoeksfiche met een PhET-simulatie: vraag, voorspelling, variabelen, werkwijze, noteren; het besluit alleen voor de leerkracht"""
    var = ''.join(f'<li><b>{k}</b>: {v}</li>' for k, v in variabelen)
    st = ''.join(f'<li>{x}</li>' for x in stappen)
    return (f'<div style="border:2px solid #0f766e;border-radius:12px;padding:12px 16px;margin:14px 0;background:#f0fdfa">'
            f'<div style="font-weight:800;color:#0f766e;margin-bottom:6px">🔬 Onderzoek met PhET · {titel}</div>'
            f'<p><b>Onderzoeksvraag.</b> {vraag}</p><p><b>Voorspel eerst.</b> {voorspel}</p>'
            f'<ul>{var}</ul><p><b>Werkwijze</b></p><ol>{st}</ol>'
            f'<p>✍ <b>Noteer in je schrift:</b> {noteer}</p>'
            f'<p><a href="{url}" target="_blank" rel="noopener" style="display:inline-block;border:1.5px solid #0f766e;border-radius:8px;padding:6px 12px;color:#0f766e;font-weight:700;text-decoration:none">▶ {knop}</a></p></div>'
            f'<div class="edi"><div class="kop">Verwacht resultaat (alleen voor de leerkracht)</div>{besluit}</div>')
CCK = 'https://phet.colorado.edu/nl/simulations/circuit-construction-kit-dc'
GAS = 'https://phet.colorado.edu/nl/simulations/gas-properties'
g1 = f'''<p>Een gas bestaat uit deeltjes die tegen de wand botsen. Hoe vaker en hoe harder ze botsen, hoe groter de kracht op de wand, en dus de druk.</p>
{ttabel(['Constant', 'Wet', 'Verband', 'Deeltjesmodel'], [
  ['<b>T</b> (temperatuur)', '<span style="white-space:nowrap">p<sub>1</sub> · V<sub>1</sub> = p<sub>2</sub> · V<sub>2</sub></span>', 'p en V omgekeerd evenredig', 'kleiner volume → de deeltjes botsen vaker tegen de wand'],
  ['<b>V</b> (volume)', 'p<sub>1</sub> / T<sub>1</sub> = p<sub>2</sub> / T<sub>2</sub>', 'p en T recht evenredig', 'warmer → de deeltjes botsen vaker en harder'],
  ['<b>p</b> (druk)', 'V<sub>1</sub> / T<sub>1</sub> = V<sub>2</sub> / T<sub>2</sub>', 'V en T recht evenredig', 'warmer → het gas duwt de zuiger weg tot de druk weer gelijk is']])}
{grafieken('pV', 'pT', 'VT')}
<p>T staat altijd in <b>kelvin</b>. Verleng je de rechte van p(T), dan wordt p = 0 bij 0 K.</p>

<h3>Grafieken vergelijken: wat als de temperatuur of het volume verandert?</h3>
<p>Vaak staan twee grafieken op één figuur. Schrijf de wet dan zo, dat je ziet wat <b>vast</b> blijft op één grafiek.</p>
{grafieken2(tq_graf([('#2563eb', [(6, 0.333), (5, 0.4), (4, 0.5), (3, 0.667), (2.5, 0.8), (2, 1.0), (1.5, 1.333), (1.25, 1.6), (1, 2.0), (0.8, 2.5), (0.7, 2.857), (0.6, 3.333), (0.5, 4.0)], 'T₁'), ('#dc2626', [(6, 0.667), (5, 0.8), (4, 1.0), (3, 1.333), (2.5, 1.6), (2, 2.0), (1.5, 2.667), (1.25, 3.2), (1, 4.0), (0.8, 5.0), (0.7, 5.714), (0.6, 6.667), (0.5, 8.0)], 'T₂')], 6, 0, 8, [0, 1, 2, 3, 4, 5, 6], [0, 2, 4, 6, 8], 'V (L)', 'p (10⁵ Pa)'), tq_graf([('#2563eb', [(0, 0), (400, 4)], 'V₁'), ('#dc2626', [(0, 0), (400, 8)], 'V₂')], 450, 0, 8, [0, 100, 200, 300, 400], [0, 2, 4, 6, 8], 'T (K)', 'p (10⁵ Pa)'))}
{kader('Zo lees je de grafieken', '<p><b>p(V) bij constante temperatuur</b>: p · V = n · R · T. Op één kromme is p · V overal even groot. Bij een <b>hogere temperatuur</b> is p · V groter: de kromme ligt <b>verder van de assen</b>. Links: T₂ is hoger dan T₁.</p><p><b>p(T) bij constant volume</b>: p = (n · R / V) · T. Dat is een rechte door de oorsprong. Hoe <b>kleiner het volume</b>, hoe <b>steiler</b> de rechte. Rechts: V₂ is kleiner dan V₁.</p><p><b>V(T) bij constante druk</b>: V = (n · R / p) · T. Hoe <b>kleiner de druk</b>, hoe steiler de rechte.</p><p>Meer gas (grotere n) werkt zoals een hogere temperatuur: p · V wordt groter.</p>')}
{tool('warmte-gassen.html#g1', 'Duw de zuiger in en warm het gas op in de tool')}
{phet_onderzoek('de wet van Boyle', GAS, 'Open de PhET-simulatie Eigenschappen van gassen',
  'Hoe hangt de druk van een gas af van het volume, als de temperatuur gelijk blijft?',
  'Wat gebeurt er met de druk als je het volume halveert? Schrijf je voorspelling op.',
  [('Verander', 'het volume (schuif de wand van de doos)'), ('Meet', 'de druk'), ('Hou gelijk', 'de temperatuur en het aantal deeltjes: kies bij <i>Constante parameter</i> de temperatuur')],
  ['Kies het scherm <i>Ideaal</i>. Pomp ongeveer 100 deeltjes in de doos.', 'Zet de breedte aan, zodat je het volume kan aflezen.', 'Lees de druk af bij 5 verschillende breedtes. Wacht telkens tot de druk niet meer verandert.', 'Bereken telkens p · V.'],
  'een tabel met V, p en p · V. Klopt je voorspelling? Wat blijft er gelijk?',
  '<p>Halveer je het volume, dan verdubbelt de druk. Het product p · V blijft (ongeveer) gelijk: p en V zijn <b>omgekeerd evenredig</b>. De deeltjes botsen vaker tegen de wand, omdat ze minder ruimte hebben. Typische fout: de temperatuur niet constant houden.</p>')}'''
g2 = f'''{kader('Algemene gaswet', '<p>Voor een vaste hoeveelheid gas: p<sub>1</sub> · V<sub>1</sub> / T<sub>1</sub> = p<sub>2</sub> · V<sub>2</sub> / T<sub>2</sub></p><p>p, V en T zijn de <b>toestandsgrootheden</b>.</p>')}
{kader('Ideale gaswet', '<p>p · V = n · R · T&emsp;&emsp;R = 8,31 J/(mol · K)</p><p>p in Pa, V in m³, n (stofhoeveelheid) in mol, T in K.</p><p>Omvormen: p = n · R · T / V&emsp;&emsp;V = n · R · T / p&emsp;&emsp;n = p · V / (R · T)&emsp;&emsp;T = p · V / (n · R)</p>')}
{kader('Ideaal en reëel gas', '<p>Een <b>ideaal gas</b> is een model: de deeltjes hebben geen eigen volume en trekken elkaar niet aan. Het kan dus nooit condenseren. Een <b>reëel gas</b> condenseert bij lage temperatuur of hoge druk, want dan trekken de deeltjes elkaar wel aan.</p>')}
<p><b>Normomstandigheden</b>: 0 °C (273 K) en 1013 hPa = 1,013 · 10⁵ Pa. Dan neemt 1 mol gas V = n · R · T / p = 1 · 8,31 · 273 / 101 325 = 0,0224 m³ = <b>22,4 L</b> in: het <b>molair volume</b>.</p>
{tool('warmte-gassen.html#g4', 'Reken met de ideale gaswet in de tool')}'''
g_oef = [
 oef_fig('opl_x', 0, 'Tekenen: de kracht van het gas op de zuiger', 'In een cilinder zit gas met een druk van 1,2 · 10⁵ Pa. De zuiger heeft een oppervlakte van 1,0 · 10⁻³ m².<ol class="deelvragen" type="a"><li>Bereken de kracht van het gas op de zuiger.</li><li>Teken die kracht. Schaal: 1 hokje ≙ 20 N. Begin in de stip.</li><li>Teken in de doos hoe de deeltjes zitten als je het volume halveert bij constante temperatuur. Hoe groot wordt de druk?</li></ol>', f_zuiger(False),
   [('a', 'F = p · A = 1,2 · 10⁵ Pa · 1,0 · 10⁻³ m² = 120 N'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,2 · 10² N'), ('b', '120 N : 20 N = 6 hokjes, naar rechts, vanuit de stip op de zuiger'), ('c', 'evenveel deeltjes in de halve ruimte; p<sub>2</sub> = 2,4 · 10⁵ Pa')],
   'Het gas duwt met 120 N op de zuiger.', f_zuiger(True)),
 oef_opl('Tekenen: deeltjesmodel bij opwarmen', 'Een gesloten fles met lucht wordt opgewarmd in de zon. Teken de deeltjes vóór en na het opwarmen, met snelheidspijlen. Leg uit waarom de druk stijgt.',
   [('Vóór', 'deeltjes met korte pijlen'), ('Na', 'evenveel deeltjes, op dezelfde ruimte, met langere pijlen'), ('Druk', 'de deeltjes botsen vaker en harder tegen de wand')], 'V constant: p stijgt met T.',
   svg(''.join(f'<rect x="{x0}" y="20" width="240" height="160" rx="8" fill="#f8fafc" stroke="#475569" stroke-width="2"/>' for x0 in (20, 320))
       + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{BL}"/>' + pijl(x, y, x + L * math.cos(a), y + L * math.sin(a), RD, 2.5)
                 for x0, L in ((20, 18), (320, 40)) for (x, y, a) in [(x0 + 40, 50, 0.3), (x0 + 120, 60, 2.5), (x0 + 190, 50, 1.9), (x0 + 60, 120, -1.2), (x0 + 130, 130, 0.9), (x0 + 200, 140, 3.6)])
       + t(140, 200, 'vóór', INK, size=13) + t(440, 200, 'na opwarmen', INK, size=13), 580, 210)),
 oef('opl_x', 0, 'Constante temperatuur', 'Een fietspomp bevat 0,50 L lucht bij 1,0 · 10⁵ Pa. Je duwt de zuiger in tot 0,20 L. De temperatuur blijft gelijk. Bereken de druk.', [
   ('Wet', 'p<sub>1</sub> · V<sub>1</sub> = p<sub>2</sub> · V<sub>2</sub> → p<sub>2</sub> = p<sub>1</sub> · V<sub>1</sub> / V<sub>2</sub>'), ('Invullen', 'p<sub>2</sub> = 1,0 · 10⁵ Pa · 0,50 L / 0,20 L = 2,5 · 10⁵ Pa'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 2,5 · 10⁵ Pa')], 'p<sub>2</sub> = 2,5 · 10⁵ Pa (V mag in L, want het valt weg).'),
 oef('opl_x', 0, 'Constant volume', 'Een spuitbus heeft bij 20 °C een druk van 3,0 · 10⁵ Pa. Iemand gooit hem in een vuur: 400 °C. Bereken de druk. Waarom staat er "niet verbranden" op?', [
   ('Kelvin', 'T<sub>1</sub> = 293 K, T<sub>2</sub> = 673 K'), ('Wet', 'p<sub>2</sub> = p<sub>1</sub> · T<sub>2</sub> / T<sub>1</sub> = 3,0 · 10⁵ Pa · 673 K / 293 K = 6,891 · 10⁵ Pa'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 6,891 · 10⁵ Pa ≈ 6,9 · 10⁵ Pa'), ('Gevaar', 'de druk verdubbelt meer dan: de bus kan ontploffen')],
   'p<sub>2</sub> = 6,9 · 10⁵ Pa.'),
 oef('opl_x', 0, 'Constante druk', 'Een ballon heeft bij 22 °C een volume van 3,0 L. Je legt hem in de diepvries (−18 °C). Bereken het nieuwe volume.', [
   ('Kelvin', 'T<sub>1</sub> = 295 K, T<sub>2</sub> = 255 K'), ('Wet', 'V<sub>2</sub> = V<sub>1</sub> · T<sub>2</sub> / T<sub>1</sub> = 3,0 L · 255 K / 295 K = 2,593 L'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 2,593 L ≈ 2,6 L')], 'De ballon krimpt tot 2,6 L.'),
 oef('opl_x', 0, 'Grafiek: welke kromme hoort bij de hoogste temperatuur?', 'Je ziet de p(V)-grafiek (druk en volume) van dezelfde hoeveelheid gas bij twee temperaturen.' + figuur(tq_graf([('#2563eb', [(6, 0.667), (5, 0.8), (4, 1.0), (3, 1.333), (2.5, 1.6), (2, 2.0), (1.5, 2.667), (1.25, 3.2), (1, 4.0), (0.8, 5.0), (0.7, 5.714), (0.6, 6.667), (0.5, 8.0)], 'A'), ('#dc2626', [(6, 1.0), (5, 1.2), (4, 1.5), (3, 2.0), (2.5, 2.4), (2, 3.0), (1.5, 4.0), (1.25, 4.8), (1, 6.0), (0.8, 7.5)], 'B')], 6, 0, 8, [0, 1, 2, 3, 4, 5, 6], [0, 2, 4, 6, 8], 'V (L)', 'p (10⁵ Pa)'), '') + '<ol class="deelvragen" type="a"><li>Lees bij elke kromme twee punten af. Bereken telkens het product van de druk en het volume. Wat stel je vast?</li><li>Bij welke kromme is de temperatuur het hoogst? Leg uit.</li><li>Kromme A hoort bij 300 K. Bereken de temperatuur van kromme B.</li></ol>', [
   ('a', 'A: (2 L; 2 · 10⁵ Pa) en (4 L; 1 · 10⁵ Pa) → het product p · V is 4 (10⁵ Pa · L). B: (2 L; 3 · 10⁵ Pa) en (3 L; 2 · 10⁵ Pa) → het product p · V is 6. Op één kromme is p · V constant.'),
   ('b', 'B: p · V = n · R · T is groter, en n is gelijk. B ligt verder van de assen.'),
   ('c', 'T is evenredig met p · V: T<sub>B</sub> = 300 K · 6 / 4 = 450 K.')], 'Hogere temperatuur: de kromme ligt verder van de assen.'),
 oef('opl_x', 0, 'Grafiek: welk volume is het kleinst?', 'In twee gesloten vaten zit evenveel gas. Je verwarmt ze en meet de druk.' + figuur(tq_graf([('#2563eb', [(0, 0), (400, 3)], 'vat 1'), ('#dc2626', [(0, 0), (400, 6)], 'vat 2')], 450, 0, 8, [0, 100, 200, 300, 400], [0, 2, 4, 6, 8], 'T (K)', 'p (10⁵ Pa)'), '') + '<ol class="deelvragen" type="a"><li>Waarom gaan beide rechten door de oorsprong?</li><li>Welk vat heeft het kleinste volume? Leg uit met het deeltjesmodel.</li><li>Hoeveel keer is het volume van vat 1 groter dan dat van vat 2?</li><li>Teken (in gedachten) de rechte voor vat 2 als je er dubbel zoveel gas in doet. Is ze steiler of minder steil?</li></ol>', [
   ('a', 'bij constant volume zijn p en T recht evenredig (T in kelvin): bij 0 K is de druk 0.'),
   ('b', 'vat 2: bij dezelfde temperatuur is de druk groter. Evenveel deeltjes in een kleinere ruimte botsen vaker tegen de wand.'),
   ('c', 'bij 400 K: 3 · 10⁵ Pa tegen 6 · 10⁵ Pa. p is omgekeerd evenredig met V: V<sub>1</sub> = 2 · V<sub>2</sub>.'),
   ('d', 'steiler: p = (n · R / V) · T, dus dubbele n geeft een dubbele helling.')], 'Bij constant volume: kleiner volume of meer gas = steilere rechte.'),
 oef('opl_x', 0, 'Ideale gaswet', 'Hoeveel mol lucht zit er in een klaslokaal van 200 m³ bij 20 °C en 1,0 · 10⁵ Pa?', [
   ('Formule', 'n = p · V / (R · T)'), ('Invullen', 'n = p · V / (R · T) = 1,0 · 10⁵ Pa · 200 m³ / (8,31 J/(mol·K) · 293 K) = 8214 mol'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 8214 mol ≈ 8,2 · 10³ mol')], 'Ongeveer 8,2 · 10³ mol lucht.')]
g_sam = '''<p>T constant: <b>p<sub>1</sub> · V<sub>1</sub> = p<sub>2</sub> · V<sub>2</sub></b> (omgekeerd evenredig). V constant: <b>p<sub>1</sub> / T<sub>1</sub> = p<sub>2</sub> / T<sub>2</sub></b>. p constant: <b>V<sub>1</sub> / T<sub>1</sub> = V<sub>2</sub> / T<sub>2</sub></b>. T altijd in kelvin.</p>
<p><b>Algemene gaswet</b>: p<sub>1</sub> · V<sub>1</sub> / T<sub>1</sub> = p<sub>2</sub> · V<sub>2</sub> / T<sub>2</sub>. <b>Ideale gaswet</b>: p · V = n · R · T, R = 8,31 J/(mol · K).</p>
<p><b>Ideaal gas</b>: model, deeltjes zonder volume en zonder aantrekking, condenseert nooit. <b>Reëel gas</b> condenseert. <b>Molair volume</b> in normomstandigheden: 22,4 L/mol.</p>'''
C_g = dict(delen=[
 D4('De deeltjes van een gas botsen tegen de wand en oefenen zo een kracht uit op de wand. Kleiner volume of hogere temperatuur betekent meer botsingen, dus een grotere druk.',
   ('Een fietsband in de zon', 'Een fietsband staat op 3,0 · 10⁵ Pa bij 17 °C. In de zon wordt hij 47 °C. Hoe groot wordt de druk (het volume blijft gelijk)?',
    [('Welke wet?', 'V constant: p<sub>1</sub> / T<sub>1</sub> = p<sub>2</sub> / T<sub>2</sub>.'), ('Kelvin', 'T<sub>1</sub> = 290 K, T<sub>2</sub> = 320 K, want de wet werkt alleen in kelvin.'), ('Rekenen', 'p<sub>2</sub> = 3,0 · 10⁵ Pa · 320 K / 290 K = 3,31 · 10⁵ Pa.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 3,31 · 10⁵ Pa ≈ 3,3 · 10⁵ Pa')]),
   [('Waarom moet T in kelvin?', 'p en T zijn alleen recht evenredig vanaf het absolute nulpunt. In °C kan je delen door 0 of door een negatief getal.'), ('Een gas heeft bij constante temperatuur een volume van 6,0 L en een druk van 1,0 · 10⁵ Pa. Je drukt het samen tot 2,0 L. Bereken de nieuwe druk.', 'p<sub>1</sub> · V<sub>1</sub> = p<sub>2</sub> · V<sub>2</sub>, dus p<sub>2</sub> = 1,0 · 10⁵ Pa · 6,0 L / 2,0 L = 3,0 · 10⁵ Pa.')],
   ([('Formule van druk?', 'p = F / A')], [('Volume halveren bij constante T: druk?', 'verdubbelt'), ('20 °C in K?', '293 K')], [('p en V: recht of omgekeerd evenredig?', 'omgekeerd')]),
   'Reken <b>altijd in kelvin</b>. Bij 20 °C → 40 °C verdubbelt de druk <b>niet</b>: 293 K → 313 K.'),
 D4('De algemene gaswet combineert de drie wetten. De ideale gaswet verbindt ook het aantal mol.',
   ('Een gasfles', 'Een fles van 0,010 m³ bevat helium bij 2,0 · 10⁶ Pa en 20 °C. Hoeveel mol helium zit erin?',
    [('Formule', 'p · V = n · R · T → n = p · V / (R · T).'), ('SI', 'p in Pa, V in m³, T = 293 K.'), ('Rekenen', 'n = 2,0 · 10⁶ Pa · 0,010 m³ / (8,31 J/(mol·K) · 293 K) = 8,214 mol.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 8,214 mol ≈ 8,2 mol')]),
   [('Waarom kan een ideaal gas niet condenseren?', 'De deeltjes trekken elkaar niet aan in het model.'), ('Bereken het volume van 2,0 mol gas bij 0 °C en 1,013 · 10⁵ Pa.', 'T = 273 K. V = n · R · T / p = 2,0 mol · 8,31 J/(mol·K) · 273 K / 1,013 · 10⁵ Pa = 4,5 · 10⁻² m³ = 45 L.')],
   ([('Eenheid van stofhoeveelheid?', 'mol')], [('R = …', '8,31 J/(mol · K)'), ('V in de ideale gaswet in …?', 'm³', 'L')], [('Noem de drie toestandsgrootheden.', 'p, V, T')]),
   'In de <b>ideale gaswet</b> moet alles in SI: V in <b>m³</b>, niet in L.')],
 uitd=[('Uitdaging · Een ballon stijgt', 'Een weerballon bevat 5,0 m³ helium bij 1,0 · 10⁵ Pa en 20 °C. Op 10 km hoogte is de druk 2,6 · 10⁴ Pa en de temperatuur −50 °C. Bereken het volume. Waarom is de ballon bij de start niet helemaal opgeblazen?',
        [('Kelvin', 'T<sub>1</sub> = 293 K, T<sub>2</sub> = 223 K'), ('Algemene gaswet', 'V<sub>2</sub> = p<sub>1</sub> · V<sub>1</sub> · T<sub>2</sub> / (T<sub>1</sub> · p<sub>2</sub>) = 1,0 · 10⁵ Pa · 5,0 m³ · 223 K / (293 K · 2,6 · 10⁴ Pa) = 14,64 m³'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 14,64 m³ ≈ 15 m³'), ('Waarom', 'het volume wordt 3 keer zo groot: anders scheurt de ballon')],
        'V ≈ 15 m³.', 'Noteer de gegevens in twee kolommen (toestand 1 en 2). Zet T om naar kelvin. Kies de algemene gaswet, want p, V en T veranderen alle drie.'),
       ('Uitdaging · Duiken', 'Een duiker ademt op 20 m diepte lucht in bij 3,0 · 10⁵ Pa. Zijn longen bevatten dan 4,0 L. Hij stijgt zonder uit te ademen naar het oppervlak (1,0 · 10⁵ Pa). Wat gebeurt er met het volume? Waarom is dat gevaarlijk?',
        [('Wet', 'T constant: V<sub>2</sub> = p<sub>1</sub> · V<sub>1</sub> / p<sub>2</sub> = 3,0 · 10⁵ Pa · 4,0 L / 1,0 · 10⁵ Pa = 12 L'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 12 L'), ('Gevaar', 'de longen kunnen zo ver niet uitzetten: ze kunnen scheuren')], 'Uitademen tijdens het stijgen!', 'Welke grootheid blijft constant?'),
       ('Uitdaging · Molair volume', 'Toon met de ideale gaswet aan dat 1 mol gas bij 20 °C en 1,0 · 10⁵ Pa ongeveer 24 L inneemt. Waarom is dat meer dan 22,4 L?',
        [('Rekenen', 'V = n · R · T / p = 1 mol · 8,31 J/(mol·K) · 293 K / 1,0 · 10⁵ Pa = 0,02435 m³ = 24 L'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,02435 m³ ≈ 0,024 m³'), ('Waarom', 'hogere temperatuur (en iets lagere druk) dan in normomstandigheden: het gas zet uit')], 'Ongeveer 24 L.', None)],
 begrip=[('toestandsgrootheden', 'druk p, volume V en temperatuur T van een gas'), ('stofhoeveelheid n', 'hoeveelheid gas in mol'), ('algemene gaswet', 'p<sub>1</sub> · V<sub>1</sub> / T<sub>1</sub> = p<sub>2</sub> · V<sub>2</sub> / T<sub>2</sub>'),
         ('ideale gaswet', 'p · V = n · R · T'), ('ideaal gas', 'model: deeltjes zonder volume en zonder aantrekking'), ('reëel gas', 'echt gas; condenseert bij lage T of hoge p'),
         ('normomstandigheden', '0 °C en 101 325 Pa'), ('molair volume', 'volume van 1 mol gas: 22,4 L in normomstandigheden')])

# ================================================================== T4 H1-H2 LADING, SPANNING, STROOM
l_doelen = ['kenmerken van <b>positieve</b> en <b>negatieve ladingen</b> herkennen; de eenheid van lading is de <b>coulomb</b>;', 'het verschil tussen een <b>geleider</b> en een <b>isolator</b> toelichten, ook met een tekening, en koppelen aan de chemie;',
            '<b>spanning</b> toelichten als energie per lading en de werking van een <b>gelijkspanningsbron</b> beschrijven;',
            '<b>stroom</b> beschrijven als lading in beweging, met de <b>conventionele</b> en de <b>werkelijke stroomzin</b>;', 'de <b>stroomsterkte</b> toelichten, de formule gebruiken en omvormen.']
l_vk = VKh('De bouw van een atoom: <b>protonen</b> (+) in de kern, <b>elektronen</b> (−) eromheen (chemie).', 'De <b>metaalbinding</b>: metalen hebben <b>vrije elektronen</b> (chemie).',
           '<b>Energie</b> in joule (thema 2).', 'Wetenschappelijke notatie: 1,6 · 10⁻¹⁹.')
l1 = f'''{kader('Positieve en negatieve lading', '<ul><li>Een voorwerp met een <b>teveel</b> aan elektronen is <b>negatief</b> geladen, met een <b>tekort</b> is het <b>positief</b>.</li><li>Gelijke ladingen <b>stoten af</b>, ongelijke ladingen <b>trekken aan</b>.</li><li>Alleen <b>elektronen</b> verplaatsen; de protonen zitten vast in de kern.</li><li>Lading Q in <b>coulomb (C)</b>. Eén elektron: −1,6 · 10⁻¹⁹ C.</li></ul>')}
{figuur(f_ballon(True), 'Je wrijft een ballon over je trui. Elektronen gaan van de trui naar de ballon: de ballon wordt negatief, de trui positief.')}
{tool('elektriciteit.html#e1', 'Wrijf de ballon in de tool')}'''
l2 = f'''{ttabel(['', 'Geleider', 'Isolator'], [['elektronen', '<b>vrije elektronen</b> kunnen door het hele voorwerp bewegen', 'alle elektronen zitten <b>vast</b> in hun atomen of moleculen'],
  ['voorbeelden', 'metalen (koper, aluminium), grafiet', 'plastic, glas, rubber, hout, lucht'], ['link met chemie', '<b>metaalbinding</b>: vrije elektronen', 'atoombinding: elektronen gedeeld tussen twee atomen']])}
<p>Breng je een negatieve staaf bij een <b>metalen bol</b>, dan duwt ze de vrije elektronen naar de andere kant. De kant bij de staaf wordt positief: de bol wordt aangetrokken. Bij een <b>plastic bol</b> kunnen de elektronen niet weg. Toch wordt ook een isolator aangetrokken, maar zwakker: in elk atoom of molecule verschuiven de elektronen een klein beetje naar de andere kant. Dat heet <b>polarisatie</b>. De kant bij de staaf wordt een beetje positief. Zo trekt een geladen ballon de muur aan, en een geladen kam papiersnippers.</p>
{tool('elektriciteit.html#e2', 'Breng een geladen staaf bij een bol in de tool')}'''
l3 = f'''{kader('Elektrische spanning U', '<p>De <b>energie</b> die een spanningsbron aan elke coulomb lading meegeeft.</p><p>U = E / Q&emsp;&emsp;E = U · Q&emsp;&emsp;Q = E / U</p><p>Eenheid: <b>volt (V)</b>, 1 V = 1 J/C.</p>')}
<p>Een batterij is een <b>gelijkspanningsbron</b>: ze zet chemische energie om in elektrische energie. Ze heeft een vaste <b>pluspool</b> en <b>minpool</b>, dus de ladingen stromen altijd in dezelfde richting.</p>
{ttabel(['Bron', 'AA-batterij', 'platte batterij', 'autobatterij', 'stopcontact'], [['Spanning', '1,5 V', '4,5 V', '12 V', '230 V']])}
{tool('elektriciteit.html#e3', 'Reken met spanning in de tool')}'''
l4 = f'''{kader('Stroom en stroomsterkte', '<p><b>Elektrische stroom</b> is lading in beweging.</p><p><b>Stroomsterkte I</b>: de lading die per seconde door een doorsnede van de geleider stroomt.</p><p>I = Q / Δt&emsp;&emsp;Q = I · Δt&emsp;&emsp;Δt = Q / I</p><p>Eenheid: <b>ampère (A)</b>, 1 A = 1 C/s.</p>')}
{kader('Stroomzin', '<ul><li><b>Werkelijke stroomzin</b>: de elektronen bewegen van de <b>min</b>pool naar de <b>plus</b>pool.</li><li><b>Conventionele stroomzin</b>: afgesproken van <b>plus naar min</b>. Die gebruik je in schema’s.</li></ul>')}
{tool('elektriciteit.html#e4', 'Bekijk de stroomzin in de tool')}'''
def f_kring_pijlen(opl=False, w=560, h=240):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + lijnx(80, 40, 480, 40) + lijnx(480, 40, 480, 200) + lijnx(480, 200, 80, 200) + lijnx(80, 200, 80, 40)
    o += '<rect x="70" y="105" width="20" height="30" fill="#fff"/>' + bron(80, 120) + '<rect x="260" y="30" width="60" height="20" fill="#fff"/>' + weerst(290, 40, 'lamp')
    if opl:
        o += pijl(140, 40, 220, 40, RD) + pijl(480, 80, 480, 160, RD) + pijl(300, 200, 220, 200, RD) + t(180, 30, 'I (conventioneel)', RD, 'middle', 12)
        o += pijl(220, 220, 300, 220, BL) + pijl(500, 160, 500, 80, BL) + t(260, 236, 'elektronen', BL, 'middle', 12)
    return svg(o, w, h)
l_oef = [
 oef_fig('opl_x', 0, 'Tekenen: glas en zijde', 'Je wrijft een glazen staaf met een zijden doek. Er gaan 8 elektronen van het glas naar de zijde. Teken de overtollige ladingen op de staaf en op de doek. Welk voorwerp is positief?', f_glas(False),
   [('Glas', 'verliest 8 elektronen: 8 keer +, het glas is positief'), ('Zijde', 'krijgt 8 elektronen: 8 keer −')], 'Samen blijft de lading 0: de elektronen gaan alleen over van het ene voorwerp naar het andere.', f_glas(True)),
 oef_fig('opl_x', 0, 'Tekenen: de stroomzin', 'Teken met rode pijlen de conventionele stroomzin en met blauwe pijlen de bewegingsrichting van de elektronen.', f_kring_pijlen(False),
   [('Conventioneel', 'van de pluspool door de lamp naar de minpool'), ('Elektronen', 'omgekeerd: van de minpool naar de pluspool')], 'Twee tegengestelde zinnen.', f_kring_pijlen(True)),
 oef('opl_x', 0, 'Geleider of isolator?', 'Leg uit met de elektronen.<ol class="deelvragen" type="a"><li>een koperdraad</li><li>de plastic mantel rond de draad</li><li>een potloodstift (grafiet)</li></ol>', [
   ('a', 'geleider: metaalbinding, vrije elektronen'), ('b', 'isolator: elektronen zitten vast'), ('c', 'geleider: grafiet heeft vrije elektronen')], 'Vrije elektronen = geleider.'),
 oef('opl_x', 0, 'Rekenen: spanning', 'Een batterij van 9,0 V laat 50 C lading door de kring stromen. Hoeveel energie geeft ze af?', [('Formule', 'E = U · Q'), ('Invullen', 'E = U · Q = 9,0 V · 50 C = 450 J'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 4,5 · 10² J')], 'E = 4,5 · 10² J.'),
 oef('opl_x', 0, 'Rekenen: stroomsterkte', '<ol class="deelvragen" type="a"><li>Door een lamp stroomt 120 C in 2,0 minuten. Bereken de stroomsterkte.</li><li>Een gsm laadt 1,5 uur met 2,0 A. Hoeveel lading stroomt er?</li></ol>', [
   ('a', 'I = Q / Δt = 120 C / 120 s = 1,0 A'), ('b', 'Q = I · Δt = 2,0 A · 5400 s = 1,08 · 10⁴ C'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,08 · 10⁴ C ≈ 1,1 · 10⁴ C')], 'Zet de tijd altijd om naar seconden.'),
 oef('opl_x', 0, 'Redeneren: aantrekken', 'Een negatief geladen kam trekt kleine papiersnippers aan, hoewel die neutraal zijn. Leg uit.', [
   ('Papier', 'In het papier verschuiven de elektronen een beetje weg van de kam.'), ('Gevolg', 'De kant bij de kam wordt een beetje positief: + en − trekken aan.')], 'De kam trekt de positieve kant van het papier aan.')]
l_sam = '''<p><b>Teveel</b> elektronen: negatief; <b>tekort</b>: positief. Gelijke ladingen stoten af, ongelijke trekken aan. Lading Q in coulomb; elektron: −1,6 · 10⁻¹⁹ C.</p>
<p><b>Geleider</b>: vrije elektronen (metaalbinding). <b>Isolator</b>: elektronen zitten vast.</p>
<p><b>Spanning</b> U = E / Q, in volt (1 V = 1 J/C). Een gelijkspanningsbron heeft een vaste plus- en minpool.</p>
<p><b>Stroomsterkte</b> I = Q / Δt, in ampère (1 A = 1 C/s). Conventionele stroomzin: van + naar −. Elektronen: van − naar +.</p>'''
C_l = dict(delen=[
 D4('Alleen elektronen kunnen van het ene voorwerp naar het andere gaan. Wie elektronen krijgt, wordt negatief; wie ze verliest, positief.',
   ('Een kam door je haar', 'Na het kammen is de kam negatief. Wat is je haar?',
    [('Welke deeltjes?', 'alleen elektronen verplaatsen, want protonen zitten vast in de kern.'), ('Kam', 'kreeg elektronen: een teveel, dus negatief.'), ('Haar', 'verloor elektronen: tekort, dus positief.')]),
   [('Waarom kunnen protonen niet van voorwerp wisselen?', 'Ze zitten vast in de atoomkern.'), ('Waarom gaan je haren na het kammen uit elkaar staan?', 'Ze zijn allemaal positief: gelijke ladingen stoten af.')],
   ([('Lading van een elektron: + of −?', '−')], [('Teveel elektronen: …', 'negatief'), ('Eenheid van lading?', 'coulomb (C)', 'ampère')], [('Twee positieve ballonnen: aantrekken of afstoten?', 'afstoten')]),
   'Een positief voorwerp heeft <b>niet</b> meer protonen gekregen. Het heeft <b>elektronen verloren</b>.'),
 D4('In een geleider kunnen elektronen vrij bewegen, in een isolator niet. Dat komt door de binding tussen de atomen.',
   ('Een metalen bol', 'Je brengt een negatieve staaf bij een neutrale metalen bol. Wat gebeuren er met de elektronen?',
    [('Vrij', 'in metaal zijn er vrije elektronen, want het heeft een metaalbinding.'), ('Afstoten', 'de negatieve staaf duwt ze naar de verste kant van de bol.'), ('Gevolg', 'de kant bij de staaf wordt positief: de bol wordt aangetrokken.')]),
   [('Waarom geleidt een plastic lat geen stroom?', 'Alle elektronen zitten vast in de moleculen: er zijn geen vrije elektronen.'), ('Welke chemische binding zorgt voor vrije elektronen?', 'De metaalbinding.')],
   ([('Noem een metaal.', 'koper, aluminium, ijzer')], [('Rubber: geleider of isolator?', 'isolator'), ('Vrije elektronen in …?', 'een geleider')], [('Link met chemie?', 'metaalbinding')])),
 D4('Spanning zegt hoeveel energie elke coulomb lading meekrijgt van de bron.',
   ('Een autobatterij', 'Een autobatterij van 12 V laat 200 C lading door de startmotor gaan. Hoeveel energie levert ze?',
    [('Betekenis', '12 V = 12 J per coulomb.'), ('Formule', 'E = U · Q.'), ('Rekenen', 'E = U · Q = 12 V · 200 C = 2400 J.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 2,4 · 10³ J')]),
   [('Wat betekent "1,5 V" op een batterij?', 'Elke coulomb lading krijgt 1,5 J energie mee.'), ('Een batterij van 9,0 V verplaatst een lading van 2,0 C. Hoeveel energie levert ze?', 'E = U · Q = 9,0 V · 2,0 C = 18 J.')],
   ([('Eenheid van energie?', 'joule')], [('1 V = …', '1 J/C'), ('Spanning stopcontact?', '230 V')], [('U = …', 'E / Q')]),
   '<b>Spanning</b> is geen stroom. Een batterij die niet aangesloten is, heeft spanning, maar er loopt geen stroom.'),
 D4('Stroom is lading die beweegt. De stroomsterkte zegt hoeveel coulomb per seconde voorbijkomt.',
   ('Een lamp', 'Door een lamp stroomt in 1 minuut 30 C. Bereken de stroomsterkte.',
    [('SI', 'Δt = 60 s, want 1 A = 1 C/s.'), ('Formule', 'I = Q / Δt.'), ('Rekenen', 'I = Q / Δt = 30 C / 60 s = 0,5 A.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,50 A')]),
   [('Waarom loopt de conventionele stroomzin tegengesteld aan de elektronen?', 'Men sprak de stroomzin af vóór men wist dat elektronen bewegen. De afspraak bleef.'), ('Door een lamp loopt 0,25 A. Bereken de lading die er in 2,0 min door stroomt.', 'Δt = 120 s. Q = I · Δt = 0,25 A · 120 s = 30 C.')],
   ([('Wat beweegt in een koperdraad?', 'de vrije elektronen')], [('Conventionele zin: van … naar …', '+ naar −', '− naar +'), ('I = …', 'Q / Δt')], [('Eenheid stroomsterkte?', 'ampère (A)')]),
   'Zet de tijd om naar <b>seconden</b>: 1 min = 60 s, 1 h = 3600 s.')],
 uitd=[('Uitdaging · De batterij van je gsm', 'Een gsm-batterij van 3,7 V is vol na 2,0 h laden met 1,5 A. Hoeveel lading is opgeslagen? Hoeveel elektronen zijn dat? Hoeveel energie bevat de batterij, in J en in Wh? Je gsm verbruikt gemiddeld 0,60 W: hoe lang gaat de batterij mee?',
        [('Lading', 'Q = I · Δt = 1,5 A · 7200 s = 1,08 · 10⁴ C (eerst 2,0 h = 7200 s).'), ('Elektronen', 'N = Q / e = 1,08 · 10⁴ C / 1,6 · 10⁻¹⁹ C = 6,8 · 10²² elektronen.'),
         ('Energie', 'E = Q · U = 1,08 · 10⁴ C · 3,7 V = 4,0 · 10⁴ J = 11 Wh.'), ('Duur', 'Δt = E / P = 4,0 · 10⁴ J / 0,60 W = 6,667 · 10⁴ s ≈ 18,5 h (thema 2: vermogen).'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 6,667 · 10⁴ s ≈ 6,7 · 10⁴ s')],
        'Ongeveer 6,8 · 10²² elektronen, 4,0 · 10⁴ J (11 Wh), goed voor ongeveer 18,5 uur.', 'Zet eerst de tijd om naar seconden. Stroomsterkte is lading per seconde, spanning is energie per coulomb en vermogen is energie per seconde. Werk die drie stappen na elkaar af.'),
       ('Uitdaging · Batterijen vergelijken', 'Een AA-batterij (1,5 V) kan 2,5 · 10³ C leveren, een platte batterij (4,5 V) 4,0 · 10³ C. Welke bevat de meeste energie? Hoe lang kan de AA-batterij een lampje van 0,20 A laten branden?',
        [('AA', 'E = U · Q = 1,5 V · 2,5 · 10³ C = 3,8 · 10³ J'), ('Plat', 'E = 4,5 V · 4,0 · 10³ C = 1,8 · 10⁴ J: meer energie'), ('Tijd', 'Δt = Q / I = 2,5 · 10³ C / 0,20 A = 1,25 · 10⁴ s ≈ 3,5 h'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,25 · 10⁴ s ≈ 1,2 · 10⁴ s')],
        'De platte batterij bevat meer energie; de AA-batterij brandt 3,5 h.', 'Gebruik de formules van de spanning en de stroomsterkte.'),
       ('Uitdaging · Bliksem', 'Bij een bliksem stroomt 20 C lading in 0,0010 s, bij een spanning van 1,0 · 10⁸ V. Bereken de stroomsterkte en de energie. Waarom is een bliksem gevaarlijk?',
        [('I', 'I = Q / Δt = 20 C / 0,0010 s = 2,0 · 10⁴ A'), ('E', 'E = U · Q = 1,0 · 10⁸ V · 20 C = 2 · 10⁹ J'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 2,0 · 10⁹ J'), ('Gevaar', 'een enorme stroom en energie in heel korte tijd')], 'I = 2,0 · 10⁴ A; E = 2,0 · 10⁹ J.', None)],
 begrip=[('lading Q', 'in coulomb (C); elektron −1,6 · 10⁻¹⁹ C'), ('negatief geladen', 'teveel aan elektronen'), ('positief geladen', 'tekort aan elektronen'),
         ('geleider', 'stof met vrije elektronen'), ('isolator', 'stof waarin de elektronen vastzitten'), ('spanning U', 'energie per coulomb lading, in volt'),
         ('gelijkspanningsbron', 'bron met een vaste plus- en minpool'), ('elektrische stroom', 'lading in beweging'), ('stroomsterkte I', 'lading per seconde, in ampère'),
         ('conventionele stroomzin', 'van + naar −'), ('werkelijke stroomzin', 'beweging van de elektronen: van − naar +')])

# ================================================================== T4 H3 ENKELVOUDIGE STROOMKRING
k_doelen = ['het begrip <b>weerstand</b> toelichten;', 'een <b>voltmeter</b> en een <b>ampèremeter</b> juist aansluiten;', 'de <b>wet van Ohm</b> omschrijven, de formule gebruiken en omvormen;',
            'grafieken met U, I en R interpreteren;', 'de <b>geleidbaarheid</b> omschrijven en de formule interpreteren;',
            'de oorzaken van <b>kortsluiting</b>, <b>overbelasting</b> en <b>elektrocutie</b> omschrijven;', 'de werking van een <b>automatische zekering</b>, een <b>aarding</b> en een <b>verliesstroomschakelaar</b> beschrijven;', 'het <b>joule-effect</b> uitleggen met toepassingen.']
k_vk = VKh('<b>Spanning</b> U (in V) en <b>stroomsterkte</b> I (in A) (hoofdstuk 2).', '<b>Recht</b> en <b>omgekeerd evenredig</b> verband; een grafiek lezen.', 'Thermische energie en <b>vermogen</b> P = E / Δt (thema 2).')
k1 = f'''{kader('Elektrische weerstand R', '<p>De mate waarin een component de stroom <b>tegenwerkt</b>. Eenheid: <b>ohm (Ω)</b>.</p>')}
{figuur(kring_serie(True), 'De ampèremeter (A) staat in serie, de voltmeter (V) parallel over de weerstand R₁.')}
{kader('Meten', '<ul><li>Een <b>ampèremeter</b> sluit je in <b>serie</b> aan: de stroom moet erdoor. Hij heeft een heel kleine weerstand.</li><li>Een <b>voltmeter</b> sluit je <b>parallel</b> aan, over de component. Hij heeft een heel grote weerstand.</li></ul>')}
{tool('elektriciteit.html#e5', 'Sluit de meters aan in de tool')}'''
k2 = f'''{kader('Wet van Ohm', '<p>Bij een constante temperatuur is de stroomsterkte door een geleider <b>recht evenredig</b> met de spanning erover.</p><p>R = U / I&emsp;&emsp;U = R · I&emsp;&emsp;I = U / R</p>')}
{grafieken('UI')}
<p>In een U(I)-grafiek is de helling de weerstand: hoe steiler, hoe groter R. Bij gelijke spanning is I <b>omgekeerd evenredig</b> met R.</p>
{kader('Geleidbaarheid', '<p>G = 1 / R, in <b>siemens (S)</b>. Hoe groter G, hoe beter de component geleidt.</p>')}
{tool('elektriciteit.html#e6', 'Verander spanning en weerstand in de tool')}'''
k3 = f'''{ttabel(['Gevaar', 'Oorzaak', 'Beveiliging'], [
  ['<b>kortsluiting</b>', 'de stroom gaat buiten het toestel om: bijna geen weerstand, een heel grote stroom', 'automatische zekering'],
  ['<b>overbelasting</b>', 'te veel toestellen op dezelfde kring: de totale stroom wordt te groot', 'automatische zekering (bv. 16 A)'],
  ['<b>elektrocutie</b>', 'er gaat stroom door je lichaam, bv. via een defect toestel', 'aarding en verliesstroomschakelaar']])}
{kader('Joule-effect', '<p>Als er stroom door een geleider gaat, wordt die <b>warm</b>: elektrische energie wordt thermische energie.</p><ul><li>Gewenst: waterkoker, broodrooster, verwarming.</li><li>Ongewenst: ledlampen, computers, elektrische leidingen.</li><li>Een gloeilamp heeft het joule-effect nodig om licht te geven, maar ± 95 % van de energie wordt warmte.</li></ul>')}
<p>Een <b>automatische zekering</b> onderbreekt de kring als de stroom te groot wordt. De <b>aarding</b> leidt stroom van een metalen behuizing naar de grond. De <b>verliesstroomschakelaar</b> schakelt uit als er stroom "weglekt", bv. door je lichaam.</p>
{tool('elektriciteit.html#e7', 'Steek toestellen in de stroomkring in de tool')}'''
k_oef = [
 oef_fig('opl_x', 0, 'Tekenen: meters aansluiten', 'Teken in het schema een ampèremeter die de stroom door de lamp meet en een voltmeter die de spanning over de lamp meet.', kring_serie(False, lamp=True),
   [('Ampèremeter', 'in serie, ergens in de kring (de stroom is overal gelijk)'), ('Voltmeter', 'parallel over de lamp: één draad voor en één draad na de lamp')], 'A in serie, V parallel.',
   kring_serie(True, vx=360, lamp=True)),
 oef_fig('opl_x', 0, 'Grafiek: welke weerstand is groter?', 'Let op: deze I(U)-grafiek toont de stroomsterkte verticaal en de spanning horizontaal. Welke rechte hoort bij de grootste weerstand, A of B? Leg uit. Teken een rechte voor een nog kleinere weerstand.', f_grafiek('IU'),
   [('Lezen', 'kies één spanning: bij B loopt er minder stroom dan bij A'), ('Groter', 'B: minder stroom bij dezelfde spanning, dus een grotere weerstand'), ('Kleiner', 'een rechte die steiler is dan A')], 'In een I(U)-grafiek: minder steil = grotere weerstand. Kijk altijd welke grootheid op welke as staat.', f_grafiek('IU')),
 oef('opl_x', 0, 'Rekenen: wet van Ohm', '<ol class="deelvragen" type="a"><li>Over een weerstand staat 12 V. Er loopt 0,40 A. Bereken de weerstand.</li><li>Door een weerstand van 220 Ω loopt 25 mA. Bereken de spanning.</li><li>Een weerstand van 1,5 kΩ staat op 9,0 V. Bereken de stroomsterkte.</li></ol>', [
   ('a', 'R = U / I = 12 V / 0,40 A = 30 Ω'), ('b', 'U = R · I = 220 Ω · 0,025 A = 5,5 V'), ('c', 'I = U / R = 9,0 V / 1500 Ω = 6 · 10⁻³ A = 6,0 mA'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 6,0 · 10⁻³ A')], 'Zet mA en kΩ eerst om naar A en Ω.'),
 oef('opl_x', 0, 'Geleidbaarheid', 'Bereken de geleidbaarheid van een weerstand van 50 Ω. Welke geleidt beter: 50 Ω of 200 Ω?', [('G', 'G = 1 / R = 1 / 50 Ω = 0,020 S'), ('Vergelijken', '200 Ω: G = 0,0050 S, kleiner')], '50 Ω geleidt beter.'),
 oef('opl_x', 0, 'Veiligheid', 'Welk gevaar en welke beveiliging?<ol class="deelvragen" type="a"><li>Op één stekkerdoos: waterkoker, microgolf en strijkijzer tegelijk.</li><li>Een kabel met een kapotte isolatie: twee draden raken elkaar.</li><li>De metalen kast van een wasmachine komt onder spanning.</li></ol>', [
   ('a', 'overbelasting → automatische zekering'), ('b', 'kortsluiting → automatische zekering'), ('c', 'elektrocutie → aarding en verliesstroomschakelaar')], 'Grote stroom → zekering; stroom door een mens → verliesstroomschakelaar.'),
 oef('opl_x', 0, 'Redeneren: joule-effect', 'Waarom wordt een verlengkabel die nog opgerold is warm als er een grote stroom door gaat? Is dat gewenst?', [
   ('Joule-effect', 'De stroom maakt de draden warm.'), ('Opgerold', 'De warmte kan niet weg: de kabel kan smelten.')], 'Ongewenst: rol de kabel altijd helemaal af.')]
k_sam = '''<p><b>Weerstand</b> R (Ω): hoe sterk een component de stroom tegenwerkt. <b>Ampèremeter</b> in serie, <b>voltmeter</b> parallel.</p>
<p><b>Wet van Ohm</b>: R = U / I, bij constante temperatuur. U(I) is een rechte; steiler = grotere R. <b>Geleidbaarheid</b> G = 1 / R in siemens.</p>
<p><b>Kortsluiting</b> en <b>overbelasting</b>: te grote stroom → <b>automatische zekering</b>. <b>Elektrocutie</b>: stroom door je lichaam → <b>aarding</b> en <b>verliesstroomschakelaar</b>.</p>
<p><b>Joule-effect</b>: stroom maakt een geleider warm; soms gewenst (waterkoker), soms niet (computer, leidingen).</p>'''
C_k = dict(delen=[
 D4('Een weerstand werkt de stroom tegen. Met een ampèremeter in serie meet je de stroom, met een voltmeter parallel de spanning.',
   ('Meters aansluiten', 'Je wil de stroom door een lamp en de spanning erover meten. Hoe sluit je de meters aan?',
    [('Stroom', 'de stroom moet door de meter gaan: ampèremeter in serie.'), ('Spanning', 'je meet het verschil tussen twee punten: voltmeter parallel over de lamp.'), ('Waarom', 'de ampèremeter heeft een kleine weerstand, de voltmeter een grote, zodat ze de kring niet storen.')]),
   [('Waarom heeft een ampèremeter een heel kleine weerstand?', 'Hij staat in serie en mag de stroom niet verkleinen.'), ('Wat gebeurt er als je een voltmeter in serie zet?', 'Zijn grote weerstand laat bijna geen stroom door: de lamp brandt niet.')],
   ([('Eenheid van weerstand?', 'ohm (Ω)')], [('Ampèremeter: serie of parallel?', 'serie', 'parallel'), ('Voltmeter?', 'parallel')], [('Wat meet een voltmeter?', 'de spanning over een component')])),
 D4('Hoe groter de spanning, hoe groter de stroom: ze zijn recht evenredig. De verhouding is de weerstand.',
   ('Een lampje', 'Over een lampje staat 6,0 V. Er loopt 0,30 A. Hoe groot is de weerstand? En de stroom bij 3,0 V?',
    [('Wet van Ohm', 'R = U / I = 6,0 V / 0,30 A = 20 Ω.'), ('Halve spanning', 'R blijft gelijk (constante temperatuur): I = U / R = 3,0 V / 20 Ω = 0,15 A.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,15 A'), ('Controle', 'halve spanning, halve stroom: recht evenredig.')]),
   [('Wat betekent een weerstand van 100 Ω?', 'Er is 100 V nodig voor een stroom van 1 A (R = <span class="fr"><span>U</span><span>I</span></span>).'), ('Over een weerstand staat 12 V en er loopt 0,40 A. Bereken de weerstand en de geleidbaarheid.', 'R = U / I = 12 V / 0,40 A = 30 Ω. G = 1 / R = 0,033 S.')],
   ([('Wat is recht evenredig?', 'dubbel zo groot → dubbel zo groot')], [('R = …', 'U / I', 'U · I'), ('G = …', '1 / R')], [('Grotere R bij gelijke U: stroom?', 'kleiner')]),
   'Reken in <b>A</b> en <b>Ω</b>: 25 mA = 0,025 A, 1,5 kΩ = 1500 Ω.'),
 D4('Een te grote stroom maakt draden heet. Zekeringen, aarding en een verliesstroomschakelaar beschermen je.',
   ('De zekering springt', 'Je zet de waterkoker (2000 W) en de microgolf (1200 W) tegelijk aan op een kring van 230 V met een zekering van 16 A. Wat gebeurt er? (I = P / U)',
    [('Stroom', 'I = 2000 W / 230 V + 1200 W / 230 V = 8,7 A + 5,2 A = 13,9 A.'), ('Vergelijken', '13,9 A < 16 A, dus de zekering springt niet.'), ('Nog een strijkijzer (1800 W)', '+ 7,8 A = 21,7 A > 16 A: overbelasting, de zekering springt.')]),
   [('Waarom is een kortsluiting gevaarlijk?', 'Er is bijna geen weerstand, dus een heel grote stroom: de draden worden heet (joule-effect).'), ('Wat doet een verliesstroomschakelaar?', 'Hij schakelt uit als er stroom weglekt, bv. door je lichaam.')],
   ([('Wat is het joule-effect?', 'stroom maakt een geleider warm')], [('Te veel toestellen: welk gevaar?', 'overbelasting'), ('Joule-effect gewenst bij …?', 'waterkoker', 'computer')],
    [('Beschermt een zekering tegen elektrocutie?', 'niet goed: daarvoor dient de verliesstroomschakelaar')]),
   'Een zekering beschermt vooral de <b>leidingen</b> tegen te grote stromen, niet jou. Tegen elektrocutie dient de <b>verliesstroomschakelaar</b>.')],
 uitd=[('Uitdaging · Een weerstand meten', 'Bij een proef meet je: U = 2,0 V → I = 0,10 A; U = 4,0 V → I = 0,20 A; U = 6,0 V → I = 0,30 A. Geldt de wet van Ohm? Bereken de weerstand en de geleidbaarheid. Hoe ziet de U(I)-grafiek eruit?',
        [('Verhouding', 'U / I = 20 Ω bij elke meting: constant'), ('Ohm', 'ja: U en I recht evenredig'), ('G', 'G = 1 / 20 Ω = 0,050 S; grafiek: rechte door de oorsprong')],
        'De wet van Ohm geldt; R = 20 Ω.', 'Bereken bij elke meting U / I. Is de verhouding constant? Verbind dan met een recht evenredig verband.'),
       ('Uitdaging · Een lamp wordt warm', 'Een gloeilamp heeft koud een weerstand van 40 Ω. Brandend op 230 V loopt er 0,26 A. Bereken de weerstand als ze brandt. Geldt de wet van Ohm voor een gloeilamp?',
        [('Brandend', 'R = U / I = 230 V / 0,26 A = 884,6 Ω'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 884,6 Ω ≈ 8,8 · 10² Ω'), ('Vergelijken', 'veel groter dan koud'), ('Ohm', 'nee: de temperatuur is niet constant')], 'R ≈ 880 Ω; de wet van Ohm geldt niet.', 'Wat zegt de voorwaarde van de wet van Ohm?'),
       ('Uitdaging · Een veilige badkamer', 'Een haardroger valt in een vol bad. Leg uit welk gevaar er is en welke beveiliging je redt. Waarom springt de gewone zekering misschien niet?',
        [('Gevaar', 'elektrocutie: stroom via het water door je lichaam'), ('Beveiliging', 'de verliesstroomschakelaar (in een badkamer 30 mA) schakelt uit'), ('Zekering', 'de stroom door je lichaam is te klein om 16 A te halen, maar groot genoeg om dodelijk te zijn')],
        'De verliesstroomschakelaar redt je.', None)],
 begrip=[('weerstand R', 'hoe sterk een component de stroom tegenwerkt, in ohm (Ω)'), ('ampèremeter', 'meet stroomsterkte; in serie'), ('voltmeter', 'meet spanning; parallel'),
         ('wet van Ohm', 'bij constante temperatuur: U en I recht evenredig, R = U / I'), ('geleidbaarheid G', 'G = 1 / R, in siemens (S)'), ('kortsluiting', 'stroom buiten het toestel om, bijna geen weerstand'),
         ('overbelasting', 'te veel toestellen, te grote totale stroom'), ('elektrocutie', 'stroom door het lichaam'), ('automatische zekering', 'onderbreekt de kring bij een te grote stroom'),
         ('aarding', 'leidt stroom van een metalen behuizing naar de grond'), ('verliesstroomschakelaar', 'schakelt uit als er stroom weglekt'), ('joule-effect', 'stroom maakt een geleider warm')])

# ================================================================== T4 H4 SCHAKELINGEN
s_doelen = ['een <b>serie</b>- en een <b>parallelschakeling</b> beschrijven en herkennen;', 'de formule van de <b>substitutieweerstand</b> gebruiken om de invloed op de totale weerstand te verklaren;',
            'in een eenvoudige <b>gemengde schakeling</b> de stromen en spanningen berekenen.']
s_vk = VKh('De <b>wet van Ohm</b>: R = U / I (hoofdstuk 3).', 'Een <b>ampèremeter</b> in serie, een <b>voltmeter</b> parallel (hoofdstuk 3).', '<b>Breuken optellen</b>: 1/2 + 1/3 = 5/6.')
s1 = f'''{ttabel(['', 'Serieschakeling', 'Parallelschakeling'], [['bouw', 'alles na elkaar, <b>één</b> weg voor de stroom', 'naast elkaar, <b>meerdere</b> wegen (takken)'],
  ['stroom', 'overal <b>gelijk</b>: I = I<sub>1</sub> = I<sub>2</sub>', 'verdeelt zich: I = I<sub>1</sub> + I<sub>2</sub>'], ['spanning', 'verdeelt zich: U = U<sub>1</sub> + U<sub>2</sub>', 'overal <b>gelijk</b>: U = U<sub>1</sub> = U<sub>2</sub>'],
  ['één lamp stuk', 'alle lampen gaan uit', 'de andere lampen blijven branden']])}
<div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center"><div style="flex:1;min-width:260px;max-width:420px">{kring_serie().replace('<svg ', '<svg style="width:100%;height:auto" ', 1)}</div><div style="flex:1;min-width:260px;max-width:420px">{kring_parallel().replace('<svg ', '<svg style="width:100%;height:auto" ', 1)}</div></div>
<p>Thuis staan alle toestellen <b>parallel</b>: elk krijgt 230 V en je kan ze apart aan- en uitzetten.</p>
{tool('elektriciteit.html#e8', 'Bouw een serie- en een parallelschakeling in de tool')}
{phet_onderzoek('serie en parallel', CCK, 'Open de PhET-simulatie Circuit Construction Kit: DC',
  'Hoe verdelen de stroom en de spanning zich in een serieschakeling en in een parallelschakeling?',
  'Twee gelijke lampjes staan eerst in serie, daarna parallel. Waar branden ze feller? Schrijf je voorspelling op.',
  [('Verander', 'de schakeling: serie of parallel'), ('Meet', 'de stroomsterkte en de spanning bij elk lampje'), ('Hou gelijk', 'de batterij (zelfde spanning) en de lampjes')],
  ['Kies het scherm <i>Lab</i>. Bouw een batterij met twee lampjes in serie.', 'Meet met de ampèremeter de stroom op drie plaatsen: voor, tussen en na de lampjes.', 'Meet met de voltmeter de spanning over elk lampje en over de batterij.', 'Bouw dezelfde twee lampjes nu parallel. Meet de stroom in elke tak en in de hoofdleiding, en de spanning over elk lampje.'],
  'twee tabellen (serie en parallel) met I en U. Welke stroom is overal gelijk? Welke spanning is overal gelijk? Klopte je voorspelling?',
  '<p><b>Serie</b>: de stroom is overal gelijk; de spanning verdeelt zich (U = U₁ + U₂). <b>Parallel</b>: de spanning over elk lampje is gelijk aan die van de batterij; de stroom verdeelt zich (I = I₁ + I₂). Parallel branden de lampjes feller. Typische fout: de voltmeter in serie zetten (de lampjes gaan dan uit).</p>')}'''
s2 = f'''{kader('Substitutieweerstand R<sub>s</sub>', '<p>De ene weerstand die hetzelfde effect heeft als alle weerstanden samen.</p><ul><li><b>Serie</b>: R<sub>s</sub> = R<sub>1</sub> + R<sub>2</sub> + R<sub>3</sub>. R<sub>s</sub> is groter dan de grootste weerstand.</li><li><b>Parallel</b>: 1 / R<sub>s</sub> = 1 / R<sub>1</sub> + 1 / R<sub>2</sub> + 1 / R<sub>3</sub>. R<sub>s</sub> is <b>kleiner</b> dan de kleinste weerstand.</li></ul>')}
<p>Een weerstand <b>parallel bijzetten</b> geeft de stroom een extra weg: de totale weerstand <b>daalt</b> en de totale stroom stijgt. Daarom kan een stekkerdoos overbelast raken.</p>
{figuur(kring_gemengd(), 'Een gemengde schakeling: R₂ en R₃ staan parallel. Dat stuk staat in serie met R₁.')}
{kader('Denkstappen · Een gemengde schakeling', '<ol><li>Zoek de stukken die in <b>parallel</b> staan en vervang ze door hun R<sub>s</sub>.</li><li>Tel de weerstanden in <b>serie</b> op: R<sub>s,totaal</sub>.</li><li>Bereken de totale stroom: I = U / R<sub>s,totaal</sub>.</li><li>Werk terug: spanning over elk stuk (U = R · I), dan de stroom in elke tak.</li></ol>')}
{tool('elektriciteit.html#e8', 'Verander de weerstanden in de tool')}'''
s_oef = [
 oef_opl('Tekenen: een serieschakeling', 'Teken het schema van een batterij met een lamp en een weerstand in serie, een schakelaar en een ampèremeter. Teken met een pijl de conventionele stroomzin.',
   [('Bouw', 'alles achter elkaar in één kring'), ('Ampèremeter', 'in serie, waar je wil: de stroom is overal gelijk'), ('Stroomzin', 'van de pluspool door de kring naar de minpool')], 'Eén weg voor de stroom.', kring_vrij('serie')),
 oef_opl('Tekenen: een parallelschakeling', 'Teken het schema van een batterij met drie weerstanden in parallel. Zet een ampèremeter die de totale stroom meet en een voltmeter over de derde weerstand.',
   [('Bouw', 'drie takken naast elkaar tussen dezelfde twee punten'), ('Ampèremeter', 'in de hoofdleiding, vóór de stroom zich verdeelt'), ('Voltmeter', 'parallel over R₃')], 'Elke tak krijgt dezelfde spanning.', kring_vrij('parallel')),
 oef('opl_x', 0, 'Rekenen: serie', 'De weerstanden R₁ (20 Ω) en R₂ (40 Ω) staan in serie op 12 V. Bereken de substitutieweerstand, de stroomsterkte en de spanning over elke weerstand.', [
   ('R<sub>s</sub>', '20 + 40 = 60 Ω'), ('I', 'I = U / R<sub>s</sub> = 12 V / 60 Ω = 0,20 A, overal gelijk'), ('Spanningen', 'U₁ = R₁ · I = 20 Ω · 0,20 A = 4,0 V; U₂ = 40 Ω · 0,20 A = 8,0 V; samen 12 V')], 'De grootste weerstand krijgt de grootste spanning.'),
 oef('opl_x', 0, 'Rekenen: parallel', 'De weerstanden R₁ (30 Ω) en R₂ (60 Ω) staan parallel op 12 V. Bereken de substitutieweerstand, de stroomsterkte in elke tak en de totale stroomsterkte.', [
   ('R<sub>s</sub>', '1 / R<sub>s</sub> = 1 / 30 Ω + 1 / 60 Ω = 3 / 60 Ω → R<sub>s</sub> = 20 Ω'), ('Takken', 'I₁ = 12 V / 30 Ω = 0,40 A; I₂ = 12 V / 60 Ω = 0,20 A'), ('Totaal', 'I = 0,40 A + 0,20 A = 0,60 A = 12 V / 20 Ω')], 'R<sub>s</sub> = 20 Ω, kleiner dan 30 Ω.'),
 oef('opl_x', 0, 'Redeneren: een lamp erbij', 'Je zet een derde lamp parallel bij twee lampen. Wat gebeurt er met de totale weerstand en de totale stroom? En als je ze in serie bijzet?', [
   ('Parallel', 'een extra weg: R<sub>s</sub> daalt, de totale stroom stijgt'), ('Serie', 'R<sub>s</sub> stijgt, de stroom daalt: de lampen branden zwakker')], 'Parallel bijzetten verkleint de totale weerstand.'),
 oef('opl_x', 0, 'Rekenen: gemengde schakeling', 'De weerstanden R₂ (20 Ω) en R₃ (20 Ω) staan parallel. Daarmee staat de weerstand R₁ (10 Ω) in serie. De bron geeft 12 V. Bereken de totale stroomsterkte en de stroomsterkte door weerstand R₂.', [
   ('Parallel', 'R<sub>23</sub>: 1 / 20 Ω + 1 / 20 Ω = 2 / 20 Ω → 10 Ω'), ('Totaal', 'R<sub>s</sub> = 10 Ω + 10 Ω = 20 Ω → I = 12 V / 20 Ω = 0,60 A'), ('Terug', 'U<sub>23</sub> = 10 Ω · 0,60 A = 6,0 V → I₂ = 6,0 V / 20 Ω = 0,30 A')], 'I = 0,60 A; I₂ = 0,30 A.'),
 oef_fig('opl_x', 0, 'Rekenen: een gemengde schakeling met schema', 'De bron geeft 12 V. De weerstanden zijn R₁ (9,0 Ω), R₂ (4,0 Ω) en R₃ (12 Ω).<ol class="deelvragen" type="a"><li>Bereken de substitutieweerstand van het parallelle stuk.</li><li>Bereken de substitutieweerstand van de hele schakeling en de totale stroomsterkte.</li><li>Bereken de spanning over weerstand R₁ en over het parallelle stuk.</li><li>Bereken de stroomsterkte door weerstand R₂ en door weerstand R₃. Controleer: samen even groot als de totale stroomsterkte?</li></ol>', kring_gemengd2(),
   [('a', '1 / R<sub>23</sub> = 1 / 4,0 Ω + 1 / 12 Ω = 4 / 12 Ω → R<sub>23</sub> = 3,0 Ω'), ('b', 'R<sub>s</sub> = 9,0 Ω + 3,0 Ω = 12 Ω → I = 12 V / 12 Ω = 1,0 A'),
    ('c', 'U₁ = 9,0 Ω · 1,0 A = 9,0 V; U<sub>23</sub> = 3,0 Ω · 1,0 A = 3,0 V; samen 12 V'), ('d', 'I₂ = 3,0 V / 4,0 Ω = 0,75 A; I₃ = 3,0 V / 12 Ω = 0,25 A; samen 1,0 A')],
   'I = 1,0 A; I₂ = 0,75 A; I₃ = 0,25 A.', kring_gemengd2()),
 oef_fig('opl_x', 0, 'Lampjes: wat gebeurt er als je de schakelaar opent?', 'Drie gelijke lampjes A, B en C. De schakelaar S staat in de tak van C. Hoe feller een lampje brandt, hoe groter de stroom erdoor. Werk met redeneringen, niet met getallen.<ol class="deelvragen" type="a"><li>S is dicht. Rangschik de lampjes van fel naar zwak. Leg uit.</li><li>Je opent S. Wat gebeurt er met de totale weerstand en de totale stroom?</li><li>Brandt A dan feller, zwakker of even fel? En B?</li><li>S is weer dicht. Je verbindt de twee uiteinden van lampje A met een draad. Wat gebeurt er met A, B en C?</li></ol>', kring_gemengd(('A', 'B', 'C'), True, 'dicht'),
   [('a', 'alle stroom gaat door A; die verdeelt zich gelijk over B en C. A brandt het felst, B en C even fel en zwakker.'),
    ('b', 'C valt weg: er is maar één weg meer. De totale weerstand stijgt (van 1,5 · R naar 2 · R), de totale stroom daalt.'),
    ('c', 'A brandt zwakker, want de totale stroom is kleiner. B brandt feller: alle stroom gaat nu door B, en dat is meer dan de helft van de vroegere stroom. Nu branden A en B even fel.'),
    ('d', 'A gaat uit: de stroom kiest de draad zonder weerstand (kortsluiting van A). B en C krijgen de volle spanning en branden feller.')],
   'Vraag je bij elke verandering af: wat gebeurt er met de totale weerstand, dan met de totale stroom, dan met elk lampje?', kring_gemengd(('A', 'B', 'C'), True, 'open')),
]
s_sam = '''<p><b>Serie</b>: één weg; I overal gelijk; U verdeelt zich; R<sub>s</sub> = R<sub>1</sub> + R<sub>2</sub> + …, groter dan de grootste.</p>
<p><b>Parallel</b>: meerdere takken; U overal gelijk; I verdeelt zich; 1 / R<sub>s</sub> = 1 / R<sub>1</sub> + 1 / R<sub>2</sub> + …, kleiner dan de kleinste.</p>
<p><b>Gemengd</b>: eerst de parallelle stukken vervangen, dan in serie optellen, dan terugrekenen met de wet van Ohm.</p>'''
C_s = dict(delen=[
 D4('In serie volgt de stroom één weg en is hij overal gelijk. In parallel verdeelt de stroom zich en is de spanning overal gelijk.',
   ('Kerstverlichting', 'Bij oude kerstverlichting gaat alles uit als één lampje stuk is. Hoe staan de lampjes geschakeld?',
    [('Waarneming', 'één lampje stuk → de stroom stopt overal.'), ('Besluit', 'er is maar één weg: een serieschakeling.'), ('Thuis', 'toestellen staan parallel, zodat ze elk apart werken.')]),
   [('Waarom staan de stopcontacten thuis parallel?', 'Elk toestel krijgt 230 V en werkt los van de andere.'), ('Waarom is de stroom in een serieschakeling overal gelijk?', 'Er is maar één weg: de lading kan nergens anders heen.')],
   ([('Wat meet een ampèremeter?', 'stroomsterkte')], [('Parallel: wat is overal gelijk?', 'de spanning', 'de stroom'), ('Serie: één lamp stuk?', 'alles uit')], [('Serie: U = …', 'U<sub>1</sub> + U<sub>2</sub>')])),
 D4('De substitutieweerstand vervangt alle weerstanden door één. Parallel bijzetten maakt de totale weerstand kleiner.',
   ('Twee gelijke weerstanden parallel', 'Twee weerstanden van 100 Ω staan parallel. Bereken de substitutieweerstand.',
    [('Formule', '1 / R<sub>s</sub> = 1 / R<sub>1</sub> + 1 / R<sub>2</sub>.'), ('Invullen', '1 / 100 Ω + 1 / 100 Ω = 2 / 100 Ω.'), ('Omkeren', 'R<sub>s</sub> = 100 Ω / 2 = 50 Ω: de helft, want de stroom heeft twee wegen.')]),
   [('Waarom is R<sub>s</sub> bij parallel kleiner dan de kleinste weerstand?', 'Elke tak is een extra weg voor de stroom: de totale stroom wordt groter.'), ('Bereken de vervangingsweerstand van 6,0 Ω en 3,0 Ω in parallel, en van dezelfde weerstanden in serie.', 'Parallel: 1/R = 1/6,0 + 1/3,0 = 1/2,0, dus R = 2,0 Ω. Serie: R = 6,0 + 3,0 = 9,0 Ω.')],
   ([('Wet van Ohm?', 'R = U / I')], [('Serie 10 Ω + 30 Ω?', '40 Ω'), ('Parallel 10 Ω en 10 Ω?', '5 Ω', '20 Ω')], [('Vergeet je bij parallel het laatste stapje?', 'ja: 1 / R<sub>s</sub> omkeren')]),
   'Bij parallel bereken je eerst <b>1 / R<sub>s</sub></b>. Vergeet niet om te keren om R<sub>s</sub> te vinden.', steun='Gemengde schakeling: parallel vervangen → serie optellen → I totaal → terugrekenen.')],
 uitd=[('Uitdaging · De stekkerdoos', 'Op een stekkerdoos (230 V) staan een lamp van 529 Ω en een waterkoker van 26,5 Ω parallel. Bereken de stroom door elk toestel, de totale stroom en R<sub>s</sub>. Wat gebeurt er met de totale stroom als je ook een strijkijzer bijzet?',
        [('Lamp', 'I = U / R = 230 V / 529 Ω = 0,43 A'), ('Waterkoker', 'I = 230 V / 26,5 Ω = 8,7 A'), ('Totaal', 'I = 9,1 A; R<sub>s</sub> = 230 V / 9,1 A = 25,27 Ω'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 25,27 Ω ≈ 25 Ω'), ('Strijkijzer erbij', 'een extra tak: de totale stroom stijgt, gevaar voor overbelasting')],
        'I = 9,1 A; R<sub>s</sub> ≈ 25 Ω.', 'Teken eerst het schema. In parallel krijgt elk toestel 230 V: bereken de stroom per tak met de wet van Ohm. Tel daarna op.'),
       ('Uitdaging · Spanningsdeler', 'Je hebt een batterij van 9,0 V en wil een lampje dat 3,0 V nodig heeft en 0,10 A trekt. Welke weerstand zet je in serie? Leg uit.',
        [('Spanning', 'over de weerstand moet 9,0 − 3,0 = 6,0 V staan'), ('Stroom', 'in serie: ook 0,10 A'), ('R', 'R = U / I = 6,0 V / 0,10 A = 60 Ω')], 'Een weerstand van 60 Ω in serie.', 'Gebruik de regels van een serieschakeling.'),
       ('Uitdaging · Drie lampen', 'Lamp A staat in serie met twee lampen B en C die parallel staan. Alle lampen zijn gelijk. Welke lamp brandt het felst? Wat gebeurt er met A als C stukgaat?',
        [('Stroom', 'de volledige stroom gaat door A; die verdeelt zich over B en C'), ('Felst', 'A: er gaat dubbel zoveel stroom door'), ('C stuk', 'B en A staan nu in serie: R<sub>s</sub> stijgt, de stroom daalt, A brandt zwakker')], 'A brandt het felst; zonder C wordt A zwakker.', None)],
 begrip=[('serieschakeling', 'componenten na elkaar, één weg'), ('parallelschakeling', 'componenten naast elkaar, meerdere takken'), ('tak', 'één weg in een parallelschakeling'),
         ('substitutieweerstand R<sub>s</sub>', 'één weerstand met hetzelfde effect als alle weerstanden samen'), ('gemengde schakeling', 'combinatie van serie en parallel')])

# ------------------------------------------------------------------ pagina's
P4 = [('cursus-energie-behoud.html', T2e + '3', 'Behoud van energie en rendement', 'energie-vermogen.html', 'Energie, vermogen en rendement', eb_doelen, eb_vk,
       [('Wet van behoud van energie', eb1), ('Rekenen met behoud van energie', eb2), ('Energiedissipatie en rendement', eb3)], eb_oef, eb_sam, C_eb, ('energie-vermogen.html#s10', 'Oefen verder in de tool')),
      ('cursus-warmte.html', T3e + '1', 'Warmte', 'warmte-gassen.html', 'Warmte en gassen', w_doelen, w_vk,
       [('Temperatuur, warmte en thermisch evenwicht', w1), ('Absolute temperatuur en cohesiekracht', w2), ('Geleiding, convectie en straling', w3), ('Warmtecapaciteit', w4), ('Warmtebalans', w5)],
       w_oef, w_sam, C_w, ('warmte-gassen.html#oef', 'Oefen verder in de tool')),
      ('cursus-faseovergangen.html', T3e + '2', 'Faseovergangen', 'warmte-gassen.html#f1', 'Warmte en gassen', f_doelen, f_vk,
       [('Merkbare en latente warmte', f1), ('De zes faseovergangen', f2), ('Warmtebalans met een faseovergang', f3)], f_oef, f_sam, C_f, ('warmte-gassen.html#oef', 'Oefen verder in de tool')),
      ('cursus-gaswetten.html', T3e + '3', 'De gaswetten', 'warmte-gassen.html#g1', 'Warmte en gassen', g_doelen, g_vk,
       [('Drie gaswetten', g1), ('De algemene en de ideale gaswet', g2)], g_oef, g_sam, C_g, ('warmte-gassen.html#oef', 'Oefen verder in de tool')),
      ('cursus-lading-stroom.html', T4e + '1 en 2', 'Lading, spanning en stroomsterkte', 'elektriciteit.html', 'Elektriciteit', l_doelen, l_vk,
       [('Positieve en negatieve lading', l1), ('Geleider en isolator', l2), ('Elektrische spanning', l3), ('Stroom en stroomsterkte', l4)], l_oef, l_sam, C_l, ('elektriciteit.html#oef', 'Oefen verder in de tool')),
      ('cursus-stroomkring.html', T4e + '3', 'De enkelvoudige stroomkring', 'elektriciteit.html#e5', 'Elektriciteit', k_doelen, k_vk,
       [('Weerstand en meters', k1), ('De wet van Ohm en geleidbaarheid', k2), ('Risico’s en veiligheid', k3)], k_oef, k_sam, C_k, ('elektriciteit.html#oef', 'Oefen verder in de tool')),
      ('cursus-schakelingen-4nw.html', T4e + '4', 'Elektrische schakelingen', 'elektriciteit.html#e8', 'Elektriciteit', s_doelen, s_vk,
       [('Serie en parallel', s1), ('Substitutieweerstand en gemengde schakelingen', s2)], s_oef, s_sam, C_s, ('elektriciteit.html#oef', 'Oefen verder in de tool'))]
for bestand, eyebrow, titel, href, naam, doelen, vk_, delen, oefs, sam, c, ref in P4:
    pagina(bestand, eyebrow, titel, INTRO(href, naam), LDh(doelen), vk_, delen, OEFh(oefs, ref), SAMh(sam), c)

# ------------------------------------------------------------------ symbolische breuken met een horizontale breukstreep (ook in stappen en naast tekst)
_TERM = r'(?:1(?!\d)|Δ?[A-Za-zηρ](?:<sub>[^<]{1,14}</sub>)?|\((?:[^()<]|<sub>[^<]*</sub>)+\))'
_PROD = rf'{_TERM}(?: · {_TERM})*'
_BREUK = re.compile(rf'(?<![\w>/,])({_PROD}) / ({_PROD})(?![\w(])')
def _maak_breuk(m):
    a, b = m.group(1), m.group(2)
    if re.search(r'\d', re.sub(r'<sub>.*?</sub>', '', b)) or re.fullmatch(r'\((.*)\)', b) is None and False: return m.group(0)
    b = b[1:-1] if b.startswith('(') and b.endswith(')') and b.count('(') == 1 else b
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
for bestand, *_ in P4:
    pad = '/home/claude/toolswetenschappen/' + bestand
    s_ = open(pad, encoding='utf-8').read()
    hoofd, sep, rest = s_.partition('<body')
    stukken = re.split(r'(<svg.*?</svg>|<script.*?</script>|<style.*?</style>)', rest, flags=re.S)
    stukken = [st if st.startswith(('<svg', '<script', '<style')) else _BREUK.sub(_maak_breuk, st) for st in stukken]
    open(pad, 'w', encoding='utf-8').write(hoofd + sep + ''.join(stukken))
