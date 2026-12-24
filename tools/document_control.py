"""Offline checks for an authorized private directory. No uploads or workbook edits."""
import argparse
import hashlib
import json
import re
import zipfile
from collections import defaultdict
from pathlib import Path

if __package__:
    from .excel import form
    from .risks import known
else:
    from excel import form
    from risks import known


def digest(path):
    result = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            result.update(chunk)
    return result.hexdigest()


def scan(root):
    if not root.is_dir() or root.is_symlink():
        raise ValueError('Expected private directory')
    import os
    def failed(error):
        raise error
    for directory, dirs, files in os.walk(root, onerror=failed):
        for item in sorted(dirs + files):
            path = Path(directory) / item
            key = path.relative_to(root).as_posix()
            if path.is_symlink():
                yield key, None
            elif item in files:
                yield key, digest(path) if path.is_file() else None


def duplicates(files):
    hashes, names = defaultdict(list), defaultdict(list)
    for name, value in files.items():
        if value:
            hashes[value].append(name)
            names[Path(name).name.casefold()].append(name)
    return dict(identical=[g for g in hashes.values() if len(g) > 1],
                name_conflicts=[g for g in names.values() if len({files[x] for x in g}) > 1],
                skipped_links_or_special=[x for x in files if not files[x]])


class SheetRows(list):
    """Keep the workbook calendar with its raw serials."""
    def __init__(self, epoch1904):
        super().__init__()
        self.epoch1904 = epoch1904


def read_rows(book, sheet, first=6, text_columns=()):
    """Read literal MDR or WBS values without evaluating formulas."""
    with form.workbook_xml(book) as (names, xml):
        meta, epoch, links = form.workbook_info(xml)
        entries = [e for e in meta.findall('.//{*}sheet') if e.get('name') == sheet]
        if len(entries) != 1:
            raise ValueError('Missing or duplicate sheet / Eksik veya yinelenen sayfa: ' + sheet)
        rid = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
        path = links[entries[0].get(rid)]

        def string(node):
            return ''.join(t.text or '' for t in node.findall('.//{*}t'))
        strings = []
        if 'xl/sharedStrings.xml' in names:
            strings = list(map(string, xml('xl/sharedStrings.xml')))
        rows = SheetRows(epoch)
        remaining = 32 * 1024**2
        seen = set()
        for row in xml(path).findall('.//{*}row'):
            label = row.get('r', '')
            if (not re.fullmatch('[1-9][0-9]{0,5}', label)
                    or int(label) > 100000 or label in seen):
                raise ValueError(f'{sheet}: invalid or duplicate row / geçersiz veya yinelenen satır {label}')
            seen.add(label)
            if int(label) < first:
                continue
            values = {}
            used = set()
            for cell in row.findall('{*}c'):
                address = cell.get('r', '')
                match = re.fullmatch('([A-Z]{1,3})([1-9][0-9]*)', address)
                if not match or match[2] != label or address in used:
                    raise ValueError(f'{sheet}!{address}: unique A1 cell / benzersiz A1 hücresi')
                used.add(address)
                key = match[1]
                if cell.find('{*}f') is not None or cell.get('t') == 'e':
                    raise ValueError('Review nonliteral cell ' + sheet + '!' + cell.get('r'))
                val = cell.findtext('{*}v') or ''
                if cell.get('t') == 's':
                    if not val.isdigit() or int(val) >= len(strings):
                        raise ValueError(f'{sheet}!{address}: bad string index / geçersiz metin dizini')
                    val = strings[int(val)]
                elif cell.get('t') == 'inlineStr':
                    val = string(cell)
                remaining -= len(val.encode('utf-8'))
                if remaining < 0:
                    raise ValueError('Sheet too large / Sayfa çok büyük')
                if val and key in text_columns and cell.get("t") not in ("s","inlineStr","str"):
                    raise ValueError("Use text for code at "+cell.get("r"))
                if val:
                    values[key] = val
            if values:
                rows.append(values)
        return rows


