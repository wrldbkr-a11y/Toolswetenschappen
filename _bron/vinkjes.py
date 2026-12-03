#!/usr/bin/env python3
"""Maakt de lesdoelen in alle tools en cursussen afvinkbaar: een vierkantje met een klikbaar vinkje.

Werkt op lijsten  .doel ul > li  (lessites),  ul.doelen > li  (cursussen en 3ASO-fysica).
De vinkjes worden per pagina in de browser bewaard (localStorage). Afgedrukt blijft het vierkantje leeg.

    python3 _bron/vinkjes.py        (vanuit de map van de repo; veilig om opnieuw te draaien)

De bouwscripts roepen voeg_toe() zelf aan, dus na het bouwen hoef je dit niet apart te draaien.
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
ROOT = pathlib.Path(__file__).resolve().parents[1]
BEGIN, EINDE = '<!--vinkjes-->', '<!--/vinkjes-->'

BLOK = BEGIN + r'''
<style>
.doel ul:has(.vk-li),ul.doelen:has(.vk-li){list-style:none;padding-left:0}
.vk-li{display:flex;gap:10px;align-items:flex-start;cursor:pointer;margin:4px 0;list-style:none}
.vk{flex:none;width:22px;height:22px;margin-top:1px;border:2px solid #64748b;border-radius:5px;background:#fff;display:inline-grid;place-items:center;cursor:pointer;padding:0}
.vk:focus-visible{outline:3px solid #60a5fa;outline-offset:2px}
.vk.aan{background:#16a34a;border-color:#16a34a}
.vk.aan::after{content:"";width:6px;height:11px;border:solid #fff;border-width:0 3px 3px 0;transform:translateY(-1px) rotate(45deg)}
.vk-li.aan .vk-t{color:#15803d}
@media print{.vk{background:#fff!important;border-color:#000!important}.vk.aan::after{border-color:#000}}
.doel-knop{display:flex;align-items:center;flex-wrap:wrap;gap:8px 10px;width:100%;background:none;border:0;padding:0;margin:0;font:inherit;color:inherit;cursor:pointer;text-align:left}
.doel-knop .eyebrow{margin:0}
.doel-pijl{flex:none;display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:#2F6FB0;color:#fff;font-size:12px;transition:transform .2s}
.doel.open .doel-pijl{transform:rotate(90deg)}
.doel-hint{font-size:13px;opacity:.75}
.doel.open .doel-hint{display:none}
.doel-tel{font-size:13px;font-weight:700;color:#15803d}
.doel.open > ul{margin-top:8px}
@media print{.doel > ul[hidden]{display:block!important}.doel-hint{display:none}}
</style>
<script>
(function(){
  var K='vinkjes:'+location.pathname.split('/').pop();
  var st={}; try{st=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
  function bewaar(){try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}}
  var lis=document.querySelectorAll('.doel ul > li, ul.doelen > li');
  [].forEach.call(lis,function(li,i){
    if(li.querySelector('.vk')) return;
    var b=document.createElement('button'); b.type='button'; b.className='vk'; b.setAttribute('role','checkbox');
    b.setAttribute('aria-label','Ik kan dit');
    var t=document.createElement('span'); t.className='vk-t';
    while(li.firstChild) t.appendChild(li.firstChild);
    li.appendChild(b); li.appendChild(t); li.classList.add('vk-li');
    function zet(a){ st[i]=a; b.classList.toggle('aan',a); li.classList.toggle('aan',a); b.setAttribute('aria-checked',a?'true':'false'); }
    zet(!!st[i]);
    li.addEventListener('click',function(e){ if(e.target.closest('a')) return; zet(!st[i]); bewaar(); tel(); });
  });
  /* lessites: lesdoelen standaard dicht, met een duidelijke knop om te openen */
  var dozen=[];
  [].forEach.call(document.querySelectorAll('div.doel'),function(d){
    var kop=d.querySelector(':scope > .eyebrow'), ul=d.querySelector(':scope > ul');
    if(!kop||!ul||d.querySelector('.doel-knop')) return;
    var knop=document.createElement('button'); knop.type='button'; knop.className='doel-knop'; knop.setAttribute('aria-expanded','false');
    var pijl=document.createElement('span'); pijl.className='doel-pijl'; pijl.textContent='\u25B6';
    var hint=document.createElement('span'); hint.className='doel-hint'; hint.textContent='klik om te openen en af te vinken';
    var t=document.createElement('span'); t.className='doel-tel';
    d.insertBefore(knop,kop); knop.appendChild(pijl); knop.appendChild(kop); knop.appendChild(t); knop.appendChild(hint);
    ul.hidden=true;
    knop.addEventListener('click',function(){ var open=ul.hidden; ul.hidden=!open; d.classList.toggle('open',open); knop.setAttribute('aria-expanded',open?'true':'false'); });
    dozen.push([ul,t]);
  });
  function tel(){ dozen.forEach(function(x){ var n=x[0].querySelectorAll('li').length, a=x[0].querySelectorAll('li.aan').length; x[1].textContent=a? a+' van '+n+' kan ik':''; }); }
  tel();
})();
</script>
''' + EINDE + '\n'

def heeft_doelen(s):
    return 'class="doel"' in s or 'class="doelen"' in s

# tools met de vaste soorten vakken (Ken dit / Let op / Voorbeeld), zie vakken.py
VAKKEN = {'rekenen-fysica', 'krachten-beweging', 'krachten', 'snelheid-afgelegde-weg', 'rekenen-fysica-3aso', 'krachten-beweging-3aso',
          'krachten-3aso', 'snelheid-3aso', 'chemie-stoffen', 'chemie-mengsels', 'chemie-scheidingstechnieken', 'chemie-atoommodellen',
          'chemie-atoombouw', 'chemie-pse', 'chemie-ionvorming', 'chemie-samenstelling', 'chemie-reactie', 'biologie-prikkels',
          'biologie-klieren', 'biologie-zenuwstelsel'}

def voeg_toe(s, naam=''):
    if pathlib.Path(naam).stem in VAKKEN:
        from vakken import toepassen
        s = toepassen(s)
    s = re.sub(re.escape(BEGIN) + r'.*?' + re.escape(EINDE) + r'\n?', '', s, flags=re.S)
    if not heeft_doelen(s):
        return s
    i = s.rfind('</body>')
    return s[:i] + BLOK + s[i:] if i >= 0 else s + BLOK

if __name__ == '__main__':
    n = 0
    for f in sorted(ROOT.glob('*.html')):
        s = f.read_text(encoding='utf-8'); t = voeg_toe(s, f.name)
        if t != s:
            f.write_text(t, encoding='utf-8'); n += 1
    print('vinkjes in', n, 'bestanden')
