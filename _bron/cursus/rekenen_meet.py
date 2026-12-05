# Uitbreiding hoofdstuk 1 'Rekenen in de fysica' (3ASO en 3NW):
# meetnauwkeurigheid, beduidende cijfers uitgebreid, werken met machten van 10.
# Uitgevoerd in de naamruimte van aso_krachten.py, na aso_meer.py. 3NW neemt h1 en R_OEF over.

def _weegschaal(x, toon, stap, naam):
    return (f'<rect x="{x-80}" y="40" width="160" height="110" rx="14" fill="#e2e8f0" stroke="#475569" stroke-width="1.5"/>'
            f'<rect x="{x-95}" y="28" width="190" height="14" rx="5" fill="#94a3b8"/>'
            f'<rect x="{x-55}" y="62" width="110" height="44" rx="5" fill="#1f2937"/>'
            + t(x, 94, toon, '#4ade80', 'middle', 26, 700)
            + t(x, 132, f'kleinste stap: {stap}', INK, 'middle', 12, 600)
            + t(x, 178, naam, INK, 'middle', 13, 700))

fig_weeg = svg('<rect width="600" height="195" fill="#fff"/>'
               + _weegschaal(100, '5 g', '1 g', 'keukenweegschaal')
               + _weegschaal(300, '5,0 g', '0,1 g', 'labweegschaal')
               + _weegschaal(500, '5,00 g', '0,01 g', 'precisieweegschaal'), 600, 195)

_MEET = '''<h3>Meetnauwkeurigheid</h3>
<p><b>Het idee.</b> Elk meettoestel heeft een <b>nauwkeurigheid</b>: de kleinste stap die je ermee kan aflezen. Hoe kleiner die stap, hoe nauwkeuriger het toestel.</p>''' + \
figuur(fig_weeg, 'Drie weegschalen wegen hetzelfde muntje. Elk toestel toont zoveel cijfers als het kan meten.') + \
kader('Ken dit · Meetnauwkeurigheid', '''<p>Je noteert een meting met <b>alle cijfers die het toestel toont</b>, ook een nul achteraan.</p>
<ul><li><b>5 g</b>: gemeten tot op 1 g. De echte massa ligt tussen 4,5 g en 5,5 g.</li>
<li><b>5,0 g</b>: gemeten tot op 0,1 g. De echte massa ligt tussen 4,95 g en 5,05 g.</li></ul>
<p>De nul in 5,0 g toont dat je nauwkeuriger gemeten hebt. Die nul is dus een <b>beduidend cijfer</b>.</p>''') + \
'''<table style="border-collapse:collapse;margin:8px 0 12px;font-size:15px" cellpadding="5" border="1" bordercolor="#cbd5e1"><tr><th>meettoestel</th><th>kleinste stap</th><th>voorbeeld van een meting</th></tr>
<tr><td>meetlat</td><td>1 mm = 0,1 cm</td><td>12,3 cm</td></tr>
<tr><td>keukenweegschaal</td><td>1 g</td><td>250 g</td></tr>
<tr><td>labweegschaal</td><td>0,1 g</td><td>12,4 g</td></tr>
<tr><td>chronometer</td><td>0,01 s</td><td>9,58 s</td></tr>
</table>''' + \
'<p><b>Uitgewerkt voorbeeld · Een meting noteren.</b> Je weegt een appel op een labweegschaal. Het scherm toont 152,0 g.</p><ol>' \
'<li><b>Kleinste stap:</b> 0,1 g. <i>Waarom?</i> Het laatste cijfer staat na de komma.</li>' \
'<li><b>Noteren:</b> m = 152,0 g. <i>Waarom die nul?</i> Het toestel heeft tot op 0,1 g gemeten. Laat je de nul weg, dan gooi je informatie weg.</li>' \
'<li><b>BC tellen:</b> 1, 5, 2 en de laatste 0: 4 BC.</li></ol>' + \
LET + 'Schrijf nooit meer cijfers dan het toestel toont, en ook niet minder. 5 g en 5,0 g zijn voor een wetenschapper niet hetzelfde.</div>'

