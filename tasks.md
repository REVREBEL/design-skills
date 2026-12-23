# Skill Sync Process — Three-Format Blueprint

<!-- Source: /Users/garystringham/.config/openchamber/projects/path_L1VzZXJzL2dhcnlzdHJpbmdoYW0vZ2l0aHViLXJldnJlYmVsL2Rlc2lnbi1za2lsbHM/plans/skill-sync-three-formats.md -->

## 1. Script — `scripts/sync-skills.mjs` (Node ≥18, zero npm deps; shells out to `zip`, `unzip`, `npx repomix`)

- [ ] `discoverUncompressed(): string[]` — direct subdirs of `skills/` containing SKILL.md or README.md
- [ ] `discoverCompressed(): Map<string, string>` — `skills_compressed/*.zip` → skill name
- [ ] `extractMissing(): void` — zip-only skills → `unzip` into `skills/`; if a zip has no single top-level dir, extract into `skills/${zipName}/`
- [ ] `hashTree(dir): string` — sha256 over sorted relative paths + file contents
- [ ] `buildZip(name): void` — `zip -r -X` from inside `skills/`, excluding junk patterns
- [ ] `buildMarkdown(name): void` — repomix invocation above
- [ ] `loadManifest() / saveManifest()`
- [ ] `sync({ dryRun }: SyncOptions): SyncReport` — orchestrator; `--dry-run` flag
- [ ] `--skill <name>` flag for single-skill runs

## 2. GitHub Action — `.github/workflows/sync-skills.yml`

- [ ] `on: push: paths: ['skills/**', 'skills_compressed/**']` + `workflow_dispatch`
- [ ] Guard: `if: github.actor != 'github-actions[bot]'`
- [ ] Steps: checkout (persist-credentials true) → setup-node 20 → `node scripts/sync-skills.mjs` → if diff: `git add -A skills skills_compressed skills_markdown && git commit -m "chore: sync skill artifacts" && git push`

## 3. Backfill (one-time, local run after rebasing off main)

- [ ] zip 25+ missing skills
- [ ] unzip `cloudflare-extended-plugin.zip` and `legal-intelligence-plugin.zip` into folders
- [ ] generate missing markdown files
- [ ] regenerate the 11 existing zips cleanly (drops `__MACOSX`/`.DS_Store`)
- [ ] delete + regenerate typo files: `comoponents_skill.md` → `components_skill.md`, `visual-composion_skill.md` → `visual-composition_skill.md`
- [ ] leave `cloudflare_skill.md` and `cloudflare-d1-database_skill.md` (already conformant)

## 4. Manual cleanup (user's call, in same PR)

- [ ] Delete duplicate nested `skills/skills/skills-create-manage-update` (discovery rule ignores it, but it's dead weight).
