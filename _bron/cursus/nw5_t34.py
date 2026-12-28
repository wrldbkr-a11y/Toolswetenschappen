# Cursus fysica 5Wet · Thema 3 Elektromagnetisme (H1-H3) en Thema 4 Kernfysica (H1-H3).
# Wordt uitgevoerd aan het einde van nw5_nieuw.py (zelfde naamruimte: pagina, svg, t, pijl, punt, label, rooster, HK, oef_fig, oef_opl, hernummer ...).
import math, re
BM.SJABLOON = SJ_STD
BM.FOOTER = 'Cursus fysica 5de jaar — gemaakt voor klasgebruik, bij de tools op Leerplek wetenschappen.'
D5 = lambda idee, vb, test, wb, letop=None, **kw: dict(idee=idee, vb=vb, test=test, wb=wb, letop=letop, **kw)
def ttabel(kop, rijen):
    return ('<table class="vb grid"><tr>' + ''.join(f'<td><b>{k}</b></td>' for k in kop) + '</tr>'
            + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rijen) + '</table>')
LD5 = lambda doelen: '<p>Na dit hoofdstuk kan je:</p><ul class="doelen">' + ''.join(f'<li>{d}</li>' for d in doelen) + '</ul>'
VK5 = lambda *p: '<p>Dit moet je al kennen. Twijfel je? Herhaal het dan eerst.</p><ul>' + ''.join(f'<li>{x}</li>' for x in p) + '</ul>'
SAM5 = lambda s: kader('Samenvatting', s)
def OEF5(lijst, ref): return oefintro('') + hernummer(''.join(lijst)) + tool(*ref)
NZ, ZZ, GRIJS5 = '#dc2626', '#2563eb', '#64748b'
def vec(x1, y1, x2, y2, k): return pijl(x1, y1, x2, y2, k, 2.5)
def ln(x1, y1, x2, y2, k=INK, b=2, dash=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{k}" stroke-width="{b}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def kop(x, y, ang, k=INK, s=8):
    """klein pijlpuntje op een veldlijn, ang in graden (richting)"""
    a = math.radians(ang)
    return (f'<path d="M{x + s*math.cos(a):.1f},{y + s*math.sin(a):.1f} L{x - s*math.cos(a) + s*0.6*math.sin(a):.1f},{y - s*math.sin(a) - s*0.6*math.cos(a):.1f} '
            f'L{x - s*math.cos(a) - s*0.6*math.sin(a):.1f},{y - s*math.sin(a) + s*0.6*math.cos(a):.1f}Z" fill="{k}"/>')
def in_uit(x, y, uit, k=INK, r=11):
    """⊙ (uit het blad) of ⊗ (het blad in)"""
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{k}" stroke-width="2"/>'
    if uit: return o + f'<circle cx="{x}" cy="{y}" r="3" fill="{k}"/>'
    d = r * 0.6
    return o + ln(x - d, y - d, x + d, y + d, k, 2) + ln(x - d, y + d, x + d, y - d, k, 2)
def veld_in(w, h, stap=40, k='#94a3b8', uit=False, x0=30, y0=30):
    o = ''
    for x in range(x0, w, stap):
        for y in range(y0, h, stap):
            o += (f'<circle cx="{x}" cy="{y}" r="2.5" fill="{k}"/>' if uit else ln(x - 4, y - 4, x + 4, y + 4, k, 1.5) + ln(x - 4, y + 4, x + 4, y - 4, k, 1.5))
    return o


def _bveld(x, y, polen):
    """veld van 'magnetische ladingen' op de eindvlakken (N +, Z -)"""
    bx = by = 0.0
    for px, py, q in polen:
        dx, dy = x - px, y - py; r2 = dx * dx + dy * dy + 1e-6; r3 = r2 ** 1.5
        bx += q * dx / r3; by += q * dy / r3
    return bx, by
def magneetlijnen(xz, xn, cy, half, w, h, n=4, kleur=None, kanten=(1, -1), afst=None, zaad=()):
    """veldlijnen van een staafmagneet of spoel (Z-vlak op x = xz, N-vlak op x = xn).
    Elke lijn start op de middellijn boven/onder de magneet en wordt in beide zinnen gevolgd:
    vooruit tot in Z, achteruit tot in N. Zo zijn de lussen gesloten en symmetrisch."""
    kleur = kleur or GRIJS5
    polen = [(xn, cy + half * (i / 4 - 0.5) * 1.6, 1) for i in range(5)] + [(xz, cy + half * (i / 4 - 0.5) * 1.6, -1) for i in range(5)]
    mx = (xz + xn) / 2
    afst = afst or [half + 14 + k * (min(cy, h - cy) - half - 10) / n for k in range(n)]
    def volg(x, y, zin):
        pts = [(x, y)]
        for _ in range(6000):
            bx, by = _bveld(x, y, polen); L = math.hypot(bx, by) or 1
            x += zin * 2.0 * bx / L; y += zin * 2.0 * by / L
            if min(xz, xn) - 1 <= x <= max(xz, xn) + 1 and cy - half - 1 <= y <= cy + half + 1:
                pts.append((x, y)); break
            if not (-5 <= x <= w + 5 and -5 <= y <= h + 5): break
            pts.append((x, y))
        return pts
    o = ''
    for d in afst:
        for s in kanten:
            y0 = cy - s * d
            pts = volg(mx, y0, -1)[::-1] + volg(mx, y0, 1)[1:]
            path = 'M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts[::2] + [pts[-1]])
            o += f'<path d="{path}" fill="none" stroke="{kleur}" stroke-width="1.5"/>'
            bx, by = _bveld(mx, y0, polen); o += kop(mx, y0, math.degrees(math.atan2(by, bx)), kleur, 6)   # buiten de magneet: van N naar Z
    # open lijnen aan de uiteinden: vertrekken uit N of komen in Z binnen en lopen tot buiten de figuur
    for dx, dy in zaad:
        for sx in (1, -1):
            for sy in (1, -1):
                rz = 1 if xn > xz else -1
                x0, y0 = (xn + rz * dx if sx > 0 else xz - rz * dx), cy + sy * dy
                pts = volg(x0, y0, -1)[::-1] + volg(x0, y0, 1)[1:]
                path = 'M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts[::2] + [pts[-1]])
                bx, by = _bveld(x0, y0, polen)
                o += f'<path d="{path}" fill="none" stroke="{kleur}" stroke-width="1.5"/>' + kop(x0, y0, math.degrees(math.atan2(by, bx)), kleur, 6)
    # de lijnen op de as: rechts vertrekken ze uit N, links komen ze in Z binnen
    if xn > xz: o += ln(xn, cy, w - 4, cy, kleur, 1.5) + kop((xn + w) / 2, cy, 0, kleur, 6) + ln(4, cy, xz, cy, kleur, 1.5) + kop(xz / 2, cy, 0, kleur, 6)
    else: o += ln(4, cy, xn, cy, kleur, 1.5) + kop(xn / 2, cy, 180, kleur, 6) + ln(xz, cy, w - 4, cy, kleur, 1.5) + kop((xz + w) / 2, cy, 180, kleur, 6)
    return o
def naald(x, y, polen, s=13):
    bx, by = _bveld(x, y, polen); a = math.atan2(by, bx); c, sn = math.cos(a), math.sin(a)
    nx, ny, zx, zy, px, py = x + s * c, y + s * sn, x - s * c, y - s * sn, -sn * 4, c * 4
    return (f'<path d="M{nx:.1f},{ny:.1f} L{x+px:.1f},{y+py:.1f} L{x-px:.1f},{y-py:.1f} Z" fill="{NZ}"/>'
            f'<path d="M{zx:.1f},{zy:.1f} L{x+px:.1f},{y+py:.1f} L{x-px:.1f},{y-py:.1f} Z" fill="#94a3b8"/>')
# ------------------------------------------------------------------ figuren elektromagnetisme
def f_staaf(lijnen=True, naalden=False, w=600, h=300, naaldopl=None, omgekeerd=False, plaatsen=((150, 60), (450, 60), (300, 250))):
    cx, cy = 300, 150
    xn, xz = (cx - 80, cx + 80) if omgekeerd else (cx + 80, cx - 80)
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    if naaldopl is None: naaldopl = lijnen
    polen = [(xn, cy + 22 * (i / 4 - 0.5) * 1.6, 1) for i in range(5)] + [(xz, cy + 22 * (i / 4 - 0.5) * 1.6, -1) for i in range(5)]
    if lijnen: o += magneetlijnen(xz, xn, cy, 22, w, h, afst=[40, 70, 108], zaad=[(70, 40), (60, 95)])
    lz, ln_ = (cx - 80, cx) if not omgekeerd else (cx, cx - 80)
    o += f'<rect x="{lz}" y="{cy-22}" width="80" height="44" fill="{ZZ}"/><rect x="{ln_}" y="{cy-22}" width="80" height="44" fill="{NZ}"/>'
    o += t(lz + 40, cy + 7, 'Z', '#fff', 'middle', 20) + t(ln_ + 40, cy + 7, 'N', '#fff', 'middle', 20)
    if naalden:
        for x, y in plaatsen:
            o += f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
            if naaldopl: o += naald(x, y, polen)
    return svg(o, w, h)
def f_draad(uit=True, opl=True, w=300, h=260):
    cx, cy = 150, 130
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    if opl:
        for r in (40, 75, 110):
            o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRIJS5}" stroke-width="1.6"/>'
            o += kop(cx + r, cy, -90 if uit else 90, GRIJS5, 6) + kop(cx - r, cy, 90 if uit else -90, GRIJS5, 6)
    o += in_uit(cx, cy, uit, INK, 13) + t(cx, cy + 34 if not opl else h - 8, 'I ' + ('uit het blad ⊙' if uit else 'het blad in ⊗'), INK, 'middle', 12)
    return svg(o, w, h)
def f_twee_magneten(opl=False, w=640, h=300):
    """twee staafmagneten in elkaars verlengde, N van de linker tegenover Z van de rechter"""
    cy = 150
    pol = []
    for xz, xn in ((60, 220), (400, 560)):
        pol += [(xn, cy + 22 * (i / 4 - 0.5) * 1.6, 1) for i in range(5)] + [(xz, cy + 22 * (i / 4 - 0.5) * 1.6, -1) for i in range(5)]
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    for x0 in (60, 400):
        o += f'<rect x="{x0}" y="{cy-22}" width="80" height="44" fill="{ZZ}"/><rect x="{x0+80}" y="{cy-22}" width="80" height="44" fill="{NZ}"/>' + t(x0 + 40, cy + 7, 'Z', '#fff', 'middle', 20) + t(x0 + 120, cy + 7, 'N', '#fff', 'middle', 20)
    for x, y in ((310, 150), (310, 60), (310, 245), (140, 50), (600, 150)):
        o += f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        if opl: o += naald(x, y, pol)
    return svg(o, w, h)
def f_draad_zij(opl=False, w=600, h=260):
    """rechte draad in het vlak van het blad, stroom naar boven; punten P, Q links/rechts dichtbij, S rechts ver"""
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + ln(220, 20, 220, 240, '#b45309', 4) + vec(240, 170, 240, 90, INK) + t(250, 135, 'I', INK, 'start', 15)
    for x, y, n in ((170, 130, 'P'), (290, 130, 'Q'), (480, 130, 'S')):
        o += f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 3"/>' + t(x, y - 20, n, INK, 'middle', 14)
        if opl: o += in_uit(x, y, x < 220, '#2563eb', 11 if n != 'S' else 8)
    return svg(o, w, h)
def draden(opl):
    st = '<svg style="width:100%;height:auto" '
    return ('<div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center">'
            + ''.join('<div style="flex:1;min-width:200px;max-width:300px">' + f_draad(u, opl).replace('<svg ', st, 1) + '</div>' for u in (True, False)) + '</div>')
def f_spoel(polen=True, w=600, h=230, naalden=False, omgekeerd=False):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + f'<rect x="170" y="80" width="260" height="70" rx="6" fill="#e2e8f0" stroke="{GRIJS5}"/>'
    for i in range(9):
        x = 185 + i * 28
        o += f'<ellipse cx="{x}" cy="115" rx="9" ry="44" fill="none" stroke="#b45309" stroke-width="3"/>'
        o += kop(x - 9, 125, -90, '#b45309', 5) if omgekeerd else kop(x - 9, 105, 90, '#b45309', 5)   # stroom aan de voorkant naar beneden: duim (N) naar rechts
    o += ln(185, 159, 120, 200, '#b45309', 3) + ln(409, 159, 480, 200, '#b45309', 3) + (t(110, 215, '−', ZZ, 'middle', 18) + t(490, 215, '+', NZ, 'middle', 18) if omgekeerd else t(110, 215, '+', NZ, 'middle', 18) + t(490, 215, '−', ZZ, 'middle', 18))
    if polen:
        xz_, xn_ = (418, 176) if omgekeerd else (176, 418)
        o = o.replace(f'<rect width="{w}" height="{h}" fill="#fff"/>', f'<rect width="{w}" height="{h}" fill="#fff"/>' + magneetlijnen(xz_, xn_, 115, 40, w, h, kleur='#94a3b8', afst=[60, 90], zaad=[(60, 45)]), 1)
        o += (t(150, 100, 'N', NZ, 'middle', 22) + t(450, 100, 'Z', ZZ, 'middle', 22)) if omgekeerd else (t(150, 100, 'Z', ZZ, 'middle', 22) + t(450, 100, 'N', NZ, 'middle', 22))
        o += ln(200, 115, 400, 115, GRIJS5, 1.6, '5 4') + kop(300, 115, 180 if omgekeerd else 0, GRIJS5, 6)
    else:
        o += t(140, 122, '?', INK, 'middle', 22) + t(460, 122, '?', INK, 'middle', 22)
    if naalden:
        pol = [(418, 115 + 40 * (i / 4 - 0.5) * 1.6, 1) for i in range(5)] + [(176, 115 + 40 * (i / 4 - 0.5) * 1.6, -1) for i in range(5)]
        for x, y in ((60, 115), (300, 32), (540, 115), (530, 30)):
            o += f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
            if polen: o += naald(x, y, pol)
    return svg(o, w, h)
def f_assen():
    """drie loodrechte vectoren: duim (I), wijsvinger (B), middelvinger (F_L)"""
    o = '<rect width="420" height="260" fill="#fff"/>' + punt(170, 170, INK, 4)
    o += vec(170, 170, 330, 170, B) + t(340, 175, 'I (duim)', B, 'start', 14)
    o += vec(170, 170, 95, 225, G) + t(88, 245, 'B (wijsvinger)', G, 'start', 14)
    o += vec(170, 170, 170, 40, R) + t(180, 40, 'F', R, 'start', 15) + t(193, 45, 'L', R, 'start', 10) + t(205, 40, '(middelvinger)', R, 'start', 14)
    return svg(o, 520, 260)
def f_geleider(opl=False, I_rechts=True, w=600, h=280):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + veld_in(w, h, 40) + t(w - 12, 22, 'B het blad in ⊗', GRIJS5, 'end', 12)
    o += ln(60, 150, 540, 150, '#b45309', 5) + vec(130 if I_rechts else 470, 128, 210 if I_rechts else 390, 128, INK) + t(170 if I_rechts else 430, 120, 'I', INK, 'middle', 14)
    o += punt(300, 150, INK, 4)
    if opl:
        n = 4 if I_rechts else 3   # 0,40 N (theorie) of 0,30 N (oefening), 1 hokje ≙ 0,10 N
        o += vec(300, 150, 300, 150 + (-1 if I_rechts else 1) * n * HK, R) + label(310, 150 + (-1 if I_rechts else 1) * n * HK + 10, 'F', 'L', R)
    return svg(o, w, h)
def f_baan(opl=False, elektron=False, w=600, h=320):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/><rect x="200" y="20" width="380" height="290" fill="#f8fafc" stroke="#cbd5e1"/>' + veld_in(580, 310, 36, x0=218, y0=38)
    o += t(570, 40, 'B ⊗', GRIJS5, 'end', 13)
    k = ZZ if elektron else NZ
    o += vec(60, 200, 190, 200, INK) + t(120, 190, 'v', INK, 'middle', 15) + f'<circle cx="200" cy="200" r="8" fill="{k}"/>' + t(200, 205, '−' if elektron else '+', '#fff', 'middle', 13)
    if opl:
        s = 1 if elektron else -1          # proton buigt naar boven af, elektron naar beneden
        r = 55
        o += f'<path d="M200,200 A{r},{r} 0 0 {0 if s < 0 else 1} {200},{200 + s * 2 * r}" fill="none" stroke="{k}" stroke-width="2.5" stroke-dasharray="6 4"/>'
        o += vec(200, 200, 200, 200 + s * 3 * HK, R) + label(210, 200 + s * 3 * HK + (12 if s > 0 else 4), 'F', 'L', R)
    return svg(o, w, h)
def f_motor(opl=True, w=600, h=260):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/><rect x="20" y="60" width="70" height="140" fill="{NZ}"/><rect x="510" y="60" width="70" height="140" fill="{ZZ}"/>'
    o += t(55, 138, 'N', '#fff', 'middle', 24) + t(545, 138, 'Z', '#fff', 'middle', 24)
    for y in (90, 130, 170): o += ln(95, y, 505, y, '#cbd5e1', 1.5) + kop(140, y, 0, '#cbd5e1', 5)
    o += ln(300, 60, 300, 200, INK, 1.5, '4 4') + f'<line x1="220" y1="130" x2="380" y2="130" stroke="#b45309" stroke-width="3"/>' + punt(300, 130, INK, 4)
    o += in_uit(220, 130, True, '#b45309') + in_uit(380, 130, False, '#b45309')
    if opl:
        o += vec(220, 130, 220, 130 - 3 * HK, R) + label(230, 80, 'F', 'L', R) + vec(380, 130, 380, 130 + 3 * HK, R) + label(390, 200, 'F', 'L', R)
        o += f'<path d="M262,95 A50,50 0 0 1 338,95" fill="none" stroke="{G}" stroke-width="2"/>' + kop(338, 95, 40, G, 6)
    return svg(o, w, h)
def f_rails(opl=False, w=600, h=280):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + veld_in(w, h, 40) + t(w - 12, 22, 'B ⊗', GRIJS5, 'end', 13)
    o += ln(60, 70, 560, 70, INK, 4) + ln(60, 210, 560, 210, INK, 4) + ln(60, 70, 60, 210, INK, 4) + f'<rect x="48" y="120" width="24" height="40" fill="#fff" stroke="{INK}" stroke-width="2"/>' + t(84, 144, 'R', INK, 'start', 13)
    o += f'<rect x="330" y="60" width="14" height="160" fill="#b45309"/>' + punt(337, 140, INK, 4) + vec(352, 140, 352 + 4 * HK, 140, INK) + t(395, 130, 'v', INK, 'middle', 15)
    if opl:
        o += vec(358, 122, 358, 76, G) + t(368, 104, 'I', G, 'start', 15)   # inductiestroom omhoog in de staaf (naast de staaf getekend)
        o += vec(337, 140, 337 - 3 * HK, 140, R) + label(270, 128, 'F', 'L', R, 'end')
    return svg(o, w, h)
def f_magneet_spoel(opl=False, w=600, h=230):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    for i in range(7): o += f'<ellipse cx="{340 + i*24}" cy="110" rx="8" ry="44" fill="none" stroke="#b45309" stroke-width="3"/>'
    o += ln(340, 154, 340, 200, '#b45309', 2.5) + ln(484, 154, 484, 200, '#b45309', 2.5) + ln(340, 200, 484, 200, '#b45309', 2.5)
    o += '<rect x="60" y="88" width="80" height="44" fill="' + ZZ + '"/><rect x="140" y="88" width="80" height="44" fill="' + NZ + '"/>' + t(100, 117, 'Z', '#fff', 'middle', 18) + t(180, 117, 'N', '#fff', 'middle', 18)
    o += vec(150, 160, 240, 160, INK) + t(195, 180, 'magneet naar de spoel', INK, 'middle', 12)
    o += t(318, 116, '?' if not opl else 'N', NZ if opl else INK, 'middle', 20) + t(508, 116, '?' if not opl else 'Z', ZZ if opl else INK, 'middle', 20)
    if opl: o += t(412, 40, 'de spoel stoot de magneet af', G, 'middle', 13)
    return svg(o, w, h)


def f_rails2(opl=False, w=600, h=280):
    """oefening: B uit het blad, de staaf glijdt naar links"""
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + veld_in(w, h, 40, uit=True) + t(w - 12, 22, 'B ⊙', GRIJS5, 'end', 13)
    o += ln(60, 70, 560, 70, INK, 4) + ln(60, 210, 560, 210, INK, 4) + ln(60, 70, 60, 210, INK, 4) + f'<rect x="48" y="120" width="24" height="40" fill="#fff" stroke="{INK}" stroke-width="2"/>' + t(84, 144, 'R', INK, 'start', 13)
    o += f'<rect x="330" y="60" width="14" height="160" fill="#b45309"/>' + punt(337, 140, INK, 4) + vec(322, 140, 322 - 4 * HK, 140, INK) + t(280, 130, 'v', INK, 'middle', 15)
    if opl:
        o += vec(316, 122, 316, 76, G) + t(306, 104, 'I', G, 'end', 15)
        o += vec(337, 140, 337 + 3 * HK, 140, R) + label(337 + 3 * HK + 6, 128, 'F', 'L', R)
    return svg(o, w, h)
def f_magneet_spoel2(opl=False, w=600, h=230):
    """oefening: de Z-pool zit naar de spoel en je trekt de magneet weg"""
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    for i in range(7): o += f'<ellipse cx="{100 + i*24}" cy="110" rx="8" ry="44" fill="none" stroke="#b45309" stroke-width="3"/>'
    o += ln(100, 154, 100, 200, '#b45309', 2.5) + ln(244, 154, 244, 200, '#b45309', 2.5) + ln(100, 200, 244, 200, '#b45309', 2.5)
    o += f'<rect x="330" y="88" width="80" height="44" fill="{ZZ}"/><rect x="410" y="88" width="80" height="44" fill="{NZ}"/>' + t(370, 117, 'Z', '#fff', 'middle', 18) + t(450, 117, 'N', '#fff', 'middle', 18)
    o += vec(420, 160, 510, 160, INK) + t(465, 180, 'magneet weg van de spoel', INK, 'middle', 12)
    o += t(78, 116, 'Z' if opl else '?', ZZ if opl else INK, 'middle', 20) + t(268, 116, 'N' if opl else '?', NZ if opl else INK, 'middle', 20)
    if opl: o += t(172, 40, 'de spoel trekt de magneet aan', G, 'middle', 13)
    return svg(o, w, h)
def f_ring(opl=False, w=600, h=250):
    """een magneet (N onderaan) valt door een ring: 1 boven de ring, 2 onder de ring"""
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    for k, (ry, my) in enumerate(((160, 20), (70, 120))):
        cx = 150 + k * 300
        o += f'<rect x="{cx - 140}" y="6" width="280" height="238" fill="none" stroke="#e2e8f0"/>' + t(cx - 128, 26, str(k + 1), INK, 'start', 15)
        o += f'<rect x="{cx - 15}" y="{my}" width="30" height="48" fill="{ZZ}"/><rect x="{cx - 15}" y="{my + 48}" width="30" height="48" fill="{NZ}"/>'
        o += t(cx, my + 30, 'Z', '#fff', 'middle', 15) + t(cx, my + 78, 'N', '#fff', 'middle', 15) + vec(cx + 34, my + 20, cx + 34, my + 80, INK) + t(cx + 42, my + 55, 'v', INK, 'start', 14)
        o += f'<ellipse cx="{cx}" cy="{ry}" rx="62" ry="14" fill="none" stroke="#b45309" stroke-width="4"/>' + t(cx + 70, ry + 5, 'ring', '#b45309', 'start', 12)
        if opl:
            boven = 'N' if k == 0 else 'Z'
            o += t(cx - 72, ry - 8, f'boven: {boven}', NZ if boven == 'N' else ZZ, 'end', 13) + t(cx - 72, ry + 14, ('stoot af' if k == 0 else 'trekt aan'), G, 'end', 12)
    return svg(o, w, h)
