"""Heldere cursus: de leerling ziet wat hij precies moet kennen, wat hij moet kunnen en hoe hij studeert.

1. Test jezelf krijgt een eigen label (niet meer "Denkvraag"): het checkmoment voor het lesdoel, zo vraagt de toets.
2. Onder de eerste lijst lesdoelen: één vaste regel "Wat moet je kennen?".
3. De samenvatting onderaan wordt "Wat moet je kennen en kunnen?": de kern (definities en formules precies kennen),
   de lesdoelen als checklist, wat niet voor de toets is (Uitbreiding) en drie regels "Zo studeer je".
Idempotent. Draai na de cursusbouw (na leefwereld.py e.a.), vóór lettertype.py."""
import pathlib, re

REPO = pathlib.Path(__file__).resolve().parents[2]

STIJL = '''<!--helderstijl--><style>
.denk.testjezelf>.vraag{border:1px solid #cbd5e1;border-left:4px solid #334155;background:#fff}
.denk.testjezelf .vraag .kop{color:#1e293b!important;font-weight:800!important;font-size:14px!important}
.denk.testjezelf .vraag .kop::before{content:"✓ "!important}
.kenregel{border:1px solid #e2e8f0;border-radius:8px;padding:8px 12px;margin:12px 0 4px;font-size:.95em;background:#fff}
ul.kunnen{list-style:none;padding-left:0}
ul.kunnen li{margin:4px 0;padding-left:1.6em;text-indent:-1.6em}
</style><!--/helderstijl-->'''

REGEL = ('<!--kenregel--><p class="kenregel"><b>Wat moet je kennen?</b> Wat in een kader <b>Ken dit</b> staat, ken je precies. '
         '<b>Test jezelf</b>, <b>Leefwereld</b> en de oefeningen tonen hoe de toets vraagt. De rest lees je om te begrijpen: '
         'je moet het kunnen uitleggen, niet van buiten kennen. Een deel met <b>Uitbreiding</b> komt niet op de toets. '
         'Onderaan het hoofdstuk staat alles op een rij.</p><!--/kenregel-->')


def test_jezelf(s):
    # <div class="denk" …><div class="vraag"><div class="kop">Denkvraag</div><p><b>Test jezelf.</b> …
    pat = re.compile(r'<div class="denk"( data-vrij="[^"]*")?>(\s*<div class="vraag"><div class="kop">)Denkvraag(</div><p>)<b>Test jezelf\.</b>\s*')
    return pat.sub(lambda m: f'<div class="denk testjezelf"{m.group(1) or ""}>{m.group(2)}Test jezelf{m.group(3)}', s)


def kenregel(s):
    s = re.sub(r'<!--kenregel-->.*?<!--/kenregel-->', '', s, flags=re.S)
    m = re.search(r'<section[^>]*id="lesdoelen"[^>]*>.*?</ul>', s, re.S)
    if not m:
        return s
    return s[:m.end()] + REGEL + s[m.end():]


def kunnen_lijst(s):
    items = []
    for m in re.finditer(r'<section[^>]*id="lesdoelen(?:_d\d+)?"[^>]*>.*?<ul class="doelen"[^>]*>(.*?)</ul>', s, re.S):
        for li in re.findall(r'<li[^>]*>(.*?)</li>', m.group(1), re.S):
            t = re.sub(r'<button[^>]*>.*?</button>', '', li, flags=re.S).strip().rstrip(';.').strip()
            if t:
                items.append(t)
    return items


def uitbreidingen(s):
    return [re.sub('<[^>]+>', '', t).strip() for t in re.findall(r'<h[23][^>]*>([^<]*)<span class="uitbr', s)]


def slot(s):
    m = re.search(r'(<section class="blok" id="samenvatting"[^>]*>)(.*?)(</section>)', s, re.S)
    if not m:
        return s
    binnen = m.group(2)
    k = re.search(r'<!--kern-->(.*?)<!--/kern-->', binnen, re.S)
    if k:
        kern = k.group(1)
    else:
        kk = re.search(r'<div class="kader"><div class="kop">Samenvatting</div>(.*)</div>\s*$', binnen.strip(), re.S)
        if not kk:
            print('  geen samenvatting-kader:', m.group(0)[:80]); return s
        kern = kk.group(1)
    doelen = kunnen_lijst(s)
    uitbr = uitbreidingen(s)
    h = ['<h2>Wat moet je kennen en kunnen?</h2>',
         '<div class="kader"><div class="kop">De kern · ' + ('herkennen' if 'niet van buiten' in kern else 'ken je precies') + '</div><!--kern-->' + kern + '<!--/kern--></div>']
    if doelen:
        h.append('<h3>Kan je dit?</h3><p>Vink af wat je kan zonder in je cursus te kijken.</p>')
        h.append('<ul class="kunnen">' + ''.join(f'<li>☐ Ik kan {d}.</li>' for d in doelen) + '</ul>')
    if uitbr:
        h.append('<h3>Niet voor de toets</h3><p>' + ', '.join(uitbr) + ' (Uitbreiding).</p>')
    h.append('<h3>Zo studeer je</h3><ol>'
             '<li>Dek de kaders Ken dit af en zeg ze op.</li>'
             '<li>Maak Test jezelf en enkele oefeningen opnieuw, zonder te kijken. Verbeter met de oplossingen online.</li>'
             '<li>Lukt een lesdoel nog niet? Oefen het in de tool en met de remediëring.</li></ol>')
    return s[:m.start()] + m.group(1) + '\n' + '\n'.join(h) + '\n' + m.group(3) + s[m.end():]


JS = """<!--helderjs--><script>
document.querySelectorAll('.denk.testjezelf .onder button').forEach(function(b){
  var red = b.closest('.denk').querySelector('.redenering'); if (!red) return;
  b.textContent = 'Toon de antwoorden';
  b.onclick = function(){ red.hidden = !red.hidden; b.textContent = red.hidden ? 'Toon de antwoorden' : 'Verberg de antwoorden'; };
});
</script><!--/helderjs-->"""


def js(s):
    s = re.sub(r'<!--helderjs-->.*?<!--/helderjs-->', '', s, flags=re.S)
    i = s.rfind('</body>')
    return s[:i] + JS + s[i:] if i >= 0 else s


def stijl(s):
    if '<!--helderstijl-->' in s:
        return re.sub(r'<!--helderstijl-->.*?<!--/helderstijl-->', lambda m: STIJL, s, count=1, flags=re.S)
    return s.replace('</head>', STIJL + '</head>', 1)


if __name__ == '__main__':
    n = 0
    for f in sorted(REPO.glob('cursus-*.html')):
        if f.name == 'cursus-toelatingsexamen.html':
            continue
        s = f.read_text(encoding='utf-8')
        t = js(stijl(slot(kenregel(test_jezelf(s)))))
        if t != s:
            f.write_text(t, encoding='utf-8'); n += 1
    print('helder:', n, 'pagina\'s')
