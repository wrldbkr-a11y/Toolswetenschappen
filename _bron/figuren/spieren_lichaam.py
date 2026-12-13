"""Spieren aan de voorkant en de achterkant van het lichaam (eigen tekening, geen kopie).
Halve vormen worden gespiegeld rond de middellijn. Coördinaten: 900 x 690, voorkant rond x = F, achterkant rond x = A.
svg() geeft de binnenkant (zonder <svg>-tag) voor de figuur fig-spieren in biologie-prikkels.html.
Gebruik: python3 spieren_lichaam.py  → schrijft /tmp/spieren_lichaam.svg (voorbeeld)."""
F, A = 230, 670
HUID, HUIDR, LIJN = '#e9b48c', '#b9805a', '#7a2a22'


def vorm(p):
    n = len(p); d = f'M{p[0][0]:.1f},{p[0][1]:.1f}'
    for i in range(n):
        p0, p1, p2, p3 = p[(i - 1) % n], p[i], p[(i + 1) % n], p[(i + 2) % n]
        d += (f' C{p1[0] + (p2[0] - p0[0]) / 6:.1f},{p1[1] + (p2[1] - p0[1]) / 6:.1f} '
              f'{p2[0] - (p3[0] - p1[0]) / 6:.1f},{p2[1] - (p3[1] - p1[1]) / 6:.1f} {p2[0]:.1f},{p2[1]:.1f}')
    return d + 'Z'


def lijn(p):
    d = f'M{p[0][0]:.1f},{p[0][1]:.1f}'
    for i in range(len(p) - 1):
        p0, p1, p2 = p[max(i - 1, 0)], p[i], p[i + 1]; p3 = p[min(i + 2, len(p) - 1)]
        d += (f' C{p1[0] + (p2[0] - p0[0]) / 6:.1f},{p1[1] + (p2[1] - p0[1]) / 6:.1f} '
              f'{p2[0] - (p3[0] - p1[0]) / 6:.1f},{p2[1] - (p3[1] - p1[1]) / 6:.1f} {p2[0]:.1f},{p2[1]:.1f}')
    return d


S = 0.8   # breedte van het lichaam (1 = breed, 0.8 = slanker)


def sp(p, cx, k): return [(cx + k * S * x, y) for x, y in p]


# ---------- huid (halve vormen, rechterhelft vanuit de kijker; x = afstand tot de middellijn) ----------
ROMP = [(0, 112), (22, 113), (48, 119), (74, 125), (94, 137), (92, 168), (78, 205), (66, 248), (62, 280), (70, 310), (76, 334), (56, 346), (24, 344), (0, 340)]
ARM = [(80, 128), (102, 133), (116, 160), (119, 200), (121, 248), (128, 290), (128, 335), (122, 366), (107, 366), (100, 330), (95, 292), (91, 255), (86, 212), (78, 172)]
HAND = [(107, 358), (121, 358), (127, 374), (127, 394), (122, 408), (112, 409), (106, 396), (104, 374)]
BEEN = [(6, 332), (62, 322), (76, 345), (76, 398), (67, 456), (62, 488), (64, 522), (61, 568), (53, 612), (48, 624), (34, 624), (29, 602), (24, 562), (22, 522), (20, 494), (14, 458), (6, 402), (3, 350)]
VOET_V = [(30, 610), (53, 610), (64, 630), (60, 643), (27, 643), (25, 626)]
VOET_A = [(29, 608), (52, 608), (55, 632), (49, 643), (31, 643), (26, 630)]
NEK = [(0, 88), (19, 90), (26, 122), (0, 128)]


def huid(cx, achter):
    o = []
    vlees = [ROMP, ARM, BEEN, NEK]                       # onder de spieren: dieper spierweefsel
    huidd = [HAND, VOET_A if achter else VOET_V]
    for p in vlees + huidd:                              # eerst de buitenrand
        for k in (-1, 1):
            o.append(f'<path d="{vorm(sp(p, cx, k))}" fill="none" stroke="#6b241e" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<ellipse cx="{cx}" cy="57" rx="31" ry="42" fill="none" stroke="{HUIDR}" stroke-width="3"/>')
    for p, kl in [(q, '#8f2f27') for q in vlees] + [(q, HUID) for q in huidd]:
        for k in (-1, 1):
            o.append(f'<path d="{vorm(sp(p, cx, k))}" fill="{kl}" stroke="{kl}" stroke-width="2" stroke-linejoin="round"/>')
    o.append(f'<ellipse cx="{cx}" cy="57" rx="31" ry="42" fill="{HUID}"/>')
    return ''.join(o)


def spier(p, cx, vezels=(), k_=(-1, 1), licht=False):
    o = []
    for k in k_:
        q = sp(p, cx, k)
        o.append(f'<path d="{vorm(q)}" fill="url(#sp-g)" stroke="{LIJN}" stroke-width="1.3"/>')
        for v in vezels:
            o.append(f'<path d="{lijn(sp(v, cx, k))}" fill="none" stroke="#f6b2a6" stroke-width=".9" opacity=".7"/>')
    return ''.join(o)


