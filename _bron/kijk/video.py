"""Video's van buiten (alleen online, klasse `online`: niet in Word). Een link, geen kopie van de video.
Per item: pagina, deel, titel, maker, link naar de video, link naar de site, korte zin. Het blok staat aan het
einde van het deel, vóór "Kijk terug naar de figuur" en Test jezelf. Idempotent (<!--video-->). Draai vóór lettertype.py.
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
V = [
    dict(pagina='cursus-zenuwstelsel.html', deel='deel4', titel='Bouw van het zenuwstelsel', maker='Biojuf',
         video='https://www.youtube.com/watch?v=9BSD1002nuI&t=251s', site='https://biojuf.nl/zenuwstelsel/',
         zin='Vanaf 4:11 zie je het sensorisch neuron, het schakelneuron en het motorisch neuron aan het werk.'),
]
for v in V:
    p = os.path.join(ROOT, v['pagina']); s = open(p, encoding='utf-8').read()
    s = re.sub(r'<!--video-->.*?<!--/video-->', '', s, flags=re.S)
    a = s.index(f'id="{v["deel"]}"'); b = s.find('<section', a + 10); b = len(s) if b < 0 else b
    d = s[a:b]
    k = d.find('Kijk terug')
    k = d.rfind('<div', 0, k) if k >= 0 else d.find('<div class="denk testjezelf"')
    blok = (f'<!--video--><div class="online video-link" style="border:1px solid #d6dde3;border-radius:10px;padding:10px 14px;margin:14px 0;background:#fff">'
            f'<p style="margin:0 0 4px"><b>▶ Video:</b> <a href="{v["video"]}" target="_blank" rel="noopener">{v["titel"]}</a> ({v["maker"]})</p>'
            f'<p style="margin:0">{v["zin"]} Meer uitleg op <a href="{v["site"]}" target="_blank" rel="noopener">{v["site"].split("//")[1].rstrip("/")}</a>.</p></div><!--/video-->')
    s = s[:a + k] + blok + s[a + k:]
    open(p, 'w', encoding='utf-8').write(s)
print('video:', len(V))
