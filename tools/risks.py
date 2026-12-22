"""Read-only screening of plain pipe tables from one private hull tracker."""
from datetime import date, timedelta
from pathlib import Path
import argparse
import json
import re


def known(value):
    return (value or '').strip().casefold() not in ('','tbd','unknown','n/a','-','bilinmiyor')


def cells(line):
    return [v.strip().replace(r'\|','|') for v in re.split(r'(?<!\\)\|',line.strip()[1:-1])]


def register(root, number):
    paths=list(root.glob(f'{number:02}-*.md'))
    if len(paths)!=1 or paths[0].is_symlink():
        raise ValueError(f'Expected one regular register {number:02}')
    rows=[]
    header=[]
    started=False
    for line in paths[0].read_text(encoding='utf8').splitlines():
        if not line.startswith('|'):
            if started:
                break
            continue
        parts=cells(line)
        if not started:
            if parts[0]=='ID' and 'Evidence' in parts and 'Status' in parts:
                header=parts
                started=True
            continue
        if not line.rstrip().endswith('|') or len(parts)!=len(header):
            raise ValueError('Unexpected table layout')
        if not any(parts) or parts[0].startswith('---'):
            continue
        if not known(parts[0]) or any(r['ID']==parts[0] for r in rows):
            raise ValueError('Missing or duplicate ID')
        rows.append(dict(zip(header,parts)))
    if not started:
        raise ValueError('Missing table')
    return rows


def charter(root,hull):
    if root.is_symlink() or not known(hull):
        raise ValueError('Confirm workspace')
    risks=register(root,0)
    rows=[cells(x) for x in next(root.glob('00-*.md')).read_text(encoding='utf8').splitlines()
          if x.startswith('| Hull ID and yard |')]
    if len(rows)!=1 or rows[0][1]!=hull:
        raise ValueError('Confirm exact charter hull')
    return risks


def active(row):
    return row.get('Status') not in ('Closed','Cancelled')


def score(probability,impact):
    def level(value):
        if not known(str(value)) or value is None:
            return None
        if str(value) not in ('1','2','3','4','5'):
            raise ValueError('Use approved levels 1–5')
        return int(value)
    p,i=level(probability),level(impact)
    return p*i if p and i else None


def band(value):
    if value is None:
        return 'Unrated'
    return 'Critical' if value>=20 else 'High' if value>=10 else 'Moderate' if value>=5 else 'Low'


def matrix(rows):
    grid=[[[] for _ in range(5)] for _ in range(5)]
    pending=[]
    for row in rows:
        if not active(row):
            continue
        p,i=row.get('Probability'),row.get('Impact')
        if score(p,i) is None:
            pending.append(row['ID'])
        else:
            grid[int(p)-1][int(i)-1].append(row['ID'])
    return dict(grid=grid,unrated=pending)


def gap(later, earlier):
    if not known(later) or not known(earlier):
        return None
    return (date.fromisoformat(later)-date.fromisoformat(earlier)).days


def schedule(row):
    if known(row.get('Actual')) or not active(row):
        return None
    days=gap(row.get('Forecast'),row.get('Baseline'))
    if days is None:
        return 'Verify dates'
    if days>0:
        return f'Forecast +{days} calendar days'


def supply(row):
    if not active(row):
        return None
    days=gap(row.get('Promised arrival'),row.get('Required on site'))
    if days is None:
        return 'Verify supply dates'
    if days>0:
        return f'Promised {"1 day" if days==1 else str(days)+" days"} after need. Verify receipt'
    if days==0:
        return 'No arrival buffer'


def technical(number,row):
    if number==9 and row.get('Point type','').casefold() in ('h','hp','hold','hold point'):
        if not known(row.get('Release ref')):
            return 'Escalate: hold without release evidence'
    if number==11 and row.get('Status')=='Closed' and not known(row.get('Verification and approver')):
        return 'Verify closure evidence'
    if active(row):
        return {2:'Check drawing release and distribution',3:'Check class or TQ disposition',
                9:'Check inspection and attendance',11:'Check finding and containment'}[number]


def actions(row,cutoff):
    fields=['Mitigation','Owner','Due','Next action','Evidence','Residual risk']
    missing=[key for key in fields if not known(row.get(key))]
    if not active(row):
        return dict(missing=missing, timing='Check closure' if 'Evidence' in missing else 'Inactive')
    days=gap(row.get('Due'),cutoff)
    timing=('Undated' if days is None else 'Overdue' if days<0 else
            'Today' if days==0 else 'Next 7 days' if days<=7 else 'Later')
    return dict(missing=missing,timing=timing)
