"""Zonder hulp in de tools: per paragraaf (groep lesdoelen) één opdracht op papier, met model en zelfbeoordeling.
Inhoud in zonder_hulp_inhoud.py. De lesdoelen van die paragraaf zijn pas af te vinken als de leerling "Juist" kiest;
dan worden ze automatisch aangevinkt. Tools met een eigen ZH-systeem (const ZH, chemie3/biologie) worden overgeslagen.
Idempotent (<!--zh--> … <!--/zh--> en <!--zhjs--> … <!--/zhjs-->). Draai vóór doelen_kort.py en lettertype.py."""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from zonder_hulp_inhoud import ZH

REPO = pathlib.Path(__file__).resolve().parents[2]

JS = r'''<!--zhjs--><style>
details.zh{margin:6px 0 12px;border:1px solid #c9d6e3;border-radius:8px;background:#fff;padding:6px 12px;font-size:14px;line-height:1.5}
details.zh>summary{cursor:pointer;font-weight:700;color:#2F6FB0;min-height:30px;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
details.zh .zh-st{font-weight:500;font-size:13px;color:#64748b}
details.zh .zh-st.ok{color:#15803d}
details.zh .zh-op{margin:6px 0}
details.zh ol{margin:4px 0 6px;padding-left:22px}
details.zh .zh-knop{font:inherit;font-size:13px;font-weight:600;border:1px solid #c9d6e3;background:#fff;border-radius:8px;padding:5px 12px;cursor:pointer;min-height:32px}
details.zh .zh-model{border-left:3px solid #94a3b8;padding:4px 10px;margin:8px 0;background:#f8fafc}
details.zh .zh-model p{margin:4px 0}
details.zh .zh-opties{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
details.zh .zh-opties button{font:inherit;font-size:13px;font-weight:700;border:1px solid #c9d6e3;background:#fff;border-radius:8px;padding:5px 12px;cursor:pointer;min-height:32px}
details.zh .zh-opties button[aria-pressed="true"]{border-color:#2F6FB0;background:#eaf2fb}
details.zh .zh-slot{font-size:13px;color:#b45309;margin:4px 0}
details.zh .fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.2;margin:0 .12em;font-size:.95em}
details.zh .fr>span{padding:0 .25em;white-space:nowrap}details.zh .fr>span:first-child{border-bottom:1.3px solid currentColor}
@media print{details.zh{display:none}}
</style><script>
(function(){
  var K = 'zh:' + location.pathname.split('/').pop(), st = {};
  try { st = JSON.parse(localStorage.getItem(K) || '{}'); } catch (e) {}
  function bewaar(){ try { localStorage.setItem(K, JSON.stringify(st)); } catch (e) {} }
  var TXT = {ja: 'gelukt ✓', bijna: 'bijna: nog eens oefenen', nee: 'nog niet: oefen en probeer opnieuw'};
  function ulVan(i){ return document.querySelector('ul[data-zh="' + i + '"]'); }
  function toon(d){
    var i = d.dataset.zh, v = st[i], s = d.querySelector('.zh-st');
    s.textContent = v ? '· ' + TXT[v] : '· nog doen'; s.classList.toggle('ok', v === 'ja');
    d.querySelectorAll('.zh-opties button').forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.v === v ? 'true' : 'false'); });
  }
  var lijst = document.querySelectorAll('details.zh');
  lijst.forEach(function(d){
    toon(d);
    d.querySelector('.zh-knop').addEventListener('click', function(){
      var m = d.querySelector('.zh-model'); m.hidden = !m.hidden; this.textContent = m.hidden ? 'Toon het model' : 'Verberg het model';
    });
    d.querySelectorAll('.zh-opties button').forEach(function(b){
      b.addEventListener('click', function(){
        var i = d.dataset.zh; st[i] = b.dataset.v; bewaar(); toon(d);
        var ul = ulVan(i); if (!ul) return;
        ul.querySelectorAll(':scope > li').forEach(function(li){
          var aan = li.classList.contains('aan');
          if ((st[i] === 'ja') !== aan) li.click();
        });
        d.querySelector('.zh-slot').hidden = true;
      });
    });
    /* lessites: de opdracht verschijnt en verdwijnt samen met de lesdoelen */
    var ul = ulVan(d.dataset.zh);
    if (ul && ul.parentNode && ul.parentNode.classList && ul.parentNode.classList.contains('doel')) {
      var sync = function(){ d.hidden = ul.hidden; }; sync();
      new MutationObserver(sync).observe(ul, {attributes: true, attributeFilter: ['hidden']});
    }
  });
  /* een lesdoel is pas af te vinken als "Zonder hulp" gelukt is */
  document.addEventListener('click', function(e){
    var li = e.target.closest && e.target.closest('ul[data-zh] > li'); if (!li || !e.isTrusted) return;
    var i = li.parentNode.dataset.zh;
    if (st[i] === 'ja' || li.classList.contains('aan')) return;
    e.stopPropagation(); e.preventDefault();
    var d = document.querySelector('details.zh[data-zh="' + i + '"]'); if (!d) return;
    d.open = true; var s = d.querySelector('.zh-slot'); s.hidden = false;
  }, true);
})();
</script><!--/zhjs-->'''


