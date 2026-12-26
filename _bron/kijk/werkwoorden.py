"""Handelingswerkwoorden (december 2026, screening op vraag van S): oefeningen, theorie en STEM-opdrachten
waar een leerplandoel het werkwoord nog niet haalde.

3ASO chemie  · bindingen: 11C formules opstellen (deel 2, oef. 10), 10C metaalbinding opstellen (oef. 11)
3ASO biologie· spieren: 5B aansturing illustreren (oef. 9); receptoren-organismen: 3B uitleggen (lesdoelen, oef. 6)
3ASO fysica  · snelheid: 2F v(t)-grafiek met versnellen en vertragen (deel 5, oef. 11; x(t) blijft zonder versnellen);
               krachten: 3F wrijvingskracht als vector (deel 6, oef. 21e)
4NW          · stroomkring: 16F analyseren (oef. 14), 19F+ veiligheidssystemen verklaren (oef. 15)
5Wet         · atoommodel: 24F illustreren (oef. 14); radioactiviteit: 11F effecten (deel 2, oef. 11), 9F afval en veiligheid (deel 4, oef. 12); lorentzkracht: 6F analyseren (oef. 12)
STEM ontwerpen  · 3ASO chemie-scheidingstechnieken (waterfilter), 4NW warmte (warme beker), 5Wet magnetisme (elektromagneet)
STEM wisselwerking · 3ASO coordinatie oef. 9 (insuline), 4NW energie-systemen oef. 17 (zon, wind en Coo), 5Wet radioactiviteit oef. 12
Idempotent (markers <!--ww:…-->). Nieuwe nummers staan achteraan, bestaande nummers verschuiven niet.
Draai na waarfout.py en helder.py, vóór oefenplan.py, planning.py, bouw_rem.py en lettertype.py."""
import re
from pathlib import Path
R = Path(__file__).resolve().parents[2]
FONT = 'font-family="Atkinson Hyperlegible,sans-serif"'
INK, BL, RO, PA = '#1D2A36', '#2563eb', '#dc2626', '#7c3aed'
FR = lambda a, b: f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
SUB = lambda a, b: f'{a}<sub>{b}</sub>'
LIJN = '<p class="papier">' + '.' * 145 + '</p>'


# ------------------------------------------------------------ tekenhulp
def tx(x, y, t, kleur=INK, size=12, anker='middle', vet=500):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{kleur}" font-size="{size}" font-weight="{vet}" text-anchor="{anker}" {FONT}>{t}</text>'


def svg(w, h, binnen):
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" xmlns="http://www.w3.org/2000/svg"><rect width="{w}" height="{h}" fill="#fff"/>{binnen}</svg>'


def fig(s, bijschrift='', klasse='figuur'):
    return f'<figure class="{klasse}">{s}<figcaption>{bijschrift}</figcaption></figure>'


def grafiek(xs, ys, xnaam, ynaam, reeksen, w=440, h=280):
    """xs, ys: (stap, max, decimalen); reeksen: (punten, kleur, 'lijn'|'punten'|'beide', label, (lx, ly))"""
    x0, y0, x1, y1 = 58, h - 42, w - 24, 26
    sx = lambda v: x0 + (x1 - x0) * v / xs[1]
    sy = lambda v: y0 - (y0 - y1) * v / ys[1]
    getal = lambda v, d: f'{v:.{d}f}'.replace('.', ',')
    o = ''
    for i in range(round(xs[1] / xs[0]) + 1):
        v = i * xs[0]
        o += f'<line x1="{sx(v):.1f}" y1="{y0}" x2="{sx(v):.1f}" y2="{y1}" stroke="#e2e8f0" stroke-width="1"/>' + tx(sx(v), y0 + 18, getal(v, xs[2] if v else 0))
    for i in range(round(ys[1] / ys[0]) + 1):
        v = i * ys[0]
        o += f'<line x1="{x0}" y1="{sy(v):.1f}" x2="{x1}" y2="{sy(v):.1f}" stroke="#e2e8f0" stroke-width="1"/>'
        if v: o += tx(x0 - 8, sy(v) + 4, getal(v, ys[2]), anker='end')
    o += (f'<line x1="{x0}" y1="{y0}" x2="{x1 + 8}" y2="{y0}" stroke="{INK}" stroke-width="2"/><path d="M{x1 + 14},{y0} L{x1 + 5},{y0 + 4} L{x1 + 5},{y0 - 4}Z" fill="{INK}"/>'
          f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1 - 8}" stroke="{INK}" stroke-width="2"/><path d="M{x0},{y1 - 14} L{x0 + 4},{y1 - 5} L{x0 - 4},{y1 - 5}Z" fill="{INK}"/>')
    o += tx(x1 + 8, y0 + 36, xnaam, anker='end', size=13, vet=700) + tx(x0 + 10, y1 - 10, ynaam, anker='start', size=13, vet=700)
    for pt, kleur, soort, label, lp in reeksen:
        if soort in ('lijn', 'beide'):
            o += '<path d="M' + ' L'.join(f'{sx(a):.1f},{sy(b):.1f}' for a, b in pt) + f'" fill="none" stroke="{kleur}" stroke-width="2.5" stroke-linejoin="round"/>'
        if soort in ('punten', 'beide'):
            o += ''.join(f'<circle cx="{sx(a):.1f}" cy="{sy(b):.1f}" r="4" fill="{kleur}"/>' for a, b in pt if (a, b) != (0, 0))
        if label: o += tx(sx(lp[0]), sy(lp[1]), label, kleur, 13, vet=700)
    return svg(w, h, o)


