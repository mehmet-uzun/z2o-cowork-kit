"""Validation tests for evals/tetiklenme.json trigger coverage across all z2o-* components."""
from __future__ import annotations

import json
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestTetiklenmeEval(unittest.TestCase):
    def test_all_targets_valid_and_all_skills_and_commands_covered(self) -> None:
        valid_targets = set()
        for pdir in sorted((ROOT / "plugins").iterdir()):
            if not pdir.is_dir():
                continue
            for sdir in (pdir / "skills").iterdir() if (pdir / "skills").exists() else []:
                if sdir.is_dir():
                    valid_targets.add(f"{pdir.name}:{sdir.name}")
            for cf in (pdir / "commands").glob("*.md") if (pdir / "commands").exists() else []:
                valid_targets.add(f"/{pdir.name}:{cf.stem}")

        data = json.loads((ROOT / "evals" / "tetiklenme.json").read_text(encoding="utf-8"))
        cases = data["vakalar"]
        self.assertGreaterEqual(len(cases), 190)

        counts: Counter[str] = Counter()
        for c in cases:
            tgt = c["beklenen_skill"]
            self.assertIn(tgt, valid_targets, f"Invalid target in tetiklenme.json: {tgt}")
            counts[tgt] += 1
            for alt in c.get("alternatif", []):
                self.assertIn(alt, valid_targets, f"Invalid alternatif in tetiklenme.json: {alt}")

        uncovered = sorted(t for t in valid_targets if counts[t] < 1)
        self.assertEqual(uncovered, [], f"Skills/commands missing trigger eval cases: {uncovered}")


if __name__ == "__main__":
    unittest.main()
