"""Read-only notice, extension and guarantee screening for one authorized hull."""
import argparse
from datetime import date, timedelta
import json
from pathlib import Path

if __package__:
    from .review import charter, register, day, known, common
else:
    from review import charter, register, day, known, common


def days(row, key):
    text = row.get(key)
    if known(text):
        if not text.isascii() or not text.isdigit() or int(text)>36500:
            raise ValueError(row['ID']+' · '+key)
        return int(text)


def notice(row, letters, cutoff):
    flags = []
    trigger = day(row,'Trigger date')
    period = days(row,'Notice days')
    count = row.get('Counting')
    candidate = None
    if trigger and period is not None and count in ('Include','Exclude') and known(row.get('Clause')):
        if period == 0 and count == 'Include':
            raise ValueError('Ambiguous inclusive zero-day period')
        candidate = trigger + timedelta(days=period-int(count=='Include'))
    due = day(row,'Notice deadline')
    link = row.get('Notice ID')
    letter = letters.get(link)
    if known(link) and (not letter or letter.get('Status')=='Cancelled'):
        flags.append('check notice link / ihbar bağlantısını incele')
        letter = None
    letter = letter or {}
    deadlines = {d for d in (due,day(letter,'Notice deadline'),candidate) if d}
    if len(deadlines)>1:
        flags.append('conflicting dates / tarihleri uzlaştır')
    if not deadlines:
        flags.append('verify deadline / ihbar tarihini doğrula')
    earliest = min(deadlines) if deadlines else None
    served = day(letter,'Service date')
    proof = letter.get('Service proof')
    recorded = bool(served and served<=cutoff and known(proof) and (not trigger or served>=trigger))
    kind = ' '.join((letter.get('Type') or '').casefold().replace('i\u0307','i').split())
    documented = recorded and kind in {
        'notice','formal notice','contractual notice','ihbar','bildirim','tebligat'}
    if recorded:
        flags.append('verify clause, recipient and method / madde, alıcı ve yöntemi doğrula')
    if not documented:
        flags.append('verify service / tebliği doğrula')
    if earliest and (served if documented else cutoff)>earliest:
        flags.append('review elapsed date / geçen tarihi incele')
    requested = days(row,'Requested EOT')
    granted = days(row,'Granted EOT')
    if granted is not None and not known(row.get('Decision ref')):
        flags.append('missing decision / karar eksik')
        granted = None
    return common(row,cutoff) | {
        'clause':row.get('Clause'),'trigger':trigger,'calculated':candidate,'recorded':due,
        'notice_id':link,'letter_deadline':day(letter,'Notice deadline'),
        'days_to_earliest':(earliest-cutoff).days if earliest else None,
        'service_date':served,'service_proof':proof,'service_recorded':recorded,
        'service_documented':documented,'service_type':kind or None,
        'contractual_service':'Review required / İnceleme gerekli',
        'requested_days':requested,'decision_backed_days':granted,'decision':row.get('Decision ref'),
        'review':flags}


def review(root,hull,cutoff):
    charter(root,hull)
    letters = {r['ID']:r for r in register(root,13)}
    claims = [notice(r,letters,cutoff) for r in register(root,12)
              if r.get('Status')!='Cancelled' and any(known(r.get(k)) for k in
              ('Clause','Notice deadline','Trigger date','Notice days','Notice ID','Requested EOT','Granted EOT'))]
    # The claim already displays the linked notice. Keep independent letters
    # and conflicting dates visible even on the same calendar day.
    linked = {(c['notice_id'],c['letter_deadline']) for c in claims
              if c['letter_deadline'] and all(d is None or d==c['letter_deadline']
                                             for d in (c['recorded'],c['calculated']))}
    events = []
    for r in letters.values():
        if r.get('Status')=='Cancelled':
            continue
        for key in ('Renew by','Guarantee expiry','Notice deadline'):
            when = day(r,key)
            if key=='Notice deadline' and (r['ID'],when) in linked:
                continue
            if when:
                events.append(common(r,cutoff) | {'event':key,'date':when,'days_left':(when-cutoff).days})
    return dict(hull=hull,cutoff=cutoff,claims=claims,events=sorted(events,key=lambda x:x['date']))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('tracker',type=Path)
    p.add_argument('hull')
    p.add_argument('cutoff',type=date.fromisoformat)
    a=p.parse_args()
    try:
        print(json.dumps(review(a.tracker,a.hull,a.cutoff),default=str,ensure_ascii=False,indent=2))
    except (ValueError,OSError,OverflowError) as exc:
        p.error(str(exc))
