"""Exercise the installer from a checkout with independently editable packages."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InstallerTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        scripts = root / "checkout" / "scripts"
        scripts.mkdir(parents=True)
        self.installer = scripts / "install_core.py"
        shutil.copyfile(ROOT / "scripts" / self.installer.name, self.installer)
        self.source = scripts.parent / ".agents" / "skills"
        self.project = root / "project"
        self.project.mkdir()
        self.destination = self.project / ".agents" / "skills"
        for name in ("sample", "alternative"):
            package = self.source / name
            package.mkdir(parents=True)
            (package / "SKILL.md").write_text(f"# {name}\n", encoding="utf-8")

    def run_install(self, *args, status=0):
        result = subprocess.run(
            [sys.executable, str(self.installer), "--project", str(self.project),
             "--target", "codex", *args],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        return result.stdout

    def test_preview_and_install_optional_skill(self):
        source = self.source / "sample"
        cache = source / "__pycache__"
        cache.mkdir()
        (cache / "generated.pyc").touch()
        first = self.run_install("--skill", "sample", "--dry-run")
        self.assertIn("install:", first)
        self.assertEqual(list(self.project.iterdir()), [])
        self.run_install("--skill", "sample", "--skill", "sample")
        target = self.destination / "sample"
        self.assertTrue((target / "SKILL.md").is_file())
        self.assertFalse((target / "__pycache__").exists())
        self.assertIn("unchanged:", self.run_install("--skill", "sample"))

    def test_preview_and_update_intact_installation(self):
        source = self.source / "sample"
        target = self.destination / "sample"
        (source / "obsolete.md").write_text("Old reference\n", encoding="utf-8")
        self.run_install("--skill", "sample")

        (source / "obsolete.md").unlink()
        (source / "SKILL.md").write_text("# New version\n", encoding="utf-8")
        self.assertIn("update:", self.run_install("--skill", "sample", "--dry-run"))
        self.assertTrue((target / "obsolete.md").exists())
        self.assertIn("update:", self.run_install("--skill", "sample"))
        self.assertFalse((target / "obsolete.md").exists())
        self.assertEqual((target / "SKILL.md").read_text(encoding="utf-8"), "# New version\n")
        self.assertIn("unchanged:", self.run_install("--skill", "sample"))

    def test_conflict_blocks_every_write(self):
        self.run_install("--skill", "sample")
        installed = self.destination / "sample" / "SKILL.md"
        installed.write_text("# Edited locally\n", encoding="utf-8")
        for options in (("--dry-run",), ()):
            result = self.run_install("--skill", "alternative", "--skill", "sample", *options, status=1)
            self.assertIn("conflict:", result)
            self.assertFalse((self.destination / "alternative").exists())
            self.assertEqual(installed.read_text(encoding="utf-8"), "# Edited locally\n")

    def test_legacy_identical_install_remains_unmanaged(self):
        target = self.destination / "sample"
        shutil.copytree(self.source / "sample", target)
        self.assertIn("identical unmanaged package", self.run_install("--skill", "sample"))
        self.assertFalse((target / ".foundry-install.json").exists())
        (self.source / "sample" / "SKILL.md").write_text("# Different\n", encoding="utf-8")
        self.assertIn("conflict:", self.run_install("--skill", "sample", status=1))

    def test_preview_fails_if_destination_parent_is_a_file(self):
        (self.project / ".agents").write_text("not a directory\n", encoding="utf-8")
        self.run_install("--skill", "sample", "--dry-run", status=1)
