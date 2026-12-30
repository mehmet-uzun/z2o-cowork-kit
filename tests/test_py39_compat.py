"""Verify all Python scripts across tools/, plugins/, and tests/ parse cleanly on Python 3.9+."""
from __future__ import annotations

import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestPy39Compat(unittest.TestCase):
    def test_all_python_files_compile(self) -> None:
        checked = 0
        for folder in ("tools", "plugins", "tests"):
            base = ROOT / folder
            if not base.exists():
                continue
            for p in sorted(base.rglob("*.py")):
                if "__pycache__" in p.parts:
                    continue
                src = p.read_text(encoding="utf-8")
                ast.parse(src, filename=str(p))
                compile(src, str(p), "exec")
                checked += 1
        self.assertGreaterEqual(checked, 15)


if __name__ == "__main__":
    unittest.main()
