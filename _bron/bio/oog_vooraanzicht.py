"""Vooraanzicht van lens, lensbandjes en straalvormig lichaam (kringspier): veraf en dichtbij.
Wordt in cursus-oog.html gezet, net na het zijaanzicht. Idempotent."""
import math, re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
D = '#1D2A36'
def paneel(cx, titel, ring_in, lens_r, slap, regels):
    s = f'<text x="{cx}" y="26" fill="{D}" font-size="16" font-weight="700" text-anchor="middle">{titel}</text>'
    cy, ring_uit = 160, 118
    # straalvormig lichaam: ring met spiertjes
    s += f'<path d="M{cx-ring_uit},{cy} a{ring_uit},{ring_uit} 0 1,0 {2*ring_uit},0 a{ring_uit},{ring_uit} 0 1,0 {-2*ring_uit},0 Z M{cx-ring_in},{cy} a{ring_in},{ring_in} 0 1,1 {2*ring_in},0 a{ring_in},{ring_in} 0 1,1 {-2*ring_in},0 Z" fill="#f2a7a7" fill-rule="evenodd" stroke="{D}" stroke-width="2.2"/>'
    for t in (0.3, 0.55, 0.8):  # spiervezels lopen rond (kringspier)
        r = ring_in + (ring_uit - ring_in)*t
        s += f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="#c76b6b" stroke-width="1.3"/>'
    # lensbandjes
    for k in range(24):
        a = 2*math.pi*k/24 + 0.13
        x1, y1 = cx + lens_r*math.cos(a), cy + lens_r*math.sin(a)
        x2, y2 = cx + ring_in*math.cos(a), cy + ring_in*math.sin(a)
        if slap:
            mx, my = (x1+x2)/2, (y1+y2)/2; nx, ny = -math.sin(a), math.cos(a)
            s += f'<path d="M{x1:.1f},{y1:.1f} Q{mx + nx*4:.1f},{my + ny*4:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="#6b5a45" stroke-width="1.6"/>'
        else:
            s += f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="#6b5a45" stroke-width="1.6"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{lens_r}" fill="#dbe7fb" stroke="{D}" stroke-width="2.2"/>'
    if slap:  # pijlen: de ring trekt samen
        for k in range(4):
            a = math.pi/4 + k*math.pi/2; r0, r1 = ring_uit + 22, ring_uit + 4
            x0, y0, x1, y1 = cx + r0*math.cos(a), cy + r0*math.sin(a), cx + r1*math.cos(a), cy + r1*math.sin(a)
            s += f'<path d="M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}" stroke="{D}" stroke-width="2.2"/>'
            px, py = -math.sin(a), math.cos(a); ux, uy = math.cos(a), math.sin(a)
            s += f'<path d="M{x1:.1f},{y1:.1f} L{x1 + ux*9 + px*5:.1f},{y1 + uy*9 + py*5:.1f} L{x1 + ux*9 - px*5:.1f},{y1 + uy*9 - py*5:.1f}Z" fill="{D}"/>'
    for i, (t, kl) in enumerate(regels):
        s += f'<text x="{cx}" y="{318 + i*20}" fill="{kl}" font-size="14" font-weight="700" text-anchor="middle">{t}</text>'
    return s
svg = ('<svg viewBox="0 0 720 370" width="720" xmlns="http://www.w3.org/2000/svg" font-family="Atkinson Hyperlegible,sans-serif"><rect width="720" height="370" fill="#fff"/>'
       + paneel(180, 'Veraf kijken (vooraanzicht)', 92, 60, False, [('straalvormig lichaam ontspannen: grote ring', D), ('lensbandjes gespannen', D), ('lens platter', '#b91c1c')])
       + '<line x1="360" y1="40" x2="360" y2="300" stroke="#cbd5e1" stroke-width="1.5"/>'
       + paneel(540, 'Dichtbij kijken (vooraanzicht)', 74, 50, True, [('straalvormig lichaam trekt samen: kleinere ring', D), ('lensbandjes slap', D), ('lens boller', '#b91c1c')])
       + '</svg>')
FIG = ('<figure class="figuur" id="fig-oog-voor">' + svg +
       '<figcaption>Vooraanzicht: je kijkt recht op de lens, zonder hoornvlies en iris. De lensbandjes verbinden de lens met de ring van het straalvormig lichaam.</figcaption></figure>')
f = R / 'cursus-oog.html'; s = f.read_text(encoding='utf-8')
s = re.sub(r'<figure class="figuur" id="fig-oog-voor">.*?</figure>', '', s, flags=re.S)
i = s.index('Ken dit · Scherpstellen (accommoderen)'); j = s.index('</figure>', i) + len('</figure>')
s = s[:j] + FIG + s[j:]
f.write_text(s, encoding='utf-8'); print('vooraanzicht oog ingevoegd')
