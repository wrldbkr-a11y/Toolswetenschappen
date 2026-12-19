"""Lesdoelen in de tools = lesdoelen uit de cursus (één bron, dezelfde woorden).

Per tool worden de lijstjes ul.doelen in het lesdoelenpaneel (per paragraaf, met "Zonder hulp") vervangen door de
lesdoelen van de cursus van dat jaar. Koppeling: elk lesdoel in de tool wordt gekoppeld aan het best passende lesdoel
in de cursus (woorden vergelijken). Cursuslesdoelen die geen enkele tool koppelt, komen in de paragraaf van het
vorige gekoppelde lesdoel op dezelfde cursuspagina. Lesdoelen die niet meer in de cursus staan (bv. uitbreiding),
vallen weg. De paragrafen en de opdrachten "Zonder hulp" blijven zoals ze zijn.
Idempotent: na een eerste keer zijn de teksten gelijk aan die van de cursus.
Gebruik: python3 _bron/kijk/doelen_uit_cursus.py [--droog]   (draai na een aanpassing van de lesdoelen in de cursus)"""
import html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
exec(open(os.path.join(ROOT, '_bron/organizer/organizer_inhoud.py'), encoding='utf-8').read())
_C = [v for k, v in list(globals().items()) if isinstance(v, list) and v and isinstance(v[0], dict) and 'themas' in v[0]][0]
PAG = {o['id']: sorted({h[4].split('#')[0].replace('.html', '') for t in o['themas'] for h in t['hfd']}) for o in _C}

JAAR = {
    'fysica-3nw': ['optica.html', 'krachten-construeren.html', 'rekenen-fysica.html', 'krachten-beweging.html', 'krachten.html', 'snelheid-afgelegde-weg.html'],
    'fysica-4nw': ['druk.html', 'energie-vermogen.html', 'warmte-gassen.html', 'elektriciteit.html'],
    'fysica-5wet': ['ladingen.html', 'elektrostatica.html', 'krachten-op-ladingen.html', 'elektrisch-veld.html', 'potentiaal.html',
                    'schakelingen.html', 'elektromagnetisme.html', 'kernfysica.html'],
    'fysica-3aso': ['rekenen-fysica-3aso.html', 'krachten-3aso.html', 'krachten-beweging-3aso.html', 'snelheid-3aso.html'],
    'biologie-3aso': ['biologie-klieren.html', 'biologie-zenuwstelsel.html'],
    'chemie-3aso': ['chemie-stoffen.html', 'chemie-mengsels.html', 'chemie-scheidingstechnieken.html', 'chemie-atoommodellen.html',
                    'chemie-atoombouw.html', 'chemie-pse.html', 'chemie-ionvorming.html', 'chemie-samenstelling.html', 'chemie-reactie.html'],
}
# welke cursuspagina's bij een tool horen
TOOLPAG = {
    'optica.html': ['cursus-zien-door-licht', 'cursus-weerkaatsing', 'cursus-lichtbreking', 'cursus-lenzen'],
    'krachten-construeren.html': ['cursus-krachten-beweging'], 'krachten-beweging.html': ['cursus-krachten-beweging'],
    'rekenen-fysica.html': ['cursus-zwaartekracht-wrijving-veer'], 'krachten.html': ['cursus-zwaartekracht-wrijving-veer', 'cursus-krachtmoment'],
    'snelheid-afgelegde-weg.html': ['cursus-snelheid'],
    'druk.html': ['cursus-druk-vaste-stoffen', 'cursus-druk-vloeistoffen', 'cursus-druk-gassen', 'cursus-archimedes'],
    'energie-vermogen.html': ['cursus-arbeid-vermogen', 'cursus-energie-systemen', 'cursus-energie-behoud'],
    'warmte-gassen.html': ['cursus-warmte', 'cursus-faseovergangen', 'cursus-gaswetten'],
    'elektriciteit.html': ['cursus-lading-stroom', 'cursus-stroomkring', 'cursus-schakelingen-4nw'],
    'ladingen.html': ['cursus-ladingen'], 'elektrostatica.html': ['cursus-ladingen'], 'krachten-op-ladingen.html': ['cursus-coulomb'],
    'elektrisch-veld.html': ['cursus-elektrisch-veld'], 'potentiaal.html': ['cursus-potentiaal'], 'schakelingen.html': ['cursus-schakelingen'],
    'elektromagnetisme.html': ['cursus-magnetisme', 'cursus-lorentzkracht', 'cursus-inductie'],
    'kernfysica.html': ['cursus-atoommodel', 'cursus-kernverval', 'cursus-radioactiviteit'],
    'rekenen-fysica-3aso.html': ['cursus-krachten-3aso'], 'krachten-3aso.html': ['cursus-krachten-3aso'],
    'krachten-beweging-3aso.html': ['cursus-krachten-3aso'], 'snelheid-3aso.html': ['cursus-snelheid-3aso'],
    'biologie-klieren.html': ['cursus-klieren'], 'biologie-zenuwstelsel.html': ['cursus-zenuwstelsel', 'cursus-coordinatie'],
    'chemie-stoffen.html': ['cursus-chemie-wetenschap'], 'chemie-mengsels.html': ['cursus-chemie-mengsels'],
    'chemie-scheidingstechnieken.html': ['cursus-chemie-scheidingstechnieken'], 'chemie-atoommodellen.html': ['cursus-chemie-atomen-elementen'],
    'chemie-atoombouw.html': ['cursus-chemie-atoombouw'], 'chemie-pse.html': ['cursus-chemie-pse'], 'chemie-ionvorming.html': ['cursus-chemie-ionvorming'],
    'chemie-samenstelling.html': ['cursus-chemie-samenstelling', 'cursus-chemie-bindingen'],
    'chemie-reactie.html': ['cursus-chemie-reactiewetten', 'cursus-chemie-energie'],
}
# lesdoellijsten: ul.doelen (fysica) of de lijst in div.doel (biologie en chemie)
UL = r'(<ul class="doelen"[^>]*>|<div class="doel"><span class="eyebrow">[^<]*</span>\s*<ul[^>]*>)(.*?)(</ul>)'