def pijl(x1, y, x2, kleur, naam, sub):
    z = 1 if x2 > x1 else -1
    lx = (x1 + x2) / 2
    return (f'<line x1="{x1}" y1="{y}" x2="{x2 - 10 * z}" y2="{y}" stroke="{kleur}" stroke-width="1.5"/><path d="M{x2} {y}L{x2 - 12 * z} {y + 5}L{x2 - 12 * z} {y - 5}Z" fill="{kleur}"/>'
            f'<text x="{lx - 6}" y="{y + 36}" fill="{kleur}" font-size="14" font-weight="700" text-anchor="start" {FONT}>{naam}<tspan baseline-shift="sub" font-size="10">{sub}</tspan></text>'
            f'<path d="M{lx - 5} {y + 20}H{lx + 5}M{lx + 2} {y + 17}L{lx + 5} {y + 20}L{lx + 2} {y + 23}" stroke="{kleur}" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def slee(opl):
    """slee glijdt naar rechts; 1 cm = 40 eenheden (zoals de andere tekeningen op schaal)"""
    b = ('<rect x="0" y="110" width="380" height="16" fill="#e5e7eb"/>'
         '<rect x="190" y="62" width="100" height="48" fill="#fde68a" stroke="#92400e" stroke-width="2"/>' + tx(240, 91, 'slee', size=14, vet=700)
         + f'<line x1="205" y1="30" x2="263" y2="30" stroke="{PA}" stroke-width="1.5"/><path d="M275 30L263 35L263 25Z" fill="{PA}"/>' + tx(240, 20, 'beweging', PA, 12)
         + f'<circle cx="240" cy="110" r="4" fill="{INK}"/>')
    if opl: b += pijl(240, 110, 120, BL, 'F', 'w')
    b += f'<g class="schaallijn"><rect x="6" y="150.0" width="66" height="22" fill="#fff" fill-opacity=".85"/><path d="M10 163V169M10 166H50M50 163V169" stroke="{INK}" stroke-width="1.5" fill="none"/>' + tx(56, 170, '1 cm', size=11, anker='start') + '</g>'
    return svg(380, 176, b)


def rooster(opl):
    b = '<rect x="10" y="10" width="340" height="170" rx="12" fill="#eef2ff" stroke="#cbd5e1" stroke-width="2"/>'
    for y in (55, 135):
        for x in (70, 180, 290):
            b += f'<circle cx="{x}" cy="{y}" r="24" fill="#fff" stroke="{INK}" stroke-width="1.4"/>' + tx(x, y + 5, 'Mg²⁺' if opl else 'Mg', size=14, vet=700)
    if opl:
        for x, y in [(30, 32), (125, 30), (235, 32), (335, 40), (28, 95), (98, 92), (152, 100), (210, 90), (262, 98), (330, 96), (124, 162), (236, 160)]:
            b += f'<circle cx="{x}" cy="{y}" r="5" fill="{BL}"/>'
    return svg(360, 190, b)


# ------------------------------------------------------------ bouwstenen
def ken(titel, html):
    return f'<div class="kader"><div class="kop">Ken dit · {titel}</div>{html}</div>'


def voorbeeld(titel, vraag, stappen):
    return f'<p><b>Uitgewerkt voorbeeld · {titel}.</b> {vraag}</p><ol>' + ''.join(f'<li><b>{a}:</b> {b}</li>' for a, b in stappen) + '</ol>'


def tabel(kop, rijen):
    return ('<table class="vb grid"><tr>' + ''.join(f'<th>{k}</th>' for k in kop) + '</tr>'
            + ''.join('<tr>' + ''.join('<td style="border:1px solid #94a3b8;min-width:44px">&nbsp;</td>' if c == '&nbsp;' else f'<td>{c}</td>' for c in r) + '</tr>' for r in rijen) + '</table>')


def oef(key, nr, titel, tekst, stappen, besluit, oplfig='', aso=None):
    extra = f' data-orig="{aso}" data-soort="basis"' if aso else ''
    st = ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen)
    return (f'<div class="oef" data-vrij="opl_{key}"{extra}>\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n  <div class="tekst">{tekst}</div>\n'
            f'  <div class="onder" style="margin-top:8px"></div>\n  <div class="redenering"><ol>{st}</ol>{oplfig}<div class="besluit">{besluit}</div></div>\n</div>')


def vragen(*v):
    return '<ol class="deelvragen" type="a">' + ''.join(f'<li>{x}</li>' for x in v) + '</ol>'


DOOS = 'border:2px solid #0f766e;border-radius:12px;padding:12px 16px;margin:14px 0;background:#f0fdfa'
KOP = 'font-weight:800;color:#0f766e;margin:0 0 6px'


def ontwerp(titel, probleem, eisen, vooraf, materiaal, veilig, test, reflectie, lk):
    """STEM: een oplossing ontwerpen. Vaste stappen, voor elke cursus dezelfde."""
    return (f'<div style="{DOOS}"><p style="{KOP}">🛠 Ontwerp: {titel}</p><p><b>1. Het probleem.</b> {probleem}</p><p><b>Eisen:</b></p><ul>'
            + ''.join(f'<li>{e}</li>' for e in eisen) + '</ul>'
            f'<p><b>Materiaal:</b> {materiaal}</p><p><b>Veilig en duurzaam werken.</b> {veilig}</p>'
            f'<p><b>2. Ideeën bedenken.</b> {vooraf} Schets minstens twee verschillende oplossingen in je schrift.</p>'
            f'<p><b>3. Kiezen.</b> Vergelijk je ideeën met de eisen. Welke oplossing kies je, en waarom? Gebruik de vakwoorden uit dit hoofdstuk.</p>{LIJN * 3}'
            f'<p><b>4. Maken.</b> Bouw je oplossing.</p><p><b>5. Testen.</b> {test[0]}</p>{test[1]}'
            f'<p><b>6. Verbeteren.</b> Welke eis haal je nog niet? Verander één ding en test opnieuw. Wat veranderde je, en hielp het?</p>{LIJN * 2}'
            f'<p><b>7. Voorstellen.</b> {reflectie}</p>{LIJN * 2}</div>'
            f'<div class="edi"><div class="kop">Bij het ontwerp (alleen voor de leerkracht)</div>{lk}</div>')


# ------------------------------------------------------------ inhoud
THEORIE = {   # (pagina, deel, sleutel): html (komt vóór de tool, kijkvraag, Leefwereld of Test jezelf van dat deel, of vóór 'voor')
 ('chemie-bindingen', 'deel2', 'formule'): (None,
    ken('Een formule opstellen', '<p>Bij een <b>ionverbinding</b> is de totale lading <b>nul</b>. Zoek hoeveel ionen van elke soort je nodig hebt, zodat de positieve en de negatieve ladingen samen nul zijn. Die aantallen zijn de <b>indexen</b>.</p>'
        '<p>Bij <b>twee niet-metalen</b> deelt elk atoom zoveel elektronen als het mist voor een volle schil: H mist er 1, O mist er 2, dus <b>H₂O</b>.</p>')
    + voorbeeld('Lithiumoxide', 'Welke formule heeft de stof uit lithium en zuurstof?', [
        ('Ionen', 'lithium (groep Ia) geeft 1 elektron af: Li⁺. Zuurstof (groep VIa) neemt 2 elektronen op: O²⁻.'),
        ('Lading nul', '2 keer 1+ en 1 keer 2− is samen nul. Dus zijn er 2 lithiumionen nodig voor 1 oxide-ion.'),
        ('Formule', '<b>Li₂O</b>. Het metaal staat eerst. Een index 1 schrijf je niet.')])
    + tabel(['', 'lithium', 'zuurstof'], [['Ion', 'Li⁺', 'O²⁻'], ['Aantal ionen', '2', '1']])),
 ('snelheid-3aso', 'deel5', 'vt'): ('<div class="denk testjezelf"',
    '<h3>Versnellen en vertragen op een v(t)-grafiek</h3><p>Niet elke beweging is een ERB. Een fietser die vertrekt, gaat steeds sneller. Dat zie je op een v(t)-grafiek.</p>'
    + fig(grafiek((5, 30, 0), (2, 8, 0), 't (s)', 'v (m/s)', [([(0, 0), (10, 6), (25, 6), (30, 0)], BL, 'lijn', '', None)], h=240),
          'Een fietser vertrekt, rijdt een tijd even snel en remt voor een rood licht.')
    + ken('Een v(t)-grafiek lezen', '<ul><li>De lijn <b>stijgt</b>: de snelheid wordt groter. Het voorwerp <b>versnelt</b>.</li><li>De lijn is <b>horizontaal</b>: de snelheid blijft gelijk. Het is een <b>ERB</b>, of stilstand als v = 0 m/s.</li>'
          '<li>De lijn <b>daalt</b>: de snelheid wordt kleiner. Het voorwerp <b>vertraagt</b>.</li></ul>')),
 ('krachten-3aso', 'deel6', 'wrijving'): ('<div class="kader"><div class="kop">Ken dit · Verklaren met kracht en beweging',
    ken('Wrijvingskracht', '<p>De <b>wrijvingskracht</b> F<sub>w</sub> is de kracht die een oppervlak (of de lucht) uitoefent op een voorwerp dat beweegt. Ze is <b>tegengesteld aan de beweging</b>. Het aangrijpingspunt ligt waar het voorwerp het oppervlak raakt.</p>'
        '<p>Werkt er verder geen kracht in de zin van de beweging, dan wijst de resulterende kracht tegen de beweging in: het voorwerp vertraagt.</p>')),
 ('radioactiviteit', 'deel2', 'effecten'): (None,
    ken('Effecten op organismen', '<p>Ioniserende straling slaat elektronen los uit moleculen in je cellen, ook uit het <b>DNA</b>. Daarna zijn er drie mogelijkheden: de cel <b>herstelt</b> de schade, de cel <b>sterft</b>, of de cel leeft verder met een <b>fout in het DNA</b> (een mutatie).</p>'
        '<ul><li><b>Grote dosis in korte tijd</b> (vanaf ongeveer 1000 mSv): heel veel cellen sterven tegelijk. Je wordt binnen uren of dagen ziek (stralingsziekte).</li>'
        '<li><b>Kleine dosis:</b> je merkt niets, maar een fout in het DNA kan jaren later <b>kanker</b> geven. Hoe groter de dosis, hoe groter die kans. Een fout in een geslachtscel kan je doorgeven aan je kinderen.</li></ul>')),
 ('radioactiviteit', 'deel4', 'afval'): (None,
    ken('Veiligheid en radioactief afval', '<p>In een kerncentrale nemen <b>regelstaven</b> neutronen op, voert <b>koelwater</b> de warmte af en houden dikke wanden van staal en beton de radioactieve stoffen binnen.</p>'
        '<p><b>Laagradioactief afval</b> (bv. handschoenen, filters) wordt in vaten met beton afgeschermd en honderden jaren bewaakt. <b>Hoogradioactief afval</b> (gebruikte splijtstof) is een klein volume, maar bevat bijna alle radioactiviteit. Het moet eerst jaren afkoelen in water en blijft daarna nog <b>honderdduizenden jaren</b> gevaarlijk.</p>')),
}

