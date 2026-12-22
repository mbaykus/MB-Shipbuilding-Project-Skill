"""Screen authorized tracker rows locally without changing the project."""
import argparse
from datetime import date
import json
from pathlib import Path

if __package__:
    from .risks import charter, known, register
else:
    from risks import charter, known, register


def day(row, field):
    if known(row.get(field)):
        try:
            return date.fromisoformat(row[field])
        except ValueError:
            raise ValueError(f"{row['ID']} · {field} · YYYY-MM-DD") from None


def common(row, cutoff):
    due = day(row, 'Due')
    return {k: row.get(k) or 'TBD' for k in
            ('ID','Status','Owner','Due','Next action','Evidence','Related IDs')} | {
            'overdue': due < cutoff if due and row.get('Status') not in ('Closed','Cancelled') else None}


def rules(row, cutoff):
    effective = day(row,'Effective')
    threshold = day(row,'Threshold')
    event = day(row,'Event date')
    required = ['Authority','Rule or spec and edition','Effective','Trigger','Threshold',
                'Event date','Evidence','Written ref','Disposition']
    missing = [key for key in required if not known(row.get(key))]
    trigger = row.get('Trigger','').casefold()
    simple = trigger in ('contract','keel','delivery')
    match = event >= threshold if simple and threshold and event else None
    decision = row.get('Applicability')
    flags = []
    if not simple:
        flags.append('manual trigger review / koşulu elle incele')
    if missing or decision not in ('Applies','Excluded'):
        flags.append('verify source and written decision / kaynak ve yazılı kararı doğrula')
    if match is not None and decision in ('Applies','Excluded') and match != (decision=='Applies'):
        flags.append('reconcile exception / istisnayı incele')
    if event and event > cutoff:
        flags.append('future event / ileri tarihli olay')
    if row.get('Status')=='Closed' and flags:
        flags.append('review closure / kapanışı incele')
    return common(row, cutoff) | {k:row.get(k) or 'TBD' for k in required} | {
        'in_force_by_cutoff': effective <= cutoff if effective else None,
        'event_at_or_after_threshold':match, 'recorded_scope':decision or 'TBD',
        'missing':missing, 'review':flags}


MODES = {'rules':(3,rules)}


def screen(root, hull, cutoff, mode):
    charter(root,hull)
    number, evaluate = MODES[mode]
    rows = register(root,number)
    return {'hull':hull,'cutoff':cutoff.isoformat(),'register':number,
            'rows':[evaluate(r,cutoff) for r in rows if r.get('Status')!='Cancelled']}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=MODES)
    p.add_argument('tracker',type=Path)
    p.add_argument('hull')
    p.add_argument('cutoff',type=date.fromisoformat)
    args = p.parse_args()
    try:
        print(json.dumps(screen(args.tracker,args.hull,args.cutoff,args.mode),ensure_ascii=False,indent=2))
    except (ValueError, OSError, OverflowError) as err:
        p.error(str(err))
