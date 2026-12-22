"""Preview selected private hull folders. Use --apply only after review."""
import argparse
from pathlib import Path


def folders(root, choices=(), apply=False):
    catalog = Path(__file__).resolve().parents[1] / 'templates/project-structure/FOLDER-STRUCTURE.md'
    groups = [line.split() for line in catalog.read_text(encoding='utf8').split('```text')[1].split('```')[0].strip().splitlines()]
    allowed = {g[0].rstrip('/') for g in groups}
    allowed.update(g[0] + child for g in groups for child in g[1:])
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise ValueError('Choose an existing private hull root')
    targets = {}
    for key in dict.fromkeys(choices or ['90-Inbox']):
        if key not in allowed:
            raise ValueError(key)
        path = root
        for part in key.split('/'):
            path /= part
            if path.is_symlink() or (path.exists() and not path.is_dir()):
                raise ValueError(path)
        targets[path] = 'existing' if path.exists() else 'planned'
    if apply:
        for path in targets:
            if targets[path] == 'planned':
                path.mkdir(parents=True, exist_ok=True)
                targets[path] = 'created'
    return targets


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root')
    parser.add_argument('folders', nargs='*')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    for path, state in folders(args.root, args.folders, args.apply).items():
        print(state, path)
