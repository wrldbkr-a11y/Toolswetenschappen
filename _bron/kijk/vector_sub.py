"""Vectornamen in figuren: de index als echte subscript (F<sub>z</sub>, F<sub>N</sub> …), zoals overal in de cursus.
Alleen labels die uit een krachtsymbool bestaan (bv. "Fz", "Fa"). Niet in chemie en optica (F = brandpunt, Fe = ijzer). Idempotent."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
ZONDER = ('cursus-chemie', 'cursus-lenzen', 'cursus-weerkaatsing', 'cursus-lichtbreking', 'cursus-zien-door-licht')
GEEN = {'Fe', 'Fl', 'Fm', 'Fr'}   # elementen; Fr alleen in chemie (daar slaan we toch over)
LBL = re.compile(r'(<text\b([^>]*)>)F([A-Za-z0-9]{1,3})(</text>)')
n = 0
for f in sorted(R.glob('cursus-*.html')):
    if f.name.startswith(ZONDER): continue
    s = f.read_text(encoding='utf-8')
    def sub(m):
        global n
        fs = float((re.search(r'font-size="([\d.]+)"', m.group(2)) or [0, 14])[1])
        n += 1
        return f'{m.group(1)}F<tspan baseline-shift="sub" font-size="{round(fs * 0.72)}">{m.group(3)}</tspan>{m.group(4)}'
    s2 = LBL.sub(sub, s)
    if s2 != s: f.write_text(s2, encoding='utf-8')
print('vectornamen met subscript:', n)
