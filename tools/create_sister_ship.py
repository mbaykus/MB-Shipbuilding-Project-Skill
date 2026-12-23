"""Use a reviewed definition list only. Never read a live sister hull tree."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DEFINITIONS = {'folders','reports','milestones','fields','activities','inspection',
               'requirements','workflow','equipment','calendar','codes','modules'}
CANDIDATES = {'milestones','inspection','requirements','workflow','equipment','calendar'}


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}', value):
        raise ValueError('Expected a simple identifier')
    return value


def standard(data):
    if set(data) != {'name','revision','definitions'} or not isinstance(data['definitions'],dict):
        raise ValueError('Supply a reviewed template, never project records')
    identifier(data['name'])
    if not re.fullmatch(r'[0-9]+(?:\.[0-9]+)*',data['revision']):
        raise ValueError('Invalid template revision')
    for key,values in data['definitions'].items():
        if key not in DEFINITIONS or not isinstance(values,list):
            raise ValueError(key)
        for value in values:
            identifier(value)
        if len(values)!=len(set(values)):
            raise ValueError('Repeated definition')
    return data


def plan(data, source, target, choices):
    standard(data)
    if identifier(source).casefold() == identifier(target).casefold():
        raise ValueError('Choose a different hull')
    if not choices or set(choices)-set(data['definitions']):
        raise ValueError('Select template categories')
    rules = data['definitions']
    return {'source':source,'hull':target,'template':data['name'],'revision':data['revision'],
            'definitions':{k:rules[k] for k in choices if k not in CANDIDATES},
            'pending':{k:rules[k] for k in choices if k in CANDIDATES}}


def create(parent, data, source, target, choices, reviewed):
    import tempfile
    result = plan(data,source,target,choices)
    folder = parent/target
    if reviewed != result or not parent.is_dir() or parent.absolute()!=parent.resolve():
        raise ValueError('Changed plan or invalid parent')
    if folder.exists() or folder.is_symlink():
        raise FileExistsError(folder)
    with tempfile.TemporaryDirectory(dir=parent) as tmp:
        draft = Path(tmp)/target
        tracker = draft/'nb-tracker'
        (tracker/'memory').mkdir(parents=True)
        for name in result['definitions'].get('folders',[]):
            if name.casefold()=='nb-tracker' or not re.fullmatch('[0-9]{2}-[A-Za-z0-9-]+',name):
                raise ValueError('Use numbered project folders')
            (draft/name).mkdir()
        for group in ['nb-tracker','weekly','settings','approvals','memory']:
            base = ROOT/'templates'/group
            if group=='memory':
                base=ROOT/'skills/mb-shipbuilding-project-skill/templates/memory'
            for path in base.glob('*.md'):
                text=path.read_text(encoding='utf8').replace('**Hull / Tekne** — TBD','**Hull / Tekne** — '+target)
                text=text.replace('Hull ID / Tekne no. = TBD','Hull ID / Tekne no. = '+target)
                text=text.replace('| Hull ID and yard |  |  |',f'| Hull ID and yard | {target} | User |')
                dest=tracker/'memory' if group=='memory' else tracker
                (dest/path.name).write_text(text,encoding='utf8')
        if len(list(tracker.glob('[0-9][0-9]-*.md')))!=14 or len(list((tracker/'memory').glob('*.md')))!=5:
            raise ValueError('Missing blank masters')
        (tracker/'Reuse.json').write_text(json.dumps(result,indent=2),encoding='utf8')
        folder.mkdir(mode=0o700)
        for item in draft.iterdir():
            item.rename(folder/item.name)
    return folder


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('template',type=Path)
    parser.add_argument('source')
    parser.add_argument('target')
    parser.add_argument('categories',nargs='+')
    parser.add_argument('--apply',type=Path,metavar='PRIVATE_PARENT')
    parser.add_argument('--reviewed',type=Path)
    a=parser.parse_args()
    args=(json.loads(a.template.read_text(encoding='utf8')),a.source,a.target,a.categories)
    if a.apply is None:
        print(json.dumps(plan(*args),indent=2))
    elif a.reviewed:
        print(create(a.apply,*args,json.loads(a.reviewed.read_text(encoding='utf8'))))
    else:
        parser.error('Review a saved plan first')


if __name__=='__main__':
    main()
