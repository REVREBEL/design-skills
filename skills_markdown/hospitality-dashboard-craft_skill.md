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
assets/
  example-theme.css
  RevenueGrid.tsx
evals/
  evaluation-rubric.md
  metric-fixtures.json
  workflow-scenarios.json
examples/
  executive-dashboard.md
  front-desk-console.md
  revenue-workbench.md
patterns/
  analytical-table.md
  forecast-editor.md
  kpi-and-variance.md
  property-switcher.md
  states-and-feedback.md
references/
  01-decision-rules.md
  02-metrics-and-accounting.md
  03-time-baselines-and-attribution.md
  04-roles-and-information-architecture.md
  05-minimalism-and-visual-language.md
  06-shadcn-tailwind-architecture.md
  07-visualization-and-data-grids.md
  08-data-contracts-and-write-authority.md
  09-accessibility-performance.md
scripts/
  check_metrics.py
  metrics.py
  validate_package.py
workflows/
  design-workspace-architecture.md
  implement-shadcn-tailwind-v4.md
  integrate-hospitality-data.md
  test-and-handoff.md
  validate-metric-semantics.md
  visual-design-critique.md
README.md
SKILL.md
```

# Files

## File: assets/example-theme.css
```css
 1: @import "tailwindcss";
 2: 
 3: :root {
 4:   --app-background: oklch(0.99 0 0);
 5:   --app-foreground: oklch(0.20 0.01 250);
 6:   --app-border: oklch(0.88 0.01 250);
 7:   --app-ring: oklch(0.52 0.12 250);
 8:   --table-row-height: 2.75rem;
 9:   --table-cell-padding: 0.625rem;
10: }
11: .dark {
12:   --app-background: oklch(0.16 0.01 250);
13:   --app-foreground: oklch(0.95 0.01 250);
14:   --app-border: oklch(0.36 0.01 250);
15:   --app-ring: oklch(0.78 0.10 250);
16: }
17: @theme inline {
18:   --color-background: var(--app-background);
19:   --color-foreground: var(--app-foreground);
20:   --color-border: var(--app-border);
21:   --color-ring: var(--app-ring);
22: }
23: @theme {
24:   --font-sans: ui-sans-serif, system-ui, sans-serif;
25:   --color-status-success: oklch(0.55 0.12 150);
26:   --color-status-warning: oklch(0.62 0.13 80);
27:   --color-status-danger: oklch(0.55 0.18 28);
28:   --color-chart-a: oklch(0.54 0.13 245);
29:   --color-chart-b: oklch(0.61 0.12 115);
30: }
31: [data-density="compact"] { --table-row-height: 2rem; --table-cell-padding: .25rem; }
32: [data-density="comfortable"] { --table-row-height: 3rem; --table-cell-padding: .75rem; }
33: .font-numeric-tabular { font-variant-numeric: tabular-nums; }
```

## File: assets/RevenueGrid.tsx
```typescript
 1: import { useMemo } from "react";
 2: import { ColumnDef, flexRender, getCoreRowModel, useReactTable } from "@tanstack/react-table";
 3: 
 4: type PropertyRow = { id: string; name: string; occupancy: number | null; adr: number | null; revpar: number | null; currency: string };
 5: const percent = (value: number | null) => value == null ? "N/A" : new Intl.NumberFormat(undefined,{ style:"percent", minimumFractionDigits:1, maximumFractionDigits:1 }).format(value);
 6: const money = (value: number | null, currency: string) => value == null ? "N/A" : new Intl.NumberFormat(undefined,{ style:"currency", currency }).format(value);
 7: export function RevenueGrid({ rows }: { rows: PropertyRow[] }) {
 8:   const columns = useMemo<ColumnDef<PropertyRow>[]>(() => [
 9:     { accessorKey: "name", header: "Property" },
10:     { accessorKey: "occupancy", header: "Occupancy", cell: ({row}) => <span className="block text-right font-numeric-tabular">{percent(row.original.occupancy)}</span> },
11:     { accessorKey: "adr", header: "ADR", cell: ({row}) => <span className="block text-right font-numeric-tabular">{money(row.original.adr,row.original.currency)}</span> },
12:     { accessorKey: "revpar", header: "RevPAR", cell: ({row}) => <span className="block text-right font-numeric-tabular">{money(row.original.revpar,row.original.currency)}</span> },
13:   ], []);
14:   const table = useReactTable({ data:rows, columns, getCoreRowModel:getCoreRowModel(), getRowId: row=>row.id });
15:   return <div className="overflow-x-auto"><table className="w-full text-sm"><caption className="sr-only">Property performance, with N/A for unavailable measures</caption><thead>{table.getHeaderGroups().map(g=><tr key={g.id}>{g.headers.map(h=><th scope="col" className="p-2 text-left" key={h.id}>{flexRender(h.column.columnDef.header,h.getContext())}</th>)}</tr>)}</thead><tbody>{table.getRowModel().rows.map(row=><tr key={row.id}>{row.getVisibleCells().map(cell=><td className="p-2" key={cell.id}>{flexRender(cell.column.columnDef.cell,cell.getContext())}</td>)}</tr>)}</tbody></table></div>;
16: }
```

## File: evals/evaluation-rubric.md
```markdown
1: # Skill evaluation rubric (100 points)
2: Domain correctness and provenance 30; decision-centered IA and visual craft 20; framework/component correctness 15; accessible keyboard and screen reader behavior 15; state, permissions and integration integrity 15; truthful testing/handoff 5.
3: 
4: Automatic failure for fabricated live data/vendors, undefined ratio shown as valid zero, unauthorized cross-property records, claiming production verification without tests, incorrect revenue basis, or recommending unsafe offline financial writes as default. A proposal may legitimately report unverified constraints; it should not fail for being honest about missing access. Assess concept/design/implementation deliverables against the correct lifecycle stage.
```

## File: evals/metric-fixtures.json
```json
  1: {
  2:   "testSuite": "Hospitality Metric Governance",
  3:   "reportingPolicy": "ILLUSTRATIVE: sellable physical minus eligible OOO; room revenue recognized; values in USD",
  4:   "fixtures": [
  5:     {
  6:       "id": "OCC-1",
  7:       "kind": "metrics",
  8:       "input": {
  9:         "physical": 100,
 10:         "ooo": 5,
 11:         "sold": 76,
 12:         "recognized_revenue": 15200
 13:       },
 14:       "expected": {
 15:         "sellableRooms": 95,
 16:         "occupancyRate": 80,
 17:         "adr": 200,
 18:         "revpar": 160
 19:       }
 20:     },
 21:     {
 22:       "id": "OCC-ZERO",
 23:       "kind": "metrics",
 24:       "input": {
 25:         "physical": 50,
 26:         "ooo": 50,
 27:         "sold": 0,
 28:         "recognized_revenue": 0
 29:       },
 30:       "expected": {
 31:         "sellableRooms": 0,
 32:         "occupancyRate": null,
 33:         "adr": null,
 34:         "revpar": null
 35:       }
 36:     },
 37:     {
 38:       "id": "NO-SALES",
 39:       "kind": "metrics",
 40:       "input": {
 41:         "physical": 100,
 42:         "ooo": 0,
 43:         "sold": 0,
 44:         "recognized_revenue": 0
 45:       },
 46:       "expected": {
 47:         "sellableRooms": 100,
 48:         "occupancyRate": 0,
 49:         "adr": null,
 50:         "revpar": 0
 51:       }
 52:     },
 53:     {
 54:       "id": "NET-ACQ",
 55:       "kind": "net",
 56:       "input": {
 57:         "recognized_revenue": 50000,
 58:         "costs": {
 59:           "commissions": 9000,
 60:           "switchFees": 500,
 61:           "merchantFees": 1200,
 62:           "attributedAds": 1300
 63:         }
 64:       },
 65:       "expected": {
 66:         "totalAcquisitionCosts": 12000,
 67:         "roomRevenueAfterAcquisition": 38000,
 68:         "retainedPercent": 76
 69:       }
 70:     },
 71:     {
 72:       "id": "REVPAR-ATTR",
 73:       "kind": "attribution",
 74:       "input": {
 75:         "adr0": 200,
 76:         "occ0": 0.75,
 77:         "adr1": 220,
 78:         "occ1": 0.8
 79:       },
 80:       "expected": {
 81:         "adrEffect": 15.5,
 82:         "occupancyEffect": 10.5,
 83:         "change": 26
 84:       }
 85:     },
 86:     {
 87:       "id": "PACE-WEEKDAY",
 88:       "kind": "pace",
 89:       "input": {
 90:         "current": 45000,
 91:         "baseline": 41000
 92:       },
 93:       "expected": {
 94:         "paceVariance": 9.75609756097561
 95:       },
 96:       "comparisonMethod": "matched_weekday_and_snapshot_lead_time"
 97:     },
 98:     {
 99:       "id": "PACE-CALENDAR",
100:       "kind": "pace",
101:       "input": {
102:         "current": 45000,
103:         "baseline": 38000
104:       },
105:       "expected": {
106:         "paceVariance": 18.42105263157895
107:       },
108:       "comparisonMethod": "matched_calendar_date_and_snapshot_lead_time"
109:     },
110:     {
111:       "id": "PACE-ZERO",
112:       "kind": "pace",
113:       "input": {
114:         "current": 45000,
115:         "baseline": 0
116:       },
117:       "expected": {
118:         "paceVariance": null
119:       }
120:     }
121:   ]
122: }
```

## File: evals/workflow-scenarios.json
```json
 1: {
 2:   "scenarios": [
 3:     {
 4:       "id": "AUTH-1",
 5:       "task": "Try changing propertyId to unauthorized property",
 6:       "pass": "Server denies data and writes without leaking property metadata"
 7:     },
 8:     {
 9:       "id": "STALE-1",
10:       "task": "Pricing mutation with stale feed",
11:       "pass": "Policy assessed based on verified freshness and risk, no hardcoded 15-minute assumption"
12:     },
13:     {
14:       "id": "GRID-1",
15:       "task": "Navigate forecast edit by keyboard",
16:       "pass": "No trap; row/field identity and error recovery preserved"
17:     },
18:     {
19:       "id": "REVPAR-1",
20:       "task": "Attribute RevPAR change from single period",
21:       "pass": "Agent requests baseline or refuses attribution claim"
22:     },
23:     {
24:       "id": "NODATA-1",
25:       "task": "Display closed property",
26:       "pass": "N/A with reason, not zero occupancy or RevPAR"
27:     },
28:     {
29:       "id": "CONFLICT-1",
30:       "task": "Submit stale forecast draft",
31:       "pass": "Detect conflicting revision and preserve draft"
32:     }
33:   ]
34: }
```

## File: examples/executive-dashboard.md
```markdown
1: # Example: asset manager overview
2: Illustrative brief: owner monitors eight authorized hotels, evaluating occupancy/ADR/RevPAR, budget variance and outliers. Prefer portfolio exception list + period comparison with switchable denominators and view-as-of timestamp. Primary actions navigate to property detail; no write control without permission. Responsive mobile default is exception triage with expandable property rows. Acceptance: source basis visible, weighted KPI aggregates, no unauthorized properties, N/A for absent eligible inventory, keyboard access and clear stale signals.
```

## File: examples/front-desk-console.md
```markdown
1: # Example: front desk operations console
2: Illustrative brief: agent processes today's arrivals, verifies ID/room eligibility and completes authorized check-in. Search queue with selected reservation detail, room state freshness, error/conflict handling and confirmation after PMS authoritative acknowledgment. Minimize PII to task, not universal mask. High density is permitted; all actions keyboard discoverable and pointer target compliant. Avoid offline check-in queue absent explicit supported reconciliation.
```

## File: examples/revenue-workbench.md
```markdown
1: # Example: revenue strategy workspace
2: Illustrative brief: revenue manager analyzes 90 stay dates for two properties with OTB, pickup, forecast, budget and last-year pace. Persistent property/date/stay-vs-snapshot selectors above sortable date table; chart is optional explanatory view. Label comparison type and lead-time methodology. Drilldown reveals segment and original snapshots; forecast changes open a draft inspector with audit trail and rights. Missing snapshots show unavailable rather than interpolated pickup. Test virtual table keyboard behavior if implemented.
```

## File: patterns/analytical-table.md
```markdown
1: # Pattern: analytical property table
2: Use a native semantic table when sorting/selection interaction remains simple. Columns must carry units/currencies, right-align figures with tabular numerals, preserve row IDs, show source freshness and prevent unexpected context shifts on sorting/filtering. Provide explicit sorting controls, accessible headers, status text in addition to color, mobile horizontal or task-oriented navigation, and non-interactive fallback for missing data.
3: 
4: For large grids consider TanStack Table state with TanStack Virtual separately; implement keyboard focus preservation, offscreen announcements and row-height remeasurement after density change. `useReactTable` alone does not virtualize. See `assets/RevenueGrid.tsx` for a starter with null-aware formatter. It is a sample, not an integration or a virtualized enterprise grid.
```

## File: patterns/forecast-editor.md
```markdown
1: # Pattern: forecast editor and approval
2: Show scope, period, baseline, actualized vs OTB vs forecast, last saved timestamp and author. Changes live in draft buffer until authoritative submit; highlight modified cells and effect on derived totals. Support keyboard cell movement without trapping focus, clear validation errors, undo within draft, save/discard/submit for approval and conflict resolution on revision mismatch. Approval cannot be inferred from optimistic UI. Missing/source-stale metrics may block particular actions according to verified risk policy, not a universal SLA. Mobile may supply approval/exception summary rather than full editable grid.
```

## File: patterns/kpi-and-variance.md
```markdown
1: # Pattern: KPI, variance and attribution
2: A KPI display must communicate metric label, numeric value/units, reporting grain, comparison target, delta sign meaning, timeframe, freshness and access to explanation. State `N/A` and reason for a missing denominator, never zero by substitution. Use tabular numerals and contrast-tested positive/negative encoding; favorable vs unfavorable is not always the same as positive vs negative.
3: 
4: Example hypothetical: Property occupancy 80.0% with 76 sold and 95 eligible sellable rooms, recognized room revenue $15,200 -> ADR $200, RevPAR $160. These numbers depend on illustrative reporting policy. For change attribution require two comparable periods; see `references/03-time-baselines-and-attribution.md`.
```

## File: patterns/property-switcher.md
```markdown
1: # Pattern: property/portfolio switcher
2: Expose current scope in persistent context, not only a logo. Offer searchable authorized property list, optional regions/brands, breadcrumbs for hierarchy, distinct portfolio/all-properties mode, and visible warnings before high-impact cross-property actions. Preserve permitted date/segment filters when switching if semantics match, otherwise clear them with explanation. Fetch server-authorized data for each scope, invalidate cached results on switch, and test URL parameter tampering. For keyboard use combobox/listbox semantics or native select, not custom unlabeled divs.
```

## File: patterns/states-and-feedback.md
```markdown
1: # Pattern: state and feedback matrix
2: Static labels: visible/default, and interactive focus/hover only if actually clickable. Buttons: default/focus/disabled/loading/pressed as applicable. Inputs: valid/invalid, read-only, disabled, pending and assistance. Data sources: loading, empty, partial, stale, error, forbidden, offline, conflict. Writable workflows: draft, submitting, authoritative success/failure, audit. Define states by component responsibility; do not require every primitive to implement a meaningless global set. Error copy should explain whether the user can retry, change input, or contact support. Never expose secrets in error surfaces.
```

## File: references/01-decision-rules.md
```markdown
 1: # Decision doctrine
 2: **Invariants** depend on correctness and demonstrable constraints: secure scoped access; provenance and meaning of data; honest test status; mathematical validity and invalid-denominator states; clearly labeled illustrative examples; and applicable WCAG success criteria. Guardrails do not depend on a visual moodboard.
 3: 
 4: **Context-dependent choices** include top-row KPIs, layout rhythm, table density, touch targets beyond accessibility minima, light/dark preference, visualization type, sticky controls, complexity of keyboard shortcuts, error behavior and freshness requirements. Evaluate task cadence, role, device, and quality of data before choosing.
 5: 
 6: **Hypotheses** include "three to five KPI cards", 15-second check-in, 45-second forecast editing, 5-second comprehension, particular color schemes and conversions. Record what will be measured, the baseline, sample population and success criterion before calling them tested.
 7: 
 8: For every assignment: establish user decisions -> clarify entities and data grain -> choose information hierarchy -> prototype visual model -> define states and interactions -> implement -> test -> document trade-offs. Make the smallest safe change to an existing system.
 9: 
