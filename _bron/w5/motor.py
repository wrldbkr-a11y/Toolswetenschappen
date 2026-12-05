"""Gelijkstroommotor in vier stappen (zijaanzicht), met de rol van de commutator. In cursus-lorentzkracht.html. Idempotent."""
import math, re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
D = '#1D2A36'; ROOD = '#d64550'; BLAUW = '#2b6cb0'; DRAAD = '#c2410c'; FL = '#dc2626'; GROEN = '#059669'

def pijl(x1, y1, x2, y2, kl, w=2):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 9*math.cos(a) + 4.5*math.sin(a), y2 - 9*math.sin(a) - 4.5*math.cos(a)); p2 = (x2 - 9*math.cos(a) - 4.5*math.sin(a), y2 - 9*math.sin(a) + 4.5*math.cos(a))
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - 7*math.cos(a):.1f}" y2="{y2 - 7*math.sin(a):.1f}" stroke="{kl}" stroke-width="{w}"/>'
            f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}Z" fill="{kl}"/>')

def zijde(x, y, uit, naam):
    s = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#fff" stroke="{DRAAD}" stroke-width="2"/>'
    s += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{DRAAD}"/>' if uit else
          f'<path d="M{x-5.5:.1f},{y-5.5:.1f} L{x+5.5:.1f},{y+5.5:.1f} M{x+5.5:.1f},{y-5.5:.1f} L{x-5.5:.1f},{y+5.5:.1f}" stroke="{DRAAD}" stroke-width="1.8"/>')
    s += f'<text x="{x - 16:.1f}" y="{y - 12:.1f}" font-size="13" font-weight="700" fill="{D}" text-anchor="middle">{naam}</text>'
    return s

def paneel(ox, oy, theta, nr, regels):
    cx, cy, r = ox + 150, oy + 95, 62
    s = f'<rect x="{ox + 8}" y="{oy + 40}" width="30" height="110" fill="{ROOD}"/><text x="{ox + 23}" y="{oy + 101}" fill="#fff" font-size="15" font-weight="700" text-anchor="middle">N</text>'
    s += f'<rect x="{ox + 262}" y="{oy + 40}" width="30" height="110" fill="{BLAUW}"/><text x="{ox + 277}" y="{oy + 101}" fill="#fff" font-size="15" font-weight="700" text-anchor="middle">Z</text>'
    for yy in (cy - 40, cy + 40):
        s += f'<line x1="{ox + 44}" y1="{yy}" x2="{ox + 256}" y2="{yy}" stroke="#cbd5e1" stroke-width="1.2"/>' + pijl(ox + 60, yy, ox + 74, yy, '#94a3b8', 1.2)
    t = math.radians(theta)
    ax, ay = cx - r*math.cos(t), cy - r*math.sin(t)          # zijde A (draait in wijzerzin)
    bx, by = cx + r*math.cos(t), cy + r*math.sin(t)
    s += f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{DRAAD}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="3.5" fill="{D}"/>'
    a_uit = theta <= 90
    for x, y, uit in ((ax, ay, a_uit), (bx, by, not a_uit)):
        if abs(theta - 90) > 1:
            s += pijl(x, y, x, y - 42 if uit else y + 42, FL, 2)
        else:   # verticale stand: krachten op één lijn, door de as
            s += pijl(x, y, x, y - 30 if uit else y + 30, FL, 2)
    s += zijde(ax, ay, a_uit, 'A') + zijde(bx, by, not a_uit, 'B')
    if abs(theta - 90) > 1:   # draaizin
        s += f'<path d="M{cx - 30},{cy - 78} A40,40 0 0,1 {cx + 30},{cy - 78}" fill="none" stroke="{GROEN}" stroke-width="2"/>' + pijl(cx + 22, cy - 82, cx + 32, cy - 76, GROEN, 2)
    s += f'<circle cx="{ox + 16}" cy="{oy + 16}" r="12" fill="{D}"/><text x="{ox + 16}" y="{oy + 21}" fill="#fff" font-size="13" font-weight="700" text-anchor="middle">{nr}</text>'
    for i, t_ in enumerate(regels):
        s += f'<text x="{ox + 150}" y="{oy + 182 + i*17}" fill="{D}" font-size="12.5" text-anchor="middle">{t_}</text>'
    return s

W, H = 640, 470
svg = (f'<svg viewBox="0 0 {W} {H}" width="{W}" xmlns="http://www.w3.org/2000/svg" font-family="Atkinson Hyperlegible,sans-serif"><rect width="{W}" height="{H}" fill="#fff"/>'
       + paneel(10, 0, 0, 1, ['Horizontaal: de krachten liggen ver uit elkaar.', 'Groot koppel: de winding draait in wijzerzin.'])
       + paneel(330, 0, 90, 2, ['Verticaal: de krachten liggen op één lijn.', 'Geen koppel: ze draait door door haar traagheid.', 'Net nu keert de commutator de stroom om.'])
       + paneel(10, 240, 135, 3, ['Voorbij verticaal: de stroom is omgekeerd.', 'Het koppel draait de winding weer in wijzerzin.', '(Zonder commutator zou ze terugdraaien.)'])
       + paneel(330, 240, 180, 4, ['Na een halve slag: zoals in 1,', 'maar A en B zijn van plaats gewisseld.', 'De draaizin blijft dezelfde.'])
       + f'<line x1="320" y1="10" x2="320" y2="{H - 10}" stroke="#e2e8f0"/><line x1="10" y1="232" x2="{W - 10}" y2="232" stroke="#e2e8f0"/></svg>')
FIG = ('<figure class="figuur" id="fig-motor-stappen">' + svg +
       '<figcaption>De gelijkstroommotor in vier stappen (zijaanzicht). ⊙ = stroom naar je toe, ⊗ = stroom van je weg. Rood: de lorentzkrachten op de zijden A en B.</figcaption></figure>')

f = R / 'cursus-lorentzkracht.html'; s = f.read_text(encoding='utf-8')
s = re.sub(r'<figure class="figuur" id="fig-motor-stappen">.*?</figure>', '', s, flags=re.S)
a = s.index('Ken dit · De gelijkstroommotor'); k = s.index('</div>', s.index('</ul>', a)) + 6
s = s[:k] + FIG + s[k:]
f.write_text(s, encoding='utf-8'); print('motor klaar')