def f_kader(opl=False, w=640, h=250):
    """een vierkant kader in drie standen: het veld in, helemaal in het veld, het veld uit"""
    o = f'<rect width="{w}" height="{h}" fill="#fff"/><rect x="200" y="30" width="240" height="190" fill="#f8fafc" stroke="#94a3b8" stroke-dasharray="6 4"/>'
    o += veld_in(440, 220, 32, x0=216, y0=46) + t(436, 24, 'B ⊗ (alleen in het gebied)', GRIJS5, 'end', 12)
    for x, n in ((160, '1'), (280, '2'), (400, '3')):
        o += f'<rect x="{x}" y="85" width="80" height="80" fill="none" stroke="#b45309" stroke-width="3"/>' + t(x + 40, 76, n, INK, 'middle', 15)
        if opl: o += t(x + 40, 138, {'1': '↺', '2': '0', '3': '↻'}[n], G, 'middle', 30)
    o += vec(260, 200, 340, 200, INK) + t(300, 238, 'het kader schuift met constante snelheid naar rechts', INK, 'middle', 12)
    return svg(o, w, h)
def f_generator(opl=False, w=640, h=230):
    """winding in drie standen tussen de polen, van opzij gezien"""
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    for k, (a, n) in enumerate(((90, '1'), (45, '2'), (0, '3'))):
        x0 = 10 + k * 212; cx, cy = x0 + 100, 110
        o += f'<rect x="{x0}" y="50" width="24" height="120" fill="{NZ}"/><rect x="{x0 + 176}" y="50" width="24" height="120" fill="{ZZ}"/>' + t(x0 + 12, 116, 'N', '#fff', 'middle', 14) + t(x0 + 188, 116, 'Z', '#fff', 'middle', 14)
        for y in (70, 110, 150): o += ln(x0 + 28, y, x0 + 172, y, '#cbd5e1', 1.3) + kop(x0 + 150, y, 0, '#cbd5e1', 5)
        r = math.radians(a); dx, dy = 46 * math.cos(r), -46 * math.sin(r)
        o += ln(cx - dx, cy - dy, cx + dx, cy + dy, '#b45309', 5) + punt(cx, cy, INK, 3) + t(x0 + 100, 30, n, INK, 'middle', 15)
        if opl: o += t(cx, 200, {'1': 'Φ max · U = 0', '2': 'Φ en U tussenin', '3': 'Φ = 0 · U max'}[n], G, 'middle', 12)
    return svg(o, w, h)

# ------------------------------------------------------------------ figuren kernfysica
def nucl(A, Z, X):
    return (f'<span style="display:inline-flex;align-items:center;gap:1px"><span style="display:inline-flex;flex-direction:column;font-size:.7em;line-height:1.05;text-align:right">'
            f'<span>{A}</span><span>{Z}</span></span><span>{X}</span></span>')
def kernbol(cx, cy, p, n, r=9, seed=1):
    import random
    rnd = random.Random(seed); o = ''
    tot = p + n; soorten = ['p'] * p + ['n'] * n; rnd.shuffle(soorten)
    for i, s in enumerate(soorten):
        a = i * 2.4; rr = 6 * math.sqrt(i) * r / 7
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{NZ if s == "p" else "#94a3b8"}" stroke="{INK}" stroke-width="1"/>'
    return o
def f_halvering(w=600, h=300):
    x0, y0, sx, sy = 70, 250, 60, 0.5
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    for i in range(9): o += ln(x0 + i * sx, y0, x0 + i * sx, y0 - 400 * sy, '#e2e8f0', 1)
    for j in range(0, 401, 50): o += ln(x0, y0 - j * sy, x0 + 8 * sx, y0 - j * sy, '#e2e8f0', 1) + t(x0 - 8, y0 - j * sy + 4, str(j), INK, 'end', 11)
    for i in range(0, 9): o += t(x0 + i * sx, y0 + 18, str(i * 8), INK, 'middle', 11)
    o += pijl(x0, y0, x0 + 8 * sx + 20, y0, INK, 2) + pijl(x0, y0, x0, 25, INK, 2) + t(x0 + 8 * sx + 16, y0 + 36, 't (dagen)', INK, 'end', 12) + t(x0 + 6, 22, 'N', INK, 'start', 13)
    pts = ' '.join(f'{x0 + tt/8*sx:.1f},{y0 - 400*0.5**(tt/8)*sy:.1f}' for tt in range(0, 65))
    o += f'<polyline points="{pts}" fill="none" stroke="{NZ}" stroke-width="3"/>'
    for k in (1, 2, 3):
        y = y0 - 400 * 0.5 ** k * sy; x = x0 + k * sx
        o += ln(x0, y, x, y, G, 1.5, '5 4') + ln(x, y, x, y0, G, 1.5, '5 4')
    return svg(o, w, h)
def f_doordringing(opl=True, w=620, h=240, volgorde=('papier', 'aluminium', 'lood')):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    stijl = {'papier': (6, '#fde68a'), 'aluminium': (18, '#cbd5e1'), 'lood': (60, '#64748b')}
    xs = (200, 340, 480); pos = {}
    for x, m in zip(xs, volgorde):
        b, k = stijl[m]; pos[m] = (x, b)
        o += f'<rect x="{x}" y="20" width="{b}" height="200" fill="{k}" stroke="{INK}"/>' + t(x + b / 2, 236, m, INK, 'middle', 12)
    for y, s_ in ((60, 'α'), (120, 'β'), (180, 'γ')):
        o += f'<circle cx="40" cy="{y}" r="12" fill="#fef3c7" stroke="{INK}"/>' + t(40, y + 5, s_, INK, 'middle', 14)
        if opl:
            # α stopt aan het eerste materiaal, β aan het eerste metaal, γ gaat overal door
            if s_ == 'α': eind = min(x for x, _ in pos.values()) - 2
            elif s_ == 'β': eind = min(pos[m][0] for m in ('aluminium', 'lood')) - 2
            else: eind = 600
            o += pijl(56, y, eind, y, NZ if s_ == 'α' else ZZ if s_ == 'β' else G, 2.5)
            if s_ == 'γ': o += t(570, y - 10, 'zwakker', G, 'middle', 11)
    return svg(o, w, h)
VOLG = ('papier', 'lood', 'aluminium')
def f_bind(w=600, h=280):
    x0, y0 = 70, 240
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + pijl(x0, y0, 580, y0, INK, 2) + pijl(x0, y0, x0, 20, INK, 2)
    o += t(575, 268, 'massagetal A', INK, 'end', 12) + t(x0 + 6, 14, 'bindingsenergie per nucleon (MeV)', INK, 'start', 12)
    f = lambda A: 8.8 - 4.5 * math.exp(-A / 9) - 0.0062 * max(A - 56, 0)
    pts = ' '.join(f'{x0 + A*2:.0f},{y0 - f(A)*22:.0f}' for A in range(2, 241, 2))
    o += f'<polyline points="{pts}" fill="none" stroke="{NZ}" stroke-width="3"/>' + punt(x0 + 112, y0 - f(56) * 22, INK, 4) + t(x0 + 130, y0 - f(56) * 22 + 20, 'Fe-56', INK, 'start', 12)
    o += t(x0 + 40, y0 - 40, 'fusie →', G, 'start', 13) + t(x0 + 400, y0 - 120, '← fissie', G, 'end', 13)
    for v in (2, 4, 6, 8): o += t(x0 - 8, y0 - v * 22 + 4, str(v), INK, 'end', 11)
    return svg(o, w, h)
def f_nz(opl=False, w=560, h=330):
    """vereenvoudigd rooster: Z horizontaal (88-92), N vertical (140-146) voor de vervalreeks van radium-226 → lood"""
    x0, y0, c = 80, 290, 70
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    Zs, Ns = list(range(82, 89)), list(range(124, 139, 2))
    for i in range(len(Zs) + 1): o += ln(x0 + i * c, y0, x0 + i * c, y0 - len(Ns) * 33, '#e2e8f0', 1)
    for j in range(len(Ns) + 1): o += ln(x0, y0 - j * 33, x0 + len(Zs) * c, y0 - j * 33, '#e2e8f0', 1)
    for i, z in enumerate(Zs): o += t(x0 + i * c + c / 2, y0 + 18, str(z), INK, 'middle', 11)
    o += t(x0 + len(Zs) * c, y0 + 34, 'Z', INK, 'end', 13) + t(x0 - 30, 30, 'N', INK, 'middle', 13)
    for j, n in enumerate(Ns): o += t(x0 - 8, y0 - j * 33 - 12, str(n), INK, 'end', 11)
    pos = lambda z, n: (x0 + (z - 82) * c + c / 2, y0 - (n - 124) / 2 * 33 - 16)
    kern = [(88, 138, 'Ra-226')]
    if opl: kern += [(86, 136, 'Rn-222'), (84, 134, 'Po-218'), (82, 132, 'Pb-214')]
    for z, n, s in kern:
        x, y = pos(z, n); o += f'<rect x="{x-30}" y="{y-12}" width="60" height="24" rx="4" fill="#fef3c7" stroke="#b45309"/>' + t(x, y + 5, s, INK, 'middle', 11)
    if opl:
        for (z1, n1, _), (z2, n2, _) in zip(kern, kern[1:]):
            (a, b), (c2, d) = pos(z1, n1), pos(z2, n2); o += pijl(a - 20, b + 10, c2 + 20, d - 10, NZ, 2)
    return svg(o, w, h)
def f_fissie(opl=False, w=620, h=220):
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>' + f'<circle cx="40" cy="110" r="7" fill="#94a3b8" stroke="{INK}"/>' + pijl(50, 110, 110, 110, INK, 2)
    o += kernbol(160, 110, 14, 18, 7, 2) + t(160, 175, 'U-235', INK, 'middle', 12)
    o += pijl(215, 110, 275, 110, INK, 3)
    o += kernbol(330, 70, 8, 10, 7, 3) + t(330, 120, 'Ba-141', INK, 'middle', 11) + kernbol(330, 160, 6, 8, 7, 4) + t(330, 205, 'Kr-92', INK, 'middle', 11)
    for i, y in enumerate((60, 110, 160)):
        o += pijl(390, 110, 450, y, INK, 1.6) + f'<circle cx="460" cy="{y}" r="7" fill="#94a3b8" stroke="{INK}"/>'
        if opl: o += pijl(470, y, 510, y, INK, 1.6) + kernbol(545, y, 5, 6, 5, 10 + i) + t(590, y + 4, 'U-235', INK, 'start', 9)
    o += t(460, 200, '3 neutronen', INK, 'middle', 11)
    return svg(o, w, h)

# ================================================================== T3 H1 MAGNETISCHE VERSCHIJNSELEN
m_doelen = ['de krachtwerking tussen <b>magneetpolen</b> omschrijven;', 'het verband uitleggen tussen <b>magnetische veldlijnen</b> en de <b>magnetische veldsterkte</b>;',
            'de veldlijnen tekenen bij een <b>permanente magneet</b> en bij het <b>aardmagnetisch veld</b>;', 'het ontstaan van <b>weissgebieden</b> uitleggen met de <b>spin</b> en de link leggen tussen magnetisme en bewegende lading;',
            '<b>magnetische influentie</b> bij ferromagnetische materialen uitleggen;', 'de grootheden <b>magnetische inductie</b> en <b>magnetische permeabiliteit</b> definiëren;',
            'de veldlijnen tekenen bij een <b>rechte geleider</b> en een <b>spoel</b> met de rechterhandregels, en de formules voor B gebruiken;',
            'het verschil uitleggen tussen een <b>permanente magneet</b> en een <b>elektromagneet</b>, en toepassingen geven.']
m_vk = VK5('Een <b>veld</b> en <b>veldlijnen</b> (thema 1, elektrisch veld).', '<b>Elektrische stroom</b> is bewegende lading; stroomsterkte I in A (4de jaar).',
           'De bouw van een atoom: <b>elektronen</b> rond de kern.', 'Wetenschappelijke notatie en <b>π</b> met je rekenmachine.')
m1 = f'''{kader('Magnetische polen', '<ul><li>Een magneet heeft altijd een <b>noordpool (N)</b> en een <b>zuidpool (Z)</b>. Je kunt ze niet scheiden.</li><li><b>Gelijke polen stoten af</b>, ongelijke polen trekken aan.</li></ul>')}
{figuur(f_staaf(), 'Veldlijnen van een staafmagneet: buiten de magneet van N naar Z.')}
{kader('Magnetische veldlijnen', '<ul><li>Een veldlijn wijst in elk punt de richting aan waarin de <b>noordpool van een kompasnaald</b> wijst.</li><li>Buiten de magneet lopen ze van <b>N naar Z</b>.</li><li>Hoe <b>dichter</b> de veldlijnen, hoe <b>sterker</b> het magnetisch veld (hoe groter de magnetische inductie B).</li></ul>')}
<p>De aarde is een grote magneet. De <b>magnetische zuidpool</b> ligt bij de geografische noordpool: daarom wijst de noordpool van een kompasnaald naar het noorden.</p>
{tool('elektromagnetisme.html#m1', 'Draai de magneten om in de tool')}'''
m2 = f'''{kader('Weissgebieden en influentie', '<ul><li>Elk elektron gedraagt zich door zijn <b>spin</b> als een piepklein magneetje.</li><li>In een <b>ferromagnetisch</b> materiaal (ijzer, nikkel, kobalt) richten de spins zich per gebiedje samen: de <b>weissgebieden</b>.</li><li><b>Magnetische influentie</b>: in een uitwendig magnetisch veld richten de weissgebieden zich. Het voorwerp wordt zelf magnetisch.</li></ul>')}
<p><b>Week ijzer</b> verliest zijn magnetisme meteen als je de magneet wegneemt. <b>Staal</b> blijft magnetisch: zo maak je een permanente magneet.</p>
{kader('Magnetisme komt van bewegende lading', '<ul><li>In een <b>permanente magneet</b>: de spin van de elektronen.</li><li>Bij de <b>aarde</b>: stromen van geïoniseerd, vloeibaar metaal (magma) in de buitenkern.</li></ul>')}
{tool('elektromagnetisme.html#m2', 'Breng een magneet bij ijzer in de tool')}'''
m3 = f'''{kader('Magnetische inductie en permeabiliteit', '<ul><li><b>Magnetische inductie B</b>: de grootheid die de sterkte van het magnetisch veld weergeeft, in <b>tesla (T)</b>.</li><li><b>Magnetische permeabiliteit</b> μ = μ<sub>0</sub> · μ<sub>r</sub>: zegt hoe goed een stof het veld versterkt. μ<sub>0</sub> = 1,257 · 10⁻⁶ T · m/A; lucht μ<sub>r</sub> = 1, week ijzer: μ<sub>r</sub> van enkele honderden tot duizenden; in de oefeningen reken je met 200.</li></ul>')}
{draden(True)}
{kader('Rechte stroomvoerende geleider', '<p>De veldlijnen zijn <b>cirkels</b> rond de draad. <b>Rechterhandregel</b>: omklem de draad met je rechterhand, je <b>duim</b> in de zin van de stroom. Je <b>vingers</b> wijzen de zin van de veldlijnen aan.</p><p>B = μ<sub>0</sub> · I / (2π · r)</p>')}
{figuur(f_spoel(), 'Een spoel gedraagt zich als een staafmagneet. Binnenin is het veld homogeen.')}
{kader('Stroomvoerende spoel', '<p><b>Rechterhandregel</b>: je <b>vingers</b> in de zin van de stroom door de windingen, je <b>duim</b> wijst naar de <b>noordpool</b>.</p><p>B = μ<sub>0</sub> · μ<sub>r</sub> · N · I / l&emsp;(N windingen, lengte l)</p>')}
{tool('elektromagnetisme.html#m3', 'Bekijk het veld van een draad en een spoel in de tool')}'''
m4 = f'''{kader('Elektromagneet', '<p>Een spoel met een kern van <b>week ijzer</b>. Het ijzer versterkt het veld honderden keren. Een elektromagneet kun je <b>aan- en uitschakelen</b> en sterker of zwakker maken. Een permanente magneet niet.</p>')}
{ttabel(['Toepassing', 'Wat doet de elektromagneet?'], [['relais', 'een kleine stroom schakelt een grote stroom'], ['deurbel', 'trekt een hamertje aan tegen de bel, steeds opnieuw'],
  ['automatische zekering', 'een te grote stroom maakt het veld sterk genoeg om de kring te openen'], ['schrootkraan, sorteren van metalen', 'pakt ijzer op en laat het los'],
  ['MRI-scanner', 'een heel sterk veld (enkele tesla) voor beelden van het lichaam'], ['deurontgrendeling, elektromagnetische klep', 'trekt een grendel of klep open op afstand']])}
{tool('elektromagnetisme.html#m5', 'Bekijk toepassingen van elektromagneten in de tool')}'''
def f_BI(w=600, h=300):
    x0, y0, sx, sy = 80, 250, 110, 20      # 1 A = 110 px, 1 mT = 20 px
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    for i in range(1, 5): o += ln(x0 + i * sx, y0, x0 + i * sx, y0 - 10 * sy, '#e2e8f0', 1) + t(x0 + i * sx, y0 + 20, str(i), INK, 'middle', 13)
    for j in range(2, 11, 2): o += ln(x0, y0 - j * sy, x0 + 4 * sx, y0 - j * sy, '#e2e8f0', 1) + t(x0 - 8, y0 - j * sy + 5, str(j), INK, 'end', 13)
    o += ln(x0, y0, x0 + 4 * sx + 20, y0, INK, 2) + ln(x0, y0, x0, y0 - 10 * sy - 20, INK, 2) + t(x0 + 4 * sx + 30, y0 + 5, 'I (A)', INK, 'start', 13) + t(x0 - 8, y0 - 10 * sy - 26, 'B (mT)', INK, 'start', 13)
    o += ln(x0, y0, x0 + 4 * sx, y0 - 10.0 * sy, '#2563eb', 2.5) + t(x0 + 4 * sx - 6, y0 - 10 * sy - 8, 'spoel: 30 cm lang', '#2563eb', 'end', 12)
    return svg(o, w, h)
def f_rhr4(opl=False):
    """vier kleine situaties: zoek de zin van de lorentzkracht (y van het scherm omhoog = boven)"""
    w, h, pw = 620, 200, 150
    o = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    pan = [('a', 'uit', 'I', 0, 'stroom'), ('b', 'in', 'I', 90, 'stroom'), ('c', 'rechts', 'I', 'uit', 'stroom'), ('d', 'uit', 'v', 90, 'elektron')]
    F = {'a': (0, 1), 'b': (-1, 0), 'c': (0, -1), 'd': (-1, 0)}   # in schermzin: (dx, dy) met dy > 0 = omlaag
    for i, (n, B, kind, rich, wat) in enumerate(pan):
        x0 = 8 + i * (pw + 4); cx, cy = x0 + pw / 2, 90
        o += f'<rect x="{x0}" y="8" width="{pw}" height="160" fill="#f8fafc" stroke="#e2e8f0"/>' + t(x0 + 8, 26, n, INK, 'start', 14)
        if B == 'rechts':
            for yy in (36, 150): o += ln(x0 + 10, yy, x0 + pw - 10, yy, '#94a3b8', 1.5) + kop(x0 + pw - 16, yy, 0, '#94a3b8', 6)
            o += t(x0 + pw - 8, 30, 'B', '#64748b', 'end', 13)
        else:
            for xx in range(int(x0) + 20, int(x0 + pw), 28):
                for yy in range(40, 160, 28):
                    if abs(xx - cx) > 18 or abs(yy - cy) > 18:
                        o += (f'<circle cx="{xx}" cy="{yy}" r="2.2" fill="#94a3b8"/>' if B == 'uit' else ln(xx - 3.5, yy - 3.5, xx + 3.5, yy + 3.5, '#94a3b8', 1.4) + ln(xx - 3.5, yy + 3.5, xx + 3.5, yy - 3.5, '#94a3b8', 1.4))
            o += t(x0 + pw - 8, 26, 'B ' + ('⊙' if B == 'uit' else '⊗'), '#64748b', 'end', 13)
        if rich == 'uit':
            o += in_uit(cx, cy, True, '#b45309', 11) + t(cx + 18, cy + 22, 'I', '#b45309', 'start', 14)
        else:
            a = math.radians(rich); dx, dy = math.cos(a), -math.sin(a); fx, fy = F[n]
            if kind == 'I':
                ox, oy = -fx * 16, -fy * 16      # pijl I naast de draad, aan de kant weg van de kracht
                o += ln(cx - 50 * dx, cy - 50 * dy, cx + 50 * dx, cy + 50 * dy, '#b45309', 3)
                o += vec(cx + ox - 20 * dx, cy + oy - 20 * dy, cx + ox + 20 * dx, cy + oy + 20 * dy, INK) + t(cx + 2.2 * ox, cy + 2.2 * oy + 5, 'I', INK, 'middle', 14)
            else:
                o += vec(cx, cy, cx + 38 * dx, cy + 38 * dy, INK) + t(cx + 12, cy - 30, 'v', INK, 'start', 14)
                o += f'<circle cx="{cx}" cy="{cy}" r="8" fill="{ZZ}"/>' + t(cx, cy + 4, '−', '#fff', 'middle', 13)
        if opl:
            fx, fy = F[n]; o += vec(cx, cy, cx + 36 * fx, cy + 36 * fy, '#dc2626') + t(cx + 36 * fx + (14 if fy else 0) + (-6 if fx < 0 else 6 if fx else 0), cy + 36 * fy + (18 if fy > 0 else 10 if fy < 0 else -8), 'F', '#dc2626', 'middle', 13)
        o += t(cx, 186, wat, INK, 'middle', 12)
    return svg(o, w, 200)
