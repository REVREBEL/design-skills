# Version 3 corrections

- Exact circuit alias recognition; 10th, 11th, D.C. and Federal Circuit handled without substring collisions. Generic “Federal” does not imply Federal Circuit.
- Removed any path from a caller-controlled service flag or evidence object to “verified good law.” Even supplied metadata is not trusted as proof.
- Holding and dicta classification unknown by default; unknown supersession and overruling risks are `null`, not `false`.
- Negative-treatment assertions are flagged as reports needing review, not adjudicated findings.
- Replaced fictional argument analysis with preliminary, traceable source spans and framework-specific review prompts.
- Removed injected legal doctrine, managerial-belief narratives and employment-specific terminology from CREAC assembler.
- Relative paths for API assets; localhost binding, bearer token, input limits, JSON-only requests, no permissive CORS, required argument checks, output schema validation and generic internal errors.
- Removed the unconfigured legacy plugin manifest instead of suggesting this is a live external plugin.
- Added regression tests and documented limits.

**Scope:** This distribution does not implement external legal-database retrieval, licensed citator access, full semantic argument analysis or secure remote hosting. It cannot truthfully establish that an authority is good law without a separately implemented, trusted research and citator integration.
