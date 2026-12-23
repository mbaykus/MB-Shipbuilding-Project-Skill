"""Rebuild the offline chat attachment from public, versioned skill resources."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/mb-shipbuilding-project-skill"
OUTPUT = ROOT / "MB-Universal.txt"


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
    for directory, count in [
        (SKILL / "references", 22), (SKILL / "vessel-profiles", 19),
        (SKILL / "templates/memory", 5), (ROOT / "templates/nb-tracker", 14),
        (ROOT / "templates/intake", 1), (ROOT / "templates/production", 1), (ROOT / "templates/weekly", 1), (ROOT / "templates/settings", 1),
        (ROOT / "templates/wbs", 1), (ROOT / "templates/project-reuse", 4), (ROOT / "templates/project-structure", 2), (ROOT / "templates/approvals", 1)
    ]:
        files = sorted(directory.glob("*.md"))
        if len(files) != count:
            raise ValueError(f"Review public file list in {directory}")
        for path in files:
            base = SKILL if SKILL in path.parents else ROOT
            sections.append("=== " + path.relative_to(base).as_posix() + " ===\n" +
                            path.read_text(encoding="utf-8").strip())
    for name in ("REV-PLAN.md", "DISCLAIMER.md", "LICENSING.md", "COMMERCIAL.md", "notices/MIT-v1.1.0.txt", "LICENSE"):
        sections.append(f"=== {name} ===\n" + (ROOT / name).read_text(encoding="utf-8").strip())
    return "\n\n".join(sections) + "\n"


def quick():
    version = (ROOT / "VERSION").read_text().strip()
    section = (ROOT / "docs/UNIVERSAL.md").read_text(encoding="utf8").split("## Short review / Kısa inceleme", 1)[1]
    return (f"MB · v{version} · Read only / Salt okunur · AGPL-3.0-only\n"
            "https://github.com/mbaykus/MB-Shipbuilding-Project-Skill\n" + section)


if __name__ == "__main__":
    (ROOT / "MB-Quick.txt").write_bytes(quick().encode("utf8"))
    OUTPUT.write_bytes(build().encode("utf-8"))
