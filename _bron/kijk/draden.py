"""Schakelschema's: draden moeten aansluiten op de componenten.
De oude schema's legden een witte 'maskerrechthoek' rond elk onderdeel, breder dan het onderdeel.
Daardoor leken weerstanden, lampjes en meters te zweven. Dit script verwijdert die maskers.
Onderdelen met een witte vulling (weerstand, lamp, meter) bedekken de draad zelf al.
Bij een batterij komt er enkel een smal wit stukje tussen de twee platen.
Gebruik: python3 _bron/kijk/draden.py bestand.html ..."""
import re, sys
MASK = re.compile(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" fill="#fff"/>(?=(<line|<rect|<circle)([^>]*))')
def fix(svg):
    def r(m):
        x, y, w, h = map(float, m.groups()[:4]); volgend = m.group(5)
        if w >= 300: return m.group(0)                       # achtergrond
        if volgend == '<line' and h >= 25 and w <= 24:       # batterij: wit tussen de platen
            cx, cy = x + w/2, y + h/2
            return f'<rect x="{cx-3:g}" y="{cy-3.5:g}" width="6" height="6" fill="#fff"/>'
        if volgend == '<circle' and ' r="3"' in m.group(6):  # schakelaar: wit tussen de contactpunten
            c = re.findall(r'<circle cx="([\d.]+)" cy="[\d.]+" r="3"', svg[m.end():m.end()+400])
            if len(c) >= 2:
                a, b = float(c[0]) + 3, float(c[1]) - 3
                return f'<rect x="{a:g}" y="{y:g}" width="{b-a:g}" height="{h:g}" fill="#fff"/>'
        return ''                                            # weerstand, lamp, meter
    return MASK.sub(r, svg)
if __name__ == '__main__':
    for f in sys.argv[1:]:
        s = open(f, encoding='utf-8').read(); n = len(MASK.findall(s))
        s2 = re.sub(r'<svg.*?</svg>', lambda m: fix(m.group(0)) if 'stroke="#1D2A36"' in m.group(0) else m.group(0), s, flags=re.S)
        open(f, 'w', encoding='utf-8').write(s2); print(f, 'maskers bekeken:', n)
