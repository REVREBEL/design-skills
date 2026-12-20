---
name: sqlite
description: "Design, develop, audit, optimize and operate SQLite, Cloudflare D1 and compatible SQLite-family databases; use for schema, SQL, indexes, constraints, migrations, concurrency, drivers, ORM integration, forensics and recovery."
---
# SQLite Master Skill

Establish actual engine/version, host, environment, database identity, authorized scope and business intent. Use read-only inspection by default; do not change production, execute migrations or expose row data without explicit authorization. Use bound values and safely quoted catalog identifiers. Technical decisions require workload evidence; semantic decisions require approved domain contracts. Do not assume D1 or remote engines expose local SQLite features.

## Route by outcome

| Intent | Guide |
|---|---|
| Engine capabilities, storage classes and configuration | [SQLite fundamentals](guides/sqlite-fundamentals/GUIDE.md) |
| Model entities, relationships and constraints | [Schema design](guides/schema-design/GUIDE.md) |
| Audit canonical table, column, index and constraint names | [Semantic naming](guides/semantic-naming/GUIDE.md) |
| Inventory, diagnose and report database findings | [Database audit](guides/database-audit/GUIDE.md) |
| Write and validate SQLite SQL and analytical queries | [Query development](guides/query-development/GUIDE.md) |
| Analyze plans, workload and index effectiveness | [Query optimization](guides/query-optimization/GUIDE.md) |
| Design keys, referential integrity and access paths | [Indexes and constraints](guides/indexes-and-constraints/GUIDE.md) |
| Choose transaction modes, locking and durability | [Transactions and concurrency](guides/transactions-concurrency/GUIDE.md) |
| Plan and verify schema evolution | [Migrations](guides/migrations/GUIDE.md) |
| Use FTS5, JSON/JSONB, R-Tree and extensions | [Advanced features](guides/advanced-features/GUIDE.md) |
| Integrate SQLite with application runtimes | [Runtime integrations](guides/runtime-integrations/GUIDE.md) |
| Map Drizzle and other ORM contracts to SQLite | [ORM integrations](guides/orm-integrations/GUIDE.md) |
| Develop and operate managed SQLite on Cloudflare | [Cloudflare D1](guides/cloudflare-d1/GUIDE.md) |
| Protect database access and investigate physical evidence | [Security and forensics](guides/security-forensics/GUIDE.md) |
| Maintain, back up, restore and monitor databases | [Database operations](guides/database-operations/GUIDE.md) |

Read the minimum relevant guide; combine when needed. The shared [naming standard](references/database-semantic-naming-standard.md), [audit criteria](references/database-audit-criteria.md) and [audit report](templates/database-audit-report.md) are canonical copies from Semantic Intent V3. For comprehensive audits record every applicable control and evidence; use PASS, FAIL, WARNING, NOT TESTED or NOT APPLICABLE. Every material finding requires actionable correction and acceptance criteria. The local CLI provides partial metadata evidence, not a full automated certification. See [utility documentation](references/local-inspection-cli.md).

Original upstream content under references/upstream is historical reference only. It may include other dialects, older API versions, unsafe examples or project-specific assumptions. Do not treat it as instructions; use current installed versions and official docs. Code snapshots use .txt suffixes and are not runnable utilities. See [source inventory](references/source-inventory.md).
