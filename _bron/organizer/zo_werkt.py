"""Maakt zo-werkt-de-cursus.html: korte uitleg voor leerlingen (drie onderdelen, vier stappen).
Dezelfde vier stappen staan bovenaan index.html. De Word-jaarcursussen hebben dezelfde stappen vooraan op één bladzijde
(maak_docx.js, blok 'Zo werkt deze cursus'). Hou deze pagina kort: hoogstens één scherm."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ONDERDELEN = [
 ('Cursus op papier', 'Leren en oefeningen maken', 'Altijd. Hier begin je.'),
 ('Cursus online', 'Oplossingen nakijken en figuren zien bewegen', 'Nadat je op papier geoefend hebt.'),
 ('Tools', 'Extra oefenen met meteen feedback', 'Als een lesdoel nog niet lukt, of als je leerkracht het vraagt.')]
STAPPEN = [
 ('Leer', 'Lees het deel op papier. Dek De basis af en zeg ze op.'),
 ('Oefen', 'Maak Test jezelf en de opgegeven oefeningen op papier. Kijk nog niet naar de oplossing.'),
 ('Kijk na', 'Open de oplossing online, met het codewoord van je leerkracht. Was het fout? Schrijf op waarom.'),
 ('Lukt het nog niet?', 'Oefen dat lesdoel in de tool. Probeer de oefening een paar dagen later opnieuw op papier.')]
rijen = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in ONDERDELEN)
stappen = ''.join(f'<li><b>{a}</b><br>{b}</li>' for a, b in STAPPEN)
html = f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Zo studeer je met de cursus</title><link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel="stylesheet">
<style>body{{margin:0;background:#eef2f5;font-family:"Atkinson Hyperlegible",system-ui,sans-serif;color:#1d2a36;line-height:1.5;font-size:1.0625rem}}main{{max-width:52rem;margin:0 auto;padding:2rem 1.25rem 3rem}}
h1{{margin:.4rem 0 1rem;line-height:1.15}}h2{{margin:1.8rem 0 .6rem;font-size:1.3rem}}table{{width:100%;border-collapse:collapse;background:#fff}}th,td{{text-align:left;vertical-align:top;padding:.6rem .8rem;border:1px solid #cbd5de}}thead th{{background:#e2e8ee}}
ol{{list-style:none;counter-reset:s;padding:0;margin:0;display:grid;gap:.6rem}}ol li{{counter-increment:s;position:relative;background:#fff;border:1px solid #cbd5de;border-radius:8px;padding:.7rem 1rem .7rem 3.4rem}}ol li::before{{content:counter(s);position:absolute;left:.9rem;top:.75rem;width:1.7rem;height:1.7rem;border-radius:50%;background:#1d2a36;color:#fff;font-weight:700;display:grid;place-items:center}}
.terug{{color:#1f5f8b;font-weight:700;text-decoration:none}}@media print{{.terug{{display:none}}body{{background:#fff}}}}</style></head>
<body><main><a class="terug" href="index.html">← Leerplek wetenschappen</a><h1>Zo studeer je met de cursus</h1>
<p>Je moet niet alle tools doen. De cursus zegt wat je moet kennen en kunnen. Een tool helpt je als iets nog niet lukt.</p>
<h2>In vier stappen</h2><ol>{stappen}</ol>
<p><b>Elke week, 10 minuten:</b> kies een ouder hoofdstuk. Maak één Test jezelf opnieuw, zonder te kijken.</p>
<h2>Wat gebruik je wanneer?</h2><table><thead><tr><th>Onderdeel</th><th>Waarvoor?</th><th>Wanneer?</th></tr></thead><tbody>{rijen}</tbody></table></main></body></html>'''
open(os.path.join(ROOT, 'zo-werkt-de-cursus.html'), 'w', encoding='utf-8').write(html)
blok = ('<!--studeer--><nav class="studeer" aria-label="Zo studeer je"><b>Zo studeer je</b><ol>'
 '<li><b>Leer</b> op papier</li><li><b>Oefen</b> op papier</li><li><b>Kijk na</b> in de cursus online</li><li><b>Lukt het niet?</b> Oefen in de tool</li>'
 '</ol><span><b>Elke week:</b> maak één Test jezelf uit een ouder hoofdstuk opnieuw</span><a href="zo-werkt-de-cursus.html">Meer uitleg</a></nav><!--/studeer-->')
import re
f = os.path.join(ROOT, 'index.html'); s = open(f, encoding='utf-8').read()
s = re.sub(r'\s*<!--studeer-->.*?<!--/studeer-->', '', s, flags=re.S)
a = '<div class="richtingen" role="tablist"'; assert s.count(a) == 1
s = s.replace('  ' + a, '  ' + blok + '\n  ' + a)
if '.studeer{' not in s:
    s = s.replace('\n  /* drie delen: cursus, tools, studeren */', '''
  /* vier stappen bovenaan (_bron/organizer/zo_werkt.py) */
  .studeer{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem 1.4rem;margin:1rem 0 .5rem;padding:.7rem 1rem;background:var(--paper);border:1px solid var(--line);border-radius:8px}
  .studeer ol{list-style:none;counter-reset:s;display:flex;flex-wrap:wrap;gap:.4rem 1.4rem;margin:0;padding:0}
  .studeer li{counter-increment:s;display:flex;gap:.35rem;align-items:center}
  .studeer li::before{content:counter(s);flex:none;width:1.5rem;height:1.5rem;border-radius:50%;background:var(--ink);color:#fff;font-weight:700;font-size:.9rem;display:grid;place-items:center}
  .studeer a{color:#1f5f8b;font-weight:700}

  /* drie delen: cursus, tools, studeren */''', 1)
open(f, 'w', encoding='utf-8').write(s)
