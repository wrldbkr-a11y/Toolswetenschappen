"""Cursus natuurwetenschappen eerste graad (in ontwerp) -> in-ontwerp.html

De inhoud staat NIET leesbaar in deze (openbare) repo. Ze zit versleuteld in bron.enc.
  python3 graad1.py open <map>    zet de bronbestanden in <map> (buiten de repo!)
  python3 graad1.py bouw <map>    bouwt in-ontwerp.html en vernieuwt bron.enc
Het wachtwoord komt uit de omgevingsvariabele GRAAD1_WW. Schrijf het nooit in de repo.
Bronbestanden: fig.py (tekeningen), jaar1.py, jaar2.py (inhoud), opmaak.py (stramien).
"""
import os, sys, json, base64, hashlib, pathlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
HIER = pathlib.Path(__file__).resolve().parent; REPO = HIER.parents[1]; N = 600_000
BESTANDEN = ['fig.py', 'jaar1.py', 'jaar2.py', 'opmaak.py']
sleutel = lambda ww, z: hashlib.pbkdf2_hmac('sha256', ww.encode(), z, N, 32)
def dicht(ww, tekst):
    z, iv = os.urandom(16), os.urandom(12)
    return base64.b64encode(z + iv + AESGCM(sleutel(ww, z)).encrypt(iv, tekst.encode(), None)).decode()
def open_(ww, b):
    b = base64.b64decode(b); return AESGCM(sleutel(ww, b[:16])).decrypt(b[16:28], b[28:], None).decode()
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
        p = (HIER/'slot.html').read_text().replace('@@DATA@@', dicht(ww, opmaak.html())).replace('@@N@@', str(N))
        (REPO/'in-ontwerp.html').write_text(p); print('in-ontwerp.html', len(p)//1024, 'KB')
