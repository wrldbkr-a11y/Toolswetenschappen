# Cursus fysica 3NW · Thema 2 Krachten · hoofdstuk 1 (rekenen), 3 (zwaartekracht), 5 (wrijving) en 6 (veerkracht), nieuw formaat.
# Gebruik:  cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/nw3_krachten2.py
# Hergebruikt figuren, tekenoefeningen en teksten uit de 3ASO-cursus (aso_krachten.py / aso_veer.py), met de NW-tools als link.
import re, sys
B_ = '/home/claude/toolswetenschappen/_bron/cursus/'
sys.path.insert(0, '/home/claude/cursus')
import bouw as BM
BM.FOOTER = 'Cursus fysica — gemaakt voor klasgebruik, bij de tools op Leerplek wetenschappen.'

a = {'__name__': 'aso'}
src = open(B_ + 'aso_krachten.py', encoding='utf-8').read()
exec(src.split("exec(open('/home/claude/toolswetenschappen/_bron/cursus/aso_extra.py'")[0], a)
exec(open(B_ + 'rekenen_meet.py', encoding='utf-8').read(), a)
NW = lambda s: s.replace('krachten-3aso.html', 'krachten.html').replace('rekenen-fysica-3aso.html', 'rekenen-fysica.html')
blok, oef, kader, tool, denk, figuur = a['blok'], a['oef'], a['kader'], a['tool'], a['denk'], a['figuur']
EDI_CSS, edi, W = a['EDI_CSS'], a['edi'], a['wisbord']
svg, t, pijl, punt, label, rooster, doos, sub, LET = a['svg'], a['t'], a['pijl'], a['punt'], a['label'], a['rooster'], a['doos'], a['sub'], a['LET']
INK, PAARS, G, ORANJE, B, R, HK, oef_fig = a['INK'], a['PAARS'], a['G'], a['ORANJE'], a['B'], a['R'], a['HK'], a['oef_fig']
AANPAK_SCHEMA = 'maak een schets met alle krachten op het voorwerp. Kies dan de formule (F<sub>z</sub> = m · g, F<sub>w,s,max</sub> = μ<sub>s</sub> · F<sub>N</sub>, F<sub>v</sub> = k · Δl) en reken met eenheden.'
AANPAK_LEES = 'het voorwerp, de gegevens met hun eenheid'
exec(open(B_ + 'nieuw_formaat.py', encoding='utf-8').read())
FW = 'F<sub>w,s</sub>'; FWM = 'F<sub>w,s,max</sub>'; FWD = 'F<sub>w,d</sub>'; MU = 'μ<sub>s</sub>'

# ------------------------------------------------------------------ figuren (nieuw voor NW)
def mini(titel, punten, xl, yl, x0=0):
    """kleine schetsgrafiek zonder getallen"""
    o = f'<g transform="translate({x0},0)">' + pijl(30, 150, 180, 150, INK) + pijl(30, 150, 30, 20, INK)
    o += t(176, 168, xl, INK, 'end', 12, 600) + t(36, 22, yl, INK, 'start', 12, 600) + t(105, 192, titel, INK, 'middle', 13, 700)
    o += '<polyline points="' + ' '.join(f'{30+x*1.4:.0f},{150-y*1.2:.0f}' for x, y in punten) + f'" fill="none" stroke="{B}" stroke-width="3.5"/></g>'
    return o
fig_graf = svg(mini('F<tspan dy="4" font-size="10">z</tspan><tspan dy="-4"> en m (g vast)</tspan>', [(0, 0), (100, 100)], 'm', 'Fz')
               + mini('F<tspan dy="4" font-size="10">z</tspan><tspan dy="-4"> en g (m vast)</tspan>', [(0, 0), (100, 75)], 'g', 'Fz', 210)
               + mini('m en g', [(0, 60), (100, 60)], 'g', 'm', 420), 620, 205)

def kist(opl=False, schuift=False, duw=3, wr=None, m_hok=4):
    """kist op de vloer, je duwt naar rechts met duw hokjes; opl: F_w (links, op het contactvlak), F_z, F_N"""
    w, h = 600, 340
    o = rooster(w, h) + f'<rect x="0" y="180" width="{w}" height="160" fill="#d6d3d1" opacity=".55"/>' + doos(250, 110, 100, 70, '#e7c9a9', '#7c2d12')
    o += punt(300, 145, INK, 4) + punt(250, 128, INK, 4) + punt(300, 180, INK, 4)
    o += pijl(250, 128, 250 + duw * HK, 128, B) + label(240, 124, 'F', 'duw', B, 'end')   # je duwt op de linkerkant van de kist
    if opl:
        n = duw if wr is None else wr
        o += pijl(300, 180, 300 - n * HK, 180, R) + label(300 - n * HK - 2, 202, 'F', 'w,d' if schuift else 'w,s', R, 'end')
        o += pijl(300, 145, 300, 145 + m_hok * HK, PAARS) + label(306, 145 + m_hok * HK, 'F', 'z', PAARS)
        o += pijl(286, 180, 286, 180 - m_hok * HK, G) + label(278, 180 - m_hok * HK + 14, 'F', 'N', G, 'end')
    return svg(o, w, h)

def wgraf():
    """wrijvingskracht in functie van de trekkracht: stijgt tot F_w,s,max, valt dan terug tot F_w,d"""
    o = '<rect width="600" height="250" fill="#fff"/>' + pijl(60, 210, 560, 210, INK) + pijl(60, 210, 60, 20, INK)
    o += t(556, 232, 'trekkracht F', INK, 'end', 13) + t(66, 24, 'wrijvingskracht', INK, 'start', 13)
    o += f'<polyline points="60,210 300,70" fill="none" stroke="{R}" stroke-width="3.5"/><polyline points="300,70 310,110 540,110" fill="none" stroke="{R}" stroke-width="3.5"/>'
    o += f'<line x1="60" y1="70" x2="300" y2="70" stroke="#94a3b8" stroke-dasharray="5 4"/><line x1="300" y1="70" x2="300" y2="210" stroke="#94a3b8" stroke-dasharray="5 4"/>'
    o += t(54, 74, FWM.replace('<sub>', '').replace('</sub>', ''), R, 'end', 12) + t(54, 114, 'Fw,d', R, 'end', 12)
    o += t(180, 196, 'kist staat stil: statisch', INK, 'middle', 13, 600) + t(430, 196, 'kist schuift: dynamisch', INK, 'middle', 13, 600)
    return svg(o, 600, 250)


def ttabel4(kop, rijen):
    h = '<table class="vb grid"><tr>' + ''.join(f'<th>{k}</th>' for k in kop) + '</tr>'
    return h + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rijen) + '</table>'
def f_rollen():
    w, h = 600, 232; o = '<rect width="600" height="232" fill="#fff"/>'
    for cx, titel, rolt in ((150, 'het wiel rolt', True), (450, 'het wiel blokkeert', False)):
        o += f'<rect x="{cx-130}" y="160" width="260" height="14" fill="#a8a29e"/>'
        o += f'<circle cx="{cx}" cy="110" r="50" fill="#f1f5f9" stroke="#334155" stroke-width="6"/><circle cx="{cx}" cy="110" r="5" fill="#334155"/>'
        o += t(cx, 30, titel, INK, 'middle', 14, 700)
        if rolt:
            o += f'<path d="M{cx},70 a40,40 0 0,1 40,40" fill="none" stroke="#2563eb" stroke-width="2.5" marker-end="url(#pk)"/>'
            o += f'<circle cx="{cx}" cy="160" r="5" fill="#059669"/>' + t(cx, 196, 'het contactpunt staat even stil:', '#059669', 'middle', 12, 600) + t(cx, 214, 'statische wrijving (grip)', '#059669', 'middle', 12, 600)
        else:
            o += f'<path d="M{cx-120},163 L{cx-4},163" stroke="#111" stroke-width="4" stroke-dasharray="2 3"/>' + t(cx - 60, 152, 'glijspoor', '#111', 'middle', 11, 600)
            o += t(cx, 196, 'de band schuift over de weg:', '#dc2626', 'middle', 12, 600) + t(cx, 214, 'dynamische wrijving (kleiner)', '#dc2626', 'middle', 12, 600)
    o = '<defs><marker id="pk" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8z" fill="#2563eb"/></marker></defs>' + o
    return svg(o, w, h)
