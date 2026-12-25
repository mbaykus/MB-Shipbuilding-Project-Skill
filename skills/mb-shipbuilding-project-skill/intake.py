"""Optional MB workbook import / İsteğe bağlı MB form aktarımı (Python 3.9+)."""
import argparse
from contextlib import contextmanager
import hashlib
from io import BytesIO
import json
import os
import posixpath
import re
import stat
import tempfile
import xml.etree.ElementTree as ET
from datetime import date, timedelta
from pathlib import Path
from zlib import error as ZipError
from zipfile import ZipFile, BadZipFile

MAX_ROWS = 100_000
MAX_BYTES = 32 * 1024**2

IDS = [f"P{p}-{i:02}" for p, n in enumerate((4, 9, 5, 2)) for i in range(1, n + 1)]
HEADERS = {
    "Form": ["Kimlik", "Soru", "Yanıt", "Bilgi durumu", "Kaynak veya gerekçe"],
    "Olaylar": ["Olay", "Takip biçimi", "Ödeme bağlantısı", "Baz tarih", "Sorumlu", "Dayanak / not"],
}
# Only reported, non-approval facts are writable by this standalone helper.
FIELDS = {
    "P1-01": "Vessel type and principal particulars",
    "P1-04": "Class, notation, flag and applicable rule editions",
    "P1-05": "Class, notation, flag and applicable rule editions",
    "P2-04": "Currency and reporting time zone",
    "P2-05": "Currency and reporting time zone",
}
CHARTER = "00-project-charter.md"


def excel_date(value, epoch1904=False):
    if not value:
        return ""
    if re.fullmatch(r"[0-9]+(?:\.0+)?", value):
        days = int(value.split(".")[0])
        if epoch1904:
            return (date(1904, 1, 1) + timedelta(days=days)).isoformat()
        if days in (0, 60):
            raise ValueError("invalid Excel date")
        return (date(1899, 12, 31) + timedelta(days=days - (days > 60))).isoformat()
    if date.fromisoformat(value).isoformat() != value:
        raise ValueError("expected YYYY-MM-DD")
    return value


@contextmanager
def workbook_xml(path):
    """Bound archive size and reject active content before reading worksheet XML."""
    try:
        with ZipFile(path) as z:
            names = z.namelist()
            if (len(names) != len(set(names)) or len(names) > 500
                    or sum(i.file_size for i in z.infolist()) > MAX_BYTES
                    or any(n.lower().endswith("vbaproject.bin")
                           or n.lower().startswith("xl/macrosheets/") for n in names)):
                raise ValueError("unsupported workbook / desteklenmeyen çalışma kitabı")

            def xml(name):
                data = z.read(name)
                if b"<!DOCTYPE" in data.upper() or b"\0" in data:
                    raise ValueError("unsupported XML / desteklenmeyen XML")
                return ET.fromstring(data)

            yield names, xml
    except (BadZipFile, ZipError, RuntimeError, ET.ParseError, KeyError, EOFError) as exc:
        raise ValueError("Invalid workbook / Geçersiz çalışma kitabı") from exc


def workbook_info(xml):
    book = xml("xl/workbook.xml")
    props = book.find("{*}workbookPr")
    flag = props.get("date1904", "0") if props is not None else "0"
    if flag not in ("0", "1", "true", "false"):
        raise ValueError("Invalid date system / Geçersiz tarih sistemi")
    links = {}
    for rel in xml("xl/_rels/workbook.xml.rels"):
        if not rel.get("Type", "").endswith("/worksheet"):
            continue
        key = rel.get("Id")
        target = posixpath.normpath(posixpath.join("xl", rel.get("Target", ""))).lstrip("/")
        if (not key or key in links or rel.get("TargetMode", "Internal") != "Internal"
                or not target.startswith("xl/worksheets/") or not target.endswith(".xml")):
            raise ValueError("Invalid worksheet link / Geçersiz sayfa bağlantısı")
        links[key] = target
    return book, flag in ("1", "true"), links


def require_visible(sheet):
    if sheet.get("state", "visible") != "visible":
        raise ValueError(f"{sheet.get('name')}: visible sheet required / görünür sayfa gerekli")


def checked_rows(tree, name):
    """Require explicit row numbers, including after gaps. Never infer positions."""
    seen = set()
    for row in tree.iterfind(".//{*}sheetData/{*}row"):
        label = row.get("r", "")
        if (not re.fullmatch("[1-9][0-9]{0,5}", label)
                or int(label) > MAX_ROWS or label in seen):
            raise ValueError(f"{name}: unique row 1–{MAX_ROWS} required / "
                             f"benzersiz satır numarası gerekli ({label or '?'})")
        seen.add(label)
        yield int(label), row


