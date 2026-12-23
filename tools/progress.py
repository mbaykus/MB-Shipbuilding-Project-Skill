"""Read-only earned value and physical progress for one approved scope."""
import argparse
import json
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

if __package__:
    from .risks import known
    from .wbs import validate, canonical
else:
    from risks import known
    from wbs import validate, canonical


def required(value, key):
    if not isinstance(value, str) or not known(value):
        raise ValueError('Missing ' + key)
    return value.strip()


def amount(value, key):
    try:
        n = Decimal(str(value))
    except InvalidOperation:
        raise ValueError('Check ' + key) from None
    if not n.is_finite() or n < 0:
        raise ValueError('Check ' + key)
    return n


def packages(data, wbs=None):
    hull = required(data.get('hull'), 'hull')
    required(data.get('scope'), 'scope')
    required(data.get('baseline'), 'baseline')
    date.fromisoformat(required(data.get('cutoff'), 'cutoff'))
    items = {}
    for row in data.get('items', []):
        key = canonical(required(row.get('id'), 'package ID'))
        if key in items or row.get('hull', hull) != hull:
            raise ValueError('Duplicate package or different hull: ' + key)
        for field in ('baseline','cutoff','scope'):
            if field in row and row[field] != data[field]:
                raise ValueError(f'Conflicting {field} / Bağlam uyuşmazlığı · {key}')
        items[key] = row
    if not items:
        raise ValueError('No work packages')
    if wbs is not None:
        nodes = validate(wbs, hull)
        parents = {canonical(r['Parent']) for r in wbs if r.get('Parent')}
        leaves = {canonical(r['Package']) for k, r in nodes.items() if k not in parents and r.get('Package')}
        if any(not r.get('Package') for k, r in nodes.items() if k not in parents) or leaves != items.keys():
            raise ValueError('Match all leaf packages to the snapshot')
    return items


def ratio(x, y):
    return x / y if y else None


def rounded(n, digits=2):
    return None if n is None else float(round(n, digits))


def progress(data, costs=False, wbs=None):
    items = packages(data, wbs)
    required(data.get('weight_basis'), 'approved weight basis')
    weights = {k: amount(r.get('weight_pct'), k+' weight') for k,r in items.items()}
    if sum(weights.values()) != 100:
        raise ValueError('Physical weights must total 100%')
    planned = earned = covered = Decimal(0)
    bac = pv = ev = ac = Decimal(0)
    missing_actuals = []
    detail = []
    if costs:
        currency = required(data.get('currency'), 'currency')
        required(data.get('cost_basis'), 'cost basis')
    for key, row in items.items():
        unit = required(row.get('unit'), key+' unit')
        total = amount(row.get('total'), key+' total')
        target = amount(row.get('planned'), key+' planned')
        done = row.get('accepted')
        if total == 0 or target > total:
            raise ValueError('Invalid baseline quantities: '+key)
        if row.get('accepted_unit', unit) != unit or row.get('planned_unit', unit) != unit:
            raise ValueError('Different quantity units: '+key)
        fraction = None
        if done is not None:
            qty = amount(done, key+' accepted')
            if qty > total:
                raise ValueError('Review out-of-scope quantity: '+key)
            if qty:
                required(row.get('evidence'), key+' acceptance reference')
                if row.get('accepted_on') and date.fromisoformat(row['accepted_on']) > date.fromisoformat(data['cutoff']):
                    raise ValueError('Acceptance after cutoff: '+key)
            fraction = qty / total
            covered += weights[key]
            earned += weights[key]*fraction
        planned += weights[key]*target/total
        detail.append(dict(package=row['id'], unit=unit, planned_pct=rounded(100*target/total),
                           physical_pct=rounded(100*fraction) if fraction is not None else None,
                           evidence=row.get('evidence')))
        if costs:
            if row.get('currency',currency) != currency:
                raise ValueError('Different currencies')
            budget = amount(row.get('budget'), key+' budget')
            bac += budget
            pv += budget*target/total
            if fraction is not None:
                ev += budget*fraction
            if row.get('actual_cost') is None:
                missing_actuals.append(row['id'])
            else:
                ac += amount(row['actual_cost'], key+' actual cost')
    complete = all(r.get('accepted') is not None for r in items.values())
    out = dict(hull=data['hull'],scope=data['scope'],cutoff=data['cutoff'],baseline=data['baseline'],
               coverage_pct=rounded(covered),planned_pct=rounded(planned),
               physical_pct=rounded(earned) if complete else None,
               variance_pp=rounded(earned-planned) if complete else None,packages=detail)
    if costs:
        cpi = ratio(ev,ac) if complete and not missing_actuals else None
        forecast = ratio(bac,cpi) if cpi and bac else None
        out['evm'] = dict(currency=currency, BAC=rounded(bac), PV=rounded(pv),
                          EV=rounded(ev) if complete else None, AC=None if missing_actuals else rounded(ac),
                          SPI=rounded(ratio(ev,pv),4) if complete else None, CPI=rounded(cpi,4),
                          SV=rounded(ev-pv) if complete else None,
                          CV=rounded(ev-ac) if complete and not missing_actuals else None,
                          EAC_constant_CPI=rounded(forecast),
                          ETC_constant_CPI=rounded(forecast-ac) if forecast is not None else None,
                          VAC_constant_CPI=rounded(bac-forecast) if forecast is not None else None,
                          missing_actuals=missing_actuals)
    return out


def read(path):
    return json.loads(path.read_text(encoding='utf8'),parse_float=Decimal)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot',type=Path)
    parser.add_argument('--wbs',type=Path)
    parser.add_argument('--costs',action='store_true')
    args=parser.parse_args()
    try:
        result=progress(read(args.snapshot),args.costs,read(args.wbs) if args.wbs else None)
    except (ValueError,KeyError,TypeError,OSError,AttributeError) as error:
        parser.error(str(error))
    print(json.dumps(result,ensure_ascii=False,indent=2))
