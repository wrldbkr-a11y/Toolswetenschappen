# Spreiden en door elkaar oefenen in de cursussen (leidraad aanbeveling 4, breinprincipe Herhalen, menukaart: Spreiden, Oefen door elkaar).
#  - "Weet je nog?": drie vragen over vorige hoofdstukken, onder de voorkennis. Het antwoord klap je open (niet in Word).
#  - "Gemengde reeks": per thema, op de pagina van het laatste hoofdstuk, vóór de uitdagingen. Oplossingen worden vrijgegeven met opl_gem.
# Idempotent. Draai na planning.py, vóór lettertype.py.  Inhoud: herhaling_inhoud.py
import re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from herhaling_inhoud import WJN, GEM
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

CSS = ('<style id="herh-css">.wjn{border:1.5px solid #cbd5e1;border-radius:10px;padding:10px 14px;margin:12px 0}'
       '.wjn .kop{font-weight:700;margin-bottom:4px}.wjn ol{margin:4px 0 0 20px;padding:0}.wjn li{margin:4px 0}'
       '.wjn details summary{cursor:pointer;color:#475569;font-size:.9em}.wjn details p{margin:2px 0;color:#334155}</style>')

def wjn_blok(vragen):
    li = ''.join(f'<li>{v}<details class="kijk-antw"><summary>Antwoord</summary><p>{a}</p></details></li>' for v, a in vragen)
    return (f'<!--wjn--><div class="wjn"><div class="kop">🔁 Weet je nog?</div>'
            f'<p style="margin:0;font-size:.92em;color:#475569">Drie vragen over vorige hoofdstukken. Antwoord eerst zelf, zonder te kijken. Kijk daarna online na.</p><ol>{li}</ol></div><!--/wjn-->')

def gem_blok(reeks):
    o = ('<!--gem--><h3 style="margin-top:28px">Gemengde reeks</h3>'
         '<p style="font-size:.93em;color:#475569">Deze oefeningen mengen de hoofdstukken van het thema. Zoek eerst zelf: welk hoofdstuk, welke formule of welke regel heb je nodig?</p>')
    for i, (titel, opgave, stappen, besluit) in enumerate(reeks, 1):
        st = ''.join(f'<li><span class="stap">{k}</span> {t}</li>' for k, t in stappen)
        o += (f'<div class="oef" data-vrij="opl_gem">\n  <div class="titel"><span class="nr">G{i}</span>{titel}</div>\n'
              f'  <div class="tekst">{opgave}</div>\n  <div class="onder" style="margin-top:8px"></div>\n'
              f'  <div class="redenering"><ol>{st}</ol><div class="besluit">{besluit}</div></div>\n</div>\n')
    return o + '<!--/gem-->'

n_w = n_g = 0
for pagina in sorted(set(WJN) | set(GEM)):
    pad = os.path.join(ROOT, f'cursus-{pagina}.html')
    if not os.path.exists(pad):
        print('ontbreekt:', pagina); continue
    s = open(pad, encoding='utf-8').read()
    s = re.sub(r'<!--wjn-->.*?<!--/wjn-->', '', s, flags=re.S)
    s = re.sub(r'<!--gem-->.*?<!--/gem-->', '', s, flags=re.S)
    s = s.replace(CSS, '')
    if pagina in WJN:
        m = re.search(r'(<section class="blok" id="voorkennis">.*?)(</section>)', s, re.S)
        if m:
            s = s[:m.end(1)] + wjn_blok(WJN[pagina]) + s[m.end(1):]; n_w += 1
        else:
            print('geen voorkennis:', pagina)
    if pagina in GEM:
        m = re.search(r'<section class="blok" id="oefeningen"[^>]*>.*?</section>', s, re.S)
        if not m:
            print('geen oefeningen:', pagina)
        else:
            sec = m.group(0)
            u = sec.find('<h3 style="margin-top:28px">Uitdagingen</h3>')
            nieuw = (sec[:u] + gem_blok(GEM[pagina]) + sec[u:]) if u >= 0 else sec.replace('</section>', gem_blok(GEM[pagina]) + '</section>')
            s = s[:m.start()] + nieuw + s[m.end():]; n_g += 1
            if 'opl_gem:' not in s:
                s = re.sub(r'(\n\s*oefeningen:\s*(?:true|false),[^\n]*)', r'\1\n  opl_gem: false,           // oplossingen gemengde reeks', s, count=1)
    s = s.replace('</head>', CSS + '</head>', 1)
    open(pad, 'w', encoding='utf-8').write(s)
print('weet je nog:', n_w, '· gemengde reeksen:', n_g)