ONTWERP = {
 ('chemie-scheidingstechnieken', 'deel4', 'filter'): ontwerp(
    'een filter voor vuil regenwater', 'In een regenton zit water met zand, aarde en blaadjes. Je wil er de planten van de school mee water geven met een druppelslang. Vuil water verstopt de gaatjes van de slang.',
    ['Je krijgt 200 mL vuil water en maakt er minstens 150 mL helder water van.', 'Het water is zo helder dat je er een krantentitel door kan lezen.', 'De filter werkt in minder dan 10 minuten.', 'Je gebruikt zoveel mogelijk materiaal opnieuw.'],
    'Welke stoffen zitten er in het water? In welke stofeigenschap verschillen ze van water? In welke volgorde haal je ze eruit?',
    'een lege plastic fles (doorgesneden), een zeef, grind, gewassen zand, watten, koffiefilters, 2 bekerglazen, een maatcilinder, een chronometer.',
    'Drink het water nooit, ook niet als het helder is: opgeloste stoffen en bacteriën gaan door de filter. De leerkracht snijdt de flessen. Giet zand nooit in de gootsteen. Was je handen.',
    ('Meet en vul in.', tabel(['Test', 'Helder water (mL)', 'Tijd (min)', 'Kan je de titel lezen?'], [['1', '&nbsp;', '&nbsp;', '&nbsp;'], ['2', '&nbsp;', '&nbsp;', '&nbsp;']])),
    'Toon je filter aan een ander groepje. Leg per laag uit wat ze tegenhoudt en welk verschil in stofeigenschap je gebruikt.',
    '<p><b>STEM:</b> een oplossing ontwerpen voor een probleem (STEM-doel, LPD 4S), ± 1 lesuur, in groepjes van 3. Eén keer per graad volstaat; de andere vakken van 3ASO hoeven dit niet te herhalen.</p>'
    '<p><b>Vuil water:</b> 1 L kraanwater, 2 eetlepels aarde, 1 eetlepel zand, enkele blaadjes. <b>Goede oplossing:</b> van grof naar fijn: zeef, grind, zand, watten of koffiefilter. Eerst laten bezinken en decanteren is ook een goed idee. <b>Typische fout:</b> de fijnste laag bovenaan, dan verstopt de filter meteen. Heel fijne kleideeltjes kunnen erdoor: goed voor stap 6.</p>'
    '<p><b>Evalueren (niveaus):</b> eisen gebruikt bij de keuze · keuze uitgelegd met een stofeigenschap · één gerichte verbetering getest.</p>'),
 ('warmte', 'deel3', 'beker'): ontwerp(
    'een beker die warm blijft', 'Je neemt soep mee naar school. Tegen de middag is ze koud. Ontwerp een isolatie rond een beker.',
    ['Het water in de beker koelt in 15 minuten zo weinig mogelijk af, en minstens 3 °C minder dan in een beker zonder isolatie.', 'De beker past in een boekentas: hoogstens 12 cm breed.', 'Je gebruikt alleen materiaal dat anders in de vuilnisbak belandt.'],
    'Langs welke wegen verliest de beker warmte: geleiding, convectie, straling? Hoe rem je elke weg af?',
    '2 gelijke bekers, water van ± 60 °C, 2 thermometers, een chronometer, een maatcilinder, afvalmateriaal (karton, krantenpapier, bubbelfolie, aluminiumfolie, wol, een deksel).',
    'Het warme water komt van de leerkracht. Zet de bekers stabiel en ver van de rand. Na de proef sorteer je het materiaal of gebruik je het opnieuw.',
    ('Giet in beide bekers 150 mL warm water: één beker met jouw isolatie, één zonder. Lees de thermometers nauwkeurig af (tot op 0,5 °C). Noteer de temperatuur in °C.',
     tabel(['Tijd (min)', '0', '5', '10', '15', 'Daling (°C)'], [['Zonder isolatie'] + ['&nbsp;'] * 5, ['Met isolatie 1'] + ['&nbsp;'] * 5, ['Met isolatie 2'] + ['&nbsp;'] * 5])),
    'Leg aan de klas uit welk materiaal welke vorm van warmtetransport afremt, met het deeltjesmodel. Waarom is dezelfde kennis belangrijk voor de isolatie van huizen?',
    '<p><b>STEM:</b> een oplossing ontwerpen voor een probleem (STEM-doel, LPD 5S) en meetinstrumenten met de nodige nauwkeurigheid gebruiken (LPD 2S), ± 1 lesuur, in groepjes van 3. Kan in het seminarie.</p>'
    '<p><b>Verwacht:</b> een deksel helpt het meest (convectie en verdamping), daarna een laag stilstaande lucht (bubbelfolie, wol, golfkarton). Aluminiumfolie alleen helpt weinig: metaal geleidt goed; het weerkaatst wel straling. <b>Typische fout:</b> "wol geeft warmte". Wol houdt lucht vast, en lucht geleidt slecht. Beide bekers moeten met dezelfde temperatuur starten.</p>'
    '<p><b>Evalueren (niveaus):</b> eisen gebruikt bij de keuze · keuze uitgelegd met geleiding, convectie en straling · één gerichte verbetering getest.</p>'),
 ('magnetisme', 'deel4', 'elektromagneet'): ontwerp(
    'een kleine schrootkraan', 'Een sorteerbedrijf wil ijzeren deeltjes uit afval halen. Ontwerp een elektromagneet die paperclips optilt en op de juiste plaats weer loslaat.',
    ['De magneet tilt minstens 10 paperclips tegelijk op.', 'Hij laat ze los binnen 2 seconden nadat je de stroom uitzet.', 'Je gebruikt hoogstens 1,5 m draad en één batterij van 1,5 V.'],
    'Onderzoek eerst kort: hoeveel paperclips tilt de magneet op met 10, 20 en 30 windingen? Verander alleen het aantal windingen. Noteer het verband en gebruik het voor je ontwerp.',
    'een grote ijzeren spijker (en eventueel een stalen schroef), 1,5 m geïsoleerde koperdraad, een batterij van 1,5 V, plakband, paperclips.',
    'Laat de stroom hoogstens 5 seconden na elkaar lopen: de draad heeft een kleine weerstand, dus worden draad en batterij snel heet. Gebruik nooit een stopcontact of een herlaadbare batterij. Lege batterijen gaan naar een inzamelpunt.',
    ('Doe elke test 3 keer en neem het gemiddelde.', tabel(['Ontwerp', 'Windingen', 'Test 1', 'Test 2', 'Test 3', 'Gemiddeld', 'Laat hij los?'], [['1'] + ['&nbsp;'] * 6, ['2'] + ['&nbsp;'] * 6])),
    'Verklaar je beste ontwerp met de formule voor de magnetische inductie van een spoel en met weissgebieden. Welk nieuw onderzoek zou je helpen om het nog beter te maken?',
    '<p><b>STEM:</b> een oplossing ontwerpen (STEM-doel, LPD 4S), met de interactie tussen onderzoeken en ontwerpen (LPD 1S) en labovaardigheden (LPD 3S), ± 1 lesuur. Ook geschikt voor 5LaWi. Materiaal: ijzeren spijkers en draad uit een doe-het-zelfzaak volstaan.</p>'
    '<p><b>Verwacht:</b> meer windingen dicht bij elkaar geven een sterker veld (B = μ · N · I / l). Een stalen schroef blijft na het uitschakelen magnetisch en laat minder goed los dan week ijzer: weissgebieden blijven gericht. Een dubbele laag windingen houdt de spoel kort. <b>Typische fout:</b> blanke draad gebruiken, dan loopt de stroom door de spijker en niet door de windingen.</p>'
    '<p><b>Evalueren (niveaus):</b> resultaat van het vooronderzoek gebruikt · keuze uitgelegd met de formule · één gerichte verbetering getest.</p>'),
}

