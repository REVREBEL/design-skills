---
name: hotel-booking-innovation
description: Evaluate, design, build, and innovate hotel reservation booking processes and experiences. Use when redesigning booking flows, inventing new booking features or components, optimizing conversion in hotel reservations, creating high-design booking interfaces, integrating cutting-edge booking technology, or driving competitive market share, predictive pricing, direct growth, lifecycle revenue, and adaptive merchandising for hotels, resorts, or hospitality platforms.
---

# Hotel Booking Innovation

Design, audit, and invent hotel reservation experiences that function as a **competitive commercial advantage**—uniting conversion science, property profit economics, sensory hospitality craft, and resilient reservation engineering.

---

## How to Use This Skill

1. **Triage the Request & Property Archetype:** Classify the task (`Audit`, `Flow Redesign`, `Feature Invention`, `Technical/Lifecycle Architecture`, or `Experimentation`) and identify the property's measured **Profit Archetype** (*Rooms-Dominant Urban*, *Ancillary-Capture Resort*, or *Hybrid/Lifestyle*).
2. **Load References Selectively:** Read only the reference files needed for the active task (follow task-relevant links; never load all files by default).
3. **Verify Claims Against Evidence:** Ground every quantitative or regulatory claim in `references/evidence-register.md`. Mark unverified ideas as `Informed Hypothesis` or `Design Preference`.
4. **Deliver Structured Artifacts:** Use the templates in `assets/` and compute audit scores deterministically via `scripts/score_booking_audit.py`.

---

## Five Core Intelligence Disciplines

| Discipline | Core Mandate | Primary References |
|---|---|---|
| **1. Guest Experience Intelligence** | Reduce choice overload, match guest intent, craft sensory & inclusive journeys. | [conversion-psychology.md](references/conversion-psychology.md), [guest-decision-intelligence.md](references/guest-decision-intelligence.md) |
| **2. Commercial & Revenue Intelligence** | Optimize GOPPAR, TRevPAR, and NetRevPAR by property archetype without cannibalization. | [commercial-intelligence.md](references/commercial-intelligence.md), [rate-merchandising.md](references/rate-merchandising.md) |
| **3. Product & Innovation Intelligence** | Invent "inevitable once seen" features using cross-domain retail, e-commerce, and tech playbooks. | [innovation-patterns.md](references/innovation-patterns.md), [component-catalog.md](references/component-catalog.md), [workflow-templates.md](references/workflow-templates.md) |
| **4. Reservation & Technical Intelligence** | Specify and verify context-appropriate latency targets, CRS/PMS/RMS sync, idempotency, failure recovery, and legal compliance. | [reservation-lifecycle.md](references/reservation-lifecycle.md), [compliance-accessibility.md](references/compliance-accessibility.md) |
| **5. Competitive Growth & Market Share** | Capture market demand, improve direct economics, run valid tests, and build lifecycle CLV. | [measurement-analytics.md](references/measurement-analytics.md), [evaluation-rubric.md](references/evaluation-rubric.md), [evidence-register.md](references/evidence-register.md) |

---

## Route commercial opportunities

| Intent | Reference |
|---|---|
| Intraday rates, sellout probability, LOS/displacement | [Predictive pricing](references/predictive-pricing.md) |
| Hot Dates, Great Rates; flexible search and distressed inventory | [Demand stimulation](references/demand-stimulation.md) |
| Competitive positioning, market penetration and direct share | [Market share intelligence](references/market-share-intelligence.md) |
| Cart abandonment, save/resume, consented recovery | [Cart recovery](references/cart-recovery.md) |
| Seasonal imagery, adaptive copy, business/leisure tests, long-stay benefits | [Adaptive merchandising](references/adaptive-merchandising.md) |
| Wedding and event group booking, block operations | [Group and wedding experiences](references/group-wedding-experiences.md) |
| Novel feature discovery and prioritization | [Innovation opportunity register](references/innovation-opportunity-register.md) |

Use the [opportunity template](assets/innovation-opportunity-template.md) for innovation roadmaps. These playbooks are hypotheses and methods; use live project data only when authorized. Require a baseline and measurable counterfactual before asserting uplift or market-share gain.

## Core Execution Workflow

