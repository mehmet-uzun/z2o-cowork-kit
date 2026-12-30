"""Build, listing-budget, packaging hygiene, notices sync, and zero-legacy tests."""
from __future__ import annotations

import json
import re
import tempfile
import unittest
import zipfile
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build as zbuild  # noqa: E402
import leak_guard  # noqa: E402


class TestBuildAndHygiene(unittest.TestCase):
    def test_build_validation_and_strict_budget(self) -> None:
        errors, warns, by_plugin, commands, agents = zbuild.validate(
            strict_budget=9000,
            check_notices=True,
            check_readme=True,
        )
        self.assertEqual(errors, [], f"Build errors: {errors}")
        self.assertEqual(warns, [], f"Build warnings: {warns}")
        self.assertEqual(len(by_plugin), 7)
        skills = [w for rows in by_plugin.values() for w, _ in rows if "/commands/" not in w]
        self.assertEqual(len(skills), 54)
        self.assertEqual(len(commands), 9)
        self.assertEqual(len(agents), 13)
        total_chars = sum(n for rows in by_plugin.values() for _, n in rows)
        self.assertLessEqual(total_chars, 9000)

    def test_packaging_excludes_backups_and_env(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out_dir = Path(td)
            built = zbuild.package(plugin_names=["z2o-core", "z2o-uyum"], out_dir=out_dir)
            self.assertEqual(len(built), 2)
            for fname, size in built:
                self.assertGreater(size, 1024)
                with zipfile.ZipFile(out_dir / fname) as zf:
                    names = zf.namelist()
                    self.assertIn(".claude-plugin/plugin.json", names)
                    for name in names:
                        self.assertNotIn(".yedek", name)
                        self.assertFalse(name.endswith((".bak", ".pyc", ".DS_Store")))
                        self.assertNotIn("__pycache__/", name)

    def test_zero_legacy_mu_prefixes_and_personal_paths(self) -> None:
        legacy_rx = re.compile(r"\bmu-(?:core|pazarlama|strateji|tasarim|satis|uyum|operasyon|cowork-kit)\b|/Users/(?!me/)[A-Za-z0-9._-]+/")
        hits = []
        for p in sorted(ROOT.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(ROOT)
            if any(part in {".git", "dist", "__pycache__", ".pytest_cache", ".z2o-cowork"} for part in rel.parts):
                continue
            if rel.as_posix() in {"tests/test_build_and_hygiene.py", "tools/build.py"}:
                continue
            if p.suffix.lower() not in {".md", ".py", ".json", ".yml", ".yaml", ".sh", ".csv", ".txt"}:
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            m = legacy_rx.search(txt)
            if m:
                hits.append(f"{rel}: {m.group(0)}")
        self.assertEqual(hits, [], f"Legacy/personal refs found: {hits[:10]}")

    def test_all_sources_in_third_party_notices(self) -> None:
        sources = json.loads((ROOT / "tools" / "sources.json").read_text(encoding="utf-8"))
        tp = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
        keys = [k for k in sources if not k.startswith("_")]
        self.assertGreaterEqual(len(keys), 30)
        for k in keys:
            self.assertIn(f"## {k}", tp)
            self.assertIn(sources[k]["commit"][:7], tp)

    def test_leak_guard_strict_portable_zero_findings(self) -> None:
        rc = leak_guard.tara("--all", strict_portable=True)
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