VB = '<p><i>De getallen zijn afgeronde voorbeeldwaarden.</i></p>'
OEF = {
 'chemie-bindingen': [('oefeningen', [
    oef('ww1', 9, 'Formules opstellen', 'Stel de chemische formule op van de stof uit deze twee elementen. Gebruik je PSE. Noteer eerst de ionen, of hoeveel elektronen elk atoom mist.'
        + vragen('natrium en zuurstof', 'magnesium en chloor', 'calcium en zuurstof', 'kalium en zwavel', 'aluminium en chloor', 'waterstof en stikstof (twee niet-metalen)') + LIJN * 6,
        [('a', 'Na⁺ en O²⁻: 2 natriumionen voor 1 oxide-ion → Na₂O'), ('b', 'Mg²⁺ en Cl⁻: 1 magnesiumion voor 2 chloride-ionen → MgCl₂'), ('c', 'Ca²⁺ en O²⁻: evenveel van elk → CaO'),
         ('d', 'K⁺ en S²⁻: 2 kaliumionen voor 1 sulfide-ion → K₂S'), ('e', 'Al³⁺ en Cl⁻: 1 aluminiumion voor 3 chloride-ionen → AlCl₃'), ('f', 'H mist 1 elektron, N mist er 3: 1 N deelt elektronen met 3 H → NH₃')],
        'De totale lading van een ionverbinding is nul. De aantallen ionen zijn de indexen.', aso='N3'),
    oef('ww2', 10, 'Tekenen: de metaalbinding in magnesium', 'Je ziet zes magnesiumatomen in een metaalrooster. Magnesium heeft de elektronenconfiguratie 2/8/2.'
        + vragen('Hoeveel elektronen geeft elk atoom af om de edelgasconfiguratie te krijgen?', 'Schrijf in elke cirkel het ion dat ontstaat.', 'Teken alle vrije elektronen als stippen tussen de ionen. Hoeveel zijn dat er?', 'Leg uit wat de ionen samenhoudt.')
        + fig(rooster(False)) + LIJN * 2,
        [('a', '2 elektronen: zo blijft 2/8 over, een volle buitenste schil'), ('b', 'Mg²⁺ in elke cirkel'), ('c', '6 · 2 = 12 vrije elektronen, verspreid over het hele rooster'), ('d', 'De vrije elektronen zijn negatief. Ze bewegen tussen de positieve ionen en trekken die aan: dat is de metaalbinding.')],
        'De elektronen horen niet bij één ion. Daarom kunnen ze bewegen en geleidt het metaal stroom.', fig(rooster(True), klasse='oplfig'), aso='N4')])],
 'spieren': [('oefeningen', [
    oef('ww1', 8, 'Uitleggen: bewust of onbewust?', 'Illustreer het verschil in aansturing tussen dwarsgestreepte en gladde spieren.'
        + vragen('Geef een voorbeeld van een dwarsgestreepte spier die je vandaag gebruikte. Waar ligt ze? Beschrijf hoe je ze aanstuurt.', 'Geef een voorbeeld van een gladde spier die nu in je lichaam werkt. Waar ligt ze? Beschrijf hoe ze aangestuurd wordt.',
                 'Waarom is het nuttig dat je de gladde spieren niet bewust moet aansturen? Leg uit met je voorbeeld.') + LIJN * 6,
        [('a', 'Bv. de biceps in mijn bovenarm, om mijn boekentas op te tillen. Ik beslis zelf: mijn hersenen sturen de spier bewust aan.'), ('b', 'Bv. de spieren in de wand van mijn darmen. Ze duwen het voedsel verder. Dat gebeurt onbewust: ik kan het niet starten of stoppen met mijn wil.'),
         ('c', 'Bv. de darmen werken dag en nacht, ook als ik slaap. Moest ik er bewust aan denken, dan zou de vertering stoppen als ik iets anders doe.')],
        'Dwarsgestreepte skeletspieren: bewust (ook bij reflexen). Gladde spieren: altijd onbewust.', aso='N1')])],
 'receptoren-organismen': [('oefeningen', [
    oef('ww1', 5, 'Uitleggen: van prikkel tot reactie', 'Leg in volledige zinnen uit hoe het organisme de prikkel opvangt en wat er daarna gebeurt. Gebruik de woorden <b>prikkel</b> en <b>receptor</b>.'
        + vragen('Een slang vindt een muis in het donker.', 'Een kamerplant groeit scheef naar het raam.', 'Wat is hetzelfde bij de slang en de plant? Wat is het grote verschil?') + LIJN * 6,
        [('a', 'De muis is warmer dan de omgeving. Die warmte is de prikkel. Thermoreceptoren in de putjes van de slang vangen ze op. De slang weet waar de muis zit en bijt.'),
         ('b', 'Het licht van één kant is de prikkel. Fotoreceptoren in de top van de stengel vangen het op. De schaduwkant groeit daarna sneller, dus buigt de stengel naar het licht: fototropie.'),
         ('c', 'Hetzelfde: een receptor vangt een prikkel op en er volgt een reactie. Verschil: de slang heeft zenuwen en spieren en reageert snel; de plant heeft die niet en reageert traag, door te groeien.')],
        'Altijd dezelfde weg: prikkel → receptor → reactie.', aso='N1')])],
 'coordinatie': [('oefeningen', [
    oef('ww1', 9, 'Analyseren: insuline, wetenschap en maatschappij', 'De tabel toont hoe de behandeling van diabetes type 1 veranderde.'
        + tabel(['Periode', 'Wat kon men?', 'Gevolg voor de patiënt'], [['vóór 1922', 'geen behandeling', 'de meeste patiënten stierven jong'], ['vanaf 1922', 'insuline uit de alvleesklier van dieren', 'patiënten blijven leven, met prikken elke dag'],
                 ['vanaf 1982', 'insuline gemaakt door bacteriën', 'genoeg insuline voor veel meer mensen'], ['vandaag', 'een sensor meet de bloedsuiker, een pomp geeft insuline', 'minder prikken en vrijer leven']])
        + vragen('Welk probleem in de maatschappij zette wetenschappers aan het werk?', 'Kies twee rijen. Hoe veranderde de wetenschap of de techniek het leven van patiënten?', 'Vergelijk de sensor en de pomp met je lichaam: welk toestel doet het werk van de receptor, en welk dat van de alvleesklier?',
                 'Sensoren en pompen zijn duur. Geef één voordeel en één nadeel als de maatschappij ze voor iedereen betaalt.', 'Trek een besluit in één zin: hoe beïnvloeden wetenschap en maatschappij elkaar?') + LIJN * 7,
        [('a', 'Mensen met diabetes type 1 stierven, omdat hun alvleesklier geen insuline maakt.'), ('b', 'Bv. vanaf 1922 bleven patiënten leven dankzij insuline van dieren. Vanaf 1982 maakten bacteriën insuline: er was genoeg voor veel meer mensen.'),
         ('c', 'De sensor is de receptor: hij meet de bloedsuiker. De pomp doet het werk van de alvleesklier: ze geeft insuline af. Samen zorgen ze voor negatieve feedback.'),
         ('d', 'Voordeel: ook wie weinig geld heeft, krijgt een goede behandeling. Nadeel: dat geld kan niet naar iets anders gaan. (Andere goede redenen zijn ook juist.)'),
         ('e', 'Een probleem in de maatschappij geeft onderzoek, en het resultaat van dat onderzoek verandert het leven van mensen.')],
        'Wisselwerking: de invloed gaat in twee richtingen.', aso='N1')])],
 'snelheid-3aso': [('oefeningen', [
    oef('ww1', 11, 'Grafiek: een v(t)-grafiek lezen', 'Je ziet de v(t)-grafiek van een tram.'
        + fig(grafiek((10, 60, 0), (5, 20, 0), 't (s)', 'v (m/s)', [([(0, 0), (10, 15), (40, 15), (50, 0), (60, 0)], BL, 'lijn', '', None)], h=250))
        + vragen('Beschrijf de beweging in elk van de vier stukken. Kies uit: versnellen, vertragen, ERB, stilstand.', 'Hoe groot is de snelheid van de tram op 25 s?', 'In welke stukken is de resulterende kracht op de tram 0 N? Leg uit.', 'Een leerling zegt: "Tussen 10 s en 40 s staat de tram stil, want de lijn is horizontaal." Klopt dat?') + LIJN * 4,
        [('a', '0–10 s: versnellen (de lijn stijgt) · 10–40 s: ERB (horizontaal) · 40–50 s: vertragen (de lijn daalt) · 50–60 s: stilstand (v = 0 m/s)'), ('b', '15 m/s'),
         ('c', 'tussen 10 s en 40 s en tussen 50 s en 60 s: de snelheid verandert daar niet, dus is F<sub>r</sub> = 0 N (traagheidswet)'), ('d', 'Nee. Dit is een v(t)-grafiek: horizontaal betekent dat de snelheid gelijk blijft. De tram rijdt 15 m/s. Alleen in een x(t)-grafiek betekent horizontaal stilstand.')],
        'Kijk altijd eerst naar de as: staat er x of v?', aso='N1')])],
 'stroomkring': [('oefeningen', [
    oef('ww1', 13, 'Analyseren: een weerstand en een lampje', 'In een proef meet je de stroomsterkte door een weerstand A en door een lampje B bij verschillende spanningen.'
        + tabel(['Spanning (V)', '1,5', '3,0', '4,5', '6,0'], [['Stroomsterkte door A (A)', '0,05', '0,10', '0,15', '0,20'], ['Stroomsterkte door B (A)', '0,10', '0,15', '0,18', '0,20']])
        + fig(grafiek((1.5, 7.5, 1), (0.05, 0.25, 2), 'U (V)', 'I (A)', [([(0, 0), (1.5, .05), (3, .10), (4.5, .15), (6, .20)], RO, 'beide', 'A', (4.5, .115)), ([(0, 0), (1.5, .10), (3, .15), (4.5, .18), (6, .20)], BL, 'beide', 'B', (3, .172))]))
        + vragen('Wat gebeurt er met de stroomsterkte door A als de spanning verdubbelt? En door B?', 'Deel bij elke meting de spanning door de stroomsterkte. Wat stel je vast bij A? En bij B?', 'Welk besluit trek je over de wet van Ohm voor A en voor B?',
                 'Voorspel de stroomsterkte door A bij 9,0 V. Waarom kan je dat voor B niet op dezelfde manier?') + LIJN * 5,
        [('a', 'A: verdubbelt ook (0,05 A → 0,10 A). B: stijgt, maar minder dan het dubbele (0,10 A → 0,15 A).'), ('b', 'A: altijd 30 Ω. B: 15 Ω, 20 Ω, 25 Ω, 30 Ω: de weerstand wordt groter.'),
         ('c', 'A volgt de wet van Ohm: U en I zijn recht evenredig, de grafiek is een rechte door de oorsprong. B niet: het lampje wordt warmer en zijn weerstand stijgt.'),
         ('d', f'I = {FR("U", "R")} = {FR("9,0 V", "30 Ω")} = 0,30 A. Bij B verandert de weerstand met de spanning, dus ken je de weerstand bij 9,0 V niet.')],
        'Is U gedeeld door I bij elke meting gelijk, dan geldt de wet van Ohm.'),
    oef('ww2', 14, 'Verklaren: hoe word je beschermd?', 'Schrijf telkens een ketting van oorzaak naar gevolg, met <b>daardoor</b>, <b>dus</b> of <b>omdat</b>.'
        + vragen('In een wasmachine raakt een stroomdraad de metalen kast. Verklaar hoe de aarding en de verliesstroomschakelaar je beschermen als je de kast aanraakt.', 'In een oude verlengkabel raken twee blanke draden elkaar. Verklaar hoe de automatische zekering een brand voorkomt.') + LIJN * 7,
        [('a', 'De kast komt onder spanning. Door de aarding loopt de stroom van de kast naar de grond, want die weg heeft een veel kleinere weerstand dan je lichaam. Daardoor komt er minder stroom terug dan er vertrekt. De verliesstroomschakelaar merkt dat verschil en onderbreekt de kring. Dus gaat er geen gevaarlijke stroom door je lichaam.'),
         ('b', 'De stroom gaat rechtstreeks van de ene draad naar de andere. Omdat de weerstand bijna nul is, wordt de stroomsterkte heel groot (wet van Ohm). Door het joule-effect worden de draden heel heet. De automatische zekering onderbreekt de kring zodra de stroom te groot is, dus kunnen de draden geen brand veroorzaken.')],
        'Zekering: beschermt tegen een te grote stroom in de leiding. Aarding en verliesstroomschakelaar: beschermen jou.')])],
 'energie-systemen': [('oefeningen', [
    oef('ww1', 16, 'Analyseren: zon, wind en de pompcentrale', 'De tabel toont voor een zonnige lentedag hoeveel elektrisch vermogen België gebruikt en hoeveel zon en wind leveren, in gigawatt (GW).'
        + tabel(['Uur', '0', '4', '8', '12', '16', '20'], [['Gebruik', '7', '6', '9', '9', '10', '11'], ['Zon en wind', '3', '3', '5', '12', '8', '3']]) + VB
        + vragen('Op welk uur is er een overschot? Hoe groot is het?', 'Op welk uur is het tekort het grootst? Waardoor komt dat?', 'Wanneer pompt de pompcentrale van Coo water omhoog, en wanneer laat ze het naar beneden stromen? Verklaar met de energieomzettingen.',
                 'Bedenk twee manieren waarop gezinnen of bedrijven kunnen helpen. Geef bij elke manier één voordeel en één nadeel.', 'Trek een besluit: waarom heeft een land met veel zonne- en windenergie nieuwe techniek én ander gedrag nodig?') + LIJN * 7,
        [('a', 'Om 12 uur: 12 GW − 9 GW = 3 GW te veel.'), ('b', 'Om 20 uur: 11 GW − 3 GW = 8 GW te weinig. De zon is onder en veel mensen koken en verlichten hun huis.'),
         ('c', 'Rond 12 uur pompt ze: elektrische energie → gravitationele potentiële energie. Rond 20 uur stroomt het water door de turbine: gravitationele potentiële energie → kinetische energie → elektrische energie.'),
         ('d', 'Bv. de wasmachine of de elektrische auto laten werken rond de middag: goedkoper en minder tekort, maar je moet plannen. Een thuisbatterij: stroom voor ’s avonds, maar duur en er zijn grondstoffen voor nodig.'),
         ('e', 'Zon en wind leveren niet op het moment dat we de energie nodig hebben. Daarom moeten we energie opslaan (techniek) of op een ander moment gebruiken (gedrag).')],
        'De techniek verandert ons gedrag, en onze keuzes sturen welke techniek er komt.')])],
 'lorentzkracht': [('oefeningen', [
    oef('ww1', 11, 'Analyseren: metingen aan een draad', 'Een draad ligt loodrecht op een homogeen magnetisch veld. Je meet de lorentzkracht op de draad. In reeks 1 is de lengte in het veld 5,0 cm. In reeks 2 is de stroomsterkte 2,0 A.'
        + tabel(['Reeks 1 · stroomsterkte (A)', '1,0', '2,0', '3,0', '4,0'], [['Lorentzkracht (mN)', '4,1', '7,9', '12,1', '16,0']])
        + tabel(['Reeks 2 · lengte (cm)', '2,5', '5,0', '10,0'], [['Lorentzkracht (mN)', '4,0', '7,9', '16,1']])
        + fig(grafiek((1, 5, 1), (4, 20, 0), 'I (A)', f'F (mN)', [([(1, 4.1), (2, 7.9), (3, 12.1), (4, 16.0)], BL, 'punten', '', None)], h=250), 'Reeks 1: de lorentzkracht in functie van de stroomsterkte.')
        + vragen('Welk verband zie je tussen de lorentzkracht en de stroomsterkte? Waarop steun je?', 'Welk verband zie je tussen de lorentzkracht en de lengte?', 'De punten liggen niet precies op een rechte. Hoe komt dat?', 'Bepaal de grootte van het magnetisch veld met de meting bij 4,0 A.', 'Voorspel de lorentzkracht bij 5,0 A en 10,0 cm.'),
        [('a', 'Recht evenredig: bij 2 keer zoveel stroom is de kracht ongeveer 2 keer zo groot, bij 4 keer zoveel ongeveer 4 keer. De punten liggen bij een rechte door de oorsprong.'), ('b', 'Ook recht evenredig: 2 keer zo lang geeft ongeveer 2 keer zoveel kracht.'), ('c', 'Elke meting heeft een kleine meetfout.'),
         ('d', f'B = {FR("F<sub>L</sub>", "I · l")} = {FR("16,0 · 10⁻³ N", "4,0 A · 0,050 m")} = 0,080 T'), ('e', 'F<sub>L</sub> = B · I · l = 0,080 T · 5,0 A · 0,100 m = 0,040 N'),
         ('Afronden', 'het gegeven met de minste beduidende cijfers heeft er 2: 0,080 T en 0,040 N')],
        'De metingen passen bij F<sub>L</sub> = B · I · l: recht evenredig met de stroomsterkte en met de lengte.')])],
 'atoommodel': [('oefeningen', [
    oef('ww1', 14, 'Illustreren: moderne fysica in je leven', 'Illustreren is beschrijven met een voorbeeld.'
        + vragen('Kies één toestel uit de tabel in deel 5 dat je zelf gebruikt. Beschrijf hoe het werkt met een idee uit de kwantumfysica.',
                 'De relativiteitstheorie zegt dat tijd niet overal even snel loopt. Door de snelheid van een gps-satelliet loopt zijn klok 7 μs per dag trager dan op aarde. Omdat de zwaartekracht daar kleiner is, loopt ze 45 μs per dag sneller. Bereken het verschil per dag. Illustreer ermee waarom je gsm de relativiteitstheorie nodig heeft om je plaats te bepalen.') + LIJN * 6,
        [('a', 'Bv. de camera van mijn gsm. Licht bestaat uit fotonen. Een foton maakt in de sensor een elektron vrij (foto-elektrisch effect). Die elektronen geven een elektrisch signaal, en daarvan maakt de chip een foto.'),
         ('b', '45 μs − 7 μs = 38 μs per dag sneller. De gsm berekent de afstand tot de satelliet uit de reistijd van een radiosignaal, dat met de lichtsnelheid beweegt. Een kleine fout in de tijd geeft een grote fout in de afstand. Zonder correctie zou de plaats al na één dag kilometers fout zijn.')],
        'Zonder kwantumfysica geen chip, zonder relativiteit geen juiste gps.')])],
 'radioactiviteit': [('oefeningen', [
    oef('ww1', 11, 'Beschrijven: wat doet straling met je cellen?', 'Gebruik de woorden <b>cel</b>, <b>DNA</b> en <b>dosis</b>.'
        + vragen('Beschrijf stap voor stap hoe ioniserende straling jaren later kanker kan geven.', 'Persoon A krijgt een CT-scan: 10 mSv. Persoon B krijgt bij een ongeval 3000 mSv in enkele minuten. Beschrijf voor elk welke gevolgen je verwacht. Vergelijk ook met de achtergrond in België (4 à 5 mSv per jaar).',
                 'Waarom is dezelfde dosis minder gevaarlijk als ze over veel jaren gespreid is?') + LIJN * 6,
        [('a', 'De straling slaat elektronen los uit moleculen in de cel. Daardoor raakt het DNA beschadigd. Herstelt de cel dat niet goed, dan blijft er een fout in het DNA. De cel deelt en geeft de fout door. Jaren later kan ze ongecontroleerd delen: kanker.'),
         ('b', 'A: ongeveer 2 jaar achtergrond. A merkt niets; de kans op kanker stijgt een heel klein beetje. B: honderden jaren achtergrond in één keer. Heel veel cellen sterven tegelijk: B wordt snel ernstig ziek (stralingsziekte), en overleeft het misschien niet.'),
         ('c', 'Bij een gespreide dosis krijgen de cellen de tijd om de schade te herstellen.')],
        'Grote dosis in korte tijd: snel ziek. Kleine dosis: een iets grotere kans op kanker, later.'),
    oef('ww2', 12, 'Analyseren: kernenergie en de maatschappij', 'Elke manier om elektriciteit te maken heeft voordelen en nadelen. De uitstoot is gerekend over de hele levensduur, ook het bouwen en afbreken (mediaan, IPCC 2014).'
        + tabel(['Bron', 'Uitstoot (g CO₂-equivalent per kWh)', 'Levert op elk moment?', 'Wat blijft er over?'], [['steenkool', '820', 'ja', 'CO₂, fijn stof, as'], ['aardgas', '490', 'ja', 'CO₂'], ['zonnepanelen (groot park)', '48', 'nee, alleen overdag', 'oude panelen'], ['kernsplijting', '12', 'ja', 'radioactief afval'], ['wind op land', '11', 'nee, alleen bij wind', 'oude wieken']])
        + vragen('Welke bronnen stoten het meest uit? Wat hebben die gemeen?', 'Kernsplijting en wind stoten bijna evenveel uit. Waarin verschillen ze?', 'In hoogradioactief afval zit onder andere plutonium-239, met een halveringstijd van 24 000 jaar. Welk deel blijft er over na 72 000 jaar? Beschrijf wat dat betekent voor de mensen na ons.',
                 'Geef één argument voor en één argument tegen kernsplijting. Steun op de tabel.', 'Geef een voorbeeld van hoe de maatschappij het onderzoek in de kernfysica stuurt, en een voorbeeld van hoe de kernfysica de maatschappij verandert.') + LIJN * 7,
        [('a', 'Steenkool en aardgas: allebei fossiele brandstoffen die je verbrandt.'), ('b', 'Kernsplijting levert op elk moment, maar geeft radioactief afval. Wind levert alleen als het waait, zonder radioactief afval.'),
         ('c', '72 000 jaar = 3 halveringstijden: (½)³ = ⅛. Zelfs dan is er nog een achtste over. Het afval moet dus honderdduizenden jaren veilig bewaard worden, door mensen die er zelf geen stroom van kregen.'),
         ('d', 'Voor: weinig CO₂-uitstoot en stroom op elk moment. Tegen: afval dat heel lang gevaarlijk blijft. (Andere argumenten zijn ook juist als ze op gegevens steunen.)'),
         ('e', 'Bv. de vraag naar energie zonder CO₂ en zonder langlevend afval zorgt voor onderzoek naar kernfusie. Omgekeerd: door de kernfysica kunnen ziekenhuizen kanker opsporen en behandelen.')],
        'Eerst de gegevens vergelijken, dan pas een standpunt.')])],
}