# ------------------------------------------------------------------ delen
d1 = NW(a['h1'])
d2 = NW(a['h4a'])
d3 = NW(a['h4b']) + '''<table style="border-collapse:collapse;margin:8px 0 12px;font-size:15px" cellpadding="5" border="1" bordercolor="#cbd5e1"><tr><th>hemellichaam</th><th>g (N/kg)</th></tr>
<tr><td>aarde</td><td>9,81</td></tr><tr><td>maan</td><td>1,62</td></tr><tr><td>Mars</td><td>3,71</td></tr><tr><td>Jupiter</td><td>24,8</td></tr></table>
<p><b>Grafieken.</b> F<sub>z</sub> en m zijn <b>recht evenredig</b>: een rechte door de oorsprong. Hetzelfde voor F<sub>z</sub> en g. De massa hangt niet af van g: een horizontale lijn.</p>''' + \
    figuur(fig_graf, 'Links: dubbele massa, dubbele zwaartekracht. Midden: dubbele g, dubbele zwaartekracht. Rechts: de massa blijft gelijk, waar je ook bent.')
d4 = kader('Definities', '''<p><b>Massa m</b> (kg): hoeveel stof een voorwerp bevat. Ze is overal even groot.</p>
<p><b>Gewicht F<sub>G</sub></b> (N): de kracht die een voorwerp uitoefent op zijn steun of zijn ophangpunt.</p>
<p><b>Gewichtloosheid</b>: er is geen steun en geen ophangpunt: F<sub>G</sub> = 0. De zwaartekracht werkt nog wel.</p>''') + \
'''<p>Een astronaut in het ISS en een springer op een trampoline in de lucht zijn <b>gewichtloos</b>. Ze vallen samen met alles rond hen, ook de vloer: er is geen steun. De zwaartekracht werkt wel: zonder zwaartekracht zou het ISS rechtdoor de ruimte in vliegen.</p>''' + \
LET + 'Op een weegschaal lees je een massa in kg af, maar de weegschaal meet je <b>gewicht</b>: de kracht die je op de weegschaal uitoefent. Spring je op de weegschaal, dan geeft ze even meer aan.</div>'
_h4c = NW(a['h4c'])
d5 = _h4c[_h4c.index('<p>Een <b>normaalkracht'):]
d6 = kader('Definities', f'''<p><b>Wrijvingskracht</b>: de kracht die de beweging van een voorwerp tegenwerkt. Ze werkt op het voorwerp, in het contactvlak, evenwijdig met de ondergrond.</p>
<p><b>Statische wrijvingskracht {FW}</b>: zorgt dat een voorwerp in rust niet begint te bewegen. Ze is even groot als je duwkracht, tot een maximum: <b>{FWM}</b>.</p>
<p><b>Dynamische wrijvingskracht {FWD}</b>: werkt als het voorwerp over de ondergrond schuift. Ze is kleiner dan {FWM}.</p>''') + \
    figuur(wgraf(), 'Je trekt steeds harder. Eerst groeit de statische wrijving mee. Boven het maximum schuift de kist en is de wrijving kleiner.') + \
    f'''<p>Daarom is een kast moeilijk <b>in beweging</b> te krijgen, en gaat het daarna makkelijker.</p>
<p><b>Statisch of dynamisch?</b> Beweegt het contactvlak niet tegenover de ondergrond, dan is het statisch. Een rollend wiel en de voet van een stappende persoon raken de grond telkens op één plaats zonder te schuiven: statisch. Schuift het oppervlak, dan is het dynamisch.</p>
<p><b>ABS</b>: blokkeren de wielen bij hard remmen, dan schuiven de banden (dynamisch: minder wrijving, en je kan niet sturen). ABS laat de remmen telkens even los, zodat de wielen blijven draaien: statische wrijving, die groter is. <b>Aquaplaning</b>: een laagje water tussen band en weg maakt de wrijving bijna nul; de auto glijdt.</p>''' + \
    tool('krachten.html#wr1', 'Trek aan de kist in de tool') + tool('krachten.html#wr3', 'ABS en aquaplaning in de tool')
d7 = kader('Formule', f'''<p class="formule">{FWM} = {MU} · F<sub>N</sub></p>
<p>{MU} = <b>statische wrijvingscoëfficiënt</b> (geen eenheid). Hij hangt af van de twee oppervlakken: rubber op droog asfalt ≈ 0,9, rubber op nat asfalt ≈ 0,5, ijzer op ijs ≈ 0,03.</p>
<p>Omvormen: <b>{MU} = {FWM} / F<sub>N</sub></b> en <b>F<sub>N</sub> = {FWM} / {MU}</b>.</p>''') + \
    f'''<p>In woorden: hoe groter de normaalkracht, hoe groter de maximale statische wrijvingskracht (recht evenredig). Een volle kast oefent een grotere kracht uit op de vloer, dus moet je harder duwen. Op een horizontale vloer is F<sub>N</sub> = F<sub>z</sub> = m · g.</p>''' + \
    tool('krachten.html#wr2', 'Verander de normaalkracht en de oppervlakken in de tool') + \
    '<h3>Rollen, remmen en glijden</h3>' + figuur(f_rollen(), 'Links rolt het wiel: het stukje band dat de weg raakt, schuift niet. Rechts blokkeert het wiel bij hard remmen: de band schuift over de weg.') + \
    kader('Rolweerstand en schuifwrijving', '<p><b>Rollen</b>: een wiel en een band vervormen een beetje. Dat geeft een kleine tegenwerkende kracht: de <b>rolweerstand</b>. Ze is veel kleiner dan de schuifwrijving. Daarom rolt een fiets lang uit.</p><p><b>Schuiven</b>: blokkeert het wiel, dan schuift de band over de weg. Dan werkt de <b>schuifwrijving</b>: de dynamische wrijving, en die is kleiner dan ' + FWM + '.</p>') + \
    '''<p><b>Wanneer heb je grip nodig?</b> Rijd je even snel rechtdoor, dan heb je bijna geen wrijving nodig: alleen de rolweerstand werkt. Grip heb je nodig om je beweging te <b>veranderen</b>: vertrekken, remmen en sturen. Dan moet de wrijving tussen band en weg een kracht leveren. Is de nodige kracht groter dan ''' + FWM + ''', dan gaat het wiel schuiven: je glijdt.</p>''' + \
    ttabel4(['Ondergrond', 'Even snel doorrijden', 'Hard remmen'], [
        ['ruw en droog (asfalt)', 'geen probleem', 'grote wrijving: korte remafstand'],
        ['glad en droog (tegels, een witte streep)', 'geen probleem', 'kleinere wrijving: langere remafstand'],
        ['ruw en nat', 'geen probleem', 'iets kleinere wrijving: het water kan weg tussen de korrels'],
        ['glad en nat', 'geen probleem', 'heel kleine wrijving: het wiel blokkeert snel en je glijdt']]) + \
    '''<p><b>Aquaplaning</b>: rij je snel door een plas, dan kan het water niet weg onder de band. De band drijft op een laagje water. Er is bijna geen wrijving meer: je kan niet remmen en niet sturen. Groeven in de band voeren het water weg. Daarom moeten banden genoeg profiel hebben.</p>
<p><b>ABS</b> laat de remmen heel snel los en weer dicht, zodat de wielen niet blokkeren. Zo blijft de wrijving <b>statisch</b> en groot, en kan je blijven sturen. Op de fiets doe je hetzelfde: rem stevig, maar niet zo hard dat het wiel blokkeert.</p>''' + \
    '<div style="border:2px solid #0f766e;border-radius:12px;padding:12px 16px;margin:14px 0;background:#f0fdfa"><p style="font-weight:800;color:#0f766e;margin:0 0 6px">🔬 Proef: remmen met de fiets</p>' + '''<p><b>Onderzoeksvraag.</b> Hoe hangt de remafstand van een fiets af van de ondergrond? Wanneer gaat het wiel glijden?</p>
<p><b>Veilig werken.</b> Niemand zit op de fiets. Je duwt de fiets aan de hand, op wandeltempo, en je remt alleen met de <b>achterrem</b>.</p>
<p><b>Voorspel eerst.</b> Op welke ondergrond is de remafstand het kortst? Waar het langst? Glijdt het wiel ook als je zonder remmen over een natte, gladde strook duwt?</p>
<ol><li>Duw de fiets op wandeltempo naar de startlijn. Knijp bij de startlijn de achterrem hard dicht.</li><li>Meet de remafstand: van de startlijn tot waar de fiets stilstaat. Kijk of het achterwiel glijdt (een glijspoor, een piepend geluid).</li><li>Doe de proef 3 keer per ondergrond: ruw en droog, glad en droog, ruw en nat, glad en nat. Neem het gemiddelde.</li><li>Duw de fiets daarna <b>zonder</b> te remmen over de natte, gladde strook. Wat zie je?</li></ol>
<p><b>Noteer</b> je metingen in een tabel: ondergrond, remafstand 1, 2 en 3, gemiddelde, glijdt het wiel? Schrijf een besluit in zinnen met de woorden statische wrijving, dynamische wrijving en rolweerstand.</p>
<p><b>Variant met een dynamometer.</b> Zet de achterrem vast (bv. met een spanbandje). Trek de fiets met een dynamometer horizontaal aan het zadel. Lees de grootste kracht af net voor de fiets schuift: dat is ''' + FWM + '''. Lees ook de kracht af terwijl ze schuift. Vergelijk de vier ondergronden.</p></div>''' + \
    '<div class="edi"><div class="kop">Verwachte resultaten (alleen voor de leerkracht)</div><p>Remafstand: ruw en droog het kortst, glad en nat het langst. Op de gladde, natte strook blokkeert het achterwiel het snelst en glijdt het. Zonder remmen rolt de fiets gewoon over de natte strook: rollen vraagt bijna geen grip. Met de dynamometer is de kracht tijdens het schuiven kleiner dan de grootste kracht vlak ervoor (dynamisch kleiner dan statisch). Zorg voor een afgebakende zone en droge schoenen; giet het water op een strook die niet in een looproute ligt.</p></div>'
