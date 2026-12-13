"""Rubriek Leefwereld: per hoofdstuk één herkenbare situatie uit het leven van de leerlingen.

Opbouw (richtlijn §11): de situatie als vraag (eerst zelf nadenken), daaronder "Fysica / Biologie /
Chemie erachter". Geen nieuw kader: het is het onderdeel Voorbeeld (klasse `voorbeeld`), met de titel
"Leefwereld · …". Het staat aan het einde van het deel, vlak vóór Test jezelf. In de leerkrachtversie
(`edi`) volgt een toetsvraag met een ándere situatie en hetzelfde principe, met een modelantwoord.
Inhoud: `leefwereld_inhoud.py`. Idempotent (markers <!--leefwereld-->). Draai vóór lettertype.py.
"""
import html, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HIER))
sys.path.insert(0, HIER)
from leefwereld_inhoud import L

BIO = {'waterhuishouding-planten', 'homeostase', 'receptoren', 'oog', 'receptoren-organismen', 'reageren',
       'spieren', 'klieren', 'zenuwstelsel', 'coordinatie'}


def vak(pagina):
    naam = pagina.replace('cursus-', '')
    if naam.startswith('chemie-'):
        return 'Chemie erachter'
    if naam in BIO:
        return 'Biologie erachter'
    return 'Fysica erachter'


def t(s):
    # eigen tekst: escapen, maar <sub>/<sup> toelaten
    return re.sub(r'&lt;(/?)(sub|sup)&gt;', r'<\1\2>', html.escape(s, quote=False))


def blok(it):
    return ('<!--leefwereld-->'
            f'<div class="voorbeeld leefwereld"><div class="kop">Leefwereld · {t(it["titel"])}</div>'
            f'<p><b>{t(it["vraag"])}</b></p>'
            f'<p><b>{vak(it["pagina"])}.</b> {t(it["erachter"])}</p></div>'
            '<div class="edi"><div class="kop">Toetsvraag bij Leefwereld (alleen voor de leerkracht)</div>'
            f'<p>{t(it["toets"])}</p><p><i>Modelantwoord:</i> {t(it["antwoord"])}</p></div>'
            '<!--/leefwereld-->')


def main():
    per = {}
    for it in L:
        per.setdefault(it['pagina'], []).append(it)
    totaal = 0
    for pagina, items in per.items():
        p = os.path.join(ROOT, pagina + '.html')
        s = open(p, encoding='utf-8').read()
        s = re.sub(r'<!--leefwereld-->.*?<!--/leefwereld-->', '', s, flags=re.S)
        for it in items:
            m = re.search(r'<section[^>]*id="%s"[^>]*>' % it['deel'], s)
            if not m:
                print('!! deel niet gevonden', pagina, it['deel']); continue
            einde = s.find('</section>', m.end())
            sec = s[m.end():einde]
            # vóór de Test jezelf-denkvraag van dit deel
            tj = sec.find('<b>Test jezelf.</b>')
            if tj < 0:
                print('!! geen Test jezelf', pagina, it['deel']); continue
            start = sec.rfind('<div class="denk"', 0, tj)
            pos = m.end() + start
            s = s[:pos] + blok(it) + s[pos:]
            totaal += 1
        open(p, 'w', encoding='utf-8').write(s)
    print('Leefwereld geplaatst:', totaal)


if __name__ == '__main__':
    main()
