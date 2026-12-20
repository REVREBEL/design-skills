# Semantic regression checklist
- Contract / revision / environment:
- [ ] Baseline and approved behavior identified.
- [ ] Valid explicit anchors preserved.
- [ ] Missing and invalid anchors handled.
- [ ] Conflicting technical signals do not alter domain meaning.
- [ ] Allowed transformations preserve invariants.
- [ ] Nested mutation and serialization boundaries tested.
- [ ] Identity, environment, authorization and cache scope tested.
- [ ] Failure, retry and stale-version behavior tested.
- [ ] Compatibility and approved changes tested separately.
- [ ] Integration / consumer-facing behavior tested where relevant.

| Check | Command or evidence | Expected | Actual | Status |
|---|---|---|---|---|
| | | | | | |

Statuses: PASS, FAIL, WARNING, NOT TESTED, NOT APPLICABLE. Required untested checks cannot certify completion.
