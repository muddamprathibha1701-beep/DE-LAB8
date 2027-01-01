import sys
import unittest
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Activity 2" / "Production_Pipeline" / "src"))
from pipeline import transform, validate, load_config

class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = load_config(ROOT, "test")

    def test_duplicate_ids_removed_and_ranges_valid(self):
        raw = pd.read_csv(ROOT / self.cfg["input_path"])
        clean, rejected = transform(raw, self.cfg)
        validate(clean, self.cfg)
        self.assertFalse(clean["record_id"].duplicated().any())
        self.assertTrue(clean["age"].between(16, 100).all())
        self.assertTrue(clean["score"].between(0, 100).all())

    def test_missing_column_fails(self):
        with self.assertRaises(ValueError):
            transform(pd.DataFrame({"record_id": [1]}), self.cfg)

    def test_required_text_is_rejected(self):
        raw = pd.read_csv(ROOT / self.cfg["input_path"])
        raw.loc[0, "name"] = None
        clean, rejected = transform(raw, self.cfg)
        self.assertGreaterEqual(len(rejected), 1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
