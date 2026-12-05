"""Interne links (naar pagina's van Leerplek wetenschappen) openen in hetzelfde tabblad, zodat de knop
Terug van de browser werkt. Externe links (http/https) blijven in een nieuw tabblad openen.
Werkt op alle .html-bestanden in de map, ook op links die JavaScript later opbouwt in index.html.
Mag meermaals lopen. Draai vóór lettertype.py."""
import re, glob, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TAG = re.compile(r'<a\b[^>]*>')

def tag(m):
    t = m.group(0)
    h = re.search(r'href="([^"]*)"', t)
    if not h or re.match(r'(https?:|mailto:)', h.group(1)) or '${' in h.group(1) and 'http' in h.group(1):
        return t
    return re.sub(r'\s+target="_blank"(\s+rel="noopener( noreferrer)?")?', '', t)

if __name__ == '__main__':
    n = 0
    for f in glob.glob(os.path.join(ROOT, '*.html')):
        s = open(f, encoding='utf-8').read()
        t = TAG.sub(tag, s)
        if t != s:
            open(f, 'w', encoding='utf-8').write(t); n += 1
    print('zelfde tabblad:', n, 'bestanden aangepast')
