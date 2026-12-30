#!/usr/bin/env python3
"""Validate and package z2o-cowork-kit plugins for Claude Cowork & Claude Desktop.

Usage:
    python3 tools/build.py
    python3 tools/build.py --strict-budget 9000 --check-notices --check-readme
    python3 tools/build.py --package [--plugins z2o-core,z2o-pazarlama] [--out-dir dist/tailored]
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = ROOT / "plugins"
DIST = ROOT / "dist"
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
BAD_PATHS = re.compile(r"/tmp/claude-|/root/|/mnt/user-data|/Users/(?!me/)[A-Za-z0-9._-]+/")
LINK = re.compile(r"\]\(((?!https?:|mailto:|#)[^)\s]+)\)")
EXCLUDE_DIRS = {"__pycache__", "evals", "tests", ".pytest_cache", ".git"}
EXCLUDE_GLOBS = ("*.yedek*", "*.bak", "*.pyc", "*.pyo", ".DS_Store", ".env", ".env.*")


def frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    fm, body = text[3:end], text[end + 4 :]
    out: dict[str, str] = {}
    for line in fm.splitlines():
        m = re.match(r"^([a-zA-Z_-]+):\s*(.*)$", line)
        if m:
            v = m.group(2).strip()
            if v.startswith('"') and v.endswith('"'):
                try:
                    v = json.loads(v)
                except json.JSONDecodeError:
                    v = v[1:-1]
            out[m.group(1)] = v
    return out, body


def is_excluded(rel: Path) -> bool:
    for part in rel.parts:
        if part in EXCLUDE_DIRS:
            return True
        if any(fnmatch.fnmatch(part, pat) for pat in EXCLUDE_GLOBS):
            return True
    return False


def validate(
    strict_budget: int | None = None,
    check_notices: bool = False,
    check_readme: bool = False,
) -> tuple[list[str], list[str], dict[str, list[tuple[str, int]]], list[tuple[str, int]], list[tuple[str, int]]]:
    errors: list[str] = []
    warns: list[str] = []
    by_plugin: dict[str, list[tuple[str, int]]] = {}
    commands: list[tuple[str, int]] = []
    agents: list[tuple[str, int]] = []

    for pdir in sorted(p for p in PLUGINS.iterdir() if p.is_dir()):
        by_plugin[pdir.name] = []
        pj = pdir / ".claude-plugin" / "plugin.json"
        try:
            meta = json.loads(pj.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"{pdir.name}: plugin.json okunamadi ({e})")
            continue
        if meta.get("name") != pdir.name or not KEBAB.match(pdir.name):
            errors.append(f"{pdir.name}: plugin.json name '{meta.get('name')}' klasor adiyla ayni degil")
        if not SEMVER.match(str(meta.get("version", ""))):
            errors.append(f"{pdir.name}: surum semver degil")

        skill_names: set[str] = set()
        for sdir in sorted((pdir / "skills").iterdir()) if (pdir / "skills").exists() else []:
            if not sdir.is_dir():
                continue
            skill_names.add(sdir.name)
            sk = sdir / "SKILL.md"
            where = f"{pdir.name}/{sdir.name}"
            if not sk.exists():
                errors.append(f"{where}: SKILL.md yok")
                continue
            text = sk.read_text(encoding="utf-8")
            fm, body = frontmatter(text)
            if fm.get("name") != sdir.name:
                errors.append(f"{where}: frontmatter name '{fm.get('name')}' klasor adiyla ayni degil")
            desc = fm.get("description", "")
            if not desc:
                errors.append(f"{where}: description yok")
            elif len(desc) > 1024:
                errors.append(f"{where}: description {len(desc)} karakter (1024 siniri)")
            elif len(desc) > 250:
                warns.append(f"{where}: description {len(desc)} karakter (hedef 250)")
            by_plugin[pdir.name].append((where, len(desc)))
            if "\u2014" in text:
                errors.append(f"{where}: SKILL.md icinde uzun tire var")
            lines = body.count("\n")
            if lines > 500:
                warns.append(f"{where}: govde {lines} satir (hedef 500 alti)")
            body_nocode = re.sub(r"```.*?```", "", body, flags=re.S)
            for m in LINK.finditer(body_nocode):
                target = m.group(1).split("#")[0]
                if target and not (sdir / target).exists():
                    errors.append(f"{where}: kirik baglanti {target}")

        for cf in sorted((pdir / "commands").glob("*.md")) if (pdir / "commands").exists() else []:
            where = f"{pdir.name}/commands/{cf.stem}"
            text = cf.read_text(encoding="utf-8")
            fm, _ = frontmatter(text)
            if not KEBAB.match(cf.stem):
                errors.append(f"{where}: dosya adi kebab-case degil")
            if cf.stem in skill_names:
                errors.append(f"{where}: komut adi ayni plugindeki skill adiyla cakisiyor")
            desc = fm.get("description", "")
            if not desc:
                errors.append(f"{where}: description yok")
            elif len(desc) > 1024:
                errors.append(f"{where}: description {len(desc)} karakter (1024 siniri)")
            elif len(desc) > 250:
                warns.append(f"{where}: description {len(desc)} karakter (hedef 250)")
            if "\u2014" in text:
                errors.append(f"{where}: uzun tire var")
            commands.append((where, len(desc)))
            by_plugin[pdir.name].append((where, len(desc)))

        for af in sorted((pdir / "agents").glob("*.md")) if (pdir / "agents").exists() else []:
            where = f"{pdir.name}/agents/{af.stem}"
            text = af.read_text(encoding="utf-8")
            fm, _ = frontmatter(text)
            if fm.get("name") != af.stem or not KEBAB.match(af.stem):
                errors.append(f"{where}: frontmatter name '{fm.get('name')}' dosya adiyla ayni degil")
            desc = fm.get("description", "")
            if not desc:
                errors.append(f"{where}: description yok")
            elif len(desc) > 1024:
                errors.append(f"{where}: description {len(desc)} karakter (1024 siniri)")
            if "model" in fm and fm["model"] not in ("sonnet", "opus", "haiku", "inherit"):
                errors.append(f"{where}: model '{fm['model']}' taninmiyor")
            if "tools" in fm and not [t for t in fm["tools"].split(",") if t.strip()]:
                errors.append(f"{where}: tools satiri bos")
            if "\u2014" in text:
                errors.append(f"{where}: uzun tire var")
            agents.append((where, len(desc)))

        for f in pdir.rglob("*"):
            if f.is_dir():
                continue
            rel = f.relative_to(pdir)
            if is_excluded(rel):
                errors.append(f"{f.relative_to(ROOT)}: pakete girmemesi gereken yedek/cop dosya var")
                continue
            if f.suffix in (".md", ".py", ".json") and BAD_PATHS.search(f.read_text(encoding="utf-8", errors="ignore")):
                errors.append(f"{f.relative_to(ROOT)}: yasak/kisisel calisma alani yolu iceriyor")
            if f.suffix == ".py":
                try:
                    compile(f.read_text(encoding="utf-8"), str(f), "exec")
                except SyntaxError as e:
                    errors.append(f"{f.relative_to(ROOT)}: derlenmiyor ({e.msg}, satir {e.lineno})")

    mk_path = ROOT / ".claude-plugin" / "marketplace.json"
    mk = json.loads(mk_path.read_text(encoding="utf-8"))
    for entry in mk.get("plugins", []):
        pj = PLUGINS / entry["name"] / ".claude-plugin" / "plugin.json"
        if not pj.exists():
            errors.append(f"marketplace.json: {entry['name']} klasoru yok")
        elif json.loads(pj.read_text(encoding="utf-8"))["version"] != entry.get("version"):
            errors.append(f"marketplace.json: {entry['name']} surumu plugin.json ile ayni degil")

    total_listing = sum(n for rows in by_plugin.values() for _, n in rows)
    if strict_budget is not None and total_listing > strict_budget:
        errors.append(f"Listeleme toplami {total_listing} karakter (sinir {strict_budget})")

    if check_notices:
        sources = json.loads((ROOT / "tools" / "sources.json").read_text(encoding="utf-8"))
        tp_path = ROOT / "THIRD_PARTY_NOTICES.md"
        if not tp_path.exists():
            errors.append("THIRD_PARTY_NOTICES.md yok")
        else:
            tp = tp_path.read_text(encoding="utf-8")
            for key, meta in sources.items():
                if key.startswith("_"):
                    continue
                sha7 = str(meta.get("commit", ""))[:7]
                if f"## {key}" not in tp:
                    errors.append(f"THIRD_PARTY_NOTICES.md: '{key}' basligi eksik")
                elif sha7 and sha7 not in tp:
                    errors.append(f"THIRD_PARTY_NOTICES.md: '{key}' SHA ({sha7}) guncel degil")

    if check_readme:
        readme_path = ROOT / "README.md"
        if not readme_path.exists():
            errors.append("README.md yok")
        else:
            rm = readme_path.read_text(encoding="utf-8")
            n_plugins = len(by_plugin)
            n_skills = sum(1 for rows in by_plugin.values() for w, _ in rows if "/commands/" not in w)
            n_cmds = len(commands)
            n_agents = len(agents)
            expected_sig = f"{n_plugins} plugin, {n_skills} skill, {n_cmds} komut, {n_agents} ajan"
            if expected_sig not in rm:
                errors.append(f"README.md bilesen ozeti eslesmiyor (beklenen: '{expected_sig}')")

    return errors, warns, by_plugin, commands, agents


def plugin_listing_chars(plugin_names: list[str] | None = None) -> dict[str, int]:
    _, _, by_plugin, _, _ = validate()
    selected = plugin_names or sorted(by_plugin.keys())
    return {p: sum(n for _, n in by_plugin.get(p, [])) for p in selected if p in by_plugin}


def package(plugin_names: list[str] | None = None, out_dir: Path | None = None) -> list[tuple[str, int]]:
    target_dir = out_dir or DIST
    target_dir.mkdir(parents=True, exist_ok=True)
    selected = set(plugin_names) if plugin_names else None
    built: list[tuple[str, int]] = []
    for pdir in sorted(p for p in PLUGINS.iterdir() if p.is_dir()):
        if selected is not None and pdir.name not in selected:
            continue
        meta = json.loads((pdir / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        out = target_dir / f"{pdir.name}-{meta['version']}.plugin"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(pdir.rglob("*")):
                if f.is_dir():
                    continue
                rel = f.relative_to(pdir)
                if is_excluded(rel):
                    continue
                z.write(f, rel.as_posix())
        built.append((out.name, out.stat().st_size))
    return built


def main() -> None:
    ap = argparse.ArgumentParser(description="Validate and package z2o-cowork-kit plugins")
    ap.add_argument("--package", action="store_true", help="write .plugin zip bundles")
    ap.add_argument("--plugins", default="", help="comma-separated plugin names to package")
    ap.add_argument("--out-dir", type=Path, default=None, help="output directory for .plugin bundles")
    ap.add_argument("--strict-budget", type=int, default=None, help="fail if total listing chars exceed this limit")
    ap.add_argument("--check-notices", action="store_true", help="verify THIRD_PARTY_NOTICES.md matches tools/sources.json")
    ap.add_argument("--check-readme", action="store_true", help="verify README.md component counts")
    args = ap.parse_args()

    errors, warns, by_plugin, commands, agents = validate(
        strict_budget=args.strict_budget,
        check_notices=args.check_notices,
        check_readme=args.check_readme,
    )
    skills = [(w, n) for rows in by_plugin.values() for w, n in rows if "/commands/" not in w]
    total_s = sum(n for _, n in skills)
    total_c = sum(n for _, n in commands)
    print(f"Plugin sayisi: {len(by_plugin)} | Skill sayisi: {len(skills)} | aciklama toplami: {total_s} karakter | ortalama {total_s // max(1, len(skills))}")
    print(f"Komut sayisi: {len(commands)} | aciklama toplami: {total_c} karakter | ajan sayisi: {len(agents)}")
    print(f"Listeleme toplami (skill + komut aciklamalari): {total_s + total_c} karakter")
    for w in warns:
        print("UYARI", w)
    for e in errors:
        print("HATA ", e)
    if errors:
        sys.exit(1)
    if args.package:
        sel = [p.strip() for p in args.plugins.split(",") if p.strip()] or None
        for name, size in package(plugin_names=sel, out_dir=args.out_dir):
            print(f"paket {name} {size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
