"""Extra tekenoefeningen samenstellen (E1) en ontbinden (E2) van krachten, 3NW (aangebracht door S, werkbladen nov. 2026).
Op schaal: 1 cm ≙ 10 N (40 eenheden = 1 cm). Ze staan na oefening 15, voor wie extra wil oefenen; de nummering blijft.
Idempotent (markers <!--extra:E1-->). Draai na transfer.py en vóór bijsnijden.py.
"""
import math, pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
F = 'Atkinson Hyperlegible,sans-serif'
INK, BL, GN, RD, GR = '#1D2A36', '#2563eb', '#16a34a', '#dc2626', '#94a3b8'
K = 4.0   # eenheden per newton (1 cm ≙ 10 N)


def pijl(x1, y1, x2, y2, kl, w=2.0, streep=False):
    a = math.atan2(y2 - y1, x2 - x1); L = 11
    bx, by = x2 - L * math.cos(a), y2 - L * math.sin(a); px, py = 5 * math.sin(a), -5 * math.cos(a)
    d = ' stroke-dasharray="5 4"' if streep else ''
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{kl}" stroke-width="{w}"{d}/>'
            f'<path d="M{x2:.1f},{y2:.1f} L{bx+px:.1f},{by+py:.1f} L{bx-px:.1f},{by-py:.1f}Z" fill="{kl}"/>')


def lab(x, y, letter, sub, kl):
    t = f'<tspan font-size="10" dy="4">{sub}</tspan>' if sub else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{kl}" font-size="14" font-weight="700" text-anchor="middle" font-family="{F}">{letter}{t}</text>'
            f'<path d="M{x-5:.1f},{y-15:.1f} h9 m-3,-3 l3,3 l-3,3" stroke="{kl}" stroke-width="1.2" fill="none"/>')


def vec(N, hoek):
    return K * N * math.cos(math.radians(hoek)), -K * N * math.sin(math.radians(hoek))


def schaal(x, y):
    return (f'<g class="schaallijn"><rect x="{x-4}" y="{y-13}" width="120" height="22" fill="#fff" fill-opacity=".85"/>'
            f'<path d="M{x},{y-3} V{y+3} M{x},{y} H{x+40} M{x+40},{y-3} V{y+3}" stroke="{INK}" stroke-width="1.5" fill="none"/>'
            f'<text x="{x+46}" y="{y+4}" font-size="11" fill="{INK}" font-family="{F}">1 cm ≙ 10 N</text></g>')


def paneel_samen(ox, oy, letter, k1, k2, opl):
    (N1, h1), (N2, h2) = k1, k2
    a, b = vec(N1, h1), vec(N2, h2); r = (a[0] + b[0], a[1] + b[1])
    o = []
    if opl:
        o.append(f'<path d="M{ox+a[0]:.1f},{oy+a[1]:.1f} L{ox+r[0]:.1f},{oy+r[1]:.1f} L{ox+b[0]:.1f},{oy+b[1]:.1f}" fill="none" stroke="{GR}" stroke-dasharray="4 4"/>')
        o.append(pijl(ox, oy, ox + r[0], oy + r[1], GN, 2.4))
        n = math.hypot(*r) / K
        o.append(f'<text x="{ox + r[0] / 2 + 8:.1f}" y="{oy + r[1] / 2 - 6:.1f}" font-size="11" font-weight="700" fill="{GN}" font-family="{F}">≈ {n:.0f} N</text>')
    for (v, nm, kl) in ((a, '1', BL), (b, '2', RD)):
        o.append(pijl(ox, oy, ox + v[0], oy + v[1], kl))
        L = math.hypot(*v); ux, uy = v[0] / L, v[1] / L
        o.append(lab(ox + v[0] + ux * 16, oy + v[1] + uy * 16 + 5, 'F', nm, kl))
    o.append(f'<circle cx="{ox}" cy="{oy}" r="3" fill="{INK}"/>')
    return ''.join(o), math.hypot(*r) / K


LS = 200


