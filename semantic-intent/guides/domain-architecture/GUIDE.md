# Domain architecture

## Purpose
Assign semantic decisions to the correct owner and keep infrastructure concerns from redefining domain meaning.

## Discover boundaries
Identify actors, business capabilities, vocabulary, invariants, data owners and external systems. A bounded context is a boundary of consistent meaning; it is not merely a directory or a deployment. Map shared concepts and explicit translations between contexts. Separate authorization and environment selection from transport and optimization details.

## Ports and adapters
For systems where complexity justifies it, use a domain core containing entities, value objects and domain services; application use cases coordinate behavior; inbound adapters translate requests; outbound adapters implement core-owned ports; a composition root wires concrete dependencies. Source dependencies point toward stable domain/application abstractions, even when runtime calls travel outward. Keep framework and vendor-specific shapes outside the core unless genuinely part of the domain. Prefer capability-named ports (e.g., `SchemaRepository`) over vendor-named interfaces for portable semantics.

Choose a simpler module boundary for small applications. Do not force DDD, separate services or a folder per layer without an actual need. Infrastructure may contain technical policy (timeouts, retries, connection pooling); domain meaning remains the owner's responsibility.

## Reference application: database introspection
Schema context owns tables and constraints; relationship context interprets declared keys; optimization context owns recommendations and their evidence; environment context owns authorized database selection. Distinguish declared relational structure from business relationships not encoded in the database. An index recommendation can combine schema structure and measured workload; neither alone establishes a universal requirement. An adapter must translate actual database capabilities rather than pretend SQL dialects are interchangeable.

## Boundary review
Check direction of imports, composition root, public ports, runtime input validation, cache scope, tenancy, authentication, failure semantics and mapping tests. Document allowed context interactions. Avoid leaking credentials or unrestricted query execution into generic domain APIs. For read-only introspection, restrict queries and privileges to necessary operations; sample data should be opt-in, minimized and appropriately redacted.

## Deliverable
Produce a context map, dependency rules, decision ownership table and [architecture decision record](../../templates/architecture-decision-record.md). See [patterns](../../references/architecture-patterns.md) and [original architecture](../../references/original-sources/ARCHITECTURE.md).
