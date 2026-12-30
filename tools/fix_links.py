#!/usr/bin/env python3
"""Repair relative links after assembly (run by assemble.py; safe to rerun).

Upstream skills link to siblings (../other-skill/SKILL.md), to plugin-level shared
files (../../shared/x.md) and to their own assets from a different folder depth. In the
kit these files moved. For every relative Markdown link or backticked path in
plugins/**/*.md this script:

  * keeps it when the target exists;
  * points shared/<file>.md to a copy in the skill's references/shared/ (copied from
    knowledge-work-plugins/small-business/shared), except voice-profile.md, which
    becomes the user's voice skill `z2o-core:marka-sesi`;
  * replaces a sibling SKILL.md link with the kit skill or reference that holds it;
  * finds a moved file inside the same skill by its path tail and relinks it;
  * otherwise turns the link into plain text and reports it.

Usage: python3 tools/fix_links.py --upstream <dir-with-clones> [--quiet]
"""
import argparse
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PLUGINS = ROOT / "plugins"
sys.path.insert(0, str(HERE))
from assemble import MAPS, post_process  # noqa: E402
from spec import SPEC, REFS_ONLY  # noqa: E402

SHARED_SRC = ("knowledge-work-plugins", "small-business/shared")
MD_LINK = re.compile(r"\[([^\]]*)\]\(((?!https?:|mailto:|#|/)[^)\s]+)\)")
BT_PATH = re.compile(r"`((?:\.\./|\./)[A-Za-z0-9_./-]+\.(?:md|html|py|json|csv))`")
SIBLING = re.compile(r"(?:\.\./)+(?:[a-z0-9-]+/)*?(?:skills/)?([a-z0-9-]+)/SKILL\.md$")


def union_map():
    out = {}
    for source in ["knowledge-work-plugins", "agency-agents", "claude-skills", "marketingskills"]:
        out.update(MAPS.get(source, {}))
    for source, table in MAPS.items():
        for k, v in table.items():
            out.setdefault(k, v)
    return out


NAMES = union_map()


def skill_root(f: Path) -> Path:
    rel = f.relative_to(PLUGINS).parts
    return PLUGINS.joinpath(*rel[:3])


def find_by_tail(root: Path, target: str, exclude_under=None):
    parts = [p for p in Path(target).parts if p not in ("..", ".")]
    for n in range(len(parts), 0, -1):
        tail = Path(*parts[-n:])
        hits = [p for p in root.rglob(tail.name) if p.as_posix().endswith(tail.as_posix())]
        if hits:
            hits.sort(key=lambda p: len(p.parts))
            return hits[0]
        if n <= 1:
            break
    return None


def ensure_shared(root: Path, name: str, upstream: Path):
    dst = root / "references" / "shared" / name
    if not dst.exists():
        src = upstream / SHARED_SRC[0] / SHARED_SRC[1] / name
        if not src.exists():
            return None
        dst.parent.mkdir(parents=True, exist_ok=True)
        header = "<!-- copied from https://github.com/anthropics/knowledge-work-plugins small-business/shared (Apache-2.0) -->\n\n"
        dst.write_text(header + post_process(src.read_text(), SHARED_SRC[0]))
    return dst


def resolve(f: Path, target: str, upstream: Path):
    """Return (new_target or None, kind). kind: ok, shared, voice, sibling, moved, text."""
    clean = target.split("#")[0]
    if not clean:
        return target, "ok"
    root = skill_root(f)
    if (f.parent / clean).exists() or (root / clean).exists():
        return target, "ok"
    m = re.search(r"shared/([A-Za-z0-9_-]+\.md)$", clean)
    if m:
        if m.group(1) == "voice-profile.md":
            return "z2o-core:marka-sesi", "voice"
        dst = ensure_shared(root, m.group(1), upstream)
        if dst:
            return dst.relative_to(root).as_posix(), "shared"
    m = SIBLING.search(clean)
    if m:
        name = m.group(1)
        return NAMES.get(name, "not in the kit"), "sibling"
    if Path(clean).name == "SKILL.md":
        rel = f.relative_to(root).parts
        if len(rel) >= 3 and rel[0] == "references":
            cand = root / "references" / f"{rel[1]}.md"
            if cand.exists():
                return cand.relative_to(root).as_posix(), "moved"
        return None, "text"
    hit = find_by_tail(root, clean)
    if hit is not None and hit.resolve() != f.resolve():
        return hit.relative_to(root).as_posix(), "moved"
    return None, "text"


def hand_written_skip(f: Path) -> bool:
    """Files of hand-written skills are left alone, except references merged from upstream."""
    rel = f.relative_to(PLUGINS).parts
    key = f"{rel[0]}/{rel[2]}" if len(rel) > 2 else ""
    if key in SPEC:
        return False
    refs = [m[2] for m in REFS_ONLY.get(key, [])]
    if len(rel) > 4 and rel[3] == "references":
        name = rel[4][:-3] if rel[4].endswith(".md") else rel[4]
        if name in refs or name == "shared":
            return False
    return True


def fix_file(f: Path, upstream: Path, report: list):
    if hand_written_skip(f):
        return
    text = f.read_text(errors="replace")
    fenced = False
    out_lines = []
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            fenced = not fenced
            out_lines.append(line)
            continue
        if fenced or ("](" not in line and "`." not in line):
            out_lines.append(line)
            continue

        def md_repl(m):
            label, target = m.group(1), m.group(2)
            new, kind = resolve(f, target, upstream)
            if kind == "ok":
                return m.group(0)
            if kind in ("shared", "moved"):
                return f"[{label}]({new})"
            if kind in ("voice", "sibling"):
                shown = label.strip("`")
                return f"`{new}`" if new in shown or shown in new else f"{label} (`{new}`)"
            report.append(f"{f.relative_to(ROOT)}: {target}")
            return label

        def bt_repl(m):
            target = m.group(1)
            new, kind = resolve(f, target, upstream)
            if kind == "ok":
                return m.group(0)
            if kind in ("shared", "moved", "voice", "sibling"):
                return f"`{new}`"
            report.append(f"{f.relative_to(ROOT)}: `{target}`")
            return f"`{Path(target).name}`"

        parts = re.split(r"(`[^`]*`)", line)
        for i, part in enumerate(parts):
            if part.startswith("`") and part.endswith("`") and len(part) > 1:
                parts[i] = BT_PATH.sub(bt_repl, part) if BT_PATH.fullmatch(part) else part
            else:
                parts[i] = MD_LINK.sub(md_repl, part)
        out_lines.append("".join(parts))
    new = "\n".join(out_lines)
    if new != text:
        f.write_text(new)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--upstream", required=True, type=Path)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    report = []
    for _ in range(2):  # second pass fixes links inside newly copied shared files
        for f in sorted(PLUGINS.rglob("*.md")):
            fix_file(f, a.upstream, report)
    if not a.quiet:
        for r in sorted(set(report)):
            print("metne çevrildi:", r)
    print(f"fix_links: {len(set(report))} bağlantı düz metne çevrildi")


if __name__ == "__main__":
    main()
