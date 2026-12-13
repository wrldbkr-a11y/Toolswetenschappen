"""Schuine breukstreep in de tekst → echte horizontale breukstreep (richtlijn §6 en §11).

"m = F_z / g = 196 N / 9,81 N/kg" wordt  m = (F_z over g) = (196 N over 9,81 N/kg)
met <span class="fr"><span>teller</span><span>noemer</span></span>, zoals de rest van de cursus.

Alleen veilige gevallen: links een product van symbolen, getallen (met eenheid) of een groep
tussen haakjes, rechts één zo'n term, en aan beide kanten een duidelijke grens (=, →, begin van
de zin, leesteken). Twijfel ("log 0,53 / log 0,5", "2 / 8 / 1", "eierstok / teelbal", eenheden
als N/kg) blijft staan. Idempotent: een tweede keer draaien verandert niets.
Gebruik: python3 _bron/kijk/breuken_tekst.py [pagina's]   (standaard alle cursus-*.html)
Draai na de cursusbouw en de andere kijk-scripts, vóór lettertype.py.
"""
import glob, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹⁻'
GETAL = r'(?:\d{1,3}(?:[  ]\d{3})+(?:,\d+)?|\d+(?:,\d+)?)[²³]?'
MACHT = r'(?:\s·\s10[' + SUP + r']+)?'
EENH1 = r'(?:[kMGmμcnp]?(?:N|m|s|g|J|W|Wh|Pa|A|V|Ω|C|K|L|Hz|T|eV|Gy|Sv|mol|bar|h|min|u)|°C|%)(?:[²³]|⁻¹|⁻²|⁻³)?'
EENH = r'(?:\s' + EENH1 + r'(?:[·/](?:\(' + EENH1 + r'(?:·' + EENH1 + r')*\)|' + EENH1 + r'))*)?(?![A-Za-zà-ÿ])'
NUM = r'(?:' + GETAL + r')' + MACHT + EENH
LETTER = r'(?:Δ)?[A-Za-zρηλπθαβγδεσωΦφμΩ]'
SUB = r'(?:<sub>[^<]{1,20}</sub>|[₀-₉]+)'
SYM = r'\|?(?:<i>)?' + LETTER + SUB + r'?(?:</i>)?' + SUB + r'?\|?[²³]?(?![A-Za-zà-ÿ])'
HAAK = r'\((?:[^()<>]|<sub>[^<]*</sub>|<i>[^<]*</i>|\([^()]*\))*\)[²³]?'
TERM = r'(?:' + HAAK + r'|' + NUM + r'|' + SYM + r')'
KETTING = TERM + r'(?:\s·\s' + TERM + r')*'
LINKS = r'(^|[=→:;,+−≈.]\s|>\s?|\(|&emsp;|\b(?:want|dus|en|met|of)\s)'
OP = r'\s[/÷]\s'
RECHTS_NA = r'(?=$|\s[=→≈+−·]|&emsp;|\s?[),.;:]|<|\s(?!mol\b|bar\b|min\b)[a-zà-ÿ]{2,}|\s\()'
RX = re.compile(LINKS + r'(' + KETTING + r')' + OP + r'(' + TERM + r')' + RECHTS_NA)

BESCHERM = re.compile(r'<sup>.*?</sup>|<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<textarea.*?</textarea>'
                      r'|<span class="fr"><span>.*?</span><span>.*?</span></span>|<[a-z][^>]*\s[/÷]\s[^>]*>', re.S)


def zonder_haakjes(t):
    t = t.strip()
    if t.startswith('(') and t.endswith(')'):
        d = 0
        for i, c in enumerate(t):
            d += c == '('
            d -= c == ')'
            if d == 0 and i < len(t) - 1:
                return t
        return t[1:-1]
    return t


def zet_om(stuk):
    vorig = None
    while vorig != stuk:
        vorig = stuk
        stuk = RX.sub(lambda m: m.group(1) + '<span class="fr"><span>' + zonder_haakjes(m.group(2))
                      + '</span><span>' + zonder_haakjes(m.group(3)) + '</span></span>', stuk)
    return stuk


def verwerk(html):
    uit, pos, n = [], 0, 0
    for m in BESCHERM.finditer(html):
        voor = html[pos:m.start()]
        nieuw = zet_om(voor)
        n += nieuw.count('class="fr"') - voor.count('class="fr"')
        uit += [nieuw, m.group(0)]
        pos = m.end()
    voor = html[pos:]
    nieuw = zet_om(voor)
    n += nieuw.count('class="fr"') - voor.count('class="fr"')
    uit.append(nieuw)
    return ''.join(uit), n


if __name__ == '__main__':
    paginas = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'cursus-*.html')))
    totaal = 0
    for p in paginas:
        s = open(p, encoding='utf-8').read()
        t, n = verwerk(s)
        if n:
            open(p, 'w', encoding='utf-8').write(t)
            totaal += n
            print(f'{os.path.basename(p)}: {n}')
    print('breuken omgezet:', totaal)
