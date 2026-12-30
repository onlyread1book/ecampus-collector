import tempfile
import unittest
from pathlib import Path

import collect


class AbsorbFilesTest(unittest.TestCase):
    def test_keeps_same_size_different_content(self):
        with tempfile.TemporaryDirectory() as td:
            src, dst = Path(td) / "src", Path(td) / "dst"
            for root, text in ((src, "old"), (dst, "new")):
                (root / "files").mkdir(parents=True)
                (root / "files" / "a.txt").write_text(text, encoding="utf-8")
            collect._absorb_files(src, dst, [])
            self.assertEqual(sorted(p.read_text(encoding="utf-8") for p in (dst / "files").iterdir()),
                             ["new", "old"])


if __name__ == "__main__":
    unittest.main()
