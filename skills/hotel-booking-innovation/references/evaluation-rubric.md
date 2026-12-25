# Evaluation Rubric & Benchmarking Framework (100-Point Scale)

Use this rubric to audit any hotel reservation flow (web, mobile web, native app, voice, kiosk, or omnichannel) across **10 weighted dimensions (10 points each = 100 points total)**.

> **Scoring Integrity Rule:** Every score must be backed by observable evidence (screenshots, DOM/network traces, funnel analytics, or documented usability findings). If a dimension cannot be verified from available artifacts, record it as `null` (`not assessed`) rather than guessing. Use `scripts/score_booking_audit.py` to compute the rescaled total and coverage percentage. A final tier requires all 10 dimensions assessed and explicit passing critical gates. Any verified critical integrity failure blocks maturity classification regardless of numeric score. A zero on any of the three critical dimensions triggers a conservative block.

---

## 1. The 10 Audit Dimensions (10 Points Each)

| Key | Dimension | Pillar | What It Evaluates |
|---|---|---|---|
| `decision_architecture` | **Guest Decision Architecture** | Experience | Choice set curation, attribute alignability, preference-uncertainty scaffolding, and cognitive load control. |
| `booking_friction` | **Booking Friction** | Conversion | Search-to-confirm step count, form field minimization, inline validation, mobile ergonomics, and wallet speed. |
| `commercial_effectiveness` | **Commercial Effectiveness** | Commercial | Alignment with property profit archetype (GOPPAR/NetRevPAR), upgrade delta framing, and ancillary attachment without cannibalization. |
| `rate_merchandising` | **Rate Merchandising** | Commercial | Meaningful rate-fence differentiation, inclusion clarity, adaptive/seasonal storytelling, and package value framing. |
| `pricing_transparency` | **Pricing Transparency & Trust** | Conversion | Upfront mandatory-fee inclusion, clear tax/deposit separation, authentic scarcity, and policy comprehension. |
| `visual_experiential` | **Visual & Experiential Quality** | Experience | Sensory/narrative storytelling, anticipated-stay photography, micro-interaction craft, and anxiety-reducing feedback. |
| `personalization` | **Personalization** | Experience | Intent-based room framing, contextual guest-segment adaptation, and progressive profiling without form bloat. |
| `accessibility_inclusivity` | **Accessibility & Inclusivity** | Experience | WCAG 2.2 AA compliance **plus** reservation-specific accessibility (28 CFR § 36.302(e) room metadata, parity, and last-sold holding). |
| `technical_reliability` | **Technical Reliability & Performance** | Technical | Sub-2s interactive latency, availability freshness, quote/hold stability, idempotency, and graceful payment/inventory failure recovery. |
| `experimentation_lifecycle` | **Experimentation & Lifecycle Continuity** | Commercial | Funnel telemetry, A/B testing discipline, cart/availability rescue, and confirmation-to-pre-arrival continuity. |

---

## 2. Scoring Anchors (0–10 Native | 0–5 Normalized)

Use `--scale 0-5` in `score_booking_audit.py` when scoring on a 0–5 scale; the script normalizes every dimension to 10 points so a perfect 5/5 yields **100/100**.

| Native (0–10) | Normalized (0–5) | Anchor Definition & Observable Criteria |
|---|---|---|
| **0 – 2.0** | **0 – 1.0** | **Broken / Harmful:** Severe conversion leakage, deceptive drip pricing, off-domain broken iframes, missing accessibility parity, or unrecoverable checkout errors. |
| **>2 – <5** | **>1 – <2.5** | **High-Friction Legacy:** Uncurated 12+ room walls, non-alignable rate tables, 15+ form fields, opaque cancellation legalese, or slow full-page reloads. |
| **5 – <7** | **2.5 – <3.5** | **Competitive Baseline:** Functional mobile flow and basic rate clarity, but generic merchandising, weak upgrade framing, and zero post-booking continuity. |
| **7 – <9** | **3.5 – <4.5** | **Strong / Optimized:** Alignable room/rate hierarchy, upfront total-stay pricing, express wallets, clear policy timelines, and solid technical reliability. |
| **9.0 – 10.0** | **4.5 – 5.0** | **Category-Defining:** Adaptive/intent-led discovery, effortless checkout, profit-aware merchandising, full 28 CFR § 36.302(e) + WCAG craft, and seamless pre-arrival lifecycle. |

---

## 3. Dimension-specific scoring and critical gates

Score observed performance, not mere presence of a design pattern. Use the following observable anchors for each dimension; interpolate when evidence supports intermediate scores. Zero is a demonstrably broken condition, not missing data. For an incomplete dimension leave null and document missing evidence. Record scenario, device, source, date, and scope.

