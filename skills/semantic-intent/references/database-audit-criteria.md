# Database audit control catalog

Use the following controls with the selected engine guide. Expected outcomes depend on approved domain requirements. Capture source, timestamp, environment, query or method, object and redacted result. PASS requires positive evidence; FAIL requires demonstrated violation; WARNING denotes potential risk or improvement; NOT TESTED means insufficient evidence; NOT APPLICABLE requires reason. Severity is separate: P0 active critical exposure or integrity loss; P1 material integrity/security/availability risk; P2 moderate maintainability or performance issue; P3 minor improvement. No universal scoring threshold. Use sampling only with documented limitations. See [naming](database-semantic-naming-standard.md) and [referential integrity](referential-integrity-standard.md).

## Semantic architecture
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-SEM-01 | Entity meaning | Compare glossary, DDL and use cases | Each table has explicit domain purpose and owner |
| DB-SEM-02 | Grammatical subjects | Review entity roles and collection meaning | Names preserve intended subject; ambiguities recorded |
| DB-SEM-03 | Domain boundaries | Trace writers and cross-domain references | Ownership and allowed dependencies documented |
| DB-SEM-04 | Lifecycle semantics | Compare states and state transitions with business rules | Database represents authorized lifecycle |
| DB-SEM-05 | Source of truth | Trace duplicated facts and synchronization | Authoritative record and conflict resolution defined |

## Naming
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-NAM-01 | Table names | Apply semantic naming standard to catalog | Exact canonical subject and qualifiers |
| DB-NAM-02 | Column names | Compare column semantics and type/role glossary | Consistent meaningful names |
| DB-NAM-03 | Index ownership | Join index catalog to owning table | idx prefix preserves exact canonical table name |
| DB-NAM-04 | Index suffix | Compare ordered keys, relationship or purpose | Suffix accurately represents definition |
| DB-NAM-05 | Foreign key names | Inspect named FK and target catalog | Canonical source and target names plus role when needed |
| DB-NAM-06 | Constraint names | Inspect developer PK/UQ/CK names and origins | Conforming named constraints; generated names exempt |
| DB-NAM-07 | Other objects | Inspect views, triggers, sequences and routines | Consistent approved vocabulary |
| DB-NAM-08 | Collisions and limits | Check namespace, case and identifier length | No collision or silent truncation |
| DB-NAM-09 | Cross-layer naming | Compare ORM mappings, migrations and API vocabulary | Explicit compatible mappings |

## Schema structure
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-STR-01 | Primary keys | Inspect key declarations and nullability | Stable identity per entity |
| DB-STR-02 | Normalization | Inspect functional dependencies and repeating groups | Duplication intentional and controlled |
| DB-STR-03 | Data types | Compare type, precision and domain semantics | Values representable without loss |
| DB-STR-04 | Nullability | Compare required fields to contract | Null semantics intentional |
| DB-STR-05 | Defaults | Inspect default expressions and application behavior | Defaults compatible with lifecycle |
| DB-STR-06 | Unique constraints | Compare business natural keys and scope | Required uniqueness enforced |
| DB-STR-07 | Check constraints | Inspect allowed ranges and states | Invalid states rejected with null cases considered |
| DB-STR-08 | Generated columns | Inspect expressions and dependencies | Derived values consistent |
| DB-STR-09 | Views and triggers | Inspect definitions and side effects | Dependencies and semantics documented |

## Referential integrity
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-REF-01 | FK inventory | List source and target columns in order | All declared relationships inventoried |
| DB-REF-02 | Target eligibility | Inspect referenced unique/primary keys | Engine-compatible reference target |
| DB-REF-03 | Type compatibility | Compare type affinity and collation | Compatible according to engine |
| DB-REF-04 | Cardinality | Compare uniqueness/nullability to business model | Expected optionality and cardinality enforced |
| DB-REF-05 | Enforcement | Inspect validation/enforcement state | Required FK checks active or exceptions recorded |
| DB-REF-06 | Cascade actions | Inspect delete/update rules and cycles | Actions match approved lifecycle |
| DB-REF-07 | Composite keys | Compare source/target positions and null behavior | Complete ordered mapping |
| DB-REF-08 | Orphans | Scoped aggregate NOT EXISTS for applicable non-null keys | No unexpected orphan rows |
| DB-REF-09 | Missing relationships | Compare logical relations with declarations | Required relationships enforced or documented alternative |

## Index architecture
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-IDX-01 | Inventory | Capture physical index DDL and origin | All keys, predicates and ownership recorded |
| DB-IDX-02 | FK access paths | Inspect leading keys and plans | Suitable access path or evidence-backed exception |
| DB-IDX-03 | Composite order | Compare query predicates and ordering | Order supports intended workload |
| DB-IDX-04 | Redundancy | Compare full definitions and observed usage | No unjustified duplicate indexes |
| DB-IDX-05 | Unique indexes | Check constraint dependency and scope | Uniqueness preserved |
| DB-IDX-06 | Partial/expression indexes | Compare predicates and expressions with queries | Eligible queries and semantics match |
| DB-IDX-07 | Unused indexes | Inspect workload window and stats resets | Candidates justified by representative workload |
| DB-IDX-08 | Write overhead | Review write amplification and maintenance cost | Index benefit justified |

