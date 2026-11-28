# Source acquisition and coverage

Source discovery is the **first executable prompt**, not a topic report.

## Acquisition states
- Candidate discovered: URL/title proposed, not verified.
- Accessible: content retrievable (or explicitly paywalled/partial).
- Added to notebook: positively confirmed in the user's NotebookLM sources.
- Reviewed: findings actually supported by available content and citations.
Never collapse these states into “sources added.”

## Procedure
1. List foundational cross-topic primary sources, then topic-specific evidence sets. Favor quality rather than quotas (a typical start is 8–18 candidates per topic, adjustable).
2. Capture source title, direct URL or identifier, author/publisher, date and version, source type, research value, affected topics, method/evidence quality, caveats, access status and notebook ingestion status.
3. Prefer original studies, official docs, technical specifications, applicable law/regulatory texts, qualified industry data, and reproducible cases; include critiques and contradictory evidence.
4. Mark time-sensitive guidance and software-library versions for refresh. Avoid invented publication dates.
5. Evaluate coverage by mapping each research question to supporting sources; flag thin/missing support and targeted follow-up searches.
6. Produce clean URLs grouped by topic for manual addition if NotebookLM discovery or import is unavailable.
7. Stop. Do not write a substantive findings report in Prompt 1.

## Source coverage matrix
| Topic question | Candidate sources | Coverage (strong/partial/gap) | Evidence concerns | Next acquisition |
|---|---|---|---|---|

## Special cases
- A web page behind a paywall is not evidence of full contents.
- An official vendor website is primary for its API behavior, not independent proof of ROI.
- Screenshot galleries and brand sites can substantiate observed aesthetics, not conversion gains.
- Cross-report synthesis must not assume prior generated reports are notebook sources; request an explicit upload/import first.


## Source capacity guardrail
Before offering a source register, indicate that NotebookLM's standard/free source allowance is currently documented as 50 sources per notebook, with higher allowances on some plans. Include SOURCE A and eventual imported reports in the user's capacity budget. Rank sources by coverage, provenance, currentness and information density; designate a minimum viable core and optional additions. Do not ask the user to ingest more than their verified capacity. Count recommended candidates separately from confirmed imported sources.

