"""Read one hull's private BLOCK-PROGRESS.md. No changes or network access."""
import argparse
import json
import math
import re
import sys
import textwrap
from datetime import date
from decimal import Decimal, DecimalException
from pathlib import Path
from typing import Optional

if __package__:
    from .progress import amount, ratio, required, rounded
    from .wbs import canonical
    from .risks import cells, charter, known
else:
    from progress import amount, ratio, required, rounded
    from wbs import canonical
    from risks import cells, charter, known


HEADERS = {
    'Project': 'Hull ID|Report date|Baseline revision|Revised schedule|Weight basis',
    'Stages': 'Code|Name|Weight %',
    'Blocks': 'Block|Zone|Tonnes (t)|Contractor',
    'Progress': ('Block|Stage|Reported %|Accepted %|Baseline start|Baseline finish|'
                 'Revised start|Revised finish|Actual start|Actual finish|Evidence|Updated'),
}
LABELS = {'base': 'Baz plan', 'revised': 'Revize plan',
          'reported': 'Bildirilen', 'accepted': 'Kabul edilen'}
ZERO = Decimal(0)


def tables(path: Path, headers: dict[str, str] = HEADERS) -> dict[str, list[list[str]]]:
    if path.is_symlink() or not path.is_file():
        raise ValueError('Check working copy / Çalışma kopyasını doğrulayın')
    data = {}
    section = None
    for n, raw in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith('## '):
            section = line[3:].split(' / ')[0]
            if section == 'History':
                break
            if section not in headers or section in data:
                raise ValueError(f'Check section / Bölümü doğrulayın L{n}')
            data[section] = []
            continue
        if section is None:
            continue
        row = cells(line)
        expected = headers[section].split('|')
        if not line.startswith('|') or not line.endswith('|') or len(row) != len(expected):
            raise ValueError(f'Check table / Tabloyu doğrulayın L{n}')
        data[section].append(row)
    for section, header in headers.items():
        rows = data.get(section, [])
        if len(rows) < 2 or rows[0] != header.split('|') or any(
                x.strip(':').strip('-') or x.count('-') < 3 for x in rows[1]):
            raise ValueError('Check columns / Sütunları doğrulayın · ' + section)
        data[section] = [row for row in rows[2:] if any(row)]
    return data


def number(value: str, key: str) -> Decimal:
    if not re.fullmatch(r'[0-9]+(?:[.,][0-9]+)?', value):
        raise ValueError(f'{key}: enter plain digits with one optional decimal separator / '
                         'Binlik ayırıcı kullanmadan sayı girin')
    return amount(value.replace(',', '.'), key)


def percentage(value: str, key: str) -> Decimal:
    message = f'{key}: enter 0–100 without % / 0–100 arası, % işaretsiz girin'
    try:
        result = number(value, key)
    except ValueError:
        raise ValueError(message) from None
    if result > 100:
        raise ValueError(message)
    return result


def parse_day(raw: str) -> date:
    if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', raw):
        raise ValueError
    return date.fromisoformat(raw)


def formatted(value):
    text = format(value, 'f')
    if '.' in text:
        text = text.rstrip('0').rstrip('.')
    return text.replace('.', ',')


def planned(start: date, finish: date, cutoff: date) -> Decimal:
    elapsed = (cutoff - start).days + 1
    duration = (finish - start).days + 1
    return Decimal(100 * min(duration, max(0, elapsed))) / duration


def unique(rows, label):
    seen = set()
    for row in rows:
        if not known(row[0]):
            raise ValueError(f'{label}: enter a code / Kod girin')
        key = canonical(row[0])
        if key in seen:
            raise ValueError(f'{label} {row[0]}: enter a unique code / Benzersiz kod girin')
        seen.add(key)
        yield row
    if not seen:
        raise ValueError('Missing / Eksik · ' + label)


def not_applicable(value):
    return value.strip().casefold() in ('uygulanmaz', 'not applicable')


