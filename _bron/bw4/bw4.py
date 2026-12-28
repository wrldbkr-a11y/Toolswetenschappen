"""Cursus natuurwetenschappen 4BW (Word, volledig jaar; leerplan II-Nat-d). Alleen de bron, versleuteld: er staat niets van online.

Zelfde code als de eerste graad (omgevingsvariabele GRAAD1_WW). De inhoud staat NIET leesbaar in deze (openbare) repo.
  python3 bw4.py open <map>      zet de bronbestanden in <map> (buiten de repo!)
  python3 bw4.py bewaar <map>    vernieuwt bron.enc met de bestanden uit <map>
Bouwen: python3 <map>/jaar4bw.py  -> Cursus_Natuurwetenschappen_4BW_volledig_jaar(.docx|_leerkracht.docx) in /home/claude/word
Vooraf ook openen: _bron/bw3 in /home/claude/bw, _bron/maw in /home/claude/maw en _bron/chemie_nw in /home/claude/chem (de cursus hergebruikt er delen en figuren van).
"""
import os, sys, json, pathlib
HIER = pathlib.Path(__file__).resolve().parent; REPO = HIER.parents[1]
sys.path.insert(0, str(HIER.parent/'graad1')); from graad1 import dicht, open_
BESTANDEN = ['lib4.py', 'jaren4.py', 'jaar4bw.py'] + [f'b{n:02d}.py' for n in range(1, 12)]
if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[1] not in ('open', 'bewaar'): sys.exit(__doc__)
    ww = os.environ.get('GRAAD1_WW') or sys.exit('Zet eerst GRAAD1_WW.')
    m = pathlib.Path(sys.argv[2]).resolve()
    if REPO == m or REPO in m.parents: sys.exit('Kies een map buiten de repo: die is openbaar.')
    if sys.argv[1] == 'open':
        m.mkdir(parents=True, exist_ok=True)
        for n, t in json.loads(open_(ww, (HIER/'bron.enc').read_text())).items(): (m/n).write_text(t)
        print('Bron staat in', m)
    else:
        (HIER/'bron.enc').write_text(dicht(ww, json.dumps({n: (m/n).read_text() for n in BESTANDEN})))
        print('bron.enc vernieuwd,', len(BESTANDEN), 'bestanden')
