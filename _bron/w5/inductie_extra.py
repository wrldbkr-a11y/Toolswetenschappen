"""Inductie (5Wet): aanvullingen in cursus-inductie.html (idempotent).
- Lenz: vier gevallen (N/Z naar of weg van de spoel), met de zin van de stroom op de voorkant van de windingen.
- Oefening 5 (ring): achterkant in stippellijn, voorkant vol; de leerling tekent de stroomzin; oplossing met pijlen.
- Wervelstroomrem: tekening (B neemt toe / af) en uitleg.
- Nieuwe oefening: B groter of kleiner → zin van de inductiestroom in een ring."""
import math, re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
D = '#1D2A36'; ROOD = '#dc2626'; BLAUW = '#2563eb'; KOPER = '#b45309'; I_KL = '#059669'
FONT = 'font-family="Atkinson Hyperlegible,sans-serif"'

def pijl(x1, y1, x2, y2, kl, w=2):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 9*math.cos(a) + 4.5*math.sin(a), y2 - 9*math.sin(a) - 4.5*math.cos(a)); p2 = (x2 - 9*math.cos(a) - 4.5*math.sin(a), y2 - 9*math.sin(a) + 4.5*math.cos(a))
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - 7*math.cos(a):.1f}" y2="{y2 - 7*math.sin(a):.1f}" stroke="{kl}" stroke-width="{w}"/>'
            f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}Z" fill="{kl}"/>')
def tekst(x, y, t, kl=D, fs=13, anch='middle', w=700):
    return f'<text x="{x}" y="{y}" fill="{kl}" font-size="{fs}" font-weight="{w}" text-anchor="{anch}" font-family="Atkinson Hyperlegible,sans-serif">{t}</text>'
def magneet_h(x, y, links, w=96, h=30):   # horizontale staafmagneet; links = pool aan de linkerkant
    rechts = 'Z' if links == 'N' else 'N'; kl = {'N': ROOD, 'Z': BLAUW}
    return (f'<rect x="{x}" y="{y}" width="{w/2}" height="{h}" fill="{kl[links]}"/><rect x="{x + w/2}" y="{y}" width="{w/2}" height="{h}" fill="{kl[rechts]}"/>'
            + tekst(x + w/4, y + h/2 + 5, links, '#fff', 14) + tekst(x + 3*w/4, y + h/2 + 5, rechts, '#fff', 14))

# ---------- Lenz: vier gevallen. Magneet rechts van de spoel; het rechteruiteinde van de spoel staat naar de magneet.
def spoel(x0, cy, n=4, dx=18, rx=8, ry=26, stroom_op=None):
    """Windingen als ellipsen: achterkant (linkerhelft) in stippellijn, voorkant (rechterhelft) vol.
    stroom_op: True = stroom op de voorkant naar boven, False = naar beneden."""
    s = ''
    for k in range(n):
        x = x0 + k*dx
        s += f'<path d="M{x},{cy - ry} A{rx},{ry} 0 0,0 {x},{cy + ry}" fill="none" stroke="{KOPER}" stroke-width="2" stroke-dasharray="4 3"/>'
        s += f'<path d="M{x},{cy - ry} A{rx},{ry} 0 0,1 {x},{cy + ry}" fill="none" stroke="{KOPER}" stroke-width="2.6"/>'
    if stroom_op is not None:
        x = x0 + (n - 1)*dx + rx + 6
        s += pijl(x, cy + 12, x, cy - 12, I_KL, 2.2) if stroom_op else pijl(x, cy - 12, x, cy + 12, I_KL, 2.2)
        s += tekst(x + 9, cy + 4, 'I', I_KL, 13, 'start')
    return s
