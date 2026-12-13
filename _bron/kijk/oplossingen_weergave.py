"""Oplossingenweergave van een cursuspagina: cursus-….html?oplossingen

Toont alleen de oefeningen (secties oefeningen, oefeningen_dN) met hun oplossingen, zonder theorie,
cartoon of begrippen. Bovenaan staat een balk met "Toon de hele cursus". De vrijgave (VRIJGAVE) blijft
gewoon werken: wat de leerkracht nog niet vrijgaf, blijft verborgen. Geen aparte pagina's.
Idempotent (<script id="oplweergave">). Draai na de cursusbouw, vóór lettertype.py.
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

JS = '''<script id="oplweergave">
(function(){
  if (!new URLSearchParams(location.search).has('oplossingen')) return;
  document.querySelectorAll('#cursus > section').forEach(function(s){ if (!/^oefeningen/.test(s.id)) s.style.display = 'none'; });
  ['header.top', 'footer', '.printblad'].forEach(function(q){ document.querySelectorAll(q).forEach(function(x){ x.style.display = 'none'; }); });
  var titel = (document.querySelector('header.top h1') || {}).textContent || document.title;
  var balk = document.createElement('div');
  balk.style.cssText = 'max-width:52rem;margin:16px auto 0;padding:12px 16px;border:1px solid #cbd5e1;border-radius:10px;background:#fff;font-size:15px;line-height:1.45';
  balk.innerHTML = '<b>Oplossingen van de oefeningen</b> · ' + titel.trim() +
    '<br><span style="color:#51606E">Maak de oefening eerst zelf in je cursus op papier. Kijk daarna na en verbeter in het groen.</span>' +
    '<br><a href="' + location.pathname + '" style="font-size:14px">Toon de hele cursus</a>';
  var main = document.getElementById('cursus');
  main.parentNode.insertBefore(balk, main);
  window.scrollTo(0, 0);
})();
</script>'''


def main():
    n = 0
    for p in sorted(glob.glob(os.path.join(ROOT, 'cursus-*.html'))):
        s = open(p, encoding='utf-8').read()
        if 'id="cursus"' not in s:
            continue
        s2 = re.sub(r'<script id="oplweergave">.*?</script>', '', s, flags=re.S)
        s2 = s2.replace('</body>', JS + '\n</body>', 1)
        if s2 != s:
            open(p, 'w', encoding='utf-8').write(s2); n += 1
    print('oplossingenweergave op', n, "pagina's")


if __name__ == '__main__':
    main()