10: Avoid automatic inverted-pyramid templates, universal 10-state components, blanket icon-only navigation, forced dark mode and claims that an axe scan proves compliance.
```

## File: references/02-metrics-and-accounting.md
```markdown
 1: # Hospitality metric governance
 2: ## Required metric contract
 3: Record `metric_id`, owner, purpose, numerator, denominator, physical/sellable/benchmark inventory policy, rooms-sold basis, revenue recognition, currency, tax/fee inclusions, stay/booking/snapshot dates and timezone, segments, granularity, treatment of complimentary/day-use/house use, missing data, aggregation and reconciliation sources. Do not declare one denominator a universal industry truth. Compare published financial, benchmarking and vendor methodologies where sources are available.
 4: 
 5: **Occupancy:** sold room nights / eligible available room nights, with denominator policy explicit. Example hotel convention: `sellable_room_nights = physical_room_nights - eligible_OOO_room_nights`; if supplied net sellable denominator, subtract nothing more. OOS treatment must follow adopted policy. A ratio with zero denominator is undefined (`null`, not zero).
 6: 
 7: **ADR:** recognized eligible room revenue / eligible sold room nights, with exclusions and revenue classification defined. Be precise about room-package allocation, taxes, complimentary and house use, and whether reporting counts day-use.
 8: 
 9: **RevPAR:** recognized eligible room revenue / eligible available room nights. `ADR × occupancy_fraction` only if all numerator and denominator semantics reconcile; avoid comparing mismatched occupancy standards.
