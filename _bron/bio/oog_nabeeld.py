"""Nabeeld in cursus-oog.html (deel 3, na 'Kleuren zien'): uitleg, proef op papier met een vlag in de
tegengestelde kleuren, online twee proeven (vlag → wit; negatief landschap → zwart-wit), een denkvraag,
een zin in deel 4 en het begrip in de begrippenlijst. Eigen tekeningen. Idempotent."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
D = '#1D2A36'

def vlag(kleuren, w=300, h=200, punt=True):
    s = f'<svg viewBox="0 0 {w} {h}" width="{w}" xmlns="http://www.w3.org/2000/svg">'
    for i, k in enumerate(kleuren):
        s += f'<rect x="{i*w/3:.1f}" y="0" width="{w/3 + .5:.1f}" height="{h}" fill="{k}"/>'
    s += f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="none" stroke="#94a3b8"/>'
    if punt: s += f'<circle cx="{w/2}" cy="{h/2}" r="6" fill="#fff"/><circle cx="{w/2}" cy="{h/2}" r="3.5" fill="#000"/>'
    return s + '</svg>'

# landschap (eigen tekening) in drie versies: kleur (niet getoond), negatief, grijs
LAND = [('rect', 'x="0" y="0" width="400" height="300"', (74, 163, 223)),          # lucht
        ('circle', 'cx="320" cy="62" r="34"', (255, 210, 63)),                     # zon
        ('path', 'd="M0,190 Q120,140 240,180 T400,170 V300 H0Z"', (63, 174, 73)),  # heuvel
        ('rect', 'x="70" y="150" width="90" height="70"', (214, 58, 47)),          # huis
        ('path', 'd="M60,152 L115,108 L170,152Z"', (120, 60, 30)),                 # dak
        ('rect', 'x="100" y="180" width="24" height="40"', (250, 240, 220)),       # deur
        ('rect', 'x="268" y="160" width="14" height="50"', (122, 75, 42)),         # stam
        ('circle', 'cx="275" cy="140" r="36"', (46, 139, 58)),                     # kruin
        ('path', 'd="M180,300 Q210,240 240,220 L250,220 Q230,250 230,300Z"', (240, 200, 120))]  # weg
def land(mode):
    s = '<svg viewBox="0 0 400 300" width="400" xmlns="http://www.w3.org/2000/svg">'
    for tag, attr, (r, g, b) in LAND:
        if mode == 'neg': r, g, b = 255 - r, 255 - g, 255 - b
        elif mode == 'grijs':
            y = round(0.3*r + 0.59*g + 0.11*b); r = g = b = y
        s += f'<{tag} {attr} fill="rgb({r},{g},{b})"/>'
    s += '<circle cx="200" cy="150" r="6" fill="#fff"/><circle cx="200" cy="150" r="3.5" fill="#000"/>'
    return s + '</svg>'

VLAG_TEGEN = vlag(['#ffffff', '#0225db', '#10ccbf'])
WIT = '<svg viewBox="0 0 300 200" width="300" xmlns="http://www.w3.org/2000/svg"><rect width="300" height="200" fill="#fff" stroke="#cbd5e1"/><circle cx="150" cy="100" r="3.5" fill="#000"/></svg>'

BLOK = f'''<!--nabeeld--><div id="nabeeld-blok"><h3>Nabeeld</h3>
<p>Kijk je lang naar dezelfde kleur, dan raken de kegeltjes voor die kleur <b>moe</b>. Hun lichtgevoelige pigment wordt sneller afgebroken dan het weer aangemaakt wordt. Kijk je daarna naar wit, dan geven die vermoeide kegeltjes minder impulsen. De andere kegeltjes werken nog normaal. Je hersenen zien dan de <b>tegengestelde kleur</b>: het <b>nabeeld</b>. Na enkele seconden zijn de kegeltjes hersteld en verdwijnt het nabeeld.</p>
<figure class="figuur">{VLAG_TEGEN}<figcaption>Proef: kijk 20 tellen naar het zwarte puntje, zonder je ogen te bewegen. Kijk dan naar een wit blad. Welke vlag zie je?</figcaption></figure>
<p class="online-proef"><button class="knop" type="button" onclick="nabeeldProef('vlag')">▶ Probeer het nabeeld</button> <button class="knop licht" type="button" onclick="nabeeldProef('foto')">▶ Een zwart-wittekening in kleur?</button></p>
<p><b>Uitgewerkt voorbeeld · De vlag.</b> Je kijkt naar een witte, blauwe en blauwgroene vlag. Waarom zie je daarna de Belgische vlag?</p><ol><li><b>Blauw deel:</b> de blauwe kegeltjes raken moe. Op het witte blad werken vooral de rode en groene kegeltjes: de hersenen maken daar <b>geel</b> van.</li><li><b>Blauwgroen deel:</b> de groene en blauwe kegeltjes raken moe. Op het witte blad werken vooral de rode: je ziet <b>rood</b>.</li><li><b>Wit deel:</b> alle kegeltjes raken moe. Daar zie je het donkerst: <b>zwart</b>.</li></ol>
<div class="denk" data-vrij="denk_nabeeld">
  <div class="vraag"><div class="kop">Denkvraag</div><p>Je kijkt 30 tellen naar een rood hart en daarna naar een witte muur. Welke kleur heeft het nabeeld? Leg uit met de kegeltjes.</p></div>
  <div class="onder"><div class="redenering"><ol><li><span class="stap">Moe</span> De rode kegeltjes raken moe.</li><li><span class="stap">Wit</span> Op de witte muur werken vooral de groene en de blauwe kegeltjes.</li></ol><div class="besluit">Je ziet een blauwgroen hart.</div></div></div>
</div></div><!--/nabeeld-->'''

OVERLAY = '''<!--nabeeld-js--><style>#nb-laag{position:fixed;inset:0;background:#fff;z-index:9999;display:none;flex-direction:column;align-items:center;justify-content:center;gap:16px;font-family:inherit}
#nb-laag svg{width:min(80vw,560px);height:auto}#nb-laag .nb-tekst{font-size:1.15em;color:#1D2A36;text-align:center;max-width:560px}
@media print{.online-proef{display:none}}</style>
<div id="nb-laag"><div class="nb-tekst" id="nb-tekst"></div><div id="nb-beeld"></div><button class="knop licht" type="button" onclick="nabeeldStop()">Sluiten</button></div>
<script>
const NB={vlag:[%VLAG%,%WIT%],foto:[%NEG%,%GRIJS%]};let nbT=null;
function nabeeldStop(){clearInterval(nbT);document.getElementById('nb-laag').style.display='none';}
function nabeeldProef(w){const L=document.getElementById('nb-laag'),T=document.getElementById('nb-tekst'),B=document.getElementById('nb-beeld');
 L.style.display='flex';B.innerHTML=NB[w][0];let n=20;T.textContent='Kijk naar het zwarte puntje. Beweeg je ogen niet. Nog '+n+' tellen.';clearInterval(nbT);
 nbT=setInterval(()=>{n--;if(n>0){T.textContent='Kijk naar het zwarte puntje. Beweeg je ogen niet. Nog '+n+' tellen.';return;}
  clearInterval(nbT);B.innerHTML=NB[w][1];T.textContent=w==='vlag'?'Blijf naar het puntje kijken. Welke vlag zie je?':'Blijf naar het puntje kijken. Deze tekening is zwart-wit. Wat zie je?';},1000);}
</script><!--/nabeeld-js-->'''
import json
OVERLAY = (OVERLAY.replace('%VLAG%', json.dumps(VLAG_TEGEN)).replace('%WIT%', json.dumps(WIT))
           .replace('%NEG%', json.dumps(land('neg'))).replace('%GRIJS%', json.dumps(land('grijs'))))

ZIN4 = ('<p id="nabeeld-hersenen">Ook het nabeeld toont dat je <b>hersenen</b> het beeld maken: na het negatieve beeld kleuren ze '
        'een zwart-wittekening zelf in. Wat je ziet, is wat je hersenen van de impulsen maken.</p>')

f = R / 'cursus-oog.html'; s = f.read_text(encoding='utf-8')
s = re.sub(r'<!--nabeeld-->.*?<!--/nabeeld-->', '', s, flags=re.S)
s = re.sub(r'<!--nabeeld-js-->.*?<!--/nabeeld-js-->', '', s, flags=re.S)
s = re.sub(r'<p id="nabeeld-hersenen">.*?</p>', '', s, flags=re.S)
k = s.index('<p><b>Uitgewerkt voorbeeld · Staafje of kegeltje?</b>')
s = s[:k] + BLOK + s[k:]
# zin in deel 4, na de eerste alinea
i = s.index('<span class="nr">4</span>Beeldverwerking'); j = s.index('</p>', s.index('<p>', s.index('Het idee', i))) + 4
s = s[:j] + ZIN4 + s[j:]
s = s.replace('</body>', OVERLAY + '</body>', 1)
# begrippenlijst
if '>nabeeld</th>' not in s:
    s = re.sub(r'(<section[^>]*id="begrippen".*?<table[^>]*>(?:<tr class="bkop">.*?</tr>)?)',
               lambda m: m.group(1) + '<tr><th style="text-align:left;white-space:nowrap">nabeeld</th><td>beeld in de tegengestelde kleur dat je ziet nadat je lang naar een kleur keek: de kegeltjes voor die kleur zijn moe</td></tr>', s, count=1, flags=re.S)
f.write_text(s, encoding='utf-8'); print('nabeeld ingevoegd')
