"""Voorblad (A4, over het hele blad) per cursus: sobere lijntekening in de kleur van het vak.
Zelf getekend en fysisch juist (lens: echte constructie; veldlijnen: berekend; schillenmodel: verdeling volgens de richtlijnen).
Gebruik: python3 voorblad.py  → /home/claude/word/beeld/voorblad_<id>.svg ; daarna node voorblad_png.js zet ze om naar png."""
import math, os

UIT = '/home/claude/word/beeld/'
W, H = 1240, 1754
INFO = {
    'fysica-3nw': ('Fysica', '3NW', '3de jaar · Natuurwetenschappen', '#2F6FB0', 'drie'),
    'fysica-4nw': ('Fysica', '4NW', '4de jaar · Natuurwetenschappen', '#2F6FB0', 'vier'),
    'fysica-5wet': ('Fysica', '5Wet', '5de jaar · Wetenschappen', '#2F6FB0', 'veld'),
    'fysica-3aso': ('Fysica', '3ASO', '3de jaar', '#2F6FB0', 'beweging'),
    'biologie-3aso': ('Biologie', '3ASO', '3de jaar', '#3E8E41', 'reflex'),
    'chemie-3aso': ('Chemie', '3ASO', '3de jaar', '#D46A1A', 'atoom'),
}
LIJN = 'stroke="#fff" fill="none" stroke-linecap="round" stroke-linejoin="round"'


def donker(h, f):
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(c * f) for c in (r, g, b))


