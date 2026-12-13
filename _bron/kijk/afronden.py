"""Laatste stap "Afronden" in de oplossing van elke rekenoefening (richtlijn §6).

Waar een oplossing met een berekening (met eenheden) nog geen stap "Afronden" heeft, komt er
één bij, met de afgeronde uitkomst(en). De uitkomst komt uit het besluit ("F = 1,2 · 10⁴ N")
of, als het besluit een zin is, uit de laatste berekening van elk deel (a, b …).
Tekenoefeningen (schaal, lengte van een pijl) en redeneeroefeningen zonder eenheden blijven
zoals ze zijn. Idempotent: een oplossing met "Afronden" wordt niet nog eens aangepast.
Gebruik: python3 _bron/kijk/afronden.py [pagina's]   (standaard alle cursus-*.html)
Draai na breuken_tekst.py, vóór lettertype.py.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

REK = {'formule', 'oplossing', 'invullen', 'berekening', 'berekenen', 'uitrekenen', 'rekenen', 'resultaat'}
TEKEN = {'tekening', 'tekenen', 'constructie', 'lengte', 'schaal', 'pijl'}
SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹⁻'
GETAL = r'≈?\s?\d{1,3}(?:[  ]\d{3})*(?:,\d+)?(?:\s·\s10[' + SUP + r']+)?'
EENH = r'(?:[kMGmμcn]?(?:N|m|s|g|J|W|Wh|Pa|A|V|Ω|C|K|L|Hz|T|eV|Gy|Sv|mol|bar|h|min)|°C|%)(?:[²³]|⁻¹)?(?:[·/](?:\([^)]{1,15}\)|[A-Za-zΩ°²³]{1,4}))*'
SYM = r'(?:Δ)?[A-Za-zρηλμ](?:<sub>[^<]{1,20}</sub>|[₀-₉]+)?'
UITKOMST = re.compile(r'(' + SYM + r')\s=\s(?:[^=]{0,200}?=\s)?(' + GETAL + r')\s(' + EENH + r')(?=[\s.;,:<)]|$)')


def plat(h):
    return re.sub(r'\s+', ' ', re.sub(r'<(?!/?sub>)[^>]+>', '', h)).strip()


def stappen(ol):
    return re.findall(r'<li>(.*?)</li>', ol, re.S)


def label(li):
    m = re.match(r'\s*<span class="stap">(.*?)</span>', li)
    return plat(m.group(1)).lower() if m else ''


def laatste_uitkomst(tekst):
    t = re.sub(r'<span class="fr"><span>.*?</span><span>.*?</span></span>', '▭', tekst)
    t = re.sub(r'<(?!/?sub>)[^>]+>', '', t)
    r = None
    for m in UITKOMST.finditer(t):
        r = f'{m.group(1)} = {m.group(2).replace("≈", "").strip()} {m.group(3)}'
    return r


def begin_uitkomst(tekst):
    """'F = … = 1,2 · 10⁴ N' aan het begin van een stap of besluit (geen eenheid als symbool)."""
    t = re.sub(r'<span class="fr"><span>.*?</span><span>.*?</span></span>', '▭', tekst)
    t = re.sub(r'<(?!/?sub>)[^>]+>', '', t).strip()
    m = re.match(r'(' + SYM + r')\s=\s(?:[^=]{0,200}=\s)?(' + GETAL + r')\s(' + EENH + r')\s*(?:[.;]|$)', t)
    if not m:
        return None
    return f'{m.group(1)} = {m.group(2).replace("≈", "").strip()} {m.group(3)}'


def afronden_tekst(ol, besluit):
    lis = stappen(ol)
    labels = [label(li) for li in lis]
    if any(l in TEKEN for l in labels) or not any(l in REK for l in labels):
        return None   # alleen oefeningen met rekenstappen (Formule, Oplossing …); delen a, b … niet automatisch
    if not re.search(r'\d[^<]{0,30}(?:·|class="fr"|/|÷)', ''.join(lis)):
        return None
    u = begin_uitkomst(besluit)
    if not u:
        laatste = [li for li, l in zip(lis, labels) if l in REK][-1]
        u = begin_uitkomst(re.sub(r'^\s*<span class="stap">.*?</span>', '', laatste))
    return u


def verwerk(html):
    n = 0

    def vervang(m):
        nonlocal n
        blok = m.group(0)
        if 'fronden' in blok or 'afgerond' in blok:
            return blok
        om = re.search(r'<ol>(.*?)</ol>', blok, re.S)
        bm = re.search(r'<div class="besluit">(.*?)</div>', blok, re.S)
        if not om:
            return blok
        t = afronden_tekst(om.group(1), bm.group(1) if bm else '')
        if not t:
            return blok
        n += 1
        li = f'<li><span class="stap">Afronden</span> {t}</li>'
        return blok[:om.end(1)] + li + blok[om.end(1):]

    html = re.sub(r'<div class="redenering"><ol>.*?</ol>(?:<div class="besluit">.*?</div>)?', vervang, html, flags=re.S)
    return html, n


if __name__ == '__main__':
    droog = '--droog' in sys.argv
    paginas = [a for a in sys.argv[1:] if not a.startswith('--')] or sorted(glob.glob(os.path.join(ROOT, 'cursus-*.html')))
    totaal = 0
    for p in paginas:
        s = open(p, encoding='utf-8').read()
        t, n = verwerk(s)
        if n:
            totaal += n
            if droog:
                for a, b in zip(re.findall(r'<li><span class="stap">Afronden</span> (.*?)</li>', t), [None] * 999):
                    pass
            else:
                open(p, 'w', encoding='utf-8').write(t)
            print(f'{os.path.basename(p)}: {n}')
    print('stap Afronden toegevoegd:', totaal)
