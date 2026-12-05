"""Verify that Git failures are distinct from clean and flagged staging."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SHIELD = Path(__file__).resolve().parents[1] / ".agents/scripts/pre_commit_secrets_shield.py"


class SecretsShieldTests(unittest.TestCase):
    def test_clean_staging_and_synthetic_private_key_marker(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            clean = subprocess.run([sys.executable, str(SHIELD), str(root)], capture_output=True, encoding="utf-8")
            self.assertEqual(clean.returncode, 0, clean.stderr)
            marker = "-----BEGIN {}-----".format("PRIVATE KEY")
            (root / "sample.txt").write_text(marker + "\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "sample.txt"], check=True)
            blocked = subprocess.run([sys.executable, str(SHIELD), str(root)], capture_output=True, encoding="utf-8")
            self.assertEqual(blocked.returncode, 1, blocked.stdout + blocked.stderr)
            self.assertNotIn(marker, blocked.stdout + blocked.stderr)

    def test_git_failure_blocks_the_check(self):
        with tempfile.TemporaryDirectory() as temporary:
            result = subprocess.run(
                [sys.executable, str(SHIELD), temporary], capture_output=True, encoding="utf-8",
            )
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            self.assertIn("[BLOCKED]", result.stderr)
            self.assertNotIn("[PASS]", result.stdout)
