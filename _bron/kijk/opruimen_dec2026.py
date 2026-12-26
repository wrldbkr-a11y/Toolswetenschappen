"""Screening van alle oefeningen (23 december 2026, beslissing van S). EENMALIG: niet opnieuw draaien (nummers verschuiven).
Schrapt 35 oefeningen (dubbel, geen leerplandoel of te veel herkennen), herschrijft er 22 naar het handelingswerkwoord,
verhuist een uitdaging van Energie in systemen naar Behoud van energie, en hernummert overal (pagina's, vrijgave, remediëring, oefenplan, werkwoorden)."""
import re, sys, json, subprocess
from pathlib import Path
from oefblok import blokken
R = Path(__file__).resolve().parents[2]
SCHRAP = {'chemie-wetenschap': '2', 'chemie-atomen-elementen': '3', 'chemie-pse': '2 U2', 'chemie-samenstelling': '7 E2', 'chemie-bindingen': '4',
 'waterhuishouding-planten': '4', 'receptoren': 'U2', 'oog': '5 U2', 'receptoren-organismen': '2', 'spieren': '2', 'klieren': 'E1', 'zenuwstelsel': 'E1', 'coordinatie': 'U2',
 'snelheid-3aso': 'E7', 'zien-door-licht': '3', 'weerkaatsing': '12', 'krachtmoment': '9',
 'druk-vaste-stoffen': '3', 'druk-gassen': '3 5 8', 'energie-systemen': '12 U1 U2', 'arbeid-vermogen': 'U2', 'gaswetten': 'U3', 'stroomkring': '5 U1',
 'elektrisch-veld': 'U4', 'potentiaal': '16', 'lorentzkracht': '10', 'inductie': 'G2', 'atoommodel': 'U2'}   # energie-systemen U2 verhuist
