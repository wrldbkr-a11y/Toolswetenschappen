# Eén cursuspagina kan meerdere toetsen dekken. Dan splitsen we de remediëring per toets.
# Per deel: welke lesdoelen (index in de lesdoelen van de pagina, vanaf 0), welke oefeningen en welke vragen (index, vanaf 0).
# De koppeling oefening → lesdoel komt uit perdoel.py (MAP van de oorspronkelijke kaart).
SPLIT = {
 'krachten': [
  dict(id='krachten-inleiding', titel='Inleiding krachten: effect en tekenen', plaats='Thema 2 · H2 (2.1–2.2)', doelen=[0, 1, 2, 3], oef=[1, 2, 3, 4, 5], vragen=[],
       strat='toets', opdr='Schrijf met je cursus dicht op: wat is het statisch en wat is het dynamisch effect van een kracht? Geef van elk een voorbeeld. Wat zijn de vier kenmerken van een kracht? Teken daarna een kracht van 60 N naar rechts, op schaal (1 cm ≙ 20 N), met een schaallijn van 1 cm. Kijk na en verbeter in het groen.',
       tool=('krachten-construeren.html', 'Krachten construeren'), extra=('krachten-construeren.html', 'Oefenen in de tool Krachten construeren')),
  dict(id='krachten-samenstellen', titel='Samenstellen en ontbinden van krachten', plaats='Thema 2 · H2 (2.3–2.4)', doelen=[4, 5], oef=[6, 7, 8, 9, 10, 11, 12, 13, 14, 15], vragen=[0, 1, 3, 4],
       strat='schema', opdr='Teken op schaal (1 cm ≙ 10 N) twee krachten van 30 N en 50 N op hetzelfde punt: eens in dezelfde zin, eens in tegengestelde zin en eens loodrecht op elkaar. Teken telkens de resulterende kracht en schrijf de grootte erbij. Ontbind daarna een schuine kracht volgens twee gegeven richtingen.',
       tool=('krachten-construeren.html#1.1', 'Krachten samenstellen en ontbinden'), extra=('krachten-construeren.html', 'Oefenen in de tool Krachten construeren')),
  dict(id='krachten-beweging', titel='Kracht en beweging', plaats='Thema 2 · H3', doelen=[6, 7, 8], oef=[16, 17, 18, 19, 20, 21, 22, 23], vragen=[2],
       strat='redenering', opdr='Leg in vier stappen uit wat er met je lichaam gebeurt als de bus plots remt: vóór, wat verandert er, traagheid, gevolg. Leg daarna uit wat er met de snelheid van een fiets gebeurt als de resulterende kracht naar achteren wijst.',
       tool=('krachten-beweging.html', 'Traagheid en beweging'), extra=('krachten-beweging.html', 'Oefenen in de tool Traagheid en beweging')),
 ],
 'zw-wrijving-veer': [
  dict(id='rekenen-3nw', titel='Rekenen in de fysica', plaats='Thema 2 · H1', doelen=[0, 1], oef=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], vragen=[],
       strat='toets', opdr='Schrijf met je cursus dicht op hoe je een eenheid omzet naar de SI-eenheid (vervang het voorvoegsel door een macht van 10), hoe je een getal in wetenschappelijke notatie schrijft en hoe je beduidende cijfers telt. Geef bij elk een voorbeeld. Kijk na en verbeter in het groen.',
       tool=('rekenen-fysica.html', 'Rekenen in de fysica'), extra=('rekenen-fysica.html', 'Oefenen in de tool Rekenen in de fysica')),
  dict(id='zwaartekracht-3nw', titel='Zwaartekracht', plaats='Thema 2 · H4', doelen=[2, 3, 4, 5, 6, 7, 8], oef=[11, 12, 13, 14, 15, 16, 17, 18, 19, 25], vragen=[0],
       strat='schema', opdr='Teken een boek op een tafel en duid de zwaartekracht, de normaalkracht en het gewicht aan: in welk punt en op welk voorwerp. Schrijf bij elke kracht wie ze uitoefent. Schrijf eronder het verschil tussen massa, zwaartekracht en gewicht.',
       tool=('krachten.html#zw4', 'Krachten · drie krachten'), extra=('krachten.html#zw1', 'Oefenen in de tool Krachten')),
  dict(id='wrijving-3nw', titel='Wrijvingskracht', plaats='Thema 2 · H5', doelen=[9, 10, 11, 12], oef=[20, 21, 22, 23, 24, 26], vragen=[1],
       strat='schema', opdr='Teken een kist die met constante snelheid over de vloer schuift, met alle krachten. Schrijf bij de wrijvingskracht of ze statisch of dynamisch is. Leg daarna uit waarom rollen minder wrijving geeft dan glijden.',
       tool=('krachten.html#wr1', 'Krachten · wrijving'), extra=('krachten.html#wr1', 'Oefenen in de tool Krachten')),
  dict(id='veerkracht-3nw', titel='Veerkracht', plaats='Thema 2 · H6', doelen=[13, 14, 15, 16, 17, 18], oef=[27, 28, 29, 30, 31, 32, 33], vragen=[2],
       strat='redenering', opdr='Leg uit wat een veerconstante van 50 N/m betekent. Leg ook uit hoe je in een grafiek van de veerkracht tegen de uitrekking ziet welke veer het stijfst is, en wanneer de wet van Hooke niet meer geldt.',
       tool=('krachten.html#ve1', 'Krachten · veerkracht'), extra=('krachten.html#ve1', 'Oefenen in de tool Krachten')),
 ],
}
