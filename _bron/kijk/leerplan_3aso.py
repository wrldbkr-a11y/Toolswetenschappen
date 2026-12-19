"""Leerplan II-Nat'-d in de 3ASO-cursussen (beslist december 2026, zie het doc "Schrapvoorstel cursussen 3ASO").
Idempotent; draai na de bouwscripts en vóór oefenplan.py, planning.py, helder.py, doelen_uit_cursus.py en lettertype.py.

1. Lesdoelen volgen het handelingswerkwoord van het leerplandoel (DOELEN).
2. Oefeningen: eerst Basis (per lesdoel minstens één op het niveau van het werkwoord), daarna "Extra oefenen" (BASIS).
   Basisoefeningen krijgen opnieuw de nummers 1, 2, 3 …; extra oefeningen E1, E2 … (G, U en K houden hun naam).
   De sleutel voor de vrijgave van oplossingen (data-vrij) blijft dezelfde; het oude nummer staat in data-orig.
3. Wijzigingen in de inhoud (WIJZIG): schrappen wat niet in het leerplan staat, aanvullingen, nieuwe leerstof.
"""
import re, pathlib, html as H
R = pathlib.Path(__file__).resolve().parents[2]
import sys, importlib
_mod = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else 'leerplan_3aso_inhoud')
DOELEN, WIJZIG, NIEUW_OEF = _mod.DOELEN, _mod.WIJZIG, _mod.NIEUW_OEF
BASIS = getattr(_mod, 'BASIS', {})


def einde(s, i, tag='div'):
    """Index net na het element dat op positie i begint (geneste tags van dezelfde soort tellen mee)."""
    diepte, pat = 0, re.compile(r'<(/?)%s\b[^>]*>' % tag)
    for m in pat.finditer(s, i):
        diepte += -1 if m.group(1) else 1
        if diepte == 0:
            return m.end()
    raise ValueError('geen einde voor ' + tag)


def doelen(s, pagina):
    for sec, items in DOELEN.get(pagina, {}).items():
        m = re.search(r'(<section[^>]*id="%s"[^>]*>.*?<ul class="doelen"[^>]*>)(.*?)(</ul>)' % sec, s, re.S)
        if not m:
            print('  !! geen lesdoelen', pagina, sec); continue
        oud = re.findall(r'<li>(.*?)</li>', m.group(2), re.S)
        nieuw = []
        for i, it in enumerate(items):
            if it is None:
                nieuw.append(oud[i])
            else:
                nieuw.append(it)
        nieuw = [re.sub(r'[;.]\s*$', '', x) for x in nieuw]
        tekst = ''.join(f'<li>{x}{";" if k < len(nieuw) - 1 else "."}</li>' for k, x in enumerate(nieuw))
        s = s[:m.start(2)] + tekst + s[m.end(2):]
    return s


STIJL = ('<!--extrastijl--><style>.extra-kop{margin:28px 0 4px;padding-top:12px;border-top:1px dashed #cbd5e1;font-size:1.05em;color:#475569}'
         '.extra-uitleg{color:#64748b;font-size:.92em;margin:0 0 12px}</style><!--/extrastijl-->')
EXTRA_KOP = ('<!--extrakop--><h3 class="extra-kop">Extra oefenen</h3><p class="extra-uitleg">Vrijblijvend: voor wie meer wil oefenen '
             'of zich wil voorbereiden op de toets. De basisoefeningen hierboven volstaan om de lesdoelen te halen.</p><!--/extrakop-->')
OEF = re.compile(r'<div class="oef"[^>]*>')


def nr_van(blok):
    m = re.search(r'data-orig="([^"]+)"', blok[:300])
    if m: return m.group(1)
    m = re.search(r'<span class="nr">([^<]+)</span>', blok)
    return m.group(1).strip() if m else '?'


