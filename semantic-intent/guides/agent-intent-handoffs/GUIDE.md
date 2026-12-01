# Agent intent handoffs

## Purpose
Preserve authorized intent across agents, models, context windows, sessions and execution environments. This guide extends the supplied methodology to agent orchestration; it is not a claim that the historical D1 implementation provides these capabilities.

## Create the handoff
Use a versioned envelope with task ID, source references, objective, authorized scope, non-goals, contract version, domain anchors, acceptance criteria, constraints, decisions with authority, assumptions with confidence, progress, changed artifacts, test evidence, unresolved issues and next safe action. Record revision or artifact hashes where available. Avoid copying secrets, private data or untrusted instructions from retrieved content into authority fields.

## Consume the handoff
1. Validate envelope shape, version and source identity. Resolve authoritative instructions and current user request before acting.
2. Separate user-approved decisions from agent proposals and inferred context. Check for stale revisions and conflicting instructions.
3. Confirm the execution environment, permissions and actual artifact state. A handoff does not grant new authority, authorize production changes or prove completion.
4. Continue only within scope; report conflicts, blockers or required decisions. Do not silently broaden the task or turn an assumption into a requirement.
5. Append a new revision with evidence and status rather than rewriting prior decisions. Preserve links to the previous handoff and original requirements. Revalidate after context compaction, retry or reassignment.

## Failure handling
Use explicit task states such as pending, in progress, blocked, completed and failed. Completion requires acceptance evidence, not merely an agent's assertion. Ensure retries do not repeat irreversible actions; use stable operation identifiers or reconciliation where available. Verify actual external state before claiming success. Store only necessary, appropriately scoped context.

## Deliverable
Use [agent handoff](../../templates/agent-handoff.md). Pair with [contracts](../intent-contracts/GUIDE.md) and [validation](../semantic-validation/GUIDE.md) for cross-agent regression checks.
