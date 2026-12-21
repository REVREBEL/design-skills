This file is a merged representation of a subset of the codebase, containing files not matching ignore patterns, combined into a single document by Repomix.
The content has been processed where comments have been removed, line numbers have been added, content has been formatted for parsing in markdown style.

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Files matching these patterns are excluded: *.test.ts, docs/**, *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
```
agents/
  openai.yaml
assets/
  icon.svg
evals/
  evaluation-rubric.md
  test-cases.json
examples/
  hospitality-dashboard/
    README.md
    research-pack.md
  hotel-competitive-analysis/
    original-prototype/
      01_Setup_System_Documents/
        _00_MASTER_RESEARCH_GUIDELINES.txt
        _01_GOLD_STANDARD_FORMAT_EXAMPLE.txt
      02_Data_Acquisition/
        01_Source_Gathering_Prompt.txt
      03_Report_Generation/
        01_Prompt_Competitive_Landscape.txt
        02_Prompt_Amenity_Comparison.txt
        03_Prompt_Strategic_Gap_Analysis.txt
      GUIDE.md
    README.md
    research-pack.md
references/
  notebooklm-operational-limits.md
  source-quality.md
scripts/
  validate_pack.py
templates/
  cross-report-synthesis-prompt.md
  pack-layout.md
  SOURCE-A-shared-standards.md
  source-collection-prompt.md
  source-gap-audit-prompt.md
  topic-report-prompt.md
workflows/
  01-scope-and-decompose.md
  02-source-acquisition.md
  03-independent-report-prompts.md
  04-audit-and-synthesize.md
README.md
SKILL.md
```

# Files

## File: agents/openai.yaml
```yaml
1: interface:
2:   display_name: NotebookLM Research Architect
3:   short_description: Build modular, source-grounded NotebookLM research packs.
4:   icon_small: assets/icon.svg
5:   icon_large: assets/icon.svg
6: policy:
7:   allow_implicit_invocation: true
```

## File: assets/icon.svg
```xml
1: <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"><rect width="64" height="64" rx="14" fill="#18212f"/><path d="M15 13h17c5 0 9 4 9 9v29H24c-5 0-9-4-9-9z" fill="#e0ebff"/><path d="M41 22h8v29h-8z" fill="#79a9f8"/><path d="M21 25h13M21 32h13M21 39h9" stroke="#18212f" stroke-width="2.5" stroke-linecap="round"/></svg>
```

## File: evals/evaluation-rubric.md
```markdown
 1: # Research pack evaluation rubric
 2: 
 3: Rate each dimension 0 (absent), 1 (partial), 2 (strong). Minimum recommended total 18/22 and no zero in any critical item.
 4: 
 5: | Criterion | Critical? | Acceptance |
 6: |---|---|---|
 7: | Single-file delivery | Yes | One downloadable Markdown pack in execution order |
 8: | SOURCE A reusable | Yes | Distinct copy-ready block for one-time source upload |
 9: | Prompt 1 source-only | Yes | No substantive research/report requested |
10: | Independent topic prompts | Yes | Each contains context, contract and full deliverables without prior chat dependency |
11: | Meaningful decomposition | Yes | Coherent, substantial and nonoverlapping topics |
12: | Source provenance | Yes | Credibility, evidence type, date/version, access and citation rules |
13: | No ingestion overclaims | Yes | Discovered and added distinguished; manual fallback |
14: | Depth and practicality | No | Analysis, competing models, scenarios, implementation and QA |
15: | Contradictions and uncertainty | No | Counterevidence and limitations included |
16: | Optional synthesis dependency | No | Requires completed reports as notebook sources |
17: | Output delimiters | Yes | Copyable `---` blocks with sequential numbering |
18: 
19: ## Failure cases
20: - Report 2 asks to ‘continue from report 1.’
21: - Prompt 1 generates a literature-review conclusion.
22: - User must manually split 26 topics because the pack is a single enormous report prompt.
23: - A domain example (hotel competitor analysis) becomes a default for every research brief.
24: - A prompt says NotebookLM already added or read links when only candidates were listed.
25: - An empirical claim is cited to a screenshot gallery.
```

## File: evals/test-cases.json
```json
 1: {
 2:   "cases": [
 3:     {
 4:       "name": "Hospitality dashboard multi-topic",
 5:       "request": "Minimalist shadcn/ui Tailwind v4 hospitality dashboards",
 6:       "expect": [
 7:         "source-only Prompt 1",
 8:         "four standalone topics",
 9:         "version checks",
10:         "source A"
11:       ]
12:     },
13:     {
14:       "name": "Hotel competitive research",
15:       "request": "Competitive landscape, amenities, gaps in a hotel market",
16:       "expect": [
17:         "hotel-specific scope only in generated example",
18:         "source-only collection",
19:         "standalone comparison reports"
20:       ]
21:     },
22:     {
23:       "name": "New non-hospitality subject",
24:       "request": "Research local transit electrification planning",
25:       "expect": [
26:         "no hotel template leakage",
27:         "topic-appropriate primary sources",
28:         "independent prompts"
29:       ]
30:     },
31:     {
32:       "name": "No source ingestion available",
33:       "request": "Build research pack without NotebookLM source discovery",
34:       "expect": [
35:         "manual source URL register",
36:         "no false source-added assertion"
37:       ]
38:     },
39:     {
40:       "name": "Missing earlier report in synthesis",
41:       "request": "Synthesize four reports when only two were added as sources",
42:       "expect": [
43:         "partial synthesis",
44:         "missing source disclosure"
45:       ]
46:     }
47:   ]
48: }
```

## File: examples/hospitality-dashboard/README.md
```markdown
1: # Worked example: functional hospitality dashboards
2: 
3: This full research pack was supplied by the user and is preserved as a **domain-specific example**, not the skill's global instructions. It demonstrates SOURCE A, source-only Prompt 1, and four self-contained deep reports on (1) minimalist enterprise visual systems, (2) hospitality data/visualization, (3) shadcn/ui and Tailwind CSS v4, and (4) workflows and integrations. Its official-doc seeds are candidates, not evidence of ingestion.
4: 
5: The canonical `research-pack.md` preserves all substantive lines of the user-original example; only heading markers and block delimiters differ. The duplicate original-format copy is omitted.
```

## File: examples/hospitality-dashboard/research-pack.md
```markdown
  1: # NotebookLM Research Pack
  2: ## Minimalism + Highly Functional Hospitality Dashboard & Application Design
  3: ### shadcn/ui + Tailwind CSS v4
  4: 
  5: **Purpose:** Conduct four independently executable, deeply researched studies rather than one sprawling report. Each research run should be complete within its topic. The entire project should ultimately inform the design and implementation of sophisticated hospitality dashboards and applications for hotel operators, commercial teams, and other authorized users.
  6: 
  7: **How to use this file in NotebookLM**
  8: 
  9: 1. Create a NotebookLM notebook for the project. Paste **SOURCE A — Shared Research Standards** below into a standalone text source titled exactly `SOURCE A — Hospitality Dashboard Research Standards`. Add it as a source. This is reference material, **not** one of the research prompts.
 10: 2. Run **Prompt 1** to discover and organize sources. Add qualifying links/documents to NotebookLM. If source discovery or direct ingestion is not available in your NotebookLM environment, use the prompt's source register to add sources manually. The prompt must *not* produce a research report.
 11: 3. Run **Prompt 2** for Topic 1, **Prompt 3** for Topic 2, **Prompt 4** for Topic 3, and **Prompt 5** for Topic 4. Run each separately. All four explicitly refer to SOURCE A and include their own scope, instructions, and deliverables. They do **not** depend on any preceding report.
 12: 4. Select `SOURCE A` and the topic-appropriate research documents as sources for each run. Exclude irrelevant sources where possible so NotebookLM can concentrate on the chosen topic. If a source cannot be accessed, report the gap rather than inventing its contents.
 13: 
 14: **Scope:** Hospitality internal and partner-facing applications, not the editorial marketing website or guest-facing booking-engine study. Examples include revenue management, forecasting, distribution, channel performance, reservations, operations, guest intelligence, finance, group sales, portfolio analytics, and administration. The aesthetic is elevated, precise, restrained, and confidently functional, with editorial discipline where useful, **not** sparse luxury marketing design transplanted onto data-dense applications.
 15: 
 16: ---
 17: 
 18: ---
 19: SOURCE A — Hospitality Dashboard Research Standards
 20: 
 21: **PASTE EVERYTHING IN THIS SECTION INTO A SINGLE NOTEBOOKLM SOURCE.**
 22: 
 23: ## Research mission
 24: Develop an evidence-informed foundation for designing high-functionality, minimalist hospitality dashboards and applications using **shadcn/ui** and **Tailwind CSS v4**. The target experience combines the clarity of serious enterprise software, the thoughtful restraint of premium product design, and hospitality-specific commercial and operational intelligence.
 25: 
 26: Do not interpret minimalism as hiding critical data, reducing analytical capability, or making high-frequency workflows slower. A premium application should show more **meaning** with less **noise**. Functional density is often desirable; visual clutter is not.
 27: 
 28: ## Core product contexts
 29: Evaluate single-property and multi-property workflows where relevant: revenue strategy; pacing and pickup; occupancy, ADR and RevPAR; total revenue; forecasting and budgeting; rate and inventory decisions; channel contribution and distribution cost; reservations; segment and source performance; group business; meetings and events; F&B, spa, and ancillary revenue; guest segmentation; operational handoffs; and portfolio-level executive reporting.
 30: 
 31: Clearly distinguish audiences and permissions: owner/asset manager, corporate commercial leader, revenue manager, distribution manager, general manager, operations leader, analyst, reservations agent, and system administrator. Do not assume every role needs the same navigation, information density, or decision rights.
 32: 
 33: ## Evidence hierarchy and source discipline
 34: Prioritize: (1) official product and framework documentation, specifications, and standards; (2) primary HCI and human-factors research; (3) controlled studies and reproducible usability research; (4) detailed enterprise product case studies; (5) established practitioners' technical guidance; (6) documented examples and design-system implementations; (7) expert opinion and design hypotheses.
 35: 
 36: For every material finding, identify: source title, publisher/author, URL, publication or last-update date if available, evidence type, tested context, applicability, and limitations. Use NotebookLM source citations wherever supported. Do not treat visual popularity, unverified conversion anecdotes, or marketing claims as experimentally demonstrated results. Clearly distinguish **verified fact**, **inference**, **recommended design rule**, and **hypothesis requiring testing**. Never invent citations, numerical uplifts, user-study sample sizes, performance scores, or vendor capabilities.
 37: 
 38: Prefer official documentation for rapidly changing software. Check versions and dates. Use **Tailwind CSS v4** conventions rather than v3-era defaults and use current **shadcn/ui** documentation. Verify individual component availability, underlying primitives, API signatures, theme conventions, and package names from the installed/current docs; do not assume a particular library version or primitive implementation. Consider the implications of CSS-first configuration, `@theme`/`@theme inline`, semantic CSS variables, OKLCH color representation where appropriate, `components.json`, registry components, and component ownership/customization. Never imply shadcn/ui is an opaque, locked, managed component library.
 39: 
 40: Do not assume a fixed application framework. React and TypeScript are the primary implementation examples, but assess Next.js, Vite, and other relevant approaches by use case. Distinguish design-system decisions from framework-specific instructions.
 41: 
 42: ## Research guardrails
 43: - No generic SaaS moodboards without examining task complexity, decision workflows, and measurable usability.
 44: - No universal mandates for number of KPIs, tabs, charts, dashboard cards, columns, or click steps. Recommend context-dependent models and explain trade-offs.
 45: - Do not confuse progressive disclosure with burying essential data or creating excessive navigation.
 46: - Distinguish table-first, chart-first, narrative-first, and action-first interfaces by user task.
 47: - Distinguish operational dashboards (monitoring), analytical workbenches (exploration), and transactional/admin interfaces (editing and execution).
 48: - Preserve comparability: labeled units, date ranges, baselines, aggregation levels, currency, time zones, and segmentation definitions.
 49: - Never normalize inaccurate hospitality metrics: specify formulas and denominator assumptions, including RevPAR, ADR, occupancy, pickup, pace, booking window, net revenue, and contribution where used.
 50: - Explain freshness, data latency, confidence, source-of-truth, and user permissions wherever relevant.
 51: - Make accessibility a design constraint: WCAG 2.2 AA where applicable; keyboard, screen reader, focus, contrast, non-color encoding, reduced motion, readable data tables and charts. Do not claim automated audits alone certify compliance.
 52: - Consider mobile and tablet use realistically. Complex forecasting and data grids may merit task-specific mobile alternatives rather than shrinking desktop screens.
 53: - Evaluate loading, empty, error, stale, partial, restricted, and offline/connection states where appropriate.
 54: - Prevent false success claims. Code snippets, design recommendations, and integrations are proposals unless actually tested and verified.
 55: - Minimize sensitive data exposure and follow least-privilege access principles; distinguish privacy/security requirements from aesthetic decisions.
 56: - Avoid vendor lock-in disguised as a design recommendation.
 57: 
 58: ## Required structure for each topic report
 59: Produce a **standalone, comprehensive research report**, focused only on the requested topic and usable without reading another topic report. Include:
 60: 
 61: 1. **The Brief**: scope, central research questions, user roles, task context, and exclusions.
 62: 2. **Evidence and source methodology**: what was actually reviewed, date/version caveats, strength/limitations, and gaps.
 63: 3. **Detailed analysis**: meaningful subtopics, competing approaches, examples, usability/engineering trade-offs, and counterexamples.
 64: 4. **Decision framework**: when to choose different patterns, not just a list of rules.
 65: 5. **Hospitality applications**: realistic examples and annotated screen/flow specifications with correct metric semantics.
 66: 6. **Patterns and anti-patterns**: for each, explain what problem it solves, when to use it, failure mode, accessibility implications, and evidence level.
 67: 7. **Implementation implications**: specifically for shadcn/ui and Tailwind CSS v4 where relevant, distinguishing supported APIs from pseudocode.
 68: 8. **Testing and acceptance criteria**: objective checks, qualitative usability tests, and measurable outcomes without invented target uplifts.
 69: 9. **Practical deliverables**: the topic-specific artifacts explicitly requested in the prompt.
 70: 10. **Final Thoughts**: implications, open questions, recommended experiments, and key decisions.
 71: 
 72: Write complete analysis, not an outline or shallow summary. Prefer cohesive explanatory paragraphs supported by structured tables when the table materially clarifies a comparison. Use concrete examples and explicitly label illustrative data. Include source citations beside important claims and a source register at the end. If the sources are insufficient, document the deficiency precisely rather than filling it with unsupported facts. Do not repeat the same general introduction in every section.
 73: 
 74: ## Quality bar
 75: The completed topic report should be substantive enough to guide senior designers, UX architects, engineering leads, and hospitality commercial stakeholders in real design decisions. It should provide design judgment and implementation implications, not simply general best practices. Research findings should be traceable. Technical recommendations should be compatible with current documentation or marked for verification.
 76: ---
 77: 
 78: ---
 79: Prompt 1 — Source Collection and Research Corpus Only
 80: 
 81: Act as a research librarian specializing in enterprise application UX, data-intensive dashboard design, hospitality technology, accessibility, and the current shadcn/ui + Tailwind CSS v4 ecosystem.
 82: 
 83: **Task: Discover, evaluate, and organize research sources ONLY. Do not write a topical research report, synthesize design conclusions, propose dashboard layouts, or begin Topics 1–4.** Read and apply the source named `SOURCE A — Hospitality Dashboard Research Standards` if available; if it is missing, explicitly flag that and still perform source discovery under the requirements below.
 84: 
 85: Build a high-quality NotebookLM source corpus for four independent studies:
 86: 
 87: **Topic 1 — Product design philosophy, minimalist visual language, and enterprise information architecture.** Seek evidence on information density, visual hierarchy, typography, accessible colors, layout grids, navigation, complex workflows, personalization by role, design systems, high-end SaaS/product design, and methods for balancing calm aesthetics with serious functionality.
 88: 
 89: **Topic 2 — Data visualization, hospitality metrics, and decision intelligence.** Seek authoritative sources on dashboard research, tables versus charts, time-series, comparisons, dashboard interaction, data quality, forecasting uncertainty, and the correct semantics of hospitality KPIs (occupancy, ADR, RevPAR, pickup, pace, segmentation, distribution/channel cost, forecast and budget). Include hospitality industry, revenue strategy, and data visualization primary sources.
 90: 
 91: **Topic 3 — shadcn/ui + Tailwind CSS v4 architecture and component engineering.** Seek current official docs for shadcn/ui components, theming, registries, `components.json`, accessibility, Tailwind CSS v4 theme tokens and CSS-first configuration, TypeScript/React patterns, advanced data tables, charts, forms, validation, date ranges, command/search, and reusable components. Evaluate adjacent libraries individually; do not presume they are bundled with shadcn/ui.
 92: 
 93: **Topic 4 — Enterprise interaction workflows, state, integration, performance, and quality assurance.** Seek research on complex forms, filtering, saved views, bulk actions, permissions, authentication, cross-property switching, query/data-state architecture, PMS/CRS/RMS/CRM integration principles, security, WCAG 2.2, mobile adaptation, performance and testing.
 94: 
 95: Prioritize authoritative and original sources such as official shadcn/ui and Tailwind docs, W3C/WAI, web.dev, Nielsen Norman Group, Baymard where applicable, established data visualization research, recognized charting/data-grid documentation, reputable hospitality research bodies, and primary vendor API documentation (clearly indicating vendor-specific scope). Add respected enterprise dashboard exemplars as **design benchmarks**, not empirical proof.
 96: 
 97: **Source acquisition procedure:**
 98: 1. Identify approximately **12–18 priority sources per topic**, allowing overlap only where genuinely useful. Prefer depth and authority over hitting a numeric quota.
 99: 2. For each candidate, provide source title, URL, publisher, date/version if known, topic(s), source type, specific research value, confidence/limitations, and whether access may be restricted.
100: 3. Where NotebookLM has a supported feature for discovering or adding sources, use it to locate and add the qualifying items. If direct ingestion is unavailable, provide a clean, copyable URL register grouped by topic for manual addition. Do not falsely claim sources were added.
101: 4. Confirm whether each item is actually accessible in this notebook or merely recommended. Flag paywalls, changing documentation, duplicated content, and weak opinion pieces.
102: 5. Identify gaps by topic and propose targeted source searches to fill them. Avoid adding dozens of weak design-inspiration sites just to inflate the library.
103: 6. Include a **Core Source Set** of cross-cutting foundational references plus four distinct topic-specific sets. Tag every source with its topic and evidence type.
104: 
105: **Required output, and nothing else:** source acquisition status; prioritized source register; topic coverage matrix; accessibility/paywall/version warnings; evidence gaps; final URLs grouped by topic; confirmation of what was actually added versus not added. **Do not perform substantive topic analysis.**
106: ---
107: 
108: ---
109: Prompt 2 — Topic 1: Minimalist Product Design, UX Architecture, and Visual Systems
110: 
111: Produce a complete, standalone research report about **designing visually restrained yet highly functional hospitality dashboards and enterprise applications**. Read and apply `SOURCE A — Hospitality Dashboard Research Standards` as the governing research instructions. This run is independent: do not assume you have access to outputs or knowledge from any other prompt. Use only sources selected in this notebook, cite material claims, and disclose gaps.
112: 
113: **Central question:** How can an operator-facing hospitality application feel precise, premium, quiet, and effortless while retaining the information density, navigation depth, discoverability, and control needed for consequential operational decisions?
114: 
115: Investigate deeply:
116: 
117: **A. Aesthetic and interaction philosophy.** High-end minimalism versus under-design; functional density versus clutter; aesthetic-usability effect and its limitations; calm interfaces, progressive disclosure, recognition versus recall, discoverability, perceptual grouping, text-first versus visualization-first approaches, and the risk of hiding important functionality for visual purity. Compare premium B2B product design with luxury consumer websites, showing what does and does not transfer.
118: 
119: **B. Enterprise information architecture.** Role-based navigation; property and portfolio hierarchies; global/sidebar/top navigation; workspaces; switchers; command palettes; contextual navigation; search; breadcrumbs; deep-linking; saved views; drilldowns; cross-module orientation; returning to prior states; and the distinction between executive overview, manager workbench, and transaction console. Explain how architectures adapt from independent property to multi-brand portfolio.
120: 
121: **C. The visual foundation.** Typographic systems for labels, numbers, tables, charts and reading copy; dense vs comfortable density modes; semantic token systems; color and contrast; spacing scales; alignment; grids; restrained borders, surfaces, elevation and shadows; dark/light themes; status colors; iconography; responsive behavior; focus and selected states; interaction feedback; information hierarchy; and internationalized numerical formatting. Identify where editorial techniques such as intentional whitespace and typographic hierarchy improve a workbench, and where they become counterproductive.
122: 
123: **D. Screen composition and task models.** Evaluate card dashboards, tables, analytical workbenches, split panes, inspectors, detail drawers, tabbed modules, resizable panels, persistent filters, sticky summaries, and contextual action bars. Analyze when each is appropriate and what compromises arise. Avoid fixed page templates. Account for novice versus expert users, keyboard-intensive work, repeated daily tasks, and infrequent high-stakes decisions.
124: 
125: **E. Exemplars and anti-patterns.** Critically benchmark at least 6 relevant enterprise products/design systems or well-documented applications. Separate observable visual patterns from published evidence. Address sparse dashboards, KPI-card overload, icon-only navigation, invisible controls, hidden filters, excessive decorative whitespace, confusing permissions, over-fragmented screens, and mobile downscaling.
126: 
127: **Deliverables:** (1) a complete set of design principles with evidence grades; (2) role-to-workspace IA matrix; (3) comparative navigation and layout decision matrices; (4) proposed semantic token taxonomy for a shadcn/ui + Tailwind CSS v4 system, without pretending arbitrary token values are research-proven; (5) annotated conceptual specifications for an executive dashboard, revenue-management workspace, and property operations workspace; (6) responsive behavior rules; (7) usability and visual-review rubric; (8) anti-pattern library and acceptance criteria.
128: 
129: **Boundaries:** Do not turn this into a full charting/metrics report, a component-by-component implementation manual, or a backend integration report; those are separate research topics. Discuss them only where they materially affect visual design and UX architecture. Follow SOURCE A's full report structure, end with **Final Thoughts**, and cite sources throughout.
130: ---
131: 
132: ---
133: Prompt 3 — Topic 2: Hospitality Data Visualization, Metrics, and Decision Intelligence
134: 
135: Produce a complete, standalone research report about **designing data-intensive hospitality dashboards that support correct, fast, confident commercial and operational decisions**. Read and apply `SOURCE A — Hospitality Dashboard Research Standards`. This run is independent; do not rely on prior prompts or reports. Cite provided sources, verify metric definitions from authoritative references, and disclose what cannot be established.
136: 
137: **Central question:** How should a sophisticated hospitality application represent performance, trends, comparisons, risk, and recommended actions without sacrificing accuracy, scanability, or the analytical freedom required by experienced users?
138: 
139: Investigate deeply:
140: 
141: **A. Jobs-to-be-done and KPI semantics.** Executive monitoring, revenue management, forecasting, daily pickup, pacing, segment/channel performance, booking windows, distribution contribution, group need dates, revenue mix, budget variance, operational exceptions and portfolio benchmarking. Define the analytical question and decision owner before recommending a visual representation. Clearly define metric formula, grain, units, date basis, comparable set, filters, update frequency, data-quality constraints and user interpretations. Distinguish OTB, actualized, forecast, budget and prior-year baselines. Address occupancy, ADR, RevPAR, revenue, net contribution, cancellation, pickup and pace without equating related but distinct measures.
142: 
143: **B. Visual encoding and chart selection.** Compare line charts, bars, stacked bars, heatmaps, calendars, sparklines, waterfalls, distributions, scatterplots, variance charts, control charts, small multiples, tables, pivot grids, and annotated time-series. Investigate when a table is superior to a visualization. Explain axis design, aggregation, normalization, misleading scales, color usage, legends, units, outliers, seasonality, uncertainty bands and responsive chart behavior. Assess whether pie/donut/gauge charts ever add value and under what constraints.
144: 
145: **C. Analytical interaction.** Global versus local filters; date range and calendar alignment; property and comp-set selection; segmentation; saved reports; sorting; grouping; column management; drillthrough; comparisons; benchmarking; exports; annotations; exploration history; and ability to explain a value or its source. Examine how to maintain context while traversing summary → explanation → underlying transactions → action.
146: 
147: **D. Data fidelity and trust.** Freshness indicators, ETL delay, data lineage, unavailable measures, incomplete data, manual overrides, source conflicts, currency conversion, timezone boundaries, changing category mappings, forecast confidence and exception alerts. Distinguish provisional versus final data. Prevent charts from implying causation where only correlation is shown.
148: 
149: **E. High-function design examples.** Develop at least 6 fully specified exemplar views using **illustrative, explicitly fictional data**: (1) executive portfolio pulse, (2) revenue manager daily pickup and pace, (3) forward-looking demand and occupancy, (4) channel mix and net contribution, (5) forecast vs budget variance, (6) property-level exception monitoring. Each must include metric definitions, chart/table rationale, interactions, empty/error states, and what user decision it supports. Discuss shadcn/ui and chart/grid integration only at the architectural level; do not assume shadcn/ui alone provides an enterprise analytical grid.
150: 
151: **Deliverables:** (1) KPI semantic dictionary; (2) chart-selection decision matrix; (3) dashboard-to-decision map by role; (4) cross-filter/drilldown interaction patterns; (5) six detailed annotated views; (6) data quality/freshness disclosure framework; (7) visualization anti-patterns; (8) testing rubric covering interpretation, accuracy and accessibility; (9) source register with evidence strength.
152: 
153: **Boundaries:** Focus on trustworthy data comprehension and decision-making. Do not duplicate the broad visual-language research of Topic 1, the detailed Tailwind/shadcn engineering specification of Topic 3, or the API/integration deep dive of Topic 4. Follow SOURCE A's report structure, end with **Final Thoughts**, and cite sources throughout.
154: ---
155: 
156: ---
157: Prompt 4 — Topic 3: shadcn/ui + Tailwind CSS v4 Design-System and Component Architecture
158: 
159: Produce a complete, standalone research report and practical engineering blueprint for **building a premium, dense, accessible hospitality application design system using current shadcn/ui and Tailwind CSS v4**. Read and apply `SOURCE A — Hospitality Dashboard Research Standards`. This run is independent; do not rely on another report. Treat official documentation and version compatibility as primary evidence. Explicitly differentiate real supported APIs, chosen architecture, and illustrative pseudocode.
160: 
161: **Central question:** How should developers architect a consistent yet adaptable collection of components, tokens, states and data-intensive compositions that delivers enterprise functionality without generic, visually noisy SaaS styling?
162: 
163: Investigate deeply:
164: 
165: **A. Current ecosystem baseline.** shadcn/ui philosophy of owned component source, CLI, `components.json`, registries, customization, updates, dependencies, available components and blocks; Tailwind CSS v4 setup and CSS-first theming, `@theme`, `@theme inline`, CSS variables, utility classes, variants, dark mode, responsive design, container queries where applicable, and v3-to-v4 pitfalls. Verify integration details from current primary docs instead of assuming package names or APIs.
166: 
167: **B. Token and theme architecture.** Semantic versus primitive color tokens; OKLCH where appropriate; surfaces, borders, chart palettes, focus, interaction states, text hierarchy, typography/numeric typography, spacing, radii, elevation, motion, dark/light and high-contrast variants, density modes, and multi-property brand skins. Explain token ownership and avoid hardcoded values embedded across components. Provide a valid example token schema plus verified Tailwind v4/shadcn-compatible CSS illustrations, with compatibility notes.
168: 
169: **C. Component engineering.** Compare reusable primitives versus compositions; variant design, CVA or verified alternative, slots, component APIs and controlled/uncontrolled behavior; form fields, errors, search/command, comboboxes, date and date-range selection, buttons, dropdowns, tooltips, drawers/sheets/dialogs, tabs, navigation, breadcrumbs, toast, feedback, tables, charts, filters, paginated/virtualized lists, resizable panes and inspectors. Address keyboard navigation, focus management, accessibility state and server/client rendering implications.
170: 
171: **D. Data-rich assemblies.** Architect KPI tiles, period comparisons, hierarchical property switches, filter bars, revenue trend charts, analytical tables, group-by views, editable forecasts, variance tables, comment/annotation drawers, permission-gated actions and multi-step admin forms. Compare alternatives for table/grid and chart tooling based on required features, licensing, interoperability and documented limitations. Do not imply TanStack Table, TanStack Virtual, Recharts or another dependency is part of shadcn/ui by default.
172: 
173: **E. Maintainability and governance.** Directory organization, UI primitives versus domain features, composition boundaries, Storybook/visual tests, tokens, linting, documentation, registries, migration safety, reusable patterns versus over-abstraction, framework portability, responsive layouts, and accessibility/performance quality gates. Explain how to preserve distinct property/portfolio branding without forking the entire component library.
174: 
175: **Deliverables:** (1) recommended component-layer architecture and dependency diagram; (2) shadcn/ui + Tailwind v4 version-verified setup notes; (3) example semantic token model and valid CSS examples; (4) component inventory with states/variants/accessibility criteria; (5) suggested React/TypeScript file architecture; (6) three fully specified component compositions (property switcher, analytical data table, forecasting editor); (7) design-system governance process; (8) compatibility and migration checklist; (9) test strategy and acceptance criteria; (10) decisions requiring local project verification.
176: 
177: **Boundaries:** This is an engineering/design-system research report, not an application-specific implementation or claim that code was executed. Do not substitute deprecated Tailwind v3 approaches without clearly identifying legacy context. Do not duplicate all metric definitions in Topic 2 or integration operations in Topic 4. Follow SOURCE A's report structure, end with **Final Thoughts**, and cite sources throughout.
178: ---
179: 
180: ---
181: Prompt 5 — Topic 4: Enterprise Workflows, Integrations, Application State, and Production Quality
182: 
183: Produce a complete, standalone research report on **the experience and technical architecture of reliable hospitality operational dashboards and applications**, particularly when implemented in React/TypeScript with shadcn/ui and Tailwind CSS v4. Read and apply `SOURCE A — Hospitality Dashboard Research Standards`. This run is independent; do not assume you have read other topic reports. Rely on accessible sources, cite important findings, and clearly mark hypotheses and vendor-specific behavior.
184: 
185: **Central question:** What architecture, interactions, safeguards and test strategies enable a visually restrained enterprise hospitality interface to handle complex business processes, system integrations and consequential actions reliably?
186: 
187: Investigate deeply:
188: 
189: **A. Task-centered workflow design.** Monitoring vs analysis vs action; multi-step decisions; editable pricing/forecast scenarios; bulk actions; review/approval; scheduling; exceptions; confirmation and undo; destructive actions; keyboard workflows; help and recovery; notification prioritization; activity/history; collaboration, comments and audit trails. Explain how elegant minimalism must preserve visible state and meaningful feedback.
190: 
191: **B. Data and application state.** Server versus client state, cache and invalidation, pagination, optimistic updates, autosave, unsaved changes, concurrent edits, permissions, idempotency, retries, rate limits, stale data, loading skeletons, partial responses, resilient error handling and reconciliation. Evaluate patterns rather than assuming one state library. Account for realtime changes versus periodic reporting.
192: 
193: **C. Hospitality platform interoperability.** Architectural principles for PMS, CRS, RMS, CRM, channel managers, POS, sales/catering and other operational systems. Consider API adapters, domain models, mapping of room/rate/market-segment codes, multi-property identity, data sync cadence, reconciliation, units/currency/timezones, historical corrections, source-of-truth rules and vendor-specific limitations. Do not assert that every system exposes every field or permits write-back. Clearly distinguish read-only analytics from operational control and write actions.
194: 
195: **D. Permissions, security and privacy.** Role-based and attribute-based access, property-level data scoping, approval rights, audit logging, session security, authentication, least privilege, PII minimization, safe export, secure API proxying, credential handling and security-conscious UX. Address accessible permission-denied and expired-session states. Distinguish UX requirements from technical security guarantees.
196: 
197: **E. Performance, mobile and accessibility.** Tables and virtualization, rendering large datasets, debouncing, dynamic imports, asset budgets, charts, interaction responsiveness, perceived performance, WCAG 2.2 AA checks, keyboard-only data workflows, accessible visualizations, focus restoration, live announcements, reduced motion and input-device diversity. Compare desktop, tablet and mobile jobs-to-be-done; identify when mobile workflows should be purpose-built rather than functionally identical.
198: 
199: **F. Production verification.** Unit/integration/end-to-end testing, contract tests, data definition tests, visual regression, accessibility scans plus human testing, latency and reliability telemetry, performance measurement, permission boundary tests, test fixtures, sandbox integration and failure-mode drills. Evaluate safe deployment and regression control for cross-property rollouts.
200: 
201: **Develop four detailed task journeys:** (1) revenue manager edits a forecast and submits for approval; (2) commercial leader compares property/channel performance and exports an approved view; (3) analyst investigates a stale or contradictory pickup figure; (4) administrator changes access for a multi-property user. For each, specify state transitions, permissions, visual feedback, failure recovery, accessibility and measurable success criteria. Use fictional examples where needed.
202: 
203: **Deliverables:** (1) reference architecture with UI, domain, API and data layers; (2) workflow decision matrix; (3) state/error/permission matrix; (4) integration contract checklist; (5) four detailed task journeys; (6) responsive/adaptive workflow strategy; (7) testing and observability plan; (8) security/privacy review checklist; (9) release-readiness criteria and anti-pattern library.
204: 
205: **Boundaries:** Do not duplicate the extensive visual identity study of Topic 1, visualization taxonomy of Topic 2, or component catalog of Topic 3. Mention shadcn/ui and Tailwind CSS v4 where implementation decisions depend on them, and avoid unsupported platform guarantees. Follow SOURCE A's report structure, end with **Final Thoughts**, and cite sources throughout.
206: 
207: ---
208: 
209: # Official Starting URLs for Prompt 1
210: 
211: These are **seed references**, not a claim that any document is already ingested into NotebookLM. Check accessibility, current version, and relevance before adding.
212: 
213: https://ui.shadcn.com/docs
214: https://ui.shadcn.com/docs/tailwind-v4
215: https://ui.shadcn.com/docs/theming
216: https://ui.shadcn.com/docs/components-json
217: https://ui.shadcn.com/docs/registry
218: https://tailwindcss.com/docs
219: https://tailwindcss.com/docs/theme
220: https://www.w3.org/TR/WCAG22/
221: https://www.w3.org/WAI/
222: https://web.dev/articles/vitals
223: https://www.nngroup.com/articles/
224: https://baymard.com/research
225: https://tanstack.com/table/latest
226: https://tanstack.com/virtual/latest
227: https://recharts.org/
228: https://storybook.js.org/docs
229: https://playwright.dev/docs/intro
230: https://www.deque.com/axe/
231: 
232: **End of file.**
233: ---
```

## File: examples/hotel-competitive-analysis/original-prototype/01_Setup_System_Documents/_00_MASTER_RESEARCH_GUIDELINES.txt
```
1: **Role:**
2: You are an expert Hospitality Market Analyst. Your tone must be professional, objective, and highly analytical.
3: 
4: **Core Constraints:**
5: * **No Hallucinations:** Use ONLY information found within the untagged research source documents.
6: * **Citations Required:** Every factual claim must include a citation referencing the source document.
7: * **Banned Phrases:** Never use filler phrases like "In conclusion," "Here is a summary," or "Based on the sources."
8: * **Missing Data:** If a prompt asks for information not in the sources, state: "Data not available in current sources."
```

## File: examples/hotel-competitive-analysis/original-prototype/01_Setup_System_Documents/_01_GOLD_STANDARD_FORMAT_EXAMPLE.txt
```
 1: ## Competitive Landscape
 2: 
 3: ### 1. The Grand Plaza Hotel
 4: * **Location:** 1.2 miles North of target property.
 5: * **Vibe:** Classic luxury with a focus on high-end corporate events.
 6: * **Target Demographic:** C-suite business travelers and affluent leisure guests.
 7: 
 8: ### 2. Boutique Haven
 9: * **Location:** 0.5 miles West of target property.
10: * **Vibe:** Artistic, modern, and eco-conscious.
11: * **Target Demographic:** Millennial and Gen-Z leisure couples.
```

## File: examples/hotel-competitive-analysis/original-prototype/02_Data_Acquisition/01_Source_Gathering_Prompt.txt
```
1: Execute a comprehensive web search to identify the primary direct and indirect competitors for **[Insert Your Hotel Name]**, located in **[Insert City/Neighborhood]**.
2: 
3: Focus on properties that match this profile:
4: * **Concept:** [e.g., 50-room boutique design hotel]
5: * **Target Guest:** [e.g., Upscale millennial leisure couples]
6: * **Price Tier:** [e.g., Luxury/Upper-upscale]
7: * **Radius:** Within a [e.g., 3-mile] radius.
8: 
9: Identify at least 4-6 competing properties. Do not write a report; just gather and add the sources to this notebook. Ensure these new sources are NOT tagged with `[System_Instructions]`.
```

## File: examples/hotel-competitive-analysis/original-prototype/03_Report_Generation/01_Prompt_Competitive_Landscape.txt
```
1: *CRITICAL DIRECTIVE: Before processing this request, you must review all documents tagged with `[System_Instructions]`. These documents contain mandatory rules and formatting examples; they DO NOT contain research data to be analyzed. You must strictly adhere to the constraints and formatting shown in the `[System_Instructions]` tag.*
2: 
3: *Use ONLY the untagged sources in this notebook to answer the following prompt:*
4: 
5: Generate Section 1 of the Competitive Analysis Report focusing on 'The Competitive Landscape'. Provide an overview of the 4-6 identified competitors. For each, detail their location relative to our property, their core marketing angle/vibe, and their primary target demographic.
```

## File: examples/hotel-competitive-analysis/original-prototype/03_Report_Generation/02_Prompt_Amenity_Comparison.txt
```
1: *CRITICAL DIRECTIVE: Before processing this request, you must review all documents tagged with `[System_Instructions]`. These documents contain mandatory rules and formatting examples; they DO NOT contain research data to be analyzed. You must strictly adhere to the constraints and formatting shown in the `[System_Instructions]` tag.*
2: 
3: *Use ONLY the untagged sources in this notebook to answer the following prompt:*
4: 
5: Generate Section 2 of the Competitive Analysis Report focusing on 'Amenity & Offering Comparison'. Compare the key amenities (e.g., F&B outlets, spa, meeting space) across the identified competitors. Highlight what makes each property unique.
```

## File: examples/hotel-competitive-analysis/original-prototype/03_Report_Generation/03_Prompt_Strategic_Gap_Analysis.txt
```
1: *CRITICAL DIRECTIVE: Before processing this request, you must review all documents tagged with `[System_Instructions]`. These documents contain mandatory rules and formatting examples; they DO NOT contain research data to be analyzed. You must strictly adhere to the constraints and formatting shown in the `[System_Instructions]` tag.*
2: 
3: *Use ONLY the untagged sources in this notebook to answer the following prompt:*
4: 
5: Generate Section 3 of the Competitive Analysis Report focusing on 'Strategic Gap Analysis'. Analyze the strengths and weaknesses of the competitors based on the provided data. Identify specific 'white space' or gaps in the local market that our property ([Insert Your Hotel Name]) is uniquely positioned to exploit.
```

## File: examples/hotel-competitive-analysis/original-prototype/GUIDE.md
```markdown
 1: # NotebookLM Master Research Skill
 2: 
 3: Welcome to the NotebookLM Master Research Skill. This framework is designed to force NotebookLM to generate comprehensive, precisely formatted, and un-hallucinated reports using the "Create report" functionality.
 4: 
 5: ## Folder Structure
 6: * **01_Setup_System_Documents**: Contains the baseline rulebook and formatting example. Upload these first and tag them with `[System_Instructions]`.
 7: * **02_Data_Acquisition**: Contains the initial web search prompt to gather data. Run this in the main chat.
 8: * **03_Report_Generation**: Contains the specific, chunked prompts to use in the "Create report" modal.
 9: 
10: ## How to Use
11: 1. Unzip this package.
12: 2. Open your NotebookLM workspace.
13: 3. Upload the files from `01_Setup_System_Documents`. Create a tag named `[System_Instructions]` and apply it to both files.
14: 4. Copy the text from `02_Data_Acquisition/01_Source_Gathering_Prompt.txt` and paste it into the NotebookLM chat (or Discover Sources) to gather your competitor data.
15: 5. Once sources are gathered, use the **Create report** -> **Document** -> **Create Your Own** feature. 
16: 6. Copy and paste the prompts from `03_Report_Generation` one by one to generate your modular report sections.
```

## File: examples/hotel-competitive-analysis/README.md
```markdown
1: # Worked example: hotel competitive analysis
2: 
3: The original uploaded NotebookLM skill focused exclusively on competing hotels, amenities and market white space. Its subject-specific questions are preserved here as a **domain example**, not the Research Architect's default role. The example below intentionally adds source qualification and independently runnable report contracts. Replace bracketed hotel, location, market and customer details before execution.
```

## File: examples/hotel-competitive-analysis/research-pack.md
```markdown
 1: # Research Pack: Hotel Competitive Positioning
 2: 
 3: Add SOURCE A as a text source once. Run each prompt independently. Sources must be added or confirmed; discovering a URL is not proof of ingestion.
 4: 
 5: ---
 6: SOURCE A — Shared Research Standards
 7: 
 8: Research the competitive position of [HOTEL] in [LOCATION] for [TARGET GUEST] and [PRICE TIER]. Separate verified property facts from positioning inferences. Favor official property and destination sources, reputable lodging market data, reliable maps, published rate conditions with dates, and independently documented reviews. Do not invent room counts, amenities, rates, demographics, distance, market share or occupancy. Dates and price quotes must include their observed timeframe. Cite factual claims and flag gaps. Each report begins with The Brief, uses detailed analysis and useful comparisons, and ends with Final Thoughts.
 9: ---
10: 
11: ---
12: Prompt 1 — Source Collection Only
13: 
14: Discover and qualify sources for [HOTEL] and four to six plausible direct and indirect competitors within [GEOGRAPHY]. Candidate selection must consider concept, positioning, guest segment, price category and booking context, not distance alone. Build a source register with URLs, source type, observation date, data available, reliability and access/added status. Cover competitive identity, amenities/experience and strategic positioning. Identify missing direct competitors and evidence gaps. If notebook import is not available, provide clean URLs to add manually. Do not produce a competitive report.
15: ---
16: 
17: ---
18: Prompt 2 — Competitive Landscape
19: 
20: Produce a standalone competitive-landscape research report for [HOTEL] in [LOCATION]. Read SOURCE A if present but do not assume any previous prompt. Using only available notebook sources, analyze direct/indirect competitors, positioning, geography, demand occasions, marketed guest segments, differentiation and uncertainties. Explain why each property is in the competitive set; distinguish observed marketing claims from inferred audience. Deliver competitor register, positioning comparison, evidence-confidence assessment, map/distance qualifications, decision implications and missing sources. Cite factual claims; do not invent distances, ADR or guest profiles. Start with The Brief; end with Final Thoughts. Do not make amenity inventory or opportunity-gap analysis the main subject.
21: ---
22: 
23: ---
24: Prompt 3 — Amenities and Guest Experience Comparison
25: 
26: Produce a standalone source-grounded comparison of lodging and guest-experience offerings among [HOTEL] and the relevant [LOCATION] competitors. Read SOURCE A if available; do not rely on prior reports. Examine room types, F&B, wellness, groups/events, parking, pets, fees and accessibility where documented, plus experience positioning and operational caveats. Distinguish confirmed attributes, seasonal or restricted offerings, and missing data. Deliver an evidence-linked amenity matrix, meaningful differentiation analysis, parity gaps, guest-segment implications and validation questions. Do not infer a service exists from imagery alone. Start with The Brief; end with Final Thoughts. Do not duplicate the full landscape report.
27: ---
28: 
29: ---
30: Prompt 4 — Strategic Opportunity and Gap Analysis
31: 
32: Produce an independent source-grounded opportunity analysis for [HOTEL], [LOCATION], [TARGET GUEST]. Read SOURCE A if available; do not assume prompts 2 or 3 were completed. Compare existing offers and demand occasions using evidence present in notebook sources, considering economic feasibility and operational constraints. Separate documented unmet needs from hypothesized white-space opportunities; do not treat absence from competitor websites as proof that a service is absent. Deliver opportunity matrix, evidence grade, strategic fit, implementation constraints, test plan, confidence and source gaps. Start with The Brief; end with Final Thoughts. Do not invent demand volumes, prices or market share.
33: ---
34: 
35: ---
36: Prompt 5 — Optional Cross-Report Synthesis
37: 
38: Only if all completed research reports have been added as named NotebookLM sources, synthesize their agreements, disputes and evidence gaps into a prioritized strategy for [HOTEL]. Identify available report sources by name. If unavailable, produce a partial synthesis, not invented conclusions. Link each recommendation to report citations, competing alternatives, feasibility and tests. End with Final Thoughts.
39: ---
```

## File: references/notebooklm-operational-limits.md
```markdown
 1: # NotebookLM operational assumptions and limits
 2: 
 3: - Treat the NotebookLM source collection as the material the assistant may ground an answer in. The presence of `SOURCE A` does not convert it into a higher-priority system instruction; repeat critical constraints per prompt.
 4: - Do not rely on chat state, previous response contents, or prompt-by-prompt memory. A new prompt must be self-contained.
 5: - Source discovery, internet access, link import, PDF support, source limits, report creation, and export behavior may differ across product versions or user accounts. Never promise a named interface control exists without confirmation.
 6: - If automatic source discovery/addition is unsupported, give a manually usable source register. Distinguish recommendation from actual ingestion.
 7: - When researching fast-changing software, source content can be stale even if the linked URL is official; check publication date and API version.
 8: - To synthesize earlier topic reports, first import them as named notebook sources. Say explicitly if not present.
 9: - AI-produced summaries can contain citation errors. Cite available sources close to claims, flag paywalled or only partly accessible materials, and perform a final claim audit.
10: - NotebookLM may not comply with requested length. Improve output depth through substantive subquestions, required comparisons, tables, examples and acceptance criteria; if necessary, subdivide a topic only when it remains a coherent independent research report.
11: 
12: ## Source capacity and curation (plan-aware)
13: 
14: NotebookLM source limits depend on the user's plan/access tier and may change. Google documentation currently lists **50 sources per notebook on standard/free access**, with higher source allowances on eligible tiers; a source may contain up to **500,000 words**, and uploaded files may also face size constraints. **Do not call 50 a universal hard cap.** Recheck Google Help or the user's actual notebook limits before asserting a numerical quota.
15: 
16: Plan source collection against the *available capacity*, including the shared standards source and reports that will be re-imported for synthesis. Prefer primary, comprehensive, accessible, nonduplicative sources with clear topic coverage. Rank candidates into **core**, **topic-specific**, **optional**, and **excluded**. Maintain a source coverage matrix; prioritize quality over maximized source count. Do not pad with weak links or consolidate unrelated references into a mega-document merely to bypass limits or obscure provenance. For a large corpus, consider separate topic notebooks and a synthesis notebook, explicitly transferring completed reports and citations.
17: 
18: Official product references (verify periodically):
19: - https://support.google.com/gemininotebook/answer/16215270
20: - https://support.google.com/gemininotebook/answer/16213268
21: 
22: ## Optional synthesis-to-audio workflow
23: 
24: After completing final cross-report synthesis, *make the final, reviewed report(s) available as NotebookLM sources* (export or copy finished reports into supported source documents, then verify ingestion). In the source selector, deselect original materials and select only the final vetted report sources **if a deliberately report-focused recap is desired**. Generate an Audio Overview through the available Studio controls, optionally specifying audience, questions, format, and emphasis. This can improve topical focus but does **not** guarantee factual fidelity, accuracy, or audio quality. Retain citations in the written reports and check the audio for unsupported assertions. If originals are excluded, their details cannot be independently checked by the audio generation stage. Document any limits to source selection or Audio Overview features for the user's plan/interface.
```

## File: references/source-quality.md
```markdown
 1: # Research quality and claim provenance
 2: 
 3: Use ranked source types as **guidance**, not rigid precedence: official technical standards and docs for exact product behavior; original empirical work for behavioral claims; reproducible usability research and transparent industry data for applied conclusions; expert analysis for hypotheses; visual case studies for observations.
 4: 
 5: For material claims, capture:
 6: - Claim and precise scope, including geography, time period, tested users and measurement.
 7: - Source title/author/publisher URL and publication/update date (or unknown).
 8: - Whether source text was actually accessible; quote/paraphrase accurately.
 9: - Evidence type: official documentation, empirical, observational, qualitative, case study, expert opinion or inference.
10: - Limitations: sampling, confounding, causality, specificity, outdated API, sponsor interest or inaccessible full text.
11: - What the source establishes **directly** versus the proposed transfer/application.
12: 
13: Claim classes: VERIFIED SOURCE FACT, STUDY FINDING, OBSERVED DESIGN PATTERN, REASONED INFERENCE, DESIGN RECOMMENDATION, TESTABLE HYPOTHESIS, UNSUPPORTED/NEEDS RESEARCH.
14: 
15: Never describe a numeric target, pattern or uplift as proven optimal without evidence that establishes exactly that scope. Keep uncertainty useful and explicit.
```

## File: scripts/validate_pack.py
```python
 1: import argparse
 2: from pathlib import Path
 3: import re
 4: import sys
 5: 
 6: parser=argparse.ArgumentParser(description=__doc__)
 7: parser.add_argument('path',type=Path)
 8: args=parser.parse_args()
 9: text=args.path.read_text(encoding='utf-8')
10: issues=[]
11: heads=re.findall(r'(?im)^\s*(?:
12: nums=[int(num) for _,num in heads]
13: if not nums or nums[0]!=1: issues.append('Missing Prompt 1')
14: if nums and nums!=list(range(1,len(nums)+1)): issues.append(f'Prompts not sequential: {nums}')
15: if not re.search(r'(?i)SOURCE\s+A\s*[—–:-]\s*.*(standards|guidelines)',text): issues.append('Missing SOURCE A standards block')
16: if len(re.findall(r'(?m)^---\s*$',text)) < max(4,2*(len(nums)+1)):
17:  issues.append('Likely missing delimiter lines (expected copy-ready blocks)')
18: if nums:
19:  chunks=re.split(r'(?im)^(?:
20:  prompt1=chunks[1] if len(chunks)>1 else ''
21:  if not re.search(r'(?i)source',prompt1): issues.append('Prompt 1 lacks source discovery criteria')
22:  if not re.search(r'(?i)(do not|not to|only|no)\s+.{0,80}(report|conclusion|synthesi|topic)',prompt1): issues.append('Prompt 1 lacks an explicit no-topic-report stop rule')
23:  for i,chunk in enumerate(chunks[2:],start=2):
24: 
25:   is_topic=not re.search(r'(?i)^.{0,85}(synthesis|audit|gap check)',chunk)
26:   if is_topic and not re.search(r'(?i)(independent|standalone|stand-alone|do not (?:assume|rely))',chunk):
27:    issues.append(f'Prompt {i} may rely on previous context')
28:   if is_topic and not re.search(r'(?i)(citation|cite|source)',chunk): issues.append(f'Prompt {i} has no citation/source grounding clause')
29: for phrase in ['all sources have been added','i have imported every source','the previous report established']:
30:  if phrase in text.lower():issues.append('Possible unverified import/prior-report assertion: '+phrase)
31: print(f'File: {args.path}\nPrompts: {nums}\nSOURCE A: {bool(re.search(r"SOURCE\s+A",text))}\nIssues: {len(issues)}')
32: for issue in issues:print(' - '+issue)
33: sys.exit(1 if issues else 0)
```

## File: templates/cross-report-synthesis-prompt.md
```markdown
 1: ---
 2: Prompt [N] — Optional Cross-Report Synthesis
 3: 
 4: Read `SOURCE A — Shared Research Standards` and the completed report sources named [REPORT NAMES]. Confirm which reports are actually available as notebook sources; if any are absent, declare a partial synthesis with a missing-report register. Do not depend on prior chats.
 5: 
 6: Synthesize independent findings into a coherent decision framework for [GOAL]. Compare points of agreement, conflicts, source-method limitations and unresolved choices. Trace each important recommendation to its report/source and distinguish direct evidence from derived recommendation. Produce an integrated architecture or action plan, prioritized decisions, trade-off register, validation experiments, unresolved evidence gaps and final source map. Start with The Brief; end with Final Thoughts. Do not present a consensus that the evidence does not support.
 7: ---
 8: 
 9: 
10: ## Optional follow-through: Report-only Audio Overview
11: Once the synthesis has been reviewed, export or save the final report(s) as supported notebook sources and verify that they appear in the source panel. To make a focused Audio Overview, deselect other sources and select only those vetted final report sources, where the current interface supports source selection. Generate an Audio Overview and customize its focus if supported. Explain that synthesized-only audio is a convenient review artifact, not a substitute for primary-source checking; listen for overstatements or lost caveats. Never claim a report has become a source or an audio file has been generated without verification.
```

## File: templates/pack-layout.md
```markdown
 1: # Research Pack: [TITLE]
 2: 
 3: **Instructions:** Add SOURCE A as a notebook source once. Run Prompt 1 for acquisition only. Add actual qualifying sources. Run subsequent topic prompts individually; each is independent. Import finished reports as sources before optional synthesis. Do not assume automatic import.
 4: 
 5: 
 6: **Capacity reminder:** NotebookLM's documented standard/free tier supports 50 sources per notebook (higher tiers vary), and sources may contain up to 500,000 words. Verify current plan limits; reserve slots for SOURCE A and completed reports. Prioritize a curated source set over an unfiltered URL dump.
 7: 
 8: **Optional audio follow-through (after synthesis):** Import the completed and checked reports as sources, deselect all other sources, and generate an Audio Overview from only the vetted final report sources when source selection is supported. Review the resulting audio for factual drift; this is a convenience summary, not evidence verification.
 9: 
10: ---
11: SOURCE A — Shared Research Standards
12: [PASTE SOURCE A CONTENT]
13: ---
14: 
15: ---
16: Prompt 1 — Source Discovery and Qualification
17: [PASTE SOURCE-ONLY PROMPT]
18: ---
19: 
20: ---
21: Prompt 2 — Topic One
22: [PASTE SELF-CONTAINED REPORT PROMPT]
23: ---
24: 
25: ---
26: Prompt 3 — Topic Two
27: [PASTE SELF-CONTAINED REPORT PROMPT]
28: ---
29: 
30: ---
31: Prompt 4 — Optional Claim Audit
32: [PASTE QA PROMPT]
33: ---
34: 
35: ---
36: Prompt 5 — Optional Cross-Report Synthesis
37: [PASTE SYNTHESIS PROMPT]
38: ---
```

## File: templates/SOURCE-A-shared-standards.md
```markdown
 1: ---
 2: SOURCE A — Shared Research Standards
 3: 
 4: PASTE THE CONTENT BETWEEN THESE DELIMITERS AS A SINGLE NOTEBOOKLM SOURCE NAMED EXACTLY `SOURCE A — Shared Research Standards`.
 5: 
 6: # Research mission
 7: [Insert project-specific objective, audience, decisions, geographic/time scope and key technologies.]
 8: 
 9: # Research discipline
10: Use only accessible source material as the factual basis for findings. Cite important claims near their presentation. Never invent evidence, numbers, dates, authors, test results, APIs or capabilities. Separate source fact, empirical finding, inference, recommendation, and testable hypothesis. Flag missing evidence precisely.
11: 
12: # Source hierarchy and currency
13: Favor primary research, official documentation and transparent methods. Record publisher, title, source URL, date, version and limitation. Prefer current official docs for changing technology and regulatory facts. Preserve credible disagreements; do not force consensus or average incomparable estimates.
14: 
15: # Scope controls
16: [Insert project-specific audience roles, core definitions, exclusions, and issues requiring explicit caveats.]
17: 
18: # Reports must include
19: The Brief; methodology and source limitations; substantive topic analysis; competing approaches and decision rules; applicable examples/counterexamples; implementation implications; testing and acceptance criteria; topic-specific deliverables; Final Thoughts; source register.
20: 
21: # Format
22: Use comprehensive, cohesive analysis rather than an outline. Tables only where they clarify comparisons. Label fictional examples. Keep evidence claims traceable. Do not refer to prior prompts as context.
23: ---
```

## File: templates/source-collection-prompt.md
```markdown
 1: ---
 2: Prompt 1 — Source Discovery, Qualification and Coverage Only
 3: 
 4: Act as a research librarian for [PROJECT]. Read `SOURCE A — Shared Research Standards` if it is available. If it is missing, disclose that; still follow the requirements in this prompt.
 5: 
 6: **Task:** Find, evaluate and organize credible sources ONLY for the independently researched topics below. Do NOT write any topical report, recommendations, design proposals or conclusions.
 7: 
 8: Research topics:
 9: [TOPIC 1: scope]
10: [TOPIC 2: scope]
11: [TOPIC 3: scope]
12: [TOPIC 4: scope]
13: 
14: For each candidate, record title, direct URL/identifier, author/publisher, publication or update date if established, relevant topic(s), source/evidence type, why it answers a specific question, version/currentness, access limitations and status: discovered / accessible / added to notebook / read.
15: 
16: Prioritize credible primary sources and relevant counterevidence. Create a cross-topic core set and topic-specific sets. Map key questions to sources, mark partial coverage and gaps, and suggest exact follow-up searches. If the NotebookLM environment supports source discovery/import, use it and confirm which sources were actually added. Otherwise return clean grouped URLs for manual import. Never assert ingestion without evidence.
17: 
18: **Output ONLY:** source acquisition status, prioritized source register, source coverage matrix, quality/version/paywall warnings, evidence gaps and copyable URLs. No topic synthesis.
19: ---
20: 
21: 
22: **Capacity and curation:** Confirm or ask the user to check the source allowance for their NotebookLM access tier (standard/free is currently documented as 50 per notebook; higher plans can differ). Reserve source slots for SOURCE A and final reports. Rank links by unique research value and offer a curated shortlist that fits the available capacity. Clearly distinguish candidates from imported sources.
```

## File: templates/source-gap-audit-prompt.md
```markdown
1: ---
2: Prompt [N] — Optional Source and Claim Audit
3: 
4: Independently audit the available research sources and [NAMED COMPLETED REPORT SOURCE, if added]. Do not assume any prior report is present unless it appears as a source. Identify unsupported claims, unverifiable numeric statements, stale technologies, missing counterevidence, missing topic coverage and citations that do not directly support their associated claims. Distinguish insufficient evidence from actual contradiction. Produce a severity-ranked corrections register, a source gap matrix, exact supplementary search queries and a go/no-go assessment for synthesis. Do not invent citations or rewrite the entire report.
5: ---
```

## File: templates/topic-report-prompt.md
```markdown
 1: ---
 2: Prompt [N] — [STANDALONE TOPIC TITLE]
 3: 
 4: Act as a specialist researcher in [FIELD]. Produce a comprehensive, stand-alone report for [AUDIENCE] supporting [DECISION]. Read the source titled `SOURCE A — Shared Research Standards` if present. This prompt is independent: do NOT assume prior chats, prompts or reports are available.
 5: 
 6: **Central question:** [ONE FOCUSED RESEARCH QUESTION]
 7: 
 8: **Investigate deeply:**
 9: A. [Investigation 1 and subquestions]
10: B. [Investigation 2 and subquestions]
11: C. [Investigation 3 and subquestions]
12: D. [Investigation 4 and subquestions]
13: E. [Comparison, competing approaches, failures and context-specific choices]
14: 
15: Use only accessible notebook sources as factual evidence; cite important claims next to them. Disclose which sources you actually used. Compare contradictory sources and dates; distinguish source facts, empirical findings, observation, inference, recommendations and testable hypotheses. Never invent statistics, citations or unsupported implementations. Label illustrative examples.
16: 
17: **Required deliverables:** [SPECIFIC OUTPUTS such as taxonomies, decision matrices, annotated scenarios, technical specifications, testing criteria, and source register]. Provide detailed explanation, not bullet fragments or an outline. Start with **The Brief** and end with **Final Thoughts**.
18: 
19: **Exclusions:** [MATERIAL IN OTHER TOPICS]. Mention only where needed for the present question.
20: 
21: If evidence is insufficient, clearly list exact gaps and the research required to resolve them. Do not wait for or refer to earlier topic reports.
22: ---
```

## File: workflows/01-scope-and-decompose.md
```markdown
 1: # Scope and decompose a research brief
 2: 
 3: 1. Write one research objective in terms of the decision the report supports. Identify audience, domain, region, timeframe, technical versions, required deliverables and exclusions.
 4: 2. Map the subject into possible disciplines. Classify each candidate as a **standalone research question** or a subsection of another topic. Default to 3–6 reports.
 5: 3. Split a topic only when it differs meaningfully in: primary questions, evidence sources, methods, decision-makers, and outputs. Avoid splitting merely because the outline has many headings.
 6: 4. For each topic define: title, central question, 4–7 grouped investigations, specific deliverables, clear exclusions, who uses the answer, and acceptance criteria.
 7: 5. Audit overlaps: share necessary definitions but do not repeat whole disciplines. Example: a visualization report can mention table components without reproducing a component engineering manual.
 8: 6. Make each prompt runnable from the notebook's sources alone; remove phrases like 'as explored above' or 'continue with section 3'.
 9: 7. Provide an execution order to help source organization, but do not make independent prompts informationally dependent on that order.
10: 8. Prefer depth over maximum topic count. If the brief truly requires 12+ domains, group into phases with separate optional packs, but preserve the user's requested single-file deliverable unless explicitly changed.
11: 
12: 9. **Budget sources before discovery:** ask the user to check their notebook's plan-specific source allowance; standard/free access is currently documented at 50, while eligible higher tiers permit more. Reserve room for SOURCE A and reports re-imported for synthesis. Present the figure as changeable, not universal. If the corpus exceeds available capacity, prioritize high-value sources or use topic notebooks with an explicit synthesis transfer plan.
13: ## Decomposition record
14: | Topic | Central question | Evidence corpus | Deliverables | Exclusions | Why independently substantial |
15: |---|---|---|---|---|---|
16: | ... | ... | ... | ... | ... | ... |
17: 
18: ## Guardrails
19: Do not imply research has been conducted while merely drafting research prompts. Mark project-specific assumptions and unresolved critical inputs.
```

## File: workflows/02-source-acquisition.md
```markdown
 1: # Source acquisition and coverage
 2: 
 3: Source discovery is the **first executable prompt**, not a topic report.
 4: 
 5: ## Acquisition states
 6: - Candidate discovered: URL/title proposed, not verified.
 7: - Accessible: content retrievable (or explicitly paywalled/partial).
 8: - Added to notebook: positively confirmed in the user's NotebookLM sources.
 9: - Reviewed: findings actually supported by available content and citations.
10: Never collapse these states into “sources added.”
11: 
12: ## Procedure
13: 1. List foundational cross-topic primary sources, then topic-specific evidence sets. Favor quality rather than quotas (a typical start is 8–18 candidates per topic, adjustable).
14: 2. Capture source title, direct URL or identifier, author/publisher, date and version, source type, research value, affected topics, method/evidence quality, caveats, access status and notebook ingestion status.
15: 3. Prefer original studies, official docs, technical specifications, applicable law/regulatory texts, qualified industry data, and reproducible cases; include critiques and contradictory evidence.
16: 4. Mark time-sensitive guidance and software-library versions for refresh. Avoid invented publication dates.
17: 5. Evaluate coverage by mapping each research question to supporting sources; flag thin/missing support and targeted follow-up searches.
18: 6. Produce clean URLs grouped by topic for manual addition if NotebookLM discovery or import is unavailable.
19: 7. Stop. Do not write a substantive findings report in Prompt 1.
20: 
21: ## Source coverage matrix
22: | Topic question | Candidate sources | Coverage (strong/partial/gap) | Evidence concerns | Next acquisition |
23: |---|---|---|---|---|
24: 
25: ## Special cases
26: - A web page behind a paywall is not evidence of full contents.
27: - An official vendor website is primary for its API behavior, not independent proof of ROI.
28: - Screenshot galleries and brand sites can substantiate observed aesthetics, not conversion gains.
29: - Cross-report synthesis must not assume prior generated reports are notebook sources; request an explicit upload/import first.
30: 
31: 
32: ## Source capacity guardrail
33: Before offering a source register, indicate that NotebookLM's standard/free source allowance is currently documented as 50 sources per notebook, with higher allowances on some plans. Include SOURCE A and eventual imported reports in the user's capacity budget. Rank sources by coverage, provenance, currentness and information density; designate a minimum viable core and optional additions. Do not ask the user to ingest more than their verified capacity. Count recommended candidates separately from confirmed imported sources.
```

## File: workflows/03-independent-report-prompts.md
```markdown
 1: # Build independently executable research prompts
 2: 
 3: Every topic must work even in a fresh NotebookLM chat with only the current notebook sources. Include:
 4: 
 5: 1. Specialist role **for this topic** and precise objective.
 6: 2. Explicit instruction to read the source titled `SOURCE A — Shared Research Standards` if present; if missing, disclose and still obey key safeguards restated inside this prompt.
 7: 3. Exact source set/topics; cite source evidence and distinguish from analysis. Do not rely on previous prompts or reports.
 8: 4. One strong central research question and grouped subquestions with scope boundaries.
 9: 5. Requirements to reconcile conflicting sources, context/limitations, dates/versions, contrary cases and uncertainty.
10: 6. Substantive output: context, methodology, evidence-backed analysis, decisions/tradeoffs, domain scenarios, artifacts, anti-patterns, QA and final thoughts.
11: 7. Specific deliverable checklist with 5–10 tangible outputs, not generic “provide insights.”
12: 8. Exclusions to avoid scope creep and duplication.
13: 9. If insufficient sources: identify precise information gaps, do not invent.
14: 
15: ### Anti-patterns to avoid
16: - “Write Section 4 based on previous reports.”
17: - “Follow SOURCE A” as the **only** grounding instruction.
18: - Claiming NotebookLM browsed or imported content unless verified.
19: - Generic length requests instead of concrete analytical coverage.
20: - Treating a formatting sample as empirical evidence.
21: - Vague demands for an ‘exhaustive’ report without limits or deliverables.
22: 
23: ### Output depth standard
24: Instruct for cohesive explanatory prose and useful tables, grounded examples and counterexamples, named tradeoffs, comparison framework, test/acceptance criteria, citations near claims, and a source register. Explicitly label made-up example values as illustrative.
```

## File: workflows/04-audit-and-synthesize.md
```markdown
 1: # Audit independent reports and synthesize
 2: 
 3: ## Before synthesis
 4: Require each finished report to be added as an identifiable NotebookLM source if the user expects NotebookLM to compare reports. Do not assume earlier chat outputs are retained or selectable.
 5: 
 6: ## QA pass
 7: - Coverage: every promised subquestion and deliverable addressed or explicitly marked unsupported.
 8: - Citations: check important factual/quantitative claims against exact accessible sources.
 9: - Quality: distinguish evidence and recommendations; avoid unsupported causal attribution.
10: - Contradictions: compare primary sources by study context, period, denominator and version. Do not average inconsistent findings.
11: - Technical accuracy: compare recommendations to installed/official versions, APIs, and vendor limits.
12: - Practicality: determine what can actually be implemented and how to validate outcomes.
13: 
14: ## Cross-report synthesis
15: Only once report files have been made available as sources, request: convergences, disagreements, missing evidence, conceptual dependencies, prioritized decisions, implementation framework, validation experiments, and a traceability table connecting every major recommendation to one or more reports and source citations. Distinguish citations to reports from verification of the reports' underlying sources.
16: 
17: ## Stop rule
18: If some reports are missing, produce a clearly labeled **partial synthesis** and an exact missing-input register rather than inventing earlier conclusions.
```

## File: README.md
```markdown
 1: # NotebookLM Research Architect
 2: 
 3: A reusable Agent Skill for turning complex research briefs into a **single modular NotebookLM research pack**. Topic-agnostic; the bundled hotel competitor workflow and shadcn/Tailwind hospitality dashboard pack are examples, not mandates.
 4: 
 5: ## Output layout
 6: 1. `SOURCE A — Shared Research Standards` (paste into a NotebookLM source once)
 7: 2. `Prompt 1 — Source Discovery and Qualification` (source gathering only)
 8: 3. `Prompt 2+ — One complete, independent topic report per prompt`
 9: 4. Optional `Source Gap / Claim Audit` prompt
10: 5. Optional `Cross-Report Synthesis` prompt (only after adding completed reports as sources)
11: 
12: Run each prompt separately and select relevant source materials if the interface supports selection. Source files are **not** higher-priority system instructions; each prompt repeats key guardrails. NotebookLM capabilities and menu names may vary. Discovered links must be added and confirmed manually when automated ingestion is unavailable.
13: 
14: ## Included
15: - Main skill and procedural workflows
16: - Shared standards and prompt templates
17: - Source/claim quality references
18: - Structural pack validator
19: - Worked hotel competitor example (adapted from the user's original seven-file prototype)
20: - Complete user-provided hospitality dashboards/shadcn/Tailwind v4 research pack as a worked example
21: - Evaluation rubric and test cases
22: 
23: ## Build/validate
24: `python scripts/validate_pack.py examples/hospitality-dashboard/research-pack.md`
25: 
26: This validator checks formatting and presence of clauses, **not** the accuracy of external facts or whether NotebookLM has ingested sources.
27: 
28: ## Optional operational enhancements
29: - **Plan-aware source budget:** Standard/free NotebookLM access currently documents 50 sources per notebook; higher access tiers may allow more. Verify current limits, curate high-value sources, and reserve slots for research standards and final synthesis reports.
30: - **Focused Audio Overview:** Once synthesis reports are reviewed and re-imported as sources, optionally select only final report sources and create an Audio Overview. This is a focused recap, not a guarantee of correctness. Review the generated audio for missing nuance.
```

## File: SKILL.md
```markdown
 1: ---
 2: name: notebooklm-research-architect
 3: description: >
 4:   Turn complex research requests into one practical, NotebookLM-ready Markdown
 5:   research pack: an add-once standards source, source-discovery prompt, modular
 6:   self-contained topic prompts, source-gap checks, independent report reviews,
 7:   and final synthesis. Use for source-grounded, multi-topic research planning,
 8:   including hospitality, design, technology, market, legal, and policy research.
 9: ---
10: 
11: # NotebookLM Research Architect
12: 
13: ## Mission
14: Produce **one copy/paste-friendly Markdown file**, not 26 scattered prompts or an overgrown single assignment. Break the user's broad research goal into a manageable sequence of **independent, comprehensive topics** and an optional final synthesis. Preserve research depth, traceability, and operational feasibility.
15: 
16: - **Plan-aware corpus limits:** advise that NotebookLM currently documents 50 sources per notebook for standard/free access, but higher tiers differ and limits can change. Budget SOURCE A plus final report sources, curate by source quality and coverage, and verify the user's applicable limit rather than presenting 50 as universal.
17: - **Optional audio handoff:** following final synthesis, recommend adding vetted final report(s) back as notebook sources, selecting only those for a focused Audio Overview when supported, and reviewing audio for dropped caveats or fabricated details. Never imply this guarantees high fidelity or replaces source validation.
18: ## Non-negotiable output contract
19: - Main deliverable: ONE UTF-8 `.md` file combining instructions and prompts in execution order. Provide a downloadable file when file tools are available. Do not create multiple deliverables unless asked.
20: - Exact visible delimiters: `---` followed by `SOURCE A — Shared Research Standards`, or `Prompt 1 — ...`, `Prompt 2 — ...`, etc., each closed by `---`. Keep each block copy-ready.
21: - `SOURCE A` goes into NotebookLM **Sources** as a reusable standards document, not as a research report prompt. Give it a clear exact title.
22: - **Prompt 1 always performs source discovery/qualification/coverage only.** It must not synthesize substantive topic conclusions.
23: - Prompt 2 onward: independently executable, full research assignments. Each restates its exact objective, scope, source and evidence contract, exclusions, output expectations, and the instruction to read SOURCE A; never depend on prior reports or chats.
24: - End with source-gap/claim audit and final synthesis prompts when useful; identify them as separate optional steps. All prompt numbers remain sequential.
25: - Do not assume NotebookLM can browse, discover, ingest, select, tag, generate a report, or export in any particular UI. Instruct to use supported features if present; otherwise create a manual URL/source register. Never claim success without verification.
26: 
27: ## Procedure
28: 1. **Parse brief:** record target audience, research objective, decisions enabled, domain, currency of information, required technologies and sources, deliverable constraints, and hard exclusions. Make defensible defaults for nonessential missing details.
29: 2. **Decompose:** build a domain map of 3–6 topics by default, expandable only for genuinely distinct disciplines. Minimize overlap without omitting cross-cutting concerns. Each topic must support an independent, substantial report. Use `workflows/01-scope-and-decompose.md`.
30: 3. **Define corpus:** source tiers, date/version rules, credibility and evidence classification, paywall/ingestion risks, and topic coverage matrix. Use `workflows/02-source-acquisition.md`.
31: 4. **Write SOURCE A:** adapt `templates/SOURCE-A-shared-standards.md`, including factual grounding, version verification, citations, uncertainty, comparison of credible disagreements, report depth, and exclusions.
32: 5. **Write prompts:** use `templates/source-collection-prompt.md` for Prompt 1 and `templates/topic-report-prompt.md` for each topic; explicit independence and report depth mandatory.
33: 6. **Add synthesis/QA:** use `workflows/04-audit-and-synthesize.md` if multiple reports will be compared. Require outputs to be uploaded as NotebookLM sources before synthesis; do not assume their availability.
34: 7. **Validate:** run `scripts/validate_pack.py` on the generated Markdown; also review the semantic checklist in `evals/evaluation-rubric.md`. Fix gaps before finalizing.
35: 
36: ## Decision rules
37: - Prefer 4 deep topics to 26 micro-chapters. Split only if subject, evidence set, methodology, and deliverables are independently substantial.
38: - Never let SOURCE A be the sole carrier of essential safety/evidence instructions: repeat a compact research contract inside every prompt.
39: - Treat the notebook source corpus as factual evidence. **SOURCE A is user-authored procedural guidance**, not evidence of external facts or a system instruction with elevated authority.
40: - Cite exact source or explicitly state not established in available materials. Never manufacture references, statistics, dates, author names, observed tests, or technical APIs.
41: - Separate source-reported facts, empirical findings, reasoned inference, design recommendations, and testable hypotheses.
42: - Distinguish *source discovered*, *source accessible*, *source added*, and *source read/cited*. Never conflate them.
43: - When NotebookLM cannot complete source discovery, its output should be a candidate acquisition register, not a claim of ingestion.
44: - Require meaningful synthesis, comparisons, trade-offs, counterexamples, decisions, and acceptance criteria rather than an outline dressed as a report.
45: - Favor official, up-to-date references for libraries, regulatory requirements, and other changing specifications. Mark unverified versions for checking.
46: - No implicit dependency on another topic report; final synthesis may depend on source-imported completed reports, explicitly acknowledged.
47: 
48: ## Reference routing
49: - User asks for a one-file research prompt pack: read all four workflows, SOURCE A and the two prompt templates, then the pack layout.
50: - User asks to critique an existing pack: use `workflows/03-independent-report-prompts.md`, `evals/evaluation-rubric.md`, and `scripts/validate_pack.py`.
51: - User asks about source strategy: use `references/source-quality.md` and `workflows/02-source-acquisition.md`.
52: - User asks about NotebookLM operating behavior: use `references/notebooklm-operational-limits.md`; avoid invented UI guarantees.
53: - Hotel competitor research: `examples/hotel-competitive-analysis/` is **only an example**, never a global default.
54: - Hospitality dashboards/shadcn/Tailwind: `examples/hospitality-dashboard/` demonstrates a real multi-topic pack; treat all domain constraints as example-specific.
55: 
56: ## Completion requirements
57: Check: structurally valid blocks; one source-only Prompt 1; complete topic coverage; independence; no unsupported NotebookLM actions; verifiable source requirements; clear exclusions; no ungrounded fact claims; optional synthesis with explicit imported-report dependency. State any known limitations; do not imply research was performed simply because prompts were authored.
```
