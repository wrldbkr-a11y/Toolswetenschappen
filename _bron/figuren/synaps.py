"""Synaps in zijaanzicht (eigen tekening): links het axon met het eindknopje van neuron 1, in het midden de synaptische spleet,
rechts het volgende neuron met receptoren. Alle blaasjes liggen BINNEN het eindknopje; één blaasje smelt samen met het
membraan en laat neurotransmitter vrij in de spleet.
basis()       : vaste delen zonder blaasjes en neurotransmitter (voor de animatie in biologie-zenuwstelsel.html)
figuur(modus) : volledige figuur voor de cursus; modus 'labels' (namen), 'nummers' (1–4 voor de oefening) of 'geen'.
BLAASJES, RECEPTOREN: posities voor de animatie."""
import math

PRE, PRER = '#ead3e6', '#8e5a87'
POST, POSTR = '#d4e7f2', '#5f8eab'
NT, NTR = '#e07b1f', '#a8560f'
REC, RECR = '#2e7d8c', '#1f5a66'
INK = '#1D2A36'

KNOP = ('M0,150 L140,150 C172,150 186,80 252,78 C322,76 362,112 366,152 C370,190 370,228 365,262 '
        'C357,300 320,318 252,316 C186,314 170,212 140,210 L0,210 Z')
VOLGEND = 'M418,24 C402,120 402,262 418,356 L640,356 L640,24 Z'
BLAASJES = [(250, 138, 28), (226, 252, 26), (302, 206, 21), (186, 186, 14), (318, 124, 16), (310, 276, 15)]   # x, y, straal
RECEPTOREN_T = (0.18, 0.34, 0.5, 0.66, 0.82)


def _bez(t, a, b, c, d): return (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t ** 2 * c + t ** 3 * d


RECEPTOREN = [(round(_bez(t, 418, 402, 402, 418), 1), round(_bez(t, 24, 120, 262, 356), 1)) for t in RECEPTOREN_T]


def receptor(x, y):
    return (f'<path d="M{x + 4},{y - 11} C{x - 5},{y - 12} {x - 10},{y - 8} {x - 11},{y - 4} L{x - 3},{y - 2} L{x - 3},{y + 2} '
            f'L{x - 11},{y + 4} C{x - 10},{y + 8} {x - 5},{y + 12} {x + 4},{y + 11} Z" fill="{REC}" stroke="{RECR}" stroke-width="1.3"/>')


def blaasje(x, y, r, seed=0):
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{PRER}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r - 4}" fill="#f7eef5"/>'
    n = max(4, int(r * r / 40))
    for k in range(n):
        a = k * 2.399 + seed; rr = (r - 7) * math.sqrt((k + .5) / n)
        o += f'<circle cx="{x + rr * math.cos(a):.1f}" cy="{y + rr * math.sin(a):.1f}" r="2.6" fill="{NT}"/>'
    return o


def bliksem(x, y, s=1.0):
    p = [(0, -18), (9, -18), (4, -3), (11, -3), (-4, 18), (0, 3), (-7, 3)]
    d = 'M' + ' L'.join(f'{x + s * a:.1f},{y + s * b:.1f}' for a, b in p) + 'Z'
    return f'<path d="{d}" fill="#ffd23f" stroke="#b7791f" stroke-width="1.4" stroke-linejoin="round"/>'


def basis():
    o = f'<rect width="640" height="380" rx="16" fill="#f7f3ee"/>'
    o += f'<path d="{VOLGEND}" fill="{POST}" stroke="{POSTR}" stroke-width="3"/>'
    o += ''.join(receptor(x, y) for x, y in RECEPTOREN)
    o += f'<path d="{KNOP}" fill="{PRE}" stroke="{PRER}" stroke-width="3" stroke-linejoin="round"/>'
    o += f'<path d="M0,150 V210" stroke="{PRE}" stroke-width="4"/>'          # axon loopt links verder
    return o


def vrij():
    """blaasje dat samensmelt met het membraan + neurotransmitter in de spleet en op de receptoren"""
    o = (f'<path d="M367,170 C346,166 334,178 334,192 C334,206 346,218 367,214" fill="#f7eef5" stroke="{PRER}" stroke-width="2"/>'
         f'<path d="M366,173 C368,186 368,200 367,212" stroke="#f7f0f2" stroke-width="5"/>'                     # opening in het membraan
         f'<path d="M367,170 C371,168 374,166 376,164 M367,214 C371,216 374,218 376,220" fill="none" stroke="{PRER}" stroke-width="3" stroke-linecap="round"/>')
    for k, (dx, dy) in enumerate(((350, 184), (346, 198), (356, 206))):
        o += f'<circle cx="{dx}" cy="{dy}" r="2.6" fill="{NT}"/>'
    for (x, y) in ((376, 176), (382, 192), (377, 205), (388, 182), (392, 214), (384, 226), (380, 160), (394, 198), (386, 244), (378, 140)):
        o += f'<circle cx="{x}" cy="{y}" r="2.6" fill="{NT}"/>'
    for (x, y) in RECEPTOREN[1:4]:                                              # gebonden op een receptor
        o += f'<circle cx="{x - 6}" cy="{y}" r="2.6" fill="{NT}" stroke="{NTR}" stroke-width=".6"/>'
    return o