D = lambda *v: '<ol class="deelvragen" type="a">' + ''.join(f'<li>{x}</li>' for x in v) + '</ol>'
L = lambda n: ('<p class="papier">' + '.' * 145 + '</p>') * n
S = lambda *v: '<ol>' + ''.join(f'<li><span class="stap">{a}</span> {b}</li>' for a, b in v) + '</ol>'
# (pagina, nr): (titel, tekst of functie, stappen, besluit); None = laat zo
H = {
 ('chemie-wetenschap', '1'): ('Fysisch of chemisch?', lambda t: t.replace('Is het een fysisch of een chemisch verschijnsel?', 'Is het een fysisch of een chemisch verschijnsel? Leg telkens uit: ontstaat er een nieuwe stof?'), None, None),
 ('chemie-wetenschap', '3'): ('Gevarensymbolen: gevaar en voorzorg', lambda t: t.replace('Noteer de naam van elk gevarensymbool.', 'Welk gevaar toont elk symbool? Kies daarna drie symbolen en schrijf bij elk één voorzorg.'),
    lambda r: r.replace('</ol>', '<li><span class="stap">voorzorg</span> bv. bijtend: draag een bril en handschoenen · ontvlambaar: hou de fles weg van vuur · giftig: niet eten of drinken in het labo, en was je handen</li></ol>', 1), None),
 ('chemie-mengsels', '4'): ('Stofeigenschap of voorwerpseigenschap?', lambda t: t + '<p>Kies één stofeigenschap en één voorwerpseigenschap uit de lijst. Leg telkens uit waarom.</p>' + L(2),
    lambda r: r.replace('</ol>', '<li><span class="stap">uitleg</span> bv. Elk stuk koper is roodbruin, hoe groot het ook is: dat hoort bij de stof. De massa van 20 g verandert als je een groter blokje neemt: dat hoort bij het voorwerp.</li></ol>', 1), None),
 ('chemie-scheidingstechnieken', '1'): ('Uitleggen: wat is een scheidingstechniek?', 'Leg in je eigen woorden uit wat een scheidingstechniek is. Gebruik een voorbeeld uit de keuken. Leg daarna uit waarom je water en alcohol kan scheiden met destilleren.' + L(3),
    S(('Uitleg', 'Je haalt de bestanddelen van een mengsel uit elkaar. Dat kan omdat ze verschillen in een stofeigenschap.'), ('Voorbeeld', 'Pasta afgieten: het water gaat door de gaatjes van het vergiet, de pasta is te groot. Je gebruikt het verschil in deeltjesgrootte.'), ('Water en alcohol', 'Ze hebben een andere kooktemperatuur (100 °C en 78 °C). De alcohol verdampt het eerst.')), None),
 ('chemie-atomen-elementen', '2'): ('Uitleggen: waarom kwam er telkens een nieuw model?', 'Zet de modellen in de juiste volgorde en noteer de wetenschapper: <i>schillenmodel – bolletjesmodel – kernmodel – krentenbolmodel</i>. Leg daarna bij het krentenbolmodel, het kernmodel en het schillenmodel uit welke ontdekking of welk probleem een nieuw model nodig maakte.' + L(4),
    S(('Volgorde', 'bolletjesmodel (Dalton) → krentenbolmodel (Thomson) → kernmodel (Rutherford) → schillenmodel (Bohr)'), ('Krentenbolmodel', 'Thomson ontdekte het elektron: het atoom bestaat uit kleinere deeltjes.'), ('Kernmodel', 'Bij de proef met het goudfolie kaatsten enkele deeltjes terug: er is een kleine, zware, positieve kern.'), ('Schillenmodel', 'Het kernmodel zei niet waar de elektronen zitten. Bohr plaatste ze op vaste schillen.')), 'Een model verandert als er een nieuwe ontdekking is die er niet bij past.'),
 ('chemie-bindingen', '3'): ('Uitleggen: welke binding?', lambda t: t.replace('Welke binding zit in de stof? Gebruik je PSE.', 'Welke binding zit in de stof? Leg telkens uit met metaal en niet-metaal. Gebruik je PSE.'),
    S(('a', 'K is een metaal, Cl een niet-metaal: ionbinding'), ('b', 'C en H zijn niet-metalen: atoombinding'), ('c', 'Cu is een metaal: metaalbinding'), ('d', 'Ca is een metaal, O een niet-metaal: ionbinding'), ('e', 'O is een niet-metaal: atoombinding'), ('f', 'N en H zijn niet-metalen: atoombinding')), None),
 ('chemie-energie', '3'): ('Uitleggen: exo of endo?', lambda t: 'Is de reactie exo- of endo-energetisch? Leg telkens uit: geeft ze energie af, of neemt ze energie op? Welke vorm van energie?' + t,
    S(('a', 'exo: de reactie geeft warmte en licht af'), ('b', 'exo: de reactie geeft warmte af aan je handen'), ('c', 'endo: de reactie neemt elektrische energie op'), ('d', 'endo: de reactie neemt warmte op van de pan; haal je de pan van het vuur, dan stopt ze')), None),
 ('waterhuishouding-planten', '6'): ('Uitleggen: transport in de plant', 'Leg in 4 à 5 zinnen uit hoe water van de bodem tot in de lucht gaat, en hoe suikers van het blad naar de wortel gaan. Gebruik deze woorden: <i>wortelhaartjes, houtvaten, huidmondjes, assimilaten, zeefvaten</i>.' + L(5),
    S(('Water', 'De wortelhaartjes nemen water en mineralen op uit de bodem. De houtvaten vervoeren ze omhoog naar het blad. Daar verdampt een deel van het water door de huidmondjes.'), ('Assimilaten', 'Het blad maakt assimilaten met fotosynthese. De zeefvaten vervoeren ze, vooral naar beneden, naar de wortel en de andere delen.')), 'Houtvaten: water omhoog. Zeefvaten: assimilaten, vooral naar beneden.'),
 ('homeostase', '3'): ('Uitleggen met je eigen lichaam', 'Leg in je eigen woorden uit wat een <b>prikkel</b>, <b>homeostase</b> en een <b>feedbacksysteem</b> is. Gebruik telkens een voorbeeld uit je eigen lichaam.' + L(4),
    lambda r: r.replace('<span class="stap">+</span> prikkel:', '<span class="stap">Voorbeelden</span> prikkel:'), 'Vergelijk je uitleg met Ken dit: staat het belangrijkste erin?'),
 ('homeostase', '5'): ('Uitleggen: negatief of positief?', lambda t: 'Is het negatieve of positieve feedback? Leg telkens uit: werkt de reactie de verandering tegen, of maakt ze die sterker?' + t,
    S(('a', 'negatief: rillen maakt warmte, dat werkt de kou tegen'), ('b', 'negatief: de bloedsuiker was te hoog en daalt weer naar normaal'), ('c', 'positief: stolling zorgt voor nog meer stolling'), ('d', 'negatief: de huidmondjes gaan dicht, dat werkt het waterverlies tegen'), ('e', 'positief: elke wee zorgt voor een sterkere wee, tot de baby geboren is')), None),
 ('receptoren', '2'): ('Uitleggen met een voorbeeld', 'Leg in je eigen woorden uit: receptor, prikkeldrempel, prikkelgewenning en prikkelfilter. Geef bij elk woord een voorbeeld uit je eigen dag.' + L(5),
    S(('Receptor', 'een cel of een groep cellen die één soort prikkel opvangt en omzet in een impuls; bv. de staafjes in je oog'), ('Prikkeldrempel', 'de kleinste sterkte van een prikkel die een impuls geeft; bv. een stofje op je arm is te licht, je voelt het niet'), ('Prikkelgewenning', 'bij een lange prikkel stijgt de prikkeldrempel; bv. je ruikt je eigen parfum niet meer'), ('Prikkelfilter', 'je hersenen laten onbelangrijke impulsen niet door; bv. je hoort de verluchting in de klas niet meer als je werkt')), 'Gewenning gebeurt in de receptor, de prikkelfilter in de hersenen.'),
 ('oog', '3'): ('Uitleggen: de weg van het licht', 'Leg in volledige zinnen uit welke weg het licht aflegt van buiten je oog tot op het netvlies. Zeg bij de pupil, de lens en het netvlies ook wat daar gebeurt.' + L(4),
    S(('Weg', 'hoornvlies → voorste oogkamer → pupil → lens → glasachtig lichaam → netvlies'), ('Pupil', 'de opening die meer of minder licht binnenlaat'), ('Lens', 'breekt het licht, zodat er een scherp beeld op het netvlies komt'), ('Netvlies', 'de staafjes en kegeltjes vangen het licht op en zetten het om in impulsen')), None),
 ('reageren', '2'): ('Uitleggen: spier of klier?', lambda t: 'Reageer je met een spier of met een klier? Leg telkens uit: is er een beweging, of wordt er een stof afgegeven?' + t,
    S(('a', 'klier: de traanklier geeft traanvocht af'), ('b', 'spier: je hoofd beweegt'), ('c', 'spier: kleine spiertjes trekken je haartjes recht'), ('d', 'klier: klieren in je maag geven maagsap af')), 'Beweging → spier. Stof → klier.'),
 ('klieren', '4'): ('Vergelijken: endocrien en exocrien', 'Beantwoord de vragen.' + D('Welke klier maakt adrenaline, insuline en thyroxine, en wat doet elk hormoon?', 'Vergelijk de schildklier met een zweetklier. Wat is hetzelfde? Wat is anders? Gebruik de woorden <b>afvoerbuis</b> en <b>bloed</b>.') + L(3),
    S(('a', 'adrenaline: bijnier, maakt je lichaam klaar voor actie · insuline: alvleesklier, doet de suiker in je bloed dalen · thyroxine: schildklier, regelt de stofwisseling en de groei'), ('b', 'Hetzelfde: ze halen allebei stoffen uit het bloed en maken er een nieuwe stof mee. Anders: de zweetklier brengt zweet via een afvoerbuis op je huid; de schildklier heeft geen afvoerbuis en geeft thyroxine af aan het bloed.')), 'Exocrien: met afvoerbuis. Endocrien: zonder afvoerbuis, aan het bloed.'),
 ('coordinatie', '4'): ('Uitleggen: reflex of bewuste beweging?', lambda t: 'Is het een reflex of een bewuste beweging?' + t + '<p>Kies één reflex en de bewuste beweging. Leg uit welke weg de impuls telkens aflegt.</p>' + L(3),
    lambda r: r.replace('</ol>', '<li><span class="stap">weg</span> kniepees: receptor → sensorisch neuron → ruggenmerg → motorisch neuron → beenspier · bal vangen: receptor in het oog → sensorisch neuron → grote hersenen (je beslist) → ruggenmerg → motorisch neuron → armspier</li></ol>', 1), 'Reflex: automatisch, via ruggenmerg of hersenstam. Bewuste beweging: via de grote hersenen.'),
 ('krachten-3aso', '18'): ('Uitleggen: wat gebeurt er met de beweging?', lambda t: t.replace('Vul aan met: sneller, trager, een bocht of niets verandert.', 'Kies uit: sneller, trager, een bocht of niets verandert. Leg telkens uit met de resulterende kracht en de beweging.'),
    S(('a', 'trager: de resulterende kracht wijst tegen de beweging in'), ('b', 'niets verandert: de resulterende kracht is 0 N'), ('c', 'sneller: de resulterende kracht wijst mee met de beweging'), ('d', 'een bocht: de resulterende kracht staat loodrecht op de beweging'), ('e', 'sneller: de resulterende kracht wijst mee met de beweging')), None),
 ('zien-door-licht', '8'): ('Tekenen: verduistering of niet?', lambda t: t + '<p>Schets bij a en b de zon, de aarde en de maan met de schaduw. Leg uit wie de schaduw maakt en waar die valt.</p>',
    lambda r: r.replace('</ol>', '<li><span class="stap">schets</span> a) zon – maan – aarde: de schaduw van de maan valt op een stukje van de aarde · b) zon – aarde – maan: de maan zit in de schaduw van de aarde</li></ol>', 1), None),
 ('lenzen', 'G2'): ('Uitleggen: breking of weerkaatsing?', 'Is het breking of weerkaatsing? Leg telkens uit wat het licht doet.' + D('Je ziet jezelf in een etalage.', 'Een rietje lijkt geknikt in een glas water.', 'Een vergrootglas maakt letters groter.'),
    S(('a', 'weerkaatsing: het licht van jou kaatst terug op het glas en komt in je oog'), ('b', 'breking: het licht van het rietje gaat van water naar lucht en verandert van richting'), ('c', 'breking: het licht verandert van richting als het in en uit de lens gaat')), None),
 ('archimedes', '10'): ('Uitleggen: zinkt het of drijft het?', lambda t: t.replace('Zinkt of drijft het voorwerp in water, in spiritus en in kwik?', 'Zinkt of drijft het voorwerp in water, in spiritus en in kwik? Leg telkens uit door de massadichtheden te vergelijken.'), None, None),
 ('potentiaal', '7'): ('Uitleggen: de analogie met het zwaarteveld', lambda t: t + '<p>Leg daarna in twee zinnen uit: wat is hetzelfde aan een steen die valt en een positieve lading die naar de negatieve plaat beweegt? En wat kan bij een lading wel, maar bij een massa niet?</p>' + L(3),
    lambda r: r.replace('</ol>', '<li><span class="stap">uitleg</span> In allebei de velden daalt de potentiële energie als het voorwerp met de kracht van het veld mee beweegt, en stijgt de kinetische energie. Een lading kan ook negatief zijn: dan werkt de kracht tegen het veld in.</li></ol>', 1), None),
 ('atoommodel', '9'): ('Illustreren: Belgische fysici', 'Lemaître, Englert en Halzen veranderden de moderne fysica. Kies er één. Beschrijf wat hij voorspelde of ontdekte, en waarom dat belangrijk is.' + L(4),
    S(('Lemaître', 'Hij voorspelde dat het heelal uitdijt. Daaruit volgt dat het heelal ooit heel klein was: de oerknal.'), ('Englert', 'Hij beschreef met Brout het higgsmechanisme: zo krijgen elementaire deeltjes massa. In 2012 vond men het higgsdeeltje.'), ('Halzen', 'Hij leidde IceCube, een detector in het ijs van de zuidpool. Die vangt neutrino’s uit het heelal op: zo leren we over plaatsen die we met licht niet zien.')), None),
 ('radioactiviteit', '3'): ('Beschrijven: bestraling of besmetting?', lambda t: 'Is het bestraling of besmetting? Leg telkens uit.' + t + '<p>Beschrijf ook wat je moet doen bij besmetting, en waarom afstand nemen dan niet genoeg is.</p>' + L(2),
    S(('a', 'bestraling: de bron staat buiten je lichaam en stopt meteen'), ('b', 'besmetting: het radon zit in je longen'), ('c', 'besmetting: het cesium zit in je lichaam'), ('d', 'bestraling: de bron staat buiten zijn lichaam'), ('wat doen', 'Verwijder de stof: was je huid en doe besmette kleren uit. De bron zit op of in je lichaam en gaat met je mee, dus afstand nemen helpt niet.')), None),
}


