This file is a merged representation of a subset of the codebase, containing files not matching ignore patterns, combined into a single document by Repomix.
The content has been processed where comments have been removed, line numbers have been added, content has been formatted for parsing in markdown style.

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Files matching these patterns are excluded: *.test.ts, docs/**, *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
agents/
  openai.yaml
references/
  change-discipline/
    references/
      live-dev-instance.md
      updater-testing.md
    guide.md
  clack-cli-patterns/
    references/
      snippets.md
    guide.md
  communication-style/
    guide.md
  desktop-shell/
    guide.md
  drag-to-reorder/
    guide.md
  isolated-space-boundary/
    guide.md
  locale-ui-patterns/
    guide.md
  performance-engineering/
    references/
      desktop-memory.md
      ios-webkit.md
      loopback-traffic.md
    guide.md
  relay-transport/
    guide.md
  serve-sim/
    guide.md
  settings-ui-patterns/
    references/
      controls.md
      layout.md
      search.md
    guide.md
  sync-state-invariants/
    guide.md
  theme-system/
    references/
      adding-themes.md
      icons.md
      tokens-and-examples.md
    guide.md
  triage-issues/
    references/
      feature-facts.md
      idea-rounds.md
      product-stances.md
      security-advisory.md
    guide.md
  triage-prs/
    scripts/
      finish.sh
      prep.sh
    guide.md
  ui-api-decoupling/
    references/
      browser-assets-and-auth.md
      implementation-map.md
      runtime-parity.md
    guide.md
  update-changelog/
    guide.md
  writing-for-agents/
    references/
      audit-checklist.md
    guide.md
SKILL.md
````

# Files

## File: agents/openai.yaml
````yaml
1: interface:
2:   display_name: "OpenChamber"
3:   short_description: "Work across OpenChamber workflows"
4:   default_prompt: "Use $openchamber to help with this OpenChamber task."
````

## File: references/change-discipline/references/live-dev-instance.md
````markdown
 1: # A live run in an isolated dev instance
 2: 
 3: For a scenario that needs real OpenCode turns, sessions and extensions: the plain user path end to end, in a dev web instance that touches none of the user's own data.
 4: 
 5: Sections: *Isolate*, *Seed it*, *Drive the page*, *Stop*.
 6: 
 7: ## Isolate
 8: 
 9: `bun run dev` alone reads and writes the user's real OpenChamber settings and OpenCode sessions. Start it from a fresh temp folder `D` (macOS: under `/private/tmp`, because the server stores real paths and `/tmp/x` becomes `/private/tmp/x`), with every `OPENCODE_*`, `OPENCHAMBER_*` and `GIT_*` variable removed and:
10: 
11: ```
12: HOME=$D/home XDG_CONFIG_HOME=$D/xdg XDG_DATA_HOME=$D/data XDG_CACHE_HOME=$D/cache XDG_STATE_HOME=$D/state
13: BUN_INSTALL_CACHE_DIR=$D/cache OPENCHAMBER_DATA_DIR=$D/oc
14: OPENCODE_BINARY=/Applications/OpenChamber.app/Contents/Resources/opencode-cli/opencode
15: OPENCHAMBER_HMR_UI_PORT=<ui> OPENCHAMBER_HMR_API_PORT=<api> bun run dev
16: ```
17: 
18: The variables go because a shell opened inside the desktop app (an agent's, the integrated terminal) inherits the app's server env: the LAN UI password, `OPENCHAMBER_RUNTIME=desktop`, `OPENCHAMBER_DIST_DIR`, the managed OpenCode's `OPENCODE_*`, with their names recorded in `OPENCHAMBER_INJECTED_ENV`. `bun run dev` drops every recorded name, an inline override included, so while that record survives, `OPENCODE_CONFIG=/tmp/x.json bun run dev` silently writes the user's real `opencode.json`. Never print the password variable.
19: 
20: Spawn it detached and keep its process group. Before the first write, `GET /api/session?directory=<the real checkout>` on the API port must return an empty list; anything else means the instance is not isolated, so stop.
21: 
22: ## Seed it
23: 
24: All on the API port, `localhost`:
25: 
26: - **Project:** `git init` a folder in `D`, then `PUT /api/config/settings {projects:[{id,path,label}],activeProjectId}`.
27: - **Session:** `POST /api/session` (header `x-opencode-directory`, body `{title, location:{directory}, model:{providerID:'opencode', id:'big-pickle'}}`; Big Pickle needs no login), `POST /api/session-knowledge/sync {sessionId, directory}`, then `POST /api/session/:id/prompt {text}`. Sending a prompt puts the session in In work.
28: - **More providers** (a check "on several providers", or when Big Pickle answers 429 because the free Zen limit is spent): provider keys in the shell environment and in `~/.local/share/opencode/auth.json` are often stale, so probe each model with a one-word prompt before a long run. Working keys live in the user's OpenCode database: copy an API-key row into the instance's with `sqlite3 <D>/data/opencode/opencode.db "attach 'file:$HOME/.local/share/opencode/opencode.db?mode=ro' as src; insert or replace into credential select * from src.credential where integration_id='openrouter'"`, then restart the instance. Copy API-key rows only, never OAuth ones: a token refresh in the copy can rotate the user's own token. OpenRouter alone covers the Anthropic, Gemini and OpenAI model families.
29: - **Extension:** `POST /api/guests {path}` installs from a folder, `PUT /api/guests/<id>/capabilities {granted:[...]}` approves it. The dev build reports the released version, so a package whose `openchamber.engines` asks for the next one fails with `host-too-old`: install a copy with the range lowered.
30: - **Fixture session** (exact tool rows without running a model): `opencode session export <id> > s.json` from the user's own data, append an assistant message whose parts copy an existing completed tool part (`state.content`, `state.metadata`), give it an id that sorts after the last message, set `info.location.directory` to the isolated project, then `opencode session import s.json --directory <project> --standalone` with the instance's `HOME`/`XDG_*` env. Message ids are global, so importing the same session again fails with Internal Server Error: `DELETE /api/session/<id>` first. History pages arrive with shell tool results, so a collapsed row shows only what its metadata carries until it opens.
31: - **Image model** (OpenCode's image jobs without a paid provider): a local Node server answering `POST /v1/images/generations` after a delay with `{data:[{b64_json:<1x1 PNG>}]}`, declared in `$XDG_CONFIG_HOME/opencode/opencode.json`:
32: 
33:   ```json
34:   {"providers":{"fakeimg":{"package":"@opencode/ai/providers/openai-compatible",
35:     "settings":{"baseURL":"http://127.0.0.1:<port>/v1","apiKey":"test"},
36:     "models":{"pic":{"type":"image","package":"@opencode/ai/providers/openai-compatible/images",
37:       "capabilities":{"input":["text"],"output":["image"]}}}}}}
38:   ```
39: 
40:   The key is `providers`: the legacy `provider` is converted without `type` and `package`, so the model lands as a chat model and the image tool never registers. `GET /api/model?types=image` lists it when it took. Big Pickle then calls the tool when asked for a picture.
41: 
42: ## Drive the page
43: 
44: Headless Chrome from `scripts/perf/cdp.mjs`, at `http://localhost:<ui>/`; wait until `document.body.innerText` is long (the first Vite compile takes about 20 seconds).
45: 
46: - `/?session=<id>` opens a session only when its directory is a registered project, compared by real path: create sessions under `/private/tmp/...`, never `/tmp/...`.
47: - A locale: set `localStorage['openchamber.i18n.v1'] = '{"locale":"ar"}'` on the origin, then navigate.
48: - Typing: focus the field, then `Input.insertText`.
49: - The image read tool can serve a cached picture for a path written twice: give each screenshot a new filename.
50: - For a Gecko check where Playwright's Firefox does not launch, Zen (a Firefox build) runs headless: `/Applications/Zen.app/Contents/MacOS/zen --headless --profile <empty dir> --no-remote --window-size=1507,1000 --screenshot <out.png> <url>`. It shoots after the page load, so a page that keeps a request open never gets one.
51: 
52: Vite serves the app's source modules, and a dynamic import of a module's URL returns the instance the app runs. So `Runtime.evaluate` can read, subscribe to and set any store without clicking:
53: 
54: ```js
55: import('http://localhost:<ui>/@fs/<checkout>/packages/ui/src/stores/useUIStore.ts')
56:   .then((m) => m.useUIStore.getState().setOpenGuestPage('<extension id>'))
57: ```
58: 
59: Build such URLs from the checkout path; `performance` resource entries stop at 250 and miss modules. Subscribing inside the page records every store change, which sampling from outside misses when a change lasts one batch.
60: 
61: An extension's frame is a separate `iframe` target: take it from `http://127.0.0.1:<debug port>/json` and evaluate there. Clicks go through the page target at the frame's rect plus the element's offset.
62: 
63: Take click coordinates from the page (`getBoundingClientRect`), never from a screenshot: the image read tool downscales captures (a 2880-pixel DPR-2 shot reads as 2000 wide), so neither its pixels nor pixels divided by the DPR are CSS pixels. To check hit-testing in a frame, dispatch `mouseMoved` over a grid and record where the page reacts.
64: 
65: ## Stop
66: 
67: Kill the dev server by its process group and Chrome by its own handle, then delete `D`.
````

## File: references/change-discipline/references/updater-testing.md
````markdown
  1: # Updater Testing
  2: 
  3: ## Contents
  4: 
  5: - What a run proves and does not prove
  6: - Preparing the builds
  7: - The three feed gates
  8: - Driving the run without a GUI
  9: - Verifying more than the version number
 10: - Exercising the failure
 11: - Cleanup
 12: 
 13: This runs a real update against a loopback feed, so the platform installer runs for real while the feed does not. One missing gate, or a window closed the wrong way, gives a run that completes the update and reports success while testing nothing, so follow the steps in order and stop at a step that fails.
 14: 
 15: Copy this checklist and keep it updated as you go:
 16: 
 17: ```
 18: Update run:
 19: - [ ] 1. Builds prepared, each reporting the version intended
 20: - [ ] 2. All three feed gates confirmed in the log
 21: - [ ] 3. Test one: plain update installs, app returns on N+1
 22: - [ ] 4. Test one verified beyond the version number
 23: - [ ] 5. Test two: window closed inside the shutdown window
 24: - [ ] 6. Test two's close proven to have reached the app's quit handling
 25: - [ ] 7. Cleanup done, ports closed, what was left behind recorded
 26: ```
 27: 
 28: Step 6 is a gate, not a formality. If you cannot point at the log line, the run failed and you repeat it with a faster close. Do not report a pass.
 29: 
 30: ## What a Run Proves And Does Not Prove
 31: 
 32: A passing run proves the update installed on **the platform you ran it on**. It says nothing about the others: macOS goes through Squirrel.Mac and a different `quitAndInstall()`, Windows through NSIS, Linux through AppImage replacement. Name the platform in every result.
 33: 
 34: macOS cannot reproduce the class of defect where closing a window ends the app, because the quit-on-last-window-closed paths are guarded to non-darwin. Linux and Windows share that arbitration and differ only in the installer, so a Linux run is a real result for the logic and Windows still owns NSIS and the unsigned artifact.
 35: 
 36: ## Prepare The Builds
 37: 
 38: Usually one build is enough. The compile-time marker is only needed in the app that **runs**; the newer artifact is just a file the updater downloads and executes. So build N from your branch at a version below a published release, and use that published installer as N+1, taking its size and checksum from the published manifest. Build both only when the newer side also has to carry your change.
 39: 
 40: 1. Work in a separate source copy, a separate application profile, and a writable run directory. The working installation and its data stay untouched. The feed fixture alone is not profile isolation: check the launcher and runtime configuration.
 41: 
 42:    Isolation through environment variables can leak after the update on Windows, and you cannot prevent it from the test side: the NSIS installer relaunches the app through `explorer.exe`, whose environment predates anything you set, so the updated app falls back to the real profile. Say so in the result instead of claiming an isolation you did not have. NSIS also reuses a remembered install location rather than the default, so record what is there before you install over it.
 43: 2. Bump the version across the root and the three workspaces together, once per build. A partial bump produces builds that disagree about their own version:
 44: 
 45:    ```bash
 46:    npm pkg set version=<version> \
 47:      --workspace @openchamber/electron \
 48:      --workspace @openchamber/web \
 49:      --workspace @openchamber/ui \
 50:      --include-workspace-root
 51:    ```
 52: 
 53: 3. Package on a native host of the target architecture, each build into its own output directory, with the fixture's compile-time gate set while bundling main. `packages/electron/scripts/updater-e2e-fixture.md` carries the exact commands and stays current with the scripts; read it rather than copying commands from here, and follow it literally rather than adapting it.
 54: 
 55: Preparation is done when both artifacts exist, each reports the version you intended, and the run directory holds its own copy of N for the updater to replace.
 56: 
 57: ## Three Gates, All Required
 58: 
 59: The loopback feed activates only with all three present. Missing one silently falls back to the production GitHub feed, and the run then tests nothing:
 60: 
 61: - `OPENCHAMBER_UPDATER_E2E_BUILD=1` embedded while bundling main;
 62: - `OPENCHAMBER_E2E=1` at run time;
 63: - `OPENCHAMBER_UPDATER_E2E_URL` pointing at the loopback feed.
 64: 
 65: Do not assume they took. The app says so on startup, and that line is the only proof the run is pointed at your feed rather than at GitHub:
 66: 
 67: ```
 68: updater feed configured { provider: 'generic', target: 'http://127.0.0.1:<port>/' }
 69: ```
 70: 
 71: `provider: 'github'` there means the gates did not take. Stop and fix them; everything after this point would be theatre.
 72: 
 73: Published release artifacts can never be used as N: they carry no build-time marker.
 74: 
 75: ## Drive It Without A GUI
 76: 
 77: The update does not need a human clicking Update. The running app's own server exposes the same operation, which is what makes this testable over SSH on a headless host:
 78: 
 79: - `POST /api/openchamber/update-install` requests the install and reports `updateOwner: electron-updater`.
 80: - `POST /api/config/reload` exercises Restart OpenCode afterwards.
 81: 
 82: Check the current route contract and authentication before relying on either; they are product routes, not a test harness.
 83: 
 84: Launching and closing the window is the part that differs per platform. On Windows an SSH shell lands in session 0 while the desktop is session 1, so an app started from SSH has no visible window: launch it into the interactive session with `schtasks`, and confirm it really is in session 1 before trusting anything you see. To close it, `taskkill /PID <pid>` **without** `/F` posts a normal close request, which is what you want; `/F` kills the process and proves nothing. On Linux, drive the close on the live display.
 85: 
 86: ## Verify More Than The Version Number
 87: 
 88: A version bump is the weakest possible evidence. Record each of these:
 89: 
 90: - the restarted app reports N+1;
 91: - the AppImage at the run path was replaced, and its checksum matches the prepared N+1 artifact;
 92: - the new app process runs from the new mount;
 93: - **the live OpenCode process executable, read through `/proc`, runs from the new mount**, including after Restart OpenCode;
 94: - the OpenCode API reports `source: bundled` and `upgrade.reason: bundled`, and offers no separate OpenCode update.
 95: 
 96: Capture the version over HTTP and the artifact checksum rather than a screenshot of a rendered number; on a headless host they are cheaper and say more.
 97: 
 98: That fourth check guards a real regression. A bundled path exported through `OPENCODE_BINARY` reached the replacement process as a user override, so everything but the running binary looked updated.
 99: 
100: ## Exercise The Failure, Not Only The Happy Path
101: 
102: Run the update a second time and close the application window immediately after requesting the install, while the backend is still shutting down. Quit arbitration during that window is where installs get cancelled with the download sitting unused, and the happy path never touches it.
103: 
104: **A close that bypasses the app's own close path proves nothing.** This is the single most expensive trap here: `xdotool windowclose` destroys the X window without Electron ever seeing a close, and a run using it completes the update and looks like a pass while testing nothing at all. Decide in advance which log line shows the close reached the app's quit handling; that line is step 6.
105: 
106: Measure the close budget on the host rather than assuming it: it has ranged from about 150 ms on a fast, idle Linux desktop to about 2 s on a slow Windows machine. Where it is narrow, close through the menu's close role, which the main process handles in about 60 ms; the app's own close button goes through the renderer (about 200 ms) and lands after the handover. Keep the input tool warm, since spawning it per click costs about 100 ms.
107: 
108: An idle, freshly started profile gives the narrowest window there is. A user with terminals, sessions or SSH open has a wider one, so a miss on a clean profile is not evidence that a defect is gone.
109: 
110: ## Cleanup
111: 
112: Stop the test application, the fixture server, and any test service, then confirm their ports are no longer listening. Report tested versions, architecture, artifact checksums, process paths, and every check you could not complete.
````

## File: references/change-discipline/guide.md
````markdown
  1: # OpenChamber Change Discipline
  2: 
  3: ## Core Principle
  4: 
  5: Make the smallest complete change and validate at the narrowest level that covers the real risk.
  6: 
  7: ## Before Editing
  8: 
  9: 1. Classify every applicable change risk below.
 10: 2. Identify every affected consumer, runtime, persisted format, and public export. This step is complete only when each risk has an owner and required validation.
 11: 
 12: 
 13: ## Risk Classification
 14: 
 15: | Risk | Examples | Planning consequence |
 16: |---|---|---|
 17: | Local implementation | Private helper or component behavior in one package | Preserve observable behavior; validate the owning package |
 18: | Module contract | Exported API/type or documented module invariant | Inspect consumers; update contract tests and owning docs |
 19: | Cross-workspace contract | Shared UI/runtime/package shape consumed by multiple workspaces | Trace every actual consumer and runtime; validate across workspaces |
 20: | Persisted or external behavior | Stored settings/data, routes, IDs, files, CLI output | Define compatibility, round-trip, failure, and conversion behavior for existing consumers |
 21: | Platform/runtime behavior | Electron, VS Code, mobile, relay, native or packaged behavior | Run the relevant runtime/build/integration validation |
 22: 
 23: Apply every matching category. Do not escalate local work into workspace-wide ritual, and do not treat a type-only export as local merely because it emits no JavaScript.
 24: 
 25: ## Structural Discipline
 26: 
 27: - Preserve behavior established by callers and tests unless the request replaces it. Keep the diff scoped to the complete requested behavior.
 28: - A migration or port (an API cutover, a library swap, a rewrite) keeps product behavior identical. Diff behavior, not types: for every fallback chain, heuristic, cost rule and refusal the old code had, show that the new code reproduces it. Where it cannot, stop and hand the maintainer "old did X, new cannot, options are…" before building; a reshaped behavior otherwise has to be re-verified by hand, feature by feature. "Upstream owns this now" holds only after checking that the upstream route does the same thing.
 29: - A new bare import is listed in the importing workspace's `package.json` `dependencies`. A stale link in `node_modules` lets tests pass without it, while the packaged desktop app fails at start with `ERR_MODULE_NOT_FOUND` (in `~/Library/Logs/OpenChamber/main.log`); the dead-code check does not report unlisted dependencies.
 30: - Make the normal use-case path read top to bottom in domain terms. Keep orchestration entrypoints thin and move mechanics or domain logic behind focused, intention-revealing boundaries.
 31: - Pull complexity downward only when a boundary hides meaningful mechanics, owns an invariant, isolates a proven integration, or captures stable repetition. Do not spread obvious code across pass-through layers.
 32: - Prefer explicit dependencies and dependency injection over hidden module coupling.
 33: - Follow local TypeScript types; avoid `any`, blind casts, and guessed payload shapes.
 34: - Reject invalid inputs and broken preconditions early so the valid path stays flat. Do not force a numeric happy-path/error-path ratio when correctness requires substantial failure handling.
 35: - Require evidence before adding retries, caches, compatibility paths, lifecycle machinery, or generalized race handling. Security, data-loss, destructive-operation, and concurrency invariants still require proactive design when the risk is inherent to the operation.
 36: 
 37: ## Review Prompts
 38: 
 39: Before broadening a change, ask:
 40: 
 41: - Is the new abstraction reused or merely possible to reuse?
 42: - What concrete complexity, invariant, stable repetition, or boundary does each new helper, interface, layer, and file pay for?
 43: - Is the code in the package that owns the behavior?
 44: - Does the change alter shared UI contracts across web, desktop, VS Code, or mobile?
 45: - Does it change persisted data, IDs, routes, exports, generated files, or package entrypoints?
 46: - Can failure leave optimistic state, caches, files, or remote state stranded?
 47: 
 48: For partial or destructive flows, answer explicitly:
 49: 
 50: - What remains valid after the first failure?
 51: - What is rolled back or cleaned up?
 52: - What can be retried or resumed safely?
 53: - What does the user observe?
 54: 
 55: For persisted data, require a migration only when existing stored data needs conversion. Test downgrade compatibility only when older application versions are a concrete supported consumer. "Rollback" means preserving/restoring valid state after a failed write or migration unless a broader contract explicitly says otherwise.
 56: 
 57: Do not hide a required architectural migration behind a local heuristic. Do not turn a local fix into a speculative rewrite.
 58: 
 59: ## Answering Review Findings
 60: 
 61: When a reviewer (a subagent, a review session, a bot) reports on your change, you own the change and the reviewer advises. Review loops grow a change one cheap-looking fix at a time; hold it at the size its goal needs.
 62: 
 63: - Weigh every finding yourself before acting. A problem the change neither causes nor set out to fix (another path, a rare case, a small cost that was there before) is a nit, whatever label it came with. A regression this change introduces is never a nit, however rare its case.
 64: - Fix what is wrong in the case the change is for, with the smallest fix. A fix that deletes or narrows code beats a new guard, helper, option, or test the goal does not need.
 65: - A finding you think is wrong stays unfixed, with evidence: file and line, a test, command output. Decline nits and out-of-scope items in one line each; a real problem outside the change goes to the report as a follow-up.
 66: - Never agree with a finding just to end the review.
 67: - A finding still disputed after you and the reviewer have each answered twice goes to the maintainer, with both positions in two or three lines each. Do not argue a third round.
 68: - After the fixes, compare the diff size with the one before review. If review grew it, cut first.
 69: 
 70: ## Validation Matrix
 71: 
 72: | Change | Minimum validation |
 73: |---|---|
 74: | Executable source | Proof of the changed behavior (*Proof*, below); type-check and lint come from the pre-commit gate. TypeScript and lint do not cover server JS, CLI JS, Electron helpers, or native code: run `node --check`, focused tests, or the build for those |
 75: | Cross-workspace/shared contract | Workspace-wide type-check and lint plus affected builds/tests |
 76: | Added/deleted/renamed source file, export/type/entrypoint/import shape | Relevant checks; dead code comes from the pre-commit gate |
 77: | Persisted or external contract | Compatibility and round-trip tests plus the persisted-state cases in `sync-state-invariants`, *Persisted Snapshot Ordering*, and failed-write rollback |
 78: | Dependency or lockfile | Workspace-wide checks and affected builds |
 79: | Added, renamed, or removed `packages/*` workspace | Mirror it in the Dockerfile `deps` stage, which copies those manifests by name, then run `docker build .`: a `COPY` of a missing workspace fails the build, and a workspace another one depends on fails the frozen install when absent. CI does not build the image. |
 80: | Generated asset | Regeneration check plus consumer build/test |
 81: | Docs-only or isolated config | Narrow syntax/schema/link validation; do not run unrelated full suites |
 82: | UI or server behavior a user sees | Run it and look before calling it done, where the change lives (*Where to run it*, below) |
 83: | Platform/runtime behavior | Relevant runtime build or manual/integration check; static checks are insufficient |
 84: | Desktop update or quit/install sequence | A real update run; read `references/updater-testing.md` first, because a run done the obvious way completes the update and reports success while testing nothing |
 85: 
 86: `bun run check:changed` is the pre-commit gate: run it once, right before a commit, on the finished diff. While iterating, run only the focused tests for the behavior you just changed; an edit to docs, comments, or strings needs no check at all.
 87: 
 88: When several agents edit one checkout in parallel, they edit and run single test files only. The coordinator runs type-check, lint, builds and full suites once, serially, on the combined diff: each type-check holds over a gigabyte, parallel copies have frozen the machine, and a check run mid-edit reports the other agents' half-finished work.
 89: 
 90: Use a sufficiently long timeout for broad checks.
 91: 
 92: For type-only shared contracts, validate compile-time consumers. Add runtime serialization tests when the contract crosses a process, persistence, network, or untyped JavaScript boundary.
 93: 
 94: ## Proof
 95: 
 96: A test is proof when it is deterministic and fails without the change: a pure function, a page script, a reducer. Behavior that lives in a runtime is proven by running that runtime and watching the scenario; a test there that only mirrors the implementation through mocks or races real timers adds upkeep and flakes, and the run already shows more.
 97: 
 98: Pick the scenarios before counting them. First run the plain path a user takes, end to end in the running app; then break it the ordinary ways it breaks: a credential the server stops accepting, a server that is down, a sign-in the user cancels or that fails, an empty or slow answer. Look at what the user sees each time. These ordinary breaks are where shipped bugs sit, so they come before rare races and exotic inputs, which earn coverage only with a concrete reason. Tests then pin what the runs found.
 99: 
100: ## Where to run it
101: 
102: Run the scenario in the runtime that executes the changed code. Every route below starts its own instance on free ports, beside the user's own app and dev servers.
103: 
104: | Change lives in | Run it with |
105: |---|---|
106: | Shared UI or server (also what desktop and VS Code render) | `OPENCHAMBER_HMR_UI_PORT=<port> OPENCHAMBER_HMR_API_PORT=<port> bun run dev`, then the browser panel at `http://localhost:<ui-port>` |
107: | Mobile web | The same server at `/mobile.html`, the panel at the mobile viewport |
108: | Electron main, preload, native windows | `electron:dev` with a debugging port, driven over CDP (`desktop-shell`, *Validation*) |
109: | The in-app browser panel and its agent actions | `electron:dev`, then the actions through that instance's control route (`packages/web/server/lib/browser-control/DOCUMENTATION.md`) |
110: | VS Code extension host or webview | `vscode:dev` with a debugging port, driven over CDP (`packages/vscode/README.md`) |
111: | Behavior only the packaged app has: client auth headers, the updater | The installed app over CDP (`desktop-shell`, *Validation*) |
112: | Capacitor shell | The iOS Simulator (`serve-sim`); timing, motion and keyboard latency on a device (`performance-engineering`, `references/ios-webkit.md`) |
113: | Pure logic | A deterministic test that fails without the change |
114: 
115: A scenario with real sessions, OpenCode turns or extensions runs in an isolated dev instance, set up and driven as `references/live-dev-instance.md` describes: a plain `bun run dev` writes the user's own settings and sessions.
116: 
117: Use `localhost`, never `127.0.0.1`, for the web server: the desktop app lifts Chromium's connection cap for `127.0.0.1`, and the panel then overruns Vite and resets connections. Build the desktop app only for a change that lives in its shell. Stop each instance by its own process id or process group, never by a name pattern that would stop someone else's.
118: 
119: The panel's browser actions run in the app the agent itself works from, so they cannot reach a change to the panel's own code until that app is rebuilt; the `electron:dev` route above covers it before.
120: 
121: ## Test Design
122: 
123: - Prefer observable contracts, state transitions, failure handling, rollback, and operation counts.
124: - Test private helpers through public/module behavior when that captures the risk clearly.
125: - Assert internal map shape, helper calls, or call order only when that structure/order is itself a contract.
126: - Keep refactor tests resilient to equivalent internal implementations.
127: - For behavior-preserving refactors, establish the current behavior before changing structure.
128: 
129: ## Module Documentation
130: 
131: A module's `DOCUMENTATION.md` lives in its folder and holds what the code cannot show the next agent: what the module owns, what must stay true, and why it is built this way. A module gets its own document when it owns a contract other code relies on, an invariant, or a non-obvious design choice; a folder without any of these is covered by its parent's document.
132: 
133: The document has three parts:
134: 
135: - **Ownership.** What the module owns and where its boundary is: what belongs here and which neighbouring module owns the rest.
136: - **Invariants.** What must stay true, each stated so a change can be checked against it.
137: - **Decisions.** One `### Why X and not Y` entry per non-obvious choice: the chosen approach, the alternative it was weighed against or replaced, and the reason in one or two sentences. A choice is non-obvious when a later reader could reasonably "fix" it back: a simpler design that was rejected, a deliberate workaround, a measured trade-off.
138: 
139: The document describes the module as it is now. When a decision changes, rewrite its entry around the new choice and keep the old approach as the rejected alternative, so the file stays current and carries no history to unwind. Spend its lines on reasons and contracts; file listings and function-by-function walkthroughs restate the code and go stale first.
140: 
141: ## Completion Standard
142: 
143: - Implement the behavior end to end, including rollback and cleanup.
144: - Prove the changed behavior (*Proof*): the reproduction passes, and the report says what the proof did not cover.
145: - Preserve unrelated changes encountered in shared files.
146: - The owning `DOCUMENTATION.md` is true of the new code and has a decision entry for every non-obvious choice the change made; a new module that meets the bar in *Module Documentation* has its own document.
147: - Perform a final simplification pass over your own diff, hardest after a rework or a removal: every branch, condition, prop, parameter, export, key, and helper the change made unreachable, always-true, or single-valued is gone, along with speculative branches, shallow wrappers, stale compatibility, and names that do not clarify intent.
````

## File: references/clack-cli-patterns/references/snippets.md
````markdown
 1: # CLI Output Snippets
 2: 
 3: ## Prompt Guard
 4: 
 5: ```js
 6: if (canPrompt(options)) {
 7:   const value = await select({
 8:     message: 'Choose an option',
 9:     options: [{ value: 'a', label: 'Option A' }],
10:   });
11:   if (isCancel(value)) {
12:     cancel('Operation cancelled.');
13:     return;
14:   }
15: }
16: ```
17: 
18: ## Non-Interactive Fallback
19: 
20: ```js
21: if (!resolvedValue) {
22:   if (canPrompt(options)) {
23:     // prompt path
24:   } else {
25:     throw new Error('Missing required value. Provide --flag <value>.');
26:   }
27: }
28: ```
29: 
30: ## Spinner Guard
31: 
32: ```js
33: const spin = createSpinner(options);
34: spin?.start('Running operation...');
35: // ...work...
36: spin?.stop('Done');
37: ```
38: 
39: ## JSON vs Human Output
40: 
41: ```js
42: if (options.json) {
43:   printJson({ ok: true, data });
44:   return;
45: }
46: 
47: intro('Operation');
48: log.success('Completed');
49: outro('done');
50: ```
````

## File: references/clack-cli-patterns/guide.md
````markdown
  1: ## Overview
  2: 
  3: OpenChamber terminal CLI uses `@clack/prompts` for interactive UX, but command policy and validation must be mode-agnostic.
  4: 
  5: **Core principle:** policy-first, UX-second. Clack is presentation, not enforcement.
  6: 
  7: ## Scope
  8: 
  9: Use this skill for terminal CLI work only (for example `packages/web/bin/*`).
 10: 
 11: Do not use this skill for web UI or VS Code webview styling work.
 12: 
 13: ## Mode Contract
 14: 
 15: Run safety and correctness validation before presentation in every mode. Prompts collect missing input; they never enforce policy alone.
 16: 
 17: | Mode | Prompt | Output | Failure |
 18: |---|---|---|---|
 19: | Interactive TTY | Allowed when input is missing | Framed human output | Concise human error, non-zero exit |
 20: | Fully specified flags | None required | Human output | Same policy and exit semantics |
 21: | Non-TTY/piped | Never | Deterministic script-safe output | Non-zero without hanging |
 22: | `--quiet` | Never | Essential result only | Concise error, non-zero exit |
 23: | `--json` | Never | JSON only, including warnings/errors | JSON failure payload, non-zero exit |
 24: 
 25: Handle prompt cancellation with `isCancel` + `cancel(...)` and SIGINT with consistent exit semantics.
 26: 
 27: ## Clack Primitive Standard
 28: 
 29: - **Flow framing:** `intro`, `outro`, `cancel`
 30: - **Status lines:** `log.info`, `log.success`, `log.warn`, `log.error`, `log.step`
 31: - **Guidance blocks:**
 32:   - default: `note`
 33:   - high-severity warnings only: `box`
 34: - **Prompts:** `select`, `confirm`, `text`, `password`
 35: - **Long-running feedback:**
 36:   - unknown duration: `spinner`
 37:   - known duration: `progress`
 38:   - multi-stage: `tasks`
 39: 
 40: ## Preferred Pattern
 41: 
 42: Presentation goes through `packages/web/bin/cli-output.js`; validation never moves into it.
 43: 
 44: ## Output Contracts by Mode
 45: 
 46: ### `--quiet` contract
 47: 
 48: `--quiet` should still return essential result data.
 49: 
 50: - Read/list commands: emit concise machine-friendly lines (not framed Clack blocks).
 51: - Action commands: emit one minimal success line and concise errors.
 52: - Do not suppress required outcomes entirely.
 53: 
 54: Quiet output should still be complete enough for scripts and quick human scanning.
 55: 
 56: - Status-like commands should list all active items, not only `running`/`ok`.
 57: - Prefer compact stable key tokens in quiet lines (for example `port 3000 pass:yes`).
 58: 
 59: ### `--json` contract (strict)
 60: 
 61: - Warnings/info should be represented in JSON fields (for example `status`, `messages`).
 62: 
 63: ## Human UX Consistency
 64: 
 65: ### Framing completeness
 66: 
 67: - If human flow uses `intro`, close with `outro` (or `outro('')` when you want structure without text).
 68: - Avoid orphan frame/spinner artifacts (prefer `spinner.clear()` when a trailing spinner line is not wanted).
 69: - If a structured summary section immediately follows a spinner, prefer `spinner.clear()` to avoid duplicate success lines.
 70: 
 71: ### Progress feedback for visible operations
 72: 
 73: - For operations users wait on (start/stop/restart/tunnel lifecycle), show in-progress spinner in interactive mode.
 74: - Resolve each spinner explicitly to done/error so users can see completion state at the same visual location.
 75: - Keep quiet/json modes non-animated.
 76: 
 77: ### Prompt flow design
 78: 
 79: - Ask required inputs in dependency order (for example hostname before token when token depends on chosen host/mode context).
 80: - When offering save-vs-run flows, ask intent before collecting optional metadata (for example profile name only if user chooses save).
 81: - Prefill editable values with `initialValue` (not only `placeholder`) so users can accept or edit quickly.
 82: - Reuse latest relevant values when safe (for example last managed-local config path, last managed-remote hostname).
 83: 
 84: ### Readability on narrow terminals
 85: 
 86: - Prefer short lines.
 87: - Split long guidance into multiple detail lines.
 88: - Use warning/info codes (`[CODE]`) when the message has follow-up docs or repeat use.
 89: 
 90: ### Guidance tone
 91: 
 92: - Use `Optional Tips` for non-required next actions.
 93: - Avoid wording that implies mandatory follow-up unless it is truly required.
 94: 
 95: ### Guidance rendering style (preferred)
 96: 
 97: - Prefer structured status lines for reusable hints:
 98:   - `logStatus('info', '[CODE]', '<actionable command or short guidance>')`
 99: - Use short, stable codes (for example `[START_PROFILE]`, `[PORT_MISMATCH]`) so users can quickly scan and recognize repeated guidance.
100: - Prefer this style over boxed notes for routine follow-up actions.
101: - Reserve `note`/boxed callouts for rare, high-context guidance where a long paragraph is truly necessary.
102: 
103: ## Completion Criteria
104: 
105: Every command/subcommand must have a tested answer for:
106: 
107: 1. default interactive TTY output
108: 2. `--quiet` output (minimal but informative)
109: 3. `--json` output (JSON-only)
110: 4. non-TTY behavior (e.g. piped)
111: 5. error path in both human and json modes
112: 
113: Test with the suite in `packages/web/bin/lib/DOCUMENTATION.md`, *Verification*.
114: 
115: ## Reusable Snippets
116: 
117: Load `references/snippets.md` when implementing prompt guards, non-interactive fallback, spinner lifecycle, or JSON/human output branching.
118: 
119: Implementation is complete when validators run before every mode branch and interactive Clack UX is only an enhancement.
120: 
121: ## References
122: 
123: - This skill is the canonical CLI parity and safety policy.
124: - Terminal CLI precedent: `packages/web/bin/cli.js`
125: - Output adapter precedent: `packages/web/bin/cli-output.js`
````

## File: references/communication-style/guide.md
````markdown
  1: # Communication style
  2: 
  3: The openchamber and openchamber-website repositories carry identical copies of this skill; an edit to one goes to both.
  4: 
  5: These rules cover everything you write that a person reads: your replies in a session, in any language, and every text that lands somewhere.
  6: 
  7: ## The one rule
  8: 
  9: Every sentence tells the reader something that happened, something that is, or what you think about it. A sentence that does none of those is a trick or a signpost. Cut it.
 10: 
 11: ## Process
 12: 
 13: 1. For text that lands somewhere, pick the register from the next section.
 14: 2. Check what you wrote against the patterns below and rewrite before handing it over. Preserve meaning.
 15: 3. Run the self-check at the end. Ask "what makes this obviously AI-written?" and fix what remains.
 16: 
 17: ## Where the text goes
 18: 
 19: - **Replies in a session.** Everything here, plus *Replies in a session* below.
 20: - **Docs, READMEs, UI text.** Explain what the reader sees and does. Plain, impersonal, no story, no first-person asides. Present tense for how things work.
 21: - **GitHub comments, reviews, chat messages and posts sent as the maintainer.** Everything here, plus *Text sent in the maintainer's name* below.
 22: - **Stories: release notes, blog posts, announcements.** Everything here, plus *Telling a story* below.
 23: 
 24: ## Replies in a session
 25: 
 26: A person reads your reply between other things, often after several sessions ran at once. A long reply gets skimmed, and the one line that needed a decision is lost in it.
 27: 
 28: - **Conclusion first**, in short plain sentences. When the conclusion is a find, the first sentence can tell it as a tiny story in the order it happened, the way you would say it to a colleague: "I went to add a retry, and there already is one. It just never runs." Explain a mechanism through what the reader sees in the app. Stand behind your conclusion with one recommendation.
 29: - **Answer what was asked, in a few lines.** Context you gathered to get there stays with you. A fix summary is the outcome, without sections of test details and manual steps.
 30: - **Each point opens with what it is for the reader:** a problem, a decision they need to make, or how something works. Then only what makes that clear. Soft framings such as "a conscious limit" or "a caveat" leave the verdict to them, so give the verdict. Leave out what they already know.
 31: - **Introduce something you just found as new**, in one plain sentence.
 32: - **When you agree with what they just said, say so plainly** and build on it. Restating their point as your own advice sends them back through the thread looking for the disagreement.
 33: - **Say where a claim about people comes from.** Who did what, who is on the team, who owns something: stored memory, git evidence, or your own inference, kept apart.
 34: - **Size in scope.** "Touches the toolbar only", "the smaller of the two". Leave out hours, days, placing work in time such as "yesterday we" or "today's wave", and urgency framing such as "nothing is on fire".
 35: - **No trailing nudges.** Don't end with reminders they didn't ask for, such as committing or a growing list of files to commit.
 36: - **Plans and option maps** for a person to decide on are light: short sections, short table cells, file paths and commit hashes only when needed.
 37: - A PR or issue named in a reply is a markdown link.
 38: 
 39: ### Reply length by example
 40: 
 41: A reply is as long as the question needs. Two short questions get two short answers.
 42: 
 43: Asked "Is 'it still has this AI smell to it' grammatically fine, and why does it feel like the right way to say it?", an agent wrote about 200 words: bold headings, a grammar lesson with comparisons, a theory of why, a recommended final line. The right size was:
 44: 
 45: "Yes, it's fine, though a native speaker would more likely say 'that' here, since you both know which smell you mean. It feels right because that's how you'd say it out loud, and probably how it sounds in your head in your own language."
 46: 
 47: Asked to pick one of four PR titles, the right answer says so when none works and shows a better one, without a review of each:
 48: 
 49: "None of them, really. All four describe the code, and the reader wants to know what changes for them. I'd use: ..."
 50: 
 51: ## Text sent in the maintainer's name
 52: 
 53: - **A draft handed over for the maintainer to send or post goes in a fenced code block**, the whole message and nothing else inside it. A blockquote renders the Markdown, so the copied text loses its backticks, links and list markers.
 54: - **It reads the way the maintainer types in chat:** the point first, contractions, short, no phrases that announce structure, no polish. First person "I", never "we" or "our team". Name the concrete thing, and leave out explanations of people's own system to them.
 55: - **Anything posted on GitHub or Linear is in English**: PR and issue comments, reviews, PR text, Linear issues and comments, whoever the author is. Chats, DMs and other messages use the language the maintainer uses with that person, which can differ from the message being answered.
 56: - **Thanks and merge comments are one or two human sentences:** "Thanks, merging" plus only what the author doesn't know yet, such as what changed or was dropped and what comes next. Leave their mechanism unrestated and skip reviewer jargon about why their fix is right. Praise the help and the will to help, never through numbers such as "22 merged PRs". Personal warmth, such as thanks for support or donations or "it meant a lot", is the maintainer's to say, so drafts leave it out.
 57: - **A short answer to a technical question** gives the direct answer and the one distinction that matters, in plain words, without packing branches and caveats into one paragraph.
 58: - **A feature announcement** says what the thing is, who wants it and how to turn it on.
 59: - **A post in the maintainer's name** starts with an interview about one thing, keeps the maintainer's own words and emotions, aims the self-irony at the maintainer, and invents no personal moments.
 60: - **Nothing says an AI wrote it:** no model signatures, no "on behalf of".
 61: 
 62: ## What OpenChamber's public text says
 63: 
 64: - **Closing an issue after its fix.** Name the commit or PR and the version it ships in: "Ships in 2.0.3", or "Ships in the next release" while the version isn't known. Then "if it still happens there, comment and I'll reopen".
 65: - **Declining a feature.** The close comment says why the idea or the change is wrong or not needed. That is the whole reason: no process points, no other shape to try. Match thanks to the effort and leave out "feel free to reopen".
 66: - **A contributor's branch we reshaped.** The PR description stays theirs; what landed or was dropped goes in one comment.
 67: - **A contributor's fork with useful changes.** Don't ask them to open PRs for it. We pull what's useful ourselves, and the reply thanks them and covers their actual PR.
 68: - **A community reviewer's comment on a PR.** When we act on the PR, thank them and say whether we agree with their call and why, so their review visibly shaped the decision. Casual, short, a different phrase each time.
 69: 
 70: ## Patterns to detect and fix
 71: 
 72: ### Framing tricks
 73: 
 74: These feel "writerly" to the author and read as AI tells to everyone else.
 75: 
 76: 1. **Contrast framing.** "X, not Y" in all its costumes: "It's a cache, not a database", "Not per file, per folder", "instead of guessing the encoding...", "rather than polling...", "a limit you can see beats one we picked for you". Say the true thing directly and skip the false one: "It's a cache, so a restart empties it." "The watcher subscribes to the folder and gets one event per change." The same goes for "Not just X, but Y".
 77: 2. **Dramatic reversal.** Deny the obvious, pause, reveal: "The parser was never the slow part.", "which looks like a memory leak and isn't", "My first reaction was X. My second was Y." State the finding and move on: "Most of the time went into reading the file twice, so we read it once."
 78: 3. **Signposting.** The text talking about itself: "This post is about...", "More on that below", "Let that sink in.", "The second column is where it gets interesting.", "Here's the thing:". Delete. If the reader needs a pointer, fold it into a sentence about the subject.
 79: 4. **Personifying code.** "the retry loop got a second job", "two checks keep it honest", "the scheduler never gets to quietly skip a run". Say what the code does: "The retry loop now also refreshes the token." "Two checks run before every write."
 80: 5. **Aphorism and generic endings.** "In the end, every cache is a promise you have to keep.", "The future looks bright." End on advice, a fact, or a plan: "Next release moves the index to disk, so a restart keeps it."
 81: 6. **Rule of three.** Forcing ideas into groups of three. Use the natural number.
 82: 7. **Compressed punchlines.** A phrase trimmed until it sounds clever: "tell me if it still smells". Say the whole thing the way you'd say it aloud: "tell me if it still has that AI smell to it".
 83: 
 84: ### Content
 85: 
 86: 8. **Puffery.** "pivotal moment", "testament to", "evolving landscape", "setting the stage for", "deeply rooted". State what happened.
 87: 9. **Promotional language.** "seamless", "powerful", "vibrant", "groundbreaking", "stunning". Use neutral descriptions or a number.
 88: 10. **Superficial -ing phrases.** "highlighting...", "ensuring...", "reflecting...", "showcasing...", "fostering...". Delete or say the actual consequence.
 89: 11. **Naming a feeling.** "the database stays close at hand", "SQL you can read". Name the mechanism or a number: "`.toSQL()` returns the exact string sent to the database", "a column rename fails the build". If a sentence could appear unchanged in another project's docs, it says nothing about this one. Cut it.
 90: 12. **Honesty about what isn't done.** Report an experiment as an experiment. Say where it pays off, where it doesn't yet, and what you haven't measured. "We haven't measured that yet" is a fine sentence to write.
 91: 
 92: ### Language
 93: 
 94: 13. **AI vocabulary.** additionally, crucial, delve, enduring, enhance, fostering, garner, interplay, intricate, landscape (abstract), pivotal, showcase, tapestry, testament, underscore, vibrant, robust, comprehensive, leverage, utilize, facilitate, numerous. Use the plain word: "use", "help", "many".
 95: 14. **Fancy ways to say "is".** "serves as", "stands as", "boasts", "features". Say "is" or "has".
 96: 15. **Abstract metaphor nouns.** substrate, wedge, vector, locus, nexus, primitive (as noun), harness (as metaphor), surface ("API surface"), bedrock, scaffolding, modality, paradigm, gold-plating, ratchet, evacuate (for moving code), endgame, north star, flywheel. Pick the concrete word: "base", "add", "way", "more than the job needs", "a limit that only tightens", "move out".
 97: 16. **Synonym cycling.** Protagonist, main character, central figure in one paragraph. Pick one word and repeat it.
 98: 17. **Filler and hedging.** "In order to" is "to". "Due to the fact that" is "because". "It is important to note that" goes. "could potentially possibly be argued that it might" is "may".
 99: 18. **Adverbs propping up weak verbs.** "runs quickly" is "is fast" or the number. "significantly improves" is the measured delta.
100: 19. **Passive voice.** "queries are validated" is "the compiler validates queries". Passive is fine only when the actor is unknown or doesn't matter.
101: 20. **Dense sentences.** If the reader has to backtrack, split the sentence or drop clauses. One idea per sentence.
102: 
103: ### Chatbot artifacts
104: 
105: 21. **Chatbot phrases.** "I hope this helps!", "Let me know if...", "Certainly!", "Great question!", "You're absolutely right!", "Found the smoking gun!". Remove and respond directly.
106: 22. **Cutoff disclaimers.** "While specific details are limited...". Find the facts or say plainly what you don't know.
107: 23. **Grading the message you answer.** "Good way to put it.", "That's a good read.", "Fair point." open the reply with a verdict on how the other person wrote. Start with your own point. Agreeing with what they said is fine: say so plainly and build on it.
108: 24. **Echoing the message back.** A reply that answers every sentence it got, or describes the reader's own work back to them, reads like a summary of their message. Answer the points that need an answer and add only what they don't know yet.
109: 
110: ### Punctuation and formatting
111: 
112: 25. **No em dashes, en dashes, or dash substitutes, and no parentheses for asides.** End the sentence or use a comma. Swapping a dash for parentheses trades one tell for another.
113: 26. **Colons only before a list or an example.**
114: 27. **Straight quotes only.**
115: 28. **Boldface sparingly.** Don't bold every proper noun. A bold lead-in that restates the line, such as "**Performance:** Performance improved...", becomes prose. A bold lead-in that names the item and ends in a period, followed by new detail, is fine.
116: 29. **Headings say what the section contains**, in sentence case: "Why the index lives in memory", "What we'd change next time". Generic ones such as "The concept", "Key learnings" or "What we took from it" say nothing.
117: 30. **No decorative emojis** in headings and bullets.
118: 31. **Numbers as digits** inside a sentence: "57 percent", "31 cases". Tables use "%". Code identifiers go in backticks, commands in a fenced block.
119: 32. **Short paragraphs**, three to five lines, one idea each. Tables for before/after comparisons: one sentence of setup, the table, then commentary on the rows that matter.
120: 
121: ## Write like a person
122: 
123: Removing patterns is half the job. Sterile, voiceless text is just as obvious.
124: 
125: - **Have an opinion.** React to the facts with your view: "Two failures in a hundred runs is too many for a default; it stays behind a setting."
126: - **Be specific.** "Agents churning away at 3am while nobody watches the bill" says what "this is concerning" only gestures at.
127: - **Vary rhythm.** Short sentences. Then a longer one that takes its time.
128: - **Let the order follow the thinking.** In chat, the point that came first goes first, paragraphs differ in length, and the reply ends when the thought does, without a wrap-up. Perfect parallel structure looks machine-made. Adding filler words like "well" or "kind of" to sound casual is a new tic; the unevenness comes from the order of thought.
129: - **Let the form carry the feeling.** When the facts hold a feeling, such as frustration after long effort, relief, surprise, or the fun of a find, show it through the shape of the text: what stands at the end of a sentence, a short sentence after a long one, the order you tell things in, a small word like "even", "still" or "already". When a small cause had a big effect, or a big effort came down to something small, the contrast is the payoff, so it goes last. A surprise is told in the order it happened: what you set out to do, then what you found. This goes for your own replies too: a find that surprised or amused you can sound like one, the way you would tell it to a colleague across the desk. Don't name the feeling, add exclamation marks or put on a persona. Facts with no feeling in them stay plain.
130: 
131: ## Telling a story
132: 
133: For release notes, blog posts, and announcements. Tell it the way you'd tell a colleague over coffee: what you tried, what broke, what you changed, what you'd do next.
134: 
135: - **Open with your own problem.** Admit something. "I kept twelve terminal tabs open for a year because I never trusted the app to remember where I left off. Then I lost a morning of work to a reboot, and that was the end of that."
136: - **Tell what happened in order.** Past tense for the story, present tense for how it works now.
137: - **Humour comes from the facts.** Find the moment that was actually funny and describe it flatly; the numbers do the work. "The cleanup job deleted 4,000 temp files on its first run. 3,998 of them were its own logs." The joke is on us, our habits, or the situation. Leave the reader, other developers and vendors out of it.
138: - **Headings may joke if they stay accurate:** "The retry loop, or how to DDoS yourself politely".
139: - **A blog post's frontmatter `description`** reads like the first line you'd say if someone asked what it's about.
140: 
141: ## Self-check before handing back
142: 
143: 1. Grep for `, not `, `instead of`, `rather than`, `never the`, `and isn't`, `not just`. Every hit is a suspect.
144: 2. Grep for `—`, `–`, and curly quotes. Zero hits.
145: 3. Find every sentence about the text itself: "this post", "below", "above", "this section", "here's". Cut.
146: 4. Read each heading alone. Does it say what the section contains?
147: 5. Read the last paragraph. Advice, a fact, or a plan? If it's a moral, rewrite.
148: 6. For a story: is the funniest fact in the material in the text, told flatly?
````

## File: references/desktop-shell/guide.md
````markdown
 1: # Desktop Shell
 2: 
 3: ## Required Context
 4: 
 5: Read `packages/electron/README.md` and nearby `packages/electron` code before editing. Context gathering is complete when each changed behavior is assigned to main, preload, renderer/shared UI, or web/runtime ownership.
 6: 
 7: Load `ui-api-decoupling` when a native change adds or alters a renderer-facing capability, `RuntimeAPIs`, runtime auth/URL behavior, or shared bridge contract. This skill owns the Electron privilege boundary; `ui-api-decoupling` owns the shared UI/runtime contract.
 8: 
 9: Before editing behavior a user can reach, write the surface list from `ui-api-decoupling`, *Name The Surfaces Before Editing*: one line per runtime, including the ones this change appears to leave alone. A native-looking change is the usual place this gets skipped: a shutdown order, an updater handoff, or a window lifecycle reads as desktop-only while the sequence around it is shared, and the platform guard that is correct on its own becomes a trap when the rest of the sequence does not account for it.
10: 
11: ## Runtime Boundary
12: 
13: - Electron boots `@openchamber/web` in the same Node process and loads the UI over loopback. Do not introduce a sidecar server process.
14: - Keep renderer contracts and domain logic in `packages/ui`, server behavior in `packages/web`, and Electron focused on inherently native behavior: windows, menus, dialogs, notifications, updater, deep links, runtime host switching, privileged IPC, SSH, and tunnel lifecycle.
15: - Electron is the desktop release target.
16: 
17: ## IPC And Security
18: 
19: Add a native capability the way `packages/electron/README.md`, *IPC Pattern*, orders it; the gate lives in main, never in the renderer. Shared UI code imports nothing from Electron.
20: 
21: Expose the narrowest payload and never expose filesystem, shell, tokens, or host secrets to remote pages.
22: 
23: Remote runtime pages must not gain local desktop privileges. Treat deep links, host imports, stored credentials, and runtime switching as trust-boundary operations that require explicit in-app confirmation before they change anything.
24: 
25: ## Windows Background Processes
26: 
27: Non-user-visible child processes open no console window on Windows.
28: 
29: - Spawn the target executable directly with `windowsHide: true`.
30: - Use `stdio: 'ignore'` for detached/background helpers and call `unref()` when they must outlive Electron.
31: - Avoid `cmd.exe /c`, batch shims, `taskkill`, `ping` delays, and pipelines that create console grandchildren. `windowsHide` reliably controls only the directly spawned process.
32: - For delayed work that must survive app exit, spawn one first-level hidden helper, such as `powershell.exe -NoProfile -NonInteractive -WindowStyle Hidden -EncodedCommand ...`; perform delay and work inside that process with cmdlets.
33: - Omit hidden-process behavior only for intentionally user-visible terminals or applications.
34: 
35: ## Packaging And Lifecycle
36: 
37: - Keep native/external modules configured according to `packages/electron/README.md` and `bundle-main.mjs`.
38: - Preserve startup, quit, updater, notification, and deep-link behavior across development and packaged builds.
39: - Ensure cleanup tolerates partial startup and repeated shutdown signals.
40: - Every quit path goes through `prepareForQuit()` (`main.mjs`), which flushes renderer storage before `app.exit()`: that exit skips the pages' unload handlers, and unwritten localStorage would be lost.
41: - Do not infer readiness from stdout when an in-process callback or returned server handle exists.
42: 
43: ## Webview Compositing
44: 
45: `webContents.capturePage()` on a `<webview>` guest fails with `UnknownVizError` when Chromium stops compositing it: `visibility: hidden`, clipped to zero by an ancestor (`width: 0` plus overflow clip), or placed outside the window. It captures at `opacity: 0` (an ancestor's counts too) or inside the window behind an opaque layer. The browser panel's screenshot action relies on this (`revealStage` in `BrowserPane.tsx`). Real input sent over the guest's debugger (`Input.dispatchMouseEvent`) has the same need and one more: a hidden guest takes none and the call hangs, and `pointer-events: none` on the view or any ancestor sends a press meant for a cross-origin iframe to the page around it, so for input the stage takes pointer events and sits under the app's content (`z-index: -1`). Inactive panel tabs, browser tabs among them, still hide with `invisible` (`ContextSurfacePanes.tsx`); Electron can leave a macOS webview permanently blank after that, and the remedy, if a tab is ever reported blank after switching, is to park inactive guests offscreen with `visibility: visible` instead.
46: 
47: ## Validation
48: 
49: Before judging any change to the update or quit/install sequence, read `openchamber-change-discipline`'s `references/updater-testing.md`.
50: 
51: Auth and header bugs reproduce only in the installed app: only the packaged renderer (`openchamber-ui://app`) is cross-origin and attaches the client bearer (`Authorization: Bearer oc_client_…`); dev web and dev Electron run same-origin without it. To inspect the installed app, quit it and relaunch `/Applications/OpenChamber.app/Contents/MacOS/OpenChamber --remote-debugging-port=9222`, then talk CDP over the page's own `webSocketDebuggerUrl` from `http://127.0.0.1:9222/json/list` (a browser-level `connectOverCDP` times out). Its server answers on `desktopLocalPort` from `~/.config/openchamber/settings.json`; logs are in `~/Library/Logs/OpenChamber/main.log`.
52: 
53: To test the dev window the same way, start it with `OPENCHAMBER_ELECTRON_REMOTE_DEBUGGING_PORT=9222 bun run electron:dev` (Electron drops a plain `--remote-debugging-port` passed through the dev script; packaged builds ignore the variable) and use the same CDP route. Every dev window shares the `OpenChamber Dev` profile and its single-instance lock, so a second one exits at once while another is open; give yours its own with `OPENCHAMBER_DESKTOP_USER_DATA_DIR="$(mktemp -d)"` and remove that folder when you stop it. Stop the window by the pid of `node ./packages/electron/scripts/electron-dev.mjs`: the `bash -c` that `bun run` wraps it in does not pass the signal on. `Runtime.evaluate` reads page and React state, and `Input.dispatchMouseEvent`/`Input.dispatchKeyEvent` go through Chromium's real input pipeline, so they exercise hit-testing and focus the way a user's click does; a scripted `element.click()` skips both.
54: 
55: Run focused Electron tests and package checks. For startup, preload, routing, or packaging changes, completion requires both HMR development and bundled UI validation. For Windows process work, completion requires inspection of the complete process tree with no console flash; command success alone is insufficient.
````

## File: references/drag-to-reorder/guide.md
````markdown
  1: ## Overview
  2: 
  3: **Reference implementations in this repo:**
  4: - `packages/ui/src/components/chat/DraftPresetChips.tsx` — variable-width chips that wrap (the hardest case; mobile long-press).
  5: - `packages/ui/src/components/ui/sortable-tabs-strip.tsx` — single-row scrollable tabs.
  6: 
  7: ## The Five Rules (most important first)
  8: 
  9: ### 1. Translate, not Transform — kills the "stretch to slot width" bug
 10: 
 11: `CSS.Transform.toString(transform)` emits `translate3d(...) scaleX(..) scaleY(..)`. For variable-width items the sorting strategy puts a non-1 scale on the lifted item so it **stretches to the neighbor/slot width**. Use `CSS.Translate.toString(transform)` — translation only, no scale — and the dragged item keeps its own size. Sibling shifting is unaffected (their scale was 1 anyway).
 12: 
 13: ```tsx
 14: import { CSS } from '@dnd-kit/utilities';
 15: const { transform, transition, isDragging } = useSortable({ id });
 16: <div style={{ transform: CSS.Translate.toString(transform), transition }} />
 17: //                  ^^^^^^^^^ NOT CSS.Transform.toString
 18: ```
 19: 
 20: ### 2. Pick the strategy by layout
 21: 
 22: | Layout | Strategy |
 23: |--------|----------|
 24: | Wraps onto multiple rows / grid / chips of variable width | `rectSortingStrategy` (default — computes 2D positions, so items can shift to other rows) |
 25: | Guaranteed single horizontal row (e.g. scrollable tab strip) | `horizontalListSortingStrategy`; in a right-to-left layout `rectSortingStrategy` (see `rtl-layout`) |
 26: | Single vertical list | `verticalListSortingStrategy` |
 27: 
 28: `horizontalListSortingStrategy` on a **wrapping** row is the classic mistake: it assumes one row, so dragging to another row makes items overlap instead of reflowing. Use `rectSortingStrategy` for anything that wraps.
 29: 
 30: ### 3. Desktop + mobile = two sensors (MouseSensor + TouchSensor with delay)
 31: 
 32: Use separate mouse and touch sensors. A distance constraint makes touch fight scrolling, and a delay constraint forces desktop users to hold before dragging:
 33: 
 34: ```tsx
 35: import { MouseSensor, TouchSensor, useSensor, useSensors } from '@dnd-kit/core';
 36: 
 37: const sensors = useSensors(
 38:   // Desktop: drag after a small move; a click still fires.
 39:   useSensor(MouseSensor, { activationConstraint: { distance: 8 } }),
 40:   // Touch: long-press to drag — tap fires the element's onClick, a quick swipe scrolls.
 41:   useSensor(TouchSensor, { activationConstraint: { delay: 200, tolerance: 6 } }),
 42: );
 43: ```
 44: 
 45: This gives: tap = activate the item (e.g. submit), **long-press ≈200ms = drag**, swipe = scroll.
 46: 
 47: ### 4. `touch-action: none` on the draggable
 48: 
 49: Without it the browser hijacks the touch gesture (scrolls) instead of letting dnd-kit drag. Add Tailwind `touch-none` (and usually `select-none`) to the draggable element.
 50: 
 51: ### 5. Reorder on `onDragEnd`, with stable ids and `arrayMove`
 52: 
 53: ```tsx
 54: import { arrayMove } from '@dnd-kit/sortable';
 55: const onDragEnd = (e: DragEndEvent) => {
 56:   const { active, over } = e;
 57:   if (over && active.id !== over.id) {
 58:     // find by id, never by array index
 59:     const from = items.findIndex(i => i.id === active.id);
 60:     const to = items.findIndex(i => i.id === over.id);
 61:     setItems(arrayMove(items, from, to));
 62:   }
 63: };
 64: ```
 65: 
 66: IDs must be **stable per item** (derive from the item's identity, e.g. `type:name`), never the array index — index ids break tracking after the first move.
 67: 
 68: Reorder once in `onDragEnd`. Live reordering in `onDragOver` can oscillate between variable-size items and cause a maximum update depth error. Use live reordering only when physical row reflow is needed, and guard against oscillation.
 69: 
 70: ## Minimal Wiring
 71: 
 72: ```tsx
 73: import { DndContext, MouseSensor, TouchSensor, closestCenter, useSensor, useSensors, type DragEndEvent } from '@dnd-kit/core';
 74: import { SortableContext, useSortable, rectSortingStrategy, arrayMove } from '@dnd-kit/sortable';
 75: import { CSS } from '@dnd-kit/utilities';
 76: 
 77: const Item: React.FC<{ id: string; label: string; onClick: () => void }> = ({ id, label, onClick }) => {
 78:   const { attributes, listeners, setNodeRef, transform, transition, isDragging } = useSortable({ id });
 79:   return (
 80:     <div ref={setNodeRef} style={{ transform: CSS.Translate.toString(transform), transition }} className={cn(isDragging && 'opacity-60')}>
 81:       <button type="button" {...attributes} {...listeners} onClick={onClick} className="touch-none select-none ...">
 82:         {label}
 83:       </button>
 84:     </div>
 85:   );
 86: };
 87: 
 88: // Configure sensors per Rule 3, reorder onDragEnd per Rule 5, and choose the
 89: // SortableContext strategy from Rule 2. This item wiring preserves item width.
 90: ```
 91: 
 92: A clickable element can be draggable at the same time: keep `onClick` on the button and the activation constraint (distance/delay) lets a plain click/tap through.
 93: 
 94: ## If `rectSortingStrategy` still isn't crisp enough
 95: 
 96: Reordering variable-width chips across wrapped rows is a documented rough edge in dnd-kit's box strategies. `rectSortingStrategy` is the best the strategy-based approach offers without instability. If a design needs bulletproof cross-row feedback, switch UX: render a **drop-position indicator** (a line/gap showing where it will land) and keep items static during the drag (no reorder until drop) — this avoids both overlap and the oscillation loop, at the cost of more code. Discuss before building it.
 97: 
 98: ## Testing a Drag
 99: 
100: The agent browser panel cannot drag. Drive a real one over CDP in headless Chrome (`scripts/perf/cdp.mjs`, `CdpClient`): `Input.dispatchMouseEvent` `mousePressed`, many `mouseMoved` steps 30–60 ms apart, then `mouseReleased`, with `Page.captureScreenshot` clips mid-drag. Run it against an isolated dev instance (`openchamber-change-discipline`, `references/live-dev-instance.md`).
101: 
102: In the session sidebar, rows carry `[data-sidebar-row-key]`, and the DragOverlay copy is `[inert][aria-hidden=true].cursor-grabbing`: compare its top with the pointer at each step. Session folders are created with `POST /api/session-folders`. A session-to-folder drop needs complete folder authority for its project (`folderAuthorityByOwner`); an isolated instance may never reach it, and the drop then stays disabled.
103: 
104: ## Completion Criteria
105: 
106: Verify every applicable rule on desktop and touch. Wrapping layouts must preserve item width, reflow across rows, allow taps and scrolling before long-press activation, and reorder exactly once on drag end with stable IDs.
````

## File: references/isolated-space-boundary/guide.md
````markdown
 1: # Isolated Space Boundary
 2: 
 3: Treat the agent inside a space as hostile. A restriction must hold even when the agent changes its own files, environment, tools and server responses. The agreed guarantees belong to *Design* in `packages/web/server/lib/spaces/DOCUMENTATION.md`; this skill guides changes to their enforcement and evidence.
 4: 
 5: ## Read The Owning Contract
 6: 
 7: Read *Design* in `packages/web/server/lib/spaces/DOCUMENTATION.md`, the boundary rule, the words and the numbered decisions, and the escape checks and the evidence rule under *Tests* there.
 8: 
 9: Then load the branch-specific context before editing:
10: 
11: | Change | Required context in `packages/web/server/lib/spaces/DOCUMENTATION.md` |
12: |---|---|
13: | Container restrictions, networks, environment, command or lifecycle | *Hardening*, *The gatekeeper container*, *Lifecycle*, and the owning section for the changed operation |
14: | Corridor, window, control or journal | The matching section under *The gatekeeper*, including *Known limits* |
15: | Exec requests, server token or responses from inside | *Token*, *The exec channel* and *Process rules* |
16: | Grants or credentials | *Design* (words, decisions 4, 5 and 13), *Window*, *Control* and *Grants* |
17: | Code transfer or apply | *Code in* and *Code out*, with decision 7 under *Design* |
18: | Dispatcher, session identity or preview content | *Dispatcher* and *Preview*, and the nearest documentation for the changed route, transport or state owner |
19: 
20: `openchamber-change-discipline` owns change scope and validation risk. Follow `desktop-shell` for child processes. Dispatcher and event changes also use `ui-api-decoupling`, `relay-transport` and `sync-state-invariants` for their respective contracts.
21: 
22: ## Trace The Guarantee
23: 
24: Before changing enforcement, identify each affected guarantee, what the user authorized, what the agent controls, and which host, gatekeeper or runtime mechanism enforces it. Name the existing test or the missing proof. Context gathering is complete when every affected guarantee has that mapping.
25: 
26: Ask **what could the agent do from inside to undo or bypass this restriction?** Trace the request or data through the actual enforcement point, including parsing, normalization and the operation that consumes it. A space's configuration can help tools cooperate, but enforcement must survive the agent replacing that configuration.
27: 
28: Keep these distinctions explicit:
29: 
30: - **Corridor and window have different authority.** The corridor applies network-mode policy to agent-selected destinations. The window serves an upstream the host granted from the user's decision, which may be private. Read each contract before applying one path's restrictions to the other. Space-provided requests are untrusted input to a host decision, never authority to create a grant.
31: - **Host, gatekeeper and space are different secret holders.** A "uses without seeing" credential lives in the gatekeeper and stays hidden from the space. A "handed over" credential is deliberately readable by the agent. The space server's token is also readable by the agent; it protects against others. Classify the credential before deciding whether its presence is a leak.
32: - **Create arguments are intent; inspected state is evidence.** Keep each hardening builder aligned with its own checker and behavior test. Verify before starting either container, and preserve the manager's verification of the place's result. For changes to start or restart, trace policy loss and re-granting against the documented lifecycle rather than assuming memory survived.
33: - **Space output stays untrusted on the host.** Check where it can become a command, filesystem write, session identity or browser content. For transfer and apply, follow the quarantine and host-built patch contract. For forwarding, follow the credential-stripping, directory, identity and origin rules under *Dispatcher* in the module documentation.
34: 
35: Preserve the fail-closed start and account for the known limits in the owning contract. A change that needs a broader permission must make that user decision explicit rather than quietly weakening a mode.
36: 
37: ## Prove The Protection
38: 
39: Choose the test level where the failure can occur. Container and network guarantees need attempts from inside a real space. Parser and socket-lifecycle defects may need controlled local tests to expose the exact failure. Use the module documentation's *Tests* section for the required suites and the escape checks.
40: 
41: For a new or changed protection, or an escape test whose assertion or setup changes:
42: 
43: 1. Make the regression discriminate. It must fail on the defective behavior and pass with the protection. A refusal caused by a missing tool, failed DNS or an offline upstream is not proof; establish the applicable positive control.
44: 2. Prove it by removing it. In a disposable copy, remove the protection or restore the original defect, run the test that claims to prove it, and watch it go red. The run is the evidence: a mutation you describe and do not run proves nothing. Confirm it fails for the promised violation, not a setup error. If an independent protection still blocks the attempt, identify it and isolate the changed layer's test. A surviving defense is not itself a test defect.
45: 3. Restore the protection, run the test again, and watch it go green. Record the mutation, control, result and any blocked verification in the validation evidence. Update owning documentation when the guarantee, mechanism or known limit changes. Keep transient run history in the task or PR evidence.
46: 
47: For a behavior-preserving refactor, establish the existing behavior and rerun the affected regression tests. Add a sensitivity check when the refactor changes what those tests exercise or exposes a gap in their proof.
48: 
49: Exercise the interaction that caused the defect: a one-directional download test passed with a broken tunnel teardown that a full-duplex test exposed.
50: 
51: Use these controls where they apply:
52: 
53: - For name filtering, include alternative address spellings and normalization, then verify the connection uses the checked address without a second lookup. The corridor's exact name and address rules live in *Corridor*.
54: - For secret containment, prove a disposable credential works at a controlled upstream. Collect the space's observable data and search it on the host. Sending the hidden credential into the space as a search pattern invalidates that proof.
55: - For refusals and journal changes, verify both what the space learns and what the host can still read under hostile input. Internal policy reasons belong in the journal; the public refusal contract belongs to the relevant listener.
56: - For connection caps, use a small test cap and confirm server acceptance before exceeding it. Completed client handshakes alone do not prove the server accepted the connections.
57: - For journal assertions, identify records produced by the attempt without depending on cross-process clock precision. Keep controlled DNS and upstreams local as the escape-test rules require, with their explicit internet-baseline exception.
58: 
59: ## Completion
60: 
61: Every affected guarantee has evidence or an explicit blocker, and the normal allowed operation still works. Report unit, live and mutation results separately, with platform and runtime conditions for measurements. A local test does not establish container isolation; a live refusal does not establish correct transfer teardown. Keep the documented promise within what the evidence proves.
````

## File: references/locale-ui-patterns/guide.md
````markdown
  1: # Locale UI Patterns
  2: 
  3: ## Core Rule
  4: 
  5: User-facing UI text must go through `@/lib/i18n`; do not hardcode English strings in components.
  6: 
  7: ## What the text says
  8: 
  9: UI text tells the person what they get and what to do: what an option gives them, what happened, what fixes it. Engineering reasons (layout jumps, races, what the code avoids) belong in code comments and commit messages. Example: "Shows the model's thinking as it arrives. When off, the block stays folded and opens with a click." An error names the known cause and the action ("reconnect the repository's account in Settings"), never a generic "something went wrong" when the cause is known. An error that hides a known cause is a defect (root AGENTS.md, *Pull Request Handoff*), fixed without asking.
 10: 
 11: ## Translate everything immediately (no English placeholders)
 12: 
 13: Every key you add to a non-English dictionary MUST contain a real translation in that language — never the English source string as a stand-in. There is NO "leave it in English for now" convention in this project; if an agent told you there was, it was wrong. Copying the English value into `es.ts`/`fr.ts`/`ko.ts`/`pl.ts`/`pt-BR.ts`/`uk.ts`/`zh-CN.ts`/`zh-TW.ts` is a defect, not a deferral. The app ships every locale at once, so an untranslated key is a visible bug for those users.
 14: 
 15: If you genuinely cannot translate a language, say so explicitly to the user instead of silently pasting English.
 16: 
 17: ## Required Flow
 18: 
 19: 1. Add or reuse a key in `packages/ui/src/lib/i18n/messages/en.ts`.
 20: 2. Add the same key — fully translated, not the English text — to every non-English dictionary in `packages/ui/src/lib/i18n/messages/`.
 21: 3. In components, call `const { t } = useI18n()` from `@/lib/i18n` and render `t('key')`.
 22: 4. For locale names or language picker labels, use `label(locale)` from `useI18n()`.
 23: 5. Keep locale state in `packages/ui/src/lib/i18n/*`; do not add locale fields to broad stores like `useUIStore`.
 24:    A feature string file (`messages/<feature>.i18n.ts`) holds one `export const xI18n = { en: {...}, uk: {...}, ... }` and nothing else, and only locale dictionaries import it, each spreading its own locale. The web build gives each dictionary only that locale (`packages/web/vite-locale-slices.ts`); a file of another shape, or one imported from elsewhere, ships every locale in the startup chunk (several MB of the window's memory).
 25: 6. Do not remount the app to update language. Components must re-render through `useI18n()`.
 26: 
 27: ## Component Usage Rules
 28: 
 29: - Import from `@/lib/i18n`, not deep files.
 30: - Keep `t(...)` calls inside React render/hook scope so locale changes re-render text.
 31: - Do not resolve translated text at module scope.
 32: - For static option arrays, store `labelKey` / `descriptionKey`; resolve with `t(...)` inside the component.
 33: - For non-React helpers, pass translated strings in from the component or pass `t` explicitly.
 34: 
 35: ## Key Style
 36: 
 37: Keys are stable and semantic: location + UI role + meaning (`settings.appearance.language.label`), never the English copy. Extend the naming already used nearby; with none, mirror the UI ownership in a short path.
 38: 
 39: Good:
 40: ```ts
 41: 'settings.appearance.language.label': 'Language'
 42: 'layout.mainTab.chat': 'Chat'
 43: 'chat.input.placeholder': 'Ask OpenChamber...'
 44: ```
 45: 
 46: Bad:
 47: ```ts
 48: 'Language': 'Language'
 49: 'chatLabel': 'Chat'
 50: 'askOpenChamberDotDotDot': 'Ask OpenChamber...'
 51: ```
 52: 
 53: Avoid overly generic keys unless the text is truly global and context-independent. Prefer specific keys when button meaning can vary by surface.
 54: 
 55: ## Parameters
 56: 
 57: Use `{name}` placeholders for dynamic values.
 58: 
 59: ```ts
 60: 'toast.language.changed': 'Language changed to {language}'
 61: ```
 62: 
 63: ```tsx
 64: t('toast.language.changed', { language: label(locale) })
 65: ```
 66: 
 67: Placeholders carry only real values (`{count}`, `{name}`, `{path}`), never grammar pieces such as `{suffix}`, `{plural}` or `{article}`.
 68: 
 69: Bad:
 70: ```tsx
 71: t('dialog.delete.description', { count, suffix: count === 1 ? '' : 's' })
 72: ```
 73: 
 74: Good:
 75: ```tsx
 76: count === 1
 77:   ? t('dialog.delete.descriptionSingle', { count })
 78:   : t('dialog.delete.descriptionPlural', { count })
 79: ```
 80: 
 81: Count-dependent text and optional clauses each get their own complete-message key; never inject one translated phrase into another. Count-dependent text can use one key if all supported locales use one identical complete sentence.
 82: 
 83: Bad:
 84: ```tsx
 85: t('dialog.delete.description', {
 86:   dateLabel: date ? t('dialog.delete.dateSuffix', { date }) : '',
 87: })
 88: ```
 89: 
 90: Good:
 91: ```tsx
 92: date
 93:   ? t('dialog.delete.descriptionWithDate', { count, date })
 94:   : t('dialog.delete.description', { count })
 95: ```
 96: 
 97: ## Desktop Native Menus
 98: 
 99: The Electron app menu and the right-click context menu are native, outside `@/lib/i18n`. Their labels live in `packages/electron/menu-locales.mjs` (`MENU_LOCALE_DICTIONARIES`, `CONTEXT_MENU_LABEL_DICTIONARIES`), keyed by the same locale codes as the UI. A new menu item gets its label in every locale there, and a new UI language gets its own entry there in the same change; `menu-locales.test.mjs` checks key parity.
100: 
101: ## Adding a UI Language
102: 
103: Russian is not added: a standing maintainer decision (`triage-prs`, template *russian-locale*).
104: 
105: A new locale code lands in all of these in one change:
106: 
107: - `packages/ui/src/lib/i18n/runtime.ts`: the `Locale` union, `LOCALES`, `LOCALE_LABEL_KEYS`, and `normalizeLocale` (include legacy tags the platforms still send, such as `iw` for Hebrew). A right-to-left language also joins `RTL_LOCALES`; the layout side is owned by `rtl-layout`.
108: - `store.ts` (lazy import), `intl.ts` (Intl tag), `bootstrap.ts` (startup strings), `messages.test.ts`.
109: - `messages/<locale>.ts` and `messages/<locale>.settings.ts`, a `<locale>` block in every `messages/*.i18n.ts`, and a `common.language.<name>` label in every existing dictionary.
110: - `packages/electron/menu-locales.mjs` (see above).
111: - `packages/web/server/lib/opencode/settings-helpers.js` `UI_LOCALE_VALUES`: without it the server drops the saved choice. `packages/web/server/lib/walkthrough/languages.js` names the language for walkthrough prompts.
112: 
113: ## Translation Boundary
114: 
115: Translate visible text, placeholders, tooltips, dialogs, toasts, empty/error/loading states, and user-facing `aria-label`, `title`, and `alt` text.
116: 
117: Keep these literal:
118: 
119: - Product names: `OpenChamber`, `OpenCode`, `GitHub`
120: - Protocol/tool acronyms: `MCP`, `SSE`, `WebSocket`, `API`
121: - Model/provider names
122: - File paths, command names, environment variables
123: - User/generated content
124: 
125: ## Completion Criteria
126: 
127: - No new hardcoded user-facing English in changed UI files.
128: - Every new key exists in all dictionaries with a real translation, including `packages/electron/menu-locales.mjs` for native menu labels.
129: - All translated values are resolved inside a reactive render/hook boundary.
130: - No locale state added to broad/shared stores.
131: - No full app remount for locale changes.
132: - Locale switch preserves current UI state.
````

## File: references/performance-engineering/references/desktop-memory.md
````markdown
 1: # Desktop app memory
 2: 
 3: How to read the memory of the installed desktop app, why the figure a user sees follows the heap's peak, and what is known to hold or move it.
 4: 
 5: Sections: *Read the processes*, *The figure follows the peak*, *What the JS heaps hold*, *V8 flags*, *GPU process*, *Measuring a change*, *Reference figures*.
 6: 
 7: ## Read the processes
 8: 
 9: Start the installed app with `open -a OpenChamber --args --remote-debugging-port=9339 --inspect=127.0.0.1:9229`: the window answers CDP on the first port, the main process (Node, with the server in it) on the second.
10: 
11: - `footprint -p <pid>` is the figure Activity Monitor shows. `ps` RSS understates it several times.
12: - In `footprint`, `App-Specific Tag 16` is V8 plus Blink's GC heap (Oilpan), `Tag 14` is PartitionAlloc (malloc, strings, vectors), and in the GPU helper `IOSurface` is tiles and compositor buffers.
13: - `vmmap <pid>` splits Tag 16 by region. `rw-` regions in the 4 GB cage are the JS heap, a second `rw-` group of 128 KB regions is Oilpan, `rwx` is machine code, and `---` regions are pages V8 gave back.
14: - A memory-infra dump (`Tracing.requestMemoryDump`, category `disabled-by-default-memory-infra`, on the browser target) names the rest: `v8/main/heap/*` per space, `blink_gc`, `malloc`, `gpu/shared_images/*` with each surface's size and usage.
15: - `Runtime.getHeapUsage` (window) and `process.memoryUsage()` (main, through the inspector) give the live heap without a snapshot.
16: 
17: Never send `Memory.forciblyPurgeJavaScriptMemory` to the window: it destroys the page's JS context and the window needs a reload.
18: 
19: ## The figure follows the peak
20: 
21: On a machine that swaps, the footprint of both V8 processes tracks the largest heap they ever had, and a heap snapshot explains about half of it.
22: 
23: macOS compresses pages nobody touched for a few seconds once free memory is short. V8 returns heap pages with `MADV_FREE_REUSABLE`, which releases a resident page and leaves a compressed one charged to the process. `vmmap` shows the result as `---` regions with `swapped` bytes: 50 to 70 MB in the window and about 30 MB in the main process right after startup. The pages are released only when V8 reuses that address range and frees it again while resident.
24: 
25: A peak that ends within seconds leaves little behind, because its pages are still resident when V8 frees them: the main process peaks at about 325 MB while the server loads and reads about 160 MB a minute later, and the window's heap reaches 184 MB in its first three seconds and settles at 92 MB. What stays charged is what was freed after sitting untouched, such as the heap grown by a long agent turn.
26: 
27: So a change that lowers the live heap and leaves the peak alone moves the figure little. Lower the peak: allocate less in bursts at startup, on a session switch and while a reply streams, and keep the young generation small (*V8 flags*).
28: 
29: ## What the JS heaps hold
30: 
31: Group a heap snapshot by constructor together with its property names, and strings by the property that references them. Dominator trees attribute almost nothing here, because module scopes own everything.
32: 
33: - **zod schemas.** The app builds about 10,000 schemas in each process. The zod release in use keeps methods on the prototype (about 1.2 KB a schema); one release earlier each schema carried a hundred closures of its own, 11 KB, which was 30 to 60 MB per process. `packages/ui/src/lib/zodContract.test.ts` fails if a bump brings that back. The bump carries `bun-patches/zod@*.patch`: zod 4.4 and later reject an absent object key whose schema accepts `undefined` (`z.unknown()`, `z.undefined()`, a union with it), the app's schemas were written against the earlier rule, and the patch keeps it. Carry the patch over on the next bump, or add `.optional()` to every such field and drop it.
34: - **Per-session fields in the session list.** Every field of every session is parsed and kept in the window, and re-serialized in the main process on each list request. `sanitizeSessionListItem` (`packages/web/server/lib/opencode/proxy.js`) is the gate, including keys retired from `metadata.openchamber` that old sessions still store.
35: - **Script text.** The main process loads about 1,300 unbundled modules and keeps their sources, 22 MB, of which about 6 MB is the two-byte penalty for files with one character above U+00FF (`main.mjs` alone 1.4 MB). The web build escapes such chunks; the packaged server and the main bundle do not yet.
36: - **Compiled code.** About a third of the window's heap. Sparkplug's baseline code was 14 of its 18 MB of machine code (*V8 flags*).
37: - **Unused code is cheap.** Of 12.9 MB of script text the window loads at startup, 7.3 MB is in functions that ran (precise coverage over a reload). Functions that never ran are not compiled, so splitting the startup chunks further could return at most the 5.6 MB of text and its copy in Blink's resource cache.
38: 
39: Outside the JS heaps, the main process holds about 50 MB of `malloc` objects and the window about 58 MB of `malloc` and 60 MB of PartitionAlloc (32 MB of it string and buffer data, 24 MB the resource cache's script bytes). A memory-infra dump does not attribute them further.
40: 
41: ## V8 flags
42: 
43: `packages/electron/entry.mjs` appends `js-flags` for renderers; a `--js-flags` on the command line replaces it, which is how other values are measured on the installed app.
44: 
45: - `--max-semi-space-size=4` is set. The default young generation grows to 64 MB under churn. With the cap the window read about 300 MB after an agent turn against about 370 MB, its peak 80 MB lower, and streaming main-thread time and session-switch time were unchanged on the stand.
46: - `--no-sparkplug` is not set. It took the window's machine code from 18 MB to 4 MB and its footprint down by about 29 MB, for about 2% more main-thread time while streaming and 4 ms on a session switch.
47: - `--optimize-for-size` lowers the peaks further and costs about 38% more renderer CPU.
48: - The main process takes V8 flags only from its real command line. `v8.setFlagsFromString` after startup does not change the young generation's limit, and packaged Electron ignores `NODE_OPTIONS` for it.
49: - `v8.setFlagsFromString('--semi-space-growth-factor=1')` at the top of the entry module does hold the main process's young generation at 2 MB, and is not set. The young generation there grows to 58 MB while the server loads and V8 shrinks it by itself about 30 s later, while the pages are still resident, so the idle figure is the same either way (about 160 MB). With the flag the process ran 435 scavenges during startup against 20 and promoted 25 MB more into the old generation.
50: 
51: To put the same flags in the stand's Chrome, pass `--chrome` a wrapper script that execs Chrome with `--js-flags=...` in front of its arguments.
52: 
53: ## GPU process
54: 
55: At a 1904x968 window on a 2x display the GPU helper holds about 210 MB of surfaces when idle: three window-sized compositor buffers (84 MB), the root layer's tiles (30 MB), and one set of tiles per composited layer on top.
56: 
57: - Every composited layer adds tiles for the screen area it covers, so a layer that only repeats what its scroller already paints is pure cost. Messages once carried `translateZ(0)`, a layer each, about 10 MB for a screen of chat.
58: - `mask-image` on a scroller (a scroll shadow) costs a render pass texture the size of the scroller plus its tiles, about 15 MB for the session sidebar. A scroller on an opaque surface draws its fades as gradient bands instead (`surface` on `ScrollShadow`, `scrollShadowSurface` on `ScrollableOverlay`), as the transcript, the sidebar, the Git panel and the docked work status panel do. Scrollers on glass or on a translucent tile (popups, tool output, reasoning) keep the mask, because no single colour is behind them.
59: - Virtual rows positioned with `transform` become a layer each when they overlap something composited: 143 layers with the file tree open against about 50 without.
60: - Surfaces left from a transition (a reload, a session switch, a menu with a backdrop filter) are freed about 20 s after the last frame, so read the idle figure after that. During a session switch the helper peaks at 450 to 600 MB.
61: 
62: List layers with `LayerTree.enable` and `LayerTree.compositingReasons`; the layer tree is reported only on a change, so nudge the page (append and remove a 1 px element). Find what a surface is for by injecting a stylesheet that removes one property (`border-radius`, `mask`, `backdrop-filter`, a transform) and reading `gpu/shared_images` again.
63: 
64: ## Measuring a change
65: 
66: - Compare builds on the installed app with the same script each time: quit, launch, wait 60 s, run the workload, wait 120 s, then read `footprint` of the three processes, `phys_footprint_peak` and CPU time. Startup alone varies by 30 to 50 MB between launches because of the compressed pages, so run each side at least twice.
67: - A workload of real clicks on sidebar rows (`Input.dispatchMouseEvent`) exercises session switching. For an agent turn, create a session on a cheap model with the `plan` agent through the managed OpenCode (`POST /api/session`, then `/api/session/:id/prompt`), open it in the window, and wait for the `idle` message.
68: - When matching processes with `ps`, anchor on the executable path at the start of the command: a shell whose command line quotes the app's path matches a loose pattern and reads as a 2 MB process.
69: - Startup allocations of the main process: launch with `--inspect-brk=127.0.0.1:9229`, start `HeapProfiler.startSampling` with both `includeObjectsCollectedBy*GC` flags, then `Runtime.runIfWaitingForDebugger`.
70: 
71: ## Reference figures
72: 
73: What the installed app read in November 2026, before and after the memory work of that month, to compare a later build against. `footprint` in MB on an Apple Silicon Mac that swaps, a 1904x968 window on a 2x display, a profile with over 2,000 sessions.
74: 
75: | Process | Before, 3 min after launch | After, 3 min after launch | After, following an agent turn |
76: |---|---|---|---|
77: | Window | 407 | 264 to 277 | 307 |
78: | Main | 268 | 156 to 178 | 171 |
79: | GPU helper | 285 | 104 to 160 | 243 to 267 |
80: 
81: Window and main together went from 675 to about 440 at idle. The GPU helper's figure moves by 100 MB and more with what was on screen in the last 20 s, so compare its idle surfaces instead: about 210 MB before, about 157 MB after. In Activity Monitor on the same machine, in daily use:
82: 
83: | Process | Before any memory work | After the allocation work, before the changes above | After, with an agent working |
84: |---|---|---|---|
85: | Window | 480 to 690 | 533 | 344 |
86: | Main | 225 | 329 | 167 |
87: | GPU helper | 270 to 410 | 269 | 243 |
88: 
89: The middle column follows the earlier pass that cut what the window allocates during an agent turn (2.55 GB to 0.43 GB on the stand with 3,763 sessions, peak JS heap 323 to 357 MB down to 145 to 150 MB). It lowered CPU and peaks, and the held figure barely moved until the changes below.
90: 
91: What each change returned:
92: 
93: | Change | Process | Returned |
94: |---|---|---|
95: | zod 4.3.6 to 4.6.7 (methods on the prototype) | window and main | 141 MB at startup |
96: | `--max-semi-space-size=4` | window | about 70 MB after an agent turn (370 to 300) |
97: | Retired `knowledge_context_delivered` key dropped from the session list | window | 7.5 MB of live heap |
98: | No `translateZ(0)` layer per message | GPU | about 10 MB |
99: | Scroll fades as bands in the sidebar, Git panel and docked work status panel | GPU | about 15 MB |
````

## File: references/performance-engineering/references/ios-webkit.md
````markdown
  1: # Performance on the iOS app (Capacitor WebKit)
  2: 
  3: For lag, stutter or a slow keyboard in the iOS app, and before writing motion,
  4: focus handling or large always-mounted markup that runs there.
  5: 
  6: - *Measure on the phone*: the setup and `bun run profile:ios`.
  7: - *Rules*: what WebKit on iOS does differently from Chrome, each with the cost
  8:   it had and the test that guards it.
  9: - *Finding an unknown cost*: the method that found the ones below.
 10: 
 11: ## Measure on the phone
 12: 
 13: The simulator runs WebKit on the Mac's CPU and composites in its own way:
 14: latency, frame rate and what reaches the compositor are true only on a device.
 15: Use the simulator for layout and flows (`serve-sim`), the phone for timing.
 16: 
 17: 1. Build a Debug app and install it. Capacitor makes the WKWebView inspectable
 18:    only in Debug. From `packages/mobile`, with the phone on USB (its id from
 19:    `xcrun devicectl list devices`):
 20: 
 21:    ```sh
 22:    node scripts/with-mobile-env.mjs "bun run build" && npx cap copy ios
 23:    cd ios/App && xcodebuild -workspace App.xcworkspace -scheme App -configuration Debug -destination 'id=<udid>' -derivedDataPath /tmp/oc-device-dd -allowProvisioningUpdates build
 24:    xcrun devicectl device install app --device <udid> /tmp/oc-device-dd/Build/Products/Debug-iphoneos/App.app
 25:    xcrun devicectl device process launch --device <udid> com.openchamber.app
 26:    ```
 27: 
 28: 2. Start the inspector bridge and leave it running:
 29:    `pymobiledevice3 webinspector cdp` (install with `pipx install pymobiledevice3`).
 30:    It serves the app's page over CDP at `http://127.0.0.1:9222`.
 31:    "Device is not connected" means the phone is off USB or not trusted.
 32: 3. Run `bun run profile:ios <command>` from the repository root. The commands
 33:    and their options are in the header of `scripts/profile-ios.mjs`:
 34:    - `keyboard`: tap to focus, tap to the keyboard's start, and main-thread
 35:      blocks after focus;
 36:    - `frames`: where the composer, its riders and the transcript stand on
 37:      every frame of a keyboard open;
 38:    - `dom-weight`: where a large subtree hides;
 39:    - `eval` and `screenshot`.
 40: 
 41:    `--setup` and `--teardown` run code in the page around each tap, which is
 42:    how you ablate a suspect.
 43: 
 44: What the bridge gives and what it does not:
 45: 
 46: - `Runtime.evaluate` answers plain values only; `awaitPromise` never returns.
 47:   Leave async results on `window` and read them in a second call.
 48: - Timeline records arrive with every timestamp 0 on current iOS, so time
 49:   inside the page (`performance.now()`, a `MessageChannel` loop for main
 50:   thread blocks) instead of with the timeline.
 51: - `element.click()` on the composer pill opens the real keyboard, and the
 52:   app's `oc:keyboard-anim` event marks its start.
 53: - Every figure the page reports is the main thread's view. A jump that only
 54:   the compositor draws (an animation's last frame, a layer swap) shows in a
 55:   screen recording from Control Center and in no DOM number. When `frames`
 56:   shows nothing moving and the person still sees a jump, ask for a
 57:   recording.
 58: 
 59: Chat scroll on the phone:
 60: 
 61: - A programmatic `scrollTop` change does not release end-follow, so
 62:   LegendList never compensates; dispatch
 63:   `new WheelEvent('wheel', { deltaY: -100 })` on the chat scroller first.
 64: - `location.reload()` remounts the scroller; look it up on every frame
 65:   instead of keeping the element.
 66: - Programmatic scrolling has no momentum. For a real finger scroll, install a
 67:   logger in the page, ask the person to scroll, then read the log back in
 68:   chunks of about 150 entries (`Runtime.evaluate` returns plain values only).
 69: - Momentum runs at 120 Hz against a 60 Hz rAF, so main-thread scroll reads
 70:   alternate and per-frame deltas are no jank signal. Any MVCP `scrollBy`
 71:   during momentum, even 2 px, stalls it a frame; large ones partly revert.
 72: - A/B against an old commit: build its mobile web in a detached worktree,
 73:   copy its `packages/mobile/dist` into this checkout's
 74:   `packages/mobile/ios/App/App/public`, and `xcodebuild` here.
 75: 
 76: To learn the shape of a native motion such as the keyboard, record it with
 77: `xcrun simctl io booted recordVideo` and trace the edge frame by frame: shape
 78: comes out right on the simulator, timing does not.
 79: 
 80: ## Rules
 81: 
 82: Each rule below was broken once at a visible cost. `packages/ui/src/lib/iosWebKitMotion.test.ts`
 83: and `lib/fileTypeIcons.test.ts` fail when one breaks again.
 84: 
 85: **Focus walks the rendered DOM.** On every text-field focus iOS WebKit walks
 86: the rendered tree (it looks for the previous and next field), so the keyboard
 87: starts only after a walk over everything rendered. The file-type icon sprite
 88: (2,086 symbols, 1,009 internal `<use>` elements, each a live shadow copy)
 89: added about 150 ms to every tap until its `<svg>` went `display: none`. Its
 90: gradients and clip paths moved to a small rendered `<svg>` beside it, because
 91: a paint server inside an unrendered SVG paints nothing (`lib/fileTypeIcons.ts`).
 92: Large markup kept in the document for reference (sprites, templates,
 93: off-screen caches) stays out of rendering. `inert` does not take it out of
 94: the walk; `display: none` does.
 95: 
 96: **`linear()` easings run on the main thread.** WebKit hands no animation with
 97: a `linear()` easing to Core Animation (`KeyframeEffect::canBeAccelerated`). A
 98: transform or opacity on one runs at 60 Hz beside a 120 Hz keyboard and
 99: stalls with every task. Spring motion of composited properties runs as a Web
100: Animation on keyframes sampled from the curve, with `easing: 'linear'`
101: (`keyboardKeyframes` in `lib/mobileKeyboardTiming.ts`), which Core Animation
102: accepts. A `linear()` easing is fine where nothing is composited anyway: a
103: height, a width, a `bottom`, a clip. A CSS transition cannot take keyframes,
104: so one that moves a composited property gets a cubic-bezier fitted to its
105: spring under `@supports (-webkit-touch-callout: none)`, which matches iOS and
106: iPadOS WebKit only (`.oc-popup-motion` in `styles/design-system.css`); Chromium
107: keeps the spring, which it composites.
108: 
109: **120 Hz needs an opt-in.** Without `CADisableMinimumFrameDurationOnPhone` in
110: the app's Info.plist, an iPhone caps the app's own animations at 60 Hz while
111: the keyboard runs at 120 Hz.
112: 
113: **scrollTop moves in whole pixels, from the main thread.** A scroll position
114: written every frame steps at 60 Hz at most and creeps its last pixels in
115: visible steps. Smooth programmatic scrolling sets scrollTop once and runs the
116: travel as a transform on the scroller's content
117: (`components/chat/lib/scroll/keyboardFollowGlide.ts`). The scroller itself is
118: never transformed: WebKit rebuilds its composited scrolling layers, a
119: multi-second stall on a long chat.
120: 
121: **A width animation re-lays out everything beside it on every frame.** The
122: iPad side panels animated their width, so the chat re-wrapped on each frame
123: and a 200 ms open drew three or four frames. A panel changes width once and
124: slides over the space as a transform (`useIpadPanelSlide` in
125: `apps/ipadSidebarResize.ts`); the chat re-wraps once, at the start of an
126: open and the end of a close.
127: 
128: **Inherited custom properties on the root restyle the page.** The general
129: rule is in `SKILL.md` (*Known Costs*); on iOS it cost 150 ms per keyboard
130: open and close and held the composer still while the keyboard rose, and
131: 45 ms per iPad panel toggle. Keyboard geometry is written through
132: `lib/mobileKeyboardInsets.ts` only; the chat's insets for overlays live in a
133: store (`lib/mobileChatInsets.ts`).
134: 
135: **A surface starts moving before it does its work.** A drawer or sheet
136: that slides on a transform keeps sliding while the main thread is busy, but
137: it starts only after the commit that opens it. Work in that commit (waking a
138: list, mounting rows below the fold, a refresh) is time between the tap and
139: the first frame of motion. Open the surface first and run the rest a frame
140: after its transition starts: the sessions drawer wakes its list then
141: (`useActiveAfterSlideStarts` in `apps/MobileSessionsSheet.tsx`), and the
142: model panel mounts the expanded provider's rows then, but only when the rows
143: above already fill the panel, so it never grows mid-rise (`ModelControls`).
144: Each cut 25–35 ms from tap to motion. Measure tap to `transitionrun` with
145: `profile:ios eval`.
146: 
147: **What follows the keyboard changes its layout once and rides on a transform.**
148: A `bottom` or `height` that transitions with the keyboard re-lays the page
149: out on every frame, on the main thread, and climbs in 60 Hz steps beside the
150: 120 Hz keyboard. The shell and every keyboard-inset surface (drawers,
151: dialogs, the comment bar, `.oc-keyboard-inset-surface` in `mobile.css`) take
152: the keyboard into their layout where the change is invisible
153: (`--oc-kb-layout` for the shell, `--oc-kb-surface` for the surfaces over it:
154: when it has landed, as it starts to fall); a keyboard opened for a field over
155: the shell leaves the shell and its transcript as they are. What sits at
156: their bottom carries `data-keyboard-rider` (a factor, `0.5` for a centred
157: card) and rides the keyboard meanwhile on keyframes, with the composer
158: (`slideMovers` in `apps/mobileNativeChrome.ts`). `MobileOverlayPanel` snaps
159: its anchor when the keyboard starts instead, because its sheet is capped by
160: the space above the keyboard, and slides the sheet itself. A new surface that
161: follows the keyboard marks its bottom content as a rider; the guard test fails
162: on a layout property transitioning with the keyboard.
163: 
164: **The keyboard is a spring.** A critically damped spring with a 0.255 s
165: response, settled in 375 ms (`lib/mobileKeyboardTiming.ts`). Motion that
166: follows the keyboard uses that curve and that duration; a cubic-bezier of the
167: same length visibly leads or trails it.
168: 
169: The composer's own keyboard rules (swap before focus, the caret hold, hide
170: from `focusout`) live in `packages/ui/src/components/chat/composer/DOCUMENTATION.md`.
171: 
172: ## Finding an unknown cost
173: 
174: The tap delay above was found in four runs, none of which needed a guess:
175: 
176: 1. `profile:ios keyboard` on a fresh launch and again with a long chat open
177:    showed a block after focus that only the long chat had.
178: 2. The element count of the document against that of the transcript showed
179:    most elements living outside it. `dom-weight` pointed at one subtree.
180: 3. `keyboard --setup "<hide it>" --teardown "<restore it>"` removed the
181:    block. An ablation that removes the block names the cause; one that does
182:    not clears the suspect.
183: 4. The fix was checked the same way on a Debug build, then the icons were
184:    compared visually on the phone (`screenshot`) and in Chrome.
````

## File: references/performance-engineering/references/loopback-traffic.md
````markdown
 1: # Measuring the installed app's network traffic
 2: 
 3: For reports like "the app moves gigabytes a day". The desktop app's server talks to its own OpenCode over loopback, and the renderer's requests reach OpenCode through the server's proxy. macOS monitors count loopback, each byte both as sent and as received, so a report with equal upload and download points at loopback before anything leaves the machine.
 4: 
 5: Measure the user's running app as it is. Relaunching it with an inspector or a debugging port ends every agent session running inside it, your own included.
 6: 
 7: ## Which process moves the bytes
 8: 
 9: Per-process deltas over one minute, no sudo:
10: 
11: ```sh
12: nettop -P -d -L 2 -s 60 -n -x -t loopback -J bytes_in,bytes_out
13: ```
14: 
15: The second block of output is the delta. Repeat with `-t external` for real network traffic. Find the PIDs with `ps aux | grep -i -E "openchamber|opencode"`: the main `OpenChamber` process hosts the server, `opencode serve` is OpenCode, and the `OpenChamber Helper` utility process carries the renderer's network.
16: 
17: The server compresses responses to the window, so bytes from OpenCode to the server run about 12 times the bytes the window receives when the renderer is the one asking. Bytes the server takes from OpenCode without a matching share going to the window come from the server itself.
18: 
19: ## Which requests
20: 
21: Short-lived connections never show in nettop's per-connection rows, so paths need a capture, which needs sudo. Give the maintainer the command to run in a terminal:
22: 
23: ```sh
24: sudo sh -c 'tcpdump -i lo0 -l -A -s 600 "tcp dst port <port>" > /tmp/oc-lo0.txt 2>/dev/null & sleep 60; kill $!'
25: ```
26: 
27: `<port>` is OpenCode's API port, the first listener from `lsof -nP -a -p <opencode pid> -iTCP -sTCP:LISTEN`. It changes with every launch of the app.
28: 
29: Then count requests by path:
30: 
31: ```sh
32: grep -aoE '(GET|POST|PUT|PATCH|DELETE) /[^ ]+ HTTP' /tmp/oc-lo0.txt | sed -E 's/ HTTP$//; s/(directory|cursor)=[^&]*/\1=X/g' | sort | uniq -c | sort -rn
33: ```
34: 
35: The `user-agent` header says who asked: the Chrome one is the renderer, `node` is the server. On one keep-alive connection, the difference between the `ack` numbers of two consecutive requests is the size of the response in between.
36: 
37: ## Sizing a response
38: 
39: OpenCode takes basic auth with user `opencode`. The password is in the OpenCode process environment, readable for your own processes:
40: 
41: ```sh
42: PW=$(ps eww -p <opencode pid> | tr ' ' '\n' | grep '^OPENCODE_SERVER_PASSWORD=' | cut -d= -f2-)
43: curl -s -u "opencode:$PW" -o /dev/null -w "%{size_download}\n" "http://127.0.0.1:<port>/api/session?limit=500"
44: ```
45: 
46: Use it to compare a request against a narrower one the API offers before changing the caller.
47: 
48: ## Which code wakes an OpenCode location
49: 
50: To find which OpenChamber code sends directory-scoped requests (a location booting again and again, MCP servers reconnecting), run a web server from source with a Bun preload that wraps `globalThis.fetch` and `node:http.request` and logs method, path, directory (query `directory` or `location[directory]`, or header `x-opencode-directory`) and the caller's stack. No repository change is needed:
51: 
52: ```sh
53: cd packages/web && OPENCHAMBER_UI_PASSWORD=<scratch> OPENCODE_BINARY=/Applications/OpenChamber.app/Contents/Resources/opencode-cli/opencode bun --preload <trace.js> server/index.js --port 3901
54: ```
55: 
56: Start it with a clean env and a scratch data dir (`scripts/perf/DOCUMENTATION.md`, *Running An Isolated Copy*).
57: 
58: OpenCode's side, through the same basic auth:
59: 
60: - `GET /api/debug/location` lists loaded locations without booting any; `DELETE /api/debug/location?location[directory]=<dir>` evicts one. Routes read `location[directory]`; a plain `directory` is ignored.
61: - Eviction emits `location.shutdown`, then `mcp.status` and resource-change events; `curl` `/api/event` to watch them. The UI revalidates the directory on `location.shutdown`, so an evicted location the UI has selected boots again at once.
62: 
63: For an OpenCode of your own, point `XDG_DATA_HOME`, `XDG_CONFIG_HOME`, `XDG_STATE_HOME` and `XDG_CACHE_HOME` at scratch directories and unset every inherited `OPENCODE_*` first: inside an OpenCode session `OPENCODE_PASSWORD` overrides `OPENCODE_SERVER_PASSWORD`, so auth fails, and `OPENCODE_CONFIG` pulls in the user's real MCP servers.
````

## File: references/performance-engineering/guide.md
````markdown
  1: # Performance Engineering
  2: 
  3: ## Overview
  4: 
  5: Optimize the amount and frequency of work before optimizing individual operations.
  6: 
  7: **Core principle:** Make expensive work structurally unnecessary. A fast inner function still freezes the app when called millions of times on the main thread.
  8: 
  9: Load `sync-state-invariants` when an optimization changes state authority, reconciliation, optimistic data, event ordering, cache lifecycle, or destructive cleanup. This skill owns measured cost; `sync-state-invariants` owns state correctness.
 10: 
 11: ## Start With A Performance Contract
 12: 
 13: Define before editing:
 14: 
 15: | Dimension | Required answer |
 16: |---|---|
 17: | Interaction | Which user action or event must remain responsive? |
 18: | Scale | Realistic and worst-known entity counts |
 19: | Budget | Target latency, frame time, CPU, memory, or operation count |
 20: | Path | Main thread, worker, server, network, disk, or mixed |
 21: | Semantics | Ordering, ownership, freshness, failure, and partial-data invariants |
 22: 
 23: Do not optimize against a toy fixture when the report provides production scale.
 24: 
 25: Once the mechanism is understood (cost that grows with history, a missing window, unbounded memory), fix it so the cost stops depending on scale rather than sizing the fix to one report. Choose test scales from what the code keys on (multiples of the cold-open window), because the reporter's hardware is not yours and the same count is heavy on one machine and nothing on another. Ask a reporter only for what would change the fix.
 26: 
 27: ## Workflow
 28: 
 29: Complete the numbered workflow in order. An optimization is complete only when the exact measured scenario meets its budget and separate correctness checks preserve every applicable state, identity, layout, and lifecycle transition.
 30: 
 31: ### 0. Trust The Measurement Before Trusting The Number
 32: 
 33: A measurement setup that is wrong produces clean, confident, wrong numbers, and
 34: a clean number ends an investigation. Establish validity first.
 35: 
 36: **Prove the environment is not throttled.** Chrome stops producing frames and
 37: throttles timers for windows it considers backgrounded or occluded, headless or
 38: not. A capture taken that way reports near-zero rendering work no matter what
 39: the page does. Disable background/occlusion throttling at launch and measure
 40: frame liveness inside the capture. The same applies to any environment that
 41: idles when unobserved.
 42: 
 43: **Prove zero is a measurement.** A metric reading zero, absent, or perfectly
 44: quiet is a claim that requires evidence, because a disabled instrument reports
 45: exactly the same thing. `RunTask` only appears under the disabled-by-default
 46: timeline category; a scenario opened for the wrong directory renders nothing at
 47: all. Before believing a quiet result, confirm the instrument fired and the
 48: workload actually ran: assert on an independent signal, such as DOM growth
 49: alongside the application's own render counters. A positive control proves it
 50: outright: inject the effect the metric should catch (a 60 px shift through
 51: `profile:switch --inject-script`) and confirm the metric reads it.
 52: 
 53: **Prove the probe ends where the user's wait ends.** A probe that fires on an
 54: earlier moment reports a wait nobody has: "mounted" that fires when the HTML
 55: splash parses, "content" that fires while the transcript is still invisible
 56: behind a reveal hold. Check each end condition once against a screenshot or a
 57: frame trace of the moment the user can act.
 58: 
 59: **Prove the workload is comparable.** When the stimulus varies in size between
 60: runs, per-second and total figures are not comparable. Normalize by units of
 61: work delivered, and check run-to-run spread on an unchanged build before
 62: attributing any difference to a change. Run the before and after back to back,
 63: interleaved when the delta is small.
 64: 
 65: **Prove the claim on the hardware it is about.** Headless Chrome composites on
 66: a software GPU. Confirm
 67: GPU and compositor claims with headed, uninstrumented runs
 68: (`scripts/perf/DOCUMENTATION.md`, "Process CPU is the figure a user reports").
 69: 
 70: Do not report a number whose validity you have not established. State which
 71: validity checks ran.
 72: 
 73: ### 1. Reproduce And Measure
 74: 
 75: - Reproduce the exact interaction, not a nearby helper in isolation.
 76: - Separate scripting, rendering, painting, network, disk, and waiting time.
 77: - Use a profiler to identify total time and self time.
 78: - Add operation counters when timings are noisy: selector calls, normalizations, scans, allocations, sorts, notifications.
 79: - Capture a baseline before changing code.
 80: 
 81: Do not infer a bottleneck from code appearance when a trace or counter can identify it.
 82: 
 83: **Attribute before you fix.** Measure absolute numbers on the minified
 84: production build and attribute on a diagnostic build of the same tree with
 85: readable names and source maps. Count renders per component from a React
 86: commit hook injected before app code, and record whether each render changed
 87: the DOM: a component that re-renders with zero mutations is pure waste. Then
 88: ablate: switch one suspect off in the page and re-measure (the tooling for
 89: each step is under "Attribution" in `scripts/perf/DOCUMENTATION.md`). A suspect that does
 90: not move the number when disabled is not the cause, however busy it looks. Rank the
 91: findings by measured share of the budget, and keep "clearly wasteful" apart
 92: from "intentional but expensive", which is the owner's call (Know When To
 93: Stop).
 94: 
 95: Treat every proposed optimization as a hypothesis. Memoization, caches, indexes, workers, and scheduling must address an observed cost or failure in the measured path. Keep the smallest mechanism that meets the contract (`openchamber-change-discipline`, *Structural Discipline*).
 96: 
 97: **Never accept an "after" without a "before" on the identical scenario and
 98: build.** Measuring a fixed build against a remembered number, a different
 99: scenario, or a nearby baseline proves nothing: the mechanism you changed may
100: not even execute in the path you measured. Re-run the unchanged build through
101: the same scenario, however inconvenient the rebuild. Expect to discover that a
102: plausible fix changes nothing.
103: 
104: **A sampling profiler cannot explain native work.** Self time attributed to
105: `(program)` says only that the time was not in interpreted JavaScript. Use the
106: timeline trace, which names parsing, style recalculation, layout, layerization,
107: paint, and raster, and reserve the sampler for attributing application code.
108: 
109: **Reproduction may require production scale you do not have.** A threshold
110: effect is invisible below its threshold, and a development workspace is usually
111: below it. When a report will not reproduce, compare the reporter's scale
112: against yours on the specific dimension the code keys on before concluding the
113: bug is absent. When the stand's synthetic sessions do not show it, import the
114: user's own session into the stand (`scripts/perf/DOCUMENTATION.md`, *A Real
115: Session In The Stand*).
116: 
117: Profiling identifies where time is spent; it does not prove behavioral equivalence. Separately verify the applicable state, identity, layout, and lifecycle transitions for every structural optimization.
118: 
119: ### 2. Write The Cost Equation
120: 
121: Name every multiplying dimension:
122: 
123: ```text
124: consumers × events × projects × sessions × candidate paths
125: ```
126: 
127: For each factor, record:
128: 
129: - cardinality at production scale;
130: - update frequency;
131: - whether work happens on the main thread;
132: - whether multiple consumers independently derive the same result.
133: 
134: Treat hidden fanout as real work. Equality checks may prevent renders while selectors, aggregation, sorting, and allocation still execute.
135: 
136: ### 3. Map Sources, Derived State, And Lifetimes
137: 
138: Classify each input:
139: 
140: - authoritative or partial;
141: - live or historical;
142: - stable or high-frequency;
143: - successful empty result or fetch failure;
144: - globally complete or complete only for one entity.
145: 
146: Define invalidation before adding a cache. Prefer a stronger source of truth over inference.
147: 
148: For destructive consumers, track completeness per scope (`sync-state-invariants`, *Failure Is Not Empty*).
149: 
150: ### 4. Remove Work In This Order
151: 
152: 1. **Skip:** gate disabled paths and return on no-op updates.
153: 2. **Narrow:** subscribe to the exact entity/field that can affect the result.
154: 3. **Share:** compute identical derived data once for all consumers.
155: 4. **Index:** represent the lookup direction the UI actually needs.
156: 5. **Increment:** update only affected buckets/entities and preserve other references.
157: 6. **Cache:** reuse pure results with explicit keys, invalidation, and memory bounds.
158: 7. **Schedule:** defer, chunk, or move genuinely unavoidable CPU work off the interaction path.
159: 8. **Micro-optimize:** tune regexes, loops, and allocations only after structural multipliers are gone.
160: 
161: Do not jump to a worker to hide avoidable work. Do not add a global store when a local shared index has the correct lifetime.
162: 
163: ### 5. Retest What Depended On The Old Timing
164: 
165: An optimization that changes timing can expose latent races. After any timing
166: change, walk the flows that relied on the old
167: order: first visit with empty storage, cold start before the backend is ready,
168: restore and revert, and session open, each with a frame trace or in the app.
169: 
170: ## Structural Pattern
171: 
172: Replace repeated questions with maintained answers:
173: 
174: ```ts
175: // Bad: every consumer asks every item about every owner.
176: for (const project of projects) {
177:   const items = sessions.filter((session) => belongsTo(project, session, topology));
178: }
179: 
180: // Good: resolve ownership once, then read direct buckets.
181: const sessionsByProject = new Map<string, Session[]>();
182: for (const session of sessions) {
183:   const projectId = ownership.resolve(session.directory);
184:   if (projectId) append(sessionsByProject, projectId, session);
185: }
186: ```
187: 
188: Prefer indexes keyed by stable IDs. Keep high-frequency runtime state out of metadata indexes unless it changes membership.
189: 
190: ## React And Store Hot Paths
191: 
192: - Subscribe to leaf values, not broad collections.
193: - Preserve references for unaffected entities and buckets.
194: - Keep streaming state out of broadly consumed stores.
195: - Never rely on `React.memo`, `useMemo`, or Zustand equality to prevent selector execution upstream.
196: - Treat every custom memo/equality comparator as a correctness boundary. Inventory every render-relevant value that comparator gates and observe its canonical identity or an explicit semantic version covering the same semantics.
197: - Do not compare a proxy, aggregate, fallback, or differently resolved identity when the gated render path uses another source. Stable entity IDs do not imply stable rendered content; changes to comparator-gated semantics under the same ID must invalidate affected consumers, while semantically equivalent replacements may remain stable.
198: - Prefer leaf subscriptions for isolated high-frequency state over threading broad state through custom comparators. Keep comparator work bounded so render fanout is not merely replaced by recursive comparison fanout.
199: - Do not sort structural lists from token/delta-frequency fields.
200: - Coalesce repeated same-entity events and skip no-op reducer updates.
201: - Ensure hidden or disabled surfaces perform no ongoing work.
202: - Preserve scroll position synchronously with `useLayoutEffect`; do not wait visible frames before compensation.
203: - Distinguish viewport resize from content growth and avoid fighting browser scroll anchoring.
204: - Avoid text area auto-size shrink/expand cycles when content only grows.
205: - Freeze structural ordering during high-frequency updates and reorder at an explicit lifecycle edge.
206: - React Compiler coverage is not a lever. The compiler skips much of the chat and sidebar hot path (`try`/`finally`, refs read during render), and measured with `--render-probe` under 4× CPU throttle the render bodies of all skipped hot-path components came to about 1% of streaming main-thread time; reconcile, commit and native layout/style/paint carry the rest. Do not restructure a component only so the compiler accepts it.
207: 
208: ## Virtualization Contracts
209: 
210: Virtualization changes layout, mounting, measurement, focus, and scroll semantics. It is not behaviorally equivalent merely because steady-state visible rows look the same.
211: 
212: Before virtualizing a collection, define:
213: 
214: - the actual scrolling element and whether it directly contains the virtualizer or is an ancestor;
215: - how total virtual height and the final item remain reachable from that scroller;
216: - estimated versus measured sizes, including expanded, nested, and dynamically resized items;
217: - initialization, remount, and activation-threshold behavior;
218: - interactions that depend on mounted DOM, including incremental reveal, focus, selection, drag-and-drop, menus, and accessibility traversal.
219: 
220: Lists here use `@tanstack/react-virtual`; the chat transcript uses LegendList (`components/chat/lib/scroll/DOCUMENTATION.md`). Known traps: a virtualizer enabled before its scroll element exists caches offset 0 and scrolls the scroller to the top on attach, so enable it only once the element is known; row margins collapse in plain flow but not across virtual wrappers, so spacing doubles when virtualization kicks in; `getVirtualItems()[0]` is the overscan boundary, not the first visible row; a scroller hosting a virtualizer sets `overflow-anchor: none`. `bun-patches/@tanstack+virtual-core+*.patch` clamps the render range to real scroll bounds inside a shared scroller, and gives a full measurement rebuild a fresh array so `measurementsCache` read before the rows changed keeps its numbers (the sidebar's header motion reads it): carry both over when bumping the dependency.
221: 
222: When activation is threshold-based, test threshold minus one, threshold, and threshold plus one. Also test applicable collapsed/expanded, hidden/visible, filtered/unfiltered, and short/long transitions. If the current DOM or scroll topology cannot expose the virtual tail reliably, correct that topology or retain normal rendering rather than virtualizing solely by item count.
223: 
224: ## Caching Rules
225: 
226: Add a cache only when all are explicit:
227: 
228: - exact key and source identity;
229: - invalidation events;
230: - stale-result behavior;
231: - memory count and byte bounds where values can grow;
232: - runtime/project/user isolation where identities can collide;
233: - proof that caching removes enough work to meet the budget.
234: 
235: Do not introduce a cache merely to make an abstraction reusable or prepare for future consumers. First prove repeated work in the real path; then place the cache with the narrowest owner and lifetime that can invalidate it correctly.
236: 
237: A cache inside an `O(consumers × entities × candidates)` loop is a mitigation, not automatically a complete fix.
238: 
239: ## Known Costs In This Codebase
240: 
241: - **On-demand surfaces load through `useOnDemandComponent`** (`hooks/useOnDemandComponent.ts`): import first, then render. A `React.lazy` component behind `Suspense` holds its real content at least 300 ms after the fallback shows (React's fallback throttle), whatever the CPU.
242: - **A whole-UI freeze with a fast server and no event-loop lag is browser connection-pool starvation.** Server timing starts when Express receives a request; the browser's queue is invisible there. Background fan-out goes through the `lib/background-network.ts` gate (a cap, not `priority: 'low'`, which changes nothing), and slow third-party reads get a cap and a timeout.
243: - **Freshness comes from signals, never idle traffic.** Relay bytes are paid, so nothing polls or streams while nothing happens: refresh from events the client already gets (agent tool calls, git status, own operations), only for what is visible, batched (the Files tree re-lists at most once per 2 s per surface and never auto-re-lists a folder whose last listing had over 1000 entries).
244: - **A repeated read asks for what it needs.** Before a timer reads a list, check the OpenCode route for a filter. `parentID` returns child sessions without paging through the directory's full session list. To measure what the installed app sends, or trace which code keeps waking an OpenCode location, see `references/loopback-traffic.md`.
245: - **An inherited custom property on a transcript ancestor restyles the whole transcript.** Write `--scroll-shadow-*`, `--chat-composer-*`, and `--oc-titlebar-controls-width` on the elements that read them (`composer/state/composerInsetReaders.ts`) or register them with `@property` and `inherits: false`.
246: - **Hidden-state flips beside the transcript cost a frame when an accessibility client is on.** Changing `aria-hidden` or `inert` on the sidebar column re-serializes the transcript. Flip them on a small subtree inside it (`Sidebar.tsx` hides only its content, with `inert`). Measure with `--force-accessibility` (`scripts/perf/DOCUMENTATION.md`, "When An Accessibility Client Is On").
247: - **Focus and inherited flips on a large subtree restyle all of it.** Tailwind's group variants compile to `:is(:where(.group):focus-visible *)`, so a focus change on an element restyles its whole subtree. `inert`, `pointer-events` and `user-select` flips have the same cost. Measure on a real repository, because the small perf fixture hides costs that scale with rows.
248: - **A closed surface still pays for its subscriptions.** An always-mounted dialog that reads session messages rebuilt itself on every streamed flush. Put the reading body inside `DialogContent` so it mounts only while open or closing (`TimelineDialog`, `SessionGoalDialog`).
249: - **Whole-record session hooks re-render on every streamed step.** `useSession` and `useSessionMessages` change identity on each `session.updated` and flush; components that show one field read it through the leaf selectors in `sync/sync-context.tsx` (rule in `sync/DOCUMENTATION.md`).
250: - **LegendList state lags the DOM by a frame.** `getState()` sizes come from estimates until rows are measured and from the footer a beat later; read `scrollHeight` when choosing a scroll target, and list state only to skip work mid-glide. See the bun patch in `message/parts/DOCUMENTATION.md`.
251: - **The iOS app runs a different WebKit.** Focus, compositor motion, frame rate and scrolling cost there what they do not in Chrome, and only a device measures it. Read `references/ios-webkit.md` before measuring the iOS app or writing motion, keyboard or focus code that runs in it.
252: - **Desktop RAM follows the heap's peak.** Read the installed app with `footprint -p <pid>` per process; `ps` RSS understates it several times. On a machine that swaps, pages V8 frees after macOS compressed them stay charged to the process, so the figure tracks the largest heap the window and the main process ever had, and a heap snapshot explains about half of it. Lower the peak (bursts at startup, on a session switch, while a reply streams) as well as the live heap. Before measuring or changing desktop memory, JS heap contents, V8 flags or GPU layers, read `references/desktop-memory.md`.
253: - **Script text is memory, two bytes per character once one character is wide.** Chromium keeps every loaded chunk's source, and a single character above U+00FF makes V8 hold the whole chunk at UTF-16. The web build writes such chunks as ASCII (`packages/web/vite-one-byte-chunks.ts`) and gives each locale dictionary only its own locale of the feature string files (`vite-locale-slices.ts`); together they took the loaded script text from 27.6 MB to 12.1 MB. Check a build with a heap snapshot (`Script` nodes' `source`), not the file sizes.
254: - **Validation on a per-entity hot path allocates per entity.** A failed zod `safeParse` builds a `ZodError` with a formatted message; asked of 3,700 sessions on each sidebar rebuild it was the largest single source of garbage. Read session metadata through `parseMetadata` (`lib/metadataParse.ts`), one parse per object and schema. The same goes for building a string or array per entity in a predicate: `split`, `` `${path}/` ``, `JSON.stringify` of a key, `for (const [k, v] of map)`.
255: - **A field every step changes must not publish the global session list.** OpenCode reports usage after each step; publishing it rebuilt the whole sidebar per step. Spend waits with `time.updated` for the turn's end (`sync/DOCUMENTATION.md`).
256: - **localStorage is read whole and lives in renderer memory.** One value that grows per entry (a cache keyed by directory) gets parsed and rewritten on every update, and the origin's quota is about 10 MB. The branch cache reached 11 M characters this way and cost about 40 ms per write; it now keeps one key per directory (`stores/DOCUMENTATION.md`). On a real app, list keys by size over CDP and read the renderer's memory-infra dump (`site_storage`, `cc/tile_memory`, `partition_alloc`): a heap snapshot sees none of them.
257: - **Count processes on server Git paths.** Look for a git spawn per item, the same read repeated within one operation, and network calls (`ls-remote`, `fetch`) where local refs answer. Batch into one read (`git remote -v`, not `get-url` per remote), keep a fallback when the batched read fails, prove the output matches the old method, and parse with `/\r?\n/`: Git for Windows may print CRLF, and spawns cost more there.
258: 
259: ## Motion That Stays On Screen
260: 
261: An infinite CSS animation is paid for as long as it is on screen, and the bill
262: lands outside the page: the GPU process and the OS compositor draw every frame.
263: Main-thread busy time, style recalcs and `profile:idle`'s CPU budget all read
264: it as free. Measure the cost with process CPU and frames drawn.
265: 
266: - **`steps()` still pays.** A stepped animation keeps the compositor ticking
267:   every frame, whatever it draws. CodeMirror uses a timer for its caret
268:   (`lib/codemirror/caretBlink.ts`).
269: - **Layer promotion changes nothing.** `will-change`, `translateZ(0)` and
270:   `contain` measured no different.
271: - **Cost follows changes per second.** Driven from a JS timer, each change
272:   is one drawn frame.
273: - **One clock for every indicator** (`hooks/useDurationTicker.ts`): spinners
274:   step four times a second, blinks, dots and counters once, on the same
275:   beats, so the page pays for the fastest indicator on screen, not the sum.
276:   The styling rules live in `theme-system`, "Animation Contract".
277: - **A tick re-renders its subscriber and everything under it.** Call the
278:   clock hook in the leaf that shows the change (the dot, the counter), make
279:   `active` true only while the readout moves, and keep it out of a page or a
280:   preview. Labels that change by the minute
281:   ("5m ago") use `useMinuteTickerNow`, which re-renders only when the minute
282:   turns.
283: - **Native images count too.** Repeated `setImage` calls for the macOS menu bar
284:   icon consume Electron main process CPU (`tray.mjs`).
285: - **Hidden surfaces stop.** A closed panel, a background tab or an element
286:   under `opacity: 0` or `inert` neither animates nor polls. Gate on the
287:   surface's own visibility prop (`PauseClock` for clock-driven indicators):
288:   desktop windows run with `backgroundThrottling: false`, so
289:   `document.visibilityState` stays `visible` there, and macOS keeps drawing a
290:   minimized window at full cost.
291: - **Measure motion with frames and process CPU, headed, with an ablation.**
292:   `profile:animation` isolates one technique; `profile:idle` reports frames
293:   drawn per second and fails `--budget-frames` (its positive control is
294:   `scripts/perf/controls/pulse-dot.js`). Quote CPU only from headed runs.
295: 
296: ## Repository Tooling
297: 
298: `scripts/perf/DOCUMENTATION.md` is the entry point: it covers every capture
299: command, how to stand up a production build to measure against, how to read the
300: artifacts, and the validity guarantees these scripts enforce. Read it before
301: measuring.
302: 
303: Prefer the unattended capture commands over ad-hoc timing code, and extend
304: them when a scenario is missing rather than measuring by hand. Their options
305: live in the documentation and `--help`.
306: 
307: | Command | Answers |
308: |---|---|
309: | `bun run profile:idle` | What the app does while nobody interacts with it, in a chosen mounted state: frames drawn and main-thread work, with baseline and budget gating (`--budget-frames`). |
310: | `bun run profile:soak` | What the user's installed app costs over many idle minutes, with their real projects and accounts: CPU, memory and bytes per process, spawned processes, every request and event, CPU spikes next to what came with them. |
311: | `bun run profile:session` | What a streaming reply costs on deterministic fixtures (prose, code, unicode, tool-heavy): long tasks against the frame budget, the finalize spike, a trace breakdown. |
312: | `bun run profile:switch` | How long a session switch takes until it is `visible`, cold and warm, the shift after reveal, and the bytes each switch fetches. The gate for sidebar, header, chat container and markdown first-paint changes. |
313: | `bun run profile:startup` | Time from launch to a usable composer, web or packaged desktop, with the requests and bytes until then. |
314: | `bun run profile:animation` | What a CSS animation or a timer costs in isolation: frames drawn, style and layout, process CPU. |
315: | `bun run profile:browser` | A manually driven capture when the interaction cannot be scripted. |
316: | `bun run profile:heap` | JS heap and DOM kept after hovering and opening N sessions. |
317: | `bun run profile:composer` | Elements restyled per new composer line. |
318: | `bun run profile:toggle` | What opening and closing the session sidebar and the context panel costs, per toggle: input to next frame, dropped and worst frames, style/layout, forced layouts with their JS stacks. |
319: | `bun run profile:ios` | On a real iPhone through its WebKit inspector: tap to keyboard, per-frame positions through a keyboard open, where large subtrees hide (`references/ios-webkit.md`). |
320: | `bun run profile:compare` | The before/after verdict: builds both sides, runs the scenarios you name in alternating pairs until a planned look decides, prints the change, its interval, a verdict and validity flags. |
321: | `bun run profile:serve` | An isolated server with the fixture provider for manual runs and ablations. |
322: | `bun run profile:analyze` | Attribution for one run: functions, source files, components, long tasks, large restyles, renders. |
323: | `bun run build:web:diag` | The unminified, source-mapped build with store notifications, for attribution only. |
324: 
325: The automated commands fail loudly rather than reporting a clean result when
326: the renderer was throttled, the trace collected no tasks, or the scenario never
327: rendered. Keep that property when extending them.
328: 
329: ### Before/after with `profile:compare`
330: 
331: ```bash
332: bun run profile:compare -- --scenarios <what the change can affect>                 # working tree against HEAD
333: bun run profile:compare -- --before <ref> --after <ref> --scenarios release         # the full set, for a release
334: bun run profile:compare -- --before HEAD --after HEAD --scenarios <name>            # A/A: this machine's noise
335: ```
336: 
337: - Name one or two scenarios. The table of which change needs which is in `scripts/perf/DOCUMENTATION.md`, *Comparing Two Builds*. One scenario costs 10 to 20 minutes, the full set an hour.
338: - Quote the bold primary row: its change, interval and word. `better`, `WORSE` and `same` are verdicts. A primary with no word has none: it never means "no change", so report it as undecided.
339: - A change under about 10% on a streaming scenario comes back undecided on a laptop with other work running. Stop other agents first, or raise `--max-minutes`.
340: - Secondary rows without a word are descriptive. `exact` rows are counts and need no test.
341: - Why it moved: `<output>/why/` holds one instrumented run per side for `profile:analyze`. Those timings are perturbed, so never quote them. Process CPU and wakes come only from the pairs.
342: - `--dry-run` shows the plan. `timing.json` shows where the time went.
343: 
344: ## Verification
345: 
346: Require both correctness and performance guards:
347: 
348: - representative-scale fixture from the report;
349: - cold and warm paths when caching exists;
350: - median plus p95/max, not one lucky run;
351: - deterministic operation-count assertion when possible;
352: - repeated-event test for streaming/polling paths;
353: - no-op and unrelated-entity update tests;
354: - reference-stability test for unaffected buckets;
355: - when custom comparators change, tests proving both directions: unrelated or semantically equivalent updates preserve the boundary, while changes to comparator-gated identity, membership, content, and source semantics invalidate it;
356: - when memoized tree/list consumers change, same-ID replacements and rebuilt-container fixtures covering both semantic change and semantic equivalence;
357: - when virtualization changes, tests using the real scrolling ancestor that prove final-item/control reachability and stable scroll, focus, and interactions; include activation-boundary cases when such a boundary exists;
358: - failure, partial-data, empty-success, and stale-async-completion tests;
359: - memory/cache growth check for long-running paths;
360: - production build or equivalent runtime profile for UI interactions.
361: 
362: State what was not measured. Never claim a freeze is fixed from type-check and unit tests alone.
363: 
364: ## Revert What You Cannot Measure
365: 
366: A change that does not move its target metric is not a small win, a safety
367: improvement, or a cleanup. It is unvalidated complexity, and shipping it under
368: a performance rationale makes the next investigation harder by implying the
369: path was already optimized. Revert it and record the hypothesis as rejected.
370: 
371: This applies to a change whose benefit appears only in reasoning, one measured
372: against the wrong baseline, and one whose measured scenario turns out to behave
373: identically without it.
374: 
375: Report negative results explicitly. "Disabling this removed 40% of the
376: layerization, and the fix that preserved the visuals did not" is a finding, and
377: the next person needs it.
378: 
379: ## Know When To Stop
380: 
381: Compare the remaining cost against the user-facing budget, not against zero.
382: When the interaction already sits far inside budget, further optimization of
383: that path trades real regression risk for an invisible gain, and it displaces
384: work on the path the user actually reported. Say so and move on.
385: 
386: Cost that comes from intentional, user-visible behavior is not waste. Removing
387: it is a product decision, not a performance fix, and it needs the owner's
388: agreement rather than a quiet commit.
389: 
390: ## Hotfix Policy
391: 
392: Ship a bounded cache-only or local mitigation under deadline pressure only when:
393: 
394: - it measurably meets the user-facing budget at reported scale;
395: - invalidation and memory behavior are correct;
396: - semantics are unchanged or explicitly accepted;
397: - remaining complexity is documented as follow-up work.
398: 
399: If the interaction remains above budget, do not call the mitigation the completed performance fix.
400: 
401: ## Exit Checklist
402: 
403: - [ ] Measurement validity established: no throttling, instruments confirmed firing, workload comparable.
404: - [ ] Baseline captured from the unchanged build through the identical scenario.
405: - [ ] Exact interaction and production scale reproduced.
406: - [ ] Cost equation written and dominant multipliers removed.
407: - [ ] Sources of truth, completeness, and invalidation explicit.
408: - [ ] No broad subscription or render-time global scan on a high-frequency path.
409: - [ ] Unaffected references remain stable.
410: - [ ] Partial failure cannot trigger destructive cleanup.
411: - [ ] Representative benchmark meets the stated budget.
412: - [ ] Operation-count or repeated-event regression test prevents recurrence.
413: - [ ] Structural optimizations have transition-focused correctness coverage independent of performance measurements.
414: - [ ] When mount topology or activation boundaries change, instrumentation distinguishes those transitions from steady state.
415: - [ ] Every change retained is justified by a measured difference; unvalidated ones reverted and recorded as rejected.
416: - [ ] Flows that relied on the old timing retested after any change to when something happens.
417: - [ ] Remaining cost compared against the budget, and stopping justified when inside it.
````

## File: references/relay-transport/guide.md
````markdown
 1: ## Overview
 2: 
 3: The private relay carries all of a client's HTTP, SSE and WebSocket traffic through one end-to-end encrypted tunnel per client. Architecture: `packages/web/server/lib/relay/DOCUMENTATION.md`. Code: `packages/ui/src/lib/relay/` (client and shared, TS) and `packages/web/server/lib/relay/` (host, JS).
 4: 
 5: Load `ui-api-decoupling` when the change adds or alters a shared runtime API, URL/auth contract, bridge, proxy, or runtime-switch behavior. This skill owns relay mechanics; `ui-api-decoupling` owns the shared UI/runtime boundary.
 6: 
 7: ## The core mental model
 8: 
 9: - **The tunnel is transparent.** A feature should reach the server through the shared runtime transport (`runtimeFetch`, `openRuntimeWebSocket`) and never know whether it is direct or relayed. If a feature constructs its own `fetch`/`WebSocket` against a runtime URL, it bypasses the tunnel and breaks in relay mode.
10: - **Three transports behave differently over the tunnel:**
11:   - HTTP and SSE authenticate with the client's **bearer token** (a header). They "just work" through the tunnel for any allowlisted `/api/*`, `/auth/*`, `/health` path.
12:   - **WebSockets cannot send headers.** They authenticate with a short-lived **URL-scoped token** (`oc_url_token`) that must be minted first and passed as a query parameter. This is the source of most relay WS bugs.
13: 
14: ## WebSocket Endpoint Branch
15: 
16: Adding or porting a WS endpoint needs every step below, or it breaks over the relay:
17: 
18: 1. **Open it via `openRuntimeWebSocket`** (`packages/ui/src/lib/relay/runtime-socket.ts`), never `new WebSocket(...)` directly. A raw `new WebSocket` against a runtime URL fails in relay mode (the resolver yields a tunnel-virtual/custom-scheme URL the platform rejects — surfaced as "The string did not match the expected pattern").
19: 2. **Add the path to BOTH allowlists** (they are separate and both required):
20:    - Host tunnel dispatcher: `ALLOWED_WS_PATHS` in `packages/web/server/lib/relay/tunnel-host.js`.
21:    - URL-token auth gate: `isUrlAuthWebSocketPath` in `packages/web/server/lib/ui-auth/ui-auth.js` (otherwise the `oc_url_token` is refused for that path → 401).
22: 3. **Mint the URL token before connecting.** Call `refreshRuntimeUrlAuthToken()` and build the URL through the resolver's `websocket(...)` so `oc_url_token` is appended. SSE/HTTP do not need this; WS does.
23: 4. **Do not touch origin handling.** The host dials loopback and presents the trusted loopback origin (`http://127.0.0.1:<port>`) for every allowlisted WS path. Never rely on `window.location.origin`; in the iOS WKWebView it is `"null"` or empty for the custom scheme, so forwarding it produces a 403.
24: 5. **Test over the relay, not just direct/desktop.** A new WS may be the first WebSocket the mobile client runs through the tunnel (events are SSE-locked on Capacitor). Passing on desktop or a direct connection proves nothing about the relay path.
25: 
26: ## Wire Format And Codec Branch
27: 
28: - **Two implementations must stay byte-compatible.** Any wire-format, frame-type, handshake, or batching change must update both the TS implementation and the JS host mirror and keep `packages/web/server/lib/relay/cross-compat.test.js` green.
29: - **Frame types live in `protocol.ts`** and must match across `protocol.ts`, `tunnel-codec.ts`, and `tunnel-codec.js`. Adding a frame type without mirroring it corrupts the stream on one side.
30: - **Frame batching is capability-negotiated** in the handshake with a legacy fallback, so mixed client/host app versions still interoperate. Preserve the negotiation and the single-frame fallback; do not make batching unconditional.
31: - **The encrypted-frame counter/IV is per-direction and consecutive.** One encrypted WS message = one encrypt call = one counter tick, and the receiver rejects any counter other than the previous one plus one. Keep encrypt+send serialized per direction; do not reorder or parallelize it.
32: 
33: ## Runtime Transport Branch
34: 
35: - Relay mode routes through `runtime-switch` (activates the tunnel singleton), `runtime-fetch` (routes runtime requests through it), `runtime-url`/`runtime-socket` (tunnel-backed URLs/sockets), and `runtime-auth` (mints the URL token through the tunnel). When refactoring any of these, preserve the relay branch and the direct-URL/Electron-realtime-proxy branches — they must remain byte-identical in behavior for non-relay runtimes.
36: - **The host dispatcher never injects credentials.** Tunneled requests carry the client's own token; the server authenticates them. Do not add host-side auth shortcuts, and do not trust loopback source address as authentication (relay traffic arrives at loopback but represents remote clients).
37: 
38: ## Reconnect Branch
39: 
40: For indefinite SSE/WebSocket reconnect loops:
41: 
42: - Use exponential backoff based on consecutive failures, not a constant short delay.
43: - Use the long backoff cap while `navigator.onLine` is false or `document.visibilityState` is hidden.
44: - Treat permanent 4xx responses as long-backoff failures; keep 408 and 429 retryable.
45: - Make waits interruptible by `online`, visibility becoming visible, and the pipeline abort signal.
46: - Reset failure state only after a genuinely healthy connection.
47: 
48: Blind short retries on hidden, offline, unauthorized, or stale-path clients waste battery and flood server logs.
49: 
50: ## Measuring Relay Cost
51: 
52: The relay service is a Cloudflare Worker with one Durable Object per server (`apps/relay` in the `openchamber-website` repo). Billed duration comes from objects that stay awake, not from message count: hibernatable messages cost almost no duration, so a chatty idle client costs requests, while an object that stops hibernating costs duration.
53: 
54: - **Read activity per object** with the Cloudflare GraphQL dataset `durableObjectsPeriodicGroups` (`activeTime`, filtered by object name `relay-v1:<serverId>`). Data lands 10 to 20 minutes late, and per-minute figures are unreliable for small objects; compare hourly sums.
55: - **Measure a close or disconnect path in a lab.** Copy the relay's `src`, `wrangler deploy` it under another name (no D1 needed), and drive it with a Node host built on `host-client.js`. Simulate a peer that is gone by black-holing the socket's local port with `pf`, then read `activeTime` for that object. A `close()` from the object to a gone peer keeps it awake for minutes; a retire frame costs nothing.
56: - **See what a phone sends over the relay.** On a debuggable Android build, `adb forward tcp:9333 localabstract:webview_devtools_remote_<pid>` exposes the WebView over CDP. Frame stacks are useless because sends go through a batcher; patch `TextEncoder.prototype.encode` in the page instead, since tunnel request heads are JSON carrying `path`.
57: - **A test host beside the desktop app**: run a server with a scratch `OPENCHAMBER_DATA_DIR` and `OPENCHAMBER_RELAY_HOST=on`, with every inherited `OPENCHAMBER_*` unset (otherwise pairing answers "UI authentication required"). Create a relay-only pairing with `POST /api/client-auth/pairing/sessions` and body `{"includeRelay":true,"includeDirect":false}`, and render its payload as a QR (`connectionPayload.ts` plus `qrcode`).
58: - The host client logs every control and data socket close with its code and lifetime at info level (`[Relay] ... socket closed`, `~/Library/Logs/OpenChamber/main.log` on desktop): a run of short lifetimes is a reconnect loop.
59: 
60: ## Verification
61: 
62: - Exercise the real auth and origin gates. An end-to-end test whose stub server accepts any WS upgrade will pass while the real server rejects it. When writing a relay integration test, mirror the real gates (`ensureSessionToken` via `oc_url_token`, `isRequestOriginAllowed`) or run against the real server pieces.
63: - Run `node --check` on changed JS host files; `check:changed` does not cover them.
64: - Run relay tests per file (`bun test <file>`); the suite has order sensitivity.
65: 
66: Completion requires every applicable branch above: WS path allowlists/auth/origin and real relay exercise; mirrored TS/JS wire changes with cross-compat coverage; preserved direct and relay runtime branches; or reconnect pacing under offline, hidden, permanent-failure, recovery, and abort conditions.
````

## File: references/serve-sim/guide.md
````markdown
 1: # serve-sim
 2: 
 3: ## Scripted Workflow
 4: 
 5: Run the discrete scripts from the repository root:
 6: 
 7: 1. Build the simulator app:
 8:    ```sh
 9:    bun run mobile:build:ios:simulator
10:    ```
11: 
12:    The script runs `pod install` twice and can re-resolve pods, which changes `packages/mobile/ios/App/Podfile.lock` (GoogleUtilities 8.1.4 → 8.1.5 once). Unless the change is about pods, copy the lockfile to a snapshot of its own before building (`snap=$(mktemp) && cp packages/mobile/ios/App/Podfile.lock "$snap"`; a fixed path would collide with another worktree's build), and afterwards, if the build changed the file, copy `"$snap"` back, then delete `"$snap"`. Never `git checkout` or `git restore` the file: it may hold another session's or the maintainer's uncommitted edits, and the snapshot keeps them.
13: 
14: 2. Boot if needed, install, and launch:
15:    ```sh
16:    bun run mobile:sim:run
17:    ```
18:    It reuses a simulator that is already booted; only when none is booted does it boot the one named `iPhone 17 Pro` (`packages/mobile/scripts/ios-sim.mjs`), which then has to exist. A fresh Xcode has no runtime and no devices. `xcrun simctl list runtimes` shows the installed runtimes; when none is there, `xcodebuild -downloadPlatform iOS` installs the one the selected Xcode ships with, and the list shows its identifier. Create the device with that identifier: `xcrun simctl create "iPhone 17 Pro" com.apple.CoreSimulator.SimDeviceType.iPhone-17-Pro <runtime identifier>`.
19: 
20: 3. Start the detached browser stream:
21:    ```sh
22:    bun run mobile:sim:serve
23:    ```
24:    Surface the returned JSON `url`; it is the only authoritative stream address.
25: 
26: 4. Stop helpers when finished unless the user asks to keep them running:
27:    ```sh
28:    bun run mobile:sim:kill
29:    ```
30: 
31: Completion means the app launched, the returned stream URL was surfaced, and requested interactions were verified.
32: 
33: ## Manual Controls
34: 
35: - Tap normalized coordinates: `bunx serve-sim tap 0.5 0.5`
36: - Type focused text: `bunx serve-sim type "hello"`
37: - Hardware home: `bunx serve-sim button home`
38: - Rotate: `bunx serve-sim rotate portrait`
39: - List streams: `bunx serve-sim --list -q`
40: - Accessibility tree: `curl http://localhost:3100/ax`
41: 
42: Run direct CLI commands from `packages/mobile`. `serve-sim` is installed in that package and is absent from the root `node_modules/.bin`.
43: 
44: Coordinates are normalized `0..1`, not pixels. Prefer `tap` for simple taps; do not emulate taps using separate `gesture` begin/end commands because that can register as long press.
45: 
46: If accessibility lookup cannot identify a target, report the missing target instead of guessing coordinates.
47: 
48: ## iPhone Duo (foldable)
49: 
50: - Runtime: the Duo-specific one (`xcodebuild -downloadPlatform iOS -buildVersion 27.2` gives `SimRuntime.iOS-27-2-iPhone19-4`). On the generic iOS 27.1 runtime AccessibilityUIServer crash-loops at launch and macOS shows endless crash dialogs.
51: - Xcode 27 has no Simulator.app; `DeviceHub.app` in `Xcode.app/Contents/Applications` replaces it.
52: - `bunx serve-sim fold <0..180>` sets the hinge; the stream shows the inner display. `simctl io <udid> screenshot --display=1` shoots the outer screen, `--display=3` the inner.
53: - `tap` and `type` reach the app only when folded. Unfolded, no touches arrive, so drive the WebView through lldb: attach to the app pid, `expr -l objc -- @import WebKit`, take the WKWebView at `[[[[[UIApplication sharedApplication] connectedScenes] anyObject] keyWindow] rootViewController] view]`, `evaluateJavaScript` a script that writes its result into `document.title`, then `po [webView title]`. The same route works on every simulator. `evaluateJavaScript` runs as a user gesture, so to see how an API behaves without a tap (`navigator.wakeLock` is refused then), make the call 12 seconds later from a timer.
54: - Geometry: safe-area insets top 0, right 84 (the status bar column), bottom 34; window 466×678 folded, 951×669 unfolded, which is the tablet layout (short side ≥ 600).
55: 
56: ## Preconditions
57: 
58: - macOS host.
59: - Xcode installed; use `DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer` if `xcode-select` points at CommandLineTools.
60: - Node 18+.
61: - At least one simulator can be booted with `xcrun simctl`.
````

## File: references/settings-ui-patterns/references/controls.md
````markdown
  1: # Settings Controls
  2: 
  3: Load `theme-system` for button/icon/color contracts and `locale-ui-patterns`
  4: for every visible or accessible string. All primitives/constants come from
  5: `packages/ui/src/components/sections/shared/SettingsSection.tsx` (+
  6: `SettingsInfoHint.tsx`).
  7: 
  8: ## Standard Sizes And Widths
  9: 
 10: One control size across Settings — `h-8`:
 11: 
 12: - `SelectTrigger`: `size={SETTINGS_SELECT_SIZE}` ('settings' → h-8, rounded-md, px-3).
 13: - Custom dropdown triggers (ModelSelector / AgentSelector): `SETTINGS_CUSTOM_TRIGGER_CLASS`.
 14: - Text `Input` next to dropdowns: `h-8 rounded-md px-3` (match the trigger footprint).
 15: - Icon action next to a control: `SETTINGS_ICON_BUTTON_CLASS`.
 16: 
 17: Widths are capped — never let controls span the pane:
 18: 
 19: - Field-row control cluster / stacked-field default cap: `max-w-[24rem]` (built into `SettingsStackedField`; use `SETTINGS_CONTROL_CLUSTER_CLASS` elsewhere).
 20: - Dropdown triggers hug their value, chevron right after it, up to a `ch`-based
 21:   cap where long values truncate (`SETTINGS_SELECT_ROW_TRIGGER_CLASS` in field
 22:   rows, `SETTINGS_SELECT_TRIGGER_CLASS` in stacked cells). A column of pickers
 23:   is ragged on purpose; never stretch a trigger to fill its column.
 24: - Genuinely full-width content (dialog textareas): opt out with `controlClassName="w-full max-w-none"`.
 25: 
 26: ## Field Rows
 27: 
 28: ```tsx
 29: <SettingsFieldRow
 30:   label={t('...label')}
 31:   info={t('...hint')}                 // helper text behind the info icon
 32:   settingsItem="page.some-setting"
 33: >
 34:   <Select …>
 35:     <SelectTrigger size={SETTINGS_SELECT_SIZE} className={SETTINGS_SELECT_ROW_TRIGGER_CLASS} aria-label={t('...aria')}>…
 36: ```
 37: 
 38: Use `SettingsStackedField` (label above control) inside `SettingsTwoColumn`
 39: cells or when the control is wide; same `info` / `settingsItem` props.
 40: 
 41: ## Boolean
 42: 
 43: For a self-explanatory enable/disable setting, use only a checkbox and label;
 44: no separate group title or description is needed.
 45: 
 46: ```tsx
 47: <SettingsCheckboxRow
 48:   checked={value}
 49:   onChange={setValue}
 50:   label={t('...label')}
 51:   ariaLabel={t('...aria')}
 52:   info={t('...explanation')}          // optional; see Description Policy
 53:   settingsItem="page.some-setting"
 54: />
 55: ```
 56: 
 57: Row click + keyboard toggling are built in. A visible `description` is only
 58: for text that must stay visible (warnings, dynamic status). It sits under the
 59: label, so text about one option never floats between two checkboxes. A
 60: disabled row dims its checkbox and label but keeps the description at full
 61: strength, since it usually says why the option is off. A line that holds a
 62: link (the Jev access note) goes in `footer`, which renders under the label but
 63: outside the clickable row, so the link is never a button inside a button.
 64: 
 65: ## Mutually Exclusive Options
 66: 
 67: Use radios for mutually exclusive modes, not independent checkboxes. Keep
 68: self-explanatory choices compact; a title or description is not mandatory.
 69: 
 70: When the skill's Description Policy calls for a visible explanation, wrap
 71: the controls in `SettingsControlGroup`: title, description, then options.
 72: Explain the choice once at group level. Use checkbox rows for independent
 73: choices and radio options for mutually exclusive choices. Group spacing is
 74: defined in `layout.md`.
 75: 
 76: ```tsx
 77: <SettingsControlGroup title={t('...group')} description={t('...description')}>
 78:   <SettingsRadioGroup aria-label={t('...group')}>
 79:     <SettingsRadioOption selected={…} onSelect={…} label={t('...')} ariaLabel={t('...')} />
 80:   </SettingsRadioGroup>
 81: </SettingsControlGroup>
 82: ```
 83: 
 84: Skip per-option descriptions when labels are self-explanatory. For short
 85: segmented choices use `SettingsChipGroup` (chips with `aria-pressed`) as the
 86: control of a `SettingsFieldRow`: label left, chips right, in the same column
 87: as the selects and steppers around it. The chip track is 32px, the height of
 88: every other settings control. Keep a radio list (under a `SettingsControlGroup`
 89: title) only when the option labels are long sentences, like the large-paste
 90: choices.
 91: 
 92: A sub-option that only matters while the option above it is on is indented
 93: under it (`ps-6`), like the reasoning options under "Show reasoning traces".
 94: 
 95: ## Numeric Value / Override
 96: 
 97: `NumberInput` inside `SETTINGS_NUMBER_STEPPER_ROW_CLASS`, with
 98: `SETTINGS_NUMBER_UNIT_CLASS` for the unit and an adjacent
 99: `SETTINGS_ICON_BUTTON_CLASS` reset button. Never flex-grow the stepper.
100: Optional overrides: empty means "inherit"; provide `fallbackValue`,
101: `onClear`, `emptyLabel="—"`.
102: 
103: ## Info Hints
104: 
105: `SettingsInfoHint` is the only info-icon implementation: it opens on hover
106: AND on click (touch devices have no hover), and closes on outside tap.
107: Prefer the `info` prop of the enclosing primitive; use the component
108: directly only next to raw labels/headings. Never build info icons from raw
109: `<Tooltip>` + `<Icon name="information">` — those don't work on mobile.
110: 
111: ## Mobile Constraints
112: 
113: - `packages/ui/src/styles/mobile.css` may force `.overflow-hidden` to scroll; use explicit x/y clipping only when required.
114: - Touch CSS enforces minimum button height. Do not put custom segmented buttons in a container too short for them.
115: 
116: ## Picker Rows
117: 
118: - Place icon/color palettes beneath their label.
119: - Keep option dimensions and gaps consistent.
120: - Use stable border/ring/background selection; avoid scale transforms that shift layout.
121: - A picker whose extra options come from extensions stays visible and disabled when none is installed: the row and its info hint are how users learn such extensions exist (Settings → OpenChamber Tools → Browser provider). Keep it when there is nothing to choose.
122: 
123: ## Dialogs
124: 
125: Dialogs reuse the same primitives (`SettingsCheckboxRow`,
126: `SETTINGS_FIELD_LABEL_CLASS`, `SettingsStackedField`) and the same sizes.
127: Dividers between dialog form groups are acceptable; wizard step
128: instructions guiding an active flow stay visible (not behind info).
````

## File: references/settings-ui-patterns/references/layout.md
````markdown
  1: # Settings Layout
  2: 
  3: All primitives and class constants below live in
  4: `packages/ui/src/components/sections/shared/SettingsSection.tsx` and
  5: `SettingsPageLayout.tsx`. Import them; never re-declare local equivalents.
  6: 
  7: ## Page Skeleton
  8: 
  9: ```tsx
 10: <SettingsPageLayout
 11:   title={t('settings.page.x.title')}
 12:   namedBySidebar
 13:   showSaveStatus
 14: >
 15:   <SettingsSection title={t('...sectionA')}>…</SettingsSection>
 16:   <SettingsSection title={t('...sectionB')}>…</SettingsSection>
 17: </SettingsPageLayout>
 18: ```
 19: 
 20: - `SettingsPageLayout` owns scrolling, page padding, the `@container` context, and the quiet save indicator (`showSaveStatus`).
 21: - A page opened from the settings sidebar passes `namedBySidebar` and no `description`: the sidebar already names it, so the title stays only for screen readers and focus, and only `headerEnd` actions show. A detail page (one agent, provider, server) keeps its visible title. A line the user must read (a consequence, a warning) goes into the content, not the page description.
 22: - Sections are set apart by space, as everywhere in the app: each one opens with the same gap (`pt-10`), and headings and that gap separate them without a rule. The layout drops the gap above the first section that renders, and a section that is the first child of its container takes none either, so a section that is first only in some runtimes needs no logic of its own. `divider` adds a rule above a section; it is off by default and rarely needed.
 23: - Section titles are real headers (L2). Do not nest an umbrella section around a list of `SettingsControlGroup`s when each group deserves its own header — promote groups to sections instead (see the Chat page precedent).
 24: 
 25: ## Hierarchy Levels
 26: 
 27: | Level | Component / class | Use |
 28: |---|---|---|
 29: | L1 | `SETTINGS_PAGE_TITLE_CLASS` (via `SettingsPageLayout`) | Page title |
 30: | L2 | `SettingsSection` title (`SETTINGS_SECTION_TITLE_CLASS`) | Section |
 31: | L3 | `SettingsControlGroup` title (`SETTINGS_GROUP_TITLE_CLASS`) | Sub-cluster inside a section |
 32: | L4 | `SETTINGS_FIELD_LABEL_CLASS` | Field / control labels |
 33: | Helper | `SETTINGS_HELPER_CLASS`, `SETTINGS_DESCRIPTION_CLASS` | Rare visible helper text (most goes behind `info`; see the skill's Description Policy) |
 34: 
 35: ## Navigation Placement
 36: 
 37: Sidebar groups are defined in `packages/ui/src/lib/settings/metadata.ts`; `pageOrder` in `SettingsView.tsx` sets their order.
 38: 
 39: Placement rules:
 40: 
 41: - **General** hosts app-level settings that don't belong to a feature page, in this order (see *Section Order*): desktop app (or mobile app in the phone app), OpenChamber Tools, password and network access (desktop) or passkeys (web), panels and links, quick access, OpenCode CLI binary, environment, files and editor, terminal, trusted app links, message stream transport, privacy.
 42: - Feature pages (Appearance, Chat, Sessions…) keep only settings about that feature. If a setting reads awkwardly on its page, move it to General rather than inventing a new page.
 43: - New pages need metadata, `pageOrder`, nav icon, `settings.page.<slug>.title/description` in every locale, and mobile whitelist (`MOBILE_SETTINGS_PAGES` in `MobileApp.tsx`) when relevant.
 44: 
 45: ## Section Order
 46: 
 47: Sections go in the order of what people open the page for, and that differs from how often they change a setting. LAN access is turned on once, but it is exactly what someone comes looking for to connect a phone, so it sits near the top of General.
 48: 
 49: - The page's own thing first: the switch or choice the page is named for (the desktop app on General, the theme on Appearance, default models on Sessions).
 50: - Then what people come looking for on purpose, then what is set once per device, then what is empty for most people, and diagnostics last (transport, prompt cache, privacy).
 51: - Related sections stay together as one block, ordered as a block.
 52: - Between two sections of equal pull, the short one goes above the large one: a large section above pushes the short one a screen down.
 53: - Sections that never render in the same runtime share one slot: network access (desktop only) and passkeys (web only) are both second on General.
 54: 
 55: Render sections as direct children of the page, without a wrapping element: the layout drops the gap above whichever section renders first in each runtime. A section joined to the one above it (Themes under Color mode) takes a shorter gap through `className` (`pt-4`).
 56: 
 57: ## Pages With Tabs
 58: 
 59: A page whose sections no longer read as one list splits into tabs under the
 60: page header: an active-pill `SortableTabsStrip` with `pillSize="form"` and
 61: `h-8`, then the tab's sections, the first without a gap above it. Chat (Messages,
 62: Composer, Assistance) and a project's page are the precedents. The tab lives in
 63: a small store outside the page (`chatSettingsTabs.ts`,
 64: `projectSettingsTabs.ts`) with a map from search item ids to tabs, and
 65: `SettingsView` opens the right tab before it highlights a search result or a
 66: Settings link target. A new searchable control on such a page gets an entry in
 67: that map; `ChatSettings.test.tsx` fails for a Chat item without one.
 68: 
 69: ## Browse Pages: Card Grid vs List
 70: 
 71: A page that browses things with a glanceable state (Providers, MCP, Plugins, Extensions)
 72: opens on a card grid from `shared/SettingsCards.tsx`: a dashed add card leads
 73: the grid, each card opens a detail screen with `SettingsBackButton`, and the
 74: page kind is `single`. The shown item is page-local or cleared on unmount, so
 75: every visit starts at the grid. Pages that edit long text (Agents, Commands,
 76: Skills, Snippets, Magic Prompts) keep the `split` list-plus-editor layout; a list
 77: that can grow long filters with `SettingsSidebarSearch`. Card chrome lives only in the shared
 78: card components; section content inside a detail screen stays flat.
 79: 
 80: ## Responsiveness: Container Queries
 81: 
 82: The settings pane is far narrower than the viewport (3-pane dialog). All
 83: pane content responds to the pane via container queries — `@xl:` (36rem) and
 84: `@3xl:` (48rem) — never viewport `sm:`/`lg:`. `SettingsPageLayout` provides
 85: the `@container` scope; `SettingsFieldRow`, `SettingsTwoColumn`, and the
 86: trigger-width constants already carry the right variants.
 87: 
 88: Exception: `SettingsView` navigation chrome (outside the pane) uses viewport
 89: `sm:` to give phones 44px touch rows and plain `bg-background`; keep that
 90: pattern when touching nav.
 91: 
 92: ## Spacing
 93: 
 94: - Sections own vertical rhythm: the gap above each one (`pt-10`) comes from `SettingsSection`; no rule between them.
 95: - Field rows stack with no spacing of their own: `SettingsFieldRow` carries its padding, so rows of 32px controls sit 8px apart and every label keeps one rhythm. Wrap a run of field rows in a plain `<div>`; never put a checkbox between them (a choice among a few is chips in a field row, see `controls.md`).
 96: - Inside a section, a run of field rows and a run of checkboxes are separate blocks with `space-y-3` (or `space-y-4`) between them.
 97: - Stacked fields inside a column: `SETTINGS_FIELDS_STACK_CLASS` (`space-y-4`).
 98: - Checkbox/radio lists: `SETTINGS_OPTION_STACK_CLASS` (`space-y-1.5`).
 99: - Groups requiring a title and visible description: separate them from preceding controls with `space-y-6` on the parent. Keep simple checkbox/radio lists compact. The title sits closer to its own description and controls than to the preceding group; use `SettingsControlGroup`'s internal spacing.
100: - Two-column areas: `SettingsTwoColumn` (`@3xl:grid-cols-2`); use `SettingsStackedField` inside cells (a `SettingsFieldRow` overflows half-width columns).
101: - No elevated backgrounds, rounded rows, or hover fills without explicit UX value.
````

## File: references/settings-ui-patterns/references/search.md
````markdown
 1: # Settings Search
 2: 
 3: Settings search uses an explicit registry; it does not scrape JSX.
 4: 
 5: ## Required Integration
 6: 
 7: - Add/update items in `packages/ui/src/lib/settings/search.ts`.
 8: - Add a matching `data-settings-item="..."` anchor to the rendered setting — shared primitives take it via their `settingsItem` prop.
 9: - Use localized labels/descriptions from every `packages/ui/src/lib/i18n/messages/*.settings.ts` dictionary.
10: - For a new top-level page, add metadata in `packages/ui/src/lib/settings/metadata.ts` and searchable content unless the page is purely navigational; also extend `pageOrder`/nav icon in `SettingsView.tsx` and `MOBILE_SETTINGS_PAGES` in `MobileApp.tsx` when the page applies to mobile.
11: - When a control moves between pages (e.g. into General), update the registry item's `page` — item `id`s stay stable even if they carry the old page prefix.
12: 
13: ## Registry Rules
14: 
15: - Index stable controls, section headers, and static create/connect actions.
16: - Use IDs matching page and target, such as `appearance.language`.
17: - Prefer the visible label key as `titleKey`.
18: - Add `descriptionKey` only when it improves context.
19: - Add useful synonyms/acronyms as keywords.
20: - Do not generate items for dynamic entities such as individual agents, providers, projects, skills, hosts, or sessions.
21: - Generated items are fine for a fixed list the app defines: every in-app shortcut on the Shortcuts page comes from the shortcut schema (`shortcutSearchItemId`), so a new customizable action is searchable by its own label with no registry edit.
22: 
23: ## Conditional Targets
24: 
25: - Do not index a target hidden behind selected-entity state unless search selection prepares that state first.
26: - Keep item `isAvailable` identical to actual render visibility.
27: - Put page-level availability in `metadata.ts` and item-specific guards in `search.ts`.
28: - Distinguish desktop shell from local desktop origin when the feature requires local privileges.
29: - For split pages, index predictable static surfaces and update `prepareSettingsSearchTarget` when a result must open a draft/editor before highlighting.
30: 
31: ## Highlight Anchor
32: 
33: - Put `data-settings-item` on the smallest stable container that visually owns the setting.
34: - Do not add layout-only wrappers solely for search.
35: - Keep highlight styling token-based and subtle; it lives under `[data-settings-search-highlight="true"]` in `packages/ui/src/index.css`.
36: 
37: ## Audit
38: 
39: - Every registry ID has a matching anchor.
40: - Every title/description key exists in every Settings locale.
41: - Every non-navigational page has appropriate coverage.
42: - Search visibility matches platform/runtime/mobile rendering.
43: - Conditional state is prepared before highlight.
44: - Empty-query Settings navigation remains unchanged.
````

## File: references/settings-ui-patterns/guide.md
````markdown
  1: # Settings UI Patterns
  2: 
  3: ## Required Companion Skills
  4: 
  5: - Load `theme-system` for colors, buttons, icons, and visual states.
  6: - Load `openchamber-ui-guidance` for depth, surfaces, layout stability, sizing and composition.
  7: - Load `locale-ui-patterns` for every visible string, tooltip, placeholder, and accessible label.
  8: - Load `ui-api-decoupling` when a setting reads/writes runtime data or adds a capability, and write the surface list from its *Name The Surfaces Before Editing* step before adding or moving a settings page: a page that exists on desktop and is unreachable on a phone is the common way this goes wrong.
  9: 
 10: ## Canonical Direction
 11: 
 12: Settings are built from the shared primitives in
 13: `packages/ui/src/components/sections/shared/SettingsSection.tsx`,
 14: `SettingsPageLayout.tsx`, and `SettingsInfoHint.tsx`. Never hand-roll page
 15: chrome, section headers, field rows, checkbox rows, or info tooltips with raw
 16: divs — use the primitives, and extend them (in the shared file) when a new
 17: shape is genuinely missing.
 18: 
 19: - Flat hierarchy through spacing and typography; no boxed backgrounds or row chrome. Card grids are the one exception, for browse pages (see `references/layout.md`).
 20: - Secondary helper text is hidden behind an info icon (`info` prop) by default; the default view stays quiet.
 21: - Controls have one standard size (`h-9` / select `size="settings"`) and capped widths — no full-bleed inputs.
 22: - Layouts respond to the settings pane width via container queries (`@xl:` / `@3xl:`), never viewport `sm:`/`lg:` breakpoints (the pane is much narrower than the viewport inside the dialog).
 23: - Checkbox/radio state comes before labels; selected states are subtle.
 24: 
 25: ## Keep A Page From Turning Into A List
 26: 
 27: Pages grow one control at a time, and each addition looks fine alone; the
 28: mess shows up as a whole. When adding to a page, read the page, not only the
 29: spot you add to:
 30: 
 31: - A section holds one topic a user would name ("Terminal", "Sending"). A new
 32:   setting goes into the section it belongs to, or starts its own; never append
 33:   it to whatever section is last or nearest.
 34: - One row kind per run: field rows together, checkboxes together. A field row
 35:   (label + select, stepper, chips) between checkboxes is the clearest sign of
 36:   a page that needs regrouping.
 37: - Same shape for the same kind of choice: a short enum is chips in a field
 38:   row everywhere, never radios on one page and chips on the next.
 39: - A text line belongs to one option and sits under its label (`description`,
 40:   `footer`), never loose between two rows.
 41: - A new section goes where *Section Order* in `references/layout.md` puts it, which is rarely the bottom.
 42: - When a page passes about four sections or a scroll of mixed topics, split it
 43:   into tabs (`references/layout.md`, Pages With Tabs) rather than adding more.
 44: 
 45: ## Load References By Task
 46: 
 47: | Task | Required reference |
 48: |---|---|
 49: | Page skeleton, sections and their order, hierarchy, nav placement, spacing, columns, responsiveness | `references/layout.md` |
 50: | Field rows, checkboxes, radios, chips, selects, inputs, numeric steppers, info hints | `references/controls.md` |
 51: | Adding/moving controls, pages, availability, anchors, or search entries | `references/search.md` |
 52: 
 53: Load each reference whose task branch applies; reference loading is complete when layout, control, and search implications are each classified.
 54: 
 55: ## Quick Primitive Selection
 56: 
 57: | Need | Shared primitive |
 58: |---|---|
 59: | Page wrapper (title, description, save status, scrolling, `@container`) | `SettingsPageLayout` |
 60: | Titled block, set apart by space | `SettingsSection` |
 61: | Label left / control right | `SettingsFieldRow` |
 62: | Label above control (two-column cells, wide controls) | `SettingsStackedField` |
 63: | Boolean | `SettingsCheckboxRow` |
 64: | Mutually exclusive list | `SettingsRadioGroup` + `SettingsRadioOption` |
 65: | Short segmented options | `SettingsChipGroup` |
 66: | Sub-cluster with a quiet L3 title inside a section | `SettingsControlGroup` |
 67: | Two-column area on wide panes | `SettingsTwoColumn` |
 68: | Helper text on demand (hover + tap) | `info` prop or `SettingsInfoHint` |
 69: 
 70: Do not introduce raw `<Tooltip>`-based info icons.
 71: 
 72: ## Description Policy (info hints)
 73: 
 74: - Explanatory prose goes behind the info icon via the `info` prop by default.
 75: - An info hint is one or two short sentences that add what the label or summary does not say. It names no list of every action and carries no caveat that stopped being true.
 76: - When labels alone cannot explain the differences, consequences, or conditions needed to choose a setting, use a title, a visible description, then checkbox or radio controls. Option lists whose labels already read as complete choices (large-text paste modes, send shortcut) keep the explanation behind `info` even when it carries an exception. Having multiple options or a group title alone does not require a description; see `references/controls.md` for composition.
 77: - Stays visible: security/data-loss warnings, destructive consequences, required syntax/placeholder lists the user reads while typing, dynamic status, empty states, validation errors, active-flow wizard instructions.
 78: - Mixed text: keep the warning sentence visible, move the explanation to `info`.
 79: 
 80: ## Save Feedback
 81: 
 82: `SettingsPageLayout showSaveStatus` renders the shared quiet indicator: success is silent, "Saving…" appears only past ~500 ms, failures show "Save failed". Anything persisted through `updateDesktopSettings` reports automatically; page-specific APIs must call `reportSettingsSaveState` from `@/lib/persistence`. Never add per-page save badges or success toasts for ordinary setting writes.
 83: 
 84: The OpenCode configuration pages autosave by their own contract (`components/sections/DOCUMENTATION.md`, *Autosave*) and never use this indicator.
 85: 
 86: ## Settings Search Contract
 87: 
 88: Every stable Settings control addition or move must consider search in the same change:
 89: 
 90: - explicit registry item in `packages/ui/src/lib/settings/search.ts` when searchable;
 91: - matching `data-settings-item` anchor (primitives accept `settingsItem`);
 92: - localized title/description keys;
 93: - availability matching actual render conditions;
 94: - when a control moves to another page, update the item's `page` too.
 95: 
 96: Dynamic entity rows normally are not indexed. Load `references/search.md` for exact rules.
 97: 
 98: ## Completion Criteria
 99: 
100: - Built from shared primitives; no ad-hoc page/section/row markup.
101: - Description placement follows the policy above; warnings/syntax/status remain visible.
102: - Container-query (`@xl:`/`@3xl:`) responsiveness — no viewport breakpoints in pane content.
103: - Controls use the standard size and width caps; no stretched full-width inputs.
104: - Search registry, anchor, page, localization, and availability agree.
105: - Nearby Settings precedent and relevant tests remain consistent.
````

## File: references/sync-state-invariants/guide.md
````markdown
  1: # Sync State Invariants
  2: 
  3: ## Required Context
  4: 
  5: Read `packages/ui/src/sync/DOCUMENTATION.md` and the nearest owning module documentation before editing. Context gathering is complete when every changed state has an identified owner, authority, scope, and lifecycle.
  6: 
  7: Before editing behavior a user can reach, write the surface list (`ui-api-decoupling`, *Name The Surfaces Before Editing*). State that reconciles differently per runtime is a parity decision, not an implementation detail.
  8: 
  9: ## Sources Of Truth
 10: 
 11: Classify every input before deriving state:
 12: 
 13: | Input | Valid use |
 14: |---|---|
 15: | Directory child store | Live per-directory session/message/status/permission state |
 16: | Global sessions store | Complete global active/archived cache and retention/sidebar coverage |
 17: | Persisted history/cache | Startup continuity and context restoration, never proof of current activity |
 18: | Optimistic shadow state | Temporary UI continuity until authoritative reconciliation |
 19: 
 20: Give each state and its invariants one owner. Callers request domain transitions from that owner; they do not inspect one field, mutate another collection, and repair status externally. Split ownership only when the states have genuinely independent lifecycles.
 21: 
 22: Represent mutually exclusive lifecycle states with discriminated unions or equally precise contracts. Avoid boolean/nullable field combinations that permit impossible states. Reject invalid transitions at the owning boundary so downstream reducers and effects receive trusted state.
 23: 
 24: ## Failure Is Not Empty
 25: 
 26: Any authoritative loader whose result can replace, delete, or clear state must distinguish failure from successful empty data.
 27: 
 28: Use an existing pattern:
 29: 
 30: - Throw when an outer logical block can catch and preserve prior state.
 31: - Return `T | null` when follow-up work must continue and `null` exclusively means fetch failure.
 32: 
 33: Never swallow an SDK/API error into `[]`, `{}`, or another valid empty success. Verify that callers skip destructive replacement after failure.
 34: 
 35: Track completeness at the smallest entity/scope. One failed project or directory blocks destructive work for itself, not for unrelated complete scopes.
 36: 
 37: Inferring destructive cleanup from disappearance between snapshots requires an established authoritative baseline. This is separate from applying a complete snapshot whose contract explicitly authorizes first-load replacement.
 38: 
 39: - Never infer a disappearance event from the first snapshot, startup-empty state, filtered/visible subsets, or partially loaded scopes.
 40: - Compare two complete authoritative snapshots from the same runtime and logical scope before treating disappearance as removal.
 41: - Key disappearance by stable entity identity. Owner, directory, grouping, category, or presentation moves are not deletion unless the authoritative contract says so.
 42: - Reset the baseline when runtime identity or authoritative scope changes.
 43: - Prefer explicit deletion events; snapshot-difference cleanup is a fallback that requires completeness guarantees.
 44: 
 45: ## Live And Historical State
 46: 
 47: - Scope delayed-live fallbacks to the active entity, never widen them to arbitrary historical records, and clear them when authoritative state arrives.
 48: - Do not let stale persisted data keep a fallback active indefinitely.
 49: - Define field precedence when global and local/live snapshots feed the same view.
 50: - Use one ordering/rank source for all views of the same entities.
 51: 
 52: ## Event Reducers
 53: 
 54: - Make the valid transition path explicit and flat. Return early for irrelevant entities and semantic no-ops; assert or reject transitions that violate an established invariant.
 55: - Clone only fields the event mutates; preserve every unrelated reference.
 56: - Return no change for semantically identical events.
 57: - Reject stale async/event completions using generation or authoritative timestamps.
 58: 
 59: For streaming-frequency work, also load `performance-engineering`.
 60: 
 61: ## Polling And Bootstrap
 62: 
 63: - Preserve rich fields when lightweight polling omits them.
 64: - Use cheap change detection before heavy per-directory fetches.
 65: - Refresh only directories already running: the selected one and those an event names. Every OpenCode read of a directory starts it with its MCP servers (`opencode-v2`), so a refresh over every store is a fan-out.
 66: - Treat startup 502/503 as transient with bounded retry/recovery.
 67: - A retry loop requires a real failure signal; swallowed errors disable retries.
 68: - Preserve previous authoritative state during transient bootstrap/reconnect failures.
 69: - Distinguish stale-scope rejection from same-scope mutation reconciliation. A generation token rejects obsolete owners but does not protect mutations made while a still-valid request is in flight.
 70: - Capture a mutation revision when an authoritative load or persisted hydration starts. At commit time, read current state and preserve or overlay entity mutations newer than that revision.
 71: - Record removals as mutations even when the entity is already absent, so an in-flight response cannot resurrect it.
 72: - Return committed reconciled state, not the raw fetched snapshot, when callers depend on the result.
 73: 
 74: ## Optimistic Updates
 75: 
 76: - Insert optimistic data into the visible store and a separate shadow tracker.
 77: - Use client-generated IDs accepted and echoed by the server to reconcile in place.
 78: - Remove optimistic data from both visible and shadow state on failure.
 79: - Reconcile deterministically on authoritative fetch/event; do not guess from unrelated events.
 80: - Stabilize callbacks stored in module-level refs to avoid effect loops.
 81: 
 82: ## Session And Queue Consistency
 83: 
 84: - Capture provider, model, agent, variant, and other send configuration when queueing.
 85: - Do not re-resolve queued configuration from mutable current state at send time.
 86: - Preserve server-backed attachments and convert paths at the transport boundary.
 87: - Pass a directory hint when a newly created session is not indexed yet.
 88: - Read mutable current directory at call time; never cache it in a long-lived closure.
 89: 
 90: ## Cache And Lifecycle
 91: 
 92: - Match session-store limits to loaded data before events can trigger trimming.
 93: - Invalidate message/prefetch/file caches on mutation and session eviction.
 94: - Key runtime-scoped caches by runtime identity when IDs or paths can collide.
 95: - Clean optimistic and local cache state after partial failures.
 96: 
 97: ### Never Evict What Is In Use
 98: 
 99: An entry acquired during render but protected only after commit is unprotected
100: for the whole render pass. Eviction that runs on acquisition therefore disposes
101: entries that are actively mounting; the next render recreates them in a loading
102: state, which issues another fetch, which repeats forever. The symptom is an
103: endless request loop and sawtoothing listeners, heap, and CPU, and it appears
104: only once live entries outnumber the limit, so it never reproduces on a small
105: workspace.
106: 
107: - Define what protects an entry from eviction, and prove that protection is in
108:   place before eviction can observe the entry, not one commit later.
109: - Treat capacity as a soft target. Overflowing briefly is always cheaper than
110:   evict/recreate cycles; bound the cache with idle-time eviction instead.
111: - Never run an eviction scan on the acquisition path. Coalesce it into one
112:   deferred pass so a render mounting many entries scans once, not once per
113:   entry.
114: - Keep explicit lifecycle edges, such as the last consumer releasing an entry,
115:   synchronous. Deferring those changes an observable contract.
116: - Raising a limit is a workaround, not a fix. It relocates the cliff and hides
117:   the loop from everyone whose workload is smaller than the new number.
118: 
119: ## Persisted Snapshot Ordering
120: 
121: When state exists in memory and one or more persistent stores, define an explicit authority and ordering protocol:
122: 
123: - Preserve mutation order independently per owner by serializing writes or attaching monotonic revisions and rejecting stale writes. Do not rely on uncontrolled wall-clock timestamps.
124: - Capture runtime/owner identity with every debounced or asynchronous operation and verify it again before commit.
125: - Pending writes must complete against their captured owner, drain before an owner switch, or be canceled only under an explicit durability/data-loss contract. Apply the strongest available guarantee at page hide/freeze and shutdown boundaries.
126: - Distinguish a missing snapshot, authoritative empty data, read failure, and malformed data; validate payload shape before granting authority.
127: - Define retention explicitly; never silently evict older owner namespaces unless bounded retention and resulting data loss are intentional contracts.
128: 
129: ## Verification
130: 
131: Cover every applicable lifecycle branch, not only static state. Verification is complete when failure cannot masquerade as empty success, stale or partial data cannot cause destructive replacement, and each transition remains with its owner:
132: 
133: - fresh bootstrap and successful empty result;
134: - fetch failure preserving prior state;
135: - reconnect/retry and stale completion;
136: - repeated/no-op/out-of-order events;
137: - optimistic success, reconciliation, and rollback;
138: - create, stream, abort, permission, archive/delete, and revisit when session behavior changes;
139: - partial multi-directory/project failure;
140: - runtime or worktree switch with dynamic directory resolution.
141: - snapshot-difference cleanup establishing its first authoritative baseline without deletion, then cleaning a later authoritative disappearance exactly once;
142: - identity-preserving moves/category changes and runtime/scope changes resetting cleanup baselines;
143: - create, update, move, archive, and delete mutations surviving responses started before those mutations;
144: - missing versus empty persistence, malformed payloads, out-of-order writes, hydration races, and lifecycle durability behavior.
````

## File: references/theme-system/references/adding-themes.md
````markdown
 1: # Adding Themes
 2: 
 3: ## Custom Themes (User)
 4: 
 5: User themes are JSON files in `~/.config/openchamber/themes/`, loaded without a rebuild; the format is in `docs/CUSTOM_THEMES.md`.
 6: 
 7: ## Built-in Themes (Development)
 8: 
 9: ### 1. Create JSON Files
10: 
11: Add to `packages/ui/src/lib/theme/themes/`:
12: - `<id>-light.json`
13: - `<id>-dark.json`
14: 
15: Use existing themes (e.g., `flexoki-dark.json`) as reference for the full structure.
16: 
17: Read `packages/ui/src/lib/theme/DOCUMENTATION.md` before changing the format or
18: its consumers. JSON stores authored colors and exceptions; `requireTheme`
19: resolves the complete runtime palette. Keep syntax inheritance in `syntax.ts`.
20: 
21: ### 2. Register in presets.ts
22: 
23: ```typescript
24: import { requireTheme } from '../definition';
25: import mytheme_light_Raw from './mytheme-light.json';
26: import mytheme_dark_Raw from './mytheme-dark.json';
27: 
28: export const presetThemes: Theme[] = [
29:   // ... existing themes
30:   mytheme_light_Raw,
31:   mytheme_dark_Raw,
32: ].map(requireTheme);
33: ```
34: 
35: ### 3. Validate
36: 
37: Run `bun run build`; the JSON is imported at build time.
38: 
39: ### Judging a palette
40: 
41: - Status colours keep their everyday meaning in light and dark variants: success green, info blue, error red, warning amber. Tune the shade to its background, not the hue family.
42: - Contrast numbers only point at candidates; the verdict comes from the real UI: body text, bold chat text and borders on the canvas, the sidebar and elevated surfaces. Built-ins share one target: body text about 15.4:1 in dark and 13:1 in light, secondary text about 6:1, reached by moving OKLab lightness only so hue holds. Bold uses the body color, so leave `markdown.bold` out. Catppuccin stays on its official palette.
43: 
44: ## Authoring Tools
45: 
46: Both do the mechanical work of steps 1–2 and are run by hand:
47: 
48: - `node scripts/convert-vscode-theme.cjs <vscode-theme.json>` converts a VS Code
49:   theme with the same importer as Settings and registers its compact definition
50:   in `presets.ts`. It also accepts Zed input, normalized through that importer.
51: - `node scripts/harmonize-theme.mjs <theme.json> [--write]` aligns accent roles
52:   to one chroma/lightness target in OKLCH so borrowed colors read as one family.
53: 
54: ## Key Files
55: 
56: - Theme types: `packages/ui/src/types/theme.ts`
57: - Presets: `packages/ui/src/lib/theme/themes/presets.ts`
58: - Example: `packages/ui/src/lib/theme/themes/flexoki-dark.json`
59: - Custom themes doc: `docs/CUSTOM_THEMES.md`
````

## File: references/theme-system/references/icons.md
````markdown
 1: # Icon System
 2: 
 3: ## Contract
 4: 
 5: Use `Icon` from `@/components/icon/Icon` and `IconName` from `@/components/icon/icons`. Do not import icon components directly from `@remixicon/react`.
 6: 
 7: ```tsx
 8: import { Icon } from '@/components/icon/Icon';
 9: import type { IconName } from '@/components/icon/icons';
10: 
11: <Icon name="arrow-down-s" className="size-4" />
12: ```
13: 
14: `Icon` has no `size` prop. Size it with classes.
15: 
16: ## Naming
17: 
18: Follow the naming rules in `packages/ui/src/components/icon/README.md`.
19: 
20: ## Config Values
21: 
22: Store icon names, not component references:
23: 
24: ```tsx
25: const items: Array<{ icon: IconName }> = [{ icon: 'stack' }];
26: 
27: return <Icon name={items[0].icon} className="size-4" />;
28: ```
29: 
30: Use literal inference (`as const`) only when the surrounding type does not already provide `IconName`.
31: 
32: ## Adding An Icon
33: 
34: 1. Use the correct kebab-case name in source.
35: 2. Type non-JSX values as `IconName`.
36: 3. Run `bun run icons:generate`.
37: 4. Inspect generated changes and run relevant type-check/build validation.
38: 
39: Never edit `packages/ui/src/components/icon/sprite.ts` manually. The generator scans source usages, maps names to Remixicon, and regenerates the sprite.
40: 
41: ## Provider Marks
42: 
43: A Git host or other provider mark (the `icon.path` in a server provider descriptor such as `packages/web/server/lib/forgejo/descriptor.js`) is the provider's real logo, redrawn in the line style of the other provider marks, never a generic drawing of what the name suggests:
44: 
45: - monochrome `currentColor`, a 24x24 box with about 2px inset, line weight about 2px like Remixicon;
46: - readable at 16px: simplify detail when it blurs (Gerrit's mark keeps one -/+ pair instead of two);
47: - when the logo's license requires attribution, credit it in a comment beside the path (Forgejo: CC BY-SA 4.0, by Caesar Schinas).
48: 
49: Gitea's teacup is OpenChamber's own drawing, not Gitea's logo; replacing it is an open product question.
50: 
51: ## Key Files
52: 
53: - Component: `packages/ui/src/components/icon/Icon.tsx`
54: - Types: `packages/ui/src/components/icon/icons.ts`
55: - Generated sprite: `packages/ui/src/components/icon/sprite.ts`
56: - Generator: `scripts/generate-icon-sprite.mjs`
57: - Documentation: `packages/ui/src/components/icon/README.md`
````

## File: references/theme-system/references/tokens-and-examples.md
````markdown
  1: # Theme Tokens And Examples
  2: 
  3: ## Token Families
  4: 
  5: ### Surface
  6: 
  7: | Token | Usage |
  8: |---|---|
  9: | `surface.background` | Main app background |
 10: | `surface.elevated` | Inputs, cards, dialogs, dropdowns, popovers |
 11: | `surface.elevatedForeground` | Text and neutral controls on elevated surfaces |
 12: | `surface.muted` | Secondary backgrounds and sidebars |
 13: | `surface.foreground` | Primary text |
 14: | `surface.mutedForeground` | Secondary text and hints |
 15: | `surface.subtle` | Quiet, non-interactive background accents |
 16: 
 17: ### Interactive
 18: 
 19: | Token | Usage |
 20: |---|---|
 21: | `interactive.border` | Default borders |
 22: | `interactive.hover` | Hover on clickable elements only |
 23: | `interactive.active` | Pressed interaction state |
 24: | `interactive.selection` | Active/selected items |
 25: | `interactive.selectionForeground` | Text on selection |
 26: | `interactive.focusRing` | Focus indicators |
 27: 
 28: ### Status
 29: 
 30: - `status.error`: errors and validation failures
 31: - `status.warning`: cautions
 32: - `status.success`: successful outcomes
 33: - `status.info`: informational feedback
 34: 
 35: Each family may expose foreground, background, and border variants.
 36: 
 37: `status.*Foreground` is text on a solid status fill. On a tinted status background,
 38: use the computed `--status-error-text`, `--status-warning-text`,
 39: `--status-success-text` or `--status-info-text`. Tinted buttons use the shared
 40: Button variants, whose labels are contrast-adjusted independently of the fill.
 41: 
 42: ### Primary
 43: 
 44: - `primary.base`: primary CTA
 45: - `primary.hover`: primary hover
 46: - `primary.foreground`: content on primary
 47: 
 48: Primary means "act"; selection means "currently active."
 49: 
 50: ### Syntax
 51: 
 52: Use `syntax.*` for code display: backgrounds/text, keywords, strings and diff highlights. Agent and Git-identity markers may reuse the palette to distinguish entities; those colors carry no status meaning. Layout surfaces, borders and interaction states use their own roles.
 53: 
 54: Build's agent identity intentionally stays on `status.success`. Reserve that
 55: visible color when allocating syntax colors to other agents.
 56: 
 57: ## Usage
 58: 
 59: Utility classes:
 60: 
 61: ```tsx
 62: <div className="bg-[var(--surface-elevated)] text-foreground" />
 63: <button className="hover:bg-interactive-hover" />
 64: ```
 65: 
 66: Resolved values:
 67: 
 68: ```tsx
 69: const { currentTheme } = useThemeSystem();
 70: 
 71: <Chart color={currentTheme.colors.status.error} />
 72: ```
 73: 
 74: ## Common Patterns
 75: 
 76: ### Input Area
 77: 
 78: ```tsx
 79: <div className="bg-[var(--surface-elevated)]">
 80:   <textarea className="bg-transparent" />
 81:   <div className="bg-transparent">...</div>
 82: </div>
 83: ```
 84: 
 85: Input footers stay transparent over the elevated input surface.
 86: 
 87: Inputs, cards, dropdowns and dialogs use the elevated role. Component-level
 88: opacity is allowed; it changes the strength of the same semantic surface.
 89: 
 90: `oc-surface-elevated` establishes the elevated text context for children that use
 91: `text-foreground`. Glass popovers, tooltips and composers do this automatically,
 92: as do the semantic `bg-surface-elevated`, `bg-card` and `bg-popover` classes.
 93: An opaque `bg-background` or `bg-surface-background` restores canvas text.
 94: Use `oc-surface-code` for code text and `syntax.background` for its painted body.
 95: Fields retain their elevated base on hover and layer `interactive.hover` over it;
 96: `subtle` is neither hover nor disabled state. Dividers use `interactive.border`.
 97: 
 98: Depth, borders, surface classes (`oc-raised`, `oc-field`, `oc-tile*`,
 99: `oc-glass-floating`, …) and keyboard focus without rings belong to
100: `openchamber-ui-guidance` (`references/surfaces.md`); this file covers only the
101: tokens underneath them.
102: 
103: ### Active Item
104: 
105: ```tsx
106: <button className={isActive
107:   ? 'bg-interactive-selection text-interactive-selection-foreground'
108:   : 'hover:bg-interactive-hover'
109: } />
110: ```
111: 
112: ### Error Feedback
113: 
114: ```tsx
115: <div className="bg-[var(--status-error-background)] text-[var(--status-error-text)]" />
116: ```
117: 
118: ### Neutral Card
119: 
120: ```tsx
121: <section className="bg-[var(--surface-elevated)] text-foreground">
122:   <p className="text-muted-foreground">...</p>
123: </section>
124: ```
125: 
126: ## Wrong Patterns
127: 
128: ```tsx
129: <div style={{ backgroundColor: '#F2F0E5' }} />
130: <button className="bg-blue-500" />
131: <div className="hover:bg-interactive-hover">Static content</div>
132: <Tab className="bg-primary">Active</Tab>
133: ```
````

## File: references/theme-system/guide.md
````markdown
  1: # Theme System
  2: 
  3: ## Core Rules
  4: 
  5: - Use semantic OpenChamber theme tokens; never hardcode hex colors or generic Tailwind palette colors.
  6: - Use shared UI primitives before introducing feature-local controls.
  7: - Every dropdown-style value-picker trigger takes its chrome from `dropdownTriggerVariants` in `packages/ui/src/components/ui/dropdown-trigger.ts`; call sites add layout classes only. Deliberately chrome-less pickers in composers or headers are the exception.
  8: - Apply hover tokens only to interactive elements.
  9: - Use status colors only for actual status/feedback.
 10: - Use selection tokens for selected state and primary tokens for primary actions.
 11: 
 12: ## Load References By Task
 13: 
 14: | Task | Required reference |
 15: |---|---|
 16: | Choosing colors/tokens or reviewing styled examples | `references/tokens-and-examples.md` |
 17: | Adding, converting, storing, or generating icons | `references/icons.md` |
 18: | Adding built-in or custom themes | `references/adding-themes.md` |
 19: 
 20: Load every matching reference before editing. How a screen should look and behave (depth and borders, which surface class to use, layout stability, sizing, composition, text density) is owned by `openchamber-ui-guidance`; load it for any visible UI change. User-facing or accessible text must load `locale-ui-patterns`. Spacing, positioning and directional icons follow `rtl-layout`, which owns how a layout works in both directions.
 21: 
 22: ## Token Decision
 23: 
 24: 1. Code display -> `syntax.*`
 25: 2. Error/warning/success/info -> `status.*`
 26: 3. Primary CTA -> `primary.*`
 27: 4. Hover/pressed/focus -> `interactive.*`
 28: 5. Selected/active state -> `interactive.selection*`
 29: 6. Background/text/border layer -> `surface.*` and semantic utility classes
 30: 
 31: Prefer CSS variables/classes for component styling. Use `useThemeSystem()` only when an API requires resolved color values.
 32: 
 33: ## Button Contract
 34: 
 35: Use `Button` from `packages/ui/src/components/ui/button.tsx`; do not create wrappers such as `ButtonSmall` or `ButtonLarge`.
 36: 
 37: | Variant | Use |
 38: |---|---|
 39: | `default` | Primary local action |
 40: | `outline` | Visible secondary action |
 41: | `secondary` | Soft secondary action |
 42: | `ghost` | Quiet row/toolbar action |
 43: | `destructive` | Destructive action |
 44: | `chip` | Compact selectable option with `aria-pressed` |
 45: | `link` | Rare inline text action |
 46: 
 47: | Size | Use |
 48: |---|---|
 49: | `xs` | Dense row/list control |
 50: | `sm` | Compact action |
 51: | `default` | Standard action |
 52: | `lg` | Prominent action |
 53: | `icon` | Icon-only square action |
 54: 
 55: Do not hardcode button height/padding when a size variant exists. Do not recreate selection/destructive styling with ad-hoc classes.
 56: 
 57: A button that opens a page, panel, or search field is a toggle: while what it opened is on screen it carries `aria-pressed` and the selection tokens, and the next click closes it. Closing a search field also clears its query, so the list never stays filtered by text nobody can see.
 58: 
 59: Every dropdown trigger on desktop is 28px (`dropdownTriggerVariants()` default, `SelectTrigger`), in forms and toolbars alike. Toolbars, filter rows and the context panel header use 28px throughout: `Button size="sm"`, `<Input inputSize="compact">`, and the active-pill tab strip (its default). Form inputs and buttons stay 32px (`default`). Pick the size variant instead of overriding `h-*` at the call site to match a neighbour; mobile/touch branches keep their own larger sizes (`mobile`, `touch`).
 60: 
 61: Extensions draw these controls from their own copy, the SDK UI kit in `packages/sdk/src/ui`. A change to a shared primitive's size, radius, or states (button, input, dropdown trigger, select item, checkbox, tabs, badge) also changes its twin in `packages/sdk/src/ui/style.ts` in the same change: appearance in `GUEST_UI_LOOK_CSS`, which the server serves to installed extensions, sizes in `UI_SIZE_CSS`, which reach an extension when its author rebuilds. Then rebuild the SDK example bundles (`packages/sdk/DOCUMENTATION.md`).
 62: 
 63: ## Keyboard Navigation Contract
 64: 
 65: - Menus, selects, and autocomplete pickers with ArrowDown/ArrowUp navigation must also support Ctrl+N/Ctrl+P, including submenus and searchable lists.
 66: - Keep this behavior in shared components so callers inherit it. Use the keyboard mapping in `packages/ui/src/components/ui/dropdown-navigation.ts`; feature code must not duplicate key detection.
 67: - Lists that own their active option or stop keyboard propagation must call the shared navigation helper at their own event boundary. Wrapping a custom list in a dropdown does not guarantee that its navigation events reach the wrapper.
 68: - Route both key pairs through the same selection logic, preserving disabled-item skipping, boundary or wrap behavior, highlight, and scroll visibility. Consume each navigation event once, only while the menu or picker is active; preserve IME text entry and other modifier chords.
 69: - Verify Ctrl+N/P alongside arrow keys in the real component, including search-input focus, submenus, and closed state. A key-mapping unit test alone does not verify event propagation or focus behavior.
 70: 
 71: ## Icon Contract
 72: 
 73: ```tsx
 74: import { Icon } from '@/components/icon/Icon';
 75: 
 76: <Icon name="check" className="size-4" />
 77: ```
 78: 
 79: Never import icons directly from `@remixicon/react`. Use `IconName` for icon values stored in arrays, objects, state, or config. `Icon` has no `size` prop. Run `bun run icons:generate` when introducing a sprite name, and never edit `sprite.ts` manually. Load `references/icons.md` for the complete workflow.
 80: 
 81: ## Animation Contract
 82: 
 83: Animate only `transform` and `opacity`. Use `transform: rotate(...)`, not the individual `rotate` property. Non-composited properties recalculate style continuously; geometry also triggers layout. Animate only while conveying live information.
 84: 
 85: Motion that can stay on screen for minutes follows the state it shows:
 86: 
 87: - **Steady state stands still**: connected, failed, degraded, "Unavailable", the provider logo while the agent works, read-aloud playing (its icon turns `--primary-text`). Show a static icon in the state's color.
 88: - **A wait that can last spins on the shared clock**: a running project action, worktree setup or removal, a space being made, CI checks, loading sessions or models, walkthrough generation, an OpenCode update. Render `Spinner` (`components/ui/spinner.tsx`): eight bars, four steps a second.
 89: - **A wait that cannot spin blinks**: a status dot (6 px, `size-1.5`), the recording dot, a loading skeleton. Apply `useWaitingBlink(active)`; it dims every other second. The splash logo steps instead: its roof tiers light up one at a time, once a second, through `useWaitingPhase`.
 90: - **Waiting text gets dots**: "Thinking", "Waiting for approval". Put `BusyDots` (`components/ui/busy-dots.tsx`) after the label; drop any "…" from the string.
 91: - **A spinner that lasts seconds** (a button after a click, a quick load, refresh) keeps `animate-spin`.
 92: - **Hidden stops.** A surface kept mounted while hidden wraps its content in `PauseClock` (`components/ui/pause-clock.tsx`); the context panel's zones already do. An `inert` subtree pauses its CSS animations (`index.css`).
 93: 
 94: `Spinner`, `useWaitingBlink`, `BusyDots` and live counters (`useDurationTickerNow`) share one clock (`hooks/useDurationTicker.ts`): a page draws four frames a second while a spinner shows and one otherwise, however many indicators are on screen. Each tick re-renders the component that calls the hook, so call it in the indicator itself. `lib/infiniteAnimations.test.ts` fails on any new infinite CSS animation outside the short ones it lists. The cost behind these rules is in `performance-engineering`, "Motion That Stays On Screen".
 95: 
 96: Springs are the app's easing. `lib/motion/springs.ts` turns a spring (perceived duration, bounce) into a CSS `linear()` easing and writes it to `--oc-motion-<name>-duration` / `-easing`: `popup` for menus, selects and tooltips (`oc-popup-motion`, which transitions only opacity and transform; never `transition-all` on a popup), `layout` for a control easing into a new width. Change a spring in `MOTION_SPRINGS` and paste its generated values into `design-system.css` (its test keeps them in step). In development `Cmd+Alt+M` opens live knobs for them. A control whose width follows its value (a picker) uses `useWidthMorph(ref)` (`lib/motion/useSizeMorph.ts`): it watches the content, retargets from where the control stands when a part arrives late, and clips the text while it moves. An open popup whose content changes uses `useHeightMorph(ref)` on its box the same way; `DropdownMenuContent` calls it for every menu. Its positioner (base-ui) or `bottom-full` keeps the anchored edge in place in every painted frame, so the hook never moves the popup itself. These are the accepted size animations: once per content change, on a small control or an open popup.
 97: 
 98: For any other technique, load `performance-engineering` and `scripts/perf/DOCUMENTATION.md`, measure it with `bun run profile:animation`, and add a fixture variant when needed. This skill owns animation styling; `performance-engineering` owns performance evidence.
 99: 
100: ## Completion Criteria
101: 
102: - Animations are limited to `transform` and `opacity`, or their cost was measured and accepted.
103: - Nothing that can stay on screen for minutes runs an infinite CSS animation: steady states stand still, waits use `Spinner`, `useWaitingBlink` or `BusyDots`.
104: - No hardcoded/palette colors were introduced.
105: - Buttons use shared variants and sizes.
106: - Menus and pickers satisfy the keyboard navigation contract without caller-specific key handling for standard shared components.
107: - Icons use `Icon`/`IconName`, and generated sprite changes are intentional.
108: - Hover, selection, primary, and status semantics are distinct.
109: - Light/dark/high-contrast and long-text states remain legible.
110: - Every applicable contract and loaded task reference was verified with relevant visual/runtime validation and generated-asset checks.
````

## File: references/triage-issues/references/feature-facts.md
````markdown
 1: # Feature-request fact brief
 2: 
 3: Gather the facts on feature-request issues for the OpenChamber repository. The current working directory is the maintainer's branch, which carries everything on `main`. Git and `gh` stay read-only: no commits, file edits, branch changes, pushes, comments, labels, or closes. The task names a batch file with the issues' full text and comments. You gather facts; the maintainer's lead agent makes every judgment about whether an idea is worth doing. Do not rate ideas as good or bad.
 4: 
 5: For every issue in the batch, in order, find out two things.
 6: 
 7: **1. Is it already done?** Search the current code for the feature, not for the issue number: grep for the setting name, UI label, command, component, or behavior the request describes (`packages/ui/src`, `packages/web`, `packages/electron`, `packages/vscode`, `packages/mobile`; locale strings live in `packages/ui/src/lib/i18n` and are a fast way to find UI labels). Then check history: `git log --oneline -i --grep='<terms>'`, `git log -S'<identifier>' --oneline`, and the release notes in `changelog/*.md`. Check open PRs with `gh pr list --state open --search '<number> OR <terms>'`. Read maintainer comments in the thread (btriapitsyn, yulia-ivashko): a maintainer reply that says it shipped, or that declines it, is a fact to report.
 8: 
 9: Status is one of:
10: - `DONE`: the requested behavior exists today. Evidence names the file (path:line) and, when you found it, the commit or release.
11: - `PARTIAL`: part of it exists. Say exactly which part exists and which part is missing.
12: - `NOT-DONE`: you searched and found nothing. Say what you searched for.
13: - `IN-PR`: an open PR implements it. Give the PR link.
14: - `UNCLEAR`: the request is too vague to check. Say why.
15: 
16: Never mark `DONE` from a hunch, a similar-sounding name, or a commit message alone: open the code and confirm the behavior is there. A commit counts only if `git merge-base --is-ancestor <sha> origin/main` succeeds.
17: 
18: **2. What is being asked?** Two or three plain sentences: what the user wants, and the concrete pain behind it in the user's own situation. If the only reason given is "tool X has it", say so. Note the rough size as scope, never as time: "one setting", "touches the sidebar only", "new subsystem". Note any duplicate you notice within the batch or against another open issue.
19: 
20: Output one block per issue, in batch order, and count your blocks against the issue count before replying, and never drop one:
21: 
22: ```
23: ### #<number>: <title>
24: Status: DONE | PARTIAL | NOT-DONE | IN-PR | UNCLEAR
25: Evidence: <path:line, commit sha, release, PR link, or what you searched>
26: Ask: <2–3 sentences: what and why>
27: Size: <scope>
28: Thread: <maintainer decisions or notable replies; "none" if none>
29: Duplicate: <#N or "none">
30: ```
31: 
32: Write in English. Do not run builds, type-checks, tests, or servers.
````

## File: references/triage-issues/references/idea-rounds.md
````markdown
 1: # Idea rounds
 2: 
 3: How the maintainer decides feature requests (open `enhancement` issues without `accepted`) in rounds of cards.
 4: 
 5: Sections: *Before a round*, *The card*, *Acting on the answers*, *Comments*, *What to carry between rounds*.
 6: 
 7: ## Before a round
 8: 
 9: 1. Refresh state from GitHub. An item closed since the last round gets no card.
10: 2. Take the next 15 or so items, newest first.
11: 3. For each item, establish *Що є зараз* yourself: read the code, search Settings pages and other runtimes (mobile, VS Code), and check commits since the item's date (`git log --since=<date> --grep=<terms>`). Sweep statuses from subagents or workflows are leads, not facts: they often call shipped features "partial" and miss a Settings page. A wrong "what exists" line sends the decision the wrong way, and the maintainer catches it.
12: 4. Close without a card, and list in the reply what was closed and why:
13:    - a feature that already ships, naming where it lives (the *fixed-close* template);
14:    - an item the author confirmed is covered;
15:    - a duplicate of an accepted issue;
16:    - an item a recorded maintainer stance already decides (the *Idea triage: product stances* memory, `Triage notes`), named in the reply so the maintainer can object.
17: 5. Read the maintainer's stances before writing *Моя думка*. Two that shape many cards:
18:    - OpenCode is building blocks, not the boss. "That's OpenCode's area" is never a reason to decline an idea; a genuinely interesting one becomes the maintainer's own exploratory feature request.
19:    - Third-party provider quotas and niche personal tools belong in extensions.
20: 
21: ## The card
22: 
23: Cards go in the reply as one openui-lang block, one `Card` per item, so choices collect and arrive together with any note the maintainer writes per card. The question tool is too narrow for this.
24: 
25: - **Title**: the item link and a plain-language name of the feature.
26: - **Badges**: status (`Не зроблено`, `Частково`, `Вже зроблено`, `Схоже на помилку`), votes and comments, creation date, `Автор готовий зробити` when the reporter offered to build it. Leave that last badge off an idea that builds on an unfinished feature.
27: - **Text blocks**, in Ukrainian, in this order, skipping one that adds nothing: *Що це таке*, *Що просять*, *Що є зараз*, *Що це нам коштує*, *Моя думка*.
28: - **Buttons** `Хочемо` / `Ні` / `Не зараз`, value = the item, the recommended one primary. An item that already ships gets `Закрити` / `Лишити` instead.
29: - Related items (the same ask in two issues) share one card that names both.
30: 
31: The maintainer has not read these items: explain the feature in plain words with a concrete example, spell out any term or technology he may not know (research it first), and say what it costs us. *Що це нам коштує* comes from reading the code: an estimate made without it gets caught. *Моя думка* is a real recommendation, often a narrower shape ("without a setting", "only the shortcut").
32: 
33: ```openui-lang
34: root = Stack([c1])
35: c1 = Card("[#6314](https://github.com/openchamber/openchamber/issues/6314) Статистика за сьогодні", [Row([Badge("Не зроблено", "warning"), Badge("1 голос", "neutral"), Badge("15 жовтня", "neutral")]), Text("**Що просять.** Період «Сьогодні» на сторінці Stats поруч із 7, 30 і 90 днями."), Text("**Що є зараз.** Найменший період 7 днів."), Text("**Що це нам коштує.** Мало: сервер уже рахує періоди від опівночі."), Text("**Моя думка.** Хочемо."), Row([Button("Хочемо", "primary", "#6314"), Button("Ні", "secondary", "#6314"), Button("Не зараз", "secondary", "#6314")])])
36: ```
37: 
38: ## Acting on the answers
39: 
40: Nothing stays open after a decision: an item left open is one the maintainer loses count of.
41: 
42: | Answer | Action |
43: |---|---|
44: | `Хочемо` | add `accepted` (plus `bug` for a regression), comment with the agreed scope |
45: | `Ні` | close as not planned |
46: | `Не зараз` | close as not planned, "not planned for today" |
47: | `Закрити` (already ships) | close as completed |
48: | duplicate | close as not planned, pointing at the kept issue |
49: 
50: - The maintainer's note on a card is the recorded scope: fold it into the issue body and the comment. When he says "робимо самі" (or "зробимо самі", "це ми"), add the `in-house` label next to `accepted` and write "I'll build this one myself, no PR needed". When the author offered to build it, say it's theirs.
51: - A note that redefines the ask (the real need is different from the request) becomes a new issue; close the original kindly, pointing at it.
52: - An interesting idea with no clear approach becomes the maintainer's own feature request: the goal, "no plan yet, the approach is to be explored", "no PR needed".
53: - A note that says something is a bug: relabel the issue `bug` and keep it.
54: - When he asks to start work right away, create the issue first, then dispatch an OpenChamber session with the issue link and the code entry points, and tell it to leave the change uncommitted.
55: 
56: ## Comments
57: 
58: Comments go out in the maintainer's name and follow `communication-style` (*Text sent in the maintainer's name*). On top of that:
59: 
60: - Open with thanks or with acknowledgement of the need, then the reason in plain words, then a pointer when there is one. "Not doing this." as an opener reads as a slammed door.
61: - A decline explains the real reason well enough that it isn't just "no" (e.g. why a Flatpak sandbox gives no isolation to an app that must run OpenCode, git and terminals).
62: - The maintainer's frustration in card notes is venting, never quoted or paraphrased publicly. Private business plans in notes (paid features) stay out of public text too.
63: 
64: ## What to carry between rounds
65: 
66: - No round state to keep: every decided item ends up `accepted` or closed, so the queue is always the open `enhancement` issues without `accepted` (`gh issue list --label enhancement --search "-label:accepted"`).
67: - A new product stance from a round goes into the *Idea triage: product stances* memory.
````

## File: references/triage-issues/references/product-stances.md
````markdown
 1: # Product stances
 2: 
 3: Decisions the maintainer has made about what OpenChamber takes and what it leaves out. A request or change that matches a line here is decided: point at the line, with its reason. A stance changes only when the maintainer says so in the session; then edit the line in the same change.
 4: 
 5: Add a line when the maintainer decides something that will come up again: the stance, the reason in one clause, and the issue or pull request where it was decided.
 6: 
 7: Sections: Runtimes and backends, Platform scope, Localization, Composer, Sessions and sidebar, Agent tools, Extensions, Providers and quotas, Classification features, Releases.
 8: 
 9: ## Runtimes and backends
10: 
11: - OpenCode is the only agent runtime. No ACP, Pi or other backend: there is no gain now that OpenCode 2.x exists (#3654, #2010). Say that reason; OpenChamber is more than a UI for OpenCode.
12: - A feature idea is taken on its merits even where OpenCode owns the area. OpenCode is building blocks OpenChamber can rework or route around.
13: - The supported remote setup runs OpenChamber and OpenCode on the same server. A local OpenChamber working on a remote OpenCode's filesystem is unsupported (#3113); small real bugs found in such reports still get fixed.
14: - Git is the only version control system. No jj, Lore or other backend (#5605).
15: - No live sync with other agent apps.
16: - External tools act on OpenChamber through files it watches, such as `settings.json`.
17: - An optional server capability never hardcodes a nonstandard endpoint.
18: 
19: ## Platform scope
20: 
21: - Multi-tenancy, a second auth system and hosting infrastructure are built by the core maintainers only (#3438).
22: - Scheduled git sync of agents or dotfiles is a cron or launchd job on the user's side (#4323).
23: - A catalog of agents pulled from git repositories is declined as one company's need (#4501); it fits an extension. A bundle of agent, plugin and ready MCP server would be considered. Private skills catalogs exist (#4494).
24: - Several instances under one hub: later.
25: - Isolated spaces are unfinished. Nothing else builds on them yet.
26: 
27: ## Localization
28: 
29: - Russian localization is declined. The reply text is the *russian-locale* template in the `triage-prs` skill.
30: 
31: ## Composer
32: 
33: - No prompt optimizer. Mid-session the agent already sees more than a rewriter would, and that is the reason to give.
34: - Autocomplete: no resizing, no favorites, no word completion.
35: - The composer is moving off CodeMirror, so nothing new builds on CodeMirror.
36: - A quote is exactly what the user selected and is never widened implicitly.
37: - No usage timers that resend a prompt. Quota exhaustion is handled by a fallback provider or model and by switching accounts.
38: 
39: ## Sessions and sidebar
40: 
41: - No cross-session message bus (#3757). Agents already send to and read other sessions through the `openchamber` tool.
42: - Chats are isolated sessions.
43: - No built-in Recent section. Users build their own sidebar sections, a Recent one included.
44: - In work rows show the project as an icon; the header and Work Status name it. Users give projects distinct icons.
45: - Cmd+P shows no session status dot; a separate overview view is the plan. No manual unread mark.
46: - The agent's todo list is not editable from the UI until OpenCode has an API for the current list.
47: - VS Code sessions enter In work only by hand.
48: - Notes and todos in project files are opt-in.
49: 
50: ## Agent tools
51: 
52: - Code Mode stays on for every model, with no setting to turn it off and no per-category toggles (#6608). Per-tool on and off settings stay. A model that struggles gets clearer session guidance.
53: - Agent tools are split by subject, with no per-action toggles.
54: - OpenChamber never reads, detects or writes another plugin's private state files, such as oh-my-openagent's. An extension can.
55: - No inference debug dump.
56: 
57: ## Extensions
58: 
59: - A tool for one user's niche, such as a worktree scratchpad, is an extension.
60: - Extension contributions are declared independently of each other (#6313).
61: - Quota cards for third-party services are extensions.
62: 
63: ## Providers and quotas
64: 
65: - Custom provider model discovery is a one-time prefill triggered by a button in the custom provider form, and is refused in enterprise mode (#4193).
66: - OpenRouter OAuth goes directly through OpenChamber, without a wrapper service.
67: 
68: ## Classification features
69: 
70: Features that send a question to a classification model.
71: 
72: - Wanted: a provider error mapped to one known class with one concrete action button.
73: - Declined: collapsing noisy tool output, semantic search in settings, skill or command chips, a stuck-agent detector, a "said done but wasn't" check, automatic review on completion, automatic pick of a pull request remote, and anything that sends diffs or code. Changed files are not a done signal, because agents share one checkout.
74: - One call per turn at most, with questions batched into it. Each feature has its own setting and is off until the user turns it on.
75: - Criteria are general common sense, never phrases taken from one user's messages.
76: 
77: ## Releases
78: 
79: - 1.x is not maintained. Users of a plugin that only supports 1.x ask its author to port it to OpenCode 2.x.
80: - Update notes live in Settings > About.
````

## File: references/triage-issues/references/security-advisory.md
````markdown
 1: # Publishing a security advisory
 2: 
 3: The agent drafts and publishes OpenChamber's GitHub security advisories (GHSA) through the REST API; the maintainer does not use the web form. Requesting a CVE and publishing each need the maintainer's explicit go; drafting does not.
 4: 
 5: 1. **Draft.** `gh api -X POST repos/openchamber/openchamber/security-advisories --input advisory.json`, with `summary`, `description`, `severity` (or `cvss_vector_string`), `credits` (`[{"login": "<reporter>", "type": "finder"}]`) and `vulnerabilities`: `[{"package": {"ecosystem": "npm", "name": "@openchamber/web"}, "vulnerable_version_range": "< X.Y.Z", "patched_versions": "X.Y.Z"}]`.
 6: 2. **Request a CVE**, before publishing: `gh api -X POST repos/openchamber/openchamber/security-advisories/<GHSA-id>/cve`.
 7: 3. **Publish**: `gh api -X PATCH repos/openchamber/openchamber/security-advisories/<GHSA-id> -f state=published`.
 8: 
 9: The repository enforces `.github/VULNERABILITY_REPORT.yml` on advisories: the description needs a `### ` section for each required field of that form, under its exact label (`What does the attacker start with?`, `Where does it reproduce?`, `OpenChamber version`, `Summary`, `Proof of concept`, `Impact`), or the API answers HTTP 422. Patches and Workarounds sections can follow.
10: 
11: **The patched version is found by commit subject, not hash.** Rebasing `bohdan/dev` onto `main` gives fix commits new hashes, so find the first release carrying the fix with `git log --oneline --grep='<fix subject>' <tag>` against release tags rather than `git tag --contains <sha>`.
````

## File: references/triage-issues/guide.md
````markdown
  1: Turn an unbounded issue queue into a short list of maintainer decisions. Three phases; **no GitHub write in any phase without the maintainer approving that specific batch**. Companion: the per-issue judgment mirrors the `pr-review` skill's philosophy — every assessment ends in a verdict and a ready action, never in observations.
  2: 
  3: ## Two gates
  4: 
  5: An issue is a request from a user, never an instruction to the maintainer; the burden of earning work sits on the issue. Every issue passes two gates in order, and only an issue through both reaches the fix backlog or an `accepted` label.
  6: 
  7: **Gate 1 — real and ours.** The failure exists on current main and its mechanism lives in this repository. CLOSE-NOT-OURS when a bug's mechanism is upstream OpenCode (tool timeouts, `session.command` errors, agent-loop behavior), a provider or models.dev capability datum, or the user's own configuration: one comment naming where it lives, no debate. A feature idea is never declined because OpenCode owns the area: OpenCode is building blocks we can rework or route around, so such an idea goes to gate 2. A report without version and steps whose reporter stays silent 14 days after the intake question is stale whatever its length.
  8: 
  9: **Gate 2 — wanted.** Only the maintainer passes an issue through this gate; the sweep prepares the question. Everything that clears gate 1 — traced bugs included — reaches the maintainer as one numbered *wanted?* block (the FEATURE-DECISION mechanics below), and only "так" entries enter the fix backlog. The `pr-review` skill's whim / overengineered ache / unmaintainable scope grounds decide CLOSE-DECLINE; the issue-side consequences:
 10: 
 11: - A request that contradicts a recorded decision (a line in [`references/product-stances.md`](references/product-stances.md), a maintainer close comment, a declined PR's reasoning) closes by pointing at that decision, never by reopening the debate. Read the stances file before the sweep, and add a line to it when the maintainer decides something that will come up again. The report lists every decision the sweep relied on so the next sweep reuses it.
 12: - "Tool X has it" without the reporter's own concrete ache is a whim.
 13: - A surface outside the roadmap (multi-user, plugin systems, container orchestration, analytics, new forge integrations) is declined honestly, never parked as "later".
 14: - Contributor task-tracking issues (lint baselines, architecture roadmaps) are not user requests; they leave the backlog as project tasks or closes.
 15: 
 16: **Signals that carry no authority.** Length and formatting (much of the backlog is AI-written), the intake bot's `priority:high` and `root-cause:found` labels and its fix shape, a single +1, "our team uses this daily". Each speaks to gate 1 at most; none moves gate 2. A traced mechanism proves the bug is real, not that fixing it is worth the maintainer's time.
 17: 
 18: **Pull order** among what the maintainer wants: data loss, then regressions pinned to a version ("worked in X, broken in Y"), then anything that leaves the UI stuck, then failures confirmed by several distinct reporters. Cheap traced fixes come after those, never before.
 19: 
 20: ## Verdicts
 21: 
 22: - **FIX-READY** is a real bug with a traced mechanism (`root-cause:found` from intake, or traced during this sweep), **no open PR for it** (see *Existing PR first*), and the maintainer's "так" from the *wanted?* block. Ready action: a one-line fix-backlog entry (file:line, mechanism, suggested fix shape). These accumulate into the fix backlog.
 23: - **NEEDS-REPORTER** — cannot proceed without the reporter. Ready action: the single unanswerable question, posted once; the issue then lives on a clock (close as stale after 14 days of silence).
 24: - **CLOSE-FIXED** — behavior fixed by a merged change. Ready action: close comment naming the commit/PR and the release that carries it. When the area was rebuilt but the exact mechanism cannot be shown gone, the close still happens, with the *likely-fixed* template: the reporter reopens with a fresh report, the maintainer never waits on a retry.
 25: - **CLOSE-NOT-OURS** applies when gate 1 fails. Ready action: close comment naming where the mechanism lives (upstream issue link when one exists).
 26: - **CLOSE-DUPLICATE** — same failure as an existing issue. Keep the issue with the better evidence, close the other naming it.
 27: - **CLOSE-DECLINE** applies to a feature or behavior the product should not take. Ready action: honest close comment; where a real ache underlies it, salvage per the pr-review skill's rule.
 28: - **FEATURE-DECISION** applies to a plausible feature only the maintainer can judge. Ready action: the product question in one line plus drafted comments for both answers. The maintainer's answer resolves the issue's fate mechanically:
 29:   - **"так" (wanted)** → post the acceptance comment (what was approved and, when known, the welcome implementation shape), add the `accepted` label, and leave it open. `accepted` marks the decision as made — later sweeps never re-ask an `accepted` issue, and `label:accepted` is the implementation roadmap for agents and contributors. Adding it also reopens every PR the contribution gate closed for linking this issue. When the maintainer says the team builds it ("робимо самі", "зробимо самі"), add `in-house` as well: the contribution gate (`.github/scripts/pr-checks.cjs`) then closes every PR that links the issue unless its author is in the core team (`chambermakers`, maintain or admin on the repo); triage collaborators and trusted contributors are closed too, and reopens it if the label comes off. Taking `in-house` off hands the issue to contributors.
 30:   - **"ні" (declined)** → post the drafted decline comment (with ache salvage where one underlies it) and close as not planned.
 31:   - A conditional answer ("так, але тільки як настройка", "ні в такому вигляді, але X — так") is folded into the posted comment verbatim in spirit — the maintainer's condition becomes the recorded scope.
 32: 
 33: **Existing PR first.** Before any verdict that sends an issue toward implementation (FIX-READY, an `accepted` feature), search for an open fix with `gh pr list --search "<issue-number> OR <error string> OR <title terms>" --state open`. Check the issue's timeline for linked PRs and "opened a PR" comments. The reporter's fix is easy to miss when the PR body says `fixes #N` and the issue thread stays silent. Check for an open PR before every close as well. An issue with an open PR against it is never closed as stale or silently-fixed; the PR is the activity, and its review decides the issue's fate. An open PR moves the issue out of the fix backlog and into the PR queue. The ready action is a verdict on that PR using the `pr-review` skill; never create a parallel in-house fix. A contributor who reported a bug and fixed it the same day, then watched a duplicate patch land on top, is owed a public apology and credit in the next release notes (`update-changelog`, *Credit*). The check costs one command.
 34: 
 35: ## Phase 1 — Mechanical sweep
 36: 
 37: Fetch all open issues with `gh issue list --limit` above the real count. Bucket cheaply before any deep reading:
 38: 
 39: | Bucket | Signal | Likely verdict |
 40: |---|---|---|
 41: | Stale-fixed | references code/behavior changed by merged PRs; CHANGELOG `[Unreleased]`/recent releases mention the symptom | CLOSE-FIXED (verify per *Silently-fixed detection*) |
 42: | Dead needs-info | `needs-info` with no reporter reply > 14 days | close as stale |
 43: | Not ours | intake verdict or thread places the mechanism upstream, in provider data, or in user configuration | CLOSE-NOT-OURS |
 44: | Decided | matches a recorded maintainer decision (close comment, declined PR; a request for Russian localization closes with `triage-prs`' *russian-locale* text) | CLOSE-DECLINE by pointer |
 45: | Duplicate clusters | title/error-string similarity across open issues | CLOSE-DUPLICATE |
 46: | Feature wishes | `enhancement` | FEATURE-DECISION or CLOSE-DECLINE |
 47: | Traced bugs | `root-cause:found` | *wanted?* candidate: verify the trace still applies and no PR is open for it |
 48: 
 49: ### Silently-fixed detection
 50: 
 51: Many fixes land without linking the issue they resolve, so an issue can sit open with a perfectly valid-looking repro that describes code which no longer exists. A fresh-looking issue is not proof of a live bug — probe in this order, strongest evidence first:
 52: 
 53: 1. **Mechanism anchor.** For issues carrying `root-cause:found` (or any comment citing `file:line`), check whether the cited code changed since the issue's date: `git log -L<line>,<line>:<file> --since=<issue date>` (fall back to `git log --since -- <file>` when lines drifted). Untouched code → the bug is live. Changed code → re-read the mechanism on current main; if it is gone, this is CLOSE-FIXED with the commit as evidence.
 54: 2. **Repro re-run.** When the intake comment carries an inline reproduction script or test, run it against current main. Passing repro = fixed, with the run as evidence.
 55: 3. **Symptom search.** Extract the issue's distinctive strings (error messages, function names, user-visible symptom terms) and search `git log --grep`, `CHANGELOG.md`, and merged PR titles/bodies *since the issue's creation date*.
 56: 
 57: CLOSE-FIXED always names its evidence (commit, PR, or repro run). A commit counts only when `git merge-base --is-ancestor <sha> origin/main` confirms it is reachable from main, because `git log` across all refs can surface fixes on abandoned branches. A hunch that the area was reworked closes with *likely-fixed-close*.
 58: 
 59: Follow `triage-prs` (*Report format*) for entry format and `pr-review` (*Process*, step 1) for pickup mode. Keep any manual-check note inside the entry.
 60: 
 61: Weigh trusted community reviewers' comments (see the `triage-prs` skill's rule — same names, same weight) and the intake bot's "For the maintainer" lines as strong signals. Deliver the sweep as one report and stop for approval.
 62: 
 63: ## Phase 2 — Approved batch actions
 64: 
 65: Execute approved closes/comments with retries and 1-2s spacing; log results; re-verify the open count. Closes use `--reason "completed"` for fixed and `--reason "not planned"` for declines/duplicates/stale.
 66: 
 67: ## Phase 3 — Assessment fan-out
 68: 
 69: For the surviving pool, fan out subagents (~15 issues each) that read the issue, its comments, and the relevant code, run both gates, and return per-issue verdict blocks.
 70: 
 71: Feature requests (`enhancement`) go to the `explore` subagent instead: write each batch's full issue text and comments to a file outside the repository, and tell it to follow `references/feature-facts.md` relative to this guide for that file. It returns facts only, one block per issue: whether the feature already exists (`DONE` / `PARTIAL` / `NOT-DONE` / `IN-PR` / `UNCLEAR`, with evidence), what is asked and why, size, thread decisions, duplicates. The verdict stays with you: `DONE` with confirmed evidence is CLOSE-FIXED (the *fixed-close* template, naming where the feature lives), `IN-PR` moves to the PR queue, a duplicate is CLOSE-DUPLICATE, a recorded decision is CLOSE-DECLINE by pointer, and the rest become FEATURE-DECISION entries in the *wanted?* block, with `PARTIAL` naming the missing part as the question.
 72: 
 73: Consolidate grouped by verdict: gate-1 failures and decided declines as close batches, everything else as the *wanted?* block in pull order. Stop for approval, then hand the "так" entries to implementation agents in dependency-safe batches.
 74: 
 75: ### Idea rounds
 76: 
 77: The maintainer decides feature requests (open `enhancement` issues without `accepted`) in rounds of about 15 openui-lang cards in the reply, each card answered *Хочемо* / *Ні* / *Не зараз*. Before preparing a round or acting on its answers, read [`references/idea-rounds.md`](references/idea-rounds.md): the checks before a card, the card format with an example, what each answer does on GitHub, and how the comments read.
 78: 
 79: ## Linear tickets
 80: 
 81: Linear tickets (team Openchamber, `OPE-*`) hold only the core team's own work. An issue an outside contributor is building (an open PR, or a claim in the thread) stays out of tickets, grouped ones included; when their PR is accepted, remove the issue from any ticket that holds it. The maintainer's own items go in assigned to the maintainer.
 82: 
 83: ## Security advisories
 84: 
 85: A confirmed vulnerability is published as a GitHub security advisory by the agent; follow [`references/security-advisory.md`](references/security-advisory.md).
 86: 
 87: ## Message templates
 88: 
 89: **stale-close (dead needs-info)**
 90: > Closing as stale: the requested details never arrived, and without them this can't be reproduced. If you hit it again on a current version, a fresh report with the missing details is welcome.
 91: 
 92: **fixed-close**
 93: > This was fixed by [ref] and ships in [release/next release]. If it still happens there, comment and I'll reopen it.
 94: 
 95: **likely-fixed-close**
 96: > The [area] was rebuilt in [ref] ([release]) in a way that covers what you described, so closing this one. If it still happens on [release], a fresh report with the version and steps is welcome.
 97: 
 98: **not-ours-close**
 99: > This comes from [OpenCode / the provider / models.dev data / your configuration]: [one clause on the mechanism, with the upstream link when one exists]. Closing it here, thanks for the report.
100: 
101: **duplicate-close**
102: > Closing as a duplicate of #[N], which tracks the same failure[: one clause on what this report added, if anything]. Follow that issue for updates.
103: 
104: **decline-close**
105: > Thanks for the idea. Closing this one: [honest one-sentence reason grounded in product direction or maintenance cost].
````

## File: references/triage-prs/scripts/finish.sh
````bash
 1: set -eu
 2: WT=${TRIAGE_WT:-/tmp/triage/wt}
 3: STATE=${TRIAGE_STATE:-/tmp/triage}
 4: REPO=openchamber/openchamber
 5: n=$1; subject=$2; thanks=$3; body=${4:-}
 6: cd "$WT"
 7: read -r owner branch _mcm author_head < "$STATE/cur.txt"
 8: if [ -z "${author_head:-}" ]; then
 9:   echo "$STATE/cur.txt has no author head; run prep.sh again" >&2
10:   exit 1
11: fi
12: if [ "$owner" = openchamber ] && [ "$branch" = main ]; then
13:   echo "pr$n targets openchamber/openchamber main; refusing to push there" >&2
14:   exit 1
15: fi
16: author=$(git log -1 --format='%an <%ae>' "pr${n}-head")
17: git fetch -q origin
18: 
19: 
20: ahead=$(git rev-list --count "$(git merge-base HEAD origin/main)..HEAD")
21: if [ "$ahead" -gt 1 ]; then
22:   echo "pr$n has $ahead commits on top of main; squash them into one before finishing" >&2
23:   exit 1
24: fi
25: 
26: 
27: git add -A
28: if [ "$ahead" -eq 0 ]; then
29:   git -c core.hooksPath=/dev/null commit -q --author="$author" -m "$subject"
30: elif ! git diff --cached --quiet; then
31:   git -c core.hooksPath=/dev/null commit -q --amend --no-edit
32: fi
33: if ! git -c core.hooksPath=/dev/null rebase -q origin/main > "$STATE/rebase.log" 2>&1; then
34:   conflicts=$(git diff --name-only --diff-filter=U)
35:   git rebase --abort
36:   echo "REBASE CONFLICT: pr$n no longer applies to current origin/main; nothing was pushed." >&2
37:   echo "Conflicted files:" >&2
38:   echo "$conflicts" >&2
39:   echo "Resolve in $WT (git rebase origin/main), validate again, then rerun finish.sh." >&2
40:   exit 2
41: fi
42: 
43: 
44: expected=$author_head
45: if [ -s "$STATE/pushed.txt" ]; then
46:   expected=$(cat "$STATE/pushed.txt")
47: fi
48: if ! git push -q --force-with-lease="refs/heads/$branch:$expected" "https://github.com/$owner/openchamber.git" "HEAD:refs/heads/$branch"; then
49:   echo "PUSH REFUSED: $owner:$branch moved since prep.sh (the author pushed?); nothing was overwritten. Read their new commits, then prepare the PR again (TRIAGE_DISCARD=1 prep.sh $n drops this landing commit)." >&2
50:   exit 3
51: fi
52: git rev-parse HEAD > "$STATE/pushed.txt"
53: gh pr comment "$n" -R "$REPO" --body "$thanks" > /dev/null
54: 
55: for _ in 1 2 3 4; do
56:   sleep 4
57:   if gh pr merge "$n" -R "$REPO" --squash --admin --subject "$subject (#$n)" --body "$body" 2> "$STATE/merge.err"; then
58:     echo "merged #$n"
59:     exit 0
60:   fi
61:   cat "$STATE/merge.err"
62: done
63: exit 1
````

## File: references/triage-prs/scripts/prep.sh
````bash
 1: set -u
 2: WT=${TRIAGE_WT:-/tmp/triage/wt}
 3: STATE=${TRIAGE_STATE:-/tmp/triage}
 4: REPO=openchamber/openchamber
 5: n=$1
 6: mkdir -p "$STATE"
 7: if [ ! -e "$WT/.git" ]; then
 8:   main_checkout=$(dirname "$(git -C "$(dirname "$0")" rev-parse --path-format=absolute --git-common-dir)")
 9:   git -C "$main_checkout" fetch -q origin
10:   git -C "$main_checkout" worktree add -q --detach "$WT" origin/main || exit 1
11:   ln -s "$main_checkout/node_modules" "$WT/node_modules"
12:   for dir in "$main_checkout"/packages/*/node_modules; do
13:     pkg=$(basename "$(dirname "$dir")")
14:     [ -d "$WT/packages/$pkg" ] && ln -s "$dir" "$WT/packages/$pkg/node_modules"
15:   done
16: fi
17: cd "$WT" || exit 1
18: if [ "${TRIAGE_DISCARD:-}" != 1 ]; then
19:   if [ -n "$(git status --porcelain)" ]; then
20:     echo "REFUSED: $WT has uncommitted changes; finish or discard them (TRIAGE_DISCARD=1) first" >&2
21:     exit 3
22:   fi
23:   if [ "$(git rev-list --count "$(git merge-base HEAD origin/main)..HEAD")" -gt 0 ] \
24:     && [ "$(git rev-parse HEAD)" != "$(cat "$STATE/pushed.txt" 2>/dev/null)" ]; then
25:     echo "REFUSED: $WT holds an unpushed commit ($(git log -1 --format='%h %s')); finish it or discard it (TRIAGE_DISCARD=1) first" >&2
26:     exit 3
27:   fi
28: fi
29: read -r owner branch mcm < <(gh pr view "$n" -R "$REPO" --json headRepositoryOwner,headRefName,maintainerCanModify \
30:   -q '.headRepositoryOwner.login+" "+.headRefName+" "+(.maintainerCanModify|tostring)')
31: if [ "$mcm" != "true" ]; then echo "maintainerCanModify is false: we cannot push to $owner:$branch"; fi
32: git merge --abort 2>/dev/null
33: git reset -q --hard
34: git clean -fdq -e node_modules
35: git fetch -q origin
36: git fetch -q "https://github.com/$owner/openchamber.git" "$branch" || { echo "cannot fetch $owner:$branch" >&2; exit 1; }
37: git branch -f "pr${n}-head" FETCH_HEAD
38: 
39: echo "$owner $branch $mcm $(git rev-parse FETCH_HEAD)" > "$STATE/cur.txt"
40: rm -f "$STATE/pushed.txt"
41: git checkout -q -B "pr$n" origin/main
42: if git merge --squash "pr${n}-head" > "$STATE/merge.log" 2>&1; then
43:   echo CLEAN
44: else
45:   echo CONFLICTS
46:   git diff --name-only --diff-filter=U
47: fi
48: echo "$owner:$branch maintainerCanModify=$mcm"
````

