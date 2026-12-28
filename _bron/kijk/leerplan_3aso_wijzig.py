"""Wijzigingen in de inhoud en nieuwe oefeningen (3ASO, leerplan II-Nat'-d). Zie leerplan_3aso.py.

WIJZIG[pagina]    = lijst van (oud, nieuw) of functies s -> s (idempotent)
NIEUW_OEF[pagina] = lijst van (sleutel, na_nr, html); sleutel wordt data-vrij="opl_<sleutel>" en het nummer
"""
import re

F = 'font-family="Atkinson Hyperlegible,sans-serif"'
IDEE = ('<div class="idee" style="background:#FEF9C3;border-left:4px solid #CA8A04;border-radius:0 10px 10px 0;'
        'padding:10px 14px;margin:6px 0 14px"><b style="color:#854D0E">Het idee.</b> {}</div>')
LETOP = ('<div style="background:#FFF7ED;border-left:4px solid #D97706;border-radius:0 8px 8px 0;padding:8px 12px;'
         'margin:12px 0"><b style="color:#B45309">Let op.</b> {}</div>')
UITBR = ('<div class="voorbeeld"><div class="kop">{} <span class="uitbr" style="display:inline-block;font-size:.72em;'
         'font-weight:700;color:#475569;border:1px solid #94a3b8;border-radius:6px;padding:1px 7px;margin-left:8px;'
         'vertical-align:middle">Uitbreiding · niet voor de toets</span></div>')


def ken(titel, inhoud):
    return f'<div class="kader"><div class="kop">Ken dit · {titel}</div>{inhoud}</div>'


def voorbeeld(titel, vraag, stappen):
    punt = '' if titel[-1] in '?!' else '.'
    return (f'<p><b>Uitgewerkt voorbeeld · {titel}{punt}</b> {vraag}</p><ol>'
            + ''.join(f'<li><b>{a}{"" if a[-1] in "?!" else ":"}</b> {b}</li>' for a, b in stappen) + '</ol>')


def testjezelf(sleutel, vragen):
    return (f'<div class="denk testjezelf" data-vrij="denk_{sleutel}"> <div class="vraag"><div class="kop">Test jezelf</div>'
            '<p>Kan je dit uitleggen zonder in je cursus te kijken?<br>'
            + '<br>'.join(f'{i}. {v}' for i, (v, _) in enumerate(vragen, 1)) + '</p></div> <div class="onder"><div class="redenering"><ol>'
            + ''.join(f'<li><span class="stap">{i}</span> {a}</li>' for i, (_, a) in enumerate(vragen, 1))
            + '</ol><div class="besluit">Lukt het niet? Lees het idee en het uitgewerkte voorbeeld opnieuw.</div></div></div> </div>')


def oef(sleutel, titel, tekst, stappen, besluit='', lijnen=3):
    sl = '<div class="schrijflijnen">' + '<div></div>' * lijnen + '</div>' if lijnen else ''
    return (f'<div class="oef" data-vrij="opl_{sleutel}"> <div class="titel"><span class="nr">{sleutel}</span>{titel}</div> '
            f'<div class="tekst">{tekst}{sl}</div> <div class="onder" style="margin-top:8px"></div> <div class="redenering"><ol>'
            + ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen)
            + f'</ol><div class="besluit">{besluit}</div></div> </div>')


def fig(svg, bijschrift):
    return f'<figure class="figuur">{svg}<figcaption>{bijschrift}</figcaption></figure>'


# ---------- tekeningen ----------
def _stippen(cx, cy, n, r=24):
    """Elektronen rond een symbool: boven, rechts, onder, links, daarna paren (afspraak §9)."""
    kant = {'b': (0, -1), 'r': (1, 0), 'o': (0, 1), 'l': (-1, 0)}
    tel = {k: 0 for k in kant}
    for i in range(n):
        tel['brol'[i % 4]] += 1
    uit = []
    for k, aantal in tel.items():
        dx, dy = kant[k]
        x, y = cx + dx * r, cy + dy * r + (4 if dy == 0 else 0) - 2
        posities = [(x, y)] if aantal == 1 else ([(x - 6, y), (x + 6, y)] if dy else [(x, y - 6), (x, y + 6)])
        uit += [f'<circle cx="{px:.0f}" cy="{py:.0f}" r="3.6" fill="#245A91"/>' for px, py in posities[:aantal]]
    return ''.join(uit)


def stipmodel(atomen):
    """atomen: lijst (symbool, aantal valentie-elektronen)."""
    w = 110 * len(atomen) + 20
    g = []
    for i, (sym, n) in enumerate(atomen):
        cx, cy = 75 + 110 * i, 62
        g.append(f'<text x="{cx}" y="{cy + 9}" text-anchor="middle" font-size="26" font-weight="700" fill="#1D2A36" {F}>{sym}</text>')
        g.append(_stippen(cx, cy, n))
        g.append(f'<text x="{cx}" y="118" text-anchor="middle" font-size="13" fill="#51606E" {F}>{n} val.-e⁻</text>')
    return f'<svg viewBox="0 0 {w} 130" width="{w}" xmlns="http://www.w3.org/2000/svg"><rect width="{w}" height="130" fill="#fff"/>{"".join(g)}</svg>'


