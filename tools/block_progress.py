"""Read one hull's private BLOCK-PROGRESS.md. No changes or network access."""
import argparse
import json
from datetime import date
from decimal import Decimal
from pathlib import Path

if __package__:
    from .progress import amount, ratio, required, rounded
    from .risks import cells, charter, known
else:
    from progress import amount, ratio, required, rounded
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


def tables(path):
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
            if section not in HEADERS or section in data:
                raise ValueError(f'Check section / Bölümü doğrulayın L{n}')
            data[section] = []
            continue
        if section is None:
            continue
        row = cells(line)
        expected = HEADERS[section].split('|')
        if not line.startswith('|') or not line.endswith('|') or len(row) != len(expected):
            raise ValueError(f'Check table / Tabloyu doğrulayın L{n}')
        data[section].append(row)
    for section, header in HEADERS.items():
        rows = data.get(section, [])
        if len(rows) < 2 or rows[0] != header.split('|') or any(
                x.strip(':').strip('-') or x.count('-') < 3 for x in rows[1]):
            raise ValueError('Check columns / Sütunları doğrulayın · ' + section)
        data[section] = [row for row in rows[2:] if any(row)]
    return data


def number(value, key):
    return amount(value.replace(',', '.'), key)


def planned(start, finish, cutoff):
    elapsed = (cutoff - start).days + 1
    duration = (finish - start).days + 1
    return Decimal(100 * min(duration, max(0, elapsed))) / duration


def unique(rows, label):
    seen = set()
    for row in rows:
        key = required(row[0], label)
        if key in seen:
            raise ValueError('Check ID / Kimliği doğrulayın · ' + key)
        seen.add(key)
        yield row
    if not seen:
        raise ValueError('Missing / Eksik · ' + label)


def read_pair(row, cutoff, warnings, late):
    key = '/'.join(row[:2])

    def flag(message):
        warnings.append(f'{key} · {message}')

    def percent(value, field):
        if not known(value):
            return None
        result = number(value, key + ' ' + field)
        if result > 100:
            raise ValueError(f'{key} · {field} 0–100')
        return result

    def day(raw, field):
        if known(raw):
            try:
                return date.fromisoformat(raw)
            except ValueError:
                flag(field + ' tarihi geçersiz')
        return None

    reported = percent(row[2], 'Reported')
    accepted = percent(row[3], 'Accepted')
    if reported is not None and accepted is not None and accepted > reported:
        flag('Kabul edilen bildirilenden yüksek')
    values = {'reported': reported, 'accepted': accepted}
    if accepted and not known(row[10]):
        flag(f'Kanıtsız kabul %{accepted} hesap dışı')
        values['accepted'] = None

    ends = {}
    for name, index in [('base', 4), ('revised', 6), ('actual', 8)]:
        label = 'Gerçek' if name == 'actual' else LABELS[name]
        start = day(row[index], label + ' başlangıç')
        end = day(row[index+1], label + ' bitiş')
        inverted = start and end and end < start
        if inverted:
            flag(label + ' bitişi başlangıçtan önce')
        if name == 'actual':
            if (accepted or reported) and not start:
                flag('İlerleme var, gerçek başlangıç yok')
            if 100 in (accepted, reported) and not end:
                flag('%100, gerçek bitiş yok')
            if any(d and d > cutoff for d in (start, end)):
                flag('Gerçek tarih rapor tarihinden sonra')
        else:
            values[name] = None
            if start and end and not inverted:
                values[name] = planned(start, end, cutoff)
            if end and not inverted:
                ends[name] = end
            if bool(start) != bool(end):
                flag(label + ' tarih aralığı eksik')
    source = 'revised' if any(map(known, row[6:8])) else 'base'
    if source in ends and ends[source] < cutoff and reported is not None and reported < 100:
        late.append((key, source, ends[source].isoformat(), rounded(reported)))
    updated = day(row[11], 'Güncelleme')
    if updated and updated > cutoff:
        flag('Güncelleme rapor tarihinden sonra')
    return values


