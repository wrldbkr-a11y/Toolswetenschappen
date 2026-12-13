"""Stappenplan "Een evenwijdige lijn tekenen met je geodriehoek" (eigen tekening van een geodriehoek, geen foto).
Methode: punt van de geodriehoek naar de lijn, een evenwijdig lijntje op de lijn, schuiven tot de lange zijde door het punt
gaat, dan langs de lange zijde tekenen. Afbeelding: ARISTO Geo Dreieck 1550 (Wikimedia Commons, publiek domein). Komt in cursus-krachten-beweging.html bij samenstellen (vóór de denkstappen)
en bij ontbinden (na "Zo ontbind je een kracht"), plus een korte verwijzing bij de eerste tekenoefening van elk.
Idempotent (markers <!--geo:...-->). Draai vóór lettertype.py."""
import math, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, 'cursus-krachten-beweging.html')
INK, GRIJS = '#1D2A36', '#64748b'
BLAUW, GROEN, ROOD = '#2563eb', '#059669', '#dc2626'


def pijl(x1, y1, x2, y2, kl, w=2.4):
    a = math.atan2(y2 - y1, x2 - x1); k = 11
    p1 = (x2 - k * math.cos(a - .38), y2 - k * math.sin(a - .38)); p2 = (x2 - k * math.cos(a + .38), y2 - k * math.sin(a + .38))
    return (f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{kl}" stroke-width="{w}"/>'
            f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{x2:.1f},{y2:.1f} L{p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{kl}" stroke-width="{w}" stroke-linejoin="round"/>')


def geo(xl, y, H=180, op=1.0, schim=False):
    """geodriehoek: lange zijde van (xl, y) tot (xl+H, y), top boven het midden"""
    xm, h = xl + H / 2, H / 2
    if schim:
        return f'<path d="M{xl},{y} L{xl + H},{y} L{xm},{y - h} Z" fill="none" stroke="{GRIJS}" stroke-width="1.3" stroke-dasharray="5 4"/>'
    o = f'<g opacity="{op}"><path d="M{xl},{y} L{xl + H},{y} L{xm},{y - h} Z" fill="#e6f1f8" fill-opacity=".7" stroke="#7a8b99" stroke-width="1.6" stroke-linejoin="round"/>'
    for i in range(-80, 81, 5):                                      # millimeterverdeling langs de lange zijde
        if abs(i) > H / 2 - 6: continue
        L = 9 if i % 25 == 0 else 5
        o += f'<path d="M{xm + i},{y} V{y - L}" stroke="#6b7c8a" stroke-width=".9"/>'
    o += f'<text x="{xm}" y="{y - 12}" text-anchor="middle" font-size="9" fill="#475569">0</text>'
    r1, r2 = 50, 60                                                  # gele gradenboog
    o += (f'<path d="M{xm - r2},{y - 2} A{r2},{r2} 0 0 1 {xm + r2},{y - 2} L{xm + r1},{y - 2} A{r1},{r1} 0 0 0 {xm - r1},{y - 2} Z" '
          f'fill="#f5c542" fill-opacity=".75" stroke="#b8902a" stroke-width=".8"/>')
    for k in range(1, 4):                                            # hulplijntjes evenwijdig met de lange zijde
        o += f'<path d="M{xm - 26},{y - 12 * k - 8} H{xm + 26}" stroke="#6b7c8a" stroke-width=".8"/>'
    o += f'<path d="M{xm},{y - 4} V{y - h + 14}" stroke="#6b7c8a" stroke-width=".8"/></g>'
    return o


def lat(x, y, lengte=270):
    """lat tegen de linkse korte zijde (die loopt van (x, y) schuin omhoog naar rechts onder 45°)"""
    o = f'<g transform="translate({x} {y}) rotate(-45)"><rect x="-30" y="-24" width="{lengte}" height="24" rx="3" fill="#f3e8d2" stroke="#a7834c" stroke-width="1.4"/>'
    for i in range(0, lengte - 40, 10):
        o += f'<path d="M{-20 + i},-24 V{-24 + (8 if i % 50 == 0 else 4)}" stroke="#a7834c" stroke-width=".8"/>'
    return o + '</g>'


GEO_PNG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'geodriehoek_aristo.png')
# ARISTO Geo Dreieck 1550 (Gargan, Wikimedia Commons, publiek domein): 500 x 254 px, lange zijde op y = 3,
# evenwijdige lijntjes om de 0,5 cm (1 cm = 30,7 px): 1 cm op y = 34, 2 cm op y = 64, 3 cm op y = 95.
BRON = 'Geodriehoek: ARISTO Geo Dreieck 1550, tekening van Gargan, Wikimedia Commons, publiek domein.'


def figuur(ontbinden=False):
    import base64
    b64 = base64.b64encode(open(GEO_PNG, 'rb').read()).decode()
    W, H = 920, 300
    k = 0.84                                   # schaal van de geodriehoek
    y1 = 150                                   # hoogte van F1 (of de gegeven richting)
    d = (95 - 3) * k                           # lijntje "3" ligt op F1: afstand van de lange zijde tot F1
    yk = y1 - d                                # hoogte van de kop van F2 (= lange zijde)
    O = (70, y1); kop2 = (O[0] + d / math.tan(math.radians(52)), yk)
    naam1, naam2 = ('richting 1', 'F') if ontbinden else ('F₁', 'F₂')
    kl2 = ROOD if ontbinden else GROEN
    titels = ['1  Lijntje op ' + naam1 + ', lange zijde door de kop van ' + naam2, '2  Teken de hulplijn langs de lange zijde']
    o = f'<rect width="{W}" height="{H}" fill="#fff"/>'
    for n in range(2):
        x0 = n * 470
        g = f'<g transform="translate({x0} 0)"><text x="10" y="24" font-size="15" font-weight="800" fill="{INK}">{titels[n]}</text>'
        if ontbinden:
            g += f'<path d="M{O[0] - 40},{O[1]} H{O[0] + 330}" stroke="{GRIJS}" stroke-width="1.8" stroke-dasharray="7 5"/>'
        else:
            g += pijl(O[0], O[1], O[0] + 270, O[1], BLAUW, 2.6)
        g += pijl(O[0], O[1], kop2[0], kop2[1], kl2, 2.6)
        g += f'<circle cx="{O[0]}" cy="{O[1]}" r="3.5" fill="{INK}"/><circle cx="{kop2[0]:.1f}" cy="{kop2[1]:.1f}" r="5" fill="none" stroke="{INK}" stroke-width="1.8"/>'
        g += f'<text x="{O[0] + 270}" y="{O[1] + 24}" text-anchor="end" font-size="15" font-weight="700" fill="{GRIJS if ontbinden else BLAUW}" font-style="italic">{naam1}</text>'
        g += f'<text x="{kop2[0] - 30:.1f}" y="{kop2[1] + 40:.1f}" text-anchor="end" font-size="15" font-weight="700" fill="{kl2}" font-style="italic">{naam2}</text>'
        xg = 30                                     # linkerhoek van de lange zijde
        if n == 0:
            g += f'<image href="data:image/png;base64,{b64}" x="{xg}" y="{yk - 3 * k:.1f}" width="{500 * k:.1f}" height="{254 * k:.1f}"/>'
            g += (f'<text x="{xg}" y="{yk - 12:.1f}" font-size="13" font-weight="700" fill="{ROOD}">lange zijde door de kop van {naam2}</text>'
                  f'<text x="{xg + 500 * k - 56:.1f}" y="{y1 - 6:.1f}" font-size="13" font-weight="700" fill="{ROOD}">lijntje 3</text>'
                  f'<text x="{xg + 500 * k - 56:.1f}" y="{y1 + 34:.1f}" font-size="13" font-weight="700" fill="{ROOD}">op {naam1}</text>')
        else:
            g += f'<path d="M{kop2[0] - 30:.1f},{yk:.1f} H{O[0] + 330}" stroke="{INK}" stroke-width="2" stroke-dasharray="9 6"/>'
            g += f'<text x="{O[0] + 330}" y="{yk - 10:.1f}" text-anchor="end" font-size="14" fill="{INK}">hulplijn, evenwijdig met {naam1}</text>'
        o += g + '</g>'
    return (f'<svg viewBox="0 0 {W} {H}" style="width:100%;max-width:760px;height:auto" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="Atkinson Hyperlegible,Verdana,sans-serif" role="img" aria-label="een evenwijdige lijn tekenen met een geodriehoek">{o}</svg>')


def kader(ontbinden):
    lijn, punt = ('een gegeven richting', 'de kop van F') if ontbinden else ('F₁', 'de kop van F₂')
    slot = ('Doe hetzelfde voor de andere richting. De componenten gaan van het aangrijpingspunt tot de snijpunten.' if ontbinden
            else 'Doe daarna hetzelfde door de kop van F₁, evenwijdig met F₂. De diagonaal van het parallellogram is F<sub>r</sub>.')
    return (f'<div class="kader"><div class="kop">Stappenplan · Een evenwijdige lijn tekenen met je geodriehoek</div>'
            f'<ol><li>Leg je geodriehoek met de <b>punt naar {lijn} toe</b>. Leg één van de <b>evenwijdige lijntjes</b> (1, 2 of 3 cm van de rand) precies op {lijn}.</li>'
            f'<li><b>Schuif</b> de geodriehoek: het lijntje blijft op {lijn} liggen. Stop als de <b>lange zijde</b> door {punt} gaat. Past het niet? Kies een ander lijntje.</li>'
            f'<li>Teken langs de lange zijde de <b>hulplijn</b> door {punt}. Die lijn is <b>evenwijdig</b> met {lijn}.</li></ol>'
            f'<p>{slot}</p><p style="font-size:.9em">Ligt {punt} verder dan 3 cm? Teken dan eerst een hulplijn op 3 cm en doe hetzelfde nog eens vanaf die hulplijn.</p></div>'
            f'<figure class="figuur vol">{figuur(ontbinden)}<figcaption>Zo teken je met je geodriehoek een evenwijdige lijn door een punt. <small>{BRON}</small></figcaption></figure>')


TIP = ('<p class="geotip" style="font-size:.93em;color:#475569;margin:6px 0">📐 <i>Evenwijdige hulplijnen teken je met je geodriehoek: '
       'zie het stappenplan bij {waar}.</i></p>')


def run():
    s = open(P, encoding='utf-8').read()
    s = re.sub(r'<!--geo:[a-z]+-->.*?<!--/geo-->', '', s, flags=re.S)
    a = s.index('<div class="kader"><div class="kop">Denkstappen · Krachten samenstellen met een parallellogram')
    s = s[:a] + '<!--geo:samen-->' + kader(False) + '<!--/geo-->' + s[a:]
    b = s.index('<p><b>Zo ontbind je een kracht.</b>'); b = s.index('</p>', b) + 4
    s = s[:b] + '<!--geo:ontb-->' + kader(True) + '<!--/geo-->' + s[b:]
    for titel, waar in (('Loodrechte krachten', 'krachten samenstellen'), ('Ontbinden langs schuine richtingen', 'krachten ontbinden')):
        t = s.index(f'</span>{titel}</div>')
        k = s.index('<div class="tekst">', t) + len('<div class="tekst">')
        s = s[:k] + '<!--geo:tip-->' + TIP.format(waar=waar) + '<!--/geo-->' + s[k:]
    open(P, 'w', encoding='utf-8').write(s)
    print('geodriehoek: ok')


if __name__ == '__main__':
    run()
