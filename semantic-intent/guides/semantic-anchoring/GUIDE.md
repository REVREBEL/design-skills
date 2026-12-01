# Semantic anchoring

## Purpose
Select an observable semantic anchor for a behavioral decision. The anchor represents the business or user meaning, not a convenient implementation proxy.

## Procedure
1. State the decision in domain language: e.g., which document type is requested, which environment is authorized, which rate plan is selected.
2. Identify the decision owner and authoritative evidence. Rank evidence: explicit authorized user intent; validated domain contracts; authoritative metadata; contextual labels; inferred intent. This ranking is contextual, not a way to override security policy or valid existing contracts.
3. Record each candidate anchor, its source, validity, confidence, scope and owner. Distinguish direct observation (a foreign key exists) from interpretation (the relationship represents ownership).
4. Resolve conflicts by checking authority, recency, contract version and scope. Do not silently choose an ambiguous signal for a consequential decision. If necessary, ask for clarification or return a conditional analysis.
5. Normalize input once at the appropriate boundary and propagate a typed marker. Reject unknown values where a contract requires explicit selection; do not silently default production or change meaning.
6. Test contradictory incidental properties, missing markers, malformed inputs and repeated transformations.

## Example: document differentiation
A brief and a detailed report can share analysis depth. Using depth to choose document format conflates separate decisions. The original governance uses title text to distinguish an executive brief; this can be useful when no explicit type exists, but a title containing “brief” is not definitive. Prefer a validated document type, such as `executive-brief`, with an explicit legacy classification step when necessary. Preserve the type through all transformations. Keep analysis depth independently configurable.

## Example: database environments
A validated `development`, `staging` or `production` identifier determines authorized environment routing. A failed connection or missing credential must not trigger fallback to a different environment. Record the actual database identity and reject mismatches.

## Deliverable
Use [intent map](../../templates/intent-map.md). Include competing interpretations and what evidence would resolve them. See [examples](../../references/implementation-examples.md) and the historical [governance](../../references/original-sources/SEMANTIC_ANCHORING_GOVERNANCE.md).
