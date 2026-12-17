"""Offline checks for the portable subset and project installer."""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import install

ROOT = install.SOURCE.parent
SKILLS = sorted(install.SOURCE.iterdir())
NAMES = {skill.name for skill in SKILLS}
LINK = re.compile(r"\[[^]]+\]\(([^)]+)\)")


class Collection(unittest.TestCase):
    def test_portable_headers_and_content(self):
        self.assertEqual(len(SKILLS), 18)
        descriptions = set()
        for folder in SKILLS:
            with self.subTest(skill=folder.name):
                description = install.metadata(folder)
                self.assertIn("Skip ", description)
                self.assertNotIn(description, descriptions)
                descriptions.add(description)
                body = (folder / "SKILL.md").read_text(encoding="utf-8")
                for heading in ("Workflow", "Decision example", "Verification", "Further reading"):
                    self.assertEqual(body.count("## " + heading), 1)
                self.assertIn("\nAvoid ", body)
                self.assertIn("\nPrefer ", body)
                self.assertIn("](https://", body)
                self.assertLess(len(body.split()), 500)

    def test_catalog_and_eval_coverage(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        catalog = re.findall(r"\[([a-z-]+)\]\(skills/\1/SKILL.md\)", readme)
        self.assertCountEqual(catalog, NAMES)
        evaluation = (ROOT / "docs/evaluation.md").read_text(encoding="utf-8")
        self.assertCountEqual(re.findall(r"^\| (go-[a-z-]+) \|", evaluation, re.M), NAMES)

    def test_links_and_self_containment(self):
        linked = set()
        for doc in [ROOT / "README.md", *(ROOT / "docs").glob("*.md"),
                    *install.SOURCE.rglob("*.md")]:
            for url in LINK.findall(doc.read_text(encoding="utf-8")):
                if url.startswith("https://"):
                    continue
                target = (doc.parent / url).resolve()
                self.assertTrue(target.is_file(), (doc, target))
                boundary = doc.parent if doc.name == "SKILL.md" else ROOT
                self.assertTrue(target.is_relative_to(boundary))
                linked.add(target)
        refs = set(install.SOURCE.glob("*/references/*.md"))
        self.assertGreaterEqual(len(refs), 7)
        self.assertFalse(refs - linked)

    def test_bad_headers_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "go-example"
            folder.mkdir()
            for name, desc in [("wrong", '"ok"'), ("go-example", '""'),
                               ("go-example", '"'+ "x" * 1025 + '"')]:
                (folder / "SKILL.md").write_text(
                    f"---\nname: {name}\ndescription: {desc}\n---\n# Test\n", encoding="utf-8")
                with self.assertRaises(ValueError):
                    install.metadata(folder)


class Installer(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name).resolve() / "example project"
        self.project.mkdir()

    def cli(self, *args):
        subprocess.run([sys.executable, str(ROOT / "install.py"), str(self.project), *args],
                       cwd=self.project, check=True, capture_output=True)

    def test_default_cli_and_repeat(self):
        self.cli("--dry-run")
        self.assertFalse(list(self.project.iterdir()))
        self.cli()
        for location in [".claude", ".agents"]:
            self.assertEqual(install.inventory(self.project / location / "skills"),
                             install.inventory(install.SOURCE))
        self.assertEqual(install.install(self.project), [])

    def test_selective(self):
        self.cli("--agent", "antigravity", "--only", "go-database")
        self.assertFalse((self.project / ".claude").exists())
        self.assertEqual(install.install(self.project, "codex", ["go-database"]), [])
        self.assertEqual(len(list(self.project.rglob("SKILL.md"))), 1)
        self.cli("--agent", "claude", "--only", "go-testing")
        self.assertTrue((self.project / ".claude/skills/go-testing/SKILL.md").exists())

    def test_preflight_preserves_conflicts(self):
        old = self.project / ".claude/skills/go-testing/SKILL.md"
        old.parent.mkdir(parents=True)
        old.write_text("custom")
        with self.assertRaises(ValueError):
            install.install(self.project)
        self.assertEqual(old.read_text(), "custom")
        self.assertFalse((self.project / ".agents").exists())

    def test_preserve_user_files(self):
        rules = self.project / "AGENTS.md"
        rules.write_text("original")
        other = self.project / ".agents/skills/unrelated/SKILL.md"
        other.parent.mkdir(parents=True)
        other.write_text("keep")
        install.install(self.project)
        self.assertEqual((rules.read_text(), other.read_text()), ("original", "keep"))

    def test_unknown_name(self):
        with self.assertRaises(ValueError):
            install.install(self.project, only=["../docs"])
        self.assertFalse(list(self.project.iterdir()))

    def test_linked_destination(self):
        try:
            (self.project / ".agents").symlink_to(self.project.parent, target_is_directory=True)
        except OSError:
            self.skipTest("symlink creation unavailable")
        with self.assertRaises(ValueError):
            install.install(self.project)
        self.assertFalse((self.project.parent / "skills").exists())
