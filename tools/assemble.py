#!/usr/bin/env python3
"""Assemble upstream-derived skills for z2o-cowork-kit.

Usage:
    python3 tools/assemble.py --upstream <dir-with-clones> [--only z2o-pazarlama/aso]

<dir-with-clones> holds one checkout per source in sources.json, each at the pinned
commit, in a folder named after the source key (marketingskills/, claude-skills/,
knowledge-work-plugins/, ...). The script rewrites only the skills listed in spec.py
(SPEC) and adds references to the hand-written skills listed in REFS_ONLY; a
hand-written SKILL.md is never touched. Upstream evals are copied to
evals/upstream/<plugin>/<skill>/.

What it changes in upstream text
  * frontmatter: kit name, short description, source and license metadata
  * the upstream "product marketing context" or "company-context.md" instruction
    becomes a pointer to the user's context (project-routing + memory-graph)
  * "Related Skills" sections become kit cross-references; upstream skill names
    become kit skill or reference names
  * connector-placeholder notes (CONNECTORS.md) and command argument lines are removed
  * merged skills: references/, assets/, data/ and templates/ move under
    references/<ref>/, scripts under scripts/<ref>/, and the paths in the text follow
  * `python scripts/x.py` becomes `python3 <skill-dir>/scripts/...`
  * em dashes are removed (the user's writing rule), outside code blocks
"""
import argparse
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from spec import SPEC, DROP, REFS_ONLY, NAME_OVERRIDES  # noqa: E402

SOURCES = json.loads((HERE / "sources.json").read_text())
KW = "knowledge-work-plugins"

CONTEXT_BLOCK = (
    "**Context first (the user's portfolio):** identify the product or company, read "
    "`.z2o-cowork/project-routing.md`, then the matching "
    "`.z2o-cowork/memory/entities/<entity>.md` and, if it exists, "
    "`.z2o-cowork/knowledge/urun-pazarlama/<entity>.md` (positioning, ICP, voice; the entity file wins "
    "on conflicts). For customer-facing text apply the "
    "voice with `z2o-core:marka-sesi`. Use what these files already say and ask only for what "
    "is missing. In Cowork the folder lives on the user's computer (`.z2o-cowork`); "
    "if it is not connected, say so once and work from what the user provides."
)

CONTEXT_PATTERNS = [
    re.compile(
        r"(\*\*Check for product marketing context first:\*\*\s*\n)?If `\.agents/product-marketing\.md` exists[^\n]*\n?",
        re.M,
    ),
    re.compile(r"^[^\n]*read `company-context\.md` before responding[^\n]*$", re.M),
    re.compile(r"^[^\n]*`company-context\.md`[^\n]*$", re.M),
]

KW_NOTE = (
    "Connector placeholders written as `~~category` map to the user's tools: ~~chat is Slack; ~~email is Gmail "
    "(Outlook through Microsoft 365); ~~calendar is Google Calendar; ~~cloud storage and ~~knowledge base are "
    "Google Drive, SharePoint or .z2o-cowork on the Mac; ~~project tracker is Asana. Other categories (CRM, "
    "support platform, product analytics, data warehouse, design tool, meeting transcription, HRIS) are not "
    "connected: work from what the user provides and say so once."
)

TOOLS_LINK = re.compile(r"\[([^\]]+)\]\((?:\.\./)+tools/[^)]*\)")
REGISTRY_LINE = re.compile(r"^[^\n]*\(\.\./\.\./tools/REGISTRY\.md\)[^\n]*$", re.M)
PY_SCRIPT = re.compile(r"\b(?:python3?|node|bash) (scripts/)")
CONNECTORS_LINE = re.compile(r"^[^\n]*CONNECTORS\.md[^\n]*\n?", re.M)
ARG_LINE = re.compile(r"^[^\n]*@\$\d[^\n]*\n?", re.M)
SKIP_DIRS = {"evals", "tests", "test", "__pycache__", "node_modules", ".github"}
IGNORE = shutil.ignore_patterns(".*", "__pycache__", "node_modules", "*.pyc", "tests", "test")


# ---------------------------------------------------------------------------------- text helpers
def split_frontmatter(text: str):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[3:end].strip("\n"), text[end + 4 :].lstrip("\n")
    return "", text