SLEE_VRAAG = ('<!--ww:slee--><p><b>Teken.</b> Een slee glijdt over sneeuw naar rechts. Niemand trekt nog. De wrijvingskracht op de slee is 30 N. Teken de wrijvingskracht vanuit de stip (1 cm ≙ 10 N). Wordt de snelheidsvector even later langer of korter? Leg uit.</p>'
              + fig(slee(False), klasse='figuur opschaal') + '<!--/ww:slee-->')
SLEE_OPL = ('<li><!--ww:sleeopl--><span class="stap">slee</span> F<sub>w</sub>: 30 N : 10 N = 3 → 3 cm naar links, tegen de beweging in. De resulterende kracht wijst tegen de beweging in: de snelheidsvector wordt korter, de slee vertraagt.<!--/ww:sleeopl--></li>', fig(slee(True), klasse='oplfig opschaal'))

B = lambda t: f'<b>{t}</b>'
DOELEN = {   # (pagina, sectie): [(oud of None = achteraan toevoegen, nieuw)]
 ('chemie-bindingen', 'lesdoelen'): [(f'uitleggen hoe een {B("metaalbinding")} in elkaar zit', f'een {B("metaalbinding")} opstellen als streven naar de edelgasconfiguratie'),
                                     (None, f'de {B("chemische formule")} van een binaire stof opstellen')],
 ('spieren', 'lesdoelen'): [(f'met voorbeelden illustreren welke spieren je {B("bewust")} aanstuurt en welke {B("onbewust")}', f'met voorbeelden het verschil in aansturing illustreren tussen dwarsgestreepte spieren ({B("bewust")}) en gladde spieren ({B("onbewust")})')],
 ('receptoren-organismen', 'lesdoelen'): [(1, f'met een voorbeeld uitleggen hoe een {B("dier")} een prikkel opvangt met een receptor'), (2, f'met een voorbeeld uitleggen hoe een {B("plant")} een prikkel opvangt en erop reageert')],
 ('snelheid-3aso', 'lesdoelen_d3'): [(None, f'uit een v(t)-grafiek afleiden of een voorwerp {B("versnelt")}, {B("vertraagt")} of even snel beweegt')],
 ('krachten-3aso', 'lesdoelen_d4'): [(None, f'de {B("wrijvingskracht")} als vector tekenen')],
 ('radioactiviteit', 'lesdoelen'): [(None, f'de {B("effecten")} van ioniserende straling op organismen beschrijven'), (None, f'de veiligheid van een kerncentrale en het omgaan met {B("radioactief afval")} beschrijven')],
 ('lorentzkracht', 'lesdoelen'): [],
}


