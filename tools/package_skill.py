"""Build portable Arabic Motion packages using only Python's standard library."""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "skills" / "arabic-motion"
OUT = ROOT / "install"
OUT.mkdir(exist_ok=True)
skip = {"node_modules", "__pycache__", ".cache", ".git", "out"}
paths = sorted(p for p in SRC.rglob("*") if p.is_file()
               and not skip.intersection(p.relative_to(SRC).parts)
               and p.suffix != ".pyc")
for text_only in (False, True):
    name = "arabic-motion" + ("-text-only" if text_only else "") + ".zip"
    with ZipFile(OUT / name, "w", compression=ZIP_DEFLATED) as pkg:
        for path in paths:
            rel = path.relative_to(SRC)
            if text_only and not (path.suffix in {".md", ".json"} or rel.name == "LICENSE"):
                continue
            if text_only and rel.parts[0] in {"templates", "tests", "scripts"}:
                continue
            entry = ZipInfo("arabic-motion/" + rel.as_posix())
            entry.external_attr = 0o100644 << 16
            pkg.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)
meta = json.loads((SRC / "metadata.json").read_text(encoding="utf-8"))
skill = (SRC / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[2]
standalone = (
    "# Arabic Motion | موشن عربي\n\n"
    "**وضع المحادثة:** استخدم التعليمات للتخطيط والسكربت والمراجعة فقط إذا لم تتوفر طرفية وملفات. "
    "لا تحاول تشغيل الأوامر أو تعد بتثبيت أو MP4 دون بيئة تنفيذ فعلية.\n\n"
    + skill + "\n\n## المراجع المضمّنة\n\n" +
    "\n\n".join(f"<!-- {p.relative_to(SRC).as_posix()} -->\n\n" + p.read_text(encoding="utf-8")
                  for p in paths if p.parent == SRC / "references" and p.suffix == ".md")
)
(OUT / "arabic-motion.md").write_text(standalone, encoding="utf-8")
(OUT / "arabic-motion.mdc").write_text(
    "---\ndescription: " + json.dumps(meta["description"], ensure_ascii=False)
    + "\nglobs:\nalwaysApply: false\n---\n\n" + standalone, encoding="utf-8")
