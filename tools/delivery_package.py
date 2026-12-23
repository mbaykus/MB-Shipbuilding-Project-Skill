"""Build a private staging copy from an approved selection. Never distribute."""
import argparse
import json
from pathlib import Path
from shutil import copyfileobj
if __package__:
    from .document_control import digest, index, read_rows, requirements, known, verified_digests
else:
    from document_control import digest, index, read_rows, requirements, known, verified_digests

GROUPS = ('01-As-Built-Drawings','02-Certificates','03-Equipment-Manuals',
          '04-Test-Reports','05-Spare-Parts','06-Special-Tools','07-Warranty','08-Delivery-Protocols')


def local(root, row):
    name = row['F']
    folder = row['G'].rstrip('/')
    parts = folder.split('/') + [name]
    path = root
    for part in parts:
        if part in ('', '.', '..') or any(c in part for c in '/\\:\0') or part[-1] in ' .':
            raise ValueError('Unsafe path')
        path /= part
        if path.is_symlink() or path.resolve() != path.absolute():
            raise ValueError('Linked path')
    return path


def preview(root, book, hull, selection):
    if root.is_symlink() or book.is_symlink() or not hull or not selection:
        raise ValueError('Confirm hull, root and selection')
    records = index(read_rows(book,'Register'), hull)
    obligations = read_rows(book,'Requirements')
    states = requirements(obligations, records)
    complete = set(states.get('Complete', []))
    verified = verified_digests(read_rows(book,'File History'))
    active = {}
    for record in records.values():
        if record.get('E','').strip().casefold() == 'yes':
            number = record.get('A','').strip().casefold()
            active[number] = active.get(number,0) + 1
    outputs = set()
    files = []
    for key, category in selection.items():
        row = records[key]
        accepted = [x['A'] for x in obligations if x['A'] in complete and x.get('F') == key]
        if (not accepted or category not in GROUPS or row.get('E') != 'Yes'
                or (category == '01-As-Built-Drawings' and row.get('D') != 'As-Built')
                or row.get('D') not in ('Approved','As-Built','AFC','IFC')
                or active.get(row.get('A','').strip().casefold()) != 1
                or not all(known(row.get(c)) for c in 'ACUVW')):
            raise ValueError('Verify acceptance and issue: '+key)
        source = local(root,row)
        target = category+'/'+source.name
        if not source.is_file() or not source.stat().st_size or target.casefold() in outputs:
            raise ValueError('Empty, unavailable or conflicting file')
        if digest(source) != verified.get(key):
            raise ValueError('Verify File History / Dosya geçmişini doğrula · '+key)
        outputs.add(target.casefold())
        files.append(dict(id=key, number=row['A'], revision=row['C'], requirements=accepted,
                          target=target, sha256=verified[key], source=source.relative_to(root).as_posix()))
    included = {a for f in files for a in f['requirements']}
    return dict(hull=hull, register=digest(book), files=files,
                excluded=[x['A'] for x in obligations if x['A'] not in included])


def stage(root, book, plan, destination):
    if destination.exists() or destination.is_symlink() or not destination.parent.is_dir():
        raise ValueError('Choose a new output directory')
    if destination.parent.resolve() != destination.parent.absolute():
        raise ValueError('Linked output')
    selected = {f['id']:f['target'].split('/')[0] for f in plan['files']}
    if preview(root,book,plan['hull'],selected) != plan:
        raise ValueError('Stale plan')
    destination.mkdir(mode=0o700)
    # The index is written last. Without it the folder is incomplete.
    for item in plan['files']:
        path = destination/item['target']
        path.parent.mkdir(exist_ok=True)
        with (root/item['source']).open('rb') as src, path.open('xb') as dst:
            copyfileobj(src,dst)
        if digest(path) != item['sha256']:
            raise ValueError('Content changed. Do not use partial copy.')
    manifest = destination/'00-Document-Index'
    manifest.mkdir()
    with (manifest/'Index.json').open('x',encoding='utf8') as output:
        json.dump(dict(hull=plan['hull'], excluded=plan['excluded'],
                       files=[{k:v for k,v in f.items() if k!='source'} for f in plan['files']]),
                  output,indent=2,ensure_ascii=False)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('hull')
    parser.add_argument('items',nargs='+',help='MDR-ID=category')
    parser.add_argument('--apply',type=Path,metavar='NEW_PRIVATE_PATH')
    parser.add_argument('--reviewed',type=Path)
    args=parser.parse_args()
    root=args.root.absolute()
    book=root/'Master-Document-Register.xlsx'
    selection=dict(x.split('=',1) for x in args.items)
    if len(selection)!=len(args.items):
        parser.error('Duplicate ID')
    result=preview(root,book,args.hull,selection)
    if args.apply:
        if not args.reviewed or json.loads(args.reviewed.read_text(encoding='utf8'))!=result:
            parser.error('Reviewed preview required')
        stage(root,book,result,args.apply.absolute())
    else:
        print(json.dumps(result, indent=2))
