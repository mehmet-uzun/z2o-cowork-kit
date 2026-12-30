#!/usr/bin/env python3
"""Write plugins/<plugin>/README.md from catalog_tr.py and the SKILL.md frontmatter."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from catalog_tr import COMMAND_TR, PLUGIN_TR, SKILL_TR  # noqa: E402


def source_of(skill_md: Path) -> str:
    m = re.search(r'source: "([^"]+)"', skill_md.read_text())
    if m:
        return m.group(1).split(" @ ")[0].replace("https://github.com/", "")
    if skill_md.parent.name == "humanizer":
        return "z2o-cowork-kit"
    if (skill_md.parent / "references" / "image.md").exists():
        return "Kit (özel yazım; referanslar marketingskills)"
    return "Kit (özel yazım)"


for pdir in sorted((ROOT / "plugins").iterdir()):
    if not pdir.is_dir():  # skip .DS_Store and other stray files
        continue
    meta = json.loads((pdir / ".claude-plugin" / "plugin.json").read_text())
    rows = []
    for sdir in sorted((pdir / "skills").iterdir()):
        key = f"{pdir.name}/{sdir.name}"
        what, example = SKILL_TR.get(key, ("", ""))
        rows.append(f"| `{pdir.name}:{sdir.name}` | {what} | \"{example}\" | {source_of(sdir / 'SKILL.md')} |")
    cmds = sorted(p.stem for p in (pdir / "commands").glob("*.md")) if (pdir / "commands").exists() else []
    text = [
        f"# {pdir.name} {meta['version']}",
        "",
        PLUGIN_TR.get(pdir.name, meta["description"]),
        "",
        "| Skill | Ne yapar | Örnek istek | Kaynak |",
        "|---|---|---|---|",
        *rows,
        "",
    ]
    if cmds:
        text += ["| Komut | Ne yapar | Çalışma |", "|---|---|---|"]
        for c in cmds:
            what, how = COMMAND_TR.get(f"{pdir.name}/{c}", ("", ""))
            text.append(f"| `/{pdir.name}:{c}` | {what} | {how} |")
        text.append("")
    agents = sorted(p.stem for p in (pdir / "agents").glob("*.md")) if (pdir / "agents").exists() else []
    if agents:
        text += ["Ajanlar (alt ajan tanımları, `agents/`): " + ", ".join(f"`{pdir.name}:{a}`" for a in agents), ""]
    text += [
        "Kurulum: Cowork, Customize, Plugins, dosyadan yükle (`dist/` altındaki .plugin). Güncelleme: kitte değişiklik, `python3 tools/build.py --package`, yeni dosyayı yükle.",
        "",
    ]
    (pdir / "README.md").write_text("\n".join(text))
    print("README", pdir.name, len(rows), "skill")