def lewis(atomen, bindingen, breed=300, hoog=150):
    """atomen: lijst (symbool, x, y, {'b':1,'o':1,...} vrije elektronenparen); bindingen: (i, j, orde)."""
    g = []
    for i, j, orde in bindingen:
        (_, x1, y1, _), (_, x2, y2, _) = atomen[i], atomen[j]
        lx, ly = x2 - x1, y2 - y1
        d = (lx * lx + ly * ly) ** .5
        ux, uy = lx / d, ly / d
        nx, ny = -uy, ux
        for k in range(orde):
            o = (k - (orde - 1) / 2) * 7
            g.append(f'<line x1="{x1 + ux * 17 + nx * o:.1f}" y1="{y1 + uy * 17 + ny * o:.1f}" x2="{x2 - ux * 17 + nx * o:.1f}" '
                     f'y2="{y2 - uy * 17 + ny * o:.1f}" stroke="#1D2A36" stroke-width="2.4" stroke-linecap="round"/>')
    for sym, x, y, paren in atomen:
        g.append(f'<text x="{x}" y="{y + 9}" text-anchor="middle" font-size="26" font-weight="700" fill="#1D2A36" {F}>{sym}</text>')
        for k in paren:
            dx, dy = {'b': (0, -1), 'r': (1, 0), 'o': (0, 1), 'l': (-1, 0)}[k]
            px, py = x + dx * 22, y + dy * 22 + (3 if dy == 0 else 0) - 1
            pts = [(px - 6, py), (px + 6, py)] if dy else [(px, py - 6), (px, py + 6)]
            g += [f'<circle cx="{a:.0f}" cy="{b:.0f}" r="3.4" fill="#245A91"/>' for a, b in pts]
    return f'<svg viewBox="0 0 {breed} {hoog}" width="{breed}" xmlns="http://www.w3.org/2000/svg"><rect width="{breed}" height="{hoog}" fill="#fff"/>{"".join(g)}</svg>'


def lewis_rij(items, hoog=150):
    """Meerdere Lewisstructuren naast elkaar met een naam eronder."""
    x0, delen = 0, []
    for naam, atomen, bind, b in items:
        inner = lewis([(s, x + x0, y, p) for s, x, y, p in atomen], bind, breed=10, hoog=hoog)
        inner = re.sub(r'^<svg[^>]*><rect[^>]*/>|</svg>$', '', inner)
        delen.append(inner + f'<text x="{x0 + b / 2}" y="{hoog - 8}" text-anchor="middle" font-size="14" fill="#51606E" {F}>{naam}</text>')
        x0 += b
    return f'<svg viewBox="0 0 {x0} {hoog}" width="{x0}" xmlns="http://www.w3.org/2000/svg"><rect width="{x0}" height="{hoog}" fill="#fff"/>{"".join(delen)}</svg>'


H2 = ('H₂', [('H', 40, 60, ''), ('H', 100, 60, '')], [(0, 1, 1)], 140)
HCL = ('HCl', [('H', 40, 60, ''), ('Cl', 104, 60, 'bro')], [(0, 1, 1)], 170)
H2O = ('H₂O', [('H', 36, 60, ''), ('O', 96, 60, 'bo'), ('H', 156, 60, '')], [(0, 1, 1), (1, 2, 1)], 200)
O2 = ('O₂', [('O', 40, 60, 'blo'), ('O', 108, 60, 'bro')], [(0, 1, 2)], 160)

HOFMANN = f'''<svg viewBox="0 0 540 330" width="540" xmlns="http://www.w3.org/2000/svg"><rect width="540" height="330" fill="#fff"/>
<rect x="152" y="30" width="26" height="240" fill="#dbeafe"/><rect x="152" y="38" width="26" height="92" fill="#fff"/>
<rect x="352" y="30" width="26" height="240" fill="#dbeafe"/><rect x="352" y="38" width="26" height="46" fill="#fff"/>
<rect x="255" y="60" width="20" height="210" fill="#dbeafe"/><path d="M240 60 Q232 20 265 18 Q298 20 290 60 Z" fill="#dbeafe"/>
<rect x="152" y="252" width="226" height="18" fill="#dbeafe"/>
<g stroke="#1D2A36" stroke-width="2.2" fill="none" stroke-linejoin="round">
<path d="M152 38 V270 H378 V38"/><path d="M178 38 V252 H255 V64 M275 64 V252 H352 V38"/>
<path d="M255 64 Q236 58 238 36 Q244 14 265 14 Q286 14 292 36 Q294 58 275 64"/>
<path d="M152 38 H178 M352 38 H378"/></g>
<g fill="#475569"><rect x="158" y="22" width="14" height="16"/><rect x="358" y="22" width="14" height="16"/><rect x="146" y="26" width="38" height="6" rx="2"/><rect x="346" y="26" width="38" height="6" rx="2"/></g>
<line x1="152" y1="130" x2="178" y2="130" stroke="#245A91" stroke-width="2"/><line x1="352" y1="84" x2="378" y2="84" stroke="#245A91" stroke-width="2"/>
<rect x="159" y="208" width="12" height="40" fill="#1D2A36"/><rect x="359" y="208" width="12" height="40" fill="#1D2A36"/>
<g fill="#fff" stroke="#245A91" stroke-width="1"><circle cx="165" cy="196" r="3"/><circle cx="168" cy="170" r="2.5"/><circle cx="163" cy="146" r="3"/><circle cx="365" cy="190" r="3"/><circle cx="362" cy="140" r="2.5"/><circle cx="366" cy="104" r="2.5"/></g>
<path d="M165 248 V300 H232 M365 248 V300 H298" stroke="#1D2A36" stroke-width="2" fill="none"/>
<rect x="232" y="286" width="66" height="28" rx="4" fill="#fff" stroke="#1D2A36" stroke-width="2"/>
<text x="248" y="306" font-size="18" font-weight="700" fill="#1D2A36" {F}>−</text><text x="276" y="306" font-size="18" font-weight="700" fill="#1D2A36" {F}>+</text>
<g font-size="14" fill="#1D2A36" {F}>
<line x1="152" y1="80" x2="104" y2="80" stroke="#1D2A36"/><text x="100" y="76" text-anchor="end" font-weight="700">waterstofgas</text><text x="100" y="93" text-anchor="end">2 volumes</text>
<line x1="378" y1="60" x2="426" y2="60" stroke="#1D2A36"/><text x="430" y="56" font-weight="700">zuurstofgas</text><text x="430" y="73">1 volume</text>
<line x1="275" y1="170" x2="426" y2="170" stroke="#1D2A36" stroke-dasharray="3 3"/><text x="430" y="174">water</text>
<line x1="159" y1="228" x2="104" y2="228" stroke="#1D2A36"/><text x="100" y="224" text-anchor="end">elektrode</text><text x="100" y="240" text-anchor="end">(−)</text>
<line x1="371" y1="228" x2="426" y2="228" stroke="#1D2A36"/><text x="430" y="224">elektrode</text><text x="430" y="240">(+)</text>
<text x="265" y="328" text-anchor="middle">spanningsbron</text></g></svg>'''