def lenz_paneel(ox, oy, pool, naar):
    # pool = pool van de magneet die naar de spoel wijst; naar = magneet beweegt naar de spoel
    geind = pool if naar else ('Z' if pool == 'N' else 'N')       # pool aan het uiteinde van de spoel bij de magneet
    stroom_op = (geind == 'N')                                    # zie uitleg: N naar rechts ⇒ stroom op de voorkant naar beneden?
    s = spoel(ox + 40, oy + 70, stroom_op=None)
    # pool aan het rechteruiteinde van de spoel (naar de magneet). Voor een N-pool rechts loopt de stroom,
    # van rechts bekeken, tegen de wijzers in: op de voorkant naar beneden.
    s = spoel(ox + 40, oy + 70, stroom_op=(geind != 'N'))
    s += tekst(ox + 40 + 3*18 + 26, oy + 34, geind, ROOD if geind == 'N' else BLAUW, 16)
    links = pool   # de pool die naar de spoel (links) wijst
    s += magneet_h(ox + 150, oy + 55, links)
    s += pijl(ox + 170, oy + 105, ox + 140, oy + 105, D) if naar else pijl(ox + 210, oy + 105, ox + 240, oy + 105, D)
    s += tekst(ox + 200 if naar else ox + 200, oy + 125, 'naar de spoel' if naar else 'weg van de spoel', D, 12, w=400)
    s += tekst(ox + 135, oy + 150, ('afstoten' if naar else 'aantrekken') + f': de spoel krijgt een {geind}-pool', '#047857', 12.5)
    return s
LENZ = (f'<svg viewBox="0 0 640 340" width="640" xmlns="http://www.w3.org/2000/svg" {FONT}><rect width="640" height="340" fill="#fff"/>'
        + lenz_paneel(10, 0, 'N', True) + lenz_paneel(330, 0, 'N', False) + lenz_paneel(10, 170, 'Z', True) + lenz_paneel(330, 170, 'Z', False)
        + '<line x1="320" y1="8" x2="320" y2="332" stroke="#e2e8f0"/><line x1="8" y1="166" x2="632" y2="166" stroke="#e2e8f0"/></svg>')
FIG_LENZ = ('<figure class="figuur" id="fig-lenz-vier">' + LENZ +
            '<figcaption>Vier gevallen. De voorkant van elke winding is vol getekend, de achterkant in stippellijn. Groen: de zin van de inductiestroom op de voorkant. '
            'Naderen → afstoten (zelfde pool), weggaan → aantrekken (andere pool).</figcaption></figure>')

# ---------- ring met voor- en achterkant (oefening 5)
def ring(cx, cy, rx=62, ry=14, stroom=None):
    s = (f'<path d="M{cx - rx},{cy} A{rx},{ry} 0 0,1 {cx + rx},{cy}" fill="none" stroke="{KOPER}" stroke-width="3" stroke-dasharray="6 4"/>'
         f'<path d="M{cx - rx},{cy} A{rx},{ry} 0 0,0 {cx + rx},{cy}" fill="none" stroke="{KOPER}" stroke-width="4"/>')
    if stroom:   # 'r' of 'l': zin op de voorkant
        y = cy + ry + 1
        s += pijl(cx - 14, y, cx + 16, y, I_KL, 2.4) if stroom == 'r' else pijl(cx + 14, y, cx - 16, y, I_KL, 2.4)
        s += tekst(cx, y + 18, 'I', I_KL, 13)
    return s
RING_UITLEG = '<p id="ring-voorachter">De achterkant van de ring is in stippellijn getekend, de voorkant vol. Teken in elke stand met een pijl op de <b>voorkant</b> de zin van de stroom.</p>'

# ---------- wervelstroomrem
def rem():
    s = f'<svg viewBox="0 0 640 290" width="640" xmlns="http://www.w3.org/2000/svg" {FONT}><rect width="640" height="290" fill="#fff"/>'
    # veldgebied (magneet, B het blad in)
    s += f'<rect x="230" y="30" width="180" height="170" fill="#fde2e2" stroke="{ROOD}" stroke-dasharray="5 4"/>'
    for x in range(250, 410, 36):
        for y in range(50, 200, 36):
            s += f'<circle cx="{x}" cy="{y}" r="6" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M{x-4},{y-4} L{x+4},{y+4} M{x+4},{y-4} L{x-4},{y+4}" stroke="#b91c1c" stroke-width="1.2"/>'
    s += tekst(320, 22, 'veld van de magneet (B het blad in)', '#b91c1c', 12)
    # metalen plaat die naar rechts beweegt
    s += f'<rect x="120" y="70" width="400" height="90" rx="6" fill="#cbd5e1" fill-opacity=".55" stroke="#475569" stroke-width="2"/>'
    s += pijl(530, 115, 590, 115, D, 2.4) + tekst(560, 105, 'v', D, 15)
    # wervelstroom bij de linkerrand (plaat gaat het veld in: B neemt toe → tegen de wijzers in)
    def kring(cx, cy, tegen):
        r = 26; t = ''
        t += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{I_KL}" stroke-width="2.4"/>'
        if tegen: t += pijl(cx + 4, cy - r, cx - 6, cy - r + 0.5, I_KL, 2.4)     # bovenaan naar links = tegen de wijzers in
        else:     t += pijl(cx - 4, cy - r, cx + 6, cy - r + 0.5, I_KL, 2.4)
        return t
    s += kring(230, 115, True) + kring(410, 115, False)
    s += tekst(230, 222, 'B neemt toe:', I_KL, 12) + tekst(230, 237, 'tegen de wijzers in', I_KL, 12, w=400)
    s += tekst(410, 222, 'B neemt af:', I_KL, 12) + tekst(410, 237, 'met de wijzers mee', I_KL, 12, w=400)
    s += pijl(320, 268, 260, 268, '#b45309', 2.6) + tekst(330, 273, 'remkracht: tegen de beweging in', '#b45309', 12.5, 'start')
    return s + '</svg>'