def paneel_ontbind(ox, oy, letter, N, h, r1, r2, opl):
    f = vec(N, h)
    o = []
    for r in (r1, r2):   # gegeven richtingen als stippellijnen
        dx, dy = math.cos(math.radians(r)), -math.sin(math.radians(r))
        o.append(f'<line x1="{ox - dx*30:.1f}" y1="{oy - dy*30:.1f}" x2="{ox + dx*LS:.1f}" y2="{oy + dy*LS:.1f}" stroke="{GR}" stroke-dasharray="5 4"/>')
    # componenten: f = p·u1 + q·u2
    u1 = (math.cos(math.radians(r1)), -math.sin(math.radians(r1))); u2 = (math.cos(math.radians(r2)), -math.sin(math.radians(r2)))
    det = u1[0] * u2[1] - u1[1] * u2[0]
    p = (f[0] * u2[1] - f[1] * u2[0]) / det; q = (u1[0] * f[1] - u1[1] * f[0]) / det
    if opl:
        c1 = (p * u1[0], p * u1[1]); c2 = (q * u2[0], q * u2[1])
        o.append(f'<path d="M{ox+c1[0]:.1f},{oy+c1[1]:.1f} L{ox+f[0]:.1f},{oy+f[1]:.1f} L{ox+c2[0]:.1f},{oy+c2[1]:.1f}" fill="none" stroke="{GR}" stroke-dasharray="3 3"/>')
        for c, nm in ((c1, 'a'), (c2, 'b')):
            o.append(pijl(ox, oy, ox + c[0], oy + c[1], GN, 2.2))
            o.append(f'<text x="{ox + c[0] * 0.55 + 6:.1f}" y="{oy + c[1] * 0.55 + 14:.1f}" font-size="11" font-weight="700" fill="{GN}" font-family="{F}">≈ {abs(p if nm == "a" else q) / K:.0f} N</text>')
    o.append(pijl(ox, oy, ox + f[0], oy + f[1], BL))
    L = math.hypot(*f)
    o.append(lab(ox + f[0] + f[0] / L * 16, oy + f[1] + f[1] / L * 16 + 5, 'F', '', BL))
    o.append(f'<circle cx="{ox}" cy="{oy}" r="3" fill="{INK}"/>')
    return ''.join(o), abs(p) / K, abs(q) / K


def punten(pan, soort):
    if soort == 's':
        a, b = vec(*pan['k1']), vec(*pan['k2']); return [(0, 0), a, b, (a[0] + b[0], a[1] + b[1])]
    f = vec(pan['N'], pan['h']); pts = [(0, 0), f]
    for r in (pan['r1'], pan['r2']):
        dx, dy = math.cos(math.radians(r)), -math.sin(math.radians(r)); pts += [(-dx * 30, -dy * 30), (dx * LS, dy * LS)]
    return pts


