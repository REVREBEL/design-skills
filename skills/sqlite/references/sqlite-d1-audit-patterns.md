# SQLite and Cloudflare D1 audit patterns

Identify local SQLite versus remote D1, exact database ID and access mode. Use read-only connections or scoped provider credentials; do not assume every SQLite pragma is supported by D1. Record failures as NOT TESTED. Consult the installed engine and provider documentation for version-specific support.

| Inspection | Read-only approach |
|---|---|
| Schema inventory | `SELECT type, name, tbl_name, sql FROM sqlite_schema ORDER BY type, name;` |
| Columns | `PRAGMA table_xinfo('amenities_features');` where supported |
| Foreign keys | `PRAGMA foreign_key_list('amenities_features');` |
| Indexes | `PRAGMA index_list('amenities_features');` then `PRAGMA index_xinfo('idx_amenities_features_tenant_sort');` |
| FK enforcement | `PRAGMA foreign_keys;` on the relevant SQLite connection; confirm provider behavior separately |
| Integrity | `PRAGMA foreign_key_check;` and `PRAGMA quick_check;` only where supported and operationally approved |
| Plans | `EXPLAIN QUERY PLAN SELECT ...` with representative safe predicates |

Replace example identifiers with catalog-verified names; bind values and safely quote identifiers with engine-specific routines. Inspect `origin` in index_list (`c`, `u`, `pk`) and `sqlite_schema.sql` to distinguish explicit and autoindexes. Check WITHOUT ROWID, INTEGER PRIMARY KEY aliasing, partial indexes, collations, generated/hidden columns and affinity. Do not assume index names imply column definitions. For D1, use the configured provider query interface or Wrangler with explicit remote/local and environment selection; verify the database ID before each operation. No fallback to production. Avoid unsupported pragmas, unbounded scans, and exporting sensitive data. Review provider-specific recovery and limits separately.

For remediation, SQLite has no general ALTER INDEX RENAME; recreate explicit indexes using equivalent definitions in a controlled migration. Table or constraint rebuilds require dependency inventory and data preservation. Never manually drop autoindexes. See official references: https://sqlite.org/pragma.html , https://sqlite.org/schematab.html , https://sqlite.org/foreignkeys.html , https://developers.cloudflare.com/d1/ . Links are reference pointers, not a claim of live verification.
