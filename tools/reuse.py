"""Small pure checks on authorized, sanitized inputs only."""

if __package__:
    from .risks import known
else:
    from risks import known


def compare(reference, candidate):
    result = {}
    for key in sorted(reference.keys() | candidate.keys()):
        old, new = reference.get(key), candidate.get(key)
        if old in (None, '', 'TBD') or new in (None, '', 'TBD'):
            result[key] = 'verify'
        elif old != new:
            result[key] = 'changed'
    return result


def durations(days, weekdays=(0,1,2,3,4), holidays=()):
    """Inclusive calendar windows to working days. No inferred productivity."""
    from datetime import date, timedelta
    result=[]
    for start,end in days:
        a,b = map(date.fromisoformat,(start,end))
        if a>b:
            raise ValueError('Reversed period')
        result.append(sum(x.weekday() in weekdays and x.isoformat() not in holidays
                          for x in (a+timedelta(days=i) for i in range((b-a).days+1))))
    return result


def preventive_checks(lessons, tags):
    return sorted({(r['tag'],r['check']) for r in lessons
                   if r.get('approved_for_reuse') is True and r.get('tag') in tags
                   and r.get('check') and known(r.get('basis'))})


def affected_hulls(links, document, revision):
    return sorted({r['hull'] for r in links if r['document']==document
                   and r.get('revision')!=revision and r.get('accessible') is True})
