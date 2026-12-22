"""Read-only forward/backward CPM for one whole-day working calendar."""
import argparse
from datetime import date,timedelta
from graphlib import TopologicalSorter
import json
from pathlib import Path

if __package__:
    from .progress import packages,read,required
    from .wbs import canonical
else:
    from progress import packages,read,required
    from wbs import canonical


def integer(value, maximum=36500):
    if type(value) is not int or not 0 <= value <= maximum:
        raise ValueError('Expected nonnegative integer within calendar bounds')
    return value


class Calendar:
    def __init__(self, data):
        self.weekdays = {integer(x,7) for x in data['weekdays']}
        if not self.weekdays or 0 in self.weekdays:
            raise ValueError('Use ISO weekdays 1 to 7')
        self.closed = {date.fromisoformat(d) for d in data['holidays']}
        self.start = date.fromisoformat(data['start'])
        self.days = []
        self.cursor = self.start

    def day(self, offset):
        integer(offset)
        while len(self.days)<=offset:
            d = self.cursor
            self.cursor += timedelta(days=1)
            if d.isoweekday() in self.weekdays and d not in self.closed:
                self.days.append(d)
        return self.days[offset]

    def finish(self, boundary):
        # An event at the initial boundary occurs at start of the first workday.
        return self.day(max(0,boundary-1))


def offset(link, before, after):
    kind=link.get('type','FS')
    lag=integer(link.get('lag',0))
    if kind not in ('FS','SS','FF','SF'):
        raise ValueError('Unknown link type')
    return (before if kind[0]=='F' else 0) - (after if kind[1]=='F' else 0) + lag


def calculate(data, changes=None, wbs=None):
    items=packages(data,wbs)
    calendar=Calendar(data)
    required(data.get('logic_basis'),'logic basis')
    if calendar.start <= date.fromisoformat(data['cutoff']):
        raise ValueError('Start the remaining network after the cutoff')
    lengths={k:integer(row['duration']) for k,row in items.items()}
    for code,days in (changes or {}).items():
        k=canonical(code)
        if k not in items:
            raise ValueError('Unknown delayed activity')
        lengths[k]+=integer(days)
    pred={k:{} for k in items}
    succ={k:{} for k in items}
    for k,row in items.items():
        if 'predecessors' not in row or not isinstance(row['predecessors'],list):
            raise ValueError('State a predecessor list, even for root activities')
        for link in row['predecessors']:
            p=canonical(required(link.get('id'),'predecessor'))
            if p not in items:
                raise ValueError('Missing predecessor: '+p)
            shift=offset(link,lengths[p],lengths[k])
            pred[k][p]=succ[p][k]=max(shift,pred[k].get(p,shift))
    if wbs is not None:
        for row in wbs:
            key=canonical(row.get('Package',''))
            if key in items:
                links={canonical(v) for v in row.get('Predecessors','').split(',') if v.strip()}
                if links!=pred[key].keys():
                    raise ValueError('Reconcile WBS logic for '+key)
    order=list(TopologicalSorter(pred).static_order())
    early,late={},{}
    for k in order:
        early[k]=max([0]+[early[p]+d for p,d in pred[k].items()])
    finish=max(early[k]+lengths[k] for k in items)
    end_date=calendar.finish(finish)
    for k in reversed(order):
        late[k]=min([finish-lengths[k]]+[late[j]-d for j,d in succ[k].items()])
    result=dict(hull=data['hull'],scope=data['scope'],baseline=data['baseline'],
                cutoff=data['cutoff'],start=calendar.day(0).isoformat(),
                workdays=finish,finish=end_date.isoformat(),critical=[],driving_links=[],activities=[])
    if data.get('deadline'):
        deadline=date.fromisoformat(data['deadline'])
        result['deadline_variance_calendar_days']=(end_date-deadline).days
    for k in order:
        row=items[k]
        es,ls=early[k],late[k]
        ef,lf=es+lengths[k],ls+lengths[k]
        total=ls-es
        free=min([finish-ef]+[early[j]-d-es for j,d in succ[k].items()])
        if total==0:
            result['critical'].append(row['id'])
            for p,d in pred[k].items():
                if late[p]==early[p] and early[p]+d==es:
                    result['driving_links'].append([items[p]['id'],row['id']])
        start=calendar.day if lengths[k] else calendar.finish
        result['activities'].append(dict(id=row['id'],ES=es,EF=ef,LS=ls,LF=lf,
            early_start=start(es).isoformat(),early_finish=calendar.finish(ef).isoformat(),
            late_start=start(ls).isoformat(),late_finish=calendar.finish(lf).isoformat(),
            total_float=total,free_float=free))
    return result


def scenario(data, changes, wbs=None):
    base=calculate(data,wbs=wbs)
    after=calculate(data,changes,wbs)
    return dict(base=base,scenario=after,added_durations=changes,
                impact_workdays=after['workdays']-base['workdays'],
                impact_calendar_days=(date.fromisoformat(after['finish'])-
                                      date.fromisoformat(base['finish'])).days)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('network',type=Path)
    parser.add_argument('--wbs',type=Path)
    parser.add_argument('--extend',action='append',default=[],metavar='ID=DAYS')
    args=parser.parse_args()
    try:
        network=read(args.network)
        tree=read(args.wbs) if args.wbs else None
        changes={}
        for raw in args.extend:
            key,value=raw.rsplit('=',1)
            if canonical(key) in changes:
                raise ValueError('Duplicate extension')
            changes[canonical(key)]=integer(int(value))
        answer=scenario(network,changes,tree) if changes else calculate(network,wbs=tree)
        print(json.dumps(answer,ensure_ascii=False,indent=2))
    except (ValueError, TypeError, AttributeError, KeyError, OverflowError, OSError) as err:
        parser.error(str(err))