def lab(x, y, tx, ty, t, a='start', kl=INK):
    dx = 4 if a == 'start' else (-4 if a == 'end' else 0)
    ey = ty - 17 if a == 'middle' and ty > y else (ty + 6 if a == 'middle' else ty - 5)
    return (f'<path d="M{x} {y} L{tx} {ey}" stroke="{INK}" stroke-width="1.3"/><circle cx="{x}" cy="{y}" r="2.6" fill="{INK}"/>'
            f'<text x="{tx + dx}" y="{ty}" text-anchor="{a}" font-size="15" font-weight="700" fill="{kl}" paint-order="stroke" stroke="#f7f3ee" stroke-width="4">{t}</text>')


def nummer(x, y, tx, ty, n):
    return (f'<path d="M{x} {y} L{tx} {ty}" stroke="{INK}" stroke-width="1.3"/><circle cx="{x}" cy="{y}" r="2.6" fill="{INK}"/>'
            f'<circle cx="{tx}" cy="{ty}" r="13" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{tx}" y="{ty + 5}" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">{n}</text>')


# plaats van de vier namen die de leerling moet kunnen benoemen: (punt, tekstpositie, naam, anker)
VIER = [((252, 84), (170, 44), 'eindknopje', 'end'),
        ((388, 300), (388, 352), 'synaptische spleet', 'middle'),
        ((RECEPTOREN[3][0] + 2, RECEPTOREN[3][1]), (500, 300), 'receptor', 'start'),
        ((560, 200), (560, 200), 'volgend neuron', 'middle')]


def labels(modus='labels'):
    o = ''
    if modus != 'geen':
        o += lab(60, 150, 40, 120, 'axon', 'start') + lab(214, 264, 160, 345, 'blaasje met neurotransmitter', 'middle')
        o += lab(384, 160, 420, 14, 'neurotransmitter', 'middle') if False else lab(382, 152, 330, 28, 'neurotransmitter', 'middle')
    for i, ((x, y), (tx, ty), naam, a) in enumerate(VIER):
        if modus == 'labels':
            if naam == 'volgend neuron':
                o += f'<text x="{tx}" y="{ty + 50}" text-anchor="middle" font-size="16" font-weight="800" fill="{POSTR}">volgend neuron</text>'
            elif naam == 'synaptische spleet':
                o += (f'<path d="M{x} {y} L{tx} {ty - 18}" stroke="{INK}" stroke-width="1.3"/><circle cx="{x}" cy="{y}" r="2.6" fill="{INK}"/>'
                      f'<text x="{tx}" y="{ty - 2}" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}" paint-order="stroke" stroke="#f7f3ee" stroke-width="4">synaptische spleet</text>')
            else:
                o += lab(x, y, tx, ty, naam, a)
        elif modus == 'nummers':
            if naam == 'volgend neuron':
                o += nummer(560, 250, 560, 250, i + 1).split('</path>')[-1] if False else (
                    f'<circle cx="560" cy="250" r="13" fill="#fff" stroke="{INK}" stroke-width="2"/><text x="560" y="255" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">{i + 1}</text>')
            elif naam == 'synaptische spleet':
                o += nummer(x, y, tx, ty - 10, i + 1)
            else:
                o += nummer(x, y, tx + (14 if a == 'start' else -14), ty - 5, i + 1)
    return o


def figuur(modus='labels', breed=520):
    o = basis() + ''.join(blaasje(x, y, r, i) for i, (x, y, r) in enumerate(BLAASJES)) + vrij()
    o += bliksem(40, 180) + bliksem(95, 180) + bliksem(500, 120, .9) + bliksem(560, 120, .9) + labels(modus)
    return (f'<svg style="width:100%;max-width:{breed}px;height:auto" viewBox="0 0 640 380" role="img" aria-label="synaps" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="Inter,Atkinson Hyperlegible,sans-serif">{o}</svg>')


if __name__ == '__main__':
    for m in ('labels', 'nummers'):
        open(f'/tmp/synaps_{m}.svg', 'w').write(figuur(m, 640).replace('style="width:100%;max-width:640px;height:auto" ', 'width="640" height="380" '))
