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
    py = 1290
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


def reflex():  # 3ASO biologie: receptor → gevoelszenuwcel → ruggenmerg → bewegingszenuwcel → effector; hersenen erboven
    s = ''
    # hersenen (zijaanzicht, vloeiende omtrek met windingen)
    s += f'<path d="M430,640 C400,520 520,450 640,470 C760,450 860,520 840,620 C860,690 790,740 720,735 C690,770 630,770 600,745 C540,770 450,740 430,690 Z" fill="#fff" fill-opacity=".12" {LIJN.replace("fill=\"none\" ", "")} stroke-width="5"/>'
    for d in ('M500,560 q40,-30 80,0 t80,0', 'M520,640 q35,25 70,0 t70,0', 'M690,540 q30,30 60,0', 'M700,690 q35,-25 70,0'):
        s += f'<path d="{d}" {LIJN} stroke-width="3" opacity=".7"/>'
    # ruggenmerg (doorsnede: ovaal met vlindervormige grijze stof), verbonden met de hersenen
    rx, ry = 640, 1050
    s += f'<path d="M640,760 V{ry - 95}" {LIJN} stroke-width="7" opacity=".8"/>'
    s += f'<ellipse cx="{rx}" cy="{ry}" rx="110" ry="90" fill="#fff" fill-opacity=".12" {LIJN.replace("fill=\"none\" ", "")} stroke-width="5"/>'
    s += f'<path d="M{rx},{ry - 10} C{rx - 30},{ry - 70} {rx - 85},{ry - 55} {rx - 60},{ry - 15} C{rx - 85},{ry + 30} {rx - 40},{ry + 75} {rx},{ry + 15} C{rx + 40},{ry + 75} {rx + 85},{ry + 30} {rx + 60},{ry - 15} C{rx + 85},{ry - 55} {rx + 30},{ry - 70} {rx},{ry - 10} Z" fill="#fff" fill-opacity=".35" stroke="none"/>'
    # receptor in de huid van een vinger (links), gevoelszenuwcel naar het ruggenmerg
    s += f'<path d="M110,1330 C160,1290 250,1290 300,1310 C330,1325 330,1360 300,1372 C250,1390 160,1385 110,1350" {LIJN} stroke-width="5"/>'
    s += f'<circle cx="290" cy="1338" r="12" fill="#fff"/>'
    s += f'<path d="M290,1338 C380,1300 430,1180 520,1120 C560,1095 590,1080 {rx - 40},{ry - 35}" {LIJN} stroke-width="4"/>'
    s += f'<circle cx="455" cy="1185" r="13" fill="#fff"/>'
    # bewegingszenuwcel naar de spier (effector, rechts)
    s += f'<path d="M{rx + 40},{ry + 30} C700,1120 760,1200 830,1260 C870,1290 890,1300 910,1305" {LIJN} stroke-width="4"/>'
    s += f'<path d="M900,1305 C950,1250 1080,1250 1130,1305 C1080,1360 950,1360 900,1305 Z" fill="#fff" fill-opacity=".2" {LIJN.replace("fill=\"none\" ", "")} stroke-width="5"/>'
    for x in (960, 1010, 1060):
        s += f'<path d="M{x},1275 Q{x + 20},1305 {x},1335" {LIJN} stroke-width="2" opacity=".6"/>'
    # pijlkoppen: richting van de impuls
    for (x1, y1, x2, y2) in ((360, 1290, 380, 1270), (790, 1225, 810, 1242)):
        g = math.atan2(y2 - y1, x2 - x1)
        s += f'<path d="M{x2 - 22 * math.cos(g - .45):.1f},{y2 - 22 * math.sin(g - .45):.1f} L{x2},{y2} L{x2 - 22 * math.cos(g + .45):.1f},{y2 - 22 * math.sin(g + .45):.1f}" {LIJN} stroke-width="4"/>'
    for x, y, t, a in ((200, 1440, 'receptor', 'middle'), (640, 1195, 'ruggenmerg', 'middle'), (1015, 1400, 'effector', 'middle'), (880, 480, 'hersenen', 'start')):
        s += f'<text x="{x}" y="{y}" fill="#fff" font-size="30" text-anchor="{a}" opacity=".9">{t}</text>'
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
