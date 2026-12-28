"""Kernverval (5Wet): massadefect met de massa van de elektronen, bindingsenergie per nucleon (uitgewerkt voorbeeld ijzer-56)
en een lange rekenoefening (uranium-235 en helium-4). In cursus-kernverval.html. Idempotent."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]

ATOOM = ('<li id="li-atoommassa">Een tabel geeft meestal de massa van het <b>atoom</b>: daarin zitten ook de elektronen. '
         'Dan is m<sub>kern</sub> = m<sub>atoom</sub> − Z · m<sub>e</sub>.<br>Gegevens: m<sub>p</sub> = 1,007276 u · m<sub>n</sub> = 1,008665 u · m<sub>e</sub> = 0,000549 u.</li>')

VB = ('<!--vb-fe56--><p><b>Uitgewerkt voorbeeld · Bindingsenergie per nucleon van ijzer-56.</b> De tabel geeft voor ijzer-56 een atoommassa van 55,934936 u. '
      'Bereken het massadefect, de bindingsenergie en de bindingsenergie per nucleon.</p><ol>'
      '<li><b>Deeltjes:</b> Z = 26 en N = 56 − 26 = 30. <i>Waarom?</i> A = Z + N.</li>'
      '<li><b>Massa van de kern:</b> m<sub>kern</sub> = 55,934936 u − 26 · 0,000549 u = 55,934936 u − 0,014274 u = 55,920662 u. <i>Waarom?</i> De tabel geeft de massa van het atoom, mét 26 elektronen.</li>'
      '<li><b>Losse deeltjes:</b> 26 · 1,007276 u + 30 · 1,008665 u = 26,189176 u + 30,259950 u = 56,449126 u.</li>'
      '<li><b>Massadefect:</b> Δm = 56,449126 u − 55,920662 u = 0,528464 u.</li>'
      '<li><b>Bindingsenergie:</b> E<sub>b</sub> = 0,528464 u · 931,4938 MeV/u = 492,26 MeV. <i>Waarom?</i> 1 u · c² = 931,4938 MeV.</li>'
      '<li><b>Per nucleon:</b> <span class="fm"><span class="fr"><span>E<sub>b</sub></span><span>A</span></span></span> = 492,26 MeV / 56 = 8,7904 MeV. <i>Waarom delen door A?</i> Zo kan je grote en kleine kernen vergelijken. Ijzer-56 ligt bij de top van de grafiek.</li>'
      '<li><b>Afronden:</b> de massa van het atoom ligt op 0,000001 u nauwkeurig; we houden 4 beduidende cijfers: E<sub>b</sub> = 492,3 MeV en 8,790 MeV per nucleon.</li></ol>'
      '<div id="letop-elektronen" style="background:#FFF7ED;border-left:4px solid #D97706;border-radius:0 8px 8px 0;padding:8px 12px;margin:12px 0"><b style="color:#B45309">Let op.</b> '
      'Krijg je de massa van het <b>atoom</b>, trek dan eerst de elektronen af. Vergeet je dat, dan is je massadefect te klein.</div><!--/vb-fe56-->')

OEF = ('<div class="oef" data-vrij="opl_8" id="oef-binding-u">\n  <div class="titel"><span class="nr">8</span>Rekenen: bindingsenergie per nucleon</div>\n'
       '  <div class="tekst">Gebruik: massa van een proton 1,007276 u, van een neutron 1,008665 u en van een elektron 0,000549 u. Een massa van 1 u komt overeen met een rustenergie van 931,4938 MeV. '
       'De tabel geeft de atoommassa van uranium-235 (235,043930 u) en van helium-4 (4,002602 u).'
       '<ol class="deelvragen" type="a"><li>Bereken voor elke kern het aantal protonen en neutronen.</li><li>Bereken de massa van elke kern.</li>'
       '<li>Bereken het massadefect.</li><li>Bereken de bindingsenergie in MeV.</li><li>Bereken de bindingsenergie per nucleon.</li>'
       '<li>Vergelijk met ijzer-56 (8,790 MeV per nucleon) en met de grafiek. Welke kern is het stabielst? Waarom komt er energie vrij als een uraniumkern splijt?</li></ol></div>\n'
       '  <div class="onder" style="margin-top:8px"></div>\n'
       '  <div class="redenering"><ol>'
       '<li><span class="stap">a</span> U-235: Z = 92, N = 143. He-4: Z = 2, N = 2.</li>'
       '<li><span class="stap">b</span> U: 235,043930 u − 92 · 0,000549 u = 234,993422 u. He: 4,002602 u − 2 · 0,000549 u = 4,001504 u.</li>'
       '<li><span class="stap">c</span> U: 92 · 1,007276 u + 143 · 1,008665 u = 236,908487 u, dus Δm = 1,915065 u. He: 4,031882 u − 4,001504 u = 0,030378 u.</li>'
       '<li><span class="stap">d</span> U: 1,915065 u · 931,4938 MeV/u = 1783,9 MeV. He: 0,030378 u · 931,4938 MeV/u = 28,30 MeV.</li>'
       '<li><span class="stap">e</span> U: 1783,9 MeV / 235 = 7,591 MeV. He: 28,30 MeV / 4 = 7,074 MeV.</li>'
       '<li><span class="stap">f</span> Ijzer-56 ligt bij de top van de grafiek: een van de stabielste kernen. Splijt uranium in twee middelzware kernen, '
       'dan stijgt de bindingsenergie per nucleon (dichter bij de top van de grafiek): er verdwijnt massa en er komt energie vrij.</li></ol>'
       '<div class="besluit">U-235: 7,591 MeV per nucleon · He-4: 7,074 MeV per nucleon · Fe-56: 8,790 MeV per nucleon (het stabielst).</div></div>\n</div>')

f = R / 'cursus-kernverval.html'; s = f.read_text(encoding='utf-8')
s = re.sub(r'<li id="li-atoommassa">.*?</li>', '', s, flags=re.S)
s = re.sub(r'<!--vb-fe56-->.*?<!--/vb-fe56-->', '', s, flags=re.S)
# Ken dit: na het massadefect
k = s.index('<li><b>Massadefect</b>: Δm = Z · m<sub>p</sub> + N · m<sub>n</sub> − m<sub>kern</sub></li>') + len('<li><b>Massadefect</b>: Δm = Z · m<sub>p</sub> + N · m<sub>n</sub> − m<sub>kern</sub></li>')
s = s[:k] + ATOOM + s[k:]
# uitgewerkt voorbeeld na het deuteriumvoorbeeld (vóór de toolknop)
a = s.index('Bindingsenergie van een deuteriumkern'); k = s.index('</ol>', a) + 5
s = s[:k] + VB + s[k:]
# oefening: staat ze er al, dan op dezelfde plaats vervangen (met haar huidige nummer); anders toevoegen
m = re.search(r'<div class="oef" data-vrij="([^"]+)" id="oef-binding-u">\s*<div class="titel"><span class="nr">([^<]*)</span>', s)
if m:
    a = m.start(); e = s.index('\n</div>', a) + len('\n</div>')
    s = s[:a] + OEF.replace('data-vrij="opl_8"', 'data-vrij="' + m.group(1) + '"', 1).replace('<span class="nr">8</span>', '<span class="nr">' + m.group(2) + '</span>', 1) + s[e:]
else:
    # oefening 8 na oefening 7
    a7 = s.index('<div class="oef" data-vrij="opl_7">'); e7 = s.index('\n</div>', a7) + len('\n</div>')
    s = s[:e7] + OEF + s[e7:]
f.write_text(s, encoding='utf-8'); print('binding_extra klaar')
