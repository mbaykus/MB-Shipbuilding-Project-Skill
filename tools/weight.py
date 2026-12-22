"""Read-only mass moment reconciliation. Never determines stability acceptance."""
import argparse
from datetime import date
from decimal import Decimal
import json
from pathlib import Path

if __package__:
    from .progress import read, required
    from .risks import charter, register
else:
    from progress import read, required
    from risks import charter, register


def number(value):
    if type(value) not in (int, float, Decimal):
        raise ValueError('Expected numeric tonnes or metres')
    n = Decimal(str(value))
    if not n.is_finite() or abs(n)>10**8 or n.as_tuple().exponent < -9:
        raise ValueError('Check range and precision')
    return n


def vector(raw):
    if not isinstance(raw,list) or len(raw)!=3:
        raise ValueError('Expected [LCG, TCG, VCG]')
    return list(map(number,raw))


def mass(row):
    n = number(row['mass'])
    if n<=0:
        raise ValueError('Use positive tonnes and a separate operation')
    return n


def stated(row, key):
    text=required(row.get(key),key)
    if text.casefold() in ('-','bilinmiyor'):
        raise ValueError(key)
    return text


def calculate(data, root=None):
    hull = stated(data,'hull')
    cutoff = date.fromisoformat(data['cutoff'])
    base = data['baseline']
    for field in ('hull','units','condition','datum'):
        if field in base and base[field]!=data.get(field):
            raise ValueError('Mixed baseline '+field)
    start = date.fromisoformat(base['date'])
    ref = stated(base,'ref')
    if start>cutoff or data['units']!='t,m':
        raise ValueError('Check baseline date or units')
    context = {k:stated(data,k) for k in ('condition','datum')}
    if root:
        charter(root,hull)
        drawings = {r['ID']:r for r in register(root,2) if r.get('Status')!='Cancelled'}
        trials = {r['ID'] for r in register(root,10) if r.get('Status')!='Cancelled'}
    stability = data.get('stability') or {}
    warnings = []
    for key in ('ref','approval','trial'):
        try:
            stated(stability,key)
        except ValueError:
            warnings.append('Missing stability reference / stabilite kaydı eksik · '+key)
    if root and stability.get('trial') not in trials:
        warnings.append('Check register 10 / 10 kaydını doğrula')
    initial = current = mass(base)
    origin = vector(base['cg'])
    moments = [initial*x for x in origin]
    seen = set()
    trace = []
    if not isinstance(data['changes'],list):
        raise ValueError('Expected change list')
    for row in sorted(data['changes'], key=lambda item: date.fromisoformat(item['date'])):
        key = stated(row,'id')
        drawing = stated(row,'drawing')
        rev = stated(row,'rev')
        evidence = stated(row,'evidence')
        when = date.fromisoformat(row['date'])
        if key.casefold() in seen or not start<when<=cutoff:
            raise ValueError('Duplicate or outside baseline interval · '+key)
        seen.add(key.casefold())
        if root and drawings.get(drawing,{}).get('Rev')!=rev:
            raise ValueError('Check register 02 revision · '+key)
        for field in ('hull','units','condition','datum'):
            if row.get(field,data[field])!=data[field]:
                raise ValueError('Mixed '+field)
        op = row['operation']
        expected = {'add':{'to'},'remove':{'from'},'move':{'from','to'}}
        if op not in expected or set(row)&{'from','to'} != expected[op]:
            raise ValueError('Check operation and coordinates · '+key)
        m = mass(row)
        if (op == 'move' and m>current) or (op == 'remove' and m>=current):
            raise ValueError('Check mass before change · '+key)
        before = vector(row.get('from',[0,0,0]))
        after = vector(row.get('to',[0,0,0]))
        delta = {'add':m, 'remove':-m, 'move':Decimal(0)}[op]
        current += delta
        change = [m*(b-a) for a,b in zip(before,after)]
        moments = [x+y for x,y in zip(moments,change)]
        trace.append(dict(id=key,drawing=drawing,rev=rev,evidence=evidence,
                          delta_t=float(delta),moments_tm=list(map(float,change))))
    if current<=0:
        raise ValueError('Nonpositive final mass')
    cg = [x/current for x in moments]
    return dict(**context,hull=hull,cutoff=data['cutoff'],baseline=ref,
                initial_t=float(initial),delta_t=float(current-initial),final_t=float(current),
                axes=['LCG','TCG','VCG'],initial_m=list(map(float,origin)),
                final_m=[float(round(x,6)) for x in cg],
                shift_m=[float(round(x-y,6)) for x,y in zip(cg,origin)],
                changes=trace,stability_references={k:stability.get(k) for k in ('ref','trial','approval')},
                tracker_checked=bool(root),warnings=warnings,
                stability_status='Independent review required / Bağımsız inceleme gerekli')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('scenario',type=Path)
    p.add_argument('--tracker',type=Path)
    a=p.parse_args()
    try:
        print(json.dumps(calculate(read(a.scenario),a.tracker),ensure_ascii=False,indent=2))
    except (ValueError,TypeError,KeyError,OSError,AttributeError) as exc:
        p.error(str(exc))
