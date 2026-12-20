"""STEM: een volledige onderzoekscyclus in 5Wet (III-NatS-d, SMD 01.01.01), december 2026.
1. Halveringstijd met dobbelstenen (Verval van kernen, deel 4): echte proef, goedkoop materiaal.
2. Inductie met de PhET-simulatie "Faraday's Law" (Elektromagnetische inductie, deel 1): kort onderzoek.
Idempotent (merkteken <!--onderzoek-->). Daarna lettertype.py."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]

DOOS = 'border:2px solid #0f766e;border-radius:12px;padding:12px 16px;margin:14px 0;background:#f0fdfa'
KOP = 'font-weight:800;color:#0f766e;margin:0 0 6px'
LIJN = '<p class="papier">' + '.' * 150 + '</p>'


def lijnen(n):
    return LIJN * n


def tabel(kop, rijen, n_leeg):
    th = ''.join(f'<th>{k}</th>' for k in kop)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rijen)
    tr += ''.join('<tr>' + '<td>&nbsp;</td>' * len(kop) + '</tr>' for _ in range(n_leeg))
    return f'<table class="vb grid"><tr>{th}</tr>{tr}</table>'


DOBBEL = f'''<!--onderzoek--><div style="{DOOS}"><p style="{KOP}">🔬 Onderzoek: halveringstijd met dobbelstenen</p>
<p>Een dobbelsteen is een <b>model</b> van een instabiele kern. Gooi je een 6, dan is de kern vervallen: je legt de dobbelsteen weg. Je weet nooit <i>welke</i> kern vervalt, wel <i>hoeveel</i> kernen ongeveer vervallen.</p>
<p><b>1. Onderzoeksvraag.</b> Hoe hangt de halveringstijd af van de kans dat een kern bij één worp vervalt?</p>
<p><b>2. Hypothese.</b> Schrijf je verwachting op, met een reden: "Ik denk dat de halveringstijd … wordt als de kans op verval groter is, omdat …".</p>{lijnen(2)}
<p><b>3. Variabelen.</b> Vul aan.</p><ul><li>Wat verander je? (de onafhankelijke variabele) ……………………………………</li><li>Wat meet je? (de afhankelijke variabele) ……………………………………</li><li>Wat hou je gelijk? (de constanten) ……………………………………</li></ul>
<p><b>4. Werkwijze.</b> Per groep: 60 dobbelstenen en een doos of bak.</p>
<ol><li>Gooi alle 60 dobbelstenen in de doos. Haal elke 6 eruit: die kernen zijn vervallen. Tel hoeveel dobbelstenen er overblijven.</li><li>Gooi opnieuw met de dobbelstenen die overblijven. Tel weer. Ga door tot er minder dan 5 over zijn.</li><li>Doe alles opnieuw met een andere regel: een 5 <b>of</b> een 6 is verval (kans 2 op 6). Daarna: elk even getal is verval (kans 3 op 6).</li></ol>
<p><b>Veilig en zuinig werken.</b> Gooi in de doos, zodat er geen dobbelstenen wegrollen. Tel ze na de proef: alles gaat terug in de doos.</p>
<p><b>5. Metingen.</b> Aantal dobbelstenen dat overblijft na elke worp.</p>
{tabel(["Worp", "Kans 1 op 6 (een 6)", "Kans 2 op 6 (5 of 6)", "Kans 3 op 6 (even)"], [["0", "60", "60", "60"]], 10)}
<p><b>6. Verwerken.</b> Teken de drie reeksen in één grafiek: het aantal kernen N in functie van het aantal worpen. Lees voor elke reeks de halveringstijd af: na hoeveel worpen is de helft over? Duurt de tweede halvering (van 30 naar 15) even lang als de eerste?</p>{lijnen(3)}
<p><b>7. Besluit.</b> Beantwoord de onderzoeksvraag in één of twee zinnen. Klopt je hypothese?</p>{lijnen(2)}
<p><b>8. Reflectie.</b> Waarin lijkt dit model op echte kernen? Waarin niet? Hoe maak je je resultaat betrouwbaarder?</p>{lijnen(3)}
</div><div class="edi"><div class="kop">Bij het onderzoek (alleen voor de leerkracht)</div><p><b>STEM:</b> volledige onderzoekscyclus (SMD 01.01.01: onderzoeksvraag, hypothese, variabelen, meten, verwerken, besluit, reflectie) en het STEM-concept <i>modellen</i>. Duur: ± 1 lesuur. Geen 60 dobbelstenen per groep? Laat 3 groepen met 20 dobbelstenen werken en tel samen, of gebruik muntstukken (kop = verval, kans 1 op 2).</p><p><b>Verwacht:</b> N = 60 · (1 − p)<sup>n</sup>. Halveringstijd ≈ 3,8 worpen (kans 1/6), ≈ 1,7 worpen (2/6), 1 worp (3/6): hoe groter de kans op verval, hoe korter de halveringstijd. Elke halvering duurt ongeveer even lang. Met 60 dobbelstenen speelt het toeval mee: voeg de resultaten van de klas samen.</p><p><b>Reflectie:</b> zoals bij echte kernen weet je niet welke kern vervalt, en vervalt er per stap een vast deel. Anders: echte kernen vervallen niet in "worpen" maar op elk moment, en een stof bevat zo veel kernen dat de kromme glad is. <b>Typische fout:</b> de halveringstijd is de tijd tot alles weg is.</p></div><!--/onderzoek-->'''

PHET = 'https://phet.colorado.edu/sims/html/faradays-law/latest/faradays-law_all.html?locale=nl'
INDUCTIE = f'''<!--onderzoek--><div style="{DOOS}"><p style="{KOP}">🔬 Onderzoek met een simulatie: waarvan hangt de inductiespanning af?</p>
<p>Je gebruikt de gratis simulatie <b>Faraday's Law</b> van PhET (op de computer of de tablet). <span class="online">Online: <a href="{PHET}" target="_blank" rel="noopener">open de simulatie</a>.</span></p>
<p><b>1. Onderzoeksvraag.</b> Waarvan hangt de grootte van de inductiespanning in een spoel af?</p>
<p><b>2. Hypothese.</b> "Ik denk dat de spanning groter wordt als …, omdat …".</p>{lijnen(2)}
<p><b>3. Werkwijze.</b> Verander telkens maar één ding.</p>
<ol><li>Beweeg de magneet <b>traag</b> door de spoel, daarna <b>snel</b>. Kijk naar de uitslag van de voltmeter.</li><li>Kies twee spoelen. Beweeg de magneet even snel door de spoel met <b>meer windingen</b> en door die met <b>minder windingen</b>.</li><li>Laat de magneet <b>stil</b> in de spoel liggen.</li><li>Trek de magneet terug uit de spoel, of draai de magneet om (N en Z wisselen). Naar welke kant slaat de voltmeter uit?</li></ol>
<p><b>4. Metingen.</b></p>
{tabel(["Wat doe je?", "Uitslag: groot, klein of nul?", "Naar links of naar rechts?"], [["traag door de spoel", "", ""], ["snel door de spoel", "", ""], ["meer windingen", "", ""], ["magneet ligt stil", "", ""], ["magneet terugtrekken", "", ""]], 0)}
<p><b>5. Besluit.</b> Beantwoord de onderzoeksvraag. Gebruik de woorden <b>verandering</b>, <b>magnetisch veld</b> (of flux) en <b>windingen</b>. Klopt je hypothese?</p>{lijnen(3)}
<p><b>6. Reflectie.</b> Wat kan een simulatie niet tonen dat een echte proef wel toont? Kan je met deze simulatie een verband in getallen bepalen?</p>{lijnen(2)}
</div><div class="edi"><div class="kop">Bij het onderzoek (alleen voor de leerkracht)</div><p><b>STEM:</b> onderzoekscyclus met een simulatie (SMD 01.01.01), kwalitatief, ± 20 minuten. Ook voor 5LaWi: inductie zonder rekenen.</p><p><b>Verwacht:</b> sneller bewegen en meer windingen geven een grotere uitslag; een magneet die stilligt geeft geen spanning; terugtrekken of de magneet omdraaien geeft een uitslag naar de andere kant (Lenz). Besluit: er ontstaat een spanning als het magnetisch veld (de flux) in de spoel verandert; hoe sneller de verandering en hoe meer windingen, hoe groter de spanning.</p><p><b>Reflectie:</b> de simulatie heeft geen meetfouten en toont geen getallen: je ziet alleen of de spanning groter of kleiner is. Een echte proef met een spoel, een magneet en een galvanometer kan meten. Werkt de simulatie niet in het Nederlands, dan staat ze in het Engels; de knoppen zijn eenvoudig.</p></div><!--/onderzoek-->'''


def voeg_in(pag, deel, blok):
    p = R / f'{pag}.html'; s = p.read_text(encoding='utf-8')
    if '<!--onderzoek-->' in s:
        return print(pag, 'staat er al')
    i = s.index(f'id="{deel}"'); j = s.index('</section>', i)
    k = min(x for x in (s.find('<div class="kijk"', i, j), s.find('<!--leefwereld-->', i, j), s.find('<div class="denk testjezelf"', i, j), j) if x > 0)
    p.write_text(s[:k] + blok + s[k:], encoding='utf-8'); print(pag, 'ok')


if __name__ == '__main__':
    voeg_in('cursus-kernverval', 'deel4', DOBBEL)
    voeg_in('cursus-inductie', 'deel1', INDUCTIE)
