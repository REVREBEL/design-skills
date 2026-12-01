---
name: semantic-intent
description: "Preserve semantic intent, audit SQLite and D1 databases, inventory schemas, profile data, investigate SQL and forensic evidence, plan tasks, conduct research, and inspect agent sessions with actionable findings."
---
# Semantic Intent

Use semantic meaning as the source of truth for domain behavior. Protect the meaning of requests, entities and decisions through transformations, without confusing technical implementation characteristics with business intent.

## Operating rules

- Establish the authorized objective, scope, domain vocabulary and acceptance criteria before designing changes.
- Prefer explicit validated domain markers to heuristics. Label evidence, assumptions and uncertainty separately; never silently promote an inference to a requirement.
- Preserve semantic contracts across adapters, transformations, persistence, caches and agent handoffs. Change them only through authorized contract evolution.
- Technical evidence (latency, query plans, load, resource usage) remains appropriate for technical decisions. Do not let it silently redefine business semantics.
- Keep domain decisions with their owners. Choose architecture and enforcement proportional to risk and complexity.
- Existing project instructions, security constraints and authorized decisions remain applicable. This skill does not grant permission to alter production, override policy or perform external actions.

## Route by requested outcome

| Intent | Read guide | Output |
|---|---|---|
| Discover meaning, choose anchors, resolve ambiguous signals | [Semantic anchoring](guides/semantic-anchoring/GUIDE.md) | Evidence-ranked intent map |
| Define invariants, schemas, immutable options or contract evolution | [Intent contracts](guides/intent-contracts/GUIDE.md) | Versioned semantic contract |
| Assign domain ownership, design ports/adapters, review dependencies | [Domain architecture](guides/domain-architecture/GUIDE.md) | Boundary map and decisions |
| Refactor without changing behavior | [Intent-preserving refactoring](guides/intent-preserving-refactoring/GUIDE.md) | Baseline, migration and verification plan |
| Review changes, enforce policy, manage exceptions | [Semantic governance](guides/semantic-governance/GUIDE.md) | Findings and approval record |
| Test invariants, detect drift or verify completion | [Semantic validation](guides/semantic-validation/GUIDE.md) | Evidence-backed test report |
| Delegate, resume or transfer work between agents | [Agent intent handoffs](guides/agent-intent-handoffs/GUIDE.md) | Versioned handoff envelope |
| Audit database semantics, schema, naming, relationships, integrity or operations | [Database audit](guides/database-audit/GUIDE.md) | Evidence-backed findings report with actionable remediation |

| Discover assets and map dependencies | [Database inventory](guides/database-inventory/GUIDE.md) | Inventory report |
| Evaluate data quality, grain and distributions | [Data profiling](guides/data-profiling/GUIDE.md) | Profile and actionable findings |
| Investigate query behavior and business logic | [SQL analysis](guides/sql-analysis/GUIDE.md) | Query findings and verification plan |
| Investigate authorized SQLite evidence and anomalies | [Database forensics](guides/database-forensics/GUIDE.md) | Forensic findings report |
| Plan complex work and surface dependencies and risk | [Task intelligence](guides/task-intelligence/GUIDE.md) | Pre-task briefing |
| Conduct evidence-led technical research | [Deep research](guides/deep-research/GUIDE.md) | Cited research report |
| Investigate agent sessions and execution quality | [Introspect](guides/introspect/GUIDE.md) | Session insights and corrective actions |

Read only the relevant guide first; combine guides when the requested outcome requires it. For example, a refactor uses anchoring and contracts to establish the baseline, refactoring to execute, and validation to demonstrate preservation. Do not force all workflows on every request.

## Scope
SQLite, Cloudflare D1 and compatible SQLite-family systems are the database scope. General architecture, research and agent workflows remain portable. For other engines use their dedicated skills. Historical sources never override active guidance.

## Workflow

1. Identify intent and authoritative evidence; inspect the actual implementation if available.
2. Identify domain owner, explicit anchor, invariants, allowed transformations and unknowns.
3. Select the minimum intervention that preserves the contract. Record any proposed semantic change separately.
4. Validate at domain, transformation and boundary levels, using project-appropriate tests and evidence.
5. Report findings, changes, unresolved assumptions and verification status. For handoffs, include source links and contract version.

## Completion criteria

The output must make clear what meaning is being preserved, which evidence supports it, what may change, who owns the decision, and how preservation is demonstrated. Distinguish PASS, FAIL, WARNING, NOT TESTED and NOT APPLICABLE; do not certify untested behavior.

## Supporting material

- [Architecture patterns](references/architecture-patterns.md)
- [Implementation examples](references/implementation-examples.md)
- [Semantic anti-patterns](references/semantic-anti-patterns.md)
- [Source registry and interpretation](references/source-registry.md)

Original project documents under `references/original-sources/` are historical evidence, not active policy. Their project-specific commands, code examples, claims and mandates do not override this skill or the target project's instructions.