def herschrijf(b, titel, tekst, stappen, besluit):
    m = re.search(r'(<span class="nr">[^<]+</span>)(.*?)(</div>\s*<div class="tekst">)(.*?)(</div>\s*<div class="onder")', b, re.S); assert m, b[:200]
    t = tekst(m[4]) if callable(tekst) else tekst or m[4]
    assert t != m[4], titel
    b = b[:m.start()] + m[1] + titel + m[3] + t + m[5] + b[m.end():]
    i = b.index('<div class="redenering">') + 24
    if stappen:
        j = b.index('</ol>', i) + 5; oud = b[i:j]; nw = stappen(oud) if callable(stappen) else stappen; assert nw != oud, titel
        b = b[:i] + nw + b[j:]
    if besluit: b = re.sub(r'<div class="besluit">.*?</div>', lambda _: f'<div class="besluit">{besluit}</div>', b, count=1, flags=re.S)
    return b


def nieuw_nr(weg):
    weg = [re.match(r'([A-Z]?)(\d+)', x).groups() for x in weg.split()]
    def f(nr):
        m = re.fullmatch(r'([A-Z]?)(\d+)', nr)
        if not m: return nr
        if m.groups() in weg: return None
        return m[1] + str(int(m[2]) - sum(p == m[1] and int(n) < int(m[2]) for p, n in weg))
    return f


