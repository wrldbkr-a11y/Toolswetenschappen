"""STEM: één volledig onderzoek per cursus, met de stappen en woorden van de eerste graad
(leerplan I-Nat-a, LPD 1: onderzoeksvraag, hypothese, onderzoeksplan, waarnemen en gegevens verzamelen,
analyseren, besluit, reflecteren en communiceren). Variabelen zijn nieuw in de 2de graad: in het 3de jaar
staat er een korte uitleg bij. December 2026.

Onderzoeken:
  3ASO fysica  · Veerkracht (cursus-krachten-3aso, deel10)        · veer en massastukken
  3ASO chemie  · Soorten mengsels (cursus-chemie-mengsels, deel2) · suiker oplossen en temperatuur
  3ASO biologie· Impulsgeleiding (cursus-zenuwstelsel, deel5)     · reactietijd met een lat
  3NW          · Wrijving (cursus-zwaartekracht-wrijving-veer)    · remmen met de fiets (vervangt de vroegere proef)
  4NW          · Archimedes (cursus-archimedes, deel2)            · het PhET-onderzoek in expertgroepen krijgt de stappen
  5Wet         · Verval van kernen (deel4) · dobbelstenen; Inductie (deel1) · PhET Faraday's Law
Idempotent: een blok tussen <!--onderzoek--> en <!--/onderzoek--> wordt vervangen. Daarna lettertype.py."""
import re
from pathlib import Path
R = Path(__file__).resolve().parents[2]

DOOS = 'border:2px solid #0f766e;border-radius:12px;padding:12px 16px;margin:14px 0;background:#f0fdfa'
KOP = 'font-weight:800;color:#0f766e;margin:0 0 6px'
LIJN = '<p class="papier">' + '.' * 150 + '</p>'
VAR_NIEUW = ('<p><i>Nieuw: variabelen.</i> In een eerlijk onderzoek verander je maar één ding: de <b>onafhankelijke variabele</b>. '
             'Wat je meet, is de <b>afhankelijke variabele</b>. Al de rest hou je gelijk: de <b>constanten</b>. '
             'Zo weet je zeker wat de oorzaak is van wat je meet.</p>')


def lijnen(n):
    return LIJN * n


def tabel(kop, rijen, n_leeg):
    th = ''.join(f'<th>{k}</th>' for k in kop)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rijen)
    tr += ''.join('<tr>' + '<td>&nbsp;</td>' * len(kop) + '</tr>' for _ in range(n_leeg))
    return f'<table class="vb grid"><tr>{th}</tr>{tr}</table>'


def blok(titel, intro, vraag, hyp, verander, meet, gelijk, materiaal, werkwijze, veilig, gegevens, analyse, besluit, reflectie,
         lk, nieuw=False, stappen=None):
    """Een volledig onderzoek in de 7 stappen van de eerste graad."""
    plan = (VAR_NIEUW if nieuw else '') + (
        '<ul>'
        f'<li>Wat verander je? (onafhankelijke variabele) {verander or "……………………………………"}</li>'
        f'<li>Wat meet je? (afhankelijke variabele) {meet or "……………………………………"}</li>'
        f'<li>Wat hou je gelijk? (constanten) {gelijk or "……………………………………"}</li></ul>')
    if materiaal: plan += f'<p><b>Materiaal:</b> {materiaal}</p>'
    if werkwijze: plan += '<p><b>Werkwijze:</b></p><ol>' + ''.join(f'<li>{w}</li>' for w in werkwijze) + '</ol>'
    if veilig: plan += f'<p><b>Veilig en duurzaam werken.</b> {veilig}</p>'
    s = (f'<div style="{DOOS}"><p style="{KOP}">🔬 Onderzoek: {titel}</p>{intro}'
         f'<p><b>1. Onderzoeksvraag.</b> {vraag}</p>'
         f'<p><b>2. Hypothese.</b> {hyp}</p>{lijnen(2)}'
         f'<p><b>3. Onderzoeksplan.</b></p>{plan}'
         f'<p><b>4. Waarnemen en gegevens verzamelen.</b></p>{gegevens}'
         f'<p><b>5. Analyseren.</b> {analyse}</p>{lijnen(3)}'
         f'<p><b>6. Besluit.</b> {besluit}</p>{lijnen(2)}'
         f'<p><b>7. Reflecteren en communiceren.</b> {reflectie}</p>{lijnen(3)}</div>')
    s += f'<div class="edi"><div class="kop">Bij het onderzoek (alleen voor de leerkracht)</div>{lk}</div>'
    return '<!--onderzoek-->' + s + '<!--/onderzoek-->'


