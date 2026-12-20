"""Vakinhoudelijke screening fysica 5Wet (december 2026). Idempotent: slaat over wat al vervangen is.
Vervangt in de cursuspagina's en in de bronbestanden."""
import glob, re
from pathlib import Path
R = Path(__file__).resolve().parents[2]

FC = '<span class="fm">F = <span class="fr"><span>k · |Q<sub>1</sub>| · |Q<sub>2</sub>|</span><span>r²</span></span></span>'
FE = '<span class="fm">E = <span class="fr"><span>k · |Q|</span><span>r²</span></span></span>'
B_OUD = ('<line x1="170" y1="170" x2="103.4" y2="218.8" stroke="#059669" stroke-width="1.25" stroke-linecap="round"/><path d="M95.0,225.0 L101.4,213.7 L107.7,222.3Z" fill="#059669"/>'
         '<text x="88" y="245" fill="#059669" font-size="14" font-weight="700" text-anchor="start" font-family="Atkinson Hyperlegible,sans-serif">B (wijsvinger)</text>')
B_NIEUW = ('<line x1="170" y1="170" x2="236.5" y2="119.3" stroke="#059669" stroke-width="1.25" stroke-dasharray="5 3" stroke-linecap="round"/><path d="M246.0,112.0 L239.7,123.5 L233.2,115.1Z" fill="#059669"/>'
           '<text x="254" y="112" fill="#059669" font-size="14" font-weight="700" text-anchor="start" font-family="Atkinson Hyperlegible,sans-serif">B (wijsvinger, het blad in)</text>')
BADGE_U = '<span class="uitbr" style="display:inline-block;font-size:.72em;font-weight:700;color:#475569;border:1px solid #94a3b8;border-radius:6px;padding:1px 7px;margin-left:8px;vertical-align:middle">Uitbreiding · niet voor de toets</span>'
BADGE_5 = '<span class="enkel5wet" style="display:inline-block;font-size:.72em;font-weight:700;color:#475569;border:1px solid #94a3b8;border-radius:6px;padding:1px 7px;margin-left:8px;vertical-align:middle">alleen 5Wet</span>'

