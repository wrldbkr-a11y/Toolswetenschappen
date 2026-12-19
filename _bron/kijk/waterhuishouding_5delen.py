"""Waterhuishouding bij planten van 7 naar 5 delen (december 2026).
2 + 3 -> 2 Het blad en de huidmondjes; 4 + 5 -> 3 De stengel en de wortel; 6 -> 4; 7 -> 5.
Het tweede deel van een paar wordt een h3, zijn idee een gewone alinea; de twee Test jezelf worden er één (1 vraag uit elk).
Eenmalig: doet niets als er al 5 delen zijn."""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / 'cursus-waterhuishouding-planten.html'
PAREN = [(2, 3, 'Het blad en de huidmondjes'), (4, 5, 'De stengel en de wortel')]


def sectie(s, n):
    m = re.search(r'<section class="blok" id="deel%d"[^>]*>' % n, s)
    return m.start(), s.index('</section>', m.end()) + len('</section>')


def test_vraag(sec):
    m = re.search(r'<div class="denk testjezelf"[^>]*>.*?</div></div></div>\s*</div>', sec, re.S)
    v = re.search(r'<br>1\. (.*?)<br>', m.group(0)).group(1)
    a = re.search(r'<li><span class="stap">1</span> (.*?)</li>', m.group(0)).group(1)
    return m, v, a


def voeg_samen(s, a, b, titel):
    sa, ea = sectie(s, a)
    sb, eb = sectie(s, b)
    A, B = s[sa:ea], s[sb:eb]
    ma, va, aa = test_vraag(A)
    mb, vb, ab = test_vraag(B)
    A = A[:ma.start()] + A[ma.end():]
    A = re.sub(r'(<h2><span class="nr">\d+</span>)[^<]*(</h2>)', r'\g<1>' + titel + r'\2', A, count=1)
    A = A[:A.rindex('</section>')]
    B = re.sub(r'^<section[^>]*>\s*', '', B)
    B = re.sub(r'<h2><span class="nr">\d+</span>([^<]*)</h2>', r'<h3>\1</h3>', B, count=1)
    B = re.sub(r'<div class="idee"[^>]*><b[^>]*>Het idee\.</b> (.*?)</div>', r'<p>\1</p>', B, count=1)
    mb2 = re.search(r'<div class="denk testjezelf"[^>]*>.*?</div></div></div>\s*</div>', B, re.S)
    nieuw = mb2.group(0)
    nieuw = re.sub(r'<br>1\. .*?</p>', f'<br>1. {va}<br>2. {vb}</p>', nieuw, count=1, flags=re.S)
    nieuw = re.sub(r'<ol>.*?</ol>', f'<ol><li><span class="stap">1</span> {aa}</li><li><span class="stap">2</span> {ab}</li></ol>',
                   nieuw, count=1, flags=re.S)
    B = B[:mb2.start()] + nieuw + B[mb2.end():]
    return s[:sa] + A + B + s[eb:]


def main():
    s = P.read_text(encoding='utf-8')
    if s.count('<section class="blok" id="deel') != 7:
        print('waterhuishouding: al aangepast'); return
    for a, b, titel in reversed(PAREN):      # achteraan beginnen: posities blijven kloppen
        s = voeg_samen(s, a, b, titel)
    # hernummeren: ids, schakelaars en nummers
    ids = re.findall(r'<section class="blok" id="deel(\d)"', s)
    kaart = {old: str(i + 1) for i, old in enumerate(ids)}
    def zet(m):
        old = m.group(1)
        return f'<section class="blok" id="deel{kaart[old]}" data-vrij="deel{kaart[old]}">\n<h2><span class="nr">{kaart[old]}</span>'
    s = re.sub(r'<section class="blok" id="deel(\d)" data-vrij="deel\d">\s*<h2><span class="nr">\d</span>', zet, s)
    P.write_text(s, encoding='utf-8')
    print('waterhuishouding: 5 delen')


if __name__ == '__main__':
    main()