def fix_dashes(text: str) -> str:
    """Remove em dashes outside fenced code blocks (the user's writing rule)."""
    out, fenced = [], False
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            fenced = not fenced
            out.append(line)
            continue
        if "—" not in line:
            out.append(line)
            continue
        line = re.sub(r"\|\s*—\s*(?=\|)", "| - ", line)
        line = re.sub(r"\s*—\s*([^—]{1,90}?)\s*—\s*", r", \1, ", line)
        first = True

        def repl(m):
            nonlocal first
            before = line[: m.start()]
            use_colon = first and ": " not in before[-80:]
            first = False
            return ": " if use_colon else ", "

        line = re.sub(r"\s*—\s*", repl, line)
        line = line.replace(" :", ":").replace(",,", ",").replace(": ,", ":")
        out.append(line)
    return "\n".join(out)


def replace_context(body: str, keep_context: bool) -> str:
    replaced = False
    for pat in CONTEXT_PATTERNS:
        if pat.search(body):
            body = pat.sub(CONTEXT_BLOCK + "\n" if not replaced else "", body, count=1)
            body = pat.sub("", body)
            replaced = True
    if not replaced and not keep_context:
        m = re.search(r"^# [^\n]+\n", body, re.M)
        if m:
            body = body[: m.end()] + "\n" + CONTEXT_BLOCK + "\n" + body[m.end() :]
        else:
            body = CONTEXT_BLOCK + "\n\n" + body
    return body


def fix_links(body: str) -> str:
    body = REGISTRY_LINE.sub(
        "In Cowork, use the connectors enabled in the session (Windsor.ai for ad data, OpenRush or "
        "Semrush for SEO, Similarweb for traffic, Postiz for social). If a platform is not connected, "
        "work from exports the user provides.",
        body,
    )
    body = TOOLS_LINK.sub(r"\1", body)
    body = PY_SCRIPT.sub(lambda m: m.group(0).split(" ")[0].replace("python", "python3").replace("python33", "python3") + " <skill-dir>/" + m.group(1), body)
    return body


def drop_related(body: str) -> str:
    return re.sub(r"\n## Related Skills\n.*?(?=\n## |\Z)", "\n", body, flags=re.S)


def rebase_refs(body: str, ref_name: str, subdirs=()) -> str:
    """Links inside a merged skill point to references/<ref_name>/..."""
    body = re.sub(r"\((?:\./)?references/", f"(references/{ref_name}/", body)
    body = re.sub(r"`(?:\./)?references/", f"`references/{ref_name}/", body)
    for sub in set(subdirs) | {"assets", "templates"}:
        body = re.sub(rf"\((?:\./)?{re.escape(sub)}/", f"(references/{ref_name}/{sub}/", body)
        body = re.sub(rf"`(?:\./)?{re.escape(sub)}/", f"`references/{ref_name}/{sub}/", body)
    return body


def rebase_scripts(body: str, ref_name: str) -> str:
    return re.sub(r"(?<![\w/.<>-])(?:\./)?scripts/", f"scripts/{ref_name}/", body)


# ---------------------------------------------------------------------------------- name maps
def _base(rel: str) -> str:
    name = Path(rel).name if rel else ""
    return name[:-3] if name.endswith(".md") else name


def build_maps():
    """Upstream skill name -> kit skill (or kit reference), per source."""
    maps = defaultdict(dict)
    for key, e in SPEC.items():
        plugin, skill = key.split("/")
        target = f"{plugin}:{skill}"
        s, rel = e["src"]
        if _base(rel):
            maps[s][_base(rel)] = target
        for m in e.get("merge", []):
            maps[m[0]][_base(m[1]) or m[2]] = f"{target} ({m[2]} reference)"
    for key, merges in REFS_ONLY.items():
        plugin, skill = key.split("/")
        for m in merges:
            maps[m[0]][_base(m[1]) or m[2]] = f"{plugin}:{skill} ({m[2]} reference)"
    for s, extra in NAME_OVERRIDES.items():
        maps[s].update(extra)
    return maps


MAPS = build_maps()
SIBLING_LINK = re.compile(r"\[([^\]]+)\]\(\.\./([a-z0-9-]+)/SKILL\.md\)")
SKILL_LINE = re.compile(r"skill|^\s*(?:[-*]|\d+\.)\s+\*\*`", re.I)


