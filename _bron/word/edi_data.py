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
    plan = PLAN.get(h['page'], {})
    soort = {'klas': [], 'thuis': [], 'toets': [], 'extra': [], 'basis': []}
    for n in nrs:
        p = plan.get(n.strip())
        if p: soort['klas' if p in ('kern', 'klas') else p].append(n.strip())
    return dict(nr=h['nr'], titel=h['titel'], doelen=doelen, cartoon=cartoon, delen=delen, oefenplan=soort)


if __name__ == '__main__':
    for naam, ids in BUNDELS.items():
        uit = []
        for i in ids:
            j = json.load(open(f'{WD}data/jaar_{i}.json', encoding='utf-8'))
            for t in j['themas']:
                uit.append(dict(vak=VAK[i] if len(ids) > 1 else '', nr=t['nr'], titel=t['titel'], hfd=[hoofdstuk(h) for h in t['hfd']]))
        json.dump(dict(naam=naam, themas=uit), open(f'{WD}edi/{naam}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(naam, sum(len(t['hfd']) for t in uit), 'hoofdstukken')