def pees(p, cx):
    return ''.join(f'<path d="{vorm(sp(p, cx, k))}" fill="#f4efe6" stroke="#c9b9a2" stroke-width="1"/>' for k in (-1, 1))


def gezicht(cx):
    return (f'<path d="M{cx-31},50 C{cx-33},10 {cx+33},10 {cx+31},50 C{cx+26},36 {cx+12},30 {cx},31 C{cx-12},30 {cx-26},36 {cx-31},50 Z" fill="#3a2a22"/>'
            f'<path d="M{cx-17},50 q6,-4 12,0 M{cx+5},50 q6,-4 12,0" fill="none" stroke="#3a2a22" stroke-width="1.6"/>'
            f'<ellipse cx="{cx-11}" cy="57" rx="3" ry="2.2" fill="#2b1d16"/><ellipse cx="{cx+11}" cy="57" rx="3" ry="2.2" fill="#2b1d16"/>'
            f'<path d="M{cx},60 q-3,10 2,12" fill="none" stroke="{HUIDR}" stroke-width="1.4"/>'
            f'<path d="M{cx-8},82 q8,5 16,0" fill="none" stroke="#9c4f3d" stroke-width="1.8" stroke-linecap="round"/>'
            f'<ellipse cx="{cx-31}" cy="60" rx="4" ry="8" fill="{HUID}" stroke="{HUIDR}" stroke-width="1.2"/><ellipse cx="{cx+31}" cy="60" rx="4" ry="8" fill="{HUID}" stroke="{HUIDR}" stroke-width="1.2"/>')


def achterhoofd(cx):
    return (f'<path d="M{cx-31},62 C{cx-36},6 {cx+36},6 {cx+31},62 C{cx+27},86 {cx-27},86 {cx-31},62 Z" fill="#3a2a22"/>'
            f'<ellipse cx="{cx-31}" cy="60" rx="4" ry="8" fill="{HUID}" stroke="{HUIDR}" stroke-width="1.2"/><ellipse cx="{cx+31}" cy="60" rx="4" ry="8" fill="{HUID}" stroke="{HUIDR}" stroke-width="1.2"/>')


def vingers(cx, k):
    x = lambda dx: cx + k * S * dx
    return ''.join(f'<path d="M{x(109 + 4 * i)},{396 + (i % 2) * 2} L{x(109 + 4 * i)},{407 - abs(i - 1.5) * 1.5}" stroke="{HUIDR}" stroke-width=".9" fill="none"/>' for i in range(4))


def voorkant(cx):
    o = [huid(cx, False), gezicht(cx)]
    o.append(spier([(14, 90), (21, 93), (12, 126), (4, 128), (6, 118)], cx))                                  # halsspier
    o.append(spier([(62, 121), (90, 128), (110, 150), (112, 182), (102, 196), (92, 176), (78, 148), (64, 134)], cx,
                   [[(72, 130), (96, 160), (104, 186)], [(84, 132), (104, 156), (108, 180)]]))   # deltaspier (schouder)
    o.append(spier([(5, 132), (40, 124), (66, 132), (86, 152), (84, 184), (62, 196), (30, 198), (6, 194)], cx,
                   [[(8, 140), (50, 150), (80, 170)], [(8, 160), (48, 168), (80, 178)], [(8, 180), (46, 186), (74, 186)]]))  # borstspier
    o.append(spier([(91, 190), (103, 182), (114, 204), (116, 236), (108, 262), (99, 262), (92, 236), (88, 210)], cx,
                   [[(100, 190), (104, 226), (103, 258)], [(94, 204), (97, 236), (100, 258)]]))   # biceps
    o.append(spier([(97, 270), (115, 268), (126, 298), (124, 338), (116, 360), (106, 360), (99, 330), (95, 298)], cx,
                   [[(106, 272), (114, 310), (112, 354)]]))                                      # onderarm
    for i, (y0, y1) in enumerate(((204, 234), (238, 268), (272, 302))):                             # buikspieren (6 blokjes)
        o.append(spier([(4, y0), (30 - i, y0 + 2), (31 - i, y1 - 2), (4, y1)], cx))
    o.append(spier([(4, 306), (28, 306), (22, 334), (8, 344), (4, 344)], cx))
    o.append(spier([(34, 206), (64, 210), (66, 250), (62, 290), (50, 318), (34, 304), (34, 260)], cx,
                   [[(38, 220), (52, 260), (60, 296)], [(46, 212), (60, 250), (62, 280)]]))      # schuine buikspier
    o.append(spier([(8, 350), (24, 344), (22, 400), (14, 430), (8, 398)], cx))                       # binnenkant dij
    o.append(spier([(24, 346), (54, 332), (72, 344), (75, 384), (68, 440), (55, 470), (38, 470), (27, 444), (22, 398)], cx,
                   [[(40, 350), (44, 410), (44, 462)], [(56, 344), (62, 400), (54, 462)], [(30, 360), (32, 420), (38, 460)]]))  # quadriceps
    o.append(pees([(38, 476), (52, 476), (54, 494), (45, 501), (37, 494)], cx))                     # knieschijf en pees
    o.append(spier([(40, 508), (57, 504), (61, 540), (55, 586), (46, 600), (42, 566)], cx, [[(48, 512), (52, 560), (48, 594)]]))  # scheenspier
    o.append(spier([(25, 508), (38, 508), (40, 562), (32, 594), (24, 560)], cx))                     # kuit (binnenkant)
    o.append(f'<path d="M{cx},200 V340" stroke="#f4efe6" stroke-width="5"/>')                         # middenlijn (pees)
    o.append(vingers(cx, -1) + vingers(cx, 1))
    return ''.join(o)