HYP = '"Ik denk dat …, omdat …". Een hypothese is een beredeneerde verwachting: ze mag fout zijn.'
BESLUIT = 'Klopt je hypothese? Beantwoord de onderzoeksvraag in één of twee zinnen.'

# ---------------------------------------------------------------- 3ASO fysica · veer
VEER_3ASO = blok(
    'hoe ver rekt een veer uit?', '<p>Je hangt telkens een massastuk meer aan een veer en meet hoeveel ze uitrekt.</p>',
    'Hoe hangt de uitrekking van een veer af van de kracht waarmee je eraan trekt?', HYP,
    '', '', '', 'een veer aan een statief, massastukken van 50 g (zwaartekracht ± 0,5 N per stuk), een lat.',
    ['Meet de lengte van de veer zonder massastuk: de beginlengte.', 'Hang 1 massastuk aan de veer. Meet de lengte en bereken de uitrekking: lengte − beginlengte.',
     'Herhaal met 2, 3, 4 en 5 massastukken.'],
    'Hang niet meer dan 5 massastukken aan de veer: anders blijft ze uitgerekt en is ze kapot. Hou je voeten weg onder de massastukken.',
    tabel(['Aantal massastukken', 'Kracht (N)', 'Lengte (cm)', 'Uitrekking (cm)'], [['0', '0', '', '0'], ['1', '0,5', '', ''], ['2', '1,0', '', ''], ['3', '1,5', '', ''], ['4', '2,0', '', ''], ['5', '2,5', '', '']], 0),
    'Teken de grafiek: de uitrekking in functie van de kracht. Wordt de uitrekking 2 keer zo groot als de kracht 2 keer zo groot wordt?',
    BESLUIT, 'Wat kon je niet precies meten? Hoe maak je je metingen betrouwbaarder? Vertel je besluit aan je buur in één zin met de woorden <b>kracht</b> en <b>uitrekking</b>.',
    '<p><b>STEM:</b> onderzoek voeren met een wetenschappelijke methode (STEM-doel, LPD 1S), ± 1 lesuur, in groepjes van 2 of 3. Stappen en woorden zoals in de eerste graad; variabelen zijn nieuw.</p>'
    '<p><b>Verwacht:</b> een rechte door de oorsprong: de uitrekking is recht evenredig met de kracht (zolang de veer elastisch blijft). <b>Typische fout:</b> de lengte noteren in plaats van de uitrekking.</p>',
    nieuw=True)

# ---------------------------------------------------------------- 3ASO chemie · suiker oplossen
SUIKER_3ASO = blok(
    'hoe snel lost suiker op?', '<p>Een suikerklontje in water lost op: je krijgt een oplossing. Lost het sneller op in warm water?</p>',
    'Hoe hangt de tijd die een suikerklontje nodig heeft om op te lossen af van de temperatuur van het water?', HYP,
    '', '', '', '3 bekerglazen, een maatcilinder, water van ± 10 °C, ± 20 °C en ± 50 °C, een thermometer, 3 suikerklontjes, een chronometer.',
    ['Giet in elk bekerglas 100 mL water. Meet de temperatuur.', 'Leg in elk bekerglas tegelijk één suikerklontje. Roer niet.',
     'Meet de tijd tot het klontje volledig opgelost is: je ziet geen korrels meer.'],
    'Het warme water komt van de leerkracht. Draag een veiligheidsbril. Je proeft niets in het labo. Na de proef giet je de suikeroplossing in de gootsteen en spoel je het materiaal.',
    tabel(['Temperatuur (°C)', 'Tijd tot het klontje opgelost is (s)', 'Wat zie je?'], [], 3),
    'Rangschik de temperaturen van kort naar lang oplossen. Wat gebeurt er met de tijd als het water warmer is?',
    BESLUIT, 'Waren alle klontjes even groot? Was het water overal even warm tijdens de proef? Hoe zou je het onderzoek beter maken? Leg je besluit uit met het woord <b>deeltjes</b>.',
    '<p><b>STEM:</b> onderzoek voeren met een wetenschappelijke methode (STEM-doel, LPD 1S) en veilig en duurzaam werken. ± 1 lesuur. Stappen en woorden zoals in de eerste graad; variabelen zijn nieuw.</p>'
    '<p><b>Verwacht:</b> hoe warmer het water, hoe sneller het klontje oplost: de waterdeeltjes bewegen sneller en trekken de suikerdeeltjes sneller los. <b>Typische fout:</b> roeren in één bekerglas en niet in het andere (geen eerlijke proef).</p>',
    nieuw=True)

