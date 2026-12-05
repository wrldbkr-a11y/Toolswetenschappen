"""Dwarsdoorsnede van een blad met een nerf (eigen tekening, zelfde stijl als bio-stengel.svg).
Cellen sluiten op elkaar aan. Kleurafspraak: houtvaten rood, zeefvaten blauw.
Schrijft img/bio-blad-doorsnede.svg en _bron/bio/blad2d.json (punten voor de labels)."""
import math, random, json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
random.seed(7)
W, H = 900, 470
LIJN = '#5b7a2e'
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">']

def glad(pts):
    """gesloten vloeiende kromme door de punten (Catmull-Rom → Bézier)"""
    n = len(pts); d = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    for i in range(n):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % n], pts[(i+2) % n]
        c1 = (p1[0] + (p2[0]-p0[0])/6, p1[1] + (p2[1]-p0[1])/6)
        c2 = (p2[0] - (p3[0]-p1[0])/6, p2[1] - (p3[1]-p1[1])/6)
        d += f' C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return d + 'Z'

def rondrect(x0, y0, x1, y1, r, wob=1.2):
    pts = []
    for (cx, cy, a0) in [(x1-r, y0+r, -90), (x1-r, y1-r, 0), (x0+r, y1-r, 90), (x0+r, y0+r, 180)]:
        for k in range(3):
            a = math.radians(a0 + k*45)
            pts.append((cx + r*math.cos(a) + random.uniform(-wob, wob), cy + r*math.sin(a) + random.uniform(-wob, wob)))
    return glad(pts)

def blob(cx, cy, rx, ry, n=9, wob=.12):
    pts = []
    for k in range(n):
        a = 2*math.pi*k/n; f = 1 + random.uniform(-wob, wob)
        pts.append((cx + rx*f*math.cos(a), cy + ry*f*math.sin(a)))
    return glad(pts)

def korrels(x0, y0, x1, y1, n):
    out = []
    for _ in range(n):
        x = random.uniform(x0, x1); y = random.uniform(y0, y1)
        out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="4.2" ry="2.8" transform="rotate({random.randint(0,180)} {x:.1f} {y:.1f})" fill="#5e9a2e"/>')
    return ''.join(out)

# achtergrond (intercellulaire ruimte) en waslaagje
svg.append(f'<rect x="0" y="22" width="{W}" height="{H-44}" fill="#fbfaf3"/>')
svg.append(f'<rect x="0" y="16" width="{W}" height="8" fill="#d8ecf7" stroke="#8fb9cf" stroke-width="1"/>')
svg.append(f'<rect x="0" y="{H-26}" width="{W}" height="3" fill="#d8ecf7" stroke="#8fb9cf" stroke-width=".8"/>')

# dekweefsel boven
x = -20
while x < W:
    w = random.uniform(52, 68)
    svg.append(f'<path d="{rondrect(x+1.5, 25, x+w-1.5, 64, 8)}" fill="#eef3df" stroke="{LIJN}" stroke-width="2"/>')
    x += w
# vulweefsel dicht (lange cellen tegen elkaar)
x = -10
while x < W:
    w = random.uniform(34, 42)
    svg.append(f'<path d="{rondrect(x+1.5, 67, x+w-1.5, 190, 12)}" fill="#cfe6a6" stroke="{LIJN}" stroke-width="2"/>')
    svg.append(korrels(x+8, 76, x+w-8, 182, 7))
    x += w

# nerf (vaatbundel) in het losse vulweefsel
NX, NY, NRX, NRY = 380, 300, 92, 74
schede = []
for k in range(18):
    a = 2*math.pi*k/18
    cx, cy = NX + NRX*math.cos(a), NY + NRY*math.sin(a)
    schede.append(f'<path d="{blob(cx, cy, 17, 15, 8, .08)}" fill="#efe7cf" stroke="{LIJN}" stroke-width="2"/>')