def kit_names(text: str, source: str) -> str:
    """Map upstream skill names to kit skills, only on lines that talk about skills."""
    table = MAPS.get(source, {})

    def bt(m):
        name = m.group(1)
        return f"`{table[name]}`" if name in table else m.group(0)

    out = []
    for line in text.split("\n"):
        if SKILL_LINE.search(line):
            line = re.sub(r"`([a-z][a-z0-9-]+)`", bt, line)
            line = re.sub(
                r"\b([Ss]ee|[Uu]se) (?:the )?\*\*([a-z-]+)\*\* skill",
                lambda m: f"{m.group(1)} `{table.get(m.group(2), m.group(2))}`",
                line,
            )
            line = re.sub(
                r"\b([Ss]ee) (?:the )?([a-z]+(?:-[a-z]+)*) skill",
                lambda m: f"{m.group(1)} `{table[m.group(2)]}`" if m.group(2) in table else m.group(0),
                line,
            )
        out.append(line)
    return "\n".join(out)


def sibling_links(text: str, source: str) -> str:
    table = MAPS.get(source, {})

    def repl(m):
        target = table.get(m.group(2))
        return f"`{target}`" if target else f"{m.group(1)} (not in the kit)"

    return SIBLING_LINK.sub(repl, text)


CTX_PARAGRAPH = re.compile(
    r"(\*\*Check for product marketing context first:\*\*\s*\n)?If `\.agents/product-marketing\.md` exists[^\n]*\n?"
)


INVOCATION = re.compile(r"\n## Invocation\s*\n+```[^\n]*\n/[^\n]*\n```\n")


def post_process(text: str, source: str) -> str:
    if source == KW:
        text = INVOCATION.sub("\n", text)
    text = CONNECTORS_LINE.sub("", text)
    text = ARG_LINE.sub("", text)
    text = CTX_PARAGRAPH.sub("Read the user's product context first (see the Context note in SKILL.md).\n", text)
    text = re.sub(r"\s*\(or `\.claude/product-marketing\.md`[^)]*\)", "", text)
    text = text.replace("`.agents/product-marketing.md`", "`.z2o-cowork/knowledge/urun-pazarlama/<entity>.md`")
    text = text.replace(".agents/product-marketing.md", ".z2o-cowork/knowledge/urun-pazarlama/<entity>.md")
    text = re.sub(r"\$\{CLAUDE_PLUGIN_ROOT\}/\.claude/skills/[a-z0-9-]+/", "<skill-dir>/", text)
    text = re.sub(r"\$\{CLAUDE_(?:PLUGIN|SKILL)_(?:ROOT|DIR)\}/", "<skill-dir>/", text)
    text = re.sub(r" ?Also check `\.claude/product-marketing\.md`.*?canonical location\.", "", text)
    text = re.sub(r"\s*\(or `\.claude/listening-sources\.md`\)", "", text)
    text = re.sub(r"(?m)^cp \.(?:agents|claude)/skills/social/references/listening-sources-template\.md \.agents/listening-sources\.md\n", "", text)
    text = re.sub(r"(?m)^cp skills/social/references/listening-sources-template\.md \.agents/listening-sources\.md$", "(copy references/listening-sources-template.md to .z2o-cowork/knowledge/urun-pazarlama/listening-sources.md)", text)
    text = text.replace(".agents/listening-sources.md", ".z2o-cowork/knowledge/urun-pazarlama/listening-sources.md")
    text = text.replace(" The source path depends on how the skill was installed:", "")
    text = re.sub(r"```bash\n# Plugin / marketplace install.*?```", "Copy it to `.z2o-cowork/knowledge/urun-pazarlama/listening-sources.md` on the user's computer and fill it in.", text, flags=re.S)
    text = kit_names(text, source)
    text = sibling_links(text, source)
    return fix_dashes(fix_links(text))


def process_text_files(folder: Path, source: str, skip=frozenset()):
    for f in folder.rglob("*.md"):
        if f in skip or any(p in skip for p in f.parents):
            continue
        t = f.read_text(errors="replace")
        t2 = post_process(t, source)
        if t2 != t:
            f.write_text(t2)
    for f in folder.rglob("*.py"):
        if f in skip or any(p in skip for p in f.parents):
            continue
        t = f.read_text(errors="replace")
        if "—" in t:
            f.write_text(t.replace(" — ", " - ").replace("—", "-"))


# ---------------------------------------------------------------------------------- file helpers
def src_path(source: str, rel: str, upstream: Path) -> Path:
    return upstream / source / rel if rel else upstream / source


def read_upstream(path: Path) -> str:
    return (path / "SKILL.md").read_text() if path.is_dir() else path.read_text()