# ---------------------------------------------------------------- 3ASO biologie · reactietijd
REACTIE_3ASO = blok(
    'hoe snel reageer je?', '<p>Je buur laat een lat vallen en jij vangt ze. Hoe verder de lat valt, hoe langer je reactietijd.</p>'
    '<p>De impuls gaat van je ogen via sensorische neuronen naar je hersenen, en via motorische neuronen naar de spieren van je hand.</p>',
    'Wordt je reactietijd langer als je tegelijk iets anders moet doen (bv. luidop terugtellen van 100 met 3)?', HYP,
    '', '', '', 'een lat van 30 cm of langer.',
    ['Je buur houdt de lat verticaal vast. Jouw duim en wijsvinger staan open bij 0 cm, zonder de lat te raken.', 'Je buur laat de lat los zonder te waarschuwen. Vang ze zo snel mogelijk.',
     'Lees af bij je bovenste vinger hoeveel cm de lat gevallen is. Doe dit 5 keer.', 'Doe het opnieuw 5 keer terwijl je luidop terugtelt van 100 met 3.',
     'Zoek de reactietijd op in de tabel hieronder.'],
    'Hou de lat ver van je gezicht. Zet je niet op een stoel of tafel.',
    tabel(['Valafstand (cm)', '5', '10', '15', '20', '25', '30'], [['Reactietijd (s)', '0,10', '0,14', '0,17', '0,20', '0,23', '0,25']], 0)
    + tabel(['Poging', '1', '2', '3', '4', '5', 'Gemiddelde'], [['Zonder tellen (cm)', '', '', '', '', '', ''], ['Met tellen (cm)', '', '', '', '', '', '']], 0),
    'Bereken het gemiddelde voor elke reeks en zoek de reactietijd op. Vergelijk de twee reactietijden.',
    BESLUIT, 'Waarom doe je elke reeks 5 keer? Vergelijk je resultaat met dat van een ander groepje. Leg uit met de woorden <b>impuls</b>, <b>hersenen</b> en <b>motorisch neuron</b>.',
    '<p><b>STEM:</b> onderzoek voeren met een wetenschappelijke methode (STEM-doel, LPD 1S), ± 30 minuten. Stappen en woorden zoals in de eerste graad; variabelen zijn nieuw.</p>'
    '<p><b>Verwacht:</b> zonder afleiding ± 0,15–0,25 s; met tellen meestal langer, want de hersenen verwerken twee dingen tegelijk. De tabel volgt uit de vrije val (t = √(2d/g)); leerlingen hoeven die formule niet te kennen. <b>Typische fout:</b> de buur waarschuwt of de vinger raakt de lat al.</p>',
    nieuw=True)

