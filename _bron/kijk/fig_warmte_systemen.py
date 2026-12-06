"""Figuren 4NW: geleiding en straling (Warmte, deel 3) en drie soorten systemen (Energie in systemen, deel 1).
Warmte = drie kleine horizontale golflijntjes (afspraak). Voegt de figuren in de cursus in (idempotent via id)."""
import re, math, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
F = 'font-family="Atkinson Hyperlegible,sans-serif"'
INK, RD, BL = '#1D2A36', '#dc2626', '#2563eb'
def t(x, y, s, k=INK, a='middle', fs=14, w=700): return f'<text x="{x}" y="{y}" fill="{k}" font-size="{fs}" font-weight="{w}" text-anchor="{a}" {F}>{s}</text>'
def warmte(x, y, k=RD, s=1.0):   # drie kleine horizontale golflijntjes
    o = ''
    for j in range(3):
        yy = y + j*7*s
        o += f'<path d="M{x},{yy} q{4*s},{-4*s} {8*s},0 t{8*s},0 t{8*s},0" fill="none" stroke="{k}" stroke-width="2" stroke-linecap="round"/>'
    return o
def vlam(x, y):
    return (f'<path d="M{x},{y} c-18,-10 -16,-34 0,-56 c4,16 16,18 14,34 c-2,14 -8,20 -14,22z" fill="#f97316"/>'
            f'<path d="M{x},{y} c-8,-6 -8,-20 0,-32 c3,10 9,12 7,20 c-1,8 -4,10 -7,12z" fill="#fde047"/>')
# --- geleiding en straling ---
o = [f'<svg viewBox="0 0 680 250" width="640" xmlns="http://www.w3.org/2000/svg"><rect width="680" height="250" fill="#fff"/>']
o.append(t(170, 22, 'geleiding', fs=16))
o.append('<rect x="40" y="98" width="270" height="34" rx="4" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>')
for i in range(9):
    x = 56 + i*31; f = 1 - i/8
    kl = f'rgb({int(220*f+37*(1-f))},{int(38*f+99*(1-f))},{int(38*f+235*(1-f))})'
    o.append(f'<circle cx="{x}" cy="115" r="9" fill="{kl}"/>')
    a = 6*f + 1
    if f > .2: o.append(f'<path d="M{x-12},{115-a} q-3,{a} 0,{2*a} M{x+12},{115-a} q3,{a} 0,{2*a}" fill="none" stroke="#64748b" stroke-width="1.3"/>')
o.append(vlam(60, 178))
o.append(warmte(120, 150) + warmte(195, 150, '#b45309', .8))
o.append(f'<path d="M110,195 H250" stroke="{INK}" stroke-width="2"/><path d="M250,195 l-10,-5 v10z" fill="{INK}"/>')
o.append(t(180, 216, 'de deeltjes botsen en geven energie door', fs=12, w=400) + t(180, 232, 'ze blijven op hun plaats', fs=12, w=400))
o.append(t(56, 90, 'warm', RD, fs=12) + t(304, 90, 'koud', BL, fs=12))
# straling
o.append(t(510, 22, 'straling', fs=16))
o.append(f'<circle cx="400" cy="115" r="30" fill="#fde047" stroke="#eab308" stroke-width="2"/>')
for k in range(12):
    a = 2*math.pi*k/12; o.append(f'<path d="M{400+36*math.cos(a):.1f},{115+36*math.sin(a):.1f} L{400+46*math.cos(a):.1f},{115+46*math.sin(a):.1f}" stroke="#eab308" stroke-width="3" stroke-linecap="round"/>')
for dy in (-28, 0, 28):
    d = f'M455,{115+dy} ' + ' '.join(f'q6,-7 12,0 t12,0' for _ in range(1)) + ' t12,0 t12,0 t12,0 t12,0 t12,0 t12,0'
    o.append(f'<path d="{d}" fill="none" stroke="#f59e0b" stroke-width="2.4"/><path d="M563,{115+dy} l-10,-5 v10z" fill="#f59e0b"/>')
