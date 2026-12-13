# Maakt zo-werkt-de-cursus.html: uitleg voor leerlingen over cursus (papier), online cursus en tools.
# Dezelfde inhoud staat in de Word-jaarcursussen (maak_docx.js, blok 'Zo werkt deze cursus'). Pas beide samen aan.
R = '/home/claude/toolswetenschappen/'
E = lambda s: s
def tabel(kop, rijen):
    return ('<table><tr>' + ''.join(f'<th>{k}</th>' for k in kop) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rijen) + '</table>')
inhoud = f'''<p>Je leert met drie onderdelen. Elk onderdeel heeft een eigen taak. Gebruik ze samen.</p>
{tabel(['Onderdeel', 'Wat vind je er?', 'Wanneer gebruik je het?'], [
 ['<b>De cursus op papier</b>', 'Alle leerstof, uitgewerkte voorbeelden en oefeningen. Dit is je naslagwerk.', 'In de les en thuis: lezen, markeren, oefeningen maken in je schrift.'],
 ['<b>De online cursus</b>', 'Dezelfde leerstof, plus figuren die bewegen, kijkvragen met het antwoord en de oplossingen van de oefeningen.', 'Na de les: je antwoorden verbeteren en figuren uitproberen (eerst voorspellen, dan proberen, dan verklaren).'],
 ['<b>De tools</b>', 'Oefenen met meteen feedback. Je krijgt telkens nieuwe opgaven.', 'Tijdens het jaar en voor de toets: oefenen tot het lukt.']])}
<p class="klein">De oplossingen komen online, nadat je leerkracht ze in de les besproken heeft.</p>
<h2>Zo is elk deel opgebouwd</h2>
{tabel(['Onderdeel', 'Wat doe je ermee?'], [
 ['<b>Het idee</b>', 'Eén of twee zinnen: waar gaat dit deel over? Lees ze eerst.'], ['<b>Kijk en denk</b>', 'Een vraag bij een figuur. Kijk goed en antwoord in een zin. Gebruik het zinsbegin.'],
 ['<b>Ken dit</b>', 'De leerstof die je moet kennen: definities, regels en formules.'], ['<b>Uitgewerkt voorbeeld</b>', 'Een opgave die volledig is opgelost. Bij elke stap staat waarom.'],
 ['<b>Let op</b>', 'Een fout die veel leerlingen maken. Zo maak jij ze niet.'], ['<b>Voorbeeld</b>', 'Een opgave of toepassing, volledig uitgewerkt.'], ['<b>Leefwereld</b>', 'Een situatie uit je eigen leven, als vraag. Denk eerst zelf na. Daaronder staat wat erachter zit. Zo’n vraag kan ook op de toets komen.'],
 ['<b>Test jezelf</b>', 'Twee vragen. Antwoord zonder in de tekst te kijken.'], ['<b>Denkvraag</b>', 'Denk eerst zelf na. De redenering vind je online, na de les.']])}
<h2>Aan het einde van elk hoofdstuk</h2>
{tabel(['Onderdeel', 'Wat doe je ermee?'], [
 ['<b>Oefeningen</b>', 'Maak ze in je schrift. Bij tekenoefeningen werk je op ruitjes, met een schaal.'], ['<b>Van pijlen naar zinnen</b>', 'Schrijf een redenering als een goede zin, met omdat, daardoor of zodat.'],
 ['<b>Uitdagingen</b>', 'Moeilijkere opgaven die leerstof combineren. Een tip staat achter een klapje: probeer eerst zelf.'], ['<b>Begrippen en samenvatting</b>', 'Alle begrippen en de kern van het hoofdstuk, om te herhalen.']])}
<h2>Zo studeer je met deze cursus</h2>
{tabel(['Wanneer?', 'Wat doe je?'], [
 ['<b>Na de les</b>', 'Lees het deel opnieuw. Dek het vak Ken dit af en zeg de leerstof op. Maak Test jezelf zonder te kijken (<i>toets jezelf</i>).'],
 ['<b>Elke week</b>', 'Herhaal ook een ouder hoofdstuk, een beetje per keer (<i>spreiden</i>). Maak oefeningen van verschillende delen door elkaar (<i>oefen door elkaar</i>).'],
 ['<b>Voor de toets</b>', 'Vink de lesdoelen af (<i>vertrek van doelen</i>). Wat nog niet lukt, oefen je in de tool. Kijk naar je fouten: waarom was het fout? (<i>leer uit je fouten</i>)'],
 ['<b>Altijd</b>', 'Leg een redenering uit in je eigen woorden, hardop of op papier (<i>leg de redenering uit</i>). Maak een schema of tekening.']])}
<h2>Beheers ik het echt?</h2>
<p>Test jezelf juist? Dat is een goed begin, maar nog geen bewijs. Je beheerst een lesdoel pas als je alle vijf kan aanvinken:</p>
<ul class="vink"><li>Ik kan het zonder te kijken.</li><li>Ik kan het nog na een week, zonder eerst te herhalen.</li><li>Ik kan het in een oefening die ik nog niet gezien heb.</li><li>Ik kan het uitleggen aan iemand anders, met de juiste vaktaal en het waarom.</li><li>Ik vind de fout in een fout antwoord.</li></ul>
<p class="klein">Twijfel je bij een vakje? Dan weet je wat je nog moet oefenen.</p>'''
html = f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Zo werkt deze cursus</title><link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel="stylesheet">
<style>body{{margin:0;background:#eef2f6;font-family:"Atkinson Hyperlegible",system-ui,sans-serif;color:#1d2a36;line-height:1.5}}main{{max-width:52rem;margin:0 auto;padding:2rem 1.25rem 4rem}}
h1{{margin:.4rem 0 1rem}}h2{{margin:2rem 0 .6rem;color:#2f6fb0}}table{{width:100%;border-collapse:collapse;background:#fff;border-radius:10px;overflow:hidden}}th,td{{text-align:left;vertical-align:top;padding:.55rem .7rem;border-bottom:1px solid #e2e8f0}}
th{{background:#e7ebf0}}.vink{{list-style:none;padding:0}}.vink li::before{{content:'☐  '}}.vink li{{margin:.3rem 0}}.klein{{color:#64748b;font-size:.92rem}}.terug{{color:#64748b;text-decoration:none}}@media print{{.terug{{display:none}}body{{background:#fff}}}}</style></head>
<body><main><a class="terug" href="index.html">‹ Alle tools</a><h1>Zo werkt deze cursus</h1>{inhoud}</main></body></html>'''
open(R + 'zo-werkt-de-cursus.html', 'w', encoding='utf-8').write(html)
print('zo-werkt-de-cursus.html gemaakt')
