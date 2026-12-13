"""Biceps en triceps als antagonisten (eigen tekening, geen kopie): links de arm gestrekt, rechts gebogen.
Zijaanzicht, de persoon kijkt naar rechts: de biceps ligt vooraan (rechts), de triceps achteraan (links).
Een samengetrokken spier is kort, dik en donkerrood; een ontspannen spier is lang, dun en lichtrood.
figuur() geeft een <svg> terug (760 x 540)."""
import math

INK, GRIJS = '#1D2A36', '#51606E'
HUID, HUIDR = '#f6e4d4', '#a9b3bd'
BOT, BOTR = '#f2e3c9', '#c8ad84'
KRAAK = '#c7e3f4'
SAMEN, SAMENR = '#c62828', '#7f1d1d'
LOS, LOSR = '#f2a5a5', '#b45454'


def spoel(a, b, dik, kant, n=24):
    """spoelvorm van punt a naar b, uitgebogen naar kant (+1 rechts van a→b, -1 links); dik = halve dikte in het midden"""
    (x1, y1), (x2, y2) = a, b
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; nx, ny = -uy, ux
    pts_l, pts_r = [], []
    for i in range(n + 1):
        t = i / n; x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        w = dik * math.sin(math.pi * t) ** 0.8
        off = kant * dik * 0.55 * math.sin(math.pi * t)          # de spier buigt een beetje naar buiten
        pts_l.append((x + nx * (off + w), y + ny * (off + w))); pts_r.append((x + nx * (off - w), y + ny * (off - w)))
    pts = pts_l + pts_r[::-1]
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z', pts_l, pts_r


def spier(a, b, dik, kant, samen):
    d, L, R = spoel(a, b, dik, kant)
    kl, rand = (SAMEN, SAMENR) if samen else (LOS, LOSR)
    o = f'<path d="{d}" fill="{kl}" stroke="{rand}" stroke-width="1.6" stroke-linejoin="round"/>'
    for f in (.3, .5, .7):                                        # spiervezels
        pts = [(l[0] * f + r[0] * (1 - f), l[1] * f + r[1] * (1 - f)) for l, r in zip(L[2:-2], R[2:-2])]
        o += f'<path d="M{" L".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="#fff" stroke-width=".9" opacity=".35"/>'
    return o


def pees(a, b):
    return f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="#fbf7ef" stroke-width="7" stroke-linecap="round"/><path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="#c8ad84" stroke-width="1" stroke-linecap="round" opacity=".6"/>'


