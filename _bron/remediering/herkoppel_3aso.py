"""Eenmalig na leerplan_3aso.py: de remediëring van 3ASO koppelen aan de nieuwe lesdoelen en de nieuwe nummers.

- oude nummer -> nieuw nummer via data-orig in de cursus; extra oefeningen (E…) vallen weg;
- elk nieuw lesdoel erft de oefeningen en vragen van het oude lesdoel dat er het meest op lijkt;
- basisoefeningen die nog bij geen lesdoel staan, gaan naar het lesdoel dat er het meest op lijkt;
- de vaste lijst van 4 oefeningen per kaart (K in bouw_rem.py en kaarten2.py) wordt omgenummerd.
Gebruik: python3 herkoppel_3aso.py <git-commit met de oude cursus>   (schrijft perdoel.py, bouw_rem.py, kaarten2.py)
"""
import re, sys, math, subprocess, collections
ROOT = '/home/claude/toolswetenschappen/'
OUD = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
FYS = len(sys.argv) > 2 and sys.argv[2] == 'fysica'
KAART_FYS = {'optica-zien': 'zien-door-licht', 'optica-weerkaatsing': 'weerkaatsing', 'optica-breking': 'lichtbreking', 'optica-lenzen': 'lenzen',
         'krachten': 'krachten-beweging', 'zw-wrijving-veer': 'zwaartekracht-wrijving-veer', 'krachtmoment': 'krachtmoment', 'snelheid-3nw': 'snelheid',
         'druk-vast': 'druk-vaste-stoffen', 'druk-gas': 'druk-gassen', 'druk-vloeistof': 'druk-vloeistoffen', 'archimedes': 'archimedes',
         'energie': 'energie-systemen', 'arbeid': 'arbeid-vermogen', 'energie-behoud': 'energie-behoud', 'warmte': 'warmte',
         'faseovergangen': 'faseovergangen', 'gaswetten': 'gaswetten', 'lading-stroom': 'lading-stroom', 'stroomkring': 'stroomkring',
         'schakelingen-4nw': 'schakelingen-4nw', 'ladingen': 'ladingen', 'coulomb': 'coulomb', 'veld': 'elektrisch-veld', 'potentiaal': 'potentiaal',
         'schakelingen': 'schakelingen', 'magnetisme': 'magnetisme', 'lorentzkracht': 'lorentzkracht', 'inductie': 'inductie',
         'atoommodel': 'atoommodel', 'kernverval': 'kernverval', 'radioactiviteit': 'radioactiviteit'}
KAART = {'chemie-wetenschap': 'chemie-wetenschap', 'chemie-mengsels': 'chemie-mengsels', 'chemie-scheiding': 'chemie-scheidingstechnieken',
         'chemie-atomen': 'chemie-atomen-elementen', 'chemie-atoombouw': 'chemie-atoombouw', 'chemie-pse': 'chemie-pse',
         'chemie-ionvorming': 'chemie-ionvorming', 'chemie-samenstelling': 'chemie-samenstelling', 'chemie-bindingen': 'chemie-bindingen',
         'chemie-reactiewetten': 'chemie-reactiewetten', 'chemie-energie': 'chemie-energie', 'water-planten': 'waterhuishouding-planten',
         'bio-homeostase': 'homeostase', 'bio-receptoren': 'receptoren', 'bio-oog': 'oog', 'bio-organismen': 'receptoren-organismen',
         'bio-reageren': 'reageren', 'bio-spieren': 'spieren', 'bio-klieren': 'klieren', 'bio-zenuwstelsel': 'zenuwstelsel',
         'bio-coordinatie': 'coordinatie', 'krachten-3aso': 'krachten-3aso', 'traagheid-3aso': 'krachten-3aso', 'snelheid-3aso': 'snelheid-3aso'}
STOP = set('de het een en of in op van met je bij als dat die te is wat hoe uit om tot aan voor er ik kan zijn wordt naar door ook niet'.split())


def tekst(x): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x)).strip()
def tokens(x): return [w for w in re.findall(r'[a-zà-ÿ₀-₉]{3,}', tekst(x).lower()) if w not in STOP]


def doelen(h):
    secties = re.findall(r'<section class="blok" id="lesdoelen(?:_d\d+)?"[^>]*>(.*?)</section>', h, re.S)
    ul = ''.join(''.join(re.findall(r'<ul class="doelen">(.*?)</ul>', x, re.S)) for x in secties)
    return [tekst(li) for li in re.findall(r'<li>(.*?)</li>', ul, re.S)]


