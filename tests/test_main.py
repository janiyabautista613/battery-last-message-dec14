import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class EntryTest(unittest.TestCase):
    def test_writes_one_short_line(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
            subprocess.run(
                [sys.executable, "-P", "-s", str(ROOT / "main.py")],
                check=True,
                env=env,
            )
            text = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            lines = [line for line in text.splitlines() if line.strip()]
            self.assertEqual(len(lines), 1)
            self.assertGreaterEqual(len(lines[0]), 1)
            self.assertLessEqual(len(lines[0]), 280)
            self.assertIn("1%", lines[0])


if __name__ == "__main__":
    unittest.main()
