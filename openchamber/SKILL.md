---
name: openchamber
description: Use for OpenChamber development, architecture, UI, desktop, CLI, synchronization, transport, security, performance, simulator workflows, issue or PR triage, changelog, and project or agent documentation.
---

# OpenChamber master router

Select and read the guides relevant to the request before acting. Combine guides when work crosses areas. Guides retain their own supporting references and scripts; resolve their relative paths from the guide directory. Follow the user's instructions and the current environment's tool and authorization rules when a guide differs.

For source changes, also read change-discipline. Apply communication-style when writing project-facing prose and locale-ui-patterns when changing user-facing UI text. For agent-facing instructions, apply writing-for-agents. Load update-changelog only when explicitly requested. Repository-specific facts and commands should be checked against the current checkout before use.

## Route by task

- [change-discipline](references/change-discipline/guide.md): Use when implementing, fixing, refactoring, or otherwise modifying OpenChamber source code, dependencies, exports, build configuration, generated assets, package contracts, or module ownership.
- [clack-cli-patterns](references/clack-cli-patterns/guide.md): Use when creating or modifying OpenChamber CLI commands, prompts, terminal output, non-TTY behavior, `--quiet`, or `--json` behavior.
- [communication-style](references/communication-style/guide.md): Rules for everything a person reads, from your own replies in a session to documentation, UI copy, PR and issue comments, release notes, and posts. Strips AI-generated patterns so the text reads like a person wrote it.
- [desktop-shell](references/desktop-shell/guide.md): Use when changing Electron main/preload code, desktop IPC, native windows, menus, dialogs, notifications, updater behavior, deep links, SSH or tunnels, child processes, packaged startup, or Windows process spawning, and when driving or inspecting the desktop window (dev or installed) over CDP.
- [drag-to-reorder](references/drag-to-reorder/guide.md): Use when implementing or modifying OpenChamber sortable or drag-to-reorder behavior, especially `@dnd-kit`, touch/mobile interactions, variable-width items, or wrapping layouts.
- [isolated-space-boundary](references/isolated-space-boundary/guide.md): Use when changing isolated-space trust boundaries: container hardening, networks and gatekeeper policy, exec and lifecycle, grants and credentials, code transfer and apply, dispatcher isolation, preview content, or tests of these protections.
- [locale-ui-patterns](references/locale-ui-patterns/guide.md): Use when creating or modifying OpenChamber UI text, labels, buttons, placeholders, aria labels, empty states, toasts, dialogs, settings copy, navigation labels, or any user-facing strings.
- [performance-engineering](references/performance-engineering/guide.md): Use when measuring, profiling, or comparing performance; when implementing or reviewing code on startup, interaction, render, scroll, event, polling, synchronization, list-processing, store-selector, cache, indexing, or high-volume data paths; when users report lag, freezes, jank, high CPU, memory growth, heavy network traffic, slow startup, or performance regressions; when writing motion, keyboard or focus handling for the iOS app; and before accepting memoization or caching as a fix for repeated work.
- [relay-transport](references/relay-transport/guide.md): Use when adding or changing OpenChamber WebSocket, SSE, streaming, realtime endpoints, shared UI sockets, runtime transport internals, private relay behavior, or files under the UI/server relay modules.
- [serve-sim](references/serve-sim/guide.md): Use when working with the OpenChamber iOS Simulator app without opening Xcode - boot/install/launch the Capacitor iOS app, start a browser stream, tap/type/gesture/rotate, inspect accessibility, or hand a simulator URL to the user.
- [settings-ui-patterns](references/settings-ui-patterns/guide.md): Use when creating or modifying OpenChamber Settings pages, dialogs, controls, configuration surfaces, responsive Settings layouts, or Settings search behavior.
- [sync-state-invariants](references/sync-state-invariants/guide.md): Use when changing session synchronization, bootstrap or reconnect state, event reducers, polling, optimistic updates, message queues, live activity, ordering/reconciliation, runtime-scoped caches, or directory-dependent session behavior.
- [theme-system](references/theme-system/guide.md): Use when creating or modifying OpenChamber UI components, styling, colors, buttons, visual states, themes, or icons.
- [triage-issues](references/triage-issues/guide.md): Load when asked to triage, clean up, batch-process, or work through the issue backlog — covers the mechanical sweep (stale-fixed, dead needs-info, duplicates), fan-out assessment, approved batch actions, and rounds of decision cards for feature requests. Also load to draft or publish a security advisory (GHSA) for a vulnerability report.
- [triage-prs](references/triage-prs/guide.md): Load when asked to triage, clean up, batch-process, or work through the open PR queue or backlog — covers the mechanical sweep (stale, conflicts, duplicates), fan-out verdict reviews, and approved batch actions.
- [ui-api-decoupling](references/ui-api-decoupling/guide.md): Use when creating or modifying OpenChamber shared UI data access, OpenCode SDK calls, `RuntimeAPIs`, runtime fetch/auth/URLs, authenticated browser assets, bridges/proxies, runtime switching, or server API routes.
- [update-changelog](references/update-changelog/guide.md): Use only when the maintainer explicitly asks to update the changelog — then write `changelog/unreleased.md` (main app and VS Code extension) summarizing changes since the latest git tag.
- [writing-for-agents](references/writing-for-agents/guide.md): Writing documents for agents. Use when creating or editing skills, AGENTS.md, agent definitions, or docs agents reach through instructions or context pointers, and when auditing them.