d8 = ('<p>Hang je een massa aan een veer, dan rekt de veer uit. De veer trekt terug omhoog: dat is de <b>veerkracht F<sub>v</sub></b>. Hangt de massa stil, dan is F<sub>v</sub> even groot als F<sub>z</sub>.</p>'
      '<p>Amina hing telkens meer massa aan dezelfde veer en mat de uitrekking Δl (zwaarteveldsterkte: 10 N/kg):</p>' + a['tab_meet']
      + figuur(a['grafiek']([(2, .5), (4, 1), (6, 1.5), (8, 2)], [(0, 0, 10, 2.5, B, '')]), 'De punten liggen op een rechte door de oorsprong: dubbel zoveel kracht geeft dubbel zoveel uitrekking.')
      + NW(a['KEN']) + a['VOORBEELD'] + a['VINGERS']
      + kader('Wet van Hooke', '<p>F<sub>v</sub> = k · Δl geldt alleen zolang de vervorming <b>elastisch</b> is: de veer neemt haar oorspronkelijke lengte terug aan. Voorbij de <b>elasticiteitsgrens</b> wordt de vervorming <b>plastisch</b>: de veer blijft langer, en de rechte in de grafiek buigt af.</p>')
      + figuur(a['grafiek'](lijnen=a['TWEE']), 'Twee veren: hoe steiler de rechte, hoe groter k, hoe stijver de veer.')
      + tool('krachten.html#ve1', 'Doe de proef zelf in de tool') + tool('krachten.html#ve2', 'Wet van Hooke en grafieken in de tool'))

d4 = d4 + a['KRACHT_WOORDEN']
delen = [('Rekenen in de fysica', d1), ('Zwaartekracht en zwaarteveld', d2), ('Zwaartekracht, massa en zwaarteveldsterkte', d3), ('Massa, gewicht en gewichtloosheid', d4),
         ('Normaalkracht, zwaartekracht en gewicht', d5), ('Statische en dynamische wrijvingskracht', d6), ('De maximale statische wrijvingskracht', d7), ('Veerkracht', d8)]
NRS = ['1', '3.1', '3.2', '3.3', '3.4', '5.1', '5.2', '6']

