# SQL analysis

## Outcome
Query findings and verification plan.

## Workflow
Record SQLite-family dialect/version, expected result grain, filter scope, join cardinalities, null semantics and authorization. Review actual SQL and bound parameters (redacted); do not execute arbitrary supplied SQL on a live database.
1. Trace each CTE, join, filter and aggregation to business intent. Check outer-join predicates, fan-out, missing tenant filters, UNION versus UNION ALL, GROUP BY behavior, DISTINCT masking and NULL comparisons. Prefer explicit joins and descriptive aliases.
2. Construct small fixtures covering empty sets, duplicates, missing relations, ties, NULL values, boundary dates and numeric precision. Compare expected versus actual row counts and totals; use deterministic ordering and exact arithmetic where required.
3. For performance, use EXPLAIN QUERY PLAN on vetted read-only statements with representative parameters. Distinguish scans, searches, covering indexes, temporary B-trees and correlated subqueries; measure before recommending changes. Check composite index leading columns, collation and predicates. Do not interpret a plan as actual timing.
4. Report incorrect behavior separately from optimization candidates. Provide corrected query or conceptual change, test fixture and acceptance criteria. Preserve user semantics; avoid optimizing away required rows or altering business rules. See [referential integrity](../../references/referential-integrity-standard.md).

## Completion
Report scope, evidence, limitations, findings, severity/confidence, actionable recommendations and acceptance criteria. Use PASS, FAIL, WARNING, NOT TESTED or NOT APPLICABLE for each applicable control.

Use [report template](../../templates/sql-analysis-report.md).
