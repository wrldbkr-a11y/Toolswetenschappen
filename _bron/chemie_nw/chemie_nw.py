"""Cursus chemie 3NW en 4NW (in ontwerp) -> in-ontwerp-chemie.html

Zelfde slot en zelfde code als de eerste graad (_bron/graad1/slot.html, omgevingsvariabele GRAAD1_WW).
De inhoud staat NIET leesbaar in deze (openbare) repo, maar versleuteld in bron.enc.
  python3 chemie_nw.py open <map>    zet de bronbestanden in <map> (buiten de repo!)
  python3 chemie_nw.py bouw <map>    controleert, bouwt in-ontwerp-chemie.html en vernieuwt bron.enc
Bronbestanden: basis.py (hulpjes en figuren), jaar3.py, jaar4.py, gemengd.py (inhoud), nieuw.py (nieuwe situaties), extra_oef.py (extra voor wie klaar is), opmaak.py (stramien), controle.py.
Voor Word: extra3.py en extra4.py (kort opgefrist, basis, wisbordvragen), chemlib.py, jaarchem.py (bouwt leerling- en leerkrachtversie: python3 jaarchem.py 3 of 4), pse4.py (PSE met relatieve atoommassa).
"""
import os, sys, json, pathlib
HIER = pathlib.Path(__file__).resolve().parent; REPO = HIER.parents[1]
sys.path.insert(0, str(HIER.parent/'graad1')); from graad1 import dicht, open_, N
BESTANDEN = ['basis.py', 'jaar3.py', 'jaar4.py', 'gemengd.py', 'nieuw.py', 'extra_oef.py', 'opmaak.py', 'controle.py', 'extra3.py', 'extra4.py', 'chemlib.py', 'jaarchem.py', 'pse4.py']
if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[1] not in ('open', 'bouw'): sys.exit(__doc__)
    ww = os.environ.get('GRAAD1_WW') or sys.exit('Zet eerst GRAAD1_WW.')
    m = pathlib.Path(sys.argv[2]).resolve()
    if REPO == m or REPO in m.parents: sys.exit('Kies een map buiten de repo: die is openbaar.')
    if sys.argv[1] == 'open':
        m.mkdir(parents=True, exist_ok=True)
        for n, t in json.loads(open_(ww, (HIER/'bron.enc').read_text())).items(): (m/n).write_text(t)
        print('Bron staat in', m)
    else:
        sys.path.insert(0, str(m)); import opmaak
        (HIER/'bron.enc').write_text(dicht(ww, json.dumps({n: (m/n).read_text() for n in BESTANDEN})))
        p = (HIER.parent/'graad1'/'slot.html').read_text().replace('@@DATA@@', dicht(ww, opmaak.html())).replace('@@N@@', str(N))
        (REPO/'in-ontwerp-chemie.html').write_text(p); print('in-ontwerp-chemie.html', len(p)//1024, 'KB')
