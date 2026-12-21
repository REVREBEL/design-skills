#!/usr/bin/env node
/**
 * sync-skills.mjs — keep skills available in three formats:
 *
 *   skills/${NAME}/                  uncompressed skill folder
 *   skills_compressed/${NAME}.zip    compressed version (top-level ${NAME}/ dir)
 *   skills_markdown/${NAME}_skill.md markdown version (repomix)
 *
 * Rules:
 *   - A skill = a direct subdirectory of skills/ containing SKILL.md or README.md.
 *   - Zip-only skills are extracted into skills/ (into skills/${zipName}/ when the
 *     zip has no single top-level directory).
 *   - New or edited skills (sha256 of the source tree, tracked in
 *     skills_compressed/.manifest.json) get their zip and markdown rebuilt.
 *   - First run (no manifest) seeds the manifest, rebuilds all zips cleanly,
 *     and generates only missing markdown files.
 *   - Markdown files ending in _skill.md whose base name is not a known skill
 *     are removed (typo cleanup).
 *
 * Usage:
 *   node scripts/sync-skills.mjs [--dry-run] [--skill <name>]
 */

import { spawnSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const REPO_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SKILLS_DIR = path.join(REPO_ROOT, 'skills');
const COMPRESSED_DIR = path.join(REPO_ROOT, 'skills_compressed');
const MARKDOWN_DIR = path.join(REPO_ROOT, 'skills_markdown');
const MANIFEST_PATH = path.join(COMPRESSED_DIR, '.manifest.json');

const REPOMIX_PKG = 'repomix@1.19.0';
const SKILL_MANIFESTS = ['SKILL.md', 'README.md'];
const ZIP_EXCLUDES = [
  '*.DS_Store',
  '*__MACOSX*',
  '*.test.ts',
  'docs/*',
  '*/docs/*',
];

// ---------------------------------------------------------------- utilities

function run(cmd, args, opts = {}) {
  const res = spawnSync(cmd, args, { cwd: REPO_ROOT, encoding: 'utf8', ...opts });
  if (res.error) throw new Error(`${cmd} failed to start: ${res.error.message}`);
  if (res.status !== 0) {
    throw new Error(
      `${cmd} ${args.join(' ')} exited ${res.status}\n${res.stderr || res.stdout || ''}`,
    );
  }
  return res.stdout;
}

function isSkillDir(dir) {
  if (!fs.statSync(dir).isDirectory()) return false;
  return SKILL_MANIFESTS.some((m) => fs.existsSync(path.join(dir, m)));
}

// --------------------------------------------------------------- discovery

function discoverUncompressed() {
  return fs
    .readdirSync(SKILLS_DIR, { withFileTypes: true })
    .filter((e) => e.isDirectory() && isSkillDir(path.join(SKILLS_DIR, e.name)))
    .map((e) => e.name)
    .sort();
}

function discoverCompressed() {
  const map = new Map();
  for (const entry of fs.readdirSync(COMPRESSED_DIR)) {
    if (!entry.endsWith('.zip')) continue;
    map.set(entry.replace(/\.zip$/, ''), path.join(COMPRESSED_DIR, entry));
  }
  return map;
}

// --------------------------------------------------------------- extraction

function zipHasSingleTopDir(zipPath) {
  const out = run('unzip', ['-Z1', zipPath]);
  const tops = new Set();
  for (const line of out.split('\n')) {
    const entry = line.trim();
    if (!entry || entry.startsWith('__MACOSX/')) continue;
    const top = entry.split('/')[0];
    if (!top) continue;
    tops.add(top);
    if (tops.size > 1) return null;
  }
  return tops.size === 1 ? [...tops][0] : null;
}

function removeJunk(target) {
  // Remove __MACOSX dirs and .DS_Store files under an extracted path.
  if (!fs.existsSync(target)) return;
  const stack = [target];
  while (stack.length) {
    const dir = stack.pop();
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        if (entry.name === '__MACOSX') fs.rmSync(full, { recursive: true, force: true });
        else stack.push(full);
      } else if (entry.name === '.DS_Store') {
        fs.rmSync(full, { force: true });
      }
    }
  }
}