_BC = '''<h3>Beduidende cijfers</h3>
<p><b>Het idee.</b> Met de <b>beduidende cijfers</b> (BC) toon je hoe nauwkeurig je gemeten hebt. Hoe meer BC, hoe nauwkeuriger.</p>''' + \
kader('Ken dit · Beduidende cijfers tellen', '''<ul><li>Cijfers die geen nul zijn, tellen altijd: 245 → 3 BC.</li>
<li>Nullen <b>tussen</b> andere cijfers tellen: 2,05 → 3 BC.</li>
<li>Nullen <b>vooraan</b> tellen niet: 0,0450 → 3 BC (4, 5 en de laatste 0).</li>
<li>Nullen <b>achteraan, na de komma</b>, tellen: 5,0 → 2 BC; 12,00 → 4 BC.</li>
<li>Bij een getal als 1200 weet je het niet. Schrijf dan in wetenschappelijke notatie: 1,2 · 10<sup>3</sup> (2 BC) of 1,20 · 10<sup>3</sup> (3 BC).</li></ul>''') + \
kader('Ken dit · Rekenen met BC', '''<p>Bij <b>vermenigvuldigen en delen</b> krijgt de uitkomst evenveel BC als het gegeven met de minste BC: 2,5 m · 3,14 m = 7,85 m² → <b>7,9 m²</b> (2 BC).</p>
<p>Bij <b>omzetten</b> blijft het aantal BC gelijk: 350 g = 0,350 kg (3 BC), niet 0,35 kg.</p>''') + \
LET + 'Je rekenmachine weet niet hoe nauwkeurig je gemeten hebt. Neem nooit alle cijfers over: rond af op het juiste aantal BC.</div>'

_MACHT = '''<h3>Werken met machten van 10</h3>
<p><b>Het idee.</b> Een macht van 10 zegt hoeveel keer je met 10 vermenigvuldigt of door 10 deelt. Daarmee reken je snel met heel grote en heel kleine getallen.</p>''' + \
kader('Ken dit · Machten van 10', '''<p>10<sup>3</sup> = 1000 · 10<sup>0</sup> = 1 · 10<sup>−3</sup> = 0,001</p>
<p>Voorvoegsels zijn machten van 10: M (mega) = 10<sup>6</sup> · k (kilo) = 10<sup>3</sup> · c (centi) = 10<sup>−2</sup> · m (milli) = 10<sup>−3</sup> · µ (micro) = 10<sup>−6</sup>.</p>
<p><b>Vermenigvuldigen:</b> tel de exponenten op: 10<sup>4</sup> · 10<sup>3</sup> = 10<sup>7</sup>.<br><b>Delen:</b> trek de exponenten af: 10<sup>6</sup> : 10<sup>2</sup> = 10<sup>4</sup>.</p>''') + \
'<p><b>Uitgewerkt voorbeeld · Rekenen in wetenschappelijke notatie.</b> Bereken (3,0 · 10<sup>4</sup>) · (4,0 · 10<sup>3</sup>).</p><ol>' \
'<li><b>Getallen vooraan:</b> 3,0 · 4,0 = 12. <i>Waarom apart?</i> Je mag de volgorde van een vermenigvuldiging wisselen.</li>' \
'<li><b>Machten van 10:</b> 10<sup>4</sup> · 10<sup>3</sup> = 10<sup>7</sup>. <i>Waarom?</i> Bij vermenigvuldigen tel je de exponenten op.</li>' \
'<li><b>Opnieuw wetenschappelijk:</b> 12 · 10<sup>7</sup> = 1,2 · 10<sup>8</sup>. <i>Waarom?</i> Het getal vooraan moet tussen 1 en 10 liggen: komma 1 plaats naar links, exponent +1.</li>' \
'<li><b>Afronden:</b> beide gegevens hebben 2 BC: 1,2 · 10<sup>8</sup>.</li></ol>' + \
LET + 'Op je rekenmachine tik je 3,0 · 10<sup>4</sup> met de toets <b>EXP</b> of <b>×10<sup>x</sup></b>: 3,0 EXP 4. Tik niet nog eens “× 10” erbij.</div>'