FIG_REM = ('<figure class="figuur" id="fig-wervelrem">' + rem() +
           '<figcaption>Een metalen plaat (of remschijf) beweegt door het veld van een magneet. Waar de plaat het veld ingaat, neemt B toe; waar ze het veld verlaat, neemt B af. '
           'Daar ontstaan wervelstromen met een tegengestelde zin. Hun magnetisch veld werkt de beweging tegen: de plaat remt.</figcaption></figure>'
           '<p id="wervelrem-tekst">Zo werkt de <b>elektromagnetische rem</b> van een trein, een vrachtwagen of een achtbaan: hoe sneller het metaal beweegt, hoe sterker de wervelstromen en hoe sterker de rem. '
           'Er slijt niets, maar de rem werkt niet meer als het voertuig stilstaat: dan verandert B niet meer.</p>')

# ---------- oefening: een ring beweegt naar of weg van een stroomvoerende draad
def draadpaneel(ox, naar, letter):
    s = f'<line x1="{ox + 20}" y1="40" x2="{ox + 280}" y2="40" stroke="#475569" stroke-width="5" stroke-linecap="round"/>'
    s += pijl(ox + 120, 26, ox + 180, 26, ROOD, 2.2) + tekst(ox + 150, 18, 'I', ROOD, 14)
    s += f'<circle cx="{ox + 150}" cy="130" r="38" fill="none" stroke="{KOPER}" stroke-width="4"/>'
    s += (pijl(ox + 220, 150, ox + 220, 100, D, 2.2) if naar else pijl(ox + 220, 100, ox + 220, 150, D, 2.2)) + tekst(ox + 234, 130, 'v', D, 15, 'start')
    s += tekst(ox + 20, 75, letter, D, 16, 'start')
    s += tekst(ox + 150, 196, 'de ring beweegt ' + ('naar de draad' if naar else 'weg van de draad'), D, 12.5, w=400)
    return s
OEF_SVG = (f'<svg viewBox="0 0 640 210" width="640" xmlns="http://www.w3.org/2000/svg" {FONT}><rect width="640" height="210" fill="#fff"/>'
           + draadpaneel(10, True, 'a') + draadpaneel(330, False, 'b') + '<line x1="320" y1="10" x2="320" y2="200" stroke="#e2e8f0"/></svg>')
OEF = ('<div class="oef" data-vrij="opl_12" id="oef-ring-b">\n  <div class="titel"><span class="nr">12</span>Tekenen: een ring bij een stroomdraad</div>\n'
       '  <div class="tekst">Een lange draad voert een stroom. Een koperen ring ligt ernaast, in hetzelfde vlak. Je kijkt van boven.'
       '<ol class="deelvragen" type="a"><li>Bepaal met de rechterhandregel de zin van het veld van de draad in de ring.</li>'
       '<li>Teken bij elke ring met een pijl de zin van de inductiestroom: met of tegen de wijzers van de klok in.</li></ol>'
       '<figure class="figuur">' + OEF_SVG + '<figcaption>Dichter bij de draad is het veld sterker.</figcaption></figure></div>\n'
       '  <div class="onder" style="margin-top:8px"></div>\n'
       '  <div class="redenering"><ol><li><span class="stap">Veld</span> Onder een draad met de stroom naar rechts wijst het veld het blad in (⊗).</li>'
       '<li><span class="stap">a</span> Naar de draad: het veld in de ring wordt groter. De ring maakt een eigen veld naar je toe: de stroom loopt tegen de wijzers in.</li>'
       '<li><span class="stap">b</span> Weg van de draad: het veld wordt kleiner. De ring maakt een eigen veld het blad in: de stroom loopt met de wijzers mee.</li></ol>'
       '<div class="besluit">Groter veld → de ring werkt het tegen; kleiner veld → de ring vult het aan.</div></div>\n</div>')