BEKER = ('M168 92 L172 96 L172 153 Q172 156 175 156 L241 156 Q244 156 244 153 L244 96 L248 92')


def _scheiding(s):
    """Adsorberen en actieve kool eruit; verdampschaal wordt bekerglas; deel 3 en 4 ingekort."""
    # theorie Adsorberen weg (titel tot en met de tabel met Vivaqua)
    a = s.find('<h3>Adsorberen</h3>')
    if a >= 0:
        b = s.find('</table>', s.find('Vivaqua filtert', a)) + len('</table>')
        s = s[:a] + s[b:]
    s = re.sub(r'<div style="background:#FFF7ED[^"]*"><b style="color:#B45309">Let op\.</b> Ad<b>s</b>orberen.*?</div>',
               LETOP.format('Uitdampen en destilleren gebruiken allebei het verschil in <b>kooktemperatuur</b>. '
                            'Bij uitdampen ben je de vloeistof kwijt, bij destilleren vang je ze op.'), s, flags=re.S)
    s = s.replace('2. Hoe werkt actieve kool in een waterfilter?',
                  '2. Je wil zand en zout scheiden. Waarom voeg je eerst water toe?')
    s = s.replace('<li><span class="stap">2</span> Kleur- en geurstoffen blijven kleven aan het oppervlak van de kool: adsorberen.</li>',
                  '<li><span class="stap">2</span> Zout lost op in water, zand niet (verschil in oplosgedrag). '
                  'Daarna houdt de filter het zand tegen (deeltjesgrootte).</li>')
    s = re.sub(r'<p><b>Vivaqua \(Tailfer\)</b>.*?</p>\s*', '', s, flags=re.S)
    s = re.sub(r'<tr><t[dh][^>]*>[Aa]dsorberen</t[dh]>.*?</tr>', '', s, flags=re.S)
    for oud, nieuw in [
            ('uitdampen, destilleren, extraheren of adsorberen', 'uitdampen, destilleren of extraheren'),
            ('uitdampen, destilleren, extraheren, adsorberen', 'uitdampen, destilleren, extraheren'),
            ('(uitdampen, destilleren, extraheren, adsorberen)', '(uitdampen, destilleren, extraheren)'),
            ('Noem de vier technieken voor homogene mengsels.', 'Noem de drie technieken voor homogene mengsels.'),
            (', oplosbaarheid (extraheren) of kleefkracht (adsorberen).', ' of oplosbaarheid (extraheren).'),
            ('<b>uitdampen, destilleren, extraheren en adsorberen</b>', '<b>uitdampen, destilleren en extraheren</b>'),
            ('<li>een aquariumfilter met actieve kool</li>', ''),
            ('<li><span class="stap">f</span> adsorberen: adsorptievermogen</li><li><span class="stap">g</span> destilleren: kooktemperatuur</li>'
             '<li><span class="stap">h</span> decanteren: massadichtheid</li>',
             '<li><span class="stap">f</span> destilleren: kooktemperatuur</li><li><span class="stap">g</span> decanteren: massadichtheid</li>'),
            ('filtreren en daarna actieve kool: deeltjesgrootte en adsorptievermogen.',
             'filtreren: deeltjesgrootte. De geur blijft: die stoffen zijn opgelost.'),
            ('en het water is wat troebel en ruikt.', 'en het water is wat troebel.'),
            ('Je verwarmt een zoutoplossing in een verdampschaal.', 'Je verwarmt een zoutoplossing in een bekerglas.'),
            ('Het zout blijft achter in de schaal', 'Het zout blijft achter in het bekerglas'),
            ('<span class="stap">1</span> verdampschaal', '<span class="stap">1</span> bekerglas')]:
        s = s.replace(oud, nieuw)
    s = s.replace('>verdampschaal</text>', '>bekerglas</text>')
    s = s.replace('d="M160 130 Q208 180 256 130 Z"', f'd="{BEKER}"')
    # koffiezet-denkvraag in deel 4 weg (dezelfde situatie staat al als uitgewerkt voorbeeld)
    s = re.sub(r'<div class="denk" data-vrij="denk_3">.*?</div></div></div> </div>', '', s, count=1, flags=re.S)
    # deel 1: paperclips worden een voorbeeld met zand en zout
    s = re.sub(r'<p><b>Uitgewerkt voorbeeld · Welk verschil gebruik je\?</b> In een bak zitten ijzeren en plastic paperclips.*?</ol>',
               voorbeeld('Welk verschil gebruik je?', 'In een potje zit zand gemengd met zout. Hoe scheid je ze?', [
                   ('Verschil zoeken', 'zout lost op in water, zand niet: een verschil in <b>oplosgedrag</b>.'),
                   ('Techniek', 'voeg water toe en roer: het zout lost op (extraheren). Filtreer: het zand blijft op de filter (deeltjesgrootte).'),
                   ('Wat gebeurt er met elke stof?', 'het zand is het residu, het zout zit opgelost in het filtraat.')]), s, count=1, flags=re.S)
    return s


def _haal_weg_object(s, begin):
    """Verwijder een JS-object dat begint bij de tekst begin (met evenwichtige accolades), plus de komma erna."""
    i = s.find(begin)
    if i < 0: return s
    j, d = s.find('{', i), 0
    k = j
    while True:
        c = s[k]
        if c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: break
        k += 1
    k += 1
    while s[k] in ' \n,': k += 1
    return s[:i] + s[k:]


