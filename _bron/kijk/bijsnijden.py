"""Figuren op schaal (figure.opschaal) bijsnijden tot de tekening + de ruimte die de oplossing nodig heeft + 0,75 cm.
De schaal blijft (1 eenheid = 1 px online; 20 eenheden = 0,5 cm in Word); het schaallijntje komt links onder de tekening.
Oefening en oplossing krijgen hetzelfde kader. Gebruik: python3 bijsnijden.py cursus-a cursus-b …  Idempotent."""
import json, os, pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[2]
pags = sys.argv[1:]
env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
data = json.loads(subprocess.run(['node', str(R / '_bron/kijk/bijsnijden_meet.js'), *pags], capture_output=True, text=True, env=env, check=True).stdout)
for pag, lijst in data.items():
    f = R / (pag + '.html'); s = f.read_text(encoding='utf-8')
    # svg's van figure.opschaal in documentvolgorde (zelfde volgorde als querySelectorAll)
    posities = []
    for m in re.finditer(r'<figure class="[^"]*\bopschaal\b[^"]*"[^>]*>', s):
        k = s.index('<svg', m.end()); posities.append(k)
    assert len(posities) == len(lijst), (pag, len(posities), len(lijst))
    for k, crop in sorted(zip(posities, lijst), reverse=True):
        if not crop: continue
        x0, y0, w, h, dx, dy = crop
        e = s.index('>', k); tag = s[k:e + 1]
        nt = re.sub(r'viewBox="[^"]*"', f'viewBox="{x0} {y0} {w} {h}"', tag)
        nt = re.sub(r'\swidth="[^"]*"', f' width="{w}"', nt)
        nt = re.sub(r'\sheight="[^"]*"', f' height="{h}"', nt)
        einde = s.index('</svg>', e)
        body = s[e + 1:einde]
        if dx is not None:
            body = re.sub(r'<g class="schaallijn"(?: transform="[^"]*")?', f'<g class="schaallijn" transform="translate({dx},{dy})"', body, count=1)
        s = s[:k] + nt + body + s[einde:]
    f.write_text(s, encoding='utf-8')
    print(pag, sum(1 for c in lijst if c), 'figuren bijgesneden')
