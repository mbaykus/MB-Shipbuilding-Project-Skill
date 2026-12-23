"""Screen authorized tracker rows locally without changing the project."""
import argparse
import sys
from datetime import date, timedelta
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


def order_window(row, cutoff):
    """Independent of delivery promises. Keep the recorded and derived dates."""
    if row.get('Status') in ('Cancelled','Closed') or not any(
            known(row.get(k)) for k in ('Lead days','Latest order','Order date')):
        return None
    notes = []
    result = dict(state='unknown', deadline=None, calculated=None, recorded=None,
                  days_late=None, notes=notes)

    def fail(key, expected):
        raise ValueError(f"{row.get('ID')} {key}: expected {expected} / Beklenen {expected}")

    def when(key):
        raw = row.get(key)
        if known(raw):
            try:
                value = date.fromisoformat(raw)
                if value.isoformat() == raw:
                    return value
            except ValueError:
                pass
            fail(key,'YYYY-MM-DD')

    def days(key):
        raw = row.get(key)
        if known(raw):
            if not raw.isascii() or not raw.isdigit() or len(raw)>8 or int(raw)>36500:
                fail(key,'0–36500 calendar days / tam takvim günü')
            return int(raw)

    manual = None
    try:
        manual = when('Latest order')
        ordered = when('Order date')
        lead = days('Lead days')
        calculated = None
        if lead is not None:
            required = when('Required on site')
            inspection = days('Inspection days')
            if required:
                calculated = required - timedelta(days=lead)
                if inspection is None:
                    notes.append('Inspection excluded / muayene payı hariç')
                else:
                    calculated -= timedelta(days=inspection)
            else:
                notes.append('Required on site missing / sahada gereken tarih eksik')
        result.update(calculated=str(calculated) if calculated else None,
                      recorded=str(manual) if manual else None)
        if manual and calculated and manual != calculated:
            notes.append(f'Conflicting deadlines / Farklı tarihler · Latest order {manual} · calculated / hesap {calculated}')
        limit = min((d for d in (manual,calculated) if d),default=None)
        if limit:
            result['deadline'] = str(limit)
            notes.append(f'Latest order / En geç sipariş {limit}')
        if ordered and ordered > cutoff:
            result['state']='future'
            notes.append('Order after cutoff / sipariş tarihi rapor tarihinden sonra')
        elif not ordered and any(known(row.get(k)) for k in ('PO and line','Shipped','Received')):
            result['state']='missing'
            notes.append('Order date missing / sipariş tarihi eksik')
        elif not limit:
            notes.append('Deadline unknown / en geç sipariş hesaplanamadı')
        elif ordered:
            if ordered > limit:
                result.update(state='late',days_late=(ordered-limit).days)
                notes.append('Late order / geç sipariş')
            else:
                result['state']='ordered'
        elif limit < cutoff:
            delay = (cutoff-limit).days
            result.update(state='overdue',days_late=delay)
            notes.append(f'Overdue by {delay} days / {delay} gün gecikmiş')
        elif (limit-cutoff).days <= 14:
            result['state']='soon'
            notes.append('Order due soon / sipariş yaklaşıyor')
        else:
            result['state']='planned'
    except ValueError as error:
        notes.append(str(error))
    except OverflowError:
        notes.append(f"{row.get('ID')} Lead days: check date range / tarih aralığını kontrol edin")
    if manual and result['state'] == 'unknown' and not result['recorded']:
        result['recorded'] = str(manual)
        if manual < cutoff:
            notes.append(f'Valid latest order date {manual} has passed / geçerli son sipariş tarihi {manual} geçmiş')
    return result


def supply(row, cutoff):
    order = order_window(row, cutoff)
    try:
        result = readiness(row,cutoff)
    except (ValueError,OverflowError) as error:
        if not order:
            raise
        result = {'ID':row['ID'],'review':[str(error)],'margin_days':None}
    if order:
        result['order'] = order
        result['review'].extend(order['notes'])
    return result


def readiness(row, cutoff):
    actuals = ['Build complete','Shipped','Received','Released']
    dates = {k:day(row,k) for k in actuals + ['Build due','Promised arrival','ETA','Required on site']}
    flags = []
    actual = [dates[k] for k in actuals if dates[k]]
    if any(d > cutoff for d in actual) or actual != sorted(actual):
        raise ValueError(row['ID']+' · inconsistent actual dates / fiilî tarihleri kontrol edin')
    value = row.get('Inspection days')
    days = None
    if known(value):
        if not value.isascii() or not value.isdigit() or int(value)>36500:
            raise ValueError(row['ID']+' · invalid inspection days')
        days = int(value)
    basis = next((k for k in ['Received','ETA','Promised arrival'] if dates[k]),None)
    arrival = dates.get(basis)
    need = dates['Required on site']
    promise = dates['Promised arrival']
    ready = dates['Released']
    if not ready and arrival and days is not None:
        ready = arrival + timedelta(days=days)
    buffer = (need-ready).days if need and ready else None
    if not dates['Build complete'] and dates['Build due'] and (
            dates['Build due']<cutoff or (arrival and arrival<dates['Build due'])):
        flags.append('check manufacturing / imalatı doğrula')
    if dates['Shipped'] and not known(row.get('Shipment ref')):
        flags.append('missing shipment reference / sevk belgesi eksik')
    if not dates['Received'] and arrival and arrival<cutoff:
        flags.append('reconfirm arrival / varışı teyit et')
    if not dates['Received'] and dates['Shipped'] and arrival and arrival<dates['Shipped']:
        flags.append('arrival precedes dispatch / varış sevkten önce')
    if not dates['Released'] and ready and ready<cutoff:
        flags.append('release unconfirmed / serbest bırakma teyitsiz')
    if dates['Released'] and not dates['Received']:
        flags.append('missing receipt date / varış tarihi eksik')
    if buffer is None:
        flags.append('unknown margin / süre payı belirsiz')
    elif buffer<0:
        flags.append('late for installation / montaja gecikme')
    closure_review = row.get('Status')=='Closed' and not (
        dates['Received'] and dates['Released'] and known(row.get('Evidence')))
    if closure_review:
        flags.append('check closure / kapanışı doğrula')
    missing = [k for k in ('Maker','Maker approval','PO and line','Vendor data','FAT record',
                           'Receipt and certificates','Evidence') if not known(row.get(k))
               and (row.get(k) or '').strip().upper()!='N/A']
    fields = ['Package and tag','Maker','Long lead','Maker approval','PO and line','Vendor data',
              'FAT record','Shipment ref','Receipt and certificates','Inspection days',*dates]
    return common(row,cutoff) | {k:row.get(k) or 'TBD' for k in fields} | {
        'closure_review':closure_review,'arrival_basis':basis,'arrival_slip_days':(arrival-promise).days if arrival and promise else None,
        'ready_date':ready.isoformat() if ready else None,
        'ready_basis':'recorded release' if dates['Released'] else 'estimate' if ready else None,
        'margin_days':buffer,'missing':missing,'review':flags}


MODES = {'rules':(3,rules), 'supply':(4,supply)}


def screen(root, hull, cutoff, mode):
    charter(root,hull)
    number, evaluate = MODES[mode]
    rows = register(root,number)
    return {'hull':hull,'cutoff':cutoff.isoformat(),'register':number,
            'rows':[evaluate(r,cutoff) for r in rows if r.get('Status')!='Cancelled']}


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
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