def bot(a, b, w):
    return (f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="{BOTR}" stroke-width="{w + 3}" stroke-linecap="round"/>'
            f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="{BOT}" stroke-width="{w}" stroke-linecap="round"/>')


def vuist(x, y, hoek):
    g = math.degrees(hoek)
    return (f'<g transform="translate({x} {y}) rotate({g:.1f})">'
            f'<path d="M-6,-30 C18,-34 40,-26 44,-6 C48,14 40,32 18,34 C2,36 -8,26 -8,10 Z" fill="{HUID}" stroke="{HUIDR}" stroke-width="2"/>'
            f'<path d="M30,-22 q8,6 6,14 M34,-4 q8,6 6,14 M32,12 q7,6 4,14" fill="none" stroke="{HUIDR}" stroke-width="1.6"/>'
            f'<path d="M6,-14 C16,-12 24,-6 26,2 C28,8 22,10 18,6 C14,0 8,-4 4,-4" fill="{HUID}" stroke="{HUIDR}" stroke-width="1.6"/>'
            f'<path d="M19,0 q5,-1 7,3 q-3,3 -7,1 Z" fill="#fff" stroke="{HUIDR}" stroke-width="1"/></g>')


def arm(ox, gebogen):
    sch = (ox + 5, 104)                       # schoudergewricht (kop van het opperarmbeen)
    el = (ox + 16, 302)                       # elleboog
    if gebogen:
        hoek = math.radians(-20); pols = (el[0] + 180 * math.cos(hoek), el[1] + 180 * math.sin(hoek))
    else:
        hoek = math.radians(82); pols = (el[0] + 170 * math.cos(hoek), el[1] + 170 * math.sin(hoek))
    ux, uy = math.cos(hoek), math.sin(hoek); nx, ny = -uy, ux
    o = []
    # huid (silhouet): eerst een rand, dan de vulling
    for w, kl in ((4, HUIDR), (0, HUID)):
        o.append(f'<circle cx="{sch[0] - 8}" cy="{sch[1] - 6}" r="{52 + w / 2}" fill="{kl}"/>')
        o.append(f'<path d="M{sch[0] - 6},{sch[1]} L{el[0]},{el[1]}" stroke="{kl}" stroke-width="{96 + w}" stroke-linecap="round"/>')
        o.append(f'<path d="M{el[0]},{el[1]} L{pols[0]:.0f},{pols[1]:.0f}" stroke="{kl}" stroke-width="{66 + w}" stroke-linecap="round"/>')
    # schouderblad en beenderen
    o.append(f'<path d="M{ox - 44},{66} C{ox - 20},{56} {ox + 10},{58} {ox + 22},{76} C{ox + 12},{92} {ox - 6},{112} {ox - 24},{140} C{ox - 38},{136} {ox - 46},{100} {ox - 44},{66} Z" fill="{BOT}" stroke="{BOTR}" stroke-width="2"/>')
    o.append(bot(sch, (el[0] - 2, el[1] - 6), 17))
    o.append(f'<circle cx="{sch[0]}" cy="{sch[1]}" r="19" fill="{KRAAK}" stroke="{BOTR}" stroke-width="2"/>')
    a1 = (el[0] - 6 * nx, el[1] - 6 * ny); a2 = (el[0] + 8 * nx, el[1] + 8 * ny)
    o.append(bot((a1[0] + 10 * ux, a1[1] + 10 * uy), (pols[0] - 6 * nx, pols[1] - 6 * ny), 10))     # ellepijp
    o.append(bot((a2[0] + 14 * ux, a2[1] + 14 * uy), (pols[0] + 8 * nx, pols[1] + 8 * ny), 10))     # spaakbeen
    o.append(f'<circle cx="{el[0]}" cy="{el[1]}" r="15" fill="{BOT}" stroke="{BOTR}" stroke-width="2"/><path d="M{el[0] - 9},{el[1] + 4} q9,8 18,0" fill="none" stroke="{KRAAK}" stroke-width="4"/>')
    # spieren: oorsprong bij de schouder, aanhechting net voorbij de elleboog
    elboog_achter = (el[0] - 14 * ux - 10 * nx + (0 if gebogen else 0), el[1] - 14 * uy - 10 * ny + 14)
    if gebogen:
        o.append(spier((ox - 14, 122), (el[0] - 12, el[1] + 16), 10, 1, False))           # triceps ontspannen
        o.append(pees((el[0] - 12, el[1] + 16), (el[0] - 6, el[1] + 20)))
        ins = (el[0] + 30 * ux + 6 * nx, el[1] + 30 * uy + 6 * ny)
        o.append(spier((ox + 26, 112), (ins[0] - 6, ins[1] - 8), 28, -1, True))             # biceps samengetrokken
        o.append(pees((ox + 22, 92), (ox + 26, 116)) + pees((ins[0] - 6, ins[1] - 8), ins))
    else:
        o.append(spier((ox - 14, 122), (el[0] - 14, el[1] + 8), 22, 1, True))             # triceps samengetrokken
        o.append(pees((el[0] - 14, el[1] + 8), (el[0] - 6, el[1] + 16)))
        ins = (el[0] + 12, el[1] + 30)
        o.append(spier((ox + 28, 112), (ins[0], ins[1] - 6), 11, -1, False))                 # biceps ontspannen
        o.append(pees((ox + 22, 92), (ox + 26, 116)) + pees((ins[0], ins[1] - 6), ins))
    o.append(vuist(pols[0] + 4 * ux, pols[1] + 4 * uy, hoek))
    return o, el


def lab(x, y, tx, ty, tekst, anker, kleur=INK):
    return (f'<line x1="{x}" y1="{y}" x2="{tx}" y2="{ty - 5}" stroke="{INK}" stroke-width="1.2"/><circle cx="{x}" cy="{y}" r="2.6" fill="{INK}"/>'
            f'<text x="{tx + (4 if anker == "start" else -4)}" y="{ty}" text-anchor="{anker}" font-size="16" font-weight="700" fill="{kleur}">{tekst}</text>')


def figuur():
    o = []
    a1, el1 = arm(195, False)
    a2, el2 = arm(500, True)
    o += a1 + a2
    o.append(lab(175, 220, 100, 230, 'triceps', 'end', SAMENR) + '<text x="96" y="250" text-anchor="end" font-size="14" fill="#51606E">trekt samen</text>')
    o.append(lab(233, 210, 290, 180, 'biceps', 'start', LOSR) + '<text x="294" y="200" font-size="14" fill="#51606E">ontspannen</text>')
    o.append(lab(560, 190, 640, 120, 'biceps', 'start', SAMENR) + '<text x="644" y="140" font-size="14" fill="#51606E">trekt samen</text>')
    o.append(lab(482, 220, 400, 250, 'triceps', 'end', LOSR) + '<text x="396" y="270" text-anchor="end" font-size="14" fill="#51606E">ontspannen</text>')
    o.append(f'<text x="211" y="530" text-anchor="middle" font-size="17" font-weight="800" fill="{INK}">strekken</text>')
    o.append(f'<text x="560" y="530" text-anchor="middle" font-size="17" font-weight="800" fill="{INK}">buigen</text>')
    return (f'<svg viewBox="0 0 760 545" width="760" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Atkinson Hyperlegible,sans-serif" role="img" '
            f'aria-label="biceps en triceps bij het strekken en het buigen van de arm"><rect width="760" height="545" fill="#fff"/>{"".join(o)}</svg>')


if __name__ == '__main__':
    open('/tmp/biceps_triceps.svg', 'w').write(figuur())