# oude BC-uitleg vervangen door meetnauwkeurigheid + uitgebreide BC; machten van 10 na de wetenschappelijke notatie
_oud_bc = h1[h1.index('<p>Een meting is nooit perfect.'):h1.index('</div>', h1.index('Je rekenmachine weet niet hoe nauwkeurig')) + 6]
h1 = h1.replace(_oud_bc, _MACHT + _MEET + _BC, 1)
_OMV = """<h3>Een formule omvormen</h3>
<p><b>Het idee.</b> Je wil de gezochte grootheid alleen. Bij een formule met alleen maal en gedeeld gebruik je het <b>kruisproduct</b>.</p>""" + \
kader('Ken dit · Omvormen met het kruisproduct', """<ol><li>Schrijf de formule als <b>twee breuken</b>. Geen breuk? Zet <b>/ 1</b> eronder.</li>
<li>Maak het <b>kruisproduct</b>: teller links × noemer rechts = teller rechts × noemer links.</li>
<li><b>Deel</b> beide kanten door alles wat naast de gezochte grootheid staat.</li>
<li><b>Controleer de eenheid.</b></li></ol>
<p>v = Δx / Δt, gezocht Δt: v / 1 = Δx / Δt → v · Δt = Δx → <b>Δt = Δx / v</b> (eenheid: m : m/s = s ✓)</p>""") + \
'<p><b>Uitgewerkt voorbeeld · Een veer.</b> Een veer met veerconstante 50 N/m geeft een veerkracht van 4,0 N. Bereken de uitrekking.</p><ol>' \
'<li><b>Twee breuken:</b> F<sub>v</sub> / 1 = k · Δl / 1. <i>Waarom / 1?</i> Zo heeft elke kant een teller en een noemer.</li>' \
'<li><b>Kruisproduct:</b> F<sub>v</sub> · 1 = k · Δl · 1, dus F<sub>v</sub> = k · Δl.</li>' \
'<li><b>Delen:</b> Δl staat samen met k → deel door k: Δl = F<sub>v</sub> / k. <i>Waarom?</i> Zo staat Δl alleen.</li>' \
'<li><b>Invullen:</b> Δl = 4,0 N / 50 N/m = 0,080 m. <b>Controle:</b> N : N/m = m ✓</li></ol>' + \
kader('Ken dit · Een plus of een min in de formule', """<p>Het kruisproduct werkt pas als er <b>geen plus of min</b> meer naast de gezochte grootheid staat.</p>
<ol><li>Breng eerst de term met de plus of min naar de <b>andere kant</b>: een plus wordt daar een <b>min</b>, een min wordt een <b>plus</b>.</li>
<li>Zet <b>haakjes</b> rond wat nu samen staat.</li><li>Gebruik daarna het kruisproduct.</li></ol>
<p>Lengte van een veer: l = l<sub>0</sub> + F<sub>v</sub> / k, gezocht F<sub>v</sub>: l − l<sub>0</sub> = F<sub>v</sub> / k → (l − l<sub>0</sub>) / 1 = F<sub>v</sub> / k → <b>F<sub>v</sub> = k · (l − l<sub>0</sub>)</b></p>""") + \
LET + 'Vergeet de haakjes niet: k · (l − l<sub>0</sub>) is iets anders dan k · l − l<sub>0</sub>.</div>'
h1 = h1.replace(_MACHT, _MACHT + _OMV, 1)


r1 = oef('opl_x', 0, 'Welke weegschaal?', 'Op welke weegschaal (kleinste stap 1 g, 0,1 g of 0,01 g) werd telkens gemeten? Hoeveel BC heeft de meting?<ol class="deelvragen" type="a"><li>m = 23,40 g</li><li>m = 250 g</li><li>m = 7,5 g</li></ol>',
    [('a', 'twee cijfers na de komma: 0,01 g · 4 BC'), ('b', 'geen cijfers na de komma: 1 g · 3 BC'), ('c', 'één cijfer na de komma: 0,1 g · 2 BC')],
    'Het laatste cijfer toont de kleinste stap van het toestel.')
