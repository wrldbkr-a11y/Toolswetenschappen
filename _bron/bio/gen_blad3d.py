"""Eigen 3D-blok van een blad met vaatbundels (geïnspireerd op schoolplaten, zelf getekend).
Kleurafspraak: houtvaten rood, zeefvaten blauw, bundelschede geel.
Schrijft img/bio-blad-3d.svg en _bron/bio/blad3d.json (punten voor nummers/labels)."""
import math, random, json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
random.seed(11)
W, H = 520, 326            # voorvlak
F0 = (60, 150)             # linksboven voorvlak
D = (190, -120)            # diepte
LIJN = '#4f6b26'
o = []
def glad(pts):
    n = len(pts); d = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    for i in range(n):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % n], pts[(i+2) % n]
        c1 = (p1[0] + (p2[0]-p0[0])/6, p1[1] + (p2[1]-p0[1])/6); c2 = (p2[0] - (p3[0]-p1[0])/6, p2[1] - (p3[1]-p1[1])/6)
        d += f' C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return d + 'Z'
def rr(x0, y0, x1, y1, r, wob=1.0):
    pts = []
    for (cx, cy, a0) in [(x1-r, y0+r, -90), (x1-r, y1-r, 0), (x0+r, y1-r, 90), (x0+r, y0+r, 180)]:
        for k in range(3):
            a = math.radians(a0 + k*45); pts.append((cx + r*math.cos(a) + random.uniform(-wob, wob), cy + r*math.sin(a) + random.uniform(-wob, wob)))
    return glad(pts)
def blob(cx, cy, rx, ry, n=9, wob=.12):
    return glad([(cx + rx*(1+random.uniform(-wob, wob))*math.cos(2*math.pi*k/n), cy + ry*(1+random.uniform(-wob, wob))*math.sin(2*math.pi*k/n)) for k in range(n)])
def P(x, y, t=0):   # voorvlak-coördinaat (x,y) op diepte t (0..1)
    return (F0[0] + x + D[0]*t, F0[1] + y + D[1]*t)
def pad(pts): return 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + 'Z'
def korrels(x0, y0, x1, y1, n, kl='#5e9a2e'):
    s = ''
    for _ in range(n):
        x = random.uniform(x0, x1); y = random.uniform(y0, y1)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.6" ry="2.4" transform="rotate({random.randint(0,180)} {x:.1f} {y:.1f})" fill="{kl}"/>'
    return s
E1, PAL, SPO, E2 = (0, 28), (28, 138), (138, 298), (298, 326)
BY = 216

# ---------- rechterzijvlak (donkerder) ----------
def zij(y0, y1, kleur):
    o.append(f'<path d="{pad([P(W,y0), P(W,y0,1), P(W,y1,1), P(W,y1)])}" fill="{kleur}" stroke="{LIJN}" stroke-width="1.5"/>')
zij(*E1, '#d6e2bf'); zij(*PAL, '#a9c97c'); zij(*SPO, '#f1f4e6'); zij(*E2, '#d6e2bf')
for k in range(1, 9):   # palissadecellen op het zijvlak
    t = k/9; a, b = P(W, PAL[0]+2, t), P(W, PAL[1]-2, t)
    o.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{LIJN}" stroke-width="1.3" opacity=".8"/>')
for k in range(1, 7):
    t = k/7
    for (y0, y1) in (E1, E2):
        a, b = P(W, y0+2, t), P(W, y1-2, t); o.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{LIJN}" stroke-width="1.2" opacity=".7"/>')
for _ in range(14):   # losse cellen op het zijvlak
    t = random.uniform(.08, .92); y = random.choice([random.uniform(SPO[0]+14, BY-60), random.uniform(BY+60, SPO[1]-14)]); c = P(W, y, t)
    o.append(f'<path d="{blob(c[0], c[1], 11, 12)}" transform="matrix(1,{D[1]/D[0]:.3f},0,1,0,{-c[0]*D[1]/D[0]:.2f})" fill="#e2efc4" stroke="{LIJN}" stroke-width="1.3"/>')
