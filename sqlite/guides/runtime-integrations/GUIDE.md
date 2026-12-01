# Runtime integrations

## Workflow
Confirm driver, runtime version, supported engine build and sync/async behavior. Node node:sqlite, better-sqlite3, sqlite3, Bun bun:sqlite, Python sqlite3/aiosqlite, Rust rusqlite and Expo expose different APIs and transaction wrappers. Use prepared/bound statements, explicit close/disposal, per-connection configuration and structured errors. Avoid blocking UI/event loop with large synchronous workloads; serialize writers when appropriate. Never share connection objects across threads unless the driver explicitly supports it. Check integer precision, BLOB handling, date conversion and row mapping. For remote libSQL/Turso distinguish transport, consistency and transaction APIs. Test rollback, constraint failure, busy handling, migration compatibility and connection lifecycle. Read [Bun source](../../references/upstream/bun-sqlite/SOURCE.md), [async patterns](../../references/upstream/sqlite-ops/references/async-patterns.md), [hosts](../../references/upstream/sqlite-ops/references/hosts.md).

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
