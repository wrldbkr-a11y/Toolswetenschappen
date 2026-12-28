# Leerlijn over de jaren: in 4NW en 5Wet wordt de laatste vraag van "Weet je nog?" een vraag uit een vorig jaar
# waarop het hoofdstuk voortbouwt (spreiden over de jaren, breinprincipe Herhalen).
# Idempotent. Draai na herhaling.py en splits_hoofdstukken.py, vóór lettertype.py:  python3 _bron/kijk/wjn_jaren.py
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
fr = lambda t, n: f'<span class="fr"><span>{t}</span><span>{n}</span></span>'

JAAR = {
    # 4NW
    'druk-vaste-stoffen': ('Een boek van 2,0 kg ligt op een tafel. Welke kracht oefent het boek uit op de tafel, en hoe groot is ze? (3de jaar)',
                           'Het gewicht F<sub>G</sub>: F<sub>G</sub> = m · g = 2,0 kg · 9,81 N/kg = 20 N, loodrecht op de tafel. Het gewicht werkt op de steun.'),
    'druk-gassen': ('Waaruit bestaat een gas volgens het deeltjesmodel, en hoe bewegen de deeltjes? (vorige jaren)',
                    'Uit kleine deeltjes met veel lege ruimte ertussen. Ze bewegen kriskras en botsen tegen elkaar en tegen de wand.'),
    'druk-vloeistoffen': ('Wat is massadichtheid? Hoe groot is de massadichtheid van water? (vorige jaren)',
                          f'ρ = {fr("m", "V")}: de massa per volume-eenheid. Water: 1000 kg/m³ (1,00 g/cm³).'),
    'archimedes': ('Op een voorwerp dat stilligt, werken twee krachten van 30 N in tegengestelde zin. Hoe groot is de resulterende kracht? Wat doet het voorwerp? (3de jaar)',
                   'De resulterende kracht is 0 N. Het voorwerp blijft stilliggen (traagheid).'),
    'energie-systemen': ('Een veer met een veerconstante van 200 N/m rekt 5,0 cm uit. Hoe groot is de veerkracht? (3de jaar)',
                         'F<sub>v</sub> = k · Δl = 200 N/m · 0,050 m = 10 N.'),
    'arbeid-vermogen': ('Een auto rijdt 90 km/h. Hoeveel m/s is dat? (3de jaar)',
                        f'v = 90 km/h = {fr("90", "3,6")} m/s = 25 m/s.'),
    'energie-behoud': ('Je laat een bal vallen. Welke kracht werkt op de bal, en wat gebeurt er met zijn snelheid? (3de jaar)',
                       'De zwaartekracht, naar beneden. De resulterende kracht wijst in de zin van de beweging, dus de snelheid neemt toe.'),
    'warmte': ('Wat zegt de temperatuur van een stof over haar deeltjes? (vorige jaren)',
               'Hoe hoger de temperatuur, hoe sneller de deeltjes bewegen.'),
    'faseovergangen': ('Noem de zes faseovergangen tussen vast, vloeibaar en gas. (vorige jaren)',
                       'Smelten en stollen, verdampen en condenseren, sublimeren en desublimeren (rijpen).'),
    'gaswetten': ('Hoeveel m³ is 500 cm³? (3de jaar, rekenboekje)',
                  '1 cm = 10<sup>−2</sup> m, dus 1 cm³ = 10<sup>−6</sup> m³. 500 cm³ = 500 · 10<sup>−6</sup> m³ = 5,00 · 10<sup>−4</sup> m³.'),
    'lading-stroom': ('Uit welke deeltjes bestaat een atoom, en welke lading hebben ze? (vorige jaren, chemie)',
                      'Protonen (+) en neutronen (geen lading) in de kern, elektronen (−) eromheen.'),
    'stroomkring': ('Twee grootheden zijn recht evenredig. De ene verdubbelt. Wat gebeurt er met de andere? (3de jaar)',
                    f'De andere verdubbelt ook: {fr("y", "x")} blijft constant.'),
    'schakelingen-4nw': ('Hoeveel is ' + fr('1', '6') + ' + ' + fr('1', '3') + '? (rekenboekje)',
                         fr('1', '6') + ' + ' + fr('2', '6') + ' = ' + fr('3', '6') + ' = ' + fr('1', '2') + '.'),
    # 5Wet
    'ladingen': ('Uit welke deeltjes bestaat een atoom? Waarom is een atoom elektrisch neutraal? (4de jaar)',
                 'Protonen (+) en neutronen in de kern, elektronen (−) eromheen. Er zijn evenveel protonen als elektronen.'),
    'coulomb': ('Twee krachten van 3,0 N en 4,0 N werken loodrecht op elkaar op hetzelfde voorwerp. Hoe groot is de resulterende kracht? (3de jaar)',
                'Met Pythagoras: F<sub>r</sub> = √(3,0² + 4,0²) N = 5,0 N.'),
    'elektrisch-veld': ('Wat betekent een zwaarteveldsterkte van 9,81 N/kg? (3de jaar)',
                        'Op elke kilogram massa oefent de aarde een zwaartekracht van 9,81 N uit.'),
    'potentiaal': ('Hoe bereken je de potentiële zwaarte-energie van een voorwerp? Wat gebeurt ermee als het valt? (4de jaar)',
                   'E<sub>pot</sub> = m · g · h. Bij het vallen neemt ze af en wordt ze kinetische energie (behoud van energie).'),
    'schakelingen': ('Een weerstand van 20 Ω staat onder een spanning van 6,0 V. Hoe groot is de stroomsterkte? (4de jaar)',
                     f'I = {fr("U", "R")} = {fr("6,0 V", "20 Ω")} = 0,30 A.'),
    'magnetisme': ('Wat is een elektrische stroom in een metalen draad? (4de jaar)',
                   'Vrije elektronen die in één zin door de draad bewegen.'),
    'lorentzkracht': ('Waar begint de pijl als je een kracht tekent, en wat zegt de lengte van de pijl? (3de jaar)',
                      'De pijl begint in het aangrijpingspunt, op het voorwerp waarop de kracht werkt. De lengte is de grootte, op schaal.'),
    'inductie': ('Wat zegt de wet van behoud van energie? (4de jaar)',
                 'Energie ontstaat niet uit niets en gaat niet verloren: ze wordt omgezet van de ene vorm in de andere.'),
    'atoommodel': ('Wat zijn het atoomnummer en het massagetal? Hoeveel neutronen heeft koolstof-12? (vorige jaren, chemie)',
                   'Z = aantal protonen, A = aantal protonen + neutronen. Koolstof-12: Z = 6, dus 12 − 6 = 6 neutronen.'),
    'kernverval': ('Wat is een isotoop? (vorige jaren, chemie)',
                   'Atomen van hetzelfde element (evenveel protonen) met een ander aantal neutronen.'),
    'radioactiviteit': ('Hoe hangen energie, vermogen en tijd samen? (4de jaar)',
                        f'P = {fr("E", "Δt")}: vermogen is energie per seconde, in watt (1 W = 1 J/s).'),
}
OUD, NIEUW = 'Drie vragen over vorige hoofdstukken.', 'Drie vragen over vorige hoofdstukken en vorige jaren.'

if __name__ == '__main__':
    n = 0
    for pag, (v, a) in JAAR.items():
        pad = os.path.join(R, f'cursus-{pag}.html')
        s = open(pad, encoding='utf-8').read()
        m = re.search(r'<!--wjn-->.*?<!--/wjn-->', s, re.S)
        assert m, pag
        blok = m.group(0)
        li = f'<li><!--jaar-->{v}<details class="kijk-antw"><summary>Antwoord</summary><p>{a}</p></details></li>'
        if '<!--jaar-->' in blok:
            blok2 = re.sub(r'<li><!--jaar-->.*?</li>', lambda _: li, blok, flags=re.S)
        else:
            items = list(re.finditer(r'<li>.*?</li>', blok, re.S))
            assert len(items) == 3, (pag, len(items))
            blok2 = blok[:items[-1].start()] + li + blok[items[-1].end():]
        blok2 = blok2.replace(OUD, NIEUW)
        if blok2 != blok:
            s = s[:m.start()] + blok2 + s[m.end():]; open(pad, 'w', encoding='utf-8').write(s); n += 1
    print('Weet je nog? met een vraag uit een vorig jaar:', n, 'pagina\'s')
