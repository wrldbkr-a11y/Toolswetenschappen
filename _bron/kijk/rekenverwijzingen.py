# Zet in de cursus een klein pictogram 🧮 met een link naar het boekje "Rekenen en redeneren in de fysica",
# bij de delen waar die vaardigheid nodig is. Draai dit na de cursusbouw (samen met kijkvragen.py).
import re
R = '/home/claude/toolswetenschappen/'
NAAM = {1: 'eenheden omzetten', 2: 'machten van 10', 3: 'een formule omvormen', 4: 'een vraagstuk in zes stappen', 5: 'kwadraten, wortels en breuken',
        6: 'twee situaties vergelijken', 7: 'schatten', 8: 'de verklaringsladder', 9: 'rekenen met letters', 10: 'evenredigheid', 11: 'waar is het veld nul?'}
V = {
 'zwaartekracht-wrijving-veer': {1: [1, 2], 3: [3, 10], 8: [1, 10]}, 'snelheid': {3: [1], 4: [3, 10]}, 'snelheid-3aso': {3: [1], 4: [3, 10]}, 'lenzen': {3: [3]},
 'krachten-3aso': {1: [1, 2], 8: [3], 10: [1]},
 'druk-vaste-stoffen': {2: [1, 3], 4: [6]}, 'druk-vloeistoffen': {1: [4], 2: [6]}, 'druk-gassen': {1: [8], 2: [8]}, 'energie-systemen': {4: [5]},
 'energie-behoud': {2: [6]}, 'warmte': {5: [4]}, 'gaswetten': {1: [6]}, 'schakelingen-4nw': {2: [5]},
 'coulomb': {1: [10], 2: [11]}, 'elektrisch-veld': {1: [10, 11]}, 'potentiaal': {1: [9]}, 'lorentzkracht': {2: [9]}, 'kernverval': {4: [2]},
}
n = 0
for p, delen in V.items():
    f = R + f'cursus-{p}.html'; s = open(f, encoding='utf-8').read()
    s = re.sub(r'<p class="rekenverw".*?</p>', '', s, flags=re.S)
    for d, rs in delen.items():
        m = re.search(rf'<section class="blok[^"]*" id="deel{d}"[^>]*>\s*<h2.*?</h2>', s, re.S)
        if not m: print('niet gevonden', p, d); continue
        links = ' · '.join(f'<a href="cursus-rekenen-redeneren.html#deel{r}">deel {r} ({NAAM[r]})</a>' for r in rs)
        blok = f'<p class="rekenverw" style="font-size:.92em;color:#475569;margin:4px 0 8px">🧮 <i>Rekenen en redeneren:</i> {links}</p>'
        s = s[:m.end()] + blok + s[m.end():]; n += 1
    open(f, 'w', encoding='utf-8').write(s)
print('rekenverwijzingen:', n)
