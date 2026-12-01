# Local inspection CLI

Run from skill root with Python 3.9+ and its bundled SQLite. Only inspect authorized local database files. For physical forensics use isolated, verified copies, not originals. The CLI opens existing files with URI mode=ro and query_only, disables trusted schema where supported, uses a read transaction and limits VM work. SQLite may still need WAL/SHM access: use a controlled snapshot when required. Never supply remote D1 or libSQL URLs. Schema definitions can contain sensitive information; review/redact before sharing.

| Command | Purpose |
|---|---|
| `python scripts/sqlite_inspect.py inventory sample.db` | Catalog, columns, keys, indexes and selected settings |
| `python scripts/sqlite_inspect.py audit sample.db` | Naming candidate findings and metadata |
| `python scripts/sqlite_inspect.py profile sample.db --table rooms --allow-scan` | Aggregate row/null/distinct/blank counts |
| `python scripts/sqlite_inspect.py compare first.db --other second.db` | Exact DDL differences |
| `python scripts/sqlite_inspect.py integrity sample.db --allow-scan` | Quick check and FK violation count |

Outputs JSON evidence, not a complete audit or an authorization to change data. Inventory includes raw DDL. No row samples or migrations are run. Exit 2 means inspection failed or was not authorized by CLI flags; exit 1 indicates integrity failure; exit 0 means the command completed, not that the 92 controls passed. Use the shared audit report template for actionable findings. Missing table metadata or unsupported operations must be marked NOT TESTED. Query plan review, index design, full business-rule checks and migration testing remain guided workflows rather than separate executable tools. For very large databases use provider-approved scoped evidence rather than unbounded profiling. Official documentation pointers: https://sqlite.org/pragma.html , https://sqlite.org/eqp.html , https://sqlite.org/lang_altertable.html .
