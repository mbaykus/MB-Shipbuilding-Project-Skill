"""Compact owner draft. Read only, with a field allowlist for the default view."""
import argparse
from pathlib import Path
from datetime import date
from typing import Collection, Optional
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


def short(value: Optional[str]) -> str:
    return ' '.join(value.split())[:60] if risks.known(value) else '—'


def selected_date(row: dict, field: str) -> Optional[date]:
    raw = row.get(field)
    if risks.known(raw):
        try:
            return bp.parse_day(raw)
        except ValueError:
            pass
    return None


class _OwnerDraft:
    """One report and its validated sources. All state lives for one call."""

    def __init__(self, root, hull, cutoff, lang, details, previous):
        self.root = root
        self.hull = hull
        self.cutoff = cutoff
        self.lang = lang
        self.details = details
        self.previous = previous
        if self.root.is_symlink() or not self.root.is_dir() or not risks.known(self.hull):
            raise ValueError('Tracker and hull required / Takip klasörü ve tekne gerekli')
        if set(self.details)-{'orders','risks'}:
            raise ValueError('--details: use risks,orders / risks,orders kullanın')
        self.risks00=risks.charter(self.root,self.hull)
        self.rows={n: self.register(n) for n in (1,3,4,9,13)}
        self.rows[0]=self.risks00
        self.no_data=self.tr('no data','veri yok')
        self.stale=self.tr('stale data','eski veri')
        self.later=self.tr('after cutoff','rapor tarihinden sonra')
        self.freshness={}
        source_file=self.root/'DATA-SOURCES.md'
        if source_file.exists() or source_file.is_symlink():
            _,_,sources,_=data_sources.catalog(self.root,self.hull)
            for source in sources.values():
                state=data_sources.age(source,self.cutoff)
                tag=source['Target'].upper()
                if not state.startswith('Current'):
                    label=self.stale if state.startswith('Stale') else self.later if state.startswith('Future') else self.tr('age unknown','güncellik bilinmiyor')
                    self.freshness.setdefault(tag,set()).add(label)

        self.lines=[f"# {self.hull} · {self.cutoff} · "+self.tr('Draft, not sent','Taslak, gönderilmedi')]

    def tr(self, en, turkish):
        return turkish if self.lang == 'tr' else en

    def fmt(self, value, signed=False):
        if value is None:
            return '—'
        text = (f'{value:+.2f}' if signed else f'{value:.2f}').replace('-', '−')
        return text.replace('.', ',') if self.lang=='tr' else text

    def compact(self, items):
        return ' · '.join(items[:5]+([f'+{len(items)-5}'] if len(items)>5 else []))

    def unknown(self, n):
        return f" · {self.tr('unassessed','değerlendirilemedi')} {n}" if n else ''

    def reason_counts(self, counts):
        return ' · '.join(f'{key} {count}' for key,count in counts.items() if count)

    def register(self, number):
        return risks.register(self.root,number) if list(self.root.glob(f'{number:02}-*.md')) else []

    def source(self, key, stamp=None):
        label=key if isinstance(key,str) else f'{key:02}'
        warnings=set(self.freshness.get(label,()))
        if stamp:
            date_text=stamp
            day=bp.parse_day(stamp)
            if day<self.cutoff:
                warnings.add(self.stale)
            if day>self.cutoff:
                warnings.add(self.later)
        else:
            entries=self.rows[key]
            dates=[selected_date(r,'Updated') for r in entries]
            good=[d for d in dates if d]
            if not entries:
                date_text=self.no_data
            elif not good:
                date_text=self.tr('date unknown','tarih bilinmiyor')
            else:
                date_text=str(max(good)) if min(good)==max(good) else f'{min(good)}…{max(good)}'
                if max(good)>self.cutoff:
                    warnings.add(self.later)
                if len(good)<len(entries):
                    warnings.add(self.tr('missing dates','eksik tarihler'))
        return ' · '.join([label,date_text,*sorted(warnings)])

    def section(self, title, origin):
        self.lines.append(f'\n**{title}** · {origin}')

    def list_rows(self, items,pending):
        self.lines.append((self.compact(items) or '—')+self.unknown(len(pending)))
        if pending:
            left=max(0,5-len(items))
            if left:
                self.lines.append(' · '.join(pending[:left]))
            if len(pending)>left:
                self.lines.append(f'+{len(pending)-left} '+self.tr('to check','kontrol edilecek'))

    def production(self):
        block_file=self.root/'BLOCK-PROGRESS.md'
        progress=bp.calculate(self.root) if block_file.exists() or block_file.is_symlink() else None
        block_source=self.source('BLOCK-PROGRESS',progress['date']) if progress else 'BLOCK-PROGRESS · '+self.no_data
        self.section(self.tr('Hull block production','Tekne blok imalatı'),block_source)
        self.lines.append(self.tr('Not whole-vessel progress. Linear calendar plan.','Tüm gemi ilerlemesi değildir. Doğrusal takvim planı.'))
        if self.previous and not progress:
            raise ValueError('Previous: current BLOCK-PROGRESS required / Güncel blok raporu gerekli')
        if progress:
            labels=dict(base=self.tr('Base','Baz'),revised=self.tr('Revised','Revize'),
                        reported=self.tr('Reported','Bildirilen'),accepted=self.tr('Accepted','Kabul'))
            self.lines.append(self.tr('Progress % (coverage %)','İlerleme % (kapsam %)'))
            metrics=[]
            for key,item in progress['series'].items():
                coverage=self.fmt(item['coverage'])
                if item['partial'] and item['coverage']==100:
                    coverage='<100'
                if item['hull'] is None and item['scope'] is not None:
                    limit = (self.tr('known-tonnage blocks only','yalnız tonajı bilinen bloklar')
                             if item['coverage'] is None else self.tr(f'coverage {coverage}%',f'kapsam %{coverage}'))
                    label = self.tr('Measurable scope','Hesaplanabilen kapsam')
                    metrics.append(f"{labels[key]} · {label} {self.fmt(item['scope'])} ({limit})")
                else:
                    metrics.append(f"{labels[key]} {self.fmt(item['hull'])} ({coverage})")
            self.lines.append(' · '.join(metrics))
            for key in ('reported','accepted'):
                comparisons=[]
                for plan in ('base','revised'):
                    data=progress['comparisons'][key+'-'+plan]
                    common = self.fmt(data['coverage'])
                    if data['partial'] and data['coverage']==100:
                        common='<100'
                    comparisons.append(f"{labels[plan]} {self.fmt(data['pp'],True)} ({common}%)")
                self.lines.append(labels[key]+self.tr(' Δ pp · ',' Δ yüzde puan · ')+' · '.join(comparisons))
            if self.previous:
                delta=bp.previous(progress,self.previous)
                totals = [labels[k]+' '+self.fmt(delta[k],True) for k in ('reported','accepted')
                          if k not in delta['common']]
                self.lines.append(self.tr('Change since ','Fark ')+delta['date']+
                             (' · '+' · '.join(totals)+self.tr(' pp',' yüzde puan') if totals else ''))
                if delta['scope_changed']:
                    self.lines.append(self.tr('Scope changed. Change includes scope effects.','Kapsam değişti, fark yalnız yapılan işi göstermez.'))
                if delta['block_tonnes_unknown']:
                    self.lines.append(self.tr('Block tonnage changes could not be checked',
                                    'Önceki raporda blok tonajı değişimi denetlenemedi'))
                if delta['weights_unknown']:
                    self.lines.append(self.tr('Previous weights unknown','Önceki ağırlıklar bilinmiyor'))
                for key,item in delta['common'].items():
                    share = '<100' if item['partial'] and item['coverage']==100 else self.fmt(item['coverage'])
                    limit = (self.tr('known-tonnage blocks only','yalnız tonajı bilinen bloklar')
                             if item['coverage'] is None else self.tr(f'coverage {share}%',f'kapsam %{share}'))
                    self.lines.append(labels[key] + self.tr(' · Common scope change ',' · Ortak kapsamda fark ')+
                                 self.fmt(item['pp'],True)+self.tr(' pp',' yüzde puan')+f' ({limit})')
                if any(delta[k] is None and k not in delta['common'] for k in ('reported','accepted')):
                    self.lines.append(self.tr('Missing hull total prevents comparison','Tekne yüzdesi eksik, ilgili fark hesaplanamadı'))
            count=len(progress['not_applicable'])
            if count:
                share=progress['not_applicable_share']
                self.lines.append(self.tr('Not applicable','Uygulanmaz')+f' · {count}'+
                             (f' ({self.fmt(share)}%)' if share is not None else '')+
                             self.tr(' · Scope can change progress without work.',' · Yeni iş yapılmadan yüzde değişebilir.'))
            missing=set().union(*(item['missing'] for item in progress['series'].values()))
            if missing or progress['excluded']:
                self.lines.append(self.tr('Missing pairs / excluded blocks','eksik çift / hariç blok')+
                             f" · {len(missing)} / {len(progress['excluded'])}")
            if progress['future_pairs']:
                self.lines.append(f"{progress['future_pairs']} · {self.later} · "+self.tr('progress may differ','ilerleme farklı olabilir'))
            if not any(i['hull'] is not None for i in progress['series'].values()) and count and not missing:
                self.lines.append(self.tr('No applicable progress total','Uygulanabilir ilerleme toplamı yok'))
            if progress['warnings'] or progress['mass_notes']:
                self.lines.append(self.tr('Check source warnings','Kaynak uyarılarını kontrol edin')+
                             f" · {len(progress['warnings'])+len(progress['mass_notes'])}")

        self.section(self.tr('Late block work','Geciken blok işleri'),block_source)
        if progress:
            late=[f'{pair} {labels[plan]} {finish}' for pair,plan,finish,_ in progress['late']]
            pending=[]
            for item in progress['late_unknown']:
                reason=('unverified exclusion' if 'Uygulanmaz' in item['reason'] else
                        'missing progress' if item['finish'] else 'invalid plan')
                pending.append(item['pair']+' '+self.tr(reason,item['reason']))
            if late or pending or not progress['unplanned']:
                self.list_rows(late,pending)
            if progress['unplanned']:
                self.lines.append(bp.unplanned_note(progress, self.lang=='en'))


    def class_comments(self):
        self.section(self.tr('Open class comments','Açık klas yorumları'),self.source(3))
        comments,pending=[],[]
        for row in self.rows[3]:
            if not risks.active(row):
                continue
            authority=canonical(row.get('Authority',''))
            authority=' '.join(authority.replace('’', "'").replace('i\u0307','i').split())
            if authority in SOCIETIES or re.search(r'\b(class|klas|classification|dnv|abs|lr|bv|rina|classnk|kr|ccs|tl|crs|irs|prs|nk)\b',authority):
                comments.append(row['ID'])
            elif authority not in ('flag','flag administration','bayrak','bayrak idaresi','tq'):
                pending.append(row['ID']+' · Authority')
        if self.rows[3]:
            self.list_rows(comments,pending)


    def lookahead(self):
        self.section(self.tr('Next 14 days','Gelecek 14 gün'),self.source(1)+' / '+self.source(9))
        events,pending=[],[]
        for number in (1,9):
            for row in self.rows[number]:
                if not risks.active(row):
                    continue
                if number==1 and risks.known(row.get('Actual')):
                    actual=selected_date(row,'Actual')
                    if not actual or actual>self.cutoff:
                        pending.append(row['ID']+' · Actual')
                    continue
                field=('Forecast' if risks.known(row.get('Forecast')) else 'Baseline') if number==1 else 'Scheduled date'
                day=selected_date(row,field)
                if day is None:
                    pending.append(row['ID']+' · '+field)
                elif 0<(day-self.cutoff).days<=14:
                    events.append(f"{day} · {number:02} {row['ID']}")
        if self.rows[1] or self.rows[9]:
            self.list_rows(sorted(events),pending)


    def critical_risks(self):
        thresholds=risks.bands(self.root,self.hull)
        critical=[]
        unscored=0
        for row in self.risks00:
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
        self.section(self.tr('Critical risks','Kritik riskler')+' · '+(str(len(critical)) if self.risks00 else self.no_data)
                +self.unknown(unscored),self.source(0)+' · '+bands)
        if unscored:
            self.lines.append(self.tr('Check probability and impact (1–5)','Olasılık ve etkiyi doğrulayın (1–5)'))
        if 'risks' in self.details and critical:
            self.lines.append(self.compact([r['ID']+' '+short(r.get('Threat or opportunity')) for r in critical]))


    def orders(self):
        orders=[]
        reasons={self.tr('No deadline inputs','Tarih girdileri yok'):0,
                 self.tr('Missing order date','Sipariş tarihi eksik'):0,
                 self.tr('Future order date','İleri sipariş tarihi'):0,
                 self.tr('Check dates or durations','Tarih veya süreyi doğrulayın'):0}
        reason_keys=dict(zip(('none','missing','future','unknown'),reasons))
        for row in self.rows[4]:
            if not risks.active(row):
                continue
            window=review.order_window(row,self.cutoff)
            if not window or window['state'] in ('missing','future','unknown'):
                reasons[reason_keys[window['state'] if window else 'none']]+=1
            elif window['state']=='overdue':
                orders.append((row,window))
        self.section(self.tr('Overdue orders','Gecikmiş siparişler')+' · '+(str(len(orders)) if self.rows[4] else self.no_data)
                +self.unknown(sum(reasons.values())),self.source(4))
        if any(reasons.values()):
            self.lines.append(self.reason_counts(reasons))
        if 'orders' in self.details and orders:
            self.lines.append(self.compact([f"{r['ID']} {short(r.get('Package and tag'))} {w['deadline']}" for r,w in orders]))


    def decisions(self):
        self.section(self.tr('Owner decisions requested','Armatörden beklenen kararlar'),self.source(13))
        decisions=[]
        unprefixed=0
        for row in self.rows[13]:
            text=row.get('Decision or defect','')
            if not risks.active(row):
                continue
            if re.match(r'^(owner decision|armatör kararı)\s*:\s*\S',text,re.I):
                due=selected_date(row,'Due')
                decisions.append(row['ID']+(f' · {due}' if due else ''))
            else:
                unprefixed+=1
        if self.rows[13]:
            self.lines.append(self.compact(decisions) or '—')
            if unprefixed:
                self.lines.append(self.tr('Open records without prefix','öneksiz açık kayıt')+f' {unprefixed}')

    def render(self) -> str:
        self.production()
        self.class_comments()
        self.lookahead()
        self.critical_risks()
        self.orders()
        self.decisions()
        return '  \n'.join(self.lines)


def report(root: Path, hull: str, cutoff: date, lang: str = 'en',
           details: Collection[str] = (), previous: Optional[Path] = None) -> str:
    return _OwnerDraft(root, hull, cutoff, lang, details, previous).render()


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