P = [
# M1 + L5 · Coulomb en E met echte breukstreep en absolute waarden
('ladingen', 'De wet van Coulomb: F = k · Q<sub>1</sub> · Q<sub>2</sub> / r².', 'De wet van Coulomb: ' + FC + '.'),
('ladingen', '<b>Tot:</b> de ladingen trekken elkaar veel minder aan.', '<b>Tot:</b> de kracht tussen de ladingen is 4 keer kleiner.'),
('coulomb', 'Wet van Coulomb: F = k · Q<sub>1</sub> · Q<sub>2</sub> / r².', 'Wet van Coulomb: ' + FC + '.'),
('elektrisch-veld', 'E = k · Q / r².', FE + '.'),
# M2 · figuurverwijzingen (de nummering telt de cartoon en figuren zonder bijschrift niet meer mee)
('elektrisch-veld', 'dat van een puntlading in het middelpunt (figuur 3.4).', 'dat van een puntlading in het middelpunt (figuur 3.5).'),
('elektrisch-veld', 'het uitwendige veld binnenin precies opheft (figuur 3.7).', 'het uitwendige veld binnenin precies opheft (figuur 3.8).'),
# M3 · R1 met één foute zin
('coulomb', '<li>Daardoor hangt B schuiner dan A.</li>', '<li>Daardoor hangen beide ballonnen even schuin.</li>'),
# M4 · geen 1/r² bij een scherm en een neutraal stofdeeltje
('coulomb', 'Een stofdeeltje zweeft eerst 2 mm van een geladen scherm, daarna 6 mm. Het scherm houdt dezelfde lading. Hoeveel keer zwakker trekt het scherm het stofdeeltje nu aan?',
 'Twee kleine geladen bolletjes liggen eerst 2 mm uit elkaar, daarna 6 mm. De ladingen blijven gelijk. Hoeveel keer zwakker trekken ze elkaar nu aan?'),
('coulomb', '<span class="stap">c</span> Het scherm en het stofdeeltje gedragen zich als twee ladingen. De afstand wordt 3 keer groter → 9 keer zwakker.',
 '<span class="stap">c</span> Twee kleine bolletjes gedragen zich als puntladingen. De afstand wordt 3 keer groter → 3² = 9 keer zwakker.'),
# M5 + L9 · magnetisme: spin en geodynamo
('magnetisme', '<div class="kop">Ken dit · Magnetisme komt van bewegende lading</div><ul><li>In een <b>permanente magneet</b>: de spin van de elektronen.</li><li>Bij de <b>aarde</b>: stromen van geïoniseerd, vloeibaar metaal (magma) in de buitenkern.</li></ul>',
 '<div class="kop">Ken dit · Magnetisme komt van bewegende lading en van de spin</div><ul><li>Een <b>stroom</b> (bewegende lading) maakt een magnetisch veld.</li><li>In een <b>permanente magneet</b>: de spin van de elektronen. Door zijn spin is elk elektron zelf een klein magneetje. Het elektron draait niet echt rond.</li><li>Bij de <b>aarde</b>: elektrische stromen in het vloeibare ijzer en nikkel van de buitenkern.</li></ul>'),
# L8 · B is de magnetische inductie
('magnetisme', 'Hoe <b>dichter</b> de veldlijnen, hoe <b>groter</b> de magnetische veldsterkte.', 'Hoe <b>dichter</b> de veldlijnen, hoe <b>sterker</b> het magnetisch veld (hoe groter de magnetische inductie B).'),
('magnetisme', 'het verband uitleggen tussen de magnetische veldlijnen en de magnetische veldsterkte', 'het verband uitleggen tussen de magnetische veldlijnen en de sterkte van het magnetisch veld (B)'),
# TC1 · μr van week ijzer
('magnetisme', 'week ijzer μ<sub>r</sub> ≈ 200.</li>', 'week ijzer: μ<sub>r</sub> van enkele honderden tot duizenden; in de oefeningen reken je met 200.</li>'),
# L10 · cirkel alleen als v ⊥ B
('lorentzkracht', 'Die staat altijd loodrecht op de snelheid: de baan wordt een cirkel.</div>', 'Die staat altijd loodrecht op de snelheid. Staat v loodrecht op B, dan wordt de baan een cirkel.</div>'),
('lorentzkracht', B_OUD, B_NIEUW),
# L11 · von Waltenhofen
('inductie', 'Een plaat met spleten slingert door: de wervelstromen kunnen zich niet vormen.', 'Een plaat met spleten slingert door: de wervelstromen worden veel kleiner, dus wordt de plaat nauwelijks afgeremd.'),
# M6 + L12 · bindingsenergie
('kernverval', '<p>Bij verval evolueert een kern spontaan naar een toestand met een <b>hogere</b> specifieke bindingsenergie: er komt energie vrij.</p>',
 '<p>Bij spontaan verval is de totale rustenergie (massa) van de producten <b>kleiner</b> dan die van de oorspronkelijke kern: het verschil komt vrij als energie. Over het geheel evolueren kernen naar de stabiliteitsvallei en naar een hogere specifieke bindingsenergie: zware kernen door α-verval en splijting, lichte kernen door fusie. Bij één β-verval kan de specifieke bindingsenergie wel iets dalen (bv. C-14 → N-14).</p>'),
('kernverval', '<figcaption>De specifieke bindingsenergie is het grootst bij ijzer-56.', '<figcaption>De specifieke bindingsenergie is het grootst rond ijzer-56 (Fe en Ni).'),
('kernverval', 'Ijzer-56 ligt op de top van de grafiek.', 'Ijzer-56 ligt bij de top van de grafiek.'),
('kernverval', 'Maximum specifieke bindingsenergie bij Fe-56.', 'Maximum specifieke bindingsenergie rond Fe-56.'),
('kernverval', 'Ijzer-56 heeft de grootste bindingsenergie per nucleon: die kern is het stabielst.', 'Ijzer-56 ligt bij de top van de grafiek: een van de stabielste kernen.'),
# L2 · voorkennis zonder E = U/d
('potentiaal', '<li>Homogeen veld tussen twee platen: <span class="fm"><i>E</i> = <span class="fr"><span><i>U</i></span><span><i>d</i></span></span></span> en <i>F</i> = |<i>Q</i>| · <i>E</i> (hoofdstuk 3).</li>',
 '<li>Kracht in een elektrisch veld: <i>F</i> = |<i>Q</i>| · <i>E</i> (hoofdstuk 3).</li>'),
# L6 · E als energie naast E als veldsterkte
('potentiaal', 'krijgt of afgeeft: E = Q · U.', 'krijgt of afgeeft: E = Q · U (E is hier energie, niet de veldsterkte).'),
# L3 · zes kenmerken
('elektrisch-veld', 'Gebruik telkens de vijf kenmerken van veldlijnen.', 'Gebruik telkens de zes kenmerken van veldlijnen.'),
# L4 · niet tussentijds afronden
('coulomb', 'op één lijn: 0,90 − 0,22 = 0,67 N naar rechts.', 'op één lijn: 0,899 N − 0,225 N = 0,674 N ≈ 0,67 N naar rechts (reken verder met de niet-afgeronde waarden).'),
# L7 · substitutieweerstand
('schakelingen', 'wordt de vervangingsweerstand groter.</li>', 'wordt de substitutieweerstand groter.</li>'),
('schakelingen', '<b>Waar.</b> De vervangingsweerstand wordt groter, dus', '<b>Waar.</b> De substitutieweerstand wordt groter, dus'),
('schakelingen', 'een extra weg voor de stroom: de vervangingsweerstand wordt kleiner.', 'een extra weg voor de stroom: de substitutieweerstand wordt kleiner.'),
('schakelingen', '<li>De vervangingsweerstand wordt groter met elk toestel erbij.</li>', '<li>De substitutieweerstand wordt groter met elk toestel erbij.</li>'),
# L13 · standaardmodel staat in het leerstofoverzicht: alleen 5Wet, geen uitbreiding
('atoommodel', '<div class="kop">Ken dit · Belgische bijdragen</div>', '<div class="kop">Ken dit · Belgische bijdragen (alleen 5Wet)</div>'),
('atoommodel', '<li data-enkel5wet>uitleggen dat deeltjes ook golven zijn en waarom we spreken van een elektronenwolk.</li>',
 '<li data-enkel5wet>uitleggen dat deeltjes ook golven zijn en waarom we spreken van een elektronenwolk;</li><li data-enkel5wet>één toepassing van kwantumfysica en één van relativiteit uitleggen;</li><li data-enkel5wet>de elementaire deeltjes en wisselwerkingen beschrijven met het standaardmodel;</li><li data-enkel5wet>de bijdragen van Lemaître, Brout en Englert, en Halzen omschrijven.</li>'),
('atoommodel', '<li data-enkel5wet>☐ Ik kan uitleggen dat deeltjes ook golven zijn en waarom we spreken van een elektronenwolk.</li>',
 '<li data-enkel5wet>☐ Ik kan uitleggen dat deeltjes ook golven zijn en waarom we spreken van een elektronenwolk.</li><li data-enkel5wet>☐ Ik kan één toepassing van kwantumfysica en één van relativiteit uitleggen.</li><li data-enkel5wet>☐ Ik kan de elementaire deeltjes en wisselwerkingen beschrijven met het standaardmodel.</li><li data-enkel5wet>☐ Ik kan de bijdragen van Lemaître, Brout en Englert, en Halzen omschrijven.</li>'),
# TC3 · vuistregel
('ladingen', 'Hoe verder de stoffen in de reeks uit elkaar staan, hoe meer lading er overgaat.', 'Hoe verder de stoffen in de reeks uit elkaar staan, hoe meer lading er meestal overgaat.'),
# TC4 · PET: annihilatie
('radioactiviteit', '<b>Straling:</b> F-18 zendt β⁺ uit; die geeft γ-straling die de scanner meet.',
 '<b>Straling:</b> F-18 zendt β⁺ uit. Het positron botst meteen op een elektron: beide verdwijnen en er ontstaan twee γ-fotonen in tegengestelde zin. Die meet de scanner.'),
# TC5 · stralingsdosis
('radioactiviteit', 'In België krijg je gemiddeld ongeveer 4 mSv per jaar, de helft natuurlijk en de helft door medische onderzoeken.',
 'In België krijg je gemiddeld ongeveer 4 à 5 mSv per jaar: ongeveer de helft natuurlijk, de rest vooral door medische onderzoeken.'),
]


