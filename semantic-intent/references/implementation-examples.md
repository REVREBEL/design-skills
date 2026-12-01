# Implementation examples

These illustrative adaptations are not extracted or tested production source code.

## Document type versus processing tier
A validated discriminant `documentType: "executive-brief" | "full-report"` drives formatting. Independently configure `analysisDepth`. A legacy title heuristic may propose a type but must expose uncertainty and be validated before downstream use. Test that changing depth does not change type.

## Explicit environment routing
Parse the environment against a closed set; resolve a permitted database identifier for that environment; fail on missing configuration. Return the environment and database identity with the result. Include account, database, tenant/authorization scope and relevant options in a cache key; omit or redact sensitive sample data. Never fall back from development to production or vice versa.

## Runtime request validation
Validate MCP input at the presentation boundary with the installed runtime schema validator; translate to a typed request only after validation. Enforce authorization separately from schema validation. Use least-privilege credentials and parameterized values for SQL. For dynamic SQL identifiers, use a validated allowlist and dialect-appropriate quoting rather than interpolating arbitrary text.

## Database observation versus interpretation
Inspect actual constraints and index metadata (SQLite PRAGMA facilities where supported). Treat declared foreign keys as observed relationships; infer cardinality only after checking uniqueness and nullability. Flag a missing suitable child-key index as a candidate optimization, and evaluate workload, write overhead and query plans before recommending production changes. Avoid parsing arbitrary DDL with fragile regular expressions where reliable metadata APIs are available.

## Immutability
For plain owned data, build validated snapshots with defensive copies of nested collections. Test that subsequent input mutation cannot affect the snapshot. Prefer immutable representations for mutable built-ins such as dates. Enforce contracts on every untrusted serialization boundary.

## Handoff example
A task to refactor a booking workflow has an approved policy invariant and an independent implementation strategy. The handoff must carry the policy source, scope, contract version and tests. A new agent may replace an adapter but cannot change the policy without authorization. This is a generalized extension, not part of the supplied D1 implementation.

Source examples: [governance](original-sources/SEMANTIC_ANCHORING_GOVERNANCE.md), [architecture](original-sources/ARCHITECTURE.md), [interview guide](original-sources/PROJECT_INTERVIEW_GUIDE.md).
