# Bouwt per vak een jaarcursus in Word: alle hoofdstukken van het schooljaar achter elkaar,
# met een titelpagina, een voorblad per thema en een eigen sectie per hoofdstuk.
# Thema's en hoofdstukken komen uit _bron/organizer/organizer_inhoud.py (zelfde indeling als de advance organizer).
# Iconen: eerst _bron/word/beelden.py draaien (thema-iconen van de startpagina).
# Gebruik:  python3 /home/claude/toolswetenschappen/_bron/word/bouw_jaar.py [id ...]     (bv. fysica-3nw)
import json, os, re, subprocess, sys
R = '/home/claude/toolswetenschappen/'
os.environ.setdefault('RUSTIG', '1')   # rustige bladspiegel is de standaard (RUSTIG= om uit te zetten)
WD = '/home/claude/word/'
BD = WD + 'beeld/'
exec(open(R + '_bron/organizer/organizer_inhoud.py', encoding='utf-8').read())
sys.path.insert(0, R + '_bron/word'); from hfd_iconen import HFD

LABEL = {'fysica-3nw': ('Fysica', '3NW', 'Fysica 3de jaar · Natuurwetenschappen'), 'fysica-4nw': ('Fysica', '4NW', 'Fysica 4de jaar · Natuurwetenschappen'),
         'fysica-5wet': ('Fysica', '5Wet', 'Fysica 5de jaar · Wetenschappen'), 'fysica-3aso': ('Fysica', '3ASO', 'Fysica 3de jaar'),
         'biologie-3aso': ('Biologie', '3ASO', 'Biologie 3de jaar'), 'chemie-3aso': ('Chemie', '3ASO', 'Chemie 3de jaar')}
INTRO = ('Werk dit hoofdstuk samen met de tools op Leerplek wetenschappen. Hij bevat alle hoofdstukken van het schooljaar, per thema. '
         'Oefeningen maak je op papier, in je schrift. De oplossingen vind je online in de cursus. Ze openen met het codewoord dat je van je leerkracht krijgt.')


def delen(pagina):
    s = open(R + pagina + '.html', encoding='utf-8').read()
    return max(int(n) for n in re.findall(r'<section class="blok[^"]*" id="deel(\d+)"', s))


def plan(o):
    th = []
    for t in o['themas']:
        hs = []
        for nr, titel, wat, ex, link in t['hfd']:
            pag, _, anker = link.replace('.html', '').partition('#')
            hs.append(dict(nr=nr, titel=titel, wat=wat, page=pag, van=int(anker[4:]) if anker else 1, icoon=f'{BD}hfd_{HFD[o["id"]][t["nr"][-1] + "_" + str(nr)]}_{o["kleur"][1:]}.png'))
        th.append(dict(nr=t['nr'], titel=t['titel'], vraag=t['vraag'], idee=t['idee'], kent=t.get('kent', ''), icoon=f'{BD}icoon_{t["icoon"]}_{o["kleur"][1:]}.png', icoonnaam=t['icoon'], hfd=hs))
    alle = [h for t in th for h in t['hfd']]
    for h in alle:                                   # tot = vlak voor het volgende stuk van dezelfde pagina
        later = sorted(x['van'] for x in alle if x['page'] == h['page'] and x['van'] > h['van'])
        h['tot'] = later[0] - 1 if later else delen(h['page'])
    for pag in {h['page'] for h in alle}:
        stukken = [h for h in alle if h['page'] == pag]
        stukken[0]['eerste'] = True; stukken[-1]['laatste'] = True
    return th, list(dict.fromkeys(h['page'] for h in alle))


def html_runs(h):
    """formule-HTML (fr, sub, sup) → runs voor maak_docx.js"""
    import html as H
    out = []
    pos = 0
    for m in re.finditer(r'<span class="fr"><span>(.*?)</span><span>(.*?)</span></span>|<sub>(.*?)</sub>|<sup>(.*?)</sup>', h):
        if m.start() > pos: out.append({'t': H.unescape(h[pos:m.start()])})
        if m.group(1) is not None: out.append({'frac': {'t': html_runs(m.group(1)), 'n': html_runs(m.group(2))}})
        elif m.group(3) is not None: out.append({'t': H.unescape(m.group(3)), 'sub': True})
        else: out.append({'t': H.unescape(m.group(4)), 'sup': True})
        pos = m.end()
    if pos < len(h): out.append({'t': H.unescape(h[pos:])})
    return out


def formularium(vid):
    import sys as _s
    _s.path.insert(0, '/home/claude/toolswetenschappen/_bron/kijk')
    from formularium_inhoud import FORM, NAAM
    if vid not in FORM: return None
    return dict(naam=NAAM[vid], hfd=[dict(titel=t, rijen=[dict(g=g, f=html_runs(f), e=e) for g, f, e in rijen]) for t, rijen in FORM[vid]])


def bouw(o):
    vak, kort, maker = LABEL[o['id']]
    th, paginas = plan(o)
    jf = f'{WD}data/jaar_{o["id"]}.json'
    json.dump(dict(kleur=o['kleur'], kopTekst=f'{vak} {kort}', themas=th), open(jf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sub = ' · '.join(f'{t["nr"]} {t["titel"]}' for t in th)
    for edi in ((True,) if os.environ.get('ALLEEN_EDI') else (False, True)):
        naam = f'Cursus_{vak}_{kort}_volledig_jaar{"_leerkracht" if edi else ""}.docx'
        meta = dict(voorblad=f'{BD}voorblad_{o["id"]}.png', boven=f'{vak.upper()} {kort}' + (' · LEERKRACHT' if edi else ''), titel=vak, sub=sub, maker=maker, jaar=jf, geenBijlage=True, werkwoorden=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'werkwoorden_leerling.json'), encoding='utf-8')).get(o['id'], []),
                    **({'pse': [BD + 'pse_kleur.png', BD + 'pse_leeg.png']} if o['id'] == 'chemie-3aso' else {}),
                    **({'formularium': formularium(o['id'])} if formularium(o['id']) else {}),
                    intro=INTRO if not edi else 'Leerkrachtenversie: per deel staan wisbordvragen met het antwoord en de typische fout.')
        env = dict(os.environ, **({'EDI': '1'} if edi else {}))
        subprocess.run(['node', 'extract.js', *paginas], cwd=WD, env=env, check=True, stdout=subprocess.DEVNULL)
        subprocess.run(['node', 'maak_docx.js', WD + naam, json.dumps(meta, ensure_ascii=False)], cwd=WD, check=True, stdout=subprocess.DEVNULL)
        subprocess.run(['python3', 'toc_bijwerken.py', WD + naam], cwd=WD, check=True, stdout=subprocess.DEVNULL)
        print('ok', naam)


if __name__ == '__main__':
    kies = sys.argv[1:]
    for o in ORG:
        if not kies or o['id'] in kies:
            bouw(o)