def D(idee, vb, test, wb, letop=None, stappen=None, steun=None): return dict(idee=idee, vb=vb, test=test, wb=wb, letop=letop, stappen=stappen, steun=steun)
FZ = 'F<sub>z</sub>'; FN = 'F<sub>N</sub>'; FG = 'F<sub>G</sub>'; FV = 'F<sub>v</sub>'
C = dict(delen=[
 D('Een meting is een getal mét eenheid. Je zet om naar de SI-eenheid, je schrijft grote en kleine getallen kort, en je toont met beduidende cijfers hoe nauwkeurig je meet.',
   ('Afronden met BC', 'Een kist is 1,25 m lang en 0,8 m breed. Bereken de oppervlakte.',
    [('Rekenmachine', '1,25 m · 0,8 m = 1 m²... de rekenmachine toont 1.'), ('BC', '1,25 heeft 3 BC, 0,8 heeft 1 BC: de uitkomst krijgt er 1, want de minst nauwkeurige meting beslist.'),
     ('Antwoord', 'A = 1 m². Meer cijfers zou nauwkeuriger lijken dan je gemeten hebt.')]),
   [('Waarom rond je een uitkomst af op het kleinste aantal BC?', 'Een berekening kan niet nauwkeuriger zijn dan de minst nauwkeurige meting.'),
    ('Wanneer gebruik je wetenschappelijke notatie?', 'Bij heel grote of heel kleine getallen: zo zie je meteen de grootte-orde.')],
   ([('1 km = ? m', '1000 m')], [('350 g in kg?', '0,350 kg', '350 000 kg'), ('Hoeveel BC heeft 0,0450?', '3', '5')], [('0,00052 in wetenschappelijke notatie?', '5,2 · 10⁻⁴')]),
   'Nullen <b>vooraan</b> tellen niet mee als BC, nullen <b>achteraan</b> na de komma wel: 0,0450 heeft 3 BC.'),
 D('De aarde trekt aan alles in haar buurt: dat is de zwaartekracht. Het gebied waar die kracht werkt, is het zwaarteveld.',
   ('Zwaartekracht tekenen in Sydney', 'Een leerling in Brussel en een leerling in Australië laten elk een bal los. Teken de zwaartekracht op beide ballen.',
    [('Aangrijpingspunt', 'in het zwaartepunt van elke bal, want de kracht werkt op de hele bal.'), ('Richting en zin', 'naar het middelpunt van de aarde, want daar trekt de aarde naar toe.'),
     ('Besluit', 'in Brussel naar "onder", in Australië ook naar "onder" voor hen, maar in de tekening wijzen de pijlen naar elkaar toe.')]),
   [('Wat is het verschil tussen zwaarteveld en zwaartekracht?', 'Het zwaarteveld is het gebied rond een hemellichaam. De zwaartekracht is de kracht op een voorwerp in dat gebied.'),
    ('Waarom valt de maan niet op de aarde, terwijl de aarde er een zwaartekracht op uitoefent?', 'De maan beweegt snel opzij. De zwaartekracht buigt die beweging telkens af: zo draait ze rond de aarde.')],
   ([('Waarom valt een appel naar beneden?', 'de aarde trekt eraan')], [('Waar teken je F<sub>z</sub>?', 'in het zwaartepunt', 'onderaan, op de grond'), ('Zin van F<sub>z</sub>?', 'naar het middelpunt van de aarde')], [('Zwaarteveld = …', 'gebied waar de zwaartekracht werkt')])),
 D('Hoe groot de zwaartekracht is, hangt af van de massa en van het zwaarteveld: F_z = m · g.',
   ('Een rover op Mars', 'Een rover heeft een massa van 900 kg. Hoe groot is de zwaartekracht op aarde en op Mars?',
    [('Gegeven', 'm = 900 kg; g = 9,81 N/kg op aarde en 3,71 N/kg op Mars.'), ('Aarde', 'F<sub>z</sub> = m · g = 900 kg · 9,81 N/kg = 8,83 · 10³ N.'),
     ('Mars', 'F<sub>z</sub> = 900 kg · 3,71 N/kg = 3,34 · 10³ N. Dezelfde massa, maar een kleinere g, dus een kleinere zwaartekracht.')]),
   [('Wat betekent een zwaarteveldsterkte van 9,81 N/kg? Wat gebeurt er met de zwaartekracht als de massa 2 keer zo groot wordt?', 'Op aarde werkt op elke kilogram een zwaartekracht van 9,81 N. Dubbele massa: dubbele zwaartekracht, want F<sub>z</sub> = m · g is recht evenredig met m.'),
    ('Bereken de zwaartekracht op een astronaut van 75 kg op de maan (zwaarteveldsterkte 1,62 N/kg).', 'F<sub>z</sub> = m · g = 75 kg · 1,62 N/kg = 1,2 · 10² N.')],
   ([('Eenheid van kracht?', 'N')], [('F<sub>z</sub> = 98 N op aarde: m?', '10 kg', '961 kg'), ('Massa op de maan tegenover de aarde?', 'gelijk', 'kleiner')], [('Grafiek m in functie van g?', 'horizontale lijn')]),
   steun='Gegeven → gevraagd → formule → oplossing met eenheden → antwoordzin.'),
 D('Massa is hoeveel stof je hebt. Gewicht is de kracht die je uitoefent op een steun. Zonder steun ben je gewichtloos, maar de zwaartekracht werkt nog.',
   ('In de lift', 'Je staat op een weegschaal in een lift. De kabel breekt (in gedachten!) en de lift valt. Wat toont de weegschaal?',
    [('Massa', 'blijft gelijk: dezelfde hoeveelheid stof.'), ('Zwaartekracht', 'werkt nog: je valt.'),
     ('Gewicht', 'jij en de weegschaal vallen even snel: de weegschaal ondersteunt je niet meer. De weegschaal toont 0: gewichtloos.')]),
   [('Waarom is een astronaut in het ISS gewichtloos, terwijl de zwaartekracht daar nog bijna even groot is?', 'Hij valt samen met het ISS rond de aarde, ook de vloer valt mee: er is geen steun. F<sub>G</sub> = 0, F<sub>z</sub> ≠ 0.'),
    ('Wat is het verschil tussen massa en gewicht?', 'Massa: hoeveelheid stof (kg), overal gelijk. Gewicht: kracht op de steun of het ophangpunt (N).')],
   ([('Wat meet een weegschaal echt?', 'je gewicht')], [('Gewicht: eenheid?', 'N', 'kg'), ('Gewichtloos: werkt F<sub>z</sub> nog?', 'ja', 'nee')], [('Waar werkt het gewicht op?', 'op de steun of het ophangpunt')]),
   '"Gewichtloos" betekent <b>niet</b> "geen zwaartekracht". De zwaartekracht werkt nog, maar er is geen steun.'),
 D('Ligt een voorwerp op een steun, dan werken er drie verschillende krachten: F_z op het voorwerp, F_N op het voorwerp, en F_G op de steun.',
   ('Een laptop op je knieën', 'Je laptop (2,0 kg) ligt op je knieën. Benoem de drie krachten en zeg waar ze werken.',
    [(FZ, 'de aarde oefent een kracht uit op de laptop: op de laptop, in het zwaartepunt, 20 N naar beneden.'), (FN, 'je knieën oefenen een kracht uit op de laptop: op de laptop, vanuit het contactvlak, 20 N naar boven.'),
     (FG, 'de laptop oefent een kracht uit op je knieën: op jou, vanuit het contactvlak, 20 N naar beneden.')]),
   [('Waarom zijn F<sub>z</sub> en F<sub>G</sub> niet dezelfde kracht, ook al zijn ze even groot?', 'Ze werken op een ander voorwerp en worden door iets anders uitgeoefend: F<sub>z</sub> door de aarde op het voorwerp, F<sub>G</sub> door het voorwerp op de steun.'),
    ('Teken de zwaartekracht, de normaalkracht en het gewicht bij een boek van 1,0 kg dat op tafel ligt (1 hokje ≙ 2,5 N).', 'Elke pijl is 4 hokjes (9,8 N). F<sub>z</sub> in het zwaartepunt naar beneden en F<sub>N</sub> vanuit het contactvlak naar boven, allebei op het boek; F<sub>G</sub> vanuit het contactvlak naar beneden, op de tafel.')],
   ([('Wie oefent F<sub>N</sub> uit?', 'de steun')], [('Op wat werkt F<sub>G</sub>?', 'op de steun', 'op het voorwerp'), ('Waar begint de pijl van F<sub>N</sub>?', 'in het contactvlak, op het voorwerp')], [('Drie krachten bij een boek op tafel?', 'F<sub>z</sub>, F<sub>N</sub>, F<sub>G</sub>')]),
   stappen=('Een kracht tekenen', [('Op welk voorwerp werkt de kracht?', 'daarop teken je de pijl.'), ('Wie oefent ze uit?', 'dat geeft de naam: aarde → F<sub>z</sub>, steun → F<sub>N</sub>, voorwerp op steun → F<sub>G</sub>.'),
                                   ('Aangrijpingspunt?', 'F<sub>z</sub> in het zwaartepunt; F<sub>N</sub> en F<sub>G</sub> in het contactvlak.'), ('Richting, zin en grootte?', 'grootte ÷ schaal = aantal hokjes.')])),
 D('Wrijving werkt de beweging tegen. Staat het voorwerp stil, dan is ze statisch en groeit ze mee met je duwkracht. Schuift het, dan is ze dynamisch en kleiner.',
   ('Een kast verschuiven', 'Je duwt met 100 N tegen een kast. Ze beweegt niet. Je duwt met 300 N: ze schuift. Daarna houd je ze in beweging met 200 N. Verklaar.',
    [('100 N', 'statisch: de wrijving is ook 100 N, de kast blijft staan (F<sub>r</sub> = 0).'), ('300 N', 'je duw is groter dan F<sub>w,s,max</sub>: de kast komt in beweging.'),
     ('200 N', 'nu werkt de dynamische wrijving, die kleiner is: minder kracht nodig.')]),
   [('Waarom is de wrijving tussen een rollend wiel en de weg statisch?', 'Het stukje band dat de weg raakt, schuift niet over de weg: het staat even stil tegenover de grond.'),
    ('Waarom remt een auto met ABS korter?', 'De wielen blokkeren niet: de statische wrijving werkt, en die is groter dan de dynamische. Je kan bovendien blijven sturen.')],
   ([('Waarom glij je uit op ijs?', 'weinig wrijving')], [('Je duwt 50 N, de kast blijft staan. F<sub>w,s</sub>?', '50 N', '0 N'), ('Blokkerende wielen: statisch of dynamisch?', 'dynamisch')], [('Wat is aquaplaning?', 'water tussen band en weg: bijna geen wrijving')]),
   'Wrijving is niet altijd lastig: zonder wrijving kan je niet stappen, niet fietsen en niet remmen.'),
 D('De maximale statische wrijvingskracht hangt af van de normaalkracht (F_N) en van de twee oppervlakken (μ_s).',
   ('Kan Youssef de kast verschuiven?', 'Een kast van 60 kg staat op een houten vloer (μ<sub>s</sub> = 0,40). Youssef duwt met 200 N. Komt ze in beweging? (g = 9,81 N/kg)',
    [('Normaalkracht', 'op een horizontale vloer is F<sub>N</sub> = F<sub>z</sub> = 60 kg · 9,81 N/kg = 589 N.'), ('Maximum', 'F<sub>w,s,max</sub> = μ<sub>s</sub> · F<sub>N</sub> = 0,40 · 589 N = 235,6 N.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 235,6 N ≈ 2,4 · 10² N'),
     ('Besluit', '200 N < 236 N: de kast blijft staan. Hij moet harder duwen dan 236 N.')]),
   [('Waarom is het makkelijker een lege kast te verschuiven dan een volle?', 'De lege kast heeft een kleinere F<sub>N</sub>, dus een kleinere F<sub>w,s,max</sub>.'),
    ('Een kist van 40 kg staat op een vloer met een statische wrijvingscoëfficiënt van 0,50. Bereken de maximale statische wrijvingskracht.', 'F<sub>N</sub> = m · g = 40 kg · 9,81 N/kg = 392 N. F<sub>w,s,max</sub> = 0,50 · 392 N = 2,0 · 10² N.')],
   ([('Op een horizontale vloer: F<sub>N</sub> = …', 'F<sub>z</sub>')], [('F<sub>N</sub> = 500 N, μ<sub>s</sub> = 0,30: F<sub>w,s,max</sub>?', '150 N'), ('Nat asfalt tegenover droog: μ<sub>s</sub>?', 'kleiner', 'groter')], [('μ<sub>s</sub> = …', 'F<sub>w,s,max</sub> / F<sub>N</sub>')]),
   steun='Gegeven → gevraagd → formule → oplossing met eenheden → antwoordzin.'),
 D('Een vervormde veer wil terug naar haar oorspronkelijke lengte. Hoe verder je ze uitrekt, hoe groter de veerkracht: F_v = k · Δl.',
   ('Een veerweegschaal', 'Een veerweegschaal heeft k = 200 N/m. Je hangt er een tas aan; de veer rekt 4,5 cm uit. Wat is de massa van de tas? (g = 9,81 N/kg)',
    [('Eenheid', 'Δl = 4,5 cm = 0,045 m, want k is in N/m.'), ('Veerkracht', 'F<sub>v</sub> = k · Δl = 200 N/m · 0,045 m = 9,0 N.'),
     ('Massa', 'de tas hangt stil: F<sub>z</sub> = F<sub>v</sub> = 9,0 N, dus m = F<sub>z</sub> / g = 9,0 N / 9,81 N/kg = 0,9174 kg.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,9174 kg ≈ 0,92 kg')]),
   [('Wat betekent een veerconstante van 200 N/m? Je maakt de kracht op dezelfde veer 3 keer zo groot. Wat gebeurt er met de uitrekking?', 'Je hebt 200 N nodig om de veer 1 m uit te rekken: een stijve veer. Drie keer de kracht geeft drie keer de uitrekking, want F<sub>v</sub> = k · Δl is recht evenredig.'),
    ('Een veer met een veerconstante van 200 N/m wordt 3,0 cm uitgerekt. Bereken de veerkracht.', 'Δl = 0,030 m. F<sub>v</sub> = k · Δl = 200 N/m · 0,030 m = 6,0 N.')],
   ([('Wat is elastisch?', 'krijgt zijn vorm terug')], [('Grote k: stijf of slap?', 'stijf'), ('Dubbele massa: Δl?', 'verdubbelt', 'blijft gelijk')], [('F<sub>v</sub> = 6,0 N, Δl = 0,20 m: k?', '30 N/m')]))],
 uitd=[('Uitdaging · Remmen op een natte weg', 'Een auto (1200 kg) remt met ABS. Op droog asfalt is μ<sub>s</sub> = 0,90, op nat asfalt 0,50. Bereken de maximale remkracht in beide gevallen (g = 9,81 N/kg). Leg uit waarom je bij regen meer afstand moet houden, en waarom ABS helpt.',
        [('Normaalkracht', 'F<sub>N</sub> = F<sub>z</sub> = 1200 kg · 9,81 N/kg = 1,18 · 10⁴ N.'), ('Droog', 'F<sub>w,s,max</sub> = 0,90 · 1,18 · 10⁴ N = 1,06 · 10⁴ N.'),
         ('Nat', 'F<sub>w,s,max</sub> = 0,50 · 1,18 · 10⁴ N = 5900 N: bijna de helft.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 5,9 · 10³ N'), ('Besluit', 'minder remkracht = langere remweg. ABS houdt de wrijving statisch, en die is groter dan dynamisch.')],
        'Op een natte weg is de remkracht bijna gehalveerd.',
        'Teken eerst de auto met F<sub>z</sub>, F<sub>N</sub> en de wrijvingskracht. Welke formule verbindt F<sub>N</sub> met de wrijving? Reken dan voor droog en nat, en vergelijk.'),
       ('Uitdaging · Dezelfde kist op de maan', 'Op aarde moet je met minstens 120 N duwen om een kist van 40 kg te verschuiven. Hoe hard moet je duwen op de maan (g = 1,62 N/kg), op dezelfde ondergrond? Wat verandert er, en wat niet?',
        [('μ<sub>s</sub> op aarde', 'F<sub>N</sub> = 40 kg · 9,81 N/kg = 392 N; μ<sub>s</sub> = 120 N / 392 N = 0,31.'), ('Maan', 'F<sub>N</sub> = 40 kg · 1,62 N/kg = 64,8 N; F<sub>w,s,max</sub> = 0,31 · 64,8 N = 20,09 N.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 20,09 N ≈ 20 N'),
         ('Wat blijft?', 'de massa (40 kg) en μ<sub>s</sub> (zelfde oppervlakken); F<sub>z</sub>, F<sub>N</sub> en de wrijving worden kleiner.')],
        'Op de maan volstaat ongeveer 20 N.',
        'Zoek eerst μ<sub>s</sub>.'),
       ('Uitdaging · Een veerweegschaal op de maan', 'Je neemt een veerweegschaal (k = 200 N/m) en een keukenweegschaal met gewichten (een balans) mee naar de maan. Je weegt een zak appelen van 1,5 kg. Wat toont elk toestel? Welk toestel meet massa, welk meet een kracht?',
        [('Veer op aarde', 'F<sub>v</sub> = 1,5 kg · 9,81 N/kg = 14,7 N → Δl = F<sub>v</sub> / k = 14,7 N / 200 N/m = 0,074 m.'), ('Veer op de maan', 'F<sub>v</sub> = 1,5 kg · 1,62 N/kg = 2,4 N → Δl = 2,4 N / 200 N/m = 0,012 m: de veer toont veel minder.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,012 m'),
         ('Balans', 'vergelijkt met gewichten die ook lichter worden: toont nog altijd 1,5 kg.'), ('Besluit', 'de balans meet massa, de veerweegschaal meet een kracht.')],
        'Een veer meet kracht, een balans vergelijkt massa\'s.', None)],
 begrip=[('SI-eenheid', 'standaardeenheid: m, kg, s, N'), ('wetenschappelijke notatie', 'a · 10ⁿ met 1 ≤ a < 10'), ('beduidende cijfers', 'cijfers die tonen hoe nauwkeurig je meet'),
         ('zwaartekracht F<sub>z</sub>', 'kracht van een hemellichaam op een voorwerp; F<sub>z</sub> = m · g'), ('zwaarteveld', 'gebied waar de zwaartekracht werkt'), ('zwaarteveldsterkte g', 'zwaartekracht per kg (N/kg)'),
         ('massa m', 'hoeveelheid stof (kg); overal gelijk'), ('gewicht F<sub>G</sub>', 'kracht van het voorwerp op de steun of het ophangpunt (N)'), ('gewichtloosheid', 'F<sub>G</sub> = 0; de zwaartekracht werkt nog'),
         ('normaalkracht F<sub>N</sub>', 'kracht van de steun op het voorwerp, loodrecht op het contactvlak'), ('kracht uitoefenen op', 'een kracht geven aan een voorwerp, bv. de aarde oefent een kracht uit op een boek; de richting en zin bepaal je zelf'), ('statische wrijvingskracht', 'houdt een voorwerp in rust'), ('maximale statische wrijvingskracht', 'F<sub>w,s,max</sub> = μ<sub>s</sub> · F<sub>N</sub>'),
         ('dynamische wrijvingskracht', 'wrijving als het voorwerp schuift; kleiner dan het maximum'), ('statische wrijvingscoëfficiënt μ<sub>s</sub>', 'hangt af van de twee oppervlakken; geen eenheid'),
         ('ABS', 'voorkomt dat de wielen blokkeren'), ('aquaplaning', 'water tussen band en weg: bijna geen wrijving'), ('veerkracht F<sub>v</sub>', 'F<sub>v</sub> = k · Δl'),
         ('veerconstante k', 'N/m; grote k = stijve veer'), ('wet van Hooke', 'F<sub>v</sub> recht evenredig met Δl, zolang de vervorming elastisch is'), ('elasticiteitsgrens', 'daarboven is de vervorming plastisch')])

