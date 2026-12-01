# Semantic naming

## Workflow
Load [canonical naming standard](../../references/database-semantic-naming-standard.md). Establish approved glossary and grammatical subject: amenities_features names coordinated primary collections; amenity_feature_categories and amenity_feature_types have categories/types as heads. Preserve exact canonical table ownership in idx_amenities_features_tenant_sort. Do not infer the index owner or second table from suffix alone. Independently inspect FOREIGN KEY, REFERENCES, CONSTRAINT and INDEXES. Exempt sqlite_autoindex_<table>_<sequence> from developer naming rules while auditing underlying constraints. Inspect actual DDL and catalog metadata before proposing rename; preserve uniqueness, expressions, collations, ordering, predicates and dependencies. Use [naming matrix](../../templates/naming-compliance-matrix.md) and [finding template](../../templates/database-finding.md); report ambiguous ownership as NOT TESTED or WARNING, not automatic FAIL. Audit only; migrations need authorization.

## Deliverable
Return exact scope, evidence, proposed or authorized changes, applicable tests, findings and actionable recommendations with acceptance criteria. Do not claim unsupported capabilities or untested behavior.