def checked_cells(row, name):
    """Match each cell to its row before applying reader-specific filters."""
    used = set()
    for cell in row.iterfind("{*}c"):
        address = cell.get("r", "")
        match = re.fullmatch("([A-Z]{1,3})([1-9][0-9]{0,5})", address)
        if not match or match[2] != row.get("r") or address in used:
            raise ValueError(f"{name}!{address}: unique A1 cell / benzersiz A1 hücresi")
        used.add(address)
        yield match[1], cell


def read_workbook(path):
    """Read only the two input sheets. Never evaluate formulas or follow links."""
    with workbook_xml(path) as (names, xml):
        book, epoch, links = workbook_info(xml)
        remaining = MAX_BYTES
        strings = []
        if "xl/sharedStrings.xml" in names:
            strings = ["".join(t.text or "" for t in si.findall("./{*}t"))
                       for si in xml("xl/sharedStrings.xml")]
        rid = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
        sheets = {}
        for sheet in book.findall(".//{*}sheet"):
            name = sheet.get("name")
            if name not in HEADERS:
                continue
            require_visible(sheet)
            if name in sheets:
                raise ValueError(f"{name}: duplicate sheet / yinelenen sayfa")
            rows = {}
            cols = "ABCDEF"[:len(HEADERS[name])]
            for row, line in checked_rows(xml(links[sheet.get(rid)]), name):
                for col, cell in checked_cells(line, name):
                    if col not in cols:
                        continue
                    address = cell.get("r")
                    cells = rows.setdefault(row, {})
                    if cell.find("{*}f") is not None:
                        raise ValueError(f"{name}!{address}: duplicate or formula")
                    kind = cell.get("t", "n")
                    raw = cell.findtext("{*}v", "")
                    if kind == "s":
                        if not raw.isdigit() or int(raw) >= len(strings):
                            raise ValueError("bad string index")
                        raw = strings[int(raw)]
                    elif kind == "inlineStr":
                        raw = "".join(t.text or "" for t in cell.findall(".//{*}t"))
                    elif kind not in ("n", "str", "d"):
                        raise ValueError(f"{name}!{address}: invalid cell type")
                    remaining -= len(raw.encode("utf-8"))
                    if remaining < 0:
                        raise ValueError("Form too large / Form çok büyük")
                    cells[col] = raw.strip()
            if [rows.get(4, {}).get(c) for c in cols] != HEADERS[name]:
                raise ValueError(f"{name}: check headings / başlıkları kontrol edin")
            sheets[name] = rows
        if set(sheets) != set(HEADERS):
            raise ValueError("Form and Olaylar required / Form ve Olaylar gerekli")
        return parse_rows(sheets, epoch)


def parse_rows(sheets, epoch=False):
    demo = any("Kurgusal" in rows.get(1, {}).get("A", "") for rows in sheets.values())
    fields, events, issues = {}, [], []
    for i, r in sorted(sheets["Form"].items()):
        if i < 5 or not any(r.values()):
            continue
        key, value, status, source = (r.get(c, "") for c in "ACDE")
        if key not in IDS or key in fields:
            issues.append(f"Form!A{i}: duplicate/unknown ID")
            continue
        if key == "P0-03" and value and not status:
            status = "Bildirildi"
        if status == "Uygulanmaz" and source and not key.startswith("P0-") and not value:
            state = "excluded"
        elif status in ("", "Beklemede", "Bilinmiyor") and not value:
            state = "pending"
        elif status == "Bildirildi" and value:
            state = "reported"
            if key in ("P1-06", "P2-02"):
                try:
                    value = excel_date(value, epoch)
                except (ValueError, OverflowError):
                    state = "invalid"
        else:
            state = "invalid"
        fields[key] = (state, value, source, f"Form!C{i}")
    issues.extend("missing " + k for k in IDS if k not in fields)
    seen = {}
    for i, r in sorted(sheets["Olaylar"].items()):
        if i < 5 or not any(r.values()):
            continue
        label, mode, payment, when, owner, source = (r.get(c, "") for c in "ABCDEF")
        key = " ".join(label.casefold().split())
        status = "review"
        if not label or mode not in ("Kilometre taşı", "Faaliyet", "Karar bekliyor") or payment not in ("Evet", "Hayır", "Bilinmiyor", ""):
            status = "invalid"
        try:
            when = excel_date(when, epoch)
        except (ValueError, OverflowError):
            status = "invalid"
        if key in seen:
            seen[key]["status"] = status = "ambiguous"
        item = dict(id=f"Olaylar!A{i}", event=label, mode=mode, payment=payment,
                    baseline=when, owner=owner, source=source, status=status)
        events.append(item)
        seen[key] = item
    return demo or fields.get("P0-01", ("", ""))[1].upper() == "NB-DEMO", fields, events, issues