def pagina(naam):
    return R / f'cursus-{naam}.html'


def bronnen():
    return [Path(p) for p in glob.glob(str(R / '_bron' / '**' / '*.py'), recursive=True) if not p.endswith('screening_5wet.py')]


if __name__ == '__main__':
    niet = []
    for naam, oud, nieuw in P:
        f = pagina(naam); s = f.read_text(encoding='utf-8')
        if nieuw not in s:
            if oud in s: f.write_text(s.replace(oud, nieuw), encoding='utf-8')
            else: niet.append((naam, oud[:60]))
        for b in bronnen():
            t = b.read_text(encoding='utf-8')
            if oud in t and nieuw not in t: b.write_text(t.replace(oud, nieuw), encoding='utf-8'); print('bron:', b.relative_to(R))
    # L13 · uitbreiding wordt "alleen 5Wet" (deel 5 en 6 staan in het leerstofoverzicht)
    f = pagina('atoommodel'); s = f.read_text(encoding='utf-8'); f.write_text(s.replace(BADGE_U, BADGE_5), encoding='utf-8')
    b = R / '_bron/kijk/leerplan_fysica_inhoud.py'; t = b.read_text(encoding='utf-8')
    t = t.replace(" 'cursus-atoommodel': [_uitbr_h2('deel5'), _uitbr_h2('deel6')],\n", " # cursus-atoommodel: deel 5 en 6 zijn 'alleen 5Wet' (screening 5Wet, december 2026)\n")
    b.write_text(t, encoding='utf-8')
    print(f'{len(P)} verbeteringen, niet gevonden: {len(niet)}')
    for n in niet: print('  ', n)
