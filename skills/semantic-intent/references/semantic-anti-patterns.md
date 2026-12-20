# Semantic anti-patterns

| Anti-pattern | Detection | Correction |
|---|---|---|
| Technical proxy drives business decision | Analysis depth selects document type | Explicit validated type |
| Hidden override | Transformer changes a semantic flag | Preserve invariant; route authorized changes to owner |
| Heuristic presented as fact | Title substring treated as definitive intent | Record uncertainty; validate with authoritative marker |
| Shallow freeze presented as deep immutability | Nested array or Date still mutable | Defensive copying and suitable immutable representations |
| Type assertion presented as validation | Unknown request cast to domain type | Runtime parser plus authorization |
| Environment fallback | Missing configuration selects another database | Explicit fail-closed routing |
| Cache leakage | Cache scoped only to generic environment label | Scope by actual identity, authorization and relevant options |
| Vendor leak | Core port couples to adapter-specific concepts | Capability-oriented abstraction where appropriate |
| SQL interpolation | User-provided value inserted into query text | Parameterization and identifier allowlists |
| Universal optimization | Missing index declared always wrong | Candidate recommendation with workload evidence |
| Architectural absolutism | Hexagonal design or coverage threshold required for all projects | Risk-proportional choice and documented rationale |
| Handoff authority laundering | Agent assumption becomes requirement | Preserve provenance and explicit approval |
| False assurance | Test count used as production certification | Evidence per invariant and explicit untested status |

Historical examples are preserved unchanged in the source archive; these corrections govern active guidance.
