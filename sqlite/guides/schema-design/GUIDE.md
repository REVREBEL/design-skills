# Schema design

## Workflow
Start with business grain, domain vocabulary, stable identifiers and lifecycle. Normalize repeating facts; denormalize only with documented synchronization invariants. Classify global vs tenant-scoped entities. Select declared types/affinity, nullability, defaults, CHECK, UNIQUE and FK constraints intentionally. CHECK expressions accepting NULL need explicit NOT NULL where required; SQLite ordinary rowid-table non-integer primary keys can allow NULL under legacy rules. For composite keys preserve order and parent uniqueness/collation. Use STRICT or WITHOUT ROWID only after checking compatibility and access patterns. Map many-to-many relations with unique pair and role-aware FKs; test optionality, duplicate keys, tenant isolation and deletes. Inventory existing schema before changes. Provide DDL, dependency diagram, migration plan and positive/negative fixtures; do not apply DDL without authorization.
Read [schema design](../../references/upstream/sqlite-ops/references/schema-design.md), [schema patterns](../../references/upstream/sqlite-ops/references/schema-patterns.md), [naming standard](../../references/database-semantic-naming-standard.md).

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