function extractMissing(compressed, dryRun) {
  const extracted = [];
  for (const [name, zipPath] of compressed) {
    if (fs.existsSync(path.join(SKILLS_DIR, name))) continue;
    const topDir = zipHasSingleTopDir(zipPath);
    const dest = topDir ? SKILLS_DIR : path.join(SKILLS_DIR, name);
    if (dryRun) {
      extracted.push(name);
      continue;
    }
    if (topDir) {
      run('unzip', ['-q', zipPath, '-d', SKILLS_DIR]);
    } else {
      fs.mkdirSync(dest, { recursive: true });
      run('unzip', ['-q', zipPath, '-d', dest]);
    }
    removeJunk(dest);
    if (fs.existsSync(path.join(SKILLS_DIR, '__MACOSX'))) {
      fs.rmSync(path.join(SKILLS_DIR, '__MACOSX'), { recursive: true, force: true });
    }
    extracted.push(name);
  }
  return extracted;
}

// ------------------------------------------------------------------- hashing

function hashTree(dir) {
  const hash = crypto.createHash('sha256');
  const files = [];
  const walk = (d, rel) => {
    for (const entry of fs.readdirSync(d, { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name))) {
      if (entry.name === '.DS_Store' || entry.name === '__MACOSX') continue;
      const full = path.join(d, entry.name);
      const relPath = rel ? `${rel}/${entry.name}` : entry.name;
      if (entry.isDirectory()) walk(full, relPath);
      else if (entry.isFile()) files.push([relPath, full]);
    }
  };
  walk(dir, '');
  files.sort((a, b) => a[0].localeCompare(b[0]));
  for (const [relPath, full] of files) {
    hash.update(relPath);
    hash.update('\0');
    hash.update(fs.readFileSync(full));
    hash.update('\0');
  }
  return hash.digest('hex');
}

// ---------------------------------------------------------------- artifacts

function zipPathFor(name) {
  return path.join(COMPRESSED_DIR, `${name}.zip`);
}

function mdPathFor(name) {
  return path.join(MARKDOWN_DIR, `${name}_skill.md`);
}

function buildZip(name, dryRun) {
  const target = zipPathFor(name);
  if (dryRun) return;
  fs.rmSync(target, { force: true });
  const excludeArgs = ZIP_EXCLUDES.flatMap((p) => ['-x', p]);
  run('zip', ['-r', '-X', '-q', target, name, ...excludeArgs], { cwd: SKILLS_DIR });
}

function buildMarkdown(name, dryRun) {
  const out = mdPathFor(name);
  if (dryRun) return;
  fs.mkdirSync(MARKDOWN_DIR, { recursive: true });
  run('npx', [
    '-y',
    REPOMIX_PKG,
    `skills/${name}`,
    '--style',
    'markdown',
    '--parsable-style',
    '--remove-comments',
    '--output-show-line-numbers',
    '--top-files-len',
    '10',
    '--ignore',
    '*.test.ts,docs/**',
    '--output',
    `skills_markdown/${name}_skill.md`,
  ]);
}

// ----------------------------------------------------------------- manifest

function loadManifest() {
  if (!fs.existsSync(MANIFEST_PATH)) return null;
  try {
    const parsed = JSON.parse(fs.readFileSync(MANIFEST_PATH, 'utf8'));
    return parsed && parsed.version === 1 && parsed.skills ? parsed : null;
  } catch {
    return null;
  }
}

function saveManifest(manifest) {
  fs.writeFileSync(MANIFEST_PATH, `${JSON.stringify(manifest, null, 2)}\n`);
}

// ------------------------------------------------------------- orphan cleanup

function removeOrphanMarkdown(knownNames, dryRun) {
  const removed = [];
  if (!fs.existsSync(MARKDOWN_DIR)) return removed;
  for (const entry of fs.readdirSync(MARKDOWN_DIR)) {
    if (!entry.endsWith('_skill.md')) continue;
    const base = entry.slice(0, -'_skill.md'.length);
    if (!knownNames.has(base)) {
      removed.push(entry);
      if (!dryRun) fs.rmSync(path.join(MARKDOWN_DIR, entry), { force: true });
    }
  }
  return removed;
}

