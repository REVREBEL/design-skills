# Indexes and constraints

## Workflow
Use sqlite_schema plus table_xinfo, foreign_key_list grouped by id/seq, index_list and index_xinfo. Check parent candidate key uniqueness/collation, composite order, nullable child semantics, and ON UPDATE/DELETE against business lifecycle. A child index is generally useful but not an integrity prerequisite; test access paths and workload. Evaluate uniqueness, leading key order, collations, partial predicates, expression indexes, sort order and covering columns. Identify redundant candidates only after checking constraint ownership and workload. Never drop SQLite autoindexes directly. A constraint name is not proof of enforcement; review connection foreign_keys and verified behavior. For index renaming, SQLite requires an equivalent create/drop migration; test on copies and preserve the original definition. Use [referential integrity](../../references/referential-integrity-standard.md), [naming](../../references/database-semantic-naming-standard.md) and [index rules](../../references/upstream/sqlite-best-practices/references/query-indexes.md).

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
