"""Krachten tekenen op schaal in cm in plaats van hokjes (alle richtingen). Eenmalige omzetting, idempotent.
- Tekeningen: de ruitjes (lijnen #dbe4ee, om de 20 eenheden) verdwijnen; er komt een schaallijn van 1 cm bij.
  Op papier is 20 eenheden = 0,5 cm (Word drukt deze figuren op ware grootte af: class "opschaal").
- Tekst in een oefening mét zo'n tekening (of in de theorie): de schaal verdubbelt, de lengtes halveren
  ("1 hokje ≙ 10 N" → "1 cm ≙ 20 N", "4 hokjes" → "2 cm").
- Tekst in een oefening zonder tekening (de leerling tekent op eigen papier): hokje wordt gewoon cm.
Optica (lenzen, weerkaatsing) en het rekenboekje houden hun ruitjes."""
import re, pathlib, glob
R = pathlib.Path(__file__).resolve().parents[2]
NIET = re.compile(r'lenzen|weerkaatsing|rekenen-redeneren')
GRID = re.compile(r'<line x1="[\d.]+" y1="[\d.]+" x2="[\d.]+" y2="[\d.]+" stroke="#dbe4ee" stroke-width="1"/>')
SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹'; SUPM = '⁻'
NUM = r'\d+(?:,\d+)?(?: · 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?'

def lees(t):
    m = re.fullmatch(r'(\d+(?:,\d+)?)(?: · 10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?', t)
    mant = m.group(1); dec = len(mant.split(',')[1]) if ',' in mant else 0
    exp = None
    if m.group(2):
        e = m.group(2); exp = int(e.replace(SUPM, '-').translate(str.maketrans(SUP, '0123456789')))
    return float(mant.replace(',', '.')), dec, exp
def schrijf(v, dec, exp):
    if exp is not None and v >= 10:
        v /= 10; exp += 1
    s = f'{v:.{dec}f}'.replace('.', ',')
    if exp is not None:
        s += ' · 10' + str(exp).replace('-', SUPM).translate(str.maketrans('0123456789', SUP))
    return s
def dubbel(t):
    v, dec, exp = lees(t); return schrijf(v*2, dec, exp)
def half(t):
    v, dec, exp = lees(t); h = v/2
    if abs(h*2 - round(h*2)) < 1e-9 and abs(h - round(h)) < 1e-9: return str(int(round(h)))
    return f'{round(h, 1):.1f}'.replace('.', ',')

def om_half(t):
    t = re.sub(r'1 hokje ≙ (' + NUM + ')', lambda m: '1 cm ≙ ' + dubbel(m.group(1)), t)
    t = re.sub(r'1 hokje ≙ …', '1 cm ≙ …', t)
    t = re.sub(r'Eén hokje is (' + NUM + ') cm', lambda m: '1 cm op de tekening is ' + dubbel(m.group(1)) + ' cm in werkelijkheid', t)
    t = re.sub(r'1 hokje = (' + NUM + ') m', lambda m: '1 cm ≙ ' + dubbel(m.group(1)) + ' m', t)
    # delingen en vermenigvuldigingen met de schaal: de schaal verdubbelt mee
    U = r'(?: ?(?:N/C|N|m/s|cm|m))?'
    t = re.sub(r'(' + NUM + U + r') : (' + NUM + r')(' + U + r') = (' + NUM + r') hokjes?',
               lambda m: m.group(1) + ' : ' + dubbel(m.group(2)) + m.group(3) + ' = ' + half(m.group(4)) + ' cm', t)
    t = re.sub(r'(' + NUM + r') hokjes? · (' + NUM + r')',
               lambda m: half(m.group(1)) + ' cm · ' + dubbel(m.group(2)), t)
    # reeksen: "6, 4 en 2 hokjes", "8 à 12 hokjes", "3 tot 6 hokjes"
    def reeks(m):
        return re.sub(NUM, lambda n: half(n.group(0)), m.group(1)) + ' cm'
    t = re.sub(r'((?:' + NUM + r'(?:, | en | à | tot ))+' + NUM + r') hokjes?', reeks, t)
    t = re.sub(r'(' + NUM + r') hokjes?', lambda m: half(m.group(1)) + ' cm', t)
    return t