r2 = oef('opl_x', 0, '5 g of 5,0 g?', 'Yasmine weegt een sleutel op een labweegschaal. Het scherm toont 5,0 g. Ze noteert: m = 5 g.<ol class="deelvragen" type="a"><li>Wat is er fout?</li><li>Tussen welke waarden ligt de echte massa als je 5,0 g noteert? En als je 5 g noteert?</li></ol>',
    [('a', 'Ze laat de nul weg. Die nul is beduidend: het toestel meet tot op 0,1 g.'), ('b', '5,0 g: tussen 4,95 g en 5,05 g · 5 g: tussen 4,5 g en 5,5 g')],
    'Noteer altijd alle cijfers die het toestel toont: m = 5,0 g.')
r3 = oef('opl_x', 0, 'Beduidende cijfers tellen', 'Hoeveel BC heeft elk getal?<ol class="deelvragen" type="a"><li>2,05 m</li><li>0,0070 kg</li><li>12,00 s</li><li>3,40 · 10<sup>3</sup> N</li><li>1200 m (wat is hier het probleem?)</li></ol>',
    [('a', '3 BC (de nul tussen 2 en 5 telt)'), ('b', '2 BC (7 en de laatste 0; de nullen vooraan tellen niet)'), ('c', '4 BC'), ('d', '3 BC'), ('e', 'Je weet niet of de nullen achteraan gemeten zijn: 2, 3 of 4 BC. Schrijf 1,2 · 10<sup>3</sup> m of 1,20 · 10<sup>3</sup> m.')],
    'Nullen vooraan tellen niet. Nullen tussen cijfers en achteraan na de komma tellen wel.')
r4 = oef('opl_x', 0, 'Rekenen met machten van 10', 'Bereken. Schrijf de uitkomst in wetenschappelijke notatie, met het juiste aantal BC.<ol class="deelvragen" type="a"><li>10<sup>5</sup> · 10<sup>3</sup></li><li>10<sup>8</sup> : 10<sup>2</sup></li><li>(2,0 · 10<sup>3</sup>) · (3,0 · 10<sup>4</sup>)</li><li>(8,4 · 10<sup>6</sup>) : (2,0 · 10<sup>2</sup>)</li><li>(5,0 · 10<sup>3</sup>) · (4,0 · 10<sup>2</sup>)</li></ol>',
    [('a', '10<sup>5+3</sup> = 10<sup>8</sup>'), ('b', '10<sup>8−2</sup> = 10<sup>6</sup>'), ('c', '2,0 · 3,0 = 6,0 en 10<sup>3+4</sup> → 6,0 · 10<sup>7</sup>'), ('d', '8,4 : 2,0 = 4,2 en 10<sup>6−2</sup> → 4,2 · 10<sup>4</sup>'), ('e', '5,0 · 4,0 = 20 en 10<sup>5</sup> → 20 · 10<sup>5</sup> = 2,0 · 10<sup>6</sup>')],
    'Getallen vooraan apart rekenen, exponenten optellen of aftrekken, en het getal vooraan tussen 1 en 10 brengen.')
r5 = oef('opl_x', 0, 'Omzetten zonder BC te verliezen', 'Zet om naar de SI-eenheid. Het aantal BC blijft gelijk. Gebruik wetenschappelijke notatie waar nodig.<ol class="deelvragen" type="a"><li>350 g</li><li>2,50 km</li><li>45,0 mm</li><li>12 µs</li></ol>',
    [('a', '0,350 kg (3 BC)'), ('b', '2,50 · 10<sup>3</sup> m (3 BC; 2500 m zou onduidelijk zijn)'), ('c', '0,0450 m of 4,50 · 10<sup>−2</sup> m (3 BC)'), ('d', '12 · 10<sup>−6</sup> s = 1,2 · 10<sup>−5</sup> s (2 BC)')],
    'Bij omzetten verandert de eenheid, niet de nauwkeurigheid.')
R_OEF = [r1, r2, r3, r4, r5]

