"""The package itself: specification, links, licences, and nothing private."""
import json
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FILES = [p for p in ROOT.rglob("*") if p.is_file() and not {".git", "__pycache__", "dist"} & set(p.relative_to(ROOT).parts)]
TEXT = [p for p in FILES if p.suffix in {".md", ".py", ".json", ".svg", ".txt", ""}]


class Spec(unittest.TestCase):
    def setUp(self):
        _, fm, self.body = (ROOT / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)
        self.fm = yaml.safe_load(fm)

    def test_frontmatter(self):
        self.assertEqual(self.fm["name"], "nutz-design-studio")
        self.assertRegex(self.fm["name"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertTrue(0 < len(self.fm["description"]) <= 1024)
        self.assertNotRegex(self.fm["description"], r"[<>]")
        self.assertLessEqual(len(self.fm["compatibility"]), 500)
        self.assertLessEqual(set(self.fm), {"name", "description", "license", "compatibility", "metadata", "allowed-tools"})
        self.assertTrue(all(isinstance(v, str) for v in self.fm["metadata"].values()))

    def test_plugin_manifest_matches_the_skill(self):
        m = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual((m["name"], m["version"]), (self.fm["name"], self.fm["metadata"]["version"]))
        self.assertTrue((ROOT / m["icon"]).exists())

    def test_length(self):
        self.assertLess(len(self.body.splitlines()), 500)
        self.assertLess(len(self.body.split()) * 1.5, 5000)

    def test_size_is_asked_before_the_workflow(self):
        self.assertLess(self.body.index("## Ask for the size first"), self.body.index("## Workflow"))

    def test_eight_modes(self):
        self.assertEqual(len(list((ROOT / "references" / "design-modes").glob("*.md"))), 8)


class Links(unittest.TestCase):
    def test_relative_links_exist(self):
        for p in FILES:
            if p.suffix != ".md":
                continue
            for link in re.findall(r"(?:\]\(|src=\")([^)\"#]+)", p.read_text(encoding="utf-8")):
                if not re.match(r"[a-z]+:", link):
                    self.assertTrue((p.parent / link).exists(), f"{p.relative_to(ROOT)} -> {link}")


class Licences(unittest.TestCase):
    def test_every_font_is_registered_and_licensed(self):
        from fontTools.ttLib import TTFont
        d = ROOT / "assets" / "fonts"
        reg = json.loads((d / "fonts.json").read_text())["families"]
        listed = {f["file"] for v in reg.values() for f in v["files"]}
        self.assertEqual(listed, {p.name for p in d.glob("*.ttf")})
        for v in reg.values():
            self.assertIn("SIL OPEN FONT LICENSE", (d / v["licence_file"]).read_text(encoding="utf-8").upper())
            for f in v["files"]:
                t = TTFont(d / f["file"])
                self.assertIn("SIL Open Font License", t["name"].getDebugName(13))
                self.assertEqual(t["OS/2"].fsType, 0)

    def test_attribution(self):
        credits = (ROOT / "CREDITS.md").read_text(encoding="utf-8")
        for s in ("Anthropic", "ComposioHQ", "Nishanth Sivasamy", "Principles studied", "Gowtham Krishnamoorthy", "719bc4d7", "be2a4069"):
            self.assertIn(s, credits)
        self.assertIn("Copyright 2026 Anthropic, PBC.", (ROOT / "NOTICE").read_text())
        self.assertIn("Copyright 2026 Anthropic, PBC.", (ROOT / "licenses" / "anthropic-canvas-design-LICENSE.txt").read_text())


class Clean(unittest.TestCase):
    def test_no_secrets_or_machine_paths(self):
        bad = re.compile(r"(sk-[A-Za-z0-9]{16}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20}|BEGIN [A-Z ]*PRIVATE KEY|/home/[a-z]+/|/Users/[A-Za-z]+/|C:\\\\Users|/mnt/user-data)")
        for p in TEXT:
            if p.name == "test_package.py":
                continue
            m = bad.search(p.read_text(encoding="utf-8"))
            self.assertIsNone(m, f"{p.relative_to(ROOT)}: {m and m.group(0)}")

    def test_no_internal_brands_in_the_skill(self):
        for p in [ROOT / "SKILL.md", *(ROOT / "references").rglob("*.md"), *(ROOT / "scripts").glob("*.py"), *(ROOT / "assets").glob("*.json"), *(ROOT / "examples").rglob("*.svg")]:
            self.assertNotRegex(p.read_text(encoding="utf-8"), r"(?i)comez|sports ?wander|wacrm")

    def test_size(self):
        self.assertLess(sum(p.stat().st_size for p in FILES), 30 * 1024 * 1024)


if __name__ == "__main__":
    unittest.main()
