# Measurement, Analytics & Experimentation Discipline

Borrowing from systematic experimentation leaders like Amazon (`EV-12`), every booking-engine change must be instrumented, powered properly, and guarded against margin cannibalization.

---

## 1. Funnel & Micro-Conversion Telemetry

Track step-by-step drop-off and latency across the 7 lifecycle stages:
- **Search → Results:** Search-to-availability-render rate, zero-result ("sold-out") rate, Availability Rescue engagement.
- **Results → Room/Rate Selection:** Filter/matcher usage, room-detail expansion rate, upgrade-delta click-through.
- **Selection → Checkout Start:** Cart-initiation rate, promo-code abandonment spike, policy-timeline interaction.
- **Checkout → Confirmation:** Form-field error rate (by field), payment-method completion rate (wallet vs. card), payment-failure recovery rate.
- **Post-Booking:** Pre-arrival ancillary attach rate, upgrade-bid conversion (`EV-11`), progressive-profiling completion (`EV-13`), and **channel cancellation rate** (`EV-07`).

---

## 2. Amazon-Style Statistical & Experimental Rigor (`EV-12`)

- **Pre-Committed Sample Size & Duration:** Calculate Minimum Detectable Effect (MDE) before launch. Choose duration from baseline, MDE, power, assignment unit and target traffic; include representative weekday/weekend cycles and conversion/cancellation lag. Four to eight weeks is illustrative, not a minimum or guarantee.
- **Stopping:** Pre-specify fixed-horizon or statistically valid sequential monitoring; do not call winners on early p-value spikes. Stop immediately for defined safety/integrity failures.
- **Low-Traffic Property Strategy:** Independent boutique hotels with lower session volume should test **high-MDE structural changes** (e.g., upfront pricing, express wallet placement, guided room matcher) or pool experiments across a multi-property collection rather than micro-testing button colors.

---

## 3. Guardrail Metrics (Preventing False Wins)

Never ship an experiment solely on gross booking conversion rate. Every A/B test requires:
- **Primary KPI:** Realized bookings or contribution per eligible randomized session/guest; use NetRevPAR for appropriately assigned stay-date/market clusters (`EV-10`).
- **Commercial Guardrails:** **ADR**, **TRevPAR**, **Ancillary Attach Rate**, and **30-Day Cancellation Rate** (`EV-07`).
- **Technical Guardrails:** **P95 interactive/search response latency** (property-specific budget; <2s illustrative), **Payment Error Rate**, and **CRS/PMS Sync Failure Rate**.

## 4. Measurement contract & inference

Define event topic, schema/version, UTC timestamp plus property stay dates/timezone, property/tenant, pseudonymous session, quote/cart/booking correlation, experiment assignment, eligible exposure, device/intent if permitted, currency, price components and outcome. Deduplicate events and server-confirm booking, cancellation and realized stay from authoritative source; no PAN/CVV or unnecessary PII. Build denominators and attribution windows before launch, reconcile missing/duplicate events, and separate observed bookings from realized bookings and contribution. Use treatment-control rates, confidence intervals, sample-ratio mismatch checks and baseline comparability; account for clustered assignment, shared inventory interference and multiple tests. Report missing data and seasonality, not unmeasured uplift.

A test on checkout copy can use session or stable guest assignment; a pricing/need-date intervention may require randomized date/property clusters or validated quasi-experimental design to avoid shared-inventory interference. Set accessible experience, price/booking integrity and consent as hard constraints; use appropriate compliance and refund/cancellation lags. See [market share intelligence](market-share-intelligence.md) for actual market metrics and [cart recovery](cart-recovery.md) for holdout attribution.
