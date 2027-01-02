# Bronbestanden van Leerplek wetenschappen

Deze map bevat de scripts waarmee de cursussen, de remediëring en de Word-versies gemaakt worden. De website zelf (de HTML-bestanden één map hoger) werkt zonder deze map. De map begint met `_`, daardoor toont GitHub Pages ze niet op de site.

## Wat zit waar

| Map | Wat het maakt |
| --- | --- |
| `cursus/` | De cursushoofdstukken (`cursus-*.html`). Eén script per vak of thema, bv. `chemie_cursus.py`, `bio2_cursus.py`, `vierde_cursus.py`. `bouw.py` en `sjabloon.html` zijn de gemeenschappelijke bouwstenen. `chemfig/` en `biofig/` bevatten figuren die uit de tools gehaald zijn. |
| `remediering/` | `remediering.html`. `vragen.py` bevat de DOK-vragen, `vaktaal.json` de woordenlijsten, `bouw_rem.py` bouwt de pagina. |
| `word/` | De Word-versies van de cursussen. `extract.js` leest de cursuspagina's, `maak_docx.js` maakt het .docx-bestand, `toc_bijwerken.py` vult de inhoudstafel in. `bouw_word.sh` maakt alle vijf de cursussen opnieuw. |
| `blad3d/` | Het 3D-blad in `biologie-prikkels.html`. |
| `ppt/`, `wv/` | De PowerPoints en de werkvormenbundel. |
| `bio/`, `w5/`, `work/`, `bord/`, `ev/` | Oudere bouwscripts en figuren van tools. |

## Opnieuw bouwen

De scripts verwachten deze mappen naast elkaar in `/home/claude/`:

```
/home/claude/toolswetenschappen   (deze repo)
/home/claude/cursus               (kopie van _bron/cursus)
/home/claude/remediering          (kopie van _bron/remediering)
/home/claude/word                 (kopie van _bron/word)
```

Nodig: Python 3, Node.js met de pakketten `docx` en `playwright`.

1. Een hoofdstuk aanpassen: wijzig het script in `cursus/` en voer het uit, bv. `python3 chemie_cursus.py`. Het schrijft de HTML rechtstreeks in de repo.
2. Remediëring bijwerken (haalt titels en doelen uit de cursus): `cd remediering && python3 bouw_rem.py`.
3. Word-versies: `bash word/bouw_word.sh`.
4. Publiceren: `git add -A && git commit && git push` in de repo.

Een nieuwe sessie met Claude kan dit opnieuw opzetten: vraag om de repo te klonen en de mappen uit `_bron` naar `/home/claude/` te kopiëren.

## 3de jaar, andere richtingen (leerplan II-Nat'-d)

- `aso/bouw_3aso.py` maakt de fysicatools `*-3aso.html` uit de 3NW-tools. Pas altijd de 3NW-tool aan en draai daarna dit script opnieuw.
- `chemie3/` bevat de lessites ionvorming, samenstelling en reactie: `python3 _bron/chemie3/ionvorming.py` (en `samenstelling.py`, `reactie.py`). Ze gebruiken de stijl van chemie-pse.html (`kop.html`, `helpers.js`).
- `bio3/` bevat de lessites klieren en zenuwstelsel: `python3 _bron/bio3/klieren.py` en `zenuwstelsel.py`. De afbeeldingen in `bio3/img` komen van Wikimedia Commons, met de Engelse namen weggehaald. De bronnen en licenties staan onderaan elke lessite. `organisch.js` tekent de eigen figuren.

## Afvinkbare lesdoelen (`_bron/vinkjes.py`)
Elke lijst `.doel ul > li` (lessites) of `ul.doelen > li` (cursussen, 3ASO-fysica) krijgt een vierkantje met een klikbaar vinkje. De vinkjes worden per pagina in de browser bewaard. De bouwscripts (`chemie3/bouw.py`, `cursus/bouw.py`, `aso/bouw_3aso.py`) voegen dit zelf toe. Pagina's die je met de hand aanpast: draai `python3 _bron/vinkjes.py`.

## Cursus Krachten 3ASO (`_bron/cursus/aso_krachten.py`)
Bouwen: `cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/aso_krachten.py` → `cursus-krachten-3aso.html`.
Hergebruikt effect, vector, traagheid en beweging uit `derde_krachten.py` (3NW; die leest `oud_krachten.py`). Links wijzen naar de 3ASO-tools.
Leerlingen krijgen een ingevulde naslag; wisbordvragen per deel (`aso_wisbord.py`, `aso_veer.py`) staan in `.edi`-blokken die enkel met `?leerkracht` zichtbaar zijn. Word: `EDI=1 node extract.js …` neemt ze mee (leerkrachtversie), zonder EDI niet.

## Lesdoelen NW-tools (afvinkbaar)
- `_bron/lesdoelen/overzicht.py` leest de leerstofoverzichten (.docx) naar `nw_overzichten.json`.
- `_bron/lesdoelen/nw_lesdoelen.py` zet per tool een dicht paneel (`<!--ldnw-->…<!--/ldnw-->`) met de lesdoelen; de koppeling tool → paragrafen staat in `KAART`.
- `aso/bouw_3aso.py` haalt dit blok weg, zodat de 3ASO-versies alleen hun eigen lesdoelen tonen. Volgorde: eerst `nw_lesdoelen.py`, dan `bouw_3aso.py`.