# vaatbundel B komt uit het zijvlak (lengtebundel)

c = P(W, BY, .0)
# ---------- bovenvlak: dekweefselcellen ----------
o.append(f'<path d="{pad([P(0,0), P(W,0), P(W,0,1), P(0,0,1)])}" fill="#e6efd2" stroke="{LIJN}" stroke-width="2"/>')
NU, NV = 10, 6
roost = [[(u/NU + (random.uniform(-.025, .025) if 0 < u < NU else 0), v/NV + (random.uniform(-.04, .04) if 0 < v < NV else 0)) for v in range(NV+1)] for u in range(NU+1)]
for u in range(NU):
    for v in range(NV):
        q = [roost[u][v], roost[u+1][v], roost[u+1][v+1], roost[u][v+1]]
        mx = sum(a for a, _ in q)/4; my = sum(b for _, b in q)/4
        q = [(mx + (a-mx)*.9, my + (b-my)*.9) for a, b in q]
        pts = [P(a*W, 0, b) for a, b in q]
        o.append(f'<path d="{glad(pts)}" fill="#eef5dc" stroke="{LIJN}" stroke-width="1.3"/>')
o.append(f'<path d="M{P(0,0)[0]},{P(0,0)[1]} L{P(W,0)[0]},{P(W,0)[1]} L{P(W,0,1)[0]},{P(W,0,1)[1]}" fill="none" stroke="#8fb9cf" stroke-width="4"/>')  # waslaagje

