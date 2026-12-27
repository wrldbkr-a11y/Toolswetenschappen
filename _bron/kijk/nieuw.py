"""Nieuwe situaties (N1, N2 …): één principe in een situatie die nog niet in de cursus staat. Het niveau dat leerlingen op het proefwerk mogen verwachten.
N met een oneven nummer: in de klas, samen, met de vraag "Wat is hetzelfde, wat is anders?". N met een even nummer: alleen, enkele weken later.
Inhoud: nieuw_inhoud_nw.py, nieuw_inhoud_wet.py, nieuw_inhoud_aso.py. Vragen voor toets en proefwerk staan NIET in deze (openbare) repo.
Idempotent (<!--nieuw-->). Draai na waarfout.py en ketting3.py, en dan altijd: oefenplan.py, route.py, planning.py, benamingen.py."""
import os, re
from waarfout import invoegpunt
from nieuw_inhoud_nw import NW
from nieuw_inhoud_wet import WET
from nieuw_inhoud_aso import ASO
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NIEUW = {**NW, **WET, **ASO}
KOP = {'zwaartekracht-wrijving-veer': ['Hoofdstuk 4', 'Hoofdstuk 5', 'Hoofdstuk 6']}   # pagina's met meer hoofdstukken onder één h2

def doel_kaart(p):
    """lesdoel (vanaf 0) -> N met een even nummer, voor de route"""
    return {d - 1: f'N{2 * i}' for i, b in enumerate(NIEUW.get(p, []), 1) for d in b[1]}

def html(nr, t, bekend=None, verg=None):
    titel, op, stappen, besluit = t
    letters = all(re.match(r'[a-c]\) ', x) for x in stappen[:1])
    if bekend: op += f'<p><b>Vergelijk</b> met {bekend}. Wat is hetzelfde? Wat is anders?</p>'
    li, k = '', 0
    for x in stappen:
        if letters:
            m = re.match(r'([a-c])\) (.*)', x, re.S)
            if m: li += ('</li>' if li else '') + f'<li><span class="stap">{m[1]}</span> {m[2]}'
            else: li += ' ' + x
        else: k += 1; li += ('</li>' if li else '') + f'<li><span class="stap" style="display:none">{k}</span>{x}'
    li += '</li>' + (f'<li><span class="stap">Vergelijk</span> {verg}</li>' if bekend else '')
    return (f'<div class="oef" data-vrij="opl_{nr.lower()}">\n  <div class="titel"><span class="nr">{nr}</span>Nieuwe situatie · {titel}</div>\n'
            f'  <div class="tekst">{op}</div>\n  <div class="onder" style="margin-top:8px"></div>\n  <div class="redenering"><ol>{li}</ol><div class="besluit">{besluit}</div></div>\n</div>\n')

def main():
    n = 0
    for p, blokken in NIEUW.items():
        f = f'{R}/cursus-{p}.html'; s = oud = open(f, encoding='utf-8').read()
        s = re.sub(r'<!--nieuw-->.*?<!--/nieuw-->', '', s, flags=re.S)
        per = {}
        for i, (sid, doelen, bekend, verg, a, b) in enumerate(blokken):
            kop = KOP[p][i] if p in KOP else ''
            per.setdefault((sid, kop), []).append(html(f'N{2*i+1}', a, bekend, verg) + html(f'N{2*i+2}', b)); n += 2
        for (sid, kop), h in per.items():
            m = re.search(r'<section[^>]*id="%s"[^>]*>' % sid, s); assert m, (p, sid)
            i = m.start(); j = s.index('</section>', i)
            if kop:
                x = s.find(kop, i, j); assert x > 0, (p, kop)
                i = s.index('</h3>', x); nxt = s.find('<h3', i, j); j = nxt if nxt > 0 else j
            k = invoegpunt(s, i, j)
            s = s[:k] + '<!--nieuw-->' + ''.join(h) + '<!--/nieuw-->' + s[k:]
        for sl in re.findall(r'data-vrij="(opl_n\d+)"', s):
            if f'  {sl}:' not in s:
                assert '  samenvatting: false,' in s, p
                s = s.replace('  samenvatting: false,', f'  {sl}: false,            // oplossing nieuwe situatie\n  samenvatting: false,', 1)
        if s != oud: open(f, 'w', encoding='utf-8').write(s)
    print('nieuwe situaties:', n, 'in', len(NIEUW), "pagina's")
if __name__ == '__main__': main()
