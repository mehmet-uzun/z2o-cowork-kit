# Changelog

## 1.0.0 - 2026-12-30

Initial open-source-ready Apache-2.0 release of **Zero-to-One Cowork Kit (`z2o-cowork-kit`)** for Claude Cowork & Claude Desktop.

### Added
- 7 renamed, sanitized, portable Claude Cowork plugins (`z2o-core`, `z2o-pazarlama`, `z2o-strateji`, `z2o-tasarim`, `z2o-satis`, `z2o-uyum`, `z2o-operasyon`) totaling `54` hub skills, `9` commands, and `13` specialist Claude agents.
- Living Cowork OS engine (`tools/z2o_cowork_setup.py`, `catalog/profiles.json`, `catalog/transitions.json`, `catalog/models.json`) supporting `tailor`, `evolve`, `transition`, `journey`, `memory` (with one-way read-only Obsidian vault bridge), `must-haves`, non-destructive `instructions` (`CLAUDE.md` + `COWORK_INSTRUCTIONS.md`), live Claude `models` routing, and selective `.plugin` packaging.
- New hub `z2o-core:z2o-setup` and command `/z2o-core:kurulum-rehberi`.
- New regulated vertical compliance hub `z2o-uyum:sektorel-regule-uyum` (MedTech EU MDR/ISO 13485, EdTech COPPA/GDPR-K/AADC, E-commerce 6502/Omnibus).
- New deep Cowork references: `z2o-faz-kapilari.md` (F0-F9 / K0-K9 gates), `reels-kisa-video.md` (5-role short-form video pipeline), `donanim-bom-saha.md` (hardware BOM/MOQ/field acceptance/RMA), and `hibrit-donanim-saas-fiyatlama.md` (hardware + SaaS/AI margin floor).
- Portable `.z2o-cowork/brand-voices/` starter templates and configurable `.z2o-cowork/canonical-names.json` + `.z2o-cowork/yasak-terimler.txt` loading in `teslim_kontrol.py`.
- Apache-2.0 `LICENSE`, `NOTICE`, fully synced `THIRD_PARTY_NOTICES.md` (`32/32` upstream sources verified), `SECURITY.md`, `CONTRIBUTING.md`, `.env.example`.
- Strict leak guard (`tools/leak_guard.py`), pre-push freshness + leak hooks (`tools/hooks/`), Python 3.9 unit test suite (`tests/`), and split GitHub Actions workflows (`.github/workflows/leak-guard.yml` and `.github/workflows/tests.yml`).

### Fixed & Optimized
- Reduced full 7-plugin listing budget to `7,899` characters (`< 9,000` target, saving `1,784` characters compared to the `9,683`-char predecessor while adding 2 new hubs and 1 command).
- Hardened `tools/build.py` `.plugin` packaging exclusions so backup (`*.yedek*`, `*.bak`) and `.env*` files can never enter distributed bundles.
- Replaced hardcoded calendar cutovers in `wiki-besle.md` with explicit `deneme` / `uygula` modes.