# ---------- volume meten ----------
def _schaal(x, ytop, h, lo, hi, stap, groot, niveau, breed=60, fmt=None, opl=False, vloei='#bfdbfe'):
    """ingezoomde schaal van een meetglas: streepjes per stap, getal per groot, vloeistof met meniscus (onderkant op niveau)"""
    fmt = fmt or (lambda v: f'{v:g}'.replace('.', ','))
    py = lambda v: ytop + h - (v - lo) / (hi - lo) * h
    yl = py(niveau); x0, x1 = x - breed / 2, x + breed / 2
    o = f'<path d="M{x0},{ytop + h + 10} L{x0},{yl - 10} Q{x},{yl + 10} {x1},{yl - 10} L{x1},{ytop + h + 10} Z" fill="{vloei}"/>'
    o += f'<line x1="{x0}" y1="{ytop - 10}" x2="{x0}" y2="{ytop + h + 10}" stroke="#475569" stroke-width="2"/><line x1="{x1}" y1="{ytop - 10}" x2="{x1}" y2="{ytop + h + 10}" stroke="#475569" stroke-width="2"/>'
    n = round((hi - lo) / stap)
    for k in range(n + 1):
        v = lo + k * stap; y = py(v); lang = abs(round(v / groot) * groot - v) < stap / 10
        o += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + (breed * 0.45 if lang else breed * 0.25):.1f}" y2="{y:.1f}" stroke="#1f2937" stroke-width="{1.4 if lang else 0.9}"/>'
        if lang: o += t(x0 - 6, y + 4, fmt(v), INK, 'end', 11, 600)
    o += t(x0 - 6, ytop - 14, 'mL', GRIJS, 'end', 11, 700)
    if opl:
        o += f'<line x1="{x1 + 4}" y1="{yl:.1f}" x2="{x1 + 22}" y2="{yl:.1f}" stroke="#dc2626" stroke-width="1.5"/>' + t(x1 + 26, yl + 4, fmt(niveau) + ' mL', '#dc2626', 'start', 12, 700)
    return o

VL = '#bfdbfe'; GLAS = '#475569'
def _ticks(xl, py, lo, hi, stap, groot, label, lengte, fs=10):
    o = ''; n = round((hi - lo) / stap)
    for k in range(n + 1):
        v = lo + k * stap; y = py(v); lang = abs(round(v / groot) * groot - v) < stap / 10
        o += f'<line x1="{xl}" y1="{y:.1f}" x2="{xl + (lengte if lang else lengte * 0.55):.1f}" y2="{y:.1f}" stroke="#1f2937" stroke-width="{1.2 if lang else 0.8}"/>'
        if abs(round(v / label) * label - v) < stap / 10:
            o += t(xl - 5, y + 3.5, f'{v:g}'.replace('.', ','), INK, 'end', fs, 600)
    return o
def _meniscus_vloeistof(x0, x1, yl, onder, diep=5):
    xm = (x0 + x1) / 2
    return f'<path d="M{x0},{onder} L{x0},{yl - diep} Q{xm},{yl + diep} {x1},{yl - diep} L{x1},{onder} Z" fill="{VL}"/>'
def _rood(x, y, tekst):
    return f'<line x1="{x}" y1="{y:.1f}" x2="{x + 16}" y2="{y:.1f}" stroke="#dc2626" stroke-width="1.5"/>' + t(x + 20, y + 4, tekst, '#dc2626', 'start', 12, 700)

def maatbeker(x, yb, niveau, opl=False):
    """brede maatbeker (250 mL, streepjes per 25 mL) met tuitje, dicht onderaan"""
    W, H = 130, 150; x0, x1, yt = x - W / 2, x + W / 2, yb - H
    py = lambda v: yb - 10 - v / 250 * (H - 30)
    o = f'<path d="M{x0 + 1},{yb - 9} Q{x0 + 1},{yb - 1} {x0 + 9},{yb - 1} L{x1 - 9},{yb - 1} Q{x1 - 1},{yb - 1} {x1 - 1},{yb - 9} L{x1 - 1},{py(niveau) - 4} Q{x},{py(niveau) + 5} {x0 + 1},{py(niveau) - 4} Z" fill="{VL}"/>'
    o += f'<path d="M{x0 - 9},{yt - 6} Q{x0 - 2},{yt - 2} {x0},{yt + 6} L{x0},{yb - 9} Q{x0},{yb} {x0 + 9},{yb} L{x1 - 9},{yb} Q{x1},{yb} {x1},{yb - 9} L{x1},{yt}" fill="none" stroke="{GLAS}" stroke-width="2.2"/>'
    o += _ticks(x0, py, 0, 250, 25, 50, 50, 20)
    o += t(x0 - 5, py(250) - 14, 'mL', GRIJS, 'end', 10, 700)
    if opl: o += _rood(x1 + 4, py(niveau), f'{niveau:g} mL'.replace('.', ','))
    return o

