# Build independently executable research prompts

Every topic must work even in a fresh NotebookLM chat with only the current notebook sources. Include:

1. Specialist role **for this topic** and precise objective.
2. Explicit instruction to read the source titled `SOURCE A — Shared Research Standards` if present; if missing, disclose and still obey key safeguards restated inside this prompt.
3. Exact source set/topics; cite source evidence and distinguish from analysis. Do not rely on previous prompts or reports.
4. One strong central research question and grouped subquestions with scope boundaries.
5. Requirements to reconcile conflicting sources, context/limitations, dates/versions, contrary cases and uncertainty.
6. Substantive output: context, methodology, evidence-backed analysis, decisions/tradeoffs, domain scenarios, artifacts, anti-patterns, QA and final thoughts.
7. Specific deliverable checklist with 5–10 tangible outputs, not generic “provide insights.”
8. Exclusions to avoid scope creep and duplication.
9. If insufficient sources: identify precise information gaps, do not invent.

### Anti-patterns to avoid
- “Write Section 4 based on previous reports.”
- “Follow SOURCE A” as the **only** grounding instruction.
- Claiming NotebookLM browsed or imported content unless verified.
- Generic length requests instead of concrete analytical coverage.
- Treating a formatting sample as empirical evidence.
- Vague demands for an ‘exhaustive’ report without limits or deliverables.

### Output depth standard
Instruct for cohesive explanatory prose and useful tables, grounded examples and counterexamples, named tradeoffs, comparison framework, test/acceptance criteria, citations near claims, and a source register. Explicitly label made-up example values as illustrative.
