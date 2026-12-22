"""Validate literal WBS records for one hull. Keep local codes unchanged."""
from pathlib import Path
import argparse
import json
import re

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
            if row.get("Status")=="Closed" and not row.get("Evidence"):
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
             (r.get('Status')!='Closed' or not r.get('Evidence'))}
    key=canonical(package)
    seen=set()
    stack=edges[key][:]
    while stack:
        dep=stack.pop()
        if dep not in seen:
            stack.extend(edges[dep])
            seen.add(dep)
    return sorted(seen & pending)