def maatcilinder(x, yb, niveau, opl=False):
    """maatcilinder (25 mL, streepjes per 1 mL) op een voetje, dicht onderaan, met tuitje"""
    W, H = 44, 230; x0, x1, yt = x - W / 2, x + W / 2, yb - H
    py = lambda v: yb - 22 - v / 25 * (H - 45)
    o = _meniscus_vloeistof(x0 + 1, x1 - 1, py(niveau), yb - 13, 4)
    o += f'<path d="M{x0 - 6},{yt - 4} Q{x0},{yt} {x0},{yt + 6} L{x0},{yb - 12} M{x1},{yt} L{x1},{yb - 12} M{x0},{yb - 12} L{x1},{yb - 12}" fill="none" stroke="{GLAS}" stroke-width="2"/>'
    o += f'<path d="M{x - 42},{yb} L{x + 42},{yb} L{x + 34},{yb - 12} L{x - 34},{yb - 12} Z" fill="#94a3b8" stroke="{GLAS}" stroke-width="1.2"/>'
    o += _ticks(x0, py, 0, 25, 1, 5, 5, 16)
    o += t(x0 - 5, py(25) - 14, 'mL', GRIJS, 'end', 10, 700)
    if opl: o += _rood(x1 + 4, py(niveau), f'{niveau:g} mL'.replace('.', ','))
    return o

def pipet(x, yb, niveau, opl=False):
    """smalle pipet (2 mL, streepjes per 0,1 mL) met spitse punt onderaan"""
    W, H = 14, 240; x0, x1, yt = x - W / 2, x + W / 2, yb - H
    pt = yb - 40   # begin van de punt
    py = lambda v: pt - 14 - v / 2 * (H - 75)
    yl = py(niveau)
    o = f'<path d="M{x0 + 1},{yl - 2} Q{x},{yl + 3} {x1 - 1},{yl - 2} L{x1 - 1},{pt} L{x + 1},{yb - 2} L{x - 1},{yb - 2} L{x0 + 1},{pt} Z" fill="{VL}"/>'
    o += f'<path d="M{x0},{yt} L{x0},{pt} L{x - 1.5},{yb} M{x1},{yt} L{x1},{pt} L{x + 1.5},{yb}" fill="none" stroke="{GLAS}" stroke-width="1.8"/>'
    o += _ticks(x0, py, 0, 2, 0.1, 0.5, 0.5, 10)
    o += t(x0 - 5, py(2) - 14, 'mL', GRIJS, 'end', 10, 700)
    if opl: o += _rood(x1 + 4, yl, f'{niveau:g} mL'.replace('.', ','))
    return o

fig_volume = svg('<rect width="600" height="330" fill="#fff"/>'
    + maatbeker(120, 260, 150) + maatcilinder(320, 260, 9) + pipet(500, 260, 0.7)
    + t(120, 284, 'maatbeker', INK, 'middle', 13, 700) + t(120, 302, 'kleinste stap: 25 mL', INK, 'middle', 12, 600) + t(120, 320, 'ruw: ongeveer afmeten', GRIJS, 'middle', 11, 600)
    + t(320, 284, 'maatcilinder', INK, 'middle', 13, 700) + t(320, 302, 'kleinste stap: 1 mL', INK, 'middle', 12, 600) + t(320, 320, 'nauwkeuriger', GRIJS, 'middle', 11, 600)
    + t(500, 284, 'pipet', INK, 'middle', 13, 700) + t(500, 302, 'kleinste stap: 0,1 mL', INK, 'middle', 12, 600) + t(500, 320, 'het nauwkeurigst', GRIJS, 'middle', 11, 600), 600, 330)

def _oog_lijn(x, y):
    return f'<line x1="{x}" y1="{y}" x2="{x + 150}" y2="{y}" stroke="#059669" stroke-width="1.4" stroke-dasharray="5 4"/>'
