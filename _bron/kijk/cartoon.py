"""Conceptcartoon bij de start van elk hoofdstuk, en "Terug naar de cartoon" op het einde.

Start (vóór de voorkennis): een verwonderende vraag, een tekening met 4 meningen (A–D).
Eerst schrijft de leerling zijn eigen idee op; pas daarna ziet hij de meningen en kiest hij er een.
Volgorde bij de start: cartoon → voorkennis → lesdoelen.
Einde (vóór de begrippenlijst): de leerling formuleert een antwoord met de vakwoorden van het hoofdstuk.
Voor de leerkracht (?leerkracht en Word-leerkrachtversie): welke mening klopt en welke misconceptie
achter de andere zit. Inhoud: cartoon_inhoud.py. Idempotent (markers <!--cartoon--> en <!--cartoon-terug-->).
Draai na de cursusbouw, vóór lettertype.py.
"""
import pathlib, re, sys, html
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from cartoon_inhoud import CARTOONS

REPO = pathlib.Path(__file__).resolve().parents[2]
LIJN = '<p class="papier">' + '.' * 145 + '</p>'
INK, DIM, LINE = '#1D2A36', '#51606E', '#9AA8B5'

CSS = '''<style id="cartoon-css">
.cartoon .vraag-groot{font-size:1.12em;font-weight:700;margin:4px 0 10px;line-height:1.4}
.cartoon svg{width:100%;max-width:680px;height:auto;display:block;margin:0 auto}
.cartoon .bel{cursor:pointer}
.cartoon .bel:focus{outline:none}
.cartoon .bel:focus-visible rect.ballon{stroke-dasharray:5 3}
.cartoon .bel:hover rect.ballon{stroke:#2F6FB0}
.cartoon .bel.gekozen rect.ballon{stroke:#245A91;stroke-width:3.2}
.cartoon .bel .vinkje{display:none}
.cartoon .bel.gekozen .vinkje{display:inline}
.cartoon .keuze-uitleg{font-size:.92em;color:#51606E}
.terug-cartoon .mijnkeuze{font-weight:600}
.cartoon .eigen-idee{width:100%;font:inherit;padding:8px;border:1.5px solid #D3DCE5;border-radius:8px;box-sizing:border-box}
.cartoon.dicht .meningen{display:none}
.cartoon:not(.dicht) .toon-meningen{display:none}
@media print{.cartoon .meningen{display:block!important}}
@media print{.cartoon .keuze-uitleg{display:none}}
</style>'''

JS = '''<script id="cartoon-js">(function(){
 var KEY='cartoon:'+location.pathname.split('/').pop();
 function lees(){try{return localStorage.getItem(KEY)||''}catch(e){return ''}}
 function zet(v){try{localStorage.setItem(KEY,v)}catch(e){}}
 function toon(){var v=lees();
  document.querySelectorAll('.cartoon .bel').forEach(function(b){b.classList.toggle('gekozen',b.dataset.l===v)});
  document.querySelectorAll('.mijnkeuze').forEach(function(m){var b=document.querySelector('.cartoon .bel[data-l="'+v+'"]');
   m.textContent=b?('Bij de start koos je: '+v+' ('+b.dataset.naam+').'):'Je koos bij de start nog geen mening.'})}
 document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.cartoon .bel');if(!b)return;
  zet(lees()===b.dataset.l?'':b.dataset.l);toon()});
 document.addEventListener('keydown',function(e){var b=e.target.closest&&e.target.closest('.cartoon .bel');
  if(b&&(e.key==='Enter'||e.key===' ')){e.preventDefault();b.click()}});
 var IK=KEY+':idee';
 function init(){var c=document.querySelector('.cartoon');if(!c)return;var t=c.querySelector('.eigen-idee');
  try{t.value=localStorage.getItem(IK)||''}catch(e){}
  t.addEventListener('input',function(){try{localStorage.setItem(IK,t.value)}catch(e){}});
  if(!/leerkracht/.test(location.search)&&!lees())c.classList.add('dicht');
  c.querySelector('.toon-meningen').addEventListener('click',function(){c.classList.remove('dicht')});
  document.querySelectorAll('.mijnidee').forEach(function(m){var v='';try{v=localStorage.getItem(IK)||''}catch(e){}
   m.textContent=v?('Jouw idee bij de start: “'+v+'”'):''})}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',toon);else toon();
})();</script>'''


def wrap(t, n):
    regels, r = [], ''
    for w in t.split():
        if r and len(r) + 1 + len(w) > n: regels.append(r); r = w
        else: r = (r + ' ' + w).strip()
    if r: regels.append(r)
    return regels


