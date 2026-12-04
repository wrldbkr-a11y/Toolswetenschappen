# Officiële GHS-gevarensymbolen (UNECE, publiek domein), gedownload van Wikimedia Commons (GHS-pictogram-*.svg).
# Maakt ghs_officieel.json: {GHS01: '<svg viewBox=...>...</svg>', ...} en zet ze in chemie-stoffen.html.
import re, json, os
D = os.path.dirname(os.path.abspath(__file__))
NAMEN = ['explos', 'flamme', 'rondflam', 'bottle', 'acid', 'skull', 'exclam', 'silhouette', 'pollu']
uit = {}
for i, n in enumerate(NAMEN, 1):
    s = open(os.path.join(D, 'ghs', n + '.svg'), encoding='utf-8').read()
    s = re.sub(r'<\?xml.*?\?>|<!--.*?-->', '', s, flags=re.S)
    m = re.search(r'<svg\b([^>]*)>(.*)</svg>', s, re.S)
    vb = re.search(r'viewBox="([^"]*)"', m.group(1)).group(1)
    binnen = re.sub(r'\s+', ' ', m.group(2)).strip()
    uit[f'GHS0{i}'] = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{binnen}</svg>'
json.dump(uit, open(os.path.join(D, 'ghs_officieel.json'), 'w', encoding='utf-8'), ensure_ascii=False)
# tool
T = os.path.join(D, '..', '..', 'chemie-stoffen.html')
h = open(T, encoding='utf-8').read()
a = h.index('const SYM = {'); b = h.index('};', a) + 2
h = h[:a] + 'const SYM = ' + json.dumps({k: v.split('>', 1)[1].rsplit('</svg>', 1)[0] for k, v in uit.items()}, ensure_ascii=False) + ';\nconst SYMVB = ' + json.dumps({k: re.search(r'viewBox="([^"]*)"', v).group(1) for k, v in uit.items()}) + ';' + h[b:]
h = re.sub(r"const picto = \(id, label\) => `.*?`;",
           "const picto = (id, label) => `<svg viewBox=\"${SYMVB[id]}\" role=\"img\" aria-label=\"${label||'gevarensymbool'}\">${SYM[id]}</svg>`;", h, count=1, flags=re.S)
open(T, 'w', encoding='utf-8').write(h)
print('ok', len(uit))