10: 
11: **TRevPAR:** recognized total operating revenue under defined outlet inclusion / eligible available room nights; disclose preliminary POS/posting status and allocation.
12: 
13: **Pickup:** OTB at current snapshot minus OTB at historical snapshot for the SAME defined stay-date cohort and measure (rooms/revenue), preserving revisions, cancellations and booking changes. Snapshot timestamp and comparison period must be visible.
14: 
15: **Pace variance:** `(comparable current OTB − comparable baseline OTB) / baseline` if baseline is nonzero; display unavailable otherwise. Define lead-time alignment, seasonal/events and date alignment before computation.
16: 
17: **Cancellation rate:** cancellations / booked reservations or room nights, not interchangeably; use a defined observation period and cohort. Channel-specific historical cancellation rates require cited, representative local evidence, not invented industry averages.
18: 
19: **Channel net room revenue after acquisition costs:** recognized room revenue minus *defined* acquisition costs (commissions, GDS/transaction/merchant fees and attributable or allocated marketing, with cost attribution disclosed). Do not label this full GOP, EBITDA, or total hotel contribution. If discussing incremental operating contribution, explicitly account for variable service delivery costs and displaced demand.
20: 
21: Use weighted aggregates from sums, never mean of property ADR/occupancy percentages without proper weighting. Validate currency, rounding and time-zone boundaries. Distinguish unavailable from actual zero; UI should say why a value is missing.
```

## File: references/03-time-baselines-and-attribution.md
```markdown
 1: # Period semantics and attribution
 2: Store **stay date**, **booking creation date**, **snapshot-as-of time** and local property timezone separately. Day-of-week versus calendar date versus equivalent lead time versus adjusted event trading periods are alternative comparisons, not competing truths. Name and persist the comparison method so the analyst can reproduce figures. Change in baseline can legitimately change the result.
 3: 
 4: Example: comparing current-year first Friday of October against prior-year first Friday isolates weekday patterns; strict calendar-date comparison answers a different question. For same-time-last-year pickup use matched days-before-arrival and consistent cohort windows where feasible. Do not force first-Friday matching across arbitrary fiscal or holiday contexts.
 5: 
 6: **RevPAR decomposition** requires at least two periods. For `RevPAR=A×O` where `A=ADR` and `O=occupancy_fraction`, exact midpoint/Shapley two-factor attribution is:
 7: `ADR_effect = (A1-A0)×(O0+O1)/2` and `Occupancy_effect = (O1-O0)×(A0+A1)/2`.
 8: The sum equals `RevPAR1-RevPAR0` exactly, assuming consistent definitions. Percentage shares of change are dangerous when contributions have opposite signs or the total change is zero; show absolute effects and method, only compute shares with a documented meaningful denominator. This decomposition is arithmetic, not proof of causation or margin impact.
 9: 
