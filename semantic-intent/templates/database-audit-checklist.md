# Database audit checklist
Record scope and evidence before marking controls. Use PASS / FAIL / WARNING / NOT TESTED / NOT APPLICABLE. Blank controls are NOT TESTED. Use one row per object when necessary. See [criteria](../references/database-audit-criteria.md).

## Semantic architecture
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-SEM-01 | Entity meaning | NOT TESTED | |
| DB-SEM-02 | Grammatical subjects | NOT TESTED | |
| DB-SEM-03 | Domain boundaries | NOT TESTED | |
| DB-SEM-04 | Lifecycle semantics | NOT TESTED | |
| DB-SEM-05 | Source of truth | NOT TESTED | |

## Naming
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-NAM-01 | Table names | NOT TESTED | |
| DB-NAM-02 | Column names | NOT TESTED | |
| DB-NAM-03 | Index ownership | NOT TESTED | |
| DB-NAM-04 | Index suffix | NOT TESTED | |
| DB-NAM-05 | Foreign key names | NOT TESTED | |
| DB-NAM-06 | Constraint names | NOT TESTED | |
| DB-NAM-07 | Other objects | NOT TESTED | |
| DB-NAM-08 | Collisions and limits | NOT TESTED | |
| DB-NAM-09 | Cross-layer naming | NOT TESTED | |

## Schema structure
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-STR-01 | Primary keys | NOT TESTED | |
| DB-STR-02 | Normalization | NOT TESTED | |
| DB-STR-03 | Data types | NOT TESTED | |
| DB-STR-04 | Nullability | NOT TESTED | |
| DB-STR-05 | Defaults | NOT TESTED | |
| DB-STR-06 | Unique constraints | NOT TESTED | |
| DB-STR-07 | Check constraints | NOT TESTED | |
| DB-STR-08 | Generated columns | NOT TESTED | |
| DB-STR-09 | Views and triggers | NOT TESTED | |

## Referential integrity
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-REF-01 | FK inventory | NOT TESTED | |
| DB-REF-02 | Target eligibility | NOT TESTED | |
| DB-REF-03 | Type compatibility | NOT TESTED | |
| DB-REF-04 | Cardinality | NOT TESTED | |
| DB-REF-05 | Enforcement | NOT TESTED | |
| DB-REF-06 | Cascade actions | NOT TESTED | |
| DB-REF-07 | Composite keys | NOT TESTED | |
| DB-REF-08 | Orphans | NOT TESTED | |
| DB-REF-09 | Missing relationships | NOT TESTED | |

## Index architecture
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-IDX-01 | Inventory | NOT TESTED | |
| DB-IDX-02 | FK access paths | NOT TESTED | |
| DB-IDX-03 | Composite order | NOT TESTED | |
| DB-IDX-04 | Redundancy | NOT TESTED | |
| DB-IDX-05 | Unique indexes | NOT TESTED | |
| DB-IDX-06 | Partial/expression indexes | NOT TESTED | |
| DB-IDX-07 | Unused indexes | NOT TESTED | |
| DB-IDX-08 | Write overhead | NOT TESTED | |

## Data quality
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-DAT-01 | Duplicates | NOT TESTED | |
| DB-DAT-02 | Missing values | NOT TESTED | |
| DB-DAT-03 | Invalid ranges | NOT TESTED | |
| DB-DAT-04 | Cross-field rules | NOT TESTED | |
| DB-DAT-05 | Consistency | NOT TESTED | |
| DB-DAT-06 | Encoding and precision | NOT TESTED | |

## Multi-tenancy
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-TEN-01 | Ownership | NOT TESTED | |
| DB-TEN-02 | Cross-tenant FK | NOT TESTED | |
| DB-TEN-03 | Scoped uniqueness | NOT TESTED | |
| DB-TEN-04 | Read/write isolation | NOT TESTED | |
| DB-TEN-05 | Tenant indexes | NOT TESTED | |

## Application contracts
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-APP-01 | ORM parity | NOT TESTED | |
| DB-APP-02 | API parity | NOT TESTED | |
| DB-APP-03 | Migration parity | NOT TESTED | |
| DB-APP-04 | Error mapping | NOT TESTED | |
| DB-APP-05 | Compatibility | NOT TESTED | |

## Performance
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-PER-01 | Query workload | NOT TESTED | |
| DB-PER-02 | Plans | NOT TESTED | |
| DB-PER-03 | Statistics | NOT TESTED | |
| DB-PER-04 | Latency | NOT TESTED | |
| DB-PER-05 | Resource usage | NOT TESTED | |
| DB-PER-06 | Pagination | NOT TESTED | |

## Security
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-SEC-01 | Least privilege | NOT TESTED | |
| DB-SEC-02 | Injection | NOT TESTED | |
| DB-SEC-03 | Sensitive data | NOT TESTED | |
| DB-SEC-04 | Transport/storage | NOT TESTED | |
| DB-SEC-05 | Audit access | NOT TESTED | |
| DB-SEC-06 | Environment isolation | NOT TESTED | |

## Transactions and concurrency
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-TXN-01 | Atomicity | NOT TESTED | |
| DB-TXN-02 | Isolation | NOT TESTED | |
| DB-TXN-03 | Race conditions | NOT TESTED | |
| DB-TXN-04 | Idempotency | NOT TESTED | |
| DB-TXN-05 | Failure handling | NOT TESTED | |

## Migrations and drift
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-MIG-01 | History | NOT TESTED | |
| DB-MIG-02 | Environment drift | NOT TESTED | |
| DB-MIG-03 | Destructive changes | NOT TESTED | |
| DB-MIG-04 | Deployment ordering | NOT TESTED | |
| DB-MIG-05 | Rollback | NOT TESTED | |

## Reliability and recovery
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-REL-01 | Backup coverage | NOT TESTED | |
| DB-REL-02 | Restore tests | NOT TESTED | |
| DB-REL-03 | Recovery objectives | NOT TESTED | |
| DB-REL-04 | Integrity checks | NOT TESTED | |
| DB-REL-05 | Availability | NOT TESTED | |

## Data lifecycle
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-LIF-01 | Retention | NOT TESTED | |
| DB-LIF-02 | Deletion | NOT TESTED | |
| DB-LIF-03 | Archive | NOT TESTED | |
| DB-LIF-04 | Audit history | NOT TESTED | |

## Observability
| ID | Control | Status | Evidence / finding ID |
|---|---|---|---|
| DB-OBS-01 | Metrics | NOT TESTED | |
| DB-OBS-02 | Alerts | NOT TESTED | |
| DB-OBS-03 | Errors | NOT TESTED | |
| DB-OBS-04 | Capacity | NOT TESTED | |
| DB-OBS-05 | Runbooks | NOT TESTED | |
