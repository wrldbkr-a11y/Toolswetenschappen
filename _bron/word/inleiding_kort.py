"""Vervangt in de bestaande Word-cursussen de lange uitleg vooraan door één bladzijde en zet 'Voor en na de toets' achteraan."""
import sys,zipfile,copy,os
from lxml import etree
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
XS='{http://www.w3.org/XML/1998/namespace}space'
tx=lambda e:''.join(x.text or '' for x in e.iter(W+'t'))
STAPPEN=[('1. Leer','Lees het deel op papier. Dek De basis af en zeg ze op.'),
 ('2. Oefen','Maak Test jezelf en de opgegeven oefeningen op papier. Kijk nog niet naar de oplossing.'),
 ('3. Kijk na','Open de oplossing online, met het codewoord van je leerkracht. Was het fout? Schrijf op waarom.'),
 ('4. Lukt het nog niet?','Oefen dat lesdoel in de tool. Probeer de oefening een paar dagen later opnieuw op papier. Zit je vast? Stel je vraag in de les.')]
ONDERDELEN=[('Cursus op papier','Leren en oefeningen maken','Altijd. Hier begin je.'),
 ('Cursus online','Oplossingen nakijken en figuren zien bewegen','Nadat je op papier geoefend hebt.'),
 ('Tools','Extra oefenen met meteen feedback','Als een lesdoel nog niet lukt, of als je leerkracht het vraagt.')]
DELEN=[('Lesdoelen','Wat vraagt elk werkwoord? Zie achteraan: “Voor en na de toets”.'),
 ('De basis','Dit ken je precies, ook op de toets.'),
 ('Uitgewerkt voorbeeld','Een opgeloste opgave. Bij elke stap staat waarom.'),
 ('Let op','Een fout die veel leerlingen maken.'),
 ('Test jezelf','Korte vragen. Antwoord zonder in de tekst te kijken.'),
 ('Denkvraag','Denk eerst zelf na. Het antwoord staat online.'),
 ('Uitdagingen','Moeilijkere oefeningen. Probeer eerst zelf. Een tip staat online.'),
 ('Nieuwe situatie (N)','Een situatie die je nog niet zag. Zo’n vraag komt ook op de toets.'),
 ('Begrippenlijst','Deze begrippen moet je begrijpen en gebruiken, niet van buiten leren.'),
 ('Wat moet je kennen en kunnen?','De checklist voor je toets.')]
TOETS=[('Voor de toets','Neem “Wat moet je kennen en kunnen?” van elk hoofdstuk. Vink af wat je kan zonder te kijken. Wat nog niet lukt, oefen je in de tool. Leg de voorbeelden uit in je eigen woorden: zo’n vraag kan op de toets komen. Maak de remediëring als je leerkracht ze geeft.'),
 ('Na de toets','Zoek je fouten op. Vul je foutenlogboek in (op de volgende bladzijden). Kies één ding dat je volgende keer anders doet.')]
def zet(p,t):
    ts=list(p.iter(W+'t')); ts[0].text=t; ts[0].set(XS,'preserve')
    for x in ts[1:]: x.text=''
def par(m,t): n=copy.deepcopy(m); zet(n,t); return n
def tabel(m,kop,rijen):
    n=copy.deepcopy(m); R=n.findall(W+'tr'); voorb=copy.deepcopy(R[1])
    for c,t in zip(R[0].findall(W+'tc'),kop): zet(c,t)
    for r in R[1:]: n.remove(r)
    for rij in rijen:
        r=copy.deepcopy(voorb)
        for c,t in zip(r.findall(W+'tc'),rij): zet(c,t)
        n.append(r)
    return n
def verwerk(bron,doel):
    z=zipfile.ZipFile(bron); root=etree.fromstring(z.read('word/document.xml')); b=root[-1] if root[-1].tag==W+'body' else root.find(W+'body')
    L=list(b); a=next(i for i,e in enumerate(L) if e.tag==W+'p' and tx(e).strip()=='Zo werkt deze cursus')
    E=L[a:a+23]; T=[tx(e).strip() for e in E]
    assert T[6]=='Zo is elk deel opgebouwd' and T[10]=='Wat moet je doen bij een lesdoel?' and T[13].startswith('Zo ga je aan de slag') and T[22].startswith('Twijfel') and E[12].tag==W+'tbl'
    titel,tekst,t3,_,qr,scan,kop,t2=E[:8]
    for x in qr.iter():
        if x.get('cx') and x.get('cy') and int(x.get('cx'))>500000: x.set('cx','800000'); x.set('cy','800000')
    nieuw=[titel,par(scan,'Je leert en oefent op papier. Daarna kijk je online na. Lukt iets nog niet? Dan oefen je extra met een tool.'),
      par(kop,'Zo studeer je: vier stappen'),tabel(t2,('Stap','Wat doe je?'),STAPPEN),
      par(kop,'Wat gebruik je wanneer?'),tabel(t3,('Onderdeel','Waarvoor?','Wanneer?'),ONDERDELEN),
      qr,par(scan,'Scan de code of ga naar wrldbkr-a11y.github.io/Toolswetenschappen. Kies je richting en je jaar. Je moet niet alle tools doen: de cursus zegt wat je moet kennen en kunnen.'),
      par(kop,'Wat betekent wat in deze cursus?'),tabel(t2,('Onderdeel','Wat is het?'),DELEN)]
    # foutenlogboek
    fl=next(e for e in L if e.tag==W+'p' and tx(e).strip()=='Mijn foutenlogboek · examen december')
    for e in E: b.remove(e)
    i=list(b).index(fl)
    k2=par(kop,'Wat moet je doen bij een lesdoel?')
    for e in reversed([par(fl,'Voor en na de toets'),tabel(t2,('Wanneer?','Wat doe je?'),TOETS),k2,E[11],E[12]]): b.insert(i,e)
    for k,e in enumerate(nieuw): b.insert(a+k,e)
    # tabelrand sluit anders aan op de volgende kop: kop heeft zelf spatie ervoor
    data=etree.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
    with zipfile.ZipFile(doel,'w',zipfile.ZIP_DEFLATED) as u:
        for it in z.infolist():
            if it.is_dir(): continue
            u.writestr(it,data if it.filename=='word/document.xml' else z.read(it.filename))
if __name__=='__main__': verwerk(sys.argv[1],sys.argv[2])