def assess_delay(row, cutoff, values, ends, unresolved, late, late_unknown):
    """Use revised dates whenever present, without falling back to baseline."""
    key = '/'.join(row[:2])
    reported = values['reported']
    source = 'revised' if any(map(known, row[6:8])) else 'base'
    finish = ends.get(source)
    has_plan = source == 'revised' or any(map(known, row[4:6]))
    if unresolved:
        if has_plan and (not finish or finish < cutoff):
            late_unknown.append(dict(pair=key, reason='Uygulanmaz kaydı doğrulanmadı',
                                     source=source, finish=finish.isoformat() if finish else None,
                                     baseline_info=ends['base'].isoformat() if not finish
                                     and source == 'revised' and 'base' in ends else None))
        return {}
    values['unplanned'] = not has_plan and reported != 100
    if has_plan and not finish and reported != 100:
        late_unknown.append(dict(pair=key, reason=f'{LABELS[source]} bitişi eksik veya geçersiz',
                                 source=source, finish=None,
                                 baseline_info=ends['base'].isoformat()
                                 if source == 'revised' and 'base' in ends else None))
    elif finish and finish < cutoff:
        if reported is None:
            late_unknown.append(dict(pair=key, reason='Bildirilen ilerleme eksik',
                                     source=source, finish=finish.isoformat(), baseline_info=None))
        elif reported < 100:
            late.append((key, source, finish.isoformat(), rounded(reported)))
    return values


def read_pair(row: list[str], cutoff: date, warnings: list[str], late: list,
              late_unknown: list[dict], future: set[str]) -> dict:
    key = '/'.join(row[:2])

    def flag(message):
        warnings.append(f'{key} · {message}')

    def percent(value, field):
        if not known(value):
            return None
        return percentage(value, key + ' ' + field)

    def day(index, field):
        if known(row[index]):
            try:
                return parse_day(row[index])
            except ValueError:
                column = HEADERS['Progress'].split('|')[index]
                flag(f'{column}: enter YYYY-MM-DD / {field} için YYYY-MM-DD girin')
        return None

    updated = day(11, 'Güncelleme')
    if updated and updated > cutoff:
        future.add(key)
        flag('Güncelleme rapor tarihinden sonra')

    unresolved = not_applicable(row[2])
    if unresolved:
        # Unresolved exclusions remain in the denominator with no series values.
        conflict = []
        if known(row[3]) and not not_applicable(row[3]):
            conflict.append('Kabul edilen %')
        if known(row[8]):
            conflict.append('Gerçek başlangıç')
        if known(row[9]):
            conflict.append('Gerçek bitiş')
        if conflict:
            flag('Uygulanmaz ile çelişki · ' + ', '.join(conflict)
                 + ' alanlarını doğrulayın. İş uygulanıyorsa Bildirilen % girin, '
                   'uygulanmıyorsa çelişen alanları boş bırakın.')
        if not known(row[10]):
            flag('Uygulanmaz için neden yazılmamış · Kanıt hücresine neden veya kaynak yazın.')
        if not conflict and known(row[10]):
            if any(map(known, row[4:8])):
                flag('Uygulanmaz işte plan tarihi var')
            return {'reason': row[10]}

    reported = None if unresolved else percent(row[2], 'Reported')
    accepted = None if unresolved else percent(row[3], 'Accepted')
    if reported is not None and accepted is not None and accepted > reported:
        flag('Kabul edilen bildirilenden yüksek')
    values = {'reported': reported, 'accepted': accepted}
    if accepted and not known(row[10]):
        flag(f'Kanıtsız kabul %{accepted} hesap dışı')
        values['accepted'] = None

    ends = {}
    for name, index in [('base', 4), ('revised', 6), ('actual', 8)]:
        label = 'Gerçek' if name == 'actual' else LABELS[name]
        start = day(index, label + ' başlangıç')
        end = day(index+1, label + ' bitiş')
        inverted = start and end and end < start
        if inverted:
            flag(label + ' bitişi başlangıçtan önce')
        if name == 'actual':
            if end and not inverted and reported is not None and reported < 100:
                flag('Gerçek bitiş var, bildirilen %100 değil')
            if (accepted or reported) and not start:
                flag('İlerleme var, gerçek başlangıç yok')
            if 100 in (accepted, reported) and not end:
                flag('%100, gerçek bitiş yok')
            if any(d and d > cutoff for d in (start, end)):
                future.add(key)
                flag('Gerçek tarih rapor tarihinden sonra')
        else:
            values[name] = None
            if start and end and not inverted:
                values[name] = planned(start, end, cutoff)
            if end and not inverted and (start or not known(row[index])):
                ends[name] = end
            if bool(start) != bool(end):
                flag(label + ' tarih aralığı eksik')
    return assess_delay(row, cutoff, values, ends, unresolved, late, late_unknown)


