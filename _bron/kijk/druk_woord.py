"""Druk, vaste verwoording: zeg altijd WAAROM de druk groter of kleiner is (4NW, tools; 4BW en 4MAW in hun eigen bron).
groter oppervlak  -> de kracht wordt verspreid over een groter oppervlak     -> op elke cm² werkt een kleiner deel van de kracht -> kleinere druk
kleiner oppervlak -> de kracht wordt geconcentreerd op een kleiner oppervlak -> op elke cm² werkt een groter deel van de kracht  -> grotere druk
Gebruik: python3 druk_woord.py   (mag opnieuw draaien; stopt als een zin niet meer bestaat)"""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
fr = '<span class="fr"><span>F</span><span>A</span></span>'
W = {
'cursus-druk-vaste-stoffen.html': [
 ('Klopt: dezelfde kracht op een grotere oppervlakte geeft een kleinere druk (p = F/A).', 'Klopt: dezelfde kracht wordt verspreid over een groter oppervlak. Op elke cm² werkt een kleiner deel van de kracht, dus de druk is kleiner.'),
 ('Druk vertelt hoe sterk een kracht verdeeld is over een oppervlak. Dezelfde kracht op een kleiner oppervlak geeft een grotere druk.</div>', 'Druk vertelt of een kracht verspreid is over een groot oppervlak of geconcentreerd op een klein oppervlak.</div>'),
 ('Druk vertelt hoe sterk een kracht verdeeld is over een oppervlak.</p></div>', 'Druk vertelt of een kracht <b>verspreid</b> is over een groot oppervlak of <b>geconcentreerd</b> op een klein oppervlak.</p></div>'),
 ('Die bepaalt hoe de kracht verdeeld wordt.</li>', 'De kracht wordt geconcentreerd op een kleiner oppervlak.</li>'),
 ('Je gewicht blijft gelijk, maar het wordt verdeeld over een grotere oppervlakte. Daardoor is de druk op de sneeuw kleiner, dus zak je minder diep weg.', 'Je gewicht blijft gelijk, maar de kracht wordt verspreid over een groter oppervlak. Op elke cm² sneeuw werkt een kleiner deel van de kracht. Daardoor is de druk op de sneeuw kleiner, dus zak je minder diep weg.'),
 ('Alleen “door de grote oppervlakte” is geen volledige uitleg: je kan nog vragen wat de oppervlakte met de druk doet.', '“Grotere oppervlakte, dus kleinere druk” is geen volledige uitleg. Je kan nog vragen: waarom is de druk dan kleiner? Omdat de kracht verspreid wordt over een groter oppervlak.'),
 ('Als de oppervlakte <b>kleiner</b> is, wordt de kracht meer <b>geconcentreerd</b> en wordt de druk <b>groter</b>.', 'Als de oppervlakte <b>kleiner</b> is, wordt de kracht <b>geconcentreerd op een kleiner oppervlak</b>. Op elke cm² werkt een groter deel van de kracht. Daardoor is de druk <b>groter</b>.'),
 ('Als de oppervlakte <b>groter</b> is, wordt de kracht meer <b>verspreid</b> en wordt de druk <b>kleiner</b>.', 'Als de oppervlakte <b>groter</b> is, wordt de kracht <b>verspreid over een groter oppervlak</b>. Op elke cm² werkt een kleiner deel van de kracht. Daardoor is de druk <b>kleiner</b>.'),
 ('dezelfde kracht op een grotere oppervlakte geeft een kleinere druk: drukverlagend, het doet minder pijn.', 'dezelfde kracht wordt verspreid over een groter oppervlak, dus de druk is kleiner: drukverlagend, het doet minder pijn.'),
 ('Rechtop is de druk het grootst: het kleinste contactoppervlak.', 'Rechtop is de druk het grootst: de kracht wordt geconcentreerd op het kleinste contactoppervlak.'),
 (f': een kleine oppervlakte maakt de druk groot, ook bij een kleinere kracht.', ': de kracht wordt geconcentreerd op een heel klein oppervlak. Dan is de druk groot, ook bij een kleinere kracht.'),
 ('De oppervlakte wordt kleiner, dus de druk groter en de steen zakt dieper.', 'De oppervlakte wordt kleiner: de kracht wordt geconcentreerd op een kleiner oppervlak. De druk is groter en de steen zakt dieper.'),
 ('Een scherp mes heeft een kleine oppervlakte. Daardoor is de druk groot bij dezelfde kracht, zodat het mes makkelijk snijdt.', 'Een scherp mes heeft een kleine oppervlakte. Daardoor wordt de kracht geconcentreerd op een klein oppervlak en is de druk groot, zodat het mes makkelijk snijdt.'),
 ('Omdat sneeuwschoenen een grote oppervlakte hebben, is de druk op de sneeuw klein. Daarom zak je niet weg.', 'Omdat sneeuwschoenen een grote oppervlakte hebben, wordt de kracht verspreid over een groot oppervlak. De druk op de sneeuw is klein. Daarom zak je niet weg.'),
 ('De oppervlakte is kleiner, daardoor is de druk groter.', 'De kracht wordt geconcentreerd op een kleiner oppervlak, daardoor is de druk groter.'),
 ('De oppervlakte is groter, daardoor is de druk kleiner.', 'De kracht wordt verspreid over een groter oppervlak, daardoor is de druk kleiner.'),
 ('maar zijn voeten hebben een veel grotere oppervlakte. De druk van de naaldhak is groter.', 'maar die kracht wordt verspreid over een veel groter oppervlak. Bij de naaldhak wordt de kracht geconcentreerd op een heel klein oppervlak: de druk is groter.'),
 ('Wat verandert, is de druk: dezelfde kracht op een kleinere oppervlakte.', 'Wat verandert, is de druk: bij de punt wordt dezelfde kracht geconcentreerd op een kleiner oppervlak.'),
 ('Kracht gelijk, oppervlakte groter: druk kleiner.', 'De kracht wordt verspreid over een groter oppervlak: de druk is kleiner.'),
 ('Kracht gelijk, oppervlakte kleiner: druk groter.', 'De kracht wordt geconcentreerd op een kleiner oppervlak: de druk is groter.'),
 ('Kracht gelijk, oppervlakte kleiner → druk groter.', 'Oppervlakte kleiner → kracht geconcentreerd op een kleiner oppervlak → druk groter.'),
 ('Met sneeuwschoenen werkt die kracht op een veel grotere oppervlakte. De druk p = F/A wordt dan veel kleiner, en de sneeuw kan dat dragen.', 'Met sneeuwschoenen wordt die kracht verspreid over een veel groter oppervlak. Op elke cm² sneeuw werkt een kleiner deel van de kracht. De druk is dan veel kleiner, en de sneeuw kan dat dragen.'),
 ('<li>Je gewicht blijft gelijk, maar het wordt over een grotere oppervlakte verdeeld.</li><li>Daardoor is de druk op de sneeuw kleiner. <i>Waarom? p = F / A: A groter, F gelijk.</i></li>', '<li>Je gewicht blijft gelijk, maar de contactoppervlakte is groter.</li><li>Daardoor wordt de kracht <b>verspreid over een groter oppervlak</b>. Op elke cm² sneeuw werkt een kleiner deel van de kracht.</li><li>Daardoor is de druk op de sneeuw kleiner. <i>In de formule p = F / A: A groter, F gelijk.</i></li>'),
 # ketting K1 (mes): de schakel "geconcentreerd" ontbrak
 ('<li>Je snijdt een tomaat met een scherp mes.</li></ol><p>Volgorde: ……… → ……… → ……… → ……… → ………', '<li>Je snijdt een tomaat met een scherp mes.</li><li>De kracht wordt geconcentreerd op een heel klein oppervlak.</li></ol><p>Volgorde: ……… → ……… → ……… → ……… → ……… → ………'),
 ('<p>Waarom komt c vóór d?</p><p class="papier">.................................................................................................................................................</p></div>\n  <div class="onder" style="margin-top:8px"></div>\n  <div class="redenering"><ol><li><span class="stap">volgorde</span> f → b → c → d → a</li>', '<p>Waarom heb je schakel g nodig tussen c en d?</p><p class="papier">.................................................................................................................................................</p></div>\n  <div class="onder" style="margin-top:8px"></div>\n  <div class="redenering"><ol><li><span class="stap">volgorde</span> f → b → c → g → d → a</li>'),
 ('Pas als je weet dat de oppervlakte kleiner is, weet je dat de druk groter wordt (p = F / A).', 'Zonder g kan je nog vragen: waarom is de druk dan groter? Omdat de kracht geconcentreerd wordt op een kleiner oppervlak. Op elke mm² werkt een groter deel van de kracht.'),
 ('de kracht wordt meer verspreid → kleinere druk</span>', 'de kracht wordt verspreid over een groter oppervlak → kleinere druk</span>'),
 ('Gebruik de woorden: <b>druk, kracht, oppervlakte, drukverlagend</b>.', 'Gebruik de woorden: <b>druk, kracht, oppervlakte, verspreid, drukverlagend</b>.')],
'cursus-druk-vloeistoffen.html': [
 ('Dezelfde kracht verdeelt zich over een grotere oppervlakte: de druk is kleiner.', 'De kracht wordt verspreid over een groter oppervlak. Op elke cm² werkt een kleiner deel van de kracht: de druk is kleiner.'),
 ('b en f: dezelfde kracht werkt op een grotere oppervlakte.', 'b en f: dezelfde kracht wordt verspreid over een groter oppervlak.')],
'cursus-archimedes.html': [('dezelfde kracht op een grotere oppervlakte: kleinere druk', 'dezelfde kracht wordt verspreid over een groter oppervlak: kleinere druk')],
'druk.html': [
 ('Op een <strong>kleinere oppervlakte</strong> wordt dezelfde kracht meer <strong>geconcentreerd</strong>: de <strong>druk</strong> is <strong>groter</strong>.', 'Dezelfde kracht <strong>geconcentreerd op een kleiner oppervlak</strong>: de <strong>druk</strong> is <strong>groter</strong>. Dezelfde kracht <strong>verspreid over een groter oppervlak</strong>: de druk is <strong>kleiner</strong>.'),
 ("'Kleinste oppervlakte → grootste druk.'", "'De kracht wordt geconcentreerd op het kleinste oppervlak → grootste druk.'"),
 ("'Grootste oppervlakte → kleinste druk.'", "'De kracht wordt verspreid over het grootste oppervlak → kleinste druk.'"),
 ('b. De oppervlakte is 100 keer groter, dus de druk 100 keer kleiner: ', 'b. De kracht wordt verspreid over een 100 keer groter oppervlak, dus de druk is 100 keer kleiner: '),
 ('De kracht wordt meer geconcentreerd: met dezelfde kracht is de druk groter.', 'De kracht wordt geconcentreerd op een kleiner oppervlak: met dezelfde kracht is de druk groter.')]}
fout = 0
for f, L in W.items():
    p = R/f; s = p.read_text(encoding='utf-8'); n = 0
    for a, b in L:
        if a in s: n += s.count(a); s = s.replace(a, b)
        elif b not in s: print('ONTBREEKT', f, a[:80]); fout = 1
    p.write_text(s, encoding='utf-8'); print(f, n)
sys.exit(fout)
