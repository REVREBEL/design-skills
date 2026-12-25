# A/B Test Hypothesis Card: [Test ID & Name]

**Property / Collection:** `[Name]`  
**Target Funnel Stage:** `[Discovery | Consideration | Selection | Configuration | Payment | Pre-Arrival]`  
**Evidence Anchor:** `[EV-XX or internal analytics insight]`

---

## 1. Hypothesis
- **If we** `[implement specific change]`,
- **For** `[target guest segment / device]`,
- **Then** `[primary KPI]` is hypothesized to improve by `[expected effect; distinct from MDE]`,
- **Because** `[behavioral or commercial mechanism]`.

## 2. Test Design & Statistical Discipline
- **Control (A):** `[Current experience]`
- **Variant (B):** `[Proposed experience]`
- **Assignment Unit & Allocation:** `[session/guest/stay-date/cluster; allocation, persistent assignment, interference controls]`
- **Minimum Sample Size & Runtime:** `[baseline, MDE, alpha, power, N/unit, planned duration and valid stopping rule; cancellation observation lag]`

## 3. Metrics & Anti-Cannibalization Guardrails
- **Primary KPI:** `[realized contribution or bookings per eligible randomized unit; market/date cluster metrics if appropriate]`
- **Secondary KPIs:** `[Upgrade attach rate, form completion time, matcher engagement]`
- **Commercial Guardrails:** `[ADR, TRevPAR, 30-day Cancellation Rate]`
- **Technical Guardrails:** `[P95 latency < 2s, Payment error rate, CRS sync failures]`

## 4. Decision and learning

- `[Eligibility, exclusions, attribution, control, missing-data rules, sample-ratio check, confidence interval, multiplicity, guardrail thresholds, rollback and decision owner]`
- Report actual effect versus control (and uncertainty), not simply gross recovered/converted bookings. Pre-specify duration and whether result is conclusive, inconclusive or harmful.