## Cursus biologie 3de jaar (thema 1–3) in het nieuwe formaat
- `cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/bio3_nieuw.py`
- Bestaande inhoud en figuren uit `bio_cursus.py` en `bio2_cursus.py`; nieuwe inhoud (idee, uitgewerkt voorbeeld, Let op, Test jezelf, wisbordvragen, uitdagingen, begrippen) in `bio3_inhoud.py`.
- Word: `Cursus_Biologie_3.docx` (leerling, zonder bijlage) en `Cursus_Biologie_3_leerkracht.docx` (EDI=1), zie `_bron/word/bouw_word.sh`.

## Cursus chemie 3de jaar (thema 1–2) in het nieuwe formaat
- `cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/chemie3_nieuw.py`
- Gedeelde bouwstenen voor bio en chemie: `_bron/cursus/nieuw_formaat.py`. Nieuwe inhoud: `chemie3_inhoud.py`.
- Word: `Cursus_Chemie_3.docx` (leerling, zonder bijlage) en `Cursus_Chemie_3_leerkracht.docx`.

## Cursus snelheid 3ASO (thema 2, hoofdstuk 1–2)
- `cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/snelheid_3aso.py` → `cursus-snelheid-3aso.html`
- Volledig nieuw geschreven (figuren, inhoud en oefeningen in één bestand); gebruikt `nieuw_formaat.py`.
- Word: `Cursus_Snelheid_3ASO.docx` en `Cursus_Snelheid_3ASO_leerkracht.docx`.

## Cursussen 3NW (optica + krachten) in het nieuwe formaat
- `cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/nw3_nieuw.py`
- Leest `optica_cursus.py` (de oude maak()-aanroepen worden opgevangen) en `derde_krachten.py` (tot `delen = [`); nieuwe inhoud in `nw3_inhoud.py`.
- Stappenplannen (`<h3>Stappenplan: …</h3><ol>`) worden automatisch kaders "Denkstappen · …"; nieuwe denkstappen en geheugensteunen via `stappen=` en `steun=` in `D(...)`.
- Word: `Cursus_Fysica_3NW.docx` (zonder bijlage) en `Cursus_Fysica_3NW_leerkracht.docx`.

## Cursus 3NW deel 2: zwaartekracht, wrijving en veerkracht (thema 2, hoofdstuk 1, 3, 5, 6)
- `cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/nw3_krachten2.py` → `cursus-zwaartekracht-wrijving-veer.html`
- Hergebruikt figuren en oefeningen uit de 3ASO-cursus (aso_krachten.py tot aso_extra), links naar de NW-tools; wrijving is nieuw.
- Word: `Cursus_Fysica_3NW_deel2.docx` en `..._leerkracht.docx`.

## Afspraken in vragen en tekeningen (automatisch)
- `_bron/cursus/namen.py`: in vragen (opgaven, denkvragen, Test jezelf, wisbordvragen) staan volledige namen, geen symbolen ("Bereken de veerconstante", niet "Bereken k"). bouw.py past dit toe bij het bouwen. Per soort pagina een eigen woordenlijst (bv. g = grenshoek in optica, zwaarteveldsterkte bij krachten).
- Vectorpijlen hebben een dunne lijn (pijl() in derde_krachten.py en vierde_cursus.py: lijndikte b × 0,5; ac_help/ladingen: 1,8).
- Krachten in tekenoefeningen zijn minstens 3 hokjes lang (kies de schaal zo).

## Oefening "Van pijlen naar zinnen"
- `_bron/cursus/zinnen_inhoud.py`: per cursuspagina twee redeneringen met pijlen + modelantwoord, en het kader met verbindingswoorden (VERBIND).
- nieuw_formaat.pagina() voegt de oefening toe vóór de uitdagingen (kader alleen op de eerste pagina van een reeks; anders een korte geheugensteun). aso_krachten.py en snelheid_3aso.py doen het zelf.

## 4NW en 5Wet in het nieuwe formaat
- `nw4_nieuw.py` + `nw4_inhoud.py`: druk (H1-H4) en energie/vermogen. Vangt de oude inhoud op uit `druk_vast.py` (vroeger in bouw.py) en `vierde_cursus.py`.
- `nw5_nieuw.py` + `nw5_inhoud.py`: ladingen, coulomb, elektrisch veld, potentiaal (sjabloon_ac, met nummering) en gemengde schakelingen.
- Tekenoefeningen op ruitjes (2 per hoofdstuk) staan in de builders. `pagina(..., nrs=[...])` zet eigen deelnummers (bv. 1.1).
- bouw.py is nu een pure bibliotheek: importeren bouwt geen pagina meer.

## Formules en vectortekens (nabewerking in bouw.py)
- `breuken.py`: symbolische formules met / krijgen een horizontale breukstreep (span.fr); formules naast elkaar een brede tussenruimte. Rekenwerk met getallen blijft gewoon.
- `formules.py`: "·" is alleen een scheiding tussen formules bij &nbsp;, een breuk erna of een getal ervoor (niet in een rekenketen).
- `vectoren.py`: vectorteken boven F…/E…-labels in figuren (niet in grafieken en optica); pijlen met marker dunner.
- Word: extract.js geeft breuken door als {frac}; maak_docx.js maakt er OMML-breuken van (recht, via toc_bijwerken.py). Brede spaties blijven bewaard.

