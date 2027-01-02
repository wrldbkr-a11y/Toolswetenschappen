"""Zet bovenaan elke cursus- en toolpagina een smalle balk: terug naar de Leerplek, "Cursus" of "Tool",
en in een tool een knop naar het juiste hoofdstuk van de cursus. De balk vervangt de losse terug-link (terug.py).
Nieuwe tool: zet hem in index.html en voeg hieronder het hoofdstuk toe. Mag meermaals lopen, na terug.py."""
import re, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OPT = [('zien-door-licht','Zien door licht'),('weerkaatsing','Weerkaatsing'),('lichtbreking','Lichtbreking'),('lenzen','Lenzen')]
ZWV = 'zwaartekracht-wrijving-veer'
CURSUS = {  # tool: [(cursuspagina zonder "cursus-", naam)]; een naam met .html is een volledige bestandsnaam; [] = nog geen cursus online
 'optica': OPT, 'zonsverduistering': OPT[:1], 'maanfasen': OPT[:1],
 'rekenen-fysica': [(ZWV+'#deel1','Rekenen in de fysica')],
 'krachten-construeren': [('krachten-beweging','Krachten')],
 'krachten-beweging': [('krachten-beweging','Krachten'),('krachten-beweging#deel5','Kracht en beweging')],
 'krachten': [(ZWV+'#deel2','Zwaartekracht'),(ZWV+'#deel6','Wrijvingskracht'),(ZWV+'#deel8','Veerkracht'),('krachtmoment','Krachtmoment')],
 'snelheid-afgelegde-weg': [('snelheid','Snelheid')],
 'druk': [('druk-vaste-stoffen','Vaste stoffen'),('druk-gassen','Gassen'),('druk-vloeistoffen','Vloeistoffen'),('archimedes','Archimedeskracht')],
 'energie-vermogen': [('energie-systemen','Energie in systemen'),('arbeid-vermogen','Arbeid en vermogen'),('energie-behoud','Behoud van energie')],
 'redeneerhulp-energie': [('energie-behoud','Behoud van energie')],
 'warmte-gassen': [('warmte','Warmte'),('faseovergangen','Faseovergangen'),('gaswetten','De gaswetten')],
 'elektriciteit': [('lading-stroom','Lading en stroom'),('stroomkring','De stroomkring'),('schakelingen-4nw','Schakelingen')],
 'ladingen': [('ladingen','Ladingen')], 'elektrostatica': [('ladingen','Ladingen')],
 'krachten-op-ladingen': [('coulomb','Krachten tussen ladingen')], 'elektrisch-veld': [('elektrisch-veld','Elektrisch veld')],
 'potentiaal': [('potentiaal','Potentiaal')], 'werkblad-potentiaal': [('potentiaal','Potentiaal')],
 'schakelingen': [('schakelingen','Gemengde schakelingen')],
 'elektromagnetisme': [('magnetisme','Magnetisme'),('lorentzkracht','Kracht op een stroom'),('inductie','Inductie')],
 'kernfysica': [('atoommodel','Het atoommodel'),('kernverval','Verval van kernen'),('radioactiviteit','Radioactiviteit')],
 'rekenen-fysica-3aso': [('overzicht-fysica-3aso.html','Fysica 3de jaar')],
 'krachten-beweging-3aso': [('overzicht-fysica-3aso.html','Fysica 3de jaar')],
 'krachten-3aso': [('overzicht-fysica-3aso.html','Fysica 3de jaar')],
 'snelheid-3aso': [('snelheid-3aso','Snelheid')],
 'formuleredeneertool': [('rekenen-redeneren','Rekenen en redeneren')],
 'biologie-prikkels': [('overzicht-biologie-3aso.html','Biologie 3de jaar')],
 'biologie-klieren': [('klieren','Reactie door klieren')],
 'biologie-zenuwstelsel': [('zenuwstelsel','Het zenuwstelsel'),('coordinatie','Coördinatie')],
 'chemie-woorden-leren': [('overzicht-chemie-3aso.html','Chemie 3de jaar')],
 'chemie-stoffen': [('chemie-wetenschap','Chemie als wetenschap')], 'chemie-mengsels': [('chemie-mengsels','Stoffen en mengsels')],
 'chemie-scheidingstechnieken': [('chemie-scheidingstechnieken','Scheidingstechnieken')],
 'chemie-missie-drinkwater': [('chemie-scheidingstechnieken','Scheidingstechnieken')],
 'chemie-atoommodellen': [('chemie-atomen-elementen','Atomen en elementen')], 'chemie-atoombouw': [('chemie-atoombouw','Bouw van het atoom')],
 'elektronenconfiguratie': [('chemie-atoombouw','Bouw van het atoom'),('chemie-ionvorming','Ionvorming')],
 'chemie-pse': [('chemie-pse','Het periodiek systeem')], 'chemie-ionvorming': [('chemie-ionvorming','Ionvorming')],
 'chemie-samenstelling': [('chemie-samenstelling','Samenstelling'),('chemie-bindingen','Chemische bindingen')],
 'chemie-reactie': [('chemie-reactiewetten','Reactiewetten'),('chemie-energie','Energie bij reacties')],
 'chemie-zuren-zouten': [], 'chemie-organische-stofklassen': [],
}
CSS = ('<style>.soortbalk{display:flex;flex-wrap:wrap;align-items:center;gap:4px 14px;padding:7px 16px;box-sizing:border-box;width:100%;'
 'background:#fff;border-bottom:1px solid #cbd5de;font-size:15px;line-height:1.4;color:#1d2a36;text-align:left}'
 '.soortbalk a{color:#1f5f8b;font-weight:600;text-decoration:none}.soortbalk a:hover{text-decoration:underline}'
 '.soortbalk b{padding:1px 10px;border-radius:5px;border:2px solid #1d2a36}.soortbalk.cursus b{background:#1d2a36;color:#fff}'
 '.soortbalk .naar{display:flex;flex-wrap:wrap;gap:2px 12px}@media print{.soortbalk{display:none!important}}'
 # smal scherm: lange breuken schuiven in hun eigen vak, koppen en tabs lopen door op een volgende regel
 '@media screen and (max-width:600px){h1{overflow-wrap:anywhere;hyphens:auto}#cursus{overflow-x:clip}.fr{max-width:100%;overflow-x:auto}.blok h2,nav.tabs{flex-wrap:wrap}.paar{min-width:0;overflow-wrap:anywhere}.paar>*{min-width:0}}</style>')
