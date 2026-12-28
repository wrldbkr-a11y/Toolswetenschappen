"""Echte foto's bij voorwerpen en toestellen die leerlingen misschien niet kennen (Wikimedia Commons, vrije licentie, met bron).
De foto staat in de opgave, tussen de situatie en de vragen. Het bijschrift zegt wat je ziet, nooit het antwoord.
  python3 fotos.py                       zet de foto's in de cursuspagina's (mag opnieuw draaien)
  paginas(['cursus-...'])                voor de tijdelijke pagina's van BW, MAW en chemie NW (Word)
Bestanden: img/foto/<naam>.jpg; maker en licentie: fotos.json. Word: extract.js en maak_docx.js nemen het bestand zelf over."""
import json, pathlib, re, struct
R = pathlib.Path(__file__).resolve().parents[2]; M = json.loads((pathlib.Path(__file__).parent/'fotos.json').read_text(encoding='utf-8'))
# pagina (regex) , titel van de oefening of een zin in de HTML ('>>' = na deze tekst) , foto , bijschrift
F = [
 ('druk-vaste-stoffen', '>>met sneeuwschoenen bijna niet.</p>', 'sneeuwschoen', 'Sneeuwschoenen: je bindt ze onder je gewone schoenen.'),
 ('druk-vaste-stoffen', '>>brede banden van een tractor.</p>', 'rupsband', 'Een graafmachine op rupsbanden.'),
 ('druk-vaste-stoffen', 'Spijkerbed', 'spijkerbed', 'Een spijkerbed.'),
 ('druk-vaste-stoffen', 'Nieuwe situatie · Een redding op het ijs', 'ijsladder', 'Een reddingsladder bij een vijver.'),
 ('druk-gassen', 'Bandenmanometer', 'bandenmanometer', 'Een bandenmanometer meet de overdruk in een band.'),
 ('druk-gassen', 'Tekenen: de zuignap', 'zuignap', 'Een zuignap.'),
 ('druk-gassen', 'Tekenen: het deksel van de snelkookpan', 'snelkookpan', 'Een snelkookpan: het deksel sluit helemaal af.'),
 ('druk-gassen', 'Magdeburgse halve bollen', 'magdeburg', 'Een van de twee Magdeburgse halve bollen, met de kraan erop.'),
 ('druk-vloeistoffen', 'Garagekrik', 'krik', 'Een hydraulische garagekrik.'),
 ('druk-vloeistoffen', 'Nieuwe situatie · Het infuus', 'infuus', 'Een infuus: een slangetje in een ader van de arm.'),
 ('energie-behoud', 'De katapult', 'katapult', 'Een katapult.'),
 ('energie-systemen', 'Tekenen: de energieketen van een fietslamp', 'fietsdynamo', 'Een dynamo tegen het wiel van een fiets.'),
 ('stroomkring', 'Nieuwe situatie · De opgerolde haspel', 'haspel', 'Een verlengsnoer op een haspel.'),
 ('weerkaatsing', 'De dode hoek', 'dodehoek', 'De spiegels van een vrachtwagen, gezien vanuit de cabine.'),
 ('zien-door-licht', 'Nieuwe situatie · De operatielamp', 'operatielamp', 'Een operatielamp.'),
 ('zien-door-licht', 'Redeneren: verduistering', 'zonsverd', 'Een volledige zonsverduistering.'),
 ('lichtbreking', 'Glasvezel en fata morgana', 'fata', 'Een luchtspiegeling op een warme weg.'),
 ('lichtbreking', 'Glasvezel en fata morgana', 'glasvezel', 'Glasvezels: het licht komt er aan het uiteinde uit.'),
 ('lichtbreking', 'Speervissen', 'speervissen', 'Een pop met de uitrusting van een speervisser.'),
 ('lichtbreking', 'Diamant schittert', 'diamant', 'Geslepen diamanten.'),
 ('lenzen', 'Nieuwe situatie · De oude diaprojector', 'dia', 'Een oude diaprojector.'),
 ('krachtmoment', 'Nieuwe situatie · De torenkraan', 'torenkraan', 'Een torenkraan.'),
 ('krachtmoment', 'Ketting: bouw ze zelf', 'koevoet', 'Een koevoet.'),
 ('krachtmoment', 'Hefbomen in het dagelijks leven', 'notenkraker', 'Een notenkraker.'),
 ('zwaartekracht-wrijving-veer', 'Nieuwe situatie · Twee weegtoestellen op Mars', 'veerunster', 'Een veerunster.'),
 ('zwaartekracht-wrijving-veer', 'Tekenen: een hulppakket aan een parachute', 'airdrop', 'Een pakket aan parachutes.'),
 ('krachten-3aso', 'Een pakje aan een parachute', 'airdrop', 'Een pakket aan parachutes.'),
 ('krachten-3aso', 'Nieuwe situatie · Een tapijt kloppen', 'mattenklopper', 'Een mattenklopper.'),
 ('ladingen', 'Toepassingen', 'bliksemafleider', 'Een bliksemafleider op een dak.'),
 ('elektrisch-veld', 'Bliksemafleider of boom?', 'bliksemafleider', 'Een bliksemafleider op een dak.'),
 ('elektrisch-veld', 'Kooi van Faraday', 'faraday', 'Mensen in een kooi van Faraday, met rechts een vonk.'),
 ('elektrisch-veld', 'Nieuwe situatie · Het zakje rond een computerchip', 'antistatisch', 'Zo een zakje zit rond computeronderdelen.'),
 ('potentiaal', 'Elektronenkanon', 'beeldbuis', 'De beeldbuis uit een oude televisie.'),
 ('magnetisme', 'Een MRI-scanner', 'mri', 'Een MRI-scanner in een ziekenhuis.'),
 ('lorentzkracht', 'Redeneren: noorderlicht', 'noorderlicht', 'Noorderlicht in Noorwegen.'),
 ('lorentzkracht', 'Wat klopt niet in de verklaring?', 'luidspreker', 'Een luidspreker. In het midden zie je de conus.'),
 ('radioactiviteit', 'Een kerncentrale', 'doel', 'De kerncentrale van Doel.'),
 ('kernverval', 'Zelfde principe, andere verpakking: halveringstijd', 'geiger', 'Een geigerteller meet straling.'),
 ('receptoren-organismen', 'Welke prikkel?', 'vleermuis', 'Een vleermuis op jacht.'),
 ('receptoren-organismen', 'Redeneren: de venusvliegenval', 'venus', 'De val van een venusvliegenval. Je ziet de haartjes.'),
 ('receptoren-organismen', 'Nieuwe situatie · De klimplant', 'ranken', 'Een erwtenplant. De dunne, gekrulde draadjes zijn de ranken.'),
 ('receptoren-organismen', 'Mens en dier vergeleken', 'groefkop', 'De kop van twee slangen. De rode pijlen tonen de groeven.'),
 ('waterhuishouding-planten', 'Waarom? Wortelhaartjes', 'wortelhaar', 'Worteltjes met wortelhaartjes.'),
 ('waterhuishouding-planten', 'Huidmondjes: juist of fout?', 'huidmondje', 'Een huidmondje onder een elektronenmicroscoop.'),
 ('coordinatie', '>>verdwijnt meestal na de bevalling.</li></ul>', 'insuline', 'Een insulinepomp.'),
 ('chemie-energie', 'De handwarmer', 'handwarmer', 'Een handwarmer.'),
 ('chemie-energie', 'Handwarmer of koud kompres?', 'coldpack', 'Een koud kompres uit de EHBO-doos.'),
 ('chemie-scheidingstechnieken', 'Nieuwe situatie · Goud zoeken in de rivier', 'goud', 'Goud zoeken met een platte pan.'),
 ('chemie-samenstelling', 'Het toestel van Hofmann', 'hofmann', 'Het toestel van Hofmann.'),
 # alleen in Word: BW, MAW en chemie NW
 ('chemnw-3', 'Nieuwe situatie · Goud zoeken in de rivier', 'goud', 'Goud zoeken met een platte pan.'),
 ('chemnw-4', 'Proef: maak je eigen oplossing', 'maatkolf', 'Een maatkolf heeft één maatstreep.'),
 ('chemnw-4', 'Nieuwe situatie · Tramrails lassen', 'thermiet', 'Rails aan elkaar lassen.'),
 ('chemnw-4', 'Een brand die je niet dooft', 'magnesium', 'Brandend magnesium.'),
 ('m4|maw|4maw', 'Nieuwe situatie · De computer wordt heet|De computer wordt heet', 'koelvin', 'Koelvinnen van koper, voor een computerchip.'),
 ('.', 'Zuignap in de badkamer', 'zuignap', 'Een zuignap.'),
 ('.', 'De rollator op de tram|Nieuwe situatie · De rollator op de tram', 'rollator', 'Een rollator.'),
 ('.', 'De flipperkast|Nieuwe situatie · De flipperkast', 'flipperkast', 'Een flipperkast.'),
]
def maat(p):
    b = p.read_bytes(); i = 2
    while True:
        k, n = struct.unpack('>HH', b[i:i+4])
        if 0xFFC0 <= k <= 0xFFCF and k not in (0xFFC4, 0xFFC8, 0xFFCC): h, w = struct.unpack('>HH', b[i+5:i+9]); return w, h
        i += 2 + n
