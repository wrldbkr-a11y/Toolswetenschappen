"""Lesdoelen bovenaan de tools compact: één knop per paragraaf in plaats van één lange lijst.
Werkt op elk paneel <details> met minstens twee groepen (<p> + <ul class="doelen">), zoals #ldnw (NW-tools) en #ld3 (3ASO-tools).
De vinkjes blijven werken. Niet voor cursuspagina's. Idempotent (tussen <!--doelkort--> en <!--/doelkort-->)."""
import pathlib, re
REPO = pathlib.Path(__file__).resolve().parents[2]
BLOK = r'''<!--doelkort--><style>
.dk-knoppen{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 4px}
.dk-knoppen button{font:inherit;font-size:13px;font-weight:600;border:1px solid #c9d6e3;background:#fff;color:inherit;border-radius:999px;padding:5px 12px;cursor:pointer;min-height:32px}
.dk-knoppen button[aria-pressed="true"]{background:#2F6FB0;border-color:#2F6FB0;color:#fff}
.dk-knoppen .dk-n{opacity:.7;font-weight:500;margin-left:4px}
.dk-uitleg{font-size:13px;opacity:.75;margin:2px 0 0}
.dk-groep[hidden]{display:none}
</style><script>
(function(){
  function maak(d){
    if (d.dataset.dk) return;
    const kids = [...d.children], groepen = [];
    kids.forEach((c, i) => { if (c.matches('ul.doelen') && kids[i - 1] && kids[i - 1].tagName === 'P') groepen.push([kids[i - 1], c]); });
    if (groepen.length < 2) return;
    d.dataset.dk = '1';
    const sum = d.querySelector(':scope > summary'), n = groepen.reduce((t, g) => t + g[1].children.length, 0);
    const hint = sum && sum.querySelector('.hint'); if (hint) hint.textContent = n + ' lesdoelen · klik om te openen';
    const balk = document.createElement('div'); balk.className = 'dk-knoppen';
    const uitleg = document.createElement('p'); uitleg.className = 'dk-uitleg'; uitleg.textContent = 'Kies een deel om de lesdoelen te zien en af te vinken.';
    (sum ? sum.nextSibling : d.firstChild) && d.insertBefore(uitleg, sum ? sum.nextSibling : d.firstChild);
    d.insertBefore(balk, uitleg);
    groepen.forEach(([p, ul], i) => {
      const w = document.createElement('div'); w.className = 'dk-groep'; w.hidden = true;
      const nx = ul.nextElementSibling; d.insertBefore(w, p); w.appendChild(p); w.appendChild(ul); if (nx && nx.matches('details.zh')) w.appendChild(nx);
      const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-pressed', 'false');
      const t = p.textContent.trim(), m = t.match(/^[\d.]+(\s+en\s+[\d.]+)?/);
      b.innerHTML = (m ? m[0] : t.slice(0, 18)) + '<span class="dk-n">· ' + ul.children.length + '</span>'; b.title = t;
      b.addEventListener('click', () => { const open = w.hidden;
        d.querySelectorAll('.dk-groep').forEach(x => x.hidden = true); balk.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', 'false'));
        if (open) { w.hidden = false; b.setAttribute('aria-pressed', 'true'); } uitleg.hidden = open; });
      balk.appendChild(b);
    });
  }
  const alles = () => document.querySelectorAll('details').forEach(maak);
  alles(); new MutationObserver(alles).observe(document.body, {childList: true, subtree: true});
})();
</script><!--/doelkort-->'''
n = 0
for f in sorted(REPO.glob('*.html')):
    if f.name.startswith(('cursus-', 'overzicht-', 'index', 'remediering', 'leerstof', 'zo-werkt', 'studie')): continue
    s = f.read_text(encoding='utf-8')
    if 'class="doelen"' not in s and "class=\\\"doelen\\\"" not in s and "ul class=" not in s: continue
    s2 = re.sub(r'<!--doelkort-->.*?<!--/doelkort-->', '', s, flags=re.S)
    if 'doelen' not in s2: continue
    s2 = s2.replace('</body>', BLOK + '\n</body>', 1) if '</body>' in s2 else s2
    if s2 != s: f.write_text(s2, encoding='utf-8'); n += 1
print('doelen_kort:', n, 'pagina\'s')