def fsub(x):
    if isinstance(x, str): return re.sub(r'F_([a-zA-Z0-9]+)', r'F<sub>\1</sub>', x).replace('μ_s', 'μ<sub>s</sub>')
    if isinstance(x, (list, tuple)): return type(x)(fsub(y) for y in x)
    if isinstance(x, dict): return {k: fsub(v) for k, v in x.items()}
    return x
C = fsub(C)

# ------------------------------------------------------------------ oefeningen per hoofdstuk
O = a['_O'] if '_O' in a else None
TEKEN = a['TEKEN']
def zoek(titel):  # oefening uit de 3ASO-reeks op titel
    for o in a['_O']:
        if f'</span>{titel}</div>' in o: return NW(o)
    raise KeyError(titel)
o_graf = oef('opl_x', 0, 'Grafieken herkennen', 'Welke grafiek (een rechte door de oorsprong, een horizontale lijn of een dalende lijn) hoort bij:<ol class="deelvragen" type="a"><li>F<sub>z</sub> in functie van m, op aarde?</li><li>F<sub>z</sub> in functie van g, voor een massa van 5 kg?</li><li>m in functie van g?</li></ol>',
    [('a', 'rechte door de oorsprong (recht evenredig)'), ('b', 'rechte door de oorsprong'), ('c', 'horizontale lijn: de massa hangt niet af van g')], 'Alleen m in functie van g is horizontaal.')
