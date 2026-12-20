# Semantic validation

## Purpose
Prove that meaning and invariants survive processing, not just that data parses or tests execute.

## Test design
Map every critical invariant to an observable assertion and fixture. Use domain unit tests for decisions; boundary tests for runtime parsing and authorization; adapter contract tests for mapping and error behavior; integration tests for complete transformations; end-to-end tests for consumer-visible behavior. Use property-based or metamorphic tests where appropriate: varying incidental inputs should not change semantic decisions; equivalent representations should produce equivalent meaning. Test approved semantic changes separately.

## Negative cases
Include missing, contradictory and invalid anchors; nested mutation; repeated transforms; serialization round-trips; cache isolation by environment and authorization; missing credentials; unsupported states; wrong context; partial failure; stale versions; and unauthorized scope change. Exercise both positive and negative examples. A foreign key column appearing anywhere in an index does not prove the index is suitable; account for composite ordering, partial predicates and actual query requirements before making recommendations.

## Drift detection
Capture a versioned baseline of approved contracts, representative fixtures and expected outcomes. Compare new results to the baseline; distinguish semantic differences from formatting, timestamps or other explicitly permitted variation. Do not normalize away meaningful differences. Record evidence and investigate drift before updating the baseline. Monitor only within the authorized scope.

## Reporting
Use PASS for executed successful checks, FAIL for demonstrated violations, WARNING for nonblocking uncertainty or risk, NOT TESTED when evidence or capability is missing, and NOT APPLICABLE when outside scope. Record exact test command, environment, revision, expected/actual result and artifact location. A passing unit suite does not establish production readiness; use risk-based coverage and report missing integration evidence. CI must fail on required failed or untested checks unless policy explicitly permits an exception.

## Deliverable
Use [regression checklist](../../templates/regression-checklist.md) and [semantic audit](../../templates/semantic-audit.md). Historical test counts in the reference project are not validation of the current target.