TOOLS = {   # dezelfde lesdoelen in het lesdoelenpaneel van de tools (doelen_uit_cursus.py koppelt niet alles juist): (oud, nieuw) of (na, None, erbij)
 'chemie-samenstelling.html': [(DOELEN[('chemie-bindingen', 'lesdoelen')][0][0], DOELEN[('chemie-bindingen', 'lesdoelen')][0][1]),
                               ('metaalbinding</b> opstellen', None, DOELEN[('chemie-bindingen', 'lesdoelen')][1][1])],
 'snelheid-3aso.html': [('v(t)-grafiek</b> van een ERB', None, DOELEN[('snelheid-3aso', 'lesdoelen_d3')][0][1])],
 'krachten-beweging-3aso.html': [('traagheidsbeginsel</b> uitleggen', None, DOELEN[('krachten-3aso', 'lesdoelen_d4')][0][1])],
 'kernfysica.html': [('wisselwerking analyseren', None, n[1]) for n in reversed(DOELEN[('radioactiviteit', 'lesdoelen')])],
}


def tools():
    for f, l in TOOLS.items():
        p = R / f; s = s0 = p.read_text(encoding='utf-8')
        for x in l:
            if len(x) == 2:
                if x[1] not in s: assert x[0] in s, (f, x[0]); s = s.replace(x[0], x[1], 1)
            elif x[2] not in s:
                i = s.index(x[0]); k = s.index('</li>', i) + 5
                s = s[:k] + f'<li>{x[2]};</li>' + s[k:]
                s = re.sub(r'\.</li>(<li>%s);</li>' % re.escape(x[2]), r';</li>\1.</li>', s)
        if s != s0: p.write_text(s, encoding='utf-8')
        print(f, 'aangepast' if s != s0 else 'ongewijzigd')