def _tool_scheiding(s):
    """De tool: adsorberen en actieve kool eruit, uitdampen in een bekerglas."""
    s = _haal_weg_object(s, "adsorberen:{ naam:'Adsorberen'")
    s = re.sub(r', "adsorberen": \["Deeltjesmodel: adsorberen".*?</svg>"\]', '', s, flags=re.S)
    s = s.replace(",'adsorberen']", "]")
    s = re.sub(r",?\s*\{tekst:'Adsorberen', antwoord:'a'[^}]*\}", '', s)
    s = s.replace(",{k:'a',label:'adsorptievermogen'}", '')
    s = re.sub(r', \{"tekst": "Waterfilterkan", "antwoord": "adsorberen"[^}]*\}', '', s)
    s = re.sub(r",\s*\['adsorberen','Kleur- en geurstoffen zijn opgelost\.[^\]]*\]", '', s)
    s = s.replace("doel:'Je wilt helder water zonder kleur en zonder geur.'", "doel:'Je wilt helder water zonder modder.'")
    s = s.replace("mengsel:'Bruin vijverwater met modder. Het water ruikt vreemd.'", "mengsel:'Bruin vijverwater met modder.'")
    s = s.replace('uitdampen, destilleren, extraheren of adsorberen', 'uitdampen, destilleren of extraheren')
    s = re.sub(r'<div class="tip" data-vak="vb" data-auto><b>Kraantjeswater van Vivaqua</b>.*?</details></div>\s*', '', s, flags=re.S)
    s = s.replace("'Je verwarmt een zoutoplossing in een verdampschaal.'", "'Je verwarmt een zoutoplossing in een bekerglas.'")
    s = s.replace("Het zout blijft achter in de schaal:", "Het zout blijft achter in het bekerglas:")
    s = s.replace('<path d="M160 130 Q208 180 256 130 Z" fill="var(--surface)"', f'<path d="{BEKER}" fill="var(--surface)"')
    s = s.replace('<path d="M164 134 Q208 176 252 134 Z" fill="var(--water)" data-s="0"/>', '<path d="M175 112 H241 V153 H175 Z" fill="var(--water)" data-s="0"/>')
    s = s.replace('<path d="M178 145 Q208 165 238 145 Z" fill="var(--water)" data-s="1"/>', '<path d="M175 138 H241 V153 H175 Z" fill="var(--water)" data-s="1"/>')
    s = s.replace("{naam:'verdampschaal',p:[252,133]", "{naam:'bekerglas',p:[244,120]")
    s = s.replace('verdampschaal', 'bekerglas')
    return s


def _missie(s):
    """Missie drinkwater: adsorberen en actieve kool eruit."""
    s = re.sub(r"\{vr:'[^']*', opties:TECH, goed:\['adsorberen'\], hint:'[^']*'\},\s*", '', s)
    s = re.sub(r"\{vr:'adsorberen', opties:[^}]*\},\s*", '', s)
    s = re.sub(r"\{t:'adsorberen', w:'[^']*', why:'[^']*'\},\s*", '', s)
    s = s.replace(",'adsorptievermogen'", '').replace(",'adsorberen'", '')
    s = s.replace('Adsorberen is gebaseerd op een verschil in [adsorptievermogen].', 'Filtreren is gebaseerd op een verschil in [deeltjesgrootte].')
    s = s.replace(' De kleurstof en de geur blijven hangen aan [actieve kool]: dat is [adsorberen].', '')
    s = s.replace('Er zit olie, zand, modder, kleurstof en zout in.', 'Er zit olie, zand, modder en zout in.')
    return s


def _na_kader(titel_kader, html):
    """Voeg html in na het Ken dit-kader met deze titel."""
    def f(s):
        if html[:80] in s: return s
        i = s.find(titel_kader)
        if i < 0: print('  !! kader niet gevonden:', titel_kader); return s
        e = s.find('</div></div>', i)
        # einde van het kader: eerste </div> die het kader sluit
        d, j = 0, s.rfind('<div class="kader">', 0, i)
        k = j
        while True:
            o, c = s.find('<div', k + 1), s.find('</div>', k + 1)
            if o != -1 and o < c: d += 1; k = o
            else:
                if d == 0: e = c + 6; break
                d -= 1; k = c
        return s[:e] + html + s[e:]
    return f


def _voor_test(deel, html):
    """Voeg html in vlak voor Test jezelf van dit deel."""
    def f(s):
        if html[:80] in s: return s
        a = s.find(f'id="{deel}"')
        i = s.find('<div class="denk testjezelf"', a)
        return s[:i] + html + s[i:]
    return f


def _vraag_erbij(nr, vraag, antwoord):
    """Een deelvraag toevoegen aan oefening met (oorspronkelijk) nummer nr."""
    def f(s):
        if vraag in s: return s
        m = re.search(r'<div class="oef"[^>]*>\s*<div class="titel"><span class="nr">%s</span>' % re.escape(nr), s)
        if not m: print('  !! oefening niet gevonden', nr); return s
        t = s.find('<div class="schrijflijnen">', m.end())
        o = s.find('<div class="onder"', m.end())
        if t == -1 or t > o: t = s.rfind('</div>', m.end(), o)
        s = s[:t] + f'<br>{vraag}' + s[t:]
        r = s.find('</ol>', s.find('<div class="redenering">', m.end()))
        return s[:r] + f'<li><span class="stap">+</span> {antwoord}</li>' + s[r:]
    return f


STIP_KEN = (
    '<h3>Het elektron-stipmodel</h3>'
    + IDEE.format('Voor een reactie tellen alleen de valentie-elektronen. Je tekent ze als stippen rond het symbool.')
    + ken('Elektron-stipmodel', '<p>In het <b>elektron-stipmodel</b> staat het symbool voor de kern en de binnenste schillen. '
          'Rond het symbool teken je alleen de <b>valentie-elektronen</b> als stippen.</p><ul><li>Plaats ze één per één: '
          'boven, rechts, onder, links.</li><li>Is er een vijfde, dan begin je opnieuw boven: zo ontstaan <b>paren</b>.</li></ul>')
    + fig(stipmodel([('Na', 1), ('C', 4), ('O', 6), ('Cl', 7), ('Ne', 8)]),
          'Elektron-stipmodel van natrium, koolstof, zuurstof, chloor en neon.')
    + voorbeeld('Stikstof', 'Teken het elektron-stipmodel van stikstof (Z = 7).', [
        ('Configuratie', '2/5: stikstof heeft 5 valentie-elektronen. <i>Waarom?</i> Alleen de buitenste schil telt.'),
        ('Stippen', 'boven, rechts, onder, links, en de vijfde weer boven.'),
        ('Besluit', 'N met één paar boven en drie losse stippen.')]))

