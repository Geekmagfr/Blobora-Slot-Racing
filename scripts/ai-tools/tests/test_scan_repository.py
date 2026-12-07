"""Tests du scanner de dépôt avec la bibliothèque standard unittest."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "inventory"
    / "scan_repository.py"
)


class ScanRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        (self.root / "docs").mkdir()
        (self.root / ".local").mkdir()
        (self.root / "node_modules").mkdir()
        (self.root / "README.md").write_text("# test\n", encoding="utf-8")
        (self.root / "docs" / "guide.md").write_text("guide\n", encoding="utf-8")
        (self.root / ".local" / "cache.json").write_text("{}\n", encoding="utf-8")
        (self.root / "node_modules" / "ignored.js").write_text("ignored", encoding="utf-8")

    def tearDown(self):
        self.temp_dir.cleanup()

    def run_scanner(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(self.root), *args],
            text=True,
            capture_output=True,
            check=False,
        )

    def test_inventory_is_sorted_and_ignores_generated_directories(self):
        result = self.run_scanner()
        self.assertEqual(result.returncode, 0, result.stderr)

        report = json.loads(result.stdout)
        paths = [entry["path"] for entry in report["files"]]

        self.assertEqual(paths, ["README.md", "docs/guide.md"])
        self.assertEqual(report["summary"]["file_count"], 2)
        self.assertEqual(report["summary"]["total_size_bytes"], 13)
        self.assertEqual(report["summary"]["extension_counts"], {".md": 2})
        self.assertNotIn(".local/cache.json", paths)
        self.assertNotIn("node_modules/ignored.js", paths)

    def test_report_can_be_written_to_local_directory(self):
        output = self.root / ".local" / "reports" / "inventory.json"
        result = self.run_scanner("--output", str(output))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(output.is_file())
        report = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(report["summary"]["file_count"], 2)

    def test_refuses_to_write_outside_local_directory(self):
        protected = self.root / "README.md"
        original = protected.read_text(encoding="utf-8")
        result = self.run_scanner("--output", "README.md")

        self.assertEqual(result.returncode, 2)
        self.assertIn("doit être écrit sous", result.stderr)
        self.assertEqual(protected.read_text(encoding="utf-8"), original)

    def test_invalid_root_returns_error(self):
        result = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--root",
                str(self.root / "does-not-exist"),
            ],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("racine introuvable", result.stderr)


if __name__ == "__main__":
    unittest.main()
