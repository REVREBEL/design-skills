# Database forensics

## Outcome
Forensic findings report.

## Workflow
Define lawful authorized scope, incident question, acquisition method, case ID, custodian, timestamps and privacy limits. Do not open original evidence with a tool that could modify it. Coordinate consistent acquisition with the owner: main file plus WAL and SHM when present, or a documented consistent snapshot. A logical backup is not a substitute for physical forensic evidence.
1. Record file size, source path, capture time, hashes and chain of custody; preserve originals read-only and investigate isolated verified copies. Do not checkpoint, VACUUM, repair or run migrations on original evidence. Document gaps and collection method limitations.
2. Inspect the SQLite header, page size, page types, schema, freelist and WAL metadata using vetted tools. Validate frame checksums, salts, page numbers and commit boundaries before interpreting WAL. Deleted-record remnants may be partial, stale, overwritten or unavailable; never assert recovery completeness.
3. Correlate catalog changes, migrations, application logs and timestamps. Decode timestamps only with source-specific epoch/units/timezone evidence. Differentiate physical remnants from current committed logical rows; corroborate entity IDs and context.
4. Investigate corruption on copies; report observed integrity failures, tool version, error output, offset/page and reproducibility. Recovery recommendations must preserve originals and require separate approval.
5. Deliver timeline, evidence manifest, verified facts, hypotheses, alternative explanations, severity, corrective recommendations and verification steps. Redact personal data and secrets. Do not claim attribution from a timestamp or artifact alone.
Use [forensic evidence template](../../templates/forensic-evidence.md).

## Completion
Report scope, evidence, limitations, findings, severity/confidence, actionable recommendations and acceptance criteria. Use PASS, FAIL, WARNING, NOT TESTED or NOT APPLICABLE for each applicable control.
