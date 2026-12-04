# Cursus fysica 3NW · Thema 4 Snelheid (hoofdstuk 1 en 2), nieuw formaat.
# Gebruik:  cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/nw3_snelheid.py
# Vertrekt van de 3ASO-cursus (snelheid_3aso.py) en voegt de NW-leerstof toe: bewegingstoestanden in x(t) en v(t)
# (ook versnellen en vertragen), van x(t) naar v(t) en de oppervlakte onder de v(t)-grafiek als verplaatsing.
B0 = '/home/claude/toolswetenschappen/_bron/cursus/'
_src = open(B0 + 'snelheid_3aso.py', encoding='utf-8').read().split('# ------------------------------------------------------------------ bouwen')[0]
exec(_src)
NWL = lambda s: s.replace('snelheid-3aso.html', 'snelheid-afgelegde-weg.html')
delen = [(k, NWL(v)) for k, v in delen]
oefs = NWL(oefs)

LD = LD.replace('<li>het begrip <b>snelheid</b> uitleggen;</li>', '<li>het begrip <b>snelheid</b> uitleggen en snelheid omzetten van <b>m/s</b> naar <b>km/h</b> en omgekeerd;</li>')
LD = LD.replace('</ul>', '<li>een x(t)- en een v(t)-grafiek interpreteren naar <b>bewegingstoestanden</b>;</li><li>een x(t)-grafiek omvormen naar een <b>v(t)-grafiek</b>;</li>'
                '<li>de <b>oppervlakte onder de v(t)-grafiek</b> interpreteren als een verplaatsing.</li></ul>')

# ------------------------------------------------------------------ figuren
def mini2(titel, pad, as_y, x0):
    o = f'<g transform="translate({x0},0)">' + pijl(30, 130, 150, 130) + pijl(30, 130, 30, 20)
    o += tx(148, 148, 't', INK, 'end', 12) + tx(36, 22, as_y, INK, 'start', 12) + tx(90, 168, titel, INK, 'middle', 12)
    return o + f'<path d="{pad}" fill="none" stroke="{BLAUW}" stroke-width="3.5"/></g>'
def toestanden(as_y):
    if as_y == 'x':
        paden = ['M30,90 L140,90', 'M30,120 L140,40', 'M30,120 Q110,118 140,40', 'M30,120 Q50,45 140,40']
    else:
        paden = ['M30,128 L140,128', 'M30,80 L140,80', 'M30,120 L140,40', 'M30,40 L140,120']
    titels = ['rust', 'ERB (eenparig)', 'versnellen', 'vertragen']
    return svg(''.join(mini2(ti, p, as_y + '(t)' if False else as_y, i * 160) for i, (ti, p) in enumerate(zip(titels, paden))), 640, 176)
G_OPP = grafiek([(0, 15), (20, 15)], 40, 20, 10, 5, 'v (m/s)', extra=lambda X0, Y0, sx, sy:
                f'<rect x="{X0:.1f}" y="{Y0 - 15*sy:.1f}" width="{20*sx:.1f}" height="{15*sy:.1f}" fill="#86efac" opacity=".55"/>'
                + tx(X0 + 10 * sx, Y0 - 7 * sy, 'Δx = 15 m/s · 20 s = 300 m', '#166534', 'middle', 13))
G_V8 = grafiek([(0, 8), (30, 8)], 50, 10, 10, 2, 'v (m/s)', extra=lambda X0, Y0, sx, sy: lijn(X0 + 30 * sx, Y0, X0 + 50 * sx, Y0, BLAUW, 3.5) + lijn(X0 + 30 * sx, Y0 - 8 * sy, X0 + 30 * sx, Y0, BLAUW, 1.5, '4 4'))
G_ABCD = grafiek([(0, 0), (10, 0)], 50, 400, 10, 100, extra=lambda X0, Y0, sx, sy:
                 f'<path d="M{X0+10*sx:.1f},{Y0:.1f} Q{X0+20*sx:.1f},{Y0:.1f} {X0+25*sx:.1f},{Y0-100*sy:.1f}" fill="none" stroke="{BLAUW}" stroke-width="3.5"/>'
                 + lijn(X0 + 25 * sx, Y0 - 100 * sy, X0 + 40 * sx, Y0 - 300 * sy, BLAUW, 3.5)
                 + f'<path d="M{X0+40*sx:.1f},{Y0-300*sy:.1f} Q{X0+45*sx:.1f},{Y0-360*sy:.1f} {X0+50*sx:.1f},{Y0-360*sy:.1f}" fill="none" stroke="{BLAUW}" stroke-width="3.5"/>'
                 + ''.join(tx(X0 + a * sx, Y0 - b * sy, s_, ROOD, 'middle', 14) for a, b, s_ in ((5, 25, 'A'), (19, 70, 'B'), (31, 235, 'C'), (46, 380, 'D'))))

