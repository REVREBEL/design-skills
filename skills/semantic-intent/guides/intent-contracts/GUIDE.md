# Intent contracts

## Purpose
Make meaning explicit, versioned, validated and resistant to accidental mutation.

## Define the contract
- Identify owner, stable identifier, version, scope and lifecycle.
- Declare accepted inputs, domain types, invariants, defaults, prohibited values and permitted state transitions. Separate user-selected intent from derived execution parameters.
- Specify authoritative sources, normalization, error behavior, identity rules and allowed transformations. State which fields may change and which must remain equivalent.
- Define serialization and compatibility requirements across process, persistence and agent boundaries. Include provenance and contract version in envelopes where needed.

## Protect the contract
Use validated constructors or boundary parsers, discriminated unions, immutable value objects, controlled transitions and copy-on-write as appropriate. TypeScript `readonly` is compile-time only; `Object.freeze` is shallow and does not make nested arrays or mutable Date/Map/Set internals immutable. Prefer plain immutable data, defensive copies and tested deep protection for owned values. Proxies may detect selected writes but are not a universal security boundary. Validate runtime inputs rather than casting unknown values. On deserialization, revalidate.

## Evolve intentionally
Classify a proposed change as implementation-only, compatible contract extension or breaking semantic change. Check existing consumers and persisted data; define migration, version negotiation, defaults, rollback and acceptance criteria. Obtain authorization for changes to established behavior. Avoid dual meanings under one identifier. Keep old and new versions explicit until migration is complete.

## Example invariants
Environment cannot change through a cache lookup; a report type cannot be rewritten by a formatter; currency and pricing basis cannot change through numeric formatting. A transformed value may differ in representation while remaining equivalent in meaning (e.g., canonical UTC instant versus a display timezone).

## Deliverable
Complete [semantic contract](../../templates/semantic-contract.md). Pair with [validation guide](../semantic-validation/GUIDE.md).