# ------------------------------------------------------------ plaatsen
def schoon(s):
    s = re.sub(r'<li><!--ww:sleeopl-->.*?<!--/ww:sleeopl--></li>', '', s, flags=re.S)
    s = re.sub(r'<!--ww:sleefig-->.*?<!--/ww:sleefig-->', '', s, flags=re.S)
    return re.sub(r'<!--ww:([\w-]+)-->.*?<!--/ww:\1-->', '', s, flags=re.S)


def sectie(s, id_):
    m = re.search(r'<section[^>]*id="%s"[^>]*>' % id_, s); assert m, id_
    return m.end(), s.index('</section>', m.end())


def in_deel(s, deel, key, html, voor=None):
    i, j = sectie(s, deel)
    if voor:
        k = s.find(voor, i, j); assert k > 0, (deel, voor)
    else:
        merk = ('<!--onderzoek-->', '<!--ww:', '<div class="kijk"', '<!--leefwereld-->', '<div class="denk testjezelf"')
        k = min([x for x in (s.find(m, i, j) for m in merk) if x > 0] or [j])
        if key.startswith('o-'):      # een ontwerp sluit het deel af, vlak vóór Test jezelf
            k = s.find('<div class="denk testjezelf"', i, j); k = k if k > 0 else j
        else:                         # theorie: vóór de toolknop
            t = s.rfind('<a class="toolknop"', i, k)
            if t > 0: k = t
    return s[:k] + f'<!--ww:{key}-->{html}<!--/ww:{key}-->' + s[k:]


