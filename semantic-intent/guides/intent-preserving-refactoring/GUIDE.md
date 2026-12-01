# Intent-preserving refactoring

## Purpose
Improve implementation while maintaining authorized external behavior and semantic invariants.

## Baseline
Read project instructions and relevant source. Record current behavior, documented requirements, known defects and consumers. Do not treat every observed bug as a requirement: separate desired behavior from incidental legacy behavior. Capture characterization tests, representative fixtures, API shapes, persistent data and error behavior. Record current contract versions and unresolved ambiguities.

## Plan and execute
1. Establish explicit scope and acceptance criteria. Separate behavior fixes from structural moves so reviewers can identify semantic changes.
2. Identify ownership violations, coupling and hidden overrides. Choose a small seam for extraction; use adapters to preserve the external contract.
3. Move pure domain logic first where helpful, then introduce ports, application coordination and adapters incrementally. Keep a composition root when dependency injection adds value.
4. Preserve environment routing, identity, authorization, transaction semantics, idempotency, ordering and error contracts where applicable. Never silently fall back to a different environment.
5. Keep cache identity and invalidation consistent with authorization and contract scope. Introduce migration compatibility for persisted state and old consumers.
6. At each increment run focused and integration tests; compare old/new semantic outputs, not merely byte equality. Record baseline failures separately.
7. Roll back or stop the affected change if an invariant fails. Obtain authorization before destructive operations or breaking contract changes.

## Example: monolithic MCP server
The historical D1 plan moves a single TypeScript entry point into domain services, use cases, HTTP adapters, MCP routing and a composition root. Retain that as an example, not a required directory scheme or time estimate. Keep MCP tool names, parameters and authorized environment selection compatible until explicit migration. Validate tool inputs at runtime and return clear errors. Do not equate documented planned tools with implemented capabilities.

## Deliverable
Provide a baseline, phased changes, contract-impact table, test evidence, residual risks and rollback criteria. Use [regression checklist](../../templates/regression-checklist.md) and [historical refactoring plan](../../references/original-sources/D1_MCP_REFACTORING_PLAN.md).
