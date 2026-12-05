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
<tr><td>maatcilinder (100 mL)</td><td>1 mL</td><td>64 mL</td></tr></table>''' + \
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
