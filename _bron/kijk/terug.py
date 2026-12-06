"""Zet bovenaan elke pagina een link terug naar de Leerplek (index.html), in hetzelfde tabblad.
Pagina's die al een link naar index.html hebben, worden overgeslagen. Mag meermaals lopen."""
import re, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LINK = ('<!--terug--><a class="terug-leerplek" href="index.html" style="display:inline-block;margin:10px 0 0 16px;'
        'font:600 15px/1.3 inherit;color:#1f5f8b;text-decoration:none">← Leerplek wetenschappen</a>'
        '<style>@media print{.terug-leerplek{display:none!important}}</style>')
n = 0
for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
    b = os.path.basename(f)
    if b in ('index.html',) or b.startswith('_'): continue
    s = open(f, encoding='utf-8').read()
    if '<!--terug-->' in s or 'href="index.html' in s: continue
    m = re.search(r'<body[^>]*>', s)
    if not m: continue
    s = s[:m.end()] + LINK + s[m.end():]
    open(f, 'w', encoding='utf-8').write(s); n += 1
print('terug-link toegevoegd:', n)
