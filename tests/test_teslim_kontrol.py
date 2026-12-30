"""Tests for portable teslim_kontrol.py pre-delivery QA script."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "plugins" / "z2o-core" / "skills" / "teslim-kontrolu" / "scripts" / "teslim_kontrol.py"


class TestTeslimKontrol(unittest.TestCase):
    def test_detects_placeholders_em_dash_canonical_and_banned_terms(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td)
            zdir = ws / ".z2o-cowork"
            zdir.mkdir()
            (zdir / "canonical-names.json").write_text(
                json.dumps({"rules": [{"pattern": r"\bAcmecloud\b", "canonical": "AcmeCloud", "note": "yazim"}]}),
                encoding="utf-8",
            )
            (zdir / "yasak-terimler.txt").write_text("SECRET_CODENAME\n", encoding="utf-8")

            bad = ws / "draft.md"
            bad.write_text(
                "Acmecloud proposal \u2014 TBD budget.\nInternal ref: SECRET_CODENAME\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(SCRIPT), str(bad), "--musteri", "--json"],
                cwd=str(ws),
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 1)
            data = json.loads(proc.stdout)
            codes = {row["kod"] for row in data[str(bad)]}
            self.assertTrue({"UZUN_TIRE", "YER_TUTUCU", "AD", "YASAK"}.issubset(codes), codes)

            good = ws / "clean.md"
            good.write_text("# AcmeCloud Summary\n\nAll numbers verified against Q4 ledger.\n", encoding="utf-8")
            proc2 = subprocess.run(
                [sys.executable, str(SCRIPT), str(good), "--musteri", "--json"],
                cwd=str(ws),
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc2.returncode, 0, proc2.stdout)


if __name__ == "__main__":
    unittest.main()