def doelen(s, sec, lijst):
    i, j = sectie(s, sec); u = s.index('<ul class="doelen"', i); a = s.index('>', u) + 1; b = s.index('</ul>', a)
    li = re.findall(r'<li[^>]*>.*?</li>', s[a:b], re.S)
    kaal = [re.sub(r'^<li[^>]*>|[;.]?</li>$', '', x) for x in li]; attr = [re.match(r'<li[^>]*>', x)[0] for x in li]
    n0, wissel, nieuw = len(li), [], []
    for oud, nw in lijst:
        if nw in kaal: continue
        if oud is None: kaal.append(nw); attr.append('<li>'); nieuw.append(nw)
        else:
            k = oud - 1 if isinstance(oud, int) else kaal.index(oud)
            wissel.append((kaal[k], nw)); kaal[k] = nw
    if not wissel and not nieuw: return s
    s = s[:a] + ''.join(f'{at}{t}{"." if x == len(kaal) - 1 else ";"}</li>' for x, (at, t) in enumerate(zip(attr, kaal))) + s[b:]
    # de checklist onderaan (helder.py maakt dezelfde regels)
    i, j = sectie(s, 'samenvatting')
    blok = s[i:j]
    for o, n in wissel:
        assert f'Ik kan {o}.' in blok, o
        blok = blok.replace(f'Ik kan {o}.', f'Ik kan {n}.', 1)
    if nieuw:
        vorig = kaal[len(kaal) - len(nieuw) - 1]; anker = f'Ik kan {vorig}.</li>'
        assert anker in blok, vorig
        blok = blok.replace(anker, anker + ''.join(f'<li>☐ Ik kan {n}.</li>' for n in nieuw), 1)
    return s[:i] + blok + s[j:]


def main():
    pags = {k[0] for k in THEORIE} | {k[0] for k in ONTWERP} | set(OEF) | {k[0] for k in DOELEN}
    for pag in sorted(pags):
        p = R / f'cursus-{pag}.html'; s0 = p.read_text(encoding='utf-8'); s = schoon(re.sub(r'<!--route-->.*?<!--/route-->', '', s0, flags=re.S))   # route.py zet de route daarna terug
        for (g, deel, key), (voor, html) in THEORIE.items():
            if g == pag: s = in_deel(s, deel, key, html, voor)
        for (g, deel, key), html in ONTWERP.items():
            if g == pag: s = in_deel(s, deel, 'o-' + key, html)
        for sec, blokken in OEF.get(pag, []):
            i, j = sectie(s, sec); k = s.find('<!--waarfout-->', i, j)
            if pag == 'snelheid-3aso':       # deze sectie heeft geen W's: na oefening 10, vóór de gemengde oefeningen
                k = s.index('<div class="oef"', s.index('<span class="nr">10</span>', i))
                k = min(x for x in (k, s.find('<!--gem-->', i, j), s.find('<h3', i, j)) if x > 0)
            assert k > 0, pag
            s = s[:k] + '<!--ww:oef-->' + ''.join(blokken) + '<!--/ww:oef-->' + s[k:]
        if pag == 'krachten-3aso':
            i = s.index('<span class="nr">21</span>Het beweegt al'); t = s.index('</div>\n  <div class="onder"', i)
            s = s[:t] + SLEE_VRAAG + s[t:]
            r = s.index('<div class="redenering"><ol>', i); e = s.index('</ol>', r)
            s = s[:e] + SLEE_OPL[0] + '</ol><!--ww:sleefig-->' + SLEE_OPL[1] + '<!--/ww:sleefig-->' + s[e + 5:]
        if pag == 'stroomkring':
            oud = 'schakelt uit als er stroom "weglekt", bv. door je lichaam.'
            extra = ' Hij vergelijkt de stroom die vertrekt met de stroom die terugkomt.'
            assert oud in s
            if oud + extra not in s: s = s.replace(oud, oud + extra, 1)
        for (g, sec), l in DOELEN.items():
            if g == pag and l: s = doelen(s, sec, l)
        for sl in sorted(set(re.findall(r'data-vrij="(opl_ww\d+)"', s))):
            if f'  {sl}:' not in s:
                assert '  samenvatting: false,' in s, pag
                s = s.replace('  samenvatting: false,', f'  {sl}: false,            // oplossing oefening op het werkwoord van het leerplan\n  samenvatting: false,', 1)
        if s != s0: p.write_text(s, encoding='utf-8')
        print(pag, 'aangepast' if s != s0 else 'ongewijzigd')


if __name__ == '__main__':
    main()
    tools()
