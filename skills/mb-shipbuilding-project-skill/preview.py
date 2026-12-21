"""Read-only vessel profile preview. Python 3.9+, standard library."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "vessel-profiles"
ROUTES = dict(RULE="03", DESIGN="02", MAKER="04", ITP="09", TEST="10", DOC="10")


def preview(ids, custom=()):
    files = {p.name[:2]: p for p in ROOT.glob("[0-9][0-9]-*.md")}
    selected = []
    for code in dict.fromkeys(ids):
        if code not in files:
            raise ValueError(f"Unknown profile {code}")
        selected.append((code, files[code]))
    for path in custom:
        if not re.fullmatch(r"X-[a-z0-9-]+[.]md", path.name) or path.stem in ids:
            raise ValueError(f"Expected unique X-name.md: {path}")
        if any(code == path.stem for code, _ in selected):
            raise ValueError(f"Duplicate custom ID: {path.stem}")
        selected.append((path.stem, path))
    if not selected:
        raise ValueError("Select at least one profile")
    merged = {}
    for code, path in selected:
        seen = set()
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|") or line.startswith(("| Key |", "|---")):
                continue
            key, reg, check = [part.strip() for part in line.strip("|").split("|")]
            if not check or ROUTES.get(key) != reg or key in seen:
                raise ValueError(f"Invalid row in {path}: {key}")
            seen.add(key)
            merged.setdefault((key, reg, check), []).append(code)
        if seen != set(ROUTES):
            raise ValueError(f"Incomplete profile: {path}")
    return merged


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--custom", action="append", type=Path, default=[])
    args = parser.parse_args()
    try:
        rows = preview(args.ids, args.custom)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print("| Profiles | Key | Register | Candidate | Scope |")
    print("|---|---|---|---|---|")
    for (key, reg, check), sources in rows.items():
        print(f"| {', '.join(sources)} | {key} | {reg} | {check} | TBD |")
