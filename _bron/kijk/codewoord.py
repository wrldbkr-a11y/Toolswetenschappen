"""Codewoord per hoofdstuk: de oplossingen van de oefeningen openen met een woord dat de leerkracht geeft.

- Leerstof, opgaven en de antwoorden van Test jezelf en de denkvragen staan altijd open (achter een klik).
- Alleen de oplossingen (opl_…) vragen het codewoord. Eén keer typen, daarna onthoudt het toestel het.
- VRIJGAVE blijft werken: een oplossing op true is open zonder codewoord. ?leerkracht toont alles.
- De woorden zelf staan NOOIT in deze repo (alleen de Excel Codewoorden_oplossingen bij de leerkracht).
  Hier staat enkel een hash: codewoord_hash.json (sleutel = pagina, of pagina#hoofdstuknummer).
- Proef: alleen de pagina's in PROEF. Pagina's met een reeks per hoofdstuk (# in de sleutel) zijn nog niet gemaakt.
Idempotent. Draai na de cursusbouw.
"""
import json, os, re
HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HIER))
PROEF = ['cursus-snelheid']
HASH = json.load(open(os.path.join(HIER, 'codewoord_hash.json')))

OUD_OPEN = 'const open = id => LK || VRIJGAVE[id] === true;'
OUD_ZIN = 'De oplossingen verschijnen hier nadat we de oefeningen in de les besproken hebben.'
NIEUW_ZIN = 'De oplossingen openen met het codewoord dat je van je leerkracht krijgt.'
OUD_SLOT = '🔒 De oplossing verschijnt nadat we de oefening besproken hebben.'
NIEUW_SLOT = '🔒 De oplossing opent met het <a href="#codewoord">codewoord</a>.'

JS = '''/*codewoord*/
const CW = {sleutel:'@K@', hash:'@H@'};
let cwOk = false; try{ cwOk = localStorage.getItem('codewoord:'+CW.sleutel) === CW.hash; }catch(e){}
const open = id => LK || VRIJGAVE[id] === true || !/^opl_/.test(id) || cwOk;
(function(){
  const sec = document.getElementById('oefeningen'), v = document.createElement('form');
  v.id = 'codewoord'; v.noValidate = true;
  v.innerHTML = '<style>#codewoord{border:1px solid var(--line);border-radius:10px;background:#fff;padding:12px 16px;margin:14px 0;font-size:15px;scroll-margin-top:80px}#codewoord label{font-weight:700;display:block;margin-bottom:6px}#codewoord input{font:inherit;font-size:16px;width:12em;max-width:100%;padding:7px 10px;border:1.5px solid #64748b;border-radius:8px;margin:0 8px 6px 0}#codewoord p{margin:6px 0 0}@media print{#codewoord{display:none}}</style>' +
    (LK ? 'Leerlingen zien hier een vakje voor het codewoord. De codewoorden staan in de Excel <b>Codewoorden_oplossingen</b>.'
     : cwOk ? '🔓 De oplossingen zijn open. Maak de oefening eerst zelf. Kijk daarna pas naar de oplossing.'
     : '<label for="cw-in">🔒 Typ het codewoord om de oplossingen te openen</label><input id="cw-in" type="text" autocomplete="off" autocapitalize="none" spellcheck="false"><button class="knop">Open</button><p role="status" id="cw-m">Je krijgt het codewoord van je leerkracht.</p>');
  sec.insertBefore(v, sec.querySelector('.oef'));
  v.onsubmit = async e => {
    e.preventDefault();
    const w = v.querySelector('input').value.toLowerCase().replace(/\\s+/g,''), m = v.querySelector('#cw-m');
    if(!w){ m.textContent = 'Typ eerst het codewoord.'; return; }
    const enc = new TextEncoder(), k = await crypto.subtle.importKey('raw', enc.encode(w), 'PBKDF2', false, ['deriveBits']);
    const b = await crypto.subtle.deriveBits({name:'PBKDF2', hash:'SHA-256', salt:enc.encode('leerplek|'+CW.sleutel), iterations:200000}, k, 256);
    const h = [...new Uint8Array(b)].map(x => x.toString(16).padStart(2,'0')).join('');
    if(h !== CW.hash){ m.textContent = 'Dit codewoord klopt niet. Kijk na: elke letter en de twee cijfers. Is het van dit hoofdstuk?'; return; }
    try{ localStorage.setItem('codewoord:'+CW.sleutel, h); }catch(e){ m.textContent = 'Het codewoord klopt, maar je browser mag niets bewaren. Open de pagina in een gewoon venster.'; return; }
    history.replaceState(null, '', location.pathname + location.search + '#codewoord'); location.reload();
  };
})();
/*/codewoord*/'''


def main():
    for p in PROEF:
        f = os.path.join(ROOT, p + '.html'); s = open(f, encoding='utf-8').read()
        blok = JS.replace('@K@', p).replace('@H@', HASH[p])
        if '/*codewoord*/' in s:
            s = re.sub(r'/\*codewoord\*/.*?/\*/codewoord\*/', lambda m: blok, s, flags=re.S)
        else:
            assert s.count(OUD_OPEN) == 1, p
            s = s.replace(OUD_OPEN, blok)
        for a, b in ((OUD_ZIN, NIEUW_ZIN), (OUD_SLOT, NIEUW_SLOT)):
            assert a in s or b in s, (p, a); s = s.replace(a, b)
        open(f, 'w', encoding='utf-8').write(s); print('codewoord op', p)


if __name__ == '__main__':
    main()