## Advance organizers (overzicht van het jaar)
- `_bron/organizer/organizer_inhoud.py`: per vak en jaar de thema's (grote vraag, idee, je kent al) en hoofdstukken (examen dec/jun, link naar de cursus). Bron: leerstofoverzichten.
- `_bron/organizer/bouw_organizer.py` maakt `overzicht-<vak>-<klas>.html` (iconen uit index.html). Tegels op de startpagina; elke cursuspagina linkt bovenaan naar haar overzicht (bouw.py, overzicht_link).
- Een nieuwe cursuspagina? Zet de link bij het hoofdstuk in organizer_inhoud.py en bouw opnieuw.

- Word-versie van de overzichten: `_bron/word/maak_org.js` (leest org.json + iconen-PNG uit /home/claude/word/org).

## Elektrisch veld (H3) en Potentiaal (H4), 5Wet
- `elektrisch-veld.html` is de bron voor beide tools. Elke tab-knop heeft `data-hfd` ("3", "4" of "3 4"); de pagina toont alleen de tabs van haar hoofdstuk (`<body data-hfd>`).
- `potentiaal.html` maak je met `python3 _bron/ev/potentiaal.py`, daarna `python3 _bron/lesdoelen/nw_lesdoelen.py` (lesdoelen 3.x en 4.x).
- Een tab rechtstreeks openen: `potentiaal.html#energie`, `#homogeen`, `#analogie`.
- Knop "Bordweergave": volledig scherm zonder titel en lesdoelen. In het tabblad Homogeen veld staan het veld en de grafieken van E, V en E_p onder elkaar, met dezelfde x-as, en alles past op één scherm.

Balk "Cursus" of "Tool" bovenaan elke pagina: `python3 _bron/kijk/soort.py` (na `terug.py`; idempotent; meldt foute links en tools die ontbreken).

## Leerstofoverzichten (`leerstofoverzichten.html`)
- Bronnen: `_bron/leerstofoverzichten/*.md` (één bestand per klas en examen, tekst uit de Word-overzichten). `bouw.py` maakt er één pagina van met knoppen per klas en examen; `sjabloon.html` is de opmaak.
- Bouwen: `python3 _bron/leerstofoverzichten/bouw.py`.
- Nieuw overzicht: `pandoc bestand.docx -t gfm -o _bron/leerstofoverzichten/<id>.md`, voeg een regel toe in `OVERZICHTEN` in `bouw.py` en bouw opnieuw.
- Rechtstreeks openen: `leerstofoverzichten.html#4nw-dec` (de laatste keuze wordt onthouden).

## Werkblad potentiaal (`werkblad-potentiaal.html`)
- `python3 _bron/werkblad/potentiaal_werkblad.py`. Vier situaties (redeneren over arbeid, energie, potentiaal) + drie rekenopgaven. Past op 3 blz. A4.
- Oplossingen: `werkblad-potentiaal.html?leerkracht`, of voor iedereen met `OPLOSSINGEN_VRIJ = true` (VRIJGAVE in de pagina).
- In de tool Potentiaal staat dezelfde oefening als tab "Oefenen" (willekeurige situaties met controle), bron in `elektrisch-veld.html` (OEFENEN).

## Voorkennis, "Weet je nog?" en "Voorspel eerst" (fysicatools)

`herhaal.py` zet in 22 fysicatools en in de chemie- en biologietools van het 3de jaar een vak Voorkennis, drie herhaalvragen over vorige lessen en, bij vijf simulaties, een voorspelvraag. De inhoud staat per tool in `DATA` bovenaan het script. Draai het als laatste, na `aso/bouw_3aso.py` en `ev/potentiaal.py`:

```
python3 _bron/aso/bouw_3aso.py && python3 _bron/ev/potentiaal.py && python3 _bron/lesdoelen/nw_lesdoelen.py && python3 _bron/herhaal.py
```

### Cursus juni (3de jaar chemie en biologie)
- Chemie T2 H4, thema 3 en 4: `_bron/cursus/chemie3_t34.py` (wordt aan het einde van `chemie3_nieuw.py` uitgevoerd; figuren in `chemfig/t34.json`).
- Biologie thema 4: `cd /home/claude/cursus && python3 /home/claude/toolswetenschappen/_bron/cursus/bio3_zenuw.py` (los van `bio3_nieuw.py`; figuren uit de tool in `biofig/zenuw.json`).
- Fysica 4NW thema 2 H3, thema 3 en 4: `_bron/cursus/nw4_t34.py` (aan het einde van `nw4_nieuw.py`; zet symbolische breuken om naar een horizontale breukstreep).
- Fysica 3NW: krachtmoment `_bron/cursus/nw3_moment.py` (aan het einde van `nw3_krachten2.py`); snelheid `_bron/cursus/nw3_snelheid.py` (los; vertrekt van `snelheid_3aso.py`).
- Fysica 5Wet thema 3 en 4: `_bron/cursus/nw5_t34.py` (aan het einde van `nw5_nieuw.py`).

### Dynamische figuren ("Probeer het")
Na elke cursusbouw: `python3 _bron/dyn/dynamisch.py`. Het script voegt interactieve figuren toe (code in `_bron/dyn/dyn.js`, plaatsen in `PLAN`).
De vaste figuur blijft staan; de interactieve figuur verdwijnt bij het afdrukken en wordt niet opgebouwd bij de Word-export (navigator.webdriver).

