"""Inhoud van de conceptcartoons: één per hoofdstuk (cursuspagina).

Per pagina:
  vraag   de verwonderende startvraag (kort, gewone woorden)
  scene   naam van de tekening in het midden (zie SCENES in cartoon.py)
  mening  4 meningen (naam, tekst). Eén of twee kloppen; de andere zijn de typische misconcepties.
          Elke mening even overtuigend: een reden uit het dagelijks leven, gewone taal, ongeveer even lang.
          De juiste mening krijgt geen vakwoorden en staat niet altijd op dezelfde plaats.
  juist   de letters van de meningen die kloppen (alleen voor de leerkracht)
  lk      per letter de misconceptie of de reden (alleen voor de leerkracht)
  deel    het deel waarin het antwoord valt (leerkracht: daar even terugblikken)
  woorden de vakwoorden die de leerling op het einde gebruikt
  model   modelantwoord (online openklikbaar, niet in de Word-versie voor leerlingen)
"""

CARTOONS = {
    'cursus-krachten-beweging': {
        'vraag': 'Je trapt een voetbal over het speelplein. Hij rolt nog een eind verder en stopt dan. '
                 'Waarom rolt hij verder, en waarom stopt hij?',
        'scene': 'voetbal',
        'mening': [
            ('Amina', 'Mijn voet gaf de bal kracht mee. Die kracht raakt op, zoals de batterij van je gsm.'),
            ('Lucas', 'Als je stopt met trappen op je fiets, stop je ook. Zonder kracht geen beweging.'),
            ('Noor', 'Een zware bal stopt snel. Een lichte bal, zoals een pingpongbal, rolt veel verder.'),
            ('Yassine', 'Na de trap duwt niets de bal nog vooruit. Hij rolt gewoon door, en het gras remt hem af.'),
        ],
        'juist': 'D',
        'lk': {
            'A': 'De kracht zit "in" het voorwerp en raakt op (impetus). Heel hardnekkig.',
            'B': 'Beweging vraagt een kracht (Aristoteles). Ook bij de fiets remt de wrijving je af.',
            'C': 'Massa bepaalt hoe moeilijk de snelheid verandert, niet óf de bal stopt.',
            'D': 'Klopt: traagheid houdt de bal in beweging, de wrijving remt hem af.',
        },
        'deel': '5 Traagheid',
        'woorden': 'traagheid, resulterende kracht, wrijving',
        'model': 'Yassine (D) heeft gelijk. Na de trap werkt er geen kracht meer naar voor. Door zijn traagheid '
                 'wil de bal met dezelfde snelheid verder rollen. Het gras en de lucht oefenen een wrijvingskracht '
                 'uit op de bal, tegen de beweging in. De resulterende kracht wijst dus naar achter: de bal gaat '
                 'trager rollen tot hij stilligt. Zonder wrijving zou hij blijven rollen.',
    },
}
