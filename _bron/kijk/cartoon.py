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


def esc(t):
    """Escapen, maar <sub>, <sup>, <b> en <i> blijven opmaak (bv. F<sub>A</sub>)."""
    return re.sub(r'&lt;(/?)(sub|sup|b|i)&gt;', r'<\1\2>', html.escape(t))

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
 var PAG=location.pathname.split('/').pop();
 function get(k){try{return localStorage.getItem(k)||''}catch(e){return ''}}
 function put(k,v){try{localStorage.setItem(k,v)}catch(e){}}
 function sleutel(el){return 'cartoon:'+PAG+':'+el.dataset.sleutel}
 function toon(){
  document.querySelectorAll('.cartoon').forEach(function(c){var v=get(sleutel(c));
   c.querySelectorAll('.bel').forEach(function(b){b.classList.toggle('gekozen',b.dataset.l===v)})});
  document.querySelectorAll('.terug-cartoon').forEach(function(t){var k=sleutel(t),v=get(k),i=get(k+':idee');
   var c=document.querySelector('.cartoon[data-sleutel="'+t.dataset.sleutel+'"]');
   var b=c&&c.querySelector('.bel[data-l="'+v+'"]');
   t.querySelector('.mijnkeuze').textContent=b?('Bij de start koos je: '+v+' ('+b.dataset.naam+').'):'Je koos bij de start nog geen mening.';
   t.querySelector('.mijnidee').textContent=i?('Jouw idee bij de start: “'+i+'”'):''})}
 document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.cartoon .bel');if(!b)return;
  var k=sleutel(b.closest('.cartoon'));put(k,get(k)===b.dataset.l?'':b.dataset.l);toon()});
 document.addEventListener('keydown',function(e){var b=e.target.closest&&e.target.closest('.cartoon .bel');
  if(b&&(e.key==='Enter'||e.key===' ')){e.preventDefault();b.click()}});
 function init(){document.querySelectorAll('.cartoon').forEach(function(c){var k=sleutel(c),t=c.querySelector('.eigen-idee');
   t.value=get(k+':idee');t.addEventListener('input',function(){put(k+':idee',t.value);toon()});
   if(!/leerkracht/.test(location.search)&&!get(k))c.classList.add('dicht');
   c.querySelector('.toon-meningen').addEventListener('click',function(){c.classList.remove('dicht')})});toon()}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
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


def _lbl(x, y, t, anchor='middle', size=12):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{DIM}">{t}</text>'


def scene_donker(cx, cy):
    g = [f'<rect x="{cx-85}" y="{cy-52}" width="170" height="96" rx="4" fill="{INK}"/>',
         f'<rect x="{cx-22}" y="{cy-30}" width="44" height="74" fill="none" stroke="#3d4d5c" stroke-width="1.5"/>',
         f'<circle cx="{cx+14}" cy="{cy+12}" r="2.5" fill="#3d4d5c"/>',
         f'<rect x="{cx+104}" y="{cy-22}" width="18" height="28" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.5"/>',
         f'<rect x="{cx+109}" y="{cy-10}" width="8" height="12" rx="1.5" fill="{INK}"/>',
         _lbl(cx + 113, cy + 22, 'licht uit'), _lbl(cx, cy + 58, 'kamer zonder ramen')]
    return ''.join(g)


def scene_spiegel_blad(cx, cy):
    g = [f'<circle cx="{cx}" cy="{cy-44}" r="11" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="{cx-6}" y="{cy-66}" width="12" height="10" fill="{INK}"/>',
         f'<line x1="{cx}" y1="{cy-66}" x2="{cx}" y2="{cy-74}" stroke="{INK}" stroke-width="1.4"/>']
    for x2 in (cx - 105, cx + 105):
        g.append(f'<line x1="{cx + (-8 if x2 < cx else 8)}" y1="{cy-38}" x2="{x2}" y2="{cy-6}" stroke="{LINE}" stroke-width="1.3" stroke-dasharray="4 3"/>')
    g += [f'<rect x="{cx-160}" y="{cy-22}" width="90" height="62" rx="3" fill="#eef3f7" stroke="{INK}" stroke-width="2.2"/>',
          f'<path d="M{cx-150} {cy+14} l22 -30 M{cx-142} {cy+28} l30 -42" stroke="#fff" stroke-width="3"/>',
          f'<path d="M{cx+70} {cy-22} h74 l16 16 v46 h-90 z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
          f'<path d="M{cx+144} {cy-22} v16 h16" fill="none" stroke="{INK}" stroke-width="1.2"/>',
          _lbl(cx - 115, cy + 56, 'spiegel'), _lbl(cx + 115, cy + 56, 'wit blad')]
    return ''.join(g)


def scene_rietje(cx, cy):
    top, bot, wl = cy - 58, cy + 56, cy - 14
    g = [f'<path d="M{cx-38} {wl} L{cx-31} {bot} H{cx+31} L{cx+38} {wl} Z" fill="#dcebf5"/>',
         f'<line x1="{cx-38}" y1="{wl}" x2="{cx+38}" y2="{wl}" stroke="#7aa3c2" stroke-width="1.4"/>',
         f'<line x1="{cx+30}" y1="{cy-84}" x2="{cx+6}" y2="{wl}" stroke="{DIM}" stroke-width="6" stroke-linecap="round"/>',
         f'<line x1="{cx+6}" y1="{wl}" x2="{cx-34}" y2="{wl+40}" stroke="{DIM}" stroke-width="6" stroke-linecap="round"/>'   # knik op het wateroppervlak, lijnen sluiten aan,
         f'<path d="M{cx-45} {top} L{cx-35} {bot} H{cx+35} L{cx+45} {top}" fill="none" stroke="{INK}" stroke-width="1.8"/>',
         _lbl(cx + 80, wl + 4, 'water', 'start')]
    return ''.join(g)


def scene_lens_raam(cx, cy):
    t = cy + 52                                   # tafel
    g = [f'<line x1="{cx-210}" y1="{t}" x2="{cx+200}" y2="{t}" stroke="{INK}" stroke-width="1.6"/>',
         # raam in de linkermuur
         f'<line x1="{cx-200}" y1="{cy-70}" x2="{cx-200}" y2="{t}" stroke="{INK}" stroke-width="3"/>',
         f'<rect x="{cx-206}" y="{cy-50}" width="12" height="70" fill="#e3eef6" stroke="{INK}" stroke-width="1.4"/>',
         _lbl(cx - 186, cy - 56, 'raam', 'start'),
         # bolle lens op een voetje
         f'<path d="M{cx} {cy-62} Q{cx+28} {cy-12} {cx} {cy+38} Q{cx-28} {cy-12} {cx} {cy-62} Z" fill="#e3eef6" stroke="{INK}" stroke-width="1.8"/>',
         f'<line x1="{cx}" y1="{cy+38}" x2="{cx}" y2="{t-4}" stroke="{INK}" stroke-width="2"/>',
         f'<rect x="{cx-14}" y="{t-5}" width="28" height="5" fill="{INK}"/>',
         # blad papier voor de bovenste helft van de lens
         f'<rect x="{cx-26}" y="{cy-66}" width="4" height="54" fill="#fff" stroke="{INK}" stroke-width="1.4"/>',
         _lbl(cx - 32, cy - 50, 'papier', 'end'), _lbl(cx + 24, cy + 20, 'bolle lens', 'start'),
         # muur rechts
         f'<line x1="{cx+180}" y1="{cy-70}" x2="{cx+180}" y2="{t}" stroke="{INK}" stroke-width="5"/>',
         f'<text x="{cx+158}" y="{cy}" text-anchor="middle" font-size="26" font-weight="700" fill="{DIM}">?</text>',
         _lbl(cx + 188, cy - 58, 'muur', 'start')]
    return ''.join(g)


def scene_gsm(cx, cy):
    g = [f'<rect x="{cx-46}" y="{cy-64}" width="92" height="132" rx="12" fill="#fff" stroke="{INK}" stroke-width="1.8"/>',
         f'<rect x="{cx-38}" y="{cy-50}" width="76" height="104" rx="3" fill="#f4f6f8"/>',
         f'<rect x="{cx-14}" y="{cy-60}" width="28" height="4" rx="2" fill="{INK}"/>',
         f'<rect x="{cx-34}" y="{cy-30}" width="68" height="40" rx="8" fill="#fff" stroke="{INK}" stroke-width="1.2"/>',
         f'<text x="{cx-28}" y="{cy-14}" font-size="11.5" fill="{INK}">Ik ben er</text>',
         f'<text x="{cx-28}" y="{cy+2}" font-size="11.5" fill="{INK}">binnen 10.</text>']
    return ''.join(g)


def scene_kist_touwen(cx, cy):
    x0, y0 = cx - 150, cy - 12
    g = [f'<rect x="{x0}" y="{y0-6}" width="62" height="56" fill="#f3ede4" stroke="{INK}" stroke-width="1.8"/>',
         f'<rect x="{x0+6}" y="{y0}" width="50" height="44" fill="none" stroke="{INK}" stroke-width="1"/>',
         _lbl(x0 + 31, y0 + 66, 'van bovenaf gezien')]
    for dy, lab in ((-48, 'touw 1: 30 N'), (40, 'touw 2: 30 N')):
        g.append(f'<path d="M{x0+62} {y0+22} L{cx+100} {y0+22+dy}" stroke="{DIM}" stroke-width="2.4" fill="none"/>')
        g.append(f'<circle cx="{cx+104}" cy="{y0+22+dy}" r="4" fill="#fff" stroke="{DIM}" stroke-width="2"/>')
        g.append(_lbl(cx + 116, y0 + 26 + dy, lab, 'start'))
    return ''.join(g)


