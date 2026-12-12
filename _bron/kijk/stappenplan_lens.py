"""Stappenplan "Een beeld construeren bij een bolle lens" (3NW, hoofdstuk Lenzen).

Waarom: leerlingen passen de drie hoofdstralen mechanisch toe op de plaats van de letters.
Staat het voorwerp rechts van de lens, dan loopt het mis. De sleutel: F ligt aan de kant van
het voorwerp (waar het licht vandaan komt), F' aan de andere kant.

- cursus-lenzen.html, deel 2: de Denkstappen worden het Stappenplan, met één Let op en een
  gespiegelde figuur (voorwerp rechts). Deel 1, Ken dit: de regel over de kant van F en F'.
  Oefening 10 (het licht komt van rechts) verwijst naar het stappenplan.
- optica.html, scène 4.1–4.2: hetzelfde stappenplan, openklikbaar.
Papier en online: dezelfde tekst. Idempotent (markers <!--stappenplan-lens-->, <!--kant-->).
"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]

STAPPEN = [
    "<b>Waar komt het licht vandaan?</b> Het licht vertrekt bij het voorwerp, gaat door de lens en loopt verder naar de andere kant.",
    "<b>Benoem de brandpunten.</b> <b>F</b> ligt aan de kant van het <b>voorwerp</b>. <b>F'</b> ligt aan de <b>andere kant</b> van de lens. "
    "Staat het voorwerp rechts? Dan ligt F rechts en F' links.",
    "<b>Teken vanuit de top van de pijl de drie hoofdstralen.</b> Zeg bij elke straal de regel:<br>"
    "<b>Regel 1.</b> Evenwijdig met de hoofdas → na de lens <b>door F'</b> (de andere kant).<br>"
    "<b>Regel 2.</b> Door O → <b>rechtdoor</b>.<br>"
    "<b>Regel 3.</b> Door F (de kant van het voorwerp) → na de lens <b>evenwijdig met de hoofdas</b>.",
    "<b>Zoek het snijpunt.</b> Waar de stralen na de lens snijden, ligt de top van het beeld. "
    "Snijden ze niet? Verleng ze dan naar achter, naar de kant van het voorwerp (stippellijn).",
    "<b>Controleer.</b> Gaan de drie stralen door hetzelfde punt? Nee? Kijk stap 2 en stap 3 opnieuw na.",
    "<b>Teken het beeld</b> als een pijl tot op de hoofdas. Noteer de kenmerken: grootte (vergroot, verkleind of even groot), "
    "aard (reëel of virtueel), stand (rechtop of omgekeerd) en toepassing.",
]
INTRO = ("<p><b>De drie hoofdstralen zijn de sleutel.</b> Elke constructie steunt op de drie regels van deel 1. "
         "Ken ze precies. Ze gelden altijd, ook als het voorwerp rechts van de lens staat.</p>")
LETOP = ('<div style="background:#FFF7ED;border-left:4px solid #D97706;border-radius:0 8px 8px 0;padding:8px 12px;margin:12px 0">'
         '<b style="color:#B45309">Let op.</b> Staat het voorwerp <b>rechts</b>, dan komt het licht van rechts. De typische fout: de evenwijdige '
         'straal na de lens door het brandpunt aan de kant van het voorwerp laten gaan. Na de lens gaat hij altijd naar het brandpunt aan de '
         '<b>andere</b> kant: F\'.</div>')


def spiegel(svg, W=640):
    """Spiegel een figuur horizontaal; teksten blijven leesbaar (anker wisselt)."""
    def fx(v): return f'{W - float(v):.1f}'
    svg = re.sub(r'\b(x1|x2|cx|x)="([\d.]+)"', lambda m: f'{m.group(1)}="{fx(m.group(2))}"', svg)
    svg = re.sub(r'([ML])([\d.]+),', lambda m: f'{m.group(1)}{fx(m.group(2))},', svg)
    svg = svg.replace('text-anchor="start"', 'text-anchor="@"').replace('text-anchor="end"', 'text-anchor="start"').replace('text-anchor="@"', 'text-anchor="end"')
    return svg


# ---------------- cursus ----------------
f = R / 'cursus-lenzen.html'
s = f.read_text(encoding='utf-8')

# figuur van deel 1 (drie hoofdstralen) gespiegeld
j = s.index('Ken dit · De drie hoofdstralen')
k = s.index('<svg', j); e = s.index('</svg>', k) + 6
fig = spiegel(s[k:e])
FIG = (f'<figure class="figuur">{fig}<figcaption>Hetzelfde stappenplan, gespiegeld: het voorwerp V staat rechts. '
       "F ligt rechts, aan de kant van het voorwerp. F' ligt links. Straal 1 gaat na de lens door F'.</figcaption></figure>")

blok = ('<!--stappenplan-lens--><div class="kader"><div class="kop">Stappenplan · Een beeld construeren bij een bolle lens</div>'
        + INTRO + '<ol>' + ''.join(f'<li>{t}</li>\n' for t in STAPPEN) + '</ol></div>\n' + LETOP + '\n' + FIG + '<!--/stappenplan-lens-->')
if '<!--stappenplan-lens-->' in s:
    s = re.sub(r'<!--stappenplan-lens-->.*?<!--/stappenplan-lens-->', lambda m: blok, s, flags=re.S)
else:
    a = s.index('<div class="kader"><div class="kop">Denkstappen · Het beeld construeren')
    b = s.index('</ol></div>', a) + len('</ol></div>')
    s = s[:a] + blok + s[b:]

# Ken dit in deel 1: de kant van F en F'
KANT = "<!--kant--><br><b>F</b> ligt aan de kant van het voorwerp, <b>F'</b> aan de andere kant.<!--/kant-->"
s = re.sub(r'<!--kant-->.*?<!--/kant-->', '', s)
x = '<b>3.</b> Een straal <b>door F</b> gaat na de lens <b>evenwijdig met de hoofdas</b>.'
assert s.count(x) == 1
s = s.replace(x, x + KANT)

# oefening 10 verwijst naar het stappenplan
x = 'Let op: welk brandpunt gebruik je nu na de lens?'
y = ' Volg het stappenplan van deel 2 en begin bij stap 2.'
if x + y not in s:
    assert s.count(x) == 1
    s = s.replace(x, x + y)
f.write_text(s, encoding='utf-8')

# ---------------- tool ----------------
f = R / 'optica.html'
s = f.read_text(encoding='utf-8')
TOOL = ('<!--stappenplan-lens--><details class="stappenplan-lens" style="margin:10px 0 4px;border:1px solid #c9d6e3;border-radius:10px;padding:8px 14px">'
        '<summary style="cursor:pointer;font-weight:700">Stappenplan · Een beeld construeren (klik om te openen)</summary>'
        + INTRO.replace('deel 1', 'de cursus') + '<ol style="line-height:1.5">' + ''.join(f'<li>{t}</li>' for t in STAPPEN) + '</ol>'
        '<p style="margin:4px 0 0">Probeer het: zet <b>Voorwerp rechts van de lens</b> aan. Waar liggen F en F\' nu?</p></details><!--/stappenplan-lens-->')
s = re.sub(r'<!--stappenplan-lens-->.*?<!--/stappenplan-lens-->', '', s, flags=re.S)
anker = '<div class="grid">\n      <div class="canvas-wrap"><canvas id="c10"'
assert s.count(anker) == 1
s = s.replace(anker, TOOL + '\n    ' + anker)
f.write_text(s, encoding='utf-8')
print('stappenplan lens: cursus en tool bijgewerkt')