OUD = re.compile(r'(?:<!--terug-->)?<a class="terug-leerplek"[^>]*>[^<]*</a>(?:<style>@media print\{\.terug-leerplek\{display:none!important\}\}</style>)?')
def balk(s, soort, links):
    s = re.sub(r'<!--soort-->.*?<!--/soort-->', '', s, flags=re.S)
    s = OUD.sub('', s, count=1)
    s = re.sub(r'<a [^>]*>\s*(?:←|‹|&larr;)\s*(?:Startpagina|Cursus: [^<]*)</a>', '', s, count=1)
    h = '<a href="index.html">← Leerplek wetenschappen</a>'
    h += f'<b>{soort}</b>'
    if links:
        h += '<span class="naar"><span>Naar de cursus:</span>' + ''.join(f'<a href="{u}">{n}</a>' for u, n in links) + '</span>'
    m = re.search(r'<body[^>]*>', s)
    return s[:m.end()] + f'<!--soort-->{CSS}<div class="soortbalk online {soort.lower()}">{h}</div><!--/soort-->' + s[m.end():]
def url(p):
    if p.endswith('.html'): return p
    a, _, k = p.partition('#'); return f'cursus-{a}.html' + ('#' + k if k else '')
fout = 0
for t, l in CURSUS.items():
    f = os.path.join(ROOT, t + '.html'); L = [(url(p), n) for p, n in l]
    for u, _ in L:
        b, _, k = u.partition('#'); c = os.path.join(ROOT, b)
        if not os.path.exists(c) or (k and f'id="{k}"' not in open(c, encoding='utf-8').read()): print('FOUTE LINK', t, u); fout = 1
    s = open(f, encoding='utf-8').read(); open(f, 'w', encoding='utf-8').write(balk(s, 'Tool', L))
for f in sorted(glob.glob(os.path.join(ROOT, 'cursus-*.html'))):
    if 'toelatingsexamen' in f: continue
    s = open(f, encoding='utf-8').read(); open(f, 'w', encoding='utf-8').write(balk(s, 'Cursus', []))
i = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read(); i = i[i.index('const TOOLS'):]; i = i[:i.index('\n];')]
for e in re.findall(r'\{ vak:.*?\}', i, re.S):
    b = re.search(r'open:"([^"#]+)', e)[1]
    if 'cursus:true' not in e and 'deel:' not in e and b[:-5] not in CURSUS: print('ONTBREEKT in CURSUS:', b); fout = 1
sys.exit(fout)
