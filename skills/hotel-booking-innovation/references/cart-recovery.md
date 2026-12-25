# Cart Recovery, Abandonment & Direct Revenue

Recover guest intent, not just abandoned browsers. An abandoned session is not necessarily lost demand: guests compare, research, return later or book through another channel.

## 1. Detect and segment

Instrument search, qualified result, room/rate selection, cart created, checkout started, field/validation error, payment attempt, confirmed reservation, quote expired and recovery events. Use pseudonymous session/cart IDs and event deduplication; assign an abandonment window by stage and lead time, and exclude completed, duplicate, staff/test and unrecoverable sessions. Where authorized, reconcile booking outcomes across devices and channels without exposing unnecessary guest data.

| State | Likely barrier (hypothesis) | Recovery |
|---|---|---|
| Zero results | Date/occupancy/LOS restrictions or sellout | Explain verified reason; alternative dates/properties; permissioned waitlist |
| Room/rate comparison | Unclear room or value fit | Save shortlist, clear benefits/policies, guided matching |
| Cart created | Price, policy or interruption | Resume securely; preserve selections, revalidate current quote |
| Checkout form | Unnecessary fields / errors | Preserve non-sensitive fields, accessible error recovery, support |
| Payment pending or failed | Decline, SCA or unknown outcome | Resolve status first; safe method switch only after confirmation of terminal state |
| Quote expired | Availability or pricing changed | Fresh options and explicit price comparison; never claim old rate is held |

## 2. Recovery product and communication

Offer explicit save/resume while browsing. Generate opaque, expiring, scoped revocable recovery tokens; no PII or card data in URL; verify identity for sensitive or cross-device details. Server stores consent provenance, chosen items, quote ID/expiry, state version, suppression flags. Cart content is not inventory unless valid hold exists. Revalidate room, complete price, policies and ancillaries on resume; explain changes and require acceptance.

Use consented/otherwise lawfully authorized channels with region-specific rules for marketing vs requested transactional messages, opt-outs and suppression. Illustrative cadence, not universal: requested immediate save link, then a helpful reminder after an appropriate interval only if eligible; optional final message before offer validity ends. Same-day stay expires at check-in cutoff; no outreach after expiry, booking, opt-out, hard bounce, unresolved payment, or inventory loss. Use separate waitlist consent for alerts. No default recovery discount; offer value only if forecast and incrementality support it; avoid training guests to abandon for deals.

## 3. Experiment and measure

Randomize eligible carts/guests to recovery vs holdout (stable assignment, no duplicate sends); track incremental realized booking and contribution per eligible cart, recovery link usage, channel migration, discount cost, unsubscribe/complaint rates and payment integrity. Attribute on pre-specified windows, not open/click-only last touch. Reconcile cancellation and actual stay. Distinguish recovered gross bookings from incremental lift (treatment minus holdout). Roll back on trust, privacy or transactional failures.

## 4. Acceptance scenarios

Cross-device expired token; completed booking on different device; rate changed; sold out; optional extras changed; invalid or revoked consent; payment pending; same-day cutoff; accessibility filter preserved; guest removes cart item; malicious link reuse. Verify contact suppression, idempotency and server-side pricing. See [reservation lifecycle](reservation-lifecycle.md) and [measurement](measurement-analytics.md).
