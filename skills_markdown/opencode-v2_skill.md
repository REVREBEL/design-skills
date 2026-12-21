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
```
references/
  builtin-tools.md
  mcp-spawn-probe.md
  session-load-sweep.md
SKILL.md
```

# Files

## File: references/builtin-tools.md
```markdown
 1: # Hiding a built-in tool from the managed OpenCode
 2: 
 3: Each way below drops the tool from the model's list, not only its call.
 4: Sources: `packages/core/src/tool.ts`, `plugin/internal.ts`,
 5: `plugin/supervisor.ts`, `tool/plugin/opencode.ts` in the reference checkout.
 6: 
 7: 1. **Tool transform in our generated plugin.** `setup({ tool: { transform } })`
 8:    gets an editor with `remove(id)` and `update(id)`; `id` is the effective
 9:    name `<namespace>_<name>` (`opencode_worktree_create`). Internal plugins
10:    register before config packages and transforms replay in registration
11:    order, so our `remove` sees the built-ins.
12: 2. **Permission deny.** A rule `{ action: <tool's permission>, resource: "*",
13:    effect: deny }` drops the tool in `Tool.snapshot` (`whollyDisabled`). The
14:    permission is the effective name unless the tool sets its own:
15:    edit/write/patch and `opencode_worktree_remove` use `edit`. Denying
16:    `execute` turns Code Mode off, and its tools then come back as direct
17:    tools, so it hides nothing.
18: 3. **Disable an internal plugin.** `-<plugin.id>` in the config `plugins`
19:    list. `managed-config-file.js` writes `-opencode.browser` into
20:    `opencode.managed.json`, and `-opencode.tool.image-generate` while
21:    `openchamber_image` is on.
22: 
23: `opencode.tools` holds `session_rename`, `session_move`, `worktree_create`,
24: `worktree_list`, `worktree_remove` and `models`, all Code Mode only
25: (`codemode: true`; `session_move` and `worktree_*` pinned), so they sit in the
26: `execute` catalog, present whenever any Code Mode tool is. It also registers a
27: session `context` hook that adds a system line pointing agents at
28: `tools.opencode.session_move` on every request. Disabling `-opencode.tools`
29: removes the tools and that line together.
30: 
31: A plugin's `session.hook("context")` can edit `event.system` and
32: `event.tools` per request, for a change narrower than the three above.
```

