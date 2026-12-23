"""Read-only screening of plain pipe tables from one private hull tracker."""
from datetime import date, timedelta
from pathlib import Path
import argparse
import sys
import json
import re
import unicodedata


# Load the same standalone rules when run as a CLI or imported as a package.
def _approval_rules():
    from importlib.util import module_from_spec, spec_from_file_location
    path = Path(__file__).resolve().parents[1]/'skills/mb-shipbuilding-project-skill/approval_checks.py'
    spec = spec_from_file_location('mb_approval_checks',path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_rules = _approval_rules()
known = _rules.known
hold_point = _rules.hold_point


def canonical(value):
    if __package__:
        from .wbs import canonical as normalize
    else:
        from wbs import canonical as normalize
    return normalize(value)


def cells(line):
    return [v.strip().replace(r'\|','|') for v in re.split(r'(?<!\\)\|',line.strip()[1:-1])]


def register(root, number):
    paths=list(root.glob(f'{number:02}-*.md'))
    if len(paths)!=1 or paths[0].is_symlink():
        raise ValueError(f'Expected one regular register {number:02}')
    rows=[]
    header=[]
    started=False
    interrupted=None
    seen=set()
    for line_no, line in enumerate(paths[0].read_text(encoding='utf8').splitlines(),1):
        line = line.strip()
        if not line:
            continue
        if not line.startswith('|'):
            if started:
                if interrupted is None:
                    interrupted=line_no
            continue
        if interrupted is not None:
            if cells(line) == ['Date','Record or field','Before','After','Reason and source','Changed by']:
                break
            raise ValueError(f'Interrupted table / Bölünmüş tablo · {paths[0].name} L{interrupted} → L{line_no}')
        parts=cells(line)
        if not started:
            if parts[0]=='ID' and 'Evidence' in parts and 'Status' in parts:
                if len(set(k.casefold() for k in parts)) != len(parts) or '' in parts:
                    raise ValueError(f'Check headers / Başlıkları doğrula · {paths[0].name} L{line_no}')
                header=parts
                started=True
            continue
        if not line.rstrip().endswith('|') or len(parts)!=len(header):
            raise ValueError(f'Unexpected table layout · {paths[0].name} L{line_no}')
        if not any(parts) or parts[0].startswith('---'):
            continue
        if not known(parts[0]) or canonical(parts[0]) in seen:
            raise ValueError(f'Missing or duplicate ID / Benzersiz kimlik girin · {parts[0]} · {paths[0].name} L{line_no}')
        seen.add(canonical(parts[0]))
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


DEFAULT_BANDS = (20, 10, 5)


def bands(root, hull):
    path = root/'PROJECT-SETTINGS.md'
    if path.is_symlink():
        raise ValueError('PROJECT-SETTINGS: regular file required / normal dosya gerekli')
    if not path.exists():
        return DEFAULT_BANDS
    text = path.read_text(encoding='utf-8-sig').split('## History')[0]
    values = [cells(line) for line in text.splitlines() if line.startswith('|')
              and cells(line) and canonical(cells(line)[0]) == 'risk.bands']
    if not values:
        return DEFAULT_BANDS
    if [line.split('—',1)[-1].strip() for line in text.splitlines()
            if line.startswith('**Hull / Tekne**')] != [hull]:
        raise ValueError('risk.bands: verify settings hull / ayarların teknesini doğrulayın')
    if len(values)==1 and len(values[0])==4:
        raw = values[0][1]
        if not raw:
            return DEFAULT_BANDS
        if re.fullmatch('[0-9]{1,2}/[0-9]{1,2}/[0-9]{1,2}',raw):
            a,b,c = map(int,raw.split('/'))
            if 25 >= a > b > c >= 1:
                return a,b,c
    raise ValueError('risk.bands: three descending integers 25–1 / azalan üç tam sayı 25–1 (20/10/5)')


def band(value, thresholds=DEFAULT_BANDS):
    if value is None:
        return 'Unrated'
    for minimum,label in zip(thresholds,('Critical','High','Moderate')):
        if value >= minimum:
            return label
    return 'Low'


def risk_details(row, level):
    if 'Fallback plan' not in row and 'Trend' not in row:
        return {}
    plan, trend = row.get('Fallback plan',''),row.get('Trend','')
    messages = []
    if level=='Critical' and not known(plan):
        messages.append('Missing fallback / yedek plan eksik')
    if known(trend):
        expected = {'rising':'↑', 'artıyor':'↑', 'stable':'→', 'sabit':'→', 'falling':'↓', 'azalıyor':'↓'}
        word = canonical(trend)
        arrow = word[0] if word.startswith(('↑','→','↓')) else ''
        direction = expected.get(word[len(arrow):].strip())
        if not direction:
            messages.append('Check trend / eğilimi doğrulayın')
        elif arrow and arrow != direction:
            messages.append('Arrow conflicts with trend / Ok ile eğilim çelişiyor')
    return dict(fallback=plan,trend=trend,warnings=messages)


def matrix(rows):
    grid=[[[] for _ in range(5)] for _ in range(5)]
    pending=[]
    for row in rows:
        if not active(row):
            continue
        p,i=row.get('Probability'),row.get('Impact')
        try:
            value = score(p,i)
        except ValueError:
            raise ValueError(f"{row['ID']} Probability / Impact: integers 1–5 / 1–5 tam sayı girin") from None
        if value is None:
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


def supply(row, cutoff=None):
    if row.get('Status') == 'Cancelled':
        return None
    # Import lazily because review also uses the register reader.
    if row.get('Status') == 'Closed' or cutoff is not None or any(known(row.get(k)) for k in ('ETA','Inspection days','Received','Released')):
        if __package__:
            from .review import supply as readiness
        else:
            from review import supply as readiness
        detail = readiness(row,cutoff or date.today())
        if row.get('Status') == 'Closed':
            if not detail['closure_review']:
                return None
            return ' · '.join(detail['review'])
        margin = detail['margin_days']
        if margin is not None:
            if margin <= 0:
                return " · ".join([f"Installation margin / Montaj payı {margin} d", *detail["review"]])
            return ' · '.join(detail['review']) or None
        if detail['review'] and len(detail['review'])>1:
            return ' · '.join(detail['review'])
        if known(row.get('ETA')) or known(row.get('Received')):
            return 'Verify inspection margin / Muayene payını doğrula'
    days=gap(row.get('Promised arrival'),row.get('Required on site'))
    if days is None:
        return 'Verify supply dates'
    if days>0:
        return f'Promised {"1 day" if days==1 else str(days)+" days"} after need. Verify receipt'
    if days==0:
        return 'No arrival buffer'


    return 'Verify inspection margin / Muayene payını doğrula'


RESULT_FIELDS = {5:'Report and result', 6:'Installation check', 7:'Spec and result',
                 8:'Test result and units', 10:'Witness and verdict'}


def clear_result(text):
    """Screen a recorded verdict only. Never infer compliance from measurements."""
    value = unicodedata.normalize('NFC',text or '').casefold().replace('ı','i').replace('\u0307','').strip()
    if not re.search(r'\b(pass|passed|accepted|başarili|uygun|kabul)\b[.! ]*$',value):
        return False
    return not re.search(
        r'\?|\b(no|not|fail(?:ed)?|reject(?:ed)?|unsatisfactory|unacceptable|nok|'
        r'conditional(?:ly)?|conditions?|provisional(?:ly)?|pending|except|but|'
        r'başarisiz|değil|bekliyor|bekleniyor|şartli|koşullu|ret|red|edilmedi|'
        r'uygunsuz|olumsuz|reddedildi|ancak|hariç)\b',value)


def technical(number,row):
    if number in RESULT_FIELDS:
        if row.get('Status') == 'Closed' and not clear_result(row.get(RESULT_FIELDS[number])):
            return 'Review final result / Nihai sonucu incele'
        return None
    if number==9 and hold_point(row):
        if row.get('Status')=='Cancelled':
            return None if known(row.get('Evidence')) else 'Verify cancellation / İptali doğrula'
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
    try:
        days=gap(row.get('Due'),cutoff)
    except ValueError:
        raise ValueError(f"{row.get('ID')} Due: expected YYYY-MM-DD / YYYY-MM-DD girin") from None
    timing=('Undated' if days is None else 'Overdue' if days<0 else
            'Today' if days==0 else 'Next 7 days' if days<=7 else 'Later')
    return dict(missing=missing,timing=timing)


def weekly(root, hull, cutoff, scale=False):
    """Return current open records and screening signals, never issue a release."""
    day=date.fromisoformat(cutoff)
    rows=charter(root,hull)
    result=dict(hull=hull,cutoff=cutoff,through=(day+timedelta(days=7)).isoformat(),
                risks=[],candidates=[],coverage=['00'],unavailable=[],escalations=[])
    thresholds = bands(root,hull) if scale else DEFAULT_BANDS
    if scale:
        result['bands'] = '/'.join(map(str,thresholds))
        result['matrix']=matrix(rows)
    linked={}
    for row in rows:
        action=actions(row,cutoff)
        if not active(row) and action['timing']=='Inactive':
            continue
        item=dict(id=row['ID'],related=row['Related IDs'],event=row['Threat or opportunity'],owner=row['Owner'],
                  due=row['Due'],evidence=row['Evidence'],next_action=row['Next action'],
                  remaining=row['Residual risk'],**action)
        if scale and active(row):
            value=score(row['Probability'],row['Impact'])
            item.update(score=value,level=band(value,thresholds))
        item.update(risk_details(row,item.get('level')))
        result['risks'].append(item)
        if active(row):
            for ref in re.findall(r'\b[A-Z]+-\d+\b',row['Related IDs']):
                linked.setdefault(ref,[]).append(row['ID'])
    for number in range(1,12):
        try:
            entries=register(root,number)
        except (OSError,ValueError) as error:
            result['unavailable'].append(f'{number:02} {error}')
            continue
        result['coverage'].append(f'{number:02}')
        for row in entries:
            try:
                signal=(schedule(row) if number==1 else supply(row,day) if number==4
                        else technical(number,row))
            except (ValueError,OverflowError):
                signal='Verify date fields / Tarihleri doğrulayın · YYYY-MM-DD'
            try:
                due=gap(row.get('Due'),cutoff)
            except (ValueError,OverflowError):
                due=None
                signal=' · '.join(filter(None,[signal,'Check Due / Termin tarihini doğrulayın · YYYY-MM-DD']))
            if not signal and active(row) and due is not None and due<0:
                signal='Overdue item'
            if signal:
                item=dict(source=row['ID'],signal=signal,owner=row.get('Owner'),due=row.get('Due'),
                          evidence=row['Evidence'],linked=linked.get(row['ID'],[]))
                result['escalations' if signal.startswith('Escalate') else 'candidates'].append(item)
    result['coverage_complete'] = not result['unavailable']
    result['risks'].sort(key=lambda r:(-(r.get('score') or 0),r['due'] or '9999',r['id']))
    return result


if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tracker',type=Path)
    parser.add_argument('hull')
    parser.add_argument('cutoff')
    parser.add_argument('--five-level',action='store_true',help='Use the optional 5 x 5 scale')
    args=parser.parse_args()
    try:
        print(json.dumps(weekly(args.tracker,args.hull,args.cutoff,args.five_level),
                         indent=2,ensure_ascii=False))
    except (ValueError, KeyError, OSError, OverflowError) as error:
        parser.error(f'Check tracker and cutoff YYYY-MM-DD / Kayıt ve rapor tarihini doğrulayın · {error}')