OZON_LI = ('<li>Sommige enkelvoudige stoffen hebben een <b>triviale naam</b>: <b>zuurstofgas</b> O₂, <b>ozon</b> O₃, '
           '<b>stikstofgas</b> N₂, <b>waterstofgas</b> H₂. Zuurstofgas en ozon bestaan allebei alleen uit zuurstofatomen: '
           'het zijn twee verschillende enkelvoudige stoffen.</li>')

HOFMANN_BLOK = (
    '<h3>De elektrolyse van water: het toestel van Hofmann</h3>'
    + fig(HOFMANN, 'Toestel van Hofmann: bij de negatieve elektrode ontstaat waterstofgas, bij de positieve elektrode zuurstofgas.')
    + '<p>In het <b>toestel van Hofmann</b> stroomt elektrische energie door water. Aan de elektroden ontstaan gasbelletjes. '
      'Je vangt de gassen op in twee buizen. Er ontstaat altijd <b>twee keer zoveel volume waterstofgas als zuurstofgas</b>.</p>'
    + ken('Toestel van Hofmann', '<ul><li>Water wordt ontleed in waterstofgas en zuurstofgas: een <b>analyse</b> (elektrolyse).</li>'
          '<li>Verhouding: <b>2 volumes waterstofgas : 1 volume zuurstofgas</b>.</li><li>Dat past bij de formule H₂O: '
          'twee waterstofatomen voor één zuurstofatoom.</li></ul>')
    + voorbeeld('Is water een element?', 'Vroeger dacht men dat water een element was. Wat toont het toestel van Hofmann?', [
        ('Waarneming', 'uit water ontstaan twee nieuwe stoffen: waterstofgas en zuurstofgas.'),
        ('Soort', 'één stof wordt ontleed: een analyse.'),
        ('Besluit', 'water is een samengestelde stof, want je kan het ontleden.')]))

LEWIS_BLOK = (
    '<h3>De Lewisstructuur</h3>'
    + IDEE.format('Met een Lewisstructuur zie je welke elektronen de atomen delen en welke vrij blijven.')
    + ken('Lewisstructuur', '<ul><li>Je vertrekt van het elektron-stipmodel van elk atoom.</li>'
          '<li>Een <b>gemeenschappelijk elektronenpaar</b> teken je als een streepje tussen de twee atomen.</li>'
          '<li>Een <b>vrij elektronenpaar</b> blijft als twee stippen bij één atoom.</li>'
          '<li>Rond elk atoom tel je daarna 8 elektronen (bij waterstof 2): de edelgasconfiguratie.</li></ul>')
    + fig(lewis_rij([H2, HCL, H2O, O2]), 'Lewisstructuur van waterstofgas, waterstofchloride, water en zuurstofgas.')
    + voorbeeld('Water', 'Stel de Lewisstructuur van water (H₂O) op.', [
        ('Valentie-elektronen', 'H heeft 1, O heeft 6.'),
        ('Wat ontbreekt er?', 'O mist 2 elektronen, elke H mist 1.'),
        ('Delen', 'O deelt één paar met elke H: twee streepjes.'),
        ('Controle', 'rond O: 2 streepjes en 2 vrije paren = 8 elektronen; rond elke H: 2.')])
    + LETOP.format('Een streepje is één <b>paar</b> elektronen, dus 2 elektronen.'))

ROOSTER_BLOK = (
    '<h3>Vier soorten roosters</h3>'
    + '<p>In een vaste stof zitten de deeltjes netjes geordend: een <b>rooster</b>. Welk rooster het is, hangt af van de deeltjes en de binding.</p>'
    + ken('Roosters', '<table class="vb grid"><tr><th>Rooster</th><th>Deeltjes</th><th>Binding</th><th>Voorbeeld</th></tr>'
          '<tr><td><b>ionrooster</b></td><td>positieve en negatieve ionen</td><td>ionbinding</td><td>keukenzout NaCl</td></tr>'
          '<tr><td><b>molecuulrooster</b></td><td>moleculen</td><td>atoombinding in de molecule</td><td>ijs H₂O, suiker</td></tr>'
          '<tr><td><b>atoomrooster</b></td><td>niet-metaalatomen, allemaal verbonden</td><td>atoombinding</td><td>diamant C</td></tr>'
          '<tr><td><b>metaalrooster</b></td><td>metaalionen met vrije elektronen</td><td>metaalbinding</td><td>ijzer, koper</td></tr></table>')
    + voorbeeld('Welk rooster?', 'Koper is een metaal. Welk rooster heeft koper?', [
        ('Soort stof', 'alleen metaalatomen.'),
        ('Binding', 'metaalbinding.'),
        ('Besluit', 'een metaalrooster.')]))


