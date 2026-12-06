"""Krachtpijlen in tekenoefeningen langer: elke pijl tussen 1,5 en 7 cm (afspraak in CLAUDE.md, Tekeningen).
Per oefening een factor f (2, 1,5 of 1,25): de schaal wordt gedeeld door f ("1 cm ≙ 20 N" → "1 cm ≙ 10 N"),
alle lengtes in cm in de tekst en de pijlen in de tekeningen worden f keer langer.
- f alleen als de nieuwe schaal een rond getal is en de langste pijl ≤ 7 cm blijft (breedte blijft 15 cm).
- Pijlen worden verlengd vanuit hun beginpunt; een pijl die aan de kop van een andere begint (kop-staart),
  en hulplijnen tussen koppen, schuiven mee. Labels bij een pijl schuiven mee.
- De breedte blijft 600 eenheden (= 15 cm op papier); waar nodig wordt de tekening hoger.
Gebruik: python3 pijlen_langer.py [--droog]"""
import re, glob, math, sys, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
DROOG = '--droog' in sys.argv
EENH = 40.0  # eenheden per cm op papier
FIG = re.compile(r'(<figure class="(?:figuur|oplfig) opschaal">)(<svg.*?</svg>)', re.S)
PIJL = re.compile(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"([^>]*)/>(\s*)<path d="(M[-\d.]+,[-\d.]+ L[^"]*Z)"([^>]*)/>')
SCHAAL = re.compile(r'1(?:&nbsp;| | )cm(?:&nbsp;| | )(?:≙|&#8793;)(?:&nbsp;| | )(\d+(?:,\d+)?(?: · 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?)((?:&nbsp;| | )(?:N/C|N))')
NUM = r'\d+(?:,\d+)?'
SP = r'(?:&nbsp;| | )'
MOOI = [1, 2, 2.5, 3, 4, 5]  # ronde schalen: 10 N, 20 N, 25 N, 30 N, 40 N, 50 N …

def lees(t):
    m = re.match(r'(\d+(?:,\d+)?)(.*)', t); return float(m.group(1).replace(',', '.')), m.group(1), m.group(2)
def mooi(v):
    if v <= 0: return False
    e = math.floor(math.log10(v)); m = v / 10**e
    return any(abs(m - x) < 1e-6 for x in MOOI)
def fmt(v, ref):
    """v schrijven met evenveel decimalen als ref (minstens nodig)."""
    dec = len(ref.split(',')[1]) if ',' in ref else 0
    for d in range(dec, 4):
        if abs(round(v, d) - v) < 1e-9: return f'{v:.{d}f}'.replace('.', ',')
    return f'{v:.2f}'.replace('.', ',')

def pijlen(sv):
    return [(float(a), float(b), float(c), float(d), *rest) for a, b, c, d, *rest in PIJL.findall(sv)]
def tip(head):
    m = re.match(r'M([-\d.]+),([-\d.]+)', head); return float(m.group(1)), float(m.group(2))
def lengtes(sv):
    out = []
    for x1, y1, x2, y2, _, _, head, _ in pijlen(sv):
        tx, ty = tip(head); out.append(math.hypot(tx - x1, ty - y1) / EENH)
    return out

def schuif_d(d, dx, dy):
    """verschuif een pad met absolute commando's (M L H V Z, en C/Q paren)."""
    tok = re.findall(r'[A-Za-z]|-?[\d.]+', d); out = []; cmd = None; i = 0; par = 0
    for t in tok:
        if t.isalpha(): cmd = t; out.append(t); par = 0; continue
        v = float(t)
        if cmd in 'H': v += dx
        elif cmd in 'V': v += dy
        elif cmd in 'MLCQST':
            v += dx if par % 2 == 0 else dy; par += 1
        out.append(f'{v:.1f}'.rstrip('0').rstrip('.'))
    s = ''
    for t in out:
        s += t if t.isalpha() else ((' ' if s and not s[-1].isalpha() else '') + t)
    return re.sub(r'(\d) (-?\d)', r'\1,\2', s, count=0) if ',' in d and ' ' not in re.sub(r'[A-Za-z] ?', '', d) else s

def schuif_el(el, dx, dy):
    if el.startswith('<text'):
        el = re.sub(r'( x=")([-\d.]+)"', lambda m: f'{m.group(1)}{float(m.group(2)) + dx:.1f}"', el, count=1)
        return re.sub(r'( y=")([-\d.]+)"', lambda m: f'{m.group(1)}{float(m.group(2)) + dy:.1f}"', el, count=1)
    return re.sub(r' d="([^"]+)"', lambda m: f' d="{schuif_d(m.group(1), dx, dy)}"', el, count=1)


def kleur(attr):
    m = re.search(r'(?:stroke|fill)="(#[0-9a-fA-F]{3,6})"', attr); return m.group(1).lower() if m else ''

def verleng(sv, f):
    """geeft (nieuwe svg, bbox van verschoven/verlengde elementen)."""
    oud2nieuw = {}; ys = []; xs = []; pl = []
    def zoek(x, y):
        for (kx, ky), v in oud2nieuw.items():
            if abs(kx - x) <= 1.5 and abs(ky - y) <= 1.5: return v
        return None
    out = []; pos = 0
    for m in PIJL.finditer(sv):
        out.append(sv[pos:m.start()])
        x1, y1, x2, y2 = map(float, m.group(1, 2, 3, 4)); head = m.group(7)
        tx, ty = tip(head)
        n = zoek(x1, y1); nx1, ny1 = n if n else (x1, y1)
        ntx, nty = nx1 + f * (tx - x1), ny1 + f * (ty - y1)
        oud2nieuw[(round(tx), round(ty))] = (ntx, nty)
        hx, hy = ntx - tx, nty - ty
        line = f'<line x1="{nx1:.1f}" y1="{ny1:.1f}" x2="{x2 + hx:.1f}" y2="{y2 + hy:.1f}"{m.group(5)}/>'
        out.append(line + m.group(6) + f'<path d="{schuif_d(head, hx, hy)}"{m.group(8)}/>')
        xs += [nx1, ntx]; ys += [ny1, nty]
        pl.append((x1, y1, tx, ty, nx1 - x1, ny1 - y1, hx, hy, kleur(m.group(5))))
        pos = m.end()
    out.append(sv[pos:]); sv = ''.join(out)
    # labels (tekst en vectorteken) in de kleur van een pijl: mee met het dichtstbijzijnde punt van die pijl
    def label(m):
        el = m.group(0)
        if el.startswith('<text'):
            q = re.search(r' x="([-\d.]+)" y="([-\d.]+)"', el)
            if not q: return el
            px, py = float(q.group(1)), float(q.group(2)) - 5
        else:
            nums = [float(v) for v in re.findall(r'-?[\d.]+', re.search(r' d="([^"]+)"', el).group(1))]
            px, py = nums[0], nums[1]
        k = kleur(el); best = None
        for x1, y1, tx, ty, sx, sy, hx, hy, c in pl:
            if c != k: continue
            dx, dy = tx - x1, ty - y1; L2 = dx * dx + dy * dy or 1
            t = max(0, min(1, ((px - x1) * dx + (py - y1) * dy) / L2))
            d = math.hypot(px - x1 - t * dx, py - y1 - t * dy)
            if d < 70 and (best is None or d < best[0]): best = (d, sx + t * (hx - sx), sy + t * (hy - sy))
        if not best or (abs(best[1]) < .05 and abs(best[2]) < .05): return el
        w = 34 if el.startswith('<text') and 'text-anchor="start"' in el else (17 if el.startswith('<text') and 'middle' in el else 0)
        xs.append(px + best[1] + w); ys.append(py + best[2])
        if el.startswith('<text') and 'text-anchor="end"' in el: xs.append(px + best[1] - 34)
        return schuif_el(el, best[1], best[2])
    sv = re.sub(r'<text[^>]*>.*?</text>|<path d="M[-\d.]+,[-\d.]+ H[^"]*"[^>]*fill="none"[^>]*/>', label, sv, flags=re.S)
    # hulplijnen (stippellijn) waarvan een eindpunt op een oude kop lag
    def hulp(m):
        el = m.group(0)
        c = [float(v) for v in m.group(1, 2, 3, 4)]
        for i in (0, 2):
            n = zoek(c[i], c[i + 1])
            if n: c[i], c[i + 1] = n; xs.append(n[0]); ys.append(n[1])
        return re.sub(r'x1="[^"]*" y1="[^"]*" x2="[^"]*" y2="[^"]*"', f'x1="{c[0]:.1f}" y1="{c[1]:.1f}" x2="{c[2]:.1f}" y2="{c[3]:.1f}"', el, count=1)
    sv = re.sub(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"[^>]*stroke-dasharray[^>]*/>', hulp, sv)
    return sv, (min(xs, default=300), max(xs, default=300), min(ys, default=0), max(ys, default=0))

def hoger(sv, boven, H2, dx=0):
    """inhoud 'boven' eenheden omlaag, tekening H2 hoog; schaallijn onderaan."""
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', sv); W, H = float(vb.group(1)), float(vb.group(2))
    sl = re.search(r'<g class="schaallijn">.*?</g>', sv, re.S)
    sv = sv.replace(sl.group(0), '')
    sv = sv.replace(vb.group(0), f'viewBox="0 0 {W:g} {H2:g}"', 1)
    bg = re.search(r'<rect width="[\d.]+" height="[\d.]+" fill="#fff"/>', sv)
    kop = sv[:sv.index('>') + 1]
    rest = sv[len(kop):sv.rindex('</svg>')]
    if bg and rest.startswith(bg.group(0)): rest = rest[len(bg.group(0)):]
    def rand(m):
        el = m.group(0); y = float(m.group(2)); h = float(m.group(4))
        if y + h >= H - 1: h += H2 - H - boven
        if y <= 1 and boven: y -= boven; h += boven
        x = float(m.group(1)); w = float(m.group(3))
        if x <= 1 and dx > 0: w += x + dx; x = -dx
        if x + w >= W - 1 and dx < 0: w += -dx
        return re.sub(r'<rect x="[-\d.]+" y="[-\d.]+" width="[\d.]+" height="[\d.]+"', f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"', el, count=1)
    rest = re.sub(r'<rect x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)" height="([\d.]+)"[^>]*>', rand, rest)
    inner = f'<g transform="translate({dx:g},{boven:g})">{rest}</g>' if (boven or dx) else rest
    y = H2 - 10; x = 10
    bar = sl.group(0)
    bar = re.sub(r' y="([\d.]+)"', lambda m: f' y="{float(m.group(1)) + (H2 - H):.1f}"', bar)
    bar = re.sub(r' d="([^"]+)"', lambda m: f' d="{schuif_d(m.group(1), 0, H2 - H)}"', bar)
    return kop + f'<rect width="{W:g}" height="{H2:g}" fill="#fff"/>' + inner + bar + '</svg>'

def schaal_om(t, f):
    return SCHAAL.sub(lambda m: m.group(0)[:m.start(1) - m.start(0)] + deel(m.group(1), f) + m.group(2), t)

def deel(s, f):
    v, mant, rest = lees(s); return fmt(v / f, mant) + rest
def maal(s, f):
    v, mant, rest = lees(s); return fmt(v * f, mant)

MARK = '\x00'
def lengtes_om(t, f, pijlset):
    """lengtes 'X cm' maal f als X de lengte van een getekende pijl is; '1 cm ≙' en al omgezette blijven."""
    def r(m):
        if not any(abs(float(m.group(1).replace(',', '.')) - p) < .06 for p in pijlset): return m.group(0)
        na = t[m.end():m.end() + 20]
        if re.match(SP + r'?(?:≙|&#8793;)', na): return m.group(0)
        if re.match(r'\s*(?:in werkelijkheid|op de tekening is)', na): return m.group(0)
        return MARK + maal(m.group(1), f) + m.group(2) + 'cm' + MARK
    return re.sub(r'(?<![\d,\x00])(' + NUM + r')(' + SP + r')cm(?![²³\w\x00])', r, t)

def tekst_blok(t, f, pijlset):
    t = schaal_om(t, f)
    t = re.sub(r'(' + NUM + r'(?:' + SP + r'(?:N/C|N))?) : (' + NUM + r')((?:' + SP + r'(?:N/C|N))?) = (' + NUM + r')(' + SP + r')cm',
               lambda m: f'{m.group(1)} : {deel(m.group(2), f)}{m.group(3)} = {MARK}{maal(m.group(4), f)}{m.group(5)}cm{MARK}', t)
    t = re.sub(r'(' + NUM + r')(' + SP + r')cm · (' + NUM + r')', lambda m: f'{MARK}{maal(m.group(1), f)}{m.group(2)}cm{MARK} · {deel(m.group(3), f)}', t)
    t = lengtes_om(t, f, pijlset)
    return t.replace(MARK, '')

def buiten_svg(b, fn):
    delen = re.split(r'(<svg.*?</svg>|<script.*?</script>)', b, flags=re.S)
    return ''.join(d if d.startswith(('<svg', '<script')) else fn(d) for d in delen)

def inhoud_x(sv):
    body = re.sub(r'<g class="schaallijn">.*?</g>', '', sv, flags=re.S)
    body = re.sub(r'<rect width="[\d.]+" height="[\d.]+" fill="#fff"/>', '', body)
    xs = [float(v) for v in re.findall(r' (?:x|x1|x2|cx)="([-\d.]+)"', body)]
    for d in re.findall(r' d="([^"]+)"', body):
        n = [float(v) for v in re.findall(r'-?[\d.]+', re.sub(r'[HV][^A-Za-z]*', '', d))]; xs += n[0::2]
    return min(xs, default=300), max(xs, default=300)

def opzij(svgs, f):
    """horizontale verschuiving zodat alles past (pijlen 6 eenheden van de rand), of None."""
    lo = hi = None; plo, phi = 1e9, -1e9; clo, chi = 1e9, -1e9
    for sv in svgs:
        _, (x0, x1, _, _) = verleng(sv, f); a, b = inhoud_x(sv)
        plo = min(plo, x0); phi = max(phi, x1); clo = min(clo, a); chi = max(chi, b)
    lo_dx = max(6 - plo, -clo)   # minimale verschuiving
    hi_dx = min(594 - phi, 600 - chi)
    if lo_dx > hi_dx + 1e-9: return None
    if lo_dx > 0: return math.ceil(lo_dx)
    if hi_dx < 0: return math.floor(hi_dx)
    return 0

def kies_f(schalen, max_len, svgs):
    for f in ((2, 1.5, 1.25) if schalen else (2, 1.5)):  # zonder schaal: lengtes in de tekst blijven rond
        if max_len * f > 7.05: continue
        if not all(mooi(lees(s)[0] / f) for s in schalen): continue
        dx = opzij(svgs, f)
        if dx is not None: return f, dx
    return 1, 0

LEG = re.compile(r'(?:<line x1="[\d.]+" y1="[\d.]+" x2="[\d.]+" y2="[\d.]+" stroke="#1D2A36" stroke-width="2"/>){3}<text[^>]*>≙ (\d+(?:,\d+)?) N</text>')
def legende(sv):
    m = LEG.search(sv)
    if not m: return sv
    xs = [float(v) for v in re.findall(r'x[12]="([\d.]+)"', m.group(0))]
    per_cm = lees(m.group(1))[0] * EENH / (max(xs) - min(xs))
    sch = fmt(per_cm, m.group(1))
    sv = sv.replace(m.group(0), '')
    sv = re.sub(r'(<g class="schaallijn"><rect [^>]*width=")66(")', r'\g<1>118\2', sv)
    return re.sub(r'(<g class="schaallijn">.*?<text[^>]*>)1 cm(</text>)', r'\g<1>1 cm ≙ ' + sch + r' N\2', sv, flags=re.S)

# oefeningen met meerdere situaties naast elkaar: pijlen zouden in elkaar lopen
NIET_VERLENGEN = ['Kenmerken vergelijken']
# vaste keuze (f, verschuiving) waar de automatische keuze niet past
VAST = {'Tekenen: water tegen een wand': (2, -40)}
verslag = []
for pad in sorted(glob.glob(str(R / 'cursus-*.html'))):
    s = open(pad, encoding='utf-8').read()
    if 'opschaal' not in s: continue
    s = FIG.sub(lambda g: g.group(1) + legende(g.group(2)), s)
    def per_oef(m):
        b = m.group(0)
        svgs = [g.group(2) for g in FIG.finditer(b)]
        if not svgs: return b
        schalen = [g.group(1) for g in SCHAAL.finditer(b)] + [g.group(1) for sv in svgs for g in SCHAAL.finditer(sv)]
        if not schalen and 'snelheid' not in b.lower(): return b
        L = [l for sv in svgs for l in lengtes(sv)]
        txt = re.sub('<[^>]+>', ' ', buiten_svg(b, lambda d: d))
        cm = [float(x.replace(',', '.')) for x in re.findall(r'(?<![\d,])(' + NUM + r')' + SP + r'cm\b(?!' + SP + r'?(?:≙|&#8793;))', txt)]
        mx = max(L, default=0)
        if mx == 0: return b
        f, dx = (1, 0) if any(t in b for t in NIET_VERLENGEN) else kies_f(schalen, mx, svgs)
        for t, v in VAST.items():
            if t in b: f, dx = v
        titel = re.sub('<[^>]+>', ' ', re.search(r'class="titel">(.*?)</div>', b, re.S).group(1)).strip()
        verslag.append(f'{pathlib.Path(pad).stem[7:]:26} {titel[:44]:44} max {mx:.1f} cm  f={f:g} dx={dx:g}  schaal {schalen[0] if schalen else "-"}')
        if f == 1: return b
        # tekeningen
        nieuw = []; boxes = []
        for sv in svgs:
            sv2, box = verleng(sv, f); nieuw.append(sv2); boxes.append(box)
        H = max(float(re.search(r'viewBox="0 0 [\d.]+ ([\d.]+)"', sv).group(1)) for sv in svgs)
        y0 = min(bx[2] for bx in boxes); y1 = max(bx[3] for bx in boxes)
        boven = max(0, math.ceil((18 - y0) / 10) * 10)
        H2 = max(H + boven, math.ceil((y1 + boven + 34) / 10) * 10)
        if boven or H2 > H or dx:
            nieuw = [hoger(sv, boven, H2, dx) for sv in nieuw]
        it = iter(nieuw)
        b = FIG.sub(lambda g: g.group(1) + next(it), b)
        # schaal in svg-teksten
        b = re.sub(r'<svg.*?</svg>', lambda g: schaal_om(g.group(0), f), b, flags=re.S)
        ps = [round(l, 2) for l in L]
        return buiten_svg(b, lambda d: tekst_blok(d, f, ps))
    s2 = re.sub(r'<div class="oef"[^>]*>.*?\n</div>', per_oef, s, flags=re.S)
    if s2 != s and not DROOG:
        open(pad, 'w', encoding='utf-8').write(s2)
print('\n'.join(verslag))