## File: references/triage-prs/guide.md
````markdown
  1: Turn an unbounded PR queue into a short list of maintainer decisions. The pipeline has three phases; **no GitHub write happens in any phase without the maintainer approving that specific batch** — present verdicts and drafted messages first, act on their word.
  2: 
  3: Companion: each substantive review inside phase 3 applies the `pr-review` skill; this skill owns only the batch mechanics around it.
  4: 
  5: Two saved workflows run the heavy parts (`.openchamber/workflows/`): `pr-triage-review` does the phase 1 sweep, the phase 3 reviews and the report; `pr-triage-finish` fixes, reviews and amends the PRs we land ourselves, up to a ready commit per PR, and never pushes. Their agents' models are `args.models`; agree them with the maintainer before the run. GitHub writes and merges stay with the orchestrating session.
  6: 
  7: **The timeline outranks the snapshot.** Before any verdict or comment on a PR, read its issue comments, reviews (`gh pr view --json comments,reviews` or `gh api repos/{owner}/{repo}/pulls/N/reviews`; a maintainer's *Changes requested* is a review and never appears in the comments list), and commits since the last human event. Never post the generic rebase-request on a PR that already carries a substantive review comment; the author already has their instructions.
  8: 
  9: **Pickup mode.** PRs with human activity beyond the bot go into their own bucket ("Розмова триває"); each entry runs in pickup mode (`pr-review`, *Process* step 1).
 10: 
 11: ## Phase 1 — Mechanical sweep (no judgment, no LLM verdicts)
 12: 
 13: Fetch all open PRs with `gh` (the repo is `openchamber/openchamber`):
 14: 
 15: - **Staleness is the last commit date on the branch, never `updatedAt`** — bots bump `updatedAt` with every comment and label. Fetch last-commit dates with batched GraphQL (`commits(last: 1)`), ~50 PRs per query.
 16: - `gh pr list` silently defaults to 30 rows — always pass `--limit` above the real queue size and print the resulting count.
 17: 
 18: Bucket every non-draft PR:
 19: 
 20: | Bucket | Condition | Action template |
 21: |---|---|---|
 22: | Dead | merge conflict AND no author commit in >30 days | close with **stale-close** |
 23: | Conflicted-active | merge conflict, author committed within 30 days | phase 3 review pool; a PR worth taking we rebase and finish ourselves (see *Landing a PR ourselves*). **rebase-request** only when the author has something to decide, or `maintainerCanModify` is false |
 24: | Waiting on author | the last substantive event is a request for changes — a maintainer review with `CHANGES_REQUESTED`, a maintainer push-back comment, or a bot `review:blocked` / `review:needs-evidence` — and the author has neither pushed nor replied since | one line in the report ("чекає автора: <what was asked>"); no re-review, no new comment — the ball is theirs |
 25: | Clean | mergeable and not waiting on the author | phase 3 review pool |
 26: | Draft | `isDraft` | untouched while the author committed within 14 days, and always for the team's own drafts (`btriapitsyn`, `yulia-ivashko`, `deatheros`, `AlexKutas`, `Galnaz`); otherwise close with **stale-draft** |
 27: 
 28: Those five authors' PRs are the team bucket and skip review: they land through the team's own process. The exception is `btriapitsyn`'s `deslop/<date>` PRs, weekly cleanups a scheduled agent opens: review them for behavior preservation only and merge once CI is green. `IbrahimKhan12` is reviewed like anyone else, but fixes left on his PRs, as on any team member's, are ours to finish, never a push-back list.
 29: 
 30: Then detect **duplicate clusters** across the survivors: pairs with high title-token overlap or high changed-file overlap. For each cluster recommend one keeper (prefer: mergeable over conflicted, references an issue, smaller diff, earlier author — a later near-identical body is likely a regenerated copy of the earlier PR, and the earlier author keeps the credit); the rest close with **duplicate-close**.
 31: 
 32: Deliver the sweep as one report (counts per bucket, per-bucket tables with number/title/author/size/last-commit-age/areas, clusters with keeper recommendations) and stop for approval.
 33: 
 34: ## Phase 2 — Approved batch actions
 35: 
 36: Execute the approved closes/comments with retries and ~1–2s spacing between calls. Log every result; report exact ok/fail counts and re-verify the open-PR total afterwards. Branch protection may reject merges — `--admin` is available and accepted for maintainer-approved merges; a merge that becomes conflicted mid-batch, usually because two PRs touch the same file, can be resolved in a temporary worktree and pushed to the contributor's branch when `maintainerCanModify` is true.
 37: 
 38: ## Phase 3 — Verdict reviews
 39: 
 40: **Trusted community reviewers.** `yulia-ivashko` is a core maintainer with merge rights — her review decisions carry maintainer weight (a PR she approved or merged needs no re-verdict; her open questions are the maintainer's questions). Comments and reviews from `patrick-motard` and `mattv8` are strong human signals: during any sweep, collect the PRs/issues they weighed in on, read their assessment, and carry it into the verdict — an approval from them upgrades confidence like a passing verifier; a concern from them is a finding to verify, never to ignore. They write free-form; map their conclusion onto the verdict ladder rather than expecting the format.
 41: 
 42: PRs closed by the contribution gate (label `needs-accepted-issue`, `.github/scripts/pr-checks.cjs`) are not in the queue: they reopen on their own once they link a bug report or an accepted feature request. The gate also closes an outside PR that links an `in-house` issue, one the team builds itself; such a PR reopens only if the label comes off, so the triage leaves it closed. PRs labeled `evidence-in-branch` or `needs-visual-evidence` are *waiting on author*, one line each in the report; the label comes off on its own once fixed, and removing it by hand waives the check for that PR. The retired `needs-discussion` label from the earlier parking rule is size information only; such a PR is an ordinary review pool entry.
 43: 
 44: The review bot's `review:*` labels are a pre-sort, not a verdict: `review:ready` PRs go first (the bot found no code defects — likely MERGE/MERGE-THEN-FIX), `review:blocked` ones carry a bot comment whose findings the verdict review verifies rather than rediscovers. Bot labels never replace the pr-review pass — the bot cannot judge product fit or maintainability scope. The bot (`.opencode/agent/pr-review-bot.md`) runs a small model on purpose, because it only finds; its model is not a breach of the verdict rule below.
 45: 
 46: Split the clean pool smallest-first (tiny diffs are fast wins and most likely mergeable). Fan out the `review-pr` subagent (`.opencode/agent/review-pr.md`, which loads the `pr-review` skill and carries the hard rules). It takes one PR or several per call — group related PRs together when one context can serve them, give a large or contentious PR its own call; fall back to a general subagent that receives the full `pr-review` skill text when `review-pr` is unavailable. Never hand verdicts to a smaller model to save quota — a verdict from a small model is a pre-sort, not a decision. Each returns per-PR verdict blocks in the skill's output format.
 47: 
 48: **Brief reviewers neutral or skeptical.** A brief that asks them to prefer landing PRs makes them read past what a merge would cost. Every review brief points the reviewer at *Standing decisions* below: a PR that contradicts one is decided by it, without asking the maintainer again.
 49: 
 50: **Skeptical scope pass.** Every PR headed for MERGE or MERGE-THEN-FIX gets a second pass after the correctness review, because a clean fix can carry a cost the correctness review does not look for. It answers four questions, each with file evidence or "none":
 51: 
 52: - **Hidden product decision**: does the fix also change what users see or how something behaves beyond the reported symptom (a row that renders differently, a default, a gesture)? Then the verdict carries a product question, per `pr-review`.
 53: - **Coupling**: does core now read a third-party plugin's private format, a tool's output shape, or one user's setup? That coupling breaks when the third party changes, and the bug reports land on us.
 54: - **Proportion**: are the size and the new concepts (settings, stores, abstractions) in proportion to the problem?
 55: - **Slop**: duplicated helpers, defensive noise, tests that only mirror mocks, doc bloat, or claims in the PR body the code does not back.
 56: 
 57: A yes on any of them moves the verdict or lands on the action list; it never stays a remark.
 58: 
 59: **Report format.** The consolidated report is what the maintainer decides from — calibrate each entry so no follow-up question is needed, without ballooning:
 60: 
 61: - One entry per PR: the PR as a markdown link, then one or two plain sentences, so the maintainer follows without opening it: what changes for the user, and the thing the decision turns on (the risk, the product question, why it closes). "Closes #N" links included.
 62: - A "needs your hands" line appears only when the check gates the merge (per the pr-review skill), and lives INSIDE the PR's own entry as its final line — never as a separate section repeating the numbers. A plain MERGE entry carries no checklist.
 63: - Thread-state line first for pickup-mode entries.
 64: - A genuinely trivial diff gets a few words ("точковий фікс").
 65: 
 66: Consolidate into a single report grouped by verdict — MERGE, MERGE-THEN-FIX, PUSH-BACK (with the drafted lists), DECLINE (with the drafted close comments), plus every "needs your hands" line — and stop for approval. **Each entry carries the subagent's Ready action verbatim** — the comment or follow-up list exactly as it will be posted or executed, in a quote block under the entry. The consolidation summarizes the reasoning, never the artifact: a paraphrased push-back item loses the file, the cause, and the "done means" the subagent already found, and the maintainer approves what they can read, not a description of it. After approval: post/merge per verdict, and queue MERGE-THEN-FIX follow-ups as in-house work the same day.
 67: 
 68: If a batch subagent skips a PR, notice (count outputs against inputs) and re-dispatch the gap.
 69: 
 70: A PR whose verdict needs more than a review — deep investigation of a core path, a rework against code `main` has rewritten, or a live check — can go to its own session with the PR linked to it. Keep it the exception: most PRs, including fix-then-merge ones, are finished inside the triage session.
 71: 
 72: ### Landing a PR ourselves
 73: 
 74: The default for a PR we want is fix-then-merge in the author's branch, with the author keeping the credit. `scripts/prep.sh <N>` puts the whole PR on current `main` as one staged change in a throwaway worktree (conflicts resolved once, not per commit); after fixing and validating there, `scripts/finish.sh <N> "<subject>" "<comment>" ["Closes #M"]` commits as the author (or amends the commit a fix agent made), rebases it onto a fresh `origin/main`, pushes to their branch, posts the comment and squash-merges. Run finish.sh one PR at a time, right before each merge, so every push sits on the `main` the previous merge left. A rebase conflict makes it exit 2 with nothing pushed; the PR goes back to a fix agent and is validated again before the next try. The push holds a lease on the author's head as prep.sh fetched it, so an author push since then makes it exit 3 instead of overwriting their work; read their new commits and prepare the PR again. prep.sh in turn refuses to reset a worktree holding uncommitted changes or an unpushed landing commit unless `TRIAGE_DISCARD=1` says to drop them. The `pr-triage-finish` result lists only READY PRs as ready for finish.sh; REVIEW_FAILED means the commit never had its second look.
 75: 
 76: **Fix agents.** When several PRs are fixed at once (the `pr-triage-finish` workflow, or agents you dispatch), each agent:
 77: 
 78: - works only in its own worktree, `TRIAGE_WT=/tmp/triage/wt-<N> TRIAGE_STATE=/tmp/triage/st-<N> scripts/prep.sh <N>`, and runs every command there. The maintainer's checkout and other agents' worktrees stay untouched, because sessions share the machine and a stray edit lands in someone else's work.
 79: - starts no OpenChamber, dev server, Electron or browser. A second OpenChamber over `~/.config/openchamber` marks the desktop app's live workflow runs as stopped, and servers next to parallel test runs freeze the laptop.
 80: - validates with the test files for the code it touched and `bun run type-check`, until both are green, then `bun run check:changed` once before its final commit. Full suites belong to the coordinator after the merge batch.
 81: - starts no subagents: workflow agents are already one level deep, and review is the workflow's next step.
 82: - commits one commit as the PR author and returns READY with notes for the checks it could not run (a live scenario, a device). BLOCKED is for what stops the work itself: a conflict it cannot resolve without a product decision, a brief that contradicts the code, a PR that is not on `main`'s path anymore.
 83: 
 84: Hold build-heavy agents to about 3 at a time on a laptop with a limiter in the script, so a slot frees as soon as one PR finishes; fixed batches wait on their slowest PR. A live check runs only when the maintainer asks for one, with an isolated `OPENCHAMBER_DATA_DIR`, isolated OpenCode data and ports of its own.
 85: 
 86: - **Take the essence.** When `main` has moved under a PR, or the PR bundles extras, land the part that fixes the problem and leave the rest: the 6-line fix out of 250 lines of instrumentation, the concurrency cap without the profiler scenario, the bug fix without the limit bump. A PR that mixes a fix with a change to how the app looks lands the fix; the look goes to the maintainer as a decision. The comment to the author names what was left out and why.
 87: - **A dropped concern is checked in the whole diff.** Conflict hunks are not the whole PR: auto-merged hunks of a concern you decided to leave out still land. Before finishing, grep the staged diff for that concern by its own terms.
 88: - **Review findings on the branch are verified, not obeyed.** Read every unresolved bot and reviewer comment against the current head: one a later push fixed or made moot is done, the rest stand however old they are. Answer each finding the way `openchamber-change-discipline` (*Answering Review Findings*) says, and a finding you decline gets a written reason in the PR, so the next reader does not raise it again.
 89: - **A red check is read before it is believed.** Find which check failed: the review bot's `automation` job failing means the bot did not run, and a test that fails on the PR but passes on current `main` is a stale run, not the PR.
 90: - **A PR that must not close its issue says `Part of #N`.** Dropping the link from the body makes the contribution gate close the PR; `Part of` keeps it passing without closing the issue on merge.
 91: - **A PR body is edited from its live text.** Fetch it right before the edit (`gh pr view <N> --json body -q .body`) and change that, because the maintainer adds screenshots to the body on GitHub and a body rebuilt from an earlier copy wipes them.
 92: - **Renovate PRs that touch the same file conflict with each other once one lands.** Merge them one at a time; for the rest tick the rebase checkbox in the PR body (`gh pr edit --body-file`) and come back.
 93: 
 94: ### Decision rounds through the question tool
 95: 
 96: The maintainer decides the batch on question cards, a few at a time; the written report stays the reference behind them.
 97: 
 98: A round is one call to the question tool with 4–6 cards. Each card is one decision:
 99: 
100: - **Header**: `#N` plus two or three words naming the behavior (`#3640 Cmd+Enter`), within 30 characters.
101: - **Body**: the PR as a markdown link (`[#N](https://github.com/openchamber/openchamber/pull/N)`; the cards render markdown) with a plain title on the first line, then one or two plain sentences: what changes for the user, and what it costs (risk, a new surface, a dependency, a support burden). Describe behavior, never file names; spell out jargon the maintainer would not use.
102: - **Options**: 2–3, the recommended one first with `(Recommended)`. Each option says its consequence ("Close: /btw stays a command"), not only a verb. When our own follow-up is part of the verdict, the option says so ("Merge, then we fix the 1px offset").
103: 
104: Order the rounds by how much the maintainer is needed: product decisions first, then plain bug-fix merges, then fix-before-merge, then merge-then-fix, and last one card that confirms all mechanical closes (duplicates, superseded, stale) as a list. A group of trivial, uncontested merges (translations, one-line fixes) shares one card with a one-line description per PR.
105: 
106: Between rounds:
107: 
108: - A free-text answer is read for what it is. When it states a decision (often with how to word the reply), act on it; when it asks or doubts, answer that before moving on and re-ask the PR in the next round with the corrected facts.
109: - When the maintainer doubts a claim ("are you sure that's still broken?", "that sounds fragile"), check the code and the current `main` yourself before replying; a reviewer's verdict is a lead, not proof. Report what you found in plain words, then re-ask.
110: - A product decision the maintainer states during the rounds is binding: add it to *Standing decisions* as soon as it is given, one line with its anchor PR, after checking the code agrees.
111: 
112: When every card is answered, show one summary grouped by outcome, list what will need the maintainer's own hands (a live check on a device or a packaged app), and get one explicit go before any GitHub write. Comments to people the maintainer works with closely (team members, regular volunteers) are shown as drafts before posting; the rest go out in the maintainer's voice without a separate review.
113: 
114: After a batch of merges:
115: 
116: 1. Run `bun run type-check` and `bun run test` on current `main`, in a worktree of its own. `main` has no CI of its own, and PRs that pass one by one break `main` together: two PRs changing the same contract from both sides each pass alone. A failure is traced to its PR and fixed on `main` before the next batch.
117: 2. Write a symptom map of what landed (area, PR, merge sha, which part we wrote) to `docs/personal/pr-triage/pr-triage-<date>-merged.md`, so a later regression can be traced to its PR quickly.
118: 3. Write the testing list for the maintainer to `docs/personal/pr-triage/pr-triage-<date>-what-changed.md`, in Ukrainian: grouped by area of the app, each entry a linked PR (or commit) and two or three sentences on what the user sees change, marking single-platform changes and the parts we rewrote.
119: 
120: ## Standing decisions
121: 
122: Maintainer decisions that settle a PR without asking again. A PR that contradicts one gets the verdict the line implies; the close comment gives the reason in plain words. Each line was checked against the code when added; one the code no longer matches goes back to the maintainer instead of being applied.
123: 
124: - **Other agent runtimes** (ACP, Pi, DeepSeek Harness) are declined: OpenChamber runs on OpenCode, and a second backend doubles every session contract. Never word it as "we are a UI for OpenCode" ([#2010](https://github.com/openchamber/openchamber/issues/2010), [#3654](https://github.com/openchamber/openchamber/issues/3654), [#5700](https://github.com/openchamber/openchamber/pull/5700)).
125: - **Russian localization** is declined because of Russia's war against Ukraine; close with **russian-locale** below.
126: - **A composer action that rewrites the user's prompt** with a model is declined: mid-session the agent already sees more than an optimizer would. Say that, without pointing at extensions. The opt-in system-prompt optimizer in Behavior settings is a separate feature ([#3602](https://github.com/openchamber/openchamber/pull/3602)).
127: - **Theme files carry only colours, fonts and transitions** (`lib/theme/definition.ts`); per-component geometry stays in the components, so layout changes never break imported themes ([#5305](https://github.com/openchamber/openchamber/pull/5305)).
128: - **Mobile list sheets never raise the keyboard on open**, a tap on search does: the keyboard opens by itself only where text entry is the screen's main task ([#5345](https://github.com/openchamber/openchamber/pull/5345), `ThemePicker.tsx`).
129: - **Usage and quota for third-party plugins and tools** (CLIProxyAPI, Antigravity) go to extensions, which are becoming usage providers; close with that pointer. Fixes to built-in providers (Copilot, Zen, Kimi) stay in core ([#4986](https://github.com/openchamber/openchamber/pull/4986), [#5674](https://github.com/openchamber/openchamber/pull/5674)).
130: - **Usage estimates without an authoritative provider source** are declined: a guessed limit is wrong in ways users act on ([#5238](https://github.com/openchamber/openchamber/pull/5238)).
131: - **Gitea and Forgejo are first-class source-control providers** (`packages/web/server/lib/gitea`, `forgejo`); their PRs are reviewed like GitHub and GitLab ones.
132: - **A failed tool or subagent call stays failed** in the transcript; a new run of the child gives its own result. Core never parses a third-party plugin's private message format, because the plugin changes it without telling us ([#5548](https://github.com/openchamber/openchamber/pull/5548)).
133: - **Picking an agent or model writes nothing to the session until a message is sent**, and an unsent pick wins over a switch recorded on the session by a plugin, another client or a default change: per-pick writes litter the transcript with switch records ([#5901](https://github.com/openchamber/openchamber/pull/5901), `sync/selection-store.ts`). An unsent model pick also survives switching to an agent with a pinned model; a model restored from the session does not ([#5987](https://github.com/openchamber/openchamber/pull/5987)).
134: - **Markdown export carries no tool calls**, and there is no multi-format export with its own viewer ([#5356](https://github.com/openchamber/openchamber/pull/5356)).
135: - **A folder outside every project joins the projects only through OpenCode's folder trust**: an empty or already trusted config registers silently, anything else opens the trust dialog, and sessions of a declined folder never show in lists or open from notifications, links or launch restore. OpenCode runs plugin files and MCP servers from the folder ([#5809](https://github.com/openchamber/openchamber/pull/5809), `sync/session-admission.ts`).
136: - **Evidence files** (screenshots, logs, recordings) never land in the repo; evidence lives in the PR body, and `pr-checks.cjs` labels a branch that carries them `evidence-in-branch`.
137: - **Provider retry timing stays the provider's**: no cap that retries before `Retry-After`, and no "Retry now" control that holds and wakes the wait ([#6024](https://github.com/openchamber/openchamber/pull/6024), [#6029](https://github.com/openchamber/openchamber/pull/6029)).
138: - **Retry never reverts.** A revert restores every file that changed in the folder during the turn, whoever changed it, so a one-click retry built on revert silently undoes other sessions' and the user's edits ([#5997](https://github.com/openchamber/openchamber/pull/5997), [#6005](https://github.com/openchamber/openchamber/issues/6005)).
139: - **Every Git network transfer gets its own audit entry** (kind, endpoint fingerprint, transport reference) before it starts, including endpoints found after planning such as nested submodules ([#6011](https://github.com/openchamber/openchamber/pull/6011), `lib/git/network-operations.js`).
140: - **An extension reads the host OpenCode through a fixed list of routes**: writes, config, RPC and future routes are refused on the server, because a single permission must not hide full API access ([#6376](https://github.com/openchamber/openchamber/pull/6376), `guests/opencode-provider`).
141: - **A plugin switch belongs to OpenChamber**: it covers every project of the OpenCode the app starts, and leaves the TUI, an external OpenCode and the user's config alone ([#6342](https://github.com/openchamber/openchamber/pull/6342)).
142: - **Archiving or deleting a session takes its subagent and review sessions with it**; forks and promoted `/btw` sessions stay active, and a subsession restores on its own only while its parent is active ([#5665](https://github.com/openchamber/openchamber/pull/5665), `components/session/sidebar/DOCUMENTATION.md`).
143: - **Server latency or heartbeat indicators belong on the Instances page**, never in Settings ([#6678](https://github.com/openchamber/openchamber/pull/6678)).
144: - **Bulk Done covers the whole selection zone**, collapsed worktrees and runs included, and a complete work in the selection gets the ordinary work Done: archive-on-Done and the space stop apply ([#6545](https://github.com/openchamber/openchamber/pull/6545)).
145: - **A send-time check against the server never blocks the send**: when the session read before `/compact` or a model-only form reply fails, the action still goes out with the picked model stated explicitly ([#6543](https://github.com/openchamber/openchamber/pull/6543)).
146: - **SVG in the Markdown preview draws on a white canvas in both themes** ([#6675](https://github.com/openchamber/openchamber/pull/6675)).
147: - **A session may watch several pull requests at once**; Work Status lists them with Stop all ([#6684](https://github.com/openchamber/openchamber/pull/6684)).
148: - **Shift+Enter on an empty list item ends the list** in the composer, removing the marker; a nested item outdents ([#6903](https://github.com/openchamber/openchamber/pull/6903), [#6900](https://github.com/openchamber/openchamber/issues/6900)).
149: - **A saved turn image draws UI blocks as they appear on screen**; only extension frames keep their source ([#6799](https://github.com/openchamber/openchamber/pull/6799), [#6783](https://github.com/openchamber/openchamber/issues/6783)).
150: - **Desktop SSH on Linux asks before accepting an unknown host key**, the way SSH itself does ([#6822](https://github.com/openchamber/openchamber/pull/6822)).
151: - **The dev-server preview on a phone is native-app only**: hosted mobile cannot reach the server's localhost, so the tab is not offered there ([#6884](https://github.com/openchamber/openchamber/pull/6884)).
152: - **A slash command sent while an agent's question is open waits for the answer**; the question is not cancelled ([#6960](https://github.com/openchamber/openchamber/pull/6960)).
153: - **Keep-awake "while working" holds the screen during a permission request**, and lets it sleep while a session waits on a PR, an extension or a background command ([#6913](https://github.com/openchamber/openchamber/pull/6913)).
154: - **Turning on repository storage for project notes and todos moves the existing entries there**; the user never lands on an empty list ([#6940](https://github.com/openchamber/openchamber/pull/6940)).
155: - **Workflow run data is not read while workflows are off** ([#6998](https://github.com/openchamber/openchamber/pull/6998)).
156: - **No automatic "start Build?" prompt after a Plan turn**: a plan is rarely done in one turn, so the question after every turn is noise ([#6910](https://github.com/openchamber/openchamber/pull/6910)).
157: 
158: ## Message templates
159: 
160: Canonical texts. Reuse verbatim, adjusting only bracketed parts.
161: 
162: **stale-close**
163: > Closing this as stale: the branch has merge conflicts with `main` and hasn't been updated in over a month. The codebase has moved on significantly since this was opened, so this change would need to be redone against the current state anyway.
164: 
165: **rebase-request**
166: > Sorry for the review backlog. The queue is currently far beyond what I can get through. This PR has merge conflicts with `main`, and I can only review PRs that merge cleanly. If you're still interested in landing this, please rebase. Conflicted PRs without activity will eventually be closed as stale.
167: 
168: **stale-draft**
169: > Closing this as stale: it's been a draft with no new commits for a while, and `main` has moved on a lot since, so it would need redoing against the current code anyway. Thanks for the work on it.
170: 
171: **duplicate-close**
172: > Closing as a duplicate of #[N], which will be reviewed instead[: one-clause reason it was kept].
173: 
174: **oversized-split** (single PR bundling several concerns)
175: > Closing this one. It bundles several unrelated concerns, [list], into a single [size] change across [n] files, which isn't reviewable in this form.
176: 
177: **russian-locale** (any PR adding Russian localization: a standing decision, applied without re-asking; the maintainer's own words, "we" included)
178: > We're not accepting Russian localization for OpenChamber.
179: >
180: > This is an intentional maintainership decision due to Russia's ongoing war against Ukraine. We don't want to ship or maintain Russian UI support.
181: >
182: > Closing.
````

## File: references/ui-api-decoupling/references/browser-assets-and-auth.md
````markdown
 1: # Browser Assets And URL Authentication
 2: 
 3: ## Choose By Request Owner
 4: 
 5: | Request shape | Correct path |
 6: |---|---|
 7: | UI can fetch a small authenticated asset | `runtimeFetch`, read `blob()`, render an object URL |
 8: | Browser must own a URL (`iframe`, download/open link, large/raw image, rewritten subresource) | `getRuntimeUrlResolver().authenticatedAsset(...)` |
 9: | SSE | `getRuntimeUrlResolver().sse(...)` and owning transport |
10: | WebSocket | `getRuntimeUrlResolver().websocket(...)` plus `openRuntimeWebSocket` where required |
11: 
12: ## Object URLs
13: 
14: - Key caches by runtime identity, entity ID, update/version, and render options.
15: - Bound caches by count and bytes when values can be large.
16: - Revoke evicted object URLs with `URL.revokeObjectURL`.
17: - Render a deterministic fallback while loading or after display-only failure.
18: 
19: ## URL Tokens
20: 
21: Browser-owned URLs cannot attach the normal `Authorization` header. Use short-lived scoped `oc_url_token` minted through runtime auth helpers.
22: 
23: - Never manually append `oc_url_token`.
24: - Never place a long-lived client bearer token in a URL.
25: - Treat `oc_client_token` query use as legacy stripping/rejection only.
26: - Add browser-readable GET or realtime paths to the narrow allowlist in `packages/web/server/lib/ui-auth/ui-auth.js`.
27: - Add allowlist tests; never allow arbitrary `/api/*` URL-token access.
28: 
29: ## Showing Somebody Else's Page
30: 
31: OpenChamber does not rewrite third-party HTML to display it. Rewriting a page to
32: serve it under our origin and a path prefix breaks every absolute URL on it, and
33: recovering from that means encoding knowledge of each framework's dev-server
34: internals — which ages badly and fails silently.
35: 
36: - The in-app browser renders a real Chromium `<webview>` (`packages/ui/src/components/browser/`).
37: - A dev server on a remote OpenChamber host is reached by binding a local port
38:   and tunnelling raw bytes (`packages/web/server/lib/dev-tunnel/`), so the page
39:   keeps its own origin at the root of its own host.
40: - Runtimes without a Chromium host fall back to a plain iframe that can display
41:   a page but cannot inspect one. State that limit; do not emulate around it.
42: - Do not use `postMessage('*')`; target a known origin.
43: 
44: ## Security Tests
45: 
46: Prefer focused coverage in:
47: 
48: - `packages/ui/src/lib/runtime-url.test.ts`
49: - `packages/ui/src/lib/runtime-auth.test.ts`
50: - `packages/web/server/lib/ui-auth/ui-auth.test.js`
51: - `packages/web/server/lib/dev-tunnel/tunnel.test.js`
````

## File: references/ui-api-decoupling/references/implementation-map.md
````markdown
 1: # Runtime Implementation Map
 2: 
 3: ## Shared UI
 4: 
 5: - `packages/ui/src/lib/opencode/client.ts`: OpenCode v2 SDK wrapper, current-directory handling, runtime-aware SDK client.
 6: - `packages/ui/src/lib/runtime-fetch.ts`: runtime HTTP URL resolution and auth while preserving SDK `Request` fidelity.
 7: - `packages/ui/src/lib/runtime-url.ts`: browser/realtime URL construction.
 8: - `packages/ui/src/lib/runtime-auth.ts`: bearer state and short-lived URL-token minting.
 9: - `packages/ui/src/lib/api/types.ts`: shared `RuntimeAPIs` contract.
10: - `packages/ui/src/contexts/RuntimeAPIProvider.tsx`: React provider and runtime API wrappers.
11: - `packages/ui/src/hooks/useRuntimeAPIs.ts`: React consumption path.
12: 
13: ## Web And Server
14: 
15: - `packages/web/src/runtimeConfig.ts`: initializes runtime URL/auth and web APIs.
16: - `packages/web/src/api/index.ts`: composes web `RuntimeAPIs`.
17: - `packages/web/server/lib/opencode/core-routes.js`: installs OpenChamber route families.
18: - `packages/web/server/lib/opencode/feature-routes-runtime.js`: explicit feature route registration.
19: - `packages/web/server/lib/opencode/proxy.js`: generic OpenCode proxy fallback.
20: - `packages/web/server/lib/ui-auth/ui-auth.js`: session and URL-token route gates.
21: 
22: ## VS Code
23: 
24: - `packages/vscode/webview/main.tsx`: webview fetch routing and local-route handling.
25: - `packages/vscode/webview/api/index.ts`: webview `RuntimeAPIs` composition.
26: - `packages/vscode/webview/api/bridge.ts`: request, session-message, and SSE bridge helpers.
27: - `packages/vscode/webview/requestBodyTransport.ts`: byte-preserving request-body extraction.
28: - `packages/vscode/src/bridge-proxy-runtime.ts`: extension-host OpenCode forwarding.
29: - `packages/vscode/src/bridge-*-runtime.ts`: owning native/local handlers.
30: 
31: ## Runtime Switching
32: 
33: `packages/ui/src/lib/runtime-switch.ts` updates endpoint/auth state and emits the runtime-change event. `apps/runtimeEndpointReset.ts` reconnects SDK clients and resets runtime-scoped stores/transports. Web and desktop reset a change of runtime from `main.tsx`, outside the auth and compatibility gates, because those gates unmount `App` and a switch made from their host switcher must still reset. A same-runtime credential change (the login gate re-applying the endpoint with a new token) resets only through `App`, so signing in keeps the unlocked host's state. Mobile subscribes from `MobileApp`, which separates transport switches from runtime switches.
34: 
35: ## Tests To Prefer
36: 
37: - HTTP/request fidelity: `packages/ui/src/lib/runtime-fetch.test.ts`
38: - URL/auth: `packages/ui/src/lib/runtime-url.test.ts`, `runtime-auth.test.ts`
39: - Server auth: `packages/web/server/lib/ui-auth/ui-auth.test.js`
40: - Generic proxy: `packages/web/server/opencode-proxy.test.js`
41: - Dev-server tunnel: `packages/web/server/lib/dev-tunnel/tunnel.test.js`
42: - VS Code bridge: `packages/vscode/webview/api/bridge.test.ts`
43: - VS Code proxy: `packages/vscode/src/bridge-proxy-runtime.test.js`
````

## File: references/ui-api-decoupling/references/runtime-parity.md
````markdown
 1: # Runtime API And Parity
 2: 
 3: ## Extending `RuntimeAPIs`
 4: 
 5: 1. Add or extend the shared interface in `packages/ui/src/lib/api/types.ts`.
 6: 2. Implement web behavior under `packages/web/src/api/*` and compose it in `packages/web/src/api/index.ts`.
 7: 3. Implement VS Code webview behavior under `packages/vscode/webview/api/*`.
 8: 4. Add extension-host bridge handlers when filesystem, git, settings, or manager access is required.
 9: 5. Keep Electron shared through the web runtime unless behavior is inherently native.
10: 6. Register APIs through app entrypoints and consume via `RuntimeAPIProvider` hooks.
11: 
12: React components use `useRuntimeAPIs()` or `useRuntimeAPI()`. Non-React modules use `getRegisteredRuntimeAPIs()` only when hooks are impossible. Do not introduce direct reads of `window.__OPENCHAMBER_RUNTIME_APIS__` in feature code.
13: 
14: ## VS Code Route Decisions
15: 
16: | Route type | VS Code behavior |
17: |---|---|
18: | OpenChamber local route | Handle in the webview and bridge to extension host when needed |
19: | Official OpenCode route | Forward through the generic OpenCode proxy |
20: | SSE | Use the dedicated SSE bridge, never generic proxy |
21: | Session message POST | Use the dedicated session-message path |
22: | Unsupported native feature | Return stable explicit unsupported behavior, normally 501 JSON |
23: 
24: Silent empty fallback is not parity.
25: 
26: ## Electron Boundary
27: 
28: Electron normally reuses the web runtime/server implementation. Keep privileged shell behavior behind main/preload IPC and local-page gates.
29: 
30: - API base and shell identity may be broadly available for routing.
31: - Client tokens, home paths, filesystem/shell access, and privileged IPC remain local-page gated.
32: - Do not trust arbitrary loopback, `file://`, or `about:blank` origins as packaged UI.
33: - Remote pages and preview iframes must not gain local host privileges.
34: 
35: ## Shared Contract Rule
36: 
37: For every shared capability, decide web, Electron, VS Code, hosted-mobile, and Capacitor behavior explicitly. A stable unsupported response is acceptable; accidental fallthrough is not.
````

## File: references/ui-api-decoupling/guide.md
````markdown
 1: # UI API Decoupling
 2: 
 3: ## Core Boundary
 4: 
 5: - Official OpenCode API calls use `@opencode/client` (OpenCode 2.x, `/api/*` routes) through `opencodeClient`; only `packages/ui/src/lib/opencode/` sees wire types, everything else uses the domain model in `lib/opencode/model.ts`.
 6: - OpenChamber-owned HTTP capabilities use `RuntimeAPIs` where runtime-specific behavior exists, otherwise explicit OpenChamber routes through `runtimeFetch`.
 7: - Browser/realtime consumers use shared runtime URL/socket helpers.
 8: - Shared UI never hardcodes localhost, ports, API origins, credentials, or one runtime's transport assumptions.
 9: - Treat runtime adapters as the imperative shell: they own transport, auth, serialization, and platform mechanics. Shared feature code receives trusted contracts and owns domain decisions.
10: 
11: ## Classify First
12: 
13: | Need | Correct path |
14: |---|---|
15: | Official OpenCode endpoint | `opencodeClient` or its SDK client |
16: | SDK gap for official OpenCode | Narrow documented wrapper in `opencodeClient` preserving request fidelity |
17: | OpenChamber HTTP route | `runtimeFetch('/api/...')` |
18: | Runtime-owned capability | Extend `RuntimeAPIs` and implement each applicable runtime |
19: | Browser-owned authenticated URL | Runtime URL resolver and scoped URL auth |
20: | SSE/WebSocket | Owning realtime transport; also load `relay-transport` |
21: 
22: ## Name The Surfaces Before Editing
23: 
24: Before writing code that changes what a user can reach or do, write the surface list: every runtime this behavior exists on, and one line per runtime saying what happens there. Runtimes are web, Electron desktop, VS Code, hosted mobile, and Capacitor mobile.
25: 
26: The step is done when no runtime is missing a line. "Not applicable" is a line; silence is not. A stable unsupported response is a valid outcome, an accidental fallthrough is not.
27: 
28: Carry the list into the pull request *Affected surfaces* table. A runtime you cannot answer for goes in the list as unknown.
29: 
30: This applies to any user-reachable behavior, not only shared UI data access. A sequence that spans native shell, server, and renderer has surfaces too; so does a capability that only one runtime implements today.
31: 
32: ## Load References By Task
33: 
34: | Task | Required reference |
35: |---|---|
36: | Iframes, downloads, raw images, object URLs, URL tokens | `references/browser-assets-and-auth.md` |
37: | Adding runtime capabilities, VS Code behavior, Electron privilege/security, unsupported runtime behavior | `references/runtime-parity.md` |
38: | Locating implementations, route registration, runtime switching, or focused tests | `references/implementation-map.md` |
39: 
40: Load every matching reference before editing.
41: 
42: ## Rules
43: 
44: 1. **Call official OpenCode APIs through the SDK**, preserving its method, body, headers, query, auth, and abort signal.
45: 2. **Keep OpenChamber routes explicit.** Register them before the generic OpenCode proxy.
46: 3. **Use runtime APIs for runtime-owned capabilities.** Components consume hooks/providers, not runtime globals.
47: 4. **Resolve runtime state at call time.** Do not cache runtime base URLs, resolver output, credentials, or SDK clients across endpoint switches.
48: 5. **Let transport own auth.** HTTP uses runtime bearer handling; browser/realtime URLs use scoped short-lived URL auth where headers are impossible.
49: 6. **Never put long-lived client credentials in URLs.** Do not manually append URL tokens.
50: 7. **Authoritative fetches signal failure.** Adapters return a distinct failure result (`sync-state-invariants`, *Failure Is Not Empty*).
51: 8. **Keep privileges at the native/runtime boundary.** UI visibility and prompts are not authorization.
52: 9. **Parse at the boundary.** Treat external, persisted, bridge, IPC, and network payloads as unknown until a schema, parser, or narrow constructor produces the trusted type consumed by shared code. Do not validate fields and then continue passing the raw payload.
53: 10. **Model the real contract.** Prefer precise result/state unions and required dependencies over loose strings, boolean combinations, optional callback bags, `any`, or repeated casts. Make unsupported runtime behavior and failure distinct from valid empty success.
54: 11. **Keep adapters deep and bridges thin.** Hide meaningful protocol or platform mechanics behind an intention-revealing runtime operation; do not add pass-through layers that only rename SDK, fetch, or bridge calls.
55: 12. **Scope every OpenCode read to the directory being worked in.** Each such read starts that location with all its MCP servers, so one read per known project is a fan-out (`opencode-v2`, *Every directory-scoped read starts a location*).
56: 
57: ## HTTP Decision Rules
58: 
59: Pass route paths directly to `runtimeFetch`:
60: 
61: ```ts
62: await runtimeFetch('/health');
63: await runtimeFetch('/api/config/settings');
64: await runtimeFetch('/api/fs/raw', { query: { path } });
65: ```
66: 
67: Do not immediately fetch a URL produced by `getRuntimeUrlResolver()`. Use the resolver only when the browser/realtime API itself consumes the URL:
68: 
69: ```ts
70: const imageSrc = getRuntimeUrlResolver().authenticatedAsset('/api/fs/raw?path=diagram.png');
71: const eventUrl = getRuntimeUrlResolver().sse('/api/event');
72: ```
73: 
74: Plain `fetch` is reserved for intentional external origins that are not the active OpenChamber/OpenCode runtime.
75: 
76: ## Runtime Switch Safety
77: 
78: Review runtime base URL, auth, SDK clients, terminal/realtime transports, stores, session memory, and caches. Key caches by runtime identity where IDs, paths, or URLs can collide. Reset or reconnect affected state through the established runtime-switch flow.
79: 
80: Re-parse values obtained after a switch at their owning boundary. A type established for one runtime response does not make cached raw data from another runtime trustworthy.
81: 
82: ## Verification
83: 
84: - Official calls use SDK paths or documented SDK-gap wrappers.
85: - OpenChamber routes win before generic proxy fallback.
86: - Request fidelity, auth, abort, query, and body behavior are tested.
87: - Browser/realtime auth uses narrow allowlists and scoped tokens.
88: - Every applicable runtime has implementation or explicit unsupported behavior, and the surface list written before editing has a line for each.
89: - Runtime switching cannot reuse stale endpoint/auth/cache state.
90: - Privileged Electron/extension behavior is enforced outside the renderer.
91: - Focused transport, bridge, proxy, auth, and runtime tests pass.
````

## File: references/update-changelog/guide.md
````markdown
  1: ## Gate
  2: 
  3: Proceed only when the current message asks to update the changelog.
  4: 
  5: Write `changelog/unreleased.md` and nothing else. Never run `oc-dev create-release` or edit what it generates; `changelog/README.md` has the format. `bun run changelog:check` validates and writes nothing.
  6: 
  7: `unreleased.md` opens with a `title:` front matter line (see The title) and holds two sections:
  8: 
  9: - `## App` — Web, Desktop, Mobile/PWA, shared UI.
 10: - `## VS Code` — the extension only, written separately (see below).
 11: 
 12: ## The shape of a release
 13: 
 14: Each section (`## App`, `## VS Code`) is grouped; list only non-empty groups:
 15: 
 16: ```markdown
 17: ### New
 18: - **VS Code: comments on code.** Select lines, click the `+` in the gutter ... (thanks to @felipegenef)
 19: - Project actions in worktrees: a session in a worktree can use the parent project's saved actions (thanks to @mattv8).
 20: 
 21: ### Improvements
 22: - Chat: Markdown tables are readable again, columns take the width their content needs (thanks to @ChangeHow).
 23: 
 24: ### Fixes
 25: - Chat: huge patches in tool cards open without freezing the page (thanks to @karimodm).
 26: 
 27: ### SDK
 28: - Actions: use `mode: "background"` to handle a message action without opening a panel.
 29: 
 30: ### Misc
 31: - Bundled OpenCode updated to 2.1.
 32: ```
 33: 
 34: Where a change goes:
 35: 
 36: - **New** — something the user could not do before: a feature, a surface, a language.
 37: - **Improvements** — something they could do works better or reads clearer now.
 38: - **Fixes** — something was broken and showed a wrong result; the bullet names the symptom.
 39: - **SDK**: capabilities and API changes for extension authors, under `## App`. Name the API in backticks and what an author can build with it. Keep the same short bullet format; implementation internals belong in the PR. User-visible extension features and fixes stay in the regular groups.
 40: - **Misc** — bundled tool versions, packaging, platform support, retirements. Rarely more than a few lines.
 41: 
 42: The maintainer's calls on the borderline cases:
 43: 
 44: - A rework of something that already existed (multi-run moved into the composer) is an **Improvement**, however large.
 45: - Something that made the app hang or stutter (tooltips or menus jolting the whole window) is a **Fix**, named by that symptom.
 46: - Minor polish (a dialog laid out in two columns, quieter metadata text) gets no bullet at all.
 47: 
 48: The generator orders the groups and drops empty ones; version and date are its concern.
 49: 
 50: ## The title
 51: 
 52: Every release carries a one-line `title:` in its front matter. The website lists it beside the version and uses it as the heading of the release page, so it is the one line most people read. It answers "what would a user remember this release for":
 53: 
 54: - **Two to six words** naming the change most users will notice. For a fix-only patch, name what works again: `Terminal works again on Windows`, `Faster session switching`.
 55: - **Plain words, sentence case**; product names keep their casing. No area prefix with a colon, no trailing period, no version number, no credit.
 56: - **Never a category alone** (`Fixes`, `Stability`, `Improvements`, `Polish`) and **never a bare area** (`Git`, `Chat`): the title has to teach the reader something.
 57: - Two headliners at most, joined with `and`, and only when the release really has two.
 58: - **A small joke that still names the change** is the tradition: `Warm sessions, cold diffs`, `Tea time for git`, `Our monthly sidebar redesign`. Self-irony about our own habits lands best. Offer the maintainer a few, with a recommendation.
 59: 
 60: In `unreleased.md` it sits at the top:
 61: 
 62: ```markdown
 63: ---
 64: title: Comments on code in VS Code
 65: ---
 66: 
 67: ## App
 68: ```
 69: 
 70: ## The bullet
 71: 
 72: The reader is a user of the app. They never opened the code, they will not open the PR, and they give a bullet about five seconds. Write for that reader:
 73: 
 74: - **One sentence, two at most.** A bold highlight may take three. Under about 200 characters for a regular bullet.
 75: - **Name what they see or do.** The screen, the button, the gesture, the outcome. When a fix removed a symptom, name the symptom in plain words ("froze the page", "sent the comment by accident", "stopped at the first page").
 76: - **Plain words only.** Anything a user would have to look up is out: store, cache, route, payload, reconcile, authoritative, lifecycle, runtime, listing, revision, PTY, bridge. Internal component names are out unless the user sees them on screen.
 77: - **Area prefix, then the fact.** `Chat:`, `Settings/Providers:`, `Git:`, `Mobile:`, `Server:`, `CLI:`, `VS Code:` in the main file. A highlight bolds its prefix: `- **Project actions:** ...`.
 78: - **Details stay in the PR.** No commit hashes, file paths, numbers that do not change what the user does, or mechanism. One concrete number is fine when it is the whole point ("more than 200 sessions").
 79: 
 80: Worked example, same change:
 81: 
 82: > Weak: *a saved action counts as running exactly while its command runs. When the command exits, the stop icon goes away even if the terminal tab stays open, and a second client can start the action again. Every client shows the same run, and the sidebar marks a directory that has one. Sessions in a linked worktree can use the parent project's actions; they run in the worktree by default.*
 83: >
 84: > Good: *the running state of a saved action is reliable now. It shows as running only while the command is really running, every device sees the same state, and the sidebar shows which project has something running. Worktrees can use the parent project's actions.*
 85: 
 86: The weak version is accurate and lost the reader at the first comma. The good version keeps the three things a user notices and drops the mechanics that explain them.
 87: 
 88: Load the master router’s `references/communication-style/guide.md` and run its pattern scan over the finished sections; its rules on em dashes, hedging, and puffery apply here unchanged.
 89: 
 90: ## Gather
 91: 
 92: Determine the base and read everything through `HEAD`:
 93: 
 94: ```bash
 95: BASE=$(git describe --tags --match 'v*' --abbrev=0 2>/dev/null || git rev-list --max-parents=0 HEAD)
 96: git log --oneline "$BASE"..HEAD
 97: git diff --stat "$BASE"..HEAD
 98: ```
 99: 
100: A hotfix ships from a `release/X.Y` branch, so its tag is not in `main`'s history and `BASE` stays at the release before it. Its changes already reached users: leave out every commit a hotfix since `BASE` cherry-picked. The hotfix tags are the `v*` tags newer than `BASE` that are not ancestors of `HEAD`, and each picked commit carries a `(cherry picked from commit <sha>)` line:
101: 
102: ```bash
103: for tag in $(git tag --list 'v*' --no-merged HEAD); do
104:   git log --format=%B "$BASE".."$tag" | grep -oE 'cherry picked from commit [0-9a-f]+' | awk '{print $NF}'
105: done
106: ```
107: 
108: On a release branch, writing a hotfix's own notes, the range is `BASE..HEAD` of that branch: only the picked changes.
109: 
110: A squashed merge (subject ending in `(#123)`) or a `Merge pull request #123` commit hides the real change behind a terse subject. Read the PR: `gh pr view <number> --json number,title,body,author,mergedAt`. Distill its intent into the bullet shape above; the body's own wording is reviewer-facing and stays there. When `gh` cannot fetch it, use the commit and diff and say what remains uncertain.
111: 
112: **Follow-ups fold in.** A maintainer commit that completes or reworks a merged PR (a "complete ... follow-ups" commit, a reshaping merge) has no bullet of its own; its user-visible effect goes into the bullet of the PR it finished, written as one behaviour. Changes that affect neither app users nor extension authors (tooling, CI, tests, docs, dead-code removal, internal guards) get no bullet.
113: 
114: Gathering is complete when every user-visible or SDK change has evidence, a known platform reach, and a contributor identity where one exists.
115: 
116: ## Order and highlights
117: 
118: - Inside each group, sort by user impact: breaking changes, then what most users meet daily, then the rest, visual polish last.
119: - Bold the prefix of the strongest one to three bullets in the whole release and put each at the top of its group. A highlight introduces a capability, changes a common workflow, or fixes something severe. Size of the diff and effort spent are not reasons to bold.
120: - A change that is both a feature and a fix (a reworked area) gets one bullet in the group that describes what the user gains most; a second bullet only when the two halves are things a user would look for separately.
121: - Rank each changelog on its own; a main-app highlight is not automatically a VS Code highlight.
122: 
123: ## VS Code section
124: 
125: An entry belongs here only when the extension actually mounts the surface. Read the surface map in `packages/vscode/src/DOCUMENTATION.md`. Server-side changes have no entry here; the extension runs no OpenChamber server. Prefixes drop the `VS Code:` part. Bullets are written separately from the App section rather than tagged, so reachability is a decision made per bullet. When reachability is uncertain, leave the entry out; a false entry becomes a bug report.
126: 
127: ## Credit
128: 
129: End the bullet with `(thanks to @username)` using the GitHub login from the PR or commit. `yulia-ivashko` is credited like any contributor; her commits carry the author name `𝖎𝖚𝖑𝖎𝖎𝖆` or `Iuliia Ivashko` with the email `yulia.ivashko@gmail.com`, and both are her. The maintainer `btriapitsyn` gets no credit line: his work is the project's own and goes in like any other OpenChamber change. In a shared credit, drop only his login.
130: 
131: ## Done when
132: 
133: Read each finished section top to bottom and check every bullet:
134: 
135: - A user could point at it in the app within five seconds of reading it; an SDK entry tells an extension author which API to use and why.
136: - It is one or two sentences (three for a highlight) in plain words, with no mechanism and no contrast against the old behaviour.
137: - It sits in the group its wording claims (a Fix names a symptom, a New names a capability) and no higher than the bullets above it in impact.
138: - Empty groups are absent.
139: - It appears only in the section whose runtime receives it.
140: - Its contributor is credited.
141: - The `title:` line names the release's headline change in two to six plain words.
142: - `bun run changelog:check` passes; nothing else in the repo changed.
````

## File: references/writing-for-agents/references/audit-checklist.md
````markdown
 1: # Auditing an agent document
 2: 
 3: The checks below come from `SKILL.md`; each names the section that explains it. An audit reads the whole document, plus every file it points at, and is done when every check below has been applied to every passage, and each finding is written down in the form at the end.
 4: 
 5: ## Pointer (*Context pointers*)
 6: 
 7: - The description says what the document covers and when it applies, key use case first, without "I" or "you" ("Use when…" passes).
 8: - Each trigger names work the agent is about to do, never the symptom of one fixed bug.
 9: - No two triggers rename the same branch.
10: - Nothing in the description repeats what only the body needs.
11: 
12: ## Load (*The two loads*)
13: 
14: - Always-loaded text (an `AGENTS.md` line, a description) holds only what most sessions need. A rule only some work needs moves behind a pointer.
15: - A rule loaded with every change earns that place on most changes.
16: 
17: ## Structure (*Information hierarchy*, *File mechanics*)
18: 
19: - Steps come first and read in order; reference that only some branches reach is disclosed.
20: - One concept's definition, rules and caveats sit under one heading.
21: - `SKILL.md` stays under 500 lines; disclosed files link from it directly and say when to read them; a disclosed file over about 100 lines opens with its sections.
22: - A repeated deterministic operation is a script, marked run or read.
23: - Every step ends on a criterion that tells done from not done.
24: 
25: ## Freedom (*Degrees of freedom*)
26: 
27: - Fragile sequences give the exact command; open work gives goal, criteria and traps.
28: - A strict output shape is shown as a template or an example.
29: - Where options are listed, one is the default.
30: 
31: ## Wording (*Leading words*, *Reasons and emphasis*)
32: 
33: - One word per concept throughout.
34: - Each prohibition is a guardrail that cannot be said positively, and comes with the positive target. One that already stands next to its positive target ("use X, not Y" with X spelled out) passes.
35: - A reason is given where the agent would otherwise revert or overextend the rule, in a clause; incident stories, run numbers and dates are absent from rules.
36: - Capitals, MUST and NEVER appear only on a guardrail an agent was seen crossing.
37: 
38: ## Pruning (*Pruning*)
39: 
40: - No sentence a capable model already follows by default.
41: - No restatement of something one command or one file shows (scripts, a dependency list, config, directory layout). Knowledge the code does not show stays, even when it is about the code: a library's behaviour learned the hard way, why a setting has its value, which file is the reference to copy.
42: - No dated or superseded behaviour presented as current.
43: - No paragraph that only introduces the next one or summarises the previous one.
44: 
45: ## Ownership (*Pruning*, *Skill ownership in this repository*)
46: 
47: - A rule owned by another document appears here only as a pointer plus its local consequence.
48: - The same meaning is not stated twice within the document or across documents.
49: 
50: ## Proof (*Proving a document works*)
51: 
52: - A document with steps says how their outcome is checked, observably.
53: - A rule you doubt is needed at all, after the checks above, is listed for a run instead of cut. Name the few rules you actually doubt; a rule backed by the failure it describes needs no run.
54: 
55: ## Findings
56: 
57: One entry per finding, ordered by context saved:
58: 
59: - **Where**: file and line or heading.
60: - **Check**: the item above it fails.
61: - **Change**: the exact cut or rewrite, with the replacement text when there is one.
62: - **Saves**: about how many words, and from always-loaded or loaded-on-use text.
63: - **Risk**: what behaviour could change, and whether a run should confirm it before the change lands. "None" only for pure duplication or exposition.
64: 
65: Report a document that passes every check as clean in one line.
````

## File: references/writing-for-agents/guide.md
````markdown
  1: Reference for writing any document an agent consumes: a skill, an `AGENTS.md`, a doc reached by a pointer.
  2: 
  3: A document is done when a run proves it (*Proving a document works*). For an audit of existing documents, work through [`references/audit-checklist.md`](references/audit-checklist.md).
  4: 
  5: ## Context pointers
  6: 
  7: A **context pointer** is a reference held in the agent's context that names some out-of-context material and encodes the condition for reaching it. A skill's description is one; a line in `AGENTS.md` naming a doc is the same object. The pointer's _wording_, not its target, decides when the agent reaches the material, and how reliably. A must-have target behind a weakly worded pointer is a variance bug: sharpen the wording first, and inline the material only if sharpening fails.
  8: 
  9: A pointer does two jobs: state what the material is, and list the **branches** that should trigger reaching it (a branch is a distinct case the document handles, so different runs take different paths through it). Every word of an always-loaded pointer costs on every turn, so it earns even harder pruning than the body:
 10: 
 11: - **Front-load the leading word**: the pointer is where it does its triggering work.
 12: - **One trigger per branch.** Synonyms that rename a single branch are one branch written twice; collapse them and keep only genuinely distinct branches.
 13: - **Cut identity the body already carries.**
 14: - **Name the work, not an incident.** A trigger fires on what the agent is about to do ("OpenCode SDK calls", "bootstrap"); a fixed bug's symptom fires only when that bug is back. A rule learned from an incident lives in its canonical skill's body, with a one-line pointer in the skills loaded while that kind of code is written.
 15: 
 16: A skill's description is the pointer the agent picks it by, among every other skill's. Say what the skill covers and when it applies, key use case first, without "I" or "you" ("Use when…" is fine); hosts cut long descriptions (Claude Code at 1,536 characters), and the cut falls on the end. Agents pass over a matching skill more often than they load a wrong one, so name the concrete work and files that should trigger it rather than a category.
 17: 
 18: ## The two loads
 19: 
 20: Every document and pointer you add spends one of two budgets:
 21: 
 22: - **Context load** is the cost of always-loaded material on the agent's window: an `AGENTS.md` line, a skill description, a tool's description and its parameters' descriptions, anything sitting in context every turn, spending tokens and attention whether or not it fires. A skill's body joins it once loaded and stays for the rest of the session.
 23: - **Cognitive load** is the cost on the human: which documents exist and when to reach for each. The human is the index. Not a cost to minimise: it is the price of human agency; spend it where human judgement matters, remove it where it does not.
 24: 
 25: Material reached only through a pointer escapes context load at the price of the pointer's own line; material with no pointer at all rides entirely on cognitive load.
 26: 
 27: A skill the agent should never pick on its own (one a person starts by name) can drop its description from the agent's reach with `disable-model-invocation: true`: no context load, all cognitive load. Pick that only when nothing but a person ever starts it, since no other skill can reach it either.
 28: 
 29: ## Information hierarchy
 30: 
 31: A document is built from two content types: **steps** (the ordered actions the agent performs) and **reference** (definitions, rules, facts consulted on demand). The two mix freely: all steps (a recipe), all reference (a review's rules, this skill), or both. The core decision is where each piece sits on the **information hierarchy**, a ladder ranked by how immediately the agent needs the material:
 32: 
 33: 1. **In-file step** is the primary tier: what the agent does, in order.
 34: 2. **In-file reference** is consulted on demand. Often a legitimately flat peer-set (every rule of a review on one rung), which is a fine arrangement, not a smell.
 35: 3. **Disclosed reference** is pushed out into a separate file, reached by a context pointer, loaded only when the pointer fires. Spans a sibling file in the same folder through fully external reference that lives anywhere and any document can point at.
 36: 
 37: Push too little down and the top bloats; push too much and you hide material the agent actually needs.
 38: 
 39: **Progressive disclosure** is the move down the ladder (out of the main file and behind a pointer) so the top stays legible. Branching is the cleanest disclosure test: inline what every branch needs, and push behind a pointer what only some branches reach. When a document has steps, in-file reference that should be disclosed buries them and turns attending to them into a coin-flip: a variance lever, not just a legibility one.
 40: 
 41: **Co-location** is the within-file companion: where the ladder decides _how far down_ a piece sits, co-location decides _what sits beside it_ once there. Keep a concept's definition, rules, and caveats under one heading rather than scattered, so reading one part brings its neighbours with it. The test: the document should read like documentation written for the agent. Grouped material reads that way; scattered material does not. (Distinct from duplication: that repeats one meaning in two places; scattering fragments one meaning across many.)
 42: 
 43: **Sprawl** is the failure mode here: a document simply too long, even when every line is live and unique. Attention thins across the excess, and every extra line is one more to keep relevant. The cure is progressive disclosure and *When to split*.
 44: 
 45: ### File mechanics
 46: 
 47: - Keep a skill's `SKILL.md` under 500 lines; past that, disclose.
 48: - Link every disclosed file from `SKILL.md` itself, one level deep. An agent that reaches a file through another disclosed file often previews it instead of reading it whole.
 49: - Open a disclosed file longer than about 100 lines with a list of its sections, so a partial read still shows its scope.
 50: - Name files by what they hold (`updater-testing.md`, not `notes.md`).
 51: - A deterministic operation the agent would otherwise write each time belongs in a script. Say whether the agent runs it ("run `scripts/x.mjs`") or reads it as reference; running is the usual case, and only its output costs context.
 52: 
 53: ## Degrees of freedom
 54: 
 55: Match how tightly a passage binds the agent to how fragile the work is. A fragile or exact sequence (a migration, a release, a command whose flags matter) gets the exact command and no room. Work where several approaches are valid and context decides (a review, a design) gets the goal, the criteria and the known traps, and the agent picks the route. A passage that dictates steps for open work produces rote, wrong-for-the-case output; a passage that only gestures at fragile work produces improvisation where improvisation breaks things.
 56: 
 57: Where the output has a shape, show it: a template for a strict format, two or three input and output pairs for a style. One concrete example binds better than a paragraph describing it. Offer one default with its exception rather than a menu of equal options.
 58: 
 59: ## Steps and completion criteria
 60: 
 61: Every step ends on a **completion criterion**, the condition that tells the agent the work is done. Two properties make it a lever:
 62: 
 63: - **Clarity**: can the agent tell done from not-done? A vague bound ("understanding reached") invites **premature completion**: ending the step before it is genuinely done, attention slipping to _being done_. The visible steps still ahead (the **post-completion steps**) supply the pull; the criterion's clarity is the resistance. Defend in order: **sharpen the bound first** (local and cheap); only if it is irreducibly fuzzy _and_ you observe the rush, hide the later steps by splitting the sequence. Hiding only works across a real context boundary (a hand-off or a subagent dispatch; an inline call leaves the later steps in context and clears nothing).
 64: - **Demand**: how much it requires. "Every modified model accounted for" forces thorough work where "produce a change list" does not. Demand drives **legwork** (the digging the agent does within the work, latent in the wording rather than written as its own step), and it is not step-bound: "every rule applied" binds a body of flat reference just as "every step done" binds a sequence, which is how an all-reference document still carries an exhaustiveness bar.
 65: 
 66: The strongest criteria are both checkable and exhaustive. A step whose criterion is a validator's verdict (a check passes, a script reports nothing) can loop: run it, fix what it names, run it again.
 67: 
 68: ## When to split
 69: 
 70: Splitting one document into two spends one of the two loads, so split only when the cut earns it:
 71: 
 72: - **By sequence**: split a run of steps where the post-completion steps tempt the agent to rush the one in front of it. Keeping them out of view drives more legwork on the current task. Beware the reverse: merging sequences exposes each step's later steps to what follows, inviting premature completion.
 73: - **By invocation**: split off a skill when a distinct leading word should trigger it on its own (a word you actually use in your prompts), or another skill must reach it. You pay context load for the new always-loaded description, so that independent reach has to be worth it.
 74: 
 75: ## Leading words
 76: 
 77: A **leading word** is a compact concept already living in the model's pretraining that the agent thinks with while running the document (_lesson_, _fog of war_, _tracer bullets_). Repeated as a token, never as a sentence, it accumulates a distributed definition and anchors a whole region of behaviour in the fewest tokens, by recruiting priors the model already holds. Coining your own works if you define it clearly, but a made-up word recruits no priors: you pay in definition tokens what a pretrained word gives free; reach for an existing word first.
 78: 
 79: It anchors twice. In the body, _execution_: the agent reaches for the same behaviour every time the word appears, and inside flat reference it focuses attention on a class of thing to look for. In a pointer, _invocation_: when the same word lives in your prompts, your docs, and your codebase, the agent links that shared language to the material and reaches it more reliably. Keep one word per concept for the whole document: three names for one thing read as three things.
 80: 
 81: Hunt for opportunities to refactor with leading words. A triad spelled out at three sites, a pointer spending a sentence to gesture at one idea. Each is a passage begging to collapse into a single token:
 82: 
 83: - "fast, deterministic, low-overhead" → _tight_ (a _tight_ loop).
 84: - "a loop you believe in" → _red_, turning a fuzzy gate into a binary observable state (the loop goes _red_ on the bug, or it doesn't).
 85: 
 86: Assume every document is carrying restatements that leading words retire.
 87: 
 88: **Negation** is the failure mode beside this lever: steering by prohibition drags the forbidden behaviour into context and makes it _more_ available, not less. _Don't think of an elephant_, and the elephant is all there is; the negation is a weak modifier the strongly-activated concept overruns, so the ban half-reads as an instruction to do the thing. Prompt the **positive**: state the target behaviour ("write one-line comments") so the banned one is never spoken. A prohibition earns its place only as a hard guardrail you cannot phrase positively; even then, pair it with the positive target so attention lands on what to do.
 89: 
 90: ## Reasons and emphasis
 91: 
 92: A rule followed without its reason is applied where it does not fit and dropped where it does. Give the reason when it changes what the agent does: when, without it, the agent would "fix" the rule back, or apply it past its case. One clause is usually enough ("because a stash takes every session's work"). The story of how the reason was found (the incident, the dates, the numbers of that run) is history, and stays out of the rule.
 93: 
 94: Capitals, MUST and NEVER are emphasis, and emphasis is spent: when everything is loud the agent ranks by volume, not by stakes. Prefer the reason. Reach for a stronger word only for a guardrail you have watched an agent cross with the plain one in place.
 95: 
 96: ## Pruning
 97: 
 98: - Keep each meaning in a **single source of truth**: one authoritative place, so changing the behaviour is a one-place edit. **Duplication** (the same meaning in more than one place) costs maintenance and tokens, and inflates a meaning's prominence on the ladder past its real rank.
 99: - For cross-document guidance, name one canonical owner. Other documents point to it and state only their local consequence; they do not restate the shared rule.
100: - A module's `DOCUMENTATION.md` owns that module's facts and invariants; a skill names it and keeps only the rule that spans modules.
101: - The **environment** is a source of truth too (`package.json` scripts, config files, the directory layout, `--help` output), and a document that restates it is a **cache**: a copy of a lookup, earning its load only when the lookup is expensive. Cache what the agent cannot find by looking: the unwritten convention, the reason behind a choice, the gotcha no config confesses. Leave the one-file, one-command lookups to the environment, where they cannot go stale.
102: - Check every line for **relevance**: does it still bear on what the document does? A line loses relevance by never bearing on the task (mere exposition, or a branch that should be disclosed) or by going stale as the behaviour or world it describes changes. Shorter documents are easier to keep relevant. Without a pruning discipline the default fate is **sediment**: stale layers that settle because adding feels safe and removing feels risky, until you must core down through them to find what is still live. A dated fact ("since 2026-09", "the old API until August") is sediment in waiting: state the current behaviour, and keep a past one only where agents still meet it, under its own heading.
103: - Hunt **no-ops** sentence by sentence: an instruction the model already obeys by default pays load to say nothing. The test (does it change behaviour versus the default?) is model-relative, not reader-relative: two people disagreeing about a no-op disagree about the default, and settle it by running the document, not by debate. When a sentence fails, delete the whole sentence rather than trim words from it. The test also grades leading words: a word too weak to beat the default (_be thorough_ when the agent is already thorough-ish) is a no-op, and the fix is a stronger word (_relentless_), not a different technique.
104: - In a tool description, a parameter description that repeats what the name and type already say is a no-op. Say each thing once and keep always-loaded text to the minimum, accepting a small risk on weak models over verbose descriptions every model pays for.
105: 
106: ## Proving a document works
107: 
108: A document is a hypothesis about what an agent does with it, and a run is the only test. Writing one well is not proof that it works.
109: 
110: 1. **Start from an observed failure.** Run a fresh agent on a real task without the document, or with the current one, and note where it goes wrong. Write only what closes that gap; a rule for a failure nobody has seen is a guess that costs load forever.
111: 2. **Run the task again with the document**, in a fresh agent that has none of the writing conversation: a subagent or a new session, given the task the way a person would phrase it. The author's own context fills every gap the document leaves, so the author's run proves nothing.
112: 3. **Read the transcript, not only the result.** What did the agent read, skip, or read twice? Which rule did it follow, which did it quote and then break, where did it spend time for nothing? A file never opened is badly pointed at or not needed; a section read every time may belong higher up. A rule broken while it sat in context is a wording problem: look for a passage that still teaches the opposite (a sibling parameter's description, an example) before blaming where the rule sits. Tool descriptions are in the system prompt from the first turn, so "read too late" never explains one.
113: 4. **Run it on the smallest model that will execute it.** A document that works on a large model can leave a small one guessing; one tuned for a small model over-explains to a large one. Run the same document on a weak and a strong model: the runs may differ in how much real work the model found (defects, evidence), never in the judgments the document should make (what to skip, when to ask, what counts as verified, the output's shape, what gets posted). Sort each miss into "the document didn't say" (fix the document) and "the model didn't find it" (accept). A weak model is the more honest test, because a strong one guesses past the gaps. Which model runs the document stays the caller's choice, outside the document.
114: 5. **For a pointer, test the trigger.** A few realistic requests that should fire it, and a few near misses that share its words but need something else. A request that does not fire it is a description problem, not a body problem.
115: 
116: ## Skill ownership in this repository
117: 
118: | Concern | Canonical skill |
119: |---|---|
120: | Product decisions | root `AGENTS.md` |
121: | PR verdicts, pickup mode, review output | `pr-review` |
122: | Public text (closes, declines, thanks) | `communication-style` |
123: | Change scope, abstraction discipline, and validation risk | `openchamber-change-discipline` |
124: | State authority, reconciliation, optimistic state, and lifecycle correctness | `sync-state-invariants` |
125: | Isolated-space trust boundaries and the evidence that each one holds | `isolated-space-boundary` |
126: | Enterprise mode: what counts as egress or exposure, how it is gated, and administrator knobs | `enterprise-boundary` |
127: | Measurement, hot-path cost, caching performance, and optimization evidence | `performance-engineering` |
128: | Shared UI API and runtime boundaries | `ui-api-decoupling` |
129: | WebSocket/SSE and private relay mechanics | `relay-transport` |
130: | Electron native ownership and privilege boundary | `desktop-shell` |
131: | UI tokens, primitives, icons, and animation styling | `theme-system` |
132: | Visual language and interaction patterns: depth, surfaces, stability, sizing, composition, density | `openchamber-ui-guidance` |
133: | Layout direction: logical sides, physical exceptions, and direction-aware geometry | `rtl-layout` |
134: | Settings composition and search behavior | `settings-ui-patterns` |
135: | How human-facing text and replies read | `communication-style` |
136: | UI strings and localization | `locale-ui-patterns` |
137: | Agent-facing document structure and context pointers | `writing-for-agents` |
138: 
139: Before adding guidance to a skill, find its owner in the table; for a rule another skill owns, add a pointer to that skill plus the local consequence.
````

## File: SKILL.md
````markdown
 1: ---
 2: name: openchamber
 3: description: Use for OpenChamber development, architecture, UI, desktop, CLI, synchronization, transport, security, performance, simulator workflows, issue or PR triage, changelog, and project or agent documentation.
 4: ---
 5: 
 6: # OpenChamber master router
 7: 
 8: Select and read the guides relevant to the request before acting. Combine guides when work crosses areas. Guides retain their own supporting references and scripts; resolve their relative paths from the guide directory. Follow the user's instructions and the current environment's tool and authorization rules when a guide differs.
 9: 
10: For source changes, also read change-discipline. Apply communication-style when writing project-facing prose and locale-ui-patterns when changing user-facing UI text. For agent-facing instructions, apply writing-for-agents. Load update-changelog only when explicitly requested. Repository-specific facts and commands should be checked against the current checkout before use.
11: 
12: ## Route by task
13: 
14: - [change-discipline](references/change-discipline/guide.md): Use when implementing, fixing, refactoring, or otherwise modifying OpenChamber source code, dependencies, exports, build configuration, generated assets, package contracts, or module ownership.
15: - [clack-cli-patterns](references/clack-cli-patterns/guide.md): Use when creating or modifying OpenChamber CLI commands, prompts, terminal output, non-TTY behavior, `--quiet`, or `--json` behavior.
16: - [communication-style](references/communication-style/guide.md): Rules for everything a person reads, from your own replies in a session to documentation, UI copy, PR and issue comments, release notes, and posts. Strips AI-generated patterns so the text reads like a person wrote it.
17: - [desktop-shell](references/desktop-shell/guide.md): Use when changing Electron main/preload code, desktop IPC, native windows, menus, dialogs, notifications, updater behavior, deep links, SSH or tunnels, child processes, packaged startup, or Windows process spawning, and when driving or inspecting the desktop window (dev or installed) over CDP.
18: - [drag-to-reorder](references/drag-to-reorder/guide.md): Use when implementing or modifying OpenChamber sortable or drag-to-reorder behavior, especially `@dnd-kit`, touch/mobile interactions, variable-width items, or wrapping layouts.
19: - [isolated-space-boundary](references/isolated-space-boundary/guide.md): Use when changing isolated-space trust boundaries: container hardening, networks and gatekeeper policy, exec and lifecycle, grants and credentials, code transfer and apply, dispatcher isolation, preview content, or tests of these protections.
20: - [locale-ui-patterns](references/locale-ui-patterns/guide.md): Use when creating or modifying OpenChamber UI text, labels, buttons, placeholders, aria labels, empty states, toasts, dialogs, settings copy, navigation labels, or any user-facing strings.
21: - [performance-engineering](references/performance-engineering/guide.md): Use when measuring, profiling, or comparing performance; when implementing or reviewing code on startup, interaction, render, scroll, event, polling, synchronization, list-processing, store-selector, cache, indexing, or high-volume data paths; when users report lag, freezes, jank, high CPU, memory growth, heavy network traffic, slow startup, or performance regressions; when writing motion, keyboard or focus handling for the iOS app; and before accepting memoization or caching as a fix for repeated work.
22: - [relay-transport](references/relay-transport/guide.md): Use when adding or changing OpenChamber WebSocket, SSE, streaming, realtime endpoints, shared UI sockets, runtime transport internals, private relay behavior, or files under the UI/server relay modules.
23: - [serve-sim](references/serve-sim/guide.md): Use when working with the OpenChamber iOS Simulator app without opening Xcode - boot/install/launch the Capacitor iOS app, start a browser stream, tap/type/gesture/rotate, inspect accessibility, or hand a simulator URL to the user.
24: - [settings-ui-patterns](references/settings-ui-patterns/guide.md): Use when creating or modifying OpenChamber Settings pages, dialogs, controls, configuration surfaces, responsive Settings layouts, or Settings search behavior.
25: - [sync-state-invariants](references/sync-state-invariants/guide.md): Use when changing session synchronization, bootstrap or reconnect state, event reducers, polling, optimistic updates, message queues, live activity, ordering/reconciliation, runtime-scoped caches, or directory-dependent session behavior.
26: - [theme-system](references/theme-system/guide.md): Use when creating or modifying OpenChamber UI components, styling, colors, buttons, visual states, themes, or icons.
27: - [triage-issues](references/triage-issues/guide.md): Load when asked to triage, clean up, batch-process, or work through the issue backlog — covers the mechanical sweep (stale-fixed, dead needs-info, duplicates), fan-out assessment, approved batch actions, and rounds of decision cards for feature requests. Also load to draft or publish a security advisory (GHSA) for a vulnerability report.
28: - [triage-prs](references/triage-prs/guide.md): Load when asked to triage, clean up, batch-process, or work through the open PR queue or backlog — covers the mechanical sweep (stale, conflicts, duplicates), fan-out verdict reviews, and approved batch actions.
29: - [ui-api-decoupling](references/ui-api-decoupling/guide.md): Use when creating or modifying OpenChamber shared UI data access, OpenCode SDK calls, `RuntimeAPIs`, runtime fetch/auth/URLs, authenticated browser assets, bridges/proxies, runtime switching, or server API routes.
30: - [update-changelog](references/update-changelog/guide.md): Use only when the maintainer explicitly asks to update the changelog — then write `changelog/unreleased.md` (main app and VS Code extension) summarizing changes since the latest git tag.
31: - [writing-for-agents](references/writing-for-agents/guide.md): Writing documents for agents. Use when creating or editing skills, AGENTS.md, agent definitions, or docs agents reach through instructions or context pointers, and when auditing them.
````
