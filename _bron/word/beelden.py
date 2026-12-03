# Maakt de iconen voor de jaarcursussen in Word:
#  - per thema het icoon van de startpagina, groot in een gekleurde cirkel
# Gebruik: python3 -I /home/claude/toolswetenschappen/_bron/word/beelden.py   (daarna bouw_jaar.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
R = '/home/claude/toolswetenschappen/'
BD = '/home/claude/word/beeld/'
os.makedirs(BD, exist_ok=True)
exec(open(R + '_bron/organizer/organizer_inhoud.py', encoding='utf-8').read())
from hfd_iconen import NIEUW, HFD

idx = open(R + 'index.html', encoding='utf-8').read()
ICONEN_JS = idx[idx.index("const A = 'marker-end"):idx.index('};', idx.index('const ICONEN = {')) + 2]


def licht(hexk, f=0.86):
    r, g, b = (int(hexk[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(round(c + (255 - c) * f) for c in (r, g, b))


with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(device_scale_factor=2)
    for o in ORG:
        for t in o['themas']:
            # icoon
            pg.set_content('<body style="margin:0"><div id="i"></div></body>'); pg.add_script_tag(content=ICONEN_JS + ';window.ICO=ICONEN;window.DF=DEFS;'); pg.evaluate('N => Object.assign(ICO, N)', NIEUW)
            pg.evaluate('''([n, k, l]) => { document.getElementById("i").innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300" viewBox="-14 -14 76 76"><circle cx="24" cy="24" r="37" fill="${l}"/><g fill="none" stroke="${k}" color="${k}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">${(DF + (ICO[n] || "")).replaceAll("PIJL", "pijl-" + n)}</g></svg>`; }''', [t['icoon'], o['kleur'], licht(o['kleur'])])
            pg.locator('#i svg').screenshot(path=f'{BD}icoon_{t["icoon"]}_{o["kleur"][1:]}.png', omit_background=True)
            for h in t['hfd']:      # hoofdstukicoon
                n = HFD[o['id']][f"{t['nr'][-1]}_{h[0]}"]
                pg.evaluate('''([n, k, l]) => { document.getElementById("i").innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300" viewBox="-14 -14 76 76"><circle cx="24" cy="24" r="37" fill="${l}"/><g fill="none" stroke="${k}" color="${k}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">${(DF + (ICO[n] || "")).replaceAll("PIJL", "pijl-" + n)}</g></svg>`; }''', [n, o['kleur'], '#FFFFFF'])
                pg.locator('#i svg').screenshot(path=f'{BD}hfd_{n}_{o["kleur"][1:]}.png', omit_background=True)
    b.close()
print('iconen klaar')