o.append('<rect x="580" y="78" width="70" height="74" rx="6" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>' + t(615, 170, 'steen', fs=12, w=400))
o.append(warmte(603, 92))
o.append(t(510, 216, 'energie gaat over als straling', fs=12, w=400) + t(510, 232, 'ook door vacuüm, zonder deeltjes', fs=12, w=400))
o.append('</svg>')
FIG_GS = '<figure class="figuur" id="fig-geleiding-straling">' + ''.join(o) + '<figcaption>Links: geleiding in een metalen staaf. Rechts: straling van de zon naar een steen. De golflijntjes stellen warmte voor.</figcaption></figure>'
# --- drie systemen ---
o = [f'<svg viewBox="0 0 680 280" width="640" xmlns="http://www.w3.org/2000/svg"><rect width="680" height="280" fill="#fff"/>']
def pot(x, deksel):
    s = f'<path d="M{x-60},90 V170 Q{x-60},190 {x-40},190 H{x+40} Q{x+60},190 {x+60},170 V90" fill="#e0f2fe" stroke="#475569" stroke-width="3"/>'
    s += f'<path d="M{x-58},110 H{x+58}" stroke="#93c5fd" stroke-width="2"/>'
    if deksel: s += f'<rect x="{x-66}" y="80" width="132" height="10" rx="3" fill="#64748b"/><rect x="{x-10}" y="70" width="20" height="10" rx="3" fill="#64748b"/>'
    return s
for i, (x, naam, deksel) in enumerate([(110, 'open systeem', False), (340, 'gesloten systeem', True)]):
    o.append(t(x, 24, naam, fs=15)); o.append(pot(x, deksel))
    o.append(warmte(x + 70, 140) + t(x + 84, 178, 'warmte', RD, fs=12, w=400))
    o.append(vlam(x - 10, 250) + vlam(x + 14, 248))
    if not deksel:
        for k in (-20, 8):
            o.append(f'<path d="M{x+k},70 c-8,-10 8,-16 0,-26 c-6,-8 4,-14 0,-20" fill="none" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>')
        o.append(t(x + 46, 52, 'waterdamp', '#475569', 'start', 12, 400))
# geïsoleerd: thermosfles
x = 570
o.append(t(x, 24, 'geïsoleerd systeem', fs=15))
o.append(f'<rect x="{x-44}" y="66" width="88" height="140" rx="16" fill="#cbd5e1" stroke="#475569" stroke-width="3"/>')
o.append(f'<rect x="{x-32}" y="78" width="64" height="116" rx="10" fill="#e0f2fe" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/>')
o.append(f'<rect x="{x-24}" y="50" width="48" height="18" rx="4" fill="#64748b"/>')
o.append(t(x, 228, 'thermosfles: niets erin of eruit', fs=12, w=400))
o.append(t(110, 272, 'energie én materie', fs=12, w=400) + t(340, 272, 'enkel energie', fs=12, w=400))
o.append('</svg>')
FIG_SYS = '<figure class="figuur" id="fig-systemen">' + ''.join(o) + '<figcaption>Een open systeem wisselt energie en materie uit, een gesloten systeem alleen energie, een geïsoleerd systeem niets.</figcaption></figure>'
def zet(f, figid, fig, na):
    p = R / f; s = p.read_text(encoding='utf-8')
    s = re.sub(r'<figure class="figuur" id="%s">.*?</figure>' % figid, '', s, flags=re.S)
    i = s.index(na) + len(na); s = s[:i] + fig + s[i:]; p.write_text(s, encoding='utf-8'); print(f, figid)
ANKER_SYS = ' thermosfles die goed dicht is</td></tr></table>'
if __name__ == '__main__':
    h = (R / 'cursus-warmte.html').read_text(encoding='utf-8')
    zet('cursus-warmte.html', 'fig-geleiding-straling', FIG_GS, 'de zon, een vuurtje, een warmtelamp</td></tr></table>')
    zet('cursus-energie-systemen.html', 'fig-systemen', FIG_SYS, ANKER_SYS)
    open('/home/claude/fix/ws.html', 'w').write('<body style="margin:0">' + FIG_GS + FIG_SYS + '</body>')
