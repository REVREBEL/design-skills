# Query optimization

## Workflow
Capture representative read-only SQL, bound values, data volume, version and baseline timings. Inspect EXPLAIN QUERY PLAN for SCAN, SEARCH, covering index usage, temporary B-trees, correlated subqueries and join order; plan text varies by version and is not a stable API. Full scans may be appropriate for small tables or broad predicates. Compare leading composite columns to equality/range predicates and ORDER BY, collation and expressions. Avoid wrapping indexed columns in functions unless matching expression indexes exist. Consider keyset pagination for large ordered result sets. Compare results before and after, measure read/write overhead and retain plan evidence. ANALYZE and PRAGMA optimize can modify planner statistics; use approved maintenance windows. Never blindly add/drop indexes based on names or one plan.
Read [performance](../../references/upstream/sqlite-ops/references/query-performance.md), [EQP triage](../../references/upstream/sqlite-ops/references/eqp-triage.md), [covering example](../../references/upstream/sqlite-ops/references/covering-index-worked-example.md).

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
