"""Scherpstellen (accommoderen): vooraanzicht én zijaanzicht van lens, lensbandjes en kringspier
in het straalvormig lichaam, met hulplijnen tussen beide aanzichten. Veraf en dichtbij.
Zet de figuur in cursus-oog.html (na het zijaanzicht van het hele oog) en voegt oefening 10 toe.
Idempotent."""
import math, re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
D = '#1D2A36'; ROZE = '#f2a7a7'; ROZEL = '#c76b6b'; LENS = '#dbe7fb'; BAND = '#6b5a45'
RU = 96   # buitenstraal van de ring

def rij(y0, ring_in, lens_r, slap, dikte, titel=None, regels=None, letter=None, fx=130, sx=330, pijlen=True):
    cy = y0 + 125; s = ''
    if titel: s += f'<text x="20" y="{y0 + 14}" fill="{D}" font-size="16" font-weight="700">{titel}</text>'
    if letter: s += f'<text x="20" y="{y0 + 18}" fill="{D}" font-size="22" font-weight="700">{letter}</text>'
    # hulplijnen tussen vooraanzicht en zijaanzicht
    for yy, kl in [(cy - RU, '#d9467a'), (cy + RU, '#d9467a'), (cy - ring_in, '#d9467a'), (cy + ring_in, '#d9467a'), (cy - lens_r, '#3b82f6'), (cy + lens_r, '#3b82f6')]:
        s += f'<path d="M{fx},{yy} H{sx + 30}" stroke="{kl}" stroke-width="1.1" stroke-dasharray="4 4" opacity=".7"/>'
    # vooraanzicht: ring (kringspier), lensbandjes, lens
    s += (f'<path d="M{fx-RU},{cy} a{RU},{RU} 0 1,0 {2*RU},0 a{RU},{RU} 0 1,0 {-2*RU},0 Z M{fx-ring_in},{cy} a{ring_in},{ring_in} 0 1,1 {2*ring_in},0 '
          f'a{ring_in},{ring_in} 0 1,1 {-2*ring_in},0 Z" fill="{ROZE}" fill-rule="evenodd" stroke="{D}" stroke-width="2"/>')
    for t in (0.3, 0.6, 0.85):
        s += f'<circle cx="{fx}" cy="{cy}" r="{ring_in + (RU - ring_in)*t:.1f}" fill="none" stroke="{ROZEL}" stroke-width="1.2"/>'
    for k in range(24):
        a = 2*math.pi*k/24 + 0.13
        x1, y1, x2, y2 = fx + lens_r*math.cos(a), cy + lens_r*math.sin(a), fx + ring_in*math.cos(a), cy + ring_in*math.sin(a)
        if slap:
            nx, ny = -math.sin(a), math.cos(a)
            s += f'<path d="M{x1:.1f},{y1:.1f} Q{(x1+x2)/2 + nx*4:.1f},{(y1+y2)/2 + ny*4:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{BAND}" stroke-width="1.5"/>'
        else:
            s += f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{BAND}" stroke-width="1.5"/>'
    s += f'<circle cx="{fx}" cy="{cy}" r="{lens_r}" fill="{LENS}" stroke="{D}" stroke-width="2"/>'
    # zijaanzicht: doorsnede van de ring boven en onder, lensbandjes, lens
    rr = (RU - ring_in)/2; rm = (RU + ring_in)/2
    for z in (-1, 1):
        ry = cy + z*rm
        s += f'<ellipse cx="{sx}" cy="{ry}" rx="{max(rr*0.75, 9):.1f}" ry="{rr:.1f}" fill="{ROZE}" stroke="{D}" stroke-width="2"/>'
        y1, y2 = cy + z*lens_r, cy + z*ring_in
        for dx in (-6, 0, 6):
            if slap:
                s += f'<path d="M{sx + dx*0.6:.1f},{y1} Q{sx + dx*0.6 + 5:.1f},{(y1+y2)/2} {sx + dx:.1f},{y2}" fill="none" stroke="{BAND}" stroke-width="1.5"/>'
            else:
                s += f'<path d="M{sx + dx*0.3:.1f},{y1} L{sx + dx:.1f},{y2}" stroke="{BAND}" stroke-width="1.5"/>'
    s += f'<ellipse cx="{sx}" cy="{cy}" rx="{dikte}" ry="{lens_r}" fill="{LENS}" stroke="{D}" stroke-width="2"/>'
    if slap and pijlen:  # de ring trekt samen
        for k in range(4):
            a = math.pi/4 + k*math.pi/2; ux, uy = math.cos(a), math.sin(a); px, py = -uy, ux
            x0, y0_, x1, y1 = fx + (RU+22)*ux, cy + (RU+22)*uy, fx + (RU+4)*ux, cy + (RU+4)*uy
            s += f'<path d="M{x0:.1f},{y0_:.1f} L{x1:.1f},{y1:.1f}" stroke="{D}" stroke-width="2"/><path d="M{x1:.1f},{y1:.1f} L{x1+ux*9+px*5:.1f},{y1+uy*9+py*5:.1f} L{x1+ux*9-px*5:.1f},{y1+uy*9-py*5:.1f}Z" fill="{D}"/>'
    s += f'<text x="{fx}" y="{cy + RU + 40}" fill="#475569" font-size="13" text-anchor="middle">vooraanzicht</text><text x="{sx}" y="{cy + RU + 40}" fill="#475569" font-size="13" text-anchor="middle">zijaanzicht</text>'
    if regels:
        for i, (t, kl) in enumerate(regels):
            s += f'<text x="420" y="{cy - 30 + i*24}" fill="{kl}" font-size="15" font-weight="700">{t}</text>'
    return s

