"""Schrijflijnen in Word: van puntjes (.... of ……) naar volle lijnen van gewone underscores, tot aan de rechterrand.

  python3 schrijflijnen.py bestand.docx [...]     past de bestanden ter plaatse aan
Wordt ook door toc_bijwerken.py opgeroepen, vóór de paginanummers. Geen tabs, randen of tekenobjecten:
elke lijn is getypte tekst, zodat de leerkracht ze zelf kan inkorten, kopiëren of wissen.
Het aantal underscores volgt uit de vrije breedte (kader, cel, inspringing, tekst ervoor), in Arial.
"""
import sys, re, zipfile, shutil, os, functools
from lxml import etree
from PIL import ImageFont
NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'; W = '{%s}' % NS
PAD = '/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf'   # zelfde breedtes als Arial
@functools.lru_cache(None)
def font(vet): return ImageFont.truetype(PAD % ('Bold' if vet else 'Regular'), 1000)
def br(t, sz, vet=False): return font(vet).getlength(t) * sz / 1000   # pt
BLANCO = re.compile(r'\.{6,}|…{3,}')
def g(e, *pad):
    for p in pad:
        if e is None: return None
        e = e.find(W + p)
    return e
def getal(e, a, d=0):
    v = e.get(W + a) if e is not None else None
    return int(float(v)) if v not in (None, '') else d

def verwerk(docx):
    z = zipfile.ZipFile(docx); doc = etree.fromstring(z.read('word/document.xml')); body = doc.find(W + 'body')
    st = etree.fromstring(z.read('word/styles.xml')); nm = etree.fromstring(z.read('word/numbering.xml')) if 'word/numbering.xml' in z.namelist() else None
    dsz = getal(g(st, 'docDefaults', 'rPrDefault', 'rPr', 'sz'), 'val', 20) / 2
    abstr = {a.get(W + 'abstractNumId'): a for a in nm.findall(W + 'abstractNum')} if nm is not None else {}
    num = {n.get(W + 'numId'): abstr.get(g(n, 'abstractNumId').get(W + 'val')) for n in nm.findall(W + 'num')} if nm is not None else {}
    kids = list(body.iter(W + 'p')); sect = []; todo = []
    for p in kids:                                    # sectie van elke alinea: de eerstvolgende sectPr
        todo.append(p); s = g(p, 'pPr', 'sectPr')
        if s is not None: sect += [(q, s) for q in todo]; todo = []
    sect += [(q, body.find(W + 'sectPr')) for q in todo]
    n = 0
    for p, s in sect:
        ts = [x for x in p.iter(W + 't', W + 'br') if next(x.iterancestors(W + 'p')) is p]
        if not any(x.tag == W + 't' and BLANCO.search(x.text or '') for x in ts): continue
        # beschikbare breedte (pt)
        tc = next(p.iterancestors(W + 'tc'), None)
        if tc is not None:
            b = getal(g(tc, 'tcPr', 'tcW'), 'w'); mar = g(tc, 'tcPr', 'tcMar'); tm = g(next(tc.iterancestors(W + 'tbl')), 'tblPr', 'tblCellMar')
            for z_ in (('left', 'start'), ('right', 'end')):
                e = next((x for m in (mar, tm) if m is not None for q in z_ for x in [m.find(W + q)] if x is not None), None); b -= getal(e, 'w', 108)
        else:
            m = s.find(W + 'pgMar'); b = getal(s.find(W + 'pgSz'), 'w') - getal(m, 'left') - getal(m, 'right')
        ind = eigen = g(p, 'pPr', 'ind'); np = g(p, 'pPr', 'numPr')
        if (ind is None or not any(ind.get(W + q) for q in ('left', 'start'))) and np is not None:
            a = num.get(g(np, 'numId').get(W + 'val')); lv = g(np, 'ilvl').get(W + 'val')
            ind = next((g(l, 'pPr', 'ind') for l in a.findall(W + 'lvl') if l.get(W + 'ilvl') == lv), None)
        L = getal(ind, 'left', getal(ind, 'start')); R = getal(eigen, 'right', getal(ind, 'right', getal(ind, 'end'))); eerste = 0 if np is not None else getal(ind, 'firstLine') - getal(ind, 'hanging')
        breedte = (b - L - R) / 20 - 1                 # 1 pt speling: nooit een halve lijn op de volgende regel
        def stijl(t):
            r = next(t.iterancestors(W + 'r')); q = g(r, 'rPr'); return getal(g(q, 'sz'), 'val', dsz * 2) / 2, g(q, 'b') is not None
        regels = [[]]
        for x in ts:
            if x.tag == W + 'br': regels.append([])
            else: regels[-1].append(x)
        for ri, reg in enumerate(regels):
            heel = ''.join(x.text or '' for x in reg); lang = [m for m in BLANCO.finditer(heel) if len(m[0]) >= (11 if m[0][0] == '…' else 6)]
            vul = len(lang) == 1; pos = 0; x0 = eerste / 20 if ri == 0 else 0; i = -1
            for t in reg:
                sz, vet = stijl(t); uit = ''; eind = 0; oud = t.text or ''; i += 1
                for m in BLANCO.finditer(oud):
                    voor = oud[eind:m.start()]
                    isl = vul and pos + m.start() == lang[0].start()
                    if isl:
                        if voor.endswith('\xa0'): voor = voor[:-1] + ' '
                        # hoe ver staat de tekst ervoor op de laatste regel? (woord per woord afbreken)
                        x = x0; eerder = [(q.text or '', *stijl(q)) for q in reg[:reg.index(t)]] + [(oud[:m.start()].replace('\xa0', ' '), sz, vet)]
                        for tt, ss, vv in eerder:
                            for w in re.findall(r'\S+\s*|\s+', tt):
                                if x + br(w.rstrip(), ss, vv) > breedte: x = 0
                                x += br(w, ss, vv)
                        na = sum(br(q.text or '', *stijl(q)) for q in reg[reg.index(t) + 1:]) + br(oud[m.end():], sz, vet)
                        vrij = breedte - x - na
                        if vrij < .25 * breedte: vrij = breedte - na    # te weinig plaats: volle lijn op de volgende regel
                        k = int(vrij / br('_', sz, vet))
                    else: k = max(3, round(br(m[0], sz, vet) / br('_', sz, vet)))
                    uit += voor + '_' * k; eind = m.end(); n += 1
                pos += len(oud); t.text = uit + oud[eind:]
                if t.text != t.text.strip(): t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    if not n: return 0
    tmp = docx + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as u:
        for it in z.infolist(): u.writestr(it, etree.tostring(doc, xml_declaration=True, encoding='UTF-8', standalone=True) if it.filename == 'word/document.xml' else z.read(it.filename))
    z.close(); shutil.move(tmp, docx); return n
if __name__ == '__main__':
    for f in sys.argv[1:]: print(os.path.basename(f), verwerk(f), 'lijnen')