# ---------------------------------------------------------------- 3NW · remmen met de fiets
FIETS_3NW = blok(
    'remmen met de fiets', '<p>Waar remt een fiets het best? Je onderzoekt het met een echte fiets op de speelplaats.</p>',
    'Hoe hangt de remafstand van een fiets af van de ondergrond? Wanneer gaat het wiel glijden?', HYP,
    '', '', '', 'een fiets, een meetlint, krijt, een emmer water, vier stroken: ruw en droog, glad en droog, ruw en nat, glad en nat.',
    ['Duw de fiets op wandeltempo naar de startlijn. Knijp bij de startlijn de achterrem hard dicht.',
     'Meet de remafstand: van de startlijn tot waar de fiets stilstaat. Kijk of het achterwiel glijdt (een glijspoor, een piepend geluid).',
     'Doe de proef 3 keer per ondergrond. Neem het gemiddelde.', 'Duw de fiets daarna zonder te remmen over de natte, gladde strook. Wat zie je?'],
    'Niemand zit op de fiets. Je duwt de fiets aan de hand, op wandeltempo, en je remt alleen met de achterrem. Giet het water op een strook die niet in een looproute ligt.',
    tabel(['Ondergrond', 'Remafstand 1 (m)', 'Remafstand 2 (m)', 'Remafstand 3 (m)', 'Gemiddelde (m)', 'Glijdt het wiel?'], [['ruw en droog', '', '', '', '', ''], ['glad en droog', '', '', '', '', ''], ['ruw en nat', '', '', '', '', ''], ['glad en nat', '', '', '', '', '']], 0)
    + '<p><i>Variant met een dynamometer.</i> Zet de achterrem vast (bv. met een spanbandje). Trek de fiets met een dynamometer horizontaal aan het zadel. Lees de grootste kracht af net voor de fiets schuift: dat is ongeveer F<sub>w,s,max</sub> van de achterband. Lees ook de kracht af terwijl ze schuift.</p>',
    'Op welke ondergrond is de remafstand het kortst, waar het langst? Bij welke ondergrond glijdt het wiel het snelst?',
    BESLUIT + ' Gebruik de woorden <b>statische wrijving</b>, <b>dynamische wrijving</b> en <b>rolweerstand</b>.',
    'Was het tempo elke keer hetzelfde? Hoe kan je dat verbeteren? Wat betekent je besluit voor fietsen in de regen?',
    '<p><b>STEM:</b> onderzoek voeren met een wetenschappelijke methode (STEM-doel, LPD 1S) en veilig werken. Stappen en woorden zoals in de eerste graad; variabelen zijn nieuw.</p>'
    '<p><b>Verwacht:</b> remafstand ruw en droog het kortst, glad en nat het langst. Op de gladde, natte strook blokkeert het achterwiel het snelst en glijdt het. Zonder remmen rolt de fiets gewoon over de natte strook: rollen vraagt bijna geen grip. Met de dynamometer is de kracht tijdens het schuiven kleiner dan de grootste kracht vlak ervoor (dynamisch kleiner dan statisch). Zorg voor een afgebakende zone en droge schoenen. <b>Typische fout:</b> het tempo verschilt van poging tot poging (geen eerlijke proef).</p>',
    nieuw=True)

# ---------------------------------------------------------------- 4NW · archimedes (rond het bestaande PhET-onderzoek)
ARCH_A = ('<!--onderzoek--><div style="' + DOOS + '"><p style="' + KOP + '">🔬 Onderzoek: waarvan hangt de archimedeskracht af?</p>'
          '<p><b>1. Onderzoeksvraag.</b> Waarvan hangt de grootte van de archimedeskracht af?</p>'
          f'<p><b>2. Hypothese.</b> Schrijf voor jouw factor op wat je verwacht, met een reden: {HYP}</p>{lijnen(2)}'
          '<p><b>3. Onderzoeksplan.</b> Elke groep onderzoekt één factor (zie de tabel hieronder). Noteer voor je groep:</p>'
          '<ul><li>Wat verander je? (onafhankelijke variabele) ……………………………………</li><li>Wat meet je? (afhankelijke variabele) ……………………………………</li><li>Wat hou je gelijk? (constanten) ……………………………………</li></ul>'
          '<p><b>4. Waarnemen en gegevens verzamelen</b> doe je in de simulatie (stap 1 hieronder). Noteer je metingen in een tabel in je schrift.</p></div><!--/onderzoek-->')
ARCH_B = ('<!--onderzoek2--><div style="' + DOOS + '">'
          '<p><b>5. Analyseren.</b> Wordt je factor 2 keer zo groot, wordt F<sub>A</sub> dan ook 2 keer zo groot? Of verandert F<sub>A</sub> niet?</p>' + lijnen(2) +
          '<p><b>6. Besluit.</b> Klopt je hypothese? Beantwoord de onderzoeksvraag voor jouw factor.</p>' + lijnen(2) +
          '<p><b>7. Reflecteren en communiceren.</b> Leg je besluit uit aan je thuisgroep (stap 2). Wat kan een simulatie niet tonen dat een echte proef met een dynamometer wel toont?</p>' + lijnen(2) +
          '</div><div class="edi"><div class="kop">Bij het onderzoek (alleen voor de leerkracht)</div><p><b>STEM:</b> onderzoek voeren met een wetenschappelijke methode (LPD 1S), met dezelfde stappen en woorden als in de eerste graad en het 3de jaar. Verwacht besluit: zie Ken dit hieronder. <b>Typische fout:</b> twee factoren tegelijk veranderen.</p></div><!--/onderzoek2-->')