o_w1 = oef('opl_x', 0, 'Statisch of dynamisch?', 'Welke wrijvingskracht werkt er?<ol class="deelvragen" type="a"><li>Een boek ligt op een schuine plank en blijft liggen.</li><li>Je schuift met een slee van een helling.</li><li>Een fiets rijdt: wrijving tussen band en weg.</li><li>Een auto remt met geblokkeerde wielen.</li></ol>',
    [('a', 'statisch'), ('b', 'dynamisch'), ('c', 'statisch: de band schuift niet'), ('d', 'dynamisch: de banden schuiven')], 'Schuift het contactvlak? Dan is het dynamisch.')
o_w2 = oef('opl_x', 0, 'Rekenen met μ<sub>s</sub>', 'a) Een doos van 25 kg staat op een vloer met μ<sub>s</sub> = 0,35. Bereken de maximale statische wrijvingskracht. b) Je moet minstens 90 N duwen om een kist met F<sub>N</sub> = 300 N te verschuiven. Bereken μ<sub>s</sub>. c) Bij μ<sub>s</sub> = 0,50 is F<sub>w,s,max</sub> = 40 N. Hoe groot is F<sub>N</sub>?',
    [('a', 'F<sub>N</sub> = 25 kg · 9,81 N/kg = 245 N; F<sub>w,s,max</sub> = 0,35 · 245 N = 86 N'), ('b', 'μ<sub>s</sub> = 90 N / 300 N = 0,30'), ('c', 'F<sub>N</sub> = F<sub>w,s,max</sub> / μ<sub>s</sub> = 40 N / 0,50 = 80 N'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 80 N')], 'a) 86 N · b) 0,30 · c) 80 N')
o_w3 = oef_fig('opl_x', 0, 'Tekenen: een kist die niet beweegt', 'Je duwt een kist van 4,0 kg met 20 N naar rechts, maar ze blijft staan (zwaarteveldsterkte: 10 N/kg). Teken F<sub>w,s</sub>, F<sub>z</sub> en F<sub>N</sub> op de kist. Schaal: 1 hokje ≙ 5 N. ' + TEKEN,
    kist(duw=4), [('Wrijving', 'de kist staat stil: F<sub>w,s</sub> = 20 N → 4 hokjes naar links, in het contactvlak'), ('F<sub>z</sub>', '4,0 kg · 10 N/kg = 40 N → 8 hokjes, vanuit het midden naar beneden'),
     ('F<sub>N</sub>', '40 N → 8 hokjes, vanuit het contactvlak naar boven')], 'F<sub>w,s</sub> is tegengesteld aan je duw; F<sub>N</sub> en F<sub>z</sub> zijn even groot.', kist(True, duw=4, m_hok=8))
o_w4 = oef_fig('opl_x', 0, 'Tekenen: een kist die schuift', 'Dezelfde kist schuift nu met constante snelheid naar rechts. Je duwt met 15 N. Teken F<sub>w,d</sub>. Schaal: 1 hokje ≙ 5 N. Is F<sub>w,d</sub> groter of kleiner dan F<sub>w,s,max</sub>? Waarom?',
    kist(duw=3), [('Constante snelheid', 'F<sub>r</sub> = 0, dus F<sub>w,d</sub> = 15 N → 3 hokjes naar links'), ('Vergelijking', 'kleiner dan F<sub>w,s,max</sub>: de dynamische wrijving is kleiner dan de maximale statische')],
    'F<sub>w,d</sub> = 15 N naar links.', kist(True, True, duw=3, m_hok=8))

# ---- nieuw: krachten bij een beweging, veer op een meetlat, drie veren
def vracht(opl):
    w, h = 600, 250
    o = rooster(w, h) + '<rect x="0" y="222" width="600" height="28" fill="#d6d3d1" opacity=".6"/>'
    o += '<rect x="120" y="80" width="220" height="110" rx="4" fill="#e2e8f0" stroke="#334155" stroke-width="2"/>'
    o += '<path d="M340,190 L340,110 L395,110 L425,150 L425,190 Z" fill="#93c5fd" stroke="#1e3a8a" stroke-width="2"/><path d="M352,120 L390,120 L412,148 L352,148 Z" fill="#fff" stroke="#1e3a8a" stroke-width="1.5"/>'
    for x in (165, 300, 395): o += f'<circle cx="{x}" cy="207" r="15" fill="#334155"/><circle cx="{x}" cy="207" r="5" fill="#cbd5e1"/>'
    zx, zy = 230, 140
    o += pijl(zx, zy, zx + 4 * HK, zy, B) + label(zx + 2 * HK, zy - 10, 'F', 'a', B, 'middle')
    if opl: o += pijl(zx, zy, zx - 4 * HK, zy, R) + label(zx - 2 * HK, zy - 10, 'F', 'w', R, 'middle')
    o += punt(zx, zy, INK, 4) + t(zx + 4, zy + 20, 'Z', INK, 'start', 13)
    # schaal: zie de schaallijn (geen losse schaaltekst)
    return svg(o, w, h)
def pakket(opl):
    w, h = 600, 440; o = rooster(w, h)
    for k, (cx, titel, fl) in enumerate([(150, 'a · net na het loslaten', 3), (450, 'b · later: constante snelheid', 8)]):
        zy = 220
        o += t(cx, 24, titel, INK, 'middle', 14, 700)
        if k == 0: o += f'<rect x="{cx-12}" y="{zy-38}" width="24" height="18" rx="4" fill="#fee2e2" stroke="#991b1b" stroke-width="1.5"/>'
        else:
            o += f'<path d="M{cx-100},{zy-110} Q{cx},{zy-190} {cx+100},{zy-110} Z" fill="#fee2e2" stroke="#991b1b" stroke-width="2"/>'
            o += f'<line x1="{cx-100}" y1="{zy-110}" x2="{cx-20}" y2="{zy-20}" stroke="#475569"/><line x1="{cx+100}" y1="{zy-110}" x2="{cx+20}" y2="{zy-20}" stroke="#475569"/>'
        o += doos(cx - 25, zy - 20, 50, 40, '#e7c9a9', '#7c2d12')
        if opl:
            o += pijl(cx, zy, cx, zy + 8 * HK, PAARS) + label(cx + 8, zy + 8 * HK - 6, 'F', 'z', PAARS)
            o += pijl(cx, zy, cx, zy - fl * HK, R) + label(cx + 16, zy - fl * HK + 6, 'F', 'lucht', R)
        o += punt(cx, zy, INK, 4)
    # schaal: zie de schaallijn (geen losse schaaltekst)
    return svg(o, w, h)
