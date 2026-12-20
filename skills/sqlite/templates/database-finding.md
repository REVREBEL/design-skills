# Finding record

- Finding ID / control IDs / severity / status:
- Environment / object identity / owner:
- Expected contract or naming rule and source:
- Actual observed definition or behavior:
- Evidence (query, catalog result, file/line, timestamp, redacted output):
- Impact and affected dependencies:
- Root cause (confirmed or hypothesis):
- Actionable correction (exact old/new names or intended constraint/index definition, ordered steps):
- Data preservation, migration and rollback considerations:
- Owner role, dependencies and required approvals:
- Acceptance criteria (specific post-change evidence and regression tests):
- Limitations and confidence:

## Illustrative naming finding (not a live database observation)
DB-NAM-03: `idx_amenity_feature_tenant_sort` on `amenities_features` changes the canonical table subject. Recommend `idx_amenities_features_tenant_sort` after confirming suffix semantics and collision-free identity. Capture original index definition, preserve ordered columns, uniqueness, collation and predicate; use supported rename or approved recreate migration. Verify catalog name, equivalent definition, dependencies and representative plans. Severity normally P2 unless stronger impact is demonstrated.
