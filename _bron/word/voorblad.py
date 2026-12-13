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
    # ruggenmerg: lange streng vanuit de hersenstam, met zenuwen die links en rechts vertrekken
    rx = 815
    s += f'<path d="M{rx - 26},650 C{rx - 24},700 {rx - 18},740 {rx - 18},780 V1470 Q{rx},1500 {rx + 18},1470 V780 C{rx + 18},740 {rx + 10},700 {rx + 6},660" fill="#fff" fill-opacity=".22" {V} stroke-width="4"/>'
    for y in range(810, 1460, 55):
        if abs(y - 880) < 50: continue
        for z in (-1, 1):
            s += f'<path d="M{rx + z * 18},{y} q{z * 40},10 {z * 80},40" {LIJN} stroke-width="3" opacity=".45"/>'
    # arm (zijaanzicht, persoon kijkt naar links): huid, beenderen, biceps met pezen
    huid = 'M300,1120 C360,1118 410,1112 440,1106 C470,1080 482,1030 492,975 C500,920 515,850 560,835 C610,815 665,840 668,890 C672,990 600,1120 560,1190 C545,1225 510,1240 470,1232 C420,1224 350,1216 300,1212'
    s += f'<path d="{huid} Z" fill="#fff" fill-opacity=".08"/><path d="{huid}" {LIJN} stroke-width="4" opacity=".75"/>'
    s += f'<path d="M590,872 C585,960 560,1080 522,1180" {LIJN} stroke-width="10" opacity=".28"/><path d="M505,1185 C440,1176 375,1170 318,1170" {LIJN} stroke-width="9" opacity=".28"/>'
    s += f'<path d="M562,880 C522,930 502,1010 500,1060 C498,1100 472,1125 448,1140 C498,1125 536,1100 548,1055 C562,1000 577,930 562,880 Z" fill="#fff" fill-opacity=".35" {V} stroke-width="4"/>'
    for k in range(4):
        s += f'<path d="M{550 - k * 9},{902 + k * 8} C{538 - k * 8},980 {532 - k * 8},1050 {505 - k * 6},{1118 - k * 4}" {LIJN} stroke-width="1.8" opacity=".55"/>'
    s += f'<path d="M562,880 L582,856 M448,1140 L425,1150" {LIJN} stroke-width="4"/>'
    # hand: gestrekte wijsvinger met nagel, gebogen vingers, duim met nagel
    s += (f'<path d="M300,1120 C260,1120 220,1124 190,1128 L95,1136 C70,1138 68,1172 92,1171 L175,1166 '
          f'C148,1170 146,1199 172,1200 C147,1205 148,1233 175,1234 C158,1241 166,1262 192,1260 C240,1258 280,1240 300,1212" fill="#fff" fill-opacity=".12" {V} stroke-width="4"/>')
    s += f'<path d="M98,1138 Q94,1150 100,1157 L122,1156 Q125,1146 121,1137" {LIJN} stroke-width="2.5"/><path d="M140,1140 q-4,14 0,28" {LIJN} stroke-width="2" opacity=".6"/>'
    s += f'<path d="M288,1150 C250,1165 215,1178 190,1184 C170,1189 172,1207 192,1204 C228,1199 262,1186 294,1174" fill="#fff" fill-opacity=".12" {V} stroke-width="3.5"/>'
    s += f'<path d="M190,1186 q-6,8 0,16" {LIJN} stroke-width="2.2"/>'
    # kaars met vlam onder de vingertop
    s += f'<path d="M84,1182 C66,1202 70,1226 84,1240 C98,1226 102,1202 84,1182 Z M84,1240 V1250" {LIJN} stroke-width="3"/>'
    s += f'<rect x="67" y="1250" width="34" height="100" rx="4" fill="#fff" fill-opacity=".2" {V} stroke-width="3.5"/>'
    # receptor: vertakt zenuwuiteinde in de vingertop
    s += f'<circle cx="86" cy="1154" r="8" fill="#fff"/>' + ''.join(f'<path d="M86,1154 l{dx},{dy}" {LIJN} stroke-width="2.5"/>' for dx, dy in ((-8, -10), (-10, 4), (0, 11)))
    # gevoelszenuw: vingertop → onderarm → achterkant bovenarm → cellichaam (zenuwknoop) → ruggenmerg
    y1, y2 = 905, 858
    s += f'<path d="M86,1154 C150,1152 240,1160 330,1163 C420,1166 500,1168 540,1150 C590,1110 622,1000 632,950 C640,915 665,905 700,905 L{rx - 18},{y1}" {LIJN} stroke-width="4.5"/>'
    s += f'<circle cx="728" cy="{y1}" r="15" fill="#fff"/>'
    # schakelcel in het ruggenmerg; bewegingszenuw over de schouder naar de biceps, met vertakte eindplaatjes
    s += f'<path d="M{rx - 18},{y1} C{rx + 4},{y1 - 5} {rx + 4},{y2 + 5} {rx - 18},{y2}" {LIJN} stroke-width="3.5"/><circle cx="{rx - 4}" cy="{(y1 + y2) / 2}" r="7" fill="#fff"/>'
    s += f'<path d="M{rx - 18},{y2} C720,{y2} 650,{y2 - 2} 600,{y2 + 8} C570,{y2 + 18} 560,950 548,1000" {LIJN} stroke-width="4.5"/>'
    s += ''.join(f'<path d="M548,1000 l{dx},{dy}" {LIJN} stroke-width="2.5"/>' for dx, dy in ((-16, -8), (-14, 10), (-2, 16)))
    for (x, y, g) in ((300, 1163, 0), (690, 905, 0), (660, y2, math.pi), (556, 962, 1.82)):
        s += f'<path d="M{x - 20 * math.cos(g - .5):.1f},{y - 20 * math.sin(g - .5):.1f} L{x},{y} L{x - 20 * math.cos(g + .5):.1f},{y - 20 * math.sin(g + .5):.1f}" {LIJN} stroke-width="4"/>'
    for x, y, t, a in ((990, 470, 'hersenen', 'start'), (860, 1300, 'ruggenmerg', 'start'), (100, 1105, 'receptor', 'middle'),
                       (420, 1295, 'gevoelszenuw', 'middle'), (640, 815, 'bewegingszenuw', 'end'), (380, 960, 'effector (spier)', 'middle')):
        s += f'<text x="{x}" y="{y}" fill="#fff" font-size="27" text-anchor="{a}" opacity=".92">{t}</text>'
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
{TEKEN[motief]()}
<text x="110" y="1600" fill="#fff" font-size="40" font-weight="600">Cursus voor het hele schooljaar</text>
<text x="110" y="1656" fill="#fff" font-size="30" opacity=".8">Leerplek wetenschappen · Maria Assumpta Lyceum</text>
</svg>'''


if __name__ == '__main__':
    os.makedirs(UIT, exist_ok=True)
    for i in INFO:
        open(f'{UIT}voorblad_{i}.svg', 'w', encoding='utf-8').write(svg(i))
    print('voorbladen:', len(INFO))
