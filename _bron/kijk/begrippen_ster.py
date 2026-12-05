"""Begrippenlijst achteraan elk hoofdstuk: ★ = precies kennen (definitie of formule uit een Ken dit-kader).
Zonder ster: begrijpen en gebruiken in je uitleg, in eigen woorden. Idempotent."""
import pathlib, re, html
REPO = pathlib.Path(__file__).resolve().parents[2]
UITLEG = '<p class="ster-uitleg"><b>★</b> = precies kennen: de definitie of de formule uit een <i>Ken dit</i>-kader. De andere begrippen begrijp je en gebruik je in je uitleg, in je eigen woorden. Van buiten leren hoeft niet.</p>'
LEEG = '<td class="papier">…………………………………</td>'
CSS = '<style id="papier-css">.papier{display:none}</style>'
def tekst(x): return html.unescape(re.sub(r'<[^>]+>', ' ', x))
def kern(term):
    t = re.sub(r'<sub>.*?</sub>|<sup>.*?</sup>', '', term)
    t = tekst(t).lower()
    t = re.sub(r'\([^)]*\)', ' ', t)
    w = t.split()
    while len(w) > 1 and (len(w[-1]) <= 3 or not w[-1].isalpha()): w.pop()   # symbool achteraan (F, Q, p₀, N …)
    t = ' '.join(w)
    return re.sub(r'\s+', ' ', t).strip(' ,;:')
n_pag = n_ster = n_tot = 0
for f in sorted(REPO.glob('cursus-*.html')):
    s = f.read_text(encoding='utf-8')
    if 'id="begrippen"' not in s: continue
    s = re.sub(r'<span class="ster">★ </span>', '', s); s = s.replace(UITLEG, '')
    kaders = re.findall(r'<div class="kader[^"]*"><div class="kop">Ken dit[^<]*</div>(.*?)</div>', s, re.S)
    vet = ' | '.join(tekst(' '.join(re.findall(r'<b>(.*?)</b>', k, re.S))).lower() for k in kaders)
    alles = ' | '.join(tekst(k).lower() for k in kaders)
    i = s.index('id="begrippen"'); j = s.find('</section>', i)
    sec = re.sub(r'<tr class="bkop">.*?</tr>', '', s[i:j]).replace(LEEG, '')
    def rij(m):
        global n_ster, n_tot
        th, td = m.group(2), m.group(3); n_tot += 1
        k = kern(th)
        formule = '=' in tekst(td) and re.search(r'<sub>|\b[A-Za-zρ]\b', th)
        ster = (k and len(k) > 2 and re.search(r'(^|[^a-zà-ÿ])' + re.escape(k) + r'([^a-zà-ÿ]|$)', alles)) or formule
        if ster: n_ster += 1; th = '<span class="ster">★ </span>' + th
        return m.group(1) + th + '</th><td>' + td + '</td>' + LEEG + '</tr>'
    sec2 = re.sub(r'(<tr><th[^>]*>)(.*?)</th><td>(.*?)</td></tr>', rij, sec, flags=re.S)
    KOP = '<tr class="bkop"><th style="text-align:left">Begrip</th><th style="text-align:left">Betekenis</th><th class="papier">In mijn eigen woorden</th></tr>'
    sec2 = sec2.replace(KOP, '')
    sec2 = re.sub(r'(<table[^>]*>)', r'\1' + KOP, sec2, count=1)
    sec2 = re.sub(r'(<h2>Begrippenlijst</h2>\s*(?:<p>[^<]*</p>)?)', r'\1' + UITLEG, sec2, count=1)
    s = s[:i] + sec2 + s[j:]
    if CSS not in s: s = s.replace('</head>', CSS + '</head>', 1)
    f.write_text(s, encoding='utf-8'); n_pag += 1
print(f'begrippen_ster: {n_pag} pagina\'s, {n_ster} van {n_tot} begrippen met ★')