// ------------------------------------------------------------------- sync

function sync({ dryRun = false, only = null } = {}) {
  const report = {
    extracted: [],
    rebuilt: [],
    upToDate: [],
    removedMarkdown: [],
    skipped: [],
    errors: [],
  };

  const manifest = loadManifest();
  const firstRun = manifest === null;
  const nextManifest = manifest ?? { version: 1, skills: {} };

  // 1. Extract zip-only skills so folders become the source of truth.
  const compressed = discoverCompressed();
  report.extracted = extractMissing(compressed, dryRun);

  // 2. Discover skills after extraction.
  let names = discoverUncompressed();
  if (only) {
    if (!names.includes(only)) {
      report.errors.push(`--skill ${only}: not a discoverable skill`);
      return report;
    }
    names = [only];
  }

  // 3. Rebuild artifacts for new or changed skills.
  for (const name of names) {
    const dir = path.join(SKILLS_DIR, name);
    const hash = hashTree(dir);
    const entry = nextManifest.skills[name];
    const hashChanged = !firstRun && (!entry || entry.sourceHash !== hash);
    const zipMissing = !fs.existsSync(zipPathFor(name));
    const mdMissing = !fs.existsSync(mdPathFor(name));

    const rebuildZip = firstRun || zipMissing || hashChanged;
    const rebuildMd = mdMissing || hashChanged;

    if (!rebuildZip && !rebuildMd) {
      report.upToDate.push(name);
      continue;
    }

    const actions = [];
    if (rebuildZip) actions.push('zip');
    if (rebuildMd) actions.push('markdown');
    report.rebuilt.push({ name, actions, reason: hashChanged ? 'changed' : firstRun ? 'first-run' : 'missing' });

    if (!dryRun) {
      try {
        if (rebuildZip) buildZip(name, dryRun);
        if (rebuildMd) buildMarkdown(name, dryRun);
      } catch (err) {
        report.errors.push(`${name}: ${err.message}`);
        continue;
      }
      nextManifest.skills[name] = { sourceHash: hash };
    }
  }

  // 4. Remove markdown files whose base name is not a known skill.
  if (!only) {
    const known = new Set([...discoverUncompressed(), ...discoverCompressed().keys()]);
    report.removedMarkdown = removeOrphanMarkdown(known, dryRun);
  }

  if (!dryRun) saveManifest(nextManifest);
  return report;
}

// --------------------------------------------------------------------- CLI

function main() {
  const args = process.argv.slice(2);
  const dryRun = args.includes('--dry-run');
  const skillIdx = args.indexOf('--skill');
  const only = skillIdx !== -1 ? args[skillIdx + 1] : null;

  if (skillIdx !== -1 && !only) {
    console.error('usage: node scripts/sync-skills.mjs [--dry-run] [--skill <name>]');
    process.exit(2);
  }

  const report = sync({ dryRun, only });

  const label = dryRun ? 'DRY RUN — ' : '';
  if (report.extracted.length) console.log(`${label}extracted from zip: ${report.extracted.join(', ')}`);
  for (const item of report.rebuilt) {
    console.log(`${label}rebuilt [${item.actions.join(' + ')}] ${item.name} (${item.reason})`);
  }
  if (report.upToDate.length) console.log(`${label}up to date: ${report.upToDate.length} skill(s)`);
  if (report.removedMarkdown.length) console.log(`${label}removed orphan markdown: ${report.removedMarkdown.join(', ')}`);

  if (report.errors.length) {
    console.error('\nErrors:');
    for (const err of report.errors) console.error(`  - ${err}`);
    process.exit(1);
  }
  console.log(
    `\nDone. rebuilt=${report.rebuilt.length} up-to-date=${report.upToDate.length} extracted=${report.extracted.length}${dryRun ? ' (dry run, nothing written)' : ''}`,
  );
}

main();