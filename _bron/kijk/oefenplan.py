"""Verdeelt de oefeningen van elk hoofdstuk over: in de klas (samen), thuis, toets/examen.
Regels (aan te passen in REGELS hieronder):
- basis: meerkeuzevragen (herkennen); toets/examen: gemengde oefeningen (G, 'Gemengd') en uitdagingen (U, 'Uitdaging');
- in de klas: per soort (Tekenen, Rekenen, Grafiek, Redeneren, ...) de eerste oefening, bij Tekenen de eerste twee;
- thuis: hoogstens 3;
- fysica 3NW, 4NW, 5Wet: in de klas de kern + hoogstens KLAS_EXTRA andere, de rest is extra (wie klaar is, remediëring).
Uitvoer: _bron/kijk/oefenplan.json met per sleutel (pagina[#sectie][|filter]) de drie lijsten."""
import re, json, pathlib, html as H
R = pathlib.Path(__file__).resolve().parents[2]
NTAG = {'krachten-beweging': ['traagheid', 'beweging'], 'zwaartekracht-wrijving-veer': ['massa en gewicht', 'wrijving', 'veer']}   # nieuwe situaties bij het juiste hoofdstuk (KW)
def oefeningen(pagina, sectie=None):
    h = (R / f'cursus-{pagina}.html').read_text(encoding='utf-8')
    if sectie:
        m = re.search(r'<section[^>]*id="%s"[^>]*>' % sectie, h); h = h[m.end():h.index('</section>', m.end())]
    out = []
    for m in re.finditer(r'<div class="oef"[^>]*>\s*<div class="titel"><span class="nr">([^<]+)</span>(.*?)</div>', h, re.S):
        nr = m.group(1).strip()
        titel = H.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
        if re.fullmatch(r'E\d+', nr) and not titel.startswith('Meerkeuze'): continue   # Extra oefenen: vrijblijvend
        if nr[0] == 'N' and pagina in NTAG: out.append((nr, 'Nieuwe situatie · ' + NTAG[pagina][(int(nr[1:]) - 1) // 2])); continue
        if re.fullmatch(r'[GUEKN]?\d+', nr): out.append((nr, H.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()))
        elif re.fullmatch(r'[WR]\d+', nr):          # waar of niet waar / wat klopt niet (waarfout.py): de tekst erbij, zodat KW het hoofdstuk vindt
            tk = re.search(r'<div class="tekst">(.*?)</div>', h[m.end():m.end() + 4000], re.S)
            out.append((nr, titel + ' · ' + H.unescape(re.sub(r'<[^>]+>', ' ', tk.group(1) if tk else ''))))
    return out
def soort(t):
    t = re.sub(r'^(Gemengd|Uitdaging)\s*·\s*', '', t)
    return t.split(':')[0].strip() if ':' in t else 'overig'
THUIS_MAX = 3   # hoogstens 3 oefeningen thuis per hoofdstuk: leerlingen moeten ook nog studeren
KLAS_EXTRA = 2  # fysica 3NW, 4NW, 5Wet (48 lesuren met buffer): in de klas de kern + hoogstens 2 andere; de rest is 'extra'
                # (voor wie klaar is, differentiatie, remediëring). None = alles in de klas (3ASO heeft al Basis / Extra oefenen).
MET_CAP = ('3NW', '4NW', '5Wet', '5LaWi')
# 5LaWi (III-NatS'-d, 1 lesuur per week, 23 lesuren met buffer): zelfde cursus als 5Wet (zie lawi.py). In de klas alleen de kern
# (KLAS_LAWI), thuis hoogstens THUIS_MAX (verdeel_lawi). Oefeningen bij leerstof die alleen voor 5Wet is, staan apart.
# Toetsplan 5LaWi (3 per semester): 1 Ladingen + Krachten tussen ladingen · 2 Elektrisch veld + Potentiaal · 3 Gemengde schakelingen ·
# 4 Magnetische verschijnselen + Kracht op een elektrische stroom · 5 Elektromagnetische inductie (kort) · 6 Atoommodel (deel 1) + Verval van kernen + Radioactiviteit.
KLAS_LAWI = 2   # 5LaWi: per hoofdstuk hoogstens 2 oefeningen in de klas (de eerste kernoefeningen); de rest thuis (hoogstens THUIS_MAX) of extra
ENKEL5WET = {'lorentzkracht': {'6'},
             'inductie': {'N1', 'N2', '1', '2', '3', '5', '6', '9', '10', 'W2', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'U1', 'U2', 'U3', 'U4'},
             'atoommodel': {'N1', 'N2', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', 'K1', 'U2'}}
EXTRA_LAWI = {'radioactiviteit': {'6'}}   # 5LaWi: rustenergie berekenen is daar geen doel; de effecten (11) en de veiligheid (12) wel

# Met de hand vastgelegd (gaat voor op de regels): pagina -> {oefening: 'klas' | 'thuis' | 'extra'}.
# Druk 4NW (december 2026): LPD 6F vraagt verklaren; rekenen en omvormen blijven (LPD 1F, samenhang wiskunde 'formules omvormen').
# Daarom elke keer één omvormoefening in de klas of thuis, en niet twee hydraulische berekeningen in de klas.
VAST = {'chemie-bindingen': {'2': 'klas', '4': 'extra', '7': 'klas', '8': 'extra', '9': 'thuis', '10': 'klas', '11': 'thuis'},   # inoefenen bindingen en naamgeving (december 2026)
        'druk-vaste-stoffen': {'3': 'thuis', '7': 'extra'},
        'schakelingen': {'4': 'klas', '5': 'thuis'},      # gemengde schakelingen (1K): iedereen oefent ze (screening december 2026)
        'weerkaatsing': {'9': 'extra', '10': 'extra'},     # gezichtsveld is uitbreiding: geen huiswerk
        'druk-vloeistoffen': {'3': 'klas', '8': 'thuis', '9': 'extra'},
        # werkwoorden.py (december 2026): deze oefeningen halen het handelingswerkwoord van het leerplandoel, dus iedereen maakt ze
        'stroomkring': {'13': 'klas', '14': 'klas'}, 'energie-systemen': {'16': 'klas'},
        'radioactiviteit': {'11': 'klas', '12': 'klas'}, 'lorentzkracht': {'11': 'klas'}, 'atoommodel': {'14': 'klas'}}

def verdeel(lijst, kaart=None, cap=None, nodig=(), vast=None):
    """toets/examen: meerkeuze, gemengd (G) en uitdagingen (U).
    thuis: hoogstens THUIS_MAX, telkens de laatste oefening van een soort (nooit de eerste van een soort).
    in de klas: al de rest, ook 'Van pijlen naar zinnen' (samen redeneren)."""
    volg = [nr for nr, _ in lijst]; _alle, _cap0 = lijst, cap
    nieuw = [nr for nr, _ in lijst if nr[0] == 'N']                # nieuwe situaties (nieuw.py): oneven samen in de klas, even alleen (voor toets en proefwerk)
    n_klas = [n for n in nieuw if int(n[1:]) % 2]; lijst = [x for x in lijst if x[0] not in nieuw]
    if cap and n_klas: cap = max(0, cap - 1)                          # in de plaats van een routineoefening, niet erbovenop
    wr = [nr for nr, _ in lijst if re.fullmatch(r'[WR]\d+', nr)]   # waar of niet waar / wat klopt niet: de eerste W en de R in de klas,
    lijst = [x for x in lijst if x[0] not in wr]                       # de tweede W voor toets en examen (zelfde soort vraag)
    wr_klas = [n for n in wr if n.startswith('W')][:1]                 # W1: kort, in de klas (± 5 min)
    wr_thuis = [n for n in wr if n.startswith('R')]                     # R: verklaren op papier, thuis (oplossing online)
    toets = [nr for nr, t in lijst if t.startswith('Meerkeuze') or re.match(r'[GU]\d', nr) and not t.startswith('Van pijlen') or t.startswith(('Gemengd', 'Uitdaging'))]
    nodig = set(nodig) | {nr for nr, _ in lijst if nr.startswith('K')}   # ketting-oefeningen: altijd in de klas (verklaren leer je samen)
    rest = [(nr, t) for nr, t in lijst if nr not in toets]
    mk = {nr for nr, t in lijst if t.startswith('Meerkeuze')}           # meerkeuze = basis (herkennen, snelle zelftest), niet het niveau van de toets
    per = {}
    for nr, t in rest:
        if not t.startswith('Van pijlen') and not nr.startswith('K'): per.setdefault(soort(t), []).append(nr)
    kand = [v[-1] for v in per.values() if len(v) > 1]               # laatste van elke soort met meer dan 1 oefening
    if len(kand) < THUIS_MAX:                                          # aanvullen met andere niet-eerste oefeningen, de laatste eerst
        extra = [nr for v in per.values() for nr in reversed(v[1:-1])]
        kand += extra[:THUIS_MAX - len(kand)]
    thuis = [nr for nr, _ in rest if nr in kand[:THUIS_MAX]]
    klas = [nr for nr, _ in rest if nr not in thuis]
    # kern: wat je zeker in de klas doet als er weinig tijd is: de eerste oefening van elke soort (bij tekenen de eerste twee)
    kern, gezien = set(), {}
    for nr, t in rest:
        if nr in thuis or t.startswith('Van pijlen'): continue
        so = soort(t); n = gezien.get(so, 0); gezien[so] = n + 1
        if n < (2 if so.startswith(('Tekenen', 'Constructie')) else 1): kern.add(nr)
    for nr in klas:                                   # minstens 3 kernoefeningen per hoofdstuk
        if len(kern) >= 3: break
        if nr not in kern and not any(nr == x and t.startswith('Van pijlen') for x, t in rest): kern.add(nr)
    extra = []
    if cap is not None:                                # middenweg: kern + hoogstens cap andere, op prioriteit (taal en redeneren eerst)
        tel, prio = {}, {}
        for nr, t in rest:
            if nr not in klas or nr in kern or nr in nodig: continue
            so = soort(t); tel[so] = tel.get(so, 0) + 1; tl = t.lower()
            prio[nr] = 5 if tl.startswith('van pijlen') else 4 if any(w in tl for w in ('redeneren', 'uitleg', 'verklaar', 'juist of fout', 'kan dit', 'waarom')) else 3 if tel[so] == 1 else 1
        houd = set(sorted(prio, key=lambda n: -prio[n])[:cap])
        houd |= {nr for nr, t in rest if re.match(r'(Redeneren|Hoeveel keer|Wat verandert|Juist of fout|Kan dit)', t)}   # redeneren met formules: nooit extra
        extra = [nr for nr in klas if nr not in kern and nr not in houd and nr not in nodig]
        klas = [nr for nr in klas if nr not in extra]
    if wr_thuis:                                       # de R neemt een thuisplaats in; wat wegvalt, wordt extra (of klas zonder cap)
        plaats = max(0, THUIS_MAX - len(wr_thuis))
        orde = [n for n in thuis if n in nodig] + [n for n in thuis if n not in nodig]   # wat een lesdoel nodig heeft, blijft thuis
        houd_t = set(orde[:plaats]); weg = [n for n in thuis if n not in houd_t]
        thuis = wr_thuis + [n for n in thuis if n in houd_t]
        if cap is None: klas += weg
        else:
            klas += [n for n in weg if n in nodig]; extra += [n for n in weg if n not in nodig]
    if n_klas:                                                    # per nieuwe situatie in de klas gaat één gewone oefening naar extra: geen extra lestijd
        zonder = {}; verdeel(lijst + [(n, t) for n, t in _alle if n in wr], zonder, _cap0, nodig, None)
        teveel = len([n for n in klas if n[0] not in 'KW']) + len(n_klas) - len([n for n, l in zonder.items() if l in ('kern', 'klas') and n[0] not in 'KW'])
        mag = [nr for nr, t in reversed(rest) if nr in klas and nr not in nodig and not t.startswith('Van pijlen') and nr not in (vast or {})]
        mag = [n for n in mag if n not in kern] + [n for n in mag if n in kern]              # eerst wat geen kernoefening is
        ruil = mag[:max(0, min(teveel, len([n for n in klas if n[0] not in 'KW']) - 2))]      # minstens 2 gewone oefeningen blijven in de klas
        kern -= set(ruil)
        klas = [nr for nr in klas if nr not in ruil]; extra += ruil
    klas += wr_klas + n_klas; toets += [n for n in nieuw if n not in n_klas]; toets += [n for n in wr if n not in wr_klas and n not in wr_thuis]
    if vast:
        for nr, lab in vast.items():
            if nr not in volg: continue
            for l in (klas, thuis, extra, toets):
                if nr in l: l.remove(nr)
            kern.discard(nr)
            {'klas': klas, 'thuis': thuis, 'extra': extra}[lab].append(nr)
        o = lambda l: sorted(l, key=lambda n: (n[0] in 'KWN', volg.index(n)))
        klas, thuis, extra = o(klas), o(thuis), o(extra)
    if kaart is not None:
        for nr in klas: kaart[nr] = 'kern' if nr in kern else 'klas'
        for nr in extra: kaart[nr] = 'extra'
        for nr in thuis: kaart[nr] = 'thuis'
        for nr in toets: kaart[nr] = 'basis' if nr in mk else 'toets'
    f = lambda l: ', '.join(l)
    return ', '.join(f'**{nr}**' if nr in kern else nr for nr in klas), f(thuis), f([n for n in toets if n not in mk]) + (f' · basis (meerkeuze): {f([n for n in volg if n in mk])}' if mk else '') + (f' · extra: {f(extra)}' if extra else '')
KW = {  # titels splitsen als één pagina twee hoofdstukken bevat
 'h3beweging': r'(?i)traagheid|beweg|snelheid|bus|tram|puck|remt|vertrekt|stilstand|parachute|^Sorteren',
 'rekenen': r'(?i)eenhe|beduidend|notatie|omzet|aflez|meet|voorvoegsel|machten|weegschaal',
 'wrijving': r'(?i)wrijving|statisch|dynamisch|ABS|aquaplan|µ',
 'veer': r'(?i)veer|^Zelfde principe|^Sorteren',   # de transferlijn evenredigheid gebruikt veren: na hoofdstuk 6
}
def kies(lijst, flt):
    if not flt: return lijst
    mc = flt.endswith('*'); flt = flt.rstrip('*')      # '*' = dit hoofdstuk krijgt de meerkeuzevragen van de pagina
    neg = flt.startswith('!'); flt = flt.lstrip('!')
    pats = [KW[x] for x in flt.split('+')]
    hit = lambda t: any(re.search(p, t) for p in pats)
    return [x for x in lijst if (x[1].startswith('Meerkeuze') and mc) or (not x[1].startswith('Meerkeuze') and (not hit(x[1])) == neg)]
BRON = {
 '3NW': {'T1 H1': [('zien-door-licht',)], 'T1 H2': [('weerkaatsing',)], 'T1 H3': [('lichtbreking',)], 'T1 H4': [('lenzen',)],
         'T2 H2': [('krachten-beweging', None, '!h3beweging')], 'T2 H3': [('krachten-beweging', None, 'h3beweging*')],
         'T2 H1': [('zwaartekracht-wrijving-veer', None, 'rekenen')], 'T2 H4': [('zwaartekracht-wrijving-veer', None, '!rekenen+wrijving+veer')],
         'T2 H5': [('zwaartekracht-wrijving-veer', None, 'wrijving')], 'T2 H6': [('zwaartekracht-wrijving-veer', None, 'veer*')],
         'T2 H7': [('krachtmoment',)], 'T3 H2': [('snelheid',)]},
 '4NW': {'T1 H1': [('druk-vaste-stoffen',)], 'T1 H2': [('druk-gassen',)], 'T1 H3': [('druk-vloeistoffen',)], 'T1 H4': [('archimedes',)],
         'T2 H1': [('energie-systemen',)], 'T2 H2': [('arbeid-vermogen',)], 'T2 H3': [('energie-behoud',)],
         'T5 H1': [('warmte',)], 'T5 H2': [('faseovergangen',)], 'T5 H3': [('gaswetten',)],
         'T3 H2': [('lading-stroom',)], 'T3 H3': [('stroomkring',)], 'T3 H4': [('schakelingen-4nw',)]},
 '5Wet': {'T1 H1': [('ladingen',)], 'T1 H2': [('coulomb',)], 'T1 H3': [('elektrisch-veld',)], 'T1 H4': [('potentiaal',)], 'T2 H3': [('schakelingen',)],
          'T3 H1': [('magnetisme',)], 'T3 H2': [('lorentzkracht',)], 'T3 H3': [('inductie',)], 'T4 H1': [('atoommodel',)], 'T4 H2': [('kernverval',)], 'T4 H3': [('radioactiviteit',)]},
 '3ASO1': {'Biologie T1 H1': [('waterhuishouding-planten',)], 'Biologie T1 H2': [('homeostase',)], 'Biologie T2 H1-H2': [('receptoren',)],
           'Biologie T2 H3-H4': [('oog',), ('receptoren-organismen',)], 'Biologie T3 H1-H2': [('reageren',), ('spieren',)], 'Biologie T3 H3-H4': [('klieren',)],
           'Biologie T4 H3': [('zenuwstelsel',)], 'Biologie T4 H5': [('coordinatie',)],
           'Chemie T1 H1': [('chemie-wetenschap',)], 'Chemie T1 H2': [('chemie-mengsels',)], 'Chemie T1 H3': [('chemie-scheidingstechnieken',)],
           'Chemie T2 H1-H2': [('chemie-atomen-elementen',), ('chemie-atoombouw',)], 'Chemie T2 H2-H3': [('chemie-pse',)], 'Chemie T2 H4': [('chemie-ionvorming',)],
           'Chemie T3 H1': [('chemie-samenstelling',)], 'Chemie T3 H2': [('chemie-bindingen',)], 'Chemie T4 H1': [('chemie-reactiewetten',)], 'Chemie T4 H2': [('chemie-energie',)],
           'Fysica T1 H1': [('krachten-3aso', 'oefeningen_d1')], 'Fysica T1 H2': [('krachten-3aso', 'oefeningen_d3')], 'Fysica T1 H3': [('krachten-3aso', 'oefeningen_d6')],
           'Fysica T1 H4': [('krachten-3aso', 'oefeningen_d9')], 'Fysica T1 H5': [('krachten-3aso', 'oefeningen_d10'), ('krachten-3aso', 'oefeningen')],
           'Fysica T2 H2': [('snelheid-3aso', 'oefeningen_d2'), ('snelheid-3aso', 'oefeningen_d5'), ('snelheid-3aso', 'oefeningen')]},
}
BRON['5LaWi'] = {k: v for k, v in BRON['5Wet'].items() if k != 'T4 H1'}
BRON['5LaWi']['T4 H2'] = [('atoommodel',), ('kernverval',)]
def verdeel_lawi(lijst, kaart, nodig=()):
    """5LaWi: 1 lesuur per week. Klas: de eerste KLAS_LAWI kernoefeningen. Thuis: hoogstens THUIS_MAX, eerst wat een lesdoel nodig heeft,
    dan de ketting-oefening, de tweede kernoefening en wat 5Wet thuis maakt. Toets/examen zoals 5Wet. De rest is extra."""
    tmp = {}; verdeel(lijst, tmp, 0)
    volg = [nr for nr, _ in lijst]
    kern = [n for n in volg if tmp.get(n) == 'kern' and not n.startswith('K')]
    n1 = [n for n in volg if n[0] == 'N' and int(n[1:]) % 2][:1]              # de nieuwe situatie N1 altijd samen in de klas
    klas = kern[:KLAS_LAWI - len(n1)] + n1
    pool = [n for n in volg if tmp.get(n) in ('kern', 'klas', 'thuis', 'extra') and n not in klas]
    orde = [n for n in pool if n in nodig] + [n for n in pool if n[0] == 'K'] + [n for n in kern[:KLAS_LAWI] if n in pool] + [n for n in pool if tmp.get(n) == 'thuis'] + pool
    thuis = list(dict.fromkeys(orde))[:THUIS_MAX]
    toets = [n for n in volg if tmp.get(n) in ('toets', 'basis')]; mk = [n for n in volg if tmp.get(n) == 'basis']
    extra = [n for n in pool if n not in thuis]
    for n in klas: kaart[n] = 'kern'
    for n in thuis: kaart[n] = 'thuis'
    for n in extra: kaart[n] = 'extra'
    for n in toets: kaart[n] = tmp[n]
    srt = lambda l: [n for n in volg if n in l]
    f = lambda l: ', '.join(srt(l))
    return f(klas), f(thuis), f([n for n in toets if n not in mk]) + (f' · basis (meerkeuze): {f([n for n in volg if n in mk])}' if mk else '') + (f' · extra: {f(extra)}' if extra else '')
KAART = {}
KAART_LAWI, NODIG_LAWI = {}, {}   # 5LaWi: eigen labels (niet weggeschreven) en eigen 'terug naar de klas'
NODIG = {}   # oefeningen die in de klas moeten blijven: anders heeft een lesdoel geen oefening meer buiten 'extra'
def lesdoelen_check(kaart_bron=None, nodig=None, groep=None, overslaan=None):
    """per lesdoel (remediering/perdoel.py) minstens één oefening in de klas of thuis; anders de eerste 'extra' terug naar de klas"""
    ns = {}; exec(open(R / '_bron/remediering/perdoel.py', encoding='utf-8').read(), ns)
    rem = (R / 'remediering.html').read_text(encoding='utf-8')
    kaarten = json.loads(re.search(r'const KAARTEN = (\[.*?\]);\n', rem, re.S).group(1))
    n = 0
    kaart_bron = KAART if kaart_bron is None else kaart_bron
    nodig = NODIG if nodig is None else nodig
    for k in kaarten:
        if groep and k['groep'] != groep: continue
        pag = k['cursus'].replace('.html', ''); kaart = kaart_bron.get(pag, {})
        for i, rij in enumerate(ns['MAP'].get(k['id'], [])):
            if overslaan and i in overslaan.get(pag[7:], ()): continue
            nrs = [x[1:] for x in rij.split() if x.startswith('o')]
            lab = [kaart.get(x) for x in nrs]
            if 'extra' in lab and not any(l in ('kern', 'klas', 'thuis') for l in lab):
                nodig.setdefault(pag, set()).add(nrs[lab.index('extra')]); n += 1
    return n
def plan():
    uit = {}
    for klas, d in BRON.items():
        for sleutel, bronnen in d.items():
            delen = []
            for b in bronnen:
                p, sec, flt = (list(b) + [None, None])[:3]
                lijst = kies(oefeningen(p, sec), flt)
                if klas == '5LaWi':     # eigen plan, schrijft niet in KAART (de labels in de cursus volgen 5Wet)
                    weg = [nr for nr, _ in lijst if nr in ENKEL5WET.get(p, ())]
                    k, t, s = verdeel_lawi([x for x in lijst if x[0] not in weg], KAART_LAWI.setdefault('cursus-' + p, {}), set(NODIG_LAWI.get('cursus-' + p, ())) - EXTRA_LAWI.get(p, set()))
                    if weg: s += f' · alleen 5Wet: {", ".join(weg)}'
                else:
                    k, t, s = verdeel(lijst, KAART.setdefault('cursus-' + p, {}), KLAS_EXTRA if klas in MET_CAP else None, NODIG.get('cursus-' + p, ()), VAST.get(p))
                pre = '' if len(bronnen) == 1 or sec else p.replace('chemie-', '').replace('-', ' ') + ': '
                delen.append((pre, k, t, s))
            uit[f'{klas}|{sleutel}'] = ['; '.join(pre + x for pre, *xs in delen for x in [xs[i]] if x) for i in range(3)]
    return uit
if __name__ == '__main__':
    plan(); n = lesdoelen_check()
    ns2 = {'__file__': str(R / '_bron/kijk/lawi.py')}; exec(open(R / '_bron/kijk/lawi.py', encoding='utf-8').read().split("if __name__")[0], ns2)
    n2 = lesdoelen_check(KAART_LAWI, NODIG_LAWI, 'Fysica 5de jaar', {k: set(v[0]) for k, v in ns2['LAWI'].items()})
    KAART.clear(); KAART_LAWI.clear(); p = plan()
    for _ in range(6):                                            # het ruilen voor nieuwe situaties mag geen lesdoel zonder oefening laten
        voor = {k: set(v) for k, v in NODIG.items()}; lesdoelen_check()
        if voor == NODIG: break
        KAART.clear(); KAART_LAWI.clear(); p = plan()
    print('5LaWi: lesdoelen die een oefening in de klas terugkregen:', n2)
    print('lesdoelen die een oefening in de klas terugkregen:', n)
    (R / '_bron/kijk/oefenplan_pagina.json').write_text(json.dumps(KAART, ensure_ascii=False, indent=0), encoding='utf-8'); (R / '_bron/kijk/oefenplan.json').write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding='utf-8')
    for k, v in p.items(): print(k, '|', v)