PL1 = ((120, 240), (300, 40), (480, 150))
m_oef = [
 oef_fig('opl_x', 0, 'Tekenen: kompassen bij twee magneten', 'Twee staafmagneten liggen in elkaars verlengde. Teken in elk kompas de naald met de noordpool in het rood. Trekken de magneten elkaar aan of stoten ze af?', f_twee_magneten(False),
   [('Tussen de magneten', 'de N-pool links staat tegenover de Z-pool rechts: de veldlijnen lopen recht van N naar Z, de naald wijst naar rechts'), ('Boven en onder de opening', 'ook daar lopen de veldlijnen van N naar Z: de naald wijst ongeveer naar rechts'), ('Boven de linker magneet', 'buiten een magneet lopen de veldlijnen van N naar Z: hier dus naar links'), ('Rechts', 'de veldlijnen vertrekken uit de N-pool van de rechter magneet: de naald wijst naar rechts'), ('Kracht', 'N tegenover Z: ze trekken elkaar aan')],
   'Twee magneten met N tegenover Z gedragen zich als één lange magneet.', f_twee_magneten(True)),
 oef_fig('opl_x', 0, 'Tekenen: het veld naast een draad', 'Een rechte draad ligt in het vlak van het blad. De stroom loopt naar boven.<ol class="deelvragen" type="a"><li>Wijst het magnetisch veld in P, Q en S het blad in (⊗) of uit het blad (⊙)? Teken het symbool.</li><li>Waar is het veld het sterkst: in Q of in S?</li></ol>', f_draad_zij(False),
   [('Regel', 'duim in de zin van de stroom (naar boven); je vingers draaien rond de draad'), ('P', 'links van de draad komen je vingers naar je toe: uit het blad ⊙'), ('Q en S', 'rechts gaan je vingers het blad in: ⊗'), ('Sterkst', 'in Q: dichter bij de draad is het veld sterker')],
   'Links ⊙, rechts ⊗; het veld wordt zwakker als je verder van de draad gaat.', f_draad_zij(True)),
 oef_fig('opl_x', 0, 'Polen van een spoel', 'Welke kant van de spoel is de noordpool? Gebruik de rechterhandregel. De stroom loopt nu aan de voorkant van de windingen naar boven.', f_spoel(False, omgekeerd=True),
   [('Regel', 'vingers in de zin van de stroom door de windingen'), ('Duim', 'wijst naar links: daar is de noordpool')], 'Links N, rechts Z.', f_spoel(True, omgekeerd=True)),
 oef('opl_x', 0, 'Rekenen: een rechte geleider', 'Door een rechte draad loopt 10 A. Bereken de magnetische inductie op 5,0 cm van de draad. Hoeveel keer kleiner is B op 10 cm?', [
   ('Formule', 'B = μ<sub>0</sub> · I / (2π · r)'), ('Invullen', 'B = μ<sub>0</sub> · I / (2π · r) = 1,257 · 10⁻⁶ T·m/A · 10 A / (2π · 0,050 m) = 4,001 · 10⁻⁵ T'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 4,001 · 10⁻⁵ T ≈ 4,0 · 10⁻⁵ T'), ('10 cm', 'dubbele afstand: B is 2 keer kleiner, 2,0 · 10⁻⁵ T')], 'B = 4,0 · 10⁻⁵ T.'),
 oef('opl_x', 0, 'Rekenen: een spoel', 'Een spoel van 20 cm heeft 500 windingen. Er loopt 2,0 A door.<ol class="deelvragen" type="a"><li>Bereken de magnetische inductie in de spoel zonder kern.</li><li>Bereken de magnetische inductie met een kern van week ijzer (relatieve permeabiliteit: 200).</li></ol>', [
   ('a', 'B = μ<sub>0</sub> · μ<sub>r</sub> · N · I / l = 1,257 · 10⁻⁶ T·m/A · 1 · 500 · 2,0 A / 0,20 m = 6,285 · 10⁻³ T'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 6,285 · 10⁻³ T ≈ 6,3 · 10⁻³ T'), ('b', '200 keer groter: 1,3 T')], 'De ijzeren kern maakt een sterke elektromagneet.'),
 oef_fig('opl_x', 0, 'Tekenen: kompassen rond een spoel', 'De stroom loopt aan de voorkant van de windingen naar beneden.<ol class="deelvragen" type="a"><li>Bepaal de noordpool van de spoel.</li><li>Teken in elk kompas de naald met de noordpool in het rood.</li></ol>', f_spoel(False, naalden=True),
   [('a', 'rechterhandregel: vingers met de stroom mee, de duim wijst naar rechts: rechts is N'), ('b', 'de naald ligt langs de veldlijn; de rode noordpool wijst in de zin van de veldlijn: buiten de spoel van N naar Z')],
   'Links van de spoel wijst de naald naar de spoel (naar Z), rechts weg van de spoel (weg van N), boven de spoel naar links.', f_spoel(True, naalden=True)),
 oef('opl_x', 0, 'Lezen: B in een spoel', f'De grafiek toont de magnetische inductie in een spoel van 30 cm lang, zonder kern.{figuur(f_BI(), "Magnetische inductie in functie van de stroomsterkte.")}<ol class="deelvragen" type="a"><li>Lees de magnetische inductie af bij 2,0 A.</li><li>Wat gebeurt er met de magnetische inductie als de stroomsterkte verdubbelt?</li><li>Bereken het aantal windingen.</li><li>Een tweede spoel is even lang, maar heeft twee keer zoveel windingen. Hoe ligt haar grafiek?</li></ol>', [
   ('a', 'B = 5,0 mT'), ('b', 'een rechte door de oorsprong: B verdubbelt ook'), ('c', 'N = B · l / (μ<sub>0</sub> · I) = 5,0 · 10⁻³ T · 0,30 m / (1,257 · 10⁻⁶ T·m/A · 2,0 A) = 596,7 windingen'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 596,7 windingen ≈ 6,0 · 10² windingen'),
   ('d', 'ook een rechte door de oorsprong, maar twee keer zo steil')], 'B is recht evenredig met I; meer windingen geeft een steilere rechte.'),
 oef('opl_x', 0, 'Redeneren: een schroevendraaier', 'Je wrijft met een magneet over een stalen schroevendraaier. Daarna trekt hij schroefjes aan. Verklaar met weissgebieden. Waarom gaat dat niet met een koperen schroevendraaier?', [
   ('Staal', 'de weissgebieden richten zich in het veld van de magneet en blijven gericht'), ('Koper', 'geen ferromagnetisch materiaal: er zijn geen weissgebieden')], 'Alleen ferromagnetische stoffen kan je magnetiseren.')]
m_sam = '''<p>Een magneet heeft een <b>N</b>- en een <b>Z</b>-pool. Gelijke polen stoten af. Veldlijnen: buiten de magneet van N naar Z; dichter = sterker veld.</p>
<p><b>Weissgebieden</b>: gebiedjes met gelijk gerichte elektronenspins. <b>Magnetische influentie</b>: de weissgebieden richten zich in een uitwendig veld. Magnetisme komt van <b>bewegende lading</b>.</p>
<p><b>Rechte geleider</b>: cirkelvormige veldlijnen, B = μ<sub>0</sub> · I / (2π · r). <b>Spoel</b>: B = μ<sub>0</sub> · μ<sub>r</sub> · N · I / l. Rechterhandregels: duim = stroom (draad) of duim = N-pool (spoel).</p>
<p><b>Elektromagneet</b>: spoel met ijzeren kern, aan en uit te schakelen. Toepassingen: relais, deurbel, zekering, MRI.</p>'''
C_m = dict(delen=[
 D5('Een magneet heeft altijd twee polen. De veldlijnen tonen de richting van het veld: van N naar Z.',
   ('Een kompas', 'Waarom wijst de noordpool van een kompasnaald naar het noorden?',
    [('Regel', 'ongelijke polen trekken aan.'), ('Aarde', 'bij de geografische noordpool ligt de magnetische zuidpool van de aarde.'), ('Besluit', 'de noordpool van de naald wordt naar die zuidpool getrokken.')]),
   [('Wat gebeurt er als je een staafmagneet doormidden breekt?', 'Je krijgt twee kleinere magneten, elk met een N- en een Z-pool.'), ('Hoe zie je op een tekening waar het veld het sterkst is?', 'Waar de veldlijnen het dichtst bij elkaar liggen.')],
   ([('Wat is een veldlijn bij een elektrisch veld?', 'de richting van de kracht op een positieve lading')], [('N tegenover N?', 'afstoten'), ('Veldlijnen buiten de magneet: van … naar …', 'N naar Z', 'Z naar N')],
    [('Waar is het veld het sterkst?', 'waar de veldlijnen het dichtst liggen')])),
 D5('Elektronen gedragen zich door hun spin als kleine magneetjes. In ijzer liggen ze per gebiedje gelijk: de weissgebieden.',
   ('Een paperclip', 'Een paperclip hangt aan een magneet en trekt zelf een tweede paperclip aan. Verklaar.',
    [('Ferromagnetisch', 'de paperclip is van staal, met weissgebieden.'), ('Influentie', 'in het veld van de magneet richten de weissgebieden zich.'), ('Gevolg', 'de paperclip wordt zelf een magneet en trekt de tweede aan.')]),
   [('Waarom blijft staal magnetisch en week ijzer niet?', 'In staal blijven de weissgebieden gericht; in week ijzer draaien ze meteen terug.'), ('Waar komt het magnetisch veld van de aarde vandaan?', 'Van stromen van geïoniseerd, vloeibaar metaal in de buitenkern.')],
   ([('Noem een ferromagnetisch metaal.', 'ijzer, nikkel of kobalt')], [('Weissgebied: wat is gelijk gericht?', 'de elektronenspins'), ('Koper: ferromagnetisch?', 'nee')], [('Influentie = …', 'een voorwerp wordt magnetisch in een uitwendig veld')])),
 D5('Elke stroom maakt een magnetisch veld. Rond een draad zijn het cirkels; in een spoel is het veld homogeen, zoals bij een staafmagneet.',
   ('De sterkte van een spoel', 'Hoe kan je het veld in een spoel sterker maken? Leg uit met de formule.',
    [('Formule', 'B = μ<sub>0</sub> · μ<sub>r</sub> · N · I / l.'), ('Groter', 'meer windingen N, een grotere stroom I, een kortere spoel l.'), ('Kern', 'een ijzeren kern: μ<sub>r</sub> ≈ 200 in plaats van 1.')]),
   [('Waarom wordt B rond een draad kleiner als je verder gaat?', 'B is omgekeerd evenredig met de afstand r.'), ('Wat zegt de permeabiliteit van een stof?', 'Hoe goed die stof het magnetisch veld versterkt.')],
   ([('Eenheid van stroomsterkte?', 'ampère')], [('Eenheid van B?', 'tesla (T)'), ('Draad: vorm van de veldlijnen?', 'cirkels', 'rechte lijnen')], [('Spoel: wat wijst de duim aan?', 'de noordpool')]),
   'Bij de <b>draad</b> wijst de duim de <b>stroom</b> aan. Bij de <b>spoel</b> wijst de duim de <b>noordpool</b> aan.'),
 D5('Een elektromagneet is een spoel met een ijzeren kern. Je kan hem aan- en uitzetten.',
   ('Een schrootkraan', 'Waarom gebruikt een schrootkraan een elektromagneet en geen permanente magneet?',
    [('Oppakken', 'met stroom is de elektromagneet heel sterk en pakt hij het ijzer op.'), ('Loslaten', 'zet je de stroom uit, dan valt het ijzer.'), ('Permanent', 'een permanente magneet kan je niet uitzetten.')]),
   [('Waarom gebruikt men week ijzer als kern?', 'Het versterkt het veld en verliest zijn magnetisme meteen als de stroom stopt.'), ('Hoe werkt een relais?', 'Een kleine stroom maakt een elektromagneet die een schakelaar voor een grote stroom sluit.')],
   ([('Wat is een spoel?', 'een draad met veel windingen')], [('Elektromagneet uitzetten?', 'stroom onderbreken'), ('Kern van een elektromagneet?', 'week ijzer', 'koper')], [('Noem één toepassing.', 'relais, deurbel, zekering, MRI')]))],
 uitd=[('Uitdaging · Twee draden', 'Twee evenwijdige draden liggen 10 cm uit elkaar. In beide loopt 5,0 A, in dezelfde zin. Bereken de magnetische inductie van draad 1 ter hoogte van draad 2. Teken (in bovenaanzicht, ⊙ ⊙) het veld van draad 1 bij draad 2.',
        [('B', 'B = μ<sub>0</sub> · I / (2π · r) = 1,257 · 10⁻⁶ T·m/A · 5,0 A / (2π · 0,10 m) = 1 · 10⁻⁵ T'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,0 · 10⁻⁵ T'), ('Richting', 'cirkel rond draad 1 tegen de wijzerzin: bij draad 2 (rechts) wijst B naar boven')],
        'B = 1,0 · 10⁻⁵ T.', 'Gebruik eerst de formule voor een rechte geleider. Bepaal daarna de zin met de rechterhandregel. Teken de veldlijn door draad 2.'),
       ('Uitdaging · Een MRI-scanner', 'Een MRI-spoel van 1,5 m lang moet een veld van 1,5 T maken, zonder ijzeren kern. Ze heeft 2000 windingen. Hoe groot moet de stroom zijn? Waarom gebruikt men supergeleidende draad?',
        [('Formule', 'I = B · l / (μ<sub>0</sub> · N)'), ('Invullen', 'I = B · l / (μ<sub>0</sub> · N) = 1,5 T · 1,5 m / (1,257 · 10⁻⁶ T·m/A · 2000) = 895 A'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 895 A ≈ 8,9 · 10² A'), ('Supergeleider', 'zonder weerstand wordt zo’n grote stroom niet warm (geen joule-effect)')],
        'Bijna 900 A.', 'Vorm de formule van de spoel om.'),
       ('Uitdaging · Het kompas in de buurt van een kabel', 'Je legt een kompas onder een kabel die van zuid naar noord loopt. Er gaat een grote stroom door. Wat doet de naald? Leg uit met de rechterhandregel.',
        [('Veld', 'onder de kabel wijst het veld van de stroom naar het westen (of oosten, afhankelijk van de stroomzin)'), ('Naald', 'de naald draait weg van het noorden, in de richting van het totale veld')],
        'De naald wijkt af: Ørsted ontdekte zo in 1820 het verband tussen stroom en magnetisme.', None)],
 begrip=[('magnetische pool', 'noordpool (N) of zuidpool (Z) van een magneet'), ('magnetische veldlijn', 'toont de richting van het veld; buiten de magneet van N naar Z'),
         ('weissgebied', 'gebied met gelijk gerichte elektronenspins'), ('ferromagnetisch', 'ijzer, nikkel, kobalt en legeringen'), ('magnetische influentie', 'een voorwerp wordt magnetisch in een uitwendig veld'),
         ('magnetische inductie B', 'sterkte van het magnetisch veld, in tesla (T)'), ('magnetische permeabiliteit μ', 'μ<sub>0</sub> · μ<sub>r</sub>; hoe goed een stof het veld versterkt'),
         ('spoel', 'draad met veel windingen; gedraagt zich als een staafmagneet'), ('elektromagneet', 'spoel met een kern van week ijzer')])

# ================================================================== T3 H2 KRACHT OP EEN ELEKTRISCHE STROOM
k_doelen = ['de <b>lorentzkracht</b> op een geleider tekenen en de formule gebruiken;', 'de krachtwerking tussen twee evenwijdige stroomvoerende geleiders uitleggen (niet te kennen voor evaluatie);',
            'toepassingen van de lorentzkracht toelichten (luidspreker, noorderlicht);', 'de lorentzkracht op een <b>bewegende lading</b> tekenen en berekenen, en de baan tekenen;',
            'de Hall-sensor, de magnetische schermwerking van de aarde en het noorderlicht kort uitleggen;', 'de krachtwerking op een winding en de werking van een <b>gelijkstroommotor</b> uitleggen.']
k_vk = VK5('Het magnetisch veld B en de <b>rechterhandregel</b> voor een draad (hoofdstuk 1).', 'Lading Q in coulomb; elektron en proton: 1,60 · 10⁻¹⁹ C (thema 1).',
           '<b>sin α</b> met je rekenmachine.', 'Een <b>krachtmoment</b> en een <b>koppel</b> (3de jaar).')
l1 = f'''<p>Een draad met stroom in een magnetisch veld krijgt een kracht: de <b>lorentzkracht</b> F<sub>L</sub>.</p>
{kader('Lorentzkracht op een geleider', '<p>F<sub>L</sub> = B · I · l · sin α&emsp;(α: hoek tussen stroom en veld; l: lengte in het veld)</p><p>F<sub>L</sub> staat altijd <b>loodrecht</b> op I en op B.</p>')}
{kader('Rechterhandregel', '<p>Houd duim, wijsvinger en middelvinger loodrecht op elkaar. <b>Duim = I</b>, <b>wijsvinger = B</b>, <b>middelvinger = F<sub>L</sub></b>.</p>')}
{figuur(f_assen(), 'De drie vingers van je rechterhand staan loodrecht op elkaar.')}
{figuur(f_geleider(True), 'B het blad in, I naar rechts: de lorentzkracht wijst naar boven.')}
<p><b>Toepassingen.</b> In een <b>luidspreker</b> (ook in je oortjes) zit een spoel in het veld van een magneet. De wisselstroom van de muziek doet de spoel en het membraan heen en weer bewegen. Twee evenwijdige draden met stroom in dezelfde zin <b>trekken elkaar aan</b> (niet te kennen voor de toets).</p>
{tool('elektromagnetisme.html#k1', 'Verander I en B in de tool')}'''
l2 = f'''{kader('Lorentzkracht op een bewegende lading', '<p>F<sub>L</sub> = Q · v · B · sin α</p><p>Rechterhandregel: <b>duim = v</b> (positieve lading), wijsvinger = B, middelvinger = F<sub>L</sub>. Bij een <b>negatieve lading</b> is F<sub>L</sub> tegengesteld.</p>')}
{figuur(f_baan(True), 'Een proton vliegt een veld het blad in binnen. F<sub>L</sub> staat loodrecht op v: het proton beschrijft een cirkelbaan.')}
{kader('Cirkelbaan', '<p>De lorentzkracht is de middelpuntzoekende kracht: Q · v · B = m · v² / r, dus</p><p>r = m · v / (Q · B)</p><p>De snelheid verandert van <b>richting</b>, niet van grootte.</p>')}
{ttabel(['Toepassing', 'Uitleg'], [['Hall-sensor', 'de lorentzkracht duwt elektronen naar één kant van een plaatje: er ontstaat een kleine spanning. Zo meet je een magnetisch veld (gsm-kompas, snelheidsmeter).'],
  ['schermwerking van de aarde', 'geladen deeltjes uit de zonnewind worden door het aardmagnetisch veld afgebogen en bereiken het aardoppervlak niet.'],
  ['noorderlicht', 'bij de polen spiralen de deeltjes langs de veldlijnen de atmosfeer in en laten de luchtmoleculen licht geven.']])}
{tool('elektromagnetisme.html#k3', 'Stuur een proton of een elektron door het veld in de tool')}'''
l3 = f'''{figuur(f_motor(), 'Zijaanzicht van een winding in een veld van N naar Z. Op de twee zijden werken tegengestelde lorentzkrachten: een koppel.')}
{kader('De gelijkstroommotor', '<ul><li>Op een winding met stroom in een magnetisch veld werken twee tegengestelde lorentzkrachten: een <b>krachtkoppel</b> doet de winding <b>draaien</b>.</li><li>De <b>commutator</b> (gespleten ring met borstels) keert de stroomzin om telkens als de winding verticaal staat. Zo blijft de draaizin dezelfde.</li><li>Een motor zet <b>elektrische energie</b> om in <b>bewegingsenergie</b>.</li></ul>')}
{tool('elektromagnetisme.html#k5', 'Laat de motor draaien, met en zonder commutator')}'''
k_oef = [
 oef_fig('opl_x', 0, 'Tekenen: rechterhandregel in vier situaties', 'Teken in elke situatie de zin van de lorentzkracht. Let op: in d beweegt een elektron.', f_rhr4(False),
   [('a', 'duim = I naar rechts, wijsvinger uit het blad → middelvinger naar beneden'), ('b', 'duim = I naar boven, wijsvinger het blad in → naar links'), ('c', 'duim = I uit het blad, wijsvinger naar rechts → naar boven'), ('d', 'voor een positieve lading: duim = v naar boven, wijsvinger uit het blad → naar rechts; een elektron is negatief: naar links')],
   'a omlaag · b links · c omhoog · d links.', f_rhr4(True)),
 oef_fig('opl_x', 0, 'Tekenen: de lorentzkracht op een draad', 'Een draad van 20 cm ligt in een veld van 0,50 T (het blad in). Er loopt 3,0 A naar links.<ol class="deelvragen" type="a"><li>Bereken de lorentzkracht.</li><li>Teken ze in het punt. Schaal: 1 hokje ≙ 0,10 N.</li></ol>', f_geleider(False, I_rechts=False),
   [('a', 'F<sub>L</sub> = B · I · l = 0,50 T · 3,0 A · 0,20 m = 0,3 N'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,30 N'), ('b', 'rechterhandregel: duim naar links, wijsvinger het blad in → middelvinger naar beneden; 3 hokjes')], 'F<sub>L</sub> = 0,30 N naar beneden.', f_geleider(True, I_rechts=False)),
 oef_fig('opl_x', 0, 'Tekenen: de baan van een elektron', 'Een elektron vliegt een magnetisch veld binnen dat het blad in wijst. Teken de lorentzkracht op het elektron in het punt waar het binnenkomt en schets de baan.', f_baan(False, True),
   [('Rechterhandregel', 'duim = v naar rechts, wijsvinger het blad in → middelvinger naar boven'), ('Elektron', 'negatief: F<sub>L</sub> omgekeerd, naar beneden'), ('Baan', 'een cirkelboog die naar beneden afbuigt')],
   'Het elektron buigt naar beneden af.', f_baan(True, True)),
 oef('opl_x', 0, 'Rekenen: een proton', 'Een proton (m = 1,67 · 10⁻²⁷ kg) vliegt met 2,0 · 10⁶ m/s loodrecht een veld van 0,10 T binnen.<ol class="deelvragen" type="a"><li>Bereken de lorentzkracht.</li><li>Bereken de straal van de cirkelbaan.</li></ol>', [
   ('a', 'F<sub>L</sub> = Q · v · B = 1,60 · 10⁻¹⁹ C · 2,0 · 10⁶ m/s · 0,10 T = 3,2 · 10⁻¹⁴ N'), ('b', 'r = m · v / (Q · B) = 1,67 · 10⁻²⁷ kg · 2,0 · 10⁶ m/s / (1,60 · 10⁻¹⁹ C · 0,10 T) = 0,2087 m'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,2087 m ≈ 0,21 m')], 'r = 21 cm.'),
 oef('opl_x', 0, 'Omvormen', '<ol class="deelvragen" type="a"><li>Op een draad van 0,30 m met 5,0 A werkt 0,12 N (loodrecht op het veld). Bereken de magnetische inductie.</li><li>Hoe groot is de lorentzkracht als de draad evenwijdig met het veld ligt?</li></ol>', [
   ('a', 'B = F<sub>L</sub> / (I · l) = 0,12 N / (5,0 A · 0,30 m) = 0,08 T'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,080 T'), ('b', 'α = 0°: sin 0° = 0, dus F<sub>L</sub> = 0 N')], 'Evenwijdig met het veld: geen kracht.'),
 oef('opl_x', 0, 'Redeneren: de motor', 'Waarom heeft een gelijkstroommotor een commutator nodig? Wat gebeurt er zonder?', [
   ('Commutator', 'keert de stroom om als de winding verticaal staat: de koppel blijft in dezelfde draaizin werken'), ('Zonder', 'de winding schommelt heen en weer rond de verticale stand')], 'Zonder commutator draait de motor niet rond.'),
 oef('opl_x', 0, 'Redeneren: noorderlicht', 'Waarom zie je het noorderlicht vooral dicht bij de polen?', [
   ('Lorentzkracht', 'geladen deeltjes worden afgebogen en spiralen langs de veldlijnen'), ('Polen', 'daar komen de veldlijnen de aarde binnen: de deeltjes bereiken er de atmosfeer')], 'De veldlijnen leiden de deeltjes naar de polen.')]
k_sam = '''<p><b>Lorentzkracht op een geleider</b>: F<sub>L</sub> = B · I · l · sin α, loodrecht op I en B. Rechterhandregel: duim = I, wijsvinger = B, middelvinger = F<sub>L</sub>.</p>
<p><b>Op een bewegende lading</b>: F<sub>L</sub> = Q · v · B · sin α (duim = v; negatieve lading: omgekeerd). Cirkelbaan met r = m · v / (Q · B). Toepassingen: Hall-sensor, schermwerking van de aarde, noorderlicht, luidspreker.</p>
<p><b>Gelijkstroommotor</b>: een koppel van lorentzkrachten doet de winding draaien; de commutator keert de stroom om. Elektrische energie → bewegingsenergie.</p>'''
C_k = dict(delen=[
 D5('Een stroom in een magnetisch veld krijgt een kracht, loodrecht op de stroom en op het veld. De rechterhandregel geeft de zin.',
   ('Een draad in een veld', 'Een draad van 10 cm met 3,0 A ligt loodrecht op een veld van 0,20 T. Hoe groot is de kracht?',
    [('Formule', 'F<sub>L</sub> = B · I · l · sin α, met α = 90°, want de draad staat loodrecht op het veld.'), ('Invullen', 'F<sub>L</sub> = 0,20 T · 3,0 A · 0,10 m · 1 = 0,06 N.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,060 N'), ('Zin', 'met de rechterhandregel: duim = I, wijsvinger = B, middelvinger = F<sub>L</sub>.')]),
   [('Wanneer is de lorentzkracht op een draad nul?', 'Als de draad evenwijdig met het veld ligt: sin 0° = 0.'), ('Een draad van 0,20 m voert een stroom van 3,0 A, loodrecht op een magnetisch veld van 0,50 T. Bereken de lorentzkracht.', 'F<sub>L</sub> = B · I · l = 0,50 T · 3,0 A · 0,20 m = 0,30 N.')],
   ([('Eenheid van B?', 'tesla')], [('Duim = …', 'I', 'B'), ('Middelvinger = …', 'F<sub>L</sub>')], [('Stroom omkeren: kracht?', 'keert om')]),
   'Gebruik altijd je <b>rechter</b>hand. Met je linkerhand vind je de omgekeerde zin.'),
 D5('Ook een losse lading krijgt een lorentzkracht. Die staat altijd loodrecht op de snelheid: de baan wordt een cirkel.',
   ('Een elektron in een veld', 'Waarom verandert de snelheid van een elektron in een magnetisch veld niet van grootte?',
    [('Richting kracht', 'F<sub>L</sub> staat altijd loodrecht op v.'), ('Arbeid', 'een kracht loodrecht op de beweging verricht geen arbeid: W = 0.'), ('Gevolg', 'de kinetische energie blijft gelijk: alleen de richting verandert.')]),
   [('Waarom buigen een proton en een elektron naar verschillende kanten af?', 'Ze hebben een tegengestelde lading: de lorentzkracht is tegengesteld.'), ('Een proton (lading 1,60 · 10⁻¹⁹ C) beweegt met 2,0 · 10⁵ m/s loodrecht op een magnetisch veld van 0,10 T. Bereken de lorentzkracht.', 'F<sub>L</sub> = Q · v · B = 1,60 · 10⁻¹⁹ C · 2,0 · 10⁵ m/s · 0,10 T = 3,2 · 10⁻¹⁵ N.')],
   ([('Lading van een proton?', '+1,60 · 10⁻¹⁹ C')], [('Negatieve lading: F<sub>L</sub>?', 'tegengesteld'), ('Snellere lading: grotere of kleinere straal?', 'grotere')], [('r = …', 'm · v / (Q · B)')]),
   'Bij een <b>negatieve</b> lading draai je de zin van F<sub>L</sub> om.'),
 D5('Op de twee zijden van een winding werken tegengestelde lorentzkrachten. Samen doen ze de winding draaien.',
   ('Sneller draaien', 'Hoe kan je een gelijkstroommotor sneller of krachtiger laten draaien?',
    [('Formule', 'F<sub>L</sub> = B · I · l.'), ('Meer kracht', 'een grotere stroom, een sterker veld, meer windingen.'), ('Besluit', 'meer kracht geeft een groter koppel.')]),
   [('Wat doet de commutator?', 'Hij keert de stroomzin om als de winding verticaal staat.'), ('Welke energieomzetting gebeurt in een motor?', 'Elektrische energie wordt bewegingsenergie.')],
   ([('Wat is een koppel?', 'twee even grote, tegengestelde krachten op verschillende werklijnen')], [('Motor: energie in → uit?', 'elektrisch → beweging'), ('Zonder commutator?', 'schommelen')], [('Waarom draait de winding?', 'koppel van lorentzkrachten')]))],
 uitd=[('Uitdaging · De massaspectrometer', 'Twee ionen met dezelfde lading (1,60 · 10⁻¹⁹ C) en snelheid (1,0 · 10⁵ m/s) komen in een veld van 0,20 T. Het ene heeft massa 2,0 · 10⁻²⁶ kg, het andere 2,2 · 10⁻²⁶ kg. Bereken beide stralen. Hoe gebruik je dit om isotopen te scheiden?',
        [('r₁', '2,0 · 10⁻²⁶ · 1,0 · 10⁵ / (1,60 · 10⁻¹⁹ · 0,20) = 0,063 m'), ('r₂', '0,069 m'), ('Scheiden', 'zwaardere ionen maken een grotere cirkel en komen op een andere plaats terecht')],
        'De stralen verschillen 6 mm: zo meet je massa’s.', 'Schrijf r = m · v / (Q · B). Wat is gelijk voor beide ionen, wat verschilt? Reken dan beide stralen.'),
       ('Uitdaging · Een zwevende draad', 'Een koperdraad van 10 g en 20 cm ligt horizontaal in een horizontaal veld van 0,25 T, loodrecht erop. Hoe groot moet de stroom zijn om de draad te laten zweven? In welke zin moet hij lopen als B het blad in wijst?',
        [('Evenwicht', 'F<sub>L</sub> = F<sub>z</sub> = m · g = 0,010 kg · 9,81 N/kg = 0,098 N'), ('Stroom', 'I = F<sub>L</sub> / (B · l) = 0,098 N / (0,25 T · 0,20 m) = 1,96 A'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,96 A ≈ 2,0 A'), ('Zin', 'F<sub>L</sub> naar boven met B het blad in: I naar rechts')],
        'I = 2,0 A naar rechts.', 'Teken eerst de krachten.'),
       ('Uitdaging · Een elektronenstraal', 'In een oude tv-buis vliegen elektronen met 1,0 · 10⁷ m/s. Een magneet bij het scherm maakt een veld van 1,0 · 10⁻³ T. Bereken de straal van de baan (massa van een elektron: 9,11 · 10⁻³¹ kg). Waarom vervormt het beeld als je een magneet bij zo’n scherm houdt?',
        [('r', 'r = m · v / (Q · B) = 9,11 · 10⁻³¹ kg · 1,0 · 10⁷ m/s / (1,60 · 10⁻¹⁹ C · 1,0 · 10⁻³ T) = 0,05694 m'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,05694 m ≈ 0,057 m'), ('Beeld', 'de elektronen worden afgebogen en raken het scherm op een andere plaats')],
        'r = 5,7 cm.', None)],
 begrip=[('lorentzkracht F<sub>L</sub>', 'kracht van een magnetisch veld op een stroom of een bewegende lading'), ('rechterhandregel', 'duim = I (of v), wijsvinger = B, middelvinger = F<sub>L</sub>'),
         ('cirkelbaan', 'baan van een lading loodrecht op B; r = m · v / (Q · B)'), ('Hall-sensor', 'meet een magnetisch veld met de lorentzkracht op elektronen'), ('noorderlicht', 'licht door geladen deeltjes die bij de polen de atmosfeer binnenkomen'),
         ('krachtkoppel', 'twee tegengestelde krachten die een winding doen draaien'), ('commutator', 'keert de stroom in de winding om'), ('gelijkstroommotor', 'zet elektrische energie om in bewegingsenergie')])

# ================================================================== T3 H3 ELEKTROMAGNETISCHE INDUCTIE
i_doelen = ['de inductiewet van <b>Faraday</b> toelichten en de <b>magnetische flux</b> definiëren;', 'de wet van <b>Lenz</b> toelichten en toepassen (polariteit, zin van de inductiestroom);',
            'een <b>bewegende geleider</b> in een homogeen veld verklaren, ook met de lorentzkracht;', 'uitleggen wat <b>wervelstromen</b> zijn en toepassingen herkennen (elektromagnetische rem, inductiekookplaat);',
            'de werking van een <b>transformator</b> verklaren (illustratief);', 'de onderdelen van een <b>generator</b> kennen en uitleggen hoe <b>wisselspanning</b> ontstaat;', 'het verschil uitleggen tussen een <b>motor</b> en een <b>generator</b>.']
i_vk = VK5('De <b>lorentzkracht</b> en de rechterhandregel (hoofdstuk 2).', 'Het veld van een <b>spoel</b>: waar is de noordpool? (hoofdstuk 1)', '<b>cos α</b> met je rekenmachine.', 'De <b>wet van behoud van energie</b> (4de jaar).')
i1 = f'''{kader('Magnetische flux', '<p>Φ = B · A · cos α&emsp;in <b>weber (Wb)</b></p><p>De flux zegt hoeveel veldlijnen door een oppervlak A gaan. α is de hoek tussen B en de loodlijn op het oppervlak.</p>')}
{kader('Inductiewet van Faraday', '<p>Verandert de flux door een spoel, dan ontstaat er een <b>inductiespanning</b>:</p><p>U<sub>ind</sub> = −N · ΔΦ / Δt</p><p>Hoe sneller de flux verandert en hoe meer windingen, hoe groter de spanning. Verandert de flux niet, dan is er geen spanning.</p>')}
{kader('Wet van Lenz', '<p>De <b>inductiestroom</b> werkt de oorzaak van zijn ontstaan tegen. Daarom staat er een minteken in de wet van Faraday.</p>')}
{figuur(f_magneet_spoel(True), 'Duw je de N-pool naar de spoel, dan wordt die kant van de spoel ook een N-pool: de spoel stoot de magneet af.')}
{tool('elektromagnetisme.html#i1', 'Beweeg de magneet in en uit de spoel in de tool')}'''
i2 = f'''{figuur(f_rails(True), 'Een staaf glijdt over rails in een veld het blad in. De inductiestroom krijgt een lorentzkracht die de staaf afremt.')}
{kader('Bewegende geleider', '<p>U<sub>ind</sub> = B · l · v</p><p>De vrije elektronen in de staaf bewegen mee en krijgen een lorentzkracht: er ontstaat een spanning. Op de inductiestroom werkt een lorentzkracht die de beweging afremt: de wet van Lenz.</p>')}
{tool('elektromagnetisme.html#i2', 'Laat de staaf glijden in de tool')}'''
i3 = f'''{kader('Wervelstromen', '<p><b>Wervelstromen</b> zijn kringvormige inductiestromen in een massief metalen voorwerp dat beweegt in een magnetisch veld, of dat in een veranderend veld staat. Volgens Lenz remmen ze de beweging af.</p>')}
<p>De slinger van von Waltenhofen: een volle metalen plaat stopt snel tussen de polen van een magneet. Een plaat met spleten slingert door: de wervelstromen worden veel kleiner, dus wordt de plaat nauwelijks afgeremd.</p>
<p>In een <b>inductiekookplaat</b> maakt een snel wisselend veld wervelstromen in de bodem van de pan: de pan wordt zelf warm. De <b>elektromagnetische rem</b> staat in het voorbeeld hieronder.</p>
{kader('De transformator (illustratief)', '<p>Wisselstroom in de primaire spoel maakt een veranderende flux in de ijzeren kern. Die flux induceert een wisselspanning in de secundaire spoel: U<sub>1</sub> / U<sub>2</sub> = N<sub>1</sub> / N<sub>2</sub>. Met gelijkspanning werkt hij niet.</p>')}
{tool('elektromagnetisme.html#i3', 'Laat de slinger los in de tool')}'''
i4 = f'''{kader('De wisselspanningsgenerator', '<ul><li>Onderdelen: een magneet (of elektromagneet), een spoel die draait (rotor), sleepringen en koolborstels om de spanning af te nemen.</li><li>Door het draaien verandert de flux voortdurend: er ontstaat een <b>wisselspanning</b>.</li><li>De spanning is het grootst als de winding evenwijdig met het veld staat: dan verandert de flux het snelst.</li></ul>')}
{ttabel(['', 'Motor', 'Generator'], [['energie', 'elektrisch → beweging', 'beweging → elektrisch'], ['natuurkunde', 'lorentzkracht', 'inductie'], ['voorbeeld', 'elektrische step, ventilator', 'fietsdynamo, windmolen, centrale']])}
<p>In bijna elke centrale (kern, gas, wind, water) draait een turbine een generator. Zonnepanelen werken anders: daar maakt licht rechtstreeks een spanning.</p>
{tool('elektromagnetisme.html#i5', 'Laat de generator draaien in de tool')}'''
i_oef = [
 oef_fig('opl_x', 0, 'Tekenen: wet van Lenz bij een spoel', 'De Z-pool van de magneet zit naar de spoel. Je trekt de magneet weg. Schrijf bij elk uiteinde van de spoel welke pool er ontstaat. Wordt de magneet aangetrokken of afgestoten?', f_magneet_spoel2(False),
   [('Lenz', 'de spoel werkt het weggaan tegen: ze houdt de magneet tegen'), ('Polen', 'tegenhouden = aantrekken; de Z-pool wordt aangetrokken door een N-pool: de kant naar de magneet wordt N, de andere kant Z'), ('Kracht', 'ongelijke polen: aantrekken')], 'Rechts N, links Z: de spoel trekt de magneet aan.', f_magneet_spoel2(True)),
 oef_fig('opl_x', 0, 'Tekenen: de glijdende staaf', 'Nu wijst het veld uit het blad en glijdt de staaf naar links.<ol class="deelvragen" type="a"><li>Teken de zin van de inductiestroom in de staaf.</li><li>Teken de lorentzkracht op de staaf. Klopt dat met Lenz?</li><li>Bereken de inductiespanning bij een magnetische inductie van 0,50 T, een lengte van 0,40 m en een snelheid van 2,0 m/s.</li></ol>', f_rails2(False),
   [('a', 'positieve lading in de staaf: duim = v naar links, wijsvinger uit het blad → naar boven: de stroom loopt naar boven in de staaf'), ('b', 'duim = I naar boven, wijsvinger uit het blad → naar rechts: tegen de beweging in, zoals Lenz zegt'), ('c', 'U = B · l · v = 0,50 T · 0,40 m · 2,0 m/s = 0,4 V'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,40 V')],
   'U<sub>ind</sub> = 0,40 V; de lorentzkracht remt de beweging af.', f_rails2(True)),
 oef_fig('opl_x', 0, 'Voorspellen: een kader schuift door een veld', 'Een vierkant kader schuift met constante snelheid naar rechts door een gebied met een veld het blad in. Voorspel voor elke stand: loopt er een inductiestroom? In welke zin: in wijzerzin of tegen de wijzerzin?', f_kader(False),
   [('1', 'het kader schuift het veld in: de flux het blad in stijgt; de inductiestroom maakt een veld uit het blad: tegen de wijzerzin'), ('2', 'helemaal in het veld: de flux blijft gelijk: geen stroom'), ('3', 'het kader schuift het veld uit: de flux daalt; de inductiestroom maakt een veld het blad in: in wijzerzin')],
   'Alleen als de flux verandert, loopt er stroom. Erin en eruit geven een tegengestelde zin.', f_kader(True)),
 oef('opl_x', 0, 'Redeneren: Lenz in andere situaties', 'Een magneet beweegt langs de as van een spoel. Welke pool ontstaat aan de kant van de spoel bij de magneet? Wordt de magneet aangetrokken of afgestoten?<ol class="deelvragen" type="a"><li>Je trekt de N-pool weg van de spoel.</li><li>Je duwt de Z-pool naar de spoel.</li><li>De magneet ligt stil. Je schuift de spoel naar de N-pool.</li><li>De magneet ligt stil in de spoel.</li></ol>', [
   ('a', 'de spoel werkt het weggaan tegen: Z-pool, de magneet wordt aangetrokken'), ('b', 'de spoel werkt de nadering tegen: Z-pool, afstoten'), ('c', 'ook nu nadert de spoel de magneet: N-pool, afstoten. Alleen de beweging ten opzichte van elkaar telt'), ('d', 'de flux verandert niet: geen inductiestroom en geen kracht')],
   'De spoel werkt de beweging altijd tegen: naderen → afstoten, weggaan → aantrekken.'),
 oef_fig('opl_x', 0, 'Voorspellen: een magneet valt door een ring', 'Een staafmagneet valt met de N-pool naar beneden door een koperen ring. Voorspel eerst. Welke pool krijgt de bovenkant van de ring in stand 1 en in stand 2? Wordt de magneet afgeremd?' + tool('elektromagnetisme.html#i1', 'Controleer daarna in de tool: beweeg de magneet in en uit de spoel'), f_ring(False),
   [('1', 'de N-pool nadert: de ring werkt dat tegen met een N-pool bovenaan: afstoten'), ('2', 'de magneet gaat weg, met de Z-pool bovenaan: de ring houdt hem tegen met een N-pool onderaan, dus Z bovenaan: aantrekken'), ('Remmen', 'in beide standen werkt de ring de val tegen: de magneet valt trager'), ('Stroom', 'de zin van de stroom keert om tussen stand 1 en 2')],
   'De ring remt de magneet altijd af, maar de stroom keert van zin.', f_ring(True)),
 oef('opl_x', 0, 'Rekenen: flux', 'Een winding van 10 cm × 10 cm staat loodrecht op een veld van 0,50 T.<ol class="deelvragen" type="a"><li>Bereken de flux.</li><li>Hoe groot is de flux als je de winding 60° draait? En 90°?</li></ol>', [
   ('a', 'Φ = B · A = 0,50 T · 0,010 m² = 5,0 · 10⁻³ Wb'), ('b', '60°: Φ = 5,0 · 10⁻³ Wb · cos 60° = 2,5 · 10⁻³ Wb · 90°: 0 Wb')], 'Evenwijdig met het veld gaat er geen flux door.'),
 oef('opl_x', 0, 'Rekenen: Faraday', 'Een spoel heeft 200 windingen. De flux stijgt in 0,10 s van 0 tot 4,0 · 10⁻³ Wb. Bereken de inductiespanning. Wat als het twee keer zo snel gaat?', [
   ('Formule', '|U<sub>ind</sub>| = N · ΔΦ / Δt'), ('Invullen', '200 · 4,0 · 10⁻³ / 0,10 = 8,0 V'), ('Sneller', 'Δt halveert: 16 V')], 'U<sub>ind</sub> = 8,0 V.'),
 oef('opl_x', 0, 'Wervelstromen herkennen', 'Leg uit met wervelstromen.<ol class="deelvragen" type="a"><li>Een aluminium plaat valt traag door een sterk magneetveld.</li><li>Een inductiekookplaat warmt een glazen pot niet op.</li></ol>', [
   ('a', 'in de plaat ontstaan wervelstromen; volgens Lenz remmen ze de val af'), ('b', 'glas is een isolator: er ontstaan geen wervelstromen')], 'Wervelstromen ontstaan alleen in geleiders.'),
 oef('opl_x', 0, 'Motor of generator?', '<ol class="deelvragen" type="a"><li>een fietsdynamo</li><li>de aandrijving van een elektrische tram</li><li>een windmolen</li><li>Een elektrische auto remt en laadt daarbij zijn batterij op. Werkt de motor dan als motor of als generator?</li></ol>', [
   ('a', 'generator'), ('b', 'motor'), ('c', 'generator'), ('d', 'als generator: beweging wordt elektrische energie')], 'Motor en generator zijn omgekeerde toestellen.'),
 oef_fig('opl_x', 0, 'Voorspellen: een winding draait in een veld', 'Je ziet een draaiende winding van opzij in drie standen. Voorspel eerst. In welke stand gaat er de meeste flux door de winding? In welke stand is de inductiespanning het grootst?' + tool('elektromagnetisme.html#i5', 'Controleer daarna in de tool: laat de generator draaien'), f_generator(False),
   [('Flux', 'stand 1: het vlak van de winding staat loodrecht op de veldlijnen, alle veldlijnen gaan erdoor'), ('Spanning', 'stand 3: de flux is daar 0, maar hij verandert er het snelst'), ('Let op', 'veel flux is niet hetzelfde als veel spanning: de verandering telt')],
   'Grootste flux in stand 1, grootste spanning in stand 3.', f_generator(True))]
i_sam = '''<p><b>Flux</b> Φ = B · A · cos α (Wb). <b>Faraday</b>: U<sub>ind</sub> = −N · ΔΦ / Δt: hoe sneller de flux verandert, hoe groter de spanning. <b>Lenz</b>: de inductiestroom werkt zijn oorzaak tegen.</p>
<p><b>Bewegende geleider</b>: U<sub>ind</sub> = B · l · v; de lorentzkracht op de inductiestroom remt af. <b>Wervelstromen</b>: remmen af (elektromagnetische rem), warmen op (inductiekookplaat). Transformator: U<sub>1</sub> / U<sub>2</sub> = N<sub>1</sub> / N<sub>2</sub>.</p>
<p><b>Generator</b>: draaiende spoel in een veld → wisselspanning; beweging → elektrische energie. Een motor doet het omgekeerde.</p>'''
C_i = dict(delen=[
 D5('Een veranderend magnetisch veld door een spoel maakt een spanning. De stroom die ontstaat, werkt de verandering tegen.',
   ('Een magneet in een spoel', 'Je houdt een magneet stil in een spoel. Meet je een spanning? En als je hem snel uittrekt?',
    [('Stil', 'de flux verandert niet: U<sub>ind</sub> = 0 V.'), ('Uittrekken', 'de flux daalt: er ontstaat een spanning, want ΔΦ ≠ 0.'), ('Sneller', 'hoe sneller, hoe kleiner Δt, hoe groter de spanning.')]),
   [('Waarom staat er een minteken in de wet van Faraday?', 'Het minteken toont de wet van Lenz: de inductiespanning werkt de verandering tegen.'), ('Waarom zou een spoel die de magneet aantrekt de wet van behoud van energie breken?', 'Dan zou de magneet vanzelf sneller gaan en energie uit het niets krijgen.')],
   ([('Eenheid van flux?', 'weber (Wb)')], [('Flux verandert niet: U<sub>ind</sub>?', '0 V'), ('Meer windingen: spanning?', 'groter')], [('Lenz: de inductiestroom werkt … tegen', 'zijn oorzaak')]),
   'Een <b>groot veld</b> geeft geen spanning. Alleen een <b>verandering</b> van de flux geeft spanning.'),
 D5('Beweeg je een geleider door een veld, dan duwt de lorentzkracht de elektronen opzij: er ontstaat een spanning.',
   ('Een vliegtuig', 'Een vliegtuig met vleugels van 40 m vliegt 250 m/s door het aardmagnetisch veld (verticale component 5,0 · 10⁻⁵ T). Hoe groot is de spanning tussen de vleugeluiteinden?',
    [('Formule', 'U<sub>ind</sub> = B · l · v.'), ('Invullen', 'U = B · l · v = 5,0 · 10⁻⁵ T · 40 m · 250 m/s = 0,5 V.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,50 V'), ('Besluit', 'klein, en er loopt geen stroom omdat de kring niet gesloten is.')]),
   [('Waarom remt een staaf af die over rails glijdt?', 'De inductiestroom in de staaf krijgt een lorentzkracht tegen de beweging in.'), ('Wat gebeurt er met de spanning als de staaf twee keer zo snel gaat?', 'Ze verdubbelt: U is recht evenredig met v.')],
   ([('Lorentzkracht op een lading: formule?', 'F<sub>L</sub> = Q · v · B')], [('Snellere staaf: spanning?', 'groter'), ('Kracht op de staaf: mee of tegen?', 'tegen de beweging', 'mee')], [('U<sub>ind</sub> = …', 'B · l · v')])),
 D5('In een massief metaal maken veranderende velden kringvormige stromen: wervelstromen. Ze remmen af of warmen op.',
   ('De elektromagnetische rem', 'Hoe remt een trein af met wervelstromen?',
    [('Veld', 'elektromagneten bij de rails of de wielschijf worden aangezet.'), ('Wervelstromen', 'in het bewegende metaal ontstaan wervelstromen.'), ('Lenz', 'die werken de beweging tegen: de trein remt, zonder dat iets slijt.')]),
   [('Waarom zijn transformatorkernen opgebouwd uit dunne platen?', 'Zo kunnen er minder wervelstromen ontstaan en gaat er minder energie verloren als warmte.'), ('Waarom werkt een transformator niet met gelijkspanning?', 'Dan verandert de flux niet en wordt er niets geïnduceerd.')],
   ([('Wat zegt de wet van Lenz?', 'de inductiestroom werkt zijn oorzaak tegen')], [('Plaat met spleten: meer of minder remming?', 'minder'), ('Inductiekookplaat: wat wordt warm?', 'de pan')], [('Wervelstromen ontstaan in …', 'massief metaal')])),
 D5('Een draaiende spoel in een magnetisch veld maakt wisselspanning. Een generator is een omgekeerde motor.',
   ('Een fietsdynamo', 'Waarom brandt je fietslamp feller als je sneller fietst?',
    [('Generator', 'de dynamo draait een magneet bij een spoel.'), ('Sneller', 'de flux verandert sneller: Δt kleiner.'), ('Faraday', 'de inductiespanning wordt groter, dus de lamp brandt feller.')]),
   [('Wanneer is de spanning van een generator het grootst?', 'Als de winding evenwijdig met het veld staat: dan verandert de flux het snelst.'), ('Wat is het verschil tussen een motor en een generator?', 'Een motor zet elektrische energie om in beweging, een generator beweging in elektrische energie.')],
   ([('Wat is wisselspanning?', 'spanning die steeds van teken verandert')], [('Generator: beweging → …', 'elektrische energie'), ('Zonnepaneel: inductie?', 'nee')], [('Noem twee onderdelen van een generator.', 'magneet, spoel, sleepringen, koolborstels')]))],
 uitd=[('Uitdaging · Een magneet valt door een buis', 'Je laat een sterke magneet vallen door een koperen buis en door een plastic buis. In de koperen buis valt hij heel traag. Verklaar met Faraday en Lenz. Waar gaat de energie naartoe?',
        [('Koper', 'de bewegende magneet doet de flux in de buiswand veranderen: er ontstaan wervelstromen'), ('Lenz', 'de wervelstromen maken een veld dat de val afremt'), ('Energie', 'de gravitationele energie wordt warmte in de buis'), ('Plastic', 'isolator: geen wervelstromen, vrije val')],
        'In koper remmen wervelstromen de magneet af.', 'Zoek eerst welke flux verandert. Pas dan Lenz toe. Gebruik tot slot behoud van energie.'),
       ('Uitdaging · De generator in een centrale', 'Een generator moet een wisselspanning met een topwaarde van 325 V geven bij 50 omwentelingen per seconde. Wat moet je veranderen om bij hetzelfde toerental een hogere spanning te krijgen? Noem twee manieren en leg uit met Faraday.',
        [('Faraday', 'U<sub>ind</sub> = −N · ΔΦ / Δt'), ('Meer windingen', 'een grotere N'), ('Sterker veld', 'een grotere B geeft een grotere flux en dus een grotere ΔΦ')], 'Meer windingen of een sterker veld.', 'Kijk naar de formule.'),
       ('Uitdaging · Remmen met de rails', 'De staaf op de rails is 0,50 m lang en glijdt met 3,0 m/s. De magnetische inductie is 0,40 T. De weerstand van de kring is 2,0 Ω. Bereken de inductiestroom en de remkracht.',
        [('Spanning', 'U = B · l · v = 0,60 V'), ('Stroom', 'I = U / R = 0,30 A'), ('Kracht', 'F<sub>L</sub> = B · I · l = 0,40 T · 0,30 A · 0,50 m = 0,06 N, tegen de beweging'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,060 N')], 'F<sub>L</sub> = 0,060 N.', 'Eerst de inductiespanning, dan de stroomsterkte, dan de lorentzkracht.'),
       ('Uitdaging · Hoe lang loopt de stroom?', 'Het kader uit oefening "Een kader schuift door een veld" is 10 cm breed en heeft een weerstand van 0,50 Ω. Het schuift met 0,050 m/s door een veld van 0,40 T dat 30 cm breed is. Bereken de inductiespanning en de stroomsterkte terwijl het kader het veld in schuift. Hoe lang duurt elke fase?',
        [('Spanning', 'alleen de rechterzijde (l = 0,10 m) zit in het veld: U = B · l · v = 0,40 T · 0,10 m · 0,050 m/s = 2,0 · 10⁻³ V'), ('Stroom', 'I = U / R = 2,0 · 10⁻³ V / 0,50 Ω = 4,0 · 10⁻³ A'), ('Erin', '0,10 m / 0,050 m/s = 2,0 s'), ('Helemaal erin', '(0,30 − 0,10) / 0,050 = 4,0 s, zonder stroom'), ('Eruit', 'weer 2,0 s, met een stroom van 4,0 mA in de andere zin')],
        'I = 4,0 mA gedurende 2,0 s, dan 4,0 s niets, dan 2,0 s in de andere zin.', None)],
 begrip=[('magnetische flux Φ', 'Φ = B · A · cos α, in weber (Wb)'), ('inductiespanning', 'spanning door een veranderende flux'), ('wet van Faraday', 'U<sub>ind</sub> = −N · ΔΦ / Δt'),
         ('wet van Lenz', 'de inductiestroom werkt zijn oorzaak tegen'), ('wervelstromen', 'kringvormige inductiestromen in massief metaal'), ('transformator', 'verandert een wisselspanning: U<sub>1</sub> / U<sub>2</sub> = N<sub>1</sub> / N<sub>2</sub>'),
         ('generator', 'zet bewegingsenergie om in elektrische energie'), ('wisselspanning', 'spanning die steeds van teken wisselt')])

# ================================================================== T4 H1 HET ATOOMMODEL
a_doelen = ['de bouw van een atoom en zijn kern beschrijven met <b>protonen</b>, <b>neutronen</b> en <b>elektronen</b>;', 'een kern beschrijven met het <b>protonental</b>, het <b>neutronental</b> en het <b>nucleonental</b>;',
            'rekenen met <b>atomaire eenheden</b> (u en eV);', 'de ontstaansgeschiedenis van de <b>kwantumtheorie</b> omschrijven (Planck, Einstein, Bohr, De Broglie, Schrödinger, Heisenberg);', 'het <b>foto-elektrisch effect</b> verklaren met fotonen en de energie van een foton berekenen (E = h · f);', 'met het <b>model van Bohr</b> emissie, absorptie en het <b>lijnenspectrum</b> van een element uitleggen;', 'uitleggen dat deeltjes ook golven zijn en waarom we spreken van een <b>elektronenwolk</b>;', 'uitleggen wat kwantumfysica is, waarom ze moeilijk is en welke <b>gevolgen</b> ze had voor de maatschappij;',
            'de <b>elementaire deeltjes</b> en <b>wisselwerkingen</b> beschrijven met het <b>standaardmodel</b>;', 'de bijdragen van <b>Lemaître</b>, <b>Brout</b>, <b>Englert</b> en <b>Halzen</b> omschrijven;',
            'één toepassing van de <b>relativiteitstheorie</b> en één van de <b>kwantumfysica</b> geven.']
a_vk = VK5('Atoomnummer Z, massagetal A en <b>isotopen</b> (chemie).', 'Lading Q en de <b>coulombkracht</b> (thema 1).', '<b>Energie</b> in joule; de elektronvolt komt van U = E / Q (thema 1).')
a1 = f'''{kader('Bouw van de kern', '<ul><li>De kern bestaat uit <b>protonen</b> (+) en <b>neutronen</b> (neutraal): samen <b>nucleonen</b>.</li><li><b>Protonental Z</b> (atoomnummer), <b>neutronental N</b>, <b>nucleonental A</b> = Z + N (massagetal).</li><li>Notatie: ' + nucl(56, 26, 'Fe') + ' heeft 26 protonen en 30 neutronen.</li><li><b>Isotopen</b>: zelfde Z, ander N.</li></ul>')}
{kader('Atomaire eenheden', '<ul><li><b>1 u</b> = 1,660539 · 10⁻²⁷ kg (1/12 van de massa van een C-12-atoom)</li><li><b>1 eV</b> = 1,60 · 10⁻¹⁹ J: de energie die een elektron krijgt bij een spanning van 1 V</li><li>m<sub>p</sub> = 1,007276 u · m<sub>n</sub> = 1,008665 u · m<sub>e</sub> = 5,4858 · 10⁻⁴ u</li></ul>')}
{tool('kernfysica.html#a1', 'Bouw een kern in de tool')}'''
def f_tijdlijn():
    o = '<rect width="640" height="230" fill="#fff"/>' + ln(30, 120, 610, 120, INK, 2.5) + f'<path d="M610 114l12 6l-12 6z" fill="{INK}"/>'
    jaren = [(1900, 'Planck', 'energie komt', 'in pakketjes'), (1905, 'Einstein', 'licht bestaat', 'uit fotonen'), (1913, 'Bohr', 'elektronen op vaste', 'energieniveaus'),
             (1924, 'De Broglie', 'deeltjes zijn', 'ook golven'), (1926, 'Schrödinger', 'elektronenwolk', 'i.p.v. banen'), (1927, 'Heisenberg', 'plaats en snelheid', 'niet allebei exact')]
    for i, (j, n, r1, r2) in enumerate(jaren):
        x = 70 + i * 100
        boven = i % 2 == 0
        o += f'<circle cx="{x:.0f}" cy="120" r="7" fill="{ZZ}"/>' + t(x, 145 if boven else 105, str(j), INK, 'middle', 13)
        y = 40 if boven else 172
        o += ln(x, 113 if boven else 127, x, y + (22 if boven else -14), '#94a3b8', 1.2)
        o += t(x, y, n, ZZ, 'middle', 14).replace('font-size', 'font-weight="700" font-size') + t(x, y + 16, r1, INK, 'middle', 12) + t(x, y + 30, r2, INK, 'middle', 12)
    return svg(o, 640, 230)
def golfje(x, y, n, k):
    return f'<path d="M{x} {y}' + ''.join(' q4 -7 8 0 t8 0' for _ in range(n)) + f'" stroke="{k}" stroke-width="2.5" fill="none"/>'
def f_fotoel():
    o = '<rect width="640" height="240" fill="#fff"/>'
    for x0, kleur, naam, uit in ((20, '#dc2626', 'rood licht', False), (340, '#7c3aed', 'uv-licht', True)):
        o += f'<rect x="{x0 + 30}" y="40" width="44" height="30" rx="6" fill="#e2e8f0" stroke="{INK}"/>' + t(x0 + 52, 30, naam, kleur, 'middle', 13)
        for d in (0, 18, 36):
            o += f'<g transform="rotate(38 {x0 + 80} {80 + d})">' + golfje(x0 + 80, 80 + d, 5, kleur) + '</g>'
        o += f'<rect x="{x0 + 120}" y="168" width="170" height="26" fill="#cbd5e1" stroke="{INK}"/>' + t(x0 + 205, 186, 'zink', INK, 'middle', 13)
        if uit:
            for ex, ey in ((x0 + 190, 140), (x0 + 235, 125), (x0 + 270, 148)):
                o += f'<circle cx="{ex}" cy="{ey}" r="6" fill="{ZZ}"/>' + t(ex, ey + 4, '−', '#fff', 'middle', 11) + pijl(ex + 6, ey - 6, ex + 28, ey - 30, ZZ, 2)
            o += t(x0 + 205, 225, 'elektronen vliegen eruit', INK, 'middle', 13)
        else:
            o += t(x0 + 205, 225, 'geen elektronen, ook niet bij fel licht', INK, 'middle', 13)
    return svg(o, 640, 240)
def f_bohr():
    o = '<rect width="640" height="260" fill="#fff"/>'
    niv = ((1, 225, '−13,6 eV'), (2, 120, '−3,40 eV'), (3, 82, '−1,51 eV'), (4, 64, '−0,85 eV'))
    for n, y, e in niv:
        o += ln(70, y, 310, y, INK, 2) + t(320, y + 5, f'n = {n}', INK, 'start', 13) + t(62, y + 5, e, GRIJS5, 'end', 12)
    o += ln(70, 40, 310, 40, '#94a3b8', 1.5, '5 4') + t(320, 44, '0 eV (los)', GRIJS5, 'start', 12)
    o += f'<circle cx="110" cy="82" r="7" fill="{NZ}"/>' + pijl(110, 90, 110, 112, NZ, 2.5) + f'<circle cx="110" cy="120" r="7" fill="{NZ}" fill-opacity=".35"/>'
    o += golfje(122, 101, 3, '#dc2626') + pijl(170, 101, 184, 101, '#dc2626', 2.5) + t(150, 150, 'emissie', '#dc2626', 'middle', 12)
    o += golfje(205, 101, 3, '#0891b2') + pijl(253, 101, 266, 101, '#0891b2', 2.5)
    o += f'<circle cx="280" cy="120" r="7" fill="{NZ}" fill-opacity=".35"/>' + pijl(280, 112, 280, 72, NZ, 2.5) + f'<circle cx="280" cy="64" r="7" fill="{NZ}"/>' + t(250, 150, 'absorptie', '#0891b2', 'middle', 12)
    o += t(320, 252, 'Omlaag: het atoom zendt een foton uit. Omhoog: het atoom neemt een foton op.', INK, 'middle', 12)
    for x, k in ((440, '#7c3aed'), (462, '#4f46e5'), (500, '#0891b2'), (590, '#dc2626')):
        o += f'<rect x="{x}" y="80" width="6" height="100" fill="{k}"/>'
    o += f'<rect x="420" y="80" width="190" height="100" fill="#0f172a" fill-opacity=".04" stroke="{INK}"/>' + t(515, 200, 'lijnenspectrum van waterstof', INK, 'middle', 12) + t(593, 72, '656 nm', '#dc2626', 'middle', 11)
    return svg(o, 640, 260)
def f_spleet():
    o = '<rect width="640" height="230" fill="#fff"/>'
    o += f'<rect x="30" y="95" width="50" height="40" rx="6" fill="#e2e8f0" stroke="{INK}"/>' + t(55, 85, 'elektronen', INK, 'middle', 12)
    for y in (105, 115, 125):
        o += f'<circle cx="{95 + (y % 20)}" cy="{y}" r="3" fill="{ZZ}"/>'
    o += ln(230, 20, 230, 95, INK, 6) + ln(230, 105, 230, 125, INK, 6) + ln(230, 135, 230, 210, INK, 6)
    import random
    rnd = random.Random(3)
    o += f'<rect x="440" y="20" width="40" height="190" fill="#f8fafc" stroke="{INK}"/>'
    for k in range(-3, 4):
        yc = 115 + k * 26; dichte = int(26 * math.cos(k * 0.45) ** 2)
        for _ in range(dichte):
            o += f'<circle cx="{445 + rnd.random() * 30:.1f}" cy="{yc + rnd.gauss(0, 4):.1f}" r="1.8" fill="{ZZ}"/>'
    for k in range(-3, 4):
        yc = 115 + k * 26; h = 60 * math.cos(k * 0.45) ** 2
        o += f'<rect x="500" y="{yc - 5}" width="{h:.0f}" height="10" fill="{ZZ}" fill-opacity=".35"/>'
    o += t(460, 225, 'scherm', INK, 'middle', 12) + t(555, 225, 'aantal treffers', INK, 'middle', 12) + t(230, 225, 'twee spleten', INK, 'middle', 12)
    for y0 in (100, 130):
        for r in (40, 80, 120, 160):
            o += f'<path d="M{230 + r * .7:.0f} {y0 - r * .7:.0f} A{r} {r} 0 0 1 {230 + r * .7:.0f} {y0 + r * .7:.0f}" stroke="{ZZ}" stroke-opacity=".25" fill="none"/>'
    return svg(o, 640, 230)
def f_wolk():
    import random
    rnd = random.Random(5)
    o = '<rect width="600" height="200" fill="#fff"/>'
    o += t(150, 20, 'Bohr: vaste baan', INK, 'middle', 13) + f'<circle cx="150" cy="105" r="62" fill="none" stroke="{INK}" stroke-width="1.5"/><circle cx="150" cy="105" r="7" fill="{NZ}"/><circle cx="212" cy="105" r="6" fill="{ZZ}"/>'
    o += t(450, 20, 'Schrödinger: elektronenwolk', INK, 'middle', 13)
    for _ in range(700):
        r = abs(rnd.gauss(0, 34)); a = rnd.random() * 6.283
        o += f'<circle cx="{450 + r * math.cos(a):.1f}" cy="{105 + r * math.sin(a):.1f}" r="1.3" fill="{ZZ}" fill-opacity=".45"/>'
    o += f'<circle cx="450" cy="105" r="7" fill="{NZ}"/>' + t(450, 192, 'veel puntjes = grote kans op het elektron', INK, 'middle', 12)
    return svg(o, 600, 200)
VB = lambda tekst: f'<div style="background:#F1F5F9;border-left:4px solid #64748B;border-radius:0 8px 8px 0;padding:8px 12px;margin:12px 0"><b>Voorbeeld.</b> {tekst}</div>'
a_kw1 = f'''{kader('Ken dit · Wat is kwantumfysica?', '<p>Kwantumfysica is de fysica van het heel kleine: atomen, elektronen, fotonen. Daar gelden andere regels dan in ons dagelijks leven:</p><ul><li>energie komt in <b>pakketjes</b> (kwanta), niet in elke hoeveelheid;</li><li>licht en materie zijn <b>golf én deeltje</b>;</li><li>de natuur werkt met <b>kansen</b>: je kan voorspellen hoe vaak iets gebeurt, niet wat één deeltje zal doen.</li></ul>')}
{figuur(f_tijdlijn(), 'Tussen 1900 en 1927 ontstond de kwantumfysica. In dit deel: Planck en Einstein.')}
<p>Rond 1900 dachten fysici dat licht een <b>golf</b> is. Dat verklaart breking en interferentie. Maar sommige proeven kon het golfmodel niet verklaren.</p>
<p><b>Planck (1900)</b> bestudeerde het licht van gloeiende voorwerpen. Zijn metingen klopten alleen als een voorwerp energie in kleine pakketjes uitzendt. Zo een pakketje heet een <b>kwantum</b>.</p>
<p><b>Het foto-elektrisch effect.</b> Schijn je licht op een zinkplaat, dan kan het licht elektronen uit het metaal slaan. Maar:</p>
<ul><li>met rood licht komt er <b>nooit</b> een elektron uit, ook niet met een heel felle lamp;</li><li>met uv-licht komen er <b>meteen</b> elektronen uit, ook met een zwakke lamp;</li><li>feller uv-licht geeft <b>meer</b> elektronen, maar niet snellere.</li></ul>
{figuur(f_fotoel(), 'Het foto-elektrisch effect: alleen licht met een hoge frequentie maakt elektronen vrij.')}
<p><b>Einstein (1905)</b> verklaarde dit: licht bestaat uit pakketjes, <b>fotonen</b>. Eén foton geeft al zijn energie aan één elektron. Heeft één foton te weinig energie, dan komt het elektron niet los, hoeveel fotonen er ook zijn.</p>
{kader('Ken dit · Het foton', '<ul><li>Energie van één foton: <b>E = h · f</b>, met h = 6,63 · 10⁻³⁴ J · s (constante van Planck).</li><li>Met c = λ · f geldt ook E = h · c / λ: korte golflengte = veel energie.</li><li>Een elektron komt los als E<sub>foton</sub> ≥ W<sub>u</sub> (uittree-arbeid van het metaal). Wat overblijft, wordt kinetische energie: <b>E<sub>kin</sub> = h · f − W<sub>u</sub></b>.</li><li>Licht is dus golf én deeltje: <b>golf-deeltjedualiteit</b>.</li></ul>')}
{VB('Een zonnepaneel werkt met fotonen. Elk foton dat genoeg energie heeft, maakt een elektron vrij in het silicium. Daarom geeft een zonnepaneel geen stroom door de warmtestraling (infrarood) van een radiator, ook al voel je die warmte: één infraroodfoton heeft te weinig energie.')}'''
a_kw2 = f'''<p><b>Rutherford</b> toonde dat een atoom een kleine kern heeft met elektronen errond. Maar volgens de klassieke fysica zou een draaiend elektron energie verliezen en in de kern vallen. Atomen zijn toch stabiel.</p>
<p><b>Bohr (1913)</b> stelde: een elektron kan alleen op vaste <b>energieniveaus</b> zitten. Op zo een niveau verliest het geen energie. Het laagste niveau heet de <b>grondtoestand</b>.</p>
{figuur(f_bohr(), 'Energieniveaus van waterstof. Elke sprong hoort bij één foton met een vaste kleur.')}
{kader('Ken dit · Het model van Bohr', '<ul><li>Springt een elektron naar een <b>lager</b> niveau, dan zendt het atoom één foton uit (<b>emissie</b>).</li><li>Neemt het atoom een foton op met precies de juiste energie, dan springt het elektron naar een <b>hoger</b> niveau (<b>absorptie</b>).</li><li>Energie van het foton = verschil tussen de niveaus: <b>E<sub>foton</sub> = E<sub>hoog</sub> − E<sub>laag</sub></b>.</li><li>Elk element heeft andere niveaus, dus een eigen <b>lijnenspectrum</b>: een vingerafdruk van het element.</li></ul>')}
<p>Zo weten we ook waaruit sterren bestaan. In het licht van de zon ontbreken bepaalde kleuren: atomen in de buitenlaag van de zon absorberen precies die fotonen. Zo vond men helium eerst in de zon, en pas later op aarde.</p>
{VB('De oude oranje straatlampen langs Brusselse autowegen bevatten natrium: natrium zendt vooral oranje fotonen uit. De kleuren van vuurwerk komen van elementen: koper geeft groen, strontium rood. Een led en een laser werken ook met sprongen tussen energieniveaus.')}'''
a_kw3 = f'''<p><b>De Broglie (1924)</b> dacht: als licht een golf én een deeltje is, dan is een elektron misschien ook een deeltje én een golf. De golflengte van een deeltje is <b>λ = h / (m · v)</b>.</p>
<p>Dat werd bevestigd met de <b>proef met twee spleten</b>. Stuur elektronen één voor één door twee smalle spleten. Elk elektron komt als één puntje op het scherm aan. Maar na veel elektronen zie je strepen: een <b>interferentiepatroon</b>, zoals bij golven.</p>
{figuur(f_spleet(), 'Elektronen door twee spleten: elk elektron is een puntje, samen vormen ze strepen zoals bij een golf.')}
<p><b>Heisenberg (1927)</b>: je kan de plaats en de snelheid van een deeltje <b>niet allebei exact</b> kennen. Hoe nauwkeuriger je de plaats kent, hoe minder je weet over de snelheid. Dat is geen fout van het meettoestel: zo werkt de natuur.</p>
<p><b>Schrödinger (1926)</b> beschreef het elektron daarom niet met een baan, maar met een golf. Die golf vertelt waar je het elektron <b>waarschijnlijk</b> vindt. Zo ontstaat het beeld van een <b>elektronenwolk</b>. De vormen van die wolk heten <b>orbitalen</b> (zie chemie).</p>
{figuur(f_wolk(), 'Van een vaste baan (Bohr) naar een elektronenwolk (Schrödinger).')}
{kader('Ken dit · Deeltjes zijn ook golven', '<ul><li>Golflengte van een deeltje: <b>λ = h / (m · v)</b> (De Broglie).</li><li>Voor gewone voorwerpen is λ veel te klein om te merken. Voor elektronen is λ zo groot als een atoom.</li><li>Plaats en snelheid kan je niet allebei exact kennen (<b>onzekerheidsrelatie</b> van Heisenberg).</li><li>Een elektron zit niet in een baan, maar in een <b>wolk van waarschijnlijkheid</b>.</li></ul>')}
{VB('Een elektronenmicroscoop gebruikt de golflengte van elektronen. Die is veel kleiner dan die van licht. Daarom zie je er virussen en zelfs atomen mee.')}'''
a_kw4 = f'''<p><b>Hoe complex is het?</b> Kwantumfysica is moeilijk, ook voor fysici. Ze gaat in tegen wat we elke dag zien: een bal is nooit op twee plaatsen tegelijk, maar een elektron gedraagt zich soms wel zo. Om ermee te rekenen heb je zware wiskunde nodig. Toch is het de best geteste theorie die we hebben: haar voorspellingen kloppen tot op vele cijfers na de komma.</p>
<p>Ook grote fysici hadden er moeite mee. <b>Einstein</b> hielp de kwantumfysica starten, maar vond het niet aanvaardbaar dat de natuur met toeval werkt. Hij discussieerde daar jarenlang over met <b>Bohr</b>. Proeven hebben later Bohr gelijk gegeven: toeval hoort echt bij de natuur.</p>
{ttabel(['Toepassing', 'Kwantumidee', 'Waar je het tegenkomt'], [
  ['<b>transistor en chip</b>', 'elektronen in halfgeleiders zitten op vaste energieniveaus (energiebanden)', 'smartphone, computer, auto, wasmachine'],
  ['<b>laser</b>', 'veel atomen springen tegelijk omlaag en zenden identieke fotonen uit', 'barcodescanner, glasvezelinternet, oogoperatie'],
  ['<b>led</b>', 'een elektron valt naar een lager niveau en zendt een foton uit', 'verlichting, schermen'],
  ['<b>zonnepaneel en camera</b>', 'foto-elektrisch effect: een foton maakt een elektron vrij', 'zonnepanelen op Brusselse daken, camera van je gsm'],
  ['<b>MRI-scanner</b>', 'kernen gedragen zich als kleine kwantummagneetjes', 'ziekenhuis'],
  ['<b>atoomklok</b>', 'een vaste sprong in een atoom geeft een heel precieze frequentie', 'gps, internet, banken']])}
<p><b>Gevolgen voor de maatschappij.</b> Zonder kwantumfysica geen computers, geen internet en geen smartphones. Bijna alle elektronica van de voorbije zeventig jaar steunt erop. Ze veranderde hoe we werken, communiceren en leren. Ze bracht ook vragen: over privacy (alles wordt digitaal) en over energie (datacenters verbruiken veel stroom).</p>
<p><b>De toekomst.</b> Onderzoekers bouwen nu <b>kwantumcomputers</b>. Die kunnen sommige problemen veel sneller oplossen, bv. nieuwe medicijnen of materialen ontwerpen. Ze kunnen ook de beveiliging van het internet breken. Daarom werkt men aan <b>kwantumcryptografie</b>: berichten versleutelen met fotonen, zodat afluisteren altijd opvalt.</p>'''
a2 = f'''<p>In de delen 2 tot 5 zag je wat kwantumfysica is en hoe ze ontstond. Het <b>standaardmodel</b> bouwt daarop verder: het beschrijft de kleinste deeltjes en de krachten tussen hen.</p>
{ttabel(['Groep', 'Deeltjes', 'Uitleg'], [['<b>quarks</b>', 'up (u), down (d) en nog vier zwaardere', 'bouwstenen van protonen en neutronen'],
  ['<b>leptonen</b>', 'elektron, muon, tau en drie neutrino’s', 'het elektron zit rond de kern; neutrino’s gaan bijna overal doorheen'],
  ['<b>ijkbosonen</b>', 'foton, gluon, W- en Z-boson', 'brengen de wisselwerkingen over'], ['<b>higgsboson</b>', '1', 'hoort bij het veld dat deeltjes massa geeft']])}
<p>Proton = u + u + d: +⅔ + ⅔ − ⅓ = +1. Neutron = u + d + d: +⅔ − ⅓ − ⅓ = 0.</p>
{ttabel(['Wisselwerking', 'Drager', 'Werkt op'], [['sterke', 'gluon', 'quarks: houdt de kern samen'], ['elektromagnetische', 'foton', 'geladen deeltjes'], ['zwakke', 'W- en Z-boson', 'quarks en leptonen (bètaverval)'], ['gravitatie', '(niet in het standaardmodel)', 'alles met massa']])}
{kader('Belgische bijdragen', '<ul><li><b>Georges Lemaître</b>: het heelal dijt uit en begon met een "oeratoom": de basis van de oerknaltheorie.</li><li><b>Robert Brout</b> en <b>François Englert</b>: het mechanisme dat deeltjes massa geeft (higgsveld). Englert kreeg er in 2013 de Nobelprijs voor.</li><li><b>Francis Halzen</b>: Nobelprijs fysica 2026 voor de IceCube-detector in het ijs van de Zuidpool, die hoogenergetische neutrino’s uit het heelal opspoort. Zo kijken we op een nieuwe manier naar het heelal.</li></ul>')}
<p><b>Twee toepassingen.</b> Relativiteit: de klokken in <b>gps-satellieten</b> lopen anders dan op aarde; zonder correctie zou je gps elke dag kilometers verkeerd zitten. Kwantumfysica: een <b>led</b> en een <b>laser</b> geven licht doordat elektronen van een hoger naar een lager energieniveau springen.</p>
{tool('kernfysica.html#a2', 'Klik op de deeltjes van het standaardmodel in de tool')}'''
def f_kern_opg(opl=False):
    o = '<rect width="600" height="220" fill="#fff"/>'
    if opl:
        o += kernbol(150, 100, 3, 4, 12, 5) + t(150, 175, 'Li-7: 3 p, 4 n', INK, 'middle', 13)
        o += f'<circle cx="420" cy="90" r="50" fill="#fee2e2" stroke="{INK}"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}" stroke="{INK}"/>' + t(x, y + 5, s, '#fff', 'middle', 13)
                                                                                            for x, y, c, s in ((400, 75, NZ, 'u'), (440, 75, NZ, 'u'), (420, 108, ZZ, 'd')))
        o += t(420, 175, 'proton: u u d → +1', INK, 'middle', 13)
    else:
        o += f'<circle cx="150" cy="100" r="55" fill="none" stroke="#cbd5e1" stroke-dasharray="5 4"/><circle cx="420" cy="90" r="50" fill="none" stroke="#cbd5e1" stroke-dasharray="5 4"/>'
        o += t(150, 175, 'kern van Li-7', INK, 'middle', 13) + t(420, 175, 'proton', INK, 'middle', 13)
    return svg(o, 600, 220)
a_oef = [
 oef_fig('opl_x', 0, 'Tekenen: kern en proton', '<ol class="deelvragen" type="a"><li>Teken de kern van ' + nucl(7, 3, 'Li') + ': protonen rood, neutronen grijs.</li><li>Teken de quarks in een proton. Schrijf bij elk quark de lading en tel op.</li></ol>', f_kern_opg(),
   [('a', '3 protonen en 7 − 3 = 4 neutronen'), ('b', 'u + u + d: +⅔ + ⅔ − ⅓ = +1')], 'Li-7: 3 p en 4 n; proton = uud.', f_kern_opg(True)),
 oef_opl('Tekenen: het neutron', 'Teken de quarks van een neutron. Toon met de ladingen dat het neutraal is.', [('Quarks', 'u + d + d'), ('Lading', '+⅔ − ⅓ − ⅓ = 0')], 'Neutron = udd.',
   svg(f'<rect width="600" height="160" fill="#fff"/><circle cx="300" cy="75" r="55" fill="#f1f5f9" stroke="{INK}"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}" stroke="{INK}"/>' + t(x, y + 5, s, '#fff', 'middle', 13)
       for x, y, c, s in ((280, 60, NZ, 'u'), (320, 60, ZZ, 'd'), (300, 95, ZZ, 'd'))) + t(300, 152, 'u d d: +⅔ − ⅓ − ⅓ = 0', INK, 'middle', 13), 600, 160)),
 oef('opl_x', 0, 'Kernen beschrijven', 'Geef het atoomnummer, het aantal neutronen en het massagetal.<ol class="deelvragen" type="a"><li>' + nucl(238, 92, 'U') + '</li><li>' + nucl(14, 6, 'C') + '</li><li>' + nucl(131, 53, 'I') + '</li></ol>', [
   ('a', 'Z = 92, N = 146, A = 238'), ('b', 'Z = 6, N = 8, A = 14'), ('c', 'Z = 53, N = 78, A = 131')], 'N = A − Z.'),
 oef('opl_x', 0, 'Atomaire eenheden', '<ol class="deelvragen" type="a"><li>Zet de massa van een proton om naar kg.</li><li>Een alfadeeltje heeft 5,0 MeV. Zet om naar J.</li><li>Hoeveel u is 1,0 · 10⁻²⁶ kg?</li></ol>', [
   ('a', '1,007276 u · 1,660539 · 10⁻²⁷ kg/u = 1,672622 · 10⁻²⁷ kg'), ('b', '5,0 · 10⁶ eV · 1,60 · 10⁻¹⁹ J/eV = 8 · 10⁻¹³ J'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 8,0 · 10⁻¹³ J'), ('c', '1,0 · 10⁻²⁶ / 1,660539 · 10⁻²⁷ = 6,0 u')], '1 u = 1,660539 · 10⁻²⁷ kg; 1 eV = 1,60 · 10⁻¹⁹ J.'),
 oef('opl_x', 0, 'Het foto-elektrisch effect', 'De uittree-arbeid van natrium is 2,3 eV.<ol class="deelvragen" type="a"><li>Bereken de energie van een foton van groen licht (frequentie: 5,6 · 10¹⁴ Hz) in joule en in elektronvolt.</li><li>Komen er elektronen vrij? Zo ja, met hoeveel kinetische energie?</li><li>Je maakt het groene licht twee keer zo fel. Wat verandert er?</li></ol>', [
   ('a', 'E = h · f = 6,63 · 10⁻³⁴ J·s · 5,6 · 10¹⁴ Hz = 3,7 · 10⁻¹⁹ J = 2,3 eV'), ('b', 'net wel: 2,3 eV ≥ 2,3 eV, E<sub>kin</sub> ≈ 0 eV'), ('c', 'twee keer zoveel fotonen, dus meer elektronen; hun energie blijft gelijk')], 'E = h · f; E<sub>kin</sub> = h · f − W<sub>u</sub>.'),
 oef('opl_x', 0, 'Het lijnenspectrum van waterstof', 'Gebruik de energieniveaus van waterstof: niveau 1: −13,6 eV; niveau 2: −3,40 eV; niveau 4: −0,85 eV.<ol class="deelvragen" type="a"><li>Een elektron springt van niveau 4 naar niveau 2. Bereken de energie van het foton in elektronvolt.</li><li>Bereken de golflengte. Welke kleur is dat?</li><li>Hoeveel energie moet een foton hebben om een elektron van niveau 1 los te maken uit het atoom?</li></ol>', [
   ('a', 'E = −0,85 − (−3,40) = 2,55 eV'), ('b', 'E = 4,08 · 10⁻¹⁹ J; f = 6,15 · 10¹⁴ Hz; λ = 4,88 · 10⁻⁷ m ≈ 488 nm: blauwgroen'), ('c', '13,6 eV (van −13,6 eV naar 0 eV)')], 'E<sub>foton</sub> = E<sub>hoog</sub> − E<sub>laag</sub>; λ = c / f.'),
 oef('opl_x', 0, 'Golf of deeltje?', '<ol class="deelvragen" type="a"><li>Zet in de juiste volgorde: Bohr · Planck · Schrödinger · Einstein · De Broglie.</li><li>Een elektron in een elektronenmicroscoop heeft een snelheid van 4,0 · 10⁷ m/s. Bereken zijn golflengte.</li><li>Leg met de proef met twee spleten uit dat een elektron zich als golf gedraagt.</li></ol>', [
   ('a', 'Planck (1900), Einstein (1905), Bohr (1913), De Broglie (1924), Schrödinger (1926)'), ('b', 'λ = h / (m · v) = 6,63 · 10⁻³⁴ J·s / (9,11 · 10⁻³¹ kg · 4,0 · 10⁷ m/s) = 1,819 · 10⁻¹¹ m'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,819 · 10⁻¹¹ m ≈ 1,8 · 10⁻¹¹ m'), ('c', 'na veel elektronen ontstaan strepen op het scherm: een interferentiepatroon, zoals bij golven')], 'λ = h / (m · v).'),
 oef('opl_x', 0, 'Het standaardmodel', '<ol class="deelvragen" type="a"><li>Welke wisselwerking houdt de quarks in een proton samen? Welk deeltje brengt ze over?</li><li>Bij welke wisselwerking hoort bètaverval?</li><li>Is een elektron een quark of een lepton?</li></ol>', [
   ('a', 'de sterke wisselwerking, via gluonen'), ('b', 'de zwakke wisselwerking (W-boson)'), ('c', 'een lepton')], 'Quarks voelen de sterke wisselwerking, leptonen niet.'),
 oef('opl_x', 0, 'Belgische fysici', 'Verbind: Lemaître · Englert · Halzen met: neutrino’s uit het heelal · het uitdijend heelal · het higgsmechanisme.', [
   ('Lemaître', 'het uitdijend heelal (oerknal)'), ('Englert', 'het higgsmechanisme (met Brout)'), ('Halzen', 'neutrino’s uit het heelal (IceCube)')], 'Drie Belgen in de moderne fysica.')]
a_sam = '''<p>Kern: <b>Z</b> protonen + <b>N</b> neutronen = <b>A</b> nucleonen. Isotopen: zelfde Z, ander N. <b>1 u</b> = 1,660539 · 10⁻²⁷ kg; <b>1 eV</b> = 1,60 · 10⁻¹⁹ J.</p>
<p><b>Licht als deeltje</b>: licht bestaat uit fotonen, <b>E = h · f</b>. Foto-elektrisch effect: één foton maakt één elektron vrij als E ≥ W<sub>u</sub>; E<sub>kin</sub> = h · f − W<sub>u</sub>.</p>
<p><b>Bohr</b>: vaste energieniveaus. Sprong omlaag = emissie, sprong omhoog = absorptie; E<sub>foton</sub> = E<sub>hoog</sub> − E<sub>laag</sub>. Elk element heeft een eigen lijnenspectrum.</p>
<p><b>Kwantumfysica</b>: de fysica van het heel kleine. Energie in pakketjes, golf én deeltje, kansen. Basis van chips, laser, led, zonnepaneel, MRI en atoomklok; in de toekomst kwantumcomputers.</p>
<p><b>Deeltjes als golf</b>: λ = h / (m · v) (De Broglie). Plaats en snelheid kan je niet allebei exact kennen (Heisenberg). Het elektron is een wolk van waarschijnlijkheid (Schrödinger).</p>
<p><b>Standaardmodel</b>: quarks (proton = uud, neutron = udd), leptonen (elektron, neutrino’s), ijkbosonen (gluon, foton, W/Z) en het higgsboson. Wisselwerkingen: sterk, elektromagnetisch, zwak (+ gravitatie, niet in het model).</p>
<p>Belgen: <b>Lemaître</b> (uitdijend heelal), <b>Brout en Englert</b> (higgsmechanisme), <b>Halzen</b> (Nobelprijs 2026, neutrino’s, IceCube). Toepassingen: gps (relativiteit), led en laser (kwantumfysica).</p>'''
C_a = dict(delen=[
 D5('Een kern bestaat uit protonen en neutronen. Massa’s van deeltjes druk je uit in u, energieën in eV.',
   ('IJzer-56', 'Hoeveel protonen, neutronen en nucleonen heeft ' + nucl(56, 26, 'Fe') + '?',
    [('Onderaan', 'Z = 26: 26 protonen.'), ('Bovenaan', 'A = 56 nucleonen.'), ('Neutronen', 'N = A − Z = 30, want nucleonen = protonen + neutronen.')]),
   [('Waarom reken je in de kernfysica met u in plaats van kg?', 'De massa’s zijn heel klein; in u zijn het handige getallen rond 1.'), ('Hoeveel joule is 2,5 MeV?', '2,5 · 10⁶ eV · 1,60 · 10⁻¹⁹ J/eV = 4,0 · 10⁻¹³ J.')],
   ([('Wat is het atoomnummer?', 'het aantal protonen')], [('N = …', 'A − Z'), ('1 eV in J?', '1,60 · 10⁻¹⁹ J')], [('Hoe heten protonen en neutronen samen?', 'nucleonen')])),
 D5('Licht is een golf, maar het geeft zijn energie af in pakketjes: fotonen. Dat verklaart het foto-elektrisch effect.',
   ('Rood en uv-licht op zink', 'De uittree-arbeid van zink is 4,3 eV. Komen er elektronen vrij met rood licht (f = 4,6 · 10¹⁴ Hz)? En met uv-licht (f = 1,5 · 10¹⁵ Hz)?',
    [('Rood foton', 'E = h · f = 6,63 · 10⁻³⁴ J·s · 4,6 · 10¹⁴ Hz = 3,0 · 10⁻¹⁹ J = 1,9 eV, want één foton geeft zijn energie aan één elektron.'),
     ('Vergelijken', '1,9 eV < 4,3 eV: geen elektronen, ook niet met meer fotonen, want fotonen tellen niet op.'),
     ('Uv-foton', 'E = 6,63 · 10⁻³⁴ J·s · 1,5 · 10¹⁵ Hz = 9,9 · 10⁻¹⁹ J = 6,2 eV > 4,3 eV: wel elektronen.'),
     ('Rest', 'E<sub>kin</sub> = 6,2 eV − 4,3 eV = 1,9 eV, want de rest van de energie wordt bewegingsenergie van het elektron.')]),
   [('Waarom maakt een heel felle rode lamp geen elektronen vrij uit zink?', 'Elk rood foton heeft te weinig energie. Feller licht geeft meer fotonen, maar niet meer energie per foton.'), ('Bereken de energie van een foton met een frequentie van 7,5 · 10¹⁴ Hz, in J en in eV.', 'E = h · f = 6,63 · 10⁻³⁴ J·s · 7,5 · 10¹⁴ Hz = 5,0 · 10⁻¹⁹ J = 3,1 eV.')],
   ([('Wat is een foton?', 'een pakketje lichtenergie')], [('E van een foton = …', 'h · f'), ('Meer energie: blauw of rood foton?', 'blauw', 'rood (wie golflengte en frequentie verwart)')], [('Wat verandert feller licht: het aantal of de energie van de fotonen?', 'het aantal')]),
   letop='Feller licht betekent meer fotonen, niet sterkere fotonen. De energie van één foton hangt alleen af van de frequentie.'),
 D5('Een elektron in een atoom kan alleen op vaste energieniveaus zitten. Bij een sprong omlaag zendt het atoom één foton uit.',
   ('De rode lijn van waterstof', 'Een elektron in waterstof springt van n = 3 (−1,51 eV) naar n = 2 (−3,40 eV). Bereken de energie, de frequentie en de golflengte van het foton.',
    [('Energie', 'E = −1,51 − (−3,40) = 1,89 eV, want het foton krijgt het verschil tussen de niveaus.'), ('In joule', '1,89 eV · 1,60 · 10⁻¹⁹ J/eV = 3,02 · 10⁻¹⁹ J.'),
     ('Frequentie', 'f = E / h = 3,02 · 10⁻¹⁹ J / 6,63 · 10⁻³⁴ J·s = 4,56 · 10¹⁴ Hz.'), ('Golflengte', 'λ = c / f = 3,00 · 10⁸ m/s / 4,56 · 10¹⁴ Hz = 6,579 · 10⁻⁷ m ≈ 658 nm: rood licht.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 3: 6,579 · 10⁻⁷ m ≈ 6,58 · 10⁻⁷ m')]),
   [('Waarom heeft elk element een eigen lijnenspectrum?', 'Elk element heeft andere energieniveaus. Dus zijn de sprongen anders, en daarmee de energie en de kleur van de fotonen.'), ('Hoe weten we welke elementen in de zon zitten?', 'In het zonlicht ontbreken kleuren: atomen in de zon absorberen precies die fotonen. Elk element heeft eigen ontbrekende lijnen.')],
   ([('Wat gebeurt er als een elektron naar een lager niveau springt?', 'het atoom zendt een foton uit')], [('E<sub>foton</sub> = …', 'E<sub>hoog</sub> − E<sub>laag</sub>'), ('Hoe heet het laagste niveau?', 'de grondtoestand')], [('Emissie of absorptie: een foton opnemen?', 'absorptie')]),
   letop='Energieniveaus zijn negatief: 0 eV betekent dat het elektron los is. Een niveau dichter bij 0 is dus een hoger niveau.'),
 D5('Elektronen zijn deeltjes én golven. Daarom kan je niet zeggen waar een elektron precies is, alleen waar het waarschijnlijk is.',
   ('Golflengte van een elektron en een tennisbal', 'Bereken de golflengte van een elektron (m = 9,11 · 10⁻³¹ kg, v = 2,0 · 10⁶ m/s) en van een tennisbal (m = 0,058 kg, v = 50 m/s).',
    [('Elektron', 'λ = h / (m · v) = 6,63 · 10⁻³⁴ J·s / (9,11 · 10⁻³¹ kg · 2,0 · 10⁶ m/s) = 3,6 · 10⁻¹⁰ m: zo groot als een atoom.'),
     ('Tennisbal', 'λ = 6,63 · 10⁻³⁴ J·s / (0,058 kg · 50 m/s) = 2,286 · 10⁻³⁴ m: veel kleiner dan een atoomkern.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 2,286 · 10⁻³⁴ m ≈ 2,3 · 10⁻³⁴ m'), ('Besluit', 'Bij een tennisbal merk je niets van het golfgedrag; bij een elektron wel.')]),
   [('Waarom zie je bij de proef met twee spleten strepen, ook al komt elk elektron als één puntje aan?', 'Elk elektron gaat als een golf door beide spleten. De golf bepaalt waar het waarschijnlijk aankomt; samen vormen de puntjes een interferentiepatroon.'), ('Waarom spreken we van een elektronenwolk en niet van een baan?', 'Je kan plaats en snelheid niet allebei exact kennen. Je kan alleen zeggen waar het elektron waarschijnlijk is.')],
   ([('Wie zei dat deeltjes ook golven zijn?', 'De Broglie')], [('λ van een deeltje = …', 'h / (m · v)'), ('Grote massa: grote of kleine golflengte?', 'kleine')], [('Wat beschrijft de wolk van Schrödinger?', 'waar het elektron waarschijnlijk is')]),
   letop='De onzekerheid van Heisenberg is geen meetfout. Ook met een perfect toestel kan je plaats en snelheid niet allebei exact kennen.'),
 D5('Kwantumfysica is moeilijk en vreemd, maar ze is de basis van bijna alle moderne technologie.',
   ('Kwantumfysica in je smartphone', 'Leg in stappen uit waarom er zonder kwantumfysica geen smartphone zou bestaan.',
    [('Chip', 'Een smartphone werkt met een chip, want die verwerkt alle informatie.'), ('Transistors', 'Een chip bevat miljarden transistors: kleine schakelaars voor stroom.'),
     ('Halfgeleider', 'Een transistor werkt omdat elektronen in een halfgeleider alleen bepaalde energieën kunnen hebben, want dat volgt uit de kwantumfysica.'), ('Meer', 'Ook het scherm (led), de camera (foto-elektrisch effect) en de gps (atoomklok) steunen op kwantumfysica.')]),
   [('Waarom vond Einstein de kwantumfysica moeilijk te aanvaarden?', 'Volgens de kwantumfysica werkt de natuur met toeval. Einstein geloofde dat alles vastligt; proeven gaven later de kwantumfysica gelijk.'), ('Noem een voordeel en een risico van kwantumcomputers.', 'Voordeel: sneller nieuwe medicijnen of materialen ontwerpen. Risico: ze kunnen de beveiliging van het internet breken.')],
   ([('Noem een toestel dat werkt dankzij kwantumfysica.', 'bv. smartphone, laser, led, zonnepaneel')], [('Welk kwantumidee zit in een led?', 'een elektron springt omlaag en zendt een foton uit'), ('Waarom is een atoomklok zo precies?', 'een sprong in een atoom geeft een vaste frequentie')], [('Wat is kwantumcryptografie?', 'versleutelen met fotonen, zodat afluisteren opvalt')]),
   letop='Kwantumfysica is moeilijk, maar niet vaag: het is de best geteste theorie van de fysica.'),
 D5('Alle materie bestaat uit quarks en leptonen. Krachten worden overgebracht door ijkbosonen.',
   ('De lading van een proton', 'Toon met quarks aan dat een proton lading +1 heeft.',
    [('Samenstelling', 'proton = u + u + d.'), ('Ladingen', 'u = +⅔, d = −⅓.'), ('Optellen', '+⅔ + ⅔ − ⅓ = +1.')]),
   [('Waarom vliegt een kern niet uit elkaar, ondanks de afstoting tussen protonen?', 'De sterke wisselwerking tussen de nucleonen is groter dan de elektrische afstoting, op korte afstand.'), ('Wat ontdekte Halzen met IceCube?', 'Hoogenergetische neutrino’s die uit het heelal komen.')],
   ([('Noem een lepton.', 'het elektron')], [('Drager van de elektromagnetische wisselwerking?', 'het foton'), ('Neutron = …', 'udd', 'uud')], [('Welke wisselwerking zit niet in het standaardmodel?', 'gravitatie')]))],
 uitd=[('Uitdaging · Massa van een kern en van zijn deeltjes', 'Bereken de massa van 2 protonen en 2 neutronen samen, in u. De kern van helium-4 weegt 4,001506 u. Wat valt je op? (Dit is de start van hoofdstuk 2.)',
        [('Som', '2 · 1,007276 + 2 · 1,008665 = 4,031882 u'), ('Vergelijken', 'de kern weegt 0,030376 u minder'), ('Vraag', 'die massa is omgezet in bindingsenergie')], 'De kern is lichter dan zijn losse deeltjes.', 'Tel eerst de losse massa’s op. Vergelijk dan met de massa van de kern.'),
       ('Uitdaging · Gps en relativiteit', 'De klokken in gps-satellieten lopen per dag ongeveer 38 μs sneller dan op aarde. Hoe ver reist een radiosignaal (3,00 · 10⁸ m/s) in die tijd? Waarom is dat belangrijk?',
        [('Afstand', 'Δx = c · Δt = 3,00 · 10⁸ m/s · 38 · 10⁻⁶ s = 1,14 · 10⁴ m ≈ 11 km'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 1,14 · 10⁴ m ≈ 1,1 · 10⁴ m'), ('Belang', 'zonder correctie zou de plaatsbepaling elke dag 11 km fout zijn')], 'Ongeveer 11 km per dag.', 'Gebruik Δx = v · Δt.'),
       ('Uitdaging · Een botsing die licht geeft', 'Een elektron wordt vanuit rust versneld door een spanning van 12,1 V. Het botst op een waterstofatoom in de grondtoestand en geeft al zijn energie af. Gebruik de energieniveaus van waterstof: niveau 1: −13,6 eV; niveau 2: −3,40 eV; niveau 3: −1,51 eV. Naar welk niveau springt het elektron van het atoom? Welke fotonen kan het atoom daarna uitzenden? Bereken de golflengte van het foton met de laagste energie. Welke kleur is dat?',
        [('Energie van het elektron', 'E = Q · U = 1 e · 12,1 V = 12,1 eV (thema 1: elektrische energie).'), ('Nieuw niveau', '−13,6 + 12,1 = −1,5 eV: het elektron springt naar n = 3.'),
         ('Mogelijke fotonen', '3 → 1: 12,1 eV; 3 → 2: 1,89 eV; 2 → 1: 10,2 eV.'), ('Laagste energie', '1,89 eV = 3,02 · 10⁻¹⁹ J; λ = h · c / E = 6,63 · 10⁻³⁴ J·s · 3,00 · 10⁸ m/s / 3,02 · 10⁻¹⁹ J = 6,586 · 10⁻⁷ m: rood.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 3: 6,586 · 10⁻⁷ m ≈ 6,59 · 10⁻⁷ m')],
        'Het atoom komt op n = 3 en kan drie soorten fotonen uitzenden; het zwakste is rood (658 nm).', None)],
 begrip=[('nucleon', 'proton of neutron'), ('protonental Z', 'aantal protonen (atoomnummer)'), ('neutronental N', 'aantal neutronen'), ('nucleonental A', 'Z + N (massagetal)'), ('isotopen', 'zelfde Z, ander N'),
         ('atomaire massa-eenheid u', '1,660539 · 10⁻²⁷ kg'), ('elektronvolt eV', '1,60 · 10⁻¹⁹ J'), ('quark', 'bouwsteen van protonen en neutronen'), ('lepton', 'elementair deeltje zoals het elektron of een neutrino'),
         ('ijkboson', 'deeltje dat een wisselwerking overbrengt'), ('standaardmodel', 'theorie van de elementaire deeltjes en wisselwerkingen'),
         ('kwantum', 'kleinste pakketje energie'), ('foton', 'pakketje lichtenergie: E = h · f'), ('foto-elektrisch effect', 'licht slaat elektronen uit een metaal'), ('uittree-arbeid', 'minimale energie om een elektron uit een metaal te halen'),
         ('golf-deeltjedualiteit', 'licht en materie gedragen zich als golf én als deeltje'), ('energieniveau', 'vaste energie die een elektron in een atoom kan hebben'), ('grondtoestand', 'laagste energieniveau'),
         ('emissie', 'een atoom zendt een foton uit'), ('absorptie', 'een atoom neemt een foton op'), ('lijnenspectrum', 'reeks vaste kleuren die een element uitzendt'),
         ('onzekerheidsrelatie', 'plaats en snelheid kan je niet allebei exact kennen'), ('elektronenwolk', 'gebied waar je het elektron waarschijnlijk vindt')])

# ================================================================== T4 H2 VERVAL VAN KERNEN
v_doelen = ['de <b>(in)stabiliteit</b> van kernen verklaren (sterke interactie tegen elektrische afstoting; stochastisch proces);', 'op een <b>nuclidenkaart</b> de evolutie naar de stabiliteitsvallei duiden;',
            'α-, β⁻- en β⁺-verval, elektronenvangst en γ-straling bespreken op het niveau van de kerndeeltjes;', 'het <b>massadefect</b>, de <b>rustenergie</b> (E = m · c²) en de <b>(specifieke) bindingsenergie</b> berekenen;',
            'met een grafiek uitleggen dat kernen evolueren naar een hoge specifieke bindingsenergie (minimum rustenergie bij Fe-56);', '<b>vervalreeksen</b> opstellen met de isotopentabel;',
            'de <b>halveringstijd</b> grafisch en numeriek gebruiken;', 'het <b>ioniserend</b> en <b>doordringend vermogen</b> en de gevaren beschrijven;', 'de <b>activiteit</b> uitleggen en beschrijven hoe je straling <b>waarneemt</b>.']
v_vk = VK5('Z, N en A van een kern; de atomaire eenheden u en eV (hoofdstuk 1).', 'De <b>sterke</b> en de <b>zwakke</b> wisselwerking (hoofdstuk 1).', 'De <b>coulombkracht</b> tussen ladingen (thema 1).', 'Machten: (½)³ = ⅛.')
v1 = f'''{kader('Waarom is een kern (in)stabiel?', '<ul><li>De protonen <b>stoten elkaar af</b> (elektrische kracht).</li><li>De <b>(residuele) sterke interactie</b> tussen alle nucleonen houdt de kern samen, maar werkt alleen op heel korte afstand.</li><li>Is de verhouding tussen protonen en neutronen niet goed, dan is de kern <b>instabiel</b> en vervalt hij.</li><li>Wanneer één kern vervalt, is <b>toeval</b>: verval is een <b>stochastisch proces</b>.</li></ul>')}
{ttabel(['Verval', 'In de kern', 'Gevolg', 'Wanneer?'], [
  ['<b>α</b>', 'de kern zendt een heliumkern uit (2 p + 2 n)', 'Z − 2, A − 4', 'te zware kern'],
  ['<b>β⁻</b>', 'n → p + e⁻ + antineutrino', 'Z + 1, A gelijk', 'te veel neutronen'],
  ['<b>β⁺</b>', 'p → n + e⁺ + neutrino', 'Z − 1, A gelijk', 'te veel protonen'],
  ['<b>elektronenvangst</b>', 'p + e⁻ → n + neutrino', 'Z − 1, A gelijk', 'te veel protonen'],
  ['<b>γ</b>', 'de kern geeft energie af als straling', 'Z en A gelijk', 'na een ander verval']])}
<p>Op de <b>nuclidenkaart</b> (N tegen Z) liggen de stabiele kernen in een smalle band: de <b>stabiliteitsvallei</b>. Instabiele kernen vervallen stap voor stap tot ze erin liggen.</p>
{tool('kernfysica.html#v1', 'Laat kernen vervallen op de nuclidenkaart in de tool')}'''
v2 = f'''{kader('Massadefect en bindingsenergie', '<ul><li><b>Massadefect</b>: Δm = Z · m<sub>p</sub> + N · m<sub>n</sub> − m<sub>kern</sub></li><li>Die massa is omgezet in <b>bindingsenergie</b>: E<sub>b</sub> = Δm · c². Handig: 1 u · c² = 931,4938 MeV.</li><li><b>Specifieke bindingsenergie</b>: E<sub>b</sub> / A (per nucleon). Hoe groter, hoe stabieler.</li><li><b>Rustenergie</b>: E<sub>0</sub> = m · c², met c = 3,00 · 10⁸ m/s.</li></ul>')}
{figuur(f_bind(), 'De specifieke bindingsenergie is het grootst bij ijzer-56. Daar is de specifieke rustenergie het kleinst. Lichtere kernen kunnen fuseren, zwaardere kunnen splijten.')}
<p>Bij spontaan verval is de totale rustenergie (massa) van de producten <b>kleiner</b> dan die van de oorspronkelijke kern: het verschil komt vrij als energie. Over het geheel evolueren kernen naar de stabiliteitsvallei en naar een hogere specifieke bindingsenergie: zware kernen door α-verval en splijting, lichte kernen door fusie. Bij één β-verval kan de specifieke bindingsenergie wel iets dalen (bv. C-14 → N-14).</p>
{tool('kernfysica.html#v2', 'Bereken het massadefect van een kern in de tool')}'''
v3 = f'''<p>Een instabiele kern vervalt vaak in veel stappen tot een stabiele kern: een <b>vervalreeks</b>. Bij elke stap zoek je in de isotopentabel welk verval het is.</p>
{kader('Zo stel je een vervalreeks op', '<ol><li>Zoek de kern in de isotopentabel: welk verval?</li><li>α: Z − 2, A − 4 · β⁻: Z + 1, A gelijk.</li><li>Zoek het nieuwe element bij het nieuwe Z.</li><li>Herhaal tot de kern stabiel is.</li></ol>')}
<p>Voorbeeld: {nucl(226, 88, 'Ra')} → {nucl(222, 86, 'Rn')} + α. Radon is een gas: het ontsnapt uit de bodem en is de grootste bron van natuurlijke straling.</p>
{tool('kernfysica.html#v3', 'Stel de reeks van U-238 tot Pb-206 op in de tool')}'''
v4 = f'''{kader('Halveringstijd', '<p>De <b>halveringstijd T<sub>½</sub></b> is de tijd waarin de helft van de instabiele kernen vervalt.</p><p>N = N<sub>0</sub> · (½)<sup>t / T½</sup></p><p>Na 1 T<sub>½</sub> blijft ½ over, na 2 T<sub>½</sub> ¼, na 3 T<sub>½</sub> ⅛.</p>')}
{figuur(f_halvering(), 'Jodium-131 (T½ = 8 dagen): van 400 kernen blijven er na 8 dagen 200, na 16 dagen 100, na 24 dagen 50.')}
{kader('Activiteit', '<p>De <b>activiteit A</b> is het aantal kernen dat per seconde vervalt, in <b>becquerel (Bq)</b>: 1 Bq = 1 verval per seconde. Ook de activiteit halveert na elke halveringstijd: A = A<sub>0</sub> · (½)<sup>t / T½</sup>.</p>')}
<p>Een banaan heeft een activiteit van ongeveer 15 Bq (kalium-40), je eigen lichaam enkele duizenden Bq.</p>
{tool('kernfysica.html#v5', 'Laat 400 kernen vervallen in de tool')}'''
v5 = f'''{figuur(f_doordringing(), 'α wordt tegengehouden door papier, β door enkele mm aluminium; γ wordt door dik lood alleen verzwakt.')}
{ttabel(['Straling', 'Ioniserend vermogen', 'Doordringend vermogen'], [['α', 'groot', 'klein: papier of de huid houdt het tegen'], ['β', 'middelmatig', 'enkele mm aluminium'], ['γ', 'klein', 'groot: dik lood of beton verzwakt het']])}
<p><b>Ioniseren</b> = elektronen uit atomen slaan. Hoe sterker een straling ioniseert, hoe sneller ze haar energie kwijt is en hoe minder diep ze doordringt.</p>
{kader('Gevaren', '<p>Ioniserende straling kan moleculen in je cellen beschadigen, ook het <b>DNA</b>. Dat kan leiden tot celdood of kanker. α-straling is buiten het lichaam weinig gevaarlijk, maar heel gevaarlijk als je de bron <b>inademt</b> of <b>inslikt</b>.</p>')}
<p><b>Waarnemen</b>: een <b>geigerteller</b> telt de ionisaties in een gas (tikjes), een <b>dosimeter</b> meet hoeveel straling iemand kreeg, in een <b>nevelvat</b> zie je de sporen van deeltjes.</p>
{tool('kernfysica.html#v6', 'Kies een straling en een afscherming in de tool')}'''
v_oef = [
 oef_fig('opl_x', 0, 'Tekenen: een vervalreeks', 'Ra-226 vervalt drie keer na elkaar door α-verval. Teken op het rooster de kernen die ontstaan en verbind ze met pijlen. Schrijf hun naam (gebruik je PSE).', f_nz(False),
   [('Regel', 'α: Z − 2 en N − 2'), ('Kernen', 'Ra-226 (88, 138) → Rn-222 (86, 136) → Po-218 (84, 134) → Pb-214 (82, 132)')], 'Elke α-stap gaat 2 vakjes naar links en 2 naar beneden.', f_nz(True)),
 oef_fig('opl_x', 0, 'Tekenen: doordringend vermogen', 'Drie bronnen zenden α, β en γ uit. De platen staan in een andere volgorde dan in de theorie. Teken met een pijl hoe ver elke straling geraakt.', f_doordringing(False, volgorde=VOLG),
   [('α', 'stopt al aan het papier'), ('β', 'gaat door het papier en stopt in het lood'), ('γ', 'gaat door alles, maar wordt zwakker in het lood')], 'Hoe sterker ioniserend, hoe minder doordringend. β stopt aan de eerste metalen plaat.', f_doordringing(True, volgorde=VOLG)),
 oef('opl_x', 0, 'Vervalvergelijkingen', 'Vul aan.<ol class="deelvragen" type="a"><li>' + nucl(238, 92, 'U') + ' → … + α</li><li>' + nucl(14, 6, 'C') + ' → … + e⁻ + antineutrino</li><li>' + nucl(18, 9, 'F') + ' → … + e⁺ + neutrino</li></ol>', [
   ('a', 'Th-234 (Z = 90)'), ('b', 'N-14 (Z = 7): β⁻'), ('c', 'O-18 (Z = 8): β⁺')], 'Tel Z en A links en rechts.'),
 oef('opl_x', 0, 'Massadefect', 'De kern van helium-4 weegt 4,001506 u.<ol class="deelvragen" type="a"><li>Bereken het massadefect.</li><li>Bereken de bindingsenergie in MeV.</li><li>Bereken de specifieke bindingsenergie.</li></ol>', [
   ('a', 'Δm = 2 · 1,007276 u + 2 · 1,008665 u − 4,001506 u = 0,030376 u'), ('b', 'E<sub>b</sub> = 0,030376 u · 931,4938 MeV/u = 28,3 MeV'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 4: 28,30 MeV'), ('c', '28,30 / 4 = 7,07 MeV per nucleon')], 'E<sub>b</sub> = 28,3 MeV.'),
 oef('opl_x', 0, 'Halveringstijd', 'Jodium-131 heeft een halveringstijd van 8,0 dagen. Een patiënt krijgt een dosis met een activiteit van 400 MBq.<ol class="deelvragen" type="a"><li>Lees in de grafiek van deel 4 af hoeveel kernen van de 400 er na 16 dagen over zijn.</li><li>Bereken de activiteit na 24 dagen.</li><li>Hoeveel procent is er na 40 dagen over?</li></ol>', [
   ('a', '100'), ('b', '3 halveringstijden: 400 · ⅛ = 50 MBq'), ('c', '5 T<sub>½</sub>: (½)⁵ = 1/32 ≈ 3,1 %')], 'Tel het aantal halveringstijden.'),
 oef('opl_x', 0, 'Redeneren: stochastisch', 'Je hebt één kern U-238 (halveringstijd: 4,5 miljard jaar). Kan je zeggen wanneer hij vervalt? En bij 10²⁰ kernen?', [
   ('Eén kern', 'nee: verval is toeval, een stochastisch proces'), ('Veel kernen', 'ja: dan weet je zeker dat na 4,5 miljard jaar ongeveer de helft vervallen is')], 'De halveringstijd geldt voor grote aantallen.')]
v_sam = '''<p>Een kern is stabiel als de <b>sterke interactie</b> de <b>elektrische afstoting</b> overwint. Verval is <b>stochastisch</b>. α: Z − 2, A − 4. β⁻: n → p (Z + 1). β⁺ en elektronenvangst: p → n (Z − 1). γ: alleen energie.</p>
<p><b>Massadefect</b> Δm = Z · m<sub>p</sub> + N · m<sub>n</sub> − m<sub>kern</sub>; <b>bindingsenergie</b> E<sub>b</sub> = Δm · c² (1 u · c² = 931,4938 MeV). Maximum specifieke bindingsenergie rond Fe-56.</p>
<p><b>Halveringstijd</b>: N = N<sub>0</sub> · (½)<sup>t / T½</sup>. <b>Activiteit</b> in Bq (vervallen per seconde). α sterk ioniserend en weinig doordringend; γ omgekeerd. Waarnemen: geigerteller, dosimeter, nevelvat.</p>'''
C_v = dict(delen=[
 D5('In een kern stoten de protonen elkaar af, maar de sterke interactie houdt alles samen. Klopt de verhouding niet, dan vervalt de kern.',
   ('Koolstof-14', 'C-14 heeft 6 protonen en 8 neutronen. Stabiele koolstof heeft er 6 en 6. Welk verval verwacht je?',
    [('Vergelijken', 'C-14 heeft te veel neutronen.'), ('Verval', 'β⁻: een neutron wordt een proton, want zo daalt N en stijgt Z.'), ('Resultaat', 'Z = 7: stikstof-14.')]),
   [('Waarom heeft een zware kern meer neutronen dan protonen nodig?', 'De neutronen geven sterke aantrekking zonder elektrische afstoting.'), ('Wat betekent "stochastisch proces"?', 'Je kan niet voorspellen wanneer één kern vervalt, alleen hoeveel er gemiddeld vervallen.')],
   ([('Wat is een isotoop?', 'zelfde Z, ander N')], [('α-verval: Z?', 'Z − 2'), ('β⁻: wat verandert in de kern?', 'n → p', 'p → n')], [('γ: verandert Z of A?', 'nee')]),
   'Bij β⁻ komt het elektron <b>uit de kern</b>: een neutron wordt een proton. Het is geen elektron van de elektronenwolk.'),
 D5('Een kern weegt minder dan zijn losse deeltjes. Die ontbrekende massa is de bindingsenergie.',
   ('Bindingsenergie van een deuteriumkern', 'Een deuteriumkern (1 p + 1 n) weegt 2,013553 u. Bereken de bindingsenergie.',
    [('Losse deeltjes', '1,007276 + 1,008665 = 2,015941 u.'), ('Massadefect', 'Δm = 2,015941 u − 2,013553 u = 0,002388 u.'), ('Energie', 'E<sub>b</sub> = 0,002388 u · 931,4938 MeV/u = 2,224 MeV, want 1 u · c² = 931,4938 MeV.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 4: 2,224 MeV')]),
   [('Waarom komt er energie vrij bij kernfusie van lichte kernen?', 'De nieuwe kern heeft een grotere specifieke bindingsenergie: er verdwijnt massa, die wordt energie.'), ('Het massadefect van een heliumkern is 0,030 u. Bereken de bindingsenergie in J (1 u = 1,66 · 10⁻²⁷ kg).', 'Δm = 0,030 u · 1,66 · 10⁻²⁷ kg/u = 5,0 · 10⁻²⁹ kg. E = Δm · c² = 5,0 · 10⁻²⁹ kg · (3,00 · 10⁸ m/s)² = 4,5 · 10⁻¹² J (28 MeV).')],
   ([('Formule van Einstein?', 'E = m · c²')], [('Kern lichter of zwaarder dan zijn deeltjes?', 'lichter'), ('Grotere bindingsenergie per nucleon: …', 'stabieler')], [('1 u · c² = …', '931,5 MeV')])),
 D5('Een zware kern vervalt in veel stappen tot een stabiele kern. Bij elke stap verandert Z en soms A.',
   ('Thorium-234', 'Th-234 (Z = 90) vervalt door β⁻. Welke kern ontstaat?',
    [('β⁻', 'Z + 1, A gelijk, want een neutron wordt een proton.'), ('Nieuw', 'Z = 91, A = 234.'), ('PSE', 'Z = 91 is protactinium: Pa-234.')]),
   [('Waarom eindigt de reeks van U-238 bij lood-206?', 'Pb-206 is stabiel: het vervalt niet meer.'), ('U-238 (atoomnummer 92) zendt een α-deeltje uit. Welke kern ontstaat?', 'Het massagetal daalt met 4 en het atoomnummer met 2: thorium-234 (atoomnummer 90).')],
   ([('Z = 86?', 'radon')], [('α: A?', 'A − 4'), ('β⁻: A?', 'gelijk')], [('Laatste kern van een reeks?', 'een stabiele kern')])),
 D5('Na elke halveringstijd is de helft van de instabiele kernen vervallen. Ook de activiteit halveert.',
   ('Hoeveel blijft over?', 'Je hebt 1000 kernen met T<sub>½</sub> = 5,0 min. Hoeveel zijn er na 20 min?',
    [('Aantal T½', '20 / 5,0 = 4 halveringstijden.'), ('Formule', 'N = 1000 · (½)⁴.'), ('Rekenen', 'N = 1000 kernen / 16 ≈ 63 kernen.')]),
   [('Waarom wordt de activiteit kleiner na verloop van tijd?', 'Er blijven minder instabiele kernen over die kunnen vervallen.'), ('Een bron heeft een activiteit van 800 Bq en een halveringstijd van 2,0 dagen. Hoe groot is de activiteit na 6,0 dagen?', '6,0 dagen = 3 halveringstijden: 800 → 400 → 200 → 100 Bq.')],
   ([('(½)³ = …', '⅛')], [('Na 2 T½: welk deel blijft?', '¼', '0'), ('Eenheid activiteit?', 'becquerel (Bq)')], [('Halveringstijd = …', 'tijd waarin de helft vervalt')]),
   'Na 2 halveringstijden is <b>niet alles</b> vervallen: er blijft ¼ over.'),
 D5('Sterk ioniserende straling geeft haar energie snel af en dringt weinig door. Zwak ioniserende straling gaat diep.',
   ('Rookmelder', 'In een rookmelder zit een kleine α-bron. Waarom is dat veilig, zolang je hem niet openmaakt?',
    [('Doordringend', 'α-straling geraakt maar enkele cm ver in lucht.'), ('Afscherming', 'de behuizing houdt alles tegen.'), ('Gevaar', 'alleen als je de bron inademt of inslikt, want binnenin ioniseert α heel sterk.')]),
   [('Waarom schermt men γ-straling af met dik lood?', 'γ dringt diep door; lood met veel elektronen verzwakt het het best.'), ('Hoe werkt een geigerteller?', 'Straling ioniseert het gas in de buis; elke ionisatie geeft een stroomstootje: een tik.')],
   ([('Wat betekent ioniseren?', 'elektronen uit atomen slaan')], [('Papier houdt … tegen', 'α'), ('Meest doordringend?', 'γ')], [('Gevaar van ioniserende straling?', 'schade aan het DNA')]))],
 uitd=[('Uitdaging · Energie bij α-verval', 'Ra-226 (226,025410 u) vervalt tot Rn-222 (222,017578 u) en een α-deeltje (4,002603 u). Bereken het massaverlies en de energie die vrijkomt. (Gebruik atoommassa’s: de elektronen vallen weg.)',
        [('Massaverlies', '226,025410 − 222,017578 − 4,002603 = 0,005229 u'), ('Energie', '0,005229 · 931,4938 = 4,871 MeV')], 'Er komt 4,87 MeV vrij, vooral als kinetische energie van het α-deeltje.',
        'Zoek eerst de massa vóór en na het verval. Het verschil is het massaverlies. Zet om met 1 u · c² = 931,4938 MeV.'),
       ('Uitdaging · Een radioactieve tracer', 'Technetium-99m heeft een halveringstijd van 6,0 uur. Een ziekenhuis bestelt een bron die bij levering 800 MBq heeft. Hoeveel is er nog na 24 uur? Waarom gebruikt men in de geneeskunde stoffen met een korte halveringstijd?',
        [('Activiteit', '24 / 6 = 4 T½: 800 · (½)⁴ = 50 MBq'), ('Waarom', 'de patiënt blijft niet lang radioactief: minder schade')], 'Na 24 uur: 50 MBq.', 'Tel de halveringstijden.'),
       ('Uitdaging · Kalium-40 in je lichaam', 'Je lichaam bevat ongeveer 4000 Bq aan kalium-40. Hoeveel kernen vervallen er per dag? Is dat gevaarlijk? Waarom wel of niet?',
        [('Per dag', '4000 vervallen/s · 86 400 s = 3,456 · 10⁸ vervallen'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 3,456 · 10⁸ vervallen ≈ 3,5 · 10⁸ vervallen'), ('Gevaar', 'klein: de energie per verval is klein en het lichaam herstelt de meeste schade')], 'Ongeveer 3,5 · 10⁸ per dag; dat is natuurlijke achtergrond.', None)],
 begrip=[('stochastisch proces', 'het tijdstip van één verval is toeval'), ('sterke interactie', 'houdt de nucleonen samen op korte afstand'), ('nuclidenkaart', 'kaart van alle kernen: N tegen Z'),
         ('stabiliteitsvallei', 'band van stabiele kernen op de nuclidenkaart'), ('α-verval', 'heliumkern uit de kern: Z − 2, A − 4'), ('β⁻-verval', 'n → p + e⁻: Z + 1'), ('β⁺-verval', 'p → n + e⁺: Z − 1'),
         ('elektronenvangst', 'p + e⁻ → n: Z − 1'), ('γ-straling', 'energierijke straling uit de kern'), ('massadefect', 'massa van de losse nucleonen min de massa van de kern'),
         ('bindingsenergie', 'E<sub>b</sub> = Δm · c²'), ('rustenergie', 'E<sub>0</sub> = m · c²'), ('vervalreeks', 'opeenvolging van vervallen tot een stabiele kern'),
         ('halveringstijd', 'tijd waarin de helft van de instabiele kernen vervalt'), ('activiteit', 'aantal vervallen per seconde, in becquerel (Bq)'), ('ioniserend vermogen', 'hoe sterk straling atomen ioniseert'),
         ('doordringend vermogen', 'hoe diep straling in een stof doordringt')])

# ================================================================== T4 H3 RADIOACTIVITEIT IN DE MAATSCHAPPIJ
r_doelen = ['voorbeelden geven van <b>natuurlijke</b> en <b>kunstmatige</b> radioactiviteit;', 'het verschil uitleggen tussen <b>bestraling</b> en <b>besmetting</b>;',
            'het verschil beschrijven tussen <b>geabsorbeerde</b>, <b>equivalente</b> en <b>effectieve dosis</b>;', 'beschrijven hoe je je beschermt tegen ioniserende straling;',
            'de formule van de halveringstijd toepassen bij <b>datering</b>;', 'het verschil uitleggen tussen <b>kernfusie</b> en <b>kernfissie</b>, met toepassingen en de beperkingen van een fusiereactor;',
            'berekenen dat de totale rustenergie daalt bij kernsplijting;', 'de link leggen tussen kernfysica en andere STEM-domeinen (vreedzame en oorlogstoepassingen).']
r_vk = VK5('<b>Halveringstijd</b> en <b>activiteit</b> (hoofdstuk 2).', 'α, β en γ: ioniserend en doordringend vermogen (hoofdstuk 2).', 'Massadefect en <b>E = m · c²</b> (hoofdstuk 2).', 'Energie in J; massa in kg.')
r1 = f'''{ttabel(['Bron', 'Voorbeelden'], [['<b>natuurlijk</b>', 'radon uit de bodem (vooral in de Ardennen), kosmische straling, kalium-40 in voedsel en in je lichaam, gesteenten'],
  ['<b>kunstmatig</b>', 'medische beeldvorming en bestraling, kerncentrales, kernproeven en ongevallen (Tsjernobyl, Fukushima)']])}
{kader('Bestraling en besmetting', '<ul><li><b>Bestraling</b>: straling van een bron buiten je lichaam bereikt je. Je wordt <b>niet</b> radioactief. Ga je weg, dan stopt het.</li><li><b>Besmetting</b>: radioactieve stof komt <b>op</b> of <b>in</b> je lichaam (inademen, inslikken, op je huid). Je blijft bestraald tot de stof weg of vervallen is.</li></ul>')}
{tool('kernfysica.html#r1', 'Vergelijk bestraling en besmetting in de tool')}'''
r2 = f'''{kader('Drie dosissen', '<ul><li><b>Geabsorbeerde dosis</b>: D = E / m, in <b>gray (Gy)</b>: de energie per kg weefsel.</li><li><b>Equivalente dosis</b>: H = w<sub>R</sub> · D, in <b>sievert (Sv)</b>. w<sub>R</sub> zegt hoe schadelijk de straling is (γ en β: 1, α: 20).</li><li><b>Effectieve dosis</b>: E = w<sub>T</sub> · H, in Sv. w<sub>T</sub> zegt hoe gevoelig het orgaan is (longen 0,12, schildklier 0,04, hele lichaam 1).</li></ul>')}
<p>In België krijg je gemiddeld ongeveer 4 à 5 mSv per jaar: ongeveer de helft natuurlijk, de rest vooral door medische onderzoeken.</p>
{kader('Bescherm je', '<ul><li><b>Afstand</b>: hoe verder, hoe minder straling.</li><li><b>Tijd</b>: zo kort mogelijk.</li><li><b>Afscherming</b>: lood, beton, water.</li><li>Niet eten, drinken of roken waar radioactieve stoffen zijn: vermijd besmetting.</li></ul>')}
{tool('kernfysica.html#r2', 'Bereken een dosis in de tool')}'''
r3 = f'''{kader('Datering', '<ul><li><b>Koolstof-14</b> (T<sub>½</sub> = 5730 jaar): levende wezens nemen C-14 op. Na de dood vervalt het. Uit het deel dat overblijft, bereken je de ouderdom (tot ongeveer 50 000 jaar).</li><li><b>Gesteenten</b>: met uranium-238 of kalium-40 (halveringstijden van miljarden jaren).</li></ul><p>N = N<sub>0</sub> · (½)<sup>t / T½</sup></p>')}
<p>Voorbeeld: een bot bevat nog ¼ van het C-14 van een levend wezen. Dat is 2 halveringstijden: 2 · 5730 = 11 460 jaar oud.</p>'''
r4 = f'''{kader('Kernfissie en kernfusie', '<ul><li><b>Kernfissie</b>: een zware kern (U-235) splijt na het opnemen van een neutron in twee middelzware kernen en 2 à 3 neutronen. Die neutronen kunnen nieuwe kernen splijten: een <b>kettingreactie</b>.</li><li><b>Kernfusie</b>: twee lichte kernen smelten samen tot een zwaardere (bv. D + T → He + n).</li><li>In beide gevallen <b>daalt de totale rustenergie</b>: dat verschil komt vrij.</li></ul>')}
{figuur(f_fissie(), 'Een neutron splijt U-235 in barium-141 en krypton-92. Er komen 3 neutronen vrij.')}
<p>De <b>zon</b> is de belangrijkste fusiereactor voor ons: ze fuseert waterstof tot helium. Op aarde wil men fusie gebruiken (ITER in Frankrijk), maar het is moeilijk: je hebt meer dan 100 miljoen °C nodig, het hete plasma moet je met sterke magneetvelden insluiten en geen materiaal mag het raken. <b>Kerncentrales</b> (Doel, Tihange) gebruiken fissie.</p>
{tool('kernfysica.html#r4', 'Bekijk fissie en fusie in de tool')}'''
r5 = f'''{ttabel(['Toepassing', 'Hoe?'], [['radioactieve tracers', 'een kleine hoeveelheid radioactieve stof volgen in het lichaam (Tc-99m) of in een leiding (lekken opsporen)'],
  ['radiotherapie', 'kankercellen doden met gerichte straling'], ['X-stralentomografie (CT-scan)', 'veel röntgenfoto’s uit verschillende hoeken geven een 3D-beeld'],
  ['doorstraling', 'lassen in pijpleidingen controleren met γ-straling; voedsel bestralen om bacteriën te doden'], ['kwaliteitsmetingen', 'de dikte van papier of metaal meten met β-straling'],
  ['neutronenactiveringsanalyse', 'een stof met neutronen bestralen en de straling meten: zo vind je welke elementen erin zitten (bv. bij kunst of forensisch onderzoek)'],
  ['kernwapens', 'een ongecontroleerde kettingreactie (Hiroshima en Nagasaki, 1945)']])}
{tool('kernfysica.html#r5', 'Bekijk toepassingen in de tool')}'''
def f_fusie(opl=False):
    o = '<rect width="600" height="180" fill="#fff"/>' + kernbol(70, 90, 1, 1, 11, 7) + t(70, 150, 'D', INK, 'middle', 13) + t(120, 96, '+', INK, 'middle', 20) + kernbol(170, 90, 1, 2, 11, 8) + t(170, 150, 'T', INK, 'middle', 13)
    o += pijl(220, 90, 290, 90, INK, 3)
    if opl: o += kernbol(360, 90, 2, 2, 11, 9) + t(360, 150, 'He-4', INK, 'middle', 13) + t(410, 96, '+', INK, 'middle', 20) + f'<circle cx="460" cy="90" r="11" fill="#94a3b8" stroke="{INK}"/>' + t(460, 150, 'n', INK, 'middle', 13)
    else: o += f'<rect x="320" y="40" width="200" height="100" rx="8" fill="none" stroke="#cbd5e1" stroke-dasharray="5 4"/>'
    return svg(o, 600, 180)
r_oef = [
 oef_fig('opl_x', 0, 'Tekenen: kernfusie', 'Een deuteriumkern (D) en een tritiumkern (T) fuseren tot een heliumkern en een deeltje. Teken de producten in de kader: protonen rood, neutronen grijs. Welk deeltje komt vrij?', f_fusie(),
   [('Tellen', 'links: 2 p en 3 n'), ('He-4', '2 p en 2 n'), ('Over', '1 neutron')], 'D + T → He-4 + n.', f_fusie(True)),
 oef_fig('opl_x', 0, 'Tekenen: de kettingreactie', 'Teken hoe de drie vrijgekomen neutronen elk een nieuwe U-235-kern kunnen splijten. Waarom groeit de reactie zo snel? Hoe houdt een kerncentrale ze onder controle?', f_fissie(),
   [('Groei', '1 → 3 → 9 → 27 … splijtingen'), ('Controle', 'regelstaven nemen neutronen op: gemiddeld splijt elk neutron precies één nieuwe kern')], 'In een kerncentrale blijft de kettingreactie constant.', f_fissie(True)),
 oef('opl_x', 0, 'Bestraling of besmetting?', '<ol class="deelvragen" type="a"><li>Je krijgt een röntgenfoto van je arm.</li><li>Je ademt radon in in een kelder.</li><li>Je eet paddenstoelen met radioactief cesium.</li><li>Een lasser wordt bestraald bij een controle met γ-straling.</li></ol>', [
   ('a', 'bestraling'), ('b', 'besmetting'), ('c', 'besmetting'), ('d', 'bestraling')], 'Zit de stof in of op je lichaam? Dan is het besmetting.'),
 oef('opl_x', 0, 'Dosis', 'Een long van 1,0 kg absorbeert 2,0 mJ energie van α-straling.<ol class="deelvragen" type="a"><li>Bereken de geabsorbeerde dosis.</li><li>Bereken de equivalente dosis (w<sub>R</sub> = 20).</li><li>Bereken de effectieve dosis (w<sub>T</sub> = 0,12).</li></ol>', [
   ('a', 'D = E / m = 2,0 · 10⁻³ J / 1,0 kg = 2,0 · 10⁻³ Gy = 2,0 mGy'), ('b', 'H = w<sub>R</sub> · D = 20 · 2,0 mGy = 40 mSv'), ('c', 'E = w<sub>T</sub> · H = 0,12 · 40 mSv = 4,8 mSv'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 4,8 mSv')], 'E = 4,8 mSv: evenveel als een jaar gemiddelde achtergrond.'),
 oef('opl_x', 0, 'Datering', 'In een stuk hout uit een graf is nog ⅛ van het C-14 over. Hoe oud is het hout?', [
   ('Aantal T½', '⅛ = (½)³: 3 halveringstijden'), ('Leeftijd', '3 · 5730 = 17 190 jaar')], 'Ongeveer 17 000 jaar.'),
 oef('opl_x', 0, 'Rustenergie bij fissie', 'Bij één splijting van U-235 verdwijnt 0,20 u massa. Bereken de energie in MeV en in J.', [
   ('MeV', '0,20 u · 931,4938 MeV/u = 1,9 · 10² MeV'), ('J', '1,9 · 10⁸ eV · 1,60 · 10⁻¹⁹ J/eV = 3,04 · 10⁻¹¹ J'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 3,04 · 10⁻¹¹ J ≈ 3,0 · 10⁻¹¹ J')], 'Ongeveer 190 MeV per splijting.')]
r_sam = '''<p><b>Natuurlijke</b> radioactiviteit (radon, kosmisch, voedsel) en <b>kunstmatige</b> (medisch, kerncentrales). <b>Bestraling</b>: bron buiten het lichaam; <b>besmetting</b>: radioactieve stof op of in het lichaam.</p>
<p><b>Dosis</b>: geabsorbeerd D = E / m (Gy); equivalent H = w<sub>R</sub> · D (Sv); effectief E = w<sub>T</sub> · H (Sv). Bescherming: afstand, tijd, afscherming.</p>
<p><b>Datering</b> met C-14 (5730 jaar) of U-238. <b>Fissie</b>: zware kern splijt (kerncentrale, kettingreactie). <b>Fusie</b>: lichte kernen smelten samen (zon, ITER). De totale rustenergie daalt: die energie komt vrij.</p>
<p><b>Toepassingen</b>: tracers, radiotherapie, CT, doorstraling, diktemeting, neutronenactiveringsanalyse, kernwapens.</p>'''
C_r = dict(delen=[
 D5('Je krijgt elke dag een beetje straling, vooral uit de natuur. Bij bestraling word je niet radioactief, bij besmetting draag je de bron mee.',
   ('Radon in de kelder', 'Waarom raadt men aan om een kelder in de Ardennen goed te verluchten?',
    [('Bron', 'uit de bodem ontsnapt radongas (uit de vervalreeks van uranium).'), ('Besmetting', 'je ademt radon in; het vervalt in je longen met α-straling.'), ('Verluchten', 'zo daalt de hoeveelheid radon in de lucht.')]),
   [('Word je radioactief van een röntgenfoto?', 'Nee: dat is bestraling. Er komt geen radioactieve stof in je lichaam.'), ('Waarom is besmetting gevaarlijker dan bestraling?', 'De bron zit in je lichaam en blijft je bestralen, ook α-straling die binnenin veel schade doet.')],
   ([('Noem een bron van natuurlijke straling.', 'radon, kosmische straling, kalium-40')], [('Radon inademen: bestraling of besmetting?', 'besmetting'), ('CT-scan?', 'bestraling')], [('Bestraling: word je radioactief?', 'nee')])),
 D5('Niet elke straling en niet elk orgaan is even gevoelig. Daarom reken je in drie stappen van energie naar effectieve dosis.',
   ('Een longfoto', 'Bij een longfoto krijgen de longen (1,0 kg) 0,10 mJ van X-straling. Bereken de geabsorbeerde dosis, de equivalente dosis en de effectieve dosis.',
    [('D', 'D = E / m = 0,10 · 10⁻³ J / 1,0 kg = 0,10 mGy.'), ('H', 'X-straling: w<sub>R</sub> = 1 → H = 0,10 mSv.'), ('E', 'longen: w<sub>T</sub> = 0,12 → E = 0,012 mSv.')]),
   [('Waarom heeft α-straling een w<sub>R</sub> van 20?', 'α ioniseert heel sterk: dezelfde energie doet veel meer schade.'), ('Je krijgt een geabsorbeerde dosis van 2,0 mGy aan α-straling (stralingsweegfactor 20). Bereken de equivalente dosis.', 'H = w<sub>R</sub> · D = 20 · 2,0 mGy = 40 mSv.')],
   ([('Eenheid van energie?', 'joule')], [('Eenheid effectieve dosis?', 'sievert (Sv)'), ('w<sub>R</sub> van γ?', '1')], [('Geabsorbeerde dosis = …', 'energie per kg')])),
 D5('Met de halveringstijd bereken je hoe oud iets is.',
   ('Een mummie', 'Een mummie bevat nog 70 % van het C-14 van een levend wezen. Hoe oud is ze ongeveer?',
    [('Vergelijken', '½ = 50 % hoort bij 5730 jaar; 70 % is minder dan één halveringstijd.'), ('Formule', '0,70 = (½)<sup>t / 5730</sup> → t = 5730 · log 0,70 / log 0,5.'), ('Rekenen', 't ≈ 2,9 · 10³ jaar.')]),
   [('Waarom kan je met C-14 geen dinosaurussen dateren?', 'Na 65 miljoen jaar is er geen meetbare hoeveelheid C-14 meer over.'), ('Een bot bevat nog 25 % van zijn C-14 (halveringstijd 5730 jaar). Hoe oud is het?', '25 % = 2 halveringstijden: 2 · 5730 jaar = 1,1 · 10⁴ jaar.')],
   ([('(½)² = …', '¼')], [('¼ over: aantal T½?', '2'), ('T½ van C-14?', '5730 jaar')], [('Datering gebruikt …', 'de halveringstijd')])),
 D5('Bij fissie splijt een zware kern, bij fusie smelten lichte kernen samen. In beide gevallen verdwijnt massa: die wordt energie.',
   ('Waarom energie?', 'Waarom komt er energie vrij als U-235 splijt?',
    [('Bindingsenergie', 'de middelzware brokstukken hebben een grotere specifieke bindingsenergie.'), ('Massa', 'de totale rustenergie (en dus massa) van de producten is kleiner.'), ('Energie', 'het verschil komt vrij volgens E = m · c², ongeveer 200 MeV per splijting.')]),
   [('Waarom is kernfusie op aarde zo moeilijk?', 'Je hebt een temperatuur van meer dan 100 miljoen °C nodig en het plasma moet je met magneetvelden insluiten.'), ('Wat is een kettingreactie?', 'De vrijgekomen neutronen splijten nieuwe kernen, die weer neutronen vrijmaken.')],
   ([('E = …', 'm · c²')], [('Zon: fissie of fusie?', 'fusie'), ('Kerncentrale Doel?', 'fissie')], [('Wat daalt bij fissie en fusie?', 'de totale rustenergie')]),
   '<b>Fissie</b> = splijten (zwaar), <b>fusie</b> = samensmelten (licht). Verwar ze niet.'),
 D5('Kernfysica wordt gebruikt in de geneeskunde, de industrie en het onderzoek, maar ook in wapens.',
   ('Een PET-scan', 'Bij een PET-scan krijgt een patiënt suiker met fluor-18 (T<sub>½</sub> = 110 min). Waarom deze stof?',
    [('Tracer', 'kankercellen nemen veel suiker op: daar hoopt de stof zich op.'), ('Straling', 'F-18 zendt β⁺ uit; die geeft γ-straling die de scanner meet.'), ('Korte T½', 'na een dag is de stof bijna helemaal vervallen.')]),
   [('Waarom bestraalt men voedsel?', 'Om bacteriën te doden; het voedsel wordt zelf niet radioactief.'), ('Wat doet neutronenactiveringsanalyse?', 'Ze bepaalt welke elementen in een stof zitten, door die met neutronen te bestralen.')],
   ([('Wat is een tracer?', 'een radioactieve stof die je volgt')], [('Radiotherapie: doel?', 'kankercellen doden'), ('Lasnaden controleren: welke straling?', 'γ')], [('Noem een oorlogstoepassing.', 'kernwapens')]))],
 uitd=[('Uitdaging · Ötzi', 'In het lichaam van Ötzi, de ijsmummie uit de Alpen, zit nog ongeveer 53 % van het oorspronkelijke C-14. Bereken hoe oud hij is. Waarom kan je de exacte ouderdom van één bot niet tot op het jaar bepalen?',
        [('Formule', 't = 5730 · log 0,53 / log 0,5'), ('Rekenen', 't ≈ 5,2 · 10³ jaar'), ('Onzekerheid', 'verval is stochastisch en de meting heeft een foutenmarge')],
        'Ötzi is ongeveer 5200 jaar oud.', 'Schrijf N / N₀ = (½)<sup>t / T½</sup> en neem van beide kanten de logaritme. Gebruik tot slot wat je weet over stochastische processen.'),
       ('Uitdaging · Een kerncentrale', 'Een kerncentrale levert 1000 MW elektrisch vermogen met een rendement van 33 %. Hoeveel splijtingen (200 MeV elk) gebeuren er per seconde? Hoeveel massa verdwijnt er per dag?',
        [('Vermogen', 'thermisch: 1000 MW / 0,33 = 3,0 · 10³ MW = 3,0 · 10⁹ W'), ('Splijtingen', '200 MeV = 3,2 · 10⁻¹¹ J → 3,0 · 10⁹ J/s / 3,2 · 10⁻¹¹ J = 9,4 · 10¹⁹ per seconde'),
         ('Massa', 'E per dag = 3,0 · 10⁹ W · 86 400 s = 2,6 · 10¹⁴ J → m = E / c² = 2,6 · 10¹⁴ J / (3,00 · 10⁸ m/s)² = 2,889 · 10⁻³ kg'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 2,889 · 10⁻³ kg ≈ 2,9 · 10⁻³ kg')], 'Ongeveer 3 g massa per dag wordt energie.', 'Gebruik rendement (4de jaar) en E = m · c².'),
       ('Uitdaging · Een besmette werknemer', 'Een werknemer slikt per ongeluk jodium-131 in (halveringstijd: 8 dagen). Leg uit waarom men hem kaliumjodide geeft, en hoe lang het duurt tot de activiteit tot 1/16 gedaald is.',
        [('Kaliumjodide', 'de schildklier zit vol met gewoon jodium en neemt het radioactieve jodium niet meer op'), ('Tijd', '1/16 = (½)⁴: 4 · 8 = 32 dagen')], '32 dagen; de schildklier wordt beschermd.', None)],
 begrip=[('natuurlijke radioactiviteit', 'straling uit de natuur: radon, kosmisch, kalium-40'), ('kunstmatige radioactiviteit', 'door de mens: medisch, kerncentrales'),
         ('bestraling', 'straling van een bron buiten het lichaam'), ('besmetting', 'radioactieve stof op of in het lichaam'), ('geabsorbeerde dosis', 'D = E / m, in gray (Gy)'),
         ('equivalente dosis', 'H = w<sub>R</sub> · D, in sievert (Sv)'), ('effectieve dosis', 'E = w<sub>T</sub> · H, in sievert (Sv)'), ('C-14-datering', 'ouderdom bepalen met het verval van koolstof-14'),
         ('kernfissie', 'een zware kern splijt in twee middelzware kernen'), ('kettingreactie', 'vrijgekomen neutronen splijten nieuwe kernen'), ('kernfusie', 'lichte kernen smelten samen'),
         ('tracer', 'radioactieve stof die je volgt in een lichaam of systeem')])

# ------------------------------------------------------------------ pagina's
T3e, T4e = 'Fysica 5de jaar · Thema 3 Elektromagnetisme · Hoofdstuk ', 'Fysica 5de jaar · Thema 4 Kernfysica · Hoofdstuk '
INTRO5 = lambda href, naam: f'Werk dit hoofdstuk samen met de tool <a href="{href}">{naam}</a>. Oefeningen maak je op papier.' + INTRO_EXTRA
P5 = [('cursus-magnetisme.html', T3e + '1', 'Magnetische verschijnselen', 'elektromagnetisme.html', 'Elektromagnetisme', m_doelen, m_vk,
       [('Magnetische polen en veldlijnen', m1), ('Weissgebieden en magnetische influentie', m2), ('Magnetisch veld door een elektrische stroom', m3), ('Elektromagneten en toepassingen', m4)], m_oef, m_sam, C_m),
      ('cursus-lorentzkracht.html', T3e + '2', 'Kracht op een elektrische stroom', 'elektromagnetisme.html#k1', 'Elektromagnetisme', k_doelen, k_vk,
       [('Lorentzkracht op een stroomvoerende geleider', l1), ('Lorentzkracht op een bewegende lading', l2), ('De gelijkstroommotor', l3)], k_oef, k_sam, C_k),
      ('cursus-inductie.html', T3e + '3', 'Elektromagnetische inductie', 'elektromagnetisme.html#i1', 'Elektromagnetisme', i_doelen, i_vk,
       [('Faraday en Lenz', i1), ('Bewegende geleider in een magnetisch veld', i2), ('Wervelstromen en de transformator', i3), ('De wisselspanningsgenerator', i4)], i_oef, i_sam, C_i),
      ('cursus-atoommodel.html', T4e + '1', 'Het atoommodel', 'kernfysica.html', 'Kernfysica', a_doelen, a_vk,
       [('Bouw van het atoom en atomaire eenheden', a1), ('Licht als deeltje: Planck en Einstein', a_kw1), ('Het atoommodel van Bohr', a_kw2), ('Deeltjes als golf: De Broglie, Heisenberg en Schrödinger', a_kw3), ('Kwantumfysica en de maatschappij', a_kw4), ('Het standaardmodel', a2)], a_oef, a_sam, C_a),
      ('cursus-kernverval.html', T4e + '2', 'Verval van kernen', 'kernfysica.html#v1', 'Kernfysica', v_doelen, v_vk,
       [('(In)stabiliteit en soorten verval', v1), ('Massa en energie', v2), ('Vervalreeksen', v3), ('Halveringstijd en activiteit', v4), ('Ioniserend en doordringend vermogen', v5)], v_oef, v_sam, C_v),
      ('cursus-radioactiviteit.html', T4e + '3', 'Radioactiviteit in de maatschappij', 'kernfysica.html#r1', 'Kernfysica', r_doelen, r_vk,
       [('Radioactiviteit rondom ons', r1), ('Dosis en bescherming', r2), ('Dateringstechnieken', r3), ('Energie uit atoomkernen', r4), ('Toepassingen', r5)], r_oef, r_sam, C_r)]
for bestand, eyebrow, titel, href, naam, doelen, vk_, delen, oefs, sam, c in P5:
    ref = (href.split('#')[0] + '#oef', 'Oefen verder in de tool')
    pagina(bestand, eyebrow, titel, INTRO5(href, naam), LD5(doelen), vk_, delen, OEF5(oefs, ref), SAM5(sam), c, eerste=False)

# symbolische breuken met een horizontale breukstreep (zoals in 4NW)
_TERM = r'(?:1(?!\d)|Δ?[A-Za-zΦμπ](?:<sub>[^<]{1,14}</sub>)?|\((?:[^()<]|<sub>[^<]*</sub>)+\))'
_PROD = rf'{_TERM}(?: · {_TERM})*'
_BREUK = re.compile(rf'(?<![\w>/,])({_PROD}) / ({_PROD})(?![\w(])')
def _mb(m):
    a, b = m.group(1), m.group(2)
    if re.search(r'\d', re.sub(r'<sub>.*?</sub>', '', b).replace('(2π', '(π')) and not b.startswith('(2π'): return m.group(0)
    b = b[1:-1] if b.startswith('(') and b.endswith(')') and b.count('(') == 1 else b
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
for bestand, *_ in P5:
    pad = '/home/claude/toolswetenschappen/' + bestand
    s_ = open(pad, encoding='utf-8').read(); hoofd, sep, rest = s_.partition('<body')
    stukken = re.split(r'(<svg.*?</svg>|<script.*?</script>|<style.*?</style>)', rest, flags=re.S)
    stukken = [st if st.startswith(('<svg', '<script', '<style')) else _BREUK.sub(_mb, st) for st in stukken]
    open(pad, 'w', encoding='utf-8').write(hoofd + sep + ''.join(stukken))