# ---------- toepassen
f = R / 'cursus-inductie.html'; s = f.read_text(encoding='utf-8')
for pat in (r'<figure class="figuur" id="fig-lenz-vier">.*?</figure>', r'<figure class="figuur" id="fig-wervelrem">.*?</figure><p id="wervelrem-tekst">.*?</p>',
            r'<p id="ring-voorachter">.*?</p>'):
    s = re.sub(pat, '', s, flags=re.S)
k = s.index('<!--/kijk--></div>', s.index('Ken dit · Wet van Lenz')) + len('<!--/kijk--></div>')
s = s[:k] + FIG_LENZ + s[k:]
# ring: ellipsen vervangen in oefening 5 (opgave: zonder pijl; oplossing: met pijl)
a = s.rindex('<div class="oef"', 0, s.index('Voorspellen: een magneet valt door een ring')); b = s.index('\n</div>', a) + len('\n</div>')
blok = s[a:b]
tel = [0]
def vervang(m):
    cx, cy = float(m.group(1)), float(m.group(2)); tel[0] += 1
    in_opl = tel[0] > 2
    stroom = None
    if in_opl: stroom = 'r' if cx < 300 else 'l'   # stand 1: van boven tegen de wijzers in (voorkant naar rechts); stand 2 omgekeerd
    return ring(cx, cy, stroom=stroom)
blok = re.sub(r'<ellipse cx="([\d.]+)" cy="([\d.]+)" rx="62" ry="14" fill="none" stroke="#b45309" stroke-width="4"/>', vervang, blok)
blok = blok.replace('Wordt de magneet afgeremd?<a class="toolknop"', 'Wordt de magneet afgeremd?' + RING_UITLEG + '<a class="toolknop"', 1)
blok = blok.replace('<li><span class="stap">Stroom</span> de zin van de stroom keert om tussen stand 1 en 2</li>',
                    '<li><span class="stap">Stroom</span> stand 1: van boven gezien tegen de wijzers in (op de voorkant naar rechts). Stand 2: met de wijzers mee (op de voorkant naar links). De zin keert om.</li>')
s = s[:a] + blok + s[b:]
# wervelstroomrem na de uitleg over de inductiekookplaat
k = s.index('De <b>elektromagnetische rem</b> staat in het voorbeeld hieronder.</p>') + len('De <b>elektromagnetische rem</b> staat in het voorbeeld hieronder.</p>')
s = s[:k] + FIG_REM + s[k:]
# oefening: staat ze er al, dan op dezelfde plaats vervangen (met haar huidige nummer); anders toevoegen
m = re.search(r'<div class="oef" data-vrij="([^"]+)" id="oef-ring-b">\s*<div class="titel"><span class="nr">([^<]*)</span>', s)
if m:
    a = m.start(); e = s.index('\n</div>', a) + len('\n</div>')
    s = s[:a] + OEF.replace('data-vrij="opl_12"', 'data-vrij="' + m.group(1) + '"', 1).replace('<span class="nr">12</span>', '<span class="nr">' + m.group(2) + '</span>', 1) + s[e:]
else:
    # nieuwe oefening na oefening 11 (vóór de gemengde reeks)
    k = s.index('<div class="oef" data-vrij="opl_gem">')
    k = s.rfind('</div>', 0, k)
    # zoek het einde van oefening 11
    a11 = s.index('<div class="oef" data-vrij="opl_11">'); e11 = s.index('\n</div>', a11) + len('\n</div>')
    s = s[:e11] + OEF + s[e11:]
f.write_text(s, encoding='utf-8'); print('inductie_extra klaar')