def requirements(rows, registered):
    result = defaultdict(list)
    seen = set()
    for row in rows:
        key = row.get('A')
        if not key or key in seen:
            raise ValueError('Missing or duplicate requirement ID')
        seen.add(key)
        state = row.get('G', 'Unknown')
        if state == 'Complete' and (row.get('F') not in registered or not known(row.get('I'))):
            state = 'Verify'
        result[state].append(key)
    return dict(result)


def index(rows, hull):
    records = {}
    for row in rows:
        key = row.get('L')
        if not hull or hull != row.get('M') or not key or key in records:
            raise ValueError('Check hull and unique MDR IDs')
        records[key] = row
    return records


def related(links, key):
    return [r for r in links if key in (r.get('B'), r.get('D'), r.get('E'))]


def release_review(records, number, field_revision=None):
    """Screen candidates, never authorize manufacturing."""
    issues = {k:r for k,r in records.items() if r.get('A') == number}
    active = [k for k,r in issues.items() if r.get('E') == 'Yes']
    result = dict(issues=list(issues), marked_active=active, review='Verify release')
    if len(active) == 1:
        row = issues[active[0]]
        if row.get('D') in ('AFC','IFC') and all(row.get(c) for c in 'CUVW'):
            result['review'] = ('Revision mismatch' if field_revision and row['C'] != field_revision
                                else 'Check release scope and open holds')
    return result


def outstanding(rows, cutoff, owner=None):
    """Plain lists default to the Excel 1900 calendar for compatibility."""
    from datetime import date
    epoch = getattr(rows, 'epoch1904', False)
    limit = date.fromisoformat(cutoff)

    def serial(value):
        text = str(value if value is not None else '').strip()
        if re.fullmatch(r'[0-9]+(?:[.][0-9]+)?', text):
            text = text.split('.')[0]  # day-level deadline, ignore time of day
            if not epoch and int(text) <= 60:
                raise ValueError('Ambiguous Excel date')
        return date.fromisoformat(form.excel_date(text, epoch))

    result = []
    for r in rows:
        if owner and r.get('I') != owner:
            continue
        if r.get('J') in ('Closed', 'No reply required'):
            continue
        try:
            due = serial(r['G'])
            state = 'Overdue' if due < limit else 'Due today' if due == limit else 'Upcoming'
        except (KeyError, ValueError, OverflowError):
            state = 'Verify due date'
        replied = False
        issue = None
        if known(str(r.get('H') or '')):
            try:
                replied = serial(r['H']) <= limit
            except (ValueError,OverflowError):
                pass
            if not replied:
                issue = 'Verify reply date / Yanıt tarihini doğrula'
        result.append(dict(ref=r.get('A'), record=r.get('B'), owner=r.get('I'),
                           replied=replied, reply_review=issue, action=r.get('L'), timing=state))
    return result


def search(records, query):
    import unicodedata
    def tokens(text):
        text = unicodedata.normalize('NFKD', text.casefold().replace('ı','i'))
        text = ''.join(c for c in text if not unicodedata.combining(c))
        return re.findall(r'[a-z0-9]+', text)
    terms = set(tokens(query))
    if not terms:
        raise ValueError('Enter terms')
    return [key for key,row in records.items()
            if terms <= set(tokens(' '.join(row.values())))]


def report(book, hull, query=None, number=None, revision=None, as_of=None, owner=None, tag=None):
    records = index(read_rows(book,'Register'), hull)
    result = {'versions':len(records)}
    if query:
        result['matches'] = {k: {c:records[k].get(c) for c in 'ABCDEFG'} for k in search(records, query)}
    if tag:
        result['links'] = related(read_rows(book,'Relationships'),tag)
        result['photo_pairs'] = photo_pairs(read_rows(book,'Relationships'),tag)
    if number:
        result['release'] = release_review(records,number,revision)
    if as_of:
        result['actions'] = outstanding(read_rows(book,'Transmittals'),as_of,owner)
    result['requirements'] = requirements(read_rows(book,'Requirements'),records)
    return result