def yaml_quote(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def source_line(source: str, rel: str) -> str:
    s = SOURCES[source]
    return f"{s['repo']} @ {s['ref']} ({s['commit'][:7]}) {rel or '.'}"


def frontmatter(name: str, desc: str, source: str, rel: str) -> str:
    s = SOURCES[source]
    lic = s["license"].split(" ")[0]
    return (
        "---\n"
        f"name: {name}\n"
        f"description: {yaml_quote(desc)}\n"
        f"license: {lic}\n"
        "metadata:\n"
        f"  source: {yaml_quote(source_line(source, rel))}\n"
        "  kit: z2o-cowork-kit\n"
        "---\n\n"
    )


def kit_notes(entry: dict, has_scripts: bool, has_kw: bool) -> str:
    lines = [
        "## Kit notes (z2o-cowork-kit)",
        "",
        "- Write to the user in Turkish; write deliverables in the reader's language. No em dashes. Documents go out as .docx and .pdf.",
        "- Mark unverified numbers (prices, benchmarks, market sizes, platform limits, legal thresholds) as unverified; do not present them as facts.",
        "- Before handing over a file, run `z2o-core:teslim-kontrolu`.",
    ]
    if has_scripts:
        lines.append(
            "- `<skill-dir>` is the base directory shown when this skill loads. Scripts need only the Python standard library unless they say otherwise; run them in the session's shell."
        )
    if has_kw:
        lines.append("- " + KW_NOTE)
    for extra in entry.get("extra", []):
        lines.append(f"- {extra}")
    if entry.get("related"):
        lines += ["", "**Related kit skills:** " + ", ".join(f"`{r}`" for r in entry["related"])]
    return "\n".join(lines) + "\n"


def router_block(entry: dict) -> str:
    if not entry.get("router"):
        return ""
    rows = ["## Which file to read", "", "Load only what the request needs:", ""]
    for when, path in entry["router"]:
        target = f"[{path}]({path})" if path.startswith("references/") else f"`{path}`"
        rows.append(f"- {when[0].upper() + when[1:]}: {target}")
    return "\n".join(rows) + "\n\n"


def copy_tree(src: Path, dst: Path, skip=("SKILL.md",)):
    for item in src.iterdir():
        if item.name in skip or item.name.startswith(".") or item.name in SKIP_DIRS:
            continue
        target = dst / item.name
        if item.is_dir():
            shutil.copytree(item, target, dirs_exist_ok=True, ignore=IGNORE)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, target)


def merge_ref(out: Path, m, upstream: Path, plugin: str, skill: str) -> set:
    """Copy one upstream skill or persona into references/<ref>.md (+ its files). Returns processed paths."""
    msource, mrel, ref_name = m[0], m[1], m[2]
    opts = m[3] if len(m) > 3 else {}
    mp = src_path(msource, mrel, upstream)
    _, mbody = split_frontmatter(read_upstream(mp))
    mbody = drop_related(mbody)
    mbody = replace_context(mbody, keep_context=True)
    refdir = out / "references"
    refdir.mkdir(parents=True, exist_ok=True)
    subdirs, done = [], set()
    has_scripts = False
    if mp.is_dir():
        for item in sorted(mp.iterdir()):
            if not item.is_dir() or item.name.startswith(".") or item.name in SKIP_DIRS:
                continue
            if item.name == "references":
                if opts.get("references", True):
                    shutil.copytree(item, refdir / ref_name, dirs_exist_ok=True, ignore=IGNORE)
            elif item.name == "scripts":
                if opts.get("scripts", True):
                    shutil.copytree(item, out / "scripts" / ref_name, dirs_exist_ok=True, ignore=IGNORE)
                    has_scripts = True
            elif opts.get("subdirs", True) and item.name not in opts.get("skip_dirs", ()):
                shutil.copytree(item, refdir / ref_name / item.name, dirs_exist_ok=True, ignore=IGNORE)
                subdirs.append(item.name)
        ev = mp / "evals"
        if ev.exists():
            shutil.copytree(ev, ROOT / "evals" / "upstream" / plugin / f"{skill}-{ref_name}", dirs_exist_ok=True)
    mbody = rebase_refs(mbody, ref_name, subdirs)
    if has_scripts:
        mbody = rebase_scripts(mbody, ref_name)
    header = f"<!-- merged from {source_line(msource, mrel)} ({SOURCES[msource]['license'].split(' ')[0]}) -->\n\n"
    target = refdir / f"{ref_name}.md"
    target.write_text(header + post_process(mbody.strip(), msource) + "\n")
    done.add(target)
    if (refdir / ref_name).exists():
        process_text_files(refdir / ref_name, msource)
        done.add(refdir / ref_name)
    if (out / "scripts" / ref_name).exists():
        done.add(out / "scripts" / ref_name)
    return done