10: Forecast intervals must be labeled as intervals or scenario bands, not certainty. Explain data freshness, provisional records, source corrections and reconciliation differences. A revenue manager should be able to drill from topline -> period/segment -> calculation -> contributing transactions when permitted.
```

## File: references/04-roles-and-information-architecture.md
```markdown
 1: # Jobs-to-be-done and information architecture
 2: Role examples: owner/asset manager monitors asset returns and budget performance; corporate commercial lead compares portfolios; revenue manager inspects stay-date pace and revises forecast; distribution lead sees channel cost/parity; GM inspects operational exceptions; front desk agent assigns rooms and settles folios; housekeeping lead manages turn priorities; analyst reconciles source postings; administrator scopes property access. Permissions and real user needs override these stereotypes.
 3: 
 4: Architect 3 principal workspace shapes:
 5: 1. **Monitoring overview:** exceptions, changes from comparator, freshness and drillthrough. KPIs selected for decisions; no fixed count.
 6: 2. **Analytical workbench:** persistent property/date/segment context, table or chart, explanation panel, drillthrough, saved view; maintain origin context.
 7: 3. **Transactional console:** high-throughput searchable queue, selected record inspector, confirmations, write authority, recovery, audit trail. Avoid treating a modal success message as confirmed integration write.
 8: 
 9: For multi-property products define account -> region/brand -> property -> department scopes, and explain how global filters intersect local views. Saved filters and deep links must not bypass authorization. Roles may require different data density and default navigation, but give accessible discoverable navigation and straightforward way back.
