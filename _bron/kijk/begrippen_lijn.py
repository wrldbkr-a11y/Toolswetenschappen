"""Begrippenlijst achteraan elk hoofdstuk: kopregel Begrip | Betekenis, en daaronder schrijflijnen
voor de leerling (alleen op papier/Word; online verborgen). Ruimt ook de oude ★ en de kolom
'In mijn eigen woorden' op. Idempotent."""
import pathlib, re
REPO = pathlib.Path(__file__).resolve().parents[2]
CSS = '<style id="papier-css">.papier{display:none}</style>'
KOP = '<tr class="bkop"><th style="text-align:left">Begrip</th><th style="text-align:left">Betekenis</th></tr>'
LIJN = '<p class="papier">' + '.' * 145 + '</p>'   # 145 punten = volle regelbreedte in Word (Arial 11 pt)
ONDER = ('<p class="papier"><b>Mijn uitleg.</b> Kies een begrip dat je moeilijk vindt. Leg in je eigen woorden uit '
         'waarvoor het dient of hoe het werkt, met een voorbeeld.</p>' + LIJN * 8)
n = 0
for f in sorted(REPO.glob('cursus-*.html')):
    s = f.read_text(encoding='utf-8')
    if 'id="begrippen"' not in s: continue
    i = s.index('id="begrippen"'); j = s.find('</section>', i)
    sec = s[i:j]
    sec = sec.replace('<span class="ster">★ </span>', '')
    sec = re.sub(r'<p class="ster-uitleg">.*?</p>', '', sec, flags=re.S)
    sec = sec.replace('<td class="papier">…………………………………</td>', '')
    sec = re.sub(r'<tr class="bkop">.*?</tr>', '', sec)
    sec = re.sub(r'<p class="papier">.*?</p>', '', sec, flags=re.S)
    sec = re.sub(r'(<table[^>]*>)', r'\1' + KOP, sec, count=1)
    sec = sec.replace('</table>', '</table>' + ONDER, 1)
    s = s[:i] + sec + s[j:]
    if CSS not in s: s = s.replace('</head>', CSS + '</head>', 1)
    f.write_text(s, encoding='utf-8'); n += 1
print(f"begrippen_lijn: {n} pagina's")