# ---------------------------------------------------------------- 5Wet · dobbelstenen
DOBBEL_5WET = blok(
    'halveringstijd met dobbelstenen', '<p>Een dobbelsteen is een <b>model</b> van een instabiele kern. Gooi je een 6, dan is de kern vervallen: je legt de dobbelsteen weg. Je weet nooit <i>welke</i> kern vervalt, wel <i>hoeveel</i> kernen ongeveer vervallen.</p>',
    'Hoe hangt de halveringstijd af van de kans dat een kern bij één worp vervalt?', HYP,
    '', '', '', 'per groep 60 dobbelstenen en een doos of bak.',
    ['Gooi alle 60 dobbelstenen in de doos. Haal elke 6 eruit: die kernen zijn vervallen. Tel hoeveel dobbelstenen er overblijven.',
     'Gooi opnieuw met de dobbelstenen die overblijven. Tel weer. Ga door tot er minder dan 5 over zijn.',
     'Doe alles opnieuw met een andere regel: een 5 <b>of</b> een 6 is verval (kans 2 op 6). Daarna: elk even getal is verval (kans 3 op 6).'],
    'Gooi in de doos, zodat er geen dobbelstenen wegrollen. Tel ze na de proef: alles gaat terug in de doos.',
    tabel(['Worp', 'Kans 1 op 6 (een 6)', 'Kans 2 op 6 (5 of 6)', 'Kans 3 op 6 (even)'], [['0', '60', '60', '60']], 10),
    'Teken de drie reeksen in één grafiek: het aantal kernen N in functie van het aantal worpen. Lees voor elke reeks de halveringstijd af. Duurt de tweede halvering (van 30 naar 15) even lang als de eerste?',
    BESLUIT, 'Waarin lijkt dit model op echte kernen? Waarin niet? Hoe maak je je resultaat betrouwbaarder?',
    '<p><b>STEM:</b> volledige onderzoekscyclus (SMD 01.01.01) met de stappen en woorden van de eerste graad, en het STEM-concept <i>modellen</i>. Duur: ± 1 lesuur. Geen 60 dobbelstenen per groep? Laat 3 groepen met 20 dobbelstenen werken en tel samen, of gebruik muntstukken (kop = verval, kans 1 op 2).</p>'
    '<p><b>Verwacht:</b> N = 60 · (1 − p)<sup>n</sup>. Halveringstijd ≈ 3,8 worpen (kans 1/6), ≈ 1,7 worpen (2/6), 1 worp (3/6): hoe groter de kans op verval, hoe korter de halveringstijd. Elke halvering duurt ongeveer even lang. Met 60 dobbelstenen speelt het toeval mee: voeg de resultaten van de klas samen.</p>'
    '<p><b>Reflectie:</b> zoals bij echte kernen weet je niet welke kern vervalt, en vervalt er per stap een vast deel. Anders: echte kernen vervallen op elk moment, en een stof bevat zo veel kernen dat de kromme glad is. <b>Typische fout:</b> de halveringstijd is de tijd tot alles weg is.</p>')