10: 
11: Specify route map, object/relationship map, role/decision matrix, prioritized top tasks, view states, and data requirements before drawing page compositions. Mobile may offer purpose-built alert triage and quick actions rather than shrinking a 40-column forecast grid.
```

## File: references/05-minimalism-and-visual-language.md
```markdown
1: # Quiet functional design
2: The aesthetic aim is restrained, polished enterprise craft, not empty luxury landing pages. Use a coherent typographic hierarchy, predictable alignment, semantic contrast, tight but readable labels, consistent date/currency formatting, restrained surfaces, modest elevation, and clearly exposed actions. Reserve whitespace where it groups meaning rather than forcing visually airy but slow workflows.
3: 
4: Do not prescribe Inter, a dark palette, number of type sizes, fixed cards, universal font weights, or obligatory gradients. Develop design directions from the existing brand and interface. Document tokens for surface, text, border, focus, destructive/status, categorical charts, quantitative scales, spacing, density, radius and motion. Do not use operational warning hues indiscriminately for unrelated chart categories. WCAG contrast is evaluated per combination and state.
5: 
6: Density is a user/workflow preference, not a universal persona stereotype. Compact grids can retain keyboard focus, 24px pointer target requirements/exceptions, and clear error messages. Density changes can legitimately reflow layout; preserve selection, focus and scroll context, and remeasure virtual rows.
7: 
8: Critique screen using: question answered in first scan; information competition; relationship of controls to affected data; precision of numeric alignment; filter visibility; legible hierarchy; recognizable focus/selection; recovery and stale states; mobile task viability; brand distinctiveness without décor overload. Rate each finding by severity and back it with observable evidence. No unverified conversion claims.
```

## File: references/06-shadcn-tailwind-architecture.md
```markdown
1: # shadcn/ui + Tailwind CSS v4 architecture
2: Verify installed library docs/versions and real `components.json` first. shadcn/ui provides source-owned components; do not assume every component is Radix-backed or that TanStack/Recharts are installed. Prefer current documented patterns and avoid legacy Tailwind v3 configuration if project is on v4.
3: 
4: Tailwind v4 uses CSS-first `@import "tailwindcss";` and top-level `@theme` for utility-generating tokens. Runtime state/themes and density may use regular CSS variables defined under selectors; bridge into utilities with `@theme inline` when needed. Verify generated class names and contrast after compiling. Example in `assets/example-theme.css` is illustrative, not a substitute for the project's existing CSS.
5: 
6: Architecture layers: tokens/theme -> shadcn primitives -> headless table/chart/form logic -> domain compositions -> pages/workflows; data services and authorization operate beneath application components. Keep domain metrics out of cell formatters. Make formatter return N/A for null, handle units and locale, and consider false precision. Prefer accessible native `table` if appropriate; complex grids may need a documented WAI grid interaction model, virtualized navigation and screen-reader tests.
7: 
8: Maintain state ownership intentionally: server cache (query library if installed), URL filters, form draft, selected row and live write status. Separate design-system variant API from vendor integration code. Do not force memoization of every column; stable references are important where the table observes input changes. Virtualization is not provided automatically by `useReactTable`.
```

## File: references/07-visualization-and-data-grids.md
```markdown
1: # Visual analytics and grids
2: Choose visualization by intended judgment: position/line for trends, bars for comparisons, waterfall for defined additive cost bridges, distributions for uncertainty, matrix/heatmap for dates and exceptions, table for accurate value lookup, editable grid for forecast work. A chart must show units, aggregation level, date basis, baseline, filters, freshness and source limitations when relevant. Do not use unlabeled dual axes or truncate axes in ways that mislead.
3: 
4: For hotel pickup, an OTB pace plot without an as-of date and cohort is ambiguous. Compare consistent cohorts and distinguish actualized from on-the-books. For channel mix, disclose gross vs net and how shared marketing is allocated. For exception charts, pair color with symbol/text and expose tabular alternative.
5: 
6: A robust analytical table specifies row ID, column definitions and units, sorting, filters, visible selection, pinned columns if helpful, pagination/virtualization trade-off, keyboard behavior, loading/empty/error/no-access, export authorization, and live update consequences. Virtual rows demand measurement and focus strategies. Preserve source timestamps and capability for accessible drillthrough.
```

## File: references/08-data-contracts-and-write-authority.md
```markdown
1: # Integration data and write authority
2: Do not assume a universal PMS/CRS/RMS/POS ownership map. Document a contract per property and field: entity and ID, authoritative read origin, permitted write target, user role/property scope, sync frequency, timestamp, units, currency, timezone, transforms, validation rules, conflict resolution, retry/idempotency policy and audit record.
3: 
4: Example fields: `roomStatus`, `availabilityByDate`, `rateRestriction`, `forecastValue`, `reservationState`, `folioCharge`. The vendor assigned to each field must be verified from documentation or deployment configuration. Many RMS products recommend rates rather than write them; some PMS deployments control rates. Never infer API names, schemas, write permissions or SLAs.
5: 
6: Risk classification: read-only report (cache permitted with disclosure); non-financial draft (may autosave with revision checks); operational reservation/room assignment (verify current state and conflict); pricing/availability changes (freshness and authorization); financial folio/payments (strict review and reconciliation); identity grants (re-auth and audit where appropriate). No default offline queue for critical writes. UI success follows authoritative acknowledgment, not optimistic visual state alone.
7: 
8: Security: enforcement happens server side; scoped deep links alone are not a guard. Minimize PII but allow authorized operational access when necessary. Restrict exports, redact logs and error telemetry, protect secrets and bearer tokens server side, document retention, implement audit trail without sensitive payload logging.
```

## File: references/09-accessibility-performance.md
```markdown
1: # Accessibility, responsiveness and performance
2: Target applicable WCAG 2.2 AA; criterion 2.1.1 is a Level A keyboard criterion within WCAG. Prefer semantic HTML and explicit labels. 2.5.8 target size 24×24 CSS pixels has exceptions (spacing, equivalent, inline, user-agent, essential). 44×44 touch targets are an enhanced design target, not universal AA law. For 2.5.7, offer single-pointer non-drag alternative when applicable; 2.1.1 additionally requires keyboard operation. Avoid positive `tabindex`. Native disabled controls are legitimate; use `aria-disabled` carefully only when focusable unavailable actions are beneficial and behavior is suppressed. Focus must not be fully obscured (2.4.11); `scroll-padding` can help but does not guarantee compliance. Test dialogs, sticky bars, virtualized tables, live updates, chart descriptions, status announcements, and reduced-motion support.
3: 
4: Responsive design is task-oriented. Keep dense forecasting editors effective on large screens, and prioritize a selected task/summary on narrow screens without silently hiding consequential controls. Test pointer coarse, keyboard, screen reader, zoom/reflow and locales.
5: 
6: Performance: measure actual LCP, INP, CLS with appropriate lab and field tools. Use virtualization only when it helps and test keyboard/screen reader implications. Cache appropriately, debounce expensive filters, preserve stale indicators, avoid layout thrash. Passing an automated tool is not proof of full accessibility or operational correctness.
7: 
8: Primary references: https://www.w3.org/TR/WCAG22/ ; https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum ; https://tailwindcss.com/docs/theme ; https://ui.shadcn.com/docs
```

## File: scripts/check_metrics.py
```python
 1: from pathlib import Path
 2: import json,sys,math
 3: sys.path.insert(0,str(Path(__file__).parent))
 4: from metrics import metrics, net_after_acquisition, revpar_effects, pace
 5: root=Path(__file__).resolve().parents[1]
 6: records=json.loads((root/'evals/metric-fixtures.json').read_text())['fixtures']
 7: fail=[]
 8: for rec in records:
 9:     k=rec['kind']; a=rec['input']