WIJZIG = {
 'cursus-chemie-scheidingstechnieken': [_scheiding],
 'chemie-scheidingstechnieken': [_tool_scheiding],
 'chemie-missie-drinkwater': [_missie],
 'cursus-chemie-atomen-elementen': [
    ('<p>Wij werken verder met het <b>model van Bohr</b>',
     '<p>Voor de toets ken je de modellen van <b>Dalton</b>, <b>Thomson</b>, <b>Rutherford</b> en <b>Bohr</b>. '
     'Democritus en Schrödinger staan erbij om de tijdlijn volledig te maken.</p> <p>Wij werken verder met het <b>model van Bohr</b>'),
    ('Zet de modellen in de juiste volgorde: <i>schillenmodel – bolletjesmodel – elektronenwolkmodel – kernmodel – atomos-idee – krentenbolmodel</i>.',
     'Zet de modellen in de juiste volgorde: <i>schillenmodel – bolletjesmodel – kernmodel – krentenbolmodel</i>.'),
    ('atomos-idee (Democritus) → bolletjesmodel (Dalton) → krentenbolmodel (Thomson) → kernmodel (Rutherford) → schillenmodel (Bohr) → elektronenwolkmodel (Schrödinger)',
     'bolletjesmodel (Dalton) → krentenbolmodel (Thomson) → kernmodel (Rutherford) → schillenmodel (Bohr)'),
    ('<div class="besluit">D – D – T – R – B – S.</div>', '<div class="besluit">D – T – R – B.</div>'),
    ('Noteer de naam van elk atoommodel.', 'Noteer de naam van de vier middelste atoommodellen. Het eerste en het laatste moet je niet kennen.'),
    ('<span class="stap">Van links naar rechts</span> atomos-idee · bolletjesmodel · krentenbolmodel · kernmodel · schillenmodel · elektronenwolkmodel',
     '<span class="stap">2 tot 5</span> bolletjesmodel · krentenbolmodel · kernmodel · schillenmodel')],
 'cursus-chemie-atoombouw': [_voor_test('deel2', STIP_KEN)],
 'cursus-chemie-samenstelling': [
    ('Natrium<b>chloride</b> en koolstof<b>dioxide</b> zijn samengesteld.</li>',
     'Natrium<b>chloride</b> en koolstof<b>dioxide</b> zijn samengesteld.</li>' + OZON_LI),
    _voor_test('deel2', HOFMANN_BLOK)],
 'cursus-chemie-bindingen': [_voor_test('deel2', LEWIS_BLOK), _voor_test('deel3', ROOSTER_BLOK)],
 'cursus-chemie-mengsels': [_vraag_erbij('1', 'Hoe weet je dat kraantjeswater een mengsel is en geen zuivere stof?',
    'Er zitten opgeloste zouten in: meer dan één soort deeltjes. Laat je het uitdampen, dan blijft er een wit laagje over.')],
 # ---- biologie ----
 'cursus-spieren': [('<figcaption>Belangrijke spieren aan de voorkant en de achterkant.</figcaption>',
    '<figcaption>Belangrijke spieren aan de voorkant en de achterkant. De namen zijn uitbreiding: je moet ze niet kennen.</figcaption>')],
 'cursus-zenuwstelsel': [
    ('<div class="kader"><div class="kop">Ken dit · Zo is het CZS beschermd</div>',
     UITBR.format('Zo is het CZS beschermd')),
    ('1. Waarom is het hersenvocht belangrijk?<br>', '1. Waarom hoort het ruggenmerg bij het CZS en niet bij het PZS?<br>'),
    ('<li><span class="stap">1</span> Het vangt schokken op en beschermt zo de hersenen.</li>',
     '<li><span class="stap">1</span> In het ruggenmerg wordt informatie verwerkt (bv. bij een reflex). Zenuwen geleiden alleen impulsen.</li>'),
    _vraag_erbij('1', 'Beschrijf in woorden de weg van de impuls door het neuron, van begin tot eind.',
                 'dendrieten → cellichaam → axon → eindknopjes')],
 'cursus-klieren': [
    (IDEE.format('Je lichaam geeft afval af (excretie) en stoffen met een taak (secretie). Stoffen met een taak worden gemaakt door klieren.'),
     IDEE.format('Klieren maken stoffen met een taak en geven die af.')),
    (lambda s: re.sub(r'<p>Je lichaam geeft veel stoffen af\. Sommige zijn <b>afval</b>.*?</table>',
                      '<p>Je lichaam geeft veel stoffen af. Afval, zoals urine, heet <b>excretie</b>; stoffen met een taak, '
                      'zoals speeksel, heten <b>secretie</b>.</p>', s, count=1, flags=re.S)),
    (lambda s: re.sub(r'<p><b>Uitgewerkt voorbeeld · Zweet: afval of niet\?</b>.*?</ol>',
                      voorbeeld('Zweet', 'Na het sporten zweet je. Is de zweetklier een klier?', [
                          ('Wat maakt ze?', 'zweet.'), ('Heeft het een taak?', 'ja: het zweet verdampt en koelt je af.'),
                          ('Besluit', 'de zweetklier maakt een stof met een taak en geeft die af: het is een klier.')]),
                      s, count=1, flags=re.S)),
    ('1. Waarom is urine een excretieproduct en speeksel een secretieproduct?', '1. Waarom is een speekselklier een klier?'),
    ('<li><span class="stap">1</span> Urine bevat afvalstoffen die het lichaam verwijdert. Speeksel wordt door klieren gemaakt en heeft een taak: helpen bij de vertering.</li>',
     '<li><span class="stap">1</span> Ze maakt speeksel en geeft het af. Speeksel heeft een taak: helpen bij de vertering.</li>')],
 'cursus-coordinatie': [
    ('<div class="kader"><div class="kop">Ken dit · Drie vormen van diabetes</div>', UITBR.format('Drie vormen van diabetes')),
    ('2. Wat is het verschil tussen diabetes type 1 en type 2?', '2. Je hebt gesport en niets gegeten. Waarom daalt je bloedsuikerspiegel toch niet te ver?'),
    ('<li><span class="stap">2</span> Type 1: geen insuline. Type 2: de cellen reageren minder goed op insuline.</li>',
     '<li><span class="stap">2</span> De alvleesklier maakt glucagon: opgeslagen glucose komt vrij in het bloed en de spiegel stijgt weer.</li>'),
    _vraag_erbij('1', 'Hoe loopt de impuls bij een bewuste beweging? Wat is het verschil met een reflex?',
                 'receptor → sensorisch neuron → ruggenmerg → hersenen → ruggenmerg → motorisch neuron → spier. '
                 'Bij een reflex gaat de impuls niet langs de hersenen: daardoor is een reflex sneller.')],
 'cursus-homeostase': [_vraag_erbij('3', 'Geef bij elk begrip een voorbeeld uit je eigen lichaam.',
    'prikkel: kou op je huid · homeostase: je lichaamstemperatuur blijft ongeveer 37 °C · feedbacksysteem: je rilt als je het koud hebt, '
    'daardoor warm je op en stopt het rillen')],
 'cursus-receptoren': [_vraag_erbij('4', 'Na een tijd went de receptor aan de prikkel. Wat gebeurt er met de prikkeldrempel? '
    'Duid aan welke prikkels nu nog een impuls geven.',
    'De prikkeldrempel wordt hoger (prikkelgewenning): alleen de sterkste prikkels komen er nog boven.')],
 'cursus-waterhuishouding-planten': [
    ('<p>In het blad maakt de plant <b>glucose</b> door fotosynthese. Daarmee maakt ze ook <b>zetmeel, eiwitten en vetten</b>. '
     'Al deze eindproducten van de fotosynthese heten <b>assimilaten</b>.</p>',
     '<p>In het blad maakt de plant <b>suikers</b> (glucose) door fotosynthese. Die suikers heten <b>assimilaten</b>.</p>'),
    ('<p><b>Assimilaten</b> zijn de eindproducten van de fotosynthese: <b>glucose, zetmeel, eiwitten en vetten</b>.</p>',
     '<p><b>Assimilaten</b> zijn de <b>stoffen die de plant zelf maakt</b>, vertrekkend van de glucose uit de fotosynthese: suikers, zetmeel, vetten en eiwitten.</p>'),
    ('<li><span class="stap">2</span> glucose, zetmeel, eiwitten en vetten</li>',
     '<li><span class="stap">2</span> suikers, zetmeel, vetten en eiwitten: stoffen die de plant zelf maakt, vertrekkend van de glucose uit de fotosynthese</li>'),
    ('<td>glucose, zetmeel, eiwitten en vetten</td>', '<td>stoffen die de plant zelf maakt uit de glucose van de fotosynthese (suikers, zetmeel, vetten, eiwitten)</td>'),
    ('<b>Assimilaten</b> (glucose, zetmeel, eiwitten, vetten)', '<b>Assimilaten</b> (suikers die de plant maakt)'),
    ('Benoem de delen van de stengel.<figure',
     'Welk nummer is de vaatbundel, welk de houtvaten en welk de zeefvaten? Wat vervoert elk soort vat? '
     'De andere delen moet je niet kennen.<figure'),
    ('<li><span class="stap">1</span> dekweefsel</li><li><span class="stap">2</span> cortex</li><li><span class="stap">3</span> vaatbundel</li>'
     '<li><span class="stap">4</span> zeefvaten</li><li><span class="stap">5</span> deelweefsel</li><li><span class="stap">6</span> houtvaten</li>'
     '<li><span class="stap">7</span> vulweefsel</li>',
     '<li><span class="stap">3</span> vaatbundel</li><li><span class="stap">6</span> houtvaten: water en mineralen, omhoog</li>'
     '<li><span class="stap">4</span> zeefvaten: assimilaten (suikers), naar beneden en naar boven</li>'),
    ('<li>Wat zijn assimilaten?</li><li>Noem de vier soorten assimilaten.</li><li>Waar worden ze gemaakt?</li>',
     '<li>Wat zijn assimilaten?</li><li>Waar worden ze gemaakt?</li><li>Langs welke weg gaan ze naar de wortel?</li>'),
    ('<li><span class="stap">a</span> de eindproducten van de fotosynthese</li><li><span class="stap">b</span> glucose, zetmeel, eiwitten en vetten</li>'
     '<li><span class="stap">c</span> in de bladgroenkorrels van de cellen van het vulweefsel van het blad</li>',
     '<li><span class="stap">a</span> de suikers die de plant maakt bij de fotosynthese</li>'
     '<li><span class="stap">b</span> in de bladgroenkorrels van de cellen van het vulweefsel van het blad</li>'
     '<li><span class="stap">c</span> via de zeefvaten, neerwaarts</li>')],
 # ---- fysica ----
 'cursus-krachten-3aso': [_vraag_erbij('40', 'Wat gebeurt er met de zwaartekracht als de massa van de rugzak verdubbelt? Leg uit met de formule.',
    'Ze verdubbelt ook: F<sub>z</sub> = m · g en g blijft gelijk, dus F<sub>z</sub> is recht evenredig met m.')],
 'cursus-snelheid-3aso': [_vraag_erbij('13', 'd) Wat betekent Δx/Δt op deze grafiek? Leg uit in je eigen woorden.',
    'd) De helling van de grafiek: hoeveel meter de fietser per seconde aflegt. Dat is de snelheid.')],
}


