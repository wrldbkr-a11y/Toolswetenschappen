"""Route per lesdoel: 'test|opstap|controle|LPD' (volgorde = lesdoelen in de checklist van het hoofdstuk).
test = de oefening waarin de leerling zelf het werkwoord uitvoert · opstap = wat je eerst maakt als dat niet lukt
controle = een andere situatie met hetzelfde principe (extra X, uitdaging U, gemengd G of extra E) · TJ = Test jezelf in het deel · LU = zelf uitleggen in 3 zinnen en vergelijken met het deel · - = geen
LPD: nummer in het leerplan van de richting; '-' = geen leerplandoel (ondersteunend)."""
ROUTE = {
# ---------------- fysica 3NW (II-NatS-d)
'zien-door-licht': '9|1|-|4F;2|TJ|-|4F;4|TJ|U1|4F;TJ|-|-|4F;3|TJ|-|4F;5|4|U1|4F;7|8|-|4F;8|7|U2|4F',
'weerkaatsing': '4|TJ|-|4F;1|TJ|2|4F;2|1|U1|4F;1|TJ|U1|4F;3|TJ|4|4F;3|TJ|4|4F;11|TJ|-|4F;6|1|7|5F;5|6|U2|5F;U3|TJ|-|4F',
'lichtbreking': '8|1|9|4F;2|1|3|4F;8|1|U3|4F;LU|2|-|4F;6|2|U1|4F;7|1|U2|4F;3|7|4|4F',
'lenzen': '2|1|3|5F;3|2|7|5F;4|2|U2|5F;14|3|U1|5F',
'zwaartekracht-wrijving-veer': '2|1|8|3S;6|4|7|3S;19|11|-|3F;17|TJ|16|3F;12|11|U2|1F;13|TJ|-|1F;19|14|U3|3F;TJ|14|-|3F;17|15|18|3F;22|20|24|7F;26|20|-|7F;26|20|U1|7F;21|TJ|U2|7F;30|TJ|-|3F;27|TJ|32|3F;27|TJ|31|1F;29|TJ|-|1F;LU|-|-|3F;LU|-|-|3F',
'krachten-beweging': '1|TJ|-|3F;1|TJ|-|3F;2|TJ|5|3F;14|3|12|3F;10|6|12|7F;14|13|E2|7F;21|17|-|3F;20|18|U4|3F;19|16|25|3F',
'krachtmoment': '1|TJ|U1|8F;2|1|3|8F;4|TJ|-|8F;2|1|G3|8F;2|3|-|8F;4|TJ|8|8F;5|4|6|8F;5|2|U2|8F',
'snelheid': '1|TJ|-|2F;LU|-|-|2F;2|TJ|G2|1F;TJ|-|-|2F;4|TJ|-|2F;4|TJ|U1|2F;3|2|U1|1F;5|4|U2|2F;4|TJ|-|2F;LU|4|-|2F;7|4|13|2F;U2|6|-|2F;8|TJ|-|2F',
# ---------------- fysica 4NW
'druk-vaste-stoffen': '6|TJ|-|6F;2|1|7|1F;3|2|4|1F;6|K1|U1|6F;5|TJ|-|6F',
'druk-gassen': '4|TJ|U2|6F;6|K1|-|6F;8|TJ|U3|6F;4|TJ|U1|6F;7|TJ|-|6F;2|1|9|1F;LU|5|-|6F;3|TJ|-|6F;8|2|U3|1F',
'druk-vloeistoffen': 'LU|-|-|6F;7|6|U4|6F;6|TJ|-|6F;7|TJ|-|6F;1|TJ|9|1F;3|1|4|1F;2|1|U1|6F;10|TJ|U3|1F;11|TJ|U2|6F;8|11|U2|1F',
'archimedes': '12|TJ|-|7F;13|1|14|7F;1|TJ|6|7F;3|1|4|1F;12|TJ|-|7F;2|1|5|7F;10|TJ|11|7F;7|2|-|7F;8|2|9|7F',
'energie-systemen': '1|TJ|-|9F;10|TJ|-|9F;11|2|X1|9F;8|TJ|16|9F;3|TJ|U1|10F;7|3|6|1F',
'arbeid-vermogen': '3|TJ|12|10F;2|1|5|10F;4|1|U1|1F;6|TJ|U1|10F;TJ|-|-|11F;10|7|U2|11F;8|9|-|1F',
'energie-behoud': '3|1|-|9F;9|TJ|-|9F;2|4|7|10F;11|TJ|-|10F;10|11|-|11F;1|TJ|U3|11F;10|1|U1|11F',
'warmte': 'TJ|-|-|13F;2|TJ|-|13F;TJ|-|-|13F;LU|-|-|13F;3|TJ|-|1F;1|TJ|X1|13F;6|TJ|U2|13F;5|4|11|15F;7|4|U3|15F',
'faseovergangen': '2|1|U3|14F;K1|TJ|-|14F;6|TJ|U2|14F;4|3|U3|14F;2|1|-|14F;5|TJ|6|15F;7|5|U1|15F',
'gaswetten': '3|TJ|U2|12F;4|TJ|5|12F;6|TJ|7|12F;LU|-|-|12F;13|TJ|-|12F;8|3|U1|12F;13|8|-|12F;2|TJ|4|13F',
'lading-stroom': '1|TJ|-|16F;3|TJ|-|16F;4|TJ|11|16F;LU|-|-|16F;2|TJ|-|16F;5|TJ|U3|16F',
'stroomkring': 'LU|-|-|16F;1|TJ|-|16F;13|2|X1|16F;3|TJ|-|16F;13|2|X1|16F;13|2|X1|16F;4|TJ|-|16F;14|10|U2|19F+;14|10|X2|19F+;11|TJ|-|17F;11|TJ|-|17F;12|5|-|17F',
'schakelingen-4nw': '1|TJ|2|18F;4|3|7|18F;5|TJ|U1|18F;6|3|U3|18F',
# ---------------- fysica 5Wet (III-NatS-d)
'ladingen': '3|1|-|2F;3|TJ|-|2F;2|1|U2|2F;8|TJ|-|2F;5|10|U3|2F;9|TJ|-|2F;6|3|U1|2F;7|TJ|-|2F;10|TJ|11|2F;8|TJ|-|2F',
'coulomb': '10|TJ|9|2F;1|TJ|9|2F;2|1|U1|1F;3|1|4|2F;5|10|6|2F;8|10|U3|2F',
'elektrisch-veld': '13|TJ|2|3F;3|TJ|U1|3F;2|1|6|3F;3|TJ|-|3F;8|TJ|4|3F;8|TJ|-|3F;4|9|-|3F;19|2|5|3F;7|TJ|-|3F;7|TJ|U3|3F',
'potentiaal': '7|TJ|-|4F;8|1|-|4F;1|TJ|-|4F;LU|-|-|4F;2|TJ|-|4F;3|2|-|4F;9|2|-|4F;9|2|-|4F;4|8|U1|4F;15|6|5|4F',
'schakelingen': '4|1|5|1K;4|3|6|1K;5|4|U2|1K',
'magnetisme': '1|TJ|-|5F;7|TJ|-|5F;1|TJ|-|5F;8|TJ|-|5F;8|TJ|-|5F;5|7|-|5F;2|3|U3|5F;4|TJ|U2|5F;LU|3|-|5F',
'lorentzkracht': '2|1|U2|6F;11|2|X1|6F;7|TJ|-|6F;4|1|U3|6F;3|1|U1|6F;LU|-|-|6F;7|TJ|-|6F;6|TJ|-|6F',
'inductie': 'G5|TJ|-|7F;K1|TJ|U1|7F;3|TJ|U2|7F;2|TJ|G4|7F;1|TJ|U3|7F;4|TJ|U1|7F;TJ|-|-|7F;5|TJ|U2|7F;10|TJ|-|7F',
'atoommodel': '1|TJ|2|8F;3|TJ|-|8F;4|TJ|-|1F;5|TJ|-|24F;5|TJ|U2|24F;6|TJ|U2|24F;7|TJ|-|24F;14|TJ|X1|24F;8|1|-|24F;9|TJ|-|24F',
'kernverval': 'TJ|-|-|8F;1|TJ|-|8F;3|TJ|-|8F;9|TJ|G1|8F;9|TJ|U1|8F;9|TJ|G1|8F;TJ|9|-|8F;1|3|-|8F;4|TJ|U2|10F;2|TJ|-|8F;U3|TJ|-|10F;TJ|-|-|8F',
'radioactiviteit': '3|TJ|-|11F;3|TJ|-|11F;4|TJ|G2|11F;11|4|X2|11F;LU|3|-|11F;5|8|U1|10F;1|2|-|9F;6|TJ|U2|9F;TJ|1|-|9F;12|TJ|-|5S;11|3|X2|11F;12|2|X1|9F;TJ|-|-|9F',
# ---------------- 3ASO (II-Nat'-d)
'krachten-3aso': '1|TJ|E1|2S;1|TJ|E1|2S;8|4|E4|2S;3|2|E3|2S;9|TJ|E7|3F;10|TJ|11|3F;14|12|E8|3F;18|TJ|E14|3F;16|15|E27|3F;20|17|E12|3F;21|TJ|-|3F;23|TJ|E18|3F;26|TJ|E19|3F;23|TJ|E18|1F;24|23|-|1F;23|TJ|-|3F;25|TJ|E26|3F;28|27|E19|3F;35|TJ|-|3F;31|TJ|-|3F;30|TJ|E25|1F;32|30|E29|1F',
'snelheid-3aso': '1|TJ|E1|2F;LU|-|-|2F;7|TJ|-|2F;7|TJ|-|2F;2|TJ|E2|1F;8|TJ|-|2F;4|TJ|G1|2F;3|2|U1|1F;5|4|G2|2F;6|4|U2|2F;9|4|-|2F;9|4|-|2F;11|6|-|2F',
'waterhuishouding-planten': '5|TJ|U3|8B;5|1|-|8B;3|TJ|-|8B;8|E1|-|8B;5|3|U3|8B;6|3|-|8B;7|4|U1|8B;7|4|9|2B',
'homeostase': '7|2|-|1B;3|TJ|-|1B;1|TJ|-|1B;3|TJ|-|2B;2|TJ|-|1B;4|TJ|U1|2B;6|5|U2|2B;7|5|G1|2B',
'receptoren': '1|TJ|-|3B;2|TJ|-|3B;2|3|-|1B;2|3|5|1B;4|3|-|1B;6|3|U1|1B',
'oog': '3|1|-|3B;4|1|-|3B;3|1|U2|3B;9|TJ|-|3B;5|4|U1|3B;7|TJ|-|3B;6|TJ|-|3B;6|TJ|-|3B',
'receptoren-organismen': '5|1|U2|3B;5|2|U1|3B',
'reageren': '4|1|U1|1B;4|1|U1|1B;2|TJ|-|1B',
'spieren': '1|TJ|U1|5B;8|6|-|5B;6|TJ|-|5B;8|6|X1|5B;3|2|U1|5B;4|TJ|U2|5B',
'klieren': '4|1|U1|6B;2|1|U1|6B;3|TJ|-|6B;4|TJ|-|6B;6|TJ|U3|9B',
'zenuwstelsel': 'TJ|-|-|4B;TJ|4|-|4B;LU|-|-|4B;2|TJ|-|4B;1|TJ|-|4B;5|TJ|U1|4B;1|TJ|U3|4B;3|TJ|U2|4B',
'coordinatie': '3|TJ|U2|4B;4|1|G1|4B;1|4|-|4B;5|TJ|G2|7B;6|2|U1|7B;LU|-|-|7B',
'chemie-wetenschap': '1|TJ|U1|4C;2|3|U2|3S;4|TJ|U2|3S;5|6|U3|3S',
'chemie-mengsels': '1|2|-|1C;5|TJ|-|1C;1|2|U1|1C;3|TJ|-|1C;4|TJ|U2|1C;5|TJ|U3|1C;4|TJ|6|1C',
'chemie-scheidingstechnieken': '1|TJ|8|1C;5|3|G1|1C;5|3|U1|1C;2|TJ|E1|1C;6|TJ|U2|1C;7|4|-|1C;3|TJ|-|1C',
'chemie-atomen-elementen': '1|TJ|-|6C;2|3|-|6C;2|TJ|-|6C;6|2|U1|6C;4|5|-|3C',
'chemie-atoombouw': '9|1|U3|6C;1|TJ|-|6C;2|TJ|3|6C;2|TJ|E1|6C;10|TJ|U3|6C;10|TJ|-|6C;5|2|-|6C;6|1|U1|6C;7|6|U2|6C;6|TJ|U1|6C;8|TJ|X1|7C',
'chemie-pse': 'TJ|1|-|8C;1|TJ|-|9C;4|2|U1|8C;4|2|U1|8C;5|2|G1|8C;6|TJ|U2|9C;7|TJ|-|9C;9|8|-|9C',
'chemie-ionvorming': '6|1|U2|6C;3|TJ|U3|9C;3|TJ|U3|6C;4|TJ|U1|6C',
'chemie-samenstelling': '1|TJ|U2|3C;4|TJ|-|2C;5|TJ|U1|-;5|TJ|-|3C;7|3|-|3C;7|3|-|3C;6|1|U3|3C',
'chemie-bindingen': '1|TJ|U2|10C;2|TJ|-|10C;10|TJ|X2|10C;5|2|-|10C;3|TJ|U1|10C;6|TJ|-|10C;9|7|X1|11C;11|TJ|X1|13C;3|TJ|-|-',
'chemie-reactiewetten': '3|TJ|U1|4C;4|TJ|-|4C;U3|4|-|4C;1|TJ|-|4C;7|5|8|4C;6|2|-|4C',
'chemie-energie': '3|TJ|U3|5C;1|TJ|-|5C;2|1|U1|5C',
}
WW = {   # werkwoord van het leerplandoel, voor de leerkracht
 'NW2': {'1F': 'problemen oplossen', '2F': 'interpreteren', '3F': 'voorstellen en verband leggen', '4F': 'beschrijven', '5F': 'bepalen via constructie', '6F': 'verklaren', '7F': 'krachtenbalans opstellen', '8F': 'analyseren',
         '9F': 'energiebalans opstellen', '10F': 'kwantificeren', '11F': 'berekenen', '12F': 'kwantificeren', '13F': 'verklaren', '14F': 'verklaren', '15F': 'kwantificeren', '16F': 'analyseren en kwantificeren', '17F': 'gebruiken om te verklaren', '18F': 'kwantificeren', '19F+': 'verklaren', '3S': 'gebruiken'},
 'NW3': {'1F': 'problemen oplossen', '2F': 'analyseren en kwantificeren', '3F': 'analyseren en kwantificeren', '4F': 'kwantificeren', '5F': 'analyseren en kwantificeren', '6F': 'analyseren en kwantificeren', '7F': 'analyseren en kwantificeren', '8F': 'toelichten', '9F': 'beschrijven', '10F': 'toepassen', '11F': 'beschrijven', '24F': 'illustreren', '1K': 'kwantificeren', '5S': 'analyseren'},
 'ASO': {'1F': 'problemen oplossen', '2F': 'interpreteren', '3F': 'voorstellen en verband leggen', '2S': 'gebruiken', '3S': 'veilig werken',
         '1B': 'aantonen', '2B': 'illustreren', '3B': 'uitleggen', '4B': 'toelichten', '5B': 'illustreren', '6B': 'vergelijken', '7B': 'uitleggen', '8B': 'uitleggen', '9B': 'uitleggen',
         '1C': 'onderzoeken', '2C': 'naam en formule geven', '3C': 'interpreteren', '4C': 'balanceren', '5C': 'interpreteren', '6C': 'gebruiken om te beschrijven', '7C': 'aantonen', '8C': 'beschrijven', '9C': 'gebruiken', '10C': 'opstellen', '11C': 'opstellen', '13C': 'naam en formule geven'},
}
NW3 = 'ladingen coulomb elektrisch-veld potentiaal schakelingen magnetisme lorentzkracht inductie atoommodel kernverval radioactiviteit'.split()
def groep(p):
    if p in NW3: return 'NW3'
    if p.endswith('-3aso') or p.startswith('chemie-') or p in 'waterhuishouding-planten homeostase receptoren oog receptoren-organismen reageren spieren klieren zenuwstelsel coordinatie'.split(): return 'ASO'
    return 'NW2'