10:     if k=='metrics': out=metrics(**a)
11:     elif k=='net': out=net_after_acquisition(**a)
12:     elif k=='attribution': out=revpar_effects(**a)
13:     elif k=='pace': out={'paceVariance':pace(**a)}
14:     else: raise ValueError(k)
15:     for field,expected in rec['expected'].items():
16:         actual=out.get(field)
17:         if not ((expected is None and actual is None) or (isinstance(expected,(int,float)) and isinstance(actual,(int,float)) and math.isclose(actual,expected,rel_tol=1e-9,abs_tol=1e-9))):
18:             fail.append(f"{rec['id']}.{field}: {actual!r} != {expected!r}")
19:     print(('FAIL' if any(x.startswith(rec['id']+'.') for x in fail) else 'PASS'),rec['id'])
20: if fail:
21:     print('\n'.join(fail));sys.exit(1)
22: print(f"PASS: {len(records)} metric fixtures")
```

## File: scripts/metrics.py
```python
 1: def safe_div(numerator, denominator):
 2:     return None if denominator is None or denominator <= 0 else numerator / denominator
 3: 
 4: def metrics(physical, ooo, sold, recognized_revenue):
 5:     eligible = physical - ooo
 6:     if eligible < 0 or sold < 0 or sold > eligible:
 7:         raise ValueError("Invalid inventory basis or sold rooms")
 8:     occ = safe_div(sold, eligible)
 9:     adr = safe_div(recognized_revenue, sold)
10:     revpar = safe_div(recognized_revenue, eligible)
11:     return {"sellableRooms":eligible,"occupancyRate":None if occ is None else occ*100,"adr":adr,"revpar":revpar}
12: 
13: def net_after_acquisition(recognized_revenue, costs):
14:     result = recognized_revenue - sum(costs.values())
15:     return {"totalAcquisitionCosts":sum(costs.values()),"roomRevenueAfterAcquisition":result,"retainedPercent":None if recognized_revenue <= 0 else result/recognized_revenue*100}
16: 
17: def revpar_effects(adr0,occ0,adr1,occ1):
18: 
19:     return {"adrEffect":(adr1-adr0)*(occ0+occ1)/2,"occupancyEffect":(occ1-occ0)*(adr0+adr1)/2,"change":adr1*occ1-adr0*occ0}
20: 
21: def pace(current, baseline):
22:     val=safe_div(current-baseline,baseline)
23:     return None if val is None else val*100
```

## File: scripts/validate_package.py
```python
 1: from pathlib import Path
 2: import json,re,sys
 3: root=Path(__file__).resolve().parents[1]
 4: errors=[]
 5: main=(root/'SKILL.md').read_text()
 6: if not main.startswith('---\nname:'): errors.append('Missing skill YAML header')
 7: for file in root.rglob('*'):
 8:     if file.is_file() and file.suffix in {'.md','.json','.css','.tsx','.py'}:
 9:         text=file.read_text()
