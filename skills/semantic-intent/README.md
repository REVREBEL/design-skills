# Semantic Intent Master Skill

Version 3.0.0 — a reusable skill for intent-preserving engineering, semantic contracts and cross-agent work. Adapted from five supplied Semantic Intent / PerchIQX documents, with generalized guidance and explicit technical corrections.

## Install
Place the complete `semantic-intent` directory in the target agent harness's configured skill location. The root `SKILL.md` is the only discoverable skill; internal `GUIDE.md` documents are routed resources. `agents/openai.yaml` and `assets/icon.svg` provide interface metadata for supporting hosts. Core workflows require no executable dependencies. Optional Claude Code introspection uses Bash and jq.

## Use
Ask the agent to audit semantic drift, define a contract, review domain boundaries, refactor without changing meaning, or prepare an evidence-backed handoff. The master router selects only relevant guides. Templates are editable working forms; use the ones needed for the task.

## Provenance
See [source registry](references/source-registry.md) for original files, hashes, historical discrepancies and editorial extensions. The original documents are reference-only; their commands and repository-specific mandates are not general instructions. No upstream code or license was independently verified. This package is not an MCP server or an official upstream distribution.

## Quality checks
Root frontmatter, single entry point, interface metadata, SVG XML, active local links and archive integrity are checked during packaging. Original documents are preserved without edits. Live agent installation and upstream implementation behavior are outside the package validation scope.

## Database auditing
Use the [database audit guide](guides/database-audit/GUIDE.md) for a full or scoped database assessment. Apply the [semantic naming standard](references/database-semantic-naming-standard.md), complete the [audit checklist](templates/database-audit-checklist.md), and deliver the [findings report](templates/database-audit-report.md). Audits are read-only by default; recommendations are not authorization to execute migrations.

## V3 intelligence expansion
15 routed guides cover semantic governance, SQLite-family audits, inventory, profiling, SQL analysis, forensics, task intelligence, deep research and agent introspection. See [investigation provenance](references/investigation-source-registry.md). PostgreSQL and MySQL active engine guides are removed; the five original historical project documents remain unchanged. Shared audit controls and reporting templates match the SQLite skill.