def summarize(weights, tonnes, records, defined):
    # Only known masses enter the denominator. Never infer whole-hull coverage.
    mass = {(b, s): t*w for b, t in tonnes.items() if t is not None
            for s, w in weights.items() if (b, s) in records}
    total = sum(mass.values(), ZERO)
    complete_mass = None not in tonnes.values()

    def coverage(keys):
        if not complete_mass:
            return dict(coverage=None, partial=True)
        covered = sum((mass[k] for k in keys), ZERO)
        percent = ratio(100 * covered, total)
        # Keep the unrounded decision even when the display rounds to 100.
        return dict(coverage=rounded(percent), partial=covered < total)

    def mean(keys, name, by_stage=False):
        numerator = denominator = ZERO
        for k in keys:
            weight = tonnes[k[0]] if by_stage else mass[k]
            numerator += weight * records[k][name]
            denominator += weight
        return ratio(numerator, denominator)

    series = {}
    valid = {}
    for name in LABELS:
        keys = valid[name] = [k for k in mass if records[k].get(name) is not None]
        scope = mean(keys, name)
        share = coverage(keys)
        series[name] = dict(
            hull=None if share['partial'] else rounded(scope), scope=rounded(scope),
            **share,
            stages={s: rounded(mean((k for k in keys if k[1] == s), name, True)) for s in weights},
            undefined=[s for s in weights if name in defined and s not in defined[name]],
            missing=['/'.join(k) for k in records if records[k].get(name) is None])
    comparisons = {}
    for actual in ('reported', 'accepted'):
        for plan in ('base', 'revised'):
            common = [k for k in valid[actual] if records[k][plan] is not None]
            a, p = mean(common, actual), mean(common, plan)
            comparisons[actual+'-'+plan] = dict(
                **coverage(common), actual=rounded(a), plan=rounded(p),
                pp=rounded(a-p) if a is not None else None)
    return series, comparisons


def calculate(root: Path) -> dict:
    try:
        return snapshot(root)
    except (DecimalException, OverflowError):
        raise ValueError('Numeric overflow: check tonnes and percentages / '
                         'Sayı taşması, tonaj ve yüzdeleri kontrol edin') from None