def svg(rijen, h):
    return f'<svg viewBox="0 0 720 {h}" width="720" xmlns="http://www.w3.org/2000/svg" font-family="Atkinson Hyperlegible,sans-serif"><rect width="720" height="{h}" fill="#fff"/>' + rijen + '</svg>'

VERAF = dict(ring_in=74, lens_r=56, slap=False, dikte=13)
DICHT = dict(ring_in=62, lens_r=46, slap=True, dikte=24)
theorie = svg(rij(10, **VERAF, titel='Veraf kijken', regels=[('kringspier ontspannen: grote ring', D), ('lensbandjes gespannen', D), ('lens platter: breekt minder', '#b91c1c')])
              + '<line x1="20" y1="300" x2="700" y2="300" stroke="#cbd5e1" stroke-width="1.5"/>'
              + rij(310, **DICHT, titel='Dichtbij kijken', regels=[('kringspier trekt samen: kleinere ring', D), ('lensbandjes slap', D), ('lens boller: breekt sterker', '#b91c1c')]), 600)
FIG = ('<figure class="figuur" id="fig-oog-voor">' + theorie +
       '<figcaption>Lens, lensbandjes en de kringspier in het straalvormig lichaam. Links zie je ze van voren (zonder hoornvlies en iris), rechts van opzij. '
       'De stippellijnen tonen welke delen bij elkaar horen.</figcaption></figure>')
oef_fig = svg(rij(0, **DICHT, letter='A', fx=150, sx=360, pijlen=False) + '<line x1="20" y1="290" x2="700" y2="290" stroke="#cbd5e1" stroke-width="1.5"/>' + rij(300, **VERAF, letter='B', fx=150, sx=360), 590)
OPT = lambda a, b: f'☐ {a} &nbsp;&nbsp; ☐ {b}'
OEF = ('<div class="oef" data-vrij="opl_10" id="oef-scherpstellen">\n  <div class="titel"><span class="nr">10</span>Scherpstellen</div>\n'
       '  <div class="tekst">Bekijk de lens van persoon A en persoon B. Denk eerst zelf: is de lens plat of bol? Kruis dan aan.'
       '<figure class="figuur">' + oef_fig + '<figcaption>Lens, lensbandjes en kringspier van persoon A en persoon B.</figcaption></figure>'
       '<table class="vb grid"><tr><th></th><th>A</th><th>B</th></tr>'
       f'<tr><td>De kringspier in het straalvormig lichaam is …</td><td>{OPT("samengetrokken", "ontspannen")}</td><td>{OPT("samengetrokken", "ontspannen")}</td></tr>'
       f'<tr><td>De lensbandjes zijn …</td><td>{OPT("gespannen", "slap")}</td><td>{OPT("gespannen", "slap")}</td></tr>'
       f'<tr><td>De lens is …</td><td>{OPT("boller", "platter")}</td><td>{OPT("boller", "platter")}</td></tr>'
       f'<tr><td>Het voorwerp staat …</td><td>{OPT("dichtbij", "veraf")}</td><td>{OPT("dichtbij", "veraf")}</td></tr></table>'
       '<p>Leg in één zin uit waarom de lens boller moet zijn als je dichtbij kijkt.</p></div>\n'
       '  <div class="onder" style="margin-top:8px"></div>\n'
       '  <div class="redenering"><ol><li><span class="stap">A</span> kringspier samengetrokken (kleinere ring) · lensbandjes slap · lens boller · voorwerp dichtbij</li>'
       '<li><span class="stap">B</span> kringspier ontspannen (grote ring) · lensbandjes gespannen · lens platter · voorwerp veraf</li>'
       '<li><span class="stap">Waarom</span> Licht van dichtbij komt schuiner (uit elkaar) in het oog. Een bollere lens breekt het licht sterker, zodat de stralen toch samenkomen op het netvlies.</li></ol>'
       '<div class="besluit">Dichtbij: kringspier trekt samen → lensbandjes slap → lens boller → breekt sterker.</div></div>\n</div>')

LETOP = ('<div id="letop-lens" style="background:#FFF7ED;border-left:4px solid #D97706;border-radius:0 8px 8px 0;padding:8px 12px;margin:12px 0">'
         '<b style="color:#B45309">Let op.</b> De kringspier knijpt de lens <b>niet</b> bol. De kringspier trekt samen, zodat de lensbandjes de lens loslaten. '
         'Dan wordt de lens <b>vanzelf</b> boller, omdat ze elastisch is.</div>')
f = R / 'cursus-oog.html'; s = f.read_text(encoding='utf-8')
s = re.sub(r'<div id="letop-lens".*?</div>', '', s, flags=re.S)
s = re.sub(r'<figure class="figuur" id="fig-oog-voor">.*?</figure>', '', s, flags=re.S)
i = s.index('Ken dit · Scherpstellen (accommoderen)'); j = s.index('</figure>', i) + len('</figure>')
s = s[:j] + FIG + LETOP + s[j:]
s = re.sub(r'<div class="oef" data-vrij="opl_10" id="oef-scherpstellen">.*?\n</div>', '', s, flags=re.S)
k = s.index('<h3 style="margin-top:28px">Uitdagingen</h3>')
s = s[:k] + OEF + s[k:]
f.write_text(s, encoding='utf-8'); print('scherpstellen: figuur en oefening 10')
