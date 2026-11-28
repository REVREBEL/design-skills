---
name: python
<<<<<<< HEAD
description: "Master router for Python development: idiomatic language patterns, architecture, scaffolding, FastAPI, async, testing, performance, packaging, Temporal, n8n Python, and python-pptx. Use when designing, writing, debugging, testing, or maintaining Python code."
=======
description: "Master router for Python development: idiomatic language patterns, architecture, scaffolding, FastAPI, async, testing, performance, packaging, Temporal, n8n Python, and python-pptx. Use when designing, writing, debugging, error analysis, incident response, testing, or maintaining Python code."
>>>>>>> 0ff0f54 (Commit)
---

# Python master skill

This is the **only installable skill entry point**. All specialist documents under `guides/` are internal reference material, **not independent skills**. Route based on the user’s specific task; consult only relevant guides and any associated resources.

## Routing map

<<<<<<< HEAD
| Task / trigger | Internal guide |
| --- | --- |
| Core language, idiomatic syntax, collections, typing | [`python`](guides/python/guide.md) |
| Modern production Python and tooling | [`python-pro`](guides/python-pro/guide.md) |
| Architecture and decision-making | [`python-patterns`](guides/python-patterns/guide.md) |
| Project scaffolding and new repositories | [`python-development-python-scaffold`](guides/python-development-python-scaffold/guide.md) |
| Project scaffolding alias and summary | [`python-development`](guides/python-development/guide.md) |
| FastAPI backends, validation, auth, persistence | [`python-fastapi-development`](guides/python-fastapi-development/guide.md) |
| asyncio and concurrency | [`async-python-patterns`](guides/async-python-patterns/guide.md) |
| pytest and unit/integration tests | [`python-testing-patterns`](guides/python-testing-patterns/guide.md) |
| Profiling, memory, speed optimizations | [`python-performance-optimization`](guides/python-performance-optimization/guide.md) |
| Packaging, pyproject.toml, distribution | [`python-packaging`](guides/python-packaging/guide.md) |
| Temporal Python workflows, activities, sagas | [`temporal-python-pro`](guides/temporal-python-pro/guide.md) |
| Temporal test environments, replay and mocking | [`temporal-python-testing`](guides/temporal-python-testing/guide.md) |
| Python inside n8n Code nodes | [`n8n-code-python`](guides/n8n-code-python/guide.md) |
| PowerPoint generation via python-pptx | [`python-pptx-generator`](guides/python-pptx-generator/guide.md) |
=======
### Language and architecture

| Task / trigger | Internal guide |
| --- | --- |
| Core language, idiomatic syntax, collections, typing | [`python`](guides/python/GUIDE.md) |
| Modern production Python and tooling | [`python-pro`](guides/python-pro/GUIDE.md) |
| Architecture and decision-making | [`python-patterns`](guides/python-patterns/GUIDE.md) |

### Scaffolding and packaging

| Task / trigger | Internal guide |
| --- | --- |
| Project scaffolding, new repositories, python-development alias, uv, Django | [`python-development-python-scaffold`](guides/python-development-python-scaffold/GUIDE.md) |
| Packaging, pyproject.toml, distribution | [`python-packaging`](guides/python-packaging/GUIDE.md) |

### Web services and async

| Task / trigger | Internal guide |
| --- | --- |
| FastAPI backends, validation, auth, persistence | [`python-fastapi-development`](guides/python-fastapi-development/GUIDE.md) |
| asyncio and concurrency | [`async-python-patterns`](guides/async-python-patterns/GUIDE.md) |

### Testing and performance

| Task / trigger | Internal guide |
| --- | --- |
| pytest and unit/integration tests | [`python-testing-patterns`](guides/python-testing-patterns/GUIDE.md) |
| Profiling, memory, speed optimizations | [`python-performance-optimization`](guides/python-performance-optimization/GUIDE.md) |

### Temporal orchestration

| Task / trigger | Internal guide |
| --- | --- |
| Temporal Python workflows, activities, sagas | [`temporal-python-pro`](guides/temporal-python-pro/GUIDE.md) |
| Temporal test environments, replay and mocking | [`temporal-python-testing`](guides/temporal-python-testing/GUIDE.md) |