def snapshot(root: Path) -> dict:
    data = tables(root / 'BLOCK-PROGRESS.md')
    if len(data['Project']) != 1:
        raise ValueError('One project required / Tek proje gerekli')
    hull, report, baseline, revised, basis = data['Project'][0]
    try:
        charter(root, required(hull, 'Hull ID'))
    except ValueError as error:
        raise ValueError(f'Hull ID: verify register 00 / Tekne numarasını 00 ile doğrulayın · {error}') from None
    try:
        cutoff = parse_day(report)
    except ValueError:
        raise ValueError('Report date: enter YYYY-MM-DD / Rapor tarihini YYYY-MM-DD girin') from None
    weights, names, tonnes = {}, {}, {}
    for code, name, weight in unique(data['Stages'], 'Stage'):
        if not known(name):
            raise ValueError(f'{code} Name: enter a stage name / Kademe adı girin')
        names[code] = name
        weights[code] = percentage(weight, code + ' Weight')
    if sum(weights.values()) != 100:
        raise ValueError('Weights must total 100% / Kademe ağırlıkları toplamı %100 olmalı')
    mass_notes = []
    for block, _, raw, _ in unique(data['Blocks'], 'Block'):
        try:
            mass = number(raw, block + ' Tonnes')
        except ValueError:
            mass = None
        tonnes[block] = mass or None
        if mass and mass >= 1 and re.fullmatch(r'[0-9]{1,3}[.,][0-9]{3}', raw):
            mass_notes.append(f'{block} {raw} = {formatted(mass)} t okundu')
    included = [t for t in tonnes.values() if t is not None]
    total = sum(included, ZERO) if included else None
    if total is not None and not math.isfinite(float(total)):
        raise OverflowError
    blocks = {canonical(b): b for b in tonnes}
    stages = {canonical(s): s for s in weights}
    records, warnings, late, late_unknown, future = {}, [], [], [], set()
    defined = {'base': set(), 'revised': set()}
    for row in data['Progress']:
        b = blocks.get(canonical(row[0]))
        s = stages.get(canonical(row[1]))
        if not b or not s:
            raise ValueError(f'{row[0]}/{row[1]} Block/Stage: use listed codes / Listedeki kodları girin')
        if (b, s) in records:
            raise ValueError(f'{b}/{s} Block/Stage: enter one row per pair / Her çift için tek satır girin')
        records[b, s] = read_pair([b, s, *row[2:]], cutoff, warnings, late, late_unknown, future)
        for name, i in [('base', 4), ('revised', 6)]:
            if any(map(known, row[i:i+2])):
                defined[name].add(s)
    absent = []
    for b in tonnes:
        for s in weights:
            if (b, s) not in records:
                absent.append(f'{b}/{s}')
                records[b, s] = {}
    if absent:
        warnings.append(f'Eksik blok-kademe çifti · {len(absent)}')
    # Separate only validated exclusions after checking duplicates and absent rows.
    omitted = {k: v['reason'] for k, v in records.items() if 'reason' in v}
    applicable = {k: v for k, v in records.items() if k not in omitted}
    unplanned = {}
    pair_values = []
    for (block, stage), record in applicable.items():
        if record.get('unplanned'):
            unplanned[stage] = unplanned.get(stage, 0) + 1
        pair_values.append(dict(block=block, stage=stage, **{
            name: float(record[name]) if record.get(name) is not None else None
            for name in ('reported', 'accepted')}))
    omitted_share = None
    if None not in tonnes.values():
        skipped = sum((tonnes[b] * weights[s] for b, s in omitted), ZERO)
        omitted_share = rounded(ratio(100 * skipped, total * sum(weights.values())))
    series, comparisons = summarize(weights, tonnes, applicable, defined)
    return dict(title='Tekne blok imalat ilerlemesi', hull=hull, date=report,
                assumption='Gün sonu, iki tarih dahil, takvim günlerine doğrusal dağılım varsayımı.',
                baseline=baseline, revised=revised, basis=basis, names=names,
                stage_weights={k: float(v) for k, v in weights.items()},
                block_tonnes={b:float(t) if t is not None else None for b,t in tonnes.items()},
                block_count=len(included), total_tonnes=float(total) if included else None,
                not_applicable=[dict(pair='/'.join(k), reason=v) for k, v in omitted.items()],
                not_applicable_share=omitted_share,
                unplanned=unplanned, pair_values=pair_values,
                mass_notes=mass_notes, future_pairs=len(future), late_unknown=late_unknown,
                excluded=[b for b, t in tonnes.items() if t is None],
                series=series, comparisons=comparisons, warnings=warnings, late=late)


def unplanned_note(data: dict, english: bool = False) -> str:
    counts = data['unplanned']
    count = sum(counts.values())
    label = (f'No plan dates, delay not assessed · {count} tasks' if english else
             f'Plan tarihi yok, gecikme kontrol edilemedi · {count} iş')
    return label + ' · ' + ', '.join(f'{stage} ({n})' for stage,n in counts.items())


