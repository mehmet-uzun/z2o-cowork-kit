# Quickstart Guide: Zero-to-One Cowork Kit

## 1. Personalize & Package Only What You Need

Claude Cowork allocates roughly `10,000` characters for all top-level skill and command descriptions combined. Loading only the `z2o-*` plugins your business currently needs keeps context lean and sharp:

```bash
python3 tools/z2o_cowork_setup.py tailor \
  --work "Mobile wellness subscription app with EU & TR marketing" \
  --stage growth \
  --channels "app-store,instagram,tiktok,paid-ads" \
  --with-instructions \
  --package
```

What this creates inside your project folder:
- `.z2o-cowork/profile.json`: your active business profile, archetypes, plugins, and channels.
- `.z2o-cowork/PLAYBOOK.md`: living Cowork operating playbook (enabled plugins, starter skills, primary cross-skill journey, model tiers).
- `.z2o-cowork/memory/`: `PROJECT_MEMORY.md`, `DECISIONS.md`, `LESSONS.md`, `NEXT_ACTIONS.md`, `SCHEMA.md`, `log.md`, `entities/`, `sessions/`, `raw/`.
- `.z2o-cowork/brand-voices/`: clean starter voice cards (`core.md`, `product.md`, `investor-overlay.md`).
- `.z2o-cowork/canonical-names.json` & `.z2o-cowork/yasak-terimler.txt`: loaded automatically by `z2o-core:teslim-kontrolu`.
- `CLAUDE.md` (managed block only; existing prose preserved) and `.z2o-cowork/COWORK_INSTRUCTIONS.md` (ready for Claude Cowork project instructions).
- `dist/tailored/*.plugin`: validated `.plugin` zips ready to upload in Claude Cowork (**Customize -> Plugins -> Upload from file**).

## 2. Optional One-Way Read-Only Obsidian Bridge

If you already maintain project notes in an Obsidian vault, pass `--obsidian-vault`:

```bash
python3 tools/z2o_cowork_setup.py memory init --obsidian-vault ~/Documents/MyVault
python3 tools/z2o_cowork_setup.py memory status
```

`z2o-cowork-kit` reads vault note counts/entities strictly in one-way read-only mode and writes all new session logs and decisions to `.z2o-cowork/memory/`.

## 3. Evolve Dynamically As Scope Changes

Whenever you launch a new channel, enter a regulated vertical, or add a standing rule:

```bash
python3 tools/z2o_cowork_setup.py evolve \
  --add-work "B2B enterprise proposals and ISO 27001 readiness" \
  --add-channel "linkedin" \
  --add-rule "Run teslim-kontrolu --musteri before every external PDF" \
  --package
```

## 4. Navigate Cross-Skill Transitions & Must-Haves

```bash
python3 tools/z2o_cowork_setup.py must-haves
python3 tools/z2o_cowork_setup.py journey --id content-growth-flywheel
python3 tools/z2o_cowork_setup.py transition --from z2o-pazarlama:sosyal-medya
```

## 5. Keep Claude Model Routing Up to Date

```bash
python3 tools/z2o_cowork_setup.py models status
python3 tools/z2o_cowork_setup.py models preset claude-max-quality
python3 tools/z2o_cowork_setup.py models set --role executor --tier sonnet --value claude-sonnet-4-6
python3 tools/z2o_cowork_setup.py models reset
```

## 6. Clean Removal of Managed `CLAUDE.md` Block

```bash
python3 tools/z2o_cowork_setup.py instructions --remove
```
