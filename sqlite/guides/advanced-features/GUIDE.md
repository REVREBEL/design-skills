# Advanced features

## Workflow
Probe actual version/build and hosting support. FTS5 requires virtual table support; choose tokenizer, external-content synchronization and rebuild strategy, test search syntax and ranking. JSON functions may accept textual JSON or SQLite JSONB at supported versions; validate with json_valid as appropriate and do not assume PostgreSQL-compatible JSONB or O(1) lookups. Use generated columns or matching expression indexes for frequently queried paths. R-Tree supports spatial/range lookup with precision constraints; verify exact predicates after candidate selection. Vector features generally require extensions or provider services, not assumed built-in. Disable arbitrary extension loading unless explicitly required and authorized; use trusted packages. Test fallback, storage, performance and maintenance behavior. Read [feature modules](../../references/upstream/sqlite-ops/references/feature-modules.md), [FTS](../../references/upstream/sqlite-best-practices/references/fts-usage.md), [JSONB](../../references/upstream/sqlite-best-practices/references/json-jsonb.md).

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
