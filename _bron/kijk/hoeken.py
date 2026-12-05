"""Hoeken in de optica schrijven als hoofdletter met een hoedje: Î (invalshoek), R̂ (weerkaatsingshoek), B̂ (brekingshoek),
Ĝ (grenshoek). Op de pagina Lichtbreking is r de brekingshoek (B̂); een weerkaatsingshoek staat daar in de bron al als R̂. Kleine letters blijven voor lichtstralen, hoofdletters voor hoeken en punten.
Werkt op de tekst (ook SVG-tekst) van de optica-cursuspagina's, niet op scripts of stijlen. Mag meermaals lopen.
Draai na herhaling.py/planning.py/aanvul_bio.py en vóór lettertype.py."""
import re, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAGINAS = {'cursus-weerkaatsing.html': 'R\u0302', 'cursus-lichtbreking.html': 'B\u0302'}
HOED = {'i': '\u00ce', 'r': 'R\u0302', 'g': '\u011c'}
TOKEN = re.compile(r'(?<![\w&;#\u0302])([irg])(?![\w\u0302])(?!\.\w)')

def tekst(t, r):
    return TOKEN.sub(lambda m: r if m.group(1) == 'r' else HOED[m.group(1)], t)

def verwerk(html, r='R\u0302'):
    delen = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', html, flags=re.S | re.I)
    return ''.join(d if d.startswith('<') else tekst(d, r) for d in delen)

if __name__ == '__main__':
    for p, r in PAGINAS.items():
        f = os.path.join(ROOT, p)
        s = open(f, encoding='utf-8').read()
        n = verwerk(s, r)
        if n != s: open(f, 'w', encoding='utf-8').write(n)
        print(p, len(TOKEN.findall(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)\b.*?</\1>', '', n, flags=re.S)))), 'kleine i/r/g over')
