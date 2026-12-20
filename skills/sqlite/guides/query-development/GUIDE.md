# Query development

## Workflow
Establish expected grain and output. Use bound parameters for values and catalog-validated quoted identifiers. Use explicit JOIN predicates, correct outer-join filter placement and stable ORDER BY including tie-breakers; test fan-out before aggregating. Handle NULL with IS NULL, prefer NOT EXISTS over nullable NOT IN. CTEs, window functions, UPSERT and RETURNING require supported versions; do not assume RETURNING row ordering. Avoid SELECT * in application contracts. For profiling compare COUNT(*) vs COUNT(column), distinct counts, typeof and domain rules; aggregate without revealing raw sensitive values. Use date/time functions only with known storage formats. Test empty sets, duplicates, nulls, ties, tenant boundaries and transaction failure. For writes use transactions and explicit authorization. Read [SQL analyst source](../../references/upstream/sql-analyst/SOURCE.md), [profiling source](../../references/upstream/data-profiling/SOURCE.md), [D1 query patterns](../../references/upstream/cloudflare-d1-database/references/query-patterns.md); adapt cross-dialect examples rather than executing them as SQLite.

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
