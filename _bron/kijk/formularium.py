# Formularium per fysicacursus (MD 06.40). Idempotent.
#  1. maakt formularium-<id>.html (online, ook afdrukbaar)
#  2. zet in "Wat moet je kennen en kunnen?" van elke cursuspagina een verwijzing naar het formularium
#  3. zet het formularium als tool op de startpagina (index.html)
# De Word-versie leest formularium_inhoud.py rechtstreeks (bouw_jaar.py → maak_docx.js).
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
from formularium_inhoud import FORM, NAAM

CSS = """:root{--text:#1D2A36;--dim:#51606E;--line:#D3DCE5;--accent:#2F6FB0;--font:'Atkinson Hyperlegible',Verdana,system-ui,sans-serif}
*{box-sizing:border-box}body{margin:0;background:#EEF2F5;color:var(--text);font-family:var(--font);line-height:1.55}
main{max-width:900px;margin:0 auto;padding:32px 20px 60px}
.terug{font-size:14px;color:var(--accent);text-decoration:none}
h1{font-size:1.9rem;margin:10px 0 6px}p.intro{color:var(--dim);max-width:70ch;margin:0 0 20px}
section{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin:0 0 14px;break-inside:avoid}
h2{font-size:1.05rem;margin:0 0 8px}
table{width:100%;border-collapse:collapse;font-size:15px;table-layout:fixed}td{padding:7px 8px;border-top:1px solid #E6ECF1;vertical-align:middle}
td.v{width:28px;color:var(--dim)}td.g{width:36%}td.f{width:36%;font-weight:700;white-space:nowrap}td.e{color:var(--dim);font-size:14px}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.2;margin:0 .12em;font-size:.95em}
.fr>span{padding:0 .25em;white-space:nowrap}.fr>span:first-child{border-bottom:1.3px solid currentColor}
@media print{body{background:#fff}main{padding:0}section{border:none;padding:6px 0}.terug{display:none}}"""


def pagina(vid):
    delen = []
    for hfd, rijen in FORM[vid]:
        trs = ''.join(f'<tr><td class="v">☐</td><td class="g">{g}</td><td class="f">{f}</td><td class="e">{e}</td></tr>' for g, f, e in rijen)
        delen.append(f'<section><h2>{hfd}</h2><table>{trs}</table></section>')
    return f"""<!DOCTYPE html>
<html lang="nl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Formularium {NAAM[vid]}</title>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><main>
<a class="terug" href="index.html">← Leerplek wetenschappen</a>
<h1>Formularium {NAAM[vid]}</h1>
<p class="intro">Alle formules van het jaar, per hoofdstuk. Na elk hoofdstuk komen er formules bij. Vink aan wat je al gezien hebt. Gebruik het formularium om te oefenen en om een formule terug te vinden. Weet ook wat elke letter betekent en in welke eenheid je ze schrijft.</p>
{''.join(delen)}
</main></body></html>
"""


BRON = {   # vaste lijst, zodat het script ook zonder Word-bouw werkt
    'fysica-3aso': ['cursus-krachten-3aso', 'cursus-snelheid-3aso'],
    'fysica-3nw': ['cursus-zien-door-licht', 'cursus-weerkaatsing', 'cursus-lichtbreking', 'cursus-lenzen', 'cursus-zwaartekracht-wrijving-veer',
                   'cursus-krachten-beweging', 'cursus-krachtmoment', 'cursus-snelheid'],
    'fysica-4nw': ['cursus-druk-vaste-stoffen', 'cursus-druk-gassen', 'cursus-druk-vloeistoffen', 'cursus-archimedes', 'cursus-energie-systemen',
                   'cursus-arbeid-vermogen', 'cursus-energie-behoud', 'cursus-warmte', 'cursus-faseovergangen', 'cursus-gaswetten',
                   'cursus-lading-stroom', 'cursus-stroomkring', 'cursus-schakelingen-4nw'],
    'fysica-5wet': ['cursus-ladingen', 'cursus-coulomb', 'cursus-elektrisch-veld', 'cursus-potentiaal', 'cursus-schakelingen', 'cursus-magnetisme',
                    'cursus-lorentzkracht', 'cursus-inductie', 'cursus-atoommodel', 'cursus-kernverval', 'cursus-radioactiviteit'],
}

INDEX = {'fysica-3aso': ('andere', 3), 'fysica-3nw': ('wet', 3), 'fysica-4nw': ('wet', 4), 'fysica-5wet': ('wet', 5)}

n = 0
for vid in FORM:
    (R / f'formularium-{vid}.html').write_text(pagina(vid), encoding='utf-8')
    for pag in BRON[vid]:
        f = R / f'{pag}.html'
        s = f.read_text(encoding='utf-8')
        oud = s
        s = re.sub(r'<!--form-->.*?<!--/form-->', '', s, flags=re.S)
        regel = (f'<!--form--><p class="formlink">Alle formules van het jaar staan samen in het '
                 f'<a href="formularium-{vid}.html">formularium {NAAM[vid]}</a>.</p><!--/form-->')
        s = s.replace('<!--/kern-->', '<!--/kern-->' + regel)
        if s != oud: f.write_text(s, encoding='utf-8'); n += 1

# startpagina
ix = R / 'index.html'
s = ix.read_text(encoding='utf-8')
s = re.sub(r'  \{ vak:"Fysica"[^\n]*titel:"Formularium"[^\n]*\n[^\n]*\n[^\n]*formularium-[^\n]*\n', '', s)
for vid, (richting, jaar) in INDEX.items():
    item = (f'  {{ vak:"Fysica", richting:"{richting}", icoon:"formule", jaren:[{jaar}], hfd:"Heel het jaar", titel:"Formularium",\n'
            f'    tekst:"Alle formules van het jaar per hoofdstuk, met de eenheden. Het groeit mee met de cursus.",\n'
            f'    open:"formularium-{vid}.html", bestand:"formularium-{vid}.html" }},\n')
    anker = '  { vak:"Fysica", richting:"' + richting + '"'
    i = s.index(anker)
    s = s[:i] + item + s[i:]
ix.write_text(s, encoding='utf-8')
print(f'formularium: {len(FORM)} pagina\'s, {n} cursuspagina\'s aangepast')
