<!-- merged from https://github.com/nextlevelbuilder/ui-ux-pro-max-skill @ main after v2.15.0 (8b1c526) .claude/skills/brand (MIT) -->

# Brand

Brand identity, voice, messaging, asset management, and consistency frameworks.

## When to Use

- Brand voice definition and content tone guidance
- Visual identity standards and style guide development
- Messaging framework creation
- Brand consistency review and audit
- Asset organization, naming, and approval
- Color palette management and typography specs

## Script Paths

Script paths in this skill and its `references/brand-guidelines/` are relative to the directory that contains this SKILL.md, not to the project: `scripts/brand-guidelines/<file>` is this skill's own `scripts/brand-guidelines/` folder, and `../<skill>/scripts/<file>` is a sibling sub-skill installed alongside it. Build the full path from that directory (Claude Code reports it as the skill's base directory when the skill loads) and keep the working directory at the project root: the scripts read and write project files such as `docs/brand-guidelines.md`, `references/brand-guidelines/assets/design-tokens.json` or `src/` relative to it.

## Quick Start

**Inject brand context into prompts:**
```bash
node <skill-dir>/scripts/brand-guidelines/inject-brand-context.cjs
node <skill-dir>/scripts/brand-guidelines/inject-brand-context.cjs --json
```

**Validate an asset:**
```bash
node <skill-dir>/scripts/brand-guidelines/validate-asset.cjs <asset-path>
```

**Extract/compare colors:**
```bash
node <skill-dir>/scripts/brand-guidelines/extract-colors.cjs --palette
node <skill-dir>/scripts/brand-guidelines/extract-colors.cjs <image-path>
```

## Brand Sync Workflow

```bash
# 1. Edit docs/brand-guidelines.md (or use /brand update)
# 2. Sync to design tokens
node <skill-dir>/scripts/brand-guidelines/sync-brand-to-tokens.cjs
# 3. Verify
node <skill-dir>/scripts/brand-guidelines/inject-brand-context.cjs --json | head -20
```

The sync stops when it detects existing token files, `:root` custom properties
or Tailwind v4 `@theme` variables in common CSS entry points and their local
CSS imports, or Tailwind theme colors and presets. Review the reported source
before proceeding. If the detected files are the managed
`references/brand-guidelines/assets/design-tokens.*` outputs from an earlier sync and replacing them is
intentional, re-run with `--force`.

**Files synced:**
- `docs/brand-guidelines.md` → Source of truth
- `references/brand-guidelines/assets/design-tokens.json` → Token definitions
- `references/brand-guidelines/assets/design-tokens.css` → CSS variables

## Subcommands

| Subcommand | Description | Reference |
|------------|-------------|-----------|
| `update` | Update brand identity and sync to all design systems | `references/brand-guidelines/update.md` |

## References

| Topic | File |
|-------|------|
| Voice Framework | `references/brand-guidelines/voice-framework.md` |
| Visual Identity | `references/brand-guidelines/visual-identity.md` |
| Messaging | `references/brand-guidelines/messaging-framework.md` |
| Consistency | `references/brand-guidelines/consistency-checklist.md` |
| Guidelines Template | `references/brand-guidelines/brand-guideline-template.md` |
| Asset Organization | `references/brand-guidelines/asset-organization.md` |
| Color Management | `references/brand-guidelines/color-palette-management.md` |
| Typography | `references/brand-guidelines/typography-specifications.md` |
| Logo Usage | `references/brand-guidelines/logo-usage-rules.md` |
| Approval Checklist | `references/brand-guidelines/approval-checklist.md` |

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/brand-guidelines/inject-brand-context.cjs` | Extract brand context for prompt injection |
| `scripts/brand-guidelines/sync-brand-to-tokens.cjs` | Sync brand-guidelines.md → design-tokens.json/css |
| `scripts/brand-guidelines/validate-asset.cjs` | Validate asset naming, size, format |
| `scripts/brand-guidelines/extract-colors.cjs` | Extract and compare colors against palette |

## Templates

| Template | Purpose |
|----------|---------|
| `references/brand-guidelines/templates/brand-guidelines-starter.md` | Complete starter template for new brands |

## Routing

1. Parse subcommand from `$ARGUMENTS` (first word)
2. Load corresponding `references/brand-guidelines/{subcommand}.md`
3. Execute with remaining arguments
