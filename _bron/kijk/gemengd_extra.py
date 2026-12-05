"""Gemengde reeks (2 oefeningen) in het laatste hoofdstuk van de thema's die er nog geen hadden.
De oefeningen combineren hoofdstukken van het thema (soms ook een vorig thema). Idempotent."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
KOP = ('<!--gem--><h3 style="margin-top:28px">Gemengde reeks</h3><p style="font-size:.93em;color:#475569">Deze oefeningen mengen de hoofdstukken van het thema. '
       'Zoek eerst zelf: welk hoofdstuk, welke formule of welke regel heb je nodig?</p>')

def oef(nr, titel, tekst, deel, stappen, besluit):
    li = ''.join(f'<li>{d}</li>' for d in deel)
    st = ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in stappen)
    return (f'<div class="oef" data-vrij="opl_gem">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n'
            f'  <div class="tekst">{tekst}<ol class="deelvragen" type="a">{li}</ol></div>\n  <div class="onder" style="margin-top:8px"></div>\n'
            f'  <div class="redenering"><ol>{st}</ol><div class="besluit">{besluit}</div></div>\n</div>')

G = {
'cursus-snelheid-3aso.html': [
  oef('G1', 'Met de tram naar school', 'De tram rijdt 1,2 km in 3,0 min. Zijn snelheid blijft even groot.',
      ['Bereken de snelheid van de tram in m/s.', 'Schets de x(t)-grafiek van deze rit.', 'De resulterende kracht op de tram is nul. Kan dat, terwijl de tram rijdt? Leg uit.'],
      [('a', 'Δx = 1,2 km = 1,2 · 10³ m; Δt = 3,0 min = 180 s. v = Δx / Δt = 1,2 · 10³ m / 180 s = 6,7 m/s.'), ('b', 'Een rechte, stijgende lijn: de tram legt elke seconde even veel weg af.'),
       ('c', 'Ja. Is de resulterende kracht nul, dan blijft de snelheid gelijk door de traagheid. Dat is een eenparig rechtlijnige beweging.')],
      'v = 6,7 m/s; resulterende kracht nul → de snelheid blijft gelijk.'),
  oef('G2', 'Fietsen naar het Flageyplein', 'Amina fietst 10 min aan 4,0 m/s. Dan staat ze 2,0 min stil voor een rood licht. Daarna fietst ze nog 5,0 min aan 5,0 m/s.',
      ['Bereken de afgelegde weg in elk stuk.', 'Schets de x(t)-grafiek: drie rechte stukken.', 'Op welke momenten is de resulterende kracht op Amina niet nul? Leg uit.'],
      [('a', 'Stuk 1: 4,0 m/s · 600 s = 2,4 · 10³ m. Stuk 2: 0 m. Stuk 3: 5,0 m/s · 300 s = 1,5 · 10³ m.'), ('b', 'Stijgend, dan horizontaal, dan steiler stijgend. Tussen de stukken zit een knik.'),
       ('c', 'Bij het remmen voor het licht en bij het vertrekken: dan verandert haar snelheid. Tijdens elk stuk zelf is de snelheid constant: resulterende kracht nul.')],
      'Afgelegde weg samen: 3,9 · 10³ m.')],
'cursus-receptoren-organismen.html': [
  oef('G1', 'Uit de bioscoop', 'Je komt uit een donkere bioscoop in fel zonlicht.',
      ['Welke receptoren vangen het licht op? Waar liggen ze?', 'Eerst ben je verblind, na een tijdje niet meer. Hoe heet dat? Wat gebeurt er met de prikkeldrempel?', 'Wat doet je pupil? Waarom is dat nuttig?'],
      [('a', 'Fotoreceptoren (staafjes en kegeltjes), in het netvlies.'), ('b', 'Prikkelgewenning: de prikkeldrempel wordt hoger.'), ('c', 'De pupil wordt kleiner: er valt minder licht op het netvlies.')],
      'Receptor (netvlies) · prikkelgewenning · pupil kleiner.'),
  oef('G2', 'Plant en mens zien licht', 'Een plant op de vensterbank groeit naar het raam. Jij ziet het licht van het raam.',
      ['Welke soort receptor hebben de plant en jij allebei?', 'Hoe reageert de plant? Hoe reageer jij?', 'Welke reactie is het snelst? Leg uit.'],
      [('a', 'Fotoreceptoren: ze vangen licht op.'), ('b', 'De plant groeit naar het licht toe. Jij ziet het licht: je receptoren sturen impulsen naar je hersenen.'), ('c', 'Jouw reactie: impulsen gaan in een fractie van een seconde. Groeien duurt uren tot dagen.')],
      'Zelfde soort receptor, een andere reactie.')],
'cursus-klieren.html': [
  oef('G1', 'Een spannende toets', 'Je bent zenuwachtig voor een toets. Je hart klopt sneller en je handen zweten.',
      ['Welke effectoren reageren hier? Zijn het spieren of klieren?', 'Welke soort spierweefsel zit in je hart?', 'Zijn zweetklieren exocrien of endocrien? Leg uit.'],
      [('a', 'Je hart (een spier) en je zweetklieren (klieren).'), ('b', 'Hartspierweefsel.'), ('c', 'Exocrien: het zweet gaat langs een afvoerbuis naar buiten, op je huid.')],
      'Effectoren: hartspier en zweetklieren (exocrien).'),
  oef('G2', 'Je arm buigen', 'Je buigt je arm om je boekentas op te tillen.',
      ['Welke spier trekt samen? Welke spier ontspant?', 'Waarom werken skeletspieren altijd in paren?', 'Is een spier een receptor of een effector? Leg uit.'],
      [('a', 'De biceps trekt samen, de triceps ontspant.'), ('b', 'Een spier kan alleen trekken, niet duwen. De andere spier strekt de arm weer.'), ('c', 'Een effector: hij voert de reactie uit.')],
      'Biceps samen, triceps ontspant; spieren zijn effectoren.')],
'cursus-coordinatie.html': [
  oef('G1', 'Je hand op een hete pan', 'Je raakt per ongeluk een hete pan aan en trekt je hand meteen terug.',
      ['Zet in de juiste volgorde: motorisch neuron · receptor · effector · ruggenmerg · sensorisch neuron.', 'Waarom trek je je hand terug vóór je de pijn voelt?', 'Hoe gaat het signaal van het ene neuron naar het volgende?'],
      [('a', 'receptor → sensorisch neuron → ruggenmerg → motorisch neuron → effector'), ('b', 'Het is een reflex: het ruggenmerg stuurt het signaal meteen terug. Het signaal naar de hersenen komt later.'),
       ('c', 'In de synaps: het eindknopje laat neurotransmitter vrij in de synaptische spleet; die bindt op het volgende neuron.')],
      'Reflexboog via het ruggenmerg; chemische overdracht in de synaps.'),
  oef('G2', 'Na het middageten', 'Na het middageten stijgt je bloedsuikerspiegel.',
      ['Welke klier reageert? Met welk hormoon?', 'Is dit positieve of negatieve feedback? Leg uit.', 'Waarom werkt het hormoonstelsel trager dan het zenuwstelsel?'],
      [('a', 'De alvleesklier maakt insuline.'), ('b', 'Negatieve feedback: de reactie werkt de verandering tegen. De bloedsuikerspiegel daalt weer naar de normale waarde.'), ('c', 'Hormonen gaan met het bloed mee; zenuwimpulsen zijn veel sneller.')],
      'Alvleesklier · insuline · negatieve feedback.')],
'cursus-chemie-bindingen.html': [
  oef('G1', 'Keukenzout', 'Keukenzout heeft de formule NaCl.',
      ['Is keukenzout een enkelvoudige of een samengestelde stof? Leg uit.', 'Welke binding zit in keukenzout? Leg uit met metaal en niet-metaal.', 'Hoeveel natriumionen en chloride-ionen zijn er in 3 NaCl?'],
      [('a', 'Samengesteld: het bestaat uit twee soorten atomen (natrium en chloor).'), ('b', 'Een ionbinding: natrium is een metaal, chloor een niet-metaal.'), ('c', '3 natriumionen en 3 chloride-ionen: de coëfficiënt 3 geldt voor de hele formule.')],
      'Samengesteld · ionbinding · 3 en 3.'),
  oef('G2', 'Water en ijzer', 'Bekijk water (H₂O) en ijzer (Fe).',
      ['Welke stof is enkelvoudig, welke samengesteld?', 'Welke binding zit in water? En in ijzer?', 'Hoeveel atomen zijn er in 2 H₂O? Hoeveel daarvan zijn waterstofatomen?'],
      [('a', 'Ijzer is enkelvoudig (één soort atoom). Water is samengesteld.'), ('b', 'Water: atoombinding (twee niet-metalen). Ijzer: metaalbinding.'), ('c', '2 · 3 = 6 atomen, waarvan 2 · 2 = 4 waterstofatomen.')],
      'Water: samengesteld, atoombinding · ijzer: enkelvoudig, metaalbinding.')],
'cursus-chemie-energie.html': [
  oef('G1', 'Een kampvuur', 'Op een kamp verbrandt hout. Achteraf blijft er een hoopje as over.',
      ['Is verbranden exo- of endo-energetisch?', 'Liggen de producten in het energiediagram hoger of lager dan de beginstoffen?', 'De as weegt veel minder dan het hout. Klopt de wet van behoud van massa dan niet? Leg uit.'],
      [('a', 'Exo-energetisch: er komt warmte en licht vrij.'), ('b', 'Lager: de stoffen hebben energie afgegeven.'), ('c', 'De wet klopt wel. Er ontstaan ook gassen (koolstofdioxide en waterdamp) die ontsnappen. In een gesloten systeem blijft de massa gelijk.')],
      'Exo-energetisch · producten lager · de massa van de gassen telt mee.'),
  oef('G2', 'Waterstof en zuurstof', 'Waterstof reageert met zuurstof: 2 H₂ + O₂ → 2 H₂O.',
      ['Klopt deze reactievergelijking? Tel de atomen links en rechts.', '4 g waterstof reageert met 32 g zuurstof. Hoeveel gram water ontstaat er?', 'Bij deze reactie komt veel energie vrij. Is ze exo- of endo-energetisch?'],
      [('a', 'Links: 4 H en 2 O. Rechts: 4 H en 2 O. De vergelijking klopt.'), ('b', 'Behoud van massa: 4 g + 32 g = 36 g water.'), ('c', 'Exo-energetisch.')],
      'Klopt · 36 g water · exo-energetisch.')],
}

for naam, lijst in G.items():
    f = R / naam; s = f.read_text(encoding='utf-8')
    s = re.sub(r'<!--gemx-->.*?<!--/gemx-->', '', s, flags=re.S)
    blok = '<!--gemx-->' + KOP + '\n'.join(lijst) + '\n<!--/gemx-->'
    k = s.index('<h3 style="margin-top:28px">Uitdagingen</h3>')
    s = s[:k] + blok + s[k:]
    if 'opl_gem:' not in s:
        s = s.replace('  oefeningen: false,         // oefeningen\n', '  oefeningen: false,         // oefeningen\n  opl_gem: false,           // oplossingen gemengde reeks\n', 1)
    f.write_text(s, encoding='utf-8')
print('gemengde reeksen:', len(G))
