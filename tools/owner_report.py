"""Compact owner draft. Read only, with a field allowlist for the default view."""
import argparse
from pathlib import Path
import re
import sys

if __package__:
    from . import block_progress as bp, data_sources, review, risks
    from .wbs import canonical
else:
    import block_progress as bp
    import data_sources
    import review
    import risks
    from wbs import canonical


SOCIETIES = {
    'american bureau of shipping', 'bureau veritas', 'china classification society',
    'croatian register of shipping', 'det norske veritas', 'indian register of shipping',
    'korean register', 'korean register of shipping', "lloyd's register",
    'nippon kaiji kyokai', 'polish register of shipping', 'registro italiano navale',
    'türk loydu', 'turk loydu',
}


def short(value):
    return ' '.join(value.split())[:60] if risks.known(value) else '—'


def selected_date(row, field):
    raw = row.get(field)
    if risks.known(raw):
        try:
            return bp.parse_day(raw)
        except ValueError:
            pass
    return None


def report(root, hull, cutoff, lang='en', details=(), previous=None):
    def tr(en, turkish):
        return turkish if lang == 'tr' else en

    def fmt(value, signed=False):
        if value is None:
            return '—'
        text = (f'{value:+.2f}' if signed else f'{value:.2f}').replace('-', '−')
        return text.replace('.', ',') if lang=='tr' else text

    def compact(items):
        return ' · '.join(items[:5]+([f'+{len(items)-5}'] if len(items)>5 else []))

    def unknown(n):
        return f" · {tr('unassessed','değerlendirilemedi')} {n}" if n else ''

    def reason_counts(counts):
        return ' · '.join(f'{key} {count}' for key,count in counts.items() if count)

    def register(number):
        return risks.register(root,number) if list(root.glob(f'{number:02}-*.md')) else []

    if root.is_symlink() or not root.is_dir() or not risks.known(hull):
        raise ValueError('Tracker and hull required / Takip klasörü ve tekne gerekli')
    if set(details)-{'orders','risks'}:
        raise ValueError('--details: use risks,orders / risks,orders kullanın')
    risks00=risks.charter(root,hull)
    rows={n: register(n) for n in (1,3,4,9,13)}
    rows[0]=risks00
    no_data=tr('no data','veri yok')
    stale=tr('stale data','eski veri')
    later=tr('after cutoff','rapor tarihinden sonra')
    freshness={}
    source_file=root/'DATA-SOURCES.md'
    if source_file.exists() or source_file.is_symlink():
        _,_,sources,_=data_sources.catalog(root,hull)
        for source in sources.values():
            state=data_sources.age(source,cutoff)
            tag=source['Target'].upper()
            if not state.startswith('Current'):
                label=stale if state.startswith('Stale') else later if state.startswith('Future') else tr('age unknown','güncellik bilinmiyor')
                freshness.setdefault(tag,set()).add(label)

    def source(key, stamp=None):
        label=key if isinstance(key,str) else f'{key:02}'
        warnings=set(freshness.get(label,()))
        if stamp:
            date_text=stamp
            day=bp.parse_day(stamp)
            if day<cutoff:
                warnings.add(stale)
            if day>cutoff:
                warnings.add(later)
        else:
            entries=rows[key]
            dates=[selected_date(r,'Updated') for r in entries]
            good=[d for d in dates if d]
            if not entries:
                date_text=no_data
            elif not good:
                date_text=tr('date unknown','tarih bilinmiyor')
            else:
                date_text=str(max(good)) if min(good)==max(good) else f'{min(good)}…{max(good)}'
                if max(good)>cutoff:
                    warnings.add(later)
                if len(good)<len(entries):
                    warnings.add(tr('missing dates','eksik tarihler'))
        return ' · '.join([label,date_text,*sorted(warnings)])

    lines=[f"# {hull} · {cutoff} · "+tr('Draft, not sent','Taslak, gönderilmedi')]

    def section(title, origin):
        lines.append(f'\n**{title}** · {origin}')

    def list_rows(items,pending):
        lines.append((compact(items) or '—')+unknown(len(pending)))
        if pending:
            left=max(0,5-len(items))
            if left:
                lines.append(' · '.join(pending[:left]))
            if len(pending)>left:
                lines.append(f'+{len(pending)-left} '+tr('to check','kontrol edilecek'))

    block_file=root/'BLOCK-PROGRESS.md'
    progress=bp.calculate(root) if block_file.exists() or block_file.is_symlink() else None
    block_source=source('BLOCK-PROGRESS',progress['date']) if progress else 'BLOCK-PROGRESS · '+no_data
    section(tr('Hull block production','Tekne blok imalatı'),block_source)
    lines.append(tr('Not whole-vessel progress. Linear calendar plan.','Tüm gemi ilerlemesi değildir. Doğrusal takvim planı.'))
    if previous and not progress:
        raise ValueError('Previous: current BLOCK-PROGRESS required / Güncel blok raporu gerekli')
    if progress:
        labels=dict(base=tr('Base','Baz'),revised=tr('Revised','Revize'),
                    reported=tr('Reported','Bildirilen'),accepted=tr('Accepted','Kabul'))
        lines.append(tr('Progress % (coverage %)','İlerleme % (kapsam %)'))
        metrics=[]
        for key,item in progress['series'].items():
            coverage=fmt(item['coverage'])
            if item['partial'] and item['coverage']==100:
                coverage='<100'
            if item['hull'] is None and item['scope'] is not None:
                limit = (tr('known-tonnage blocks only','yalnız tonajı bilinen bloklar')
                         if item['coverage'] is None else tr(f'coverage {coverage}%',f'kapsam %{coverage}'))
                label = tr('Measurable scope','Hesaplanabilen kapsam')
                metrics.append(f"{labels[key]} · {label} {fmt(item['scope'])} ({limit})")
            else:
                metrics.append(f"{labels[key]} {fmt(item['hull'])} ({coverage})")
        lines.append(' · '.join(metrics))
        for key in ('reported','accepted'):
            comparisons=[]
            for plan in ('base','revised'):
                data=progress['comparisons'][key+'-'+plan]
                common = fmt(data['coverage'])
                if data['partial'] and data['coverage']==100:
                    common='<100'
                comparisons.append(f"{labels[plan]} {fmt(data['pp'],True)} ({common}%)")
            lines.append(labels[key]+tr(' Δ pp · ',' Δ yüzde puan · ')+' · '.join(comparisons))
        if previous:
            delta=bp.previous(progress,previous)
            totals = [labels[k]+' '+fmt(delta[k],True) for k in ('reported','accepted')
                      if k not in delta['common']]
            lines.append(tr('Change since ','Fark ')+delta['date']+
                         (' · '+' · '.join(totals)+tr(' pp',' yüzde puan') if totals else ''))
            if delta['scope_changed']:
                lines.append(tr('Scope changed. Change includes scope effects.','Kapsam değişti, fark yalnız yapılan işi göstermez.'))
            if delta['block_tonnes_unknown']:
                lines.append(tr('Block tonnage changes could not be checked',
                                'Önceki raporda blok tonajı değişimi denetlenemedi'))
            if delta['weights_unknown']:
                lines.append(tr('Previous weights unknown','Önceki ağırlıklar bilinmiyor'))
            for key,item in delta['common'].items():
                share = '<100' if item['partial'] and item['coverage']==100 else fmt(item['coverage'])
                limit = (tr('known-tonnage blocks only','yalnız tonajı bilinen bloklar')
                         if item['coverage'] is None else tr(f'coverage {share}%',f'kapsam %{share}'))
                lines.append(labels[key] + tr(' · Common scope change ',' · Ortak kapsamda fark ')+
                             fmt(item['pp'],True)+tr(' pp',' yüzde puan')+f' ({limit})')
            if any(delta[k] is None and k not in delta['common'] for k in ('reported','accepted')):
                lines.append(tr('Missing hull total prevents comparison','Tekne yüzdesi eksik, ilgili fark hesaplanamadı'))
        count=len(progress['not_applicable'])
        if count:
            share=progress['not_applicable_share']
            lines.append(tr('Not applicable','Uygulanmaz')+f' · {count}'+
                         (f' ({fmt(share)}%)' if share is not None else '')+
                         tr(' · Scope can change progress without work.',' · Yeni iş yapılmadan yüzde değişebilir.'))
        missing=set().union(*(item['missing'] for item in progress['series'].values()))
        if missing or progress['excluded']:
            lines.append(tr('Missing pairs / excluded blocks','eksik çift / hariç blok')+
                         f" · {len(missing)} / {len(progress['excluded'])}")
        if progress['future_pairs']:
            lines.append(f"{progress['future_pairs']} · {later} · "+tr('progress may differ','ilerleme farklı olabilir'))
        if not any(i['hull'] is not None for i in progress['series'].values()) and count and not missing:
            lines.append(tr('No applicable progress total','Uygulanabilir ilerleme toplamı yok'))
        if progress['warnings'] or progress['mass_notes']:
            lines.append(tr('Check source warnings','Kaynak uyarılarını kontrol edin')+
                         f" · {len(progress['warnings'])+len(progress['mass_notes'])}")

    section(tr('Late block work','Geciken blok işleri'),block_source)
    if progress:
        late=[f'{pair} {labels[plan]} {finish}' for pair,plan,finish,_ in progress['late']]
        pending=[]
        for item in progress['late_unknown']:
            reason=('unverified exclusion' if 'Uygulanmaz' in item['reason'] else
                    'missing progress' if item['finish'] else 'invalid plan')
            pending.append(item['pair']+' '+tr(reason,item['reason']))
        if late or pending or not progress['unplanned']:
            list_rows(late,pending)
        if progress['unplanned']:
            lines.append(bp.unplanned_note(progress, lang=='en'))

    section(tr('Open class comments','Açık klas yorumları'),source(3))
    comments,pending=[],[]
    for row in rows[3]:
        if not risks.active(row):
            continue
        authority=canonical(row.get('Authority',''))
        authority=' '.join(authority.replace('’', "'").replace('i\u0307','i').split())
        if authority in SOCIETIES or re.search(r'\b(class|klas|classification|dnv|abs|lr|bv|rina|classnk|kr|ccs|tl|crs|irs|prs|nk)\b',authority):
            comments.append(row['ID'])
        elif authority not in ('flag','flag administration','bayrak','bayrak idaresi','tq'):
            pending.append(row['ID']+' · Authority')
    if rows[3]:
        list_rows(comments,pending)

    section(tr('Next 14 days','Gelecek 14 gün'),source(1)+' / '+source(9))
    events,pending=[],[]
    for number in (1,9):
        for row in rows[number]:
            if not risks.active(row):
                continue
            if number==1 and risks.known(row.get('Actual')):
                actual=selected_date(row,'Actual')
                if not actual or actual>cutoff:
                    pending.append(row['ID']+' · Actual')
                continue
            field=('Forecast' if risks.known(row.get('Forecast')) else 'Baseline') if number==1 else 'Scheduled date'
            day=selected_date(row,field)
            if day is None:
                pending.append(row['ID']+' · '+field)
            elif 0<(day-cutoff).days<=14:
                events.append(f"{day} · {number:02} {row['ID']}")
    if rows[1] or rows[9]:
        list_rows(sorted(events),pending)

    thresholds=risks.bands(root,hull)
    critical=[]
    unscored=0
    for row in risks00:
        if not risks.active(row):
            continue
        try:
            level=risks.band(risks.score(row.get('Probability'),row.get('Impact')),thresholds)
        except ValueError:
            level='Unrated'
        if level=='Unrated':
            unscored+=1
        elif level=='Critical':
            critical.append(row)
    bands='/'.join(map(str,thresholds))
    section(tr('Critical risks','Kritik riskler')+' · '+(str(len(critical)) if risks00 else no_data)
            +unknown(unscored),source(0)+' · '+bands)
    if unscored:
        lines.append(tr('Check probability and impact (1–5)','Olasılık ve etkiyi doğrulayın (1–5)'))
    if 'risks' in details and critical:
        lines.append(compact([r['ID']+' '+short(r.get('Threat or opportunity')) for r in critical]))

    orders=[]
    reasons={tr('No deadline inputs','Tarih girdileri yok'):0,
             tr('Missing order date','Sipariş tarihi eksik'):0,
             tr('Future order date','İleri sipariş tarihi'):0,
             tr('Check dates or durations','Tarih veya süreyi doğrulayın'):0}
    reason_keys=dict(zip(('none','missing','future','unknown'),reasons))
    for row in rows[4]:
        if not risks.active(row):
            continue
        window=review.order_window(row,cutoff)
        if not window or window['state'] in ('missing','future','unknown'):
            reasons[reason_keys[window['state'] if window else 'none']]+=1
        elif window['state']=='overdue':
            orders.append((row,window))
    section(tr('Overdue orders','Gecikmiş siparişler')+' · '+(str(len(orders)) if rows[4] else no_data)
            +unknown(sum(reasons.values())),source(4))
    if any(reasons.values()):
        lines.append(reason_counts(reasons))
    if 'orders' in details and orders:
        lines.append(compact([f"{r['ID']} {short(r.get('Package and tag'))} {w['deadline']}" for r,w in orders]))

    section(tr('Owner decisions requested','Armatörden beklenen kararlar'),source(13))
    decisions=[]
    unprefixed=0
    for row in rows[13]:
        text=row.get('Decision or defect','')
        if not risks.active(row):
            continue
        if re.match(r'^(owner decision|armatör kararı)\s*:\s*\S',text,re.I):
            due=selected_date(row,'Due')
            decisions.append(row['ID']+(f' · {due}' if due else ''))
        else:
            unprefixed+=1
    if rows[13]:
        lines.append(compact(decisions) or '—')
        if unprefixed:
            lines.append(tr('Open records without prefix','öneksiz açık kayıt')+f' {unprefixed}')
    return '  \n'.join(lines)


if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tracker',type=Path)
    parser.add_argument('hull')
    parser.add_argument('cutoff')
    parser.add_argument('--lang',choices=['en','tr'],default='en')
    parser.add_argument('--details',default='')
    parser.add_argument('--previous',type=Path)
    args=parser.parse_args()
    try:
        print(report(args.tracker,args.hull,bp.parse_day(args.cutoff),args.lang,
                     args.details.split(',') if args.details else (),args.previous))
    except (ValueError,KeyError,OSError,ArithmeticError) as error:
        parser.error(f'Check hull, register and YYYY-MM-DD / Tekne, kayıt ve YYYY-MM-DD tarihini doğrulayın · {error}')
