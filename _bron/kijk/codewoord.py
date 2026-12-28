"""Codewoord per hoofdstuk: de oplossingen van de oefeningen openen met een woord dat de leerkracht geeft.

- Leerstof, opgaven en de antwoorden van Test jezelf en de denkvragen staan altijd open (achter een klik).
- Alleen de oplossingen (opl_…) vragen het codewoord. Eén keer typen, daarna onthoudt het toestel het.
- VRIJGAVE blijft werken: een oplossing op true is open zonder codewoord. ?leerkracht toont alles.
- De woorden zelf staan NOOIT in deze repo (alleen de Excel Codewoorden_oplossingen bij de leerkracht).
  Hier staat enkel een hash: codewoord_hash.json (sleutel = pagina, of pagina#hoofdstuknummer).
- Meerdere hoofdstukken met een eigen codewoord op één pagina: GROEP zegt welke oefening bij welk hoofdstuk hoort.
  Wat nergens staat (gemengde reeks), hoort bij het laatste hoofdstuk van de pagina.
Idempotent. Draai na de cursusbouw.
"""
import json, os, re
HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HIER))
HASH = json.load(open(os.path.join(HIER, 'codewoord_hash.json')))


def _r(a, b, *x): return [str(n) for n in range(a, b + 1)] + list(x)


# pagina: [(hoofdstuknummer, naam, sectie van de oefeningen of lijst met oefennummers)]; het laatste is ook de rest
GROEP = {
    'cursus-krachten-beweging': [
        (2, 'Krachten', _r(1, 15, 'E1', 'E2', 'W1', 'W2', 'R1', 'U1', 'U2', 'U3')),
        (3, 'Kracht en beweging', None)],
    'cursus-zwaartekracht-wrijving-veer': [
        (1, 'Rekenen in de fysica', _r(1, 10, 'W1', 'W2', 'R1')),
        (4, 'Zwaartekracht', _r(11, 19, 'W3', 'W4', 'R2', 'N1', 'N2')),
        (5, 'Wrijvingskracht', _r(20, 26, 'W5', 'W6', 'R3', 'N3', 'N4', 'U1', 'U2')),
        (6, 'Veerkracht', None)],
    'cursus-krachten-3aso': [
        (1, 'Rekenen in de fysica', 'oefeningen_d1'), (2, 'Krachten', 'oefeningen_d3'),
        (3, 'Kracht en beweging', 'oefeningen_d6'), (4, 'Zwaartekracht', 'oefeningen_d9'), (5, 'Veerkracht', None)],
    'cursus-snelheid-3aso': [
        (1, 'Basisbegrippen van een beweging', 'oefeningen_d2'), (2, 'Snelheid', None)],
}

OUD_OPEN = 'const open = id => LK || VRIJGAVE[id] === true;'
NIEUW_ZIN = 'De oplossingen openen met het codewoord dat je van je leerkracht krijgt.'
VERVANG = [
    ('De oplossingen verschijnen hier nadat we de oefeningen in de les besproken hebben.', NIEUW_ZIN),
    ('De oplossingen verschijnen hier nadat we ze in de les besproken hebben.', NIEUW_ZIN),
    ('De oplossingen staan online, zodra ze in de les besproken zijn.', 'De oplossingen staan online. Ze openen met het codewoord dat je van je leerkracht krijgt.'),
    ('De oplossingen komen online, nadat je leerkracht ze in de les besproken heeft.', 'De oplossingen staan online. Ze openen met het codewoord dat je van je leerkracht krijgt.'),
]
SLOT = re.compile(r"""onder\.innerHTML='<span class="slotje">(?:🔒 )?(?:De oplossing verschijnt nadat we de oefening besproken hebben\.|De oplossing opent met het <a href="#codewoord">codewoord</a>\.)</span>';""")
SLOT_NIEUW = 'onder.innerHTML=cwSlot(id);'

