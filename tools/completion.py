"""Read-only evidence index. A register review can never release field work."""
import argparse
from graphlib import CycleError, TopologicalSorter
from datetime import date
import json
from pathlib import Path
import re

if __package__:
    from .risks import charter, known, register, hold_point, RESULT_FIELDS, clear_result
else:
    from risks import charter, known, register, hold_point, RESULT_FIELDS, clear_result


def links(row, fields=('Related IDs',)):
    return {part.strip() for field in fields if known(row.get(field))
            for part in re.split('[,;]', row[field]) if part.strip()}


def findings(number, row, cutoff):
    issues = []
    if row.get('Status') != 'Closed':
        issues.append('Check status / Durumu incele')
    required = {
        **{n:[field] for n,field in RESULT_FIELDS.items()},
        9: ['Plan rev and step','Result'],
        10: ['Procedure rev',RESULT_FIELDS[10]],
        11: ['Verification and approver']
    }.get(number, [])
    if number == 9:
        if hold_point(row) or known(row.get('Space ID')):
            required = required + ['Release ref']
        if row.get('Result','').casefold() not in ('pass','accepted','uygun','kabul'):
            issues.append('Check inspection result / Muayene sonucunu doğrula')
    if number in RESULT_FIELDS and not clear_result(row.get(RESULT_FIELDS[number])):
        issues.append('Verify verdict / Deney sonucunu doğrula' if number == 10
                      else 'Verify work result / İmalat sonucunu doğrula')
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
        selected.update(links(records[key][1], ('Related IDs','Prerequisite IDs','Retest ID')))
    for key,(num,row) in records.items():
        if num == 11 and row.get('Location') == scope:
            selected.add(key)
    # Include reverse punch links without following unrelated work into other scopes.
    targets = selected.copy()
    for key in targets:
        if key in records and records[key][0] in (5,6,7,8,9):
            for ref in links(records[key][1]):
                if (ref in records and records[ref][0]==11) or ref.startswith('NCR-'):
                    selected.add(ref)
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
                                  'Next action','Package ID','Stage','Stage date','Signed ref',
                                  'Receiving party','Dossier ref','Witness and verdict','Retest ID',
                                  'Measured','Target and units','Procedure rev','Prerequisite IDs','Test pack','Reinstatement',
                                  'Turnover','Related IDs','Result','Release ref','Severity','Verification and approver')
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


def handover(records, scope, cutoff):
    anchors = [k for k,(num,r) in records.items() if num==10 and r.get('Package ID')==scope]
    index = collect(records,anchors,scope,cutoff)
    by_id = {r['id']:r for r in index}
    issues = []
    for item in index:
        if item.get('register')==6:
            for field in ('Test pack','Reinstatement'):
                if not known(item['fields'].get(field)):
                    item['issues'].append('Check applicability / Uygulanabilirliği incele · '+field)
    stages = {'MC':[], 'COM':[], 'HO':[]}
    dates = {k:[] for k in stages}
    for key in anchors:
        row = records[key][1]
        stage = row.get('Stage')
        gaps = by_id[key]['issues']
        if stage not in stages:
            gaps.append('Verify stage / Aşamayı doğrula')
            continue
        stages[stage].append(key)
        needed = ['Stage date','Signed ref']
        if stage=='HO':
            needed += ['Receiving party','Dossier ref']
        if stage=='COM':
            needed += ['Measured','Target and units']
            values = [row.get(k,'') for k in ('Measured','Target and units')]
            if all(known(v) for v in values) and len({' '.join(v.split()) for v in values})>1:
                gaps.append('Compare with approved tolerance / Onaylı toleransla karşılaştır')
        for field in needed:
            if not known(row.get(field)):
                gaps.append('Missing / Eksik · '+field)
        if known(row.get('Stage date')):
            when = date.fromisoformat(row['Stage date'])
            dates[stage].append(when)
            if when>cutoff:
                gaps.append('Future stage / Gelecek aşama')
        for target in links(row,('Prerequisite IDs','Retest ID','Related IDs')):
            if target not in records:
                continue
            num,linked = records[target]
            if num==10 and linked.get('Package ID')!=scope:
                gaps.append('Check package boundary / Paket sınırını incele · '+target)
            if target==key:
                gaps.append('Self link / Kendi kaydına bağlantı')
        if known(row.get('Retest ID')):
            target = row['Retest ID']
            if target not in anchors:
                gaps.append('Check retest link / Tekrar deneyini doğrula')
            elif records[target][1].get('Stage')!=stage:
                gaps.append('Different retest stage / Tekrar deneyi aşaması farklı')
    scope_ids = set(anchors)
    for field, label in [('Prerequisite IDs','Prerequisite cycle / Ön koşul döngüsü'),
                         ('Retest ID','Retest cycle / Tekrar deneyi döngüsü')]:
        graph = {key:sorted(links(records[key][1],(field,)) & scope_ids)
                 for key in sorted(anchors)}
        try:
            TopologicalSorter(graph).prepare()
        except CycleError as err:
            chain = err.args[1]
            issues.append(label+' · '+' → '.join(chain))
            for key in set(chain):
                by_id[key]['issues'].append('Cyclic dependency / Döngüsel bağımlılık')
    for stage, ids in stages.items():
        if not ids:
            issues.append('Missing stage / Eksik aşama · '+stage)
    for left,right in [('MC','COM'),('COM','HO'),('MC','HO')]:
        if dates[left] and dates[right] and max(dates[left])>min(dates[right]):
            issues.append('Check sequence / Sırayı incele · '+left+' → '+right)
    for num in (6,9):
        if not any(item.get('register')==num for item in index):
            issues.append(f'Check links / Bağlantıları incele · {num:02}')
    return dict(stages=stages,issues=issues,index=index,
                measurement_scope='Technical limits not checked / Teknik sınırlar doğrulanmadı')


MODES = {'spaces':((5,6,7,8,9,11),spaces), 'handover':((6,9,10,11),handover)}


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
