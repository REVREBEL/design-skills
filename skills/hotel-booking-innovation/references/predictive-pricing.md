# Predictive Pricing & Revenue Decision Intelligence

**Status:** Proposed decision framework, not a validated forecasting model. The objective is incremental realized contribution, not automatic markdowns. A room night is perishable; continued waiting has option value that decays differently by property, room type and arrival date.

## 1. Establish the decision unit and data contract

Model by property, room category, stay night, local decision timestamp, segment/channel and rate eligibility. For multi-night bookings evaluate all constrained nights jointly. Collect:

- Historical inventory snapshots (sellable rooms, committed rooms, holds, out-of-order units and authorized oversell), reservations, cancellations/no-shows, rate and restriction changes, channel mix, and time-stamped searches/quotes. Use as-of snapshots, not end-of-day facts.
- Booking pace and pickup by arrival hour and lead time; day-of-week, events, holidays, weather where relevant, and actual time-of-day arrival restrictions. Track sold-out intervals; observed sales are censored demand, not zero demand.
- Offered rates and actual realized prices, competitive *public* equivalent offers, channel costs, acquisition costs, payment fees, incremental room-turn cost, ancillary contribution, refunds and taxes. Observe independently; do not coordinate competitor pricing.
- Data quality: time zones and DST, room mapping, duplicate bookings, cancelled/reinstated reservations, stale feeds, currency, missing cost estimates, and sample size by segment.

## 2. Forecast the probability of selling out

At each decision time t, compute remaining usable capacity R from authoritative inventory and restrictions. Estimate the conditional distribution of remaining net unconstrained demand D for the stay night and price policy; forecast cancellations and hold expirations consistently (avoid double-counting released rooms).

- Start with historic comparable nights conditioned on pace and availability. Use empirical distributions, then calibrated count/quantile or survival models where data supports them. For sparse properties shrink toward pooled comparable segments; retain uncertainty.
- Sellout probability = P(D >= R) under the current policy; expected units sold = E[min(D,R)]. For multi-night stays estimate joint availability and opportunity cost of each night. Report confidence intervals and sample sizes; no invented probabilities.
- Use rolling-origin time splits and snapshots available at the original decision time. Evaluate calibration (Brier score, reliability by probability bin), demand forecast error, inventory-weighted contribution and regret versus current pricing. Correct for censored sellout observations and historically selected prices; do not treat observational price response as causal elasticity.
- Estimate elasticity with authorized controlled tests or credible quasi-experiments accounting for demand, season, channel and availability. Avoid extrapolation outside observed ranges.

## 3. Compare policies, not only occupancy

For each permissible candidate price p, estimate scenario sale quantities at that price and future policy, distribution/payment cost, expected refunds, servicing costs, ancillary margin and displacement. Room contribution per realized sale = net room revenue (excluding taxes collected for authorities) − channel and payment costs − incremental servicing cost + expected incremental ancillary contribution. Model cancellations, resale and non-refundable amounts without double-counting. Optimize expected total contribution across remaining inventory and nights; fixed costs usually cancel in marginal comparisons, but longer-run GOP includes them.

For a **single remaining room** with mutually exclusive strategies, a simple diagnostic is P(realized sale | policy) × conditional net contribution + expected cancellation/no-show net contribution not already included. Example (synthetic): holding at $240 contributes $180 if sold, P=0.40 → $72 expected; a targeted $200 offer contributes $140 if sold, P=0.70 → $98 expected. The offer wins this simplified comparison by $26; a later forecast at P=0.85 for holding might reverse the decision. Do not compare these conditional probabilities unless they span the same remaining horizon and assumptions. Multiple rooms require a capacity-constrained scenario model, not this single-room shortcut.

Implement a decision cadence driven by inventory and changes in forecast plus configurable refresh intervals. Candidate actions: hold, raise, lower within approved fences, add value, restrict/unrestrict a rate (subject to contractual rules), or abstain. Select only if improvement clears a confidence and operational cost threshold; if stale or sparse, use approved fallback rate. A later hour alone is not a discount trigger.

## 4. Operational controls

- Revenue manager sets minimum/maximum rates, contribution floor, step size, cooldown, max cumulative change, channel eligibility, authorized restrictions, blackout dates, and override/kill switch. Respect contracts, currency/rounding and legal pricing requirements; do not change a confirmed reservation or an active guaranteed quote.
- Never infer sensitive personal attributes or exploit emergency vulnerability. Apply commercial fences consistently. Record timestamp, feature snapshot, model version, candidate scores, selected action, reasons and override.
- Run read-only/shadow recommendations, review failed/stale inputs and compare against approved baseline; replay rolling historical dates with held-out demand, then authorized constrained pilots. Roll back if price errors, oversell, complaints, lost contribution or adverse channel impacts exceed pre-agreed thresholds.
- Distinguish P(sellout), expected rooms sold, conversion, marginal contribution, and net realized revenue. Compare randomized or matched stay-date/market clusters where pricing treatments interact via shared inventory; do not randomize contradictory prices on the same live inventory without a valid design.

## 5. Deliverable

Provide data inventory, baseline curves, model specification, uncertainty, candidate policy comparison, economic sensitivity, approved rules and exception matrix, UI placement, data/API dependencies, test plan, success and stop criteria. If actual data are absent, provide illustrative numbers explicitly labeled synthetic and an acquisition plan, never a live price recommendation. See [demand stimulation](demand-stimulation.md), [commercial economics](commercial-intelligence.md) and [measurement](measurement-analytics.md).
