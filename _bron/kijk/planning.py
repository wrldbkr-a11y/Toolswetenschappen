# Planningsvoorstel per hoofdstuk: welke oefeningen in de klas, welke thuis.
# Alleen zichtbaar in de leerkrachtversie (div.edi: online met ?leerkracht, in Word alleen met EDI=1).
# Uitvoeren na kijkvragen.py en rekenverwijzingen.py:  python3 _bron/kijk/planning.py
# Regels (een voorstel, geen verplichting):
#   - per hoofdstuk ongeveer de helft in de klas, op prioriteit: Van pijlen naar zinnen, de eerste teken- en rekenoefening,
#     redeneren (Juist of fout, Kan dit? ...), de tweede teken- en rekenoefening; daar is feedback nodig;
#   - thuis: oefeningen van een soort die al in de klas aan bod kwam, en eenvoudige oefeningen (omzetten, herkennen);
#   - uitdagingen: voor wie klaar is in de klas, of als extra thuis.
import glob, html as H, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OVERSLAAN = {'cursus-rekenen-redeneren.html', 'cursus-toelatingsexamen.html'}
REDENEER = ('pijlen naar zinnen', 'redeneren', 'juist of fout', 'kan dit', 'uitleggen', 'uitleg', 'verklaren', 'verklaar',
            'welke hoek', 'of niet', 'ja of nee', 'waarom', 'wat gebeurt er')
OEF = re.compile(r'<div class="oef" data-vrij="opl_(\w+)"[^>]*>\s*<div class="titel"><span class="nr">([^<]+)</span>(.*?)</div>(.*?)(?=<div class="oef" data-vrij=|</section>|<h3|\Z)', re.S)


def plat(s):
    return ' '.join(H.unescape(re.sub(r'<[^>]+>', ' ', s)).split())


def soort(titel, blok):
    t = titel.lower()
    if any(w in t for w in REDENEER): return 'redeneren'
    if 'tekenen' in t or 'constructie' in t or 'oplfig' in blok: return 'tekenen'
    tekst = plat(re.sub(r'<div class="redenering">.*', '', blok, flags=re.S))
    if t.startswith('rekenen') or re.search(r'\bBereken\b|\bbereken\b', tekst): return 'rekenen'
    return 'ander'


def voorstel(sec):
    """per hoofdstuk (h3) ongeveer de helft in de klas, gekozen op prioriteit; de rest thuis"""
    klas, thuis, uitd = [], [], []
    for groep in re.split(r'<h3\b', sec):
        items, teller = [], {'tekenen': 0, 'rekenen': 0}
        for _id, nr, titel, blok in OEF.findall(groep):
            nr = nr.strip(); titel = plat(titel)
            if nr.startswith('U'): uitd.append(nr); continue
            s = soort(titel, blok)
            if 'pijlen naar zinnen' in titel.lower(): prio = 5
            elif s in teller:
                teller[s] += 1; prio = {1: 4, 2: 2}.get(teller[s], 0)
            elif s == 'redeneren': prio = 3
            else: prio = 1
            items.append((nr, prio))
        if not items: continue
        k = max(min(2, len(items)), round(len(items) * 0.5))
        gekozen = {nr for nr, _ in sorted(items, key=lambda x: -x[1])[:k]}
        for nr, _ in items: (klas if nr in gekozen else thuis).append(nr)
    return klas, thuis, uitd


KAART = json.load(open(os.path.join(ROOT, '_bron/kijk/oefenplan_pagina.json'), encoding='utf-8'))


def uit_oefenplan(sec, kaart):
    """zelfde verdeling als het oefenplan (oefenplan.py): kern/klas, thuis, extra; uitdagingen apart"""
    klas, thuis, extra, uitd = [], [], [], []
    for _id, nr, titel, blok in OEF.findall(sec):
        nr = nr.strip(); lab = kaart.get(nr)
        if nr.startswith('U'): uitd.append(nr)
        elif lab in ('kern', 'klas') or nr.startswith('K'): klas.append(nr)
        elif lab == 'thuis': thuis.append(nr)
        elif lab == 'extra': extra.append(nr)
    later = [nr.strip() for _id, nr, _t, _b in OEF.findall(sec) if nr.strip()[0] == 'N' and not int(nr.strip()[1:]) % 2]
    return klas, thuis, extra, uitd, later


def kader(klas, thuis, uitd, extra=(), later=()):
    r = lambda l: ', '.join(l) if l else '–'
    s = ('<!--plan--><div class="edi"><div class="kop">Planningsvoorstel (alleen voor de leerkracht)</div>'
         f'<p><b>In de klas:</b> {r(klas)}. Een nieuw soort oefening (de eerste teken- en rekenoefeningen), redeneren en taal: daar is feedback nodig.</p>'
         f'<p><b>Thuis:</b> {r(thuis)}. Een soort oefening die al in de klas aan bod kwam, of eenvoudig oefenwerk.</p>')
    if extra: s += f'<p><b>Extra:</b> {r(extra)}. Voor wie klaar is, om te differentiëren of in de remediëring.</p>'
    if uitd: s += f'<p><b>Uitdagingen</b> ({r(uitd)}): voor wie klaar is in de klas, of als extra thuis.</p>'
    if later: s += f'<p><b>Later, alleen</b> ({r(later)}): een nieuwe situatie, enkele weken na dit hoofdstuk. Zo zie je of leerlingen het principe herkennen. Niet samen bespreken vóór ze zelf geprobeerd hebben.</p>'
    s += '<p style="font-size:.9em;color:#6b7280">Een voorstel: pas het aan aan het tempo van je klas.</p></div><!--/plan-->'
    return s


def verwerk(pad):
    s = open(pad, encoding='utf-8').read()
    s = re.sub(r'<!--plan-->.*?<!--/plan-->', '', s, flags=re.S)
    tot = [0, 0, 0]
    # elke oefeningensectie (ook oefeningen_dN: oefeningen na een hoofdstuk) krijgt een eigen voorstel; van achter naar voor invoegen
    for m in reversed(list(re.finditer(r'(<section[^>]*id="oefeningen(?:_d\d+)?"[^>]*>\s*<h2>.*?</h2>)(.*?)(?=<section|\Z)', s, re.S))):
        kaart = KAART.get(os.path.basename(pad)[:-5])
        if kaart: klas, thuis, extra, uitd, later = uit_oefenplan(m.group(2), kaart)
        else: (klas, thuis, uitd), extra = voorstel(m.group(2)), []; later = []
        if not klas and not thuis: continue
        s = s[:m.end(1)] + kader(klas, thuis, uitd, extra, later) + s[m.end(1):]
        tot = [tot[0] + len(klas), tot[1] + len(thuis), tot[2] + len(uitd)]
    if not any(tot): return None
    open(pad, 'w', encoding='utf-8').write(s)
    return tuple(tot)


if __name__ == '__main__':
    n = 0
    for pad in sorted(glob.glob(os.path.join(ROOT, 'cursus-*.html'))):
        if os.path.basename(pad) in OVERSLAAN: continue
        r = verwerk(pad)
        if r: n += 1; print(os.path.basename(pad), 'klas/thuis/uitd =', r)
    print('planning:', n, 'pagina\'s')
