# Architecture patterns

Derived from the supplied architecture, refactoring plan and interview guide; refined for general reuse.

| Pattern | Use | Verification |
|---|---|---|
| Explicit semantic discriminator | Different behavior by domain type | Invalid and contradictory marker tests |
| Value object | Validated invariant-bearing value | Construction and serialization tests |
| Bounded context | Distinct ownership or vocabulary | Context map and translation tests |
| Ports and adapters | External dependencies obscure domain rules | Dependency and adapter contract tests |
| Composition root | Explicit assembly of dependencies | Startup/configuration tests |
| Immutable snapshot | Stable observations across transformations | Nested mutation and round-trip tests |
| Scoped cache | Reuse results without changing meaning | Identity, authorization, freshness and invalidation tests |
| Versioned envelope | Cross-process or agent handoffs | Schema, provenance and compatibility checks |

Avoid confusing runtime call direction with source dependency direction. The historical diagrams place infrastructure below domain; the actual dependency rule is that infrastructure implements abstractions owned by the core. Database portability requires evaluating differences in data types, constraints, transactions and query dialects. Use architecture proportional to risk.

Original sources: [architecture](original-sources/ARCHITECTURE.md), [plan](original-sources/D1_MCP_REFACTORING_PLAN.md), [interview guide](original-sources/PROJECT_INTERVIEW_GUIDE.md).