| Dimension | 0 (broken) | 5 (baseline) | 10 (exemplary) |
|---|---|---|---|
| Decision architecture | Mandatory choice cannot be resolved | Usable room/rate comparison | Verified efficient choice across clear and uncertain intent, with alternatives and accessible comparison |
| Booking friction | Cannot progress or recover | Tested ordinary successful checkout | Measured low friction across representative devices, multi-room, errors and resume |
| Commercial effectiveness | Documented harmful economics | Defined basic realized conversion/ADR metrics | Validated incremental contribution and channel/segment economics with guardrails |
| Rate merchandising | Misrepresented/ineligible offers | Accurate distinguishable rate terms | Verified differentiated value, eligible upgrades/LOS, tested merchandising |
| Pricing transparency | Misleading mandatory charges or unusable terms | Accurate full applicable price and clear policies | Validated comprehension, complete price and policy/date calculation across cases |
| Visual experience | Unusable content or material misrepresentation | Accurate legible imagery and hierarchy | Verified adaptive accurate content, efficient responsive craft and experience |
| Personalization | Discriminatory or misleading ranking | Optional explicit intent or useful defaults | Verified contextual relevance, transparent control, fallback, consent and incremental gain |
| Accessibility | Verified booking/accessibility blocker | Representative accessible interaction tests and accurate room data | Comprehensive accessible reservation and interface parity verified across required scenarios |
| Technical reliability | Duplicate charges, wrong inventory or failed booking | Core successful booking and normal recovery tested | Verified concurrency, idempotency, reconciliation, performance and edge cases |
| Experimentation and lifecycle | No usable confirmed lifecycle or measurement | Reliable funnel and confirmation data | Controlled incrementality tests, recovery/retention and realized outcome measurement |

### Critical gate policy

Explicit gate states: `pass`, `fail`, `not_assessed`. Gate status is based on evidence, not numeric averages.

- `pricing_transparency`: pass only when applicable mandatory-price, currency, policy and final-payment checks pass; fail for verified deceptive pricing or material charge mismatch.
- `accessibility_inclusivity`: pass only when applicable reservation obligations and representative accessibility requirements pass; fail for verified critical accessibility blockers.
- `technical_reliability`: pass only when confirmed reservation/payment integrity, duplicate/retry and unknown-outcome tests pass; fail for verified critical integrity issues.

For full classification, all 10 scores and all three gate passes must be present. Failed gates (including a zero in a critical dimension) override numeric maturity. Unknown gates or missing dimensions render a provisional rescaled observed score, not a certified total. No observations = insufficient evidence. Do not fabricate gate passes; report failed/unresolved gates, observed points/max and coverage. The strict full-evidence rule is a chosen audit policy, not industry research. Numeric tier indication uses unrounded score; display rounding can differ at a boundary.

Run from the skill directory: `python3 scripts/score_booking_audit.py --input examples/booking-audit-example.json`. Use `--scale 0-5` to convert that input score scale (not gate states). The JSON envelope has `scores` (all keys or null/missing) and `critical_gates` (explicit results). Legacy flat score objects remain supported but gates are unknown, so classification is provisional unless blocked. See [example](../examples/booking-audit-example.json).

## 4. Maturity Tiers (numeric indication, subject to gates)

| Score (0–100) | Tier | Strategic Mandate |
|---|---|---|
| **90 – 100** | Category-Defining / Benchmark | Focus on anticipatory AI concierge, adaptive merchandising, and CLV expansion. |
| **75 – <90** | Strong / Commercially Optimized | Target marginal GOPPAR/NetRevPAR gains, wallet speed, and post-booking continuity. |
| **55 – <75** | Competitive Baseline | Eliminate hidden checkout friction, clarify rate fences, and align visual storytelling. |
| **35 – <55** | High-Friction / Margin-Leaking | Prioritize pricing transparency, mobile ergonomics, and choice-overload reduction. |
| **0 – <35** | Legacy / Conversion-Broken | Re-architect core funnel, fix reservation reliability, and remove dark patterns immediately. |

---

## 5. Required Audit Finding Structure

Every critical or high-impact finding in a friction audit must document:
1. **Severity:** `Critical` (blocks booking/violates law) | `High` (major conversion/margin leak) | `Medium` | `Low`
2. **Supporting Evidence:** Exact screen, step, metric, or DOM/copy observation (plus Evidence Register ID if citing empirical benchmarks).
3. **Guest Impact:** Effect on cognitive load, trust, anxiety, or accessibility.
4. **Commercial Impact:** Effect on conversion, ADR, NetRevPAR, GOPPAR, or OTA displacement.
5. **Actionable Recommendation & Effort:** Concrete fix + `Low / Medium / High` engineering effort.
6. **Verification Criteria:** Observable test or metric confirming the fix works.

---

## 6. Competitive & Aspirational Benchmarking Matrix

Benchmark targets should span **four distinct cohorts** to avoid insular hospitality groupthink:
- **Direct OTAs (Booking.com, Expedia):** Benchmark conversion mechanics, availability rescue, and urgency—while rejecting manipulative dark patterns.
- **High-Design Lifestyle Hospitality (Aman, Edition, Urban Cowboy, Selfbook-powered independents):** Benchmark sensory storytelling, editorial warmth, and frictionless mobile wallets.
- **E-Commerce Experimentation Leaders (Amazon, Shopify Checkout):** Benchmark sub-second filtering, contextual payment ranking, and disciplined A/B testing.
- **Lifestyle Retail & Tech Drop Campaigns (Aesop, Rimowa, Nike/Apple drops):** Benchmark zero-party data capture, progressive profiling, and anticipation-building post-purchase journeys.

## 7. Required audit test checklist

Check applicable desktop/mobile and assistive technology, date/party/age/pet eligibility, stay restrictions, room/rate availability, quote/hold expiration, total fees/taxes/currency, deposit/refund/cancellation deadlines, accessible inventory parity, required fields, errors and no-results alternatives, payment retry and unknown outcomes, duplicate confirmation, ancillary capacity, group blocks, cart resume, consent, data freshness, actual quote/commit consistency, and observable funnel/realized contribution. Include environment, scenarios run, source evidence and unknowns. Prioritize critical failures ahead of raw dimension deficits; use the lowest-score list for investigation, not as a substitute for severity and impact.
