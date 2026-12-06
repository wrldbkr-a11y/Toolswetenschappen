"""Samenvattende tekening: het vatenstelsel van een plant, van wortel tot blad (eigen tekening).
Houtvaten rood, zeefvaten blauw: twee doorlopende lijnen, zodat je ziet dat alles verbonden is.
Rechts drie vergrotingen: blad (nerf), stengel (vaatbundels in een kring), wortel (vaten in het midden).
Schrijft img/bio-vatenstelsel.svg (alles in één bestand, ook de vergrotingen)."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
ROOD, BLAUW, LIJN, DONKER = '#c62828', '#2563eb', '#4f6b26', '#1D2A36'
W, H = 1000, 1000
X = 250           # midden van de stengel
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Atkinson Hyperlegible,Arial,sans-serif">']

def binnen(pad):  # inhoud van een svg-bestand, zonder de buitenste tag
    s = (R / pad).read_text(encoding='utf-8')
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    return vb, re.sub(r'^<svg[^>]*>|</svg>\s*$', '', s.strip())

# grond
o.append(f'<path d="M0,700 C200,690 600,712 {W},700 V{H} H0Z" fill="#efe2cc"/>')
o.append(f'<path d="M0,700 C200,690 600,712 {W},700" fill="none" stroke="#b79c72" stroke-width="2"/>')

# wortels: taps toelopend, de hoofdwortel sluit aan op de stengel
import math
def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0], u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1])
def taps(c, w0, w1, n=30):
    pts = [bez(*c, i/n) for i in range(n+1)]; L, Rr = [], []
    for i, (x, y) in enumerate(pts):
        x2, y2 = pts[min(i+1, n)]; x1, y1 = pts[max(i-1, 0)]
        dx, dy = x2-x1, y2-y1; l = math.hypot(dx, dy) or 1; nx, ny = -dy/l, dx/l
        w = (w0 + (w1-w0)*(i/n)**0.8)/2
        L.append((x + nx*w, y + ny*w)); Rr.append((x - nx*w, y - ny*w))
    pp = L + Rr[::-1]
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pp) + 'Z', pts
WORTELS = [  # (bezier, breedte begin, breedte einde)
    (((X, 700), (X+2, 780), (X-6, 880), (X-2, 975)), 58, 6),
    (((X-8, 745), (X-50, 770), (X-95, 815), (X-140, 890)), 16, 4),
    (((X+8, 770), (X+55, 795), (X+100, 840), (X+132, 912)), 15, 4),
    (((X-5, 850), (X-35, 875), (X-60, 910), (X-78, 960)), 11, 3),
    (((X+4, 830), (X+30, 860), (X+45, 895), (X+52, 945)), 11, 3),
    (((X-70, 790), (X-85, 815), (X-90, 840), (X-88, 870)), 7, 2),
    (((X+70, 810), (X+95, 822), (X+110, 835), (X+128, 848)), 7, 2)]
wortel_pts = []
for c, w0, w1 in WORTELS:
    d, pts = taps(c, w0, w1); wortel_pts.append((pts, w0))
    o.append(f'<path d="{d}" fill="#dcc690" stroke="#7d6533" stroke-width="2" stroke-linejoin="round"/>')
# fijne wortelhaartjes
for pts, w0 in wortel_pts:
    for i in range(8, len(pts)-2, 5):
        (x, y), (x2, y2) = pts[i], pts[i+1]; l = math.hypot(x2-x, y2-y) or 1; nx, ny = -(y2-y)/l, (x2-x)/l
        for z in (-1, 1): o.append(f'<path d="M{x:.1f},{y:.1f} l{nx*z*9:.1f},{ny*z*9 + 3:.1f}" stroke="#8d7644" stroke-width="1"/>')
# stengel
o.append(f'<path d="M{X-30},702 C{X-29},500 {X-26},300 {X-20},95 Q{X},70 {X+20},95 C{X+26},300 {X+29},500 {X+30},702" fill="#a8d17a" stroke="{LIJN}" stroke-width="2.5"/>')

# bladeren: (aanhechting y, kant, lengte, hoek)
bladeren = [(300, -1, 230, -16), (450, 1, 240, -12), (170, 1, 190, -26), (120, -1, 150, -32)]
def blad(y, k, L, hoek):
    import math
    a = math.radians(hoek); bx, by = X + k*24, y
    ex, ey = bx + k*L*math.cos(a), by + L*math.sin(a)
    mx, my = (bx+ex)/2, (by+ey)/2; nx, ny = -math.sin(a)*k, math.cos(a)
    b = L*0.26
    vorm = (f'M{bx:.0f},{by:.0f} Q{mx - nx*b*1.5:.0f},{my - ny*b*1.5:.0f} {ex:.0f},{ey:.0f} '
            f'Q{mx + nx*b*1.3:.0f},{my + ny*b*1.3:.0f} {bx:.0f},{by:.0f}Z')
    return vorm, (bx, by, ex, ey, nx, ny, a)
geo = []
for y, k, L, hoek in bladeren:
    vorm, g = blad(y, k, L, hoek); geo.append((y, k, L, g, vorm))
    o.append(f'<path d="{vorm}" fill="#5fb04a" stroke="{LIJN}" stroke-width="2.5"/>')

# vaten: per kant van de stengel een zeefvat (buiten, blauw) en een houtvat (binnen, rood).
# In het blad ligt het houtvat boven en het zeefvat onder. Dikke, aparte lijnen.
VW = 5
for i, (y, k, L, (bx, by, ex, ey, nx, ny, a), vorm) in enumerate(geo):
    o.append(f'<clipPath id="bl{i}"><path d="{vorm}"/></clipPath>')
    tip = (bx + (ex-bx)*0.9, by + (ey-by)*0.9)
    for kleur, xs, off in [(BLAUW, X + k*16, 5.5), (ROOD, X + k*7, -5.5)]:
        px, py = nx*off, ny*off
        d = (f'M{xs:.1f},700 L{xs:.1f},{y+40} C{xs:.1f},{y+14} {bx - k*6 + px:.1f},{by + py:.1f} {bx + px:.1f},{by + py:.1f} '
             f'L{tip[0] + px:.1f},{tip[1] + py:.1f}')
        o.append(f'<path d="{d}" fill="none" stroke="{kleur}" stroke-width="{VW}" stroke-linecap="round" stroke-linejoin="round"/>')
    # zijnerven: rood en blauw apart naast elkaar
    for t in (0.32, 0.52, 0.72):
        cx, cy = bx + (ex-bx)*t, by + (ey-by)*t
        for zij in (-1, 1):
            vx = cx + (ex-bx)*0.12 + nx*zij*L*0.14; vy = cy + (ey-by)*0.12 + ny*zij*L*0.14
            for kleur, off in [(ROOD, -3.2), (BLAUW, 3.2)]:
                o.append(f'<path clip-path="url(#bl{i})" d="M{cx + nx*off:.1f},{cy + ny*off:.1f} L{vx + nx*off:.1f},{vy + ny*off:.1f}" stroke="{kleur}" stroke-width="2.6" stroke-linecap="round"/>')
# vaten in de wortels
for pts, w0 in wortel_pts:
    sp = max(2.4, min(6, w0/5))
    for sgn, kleur in [(-1, ROOD), (1, BLAUW)]:
        q = []
        for i, (x, y) in enumerate(pts[:-2]):
            x2, y2 = pts[i+1]; l = math.hypot(x2-x, y2-y) or 1; nx, ny = -(y2-y)/l, (x2-x)/l
            q.append(f'{x + nx*sp*sgn:.1f},{y + ny*sp*sgn:.1f}')
        o.append(f'<path d="M{" L".join(q)}" fill="none" stroke="{kleur}" stroke-width="{max(2, min(4.5, w0/5)):.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
PLANT = list(o)   # alleen de plant, voor de figuur 'transport' in deel 6
# vergrotingen
def pijl(x1, y1, x2, y2):
    o.append(f'<path d="M{x1},{y1} Q{(x1+x2)/2},{min(y1,y2)-40} {x2},{y2}" fill="none" stroke="#7bbf5a" stroke-width="9" stroke-linecap="round" opacity=".85"/>')
    import math
    a = math.atan2(y2 - (min(y1,y2)-40), x2 - (x1+x2)/2)
    p = [(x2 + 14*math.cos(a), y2 + 14*math.sin(a)), (x2 + 18*math.cos(a+2.4), y2 + 18*math.sin(a+2.4)), (x2 + 18*math.cos(a-2.4), y2 + 18*math.sin(a-2.4))]
    o.append('<path d="M' + ' L'.join(f'{u:.0f},{v:.0f}' for u, v in p) + 'Z" fill="#7bbf5a"/>')
def tekst(x, y, t, anch='start', kleur=DONKER, fs=24):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anch}" font-size="{fs}" font-weight="700" fill="{kleur}" stroke="#fff" stroke-width="5" paint-order="stroke">{t}</text>')
def wijs(x1, y1, x2, y2):
    o.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{DONKER}" stroke-width="1.8"/><circle cx="{x1}" cy="{y1}" r="4" fill="{DONKER}"/>')

# 1 blad: stuk van de bladdoorsnede rond de nerf
vb, inh = binnen('img/bio-blad-doorsnede.svg')
o.append('<clipPath id="kblad"><rect x="560" y="70" width="330" height="190" rx="14"/></clipPath>')
o.append(f'<g clip-path="url(#kblad)"><svg x="560" y="70" width="330" height="190" viewBox="215 150 330 190" preserveAspectRatio="xMidYMid slice">{inh}</svg></g>')
o.append(f'<rect x="560" y="70" width="330" height="190" rx="14" fill="none" stroke="{LIJN}" stroke-width="3"/>')
(_, _, _, (bx, by, ex, ey, nx, ny, _a), _v) = geo[2]
cx, cy = bx + (ex-bx)*0.55, by + (ey-by)*0.55
o.append(f'<path d="M{cx - nx*34:.1f},{cy - ny*34:.1f} L{cx + nx*34:.1f},{cy + ny*34:.1f}" stroke="{DONKER}" stroke-width="2.5" stroke-dasharray="6 4"/>')
pijl(round(cx + 10), round(cy - 30), 548, 110)
tekst(560, 56, 'blad: doorsnede van een nerf', fs=22)
wijs(715, 186, 548, 180); tekst(544, 187, 'houtvaten', 'end', kleur=ROOD, fs=20)
wijs(727, 246, 548, 246); tekst(544, 253, 'zeefvaten', 'end', kleur=BLAUW, fs=20)
wijs(817, 225, 902, 225); tekst(906, 232, 'nerf', fs=20)

# 2 stengel: schema met vaatbundels in een kring (houtvaten binnen, zeefvaten buiten)
SX, SY, SR = 700, 470, 118
o.append(f'<circle cx="{SX}" cy="{SY}" r="{SR}" fill="#dcedc4" stroke="{LIJN}" stroke-width="3"/>')
o.append(f'<circle cx="{SX}" cy="{SY}" r="{SR-10}" fill="#f2f6e6" stroke="{LIJN}" stroke-width="1" opacity=".8"/>')
for i in range(8):
    a = math.radians(i*45 - 90); cx, cy = SX + 78*math.cos(a), SY + 78*math.sin(a); rot = i*45
    o.append(f'<g transform="rotate({rot} {cx:.1f} {cy:.1f})"><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="16" ry="23" fill="#fff" stroke="{LIJN}" stroke-width="2"/>'
             f'<path d="M{cx-15:.1f},{cy:.1f} A15,22 0 0 1 {cx+15:.1f},{cy:.1f}Z" fill="#7fa9ee" stroke="#1e4fa8" stroke-width="1.5"/>'
             f'<path d="M{cx-15:.1f},{cy:.1f} A15,22 0 0 0 {cx+15:.1f},{cy:.1f}Z" fill="#e57373" stroke="#9b1c1c" stroke-width="1.5"/></g>')
o.append(f'<path d="M{X-30},600 H{X+30}" stroke="{DONKER}" stroke-width="2.5" stroke-dasharray="6 4"/>')
pijl(X + 36, 600, 572, 480)
# labels stengel (bundel bovenaan: zeefvaten buiten = boven, houtvaten binnen = onder)
bx, by = SX, SY - 78
wijs(bx + 16, by - 4, 838, 330); tekst(842, 336, 'vaatbundel', fs=20)
wijs(bx, by - 12, 838, 300); tekst(842, 306, 'zeefvaten', kleur=BLAUW, fs=20)
wijs(bx, by + 12, 838, 362); tekst(842, 368, 'houtvaten', kleur=ROOD, fs=20)
tekst(SX, SY + SR + 34, 'stengel', 'middle', fs=22)
# 3 wortel: houtvaten als ster in het midden, zeefvaten ertussen
WX, WY, WR = 700, 800, 105
o.append(f'<circle cx="{WX}" cy="{WY}" r="{WR}" fill="#dcedc4" stroke="{LIJN}" stroke-width="3"/>')
o.append(f'<circle cx="{WX}" cy="{WY}" r="42" fill="#fff" stroke="{LIJN}" stroke-width="2"/>')
ster = ' '.join(f'{WX + (34 if k % 2 == 0 else 11)*math.cos(math.radians(k*45 - 90)):.1f},{WY + (34 if k % 2 == 0 else 11)*math.sin(math.radians(k*45 - 90)):.1f}' for k in range(8))
o.append(f'<polygon points="{ster}" fill="#e57373" stroke="#9b1c1c" stroke-width="1.8" stroke-linejoin="round"/>')
for k in range(4):
    a = math.radians(k*90 - 45)
    o.append(f'<circle cx="{WX + 25*math.cos(a):.1f}" cy="{WY + 25*math.sin(a):.1f}" r="9" fill="#7fa9ee" stroke="#1e4fa8" stroke-width="1.5"/>')
o.append(f'<path d="M{X-26},790 H{X+26}" stroke="{DONKER}" stroke-width="2.5" stroke-dasharray="6 4"/>')
pijl(X + 32, 790, 584, 800)
wijs(WX, WY - 30, 838, 730); tekst(842, 736, 'houtvaten', kleur=ROOD, fs=20)
wijs(WX + 18, WY + 18, 838, 860); tekst(842, 866, 'zeefvaten', kleur=BLAUW, fs=20)
wijs(WX - 40, WY + 8, 560, 900); tekst(556, 930, 'vaatbundel', 'end', fs=20)
tekst(WX, WY + WR + 34, 'wortel', 'middle', fs=22)

# legende
o.append(f'<rect x="20" y="420" width="200" height="78" rx="10" fill="#fff" stroke="#c9d3dc"/>')
o.append(f'<path d="M36,446 H80" stroke="{ROOD}" stroke-width="7" stroke-linecap="round"/><text x="90" y="454" font-size="22" font-weight="700" fill="{ROOD}">houtvaten</text>')
o.append(f'<path d="M36,478 H80" stroke="{BLAUW}" stroke-width="7" stroke-linecap="round"/><text x="90" y="486" font-size="22" font-weight="700" fill="{BLAUW}">zeefvaten</text>')
o.append('</svg>')
(R / 'img/bio-vatenstelsel.svg').write_text(''.join(o), encoding='utf-8')
# figuur transport: alleen de plant, met pijlen in de vaten
p = PLANT[:]
p[0] = p[0].replace(f'viewBox="0 0 {W} {H}"', 'viewBox="0 30 600 960"')
def chevron(x, y, op, kleur):
    d = -1 if op else 1
    p.append(f'<path d="M{x-9},{y-d*7} L{x},{y+d*5} L{x+9},{y-d*7}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M{x-9},{y-d*7} L{x},{y+d*5} L{x+9},{y-d*7}" fill="none" stroke="{kleur}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
for yy in (640, 540, 380, 230):
    chevron(X - 7, yy, True, ROOD); chevron(X + 7, yy - 40, True, ROOD)
    chevron(X - 16, yy - 20, False, BLAUW); chevron(X + 16, yy - 60, False, BLAUW)
# waterdamp uit het blad rechts
bx, by = 440, 520
for k in range(3):
    p.append(f'<path d="M{bx - 40 + k*16},{by - 30} q8,10 0,20 q-8,10 0,20" fill="none" stroke="#5b8fc9" stroke-width="2.5" stroke-linecap="round"/>')
p.append(f'<text x="452" y="{by - 8}" font-size="22" font-weight="700" fill="#2f6db3">waterdamp</text>')
p.append(f'<text x="452" y="{by + 14}" font-size="18" fill="#2f6db3">(huidmondjes)</text>')
p.append(f'<rect x="300" y="580" width="290" height="96" rx="10" fill="#fff" stroke="#c9d3dc"/>')
p.append(f'<path d="M316,608 H350" stroke="{ROOD}" stroke-width="7" stroke-linecap="round"/><text x="360" y="603" font-size="19" font-weight="700" fill="{ROOD}">houtvaten</text><text x="360" y="623" font-size="16" fill="{DONKER}">water omhoog ↑</text>')
p.append(f'<path d="M316,650 H350" stroke="{BLAUW}" stroke-width="7" stroke-linecap="round"/><text x="360" y="645" font-size="19" font-weight="700" fill="{BLAUW}">zeefvaten</text><text x="360" y="665" font-size="16" fill="{DONKER}">assimilaten vooral omlaag ↓</text>')
p.append('</svg>')
(R / 'img/bio-transport.svg').write_text(''.join(p), encoding='utf-8')
print('vatenstelsel klaar')