def main():
    assert '<span class="nr">5</span>Veiligheid' in (R / 'cursus-stroomkring.html').read_text(encoding='utf-8'), 'al uitgevoerd'
    F = {p: nieuw_nr(w) for p, w in SCHRAP.items()}
    verhuis = None
    for p in sorted(set(SCHRAP) | {k[0] for k in H}):
        pad = R / f'cursus-{p}.html'; s = pad.read_text(encoding='utf-8'); bl = blokken(s); weg = SCHRAP.get(p, '').split(); f = F.get(p, lambda n: n)
        assert set(weg) <= {n for *_, n in bl}, (p, weg)
        for a, e, n in reversed(bl):
            b = s[a:e]; key = re.search(r'data-vrij="(\w+)"', b)[1]
            if n in weg:
                if p == 'energie-systemen' and n == 'U2': verhuis = b
                elif p == 'energie-systemen' and n == 'U1': pass
                s = s[:a] + s[e:]
                if f'data-vrij="{key}"' not in s: s = re.sub(r'\n  %s: \w+,[^\n]*' % key, '', s)
                continue
            if (p, n) in H: b = herschrijf(b, *H[(p, n)])
            if f(n) != n:
                b = b.replace(f'<span class="nr">{n}</span>', f'<span class="nr">{f(n)}</span>', 1)
            s = s[:a] + b + s[e:]
        i = s.index('const VRIJGAVE'); j = s.index('};', i)      # de commentaar bij elke schakelaar volgt het nieuwe nummer
        s = s[:i] + re.sub(r'(oplossing (?:extra )?oefening )([A-Z]?\d+)', lambda m: m[1] + (f(m[2]) or m[2]), s[i:j]) + s[j:]
        pad.write_text(s, encoding='utf-8')
    # uitdaging katapult naar Behoud van energie (daar is de leerstof gezien)
    pad = R / 'cursus-energie-behoud.html'; s = pad.read_text(encoding='utf-8'); u = [x for x in blokken(s) if x[2].startswith('U')]; nr = f'U{len(u) + 1}'
    b = re.sub(r'data-vrij="\w+"', 'data-vrij="opl_u_katapult"', verhuis, count=1).replace('<span class="nr">U2</span>', f'<span class="nr">{nr}</span>')
    s = s[:u[-1][1]] + b + s[u[-1][1]:]
    s = s.replace('  samenvatting: false,', '  opl_u_katapult: false,     // oplossing uitdaging katapult\n  samenvatting: false,', 1); pad.write_text(s, encoding='utf-8')
    # remediëring: kaarten en koppeling
    kaart = {k['id']: k['cursus'][7:-5] for k in json.loads(re.search(r'const KAARTEN = (\[.*?\]);\n', (R / 'remediering.html').read_text(encoding='utf-8'), re.S)[1])}
    def lijst(x, f): return ', '.join(y for y in (f(n.strip()) for n in x.split(',')) if y)
    for fn in ('bouw_rem.py', 'kaarten2.py'):
        q = R / '_bron/remediering' / fn; s = q.read_text(encoding='utf-8')
        for p, f in F.items():
            s = re.sub(r"('cursus-%s\.html'.*?\[)(\d+(?:, \d+)*)(\])" % p, lambda m: m[1] + lijst(m[2], f) + m[3], s, flags=re.S)
        q.write_text(s, encoding='utf-8')
    q = R / '_bron/remediering/perdoel.py'; s = q.read_text(encoding='utf-8')
    def rij(m):
        p = kaart.get(m[1]); f = F.get(p)
        if not f: return m[0]
        return m[1].join(["'", "'"]) + ':' + re.sub(r'\bo(\d+) ?', lambda x: f'o{f(x[1])} ' if f(x[1]) else '', m[2]).replace(" '", "'")
    s = re.sub(r"(?m)^'([\w-]+)':(.*)$", rij, s); q.write_text(s, encoding='utf-8')
    for m in re.finditer(r"(?m)^'([\w-]+)':.*''.*$", s): print('leeg lesdoel in perdoel:', m[1])


if __name__ == '__main__': main()
