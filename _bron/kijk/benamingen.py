"""Benamingen voor de leerling (december 2026): minder labels, één naam per functie.

  Voorkennis + "Weet je nog?"      → één blok "Weet je nog?": eerst de vragen, dan "Kort opgefrist"
  "Het idee."                      → geen label meer; de 1 à 2 zinnen blijven onder de titel van het deel
  "Ken dit" en "De kern"           → "De basis"
  "Kijk terug naar de figuur."     → een gewone "Denkvraag" (class kijk blijft, het zinsbegin en het antwoord ook)
  "Leefwereld · …"                 → "Voorbeeld · …" (class leefwereld blijft)
  "Wat moet je kennen?" (kenregel) → weg onder de lesdoelen; de vaste zin staat in "Wat moet je kennen en kunnen?"

De andere scripts in _bron/ schrijven nog de oude namen. Draai dit script daarom als ALLERLAATSTE, na route.py.
Idempotent. Werkt op de cursussen, de tools en de remediëring. De classes in de HTML zijn niet veranderd."""
import pathlib, re

R = pathlib.Path(__file__).resolve().parents[2]
ZIN = ('<p class="basisregel">De basis ken je precies. Je hebt ze nodig om te kunnen uitleggen, tekenen en rekenen. '
       'Dat vraagt de toets ook.</p>')
CSS = ('<style id="benamingen">.kijk{border:1px solid #d5dbe1!important;border-left:1px solid #d5dbe1!important;border-radius:8px!important;padding:10px 14px!important;margin:12px 0 16px!important}'
       '.kijk>.kop{color:#64748b;font-weight:600;font-size:13px;margin-bottom:4px}.kijk>.kop::before{content:"💡 ";font-size:12px}'
       '.wjn>p:first-child{margin-top:0}.voorbeeld.leefwereld>.kop{font-weight:700;margin-bottom:4px}</style>')


def weet_je_nog(s):
    def om(m):
        kop, b, slot = m.groups()
        b = re.sub(r'<h2>(?:Voorkennis|Weet je nog\?)</h2>', '', b, count=1)
        b = b.replace('<!--opfris--><h3>Kort opgefrist</h3><!--/opfris-->', '')
        w = re.search(r'<!--wjn-->.*?<!--/wjn-->', b, re.S)
        vragen = ''
        if w:
            vragen = w.group(0).replace('<div class="kop">🔁 Weet je nog?</div>', '') + '\n<!--opfris--><h3>Kort opgefrist</h3><!--/opfris-->'
            b = b[:w.start()] + b[w.end():]
        return f'{kop}\n<h2>Weet je nog?</h2>\n{vragen}{b.strip()}\n{slot}'
    s = re.sub(r'(<section[^>]*id="voorkennis(?:_d\d+)?"[^>]*>)(.*?)(</section>)', om, s, flags=re.S)
    s = s.replace('<div class="kop">📐 Voorkennis</div>', '<div class="kop">📐 Dit moet je al kennen</div>')
    return s.replace('Controlevragen voorkennis</div>', 'Controlevragen</div>')


def cursus(s):
    s = weet_je_nog(s)
    s = re.sub(r'(<div class="idee"[^>]*>|<p>)<b[^>]*>Het idee\.</b>\s*', r'\1', s)
    s = s.replace('Lees het idee en het uitgewerkte voorbeeld', 'Lees de basis en het uitgewerkte voorbeeld')
    s = re.sub(r'<!--kenregel-->.*?<!--/kenregel-->', '', s, flags=re.S)
    s = s.replace('<div class="kop">De kern · ', '<div class="kop">De basis · ')
    s = s.replace('Dek de kaders Ken dit af', 'Dek de kaders “De basis” af').replace('Ken dit', 'De basis')
    s = re.sub(r'<p class="kijk-v"><b>(Kijk terug naar [^<]*)</b>', r'<div class="kop">Denkvraag</div><p class="kijk-v">\1', s)
    s = s.replace('<div class="kop">Leefwereld · ', '<div class="kop">Voorbeeld · ').replace('Toetsvraag bij Leefwereld (', 'Toetsvraag bij het voorbeeld (')
    # 5Wet nummert de voorbeelden met een script: niet twee keer "Voorbeeld"
    s = s.replace("(k.textContent?' · '+k.textContent:''); }", "(k.textContent?' · '+k.textContent.replace(/^Voorbeeld · /,''):''); }") if "'Voorbeeld '+HFST" in s else s
    # de vaste zin (niet waar de basis alleen herkennen is)
    s = s.replace(ZIN, '')
    s = re.sub(r'(<h2>Wat moet je kennen en kunnen\?</h2>\s*)(<div class="kader"><div class="kop">De basis · ken je precies)', lambda m: m.group(1) + ZIN + m.group(2), s)
    s = re.sub(r'<style id="benamingen">.*?</style>', '', s, flags=re.S)
    return s.replace('</head>', CSS + '</head>', 1)


def tool(s):
    s = s.replace('Ken dit', 'De basis')
    s = s.replace('Voorkennis: dit moet je al kennen', 'Kort opgefrist: dit moet je al kennen')
    # herhaal.py: eerst de vragen, dan de opfrissing
    m = re.search(r"(  if\(D\.vk\) h\+=[^\n]*\n)(  if\(D\.wjn&&D\.wjn\.length\) h\+=[^\n]*\n)", s)
    if m:
        s = s[:m.start()] + m.group(2) + m.group(1) + s[m.end():]
    s = s.replace("if(h&&anker) anker.insertAdjacentElement('afterend',blok);", "if(h&&anker) anker.insertAdjacentElement(vkVak?'beforebegin':'afterend',blok);")
    # tab over het zwaarteveld (elektrisch-veld.html, potentiaal.html) en chemie-zuren-zouten
    s = s.replace("tab:'Voorkennis: zwaarteveld', deel:'Voorkennis'", "tab:'Weet je nog? Zwaarteveld', deel:'Weet je nog?'")
    s = s.replace('tab Voorkennis)', 'tab Weet je nog?)').replace('Het zwaarteveld is je voorkennis.', 'Het zwaarteveld ken je al.')
    s = s.replace('>Voorkennis</span> · Samengevat', '>Weet je nog?</span> · Samengevat')
    s = s.replace('.vak.voork::before{content:"Voorkennis"', '.vak.voork::before{content:"Kort opgefrist"')
    # remediëring
    s = s.replace('uit een <i>De basis</i>-kader', 'uit een kader <i>De basis</i>')
    return s.replace('Leg ook de <b>Leefwereld</b>-situaties van dit hoofdstuk uit', 'Leg ook de <b>voorbeelden</b> uit het dagelijks leven van dit hoofdstuk uit')


if __name__ == '__main__':
    n = 0
    lijst = [f for f in sorted(R.glob('*.html')) if f.name not in ('zo-werkt-de-cursus.html', 'leerstofoverzichten.html', 'in-ontwerp.html', 'in-ontwerp-chemie.html')]
    for f in lijst + [R / '_bron/remediering/sjabloon.html']:
        s = f.read_text(encoding='utf-8')
        t = cursus(s) if f.name.startswith('cursus-') else tool(s)
        if t != s:
            f.write_text(t, encoding='utf-8'); n += 1
    print('benamingen:', n, "pagina's")
