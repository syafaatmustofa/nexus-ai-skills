"""Unit tests for the repository validator."""
import json
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_skills import validate


class ValidatorTests(unittest.TestCase):
    def test_current_repository_is_valid(self):
        self.assertEqual(validate(), [])

    def test_manifest_folder_mismatch_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "skills").mkdir()
            (root / "tests").mkdir()
            (root / "manifest.json").write_text(json.dumps({"version": "1.0.0", "skills": ["missing"]}))
            self.assertTrue(any("manifest skills/folders mismatch" in e for e in validate(root)))


if __name__ == "__main__":
    unittest.main()
