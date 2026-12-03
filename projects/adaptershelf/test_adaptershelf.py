import tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import adaptershelf

class AdapterShelfTests(unittest.TestCase):
    def test_card_records_task_and_canary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            adaptershelf.register(root, "summary", "short summaries", "keeps the date")
            text = (root / "summary" / "card.md").read_text(encoding="utf-8")
            self.assertIn("task: short summaries", text)
            self.assertEqual(adaptershelf.test_command(root, "summary"), ["check-canary", "summary"])

    def test_duplicate_name_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            adaptershelf.register(root, "summary", "task", "canary")
            with self.assertRaises(FileExistsError):
                adaptershelf.register(root, "summary", "other", "canary")

    def test_slash_in_name_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                adaptershelf.register(Path(tmp), "a/b", "task", "canary")

    def test_missing_adapter_has_no_command(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                adaptershelf.test_command(Path(tmp), "missing")

if __name__ == "__main__":
    unittest.main()
