"""Inhoud van de conceptcartoons: één per hoofdstuk (zelfde indeling als de jaarcursus, _bron/organizer).

Per cartoon:
  pagina  de cursuspagina (zonder .html)
  van     het eerste deel van het hoofdstuk op die pagina (1 = begin van de pagina)
  vraag   de verwonderende startvraag: een fenomeen uit het dagelijks leven, geen voorkennis nodig
  scene   naam van de tekening in het midden (zie SCENES in cartoon.py)
  mening  4 meningen (naam, tekst). Eén klopt; de andere zijn de typische misconcepties.
          Elke mening even overtuigend: een reden uit het dagelijks leven, gewone taal, ongeveer even lang.
          De juiste mening krijgt geen vakwoorden en staat niet altijd op dezelfde plaats.
  juist   de letter van de mening die klopt (alleen voor de leerkracht)
  lk      per letter de misconceptie of de reden (alleen voor de leerkracht)
  deel    het deel waarin het antwoord valt (leerkracht: daar even terugblikken)
  woorden de vakwoorden die de leerling op het einde gebruikt
  model   modelantwoord (online openklikbaar, niet in de Word-versie voor leerlingen)
"""

CARTOONS = [
    # ---------------- 3NW · Thema 1 Optische fenomenen ----------------
    dict(pagina='cursus-zien-door-licht', van=1, scene='donker',
         vraag='Je zit in een kamer zonder ramen. Je doet het licht uit en wacht tien minuten. Zie je dan je hand voor je gezicht?',
         mening=[('Sara', 'Ja. Je ogen wennen aan het donker. Na een tijdje zie je toch de vorm van je hand.'),
                 ('Mehdi', 'Ja, een beetje. Je huid is licht van kleur, dus die zie je altijd wel een beetje.'),
                 ('Elif', 'Nee. Er komt nergens licht vandaan, dus er kan ook geen licht van je hand naar je ogen gaan.'),
                 ('Jonas', 'Wij niet, maar een kat wel. Katten kunnen in het volledige donker zien.')],
         juist='C',
         lk={'A': 'Ogen wennen aan weinig licht, niet aan géén licht.',
             'B': 'Een donker lichaam (je hand) geeft zelf geen licht; een lichte kleur weerkaatst alleen licht dat er is.',
             'C': 'Klopt: je ziet iets alleen als er licht van dat voorwerp in je ogen komt.',
             'D': 'Ook een kat heeft licht nodig; ze heeft er alleen minder van nodig dan wij.'},
         deel='1 Straling, lichtbronnen en donkere lichamen',
         woorden='lichtbron, donker lichaam, licht in je oog',
         model='Elif heeft gelijk. Je hand is een donker lichaam: ze geeft zelf geen licht. Je ziet je hand alleen als licht '
               'van een lichtbron op je hand valt en daarna van je hand in je oog komt. In een kamer zonder ramen en zonder lamp '
               'is er geen lichtbron. Er komt dus geen licht in je oog, ook niet na tien minuten.'),

    dict(pagina='cursus-weerkaatsing', van=1, scene='spiegel_blad',
         vraag='Een lamp schijnt op een spiegel en op een wit blad papier. In de spiegel zie je jezelf, in het blad niet. Wat doet het blad met het licht?',
         mening=[('Ilias', 'Het blad houdt het licht tegen en slorpt het op. Alleen de spiegel stuurt het licht terug.'),
                 ('Fatima', 'Het blad stuurt het licht ook terug, maar alle kanten op. Daarom zie je geen beeld.'),
                 ('Thomas', 'Het licht gaat door het blad heen. Papier is dun, dus het licht komt aan de achterkant uit.'),
                 ('Hiba', 'Mijn ogen sturen licht naar het blad. Een spiegel stuurt dat terug, een blad niet.')],
         juist='B',
         lk={'A': 'Een wit voorwerp absorbeert net weinig licht; anders zou je het niet zien.',
             'B': 'Klopt: diffuse weerkaatsing (blad) tegenover regelmatige weerkaatsing (spiegel).',
             'C': 'Er gaat wat licht door dun papier, maar het meeste wordt weerkaatst.',
             'D': 'Ogen geven geen licht; licht moet in je oog komen (oude "zichtstralen"-idee).'},
         deel='3 Regelmatige en diffuse weerkaatsing',
         woorden='weerkaatsing, regelmatige weerkaatsing, diffuse weerkaatsing',
         model='Fatima heeft gelijk. Het blad weerkaatst het licht ook, anders zou je het blad niet zien. Maar het blad is ruw: '
               'het licht wordt alle kanten op teruggestuurd. Dat is diffuse weerkaatsing. Een spiegel is heel glad: alle stralen '
               'worden in dezelfde richting weerkaatst. Dat is regelmatige weerkaatsing, en alleen dan zie je een beeld.'),

    dict(pagina='cursus-lichtbreking', van=1, scene='rietje',
         vraag='Je zet een rietje in een glas water. Het rietje lijkt geknikt waar het in het water gaat. Is het rietje echt geknikt?',
         mening=[('Omar', 'Nee. Het licht van het rietje verandert van richting als het uit het water komt. Daardoor lijkt het geknikt.'),
                 ('Lina', 'Ja, een beetje. Water is zwaar en duwt het zachte rietje een beetje opzij.'),
                 ('Adam', 'Nee. Het glas is rond en werkt als een vergrootglas. Daardoor zie je het rietje verkeerd.'),
                 ('Emma', 'Ja, want als je een foto neemt, is het rietje op de foto ook geknikt.')],
         juist='A',
         lk={'A': 'Klopt: lichtbreking aan het wateroppervlak, het rietje lijkt op een andere plaats te zitten.',
             'B': 'Het effect is er ook met een stalen staafje; het rietje vervormt niet.',
             'C': 'Ook in een rechthoekige bak met vlakke wanden zie je de knik.',
             'D': 'Een camera ontvangt dezelfde gebroken stralen als je oog: de foto bewijst niets over het rietje zelf.'},
         deel='1 Wat is lichtbreking? en 2 Schijnbare verhoging',
         woorden='lichtbreking, middenstof, normaal, schijnbaar',
         model='Omar heeft gelijk. Het rietje is niet geknikt. Het licht van het stuk rietje in het water gaat van water naar lucht. '
               'Op het wateroppervlak verandert het van richting: dat is lichtbreking. Je ogen denken dat het licht in een rechte lijn '
               'kwam. Daarom zie je dat stuk rietje op een schijnbare plaats, hoger dan waar het echt is.'),

    dict(pagina='cursus-lenzen', van=1, scene='lens_raam',
         vraag='Met een vergrootglas maak je een beeld van het raam op de muur. Dan dek je de bovenste helft van het vergrootglas af met een blad papier. Wat zie je nu op de muur?',
         mening=[('Kenza', 'Alleen de onderste helft van het raam. De bovenste helft is weg, want die heb je afgedekt.'),
                 ('Bilal', 'Niets meer. Als het glas niet helemaal vrij is, kan er geen beeld gevormd worden.'),
                 ('Zoë', 'Alleen de bovenste helft van het raam. Het beeld staat omgekeerd, dus het wisselt om.'),
                 ('Rayan', 'Nog altijd het hele raam, maar minder fel. Er komt gewoon minder licht door.')],
         juist='D',
         lk={'A': 'Denkt dat elk deel van de lens één deel van het beeld maakt.',
             'B': 'Elk vrij stukje lens vormt nog een volledig beeld.',
             'C': 'Combineert de juiste kennis (omgekeerd beeld) met het foute idee van A.',
             'D': 'Klopt: alle stralen uit één punt van het voorwerp komen samen in hetzelfde beeldpunt, ook via de onderste helft.'},
         deel='2 Beeldvorming bij bolle lenzen',
         woorden='bolle lens, voorwerppunt, beeldpunt, lichtstralen',
         model='Rayan heeft gelijk. Uit elk punt van het raam vertrekken heel veel lichtstralen naar de lens. Na de lens komen alle '
               'stralen uit één punt van het raam samen in hetzelfde beeldpunt. Ook als je de bovenste helft afdekt, gaan er van elk '
               'punt nog stralen door de onderste helft. Je ziet dus nog het hele raam, maar met minder licht: het beeld is minder fel.'),

    # ---------------- 3NW · Thema 2 Krachten ----------------
    dict(pagina='cursus-zwaartekracht-wrijving-veer', van=1, scene='gsm',
         vraag='Je vriend stuurt een bericht: "Ik ben er binnen 10." Moet je nu meteen klaarstaan, of kan je nog snel douchen?',
         mening=[('Lucas', 'Meteen klaarstaan. Tien is een klein getal, dus hij is er bijna.'),
                 ('Amina', 'Gewoon douchen. Als iemand "10" zegt, bedoelt hij altijd minuten. Dat weet iedereen.'),
                 ('Yassine', 'Ik weet het niet. Tien seconden, tien minuten of tien uur: zonder dat woord zegt het getal niets.'),
                 ('Noor', 'Het getal is het belangrijkste. Wat erachter komt, is maar een detail.')],
         juist='C',
         lk={'A': 'Leest alleen het getal; de grootte hangt af van de eenheid.',
             'B': 'Gaat uit van een eenheid die niet gegeven is.',
             'C': 'Klopt: een meetresultaat is getal + eenheid.',
             'D': 'Typische fout in berekeningen: de eenheid vergeten.'},
         deel='1 Rekenen in de fysica',
         woorden='grootheid, eenheid, meetresultaat',
         model='Yassine heeft gelijk. Een meetresultaat bestaat altijd uit een getal en een eenheid. De grootheid is hier tijd, '
               'maar zonder eenheid weet je niet of het 10 s, 10 min of 10 h is. Dat is een groot verschil. Daarom schrijf je in de '
               'fysica bij elk getal de eenheid.'),

    dict(pagina='cursus-krachten-beweging', van=1, scene='kist_touwen',
         vraag='Twee vrienden verslepen een zware kist met twee touwen. Elk trekt met 30 newton, maar de touwen staan een beetje schuin uit elkaar. Hoe groot is de kracht samen?',
         mening=[('Sara', 'Samen 60 newton. Twee keer 30 is 60, dat is gewoon optellen.'),
                 ('Ilias', 'Minder dan 60 newton. Een deel van hun kracht gaat opzij, niet naar voor.'),
                 ('Elif', 'Samen 30 newton. Het gemiddelde van 30 en 30 is 30.'),
                 ('Jonas', 'Samen 0 newton. Ze trekken in een andere richting, dus de krachten heffen elkaar op.')],
         juist='B',
         lk={'A': 'Telt krachten op als getallen, zonder richting (alleen juist bij dezelfde richting en zin).',
             'B': 'Klopt: de resulterende kracht hangt af van de hoek; kleiner dan 60 N bij een hoek.',
             'C': 'Middelt in plaats van samen te stellen.',
             'D': 'Opheffen gebeurt alleen bij tegengestelde zin.'},
         deel='3 Krachten samenstellen',
         woorden='vector, richting, resulterende kracht',
         model='Ilias heeft gelijk. Een kracht is een vector: ze heeft een grootte én een richting. Je mag de getallen alleen '
               'optellen als de krachten dezelfde richting en zin hebben. Hier staan de touwen schuin. Als je de krachten tekent en '
               'samenstelt, is de resulterende kracht kleiner dan 60 N. Hoe groter de hoek, hoe kleiner de resulterende kracht.'),

    dict(pagina='cursus-krachten-beweging', van=5, scene='voetbal',
         vraag='Je trapt een voetbal over het speelplein. Hij rolt nog een eind verder en stopt dan. Waarom rolt hij verder, en waarom stopt hij?',
         mening=[('Amina', 'Mijn voet gaf de bal kracht mee. Die kracht raakt op, zoals de batterij van je gsm.'),
                 ('Lucas', 'Als je stopt met trappen op je fiets, stop je ook. Zonder kracht geen beweging.'),
                 ('Noor', 'Een zware bal stopt snel. Een lichte bal, zoals een pingpongbal, rolt veel verder.'),
                 ('Yassine', 'Na de trap duwt niets de bal nog vooruit. Hij rolt gewoon door, en het gras remt hem af.')],
         juist='D',
         lk={'A': 'De kracht zit "in" het voorwerp en raakt op (impetus). Heel hardnekkig.',
             'B': 'Beweging vraagt een kracht (Aristoteles). Ook bij de fiets remt de wrijving je af.',
             'C': 'Massa bepaalt hoe moeilijk de snelheid verandert, niet óf de bal stopt.',
             'D': 'Klopt: traagheid houdt de bal in beweging, de wrijving remt hem af.'},
         deel='5 Traagheid',
         woorden='traagheid, resulterende kracht, wrijving',
         model='Yassine heeft gelijk. Na de trap werkt er geen kracht meer naar voor. Door zijn traagheid wil de bal met '
               'dezelfde snelheid verder rollen. Het gras en de lucht oefenen een wrijvingskracht uit op de bal, tegen de beweging '
               'in. De resulterende kracht wijst dus naar achter: de bal gaat trager rollen tot hij stilligt. Zonder wrijving zou '
               'hij blijven rollen.'),

    dict(pagina='cursus-zwaartekracht-wrijving-veer', van=2, scene='iss',
         vraag='Astronauten zweven in het ruimtestation, 400 km boven de aarde. Is er daarboven geen zwaartekracht?',
         mening=[('Mehdi', 'Er is wel zwaartekracht, bijna even sterk als hier. Ze zweven omdat ze samen met het station vallen.'),
                 ('Fatima', 'Nee, in de ruimte is er geen zwaartekracht. Daarom zweeft alles.'),
                 ('Thomas', 'Er is geen lucht in de ruimte. Zonder lucht kan de aarde niet aan je trekken.'),
                 ('Hiba', 'Daarboven hebben ze geen massa meer. Daarom wegen ze niets en zweven ze.')],
         juist='A',
         lk={'A': 'Klopt: op 400 km is de zwaarteveldsterkte nog ongeveer 8,7 N/kg; gewichtloosheid door vrije val.',
             'B': 'De zwaartekracht neemt af met de afstand, maar is niet nul (de maan blijft rond de aarde draaien).',
             'C': 'Zwaartekracht heeft geen lucht nodig.',
             'D': 'Massa blijft overal gelijk; gewicht kan wel nul worden.'},
         deel='4 Massa, gewicht en gewichtloosheid',
         woorden='zwaartekracht, massa, gewicht, gewichtloosheid',
         model='Mehdi heeft gelijk. Ook op 400 km boven de aarde trekt de aarde nog aan de astronauten: de zwaartekracht is bijna '
               'even groot als op aarde. Hun massa blijft ook gelijk. Ze zweven omdat het station en de astronauten samen vallen. '
               'Ze oefenen dus geen kracht uit op een vloer of steun: hun gewicht is nul. Dat noemen we gewichtloosheid.'),

    dict(pagina='cursus-zwaartekracht-wrijving-veer', van=6, scene='kast_vloer',
         vraag='Je wil een zware kast verschuiven. In het begin moet je heel hard duwen. Zodra ze schuift, gaat het makkelijker. Hoe komt dat?',
         mening=[('Omar', 'In het begin moet je de kast een beetje optillen. Daarna hoeft dat niet meer.'),
                 ('Lina', 'Eens ze beweegt, duwt de beweging zelf mee. Dan heb je bijna geen kracht meer nodig.'),
                 ('Adam', 'Het is even zwaar. Je denkt alleen dat het makkelijker is, omdat je al op gang bent.'),
                 ('Emma', 'Een kast die stilstaat, zit meer vast aan de vloer dan een kast die al schuift.')],
         juist='D',
         lk={'A': 'Je tilt niets op; de normaalkracht blijft gelijk.',
             'B': 'Traagheid is geen kracht die meeduwt; bij constante snelheid is de duwkracht even groot als de wrijving.',
             'C': 'Het verschil is echt meetbaar met een krachtmeter.',
             'D': 'Klopt: de maximale statische wrijvingskracht is groter dan de dynamische wrijvingskracht.'},
         deel='7 De maximale statische wrijvingskracht',
         woorden='statische wrijvingskracht, dynamische wrijvingskracht, maximale statische wrijvingskracht',
         model='Emma heeft gelijk. Zolang de kast stilstaat, werkt er een statische wrijvingskracht. Om de kast in beweging te '
               'krijgen, moet je duwen met een kracht die groter is dan de maximale statische wrijvingskracht. Zodra de kast schuift, '
               'werkt er een dynamische wrijvingskracht, en die is kleiner. Daarom gaat schuiven makkelijker dan starten.'),

    dict(pagina='cursus-zwaartekracht-wrijving-veer', van=8, scene='veer_tas',
         vraag='Je hangt een tas aan een veer. De veer rekt 4 cm uit. Je hangt er nog een tweede, even zware tas bij. Hoeveel rekt de veer nu uit?',
         mening=[('Kenza', 'Nog altijd 4 cm. Het is dezelfde veer, dus ze rekt altijd evenveel uit.'),
                 ('Bilal', 'Meer dan 8 cm. Hoe verder een veer al uitgerekt is, hoe makkelijker ze verder rekt.'),
                 ('Zoë', '8 cm. Twee keer zoveel gewicht trekt de veer twee keer zo ver uit.'),
                 ('Rayan', 'Minder dan 8 cm. Hoe verder een veer uitgerekt is, hoe stijver ze wordt.')],
         juist='C',
         lk={'A': 'Verwart de veer (veerconstante) met de uitrekking.',
             'B': 'Voor een veer binnen haar grens geldt: uitrekking evenredig met de kracht.',
             'C': 'Klopt: wet van Hooke, F = k · Δl.',
             'D': 'Idem; k blijft gelijk zolang de veer niet te ver uitgerekt wordt.'},
         deel='8 Veerkracht',
         woorden='veerkracht, uitrekking, veerconstante, evenredig',
         model='Zoë heeft gelijk. Bij een veer is de uitrekking evenredig met de kracht: twee keer zo grote kracht geeft twee keer '
               'zo grote uitrekking (F = k · Δl). De veerconstante k blijft dezelfde. Met twee tassen is het gewicht twee keer zo '
               'groot, dus rekt de veer 8 cm uit. Dat klopt zolang je de veer niet te ver uitrekt.'),

    dict(pagina='cursus-krachtmoment', van=1, scene='deur',
         vraag='Bij bijna elke deur zit de klink ver van de scharnieren. Waarom niet in het midden of vlak bij de scharnieren?',
         mening=[('Sara', 'Dat is gewoon een gewoonte. Je kan de deur overal even makkelijk openduwen.'),
                 ('Mehdi', 'Ver van de scharnieren moet je minder hard duwen om de deur te laten draaien.'),
                 ('Elif', 'Dicht bij de scharnieren zou de deur kunnen breken. Daar is het hout zwakker.'),
                 ('Jonas', 'Aan die kant is de deur lichter. Dan moet je minder gewicht verplaatsen.')],
         juist='B',
         lk={'A': 'Het draaieffect hangt af van de arm, niet alleen van de kracht.',
             'B': 'Klopt: grotere arm → zelfde moment met een kleinere kracht (M = F · r).',
             'C': 'Brengt de sterkte van het materiaal in; niet de reden.',
             'D': 'Een deur is overal even zwaar per stuk; het gaat om de afstand tot de draaias.'},
         deel='1 Moment van een kracht',
         woorden='draaias, arm, moment van een kracht',
         model='Mehdi heeft gelijk. Een deur draait rond de scharnieren: dat is de draaias. Het draaieffect van een kracht is het '
               'moment: kracht maal arm (M = F · r). Hoe groter de arm, hoe kleiner de kracht die je nodig hebt voor hetzelfde '
               'moment. Daarom zit de klink zo ver mogelijk van de draaias.'),

    # ---------------- 3NW · Thema 4 Snelheid ----------------
    dict(pagina='cursus-snelheid', van=1, scene='bakker',
         vraag='Je wandelt van thuis naar de bakker, 300 m verder, en daarna terug naar huis. Hoeveel ben je verplaatst?',
         mening=[('Ilias', '600 m. Ik heb 300 m heen en 300 m terug gestapt.'),
                 ('Fatima', '300 m. De bakker ligt 300 m van mijn huis.'),
                 ('Thomas', 'Dat kan je niet zeggen zonder te weten hoelang je onderweg was.'),
                 ('Hiba', '0 m. Ik sta op het einde weer op dezelfde plaats als in het begin.')],
         juist='D',
         lk={'A': 'Verwart verplaatsing met de afgelegde weg.',
             'B': 'Kijkt naar de verste positie, niet naar begin en einde.',
             'C': 'Verwart verplaatsing met snelheid; tijd is niet nodig.',
             'D': 'Klopt: verplaatsing = eindpositie − beginpositie = 0 m.'},
         deel='1 Positie, tijdstip, verplaatsing en tijdsverloop',
         woorden='positie, verplaatsing, beginpositie, eindpositie',
         model='Hiba heeft gelijk. De verplaatsing is het verschil tussen je eindpositie en je beginpositie: Δx = x_eind − x_begin. '
               'Je begint thuis en eindigt thuis, dus je verplaatsing is 0 m. Je hebt wel 600 m gewandeld, maar dat is niet je '
               'verplaatsing.'),

    dict(pagina='cursus-snelheid', van=3, scene='meter',
         vraag='Een auto rijdt van Brussel naar Gent: 55 km in precies 1 uur. Toch stond de snelheidsmeter geen enkele keer op 55 km/h. Kan dat?',
         mening=[('Omar', 'Nee. Als je 55 km rijdt in 1 uur, rij je de hele tijd 55 km/h.'),
                 ('Lina', 'Nee. Dan was de snelheidsmeter kapot, want het moet kloppen.'),
                 ('Adam', 'Ja. Soms reed hij sneller, soms trager of stond hij stil. Gemiddeld komt het op 55 km/h uit.'),
                 ('Emma', 'Ja, want een snelheidsmeter toont altijd een beetje meer dan je echt rijdt.')],
         juist='C',
         lk={'A': 'Verwart gemiddelde snelheid met ogenblikkelijke snelheid (denkt aan een ERB).',
             'B': 'Idem, en zoekt de fout bij het meettoestel.',
             'C': 'Klopt: gemiddelde snelheid = totale verplaatsing / totale tijd.',
             'D': 'Een kleine afwijking van de meter verklaart het niet.'},
         deel='2.1 Gemiddelde en ogenblikkelijke snelheid',
         woorden='gemiddelde snelheid, ogenblikkelijke snelheid',
         model='Adam heeft gelijk. 55 km/h is de gemiddelde snelheid: de totale verplaatsing gedeeld door de totale tijd. De '
               'snelheidsmeter toont de ogenblikkelijke snelheid: de snelheid op dat moment. Die verandert de hele tijd, op de '
               'autosnelweg sneller, in de file trager. Gemiddeld kan het toch 55 km/h zijn.'),
]