## File: references/mcp-spawn-probe.md
```markdown
 1: # Counting MCP starts per directory on a cold launch
 2: 
 3: Answers "which directories does a launch start, and which request started
 4: each". Done when every started directory is matched to the request and call
 5: stack that started it.
 6: 
 7: 1. **Fake MCP.** A Python stdio server that appends
 8:    `start <name> pid=<pid> cwd=<cwd>` to a log, then answers `initialize`,
 9:    `tools/list`, `prompts/list` and `resources/list`. Declare it three times in
10:    a scratch `XDG_CONFIG_HOME/opencode/opencode.json`:
11:    `{"mcp":{"servers":{"alpha":{"type":"local","command":["python3","<script>","alpha"]}}}}`.
12: 2. **Workspace.** Several scratch git projects plus worktrees, listed in a
13:    scratch `OPENCHAMBER_DATA_DIR/settings.json` `projects` array with
14:    `lastDirectory`. Create sessions with `POST /api/session` and body
15:    `{"location":{"directory":...}}`; that starts no location. Use the same
16:    path spelling the UI will (on macOS `/tmp` resolves to `/private/tmp`,
17:    and two spellings start two locations).
18: 3. **Server with a request log.** Run the API server and vite directly under
19:    `env -i` with scratch `XDG_*` dirs, `OPENCHAMBER_DATA_DIR`,
20:    `OPENCHAMBER_PORT`, `OPENCHAMBER_RELAY_HOST=off` and
21:    `OPENCODE_BINARY` (the installed app's bundled CLI): in `packages/web`,
22:    `bun --preload <fetch-log.mjs> server/index.js --port <api>` and
23:    `bun x vite --port <ui>`. `BUN_OPTIONS` breaks `bun run dev`, so the
24:    preload only works this way. The preload wraps `globalThis.fetch` and logs
25:    each server-to-OpenCode `/api/*` call with its `x-opencode-directory` and
26:    stack.
27: 4. **Browser with a request log.** Headless Chrome through
28:    `scripts/perf/cdp.mjs`; `Page.addScriptToEvaluateOnNewDocument` wraps
29:    `window.fetch` and records `new Error().stack` per `/api/*` call. Leave the
30:    Debugger domain off: async stack depth stalls the vite dev page. Open the UI
31:    once with `?session=<id>` and once without; without a session it lands on a
32:    chat draft, whose directory starts too.
33: 5. **Correlate.** OpenCode's log at `XDG_DATA_HOME/opencode/log/opencode.log`
34:    prints `location services booted directory=...` with a timestamp; match it
35:    to the request logged just before it.
36: 
37: Restart the whole stack between runs. OpenCode keeps locations running, and a
38: fan-out triggered by the catalog events of a fresh start only shows cold.
39: Stop only the processes you started.
```

## File: references/session-load-sweep.md
```markdown
 1: # Measuring session loads on the live managed server
 2: 
 3: Times session reads on real data, the way the UI makes them. Done when every
 4: session in the sweep has its timings next to its message counts.
 5: 
 6: 1. **Reach the server.** The port is in `ps` (`opencode serve --hostname
 7:    127.0.0.1 --port N`); Basic auth user `opencode`, password
 8:    `$OPENCODE_PASSWORD` from the agent shell.
 9: 2. **Read what the UI reads:** `GET /api/session/:id`,
10:    `GET /api/session/:id/message?limit=100` (the client's page size;
11:    OpenCode's default is 50, the maximum 200) and
12:    `GET /api/session?parentID=<id>`. These carry no location middleware, so a
13:    sweep over every session starts no MCP servers. Re-check
14:    `protocol/src/api.ts` and `groups/session.ts` / `groups/message.ts` on a
15:    newer tag first: a route that gains the middleware turns the sweep into one
16:    MCP fleet per directory.
17: 3. **Counts** come from the `session_v2` and `session_message` tables in
18:    OpenCode's database (`~/.local/share/opencode/opencode.db`), opened with
19:    `sqlite3 -readonly`. 2.x has no todo route, so per-session task counts are
20:    not available.
21: 4. **Cold versus warm.** The count queries read whole tables and warm the OS
22:    file cache, so timings after them are warm reads. A cold read needs a
23:    reboot or `sudo purge` first.
24: 
25: Sweep sequentially. A full sweep raises the server's RSS for a few minutes
26: (it more than doubled on a 10 GB database), then it falls back.
```

## File: SKILL.md
```markdown
  1: ---
  2: name: opencode-v2
  3: description: Load for any work that touches OpenCode, including its routes, events, message or session shapes, plugins, the pinned CLI/client version, "what's new in OpenCode 2.x", or a bug that looks like OpenCode behaving differently than OpenChamber expects.
  4: ---
  5: 
  6: # OpenCode 2.x in this repository
  7: 
  8: A bug report that mentions 1.x behaviour (`/session` without `/api`, `message.updated`
  9: events, `auth.json`, `@opencode-ai/sdk`) describes the old world. Answer from
 10: the 2.x code.
 11: 
 12: ## Where the boundary lives
 13: 
 14: - `packages/ui/src/lib/opencode/client.ts` — every official OpenCode call the
 15:   shared UI makes; `projection.ts` turns wire shapes into the OpenChamber
 16:   domain model in `model.ts`; `events.ts` translates wire events;
 17:   `plugins.ts` translates the experimental plugin routes; `session-stats.ts`
 18:   translates the experimental `session.stats` usage route; `websearch.ts`
 19:   translates web search (providers, the `websearch` config choice, keys, the
 20:   tool's text result and its first-use consent form). Rendering and stores
 21:   read the domain model; fix a missing field there, never with a shim.
 22: - `packages/web/server/lib/opencode/proxy.js` forwards `/api/*` as-is (2.x
 23:   serves under `/api` itself) and folds OpenChamber-owned session state into
 24:   the records it serves. `env-runtime.js` launches `opencode serve`.
 25: - Plugins OpenChamber generates for OpenCode: `plugin-spec.js` and
 26:   `agent-tool/runtime.js`, declared through the watched
 27:   `<dataDir>/opencode.managed.json` (`OPENCODE_CONFIG`), so a settings change
 28:   applies without a restart. Only the binary, port and external toggle restart.
 29: - OpenCode watches `opencode.json` and agent files itself: an edit reaches
 30:   sessions already open, with no restart or new session. Check what loaded with
 31:   `opencode api get /api/agent -H "x-opencode-directory: <project dir>"`.
 32: - Hiding a built-in OpenCode tool from the managed child:
 33:   [references/builtin-tools.md](references/builtin-tools.md).
 34: 
 35: ## Every directory-scoped read starts a location
 36: 
 37: On 2.x a read through the location middleware builds that directory's
 38: location, and the build starts every configured local MCP server for it. The
 39: location then lives until an hour without session events. So each read names
 40: a directory, and only one the user is working in:
 41: 
 42: - **Which routes:** agent, plugin, model, provider, integration, mcp, usage,
 43:   form, permission request list, fs, command, skill, rpc, pty, shell,
 44:   reference, vcs, websearch, config, location (`protocol/src/api.ts` lists the
 45:   groups with `locationMiddleware`). Session routes resolve the session's own
 46:   location; `GET /api/session`, `/api/session/active`, `/api/credential` and,
 47:   since 2.2.0, `/api/project` are global and start nothing. Since 2.2.0 the
 48:   session update (except generating a title), fork and agent and model
 49:   switches no longer build the session's location either.
 50: - **How the directory travels:** the `x-opencode-directory` header,
 51:   percent-encoded, or a `location[directory]` query. A `?directory=` query is
 52:   ignored.
 53: - **A read without one** answers for OpenCode's own working directory, the
 54:   user's home for a managed OpenCode, and starts a fleet there. The UI reads
 55:   through `opencodeClient` with the current directory; server code with no
 56:   directory of its own uses the lifecycle's `getDefaultOpenCodeDirectory()`,
 57:   the last-used directory it warmed at startup.
 58: - **Fan-out is the failure:** a loop over every project, worktree or store
 59:   directory starts one fleet each. A refresh after a catalog event re-reads
 60:   only the directories the events named; they are already running.
 61: - **Releasing one:** 2.x has no `/instance/dispose`. `DELETE /api/debug/location`
 62:   (`client.debug.location.evict`) with the directory disposes that location;
 63:   `GET /api/debug/location` lists the running ones and starts none.
 64: 
 65: A report of processes multiplying, memory climbing with MCP servers enabled,
 66: or MCP servers starting in projects nobody opened: reproduce it with
 67: [references/mcp-spawn-probe.md](references/mcp-spawn-probe.md) before reading
 68: code.
 69: 
 70: ## Workarounds for what 2.x cannot do
 71: 
 72: Each exists because 2.x has no route for it. When a tag adds the route,
 73: the workaround goes and the record comes from OpenCode.
 74: 
 75: - **Archive entries an older OpenChamber kept**: `session-archive.js` pushes
 76:   `archive-store.js` entries to OpenCode after start
 77:   (`packages/web/server/lib/opencode/DOCUMENTATION.md`, session archive state).
 78: - **1.x sessions created after the one-shot migration**:
 79:   `v1-migration-topup.js` rewinds the migration cursor before a managed start,
 80:   only when no revisited session has 2.x activity.
 81: - **Error bodies**: the generated client drops the body of an HTTP status a
 82:   route does not declare, so session update/delete/archive report the status
 83:   without OpenCode's message or log `ref`.
 84: 
 85: An upstream ask is the last resort. Solve it on our side first: provider-specific
 86: failure handling, for one, goes in the managed `limit-failover` plugin, whose
 87: session `retry` hook fires on every failure while attempts remain (non-retryable
 88: ones too, with `decision.retry: false`). An item joins the ask list only once
 89: verified in OpenCode's code and the provider's docs; never list one as "if so,
 90: it drops". Behaviour that may be intended goes up as "bug or intended?", not
 91: as a fix.
 92: 
 93: Open asks upstream (OpenCode Slack): declaring 500 bodies on session
 94: mutations; `agent.list` waiting for plugin activation the way `model.list`
 95: and `provider.list` do (done in 2.2.0, dropped again in 2.2.7 by #62796, so
 96: the cold-catalog recovery in `useConfigStore` stays); built-in provider plugins setting
 97: attribution headers only when the client has not set its own, so a client can
 98: name itself to a provider (today some plugins overwrite provider-level
 99: headers). Dropped: an import route for missing 1.x
100: sessions (the top-up workaround is enough). Check the newest tag before re-asking.
101: 
102: Watched upstream issues, checked on every new tag (status with
103: `gh issue view <n> --repo anomalyco/opencode`, then the tag's diff):
104: 
105: - **#59605**: `generate/*` runs in the `~/.config/opencode` location since
106:   #44773, so each call starts a second copy of every local MCP server. Until
107:   it is fixed, Jev stays off OpenCode's `generate/decisions`; once it is,
108:   Jev calls can move to that route (`routing/DOCUMENTATION.md`).
109: - **#59606**: `PredicateQuestion` had no `criteria`. 2.2.7 adds an optional
110:   `criteria: { true?, false? }` (#62819) while the issue stays open, so the Jev
111:   features that ask yes/no questions with true/false criteria
112:   (`session-work/questions.js`, `session-goal/audit.js`) can move once #59605
113:   is fixed, after re-measuring their wording against OpenCode's prompt.
114: 
115: ## Settled: ours stays, rejected
116: 
117: Maintainer decisions. A "what's new" report proposes these again only when a
118: tag brings a capability that answers the stated reason.
119: 
120: - **Kept ours:** the server-owned message queue over the 2.x inbox; OpenChamber's
121:   git routes over 2.x `vcs` beyond `vcs.get`/`vcs.init`; the `agent-tool`
122:   plugin over client MCP (`mcp.client`), whose tools are per directory,
123:   visible to every client there including the TUI, always behind Code Mode,
124:   without plugin hooks or metadata, and cost one more MCP server per client
125:   and directory.
126: - **Rejected:** a `session.context` breakdown card. The route returns raw
127:   messages, so any per-category numbers would be estimates, and the
128:   maintainer wants no inaccurate figures.
129: 
130: ## Behaviour to expect
131: 
132: Verified against live 2.x servers; re-check on a newer tag before relying on a
133: gap.
134: 
135: - **A cold location's catalog is not authoritative.** The first provider/model
136:   read for a directory not started yet answers an empty list, then a partial
137:   one without plugin providers, and the full list about two seconds later,
138:   announced by `provider.updated` / `model.updated` with that
139:   `location.directory`. Recovery rides on those events (`markConfigCatalogStale`).
140:   `model.list`, `model.default` and, since 2.2.0, `provider.list` wait up to
141:   5 seconds for the location's plugins. `agent.list` waited in 2.2.0 to 2.2.6
142:   and answers early again since 2.2.7: the first read of a cold location is an
143:   empty list, then `agent.updated` follows within a second. The recovery stays.
144: - **Plugin providers exist only in the running OpenCode.** Nothing about them
145:   reaches `opencode.json` or `auth.json`; `/api/provider` is the only view, and
146:   it strips `options.fetch`, so nothing tells a directly callable provider from
147:   one that only works through OpenCode. Without a zen login OpenCode sets
148:   `options.apiKey = "public"` on zen and trims it to free models: those run on
149:   OpenCode's infrastructure and are called only through OpenCode.
150: - **A session whose directory was deleted** still reads, but location-scoped
151:   requests answer 404 `LocationNotFoundError`. `STATUS_BY_TAG` does not map it
152:   to 404 on purpose: `fetchPermission` reads 404 as "settled", which would let
153:   auto-accept fail open. `POST /api/session/:id/move` works on such a session.
154: - **A background shell or a subagent has no clean cancel.** `shell.remove`
155:   kills the process but hands the agent a `Shell.NotFoundError`; interrupting a
156:   subagent's child session (no job-cancel route) reports "Subagent cancelled".
157:   Agents relaunch either, so `stopBackgroundShell` and `stopSubagent` post a
158:   cancellation note to the agent first.
159: - **Subagents always run in the background since 2.3.0.** The `subagent`
160:   call settles at once with `metadata.status: "running"`, and the parent gets
161:   a `<subagent>` report every time the child goes idle. Foreground calls exist
162:   only in older history; `readBackgroundSubagentChildID` tells the two apart.
163: - **Any session created with `parentID` reports to its parent** (2.3.0):
164:   every busy period that ends with an assistant message sends a `<subagent>`
165:   report into the parent's inbox and wakes it for a model turn, whoever
166:   prompted the child. There is no opt-out (`subagent.notify` was removed in
167:   #63413). A session OpenChamber runs and collects itself, such as a workflow
168:   agent, is created without `parentID` and linked by metadata
169:   (`workflows/DOCUMENTATION.md`).
170: - **A plugin tool that reads `context.signal` opts into a cooperative stop**
171:   (2.3.0): on the user's Stop the signal aborts and whatever the tool returns
172:   is stored as the call's result. The `agent-tool` plugin reads it, so its
173:   generated `execute` rethrows once the signal aborted
174:   (`agent-tool/DOCUMENTATION.md`).
175: - **A shell call the user stops fails with the output so far** (2.3.0):
176:   `metadata.interrupted: true` and `metadata.notice` (the model's note at the
177:   end of the message). The row shows it as stopped (`toInterruptedShellPart`).
178: - **Tool results carry no structured output on the wire.** The UI reads
179:   `content` text and `metadata`; a tool's `output` schema change (2.3.0 made
180:   edit/write strings and patch `{}`) does not reach it.
181: - **`time.firstToken`** on assistant messages (2.3.0, event
182:   `session.step.first-token`) marks the first output of any kind, a tool call
183:   included, so it is not a text TTFT.
184: - **`settings.tls` on a provider** (2.3.0) presents a client certificate on
185:   model requests only: web fetch, remote MCP servers and OpenChamber's own
186:   requests do not get it, which is why model discovery presents it itself.
187: - **`opencode run --agent X` uses the default model**, not the agent's: pass
188:   `-m provider/model#variant` in batch runs.
189: - **A shell allowlist is code execution** for an agent that reads untrusted
190:   text. The shell permission check skips declarations (`shell/parse.ts`), so
191:   `export X=...` or `declare -x` runs unchecked, and an allowed binary then
192:   runs a program the environment names (`gh`: `GH_PAGER` with
193:   `GH_FORCE_TTY=1`, `BROWSER`, `EDITOR`; `git`: `GIT_CONFIG_*` such as
194:   `gpg.program`). CI bot agents (`.opencode/agent/issue-intake.md` and the
195:   other bots) get `permissions` deny `*` with only read/grep/glob allowed and
196:   no token; the workflow prefetches into `.oc-context/` and posts the answer.
197:   Re-check `shell/parse.ts` on the new tag before giving any CI agent a shell.
198: - **Measuring session loads on real data:**
199:   [references/session-load-sweep.md](references/session-load-sweep.md).
200: - **A scratch `opencode serve` started from the app's shell answers 401**:
201:   the shell inherits the desktop's `OPENCODE_PASSWORD`, which wins over
202:   `OPENCODE_SERVER_PASSWORD`. Start it with `env -u OPENCODE_PASSWORD` (Basic
203:   auth user `opencode`).
204: 
205: ## Sources of truth
206: 
207: - Reference checkout `~/projects/opencode`, branch `origin/dev` and its
208:   `v2.x.y` tags (`origin/v2` is abandoned; upstream PRs target `dev`). Maintainer
209:   machine only: where the path is absent, report it as unavailable and answer
210:   from the pins below. Server
211:   behaviour: `packages/core/src`, HTTP surface: `packages/server/src/handlers/*`,
212:   wire types: `packages/schema/src`, `packages/protocol/src/groups`.
213: - Minimum supported version: `MINIMUM_OPENCODE_VERSION` in
214:   `packages/web/server/lib/opencode/compatibility.js`; raise it when OpenChamber
215:   starts depending on a route a newer tag added.
216: - Pinned version: `opencodeCli.version` in `packages/electron/package.json`
217:   (the bundled binary) and `@opencode/client` / `@opencode/schema` in the
218:   root, ui, web and vscode manifests, plus `@opencode/cli@` in the
219:   Dockerfile. They move together, including `opencode.url` in `flake.nix`
220:   (see the bump steps).
221: 
222: ## "What's new in OpenCode 2.x?"
223: 
224: Answer from the diff. Done when every API-facing change between the pinned
225: tag and the newest tag is classified.
226: 
227: 1. In the reference checkout: `git fetch origin --tags`, pinned = `opencodeCli.version`,
228:    newest = `git tag -l 'v2.*' | sort -V | tail -1`, then
229:    `git diff --stat vPINNED..vNEWEST -- packages/schema/src packages/protocol/src packages/server/src packages/client packages/plugin/src`. Ignore `packages/tui`, `packages/app`, `packages/web`.
230: 2. Classify each change to a route, event, schema or plugin hook:
231:    **breaks us** (name the consuming OpenChamber file), **fixes a workaround**
232:    (name the one above that can go and what the user gains), **closes an open
233:    ask**, or **neutral**.
234: 3. Check every watched upstream issue above against the new tag.
235: 4. Report in that order with the maintainer's decisions explicit: remove,
236:    adopt, still ask, and which watched issue the tag closes.
237: 
238: ## Bumping the pinned OpenCode
239: 
240: Move every pin to the same tag and check out that tag in the reference
241: checkout (`git checkout vX.Y.Z` in `~/projects/opencode`), `bun install`, then `bun run type-check`
242: (it covers `packages/ui`, `packages/web` and `packages/vscode`); the isolated ui suites; web vitest; vscode
243: tests. A new message `type` or event needs a case in `model.ts` and
244: `events.ts` before it renders. Verify `@opencode/cli@<tag>` exists on npm:
245: the desktop packaging and the Docker image install it.
246: 
247: Set `opencode.url` in `flake.nix` to the same `vX.Y.Z` tag and run
248: `nix flake update opencode` from the OpenChamber root. Include `flake.nix` and
249: `flake.lock` in the bump. OpenChamber's Bun cache derives from `bun.lock` through
250: bun2nix; OpenCode's dependency hashes come from the pinned upstream source.
251: There is no hash-baking workflow to repair a mismatched pin after merge.
252: Run `nix build --no-link .#openchamber .#openchamber-desktop`; `nix-eval` CI
253: also evaluates and builds both on x86_64-linux, aarch64-linux and aarch64-darwin.
254: If Nix is unavailable locally, report that and require those CI jobs to pass.
255: 
256: The OpenCode `node_modules` hash comes from the tag's `nix/hashes.json` unless
257: the per-tag table in `flake.nix` (`hash = { "vX.Y.Z" = { <system> = ...; }; }`)
258: overrides it. OpenCode's bot refreshes `hashes.json` on `dev` after a release,
259: so a tag whose release changed dependencies ships stale hashes. On a hash
260: mismatch, add an entry for the new tag with all three systems and drop the old
261: tag's entry:
262: 
263: - **aarch64-darwin**: the `got:` of a local `nix build --no-link .#openchamber`.
264: - **x86_64-linux and aarch64-linux**: push the bump, then
265:   `gh workflow run nix-eval.yml --ref <branch>`; each failing job's log shows
266:   `got:`. Add both, push, and run it again until all three jobs pass. Building
267:   OpenCode's own flake in Docker (`node_modules_updater`) gives a different
268:   hash, because it uses OpenCode's nixpkgs and Bun, not ours. An Apple Silicon
269:   Mac cannot compute x86_64-linux at all: `nixos/nix` under Rosetta or qemu
270:   fails on the pty, and Bun crashes under qemu (no AVX).
```
