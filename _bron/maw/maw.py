"""Cursussen natuurwetenschappen 3MAW en 4MAW (Word, volledig jaar; leerplan II-Nat-da). Alleen de bron, versleuteld: er staat niets van online.

Zelfde code als de eerste graad (omgevingsvariabele GRAAD1_WW). De inhoud staat NIET leesbaar in deze (openbare) repo.
  python3 maw.py open <map>      zet de bronbestanden in <map> (buiten de repo!)
  python3 maw.py bewaar <map>    vernieuwt bron.enc met de bestanden uit <map>
Bouwen: python3 <map>/jaarmaw.py [3|4]  -> Cursus_Natuurwetenschappen_3MAW|4MAW_volledig_jaar(.docx|_leerkracht.docx) in /home/claude/word
"""
import os, sys, json, pathlib
HIER = pathlib.Path(__file__).resolve().parent; REPO = HIER.parents[1]
sys.path.insert(0, str(HIER.parent/'graad1')); from graad1 import dicht, open_
BESTANDEN = ['bwlib.py', 'lib.py'] + [f'm3{n}.py' for n in range(1, 9)] + [f'm4{n}.py' for n in range(1, 6)] + ['jaarmaw.py']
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
