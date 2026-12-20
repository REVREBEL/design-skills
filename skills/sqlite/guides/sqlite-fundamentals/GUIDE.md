# SQLite fundamentals

## Workflow
Determine SQLite version, compile options and host restrictions before selecting features. Distinguish local files, D1, libSQL and Durable Objects; a shared SQL dialect does not imply identical filesystem, transaction or PRAGMA support.
Inspect sqlite_version(), PRAGMA compile_options, journal_mode, foreign_keys, busy_timeout and page_size on the relevant connection. SQLite uses storage classes NULL, INTEGER, REAL, TEXT and BLOB with declared type affinity; STRICT tables enforce a narrower set of types. INTEGER PRIMARY KEY aliases rowid in ordinary rowid tables (exceptions apply); WITHOUT ROWID uses the declared primary key. AUTOINCREMENT is not required for ordinary generated integer keys and has overhead. Store money as integer minor units or another explicitly validated exact representation; timestamps need a consistent UTC/offset and unit contract.
Configure foreign_keys per connection before a transaction where supported; choose journal/synchronous settings from durability requirements rather than blanket tuning. Do not change production settings merely to inspect. Verify feature availability with a disposable database. Sources: [SQLite Ops](../../references/upstream/sqlite-ops/SOURCE.md), [best practices](../../references/upstream/sqlite-best-practices/SOURCE.md), [hosts](../../references/upstream/sqlite-ops/references/hosts.md).

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
