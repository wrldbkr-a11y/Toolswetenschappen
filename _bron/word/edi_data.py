"""Data voor het korte lesoverzicht (Breinproof_EDI_…docx), automatisch uit de cursuspagina's.
Gebruik: python3 edi_data.py → /home/claude/word/edi/<naam>.json (na bouw_jaar.py: data/jaar_<id>.json moet bestaan)."""
import json, re
from html import unescape
R = '/home/claude/toolswetenschappen/'
WD = '/home/claude/word/'
PLAN = json.load(open(R + '_bron/kijk/oefenplan_pagina.json', encoding='utf-8'))
BUNDELS = {'Fysica_3NW': ['fysica-3nw'], 'Fysica_4NW': ['fysica-4nw'], 'Fysica_5Wet': ['fysica-5wet'],
           'Natuurwetenschappen_3ASO': ['biologie-3aso', 'chemie-3aso', 'fysica-3aso']}
VAK = {'fysica-3nw': 'Fysica', 'fysica-4nw': 'Fysica', 'fysica-5wet': 'Fysica', 'biologie-3aso': 'Biologie', 'chemie-3aso': 'Chemie', 'fysica-3aso': 'Fysica'}


def tx(x):
    x = re.sub(r'<span class="fr"><span>(.*?)</span><span>(.*?)</span></span>', r'\1/\2', x, flags=re.S)
    x = re.sub(r'<sub>(.*?)</sub>', r'\1', x)
    return re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', x))).replace(' ,', ',').replace(' .', '.').strip()


def sectie(s, sid):
    m = re.search(r'<section[^>]*id="' + re.escape(sid) + r'"[^>]*>(.*?)</section>', s, re.S)
    return m.group(1) if m else ''


def _r(a, b, *x): return {str(n) for n in range(a, b + 1)} | set(x)
_KB, _ZW = 'cursus-krachten-beweging', 'cursus-zwaartekracht-wrijving-veer'
DEEL = {
    (_KB, 'Krachten'): _r(1, 15, 'W1', 'W2', 'R1', 'U1', 'U2', 'U3'),
    (_KB, 'Kracht en beweging'): _r(16, 26, 'K1', 'K2', 'K3', 'W3', 'W4', 'R2', 'N1', 'N2', 'N3', 'N4', 'U4'),
    (_ZW, 'Rekenen in de fysica'): _r(1, 10, 'W1', 'W2', 'R1'),
    (_ZW, 'Zwaartekracht'): _r(11, 19, 'W3', 'W4', 'R2', 'N1', 'N2'),
    (_ZW, 'Wrijvingskracht'): _r(20, 26, 'W5', 'W6', 'R3', 'N3', 'N4', 'U1', 'U2'),
    (_ZW, 'Veerkracht'): _r(27, 36, 'K1', 'K2', 'W7', 'W8', 'R4', 'N5', 'N6', 'U3'),
}


def hoofdstuk(h):
    s = open(R + h['page'] + '.html', encoding='utf-8').read()
    van, tot = h['van'], h['tot']
    ld = sectie(s, f'lesdoelen_d{van}') or (sectie(s, 'lesdoelen') if van == 1 else '')
    doelen = [tx(x).rstrip(';.') for x in re.findall(r'<li[^>]*>(.*?)</li>', (re.search(r'<ul class="doelen"[^>]*>(.*?)</ul>', ld, re.S) or re.match('()', '')).group(1) or '', re.S)]
    ct = sectie(s, f'cartoon_d{van}')
    m = re.search(r'class="vraag-groot"[^>]*>(.*?)</', ct, re.S)
    cartoon = tx(m.group(1)) if m else ''
    delen = []
    for d in range(van, tot + 1):
        b = sectie(s, f'deel{d}')
        if not b: continue
        t = re.search(r'<h2[^>]*>(.*?)</h2>', b, re.S)
        titel = tx(re.sub(r'<span class="nr">.*?</span>', '', t.group(1))) if t else ''
        check = None
        lis = []
        for kop in ('Einde', 'Tijdens', 'Start'):
            m = re.search(r'<h4>' + kop + r'[^<]*</h4>\s*<ol>(.*?)</ol>', b, re.S)
            if m: lis += re.findall(r'<li>(.*?)</li>', m.group(1), re.S)
        def g(li, c):
            mm = re.search(r'<span class="' + c + r'">(.*?)</span>', li, re.S)
            return tx(mm.group(1)) if mm else ''
        if lis:
            li = next((x for x in lis if 'class="fout"' in x), lis[0])
            check = dict(vraag=g(li, 'wb'), antw=g(li, 'antw').lstrip('→ ').strip(), fout=g(li, 'fout').strip('() ').replace('fout:', '').strip())
        lo = re.search(r'<b[^>]*>Let op\.</b>(.*?)</div>', b, re.S)
        lw = re.search(r'<div class="voorbeeld leefwereld"><div class="kop">[^<·]* · (.*?)</div><p><b>(.*?)</b>', b, re.S)
        delen.append(dict(titel=titel, check=check, letop=tx(lo.group(1)) if lo else '',
                          leefwereld=tx(lw.group(1)) if lw else ''))
    oef = sectie(s, f'oefeningen_d{tot}') or (sectie(s, 'oefeningen') if h.get('laatste') or 'oefeningen_d' not in s else '')
    nrs = re.findall(r'<span class="nr">([^<]+)</span>', oef)
    nieuw = []                                                    # nieuwe situaties: oneven samen in de klas, even alleen en later
    for m in re.finditer(r'<span class="nr">(N\d+)</span>(.*?)</div>(.*?)<div class="redenering">', oef, re.S):
        v = re.search(r'<b>Vergelijk</b>(.*?)</p>', m.group(3), re.S)
        nieuw.append(dict(nr=m.group(1), titel=re.sub(r'^Nieuwe situatie\s*·\s*', '', tx(m.group(2))), verg=('Vergelijk ' + tx(v.group(1))) if v else ''))
    plan = PLAN.get(h['page'], {})
    soort = {'klas': [], 'thuis': [], 'toets': [], 'extra': [], 'basis': []}
    for n in nrs:
        p = plan.get(n.strip())
        if p: soort['klas' if p in ('kern', 'klas') else p].append(n.strip())
    # meerdere hoofdstukken met één oefenreeks: elk hoofdstuk toont alleen zijn eigen oefeningen
    eigen = DEEL.get((h['page'], h['titel']))
    if eigen:
        hier = lambda n: n in eigen
        nieuw = [x for x in nieuw if hier(x['nr'])]
        soort = {k: [n for n in v if hier(n)] for k, v in soort.items()}
    return dict(nr=h['nr'], titel=h['titel'], doelen=doelen, cartoon=cartoon, delen=delen, nieuw=nieuw, oefenplan=soort)


if __name__ == '__main__':
    import os; os.makedirs(WD + 'edi', exist_ok=True)
    for naam, ids in BUNDELS.items():
        uit = []
        for i in ids:
            j = json.load(open(f'{WD}data/jaar_{i}.json', encoding='utf-8'))
            for t in j['themas']:
                uit.append(dict(vak=VAK[i] if len(ids) > 1 else '', nr=t['nr'], titel=t['titel'], hfd=[hoofdstuk(h) for h in t['hfd']]))
        json.dump(dict(naam=naam, themas=uit), open(f'{WD}edi/{naam}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(naam, sum(len(t['hfd']) for t in uit), 'hoofdstukken')