def rij(panelen, opl, soort):
    W, H = 640, 300; o = [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">']; uit = []
    for k, pan in enumerate(panelen):
        pts = punten(pan, soort)
        x0, x1 = min(p[0] for p in pts) - 26, max(p[0] for p in pts) + 26
        y0, y1 = min(p[1] for p in pts) - 26, max(p[1] for p in pts) + 26
        ox = k * 320 + 160 - (x0 + x1) / 2; oy = 30 + (H - 60) / 2 - (y0 + y1) / 2
        o.append(f'<text x="{k*320 + 12}" y="22" font-size="15" font-weight="700" fill="{INK}" font-family="{F}">{pan["l"]})</text>')
        if soort == 's':
            s, n = paneel_samen(ox, oy, pan['l'], pan['k1'], pan['k2'], opl); uit.append(n)
        else:
            s, a, b = paneel_ontbind(ox, oy, pan['l'], pan['N'], pan['h'], pan['r1'], pan['r2'], opl); uit.append((a, b))
        o.append(s)
    o.append(schaal(16, H - 12)); o.append('</svg>')
    return ''.join(o), uit


E1 = [[dict(l='a', o=(220, 180), k1=(40, 180), k2=(30, 90)), dict(l='b', o=(130, 90), k1=(30, 0), k2=(40, 270))],
      [dict(l='c', o=(130, 200), k1=(40, 0), k2=(30, 45)), dict(l='d', o=(170, 200), k1=(40, 0), k2=(40, 120))],
      [dict(l='e', o=(130, 210), k1=(20, 90), k2=(40, 30)), dict(l='f', o=(170, 200), k1=(40, 0), k2=(30, 135))]]
E2 = [[dict(l='a', o=(160, 230), N=50, h=90, r1=60, r2=120), dict(l='b', o=(110, 150), N=50, h=0, r1=30, r2=-60)],
      [dict(l='c', o=(110, 220), N=40, h=45, r1=0, r2=90), dict(l='d', o=(110, 230), N=50, h=60, r1=0, r2=120)]]


def oef(nr, titel, tekst, rijen, soort, besluit):
    figs = ''.join(f'<figure class="figuur opschaal">{rij(r, False, soort)[0]}</figure>' for r in rijen)
    opls = ''.join(f'<figure class="oplfig opschaal">\n{rij(r, True, soort)[0]}</figure>' for r in rijen)
    st = []
    for r in rijen:
        _, uit = rij(r, True, soort)
        for pan, u in zip(r, uit):
            st.append((pan['l'], f'F<sub>r</sub> ≈ {u:.0f} N' if soort == 's' else f'componenten ≈ {u[0]:.0f} N en {u[1]:.0f} N'))
    stl = ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in st)
    return (f'<!--extra:{nr}--><div class="oef" data-vrij="opl_{nr.lower()}">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n'
            f'  <div class="tekst"><p>{tekst}</p>{figs}</div>\n  <div class="onder" style="margin-top:8px"></div>\n'
            f'  <div class="redenering"><ol>{stl}</ol><div class="besluit">{besluit}</div>{opls}</div>\n</div><!--/extra:{nr}-->')


KOP = ('<!--extra:kop--><h3 style="margin-top:24px">Extra oefenen: samenstellen en ontbinden</h3>'
       '<p style="font-size:.93em;color:#475569">Voor wie meer wil oefenen. Teken met lat en geodriehoek. Begin elke pijl in het aangrijpingspunt.</p><!--/extra:kop-->')
OEF = KOP + oef('E1', 'Extra: krachten samenstellen',
                'Teken telkens de resulterende kracht met de parallellogrammethode. Bepaal de grootte met de schaal (1 cm ≙ 10 N).',
                E1, 's', 'Alle krachten vanuit hetzelfde aangrijpingspunt. De resulterende kracht is de diagonaal van het parallellogram.') + \
      oef('E2', 'Extra: een kracht ontbinden',
          'Ontbind de kracht F volgens de stippellijnen. Bepaal de grootte van de twee componenten met de schaal (1 cm ≙ 10 N).',
          E2, 'o', 'Teken door de top van F lijnen evenwijdig met de stippellijnen. De componenten beginnen in het aangrijpingspunt.')

f = R / 'cursus-krachten-beweging.html'; s = f.read_text(encoding='utf-8')
s = re.sub(r'<!--extra:kop-->.*?<!--/extra:kop-->', '', s, flags=re.S)
s = re.sub(r'<!--extra:E\d-->.*?<!--/extra:E\d-->', '', s, flags=re.S)
i = s.index('<span class="nr">15</span>'); j = s.rfind('<div class="oef"', 0, i)
k, diep = j, 0
for t in re.finditer(r'<div\b|</div>', s[j:]):
    diep += 1 if t.group(0) == '<div' else -1
    if diep == 0: k = j + t.end(); break
s = s[:k] + '\n' + OEF + s[k:]
anker = "  opl_15: false,"
if anker in s and 'opl_e1:' not in s:
    regel = s[s.index(anker):s.index('\n', s.index(anker)) + 1]
    s = s.replace(regel, regel + "  opl_e1: false,             // oplossing extra oefening E1\n  opl_e2: false,             // oplossing extra oefening E2\n", 1)
f.write_text(s, encoding='utf-8')
print('extra_krachten: E1, E2', 'schakelaars' if 'opl_e1:' in s else 'GEEN schakelaars')
