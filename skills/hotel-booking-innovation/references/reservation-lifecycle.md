# Reservation Lifecycle, Integrations & Failure Handling

A high-design booking experience fails instantly if the underlying reservation state machine leaks inventory, quotes stale prices, or drops payments.

---

## 1. Core Hospitality Stack Integration

| System | Role in Booking Flow | Critical Integration Requirement |
|---|---|---|
| **CRS (Central Reservation System)** | Master availability, rate plans, restrictions, and reservation record | Measured latency budget for cached search + real-time live verification before checkout (`ARI` sync). |
| **PMS (Property Management System)** | Room-level inventory, housekeeping status, folio, and `28 CFR § 36.302(e)` room blocking | Provider-supported room-type/accessible-room blocking and reconciliation across channels (`EV-09`). |
| **RMS (Revenue Management System)** | Dynamic rates, intraday pickup curves, LOS/hurdle pricing | Streaming or rapid-interval rate updates without breaking mid-checkout quotes. |
| **Channel Manager** | Parity & inventory distribution across OTAs and direct engine | Use provider-supported inventory control and revalidation; treat cross-system propagation as potentially delayed. |
| **Payment Orchestrator** | Tokenization, 3DS2/SCA, Apple/Google Pay, scheduled deposits | Idempotent charge/auth-capture separation and automated void on CRS failure. |
| **CDP / Loyalty / CRM** | Guest identity, zero-party preferences, tier perks, lifecycle triggers | Real-time profile lookup via OTP + post-confirmation event webhooks (`EV-13`). |

---

## 2. Transaction Integrity & Failure-Mode Playbook

Every booking engine specification must explicitly handle these 9 real-world edge and failure conditions:

1. **Availability Freshness & Cache Invalidation:** Use fast cached ARI for calendar/browsing, but execute a **live CRS availability & price check** on room selection and before payment submission.
2. **Occupancy, Age & Restriction Enforcement:** Validate adult/child counts, child age brackets, minimum/maximum LOS, Closed-to-Arrival (CTA), and Closed-to-Departure (CTD) **before** rendering unavailable rates.
3. **Reservation Holds & Quote Expiration:** If supported, establish a provider-backed configurable soft inventory hold (10–15 minutes illustrative) with a `quote_id` and `expires_at` timestamp; distinguish non-guaranteed quotes from real holds; if expired, gracefully re-validate and refresh rather than throwing a dead-end 500 error.
4. **Mid-Checkout Price Changes:** If live re-validation detects a rate increase or sellout before payment, pause submission and present an explicit, transparent delta prompt (*"Rate updated by +$12/nt"* or *"Room just sold out—here are 2 similar options"*).
5. **Idempotent Reservation Creation:** Use a stable transaction ID and server-enforced, persisted idempotency key per operation; fingerprint request, reject conflicting reuse, serialize retries, and pass provider-supported keys. Reconcile unknown outcomes before retrying.
6. **Payment Failure & Recovery:** Distinguish soft declines (insufficient funds, 3DS timeout) from hard declines; preserve authorized non-sensitive guest form inputs (never raw card data) and allow instant method switching (e.g., Apple Pay → card) without restarting the funnel.
7. **Partial Booking Failures (Multi-Room / Package):** Wrap multi-room or room+ancillary transactions in compensating sagas: if payment succeeds and CRS failure is confirmed terminal with no reservation, void an authorization or refund a captured payment idempotently and alert ops; if outcome is unknown, reconcile provider records and suppress retries/refunds until resolved—never leave a guest charged without a confirmation number.
8. **Deposits & Scheduled Payments:** Automate split-payment schedules (e.g., 50% at booking, 50% at T-5 days) via vaulted payment tokens with clear pre-charge email reminders.
9. **Modification, Cancellation & Refunds:** Support self-service date/room modifications and transparent automated refund calculations directly from the confirmation link.

## 3. Explicit state machine

Quote → hold (if supported) → guest confirmation → payment pending/authorization → reservation pending → confirmed (capture when agreement requires) or confirmed terminal failure → compensation. Pending/unknown remains a separate state: query provider by transaction ID, reconcile webhooks (signed, deduplicated and replay-safe), retry only proven safe operations, route unresolved states to operations, and show honest guest status. Support partial success per room/extra, cancellation and remediation without double compensation. Enforce tenant/property scoping and authorizations; expire quotes/holds using authoritative property time. Maintain immutable quote versions, payment amounts, currency, confirmation and audit trail. Confirm changes/refunds explicitly; never store PAN/CVV in app logs.

For provider-specific behavior, consult actual API documentation and sandbox evidence rather than assuming the roles in the table apply to every vendor. Keep a capability matrix (holds, quote validity, idempotency, webhooks, partial success, refund, group blocks, accessibility, settlement). Protect secrets and PII, use timeouts/circuit breakers, measure P95 and error budgets, and test unknown outcomes, concurrency/last room, duplicate webhooks, stale rate, failed ancillaries and scheduled payments.
