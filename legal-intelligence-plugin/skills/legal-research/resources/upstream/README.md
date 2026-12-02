> **v3 safety and capability note:** The bundled scripts are local research helpers, not a legal-research database connector or a substitute for lawyer review. The API does not contact Westlaw, Lexis, Shepard’s, KeyCite, CourtListener, or any other citator. It never issues a verified/good-law status. Argument analysis supplies preliminary source spans and framework guidance, not inferred holdings. CREAC assembly preserves user-supplied legal propositions and quotations as **unverified**. Validate all citations, quotes, jurisdictional hierarchy and negative treatment through actual primary sources and authorized citator access before use.

# Legal Research & Precedent Analysis Skill (v2.0)

A modular, enterprise-grade legal research and precedent analysis skill package for LLM agents, ChatGPT Custom GPTs, and OpenAI Plugins.

## Key Updates in Version 2.0 (Code Review Revisions)

1. **Standard Modular Skill Architecture**: Complete root `SKILL.md` with standalone subskill `SKILL.md` modules in `layers/`.
2. **Honest Authority Verification Pipeline**: Replaced hardcoded verification with strict audit statuses (`unverified`, `unavailable`, `requires_manual_review`). Citator checks (KeyCite/Shepard's) remain `unavailable` or `unverified` because no trusted citator integration ships with this package.
3. **Dynamic Multi-Jurisdiction Query Generator**: Dynamic translation of arbitrary legal issues, procedural postures, jurisdictions, and exclusions into platform-specific syntax (Westlaw, Lexis+, vLex Fastcase, CourtListener, Google Scholar, and IHRC).
4. **Separation of Research from Advocacy**: Distinct operational modes:
   - `neutral_research`: Objective 360-degree doctrinal analysis.
   - `adversarial_argument_analysis`: Auditing opponent claims and identifying vulnerabilities.
   - `advocacy_drafting`: Party-tailored brief drafting (Plaintiff vs. Defendant vs. Amicus) using CREAC.
5. **Traceable Source Verification Metadata**: Comprehensive audit trail capturing court, docket, pinpoint cite, quote integrity, verification method, and timestamp.
6. **Deployable HTTP API Server**: Standard Python WSGI HTTP server in `scripts/api_server.py` implementing all four OpenAPI endpoints with real schema validation.
7. **Comprehensive Test Suite**: Automated unit and integration tests in `tests/test_skill.py`.

## Directory Structure

```
legal-research-v2/
├── SKILL.md                          # Master entry point and task router
├── README.md                         # Package overview and quickstart guide
├── openapi.yaml                      # OpenAPI 3.0.1 specification
├── .well-known/
│   └── ai-plugin.json                # Plugin manifest
├── agents/                           # Role personas
│   ├── neutral_researcher.md
│   ├── adversarial_auditor.md
│   └── advocacy_drafter.md
├── layers/                           # Independent subskills
│   ├── pre-search-intelligence/SKILL.md
│   ├── query-engineering/SKILL.md
│   ├── authority-scrutiny/SKILL.md
│   ├── argument-analysis/SKILL.md
│   └── creac-synthesis/SKILL.md
├── references/                       # In-depth reference manuals
│   ├── database_syntax_guide.md
│   ├── hierarchy_and_jurisdiction.md
│   └── argument_analysis_frameworks.md
├── schemas/                          # JSON schemas for structured payloads
│   ├── query_bundle_schema.json
│   ├── authority_audit_schema.json
│   ├── argument_analysis_schema.json
│   └── creac_schema.json
├── scripts/                          # Executable python engines & server
│   ├── orchestrator.py
│   ├── api_server.py
│   └── verification_pipeline.py
└── tests/                            # Automated test suite
    └── test_skill.py
```

## Quick Start

### Running the Orchestrator
```bash
python3 scripts/orchestrator.py
```

### Running the Test Suite
```bash
python3 -m unittest tests/test_skill.py
```

### Running the Local API Server
```bash
python3 scripts/api_server.py 8080
```

## v3 local API

Install `python -m pip install -r requirements.txt`. Start only on a trusted local machine:

```bash
export LEGAL_RESEARCH_API_TOKEN="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
python scripts/api_server.py 8080
```

Use `Authorization: Bearer $LEGAL_RESEARCH_API_TOKEN` and `Content-Type: application/json` for POST requests. The API listens on `127.0.0.1` by default, denies CORS preflight, enforces a 64 KiB request limit and validates results with JSON Schema. Never expose the built-in server directly to the internet. A remote integration requires a separate authenticated HTTPS deployment and an actual retrieval/citator adapter. No external plugins or access to KeyCite/Shepard's are installed by this ZIP.

Run tests using `python -m unittest discover -s tests -v`. See `CHANGELOG-v3.md` for the exact changes and limitations.