def common_change(current: dict, old: dict, field: str) -> Optional[dict]:
    # Use the current applicable work for the denominator, including missing rows.
    def index(data):
        result = {}
        for pair in data['pair_values']:
            key = canonical(pair['block']), canonical(pair['stage'])
            value = pair[field]
            if key in result or (value is not None and
                                 (type(value) not in (float, int) or not 0 <= value <= 100)):
                raise ValueError
            result[key] = None if value is None else Decimal(str(value))
        return result

    before, after = index(old), index(current)
    tonnes = {canonical(k): Decimal(str(v)) for k,v in current['block_tonnes'].items() if v is not None}
    weights = {canonical(k): Decimal(str(v)) for k,v in current['stage_weights'].items()}
    total = covered = change = ZERO
    for key, value in after.items():
        block, stage = key
        if block not in tonnes:
            continue
        mass = tonnes[block] * weights[stage]
        total += mass
        if value is not None and before.get(key) is not None:
            covered += mass
            change += mass * (value - before[key])
    if covered:
        return dict(pp=rounded(change / covered), partial=covered < total or bool(current['excluded']),
                    coverage=None if current['excluded'] else rounded(100 * covered / total))


def compare(current: dict, old: dict) -> dict:
    try:
        if canonical(old['hull']) != canonical(current['hull']) or parse_day(old['date']) >= parse_day(current['date']):
            raise ValueError
        def pairs(data):
            return sorted((canonical(i['pair']), i['reason']) for i in data.get('not_applicable', []))
        unknown = 'stage_weights' not in old
        def masses(data):
            return {canonical(code):mass for code,mass in data['block_tonnes'].items()}
        mass_unknown = old.get('block_tonnes') is None
        changed = (old['total_tonnes'] != current['total_tonnes'] or old['names'] != current['names']
                   or (not mass_unknown and masses(old) != masses(current))
                   or pairs(old) != pairs(current)
                   or (not unknown and old['stage_weights'] != current['stage_weights']))
        result = dict(date=old['date'], common={}, scope_changed=changed, weights_unknown=unknown,
                      block_tonnes_unknown=mass_unknown)
        for field in ('reported', 'accepted'):
            before, after = (data['series'][field]['hull'] for data in (old, current))
            if before is not None and (type(before) not in (float, int) or not 0 <= before <= 100):
                raise ValueError
            result[field] = None if None in (before, after) else rounded(Decimal(str(after))-Decimal(str(before)))
            if result[field] is None and old.get('pair_values') and current.get('pair_values'):
                change = common_change(current, old, field)
                if change:
                    result['common'][field] = change
        return result
    except (ValueError, KeyError, AttributeError, TypeError):
        raise ValueError('Previous JSON: same hull, earlier YYYY-MM-DD and 0–100 percentages required / '
                         'Önceki JSON aynı tekne, daha eski YYYY-MM-DD ve 0–100 yüzdeleri içermeli') from None


def previous(current: dict, path: Path) -> dict:
    if path.is_symlink() or not path.is_file():
        raise ValueError('Previous: regular JSON file required / Önceki rapor JSON dosyası olmalı')
    try:
        return compare(current, json.loads(path.read_text(encoding='utf-8-sig')))
    except (json.JSONDecodeError, UnicodeError, RecursionError):
        raise ValueError('Invalid previous JSON / Önceki JSON geçersiz') from None


def pct(value):
    return '—' if value is None else f'%{value:.2f}'.replace('.', ',')


def share(item):
    if item['partial'] and item['coverage'] == 100:
        return '<%100'
    return pct(item['coverage'])