# deel van de cursus bij elk lesdoel (zelfde volgorde), voor "Lees eerst deel … opnieuw" en "Test jezelf in deel …"
DEEL = {k: v.split() for k, v in {
'zien-door-licht': '1 2 2 2 2 3 3 3', 'weerkaatsing': '1 2 2 2 3 3 3 4 4 5', 'lichtbreking': '1 1 1 1 2 3 3', 'lenzen': '1 1 1 1',
'zwaartekracht-wrijving-veer': '1.1 1.1 4.1 4.2 4.2 4.2 4.3 4.3 4.4 5.1 5.1 5.1 5.2 6.1 6.1 6.1 6.1 6.1 6.1',
'krachten-beweging': '2.1 2.1 2.2 2.2 2.3 2.4 3.1 3.2 3.2', 'krachtmoment': '7.1 7.1 7.1 7.2 7.2 7.1 7.2 7.3',
'snelheid': '1.2 2.1 2.1 2.1 2.2 2.2 2.2 2.3 2.3 2.3 2.4 2.4 2.4',
'druk-vaste-stoffen': '1 2 2 3 4', 'druk-gassen': '1 2 2 1 2 1 3 3 1', 'druk-vloeistoffen': '1 1 1 1 1 1 1 1 2 2', 'archimedes': '1 1 1 1 1 3 3 3 4',
'energie-systemen': '1 2 3 3 4 4', 'arbeid-vermogen': '1 1 1 1 2 2 2', 'energie-behoud': '1 1 2 3 3 3 3', 'warmte': '1 1 1 2 2 3 4 4 5',
'faseovergangen': '1 1 1 2 1 3 3', 'gaswetten': '1 1 1 2 2 2 2 1', 'lading-stroom': '1.1 1.2 2.1 2.1 2.2 2.2',
'stroomkring': '1 1 2 2 2 2 2 3 3 3 3 3', 'schakelingen-4nw': '1 2 2 2',
'ladingen': '1.2 1.2 1.1 1.1 1.2 1.2 1.2 1.2 1.2 1.2', 'coulomb': '2.1 2.1 2.1 2.1 2.2 2.2', 'elektrisch-veld': '3.1 3.1 3.1 3.1 3.2 3.2 3.2 3.1 3.2 3.2',
'potentiaal': '4.1 4.1 4.1 4.2 4.2 4.2 4.2 4.3 4.3 4.3', 'schakelingen': '1 1 1', 'magnetisme': '1 1 1 2 2 3 3 3 4',
'lorentzkracht': '1 1 1 2 2 2 2 3', 'inductie': '1 1 1 1 2 3 3 4 4', 'atoommodel': '1 1 1 2 2 3 4 5 6 6', 'kernverval': '1 1 1 2 2 2 2 3 4 5 4 5',
'radioactiviteit': '1 1 2 2 2 3 4 4 4 5 2 4 4',
'krachten-3aso': '1 1 1 1 2.1 2.2 2.2 3.3 3.2 3.3 3.3 4.1 4.1 4.2 4.2 4.2 4.3–4.4 4.3–4.4 5 5 5 5',
'snelheid-3aso': '1.2 1.1 2.1 2.1 2.1 2.2 2.2 2.2 2.3 2.3 2.3 2.3 2.3', 'waterhuishouding-planten': '1 1 3 3 4 4 2 5', 'homeostase': '1 1 1 2 2 3 3 3',
'receptoren': '1 1 2 2 2 3', 'oog': '1 3 2 2 3 3 4 4', 'receptoren-organismen': '1 1', 'reageren': '1 1 1', 'spieren': '1 2 2 2 3 3', 'klieren': '2 2 3 4 5',
'zenuwstelsel': '1 2 2 3 4 4 5 5', 'coordinatie': '1 2 2 3 4 4',
'chemie-wetenschap': '1 2 2 3', 'chemie-mengsels': '1 1 2 2 3 3 3', 'chemie-scheidingstechnieken': '1 1 1 2 2 2 4', 'chemie-atomen-elementen': '1 1 1 1 2',
'chemie-atoombouw': '1 1 2 2 2 2 2 3 3 3 4', 'chemie-pse': '1 1 2 2 2 2 3 3', 'chemie-ionvorming': '1 1 2 2', 'chemie-samenstelling': '1 1 2 2 3 3 1',
'chemie-bindingen': '1 2 3 2 1 3 2 2 2', 'chemie-reactiewetten': '1 2 2 3 3 3', 'chemie-energie': '1 2 2'}.items()}
