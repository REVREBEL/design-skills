# ORM integrations

## Workflow
Identify actual ORM/driver versions and deployed database schema. Treat schema declarations and generated types as contracts, not evidence of deployed constraints. Compare ORM table/column names, PK/FK/UNIQUE, defaults, nullability, storage modes and relation helpers to sqlite_schema and PRAGMAs. Relation declarations alone may not create physical FKs. Inspect generated migration SQL before applying; avoid automatic push to production. Check transaction/batch support on chosen driver, D1 binding vs local driver, prepared statements, query builder output and N+1/fan-out. Validate joins and types using fixtures and introspection; document schema drift and migration ledger. Read [Drizzle source](../../references/upstream/drizzle-orm-d1/SOURCE.md), [schema patterns](../../references/upstream/drizzle-orm-d1/references/schema-patterns.md), [migration workflow](../../references/upstream/drizzle-orm-d1/references/migration-workflow.md). Archived code examples have .txt suffixes and must be reviewed before adapting.

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