# ---------- voorvlak ----------
x0, y0 = F0
o.append(f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="#fdfdf8" stroke="{LIJN}" stroke-width="2"/>')
o.append(f'<rect x="{x0}" y="{y0-3}" width="{W}" height="4" fill="#cfe3ef" stroke="#8fb9cf" stroke-width=".8"/>')
x = 0
while x < W:   # dekweefsel boven
    w = min(random.uniform(40, 52), W - x)
    if w < 12: break
    o.append(f'<path d="{rr(x0+x+1.2, y0+E1[0]+2, x0+x+w-1.2, y0+E1[1]-1, 7)}" fill="#eef3df" stroke="{LIJN}" stroke-width="1.8"/>'); x += w
x = 0
while x < W:   # palissade
    w = min(random.uniform(28, 34), W - x)
    if w < 12: break
    o.append(f'<path d="{rr(x0+x+1.2, y0+PAL[0]+2, x0+x+w-1.2, y0+PAL[1]-2, 10)}" fill="#cfe6a6" stroke="{LIJN}" stroke-width="1.8"/>')
    o.append(f'<path d="{rr(x0+x+7, y0+PAL[0]+12, x0+x+w-7, y0+PAL[1]-12, 6, .6)}" fill="#eef6e0" opacity=".9"/>')
    o.append(korrels(x0+x+4, y0+PAL[0]+8, x0+x+w-4, y0+PAL[1]-8, 6)); x += w
# vaatbundel A (dwarsdoorsnede) en B (lengte)
AX, AY, AR = 120, 218, 46
BX0 = 250
vrij = lambda cx, cy, r: math.hypot(cx-AX, cy-AY) > AR + r + 4 and not (cx > W - 44 - r and abs(cy - BY) < 42 + r)
cel = []
for _ in range(5000):   # losse cellen
    if len(cel) > 40: break
    cx, cy = random.uniform(14, W-14), random.uniform(SPO[0]+18, SPO[1]-16)
    rx, ry = random.uniform(16, 22), random.uniform(13, 18)
    if not vrij(cx, cy, rx): continue
    if any(math.hypot(cx-a, cy-b) < (rx+ra)*.95 for a, b, ra in cel): continue
    cel.append((cx, cy, rx))
    o.append(f'<path d="{blob(x0+cx, y0+cy, rx, ry)}" fill="#e2efc4" stroke="{LIJN}" stroke-width="1.8"/>')
    o.append(korrels(x0+cx-rx*.5, y0+cy-ry*.4, x0+cx+rx*.5, y0+cy+ry*.4, 3))
# bundel A
ax, ay = x0+AX, y0+AY
o.append(f'<circle cx="{ax}" cy="{ay}" r="{AR-6}" fill="#f7f1dc"/>')
for k in range(12):
    a = 2*math.pi*k/12
    o.append(f'<path d="{blob(ax + (AR-4)*math.cos(a), ay + (AR-4)*math.sin(a), 11, 10, 8, .06)}" fill="#f2d36b" stroke="#a8861c" stroke-width="1.6"/>')
for (dx, dy, r) in [(-16, -14, 7.5), (0, -18, 8.5), (16, -14, 7.5), (-8, -4, 6), (8, -4, 6), (-22, -2, 5), (22, -2, 5)]:
    o.append(f'<circle cx="{ax+dx}" cy="{ay+dy}" r="{r+2}" fill="#c62828"/><circle cx="{ax+dx}" cy="{ay+dy}" r="{r-1.2}" fill="#fdfaf5"/>')
for rij, (dy, n) in enumerate([(9, 5), (18, 4), (26, 3)]):
    for k in range(n):
        o.append(f'<circle cx="{ax - (n-1)*5.5 + k*11:.1f}" cy="{ay+dy}" r="5" fill="#a9c8f2" stroke="#2f6db3" stroke-width="1.3"/>')
# bundel B: halve dwarsdoorsnede op het voorvlak, tegen de rechterrand
bx, by = x0 + W, y0 + BY
o.append(f'<path d="M{bx},{by-40} A40,40 0 0 0 {bx},{by+40}Z" fill="#f2d36b" stroke="#a8861c" stroke-width="1.6"/>')
o.append(f'<path d="M{bx},{by-29} A29,29 0 0 0 {bx},{by+29}Z" fill="#f7f1dc" stroke="#a8861c" stroke-width="1"/>')
for k in range(1, 8):
    a = math.radians(90 + k*22.5)
    o.append(f'<path d="M{bx + 29*math.cos(a):.1f},{by - 29*math.sin(a):.1f} L{bx + 40*math.cos(a):.1f},{by - 40*math.sin(a):.1f}" stroke="#a8861c" stroke-width="1.2"/>')
for (dx, dy, r) in [(-8, -18, 6), (-20, -12, 5.5), (-9, -5, 5), (-22, -1, 4)]:
    o.append(f'<circle cx="{bx+dx}" cy="{by+dy}" r="{r+1.8}" fill="#c62828"/><circle cx="{bx+dx}" cy="{by+dy}" r="{r-1}" fill="#fdfaf5"/>')
for (dx, dy) in [(-7, 9), (-17, 10), (-9, 19), (-20, 18)]:
    o.append(f'<circle cx="{bx+dx}" cy="{by+dy}" r="4" fill="#a9c8f2" stroke="#2f6db3" stroke-width="1.2"/>')
# dekweefsel onder + huidmondje
SX = 400
x = 0
while x < W:
    w = min(random.uniform(40, 52), W - x)
    if w < 12: break
    if x < SX + 30 and x + w > SX - 30: x = SX + 30; continue
    x1 = min(x + w, SX - 30) if x < SX else x + w
    o.append(f'<path d="{rr(x0+x+1.2, y0+E2[0]+1, x0+x1-1.2, y0+E2[1]-2, 7)}" fill="#eef3df" stroke="{LIJN}" stroke-width="1.8"/>'); x = x1
for s in (-1, 1):
    cx = x0 + SX + s*13
    o.append(f'<path d="{blob(cx, y0+310, 13, 17, 10, .05)}" fill="#b9dc8a" stroke="{LIJN}" stroke-width="2.2"/>')
    o.append(korrels(cx-4, y0+304, cx+4, y0+320, 2))
o.append(f'<ellipse cx="{x0+SX}" cy="{y0+311}" rx="3.5" ry="12" fill="#6b5a3a"/>')
o.append(f'<rect x="{x0}" y="{y0+H-1}" width="{W}" height="3" fill="#cfe3ef" stroke="#8fb9cf" stroke-width=".8"/>')
# bundel B op het zijvlak: lengtedoorsnede, loopt in de diepte (evenwijdig met bundel A)
def Q(t, yy): return P(W, BY + yy, t)
def strook(ya, yb, t0=0, t1=1): return pad([Q(t0, ya), Q(t1, ya), Q(t1, yb), Q(t0, yb)])
o.append(f'<path d="{strook(-40, 40)}" fill="#f2d36b" stroke="#a8861c" stroke-width="1.6"/>')
for k in range(1, 12):
    t = k/12
    for (ya, yb) in ((-40, -30), (30, 40)):
        p1, p2 = Q(t, ya), Q(t, yb); o.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}" stroke="#a8861c" stroke-width="1.1"/>')
