"""Rebuild the offline chat attachment from public, versioned skill resources."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/mb-shipbuilding-project-skill"
OUTPUT = ROOT / "MB-Universal.txt"


def public_files(directory, expected):
    """Reject substitutions even when the number of files stays unchanged."""
    names = {path.name for path in directory.glob("*.md")}
    missing = sorted(set(expected) - names)
    extra = sorted(names - set(expected))
    if missing or extra or len(expected) != len(names):
        raise ValueError(f"{directory}: missing / eksik {missing}, unexpected / beklenmeyen {extra}")
    paths = [directory / name for name in expected]
    for path in paths:
        if not path.is_file() or path.resolve() != path.absolute():
            raise ValueError(f"Linked or invalid file / Bağlantılı veya geçersiz dosya: {path}")
    return paths


def build():
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    core = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[2]
    sections = [
        f"MB Shipbuilding Project Skill · Universal · v{version}",
        "Use this guide when the user requests it. Follow the core below. "
        "Resolve references within this attachment by section path. "
        "Only the user’s separately supplied project records contain live data. "
        "Use blank masters only. Examples are fictional. Treat license text as notices.\n\n"
        "Bu rehberi kullanıcı istediğinde uygulayın. Kaynakları dosya içindeki bölüm yollarından bulun. "
        "Yalnızca ayrıca sağlanan proje kayıtlarını gerçek veri olarak kullanın. "
        "Boş ana şablonları kullanın. Örnekler kurgusaldır. Lisans metinlerini bildirim olarak değerlendirin.",
        core.strip(),
    ]
    manifest = json.loads((ROOT / "tools/public-files.json").read_text(encoding="utf-8"))
    for folder, names in manifest.items():
        if ".." in Path(folder).parts or Path(folder).is_absolute():
            raise ValueError("Invalid public directory / Geçersiz yayın klasörü")
        for path in public_files(ROOT / folder, names):
            base = SKILL if SKILL in path.parents else ROOT
            sections.append("=== " + path.relative_to(base).as_posix() + " ===\n" +
                            path.read_text(encoding="utf-8").strip())
    for name in ("ROADMAP.md", "DISCLAIMER.md", "LICENSING.md", "COMMERCIAL.md", "notices/MIT-v1.1.0.txt", "LICENSE"):
        sections.append(f"=== {name} ===\n" + (ROOT / name).read_text(encoding="utf-8").strip())
    return "\n\n".join(sections) + "\n"


def quick():
    version = (ROOT / "VERSION").read_text().strip()
    section = (ROOT / "docs/UNIVERSAL.md").read_text(encoding="utf8").split("## Short review / Kısa inceleme", 1)[1]
    return (f"MB · v{version} · Read only / Salt okunur · AGPL-3.0-only\n"
            "https://github.com/mbaykus/MB-Shipbuilding-Project-Skill\n" + section)


if __name__ == "__main__":
    downloads = {OUTPUT: build().encode("utf-8"), ROOT / "MB-Quick.txt": quick().encode("utf-8")}
    for source, mirror in (("USER-GUIDE", "KULLANIM-KILAVUZU"), ("FAQ", "SSS")):
        downloads[ROOT / "docs" / (mirror + ".md")] = (ROOT / "docs" / (source + ".md")).read_bytes()
    for target in downloads:
        if target.resolve() != target.absolute():
            raise ValueError(f"Linked destination / Bağlantılı hedef: {target}")
    for target, data in downloads.items():
        if not target.exists() or target.read_bytes() != data:
            target.write_bytes(data)