def veer_zz(x, y1, y2, n=9, b=14):
    pts = [(x, y1), (x, y1 + 8)]; L = (y2 - 8) - (y1 + 8)
    for i in range(n): pts.append((x + (b if i % 2 == 0 else -b), y1 + 8 + L * (i + 0.5) / n))
    pts += [(x, y2 - 8), (x, y2)]
    return '<polyline fill="none" stroke="#475569" stroke-width="2.2" points="' + ' '.join(f'{a:.1f},{c:.1f}' for a, c in pts) + '"/>'
def veer_lat():
    w, h = 600, 400; o = '<rect width="600" height="400" fill="#fff"/><rect x="40" y="26" width="520" height="14" fill="#94a3b8"/>'
    for cx, eind, massa in ((170, 120, False), (420, 180, True)):
        rx = cx + 40; top = 40
        o += f'<rect x="{rx}" y="{top}" width="44" height="310" fill="#fde68a" stroke="#a16207" stroke-width="1.5"/>'
        for c in range(0, 31):
            y = top + c * 10; L = 16 if c % 5 == 0 else 8
            o += f'<line x1="{rx}" y1="{y}" x2="{rx+L}" y2="{y}" stroke="{INK}" stroke-width="1.2"/>'
            if c % 5 == 0: o += t(rx + 38, y + 4, str(c), INK, 'end', 11, 600)
        o += t(rx + 22, top + 328, 'cm', INK, 'middle', 12, 600)
        y2 = top + eind
        o += veer_zz(cx, top, y2) + f'<line x1="{cx}" y1="{y2}" x2="{rx}" y2="{y2}" stroke="{INK}" stroke-dasharray="3 3"/>'
        if massa: o += doos(cx - 22, y2, 44, 34, '#cbd5e1', '#334155') + t(cx, y2 + 22, '300 g', INK, 'middle', 12)
    return svg(o, w, h)
def drie_veren():
    w, h = 600, 360; o = '<rect width="600" height="360" fill="#fff"/><rect x="40" y="26" width="520" height="14" fill="#94a3b8"/>'
    for cx, letter, dl in ((130, 'A', 4), (300, 'B', 2), (470, 'C', 6)):
        y2 = 40 + 100 + dl * 20
        o += veer_zz(cx, 40, y2, 9, 12) + doos(cx - 20, y2, 40, 32, '#e7c9a9', '#7c2d12') + t(cx, y2 + 54, letter, INK, 'middle', 16)
    o += t(300, 352, 'drie veren die even lang zijn zonder blokje · telkens hetzelfde blokje', INK, 'middle', 12, 600)
    return svg(o, w, h)
o_bew1 = oef_fig('opl_x', 0, 'Tekenen: een vrachtwagen die even snel rijdt', 'Een vrachtwagen rijdt met constante snelheid rechtdoor. De aandrijfkracht (2000 N) is getekend. Tegen de beweging werkt de wrijving van de weg en de lucht samen: noem die de wrijvingskracht. Teken beide krachten vanuit het zwaartepunt Z. Schaal: 1 cm ≙ 500 N.<ol class="deelvragen" type="a"><li>Hoe groot is de resulterende kracht? Leg uit met de traagheidswet.</li><li>Teken de wrijvingskracht op schaal.</li><li>De chauffeur geeft gas: de aandrijfkracht wordt 3000 N, de wrijvingskracht blijft even groot. Bereken de resulterende kracht. Wat gebeurt er met de snelheid?</li></ol>',
    vracht(False), [('a', 'constante snelheid en rechtdoor: F<sub>r</sub> = 0 N.'), ('b', 'F<sub>w</sub> = 2000 N → 4 hokjes naar links, even lang als F<sub>a</sub>.'), ('c', 'F<sub>r</sub> = 3000 N − 2000 N = 1000 N vooruit: de snelheid neemt toe.')],
    'Even snel rechtdoor: de krachten heffen elkaar op. Er is geen kracht nodig om te blijven bewegen.', vracht(True))
o_bew2 = oef_fig('opl_x', 0, 'Tekenen: een hulppakket aan een parachute', 'Een vliegtuig laat een hulppakket van 40 kg vallen (zwaarteveldsterkte: 10 N/kg). <b>a</b>: net na het loslaten is de parachute nog dicht en is de luchtweerstand 150 N. <b>b</b>: later is de parachute open en valt het pakket met constante snelheid. Schaal: 1 cm ≙ 100 N. ' + TEKEN + '<ol class="deelvragen" type="a"><li>Teken in beide situaties de zwaartekracht en de luchtweerstand.</li><li>Bereken in beide situaties de resulterende kracht.</li><li>Wat gebeurt er telkens met de snelheid?</li></ol>',
    pakket(False), [('F<sub>z</sub>', '40 kg · 10 N/kg = 400 N → 8 hokjes naar beneden, in beide situaties.'), ('Luchtweerstand', 'a: 150 N → 3 hokjes omhoog. b: constante snelheid, dus 400 N → 8 hokjes omhoog.'),
     ('F<sub>r</sub>', 'a: 400 N − 150 N = 250 N naar beneden. b: 400 N − 400 N = 0 N.'), ('Snelheid', 'a: de snelheid naar beneden neemt toe. b: de snelheid blijft gelijk.')],
    'De zwaartekracht blijft gelijk. De luchtweerstand groeit tot ze even groot is als de zwaartekracht: dan valt het pakket even snel.', pakket(True))
