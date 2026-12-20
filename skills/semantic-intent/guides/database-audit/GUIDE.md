# Database audit

## Outcome
Deliver a findings report, not just a score or checklist. Identify semantic, structural and operational defects, evidence, affected objects, severity, corrective actions and acceptance tests. A database audit is read-only unless separately authorized.

## Route and preparation
1. Establish SQLite/D1/libSQL engine/version, database identity, tenant scope, environments, access permissions, business glossary, migration baseline and audit scope. Do not infer production from a connection name. Never silently substitute another environment.
2. Load [naming standard](../../references/database-semantic-naming-standard.md), [referential integrity](../../references/referential-integrity-standard.md), [audit criteria](../../references/database-audit-criteria.md), and the SQLite-family engine reference: [SQLite/D1](../../references/sqlite-d1-audit-patterns.md). Treat unsupported capabilities as NOT TESTED or NOT APPLICABLE with reasons.
3. Inventory actual catalog objects using [inventory](../../templates/schema-inventory.md). Compare migration definitions, ORM contracts, application queries and business vocabulary. Preserve raw definitions securely, redact sensitive values; never sample production rows by default.
4. Execute applicable read-only controls from the [checklist](../../templates/database-audit-checklist.md). Record exact catalog evidence, query/method, timestamp, environment, object identity and limitations. Bound expensive scans and obtain approval for production-impacting diagnostics. Do not run EXPLAIN ANALYZE on modifying statements; do not execute DDL/DML or change session/global settings merely to audit.
5. Evaluate canonical names by grammatical subject, not global singular/plural replacement. Compare physical index ownership and ordered keys, not apparent names. Separately inspect FOREIGN KEY, REFERENCES, CONSTRAINT and INDEXES. Use [naming matrix](../../templates/naming-compliance-matrix.md).
6. Verify data quality with aggregate counts or approved redacted samples, compare expected cardinality and tenant isolation, and record missing access rather than guessing. For multiple environments use [drift report](../../templates/schema-drift-report.md); distinguish authorized differences from unintended drift.
7. Assign control status and severity independently. Consolidate repeated symptoms into root-cause findings without losing object-level evidence. Every FAIL or material WARNING gets a finding ID, precise recommendation and verification procedure. Use [finding template](../../templates/database-finding.md).
8. Produce the [audit report](../../templates/database-audit-report.md) with prioritized [remediation plan](../../templates/database-remediation-plan.md). Include exact proposed object names where known; preserve data, constraints, index expressions, predicates, ordering, dependencies and availability. Never claim a proposed correction has been implemented.

## Completion
All in-scope control IDs have a status and evidence or a reason for missing evidence. Distinguish observed facts, inferred intent and proposed policy. Report unresolved naming ambiguities instead of inventing canonical names. Provide actionable remediation with owner role, dependencies, migration/rollback strategy and acceptance criteria. A naming-only request may use just NAM controls, but must not be called a comprehensive database audit.

## Investigation routing
Use [database inventory](../database-inventory/GUIDE.md), [data profiling](../data-profiling/GUIDE.md), [SQL analysis](../sql-analysis/GUIDE.md) and [database forensics](../database-forensics/GUIDE.md) when evidence requires them. For other database engines route to a dedicated skill rather than applying SQLite procedures.
