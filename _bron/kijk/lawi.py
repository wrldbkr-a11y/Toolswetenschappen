# 5LaWi (Latijn-Wiskunde, leerplan III-NatS'-d, 1 lesuur per week) volgt dezelfde cursus als 5Wet.
# Dit script duidt aan wat niet voor 5LaWi is ("alleen 5Wet") en zet per hoofdstuk een regel 5LaWi in "Wat moet je kennen en kunnen?".
#  - lesdoelen (ook in "Kan je dit?"): attribuut data-enkel5wet; de tekst "alleen 5Wet" komt via CSS online en via extract.js in Word
#    (geen tekst in het lesdoel zelf, zodat remediëring en tools de lesdoelen ongewijzigd overnemen);
#  - delen: een label in de titel (zelfde vorm als "Uitbreiding · niet voor de toets");
#  - toetsplan 5LaWi: 6 toetsen (3 per semester), zie TOETS.
# Idempotent. Uitvoeren na helder.py:  python3 _bron/kijk/lawi.py
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

ALLES = 'Alles van dit hoofdstuk is voor jou.'
EXTRA = 'Wat "alleen 5Wet" heet, is voor jou extra: niet voor de toets, wel goede oefening voor het ingangsexamen.'
# pagina: (lesdoelen alleen 5Wet (index in id="lesdoelen"), delen alleen 5Wet, toets, regel)
LAWI = {
    'ladingen':       ([], [], 'Toets 1, samen met Krachten tussen ladingen.', ALLES),
    'coulomb':        ([], [], 'Toets 1, samen met Ladingen.', ALLES),
    'elektrisch-veld': ([], [], 'Toets 2, samen met Potentiaal.', ALLES),
    'potentiaal':     ([], [], 'Toets 2, samen met Elektrisch veld.', ALLES),
    'schakelingen':   ([], [], 'Toets 3.', ALLES),
    'magnetisme':     ([], [], 'Toets 4, samen met Kracht op een elektrische stroom.', ALLES),
    'lorentzkracht':  ([5, 7], [3], 'Toets 4, samen met Magnetische verschijnselen.',
                       'De gelijkstroommotor (deel 3) hoef je niet te kennen. ' + EXTRA),
    'inductie':       ([0, 2, 3, 4, 7, 8], [2, 4], 'Toets 5, een korte toets.',
                       'Jij kent inductie zonder rekenen: beweegt een magneet tegenover een spoel, dan ontstaat er een spanning. '
                       'Hoe sneller de beweging en hoe sterker het veld, hoe groter de spanning. Toepassingen: wervelstromen, transformator. ' + EXTRA),
    'atoommodel':     ([3, 4, 5, 6], [2, 3, 4], 'Toets 6, samen met Verval van kernen en Radioactiviteit in de maatschappij.',
                       'Jij kent deel 1: de bouw van het atoom en de atomaire eenheden. ' + EXTRA),
    'kernverval':     ([], [], 'Toets 6, samen met Het atoommodel (deel 1) en Radioactiviteit in de maatschappij.',
                       'De halveringstijd gebruik je met een grafiek of door telkens te halveren. ' + ALLES.replace('Alles', 'De rest')),
    'radioactiviteit': ([], [], 'Toets 6, samen met Het atoommodel (deel 1) en Verval van kernen.', ALLES),
}
LABEL = ('<span class="enkel5wet" style="display:inline-block;font-size:.72em;font-weight:700;color:#475569;border:1px solid #94a3b8;'
         'border-radius:6px;padding:1px 7px;margin-left:8px;vertical-align:middle">alleen 5Wet</span>')
CSS = ('<style id="lawi-css">li[data-enkel5wet]::after{content:"alleen 5Wet";display:inline-block;font-size:.72em;font-weight:700;color:#475569;'
       'border:1px solid #94a3b8;border-radius:6px;padding:0 6px;margin-left:6px;vertical-align:middle;white-space:nowrap}'
       '.lawi{border-left:3px solid #94a3b8;padding:.2rem 0 .2rem .7rem;margin:.8rem 0}</style>')


def schoon(s):
    s = re.sub(r'<!--lawi-->.*?<!--/lawi-->', '', s, flags=re.S)
    s = s.replace(LABEL, '').replace(CSS, '')
    return re.sub(r'<li data-enkel5wet>', '<li>', s)


def markeer_li(sec, idx):
    n = [-1]
    def f(m):
        n[0] += 1
        return '<li data-enkel5wet>' if n[0] in idx else m.group(0)
    return re.sub(r'<li>', f, sec)


def verwerk(pag, doelen, delen, toets, regel):
    pad = os.path.join(R, f'cursus-{pag}.html')
    s = schoon(open(pad, encoding='utf-8').read())
    if doelen:
        for sid, cls in (('lesdoelen', 'doelen'), ('samenvatting', 'kunnen')):
            m = re.search(r'(<section class="blok" id="%s"[^>]*>)(.*?)(</section>)' % sid, s, re.S)
            assert m, (pag, sid)
            u = re.search(r'<ul class="%s">.*?</ul>' % cls, m.group(2), re.S)
            assert u, (pag, cls)
            nieuw = m.group(2)[:u.start()] + markeer_li(u.group(0), set(doelen)) + m.group(2)[u.end():]
            s = s[:m.start(2)] + nieuw + s[m.end(2):]
    for d in delen:
        m = re.search(r'(<section class="blok" id="deel%d"[^>]*>\s*<h2>.*?)(</h2>)' % d, s, re.S)
        assert m, (pag, d)
        s = s[:m.end(1)] + LABEL + s[m.end(1):]
    m = re.search(r'(<section class="blok" id="samenvatting"[^>]*>.*?<!--/kern--></div>)', s, re.S)
    assert m, (pag, 'kern')
    s = s[:m.end(1)] + f'<!--lawi--><p class="lawi"><b>5LaWi</b> · {toets} {regel}</p><!--/lawi-->' + s[m.end(1):]
    s = s.replace('<style id="leesbaar">', CSS + '<style id="leesbaar">', 1) if '<style id="leesbaar">' in s else s.replace('</head>', CSS + '</head>', 1)   # lettertype.py houdt zijn stijl als laatste
    open(pad, 'w', encoding='utf-8').write(s)
    return len(doelen), len(delen)


if __name__ == '__main__':
    for pag, v in LAWI.items():
        print(pag, 'lesdoelen/delen alleen 5Wet:', verwerk(pag, *v))
