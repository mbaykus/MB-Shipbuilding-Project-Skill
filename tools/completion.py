"""Read-only evidence index. A register review can never release field work."""
import argparse
from datetime import date
import json
from pathlib import Path
import re

if __package__:
    from .risks import charter, known, register
else:
    from risks import charter, known, register


def links(row, fields=('Related IDs',)):
    return {part.strip() for field in fields if known(row.get(field))
            for part in re.split('[,;]', row[field]) if part.strip()}


def findings(number, row, cutoff):
    issues = []
    if row.get('Status') != 'Closed':
        issues.append('Check status / Durumu incele')
    required = {
        5: ['Report and result'], 6: ['Installation check'], 7: ['Spec and result'],
        8: ['Test result and units'], 9: ['Plan rev and step','Result'],
        11: ['Verification and approver']
    }.get(number, [])
    if number == 9:
        if row.get('Point type','').casefold() in ('h','hold','hold point') or known(row.get('Space ID')):
            required = required + ['Release ref']
        if row.get('Result','').casefold() not in ('pass','accepted','uygun','kabul'):
            issues.append('Check inspection result / Muayene sonucunu doğrula')
    for key in ['Evidence','Updated',*required]:
        if not known(row.get(key)):
            issues.append('Missing / Eksik · '+key)
    for key in required:
        if re.search(r'(?i)\b(fail(?:ed)?|reject(?:ed)?|pending|not accepted|red|ret|uygun değil)\b',row.get(key,'')):
            issues.append('Check adverse result / Olumsuz sonucu incele · '+key)
    if known(row.get('Updated')) and date.fromisoformat(row['Updated'])>cutoff:
        issues.append('After cutoff / Kesim sonrası')
    return issues


def collect(records, anchors, scope, cutoff):
    selected = set(anchors)
    for key in anchors:
        selected.update(links(records[key][1]))
    for key,(num,row) in records.items():
        if num == 11 and row.get('Location') == scope:
            selected.add(key)
    # Include reverse punch links without following unrelated work into other scopes.
    targets = selected.copy()
    for key,(num,row) in records.items():
        if num == 11 and links(row) & targets:
            selected.add(key)
    index = []
    for key in sorted(selected):
        if key not in records:
            index.append(dict(id=key,issues=['Unresolved ID / Bağlantı doğrulanamadı']))
            continue
        num,row = records[key]
        index.append(dict(id=key,register=num,issues=findings(num,row,cutoff),
                          fields={k:row.get(k) for k in ('Status','Evidence','Updated','Owner','Due',
                                  'Next action','Result','Release ref','Severity','Verification and approver')
                                  if k in row}))
    return index


def spaces(records, scope, cutoff):
    anchors = [k for k,(num,row) in records.items() if num==9 and row.get('Space ID')==scope]
    index = collect(records,anchors,scope,cutoff)
    issues = []
    if len(anchors)!=1:
        issues.append('Verify one closure step / Tek kapatma adımını doğrula')
    permits = []
    for key in anchors:
        row = records[key][1]
        permits.append({k:row.get(k) for k in ('ID','Space type','Closure permit','Permit state')})
        if row.get('Space type') not in ('Tank','Block','Space'):
            issues.append('Verify location type / Mahal türünü doğrula')
        if row.get('Permit state')!='Issued' or not known(row.get('Closure permit')):
            issues.append('Verify current signed permit / Güncel imzalı izni doğrula')
    work = [r for r in index if r.get('register') in (5,6,7,8)]
    if not work:
        issues.append('Missing work links / İş bağlantıları eksik')
    return dict(permits=permits,linked_work=len(work),
                closed_with_fields=sum(not r['issues'] for r in work),issues=issues,index=index)


MODES = {'spaces':((5,6,7,8,9,11),spaces)}


def review(root,hull,cutoff,mode,scopes):
    charter(root,hull)
    numbers, handler = MODES[mode]
    records = {}
    for num in numbers:
        for row in register(root,num):
            key = row['ID']
            if key in records:
                raise ValueError('Duplicate ID · '+key)
            records[key] = num,row
    output = []
    for scope in dict.fromkeys(scopes):
        if not known(scope):
            raise ValueError('Missing scope ID')
        result = handler(records,scope,cutoff)
        result['attention_ids'] = [r['id'] for r in result['index'] if r['issues']]
        output.append(dict(scope=scope,**result))
    return dict(hull=hull,cutoff=cutoff.isoformat(),mode=mode,reviews=output,
                limit='Review only, verify authority / Yalnız inceleme, yetkili kararı gerekir')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=MODES)
    p.add_argument('tracker',type=Path)
    p.add_argument('hull')
    p.add_argument('cutoff',type=date.fromisoformat)
    p.add_argument('scopes',nargs='+')
    a=p.parse_args()
    try:
        print(json.dumps(review(a.tracker,a.hull,a.cutoff,a.mode,a.scopes),ensure_ascii=False,indent=2))
    except (ValueError,OSError) as exc:
        p.error(str(exc))