def achterkant(cx):
    o = [huid(cx, True), achterhoofd(cx)]
    o.append(spier([(1, 96), (16, 96), (24, 116), (60, 124), (76, 134), (46, 160), (22, 210), (8, 246), (1, 250)], cx,
                   [[(6, 110), (30, 130), (60, 130)], [(6, 150), (26, 150), (54, 140)], [(6, 200), (20, 180), (40, 160)]]))  # monnikskapspier
    o.append(spier([(64, 123), (92, 130), (112, 152), (113, 184), (102, 196), (90, 172), (74, 146)], cx,
                   [[(76, 132), (98, 160), (106, 186)]]))                                       # deltaspier
    o.append(spier([(48, 162), (78, 160), (88, 184), (84, 204), (66, 184)], cx))                     # schouderbladspieren
    o.append(spier([(12, 246), (38, 176), (66, 190), (86, 208), (76, 254), (56, 292), (24, 300)], cx,
                   [[(24, 286), (50, 230), (78, 212)], [(40, 290), (62, 250), (82, 222)], [(18, 270), (40, 220), (66, 196)]]))  # brede rugspier
    o.append(spier([(3, 246), (14, 238), (19, 300), (14, 318), (3, 318)], cx))                       # rugstrekkers
    o.append(spier([(88, 192), (104, 182), (117, 206), (116, 244), (108, 262), (95, 262), (89, 238), (86, 212)], cx,
                   [[(96, 194), (98, 230), (102, 258)], [(108, 196), (112, 230), (106, 256)]]))  # triceps
    o.append(pees([(97, 236), (110, 236), (108, 262), (99, 262)], cx))                              # peesplaat triceps
    o.append(spier([(97, 270), (115, 268), (126, 298), (124, 338), (116, 360), (106, 360), (99, 330), (95, 298)], cx,
                   [[(104, 272), (112, 310), (112, 354)]]))                                      # onderarm
    o.append(spier([(4, 312), (44, 302), (70, 322), (72, 352), (50, 372), (14, 372), (4, 350)], cx,
                   [[(10, 330), (40, 320), (66, 340)], [(10, 352), (40, 344), (66, 356)]]))      # bilspier
    o.append(spier([(12, 380), (44, 376), (68, 370), (70, 404), (62, 452), (52, 474), (36, 474), (22, 446), (12, 410)], cx,
                   [[(28, 382), (34, 430), (40, 470)], [(52, 378), (58, 430), (50, 470)]]))      # hamstrings
    o.append(f'<path d="M{cx-41*S},382 C{cx-42*S},420 {cx-44*S},450 {cx-44*S},472 M{cx+41*S},382 C{cx+42*S},420 {cx+44*S},450 {cx+44*S},472" stroke="{LIJN}" stroke-width="1" fill="none"/>')
    o.append(spier([(23, 500), (42, 492), (61, 502), (64, 540), (56, 574), (44, 584), (32, 574), (23, 540)], cx,
                   [[(32, 500), (34, 540), (40, 578)], [(52, 500), (56, 540), (48, 578)]]))      # kuitspier
    o.append(pees([(39, 580), (49, 580), (48, 616), (40, 616)], cx))                                # achillespees
    o.append(f'<path d="M{cx},262 L{cx-16*S},316 L{cx},330 L{cx+16*S},316 Z" fill="#f4efe6" stroke="#c9b9a2" stroke-width="1"/>')  # peesplaat onderrug
    o.append(''.join(f'<ellipse cx="{cx}" cy="{y}" rx="3" ry="2.4" fill="#f4efe6" stroke="#c9b9a2" stroke-width=".8"/>' for y in range(126, 250, 12)))  # ruggenwervels
    o.append(vingers(cx, -1) + vingers(cx, 1))
    return ''.join(o)


def svg():
    defs = ('<defs><linearGradient id="sp-g" x1="0" x2="1"><stop offset="0" stop-color="#b13a30"/><stop offset=".5" stop-color="#d9604f"/>'
            '<stop offset="1" stop-color="#a8352c"/></linearGradient></defs>')
    tekst = (f'<text x="{F}" y="672" text-anchor="middle" font-size="20" font-weight="700" fill="#51606E">voorkant</text>'
             f'<text x="{A}" y="672" text-anchor="middle" font-size="20" font-weight="700" fill="#51606E">achterkant</text>')
    return defs + voorkant(F) + achterkant(A) + tekst


if __name__ == '__main__':
    open('/tmp/spieren_lichaam.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 690" width="900" height="690" font-family="Inter,sans-serif"><rect width="900" height="690" fill="#fff"/>{svg()}</svg>')