for yy in (-23, -13, -4):   # houtvaten met ringen
    o.append(f'<path d="{strook(yy-4, yy+4)}" fill="#fdfaf5" stroke="#c62828" stroke-width="2.2"/>')
    for k in range(1, 30):
        p1, p2 = Q(k/30, yy-4), Q(k/30, yy+4); o.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}" stroke="#c62828" stroke-width="1.3"/>')
for yy in (8, 16, 24):   # zeefvaten met zeefplaten
    o.append(f'<path d="{strook(yy-3.5, yy+3.5)}" fill="#a9c8f2" stroke="#2f6db3" stroke-width="1.3"/>')
    for k in range(1, 10):
        p1, p2 = Q(k/10, yy-3.5), Q(k/10, yy+3.5); o.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}" stroke="#2f6db3" stroke-width="1.5" stroke-dasharray="1.5 1.2"/>')
# randen
o.append(f'<path d="{pad([P(0,0), P(W,0), P(W,H), P(0,H)])}" fill="none" stroke="{LIJN}" stroke-width="2.2"/>')
o.append(f'<path d="{pad([P(W,0), P(W,0,1), P(W,H,1), P(W,H)])}" fill="none" stroke="{LIJN}" stroke-width="2.2"/>')

VB = (0, 0, 830, 500)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, VB))}">' + ''.join(o) + '</svg>'
(R / 'img/bio-blad-3d.svg').write_text(svg, encoding='utf-8')
c0 = cel[0]
ir = None
for _ in range(4000):
    cx, cy = random.uniform(20, W-20), random.uniform(SPO[0]+14, SPO[1]-10)
    if vrij(cx, cy, 6) and all(math.hypot(cx-a, cy-b) > ra + 8 for a, b, ra in cel): ir = (round(x0+cx), round(y0+cy)); break
pt = {'waslaagje': P(W*.5, -2), 'dekweefsel': (x0+30, y0+14), 'vulweefsel (dicht)': (x0+70, y0+80),
      'vulweefsel (los)': (round(x0+c0[0]), round(y0+c0[1])), 'intercellulaire ruimte': ir,
      'vaatbundel (nerf)': (ax+AR-4, ay), 'houtvaten': Q(.55, -13), 'zeefvaten': Q(.55, 16),
      'sluitcellen': (x0+SX+13, y0+312), 'huidmondje': (x0+SX, y0+318)}
pt = {k: [round(v[0]), round(v[1])] for k, v in pt.items()}
(R / '_bron/bio/blad3d.json').write_text(json.dumps({'vb': VB, 'punten': pt}), encoding='utf-8')
print('blad3d klaar', pt)
