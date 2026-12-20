# Cloudflare D1

## Workflow
Confirm account, database binding, database ID, environment and explicit local/remote selection; never fall back to production. Review current provider docs for SQL/PRAGMA support, quotas, batch and transaction semantics, read replicas/Sessions consistency, recovery and CLI flags. Do not assume filesystem access, WAL tuning, extensions or local backup APIs exist on D1. Use bound statements and appropriate batch operations, inspect results/errors and validate target identity. For migrations verify generated SQL and ledger, use test environment first, and confirm provider recovery options. Measure rows read/written and latency using available metadata; avoid unbounded scans. Use read-only authorized access for audits, record unsupported checks as NOT TESTED. Read [D1 edge](../../references/upstream/sqlite-ops/references/d1-edge.md), [production patterns](../../references/upstream/sqlite-ops/references/d1-production-patterns.md), [D1 source](../../references/upstream/cloudflare-d1-database/SOURCE.md), [D1 API](../../references/upstream/d1/api.md).

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