def html(k, cap):
    w, h = maat(R/f'img/foto/{k}.jpg'); m = M[k]; bron = ', '.join(x for x in (m['aut'], m['lic']) if x)
    return (f'<!--foto:{k}--><figure class="figuur foto"><img src="img/foto/{k}.jpg" width="{w}" height="{h}" alt="{cap}" loading="lazy" style="display:block;margin:10px auto 0;width:auto;height:auto;max-width:min(100%,340px);max-height:260px;border-radius:8px">'
            f'<figcaption>{cap} <span style="font-size:.85em">{m.get("soort", "Foto")}: <a href="{m["bron"]}" target="_blank" rel="noopener" style="color:inherit">{bron}, Wikimedia Commons</a></span></figcaption></figure><!--/foto-->')
def zet(naam, s):
    s = re.sub(r'<!--/?foto[^>]*-->|<figure class="figuur foto">.*?</figure>', '', s, flags=re.S); n = 0; mis = []
    for pag, titel, k, cap in F:
        if not re.search(pag, naam) or not (R/f'img/foto/{k}.jpg').exists(): continue
        if titel.startswith('>>'):
            i = s.find(titel[2:]); 
            if i < 0: mis.append(titel); continue
            i += len(titel) - 2
        else:
            m = next((x for t in titel.split('|') for x in [re.search(r'<span class="nr">[^<]*</span>\s*' + re.escape(t) + r'\s*(?:<|&)', s)] if x), None)
            if not m:
                if pag not in ('.', 'm4|maw|4maw', 'chemnw-3', 'chemnw-4'): mis.append(titel)
                continue
            a = s.find('<div class="tekst">', m.start()); b = min(x for x in (s.find('<div class="onder"', a), s.find('<div class="redenering"', a)) if x > 0)
            c = [x for x in (s.find(t, a, b) for t in ('<ol class="deelvragen"', '<ol', '<p class="papier"', '<figure', '<table', '<svg')) if x > 0]
            i = min(c) if c else s.rfind('</div>', a, b)
        v = re.search(r'<!--foto:[\w-]+-->$', s[:i]); i = v.start() if v else i      # tweede foto: niet in de eerste
        s = s[:i] + html(k, cap) + s[i:]; n += 1
    return s, n, mis
def paginas(L):
    t = 0
    for p in L:
        f = R/f'{p}.html'; s, n, mis = zet(p, f.read_text(encoding='utf-8')); f.write_text(s, encoding='utf-8'); t += n
        if mis: print('!! niet gevonden', p, mis)
    return t
if __name__ == '__main__': print(paginas(sorted({f.stem for f in R.glob('cursus-*.html')})), "foto's")
