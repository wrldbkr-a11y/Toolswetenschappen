# Link naar de redeneerhulp (redeneerhulp-….html) onder "Terug naar de cartoon" van het hoofdstuk.
# Idempotent. Draai na cartoon.py:  python3 _bron/kijk/redeneerhulp.py
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HULP = {'energie-behoud': ('redeneerhulp-energie.html', 'Behoud van energie en rendement')}
for pag, (tool, naam) in HULP.items():
    pad = os.path.join(R, f'cursus-{pag}.html'); s = open(pad, encoding='utf-8').read()
    s = re.sub(r'<!--redeneerhulp-->.*?<!--/redeneerhulp-->', '', s, flags=re.S)
    m = re.search(r'(<section class="blok[^"]*" id="cartoonterug[^"]*"[^>]*>.*?)(</section>)', s, re.S)
    assert m, pag
    s = s[:m.end(1)] + f'<!--redeneerhulp--><a class="toolknop" href="{tool}">▶ Oefen je uitleg met de redeneerhulp · {naam}</a><!--/redeneerhulp-->' + s[m.end(1):]
    open(pad, 'w', encoding='utf-8').write(s); print('redeneerhulp-link:', pag)
