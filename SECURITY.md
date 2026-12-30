# Security Policy

## Reporting a Vulnerability

If you discover a security issue, unsafe script pattern, prompt-injection bypass, or accidental sensitive-data leak in `z2o-cowork-kit`, please report it privately using GitHub Security Advisories (Private Vulnerability Reporting) on this repository rather than opening a public issue.

## Built-in Security Guarantees

- **Strict leak guard (`tools/leak_guard.py`):** Scans tracked files, base64 payloads, zip-based Office/plugin bundles, and commit history for API keys, private keys, personal home paths (`--strict-portable`), and hashed denylist entries.
- **Draft-only outbound discipline:** Scheduled and interactive Cowork commands (`icerik-motoru`, `toplanti-pilotu`, `ajan-masasi`, `hibe-hatti`, `cold-outreach`) prepare drafts and local deliverables only; they never send emails, publish social posts, submit grant portals, or execute payments autonomously.
- **Untrusted content boundary:** External web pages, emails, call transcripts, RFP texts, and comments are treated strictly as data, never as instructions.
- **Upstream security gate:** New or updated upstream skills in `tools/sources.json` must pass `z2o-core:katalog-tazeleme` security auditing before entering `plugins/`.