def pijl(x1, y1, x2, y2, w=5, kop=22, op=1):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - kop * math.cos(a - .4), y2 - kop * math.sin(a - .4)); p2 = (x2 - kop * math.cos(a + .4), y2 - kop * math.sin(a + .4))
    return (f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" {LIJN} stroke-width="{w}" opacity="{op}"/>'
            f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{x2:.1f},{y2:.1f} L{p2[0]:.1f},{p2[1]:.1f}" {LIJN} stroke-width="{w}" opacity="{op}"/>')


def lens(cx=620, ay=930, f=180, do=400, h=150, half=250):  # bolle lens, voorwerp buiten 2F: echte constructie met de drie hoofdstralen
    di = 1 / (1 / f - 1 / do); hb = -h * di / do
    ox, ix = cx - do, cx + di
    s = f'<path d="M80,{ay} H1160" {LIJN} stroke-width="2.5" opacity=".55" stroke-dasharray="14 10"/>'
    s += pijl(cx, ay + half, cx, ay - half, 4, 26, .95) + pijl(cx, ay - half, cx, ay + half, 4, 26, .95)  # symbolische lens
    for x, t in ((cx - f, 'F'), (cx + f, "F'"), (cx - 2 * f, '2F'), (cx + 2 * f, "2F'")):
        s += f'<circle cx="{x}" cy="{ay}" r="7" fill="#fff"/><text x="{x}" y="{ay + 48}" fill="#fff" font-size="30" text-anchor="middle" opacity=".85">{t}</text>'
    s += pijl(ox, ay, ox, ay - h, 6, 24)
    s += pijl(ix, ay, ix, ay - hb, 6, 24)
    top, beeld = (ox, ay - h), (ix, ay - hb)
    for pts in ([top, (cx, ay - h), beeld], [top, beeld], [top, (cx, ay - hb), beeld]):
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        s += f'<path d="{d}" {LIJN} stroke-width="3" opacity=".8"/>'
    return s


def vat():  # vat met water: hoe dieper het gaatje, hoe verder de straal spuit
    x0, x1, top, bod, lvl = 330, 640, 520, 1320, 600
    s = f'<path d="M{x0},{top} V{bod} H{x1} V{top}" {LIJN} stroke-width="6"/>'
    s += f'<rect x="{x0 + 4}" y="{lvl}" width="{x1 - x0 - 8}" height="{bod - lvl - 4}" fill="#fff" opacity=".12"/>'
    s += f'<path d="M{x0 + 4},{lvl} H{x1 - 4}" {LIJN} stroke-width="3" opacity=".8"/>'
    D = 120                                # elke straal tekenen tot 120 px onder zijn gaatje
    for hy in (800, 1000, 1200):
        diep = hy - lvl
        bereik = 2 * math.sqrt(diep * D)       # Torricelli: horizontale afstand bij dezelfde valhoogte
        pts = [(x1 + bereik * k / 40, hy + D * (k / 40) ** 2) for k in range(41)]
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        s += f'<path d="{d}" {LIJN} stroke-width="5" opacity=".9"/>'
        s += f'<circle cx="{x1}" cy="{hy}" r="7" fill="#fff"/>'
        s += pijl(x0 + 40, hy, x0 + 40 + diep * .35, hy, 4, 18, .7)
    return s


def veld():  # veldlijnen van een positieve en een negatieve lading (berekend)
    q = [(440, 930, 1), (800, 930, -1)]
    def E(x, y):
        ex = ey = 0
        for qx, qy, s_ in q:
            dx, dy = x - qx, y - qy; r3 = (dx * dx + dy * dy) ** 1.5 + 1e-9
            ex += s_ * dx / r3; ey += s_ * dy / r3
        return ex, ey
    s = ''
    n = 16
    for k in range(n):
        a = 2 * math.pi * (k + .5) / n
        x, y = 440 + 22 * math.cos(a), 930 + 22 * math.sin(a)
        pts = [(x, y)]
        for _ in range(3000):
            ex, ey = E(x, y); e = math.hypot(ex, ey)
            x += 3 * ex / e; y += 3 * ey / e
            if math.hypot(x - 800, y - 930) < 22 or not (70 < x < 1170 and 470 < y < 1480): break
            pts.append((x, y))
        d = 'M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts[::3])
        s += f'<path d="{d}" {LIJN} stroke-width="3" opacity=".75"/>'
        if len(pts) > 40:
            i = len(pts) // 2; (ax, ay), (bx, by) = pts[i - 4], pts[i]
            if 230 < by < 1560:
                g = math.atan2(by - ay, bx - ax)
                s += f'<path d="M{bx - 20 * math.cos(g - .45):.1f},{by - 20 * math.sin(g - .45):.1f} L{bx:.1f},{by:.1f} L{bx - 20 * math.cos(g + .45):.1f},{by - 20 * math.sin(g + .45):.1f}" {LIJN} stroke-width="3" opacity=".9"/>'
    # lijnen die in de negatieve lading eindigen maar niet uit de positieve komen (rechts van −): terug volgen
    for k in range(n):
        a = 2 * math.pi * (k + .5) / n
        x, y = 800 + 22 * math.cos(a), 930 + 22 * math.sin(a)
        pts = [(x, y)]; naar_plus = False
        for _ in range(3000):
            ex, ey = E(x, y); e = math.hypot(ex, ey)
            x -= 3 * ex / e; y -= 3 * ey / e
            if math.hypot(x - 440, y - 930) < 22: naar_plus = True; break
            if not (70 < x < 1170 and 470 < y < 1480): break
            pts.append((x, y))
        if naar_plus or len(pts) < 10: continue
        d = 'M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts[::3])
        s += f'<path d="{d}" {LIJN} stroke-width="3" opacity=".75"/>'
        if len(pts) > 40:
            i = len(pts) // 2; (ax, ay), (bx, by) = pts[i], pts[i - 4]   # zin van E: naar de negatieve lading toe
            if 230 < by < 1560:
                g = math.atan2(by - ay, bx - ax)
                s += f'<path d="M{bx - 20 * math.cos(g - .45):.1f},{by - 20 * math.sin(g - .45):.1f} L{bx:.1f},{by:.1f} L{bx - 20 * math.cos(g + .45):.1f},{by - 20 * math.sin(g + .45):.1f}" {LIJN} stroke-width="3" opacity=".9"/>'
    for qx, qy, s_ in q:
        s += f'<circle cx="{qx}" cy="{qy}" r="44" fill="#fff"/><text x="{qx}" y="{qy + 20}" font-size="60" font-weight="700" text-anchor="middle" fill="#1F4E80">{"+" if s_ > 0 else "−"}</text>'
    return s


def beweging():  # x(t)-grafiek met rechte stukken en knikken (3ASO)
    gx, gy, gw, gh = 230, 1350, 780, 700
    s = ''
    for i in range(1, 9):
        s += f'<path d="M{gx + i * gw / 8},{gy} V{gy - gh}" {LIJN} stroke-width="1.5" opacity=".25"/>'
    for i in range(1, 8):
        s += f'<path d="M{gx},{gy - i * gh / 7} H{gx + gw}" {LIJN} stroke-width="1.5" opacity=".25"/>'
    s += pijl(gx, gy, gx + gw + 40, gy, 4, 20) + pijl(gx, gy, gx, gy - gh - 40, 4, 20)
    s += f'<text x="{gx + gw + 40}" y="{gy + 50}" fill="#fff" font-size="34" text-anchor="end">t (s)</text>'
    s += f'<text x="{gx - 20}" y="{gy - gh - 50}" fill="#fff" font-size="34" text-anchor="start">x (m)</text>'
    pts = [(0, 0), (3, 4), (5, 4), (8, 6.5)]
    d = 'M' + ' L'.join(f'{gx + a * gw / 8:.1f},{gy - b * gh / 7:.1f}' for a, b in pts)
    s += f'<path d="{d}" {LIJN} stroke-width="7"/>'
    for a, b in pts:
        s += f'<circle cx="{gx + a * gw / 8:.1f}" cy="{gy - b * gh / 7:.1f}" r="9" fill="#fff"/>'
    return s


def blad():  # blad met nerven: middennerf en vloeiende zijnerven
    s = ''
    top, voet, cx = 470, 1400, 620
    rand = f'M{cx},{top} C{cx + 330},{top + 260} {cx + 360},{voet - 300} {cx},{voet} C{cx - 360},{voet - 300} {cx - 330},{top + 260} {cx},{top} Z'
    s += f'<path d="{rand}" fill="#fff" fill-opacity=".1" {LIJN.replace("fill=\"none\" ", "")} stroke-width="6"/>'
    s += f'<path d="M{cx},{top + 30} Q{cx + 12},{(top + voet) / 2} {cx},{voet + 170}" {LIJN} stroke-width="7"/>'
    for i in range(1, 9):
        y = top + i * (voet - top) / 9.5
        w = 300 * math.sin(math.pi * (y - top) / (voet - top)) ** .8
        for sg in (1, -1):
            s += f'<path d="M{cx + 4 * sg},{y + 40} Q{cx + sg * w * .55},{y - 10} {cx + sg * w * .92},{y - 70}" {LIJN} stroke-width="3.5" opacity=".85"/>'
    return s


def atoom():  # schillenmodel van natrium (2/8/1): K-schil 2 samen bovenaan, dan boven, rechts, onder, links
    cx, cy = 620, 930
    s = f'<circle cx="{cx}" cy="{cy}" r="70" fill="#fff" fill-opacity=".9"/><text x="{cx}" y="{cy + 18}" font-size="52" font-weight="700" text-anchor="middle" fill="{donker("#D46A1A", .6)}">Na</text>'
    R = [0, 150, 260, 370]
    for r in R[1:]:
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" {LIJN} stroke-width="3" opacity=".8"/>'
    def plaats(n, schil):
        r = R[schil]; uit = []
        if schil == 1:
            for k in range(n): uit.append(-math.pi / 2 + (k - (n - 1) / 2) * 0.32)
            return [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in uit]
        per = [0, 0, 0, 0]
        for k in range(n): per[k % 4] += 1
        for j, m in enumerate(per):
            for q in range(m):
                a = -math.pi / 2 + j * math.pi / 2 + (q - (m - 1) / 2) * 0.16
                uit.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        return uit
    for schil, n in ((1, 2), (2, 8), (3, 1)):
        for x, y in plaats(n, schil):
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{17 if schil < 3 else 20}" fill="#fff"/>'
    return s


def drie():  # 3NW: lenzen, kracht en snelheid
    s = lens(cx=620, ay=690, f=150, do=330, h=120, half=190)
    # kracht: blok op de grond, aandrijfkracht en wrijving (resulterende kracht naar rechts)
    gy = 1330
    s += f'<path d="M110,{gy} H560" {LIJN} stroke-width="3" opacity=".6"/>'
    s += f'<rect x="250" y="{gy - 120}" width="150" height="120" rx="6" fill="#fff" fill-opacity=".12" {LIJN.replace("fill=\"none\" ", "")} stroke-width="5"/>'
    s += f'<circle cx="325" cy="{gy - 60}" r="8" fill="#fff"/>'
    s += pijl(325, gy - 60, 545, gy - 60, 6, 24) + pijl(325, gy - 60, 205, gy - 60, 6, 24, .8)
    # geen labels: sober
    # snelheid: x(t)-grafiek van een eenparige beweging
    gx, gy2, gw, gh = 700, 1360, 400, 330
    for i in range(1, 5):
        s += f'<path d="M{gx + i * gw / 5},{gy2} V{gy2 - gh}" {LIJN} stroke-width="1.5" opacity=".25"/><path d="M{gx},{gy2 - i * gh / 5} H{gx + gw}" {LIJN} stroke-width="1.5" opacity=".25"/>'
    s += pijl(gx, gy2, gx + gw + 30, gy2, 4, 18) + pijl(gx, gy2, gx, gy2 - gh - 30, 4, 18)
    s += f'<path d="M{gx},{gy2} L{gx + gw * .9},{gy2 - gh * .85}" {LIJN} stroke-width="6"/>'
    s += f'<text x="{gx + gw + 30}" y="{gy2 + 44}" fill="#fff" font-size="28" text-anchor="end">t</text><text x="{gx - 14}" y="{gy2 - gh - 40}" fill="#fff" font-size="28">x</text>'
    return s


def vier():  # 4NW: archimedeskracht, warmte, elektriciteit
    s = ''
    # archimedes: bak water met een drijvend blok, F_A naar boven en F_z naar beneden (even groot)
    x0, x1, top, bod, lvl = 300, 940, 470, 900, 600
    s += f'<path d="M{x0},{top} V{bod} H{x1} V{top}" {LIJN} stroke-width="6"/>'
    s += f'<rect x="{x0 + 4}" y="{lvl}" width="{x1 - x0 - 8}" height="{bod - lvl - 4}" fill="#fff" opacity=".12"/>'
    s += f'<path d="M{x0 + 4},{lvl} H{x1 - 4}" {LIJN} stroke-width="3" opacity=".8"/>'
    bx, bw, bh = 560, 120, 110
    s += f'<rect x="{bx}" y="{lvl - 40}" width="{bw}" height="{bh}" rx="6" fill="#fff" fill-opacity=".25" {LIJN.replace("fill=\"none\" ", "")} stroke-width="5"/>'
    mx, my = bx + bw / 2, lvl - 40 + bh / 2
    s += f'<circle cx="{mx - 14}" cy="{my}" r="7" fill="#fff"/>' + pijl(mx - 14, my, mx - 14, my + 150, 5, 22) + f'<circle cx="{mx + 14}" cy="{lvl + 35}" r="6" fill="#fff"/>' + pijl(mx + 14, lvl + 35, mx + 14, lvl + 35 - 150, 5, 22, .85)
    # warmte: pan op een vuur, met drie kleine horizontale golflijntjes (warmte)
    py = 1150
    s += f'<path d="M150,{py} H470 L440,{py + 120} H180 Z" {LIJN} stroke-width="5"/><path d="M470,{py + 20} H560" {LIJN} stroke-width="6"/>'
    for k in range(3):
        y = py - 50 - k * 34
        s += f'<path d="M230,{y} q25,-14 50,0 t50,0 t50,0 t50,0" {LIJN} stroke-width="4" opacity=".9"/>'
    for k in range(4):
        x = 215 + k * 65
        s += f'<path d="M{x},{py + 190} q-18,-30 0,-55 q16,22 0,55 Z" {LIJN} stroke-width="3" opacity=".85"/>'
    # elektriciteit: kring met spanningsbron, schakelaar en lamp
    cx0, cy0, cw, ch = 700, 1080, 390, 300
    s += f'<path d="M{cx0},{cy0} H{cx0 + 140} M{cx0 + 250},{cy0} H{cx0 + cw} V{cy0 + ch} H{cx0 + 230} M{cx0 + 170},{cy0 + ch} H{cx0} V{cy0}" {LIJN} stroke-width="5"/>'
    s += f'<path d="M{cx0 + 140},{cy0 - 45} V{cy0 + 45} M{cx0 + 170},{cy0 - 25} V{cy0 + 25}" {LIJN} stroke-width="6"/>'   # bron
    s += f'<path d="M{cx0 + 170},{cy0} H{cx0 + 250}" {LIJN} stroke-width="5" opacity="0"/>'
    s += f'<path d="M{cx0 + 170},{cy0} H{cx0 + 190}" {LIJN} stroke-width="5"/><path d="M{cx0 + 190},{cy0} L{cx0 + 245},{cy0 - 30}" {LIJN} stroke-width="5"/><circle cx="{cx0 + 250}" cy="{cy0}" r="6" fill="#fff"/>'  # schakelaar (open)
    lx, ly = cx0 + 200, cy0 + ch
    s += f'<circle cx="{lx}" cy="{ly}" r="30" {LIJN} stroke-width="5"/><path d="M{lx - 21},{ly - 21} L{lx + 21},{ly + 21} M{lx - 21},{ly + 21} L{lx + 21},{ly - 21}" {LIJN} stroke-width="4"/>'
    return s


def reflex():  # 3ASO biologie: zenuwstelsel met reflexboog. Hersenen + ruggenmerg (centraal), arm met receptor in de vingertop en de biceps als effector
    V = LIJN.replace('fill="none" ', '')
    s = '<defs><clipPath id="gh"><path id="ghp" d="M640,640 C585,600 585,500 650,462 C715,425 810,422 878,446 C948,470 990,525 978,592 C972,632 948,652 918,654 C890,656 862,650 842,646 C812,672 748,690 702,674 C672,664 654,654 640,640 Z"/></clipPath></defs>'
    # grote hersenen: omtrek, windingen (binnen de omtrek), sulcus centralis en de laterale groeve
    s += '<g transform="translate(260,30) scale(.8)">'
    s += f'<use href="#ghp" fill="#fff" fill-opacity=".14" {V} stroke-width="5"/>'
    s += '<g clip-path="url(#gh)">'
    for d in ('M800,428 C795,460 812,485 800,510 C790,535 805,560 790,600', 'M765,440 C758,470 772,495 760,520 C750,545 762,565 748,590',
              'M838,440 C832,470 848,495 836,520 C826,545 838,565 826,588', 'M700,648 C750,635 800,645 850,630 C880,622 905,625 930,634',
              'M640,500 C665,488 690,505 715,492 C730,485 740,490 750,482', 'M622,552 C650,535 680,552 705,538 C722,530 735,540 750,532',
              'M655,590 C672,572 695,584 712,570', 'M852,520 C880,505 905,525 930,510 C945,502 955,510 968,505', 'M870,462 C890,480 915,468 935,486',
              'M930,560 C948,545 962,560 978,548', 'M760,668 C790,660 815,674 845,662', 'M690,452 C705,470 725,460 738,472',
              'M880,560 C895,575 915,565 925,580', 'M612,610 C625,600 640,612 650,600', 'M720,465 C735,480 750,468 755,500', 'M690,520 C705,512 725,522 740,512',
              'M870,430 C875,450 895,445 905,458', 'M940,470 C955,490 950,510 970,525', 'M720,690 C740,676 755,684 770,676', 'M860,650 C880,640 900,648 912,640',
              'M640,450 C650,465 668,458 676,472', 'M900,600 C915,615 935,608 950,620'):
        s += f'<path d="{d}" {LIJN} stroke-width="3" opacity=".6"/>'
    s += f'<path d="M665,618 C720,600 770,612 820,596 C860,582 890,585 920,596" {LIJN} stroke-width="4.5" opacity=".85"/>'
    s += '</g>'
    # kleine hersenen met evenwijdige plooien, hersenstam naar het ruggenmerg
    s += f'<path d="M850,652 C880,640 940,645 960,665 C975,690 950,725 905,728 C870,730 845,710 845,690 Z" fill="#fff" fill-opacity=".18" {V} stroke-width="4"/>'
    for k in range(4):
        s += f'<path d="M{856 + k * 2},{668 + k * 14} C{885},{660 + k * 14} {925},{662 + k * 14} {955 - k * 4},{675 + k * 13}" {LIJN} stroke-width="2" opacity=".55"/>'
    s += '</g>'
    # ruggenmerg met wervels (zonder tekst)
    rx = 912
    s += f'<path d="M{rx},548 V1480" {LIJN} stroke-width="10" opacity=".9"/>'
    for y in range(650, 1470, 56):
        s += f'<rect x="{rx - 34}" y="{y}" width="68" height="44" rx="14" fill="#fff" fill-opacity=".22" {LIJN.replace("fill=\"none\" ", "")} stroke-width="3" opacity=".75"/>'

    def tak(x, y, h, l, n, w):
        x2, y2 = x + l * math.cos(h), y + l * math.sin(h)
        t = f'<path d="M{x:.0f},{y:.0f} L{x2:.0f},{y2:.0f}" {LIJN} stroke-width="{w}"/>'
        if n:
            for dh in (-.55, .5):
                t += tak(x2, y2, h + dh, l * .62, n - 1, max(1.6, w - .8))
        return t

    def ster(cx, cy, r, rot, axon):  # cellichaam van een zenuwcel met dendrieten; axon = hoek van de punt waar de axon vertrekt
        hk = [rot + k * 2 * math.pi / 5 for k in range(5)]
        pt = lambda h, q: (cx + q * math.cos(h), cy + q * math.sin(h))
        d = 'M%.0f,%.0f' % pt(hk[0], r)
        for k in range(5):
            c = pt(hk[k] + math.pi / 5, r * .3); e = pt(hk[(k + 1) % 5], r)
            d += ' Q%.0f,%.0f %.0f,%.0f' % (*c, *e)
        t = ''
        for h in hk:
            if abs((h - axon + math.pi) % (2 * math.pi) - math.pi) > .3:
                t += tak(*pt(h, r), h, r * .9, 2, 3.4)
        t += f'<path d="{d} Z" fill="#fff" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>'
        t += f'<ellipse cx="{cx}" cy="{cy}" rx="{r * .3:.0f}" ry="{r * .18:.0f}" fill="#2a5a2c"/>'
        return t

    def axon(x1, x2, y, seg=88):  # axon met myeline-schede (stukjes met insnoeringen ertussen)
        t = f'<path d="M{x1},{y} H{x2}" {LIJN} stroke-width="4"/>'
        lo, hi = min(x1, x2) + 30, max(x1, x2) - 30
        x = lo
        while x + seg <= hi:
            t += f'<rect x="{x}" y="{y - 12}" width="{seg}" height="24" rx="12" fill="#fff" fill-opacity=".15" {LIJN.replace("fill=\"none\" ", "")} stroke-width="2.5" opacity=".85"/>'
            x += seg + 14
        return t

    # gevoelszenuwcel: zintuigcel/receptor links, axon naar het ruggenmerg, cellichaam op een steeltje
    ys = 770
    s += f'<ellipse cx="160" cy="{ys}" rx="40" ry="62" {LIJN} stroke-width="2.5" stroke-dasharray="7 7" opacity=".8"/>'
    for h in (-1.1, -.55, 0, .55, 1.1):
        s += f'<path d="M185,{ys} q{-25 * math.cos(h):.0f},{-25 * math.sin(h) * 1.4:.0f} {-45 * math.cos(h):.0f},{-40 * math.sin(h) * 1.4:.0f}" {LIJN} stroke-width="3"/>'
    s += axon(185, 870, ys)
    s += f'<path d="M540,{ys} V{ys - 60}" {LIJN} stroke-width="4"/><circle cx="540" cy="{ys - 90}" r="32" fill="#fff"/><ellipse cx="540" cy="{ys - 90}" rx="11" ry="7" fill="#2a5a2c"/>'
    s += f'<path d="M860,{ys - 6} L878,{ys} L860,{ys + 6}" {LIJN} stroke-width="4"/>'
    s += f'<path d="M870,{ys} C900,{ys} 930,{ys + 40} 945,{ys + 110}" {LIJN} stroke-width="4"/>' + tak(945, ys + 110, 1.4, 34, 2, 3)
    # schakelzenuwcel in het ruggenmerg
    s += ster(985, 980, 62, -1.25, 1.95)
    s += f'<path d="M{985 + 62 * math.cos(1.95):.0f},{980 + 62 * math.sin(1.95):.0f} C950,1080 930,1120 905,1150" {LIJN} stroke-width="4"/>' + tak(905, 1150, 2.2, 30, 2, 3)
    # bewegingszenuwcel: axon naar de spier, met vertakte eindplaatjes
    ym = 1250
    s += ster(830, ym, 64, math.pi, math.pi)
    s += axon(766, 290, ym)
    s += f'<ellipse cx="200" cy="{ym}" rx="95" ry="130" fill="#fff" fill-opacity=".18" {LIJN.replace("fill=\"none\" ", "")} stroke-width="4"/>'
    for k in range(-3, 4):
        s += f'<path d="M{200 + k * 22},{ym - 118 + abs(k) * 12} Q{205 + k * 26},{ym} {200 + k * 22},{ym + 118 - abs(k) * 12}" {LIJN} stroke-width="1.6" opacity=".45"/>'
    for (dx, dy) in ((-70, -75), (-95, -10), (-80, 55), (-45, 95), (-30, -105)):
        x2, y2 = 290 + dx, ym + dy
        s += f'<path d="M290,{ym} Q{290 + dx * .4:.0f},{ym + dy * .1:.0f} {x2},{y2}" {LIJN} stroke-width="3"/><ellipse cx="{x2}" cy="{y2}" rx="9" ry="5" fill="#fff"/>'
    s += f'<path d="M318,{ym - 6} L300,{ym} L318,{ym + 6}" {LIJN} stroke-width="4"/>'
    return s


TEKEN = dict(drie=drie, vier=vier, reflex=reflex, lens=lens, vat=vat, veld=veld, beweging=beweging, blad=blad, atoom=atoom)


def svg(id_):
    vak, kort, sub, kl, motief = INFO[id_]
    d1, d2 = donker(kl, .62), donker(kl, .85)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter, sans-serif">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{d1}"/><stop offset="1" stop-color="{d2}"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#g)"/>
<text x="110" y="170" fill="#fff" font-size="34" font-weight="700" letter-spacing="6" opacity=".85">{vak.upper()} · {kort}</text>
<text x="104" y="300" fill="#fff" font-size="128" font-weight="800">{vak}</text>
<text x="110" y="370" fill="#fff" font-size="40" opacity=".9">{sub}</text>
{('<g transform="translate(1240,40) scale(-1,1)">' + TEKEN[motief]() + '</g>') if motief == 'reflex' else TEKEN[motief]()}
<text x="110" y="1600" fill="#fff" font-size="40" font-weight="600">Cursus voor het hele schooljaar</text>
<text x="110" y="1656" fill="#fff" font-size="30" opacity=".8">Leerplek wetenschappen · Maria Assumpta Lyceum</text>
</svg>'''


if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True)
    for i in INFO:
        open(f'{UIT}voorblad_{i}.svg', 'w', encoding='utf-8').write(svg(i))
    print('voorbladen:', len(INFO))