def photo_pairs(links, target):
    result = {'Before':[], 'After':[]}
    for row in links:
        if row.get('D') == target and row.get('C') in result and row.get('B'):
            result[row['C']].append(row['B'])
    return result


def verified_digests(events):
    """One immutable MDR issue must resolve to one verified file digest."""
    baseline = {}
    for event in events:
        if event.get('J') != 'Verified':
            continue
        key = event.get('B')
        value = event.get('H','').lower()
        if not re.fullmatch('[0-9a-f]{64}',value) or baseline.get(key,value) != value:
            value = None
        baseline[key] = value
    return baseline


def audit(root, book, hull):
    """Compare a private single-hull folder and the MDR. Do not change either."""
    if root.is_symlink() or not root.is_dir():
        raise ValueError('Check root')
    root = root.resolve()
    if __package__:
        from .delivery_package import local
    else:
        from delivery_package import local
    records = index(read_rows(book,'Register'),hull)
    baseline = verified_digests(read_rows(book,'File History'))
    files = {k:v for k,v in scan(root) if root/k != book.absolute()
             and not k.startswith(('nb-tracker/', '.git/'))}
    result = duplicates(files)
    issues = defaultdict(list)
    tracked = set()
    versions = defaultdict(set)
    for key, row in records.items():
        try:
            path = local(root,row)
        except (ValueError,KeyError):
            issues['invalid_path'].append(key)
            continue
        name = path.relative_to(root).as_posix()
        if name in tracked:
            issues['reused_path'].append(key)
        tracked.add(name)
        expected = baseline.get(key)
        if not files.get(name):
            issues['missing_or_unavailable'].append(key)
            if expected:
                for candidate, value in files.items():
                    if value == expected:
                        issues['possible_moves'].append([key,candidate])
        else:
            if not expected:
                issues['no_verified_digest'].append(key)
            elif expected != files[name]:
                issues['changed'].append(key)
            if row.get('A') and row.get('C'):
                versions[(row['A'],row['C'],path.suffix.lower())].add(files[name])
        if row.get('X') and row['X'] not in records:
            issues['broken_previous_id'].append(key)
    for (number, revision, ext), values in versions.items():
        if len(values)>1:
            issues['revision_conflicts'].append([number,revision,ext])
    for name,value in files.items():
        if not value:
            continue
        path=root/name
        if not path.stat().st_size:
            issues['empty'].append(name)
        if path.suffix.lower() in ('.docx','.xlsx','.pptx','.zip'):
            try:
                with zipfile.ZipFile(path) as archive:
                    if sum(f.file_size for f in archive.infolist()) > 128*1024*1024:
                        issues['not_checked_large'].append(name)
                    elif archive.testzip():
                        issues['archive_error'].append(name)
            except (OSError,RuntimeError,zipfile.BadZipFile):
                issues['archive_error'].append(name)
    result.update(issues)
    result['unregistered']=sorted(set(files)-tracked)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument("--mdr", type=Path)
    parser.add_argument("--audit", action="store_true")
    parser.add_argument("--hull")
    for flag in ("query","number","revision","as-of","owner","tag"):
        parser.add_argument("--" + flag)
    args = parser.parse_args()
    if args.audit and not args.mdr:
        parser.error("--audit requires --mdr")
    if not args.mdr and any((args.query,args.tag,args.revision,args.number,args.owner,args.as_of,args.hull)):
        parser.error("Register options require --mdr")
    if args.mdr:
        if not args.hull or args.mdr.is_symlink():
            parser.error("Supply --hull and a regular workbook")
        if args.audit:
            print(json.dumps(audit(args.root,args.mdr,args.hull),ensure_ascii=False,indent=2))
            return
        result = report(args.mdr,args.hull,args.query,args.number,args.revision,args.as_of,args.owner,args.tag)
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return
    print(json.dumps(duplicates(dict(scan(args.root))), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError) as exc:
        raise SystemExit(str(exc)) from None