def basis(text):
    if text.count("## Project basis / Proje esasları") != 1:
        raise ValueError("check charter format / proje biçimini kontrol edin")
    block = text.split("## Project basis / Proje esasları", 1)[1].split("\n## ", 1)[0]
    result = {}
    for line in block.splitlines():
        if line.startswith("| "):
            cells = [s.strip() for s in line.strip()[1:-1].split("|")]
            if len(cells) != 3 or cells[0] in result:
                raise ValueError("ambiguous charter / proje tanımı belirsiz")
            result[cells[0]] = (line, cells[1], cells[2])
    return result


def components(value, label):
    if value in ("", "TBD"):
        return {}
    pairs = {}
    for part in value.split(" · "):
        k, sep, v = part.partition("=")
        if not sep or FIELDS.get(k) != label or not v or k in pairs:
            return None
        pairs[k] = v
    return pairs


def safe(value):
    return all(c.isprintable() and c not in "|<>\\`" for c in value) and " · " not in value


def compare_events(events, tracker):
    milestones = tracker / "01-milestones.md"
    if not events or not milestones.is_file() or milestones.is_symlink():
        return
    matches = {}
    for line in milestones.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not re.match(r"^\|\s*MS-",line):
            continue
        cells = [x.strip().replace(r"\|","|") for x in re.split(r"(?<!\\)\|",line[1:].removesuffix("|"))]
        if len(cells) == 14:
            matches.setdefault(" ".join(cells[1].casefold().split()), []).append(cells)
    for event in events:
        if event["status"] != "review":
            continue
        rows = matches.get(" ".join(event["event"].casefold().split()), [])
        if len(rows) > 1:
            event["status"] = "ambiguous"
        elif rows:
            row = rows[0]
            event["match"] = row[0]
            event["existing_baseline"] = row[3]
            event["status"] = "matched-review"
            if event["mode"] == "Faaliyet" or (
                event["baseline"] and row[3] not in ("", "TBD", event["baseline"])
            ):
                event["status"] = "conflict"


def preview(path, tracker=None, hull=None):
    path = Path(path)
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("workbook exceeds 32 MiB")
    raw = path.read_bytes()
    demo, fields, events, issues = read_workbook(BytesIO(raw))
    demo = demo or path.name.casefold() == "mb-ornek.xlsx"
    charter, text, rows = None, "", {}
    if tracker:
        charter = Path(tracker) / CHARTER
        if charter.is_symlink() or charter.resolve().parent == Path(__file__).resolve().parents[2] / "templates/nb-tracker":
            raise ValueError("use a private tracker")
        text = charter.read_text(encoding="utf-8")
        rows = basis(text)
        if not hull or rows["Hull ID and yard"][1] != hull:
            raise ValueError("confirm exact charter hull / tekneyi doğrulayın")
        if demo or fields.get("P0-01", ())[:2] != ("reported", hull):
            raise ValueError("use standalone preview for demo or unverified hull")
        memory = Path(tracker) / "memory"
        if memory.is_symlink():
            raise ValueError("verify memory folder")
        for name in ("PROJECT_CONTEXT", "PROJECT_STATUS", "DECISION_LOG",
                     "SESSION_LOG", "LESSONS_LEARNED"):
            entry = memory / (name + ".md")
            if entry.is_symlink():
                raise ValueError("verify memory file")
            if entry.exists():
                with entry.open(encoding="utf-8") as stream:
                    header = [stream.readline().strip() for _ in range(3)]
                if f"Hull ID / Tekne no. = {hull}" not in header:
                    raise ValueError("verify memory hull / hafıza teknesini doğrulayın")
        compare_events(events, Path(tracker))
    if demo:
        issues.append("DEMO: preview only")
    if not hull or hull.upper() in ("TBD", "N/A") or fields.get("P0-01", ())[:2] != ("reported", hull):
        issues.append("unconfirmed hull")
    if fields.get("P0-04", ())[:2] != ("reported", "Onayla düzenleme"):
        issues.append("draft only")
    if not charter:
        issues.append("no tracker")
    result = {}
    for k, (state, value, source, address) in fields.items():
        row = {"state": state, "cell": address}
        result[k] = row
        if state != "reported":
            continue
        if k.startswith(("P0-", "P3-")):
            row["state"] = "session"
            continue
        row.update(value=value, source=source)
        if k not in FIELDS or not rows:
            row["state"] = "review"
            continue
        label = FIELDS[k]
        _, old, ref = rows[label]
        values, refs = components(old, label), components(ref, label)
        if values is None or refs is None or set(values) != set(refs):
            row.update(state="unchanged" if old == value else "conflict", before=old)
            continue
        row["before"] = values.get(k, "")
        if not source or source.upper() in ("TBD", "N/A") or not safe(value) or not safe(source) or value.upper() in ("TBD", "N/A"):
            row["state"] = "review"
        elif k == "P2-05" and not re.fullmatch("[A-Z]{3}", value):
            row["state"] = "invalid"
        elif k == "P2-04" and not valid_zone(value):
            row["state"] = "invalid"
        elif k in values:
            row["state"] = "unchanged" if values[k] == value else "conflict"
            if values[k] == value and refs[k].partition(" — ")[2] != source:
                row["state"] = "review"
        else:
            row["state"] = "new"
    plan = dict(issues=issues, fields=result, events=events)
    token = hashlib.sha256()
    for part in (str(charter.resolve()) if charter else "", hull or "", text, json.dumps(plan)):
        token.update(part.encode() + b"\0")
    token.update(raw)
    plan["snapshot"] = token.hexdigest()
    return plan, text