## Kijkvragen (taalgericht vakonderwijs)
`_bron/kijk/kijkvragen.py` zet onder één figuur per deel een kijkvraag met een zinsbegin (taalsteun) en een antwoord om open te klappen.
Inhoud: `_bron/kijk/kijkvragen_inhoud.py`. Draai dit als laatste, na de cursusbouw, `herhaal.py` en `_bron/dyn/dynamisch.py`.
De Word-export neemt de vraag en het zinsbegin mee, het antwoord niet (`kijk-antw` wordt overgeslagen in extract.js).

## Jaarcursussen in Word (één bestand per vak en jaar)
1. `python3 -I _bron/word/beelden.py` maakt de iconen: het thema-icoon van de startpagina en per hoofdstuk een eigen icoon (`_bron/word/hfd_iconen.py`: elk icoon komt maar één keer voor per cursus).
2. `python3 _bron/word/bouw_jaar.py [id ...]` bouwt per vak `Cursus_<Vak>_<jaar>_volledig_jaar(.docx|_leerkracht.docx)` in /home/claude/word.
De indeling (thema's, hoofdstukken, welke delen van een cursuspagina bij welk hoofdstuk horen) komt uit `_bron/organizer/organizer_inhoud.py`.
De opmaak staat in `maak_docx.js` (jaarmodus via `META.jaar`): titelpagina, inhoud, voorblad per thema, elk hoofdstuk een eigen sectie, en titels, inleidende zinnen, figuren en korte lijsten blijven bij wat volgt.

## Boekje "Rekenen en redeneren in de fysica" (3de tot 5de jaar)
Bron: `_bron/cursus/rekenboek.py` (wordt uitgevoerd aan het einde van `nw4_nieuw.py`) → `cursus-rekenen-redeneren.html`.
Na de bouw: zet in die pagina alle delen, denkvragen, oefeningen en de samenvatting open (de oplossingen blijven dicht).
Verwijzingen 🧮 in de cursus: `_bron/kijk/rekenverwijzingen.py` (draai na de cursusbouw, samen met `kijkvragen.py`).
Planningsvoorstel (klas of thuis) per hoofdstuk, alleen in de leerkrachtversie: `_bron/kijk/planning.py` (draai als laatste, na `rekenverwijzingen.py`; ook na elke herbouw van een cursuspagina).
Eenheden en afronden in vraagstukken: hulpscripts staan buiten de repo; de regel is: elk getal met eenheid, laatste stap "Afronden" (beduidende cijfers). `formules.py` splitst niet meer bij invullen (… = getal) en niet bij eenheden met een punt zonder spaties (J·s).
Herhaling: `_bron/kijk/herhaling.py` zet "Weet je nog?" (3 vragen over vorige hoofdstukken) onder de voorkennis en een "Gemengde reeks" per thema (oplossingen vrijgeven met opl_gem); inhoud in `_bron/kijk/herhaling_inhoud.py`. `_bron/kijk/aanvul_bio.py` vult de pagina Receptoren bij organismen aan (die bouw mist assets). `_bron/kijk/hoeken.py` schrijft de hoeken in de optica als hoofdletter met hoedje (Î, R̂, Ĝ). Volgorde: herhaling.py vóór planning.py (zo komen de G-oefeningen mee in het planningsvoorstel), dan aanvul_bio.py en hoeken.py, na de remediëring `_bron/kijk/zelfde_tab.py` (interne links in hetzelfde tabblad) en `_bron/kijk/terug.py` (link "← Leerplek wetenschappen" bovenaan elke pagina), dan `_bron/kijk/doelen_kort.py` (lesdoelen bovenaan de tools: één knop per paragraaf), dan `_bron/kijk/begrippen_lijn.py` (kopregel en schrijflijnen onder de begrippenlijst, alleen op papier), `_bron/kijk/schaal_cm.py, pijlen_langer.py (krachtpijlen 1,5–7 cm, ronde schaal per oefening)` (krachten op schaal in cm met schaallijn, eenmalig), `_bron/kijk/gemengd_extra.py` (gemengde reeksen die ontbraken), `_bron/w5/veld_extra.py`, `_bron/w5/weiss.py`, `_bron/w5/motor.py`, `_bron/w5/inductie_extra.py`, `_bron/w5/binding_extra.py` (5Wet), `_bron/bio/oog_vooraanzicht.py` en `_bron/bio/oog_nabeeld.py` (hoofdstuk Oog), `_bron/bio/blad2d_inbouw.py` (eigen bladdoorsnede met nerf en de samenvattende tekening van het vatenstelsel; tekeningen uit gen_blad2d.py en gen_vatenstelsel.py), lettertype.py altijd laatst. Remediëring per lesdoel: de koppeling oefening/vraag → lesdoel staat in `_bron/remediering/perdoel.py`.
Vakken "Zelfstandig met de tool" en "Met de tool, begeleid" na de toolknoppen: `_bron/kijk/zelfstandig.py` (draai na `planning.py`, vóór `lettertype.py`; de plekken en opdrachten staan in het script). Zelfstandig = de tool geeft zelf feedback; begeleid = de leerkracht start kort, daarna voorspellen en controleren.
Lettertype op alle pagina's: `_bron/lettertype.py` zet Inter om naar Atkinson Hyperlegible (reserve: Verdana) en geeft iets meer woord- en regelafstand. Draai als allerlaatste stap, na `planning.py`. Word gebruikt Arial 11 pt, regelafstand 1,3 (`_bron/word/maak_docx.js`).
Word: twee `mk`-regels onderaan `bouw_word.sh`.

## Bijlage "Oefenen voor het toelatingsexamen" (fysica)
Bron: `_bron/cursus/toelating.py` (aan het einde van `nw4_nieuw.py`) → `cursus-toelatingsexamen.html`. Eigen vragen; de volgorde van de opties wordt vast gemengd.
Na de bouw: alles openzetten en de lege kop "Uitdagingen" verwijderen (zoals bij het rekenboekje). Word: twee `mk`-regels onderaan `bouw_word.sh` (leerling zonder antwoorden, leerkracht met).

## PDF uit Word
Maak de PDF met LibreOffice (soffice --headless --convert-to pdf). LibreOffice Math moet geïnstalleerd zijn (`apt-get install libreoffice-math`), anders vallen de breuken (OMath) weg in de PDF.
Conceptcartoon bij de start en "Terug naar de cartoon" op het einde van elk hoofdstuk: `_bron/kijk/cartoon.py` (inhoud: `_bron/kijk/cartoon_inhoud.py`, één item per hoofdstuk zoals in `_bron/organizer`: pagina + eerste deel `van`; secties `cartoon_dN` en `cartoonterug_dN`, die `bouw_jaar.py`/`maak_docx.js` bij het juiste hoofdstuk zetten). Draai na de cursusbouw en de andere kijk-scripts, vóór `lettertype.py`. Idempotent. Online-only blokken krijgen de klasse `online` (`extract.js` slaat ze over in Word).

Transferreeksen en sorteeropdrachten (LPD 1F): `_bron/kijk/transfer.py` vervangt gekozen oefeningen (zelfde nummer) door een transferoefening. Idempotent (markers `<!--transfer:N-->`). Draai na de cursusbouw, vóór `lettertype.py`.

Voorkennis en lesdoelen per hoofdstuk op pagina's met meerdere hoofdstukken: `_bron/kijk/splits_hoofdstukken.py` (secties `voorkennis_dN`, `lesdoelen_dN`; draai vóór of na `cartoon.py`, de volgorde blijft juist). Tekenvlakken op schaal bijsnijden: `python3 _bron/kijk/bijsnijden.py <pagina's>` (meet met `bijsnijden_meet.js`; draai na `transfer.py`, want `transfer.py` zet zijn tekenoefeningen terug op volle grootte; tekst valt nooit weg, de rest blijft binnen het bestaande vlak). `transfer.py` voegt zelf de schakelaars `opl_N` toe voor elke transferoefening.

Grafieken lezen in stappen (3NW Snelheid, oefening 7 en 13): `_bron/kijk/grafieken_reeks.py` (één stuk → twee stukken → vier stukken; voegt ook de schakelaars opl_10–13 toe). Idempotent.

Extra tekenoefeningen samenstellen en ontbinden (3NW, E1 en E2 na oefening 15): `_bron/kijk/extra_krachten.py` (draai vóór `bijsnijden.py`).

Rustige bladspiegel: `RUSTIG=1 python3 _bron/word/bouw_jaar.py <id>` (zie CLAUDE.md §11).

Stappenplan beeldconstructie bij een bolle lens (cursus-lenzen deel 2 en optica.html scène 4.1–4.2): `_bron/kijk/stappenplan_lens.py` (idempotent, marker `<!--stappenplan-lens-->`). De tool heeft een schakelaar "Voorwerp rechts van de lens".

Optica 3NW vanaf 2027-2028 (kleur, dode hoek, uitbreidingen, vergrotingsfactor meten): `_bron/kijk/optica_2027.py`. Idempotent. Draai na kijkvragen.py, rekenverwijzingen.py, meerkeuze_rest.py en herhaling.py (hun inhoud is mee aangepast).

Rustig profiel online (alle cursuspagina's): `_bron/kijk/rustig_online.py` (idempotent, `<style id="rustig-online">`). Draai na elke cursusbouw.

Breuken en afronden in de oplossingen: `_bron/kijk/breuken_tekst.py` zet een schuine breukstreep in de tekst ("m = F_z / g", "12 V / 6 Ω") om naar een echte breuk (`span.fr`); twijfelgevallen (woorden, "2 / 8 / 1", logaritmes, eenheden als N/kg, exponenten) blijven staan. Daarna `_bron/kijk/afronden.py`: oefeningen met rekenstappen (Formule, Oplossing …) zonder stap "Afronden" krijgen die met de afgeronde uitkomst; oefeningen met delen a, b … niet (te onzeker). Beide idempotent; draai ze na de cursusbouw en de andere kijk-scripts, vóór `lettertype.py`. Nakijken van alle cursussen (spelling en richtlijnen): zie de nakijklijst; vervangingen in pagina én bron tegelijk.

Leefwereld per hoofdstuk: `_bron/kijk/leefwereld.py` (inhoud `leefwereld_inhoud.py`; idempotent, markers `<!--leefwereld-->`). Draai vóór `breuken_tekst.py` en `afronden.py`, dan `lettertype.py`. Het staat ook in de tabel "Zo is elk deel opgebouwd" (`maak_docx.js`, `_bron/organizer/zo_werkt.py`).

Oplossingenweergave: `_bron/kijk/oplossingen_weergave.py` (idempotent, `<script id="oplweergave">`): `cursus-….html?oplossingen` toont alleen de oefeningensecties. Draai na de cursusbouw, vóór `lettertype.py`.

Zonder hulp: `_bron/kijk/zonder_hulp.py` (inhoud `zonder_hulp_inhoud.py`, idempotent): per paragraaf van de lesdoelen één opdracht op papier met model en zelfbeoordeling; lesdoelen pas afvinkbaar na "Juist". Draai na de bouw van de tools, vóór `doelen_kort.py` (die neemt de opdracht mee in de groep) en `lettertype.py`.

Helder: `_bron/kijk/helder.py` (idempotent): Test jezelf met een eigen label, de regel "Wat moet je kennen?" onder de lesdoelen en onderaan "Wat moet je kennen en kunnen?" (vervangt de samenvatting; de kern blijft tussen <!--kern--> en <!--/kern-->). Draai na leefwereld.py en vóór lettertype.py. Word: extract.js zet `test` bij Test jezelf, maak_docx.js geeft het label "✓ Test jezelf".
Video's van buiten (alleen online, een link, geen kopie): `_bron/kijk/video.py` (lijst in het script; idempotent, `<!--video-->`). Draai vóór `lettertype.py`.
Stappenplan evenwijdige lijn met de geodriehoek (3NW samenstellen en ontbinden): `_bron/kijk/geodriehoek.py` (idempotent, `<!--geo:...-->`). Draai vóór `lettertype.py`.
Lesdoelen van de fysica-, biologie- en chemietools komen uit de cursus (één bron; ook paginaverwijzingen naar het handboek worden geschrapt): `_bron/kijk/doelen_uit_cursus.py` (idempotent; `--droog` = alleen rapport). Koppeling tool → cursuspagina in `TOOLPAG`, correcties in `OVERRIDE`. Draai na elke wijziging van cursuslesdoelen, vóór `lettertype.py`.

Leerplan 3ASO (december 2026): `_bron/kijk/leerplan_3aso.py` zet de toetsbare lesdoelen (één werkwoord per doel, volgens het handelingswerkwoord van het leerplandoel), splitst de oefeningen in Basis en "Extra oefenen" (nummers 1… en E1…; de oorspronkelijke nummers staan in `data-orig`, de schakelaars `opl_…` blijven gelijk) en voert de inhoudelijke wijzigingen door (adsorberen en actieve kool weg, ook in de tool en de missie drinkwater; elektron-stipmodel, Lewisstructuur, roosters, ozon, toestel van Hofmann; uitbreidingen in biologie). Inhoud in `leerplan_3aso_inhoud.py` (lesdoelen, basisoefeningen) en `leerplan_3aso_wijzig.py` (wijzigingen, nieuwe oefeningen N…). Idempotent. Na een nieuwe bouw van de 3ASO-cursussen vanuit `_bron/cursus/`: eerst dit script, dan oefenplan.py, planning.py, helder.py, doelen_uit_cursus.py, de remediëring en lettertype.py. `oefenplan.py` neemt de extra oefeningen niet op (behalve meerkeuze). `_bron/remediering/herkoppel_3aso.py` koppelde de remediëring eenmalig aan de nieuwe lesdoelen en nummers. Hetzelfde script werkt voor fysica 3NW, 4NW en 5Wet met `python3 _bron/kijk/leerplan_3aso.py leerplan_fysica_inhoud` (lesdoelen, nieuw deel elektrisch vermogen in De enkelvoudige stroomkring, uitbreidingslabels bij Het atoommodel en Zien door licht; geen splitsing basis/extra). De remediëring: `herkoppel_3aso.py <commit> fysica`; de lesdoelindices in `splits.py` voor krachten en zw-wrijving-veer zijn mee aangepast.

5LaWi (december 2026): `_bron/kijk/lawi.py` (idempotent, na helder.py) duidt in de 5Wet-cursus aan wat niet voor 5LaWi is: lesdoelen krijgen `data-enkel5wet` (online een label via CSS, in Word "(alleen 5Wet)" via extract.js; de lesdoeltekst blijft ongewijzigd voor remediëring en tools), delen een label in de titel. In "Wat moet je kennen en kunnen?" komt per hoofdstuk een regel 5LaWi met de toets (toetsplan: zie oefenplan.py). `oefenplan.py` maakt voor 5LaWi een eigen plan (`verdeel_lawi`: klas hoogstens 2, thuis hoogstens 3, oefeningen bij leerstof alleen voor 5Wet apart) zonder de labels van 5Wet te wijzigen.

Leerlijn over de jaren (december 2026): `_bron/kijk/wjn_jaren.py` (idempotent, na herhaling.py en splits_hoofdstukken.py) vervangt in 4NW en 5Wet de laatste vraag van "Weet je nog?" door een vraag uit een vorig jaar waarop het hoofdstuk voortbouwt (gemarkeerd met `<!--jaar-->`, met het jaar tussen haakjes).

Redeneerhulp (december 2026, proef): `redeneerhulp-energie.html` (4NW, Behoud van energie en rendement) laat leerlingen een uitleg typen en geeft feedback zonder AI: per schakel van de ketting (patronen met vakwoorden), typische misconcepties en taal (zinnen, zinslengte, verbindingswoorden, vakwoorden, "kracht" waar energie bedoeld is). Daarna het modelantwoord als ketting en in zinnen, en een zelfcheck. Niets wordt bewaard of verstuurd. Link in de cursus onder "Terug naar de cartoon" via `_bron/kijk/redeneerhulp.py` (na cartoon.py). Voor een nieuw hoofdstuk: een nieuwe pagina met eigen VRAGEN en een regel in HULP.

Waar of niet waar / Wat klopt niet (december 2026): `_bron/kijk/waarfout.py` voegt per hoofdstuk W1, W2 (waar of niet waar, met uitleg) en R1 (wat klopt niet in de verklaring) toe, uit `waarfout_inhoud_4nw.py`, `_3nw`, `_5wet`, `_3aso_bio`, `_3aso_chem_fys`. Sectie-id 'oefeningen' of 'oefeningen>Hoofdstuk 5' (onder die h3). In F(...) is `fout` de index van de foute zin, vanaf 0. Draaien na ketting3.py en vóór oefenplan.py; idempotent. oefenplan.py: W1 klas, R thuis, W2 toets; bij pagina's die met KW gesplitst worden, telt de tekst van de oefening mee (let op woorden als "ongeveer", dat "veer" bevat).

Formularium (december 2026): `_bron/kijk/formularium.py` maakt formularium-fysica-<jaar>.html uit `formularium_inhoud.py`, zet een verwijzing na `<!--/kern-->` (`<!--form-->`) en een tegel op de startpagina. Draaien vóór lettertype.py. Word: bouw_jaar.py geeft META.formularium (html_runs zet fr/sub/sup om in runs), maak_docx.js zet het achteraan vóór het foutenlogboek.

Handelingswerkwoorden (december 2026): `_bron/kijk/werkwoorden.py` (idempotent, markers `<!--ww:…-->`, schakelaars `opl_ww1`, `opl_ww2`) voegt oefeningen, theorie en STEM-opdrachten toe waar een leerplandoel het werkwoord nog niet haalde. Nieuwe nummers staan achteraan (vóór W1), zodat geen nummer verschuift. Het past ook de lesdoelen, de checklist en de lesdoelen in vier tools aan. Volgorde: werkwoorden.py → bouw_rem.py → oefenplan.py → planning.py → lettertype.py. De oefeningen staan vast in de klas via `VAST` in oefenplan.py; `EXTRA_LAWI` regelt 5LaWi.

Let op (december 2026): draai `leerplan_3aso.py`, `waarfout.py`, `helder.py`, `doelen_uit_cursus.py` en `oplossingen_weergave.py` niet zomaar opnieuw op alle pagina's: ze zetten latere verbeteringen terug. Kijk eerst met `git diff` na wat ze wijzigen. bouw_jaar.py heeft de map `/home/claude/word/data` nodig.

Route per lesdoel en extra oefenen (december 2026): `_bron/kijk/route.py` (idempotent, markers `<!--route-->` en `<!--xoef-->`) zet onder elk lesdoel van de checklist de testoefening, de opstap en de oefening met een andere situatie (`route_inhoud.py`), plaatst het blok Extra oefenen (`extra_inhoud.py`, class `xoef`, niet in Word) en schrijft `lpd_oefening.json` voor de leerkrachtversie in Word. Altijd als laatste draaien. Volgorde: werkwoorden.py → bouw_rem.py → oefenplan.py → bouw_rem.py → oefenplan.py → planning.py → lettertype.py → route.py. Na een wijziging van `_bron/word/*.js` de bestanden kopiëren naar de werkmap van Word. `_bron/kijk/opruimen_dec2026.py` is eenmalig gebruikt (35 oefeningen geschrapt, 22 herschreven, hernummerd): niet opnieuw draaien. `_bron/kijk/oefblok.py` geeft alle oefeningblokken van een pagina.

Benamingen (december 2026): `_bron/kijk/benamingen.py` zet de labels voor de leerling om ("Weet je nog?" in plaats van Voorkennis, "De basis" in plaats van Ken dit en De kern, "Denkvraag" ook bij een figuur, "Voorbeeld" in plaats van Leefwereld, geen label "Het idee", geen kenregel onder de lesdoelen). De andere scripts schrijven nog de oude namen: draai dit script dus altijd als allerlaatste, na route.py en na bouw_rem.py. Idempotent. De classes in de HTML (kijk, leefwereld, idee, voorkennis) bleven gelijk. Word: extract.js maakt van `.kijk` een genummerde denkvraag met zinsbegin. `lamp.svg` en `potlood.svg` moeten als PNG in `word/beeld/` staan.

Nieuwe situaties (december 2026): `_bron/kijk/nieuw.py` (idempotent, markers `<!--nieuw-->`, schakelaars `opl_n1` …) plaatst N1, N2 … per pagina uit `nieuw_inhoud_nw.py`, `_wet.py`, `_aso.py`: (sectie, lesdoelen vanaf 1, bekende situatie, vergelijking, N oneven, N even). `oefenplan.py` zet oneven in de klas en ruilt daarvoor een gewone oefening naar extra; `route.py` zet even als laatste stap. Volgorde: nieuw.py → oefenplan.py → route.py → planning.py → benamingen.py (lettertype.py niet opnieuw draaien). Situaties voor toets en proefwerk staan niet in deze repo.

## Eerste graad (in ontwerp)
`in-ontwerp.html` wordt gebouwd door `_bron/graad1/graad1.py`. De inhoud zit versleuteld in `_bron/graad1/bron.enc`; de code komt uit de omgevingsvariabele `GRAAD1_WW` (vraag ze aan S, zet ze nooit in de repo).
1. `python3 _bron/graad1/graad1.py open <map buiten de repo>`
2. pas `jaar1.py`, `jaar2.py`, `fig.py` of `opmaak.py` aan
3. `python3 _bron/graad1/graad1.py bouw <map>`

## Chemie 3NW en 4NW (in ontwerp)
`in-ontwerp-chemie.html` wordt gebouwd door `_bron/chemie_nw/chemie_nw.py`, met het slot en de code van de eerste graad (`_bron/graad1/slot.html`, `GRAAD1_WW`). Bovenaan het slot staan links tussen de ontwerpen; een wijziging in `slot.html` vraagt een nieuwe bouw van beide pagina's.
1. `python3 _bron/chemie_nw/chemie_nw.py open <map buiten de repo>`
2. pas `jaar3.py`, `jaar4.py`, `gemengd.py`, `basis.py` (figuren) of `opmaak.py` aan en draai `python3 controle.py` in die map
3. `python3 _bron/chemie_nw/chemie_nw.py bouw <map>`
4. Word: `python3 <map>/jaarchem.py 3` en `python3 <map>/jaarchem.py 4` (elk enkele minuten, apart draaien; gebruikt de Word-bouwstap in `_bron/word`)

## Natuurwetenschappen 3BW (alleen Word, niet online)
Volledig jaar voor Bedrijfswetenschappen (II-Nat-d, 2 lesuren per week), 11 hoofdstukken. De bron staat versleuteld in `_bron/bw3/bron.enc`, met de code van de eerste graad (`GRAAD1_WW`).
1. `python3 _bron/bw3/bw3.py open <map buiten de repo>`
2. pas het hoofdstuk aan: `krachten_3bw.py` (1), `zwaartekracht_3bw.py` (2), `h03.py` tot `h11.py`; `lib.py` zijn de bouwstenen, `jaar3bw.py` de thema's, de planning en het formularium
3. zet `/home/claude/word` klaar zoals voor de andere jaarcursussen (ook `beelden.py`, `pse_png.js` en LibreOffice Math) en draai `python3 <map>/jaar3bw.py`
4. `python3 _bron/bw3/bw3.py bewaar <map>`

De figuren en een deel van de oefeningen komen rechtstreeks uit de cursuspagina's van 3ASO: na een wijziging daar opnieuw bouwen en nakijken. Het script zet tijdelijk `cursus-*-3bw.html` in de repo en ruimt ze zelf op; stopt het halverwege, verwijder ze dan en zet ze nooit online.

Chemische bindingen 3ASO (december 2026): `_bron/kijk/bindingen_naam.py` (idempotent) zet de inoefenbladen van S, het oxidatiegetal, polair/apolair en de naamgeving van binaire stoffen in de cursus. Daarna `oefenplan.py`, `route.py`, `planning.py`, `bouw_rem.py`, `benamingen.py`. `werkwoorden.py` en `meerkeuze_rest.py` niet meer op deze pagina draaien. Word: `data-kol="11 12 …"` op een tabel geeft vaste kolombreedtes in %, en samengevoegde cellen (colspan) blijven samengevoegd.

Lesdoelen in leerlingentaal (december 2026, eerst chemie 3ASO): `_bron/kijk/lesdoelen_taal.py` (idempotent) bevat de lesdoelen en de lijst met werkwoorden; daarna `route.py`, `bouw_rem.py`, `benamingen.py`. Deze tekst vervangt die van chemie in `leerplan_3aso_inhoud.py`: dat script niet meer op chemie draaien.

Traagheid (december 2026): `_bron/kijk/traagheid_woord.py` (idempotent) zet in 3ASO en 3NW één vaste verwoording (zie CLAUDE.md §8). De oudere scripts (cartoon.py, ketting2.py, leefwereld.py, waarfout.py) bevatten nog de vorige zinnen: draai dit script na die scripts, vóór lettertype.py en benamingen.py.

## Codewoord voor de oplossingen (`kijk/codewoord.py`)
- `python3 _bron/kijk/codewoord.py`: zet het vakje in alle cursuspagina's; draai het na elke nieuwe cursusbouw. `GROEP` verdeelt de oefeningen als hoofdstukken met een eigen codewoord op één pagina staan. Hashes in `kijk/codewoord_hash.json` (PBKDF2, zout `leerplek|sleutel`). De leesbare woorden komen nooit in de repo.

## Druk: verspreid en geconcentreerd
Na een nieuwe bouw van de drukhoofdstukken: `python3 _bron/kijk/druk_woord.py` (mag opnieuw draaien).

## Echte foto's
`python3 _bron/kijk/fotos.py` zet de foto's uit `img/foto/` in de cursuspagina's (lijst `F`; maker en licentie in `fotos.json`). Na elke nieuwe bouw van een cursuspagina opnieuw draaien. Ontbreekt een bestand, dan wordt die foto overgeslagen.
