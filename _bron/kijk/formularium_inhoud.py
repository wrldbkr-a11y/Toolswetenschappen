# Formularium per cursus (MD 06.40: problemen oplossen met en zonder formularium; het formularium groeit doorheen het jaar).
# Per hoofdstuk: (grootheid of wet, formule als HTML, eenheden). Breuken met fr(teller, noemer): echte horizontale breukstreep.

def fr(t, n):
    return f'<span class="fr"><span>{t}</span><span>{n}</span></span>'

def s(x):
    return f'<sub>{x}</sub>'

VOORV = ('Voorvoegsels', 'G = 10⁹ · M = 10⁶ · k = 10³ · d = 10⁻¹ · c = 10⁻² · m = 10⁻³ · µ = 10⁻⁶ · n = 10⁻⁹', '')
SNEL = [
    ('Verplaatsing', f'Δx = x{s(2)} − x{s(1)}', 'm'),
    ('Tijdsverloop', f'Δt = t{s(2)} − t{s(1)}', 's'),
    ('Gemiddelde snelheid', f'v{s("gem")} = ' + fr('Δx', 'Δt'), 'm/s'),
    ('Snelheid omzetten', '1 m/s = 3,6 km/h', ''),
]

FORM = {
'fysica-3aso': [
    ('Thema 1 · H1 Rekenen in de fysica', [VOORV, ('Massa', '1 kg = 10³ g', '')]),
    ('Thema 1 · H2 Krachten', [('Lengte van de pijl', 'lengte = ' + fr('grootte', 'schaalwaarde'), 'cm')]),
    ('Thema 1 · H4 Zwaartekracht', [('Zwaartekracht', f'F{s("z")} = m · g', 'N (g = 9,81 N/kg)')]),
    ('Thema 1 · H5 Veerkracht', [('Veerkracht', f'F{s("v")} = k · Δl', 'N (k in N/m, Δl in m)')]),
    ('Thema 2 · H1 Basisbegrippen van een beweging', SNEL[:2]),
    ('Thema 2 · H2 Snelheid', SNEL[2:]),
],
'fysica-3nw': [
    ('Thema 1 · H2 Zien door weerkaatsing', [('Wet van de weerkaatsing', 'Î = R̂', '')]),
    ('Thema 2 · H1 Rekenen in de fysica', [VOORV, ('Massa', '1 kg = 10³ g', '')]),
    ('Thema 2 · H2 Krachten', [
        ('Lengte van de pijl', 'lengte = ' + fr('grootte', 'schaalwaarde'), 'cm'),
        ('Resulterende kracht, zelfde zin', f'F{s("r")} = F{s("1")} + F{s("2")}', 'N'),
        ('Resulterende kracht, tegengestelde zin', f'F{s("r")} = F{s("1")} − F{s("2")}', 'N'),
        ('Twee loodrechte krachten', f'F{s("r")}² = F{s("1")}² + F{s("2")}²', 'N')]),
    ('Thema 2 · H4 Zwaartekracht', [('Zwaartekracht', f'F{s("z")} = m · g', 'N (g = 9,81 N/kg)')]),
    ('Thema 2 · H5 Wrijvingskracht', [('Maximale statische wrijvingskracht', f'F{s("w,s,max")} = μ{s("s")} · F{s("N")}', 'N')]),
    ('Thema 2 · H6 Veerkracht', [('Veerkracht (wet van Hooke)', f'F{s("v")} = k · Δl', 'N (k in N/m, Δl in m)')]),
    ('Thema 2 · H7 Krachtmoment', [
        ('Krachtmoment', 'M = F · r (r = krachtarm)', 'N · m'),
        ('Schuine kracht op afstand l', 'M = F · l · sin α', 'N · m'),
        ('Momentenbalans', f'M{s("tegen wijzerzin")} = M{s("wijzerzin")}', '')]),
    ('Thema 3 · H1 Basisbegrippen van een beweging', SNEL[:2]),
    ('Thema 3 · H2 Snelheid', SNEL[2:]),
],
'fysica-4nw': [
    ('Thema 1 · H1 Druk bij vaste stoffen', [('Druk', 'p = ' + fr('F', 'A'), 'Pa = N/m²'), ('Oppervlakte', '1 m² = 10⁴ cm²', '')]),
    ('Thema 1 · H2 Druk bij gassen', [('Kracht door een gas', 'F = p · A', 'N'), ('Normdruk', f'p{s("0")} = 1013 hPa ≈ 1 bar', '')]),
    ('Thema 1 · H3 Druk bij vloeistoffen', [
        ('Hydrostatische druk', f'p{s("h")} = ρ · g · h', 'Pa'),
        ('Totale druk', f'p{s("tot")} = p{s("0")} + ρ · g · h', 'Pa'),
        ('Hydraulisch systeem', fr(f'F{s("1")}', f'A{s("1")}') + ' = ' + fr(f'F{s("2")}', f'A{s("2")}'), '')]),
    ('Thema 1 · H4 Archimedeskracht', [('Archimedeskracht', f'F{s("A")} = ρ{s("vl")} · g · V{s("ond")}', 'N')]),
    ('Thema 2 · H1 Energie in systemen', [
        ('Gravitationele potentiële energie', f'E{s("pot,g")} = m · g · h', 'J'),
        ('Kinetische energie', f'E{s("kin")} = ½ · m · v²', 'J'),
        ('Elastische potentiële energie', f'E{s("pot,el")} = ½ · k · Δl²', 'J')]),
    ('Thema 2 · H2 Arbeid en vermogen', [
        ('Arbeid', 'W = F · Δx · cos α', 'J'),
        ('Arbeid-energietheorema', f'W{s("res")} = ΔE{s("kin")}', 'J'),
        ('Vermogen', 'P = ' + fr('E', 'Δt'), 'W = J/s')]),
    ('Thema 2 · H3 Behoud van energie en rendement', [
        ('Behoud van energie', f'E{s("begin")} = E{s("eind")}', 'J'),
        ('Behoud van energie met wrijving', f'E{s("begin")} = E{s("eind")} + E{s("therm")}', 'J'),
        ('Energiedissipatie', f'E{s("dissipatie")} = E{s("toegevoerd")} − E{s("nuttig")}', 'J'),
        ('Rendement', 'η = ' + fr(f'E{s("nuttig")}', f'E{s("toegevoerd")}') + ' · 100 % = ' + fr(f'P{s("nuttig")}', f'P{s("toegevoerd")}') + ' · 100 %', '%')]),
    ('Thema 3 · H1 Warmte', [
        ('Temperatuur in kelvin', 'T = t + 273', 'K'),
        ('Warmte', 'Q = c · m · ΔT', 'J'),
        ('Warmtecapaciteit', 'C = c · m', 'J/°C'),
        ('Warmtebalans', f'Q{s("af")} = Q{s("op")}', '')]),
    ('Thema 3 · H2 Faseovergangen', [('Latente warmte', 'Q = m · L', 'J')]),
    ('Thema 3 · H3 De gaswetten', [
        ('Algemene gaswet', fr(f'p{s("1")} · V{s("1")}', f'T{s("1")}') + ' = ' + fr(f'p{s("2")} · V{s("2")}', f'T{s("2")}'), 'T in K'),
        ('Ideale gaswet', 'p · V = n · R · T', 'R = 8,31 J/(mol · K)'),
        ('Molair volume (0 °C en 1013 hPa)', f'V{s("m")} = 22,4 L/mol', '')]),
    ('Thema 4 · H2 Spanning en stroomsterkte', [
        ('Spanning', 'U = ' + fr('E', 'Q'), 'V = J/C'),
        ('Stroomsterkte', 'I = ' + fr('Q', 'Δt'), 'A = C/s')]),
    ('Thema 4 · H3 Enkelvoudige stroomkring', [
        ('Weerstand (wet van Ohm)', 'R = ' + fr('U', 'I'), 'Ω'),
        ('Geleidbaarheid', 'G = ' + fr('1', 'R'), 'S'),
        ('Elektrisch vermogen', 'P = U · I = R · I²', 'W'),
        ('Elektrische energie', 'E = P · Δt', 'J of kWh (1 kWh = 3,6 · 10⁶ J)')]),
    ('Thema 4 · H4 Schakelingen', [
        ('Serie', f'R{s("s")} = R{s("1")} + R{s("2")}', 'Ω'),
        ('Parallel', fr('1', f'R{s("s")}') + ' = ' + fr('1', f'R{s("1")}') + ' + ' + fr('1', f'R{s("2")}'), 'Ω')]),
],
'fysica-5wet': [
    ('Thema 1 · H1 Ladingen', [('Lading', 'Q = ±n · e', 'C (e = 1,602 · 10⁻¹⁹ C)')]),
    ('Thema 1 · H2 Krachten tussen ladingen', [('Wet van Coulomb', 'F = ' + fr(f'k · |Q{s("1")}| · |Q{s("2")}|', 'r²'), 'N (k = 8,99 · 10⁹ N · m²/C²)')]),
    ('Thema 1 · H3 Elektrisch veld', [
        ('Elektrische veldsterkte', 'E = ' + fr('F', f'Q{s("p")}'), 'N/C'),
        ('Veld van een puntlading', 'E = ' + fr(f'k · |Q{s("b")}|', 'r²'), 'N/C'),
        ('Kracht in een elektrisch veld', 'F = |Q| · E', 'N')]),
    ('Thema 1 · H4 Potentiaal', [
        ('Potentiële elektrische energie (homogeen veld)', f'E{s("pot,E")} = Q · E · d', 'J'),
        ('Potentiaal', 'V = ' + fr(f'E{s("pot")}', 'Q'), 'V'),
        ('Spanning', f'U{s("AB")} = V{s("A")} − V{s("B")}', 'V'),
        ('Homogeen veld tussen twee platen', 'E = ' + fr('U', 'd'), 'V/m = N/C'),
        ('Arbeid van het veld', f'W{s("veld")} = −ΔE{s("pot")}', 'J'),
        ('Energie van een versnelde lading', f'ΔE{s("kin")} = Q · U', 'J (1 eV = 1,602 · 10⁻¹⁹ J)')]),
    ('Thema 2 · H3 Gemengde schakelingen', [
        ('Wet van Ohm', 'U = R · I', 'V'),
        ('Serie', f'R{s("s")} = R{s("1")} + R{s("2")}', 'Ω'),
        ('Parallel', fr('1', f'R{s("s")}') + ' = ' + fr('1', f'R{s("1")}') + ' + ' + fr('1', f'R{s("2")}'), 'Ω')]),
    ('Thema 3 · H1 Magnetische verschijnselen', [
        ('Rechte geleider', 'B = ' + fr(f'μ{s("0")} · I', '2π · r'), 'T'),
        ('Spoel', 'B = ' + fr(f'μ{s("0")} · μ{s("r")} · N · I', 'l'), 'T (μ₀ = 4π · 10⁻⁷ T · m/A ≈ 1,257 · 10⁻⁶ T · m/A)')]),
    ('Thema 3 · H2 Kracht op een elektrische stroom', [
        ('Lorentzkracht op een geleider', f'F{s("L")} = B · I · l · sin α', 'N'),
        ('Lorentzkracht op een lading', f'F{s("L")} = Q · v · B · sin α', 'N'),
        ('Straal van de cirkelbaan (v ⊥ B)', 'r = ' + fr('m · v', '|Q| · B'), 'm')]),
    ('Thema 3 · H3 Elektromagnetische inductie', [
        ('Magnetische flux (alleen 5Wet)', 'Φ = B · A · cos α', 'Wb'),
        ('Wet van Faraday (alleen 5Wet)', f'U{s("ind")} = −' + fr('N · ΔΦ', 'Δt'), 'V'),
        ('Bewegende geleider (alleen 5Wet)', f'U{s("ind")} = B · l · v', 'V'),
        ('Transformator', fr(f'U{s("1")}', f'U{s("2")}') + ' = ' + fr(f'N{s("1")}', f'N{s("2")}'), '')]),
    ('Thema 4 · H1 Het atoommodel', [
        ('Massagetal', 'A = Z + N', ''),
        ('Energie van een foton (alleen 5Wet)', 'E = h · f', 'J (h = 6,63 · 10⁻³⁴ J · s)'),
        ('Foto-elektrisch effect (alleen 5Wet)', f'E{s("kin")} = h · f − W{s("u")}', 'J'),
        ('Foton en golflengte (alleen 5Wet)', 'E = ' + fr('h · c', 'λ'), 'J (c = 3,00 · 10⁸ m/s)'),
        ('Foton bij een sprong (alleen 5Wet)', f'E{s("foton")} = E{s("hoog")} − E{s("laag")}', 'J of eV'),
        ('Golflengte van De Broglie (alleen 5Wet)', 'λ = ' + fr('h', 'm · v'), 'm'),
        ('Atomaire massa-eenheid', '1 u = 1,660539 · 10⁻²⁷ kg', '')]),
    ('Thema 4 · H2 Verval van kernen', [
        ('Massadefect', f'Δm = Z · m{s("p")} + N · m{s("n")} − m{s("kern")}', 'u of kg'),
        ('Rustenergie', f'E{s("0")} = m · c²', 'J'),
        ('Bindingsenergie', f'E{s("b")} = Δm · c²', 'J (1 u · c² = 931,5 MeV)'),
        ('Halveringstijd', f'N = N{s("0")} · (½)<sup>n</sup>, n = ' + fr('t', f'T{s("½")}'), ''),
        ('Activiteit', f'A = A{s("0")} · (½)<sup>n</sup>', 'Bq')]),
    ('Thema 4 · H3 Radioactiviteit in de maatschappij', [
        ('Geabsorbeerde dosis', 'D = ' + fr('E', 'm'), 'Gy'),
        ('Equivalente dosis', f'H = w{s("R")} · D', 'Sv'),
        ('Effectieve dosis (E is hier geen veldsterkte)', f'E = w{s("T")} · H', 'Sv')]),
],
}

NAAM = {'fysica-3aso': 'Fysica 3ASO', 'fysica-3nw': 'Fysica 3NW', 'fysica-4nw': 'Fysica 4NW', 'fysica-5wet': 'Fysica 5Wet'}