### Phase 1: Diagnose & Benchmark
- Audit the flow across the **10 weighted dimensions (100 points)** in `references/evaluation-rubric.md`.
- Mark any unobservable dimension as `null` (`not assessed`)—never fabricate scores. Run `scripts/score_booking_audit.py` (`0-10` or `--scale 0-5`) to calculate the rescaled score, coverage %, critical gate status and top 3 assessed priorities. Supply explicit critical gate results; full maturity requires complete evidence and all gates passed. See [scoring instructions](references/evaluation-rubric.md).
- Benchmark against four cohorts: Direct OTAs, Lifestyle Hospitality, E-Commerce Experimentation Leaders (Amazon), and Lifestyle Retail / Tech Drop Campaigns.

### Phase 2: Re-Architect Around Principles (Not Rigid Templates)
- Enforce **principles** (pricing transparency, alignable comparison, accessibility parity, minimal friction, operational accuracy) while selecting the interaction model (drawer, single-page canvas, or multi-step flow) proportional to booking complexity (`references/workflow-templates.md`).
- Adapt room framing, seasonal visuals, and add-on timing to the guest's **9-axis decision state** (`references/guest-decision-intelligence.md`).

### Phase 3: Innovate & Evaluate Against Six Outcomes
- Apply the 5-step *"Inevitable Once Seen"* heuristic (`references/innovation-patterns.md`).
- Evaluate every proposed feature against all **six outcomes** (positive/neutral/negative/unknown; explicitly explain tradeoffs and define the primary objective):
  1. **Market Share Capture**
  2. **Direct Booking Penetration**
  3. **Incremental Revenue (realized incremental total revenue; TRevPAR / ADR as diagnostics)**
  4. **Profitability (GOPPAR / NetRevPAR)**
  5. **Guest Experience & Delight**
  6. **Competitive Differentiation**

### Phase 4: Design for Reliability & Verify Statutory Compliance
- For covered US lodging enforce **FTC 16 CFR Part 464** (mandatory fees in upfront Total Price; clear tax/add-on disclosure) and **ADA 28 CFR § 36.302(e)** (all five applicable reservation obligations and exceptions) per `references/compliance-accessibility.md`.
- Specify server-enforced idempotency, provider-supported holds, mid-checkout price-delta recovery, unknown-outcome reconciliation and payment compensation per `references/reservation-lifecycle.md`.

### Phase 5: Deliver & Instrument
- Format deliverables using `assets/friction-audit-template.md`, `assets/feature-spec-template.md`, and `assets/ab-test-hypothesis-template.md` (with `assets/icon.svg` for UI/package branding).
- Use the acceptance scenarios in `evals/evals.json` to evaluate behavioral quality; report execution status separately and define powered A/B tests with pre-planned duration, holdouts and NetRevPAR/GOPPAR guardrails (`references/measurement-analytics.md`).

---

## Non-Negotiable Anti-Patterns
- **Unconfirmed Commitments:** Never submit a reservation, charge or modification from an AI/voice assistant without explicit guest confirmation of verified dates, occupancy, complete price, terms and payment amount. Never invent inventory or quote guarantees.
- **False Competitive Wins:** Do not conflate gross conversion, direct-channel migration and true incremental market demand. Never claim uplift without evidence.
- **Misleading Personalization:** No invented property features, undisclosed paid ranking, fake savings, hidden sensitive-attribute pricing or unauthorized marketing.
- **Deceptive Pricing & Dark Patterns:** Never hide mandatory resort/amenity fees until checkout, fake countdown timers, or use confirmshaming.
- **Rooms-Only Dogma:** Never apply a blanket "never discount" rule to an ancillary-rich resort where occupancy multiplies F&B/resort TRevPAR (`EV-10`).
- **Accessibility by Phone:** Never force disabled guests to "call to confirm accessible availability" (`28 CFR § 36.302(e)`).
- **Ungrounded Claims:** Never cite non-hospitality stats as hotel proof or invent scores for uninspected flows.

---

## Completion Checks
- [ ] Property Profit Archetype and guest decision context explicitly identified.
- [ ] Every sourced quantitative/regulatory claim traced to the evidence register or current authoritative source; illustrative numbers and operational targets explicitly labeled.
- [ ] Audits scored via `scripts/score_booking_audit.py` with `not assessed` dimensions preserved as `null`.
- [ ] Innovations scored against all 6 outcomes with failure modes, compliance, and A/B guardrails defined.
