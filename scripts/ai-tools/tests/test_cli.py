from __future__ import annotations
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "cli.py"

class CliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()
        (self.root / "docs" / "guide.md").write_text(
            "# Guide\n\n## Installation\n\n[Accueil](../README.md)\n", encoding="utf-8"
        )
        (self.root / "README.md").write_text(
            "# Accueil\n\n[Guide](docs/guide.md#installation)\n", encoding="utf-8"
        )

    def tearDown(self):
        self.temp.cleanup()

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(self.root), *args],
            capture_output=True, text=True, check=False,
        )

    def test_valid_links_and_anchor(self):
        result = self.run_cli("validate-docs", "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["summary"]["error_count"], 0)
        self.assertEqual(report["summary"]["links_checked"], 2)

    def test_missing_file_and_anchor(self):
        (self.root / "README.md").write_text(
            "[Absent](missing.md)\n[Ancre](docs/guide.md#absente)\n", encoding="utf-8"
        )
        result = self.run_cli("validate-docs", "--format", "json")
        self.assertEqual(result.returncode, 1)
        report = json.loads(result.stdout)
        self.assertEqual(report["summary"]["error_count"], 2)
        self.assertEqual(
            {issue["code"] for issue in report["issues"]},
            {"missing-target", "missing-anchor"},
        )

    def test_ignores_fenced_code(self):
        tick = chr(96)
        (self.root / "README.md").write_text(
            f"{tick*3}md\n[Fake](missing.md)\n{tick*3}\n[Real](docs/guide.md)\n",
            encoding="utf-8",
        )
        result = self.run_cli("validate-docs", "--format", "json")
        report = json.loads(result.stdout)
        self.assertEqual(report["summary"]["links_checked"], 1)
        self.assertEqual(report["summary"]["error_count"], 0)

    def test_rejects_link_outside_repository(self):
        (self.root / "README.md").write_text(
            "[Outside](../../outside.md)\n", encoding="utf-8"
        )
        result = self.run_cli("validate-docs", "--format", "json")
        report = json.loads(result.stdout)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(report["issues"][0]["code"], "outside-repository")

    def test_report_path_is_confined_to_local(self):
        result = self.run_cli("--output", "README.md", "validate-docs")
        self.assertEqual(result.returncode, 2)
        self.assertTrue((self.root / "README.md").is_file())

    def test_markdown_report_is_written_locally(self):
        result = self.run_cli("--output", ".local/reports/docs.md", "validate-docs")
        self.assertEqual(result.returncode, 0, result.stderr)
        content = (self.root / ".local/reports/docs.md").read_text(encoding="utf-8")
        self.assertIn("# Rapport validate-docs", content)
        self.assertIn("Aucune anomalie", content)

if __name__ == "__main__":
    unittest.main()
