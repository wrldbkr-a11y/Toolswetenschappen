# Leesbaar lettertype op alle pagina's: Atkinson Hyperlegible (gratis, Google Fonts), met Verdana als reserve.
# Ontworpen om letters die op elkaar lijken (I, l, 1 · O, 0 · b, d) goed uit elkaar te houden.
# Draai als laatste stap na elke herbouw:  python3 _bron/lettertype.py
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINK_OUD = re.compile(r'https://fonts\.googleapis\.com/css2\?family=Inter[^"\']*')
LINK_EXTRA = re.compile(r'&family=Inter:[^&"\']*')
LINK_NIEUW = 'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&display=swap'
STAPEL = "'Atkinson Hyperlegible', Verdana, system-ui, sans-serif"


def verwerk(s):
    s = LINK_OUD.sub(LINK_NIEUW, s)
    s = LINK_EXTRA.sub('&family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400', s)
    # overal waar Inter als lettertype staat (svg, canvas, css)
    s = re.sub(r'(?<![\w-])Inter(?=\s*,\s*(?:sans-serif|system-ui)|\s*["\'`;])', 'Atkinson Hyperlegible', s)
    s = re.sub(r"'Inter',\s*", "'Atkinson Hyperlegible', Verdana, ", s)
    s = re.sub(r'"Inter",\s*', '"Atkinson Hyperlegible", Verdana, ', s)
    s = s.replace('font-family="Inter,sans-serif"', 'font-family="Atkinson Hyperlegible, Verdana, sans-serif"')
    s = s.replace("font-family='Inter,sans-serif'", "font-family='Atkinson Hyperlegible, Verdana, sans-serif'")
    s = re.sub(r'font-family:\s*Inter\b', 'font-family:' + STAPEL.replace("'", ''), s)
    s = s.replace('Inter,Atkinson Hyperlegible', 'Atkinson Hyperlegible')
    # genoeg regelafstand: rustiger lezen (geen extra woordafstand: Atkinson is al open)
    s = re.sub(r'<style id="leesbaar">.*?</style>', '', s)
    if '</head>' in s:
        s = s.replace('</head>', '<style id="leesbaar">body{line-height:1.6}</style></head>', 1)
    return s


if __name__ == '__main__':
    n = 0
    for pad in glob.glob(os.path.join(ROOT, '*.html')):
        s = open(pad, encoding='utf-8').read()
        t = verwerk(s)
        if t != s:
            open(pad, 'w', encoding='utf-8').write(t); n += 1
    print('lettertype:', n, 'pagina\'s aangepast')
