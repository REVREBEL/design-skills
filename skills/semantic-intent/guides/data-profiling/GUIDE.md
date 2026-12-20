# Data profiling

## Outcome
Profile and actionable findings.

## Workflow
Establish grain, business keys, expected population, privacy rules, freshness objectives and analysis window before sampling. Prefer bounded aggregate queries to row exports. Label full-population, sampled and estimated metrics separately.
1. Record row/column counts, actual storage classes (typeof), null and blank counts, distinct counts, duplicate business keys and key uniqueness. Report denominator and empty-table handling. Avoid equating NULL, empty string and zero.
2. For numeric fields check ranges, precision, negative/zero values, distribution, quantiles where supported and outliers using a documented method. For categorical/text fields inspect approved category counts, lengths, normalization, whitespace, unexpected states and cardinality without exposing sensitive values.
3. For dates check representation, timezone, parse failures, temporal coverage, gaps and freshness relative to source SLAs. For booleans check permitted representations and unknowns. Do not silently coerce invalid values.
4. Identify candidate join paths using declared keys and data evidence; test match coverage, cardinality, duplicate amplification, orphan records and cross-tenant relationships. Correlation is not proof of causation or a declared FK.
5. Compare distributions across environments or time windows only when grain and collection conditions align. Separate anomalies from confirmed business-rule violations. Record method, coverage, query, evidence timestamp and confidence.
6. Deliver per-table profile, prioritized findings, proposed validation/repair rules and acceptance criteria. Never delete or deduplicate records without approved business keys and remediation authorization.
Use [audit criteria](../../references/database-audit-criteria.md) and [findings](../../templates/database-finding.md).

## Completion
Report scope, evidence, limitations, findings, severity/confidence, actionable recommendations and acceptance criteria. Use PASS, FAIL, WARNING, NOT TESTED or NOT APPLICABLE for each applicable control.

Use [report template](../../templates/data-profile-report.md).