def zonder_paginas(s):
    """Geen verwijzingen naar het handboek: '· p. 19' in een label, '<small>p. 19</small>' in een tab, '(p. 11)'."""
    s = re.sub(r'\s*·\s*p\.\s*\d+(?:–\d+)?(?:\s*en\s*\d+)?(?=</span>)', '', s)
    s = re.sub(r'<small>([^<]*?)\s*p\.\s*\d+(?:–\d+)?(?:\s*en\s*\d+)?</small>', lambda m: f'<small>{m.group(1)}</small>' if m.group(1).strip() else '', s)
    s = re.sub(r'\s*\(p\.\s*\d+(?:–\d+)?\)', '', s)
    return s
# handmatige correcties waar de automatische koppeling niet goed kiest: tool → {paragraafnummer (0, 1, …): [stukjes tekst van cursuslesdoelen]}
OVERRIDE = {
    'krachten-beweging.html': {0: ['wat traagheid is'], 1: ['uit de resulterende kracht afleiden']},
    'krachten.html': {0: ['zwaarteveld en'], 1: ['als vector tekenen', '= m · g de zwaartekracht', 'tegen m'], 2: ['massa, gewicht en zwaartekracht', 'gewichtloosheid'], 3: ['en FG onderscheiden'],
                      4: ['statische en dynamische wrijving', 'rollen en glijden', 'ABS'], 5: ['max = μ'], 6: ['veerkracht als vector', 'veerconstante betekent', 'k · Δl', 'tegen de uitrekking', 'Hooke']},
    'kernfysica.html': {1: ['foto-elektrisch', 'energie van een foton', 'model van Bohr', 'ook golven'],
                        3: ['massadefect', 'rustenergie berekenen', 'bindingsenergie', 'met een grafiek uitleggen dat kernen'], 10: ['natuurlijke en kunstmatige', 'bestraling en besmetting'],
                        11: ['geabsorbeerde', 'beschermt'], 12: ['ouderdom'], 13: ['kernfusie', 'rustenergie daalt', 'fusiereactor'], 14: ['samenleving']},
    'chemie-mengsels.html': {0: ['een zuivere stof en een mengsel', 'bestanddelen', 'homogeen'], 1: ['aggregatietoestand']},
    'chemie-stoffen.html': {0: ['in de chemie bestudeert', 'chemisch verschijnsel'], 1: ['gevarensymbool', 'H-zin', 'veilig']},
}
STOP = set('ik kan je de het een en van in op te voor met aan dat die dit is zijn wordt bij als of om tot uit naar door over ook hoe wat '
           'welke waarom wanneer deze weer geef noteer leg uitleggen noteren kunnen tekening tekenen gebruik formule '
           'omschrijf omschrijven beschrijf beschrijven geven weergeven concrete situaties situatie lichaam lichamen voorwerp voorwerpen bepaalde verschillende relatie'.split())


def tekst(x): return html.unescape(re.sub(r'<[^>]+>', '', x)).strip()
def toks(t): return {w[:6] for w in re.findall(r'[a-zà-ÿ]+', t.lower()) if len(w) >= 4 and w not in STOP}


IDF = {}


def zet_idf(teksten):
    import math
    IDF.clear(); n = len(teksten)
    for t in teksten:
        for w in toks(t): IDF[w] = IDF.get(w, 0) + 1
    for w in IDF: IDF[w] = math.log((n + 1) / (IDF[w] + 0.5))


def sim(a, b):
    A, B = toks(a), toks(b)
    if not A or not B: return 0.0
    g = lambda S: sum(IDF.get(w, 2.0) for w in S)
    return g(A & B) / max(1e-9, min(g(A), g(B)))


