# Group, Wedding & Event Booking Experiences

Treat a group as a distinct booking context, not an unrestricted promotional code.

## 1. Group contract and source of truth

Require authorized group ID, property and event dates, contracted room categories/nights, nightly block allocation and pickup, rates/taxes/mandatory fees, booking window and cutoff in property timezone, rate fences, guarantee/attrition/cancellation terms, deposit/scheduled payment, organizer vs individual payment responsibility, guest eligibility and accessible room commitments. Record contract version, allowed extensions, public inventory use, oversell/rollover rules and approval owner. CRS/PMS is authoritative for block and reservation; use a secure BFF when API permits.

## 2. Guest-facing experience

- Branded microsite/title, approved imagery and event-specific welcome copy, itinerary/venue, transport and check-in guidance. Use event link or code with server-side validation; unlisted is not authentication. Restrict private event details and contracted rates as required.
- Show group-eligible availability and rate conditions, compare legitimate public alternatives only if permitted. Dates default to event but guest confirms. Offer shoulder nights with explicitly separate prices and terms, no automatic extension.
- Room selection with occupancy/accessibility filters; multi-room options and guest names per room. Clearly divide hosted vs guest charges; avoid displaying another attendee's data. Preserve group code and quote across secure resume.
- Tailor relevant extras: welcome amenities, breakfast, shuttles, dinner/event experiences, spa and checkout extension based on capacity and contract. Offer pre-arrival updates, not marketing without authorization/consent.
- Confirmation references group event, itinerary, cancellation, and self-service links. Guest sees only their booking; organizer sees authorized aggregate pickup or rooming list under least privilege.

## 3. Inventory lifecycle and exceptions

Maintain block remaining by room type/night (allocation minus committed and valid held units), pickup/cancel history, cutoff and release event idempotency. Handle early booking, sold-out block with house inventory if contract permits, waitlists, extensions, mixed rates, multi-room partial failures, duplicate booking, no-show, group date changes, released inventory, attrition thresholds, and organizer/guest payment mismatch. Revalidate eligible nights at commit, do not silently substitute category/terms, preserve accessibility requirements. Use confirmed event status or coordinated cancellation with proper refunds, notify affected guests and operations.

## 4. Planner and hotel operations

Provide authorized dashboard: block vs pickup by night and category, pace vs contract, release countdown, cancellation/attrition forecast, net revenue and contribution, shoulder extensions, ancillary commitments, rooming-list completeness, special requirements, exceptions and contact owner. Data minimization, retention, audit logs, export authorization and event separation. Use aggregate metrics for performance reporting.

## 5. Commercial evaluation

Compare realized group pickup, room-night contribution, ancillary contribution, shoulder-night capture, booking friction, contracted rate integrity, room-block attrition, planner satisfaction and incremental direct demand. Evaluate event cohorts or matched events; differentiate from existing contracted demand. Design low-lift landing-page and high-lift integrated block options, with dependencies, security, consent and transaction acceptance cases.