# ---------- tekeningen in het midden (sober, lijnwerk) ----------
def scene_voetbal(cx, cy):
    """Bal op het speelplein: drie standen, telkens dichter bij elkaar (hij rolt trager), dan stil."""
    g = [f'<line x1="{cx-120}" y1="{cy+38}" x2="{cx+120}" y2="{cy+38}" stroke="{INK}" stroke-width="1.6"/>']
    for k in range(9):   # grassprietjes
        x = cx - 112 + k * 28
        g.append(f'<path d="M{x} {cy+38} l3 -7 M{x+6} {cy+38} l-2 -6" stroke="#5c7a52" stroke-width="1.2" fill="none"/>')
    def bal(x, r, op):
        y = cy + 38 - r
        import math
        P = lambda cx_, cy_, rr, rot: ' '.join(f'{cx_+rr*math.sin(math.radians(rot+72*k)):.1f},{cy_-rr*math.cos(math.radians(rot+72*k)):.1f}' for k in range(5))
        g2 = [f'<g opacity="{op}"><clipPath id="bc{int(x)}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>',
              f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>',
              f'<g clip-path="url(#bc{int(x)})"><polygon points="{P(x, y, r*0.36, 0)}" fill="{INK}"/>']
        for k in range(5):
            a = math.radians(72 * k)
            ex, ey = x + r*1.0*math.sin(a), y - r*1.0*math.cos(a)
            vx, vy = x + r*0.36*math.sin(math.radians(72*k)), y - r*0.36*math.cos(math.radians(72*k))
            g2.append(f'<polygon points="{P(ex, ey, r*0.34, 72*k+180)}" fill="{INK}"/>')
            g2.append(f'<line x1="{vx:.1f}" y1="{vy:.1f}" x2="{x + r*0.8*math.sin(math.radians(72*k)):.1f}" y2="{y - r*0.8*math.cos(math.radians(72*k)):.1f}" stroke="{INK}" stroke-width="1"/>')
        g2.append(f'</g><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.6"/></g>')
        return ''.join(g2)
    r = 19
    xs = [cx - 125, cx - 55, cx - 2, cx + 38, cx + 78]
    for i, x in enumerate(xs):
        g.append(bal(x, r, [0.3, 0.42, 0.56, 0.75, 1][i]))
    for k in range(3):   # bewegingsstreepjes achter de eerste bal
        g.append(f'<line x1="{cx-168}" y1="{cy+38-r-6+k*6}" x2="{cx-145}" y2="{cy+38-r-6+k*6}" stroke="{LINE}" stroke-width="1.4"/>')
    g.append(f'<text x="{cx+78}" y="{cy+64}" text-anchor="middle" font-size="12" fill="{DIM}">stil</text>')
    return ''.join(g)


SCENES = {'voetbal': scene_voetbal}


