"""End-to-end tests for tools/z2o_cowork_setup.py (living Cowork OS CLI)."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLI = ROOT / "tools" / "z2o_cowork_setup.py"


def run_cli(*args: str, cwd: Path) -> dict:
    proc = subprocess.run(
        [sys.executable, str(CLI), "--cwd", str(cwd), *args],
        capture_output=True,
        text=True,
        check=True,
        timeout=60,
    )
    return json.loads(proc.stdout)


class TestZ2OCoworkSetup(unittest.TestCase):
    def test_full_living_cowork_lifecycle(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            ws = base / "project"
            ws.mkdir()
            # Pre-existing user CLAUDE.md prose must remain 100% intact
            orig_claude = "# Existing Team Rules\n\nKeep invoices in EUR.\n"
            (ws / "CLAUDE.md").write_text(orig_claude, encoding="utf-8")

            # Fake read-only Obsidian vault to confirm zero writes to vault
            obs = base / "obsidian-vault"
            (obs / "memory-graph" / "entities").mkdir(parents=True)
            (obs / "memory-graph" / "entities" / "acme.md").write_text("# Acme\nStatus: active\n", encoding="utf-8")
            (obs / "notes.md").write_text("# Daily Note\n", encoding="utf-8")
            obs_before = sorted(str(p.relative_to(obs)) for p in obs.rglob("*"))

            out_pkg = base / "tailored-dist"
            tailored = run_cli(
                "tailor",
                "--work",
                "Mobile wellness subscription app with Instagram Reels growth",
                "--stage",
                "growth",
                "--channels",
                "app-store,instagram,tiktok",
                "--obsidian-vault",
                str(obs),
                "--with-instructions",
                "--package",
                "--out-dir",
                str(out_pkg),
                cwd=ws,
            )
            self.assertEqual(tailored["status"], "TAILORED")
            self.assertIn("z2o-core", tailored["plugins"])
            self.assertIn("z2o-pazarlama", tailored["plugins"])
            self.assertLess(tailored["listing_chars"], 9000)
            self.assertEqual(tailored["obsidian"]["status"], "CONNECTED_READ_ONLY")
            self.assertEqual(tailored["obsidian"]["detected_entities"], ["acme"])
            self.assertGreaterEqual(len(tailored["packaged"]), 3)
            self.assertTrue((ws / ".z2o-cowork" / "PLAYBOOK.md").exists())
            self.assertTrue((ws / ".z2o-cowork" / "memory" / "PROJECT_MEMORY.md").exists())
            self.assertTrue((ws / ".z2o-cowork" / "brand-voices" / "core.md").exists())
            self.assertTrue((ws / ".z2o-cowork" / "COWORK_INSTRUCTIONS.md").exists())

            # Obsidian vault untouched (strict one-way read-only)
            obs_after = sorted(str(p.relative_to(obs)) for p in obs.rglob("*"))
            self.assertEqual(obs_before, obs_after)

            # Evolve dynamically by adding hardware/B2B enterprise scope + rule
            evolved = run_cli(
                "evolve",
                "--add-work",
                "B2B enterprise hardware kiosk BOM and RFP proposals",
                "--add-channel",
                "linkedin",
                "--add-rule",
                "Always keep outbound drafts unapproved until founder review",
                "--stage",
                "scale",
                cwd=ws,
            )
            self.assertEqual(evolved["status"], "EVOLVED")
            self.assertIn("z2o-satis", evolved["plugins"])
            self.assertIn("z2o-operasyon", evolved["plugins"])
            self.assertIn("Always keep outbound drafts unapproved", (ws / "CLAUDE.md").read_text(encoding="utf-8"))

            # Memory note & status
            note_res = run_cli("memory", "note", "--section", "decisions", "--text", "Chose EU Omnibus 30-day rule", cwd=ws)
            self.assertEqual(note_res["status"], "APPENDED")
            self.assertIn("Chose EU Omnibus 30-day rule", (ws / ".z2o-cowork" / "memory" / "DECISIONS.md").read_text(encoding="utf-8"))

            # Must-haves check
            mh = run_cli("must-haves", cwd=ws)
            self.assertEqual(mh["counts"]["missing_critical"], 0)

            # Transitions & journeys
            tr = run_cli("transition", "--from", "z2o-pazarlama:sosyal-medya", cwd=ws)
            self.assertGreaterEqual(len(tr["next"]), 2)
            jr = run_cli("journey", "--id", "content-growth-flywheel", cwd=ws)
            self.assertGreaterEqual(len(jr["steps"]), 5)

            # Live Claude models preset, override, reset
            m_preset = run_cli("models", "preset", "claude-max-quality", cwd=ws)
            self.assertEqual(m_preset["active_preset"], "claude-max-quality")
            self.assertEqual(m_preset["roles"]["executor"]["tier"], "opus")
            m_set = run_cli("models", "set", "claude-sonnet-4-6-custom", "--role", "executor", "--tier", "sonnet", cwd=ws)
            self.assertEqual(m_set["config"]["model"], "claude-sonnet-4-6-custom")
            m_reset = run_cli("models", "reset", cwd=ws)
            self.assertEqual(m_reset["registry"]["active_preset"], "claude-balanced")

            # Non-destructive instructions removal restores original CLAUDE.md prose
            rem = run_cli("instructions", "--remove", cwd=ws)
            self.assertEqual(rem["status"], "REMOVED")
            self.assertEqual((ws / "CLAUDE.md").read_text(encoding="utf-8"), orig_claude)
            self.assertFalse((ws / ".z2o-cowork" / "COWORK_INSTRUCTIONS.md").exists())


if __name__ == "__main__":
    unittest.main()
