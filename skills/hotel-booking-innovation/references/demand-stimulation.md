# Demand Stimulation — Hot Dates, Great Rates

**Purpose:** Capture flexible demand for distressed nights without leaking discount to dates, guests or channels that would have booked anyway.

## 1. Detect a genuine need period

Use date-level forecast occupancy, unsold capacity at comparable lead time, segment pickup, cancellation-adjusted demand, rate hurdles and contribution. Flag nights where projected demand is below target and an incremental offer has positive expected contribution. Distinguish distressed nights from genuinely constrained nights (maintenance, shoulder restrictions, group blocks, accessible inventory, no arrivals). Calculate per-night demand and duration, then validate complete candidate stays against CRS restrictions and occupancy. Never invent a discounted price or expose inaccessible inventory.

Inputs: property, permitted stay window, target occupancy/contribution and forecast version, date/room availability, approved offers, party/eligibility, LOS rules, channel/source, offer expiry, lead time, capacity and exclusions. Use [predictive pricing](predictive-pricing.md) for forecast and economics.

## 2. Rank eligible stays

Generate feasible date windows from guest's flexible range, nearby weekends/midweeks and valid lengths of stay. For each, compute a need-period score from expected unsold capacity, forecast confidence, expected incremental contribution, guest-fit and savings versus a verified comparable eligible rate; penalize displacement of high-demand nights and excessive travel friction. Weights are property-configured, tested and explainable. Exclude ineligible, unavailable or stale quotes rather than hiding them lower in ranking. Keep a standard date search available.

Example (synthetic): Monday–Wednesday projected 45% occupancy, Friday–Saturday 92%; prioritize weekday stays or a Sunday shoulder extension if full-stay contribution and room continuity support it. A discounted weekend alone may cannibalize stronger demand. No blanket "lowest price" ranking.

## 3. Design the experience

- Dedicated **Hot Dates, Great Rates** entry from the homepage, date picker and zero-results recovery. Flexible ranges ("Any weekend in January", "2–3 nights next month"), party count, stay length, accessible-room requirements and property filters.
- Calendar with need-period highlights, clear currency/price basis, minimum stay and accessible labels. Compare complete stays, display total including mandatory fees and estimated taxes; verify comparison and savings basis before displaying any strike-through.
- Results card: exact available dates, room/occupancy, relevant seasonal benefit, total and price per night (if useful), cancellation terms and CTA. Guest chooses rather than being silently shifted to a different date.
- Rate/benefit alternatives: midweek dining credit, orphan-night incentives, longer-stay tier, shoulder-night extension, partner event dates subject to capacity. Pick lowest effective acquisition cost, not mechanically deepest discount.
- Fallback: date changed or offer sold out -> revalidate, explain, suggest eligible alternatives with fresh totals. No fake countdowns or scarcity.

## 4. Validate incrementality

Track qualified flex-searches, eligible offers, date selection, completed realized stays, forecast-vs-actual pickup, displaced base demand, rate dilution, room plus ancillary contribution and cancellations. Use stay-date clusters or matched periods with holdouts to avoid interference; compare against ordinary flexible search. Track new-market demand versus OTA/direct shifting. Exclude unavailable or sold-out exposures from misleading denominators. Retire offers when need resolves or contribution falls below floor.

## 5. Feature brief checklist

State target dates and reason, eligible stay rules, offer budget and economics, ranking factors, data freshness, complete price, CTA variants, empty/error state, room continuity, authorization, experiment unit and rollback. Include a calendar/list/pill or alternative layout only when it solves the guest's flexibility problem.
