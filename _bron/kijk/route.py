"""Per lesdoel in "Wat moet je kennen en kunnen?": waarmee test je jezelf, wat doe je als het niet lukt, en wat daarna.
Plaatst ook het blok Extra oefenen (X-oefeningen) en schrijft lpd_oefening.json voor de leerkrachtversie in Word.
Idempotent. Draaien na oefenplan.py. Inhoud: route_inhoud.py en extra_inhoud.py."""
import re, json, glob, os, sys
HIER = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HIER)); sys.path.insert(0, HIER)
from route_inhoud import ROUTE, DEEL, WW, groep
from extra_inhoud import X
from oefblok import blokken
from nieuw import doel_kaart
REGELS = ('<p>Vertrek van het lesdoel, niet van de oefening. Test jezelf <b>op papier</b>, met je cursus en de oplossing dicht.</p>'
          '<ol class="drie"><li><b>Ken ik de basis?</b> Dat test je met het kader Test jezelf bij elk deel.</li>'
          '<li><b>Kan ik het lesdoel?</b> Dat test je met de testoefening hieronder.</li>'
          '<li><b>Kan ik het in een nieuwe situatie?</b> Dat test je met de oefeningen N.</li></ol>'
          '<p>Op de toets en het proefwerk staan basisvragen, bekende situaties en nieuwe situaties. Lukt stap 3 nog niet? Dan zit je nog niet op het niveau van het proefwerk.</p>')
STUDEER = ('<ol><li>Vink een lesdoel pas af als de testoefening lukt <b>zonder cursus en zonder oplossing</b>. Meerkeuze en herkennen tellen niet: dat is een opwarmer.</li>'
           '<li>Keek je toch naar de oplossing? Dan kan je het nog niet. Probeer dezelfde oefening een paar dagen later opnieuw.</li>'
           '<li>Lukt het? Maak dan een oefening met een <b>nieuwe situatie</b> (N). Lukt die ook, dan kan je het echt.</li></ol>')
OUD_P = re.compile(r'(<h3>Kan je dit\?</h3>)(?:<p>.*?</p>|<ol class="drie">.*?</ol>)+', re.S)
OUD_OL = re.compile(r'(<h3>Zo studeer je</h3>)<ol>.*?</ol>', re.S)
CSS = ('<style id="route-css">.route{display:block;text-indent:0;font-size:.9em;color:#475569;margin:1px 0 7px}'
       '.xoef{border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:12px 0}.xoef .nr{display:inline-block;background:#e8eef4;color:#1f3a56;border-radius:6px;padding:0 8px;margin-right:8px}'
       '.xoef details{margin-top:10px}.xoef summary{cursor:pointer;font-weight:600;color:#2F6FB0}.xoef .kijkna{border-left:3px solid #94a3b8;padding-left:12px;margin-top:8px}'
       '@media(max-width:600px){.xoef table{display:block;overflow-x:auto}}.xlijnen{display:none}@media print{.xoef{border:none;border-top:1px solid #999;border-radius:0;break-inside:avoid}.xoef details{display:none}.xlijnen{display:block}.xlijnen i{display:block;border-bottom:1px solid #999;height:9mm}}</style>')

def noem(n): return ('uitdaging ' if n[0] == 'U' else 'ketting ' if n[0] == 'K' else 'nieuwe situatie ' if n[0] == 'N' else 'extra oefening ' if n[0] in 'XE' else 'oefening ') + n
def tekst(t, o, c, d):
    wat = {'TJ': f'de vragen bij Test jezelf in deel {d}', 'LU': f'leg het uit in 3 zinnen. Vergelijk met deel {d}'}.get(t) or noem(t)
    z = f'<b>Test jezelf:</b> {wat}.'
    z += f' Lukt het niet? Lees deel {d} opnieuw.' if o in ('TJ', '-') else f' Lukt het niet? Maak eerst {noem(o)}.'
    if c != '-': z += f' Lukt het wel? Dan {noem(c)}.'
    return '<!--route--><span class="route">' + z + '</span><!--/route-->'

