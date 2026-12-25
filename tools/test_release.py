"""Offline release checks. Run with python tools/test_release.py."""
from pathlib import Path
from zipfile import ZipFile
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "skills/arabic-motion"
DIST = ROOT / "install"


class Release(unittest.TestCase):
    def test_policy(self):
        policy = (SRC / "references/studio.md").read_text(encoding="utf8").split("## ١.")[0].split("## مراجعة الموجود")[-1].strip()
        self.assertIn("أكثر من نسخة نشطة", policy)
        self.assertIn("لا ترجع لإصدار أقدم", policy)
        self.assertIn("كتابة ثانية", policy)
        self.assertIn(policy, (ROOT / "INSTALL.md").read_text(encoding="utf8"))
        for ext in ("md", "mdc"):
            text = (DIST / ("arabic-motion." + ext)).read_text(encoding="utf8")
            self.assertIn(policy, text)
            self.assertIn("فاسأل عن الناقص فقط", text)
            self.assertNotIn("تفضيل المشروع المحلي", text)

    def test_direction(self):
        guide = (SRC / "references/direction.md").read_text(encoding="utf8")
        self.assertIn("Copyright (c) 2026 Smarty", guide)
        self.assertIn("references/direction.md", (SRC / "SKILL.md").read_text(encoding="utf8"))
        for ext in ("md", "mdc"):
            self.assertIn(guide.strip(), (DIST / ("arabic-motion." + ext)).read_text(encoding="utf8"))
        for suffix in ("", "-text-only"):
            with ZipFile(DIST / ("arabic-motion" + suffix + ".zip")) as z:
                self.assertIn("arabic-motion/references/direction.md", z.namelist())
                self.assertEqual("arabic-motion/scripts/check_shots.py" in z.namelist(), not suffix)

    def test_packages(self):
        meta = json.loads((SRC / "metadata.json").read_text(encoding="utf8"))
        self.assertEqual(meta["name"], "arabic-motion")
        for ref in meta["references"]:
            self.assertTrue((SRC / ref["file"]).is_file())
        for suffix in ("", "-text-only"):
            with ZipFile(DIST / ("arabic-motion" + suffix + ".zip")) as z:
                names = z.namelist()
                self.assertEqual(len(set(names)), len(names))
                self.assertEqual([n for n in names if n.endswith("SKILL.md")], ["arabic-motion/SKILL.md"])
                for n in names:
                    parts = n.split("/")
                    self.assertEqual(parts[0], "arabic-motion")
                    self.assertFalse(set(parts) & {"..", "", "node_modules", ".git", ".env"})
                    if suffix:
                        self.assertIn(parts[1], {"SKILL.md", "LICENSE", "metadata.json", "references"})
                    self.assertEqual(z.read(n), (SRC.parent / n).read_bytes())
                for f in ["metadata.json", "references/studio.md", "SKILL.md"]:
                    self.assertIn("arabic-motion/" + f, names)
                if not suffix:
                    self.assertIn("arabic-motion/templates/remotion-studio/package-lock.json", names)


if __name__ == "__main__":
    unittest.main()