def cursusdoelen(cid):
    uit = []
    for p in PAG[cid]:
        s = open(os.path.join(ROOT, p + '.html'), encoding='utf-8').read()
        for m in re.finditer(r'<ul class="doelen">(.*?)</ul>', s, re.S):
            voor = re.sub(r'<[^>]+>', ' ', s[max(0, m.start() - 400):m.start()])
            if 'kan je' not in voor[-200:] and 'Lesdoelen' not in voor[-200:]: continue
            for x in re.findall(r'<li>(.*?)</li>', m.group(1), re.S):
                x = x.strip().rstrip(';.').strip()
                if x: uit.append((p, x))
    return uit


def zin(x):
    return 'Ik kan ' + x + '.'


def main(droog=False):
    rapport = []
    for cid, tools in JAAR.items():
        cd = cursusdoelen(cid)
        if not cd: continue
        zet_idf([tekst(c) for _, c in cd])
        # 1. koppelen: per tool, per groep, per lesdoel → index in cd
        G = {}                                  # tool → lijst van (match, span) per ul
        eigenaar = {}                           # cursusindex → (tool, groepindex)
        for t in tools:
            s = open(os.path.join(ROOT, t), encoding='utf-8').read()
            kand = [i for i in range(len(cd)) if cd[i][0] in TOOLPAG[t]]
            groepen = []; scores = []
            for m in re.finditer(UL, s, re.S):
                lis = re.findall(r'<li>(.*?)</li>', m.group(2), re.S)
                idx = []; sc_l = []
                for li in lis:
                    l = tekst(li)
                    if l.startswith('Ik kan '):
                        exact = [i for i, (_, c) in enumerate(cd) if tekst(zin(c)) == l]
                        if exact: idx.append(exact[0]); sc_l.append(9.0); continue
                    best = max(kand, key=lambda i: sim(l, tekst(cd[i][1])))
                    sc = sim(l, tekst(cd[best][1]))
                    if sc >= 0.22: idx.append(best); sc_l.append(sc)
                    else: rapport.append(f'{t}: valt weg ({sc:.2f}) {l[:90]}')
                groepen.append(idx)
                scores.append(sc_l)
            # uniek per tool: een cursuslesdoel staat in de groep waar het het best past
            beste = {}
            for g, (idx, scs) in enumerate(zip(groepen, scores)):
                for i, sc in zip(idx, scs):
                    if i not in beste or sc > beste[i][1]: beste[i] = (g, sc)
            uniek = [[i for i in idx if beste[i][0] == g] for g, idx in enumerate(groepen)]
            for g in range(len(uniek)):
                if not uniek[g] and groepen[g]: uniek[g] = [max(zip(groepen[g], scores[g]), key=lambda x: x[1])[0]]
            groepen = uniek
            for g, idx in enumerate(groepen):
                for i in idx: eigenaar.setdefault(i, (t, g))
            G[t] = groepen
        # 1b. handmatige correcties
        for t, ov in OVERRIDE.items():
            if t not in G: continue
            for g, stukjes in ov.items():
                gekozen = [i for i in range(len(cd)) if cd[i][0] in TOOLPAG[t] and any(x in re.sub(r'<[^>]+>', '', cd[i][1]) for x in stukjes)]
                if not gekozen: rapport.append(f'{t}: override {g} vindt niets'); continue
                for h in range(len(G[t])):
                    if h != g: G[t][h] = [i for i in G[t][h] if i not in gekozen]
                G[t][g] = gekozen
                for i in gekozen: eigenaar[i] = (t, g)
        # 2. cursuslesdoelen zonder koppeling: bij het vorige gekoppelde lesdoel van dezelfde pagina
        for i, (p, c) in enumerate(cd):
            if i in eigenaar: continue
            vorige = [j for j in range(i - 1, -1, -1) if cd[j][0] == p and j in eigenaar]
            volgende = [j for j in range(i + 1, len(cd)) if cd[j][0] == p and j in eigenaar]
            ref = vorige[0] if vorige else (volgende[0] if volgende else None)
            if ref is None:
                if any(p in TOOLPAG[t] for t in tools): rapport.append(f'{cid}: geen tool voor {tekst(c)[:80]} ({p})')
                continue
            t, g = eigenaar[ref]
            G[t][g].append(i); eigenaar[i] = (t, g)
        # 3. schrijven
        for t in tools:
            pad = os.path.join(ROOT, t); s = open(pad, encoding='utf-8').read()
            it = iter(G[t])

            def vervang(m):
                idx = next(it)
                if not idx: rapport.append(f'{t}: lege paragraaf, oude lesdoelen blijven'); return m.group(0)
                idx = sorted(set(idx), key=lambda i: (TOOLPAG[t].index(cd[i][0]) if cd[i][0] in TOOLPAG[t] else 99, i))
                return zonder_paginas(m.group(1)) + ''.join(f'<li>{zin(cd[i][1])}</li>' for i in idx) + m.group(3)
            s2 = zonder_paginas(re.sub(UL, vervang, s, flags=re.S))
            if s2 != s and not droog: open(pad, 'w', encoding='utf-8').write(s2)
            rapport.append(f'{t}: {sum(len(set(g)) for g in G[t])} lesdoelen in {len(G[t])} paragrafen')
    print('\n'.join(rapport))


if __name__ == '__main__':
    main('--droog' in sys.argv)
