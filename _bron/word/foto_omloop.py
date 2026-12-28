"""Echte foto's in Word: rechts naast de tekst, in een tekstvak met een vaste grootte (foto + bijschrift), tekstomloop vierkant.

  python3 foto_omloop.py bestand.docx [...]      past de bestanden ter plaatse aan (mag opnieuw draaien)
Wordt door toc_bijwerken.py opgeroepen, vóór de schrijflijnen. Een foto vervangen: rechtsklik op de foto > Afbeelding wijzigen,
of de foto wissen en een andere in het vak plakken. Het vak houdt zijn grootte, dus de tekst eromheen verspringt niet.
Schrijflijnen naast de foto krijgen een rechterinspringing; een tabel, figuur of nieuwe oefening begint pas onder de foto.
"""
import sys, re, zipfile, shutil, os, copy
from lxml import etree
from schrijflijnen import br, BLANCO, g, getal
N = dict(w='http://schemas.openxmlformats.org/wordprocessingml/2006/main', wp='http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
         a='http://schemas.openxmlformats.org/drawingml/2006/main', wps='http://schemas.microsoft.com/office/word/2010/wordprocessingShape', mc='http://schemas.openxmlformats.org/markup-compatibility/2006')
W = '{%s}' % N['w']; CM = 360000; PT = 12700
BR_CM, TUSSEN, MAXH = 6.2, .45, 4.6          # breedte van het vak, afstand tot de tekst, hoogste foto (cm)
def tekst(p): return ''.join(p.itertext(W + 't'))
def el(xml): return etree.fromstring('<r ' + ' '.join(f'xmlns:{k}="{v}"' for k, v in N.items()) + '>' + xml + '</r>')[0]
def regels(p, breedte, sz): return max(1, -(-br(tekst(p), sz) * 1.04 // breedte))
def isfoto(p): return p is not None and p.tag == W + 'p' and p.find('.//wp:inline/wp:docPr[@name="foto"]', N) is not None
def groot(p):                                      # figuur (geen icoontje van een paar mm)
    return any(int(e.get('cy')) > .9 * CM for e in p.findall('.//wp:extent', N))
def stop(b, eerst):                                # hier begint iets dat niet naast de foto mag staan
    st = g(b, 'pPr', 'pStyle') if b.tag == W + 'p' else None
    return b.tag != W + 'p' or g(b, 'pPr', 'sectPr') is not None or (b is not eerst and (groot(b) or (st is not None and 'Heading' in st.get(W + 'val', '')) or re.match(r'Oefening [A-Z]?\d+ ·', tekst(b)) is not None))
def hoog(b, smal):
    t = tekst(b); sp = g(b, 'pPr', 'spacing'); nr = max(len(BLANCO.findall(t)), regels(b, smal - (18 if g(b, 'pPr', 'numPr') is not None else 0), 10) if not BLANCO.search(t) else 1)
    return nr * 11.5 * getal(sp, 'line', 324) / 240 + (getal(sp, 'before') + getal(sp, 'after')) / 20
def wis(): return el('<w:p><w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr><w:r><w:rPr><w:sz w:val="2"/></w:rPr><w:br w:type="textWrapping" w:clear="all"/></w:r></w:p>')

def vak(n, fotos, hoogte, BR_CM):
    """fotos = [(alinea met foto, bijschrift)] -> run met verankerd tekstvak"""
    b = int(BR_CM * CM)
    r = el(f'''<w:r><mc:AlternateContent><mc:Choice Requires="wps"><w:drawing><wp:anchor distT="0" distB="{int(.15*CM)}" distL="{int(TUSSEN*CM)}" distR="0" simplePos="0" relativeHeight="{2000+n}" behindDoc="0" locked="0" layoutInCell="1" allowOverlap="0">
<wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="column"><wp:align>right</wp:align></wp:positionH><wp:positionV relativeFrom="paragraph"><wp:posOffset>{int(.1*CM)}</wp:posOffset></wp:positionV>
<wp:extent cx="{b}" cy="{hoogte}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapSquare wrapText="bothSides"/><wp:docPr id="{800000+n}" name="fotovak {n}"/><wp:cNvGraphicFramePr/>
<a:graphic><a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingShape"><wps:wsp><wps:cNvSpPr txBox="1"/><wps:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{b}" cy="{hoogte}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></wps:spPr>
<wps:txbx><w:txbxContent/></wps:txbx><wps:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t"><a:noAutofit/></wps:bodyPr></wps:wsp></a:graphicData></a:graphic></wp:anchor></w:drawing></mc:Choice></mc:AlternateContent></w:r>''')
    c = r.find('.//w:txbxContent', N)
    for f, cap in fotos:
        for p, na in ((f, 50), (cap, 0)):
            if p is None: continue
            q = p.find(W + 'pPr')
            if q is not None: p.remove(q)
            p.insert(0, el(f'<w:pPr><w:spacing w:before="0" w:after="{na}" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/></w:pPr>')); c.append(p)
    return r

def verwerk(docx):
    z = zipfile.ZipFile(docx); doc = etree.fromstring(z.read('word/document.xml')); n = 0
    for p in [p for p in doc.iter(W + 'p') if isfoto(p)]:
        if p.getparent() is None or next(p.iterancestors(W + 'txbxContent'), None) is not None: continue
        ouder = p.getparent(); fotos = []; q = p
        while isfoto(q):                              # twee foto's na elkaar: samen in één vak
            cap = q.getnext(); volg = cap.getnext(); fotos.append((q, cap)); q = volg
        n += 1
        # beginpunt: de eerste zin van de opgave (na de titel), of de alinea vlak ervoor
        a = p.getprevious(); eerst = titel = None
        for _ in range(8):
            if a is None or a.tag != W + 'p' or groot(a) or 'Heading' in (g(a, 'pPr', 'pStyle').get(W + 'val', '') if g(a, 'pPr', 'pStyle') is not None else '') or a.find('.//w:br[@w:clear]', N) is not None: break
            t = tekst(a)
            if t:
                if re.match(r'Oefening [A-Z]?\d+ ·', t): titel = a; break
                eerst = a
                if not re.search(r'[.!?:]\s*$', t): eerst = a.getnext(); break      # tussenkop
            a = a.getprevious()
        if eerst is None or isfoto(eerst): eerst = None
        tc = next(p.iterancestors(W + 'tc'), None)
        vol = (getal(g(tc, 'tcPr', 'tcW'), 'w') - 320) / 20 if tc is not None else 481.0   # vrije breedte in pt
        b = titel if titel is not None else eerst if eerst is not None else q; som = 0; t0 = b
        while b is not None and som < 170 and (isfoto(b) or any(b is c for _, c in fotos) or not stop(b, t0)): som += 0 if isfoto(b) or any(b is c for _, c in fotos) else hoog(b, 300); b = b.getnext()
        mh = 3.4 if len(fotos) > 1 else min(MAXH, max(3.3, som / 28.35 - 1.1)); H = 0; vb = 4.4      # staande foto: een smaller vak
        for f, _ in fotos: e = f.find('.//wp:inline/wp:extent', N); vb = max(vb, min(BR_CM, mh * int(e.get('cx')) / int(e.get('cy'))))
        smal = vol - (vb + TUSSEN) * 28.35
        for f, cap in fotos:
            e = f.find('.//wp:inline/wp:extent', N); cx, cy = int(e.get('cx')), int(e.get('cy')); k = min(BR_CM * CM / cx, mh * CM / cy)
            nx, ny = int(cx * k), int(cy * k); e.set('cx', str(nx)); e.set('cy', str(ny)); x = f.find('.//a:xfrm/a:ext', N); x.set('cx', str(nx)); x.set('cy', str(ny))
            for r in cap.iter(W + 'rPr'):
                for s in ('sz', 'szCs'):
                    v = r.find(W + s)
                    if v is not None: v.set(W + 'val', '15')
            H += ny + int((2.5 + 9.6 * (regels(cap, vb * 28.35 - 4, 7.5)) + 4) * PT)
        for f, cap in fotos: ouder.remove(f); ouder.remove(cap)
        if eerst is None:                             # geen zin ervoor: de eerstvolgende gewone alinea
            eerst = q if q is not None and q.tag == W + 'p' and tekst(q) and not groot(q) and not BLANCO.search(tekst(q)) else None
            if eerst is None:
                eerst = el('<w:p><w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr></w:p>'); (q.addprevious(eerst) if q is not None else ouder.append(eerst))
        if titel is not None: eerst = titel
        i = 1 if eerst.find(W + 'pPr') is not None else 0
        eerst.insert(i, vak(n, fotos, H, vb))
        # wat past ernaast?
        rest = H / PT + 6; b = eerst; laatste = eerst
        while b is not None and rest > -30:
            if stop(b, eerst) or (rest <= 0 and not BLANCO.search(tekst(b))): break      # een schrijflijn vlak onder de foto ook korter: schatting kan 1 regel afwijken
            t = tekst(b); lijn = BLANCO.search(t); sp = g(b, 'pPr', 'spacing'); np = g(b, 'pPr', 'numPr') is not None
            if lijn:
                pr = b.find(W + 'pPr')
                if pr is None: pr = etree.SubElement(b, W + 'pPr'); b.insert(0, pr)
                ind = pr.find(W + 'ind')
                if ind is None:
                    ind = etree.Element(W + 'ind'); later = [x for x in pr if etree.QName(x).localname in ('contextualSpacing', 'mirrorIndents', 'jc', 'textDirection', 'textAlignment', 'outlineLvl', 'rPr', 'sectPr')]
                    later[0].addprevious(ind) if later else pr.append(ind)
                ind.set(W + 'right', str(int((vb + TUSSEN) * 567)))
                nr = 1 + len(b.findall('.//w:br', N)) if len(BLANCO.findall(t)) >= 1 else 1
                nr = max(nr, len(BLANCO.findall(t)))
            else: nr = regels(b, smal - (18 if np else 0), 10)
            rest -= nr * 11.5 * getal(sp, 'line', 324) / 240 + (getal(sp, 'before') + getal(sp, 'after')) / 20; laatste = b; b = b.getnext()
        if b is None or stop(b, eerst): laatste.addnext(wis())      # midden in een oefening loopt de tekst gewoon door
        x = eerst           # alles naast de foto blijft samen op een pagina
        while x is not None:
            pr = x.find(W + 'pPr')
            if pr is None: pr = etree.Element(W + 'pPr'); x.insert(0, pr)
            if pr.find(W + 'keepNext') is None: pr.insert(1 if pr.find(W + 'pStyle') is not None else 0, etree.Element(W + 'keepNext'))
            if x is laatste: break
            x = x.getnext()
    if n:
        tmp = docx + '.tmp'
        with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as u:
            for it in z.infolist(): u.writestr(it, etree.tostring(doc, xml_declaration=True, encoding='UTF-8', standalone=True) if it.filename == 'word/document.xml' else z.read(it.filename))
        z.close(); shutil.move(tmp, docx)
    return n
if __name__ == '__main__':
    for f in sys.argv[1:]: print(os.path.basename(f), verwerk(f), "foto's naast de tekst")
