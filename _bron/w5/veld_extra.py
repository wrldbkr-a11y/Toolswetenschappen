"""5Wet elektrisch veld en potentiaal: aanvullingen (idempotent).
- cursus-elektrisch-veld.html: de vier situaties (veld weg van / naar de bronlading, positieve / negatieve lading).
- cursus-potentiaal.html: homogeen veld verticaal (analogie met het zwaarteveld), grafieken met hun formule
  onder het homogene veld, en U = ΔV."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
D = '#1D2A36'; ROOD = '#d64550'; BLAUW = '#2b6cb0'; VELD = '#64748b'; KR = '#1d4ed8'
FONT = 'font-family="Atkinson Hyperlegible,sans-serif"'

def pijl(x1, y1, x2, y2, kl, w=2.2):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 10
    p1 = (x2 - L*math.cos(a) + 5*math.sin(a), y2 - L*math.sin(a) - 5*math.cos(a))
    p2 = (x2 - L*math.cos(a) - 5*math.sin(a), y2 - L*math.sin(a) + 5*math.cos(a))
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - 8*math.cos(a):.1f}" y2="{y2 - 8*math.sin(a):.1f}" stroke="{kl}" stroke-width="{w}"/>'
            f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}Z" fill="{kl}"/>')

def lading(x, y, plus, r=13):
    kl = ROOD if plus else BLAUW
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{kl}"/><path d="M{x-6},{y} H{x+6}" stroke="#fff" stroke-width="2.6"/>'
    if plus: s += f'<path d="M{x},{y-6} V{y+6}" stroke="#fff" stroke-width="2.6"/>'
    return s

def tekst(x, y, t, kl=D, fs=14, anch='middle', w=700):
    return f'<text x="{x}" y="{y}" fill="{kl}" font-size="{fs}" font-weight="{w}" text-anchor="{anch}">{t}</text>'

# ---------- 1. vier situaties
def paneel(ox, oy, bron_plus, proef_plus):
    import math
    s = ''; cx, cy = ox + 70, oy + 80
    for k in range(8):   # veldlijnen
        a = 2*math.pi*k/8 + math.pi/8
        x1, y1, x2, y2 = cx + 20*math.cos(a), cy + 20*math.sin(a), cx + 62*math.cos(a), cy + 62*math.sin(a)
        s += pijl(x1, y1, x2, y2, VELD, 1.3) if bron_plus else pijl(x2, y2, x1, y1, VELD, 1.3)
    s += lading(cx, cy, bron_plus, 15)
    px, py = ox + 205, cy
    s += f'<line x1="{cx + 64}" y1="{cy}" x2="{px - 18}" y2="{cy}" stroke="{VELD}" stroke-width="1.3" stroke-dasharray="4 4"/>'
    mee = (bron_plus == proef_plus)   # afstoten: weg van de bronlading
    s += lading(px, py, proef_plus, 11)
    s += pijl(px, py, px + 62, py, KR) if mee else pijl(px, py, px - 62, py, KR)
    s += tekst(px + 34 if mee else px - 34, py - 14, 'F', KR, 15)
    veld = 'veld weg van de bronlading' if bron_plus else 'veld naar de bronlading'
    s += tekst(ox + 135, oy + 178, veld, D, 13, w=400)
    s += tekst(ox + 135, oy + 196, ('positieve' if proef_plus else 'negatieve') + ' lading: kracht ' + ('mee met het veld' if proef_plus else 'tegen het veld in'), KR, 13)
    return s
VIER = (f'<svg viewBox="0 0 640 430" width="640" xmlns="http://www.w3.org/2000/svg" {FONT}><rect width="640" height="430" fill="#fff"/>'
        + paneel(20, 0, True, True) + paneel(340, 0, True, False) + paneel(20, 220, False, True) + paneel(340, 220, False, False)
        + '<line x1="320" y1="10" x2="320" y2="420" stroke="#cbd5e1"/><line x1="10" y1="212" x2="630" y2="212" stroke="#cbd5e1"/></svg>')
FIG_VIER = ('<figure class="figuur" id="fig-vier-situaties">' + VIER + '<figcaption>De vier situaties. Grijs: de veldlijnen van de bronlading. Blauw: de kracht op de lading die in het veld ligt.</figcaption></figure>'
            '<p id="vier-situaties-tekst">Kijk altijd eerst naar de <b>zin van het veld</b> in het punt (weg van een positieve bronlading, naar een negatieve bronlading). '
            'Is de lading in dat punt positief, dan wijst de kracht mee met het veld. Is ze negatief, dan wijst de kracht tegen het veld in.</p>')

# ---------- 2. analogie: homogeen veld verticaal
def analogie():
    s = f'<svg viewBox="0 0 640 300" width="640" xmlns="http://www.w3.org/2000/svg" {FONT}><rect width="640" height="300" fill="#fff"/>'
    # zwaarteveld
    s += tekst(150, 22, 'zwaarteveld', D, 16) + tekst(150, 44, 'E<tspan baseline-shift="sub" font-size="10">pot,g</tspan> = m · g · h', D, 14, w=400)
    s += '<rect x="30" y="240" width="240" height="14" fill="#a3ad85"/>'
    s += '<circle cx="150" cy="100" r="15" fill="#f59e0b" stroke="#b45309"/>'
    s += pijl(150, 116, 150, 176, '#b45309', 2.4) + tekst(186, 156, 'F<tspan baseline-shift="sub" font-size="10">z</tspan> = m · g', '#b45309', 13, 'start')
    s += f'<line x1="90" y1="100" x2="90" y2="240" stroke="{D}" stroke-width="1.6"/>' + tekst(78, 176, 'h', D, 16, 'end')
    s += tekst(150, 278, 'grond: E<tspan baseline-shift="sub" font-size="9">pot,g</tspan> = 0', '#475569', 12, w=400)
    # homogeen veld, verticaal: positieve plaat boven, negatieve plaat onder
    s += tekst(470, 22, 'homogeen elektrisch veld', D, 16) + tekst(470, 44, 'E<tspan baseline-shift="sub" font-size="10">pot,E</tspan> = Q · E · d', D, 14, w=400)
    s += f'<rect x="360" y="62" width="220" height="14" fill="{ROOD}"/>' + ''.join(f'<path d="M{x-5},69 H{x+5} M{x},64 V74" stroke="#fff" stroke-width="2"/>' for x in range(375, 580, 25))
    s += f'<rect x="360" y="240" width="220" height="14" fill="{BLAUW}"/>' + ''.join(f'<path d="M{x-5},247 H{x+5}" stroke="#fff" stroke-width="2"/>' for x in range(375, 580, 25))
    for x in (380, 560): s += pijl(x, 84, x, 232, VELD, 1.3)
    s += tekst(596, 160, 'E', VELD, 15, 'start') + f'<path d="M596,145 h10" stroke="{VELD}" stroke-width="1.3"/>'
    s += lading(470, 120, True, 13)
    s += pijl(470, 135, 470, 195, KR, 2.4) + tekst(486, 176, 'F = Q · E', KR, 13, 'start')
    s += f'<line x1="430" y1="120" x2="430" y2="240" stroke="{D}" stroke-width="1.6"/>' + tekst(418, 186, 'd', D, 16, 'end')
    s += tekst(470, 278, 'negatieve plaat: E<tspan baseline-shift="sub" font-size="9">pot,E</tspan> = 0', '#475569', 12, w=400)
    return s + '</svg>'
FIG_ANA = ('<figure class="figuur" id="fig-analogie-verticaal">' + analogie() +
           '<figcaption>Analogie tussen het zwaarteveld en een homogeen elektrisch veld. De negatieve plaat speelt de rol van de grond.</figcaption></figure>'
           '<p id="analogie-opmerking"><i>Opmerking.</i> Een homogeen veld tussen twee platen wordt meestal <b>horizontaal</b> getekend. '
           'Hier staat het verticaal, zodat je het makkelijk kan vergelijken met het zwaarteveld.</p>')

# ---------- 3. grafieken onder het homogene veld, met hun formule
def grafieken():
    W = 640; s = f'<svg viewBox="0 0 {W} 430" width="{W}" xmlns="http://www.w3.org/2000/svg" {FONT}><rect width="{W}" height="430" fill="#fff"/>'
    # homogeen veld horizontaal bovenaan, d van links (negatieve plaat) naar rechts
    x0, x1 = 60, 580
    s += f'<rect x="{x0-14}" y="20" width="14" height="110" fill="{BLAUW}"/><rect x="{x1}" y="20" width="14" height="110" fill="{ROOD}"/>'
    for y in (45, 75, 105): s += pijl(x1 - 6, y, x0 + 6, y, VELD, 1.2)
    s += tekst(320, 36, 'E', VELD, 14) + tekst(x0 - 7, 148, 'V = 0', BLAUW, 12) + tekst(x1 + 7, 148, 'V = U', ROOD, 12)
    s += pijl(x0, 140, x0 + 120, 140, D, 1.4) + tekst(x0 + 130, 145, 'd', D, 14, 'start')
    # drie grafieken met dezelfde d-as
    gy = [(170, 'E', 'E = U / d … is constant: E = U/D', '#1d4ed8'), ]
    def as_(y0, h, lab):
        return (f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + h}" stroke="{D}" stroke-width="1.6"/>'
                f'<line x1="{x0}" y1="{y0 + h}" x2="{x1 + 10}" y2="{y0 + h}" stroke="{D}" stroke-width="1.6"/>'
                + tekst(x0 - 8, y0 + 12, lab, D, 14, 'end') + tekst(x1 + 16, y0 + h + 5, 'd', D, 14, 'start'))
    y0, h = 175, 60
    s += as_(y0, h, 'E') + f'<line x1="{x0}" y1="{y0 + 18}" x2="{x1}" y2="{y0 + 18}" stroke="#1d4ed8" stroke-width="2.6"/>'
    s += tekst(x1 - 4, y0 + 40, 'E = U / D: constant', '#1d4ed8', 13, 'end')
    y0 = 255
    s += as_(y0, h, 'V') + f'<line x1="{x0}" y1="{y0 + h}" x2="{x1}" y2="{y0 + 4}" stroke="#7c3aed" stroke-width="2.6"/>'
    s += tekst(x0 + 14, y0 + 16, 'V = E · d: stijgt lineair', '#7c3aed', 13, 'start')
    y0 = 335
    s += (f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + 90}" stroke="{D}" stroke-width="1.6"/>'
          f'<line x1="{x0}" y1="{y0 + 45}" x2="{x1 + 10}" y2="{y0 + 45}" stroke="{D}" stroke-width="1.6"/>'
          + tekst(x0 - 8, y0 + 12, 'E', D, 14, 'end').replace('>E<', '>E<tspan baseline-shift="sub" font-size="10">pot</tspan><')
          + tekst(x1 + 16, y0 + 50, 'd', D, 14, 'start'))
    s += f'<line x1="{x0}" y1="{y0 + 45}" x2="{x1}" y2="{y0 + 6}" stroke="{ROOD}" stroke-width="2.6"/><line x1="{x0}" y1="{y0 + 45}" x2="{x1}" y2="{y0 + 84}" stroke="{BLAUW}" stroke-width="2.6"/>'
    s += tekst(x0 + 14, y0 + 20, 'E', ROOD, 13, 'start').replace('>E<', '>E<tspan baseline-shift="sub" font-size="9">pot,E</tspan> = Q · E · d = Q · V   (+Q: stijgt)<')
    s += tekst(x0 + 14, y0 + 82, '−Q: daalt', BLAUW, 13, 'start')
    return s + '</svg>'
FIG_GRAF = ('<figure class="figuur" id="fig-grafieken-veld">' + grafieken() +
            '<figcaption>Onder het homogene veld: veld, potentiaal en potentiële energie in functie van de afstand d tot de negatieve plaat. Bij elke grafiek staat de formule.</figcaption></figure>')

UDV = ('<p id="u-is-delta-v">De spanning is dus een <b>potentiaalverschil</b>: <i>U</i> = Δ<i>V</i>. '
       'Een voltmeter meet altijd een verschil in potentiaal tussen twee punten.</p>')

# ---------- toepassen
f = R / 'cursus-elektrisch-veld.html'; s = f.read_text(encoding='utf-8')
s = re.sub(r'<figure class="figuur" id="fig-vier-situaties">.*?</figure><p id="vier-situaties-tekst">.*?</p>', '', s, flags=re.S)
a = s.index('3.1.1 Kracht en veld'); k = s.index('<!--/kijk--></div>', a) + len('<!--/kijk--></div>')
s = s[:k] + FIG_VIER + s[k:]
f.write_text(s, encoding='utf-8')

f = R / 'cursus-potentiaal.html'; s = f.read_text(encoding='utf-8')
s = re.sub(r'<p id="analogie-opmerking">.*?</p>', '', s, flags=re.S)
s = re.sub(r'<figure class="figuur"(?: id="fig-analogie-verticaal")?><svg[^>]*>(?:(?!</figure>).)*?Analogie tussen het zwaarteveld en een homogeen elektrisch veld.*?</figure>', lambda m: FIG_ANA, s, count=1, flags=re.S)
s = re.sub(r'<figure class="figuur"(?: id="fig-grafieken-veld")?><svg[^>]*>(?:(?!</figure>).)*?(?:In een homogeen veld, in functie van de afstand d|Onder het homogene veld: veld, potentiaal).*?</figure>', lambda m: FIG_GRAF, s, count=1, flags=re.S)
s = re.sub(r'<p id="u-is-delta-v">.*?</p>', '', s, flags=re.S)
k = s.index('<div class="vgl"><span class="f"><i>U</i><sub>AB</sub> = <i>V</i><sub>A</sub> − <i>V</i><sub>B</sub></span></div>') + len('<div class="vgl"><span class="f"><i>U</i><sub>AB</sub> = <i>V</i><sub>A</sub> − <i>V</i><sub>B</sub></span></div>')
s = s[:k] + UDV + s[k:]
f.write_text(s, encoding='utf-8')
print('veld_extra klaar')