o_v_lat = oef('opl_x', 0, 'Aflezen op een meetlat', 'Een veer hangt naast een meetlat. Links hangt er niets aan. Rechts hangt er een blokje van 300 g aan.' + figuur(veer_lat(), '') + '<ol class="deelvragen" type="a"><li>Lees de lengte van de veer af, zonder en met het blokje.</li><li>Bereken de uitrekking.</li><li>Bereken de veerkracht (g = 9,81 N/kg). Het blokje hangt stil.</li><li>Bereken de veerconstante.</li></ol>', [
    ('a', 'zonder blokje 12,0 cm, met blokje 18,0 cm.'), ('b', 'Δl = 18,0 cm − 12,0 cm = 6,0 cm = 0,060 m.'), ('c', 'het blokje hangt stil: F<sub>v</sub> = F<sub>z</sub> = 0,300 kg · 9,81 N/kg = 2,94 N.'), ('d', 'k = F<sub>v</sub> / Δl = 2,94 N / 0,060 m = 49 N/m.'), ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 49 N/m')],
    'k = 49 N/m: voor 1 m uitrekking is 49 N nodig.')
o_v_drie = oef('opl_x', 0, 'Drie veren, één blokje', 'Aan drie veren hangt telkens hetzelfde blokje.' + figuur(drie_veren(), '') + '<ol class="deelvragen" type="a"><li>Is de veerkracht bij de drie veren even groot? Leg uit.</li><li>Welke veer is het stijfst? Welke is het slapst?</li><li>Hoeveel keer is de veerconstante van veer B groter dan die van veer A?</li></ol>', [
    ('a', 'ja: elk blokje hangt stil, dus de veerkracht is telkens even groot als de zwaartekracht op hetzelfde blokje.'), ('b', 'B rekt het minst uit: de stijfste veer. C rekt het meest uit: de slapste.'),
    ('c', 'B rekt half zo ver uit als A bij dezelfde kracht: k is 2 keer zo groot (k = F<sub>v</sub> / Δl).')], 'Dezelfde kracht, kleinere uitrekking: grotere veerconstante.')

o_maan = oef('opl_x', 0, 'Redeneren: een astronaut op de maan', 'Een astronaut heeft op aarde een massa van 80 kg. Op de maan is de zwaarteveldsterkte 1,6 N/kg.<ol class="deelvragen" type="a"><li>Wat verandert er op de maan: haar massa, de zwaartekracht op haar, haar gewicht? Leg uit in zinnen.</li><li>Waarom kan ze op de maan veel hoger springen?</li><li>In het ruimtestation is ze gewichtloos. Werkt daar nog een zwaartekracht op haar?</li></ol>', [
   ('a', 'de massa blijft 80 kg: ze bestaat uit evenveel stof. De zwaartekracht wordt kleiner: 80 kg · 1,6 N/kg = 128 N in plaats van ongeveer 785 N. Haar gewicht op de grond wordt ook kleiner.'),
   ('b', 'de zwaartekracht trekt haar minder hard terug naar beneden, maar haar beenspieren duwen even hard.'),
   ('c', 'ja: de zwaartekracht werkt nog, maar ze valt samen met het station rond de aarde. Er is geen steun: haar gewicht is 0.')], 'Massa blijft gelijk. Zwaartekracht en gewicht hangen af van de plaats.')
o_nat = oef('opl_x', 0, 'Redeneren: doorrijden of remmen op een natte strook', 'Een fietser rijdt over een natte, gladde witte streep.<ol class="deelvragen" type="a"><li>Ze rijdt gewoon even snel door. Glijdt ze weg? Leg uit.</li><li>Ze remt hard op de streep. Wat kan er gebeuren? Leg uit met statische en dynamische wrijving.</li><li>Een auto rijdt snel door een grote plas en kan plots niet meer sturen. Hoe heet dat, en wat gebeurt er tussen band en weg?</li></ol>', [
   ('a', 'nee: even snel rechtdoor rijden vraagt bijna geen wrijving, alleen de kleine rolweerstand. Het contactpunt van de band schuift niet.'),
   ('b', 'om te remmen moet de wrijving een grote kracht leveren. Op een natte, gladde streep is de maximale statische wrijvingskracht klein. Het wiel blokkeert en schuift: nu werkt de dynamische wrijving, die nog kleiner is. Ze glijdt en kan vallen.'),
   ('c', 'aquaplaning: het water kan niet weg onder de band. De band drijft op een laagje water, er is bijna geen wrijving meer.')], 'Grip heb je nodig om te remmen en te sturen, niet om even snel door te rijden.')
groepen = [('Hoofdstuk 1 · Rekenen in de fysica', [zoek('Eenheden omzetten'), zoek('Wetenschappelijke notatie'), NW(a['r4']), NW(a['r1']), NW(a['r2']), zoek('Beduidende cijfers'), NW(a['r3']), NW(a['r5']), NW(a['r6']), NW(a['r7'])]),
           ('Hoofdstuk 3 · Zwaartekracht, massa en gewicht', [zoek('Zwaartekracht berekenen'), zoek('Omvormen'), o_graf, zoek('Massa, zwaartekracht of gewicht?'), zoek('Drie krachten'),
                                                         zoek('Zwaartekracht tekenen'), zoek('Boek op tafel: drie krachten'), zoek('Een lamp aan het plafond'), o_maan]),
           ('Hoofdstuk 5 · Wrijving', [o_w1, o_w2, o_w3, o_w4, o_bew1, o_bew2, o_nat]),
           ('Hoofdstuk 6 · Veerkracht', [zoek('Veerkracht'), zoek('Een veertje in een balpen'), zoek('Twee veren vergelijken'), zoek('Veerkracht tekenen'), o_v_lat, o_v_drie])]
oefs = ('<p>Maak deze oefeningen <b>op papier</b>. Tekenoefeningen maak je op de figuur of op ruitjespapier, met een lat en een potlood. De oplossingen verschijnen hier nadat we de oefeningen in de les besproken hebben.</p>'
        '<p><button class="knop licht" data-print="oef">🖨 Druk de oefeningen af</button></p>'
        + ''.join(f'<h3 style="margin-top:22px">{k}</h3>' + ''.join(lst) for k, lst in groepen))
_n = [0]
def _nr(m):
    _n[0] += 1; return f'<div class="oef" data-vrij="opl_{_n[0]}">' + m.group(1) + f'<span class="nr">{_n[0]}</span>'
oefs = re.sub(r'<div class="oef" data-vrij="opl_\w+">(\s*<div class="titel">)<span class="nr">\d+</span>', _nr, oefs) + tool('krachten.html#oef', 'Oefen verder in de tool')

LD = ('<p>Na dit deel kan je:</p><ul class="doelen">' + ''.join(f'<li>{x}</li>' for x in [
    'meetresultaten weergeven in de SI-eenheid, in wetenschappelijke notatie en met het juiste aantal beduidende cijfers;',
    'het verschil uitleggen tussen <b>zwaarteveld</b> en <b>zwaartekracht</b> (ook op andere hemellichamen), en F<sub>z</sub> als vector tekenen;',
    'F<sub>z</sub> = m · g gebruiken en omvormen, en de juiste grafiek herkennen;',
    'het verschil uitleggen tussen <b>massa</b>, <b>gewicht</b> en <b>zwaartekracht</b>, en gewichtloosheid uitleggen;',
    'F<sub>N</sub>, F<sub>z</sub> en F<sub>G</sub> in woorden en als vector onderscheiden;',
    'statische en dynamische wrijving onderscheiden, het verschil tussen rollen en glijden (rolweerstand en schuifwrijving) uitleggen, en ABS en aquaplaning uitleggen;',
    'F<sub>w,s,max</sub> = μ<sub>s</sub> · F<sub>N</sub> gebruiken en omvormen;',
    'veerkracht tekenen, uitleggen wat een waarde van de veerconstante betekent, F<sub>v</sub> = k · Δl gebruiken en omvormen, grafieken interpreteren en uitleggen wanneer de wet van Hooke geldt.']) + '</ul>')
VK = '<p>Dit moet je al kennen. Twijfel je? Herhaal het dan eerst.</p><ul><li>Een kracht is een <b>vector</b>: aangrijpingspunt, richting, zin, grootte (N).</li><li>Een kracht tekenen op schaal.</li><li>Krachten <b>samenstellen</b> en <b>ontbinden</b> (hoofdstuk 2).</li><li>De <b>resulterende kracht</b> en de <b>traagheidswet</b>: F<sub>r</sub> = 0 → rust of ERB.</li><li>Recht evenredig: een rechte door de oorsprong (wiskunde).</li><li>Een formule omvormen.</li></ul>'
samenv = kader('Samenvatting', '''<p><b>SI</b>: m, kg, s, N. Wetenschappelijke notatie a · 10<sup>n</sup>. Uitkomst afronden op het kleinste aantal BC.</p>
<p><b>Zwaartekracht</b> F<sub>z</sub> = m · g, in het zwaartepunt, naar het middelpunt van de aarde. <b>Massa</b> (kg) overal gelijk. <b>Gewicht</b> F<sub>G</sub> werkt op de steun; gewichtloos: F<sub>G</sub> = 0. <b>Normaalkracht</b> F<sub>N</sub> werkt op het voorwerp.</p>
<p><b>Wrijving</b>: statisch (in rust, tot F<sub>w,s,max</sub> = μ<sub>s</sub> · F<sub>N</sub>) en dynamisch (schuiven, kleiner).</p>
<p><b>Veerkracht</b> F<sub>v</sub> = k · Δl (wet van Hooke, alleen elastisch). Grote k: stijve veer.</p>''')

pagina('cursus-zwaartekracht-wrijving-veer.html', 'Fysica 3de jaar · Thema 2 Krachten · Hoofdstuk 1, 3, 5 en 6', 'Zwaartekracht, wrijving en veerkracht',
       'Werk dit deel samen met de tools <a href="rekenen-fysica.html">Rekenen in de fysica</a> en <a href="krachten.html">Zwaartekracht, wrijving en veerkracht</a>. Oefeningen maak je op papier. De oplossingen staan online, zodra ze in de les besproken zijn.',
       LD, VK, delen, oefs, samenv, C, eerste=False)

# ---- Hoofdstuk 7 Krachtmoment
exec(open(B_ + 'nw3_moment.py', encoding='utf-8').read())