def extra(p):
    if p not in X: return ''
    s = ('<!--xoef--><section class="blok" id="extra" data-vrij="oefeningen"><h2>Extra oefenen</h2>'
         '<p>Een nieuwe situatie, om thuis te oefenen. Maak de oefening eerst volledig op papier. Kijk pas daarna naar het antwoord.</p>'
         '<p><button class="knop licht" onclick="drukExtra()">🖨 Druk dit blad af</button></p>')
    for i, (titel, op, lijn, antw, na) in enumerate(X[p], 1):
        s += (f'<div class="xoef" id="X{i}"><div class="titel"><span class="nr">X{i}</span>{titel}</div><div class="tekst">{op}</div>'
              f'<div class="xlijnen">{"<i></i>" * lijn}</div><details><summary>Ik heb het op papier. Toon het antwoord</summary><div>{antw}</div>'
              f'<div class="kijkna"><b>Kijk na</b><ul>{"".join(f"<li>{x}</li>" for x in na)}</ul></div></details></div>')
    return s + ('<script>function drukExtra(){var d=document.getElementById("print-oef"),x=document.getElementById("extra"),h=document.querySelector("h1").textContent;'
        'd.innerHTML="<h1>"+h+" · extra oefenen</h1><div class=\\"naam\\"><span>Naam: ______________________</span><span>Klas: ______</span></div>"+[].map.call(x.querySelectorAll(".xoef"),function(o){return o.outerHTML.replace(/ id=\\"X\\d\\"/,"")}).join("");'
        'document.body.classList.add("print-oef");setTimeout(function(){window.print();document.body.classList.remove("print-oef")},50)}</script></section><!--/xoef-->')

def main():
    lpd = {}
    for p, r in ROUTE.items():
        f = f'{ROOT}/cursus-{p}.html'; s = oud = open(f, encoding='utf-8').read()
        s = re.sub(r'<!--xoef-->.*?<!--/xoef-->', '', s, flags=re.S)
        s = re.sub(r'<!--route-->.*?<!--/route-->', '', s, flags=re.S)
        s = re.sub(r'<style id="route-css">.*?</style>', '', s, flags=re.S)
        rijen = [x.split('|') for x in r.split(';')]; dk = doel_kaart(p)
        for i, x in enumerate(rijen):
            if i in dk: x[2] = dk[i]              # de nieuwe situatie is de laatste stap van de route
        nrs = {n for _, _, n in blokken(s)} | {f'X{i+1}' for i in range(len(X.get(p, [])))}
        i = s.index('id="samenvatting"'); kop, rest = s[:i], s[i:]
        m = re.search(r'<ul class="kunnen">(.*?)</ul>', rest, re.S); lis = re.findall(r'<li[^>]*>.*?</li>', m[1], re.S)
        assert len(lis) == len(rijen) == len(DEEL[p]), (p, len(lis), len(rijen))
        nieuw = ''; kaart = lpd.setdefault('cursus-' + p, {}); g = WW[groep(p)]
        for li, (t, o, c, l), d in zip(lis, rijen, DEEL[p]):
            for n in (t, o, c): assert n in ('TJ', 'LU', '-') or n in nrs, (p, n)
            nieuw += li[:-5] + tekst(t, o, c, d) + '</li>'
            if l != '-':
                for n in (t, c):
                    if n not in ('TJ', 'LU', '-') and n[0] != 'X': kaart.setdefault(n, []); lab = f'LPD {l} {g[l]}'; kaart[n] += [lab] if lab not in kaart[n] else []
                if c[0] == 'N': n1 = f'N{int(c[1:]) - 1}'; kaart[n1] = list(dict.fromkeys(kaart.get(n1, []) + [f'LPD {l} {g[l]}']))
        for _, o, _, l in rijen:
            if o not in ('TJ', '-') and o not in kaart: kaart[o] = ['opstap']
        rest = rest[:m.start(1)] + nieuw + rest[m.end(1):]
        rest, a = OUD_P.subn(lambda x: x[1] + REGELS, rest, 1); rest, b = OUD_OL.subn(lambda x: x[1] + STUDEER, rest, 1); assert a == b == 1, p
        s = kop + rest
        e = extra(p)
        if e:
            # vóór "Terug naar de cartoon" of de begrippen, na de laatste oefeningensectie
            j = [x.end() for x in re.finditer(r'<section[^>]*id="oefeningen[^"]*".*?</section>', s, re.S)][-1]; s = s[:j] + e + s[j:]
        s = s.replace('</head>', CSS + '</head>', 1)
        if s != oud: open(f, 'w', encoding='utf-8').write(s)
    json.dump(lpd, open(HIER + '/lpd_oefening.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(len(ROUTE), 'hoofdstukken,', sum(len(r.split(';')) for r in ROUTE.values()), 'lesdoelen,', sum(map(len, X.values())), 'extra oefeningen')
if __name__ == '__main__': main()