def apply_drop(key: str, out: Path):
    for drop in DROP.get(key, []):
        f = out / drop
        if f.is_dir():
            shutil.rmtree(f)
        elif f.exists():
            f.unlink()


def copy_files(entry: dict, out: Path):
    for target, overlay_file in entry.get("files", {}).items():
        dst = out / target
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(HERE / "overlays" / overlay_file, dst)


def copy_upfiles(entry: dict, out: Path, upstream: Path) -> set:
    done = set()
    for target, (usource, upath) in entry.get("upfiles", {}).items():
        dst = out / target
        dst.parent.mkdir(parents=True, exist_ok=True)
        text = (upstream / usource / upath).read_text()
        header = f"<!-- copied from {source_line(usource, upath)} ({SOURCES[usource]['license'].split(' ')[0]}) -->\n\n"
        dst.write_text(header + post_process(text, usource))
        done.add(dst)
    return done


# ---------------------------------------------------------------------------------- build steps
def assemble(key: str, entry: dict, upstream: Path):
    plugin, skill = key.split("/")
    out = ROOT / "plugins" / plugin / "skills" / skill
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    source, rel = entry["src"]
    p = src_path(source, rel, upstream)
    _, body = split_frontmatter(read_upstream(p))
    if p.is_dir():
        copy_tree(p, out)
        ev = p / "evals"
        if ev.exists():
            shutil.copytree(ev, ROOT / "evals" / "upstream" / plugin / skill, dirs_exist_ok=True)
    apply_drop(key, out)

    done = set()
    for m in entry.get("merge", []):
        done |= merge_ref(out, m, upstream, plugin, skill)
    apply_drop(key, out)
    copy_files(entry, out)
    done |= copy_upfiles(entry, out, upstream)

    body = drop_related(body)
    if entry.get("title"):
        body = re.sub(r"^# [^\n]+", "# " + entry["title"], body, count=1, flags=re.M)
    body = replace_context(body, keep_context=entry.get("keep_context", False))
    for pat, rep in entry.get("subs", []):
        body = re.sub(pat, rep, body, flags=re.M)
    names = entry.get("names", {})
    if names:
        body = re.sub(r"`([a-z][a-z0-9-]*)`", lambda m: f"`{names[m.group(1)]}`" if m.group(1) in names else m.group(0), body)

    rb = router_block(entry)
    if rb:
        m = re.search(r"^# [^\n]+\n(?:\n[^\n#][^\n]*)*\n", body, re.M)
        pos = m.end() if m else 0
        body = body[:pos] + "\n" + rb + body[pos:]

    overlay = ""
    if entry.get("overlay"):
        overlay = (HERE / "overlays" / entry["overlay"]).read_text().strip() + "\n\n"

    has_scripts = (out / "scripts").exists()
    has_kw = source == KW or any(m[0] == KW for m in entry.get("merge", []))
    text = frontmatter(skill, entry["desc"], source, rel) + body.rstrip() + "\n\n" + overlay + kit_notes(entry, has_scripts, has_kw)
    (out / "SKILL.md").write_text(text)
    process_text_files(out, source, skip=frozenset(done))
    return out


def refs_only(key: str, merges, upstream: Path):
    plugin, skill = key.split("/")
    out = ROOT / "plugins" / plugin / "skills" / skill
    if not (out / "SKILL.md").exists():
        raise SystemExit(f"{key}: hand-written SKILL.md is missing")
    for m in merges:
        for stale in (out / "references" / f"{m[2]}.md", out / "references" / m[2], out / "scripts" / m[2]):
            if stale.is_dir():
                shutil.rmtree(stale)
            elif stale.exists():
                stale.unlink()
        merge_ref(out, m, upstream, plugin, skill)
    apply_drop(key, out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--upstream", required=True, type=Path)
    ap.add_argument("--only", default=None)
    args = ap.parse_args()
    for key, entry in SPEC.items():
        if args.only and key != args.only:
            continue
        out = assemble(key, entry, args.upstream)
        print(f"assembled {key} -> {out.relative_to(ROOT)}")
    for key, merges in REFS_ONLY.items():
        if args.only and key != args.only:
            continue
        if merges:
            out = refs_only(key, merges, args.upstream)
            print(f"references for {key} -> {out.relative_to(ROOT)}/references")


if __name__ == "__main__":
    main()
