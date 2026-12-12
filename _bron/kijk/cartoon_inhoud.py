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
         vraag='Met een bolle lens maak je een beeld van het raam op de muur. Dan dek je de bovenste helft van de lens af met een blad papier. Wat zie je nu op de muur?',
         mening=[('Kenza', 'Alleen de onderste helft van het raam. De bovenste helft is weg, want die heb je afgedekt.'),
                 ('Bilal', 'Niets meer. Als de lens niet helemaal vrij is, kan er geen beeld gevormd worden.'),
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
    # ---------------- 4NW · Thema 1 Druk ----------------
    dict(pagina='cursus-druk-vaste-stoffen', van=1, scene='sneeuw',
         vraag='Met gewone schoenen zak je diep weg in verse sneeuw. Met sneeuwschoenen niet. Je bent toch even zwaar. Hoe komt dat?',
         mening=[('Amina', 'Sneeuwschoenen zijn van licht plastic. Daardoor weeg je samen minder.'),
                 ('Lucas', 'Grote schoenen schuiven de sneeuw opzij, in plaats van ze naar beneden te duwen. Zo zak je niet.'),
                 ('Yassine', 'Je gewicht wordt over een groter stuk sneeuw verdeeld. Elk stukje sneeuw moet minder dragen.'),
                 ('Noor', 'Sneeuwschoenen houden de sneeuw onder je koud, zodat ze hard blijft.')],
         juist='C',
         lk={'A': 'Het gewicht verandert nauwelijks; het gaat om de oppervlakte.',
             'B': 'Klinkt logisch, maar de sneeuw wordt nog steeds naar beneden ingedrukt, alleen minder per cm².',
             'C': 'Klopt: dezelfde kracht op een grotere oppervlakte geeft een kleinere druk (p = F/A).',
             'D': 'Temperatuur speelt hier geen rol.'},
         deel='1 Wat is druk? en 3 Drukverhogend en drukverlagend',
         woorden='druk, kracht, oppervlakte, drukverlagend',
         model='Yassine heeft gelijk. Je gewicht is met en zonder sneeuwschoenen even groot. Met sneeuwschoenen werkt die kracht op een veel '
               'grotere oppervlakte. De druk p = F/A wordt dan veel kleiner, en de sneeuw kan dat dragen. Sneeuwschoenen zijn drukverlagend.'),

    dict(pagina='cursus-druk-gassen', van=1, scene='rietje_drank',
         vraag='Je drinkt limonade met een rietje. De limonade gaat omhoog in het rietje. Wat brengt de limonade naar boven?',
         mening=[('Sara', 'De lucht boven het glas oefent een kracht uit op de limonade. In het rietje is er minder lucht.'),
                 ('Mehdi', 'Mijn mond trekt de limonade naar boven, zoals een stofzuiger stof opzuigt.'),
                 ('Elif', 'Het rietje is smal. Daardoor kruipt de limonade vanzelf omhoog, zoals water in een spons.'),
                 ('Jonas', 'De limonade wil vanzelf naar de plek waar de minste lucht is, zoals water naar beneden stroomt.')],
         juist='A',
         lk={'A': 'Klopt: luchtdruk buiten is groter dan de druk in het rietje; dat drukverschil brengt de limonade omhoog.',
             'B': 'Zuigen trekt niet: je verlaagt alleen de druk in het rietje (zelfde misconceptie als bij de zuignap).',
             'C': 'Capillariteit bestaat, maar is veel te klein om limonade tot in je mond te brengen.',
             'D': 'Een stof "wil" niets; het is een krachtenverschil.'},
         deel='2 Luchtdruk, kaartje en zuignap',
         woorden='luchtdruk, druk, onderdruk, kracht',
         model='Sara heeft gelijk. Als je zuigt, haal je lucht uit het rietje: daar ontstaat onderdruk. Op de limonade in het glas werkt nog '
               'de volle luchtdruk. Die druk is groter dan de druk in het rietje. Door dat drukverschil gaat de limonade omhoog. Je mond trekt niet.'),

    dict(pagina='cursus-druk-vloeistoffen', van=1, scene='stuwdam',
         vraag='Een stuwdam is onderaan veel dikker dan bovenaan. Waarom bouwen ingenieurs hem zo?',
         mening=[('Ilias', 'Onderaan moet de dam zijn eigen zware beton dragen. Daarom moet hij daar sterker zijn.'),
                 ('Fatima', 'Onderaan is het water kouder en zwaarder dan bovenaan, zoals in de zee.'),
                 ('Thomas', 'Hoe groter het meer achter de dam, hoe dikker de dam moet zijn. Het hangt af van hoeveel water er is.'),
                 ('Hiba', 'Hoe dieper je komt, hoe groter de kracht van het water op elk stukje van de dam.')],
         juist='D',
         lk={'A': 'Het eigen gewicht speelt mee in de bouw, maar is niet de reden waarom de vorm de diepte volgt.',
             'B': 'Temperatuur en dichtheid veranderen nauwelijks met de diepte.',
             'C': 'Sterke misconceptie: de hydrostatische druk hangt af van de diepte, niet van de hoeveelheid water.',
             'D': 'Klopt: p = ρ · g · h, de druk neemt toe met de diepte.'},
         deel='1 Hydrostatische druk',
         woorden='hydrostatische druk, diepte, massadichtheid',
         model='Hiba heeft gelijk. De hydrostatische druk hangt af van de diepte: p = ρ · g · h. Onderaan de dam is h het grootst, '
               'dus daar is de druk het grootst. De dam moet daar de grootste kracht per m² verdragen. De hoeveelheid water in het meer speelt geen rol.'),

    dict(pagina='cursus-archimedes', van=1, scene='schip_spijker',
         vraag='Een ijzeren schip van duizenden ton blijft drijven. Een klein ijzeren spijkertje zinkt meteen. Hoe kan dat?',
         mening=[('Omar', 'Grote voorwerpen drijven beter dan kleine. Het schip is gewoon heel groot.'),
                 ('Lina', 'De motor van het schip houdt het schip de hele tijd omhoog, zoals bij een vliegtuig.'),
                 ('Adam', 'Het schip neemt de plaats in van heel veel water. Dat water houdt het schip omhoog.'),
                 ('Emma', 'Het schip is van een ander soort ijzer, dat lichter is dan het ijzer van een spijker.')],
         juist='C',
         lk={'A': 'Groot alleen is niet genoeg: een massief ijzeren blok van die grootte zinkt.',
             'B': 'Een stilliggend schip zonder motor drijft ook.',
             'C': 'Klopt: archimedeskracht = gewicht van de verplaatste vloeistof; het schip is hol (kleine gemiddelde dichtheid).',
             'D': 'De dichtheid van ijzer is overal ongeveer gelijk.'},
         deel='1 Waar komt de archimedeskracht vandaan? en 3 Zinken, zweven, stijgen en drijven',
         woorden='archimedeskracht, ondergedompeld volume, massadichtheid, drijven',
         model='Adam heeft gelijk. Op elk voorwerp in water werkt een archimedeskracht naar boven: F<sub>A</sub> = ρ<sub>vl</sub> · g · V<sub>ond</sub>. '
               'Het schip is hol en neemt de plaats in van heel veel water. Daardoor is de archimedeskracht even groot als het gewicht van het schip: het drijft. '
               'Het spijkertje verplaatst maar heel weinig water: de archimedeskracht is kleiner dan zijn gewicht, en het zinkt.'),

    # ---------------- 4NW · Thema 2 Energie en vermogen ----------------
    dict(pagina='cursus-energie-systemen', van=1, scene='gsm_leeg',
         vraag='Je laadt je gsm ’s avonds volledig op. De volgende avond is de batterij leeg. Waar is de energie naartoe?',
         mening=[('Kenza', 'De energie is opgebruikt, zoals benzine in een auto. Ze bestaat niet meer.'),
                 ('Bilal', 'De energie is omgezet in licht, geluid en vooral warmte. Daarom wordt je gsm warm.'),
                 ('Zoë', 'De energie zit nog in de batterij, maar ze is "moe" geworden en kan niet meer werken.'),
                 ('Rayan', 'De energie is langs de lader terug naar het stopcontact gegaan.')],
         juist='B',
         lk={'A': 'Klassieke misconceptie: energie verdwijnt niet, ze wordt omgezet.',
             'B': 'Klopt: chemische energie → elektrische energie → licht, geluid, thermische energie.',
             'C': 'Er is geen "vermoeide" energie; de chemische energie is omgezet.',
             'D': 'Er is geen stroom terug naar het net.'},
         deel='3 Vormen van energie en omzettingen',
         woorden='chemische energie, elektrische energie, thermische energie, omzetting',
         model='Bilal heeft gelijk. Energie verdwijnt nooit. In de batterij zit chemische energie. Die wordt omgezet in elektrische energie, '
               'en daarna in licht (het scherm), geluid en vooral thermische energie: je gsm wordt warm. Die warmte verspreidt zich in de omgeving.'),

    dict(pagina='cursus-arbeid-vermogen', van=1, scene='tas_omhoog',
         vraag='Je houdt een zware boekentas tien minuten stil boven je hoofd. Je armen doen pijn. Krijgt de tas daardoor energie bij?',
         mening=[('Sara', 'Ja, heel veel. Ik word er heel moe van, dus ik geef veel energie aan de tas.'),
                 ('Ilias', 'Ja, want de zwaartekracht trekt de hele tijd aan de tas.'),
                 ('Elif', 'Een beetje. De tas wordt warm van mijn handen, en warmte is ook energie.'),
                 ('Jonas', 'Nee. De tas gaat niet hoger en niet sneller. Moe worden is iets anders.')],
         juist='D',
         lk={'A': 'Vermoeidheid (energie in je spieren) ≠ arbeid op de tas.',
             'B': 'De zwaartekracht levert geen arbeid als er geen verplaatsing is.',
             'C': 'Afleiding; geen arbeid door de kracht van je armen.',
             'D': 'Klopt: W = F · Δx en Δx = 0 → W = 0 J op de tas.'},
         deel='1 Arbeid',
         woorden='arbeid, kracht, verplaatsing, energie',
         model='Jonas heeft gelijk. Arbeid is W = F · Δx. Je oefent wel een kracht uit op de tas, maar de tas verplaatst niet: Δx = 0 m. '
               'Dus W = 0 J: de tas krijgt geen energie bij. Je wordt wel moe, omdat je spieren energie omzetten in warmte.'),

    dict(pagina='cursus-energie-behoud', van=1, scene='bal_botst',
         vraag='Je laat een bal vallen. Hij botst terug, maar komt nooit meer zo hoog als waar je hem losliet. Waar is die energie naartoe?',
         mening=[('Omar', 'De energie is verdwenen. Na elke botsing is er gewoon minder.'),
                 ('Lina', 'De grond houdt bij elke botsing wat energie vast en geeft ze niet terug.'),
                 ('Adam', 'Bij elke botsing wordt een deel van de energie warmte en geluid.'),
                 ('Emma', 'De zwaartekracht neemt bij elke botsing wat energie uit de bal.')],
         juist='C',
         lk={'A': 'Energie verdwijnt niet (wet van behoud van energie).',
             'B': 'Half: een deel gaat naar de grond, maar als thermische energie en geluid, niet "vastgehouden".',
             'C': 'Klopt: energiedissipatie naar thermische energie en geluid.',
             'D': 'De zwaartekracht zet E<sub>pot</sub> om in E<sub>kin</sub> en terug; ze "neemt" geen energie weg.'},
         deel='3 Energiedissipatie en rendement',
         woorden='behoud van energie, energiedissipatie, thermische energie, rendement',
         model='Adam heeft gelijk. Energie gaat nooit verloren: de totale energie blijft gelijk. Bij elke botsing wordt een deel van de energie '
               'van de bal omgezet in thermische energie en geluid. Die energie kan de bal niet meer gebruiken om omhoog te gaan: dat is energiedissipatie. '
               'Daarom komt hij telkens minder hoog.'),

    # ---------------- 4NW · Thema 3 Warmte en gassen ----------------
    dict(pagina='cursus-warmte', van=1, scene='banken',
         vraag='Een metalen bank en een houten bank staan de hele nacht naast elkaar buiten. ’s Morgens voelt het metaal veel kouder aan. Is het metaal echt kouder?',
         mening=[('Mehdi', 'Nee, ze zijn even koud. Metaal neemt gewoon sneller warmte uit je hand weg.'),
                 ('Fatima', 'Ja. Metaal trekt de kou van de nacht aan. Hout doet dat niet.'),
                 ('Thomas', 'Ja. Hout maakt zelf een beetje warmte, het is een levend materiaal.'),
                 ('Hiba', 'Ja. Metaal is zwaarder, dus het koelt ’s nachts meer af.')],
         juist='A',
         lk={'A': 'Klopt: thermisch evenwicht (zelfde temperatuur); metaal is een goede warmtegeleider.',
             'B': '"Kou" is geen stof die stroomt; warmte stroomt van warm naar koud.',
             'C': 'Hout maakt geen warmte.',
             'D': 'Massa bepaalt niet de eindtemperatuur na een hele nacht.'},
         deel='1 Temperatuur, warmte en thermisch evenwicht en 3 Geleiding, convectie en straling',
         woorden='temperatuur, thermisch evenwicht, warmtegeleiding, warmte',
         model='Mehdi heeft gelijk. Na een hele nacht hebben beide banken dezelfde temperatuur als de lucht: er is thermisch evenwicht. '
               'Metaal is een goede warmtegeleider: het voert de warmte van je hand snel weg. Daardoor voelt het kouder aan. Hout geleidt slecht.'),

    dict(pagina='cursus-faseovergangen', van=1, scene='pot_vuur',
         vraag='Water kookt in een pot op het vuur. Je zet het vuur nog hoger. Wordt het kokende water dan warmer dan 100 °C?',
         mening=[('Kenza', 'Ja. Hoe hoger het vuur, hoe warmer het water. Dat is toch altijd zo bij verwarmen.'),
                 ('Bilal', 'Nee. De extra warmte gaat naar het verdampen. Het water kookt alleen harder.'),
                 ('Zoë', 'Ja, maar alleen een paar graden, tot ongeveer 105 °C. Dan kookt het harder.'),
                 ('Rayan', 'Nee, want niets kan warmer worden dan 100 °C, ook de damp niet.')],
         juist='B',
         lk={'A': 'Misconceptie: meer warmte → altijd hogere temperatuur. Tijdens de faseovergang blijft T constant (latente warmte).',
             'B': 'Klopt: de toegevoerde warmte wordt gebruikt voor de faseovergang (verdampen).',
             'C': 'Bij normale luchtdruk blijft kokend water 100 °C.',
             'D': 'Waterdamp kan wel warmer worden dan 100 °C, als je hem verder verwarmt.'},
         deel='1 Merkbare en latente warmte',
         woorden='kookpunt, latente warmte, verdampen, temperatuur',
         model='Bilal heeft gelijk. Zolang het water kookt, blijft de temperatuur 100 °C. De extra warmte is latente warmte: '
               'ze wordt gebruikt om het water te laten verdampen, niet om de temperatuur te verhogen. Het water kookt alleen harder.'),

    dict(pagina='cursus-gaswetten', van=1, scene='ballon_diepvries',
         vraag='Je legt een opgeblazen ballon een uur in de diepvries. Hoe ziet de ballon eruit als je hem eruit haalt?',
         mening=[('Sara', 'Kleiner. De lucht in de ballon is afgekoeld en neemt minder plaats in.'),
                 ('Lucas', 'Even groot. Er zit nog evenveel lucht in, dus hij blijft even groot.'),
                 ('Elif', 'Groter. Koude lucht is zwaarder en duwt harder tegen de ballon.'),
                 ('Jonas', 'Gesprongen. Door de kou wordt het rubber broos en het barst.')],
         juist='A',
         lk={'A': 'Klopt: bij (ongeveer) constante druk is V evenredig met T (in kelvin).',
             'B': 'Verwart hoeveelheid gas (n) met volume.',
             'C': 'Koude lucht heeft een grotere dichtheid, maar de deeltjes botsen minder hard: het volume wordt kleiner.',
             'D': 'Afleiding; de ballon springt niet.'},
         deel='1 Drie gaswetten',
         woorden='volume, temperatuur, druk, deeltjesmodel',
         model='Sara heeft gelijk. In de diepvries daalt de temperatuur van de lucht in de ballon. De deeltjes bewegen trager en botsen minder hard '
               'tegen de wand. Bij dezelfde druk neemt het gas dan minder plaats in: het volume wordt kleiner (V is evenredig met T in kelvin). '
               'Als de ballon weer opwarmt, wordt hij weer groter.'),

    # ---------------- 4NW · Thema 4 Elektriciteit ----------------
    dict(pagina='cursus-lading-stroom', van=1, scene='ballon_muur',
         vraag='Je wrijft een ballon over je trui. Daarna blijft de ballon aan de muur hangen. Hoe komt dat?',
         mening=[('Omar', 'Door het wrijven wordt de ballon een beetje kleverig, zoals plakband.'),
                 ('Lina', 'De ballon is warm geworden van het wrijven. Warme dingen blijven beter plakken.'),
                 ('Adam', 'De ballon is magnetisch geworden, zoals een magneet op de koelkast.'),
                 ('Emma', 'Er zijn kleine deeltjes van je trui naar de ballon gegaan. Nu trekt hij de muur aan.')],
         juist='D',
         lk={'A': 'Geen lijm: het effect verdwijnt na een tijd (de lading lekt weg).',
             'B': 'Warmte speelt geen rol.',
             'C': 'Verwarring tussen elektrische lading en magnetisme.',
             'D': 'Klopt: elektronen gaan van de trui naar de ballon; de geladen ballon trekt de (neutrale) muur aan.'},
         deel='1 Positieve en negatieve lading',
         woorden='lading, elektron, negatief geladen, aantrekken',
         model='Emma heeft gelijk. Bij het wrijven gaan er elektronen van je trui naar de ballon. De ballon heeft dan een overschot aan elektronen: '
               'hij is negatief geladen. Een geladen voorwerp trekt een neutraal voorwerp, zoals de muur, aan. Daarom blijft de ballon hangen.'),

    dict(pagina='cursus-lading-stroom', van=3, scene='lamp_schakelaar',
         vraag='Je zet het licht aan. De lamp brandt meteen, ook al zit de schakelaar 10 meter verder. Hoe kan dat zo snel gaan?',
         mening=[('Mehdi', 'De stroom vliegt bliksemsnel door de draad, van de schakelaar naar de lamp.'),
                 ('Fatima', 'In de draad zitten al deeltjes die kunnen bewegen. Ze bewegen overal tegelijk.'),
                 ('Thomas', 'De stroom zit al in de lamp. Hij wacht tot je de schakelaar omzet.'),
                 ('Hiba', 'De stroom komt uit de schakelaar. Die zit dichter bij de lamp dan je denkt, in de muur.')],
         juist='B',
         lk={'A': 'Misconceptie: de elektronen zelf bewegen heel traag (mm/s); alleen het "signaal" gaat snel.',
             'B': 'Klopt: vrije elektronen zitten overal in de kring en beginnen samen te bewegen.',
             'C': 'De stroom "wacht" niet; zonder gesloten kring is er geen stroom.',
             'D': 'De schakelaar is geen spanningsbron.'},
         deel='4 Stroom en stroomsterkte',
         woorden='stroom, vrije elektronen, gesloten stroomkring, spanningsbron',
         model='Fatima heeft gelijk. In een metalen draad zitten overal vrije elektronen. Als je de kring sluit, zorgt de spanningsbron ervoor dat '
               'ze overal tegelijk beginnen te bewegen, ook in de lamp. Daarom brandt de lamp meteen, ook al bewegen de elektronen zelf maar traag.'),

    dict(pagina='cursus-stroomkring', van=1, scene='vogel_draad',
         vraag='Een vogel zit op een hoogspanningskabel en krijgt geen schok. Een mens die vanop de grond zo’n kabel aanraakt, wel. Waarom?',
         mening=[('Kenza', 'Vogels hebben veren en een dikke huid. Die laten geen stroom door.'),
                 ('Bilal', 'De stroom gaat zo snel door de kabel dat hij geen tijd heeft om in de vogel te gaan.'),
                 ('Zoë', 'De vogel zit met beide poten op dezelfde kabel. Daardoor gaat er geen stroom door hem.'),
                 ('Rayan', 'De vogel is te licht. Lichte dieren voelen de stroom niet, zware mensen wel.')],
         juist='C',
         lk={'A': 'Veren isoleren een beetje, maar dat is niet de reden (een vogel die twee kabels raakt, sterft wel).',
             'B': 'Stroom "kiest" geen weg op basis van snelheid.',
             'C': 'Klopt: geen spanning (potentiaalverschil) over de vogel → geen stroom. De mens staat op de grond: wel spanning, wel stroom (elektrocutie).',
             'D': 'Massa speelt geen rol.'},
         deel='3 Risico’s en veiligheid',
         woorden='spanning, stroom, gesloten stroomkring, elektrocutie',
         model='Zoë heeft gelijk. Er gaat alleen stroom door een voorwerp als er een spanning over staat. De twee poten van de vogel zitten op dezelfde kabel: '
               'er is geen spanning tussen, dus er gaat geen stroom door de vogel. Een mens die vanop de grond de kabel aanraakt, maakt een gesloten kring '
               'tussen de kabel en de aarde. Dan staat er een grote spanning over zijn lichaam en gaat er stroom door: elektrocutie.'),

    dict(pagina='cursus-schakelingen-4nw', van=1, scene='slinger',
         vraag='Thuis brandt de keukenlamp nog als de lamp in de living stuk is. Bij een oude kerstslinger gaan alle lampjes uit als er één stuk is. Hoe komt dat verschil?',
         mening=[('Sara', 'De lampen in huis zijn sterker en beter gemaakt dan die kleine kerstlampjes.'),
                 ('Ilias', 'In huis heeft elke lamp een eigen weg. In de slinger gaat de stroom door alle lampjes.'),
                 ('Noor', 'Een kerstslinger krijgt te weinig stroom om zoveel lampjes tegelijk te laten branden.'),
                 ('Jonas', 'In huis zit een zekering die de andere lampen beschermt als er één stuk is.')],
         juist='B',
         lk={'A': 'De kwaliteit van de lamp verklaart het niet.',
             'B': 'Klopt: huis = parallelschakeling, oude slinger = serieschakeling.',
             'C': 'Afleiding.',
             'D': 'Een zekering beschermt tegen overbelasting, niet tegen een kapotte lamp.'},
         deel='1 Serie en parallel',
         woorden='serieschakeling, parallelschakeling, stroomkring',
         model='Ilias heeft gelijk. In een huis zijn de lampen parallel geschakeld: elke lamp heeft een eigen stroomkring. Is één lamp stuk, dan blijft '
               'de kring van de andere lampen gesloten. In een oude kerstslinger staan de lampjes in serie: de stroom moet door elk lampje. '
               'Is er één stuk, dan is de hele kring onderbroken.'),
]
