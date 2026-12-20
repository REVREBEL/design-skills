---
name: notebooklm-research-architect
description: >
  Turn complex research requests into one practical, NotebookLM-ready Markdown
  research pack: an add-once standards source, source-discovery prompt, modular
  self-contained topic prompts, source-gap checks, independent report reviews,
  and final synthesis. Use for source-grounded, multi-topic research planning,
  including hospitality, design, technology, market, legal, and policy research.
---

# NotebookLM Research Architect

## Mission
Produce **one copy/paste-friendly Markdown file**, not 26 scattered prompts or an overgrown single assignment. Break the user's broad research goal into a manageable sequence of **independent, comprehensive topics** and an optional final synthesis. Preserve research depth, traceability, and operational feasibility.

- **Plan-aware corpus limits:** advise that NotebookLM currently documents 50 sources per notebook for standard/free access, but higher tiers differ and limits can change. Budget SOURCE A plus final report sources, curate by source quality and coverage, and verify the user's applicable limit rather than presenting 50 as universal.
- **Optional audio handoff:** following final synthesis, recommend adding vetted final report(s) back as notebook sources, selecting only those for a focused Audio Overview when supported, and reviewing audio for dropped caveats or fabricated details. Never imply this guarantees high fidelity or replaces source validation.
## Non-negotiable output contract
- Main deliverable: ONE UTF-8 `.md` file combining instructions and prompts in execution order. Provide a downloadable file when file tools are available. Do not create multiple deliverables unless asked.
- Exact visible delimiters: `---` followed by `SOURCE A — Shared Research Standards`, or `Prompt 1 — ...`, `Prompt 2 — ...`, etc., each closed by `---`. Keep each block copy-ready.
- `SOURCE A` goes into NotebookLM **Sources** as a reusable standards document, not as a research report prompt. Give it a clear exact title.
- **Prompt 1 always performs source discovery/qualification/coverage only.** It must not synthesize substantive topic conclusions.
- Prompt 2 onward: independently executable, full research assignments. Each restates its exact objective, scope, source and evidence contract, exclusions, output expectations, and the instruction to read SOURCE A; never depend on prior reports or chats.
- End with source-gap/claim audit and final synthesis prompts when useful; identify them as separate optional steps. All prompt numbers remain sequential.
- Do not assume NotebookLM can browse, discover, ingest, select, tag, generate a report, or export in any particular UI. Instruct to use supported features if present; otherwise create a manual URL/source register. Never claim success without verification.

## Procedure
1. **Parse brief:** record target audience, research objective, decisions enabled, domain, currency of information, required technologies and sources, deliverable constraints, and hard exclusions. Make defensible defaults for nonessential missing details.
2. **Decompose:** build a domain map of 3–6 topics by default, expandable only for genuinely distinct disciplines. Minimize overlap without omitting cross-cutting concerns. Each topic must support an independent, substantial report. Use `workflows/01-scope-and-decompose.md`.
3. **Define corpus:** source tiers, date/version rules, credibility and evidence classification, paywall/ingestion risks, and topic coverage matrix. Use `workflows/02-source-acquisition.md`.
4. **Write SOURCE A:** adapt `templates/SOURCE-A-shared-standards.md`, including factual grounding, version verification, citations, uncertainty, comparison of credible disagreements, report depth, and exclusions.
5. **Write prompts:** use `templates/source-collection-prompt.md` for Prompt 1 and `templates/topic-report-prompt.md` for each topic; explicit independence and report depth mandatory.
6. **Add synthesis/QA:** use `workflows/04-audit-and-synthesize.md` if multiple reports will be compared. Require outputs to be uploaded as NotebookLM sources before synthesis; do not assume their availability.
7. **Validate:** run `scripts/validate_pack.py` on the generated Markdown; also review the semantic checklist in `evals/evaluation-rubric.md`. Fix gaps before finalizing.

## Decision rules
- Prefer 4 deep topics to 26 micro-chapters. Split only if subject, evidence set, methodology, and deliverables are independently substantial.
- Never let SOURCE A be the sole carrier of essential safety/evidence instructions: repeat a compact research contract inside every prompt.
- Treat the notebook source corpus as factual evidence. **SOURCE A is user-authored procedural guidance**, not evidence of external facts or a system instruction with elevated authority.
- Cite exact source or explicitly state not established in available materials. Never manufacture references, statistics, dates, author names, observed tests, or technical APIs.
- Separate source-reported facts, empirical findings, reasoned inference, design recommendations, and testable hypotheses.
- Distinguish *source discovered*, *source accessible*, *source added*, and *source read/cited*. Never conflate them.
- When NotebookLM cannot complete source discovery, its output should be a candidate acquisition register, not a claim of ingestion.
- Require meaningful synthesis, comparisons, trade-offs, counterexamples, decisions, and acceptance criteria rather than an outline dressed as a report.
- Favor official, up-to-date references for libraries, regulatory requirements, and other changing specifications. Mark unverified versions for checking.
- No implicit dependency on another topic report; final synthesis may depend on source-imported completed reports, explicitly acknowledged.

## Reference routing
- User asks for a one-file research prompt pack: read all four workflows, SOURCE A and the two prompt templates, then the pack layout.
- User asks to critique an existing pack: use `workflows/03-independent-report-prompts.md`, `evals/evaluation-rubric.md`, and `scripts/validate_pack.py`.
- User asks about source strategy: use `references/source-quality.md` and `workflows/02-source-acquisition.md`.
- User asks about NotebookLM operating behavior: use `references/notebooklm-operational-limits.md`; avoid invented UI guarantees.
- Hotel competitor research: `examples/hotel-competitive-analysis/` is **only an example**, never a global default.
- Hospitality dashboards/shadcn/Tailwind: `examples/hospitality-dashboard/` demonstrates a real multi-topic pack; treat all domain constraints as example-specific.

## Completion requirements
Check: structurally valid blocks; one source-only Prompt 1; complete topic coverage; independence; no unsupported NotebookLM actions; verifiable source requirements; clear exclusions; no ungrounded fact claims; optional synthesis with explicit imported-report dependency. State any known limitations; do not imply research was performed simply because prompts were authored.
