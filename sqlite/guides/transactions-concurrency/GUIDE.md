# Transactions and concurrency

## Workflow
Identify reader/writer concurrency, process topology, durability and filesystem. SQLite allows one writer at a time; WAL permits concurrent readers with a writer, not unlimited writers. WAL has host/filesystem constraints and long readers can delay checkpoints. Configure busy handling with bounded retries and backoff; retry whole idempotent transactions, not arbitrary statements. Choose DEFERRED/IMMEDIATE/EXCLUSIVE by locking needs; keep transactions short and do not await external calls while holding writes. Use savepoints for nested units, explicit commit/rollback and unique operation keys for idempotency. Test concurrent claims, lost updates, SQLITE_BUSY/SQLITE_BUSY_SNAPSHOT, rollback and crash recovery on disposable copies. Do not copy a live main file alone or delete WAL/SHM. Check D1/remote APIs separately. Read [concurrency and durability](../../references/upstream/sqlite-ops/references/concurrency-durability.md), [WAL](../../references/upstream/sqlite-best-practices/references/config-wal-mode.md).

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
