# Zet oefenplan.json om naar celbewerkingen voor de jaarplan-Sheets (laatste Les-rij per hoofdstuk, 3 kolommen na Opmerkingen).
# Gebruik: python3 oefenplan.py ; python3 oefenplan_sheet.py Jaarplan_wetenschappen_2026-2027.xlsx
import openpyxl, json, re, sys
plan=json.load(open('/home/claude/toolswetenschappen/_bron/kijk/oefenplan.json'))
fn=sys.argv[1]
wb=openpyxl.load_workbook(fn)
TABS={'3NW fysica':'3NW','4NW fysica':'4NW','5Wet fysica':'5Wet','3ASO1 natuurwetenschappen':'3ASO1','5LaWi fysica':'5LaWi'}
out={}
for ws in wb.worksheets:
    if ws.title not in TABS: continue
    klas=TABS[ws.title]
    h=[r for r in range(1,8) if ws.cell(r,1).value=='Maand'][0]
    hdr=[c.value for c in ws[h]]; ci=hdr.index('Thema / hoofdstuk')+1; si=hdr.index('Soort')+1
    c0=openpyxl.utils.get_column_letter(hdr.index('In de klas (samen)')+1)  # op de kop, niet op een vaste letter
    last={}
    for r in range(h+1,ws.max_row+1):
        if ws.cell(r,si).value!='Les': continue
        lab=ws.cell(r,ci).value or ''
        m=re.match(r'(?:\w+ )?T(\d)\b.*?(H\d(?:-H\d)?)',lab)
        if not m: continue
        k=f'T{m.group(1)} {m.group(2)}'
        if klas=='3ASO1': k=ws.cell(r,2).value+' '+k
        if f'{klas}|{k}' in plan: last[k]=r
    cells=[(f'{c0}{h}',['In de klas (samen)','Thuis','Toets / examen'])]
    for k,r in sorted(last.items(),key=lambda x:x[1]):
        cells.append((f'{c0}{r}',plan[f'{klas}|{k}']))
    out[ws.title]=cells
    missing=[k.split('|')[1] for k in plan if k.startswith(klas+'|') and k.split('|')[1] not in last]
    print(ws.title, len(cells)-1,'rijen; ontbreekt:',missing)
json.dump(out,open('cells_'+fn[-14:-5]+'.json','w'),ensure_ascii=False,indent=0)
