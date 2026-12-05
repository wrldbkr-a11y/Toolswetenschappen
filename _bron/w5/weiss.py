"""Weissgebieden zonder en met een magneet in de buurt (eigen tekening), in cursus-magnetisme.html. Idempotent."""
import math, random, re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
D = '#1D2A36'; ROOD = '#d64550'; BLAUW = '#2b6cb0'
random.seed(11)
NX, NY, CW, CH = 4, 3, 52, 46          # gebieden
# hoekpunten met een beetje variatie, gedeeld door de buurgebieden (de grenzen sluiten aan)
P = [[(i*CW + (random.uniform(-9, 9) if 0 < i < NX else 0), j*CH + (random.uniform(-8, 8) if 0 < j < NY else 0)) for i in range(NX + 1)] for j in range(NY + 1)]
HOEK = [[random.uniform(0, 2*math.pi) for i in range(NX)] for j in range(NY)]

def pijltje(x, y, a, L=13, kl=D):
    dx, dy = math.cos(a)*L/2, math.sin(a)*L/2
    x2, y2 = x + dx, y + dy
    p1 = (x2 - 6*math.cos(a) + 3.5*math.sin(a), y2 - 6*math.sin(a) - 3.5*math.cos(a))
    p2 = (x2 - 6*math.cos(a) - 3.5*math.sin(a), y2 - 6*math.sin(a) + 3.5*math.cos(a))
    return (f'<line x1="{x - dx:.1f}" y1="{y - dy:.1f}" x2="{x2 - 3*math.cos(a):.1f}" y2="{y2 - 3*math.sin(a):.1f}" stroke="{kl}" stroke-width="1.6"/>'
            f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}Z" fill="{kl}"/>')

def blok(ox, oy, gericht):
    s = f'<rect x="{ox}" y="{oy}" width="{NX*CW}" height="{NY*CH}" fill="#eef1f4" stroke="{D}" stroke-width="2"/>'
    for j in range(NY):
        for i in range(NX):
            q = [P[j][i], P[j][i+1], P[j+1][i+1], P[j+1][i]]
            s += '<path d="M' + ' L'.join(f'{ox + x:.1f},{oy + y:.1f}' for x, y in q) + f'Z" fill="none" stroke="#94a3b8" stroke-width="1.3"/>'
            cx = ox + sum(x for x, _ in q)/4; cy = oy + sum(y for _, y in q)/4
            a = math.pi if gericht else HOEK[j][i]
            for dx, dy in ((-10, -9), (10, -9), (0, 10)):
                s += pijltje(cx + dx, cy + dy, a)
    return s

def magneet(x, y, w=90, h=40):   # N links (naar het blok), Z rechts
    return (f'<rect x="{x}" y="{y}" width="{w/2}" height="{h}" fill="{ROOD}"/><rect x="{x + w/2}" y="{y}" width="{w/2}" height="{h}" fill="{BLAUW}"/>'
            f'<text x="{x + w/4}" y="{y + h/2 + 6}" fill="#fff" font-size="17" font-weight="700" text-anchor="middle">N</text>'
            f'<text x="{x + 3*w/4}" y="{y + h/2 + 6}" fill="#fff" font-size="17" font-weight="700" text-anchor="middle">Z</text>')

W = 640
svg = (f'<svg viewBox="0 0 {W} 230" width="{W}" xmlns="http://www.w3.org/2000/svg" font-family="Atkinson Hyperlegible,sans-serif"><rect width="{W}" height="230" fill="#fff"/>'
       + blok(30, 30, False)
       + f'<text x="{30 + NX*CW/2}" y="200" fill="{D}" font-size="13" text-anchor="middle">geen magneet in de buurt:</text>'
       + f'<text x="{30 + NX*CW/2}" y="217" fill="{D}" font-size="13" text-anchor="middle">elk gebied in een andere richting</text>'
       + blok(300, 30, True) + magneet(530, 79)
       + f'<text x="{300 + NX*CW/2}" y="200" fill="{D}" font-size="13" text-anchor="middle">magneet in de buurt:</text>'
       + f'<text x="{300 + NX*CW/2}" y="217" fill="{D}" font-size="13" text-anchor="middle">alle gebieden in dezelfde richting</text>'
       + f'<text x="{300 + NX*CW + 2}" y="26" fill="{D}" font-size="12" text-anchor="end">kant Z</text><text x="300" y="26" fill="{D}" font-size="12">kant N</text>'
       + '</svg>')
FIG = ('<figure class="figuur" id="fig-weiss">' + svg + '<figcaption>Een stuk ijzer, sterk vergroot. Elk vakje is een weissgebied; een pijltje is een magneetje (de punt is de noordpool). '
       'Breng je een magneet in de buurt, dan richten alle gebieden zich in dezelfde richting. Het ijzer wordt zelf een magneet.</figcaption></figure>'
       '<p id="weiss-tekst">Zonder magneet in de buurt wijzen de weissgebieden alle kanten op. Hun magnetisme heft elkaar op: het ijzer is niet magnetisch. '
       'Breng je een magneet in de buurt, dan draaien de gebieden zich in de richting van het veld. De kant naar de noordpool van de magneet wordt een zuidpool: daarom trekken ze elkaar aan. '
       'Waarom de spins in ijzer per gebied samen gaan liggen, kan je pas helemaal verklaren met kwantumfysica.</p>')

f = R / 'cursus-magnetisme.html'; s = f.read_text(encoding='utf-8')
s = re.sub(r'<figure class="figuur" id="fig-weiss">.*?</figure><p id="weiss-tekst">.*?</p>', '', s, flags=re.S)
a = s.index('Ken dit · Weissgebieden en influentie'); k = s.index('</div>', s.index('</ul>', a)) + 6
s = s[:k] + FIG + s[k:]
f.write_text(s, encoding='utf-8'); print('weiss klaar')