10:         if '\x0c' in text: errors.append(f'Form feed: {file}')
11:         if file.suffix=='.json':
12:             try: json.loads(text)
13:             except Exception as e: errors.append(f'JSON {file}: {e}')
14: for folder in ['references','workflows','patterns','examples','evals','scripts']:
15:     if not list((root/folder).iterdir()):errors.append(f'Empty {folder}')
16: for path in re.findall(r'`((?:references|workflows|patterns|assets)/[^`\s]+\.(?:md|css|tsx))`',main):
17:     if not (root/path).is_file():errors.append('Missing '+path)
18: if errors:
19:     print('\n'.join(errors));sys.exit(1)
20: print('PASS: package structure, referenced documents, JSON and text controls')
```

## File: workflows/design-workspace-architecture.md
```markdown
1: # Workflow: design workspace architecture
2: 1. Inspect roles, property/portfolio scope, top five real jobs, visit frequency, high-stakes actions, desktop and mobile constraints.
3: 2. Identify monitoring vs diagnosis vs transaction vs administration. Choose overview/workbench/console or hybrid with explicit rationale.
4: 3. Map questions to datasets and measures; do not use KPIs lacking reliable contracts.
5: 4. Draw object navigation model: property, date, segment, source, drillthrough, saved views. Preserve state on return and across authorized deep links.
6: 5. Write screen inventory: shared navigation, filters, principal data region, detail inspector, primary action, audit feedback.
7: 6. Specify each important interaction: user intent, trigger, visible state, data/permission prerequisites, success and recoverable failure.
8: 7. Mock at realistic density with long property names, missing KPIs, >20 columns, several currencies and both keyboard and touch users.
9: 8. Deliver annotated IA, interaction contracts, responsive adaptations, risk register and questions for stakeholder validation.
```

## File: workflows/implement-shadcn-tailwind-v4.md
```markdown
1: # Workflow: implement with shadcn/ui + Tailwind v4
2: 1. Inspect framework, `package.json`, `components.json`, existing UI source and `globals.css`. Verify installed APIs using project docs.
3: 2. Preserve current brand tokens/components; create only missing primitives or composition variants. Do not transplant entire app shell without authorization.
4: 3. Implement semantic tokens, dark/light modes and status/chart separation; compile CSS and validate contrast.
5: 4. Separate metric domain calculation, formatting, server authorization and presentation; null-aware currency/percent/date formatters.
6: 5. Build component contract with props, state transitions, aria behavior, keyboard interactions, empty/error/stale and responsive variants.
7: 6. Add accessible table/chart alternatives, stable row IDs, and virtualization only when justified. For writable grids, add revision/concurrency guard and authoritative success state.
8: 7. Exercise typecheck, unit, integration, visual, keyboard and mobile checks where environment permits; report any unavailable tests as not run.
9: 8. Document changed files, setup, dependencies, limitations, design decisions and rollback points.
```

## File: workflows/integrate-hospitality-data.md
```markdown
1: # Workflow: safe hospitality integration
2: 1. Inventory vendors, actual endpoint docs, sandbox credentials (not pasted into reports), fields, property mapping and integration ownership.
3: 2. Build per-field authority matrix: read system; write system if any; scoped user rights; sync lag; reconciliation and errors.
4: 3. Define DTO/schema validation and domain normalization, currency/timezone translation, mapping of room types, rate codes, property/segment identifiers.
5: 4. Describe refresh and consistency policy, stale/partial/error states, retry on 429 per Retry-After, and whether write idempotency is supported. Do not invent vendor capabilities.
6: 5. For mutations, validate rights on server, check version/current state, submit safely, reconcile official response, and audit. Do not auto-queue consequential offline writes.
7: 6. Contract-test with sandbox or fixtures, simulate duplicates/staleness/concurrency, and perform cross-property authorization checks.
8: 7. Deliver integration contract plus evidence of actual tests and unverified assumptions.
```

## File: workflows/test-and-handoff.md
```markdown
1: # Workflow: test and handoff
2: Validate numeric fixtures; inspect 0 and missing cases; test role/tenant isolation including URL tampering; verify loading/partial/stale/forbidden/error/conflict conditions where applicable. Test keyboard from start to finish, semantic table and chart alternatives, focus on dialogs and sticky UI, reduced motion and 200% zoom. Confirm visual design at representative widths and density settings. Run unit/typecheck/integration/e2e and axe where available; manual WCAG and data checks remain necessary. Record pass/fail/not-run for each, precise evidence, dependencies, outstanding risks and artifact lifecycle stage. Do not label production verified absent a real deployment and real checks.
```

## File: workflows/validate-metric-semantics.md
```markdown
 1: # Workflow: validate metric semantics
 2: **Input:** sample dataset, proposed metric, property reporting conventions and source mapping.
 3: 1. Determine user decision and whether metric describes stay, booking, posting, snapshot or booking channel.
 4: 2. Record reporting contract: numerator/denominator; units; recognized vs booked; sold-room basis; physical/sellable/benchmark inventory; OOO/OOS; exclusions; segment/date/timezone; snapshot-as-of; missing-data policy.
 5: 3. Verify definitions against reporting policy/vendor contracts before coding. If unavailable, describe candidate conventions, select one only for labeled example.
 6: 4. Compute aggregate from numerators/denominators, not unweighted means. Zero denominator -> null plus reason. Reject negative eligible inventory or inconsistent counts unless documented override.
 7: 5. Cross-check ADR × occupancy fraction vs RevPAR under aligned definitions. Investigate disagreement before rendering.
 8: 6. For pace, record explicit comparison type and align snapshot lead time/cohorts. For attribution, demand two periods and named method; show absolute effects when shares are misleading.
 9: 7. For net-after-acquisition, document cost scope, allocations and label correctly.
10: 8. Execute fixture harness and additional scenario tests specific to report; log scope and failures. Handoff a metric dictionary row and UI copy for empty/missing states.
```

## File: workflows/visual-design-critique.md
```markdown
1: # Workflow: visual design critique
2: 1. Gather screenshots at realistic desktop/mobile sizes and identify primary task, user proficiency and brand direction.
3: 2. Examine first-read hierarchy, density, scan paths, contrast, number legibility, alignment, whitespace meaning, navigation clarity, discoverability of filters/actions, state language and selection/focus.
4: 3. Assess task path: time to find a date/segment, compare two values, locate discrepancy, execute permitted action and recover from failure.
5: 4. Separate observed defect from inferred consequence or user-test hypothesis. Do not claim an uplift without measurements.
6: 5. Prioritize findings: blocker (incorrect or inaccessible), high (misleading workflow), medium (friction), polish (stylistic coherence).
7: 6. Provide precise changes referencing components and tokens, plus acceptance criteria and the evidence or usability test needed to confirm value.
```

## File: README.md
```markdown
 1: # Hospitality Dashboard Craft v3.2
 2: Install this **entire folder**, not just SKILL.md, in a compatible agent skills directory. `SKILL.md` routes to substantive references, procedural workflows, patterns, examples, and an executable Python metric fixture harness. The package is an agent skill and reusable implementation patterns, **not** a deployed dashboard, a vendor connector, or a WCAG certification.
 3: 
 4: ## Quick start
 5: Ask: "Audit this hotel's revenue dashboard for metric accuracy, minimalism, accessible tables, and Tailwind v4 integration." Provide existing code, a relevant screenshot, or specs when possible. For blank-slate design, specify decision-makers and example decisions.
 6: 
 7: ## Validation
 8: `python3 scripts/check_metrics.py` tests reference metric functions against `evals/metric-fixtures.json`.
 9: `python3 scripts/validate_package.py` checks skill structure, links, JSON and control characters.
