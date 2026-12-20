# Database operations

## Workflow
Establish service objectives, retention, growth and approved maintenance windows. Capture page count/size, freelist, journal mode, busy errors, transaction duration, WAL growth and representative query latency. Interpret metrics against workload, not universal thresholds. Use SQLite backup API or approved consistent snapshot; never copy only the main file while active WAL writes may exist. Verify restore on isolated target and run integrity and business checks. quick_check is faster but less comprehensive than integrity_check; foreign_key_check is separate. VACUUM, checkpoints, ANALYZE and optimize may write/lock and require authorization. Avoid operating on forensic originals. Plan storage headroom, crash recovery, retention, archive and deletion; validate recovery objectives with dated evidence. Read [operations](../../references/upstream/sqlite-ops/references/operations.md), [testing](../../references/upstream/sqlite-ops/references/testing.md).

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