def om_gewoon(t):
    t = re.sub(r'1 hokje ≙', '1 cm ≙', t)
    t = re.sub(r'(' + NUM + r') hokjes?', lambda m: m.group(1) + ' cm', t)
    return t
ALGEMEEN = [('(in cm of hokjes)', '(in cm)'), ('één cm of één hokje', 'één cm'), ('Hoeveel hokjes wordt de pijl?', 'Hoe lang wordt de pijl (in cm)?'),
            ('hoeveel hokjes de pijl moest zijn', 'hoe lang de pijl moest zijn'), ('= aantal hokjes', '= lengte in cm'), ('tel 4 hokjes opzij en 3 omhoog of omlaag', 'meet 2 cm opzij en 1,5 cm omhoog of omlaag'),
            ('(schuin: tel ', '(schuin: '), ('hokjes tellen', 'meten met de lat')]

def schaallijn(svg):
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg); w, h = float(m.group(1)), float(m.group(2))
    x, y = 10, h - 10
    bar = (f'<g class="schaallijn"><rect x="{x - 4}" y="{y - 17}" width="66" height="22" fill="#fff" fill-opacity=".85"/>'
           f'<path d="M{x},{y - 4} V{y + 2} M{x},{y - 1} H{x + 40} M{x + 40},{y - 4} V{y + 2}" stroke="#1D2A36" stroke-width="1.5" fill="none"/>'
           f'<text x="{x + 46}" y="{y + 3}" font-size="11" fill="#1D2A36" font-family="Atkinson Hyperlegible,sans-serif">1 cm</text></g>')
    return svg[:svg.rindex('</svg>')] + bar + '</svg>'

def figuren(html):
    def per_fig(m):
        fig = m.group(0)
        sv = re.search(r'<svg.*?</svg>', fig, re.S)
        if not sv or len(GRID.findall(sv.group(0))) < 4: return fig
        nieuw = schaallijn(GRID.sub('', sv.group(0)))
        fig = fig[:sv.start()] + nieuw + fig[sv.end():]
        return re.sub(r'<figure class="(figuur|oplfig)"', r'<figure class="\1 opschaal"', fig, 1)
    return re.sub(r'<figure class="(?:figuur|oplfig)"[^>]*>.*?</figure>', per_fig, html, flags=re.S)

def tekst_buiten_svg(html, f):
    delen = re.split(r'(<svg.*?</svg>|<script.*?</script>|<style.*?</style>)', html, flags=re.S)
    return ''.join(d if (d.startswith('<svg') or d.startswith('<script') or d.startswith('<style')) else f(d) for d in delen)

n = 0
for pad in sorted(glob.glob(str(R / 'cursus-*.html'))):
    if NIET.search(pad): continue
    s = open(pad, encoding='utf-8').read()
    if 'hokje' not in s and '#dbe4ee' not in s: continue
    oud = s
    # 1. oefeningen: met of zonder tekening op schaal
    def per_oef(m):
        b = m.group(0)
        heeft = any(len(GRID.findall(v)) >= 4 for v in re.findall(r'<svg.*?</svg>', b, re.S))
        return tekst_buiten_svg(b, om_half if heeft else om_gewoon)
    s = re.sub(r'<div class="oef"[^>]*>.*?\n</div>', per_oef, s, flags=re.S)
    # 2. de rest (theorie, bijschriften): op schaal
    s = tekst_buiten_svg(s, om_half)
    for a, b in ALGEMEEN: s = s.replace(a, b)
    # 3. tekeningen
    s = figuren(s)
    if s != oud:
        open(pad, 'w', encoding='utf-8').write(s); n += 1
print('schaal_cm: pagina\'s aangepast:', n)