def oefeningen(h):
    """nieuw nummer (alleen basis, numeriek) -> (oud nummer, tekst)"""
    uit = {}
    if 'data-orig=' not in h:      # niet omgenummerd: nummers blijven
        for m in re.finditer(r'<div class="oef"[^>]*>\s*<div class="titel"><span class="nr">(\d+)</span>', h):
            e = h.find('<div class="redenering">', m.end())
            uit[int(m.group(1))] = (m.group(1), tekst(h[m.end():e])[:600])
        return uit
    for m in re.finditer(r'<div class="oef"[^>]*data-orig="([^"]+)"[^>]*>\s*<div class="titel"><span class="nr">(\d+)</span>', h):
        e = h.find('<div class="redenering">', m.end())
        uit[int(m.group(2))] = (m.group(1), tekst(h[m.end():e])[:600])
    return uit


exec(open(ROOT + '_bron/remediering/perdoel.py', encoding='utf-8').read())
nieuwmap, nieuwnr = {}, {}
for kid, pag in (KAART_FYS if FYS else KAART).items():
    oud_h = subprocess.run(['git', '-C', ROOT, 'show', f'{OUD}:cursus-{pag}.html'], capture_output=True, text=True).stdout
    h = open(ROOT + f'cursus-{pag}.html', encoding='utf-8').read()
    od, nd, oefs = doelen(oud_h), doelen(h), oefeningen(h)
    oud2nieuw = {o: n for n, (o, _) in oefs.items()}
    nieuwnr[kid] = oud2nieuw
    rijen = MAP[kid]
    assert len(rijen) == len(od), (kid, len(rijen), len(od))
    docs = [tokens(x) for x in od + nd] + [tokens(t) for _, t in oefs.values()]
    df = collections.Counter(w for d in docs for w in set(d))
    idf = lambda w: math.log((len(docs) + 1) / (df[w] + 1)) + 1

    def sim(a, b):
        A, B = set(tokens(a)), set(tokens(b))
        if not A or not B: return 0
        s = sum(idf(w) for w in A & B)
        return s / math.sqrt(sum(idf(w) for w in A) * sum(idf(w) for w in B))
    uit = []
    for d in nd:
        sc = [sim(d, o) for o in od]
        best = max(sc) if sc else 0
        os_, vs = [], []
        for i, s in enumerate(sc):
            if best > 0 and s >= best * .7:
                for t in rijen[i].split():
                    if t[0] == 'o':
                        n = oud2nieuw.get(t[1:])
                        if n and n not in os_: os_.append(n)
                    elif t not in vs: vs.append(t)
        uit.append([os_, vs])
    gebruikt = {n for os_, _ in uit for n in os_}
    for n, (o, t) in sorted(oefs.items()):
        if n in gebruikt or t.startswith(('Van pijlen',)): continue
        j = max(range(len(nd)), key=lambda j: sim(t, nd[j]))
        uit[j][0].append(n)
    for j, (os_, vs) in enumerate(uit):           # elk lesdoel minstens één oefening
        if not os_ and oefs:
            os_.append(max(oefs, key=lambda n: sim(oefs[n][1], nd[j])))
    nieuwmap[kid] = [' '.join([f'o{n}' for n in sorted(os_)] + vs) for os_, vs in uit]

# perdoel.py herschrijven
p = ROOT + '_bron/remediering/perdoel.py'
s = open(p, encoding='utf-8').read()
for kid, rij in nieuwmap.items():
    s, n = re.subn(r"^'%s': \[.*\],$" % re.escape(kid), f"'{kid}': {rij!r},", s, flags=re.M)
    assert n == 1, kid
open(p, 'w', encoding='utf-8').write(s)

# vaste lijsten van 4 oefeningen omnummeren
for f in ['bouw_rem.py', 'kaarten2.py']:
    p = ROOT + '_bron/remediering/' + f
    s = open(p, encoding='utf-8').read()

    for kid, o2n in nieuwnr.items():
        m = re.search(r"\n ?\('%s'," % re.escape(kid), s)
        if not m: continue
        l = re.compile(r"\[([\d, ]+)\]").search(s, m.end())
        oud = [x.strip() for x in l.group(1).split(',')]
        nieuw = [o2n[x] for x in oud if x in o2n]
        for n in sorted(set(o2n.values())):
            if len(nieuw) >= 4: break
            if n not in nieuw: nieuw.append(n)
        s = s[:l.start()] + '[' + ', '.join(map(str, nieuw)) + ']' + s[l.end():]
    open(p, 'w', encoding='utf-8').write(s)
for kid in nieuwmap: print(kid, nieuwmap[kid])
