# Vult cursus-receptoren-organismen.html aan met de vaste vakken Ken dit en Let op (de bouw van die pagina, bio3_nieuw.py, mist assets).
# Idempotent. Draai na de cursusbouw, vóór lettertype.py.
import re, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
pad = os.path.join(ROOT, 'cursus-receptoren-organismen.html')
s = open(pad, encoding='utf-8').read()
s = re.sub(r'<!--aanvul-->.*?<!--/aanvul-->', '', s, flags=re.S)
KADER = {
 'deel1': ('<div class="kader"><div class="kop">Herken dit · Receptoren bij dieren</div><p>Veel dieren hebben receptoren voor prikkels die wij niet waarnemen.</p>'
           '<ul><li>Een <b>bij</b> ziet uv-licht.</li><li>Een <b>slang</b> voelt warmte (infrarood) van een prooi.</li><li>Een <b>vleermuis</b> hoort de echo van haar eigen geluid.</li><li>Een <b>haai</b> voelt elektrische velden van andere dieren.</li></ul></div>'),
 'deel2': ('<div class="kader"><div class="kop">Herken dit · Receptoren bij planten</div><p>Planten vangen prikkels op en reageren meestal door te <b>groeien</b>: een <b>tropisme</b>. Sommige planten reageren snel, doordat cellen water verliezen of opnemen (turgor): het kruidje-roer-mij-niet en de venusvliegenval.</p>'
           '<ul><li><b>Fototropie</b>: groei naar het licht (stengel).</li><li><b>Geotropie</b>: groei volgens de zwaartekracht (wortel naar beneden).</li></ul></div>'
           '<div style="background:#FFF7ED;border-left:4px solid #D97706;border-radius:0 8px 8px 0;padding:8px 12px;margin:12px 0"><b style="color:#B45309">Let op.</b> Een plant heeft geen zenuwstelsel en geen spieren. Ze reageert meestal traag, door anders te groeien. Snelle bewegingen (kruidje-roer-mij-niet, venusvliegenval) komen door een verandering van turgor, niet door groei.</div>'),
}
n = 0
for deel, blok in KADER.items():
    m = re.search(r'(<section class="blok" id="' + deel + r'"[^>]*>.*?<div class="idee"[^>]*>.*?</div>)', s, re.S)
    if m:
        s = s[:m.end(1)] + '<!--aanvul-->' + blok + '<!--/aanvul-->' + s[m.end(1):]; n += 1
    else:
        print('geen idee-vak in', deel)
open(pad, 'w', encoding='utf-8').write(s)
print('aangevuld:', n)