JS = r'''/*codewoord*/
const CW = @D@;
CW.forEach(g => { g.ok = false; try{ g.ok = localStorage.getItem('codewoord:'+g.k) === g.h; }catch(e){} });
const cwVan = id => CW.find(g => g.ids.includes(id)) || CW[CW.length-1];
const cwSlot = id => { const g = cwVan(id); return '<span class="slotje">🔒 De oplossing opent met het <a href="#'+(g.doel||'codewoord')+'">codewoord</a>'+(g.n ? ' van hoofdstuk '+g.n : '')+'.</span>'; };
const open = id => LK || VRIJGAVE[id] === true || !/^opl_/.test(id) || cwVan(id).ok;
(function(){
  const st = document.createElement('style');
  st.textContent = '.codewoord{border:1px solid var(--line);border-radius:10px;background:#fff;padding:12px 16px;margin:14px 0;font-size:15px;scroll-margin-top:80px}.codewoord label{font-weight:700;display:block;margin-bottom:6px}.codewoord input{font:inherit;font-size:16px;width:12em;max-width:100%;padding:7px 10px;border:1.5px solid #64748b;border-radius:8px;margin:0 8px 6px 0}.codewoord p{margin:6px 0 0}@media print{.codewoord{display:none}}';
  document.head.appendChild(st);
  document.querySelectorAll('section[id^="oefeningen"]').forEach((sec, i) => {
    const eerste = sec.querySelector('.oef[data-vrij]'); if(!eerste) return;
    const hier = CW.filter(g => [...sec.querySelectorAll('.oef[data-vrij]')].some(o => cwVan(o.dataset.vrij) === g));
    const v = document.createElement('form'), dicht = hier.filter(g => !g.ok), los = hier.filter(g => g.ok);
    v.className = 'codewoord'; v.id = i ? 'codewoord'+(i+1) : 'codewoord'; v.noValidate = true;
    hier.forEach(g => { if(!g.doel) g.doel = v.id; });
    const naam = g => g.n ? g.n+' '+g.t : '', wie = dicht.length === 1 && dicht[0].n ? ' van hoofdstuk '+naam(dicht[0]) : dicht.length > 1 ? ' van je hoofdstuk' : '';
    const klaar = '🔓 '+(hier.length > 1 ? 'Open: '+los.map(naam).join(', ')+'.' : 'De oplossingen zijn open.')+' Maak de oefening eerst zelf. Kijk daarna pas naar de oplossing.';
    v.innerHTML = LK ? 'Leerlingen zien hier een vakje voor het codewoord. De codewoorden staan in de Excel <b>Codewoorden_oplossingen</b>.'
      : (los.length ? '<div'+(dicht.length ? ' style="margin-bottom:10px"' : '')+'>'+klaar+'</div>' : '') + (dicht.length ?
        '<label for="cw-in'+i+'">🔒 Typ het codewoord'+wie+' om de oplossingen te openen</label><input id="cw-in'+i+'" type="text" autocomplete="off" autocapitalize="none" spellcheck="false"><button class="knop">Open</button><p role="status">Je krijgt het codewoord van je leerkracht.</p>' : '');
    const kop = eerste.previousElementSibling;
    eerste.parentNode.insertBefore(v, kop && kop.tagName === 'H3' ? kop : eerste);
    v.onsubmit = async e => {
      e.preventDefault();
      const w = v.querySelector('input').value.toLowerCase().replace(/\s+/g,''), m = v.querySelector('[role=status]');
      if(!w){ m.textContent = 'Typ eerst het codewoord.'; return; }
      const enc = new TextEncoder(), k = await crypto.subtle.importKey('raw', enc.encode(w), 'PBKDF2', false, ['deriveBits']);
      for(const g of CW){
        const b = await crypto.subtle.deriveBits({name:'PBKDF2', hash:'SHA-256', salt:enc.encode('leerplek|'+g.k), iterations:200000}, k, 256);
        if([...new Uint8Array(b)].map(x => x.toString(16).padStart(2,'0')).join('') !== g.h) continue;
        try{ localStorage.setItem('codewoord:'+g.k, g.h); }catch(e){ m.textContent = 'Het codewoord klopt, maar je browser mag niets bewaren. Open de pagina in een gewoon venster.'; return; }
        history.replaceState(null, '', location.pathname + location.search + '#' + (g.doel || v.id)); location.reload(); return;
      }
      m.textContent = 'Dit codewoord klopt niet. Kijk na: elke letter en de twee cijfers. Is het van dit hoofdstuk?';
    };
  });
})();
/*/codewoord*/'''

SECTIE = r'<section[^>]*?id="%s".*?</section>'


def groepen(p, s):
    if p not in GROEP:
        return [dict(k=p, h=HASH[p], ids=[])]
    uit = []
    for nr, naam, wat in GROEP[p]:
        if wat is None: ids = []
        elif isinstance(wat, str):
            ids = re.findall(r'data-vrij="(opl_[^"]*)"', re.search(SECTIE % wat, s, re.S)[0])
        else:
            m = {a: b for b, a in re.findall(r'data-vrij="(opl_[^"]*)">\s*<div class="titel"><span class="nr">([^<]*)', s)}
            ids = [m[n] for n in wat]
        assert len(ids) == len(set(ids)), (p, nr)
        uit.append(dict(k=f'{p}#{nr}', h=HASH[f'{p}#{nr}'], n=nr, t=naam, ids=ids))
    return uit


def main():
    paginas = sorted({k.split('#')[0] for k in HASH})
    for p in paginas:
        f = os.path.join(ROOT, p + '.html'); s = open(f, encoding='utf-8').read()
        blok = JS.replace('@D@', json.dumps(groepen(p, s), ensure_ascii=False))
        if '/*codewoord*/' in s:
            s = re.sub(r'/\*codewoord\*/.*?/\*/codewoord\*/', lambda m: blok, s, flags=re.S)
        else:
            assert s.count(OUD_OPEN) == 1, p
            s = s.replace(OUD_OPEN, blok)
        if SLOT_NIEUW not in s:
            assert len(SLOT.findall(s)) == 1, p
            s = SLOT.sub(SLOT_NIEUW, s)
        for a, b in VERVANG: s = s.replace(a, b)
        assert NIEUW_ZIN in s, p
        open(f, 'w', encoding='utf-8').write(s)
    f = os.path.join(ROOT, 'zo-werkt-de-cursus.html'); s = open(f, encoding='utf-8').read()
    for a, b in VERVANG: s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)
    print('codewoord op', len(paginas), "pagina's")


if __name__ == '__main__':
    main()
