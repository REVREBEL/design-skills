# Database inventory

## Outcome
Inventory report.

## Workflow
Confirm the authorized file or remote database ID, engine and version, environment, tenant, scope and timestamp. Identify attached databases separately; never substitute production. Record migrations, schema version and connection settings as distinct evidence.
1. Enumerate sqlite_schema and table_list where supported; classify tables, views, virtual/shadow tables, triggers and system objects. Include tables with no rows; do not treat absence of a visible catalog row as proof of absence.
2. Collect table_xinfo, ordered PK positions, types/affinities, default expressions, generated and hidden columns, STRICT and WITHOUT ROWID attributes. Preserve original DDL and normalized signatures separately.
3. Group foreign_key_list rows by id and seq; resolve target keys, nullability, cardinality and ON UPDATE/DELETE. Capture index_list and index_xinfo, uniqueness, origin, partial predicates, collations, expressions and key order. Inspect CHECK and named constraints in DDL using a parser or manual review, not a regex pretending to be a SQL parser.
4. Map views, triggers, migrations, ORM models, API contracts and tenant boundaries; distinguish declared dependencies from inferred ones. Count objects by category, record unsupported operations and reconcile environments.
5. Output an inventory with canonical identity, purpose, owner, source, evidence path, dependencies and unresolved questions. For changed or missing assets create findings with exact corrective actions and acceptance tests.
Use [schema inventory](../../templates/schema-inventory.md), [SQLite audit patterns](../../references/sqlite-d1-audit-patterns.md) and [audit criteria](../../references/database-audit-criteria.md).

## Completion
Report scope, evidence, limitations, findings, severity/confidence, actionable recommendations and acceptance criteria. Use PASS, FAIL, WARNING, NOT TESTED or NOT APPLICABLE for each applicable control.