def valid_zone(value):
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
    try:
        ZoneInfo(value)
        return True
    except (ValueError, ZoneInfoNotFoundError):
        return False


def apply(path, tracker, hull, snapshot, approved, editor):
    plan, original = preview(path, tracker, hull)
    if not snapshot or plan["snapshot"] != snapshot or plan["issues"]:
        raise ValueError("blocked or stale / engel var veya önizleme eski")
    if not approved or not editor.strip() or not safe(editor):
        raise ValueError("explicit IDs and editor required")
    changes = []
    for k in dict.fromkeys(approved):
        item = plan["fields"].get(k, {})
        if k not in FIELDS or item.get("state") not in ("new", "unchanged"):
            raise ValueError(f"{k}: review required / inceleme gerekli")
        if item["state"] == "new":
            changes.append(k)
    if not changes:
        return []
    text = original
    if text.count("## History / Geçmiş") != 1 or not text.rstrip().endswith("|"):
        raise ValueError("check history table")
    for k in changes:
        label = FIELDS[k]
        line, old, ref = basis(text)[label]
        item = plan["fields"][k]
        value = item["value"]
        source = f'{item["cell"]} — {item["source"]}'
        def merge(raw, new):
            return " · ".join(f"{i}={v}" for i, v in {**components(raw, label), k: new}.items())
        if text.splitlines().count(line) != 1:
            raise ValueError("ambiguous row")
        text = text.replace(line, f"| {label} | {merge(old, value)} | {merge(ref, source)} |", 1)
        text = text.rstrip() + f"\n| {date.today()} | {k} | TBD | {value} | Reported / Bildirildi — {source} | {editor} |\n"
    charter = Path(tracker) / CHARTER
    with tempfile.NamedTemporaryFile(dir=tracker, delete=False, mode="w", encoding="utf-8") as tmp:
        tmp.write(text)
    try:
        os.chmod(tmp.name, stat.S_IMODE(charter.stat().st_mode))
        if preview(path, tracker, hull)[0]["snapshot"] != snapshot:
            raise ValueError("changed during review")
        os.replace(tmp.name, charter)
        if charter.read_text(encoding="utf-8") != text:
            raise ValueError("verify saved charter")
    finally:
        Path(tmp.name).unlink(missing_ok=True)
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["preview", "resume", "apply"])
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--tracker", type=Path)
    parser.add_argument("--hull")
    parser.add_argument("--snapshot")
    parser.add_argument("--approve", nargs="+")
    parser.add_argument("--editor", default="")
    args = parser.parse_args()
    try:
        if args.action == "apply":
            result = {"saved": apply(args.workbook, args.tracker, args.hull, args.snapshot,
                                     args.approve, args.editor)}
        else:
            result = preview(args.workbook, args.tracker, args.hull)[0]
            if args.action == "resume":
                result["fields"] = {k: v for k, v in result["fields"].items()
                                    if v["state"] not in ("unchanged", "session")}
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, KeyError, IndexError, OSError, BadZipFile, ET.ParseError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