fig_meniscus = svg('<rect width="600" height="230" fill="#fff"/>'
    + _schaal(250, 30, 170, 60, 70, 1, 5, 64, 70)
    + _oog_lijn(160, 30 + 170 - 4 / 10 * 170) + t(150, 30 + 170 - 4 / 10 * 170 + 4, 'ooghoogte', '#059669', 'end', 12, 700)
    + f'<line x1="300" y1="{30 + 170 - 0.4 * 170:.1f}" x2="330" y2="{30 + 170 - 0.4 * 170:.1f}" stroke="#dc2626" stroke-width="1.5"/>'
    + t(336, 30 + 170 - 0.4 * 170 + 4, 'onderkant van de meniscus: 64 mL', '#dc2626', 'start', 13, 700), 600, 230)

MEN_FIG = figuur(fig_meniscus, 'Ingezoomd op een maatcilinder. Kleinste stap: 1 mL. Je leest af op ooghoogte, aan de onderkant van de meniscus.')
_VOL = '''<h3>Een volume meten</h3>
<p><b>Het idee.</b> Een volume meet je met een meetglas. Hoe smaller het glas en hoe fijner de streepjes, hoe nauwkeuriger.</p>''' + \
figuur(fig_volume, 'Drie meetglazen voor een volume. Het smalste glas heeft de fijnste streepjes.') + \
kader('Ken dit · Een volume aflezen', '''<ul><li>Zoek de <b>kleinste stap</b>: hoeveel mL is er tussen twee streepjes?</li>
<li>Kijk op <b>ooghoogte</b>, niet van boven of van onder.</li>
<li>Het wateroppervlak is wat gebogen: de <b>meniscus</b>. Lees af aan de <b>onderkant</b> van de meniscus.</li>
<li>Noteer tot op de kleinste stap: maatcilinder 64 mL, pipet 1,6 mL.</li></ul>''') + \
MEN_FIG + \
LET + 'Een maatbeker of een erlenmeyer heeft maar een paar streepjes. Die gebruik je om <b>ongeveer</b> af te meten, niet om nauwkeurig te meten.</div>'

h1 = h1.replace('<h3>Beduidende cijfers</h3>', _VOL + '<h3>Beduidende cijfers</h3>', 1)

def f_vol_oef(opl):
    o = '<rect width="600" height="300" fill="#fff"/>'
    o += t(110, 22, 'a) maatcilinder', INK, 'middle', 13, 700) + maatcilinder(110, 285, 17, opl)
    o += t(300, 22, 'b) pipet', INK, 'middle', 13, 700) + pipet(300, 285, 1.6, opl)
    o += t(450, 22, 'c) maatbeker', INK, 'middle', 13, 700) + maatbeker(450, 285, 200, opl)
    return svg(o, 600, 300)
r6 = oef_fig('opl_x', 0, 'Een volume aflezen', 'Hoe groot is de kleinste stap? Lees het volume af en noteer het met de juiste nauwkeurigheid. Hoeveel BC heeft je meting?', f_vol_oef(False),
    [('a', 'kleinste stap 1 mL · V = 17 mL · 2 BC'), ('b', 'kleinste stap 0,1 mL · V = 1,6 mL · 2 BC'), ('c', 'kleinste stap 25 mL · V = 200 mL, maar alleen ongeveer: een maatbeker is niet nauwkeurig')],
    'Lees af aan de onderkant van de meniscus, tot op de kleinste stap.', f_vol_oef(True))
r7 = oef('opl_x', 0, 'Welk meetglas kies je?', 'Welk meetglas (maatbeker, maatcilinder of pipet) kies je? Leg uit.<ol class="deelvragen" type="a"><li>Je hebt ongeveer 200 mL water nodig om een plant water te geven in het labo.</li><li>Je moet precies 2,5 mL van een oplossing afmeten.</li><li>Je meet het volume van een steen: hoeveel stijgt het water? (ongeveer 20 mL)</li></ol>',
    [('a', 'maatbeker: ongeveer is genoeg'), ('b', 'pipet: kleine hoeveelheid, tot op 0,1 mL'), ('c', 'maatcilinder: nauwkeurig tot op 1 mL, en de steen past erin')],
    'Kies het meetglas dat nauwkeurig genoeg is voor wat je wil weten.')
R_OEF += [r6, r7]
