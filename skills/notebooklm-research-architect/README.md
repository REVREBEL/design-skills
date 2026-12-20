# NotebookLM Research Architect

A reusable Agent Skill for turning complex research briefs into a **single modular NotebookLM research pack**. Topic-agnostic; the bundled hotel competitor workflow and shadcn/Tailwind hospitality dashboard pack are examples, not mandates.

## Output layout
1. `SOURCE A — Shared Research Standards` (paste into a NotebookLM source once)
2. `Prompt 1 — Source Discovery and Qualification` (source gathering only)
3. `Prompt 2+ — One complete, independent topic report per prompt`
4. Optional `Source Gap / Claim Audit` prompt
5. Optional `Cross-Report Synthesis` prompt (only after adding completed reports as sources)

Run each prompt separately and select relevant source materials if the interface supports selection. Source files are **not** higher-priority system instructions; each prompt repeats key guardrails. NotebookLM capabilities and menu names may vary. Discovered links must be added and confirmed manually when automated ingestion is unavailable.

## Included
- Main skill and procedural workflows
- Shared standards and prompt templates
- Source/claim quality references
- Structural pack validator
- Worked hotel competitor example (adapted from the user's original seven-file prototype)
- Complete user-provided hospitality dashboards/shadcn/Tailwind v4 research pack as a worked example
- Evaluation rubric and test cases

## Build/validate
`python scripts/validate_pack.py examples/hospitality-dashboard/research-pack.md`

This validator checks formatting and presence of clauses, **not** the accuracy of external facts or whether NotebookLM has ingested sources.

## Optional operational enhancements
- **Plan-aware source budget:** Standard/free NotebookLM access currently documents 50 sources per notebook; higher access tiers may allow more. Verify current limits, curate high-value sources, and reserve slots for research standards and final synthesis reports.
- **Focused Audio Overview:** Once synthesis reports are reviewed and re-imported as sources, optionally select only final report sources and create an Audio Overview. This is a focused recap, not a guarantee of correctness. Review the generated audio for missing nuance.

