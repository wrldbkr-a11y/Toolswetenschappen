"""Grafieken lezen in stappen (3NW Snelheid): van één stuk per grafiek, over twee stukken, naar vier stukken (toetsvorm).
Oefening 7 (x(t)) wordt vervangen; oefening 13 (v(t)) komt na oefening 12. Idempotent (markers <!--graf:N-->).
Draai na de cursusbouw, vóór lettertype.py.
"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
F = 'Atkinson Hyperlegible,sans-serif'
INK, DIM, ROOS, LIJN = '#1D2A36', '#64748b', '#e5e7eb', '#2563eb'


def grafiek(x, y, w, h, tmax, ymax, tstap, ystap, ylab, punten=None, pad=None, letters=(), titel=None):
    """Assenstelsel met ruitjes. punten: [(t, y), ...] (rechte stukken); pad: functie t -> y (kromme)."""
    X = lambda t: x + t / tmax * w
    Y = lambda v: y + h - v / ymax * h
    o = []
    if titel: o.append(f'<text x="{x}" y="{y-26}" font-size="13" font-weight="700" fill="{INK}" font-family="{F}">{titel}</text>')
    for t in range(0, tmax + 1, tstap):
        o.append(f'<line x1="{X(t):.1f}" y1="{y}" x2="{X(t):.1f}" y2="{y+h}" stroke="{ROOS}"/>')
        o.append(f'<text x="{X(t):.1f}" y="{y+h+14}" font-size="10" fill="{DIM}" text-anchor="middle" font-family="{F}">{t}</text>')
    v = 0
    while v <= ymax + 1e-9:
        o.append(f'<line x1="{x}" y1="{Y(v):.1f}" x2="{x+w}" y2="{Y(v):.1f}" stroke="{ROOS}"/>')
        o.append(f'<text x="{x-5}" y="{Y(v)+3.5:.1f}" font-size="10" fill="{DIM}" text-anchor="end" font-family="{F}">{v:g}</text>')
        v += ystap
    o.append(f'<path d="M{x} {y-8} V{y+h} H{x+w+10}" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<text x="{x+w+10}" y="{y+h+28}" font-size="11" fill="{INK}" text-anchor="end" font-family="{F}">t (s)</text>')
    o.append(f'<text x="{x+4}" y="{y-10}" font-size="11" fill="{INK}" font-family="{F}">{ylab}</text>')
    if punten:
        o.append('<polyline points="' + ' '.join(f'{X(t):.1f},{Y(v):.1f}' for t, v in punten) + f'" fill="none" stroke="{LIJN}" stroke-width="3" stroke-linejoin="round"/>')
    if pad:
        o.append('<polyline points="' + ' '.join(f'{X(t/10):.1f},{Y(pad(t/10)):.1f}' for t in range(0, tmax * 10 + 1)) + f'" fill="none" stroke="{LIJN}" stroke-width="3"/>')
    for (t, v, L) in letters:
        o.append(f'<rect x="{X(t)-10:.1f}" y="{Y(v)-26:.1f}" width="20" height="18" rx="3" fill="#fff" stroke="{INK}" stroke-width="1"/>'
                 f'<text x="{X(t):.1f}" y="{Y(v)-12.5:.1f}" font-size="12" font-weight="700" text-anchor="middle" fill="{INK}" font-family="{F}">{L}</text>')
    return ''.join(o)


def svg(w, h, inhoud):
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{inhoud}</svg>'


def vier_mini(soort):
    """Vier kleine grafieken met één stuk, met een schrijflijn eronder."""
    o = []
    for k, (titel, pts, pad) in enumerate(soort):
        x = 50 + k * 195
        o.append(grafiek(x, 40, 140, 100, 10, 10 if soort is VT else 100, 5, 5 if soort is VT else 50,
                         'v (m/s)' if soort is VT else 'x (m)', punten=pts, pad=pad, titel=titel))
        o.append(f'<line x1="{x}" y1="196" x2="{x+140}" y2="196" stroke="{DIM}" stroke-dasharray="2 3"/>')
    return svg(820, 210, ''.join(o))


XT = [('1', [(0, 40), (10, 40)], None), ('2', [(0, 10), (10, 90)], None),
      ('3', [(0, 90), (10, 20)], None), ('4', None, lambda t: 5 + 0.85 * t * t)]
VT = [('1', [(0, 6), (10, 6)], None), ('2', [(0, 0), (10, 0)], None),
      ('3', [(0, 1), (10, 9)], None), ('4', [(0, 9), (10, 2)], None)]


def oef(nr, titel, intro, delen, figs, stappen, besluit, lk):
    li = ''.join(f'<p><b>{"abcdef"[k]})</b> {d}</p>' + (f'<figure class="figuur">{figs[k]}</figure>' if figs[k] else '') for k, d in enumerate(delen))
    st = ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen)
    return (f'<!--graf:{nr}--><div class="oef" data-vrij="opl_{nr}">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n'
            f'  <div class="tekst"><p>{intro}</p>{li}'
            f'<div class="edi"><div class="kop">Opbouw (alleen voor de leerkracht)</div><p>{lk}</p></div></div>\n'
            f'  <div class="onder" style="margin-top:8px"></div>\n'
            f'  <div class="redenering"><ol>{st}</ol><div class="besluit">{besluit}</div></div>\n</div><!--/graf:{nr}-->')


FR = lambda t, n: f'<span class="fr"><span>{t}</span><span>{n}</span></span>'

x2 = svg(420, 200, grafiek(50, 30, 320, 130, 40, 300, 10, 100, 'x (m)', punten=[(0, 0), (20, 200), (40, 200)]))
x4 = svg(560, 230, grafiek(50, 30, 460, 160, 45, 400, 5, 50, 'x (m)', punten=[(0, 0), (10, 100), (25, 100), (35, 400), (45, 300)],
                           letters=[(5, 50, 'A'), (17.5, 100, 'B'), (30, 250, 'C'), (40, 350, 'D')]))
v2 = svg(420, 200, grafiek(50, 30, 320, 130, 40, 8, 10, 2, 'v (m/s)', punten=[(0, 0), (10, 6), (40, 6)]))
v4 = svg(560, 230, grafiek(50, 30, 460, 160, 40, 10, 5, 2, 'v (m/s)', punten=[(0, 0), (8, 6), (25, 6), (30, 8), (38, 3)],
                           letters=[(4, 3, 'A'), (16.5, 6, 'B'), (27.5, 7, 'C'), (34, 5.5, 'D')]))

OEF = {
    '7': oef('7', 'Grafieken lezen in stappen: de x(t)-grafiek',
             'Je leest x(t)-grafieken eerst met één stuk, dan met twee en daarna met vier stukken. '
             'Kies telkens uit: <b>stilstand</b>, <b>ERB vooruit</b>, <b>ERB terug</b>, <b>versnellen</b> of <b>vertragen</b>.',
             ['Welke bewegingstoestand hoort bij elke grafiek? Schrijf ze onder de grafiek.',
              'Wat doet het voorwerp vóór en na 20 s? Wat verandert er op 20 s?',
              'De grafiek toont de rit van een trein. (1) Welke bewegingstoestand hoort bij A, B, C en D? '
              '(2) Bereken de snelheid in deel A en in deel C. (3) Amir zegt: "In deel D vertraagt de trein, want de lijn gaat naar beneden." Klopt dat? Leg uit.'],
             [vier_mini(XT), x2, x4],
             [('a', '1 stilstand (horizontale lijn: de positie verandert niet) · 2 ERB vooruit (stijgende rechte) · 3 ERB terug (dalende rechte) · 4 versnellen (kromme die steeds steiler wordt).'),
              ('b', 'Tot 20 s: ERB vooruit (stijgende rechte). Na 20 s: stilstand (horizontaal). Op 20 s stopt het voorwerp.'),
              ('c (1)', 'A: ERB vooruit · B: stilstand · C: ERB vooruit, sneller dan A (steiler) · D: ERB terug.'),
              ('c (2)', f'A: v = {FR("Δx","Δt")} = {FR("100 m","10 s")} = 10 m/s. C: v = {FR("400 m − 100 m","35 s − 25 s")} = {FR("300 m","10 s")} = 30 m/s.'),
              ('c (3)', 'Nee. D is een dalende <b>rechte</b>: de positie neemt elke seconde evenveel af. De trein rijdt dus met een constante snelheid terug (10 m/s). Vertragen zie je aan een kromme die vlakker wordt.')],
             'Recht = constante snelheid (steiler = sneller) · horizontaal = stilstand · dalend = terug · krom = versnellen of vertragen.',
             'Stap 1: één stuk per grafiek (herkennen) · stap 2: twee stukken (de overgang) · stap 3: vier stukken, toetsvorm. Valstrik in c (3): dalende rechte = ERB terug, niet vertragen.'),
    '13': oef('13', 'Grafieken lezen in stappen: de v(t)-grafiek',
              'Nu lees je v(t)-grafieken: eerst met één stuk, dan met twee en daarna met vier stukken. '
              'Kies telkens uit: <b>stilstand</b>, <b>ERB</b>, <b>versnellen</b> of <b>vertragen</b>. Let op: dit is een v(t)-grafiek, geen x(t)-grafiek.',
              ['Welke bewegingstoestand hoort bij elke grafiek? Schrijf ze onder de grafiek.',
               'Wat doet de fietser tot 10 s, en wat daarna?',
               'De grafiek toont de rit van een fietser. (1) Staat de fietser stil bij het begin? (2) Welke bewegingstoestand hoort bij A, B, C en D? '
               '(3) Op welk tijdstip rijdt de fietser het snelst? (4) Bereken de afgelegde weg in deel B.'],
              [vier_mini(VT), v2, v4],
              [('a', '1 ERB (horizontaal, boven de tijdas: de snelheid blijft gelijk) · 2 stilstand (v = 0) · 3 versnellen (stijgende lijn) · 4 vertragen (dalende lijn).'),
               ('b', 'Tot 10 s versnelt de fietser van 0 m/s tot 6 m/s. Daarna rijdt hij met een constante snelheid van 6 m/s (ERB).'),
               ('c (1)', 'Ja: op t = 0 s is v = 0 m/s.'),
               ('c (2)', 'A: versnellen · B: ERB (6 m/s) · C: versnellen · D: vertragen.'),
               ('c (3)', 'Op t = 30 s: daar is v het grootst (8 m/s).'),
               ('c (4)', 'De afgelegde weg is de oppervlakte onder de grafiek: een rechthoek. Δx = v · Δt = 6 m/s · (25 s − 8 s) = 6 m/s · 17 s = 102 m. Afronden: 1,0 · 10² m.')],
              'In een v(t)-grafiek: horizontaal = ERB (op de tijdas: stilstand) · stijgend = versnellen · dalend = vertragen · oppervlakte = afgelegde weg.',
              'Zelfde opbouw als oefening 7. Typische fout: een horizontale lijn in v(t) lezen als stilstand (dat is alleen zo op de tijdas), en een dalende lijn als "terug".'),
}


def vervang(s, nr, nieuw):
    m = re.search(rf'<!--graf:{nr}-->.*?<!--/graf:{nr}-->', s, re.S)
    if m: return s[:m.start()] + nieuw + s[m.end():]
    if f'<span class="nr">{nr}</span>' not in s:   # nieuwe oefening: na de vorige
        i = s.index(f'<span class="nr">{int(nr)-1}</span>'); j = s.rfind('<div class="oef"', 0, i)
        k, diep = j, 0
        for t in re.finditer(r'<div\b|</div>', s[j:]):
            diep += 1 if t.group(0) == '<div' else -1
            if diep == 0: k = j + t.end(); break
        return s[:k] + '\n' + nieuw + s[k:]
    i = s.index(f'<span class="nr">{nr}</span>'); j = s.rfind('<div class="oef"', 0, i)
    k, diep = j, 0
    for t in re.finditer(r'<div\b|</div>', s[j:]):
        diep += 1 if t.group(0) == '<div' else -1
        if diep == 0: k = j + t.end(); break
    return s[:j] + nieuw + s[k:]


f = R / 'cursus-snelheid.html'; s = f.read_text(encoding='utf-8')
for nr in ('7', '13'):
    s = vervang(s, nr, OEF[nr])
f.write_text(s, encoding='utf-8')
print('grafieken_reeks: oefening 7 en 13')

# schakelaars voor de vrijgave van de oplossingen (ontbrekend = altijd verborgen)
s = f.read_text(encoding='utf-8')
anker = "  opl_9: false,              // oplossing oefening 9\n"
if anker in s:
    extra = ''.join(f"  opl_{n}: false,             // oplossing oefening {n}\n" for n in (10, 11, 12, 13) if f'opl_{n}:' not in s)
    s = s.replace(anker, anker + extra, 1); f.write_text(s, encoding='utf-8')