def blok(i, opdracht, model):
    return (f'<!--zh--><details class="zh" data-zh="{i}"><summary>✎ Zonder hulp: kan ik het zelf? <span class="zh-st"></span></summary>'
            f'<p class="zh-slot" hidden>Je vinkt deze lesdoelen af als je deze opdracht zonder hulp kan.</p>'
            f'<p class="zh-op"><b>Op papier, cursus dicht.</b></p>{opdracht}'
            f'<button type="button" class="zh-knop">Toon het model</button>'
            f'<div class="zh-model" hidden>{model}<p><b>Vergelijk met je eigen antwoord.</b> Hoe ging het?</p>'
            f'<div class="zh-opties"><button type="button" data-v="ja">✓ Juist</button><button type="button" data-v="bijna">Bijna</button>'
            f'<button type="button" data-v="nee">Nog niet</button></div></div></details><!--/zh-->')


def verwerk(s, items):
    s = re.sub(r'<!--zh-->.*?<!--/zh-->', '', s, flags=re.S)
    s = re.sub(r'<!--zhjs-->.*?<!--/zhjs-->\n?', '', s, flags=re.S)
    s = re.sub(r'(<ul class="doelen?"?[^>]*?) data-zh="\d+"', r'\1', s)
    s = re.sub(r'(<ul[^>]*?) data-zh="\d+"', r'\1', s)
    i0 = max(s.find('id="ldnw"'), s.find('id="ld3"'))
    gebruikt = 0
    if i0 >= 0:
        eind = s.find('</details>', i0)
        seg = s[i0:eind]
        def zoek(prefix):
            if prefix == '':
                m = re.search(r'<ul class="doelen"[^>]*>.*?</ul>', seg, re.S)
                return m
            for m in re.finditer(r'<p[^>]*>([^<]*)</p>\s*(<ul class="doelen"[^>]*>.*?</ul>)', seg, re.S):
                if m.group(1).strip().split()[0] == prefix:
                    return m
            return None
        nieuw = seg
        for i, (prefix, op, mo) in enumerate(items):
            m = zoek(prefix)
            if not m:
                print('  niet gevonden:', prefix); continue
            ul = m.group(0) if prefix == '' else m.group(2)
            ul2 = ul.replace('<ul class="doelen"', f'<ul class="doelen" data-zh="{i}"', 1)
            nieuw = nieuw.replace(ul, ul2 + blok(i, op, mo), 1); gebruikt += 1
        s = s[:i0] + nieuw + s[eind:]
    else:
        m = re.search(r'(<div class="doel[ "][^>]*>.*?)(<ul)([^>]*>.*?</ul>)', s, re.S)
        if m and len(items) == 1:
            prefix, op, mo = items[0]
            s = s[:m.start()] + m.group(1) + '<ul data-zh="0"' + m.group(3) + blok(0, op, mo) + s[m.end():]
            gebruikt = 1
    if gebruikt:
        s = s.replace('</body>', JS + '\n</body>', 1)
        s = s.replace('Vink aan wat je al kan. Wat je niet kan aanvinken, oefen je nog eens.',
                      'Lukt de opdracht "Zonder hulp" van een paragraaf, dan worden de lesdoelen ervan afgevinkt.')
    return s, gebruikt


if __name__ == '__main__':
    tot = 0
    for naam, items in ZH.items():
        f = REPO / naam
        s = f.read_text(encoding='utf-8')
        if 'const ZH' in s:
            print('eigen ZH, overgeslagen:', naam); continue
        t, n = verwerk(s, items)
        if n != len(items): print(naam, n, '/', len(items))
        if t != s: f.write_text(t, encoding='utf-8')
        tot += n
    print('zonder hulp:', tot, 'opdrachten')
