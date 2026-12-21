"""Read-only vessel profile preview. Python 3.9+, standard library."""
import argparse
import json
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
            if code in files:
                check = check.partition("<br>")[0].strip()
            if not check or ROUTES.get(key) != reg or key in seen:
                raise ValueError(f"Invalid row in {path}: {key}")
            seen.add(key)
            merged.setdefault((key, reg, check), []).append(code)
        if seen != set(ROUTES):
            raise ValueError(f"Incomplete profile: {path}")
    return merged


def render(rows, lang="tr"):
    labels = dict(RULE="Mevzuat", DESIGN="Tasarım", MAKER="Ekipman",
                  ITP="Muayene", TEST="Test", DOC="Belge")
    tr = lang == "tr"
    translations = json.loads((ROOT.parent / "preview-tr.json").read_text(encoding="utf-8")) if tr else {}
    yield ("| Profil | Konu | Kayıt | İncelenecek husus | Kapsam |" if tr else
           "| Profiles | Key | Register | Candidate | Scope |")
    yield "|---|---|---|---|---|"
    for (key, reg, check), sources in rows.items():
        label = labels[key] if tr else key
        if tr and any(code.isdigit() for code in sources):
            check = translations.get(check, check)
        scope = "Henüz belirlenmedi" if tr else "TBD"
        yield f"| {', '.join(sources)} | {label} | {reg} | {check} | {scope} |"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gemi profili önizlemesi / Vessel profile preview")
    parser.add_argument("ids", nargs="*", help="Profil numaraları / Profile IDs")
    parser.add_argument("--lang", choices=("tr", "en"), default="tr", help="Çıktı dili / Language")
    parser.add_argument("--custom", action="append", type=Path, default=[], help="Özel profil / Custom profile")
    args = parser.parse_args()
    try:
        rows = preview(args.ids, args.custom)
        print(*render(rows, args.lang), sep="\n")
    except (OSError, ValueError) as error:
        message = str(error)
        if args.lang == "tr":
            for src, dst in [
                ("Unknown profile", "Bilinmeyen profil"),
                ("Expected unique X-name.md", "Benzersiz X-ad.md dosyası bekleniyor"),
                ("Duplicate custom ID", "Tekrarlanan özel profil kodu"),
                ("Select at least one profile", "En az bir profil seçin"),
                ("Invalid row in", "Geçersiz satır"),
                ("Incomplete profile", "Eksik profil"),
            ]:
                message = message.replace(src, dst)
        parser.error(message)