def oefeningen(s, pagina):
    if pagina not in BASIS: return s
    basis = set(BASIS[pagina])
    s = re.sub(r'<!--extrakop-->.*?<!--/extrakop-->', '', s, flags=re.S)
    eerste_keer = 'data-orig=' not in s
    secties = [m for m in re.finditer(r'<section[^>]*id="oefeningen[^"]*"[^>]*>', s)]
    # 1. per sectie herschikken
    uit, pos, alle = [], 0, []
    for sm in secties:
        a, b = sm.end(), einde(s, sm.start(), 'section') - len('</section>')
        binnen = s[a:b]
        blokken, p, kop = [], 0, None
        for m in OEF.finditer(binnen):
            if m.start() < p: continue
            e = einde(binnen, m.start())
            tussen = binnen[p:m.start()]
            if kop is None:
                kop = tussen
            elif tussen.strip():
                if re.search(r'(?i)uitdaging|uitdagingen', tussen) and not blokken[-1][1].count('Uitdaging'):
                    blokken.append(('tussen', tussen, None))
                else:
                    blokken[-1] = (blokken[-1][0], blokken[-1][1] + tussen, blokken[-1][2])
            blokken.append(('oef', binnen[m.start():e], nr_van(binnen[m.start():e])))
            p = e
        if kop is None:
            uit.append(s[pos:b]); pos = b; continue
        staart = binnen[p:]
        # 'tussen'-blokken horen bij de volgende oefening
        groepen, wacht = [], ''
        for soort, t, nr in blokken:
            if soort == 'tussen': wacht += t; continue
            groepen.append((nr, wacht + t)); wacht = ''
        b_lijst = [g for g in groepen if g[0] in basis]
        e_lijst = [g for g in groepen if g[0] not in basis]
        alle += [('b', g[0]) for g in b_lijst] + [('e', g[0]) for g in e_lijst]
        nieuw = kop + ''.join(t for _, t in b_lijst) + (EXTRA_KOP + ''.join(t for _, t in e_lijst) if e_lijst else '') + staart
        uit.append(s[pos:a] + nieuw); pos = b
    uit.append(s[pos:])
    s = ''.join(uit)
    # 2. nummeren
    kaart, nb, ne = {}, 0, 0
    for soort, nr in alle:
        if soort == 'b' and re.fullmatch(r'\d+|N\d+', nr):
            nb += 1; kaart[nr] = str(nb)
        elif soort == 'e' and re.fullmatch(r'\d+|N\d+', nr):
            ne += 1; kaart[nr] = f'E{ne}'
        else:
            kaart[nr] = nr

    def zet(m):
        blok = m.group(0)
        nr = nr_van(s[m.start():m.start() + 4000])
        if nr not in kaart:
            return blok                    # niet in een oefeningenblok (bv. voorkennis)
        if 'data-orig=' not in blok:
            blok = blok[:-1] + f' data-orig="{nr}">'
        soort = 'basis' if nr in basis else 'extra'
        blok = re.sub(r'\s*data-soort="[^"]*"', '', blok)
        return blok[:-1] + f' data-soort="{soort}">'
    s = OEF.sub(zet, s)

    out, p = [], 0
    for m in OEF.finditer(s):
        mo = re.search(r'data-orig="([^"]+)"', m.group(0))
        if not mo: continue
        orig = mo.group(1)
        e = einde(s, m.start())
        blok = re.sub(r'(<span class="nr">)[^<]*(</span>)', lambda x: x.group(1) + kaart.get(orig, orig) + x.group(2), s[m.start():e], count=1)
        out.append(s[p:m.start()] + blok); p = e
    out.append(s[p:]); s = ''.join(out)
    # 3. verwijzingen "oefening 4" (alleen de eerste keer: daarna staan ze al goed)
    if eerste_keer:
        s = re.sub(r'(oefening(?:en)?\s)(\d+)\b', lambda m: m.group(1) + kaart.get(m.group(2), m.group(2)), s)
    if '<!--extrastijl-->' not in s:
        s = s.replace('</head>', STIJL + '</head>', 1)
    return s


def wijzig(s, pagina):
    for item in WIJZIG.get(pagina, []):
        if callable(item):
            s = item(s); continue
        oud, nieuw = item
        if callable(oud):
            s = oud(s); continue
        if nieuw in s:
            continue                       # al gedaan
        if oud not in s:
            print('  !! niet gevonden in', pagina, ':', oud[:70]); continue
        s = s.replace(oud, nieuw, 1)
    return s


def nieuwe_oefeningen(s, pagina):
    for sleutel, na, blok in NIEUW_OEF.get(pagina, []):
        if f'data-vrij="opl_{sleutel}"' in s: continue
        m = re.search(r'<div class="oef"[^>]*data-orig="%s"[^>]*>' % re.escape(na), s) or \
            re.search(r'<div class="oef" data-vrij="opl_%s"[^>]*>' % re.escape(na), s)
        if not m:
            print('  !! anker niet gevonden', pagina, na); continue
        e = einde(s, m.start())
        s = s[:e] + '\n' + blok + s[e:]
    return s


def verwerk(pagina):
    p = R / f'{pagina}.html'
    s0 = s = p.read_text(encoding='utf-8')
    s = wijzig(s, pagina)
    s = nieuwe_oefeningen(s, pagina)
    s = doelen(s, pagina)
    s = oefeningen(s, pagina)
    if s != s0:
        p.write_text(s, encoding='utf-8')
        print('  aangepast', pagina)


if __name__ == '__main__':
    for pagina in sorted(set(DOELEN) | set(BASIS) | set(WIJZIG) | set(NIEUW_OEF)):
        verwerk(pagina)