# ---------------------------------------------------------------- 5Wet · inductie (simulatie)
PHET = 'https://phet.colorado.edu/sims/html/faradays-law/latest/faradays-law_all.html?locale=nl'
INDUCTIE_5WET = blok(
    'waarvan hangt de inductiespanning af?',
    f'<p>Je gebruikt de gratis simulatie <b>Faraday\'s Law</b> van PhET (op de computer of de tablet). <span class="online">Online: <a href="{PHET}" target="_blank" rel="noopener">open de simulatie</a>.</span></p>',
    'Waarvan hangt de grootte van de inductiespanning in een spoel af?', HYP,
    '', '', '', '', ['Beweeg de magneet <b>traag</b> door de spoel, daarna <b>snel</b>. Kijk naar de uitslag van de voltmeter.',
                     'Kies twee spoelen. Beweeg de magneet even snel door de spoel met <b>meer windingen</b> en door die met <b>minder windingen</b>.',
                     'Laat de magneet <b>stil</b> in de spoel liggen.', 'Trek de magneet terug uit de spoel, of draai de magneet om (N en Z wisselen). Naar welke kant slaat de voltmeter uit?'],
    '', tabel(['Wat doe je?', 'Uitslag: groot, klein of nul?', 'Naar links of naar rechts?'], [['traag door de spoel', '', ''], ['snel door de spoel', '', ''], ['meer windingen', '', ''], ['magneet ligt stil', '', ''], ['magneet terugtrekken', '', '']], 0),
    'Wat hebben alle situaties met een uitslag gemeen? Wanneer is de uitslag het grootst?',
    BESLUIT + ' Gebruik de woorden <b>verandering</b>, <b>magnetisch veld</b> (of flux) en <b>windingen</b>.',
    'Wat kan een simulatie niet tonen dat een echte proef wel toont? Kan je met deze simulatie een verband in getallen bepalen?',
    '<p><b>STEM:</b> onderzoekscyclus met een simulatie (SMD 01.01.01), kwalitatief, ± 20 minuten. Ook voor 5LaWi: inductie zonder rekenen.</p>'
    '<p><b>Verwacht:</b> sneller bewegen en meer windingen geven een grotere uitslag; een magneet die stilligt geeft geen spanning; terugtrekken of de magneet omdraaien geeft een uitslag naar de andere kant (Lenz). Besluit: er ontstaat een spanning als het magnetisch veld (de flux) in de spoel verandert; hoe sneller de verandering en hoe meer windingen, hoe groter de spanning.</p>'
    '<p><b>Reflectie:</b> de simulatie heeft geen meetfouten en toont geen getallen. Werkt ze niet in het Nederlands, dan staat ze in het Engels; de knoppen zijn eenvoudig.</p>')


def plaats(pag, deel, blokhtml):
    """Vervang een bestaand onderzoek in de pagina, of zet het vóór de kijkvraag, Leefwereld of Test jezelf van het deel."""
    p = R / f'{pag}.html'; s = p.read_text(encoding='utf-8')
    m = re.search(r'<!--onderzoek-->.*?<!--/onderzoek-->', s, re.S)
    if m:
        s = s[:m.start()] + blokhtml + s[m.end():]
    else:
        i = s.index(f'id="{deel}"'); j = s.index('</section>', i)
        k = min(x for x in (s.find('<div class="kijk"', i, j), s.find('<!--leefwereld-->', i, j), s.find('<div class="denk testjezelf"', i, j), j) if x > 0)
        s = s[:k] + blokhtml + s[k:]
    p.write_text(s, encoding='utf-8'); print(pag, 'ok')


def fiets_3nw():
    p = R / 'cursus-zwaartekracht-wrijving-veer.html'; s = p.read_text(encoding='utf-8')
    if '<!--onderzoek-->' not in s:   # de vroegere proef wordt het onderzoek
        i = s.find('🔬 Proef: remmen met de fiets'); a = s.rfind('<div style=', 0, i)
        e = s.find('<div class="edi"><div class="kop">Verwachte resultaten (alleen voor de leerkracht)</div>', i)
        b = s.find('</div></div>', e) + len('</div></div>')
        s = s[:a] + '<!--onderzoek--><!--/onderzoek-->' + s[b:]
        p.write_text(s, encoding='utf-8')
    plaats('cursus-zwaartekracht-wrijving-veer', 'deel6', FIETS_3NW)


def archimedes_4nw():
    p = R / 'cursus-archimedes.html'; s = p.read_text(encoding='utf-8')
    s = re.sub(r'<!--onderzoek-->.*?<!--/onderzoek-->', '', s, flags=re.S)
    s = re.sub(r'<!--onderzoek2-->.*?<!--/onderzoek2-->', '', s, flags=re.S)
    a = '<div class="kader"><div class="kop">Voorbeeld · Zo werk je in expertgroepen'
    b = '<div class="kader"><div class="kop">Ken dit · Besluit van het onderzoek'
    s = s.replace(a, ARCH_A + a, 1).replace(b, ARCH_B + b, 1)
    p.write_text(s, encoding='utf-8'); print('cursus-archimedes ok')


if __name__ == '__main__':
    plaats('cursus-krachten-3aso', 'deel10', VEER_3ASO)
    plaats('cursus-chemie-mengsels', 'deel2', SUIKER_3ASO)
    plaats('cursus-zenuwstelsel', 'deel5', REACTIE_3ASO)
    fiets_3nw()
    archimedes_4nw()
    plaats('cursus-kernverval', 'deel4', DOBBEL_5WET)
    plaats('cursus-inductie', 'deel1', INDUCTIE_5WET)