# ---------------- nieuwe oefeningen ----------------
NIEUW_OEF = {
 'cursus-chemie-scheidingstechnieken': [
    ('N1', '6', oef('N1', 'Kies en leg uit',
        'Kies voor elk mengsel een scheidingstechniek. Leg uit welk verschil in stofeigenschap je gebruikt en zeg wat er met elke stof gebeurt.'
        '<ol class="deelvragen" type="a"><li>kiezelsteentjes en zand</li><li>olie en water</li><li>kleurstof opgelost in alcohol: je wil de alcohol terug</li></ol>',
        [('a', 'zeven: verschil in deeltjesgrootte. De kiezels blijven in de zeef, het zand valt erdoor.'),
         ('b', 'decanteren: verschil in massadichtheid. Olie drijft boven en giet je af, het water blijft onder.'),
         ('c', 'destilleren: verschil in kooktemperatuur. De alcohol verdampt en wordt in de koeler weer vloeibaar (destillaat), de kleurstof blijft in de kolf.')],
        'Eerst het verschil in stofeigenschap, dan de techniek, dan wat er met elke stof gebeurt.', lijnen=6)),
    ('N2', 'N1', oef('N2', 'Wat gebeurt er met elke stof?',
        'Je destilleert zout water.<ol class="deelvragen" type="a"><li>Welk verschil in stofeigenschap gebruik je?</li>'
        '<li>Waar zit het water op het einde? En het zout?</li><li>Waarom kan je zout water niet scheiden door te filtreren?</li></ol>',
        [('a', 'verschil in kooktemperatuur: water kookt bij 100 °C, zout pas bij een veel hogere temperatuur'),
         ('b', 'het water zit in het opvangvat (destillaat), het zout blijft in de kolf'),
         ('c', 'het zout is opgelost: de deeltjes zijn even klein als de waterdeeltjes en gaan door de filter')],
        'Een homogeen mengsel scheid je niet met een filter.', lijnen=4)),
    ('N3', 'N2', oef('N3', 'Proef in de klas: zand en zout scheiden',
        'Je krijgt een mengsel van zand en zout.<ol class="deelvragen" type="a"><li><b>Voorspel</b> vóór de proef: hoe scheid je dit mengsel? '
        'Noteer de stappen en bij elke stap het verschil in stofeigenschap.</li><li>Voer de proef uit: voeg water toe en roer, filtreer, '
        'en verwarm het filtraat in een bekerglas (je leerkracht doet dit voor).</li><li>Noteer je waarnemingen: wat zit op de filter, wat zit in het filtraat, '
        'wat blijft er over na het verwarmen?</li><li><b>Besluit</b>: klopte je voorspelling? Wat zou je de volgende keer anders doen?</li></ol>',
        [('a', 'water toevoegen: zout lost op, zand niet (oplosgedrag, extraheren) → filtreren: het zand blijft op de filter (deeltjesgrootte) → '
               'uitdampen: het water verdampt, het zout blijft (kooktemperatuur)'),
         ('c', 'op de filter: zand (residu); in het filtraat: zout water; na het verwarmen: wit zout in het bekerglas'),
         ('d', 'eigen besluit; vaak: meer water gebruiken zodat al het zout oplost')],
        'Elke stap gebruikt een ander verschil in stofeigenschap.', lijnen=8))],
 'cursus-chemie-atoombouw': [
    ('N1', '4', oef('N1', 'Elektron-stipmodel',
        'Teken het elektron-stipmodel van koolstof (atoomnummer 6), magnesium (atoomnummer 12), fosfor (atoomnummer 15) en argon (atoomnummer 18). '
        'Schrijf eerst de elektronenconfiguratie.',
        [('C', '2/4 → 4 stippen: boven, rechts, onder, links'), ('Mg', '2/8/2 → 2 stippen: boven, rechts'),
         ('P', '2/8/5 → 5 stippen: een paar boven, één rechts, onder en links'), ('Ar', '2/8/8 → 8 stippen: vier paren')],
        'Alleen de valentie-elektronen staan in het stipmodel.', lijnen=4))],
 'cursus-chemie-samenstelling': [
    ('N1', '3', oef('N1', 'Naam en formule',
        'Geef de formule of de naam.<ol class="deelvragen" type="a"><li>zuurstofgas</li><li>O₃</li><li>stikstofgas</li><li>H₂</li></ol>'
        'Zuurstofgas en ozon bestaan allebei alleen uit zuurstofatomen. Zijn het dezelfde stof? Leg uit.',
        [('a', 'O₂'), ('b', 'ozon'), ('c', 'N₂'), ('d', 'waterstofgas'),
         ('Zelfde stof?', 'nee: een deeltje zuurstofgas heeft 2 atomen, een deeltje ozon 3. Het zijn twee verschillende enkelvoudige stoffen.')],
        '', lijnen=3)),
    ('N2', 'N1', oef('N2', 'Het toestel van Hofmann',
        'Je ontleedt water in het toestel van Hofmann. In de ene buis zit na een tijd 20 mL gas, in de andere 10 mL.'
        '<ol class="deelvragen" type="a"><li>Welk gas zit in de buis met 20 mL? Hoe weet je dat?</li><li>Is dit een analyse of een synthese? Leg uit.</li>'
        '<li>Wat toont deze proef over water?</li></ol>',
        [('a', 'waterstofgas: er ontstaat twee keer zoveel waterstofgas als zuurstofgas (H₂O: 2 H voor 1 O)'),
         ('b', 'een analyse: één samengestelde stof wordt ontleed in eenvoudigere stoffen, met elektrische energie (elektrolyse)'),
         ('c', 'water is een samengestelde stof uit waterstof en zuurstof')],
        '2 volumes waterstofgas : 1 volume zuurstofgas.', lijnen=5))],
 'cursus-chemie-bindingen': [
    ('N1', '5', oef('N1', 'Lewisstructuur opstellen',
        'Stel de Lewisstructuur op. Controleer bij elk atoom of het de edelgasconfiguratie heeft.'
        '<ol class="deelvragen" type="a"><li>chloorgas Cl₂</li><li>waterstoffluoride HF</li><li>ammoniak NH₃</li><li>methaan CH₄</li></ol>',
        [('a', 'Cl–Cl, elk Cl met 3 vrije paren'), ('b', 'H–F, F met 3 vrije paren'),
         ('c', 'N in het midden met 3 streepjes naar H en 1 vrij paar'), ('d', 'C in het midden met 4 streepjes naar H, geen vrije paren')],
        'Rond elk atoom 8 elektronen, rond H 2.', lijnen=0)),
    ('N2', 'N1', oef('N2', 'Welk rooster?',
        'Welk rooster heeft de stof? Leg uit met de deeltjes en de binding.'
        '<ol class="deelvragen" type="a"><li>keukenzout NaCl</li><li>een ijzeren spijker</li><li>ijs</li><li>diamant (C)</li></ol>',
        [('a', 'ionrooster: Na⁺- en Cl⁻-ionen, ionbinding (metaal + niet-metaal)'), ('b', 'metaalrooster: metaalbinding'),
         ('c', 'molecuulrooster: H₂O-moleculen'), ('d', 'atoomrooster: alle C-atomen zijn met atoombindingen verbonden')],
        'Kijk eerst welke deeltjes er zijn, dan welke binding.', lijnen=4))],
 'cursus-waterhuishouding-planten': [
    ('N1', '10', oef('N1', 'Waarom? Wortelhaartjes',
        'Een wortel heeft duizenden wortelhaartjes. Leg uit waarom die bouw past bij de functie van de wortel.',
        [('Bouw', 'veel dunne haartjes: een heel groot oppervlak'), ('Functie', 'water en mineralen opnemen uit de bodem'),
         ('Verband', 'hoe groter het oppervlak, hoe meer water de wortel kan opnemen')], 'Bouw past bij functie.', lijnen=3)),
    ('N2', 'N1', oef('N2', 'Waarom? Een cactus',
        'Een cactus groeit in de woestijn. Hij heeft een dik waslaagje en weinig huidmondjes, en die gaan overdag dicht. '
        'Leg uit waarom de cactus zo minder water verliest.',
        [('Waslaagje', 'beperkt de verdamping via het dekweefsel'), ('Weinig huidmondjes', 'minder openingen waarlangs waterdamp ontsnapt'),
         ('Overdag dicht', 'overdag is het warmst: dan zou de plant het meeste water verliezen')],
        'Minder verdamping = minder waterverlies.', lijnen=4))],
}