### n8n automation

| Task / trigger | Internal guide |
| --- | --- |
| Python inside n8n Code nodes | [`n8n-code-python`](guides/n8n-code-python/GUIDE.md) |

### PowerPoint generation

| Task / trigger | Internal guide |
| --- | --- |
| PowerPoint generation via python-pptx | [`python-pptx-generator`](guides/python-pptx-generator/GUIDE.md) |
>>>>>>> 0ff0f54 (Commit)

## Operating procedure

1. Identify the problem type and any environment constraints (Python version, framework, package manager, execution platform).
<<<<<<< HEAD
2. Read the most specific internal guide first. For broad Python code quality, read `guides/python/guide.md`, `guides/python-pro/guide.md`, or `guides/python-patterns/guide.md` as appropriate.
=======
2. Read the most specific internal guide first. For broad Python code quality, read `guides/python/GUIDE.md`, `guides/python-pro/GUIDE.md`, or `guides/python-patterns/GUIDE.md` as appropriate.
>>>>>>> 0ff0f54 (Commit)
3. For cross-cutting work, combine guides selectively: FastAPI + async + testing; packaging + scaffold; Temporal + Temporal testing; performance + testing.
4. Resolve conflicts in favor of the user’s stated requirements, the actual repository and runtime, and current authoritative documentation. Older guide recommendations may need verification.
5. Reuse code examples and `resources/` files from each guide when applicable. Keep relative paths relative to that guide directory.
6. Validate output with the available project tests, linters, and type checkers when possible; distinguish performed verification from suggested commands.

## Important scope distinctions

<<<<<<< HEAD
- `python-development` is an alias-style summary; prefer `python-development-python-scaffold` for detailed scaffolding.
- `python-fastapi/TEMPLATE.md` is a standalone supporting template without its own `SKILL.md`; consult it only for FastAPI templating.
=======
- `python-development` is a discovery alias for the canonical scaffolding guide; use that internal guide directly.
- [FastAPI template](guides/python-fastapi-development/resources/TEMPLATE.md) is a supporting resource for the FastAPI development guide; consult it only for FastAPI templating.
>>>>>>> 0ff0f54 (Commit)
- `n8n-code-python` targets the n8n Code node runtime rather than unrestricted Python.
- `python-pptx-generator` targets generated PowerPoint decks, not all presentation workflows.
- `temporal-python-*` guidance applies to Temporal SDK workflows, not ordinary asyncio tasks.

## Package rule

<<<<<<< HEAD
When maintaining this package, preserve **exactly one** file named `SKILL.md`, at `skills/python/SKILL.md`. New specialists belong under `guides/<topic>/guide.md` (with optional resources), not nested `SKILL.md` files. The archive root must contain `skills/python/SKILL.md`.
=======
When maintaining this package, preserve **exactly one** file named `SKILL.md`, at `python/SKILL.md`. New specialists belong under `guides/<topic>/GUIDE.md` (with optional resources), not nested `SKILL.md` files. The archive root must contain `python/SKILL.md`.


## Shared references

| Task | Reference |
| --- | --- |
| Idioms, typing, dataclasses, and error handling | [Language and design](references/language-and-design.md) |
| Scaffolding, uv, pyproject.toml, CLIs, wheels, and release checks | [Projects and packaging](references/projects-and-packaging.md) |
| pytest, fixtures, async tests, integration coverage, and performance | [Testing and performance](references/testing-and-performance.md) |
| asyncio, cancellation, and FastAPI or Django backend development | [Async and web services](references/async-and-web-services.md) |
| Temporal, n8n, and PowerPoint generation | [Specialized Python runtimes](references/specialized-runtimes.md) |

| Debugging, root cause analysis, incident response and error resolution | [Error analysis and resolution](references/error-analysis-and-resolution.md) |

Use current official documentation for version-sensitive behavior and reconcile it with the pinned environment. Load the relevant reference when a task enters a specialized runtime.
>>>>>>> 0ff0f54 (Commit)