def summarize(weights, tonnes, records, defined):
    # Only known masses enter the denominator. Never infer whole-hull coverage.
    mass = {(b, s): t*w for b, t in tonnes.items() if t is not None
            for s, w in weights.items()}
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


def calculate(root):
    data = tables(root / 'BLOCK-PROGRESS.md')
    if len(data['Project']) != 1:
        raise ValueError('One project required / Tek proje gerekli')
    hull, report, baseline, revised, basis = data['Project'][0]
    charter(root, required(hull, 'Hull ID'))
    cutoff = date.fromisoformat(required(report, 'Report date'))
    weights, names, tonnes = {}, {}, {}
    for code, name, weight in unique(data['Stages'], 'Stage'):
        names[code] = required(name, code)
        weights[code] = number(weight, code)
    if sum(weights.values()) != 100:
        raise ValueError('Weights must total 100% / Kademe ağırlıkları toplamı %100 olmalı')
    for block, _, raw, _ in unique(data['Blocks'], 'Block'):
        try:
            tonnes[block] = number(raw, block) or None
        except ValueError:
            tonnes[block] = None
    records, warnings, late = {}, [], []
    defined = {'base': set(), 'revised': set()}
    for row in data['Progress']:
        b, s = row[:2]
        if b not in tonnes or s not in weights or (b, s) in records:
            raise ValueError(f'Unknown or duplicate pair / Tanımsız veya yinelenen çift · {b}/{s}')
        records[b, s] = read_pair(row, cutoff, warnings, late)
        for name, i in [('base', 4), ('revised', 6)]:
            if any(map(known, row[i:i+2])):
                defined[name].add(s)
    for b in tonnes:
        for s in weights:
            if (b, s) not in records:
                warnings.append(f'{b}/{s} · Eksik blok-kademe çifti')
                records[b, s] = {}
    series, comparisons = summarize(weights, tonnes, records, defined)
    return dict(title='Tekne blok imalat ilerlemesi', hull=hull, date=report,
                assumption='Gün sonu, iki tarih dahil, takvim günlerine doğrusal dağılım varsayımı.',
                baseline=baseline, revised=revised, basis=basis, names=names,
                excluded=[b for b, t in tonnes.items() if t is None],
                series=series, comparisons=comparisons, warnings=warnings, late=late)


def render(result):
    def pct(value):
        return '—' if value is None else f'%{value:.2f}'.replace('.', ',')

    def share(item):
        if item['partial'] and item['coverage'] == 100:
            return '<%100'
        return pct(item['coverage'])

    lines = [result['title'], result['hull'] + ' · ' + result['date'], result['assumption'],
             'Bildirilen ilerleme kalite kabulü değildir.']
    if result['excluded']:
        lines.append('Hesap yalnız tonajı bilinen bloklar için. Kapsam hesaplanamaz. Hariç tutulanlar · '
                     + ', '.join(result['excluded']))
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
            display = 'Plan tanımlı değil' if code in item['undefined'] else pct(value)
            lines.append(f"  {code} {result['names'][code]} · {display}")
        if item['missing']:
            lines.append('Eksik çiftler · ' + ', '.join(item['missing']))
    lines.append('\nSapma · ortak kapsam')
    for key, item in result['comparisons'].items():
        actual, plan = key.split('-')
        if item['pp'] is not None:
            diff = f"{item['pp']:+.2f}".replace('.', ',')
            lines.append(f"{LABELS[actual]} {pct(item['actual'])} − {LABELS[plan]} {pct(item['plan'])}"
                         f" = {diff} yüzde puan · kapsam {share(item)}")
    lines.append('\nGeciken işler')
    for pair, source, finish, value in result['late']:
        lines.append(f'{pair} · {LABELS[source]} · {finish} · bildirilen {pct(value)}')
    if not result['late']:
        lines.append('Mevcut verilerde tespit edilmedi.')
    if result['warnings']:
        lines.extend(['\nKontrol gereken kayıtlar', *result['warnings']])
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tracker', type=Path)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    try:
        report = calculate(args.tracker)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else render(report))