svg.append(f'<ellipse cx="{NX}" cy="{NY}" rx="{NRX-8}" ry="{NRY-8}" fill="#f4f1e4" stroke="{LIJN}" stroke-width="1.5"/>')
# houtvaten (boven, rood) en zeefvaten (onder, blauw)
hout = [(NX-40, NY-28, 13), (NX-10, NY-34, 15), (NX+24, NY-30, 14), (NX+50, NY-16, 10), (NX-58, NY-8, 9), (NX-22, NY-6, 11), (NX+10, NY-4, 12)]
for (x0, y0, r) in hout:
    svg.append(f'<circle cx="{x0}" cy="{y0}" r="{r+2.5}" fill="#c62828"/><circle cx="{x0}" cy="{y0}" r="{r-1.5}" fill="#fdfaf5"/>')
for rij, (yy, n, w0) in enumerate([(NY+18, 6, 15), (NY+33, 5, 15), (NY+46, 4, 14)]):
    for k in range(n):
        cx = NX - (n-1)*w0/2*1.25 + k*w0*1.25 + random.uniform(-1.5, 1.5)
        svg.append(f'<path d="{blob(cx, yy + random.uniform(-1, 1), 9.5, 7.5, 7, .08)}" fill="#a9c8f2" stroke="#2f6db3" stroke-width="1.6"/>')
svg.extend(schede)

# vulweefsel los: ronde cellen met ruimte ertussen, niet in de nerf
cellen = []
for _ in range(4000):
    if len(cellen) > 75: break
    cx, cy = random.uniform(10, W-10), random.uniform(214, 380)
    rx, ry = random.uniform(22, 32), random.uniform(17, 24)
    if ((cx-NX)/(NRX+30))**2 + ((cy-NY)/(NRY+28))**2 < 1: continue
    if any(math.hypot(cx-a, cy-b) < (rx+ra)*0.86 for a, b, ra in cellen): continue
    cellen.append((cx, cy, rx))
    svg.append(f'<path d="{blob(cx, cy, rx, ry)}" fill="#e2efc4" stroke="{LIJN}" stroke-width="2"/>')
    svg.append(korrels(cx-rx*.5, cy-ry*.45, cx+rx*.5, cy+ry*.45, 3))

# dekweefsel onder met een huidmondje
SX = 690
x = -20
while x < W:
    w = random.uniform(52, 68)
    if x < SX + 34 and x + w > SX - 34:
        x = SX + 34; continue
    x1 = min(x + w, SX - 34) if x < SX else x + w
    svg.append(f'<path d="{rondrect(x+1.5, H-64, x1-1.5, H-27, 8)}" fill="#eef3df" stroke="{LIJN}" stroke-width="2"/>')
    x = x1
for s in (-1, 1):
    cx = SX + s*17
    svg.append(f'<path d="{blob(cx, H-44, 15, 18, 10, .05)}" fill="#cfe6a6" stroke="{LIJN}" stroke-width="2.2"/>')
    svg.append(korrels(cx-6, H-54, cx+6, H-34, 3))
svg.append(f'<ellipse cx="{SX}" cy="{H-44}" rx="3" ry="11" fill="#fbfaf3"/>')
svg.append('</svg>')
(R / 'img/bio-blad-doorsnede.svg').write_text(''.join(svg), encoding='utf-8')

PUNTEN = {'waslaagje': (120, 20), 'dekweefsel': (160, 45), 'vulweefsel (dicht)': (95, 130),
          'vulweefsel (los)': (cellen[0][0], cellen[0][1]), 'intercellulaire ruimte': None,
          'nerf (vaatbundel)': (NX + NRX, NY + 10), 'houtvaten': (NX-10, NY-34), 'zeefvaten': (NX + 2, NY + 33),
          'huidmondje': (SX, H-44), 'sluitcellen': (SX + 17, H-50)}
# een plek in de intercellulaire ruimte zoeken
for _ in range(5000):
    cx, cy = random.uniform(40, W-40), random.uniform(225, 370)
    if ((cx-NX)/(NRX+30))**2 + ((cy-NY)/(NRY+28))**2 < 1: continue
    if all(math.hypot(cx-a, cy-b) > ra + 12 for a, b, ra in cellen):
        PUNTEN['intercellulaire ruimte'] = (round(cx), round(cy)); break
(R / '_bron/bio/blad2d.json').write_text(json.dumps({'w': W, 'h': H, 'punten': PUNTEN}), encoding='utf-8')
print('blad2d klaar', PUNTEN)