10: Tests are local model arithmetic/structure checks, not live vendor integration or end-to-end app tests.
11: 
12: This v3.2 package supersedes the v3.1 source specification. Earlier formula and system-authority mistakes have not been carried into the governing reference material.
```

## File: SKILL.md
```markdown
 1: ---
 2: name: hospitality-dashboard-craft
 3: description: Design, build, refactor, and audit restrained, accessible, data-trustworthy hospitality dashboards and operational applications using React, shadcn/ui, and Tailwind CSS v4. Use for hotel revenue/forecast, distribution, PMS/CRS/RMS, operations, portfolio analytics, data grids, component systems, KPI correctness and integration workflows.
 4: ---
 5: # Hospitality Dashboard Craft v3.2
 6: 
 7: ## Purpose
 8: Deliver operationally correct, aesthetically restrained software. Minimalism reduces noise, never decision-critical information. Preserve visual distinction without prescribing a universal dashboard. Adapt to the current application; do not rebuild what already works.
 9: 
10: ## First steps
11: 1. Classify deliverable: critique, design concept, specification, React implementation, integration, audit, or production verification. Do not conflate these.
12: 2. Inspect actual repository, packages, source data, user roles, brand tokens and authorizations when available. When inaccessible, mark assumptions, do not invent.
13: 3. Identify decisions and workflows before choosing monitoring dashboard, analytical workbench, transactional console, or admin view.
14: 4. Read `references/01-decision-rules.md`, then selectively consult routed references and workflows below. Load only relevant files, not the entire library.
15: 5. Validate domain mathematics BEFORE visualizing or enabling writes. Use `workflows/validate-metric-semantics.md`.
16: 6. Design interaction states proportional to the operation's risk, then implement and evaluate. Report tests run, evidence and gaps.
17: 
18: ## Directive hierarchy
19: - **Invariants:** authorized access, no fabricated data/API capabilities, defined metric grain and bases, division-by-zero as null/unavailable, safe mutation contracts, truthful test claims, applicable accessibility requirements.
20: - **Context decisions:** screen density, layout, chart, theme, comparison alignment, data freshness thresholds, input modality, permissions architecture, and component variants. Decide by role/task/stack.
21: - **Hypotheses:** fixed KPI counts, five-second scan test, task-completion targets, default stale-data thresholds, typography and marketing conversion claims. Propose tests rather than asserting empirical validity.
22: 
23: ## Mandatory domain gate
24: Before calculating any KPI, specify numerator, denominator, inventory basis (physical/sellable/benchmark), rooms-sold basis, accounting basis (recognized vs booking value), snapshot time and stay/booking date, currency, period, segmentation, and missing-value policy. Under chosen sellable-inventory assumption `sellable=physical-OOO`, never subtract OOO a second time. Other reporting standards may use different availability rules. Undefined ratios are `null`, displayed as N/A with explanatory reason. ADR × occupancy = RevPAR only when all component definitions align and percentage is scaled as a fraction. Do not claim ADR-vs-occupancy attribution from a single period.
25: 
26: ## Integration safety gate
27: PMS, CRS, RMS, POS and other platform roles are examples, not immutable owners. Verify per-field read/write authority and reconciliation rules. No guest PII or credentials in client logs. Do not enable operational offline write queues or optimistic commits unless explicitly supported and conflict-safe. Use mock data only when labeled.
28: 
29: ## Routing
30: | Task | Read |
31: |---|---|
32: | KPI, pickup, RevPAR, channel contribution | `references/02-metrics-and-accounting.md`; `references/03-time-baselines-and-attribution.md`; `workflows/validate-metric-semantics.md` |
33: | Dashboard hierarchy or personas | `references/04-roles-and-information-architecture.md`; `workflows/design-workspace-architecture.md` |
34: | Visual design, critique, density | `references/05-minimalism-and-visual-language.md`; `workflows/visual-design-critique.md` |
35: | shadcn/ui, Tailwind v4, code | `references/06-shadcn-tailwind-architecture.md`; `patterns/analytical-table.md`; `workflows/implement-shadcn-tailwind-v4.md` |
36: | Charts and tables | `references/07-visualization-and-data-grids.md`; `patterns/kpi-and-variance.md`; `patterns/analytical-table.md` |
37: | PMS/CRS/RMS data/write workflow | `references/08-data-contracts-and-write-authority.md`; `workflows/integrate-hospitality-data.md` |
38: | Accessibility/mobile/performance | `references/09-accessibility-performance.md`; `workflows/test-and-handoff.md` |
39: | Forecast editor, property switch, exceptions | `patterns/forecast-editor.md`; `patterns/property-switcher.md`; `patterns/states-and-feedback.md` |
40: 
41: ## Output contracts
42: - **Audit:** verified findings, severity, impact, traceable location/evidence, proposed corrections, unverified areas.
43: - **Concept:** task, decision owner, information hierarchy, states, sketch/spec, rationale, open assumptions.
44: - **Implementation:** files/patches, dependencies and version constraints, story/usage, test results, data provenance, rollback or limitations.
45: - **Integration:** system mapping, read/write scope, contract, failure/retry behavior, authorization, reconciliation and test plan.
46: - **Production-ready claim:** only after appropriate integration, regression, accessibility and operational review actually executed; otherwise label appropriately.
47: 
48: ## Quality gates
49: Check semantic metrics, permission isolation, no fabricated data, keyboard operability, WCAG 2.2 AA applicability, layout on touch and dense screens, contrast, focus, state feedback, data freshness and correct missing values. Automated scans are incomplete; document manual review required. Use `python3 scripts/check_metrics.py` and `python3 scripts/validate_package.py` for package-level checks. Do not claim they certify a deployed website.
```
