"""Offline checks for an authorized private directory. No uploads or workbook edits."""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile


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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    args = parser.parse_args()
    print(json.dumps(duplicates(dict(scan(args.root))), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