def scene_iss(cx, cy):
    g = [f'<path d="M{cx-190} {cy+66} Q{cx} {cy+20} {cx+190} {cy+66} Z" fill="#e3eef6" stroke="{INK}" stroke-width="1.6"/>',
         _lbl(cx + 70, cy + 60, 'aarde'),
         f'<line x1="{cx}" y1="{cy-26}" x2="{cx}" y2="{cy+40}" stroke="{LINE}" stroke-width="1.3" stroke-dasharray="4 3"/>',
         _lbl(cx + 8, cy + 14, '400 km', 'start')]
    sx, sy = cx, cy - 40
    g += [f'<rect x="{sx-20}" y="{sy-7}" width="40" height="14" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
    for d in (-1, 1):
        x = sx + d * 24 - (36 if d < 0 else 0)
        g.append(f'<line x1="{sx + d*20}" y1="{sy}" x2="{sx + d*24}" y2="{sy}" stroke="{INK}" stroke-width="1.6"/>')
        g.append(f'<rect x="{x}" y="{sy-11}" width="36" height="22" fill="#eef3f7" stroke="{INK}" stroke-width="1.4"/>')
        g.append(f'<path d="M{x+12} {sy-11} v22 M{x+24} {sy-11} v22 M{x} {sy} h36" stroke="{INK}" stroke-width=".8"/>')
    g.append(_lbl(sx, sy - 18, 'ruimtestation'))
    return ''.join(g)


def scene_kast_vloer(cx, cy):
    g = [f'<line x1="{cx-170}" y1="{cy+54}" x2="{cx+170}" y2="{cy+54}" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="{cx-42}" y="{cy-62}" width="84" height="110" rx="2" fill="#f3ede4" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx} {cy-58} v102" stroke="{INK}" stroke-width="1.3"/>',
         f'<circle cx="{cx-6}" cy="{cy-6}" r="2.6" fill="{INK}"/><circle cx="{cx+6}" cy="{cy-6}" r="2.6" fill="{INK}"/>',
         f'<rect x="{cx-38}" y="{cy+48}" width="8" height="6" fill="{INK}"/><rect x="{cx+30}" y="{cy+48}" width="8" height="6" fill="{INK}"/>']
    return ''.join(g)


def scene_veer_tas(cx, cy):
    top = cy - 54
    g = [f'<line x1="{cx-90}" y1="{top}" x2="{cx+90}" y2="{top}" stroke="{INK}" stroke-width="2"/>']
    for k in range(9):
        g.append(f'<line x1="{cx-86+k*20}" y1="{top}" x2="{cx-96+k*20}" y2="{top-8}" stroke="{INK}" stroke-width="1"/>')

    def veer(x, L, n):
        p = [f'M{x} {top} v6']
        st = (L - 12) / 12
        for k in range(12):
            p.append(f'l{8 if k % 2 == 0 else -16 if k < 11 else 8} {st:.1f}' if k else f'l8 {st:.1f}')
        p.append('l0 0')
        d = f'M{x} {top} v6 ' + ' '.join(f'L{x + (8 if k % 2 == 0 else -8)} {top + 6 + st*(k+0.5):.1f}' for k in range(12)) + f' L{x} {top + L - 6:.1f} v6'
        out = [f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.5"/>']
        y = top + L
        for b in range(n):
            out.append(f'<path d="M{x-6} {y} q6 -8 12 0" fill="none" stroke="{INK}" stroke-width="1.3"/>' if b == 0 else '')
            out.append(f'<path d="M{x-16} {y+2+b*26} h32 l3 22 h-38 z" fill="#f3ede4" stroke="{INK}" stroke-width="1.5"/>')
            if b: out.append(f'<line x1="{x}" y1="{y+2+b*26-4}" x2="{x}" y2="{y+2+b*26}" stroke="{INK}" stroke-width="1.3"/>')
        return ''.join(out)
    g.append(veer(cx - 70, 44, 1))
    g.append(f'<path d="M{cx-44} {top} v44" stroke="{LINE}" stroke-width="1.2"/>')
    g.append(_lbl(cx - 40, top + 26, '4 cm', 'start'))
    g.append(veer(cx + 70, 58, 2))
    g.append(f'<text x="{cx+100}" y="{top+40}" font-size="22" font-weight="700" fill="{DIM}">?</text>')
    return ''.join(g)


def scene_deur(cx, cy):
    g = [f'<line x1="{cx-150}" y1="{cy+60}" x2="{cx+150}" y2="{cy+60}" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="{cx-55}" y="{cy-64}" width="110" height="124" fill="#f3ede4" stroke="{INK}" stroke-width="1.8"/>',
         f'<rect x="{cx-44}" y="{cy-52}" width="88" height="44" fill="none" stroke="{INK}" stroke-width="1"/>',
         f'<rect x="{cx-44}" y="{cy}" width="88" height="48" fill="none" stroke="{INK}" stroke-width="1"/>',
         f'<rect x="{cx-58}" y="{cy-50}" width="6" height="14" fill="{INK}"/><rect x="{cx-58}" y="{cy+34}" width="6" height="14" fill="{INK}"/>',
         f'<circle cx="{cx+42}" cy="{cy-4}" r="3.5" fill="{INK}"/><rect x="{cx+30}" y="{cy-6}" width="14" height="4" rx="2" fill="{INK}"/>',
         _lbl(cx - 66, cy - 40, 'scharnieren', 'end'), _lbl(cx + 66, cy, 'klink', 'start')]
    return ''.join(g)


def scene_bakker(cx, cy):
    y = cy + 30
    g = [f'<line x1="{cx-190}" y1="{y}" x2="{cx+190}" y2="{y}" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx-180} {y} v-34 h40 v34 M{cx-186} {y-32} l26 -22 l26 22" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="{cx-166}" y="{y-18}" width="12" height="18" fill="none" stroke="{INK}" stroke-width="1.2"/>',
         _lbl(cx - 160, y + 18, 'thuis'),
         f'<rect x="{cx+138}" y="{y-38}" width="48" height="38" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx+134} {y-38} h56 l-6 -10 h-44 z" fill="#f3ede4" stroke="{INK}" stroke-width="1.4"/>',
         _lbl(cx + 162, y + 18, 'bakker'),
         f'<path d="M{cx-130} {y-52} H{cx+124}" stroke="{DIM}" stroke-width="1.5" stroke-dasharray="5 4" fill="none"/>',
         f'<path d="M{cx+118} {y-57} l8 5 l-8 5" fill="none" stroke="{DIM}" stroke-width="1.5"/>',
         f'<path d="M{cx+124} {y-66} H{cx-130}" stroke="{DIM}" stroke-width="1.5" stroke-dasharray="5 4" fill="none"/>',
         f'<path d="M{cx-124} {y-71} l-8 5 l8 5" fill="none" stroke="{DIM}" stroke-width="1.5"/>',
         _lbl(cx, y - 74, 'heen en terug'), _lbl(cx, y + 18, '300 m')]
    return ''.join(g)


def scene_meter(cx, cy):
    import math
    ox, oy, r = cx, cy + 34, 66
    g = [f'<path d="M{ox-r} {oy} A{r} {r} 0 0 1 {ox+r} {oy}" fill="#fff" stroke="{INK}" stroke-width="1.8"/>']
    for v in range(0, 161, 20):
        a = math.pi * (1 - v / 160)
        x1, y1 = ox + r * math.cos(a), oy - r * math.sin(a)
        x2, y2 = ox + (r - 9) * math.cos(a), oy - (r - 9) * math.sin(a)
        g.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="1.3"/>')
        if v % 40 == 0:
            g.append(f'<text x="{ox + (r-20)*math.cos(a):.1f}" y="{oy - (r-20)*math.sin(a) + 4:.1f}" text-anchor="middle" font-size="10" fill="{DIM}">{v}</text>')
    a = math.pi * (1 - 100 / 160)
    g.append(f'<line x1="{ox}" y1="{oy}" x2="{ox + (r-14)*math.cos(a):.1f}" y2="{oy - (r-14)*math.sin(a):.1f}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    g.append(f'<circle cx="{ox}" cy="{oy}" r="4" fill="{INK}"/>')
    g.append(_lbl(ox, oy + 16, 'km/h'))
    g.append(_lbl(cx - 110, cy - 4, 'Brussel → Gent', 'end'))
    g.append(_lbl(cx - 110, cy + 14, '55 km in 1 uur', 'end'))
    return ''.join(g)


def scene_sneeuw(cx, cy):
    y = cy + 10
    g = [f'<rect x="{cx-190}" y="{y}" width="380" height="50" fill="#f1f5f9" stroke="{INK}" stroke-width="1.4"/>',
         # gewone schoen: weggezakt
         f'<path d="M{cx-120} {y+26} h46 q10 0 10 -10 v-22 h-22 v10 h-34 z" fill="#f3ede4" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx-128} {y} q8 -4 16 0 M{cx-72} {y} q8 -4 16 0" fill="none" stroke="{INK}" stroke-width="1.2"/>',
         _lbl(cx - 98, y + 44, 'gewone schoen'),
         # sneeuwschoen: brede plaat op de sneeuw
         f'<rect x="{cx+40}" y="{y-6}" width="120" height="6" rx="3" fill="#94a3b8" stroke="{INK}" stroke-width="1.4"/>',
         f'<path d="M{cx+76} {y-6} h46 q10 0 10 -10 v-22 h-22 v10 h-34 z" fill="#f3ede4" stroke="{INK}" stroke-width="1.6"/>',
         _lbl(cx + 100, y + 44, 'sneeuwschoen')]
    return ''.join(g)


def scene_rietje_drank(cx, cy):
    top, bot, lv = cy - 50, cy + 56, cy - 8
    g = [f'<path d="M{cx-40} {lv} L{cx-32} {bot} H{cx+32} L{cx+40} {lv} Z" fill="#fde68a"/>',
         f'<rect x="{cx+2}" y="{cy-84}" width="12" height="{bot-6-(cy-84)}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>',
         f'<rect x="{cx+3.5}" y="{cy-40}" width="9" height="{bot-7-(cy-40)}" fill="#fde68a"/>',
         f'<path d="M{cx-48} {top} L{cx-36} {bot} H{cx+36} L{cx+48} {top}" fill="none" stroke="{INK}" stroke-width="1.8"/>',
         _lbl(cx + 60, lv + 4, 'limonade', 'start')]
    return ''.join(g)


def scene_stuwdam(cx, cy):
    b = cy + 58
    g = [f'<path d="M{cx-190} {cy-40} H{cx-10} L{cx-10} {b} H{cx-190} Z" fill="#dcebf5"/>',
         f'<line x1="{cx-190}" y1="{cy-40}" x2="{cx-12}" y2="{cy-40}" stroke="#7aa3c2" stroke-width="1.4"/>',
         f'<path d="M{cx-12} {cy-58} L{cx+8} {cy-58} L{cx+60} {b} L{cx-12} {b} Z" fill="#cbd5e1" stroke="{INK}" stroke-width="1.8"/>',
         f'<line x1="{cx-200}" y1="{b}" x2="{cx+190}" y2="{b}" stroke="{INK}" stroke-width="1.6"/>',
         _lbl(cx - 100, cy + 10, 'meer'), _lbl(cx + 34, cy - 64, 'stuwdam')]
    return ''.join(g)


def scene_schip_spijker(cx, cy):
    w = cy - 6
    g = [f'<rect x="{cx-190}" y="{w}" width="380" height="64" fill="#dcebf5"/>',
         f'<line x1="{cx-190}" y1="{w}" x2="{cx+190}" y2="{w}" stroke="#7aa3c2" stroke-width="1.4"/>',
         f'<path d="M{cx-150} {w-24} H{cx-10} L{cx-28} {w+18} H{cx-134} Z" fill="#94a3b8" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="{cx-110}" y="{w-44}" width="50" height="20" fill="#e2e8f0" stroke="{INK}" stroke-width="1.4"/>',
         _lbl(cx - 80, w - 52, 'schip van ijzer'),
         f'<path d="M{cx+92} {w+52} l40 -6 M{cx+92} {w+48} v8" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>',
         _lbl(cx + 112, w - 10, 'spijker')]
    return ''.join(g)


def scene_gsm_leeg(cx, cy):
    g = [f'<rect x="{cx-40}" y="{cy-62}" width="80" height="124" rx="12" fill="#fff" stroke="{INK}" stroke-width="1.8"/>',
         f'<rect x="{cx-32}" y="{cy-50}" width="64" height="98" rx="3" fill="#1D2A36"/>',
         f'<rect x="{cx-16}" y="{cy-12}" width="30" height="16" rx="2" fill="none" stroke="#fff" stroke-width="1.6"/>',
         f'<rect x="{cx+14}" y="{cy-7}" width="3" height="6" fill="#fff"/>',
         f'<rect x="{cx-14}" y="{cy-10}" width="4" height="12" fill="#dc2626"/>',
         _lbl(cx + 60, cy, 'batterij leeg', 'start')]
    return ''.join(g)


def scene_tas_omhoog(cx, cy):
    g = [f'<path d="M{cx-34} {cy-30} h68 l6 52 h-80 z" fill="#f3ede4" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx-14} {cy-30} q14 -22 28 0" fill="none" stroke="{INK}" stroke-width="2"/>',
         f'<line x1="{cx-60}" y1="{cy+40}" x2="{cx+60}" y2="{cy+40}" stroke="{LINE}" stroke-dasharray="4 3"/>',
         f'<circle cx="{cx+120}" cy="{cy-4}" r="22" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx+120} {cy-4} v-14 M{cx+120} {cy-4} h10" stroke="{INK}" stroke-width="1.6"/>',
         _lbl(cx + 120, cy + 34, '10 minuten'), _lbl(cx, cy + 56, 'de tas hangt stil')]
    return ''.join(g)


def scene_bal_botst(cx, cy):
    y = cy + 50
    g = [f'<line x1="{cx-190}" y1="{y}" x2="{cx+190}" y2="{y}" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx-150} {cy-60} V{y-8} Q{cx-110} {cy-40} {cx-70} {y-8} Q{cx-38} {cy-6} {cx-6} {y-8} Q{cx+18} {cy+18} {cx+42} {y-8}" fill="none" stroke="{LINE}" stroke-width="1.4" stroke-dasharray="4 3"/>',
         f'<circle cx="{cx-150}" cy="{cy-60}" r="9" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<circle cx="{cx+42}" cy="{y-8}" r="9" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<line x1="{cx-170}" y1="{cy-60}" x2="{cx+60}" y2="{cy-60}" stroke="{LINE}" stroke-width="1"/>',
         _lbl(cx + 66, cy - 56, 'loslaten', 'start')]
    return ''.join(g)


def scene_banken(cx, cy):
    def bank(x, kl, naam):
        return (f'<rect x="{x-60}" y="{cy-10}" width="120" height="12" fill="{kl}" stroke="{INK}" stroke-width="1.6"/>'
                f'<rect x="{x-52}" y="{cy+2}" width="8" height="44" fill="{kl}" stroke="{INK}" stroke-width="1.2"/>'
                f'<rect x="{x+44}" y="{cy+2}" width="8" height="44" fill="{kl}" stroke="{INK}" stroke-width="1.2"/>' + _lbl(x, cy + 62, naam))
    return (f'<line x1="{cx-190}" y1="{cy+46}" x2="{cx+190}" y2="{cy+46}" stroke="{INK}" stroke-width="1.6"/>' + bank(cx - 95, '#cbd5e1', 'metalen bank') + bank(cx + 95, '#d6b98c', 'houten bank')
            + f'<path d="M{cx-8} {cy-62} a16 16 0 1 0 16 22 a12 12 0 1 1 -16 -22 z" fill="#e2e8f0" stroke="{INK}" stroke-width="1.2"/>')


def scene_pot_vuur(cx, cy):
    g = [f'<path d="M{cx-60} {cy-30} h120 v50 q0 10 -10 10 h-100 q-10 0 -10 -10 z" fill="#cbd5e1" stroke="{INK}" stroke-width="1.8"/>',
         f'<rect x="{cx-56}" y="{cy-22}" width="112" height="10" fill="#dcebf5"/>',
         f'<line x1="{cx-74}" y1="{cy-30}" x2="{cx+74}" y2="{cy-30}" stroke="{INK}" stroke-width="2"/>']
    for k in range(5):
        g.append(f'<circle cx="{cx-40+k*20}" cy="{cy-40-(k%2)*8}" r="4" fill="none" stroke="#7aa3c2" stroke-width="1.4"/>')
    for k in range(5):
        x = cx - 40 + k * 20
        g.append(f'<path d="M{x} {cy+48} q-8 -12 0 -22 q8 10 0 22 z" fill="#f59e0b" stroke="#b45309" stroke-width="1"/>')
    g.append(_lbl(cx + 90, cy + 44, 'vuur hoger', 'start'))
    return ''.join(g)


def scene_ballon_diepvries(cx, cy):
    g = [f'<ellipse cx="{cx-100}" cy="{cy-8}" rx="34" ry="42" fill="#fecaca" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx-104} {cy+34} l4 6 l4 -6 z M{cx-100} {cy+40} q-6 14 2 26" fill="none" stroke="{INK}" stroke-width="1.4"/>',
         f'<path d="M{cx-50} {cy} h40" stroke="{LINE}" stroke-width="2"/><path d="M{cx-14} {cy-6} l6 6 l-6 6" fill="none" stroke="{LINE}" stroke-width="2"/>',
         f'<rect x="{cx+20}" y="{cy-60}" width="130" height="118" rx="6" fill="#eef3f7" stroke="{INK}" stroke-width="1.8"/>',
         f'<line x1="{cx+20}" y1="{cy-24}" x2="{cx+150}" y2="{cy-24}" stroke="{INK}" stroke-width="1.4"/>',
         f'<text x="{cx+85}" y="{cy+20}" text-anchor="middle" font-size="26" font-weight="700" fill="{DIM}">?</text>',
         _lbl(cx + 85, cy - 34, 'diepvries'), _lbl(cx - 30, cy - 10, '1 uur')]
    return ''.join(g)


def scene_ballon_muur(cx, cy):
    g = [f'<rect x="{cx+40}" y="{cy-64}" width="22" height="124" fill="#e5e7eb" stroke="{INK}" stroke-width="1.4"/>',
         _lbl(cx + 51, cy + 76, 'muur'),
         f'<ellipse cx="{cx+4}" cy="{cy-10}" rx="34" ry="42" fill="#fecaca" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx} {cy+32} l4 6 l4 -6 z M{cx+4} {cy+38} q-6 12 2 24" fill="none" stroke="{INK}" stroke-width="1.4"/>',
         f'<path d="M{cx-150} {cy-30} h70 l10 60 h-90 z" fill="#c7d2fe" stroke="{INK}" stroke-width="1.6"/>',
         _lbl(cx - 115, cy + 48, 'trui')]
    return ''.join(g)


def scene_lamp_schakelaar(cx, cy):
    g = [f'<path d="M{cx-150} {cy+20} V{cy-40} H{cx+140} V{cy-14}" fill="none" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="{cx-162}" y="{cy+20}" width="24" height="34" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="{cx-155}" y="{cy+26}" width="10" height="12" rx="2" fill="{INK}"/>', _lbl(cx - 124, cy + 40, 'schakelaar', 'start'),
         f'<circle cx="{cx+140}" cy="{cy+4}" r="16" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx+130} {cy+18} h20 v10 h-20 z" fill="#94a3b8" stroke="{INK}" stroke-width="1.2"/>', _lbl(cx + 140, cy + 46, 'lamp'),
         f'<path d="M{cx-130} {cy-50} H{cx+120}" stroke="{LINE}" stroke-width="1"/>', _lbl(cx, cy - 56, '10 m draad')]
    return ''.join(g)


def scene_vogel_draad(cx, cy):
    y = cy - 4
    g = [f'<path d="M{cx-190} {y-10} Q{cx} {y+14} {cx+190} {y-10}" fill="none" stroke="{INK}" stroke-width="2.4"/>',
         f'<ellipse cx="{cx-40}" cy="{y-14}" rx="16" ry="11" fill="#94a3b8" stroke="{INK}" stroke-width="1.4"/>',
         f'<circle cx="{cx-27}" cy="{y-26}" r="7" fill="#94a3b8" stroke="{INK}" stroke-width="1.4"/>',
         f'<path d="M{cx-21} {y-27} l7 2 l-7 2 z" fill="#f59e0b"/>',
         f'<path d="M{cx-44} {y-4} v6 M{cx-36} {y-4} v6" stroke="{INK}" stroke-width="1.4"/>',
         _lbl(cx - 40, y + 30, 'vogel op de kabel'), _lbl(cx + 120, y - 20, 'hoogspanning')]
    return ''.join(g)


def scene_slinger(cx, cy):
    g = [f'<path d="M{cx-180} {cy-30} Q{cx-90} {cy-4} {cx} {cy-30} Q{cx+90} {cy-4} {cx+180} {cy-30}" fill="none" stroke="{INK}" stroke-width="1.6"/>']
    for k in range(9):
        x0 = cx - 180 if k <= 4 else cx
        t = (k if k <= 4 else k - 4) / 4
        x = x0 + 180 * t
        y = (1 - t) ** 2 * (cy - 30) + 2 * t * (1 - t) * (cy - 4) + t * t * (cy - 30)
        kl = '#e5e7eb' if k == 3 else '#fde68a'
        g.append(f'<path d="M{x-5} {y} h10 l-2 12 h-6 z" fill="{kl}" stroke="{INK}" stroke-width="1.1"/>')
        if k == 3:
            g.append(f'<path d="M{x-7} {y+16} l14 12 M{x+7} {y+16} l-14 12" stroke="#dc2626" stroke-width="1.6"/>')
    g.append(_lbl(cx, cy + 30, 'oude kerstslinger: één lampje stuk'))
    return ''.join(g)


def scene_autodeur(cx, cy):
    g = [f'<path d="M{cx-170} {cy+40} V{cy-20} q0 -30 40 -40 h120 q30 4 50 40 h60 q30 0 30 30 v10 z" fill="#cbd5e1" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx-120} {cy-52} h90 v32 h-110 z" fill="#e0f2fe" stroke="{INK}" stroke-width="1.4"/>',
         f'<line x1="{cx-20}" y1="{cy-55}" x2="{cx-20}" y2="{cy+40}" stroke="{INK}" stroke-width="1.4"/>',
         f'<rect x="{cx-50}" y="{cy-6}" width="22" height="6" rx="3" fill="{INK}"/>',
         f'<circle cx="{cx-120}" cy="{cy+42}" r="18" fill="#475569" stroke="{INK}" stroke-width="1.6"/>',
         f'<circle cx="{cx+90}" cy="{cy+42}" r="18" fill="#475569" stroke="{INK}" stroke-width="1.6"/>',
         # hand nadert de deur
         f'<path d="M{cx+100} {cy-30} h-70 q-12 0 -12 8 q0 8 12 8 h70" fill="#e8c4a0" stroke="{INK}" stroke-width="1.4"/>',
         f'<path d="M{cx+24} {cy-26} l-6 -6 l4 6 l-8 2 l8 2 l-4 6 l6 -6" fill="none" stroke="#f59e0b" stroke-width="1.8"/>']
    return ''.join(g)


def scene_twee_ballonnen(cx, cy):
    t = cy - 66
    g = [f'<line x1="{cx-90}" y1="{t}" x2="{cx+90}" y2="{t}" stroke="{INK}" stroke-width="2.4"/>']
    for x, lbl, q in ((cx - 40, 'A', '− − −'), (cx + 40, 'B', '−')):
        g.append(f'<line x1="{x}" y1="{t}" x2="{x}" y2="{cy+2}" stroke="{INK}" stroke-width="1.2"/>')
        g.append(f'<ellipse cx="{x}" cy="{cy+28}" rx="22" ry="27" fill="#fecaca" stroke="{INK}" stroke-width="1.6"/>')
        g.append(f'<text x="{x}" y="{cy+26}" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">{lbl}</text>')
        g.append(f'<text x="{x}" y="{cy+42}" text-anchor="middle" font-size="11" fill="{DIM}">{q}</text>')
    g.append(f'<text x="{cx}" y="{cy+34}" text-anchor="middle" font-size="22" font-weight="700" fill="{DIM}">?</text>')
    return ''.join(g)


def scene_auto_bliksem(cx, cy):
    y = cy + 50
    g = [f'<line x1="{cx-190}" y1="{y}" x2="{cx+190}" y2="{y}" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx-80} {y-16} v-24 q0 -10 16 -14 l20 -20 h70 l24 20 h22 q14 2 14 18 v20 z" fill="#cbd5e1" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx-38} {y-56} l16 -16 h28 v16 z M{cx+12} {y-56} v-16 h26 l16 16 z" fill="#e0f2fe" stroke="{INK}" stroke-width="1.2"/>',
         f'<circle cx="{cx-46}" cy="{y-14}" r="14" fill="#475569" stroke="{INK}" stroke-width="1.4"/>',
         f'<circle cx="{cx+64}" cy="{y-14}" r="14" fill="#475569" stroke="{INK}" stroke-width="1.4"/>',
         f'<path d="M{cx+30} {cy-90} l-16 26 h14 l-14 24" fill="none" stroke="#f59e0b" stroke-width="3" stroke-linejoin="round"/>']
    return ''.join(g)


def scene_vdg(cx, cy):
    import math
    g = [f'<rect x="{cx-58}" y="{cy-24}" width="16" height="64" fill="#e5e7eb" stroke="{INK}" stroke-width="1.4"/>',
         f'<rect x="{cx-80}" y="{cy+38}" width="60" height="10" fill="#94a3b8" stroke="{INK}" stroke-width="1.4"/>',
         f'<circle cx="{cx-50}" cy="{cy-44}" r="30" fill="#e2e8f0" stroke="{INK}" stroke-width="1.8"/>',
         _lbl(cx - 50, cy - 40, '100 000 V', size=11),
         f'<circle cx="{cx+50}" cy="{cy-26}" r="18" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
    for k in range(7):
        r = math.radians(-150 + k * 20)
        g.append(f'<line x1="{cx+50+18*math.cos(r):.1f}" y1="{cy-26+18*math.sin(r):.1f}" x2="{cx+50+32*math.cos(r):.1f}" y2="{cy-26+32*math.sin(r):.1f}" stroke="{INK}" stroke-width="1.4"/>')
    g += [f'<rect x="{cx+26}" y="{cy+22}" width="48" height="8" fill="#93c5fd" stroke="{INK}" stroke-width="1.2"/>',
          f'<path d="M{cx+32} {cy+30} v16 M{cx+68} {cy+30} v16" stroke="{INK}" stroke-width="1.6"/>',
          _lbl(cx + 84, cy + 32, 'plastic krukje', 'start', size=11)]
    return ''.join(g)


def scene_stekkerdoos(cx, cy):
    g = [f'<rect x="{cx-110}" y="{cy+6}" width="220" height="38" rx="8" fill="#fff" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx+110} {cy+25} q50 0 60 -40" fill="none" stroke="{INK}" stroke-width="2"/>']
    for k, nm in enumerate(['waterkoker', 'föhn', 'strijkijzer']):
        x = cx - 70 + k * 70
        g.append(f'<rect x="{x-12}" y="{cy-6}" width="24" height="18" rx="3" fill="#94a3b8" stroke="{INK}" stroke-width="1.2"/>')
        g.append(f'<path d="M{x} {cy-6} q0 -24 -10 -40" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        g.append(_lbl(x - 10, cy - 52, nm, size=11))
    g.append(_lbl(cx, cy + 62, 'zekering springt'))
    return ''.join(g)


def scene_kompas_draad(cx, cy):
    g = [f'<line x1="{cx-180}" y1="{cy-40}" x2="{cx+180}" y2="{cy-40}" stroke="#b45309" stroke-width="3"/>',
         _lbl(cx + 130, cy - 50, 'koperdraad'),
         f'<circle cx="{cx}" cy="{cy+20}" r="34" fill="#fff" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx-18} {cy+38} L{cx} {cy+20} L{cx+4} {cy+24} Z" fill="{INK}"/>',
         f'<path d="M{cx+18} {cy+2} L{cx} {cy+20} L{cx-4} {cy+16} Z" fill="#dc2626"/>',
         f'<circle cx="{cx}" cy="{cy+20}" r="3" fill="{INK}"/>',
         _lbl(cx + 70, cy + 24, 'kompas', 'start')]
    return ''.join(g)


def scene_luidspreker(cx, cy):
    g = [f'<path d="M{cx-20} {cy-30} L{cx+70} {cy-80} V{cy+80} L{cx-20} {cy+30} Z" fill="#e5e7eb" stroke="{INK}" stroke-width="1.8"/>',
         f'<rect x="{cx-90}" y="{cy-34}" width="54" height="68" fill="#94a3b8" stroke="{INK}" stroke-width="1.6"/>',
         _lbl(cx - 63, cy + 4, 'magneet', size=11),
         f'<rect x="{cx-36}" y="{cy-22}" width="16" height="44" fill="#fde68a" stroke="{INK}" stroke-width="1.4"/>',
         _lbl(cx - 28, cy + 50, 'spoeltje', size=11),
         _lbl(cx + 40, cy - 88, 'vlies', size=11)]
    return ''.join(g)


def scene_dynamo(cx, cy):
    g = [f'<circle cx="{cx-60}" cy="{cy+10}" r="64" fill="none" stroke="{INK}" stroke-width="6"/>',
         f'<circle cx="{cx-60}" cy="{cy+10}" r="4" fill="{INK}"/>',
         f'<rect x="{cx+6}" y="{cy-48}" width="26" height="46" rx="8" fill="#94a3b8" stroke="{INK}" stroke-width="1.6"/>',
         f'<circle cx="{cx+19}" cy="{cy}" r="6" fill="#475569" stroke="{INK}"/>',
         _lbl(cx + 19, cy - 56, 'dynamo'),
         f'<path d="M{cx+32} {cy-30} q40 -10 70 0" fill="none" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx+102} {cy-38} h22 l8 8 l-8 8 h-22 z" fill="#fde68a" stroke="{INK}" stroke-width="1.4"/>',
         _lbl(cx + 116, cy - 6, 'lamp')]
    return ''.join(g)


def scene_vuurwerk(cx, cy):
    import math
    g = []
    for x0, y0, kl, nm in ((cx - 70, cy - 20, '#0d9488', 'koper'), (cx + 70, cy - 20, '#dc2626', 'strontium')):
        for k in range(12):
            r = math.radians(k * 30)
            g.append(f'<line x1="{x0+10*math.cos(r):.1f}" y1="{y0+10*math.sin(r):.1f}" x2="{x0+40*math.cos(r):.1f}" y2="{y0+40*math.sin(r):.1f}" stroke="{kl}" stroke-width="2" stroke-linecap="round"/>')
        g.append(f'<path d="M{x0} {y0+44} q-6 30 4 56" fill="none" stroke="{LINE}" stroke-dasharray="3 3"/>')
        g.append(_lbl(x0, y0 + 70, nm))
    return ''.join(g)


def scene_verval_doos(cx, cy):
    import random
    rnd = random.Random(7)
    pts = [(rnd.uniform(-22, 22), rnd.uniform(-20, 30)) for _ in range(16)]
    g = []
    for k, (x0, lbl) in enumerate(((cx - 120, 'start'), (cx, 'na 8 dagen'), (cx + 120, 'na 16 dagen'))):
        g.append(f'<path d="M{x0-30} {cy-40} h60 v76 q0 10 -10 10 h-40 q-10 0 -10 -10 z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
        g.append(f'<rect x="{x0-14}" y="{cy-54}" width="28" height="14" fill="#e5e7eb" stroke="{INK}" stroke-width="1.2"/>')
        if k < 2:
            for (dx, dy) in pts[: 16 if k == 0 else 8]:
                g.append(f'<circle cx="{x0+dx:.1f}" cy="{cy+dy:.1f}" r="4" fill="#f59e0b" stroke="{INK}" stroke-width="0.8"/>')
        else:
            g.append(f'<text x="{x0}" y="{cy+12}" text-anchor="middle" font-size="26" font-weight="700" fill="{DIM}">?</text>')
        g.append(_lbl(x0, cy + 64, lbl))
    for x0 in (cx - 75, cx + 45):
        g.append(f'<path d="M{x0} {cy} h28" stroke="{LINE}" stroke-width="2"/><path d="M{x0+24} {cy-5} l5 5 l-5 5" fill="none" stroke="{LINE}" stroke-width="2"/>')
    return ''.join(g)


def scene_appel(cx, cy):
    g = [f'<path d="M{cx} {cy-26} c-30 -16 -58 6 -50 40 c6 26 28 40 50 30 c22 10 44 -4 50 -30 c8 -34 -20 -56 -50 -40 z" fill="#fca5a5" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx} {cy-26} q2 -16 10 -22" fill="none" stroke="#78350f" stroke-width="2.4"/>',
         f'<path d="M{cx+6} {cy-40} q16 -12 26 0 q-12 8 -26 0 z" fill="#86efac" stroke="{INK}" stroke-width="1"/>']
    for k in range(4):
        y = cy - 30 + k * 20
        g.append(f'<path d="M{cx-180} {y} q10 -6 20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="{LINE}" stroke-width="1.4"/>')
        g.append(f'<path d="M{cx-80} {y-4} l8 4 l-8 4" fill="none" stroke="{LINE}" stroke-width="1.4"/>')
    g.append(_lbl(cx - 140, cy + 64, 'straling'))
    return ''.join(g)


def _warmte(x, y, kl='#dc2626'):
    """Warmte: drie kleine horizontale golflijntjes."""
    return ''.join(f'<path d="M{x-12} {y+k*7} q3 -3 6 0 t6 0 t6 0 t6 0" fill="none" stroke="{kl}" stroke-width="1.6"/>' for k in range(3))


def _pot(x, y):
    return f'<path d="M{x-26} {y} h52 l-7 40 h-38 z" fill="#d6a77a" stroke="{INK}" stroke-width="1.6"/>'


def scene_plant_slap(cx, cy):
    y = cy + 20
    g = [_pot(cx - 90, y), _pot(cx + 90, y)]
    # slap
    g.append(f'<path d="M{cx-90} {y} q2 -40 -4 -56" fill="none" stroke="#3E8E41" stroke-width="3"/>')
    for d in (-1, 1):
        g.append(f'<path d="M{cx-92} {y-40} q{d*22} 0 {d*30} 30 q{-d*14} -4 {-d*30} -30 z" fill="#86c98a" stroke="{INK}" stroke-width="1.2"/>')
    # recht
    g.append(f'<path d="M{cx+90} {y} v-62" fill="none" stroke="#3E8E41" stroke-width="3"/>')
    for d in (-1, 1):
        g.append(f'<path d="M{cx+90} {y-46} q{d*24} -18 {d*36} -10 q{-d*10} 16 {-d*36} 10 z" fill="#86c98a" stroke="{INK}" stroke-width="1.2"/>')
    g.append(f'<path d="M{cx-40} {y-20} h70" stroke="{LINE}" stroke-width="2"/><path d="M{cx+25} {y-25} l6 5 l-6 5" fill="none" stroke="{LINE}" stroke-width="2"/>')
    g.append(_lbl(cx - 5, y - 30, 'water geven', size=11))
    return ''.join(g)


def scene_thermometer(cx, cy):
    g = [f'<rect x="{cx-9}" y="{cy-70}" width="18" height="110" rx="9" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<circle cx="{cx}" cy="{cy+48}" r="15" fill="#dc2626" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="{cx-4}" y="{cy-20}" width="8" height="62" fill="#dc2626"/>',
         _lbl(cx + 16, cy - 16, '37 °C', 'start')]
    # zon
    g.append(f'<circle cx="{cx-120}" cy="{cy-10}" r="18" fill="#fde68a" stroke="{INK}" stroke-width="1.4"/>')
    import math
    for k in range(8):
        r = math.radians(k * 45)
        g.append(f'<line x1="{cx-120+24*math.cos(r):.1f}" y1="{cy-10+24*math.sin(r):.1f}" x2="{cx-120+32*math.cos(r):.1f}" y2="{cy-10+32*math.sin(r):.1f}" stroke="#d97706" stroke-width="2"/>')
    g.append(_lbl(cx - 120, cy + 38, '35 °C'))
    # sneeuwvlok
    for k in range(3):
        r = math.radians(k * 60)
        g.append(f'<line x1="{cx+120-22*math.cos(r):.1f}" y1="{cy-10-22*math.sin(r):.1f}" x2="{cx+120+22*math.cos(r):.1f}" y2="{cy-10+22*math.sin(r):.1f}" stroke="#2F6FB0" stroke-width="2.4"/>')
    g.append(_lbl(cx + 120, cy + 38, '−5 °C'))
    return ''.join(g)


def scene_bad(cx, cy):
    g = [f'<path d="M{cx-120} {cy-6} h240 v30 q0 34 -40 34 h-160 q-40 0 -40 -34 z" fill="#fff" stroke="{INK}" stroke-width="1.8"/>',
         f'<rect x="{cx-116}" y="{cy-2}" width="232" height="22" fill="#dbeafe"/>',
         f'<path d="M{cx-96} {cy+58} v10 M{cx+96} {cy+58} v10" stroke="{INK}" stroke-width="3"/>',
         _warmte(cx - 40, cy - 34), _warmte(cx + 30, cy - 40)]
    return ''.join(g)


def scene_pupil(cx, cy):
    g = [f'<path d="M{cx-110} {cy} q110 -80 220 0 q-110 80 -220 0 z" fill="#fff" stroke="{INK}" stroke-width="1.8"/>',
         f'<circle cx="{cx}" cy="{cy}" r="36" fill="#8b5e3c" stroke="{INK}" stroke-width="1.4"/>',
         f'<circle cx="{cx}" cy="{cy}" r="14" fill="#111"/>',
         f'<text x="{cx+22}" y="{cy+5}" font-size="16" font-weight="700" fill="{DIM}">?</text>']
    return ''.join(g)


def scene_nacht(cx, cy):
    g = [f'<rect x="{cx-150}" y="{cy-48}" width="300" height="100" rx="6" fill="#334155"/>',
         f'<circle cx="{cx+110}" cy="{cy-24}" r="14" fill="#e5e7eb"/>',
         f'<rect x="{cx-130}" y="{cy}" width="60" height="52" fill="#94a3b8"/><path d="M{cx-138} {cy} l38 -28 l38 28 z" fill="#64748b"/>',
         f'<rect x="{cx-108}" y="{cy+14}" width="16" height="16" fill="#cbd5e1"/>',
         f'<circle cx="{cx+20}" cy="{cy+6}" r="24" fill="#6b7280"/><rect x="{cx+16}" y="{cy+26}" width="8" height="26" fill="#4b5563"/>',
         f'<circle cx="{cx+80}" cy="{cy+38}" r="9" fill="#9ca3af"/><circle cx="{cx+100}" cy="{cy+42}" r="7" fill="#9ca3af"/>']
    return ''.join(g)


def scene_plant_raam(cx, cy):
    g = [f'<rect x="{cx+70}" y="{cy-50}" width="90" height="100" fill="#e0f2fe" stroke="{INK}" stroke-width="2"/>',
         f'<line x1="{cx+115}" y1="{cy-50}" x2="{cx+115}" y2="{cy+50}" stroke="{INK}" stroke-width="1.6"/>',
         f'<line x1="{cx+70}" y1="{cy}" x2="{cx+160}" y2="{cy}" stroke="{INK}" stroke-width="1.6"/>',
         f'<line x1="{cx-160}" y1="{cy+50}" x2="{cx+175}" y2="{cy+50}" stroke="{INK}" stroke-width="2.4"/>',
         _pot(cx - 30, cy + 10),
         f'<path d="M{cx-30} {cy+10} q0 -50 50 -74" fill="none" stroke="#3E8E41" stroke-width="3"/>',
         f'<path d="M{cx} {cy-38} q20 -20 36 -8 q-14 16 -36 8 z" fill="#86c98a" stroke="{INK}" stroke-width="1.2"/>',
         f'<path d="M{cx-22} {cy-18} q20 -14 34 -2 q-16 12 -34 2 z" fill="#86c98a" stroke="{INK}" stroke-width="1.2"/>',
         ]
    return ''.join(g)


def scene_bal_oog(cx, cy):
    g = [f'<path d="M{cx+20} {cy-24} q50 -40 100 0 q-50 40 -100 0 z" fill="#fff" stroke="{INK}" stroke-width="1.8"/>',
         f'<circle cx="{cx+70}" cy="{cy-24}" r="16" fill="#8b5e3c"/><circle cx="{cx+70}" cy="{cy-24}" r="6" fill="#111"/>',
         f'<circle cx="{cx-120}" cy="{cy+10}" r="24" fill="#fff" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx-136} {cy-6} q16 16 0 34 M{cx-104} {cy-6} q-16 16 0 34" fill="none" stroke="{INK}" stroke-width="1.2"/>']
    for k in range(3):
        g.append(f'<line x1="{cx-170-k*10}" y1="{cy+k*6}" x2="{cx-150-k*10}" y2="{cy+k*6}" stroke="{LINE}" stroke-width="1.6"/>')
    g.append(f'<path d="M{cx-90} {cy+2} L{cx+4} {cy-18}" stroke="{LINE}" stroke-width="2" stroke-dasharray="5 4"/>')
    return ''.join(g)


def scene_arm(cx, cy):
    # gebogen arm (zijaanzicht): huid, beenderen, biceps samengetrokken (dik, rood), triceps ontspannen (licht), pezen; vuist met duimnagel
    X = lambda dx: cx + dx
    Y = lambda dy: cy + dy
    huid = (f'M{X(-150)},{Y(24)} C{X(-150)},{Y(0)} {X(-140)},{Y(-14)} {X(-120)},{Y(-18)} C{X(-80)},{Y(-40)} {X(-20)},{Y(-44)} {X(20)},{Y(-14)} '
            f'C{X(36)},{Y(-2)} {X(48)},{Y(-8)} {X(58)},{Y(-30)} L{X(76)},{Y(-66)} L{X(110)},{Y(-58)} L{X(100)},{Y(-10)} '
            f'C{X(96)},{Y(20)} {X(100)},{Y(44)} {X(86)},{Y(62)} C{X(70)},{Y(78)} {X(40)},{Y(74)} {X(10)},{Y(70)} '
            f'C{X(-40)},{Y(70)} {X(-100)},{Y(64)} {X(-128)},{Y(56)} C{X(-146)},{Y(50)} {X(-150)},{Y(40)} {X(-150)},{Y(24)} Z')
    g = [f'<path d="{huid}" fill="#e8c4a0" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>',
         # beenderen
         f'<path d="M{X(-130)},{Y(26)} L{X(60)},{Y(36)}" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".85"/>',
         f'<path d="M{X(70)},{Y(36)} L{X(90)},{Y(-54)}" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".85"/>',
         # triceps (ontspannen, dun) met pees naar de elleboog
         f'<path d="M{X(-120)},{Y(42)} C{X(-60)},{Y(64)} {X(20)},{Y(62)} {X(70)},{Y(52)} C{X(20)},{Y(48)} {X(-60)},{Y(46)} {X(-120)},{Y(42)} Z" fill="#f6cfcf" stroke="{INK}" stroke-width="1"/>',
         f'<path d="M{X(70)},{Y(52)} L{X(86)},{Y(50)}" stroke="#f3f4f6" stroke-width="3" stroke-linecap="round"/>',
         # biceps (samengetrokken: kort en dik) met pezen naar de schouder en de onderarm
         f'<path d="M{X(-104)},{Y(12)} C{X(-80)},{Y(-34)} {X(0)},{Y(-36)} {X(30)},{Y(6)} C{X(0)},{Y(18)} {X(-70)},{Y(20)} {X(-104)},{Y(12)} Z" fill="#ef8f8f" stroke="{INK}" stroke-width="1.3"/>']
    for k in range(4):
        g.append(f'<path d="M{X(-96 + 4 * k)},{Y(8 - 2 * k)} C{X(-60)},{Y(-24 + 7 * k)} {X(-10)},{Y(-24 + 7 * k)} {X(24 - 3 * k)},{Y(4 + k)}" fill="none" stroke="#b45454" stroke-width=".8" opacity=".7"/>')
    g += [f'<path d="M{X(-104)},{Y(12)} L{X(-126)},{Y(16)} M{X(30)},{Y(6)} L{X(64)},{Y(10)}" stroke="#f3f4f6" stroke-width="3.2" stroke-linecap="round"/>',
          f'<path d="M{X(-104)},{Y(12)} L{X(-126)},{Y(16)} M{X(30)},{Y(6)} L{X(64)},{Y(10)}" stroke="{INK}" stroke-width=".6" stroke-linecap="round" opacity=".5"/>',
          # vuist: vingers als drie kootjes, duim met nagel
          f'<path d="M{X(70)},{Y(-62)} C{X(62)},{Y(-84)} {X(70)},{Y(-104)} {X(92)},{Y(-106)} C{X(112)},{Y(-108)} {X(124)},{Y(-92)} {X(118)},{Y(-70)} C{X(116)},{Y(-60)} {X(110)},{Y(-56)} {X(104)},{Y(-56)} Z" fill="#e8c4a0" stroke="{INK}" stroke-width="1.6"/>',
          f'<path d="M{X(68)},{Y(-74)} q-8,-4 -6,-12 M{X(70)},{Y(-90)} q-8,-4 -4,-12 M{X(82)},{Y(-104)} q-4,-6 2,-10" fill="none" stroke="{INK}" stroke-width="1.1"/>',
          f'<path d="M{X(74)},{Y(-66)} C{X(78)},{Y(-80)} {X(84)},{Y(-92)} {X(96)},{Y(-96)} C{X(104)},{Y(-98)} {X(106)},{Y(-90)} {X(100)},{Y(-86)} C{X(92)},{Y(-80)} {X(88)},{Y(-72)} {X(86)},{Y(-64)}" fill="#e8c4a0" stroke="{INK}" stroke-width="1.3"/>',
          f'<path d="M{X(94)},{Y(-95)} q6,-1 7,4 q-4,3 -8,0 Z" fill="#fff" stroke="{INK}" stroke-width=".9"/>',
          _lbl(cx - 40, cy - 52, 'samengetrokken', size=15),
          f'<path d="M{X(128)},{Y(-72)} q44 34 14 92" fill="none" stroke="{LINE}" stroke-width="2" stroke-dasharray="5 4"/>',
          f'<path d="M{X(136)},{Y(14)} l6,8 l6,-10" fill="none" stroke="{LINE}" stroke-width="2"/>',
          f'<text x="{X(-20)}" y="{Y(92)}" font-size="24" font-weight="700" fill="{DIM}">?</text>']
    return f'<g transform="translate({cx - 10} {cy}) scale(.75) translate({-cx} {-cy})">' + ''.join(g) + '</g>'


def scene_eten(cx, cy):
    g = [f'<ellipse cx="{cx+80}" cy="{cy-40}" rx="70" ry="38" fill="#fff" stroke="{INK}" stroke-width="1.6"/>',
         f'<circle cx="{cx+10}" cy="{cy+4}" r="7" fill="#fff" stroke="{INK}" stroke-width="1.4"/><circle cx="{cx-4}" cy="{cy+18}" r="4" fill="#fff" stroke="{INK}" stroke-width="1.4"/>',
         f'<ellipse cx="{cx+80}" cy="{cy-34}" rx="44" ry="12" fill="#e5e7eb" stroke="{INK}" stroke-width="1.2"/>',
         f'<path d="M{cx+50} {cy-40} q10 -16 20 0 q10 -16 20 0 q10 -16 20 0" fill="#fbbf24" stroke="{INK}" stroke-width="1.2"/>',
         f'<circle cx="{cx-60}" cy="{cy+30}" r="34" fill="#fff" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx-76} {cy+40} q16 12 32 0" fill="none" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx-48} {cy+48} q2 8 -2 12" fill="none" stroke="#3b82f6" stroke-width="2"/>']
    return ''.join(g)


def scene_bananen(cx, cy):
    g = [f'<path d="M{cx-60} {cy-60} h150 l10 120 h-170 z" fill="#d6b98c" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx-40} {cy+10} q60 40 120 -10 q-60 20 -120 10 z" fill="#facc15" stroke="{INK}" stroke-width="1.4"/>',
         f'<path d="M{cx-40} {cy-20} q60 40 120 -10 q-60 20 -120 10 z" fill="#86c98a" stroke="{INK}" stroke-width="1.4"/>',
         _lbl(cx + 130, cy - 10, 'groen', 'start', size=11), _lbl(cx + 130, cy + 20, 'rijp', 'start', size=11)]
    return ''.join(g)


def scene_hart(cx, cy):
    g = [f'<path d="M{cx} {cy+40} C{cx-70} {cy-4} {cx-40} {cy-60} {cx} {cy-28} C{cx+40} {cy-60} {cx+70} {cy-4} {cx} {cy+40} z" fill="#f87171" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx-150} {cy-20} l-12 22 h12 l-12 22" fill="none" stroke="#f59e0b" stroke-width="3"/>',
         _lbl(cx - 150, cy + 44, 'schrik'),
         f'<path d="M{cx+80} {cy-8} h20 l8 -10 l10 30 l10 -40 l8 20 h24" fill="none" stroke="{INK}" stroke-width="1.6"/>',
         _lbl(cx + 120, cy + 30, 'hartslag')]
    return ''.join(g)


def scene_hoofd(cx, cy):
    g = [f'<ellipse cx="{cx}" cy="{cy-6}" rx="78" ry="64" fill="#f5f5f4" stroke="{INK}" stroke-width="3"/>',
         f'<ellipse cx="{cx}" cy="{cy-6}" rx="66" ry="52" fill="#bfdbfe"/>',
         f'<path d="M{cx-52} {cy-6} q0 -42 52 -44 q52 2 52 44 q-4 34 -52 36 q-48 -2 -52 -36 z" fill="#f9a8d4" stroke="{INK}" stroke-width="1.4"/>',
         f'<path d="M{cx-30} {cy-20} q10 -10 20 0 q10 10 20 0 M{cx-36} {cy+4} q12 -8 24 0 q12 8 24 0 q8 -6 16 0" fill="none" stroke="{INK}" stroke-width="1.1"/>',
         _lbl(cx + 96, cy - 50, 'vocht', 'start', size=11),
         f'<line x1="{cx+94}" y1="{cy-48}" x2="{cx+60}" y2="{cy-36}" stroke="{LINE}"/>']
    return ''.join(g)


def scene_teen(cx, cy):
    # blote voet (zijaanzicht) met de grote teen tegen een houten tafelpoot; jeans erboven; rode pijnstreepjes
    X = lambda d: cx + d
    Y = lambda d: cy + d
    huid, huidr = '#d9a37a', '#8a5a3c'
    g = [f'<path d="M{X(-140)} {Y(62)} H{X(140)}" stroke="{LINE}" stroke-width="2"/>',
         # tafelpoot met houtnerf
         f'<path d="M{X(54)} {Y(-66)} H{X(76)} V{Y(58)} q0 4 -4 4 H{X(58)} q-4 0 -4 -4 Z" fill="#b7793f" stroke="{INK}" stroke-width="1.5"/>',
         f'<path d="M{X(60)} {Y(-60)} q4 40 0 80 q-3 20 2 34 M{X(68)} {Y(-56)} q-3 30 1 60 q3 30 -1 50" fill="none" stroke="#8a5528" stroke-width="1" opacity=".7"/>',
         # voet
         f'<path d="M{X(-38)} {Y(-41)} C{X(-36)} {Y(-18)} {X(-30)} {Y(-4)} {X(-16)} {Y(8)} C{X(2)} {Y(22)} {X(26)} {Y(28)} {X(44)} {Y(32)} '
         f'C{X(55)} {Y(35)} {X(57)} {Y(50)} {X(52)} {Y(56)} C{X(48)} {Y(61)} {X(42)} {Y(62)} {X(34)} {Y(62)} L{X(-80)} {Y(62)} '
         f'C{X(-100)} {Y(61)} {X(-108)} {Y(46)} {X(-104)} {Y(30)} C{X(-100)} {Y(14)} {X(-90)} {Y(-8)} {X(-88)} {Y(-41)} Z" fill="{huid}" stroke="{huidr}" stroke-width="1.8" stroke-linejoin="round"/>',
         f'<ellipse cx="{X(-62)}" cy="{Y(-6)}" rx="7" ry="5" fill="none" stroke="{huidr}" stroke-width="1" opacity=".6"/>',   # enkelknobbel
         f'<path d="M{X(16)} {Y(24)} q8 -4 13 3 M{X(28)} {Y(27)} q8 -3 11 4" fill="none" stroke="{huidr}" stroke-width="1.1"/>',  # kleine tenen
         f'<path d="M{X(43)} {Y(33)} q9 0 10 8 q-6 3 -11 -1 Z" fill="#f6e7dc" stroke="{huidr}" stroke-width="1"/>',            # teennagel
         # jeans
         f'<path d="M{X(-96)} {Y(-62)} H{X(-28)} L{X(-25)} {Y(-34)} Q{X(-60)} {Y(-30)} {X(-97)} {Y(-34)} Z" fill="#3b6ea5" stroke="{INK}" stroke-width="1.5"/>',
         f'<path d="M{X(-95)} {Y(-40)} Q{X(-60)} {Y(-36)} {X(-27)} {Y(-40)}" fill="none" stroke="#c9a227" stroke-width="1.2" stroke-dasharray="4 3"/>',
         # pijn: rode streepjes bij de teen, bewegingsstreepjes achter de hiel
         f'<path d="M{X(38)} {Y(18)} l-6 -14 M{X(48)} {Y(16)} l1 -16 M{X(56)} {Y(20)} l7 -12" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>',
         f'<path d="M{X(-114)} {Y(26)} h-20 M{X(-112)} {Y(40)} h-26 M{X(-112)} {Y(54)} h-18" stroke="{LINE}" stroke-width="2" stroke-linecap="round"/>']
    return ''.join(g)


def scene_pan(cx, cy):
    g = [f'<path d="M{cx-60} {cy} h120 v34 q0 12 -12 12 h-96 q-12 0 -12 -12 z" fill="#94a3b8" stroke="{INK}" stroke-width="1.8"/>',
         f'<rect x="{cx+60}" y="{cy+6}" width="90" height="10" rx="5" fill="#475569" stroke="{INK}" stroke-width="1.2"/>',
         _warmte(cx - 20, cy - 30), _warmte(cx + 20, cy - 36),
         ]
    return ''.join(g)


def scene_pasta(cx, cy):
    g = [f'<ellipse cx="{cx-70}" cy="{cy+20}" rx="80" ry="26" fill="#fff" stroke="{INK}" stroke-width="1.8"/>']
    for k in range(5):
        g.append(f'<path d="M{cx-120+k*20} {cy+18} q10 -16 20 0 q10 16 20 0" fill="none" stroke="#f59e0b" stroke-width="2.6"/>')
    g += [f'<circle cx="{cx+110}" cy="{cy}" r="32" fill="#fff" stroke="{INK}" stroke-width="1.8"/>',
          f'<path d="M{cx+110} {cy} v-20 M{cx+110} {cy} l16 8" stroke="{INK}" stroke-width="2"/>',
          _lbl(cx + 110, cy + 50, 'een paar uur later')]
    return ''.join(g)


def scene_ijs_toast(cx, cy):
    g = [f'<rect x="{cx-140}" y="{cy-34}" width="46" height="46" rx="8" fill="#e0f2fe" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx-148} {cy+26} q34 8 70 0" fill="none" stroke="#60a5fa" stroke-width="3"/>',
         f'<path d="M{cx-90} {cy+12} q4 6 0 10" fill="none" stroke="#60a5fa" stroke-width="2"/>',
         _lbl(cx - 115, cy + 48, 'ijsblokje smelt'),
         f'<path d="M{cx+75} {cy-20} q-10 -16 18 -20 h34 q28 4 18 20 v50 h-70 z" fill="#57534e" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx+96} {cy-46} q6 -8 0 -16 M{cx+116} {cy-46} q6 -8 0 -16" fill="none" stroke="{LINE}" stroke-width="2"/>',
         _lbl(cx + 110, cy + 48, 'brood verbrandt')]
    return ''.join(g)


def scene_kraanwater(cx, cy):
    g = [f'<path d="M{cx-80} {cy-70} h70 v18 h-20 v20 h-14 v-20 h-36 z" fill="#cbd5e1" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx-27} {cy-30} v40" stroke="#93c5fd" stroke-width="5"/>',
         f'<path d="M{cx-60} {cy+10} h66 l-8 60 h-50 z" fill="#e0f2fe" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx+60} {cy+20} h70 v50 h-70 z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><path d="M{cx+130} {cy+30} q20 0 20 16 q0 16 -20 16" fill="none" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{cx+64} {cy+62} q30 -6 62 0" fill="none" stroke="#a8a29e" stroke-width="3"/>',
         _lbl(cx + 95, cy + 12, 'waterkoker', size=11)]
    return ''.join(g)


def scene_zout_water(cx, cy):
    g = [f'<path d="M{cx-40} {cy-40} v100 q0 10 10 10 h60 q10 0 10 -10 v-100" fill="#e0f2fe" stroke="{INK}" stroke-width="1.8"/>',
         f'<path d="M{cx+70} {cy-60} l-60 40" stroke="{INK}" stroke-width="3"/><ellipse cx="{cx+4}" cy="{cy-18}" rx="14" ry="6" fill="#fff" stroke="{INK}" stroke-width="1.4"/>',
         f'<circle cx="{cx+2}" cy="{cy-20}" r="1.5" fill="{INK}"/><circle cx="{cx+8}" cy="{cy-18}" r="1.5" fill="{INK}"/><circle cx="{cx-2}" cy="{cy-17}" r="1.5" fill="{INK}"/>',
         f'<text x="{cx+60}" y="{cy+30}" font-size="22" font-weight="700" fill="{DIM}">?</text>',
         _lbl(cx - 70, cy + 40, 'zout water', 'end')]
    return ''.join(g)


def scene_modellen(cx, cy):
    g = [f'<circle cx="{cx-120}" cy="{cy}" r="28" fill="#cbd5e1" stroke="{INK}" stroke-width="1.6"/>',
         f'<circle cx="{cx-40}" cy="{cy}" r="28" fill="#fecaca" stroke="{INK}" stroke-width="1.6"/>']
    for dx, dy in ((-10, -10), (8, -4), (-4, 10), (12, 12)):
        g.append(f'<circle cx="{cx-40+dx}" cy="{cy+dy}" r="3" fill="#2F6FB0"/>')
    g += [f'<circle cx="{cx+40}" cy="{cy}" r="4" fill="#dc2626"/>',
          f'<circle cx="{cx+40}" cy="{cy}" r="24" fill="none" stroke="{INK}" stroke-width="1.2"/><circle cx="{cx+40}" cy="{cy}" r="34" fill="none" stroke="{INK}" stroke-width="1.2"/>',
          f'<circle cx="{cx+64}" cy="{cy}" r="3" fill="#2F6FB0"/><circle cx="{cx+40}" cy="{cy-34}" r="3" fill="#2F6FB0"/>',
          f'<circle cx="{cx+130}" cy="{cy}" r="28" fill="none" stroke="{LINE}" stroke-width="1.6" stroke-dasharray="5 4"/>',
          f'<text x="{cx+130}" y="{cy+8}" text-anchor="middle" font-size="22" font-weight="700" fill="{DIM}">?</text>']
    return ''.join(g)


def scene_ringen(cx, cy):
    g = [f'<ellipse cx="{cx-60}" cy="{cy}" rx="44" ry="44" fill="none" stroke="#d4a017" stroke-width="12"/>',
         f'<ellipse cx="{cx+60}" cy="{cy}" rx="44" ry="44" fill="none" stroke="#9ca3af" stroke-width="12"/>',
         _lbl(cx - 60, cy + 66, 'goud'), _lbl(cx + 60, cy + 66, 'zilver')]
    return ''.join(g)


def scene_neon(cx, cy):
    g = [f'<path d="M{cx-150} {cy-20} h100 q14 0 14 14 v20 q0 14 14 14 h40" fill="none" stroke="#f472b6" stroke-width="8" stroke-linecap="round"/>',
         _lbl(cx - 100, cy + 46, 'neonbuis'),
         f'<path d="M{cx+55} {cy-40} v64 q0 8 8 8 h64 q8 0 8 -8 v-64" fill="#e0f2fe" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="{cx+88}" y="{cy-22}" width="14" height="10" fill="#d1d5db" stroke="{INK}"/>']
    for k in range(4):
        g.append(f'<circle cx="{cx+82+k*8}" cy="{cy-4+k*7}" r="3" fill="none" stroke="#2F6FB0"/>')
    g.append(_lbl(cx + 95, cy + 46, 'natrium in water'))
    return ''.join(g)


def scene_sportdrank(cx, cy):
    g = [f'<path d="M{cx-26} {cy-50} h52 v12 q20 10 20 30 v80 q0 10 -10 10 h-72 q-10 0 -10 -10 v-80 q0 -20 20 -30 z" fill="#bae6fd" stroke="{INK}" stroke-width="1.8"/>',
         f'<rect x="{cx-18}" y="{cy-70}" width="36" height="20" fill="#2F6FB0" stroke="{INK}" stroke-width="1.4"/>',
         f'<rect x="{cx-40}" y="{cy}" width="80" height="34" fill="#fff" stroke="{INK}" stroke-width="1.2"/>',
         _lbl(cx, cy + 22, 'natrium', size=11)]
    return ''.join(g)


def scene_water_vuur(cx, cy):
    g = []
    for k, x in enumerate((cx - 30, cx, cx + 30)):
        g.append(f'<path d="M{x} {cy+50} q-22 -30 0 -70 q22 40 0 70 z" fill="#f59e0b" stroke="#b45309" stroke-width="1.2"/>')
    g += [f'<path d="M{cx-60} {cy+52} h120" stroke="#78350f" stroke-width="8"/>',
          f'<path d="M{cx+60} {cy-46} h56 l-8 40 h-40 z" fill="#94a3b8" stroke="{INK}" stroke-width="1.6"/>',
          f'<path d="M{cx+60} {cy-30} q-24 12 -36 34" fill="none" stroke="#60a5fa" stroke-width="6" stroke-dasharray="6 5"/>',
          _lbl(cx + 132, cy - 26, 'water', 'start')]
    return ''.join(g)


def scene_zout_kaars(cx, cy):
    g = []
    for k in range(5):
        x = cx - 140 + (k % 3) * 22; y = cy + 20 + (k // 3) * 22
        g.append(f'<rect x="{x}" y="{y}" width="18" height="18" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
    g.append(_lbl(cx - 110, cy + 80, 'keukenzout'))
    g += [f'<rect x="{cx+70}" y="{cy-30}" width="40" height="90" fill="#fef3c7" stroke="{INK}" stroke-width="1.6"/>',
          f'<path d="M{cx+90} {cy-30} v-10" stroke="{INK}" stroke-width="2"/>',
          f'<path d="M{cx+90} {cy-70} q-10 14 0 28 q10 -14 0 -28 z" fill="#f59e0b" stroke="#b45309"/>',
          _lbl(cx + 90, cy + 80, 'kaars')]
    return ''.join(g)


def scene_houtblok(cx, cy):
    g = [f'<rect x="{cx-170}" y="{cy}" width="110" height="40" rx="20" fill="#a16207" stroke="{INK}" stroke-width="1.6"/>',
         f'<ellipse cx="{cx-170}" cy="{cy+20}" rx="10" ry="20" fill="#d6b98c" stroke="{INK}" stroke-width="1.2"/>',
         _lbl(cx - 115, cy + 62, '2 kg'),
         f'<path d="M{cx-40} {cy+20} h50" stroke="{LINE}" stroke-width="2"/><path d="M{cx+4} {cy+14} l6 6 l-6 6" fill="none" stroke="{LINE}" stroke-width="2"/>',
         f'<path d="M{cx+50} {cy+40} q30 -16 60 0 z" fill="#9ca3af" stroke="{INK}" stroke-width="1.2"/>',
         _lbl(cx + 80, cy + 62, 'as'),
         f'<path d="M{cx+80} {cy+20} q-14 -30 6 -60 q-14 -20 4 -40" fill="none" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 4"/>']
    return ''.join(g)


def scene_handwarmer(cx, cy):
    import math
    g = [f'<rect x="{cx-150}" y="{cy-20}" width="90" height="60" rx="12" fill="#fecaca" stroke="{INK}" stroke-width="1.6"/>',
         _warmte(cx - 105, cy - 46), _lbl(cx - 105, cy + 62, 'handwarmer'),
         f'<rect x="{cx+60}" y="{cy-20}" width="90" height="60" rx="12" fill="#bfdbfe" stroke="{INK}" stroke-width="1.6"/>',
         _lbl(cx + 105, cy + 62, 'koud kompres')]
    for k in range(3):
        r = math.radians(k * 60)
        g.append(f'<line x1="{cx+105-12*math.cos(r):.1f}" y1="{cy-40-12*math.sin(r):.1f}" x2="{cx+105+12*math.cos(r):.1f}" y2="{cy-40+12*math.sin(r):.1f}" stroke="#2F6FB0" stroke-width="2"/>')
    return ''.join(g)



def _iemand(x, yvoet, h=62, label='jij', binnen=False):
    """Sobere persoon: blok met label (geen getekend figuurtje)."""
    return (f'<rect x="{x-13}" y="{yvoet-h}" width="26" height="{h}" rx="9" fill="#eef3f7" stroke="{INK}" stroke-width="1.6"/>'
            + (_lbl(x, yvoet - h / 2 + 4, label) if binnen else _lbl(x, yvoet - h - 6, label)))


def scene_muur(cx, cy):
    y = cy + 50
    wx = cx + 30
    g = [f'<line x1="{cx-150}" y1="{y}" x2="{cx+140}" y2="{y}" stroke="{INK}" stroke-width="1.6"/>',
         f'<rect x="{wx}" y="{cy-70}" width="62" height="{y-cy+70}" fill="#f3ede4" stroke="{INK}" stroke-width="1.8"/>']
    for k, yy in enumerate(range(int(cy - 70) + 20, int(y), 20)):
        g.append(f'<line x1="{wx}" y1="{yy}" x2="{wx+62}" y2="{yy}" stroke="{INK}" stroke-width=".8"/>')
    for k, yy in enumerate(range(int(cy - 70), int(y), 20)):
        xs = (wx + 31,) if k % 2 == 0 else (wx + 15, wx + 47)
        for xx in xs:
            g.append(f'<line x1="{xx}" y1="{yy}" x2="{xx}" y2="{min(yy+20, y)}" stroke="{INK}" stroke-width=".8"/>')
    g.append(_lbl(wx + 70, y - 8, 'muur', 'start'))
    px = cx - 40
    g.append(_iemand(px, y, 66))
    g.append(f'<rect x="{px+13}" y="{y-50}" width="{wx-px-13}" height="9" rx="4" fill="#eef3f7" stroke="{INK}" stroke-width="1.4"/>')
    g.append(f'<text x="{cx-110}" y="{cy-8}" font-size="22" font-weight="700" fill="{DIM}">?</text>')
    return ''.join(g)


def scene_tram(cx, cy):
    y0, y1 = cy - 56, cy + 20
    x0, x1 = cx - 150, cx + 140
    g = [f'<line x1="{cx-190}" y1="{y1+14}" x2="{cx+190}" y2="{y1+14}" stroke="{INK}" stroke-width="1.6"/>',
         f'<path d="M{x0} {y1} V{y0+10} Q{x0} {y0} {x0+10} {y0} H{x1-20} Q{x1} {y0} {x1+8} {y0+26} V{y1} Z" fill="#fff" stroke="{INK}" stroke-width="1.8"/>']
    for k in range(5):
        g.append(f'<rect x="{x0+12+k*46}" y="{y0+10}" width="36" height="24" rx="3" fill="#eef3f7" stroke="{INK}" stroke-width="1.1"/>')
    for xx in (x0 + 40, x0 + 90, x1 - 80, x1 - 30):
        g.append(f'<circle cx="{xx}" cy="{y1+7}" r="7" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    g.append(_iemand(cx - 10, y1 - 4, 34, binnen=True))
    for k in range(3):
        g.append(f'<line x1="{x0-40}" y1="{y0+22+k*20}" x2="{x0-12}" y2="{y0+22+k*20}" stroke="{LINE}" stroke-width="1.6" stroke-linecap="round"/>')
    g.append(_lbl(cx, y1 + 32, 'De tram rijdt naar rechts en remt plots.'))
    return ''.join(g)


def scene_maan(cx, cy):
    y = cy + 40
    g = [f'<path d="M{cx-190} {y+20} Q{cx} {y-20} {cx+190} {y+20} Z" fill="#eceff2" stroke="{INK}" stroke-width="1.6"/>']
    for dx, r in ((-120, 9), (-40, 6), (70, 10), (140, 6)):
        g.append(f'<ellipse cx="{cx+dx}" cy="{y+8 - (0 if abs(dx) > 100 else 6)}" rx="{r}" ry="{r*0.4:.1f}" fill="none" stroke="{DIM}" stroke-width="1"/>')
    g.append(_lbl(cx, y + 14, 'maan'))
    g.append(f'<path d="M{cx-110} {y-8} Q{cx-30} {cy-150} {cx+50} {y-12}" fill="none" stroke="{DIM}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    g.append(_iemand(cx - 30, cy - 42, 44, 'astronaut'))
    g.append(f'<circle cx="{cx+150}" cy="{cy-50}" r="16" fill="#e3eef6" stroke="{INK}" stroke-width="1.4"/>')
    g.append(_lbl(cx + 150, cy - 24, 'aarde'))
    return ''.join(g)

SCENES = {'voetbal': scene_voetbal, 'donker': scene_donker, 'spiegel_blad': scene_spiegel_blad, 'rietje': scene_rietje,
          'lens_raam': scene_lens_raam, 'gsm': scene_gsm, 'kist_touwen': scene_kist_touwen, 'iss': scene_iss,
          'kast_vloer': scene_kast_vloer, 'veer_tas': scene_veer_tas, 'deur': scene_deur, 'bakker': scene_bakker,
          'meter': scene_meter, 'sneeuw': scene_sneeuw, 'rietje_drank': scene_rietje_drank, 'stuwdam': scene_stuwdam,
          'schip_spijker': scene_schip_spijker, 'gsm_leeg': scene_gsm_leeg, 'tas_omhoog': scene_tas_omhoog, 'bal_botst': scene_bal_botst,
          'banken': scene_banken, 'pot_vuur': scene_pot_vuur, 'ballon_diepvries': scene_ballon_diepvries, 'ballon_muur': scene_ballon_muur,
          'lamp_schakelaar': scene_lamp_schakelaar, 'vogel_draad': scene_vogel_draad, 'slinger': scene_slinger,
          'autodeur': scene_autodeur, 'twee_ballonnen': scene_twee_ballonnen, 'auto_bliksem': scene_auto_bliksem, 'vdg': scene_vdg,
          'stekkerdoos': scene_stekkerdoos, 'kompas_draad': scene_kompas_draad, 'luidspreker': scene_luidspreker, 'dynamo': scene_dynamo,
          'vuurwerk': scene_vuurwerk, 'verval_doos': scene_verval_doos, 'appel': scene_appel,
          'plant_slap': scene_plant_slap, 'thermometer': scene_thermometer, 'bad': scene_bad, 'pupil': scene_pupil, 'nacht': scene_nacht, 'plant_raam': scene_plant_raam, 'bal_oog': scene_bal_oog, 'arm': scene_arm, 'eten': scene_eten, 'bananen': scene_bananen, 'hart': scene_hart, 'hoofd': scene_hoofd, 'teen': scene_teen, 'pan': scene_pan, 'pasta': scene_pasta, 'ijs_toast': scene_ijs_toast, 'kraanwater': scene_kraanwater, 'zout_water': scene_zout_water, 'modellen': scene_modellen, 'ringen': scene_ringen, 'neon': scene_neon, 'sportdrank': scene_sportdrank, 'water_vuur': scene_water_vuur, 'zout_kaars': scene_zout_kaars, 'houtblok': scene_houtblok, 'handwarmer': scene_handwarmer, 'muur': scene_muur, 'tram': scene_tram, 'maan': scene_maan}



def svg(c):
    W, H = 680, 470
    cx, cy = W / 2, 236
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
    lk = ''.join(f'<li><b>{L}</b> {esc(t)}</li>' for L, t in c['lk'].items())
    return (f'<!--cartoon--><section class="blok cartoon" id="cartoon_d{c["van"]}" data-sleutel="{c["van"]}">\n<h2>Wat denk jij?</h2>\n'
            f'<p class="vraag-groot"><b>{html.escape(c["vraag"])}</b></p>'
            '<p><b>1. Eerst zelf.</b> Wat denk jij? Schrijf je idee op, nog zonder naar de meningen te kijken. '
            'Zeg ook waarom. Je mag fout zijn: op het einde van het hoofdstuk kom je hierop terug.</p>'
            '<p><i>Zinsbegin:</i> Ik denk dat …, omdat …</p>'
            + LIJN * 2 +
            '<p class="online"><textarea class="eigen-idee" rows="2" placeholder="Ik denk dat …, omdat …"></textarea></p>'
            '<p class="online"><button class="knop licht toon-meningen" type="button">Toon de meningen</button></p>'
            '<div class="meningen"><p><b>2. Vier leerlingen geven hun mening.</b> Wie heeft volgens jou gelijk?</p>'
            f'<figure class="figuur vol">{svg(c)}</figure>'
            '<p class="keuze-uitleg online">Klik op de mening die het dichtst bij jouw idee ligt.</p>'
            '<p class="papier"><b>Mijn keuze:</b> A ☐   B ☐   C ☐   D ☐   Iets anders ☐</p></div>' +
            f'<div class="edi"><div class="kop">Bij de cartoon (alleen voor de leerkracht)</div>'
            f'<p><b>Klopt:</b> {c["juist"]}. Laat eerst kiezen (vingers 1–4 of wisbordje), niet bespreken. '
            f'Het antwoord valt in deel {html.escape(c["deel"])}: blik daar even terug op de cartoon. '
            f'Op het einde schrijven de leerlingen hun antwoord (Terug naar de cartoon).</p><ul>{lk}</ul></div>'
            '</section><!--/cartoon-->\n')


def einde(c):
    return (f'<!--cartoon-terug--><section class="blok terug-cartoon" id="cartoonterug_d{c["van"]}" data-sleutel="{c["van"]}">\n<h2>Terug naar de cartoon</h2>\n'
            f'<p class="vraag-groot"><b>{html.escape(c["vraag"])}</b></p>'
            '<p class="mijnkeuze online"></p><p class="mijnidee online"></p>'
            '<p>Kijk opnieuw naar de cartoon bij de start van dit hoofdstuk. Wie heeft gelijk? Leg uit in 3 à 4 zinnen. '
            f'Gebruik de woorden: <b>{html.escape(c["woorden"])}</b>.</p>'
            '<p><i>Zinsbegin:</i> … heeft gelijk, want … · … heeft ongelijk, want … · Dat komt door …</p>'
            + LIJN * 5 +
            '<p><b>Hoe zeker ben je nu, en waarom?</b> Veranderde je mening?</p>' + LIJN +
            f'<details class="kijk-antw"><summary>Modelantwoord</summary><p>{esc(c["model"])}</p></details>'
            '</section><!--/cartoon-terug-->\n')


def deel_re(n):
    return re.compile(rf'<section class="blok[^"]*" id="deel{n}"')


per_pagina = {}
for c in CARTOONS:
    per_pagina.setdefault(c['pagina'], []).append(c)

n = 0
for naam, lijst in per_pagina.items():
    lijst = sorted(lijst, key=lambda c: c['van'])
    f = REPO / (naam + '.html')
    s = f.read_text(encoding='utf-8')
    s = re.sub(r'<!--cartoon-->.*?<!--/cartoon-->\n?', '', s, flags=re.S)
    s = re.sub(r'<!--cartoon-terug-->.*?<!--/cartoon-terug-->\n?', '', s, flags=re.S)
    s = re.sub(r'<!--cartoon-doel-->.*?<!--/cartoon-doel-->', '', s, flags=re.S)
    vk, bg = '<section class="blok" id="voorkennis">', '<section class="blok" id="begrippen">'
    assert s.count(vk) == 1 and s.count(bg) == 1, naam
    for k, c in enumerate(lijst):
        if k == 0:
            assert c['van'] == 1, naam
            s = s.replace(vk, start(c) + vk)
        else:   # terug-blok van het vorige hoofdstuk en de cartoon van dit hoofdstuk, vlak voor zijn eerste deel
            m = re.search(rf'<!--hfd:{c["van"]}-->', s) or deel_re(c['van']).search(s); assert m, (naam, c['van'])   # vóór de eigen voorkennis van het hoofdstuk
            s = s[:m.start()] + einde(lijst[k - 1]) + start(c) + s[m.start():]
    s = s.replace(bg, einde(lijst[-1]) + bg)
    for blok, id_ in ((CSS, 'cartoon-css'), (JS, 'cartoon-js')):
        s = re.sub(rf'<(style|script) id="{id_}">.*?</\1>', '', s, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1).replace('</body>', JS + '</body>', 1)
    f.write_text(s, encoding='utf-8'); n += len(lijst)
print(f"cartoon: {n} cartoons op {len(per_pagina)} pagina's")
