# Per hoofdstuk twee oefeningen "Waar of niet waar? Leg uit." (W1, W2) en één "Wat klopt niet in de verklaring?" (R1),
# bovenop de bestaande oefeningen (er gaat niets weg). Uitspraken op basis van typische misconcepties; de verklaring heeft één foute zin.
# Inhoud: waarfout_inhoud*.py (WF = {pagina: [(sectie-id, [oefeningen])]}). Idempotent.
# Draai na herhaling.py en ketting3.py, vóór oefenplan.py en lettertype.py:  python3 _bron/kijk/waarfout.py
import glob, importlib, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LIJN = '<p class="papier">.................................................................................................................................................</p>'


def W(items, besluit, vraag='Is de uitspraak waar of niet waar? Leg uit in één zin, met een vakwoord uit het hoofdstuk.'):
    return ('W', items, besluit, vraag)


def F(situatie, naam, zinnen, fout, waarom, juist, besluit):
    return ('R', situatie, naam, zinnen, fout, waarom, juist, besluit)


def oef_html(pag, nr, o):
    sleutel = f'opl_wf{nr.lower()}'
    if o[0] == 'W':
        _, items, besluit, vraag = o
        t = (vraag + '<ol class="deelvragen" type="a">' + ''.join(f'<li>{u}</li>' for u, _, _ in items) + '</ol>'
             + ''.join(LIJN.replace('">', f'">{chr(97 + i)} ', 1) for i in range(len(items))))
        st = ''.join(f'<li><span class="stap">{chr(97 + i)}</span> <b>{"Waar" if w else "Niet waar"}.</b> {x}</li>' for i, (_, w, x) in enumerate(items))
        titel = 'Waar of niet waar? Leg uit.'
    else:
        _, situatie, naam, zinnen, fout, waarom, juist, besluit = o
        t = (f'{situatie} {naam} legt uit:<ol class="deelvragen" type="1">' + ''.join(f'<li>{z}</li>' for z in zinnen) + '</ol>'
             '<p>Eén zin klopt niet. a) Welke zin? b) Leg uit waarom die zin niet klopt. c) Schrijf de zin juist.</p>'
             + LIJN.replace('">', '">a) Zin ', 1).replace('.' * 60, '', 1) + LIJN.replace('">', '">b) ', 1) + LIJN.replace('">', '">c) ', 1))
        st = (f'<li><span class="stap">a</span> Zin {fout + 1}: "{zinnen[fout]}"</li>'
              f'<li><span class="stap">b</span> {waarom}</li><li><span class="stap">c</span> {juist}</li>')
        titel = 'Wat klopt niet in de verklaring?'
    return (f'<div class="oef" data-vrij="{sleutel}">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n'
            f'  <div class="tekst">{t}</div>\n  <div class="onder" style="margin-top:8px"></div>\n'
            f'  <div class="redenering"><ol>{st}</ol><div class="besluit">{besluit}</div></div>\n</div>\n')


def invoegpunt(s, i, j):
    kand = [s.find(m, i, j) for m in ('<!--ketting3-oef-->', '<!--gem-->')]
    for kop in ('Uitdagingen</h3>', 'Extra oefenen</h3>', 'Gemengd</h3>'):   # 3ASO: vóór Extra oefenen (bij de basis)
        u = s.find(kop, i, j)
        if u > 0:
            k = s.rindex('<h3', i, u)
            if s[:k].endswith('<!--extrakop-->'): k -= len('<!--extrakop-->')
            kand.append(k)
    kand = [k for k in kand if k > 0]
    return min(kand) if kand else j


def laad():
    WF = {}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'waarfout_inhoud*.py'))):
        WF.update(importlib.import_module(os.path.basename(f)[:-3]).WF)
    return WF


if __name__ == '__main__':
    WF = laad(); n = 0
    for pag, secties in WF.items():
        pad = os.path.join(R, f'cursus-{pag}.html')
        s = open(pad, encoding='utf-8').read()
        s = re.sub(r'<!--waarfout-->.*?<!--/waarfout-->', '', s, flags=re.S)
        w = r_ = 0
        for sid, oefs in secties:
            sid, _, kop = sid.partition('>')     # 'oefeningen>Hoofdstuk 5': onder die h3, vóór de volgende h3
            m = re.search(r'<section[^>]*id="%s"[^>]*>' % sid, s); assert m, (pag, sid)
            i = m.start(); j = s.index('</section>', i)
            if kop:
                h = s.find(kop, i, j); assert h > 0, (pag, kop)
                i = s.index('</h3>', h)
                nxt = s.find('<h3', i, j)
                if nxt > 0: j = nxt
            blok = ''
            for o in oefs:
                if o[0] == 'W': w += 1; nr = f'W{w}'
                else: r_ += 1; nr = f'R{r_}'
                blok += oef_html(pag, nr, o); n += 1
            k = invoegpunt(s, i, j)
            s = s[:k] + '<!--waarfout-->' + blok + '<!--/waarfout-->' + s[k:]
        for sl in re.findall(r'data-vrij="(opl_wf[a-z0-9]+)"', s):
            if f'  {sl}:' not in s and '  samenvatting: false,' in s:
                s = s.replace('  samenvatting: false,', f'  {sl}: false,            // oplossing waar of niet waar / wat klopt niet\n  samenvatting: false,', 1)
        open(pad, 'w', encoding='utf-8').write(s)
    print('waar of niet waar / wat klopt niet:', n, 'oefeningen in', len(WF), "pagina's")
