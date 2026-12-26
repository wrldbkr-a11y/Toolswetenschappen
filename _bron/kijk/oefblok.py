"""Hulp: alle oefenblokken (div.oef) op een cursuspagina, met de juiste sluit-div."""
import re
def blokken(s):
    """alle oef-blokken: (start, eind, nr) met juiste sluit-div"""
    out=[]
    for m in re.finditer(r'<div class="oef"',s):
        d=0
        for t in re.finditer(r'<div\b|</div>',s[m.start():]):
            d+=1 if t[0]!='</div>' else -1
            if d==0: e=m.start()+t.end(); break
        b=s[m.start():e]; n=re.search(r'<span class="nr">([^<]+)</span>',b)
        if n: out.append((m.start(),e,n[1].strip()))
    return out