d6 = f'''<p>Uit de vorm van de grafiek lees je hoe een voorwerp beweegt: de <b>bewegingstoestand</b>.</p>
{figuur(toestanden('x'), 'x(t): horizontaal = rust; schuine rechte = ERB; steeds steiler = versnellen; steeds minder steil = vertragen.')}
{figuur(toestanden('v'), 'v(t): op de tijdas = rust; horizontaal = ERB; stijgend = versnellen; dalend = vertragen.')}
{kader('Van x(t) naar v(t)', '<p>Bereken voor elk <b>recht stuk</b> van de x(t)-grafiek de helling Δx/Δt. Dat is de snelheid in dat stuk. Teken ze als <b>horizontale stukken</b> in de v(t)-grafiek.</p>')}
{kader('Oppervlakte onder de v(t)-grafiek', '<p>De <b>oppervlakte</b> tussen de v(t)-grafiek en de tijdas is de <b>verplaatsing Δx</b>.</p><p>Bij een ERB is dat een rechthoek: Δx = v · Δt.</p>')}
{figuur(G_OPP, 'De groene rechthoek: 15 m/s · 20 s = 300 m. Dat is de verplaatsing van de tram van Halte A naar Halte B.')}
{tool('snelheid-afgelegde-weg.html#s4', 'Oefen met x(t)- en v(t)-grafieken in de tool')}'''
delen.append(('Bewegingstoestanden en de oppervlakte onder v(t)', d6))
NRS = NRS + ['2.2']
C['delen'].append(D('In de vorm van een grafiek lees je de bewegingstoestand. De oppervlakte onder de v(t)-grafiek is de verplaatsing.',
   ('Verplaatsing uit een v(t)-grafiek', 'Een fietser rijdt 30 s met 8 m/s en staat dan 20 s stil. Hoe groot is zijn verplaatsing?',
    [('Grafiek', 'eerst een horizontale lijn op 8 m/s, dan een lijn op de tijdas.'), ('Oppervlakte', 'rechthoek: 8 m/s · 30 s = 240 m, want oppervlakte = verplaatsing.'), ('Stilstand', 'de oppervlakte is 0: geen verplaatsing. Totaal: 240 m.')]),
   [('Waarom is de oppervlakte onder een v(t)-grafiek een verplaatsing?', 'De hoogte is een snelheid (m/s), de breedte een tijdsverloop (s): v · Δt = Δx in m.'),
    ('Een v(t)-grafiek is 4,0 s lang horizontaal op 3,0 m/s. Bereken de verplaatsing met de oppervlakte.', 'De oppervlakte is een rechthoek: Δx = 3,0 m/s · 4,0 s = 12 m.')],
   ([('Helling van een x(t)-grafiek = …', 'de snelheid')], [('Stijgende v(t)-lijn: …', 'versnellen', 'ERB'), ('v = 5 m/s gedurende 10 s: Δx?', '50 m')],
    [('Oppervlakte onder v(t) = …', 'de verplaatsing')]),
   'Een <b>stijgende rechte</b> in x(t) is een ERB, maar in v(t) is het <b>versnellen</b>. Kijk altijd eerst welke grootheid op de as staat.'))
C['begrip'] += [('bewegingstoestand', 'rust, ERB, versnellen of vertragen'), ('oppervlakte onder v(t)', 'de verplaatsing Δx')]

extra_oef = (oef('opl_7', 7, 'Bewegingstoestanden herkennen', 'Bekijk de x(t)-grafiek van een scooter. Welke bewegingstoestand hoort bij A, B, C en D?' + figuur(G_ABCD, ''),
                 [('A', 'rust: horizontaal'), ('B', 'versnellen: steeds steiler'), ('C', 'ERB: schuine rechte'), ('D', 'vertragen: steeds minder steil, tot stilstand')], 'Kijk naar de helling en hoe ze verandert.')
             + oef('opl_8', 8, 'Oppervlakte onder de v(t)-grafiek', 'Bekijk de v(t)-grafiek van een fietser.' + figuur(G_V8, '') + 'a) Wat doet de fietser na 30 s?<br>b) Bereken zijn verplaatsing in de hele beweging.',
                   [('a', 'hij staat stil: v = 0 m/s'), ('b', 'oppervlakte = 8 m/s · 30 s = 240 m; daarna 0 m: totaal 240 m')], 'Δx = 240 m.'))
oefs = oefs.replace(tool('snelheid-afgelegde-weg.html', 'Oefen verder in de tool'), extra_oef + tool('snelheid-afgelegde-weg.html', 'Oefen verder in de tool'))
samenv = samenv.replace('<b>Helling = Δx/Δt = snelheid</b>.</p>', '<b>Helling = Δx/Δt = snelheid</b>.</p><p><b>Bewegingstoestanden</b>: x(t) steeds steiler = versnellen, steeds minder steil = vertragen; v(t) stijgend = versnellen, dalend = vertragen. <b>Oppervlakte onder v(t) = verplaatsing</b>.</p>')

# ------------------------------------------------------------------ bouwen
blokken = [blok('lesdoelen', '', 'Lesdoelen', LD), blok('voorkennis', '', 'Voorkennis', VK)]
for i, (k, inh) in enumerate(delen, start=1):
    inh = deel(inh, C['delen'][i - 1], i)
    if i == 1: inh = EDI_CSS + inh
    blokken.append(blok(f'deel{i}', NRS[i - 1], k, inh, f'deel{i}'))
oefs += zinnen_oef('cursus-snelheid.html', False, oefs.count('class="oef"') + 1)
blokken += [blok('oefeningen', '', 'Oefeningen op papier', oefs + uitdagingen(C['uitd'], False), 'oefeningen'),
            blok('begrippen', '', 'Begrippenlijst', begrippen(C['begrip'])),
            blok('samenvatting', '', 'Samenvatting', samenv, 'samenvatting')]
BM.bouw('cursus-snelheid.html', 'Fysica 3de jaar · Thema 4 Snelheid · Hoofdstuk 1 en 2', 'Snelheid',
        'Werk dit thema samen met de tool <a href="snelheid-afgelegde-weg.html">Snelheid en afgelegde weg</a>. Oefeningen maak je op papier. De oplossingen staan online, zodra ze in de les besproken zijn.',
        blokken, vrijgave(blokken, delen), [])
print('gemaakt: cursus-snelheid.html')
