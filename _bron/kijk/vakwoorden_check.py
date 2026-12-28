"""Controle: staat in elke VRAAG het vakwoord en geen symbool? (CLAUDE.md §2)
Toont de vragen (oefeningen, denkvragen, Test jezelf, Weet je nog, wisbordvragen) waarin nog een los symbool staat.
Toegelaten: eenheden, chemische formules, de naam van een grafiek (x(t)-grafiek), namen van punten en een label uit de tekening
MET het vakwoord ervoor (weerstand R₂, lading Q₁, kracht F₁).
Gebruik: python3 _bron/kijk/vakwoorden_check.py [cursus-xxx.html ...]"""
import re,glob,sys,collections
from bs4 import BeautifulSoup as B
SY=r"(?:[FERQUIWPVTvxtmgkplhdrncfsaBMZλρµμηΦφε](?:_\w[\w,.]*)?|[FERQUIv][₀-₉]|Δ ?\w+|EN|EK|A_r|N_A)"
R=re.compile(rf"(?<![\w/·²³⁻'’\-–])(?<!\d )(?<!punt )(?<!lamp )(?<!lampje ){SY}(?![\w'’/²³⁻\-–]| ?\)-)")
def T(e):
    e=B(str(e),'html.parser')
    for x in e.select('svg,.redenering,.antwoord,.edi,script,style,details,figure'): x.decompose()
    for x in e.select('sub'): x.replace_with('_'+x.get_text())
    return re.sub(r'\s+',' ',re.sub(r' ?_','_',e.get_text(' ')))
SEL=(('wisbord','.wb'),('oef','.oef .tekst'),('denk','.denk .vraag'),('doel','ul.doelen li'),('wjn','.wjn li'),('leef','.voorbeeld.leefwereld p b'),('cartoon','.cartoon .vraag'))
def ruis(t):
    t=re.sub(r'\([a-d]\)|(?<![\w])[a-e]\)|(?<=[ …])[a-d](?= ?[…\.]{3})',' ',t)
    t=re.sub(r'\.{4,}|…{2,}','…',t); return re.sub(r'\s+',' ',t)
MAG=re.compile(r'(?:weerstand(?:en)?|lading|kracht(?:en)?|draad|bol|punt|en|,)(?: R.? ?\([^)]*\),?)? $')
def audit(files):
    n=0
    for f in files:
        s=B(open(f).read(),'html.parser'); seen=set()
        for soort,sel in SEL:
            if soort=='doel': continue
            for e in s.select(sel):
                t=ruis(T(e)); 
                if t in seen: continue
                seen.add(t); o=e.find_parent(class_='oef'); nr=o.select_one('.nr').get_text() if o else ''
                L=[]
                for m in R.finditer(t):
                    g=m.group(); na=t[m.end():m.end()+3]; voor=t[max(0,m.start()-14):m.start()]
                    if g in('B','M','a','c','d','f','E','F','s','e','h') and not re.match(r' ?[=·:]|_',na) and not re.search(r'([Bb]ereken|grootte van|verband tussen|kracht) $',voor): continue
                    if re.match(r'\([tVUQIF]\)-?',na+t[m.end()+3:m.end()+4]) and g in 'xvpTUIF': continue
                    if re.match(r'[RQF][₀-₉_]',g) and re.search(r'(weerstand|weerstanden|lading|ladingen|kracht|krachten)\b[^.?!]*$',t[max(0,m.start()-110):m.start()]): continue
                    if L and m.start()-L[-1][1]<45: L[-1][1]=m.end()
                    else: L.append([m.start(),m.end()])
                for a,b in L: n+=1; print(f'{f.split("cursus-")[1][:-5]} {soort} {nr} | {t[max(0,a-55):b+30]}')
    print(n)
if __name__=='__main__': audit(sys.argv[1:] or sorted(glob.glob('cursus-*.html')))
