# Compliance, Fee Transparency & Inclusive Reservations

Regulatory compliance is a non-negotiable baseline—not an afterthought. Every booking design must satisfy statutory fee rules, reservation-level accessibility mandates, and data-privacy consent.

---

## 1. Pricing & Fee Transparency (`EV-08`)

### US FTC Rule on Unfair or Deceptive Fees (16 CFR Part 464)
- **Mandatory Fees Upfront:** Any mandatory fee (resort fee, destination fee, amenity fee, mandatory cleaning/service fee) **must be included in the Total Price** whenever a price is quoted, and displayed **more prominently** than any itemized breakdown.
- **Government Taxes & Optional Add-Ons:** Federal law permits excluding government-imposed taxes/charges and genuinely optional add-ons (e.g., valet parking, spa package) from the initial quoted Total Price, **provided** their nature, purpose, and final total are clearly disclosed before the guest consents to pay.
- **Stronger UX Standard:** Even where taxes are legally deferrable until checkout, displaying **all-inclusive total-stay pricing** (room + mandatory fees + estimated taxes) early prevents late-stage sticker shock (`EV-06`).

### International Benchmarks (UK DMCC Act & EU Omnibus / Price Indication)
- Do not extrapolate the US rule globally. Identify property and target consumer jurisdictions, check current official local legal requirements for headline price, unavoidable taxes/fees, comparisons, scarcity, consent and cross-border terms; document source, effective date, applicability and unresolved questions before making compliance claims.

---

## 2. Reservation-Specific Accessibility — 28 CFR § 36.302(e) (`EV-09`)

Interface contrast (WCAG 2.2 AA) is necessary but **insufficient** for hospitality compliance. Under ADA Title III (**28 CFR § 36.302(e)**), covered US lodging reservation systems must enforce five applicable operational requirements:

1. **Detailed Feature Descriptions:** Identify and describe accessible features in rooms and common areas in enough detail for a guest with a disability to **independently assess** whether the room meets their needs (e.g., roll-in shower vs. transfer tub, doorway width, bed clearance, visual/hearing alarms).
2. **Booking & Channel Parity:** Make accessible rooms reservable through the **same channels, hours, and terms** as standard rooms (never force disabled guests to "call the front desk to inquire").
3. **Last-Sold Inventory Holding:** Hold accessible rooms until all other rooms of that type have been rented, preventing non-accessible bookings from exhausting accessible inventory prematurely.
4. **Cross-System Blocking:** Reserve requested accessible rooms or specific room types and remove requested rooms from all reservation systems, as required by § 36.302(e)(1)(iv).
5. **Specific Room Guarantee:** Hold the specific accessible guest room reserved for the reserving customer under § 36.302(e)(1)(v); DOJ explains the guarantee obligation in relation to existing guarantee policies. Document the limited exception in § 36.302(e)(2) for units not owned or substantially controlled by the facility operator, and verify coverage before declaring a violation.

---

## 3. WCAG 2.2 AA & Inclusive Luxury Craft

- **Target Size & Ergonomics:** Product target `44×44 CSS px` (enhanced accessibility; WCAG 2.2 AA SC 2.5.8 generally requires 24×24 CSS px with exceptions; EV-14); keyboard-navigable date pickers, room-tier selectors, and checkout drawers; `prefers-reduced-motion` support.
- **Error Recovery:** Clear inline `aria-live` error announcements with specific corrective guidance (never color-only error states).

---

## 4. Privacy, Consent & Payment Compliance

- **PCI-DSS Scope Reduction:** Tokenize cards via certified payment gateways (Stripe, Adyen, FreedomPay) and never store raw PAN/CVV data.
- **Explicit Consent:** Separate transactional booking confirmation from marketing opt-in checkboxes (where consent is the lawful basis, collect it affirmatively; distinguish jurisdiction-specific notice, opt-out and consent requirements).

## 5. Agentic booking and financial commitments

Before any booking, payment, change or cancellation, present the verified property, dates, party, room, all-in price, immediate/future payment amounts, currency and applicable terms; require explicit guest confirmation of that action. Reconfirm changed quotes. Preserve accessible alternatives and audit approval; never claim an unverified hold or charge.
