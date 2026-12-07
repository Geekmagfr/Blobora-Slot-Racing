from pathlib import Path
import tempfile
import unittest
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from catalog.audit_catalog import audit_catalog


class CatalogAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.catalog = self.root / "shared/track-catalog"
        self.catalog.mkdir(parents=True)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, name, content):
        path = self.catalog / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_valid_unknown_and_approximate_are_accepted(self):
        self.write("sources.yaml", "sources:\n  - source_id: src.one\n")
        self.write("catalog.yaml", 'schema_version: "1.0"\nsource_ids: [src.one]\npiece_families:\n  curve:\n    - piece_id: curve.r1\n      radius_mm: 400\n      angle_deg: 30\n      geometry_status: approximate\n    - piece_id: curve.unknown\n      geometry_status: unknown\n')
        report = audit_catalog(self.root)
        self.assertEqual(report["summary"]["errors"], 0)

    def test_missing_source_and_duplicate_piece(self):
        self.write("catalog.yaml", "source_ids: [missing]\npiece_families:\n  curves:\n    - piece_id: same\n    - piece_id: same\n")
        report = audit_catalog(self.root)
        codes = {item["code"] for item in report["issues"]}
        self.assertIn("missing-source", codes)
        self.assertIn("duplicate-identifier", codes)

    def test_invalid_dimension(self):
        self.write("catalog.yaml", "piece_families:\n  straight:\n    - piece_id: bad\n      length_mm: -12\n")
        report = audit_catalog(self.root)
        self.assertIn("invalid-dimension", {item["code"] for item in report["issues"]})

    def test_malformed_yaml_is_reported(self):
        self.write("broken.yaml", "items: [unterminated\n")
        report = audit_catalog(self.root)
        self.assertEqual(report["summary"]["yaml_errors"], 1)
        self.assertEqual(report["summary"]["errors"], 1)

    def test_rejects_catalog_outside_root(self):
        with self.assertRaises(ValueError):
            audit_catalog(self.root, self.root.parent)


if __name__ == "__main__":
    unittest.main()
