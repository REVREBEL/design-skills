# Workflow Design System & Funnel Blueprints

Select interaction architectures based on **booking complexity and guest intent**—never force every property into a rigid template.

---

## 1. Seven-Stage Hospitality Booking Lifecycle

1. **Discovery:** Date/party intent, destination/property vibe, and flexible-date ("Hot Dates") exploration.
2. **Consideration:** Room & experience matching—curated visual storytelling, attribute filtering, or guided matching (`EV-01`, `EV-04`).
3. **Selection:** Alignable room + rate comparison with transparent total-stay pricing and clear rate fences (`EV-03`, `EV-08`).
4. **Configuration:** Contextually timed add-ons, room-attribute requests, and accessibility verification (`EV-09`).
5. **Payment:** Streamlined checkout (drawer, inline canvas, or focused step flow proportional to complexity) with express wallets and contextual payment ranking (`EV-06`, `EV-12`).
6. **Confirmation:** Anxiety-eliminating summary, instant calendar/wallet pass, and zero-party progressive profiling (`EV-13`).
7. **Pre-Arrival:** Adaptive itinerary building, upgrade bidding (`EV-11`), digital check-in, and stay anticipation.

---

## 2. Principle-Led Architecture Decisions (Not Rigid Prescriptions)

| Decision Area | Enforced Principle | Adaptive Implementation Options |
|---|---|---|
| **Checkout Architecture** | Minimize context switches and preserve price/policy visibility. | *Simple 1-room transient:* Slide-over drawer or single-page canvas. *Multi-room / complex group / bespoke package:* Focused multi-step flow with persistent summary. |
| **Room + Rate Coupling** | Maintain alignable comparison without burying rate fences (`EV-03`). | *Low rate complexity:* Combined room + rate cards. *High rate complexity:* Room selection first, then clean rate-plan drawer/matrix. |
| **Guided Discovery** | Reduce observed preference uncertainty or comparison complexity (`EV-01`, `EV-02`). | "Help Me Choose" 3-question matcher, intent tabs, or Top Match + alternatives—skip when guest choice is already clear. |
| **Add-On Timing** | Surface inclusions when they drive room choice; defer secondary upsells to post-room or pre-arrival. | *Experiential/Resort:* Package inclusions upfront. *Urban Transient:* Post-room or pre-arrival (`EV-11`). |

---

## 3. Omnichannel Continuity Patterns

- **Web ↔ Mobile Handoff:** Magic-link "Save & Continue on Phone" or QR-to-Apple/Google Pay handoff preserving cart, quote ID, and hold timer.
- **Voice / AI Concierge → Visual Checkout:** Conversational agents gather dates, party, and vibe, then emit a deep-linked, pre-populated visual summary card for secure payment; require explicit confirmation before commitment or payment.
- **Kiosk / Front Desk:** Instant reservation lookup, ID scan, and upsell parity with digital pre-arrival offers.

---

## 4. Seven Edge-Case Playbooks

1. **Multi-Room Bookings:** Allow independent guest-name assignment and different rate plans per room inside a single cart/checkout transaction.
2. **Groups & Weddings:** Dedicated branded microsites with contracted room-block parity, event itinerary integration, and coordinated arrival times.
3. **Long-Stay (property-configured threshold):** Offer verified eligible tiered extended-stay rates, highlight workspace/kitchen/laundry attributes, and clarify housekeeping cadence.
4. **Last-Minute (<24h / Same-Day):** Prioritize immediate availability, mobile wallet checkout, parking/after-hours check-in clarity, and dynamic intraday pricing.
5. **Loyalty & Returning Guests:** Passwordless OTP/magic-link recognition, pre-filled preferences, and one-tap rebooking of past favorite rooms.
6. **Accessible Reservations:** Dedicated filter + `28 CFR § 36.302(e)` detailed feature specs, last-sold holding, and cross-system room blocking (`EV-09`).
7. **International Guests:** Localized currency display (clearly noting settlement currency), multi-format phone/postal validation, and passport/arrival-time capture post-booking.
