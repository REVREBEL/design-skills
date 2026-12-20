# Database semantic naming standard

## Authority and scope
The following is the user-supplied project naming convention, generalized as an explicitly selected policy. Apply it to the target database when authorized; document legitimate existing exceptions. SQL engines do not universally require these names. Determine canonical names with business vocabulary and actual definitions before proposing changes.

## Tables: grammatical number and subject
Use lower snake_case for developer-owned names under this convention. Pluralize the grammatical head of a collection name. When two coordinated nouns are both primary subjects (either an amenity or a feature), preserve both plural forms: `amenities_features`. When categories or types are the primary subject, preceding nouns are qualifiers and remain singular: `amenity_feature_categories`, `amenity_feature_types`. Do not mechanically singularize or pluralize every token. Verify whether a table is a collection, association, subtype, singleton, view or legacy contract; document exceptions and ambiguous meanings. Keep irregular plurals and approved vocabulary consistent across migrations, ORM mappings and APIs; external API names may intentionally differ through explicit mapping.

## Indexes: exact canonical ownership
Use `idx_<canonical_table>_<ordered_columns_or_approved_purpose>`. If the suffix represents another table relationship, preserve that table's exact canonical name too: `idx_<table01>_<table02>` with a disambiguator when needed. An index physically belongs to one table; a suffix such as `tenant_sort` may be columns, a purpose, or a relationship label, not proof that a second table exists. Verify actual catalog metadata.

| Observed name | Owner / interpretation | Decision |
|---|---|---|
| amenities_features | coordinated amenity or feature collection | conforming |
| amenity_feature_categories | categories are head | conforming |
| amenity_feature_types | types are head | conforming |
| idx_amenities_features_tenant_sort | owner amenities_features, suffix tenant_sort | conforming if suffix matches definition |
| idx_amenity_features_tenant_sort | owner amenities_features | nonconforming: canonical owner altered |
| idx_amenity_feature_tenant_sort | owner amenities_features | nonconforming: canonical owner altered |
| idx_amenity_feature_by_scope | owner unknown | investigate; if owner amenities_features, propose idx_amenities_features_by_scope |
| idx_amenity_feature_slug | owner unknown | investigate; if owner amenities_features, propose idx_amenities_features_slug |

The supplied examples list the last two names in both correct and incorrect groups. Preserve that ambiguity: do not classify without actual ownership and an approved canonical name. Verify suffix semantics, collisions, ordered keys, uniqueness, expressions, collations, partial predicates, included columns and engine identifier length limits. Do not rename automatically.

## Constraints and foreign keys
Recommended developer-defined patterns (extensions to the supplied convention): `pk_<table>`, `uq_<table>_<columns>`, `ck_<table>_<condition>`, `fk_<source_table>_<referenced_table>_<role_or_columns>`. Use the exact canonical source and destination names; distinguish multiple roles to the same target. Foreign key column names reflect the referenced entity or role and follow approved local conventions; do not confuse column name with constraint name. Audit the REFERENCES target independently of the FK label.

## System-owned objects
SQLite internal indexes use `sqlite_autoindex_<table_name>_<sequence>` for certain UNIQUE and PRIMARY KEY constraints; not all primary keys create an index. Example: `sqlite_autoindex_amenities_features_1`. The user-supplied prefix + table example is a naming stem, not a complete generated name. Never rename/drop internal autoindexes to satisfy developer naming policy. Inspect origin and owning constraint; change the underlying constraint only via an approved migration. Other engines may generate different identifiers. System names are exempt from developer naming controls but their underlying constraints remain auditable.

## Remediation
Inventory dependent objects, code and migrations. For a name-only fix preserve physical semantics exactly; use engine-supported rename or a planned recreate operation. SQLite table constraint changes may require rebuilding tables; ensure data copy, foreign keys, triggers, views and indexes are preserved. Check identifier collisions and backwards compatibility, test in non-production, plan rollback and obtain approval before executing. Naming inconsistency alone is normally moderate/low severity, elevated only with demonstrated operational impact.
