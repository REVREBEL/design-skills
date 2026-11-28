---
name: cloudflare-d1-database
description: Build, query, migrate, test, optimize, and troubleshoot Cloudflare D1 serverless SQLite databases. Use for D1 database creation and bindings, Wrangler migrations and commands, Workers queries, prepared statements, batch operations, schema design, indexes, SQL, JSON, foreign keys, local development, recovery, or D1 errors and performance problems.
---

# Cloudflare D1

Use this skill for D1 database work in Workers and related Cloudflare applications. Start by inspecting the existing application, Wrangler configuration, environments, migrations, and scripts; reuse an existing database and bindings when present. Create a database only when needed. D1 uses SQLite with Cloudflare-specific behavior and limits; consult current official documentation for version-sensitive details.

## Workflow

1. Identify the target database, binding, environment, existing schema, and whether the task concerns local or remote data. Check the project's Wrangler and runtime versions.
2. For a new database, create it with `wrangler d1 create`, configure the `d1_databases` binding using the returned ID, and generate binding types with `wrangler types` when appropriate. Local development normally uses local storage; configure preview resources according to the actual Workers or Pages environment.
3. Express schema changes as ordered Wrangler migrations, preserving prior applied migrations. Test locally, review data and foreign-key effects, then apply to the requested remote environment. Use current Cloudflare guidance for backups and recovery.
4. Use `env.DB.prepare(sql).bind(...).first()`, `.all()`, `.run()`, or `.raw()` according to the required result. Bind values; allowlist identifiers and dynamic ordering rather than interpolating user input.
5. Use `batch()` for related prepared statements requiring a single transaction or fewer round trips. A failed statement rolls the batch back. Check affected-row counts and business invariants explicitly; successful execution alone does not mean an UPDATE matched a row.
6. Test schema changes and relevant query paths locally, including invalid inputs, constraints, expected results, and failure cases. For performance, examine query plans and indexes, paginate large results, and check current service limits.
7. Report the specific changes and results. Consult official documentation for current compatibility, limits, pricing, and recovery syntax instead of relying on old version numbers in examples.

D1 enforces foreign keys. When migrations require deferred enforcement, use the documented `PRAGMA defer_foreign_keys` behavior within the appropriate transaction; do not assume `PRAGMA foreign_keys = OFF` disables enforcement. Avoid explicit `BEGIN`/`COMMIT` inside D1 migration execution. Preview IDs are not generic local database identifiers. Database IDs identify resources; authentication credentials are secrets.

## Reference library

Read only the material needed for the task. Both original guides have been retained as complementary, edited references; where examples conflict, prefer this workflow and current Cloudflare documentation.

- [D1 Worker guide](references/worker-guide.md): setup, binding configuration, migrations, Workers API, error handling, query performance, local development, optional Drizzle, and command examples.
- [Core SQL guide](references/core-sql-guide.md): CRUD, migrations, batching, query result shapes, parameterization, pagination, error handling, and performance.
- [Queries](references/queries.md): query construction and SQL examples.
- [Query patterns](references/query-patterns.md): prepared statements, return methods, batching, pagination, search, and performance patterns.
- [Migrations](references/migrations.md): schema evolution, migration strategies, and rollback considerations.
- [SQL statements](references/sql-statements.md): SQLite statement and schema patterns.
- [Foreign keys](references/foreign-keys.md): relationship modeling, constraints, and D1-specific migration behavior.
- [JSON functions](references/json-functions.md): JSON storage and SQL functions.
- [Testing](references/testing.md): local testing and query/migration test examples.
- [Best practices](references/best-practices.md): security, performance, development, backup, and recovery examples.

## Reusable templates

Adapt these examples to the project's schema and deployment environment; inspect shell scripts before running them.

- [Setup and migration script](assets/d1-setup-migration.sh).
- [Example relational schema](assets/schema-example.sql).
- [Worker query examples](assets/d1-worker-queries.ts).

## Official documentation

- [D1 documentation](https://developers.cloudflare.com/d1/)
- [Workers binding API](https://developers.cloudflare.com/d1/worker-api/)
- [Migrations](https://developers.cloudflare.com/d1/reference/migrations/)
- [Foreign keys](https://developers.cloudflare.com/d1/sql-api/foreign-keys/)
- [Local development](https://developers.cloudflare.com/d1/best-practices/local-development/)
- [Limits](https://developers.cloudflare.com/d1/platform/limits/)
- [Wrangler D1 commands](https://developers.cloudflare.com/workers/wrangler/commands/d1/)
