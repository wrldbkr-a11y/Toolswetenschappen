"""4NW: drie meerkeuze-denkvragen per hoofdstuk, vóór 'Van pijlen naar zinnen'.
Plus extra oefeningen: massa berekenen (warmte), eindtemperatuur (gemengde reeks thema 3), behoud van energie met E_pot en E_kin aan één kant.
Idempotent: verwijdert eerst de eigen blokken (data-vrij opl_mc*, opl_x*). Hernummert de gewone reeks."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
def fr(t, n): return f'<span class="fr"><span>{t}</span><span>{n}</span></span>'
MC = {
'druk-vaste-stoffen': [
 ('Een olifant oefent een veel grotere kracht uit op de vloer dan een vrouw op stilettohakken. Toch maakt de vrouw putjes in een houten vloer en de olifant niet. Waarom?', ['de vrouw oefent een grotere kracht uit', 'de kracht van de hak werkt op een veel kleinere oppervlakte, dus de druk is groter', 'hout is zachter onder een hak', 'de olifant verdeelt zijn massa over vier poten, dus zijn kracht is kleiner'], 1, f'p = {fr("F","A")}: een kleine oppervlakte maakt de druk groot, ook bij een kleinere kracht.', 'Een grote kracht is nog geen grote druk: de oppervlakte telt mee.'),
 ('Je verdubbelt de kracht en je halveert de oppervlakte. Hoe verandert de druk?', ['de druk blijft gelijk', 'de druk wordt 2 keer zo groot', 'de druk wordt 4 keer zo groot', 'de druk wordt 2 keer zo klein'], 2, f'p = {fr("F","A")}: de teller wordt 2 keer zo groot en de noemer 2 keer zo klein, dus 2 · 2 = 4.', 'Twee veranderingen tegelijk: zet ze allebei in de formule.'),
 ('Een baksteen ligt eerst plat op het zand, daarna rechtop. Wat blijft gelijk?', ['de druk op het zand', 'de oppervlakte die het zand raakt', 'de kracht van de baksteen op het zand', 'hoe diep de baksteen in het zand zakt'], 2, 'De kracht is het gewicht van de baksteen: dat verandert niet. De oppervlakte wordt kleiner, dus de druk groter en de steen zakt dieper.', 'Druk is geen kracht.')],
'druk-gassen': [
 ('Je draait een lege plastic fles dicht bovenop een hoge berg. Je neemt ze mee naar beneden. Wat gebeurt er met de fles?', ['ze zet uit', 'ze wordt ingedeukt', 'er verandert niets', 'ze springt open'], 1, 'Beneden is de luchtdruk buiten groter dan de druk van de lucht in de fles. De lucht buiten oefent een grotere kracht uit op de wand.', 'Kijk naar het verschil tussen de druk binnen en buiten.'),
 ('Je drinkt limonade met een rietje. Wat duwt de limonade omhoog in het rietje?', ['de zuigkracht van je mond trekt de limonade', 'de luchtdruk op het oppervlak van de limonade in het glas', 'de druk in je mond is groter dan buiten', 'de zwaartekracht op de limonade'], 1, 'Je maakt de druk in je mond kleiner. De luchtdruk op de limonade in het glas is dan groter en duwt ze omhoog.', '"Zuigen" bestaat niet als kracht: de lucht buiten duwt.'),
 ('Een zuignap blijft aan een raam hangen. Waarom?', ['de zuignap trekt zelf aan het glas', 'de luchtdruk buiten de zuignap is groter dan de druk eronder', 'het glas is een beetje kleverig', 'de zwaartekracht duwt de zuignap tegen het raam'], 1, 'Je duwt de lucht onder de zuignap weg. De lucht buiten oefent dan een grotere kracht uit en drukt de zuignap tegen het glas.', 'Zuigen is geen kracht: de lucht buiten duwt.')],
'druk-vloeistoffen': [
 ('Je duikt van 10 m naar 20 m diepte. Hoe verandert de totale druk op je lichaam?', ['ze verdubbelt', 'ze stijgt, maar minder dan het dubbele', 'ze blijft gelijk', 'ze wordt 4 keer zo groot'], 1, 'p = p₀ + ρ · g · h: de hydrostatische druk verdubbelt, maar de luchtdruk p₀ blijft gelijk. Samen dus minder dan het dubbele.', 'Vergeet de luchtdruk boven het water niet.'),
 ('Drie vaten hebben een andere vorm: smal, breed en een trechter. Het water staat overal even hoog. Waar is de druk op de bodem het grootst?', ['in het breedste vat', 'in het smalste vat', 'in alle vaten even groot', 'in het vat met het meeste water'], 2, f'p_h = ρ · g · h: alleen de diepte telt, niet de vorm of de hoeveelheid water.', 'Meer water betekent niet meer druk.'),
 ('In een hydraulische lift is de grote zuiger 50 keer zo groot als de kleine. Hoe groot is de kracht op de grote zuiger, vergeleken met de kracht op de kleine?', ['even groot', '50 keer zo groot', '50 keer zo klein', '2500 keer zo groot'], 1, f'De druk is overal even groot: p = {fr("F₁","A₁")} = {fr("F₂","A₂")}. A₂ is 50 keer zo groot, dus F₂ ook.', 'Een grotere oppervlakte bij dezelfde druk geeft een grotere kracht.')],
'archimedes': [
 ('Een blok wordt volledig ondergedompeld, eerst in zoet water en daarna in zout water (grotere massadichtheid). Hoe is de archimedeskracht in zout water?', ['kleiner', 'even groot', 'groter', 'nul'], 2, f'F_A = ρ_vl · g · V: V blijft gelijk, ρ_vl wordt groter, dus F_A ook.', 'De archimedeskracht hangt af van de vloeistof, niet van het blok.'),
 ('Een blok ijzer en een blok hout hebben hetzelfde volume. Je houdt ze allebei volledig onder water. Op welk blok werkt de grootste archimedeskracht?', ['op het ijzer', 'op het hout', 'op allebei even groot', 'dat hangt af van hun massa'], 2, 'Beide verplaatsen hetzelfde volume water. F_A hangt alleen af van ρ_vl, g en het ondergedompelde volume.', 'Zwaarder is niet: grotere archimedeskracht.'),
 ('Een schip vaart van de zee (zout water) een rivier (zoet water) in. Wat gebeurt er?', ['het schip komt hoger te liggen', 'het schip zakt dieper', 'het schip blijft even diep', 'het schip zinkt'], 1, 'Het schip blijft drijven: F_A = F_z blijft gelijk. Zoet water heeft een kleinere ρ, dus moet het schip meer water verplaatsen: het zakt dieper.', 'Bij drijven is F_A altijd gelijk aan F_z.')],
'energie-systemen': [
 ('Een fietser rijdt drie keer zo snel. Hoe verandert zijn kinetische energie?', ['3 keer zo groot', '9 keer zo groot', '6 keer zo groot', '27 keer zo groot'], 1, f'E_kin = ½ · m · v²: de snelheid staat in het kwadraat, dus 3² = 9.', 'Let op het kwadraat.'),
 ('Bal B is 2 keer zo zwaar als bal A, maar ligt maar half zo hoog. Welke bal heeft de grootste gravitationele potentiële energie?', ['bal A', 'bal B', 'ze hebben evenveel', 'dat kan je niet weten'], 2, 'E_pot,g = m · g · h: de massa is 2 keer zo groot en de hoogte 2 keer zo klein. Het product blijft gelijk.', 'Kijk naar het product m · h, niet naar één grootheid.'),
 ('Een gsm wordt opgeladen. Welke energieomzetting gebeurt er in de batterij?', ['elektrische energie → chemische energie', 'chemische energie → elektrische energie', 'kinetische energie → elektrische energie', 'thermische energie → chemische energie'], 0, 'Bij opladen wordt elektrische energie opgeslagen als chemische energie. Bij gebruik gebeurt het omgekeerde.', 'Opladen en ontladen zijn tegengesteld.')],
'arbeid-vermogen': [
 ('Twee kranen heffen dezelfde last even hoog. Kraan A doet dat in 10 s, kraan B in 20 s. Wat is juist?', ['A levert meer arbeid', 'B levert meer arbeid', 'ze leveren evenveel arbeid, A heeft het grootste vermogen', 'ze leveren evenveel arbeid en hebben hetzelfde vermogen'], 2, f'W = F · Δx is voor beide gelijk. P = {fr("W","Δt")}: A heeft de helft van de tijd nodig, dus het dubbele vermogen.', 'Arbeid en vermogen zijn niet hetzelfde.'),
 ('Je draagt een zware tas met constante snelheid horizontaal over de speelplaats. Je arm oefent een verticale kracht uit op de tas. Hoeveel arbeid levert die kracht?', ['positieve arbeid', 'negatieve arbeid', 'geen arbeid', 'dat hangt af van de massa van de tas'], 2, 'De kracht staat loodrecht op de verplaatsing. In de richting van de kracht is er geen verplaatsing, dus W = 0.', 'Moe worden is nog geen arbeid in de fysica.'),
 ('Een motor levert dezelfde arbeid in de helft van de tijd. Hoe verandert zijn vermogen?', ['2 keer zo klein', 'het blijft gelijk', '2 keer zo groot', '4 keer zo groot'], 2, f'P = {fr("W","Δt")}: de noemer wordt 2 keer zo klein, dus P 2 keer zo groot.', 'Een kleinere noemer geeft een grotere uitkomst.')],
'energie-behoud': [
 ('Een bal valt zonder luchtweerstand van een hoogte h. Hoe zit het met de energie halverwege?', ['alle energie is kinetisch', 'de helft is potentieel, de helft kinetisch', 'alle energie is potentieel', 'de totale energie is gehalveerd'], 1, 'De bal heeft de helft van de hoogte verloren: de helft van E_pot,g is E_kin geworden. De totale energie blijft gelijk.', 'Energie gaat niet verloren, ze wordt omgezet.'),
 ('Een karretje rijdt zonder wrijving vanuit rust een helling af. Je verdubbelt de massa van het karretje. Hoe verandert de snelheid onderaan?', ['2 keer zo groot', '2 keer zo klein', 'ze blijft gelijk', '4 keer zo groot'], 2, f'm · g · h = ½ · m · v²: de massa valt weg, dus v = √(2 · g · h).', 'Een zwaarder voorwerp valt niet sneller (zonder wrijving).'),
 ('Een steen valt vanuit rust zonder luchtweerstand. Hoeveel keer zo hoog moet hij vallen om twee keer zo snel beneden aan te komen?', ['2 keer zo hoog', '4 keer zo hoog', 'ongeveer 1,4 keer zo hoog', '8 keer zo hoog'], 1, 'm · g · h = ½ · m · v²: h hangt af van v². Twee keer zo snel betekent v² vier keer zo groot, dus ook h.', 'Dubbele snelheid vraagt niet de dubbele hoogte.')],
'warmte': [
 ('Je geeft 1 kg water en 1 kg ijzer dezelfde hoeveelheid warmte. Ze starten bij dezelfde temperatuur. Welk voorwerp wordt het warmst?', ['het water', 'het ijzer', 'ze worden even warm', 'dat kan je niet weten'], 1, f'ΔT = {fr("Q","c · m")}: ijzer heeft een veel kleinere c (450 tegenover 4186 J/(kg·°C)), dus een grotere ΔT.', 'Een grote c betekent: traag opwarmen.'),
 ('Een metalen en een houten bank staan buiten, allebei op 5 °C. De metalen bank voelt kouder aan. Waarom?', ['metaal is kouder dan hout', 'metaal voert de warmte van je hand sneller weg', 'hout maakt zelf warmte', 'metaal zendt koude straling uit'], 1, 'Beide hebben dezelfde temperatuur. Metaal geleidt goed: het neemt de warmte van je hand snel op, daardoor voelt het koud.', 'Wat je voelt is warmtetransport, niet de temperatuur.'),
 ('Je giet 1 kg water van 80 °C bij 2 kg water van 20 °C. Er gaat geen warmte verloren. Wat weet je over de eindtemperatuur?', ['ze is precies 50 °C', 'ze ligt lager dan 50 °C', 'ze ligt hoger dan 50 °C', 'ze is 20 °C'], 1, 'Er is meer koud water dan warm water. De eindtemperatuur ligt dus dichter bij 20 °C dan bij 80 °C.', 'Het gemiddelde klopt alleen bij gelijke massa’s.')],
'faseovergangen': [
 ('Tijdens het smelten van ijs bij 0 °C blijft de temperatuur gelijk, hoewel je blijft verwarmen. Waarom?', ['er komt geen warmte meer bij', 'de warmte wordt gebruikt om de bindingen tussen de deeltjes te verbreken', 'het ijs geeft evenveel warmte af', 'de deeltjes bewegen trager'], 1, 'De toegevoerde warmte is latente warmte: ze verbreekt de bindingen, de deeltjes gaan niet sneller bewegen.', 'Warmte toevoeren betekent niet altijd: warmer worden.'),
 ('Stoom van 100 °C geeft een ergere brandwonde dan water van 100 °C. Waarom?', ['stoom is heter dan 100 °C', 'stoom geeft bij het condenseren eerst extra warmte af', 'water koelt de huid af', 'stoom beweegt sneller'], 1, 'Stoom condenseert op je huid en geeft daarbij de verdampingswarmte af. Daarna koelt het water ook nog af.', 'Bij dezelfde temperatuur kan de warmte toch verschillen.'),
 ('Een stof wordt gelijkmatig opgewarmd. In de grafiek is het horizontale stuk bij het koken twee keer zo lang als bij het smelten. Wat besluit je?', ['L_v = 2 · L_s', 'L_s = 2 · L_v', 'het kookpunt is 2 keer het smeltpunt', 'de c van de vloeistof is 2 keer zo groot'], 0, 'Gelijkmatig opwarmen: dubbel zo lang betekent dubbel zoveel warmte voor dezelfde massa, dus Q = m · L geeft L_v = 2 · L_s.', 'Lees de lengte van het horizontale stuk, niet de hoogte.')],
'gaswetten': [
 ('Bij constante temperatuur maak je het volume van een gas 2 keer zo klein. Hoe verandert de druk?', ['2 keer zo klein', 'gelijk', '2 keer zo groot', '4 keer zo groot'], 2, 'p · V = constant: V halveert, dus p verdubbelt. De deeltjes botsen vaker tegen de wand.', 'Omgekeerd evenredig: de ene groter, de andere kleiner.'),
 ('Een gas in een gesloten vat gaat van 100 °C naar 200 °C. Hoe verandert de druk?', ['de druk verdubbelt', 'de druk stijgt, maar minder dan het dubbele', 'de druk halveert', 'de druk blijft gelijk'], 1, f'{fr("p₁","T₁")} = {fr("p₂","T₂")} met T in kelvin: 373 K → 473 K, dus p wordt 473/373 = 1,27 keer zo groot.', 'Reken altijd in kelvin.'),
 ('Een ballon gaat van 20 °C in de diepvries (−20 °C). De druk blijft gelijk. Hoe verandert het volume?', ['het daalt een beetje', 'het halveert', 'het daalt tot bijna nul', 'het stijgt'], 0, f'{fr("V₁","T₁")} = {fr("V₂","T₂")}: 293 K → 253 K, dus V₂ = V₁ · 253/293 = 0,86 · V₁.', 'Van +20 °C naar −20 °C is geen halvering: reken in kelvin.')],
'lading-stroom': [
 ('Je wrijft een glazen staaf met een zijden doek. De staaf wordt positief. Wat is er gebeurd?', ['de staaf kreeg protonen bij', 'de staaf verloor elektronen', 'de staaf kreeg elektronen bij', 'de protonen in de staaf zijn verschoven'], 1, 'Alleen elektronen kunnen bewegen. De staaf verliest elektronen: er zijn nu meer protonen dan elektronen.', 'Protonen zitten vast in de kern.'),
 ('Dezelfde stroomsterkte loopt 2 keer zo lang door een lamp. Hoe verandert de lading die door de lamp gaat?', ['2 keer zo klein', 'gelijk', '2 keer zo groot', '4 keer zo groot'], 2, f'I = {fr("Q","Δt")}, dus Q = I · Δt: Δt verdubbelt, dus Q ook.', 'Vorm de formule eerst om in je hoofd.'),
 ('In een koperdraad bewegen de elektronen van links naar rechts. Wat is de conventionele stroomzin?', ['van links naar rechts', 'van rechts naar links', 'beide richtingen', 'er is geen stroom'], 1, 'De conventionele stroomzin is van + naar −, tegengesteld aan de beweging van de elektronen.', 'Stroomzin en elektronenzin zijn tegengesteld.')],
'stroomkring': [
 ('Je vervangt een weerstand door een weerstand die 2 keer zo groot is. De spanning blijft gelijk. Hoe verandert de stroomsterkte?', ['2 keer zo groot', 'gelijk', '2 keer zo klein', '4 keer zo klein'], 2, f'I = {fr("U","R")}: de noemer verdubbelt, dus I halveert.', 'Een grotere weerstand laat minder stroom door.'),
 ('In een U(I)-grafiek (spanning verticaal, stroomsterkte horizontaal) staan de rechten van twee weerstanden. Bij welke weerstand hoort de steilste rechte?', ['bij de kleinste weerstand', 'bij de grootste weerstand', 'bij geen van beide: ze zijn even groot', 'dat kan je niet aflezen'], 1, f'R = {fr("U","I")}: bij dezelfde stroom geeft de steilste rechte de grootste spanning, dus de grootste weerstand.', 'Kijk welke grootheid verticaal staat.'),
 ('Een lamp op 230 V vervang je door een lamp met een 2 keer zo grote weerstand, op dezelfde spanning. Hoe verandert het vermogen?', ['het verdubbelt', 'het halveert', 'het blijft gelijk', 'het wordt 4 keer zo groot'], 1, 'U blijft gelijk en I halveert (I = U / R). Dus P = U · I halveert ook.', 'Eerst I bepalen, dan P.')],
'schakelingen-4nw': [
 ('Twee gelijke weerstanden staan parallel. Hoe groot is de substitutieweerstand?', ['2 keer zo groot als één weerstand', 'even groot als één weerstand', 'de helft van één weerstand', 'nul'], 2, f'De stroom heeft twee even goede wegen. {fr("1","R_s")} = {fr("1","R")} + {fr("1","R")} = {fr("2","R")}, dus R_s = R / 2.', 'Parallel is R_s kleiner dan de kleinste weerstand.'),
 ('Twee lampen branden parallel op een batterij. Je zet er een derde lamp parallel bij. Wat gebeurt er met de stroom uit de batterij?', ['die daalt', 'die blijft gelijk', 'die stijgt', 'die wordt nul'], 2, 'Elke tak krijgt dezelfde spanning en trekt zijn eigen stroom. Er komt een tak bij, dus de totale stroom stijgt (R_s daalt).', 'Meer takken parallel = kleinere substitutieweerstand.'),
 ('Twee lampen staan in serie. Lamp 1 heeft een grotere weerstand dan lamp 2. Over welke lamp staat de grootste spanning?', ['over lamp 2', 'over lamp 1', 'over beide even groot', 'over de lamp die het dichtst bij de + staat'], 1, 'In serie is de stroom overal gelijk. U = R · I: de grootste weerstand krijgt de grootste spanning.', 'In serie verdeelt de spanning zich, de stroom niet.')],
}
def oef(id_, nr, titel, tekst, stappen, besluit):
    red = ''.join(f'<li><span class="stap">{s}</span> {u}</li>' for s, u in stappen)
    return (f'<div class="oef" data-vrij="{id_}">\n  <div class="titel"><span class="nr">{nr}</span>{titel}</div>\n  <div class="tekst">{tekst}</div>\n'
            f'  <div class="onder" style="margin-top:8px"></div>\n  <div class="redenering"><ol>{red}</ol><div class="besluit">{besluit}</div></div>\n</div>\n')
TELLER = [0]
PLAATS = [2, 0, 3, 1, 0, 2, 1, 3]   # de juiste letter wisselt
def mc(id_, vraag, opties, juist, waarom, letop):
    pos = PLAATS[TELLER[0] % len(PLAATS)]; TELLER[0] += 1
    goed = opties[juist]; rest = [o for i, o in enumerate(opties) if i != juist]
    opties = rest[:pos] + [goed] + rest[pos:]; juist = pos
    tekst = f'<p>{vraag}</p><ol type="a">' + ''.join(f'<li>{o}</li>' for o in opties) + '</ol><p>Mijn antwoord: ……</p>'
    return oef(id_, 'x', 'Meerkeuze: denk na', tekst, [('Antwoord', 'abcd'[juist] + ') ' + opties[juist]), ('Waarom', waarom)], letop)
EXTRA = {
'warmte': [('opl_x1', 'Rekenen: hoeveel water kan je opwarmen?', 'Je hebt 168 kJ warmte. Hoeveel water kan je daarmee opwarmen van 20 °C tot 60 °C?',
   [('Gegeven', 'Q = 168 kJ = 168 · 10³ J; c = 4186 J/(kg·°C); ΔT = 60 °C − 20 °C = 40 °C'), ('Formule omvormen', f'Q = c · m · ΔT, dus m = {fr("Q","c · ΔT")}'),
    ('Rekenen', f'm = {fr("168 · 10³ J","4186 J/(kg·°C) · 40 °C")} = 1,003 kg'), ('Afronden', 'm ≈ 1,0 kg')], 'Eerst ΔT berekenen, daarna de formule omvormen naar m.'),
  ('opl_x2', 'Rekenen: de massa van een ijzeren blok', 'Een ijzeren blok neemt 27 kJ warmte op en warmt op van 15 °C tot 75 °C (specifieke warmtecapaciteit: 450 J/(kg·°C)). Bereken de massa van het blok.',
   [('Gegeven', 'Q = 27 kJ = 27 · 10³ J; c = 450 J/(kg·°C); ΔT = 75 °C − 15 °C = 60 °C'), ('Formule omvormen', f'm = {fr("Q","c · ΔT")}'),
    ('Rekenen', f'm = {fr("27 · 10³ J","450 J/(kg·°C) · 60 °C")} = 1,0 kg'), ('Afronden', 'm = 1,0 kg')], 'Zet kJ om naar J voor je invult.')],
'energie-behoud': [('opl_x1', 'Rekenen: een skiër op de piste', 'Een skiër van 70 kg rijdt op 12 m hoogte met een snelheid van 5,0 m/s. Hij glijdt zonder wrijving naar beneden (hoogte 0 m). Teken de wip: links de gravitationele potentiële energie en de kinetische energie, rechts alleen de kinetische energie. Bereken de snelheid beneden.',
   [('Wip', 'links E<sub>pot,g</sub> + E<sub>kin</sub>, rechts alleen E<sub>kin</sub>'), ('Vergelijking', 'E<sub>begin</sub> = E<sub>eind</sub>: m · g · h + ½ · m · v₁² = ½ · m · v₂²'),
    ('Letters', 'm staat in elke term: schrap m. v₂² = v₁² + 2 · g · h'), ('Getallen', 'v₂ = √(5,0² + 2 · 9,81 · 12) = √260 = 16,1 m/s'), ('Afronden', 'v₂ ≈ 16 m/s')],
   'De begin­snelheid telt mee: hij komt sneller beneden dan wie vanuit rust vertrekt (15 m/s).')],
}
GEM = ('opl_gem4', 'G4', 'Water mengen', 'Je giet 0,20 kg water van 80 °C bij 0,30 kg water van 20 °C. Er gaat geen warmte verloren. a) Wie staat warmte af en wie neemt op? b) Bereken de eindtemperatuur.',
   [('a', 'Het warme water staat af, het koude water neemt op.'), ('b', 'Q_af = Q_op: c · 0,20 kg · (80 °C − t) = c · 0,30 kg · (t − 20 °C). c valt weg: 16 − 0,20 t = 0,30 t − 6, dus 0,50 t = 22 en t = 44 °C.')],
   'Niet het gemiddelde (50 °C): er is meer koud water.')
def zet(naam):
    f = R / f'cursus-{naam}.html'; h = f.read_text(encoding='utf-8')
    h = re.sub(r'<div class="oef" data-vrij="opl_(?:mc|x)\d+">.*?\n</div>\n', '', h, flags=re.S)
    m = re.search(r'<div class="oef" data-vrij="[^"]+">\s*<div class="titel"><span class="nr">[^<]+</span>Van pijlen naar zinnen', h)
    nieuw = ''
    extra = ''.join(oef(id_, 'x', t, tekst, st, bes) for (id_, t, tekst, st, bes) in EXTRA.get(naam, []))
    if naam == 'energie-behoud':   # het eenvoudige geval vóór de achtbaan (E_pot en E_kin aan beide kanten)
        a = h.index('<div class="oef" data-vrij="opl_6">'); h = h[:a] + extra + h[a:]
        m = re.search(r'<div class="oef" data-vrij="[^"]+">\s*<div class="titel"><span class="nr">[^<]+</span>Van pijlen naar zinnen', h)
    else: nieuw += extra
    for k, q in enumerate(MC.get(naam, []), 1): nieuw += mc(f'opl_mc{k}', *q)
    h = h[:m.start()] + nieuw + h[m.start():]
    if naam == 'gaswetten':
        h = re.sub(r'<div class="oef" data-vrij="opl_gem4">.*?\n</div>\n', '', h, flags=re.S)
        i = h.index('<div class="oef" data-vrij="opl_gem">', h.index('Gemengde reeks'))
        j = [mm.start() for mm in re.finditer(r'<div class="oef" data-vrij="opl_u1">', h)][0]
        h = h[:j] + oef(GEM[0], GEM[1], GEM[2], GEM[3], GEM[4], GEM[5]) + h[j:]
    # hernummeren van de gewone reeks (getallen en 'x')
    teller = [0]
    def num(mm):
        if re.fullmatch(r'\d+|x', mm.group(2)): teller[0] += 1; return f'{mm.group(1)}{teller[0]}</span>'
        return mm.group(0)
    h = re.sub(r'(<div class="titel"><span class="nr">)([^<]+)</span>', num, h)
    # vrijgave-sleutels
    ids = re.findall(r'data-vrij="(opl_(?:mc|x)\d+|opl_gem4)"', h)
    for id_ in ids:
        if f'{id_}: false' not in h:
            h = re.sub(r'(\n(\s*)opl_[0-9a-z_]+: false,[^\n]*)(?![\s\S]*\n\s*opl_[0-9a-z_]+: false)', lambda mm: mm.group(1) + f'\n{mm.group(2)}{id_}: false,', h, count=1)
    f.write_text(h, encoding='utf-8'); print(naam, len(MC.get(naam, [])), 'mc', len(EXTRA.get(naam, [])), 'extra', teller[0], 'oef')
for n in MC: zet(n)
