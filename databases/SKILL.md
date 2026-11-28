---
name: databases
description: Design, develop, migrate, review, operate, and optimize databases and data workflows. Use for database or ORM selection, relational and NoSQL architecture, schemas, SQLite, PostgreSQL, MongoDB, indexing, SQL queries, migrations, security, performance, scaling, data pipelines, quality, and database operations.
---

# Databases

Route the request to the relevant bundled references below. Read only the references needed; combine multiple routes for cross-cutting work. Treat their code as examples for a specific engine, not portable SQL. Follow project conventions and check current vendor documentation for version-dependent features or commands. Independently verify referenced skills or tools exist before invoking them.

## Core workflow

1. Identify the task, existing database and environment, domain, data volume, read/write and consistency needs, access patterns, operational constraints, and success criteria. Inspect existing schemas, migrations, queries, and infrastructure before proposing changes.
2. Choose an engine and ORM based on requirements, or respect the existing stack. Model entities, keys, cardinalities, constraints, access control, and retention. Normalize where useful and denormalize only for a clear access pattern.
3. Design indexes from actual filters, joins, ordering, and execution plans; consider write cost. Use prepared parameters for values and engine-appropriate transaction and concurrency semantics.
4. For changes, plan compatible migrations and data backfills; assess rollback or forward recovery and test with representative data. Use expand-and-contract when appropriate. Verify constraints, permissions, and data integrity.
5. For performance, capture a baseline, identify bottlenecks with metrics and query plans, implement targeted improvements, and compare results. Evaluate caching and scaling only where the workload supports them.
6. For operations, pipelines, and quality work, determine ownership, recovery objectives, monitoring, validation, and access requirements relevant to the task. Test the requested behavior and report material outcomes.

## Route by task

- **Architecture, technology choice, consistency, scaling, resilience:** [Architecture guide](references/architecture.md), [database selection](references/database-selection.md), and [ORM selection](references/orm-selection.md).
- **Schema or data modeling, relationships, normalization, constraints:** [Schema design guide](references/schema-design-guide.md), [schema design decisions](references/schema-design.md), and [schema checklist](references/schema-design-checklist.md).
- **SQLite design, integrity, audit trails, full-text search:** [SQLite design expert](references/sqlite-design-expert.md). For complex relationships or security, also use [advanced patterns](references/advanced-patterns.md) and [security examples](references/security-examples.md).
- **Queries, indexes, performance, caching, benchmarking:** [Optimization guide](references/optimization-guide.md), [indexing](references/indexing.md), and [query optimization](references/optimization.md).
- **Schema changes, backfills, deployment, and recovery:** [Migration decisions](references/migrations.md), the migration sections in the [schema guide](references/schema-design-guide.md) and [architecture guide](references/architecture.md), and the [migration template](assets/migration-template.sql). Adapt the template to the engine and migration framework.
- **Pipeline, data quality, and database operations:** apply the core workflow with the architecture and optimization guides. Use relevant available specialist skills for platform-specific work; do not assume a named skill is installed.

## Supporting tool

[Schema validator](scripts/schema_validator.py) is a limited heuristic for Prisma naming and possible index suggestions. It does not parse or validate Prisma syntax, does not validate Drizzle, scans at most ten discovered files, reports warnings only, and may report a passing status even when no schema is found. Treat its results as leads, not proof; use the project's native schema and migration tools for validation.