def svg(c):
    W, H = 680, 470
    cx, cy = W / 2, 228
    bw, bh = 260, 112
    pos = [(14, 14), (W - 14 - bw, 14), (14, H - 14 - bh - 40), (W - 14 - bw, H - 14 - bh - 40)]
    # gezichtjes (rondje met beginletter) onder of boven de ballon, staartje ernaartoe
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="Atkinson Hyperlegible, Arial, sans-serif" role="group" aria-label="Conceptcartoon">']
    out.append(SCENES[c['scene']](cx, cy))
    for i, ((naam, tekst), (x, y)) in enumerate(zip(c['mening'], pos)):
        L = 'ABCD'[i]
        boven = i < 2
        links = i % 2 == 0
        ax = x + (bw - 40 if links else 40)            # gezichtje aan de kant van het midden
        ay = y + bh + 30 if boven else y + bh + 30
        tx = ax + (-10 if links else 10)
        out.append(f'<g class="bel" data-l="{L}" data-naam="{html.escape(naam)}" tabindex="0" role="button" aria-label="Mening {L}: {html.escape(naam)}">')
        out.append(f'<rect class="ballon" x="{x}" y="{y}" width="{bw}" height="{bh}" rx="16" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
        out.append(f'<path d="M{tx-9} {y+bh-1} L{ax-2} {ay-17} L{tx+9} {y+bh-1}" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
        out.append(f'<line x1="{tx-8}" y1="{y+bh-1}" x2="{tx+8}" y2="{y+bh-1}" stroke="#fff" stroke-width="3"/>')
        out.append(f'<text x="{x+14}" y="{y+24}" font-size="14" font-weight="700" fill="{INK}">{L}<tspan class="vinkje" fill="#245A91"> ✓ mijn keuze</tspan></text>')
        for k, regel in enumerate(wrap(tekst, 33)[:5]):
            out.append(f'<text x="{x+14}" y="{y+46+k*18}" font-size="14" fill="{INK}">{html.escape(regel)}</text>')
        out.append(f'<circle cx="{ax}" cy="{ay}" r="15" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
                   f'<text x="{ax}" y="{ay+5}" text-anchor="middle" font-size="14" font-weight="700" fill="{INK}">{naam[0]}</text>'
                   f'<text x="{ax + (-22 if links else 22)}" y="{ay+5}" text-anchor="{"end" if links else "start"}" font-size="13" fill="{DIM}">{html.escape(naam)}</text>')
        out.append('</g>')
    out.append('</svg>')
    return ''.join(out)


def start(c):
    lk = ''.join(f'<li><b>{L}</b> {html.escape(t)}</li>' for L, t in c['lk'].items())
    return ('<!--cartoon--><section class="blok cartoon" id="cartoon">\n<h2>Wat denk jij?</h2>\n'
            f'<p class="vraag-groot"><b>{html.escape(c["vraag"])}</b></p>'
            '<p><b>1. Eerst zelf.</b> Wat denk jij? Schrijf je idee op, nog zonder naar de meningen te kijken. '
            'Je mag fout zijn: op het einde van het hoofdstuk kom je hierop terug.</p>'
            + LIJN * 2 +
            '<p class="online"><textarea class="eigen-idee" rows="2" placeholder="Mijn idee: …"></textarea></p>'
            '<p class="online"><button class="knop licht toon-meningen" type="button">Toon de meningen</button></p>'
            '<div class="meningen"><p><b>2. Vier leerlingen geven hun mening.</b> Wie heeft volgens jou gelijk?</p>'
            f'<figure class="figuur">{svg(c)}</figure>'
            '<p class="keuze-uitleg online">Klik op de mening die het dichtst bij jouw idee ligt.</p>'
            '<p class="papier"><b>Mijn keuze:</b> A ☐   B ☐   C ☐   D ☐   Iets anders ☐</p></div>' +
            f'<div class="edi"><div class="kop">Bij de cartoon (alleen voor de leerkracht)</div>'
            f'<p><b>Klopt:</b> {c["juist"]}. Laat eerst kiezen (vingers 1–4 of wisbordje), niet bespreken. '
            f'Het antwoord valt in deel {html.escape(c["deel"])}: blik daar even terug op de cartoon. '
            f'Op het einde schrijven de leerlingen hun antwoord (Terug naar de cartoon).</p><ul>{lk}</ul></div>'
            '</section><!--/cartoon-->\n')


def einde(c):
    return ('<!--cartoon-terug--><section class="blok terug-cartoon" id="cartoon-terug">\n<h2>Terug naar de cartoon</h2>\n'
            f'<p class="vraag-groot"><b>{html.escape(c["vraag"])}</b></p>'
            '<p class="mijnkeuze online"></p><p class="mijnidee online"></p>'
            '<p>Kijk opnieuw naar de cartoon bij de start van dit hoofdstuk. Wie heeft gelijk? Leg uit in 3 à 4 zinnen. '
            f'Gebruik de woorden: <b>{html.escape(c["woorden"])}</b>.</p>'
            '<p><i>Zinsbegin:</i> … heeft gelijk, want … · … heeft ongelijk, want … · Dat komt door …</p>'
            + LIJN * 6 +
            '<p class="papier"><b>Veranderde je mening?</b> Wat deed je van mening veranderen?</p>' + LIJN * 2 +
            f'<details class="kijk-antw"><summary>Modelantwoord</summary><p>{html.escape(c["model"])}</p></details>'
            '</section><!--/cartoon-terug-->\n')


n = 0
for naam, c in CARTOONS.items():
    f = REPO / (naam + '.html')
    s = f.read_text(encoding='utf-8')
    s = re.sub(r'<!--cartoon-->.*?<!--/cartoon-->\n?', '', s, flags=re.S)
    s = re.sub(r'<!--cartoon-terug-->.*?<!--/cartoon-terug-->\n?', '', s, flags=re.S)
    s = re.sub(r'<!--cartoon-doel-->.*?<!--/cartoon-doel-->', '', s, flags=re.S)
    a, b = '<section class="blok" id="voorkennis">', '<section class="blok" id="begrippen">'
    assert s.count(a) == 1 and s.count(b) == 1, naam
    s = s.replace(a, start(c) + a).replace(b, einde(c) + b)
    for blok, id_ in ((CSS, 'cartoon-css'), (JS, 'cartoon-js')):
        s = re.sub(rf'<(style|script) id="{id_}">.*?</\1>', '', s, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1).replace('</body>', JS + '</body>', 1)
    f.write_text(s, encoding='utf-8'); n += 1
print(f"cartoon: {n} pagina's")
