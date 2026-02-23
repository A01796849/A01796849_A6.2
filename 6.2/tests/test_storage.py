"""
Unit tests for storage (invalid data handling).
Req 3: unittest. Req 5: invalid data -> console error, execution continues.
"""
import os
import tempfile
import unittest

from src.storage import load_json, save_json


class TestStorage(unittest.TestCase):
    """Tests for load_json and save_json."""

    def setUp(self):
        """Use a temporary directory."""
        self.tmp = tempfile.mkdtemp()

    def test_load_json_missing_file(self):
        """Missing file returns default."""
        path = os.path.join(self.tmp, "nonexistent.json")
        self.assertEqual(load_json(path, default=[]), [])
        self.assertEqual(load_json(path, default={}), {})

    def test_load_json_invalid_json(self):
        """Invalid JSON returns default and does not raise (Req 5)."""
        path = os.path.join(self.tmp, "bad.json")
        with open(path, "w", encoding="utf-8") as f:
            f.write("not valid json {")
        result = load_json(path, default=[])
        self.assertEqual(result, [])

    def test_load_json_not_list(self):
        """Non-list JSON returns default."""
        path = os.path.join(self.tmp, "obj.json")
        with open(path, "w", encoding="utf-8") as f:
            f.write('{"a": 1}')
        result = load_json(path, default=[])
        self.assertEqual(result, [])

    def test_load_json_valid(self):
        """Valid list JSON is loaded."""
        path = os.path.join(self.tmp, "valid.json")
        with open(path, "w", encoding="utf-8") as f:
            f.write('[1, 2, 3]')
        result = load_json(path, default=[])
        self.assertEqual(result, [1, 2, 3])

    def test_save_json_success(self):
        """Save writes valid JSON."""
        path = os.path.join(self.tmp, "out.json")
        self.assertTrue(save_json(path, [1, 2, 3]))
        with open(path, "r", encoding="utf-8") as f:
            self.assertEqual(f.read(), "[\n  1,\n  2,\n  3\n]")

    def test_save_json_creates_dir(self):
        """Save creates parent directory."""
        path = os.path.join(self.tmp, "sub", "dir", "out.json")
        self.assertTrue(save_json(path, []))
        self.assertTrue(os.path.exists(path))


if __name__ == "__main__":
    unittest.main()
