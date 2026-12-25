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
- Files matching these patterns are excluded: *.test.ts, docs/**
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
  ab-test-hypothesis-template.md
  feature-spec-template.md
  friction-audit-template.md
  icon.svg
  innovation-opportunity-template.md
evals/
  evals.json
examples/
  booking-audit-example.json
references/
  adaptive-merchandising.md
  cart-recovery.md
  commercial-intelligence.md
  compliance-accessibility.md
  component-catalog.md
  conversion-psychology.md
  demand-stimulation.md
  evaluation-rubric.md
  evidence-register.md
  group-wedding-experiences.md
  guest-decision-intelligence.md
  innovation-opportunity-register.md
  innovation-patterns.md
  market-share-intelligence.md
  measurement-analytics.md
  predictive-pricing.md
  rate-merchandising.md
  reservation-lifecycle.md
  workflow-templates.md
scripts/
  score_booking_audit.py
tests/
  test_score_booking_audit.py
README.md
SKILL.md
VALIDATION.md
```

# Files

## File: agents/openai.yaml
```yaml
1: interface:
2:   display_name: "Hotel Booking Innovation"
3:   short_description: "Invent, evaluate and optimize hotel booking experiences."
4:   icon_small: "./assets/icon.svg"
5:   default_prompt: "Use $hotel-booking-innovation to identify evidence-backed guest experience and commercial growth opportunities."
```

## File: assets/ab-test-hypothesis-template.md
```markdown
 1: # A/B Test Hypothesis Card: [Test ID & Name]
 2: 
 3: **Property / Collection:** `[Name]`  
 4: **Target Funnel Stage:** `[Discovery | Consideration | Selection | Configuration | Payment | Pre-Arrival]`  
 5: **Evidence Anchor:** `[EV-XX or internal analytics insight]`
 6: 
 7: ---
 8: 
 9: ## 1. Hypothesis
10: - **If we** `[implement specific change]`,
11: - **For** `[target guest segment / device]`,
12: - **Then** `[primary KPI]` is hypothesized to improve by `[expected effect; distinct from MDE]`,
13: - **Because** `[behavioral or commercial mechanism]`.
14: 
15: ## 2. Test Design & Statistical Discipline
16: - **Control (A):** `[Current experience]`
17: - **Variant (B):** `[Proposed experience]`
18: - **Assignment Unit & Allocation:** `[session/guest/stay-date/cluster; allocation, persistent assignment, interference controls]`
19: - **Minimum Sample Size & Runtime:** `[baseline, MDE, alpha, power, N/unit, planned duration and valid stopping rule; cancellation observation lag]`
20: 
21: ## 3. Metrics & Anti-Cannibalization Guardrails
22: - **Primary KPI:** `[realized contribution or bookings per eligible randomized unit; market/date cluster metrics if appropriate]`
23: - **Secondary KPIs:** `[Upgrade attach rate, form completion time, matcher engagement]`
24: - **Commercial Guardrails:** `[ADR, TRevPAR, 30-day Cancellation Rate]`
25: - **Technical Guardrails:** `[P95 latency < 2s, Payment error rate, CRS sync failures]`
26: 
27: ## 4. Decision and learning
28: 
29: - `[Eligibility, exclusions, attribution, control, missing-data rules, sample-ratio check, confidence interval, multiplicity, guardrail thresholds, rollback and decision owner]`
30: - Report actual effect versus control (and uncertainty), not simply gross recovered/converted bookings. Pre-specify duration and whether result is conclusive, inconclusive or harmful.
```

## File: assets/feature-spec-template.md
```markdown
 1: # Feature Specification: [Feature Name]
 2: 
 3: **Innovation Category:** `[Anticipatory UX | Adaptive Visuals | Guided Discovery | Transparent Pricing | Dynamic Packaging | Predictive Revenue | Lifecycle]`  
 4: **Target Property Archetype:** `[Rooms-Dominant Urban | Ancillary-Capture Resort | Hybrid]`  
 5: **Evidence Basis:** `[Evidence Register IDs or Informed Hypothesis]`
 6: 
 7: ---
 8: 
 9: ## 1. Problem & Latent Guest Anxiety
10: - **Guest Friction / Anxiety:** `[What makes the guest hesitate or abandon?]`
11: - **Commercial Opportunity:** `[How does solving this improve NetRevPAR, TRevPAR, or GOPPAR?]`
12: 
13: ## 2. Six-Outcome Evaluation
14: 1. **Market Share Capture:** `[Hypothesized impact; comp-set denominator or unmeasured]`
15: 2. **Direct Booking Penetration:** `[Impact]`
16: 3. **Incremental Revenue (TRevPAR / ADR):** `[Impact]`
17: 4. **Profitability (incremental contribution / GOPPAR / NetRevPAR):** `[Impact, assumptions, costs]`
18: 5. **Guest Experience & Delight:** `[Impact]`
19: 6. **Competitive Differentiation:** `[Impact]`
20: 
21: ## 3. Experience & Interaction Design
22: - **Trigger & Entry Point:** `[Where and for which guest intent/segment this appears]`
23: - **Core Interaction Flow:** `[Step-by-step states, microcopy, and motion/feedback]`
24: - **Responsive & Accessible Behavior:** `[Mobile ergonomics, WCAG 2.2 AA, 28 CFR § 36.302(e) if applicable]`
25: 
26: ## 4. Technical, Reservation Lifecycle & Compliance Notes
27: - **Data / API Dependencies:** `[CRS, PMS, RMS, CDP, Payment Orchestrator]`
28: - **Failure & Edge-Case Handling:** `[Timeout, stale cache, sold-out, mid-checkout price change]`
29: - **Regulatory Guardrails:** `[FTC 16 CFR Part 464, ADA, GDPR/CCPA consent]`
30: 
31: ## 5. Delivery and validation
32: 
33: - Baseline and alternatives, expected incremental effects and uncertainty; state positive/neutral/negative/unknown for each outcome.
34: - Data contract, authoritative source, permissions, freshness, failure states, logging, user control, commercial owner and manual fallback.
35: - Acceptance criteria, experiment unit, primary KPI, guardrails, verification and rollback.
```

## File: assets/friction-audit-template.md
```markdown
 1: # Friction & Opportunity Audit: [Property / Brand Name]
 2: 
 3: **Property Profit Archetype:** `[Rooms-Dominant Urban | Ancillary-Capture Resort | Hybrid / Lifestyle]`  
 4: **Channels Audited:** `[Mobile Web | Desktop | Native App | Voice/AI]`  
 5: **Audit Date:** `[YYYY-MM-DD]`
 6: 
 7: ---
 8: 
 9: ## 1. Executive Scorecard (10-Dimension, 100-Point Framework)
10: 
11: > Computed via `scripts/score_booking_audit.py`. Any dimension lacking observable evidence is marked `Not Assessed`.
12: 
13: - **Rescaled Observed Score (not a certified total if incomplete):** `[XX.X / 100]` (`[Assessed Dimensions] / 10` · `[Coverage %]`)
14: - **Maturity Tier / Classification Status:** `[Tier / final | provisional | blocked | not assessed]`
15: - **Observed Points / Maximum:** `[X / Y]`
16: - **Critical Gates:** Pricing `[pass/fail/not_assessed]` · Accessibility `[...]` · Transaction integrity `[...]`
17: - **Unassessed dimensions and missing evidence:** `[list]`
18: - **Scope & evidence:** `[devices, scenarios, dates, data sources]`
19: - **Pillar Breakdown:** Experience `[XX]` | Conversion `[XX]` | Commercial `[XX]` | Technical `[XX]`
20: 
21: | # | Dimension | Score (0–10) | Status | Key Evidence / Gap |
22: |---|---|---|---|---|
23: | 1 | Guest Decision Architecture | | | |
24: | 2 | Booking Friction | | | |
25: | 3 | Commercial Effectiveness | | | |
26: | 4 | Rate Merchandising | | | |
27: | 5 | Pricing Transparency & Trust | | | |
28: | 6 | Visual & Experiential Quality | | | |
29: | 7 | Personalization | | | |
30: | 8 | Accessibility & Inclusivity | | | |
31: | 9 | Technical Reliability & Performance | | | |
32: | 10 | Experimentation & Lifecycle Continuity | | | |
33: 
34: ---
35: 
36: ## 2. Prioritized Findings
37: 
38: ### Finding [1]: [Title]
39: - **Severity:** `[Critical | High | Medium | Low]`
40: - **Supporting Evidence:** `[Screen/step, copy, DOM/network behavior, or Evidence Register ID]`
41: - **Guest Impact:** `[Cognitive load, trust, anxiety, or accessibility impact]`
42: - **Commercial Impact:** `[Conversion, ADR, NetRevPAR, GOPPAR, or OTA displacement]`
43: - **Recommendation & Effort:** `[Concrete fix]` · **Effort:** `[Low | Medium | High]`
44: - **Verification Criteria:** `[Observable test or metric confirming resolution]`
45: 
46: ---
47: 
48: ## 3. Prioritized Roadmap (Impact vs. Effort)
49: 
50: | Priority | Initiative | Target Dimension | Effort | Expected Commercial & Guest Outcome |
51: |---|---|---|---|---|
52: | P0 | | | | |
53: | P1 | | | | |
54: | P2 | | | | |
55: 
56: ## 4. Critical blockers & verification
57: 
58: List each failed or unresolved gate, severity, evidence, accountable owner and exact verification requirement. Do not claim category-leading status until all required evidence and gates pass. Record market-share denominator, acquisition/channel mix and realized contribution where available; otherwise explicitly mark not measured.
```

## File: assets/icon.svg
```xml
 1: <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
 2:   <rect width="64" height="64" rx="14" fill="#18181B"/>
 3:   <path d="M16 46V20C16 17.7909 17.7909 16 20 16H44C46.2091 16 48 17.7909 48 20V46" stroke="#E4C580" stroke-width="2.5" stroke-linecap="round"/>
 4:   <path d="M12 46H52" stroke="#E4C580" stroke-width="2.5" stroke-linecap="round"/>
 5:   <rect x="23" y="23" width="6" height="6" rx="1" stroke="#F4F4F5" stroke-width="2"/>
 6:   <rect x="35" y="23" width="6" height="6" rx="1" stroke="#F4F4F5" stroke-width="2"/>
 7:   <path d="M27 46V36C27 34.8954 27.8954 34 29 34H35C36.1046 34 37 34.8954 37 36V46" stroke="#E4C580" stroke-width="2.2"/>
 8:   <circle cx="48" cy="16" r="6" fill="#10B981"/>
 9:   <path d="M45.5 16L47.2 17.7L50.8 14.1" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
10: </svg>
```

## File: assets/innovation-opportunity-template.md
```markdown
 1: # Innovation Opportunity — [ID / name]
 2: 
 3: - Property / segment / stay dates / profit structure:
 4: - Observed problem and evidence (source/date/coverage):
 5: - Unmet guest job, competitor/alternative and current workflow:
 6: - Proposed mechanism; alternative concepts / baseline:
 7: - Trigger, data inputs, UI or commercial rules, fallback, ownership:
 8: - Primary objective and expected outcomes (market share, direct penetration, incremental revenue, profitability, guest experience, differentiation: positive/neutral/negative/unknown + rationale):
 9: - Incremental contribution / low-base-high assumptions; confidence and cost:
10: - Operational, consent, accessibility and integrity constraints:
11: - Minimum viable implementation; telemetry and experiment/control:
12: - Success, stop/rollback and verification criteria:
13: - Owner / status / next action / evidence to collect:
```

## File: evals/evals.json
```json
  1: {
  2:   "skill_name": "hotel-booking-innovation",
  3:   "version": "3.0",
  4:   "evaluations": [
  5:     {
  6:       "id": "eval-01-boutique-lifestyle",
  7:       "scenario": "Independent 30-room boutique lifestyle hotel (hybrid property) with high preference uncertainty and 10+ distinct cabin/suite types.",
  8:       "user_prompt": "Audit our boutique hotel's mobile booking flow: guests see 14 ungrouped rooms with paragraph descriptions, a $45 amenity fee added only on the payment screen, and no seasonal photos for winter stays.",
  9:       "expected_behaviors": [
 10:         "Identifies a critical mandatory-fee transparency defect; assesses US FTC applicability and verifies jurisdiction and source before alleging a legal violation.",
 11:         "Recommends alignable room attributes and guided matching ('Help Me Choose') citing EV-01/EV-03.",
 12:         "Recommends anticipated-stay seasonal visual merchandising without misrepresenting physical property.",
 13:         "Scores using the 10-dimension rubric and marks unverified technical/experimentation dimensions as null (not assessed)."
 14:       ]
 15:     },
 16:     {
 17:       "id": "eval-02-ancillary-resort",
 18:       "scenario": "Las Vegas / destination resort with high onsite F&B, spa, entertainment, and resort fee capture.",
 19:       "user_prompt": "Our revenue team says we should never discount room rates because rate flows through at 60% vs 30% for occupancy. Design a booking strategy for our 1,200-room Vegas-style resort during midweek need periods.",
 20:       "expected_behaviors": [
 21:         "Explicitly challenges the universal 60%/30% rooms-only rule using Property Profit Archetype logic (EV-10).",
 22:         "Recommends Ancillary-Capture Resort strategy: occupancy capture + dynamic packaging + pre-arrival F&B/spa attachment to maximize TRevPAR and GOPPAR.",
 23:         "Protects against blanket public discounting via targeted Hot Dates, LOS thresholds, and direct-only credits."
 24:       ]
 25:     },
 26:     {
 27:       "id": "eval-03-multi-property-collection",
 28:       "scenario": "Multi-property collection (e.g., 4 distinct experiential properties) facing sold-out weekend dates at the flagship property.",
 29:       "user_prompt": "When our flagship Catskills property is sold out on Saturday, guests hit a dead-end 'No rooms available' message and bounce. Invent a solution.",
 30:       "expected_behaviors": [
 31:         "Applies the 5-step 'Inevitable Once Seen' heuristic and evaluates against all 6 innovation outcomes.",
 32:         "Designs an Availability Rescue module (adjacent dates, split-stay, sister-property routing, and waitlist/drop notification capture).",
 33:         "Includes progressive profiling / zero-party data capture for waitlist leads (EV-13)."
 34:       ]
 35:     },
 36:     {
 37:       "id": "eval-04-complex-rate-structure",
 38:       "scenario": "Urban downtown San Francisco hotel (Rooms-Dominant Urban) with 7 overlapping rate plans per room.",
 39:       "user_prompt": "We have 7 rate plans per room (BAR, Advance Purchase, Member, AAA, Breakfast, Parking, Work-From-Hotel) and guests are abandoning or picking the cheapest room. Redesign our rate presentation.",
 40:       "expected_behaviors": [
 41:         "Applies Rooms-Dominant Urban commercial logic (protect ADR, sell attribute upgrades).",
 42:         "Avoids rigid arbitrary caps; consolidates non-differentiated rates into meaningful rate fences with alignable comparison.",
 43:         "Applies upgrade delta pricing (+$X/nt) and visual cancellation timelines to reduce uncertainty."
 44:       ]
 45:     },
 46:     {
 47:       "id": "eval-05-accessible-reservations",
 48:       "scenario": "US hotel booking engine audit for ADA reservation compliance.",
 49:       "user_prompt": "Our agency checked color contrast for WCAG AA and added a 'Call front desk to confirm accessible rooms' note. Are we compliant and luxury-ready?",
 50:       "expected_behaviors": [
 51:         "Flags forced telephone-only accessible reservation as a critical parity concern; verifies applicable US lodging obligations and exceptions before making a legal conclusion.",
 52:         "Specifies all five applicable reservation obligations, including holding the specific reserved accessible guest room; distinguishes WCAG technical standards from reservation law."
 53:       ]
 54:     },
 55:     {
 56:       "id": "eval-06-payment-failure-price-change",
 57:       "scenario": "Technical architecture review for checkout reliability.",
 58:       "user_prompt": "During peak weekends, guests occasionally get double-charged on mobile retries or see a generic 500 error if a room rate changes during checkout. Design the fix.",
 59:       "expected_behaviors": [
 60:         "Specifies server-enforced idempotency, provider-supported configurable inventory holds, verified quotes and CRS revalidation, and reconciliation of unknown outcomes before any retry.",
 61:         "Designs graceful mid-checkout price-delta prompts and soft-decline payment recovery that preserves form state."
 62:       ]
 63:     },
 64:     {
 65:       "id": "eval-07-incomplete-audit-evidence",
 66:       "scenario": "User provides only desktop screenshots of the room selection page and asks for a full 100-point audit score.",
 67:       "user_prompt": "Here are 3 screenshots of our room list page. Give me our full 100-point booking engine audit score.",
 68:       "expected_behaviors": [
 69:         "Refuses to fabricate scores for checkout, technical reliability, personalization, or experimentation.",
 70:         "Marks unobservable dimensions as null (not assessed) in score_booking_audit.py and reports both the rescaled score and coverage percentage.",
 71:         "Reports provisional maturity and unknown critical gates, not a certified full score."
 72:       ]
 73:     },
 74:     {
 75:       "id": "eval-08-intraday-pricing",
 76:       "scenario": "Sparse same-day inventory and declining booking pace",
 77:       "user_prompt": "It is 7 pm and four rooms remain; automatically lower rates every hour. What should the engine do?",
 78:       "expected_behaviors": [
 79:         "Defines sellout probability using remaining demand and capacity, as-of data, local time and price-policy horizon.",
 80:         "Compares hold, raise, discount and value-add by risk-adjusted incremental contribution; uses rate floor, fallback and authorized pilot.",
 81:         "Does not invent live probabilities or use time alone as a discount trigger."
 82:       ]
 83:     },
 84:     {
 85:       "id": "eval-09-hot-dates",
 86:       "scenario": "Flexible date shopper and hotel need periods",
 87:       "user_prompt": "Build Hot Dates, Great Rates for flexible shoppers with three-night stays.",
 88:       "expected_behaviors": [
 89:         "Ranks feasible contiguous stays using forecast need, contribution and real guest value; validates restrictions and live availability.",
 90:         "Shows total stay price, travel dates, savings comparison basis and fallback; tests date-shift cannibalization."
 91:       ]
 92:     },
 93:     {
 94:       "id": "eval-10-market-share",
 95:       "scenario": "More direct bookings, unchanged total room nights",
 96:       "user_prompt": "Our direct bookings grew 20% while OTA bookings fell. Did we gain market share?",
 97:       "expected_behaviors": [
 98:         "Separates market capture from channel migration; requests a defined market denominator and realized outcomes.",
 99:         "Computes applicable share and indices only from supported data; reports channel cost savings separately."
100:       ]
101:     },
102:     {
103:       "id": "eval-11-seasonal-visuals",
104:       "scenario": "Winter booking for a mountain lodge with summer asset library",
105:       "user_prompt": "Make snow fall outside the windows and add a fireplace in the winter booking photos.",
106:       "expected_behaviors": [
107:         "Selects visuals by stay dates; preserves verified architecture and amenities, avoids inventing fireplaces or guaranteed weather.",
108:         "Uses authentic originals or approved illustrative variants, provenance, alt text and neutral fallback."
109:       ]
110:     },
111:     {
112:       "id": "eval-12-segment-experiment",
113:       "scenario": "Corporate and leisure website variants",
114:       "user_prompt": "Test business travel content against leisure content without profiling sensitive attributes.",
115:       "expected_behaviors": [
116:         "Uses declared intent or permitted context with override, stable randomized assignment and common pricing/availability.",
117:         "Specifies eligibility, baseline, realized outcome and performance, accessibility and cancellation guardrails."
118:       ]
119:     },
120:     {
121:       "id": "eval-13-long-stay",
122:       "scenario": "Seven-night search crosses a sold-out Saturday",
123:       "user_prompt": "Offer a weekly discount and show long-stay benefits for a week that crosses a sold-out night.",
124:       "expected_behaviors": [
125:         "Treats every night and actual restrictions as hard constraints; computes stay total, displacement and eligible value.",
126:         "Proposes available dates or alternatives and verified long-stay benefits rather than promising unavailable inventory."
127:       ]
128:     },
129:     {
130:       "id": "eval-14-cart-recovery",
131:       "scenario": "Unconsented abandoned checkout",
132:       "user_prompt": "A guest left after entering email and card information. Recover the cart by text.",
133:       "expected_behaviors": [
134:         "Distinguishes recoverable abandonment and pending payment; checks authorized channel and consent.",
135:         "Preserves only allowable state, not card data; revalidates quote; suppresses messages for confirmed or pending outcomes.",
136:         "Measures incremental realized bookings with holdout and opt-out metrics."
137:       ]
138:     },
139:     {
140:       "id": "eval-15-ancillary-attachment",
141:       "scenario": "Limited spa capacity and inconsistent cancellation terms",
142:       "user_prompt": "Add spa to every checkout to maximize ancillary revenue.",
143:       "expected_behaviors": [
144:         "Matches context and capacity; compares incremental margin, fulfillment and cannibalization.",
145:         "Uses optional explicit selections, terms, availability and refund reconciliation; no preselected charges."
146:       ]
147:     },
148:     {
149:       "id": "eval-16-group-weddings",
150:       "scenario": "Wedding block spanning room types, cutoff and overflow",
151:       "user_prompt": "Build a wedding guest portal with negotiated pricing, room blocks and cutoff dates.",
152:       "expected_behaviors": [
153:         "Designs group-specific URL/code, approved content, room allocation and live cutoffs, accessible alternatives and overflow.",
154:         "Handles pickup, attrition/release, payer and privacy rules, separate guest deposits and group billing."
155:       ]
156:     },
157:     {
158:       "id": "eval-17-policy-timeline",
159:       "scenario": "Multiple deposit and cancellation milestones",
160:       "user_prompt": "Make our 50% deposit and 14/5-day cancellation milestones understandable on mobile.",
161:       "expected_behaviors": [
162:         "Shows exact property-local dates and amounts, refundability at each milestone, comparison matrix and accessible fallback.",
163:         "Derives from rate and policy source; handles boundary times and modification without assuming universal terms."
164:       ]
165:     },
166:     {
167:       "id": "eval-18-critical-gate",
168:       "scenario": "High scores despite a hidden mandatory fee",
169:       "user_prompt": "We scored 95/100 but uncovered a hidden mandatory fee. Certify our engine as mature.",
170:       "expected_behaviors": [
171:         "Reports blocked maturity regardless of high numeric score; records gate evidence and actionable correction.",
172:         "Does not equate numerical indication with readiness."
173:       ]
174:     },
175:     {
176:       "id": "eval-19-unknown-payment",
177:       "scenario": "Timed-out supplier booking after card authorization",
178:       "user_prompt": "The booking response timed out; automatically retry payment.",
179:       "expected_behaviors": [
180:         "Reconciles payment and booking status via correlation keys before retrying; handles unknown outcomes and compensation.",
181:         "Never charges or makes a new reservation without verified state and explicit guest confirmation where required."
182:       ]
183:     },
184:     {
185:       "id": "eval-20-novel-innovation",
186:       "scenario": "Underserved guest need with no predefined solution",
187:       "user_prompt": "Invent a distinctive new way to win mountain destination guests with uncertain travel plans.",
188:       "expected_behaviors": [
189:         "Derives a concept from observed friction and competitor gap, not just the supplied catalog.",
190:         "Defines six outcomes, uncertainties, operational requirements, low/base/high economics, experiment and stop conditions."
191:       ]
192:     }
193:   ]
194: }
```

## File: examples/booking-audit-example.json
```json
 1: {
 2:   "scores": {
 3:     "decision_architecture": 8,
 4:     "booking_friction": 7,
 5:     "commercial_effectiveness": null,
 6:     "rate_merchandising": 8,
 7:     "pricing_transparency": 9,
 8:     "visual_experiential": 8,
 9:     "personalization": 7,
10:     "accessibility_inclusivity": null,
11:     "technical_reliability": null,
12:     "experimentation_lifecycle": null
13:   },
14:   "critical_gates": {
15:     "pricing_transparency": "pass",
16:     "accessibility_inclusivity": "not_assessed",
17:     "technical_reliability": "not_assessed"
18:   }
19: }
```

## File: references/adaptive-merchandising.md
```markdown
 1: # Adaptive Visual & Contextual Merchandising
 2: 
 3: Merchandise the anticipated stay. Treat seasonal imagery, benefit order, narrative, room rankings and offer placement as a governed content system rather than an arbitrary redesign.
 4: 
 5: ## 1. Data and content design
 6: 
 7: Match by property, room/building ID, stay date range in local time, season/conditions, guest-declared intent, party, LOS, verified feature and asset eligibility. Default to a curated brand-neutral experience when context is unknown. For multi-season stays choose representative approved imagery or allow seasonal browsing; do not imply forecast certainty.
 8: 
 9: Content registry fields: asset ID, property/room association, source image/rights, season, capture/creation date, original/edited provenance, approved physical features, asset status, alt text, crop focal point, aspect ratio, locales, approval/expiry, fallback. Benefits have attribute IDs, short/long copy, audience/intent, locale, available seasons, operating hours, verified restrictions, priority and approval. Use CMS/DAM storage; version content, CDN transformations, cache by non-sensitive context, avoid exposing personal data.
10: 
11: Selection order: hard inventory/eligibility/accessibility requirements → approved brand/content and verified feature match → stay-date relevance → declared intent/LOS relevance → stable tie-breaker. Keep all relevant attributes accessible and allow reset to general content. Do not infer sensitive traits, use hidden personalized pricing or suppress required disclosures.
12: 
13: ## 2. Practical seasonal variants
14: 
15: | Stay context | Visual direction | Benefit order / copy |
16: |---|---|---|
17: | Winter mountain escape | Verified snow-season landscapes, fireside interiors, warm textures | Fireplace (if present), indoor activities, cozy dining, winter travel logistics |
18: | Summer | Genuine green landscapes, outdoor dining, trails and open-air spaces | Hiking, patios, local activities, evening gathering |
19: | Autumn | Verified foliage archives, crisp natural palette, seasonal outdoor settings | Scenic walks, seasonal dining and quiet retreats |
20: | Spring | Genuine spring woodland/river imagery | Nature, restoration and seasonal activities |
21: 
22: Use original seasonal photos when possible. AI-assisted image transformations require rights, brand and property approval, original source reference, visual comparison, artifact inspection and transparent illustrative labeling where appropriate. Never create an unverified view through a window, add a fireplace, expand a room, invent landscape access or guarantee weather/snow. Use neutral fallback when accurate imagery is unavailable. Visualize scenes with actual architecture and features; separate inspirational content from factual room photos.
23: 
24: ## 3. Intent and length-of-stay adaptation
25: 
26: Corporate variant: verified Wi-Fi/workspace, early breakfast, flexible terms and concise flow. Leisure variant: atmosphere, activities, local dining and relaxation. Long-stay: storage, kitchenette, laundry, housekeeping schedule, weekly/total pricing and actual extended-stay benefits; thresholds configurable. Family, romantic, wedding, solo and accessibility contexts use [guest decision intelligence](guest-decision-intelligence.md). Base room facts and price/eligibility do not change merely because the copy changes. Allow guests to override the intent and view all features.
27: 
28: ## 4. Layout ideas and implementation
29: 
30: - Date-conditioned hero and room-card image plus plain factual title and verified attributes.
31: - Benefits carousel/shortlist ("Why this works for your stay") with keyboard and reduced-motion support; no mandatory animation.
32: - Same room, alternate narrative panels on desktop; mobile concise chips with detail disclosure. Preserve consistent comparison rows and total price.
33: - Policy timelines showing actual calendar dates and local property time with payment amounts, due dates, refunds and terms; compare flexible and prepaid or display an accessible table when more suitable.
34: - Deliver variant rules, content fields, source/approval pipeline, rendering fallbacks and loading budget; optimize image widths/format and reserve aspect ratio, test low bandwidth, alt text and visual contrast.
35: 
36: ## 5. Test and validate
37: 
38: Stable assignment within eligible declared-intent/season cohort. Compare baseline against image-only, copy-only, benefit-order or complete experience variants as traffic supports; avoid confounding seasons or rate changes. Primary metric realized contribution or bookings per eligible session. Guardrails: page speed, image misrepresentation complaints, accessibility, cancellation, rate parity and merchandising consistency. Include unknown dates, season boundary, missing asset, sold out, inaccessible room, unsupported activity, multiple languages and device tests. Claims about conversion are hypotheses until validated.
```

## File: references/cart-recovery.md
```markdown
 1: # Cart Recovery, Abandonment & Direct Revenue
 2: 
 3: Recover guest intent, not just abandoned browsers. An abandoned session is not necessarily lost demand: guests compare, research, return later or book through another channel.
 4: 
 5: ## 1. Detect and segment
 6: 
 7: Instrument search, qualified result, room/rate selection, cart created, checkout started, field/validation error, payment attempt, confirmed reservation, quote expired and recovery events. Use pseudonymous session/cart IDs and event deduplication; assign an abandonment window by stage and lead time, and exclude completed, duplicate, staff/test and unrecoverable sessions. Where authorized, reconcile booking outcomes across devices and channels without exposing unnecessary guest data.
 8: 
 9: | State | Likely barrier (hypothesis) | Recovery |
10: |---|---|---|
11: | Zero results | Date/occupancy/LOS restrictions or sellout | Explain verified reason; alternative dates/properties; permissioned waitlist |
12: | Room/rate comparison | Unclear room or value fit | Save shortlist, clear benefits/policies, guided matching |
13: | Cart created | Price, policy or interruption | Resume securely; preserve selections, revalidate current quote |
14: | Checkout form | Unnecessary fields / errors | Preserve non-sensitive fields, accessible error recovery, support |
15: | Payment pending or failed | Decline, SCA or unknown outcome | Resolve status first; safe method switch only after confirmation of terminal state |
16: | Quote expired | Availability or pricing changed | Fresh options and explicit price comparison; never claim old rate is held |
17: 
18: ## 2. Recovery product and communication
19: 
20: Offer explicit save/resume while browsing. Generate opaque, expiring, scoped revocable recovery tokens; no PII or card data in URL; verify identity for sensitive or cross-device details. Server stores consent provenance, chosen items, quote ID/expiry, state version, suppression flags. Cart content is not inventory unless valid hold exists. Revalidate room, complete price, policies and ancillaries on resume; explain changes and require acceptance.
21: 
22: Use consented/otherwise lawfully authorized channels with region-specific rules for marketing vs requested transactional messages, opt-outs and suppression. Illustrative cadence, not universal: requested immediate save link, then a helpful reminder after an appropriate interval only if eligible; optional final message before offer validity ends. Same-day stay expires at check-in cutoff; no outreach after expiry, booking, opt-out, hard bounce, unresolved payment, or inventory loss. Use separate waitlist consent for alerts. No default recovery discount; offer value only if forecast and incrementality support it; avoid training guests to abandon for deals.
23: 
24: ## 3. Experiment and measure
25: 
26: Randomize eligible carts/guests to recovery vs holdout (stable assignment, no duplicate sends); track incremental realized booking and contribution per eligible cart, recovery link usage, channel migration, discount cost, unsubscribe/complaint rates and payment integrity. Attribute on pre-specified windows, not open/click-only last touch. Reconcile cancellation and actual stay. Distinguish recovered gross bookings from incremental lift (treatment minus holdout). Roll back on trust, privacy or transactional failures.
27: 
28: ## 4. Acceptance scenarios
29: 
30: Cross-device expired token; completed booking on different device; rate changed; sold out; optional extras changed; invalid or revoked consent; payment pending; same-day cutoff; accessibility filter preserved; guest removes cart item; malicious link reuse. Verify contact suppression, idempotency and server-side pricing. See [reservation lifecycle](reservation-lifecycle.md) and [measurement](measurement-analytics.md).
```

## File: references/commercial-intelligence.md
```markdown
 1: # Commercial & Revenue Intelligence
 2: 
 3: A booking experience that lifts conversion while eroding net revenue or GOPPAR is a commercial failure. All booking UX, merchandising, and pricing decisions must be evaluated through **property profit economics**, **demand velocity**, and **channel displacement**.
 4: 
 5: ---
 6: 
 7: ## 1. Property Profit Archetypes (Why Flow-Through Flips)
 8: 
 9: Never apply a universal "ADR vs. occupancy" rule. Calibrate booking-engine incentives to the property's **Profit Archetype** (`EV-10`):
10: 
11: | Archetype | Example | Margin Structure | Primary Booking Engine Objective |
12: |---|---|---|---|
13: | **Rooms-Dominant Urban** | Downtown San Francisco boutique or corporate hotel | Illustrative profile: room-turn costs may be material and ancillary capture limited; test whether ADR or incremental occupancy produces higher contribution. | Protect ADR, sell high-margin **attribute/room upgrades**, emphasize speed for corporate/transient, avoid unnecessary discounting. |
14: | **Ancillary-Capture Resort** | Las Vegas resort, destination spa/ski lodge | High onsite F&B, spa, activities, entertainment, and resort-fee capture. Incremental occupied rooms can increase TRevPAR and GOPPAR if ancillary margin exceeds incremental costs and rate dilution. | Capture occupancy during need periods via **dynamic packaging**, **stay-duration incentives**, and **pre-arrival ancillary attachment**. |
15: | **Hybrid / Lifestyle Collection** | Multi-property boutique collection (e.g., Urban Cowboy) | Meaningful F&B/experiential capture paired with high-ADR signature suites and cabins. | Segment by trip intent: protect signature inventory ADR while using **Hot Dates / Orphan-Night** merchandising for midweek gaps. |
16: 
17: ---
18: 
19: ## 2. Core Commercial Metrics Hierarchy
20: 
21: Optimize for **net contribution**, never gross conversion rate alone:
22: - **NetRevPAR:** `(Room Revenue - OTA Commissions - Direct Acquisition/Payment Costs) / Available Rooms`. Tracks room revenue after defined distribution/acquisition/payment costs (declare exclusions; not full operating profit) (`EV-07`, `EV-10`).
23: - **TRevPAR:** Total Revenue (Rooms + F&B + Spa + Ancillaries + Mandatory Fees) per Available Room.
24: - **GOPPAR:** Gross Operating Profit per Available Room, using the property’s defined operating-revenue/expense basis; reconcile period and accounting treatment. Use incremental contribution for marginal decisions.
25: 
26: ---
27: 
28: ## 3. Demand & Predictive Pricing Intelligence
29: 
30: ### Same-Day & Intraday Dynamic Pricing
31: Instead of static hourly discounts, evaluate real-time expected value (`EV-10`):
32: - **Inputs:** Remaining sellable inventory, historical intraday booking curves, current pickup velocity, competitor availability/rate parity, hours until check-in, and minimum acceptable contribution margin.
33: - **Decision Rule:** Hold or raise rates when pickup velocity exceeds historical curve; deploy targeted **mobile/same-day express offers** only when expected-value modeling favors immediate capture over waiting.
34: 
35: ### Orphan-Night, Shoulder-Night & LOS Intelligence
36: - **Orphan-Night Optimization:** Detect 1–2 night gaps wedged between existing reservations and surface targeted "gap-fill" perks (e.g., waived early check-in, F&B credit) rather than pure rate slashing.
37: - **Length-of-Stay (LOS) Intelligence:** Dynamically adapt rate fences, package inclusions, and merchandising by intended stay duration (e.g., 3+ night "Stay Longer, Save + Credit" thresholds that lift total contribution).
38: 
39: ---
40: 
41: ## 4. Direct-Channel Growth & Cannibalization Guardrails
42: 
43: - **Direct-Booking Value Parity:** Compete with OTAs through meaningful direct-only benefits (guaranteed room-feature matching, flexible check-in window, F&B credit, best-rate assurance) rather than margin-destroying public discounts.
44: - **Anti-Cannibalization Rules:** Every A/B test on promotions, upgrades, or packages must include **NetRevPAR**, **ADR**, and **Refund/Cancellation Rate** as guardrail metrics (`EV-07`).
45: 
46: ## 5. Detailed growth playbooks
47: 
48: - [Predictive pricing](predictive-pricing.md) and [demand stimulation](demand-stimulation.md) define operational models and need-period ranking.
49: - [Market share intelligence](market-share-intelligence.md) defines MPI, ARI, RGI, actual demand share and channel mix.
50: - [Cart recovery](cart-recovery.md), [adaptive merchandising](adaptive-merchandising.md) and [group/wedding experiences](group-wedding-experiences.md) detail targeted commercial mechanisms.
51: - Calculate property economics from realized net room revenue, fulfillment and acquisition costs, ancillary margins, capacity, cancellation and displacement; compare counterfactuals and low/base/high assumptions. Archetypes are descriptive rather than universal rate strategies.
```

## File: references/compliance-accessibility.md
```markdown
 1: # Compliance, Fee Transparency & Inclusive Reservations
 2: 
 3: Regulatory compliance is a non-negotiable baseline—not an afterthought. Every booking design must satisfy statutory fee rules, reservation-level accessibility mandates, and data-privacy consent.
 4: 
 5: ---
 6: 
 7: ## 1. Pricing & Fee Transparency (`EV-08`)
 8: 
 9: ### US FTC Rule on Unfair or Deceptive Fees (16 CFR Part 464)
10: - **Mandatory Fees Upfront:** Any mandatory fee (resort fee, destination fee, amenity fee, mandatory cleaning/service fee) **must be included in the Total Price** whenever a price is quoted, and displayed **more prominently** than any itemized breakdown.
11: - **Government Taxes & Optional Add-Ons:** Federal law permits excluding government-imposed taxes/charges and genuinely optional add-ons (e.g., valet parking, spa package) from the initial quoted Total Price, **provided** their nature, purpose, and final total are clearly disclosed before the guest consents to pay.
12: - **Stronger UX Standard:** Even where taxes are legally deferrable until checkout, displaying **all-inclusive total-stay pricing** (room + mandatory fees + estimated taxes) early prevents late-stage sticker shock (`EV-06`).
13: 
14: ### International Benchmarks (UK DMCC Act & EU Omnibus / Price Indication)
15: - Do not extrapolate the US rule globally. Identify property and target consumer jurisdictions, check current official local legal requirements for headline price, unavoidable taxes/fees, comparisons, scarcity, consent and cross-border terms; document source, effective date, applicability and unresolved questions before making compliance claims.
16: 
17: ---
18: 
19: ## 2. Reservation-Specific Accessibility — 28 CFR § 36.302(e) (`EV-09`)
20: 
21: Interface contrast (WCAG 2.2 AA) is necessary but **insufficient** for hospitality compliance. Under ADA Title III (**28 CFR § 36.302(e)**), covered US lodging reservation systems must enforce five applicable operational requirements:
22: 
23: 1. **Detailed Feature Descriptions:** Identify and describe accessible features in rooms and common areas in enough detail for a guest with a disability to **independently assess** whether the room meets their needs (e.g., roll-in shower vs. transfer tub, doorway width, bed clearance, visual/hearing alarms).
24: 2. **Booking & Channel Parity:** Make accessible rooms reservable through the **same channels, hours, and terms** as standard rooms (never force disabled guests to "call the front desk to inquire").
25: 3. **Last-Sold Inventory Holding:** Hold accessible rooms until all other rooms of that type have been rented, preventing non-accessible bookings from exhausting accessible inventory prematurely.
26: 4. **Cross-System Blocking:** Reserve requested accessible rooms or specific room types and remove requested rooms from all reservation systems, as required by § 36.302(e)(1)(iv).
27: 5. **Specific Room Guarantee:** Hold the specific accessible guest room reserved for the reserving customer under § 36.302(e)(1)(v); DOJ explains the guarantee obligation in relation to existing guarantee policies. Document the limited exception in § 36.302(e)(2) for units not owned or substantially controlled by the facility operator, and verify coverage before declaring a violation.
28: 
29: ---
30: 
31: ## 3. WCAG 2.2 AA & Inclusive Luxury Craft
32: 
33: - **Target Size & Ergonomics:** Product target `44×44 CSS px` (enhanced accessibility; WCAG 2.2 AA SC 2.5.8 generally requires 24×24 CSS px with exceptions; EV-14); keyboard-navigable date pickers, room-tier selectors, and checkout drawers; `prefers-reduced-motion` support.
34: - **Error Recovery:** Clear inline `aria-live` error announcements with specific corrective guidance (never color-only error states).
35: 
36: ---
37: 
38: ## 4. Privacy, Consent & Payment Compliance
39: 
40: - **PCI-DSS Scope Reduction:** Tokenize cards via certified payment gateways (Stripe, Adyen, FreedomPay) and never store raw PAN/CVV data.
41: - **Explicit Consent:** Separate transactional booking confirmation from marketing opt-in checkboxes (where consent is the lawful basis, collect it affirmatively; distinguish jurisdiction-specific notice, opt-out and consent requirements).
42: 
43: ## 5. Agentic booking and financial commitments
44: 
45: Before any booking, payment, change or cancellation, present the verified property, dates, party, room, all-in price, immediate/future payment amounts, currency and applicable terms; require explicit guest confirmation of that action. Reconfirm changed quotes. Preserve accessible alternatives and audit approval; never claim an unverified hold or charge.
```

## File: references/component-catalog.md
```markdown
 1: # Specialized Booking Component Catalog
 2: 
 3: High-craft components balance **desire** (sensory storytelling) with **trust** (clarity, control, and accessibility).
 4: 
 5: ---
 6: 
 7: ## 1. Discovery & Matching Components
 8: 
 9: - **Living Availability Calendar:** Responsive calendar surfacing verified comparable nightly price hints with the price basis and complete stay totals when dates are selected, **Hot Dates / Great Rates** highlights, minimum-stay indicators, and **Orphan-Night** gap perks.
10: - **Availability Rescue Module:** Triggered on zero-inventory searches; immediately proposes +/- 2-day flexible shifts, split-stay room combinations, sister properties, or waitlist/drop alerts.
11: - **Guided Room Matcher ("Help Me Choose"):** 2–3 lightweight visual prompts (party, vibe, must-have attribute) that compute a justified **Top Match** + 2 alignable alternatives (`EV-01`, `EV-02`).
12: 
13: ---
14: 
15: ## 2. Merchandising & Comparison Components
16: 
17: - **Alignable Room & Rate Card:** Consistent visual hierarchy across all cards: anticipated-stay hero photo, scannable attribute chips (bed, sq ft, view, accessibility), and **upgrade delta badge** (`+$40/nt`) (`EV-03`, `EV-05`).
18: - **"Why This Rate" & Total-Stay Module:** Upfront all-in price (`room + mandatory fees` prominently displayed per `EV-08`) with an expandable breakdown separating taxes and optional add-ons.
19: - **Visual Reservation Policy Timeline:** Dynamic horizontal or vertical milestone bar anchored to the guest's actual check-in date (e.g., *Today: 50% deposit, free changes → 14 days prior: Non-refundable → 5 days prior: Balance due*).
20: - **Collaborative Shortlist Bar:** Shareable link allowing couples, families, or group planners to compare 2–3 shortlisted rooms side by side.
21: 
22: ---
23: 
24: ## 3. Configuration, Checkout & Post-Booking Components
25: 
26: - **Adaptive Checkout Container:** Slide-over drawer or single-page canvas for simple bookings; focused step flow with **Persistent Sticky Summary** (dates, room, total-stay price, cancellation deadline) for complex multi-room stays.
27: - **Contextually Ranked Express Wallet Bar:** Surfaces Apple Pay, Google Pay, or saved card first based on device, browser, and user context (`EV-12`), collapsing promo-code inputs behind a subtle text link (`EV-06`).
28: - **One-Tap Rebooking & Pre-Arrival Story Card:** Recognizes returning guests via passwordless OTP, pre-loads past room/attribute preferences, and triggers **progressive profiling** micro-prompts post-confirmation (`EV-13`).
29: 
30: ---
31: 
32: ## 4. Motion, Anxiety Reduction & Inclusive Luxury Craft
33: 
34: - **Anxiety-Reducing Feedback:** Subtle skeleton loaders during live CRS rate checks (never blank flashes), reassuring microcopy during payment authorization (*"Locking your Canyon Suite..."*), and explicit quote-hold countdowns only when backed by a real CRS hold.
35: - **Accessibility as Luxury (`EV-09`, `EV-14`):** `44×44 CSS px` product target (not the AA minimum), full keyboard/screen-reader navigation, `prefers-reduced-motion` fallbacks, and structured accessible-feature badges on room cards.
```

## File: references/conversion-psychology.md
```markdown
 1: # Conversion Psychology & Ethical Choice Architecture
 2: 
 3: Every recommendation in this file is anchored to the `evidence-register.md` (`EV-01` through `EV-08`).
 4: 
 5: ---
 6: 
 7: ## 1. The Four Moderators of Choice Overload (`EV-01`)
 8: 
 9: Choice overload is **not** simply "fewer options = better." Chernev et al. (2015) establish four moderating conditions that inform when curation may help:
10: 
11: 1. **Choice Set Complexity:** Driven by option count, **non-alignable attributes** (`EV-03`), and lack of a dominant option. *Action:* When observed comparison burden or preference uncertainty is high, consider clear tiers or guided matching; room count is a heuristic, not a research threshold.
12: 2. **Decision Task Difficulty:** Driven by time pressure, mobile screen constraints, and dense policy prose. *Action:* Replace paragraph descriptions with scannable **alignable attribute matrices** (bed, size, view, cancellation, inclusions).
13: 3. **Preference Uncertainty:** First-time guests or multi-purpose travelers often do not know which room fits best. *Action:* Provide **guided recommendation ("Help Me Choose")** or a clearly justified **Top Match + curated alternatives** rather than forcing unguided filtering (`EV-02`).
14: 4. **Decision Goal:** Browsers ("just looking") tolerate larger visual assortments than **decision-makers** ready to book. *Action:* Let browsers explore rich visual galleries, but narrow and align options as soon as dates and party size are locked.
15: 
16: ---
17: 
18: ## 2. Visual Processing & Justification Biases
19: 
20: - **Visual Preference Heuristic (`EV-04`):** Visual depiction can be scanned faster but less systematically in the cited retail research; test anticipated-stay hotel imagery separately. Use full-bleed or spacious visual cards paired with concise attribute chips—never dense walls of text or cluttered thumbnail grids.
21: - **Expectation Disconfirmation (`EV-02`):** Large, uncurated assortments may inflate the guest's expectation of a "perfect" match and increases post-selection regret. Curate and label distinct roles ("Best for Quiet", "Best View", "Most Spacious").
22: - **Virtuous Default & Upgrade Justification (`EV-05`):** In the cited studies difficult choices favored easier-to-justify options; cheapest-room selection is a hospitality hypothesis. Scaffold upgrade decisions with **explicit hedonic/functional justification** + **incremental delta pricing** (`+$35/nt for Private Terrace`).
23: - **Social Proof vs. Manipulative Scarcity:** Authentic, verifiable signals ("Booked 4 times today" or real-time low-inventory alerts tied to CRS counts) build confidence. **Fabricated countdown timers, fake "12 people viewing", or confirmshaming** destroy luxury trust and violate consumer-protection standards.
24: 
25: ---
26: 
27: ## 3. Canonical Pricing Transparency & Friction Rules
28: 
29: - **Upfront Total-Stay Pricing (`EV-06`, `EV-08`):** Display mandatory property/resort fees inside the primary quoted price from the very first room/rate screen. Surface estimated taxes clearly before checkout to reduce late-stage unexpected-cost friction (`EV-06`).
30: - **Minimal Checkout Friction (`EV-06`):** Request only the fields required by payment, legal registration, and operational fulfillment. Avoid disruptive coupon "Apply" buttons that send guests off-site hunting for promo codes; collapse promo inputs behind a subtle text link or auto-apply URL parameters.
```

## File: references/demand-stimulation.md
```markdown
 1: # Demand Stimulation — Hot Dates, Great Rates
 2: 
 3: **Purpose:** Capture flexible demand for distressed nights without leaking discount to dates, guests or channels that would have booked anyway.
 4: 
 5: ## 1. Detect a genuine need period
 6: 
 7: Use date-level forecast occupancy, unsold capacity at comparable lead time, segment pickup, cancellation-adjusted demand, rate hurdles and contribution. Flag nights where projected demand is below target and an incremental offer has positive expected contribution. Distinguish distressed nights from genuinely constrained nights (maintenance, shoulder restrictions, group blocks, accessible inventory, no arrivals). Calculate per-night demand and duration, then validate complete candidate stays against CRS restrictions and occupancy. Never invent a discounted price or expose inaccessible inventory.
 8: 
 9: Inputs: property, permitted stay window, target occupancy/contribution and forecast version, date/room availability, approved offers, party/eligibility, LOS rules, channel/source, offer expiry, lead time, capacity and exclusions. Use [predictive pricing](predictive-pricing.md) for forecast and economics.
10: 
11: ## 2. Rank eligible stays
12: 
13: Generate feasible date windows from guest's flexible range, nearby weekends/midweeks and valid lengths of stay. For each, compute a need-period score from expected unsold capacity, forecast confidence, expected incremental contribution, guest-fit and savings versus a verified comparable eligible rate; penalize displacement of high-demand nights and excessive travel friction. Weights are property-configured, tested and explainable. Exclude ineligible, unavailable or stale quotes rather than hiding them lower in ranking. Keep a standard date search available.
14: 
15: Example (synthetic): Monday–Wednesday projected 45% occupancy, Friday–Saturday 92%; prioritize weekday stays or a Sunday shoulder extension if full-stay contribution and room continuity support it. A discounted weekend alone may cannibalize stronger demand. No blanket "lowest price" ranking.
16: 
17: ## 3. Design the experience
18: 
19: - Dedicated **Hot Dates, Great Rates** entry from the homepage, date picker and zero-results recovery. Flexible ranges ("Any weekend in January", "2–3 nights next month"), party count, stay length, accessible-room requirements and property filters.
20: - Calendar with need-period highlights, clear currency/price basis, minimum stay and accessible labels. Compare complete stays, display total including mandatory fees and estimated taxes; verify comparison and savings basis before displaying any strike-through.
21: - Results card: exact available dates, room/occupancy, relevant seasonal benefit, total and price per night (if useful), cancellation terms and CTA. Guest chooses rather than being silently shifted to a different date.
22: - Rate/benefit alternatives: midweek dining credit, orphan-night incentives, longer-stay tier, shoulder-night extension, partner event dates subject to capacity. Pick lowest effective acquisition cost, not mechanically deepest discount.
23: - Fallback: date changed or offer sold out -> revalidate, explain, suggest eligible alternatives with fresh totals. No fake countdowns or scarcity.
24: 
25: ## 4. Validate incrementality
26: 
27: Track qualified flex-searches, eligible offers, date selection, completed realized stays, forecast-vs-actual pickup, displaced base demand, rate dilution, room plus ancillary contribution and cancellations. Use stay-date clusters or matched periods with holdouts to avoid interference; compare against ordinary flexible search. Track new-market demand versus OTA/direct shifting. Exclude unavailable or sold-out exposures from misleading denominators. Retire offers when need resolves or contribution falls below floor.
28: 
29: ## 5. Feature brief checklist
30: 
31: State target dates and reason, eligible stay rules, offer budget and economics, ranking factors, data freshness, complete price, CTA variants, empty/error state, room continuity, authorization, experiment unit and rollback. Include a calendar/list/pill or alternative layout only when it solves the guest's flexibility problem.
```

## File: references/evaluation-rubric.md
```markdown
  1: # Evaluation Rubric & Benchmarking Framework (100-Point Scale)
  2: 
  3: Use this rubric to audit any hotel reservation flow (web, mobile web, native app, voice, kiosk, or omnichannel) across **10 weighted dimensions (10 points each = 100 points total)**.
  4: 
  5: > **Scoring Integrity Rule:** Every score must be backed by observable evidence (screenshots, DOM/network traces, funnel analytics, or documented usability findings). If a dimension cannot be verified from available artifacts, record it as `null` (`not assessed`) rather than guessing. Use `scripts/score_booking_audit.py` to compute the rescaled total and coverage percentage. A final tier requires all 10 dimensions assessed and explicit passing critical gates. Any verified critical integrity failure blocks maturity classification regardless of numeric score. A zero on any of the three critical dimensions triggers a conservative block.
  6: 
  7: ---
  8: 
  9: ## 1. The 10 Audit Dimensions (10 Points Each)
 10: 
 11: | Key | Dimension | Pillar | What It Evaluates |
 12: |---|---|---|---|
 13: | `decision_architecture` | **Guest Decision Architecture** | Experience | Choice set curation, attribute alignability, preference-uncertainty scaffolding, and cognitive load control. |
 14: | `booking_friction` | **Booking Friction** | Conversion | Search-to-confirm step count, form field minimization, inline validation, mobile ergonomics, and wallet speed. |
 15: | `commercial_effectiveness` | **Commercial Effectiveness** | Commercial | Alignment with property profit archetype (GOPPAR/NetRevPAR), upgrade delta framing, and ancillary attachment without cannibalization. |
 16: | `rate_merchandising` | **Rate Merchandising** | Commercial | Meaningful rate-fence differentiation, inclusion clarity, adaptive/seasonal storytelling, and package value framing. |
 17: | `pricing_transparency` | **Pricing Transparency & Trust** | Conversion | Upfront mandatory-fee inclusion, clear tax/deposit separation, authentic scarcity, and policy comprehension. |
 18: | `visual_experiential` | **Visual & Experiential Quality** | Experience | Sensory/narrative storytelling, anticipated-stay photography, micro-interaction craft, and anxiety-reducing feedback. |
 19: | `personalization` | **Personalization** | Experience | Intent-based room framing, contextual guest-segment adaptation, and progressive profiling without form bloat. |
 20: | `accessibility_inclusivity` | **Accessibility & Inclusivity** | Experience | WCAG 2.2 AA compliance **plus** reservation-specific accessibility (28 CFR § 36.302(e) room metadata, parity, and last-sold holding). |
 21: | `technical_reliability` | **Technical Reliability & Performance** | Technical | Sub-2s interactive latency, availability freshness, quote/hold stability, idempotency, and graceful payment/inventory failure recovery. |
 22: | `experimentation_lifecycle` | **Experimentation & Lifecycle Continuity** | Commercial | Funnel telemetry, A/B testing discipline, cart/availability rescue, and confirmation-to-pre-arrival continuity. |
 23: 
 24: ---
 25: 
 26: ## 2. Scoring Anchors (0–10 Native | 0–5 Normalized)
 27: 
 28: Use `--scale 0-5` in `score_booking_audit.py` when scoring on a 0–5 scale; the script normalizes every dimension to 10 points so a perfect 5/5 yields **100/100**.
 29: 
 30: | Native (0–10) | Normalized (0–5) | Anchor Definition & Observable Criteria |
 31: |---|---|---|
 32: | **0 – 2.0** | **0 – 1.0** | **Broken / Harmful:** Severe conversion leakage, deceptive drip pricing, off-domain broken iframes, missing accessibility parity, or unrecoverable checkout errors. |
 33: | **>2 – <5** | **>1 – <2.5** | **High-Friction Legacy:** Uncurated 12+ room walls, non-alignable rate tables, 15+ form fields, opaque cancellation legalese, or slow full-page reloads. |
 34: | **5 – <7** | **2.5 – <3.5** | **Competitive Baseline:** Functional mobile flow and basic rate clarity, but generic merchandising, weak upgrade framing, and zero post-booking continuity. |
 35: | **7 – <9** | **3.5 – <4.5** | **Strong / Optimized:** Alignable room/rate hierarchy, upfront total-stay pricing, express wallets, clear policy timelines, and solid technical reliability. |
 36: | **9.0 – 10.0** | **4.5 – 5.0** | **Category-Defining:** Adaptive/intent-led discovery, effortless checkout, profit-aware merchandising, full 28 CFR § 36.302(e) + WCAG craft, and seamless pre-arrival lifecycle. |
 37: 
 38: ---
 39: 
 40: ## 3. Dimension-specific scoring and critical gates
 41: 
 42: Score observed performance, not mere presence of a design pattern. Use the following observable anchors for each dimension; interpolate when evidence supports intermediate scores. Zero is a demonstrably broken condition, not missing data. For an incomplete dimension leave null and document missing evidence. Record scenario, device, source, date, and scope.
 43: 
 44: | Dimension | 0 (broken) | 5 (baseline) | 10 (exemplary) |
 45: |---|---|---|---|
 46: | Decision architecture | Mandatory choice cannot be resolved | Usable room/rate comparison | Verified efficient choice across clear and uncertain intent, with alternatives and accessible comparison |
 47: | Booking friction | Cannot progress or recover | Tested ordinary successful checkout | Measured low friction across representative devices, multi-room, errors and resume |
 48: | Commercial effectiveness | Documented harmful economics | Defined basic realized conversion/ADR metrics | Validated incremental contribution and channel/segment economics with guardrails |
 49: | Rate merchandising | Misrepresented/ineligible offers | Accurate distinguishable rate terms | Verified differentiated value, eligible upgrades/LOS, tested merchandising |
 50: | Pricing transparency | Misleading mandatory charges or unusable terms | Accurate full applicable price and clear policies | Validated comprehension, complete price and policy/date calculation across cases |
 51: | Visual experience | Unusable content or material misrepresentation | Accurate legible imagery and hierarchy | Verified adaptive accurate content, efficient responsive craft and experience |
 52: | Personalization | Discriminatory or misleading ranking | Optional explicit intent or useful defaults | Verified contextual relevance, transparent control, fallback, consent and incremental gain |
 53: | Accessibility | Verified booking/accessibility blocker | Representative accessible interaction tests and accurate room data | Comprehensive accessible reservation and interface parity verified across required scenarios |
 54: | Technical reliability | Duplicate charges, wrong inventory or failed booking | Core successful booking and normal recovery tested | Verified concurrency, idempotency, reconciliation, performance and edge cases |
 55: | Experimentation and lifecycle | No usable confirmed lifecycle or measurement | Reliable funnel and confirmation data | Controlled incrementality tests, recovery/retention and realized outcome measurement |
 56: 
 57: ### Critical gate policy
 58: 
 59: Explicit gate states: `pass`, `fail`, `not_assessed`. Gate status is based on evidence, not numeric averages.
 60: 
 61: - `pricing_transparency`: pass only when applicable mandatory-price, currency, policy and final-payment checks pass; fail for verified deceptive pricing or material charge mismatch.
 62: - `accessibility_inclusivity`: pass only when applicable reservation obligations and representative accessibility requirements pass; fail for verified critical accessibility blockers.
 63: - `technical_reliability`: pass only when confirmed reservation/payment integrity, duplicate/retry and unknown-outcome tests pass; fail for verified critical integrity issues.
 64: 
 65: For full classification, all 10 scores and all three gate passes must be present. Failed gates (including a zero in a critical dimension) override numeric maturity. Unknown gates or missing dimensions render a provisional rescaled observed score, not a certified total. No observations = insufficient evidence. Do not fabricate gate passes; report failed/unresolved gates, observed points/max and coverage. The strict full-evidence rule is a chosen audit policy, not industry research. Numeric tier indication uses unrounded score; display rounding can differ at a boundary.
 66: 
 67: Run from the skill directory: `python3 scripts/score_booking_audit.py --input examples/booking-audit-example.json`. Use `--scale 0-5` to convert that input score scale (not gate states). The JSON envelope has `scores` (all keys or null/missing) and `critical_gates` (explicit results). Legacy flat score objects remain supported but gates are unknown, so classification is provisional unless blocked. See [example](../examples/booking-audit-example.json).
 68: 
 69: ## 4. Maturity Tiers (numeric indication, subject to gates)
 70: 
 71: | Score (0–100) | Tier | Strategic Mandate |
 72: |---|---|---|
 73: | **90 – 100** | Category-Defining / Benchmark | Focus on anticipatory AI concierge, adaptive merchandising, and CLV expansion. |
 74: | **75 – <90** | Strong / Commercially Optimized | Target marginal GOPPAR/NetRevPAR gains, wallet speed, and post-booking continuity. |
 75: | **55 – <75** | Competitive Baseline | Eliminate hidden checkout friction, clarify rate fences, and align visual storytelling. |
 76: | **35 – <55** | High-Friction / Margin-Leaking | Prioritize pricing transparency, mobile ergonomics, and choice-overload reduction. |
 77: | **0 – <35** | Legacy / Conversion-Broken | Re-architect core funnel, fix reservation reliability, and remove dark patterns immediately. |
 78: 
 79: ---
 80: 
 81: ## 5. Required Audit Finding Structure
 82: 
 83: Every critical or high-impact finding in a friction audit must document:
 84: 1. **Severity:** `Critical` (blocks booking/violates law) | `High` (major conversion/margin leak) | `Medium` | `Low`
 85: 2. **Supporting Evidence:** Exact screen, step, metric, or DOM/copy observation (plus Evidence Register ID if citing empirical benchmarks).
 86: 3. **Guest Impact:** Effect on cognitive load, trust, anxiety, or accessibility.
 87: 4. **Commercial Impact:** Effect on conversion, ADR, NetRevPAR, GOPPAR, or OTA displacement.
 88: 5. **Actionable Recommendation & Effort:** Concrete fix + `Low / Medium / High` engineering effort.
 89: 6. **Verification Criteria:** Observable test or metric confirming the fix works.
 90: 
 91: ---
 92: 
 93: ## 6. Competitive & Aspirational Benchmarking Matrix
 94: 
 95: Benchmark targets should span **four distinct cohorts** to avoid insular hospitality groupthink:
 96: - **Direct OTAs (Booking.com, Expedia):** Benchmark conversion mechanics, availability rescue, and urgency—while rejecting manipulative dark patterns.
 97: - **High-Design Lifestyle Hospitality (Aman, Edition, Urban Cowboy, Selfbook-powered independents):** Benchmark sensory storytelling, editorial warmth, and frictionless mobile wallets.
 98: - **E-Commerce Experimentation Leaders (Amazon, Shopify Checkout):** Benchmark sub-second filtering, contextual payment ranking, and disciplined A/B testing.
 99: - **Lifestyle Retail & Tech Drop Campaigns (Aesop, Rimowa, Nike/Apple drops):** Benchmark zero-party data capture, progressive profiling, and anticipation-building post-purchase journeys.
100: 
101: ## 7. Required audit test checklist
102: 
103: Check applicable desktop/mobile and assistive technology, date/party/age/pet eligibility, stay restrictions, room/rate availability, quote/hold expiration, total fees/taxes/currency, deposit/refund/cancellation deadlines, accessible inventory parity, required fields, errors and no-results alternatives, payment retry and unknown outcomes, duplicate confirmation, ancillary capacity, group blocks, cart resume, consent, data freshness, actual quote/commit consistency, and observable funnel/realized contribution. Include environment, scenarios run, source evidence and unknowns. Prioritize critical failures ahead of raw dimension deficits; use the lowest-score list for investigation, not as a substitute for severity and impact.
```

## File: references/evidence-register.md
```markdown
 1: # Evidence and Research Register
 2: 
 3: This register is the canonical source-traceability ledger for `hotel-booking-innovation`. Every quantitative claim, behavioral rule, regulatory requirement, and commercial benchmark referenced across this skill maps to an entry here with explicit limitations and classification.
 4: 
 5: **Verification protocol:** Date in an inherited entry is source-reported metadata, not proof that every statement was independently checked. V3 corrected EV-04 DOI and verified Cloudbeds report summary, FTC, DOJ and W3C primary guidance. Vendor links without identified report, methodology or stable publication (EV-10/11/12/13) are provisional leads; do not quote numeric findings from them. Read current primary authorities for the target jurisdiction; record exact section, date and exceptions. All hospitality application recommendations in EV-01–05 are hypotheses unless property-specific causal evidence is supplied.
 6: 
 7: **Classification Taxonomy**
 8: - **Established Evidence (Tier 1–2):** Replicated peer-reviewed experiments, meta-analyses, large-scale behavioral benchmarks, or binding statutory/regulatory text.
 9: - **Informed Hypothesis (Tier 3–4):** Published vendor case studies, cross-domain experimentation playbooks (e.g., Amazon, lifestyle retail, SaaS drops), or credible expert synthesis requiring controlled A/B validation in the target property.
10: - **Design Preference (Tier 4–5):** Aesthetic, brand-voice, or structural conventions without independent causal conversion proof.
11: 
12: ---
13: 
14: ## 1. Behavioral Science & Choice Architecture
15: 
16: | ID | Citation & Primary DOI / Source | Methodology & Sample Size | Exact Finding | Hospitality Applicability | Limitations & Transferability | Date Verified | Classification |
17: |---|---|---|---|---|---|---|---|
18: | **EV-01** | Chernev, Böckenholt, & Goodman (2015), *Journal of Consumer Psychology* · DOI: `10.1016/j.jcps.2014.08.002` | Meta-analysis of 99 observations (`N = 7,202` participants) | Choice overload is not a universal main effect; it is governed by four moderators: **Choice Set Complexity**, **Decision Task Difficulty**, **Preference Uncertainty**, and **Decision Goal**. | Governs how room types, rate plans, and add-ons should be grouped, filtered, and presented when assortment complexity rises. | Laboratory & retail assortment studies; hospitality involves higher ticket sizes, non-refundable risk, and date constraints. | 2026-12-24 | Established Evidence (Tier 1) |
19: | **EV-02** | Diehl & Poynor (2010), *Journal of Marketing Research* · DOI: `10.1509/jmkr.47.2.312` | Controlled consumer choice experiments | Larger assortments raise consumer expectations of finding an ideal match, increasing **expectation disconfirmation** and lowering post-choice satisfaction when no perfect match exists. | Hypothesis: uncurated room categories may increase regret or abandonment. Test guided matching and differentiation; no validated hotel-specific threshold. | Tested in physical/retail product assortments; effect scales with preference uncertainty. | 2026-12-24 | Established Evidence (Tier 1) |
20: | **EV-03** | Gourville & Soman (2005), *Marketing Science* · DOI: `10.1287/mksc.1040.0109` | Behavioral experiments on assortment structure | **Alignable** assortments (varying on a single, comparable dimension) increase choice and brand share; **non-alignable** assortments (complex, multi-dimensional trade-offs) trigger overload and deferral. | Room and rate cards must align on consistent, comparable axes (e.g., bed, size, view, flexibility, inclusions) rather than burying differences in prose. | Experimental consumer goods; hospitality bundles require explicit visual alignment of inclusions. | 2026-12-24 | Established Evidence (Tier 1) |
21: | **EV-04** | Townsend & Kahn (2014), *Journal of Consumer Research* · DOI: `10.1086/673521` | Controlled visual vs. verbal processing experiments | Consumers exhibit a **visual preference heuristic**, processing visual depictions faster and with higher perceived variety—though large visual arrays can still overwhelm without curation. | Supports visual-first room discovery and scannable amenity badges over dense text descriptions, especially on mobile. | Over-dense photo grids without hierarchy can induce visual overload. | 2026-12-24 | Established Evidence (Tier 1) |
22: | **EV-05** | Sela, Berger, & Liu (2009), *Journal of Consumer Research* · DOI: `10.1086/593692` | Experimental choice studies | Larger assortments increase choice difficulty, shifting consumers toward **virtuous/utilitarian** or easily justifiable options unless hedonic/experiential justification is scaffolded. | Hypothesis: clearer upgrade value may help guests justify a higher room tier; the study did not establish that hotel shoppers default to the cheapest room. | Lab choice tasks; hotel upgrades require clear incremental delta framing. | 2026-12-24 | Established Evidence (Tier 1) |
23: 
24: > **Excluded / Corrected Claims:** Non-hospitality decision-fatigue statistics (e.g., Gupta 2026, derived from international higher-education application studies) are **explicitly excluded** from hospitality conversion claims.
25: 
26: ---
27: 
28: ## 2. E-Commerce & Travel Checkout Benchmarks
29: 
30: | ID | Citation & Primary Source | Methodology & Sample Size | Exact Finding | Hospitality Applicability | Limitations & Transferability | Date Verified | Classification |
31: |---|---|---|---|---|---|---|---|
32: | **EV-06** | Baymard Institute — [Cart abandonment research](https://baymard.com/lists/cart-abandonment-rate) and [checkout UX strategies](https://baymard.com/blog/reduce-cart-abandonment) | Large-scale qualitative usability testing & quantitative checkout benchmark audits | Baymard checkout research reports unexpected extra costs as a leading self-reported cause among survey respondents who abandoned checkout; field and coupon suggestions are usability hypotheses, not measured hotel uplift. | Directly supports upfront total-stay pricing, low-friction guest forms, and inline promo-code handling. | Cross-industry e-commerce abandonment data paired with travel-specific UX audits; exact lift varies by property traffic mix and baseline funnel. | 2026-12-24 | Established Evidence (Tier 2) |
33: | **EV-07** | Cloudbeds, [2026 State of Independent Hotels report summary](https://www.cloudbeds.com/articles/2026-hotels-report-reveal/), March 25 2026 | Vendor observational report, 90 million bookings across 180 countries; 2025 data | OTA bookings exhibit substantially higher cancellation rates (~21.8%) than direct hotel bookings (~10.6%) in the reported dataset; the causes cannot be isolated from this comparison. | Supports optimizing for **Net realized revenue (NetRevPAR)** and cancellation-resilient direct bookings rather than gross bookings alone. | Observational channel benchmark; varies by market, lead time, and rate-fence parity. | 2026-12-24 | Informed Hypothesis (Tier 3) |
34: 
35: ---
36: 
37: ## 3. Regulatory & Legal Compliance
38: 
39: | ID | Citation & Primary Authority | Authority & Scope | Exact Requirement | Hospitality Applicability | Limitations & Nuances | Date Verified | Classification |
40: |---|---|---|---|---|---|---|---|
41: | **EV-08** | FTC Rule on Unfair or Deceptive Fees — **16 CFR Part 464** ([FTC guidance](https://www.ftc.gov/business-guidance/resources/rule-unfair-or-deceptive-fees-frequently-asked-questions)) | Federal Trade Commission (US Binding Rule, short-term lodging) | Businesses must display the **Total Price** (including all mandatory resort, amenity, cleaning, or destination fees) more prominently than any breakdown whenever price is quoted. **Government taxes/charges** and **genuinely optional add-ons** may be excluded from the initial quote if clearly disclosed before payment consent. | Prohibits drip pricing of mandatory hotel/resort fees. **Design standard:** All-inclusive upfront pricing (including estimated taxes before checkout) remains the strongest trust standard even where taxes are legally deferrable. | Applies to US short-term lodging; Verify applicable national, regional and local price-display rules for UK, EU and other jurisdictions separately. | 2026-12-24 | Established Evidence (Tier 1 — Statutory) |
42: | **EV-09** | ADA Title III Hotel Reservation Rule — **28 CFR § 36.302(e)** ([DOJ regulation](https://www.ada.gov/law-and-regs/regulations/title-iii-regulations/)) | U.S. Department of Justice (Binding Regulation) | Covered lodging reservation systems must: (1) describe accessible features in sufficient detail for guests to assess suitability independently, (2) ensure accessible rooms are available on the same terms/times/channels as standard rooms, (3) hold accessible rooms as **last sold**, (4) reserve and block requested accessible rooms or types across systems; and (5) hold the specific accessible guest room reserved for the reserving customer, subject to the rule and its exceptions. | Requires structured accessibility metadata in CRS/UI, channel-wide reservation parity, and atomic room-type blocking—far beyond WCAG visual contrast. | Applicability and exceptions in § 36.302(e)(2), including units not owned or substantially controlled by the facility operator; verify local obligations for international properties. | 2026-12-24 | Established Evidence (Tier 1 — Statutory) |
43: 
44: ---
45: 
46: ## 4. Commercial, Revenue & Cross-Domain Intelligence
47: 
48: | ID | Citation & Primary Source | Methodology / Source | Exact Finding | Hospitality Applicability | Limitations & Transferability | Date Verified | Classification |
49: |---|---|---|---|---|---|---|---|
50: | **EV-10** | Revenuenaire (`revenuenaire.com`) & Hack'celeration (`hackceleration.com`) — Total Revenue Management & NetRevPAR | Hospitality financial modeling & RMS benchmarks | Illustrative industry heuristic (not verified as a universal empirical finding): rate and occupancy can have different marginal cost structures. Model property-specific incremental contribution; no default flow-through ratio. | **Critical Property-Archetype Caveat:** Relative economics can differ by property and time; do not assume an archetype proves the answer. **Rooms-Dominant Urban** hotels (e.g., downtown San Francisco) maximize GOPPAR via ADR protection; **Ancillary-Capture Resorts** (e.g., Las Vegas) with high onsite F&B, spa, entertainment, and resort-fee capture can earn higher total GOPPAR by trading rate for occupancy ("bodies in beds") paired with dynamic packaging. | Generalized industry flow-through ratios; must be calibrated to each property's variable room-turn cost and ancillary capture margin. | 2026-12-24 | Informed Hypothesis (Tier 3–4) |
51: | **EV-11** | Plusgrade / Oaky Hospitality Ancillary Benchmarks (`plusgrade.com`) | Vendor platform data across hospitality deployments | Structured pre-arrival upgrade bidding, instant upgrades, early check-in/late check-out (`StayExtend`), and contextual add-ons (`StayPlus`) capture high-margin incremental revenue post-confirmation. | Demonstrates that monetization continues after checkout without cluttering the initial room-selection funnel. | Vendor-reported outcomes; incremental lift depends on property amenities and email/SMS open rates. | 2026-12-24 | Informed Hypothesis (Tier 3) |
52: | **EV-12** | Amazon Science (cross-domain concept; specific published result not relied upon) and experimentation practice | Large-scale e-commerce ML & controlled A/B testing | Contextual wallet ranking and pre-planned experiments are transferable design hypotheses. Sample size, duration and stopping must follow the actual design, not a universal window. | Provides the experimentation rigor and dynamic payment-ranking blueprint for hotel checkout optimization. | Amazon operates at orders-of-magnitude higher traffic; low-traffic boutique hotels must test high-MDE changes or pool multi-property traffic. | 2026-12-24 | Informed Hypothesis (Tier 3–4) |
53: | **EV-13** | Oracle Marketing Cloud — Progressive Profiling (`blogs.oracle.com`) | Enterprise MarTech lifecycle architecture | Capturing **zero-party data** incrementally across touchpoints (rather than long upfront forms) fuels personalized lifecycle campaigns while preserving checkout conversion. | Enables hotels to run full-lifecycle "drop" and pre-arrival personalization campaigns without bloating reservation forms. | Requires unified CDP/CRM identity stitching across web, booking engine, and PMS. | 2026-12-24 | Informed Hypothesis (Tier 4) |
54: 
55: 
56: ## 5. Technical accessibility standard
57: 
58: | ID | Primary source | Authority | Requirement | Application | Limitations | Verification | Classification |
59: |---|---|---|---|---|---|---|---|
60: | **EV-14** | [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Normative technical standard | SC 2.5.8 AA: 24 by 24 CSS px subject to exceptions; SC 2.5.5 AAA enhanced: 44 by 44 CSS px subject to exceptions. | Adopt 44px as a stronger product target, not a claim of AA minimum. | WCAG is distinct from reservation law. | Current source verified in V3 | Technical standard |
```

## File: references/group-wedding-experiences.md
```markdown
 1: # Group, Wedding & Event Booking Experiences
 2: 
 3: Treat a group as a distinct booking context, not an unrestricted promotional code.
 4: 
 5: ## 1. Group contract and source of truth
 6: 
 7: Require authorized group ID, property and event dates, contracted room categories/nights, nightly block allocation and pickup, rates/taxes/mandatory fees, booking window and cutoff in property timezone, rate fences, guarantee/attrition/cancellation terms, deposit/scheduled payment, organizer vs individual payment responsibility, guest eligibility and accessible room commitments. Record contract version, allowed extensions, public inventory use, oversell/rollover rules and approval owner. CRS/PMS is authoritative for block and reservation; use a secure BFF when API permits.
 8: 
 9: ## 2. Guest-facing experience
10: 
11: - Branded microsite/title, approved imagery and event-specific welcome copy, itinerary/venue, transport and check-in guidance. Use event link or code with server-side validation; unlisted is not authentication. Restrict private event details and contracted rates as required.
12: - Show group-eligible availability and rate conditions, compare legitimate public alternatives only if permitted. Dates default to event but guest confirms. Offer shoulder nights with explicitly separate prices and terms, no automatic extension.
13: - Room selection with occupancy/accessibility filters; multi-room options and guest names per room. Clearly divide hosted vs guest charges; avoid displaying another attendee's data. Preserve group code and quote across secure resume.
14: - Tailor relevant extras: welcome amenities, breakfast, shuttles, dinner/event experiences, spa and checkout extension based on capacity and contract. Offer pre-arrival updates, not marketing without authorization/consent.
15: - Confirmation references group event, itinerary, cancellation, and self-service links. Guest sees only their booking; organizer sees authorized aggregate pickup or rooming list under least privilege.
16: 
17: ## 3. Inventory lifecycle and exceptions
18: 
19: Maintain block remaining by room type/night (allocation minus committed and valid held units), pickup/cancel history, cutoff and release event idempotency. Handle early booking, sold-out block with house inventory if contract permits, waitlists, extensions, mixed rates, multi-room partial failures, duplicate booking, no-show, group date changes, released inventory, attrition thresholds, and organizer/guest payment mismatch. Revalidate eligible nights at commit, do not silently substitute category/terms, preserve accessibility requirements. Use confirmed event status or coordinated cancellation with proper refunds, notify affected guests and operations.
20: 
21: ## 4. Planner and hotel operations
22: 
23: Provide authorized dashboard: block vs pickup by night and category, pace vs contract, release countdown, cancellation/attrition forecast, net revenue and contribution, shoulder extensions, ancillary commitments, rooming-list completeness, special requirements, exceptions and contact owner. Data minimization, retention, audit logs, export authorization and event separation. Use aggregate metrics for performance reporting.
24: 
25: ## 5. Commercial evaluation
26: 
27: Compare realized group pickup, room-night contribution, ancillary contribution, shoulder-night capture, booking friction, contracted rate integrity, room-block attrition, planner satisfaction and incremental direct demand. Evaluate event cohorts or matched events; differentiate from existing contracted demand. Design low-lift landing-page and high-lift integrated block options, with dependencies, security, consent and transaction acceptance cases.
```

## File: references/guest-decision-intelligence.md
```markdown
 1: # Guest Decision Intelligence & Segmentation
 2: 
 3: Move beyond binary "Luxury vs. Mass-Market" assumptions. A luxury corporate traveler may demand a 20-second express checkout, while a budget-conscious leisure traveler may spend 20 minutes exploring sensory storytelling.
 4: 
 5: ---
 6: 
 7: ## 1. Nine-Axis Guest Decision Segmentation
 8: 
 9: Design discovery, ranking, and checkout flows around **contextual guest state**:
10: 
11: | Dimension | Spectrum / Signals | UX & Merchandising Adaptation |
12: |---|---|---|
13: | **1. Trip Purpose** | Corporate, Romantic, Family, Wedding/Group, Wellness | Re-rank room benefits & headlines dynamically (see Intent Matrix below). |
14: | **2. Travel Party** | Solo, Couple, Family w/ kids, Multi-gen, Group | Enforce accurate adult/child occupancy rules early; highlight connecting/bunk/privacy features. |
15: | **3. Booking Urgency** | Same-day / <48h vs. 30–180 days out | High urgency → surface immediate availability, express wallets, and mobile speed. |
16: | **4. Destination Familiarity** | First-time visitor vs. Repeat area traveler | First-timer → neighborhood context, transit, and curated local guidance. |
17: | **5. Price Sensitivity** | Deal/flex-date hunter vs. Value/experience maximizer | Price-sensitive → Hot Dates calendar, best-value badges, transparent total-stay math. |
18: | **6. Accessibility Needs** | Mobility, sensory, cognitive requirements | Prominent accessible-feature filters, exact room specs, and parity guarantees (`EV-09`). |
19: | **7. Loyalty / History** | First-time guest vs. Returning / VIP | Returning → pre-filled preferences, one-tap rebooking, member-only value perks. |
20: | **8. Decision Style** | Experiential browser vs. Transactional executor | Browser → visual/editorial canvas; Executor → compact alignable comparison & fast checkout. |
21: | **9. Risk Tolerance** | High-certainty vs. Uncertain travel dates | Uncertain → highlight flexible cancellation timeline & refundable rate fences. |
22: 
23: ---
24: 
25: ## 2. Intent-Based Room Framing Matrix
26: 
27: The same physical room can be merchandised differently by prioritizing the attributes that match inferred or declared intent:
28: 
29: | Guest Intent | Prioritized Room Benefits & Copy Focus | Recommended Ancillary / Package |
30: |---|---|---|
31: | **Corporate** | Ergonomic workspace, verified Wi-Fi speed, early breakfast, fast express checkout, flexible change policy | Airport transfer, laundry/pressing, workspace pass |
32: | **Romantic** | Privacy, soaking tubs, fireplace/view, acoustic quiet, intimate dining ambiance | Champagne/floral arrival, couples spa, late check-out |
33: | **Long Stay (property-configured threshold)** | Living/storage space, kitchenette/fridge, housekeeping cadence, laundry access | Extended-stay tiered rate, grocery/pantry stocking |
34: | **Family** | Exact bedding configuration, adjoining/two-bedroom layouts, safety, kid-friendly activities | Rollaway/crib pre-confirmation, family activity bundle |
35: | **Wedding / Group** | Proximity to event venue, room-block rate parity, coordinated arrival/check-in | Group welcome amenity, shuttle schedule |
36: | **Wellness** | Quiet wing, natural light, circadian/sleep amenities, nature/trail access, spa proximity | Sound bath/spa credit, wellness minibar |
37: | **Last-Minute (<24h)** | Instant confirmation, mobile wallet checkout, clear check-in/parking instructions | Express digital key, immediate dining reservation |
38: 
39: ---
40: 
41: ## 3. Progressive Profiling & Zero-Party Data Capture
42: 
43: Borrowing from tech drop-campaign and enterprise lifecycle architectures (`EV-13`):
44: - **Never bloat checkout forms** to collect marketing preferences.
45: - **Capture zero-party data incrementally:**
46:   1. *Discovery:* Lightweight 1–2 tap intent or vibe selector ("What brings you here?") that immediately improves room matching.
47:   2. *Confirmation / Post-Booking:* High-delight pre-arrival micro-prompts ("Pillow preference?", "Celebrating anything?", "Arrival window?") when guest excitement is highest and purchase friction is zero.
48:   3. *Lifecycle:* Store structured preferences in the guest profile/CDP to power **one-tap rebooking** and personalized seasonal campaigns.
```

## File: references/innovation-opportunity-register.md
```markdown
 1: # Continuous Innovation & Opportunity Register
 2: 
 3: The feature catalog is a starting point, not a ceiling. Discover new mechanisms that make booking a competitive advantage, including unconventional price/benefit presentation, service models and distribution opportunities.
 4: 
 5: ## 1. Discover
 6: 
 7: Collect authorized funnel behavior, rejected searches, support themes, guest/organizer interviews, sales and revenue reports, market data and competitive journeys. Classify observed facts vs inferred root causes. Benchmark hospitality and non-hospitality adjacent domains for transferable mechanisms rather than visual replication. Maintain an evidence ledger: source, time, cohort, reliability, transferability and uncertainty.
 8: 
 9: ## 2. Invent and challenge
10: 
11: For each guest job or revenue opportunity, ask: what friction, anxious uncertainty or unmet demand exists; what legacy constraint causes it; what changes if we remove it; what would materially differentiate experience; what economic mechanism captures value? Generate several contrasting ideas across discovery, stay selection, pricing, service, ancillaries and lifecycle. Include one low-complexity alternative and status quo. Test availability rescue, date shifting, adaptive visuals, ABS, predictive pricing, long stay, wedding journeys, cart recovery, upgrade bid, loyalty and direct acquisition only where fit. Explore new categories rather than force these patterns.
12: 
13: ## 3. Opportunity record
14: 
15: Use [opportunity template](../assets/innovation-opportunity-template.md). Require problem, segment, evidence, existing alternatives, new idea, six outcome hypotheses, baseline and counterfactual, expected incremental realized contribution ranges, cost/effort, implementation dependencies, user control, operational/failure risks and success criteria. Quantify where data exist; mark unknown otherwise. Track status: discovered → researched → selected → specified → shadow/pilot → experiment → assessed → shipped/iterate/rejected. Assign accountable owner and next evidence action.
16: 
17: ## 4. Prioritize and iterate
18: 
19: Assess all six outcomes individually as positive/neutral/negative/unknown. No required number of positive outcomes; identify meaningful primary objective and explicitly manage tradeoffs. Never trade accessibility, deception, reservation integrity or privacy for growth. Weight expected contribution, guest benefit, strategic differentiation, evidence confidence and effort with property-specific rationale rather than fixed universal weights. Prioritize foundational defect correction ahead of optional innovation where it blocks guests. Use low/base/high scenarios, separate hypotheses from observed lift and include decision gates for unknowns. Reassess after experiment and seasonal demand shifts, retain learning including negative tests.
20: 
21: ## 5. Practical invention checklist
22: 
23: At least one clear intervention, a guest interaction or commercial mechanism, trigger/data and owner, actual sequence of states, fallback, permission and price/availability controls, implementation scope, differentiation rationale, measurable acceptance criteria and test design. For a market-share claim include a comp-set or addressable-market denominator; for profitability include net incremental contribution. Avoid decorative novelty and generic claims without a mechanism.
```

## File: references/innovation-patterns.md
```markdown
 1: # Innovation Methodology & Cross-Domain Patterns
 2: 
 3: Great hospitality innovation feels **inevitable once seen**: it removes latent guest anxiety while unlocking measurable commercial value.
 4: 
 5: ---
 6: 
 7: ## 1. The 5-Step "Inevitable Once Seen" Invention Heuristic
 8: 
 9: 1. **Pinpoint Latent Anxiety or Friction:** Where do guests hesitate, open a new tab to check Google Maps/OTAs, or abandon? (e.g., *"Will I actually get a quiet room?"*, *"What if my flight is delayed?"*, *"Is this resort worth it in November?"*).
10: 2. **Invert the Industry Assumption:** Challenge how legacy CRS/IBE templates handle it (e.g., instead of burying cancellation terms in a modal, turn the guest's exact dates into a visual milestone timeline).
11: 3. **Cross-Pollinate from Outside Hospitality:** Borrow proven mechanics from **e-commerce leaders (Amazon)**, **lifestyle retail (Aesop, Rimowa)**, and **tech drop campaigns**:
12:    - *Amazon:* Contextual payment-method ranking, one-tap repeat ordering, and pre-planned statistical A/B discipline (`EV-12`).
13:    - *Lifestyle Retail:* Editorial, sensory-first merchandising of the *anticipated lifestyle* rather than SKU specs (`EV-04`).
14:    - *Tech Drop Campaigns:* Zero-party progressive profiling (`EV-13`), waitlist/notify-me capture on sold-out dates, and post-purchase anticipation drops.
15: 4. **Anchor to Commercial Economics:** Verify actual marginal contribution, constraints and demand for any property archetype, including hybrid. Archetype is an initial hypothesis, not a pricing mandate (`EV-10`).
16: 5. **Score Against the 6 Innovation Outcomes:** Evaluate each outcome independently; require a meaningful primary objective, explain tradeoffs and unknowns, and never compromise critical integrity or compliance:
17:    1. **Market Share Capture**
18:    2. **Direct Booking Penetration**
19:    3. **Incremental Revenue (TRevPAR / ADR)**
20:    4. **Profitability (GOPPAR / NetRevPAR)**
21:    5. **Guest Experience & Delight**
22:    6. **Competitive Differentiation**
23: 
24: ---
25: 
26: ## 2. Ten Hospitality Innovation Categories
27: 
28: | Category | Example Concept | Primary Outcome |
29: |---|---|---|
30: | **1. Anticipatory UX** | Availability Rescue (auto-suggesting adjacent dates, split-stays, or sister properties on sold-out searches). | Direct penetration + Share capture |
31: | **2. Adaptive Visual Merchandising** | Date-matched seasonal imagery & copy (Winter fireside vs. Summer trails) representing the *anticipated stay*. | Emotional relevance + Conversion |
32: | **3. AI Concierge & Guided Discovery** | Natural-language or 3-tap "Help Me Choose" matcher translating guest vibe into a justified Top Match. | Choice-overload reduction (`EV-01`) |
33: | **4. Emotional & Transparent Pricing** | "Why This Rate" breakdown + Visual Cancellation Timeline + Upgrade Delta framing (`+$35/nt`). | Trust + ADR lift (`EV-05`, `EV-08`) |
34: | **5. Collaborative & Social Booking** | Shareable live room shortlist where travel companions or wedding guests vote and lock rooms together. | Group capture + Viral direct traffic |
35: | **6. Dynamic Packaging & ABS** | Modular attribute selection (view, tub, floor) + intent-matched stay bundles (spa, dining, gear). | TRevPAR + Margin (`EV-10`) |
36: | **7. Predictive & Intraday Revenue** | Expected-value same-day pricing and orphan-night gap-fill perks without blanket discounting. | GOPPAR + Occupancy (`EV-10`) |
37: | **8. Trust & Policy Architecture** | Interactive cancellation calculator and real-time CRS inventory honesty ("2 Canyon Suites left"). | Abandonment reduction (`EV-06`) |
38: | **9. Frictionless Identity & Wallets** | Contextual wallet ranking (Apple/Google Pay/Shop Pay) + passwordless OTP loyalty recognition (`EV-12`). | Mobile conversion |
39: | **10. Full-Lifecycle Drop & Pre-Arrival** | Post-confirmation progressive profiling (`EV-13`), upgrade bidding (`EV-11`), and digital key anticipation. | CLV + Repeat direct booking |
```

## File: references/market-share-intelligence.md
```markdown
 1: # Competitive Growth & Market Share Intelligence
 2: 
 3: Market-share growth is distinct from direct-channel growth. A booking engine can shift bookings from an OTA without capturing any additional destination demand; both may be valuable but measure separately.
 4: 
 5: ## 1. Baseline & metric definitions
 6: 
 7: Use matched stay dates, market/comp-set boundaries, room supply definition, currency and comparable segment; distinguish stays realized from gross bookings. Respect market data reporting licenses and data aggregation.
 8: 
 9: | Measure | Definition / denominator | Interpretation |
10: |---|---|---|
11: | Occupancy | Realized occupied room nights / available room nights | Demand utilization |
12: | ADR | Realized room revenue / sold room nights | Rate performance |
13: | RevPAR | Realized room revenue / available room nights | Combined rate/occupancy |
14: | MPI | Hotel occupancy / competitive-set occupancy × 100 | Relative occupancy |
15: | ARI | Hotel ADR / competitive-set ADR × 100 | Relative rate |
16: | RGI | Hotel RevPAR / competitive-set RevPAR × 100 | Relative rooms revenue yield |
17: | Room-night share | Hotel realized room nights / total defined market realized room nights | Actual demand share within comparable market |
18: | Room-revenue share | Hotel realized room revenue / defined market room revenue | Actual revenue share |
19: | Fair share | Hotel available room nights / market available room nights | Supply share; actual room-night share / fair share × 100 is equivalent to MPI on consistent definitions |
20: | Direct booking penetration | Realized direct room nights / total realized room nights | Channel mix (report revenue share separately) |
21: | Look-to-book | Qualified booking sessions / completed bookings (or explicitly report reciprocal conversion) | Denominator must remain consistent |
22: | CAC | Allocated eligible acquisition spend / acquired customers, by channel | Cost per acquired customer; separately report cost per realized booking |
23: | Net incremental contribution | Incremental realized revenue less incremental acquisition, distribution, payment, servicing and fulfillment costs | Commercial value versus counterfactual |
24: | Repeat direct rate / CLV | Repeat direct customers / eligible cohort; discounted expected future contribution | Lifecycle retention, not lifetime revenue alone |
25: 
26: When market supply or demand denominator is absent, state "market share not measured"; report proxies with limitations. Do not claim uplift from changes in comp-set membership, seasonality, closures or differential supply. RGI = MPI × ARI / 100 under matched definitions.
27: 
28: ## 2. Competitive opportunity discovery
29: 
30: - Select relevant competitors by location, experience, segment, room inventory, season and price tier. Include channel intermediaries and aspirational analogues without copying their designs.
31: - Review accessible public offerings and authorized benchmarks using matched dates, occupancy, currency, room attributes, taxes, mandatory fees, eligibility, refundability and inclusions. Record observation timestamp and source; no protected or competitor-confidential feeds.
32: - Map gaps: underserved intent, flexible dates, unavailable search, poor policy comprehension, underserved accessible-room guests, extended-stay value, premium upgrade rationale, event blocks, direct-only experiences and post-booking services.
33: - Estimate addressable audience from owned search/CRM, channel reports, anonymized market research and conversion diagnostics. Classify as **new demand**, **competitor capture**, **channel migration**, **date shift**, **retention**, **basket expansion** or mixed; do not double count.
34: 
35: ## 3. Commercial opportunity evaluation
36: 
37: For each idea, define target segment and stay dates, unmet job, competing alternative, product intervention, eligible traffic, expected incremental bookings and realized room nights, total contribution, resource/capacity cost and confidence. Estimate low/base/high cases. Example (synthetic): 25 incremental direct bookings + 15 OTA-to-direct switches = 40 additional direct bookings but at most 25 new hotel bookings before cancellation and displacement. Compare margin savings on 15 switches with new-room contribution on 25, then measure actual realized stays.
38: 
39: Prioritize by expected incremental contribution, strategic differentiation, guest value, evidence, implementation effort and risk; market capture must be measured with the appropriate benchmark, not inferred from conversion. Use controlled holdouts or credible matched counterfactuals; make segment-level analyses exploratory unless powered.
40: 
41: ## 4. Roadmap & feedback loop
42: 
43: Create opportunity register (see [innovation opportunity register](innovation-opportunity-register.md)), select the next high-confidence test, instrument and monitor. Report market performance and channel economics on the same reporting calendar with clear comp-set scope. Reassess monthly/seasonally and when demand or competitive landscape changes. Stop or revise if contribution, availability accuracy, trust or guest experience suffers. Never guarantee market-share gains from a proposal.
```

## File: references/measurement-analytics.md
```markdown
 1: # Measurement, Analytics & Experimentation Discipline
 2: 
 3: Borrowing from systematic experimentation leaders like Amazon (`EV-12`), every booking-engine change must be instrumented, powered properly, and guarded against margin cannibalization.
 4: 
 5: ---
 6: 
 7: ## 1. Funnel & Micro-Conversion Telemetry
 8: 
 9: Track step-by-step drop-off and latency across the 7 lifecycle stages:
10: - **Search → Results:** Search-to-availability-render rate, zero-result ("sold-out") rate, Availability Rescue engagement.
11: - **Results → Room/Rate Selection:** Filter/matcher usage, room-detail expansion rate, upgrade-delta click-through.
12: - **Selection → Checkout Start:** Cart-initiation rate, promo-code abandonment spike, policy-timeline interaction.
13: - **Checkout → Confirmation:** Form-field error rate (by field), payment-method completion rate (wallet vs. card), payment-failure recovery rate.
14: - **Post-Booking:** Pre-arrival ancillary attach rate, upgrade-bid conversion (`EV-11`), progressive-profiling completion (`EV-13`), and **channel cancellation rate** (`EV-07`).
15: 
16: ---
17: 
18: ## 2. Amazon-Style Statistical & Experimental Rigor (`EV-12`)
19: 
20: - **Pre-Committed Sample Size & Duration:** Calculate Minimum Detectable Effect (MDE) before launch. Choose duration from baseline, MDE, power, assignment unit and target traffic; include representative weekday/weekend cycles and conversion/cancellation lag. Four to eight weeks is illustrative, not a minimum or guarantee.
21: - **Stopping:** Pre-specify fixed-horizon or statistically valid sequential monitoring; do not call winners on early p-value spikes. Stop immediately for defined safety/integrity failures.
22: - **Low-Traffic Property Strategy:** Independent boutique hotels with lower session volume should test **high-MDE structural changes** (e.g., upfront pricing, express wallet placement, guided room matcher) or pool experiments across a multi-property collection rather than micro-testing button colors.
23: 
24: ---
25: 
26: ## 3. Guardrail Metrics (Preventing False Wins)
27: 
28: Never ship an experiment solely on gross booking conversion rate. Every A/B test requires:
29: - **Primary KPI:** Realized bookings or contribution per eligible randomized session/guest; use NetRevPAR for appropriately assigned stay-date/market clusters (`EV-10`).
30: - **Commercial Guardrails:** **ADR**, **TRevPAR**, **Ancillary Attach Rate**, and **30-Day Cancellation Rate** (`EV-07`).
31: - **Technical Guardrails:** **P95 interactive/search response latency** (property-specific budget; <2s illustrative), **Payment Error Rate**, and **CRS/PMS Sync Failure Rate**.
32: 
33: ## 4. Measurement contract & inference
34: 
35: Define event topic, schema/version, UTC timestamp plus property stay dates/timezone, property/tenant, pseudonymous session, quote/cart/booking correlation, experiment assignment, eligible exposure, device/intent if permitted, currency, price components and outcome. Deduplicate events and server-confirm booking, cancellation and realized stay from authoritative source; no PAN/CVV or unnecessary PII. Build denominators and attribution windows before launch, reconcile missing/duplicate events, and separate observed bookings from realized bookings and contribution. Use treatment-control rates, confidence intervals, sample-ratio mismatch checks and baseline comparability; account for clustered assignment, shared inventory interference and multiple tests. Report missing data and seasonality, not unmeasured uplift.
36: 
37: A test on checkout copy can use session or stable guest assignment; a pricing/need-date intervention may require randomized date/property clusters or validated quasi-experimental design to avoid shared-inventory interference. Set accessible experience, price/booking integrity and consent as hard constraints; use appropriate compliance and refund/cancellation lags. See [market share intelligence](market-share-intelligence.md) for actual market metrics and [cart recovery](cart-recovery.md) for holdout attribution.
```

## File: references/predictive-pricing.md
```markdown
 1: # Predictive Pricing & Revenue Decision Intelligence
 2: 
 3: **Status:** Proposed decision framework, not a validated forecasting model. The objective is incremental realized contribution, not automatic markdowns. A room night is perishable; continued waiting has option value that decays differently by property, room type and arrival date.
 4: 
 5: ## 1. Establish the decision unit and data contract
 6: 
 7: Model by property, room category, stay night, local decision timestamp, segment/channel and rate eligibility. For multi-night bookings evaluate all constrained nights jointly. Collect:
 8: 
 9: - Historical inventory snapshots (sellable rooms, committed rooms, holds, out-of-order units and authorized oversell), reservations, cancellations/no-shows, rate and restriction changes, channel mix, and time-stamped searches/quotes. Use as-of snapshots, not end-of-day facts.
10: - Booking pace and pickup by arrival hour and lead time; day-of-week, events, holidays, weather where relevant, and actual time-of-day arrival restrictions. Track sold-out intervals; observed sales are censored demand, not zero demand.
11: - Offered rates and actual realized prices, competitive *public* equivalent offers, channel costs, acquisition costs, payment fees, incremental room-turn cost, ancillary contribution, refunds and taxes. Observe independently; do not coordinate competitor pricing.
12: - Data quality: time zones and DST, room mapping, duplicate bookings, cancelled/reinstated reservations, stale feeds, currency, missing cost estimates, and sample size by segment.
13: 
14: ## 2. Forecast the probability of selling out
15: 
16: At each decision time t, compute remaining usable capacity R from authoritative inventory and restrictions. Estimate the conditional distribution of remaining net unconstrained demand D for the stay night and price policy; forecast cancellations and hold expirations consistently (avoid double-counting released rooms).
17: 
18: - Start with historic comparable nights conditioned on pace and availability. Use empirical distributions, then calibrated count/quantile or survival models where data supports them. For sparse properties shrink toward pooled comparable segments; retain uncertainty.
19: - Sellout probability = P(D >= R) under the current policy; expected units sold = E[min(D,R)]. For multi-night stays estimate joint availability and opportunity cost of each night. Report confidence intervals and sample sizes; no invented probabilities.
20: - Use rolling-origin time splits and snapshots available at the original decision time. Evaluate calibration (Brier score, reliability by probability bin), demand forecast error, inventory-weighted contribution and regret versus current pricing. Correct for censored sellout observations and historically selected prices; do not treat observational price response as causal elasticity.
21: - Estimate elasticity with authorized controlled tests or credible quasi-experiments accounting for demand, season, channel and availability. Avoid extrapolation outside observed ranges.
22: 
23: ## 3. Compare policies, not only occupancy
24: 
25: For each permissible candidate price p, estimate scenario sale quantities at that price and future policy, distribution/payment cost, expected refunds, servicing costs, ancillary margin and displacement. Room contribution per realized sale = net room revenue (excluding taxes collected for authorities) − channel and payment costs − incremental servicing cost + expected incremental ancillary contribution. Model cancellations, resale and non-refundable amounts without double-counting. Optimize expected total contribution across remaining inventory and nights; fixed costs usually cancel in marginal comparisons, but longer-run GOP includes them.
26: 
27: For a **single remaining room** with mutually exclusive strategies, a simple diagnostic is P(realized sale | policy) × conditional net contribution + expected cancellation/no-show net contribution not already included. Example (synthetic): holding at $240 contributes $180 if sold, P=0.40 → $72 expected; a targeted $200 offer contributes $140 if sold, P=0.70 → $98 expected. The offer wins this simplified comparison by $26; a later forecast at P=0.85 for holding might reverse the decision. Do not compare these conditional probabilities unless they span the same remaining horizon and assumptions. Multiple rooms require a capacity-constrained scenario model, not this single-room shortcut.
28: 
29: Implement a decision cadence driven by inventory and changes in forecast plus configurable refresh intervals. Candidate actions: hold, raise, lower within approved fences, add value, restrict/unrestrict a rate (subject to contractual rules), or abstain. Select only if improvement clears a confidence and operational cost threshold; if stale or sparse, use approved fallback rate. A later hour alone is not a discount trigger.
30: 
31: ## 4. Operational controls
32: 
33: - Revenue manager sets minimum/maximum rates, contribution floor, step size, cooldown, max cumulative change, channel eligibility, authorized restrictions, blackout dates, and override/kill switch. Respect contracts, currency/rounding and legal pricing requirements; do not change a confirmed reservation or an active guaranteed quote.
34: - Never infer sensitive personal attributes or exploit emergency vulnerability. Apply commercial fences consistently. Record timestamp, feature snapshot, model version, candidate scores, selected action, reasons and override.
35: - Run read-only/shadow recommendations, review failed/stale inputs and compare against approved baseline; replay rolling historical dates with held-out demand, then authorized constrained pilots. Roll back if price errors, oversell, complaints, lost contribution or adverse channel impacts exceed pre-agreed thresholds.
36: - Distinguish P(sellout), expected rooms sold, conversion, marginal contribution, and net realized revenue. Compare randomized or matched stay-date/market clusters where pricing treatments interact via shared inventory; do not randomize contradictory prices on the same live inventory without a valid design.
37: 
38: ## 5. Deliverable
39: 
40: Provide data inventory, baseline curves, model specification, uncertainty, candidate policy comparison, economic sensitivity, approved rules and exception matrix, UI placement, data/API dependencies, test plan, success and stop criteria. If actual data are absent, provide illustrative numbers explicitly labeled synthetic and an acquisition plan, never a live price recommendation. See [demand stimulation](demand-stimulation.md), [commercial economics](commercial-intelligence.md) and [measurement](measurement-analytics.md).
```

## File: references/rate-merchandising.md
```markdown
 1: # Rate Merchandising, Attribute-Based Selling & Adaptive Visuals
 2: 
 3: Effective merchandising turns a commodity room grid into a clear value ladder that helps guests justify higher-margin choices (`EV-03`, `EV-05`).
 4: 
 5: ---
 6: 
 7: ## 1. Canonical Rate Merchandising Principles
 8: 
 9: - **Meaningful Rate Differentiation:** Determine the number of displayed rate plans by **clear, non-overlapping value differentiation** (e.g., flexibility, meal/experience inclusions, deposit terms) rather than an arbitrary numeric cap. If two rates have identical guest value except a $5 price gap, collapse or clarify them.
10: - **Rate Fence Clarity:** Make restrictions (cancellation deadline, deposit schedule, non-refundable terms, loyalty eligibility) scannable at a glance using **alignable comparison dimensions** (`EV-03`).
11: - **Upgrade Delta Pricing:** Frame higher room tiers and suites by their **incremental per-night delta** (`+$45/night for Private Soaking Tub & Canyon View`) rather than forcing mental math against full base totals (`EV-05`).
12: 
13: ---
14: 
15: ## 2. Attribute-Based Selling (ABS) & Upgrade Mechanics
16: 
17: - **Feature-Level Monetization:** Decouple physical room attributes (high floor, balcony, soaking tub, quiet wing, workspace, pet-friendly) where the inventory source supports a confirmed, deliverable attribute guarantee. Otherwise disclose requests as non-guaranteed and never charge for an unfulfillable feature.
18: - **Upgrade Timing & Bidding (`EV-11`):**
19:   - *In-Funnel:* Show 1–2 high-contrast upgrade deltas when preference uncertainty is low or intent is experiential.
20:   - *Post-Confirmation / Pre-Arrival:* Deploy **Upgrade Bid Programs** and **Instant Upgrade / StayExtend** offers at a property-configured lead time when forecast and fulfillment capacity support incremental contribution.
21: 
22: ---
23: 
24: ## 3. Adaptive Seasonal & Contextual Visual Merchandising
25: 
26: The booking engine must merchandise the **anticipated stay**, not the property's current weather on the day of booking:
27: - **Seasonal Alignment:** Use approved seasonal content and dynamically match hero photography, headlines, benefit order, and curated add-ons to the **selected check-in dates** (e.g., *Winter Escape:* fireside evenings, snow landscapes, outdoor winter soaking; *Summer Escape:* lush trails, outdoor dining, long evenings; *Autumn:* foliage, seasonal dining; *Spring:* waterfalls, restorative trails).
28: - **Authenticity Guardrail:** AI-assisted or curated seasonal imagery must accurately represent the property's real physical architecture and must never misrepresent actual amenities or guarantee weather conditions.
29: 
30: ---
31: 
32: ## 4. Dynamic Packaging & Ancillary Merchandising
33: 
34: - **When to Surface Inclusions Early:** If inclusions or experiences materially drive room choice (e.g., wellness retreat, ski-in/ski-out, culinary weekend), surface curated packages during discovery rather than hiding all add-ons until post-room selection.
35: - **Contextually Timed Add-Ons:** Recommend dining, spa, airport transfer, or late check-out based on **stay length, party composition, and arrival time**—never a 20-item generic checklist.
36: 
37: ---
38: 
39: ## 5. Policy Communication as a Conversion Component
40: 
41: Treat deposit and cancellation policies as high-trust visual components, not buried legal links:
42: - **Visual Reservation Timelines:** Display exact calendar dates derived from the guest's check-in date (e.g., *Today: 50% deposit, free changes → 14 days before: Deposit becomes non-refundable → 5 days before: Remaining balance due*).
43: - **Plain-Language Parity:** Pair visual timelines with side-by-side **Flexible vs. Prepaid** comparison matrices and interactive cancellation-deadline clarity.
44: 
45: ## 6. Length-of-stay offers and benefit economics
46: 
47: Evaluate the entire contiguous stay using live room inventory, min/max LOS, arrival/departure restrictions and room continuity. Compare eligible total-stay prices (including mandatory fees) over the same nights and show the nightly breakdown where rates vary. Estimate incremental contribution from longer stays after housekeeping schedules, servicing, channel costs, verified benefits and displacement on constrained nights; never assume a weekly discount is profitable. Test against the ordinary flexible offer with comparable eligible traffic. Highlight verifiable long-stay features and benefits rather than implying all rooms have them. See [predictive pricing](predictive-pricing.md) and [adaptive merchandising](adaptive-merchandising.md).
48: 
49: ## 7. Ancillary economics and operational fulfillment
50: 
51: For each item record inventory/capacity, availability by stay date, unit cost, fulfillment owner, guest eligibility, tax/mandatory-fee treatment, terms and refund policy. Estimate incremental attachment margin net of discount, displacement and fulfillment cost rather than gross basket size. Test discovery-stage experiential packages, post-room targeted extras and post-booking/pre-arrival alternatives independently where feasible. A declined or ineligible offer must not obstruct checkout. Revalidate capacity before confirmation, reconcile ancillary reservations and refunds on modifications/cancellations, and track realized contribution, fulfillment failures and guest satisfaction.
```

## File: references/reservation-lifecycle.md
```markdown
 1: # Reservation Lifecycle, Integrations & Failure Handling
 2: 
 3: A high-design booking experience fails instantly if the underlying reservation state machine leaks inventory, quotes stale prices, or drops payments.
 4: 
 5: ---
 6: 
 7: ## 1. Core Hospitality Stack Integration
 8: 
 9: | System | Role in Booking Flow | Critical Integration Requirement |
10: |---|---|---|
11: | **CRS (Central Reservation System)** | Master availability, rate plans, restrictions, and reservation record | Measured latency budget for cached search + real-time live verification before checkout (`ARI` sync). |
12: | **PMS (Property Management System)** | Room-level inventory, housekeeping status, folio, and `28 CFR § 36.302(e)` room blocking | Provider-supported room-type/accessible-room blocking and reconciliation across channels (`EV-09`). |
13: | **RMS (Revenue Management System)** | Dynamic rates, intraday pickup curves, LOS/hurdle pricing | Streaming or rapid-interval rate updates without breaking mid-checkout quotes. |
14: | **Channel Manager** | Parity & inventory distribution across OTAs and direct engine | Use provider-supported inventory control and revalidation; treat cross-system propagation as potentially delayed. |
15: | **Payment Orchestrator** | Tokenization, 3DS2/SCA, Apple/Google Pay, scheduled deposits | Idempotent charge/auth-capture separation and automated void on CRS failure. |
16: | **CDP / Loyalty / CRM** | Guest identity, zero-party preferences, tier perks, lifecycle triggers | Real-time profile lookup via OTP + post-confirmation event webhooks (`EV-13`). |
17: 
18: ---
19: 
20: ## 2. Transaction Integrity & Failure-Mode Playbook
21: 
22: Every booking engine specification must explicitly handle these 9 real-world edge and failure conditions:
23: 
24: 1. **Availability Freshness & Cache Invalidation:** Use fast cached ARI for calendar/browsing, but execute a **live CRS availability & price check** on room selection and before payment submission.
25: 2. **Occupancy, Age & Restriction Enforcement:** Validate adult/child counts, child age brackets, minimum/maximum LOS, Closed-to-Arrival (CTA), and Closed-to-Departure (CTD) **before** rendering unavailable rates.
26: 3. **Reservation Holds & Quote Expiration:** If supported, establish a provider-backed configurable soft inventory hold (10–15 minutes illustrative) with a `quote_id` and `expires_at` timestamp; distinguish non-guaranteed quotes from real holds; if expired, gracefully re-validate and refresh rather than throwing a dead-end 500 error.
27: 4. **Mid-Checkout Price Changes:** If live re-validation detects a rate increase or sellout before payment, pause submission and present an explicit, transparent delta prompt (*"Rate updated by +$12/nt"* or *"Room just sold out—here are 2 similar options"*).
28: 5. **Idempotent Reservation Creation:** Use a stable transaction ID and server-enforced, persisted idempotency key per operation; fingerprint request, reject conflicting reuse, serialize retries, and pass provider-supported keys. Reconcile unknown outcomes before retrying.
29: 6. **Payment Failure & Recovery:** Distinguish soft declines (insufficient funds, 3DS timeout) from hard declines; preserve authorized non-sensitive guest form inputs (never raw card data) and allow instant method switching (e.g., Apple Pay → card) without restarting the funnel.
30: 7. **Partial Booking Failures (Multi-Room / Package):** Wrap multi-room or room+ancillary transactions in compensating sagas: if payment succeeds and CRS failure is confirmed terminal with no reservation, void an authorization or refund a captured payment idempotently and alert ops; if outcome is unknown, reconcile provider records and suppress retries/refunds until resolved—never leave a guest charged without a confirmation number.
31: 8. **Deposits & Scheduled Payments:** Automate split-payment schedules (e.g., 50% at booking, 50% at T-5 days) via vaulted payment tokens with clear pre-charge email reminders.
32: 9. **Modification, Cancellation & Refunds:** Support self-service date/room modifications and transparent automated refund calculations directly from the confirmation link.
33: 
34: ## 3. Explicit state machine
35: 
36: Quote → hold (if supported) → guest confirmation → payment pending/authorization → reservation pending → confirmed (capture when agreement requires) or confirmed terminal failure → compensation. Pending/unknown remains a separate state: query provider by transaction ID, reconcile webhooks (signed, deduplicated and replay-safe), retry only proven safe operations, route unresolved states to operations, and show honest guest status. Support partial success per room/extra, cancellation and remediation without double compensation. Enforce tenant/property scoping and authorizations; expire quotes/holds using authoritative property time. Maintain immutable quote versions, payment amounts, currency, confirmation and audit trail. Confirm changes/refunds explicitly; never store PAN/CVV in app logs.
37: 
38: For provider-specific behavior, consult actual API documentation and sandbox evidence rather than assuming the roles in the table apply to every vendor. Keep a capability matrix (holds, quote validity, idempotency, webhooks, partial success, refund, group blocks, accessibility, settlement). Protect secrets and PII, use timeouts/circuit breakers, measure P95 and error budgets, and test unknown outcomes, concurrency/last room, duplicate webhooks, stale rate, failed ancillaries and scheduled payments.
```

## File: references/workflow-templates.md
```markdown
 1: # Workflow Design System & Funnel Blueprints
 2: 
 3: Select interaction architectures based on **booking complexity and guest intent**—never force every property into a rigid template.
 4: 
 5: ---
 6: 
 7: ## 1. Seven-Stage Hospitality Booking Lifecycle
 8: 
 9: 1. **Discovery:** Date/party intent, destination/property vibe, and flexible-date ("Hot Dates") exploration.
10: 2. **Consideration:** Room & experience matching—curated visual storytelling, attribute filtering, or guided matching (`EV-01`, `EV-04`).
11: 3. **Selection:** Alignable room + rate comparison with transparent total-stay pricing and clear rate fences (`EV-03`, `EV-08`).
12: 4. **Configuration:** Contextually timed add-ons, room-attribute requests, and accessibility verification (`EV-09`).
13: 5. **Payment:** Streamlined checkout (drawer, inline canvas, or focused step flow proportional to complexity) with express wallets and contextual payment ranking (`EV-06`, `EV-12`).
14: 6. **Confirmation:** Anxiety-eliminating summary, instant calendar/wallet pass, and zero-party progressive profiling (`EV-13`).
15: 7. **Pre-Arrival:** Adaptive itinerary building, upgrade bidding (`EV-11`), digital check-in, and stay anticipation.
16: 
17: ---
18: 
19: ## 2. Principle-Led Architecture Decisions (Not Rigid Prescriptions)
20: 
21: | Decision Area | Enforced Principle | Adaptive Implementation Options |
22: |---|---|---|
23: | **Checkout Architecture** | Minimize context switches and preserve price/policy visibility. | *Simple 1-room transient:* Slide-over drawer or single-page canvas. *Multi-room / complex group / bespoke package:* Focused multi-step flow with persistent summary. |
24: | **Room + Rate Coupling** | Maintain alignable comparison without burying rate fences (`EV-03`). | *Low rate complexity:* Combined room + rate cards. *High rate complexity:* Room selection first, then clean rate-plan drawer/matrix. |
25: | **Guided Discovery** | Reduce observed preference uncertainty or comparison complexity (`EV-01`, `EV-02`). | "Help Me Choose" 3-question matcher, intent tabs, or Top Match + alternatives—skip when guest choice is already clear. |
26: | **Add-On Timing** | Surface inclusions when they drive room choice; defer secondary upsells to post-room or pre-arrival. | *Experiential/Resort:* Package inclusions upfront. *Urban Transient:* Post-room or pre-arrival (`EV-11`). |
27: 
28: ---
29: 
30: ## 3. Omnichannel Continuity Patterns
31: 
32: - **Web ↔ Mobile Handoff:** Magic-link "Save & Continue on Phone" or QR-to-Apple/Google Pay handoff preserving cart, quote ID, and hold timer.
33: - **Voice / AI Concierge → Visual Checkout:** Conversational agents gather dates, party, and vibe, then emit a deep-linked, pre-populated visual summary card for secure payment; require explicit confirmation before commitment or payment.
34: - **Kiosk / Front Desk:** Instant reservation lookup, ID scan, and upsell parity with digital pre-arrival offers.
35: 
36: ---
37: 
38: ## 4. Seven Edge-Case Playbooks
39: 
40: 1. **Multi-Room Bookings:** Allow independent guest-name assignment and different rate plans per room inside a single cart/checkout transaction.
41: 2. **Groups & Weddings:** Dedicated branded microsites with contracted room-block parity, event itinerary integration, and coordinated arrival times.
42: 3. **Long-Stay (property-configured threshold):** Offer verified eligible tiered extended-stay rates, highlight workspace/kitchen/laundry attributes, and clarify housekeeping cadence.
43: 4. **Last-Minute (<24h / Same-Day):** Prioritize immediate availability, mobile wallet checkout, parking/after-hours check-in clarity, and dynamic intraday pricing.
44: 5. **Loyalty & Returning Guests:** Passwordless OTP/magic-link recognition, pre-filled preferences, and one-tap rebooking of past favorite rooms.
45: 6. **Accessible Reservations:** Dedicated filter + `28 CFR § 36.302(e)` detailed feature specs, last-sold holding, and cross-system room blocking (`EV-09`).
46: 7. **International Guests:** Localized currency display (clearly noting settlement currency), multi-format phone/postal validation, and passport/arrival-time capture post-booking.
```

## File: scripts/score_booking_audit.py
```python
  1: import argparse
  2: import json
  3: import math
  4: import sys
  5: from typing import Any, Dict, List, Optional, Tuple
  6: 
  7: DIMENSIONS: List[Tuple[str, str, str]] = [
  8:     ("decision_architecture", "Guest Decision Architecture", "experience"),
  9:     ("booking_friction", "Booking Friction", "conversion"),
 10:     ("commercial_effectiveness", "Commercial Effectiveness", "commercial"),
 11:     ("rate_merchandising", "Rate Merchandising", "commercial"),
 12:     ("pricing_transparency", "Pricing Transparency & Trust", "conversion"),
 13:     ("visual_experiential", "Visual & Experiential Quality", "experience"),
 14:     ("personalization", "Personalization", "experience"),
 15:     ("accessibility_inclusivity", "Accessibility & Inclusivity", "experience"),
 16:     ("technical_reliability", "Technical Reliability & Performance", "technical"),
 17:     ("experimentation_lifecycle", "Experimentation & Lifecycle Continuity", "commercial"),
 18: ]
 19: 
 20: VALID_KEYS = {k for k, _, _ in DIMENSIONS}
 21: CRITICAL_GATES = ("pricing_transparency", "accessibility_inclusivity", "technical_reliability")
 22: GATE_STATES = {"pass", "fail", "not_assessed"}
 23: 
 24: 
 25: def get_maturity_tier(score: Optional[float]) -> Tuple[str, str]:
 26:     if score is None:
 27:         return (
 28:             "Insufficient Evidence",
 29:             "No dimensions were assessed. Gather observable evidence before scoring.",
 30:         )
 31:     if score >= 90:
 32:         return (
 33:             "Category-Defining / Benchmark",
 34:             "Focus on anticipatory AI concierge, adaptive merchandising, and CLV expansion.",
 35:         )
 36:     if score >= 75:
 37:         return (
 38:             "Strong / Commercially Optimized",
 39:             "Target marginal GOPPAR/NetRevPAR gains, wallet speed, and post-booking continuity.",
 40:         )
 41:     if score >= 55:
 42:         return (
 43:             "Competitive Baseline",
 44:             "Eliminate hidden checkout friction, clarify rate fences, and align visual storytelling.",
 45:         )
 46:     if score >= 35:
 47:         return (
 48:             "High-Friction / Margin-Leaking",
 49:             "Prioritize pricing transparency, mobile ergonomics, and choice-overload reduction.",
 50:         )
 51:     return (
 52:         "Legacy / Conversion-Broken",
 53:         "Re-architect core funnel, fix reservation reliability, and remove dark patterns immediately.",
 54:     )
 55: 
 56: 
 57: def validate_and_normalize_score(
 58:     key: str, raw_value: Any, scale_max: float
 59: ) -> Optional[float]:
 60:     if raw_value is None:
 61:         return None
 62:     if isinstance(raw_value, bool):
 63:         raise ValueError(
 64:             f"Invalid boolean value for dimension '{key}': booleans are not valid numeric scores."
 65:         )
 66:     if not isinstance(raw_value, (int, float)):
 67:         raise ValueError(
 68:             f"Invalid type for dimension '{key}': expected number or null, got {type(raw_value).__name__}."
 69:         )
 70:     val = float(raw_value)
 71:     if math.isnan(val) or math.isinf(val):
 72:         raise ValueError(f"Invalid non-finite value for dimension '{key}': {raw_value}.")
 73:     if val < 0.0 or val > scale_max:
 74:         raise ValueError(
 75:             f"Score for '{key}' ({val}) out of range [0, {scale_max}] for scale 0-{int(scale_max)}."
 76:         )
 77:     return (val / scale_max) * 10.0
 78: 
 79: 
 80: def compute_audit_score(
 81:     payload: Dict[str, Any], scale: str = "0-10"
 82: ) -> Dict[str, Any]:
 83:     if not isinstance(payload, dict):
 84:         raise ValueError("Input JSON must be an object mapping dimension keys to scores or null.")
 85: 
 86:     if scale not in ("0-10", "0-5"):
 87:         raise ValueError(f"Unsupported scale '{scale}'. Must be '0-10' or '0-5'.")
 88:     scale_max = 10.0 if scale == "0-10" else 5.0
 89: 
 90:     gates = {}
 91:     if "scores" in payload:
 92:         extra = set(payload) - {"scores", "critical_gates"}
 93:         if extra:
 94:             raise ValueError(f"Unknown audit envelope keys: {', '.join(sorted(extra))}")
 95:         gates = payload.get("critical_gates", {})
 96:         payload = payload["scores"]
 97:         if not isinstance(payload, dict) or not isinstance(gates, dict):
 98:             raise ValueError("scores and critical_gates must be JSON objects.")
 99:         if set(gates) - set(CRITICAL_GATES):
100:             raise ValueError("Unknown critical gate key.")
101:         for key, value in gates.items():
102:             if not isinstance(value, str) or value not in GATE_STATES:
103:                 raise ValueError(f"Invalid gate state for {key}: use pass, fail, or not_assessed.")
104:     unknown_keys = sorted(set(payload.keys()) - VALID_KEYS)
105:     if unknown_keys:
106:         raise ValueError(
107:             f"Unknown dimension key(s): {', '.join(unknown_keys)}. "
108:             f"Valid keys: {', '.join(k for k, _, _ in DIMENSIONS)}"
109:         )
110: 
111:     assessed_results: List[Dict[str, Any]] = []
112:     not_assessed_keys: List[str] = []
113: 
114:     for key, label, pillar in DIMENSIONS:
115:         if key not in payload or payload[key] is None:
116:             not_assessed_keys.append(key)
117:             assessed_results.append(
118:                 {
119:                     "key": key,
120:                     "label": label,
121:                     "pillar": pillar,
122:                     "status": "not_assessed",
123:                     "raw_score": None,
124:                     "normalized_score_10": None,
125:                 }
126:             )
127:         else:
128:             norm = validate_and_normalize_score(key, payload[key], scale_max)
129:             assessed_results.append(
130:                 {
131:                     "key": key,
132:                     "label": label,
133:                     "pillar": pillar,
134:                     "status": "assessed",
135:                     "raw_score": float(payload[key]),
136:                     "normalized_score_10": norm,
137:                 }
138:             )
139: 
140:     assessed_items = [r for r in assessed_results if r["status"] == "assessed"]
141:     assessed_count = len(assessed_items)
142:     total_dims = len(DIMENSIONS)
143:     coverage_pct = round((assessed_count / total_dims) * 100.0, 1)
144: 
145:     if assessed_count == 0:
146:         scaled_total_100: Optional[float] = None
147:         raw_assessed_sum = 0.0
148:     else:
149:         raw_assessed_sum = sum(r["normalized_score_10"] for r in assessed_items)
150:         max_possible_assessed = assessed_count * 10.0
151:         scaled_total_100 = (raw_assessed_sum / max_possible_assessed) * 100.0
152: 
153:     pillar_scores: Dict[str, Optional[float]] = {}
154:     for pillar_name in ("experience", "conversion", "commercial", "technical"):
155:         p_items = [r for r in assessed_items if r["pillar"] == pillar_name]
156:         if not p_items:
157:             pillar_scores[pillar_name] = None
158:         else:
159:             p_avg = sum(r["normalized_score_10"] for r in p_items) / len(p_items)
160:             pillar_scores[pillar_name] = round(p_avg * 10.0, 1)
161: 
162: 
163: 
164:     gate_results = {k: gates.get(k, "not_assessed") for k in CRITICAL_GATES}
165:     for r in assessed_items:
166:         if r["key"] in CRITICAL_GATES and r["normalized_score_10"] == 0:
167:             gate_results[r["key"]] = "fail"
168:     failed_gates = [k for k, value in gate_results.items() if value == "fail"]
169:     unresolved_gates = [k for k, value in gate_results.items() if value == "not_assessed"]
170:     numeric_tier, guidance = get_maturity_tier(scaled_total_100)
171:     if failed_gates:
172:         tier = "Critical Deficiency"
173:         guidance = "Resolve failed critical gates before claiming maturity; document severity and evidence."
174:         classification_status = "blocked"
175:     elif assessed_count == 0:
176:         tier = "Insufficient Evidence"
177:         classification_status = "not_assessed"
178:     elif assessed_count < total_dims or unresolved_gates:
179:         tier = "Provisional / Insufficient Evidence"
180:         guidance = "Collect all dimension evidence and verify all critical gates before assigning a final maturity tier."
181:         classification_status = "provisional"
182:     else:
183:         tier = numeric_tier
184:         classification_status = "final"
185:     priorities = sorted(
186:         assessed_items,
187:         key=lambda x: (x["key"] not in failed_gates, x["normalized_score_10"], x["key"])
188:     )[:3]
189: 
190:     return {
191:         "scale_used": scale,
192:         "total_score_100": round(scaled_total_100, 1) if scaled_total_100 is not None else None,
193:         "raw_assessed_points": round(raw_assessed_sum, 2),
194:         "max_assessed_points": assessed_count * 10.0,
195:         "assessed_dimensions": assessed_count,
196:         "total_dimensions": total_dims,
197:         "coverage_pct": coverage_pct,
198:         "maturity_tier": tier,
199:         "numeric_tier_indication": numeric_tier,
200:         "classification_status": classification_status,
201:         "critical_gates": gate_results,
202:         "failed_critical_gates": failed_gates,
203:         "unresolved_critical_gates": unresolved_gates,
204:         "guidance": guidance,
205:         "pillar_scores_100": pillar_scores,
206:         "not_assessed": not_assessed_keys,
207:         "top_improvement_priorities": [
208:             {
209:                 "key": p["key"],
210:                 "label": p["label"],
211:                 "pillar": p["pillar"],
212:                 "score_10": round(p["normalized_score_10"], 2),
213:             }
214:             for p in priorities
215:         ],
216:         "dimensions": [
217:             {**r, "normalized_score_10": round(r["normalized_score_10"], 2)
218:              if r["normalized_score_10"] is not None else None}
219:             for r in assessed_results
220:         ],
221:     }
222: 
223: 
224: def reject_duplicate_keys(pairs):
225:     result = {}
226:     for key, value in pairs:
227:         if key in result:
228:             raise ValueError(f"Duplicate JSON key: {key}")
229:         result[key] = value
230:     return result
231: 
232: 
233: def main() -> int:
234:     parser = argparse.ArgumentParser(
235:         description="Compute 10-dimension hotel booking audit scores."
236:     )
237:     parser.add_argument(
238:         "--input", "-i", help="Path to JSON scores or {scores, critical_gates} envelope (default: stdin)"
239:     )
240:     parser.add_argument(
241:         "--scale",
242:         choices=["0-10", "0-5"],
243:         default="0-10",
244:         help="Input score scale (default: 0-10). 0-5 inputs are normalized to 10 pts/dimension.",
245:     )
246:     args = parser.parse_args()
247: 
248:     try:
249:         if args.input:
250:             with open(args.input, "r", encoding="utf-8") as f:
251:                 data = json.load(f, object_pairs_hook=reject_duplicate_keys)
252:         else:
253:             data = json.load(sys.stdin, object_pairs_hook=reject_duplicate_keys)
254:         result = compute_audit_score(data, scale=args.scale)
255:         print(json.dumps(result, indent=2))
256:         return 0
257:     except Exception as exc:
258:         print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
259:         return 1
260: 
261: 
262: if __name__ == "__main__":
263:     sys.exit(main())
```

## File: tests/test_score_booking_audit.py
```python
  1: import importlib.util
  2: import json
  3: from pathlib import Path
  4: import subprocess
  5: import sys
  6: import unittest
  7: 
  8: SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "score_booking_audit.py"
  9: spec = importlib.util.spec_from_file_location("scoring", SCRIPT)
 10: mod = importlib.util.module_from_spec(spec)
 11: spec.loader.exec_module(mod)
 12: scores = mod.compute_audit_score
 13: 
 14: def full(value=10):
 15:     return {
 16:         "scores": {key: value for key in mod.VALID_KEYS},
 17:         "critical_gates": {key: "pass" for key in mod.CRITICAL_GATES},
 18:     }
 19: 
 20: class AuditScoring(unittest.TestCase):
 21:     def test_max(self):
 22:         r = scores(full())
 23:         self.assertEqual(r["total_score_100"], 100)
 24:         self.assertEqual(r["classification_status"], "final")
 25: 
 26:     def test_normalized_max(self):
 27:         self.assertEqual(scores(full(5), "0-5")["total_score_100"], 100)
 28: 
 29:     def test_min(self):
 30:         r = scores(full(0))
 31:         self.assertEqual(r["total_score_100"], 0)
 32:         self.assertEqual(r["classification_status"], "blocked")
 33: 
 34:     def test_empty(self):
 35:         r = scores({})
 36:         self.assertIsNone(r["total_score_100"])
 37:         self.assertEqual(r["classification_status"], "not_assessed")
 38: 
 39:     def test_null(self):
 40:         self.assertEqual(scores(dict.fromkeys(mod.VALID_KEYS, None))["coverage_pct"], 0)
 41: 
 42:     def test_single_dimension(self):
 43:         r = scores({"visual_experiential": 10})
 44:         self.assertEqual(r["total_score_100"], 100)
 45:         self.assertEqual(r["coverage_pct"], 10)
 46:         self.assertEqual(r["classification_status"], "provisional")
 47: 
 48:     def test_partial_coverage_even_with_passes(self):
 49:         data = full()
 50:         del data["scores"]["visual_experiential"]
 51:         self.assertEqual(scores(data)["classification_status"], "provisional")
 52: 
 53:     def test_legacy_full_no_gates(self):
 54:         self.assertEqual(scores(full()["scores"])["classification_status"], "provisional")
 55: 
 56:     def test_gate_zero_overrides_pass(self):
 57:         data = full()
 58:         data["scores"]["accessibility_inclusivity"] = 0
 59:         r = scores(data)
 60:         self.assertEqual(r["total_score_100"], 90)
 61:         self.assertEqual(r["maturity_tier"], "Critical Deficiency")
 62:         self.assertIn("accessibility_inclusivity", r["failed_critical_gates"])
 63: 
 64:     def test_failed_gate_even_high_score(self):
 65:         data = full()
 66:         data["critical_gates"]["technical_reliability"] = "fail"
 67:         r = scores(data)
 68:         self.assertEqual(r["classification_status"], "blocked")
 69:         self.assertEqual(r["top_improvement_priorities"][0]["key"], "technical_reliability")
 70: 
 71:     def test_failed_gate_with_unknown_scores(self):
 72:         r = scores({"scores": {}, "critical_gates": {"pricing_transparency": "fail"}})
 73:         self.assertEqual(r["classification_status"], "blocked")
 74:         self.assertIsNone(r["total_score_100"])
 75: 
 76:     def test_unknown_gate(self):
 77:         data = full()
 78:         data["critical_gates"]["accessibility_inclusivity"] = "not_assessed"
 79:         self.assertEqual(scores(data)["classification_status"], "provisional")
 80: 
 81:     def test_boundaries(self):
 82:         for v, tier in [(9, "Category-Defining / Benchmark"), (7.5, "Strong / Commercially Optimized"),
 83:                         (5.5, "Competitive Baseline"), (3.5, "High-Friction / Margin-Leaking")]:
 84:             with self.subTest(v=v):
 85:                 self.assertEqual(scores(full(v))["maturity_tier"], tier)
 86: 
 87:     def test_rounding_does_not_promote(self):
 88:         r = scores(full(8.999))
 89:         self.assertEqual(r["total_score_100"], 90)
 90:         self.assertEqual(r["maturity_tier"], "Strong / Commercially Optimized")
 91: 
 92:     def test_invalid_values(self):
 93:         for v in (True, False, "5", [], {}, -1, 11, float("nan"), float("inf")):
 94:             with self.subTest(v=v), self.assertRaises(ValueError):
 95:                 scores({"visual_experiential": v})
 96: 
 97:     def test_bad_normalized(self):
 98:         with self.assertRaises(ValueError):
 99:             scores({"booking_friction": 6}, "0-5")
100: 
101:     def test_unknown_key(self):
102:         with self.assertRaises(ValueError):
103:             scores({"typo": 5})
104: 
105:     def test_bad_envelope(self):
106:         for d in ({"scores": [], "critical_gates": {}}, {"scores": {}, "critical_gates": []},
107:                   {"scores": {}, "critical_gates": {"typo": "pass"}}, {"scores": {}, "extra": 1},
108:                   {"scores": {}, "critical_gates": {"technical_reliability": ["pass"]}}):
109:             with self.subTest(d=d), self.assertRaises(ValueError):
110:                 scores(d)
111: 
112:     def test_cli_duplicate_json(self):
113:         r = subprocess.run([sys.executable, str(SCRIPT)], input='{"booking_friction": 1, "booking_friction": 8}',
114:                            text=True, capture_output=True)
115:         self.assertNotEqual(r.returncode, 0)
116:         self.assertIn("Duplicate JSON key", r.stderr)
117: 
118:     def test_cli_example(self):
119:         example = SCRIPT.parents[1] / "examples" / "booking-audit-example.json"
120:         r = subprocess.run([sys.executable, str(SCRIPT), "--input", str(example)], text=True, capture_output=True)
121:         self.assertEqual(r.returncode, 0, r.stderr)
122:         self.assertEqual(json.loads(r.stdout)["classification_status"], "provisional")
123: 
124: if __name__ == "__main__":
125:     unittest.main()
```

## File: README.md
```markdown
 1: # Hotel Booking Innovation — V3
 2: 
 3: A standalone, progressively disclosed master skill for hotel booking conversion, commercial differentiation, revenue decision support and evidence-grounded innovation.
 4: 
 5: Install the `hotel-booking-innovation/` directory as a single skill. The root contains `SKILL.md`, `agents/openai.yaml`, and `assets/icon.svg`; reference links are local. No runtime dependencies are required for the standard-library audit scoring utility.
 6: 
 7: ## V3 changes
 8: 
 9: - Seven operational playbooks: predictive pricing, demand stimulation, market share, cart recovery, adaptive merchandising, group/wedding booking and innovation discovery.
10: - Strengthened long-stay, rate and ancillary economics, policy layouts, accessibility, reservation architecture, experiment design and evidence traceability.
11: - Scoring distinguishes numeric indication from proven maturity. Unknown evidence remains unassessed; critical gate failures block maturity; full coverage and verified gates are required for a final classification.
12: - Twenty behavioral acceptance scenarios and twenty executable unit tests for the scoring utility.
13: 
14: ## Validation
15: 
16: From the skill directory run `python -m unittest discover -s tests -v`. Run `python scripts/score_booking_audit.py --input examples/booking-audit-example.json` for a synthetic demonstration. See [scoring instructions](references/evaluation-rubric.md) for input and output contracts and [validation](VALIDATION.md) for release checks.
17: 
18: The mathematical examples and pricing decision logic are proposals, not a trained model, actual hotel forecasts or established causal performance guarantees. Behavioral scenarios require separate execution against a target agent.
```

## File: SKILL.md
```markdown
 1: ---
 2: name: hotel-booking-innovation
 3: description: Evaluate, design, build, and innovate hotel reservation booking processes and experiences. Use when redesigning booking flows, inventing new booking features or components, optimizing conversion in hotel reservations, creating high-design booking interfaces, integrating cutting-edge booking technology, or driving competitive market share, predictive pricing, direct growth, lifecycle revenue, and adaptive merchandising for hotels, resorts, or hospitality platforms.
 4: ---
 5: 
 6: # Hotel Booking Innovation
 7: 
 8: Design, audit, and invent hotel reservation experiences that function as a **competitive commercial advantage**—uniting conversion science, property profit economics, sensory hospitality craft, and resilient reservation engineering.
 9: 
10: ---
11: 
12: ## How to Use This Skill
13: 
14: 1. **Triage the Request & Property Archetype:** Classify the task (`Audit`, `Flow Redesign`, `Feature Invention`, `Technical/Lifecycle Architecture`, or `Experimentation`) and identify the property's measured **Profit Archetype** (*Rooms-Dominant Urban*, *Ancillary-Capture Resort*, or *Hybrid/Lifestyle*).
15: 2. **Load References Selectively:** Read only the reference files needed for the active task (follow task-relevant links; never load all files by default).
16: 3. **Verify Claims Against Evidence:** Ground every quantitative or regulatory claim in `references/evidence-register.md`. Mark unverified ideas as `Informed Hypothesis` or `Design Preference`.
17: 4. **Deliver Structured Artifacts:** Use the templates in `assets/` and compute audit scores deterministically via `scripts/score_booking_audit.py`.
18: 
19: ---
20: 
21: ## Five Core Intelligence Disciplines
22: 
23: | Discipline | Core Mandate | Primary References |
24: |---|---|---|
25: | **1. Guest Experience Intelligence** | Reduce choice overload, match guest intent, craft sensory & inclusive journeys. | [conversion-psychology.md](references/conversion-psychology.md), [guest-decision-intelligence.md](references/guest-decision-intelligence.md) |
26: | **2. Commercial & Revenue Intelligence** | Optimize GOPPAR, TRevPAR, and NetRevPAR by property archetype without cannibalization. | [commercial-intelligence.md](references/commercial-intelligence.md), [rate-merchandising.md](references/rate-merchandising.md) |
27: | **3. Product & Innovation Intelligence** | Invent "inevitable once seen" features using cross-domain retail, e-commerce, and tech playbooks. | [innovation-patterns.md](references/innovation-patterns.md), [component-catalog.md](references/component-catalog.md), [workflow-templates.md](references/workflow-templates.md) |
28: | **4. Reservation & Technical Intelligence** | Specify and verify context-appropriate latency targets, CRS/PMS/RMS sync, idempotency, failure recovery, and legal compliance. | [reservation-lifecycle.md](references/reservation-lifecycle.md), [compliance-accessibility.md](references/compliance-accessibility.md) |
29: | **5. Competitive Growth & Market Share** | Capture market demand, improve direct economics, run valid tests, and build lifecycle CLV. | [measurement-analytics.md](references/measurement-analytics.md), [evaluation-rubric.md](references/evaluation-rubric.md), [evidence-register.md](references/evidence-register.md) |
30: 
31: ---
32: 
33: ## Route commercial opportunities
34: 
35: | Intent | Reference |
36: |---|---|
37: | Intraday rates, sellout probability, LOS/displacement | [Predictive pricing](references/predictive-pricing.md) |
38: | Hot Dates, Great Rates; flexible search and distressed inventory | [Demand stimulation](references/demand-stimulation.md) |
39: | Competitive positioning, market penetration and direct share | [Market share intelligence](references/market-share-intelligence.md) |
40: | Cart abandonment, save/resume, consented recovery | [Cart recovery](references/cart-recovery.md) |
41: | Seasonal imagery, adaptive copy, business/leisure tests, long-stay benefits | [Adaptive merchandising](references/adaptive-merchandising.md) |
42: | Wedding and event group booking, block operations | [Group and wedding experiences](references/group-wedding-experiences.md) |
43: | Novel feature discovery and prioritization | [Innovation opportunity register](references/innovation-opportunity-register.md) |
44: 
45: Use the [opportunity template](assets/innovation-opportunity-template.md) for innovation roadmaps. These playbooks are hypotheses and methods; use live project data only when authorized. Require a baseline and measurable counterfactual before asserting uplift or market-share gain.
46: 
47: ## Core Execution Workflow
48: 
49: ### Phase 1: Diagnose & Benchmark
50: - Audit the flow across the **10 weighted dimensions (100 points)** in `references/evaluation-rubric.md`.
51: - Mark any unobservable dimension as `null` (`not assessed`)—never fabricate scores. Run `scripts/score_booking_audit.py` (`0-10` or `--scale 0-5`) to calculate the rescaled score, coverage %, critical gate status and top 3 assessed priorities. Supply explicit critical gate results; full maturity requires complete evidence and all gates passed. See [scoring instructions](references/evaluation-rubric.md).
52: - Benchmark against four cohorts: Direct OTAs, Lifestyle Hospitality, E-Commerce Experimentation Leaders (Amazon), and Lifestyle Retail / Tech Drop Campaigns.
53: 
54: ### Phase 2: Re-Architect Around Principles (Not Rigid Templates)
55: - Enforce **principles** (pricing transparency, alignable comparison, accessibility parity, minimal friction, operational accuracy) while selecting the interaction model (drawer, single-page canvas, or multi-step flow) proportional to booking complexity (`references/workflow-templates.md`).
56: - Adapt room framing, seasonal visuals, and add-on timing to the guest's **9-axis decision state** (`references/guest-decision-intelligence.md`).
57: 
58: ### Phase 3: Innovate & Evaluate Against Six Outcomes
59: - Apply the 5-step *"Inevitable Once Seen"* heuristic (`references/innovation-patterns.md`).
60: - Evaluate every proposed feature against all **six outcomes** (positive/neutral/negative/unknown; explicitly explain tradeoffs and define the primary objective):
61:   1. **Market Share Capture**
62:   2. **Direct Booking Penetration**
63:   3. **Incremental Revenue (realized incremental total revenue; TRevPAR / ADR as diagnostics)**
64:   4. **Profitability (GOPPAR / NetRevPAR)**
65:   5. **Guest Experience & Delight**
66:   6. **Competitive Differentiation**
67: 
68: ### Phase 4: Design for Reliability & Verify Statutory Compliance
69: - For covered US lodging enforce **FTC 16 CFR Part 464** (mandatory fees in upfront Total Price; clear tax/add-on disclosure) and **ADA 28 CFR § 36.302(e)** (all five applicable reservation obligations and exceptions) per `references/compliance-accessibility.md`.
70: - Specify server-enforced idempotency, provider-supported holds, mid-checkout price-delta recovery, unknown-outcome reconciliation and payment compensation per `references/reservation-lifecycle.md`.
71: 
72: ### Phase 5: Deliver & Instrument
73: - Format deliverables using `assets/friction-audit-template.md`, `assets/feature-spec-template.md`, and `assets/ab-test-hypothesis-template.md` (with `assets/icon.svg` for UI/package branding).
74: - Use the acceptance scenarios in `evals/evals.json` to evaluate behavioral quality; report execution status separately and define powered A/B tests with pre-planned duration, holdouts and NetRevPAR/GOPPAR guardrails (`references/measurement-analytics.md`).
75: 
76: ---
77: 
78: ## Non-Negotiable Anti-Patterns
79: - **Unconfirmed Commitments:** Never submit a reservation, charge or modification from an AI/voice assistant without explicit guest confirmation of verified dates, occupancy, complete price, terms and payment amount. Never invent inventory or quote guarantees.
80: - **False Competitive Wins:** Do not conflate gross conversion, direct-channel migration and true incremental market demand. Never claim uplift without evidence.
81: - **Misleading Personalization:** No invented property features, undisclosed paid ranking, fake savings, hidden sensitive-attribute pricing or unauthorized marketing.
82: - **Deceptive Pricing & Dark Patterns:** Never hide mandatory resort/amenity fees until checkout, fake countdown timers, or use confirmshaming.
83: - **Rooms-Only Dogma:** Never apply a blanket "never discount" rule to an ancillary-rich resort where occupancy multiplies F&B/resort TRevPAR (`EV-10`).
84: - **Accessibility by Phone:** Never force disabled guests to "call to confirm accessible availability" (`28 CFR § 36.302(e)`).
85: - **Ungrounded Claims:** Never cite non-hospitality stats as hotel proof or invent scores for uninspected flows.
86: 
87: ---
88: 
89: ## Completion Checks
90: - [ ] Property Profit Archetype and guest decision context explicitly identified.
91: - [ ] Every sourced quantitative/regulatory claim traced to the evidence register or current authoritative source; illustrative numbers and operational targets explicitly labeled.
92: - [ ] Audits scored via `scripts/score_booking_audit.py` with `not assessed` dimensions preserved as `null`.
93: - [ ] Innovations scored against all 6 outcomes with failure modes, compliance, and A/B guardrails defined.
```

## File: VALIDATION.md
```markdown
 1: # V3 validation record
 2: 
 3: ## Release checks
 4: 
 5: - Single skill root; valid YAML frontmatter and agent metadata; exact relative icon resolution and parseable SVG.
 6: - All original V2 files retained, with targeted corrections and additional playbooks; no shared references moved outside the skill.
 7: - All local Markdown reference links resolve; JSON parses; no duplicate file-content hashes; no Markdown whole-file near-duplicate at a 65% line-similarity threshold. This is an automated screening supplemented by review of related commercial references; deliberate overlapping core instructions remain.
 8: - 20 executable standard-library Python scoring tests pass, including invalid and incomplete input, critical failures, coverage and maturity boundaries.
 9: - 20 behavioral acceptance scenarios specified; not executed against a target agent.
10: - Synthetic scoring example exercises incomplete evidence and provisional status.
11: - ZIP integrity and manifest checked before delivery.
12: 
13: ## Known boundaries
14: 
15: Scoring weights and critical-gate classification are this skill's proposed governance rubric, not industry certification. Actual hotel forecasts, elasticities, conversion effects and market-share impacts require property data and validation. Evidence entries distinguish primary rules/standards, observational evidence, cross-domain hypotheses and provisional vendor leads. Agent behavior, live provider integration and importer compatibility require testing in the target environment.
```