def render_series(lines, result, applicable_counts, split_pair):
    hint_pending = bool(result['series']['reported']['missing'])
    for key, item in result['series'].items():
        label = LABELS[key]
        if len(item['undefined']) == len(result['names']):
            lines.append(label + ' tanımlı değil')
            continue
        lines.append(f"\n{label} · Kapsam {share(item)}")
        if item['hull'] is not None:
            lines.append('Tekne ' + pct(item['hull']))
        else:
            lines.append('Hesaplanabilen kapsam · ' + pct(item['scope']))
        for code, value in item['stages'].items():
            if not applicable_counts[code]:
                display = 'Uygulanmaz'
            else:
                display = 'Plan tanımlı değil' if code in item['undefined'] else pct(value)
            lines.append(f"  {code} {result['names'][code]} · {display}")
        if item['missing']:
            lines.append('Eksik çiftler')
            groups = {}
            for pair in item['missing']:
                block, stage = split_pair(pair)
                groups.setdefault(stage, []).append(block)
            for stage, blocks in groups.items():
                label = f'{stage} · {len(blocks)} blok'
                if len(blocks) == applicable_counts[stage]:
                    lines.append(label + ', tümü')
                else:
                    lines.extend(textwrap.wrap(label + ' · ' + ', '.join(blocks), 110))
            if hint_pending:
                lines.append('Bu işlerden yapılmayacak olan varsa Bildirilen % hücresine Uygulanmaz, '
                             'Kanıt hücresine nedenini yazın. Yapılacak işleri boş bırakmayın, güncel yüzdeyi girin.')
                hint_pending = False


def render_delays(lines, result):
    lines.append('\nGeciken işler')
    for pair, source, finish, value in result['late']:
        lines.append(f'{pair} · {LABELS[source]} · {finish} · bildirilen {pct(value)}')
    if result['unplanned']:
        lines.append(unplanned_note(result))
    elif not result['late']:
        lines.append('Kesin geciken iş yok, aşağıdakiler değerlendirilemedi.' if result['late_unknown']
                     else 'Mevcut verilerde tespit edilmedi.')
    if result['late_unknown']:
        lines.append('\nGecikmesi değerlendirilemeyen işler')
        for item in result['late_unknown']:
            detail = f"{item['pair']} · {item['reason']}"
            if item['baseline_info']:
                detail += ' · Baz bitiş (bilgi) ' + item['baseline_info']
            if item['finish']:
                detail += f" · {LABELS[item['source']]} {item['finish']}"
            lines.append(detail)


