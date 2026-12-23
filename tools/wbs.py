"""Validate literal WBS records for one hull. Keep local codes unchanged."""
from pathlib import Path
import argparse
import json
import re

if __package__:
    from .risks import known
else:
    from risks import known

FIELDS = ['Hull','Code','Parent','Title']

FIELDS += ['Block', 'Zone', 'Space']
FIELDS += ['System', 'Subsystem']
FIELDS += ['Tag']
FIELDS += ['Package', 'Discipline', 'Owner', 'Due', 'Status', 'Evidence', 'CostCode']
FIELDS += ['Predecessors']
FIELDS += ['YardCode']

def canonical(text):
    return text.strip().casefold()


def validate(rows, hull):
    nodes = {}
    equipment = {}
    packages = set()
    yard = {}
    if not hull or not rows:
        raise ValueError('Missing hull or rows')
    for row in rows:
        if set(row)-set(FIELDS):
            raise ValueError('Unexpected columns')
        if any(not isinstance(v,str) or v!=v.strip() or any(c in v for c in '|\n\r') for v in row.values()):
            raise ValueError('Use trimmed single-line text')
        if row.get('Hull')!=hull or not row.get('Title') or not row.get('Code'):
            raise ValueError('Check hull, code and title')
        if row.get('Subsystem') and not row.get('System'):
            raise ValueError('Missing system')
        if row.get('Tag'):
            tag = canonical(row['Tag'])
            system = canonical(row.get('System',''))
            if not system or equipment.setdefault(tag,system)!=system:
                raise ValueError('Check tag and primary system')
        if row.get("Package"):
            from datetime import date
            key = canonical(row["Package"])
            if key in packages or not row.get("Discipline"):
                raise ValueError("Check package ID and discipline")
            packages.add(key)
            if row.get("Due"):
                date.fromisoformat(row["Due"])
            if row.get("Status")=="Closed" and not known(row.get("Evidence")):
                raise ValueError("Missing completion evidence")
        key = canonical(row['Code'])
        if key in nodes:
            raise ValueError('Repeated code '+key)
        if row.get("YardCode"):
            alias=canonical(row["YardCode"])
            if yard.setdefault(alias,key)!=key:
                raise ValueError("Conflicting local code")
        nodes[key]=row
    verify_graph({key:[canonical(row['Parent'])] if row.get('Parent') else [] for key,row in nodes.items()})
    dependencies(list(nodes.values()))
    return nodes


def verify_graph(edges):
    from graphlib import TopologicalSorter
    unknown={item for values in edges.values() for item in values if item not in edges}
    if unknown:
        raise ValueError('Unresolved links '+str(sorted(unknown)))
    return list(TopologicalSorter(edges).static_order())


def select(rows, **filters):
    for field in filters:
        if field not in FIELDS:
            raise ValueError(field)
    return [r for r in rows if all(canonical(r.get(k,'')) in {canonical(v) for v in values}
                                   for k,values in filters.items())]


def dependencies(rows):
    edges={}
    for row in rows:
        if row.get('Predecessors') and not row.get('Package'):
            raise ValueError('Missing dependent package')
        if row.get('Package'):
            edges[canonical(row['Package'])]=[canonical(x) for x in row.get('Predecessors','').split(',') if x.strip()]
    verify_graph(edges)
    return edges


def blockers(rows, package):
    edges=dependencies(rows)
    pending={canonical(r['Package']) for r in rows if r.get('Package') and
             (r.get('Status')!='Closed' or not known(r.get('Evidence')))}
    key=canonical(package)
    seen=set()
    stack=edges[key][:]
    while stack:
        dep=stack.pop()
        if dep not in seen:
            stack.extend(edges[dep])
            seen.add(dep)
    return sorted(seen & pending)


def from_excel(path, hull, sheet='WBS'):
    import zipfile
    from datetime import date,timedelta
    from xml.etree import ElementTree
    if __package__:
        from .document_control import read_rows
    else:
        from document_control import read_rows
    if sheet!='WBS':
        raise ValueError('Only the WBS sheet can be imported')
    rows=read_rows(path,sheet,first=5,text_columns='ABCEFGHIJKQRS')
    columns={chr(i+65):v for i,v in enumerate(FIELDS)}
    if not rows or rows[0]!=columns:
        raise ValueError('Use the unchanged MB-WBS header row')
    with zipfile.ZipFile(path) as z:
        props=ElementTree.fromstring(z.read('xl/workbook.xml')).find('{*}workbookPr')
        old=props is not None and props.get('date1904') in ('true','1')
    records=[]
    for values in rows[1:]:
        if set(values)-set(columns):
            raise ValueError('Extra column')
        row={columns[k]:v for k,v in values.items()}
        if 'Due' in row:
            if re.fullmatch(r'\d+(?:\.0+)?',row['Due']):
                days=int(float(row['Due']))
                if not old and days<=60:
                    raise ValueError('Ambiguous date')
                epoch=date(1904,1,1) if old else date(1899,12,30)
                row['Due']=(epoch+timedelta(days=days)).isoformat()
            date.fromisoformat(row['Due'])
        records.append(row)
    validate(records,hull)
    return records


def publish(file, data):
    encoded=json.dumps(data,ensure_ascii=False,indent=2)+'\n'
    if file.is_symlink():
        raise ValueError('Linked destination')
    if file.exists() and file.read_text(encoding='utf8')==encoded:
        return 'unchanged'
    with file.open('x',encoding='utf8') as stream:
        stream.write(encoded)
    return 'created'


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workbook',type=Path)
    parser.add_argument('hull')
    parser.add_argument('--block',action='append')
    parser.add_argument('--discipline',action='append')
    parser.add_argument('--blocked-by')
    parser.add_argument('--save-new',type=Path)
    a=parser.parse_args()
    data=from_excel(a.workbook,a.hull)
    selected=select(data,**{k:v for k,v in [('Block',a.block),('Discipline',a.discipline)] if v})
    preview={'hull':a.hull,'total':len(data),'rows':selected}
    if a.blocked_by:
        preview['predecessors_to_check']=blockers(data,a.blocked_by)
    if a.save_new:
        if a.block or a.discipline or a.blocked_by:
            parser.error('Save only the entire validated tree')
        preview['saved']=publish(a.save_new,data)
    print(json.dumps(preview,indent=2,ensure_ascii=False))
