# Semantic governance

## Purpose
Make semantic preservation reviewable, with explicit ownership, evidence and exception handling.

## Review procedure
Identify project-specific mandatory rules and their authority. Establish which semantic contracts apply. For each behavior change, ask: what is the intended meaning; which anchor is used; who owns it; does a transformation alter it; is the change authorized; what tests prove the claim? Classify findings by demonstrated impact rather than rhetoric.

### Finding severity
- Blocker: confirmed unauthorized contract change, cross-environment routing, security violation or material invariant breach.
- Major: unclear ownership, unvalidated marker, risky mutation or missing evidence for important behavior.
- Minor: maintainability issue, inconsistent vocabulary or incomplete documentation without confirmed behavioral impact.

Report file/symbol references, reproducible evidence, expected versus actual behavior and proposed remediation. Separate verified findings from hypotheses. Do not automatically reject every architecture variation; project policy and actual impact govern acceptance.

## Exceptions
Record affected contract, rationale, alternatives, risk, compensating controls, tests, owner, approver, scope, expiration and rollback. Proposed exceptions are not approved exceptions. A project-specific mandate may require review even when the skill permits a pattern. Escalate conflicts to the authorized owner rather than silently overriding intent.

## Enforcement
Use focused invariant tests, runtime boundary validation, static dependency checks and CI gates where appropriate. Logs should identify violations without exposing secrets or private data. Treat untested critical requirements as unresolved rather than certified. Define rollback triggers in advance; do not perform rollback without appropriate authorization.

## Deliverable
Use [semantic audit](../../templates/semantic-audit.md), [governance exception](../../templates/governance-exception.md) and [ADR](../../templates/architecture-decision-record.md). The [original governance](../../references/original-sources/SEMANTIC_ANCHORING_GOVERNANCE.md) is a project-specific historical example, including its executive PDF pattern and approval rules.
