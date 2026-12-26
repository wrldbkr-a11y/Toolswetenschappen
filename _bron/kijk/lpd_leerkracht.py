"""Leerplandoelen (LPD) alleen voor de leerkracht (december 2026): voor leerlingen zijn ze verborgen, met ?leerkracht achter het adres zijn ze zichtbaar.
Geldt voor elke pagina met class="lpd" (tools en leerstofoverzichten.html). Idempotent. Draaien na elke bouw van een tool of van de leerstofoverzichten."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
KOP = '<!--lpd-lk--><style>html:not(.lk) .lpd{display:none!important}</style><script>if(new URLSearchParams(location.search).has("leerkracht"))document.documentElement.classList.add("lk")</script><!--/lpd-lk-->'
n = 0
for f in sorted(R.glob('*.html')):
    t = oud = f.read_text(encoding='utf-8')
    if 'class="lpd"' not in t: continue
    t = re.sub(r'<!--lpd-lk-->.*?<!--/lpd-lk-->', '', t, flags=re.S).replace('</head>', KOP + '</head>', 1); assert KOP in t, f; n += 1
    if t != oud: f.write_text(t, encoding='utf-8')
print('leerplandoelen alleen voor de leerkracht:', n, "pagina's")