## Data quality
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-DAT-01 | Duplicates | Aggregate by approved business keys | No unexpected duplicates |
| DB-DAT-02 | Missing values | Count NULL or empty values under contract | Required values populated |
| DB-DAT-03 | Invalid ranges | Aggregate invalid dates, enums and numeric ranges | Values comply with domain |
| DB-DAT-04 | Cross-field rules | Check related values and chronology | Business invariants hold |
| DB-DAT-05 | Consistency | Compare authoritative and derived facts | No unexplained mismatch |
| DB-DAT-06 | Encoding and precision | Inspect types and representative redacted aggregates | No unintended truncation/rounding |

## Multi-tenancy
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-TEN-01 | Ownership | Identify tenant/global entity classification | Tenant scope explicit |
| DB-TEN-02 | Cross-tenant FK | Check tenant-aware reference paths | No unauthorized cross-tenant links |
| DB-TEN-03 | Scoped uniqueness | Inspect tenant + business key constraints | Uniqueness matches tenancy |
| DB-TEN-04 | Read/write isolation | Review application policies and access paths | Tenant authorization enforced |
| DB-TEN-05 | Tenant indexes | Inspect tenant predicates and query plans | Access paths support isolation and workload |

## Application contracts
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-APP-01 | ORM parity | Compare models against live catalog | Types, keys and defaults agree |
| DB-APP-02 | API parity | Compare validated request/response contracts | Database constraints align with interface |
| DB-APP-03 | Migration parity | Compare applied migrations and definitions | No unexplained differences |
| DB-APP-04 | Error mapping | Review constraint failures and application handling | Errors preserve domain semantics |
| DB-APP-05 | Compatibility | Inspect readers/writers across versions | Rolling deployments maintain contract |

## Performance
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-PER-01 | Query workload | Review representative redacted telemetry | Critical paths identified |
| DB-PER-02 | Plans | Use safe EXPLAIN and inspect estimates | Access paths appropriate |
| DB-PER-03 | Statistics | Inspect freshness where supported | Planner evidence representative |
| DB-PER-04 | Latency | Compare measured percentiles with objectives | SLOs met or quantified gaps |
| DB-PER-05 | Resource usage | Inspect scans, CPU/storage/IO or provider metrics | Bottlenecks identified with evidence |
| DB-PER-06 | Pagination | Inspect bounded access and ordering | Stable bounded queries |

## Security
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-SEC-01 | Least privilege | Review grants/token scopes without secrets | Only required permissions |
| DB-SEC-02 | Injection | Review parameter binding and identifier allowlists | Untrusted values not interpolated |
| DB-SEC-03 | Sensitive data | Inspect classifications and access controls | Sensitive fields protected |
| DB-SEC-04 | Transport/storage | Review provider or engine encryption configuration | Requirements met |
| DB-SEC-05 | Audit access | Review access logs and credential lifecycle | Traceable authorized access |
| DB-SEC-06 | Environment isolation | Verify target IDs, credentials and configuration | No unintended environment crossover |

## Transactions and concurrency
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-TXN-01 | Atomicity | Review transaction boundaries | Multi-step invariants atomic |
| DB-TXN-02 | Isolation | Review isolation and locking semantics | Concurrent behavior matches contract |
| DB-TXN-03 | Race conditions | Review concurrent update paths and tests | No lost updates or duplicate claims |
| DB-TXN-04 | Idempotency | Review retries and unique operation keys | Repeated requests safe |
| DB-TXN-05 | Failure handling | Inspect rollback, timeout and retry policy | Partial failures recover predictably |

## Migrations and drift
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-MIG-01 | History | Inspect migration ledger and checksums | Applied history reconciled |
| DB-MIG-02 | Environment drift | Compare normalized catalog signatures | Differences authorized or findings |
| DB-MIG-03 | Destructive changes | Review migration SQL and dependencies | Data preservation and approval explicit |
| DB-MIG-04 | Deployment ordering | Review compatibility and sequence | No incompatible intermediate state |
| DB-MIG-05 | Rollback | Review reverse or forward recovery plan | Recovery practical and tested |

## Reliability and recovery
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-REL-01 | Backup coverage | Inspect backup/provider recovery configuration | Required datasets covered |
| DB-REL-02 | Restore tests | Review dated restore evidence | Recovery demonstrated |
| DB-REL-03 | Recovery objectives | Compare RPO/RTO to business requirements | Objectives supported by evidence |
| DB-REL-04 | Integrity checks | Review engine/provider safe integrity evidence | No known corruption |
| DB-REL-05 | Availability | Inspect failover and incident procedures | Failure modes addressed |

## Data lifecycle
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-LIF-01 | Retention | Compare retention rules and records | Approved retention implemented |
| DB-LIF-02 | Deletion | Review deletion and referential effects | Deletion obligations and integrity maintained |
| DB-LIF-03 | Archive | Review archival and retrieval | Archived data recoverable as required |
| DB-LIF-04 | Audit history | Inspect change history and access | Required traceability preserved |

## Observability
| ID | Control | Inspection method | Expected outcome |
|---|---|---|---|
| DB-OBS-01 | Metrics | Inspect database/provider monitoring | Required health and performance metrics |
| DB-OBS-02 | Alerts | Review thresholds and routing | Actionable alerts with owners |
| DB-OBS-03 | Errors | Review redacted error trends | Failures observable |
| DB-OBS-04 | Capacity | Inspect storage, connection and quota trends | Capacity risks identified |
| DB-OBS-05 | Runbooks | Review incidents and operational procedures | Response and escalation documented |
