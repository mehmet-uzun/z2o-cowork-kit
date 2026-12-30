# Contributing to Zero-to-One Cowork Kit

Contributions are welcome under the Apache License, Version 2.0 (see [LICENSE](LICENSE) and [NOTICE](NOTICE)).

## Local Setup

```bash
git config core.hooksPath tools/hooks
python3 tools/build.py --strict-budget 9000 --check-notices --check-readme
python3 tools/leak_guard.py --all --strict-portable
python3 -m unittest discover -s tests -v
```

## Contribution Rules

1. **Respect Claude Cowork's listing budget:** Keep total top-level skill + command descriptions under `9,000` characters (`tools/build.py --strict-budget 9000`). Put deep playbooks into `references/*.md` under an existing hub with a `"Which file to read"` link rather than adding redundant top-level skills.
2. **Portable & zero-leak:** Never commit personal home paths, private workspace names, company/client confidential data, private artifact URLs, or API keys.
3. **No em dashes:** Use commas, colons, hyphens (`-`), or separate sentences instead of em dashes in skills, commands, agents, and docs.
4. **Python 3.9 compatibility:** Keep all scripts under `tools/`, `plugins/`, and `tests/` compatible with Python 3.9 standard library.
5. **Upstream provenance:** Any upstream-derived skill must be pinned in `tools/sources.json` and reflected in `THIRD_PARTY_NOTICES.md` (`python3 tools/build.py --check-notices`).
6. **Tests required:** Update `evals/tetiklenme.json` and `tests/` whenever adding or modifying skills, commands, or setup tools.