def render(result: dict) -> str:
    lines = [result['title'], result['hull'] + ' · ' + result['date']]
    if 'previous' in result:
        delta = result['previous']
        lines.append('Önceki rapora göre fark · ' + delta['date'])
        for field in ('reported','accepted'):
            value = delta[field]
            diff = (f'{value:+.2f} yüzde puan'.replace('.', ',') if value is not None
                    else 'Tekne yüzdesi eksik, fark hesaplanamadı')
            if field in delta['common']:
                item = delta['common'][field]
                scope = 'yalnız tonajı bilinen bloklar' if item['coverage'] is None else 'kapsam ' + share(item)
                diff = f"Ortak kapsamda fark {item['pp']:+.2f} yüzde puan".replace('.', ',') + ' · ' + scope
            lines.append(LABELS[field] + ' · ' + diff)
        if delta['scope_changed']:
            lines.append('Kapsam değişti, fark yalnız yapılan işi göstermez')
        if delta['block_tonnes_unknown']:
            lines.append('Önceki raporda blok tonajı değişimi denetlenemedi')
        if delta['weights_unknown']:
            lines.append('Önceki raporda ağırlık değişimi denetlenemedi')
    if result['mass_notes']:
        lines.append('Tonaj yazımını kontrol edin · ' + ' · '.join(result['mass_notes']))
    if result['future_pairs']:
        lines.append(f"Bazı kayıtlar rapor tarihinden sonraya ait ({result['future_pairs']} çift). "
                     "İlerleme ve sapmalar bu tarihi yansıtmayabilir.")
    total = result['total_tonnes']
    mass = formatted(Decimal(str(total))) + ' t' if total is not None else '—'
    mass_label = 'Tonajı bilinen' if result['not_applicable'] else 'Hesaba giren'
    lines.extend([f"{mass_label} · {result['block_count']} blok · {mass}", result['assumption'],
                  'Bildirilen ilerleme kalite kabulü değildir.'])
    if result['excluded']:
        lines.append('Hesap yalnız tonajı bilinen bloklar için. Kapsam hesaplanamaz.')
        lines.extend(textwrap.wrap('Hariç tutulanlar · ' + ', '.join(result['excluded']), 110))
        lines.append('Tonnes: enter positive tonnes without grouping / Pozitif tonajı binlik ayırıcı olmadan girin')
    def split_pair(pair):
        # Stage codes may themselves contain a slash.
        block, stage = pair.rsplit('/', 1)
        if stage in result['names']:
            return block, stage
        for code in result['names']:
            if pair.endswith('/' + code):
                return pair[:-len(code)-1], code
        raise ValueError('Unknown stage / Tanımsız kademe · ' + pair)

    applicable_counts = dict.fromkeys(result['names'], result['block_count'] + len(result['excluded']))
    omitted = {}
    for entry in result['not_applicable']:
        block, stage = split_pair(entry['pair'])
        applicable_counts[stage] -= 1
        omitted.setdefault(stage, []).append((block, entry['reason']))
    if omitted:
        summary = f"Uygulanmayan işler · {len(result['not_applicable'])} çift"
        if result['not_applicable_share'] is not None:
            summary += f" · toplam ağırlığın {pct(result['not_applicable_share'])}'si"
        lines.extend([summary,
                      'Uygulanmayan işler hesaptan çıkarıldı. Tekne yüzdesi yeni iş yapılmadan değişmiş olabilir.',
                      'Tekne yüzdesi yalnız uygulanan çiftlerden hesaplandığı için kademe yüzdelerinin '
                      'ağırlıklı toplamından farklı olabilir.'])
        if not any(applicable_counts.values()):
            lines.append('Tüm çiftler uygulanmaz olarak işaretlendi. Hesaplanacak ilerleme yok.')
            for code, name in result['names'].items():
                lines.append(f'{code} {name} · Uygulanmaz')
            return finish_report(lines, result, omitted)
    render_series(lines, result, applicable_counts, split_pair)
    lines.append('\nSapma · ortak kapsam')
    for key, item in result['comparisons'].items():
        actual, plan = key.split('-')
        if item['pp'] is not None:
            diff = f"{item['pp']:+.2f}".replace('.', ',')
            lines.append(f"{LABELS[actual]} {pct(item['actual'])} − {LABELS[plan]} {pct(item['plan'])}"
                         f" = {diff} yüzde puan · kapsam {share(item)}")
    render_delays(lines, result)
    return finish_report(lines, result, omitted)


def finish_report(lines, result, omitted):
    if result['warnings']:
        lines.append('\nKontrol gereken kayıtlar')
        stages = {f"{r['block']}/{r['stage']}":r['stage'] for r in result['pair_values']}
        counts = {}
        for warning in result['warnings']:
            pair, _, reason = warning.rpartition(' · ')
            if pair in stages and reason in ('İlerleme var, gerçek başlangıç yok', '%100, gerçek bitiş yok'):
                key = stages[pair], reason
                counts.setdefault(key, []).append(pair)
            else:
                lines.append(warning)
        for (stage, reason), pairs in counts.items():
            label = pairs[0] if len(pairs)==1 else f'{stage} · {len(pairs)} iş'
            lines.append(f'{label} · {reason}')
    if omitted:
        lines.append('\nUygulanmayan işler')
        for stage, entries in omitted.items():
            lines.extend(textwrap.wrap(f"{stage} · {result['names'][stage]}", 110))
            for block, reason in entries:
                lines.extend(textwrap.wrap(f'  {block} · {reason}', 110, subsequent_indent='    '))
    return '\n'.join(lines)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tracker', type=Path)
    parser.add_argument('--previous', type=Path)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    try:
        report = calculate(args.tracker)
        if args.previous:
            report["previous"] = previous(report, args.previous)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else render(report))
