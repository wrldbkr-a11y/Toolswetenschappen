"""Hoeken in de optica schrijven als hoofdletter met een hoedje: Î (invalshoek), R̂ (weerkaatsings- of brekingshoek),
Ĝ (grenshoek). Kleine letters blijven voor lichtstralen, hoofdletters voor hoeken en punten.
Werkt op de tekst (ook SVG-tekst) van de optica-cursuspagina's, niet op scripts of stijlen. Mag meermaals lopen.
Draai na herhaling.py/planning.py/aanvul_bio.py en vóór lettertype.py."""
import re, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAGINAS = ['cursus-weerkaatsing.html', 'cursus-lichtbreking.html']
HOED = {'i': 'Î', 'r': 'R̂', 'g': 'Ĝ'}
TOKEN = re.compile(r'(?<![\w&;#̂])([irg])(?![\ŵ])(?!\.\w)')

def tekst(t):
    return TOKEN.sub(lambda m: HOED[m.group(1)], t)

def verwerk(html):
    delen = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', html, flags=re.S | re.I)
    return ''.join(d if d.startswith('<') else tekst(d) for d in delen)

if __name__ == '__main__':
    for p in PAGINAS:
        f = os.path.join(ROOT, p)
        s = open(f, encoding='utf-8').read()
        n = verwerk(s)
        if n != s: open(f, 'w', encoding='utf-8').write(n)
        print(p, len(TOKEN.findall(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)\b.*?</\1>', '', n, flags=re.S)))), 'kleine i/r/g over')
