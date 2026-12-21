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
guides/
  react-best-practices/
    rules/
      _sections.md
      _template.md
      advanced-event-handler-refs.md
      advanced-use-latest.md
      async-api-routes.md
      async-defer-await.md
      async-dependencies.md
      async-parallel.md
      async-suspense-boundaries.md
      bundle-barrel-imports.md
      bundle-conditional.md
      bundle-defer-third-party.md
      bundle-dynamic-imports.md
      bundle-preload.md
      client-event-listeners.md
      client-swr-dedup.md
      js-batch-dom-css.md
      js-cache-function-results.md
      js-cache-property-access.md
      js-cache-storage.md
      js-combine-iterations.md
      js-early-exit.md
      js-hoist-regexp.md
      js-index-maps.md
      js-length-check-first.md
      js-min-max-loop.md
      js-set-map-lookups.md
      js-tosorted-immutable.md
      rendering-activity.md
      rendering-animate-svg-wrapper.md
      rendering-conditional-render.md
      rendering-content-visibility.md
      rendering-hoist-jsx.md
      rendering-hydration-no-flicker.md
      rendering-svg-precision.md
      rerender-defer-reads.md
      rerender-dependencies.md
      rerender-derived-state.md
      rerender-functional-setstate.md
      rerender-lazy-state-init.md
      rerender-memo.md
      rerender-transitions.md
      server-after-nonblocking.md
      server-cache-lru.md
      server-cache-react.md
      server-parallel-fetching.md
      server-serialization.md
    AGENTS.md
    GUIDE.md
    metadata.json
    README.md
  react-component-performance/
    agents/
      openai.yaml
    references/
      examples.md
    GUIDE.md
  react-flow-architect/
    GUIDE.md
  react-flow-node-ts/
    assets/
      template.tsx
      types.template.ts
    GUIDE.md
  react-modernization/
    resources/
      implementation-playbook.md
    GUIDE.md
  react-native-architecture/
    resources/
      implementation-playbook.md
    GUIDE.md
  react-native-skills/
    rules/
      _sections.md
      _template.md
      animation-derived-value.md
      animation-gesture-detector-press.md
      animation-gpu-properties.md
      design-system-compound-components.md
      fonts-config-plugin.md
      imports-design-system-folder.md
      js-hoist-intl.md
      list-performance-callbacks.md
      list-performance-function-references.md
      list-performance-images.md
      list-performance-inline-objects.md
      list-performance-item-expensive.md
      list-performance-item-memo.md
      list-performance-item-types.md
      list-performance-virtualize.md
      monorepo-native-deps-in-app.md
      monorepo-single-dependency-versions.md
      navigation-native-navigators.md
      react-compiler-destructure-functions.md
      react-compiler-reanimated-shared-values.md
      react-state-dispatcher.md
      react-state-fallback.md
      react-state-minimize.md
      rendering-no-falsy-and.md
      rendering-text-in-text-component.md
      scroll-position-no-state.md
      state-ground-truth.md
      ui-expo-image.md
      ui-image-gallery.md
      ui-measure-views.md
      ui-menus.md
      ui-native-modals.md
      ui-pressable.md
      ui-safe-area-scroll.md
      ui-scrollview-content-inset.md
      ui-styling.md
    AGENTS.md
    GUIDE.md
  react-nextjs-development/
    GUIDE.md
  react-patterns/
    GUIDE.md
  react-state-management/
    GUIDE.md
  react-ui-patterns/
    GUIDE.md
references/
  components-and-hooks.md
  modernization.md
  nextjs-and-server-rendering.md
  performance.md
  react-flow.md
  state-and-async-ui.md
  vite.md
README.md
SKILL.md
````

# Files

## File: guides/react-best-practices/rules/_sections.md
````markdown
 1: # Sections
 2: 
 3: This file defines all sections, their ordering, impact levels, and descriptions.
 4: The section ID (in parentheses) is the filename prefix used to group rules.
 5: 
 6: ---
 7: 
 8: ## 1. Eliminating Waterfalls (async)
 9: 
10: **Impact:** CRITICAL  
11: **Description:** Waterfalls are the #1 performance killer. Each sequential await adds full network latency. Eliminating them yields the largest gains.
12: 
13: ## 2. Bundle Size Optimization (bundle)
14: 
15: **Impact:** CRITICAL  
16: **Description:** Reducing initial bundle size improves Time to Interactive and Largest Contentful Paint.
17: 
18: ## 3. Server-Side Performance (server)
19: 
20: **Impact:** HIGH  
21: **Description:** Optimizing server-side rendering and data fetching eliminates server-side waterfalls and reduces response times.
22: 
23: ## 4. Client-Side Data Fetching (client)
24: 
25: **Impact:** MEDIUM-HIGH  
26: **Description:** Automatic deduplication and efficient data fetching patterns reduce redundant network requests.
27: 
28: ## 5. Re-render Optimization (rerender)
29: 
30: **Impact:** MEDIUM  
31: **Description:** Reducing unnecessary re-renders minimizes wasted computation and improves UI responsiveness.
32: 
33: ## 6. Rendering Performance (rendering)
34: 
35: **Impact:** MEDIUM  
36: **Description:** Optimizing the rendering process reduces the work the browser needs to do.
37: 
38: ## 7. JavaScript Performance (js)
39: 
40: **Impact:** LOW-MEDIUM  
41: **Description:** Micro-optimizations for hot paths can add up to meaningful improvements.
42: 
43: ## 8. Advanced Patterns (advanced)
44: 
45: **Impact:** LOW  
46: **Description:** Advanced patterns for specific cases that require careful implementation.
````

## File: guides/react-best-practices/rules/_template.md
````markdown
 1: ---
 2: title: Rule Title Here
 3: impact: MEDIUM
 4: impactDescription: Optional description of impact (e.g., "20-50% improvement")
 5: tags: tag1, tag2
 6: ---
 7: 
 8: ## Rule Title Here
 9: 
10: **Impact: MEDIUM (optional impact description)**
11: 
12: Brief explanation of the rule and why it matters. This should be clear and concise, explaining the performance implications.
13: 
14: **Incorrect (description of what's wrong):**
15: 
16: ```typescript
17: // Bad code example here
18: const bad = example()
19: ```
20: 
21: **Correct (description of what's right):**
22: 
23: ```typescript
24: // Good code example here
25: const good = example()
26: ```
27: 
28: Reference: [Link to documentation or resource](https://example.com)
````

## File: guides/react-best-practices/rules/advanced-event-handler-refs.md
````markdown
 1: ---
 2: title: Store Event Handlers in Refs
 3: impact: LOW
 4: impactDescription: stable subscriptions
 5: tags: advanced, hooks, refs, event-handlers, optimization
 6: ---
 7: 
 8: ## Store Event Handlers in Refs
 9: 
10: Store callbacks in refs when used in effects that shouldn't re-subscribe on callback changes.
11: 
12: **Incorrect (re-subscribes on every render):**
13: 
14: ```tsx
15: function useWindowEvent(event: string, handler: () => void) {
16:   useEffect(() => {
17:     window.addEventListener(event, handler)
18:     return () => window.removeEventListener(event, handler)
19:   }, [event, handler])
20: }
21: ```
22: 
23: **Correct (stable subscription):**
24: 
25: ```tsx
26: function useWindowEvent(event: string, handler: () => void) {
27:   const handlerRef = useRef(handler)
28:   useEffect(() => {
29:     handlerRef.current = handler
30:   }, [handler])
31: 
32:   useEffect(() => {
33:     const listener = () => handlerRef.current()
34:     window.addEventListener(event, listener)
35:     return () => window.removeEventListener(event, listener)
36:   }, [event])
37: }
38: ```
39: 
40: **Alternative: use `useEffectEvent` if you're on latest React:**
41: 
42: ```tsx
43: import { useEffectEvent } from 'react'
44: 
45: function useWindowEvent(event: string, handler: () => void) {
46:   const onEvent = useEffectEvent(handler)
47: 
48:   useEffect(() => {
49:     window.addEventListener(event, onEvent)
50:     return () => window.removeEventListener(event, onEvent)
51:   }, [event])
52: }
53: ```
54: 
55: `useEffectEvent` provides a cleaner API for the same pattern: it creates a stable function reference that always calls the latest version of the handler.
````

## File: guides/react-best-practices/rules/advanced-use-latest.md
````markdown
 1: ---
 2: title: useLatest for Stable Callback Refs
 3: impact: LOW
 4: impactDescription: prevents effect re-runs
 5: tags: advanced, hooks, useLatest, refs, optimization
 6: ---
 7: 
 8: ## useLatest for Stable Callback Refs
 9: 
10: Access latest values in callbacks without adding them to dependency arrays. Prevents effect re-runs while avoiding stale closures.
11: 
12: **Implementation:**
13: 
14: ```typescript
15: function useLatest<T>(value: T) {
16:   const ref = useRef(value)
17:   useEffect(() => {
18:     ref.current = value
19:   }, [value])
20:   return ref
21: }
22: ```
23: 
24: **Incorrect (effect re-runs on every callback change):**
25: 
26: ```tsx
27: function SearchInput({ onSearch }: { onSearch: (q: string) => void }) {
28:   const [query, setQuery] = useState('')
29: 
30:   useEffect(() => {
31:     const timeout = setTimeout(() => onSearch(query), 300)
32:     return () => clearTimeout(timeout)
33:   }, [query, onSearch])
34: }
35: ```
36: 
37: **Correct (stable effect, fresh callback):**
38: 
39: ```tsx
40: function SearchInput({ onSearch }: { onSearch: (q: string) => void }) {
41:   const [query, setQuery] = useState('')
42:   const onSearchRef = useLatest(onSearch)
43: 
44:   useEffect(() => {
45:     const timeout = setTimeout(() => onSearchRef.current(query), 300)
46:     return () => clearTimeout(timeout)
47:   }, [query])
48: }
49: ```
````

## File: guides/react-best-practices/rules/async-api-routes.md
````markdown
 1: ---
 2: title: Prevent Waterfall Chains in API Routes
 3: impact: CRITICAL
 4: impactDescription: 2-10× improvement
 5: tags: api-routes, server-actions, waterfalls, parallelization
 6: ---
 7: 
 8: ## Prevent Waterfall Chains in API Routes
 9: 
10: In API routes and Server Actions, start independent operations immediately, even if you don't await them yet.
11: 
12: **Incorrect (config waits for auth, data waits for both):**
13: 
14: ```typescript
15: export async function GET(request: Request) {
16:   const session = await auth()
17:   const config = await fetchConfig()
18:   const data = await fetchData(session.user.id)
19:   return Response.json({ data, config })
20: }
21: ```
22: 
23: **Correct (auth and config start immediately):**
24: 
25: ```typescript
26: export async function GET(request: Request) {
27:   const sessionPromise = auth()
28:   const configPromise = fetchConfig()
29:   const session = await sessionPromise
30:   const [config, data] = await Promise.all([
31:     configPromise,
32:     fetchData(session.user.id)
33:   ])
34:   return Response.json({ data, config })
35: }
36: ```
37: 
38: For operations with more complex dependency chains, use `better-all` to automatically maximize parallelism (see Dependency-Based Parallelization).
````

## File: guides/react-best-practices/rules/async-defer-await.md
````markdown
 1: ---
 2: title: Defer Await Until Needed
 3: impact: HIGH
 4: impactDescription: avoids blocking unused code paths
 5: tags: async, await, conditional, optimization
 6: ---
 7: 
 8: ## Defer Await Until Needed
 9: 
10: Move `await` operations into the branches where they're actually used to avoid blocking code paths that don't need them.
11: 
12: **Incorrect (blocks both branches):**
13: 
14: ```typescript
15: async function handleRequest(userId: string, skipProcessing: boolean) {
16:   const userData = await fetchUserData(userId)
17:   
18:   if (skipProcessing) {
19:     // Returns immediately but still waited for userData
20:     return { skipped: true }
21:   }
22:   
23:   // Only this branch uses userData
24:   return processUserData(userData)
25: }
26: ```
27: 
28: **Correct (only blocks when needed):**
29: 
30: ```typescript
31: async function handleRequest(userId: string, skipProcessing: boolean) {
32:   if (skipProcessing) {
33:     // Returns immediately without waiting
34:     return { skipped: true }
35:   }
36:   
37:   // Fetch only when needed
38:   const userData = await fetchUserData(userId)
39:   return processUserData(userData)
40: }
41: ```
42: 
43: **Another example (early return optimization):**
44: 
45: ```typescript
46: // Incorrect: always fetches permissions
47: async function updateResource(resourceId: string, userId: string) {
48:   const permissions = await fetchPermissions(userId)
49:   const resource = await getResource(resourceId)
50:   
51:   if (!resource) {
52:     return { error: 'Not found' }
53:   }
54:   
55:   if (!permissions.canEdit) {
56:     return { error: 'Forbidden' }
57:   }
58:   
59:   return await updateResourceData(resource, permissions)
60: }
61: 
62: // Correct: fetches only when needed
63: async function updateResource(resourceId: string, userId: string) {
64:   const resource = await getResource(resourceId)
65:   
66:   if (!resource) {
67:     return { error: 'Not found' }
68:   }
69:   
70:   const permissions = await fetchPermissions(userId)
71:   
72:   if (!permissions.canEdit) {
73:     return { error: 'Forbidden' }
74:   }
75:   
76:   return await updateResourceData(resource, permissions)
77: }
78: ```
79: 
80: This optimization is especially valuable when the skipped branch is frequently taken, or when the deferred operation is expensive.
````

## File: guides/react-best-practices/rules/async-dependencies.md
````markdown
 1: ---
 2: title: Dependency-Based Parallelization
 3: impact: CRITICAL
 4: impactDescription: 2-10× improvement
 5: tags: async, parallelization, dependencies, better-all
 6: ---
 7: 
 8: ## Dependency-Based Parallelization
 9: 
10: For operations with partial dependencies, use `better-all` to maximize parallelism. It automatically starts each task at the earliest possible moment.
11: 
12: **Incorrect (profile waits for config unnecessarily):**
13: 
14: ```typescript
15: const [user, config] = await Promise.all([
16:   fetchUser(),
17:   fetchConfig()
18: ])
19: const profile = await fetchProfile(user.id)
20: ```
21: 
22: **Correct (config and profile run in parallel):**
23: 
24: ```typescript
25: import { all } from 'better-all'
26: 
27: const { user, config, profile } = await all({
28:   async user() { return fetchUser() },
29:   async config() { return fetchConfig() },
30:   async profile() {
31:     return fetchProfile((await this.$.user).id)
32:   }
33: })
34: ```
35: 
36: Reference: [https://github.com/shuding/better-all](https://github.com/shuding/better-all)
````

## File: guides/react-best-practices/rules/async-parallel.md
````markdown
 1: ---
 2: title: Promise.all() for Independent Operations
 3: impact: CRITICAL
 4: impactDescription: 2-10× improvement
 5: tags: async, parallelization, promises, waterfalls
 6: ---
 7: 
 8: ## Promise.all() for Independent Operations
 9: 
10: When async operations have no interdependencies, execute them concurrently using `Promise.all()`.
11: 
12: **Incorrect (sequential execution, 3 round trips):**
13: 
14: ```typescript
15: const user = await fetchUser()
16: const posts = await fetchPosts()
17: const comments = await fetchComments()
18: ```
19: 
20: **Correct (parallel execution, 1 round trip):**
21: 
22: ```typescript
23: const [user, posts, comments] = await Promise.all([
24:   fetchUser(),
25:   fetchPosts(),
26:   fetchComments()
27: ])
28: ```
````

## File: guides/react-best-practices/rules/async-suspense-boundaries.md
````markdown
 1: ---
 2: title: Strategic Suspense Boundaries
 3: impact: HIGH
 4: impactDescription: faster initial paint
 5: tags: async, suspense, streaming, layout-shift
 6: ---
 7: 
 8: ## Strategic Suspense Boundaries
 9: 
10: Instead of awaiting data in async components before returning JSX, use Suspense boundaries to show the wrapper UI faster while data loads.
11: 
12: **Incorrect (wrapper blocked by data fetching):**
13: 
14: ```tsx
15: async function Page() {
16:   const data = await fetchData() // Blocks entire page
17:   
18:   return (
19:     <div>
20:       <div>Sidebar</div>
21:       <div>Header</div>
22:       <div>
23:         <DataDisplay data={data} />
24:       </div>
25:       <div>Footer</div>
26:     </div>
27:   )
28: }
29: ```
30: 
31: The entire layout waits for data even though only the middle section needs it.
32: 
33: **Correct (wrapper shows immediately, data streams in):**
34: 
35: ```tsx
36: function Page() {
37:   return (
38:     <div>
39:       <div>Sidebar</div>
40:       <div>Header</div>
41:       <div>
42:         <Suspense fallback={<Skeleton />}>
43:           <DataDisplay />
44:         </Suspense>
45:       </div>
46:       <div>Footer</div>
47:     </div>
48:   )
49: }
50: 
51: async function DataDisplay() {
52:   const data = await fetchData() // Only blocks this component
53:   return <div>{data.content}</div>
54: }
55: ```
56: 
57: Sidebar, Header, and Footer render immediately. Only DataDisplay waits for data.
58: 
59: **Alternative (share promise across components):**
60: 
61: ```tsx
62: function Page() {
63:   // Start fetch immediately, but don't await
64:   const dataPromise = fetchData()
65:   
66:   return (
67:     <div>
68:       <div>Sidebar</div>
69:       <div>Header</div>
70:       <Suspense fallback={<Skeleton />}>
71:         <DataDisplay dataPromise={dataPromise} />
72:         <DataSummary dataPromise={dataPromise} />
73:       </Suspense>
74:       <div>Footer</div>
75:     </div>
76:   )
77: }
78: 
79: function DataDisplay({ dataPromise }: { dataPromise: Promise<Data> }) {
80:   const data = use(dataPromise) // Unwraps the promise
81:   return <div>{data.content}</div>
82: }
83: 
84: function DataSummary({ dataPromise }: { dataPromise: Promise<Data> }) {
85:   const data = use(dataPromise) // Reuses the same promise
86:   return <div>{data.summary}</div>
87: }
88: ```
89: 
90: Both components share the same promise, so only one fetch occurs. Layout renders immediately while both components wait together.
91: 
92: **When NOT to use this pattern:**
93: 
94: - Critical data needed for layout decisions (affects positioning)
95: - SEO-critical content above the fold
96: - Small, fast queries where suspense overhead isn't worth it
97: - When you want to avoid layout shift (loading → content jump)
98: 
99: **Trade-off:** Faster initial paint vs potential layout shift. Choose based on your UX priorities.
````

## File: guides/react-best-practices/rules/bundle-barrel-imports.md
````markdown
 1: ---
 2: title: Avoid Barrel File Imports
 3: impact: CRITICAL
 4: impactDescription: 200-800ms import cost, slow builds
 5: tags: bundle, imports, tree-shaking, barrel-files, performance
 6: ---
 7: 
 8: ## Avoid Barrel File Imports
 9: 
10: Import directly from source files instead of barrel files to avoid loading thousands of unused modules. **Barrel files** are entry points that re-export multiple modules (e.g., `index.js` that does `export * from './module'`).
11: 
12: Popular icon and component libraries can have **up to 10,000 re-exports** in their entry file. For many React packages, **it takes 200-800ms just to import them**, affecting both development speed and production cold starts.
13: 
14: **Why tree-shaking doesn't help:** When a library is marked as external (not bundled), the bundler can't optimize it. If you bundle it to enable tree-shaking, builds become substantially slower analyzing the entire module graph.
15: 
16: **Incorrect (imports entire library):**
17: 
18: ```tsx
19: import { Check, X, Menu } from 'lucide-react'
20: // Loads 1,583 modules, takes ~2.8s extra in dev
21: // Runtime cost: 200-800ms on every cold start
22: 
23: import { Button, TextField } from '@mui/material'
24: // Loads 2,225 modules, takes ~4.2s extra in dev
25: ```
26: 
27: **Correct (imports only what you need):**
28: 
29: ```tsx
30: import Check from 'lucide-react/dist/esm/icons/check'
31: import X from 'lucide-react/dist/esm/icons/x'
32: import Menu from 'lucide-react/dist/esm/icons/menu'
33: // Loads only 3 modules (~2KB vs ~1MB)
34: 
35: import Button from '@mui/material/Button'
36: import TextField from '@mui/material/TextField'
37: // Loads only what you use
38: ```
39: 
40: **Alternative (Next.js 13.5+):**
41: 
42: ```js
43: // next.config.js - use optimizePackageImports
44: module.exports = {
45:   experimental: {
46:     optimizePackageImports: ['lucide-react', '@mui/material']
47:   }
48: }
49: 
50: // Then you can keep the ergonomic barrel imports:
51: import { Check, X, Menu } from 'lucide-react'
52: // Automatically transformed to direct imports at build time
53: ```
54: 
55: Direct imports provide 15-70% faster dev boot, 28% faster builds, 40% faster cold starts, and significantly faster HMR.
56: 
57: Libraries commonly affected: `lucide-react`, `@mui/material`, `@mui/icons-material`, `@tabler/icons-react`, `react-icons`, `@headlessui/react`, `@radix-ui/react-*`, `lodash`, `ramda`, `date-fns`, `rxjs`, `react-use`.
58: 
59: Reference: [How we optimized package imports in Next.js](https://vercel.com/blog/how-we-optimized-package-imports-in-next-js)
````

## File: guides/react-best-practices/rules/bundle-conditional.md
````markdown
 1: ---
 2: title: Conditional Module Loading
 3: impact: HIGH
 4: impactDescription: loads large data only when needed
 5: tags: bundle, conditional-loading, lazy-loading
 6: ---
 7: 
 8: ## Conditional Module Loading
 9: 
10: Load large data or modules only when a feature is activated.
11: 
12: **Example (lazy-load animation frames):**
13: 
14: ```tsx
15: function AnimationPlayer({ enabled }: { enabled: boolean }) {
16:   const [frames, setFrames] = useState<Frame[] | null>(null)
17: 
18:   useEffect(() => {
19:     if (enabled && !frames && typeof window !== 'undefined') {
20:       import('./animation-frames.js')
21:         .then(mod => setFrames(mod.frames))
22:         .catch(() => setEnabled(false))
23:     }
24:   }, [enabled, frames])
25: 
26:   if (!frames) return <Skeleton />
27:   return <Canvas frames={frames} />
28: }
29: ```
30: 
31: The `typeof window !== 'undefined'` check prevents bundling this module for SSR, optimizing server bundle size and build speed.
````

## File: guides/react-best-practices/rules/bundle-defer-third-party.md
````markdown
 1: ---
 2: title: Defer Non-Critical Third-Party Libraries
 3: impact: MEDIUM
 4: impactDescription: loads after hydration
 5: tags: bundle, third-party, analytics, defer
 6: ---
 7: 
 8: ## Defer Non-Critical Third-Party Libraries
 9: 
10: Analytics, logging, and error tracking don't block user interaction. Load them after hydration.
11: 
12: **Incorrect (blocks initial bundle):**
13: 
14: ```tsx
15: import { Analytics } from '@vercel/analytics/react'
16: 
17: export default function RootLayout({ children }) {
18:   return (
19:     <html>
20:       <body>
21:         {children}
22:         <Analytics />
23:       </body>
24:     </html>
25:   )
26: }
27: ```
28: 
29: **Correct (loads after hydration):**
30: 
31: ```tsx
32: import dynamic from 'next/dynamic'
33: 
34: const Analytics = dynamic(
35:   () => import('@vercel/analytics/react').then(m => m.Analytics),
36:   { ssr: false }
37: )
38: 
39: export default function RootLayout({ children }) {
40:   return (
41:     <html>
42:       <body>
43:         {children}
44:         <Analytics />
45:       </body>
46:     </html>
47:   )
48: }
49: ```
````

## File: guides/react-best-practices/rules/bundle-dynamic-imports.md
````markdown
 1: ---
 2: title: Dynamic Imports for Heavy Components
 3: impact: CRITICAL
 4: impactDescription: directly affects TTI and LCP
 5: tags: bundle, dynamic-import, code-splitting, next-dynamic
 6: ---
 7: 
 8: ## Dynamic Imports for Heavy Components
 9: 
10: Use `next/dynamic` to lazy-load large components not needed on initial render.
11: 
12: **Incorrect (Monaco bundles with main chunk ~300KB):**
13: 
14: ```tsx
15: import { MonacoEditor } from './monaco-editor'
16: 
17: function CodePanel({ code }: { code: string }) {
18:   return <MonacoEditor value={code} />
19: }
20: ```
21: 
22: **Correct (Monaco loads on demand):**
23: 
24: ```tsx
25: import dynamic from 'next/dynamic'
26: 
27: const MonacoEditor = dynamic(
28:   () => import('./monaco-editor').then(m => m.MonacoEditor),
29:   { ssr: false }
30: )
31: 
32: function CodePanel({ code }: { code: string }) {
33:   return <MonacoEditor value={code} />
34: }
35: ```
````

## File: guides/react-best-practices/rules/bundle-preload.md
````markdown
 1: ---
 2: title: Preload Based on User Intent
 3: impact: MEDIUM
 4: impactDescription: reduces perceived latency
 5: tags: bundle, preload, user-intent, hover
 6: ---
 7: 
 8: ## Preload Based on User Intent
 9: 
10: Preload heavy bundles before they're needed to reduce perceived latency.
11: 
12: **Example (preload on hover/focus):**
13: 
14: ```tsx
15: function EditorButton({ onClick }: { onClick: () => void }) {
16:   const preload = () => {
17:     if (typeof window !== 'undefined') {
18:       void import('./monaco-editor')
19:     }
20:   }
21: 
22:   return (
23:     <button
24:       onMouseEnter={preload}
25:       onFocus={preload}
26:       onClick={onClick}
27:     >
28:       Open Editor
29:     </button>
30:   )
31: }
32: ```
33: 
34: **Example (preload when feature flag is enabled):**
35: 
36: ```tsx
37: function FlagsProvider({ children, flags }: Props) {
38:   useEffect(() => {
39:     if (flags.editorEnabled && typeof window !== 'undefined') {
40:       void import('./monaco-editor').then(mod => mod.init())
41:     }
42:   }, [flags.editorEnabled])
43: 
44:   return <FlagsContext.Provider value={flags}>
45:     {children}
46:   </FlagsContext.Provider>
47: }
48: ```
49: 
50: The `typeof window !== 'undefined'` check prevents bundling preloaded modules for SSR, optimizing server bundle size and build speed.
````

## File: guides/react-best-practices/rules/client-event-listeners.md
````markdown
 1: ---
 2: title: Deduplicate Global Event Listeners
 3: impact: LOW
 4: impactDescription: single listener for N components
 5: tags: client, swr, event-listeners, subscription
 6: ---
 7: 
 8: ## Deduplicate Global Event Listeners
 9: 
10: Use `useSWRSubscription()` to share global event listeners across component instances.
11: 
12: **Incorrect (N instances = N listeners):**
13: 
14: ```tsx
15: function useKeyboardShortcut(key: string, callback: () => void) {
16:   useEffect(() => {
17:     const handler = (e: KeyboardEvent) => {
18:       if (e.metaKey && e.key === key) {
19:         callback()
20:       }
21:     }
22:     window.addEventListener('keydown', handler)
23:     return () => window.removeEventListener('keydown', handler)
24:   }, [key, callback])
25: }
26: ```
27: 
28: When using the `useKeyboardShortcut` hook multiple times, each instance will register a new listener.
29: 
30: **Correct (N instances = 1 listener):**
31: 
32: ```tsx
33: import useSWRSubscription from 'swr/subscription'
34: 
35: // Module-level Map to track callbacks per key
36: const keyCallbacks = new Map<string, Set<() => void>>()
37: 
38: function useKeyboardShortcut(key: string, callback: () => void) {
39:   // Register this callback in the Map
40:   useEffect(() => {
41:     if (!keyCallbacks.has(key)) {
42:       keyCallbacks.set(key, new Set())
43:     }
44:     keyCallbacks.get(key)!.add(callback)
45: 
46:     return () => {
47:       const set = keyCallbacks.get(key)
48:       if (set) {
49:         set.delete(callback)
50:         if (set.size === 0) {
51:           keyCallbacks.delete(key)
52:         }
53:       }
54:     }
55:   }, [key, callback])
56: 
57:   useSWRSubscription('global-keydown', () => {
58:     const handler = (e: KeyboardEvent) => {
59:       if (e.metaKey && keyCallbacks.has(e.key)) {
60:         keyCallbacks.get(e.key)!.forEach(cb => cb())
61:       }
62:     }
63:     window.addEventListener('keydown', handler)
64:     return () => window.removeEventListener('keydown', handler)
65:   })
66: }
67: 
68: function Profile() {
69:   // Multiple shortcuts will share the same listener
70:   useKeyboardShortcut('p', () => { /* ... */ }) 
71:   useKeyboardShortcut('k', () => { /* ... */ })
72:   // ...
73: }
74: ```
````

## File: guides/react-best-practices/rules/client-swr-dedup.md
````markdown
 1: ---
 2: title: Use SWR for Automatic Deduplication
 3: impact: MEDIUM-HIGH
 4: impactDescription: automatic deduplication
 5: tags: client, swr, deduplication, data-fetching
 6: ---
 7: 
 8: ## Use SWR for Automatic Deduplication
 9: 
10: SWR enables request deduplication, caching, and revalidation across component instances.
11: 
12: **Incorrect (no deduplication, each instance fetches):**
13: 
14: ```tsx
15: function UserList() {
16:   const [users, setUsers] = useState([])
17:   useEffect(() => {
18:     fetch('/api/users')
19:       .then(r => r.json())
20:       .then(setUsers)
21:   }, [])
22: }
23: ```
24: 
25: **Correct (multiple instances share one request):**
26: 
27: ```tsx
28: import useSWR from 'swr'
29: 
30: function UserList() {
31:   const { data: users } = useSWR('/api/users', fetcher)
32: }
33: ```
34: 
35: **For immutable data:**
36: 
37: ```tsx
38: import { useImmutableSWR } from '@/lib/swr'
39: 
40: function StaticContent() {
41:   const { data } = useImmutableSWR('/api/config', fetcher)
42: }
43: ```
44: 
45: **For mutations:**
46: 
47: ```tsx
48: import { useSWRMutation } from 'swr/mutation'
49: 
50: function UpdateButton() {
51:   const { trigger } = useSWRMutation('/api/user', updateUser)
52:   return <button onClick={() => trigger()}>Update</button>
53: }
54: ```
55: 
56: Reference: [https://swr.vercel.app](https://swr.vercel.app)
````

## File: guides/react-best-practices/rules/js-batch-dom-css.md
````markdown
 1: ---
 2: title: Batch DOM CSS Changes
 3: impact: MEDIUM
 4: impactDescription: reduces reflows/repaints
 5: tags: javascript, dom, css, performance, reflow
 6: ---
 7: 
 8: ## Batch DOM CSS Changes
 9: 
10: Avoid changing styles one property at a time. Group multiple CSS changes together via classes or `cssText` to minimize browser reflows.
11: 
12: **Incorrect (multiple reflows):**
13: 
14: ```typescript
15: function updateElementStyles(element: HTMLElement) {
16:   // Each line triggers a reflow
17:   element.style.width = '100px'
18:   element.style.height = '200px'
19:   element.style.backgroundColor = 'blue'
20:   element.style.border = '1px solid black'
21: }
22: ```
23: 
24: **Correct (add class - single reflow):**
25: 
26: ```typescript
27: // CSS file
28: .highlighted-box {
29:   width: 100px;
30:   height: 200px;
31:   background-color: blue;
32:   border: 1px solid black;
33: }
34: 
35: // JavaScript
36: function updateElementStyles(element: HTMLElement) {
37:   element.classList.add('highlighted-box')
38: }
39: ```
40: 
41: **Correct (change cssText - single reflow):**
42: 
43: ```typescript
44: function updateElementStyles(element: HTMLElement) {
45:   element.style.cssText = `
46:     width: 100px;
47:     height: 200px;
48:     background-color: blue;
49:     border: 1px solid black;
50:   `
51: }
52: ```
53: 
54: **React example:**
55: 
56: ```tsx
57: // Incorrect: changing styles one by one
58: function Box({ isHighlighted }: { isHighlighted: boolean }) {
59:   const ref = useRef<HTMLDivElement>(null)
60:   
61:   useEffect(() => {
62:     if (ref.current && isHighlighted) {
63:       ref.current.style.width = '100px'
64:       ref.current.style.height = '200px'
65:       ref.current.style.backgroundColor = 'blue'
66:     }
67:   }, [isHighlighted])
68:   
69:   return <div ref={ref}>Content</div>
70: }
71: 
72: // Correct: toggle class
73: function Box({ isHighlighted }: { isHighlighted: boolean }) {
74:   return (
75:     <div className={isHighlighted ? 'highlighted-box' : ''}>
76:       Content
77:     </div>
78:   )
79: }
80: ```
81: 
82: Prefer CSS classes over inline styles when possible. Classes are cached by the browser and provide better separation of concerns.
````

## File: guides/react-best-practices/rules/js-cache-function-results.md
````markdown
 1: ---
 2: title: Cache Repeated Function Calls
 3: impact: MEDIUM
 4: impactDescription: avoid redundant computation
 5: tags: javascript, cache, memoization, performance
 6: ---
 7: 
 8: ## Cache Repeated Function Calls
 9: 
10: Use a module-level Map to cache function results when the same function is called repeatedly with the same inputs during render.
11: 
12: **Incorrect (redundant computation):**
13: 
14: ```typescript
15: function ProjectList({ projects }: { projects: Project[] }) {
16:   return (
17:     <div>
18:       {projects.map(project => {
19:         // slugify() called 100+ times for same project names
20:         const slug = slugify(project.name)
21:         
22:         return <ProjectCard key={project.id} slug={slug} />
23:       })}
24:     </div>
25:   )
26: }
27: ```
28: 
29: **Correct (cached results):**
30: 
31: ```typescript
32: // Module-level cache
33: const slugifyCache = new Map<string, string>()
34: 
35: function cachedSlugify(text: string): string {
36:   if (slugifyCache.has(text)) {
37:     return slugifyCache.get(text)!
38:   }
39:   const result = slugify(text)
40:   slugifyCache.set(text, result)
41:   return result
42: }
43: 
44: function ProjectList({ projects }: { projects: Project[] }) {
45:   return (
46:     <div>
47:       {projects.map(project => {
48:         // Computed only once per unique project name
49:         const slug = cachedSlugify(project.name)
50:         
51:         return <ProjectCard key={project.id} slug={slug} />
52:       })}
53:     </div>
54:   )
55: }
56: ```
57: 
58: **Simpler pattern for single-value functions:**
59: 
60: ```typescript
61: let isLoggedInCache: boolean | null = null
62: 
63: function isLoggedIn(): boolean {
64:   if (isLoggedInCache !== null) {
65:     return isLoggedInCache
66:   }
67:   
68:   isLoggedInCache = document.cookie.includes('auth=')
69:   return isLoggedInCache
70: }
71: 
72: // Clear cache when auth changes
73: function onAuthChange() {
74:   isLoggedInCache = null
75: }
76: ```
77: 
78: Use a Map (not a hook) so it works everywhere: utilities, event handlers, not just React components.
79: 
80: Reference: [How we made the Vercel Dashboard twice as fast](https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast)
````

## File: guides/react-best-practices/rules/js-cache-property-access.md
````markdown
 1: ---
 2: title: Cache Property Access in Loops
 3: impact: LOW-MEDIUM
 4: impactDescription: reduces lookups
 5: tags: javascript, loops, optimization, caching
 6: ---
 7: 
 8: ## Cache Property Access in Loops
 9: 
10: Cache object property lookups in hot paths.
11: 
12: **Incorrect (3 lookups × N iterations):**
13: 
14: ```typescript
15: for (let i = 0; i < arr.length; i++) {
16:   process(obj.config.settings.value)
17: }
18: ```
19: 
20: **Correct (1 lookup total):**
21: 
22: ```typescript
23: const value = obj.config.settings.value
24: const len = arr.length
25: for (let i = 0; i < len; i++) {
26:   process(value)
27: }
28: ```
````

## File: guides/react-best-practices/rules/js-cache-storage.md
````markdown
 1: ---
 2: title: Cache Storage API Calls
 3: impact: LOW-MEDIUM
 4: impactDescription: reduces expensive I/O
 5: tags: javascript, localStorage, storage, caching, performance
 6: ---
 7: 
 8: ## Cache Storage API Calls
 9: 
10: `localStorage`, `sessionStorage`, and `document.cookie` are synchronous and expensive. Cache reads in memory.
11: 
12: **Incorrect (reads storage on every call):**
13: 
14: ```typescript
15: function getTheme() {
16:   return localStorage.getItem('theme') ?? 'light'
17: }
18: // Called 10 times = 10 storage reads
19: ```
20: 
21: **Correct (Map cache):**
22: 
23: ```typescript
24: const storageCache = new Map<string, string | null>()
25: 
26: function getLocalStorage(key: string) {
27:   if (!storageCache.has(key)) {
28:     storageCache.set(key, localStorage.getItem(key))
29:   }
30:   return storageCache.get(key)
31: }
32: 
33: function setLocalStorage(key: string, value: string) {
34:   localStorage.setItem(key, value)
35:   storageCache.set(key, value)  // keep cache in sync
36: }
37: ```
38: 
39: Use a Map (not a hook) so it works everywhere: utilities, event handlers, not just React components.
40: 
41: **Cookie caching:**
42: 
43: ```typescript
44: let cookieCache: Record<string, string> | null = null
45: 
46: function getCookie(name: string) {
47:   if (!cookieCache) {
48:     cookieCache = Object.fromEntries(
49:       document.cookie.split('; ').map(c => c.split('='))
50:     )
51:   }
52:   return cookieCache[name]
53: }
54: ```
55: 
56: **Important (invalidate on external changes):**
57: 
58: If storage can change externally (another tab, server-set cookies), invalidate cache:
59: 
60: ```typescript
61: window.addEventListener('storage', (e) => {
62:   if (e.key) storageCache.delete(e.key)
63: })
64: 
65: document.addEventListener('visibilitychange', () => {
66:   if (document.visibilityState === 'visible') {
67:     storageCache.clear()
68:   }
69: })
70: ```
````

## File: guides/react-best-practices/rules/js-combine-iterations.md
````markdown
 1: ---
 2: title: Combine Multiple Array Iterations
 3: impact: LOW-MEDIUM
 4: impactDescription: reduces iterations
 5: tags: javascript, arrays, loops, performance
 6: ---
 7: 
 8: ## Combine Multiple Array Iterations
 9: 
10: Multiple `.filter()` or `.map()` calls iterate the array multiple times. Combine into one loop.
11: 
12: **Incorrect (3 iterations):**
13: 
14: ```typescript
15: const admins = users.filter(u => u.isAdmin)
16: const testers = users.filter(u => u.isTester)
17: const inactive = users.filter(u => !u.isActive)
18: ```
19: 
20: **Correct (1 iteration):**
21: 
22: ```typescript
23: const admins: User[] = []
24: const testers: User[] = []
25: const inactive: User[] = []
26: 
27: for (const user of users) {
28:   if (user.isAdmin) admins.push(user)
29:   if (user.isTester) testers.push(user)
30:   if (!user.isActive) inactive.push(user)
31: }
32: ```
````

## File: guides/react-best-practices/rules/js-early-exit.md
````markdown
 1: ---
 2: title: Early Return from Functions
 3: impact: LOW-MEDIUM
 4: impactDescription: avoids unnecessary computation
 5: tags: javascript, functions, optimization, early-return
 6: ---
 7: 
 8: ## Early Return from Functions
 9: 
10: Return early when result is determined to skip unnecessary processing.
11: 
12: **Incorrect (processes all items even after finding answer):**
13: 
14: ```typescript
15: function validateUsers(users: User[]) {
16:   let hasError = false
17:   let errorMessage = ''
18:   
19:   for (const user of users) {
20:     if (!user.email) {
21:       hasError = true
22:       errorMessage = 'Email required'
23:     }
24:     if (!user.name) {
25:       hasError = true
26:       errorMessage = 'Name required'
27:     }
28:     // Continues checking all users even after error found
29:   }
30:   
31:   return hasError ? { valid: false, error: errorMessage } : { valid: true }
32: }
33: ```
34: 
35: **Correct (returns immediately on first error):**
36: 
37: ```typescript
38: function validateUsers(users: User[]) {
39:   for (const user of users) {
40:     if (!user.email) {
41:       return { valid: false, error: 'Email required' }
42:     }
43:     if (!user.name) {
44:       return { valid: false, error: 'Name required' }
45:     }
46:   }
47: 
48:   return { valid: true }
49: }
50: ```
````

## File: guides/react-best-practices/rules/js-hoist-regexp.md
````markdown
 1: ---
 2: title: Hoist RegExp Creation
 3: impact: LOW-MEDIUM
 4: impactDescription: avoids recreation
 5: tags: javascript, regexp, optimization, memoization
 6: ---
 7: 
 8: ## Hoist RegExp Creation
 9: 
10: Don't create RegExp inside render. Hoist to module scope or memoize with `useMemo()`.
11: 
12: **Incorrect (new RegExp every render):**
13: 
14: ```tsx
15: function Highlighter({ text, query }: Props) {
16:   const regex = new RegExp(`(${query})`, 'gi')
17:   const parts = text.split(regex)
18:   return <>{parts.map((part, i) => ...)}</>
19: }
20: ```
21: 
22: **Correct (memoize or hoist):**
23: 
24: ```tsx
25: const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
26: 
27: function Highlighter({ text, query }: Props) {
28:   const regex = useMemo(
29:     () => new RegExp(`(${escapeRegex(query)})`, 'gi'),
30:     [query]
31:   )
32:   const parts = text.split(regex)
33:   return <>{parts.map((part, i) => ...)}</>
34: }
35: ```
36: 
37: **Warning (global regex has mutable state):**
38: 
39: Global regex (`/g`) has mutable `lastIndex` state:
40: 
41: ```typescript
42: const regex = /foo/g
43: regex.test('foo')  // true, lastIndex = 3
44: regex.test('foo')  // false, lastIndex = 0
45: ```
````

## File: guides/react-best-practices/rules/js-index-maps.md
````markdown
 1: ---
 2: title: Build Index Maps for Repeated Lookups
 3: impact: LOW-MEDIUM
 4: impactDescription: 1M ops to 2K ops
 5: tags: javascript, map, indexing, optimization, performance
 6: ---
 7: 
 8: ## Build Index Maps for Repeated Lookups
 9: 
10: Multiple `.find()` calls by the same key should use a Map.
11: 
12: **Incorrect (O(n) per lookup):**
13: 
14: ```typescript
15: function processOrders(orders: Order[], users: User[]) {
16:   return orders.map(order => ({
17:     ...order,
18:     user: users.find(u => u.id === order.userId)
19:   }))
20: }
21: ```
22: 
23: **Correct (O(1) per lookup):**
24: 
25: ```typescript
26: function processOrders(orders: Order[], users: User[]) {
27:   const userById = new Map(users.map(u => [u.id, u]))
28: 
29:   return orders.map(order => ({
30:     ...order,
31:     user: userById.get(order.userId)
32:   }))
33: }
34: ```
35: 
36: Build map once (O(n)), then all lookups are O(1).
37: For 1000 orders × 1000 users: 1M ops → 2K ops.
````

## File: guides/react-best-practices/rules/js-length-check-first.md
````markdown
 1: ---
 2: title: Early Length Check for Array Comparisons
 3: impact: MEDIUM-HIGH
 4: impactDescription: avoids expensive operations when lengths differ
 5: tags: javascript, arrays, performance, optimization, comparison
 6: ---
 7: 
 8: ## Early Length Check for Array Comparisons
 9: 
10: When comparing arrays with expensive operations (sorting, deep equality, serialization), check lengths first. If lengths differ, the arrays cannot be equal.
11: 
12: In real-world applications, this optimization is especially valuable when the comparison runs in hot paths (event handlers, render loops).
13: 
14: **Incorrect (always runs expensive comparison):**
15: 
16: ```typescript
17: function hasChanges(current: string[], original: string[]) {
18:   // Always sorts and joins, even when lengths differ
19:   return current.sort().join() !== original.sort().join()
20: }
21: ```
22: 
23: Two O(n log n) sorts run even when `current.length` is 5 and `original.length` is 100. There is also overhead of joining the arrays and comparing the strings.
24: 
25: **Correct (O(1) length check first):**
26: 
27: ```typescript
28: function hasChanges(current: string[], original: string[]) {
29:   // Early return if lengths differ
30:   if (current.length !== original.length) {
31:     return true
32:   }
33:   // Only sort/join when lengths match
34:   const currentSorted = current.toSorted()
35:   const originalSorted = original.toSorted()
36:   for (let i = 0; i < currentSorted.length; i++) {
37:     if (currentSorted[i] !== originalSorted[i]) {
38:       return true
39:     }
40:   }
41:   return false
42: }
43: ```
44: 
45: This new approach is more efficient because:
46: - It avoids the overhead of sorting and joining the arrays when lengths differ
47: - It avoids consuming memory for the joined strings (especially important for large arrays)
48: - It avoids mutating the original arrays
49: - It returns early when a difference is found
````

## File: guides/react-best-practices/rules/js-min-max-loop.md
````markdown
 1: ---
 2: title: Use Loop for Min/Max Instead of Sort
 3: impact: LOW
 4: impactDescription: O(n) instead of O(n log n)
 5: tags: javascript, arrays, performance, sorting, algorithms
 6: ---
 7: 
 8: ## Use Loop for Min/Max Instead of Sort
 9: 
10: Finding the smallest or largest element only requires a single pass through the array. Sorting is wasteful and slower.
11: 
12: **Incorrect (O(n log n) - sort to find latest):**
13: 
14: ```typescript
15: interface Project {
16:   id: string
17:   name: string
18:   updatedAt: number
19: }
20: 
21: function getLatestProject(projects: Project[]) {
22:   const sorted = [...projects].sort((a, b) => b.updatedAt - a.updatedAt)
23:   return sorted[0]
24: }
25: ```
26: 
27: Sorts the entire array just to find the maximum value.
28: 
29: **Incorrect (O(n log n) - sort for oldest and newest):**
30: 
31: ```typescript
32: function getOldestAndNewest(projects: Project[]) {
33:   const sorted = [...projects].sort((a, b) => a.updatedAt - b.updatedAt)
34:   return { oldest: sorted[0], newest: sorted[sorted.length - 1] }
35: }
36: ```
37: 
38: Still sorts unnecessarily when only min/max are needed.
39: 
40: **Correct (O(n) - single loop):**
41: 
42: ```typescript
43: function getLatestProject(projects: Project[]) {
44:   if (projects.length === 0) return null
45:   
46:   let latest = projects[0]
47:   
48:   for (let i = 1; i < projects.length; i++) {
49:     if (projects[i].updatedAt > latest.updatedAt) {
50:       latest = projects[i]
51:     }
52:   }
53:   
54:   return latest
55: }
56: 
57: function getOldestAndNewest(projects: Project[]) {
58:   if (projects.length === 0) return { oldest: null, newest: null }
59:   
60:   let oldest = projects[0]
61:   let newest = projects[0]
62:   
63:   for (let i = 1; i < projects.length; i++) {
64:     if (projects[i].updatedAt < oldest.updatedAt) oldest = projects[i]
65:     if (projects[i].updatedAt > newest.updatedAt) newest = projects[i]
66:   }
67:   
68:   return { oldest, newest }
69: }
70: ```
71: 
72: Single pass through the array, no copying, no sorting.
73: 
74: **Alternative (Math.min/Math.max for small arrays):**
75: 
76: ```typescript
77: const numbers = [5, 2, 8, 1, 9]
78: const min = Math.min(...numbers)
79: const max = Math.max(...numbers)
80: ```
81: 
82: This works for small arrays but can be slower for very large arrays due to spread operator limitations. Use the loop approach for reliability.
````

## File: guides/react-best-practices/rules/js-set-map-lookups.md
````markdown
 1: ---
 2: title: Use Set/Map for O(1) Lookups
 3: impact: LOW-MEDIUM
 4: impactDescription: O(n) to O(1)
 5: tags: javascript, set, map, data-structures, performance
 6: ---
 7: 
 8: ## Use Set/Map for O(1) Lookups
 9: 
10: Convert arrays to Set/Map for repeated membership checks.
11: 
12: **Incorrect (O(n) per check):**
13: 
14: ```typescript
15: const allowedIds = ['a', 'b', 'c', ...]
16: items.filter(item => allowedIds.includes(item.id))
17: ```
18: 
19: **Correct (O(1) per check):**
20: 
21: ```typescript
22: const allowedIds = new Set(['a', 'b', 'c', ...])
23: items.filter(item => allowedIds.has(item.id))
24: ```
````

## File: guides/react-best-practices/rules/js-tosorted-immutable.md
````markdown
 1: ---
 2: title: Use toSorted() Instead of sort() for Immutability
 3: impact: MEDIUM-HIGH
 4: impactDescription: prevents mutation bugs in React state
 5: tags: javascript, arrays, immutability, react, state, mutation
 6: ---
 7: 
 8: ## Use toSorted() Instead of sort() for Immutability
 9: 
10: `.sort()` mutates the array in place, which can cause bugs with React state and props. Use `.toSorted()` to create a new sorted array without mutation.
11: 
12: **Incorrect (mutates original array):**
13: 
14: ```typescript
15: function UserList({ users }: { users: User[] }) {
16:   // Mutates the users prop array!
17:   const sorted = useMemo(
18:     () => users.sort((a, b) => a.name.localeCompare(b.name)),
19:     [users]
20:   )
21:   return <div>{sorted.map(renderUser)}</div>
22: }
23: ```
24: 
25: **Correct (creates new array):**
26: 
27: ```typescript
28: function UserList({ users }: { users: User[] }) {
29:   // Creates new sorted array, original unchanged
30:   const sorted = useMemo(
31:     () => users.toSorted((a, b) => a.name.localeCompare(b.name)),
32:     [users]
33:   )
34:   return <div>{sorted.map(renderUser)}</div>
35: }
36: ```
37: 
38: **Why this matters in React:**
39: 
40: 1. Props/state mutations break React's immutability model - React expects props and state to be treated as read-only
41: 2. Causes stale closure bugs - Mutating arrays inside closures (callbacks, effects) can lead to unexpected behavior
42: 
43: **Browser support (fallback for older browsers):**
44: 
45: `.toSorted()` is available in all modern browsers (Chrome 110+, Safari 16+, Firefox 115+, Node.js 20+). For older environments, use spread operator:
46: 
47: ```typescript
48: // Fallback for older browsers
49: const sorted = [...items].sort((a, b) => a.value - b.value)
50: ```
51: 
52: **Other immutable array methods:**
53: 
54: - `.toSorted()` - immutable sort
55: - `.toReversed()` - immutable reverse
56: - `.toSpliced()` - immutable splice
57: - `.with()` - immutable element replacement
````

## File: guides/react-best-practices/rules/rendering-activity.md
````markdown
 1: ---
 2: title: Use Activity Component for Show/Hide
 3: impact: MEDIUM
 4: impactDescription: preserves state/DOM
 5: tags: rendering, activity, visibility, state-preservation
 6: ---
 7: 
 8: ## Use Activity Component for Show/Hide
 9: 
10: Use React's `<Activity>` to preserve state/DOM for expensive components that frequently toggle visibility.
11: 
12: **Usage:**
13: 
14: ```tsx
15: import { Activity } from 'react'
16: 
17: function Dropdown({ isOpen }: Props) {
18:   return (
19:     <Activity mode={isOpen ? 'visible' : 'hidden'}>
20:       <ExpensiveMenu />
21:     </Activity>
22:   )
23: }
24: ```
25: 
26: Avoids expensive re-renders and state loss.
````

## File: guides/react-best-practices/rules/rendering-animate-svg-wrapper.md
````markdown
 1: ---
 2: title: Animate SVG Wrapper Instead of SVG Element
 3: impact: LOW
 4: impactDescription: enables hardware acceleration
 5: tags: rendering, svg, css, animation, performance
 6: ---
 7: 
 8: ## Animate SVG Wrapper Instead of SVG Element
 9: 
10: Many browsers don't have hardware acceleration for CSS3 animations on SVG elements. Wrap SVG in a `<div>` and animate the wrapper instead.
11: 
12: **Incorrect (animating SVG directly - no hardware acceleration):**
13: 
14: ```tsx
15: function LoadingSpinner() {
16:   return (
17:     <svg 
18:       className="animate-spin"
19:       width="24" 
20:       height="24" 
21:       viewBox="0 0 24 24"
22:     >
23:       <circle cx="12" cy="12" r="10" stroke="currentColor" />
24:     </svg>
25:   )
26: }
27: ```
28: 
29: **Correct (animating wrapper div - hardware accelerated):**
30: 
31: ```tsx
32: function LoadingSpinner() {
33:   return (
34:     <div className="animate-spin">
35:       <svg 
36:         width="24" 
37:         height="24" 
38:         viewBox="0 0 24 24"
39:       >
40:         <circle cx="12" cy="12" r="10" stroke="currentColor" />
41:       </svg>
42:     </div>
43:   )
44: }
45: ```
46: 
47: This applies to all CSS transforms and transitions (`transform`, `opacity`, `translate`, `scale`, `rotate`). The wrapper div allows browsers to use GPU acceleration for smoother animations.
````

## File: guides/react-best-practices/rules/rendering-conditional-render.md
````markdown
 1: ---
 2: title: Use Explicit Conditional Rendering
 3: impact: LOW
 4: impactDescription: prevents rendering 0 or NaN
 5: tags: rendering, conditional, jsx, falsy-values
 6: ---
 7: 
 8: ## Use Explicit Conditional Rendering
 9: 
10: Use explicit ternary operators (`? :`) instead of `&&` for conditional rendering when the condition can be `0`, `NaN`, or other falsy values that render.
11: 
12: **Incorrect (renders "0" when count is 0):**
13: 
14: ```tsx
15: function Badge({ count }: { count: number }) {
16:   return (
17:     <div>
18:       {count && <span className="badge">{count}</span>}
19:     </div>
20:   )
21: }
22: 
23: // When count = 0, renders: <div>0</div>
24: // When count = 5, renders: <div><span class="badge">5</span></div>
25: ```
26: 
27: **Correct (renders nothing when count is 0):**
28: 
29: ```tsx
30: function Badge({ count }: { count: number }) {
31:   return (
32:     <div>
33:       {count > 0 ? <span className="badge">{count}</span> : null}
34:     </div>
35:   )
36: }
37: 
38: // When count = 0, renders: <div></div>
39: // When count = 5, renders: <div><span class="badge">5</span></div>
40: ```
````

## File: guides/react-best-practices/rules/rendering-content-visibility.md
````markdown
 1: ---
 2: title: CSS content-visibility for Long Lists
 3: impact: HIGH
 4: impactDescription: faster initial render
 5: tags: rendering, css, content-visibility, long-lists
 6: ---
 7: 
 8: ## CSS content-visibility for Long Lists
 9: 
10: Apply `content-visibility: auto` to defer off-screen rendering.
11: 
12: **CSS:**
13: 
14: ```css
15: .message-item {
16:   content-visibility: auto;
17:   contain-intrinsic-size: 0 80px;
18: }
19: ```
20: 
21: **Example:**
22: 
23: ```tsx
24: function MessageList({ messages }: { messages: Message[] }) {
25:   return (
26:     <div className="overflow-y-auto h-screen">
27:       {messages.map(msg => (
28:         <div key={msg.id} className="message-item">
29:           <Avatar user={msg.author} />
30:           <div>{msg.content}</div>
31:         </div>
32:       ))}
33:     </div>
34:   )
35: }
36: ```
37: 
38: For 1000 messages, browser skips layout/paint for ~990 off-screen items (10× faster initial render).
````

## File: guides/react-best-practices/rules/rendering-hoist-jsx.md
````markdown
 1: ---
 2: title: Hoist Static JSX Elements
 3: impact: LOW
 4: impactDescription: avoids re-creation
 5: tags: rendering, jsx, static, optimization
 6: ---
 7: 
 8: ## Hoist Static JSX Elements
 9: 
10: Extract static JSX outside components to avoid re-creation.
11: 
12: **Incorrect (recreates element every render):**
13: 
14: ```tsx
15: function LoadingSkeleton() {
16:   return <div className="animate-pulse h-20 bg-gray-200" />
17: }
18: 
19: function Container() {
20:   return (
21:     <div>
22:       {loading && <LoadingSkeleton />}
23:     </div>
24:   )
25: }
26: ```
27: 
28: **Correct (reuses same element):**
29: 
30: ```tsx
31: const loadingSkeleton = (
32:   <div className="animate-pulse h-20 bg-gray-200" />
33: )
34: 
35: function Container() {
36:   return (
37:     <div>
38:       {loading && loadingSkeleton}
39:     </div>
40:   )
41: }
42: ```
43: 
44: This is especially helpful for large and static SVG nodes, which can be expensive to recreate on every render.
45: 
46: **Note:** If your project has [React Compiler](https://react.dev/learn/react-compiler) enabled, the compiler automatically hoists static JSX elements and optimizes component re-renders, making manual hoisting unnecessary.
````

## File: guides/react-best-practices/rules/rendering-hydration-no-flicker.md
````markdown
 1: ---
 2: title: Prevent Hydration Mismatch Without Flickering
 3: impact: MEDIUM
 4: impactDescription: avoids visual flicker and hydration errors
 5: tags: rendering, ssr, hydration, localStorage, flicker
 6: ---
 7: 
 8: ## Prevent Hydration Mismatch Without Flickering
 9: 
10: When rendering content that depends on client-side storage (localStorage, cookies), avoid both SSR breakage and post-hydration flickering by injecting a synchronous script that updates the DOM before React hydrates.
11: 
12: **Incorrect (breaks SSR):**
13: 
14: ```tsx
15: function ThemeWrapper({ children }: { children: ReactNode }) {
16:   // localStorage is not available on server - throws error
17:   const theme = localStorage.getItem('theme') || 'light'
18:   
19:   return (
20:     <div className={theme}>
21:       {children}
22:     </div>
23:   )
24: }
25: ```
26: 
27: Server-side rendering will fail because `localStorage` is undefined.
28: 
29: **Incorrect (visual flickering):**
30: 
31: ```tsx
32: function ThemeWrapper({ children }: { children: ReactNode }) {
33:   const [theme, setTheme] = useState('light')
34:   
35:   useEffect(() => {
36:     // Runs after hydration - causes visible flash
37:     const stored = localStorage.getItem('theme')
38:     if (stored) {
39:       setTheme(stored)
40:     }
41:   }, [])
42:   
43:   return (
44:     <div className={theme}>
45:       {children}
46:     </div>
47:   )
48: }
49: ```
50: 
51: Component first renders with default value (`light`), then updates after hydration, causing a visible flash of incorrect content.
52: 
53: **Correct (no flicker, no hydration mismatch):**
54: 
55: ```tsx
56: function ThemeWrapper({ children }: { children: ReactNode }) {
57:   return (
58:     <>
59:       <div id="theme-wrapper">
60:         {children}
61:       </div>
62:       <script
63:         dangerouslySetInnerHTML={{
64:           __html: `
65:             (function() {
66:               try {
67:                 var theme = localStorage.getItem('theme') || 'light';
68:                 var el = document.getElementById('theme-wrapper');
69:                 if (el) el.className = theme;
70:               } catch (e) {}
71:             })();
72:           `,
73:         }}
74:       />
75:     </>
76:   )
77: }
78: ```
79: 
80: The inline script executes synchronously before showing the element, ensuring the DOM already has the correct value. No flickering, no hydration mismatch.
81: 
82: This pattern is especially useful for theme toggles, user preferences, authentication states, and any client-only data that should render immediately without flashing default values.
````

## File: guides/react-best-practices/rules/rendering-svg-precision.md
````markdown
 1: ---
 2: title: Optimize SVG Precision
 3: impact: LOW
 4: impactDescription: reduces file size
 5: tags: rendering, svg, optimization, svgo
 6: ---
 7: 
 8: ## Optimize SVG Precision
 9: 
10: Reduce SVG coordinate precision to decrease file size. The optimal precision depends on the viewBox size, but in general reducing precision should be considered.
11: 
12: **Incorrect (excessive precision):**
13: 
14: ```svg
15: <path d="M 10.293847 20.847362 L 30.938472 40.192837" />
16: ```
17: 
18: **Correct (1 decimal place):**
19: 
20: ```svg
21: <path d="M 10.3 20.8 L 30.9 40.2" />
22: ```
23: 
24: **Automate with SVGO:**
25: 
26: ```bash
27: npx svgo --precision=1 --multipass icon.svg
28: ```
````

## File: guides/react-best-practices/rules/rerender-defer-reads.md
````markdown
 1: ---
 2: title: Defer State Reads to Usage Point
 3: impact: MEDIUM
 4: impactDescription: avoids unnecessary subscriptions
 5: tags: rerender, searchParams, localStorage, optimization
 6: ---
 7: 
 8: ## Defer State Reads to Usage Point
 9: 
10: Don't subscribe to dynamic state (searchParams, localStorage) if you only read it inside callbacks.
11: 
12: **Incorrect (subscribes to all searchParams changes):**
13: 
14: ```tsx
15: function ShareButton({ chatId }: { chatId: string }) {
16:   const searchParams = useSearchParams()
17: 
18:   const handleShare = () => {
19:     const ref = searchParams.get('ref')
20:     shareChat(chatId, { ref })
21:   }
22: 
23:   return <button onClick={handleShare}>Share</button>
24: }
25: ```
26: 
27: **Correct (reads on demand, no subscription):**
28: 
29: ```tsx
30: function ShareButton({ chatId }: { chatId: string }) {
31:   const handleShare = () => {
32:     const params = new URLSearchParams(window.location.search)
33:     const ref = params.get('ref')
34:     shareChat(chatId, { ref })
35:   }
36: 
37:   return <button onClick={handleShare}>Share</button>
38: }
39: ```
````

## File: guides/react-best-practices/rules/rerender-dependencies.md
````markdown
 1: ---
 2: title: Narrow Effect Dependencies
 3: impact: LOW
 4: impactDescription: minimizes effect re-runs
 5: tags: rerender, useEffect, dependencies, optimization
 6: ---
 7: 
 8: ## Narrow Effect Dependencies
 9: 
10: Specify primitive dependencies instead of objects to minimize effect re-runs.
11: 
12: **Incorrect (re-runs on any user field change):**
13: 
14: ```tsx
15: useEffect(() => {
16:   console.log(user.id)
17: }, [user])
18: ```
19: 
20: **Correct (re-runs only when id changes):**
21: 
22: ```tsx
23: useEffect(() => {
24:   console.log(user.id)
25: }, [user.id])
26: ```
27: 
28: **For derived state, compute outside effect:**
29: 
30: ```tsx
31: // Incorrect: runs on width=767, 766, 765...
32: useEffect(() => {
33:   if (width < 768) {
34:     enableMobileMode()
35:   }
36: }, [width])
37: 
38: // Correct: runs only on boolean transition
39: const isMobile = width < 768
40: useEffect(() => {
41:   if (isMobile) {
42:     enableMobileMode()
43:   }
44: }, [isMobile])
45: ```
````

## File: guides/react-best-practices/rules/rerender-derived-state.md
````markdown
 1: ---
 2: title: Subscribe to Derived State
 3: impact: MEDIUM
 4: impactDescription: reduces re-render frequency
 5: tags: rerender, derived-state, media-query, optimization
 6: ---
 7: 
 8: ## Subscribe to Derived State
 9: 
10: Subscribe to derived boolean state instead of continuous values to reduce re-render frequency.
11: 
12: **Incorrect (re-renders on every pixel change):**
13: 
14: ```tsx
15: function Sidebar() {
16:   const width = useWindowWidth()  // updates continuously
17:   const isMobile = width < 768
18:   return <nav className={isMobile ? 'mobile' : 'desktop'}>
19: }
20: ```
21: 
22: **Correct (re-renders only when boolean changes):**
23: 
24: ```tsx
25: function Sidebar() {
26:   const isMobile = useMediaQuery('(max-width: 767px)')
27:   return <nav className={isMobile ? 'mobile' : 'desktop'}>
28: }
29: ```
````

## File: guides/react-best-practices/rules/rerender-functional-setstate.md
````markdown
 1: ---
 2: title: Use Functional setState Updates
 3: impact: MEDIUM
 4: impactDescription: prevents stale closures and unnecessary callback recreations
 5: tags: react, hooks, useState, useCallback, callbacks, closures
 6: ---
 7: 
 8: ## Use Functional setState Updates
 9: 
10: When updating state based on the current state value, use the functional update form of setState instead of directly referencing the state variable. This prevents stale closures, eliminates unnecessary dependencies, and creates stable callback references.
11: 
12: **Incorrect (requires state as dependency):**
13: 
14: ```tsx
15: function TodoList() {
16:   const [items, setItems] = useState(initialItems)
17:   
18:   // Callback must depend on items, recreated on every items change
19:   const addItems = useCallback((newItems: Item[]) => {
20:     setItems([...items, ...newItems])
21:   }, [items])  // ❌ items dependency causes recreations
22:   
23:   // Risk of stale closure if dependency is forgotten
24:   const removeItem = useCallback((id: string) => {
25:     setItems(items.filter(item => item.id !== id))
26:   }, [])  // ❌ Missing items dependency - will use stale items!
27:   
28:   return <ItemsEditor items={items} onAdd={addItems} onRemove={removeItem} />
29: }
30: ```
31: 
32: The first callback is recreated every time `items` changes, which can cause child components to re-render unnecessarily. The second callback has a stale closure bug—it will always reference the initial `items` value.
33: 
34: **Correct (stable callbacks, no stale closures):**
35: 
36: ```tsx
37: function TodoList() {
38:   const [items, setItems] = useState(initialItems)
39:   
40:   // Stable callback, never recreated
41:   const addItems = useCallback((newItems: Item[]) => {
42:     setItems(curr => [...curr, ...newItems])
43:   }, [])  // ✅ No dependencies needed
44:   
45:   // Always uses latest state, no stale closure risk
46:   const removeItem = useCallback((id: string) => {
47:     setItems(curr => curr.filter(item => item.id !== id))
48:   }, [])  // ✅ Safe and stable
49:   
50:   return <ItemsEditor items={items} onAdd={addItems} onRemove={removeItem} />
51: }
52: ```
53: 
54: **Benefits:**
55: 
56: 1. **Stable callback references** - Callbacks don't need to be recreated when state changes
57: 2. **No stale closures** - Always operates on the latest state value
58: 3. **Fewer dependencies** - Simplifies dependency arrays and reduces memory leaks
59: 4. **Prevents bugs** - Eliminates the most common source of React closure bugs
60: 
61: **When to use functional updates:**
62: 
63: - Any setState that depends on the current state value
64: - Inside useCallback/useMemo when state is needed
65: - Event handlers that reference state
66: - Async operations that update state
67: 
68: **When direct updates are fine:**
69: 
70: - Setting state to a static value: `setCount(0)`
71: - Setting state from props/arguments only: `setName(newName)`
72: - State doesn't depend on previous value
73: 
74: **Note:** If your project has [React Compiler](https://react.dev/learn/react-compiler) enabled, the compiler can automatically optimize some cases, but functional updates are still recommended for correctness and to prevent stale closure bugs.
````

## File: guides/react-best-practices/rules/rerender-lazy-state-init.md
````markdown
 1: ---
 2: title: Use Lazy State Initialization
 3: impact: MEDIUM
 4: impactDescription: wasted computation on every render
 5: tags: react, hooks, useState, performance, initialization
 6: ---
 7: 
 8: ## Use Lazy State Initialization
 9: 
10: Pass a function to `useState` for expensive initial values. Without the function form, the initializer runs on every render even though the value is only used once.
11: 
12: **Incorrect (runs on every render):**
13: 
14: ```tsx
15: function FilteredList({ items }: { items: Item[] }) {
16:   // buildSearchIndex() runs on EVERY render, even after initialization
17:   const [searchIndex, setSearchIndex] = useState(buildSearchIndex(items))
18:   const [query, setQuery] = useState('')
19:   
20:   // When query changes, buildSearchIndex runs again unnecessarily
21:   return <SearchResults index={searchIndex} query={query} />
22: }
23: 
24: function UserProfile() {
25:   // JSON.parse runs on every render
26:   const [settings, setSettings] = useState(
27:     JSON.parse(localStorage.getItem('settings') || '{}')
28:   )
29:   
30:   return <SettingsForm settings={settings} onChange={setSettings} />
31: }
32: ```
33: 
34: **Correct (runs only once):**
35: 
36: ```tsx
37: function FilteredList({ items }: { items: Item[] }) {
38:   // buildSearchIndex() runs ONLY on initial render
39:   const [searchIndex, setSearchIndex] = useState(() => buildSearchIndex(items))
40:   const [query, setQuery] = useState('')
41:   
42:   return <SearchResults index={searchIndex} query={query} />
43: }
44: 
45: function UserProfile() {
46:   // JSON.parse runs only on initial render
47:   const [settings, setSettings] = useState(() => {
48:     const stored = localStorage.getItem('settings')
49:     return stored ? JSON.parse(stored) : {}
50:   })
51:   
52:   return <SettingsForm settings={settings} onChange={setSettings} />
53: }
54: ```
55: 
56: Use lazy initialization when computing initial values from localStorage/sessionStorage, building data structures (indexes, maps), reading from the DOM, or performing heavy transformations.
57: 
58: For simple primitives (`useState(0)`), direct references (`useState(props.value)`), or cheap literals (`useState({})`), the function form is unnecessary.
````

## File: guides/react-best-practices/rules/rerender-memo.md
````markdown
 1: ---
 2: title: Extract to Memoized Components
 3: impact: MEDIUM
 4: impactDescription: enables early returns
 5: tags: rerender, memo, useMemo, optimization
 6: ---
 7: 
 8: ## Extract to Memoized Components
 9: 
10: Extract expensive work into memoized components to enable early returns before computation.
11: 
12: **Incorrect (computes avatar even when loading):**
13: 
14: ```tsx
15: function Profile({ user, loading }: Props) {
16:   const avatar = useMemo(() => {
17:     const id = computeAvatarId(user)
18:     return <Avatar id={id} />
19:   }, [user])
20: 
21:   if (loading) return <Skeleton />
22:   return <div>{avatar}</div>
23: }
24: ```
25: 
26: **Correct (skips computation when loading):**
27: 
28: ```tsx
29: const UserAvatar = memo(function UserAvatar({ user }: { user: User }) {
30:   const id = useMemo(() => computeAvatarId(user), [user])
31:   return <Avatar id={id} />
32: })
33: 
34: function Profile({ user, loading }: Props) {
35:   if (loading) return <Skeleton />
36:   return (
37:     <div>
38:       <UserAvatar user={user} />
39:     </div>
40:   )
41: }
42: ```
43: 
44: **Note:** If your project has [React Compiler](https://react.dev/learn/react-compiler) enabled, manual memoization with `memo()` and `useMemo()` is not necessary. The compiler automatically optimizes re-renders.
````

## File: guides/react-best-practices/rules/rerender-transitions.md
````markdown
 1: ---
 2: title: Use Transitions for Non-Urgent Updates
 3: impact: MEDIUM
 4: impactDescription: maintains UI responsiveness
 5: tags: rerender, transitions, startTransition, performance
 6: ---
 7: 
 8: ## Use Transitions for Non-Urgent Updates
 9: 
10: Mark frequent, non-urgent state updates as transitions to maintain UI responsiveness.
11: 
12: **Incorrect (blocks UI on every scroll):**
13: 
14: ```tsx
15: function ScrollTracker() {
16:   const [scrollY, setScrollY] = useState(0)
17:   useEffect(() => {
18:     const handler = () => setScrollY(window.scrollY)
19:     window.addEventListener('scroll', handler, { passive: true })
20:     return () => window.removeEventListener('scroll', handler)
21:   }, [])
22: }
23: ```
24: 
25: **Correct (non-blocking updates):**
26: 
27: ```tsx
28: import { startTransition } from 'react'
29: 
30: function ScrollTracker() {
31:   const [scrollY, setScrollY] = useState(0)
32:   useEffect(() => {
33:     const handler = () => {
34:       startTransition(() => setScrollY(window.scrollY))
35:     }
36:     window.addEventListener('scroll', handler, { passive: true })
37:     return () => window.removeEventListener('scroll', handler)
38:   }, [])
39: }
40: ```
````

## File: guides/react-best-practices/rules/server-after-nonblocking.md
````markdown
 1: ---
 2: title: Use after() for Non-Blocking Operations
 3: impact: MEDIUM
 4: impactDescription: faster response times
 5: tags: server, async, logging, analytics, side-effects
 6: ---
 7: 
 8: ## Use after() for Non-Blocking Operations
 9: 
10: Use Next.js's `after()` to schedule work that should execute after a response is sent. This prevents logging, analytics, and other side effects from blocking the response.
11: 
12: **Incorrect (blocks response):**
13: 
14: ```tsx
15: import { logUserAction } from '@/app/utils'
16: 
17: export async function POST(request: Request) {
18:   // Perform mutation
19:   await updateDatabase(request)
20:   
21:   // Logging blocks the response
22:   const userAgent = request.headers.get('user-agent') || 'unknown'
23:   await logUserAction({ userAgent })
24:   
25:   return new Response(JSON.stringify({ status: 'success' }), {
26:     status: 200,
27:     headers: { 'Content-Type': 'application/json' }
28:   })
29: }
30: ```
31: 
32: **Correct (non-blocking):**
33: 
34: ```tsx
35: import { after } from 'next/server'
36: import { headers, cookies } from 'next/headers'
37: import { logUserAction } from '@/app/utils'
38: 
39: export async function POST(request: Request) {
40:   // Perform mutation
41:   await updateDatabase(request)
42:   
43:   // Log after response is sent
44:   after(async () => {
45:     const userAgent = (await headers()).get('user-agent') || 'unknown'
46:     const sessionCookie = (await cookies()).get('session-id')?.value || 'anonymous'
47:     
48:     logUserAction({ sessionCookie, userAgent })
49:   })
50:   
51:   return new Response(JSON.stringify({ status: 'success' }), {
52:     status: 200,
53:     headers: { 'Content-Type': 'application/json' }
54:   })
55: }
56: ```
57: 
58: The response is sent immediately while logging happens in the background.
59: 
60: **Common use cases:**
61: 
62: - Analytics tracking
63: - Audit logging
64: - Sending notifications
65: - Cache invalidation
66: - Cleanup tasks
67: 
68: **Important notes:**
69: 
70: - `after()` runs even if the response fails or redirects
71: - Works in Server Actions, Route Handlers, and Server Components
72: 
73: Reference: [https://nextjs.org/docs/app/api-reference/functions/after](https://nextjs.org/docs/app/api-reference/functions/after)
````

## File: guides/react-best-practices/rules/server-cache-lru.md
````markdown
 1: ---
 2: title: Cross-Request LRU Caching
 3: impact: HIGH
 4: impactDescription: caches across requests
 5: tags: server, cache, lru, cross-request
 6: ---
 7: 
 8: ## Cross-Request LRU Caching
 9: 
10: `React.cache()` only works within one request. For data shared across sequential requests (user clicks button A then button B), use an LRU cache.
11: 
12: **Implementation:**
13: 
14: ```typescript
15: import { LRUCache } from 'lru-cache'
16: 
17: const cache = new LRUCache<string, any>({
18:   max: 1000,
19:   ttl: 5 * 60 * 1000  // 5 minutes
20: })
21: 
22: export async function getUser(id: string) {
23:   const cached = cache.get(id)
24:   if (cached) return cached
25: 
26:   const user = await db.user.findUnique({ where: { id } })
27:   cache.set(id, user)
28:   return user
29: }
30: 
31: // Request 1: DB query, result cached
32: // Request 2: cache hit, no DB query
33: ```
34: 
35: Use when sequential user actions hit multiple endpoints needing the same data within seconds.
36: 
37: **With Vercel's [Fluid Compute](https://vercel.com/docs/fluid-compute):** LRU caching is especially effective because multiple concurrent requests can share the same function instance and cache. This means the cache persists across requests without needing external storage like Redis.
38: 
39: **In traditional serverless:** Each invocation runs in isolation, so consider Redis for cross-process caching.
40: 
41: Reference: [https://github.com/isaacs/node-lru-cache](https://github.com/isaacs/node-lru-cache)
````

## File: guides/react-best-practices/rules/server-cache-react.md
````markdown
 1: ---
 2: title: Per-Request Deduplication with React.cache()
 3: impact: MEDIUM
 4: impactDescription: deduplicates within request
 5: tags: server, cache, react-cache, deduplication
 6: ---
 7: 
 8: ## Per-Request Deduplication with React.cache()
 9: 
10: Use `React.cache()` for server-side request deduplication. Authentication and database queries benefit most.
11: 
12: **Usage:**
13: 
14: ```typescript
15: import { cache } from 'react'
16: 
17: export const getCurrentUser = cache(async () => {
18:   const session = await auth()
19:   if (!session?.user?.id) return null
20:   return await db.user.findUnique({
21:     where: { id: session.user.id }
22:   })
23: })
24: ```
25: 
26: Within a single request, multiple calls to `getCurrentUser()` execute the query only once.
````

## File: guides/react-best-practices/rules/server-parallel-fetching.md
````markdown
 1: ---
 2: title: Parallel Data Fetching with Component Composition
 3: impact: CRITICAL
 4: impactDescription: eliminates server-side waterfalls
 5: tags: server, rsc, parallel-fetching, composition
 6: ---
 7: 
 8: ## Parallel Data Fetching with Component Composition
 9: 
10: React Server Components execute sequentially within a tree. Restructure with composition to parallelize data fetching.
11: 
12: **Incorrect (Sidebar waits for Page's fetch to complete):**
13: 
14: ```tsx
15: export default async function Page() {
16:   const header = await fetchHeader()
17:   return (
18:     <div>
19:       <div>{header}</div>
20:       <Sidebar />
21:     </div>
22:   )
23: }
24: 
25: async function Sidebar() {
26:   const items = await fetchSidebarItems()
27:   return <nav>{items.map(renderItem)}</nav>
28: }
29: ```
30: 
31: **Correct (both fetch simultaneously):**
32: 
33: ```tsx
34: async function Header() {
35:   const data = await fetchHeader()
36:   return <div>{data}</div>
37: }
38: 
39: async function Sidebar() {
40:   const items = await fetchSidebarItems()
41:   return <nav>{items.map(renderItem)}</nav>
42: }
43: 
44: export default function Page() {
45:   return (
46:     <div>
47:       <Header />
48:       <Sidebar />
49:     </div>
50:   )
51: }
52: ```
53: 
54: **Alternative with children prop:**
55: 
56: ```tsx
57: async function Layout({ children }: { children: ReactNode }) {
58:   const header = await fetchHeader()
59:   return (
60:     <div>
61:       <div>{header}</div>
62:       {children}
63:     </div>
64:   )
65: }
66: 
67: async function Sidebar() {
68:   const items = await fetchSidebarItems()
69:   return <nav>{items.map(renderItem)}</nav>
70: }
71: 
72: export default function Page() {
73:   return (
74:     <Layout>
75:       <Sidebar />
76:     </Layout>
77:   )
78: }
79: ```
````

## File: guides/react-best-practices/rules/server-serialization.md
````markdown
 1: ---
 2: title: Minimize Serialization at RSC Boundaries
 3: impact: HIGH
 4: impactDescription: reduces data transfer size
 5: tags: server, rsc, serialization, props
 6: ---
 7: 
 8: ## Minimize Serialization at RSC Boundaries
 9: 
10: The React Server/Client boundary serializes all object properties into strings and embeds them in the HTML response and subsequent RSC requests. This serialized data directly impacts page weight and load time, so **size matters a lot**. Only pass fields that the client actually uses.
11: 
12: **Incorrect (serializes all 50 fields):**
13: 
14: ```tsx
15: async function Page() {
16:   const user = await fetchUser()  // 50 fields
17:   return <Profile user={user} />
18: }
19: 
20: 'use client'
21: function Profile({ user }: { user: User }) {
22:   return <div>{user.name}</div>  // uses 1 field
23: }
24: ```
25: 
26: **Correct (serializes only 1 field):**
27: 
28: ```tsx
29: async function Page() {
30:   const user = await fetchUser()
31:   return <Profile name={user.name} />
32: }
33: 
34: 'use client'
35: function Profile({ name }: { name: string }) {
36:   return <div>{name}</div>
37: }
38: ```
````

## File: guides/react-best-practices/AGENTS.md
````markdown
   1: # React Best Practices
   2: 
   3: **Version 0.1.0**  
   4: Vercel Engineering  
   5: January 2026
   6: 
   7: > **Note:**  
   8: > This document is mainly for agents and LLMs to follow when maintaining,  
   9: > generating, or refactoring React and Next.js codebases at Vercel. Humans  
  10: > may also find it useful, but guidance here is optimized for automation  
  11: > and consistency by AI-assisted workflows.
  12: 
  13: ---
  14: 
  15: ## Abstract
  16: 
  17: Comprehensive performance optimization guide for React and Next.js applications, designed for AI agents and LLMs. Contains 40+ rules across 8 categories, prioritized by impact from critical (eliminating waterfalls, reducing bundle size) to incremental (advanced patterns). Each rule includes detailed explanations, real-world examples comparing incorrect vs. correct implementations, and specific impact metrics to guide automated refactoring and code generation.
  18: 
  19: ---
  20: 
  21: ## Table of Contents
  22: 
  23: 1. [Eliminating Waterfalls](#1-eliminating-waterfalls) — **CRITICAL**
  24:    - 1.1 [Defer Await Until Needed](#11-defer-await-until-needed)
  25:    - 1.2 [Dependency-Based Parallelization](#12-dependency-based-parallelization)
  26:    - 1.3 [Prevent Waterfall Chains in API Routes](#13-prevent-waterfall-chains-in-api-routes)
  27:    - 1.4 [Promise.all() for Independent Operations](#14-promiseall-for-independent-operations)
  28:    - 1.5 [Strategic Suspense Boundaries](#15-strategic-suspense-boundaries)
  29: 2. [Bundle Size Optimization](#2-bundle-size-optimization) — **CRITICAL**
  30:    - 2.1 [Avoid Barrel File Imports](#21-avoid-barrel-file-imports)
  31:    - 2.2 [Conditional Module Loading](#22-conditional-module-loading)
  32:    - 2.3 [Defer Non-Critical Third-Party Libraries](#23-defer-non-critical-third-party-libraries)
  33:    - 2.4 [Dynamic Imports for Heavy Components](#24-dynamic-imports-for-heavy-components)
  34:    - 2.5 [Preload Based on User Intent](#25-preload-based-on-user-intent)
  35: 3. [Server-Side Performance](#3-server-side-performance) — **HIGH**
  36:    - 3.1 [Cross-Request LRU Caching](#31-cross-request-lru-caching)
  37:    - 3.2 [Minimize Serialization at RSC Boundaries](#32-minimize-serialization-at-rsc-boundaries)
  38:    - 3.3 [Parallel Data Fetching with Component Composition](#33-parallel-data-fetching-with-component-composition)
  39:    - 3.4 [Per-Request Deduplication with React.cache()](#34-per-request-deduplication-with-reactcache)
  40:    - 3.5 [Use after() for Non-Blocking Operations](#35-use-after-for-non-blocking-operations)
  41: 4. [Client-Side Data Fetching](#4-client-side-data-fetching) — **MEDIUM-HIGH**
  42:    - 4.1 [Deduplicate Global Event Listeners](#41-deduplicate-global-event-listeners)
  43:    - 4.2 [Use SWR for Automatic Deduplication](#42-use-swr-for-automatic-deduplication)
  44: 5. [Re-render Optimization](#5-re-render-optimization) — **MEDIUM**
  45:    - 5.1 [Defer State Reads to Usage Point](#51-defer-state-reads-to-usage-point)
  46:    - 5.2 [Extract to Memoized Components](#52-extract-to-memoized-components)
  47:    - 5.3 [Narrow Effect Dependencies](#53-narrow-effect-dependencies)
  48:    - 5.4 [Subscribe to Derived State](#54-subscribe-to-derived-state)
  49:    - 5.5 [Use Functional setState Updates](#55-use-functional-setstate-updates)
  50:    - 5.6 [Use Lazy State Initialization](#56-use-lazy-state-initialization)
  51:    - 5.7 [Use Transitions for Non-Urgent Updates](#57-use-transitions-for-non-urgent-updates)
  52: 6. [Rendering Performance](#6-rendering-performance) — **MEDIUM**
  53:    - 6.1 [Animate SVG Wrapper Instead of SVG Element](#61-animate-svg-wrapper-instead-of-svg-element)
  54:    - 6.2 [CSS content-visibility for Long Lists](#62-css-content-visibility-for-long-lists)
  55:    - 6.3 [Hoist Static JSX Elements](#63-hoist-static-jsx-elements)
  56:    - 6.4 [Optimize SVG Precision](#64-optimize-svg-precision)
  57:    - 6.5 [Prevent Hydration Mismatch Without Flickering](#65-prevent-hydration-mismatch-without-flickering)
  58:    - 6.6 [Use Activity Component for Show/Hide](#66-use-activity-component-for-showhide)
  59:    - 6.7 [Use Explicit Conditional Rendering](#67-use-explicit-conditional-rendering)
  60: 7. [JavaScript Performance](#7-javascript-performance) — **LOW-MEDIUM**
  61:    - 7.1 [Batch DOM CSS Changes](#71-batch-dom-css-changes)
  62:    - 7.2 [Build Index Maps for Repeated Lookups](#72-build-index-maps-for-repeated-lookups)
  63:    - 7.3 [Cache Property Access in Loops](#73-cache-property-access-in-loops)
  64:    - 7.4 [Cache Repeated Function Calls](#74-cache-repeated-function-calls)
  65:    - 7.5 [Cache Storage API Calls](#75-cache-storage-api-calls)
  66:    - 7.6 [Combine Multiple Array Iterations](#76-combine-multiple-array-iterations)
  67:    - 7.7 [Early Length Check for Array Comparisons](#77-early-length-check-for-array-comparisons)
  68:    - 7.8 [Early Return from Functions](#78-early-return-from-functions)
  69:    - 7.9 [Hoist RegExp Creation](#79-hoist-regexp-creation)
  70:    - 7.10 [Use Loop for Min/Max Instead of Sort](#710-use-loop-for-minmax-instead-of-sort)
  71:    - 7.11 [Use Set/Map for O(1) Lookups](#711-use-setmap-for-o1-lookups)
  72:    - 7.12 [Use toSorted() Instead of sort() for Immutability](#712-use-tosorted-instead-of-sort-for-immutability)
  73: 8. [Advanced Patterns](#8-advanced-patterns) — **LOW**
  74:    - 8.1 [Store Event Handlers in Refs](#81-store-event-handlers-in-refs)
  75:    - 8.2 [useLatest for Stable Callback Refs](#82-uselatest-for-stable-callback-refs)
  76: 
  77: ---
  78: 
  79: ## 1. Eliminating Waterfalls
  80: 
  81: **Impact: CRITICAL**
  82: 
  83: Waterfalls are the #1 performance killer. Each sequential await adds full network latency. Eliminating them yields the largest gains.
  84: 
  85: ### 1.1 Defer Await Until Needed
  86: 
  87: **Impact: HIGH (avoids blocking unused code paths)**
  88: 
  89: Move `await` operations into the branches where they're actually used to avoid blocking code paths that don't need them.
  90: 
  91: **Incorrect: blocks both branches**
  92: 
  93: ```typescript
  94: async function handleRequest(userId: string, skipProcessing: boolean) {
  95:   const userData = await fetchUserData(userId)
  96:   
  97:   if (skipProcessing) {
  98:     // Returns immediately but still waited for userData
  99:     return { skipped: true }
 100:   }
 101:   
 102:   // Only this branch uses userData
 103:   return processUserData(userData)
 104: }
 105: ```
 106: 
 107: **Correct: only blocks when needed**
 108: 
 109: ```typescript
 110: async function handleRequest(userId: string, skipProcessing: boolean) {
 111:   if (skipProcessing) {
 112:     // Returns immediately without waiting
 113:     return { skipped: true }
 114:   }
 115:   
 116:   // Fetch only when needed
 117:   const userData = await fetchUserData(userId)
 118:   return processUserData(userData)
 119: }
 120: ```
 121: 
 122: **Another example: early return optimization**
 123: 
 124: ```typescript
 125: // Incorrect: always fetches permissions
 126: async function updateResource(resourceId: string, userId: string) {
 127:   const permissions = await fetchPermissions(userId)
 128:   const resource = await getResource(resourceId)
 129:   
 130:   if (!resource) {
 131:     return { error: 'Not found' }
 132:   }
 133:   
 134:   if (!permissions.canEdit) {
 135:     return { error: 'Forbidden' }
 136:   }
 137:   
 138:   return await updateResourceData(resource, permissions)
 139: }
 140: 
 141: // Correct: fetches only when needed
 142: async function updateResource(resourceId: string, userId: string) {
 143:   const resource = await getResource(resourceId)
 144:   
 145:   if (!resource) {
 146:     return { error: 'Not found' }
 147:   }
 148:   
 149:   const permissions = await fetchPermissions(userId)
 150:   
 151:   if (!permissions.canEdit) {
 152:     return { error: 'Forbidden' }
 153:   }
 154:   
 155:   return await updateResourceData(resource, permissions)
 156: }
 157: ```
 158: 
 159: This optimization is especially valuable when the skipped branch is frequently taken, or when the deferred operation is expensive.
 160: 
 161: ### 1.2 Dependency-Based Parallelization
 162: 
 163: **Impact: CRITICAL (2-10× improvement)**
 164: 
 165: For operations with partial dependencies, use `better-all` to maximize parallelism. It automatically starts each task at the earliest possible moment.
 166: 
 167: **Incorrect: profile waits for config unnecessarily**
 168: 
 169: ```typescript
 170: const [user, config] = await Promise.all([
 171:   fetchUser(),
 172:   fetchConfig()
 173: ])
 174: const profile = await fetchProfile(user.id)
 175: ```
 176: 
 177: **Correct: config and profile run in parallel**
 178: 
 179: ```typescript
 180: import { all } from 'better-all'
 181: 
 182: const { user, config, profile } = await all({
 183:   async user() { return fetchUser() },
 184:   async config() { return fetchConfig() },
 185:   async profile() {
 186:     return fetchProfile((await this.$.user).id)
 187:   }
 188: })
 189: ```
 190: 
 191: Reference: [https://github.com/shuding/better-all](https://github.com/shuding/better-all)
 192: 
 193: ### 1.3 Prevent Waterfall Chains in API Routes
 194: 
 195: **Impact: CRITICAL (2-10× improvement)**
 196: 
 197: In API routes and Server Actions, start independent operations immediately, even if you don't await them yet.
 198: 
 199: **Incorrect: config waits for auth, data waits for both**
 200: 
 201: ```typescript
 202: export async function GET(request: Request) {
 203:   const session = await auth()
 204:   const config = await fetchConfig()
 205:   const data = await fetchData(session.user.id)
 206:   return Response.json({ data, config })
 207: }
 208: ```
 209: 
 210: **Correct: auth and config start immediately**
 211: 
 212: ```typescript
 213: export async function GET(request: Request) {
 214:   const sessionPromise = auth()
 215:   const configPromise = fetchConfig()
 216:   const session = await sessionPromise
 217:   const [config, data] = await Promise.all([
 218:     configPromise,
 219:     fetchData(session.user.id)
 220:   ])
 221:   return Response.json({ data, config })
 222: }
 223: ```
 224: 
 225: For operations with more complex dependency chains, use `better-all` to automatically maximize parallelism (see Dependency-Based Parallelization).
 226: 
 227: ### 1.4 Promise.all() for Independent Operations
 228: 
 229: **Impact: CRITICAL (2-10× improvement)**
 230: 
 231: When async operations have no interdependencies, execute them concurrently using `Promise.all()`.
 232: 
 233: **Incorrect: sequential execution, 3 round trips**
 234: 
 235: ```typescript
 236: const user = await fetchUser()
 237: const posts = await fetchPosts()
 238: const comments = await fetchComments()
 239: ```
 240: 
 241: **Correct: parallel execution, 1 round trip**
 242: 
 243: ```typescript
 244: const [user, posts, comments] = await Promise.all([
 245:   fetchUser(),
 246:   fetchPosts(),
 247:   fetchComments()
 248: ])
 249: ```
 250: 
 251: ### 1.5 Strategic Suspense Boundaries
 252: 
 253: **Impact: HIGH (faster initial paint)**
 254: 
 255: Instead of awaiting data in async components before returning JSX, use Suspense boundaries to show the wrapper UI faster while data loads.
 256: 
 257: **Incorrect: wrapper blocked by data fetching**
 258: 
 259: ```tsx
 260: async function Page() {
 261:   const data = await fetchData() // Blocks entire page
 262:   
 263:   return (
 264:     <div>
 265:       <div>Sidebar</div>
 266:       <div>Header</div>
 267:       <div>
 268:         <DataDisplay data={data} />
 269:       </div>
 270:       <div>Footer</div>
 271:     </div>
 272:   )
 273: }
 274: ```
 275: 
 276: The entire layout waits for data even though only the middle section needs it.
 277: 
 278: **Correct: wrapper shows immediately, data streams in**
 279: 
 280: ```tsx
 281: function Page() {
 282:   return (
 283:     <div>
 284:       <div>Sidebar</div>
 285:       <div>Header</div>
 286:       <div>
 287:         <Suspense fallback={<Skeleton />}>
 288:           <DataDisplay />
 289:         </Suspense>
 290:       </div>
 291:       <div>Footer</div>
 292:     </div>
 293:   )
 294: }
 295: 
 296: async function DataDisplay() {
 297:   const data = await fetchData() // Only blocks this component
 298:   return <div>{data.content}</div>
 299: }
 300: ```
 301: 
 302: Sidebar, Header, and Footer render immediately. Only DataDisplay waits for data.
 303: 
 304: **Alternative: share promise across components**
 305: 
 306: ```tsx
 307: function Page() {
 308:   // Start fetch immediately, but don't await
 309:   const dataPromise = fetchData()
 310:   
 311:   return (
 312:     <div>
 313:       <div>Sidebar</div>
 314:       <div>Header</div>
 315:       <Suspense fallback={<Skeleton />}>
 316:         <DataDisplay dataPromise={dataPromise} />
 317:         <DataSummary dataPromise={dataPromise} />
 318:       </Suspense>
 319:       <div>Footer</div>
 320:     </div>
 321:   )
 322: }
 323: 
 324: function DataDisplay({ dataPromise }: { dataPromise: Promise<Data> }) {
 325:   const data = use(dataPromise) // Unwraps the promise
 326:   return <div>{data.content}</div>
 327: }
 328: 
 329: function DataSummary({ dataPromise }: { dataPromise: Promise<Data> }) {
 330:   const data = use(dataPromise) // Reuses the same promise
 331:   return <div>{data.summary}</div>
 332: }
 333: ```
 334: 
 335: Both components share the same promise, so only one fetch occurs. Layout renders immediately while both components wait together.
 336: 
 337: **When NOT to use this pattern:**
 338: 
 339: - Critical data needed for layout decisions (affects positioning)
 340: 
 341: - SEO-critical content above the fold
 342: 
 343: - Small, fast queries where suspense overhead isn't worth it
 344: 
 345: - When you want to avoid layout shift (loading → content jump)
 346: 
 347: **Trade-off:** Faster initial paint vs potential layout shift. Choose based on your UX priorities.
 348: 
 349: ---
 350: 
 351: ## 2. Bundle Size Optimization
 352: 
 353: **Impact: CRITICAL**
 354: 
 355: Reducing initial bundle size improves Time to Interactive and Largest Contentful Paint.
 356: 
 357: ### 2.1 Avoid Barrel File Imports
 358: 
 359: **Impact: CRITICAL (200-800ms import cost, slow builds)**
 360: 
 361: Import directly from source files instead of barrel files to avoid loading thousands of unused modules. **Barrel files** are entry points that re-export multiple modules (e.g., `index.js` that does `export * from './module'`).
 362: 
 363: Popular icon and component libraries can have **up to 10,000 re-exports** in their entry file. For many React packages, **it takes 200-800ms just to import them**, affecting both development speed and production cold starts.
 364: 
 365: **Why tree-shaking doesn't help:** When a library is marked as external (not bundled), the bundler can't optimize it. If you bundle it to enable tree-shaking, builds become substantially slower analyzing the entire module graph.
 366: 
 367: **Incorrect: imports entire library**
 368: 
 369: ```tsx
 370: import { Check, X, Menu } from 'lucide-react'
 371: // Loads 1,583 modules, takes ~2.8s extra in dev
 372: // Runtime cost: 200-800ms on every cold start
 373: 
 374: import { Button, TextField } from '@mui/material'
 375: // Loads 2,225 modules, takes ~4.2s extra in dev
 376: ```
 377: 
 378: **Correct: imports only what you need**
 379: 
 380: ```tsx
 381: import Check from 'lucide-react/dist/esm/icons/check'
 382: import X from 'lucide-react/dist/esm/icons/x'
 383: import Menu from 'lucide-react/dist/esm/icons/menu'
 384: // Loads only 3 modules (~2KB vs ~1MB)
 385: 
 386: import Button from '@mui/material/Button'
 387: import TextField from '@mui/material/TextField'
 388: // Loads only what you use
 389: ```
 390: 
 391: **Alternative: Next.js 13.5+**
 392: 
 393: ```js
 394: // next.config.js - use optimizePackageImports
 395: module.exports = {
 396:   experimental: {
 397:     optimizePackageImports: ['lucide-react', '@mui/material']
 398:   }
 399: }
 400: 
 401: // Then you can keep the ergonomic barrel imports:
 402: import { Check, X, Menu } from 'lucide-react'
 403: // Automatically transformed to direct imports at build time
 404: ```
 405: 
 406: Direct imports provide 15-70% faster dev boot, 28% faster builds, 40% faster cold starts, and significantly faster HMR.
 407: 
 408: Libraries commonly affected: `lucide-react`, `@mui/material`, `@mui/icons-material`, `@tabler/icons-react`, `react-icons`, `@headlessui/react`, `@radix-ui/react-*`, `lodash`, `ramda`, `date-fns`, `rxjs`, `react-use`.
 409: 
 410: Reference: [https://vercel.com/blog/how-we-optimized-package-imports-in-next-js](https://vercel.com/blog/how-we-optimized-package-imports-in-next-js)
 411: 
 412: ### 2.2 Conditional Module Loading
 413: 
 414: **Impact: HIGH (loads large data only when needed)**
 415: 
 416: Load large data or modules only when a feature is activated.
 417: 
 418: **Example: lazy-load animation frames**
 419: 
 420: ```tsx
 421: function AnimationPlayer({ enabled }: { enabled: boolean }) {
 422:   const [frames, setFrames] = useState<Frame[] | null>(null)
 423: 
 424:   useEffect(() => {
 425:     if (enabled && !frames && typeof window !== 'undefined') {
 426:       import('./animation-frames.js')
 427:         .then(mod => setFrames(mod.frames))
 428:         .catch(() => setEnabled(false))
 429:     }
 430:   }, [enabled, frames])
 431: 
 432:   if (!frames) return <Skeleton />
 433:   return <Canvas frames={frames} />
 434: }
 435: ```
 436: 
 437: The `typeof window !== 'undefined'` check prevents bundling this module for SSR, optimizing server bundle size and build speed.
 438: 
 439: ### 2.3 Defer Non-Critical Third-Party Libraries
 440: 
 441: **Impact: MEDIUM (loads after hydration)**
 442: 
 443: Analytics, logging, and error tracking don't block user interaction. Load them after hydration.
 444: 
 445: **Incorrect: blocks initial bundle**
 446: 
 447: ```tsx
 448: import { Analytics } from '@vercel/analytics/react'
 449: 
 450: export default function RootLayout({ children }) {
 451:   return (
 452:     <html>
 453:       <body>
 454:         {children}
 455:         <Analytics />
 456:       </body>
 457:     </html>
 458:   )
 459: }
 460: ```
 461: 
 462: **Correct: loads after hydration**
 463: 
 464: ```tsx
 465: import dynamic from 'next/dynamic'
 466: 
 467: const Analytics = dynamic(
 468:   () => import('@vercel/analytics/react').then(m => m.Analytics),
 469:   { ssr: false }
 470: )
 471: 
 472: export default function RootLayout({ children }) {
 473:   return (
 474:     <html>
 475:       <body>
 476:         {children}
 477:         <Analytics />
 478:       </body>
 479:     </html>
 480:   )
 481: }
 482: ```
 483: 
 484: ### 2.4 Dynamic Imports for Heavy Components
 485: 
 486: **Impact: CRITICAL (directly affects TTI and LCP)**
 487: 
 488: Use `next/dynamic` to lazy-load large components not needed on initial render.
 489: 
 490: **Incorrect: Monaco bundles with main chunk ~300KB**
 491: 
 492: ```tsx
 493: import { MonacoEditor } from './monaco-editor'
 494: 
 495: function CodePanel({ code }: { code: string }) {
 496:   return <MonacoEditor value={code} />
 497: }
 498: ```
 499: 
 500: **Correct: Monaco loads on demand**
 501: 
 502: ```tsx
 503: import dynamic from 'next/dynamic'
 504: 
 505: const MonacoEditor = dynamic(
 506:   () => import('./monaco-editor').then(m => m.MonacoEditor),
 507:   { ssr: false }
 508: )
 509: 
 510: function CodePanel({ code }: { code: string }) {
 511:   return <MonacoEditor value={code} />
 512: }
 513: ```
 514: 
 515: ### 2.5 Preload Based on User Intent
 516: 
 517: **Impact: MEDIUM (reduces perceived latency)**
 518: 
 519: Preload heavy bundles before they're needed to reduce perceived latency.
 520: 
 521: **Example: preload on hover/focus**
 522: 
 523: ```tsx
 524: function EditorButton({ onClick }: { onClick: () => void }) {
 525:   const preload = () => {
 526:     if (typeof window !== 'undefined') {
 527:       void import('./monaco-editor')
 528:     }
 529:   }
 530: 
 531:   return (
 532:     <button
 533:       onMouseEnter={preload}
 534:       onFocus={preload}
 535:       onClick={onClick}
 536:     >
 537:       Open Editor
 538:     </button>
 539:   )
 540: }
 541: ```
 542: 
 543: **Example: preload when feature flag is enabled**
 544: 
 545: ```tsx
 546: function FlagsProvider({ children, flags }: Props) {
 547:   useEffect(() => {
 548:     if (flags.editorEnabled && typeof window !== 'undefined') {
 549:       void import('./monaco-editor').then(mod => mod.init())
 550:     }
 551:   }, [flags.editorEnabled])
 552: 
 553:   return <FlagsContext.Provider value={flags}>
 554:     {children}
 555:   </FlagsContext.Provider>
 556: }
 557: ```
 558: 
 559: The `typeof window !== 'undefined'` check prevents bundling preloaded modules for SSR, optimizing server bundle size and build speed.
 560: 
 561: ---
 562: 
 563: ## 3. Server-Side Performance
 564: 
 565: **Impact: HIGH**
 566: 
 567: Optimizing server-side rendering and data fetching eliminates server-side waterfalls and reduces response times.
 568: 
 569: ### 3.1 Cross-Request LRU Caching
 570: 
 571: **Impact: HIGH (caches across requests)**
 572: 
 573: `React.cache()` only works within one request. For data shared across sequential requests (user clicks button A then button B), use an LRU cache.
 574: 
 575: **Implementation:**
 576: 
 577: ```typescript
 578: import { LRUCache } from 'lru-cache'
 579: 
 580: const cache = new LRUCache<string, any>({
 581:   max: 1000,
 582:   ttl: 5 * 60 * 1000  // 5 minutes
 583: })
 584: 
 585: export async function getUser(id: string) {
 586:   const cached = cache.get(id)
 587:   if (cached) return cached
 588: 
 589:   const user = await db.user.findUnique({ where: { id } })
 590:   cache.set(id, user)
 591:   return user
 592: }
 593: 
 594: // Request 1: DB query, result cached
 595: // Request 2: cache hit, no DB query
 596: ```
 597: 
 598: Use when sequential user actions hit multiple endpoints needing the same data within seconds.
 599: 
 600: **With Vercel's [Fluid Compute](https://vercel.com/docs/fluid-compute):** LRU caching is especially effective because multiple concurrent requests can share the same function instance and cache. This means the cache persists across requests without needing external storage like Redis.
 601: 
 602: **In traditional serverless:** Each invocation runs in isolation, so consider Redis for cross-process caching.
 603: 
 604: Reference: [https://github.com/isaacs/node-lru-cache](https://github.com/isaacs/node-lru-cache)
 605: 
 606: ### 3.2 Minimize Serialization at RSC Boundaries
 607: 
 608: **Impact: HIGH (reduces data transfer size)**
 609: 
 610: The React Server/Client boundary serializes all object properties into strings and embeds them in the HTML response and subsequent RSC requests. This serialized data directly impacts page weight and load time, so **size matters a lot**. Only pass fields that the client actually uses.
 611: 
 612: **Incorrect: serializes all 50 fields**
 613: 
 614: ```tsx
 615: async function Page() {
 616:   const user = await fetchUser()  // 50 fields
 617:   return <Profile user={user} />
 618: }
 619: 
 620: 'use client'
 621: function Profile({ user }: { user: User }) {
 622:   return <div>{user.name}</div>  // uses 1 field
 623: }
 624: ```
 625: 
 626: **Correct: serializes only 1 field**
 627: 
 628: ```tsx
 629: async function Page() {
 630:   const user = await fetchUser()
 631:   return <Profile name={user.name} />
 632: }
 633: 
 634: 'use client'
 635: function Profile({ name }: { name: string }) {
 636:   return <div>{name}</div>
 637: }
 638: ```
 639: 
 640: ### 3.3 Parallel Data Fetching with Component Composition
 641: 
 642: **Impact: CRITICAL (eliminates server-side waterfalls)**
 643: 
 644: React Server Components execute sequentially within a tree. Restructure with composition to parallelize data fetching.
 645: 
 646: **Incorrect: Sidebar waits for Page's fetch to complete**
 647: 
 648: ```tsx
 649: export default async function Page() {
 650:   const header = await fetchHeader()
 651:   return (
 652:     <div>
 653:       <div>{header}</div>
 654:       <Sidebar />
 655:     </div>
 656:   )
 657: }
 658: 
 659: async function Sidebar() {
 660:   const items = await fetchSidebarItems()
 661:   return <nav>{items.map(renderItem)}</nav>
 662: }
 663: ```
 664: 
 665: **Correct: both fetch simultaneously**
 666: 
 667: ```tsx
 668: async function Header() {
 669:   const data = await fetchHeader()
 670:   return <div>{data}</div>
 671: }
 672: 
 673: async function Sidebar() {
 674:   const items = await fetchSidebarItems()
 675:   return <nav>{items.map(renderItem)}</nav>
 676: }
 677: 
 678: export default function Page() {
 679:   return (
 680:     <div>
 681:       <Header />
 682:       <Sidebar />
 683:     </div>
 684:   )
 685: }
 686: ```
 687: 
 688: **Alternative with children prop:**
 689: 
 690: ```tsx
 691: async function Layout({ children }: { children: ReactNode }) {
 692:   const header = await fetchHeader()
 693:   return (
 694:     <div>
 695:       <div>{header}</div>
 696:       {children}
 697:     </div>
 698:   )
 699: }
 700: 
 701: async function Sidebar() {
 702:   const items = await fetchSidebarItems()
 703:   return <nav>{items.map(renderItem)}</nav>
 704: }
 705: 
 706: export default function Page() {
 707:   return (
 708:     <Layout>
 709:       <Sidebar />
 710:     </Layout>
 711:   )
 712: }
 713: ```
 714: 
 715: ### 3.4 Per-Request Deduplication with React.cache()
 716: 
 717: **Impact: MEDIUM (deduplicates within request)**
 718: 
 719: Use `React.cache()` for server-side request deduplication. Authentication and database queries benefit most.
 720: 
 721: **Usage:**
 722: 
 723: ```typescript
 724: import { cache } from 'react'
 725: 
 726: export const getCurrentUser = cache(async () => {
 727:   const session = await auth()
 728:   if (!session?.user?.id) return null
 729:   return await db.user.findUnique({
 730:     where: { id: session.user.id }
 731:   })
 732: })
 733: ```
 734: 
 735: Within a single request, multiple calls to `getCurrentUser()` execute the query only once.
 736: 
 737: ### 3.5 Use after() for Non-Blocking Operations
 738: 
 739: **Impact: MEDIUM (faster response times)**
 740: 
 741: Use Next.js's `after()` to schedule work that should execute after a response is sent. This prevents logging, analytics, and other side effects from blocking the response.
 742: 
 743: **Incorrect: blocks response**
 744: 
 745: ```tsx
 746: import { logUserAction } from '@/app/utils'
 747: 
 748: export async function POST(request: Request) {
 749:   // Perform mutation
 750:   await updateDatabase(request)
 751:   
 752:   // Logging blocks the response
 753:   const userAgent = request.headers.get('user-agent') || 'unknown'
 754:   await logUserAction({ userAgent })
 755:   
 756:   return new Response(JSON.stringify({ status: 'success' }), {
 757:     status: 200,
 758:     headers: { 'Content-Type': 'application/json' }
 759:   })
 760: }
 761: ```
 762: 
 763: **Correct: non-blocking**
 764: 
 765: ```tsx
 766: import { after } from 'next/server'
 767: import { headers, cookies } from 'next/headers'
 768: import { logUserAction } from '@/app/utils'
 769: 
 770: export async function POST(request: Request) {
 771:   // Perform mutation
 772:   await updateDatabase(request)
 773:   
 774:   // Log after response is sent
 775:   after(async () => {
 776:     const userAgent = (await headers()).get('user-agent') || 'unknown'
 777:     const sessionCookie = (await cookies()).get('session-id')?.value || 'anonymous'
 778:     
 779:     logUserAction({ sessionCookie, userAgent })
 780:   })
 781:   
 782:   return new Response(JSON.stringify({ status: 'success' }), {
 783:     status: 200,
 784:     headers: { 'Content-Type': 'application/json' }
 785:   })
 786: }
 787: ```
 788: 
 789: The response is sent immediately while logging happens in the background.
 790: 
 791: **Common use cases:**
 792: 
 793: - Analytics tracking
 794: 
 795: - Audit logging
 796: 
 797: - Sending notifications
 798: 
 799: - Cache invalidation
 800: 
 801: - Cleanup tasks
 802: 
 803: **Important notes:**
 804: 
 805: - `after()` runs even if the response fails or redirects
 806: 
 807: - Works in Server Actions, Route Handlers, and Server Components
 808: 
 809: Reference: [https://nextjs.org/docs/app/api-reference/functions/after](https://nextjs.org/docs/app/api-reference/functions/after)
 810: 
 811: ---
 812: 
 813: ## 4. Client-Side Data Fetching
 814: 
 815: **Impact: MEDIUM-HIGH**
 816: 
 817: Automatic deduplication and efficient data fetching patterns reduce redundant network requests.
 818: 
 819: ### 4.1 Deduplicate Global Event Listeners
 820: 
 821: **Impact: LOW (single listener for N components)**
 822: 
 823: Use `useSWRSubscription()` to share global event listeners across component instances.
 824: 
 825: **Incorrect: N instances = N listeners**
 826: 
 827: ```tsx
 828: function useKeyboardShortcut(key: string, callback: () => void) {
 829:   useEffect(() => {
 830:     const handler = (e: KeyboardEvent) => {
 831:       if (e.metaKey && e.key === key) {
 832:         callback()
 833:       }
 834:     }
 835:     window.addEventListener('keydown', handler)
 836:     return () => window.removeEventListener('keydown', handler)
 837:   }, [key, callback])
 838: }
 839: ```
 840: 
 841: When using the `useKeyboardShortcut` hook multiple times, each instance will register a new listener.
 842: 
 843: **Correct: N instances = 1 listener**
 844: 
 845: ```tsx
 846: import useSWRSubscription from 'swr/subscription'
 847: 
 848: // Module-level Map to track callbacks per key
 849: const keyCallbacks = new Map<string, Set<() => void>>()
 850: 
 851: function useKeyboardShortcut(key: string, callback: () => void) {
 852:   // Register this callback in the Map
 853:   useEffect(() => {
 854:     if (!keyCallbacks.has(key)) {
 855:       keyCallbacks.set(key, new Set())
 856:     }
 857:     keyCallbacks.get(key)!.add(callback)
 858: 
 859:     return () => {
 860:       const set = keyCallbacks.get(key)
 861:       if (set) {
 862:         set.delete(callback)
 863:         if (set.size === 0) {
 864:           keyCallbacks.delete(key)
 865:         }
 866:       }
 867:     }
 868:   }, [key, callback])
 869: 
 870:   useSWRSubscription('global-keydown', () => {
 871:     const handler = (e: KeyboardEvent) => {
 872:       if (e.metaKey && keyCallbacks.has(e.key)) {
 873:         keyCallbacks.get(e.key)!.forEach(cb => cb())
 874:       }
 875:     }
 876:     window.addEventListener('keydown', handler)
 877:     return () => window.removeEventListener('keydown', handler)
 878:   })
 879: }
 880: 
 881: function Profile() {
 882:   // Multiple shortcuts will share the same listener
 883:   useKeyboardShortcut('p', () => { /* ... */ }) 
 884:   useKeyboardShortcut('k', () => { /* ... */ })
 885:   // ...
 886: }
 887: ```
 888: 
 889: ### 4.2 Use SWR for Automatic Deduplication
 890: 
 891: **Impact: MEDIUM-HIGH (automatic deduplication)**
 892: 
 893: SWR enables request deduplication, caching, and revalidation across component instances.
 894: 
 895: **Incorrect: no deduplication, each instance fetches**
 896: 
 897: ```tsx
 898: function UserList() {
 899:   const [users, setUsers] = useState([])
 900:   useEffect(() => {
 901:     fetch('/api/users')
 902:       .then(r => r.json())
 903:       .then(setUsers)
 904:   }, [])
 905: }
 906: ```
 907: 
 908: **Correct: multiple instances share one request**
 909: 
 910: ```tsx
 911: import useSWR from 'swr'
 912: 
 913: function UserList() {
 914:   const { data: users } = useSWR('/api/users', fetcher)
 915: }
 916: ```
 917: 
 918: **For immutable data:**
 919: 
 920: ```tsx
 921: import { useImmutableSWR } from '@/lib/swr'
 922: 
 923: function StaticContent() {
 924:   const { data } = useImmutableSWR('/api/config', fetcher)
 925: }
 926: ```
 927: 
 928: **For mutations:**
 929: 
 930: ```tsx
 931: import { useSWRMutation } from 'swr/mutation'
 932: 
 933: function UpdateButton() {
 934:   const { trigger } = useSWRMutation('/api/user', updateUser)
 935:   return <button onClick={() => trigger()}>Update</button>
 936: }
 937: ```
 938: 
 939: Reference: [https://swr.vercel.app](https://swr.vercel.app)
 940: 
 941: ---
 942: 
 943: ## 5. Re-render Optimization
 944: 
 945: **Impact: MEDIUM**
 946: 
 947: Reducing unnecessary re-renders minimizes wasted computation and improves UI responsiveness.
 948: 
 949: ### 5.1 Defer State Reads to Usage Point
 950: 
 951: **Impact: MEDIUM (avoids unnecessary subscriptions)**
 952: 
 953: Don't subscribe to dynamic state (searchParams, localStorage) if you only read it inside callbacks.
 954: 
 955: **Incorrect: subscribes to all searchParams changes**
 956: 
 957: ```tsx
 958: function ShareButton({ chatId }: { chatId: string }) {
 959:   const searchParams = useSearchParams()
 960: 
 961:   const handleShare = () => {
 962:     const ref = searchParams.get('ref')
 963:     shareChat(chatId, { ref })
 964:   }
 965: 
 966:   return <button onClick={handleShare}>Share</button>
 967: }
 968: ```
 969: 
 970: **Correct: reads on demand, no subscription**
 971: 
 972: ```tsx
 973: function ShareButton({ chatId }: { chatId: string }) {
 974:   const handleShare = () => {
 975:     const params = new URLSearchParams(window.location.search)
 976:     const ref = params.get('ref')
 977:     shareChat(chatId, { ref })
 978:   }
 979: 
 980:   return <button onClick={handleShare}>Share</button>
 981: }
 982: ```
 983: 
 984: ### 5.2 Extract to Memoized Components
 985: 
 986: **Impact: MEDIUM (enables early returns)**
 987: 
 988: Extract expensive work into memoized components to enable early returns before computation.
 989: 
 990: **Incorrect: computes avatar even when loading**
 991: 
 992: ```tsx
 993: function Profile({ user, loading }: Props) {
 994:   const avatar = useMemo(() => {
 995:     const id = computeAvatarId(user)
 996:     return <Avatar id={id} />
 997:   }, [user])
 998: 
 999:   if (loading) return <Skeleton />
1000:   return <div>{avatar}</div>
1001: }
1002: ```
1003: 
1004: **Correct: skips computation when loading**
1005: 
1006: ```tsx
1007: const UserAvatar = memo(function UserAvatar({ user }: { user: User }) {
1008:   const id = useMemo(() => computeAvatarId(user), [user])
1009:   return <Avatar id={id} />
1010: })
1011: 
1012: function Profile({ user, loading }: Props) {
1013:   if (loading) return <Skeleton />
1014:   return (
1015:     <div>
1016:       <UserAvatar user={user} />
1017:     </div>
1018:   )
1019: }
1020: ```
1021: 
1022: **Note:** If your project has [React Compiler](https://react.dev/learn/react-compiler) enabled, manual memoization with `memo()` and `useMemo()` is not necessary. The compiler automatically optimizes re-renders.
1023: 
1024: ### 5.3 Narrow Effect Dependencies
1025: 
1026: **Impact: LOW (minimizes effect re-runs)**
1027: 
1028: Specify primitive dependencies instead of objects to minimize effect re-runs.
1029: 
1030: **Incorrect: re-runs on any user field change**
1031: 
1032: ```tsx
1033: useEffect(() => {
1034:   console.log(user.id)
1035: }, [user])
1036: ```
1037: 
1038: **Correct: re-runs only when id changes**
1039: 
1040: ```tsx
1041: useEffect(() => {
1042:   console.log(user.id)
1043: }, [user.id])
1044: ```
1045: 
1046: **For derived state, compute outside effect:**
1047: 
1048: ```tsx
1049: // Incorrect: runs on width=767, 766, 765...
1050: useEffect(() => {
1051:   if (width < 768) {
1052:     enableMobileMode()
1053:   }
1054: }, [width])
1055: 
1056: // Correct: runs only on boolean transition
1057: const isMobile = width < 768
1058: useEffect(() => {
1059:   if (isMobile) {
1060:     enableMobileMode()
1061:   }
1062: }, [isMobile])
1063: ```
1064: 
1065: ### 5.4 Subscribe to Derived State
1066: 
1067: **Impact: MEDIUM (reduces re-render frequency)**
1068: 
1069: Subscribe to derived boolean state instead of continuous values to reduce re-render frequency.
1070: 
1071: **Incorrect: re-renders on every pixel change**
1072: 
1073: ```tsx
1074: function Sidebar() {
1075:   const width = useWindowWidth()  // updates continuously
1076:   const isMobile = width < 768
1077:   return <nav className={isMobile ? 'mobile' : 'desktop'}>
1078: }
1079: ```
1080: 
1081: **Correct: re-renders only when boolean changes**
1082: 
1083: ```tsx
1084: function Sidebar() {
1085:   const isMobile = useMediaQuery('(max-width: 767px)')
1086:   return <nav className={isMobile ? 'mobile' : 'desktop'}>
1087: }
1088: ```
1089: 
1090: ### 5.5 Use Functional setState Updates
1091: 
1092: **Impact: MEDIUM (prevents stale closures and unnecessary callback recreations)**
1093: 
1094: When updating state based on the current state value, use the functional update form of setState instead of directly referencing the state variable. This prevents stale closures, eliminates unnecessary dependencies, and creates stable callback references.
1095: 
1096: **Incorrect: requires state as dependency**
1097: 
1098: ```tsx
1099: function TodoList() {
1100:   const [items, setItems] = useState(initialItems)
1101:   
1102:   // Callback must depend on items, recreated on every items change
1103:   const addItems = useCallback((newItems: Item[]) => {
1104:     setItems([...items, ...newItems])
1105:   }, [items])  // ❌ items dependency causes recreations
1106:   
1107:   // Risk of stale closure if dependency is forgotten
1108:   const removeItem = useCallback((id: string) => {
1109:     setItems(items.filter(item => item.id !== id))
1110:   }, [])  // ❌ Missing items dependency - will use stale items!
1111:   
1112:   return <ItemsEditor items={items} onAdd={addItems} onRemove={removeItem} />
1113: }
1114: ```
1115: 
1116: The first callback is recreated every time `items` changes, which can cause child components to re-render unnecessarily. The second callback has a stale closure bug—it will always reference the initial `items` value.
1117: 
1118: **Correct: stable callbacks, no stale closures**
1119: 
1120: ```tsx
1121: function TodoList() {
1122:   const [items, setItems] = useState(initialItems)
1123:   
1124:   // Stable callback, never recreated
1125:   const addItems = useCallback((newItems: Item[]) => {
1126:     setItems(curr => [...curr, ...newItems])
1127:   }, [])  // ✅ No dependencies needed
1128:   
1129:   // Always uses latest state, no stale closure risk
1130:   const removeItem = useCallback((id: string) => {
1131:     setItems(curr => curr.filter(item => item.id !== id))
1132:   }, [])  // ✅ Safe and stable
1133:   
1134:   return <ItemsEditor items={items} onAdd={addItems} onRemove={removeItem} />
1135: }
1136: ```
1137: 
1138: **Benefits:**
1139: 
1140: 1. **Stable callback references** - Callbacks don't need to be recreated when state changes
1141: 
1142: 2. **No stale closures** - Always operates on the latest state value
1143: 
1144: 3. **Fewer dependencies** - Simplifies dependency arrays and reduces memory leaks
1145: 
1146: 4. **Prevents bugs** - Eliminates the most common source of React closure bugs
1147: 
1148: **When to use functional updates:**
1149: 
1150: - Any setState that depends on the current state value
1151: 
1152: - Inside useCallback/useMemo when state is needed
1153: 
1154: - Event handlers that reference state
1155: 
1156: - Async operations that update state
1157: 
1158: **When direct updates are fine:**
1159: 
1160: - Setting state to a static value: `setCount(0)`
1161: 
1162: - Setting state from props/arguments only: `setName(newName)`
1163: 
1164: - State doesn't depend on previous value
1165: 
1166: **Note:** If your project has [React Compiler](https://react.dev/learn/react-compiler) enabled, the compiler can automatically optimize some cases, but functional updates are still recommended for correctness and to prevent stale closure bugs.
1167: 
1168: ### 5.6 Use Lazy State Initialization
1169: 
1170: **Impact: MEDIUM (wasted computation on every render)**
1171: 
1172: Pass a function to `useState` for expensive initial values. Without the function form, the initializer runs on every render even though the value is only used once.
1173: 
1174: **Incorrect: runs on every render**
1175: 
1176: ```tsx
1177: function FilteredList({ items }: { items: Item[] }) {
1178:   // buildSearchIndex() runs on EVERY render, even after initialization
1179:   const [searchIndex, setSearchIndex] = useState(buildSearchIndex(items))
1180:   const [query, setQuery] = useState('')
1181:   
1182:   // When query changes, buildSearchIndex runs again unnecessarily
1183:   return <SearchResults index={searchIndex} query={query} />
1184: }
1185: 
1186: function UserProfile() {
1187:   // JSON.parse runs on every render
1188:   const [settings, setSettings] = useState(
1189:     JSON.parse(localStorage.getItem('settings') || '{}')
1190:   )
1191:   
1192:   return <SettingsForm settings={settings} onChange={setSettings} />
1193: }
1194: ```
1195: 
1196: **Correct: runs only once**
1197: 
1198: ```tsx
1199: function FilteredList({ items }: { items: Item[] }) {
1200:   // buildSearchIndex() runs ONLY on initial render
1201:   const [searchIndex, setSearchIndex] = useState(() => buildSearchIndex(items))
1202:   const [query, setQuery] = useState('')
1203:   
1204:   return <SearchResults index={searchIndex} query={query} />
1205: }
1206: 
1207: function UserProfile() {
1208:   // JSON.parse runs only on initial render
1209:   const [settings, setSettings] = useState(() => {
1210:     const stored = localStorage.getItem('settings')
1211:     return stored ? JSON.parse(stored) : {}
1212:   })
1213:   
1214:   return <SettingsForm settings={settings} onChange={setSettings} />
1215: }
1216: ```
1217: 
1218: Use lazy initialization when computing initial values from localStorage/sessionStorage, building data structures (indexes, maps), reading from the DOM, or performing heavy transformations.
1219: 
1220: For simple primitives (`useState(0)`), direct references (`useState(props.value)`), or cheap literals (`useState({})`), the function form is unnecessary.
1221: 
1222: ### 5.7 Use Transitions for Non-Urgent Updates
1223: 
1224: **Impact: MEDIUM (maintains UI responsiveness)**
1225: 
1226: Mark frequent, non-urgent state updates as transitions to maintain UI responsiveness.
1227: 
1228: **Incorrect: blocks UI on every scroll**
1229: 
1230: ```tsx
1231: function ScrollTracker() {
1232:   const [scrollY, setScrollY] = useState(0)
1233:   useEffect(() => {
1234:     const handler = () => setScrollY(window.scrollY)
1235:     window.addEventListener('scroll', handler, { passive: true })
1236:     return () => window.removeEventListener('scroll', handler)
1237:   }, [])
1238: }
1239: ```
1240: 
1241: **Correct: non-blocking updates**
1242: 
1243: ```tsx
1244: import { startTransition } from 'react'
1245: 
1246: function ScrollTracker() {
1247:   const [scrollY, setScrollY] = useState(0)
1248:   useEffect(() => {
1249:     const handler = () => {
1250:       startTransition(() => setScrollY(window.scrollY))
1251:     }
1252:     window.addEventListener('scroll', handler, { passive: true })
1253:     return () => window.removeEventListener('scroll', handler)
1254:   }, [])
1255: }
1256: ```
1257: 
1258: ---
1259: 
1260: ## 6. Rendering Performance
1261: 
1262: **Impact: MEDIUM**
1263: 
1264: Optimizing the rendering process reduces the work the browser needs to do.
1265: 
1266: ### 6.1 Animate SVG Wrapper Instead of SVG Element
1267: 
1268: **Impact: LOW (enables hardware acceleration)**
1269: 
1270: Many browsers don't have hardware acceleration for CSS3 animations on SVG elements. Wrap SVG in a `<div>` and animate the wrapper instead.
1271: 
1272: **Incorrect: animating SVG directly - no hardware acceleration**
1273: 
1274: ```tsx
1275: function LoadingSpinner() {
1276:   return (
1277:     <svg 
1278:       className="animate-spin"
1279:       width="24" 
1280:       height="24" 
1281:       viewBox="0 0 24 24"
1282:     >
1283:       <circle cx="12" cy="12" r="10" stroke="currentColor" />
1284:     </svg>
1285:   )
1286: }
1287: ```
1288: 
1289: **Correct: animating wrapper div - hardware accelerated**
1290: 
1291: ```tsx
1292: function LoadingSpinner() {
1293:   return (
1294:     <div className="animate-spin">
1295:       <svg 
1296:         width="24" 
1297:         height="24" 
1298:         viewBox="0 0 24 24"
1299:       >
1300:         <circle cx="12" cy="12" r="10" stroke="currentColor" />
1301:       </svg>
1302:     </div>
1303:   )
1304: }
1305: ```
1306: 
1307: This applies to all CSS transforms and transitions (`transform`, `opacity`, `translate`, `scale`, `rotate`). The wrapper div allows browsers to use GPU acceleration for smoother animations.
1308: 
1309: ### 6.2 CSS content-visibility for Long Lists
1310: 
1311: **Impact: HIGH (faster initial render)**
1312: 
1313: Apply `content-visibility: auto` to defer off-screen rendering.
1314: 
1315: **CSS:**
1316: 
1317: ```css
1318: .message-item {
1319:   content-visibility: auto;
1320:   contain-intrinsic-size: 0 80px;
1321: }
1322: ```
1323: 
1324: **Example:**
1325: 
1326: ```tsx
1327: function MessageList({ messages }: { messages: Message[] }) {
1328:   return (
1329:     <div className="overflow-y-auto h-screen">
1330:       {messages.map(msg => (
1331:         <div key={msg.id} className="message-item">
1332:           <Avatar user={msg.author} />
1333:           <div>{msg.content}</div>
1334:         </div>
1335:       ))}
1336:     </div>
1337:   )
1338: }
1339: ```
1340: 
1341: For 1000 messages, browser skips layout/paint for ~990 off-screen items (10× faster initial render).
1342: 
1343: ### 6.3 Hoist Static JSX Elements
1344: 
1345: **Impact: LOW (avoids re-creation)**
1346: 
1347: Extract static JSX outside components to avoid re-creation.
1348: 
1349: **Incorrect: recreates element every render**
1350: 
1351: ```tsx
1352: function LoadingSkeleton() {
1353:   return <div className="animate-pulse h-20 bg-gray-200" />
1354: }
1355: 
1356: function Container() {
1357:   return (
1358:     <div>
1359:       {loading && <LoadingSkeleton />}
1360:     </div>
1361:   )
1362: }
1363: ```
1364: 
1365: **Correct: reuses same element**
1366: 
1367: ```tsx
1368: const loadingSkeleton = (
1369:   <div className="animate-pulse h-20 bg-gray-200" />
1370: )
1371: 
1372: function Container() {
1373:   return (
1374:     <div>
1375:       {loading && loadingSkeleton}
1376:     </div>
1377:   )
1378: }
1379: ```
1380: 
1381: This is especially helpful for large and static SVG nodes, which can be expensive to recreate on every render.
1382: 
1383: **Note:** If your project has [React Compiler](https://react.dev/learn/react-compiler) enabled, the compiler automatically hoists static JSX elements and optimizes component re-renders, making manual hoisting unnecessary.
1384: 
1385: ### 6.4 Optimize SVG Precision
1386: 
1387: **Impact: LOW (reduces file size)**
1388: 
1389: Reduce SVG coordinate precision to decrease file size. The optimal precision depends on the viewBox size, but in general reducing precision should be considered.
1390: 
1391: **Incorrect: excessive precision**
1392: 
1393: ```svg
1394: <path d="M 10.293847 20.847362 L 30.938472 40.192837" />
1395: ```
1396: 
1397: **Correct: 1 decimal place**
1398: 
1399: ```svg
1400: <path d="M 10.3 20.8 L 30.9 40.2" />
1401: ```
1402: 
1403: **Automate with SVGO:**
1404: 
1405: ```bash
1406: npx svgo --precision=1 --multipass icon.svg
1407: ```
1408: 
1409: ### 6.5 Prevent Hydration Mismatch Without Flickering
1410: 
1411: **Impact: MEDIUM (avoids visual flicker and hydration errors)**
1412: 
1413: When rendering content that depends on client-side storage (localStorage, cookies), avoid both SSR breakage and post-hydration flickering by injecting a synchronous script that updates the DOM before React hydrates.
1414: 
1415: **Incorrect: breaks SSR**
1416: 
1417: ```tsx
1418: function ThemeWrapper({ children }: { children: ReactNode }) {
1419:   // localStorage is not available on server - throws error
1420:   const theme = localStorage.getItem('theme') || 'light'
1421:   
1422:   return (
1423:     <div className={theme}>
1424:       {children}
1425:     </div>
1426:   )
1427: }
1428: ```
1429: 
1430: Server-side rendering will fail because `localStorage` is undefined.
1431: 
1432: **Incorrect: visual flickering**
1433: 
1434: ```tsx
1435: function ThemeWrapper({ children }: { children: ReactNode }) {
1436:   const [theme, setTheme] = useState('light')
1437:   
1438:   useEffect(() => {
1439:     // Runs after hydration - causes visible flash
1440:     const stored = localStorage.getItem('theme')
1441:     if (stored) {
1442:       setTheme(stored)
1443:     }
1444:   }, [])
1445:   
1446:   return (
1447:     <div className={theme}>
1448:       {children}
1449:     </div>
1450:   )
1451: }
1452: ```
1453: 
1454: Component first renders with default value (`light`), then updates after hydration, causing a visible flash of incorrect content.
1455: 
1456: **Correct: no flicker, no hydration mismatch**
1457: 
1458: ```tsx
1459: function ThemeWrapper({ children }: { children: ReactNode }) {
1460:   return (
1461:     <>
1462:       <div id="theme-wrapper">
1463:         {children}
1464:       </div>
1465:       <script
1466:         dangerouslySetInnerHTML={{
1467:           __html: `
1468:             (function() {
1469:               try {
1470:                 var theme = localStorage.getItem('theme') || 'light';
1471:                 var el = document.getElementById('theme-wrapper');
1472:                 if (el) el.className = theme;
1473:               } catch (e) {}
1474:             })();
1475:           `,
1476:         }}
1477:       />
1478:     </>
1479:   )
1480: }
1481: ```
1482: 
1483: The inline script executes synchronously before showing the element, ensuring the DOM already has the correct value. No flickering, no hydration mismatch.
1484: 
1485: This pattern is especially useful for theme toggles, user preferences, authentication states, and any client-only data that should render immediately without flashing default values.
1486: 
1487: ### 6.6 Use Activity Component for Show/Hide
1488: 
1489: **Impact: MEDIUM (preserves state/DOM)**
1490: 
1491: Use React's `<Activity>` to preserve state/DOM for expensive components that frequently toggle visibility.
1492: 
1493: **Usage:**
1494: 
1495: ```tsx
1496: import { Activity } from 'react'
1497: 
1498: function Dropdown({ isOpen }: Props) {
1499:   return (
1500:     <Activity mode={isOpen ? 'visible' : 'hidden'}>
1501:       <ExpensiveMenu />
1502:     </Activity>
1503:   )
1504: }
1505: ```
1506: 
1507: Avoids expensive re-renders and state loss.
1508: 
1509: ### 6.7 Use Explicit Conditional Rendering
1510: 
1511: **Impact: LOW (prevents rendering 0 or NaN)**
1512: 
1513: Use explicit ternary operators (`? :`) instead of `&&` for conditional rendering when the condition can be `0`, `NaN`, or other falsy values that render.
1514: 
1515: **Incorrect: renders "0" when count is 0**
1516: 
1517: ```tsx
1518: function Badge({ count }: { count: number }) {
1519:   return (
1520:     <div>
1521:       {count && <span className="badge">{count}</span>}
1522:     </div>
1523:   )
1524: }
1525: 
1526: // When count = 0, renders: <div>0</div>
1527: // When count = 5, renders: <div><span class="badge">5</span></div>
1528: ```
1529: 
1530: **Correct: renders nothing when count is 0**
1531: 
1532: ```tsx
1533: function Badge({ count }: { count: number }) {
1534:   return (
1535:     <div>
1536:       {count > 0 ? <span className="badge">{count}</span> : null}
1537:     </div>
1538:   )
1539: }
1540: 
1541: // When count = 0, renders: <div></div>
1542: // When count = 5, renders: <div><span class="badge">5</span></div>
1543: ```
1544: 
1545: ---
1546: 
1547: ## 7. JavaScript Performance
1548: 
1549: **Impact: LOW-MEDIUM**
1550: 
1551: Micro-optimizations for hot paths can add up to meaningful improvements.
1552: 
1553: ### 7.1 Batch DOM CSS Changes
1554: 
1555: **Impact: MEDIUM (reduces reflows/repaints)**
1556: 
1557: Avoid changing styles one property at a time. Group multiple CSS changes together via classes or `cssText` to minimize browser reflows.
1558: 
1559: **Incorrect: multiple reflows**
1560: 
1561: ```typescript
1562: function updateElementStyles(element: HTMLElement) {
1563:   // Each line triggers a reflow
1564:   element.style.width = '100px'
1565:   element.style.height = '200px'
1566:   element.style.backgroundColor = 'blue'
1567:   element.style.border = '1px solid black'
1568: }
1569: ```
1570: 
1571: **Correct: add class - single reflow**
1572: 
1573: ```typescript
1574: // CSS file
1575: .highlighted-box {
1576:   width: 100px;
1577:   height: 200px;
1578:   background-color: blue;
1579:   border: 1px solid black;
1580: }
1581: 
1582: // JavaScript
1583: function updateElementStyles(element: HTMLElement) {
1584:   element.classList.add('highlighted-box')
1585: }
1586: ```
1587: 
1588: **Correct: change cssText - single reflow**
1589: 
1590: ```typescript
1591: function updateElementStyles(element: HTMLElement) {
1592:   element.style.cssText = `
1593:     width: 100px;
1594:     height: 200px;
1595:     background-color: blue;
1596:     border: 1px solid black;
1597:   `
1598: }
1599: ```
1600: 
1601: **React example:**
1602: 
1603: ```tsx
1604: // Incorrect: changing styles one by one
1605: function Box({ isHighlighted }: { isHighlighted: boolean }) {
1606:   const ref = useRef<HTMLDivElement>(null)
1607:   
1608:   useEffect(() => {
1609:     if (ref.current && isHighlighted) {
1610:       ref.current.style.width = '100px'
1611:       ref.current.style.height = '200px'
1612:       ref.current.style.backgroundColor = 'blue'
1613:     }
1614:   }, [isHighlighted])
1615:   
1616:   return <div ref={ref}>Content</div>
1617: }
1618: 
1619: // Correct: toggle class
1620: function Box({ isHighlighted }: { isHighlighted: boolean }) {
1621:   return (
1622:     <div className={isHighlighted ? 'highlighted-box' : ''}>
1623:       Content
1624:     </div>
1625:   )
1626: }
1627: ```
1628: 
1629: Prefer CSS classes over inline styles when possible. Classes are cached by the browser and provide better separation of concerns.
1630: 
1631: ### 7.2 Build Index Maps for Repeated Lookups
1632: 
1633: **Impact: LOW-MEDIUM (1M ops to 2K ops)**
1634: 
1635: Multiple `.find()` calls by the same key should use a Map.
1636: 
1637: **Incorrect (O(n) per lookup):**
1638: 
1639: ```typescript
1640: function processOrders(orders: Order[], users: User[]) {
1641:   return orders.map(order => ({
1642:     ...order,
1643:     user: users.find(u => u.id === order.userId)
1644:   }))
1645: }
1646: ```
1647: 
1648: **Correct (O(1) per lookup):**
1649: 
1650: ```typescript
1651: function processOrders(orders: Order[], users: User[]) {
1652:   const userById = new Map(users.map(u => [u.id, u]))
1653: 
1654:   return orders.map(order => ({
1655:     ...order,
1656:     user: userById.get(order.userId)
1657:   }))
1658: }
1659: ```
1660: 
1661: Build map once (O(n)), then all lookups are O(1).
1662: 
1663: For 1000 orders × 1000 users: 1M ops → 2K ops.
1664: 
1665: ### 7.3 Cache Property Access in Loops
1666: 
1667: **Impact: LOW-MEDIUM (reduces lookups)**
1668: 
1669: Cache object property lookups in hot paths.
1670: 
1671: **Incorrect: 3 lookups × N iterations**
1672: 
1673: ```typescript
1674: for (let i = 0; i < arr.length; i++) {
1675:   process(obj.config.settings.value)
1676: }
1677: ```
1678: 
1679: **Correct: 1 lookup total**
1680: 
1681: ```typescript
1682: const value = obj.config.settings.value
1683: const len = arr.length
1684: for (let i = 0; i < len; i++) {
1685:   process(value)
1686: }
1687: ```
1688: 
1689: ### 7.4 Cache Repeated Function Calls
1690: 
1691: **Impact: MEDIUM (avoid redundant computation)**
1692: 
1693: Use a module-level Map to cache function results when the same function is called repeatedly with the same inputs during render.
1694: 
1695: **Incorrect: redundant computation**
1696: 
1697: ```typescript
1698: function ProjectList({ projects }: { projects: Project[] }) {
1699:   return (
1700:     <div>
1701:       {projects.map(project => {
1702:         // slugify() called 100+ times for same project names
1703:         const slug = slugify(project.name)
1704:         
1705:         return <ProjectCard key={project.id} slug={slug} />
1706:       })}
1707:     </div>
1708:   )
1709: }
1710: ```
1711: 
1712: **Correct: cached results**
1713: 
1714: ```typescript
1715: // Module-level cache
1716: const slugifyCache = new Map<string, string>()
1717: 
1718: function cachedSlugify(text: string): string {
1719:   if (slugifyCache.has(text)) {
1720:     return slugifyCache.get(text)!
1721:   }
1722:   const result = slugify(text)
1723:   slugifyCache.set(text, result)
1724:   return result
1725: }
1726: 
1727: function ProjectList({ projects }: { projects: Project[] }) {
1728:   return (
1729:     <div>
1730:       {projects.map(project => {
1731:         // Computed only once per unique project name
1732:         const slug = cachedSlugify(project.name)
1733:         
1734:         return <ProjectCard key={project.id} slug={slug} />
1735:       })}
1736:     </div>
1737:   )
1738: }
1739: ```
1740: 
1741: **Simpler pattern for single-value functions:**
1742: 
1743: ```typescript
1744: let isLoggedInCache: boolean | null = null
1745: 
1746: function isLoggedIn(): boolean {
1747:   if (isLoggedInCache !== null) {
1748:     return isLoggedInCache
1749:   }
1750:   
1751:   isLoggedInCache = document.cookie.includes('auth=')
1752:   return isLoggedInCache
1753: }
1754: 
1755: // Clear cache when auth changes
1756: function onAuthChange() {
1757:   isLoggedInCache = null
1758: }
1759: ```
1760: 
1761: Use a Map (not a hook) so it works everywhere: utilities, event handlers, not just React components.
1762: 
1763: Reference: [https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast](https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast)
1764: 
1765: ### 7.5 Cache Storage API Calls
1766: 
1767: **Impact: LOW-MEDIUM (reduces expensive I/O)**
1768: 
1769: `localStorage`, `sessionStorage`, and `document.cookie` are synchronous and expensive. Cache reads in memory.
1770: 
1771: **Incorrect: reads storage on every call**
1772: 
1773: ```typescript
1774: function getTheme() {
1775:   return localStorage.getItem('theme') ?? 'light'
1776: }
1777: // Called 10 times = 10 storage reads
1778: ```
1779: 
1780: **Correct: Map cache**
1781: 
1782: ```typescript
1783: const storageCache = new Map<string, string | null>()
1784: 
1785: function getLocalStorage(key: string) {
1786:   if (!storageCache.has(key)) {
1787:     storageCache.set(key, localStorage.getItem(key))
1788:   }
1789:   return storageCache.get(key)
1790: }
1791: 
1792: function setLocalStorage(key: string, value: string) {
1793:   localStorage.setItem(key, value)
1794:   storageCache.set(key, value)  // keep cache in sync
1795: }
1796: ```
1797: 
1798: Use a Map (not a hook) so it works everywhere: utilities, event handlers, not just React components.
1799: 
1800: **Cookie caching:**
1801: 
1802: ```typescript
1803: let cookieCache: Record<string, string> | null = null
1804: 
1805: function getCookie(name: string) {
1806:   if (!cookieCache) {
1807:     cookieCache = Object.fromEntries(
1808:       document.cookie.split('; ').map(c => c.split('='))
1809:     )
1810:   }
1811:   return cookieCache[name]
1812: }
1813: ```
1814: 
1815: **Important: invalidate on external changes**
1816: 
1817: ```typescript
1818: window.addEventListener('storage', (e) => {
1819:   if (e.key) storageCache.delete(e.key)
1820: })
1821: 
1822: document.addEventListener('visibilitychange', () => {
1823:   if (document.visibilityState === 'visible') {
1824:     storageCache.clear()
1825:   }
1826: })
1827: ```
1828: 
1829: If storage can change externally (another tab, server-set cookies), invalidate cache:
1830: 
1831: ### 7.6 Combine Multiple Array Iterations
1832: 
1833: **Impact: LOW-MEDIUM (reduces iterations)**
1834: 
1835: Multiple `.filter()` or `.map()` calls iterate the array multiple times. Combine into one loop.
1836: 
1837: **Incorrect: 3 iterations**
1838: 
1839: ```typescript
1840: const admins = users.filter(u => u.isAdmin)
1841: const testers = users.filter(u => u.isTester)
1842: const inactive = users.filter(u => !u.isActive)
1843: ```
1844: 
1845: **Correct: 1 iteration**
1846: 
1847: ```typescript
1848: const admins: User[] = []
1849: const testers: User[] = []
1850: const inactive: User[] = []
1851: 
1852: for (const user of users) {
1853:   if (user.isAdmin) admins.push(user)
1854:   if (user.isTester) testers.push(user)
1855:   if (!user.isActive) inactive.push(user)
1856: }
1857: ```
1858: 
1859: ### 7.7 Early Length Check for Array Comparisons
1860: 
1861: **Impact: MEDIUM-HIGH (avoids expensive operations when lengths differ)**
1862: 
1863: When comparing arrays with expensive operations (sorting, deep equality, serialization), check lengths first. If lengths differ, the arrays cannot be equal.
1864: 
1865: In real-world applications, this optimization is especially valuable when the comparison runs in hot paths (event handlers, render loops).
1866: 
1867: **Incorrect: always runs expensive comparison**
1868: 
1869: ```typescript
1870: function hasChanges(current: string[], original: string[]) {
1871:   // Always sorts and joins, even when lengths differ
1872:   return current.sort().join() !== original.sort().join()
1873: }
1874: ```
1875: 
1876: Two O(n log n) sorts run even when `current.length` is 5 and `original.length` is 100. There is also overhead of joining the arrays and comparing the strings.
1877: 
1878: **Correct (O(1) length check first):**
1879: 
1880: ```typescript
1881: function hasChanges(current: string[], original: string[]) {
1882:   // Early return if lengths differ
1883:   if (current.length !== original.length) {
1884:     return true
1885:   }
1886:   // Only sort/join when lengths match
1887:   const currentSorted = current.toSorted()
1888:   const originalSorted = original.toSorted()
1889:   for (let i = 0; i < currentSorted.length; i++) {
1890:     if (currentSorted[i] !== originalSorted[i]) {
1891:       return true
1892:     }
1893:   }
1894:   return false
1895: }
1896: ```
1897: 
1898: This new approach is more efficient because:
1899: 
1900: - It avoids the overhead of sorting and joining the arrays when lengths differ
1901: 
1902: - It avoids consuming memory for the joined strings (especially important for large arrays)
1903: 
1904: - It avoids mutating the original arrays
1905: 
1906: - It returns early when a difference is found
1907: 
1908: ### 7.8 Early Return from Functions
1909: 
1910: **Impact: LOW-MEDIUM (avoids unnecessary computation)**
1911: 
1912: Return early when result is determined to skip unnecessary processing.
1913: 
1914: **Incorrect: processes all items even after finding answer**
1915: 
1916: ```typescript
1917: function validateUsers(users: User[]) {
1918:   let hasError = false
1919:   let errorMessage = ''
1920:   
1921:   for (const user of users) {
1922:     if (!user.email) {
1923:       hasError = true
1924:       errorMessage = 'Email required'
1925:     }
1926:     if (!user.name) {
1927:       hasError = true
1928:       errorMessage = 'Name required'
1929:     }
1930:     // Continues checking all users even after error found
1931:   }
1932:   
1933:   return hasError ? { valid: false, error: errorMessage } : { valid: true }
1934: }
1935: ```
1936: 
1937: **Correct: returns immediately on first error**
1938: 
1939: ```typescript
1940: function validateUsers(users: User[]) {
1941:   for (const user of users) {
1942:     if (!user.email) {
1943:       return { valid: false, error: 'Email required' }
1944:     }
1945:     if (!user.name) {
1946:       return { valid: false, error: 'Name required' }
1947:     }
1948:   }
1949: 
1950:   return { valid: true }
1951: }
1952: ```
1953: 
1954: ### 7.9 Hoist RegExp Creation
1955: 
1956: **Impact: LOW-MEDIUM (avoids recreation)**
1957: 
1958: Don't create RegExp inside render. Hoist to module scope or memoize with `useMemo()`.
1959: 
1960: **Incorrect: new RegExp every render**
1961: 
1962: ```tsx
1963: function Highlighter({ text, query }: Props) {
1964:   const regex = new RegExp(`(${query})`, 'gi')
1965:   const parts = text.split(regex)
1966:   return <>{parts.map((part, i) => ...)}</>
1967: }
1968: ```
1969: 
1970: **Correct: memoize or hoist**
1971: 
1972: ```tsx
1973: const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
1974: 
1975: function Highlighter({ text, query }: Props) {
1976:   const regex = useMemo(
1977:     () => new RegExp(`(${escapeRegex(query)})`, 'gi'),
1978:     [query]
1979:   )
1980:   const parts = text.split(regex)
1981:   return <>{parts.map((part, i) => ...)}</>
1982: }
1983: ```
1984: 
1985: **Warning: global regex has mutable state**
1986: 
1987: ```typescript
1988: const regex = /foo/g
1989: regex.test('foo')  // true, lastIndex = 3
1990: regex.test('foo')  // false, lastIndex = 0
1991: ```
1992: 
1993: Global regex (`/g`) has mutable `lastIndex` state:
1994: 
1995: ### 7.10 Use Loop for Min/Max Instead of Sort
1996: 
1997: **Impact: LOW (O(n) instead of O(n log n))**
1998: 
1999: Finding the smallest or largest element only requires a single pass through the array. Sorting is wasteful and slower.
2000: 
2001: **Incorrect (O(n log n) - sort to find latest):**
2002: 
2003: ```typescript
2004: interface Project {
2005:   id: string
2006:   name: string
2007:   updatedAt: number
2008: }
2009: 
2010: function getLatestProject(projects: Project[]) {
2011:   const sorted = [...projects].sort((a, b) => b.updatedAt - a.updatedAt)
2012:   return sorted[0]
2013: }
2014: ```
2015: 
2016: Sorts the entire array just to find the maximum value.
2017: 
2018: **Incorrect (O(n log n) - sort for oldest and newest):**
2019: 
2020: ```typescript
2021: function getOldestAndNewest(projects: Project[]) {
2022:   const sorted = [...projects].sort((a, b) => a.updatedAt - b.updatedAt)
2023:   return { oldest: sorted[0], newest: sorted[sorted.length - 1] }
2024: }
2025: ```
2026: 
2027: Still sorts unnecessarily when only min/max are needed.
2028: 
2029: **Correct (O(n) - single loop):**
2030: 
2031: ```typescript
2032: function getLatestProject(projects: Project[]) {
2033:   if (projects.length === 0) return null
2034:   
2035:   let latest = projects[0]
2036:   
2037:   for (let i = 1; i < projects.length; i++) {
2038:     if (projects[i].updatedAt > latest.updatedAt) {
2039:       latest = projects[i]
2040:     }
2041:   }
2042:   
2043:   return latest
2044: }
2045: 
2046: function getOldestAndNewest(projects: Project[]) {
2047:   if (projects.length === 0) return { oldest: null, newest: null }
2048:   
2049:   let oldest = projects[0]
2050:   let newest = projects[0]
2051:   
2052:   for (let i = 1; i < projects.length; i++) {
2053:     if (projects[i].updatedAt < oldest.updatedAt) oldest = projects[i]
2054:     if (projects[i].updatedAt > newest.updatedAt) newest = projects[i]
2055:   }
2056:   
2057:   return { oldest, newest }
2058: }
2059: ```
2060: 
2061: Single pass through the array, no copying, no sorting.
2062: 
2063: **Alternative: Math.min/Math.max for small arrays**
2064: 
2065: ```typescript
2066: const numbers = [5, 2, 8, 1, 9]
2067: const min = Math.min(...numbers)
2068: const max = Math.max(...numbers)
2069: ```
2070: 
2071: This works for small arrays but can be slower for very large arrays due to spread operator limitations. Use the loop approach for reliability.
2072: 
2073: ### 7.11 Use Set/Map for O(1) Lookups
2074: 
2075: **Impact: LOW-MEDIUM (O(n) to O(1))**
2076: 
2077: Convert arrays to Set/Map for repeated membership checks.
2078: 
2079: **Incorrect (O(n) per check):**
2080: 
2081: ```typescript
2082: const allowedIds = ['a', 'b', 'c', ...]
2083: items.filter(item => allowedIds.includes(item.id))
2084: ```
2085: 
2086: **Correct (O(1) per check):**
2087: 
2088: ```typescript
2089: const allowedIds = new Set(['a', 'b', 'c', ...])
2090: items.filter(item => allowedIds.has(item.id))
2091: ```
2092: 
2093: ### 7.12 Use toSorted() Instead of sort() for Immutability
2094: 
2095: **Impact: MEDIUM-HIGH (prevents mutation bugs in React state)**
2096: 
2097: `.sort()` mutates the array in place, which can cause bugs with React state and props. Use `.toSorted()` to create a new sorted array without mutation.
2098: 
2099: **Incorrect: mutates original array**
2100: 
2101: ```typescript
2102: function UserList({ users }: { users: User[] }) {
2103:   // Mutates the users prop array!
2104:   const sorted = useMemo(
2105:     () => users.sort((a, b) => a.name.localeCompare(b.name)),
2106:     [users]
2107:   )
2108:   return <div>{sorted.map(renderUser)}</div>
2109: }
2110: ```
2111: 
2112: **Correct: creates new array**
2113: 
2114: ```typescript
2115: function UserList({ users }: { users: User[] }) {
2116:   // Creates new sorted array, original unchanged
2117:   const sorted = useMemo(
2118:     () => users.toSorted((a, b) => a.name.localeCompare(b.name)),
2119:     [users]
2120:   )
2121:   return <div>{sorted.map(renderUser)}</div>
2122: }
2123: ```
2124: 
2125: **Why this matters in React:**
2126: 
2127: 1. Props/state mutations break React's immutability model - React expects props and state to be treated as read-only
2128: 
2129: 2. Causes stale closure bugs - Mutating arrays inside closures (callbacks, effects) can lead to unexpected behavior
2130: 
2131: **Browser support: fallback for older browsers**
2132: 
2133: ```typescript
2134: // Fallback for older browsers
2135: const sorted = [...items].sort((a, b) => a.value - b.value)
2136: ```
2137: 
2138: `.toSorted()` is available in all modern browsers (Chrome 110+, Safari 16+, Firefox 115+, Node.js 20+). For older environments, use spread operator:
2139: 
2140: **Other immutable array methods:**
2141: 
2142: - `.toSorted()` - immutable sort
2143: 
2144: - `.toReversed()` - immutable reverse
2145: 
2146: - `.toSpliced()` - immutable splice
2147: 
2148: - `.with()` - immutable element replacement
2149: 
2150: ---
2151: 
2152: ## 8. Advanced Patterns
2153: 
2154: **Impact: LOW**
2155: 
2156: Advanced patterns for specific cases that require careful implementation.
2157: 
2158: ### 8.1 Store Event Handlers in Refs
2159: 
2160: **Impact: LOW (stable subscriptions)**
2161: 
2162: Store callbacks in refs when used in effects that shouldn't re-subscribe on callback changes.
2163: 
2164: **Incorrect: re-subscribes on every render**
2165: 
2166: ```tsx
2167: function useWindowEvent(event: string, handler: () => void) {
2168:   useEffect(() => {
2169:     window.addEventListener(event, handler)
2170:     return () => window.removeEventListener(event, handler)
2171:   }, [event, handler])
2172: }
2173: ```
2174: 
2175: **Correct: stable subscription**
2176: 
2177: ```tsx
2178: import { useEffectEvent } from 'react'
2179: 
2180: function useWindowEvent(event: string, handler: () => void) {
2181:   const onEvent = useEffectEvent(handler)
2182: 
2183:   useEffect(() => {
2184:     window.addEventListener(event, onEvent)
2185:     return () => window.removeEventListener(event, onEvent)
2186:   }, [event])
2187: }
2188: ```
2189: 
2190: **Alternative: use `useEffectEvent` if you're on latest React:**
2191: 
2192: `useEffectEvent` provides a cleaner API for the same pattern: it creates a stable function reference that always calls the latest version of the handler.
2193: 
2194: ### 8.2 useLatest for Stable Callback Refs
2195: 
2196: **Impact: LOW (prevents effect re-runs)**
2197: 
2198: Access latest values in callbacks without adding them to dependency arrays. Prevents effect re-runs while avoiding stale closures.
2199: 
2200: **Implementation:**
2201: 
2202: ```typescript
2203: function useLatest<T>(value: T) {
2204:   const ref = useRef(value)
2205:   useEffect(() => {
2206:     ref.current = value
2207:   }, [value])
2208:   return ref
2209: }
2210: ```
2211: 
2212: **Incorrect: effect re-runs on every callback change**
2213: 
2214: ```tsx
2215: function SearchInput({ onSearch }: { onSearch: (q: string) => void }) {
2216:   const [query, setQuery] = useState('')
2217: 
2218:   useEffect(() => {
2219:     const timeout = setTimeout(() => onSearch(query), 300)
2220:     return () => clearTimeout(timeout)
2221:   }, [query, onSearch])
2222: }
2223: ```
2224: 
2225: **Correct: stable effect, fresh callback**
2226: 
2227: ```tsx
2228: function SearchInput({ onSearch }: { onSearch: (q: string) => void }) {
2229:   const [query, setQuery] = useState('')
2230:   const onSearchRef = useLatest(onSearch)
2231: 
2232:   useEffect(() => {
2233:     const timeout = setTimeout(() => onSearchRef.current(query), 300)
2234:     return () => clearTimeout(timeout)
2235:   }, [query])
2236: }
2237: ```
2238: 
2239: ---
2240: 
2241: ## References
2242: 
2243: 1. [https://react.dev](https://react.dev)
2244: 2. [https://nextjs.org](https://nextjs.org)
2245: 3. [https://swr.vercel.app](https://swr.vercel.app)
2246: 4. [https://github.com/shuding/better-all](https://github.com/shuding/better-all)
2247: 5. [https://github.com/isaacs/node-lru-cache](https://github.com/isaacs/node-lru-cache)
2248: 6. [https://vercel.com/blog/how-we-optimized-package-imports-in-next-js](https://vercel.com/blog/how-we-optimized-package-imports-in-next-js)
2249: 7. [https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast](https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast)
````

## File: guides/react-best-practices/GUIDE.md
````markdown
  1: # Vercel React Best Practices
  2: 
  3: Comprehensive performance optimization guide for React and Next.js applications, maintained by Vercel. Contains 45 rules across 8 categories, prioritized by impact to guide automated refactoring and code generation.
  4: 
  5: ## When to Use
  6: Reference these guidelines when:
  7: - Writing new React components or Next.js pages
  8: - Implementing data fetching (client or server-side)
  9: - Reviewing code for performance issues
 10: - Refactoring existing React/Next.js code
 11: - Optimizing bundle size or load times
 12: 
 13: ## Rule Categories by Priority
 14: 
 15: | Priority | Category | Impact | Prefix |
 16: |----------|----------|--------|--------|
 17: | 1 | Eliminating Waterfalls | CRITICAL | `async-` |
 18: | 2 | Bundle Size Optimization | CRITICAL | `bundle-` |
 19: | 3 | Server-Side Performance | HIGH | `server-` |
 20: | 4 | Client-Side Data Fetching | MEDIUM-HIGH | `client-` |
 21: | 5 | Re-render Optimization | MEDIUM | `rerender-` |
 22: | 6 | Rendering Performance | MEDIUM | `rendering-` |
 23: | 7 | JavaScript Performance | LOW-MEDIUM | `js-` |
 24: | 8 | Advanced Patterns | LOW | `advanced-` |
 25: 
 26: ## Quick Reference
 27: 
 28: ### 1. Eliminating Waterfalls (CRITICAL)
 29: 
 30: - `async-defer-await` - Move await into branches where actually used
 31: - `async-parallel` - Use Promise.all() for independent operations
 32: - `async-dependencies` - Use better-all for partial dependencies
 33: - `async-api-routes` - Start promises early, await late in API routes
 34: - `async-suspense-boundaries` - Use Suspense to stream content
 35: 
 36: ### 2. Bundle Size Optimization (CRITICAL)
 37: 
 38: - `bundle-barrel-imports` - Import directly, avoid barrel files
 39: - `bundle-dynamic-imports` - Use next/dynamic for heavy components
 40: - `bundle-defer-third-party` - Load analytics/logging after hydration
 41: - `bundle-conditional` - Load modules only when feature is activated
 42: - `bundle-preload` - Preload on hover/focus for perceived speed
 43: 
 44: ### 3. Server-Side Performance (HIGH)
 45: 
 46: - `server-cache-react` - Use React.cache() for per-request deduplication
 47: - `server-cache-lru` - Use LRU cache for cross-request caching
 48: - `server-serialization` - Minimize data passed to client components
 49: - `server-parallel-fetching` - Restructure components to parallelize fetches
 50: - `server-after-nonblocking` - Use after() for non-blocking operations
 51: 
 52: ### 4. Client-Side Data Fetching (MEDIUM-HIGH)
 53: 
 54: - `client-swr-dedup` - Use SWR for automatic request deduplication
 55: - `client-event-listeners` - Deduplicate global event listeners
 56: 
 57: ### 5. Re-render Optimization (MEDIUM)
 58: 
 59: - `rerender-defer-reads` - Don't subscribe to state only used in callbacks
 60: - `rerender-memo` - Extract expensive work into memoized components
 61: - `rerender-dependencies` - Use primitive dependencies in effects
 62: - `rerender-derived-state` - Subscribe to derived booleans, not raw values
 63: - `rerender-functional-setstate` - Use functional setState for stable callbacks
 64: - `rerender-lazy-state-init` - Pass function to useState for expensive values
 65: - `rerender-transitions` - Use startTransition for non-urgent updates
 66: 
 67: ### 6. Rendering Performance (MEDIUM)
 68: 
 69: - `rendering-animate-svg-wrapper` - Animate div wrapper, not SVG element
 70: - `rendering-content-visibility` - Use content-visibility for long lists
 71: - `rendering-hoist-jsx` - Extract static JSX outside components
 72: - `rendering-svg-precision` - Reduce SVG coordinate precision
 73: - `rendering-hydration-no-flicker` - Use inline script for client-only data
 74: - `rendering-activity` - Use Activity component for show/hide
 75: - `rendering-conditional-render` - Use ternary, not && for conditionals
 76: 
 77: ### 7. JavaScript Performance (LOW-MEDIUM)
 78: 
 79: - `js-batch-dom-css` - Group CSS changes via classes or cssText
 80: - `js-index-maps` - Build Map for repeated lookups
 81: - `js-cache-property-access` - Cache object properties in loops
 82: - `js-cache-function-results` - Cache function results in module-level Map
 83: - `js-cache-storage` - Cache localStorage/sessionStorage reads
 84: - `js-combine-iterations` - Combine multiple filter/map into one loop
 85: - `js-length-check-first` - Check array length before expensive comparison
 86: - `js-early-exit` - Return early from functions
 87: - `js-hoist-regexp` - Hoist RegExp creation outside loops
 88: - `js-min-max-loop` - Use loop for min/max instead of sort
 89: - `js-set-map-lookups` - Use Set/Map for O(1) lookups
 90: - `js-tosorted-immutable` - Use toSorted() for immutability
 91: 
 92: ### 8. Advanced Patterns (LOW)
 93: 
 94: - `advanced-event-handler-refs` - Store event handlers in refs
 95: - `advanced-use-latest` - useLatest for stable callback refs
 96: 
 97: ## How to Use
 98: 
 99: Read individual rule files for detailed explanations and code examples:
100: 
101: ```
102: rules/async-parallel.md
103: rules/bundle-barrel-imports.md
104: rules/_sections.md
105: ```
106: 
107: Each rule file contains:
108: - Brief explanation of why it matters
109: - Incorrect code example with explanation
110: - Correct code example with explanation
111: - Additional context and references
112: 
113: ## Full Compiled Document
114: 
115: For the complete guide with all rules expanded: `AGENTS.md`
116: 
117: ### When to Use
118: This skill is applicable to execute the workflow or actions described in the overview.
119: 
120: ## Limitations
121: - Use this skill only when the task clearly matches the scope described above.
122: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
123: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/react-best-practices/metadata.json
````json
 1: {
 2:   "version": "0.1.0",
 3:   "organization": "Vercel Engineering",
 4:   "date": "January 2026",
 5:   "abstract": "Comprehensive performance optimization guide for React and Next.js applications, designed for AI agents and LLMs. Contains 40+ rules across 8 categories, prioritized by impact from critical (eliminating waterfalls, reducing bundle size) to incremental (advanced patterns). Each rule includes detailed explanations, real-world examples comparing incorrect vs. correct implementations, and specific impact metrics to guide automated refactoring and code generation.",
 6:   "references": [
 7:     "https://react.dev",
 8:     "https://nextjs.org",
 9:     "https://swr.vercel.app",
10:     "https://github.com/shuding/better-all",
11:     "https://github.com/isaacs/node-lru-cache",
12:     "https://vercel.com/blog/how-we-optimized-package-imports-in-next-js",
13:     "https://vercel.com/blog/how-we-made-the-vercel-dashboard-twice-as-fast"
14:   ]
15: }
````

## File: guides/react-best-practices/README.md
````markdown
  1: # React Best Practices
  2: 
  3: A structured repository for creating and maintaining React Best Practices optimized for agents and LLMs.
  4: 
  5: ## Structure
  6: 
  7: - `rules/` - Individual rule files (one per rule)
  8:   - `_sections.md` - Section metadata (titles, impacts, descriptions)
  9:   - `_template.md` - Template for creating new rules
 10:   - `area-description.md` - Individual rule files
 11: - `src/` - Build scripts and utilities
 12: - `metadata.json` - Document metadata (version, organization, abstract)
 13: - __`AGENTS.md`__ - Compiled output (generated)
 14: - __`test-cases.json`__ - Test cases for LLM evaluation (generated)
 15: 
 16: ## Getting Started
 17: 
 18: 1. Install dependencies:
 19:    ```bash
 20:    pnpm install
 21:    ```
 22: 
 23: 2. Build AGENTS.md from rules:
 24:    ```bash
 25:    pnpm build
 26:    ```
 27: 
 28: 3. Validate rule files:
 29:    ```bash
 30:    pnpm validate
 31:    ```
 32: 
 33: 4. Extract test cases:
 34:    ```bash
 35:    pnpm extract-tests
 36:    ```
 37: 
 38: ## Creating a New Rule
 39: 
 40: 1. Copy `rules/_template.md` to `rules/area-description.md`
 41: 2. Choose the appropriate area prefix:
 42:    - `async-` for Eliminating Waterfalls (Section 1)
 43:    - `bundle-` for Bundle Size Optimization (Section 2)
 44:    - `server-` for Server-Side Performance (Section 3)
 45:    - `client-` for Client-Side Data Fetching (Section 4)
 46:    - `rerender-` for Re-render Optimization (Section 5)
 47:    - `rendering-` for Rendering Performance (Section 6)
 48:    - `js-` for JavaScript Performance (Section 7)
 49:    - `advanced-` for Advanced Patterns (Section 8)
 50: 3. Fill in the frontmatter and content
 51: 4. Ensure you have clear examples with explanations
 52: 5. Run `pnpm build` to regenerate AGENTS.md and test-cases.json
 53: 
 54: ## Rule File Structure
 55: 
 56: Each rule file should follow this structure:
 57: 
 58: ```markdown
 59: ---
 60: title: Rule Title Here
 61: impact: MEDIUM
 62: impactDescription: Optional description
 63: tags: tag1, tag2, tag3
 64: ---
 65: 
 66: ## Rule Title Here
 67: 
 68: Brief explanation of the rule and why it matters.
 69: 
 70: **Incorrect (description of what's wrong):**
 71: 
 72: ```typescript
 73: // Bad code example
 74: ```
 75: 
 76: **Correct (description of what's right):**
 77: 
 78: ```typescript
 79: // Good code example
 80: ```
 81: 
 82: Optional explanatory text after examples.
 83: 
 84: Reference: [Link](https://example.com)
 85: 
 86: ## File Naming Convention
 87: 
 88: - Files starting with `_` are special (excluded from build)
 89: - Rule files: `area-description.md` (e.g., `async-parallel.md`)
 90: - Section is automatically inferred from filename prefix
 91: - Rules are sorted alphabetically by title within each section
 92: - IDs (e.g., 1.1, 1.2) are auto-generated during build
 93: 
 94: ## Impact Levels
 95: 
 96: - `CRITICAL` - Highest priority, major performance gains
 97: - `HIGH` - Significant performance improvements
 98: - `MEDIUM-HIGH` - Moderate-high gains
 99: - `MEDIUM` - Moderate performance improvements
100: - `LOW-MEDIUM` - Low-medium gains
101: - `LOW` - Incremental improvements
102: 
103: ## Scripts
104: 
105: - `pnpm build` - Compile rules into AGENTS.md
106: - `pnpm validate` - Validate all rule files
107: - `pnpm extract-tests` - Extract test cases for LLM evaluation
108: - `pnpm dev` - Build and validate
109: 
110: ## Contributing
111: 
112: When adding or modifying rules:
113: 
114: 1. Use the correct filename prefix for your section
115: 2. Follow the `_template.md` structure
116: 3. Include clear bad/good examples with explanations
117: 4. Add appropriate tags
118: 5. Run `pnpm build` to regenerate AGENTS.md and test-cases.json
119: 6. Rules are automatically sorted by title - no need to manage numbers!
120: 
121: ## Acknowledgments
122: 
123: Originally created by [@shuding](https://x.com/shuding) at [Vercel](https://vercel.com).
````

## File: guides/react-component-performance/agents/openai.yaml
````yaml
1: interface:
2:   display_name: "React Component Performance"
3:   short_description: "Profile and fix React render issues"
4:   default_prompt: "Use $react-component-performance to analyze and improve this React component's rendering performance."
````

## File: guides/react-component-performance/references/examples.md
````markdown
 1: # Examples
 2: 
 3: ## Isolate a ticking timer from a long list
 4: 
 5: **Scenario:** A message list re-renders every second because a timer (`elapsedMs`) lives in the parent component. This causes visible jank on large lists.
 6: 
 7: **Goal:** Keep UI identical but limit re-renders to the timer area.
 8: 
 9: **Before (problematic pattern):**
10: 
11: ```tsx
12: function Messages({ items, isThinking, processingStartedAt }) {
13:   const [elapsedMs, setElapsedMs] = useState(0);
14: 
15:   useEffect(() => {
16:     if (!isThinking || !processingStartedAt) {
17:       setElapsedMs(0);
18:       return;
19:     }
20:     setElapsedMs(Date.now() - processingStartedAt);
21:     const interval = window.setInterval(() => {
22:       setElapsedMs(Date.now() - processingStartedAt);
23:     }, 1000);
24:     return () => window.clearInterval(interval);
25:   }, [isThinking, processingStartedAt]);
26: 
27:   return (
28:     <div>
29:       {items.map((item) => (
30:         <MessageRow key={item.id} item={item} />
31:       ))}
32:       <div>{formatDurationMs(elapsedMs)}</div>
33:     </div>
34:   );
35: }
36: ```
37: 
38: **After (isolated ticking state):**
39: 
40: ```tsx
41: type WorkingIndicatorProps = {
42:   isThinking: boolean;
43:   processingStartedAt?: number | null;
44: };
45: 
46: const WorkingIndicator = memo(function WorkingIndicator({
47:   isThinking,
48:   processingStartedAt = null,
49: }: WorkingIndicatorProps) {
50:   const [elapsedMs, setElapsedMs] = useState(0);
51: 
52:   useEffect(() => {
53:     if (!isThinking || !processingStartedAt) {
54:       setElapsedMs(0);
55:       return;
56:     }
57:     setElapsedMs(Date.now() - processingStartedAt);
58:     const interval = window.setInterval(() => {
59:       setElapsedMs(Date.now() - processingStartedAt);
60:     }, 1000);
61:     return () => window.clearInterval(interval);
62:   }, [isThinking, processingStartedAt]);
63: 
64:   return <div>{formatDurationMs(elapsedMs)}</div>;
65: });
66: 
67: function Messages({ items, isThinking, processingStartedAt }) {
68:   return (
69:     <div>
70:       {items.map((item) => (
71:         <MessageRow key={item.id} item={item} />
72:       ))}
73:       <WorkingIndicator
74:         isThinking={isThinking}
75:         processingStartedAt={processingStartedAt}
76:       />
77:     </div>
78:   );
79: }
80: ```
81: 
82: **Why it helps:** Only the `WorkingIndicator` subtree re-renders every second. The list remains stable unless its props change.
83: 
84: **Optional follow-ups:**
85: 
86: - Wrap `MessageRow` in `memo` if props are stable.
87: - Use `useCallback` for handlers passed to rows to avoid re-render churn.
88: - Consider list virtualization if the list is very large.
````

## File: guides/react-component-performance/GUIDE.md
````markdown
  1: # React Component Performance
  2: 
  3: ## Overview
  4: 
  5: Identify render hotspots, isolate expensive updates, and apply targeted optimizations without changing UI behavior.
  6: 
  7: ## When to Use
  8: - When the user asks to profile or improve a slow React component.
  9: - When you need to reduce re-renders, list lag, or expensive render work in React UI.
 10: 
 11: ## Workflow
 12: 
 13: 1. Reproduce or describe the slowdown.
 14: 2. Identify what triggers re-renders (state updates, props churn, effects).
 15: 3. Isolate fast-changing state from heavy subtrees.
 16: 4. Stabilize props and handlers; memoize where it pays off.
 17: 5. Reduce expensive work (computation, DOM size, list length).
 18: 6. **Validate**: open React DevTools Profiler → record the interaction → inspect the Flamegraph for components rendering longer than ~16 ms → compare against a pre-optimization baseline recording.
 19: 
 20: ## Checklist
 21: 
 22: - Measure: use React DevTools Profiler or log renders; capture baseline.
 23: - Find churn: identify state updated on a timer, scroll, input, or animation.
 24: - Split: move ticking state into a child; keep heavy lists static.
 25: - Memoize: wrap leaf rows with `memo` only when props are stable.
 26: - Stabilize props: use `useCallback`/`useMemo` for handlers and derived values.
 27: - Avoid derived work in render: precompute, or compute inside memoized helpers.
 28: - Control list size: window/virtualize long lists; avoid rendering hidden items.
 29: - Keys: ensure stable keys; avoid index when order can change.
 30: - Effects: verify dependency arrays; avoid effects that re-run on every render.
 31: - Style/layout: watch for expensive layout thrash or large Markdown/diff renders.
 32: 
 33: ## Optimization Patterns
 34: 
 35: ### Isolate ticking state
 36: 
 37: Move a timer or animation counter into a child so the parent list never re-renders on each tick.
 38: 
 39: ```tsx
 40: // ❌ Before – entire parent (and list) re-renders every second
 41: function Dashboard({ items }: { items: Item[] }) {
 42:   const [tick, setTick] = useState(0);
 43:   useEffect(() => {
 44:     const id = setInterval(() => setTick(t => t + 1), 1000);
 45:     return () => clearInterval(id);
 46:   }, []);
 47:   return (
 48:     <>
 49:       <Clock tick={tick} />
 50:       <ExpensiveList items={items} /> {/* re-renders every second */}
 51:     </>
 52:   );
 53: }
 54: 
 55: // ✅ After – only <Clock> re-renders; list is untouched
 56: function Clock() {
 57:   const [tick, setTick] = useState(0);
 58:   useEffect(() => {
 59:     const id = setInterval(() => setTick(t => t + 1), 1000);
 60:     return () => clearInterval(id);
 61:   }, []);
 62:   return <span>{tick}s</span>;
 63: }
 64: 
 65: function Dashboard({ items }: { items: Item[] }) {
 66:   return (
 67:     <>
 68:       <Clock />
 69:       <ExpensiveList items={items} />
 70:     </>
 71:   );
 72: }
 73: ```
 74: 
 75: ### Stabilize callbacks with `useCallback` + `memo`
 76: 
 77: ```tsx
 78: // ❌ Before – new handler reference on every render busts Row memo
 79: function List({ items }: { items: Item[] }) {
 80:   const handleClick = (id: string) => console.log(id); // new ref each render
 81:   return items.map(item => <Row key={item.id} item={item} onClick={handleClick} />);
 82: }
 83: 
 84: // ✅ After – stable handler; Row only re-renders when its own item changes
 85: const Row = memo(({ item, onClick }: RowProps) => (
 86:   <li onClick={() => onClick(item.id)}>{item.name}</li>
 87: ));
 88: 
 89: function List({ items }: { items: Item[] }) {
 90:   const handleClick = useCallback((id: string) => console.log(id), []);
 91:   return items.map(item => <Row key={item.id} item={item} onClick={handleClick} />);
 92: }
 93: ```
 94: 
 95: ### Prefer derived data outside render
 96: 
 97: ```tsx
 98: // ❌ Before – recomputes on every render
 99: function Summary({ orders }: { orders: Order[] }) {
100:   const total = orders.reduce((sum, o) => sum + o.amount, 0); // runs every render
101:   return <p>Total: {total}</p>;
102: }
103: 
104: // ✅ After – recomputes only when orders changes
105: function Summary({ orders }: { orders: Order[] }) {
106:   const total = useMemo(() => orders.reduce((sum, o) => sum + o.amount, 0), [orders]);
107:   return <p>Total: {total}</p>;
108: }
109: ```
110: 
111: ### Additional patterns
112: 
113: - **Split rows**: extract list rows into memoized components with narrow props.
114: - **Defer heavy rendering**: lazy-render or collapse expensive content until expanded.
115: 
116: ## Profiling Validation Steps
117: 
118: 1. Open **React DevTools → Profiler** tab.
119: 2. Click **Record**, perform the slow interaction, then **Stop**.
120: 3. Switch to **Flamegraph** view; any bar labeled with a component and time > ~16 ms is a candidate.
121: 4. Use **Ranked chart** to sort by self render time and target the top offenders.
122: 5. Apply one optimization at a time, re-record, and compare render counts and durations against the baseline.
123: 
124: ## Example Reference
125: 
126: Load `references/examples.md` when the user wants a concrete refactor example.
127: 
128: ## Limitations
129: - Use this skill only when the task clearly matches the scope described above.
130: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
131: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/react-flow-architect/GUIDE.md
````markdown
  1: # ReactFlow Architect
  2: 
  3: Build production-ready ReactFlow applications with hierarchical navigation, performance optimization, and advanced state management.
  4: 
  5: ## Quick Start
  6: 
  7: Create basic interactive graph:
  8: 
  9: ```tsx
 10: import ReactFlow, { Node, Edge } from "reactflow";
 11: 
 12: const nodes: Node[] = [
 13:   { id: "1", position: { x: 0, y: 0 }, data: { label: "Node 1" } },
 14:   { id: "2", position: { x: 100, y: 100 }, data: { label: "Node 2" } },
 15: ];
 16: 
 17: const edges: Edge[] = [{ id: "e1-2", source: "1", target: "2" }];
 18: 
 19: export default function Graph() {
 20:   return <ReactFlow nodes={nodes} edges={edges} />;
 21: }
 22: ```
 23: 
 24: ## Core Patterns
 25: 
 26: ### Hierarchical Tree Navigation
 27: 
 28: Build expandable/collapsible tree structures with parent-child relationships.
 29: 
 30: #### Node Schema
 31: 
 32: ```typescript
 33: interface TreeNode extends Node {
 34:   data: {
 35:     label: string;
 36:     level: number;
 37:     hasChildren: boolean;
 38:     isExpanded: boolean;
 39:     childCount: number;
 40:     category: "root" | "category" | "process" | "detail";
 41:   };
 42: }
 43: ```
 44: 
 45: #### Incremental Node Building
 46: 
 47: ```typescript
 48: const buildVisibleNodes = useCallback(
 49:   (allNodes: TreeNode[], expandedIds: Set<string>, otherDeps: any[]) => {
 50:     const visibleNodes = new Map<string, TreeNode>();
 51:     const visibleEdges = new Map<string, TreeEdge>();
 52: 
 53:     // Start with root nodes
 54:     const rootNodes = allNodes.filter((n) => n.data.level === 0);
 55: 
 56:     // Recursively add visible nodes
 57:     const addVisibleChildren = (node: TreeNode) => {
 58:       visibleNodes.set(node.id, node);
 59: 
 60:       if (expandedIds.has(node.id)) {
 61:         const children = allNodes.filter((n) => n.parentNode === node.id);
 62:         children.forEach((child) => addVisibleChildren(child));
 63:       }
 64:     };
 65: 
 66:     rootNodes.forEach((root) => addVisibleChildren(root));
 67: 
 68:     return {
 69:       nodes: Array.from(visibleNodes.values()),
 70:       edges: Array.from(visibleEdges.values()),
 71:     };
 72:   },
 73:   [],
 74: );
 75: ```
 76: 
 77: ### Performance Optimization
 78: 
 79: Handle large datasets with incremental rendering and memoization.
 80: 
 81: #### Incremental Rendering
 82: 
 83: ```typescript
 84: const useIncrementalGraph = (
 85:   allNodes: Node[],
 86:   allEdges: Edge[],
 87:   expandedList: string[],
 88: ) => {
 89:   const prevExpandedListRef = useRef<Set<string>>(new Set());
 90:   const prevOtherDepsRef = useRef<any[]>([]);
 91: 
 92:   const { visibleNodes, visibleEdges } = useMemo(() => {
 93:     const currentExpandedSet = new Set(expandedList);
 94:     const prevExpandedSet = prevExpandedListRef.current;
 95: 
 96:     // Check if expanded list changed
 97:     const expandedChanged = !areSetsEqual(currentExpandedSet, prevExpandedSet);
 98: 
 99:     // Check if other dependencies changed
100:     const otherDepsChanged = !arraysEqual(otherDeps, prevOtherDepsRef.current);
101: 
102:     if (expandedChanged && !otherDepsChanged) {
103:       // Only expanded list changed - incremental update
104:       return buildIncrementalUpdate(
105:         cachedVisibleNodesRef.current,
106:         cachedVisibleEdgesRef.current,
107:         allNodes,
108:         allEdges,
109:         currentExpandedSet,
110:         prevExpandedSet,
111:       );
112:     } else {
113:       // Full rebuild needed
114:       return buildFullGraph(allNodes, allEdges, currentExpandedSet);
115:     }
116:   }, [allNodes, allEdges, expandedList, ...otherDeps]);
117: 
118:   return { visibleNodes, visibleEdges };
119: };
120: ```
121: 
122: #### Memoization Patterns
123: 
124: ```typescript
125: // Memoize node components to prevent unnecessary re-renders
126: const ProcessNode = memo(({ data, selected }: NodeProps) => {
127:   return (
128:     <div className={`process-node ${selected ? 'selected' : ''}`}>
129:       {data.label}
130:     </div>
131:   );
132: }, (prevProps, nextProps) => {
133:   // Custom comparison function
134:   return (
135:     prevProps.data.label === nextProps.data.label &&
136:     prevProps.selected === nextProps.selected &&
137:     prevProps.data.isExpanded === nextProps.data.isExpanded
138:   );
139: });
140: 
141: // Memoize edge calculations
142: const styledEdges = useMemo(() => {
143:   return edges.map(edge => ({
144:     ...edge,
145:     style: {
146:       ...edge.style,
147:       strokeWidth: selectedEdgeId === edge.id ? 3 : 2,
148:       stroke: selectedEdgeId === edge.id ? '#3b82f6' : '#94a3b8',
149:     },
150:     animated: selectedEdgeId === edge.id,
151:   }));
152: }, [edges, selectedEdgeId]);
153: ```
154: 
155: ### State Management
156: 
157: Complex node/edge state patterns with undo/redo and persistence.
158: 
159: #### Reducer Pattern
160: 
161: ```typescript
162: type GraphAction =
163:   | { type: "SELECT_NODE"; payload: string }
164:   | { type: "SELECT_EDGE"; payload: string }
165:   | { type: "TOGGLE_EXPAND"; payload: string }
166:   | { type: "UPDATE_NODES"; payload: Node[] }
167:   | { type: "UPDATE_EDGES"; payload: Edge[] }
168:   | { type: "UNDO" }
169:   | { type: "REDO" };
170: 
171: const graphReducer = (state: GraphState, action: GraphAction): GraphState => {
172:   switch (action.type) {
173:     case "SELECT_NODE":
174:       return {
175:         ...state,
176:         selectedNodeId: action.payload,
177:         selectedEdgeId: null,
178:       };
179: 
180:     case "TOGGLE_EXPAND":
181:       const newExpanded = new Set(state.expandedNodeIds);
182:       if (newExpanded.has(action.payload)) {
183:         newExpanded.delete(action.payload);
184:       } else {
185:         newExpanded.add(action.payload);
186:       }
187:       return {
188:         ...state,
189:         expandedNodeIds: newExpanded,
190:         isDirty: true,
191:       };
192: 
193:     default:
194:       return state;
195:   }
196: };
197: ```
198: 
199: #### History Management
200: 
201: ```typescript
202: const useHistoryManager = (
203:   state: GraphState,
204:   dispatch: Dispatch<GraphAction>,
205: ) => {
206:   const canUndo = state.historyIndex > 0;
207:   const canRedo = state.historyIndex < state.history.length - 1;
208: 
209:   const undo = useCallback(() => {
210:     if (canUndo) {
211:       const newIndex = state.historyIndex - 1;
212:       const historyEntry = state.history[newIndex];
213: 
214:       dispatch({
215:         type: "RESTORE_FROM_HISTORY",
216:         payload: {
217:           ...historyEntry,
218:           historyIndex: newIndex,
219:         },
220:       });
221:     }
222:   }, [canUndo, state.historyIndex, state.history]);
223: 
224:   const saveToHistory = useCallback(() => {
225:     dispatch({ type: "SAVE_TO_HISTORY" });
226:   }, [dispatch]);
227: 
228:   return { canUndo, canRedo, undo, redo, saveToHistory };
229: };
230: ```
231: 
232: ## Advanced Features
233: 
234: ### Auto-Layout Integration
235: 
236: Integrate Dagre for automatic graph layout:
237: 
238: ```typescript
239: import dagre from "dagre";
240: 
241: const layoutOptions = {
242:   rankdir: "TB", // Top to Bottom
243:   nodesep: 100, // Node separation
244:   ranksep: 150, // Rank separation
245:   marginx: 50,
246:   marginy: 50,
247:   edgesep: 10,
248: };
249: 
250: const applyLayout = (nodes: Node[], edges: Edge[]) => {
251:   const g = new dagre.graphlib.Graph();
252:   g.setGraph(layoutOptions);
253:   g.setDefaultEdgeLabel(() => ({}));
254: 
255:   // Add nodes to graph
256:   nodes.forEach((node) => {
257:     g.setNode(node.id, { width: 200, height: 100 });
258:   });
259: 
260:   // Add edges to graph
261:   edges.forEach((edge) => {
262:     g.setEdge(edge.source, edge.target);
263:   });
264: 
265:   // Calculate layout
266:   dagre.layout(g);
267: 
268:   // Apply positions
269:   return nodes.map((node) => ({
270:     ...node,
271:     position: {
272:       x: g.node(node.id).x - 100,
273:       y: g.node(node.id).y - 50,
274:     },
275:   }));
276: };
277: 
278: // Debounce layout calculations
279: const debouncedLayout = useMemo(() => debounce(applyLayout, 150), []);
280: ```
281: 
282: ### Focus Mode
283: 
284: Isolate selected nodes and their direct connections:
285: 
286: ```typescript
287: const useFocusMode = (
288:   selectedNodeId: string,
289:   allNodes: Node[],
290:   allEdges: Edge[],
291: ) => {
292:   return useMemo(() => {
293:     if (!selectedNodeId) return { nodes: allNodes, edges: allEdges };
294: 
295:     // Get direct connections
296:     const connectedNodeIds = new Set([selectedNodeId]);
297:     const focusedEdges: Edge[] = [];
298: 
299:     allEdges.forEach((edge) => {
300:       if (edge.source === selectedNodeId || edge.target === selectedNodeId) {
301:         focusedEdges.push(edge);
302:         connectedNodeIds.add(edge.source);
303:         connectedNodeIds.add(edge.target);
304:       }
305:     });
306: 
307:     // Get connected nodes
308:     const focusedNodes = allNodes.filter((n) => connectedNodeIds.has(n.id));
309: 
310:     return { nodes: focusedNodes, edges: focusedEdges };
311:   }, [selectedNodeId, allNodes, allEdges]);
312: };
313: 
314: // Smooth transitions for focus mode
315: const focusModeStyles = {
316:   transition: "all 0.3s ease-in-out",
317:   opacity: isInFocus ? 1 : 0.3,
318:   filter: isInFocus ? "none" : "blur(2px)",
319: };
320: ```
321: 
322: ### Search Integration
323: 
324: Search and navigate to specific nodes:
325: 
326: ```typescript
327: const searchNodes = useCallback((nodes: Node[], query: string) => {
328:   if (!query.trim()) return [];
329: 
330:   const lowerQuery = query.toLowerCase();
331:   return nodes.filter(
332:     (node) =>
333:       node.data.label.toLowerCase().includes(lowerQuery) ||
334:       node.data.description?.toLowerCase().includes(lowerQuery),
335:   );
336: }, []);
337: 
338: const navigateToSearchResult = (nodeId: string) => {
339:   // Expand parent nodes
340:   const nodePath = calculateBreadcrumbPath(nodeId, allNodes);
341:   const parentIds = nodePath.slice(0, -1).map((n) => n.id);
342: 
343:   setExpandedIds((prev) => new Set([...prev, ...parentIds]));
344:   setSelectedNodeId(nodeId);
345: 
346:   // Fit view to node
347:   fitView({ nodes: [{ id: nodeId }], duration: 800 });
348: };
349: ```
350: 
351: ## Performance Tools
352: 
353: ### Graph Performance Analyzer
354: 
355: Create a performance analysis script:
356: 
357: ```javascript
358: // scripts/graph-analyzer.js
359: class GraphAnalyzer {
360:   analyzeCode(content, filePath) {
361:     const analysis = {
362:       metrics: {
363:         nodeCount: this.countNodes(content),
364:         edgeCount: this.countEdges(content),
365:         renderTime: this.estimateRenderTime(content),
366:         memoryUsage: this.estimateMemoryUsage(content),
367:         complexity: this.calculateComplexity(content),
368:       },
369:       issues: [],
370:       optimizations: [],
371:       patterns: this.detectPatterns(content),
372:     };
373: 
374:     // Detect performance issues
375:     this.detectPerformanceIssues(analysis);
376: 
377:     // Suggest optimizations
378:     this.suggestOptimizations(analysis);
379: 
380:     return analysis;
381:   }
382: 
383:   countNodes(content) {
384:     const nodePatterns = [
385:       /nodes:\s*\[.*?\]/gs,
386:       /const\s+\w+\s*=\s*\[.*?id:.*?position:/gs,
387:     ];
388: 
389:     let totalCount = 0;
390:     nodePatterns.forEach((pattern) => {
391:       const matches = content.match(pattern);
392:       if (matches) {
393:         matches.forEach((match) => {
394:           const nodeMatches = match.match(/id:\s*['"`][^'"`]+['"`]/g);
395:           if (nodeMatches) {
396:             totalCount += nodeMatches.length;
397:           }
398:         });
399:       }
400:     });
401: 
402:     return totalCount;
403:   }
404: 
405:   estimateRenderTime(content) {
406:     const nodeCount = this.countNodes(content);
407:     const edgeCount = this.countEdges(content);
408: 
409:     // Base render time estimation (ms)
410:     const baseTime = 5;
411:     const nodeTime = nodeCount * 0.1;
412:     const edgeTime = edgeCount * 0.05;
413: 
414:     return baseTime + nodeTime + edgeTime;
415:   }
416: 
417:   detectPerformanceIssues(analysis) {
418:     const { metrics } = analysis;
419: 
420:     if (metrics.nodeCount > 500) {
421:       analysis.issues.push({
422:         type: "HIGH_NODE_COUNT",
423:         severity: "high",
424:         message: `Too many nodes (${metrics.nodeCount}). Consider virtualization.`,
425:         suggestion: "Implement virtualization or reduce visible nodes",
426:       });
427:     }
428: 
429:     if (metrics.renderTime > 16) {
430:       analysis.issues.push({
431:         type: "SLOW_RENDER",
432:         severity: "high",
433:         message: `Render time (${metrics.renderTime.toFixed(2)}ms) exceeds 60fps.`,
434:         suggestion: "Optimize with memoization and incremental rendering",
435:       });
436:     }
437:   }
438: }
439: ```
440: 
441: ## Best Practices
442: 
443: ### Performance Guidelines
444: 
445: 1. **Use React.memo** for node components to prevent unnecessary re-renders
446: 2. **Implement virtualization** for graphs with 1000+ nodes
447: 3. **Debounce layout calculations** during rapid interactions
448: 4. **Use useCallback** for edge creation and manipulation functions
449: 5. **Implement proper TypeScript types** for nodes and edges
450: 
451: ### Memory Management
452: 
453: ```typescript
454: // Use Map for O(1) lookups instead of array.find
455: const nodesById = useMemo(
456:   () => new Map(allNodes.map((n) => [n.id, n])),
457:   [allNodes],
458: );
459: 
460: // Cache layout results
461: const layoutCacheRef = useRef<Map<string, Node[]>>(new Map());
462: 
463: // Proper cleanup in useEffect
464: useEffect(() => {
465:   return () => {
466:     // Clean up any lingering references
467:     nodesMapRef.current.clear();
468:     edgesMapRef.current.clear();
469:   };
470: }, []);
471: ```
472: 
473: ### State Optimization
474: 
475: ```typescript
476: // Use useRef for objects that shouldn't trigger re-renders
477: const autoSaveDataRef = useRef({
478:   nodes: [],
479:   edges: [],
480:   lastSaved: Date.now(),
481: });
482: 
483: // Update properties without breaking reference
484: const updateAutoSaveData = (newNodes: Node[], newEdges: Edge[]) => {
485:   autoSaveDataRef.current.nodes = newNodes;
486:   autoSaveDataRef.current.edges = newEdges;
487:   autoSaveDataRef.current.lastSaved = Date.now();
488: };
489: ```
490: 
491: ## Common Problems & Solutions
492: 
493: ### Performance Issues
494: 
495: - **Problem**: Lag during node expansion
496: - **Solution**: Implement incremental rendering with change detection
497: 
498: - **Problem**: Memory usage increases over time
499: - **Solution**: Proper cleanup in useEffect hooks and use WeakMap for temporary data
500: 
501: ### Layout Conflicts
502: 
503: - **Problem**: Manual positioning conflicts with auto-layout
504: - **Solution**: Use controlled positioning state and separate layout modes
505: 
506: ### Rendering Issues
507: 
508: - **Problem**: Excessive re-renders
509: - **Solution**: Use memo, useMemo, and useCallback with stable dependencies
510: 
511: - **Problem**: Slow layout calculations
512: - **Solution**: Debounce layout calculations and cache results
513: 
514: ## Complete Example
515: 
516: ```typescript
517: import React, { useState, useCallback, useMemo, useRef } from 'react';
518: import ReactFlow, { Node, Edge, useReactFlow } from 'reactflow';
519: import dagre from 'dagre';
520: import { debounce } from 'lodash';
521: 
522: interface GraphState {
523:   nodes: Node[];
524:   edges: Edge[];
525:   selectedNodeId: string | null;
526:   expandedNodeIds: Set<string>;
527:   history: GraphState[];
528:   historyIndex: number;
529: }
530: 
531: export default function InteractiveGraph() {
532:   const [state, setState] = useState<GraphState>({
533:     nodes: [],
534:     edges: [],
535:     selectedNodeId: null,
536:     expandedNodeIds: new Set(),
537:     history: [],
538:     historyIndex: 0,
539:   });
540: 
541:   const { fitView } = useReactFlow();
542:   const layoutCacheRef = useRef<Map<string, Node[]>>(new Map());
543: 
544:   // Memoized styled edges
545:   const styledEdges = useMemo(() => {
546:     return state.edges.map(edge => ({
547:       ...edge,
548:       style: {
549:         ...edge.style,
550:         strokeWidth: state.selectedNodeId === edge.source || state.selectedNodeId === edge.target ? 3 : 2,
551:         stroke: state.selectedNodeId === edge.source || state.selectedNodeId === edge.target ? '#3b82f6' : '#94a3b8',
552:       },
553:       animated: state.selectedNodeId === edge.source || state.selectedNodeId === edge.target,
554:     }));
555:   }, [state.edges, state.selectedNodeId]);
556: 
557:   // Debounced layout calculation
558:   const debouncedLayout = useMemo(
559:     () => debounce((nodes: Node[], edges: Edge[]) => {
560:       const cacheKey = generateLayoutCacheKey(nodes, edges);
561: 
562:       if (layoutCacheRef.current.has(cacheKey)) {
563:         return layoutCacheRef.current.get(cacheKey)!;
564:       }
565: 
566:       const layouted = applyDagreLayout(nodes, edges);
567:       layoutCacheRef.current.set(cacheKey, layouted);
568: 
569:       return layouted;
570:     }, 150),
571:     []
572:   );
573: 
574:   const handleNodeClick = useCallback((event: React.MouseEvent, node: Node) => {
575:     setState(prev => ({
576:       ...prev,
577:       selectedNodeId: node.id,
578:     }));
579:   }, []);
580: 
581:   const handleToggleExpand = useCallback((nodeId: string) => {
582:     setState(prev => {
583:       const newExpanded = new Set(prev.expandedNodeIds);
584:       if (newExpanded.has(nodeId)) {
585:         newExpanded.delete(nodeId);
586:       } else {
587:         newExpanded.add(nodeId);
588:       }
589: 
590:       return {
591:         ...prev,
592:         expandedNodeIds: newExpanded,
593:       };
594:     });
595:   }, []);
596: 
597:   return (
598:     <ReactFlow
599:       nodes={state.nodes}
600:       edges={styledEdges}
601:       onNodeClick={handleNodeClick}
602:       fitView
603:     />
604:   );
605: }
606: ```
607: 
608: This comprehensive skill provides everything needed to build production-ready ReactFlow applications with hierarchical navigation, performance optimization, and advanced state management patterns.
609: 
610: ## When to Use
611: This skill is applicable to execute the workflow or actions described in the overview.
612: 
613: ## Limitations
614: - Use this skill only when the task clearly matches the scope described above.
615: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
616: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/react-flow-node-ts/assets/template.tsx
````typescript
 1: import { memo } from 'react';
 2: import { Handle, Position, NodeResizer, type NodeProps } from '@xyflow/react';
 3: import type { {{NodeName}} as NodeType } from './types';
 4: 
 5: export const {{NodeName}} = memo(function {{NodeName}}({ data, selected }: NodeProps<NodeType>) {
 6:   return (
 7:     <>
 8:       <NodeResizer isVisible={selected} />
 9:       <div className="node-container">
10:         <Handle type="target" position={Position.Top} />
11:         {data.title}
12:         <Handle type="source" position={Position.Bottom} />
13:       </div>
14:     </>
15:   );
16: });
````

## File: guides/react-flow-node-ts/assets/types.template.ts
````typescript
1: import type { Node } from '@xyflow/react';
2: 
3: export interface {{NodeData}} extends Record<string, unknown> {
4:   title: string;
5:   description?: string;
6: }
7: export type {{NodeName}} = Node<{{NodeData}}, '{{nodeType}}'>;
````

## File: guides/react-flow-node-ts/GUIDE.md
````markdown
 1: # React Flow Node
 2: 
 3: Create React Flow node components following established patterns with proper TypeScript types and store integration.
 4: 
 5: ## Quick Start
 6: 
 7: Copy templates from assets/ and replace placeholders. These reconstructed examples target @xyflow/react v12-style types; verify the installed version, rename types.template.ts to types.ts, and integrate the project store and editing-mode resize guard shown below:
 8: - `{{NodeName}}` → PascalCase component name (e.g., `VideoNode`)
 9: - `{{nodeType}}` → kebab-case type identifier (e.g., `video-node`)
10: - `{{NodeData}}` → Data interface name (e.g., `VideoNodeData`)
11: 
12: ## Templates
13: 
14: - [assets/template.tsx](assets/template.tsx) - Node component
15: - [assets/types.template.ts](assets/types.template.ts) - TypeScript definitions
16: 
17: ## Node Component Pattern
18: 
19: ```tsx
20: export const MyNode = memo(function MyNode({
21:   id,
22:   data,
23:   selected,
24:   width,
25:   height,
26: }: MyNodeProps) {
27:   const updateNode = useAppStore((state) => state.updateNode);
28:   const canvasMode = useAppStore((state) => state.canvasMode);
29:   
30:   return (
31:     <>
32:       <NodeResizer isVisible={selected && canvasMode === 'editing'} />
33:       <div className="node-container">
34:         <Handle type="target" position={Position.Top} />
35:         {/* Node content */}
36:         <Handle type="source" position={Position.Bottom} />
37:       </div>
38:     </>
39:   );
40: });
41: ```
42: 
43: ## Type Definition Pattern
44: 
45: ```typescript
46: export interface MyNodeData extends Record<string, unknown> {
47:   title: string;
48:   description?: string;
49: }
50: 
51: export type MyNode = Node<MyNodeData, 'my-node'>;
52: ```
53: 
54: ## Integration Steps
55: 
56: 1. Add type to `src/frontend/src/types/index.ts`
57: 2. Create component in `src/frontend/src/components/nodes/`
58: 3. Export from `src/frontend/src/components/nodes/index.ts`
59: 4. Add defaults in `src/frontend/src/store/app-store.ts`
60: 5. Register in canvas `nodeTypes`
61: 6. Add to AddBlockMenu and ConnectMenu
62: 
63: ## When to Use
64: This skill is applicable to execute the workflow or actions described in the overview.
65: 
66: ## Limitations
67: - Use this skill only when the task clearly matches the scope described above.
68: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
69: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/react-modernization/resources/implementation-playbook.md
````markdown
  1: # React Modernization Implementation Playbook
  2: 
  3: This file contains detailed patterns, checklists, and code samples referenced by the skill.
  4: 
  5: # React Modernization
  6: 
  7: Master React version upgrades, class to hooks migration, concurrent features adoption, and codemods for automated transformation.
  8: 
  9: ## When to Use This Skill
 10: 
 11: - Upgrading React applications to latest versions
 12: - Migrating class components to functional components with hooks
 13: - Adopting concurrent React features (Suspense, transitions)
 14: - Applying codemods for automated refactoring
 15: - Modernizing state management patterns
 16: - Updating to TypeScript
 17: - Improving performance with React 18+ features
 18: 
 19: ## Version Upgrade Path
 20: 
 21: ### React 16 → 17 → 18
 22: 
 23: **Breaking Changes by Version:**
 24: 
 25: **React 17:**
 26: - Event delegation changes
 27: - No event pooling
 28: - Effect cleanup timing
 29: - JSX transform (no React import needed)
 30: 
 31: **React 18:**
 32: - Automatic batching
 33: - Concurrent rendering
 34: - Strict Mode changes (double invocation)
 35: - New root API
 36: - Suspense on server
 37: 
 38: ## Class to Hooks Migration
 39: 
 40: ### State Management
 41: ```javascript
 42: // Before: Class component
 43: class Counter extends React.Component {
 44:   constructor(props) {
 45:     super(props);
 46:     this.state = {
 47:       count: 0,
 48:       name: ''
 49:     };
 50:   }
 51: 
 52:   increment = () => {
 53:     this.setState({ count: this.state.count + 1 });
 54:   }
 55: 
 56:   render() {
 57:     return (
 58:       <div>
 59:         <p>Count: {this.state.count}</p>
 60:         <button onClick={this.increment}>Increment</button>
 61:       </div>
 62:     );
 63:   }
 64: }
 65: 
 66: // After: Functional component with hooks
 67: function Counter() {
 68:   const [count, setCount] = useState(0);
 69:   const [name, setName] = useState('');
 70: 
 71:   const increment = () => {
 72:     setCount(count + 1);
 73:   };
 74: 
 75:   return (
 76:     <div>
 77:       <p>Count: {count}</p>
 78:       <button onClick={increment}>Increment</button>
 79:     </div>
 80:   );
 81: }
 82: ```
 83: 
 84: ### Lifecycle Methods to Hooks
 85: ```javascript
 86: // Before: Lifecycle methods
 87: class DataFetcher extends React.Component {
 88:   state = { data: null, loading: true };
 89: 
 90:   componentDidMount() {
 91:     this.fetchData();
 92:   }
 93: 
 94:   componentDidUpdate(prevProps) {
 95:     if (prevProps.id !== this.props.id) {
 96:       this.fetchData();
 97:     }
 98:   }
 99: 
100:   componentWillUnmount() {
101:     this.cancelRequest();
102:   }
103: 
104:   fetchData = async () => {
105:     const data = await fetch(`/api/${this.props.id}`);
106:     this.setState({ data, loading: false });
107:   };
108: 
109:   cancelRequest = () => {
110:     // Cleanup
111:   };
112: 
113:   render() {
114:     if (this.state.loading) return <div>Loading...</div>;
115:     return <div>{this.state.data}</div>;
116:   }
117: }
118: 
119: // After: useEffect hook
120: function DataFetcher({ id }) {
121:   const [data, setData] = useState(null);
122:   const [loading, setLoading] = useState(true);
123: 
124:   useEffect(() => {
125:     let cancelled = false;
126: 
127:     const fetchData = async () => {
128:       try {
129:         const response = await fetch(`/api/${id}`);
130:         const result = await response.json();
131: 
132:         if (!cancelled) {
133:           setData(result);
134:           setLoading(false);
135:         }
136:       } catch (error) {
137:         if (!cancelled) {
138:           console.error(error);
139:         }
140:       }
141:     };
142: 
143:     fetchData();
144: 
145:     // Cleanup function
146:     return () => {
147:       cancelled = true;
148:     };
149:   }, [id]); // Re-run when id changes
150: 
151:   if (loading) return <div>Loading...</div>;
152:   return <div>{data}</div>;
153: }
154: ```
155: 
156: ### Context and HOCs to Hooks
157: ```javascript
158: // Before: Context consumer and HOC
159: const ThemeContext = React.createContext();
160: 
161: class ThemedButton extends React.Component {
162:   static contextType = ThemeContext;
163: 
164:   render() {
165:     return (
166:       <button style={{ background: this.context.theme }}>
167:         {this.props.children}
168:       </button>
169:     );
170:   }
171: }
172: 
173: // After: useContext hook
174: function ThemedButton({ children }) {
175:   const { theme } = useContext(ThemeContext);
176: 
177:   return (
178:     <button style={{ background: theme }}>
179:       {children}
180:     </button>
181:   );
182: }
183: 
184: // Before: HOC for data fetching
185: function withUser(Component) {
186:   return class extends React.Component {
187:     state = { user: null };
188: 
189:     componentDidMount() {
190:       fetchUser().then(user => this.setState({ user }));
191:     }
192: 
193:     render() {
194:       return <Component {...this.props} user={this.state.user} />;
195:     }
196:   };
197: }
198: 
199: // After: Custom hook
200: function useUser() {
201:   const [user, setUser] = useState(null);
202: 
203:   useEffect(() => {
204:     fetchUser().then(setUser);
205:   }, []);
206: 
207:   return user;
208: }
209: 
210: function UserProfile() {
211:   const user = useUser();
212:   if (!user) return <div>Loading...</div>;
213:   return <div>{user.name}</div>;
214: }
215: ```
216: 
217: ## React 18 Concurrent Features
218: 
219: ### New Root API
220: ```javascript
221: // Before: React 17
222: import ReactDOM from 'react-dom';
223: 
224: ReactDOM.render(<App />, document.getElementById('root'));
225: 
226: // After: React 18
227: import { createRoot } from 'react-dom/client';
228: 
229: const root = createRoot(document.getElementById('root'));
230: root.render(<App />);
231: ```
232: 
233: ### Automatic Batching
234: ```javascript
235: // React 18: All updates are batched
236: function handleClick() {
237:   setCount(c => c + 1);
238:   setFlag(f => !f);
239:   // Only one re-render (batched)
240: }
241: 
242: // Even in async:
243: setTimeout(() => {
244:   setCount(c => c + 1);
245:   setFlag(f => !f);
246:   // Still batched in React 18!
247: }, 1000);
248: 
249: // Opt out if needed
250: import { flushSync } from 'react-dom';
251: 
252: flushSync(() => {
253:   setCount(c => c + 1);
254: });
255: // Re-render happens here
256: setFlag(f => !f);
257: // Another re-render
258: ```
259: 
260: ### Transitions
261: ```javascript
262: import { useState, useTransition } from 'react';
263: 
264: function SearchResults() {
265:   const [query, setQuery] = useState('');
266:   const [results, setResults] = useState([]);
267:   const [isPending, startTransition] = useTransition();
268: 
269:   const handleChange = (e) => {
270:     // Urgent: Update input immediately
271:     setQuery(e.target.value);
272: 
273:     // Non-urgent: Update results (can be interrupted)
274:     startTransition(() => {
275:       setResults(searchResults(e.target.value));
276:     });
277:   };
278: 
279:   return (
280:     <>
281:       <input value={query} onChange={handleChange} />
282:       {isPending && <Spinner />}
283:       <Results data={results} />
284:     </>
285:   );
286: }
287: ```
288: 
289: ### Suspense for Data Fetching
290: ```javascript
291: import { Suspense } from 'react';
292: 
293: // Resource-based data fetching (with React 18)
294: const resource = fetchProfileData();
295: 
296: function ProfilePage() {
297:   return (
298:     <Suspense fallback={<Loading />}>
299:       <ProfileDetails />
300:       <Suspense fallback={<Loading />}>
301:         <ProfileTimeline />
302:       </Suspense>
303:     </Suspense>
304:   );
305: }
306: 
307: function ProfileDetails() {
308:   // This will suspend if data not ready
309:   const user = resource.user.read();
310:   return <h1>{user.name}</h1>;
311: }
312: 
313: function ProfileTimeline() {
314:   const posts = resource.posts.read();
315:   return <Timeline posts={posts} />;
316: }
317: ```
318: 
319: ## Codemods for Automation
320: 
321: ### Run React Codemods
322: ```bash
323: # Install jscodeshift
324: npm install -g jscodeshift
325: 
326: # React 16.9 codemod (rename unsafe lifecycle methods)
327: npx react-codeshift <transform> <path>
328: 
329: # Example: Rename UNSAFE_ methods
330: npx react-codeshift --parser=tsx \
331:   --transform=react-codeshift/transforms/rename-unsafe-lifecycles.js \
332:   src/
333: 
334: # Update to new JSX Transform (React 17+)
335: npx react-codeshift --parser=tsx \
336:   --transform=react-codeshift/transforms/new-jsx-transform.js \
337:   src/
338: 
339: # Class to Hooks (third-party)
340: npx codemod react/hooks/convert-class-to-function src/
341: ```
342: 
343: ### Custom Codemod Example
344: ```javascript
345: // custom-codemod.js
346: module.exports = function(file, api) {
347:   const j = api.jscodeshift;
348:   const root = j(file.source);
349: 
350:   // Find setState calls
351:   root.find(j.CallExpression, {
352:     callee: {
353:       type: 'MemberExpression',
354:       property: { name: 'setState' }
355:     }
356:   }).forEach(path => {
357:     // Transform to useState
358:     // ... transformation logic
359:   });
360: 
361:   return root.toSource();
362: };
363: 
364: // Run: jscodeshift -t custom-codemod.js src/
365: ```
366: 
367: ## Performance Optimization
368: 
369: ### useMemo and useCallback
370: ```javascript
371: function ExpensiveComponent({ items, filter }) {
372:   // Memoize expensive calculation
373:   const filteredItems = useMemo(() => {
374:     return items.filter(item => item.category === filter);
375:   }, [items, filter]);
376: 
377:   // Memoize callback to prevent child re-renders
378:   const handleClick = useCallback((id) => {
379:     console.log('Clicked:', id);
380:   }, []); // No dependencies, never changes
381: 
382:   return (
383:     <List items={filteredItems} onClick={handleClick} />
384:   );
385: }
386: 
387: // Child component with memo
388: const List = React.memo(({ items, onClick }) => {
389:   return items.map(item => (
390:     <Item key={item.id} item={item} onClick={onClick} />
391:   ));
392: });
393: ```
394: 
395: ### Code Splitting
396: ```javascript
397: import { lazy, Suspense } from 'react';
398: 
399: // Lazy load components
400: const Dashboard = lazy(() => import('./Dashboard'));
401: const Settings = lazy(() => import('./Settings'));
402: 
403: function App() {
404:   return (
405:     <Suspense fallback={<Loading />}>
406:       <Routes>
407:         <Route path="/dashboard" element={<Dashboard />} />
408:         <Route path="/settings" element={<Settings />} />
409:       </Routes>
410:     </Suspense>
411:   );
412: }
413: ```
414: 
415: ## TypeScript Migration
416: 
417: ```typescript
418: // Before: JavaScript
419: function Button({ onClick, children }) {
420:   return <button onClick={onClick}>{children}</button>;
421: }
422: 
423: // After: TypeScript
424: interface ButtonProps {
425:   onClick: () => void;
426:   children: React.ReactNode;
427: }
428: 
429: function Button({ onClick, children }: ButtonProps) {
430:   return <button onClick={onClick}>{children}</button>;
431: }
432: 
433: // Generic components
434: interface ListProps<T> {
435:   items: T[];
436:   renderItem: (item: T) => React.ReactNode;
437: }
438: 
439: function List<T>({ items, renderItem }: ListProps<T>) {
440:   return <>{items.map(renderItem)}</>;
441: }
442: ```
443: 
444: ## Migration Checklist
445: 
446: ```markdown
447: ### Pre-Migration
448: - [ ] Update dependencies incrementally (not all at once)
449: - [ ] Review breaking changes in release notes
450: - [ ] Set up testing suite
451: - [ ] Create feature branch
452: 
453: ### Class → Hooks Migration
454: - [ ] Identify class components to migrate
455: - [ ] Start with leaf components (no children)
456: - [ ] Convert state to useState
457: - [ ] Convert lifecycle to useEffect
458: - [ ] Convert context to useContext
459: - [ ] Extract custom hooks
460: - [ ] Test thoroughly
461: 
462: ### React 18 Upgrade
463: - [ ] Update to React 17 first (if needed)
464: - [ ] Update react and react-dom to 18
465: - [ ] Update @types/react if using TypeScript
466: - [ ] Change to createRoot API
467: - [ ] Test with StrictMode (double invocation)
468: - [ ] Address concurrent rendering issues
469: - [ ] Adopt Suspense/Transitions where beneficial
470: 
471: ### Performance
472: - [ ] Identify performance bottlenecks
473: - [ ] Add React.memo where appropriate
474: - [ ] Use useMemo/useCallback for expensive operations
475: - [ ] Implement code splitting
476: - [ ] Optimize re-renders
477: 
478: ### Testing
479: - [ ] Update test utilities (React Testing Library)
480: - [ ] Test with React 18 features
481: - [ ] Check for warnings in console
482: - [ ] Performance testing
483: ```
484: 
485: ## Resources
486: 
487: - **references/breaking-changes.md**: Version-specific breaking changes
488: - **references/codemods.md**: Codemod usage guide
489: - **references/hooks-migration.md**: Comprehensive hooks patterns
490: - **references/concurrent-features.md**: React 18 concurrent features
491: - **assets/codemod-config.json**: Codemod configurations
492: - **assets/migration-checklist.md**: Step-by-step checklist
493: - **scripts/apply-codemods.sh**: Automated codemod script
494: 
495: ## Best Practices
496: 
497: 1. **Incremental Migration**: Don't migrate everything at once
498: 2. **Test Thoroughly**: Comprehensive testing at each step
499: 3. **Use Codemods**: Automate repetitive transformations
500: 4. **Start Simple**: Begin with leaf components
501: 5. **Leverage StrictMode**: Catch issues early
502: 6. **Monitor Performance**: Measure before and after
503: 7. **Document Changes**: Keep migration log
504: 
505: ## Common Pitfalls
506: 
507: - Forgetting useEffect dependencies
508: - Over-using useMemo/useCallback
509: - Not handling cleanup in useEffect
510: - Mixing class and functional patterns
511: - Ignoring StrictMode warnings
512: - Breaking change assumptions
````

## File: guides/react-modernization/GUIDE.md
````markdown
 1: # React Modernization
 2: 
 3: Master React version upgrades, class to hooks migration, concurrent features adoption, and codemods for automated transformation.
 4: 
 5: ## Use this skill when
 6: 
 7: - Upgrading React applications to latest versions
 8: - Migrating class components to functional components with hooks
 9: - Adopting concurrent React features (Suspense, transitions)
10: - Applying codemods for automated refactoring
11: - Modernizing state management patterns
12: - Updating to TypeScript
13: - Improving performance with React 18+ features
14: 
15: ## Do not use this skill when
16: 
17: - The task is unrelated to react modernization
18: - You need a different domain or tool outside this scope
19: 
20: ## Instructions
21: 
22: - Clarify goals, constraints, and required inputs.
23: - Apply relevant best practices and validate outcomes.
24: - Provide actionable steps and verification.
25: - If detailed examples are required, open `resources/implementation-playbook.md`.
26: 
27: ## Resources
28: 
29: - `resources/implementation-playbook.md` for detailed patterns and examples.
30: 
31: ## Limitations
32: - Use this skill only when the task clearly matches the scope described above.
33: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
34: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/react-native-architecture/resources/implementation-playbook.md
````markdown
  1: # React Native Architecture Implementation Playbook
  2: 
  3: This file contains detailed patterns, checklists, and code samples referenced by the skill.
  4: 
  5: # React Native Architecture
  6: 
  7: Production-ready patterns for React Native development with Expo, including navigation, state management, native modules, and offline-first architecture.
  8: 
  9: ## When to Use This Skill
 10: 
 11: - Starting a new React Native or Expo project
 12: - Implementing complex navigation patterns
 13: - Integrating native modules and platform APIs
 14: - Building offline-first mobile applications
 15: - Optimizing React Native performance
 16: - Setting up CI/CD for mobile releases
 17: 
 18: ## Core Concepts
 19: 
 20: ### 1. Project Structure
 21: 
 22: ```
 23: src/
 24: ├── app/                    # Expo Router screens
 25: │   ├── (auth)/            # Auth group
 26: │   ├── (tabs)/            # Tab navigation
 27: │   └── _layout.tsx        # Root layout
 28: ├── components/
 29: │   ├── ui/                # Reusable UI components
 30: │   └── features/          # Feature-specific components
 31: ├── hooks/                 # Custom hooks
 32: ├── services/              # API and native services
 33: ├── stores/                # State management
 34: ├── utils/                 # Utilities
 35: └── types/                 # TypeScript types
 36: ```
 37: 
 38: ### 2. Expo vs Bare React Native
 39: 
 40: | Feature | Expo | Bare RN |
 41: |---------|------|---------|
 42: | Setup complexity | Low | High |
 43: | Native modules | EAS Build | Manual linking |
 44: | OTA updates | Built-in | Manual setup |
 45: | Build service | EAS | Custom CI |
 46: | Custom native code | Config plugins | Direct access |
 47: 
 48: ## Quick Start
 49: 
 50: ```bash
 51: # Create new Expo project
 52: npx create-expo-app@latest my-app -t expo-template-blank-typescript
 53: 
 54: # Install essential dependencies
 55: npx expo install expo-router expo-status-bar react-native-safe-area-context
 56: npx expo install @react-native-async-storage/async-storage
 57: npx expo install expo-secure-store expo-haptics
 58: ```
 59: 
 60: ```typescript
 61: // app/_layout.tsx
 62: import { Stack } from 'expo-router'
 63: import { ThemeProvider } from '@/providers/ThemeProvider'
 64: import { QueryProvider } from '@/providers/QueryProvider'
 65: 
 66: export default function RootLayout() {
 67:   return (
 68:     <QueryProvider>
 69:       <ThemeProvider>
 70:         <Stack screenOptions={{ headerShown: false }}>
 71:           <Stack.Screen name="(tabs)" />
 72:           <Stack.Screen name="(auth)" />
 73:           <Stack.Screen name="modal" options={{ presentation: 'modal' }} />
 74:         </Stack>
 75:       </ThemeProvider>
 76:     </QueryProvider>
 77:   )
 78: }
 79: ```
 80: 
 81: ## Patterns
 82: 
 83: ### Pattern 1: Expo Router Navigation
 84: 
 85: ```typescript
 86: // app/(tabs)/_layout.tsx
 87: import { Tabs } from 'expo-router'
 88: import { Home, Search, User, Settings } from 'lucide-react-native'
 89: import { useTheme } from '@/hooks/useTheme'
 90: 
 91: export default function TabLayout() {
 92:   const { colors } = useTheme()
 93: 
 94:   return (
 95:     <Tabs
 96:       screenOptions={{
 97:         tabBarActiveTintColor: colors.primary,
 98:         tabBarInactiveTintColor: colors.textMuted,
 99:         tabBarStyle: { backgroundColor: colors.background },
100:         headerShown: false,
101:       }}
102:     >
103:       <Tabs.Screen
104:         name="index"
105:         options={{
106:           title: 'Home',
107:           tabBarIcon: ({ color, size }) => <Home size={size} color={color} />,
108:         }}
109:       />
110:       <Tabs.Screen
111:         name="search"
112:         options={{
113:           title: 'Search',
114:           tabBarIcon: ({ color, size }) => <Search size={size} color={color} />,
115:         }}
116:       />
117:       <Tabs.Screen
118:         name="profile"
119:         options={{
120:           title: 'Profile',
121:           tabBarIcon: ({ color, size }) => <User size={size} color={color} />,
122:         }}
123:       />
124:       <Tabs.Screen
125:         name="settings"
126:         options={{
127:           title: 'Settings',
128:           tabBarIcon: ({ color, size }) => <Settings size={size} color={color} />,
129:         }}
130:       />
131:     </Tabs>
132:   )
133: }
134: 
135: // app/(tabs)/profile/[id].tsx - Dynamic route
136: import { useLocalSearchParams } from 'expo-router'
137: 
138: export default function ProfileScreen() {
139:   const { id } = useLocalSearchParams<{ id: string }>()
140: 
141:   return <UserProfile userId={id} />
142: }
143: 
144: // Navigation from anywhere
145: import { router } from 'expo-router'
146: 
147: // Programmatic navigation
148: router.push('/profile/123')
149: router.replace('/login')
150: router.back()
151: 
152: // With params
153: router.push({
154:   pathname: '/product/[id]',
155:   params: { id: '123', referrer: 'home' },
156: })
157: ```
158: 
159: ### Pattern 2: Authentication Flow
160: 
161: ```typescript
162: // providers/AuthProvider.tsx
163: import { createContext, useContext, useEffect, useState } from 'react'
164: import { useRouter, useSegments } from 'expo-router'
165: import * as SecureStore from 'expo-secure-store'
166: 
167: interface AuthContextType {
168:   user: User | null
169:   isLoading: boolean
170:   signIn: (credentials: Credentials) => Promise<void>
171:   signOut: () => Promise<void>
172: }
173: 
174: const AuthContext = createContext<AuthContextType | null>(null)
175: 
176: export function AuthProvider({ children }: { children: React.ReactNode }) {
177:   const [user, setUser] = useState<User | null>(null)
178:   const [isLoading, setIsLoading] = useState(true)
179:   const segments = useSegments()
180:   const router = useRouter()
181: 
182:   // Check authentication on mount
183:   useEffect(() => {
184:     checkAuth()
185:   }, [])
186: 
187:   // Protect routes
188:   useEffect(() => {
189:     if (isLoading) return
190: 
191:     const inAuthGroup = segments[0] === '(auth)'
192: 
193:     if (!user && !inAuthGroup) {
194:       router.replace('/login')
195:     } else if (user && inAuthGroup) {
196:       router.replace('/(tabs)')
197:     }
198:   }, [user, segments, isLoading])
199: 
200:   async function checkAuth() {
201:     try {
202:       const token = await SecureStore.getItemAsync('authToken')
203:       if (token) {
204:         const userData = await api.getUser(token)
205:         setUser(userData)
206:       }
207:     } catch (error) {
208:       await SecureStore.deleteItemAsync('authToken')
209:     } finally {
210:       setIsLoading(false)
211:     }
212:   }
213: 
214:   async function signIn(credentials: Credentials) {
215:     const { token, user } = await api.login(credentials)
216:     await SecureStore.setItemAsync('authToken', token)
217:     setUser(user)
218:   }
219: 
220:   async function signOut() {
221:     await SecureStore.deleteItemAsync('authToken')
222:     setUser(null)
223:   }
224: 
225:   if (isLoading) {
226:     return <SplashScreen />
227:   }
228: 
229:   return (
230:     <AuthContext.Provider value={{ user, isLoading, signIn, signOut }}>
231:       {children}
232:     </AuthContext.Provider>
233:   )
234: }
235: 
236: export const useAuth = () => {
237:   const context = useContext(AuthContext)
238:   if (!context) throw new Error('useAuth must be used within AuthProvider')
239:   return context
240: }
241: ```
242: 
243: ### Pattern 3: Offline-First with React Query
244: 
245: ```typescript
246: // providers/QueryProvider.tsx
247: import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
248: import { createAsyncStoragePersister } from '@tanstack/query-async-storage-persister'
249: import { PersistQueryClientProvider } from '@tanstack/react-query-persist-client'
250: import AsyncStorage from '@react-native-async-storage/async-storage'
251: import NetInfo from '@react-native-community/netinfo'
252: import { onlineManager } from '@tanstack/react-query'
253: 
254: // Sync online status
255: onlineManager.setEventListener((setOnline) => {
256:   return NetInfo.addEventListener((state) => {
257:     setOnline(!!state.isConnected)
258:   })
259: })
260: 
261: const queryClient = new QueryClient({
262:   defaultOptions: {
263:     queries: {
264:       gcTime: 1000 * 60 * 60 * 24, // 24 hours
265:       staleTime: 1000 * 60 * 5, // 5 minutes
266:       retry: 2,
267:       networkMode: 'offlineFirst',
268:     },
269:     mutations: {
270:       networkMode: 'offlineFirst',
271:     },
272:   },
273: })
274: 
275: const asyncStoragePersister = createAsyncStoragePersister({
276:   storage: AsyncStorage,
277:   key: 'REACT_QUERY_OFFLINE_CACHE',
278: })
279: 
280: export function QueryProvider({ children }: { children: React.ReactNode }) {
281:   return (
282:     <PersistQueryClientProvider
283:       client={queryClient}
284:       persistOptions={{ persister: asyncStoragePersister }}
285:     >
286:       {children}
287:     </PersistQueryClientProvider>
288:   )
289: }
290: 
291: // hooks/useProducts.ts
292: import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
293: 
294: export function useProducts() {
295:   return useQuery({
296:     queryKey: ['products'],
297:     queryFn: api.getProducts,
298:     // Use stale data while revalidating
299:     placeholderData: (previousData) => previousData,
300:   })
301: }
302: 
303: export function useCreateProduct() {
304:   const queryClient = useQueryClient()
305: 
306:   return useMutation({
307:     mutationFn: api.createProduct,
308:     // Optimistic update
309:     onMutate: async (newProduct) => {
310:       await queryClient.cancelQueries({ queryKey: ['products'] })
311:       const previous = queryClient.getQueryData(['products'])
312: 
313:       queryClient.setQueryData(['products'], (old: Product[]) => [
314:         ...old,
315:         { ...newProduct, id: 'temp-' + Date.now() },
316:       ])
317: 
318:       return { previous }
319:     },
320:     onError: (err, newProduct, context) => {
321:       queryClient.setQueryData(['products'], context?.previous)
322:     },
323:     onSettled: () => {
324:       queryClient.invalidateQueries({ queryKey: ['products'] })
325:     },
326:   })
327: }
328: ```
329: 
330: ### Pattern 4: Native Module Integration
331: 
332: ```typescript
333: // services/haptics.ts
334: import * as Haptics from 'expo-haptics'
335: import { Platform } from 'react-native'
336: 
337: export const haptics = {
338:   light: () => {
339:     if (Platform.OS !== 'web') {
340:       Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Light)
341:     }
342:   },
343:   medium: () => {
344:     if (Platform.OS !== 'web') {
345:       Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Medium)
346:     }
347:   },
348:   heavy: () => {
349:     if (Platform.OS !== 'web') {
350:       Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Heavy)
351:     }
352:   },
353:   success: () => {
354:     if (Platform.OS !== 'web') {
355:       Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success)
356:     }
357:   },
358:   error: () => {
359:     if (Platform.OS !== 'web') {
360:       Haptics.notificationAsync(Haptics.NotificationFeedbackType.Error)
361:     }
362:   },
363: }
364: 
365: // services/biometrics.ts
366: import * as LocalAuthentication from 'expo-local-authentication'
367: 
368: export async function authenticateWithBiometrics(): Promise<boolean> {
369:   const hasHardware = await LocalAuthentication.hasHardwareAsync()
370:   if (!hasHardware) return false
371: 
372:   const isEnrolled = await LocalAuthentication.isEnrolledAsync()
373:   if (!isEnrolled) return false
374: 
375:   const result = await LocalAuthentication.authenticateAsync({
376:     promptMessage: 'Authenticate to continue',
377:     fallbackLabel: 'Use passcode',
378:     disableDeviceFallback: false,
379:   })
380: 
381:   return result.success
382: }
383: 
384: // services/notifications.ts
385: import * as Notifications from 'expo-notifications'
386: import { Platform } from 'react-native'
387: import Constants from 'expo-constants'
388: 
389: Notifications.setNotificationHandler({
390:   handleNotification: async () => ({
391:     shouldShowAlert: true,
392:     shouldPlaySound: true,
393:     shouldSetBadge: true,
394:   }),
395: })
396: 
397: export async function registerForPushNotifications() {
398:   let token: string | undefined
399: 
400:   if (Platform.OS === 'android') {
401:     await Notifications.setNotificationChannelAsync('default', {
402:       name: 'default',
403:       importance: Notifications.AndroidImportance.MAX,
404:       vibrationPattern: [0, 250, 250, 250],
405:     })
406:   }
407: 
408:   const { status: existingStatus } = await Notifications.getPermissionsAsync()
409:   let finalStatus = existingStatus
410: 
411:   if (existingStatus !== 'granted') {
412:     const { status } = await Notifications.requestPermissionsAsync()
413:     finalStatus = status
414:   }
415: 
416:   if (finalStatus !== 'granted') {
417:     return null
418:   }
419: 
420:   const projectId = Constants.expoConfig?.extra?.eas?.projectId
421:   token = (await Notifications.getExpoPushTokenAsync({ projectId })).data
422: 
423:   return token
424: }
425: ```
426: 
427: ### Pattern 5: Platform-Specific Code
428: 
429: ```typescript
430: // components/ui/Button.tsx
431: import { Platform, Pressable, StyleSheet, Text, ViewStyle } from 'react-native'
432: import * as Haptics from 'expo-haptics'
433: import Animated, {
434:   useAnimatedStyle,
435:   useSharedValue,
436:   withSpring,
437: } from 'react-native-reanimated'
438: 
439: const AnimatedPressable = Animated.createAnimatedComponent(Pressable)
440: 
441: interface ButtonProps {
442:   title: string
443:   onPress: () => void
444:   variant?: 'primary' | 'secondary' | 'outline'
445:   disabled?: boolean
446: }
447: 
448: export function Button({
449:   title,
450:   onPress,
451:   variant = 'primary',
452:   disabled = false,
453: }: ButtonProps) {
454:   const scale = useSharedValue(1)
455: 
456:   const animatedStyle = useAnimatedStyle(() => ({
457:     transform: [{ scale: scale.value }],
458:   }))
459: 
460:   const handlePressIn = () => {
461:     scale.value = withSpring(0.95)
462:     if (Platform.OS !== 'web') {
463:       Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Light)
464:     }
465:   }
466: 
467:   const handlePressOut = () => {
468:     scale.value = withSpring(1)
469:   }
470: 
471:   return (
472:     <AnimatedPressable
473:       onPress={onPress}
474:       onPressIn={handlePressIn}
475:       onPressOut={handlePressOut}
476:       disabled={disabled}
477:       style={[
478:         styles.button,
479:         styles[variant],
480:         disabled && styles.disabled,
481:         animatedStyle,
482:       ]}
483:     >
484:       <Text style={[styles.text, styles[`${variant}Text`]]}>{title}</Text>
485:     </AnimatedPressable>
486:   )
487: }
488: 
489: // Platform-specific files
490: // Button.ios.tsx - iOS-specific implementation
491: // Button.android.tsx - Android-specific implementation
492: // Button.web.tsx - Web-specific implementation
493: 
494: // Or use Platform.select
495: const styles = StyleSheet.create({
496:   button: {
497:     paddingVertical: 12,
498:     paddingHorizontal: 24,
499:     borderRadius: 8,
500:     alignItems: 'center',
501:     ...Platform.select({
502:       ios: {
503:         shadowColor: '#000',
504:         shadowOffset: { width: 0, height: 2 },
505:         shadowOpacity: 0.1,
506:         shadowRadius: 4,
507:       },
508:       android: {
509:         elevation: 4,
510:       },
511:     }),
512:   },
513:   primary: {
514:     backgroundColor: '#007AFF',
515:   },
516:   secondary: {
517:     backgroundColor: '#5856D6',
518:   },
519:   outline: {
520:     backgroundColor: 'transparent',
521:     borderWidth: 1,
522:     borderColor: '#007AFF',
523:   },
524:   disabled: {
525:     opacity: 0.5,
526:   },
527:   text: {
528:     fontSize: 16,
529:     fontWeight: '600',
530:   },
531:   primaryText: {
532:     color: '#FFFFFF',
533:   },
534:   secondaryText: {
535:     color: '#FFFFFF',
536:   },
537:   outlineText: {
538:     color: '#007AFF',
539:   },
540: })
541: ```
542: 
543: ### Pattern 6: Performance Optimization
544: 
545: ```typescript
546: // components/ProductList.tsx
547: import { FlashList } from '@shopify/flash-list'
548: import { memo, useCallback } from 'react'
549: 
550: interface ProductListProps {
551:   products: Product[]
552:   onProductPress: (id: string) => void
553: }
554: 
555: // Memoize list item
556: const ProductItem = memo(function ProductItem({
557:   item,
558:   onPress,
559: }: {
560:   item: Product
561:   onPress: (id: string) => void
562: }) {
563:   const handlePress = useCallback(() => onPress(item.id), [item.id, onPress])
564: 
565:   return (
566:     <Pressable onPress={handlePress} style={styles.item}>
567:       <FastImage
568:         source={{ uri: item.image }}
569:         style={styles.image}
570:         resizeMode="cover"
571:       />
572:       <Text style={styles.title}>{item.name}</Text>
573:       <Text style={styles.price}>${item.price}</Text>
574:     </Pressable>
575:   )
576: })
577: 
578: export function ProductList({ products, onProductPress }: ProductListProps) {
579:   const renderItem = useCallback(
580:     ({ item }: { item: Product }) => (
581:       <ProductItem item={item} onPress={onProductPress} />
582:     ),
583:     [onProductPress]
584:   )
585: 
586:   const keyExtractor = useCallback((item: Product) => item.id, [])
587: 
588:   return (
589:     <FlashList
590:       data={products}
591:       renderItem={renderItem}
592:       keyExtractor={keyExtractor}
593:       estimatedItemSize={100}
594:       // Performance optimizations
595:       removeClippedSubviews={true}
596:       maxToRenderPerBatch={10}
597:       windowSize={5}
598:       // Pull to refresh
599:       onRefresh={onRefresh}
600:       refreshing={isRefreshing}
601:     />
602:   )
603: }
604: ```
605: 
606: ## EAS Build & Submit
607: 
608: ```json
609: // eas.json
610: {
611:   "cli": { "version": ">= 5.0.0" },
612:   "build": {
613:     "development": {
614:       "developmentClient": true,
615:       "distribution": "internal",
616:       "ios": { "simulator": true }
617:     },
618:     "preview": {
619:       "distribution": "internal",
620:       "android": { "buildType": "apk" }
621:     },
622:     "production": {
623:       "autoIncrement": true
624:     }
625:   },
626:   "submit": {
627:     "production": {
628:       "ios": { "appleId": "your@email.com", "ascAppId": "123456789" },
629:       "android": { "serviceAccountKeyPath": "./google-services.json" }
630:     }
631:   }
632: }
633: ```
634: 
635: ```bash
636: # Build commands
637: eas build --platform ios --profile development
638: eas build --platform android --profile preview
639: eas build --platform all --profile production
640: 
641: # Submit to stores
642: eas submit --platform ios
643: eas submit --platform android
644: 
645: # OTA updates
646: eas update --branch production --message "Bug fixes"
647: ```
648: 
649: ## Best Practices
650: 
651: ### Do's
652: - **Use Expo** - Faster development, OTA updates, managed native code
653: - **FlashList over FlatList** - Better performance for long lists
654: - **Memoize components** - Prevent unnecessary re-renders
655: - **Use Reanimated** - 60fps animations on native thread
656: - **Test on real devices** - Simulators miss real-world issues
657: 
658: ### Don'ts
659: - **Don't inline styles** - Use StyleSheet.create for performance
660: - **Don't fetch in render** - Use useEffect or React Query
661: - **Don't ignore platform differences** - Test on both iOS and Android
662: - **Don't store secrets in code** - Use environment variables
663: - **Don't skip error boundaries** - Mobile crashes are unforgiving
664: 
665: ## Resources
666: 
667: - [Expo Documentation](https://docs.expo.dev/)
668: - [Expo Router](https://docs.expo.dev/router/introduction/)
669: - [React Native Performance](https://reactnative.dev/docs/performance)
670: - [FlashList](https://shopify.github.io/flash-list/)
````

## File: guides/react-native-architecture/GUIDE.md
````markdown
 1: ---
 2: name: react-native-architecture
 3: description: "Production-ready patterns for React Native development with Expo, including navigation, state management, native modules, and offline-first architecture."
 4: risk: safe
 5: source: community
 6: date_added: "2026-02-27"
 7: ---
 8: 
 9: # React Native Architecture
10: 
11: Production-ready patterns for React Native development with Expo, including navigation, state management, native modules, and offline-first architecture.
12: 
13: ## Use this skill when
14: 
15: - Starting a new React Native or Expo project
16: - Implementing complex navigation patterns
17: - Integrating native modules and platform APIs
18: - Building offline-first mobile applications
19: - Optimizing React Native performance
20: - Setting up CI/CD for mobile releases
21: 
22: ## Do not use this skill when
23: 
24: - The task is unrelated to react native architecture
25: - You need a different domain or tool outside this scope
26: 
27: ## Instructions
28: 
29: - Clarify goals, constraints, and required inputs.
30: - Apply relevant best practices and validate outcomes.
31: - Provide actionable steps and verification.
32: - If detailed examples are required, open `resources/implementation-playbook.md`.
33: 
34: ## Resources
35: 
36: - `resources/implementation-playbook.md` for detailed patterns and examples.
37: 
38: ## Limitations
39: - Use this skill only when the task clearly matches the scope described above.
40: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
41: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/react-native-skills/rules/_sections.md
````markdown
 1: # Sections
 2: 
 3: This file defines all sections, their ordering, impact levels, and descriptions.
 4: The section ID (in parentheses) is the filename prefix used to group rules.
 5: 
 6: ---
 7: 
 8: ## 1. Core Rendering (rendering)
 9: 
10: **Impact:** CRITICAL  
11: **Description:** Fundamental React Native rendering rules. Violations cause
12: runtime crashes or broken UI.
13: 
14: ## 2. List Performance (list-performance)
15: 
16: **Impact:** HIGH  
17: **Description:** Optimizing virtualized lists (FlatList, LegendList, FlashList)
18: for smooth scrolling and fast updates.
19: 
20: ## 3. Animation (animation)
21: 
22: **Impact:** HIGH  
23: **Description:** GPU-accelerated animations, Reanimated patterns, and avoiding
24: render thrashing during gestures.
25: 
26: ## 4. Scroll Performance (scroll)
27: 
28: **Impact:** HIGH  
29: **Description:** Tracking scroll position without causing render thrashing.
30: 
31: ## 5. Navigation (navigation)
32: 
33: **Impact:** HIGH  
34: **Description:** Using native navigators for stack and tab navigation instead of
35: JS-based alternatives.
36: 
37: ## 6. React State (react-state)
38: 
39: **Impact:** MEDIUM  
40: **Description:** Patterns for managing React state to avoid stale closures and
41: unnecessary re-renders.
42: 
43: ## 7. State Architecture (state)
44: 
45: **Impact:** MEDIUM  
46: **Description:** Ground truth principles for state variables and derived values.
47: 
48: ## 8. React Compiler (react-compiler)
49: 
50: **Impact:** MEDIUM  
51: **Description:** Compatibility patterns for React Compiler with React Native and
52: Reanimated.
53: 
54: ## 9. User Interface (ui)
55: 
56: **Impact:** MEDIUM  
57: **Description:** Native UI patterns for images, menus, modals, styling, and
58: platform-consistent interfaces.
59: 
60: ## 10. Design System (design-system)
61: 
62: **Impact:** MEDIUM  
63: **Description:** Architecture patterns for building maintainable component
64: libraries.
65: 
66: ## 11. Monorepo (monorepo)
67: 
68: **Impact:** LOW  
69: **Description:** Dependency management and native module configuration in
70: monorepos.
71: 
72: ## 12. Third-Party Dependencies (imports)
73: 
74: **Impact:** LOW  
75: **Description:** Wrapping and re-exporting third-party dependencies for
76: maintainability.
77: 
78: ## 13. JavaScript (js)
79: 
80: **Impact:** LOW  
81: **Description:** Micro-optimizations like hoisting expensive object creation.
82: 
83: ## 14. Fonts (fonts)
84: 
85: **Impact:** LOW  
86: **Description:** Native font loading for improved performance.
````

## File: guides/react-native-skills/rules/_template.md
````markdown
 1: ---
 2: title: Rule Title Here
 3: impact: MEDIUM
 4: impactDescription: Optional description of impact (e.g., "20-50% improvement")
 5: tags: tag1, tag2
 6: ---
 7: 
 8: ## Rule Title Here
 9: 
10: **Impact: MEDIUM (optional impact description)**
11: 
12: Brief explanation of the rule and why it matters. This should be clear and concise, explaining the performance implications.
13: 
14: **Incorrect (description of what's wrong):**
15: 
16: ```typescript
17: // Bad code example here
18: const bad = example()
19: ```
20: 
21: **Correct (description of what's right):**
22: 
23: ```typescript
24: // Good code example here
25: const good = example()
26: ```
27: 
28: Reference: [Link to documentation or resource](https://example.com)
````

## File: guides/react-native-skills/rules/animation-derived-value.md
````markdown
 1: ---
 2: title: Prefer useDerivedValue Over useAnimatedReaction
 3: impact: MEDIUM
 4: impactDescription: cleaner code, automatic dependency tracking
 5: tags: animation, reanimated, derived-value
 6: ---
 7: 
 8: ## Prefer useDerivedValue Over useAnimatedReaction
 9: 
10: When deriving a shared value from another, use `useDerivedValue` instead of
11: `useAnimatedReaction`. Derived values are declarative, automatically track
12: dependencies, and return a value you can use directly. Animated reactions are
13: for side effects, not derivations.
14: 
15: **Incorrect (useAnimatedReaction for derivation):**
16: 
17: ```tsx
18: import { useSharedValue, useAnimatedReaction } from 'react-native-reanimated'
19: 
20: function MyComponent() {
21:   const progress = useSharedValue(0)
22:   const opacity = useSharedValue(1)
23: 
24:   useAnimatedReaction(
25:     () => progress.value,
26:     (current) => {
27:       opacity.value = 1 - current
28:     }
29:   )
30: 
31:   // ...
32: }
33: ```
34: 
35: **Correct (useDerivedValue):**
36: 
37: ```tsx
38: import { useSharedValue, useDerivedValue } from 'react-native-reanimated'
39: 
40: function MyComponent() {
41:   const progress = useSharedValue(0)
42: 
43:   const opacity = useDerivedValue(() => 1 - progress.get())
44: 
45:   // ...
46: }
47: ```
48: 
49: Use `useAnimatedReaction` only for side effects that don't produce a value
50: (e.g., triggering haptics, logging, calling `runOnJS`).
51: 
52: Reference:
53: [Reanimated useDerivedValue](https://docs.swmansion.com/react-native-reanimated/docs/core/useDerivedValue)
````

## File: guides/react-native-skills/rules/animation-gesture-detector-press.md
````markdown
 1: ---
 2: title: Use GestureDetector for Animated Press States
 3: impact: MEDIUM
 4: impactDescription: UI thread animations, smoother press feedback
 5: tags: animation, gestures, press, reanimated
 6: ---
 7: 
 8: ## Use GestureDetector for Animated Press States
 9: 
10: For animated press states (scale, opacity on press), use `GestureDetector` with
11: `Gesture.Tap()` and shared values instead of Pressable's
12: `onPressIn`/`onPressOut`. Gesture callbacks run on the UI thread as worklets—no
13: JS thread round-trip for press animations.
14: 
15: **Incorrect (Pressable with JS thread callbacks):**
16: 
17: ```tsx
18: import { Pressable } from 'react-native'
19: import Animated, {
20:   useSharedValue,
21:   useAnimatedStyle,
22:   withTiming,
23: } from 'react-native-reanimated'
24: 
25: function AnimatedButton({ onPress }: { onPress: () => void }) {
26:   const scale = useSharedValue(1)
27: 
28:   const animatedStyle = useAnimatedStyle(() => ({
29:     transform: [{ scale: scale.value }],
30:   }))
31: 
32:   return (
33:     <Pressable
34:       onPress={onPress}
35:       onPressIn={() => (scale.value = withTiming(0.95))}
36:       onPressOut={() => (scale.value = withTiming(1))}
37:     >
38:       <Animated.View style={animatedStyle}>
39:         <Text>Press me</Text>
40:       </Animated.View>
41:     </Pressable>
42:   )
43: }
44: ```
45: 
46: **Correct (GestureDetector with UI thread worklets):**
47: 
48: ```tsx
49: import { Gesture, GestureDetector } from 'react-native-gesture-handler'
50: import Animated, {
51:   useSharedValue,
52:   useAnimatedStyle,
53:   withTiming,
54:   interpolate,
55:   runOnJS,
56: } from 'react-native-reanimated'
57: 
58: function AnimatedButton({ onPress }: { onPress: () => void }) {
59:   // Store the press STATE (0 = not pressed, 1 = pressed)
60:   const pressed = useSharedValue(0)
61: 
62:   const tap = Gesture.Tap()
63:     .onBegin(() => {
64:       pressed.set(withTiming(1))
65:     })
66:     .onFinalize(() => {
67:       pressed.set(withTiming(0))
68:     })
69:     .onEnd(() => {
70:       runOnJS(onPress)()
71:     })
72: 
73:   // Derive visual values from the state
74:   const animatedStyle = useAnimatedStyle(() => ({
75:     transform: [
76:       { scale: interpolate(withTiming(pressed.get()), [0, 1], [1, 0.95]) },
77:     ],
78:   }))
79: 
80:   return (
81:     <GestureDetector gesture={tap}>
82:       <Animated.View style={animatedStyle}>
83:         <Text>Press me</Text>
84:       </Animated.View>
85:     </GestureDetector>
86:   )
87: }
88: ```
89: 
90: Store the press **state** (0 or 1), then derive the scale via `interpolate`.
91: This keeps the shared value as ground truth. Use `runOnJS` to call JS functions
92: from worklets. Use `.set()` and `.get()` for React Compiler compatibility.
93: 
94: Reference:
95: [Gesture Handler Tap Gesture](https://docs.swmansion.com/react-native-gesture-handler/docs/gestures/tap-gesture)
````

## File: guides/react-native-skills/rules/animation-gpu-properties.md
````markdown
 1: ---
 2: title: Animate Transform and Opacity Instead of Layout Properties
 3: impact: HIGH
 4: impactDescription: GPU-accelerated animations, no layout recalculation
 5: tags: animation, performance, reanimated, transform, opacity
 6: ---
 7: 
 8: ## Animate Transform and Opacity Instead of Layout Properties
 9: 
10: Avoid animating `width`, `height`, `top`, `left`, `margin`, or `padding`. These trigger layout recalculation on every frame. Instead, use `transform` (scale, translate) and `opacity` which run on the GPU without triggering layout.
11: 
12: **Incorrect (animates height, triggers layout every frame):**
13: 
14: ```tsx
15: import Animated, { useAnimatedStyle, withTiming } from 'react-native-reanimated'
16: 
17: function CollapsiblePanel({ expanded }: { expanded: boolean }) {
18:   const animatedStyle = useAnimatedStyle(() => ({
19:     height: withTiming(expanded ? 200 : 0), // triggers layout on every frame
20:     overflow: 'hidden',
21:   }))
22: 
23:   return <Animated.View style={animatedStyle}>{children}</Animated.View>
24: }
25: ```
26: 
27: **Correct (animates scaleY, GPU-accelerated):**
28: 
29: ```tsx
30: import Animated, { useAnimatedStyle, withTiming } from 'react-native-reanimated'
31: 
32: function CollapsiblePanel({ expanded }: { expanded: boolean }) {
33:   const animatedStyle = useAnimatedStyle(() => ({
34:     transform: [
35:       { scaleY: withTiming(expanded ? 1 : 0) },
36:     ],
37:     opacity: withTiming(expanded ? 1 : 0),
38:   }))
39: 
40:   return (
41:     <Animated.View style={[{ height: 200, transformOrigin: 'top' }, animatedStyle]}>
42:       {children}
43:     </Animated.View>
44:   )
45: }
46: ```
47: 
48: **Correct (animates translateY for slide animations):**
49: 
50: ```tsx
51: import Animated, { useAnimatedStyle, withTiming } from 'react-native-reanimated'
52: 
53: function SlideIn({ visible }: { visible: boolean }) {
54:   const animatedStyle = useAnimatedStyle(() => ({
55:     transform: [
56:       { translateY: withTiming(visible ? 0 : 100) },
57:     ],
58:     opacity: withTiming(visible ? 1 : 0),
59:   }))
60: 
61:   return <Animated.View style={animatedStyle}>{children}</Animated.View>
62: }
63: ```
64: 
65: GPU-accelerated properties: `transform` (translate, scale, rotate), `opacity`. Everything else triggers layout.
````

## File: guides/react-native-skills/rules/design-system-compound-components.md
````markdown
 1: ---
 2: title: Use Compound Components Over Polymorphic Children
 3: impact: MEDIUM
 4: impactDescription: flexible composition, clearer API
 5: tags: design-system, components, composition
 6: ---
 7: 
 8: ## Use Compound Components Over Polymorphic Children
 9: 
10: Don't create components that can accept a string if they aren't a text node. If
11: a component can receive a string child, it must be a dedicated `*Text`
12: component. For components like buttons, which can have both a View (or
13: Pressable) together with text, use compound components, such a `Button`,
14: `ButtonText`, and `ButtonIcon`.
15: 
16: **Incorrect (polymorphic children):**
17: 
18: ```tsx
19: import { Pressable, Text } from 'react-native'
20: 
21: type ButtonProps = {
22:   children: string | React.ReactNode
23:   icon?: React.ReactNode
24: }
25: 
26: function Button({ children, icon }: ButtonProps) {
27:   return (
28:     <Pressable>
29:       {icon}
30:       {typeof children === 'string' ? <Text>{children}</Text> : children}
31:     </Pressable>
32:   )
33: }
34: 
35: // Usage is ambiguous
36: <Button icon={<Icon />}>Save</Button>
37: <Button><CustomText>Save</CustomText></Button>
38: ```
39: 
40: **Correct (compound components):**
41: 
42: ```tsx
43: import { Pressable, Text } from 'react-native'
44: 
45: function Button({ children }: { children: React.ReactNode }) {
46:   return <Pressable>{children}</Pressable>
47: }
48: 
49: function ButtonText({ children }: { children: React.ReactNode }) {
50:   return <Text>{children}</Text>
51: }
52: 
53: function ButtonIcon({ children }: { children: React.ReactNode }) {
54:   return <>{children}</>
55: }
56: 
57: // Usage is explicit and composable
58: <Button>
59:   <ButtonIcon><SaveIcon /></ButtonIcon>
60:   <ButtonText>Save</ButtonText>
61: </Button>
62: 
63: <Button>
64:   <ButtonText>Cancel</ButtonText>
65: </Button>
66: ```
````

## File: guides/react-native-skills/rules/fonts-config-plugin.md
````markdown
 1: ---
 2: title: Load fonts natively at build time
 3: impact: LOW
 4: impactDescription: fonts available at launch, no async loading
 5: tags: fonts, expo, performance, config-plugin
 6: ---
 7: 
 8: ## Use Expo Config Plugin for Font Loading
 9: 
10: Use the `expo-font` config plugin to embed fonts at build time instead of
11: `useFonts` or `Font.loadAsync`. Embedded fonts are more efficient.
12: 
13: **Incorrect (async font loading):**
14: 
15: ```tsx
16: import { useFonts } from 'expo-font'
17: import { Text, View } from 'react-native'
18: 
19: function App() {
20:   const [fontsLoaded] = useFonts({
21:     'Geist-Bold': require('./assets/fonts/Geist-Bold.otf'),
22:   })
23: 
24:   if (!fontsLoaded) {
25:     return null
26:   }
27: 
28:   return (
29:     <View>
30:       <Text style={{ fontFamily: 'Geist-Bold' }}>Hello</Text>
31:     </View>
32:   )
33: }
34: ```
35: 
36: **Correct (config plugin, fonts embedded at build):**
37: 
38: ```json
39: // app.json
40: {
41:   "expo": {
42:     "plugins": [
43:       [
44:         "expo-font",
45:         {
46:           "fonts": ["./assets/fonts/Geist-Bold.otf"]
47:         }
48:       ]
49:     ]
50:   }
51: }
52: ```
53: 
54: ```tsx
55: import { Text, View } from 'react-native'
56: 
57: function App() {
58:   // No loading state needed—font is already available
59:   return (
60:     <View>
61:       <Text style={{ fontFamily: 'Geist-Bold' }}>Hello</Text>
62:     </View>
63:   )
64: }
65: ```
66: 
67: After adding fonts to the config plugin, run `npx expo prebuild` and rebuild the
68: native app.
69: 
70: Reference:
71: [Expo Font Documentation](https://docs.expo.dev/versions/latest/sdk/font/)
````

## File: guides/react-native-skills/rules/imports-design-system-folder.md
````markdown
 1: ---
 2: title: Import from Design System Folder
 3: impact: LOW
 4: impactDescription: enables global changes and easy refactoring
 5: tags: imports, architecture, design-system
 6: ---
 7: 
 8: ## Import from Design System Folder
 9: 
10: Re-export dependencies from a design system folder. App code imports from there,
11: not directly from packages. This enables global changes and easy refactoring.
12: 
13: **Incorrect (imports directly from package):**
14: 
15: ```tsx
16: import { View, Text } from 'react-native'
17: import { Button } from '@ui/button'
18: 
19: function Profile() {
20:   return (
21:     <View>
22:       <Text>Hello</Text>
23:       <Button>Save</Button>
24:     </View>
25:   )
26: }
27: ```
28: 
29: **Correct (imports from design system):**
30: 
31: ```tsx
32: // components/view.tsx
33: import { View as RNView } from 'react-native'
34: 
35: // ideal: pick the props you will actually use to control implementation
36: export function View(
37:   props: Pick<React.ComponentProps<typeof RNView>, 'style' | 'children'>
38: ) {
39:   return <RNView {...props} />
40: }
41: ```
42: 
43: ```tsx
44: // components/text.tsx
45: export { Text } from 'react-native'
46: ```
47: 
48: ```tsx
49: // components/button.tsx
50: export { Button } from '@ui/button'
51: ```
52: 
53: ```tsx
54: import { View } from '@/components/view'
55: import { Text } from '@/components/text'
56: import { Button } from '@/components/button'
57: 
58: function Profile() {
59:   return (
60:     <View>
61:       <Text>Hello</Text>
62:       <Button>Save</Button>
63:     </View>
64:   )
65: }
66: ```
67: 
68: Start by simply re-exporting. Customize later without changing app code.
````

## File: guides/react-native-skills/rules/js-hoist-intl.md
````markdown
 1: ---
 2: title: Hoist Intl Formatter Creation
 3: impact: LOW-MEDIUM
 4: impactDescription: avoids expensive object recreation
 5: tags: javascript, intl, optimization, memoization
 6: ---
 7: 
 8: ## Hoist Intl Formatter Creation
 9: 
10: Don't create `Intl.DateTimeFormat`, `Intl.NumberFormat`, or
11: `Intl.RelativeTimeFormat` inside render or loops. These are expensive to
12: instantiate. Hoist to module scope when the locale/options are static.
13: 
14: **Incorrect (new formatter every render):**
15: 
16: ```tsx
17: function Price({ amount }: { amount: number }) {
18:   const formatter = new Intl.NumberFormat('en-US', {
19:     style: 'currency',
20:     currency: 'USD',
21:   })
22:   return <Text>{formatter.format(amount)}</Text>
23: }
24: ```
25: 
26: **Correct (hoisted to module scope):**
27: 
28: ```tsx
29: const currencyFormatter = new Intl.NumberFormat('en-US', {
30:   style: 'currency',
31:   currency: 'USD',
32: })
33: 
34: function Price({ amount }: { amount: number }) {
35:   return <Text>{currencyFormatter.format(amount)}</Text>
36: }
37: ```
38: 
39: **For dynamic locales, memoize:**
40: 
41: ```tsx
42: const dateFormatter = useMemo(
43:   () => new Intl.DateTimeFormat(locale, { dateStyle: 'medium' }),
44:   [locale]
45: )
46: ```
47: 
48: **Common formatters to hoist:**
49: 
50: ```tsx
51: // Module-level formatters
52: const dateFormatter = new Intl.DateTimeFormat('en-US', { dateStyle: 'medium' })
53: const timeFormatter = new Intl.DateTimeFormat('en-US', { timeStyle: 'short' })
54: const percentFormatter = new Intl.NumberFormat('en-US', { style: 'percent' })
55: const relativeFormatter = new Intl.RelativeTimeFormat('en-US', {
56:   numeric: 'auto',
57: })
58: ```
59: 
60: Creating `Intl` objects is significantly more expensive than `RegExp` or plain
61: objects—each instantiation parses locale data and builds internal lookup tables.
````

## File: guides/react-native-skills/rules/list-performance-callbacks.md
````markdown
 1: ---
 2: title: Hoist callbacks to the root of lists
 3: impact: MEDIUM
 4: impactDescription: Fewer re-renders and faster lists
 5: tags: tag1, tag2
 6: ---
 7: 
 8: ## List performance callbacks
 9: 
10: **Impact: HIGH (Fewer re-renders and faster lists)**
11: 
12: When passing callback functions to list items, create a single instance of the
13: callback at the root of the list. Items should then call it with a unique
14: identifier.
15: 
16: **Incorrect (creates a new callback on each render):**
17: 
18: ```typescript
19: return (
20:   <LegendList
21:     renderItem={({ item }) => {
22:       // bad: creates a new callback on each render
23:       const onPress = () => handlePress(item.id)
24:       return <Item key={item.id} item={item} onPress={onPress} />
25:     }}
26:   />
27: )
28: ```
29: 
30: **Correct (a single function instance passed to each item):**
31: 
32: ```typescript
33: const onPress = useCallback(() => handlePress(item.id), [handlePress, item.id])
34: 
35: return (
36:   <LegendList
37:     renderItem={({ item }) => (
38:       <Item key={item.id} item={item} onPress={onPress} />
39:     )}
40:   />
41: )
42: ```
43: 
44: Reference: [Link to documentation or resource](https://example.com)
````

## File: guides/react-native-skills/rules/list-performance-function-references.md
````markdown
  1: ---
  2: title: Optimize List Performance with Stable Object References
  3: impact: CRITICAL
  4: impactDescription: virtualization relies on reference stability
  5: tags: lists, performance, flatlist, virtualization
  6: ---
  7: 
  8: ## Optimize List Performance with Stable Object References
  9: 
 10: Don't map or filter data before passing to virtualized lists. Virtualization
 11: relies on object reference stability to know what changed—new references cause
 12: full re-renders of all visible items. Attempt to prevent frequent renders at the
 13: list-parent level.
 14: 
 15: Where needed, use context selectors within list items.
 16: 
 17: **Incorrect (creates new object references on every keystroke):**
 18: 
 19: ```tsx
 20: function DomainSearch() {
 21:   const { keyword, setKeyword } = useKeywordZustandState()
 22:   const { data: tlds } = useTlds()
 23: 
 24:   // Bad: creates new objects on every render, reparenting the entire list on every keystroke
 25:   const domains = tlds.map((tld) => ({
 26:     domain: `${keyword}.${tld.name}`,
 27:     tld: tld.name,
 28:     price: tld.price,
 29:   }))
 30: 
 31:   return (
 32:     <>
 33:       <TextInput value={keyword} onChangeText={setKeyword} />
 34:       <LegendList
 35:         data={domains}
 36:         renderItem={({ item }) => <DomainItem item={item} keyword={keyword} />}
 37:       />
 38:     </>
 39:   )
 40: }
 41: ```
 42: 
 43: **Correct (stable references, transform inside items):**
 44: 
 45: ```tsx
 46: const renderItem = ({ item }) => <DomainItem tld={item} />
 47: 
 48: function DomainSearch() {
 49:   const { data: tlds } = useTlds()
 50: 
 51:   return (
 52:     <LegendList
 53:       // good: as long as the data is stable, LegendList will not re-render the entire list
 54:       data={tlds}
 55:       renderItem={renderItem}
 56:     />
 57:   )
 58: }
 59: 
 60: function DomainItem({ tld }: { tld: Tld }) {
 61:   // good: transform within items, and don't pass the dynamic data as a prop
 62:   // good: use a selector function from zustand to receive a stable string back
 63:   const domain = useKeywordZustandState((s) => s.keyword + '.' + tld.name)
 64:   return <Text>{domain}</Text>
 65: }
 66: ```
 67: 
 68: **Updating parent array reference:**
 69: 
 70: Creating a new array instance can be okay, as long as its inner object
 71: references are stable. For instance, if you sort a list of objects:
 72: 
 73: ```tsx
 74: // good: creates a new array instance without mutating the inner objects
 75: // good: parent array reference is unaffected by typing and updating "keyword"
 76: const sortedTlds = tlds.toSorted((a, b) => a.name.localeCompare(b.name))
 77: 
 78: return <LegendList data={sortedTlds} renderItem={renderItem} />
 79: ```
 80: 
 81: Even though this creates a new array instance `sortedTlds`, the inner object
 82: references are stable.
 83: 
 84: **With zustand for dynamic data (avoids parent re-renders):**
 85: 
 86: ```tsx
 87: const useSearchStore = create<{ keyword: string }>(() => ({ keyword: '' }))
 88: 
 89: function DomainSearch() {
 90:   const { data: tlds } = useTlds()
 91: 
 92:   return (
 93:     <>
 94:       <SearchInput />
 95:       <LegendList
 96:         data={tlds}
 97:         // if you aren't using React Compiler, wrap renderItem with useCallback
 98:         renderItem={({ item }) => <DomainItem tld={item} />}
 99:       />
100:     </>
101:   )
102: }
103: 
104: function DomainItem({ tld }: { tld: Tld }) {
105:   // Select only what you need—component only re-renders when keyword changes
106:   const keyword = useSearchStore((s) => s.keyword)
107:   const domain = `${keyword}.${tld.name}`
108:   return <Text>{domain}</Text>
109: }
110: ```
111: 
112: Virtualization can now skip items that haven't changed when typing. Only visible
113: items (~20) re-render on keystroke, rather than the parent.
114: 
115: **Deriving state within list items based on parent data (avoids parent
116: re-renders):**
117: 
118: For components where the data is conditional based on the parent state, this
119: pattern is even more important. For example, if you are checking if an item is
120: favorited, toggling favorites only re-renders one component if the item itself
121: is in charge of accessing the state rather than the parent:
122: 
123: ```tsx
124: function DomainItemFavoriteButton({ tld }: { tld: Tld }) {
125:   const isFavorited = useFavoritesStore((s) => s.favorites.has(tld.id))
126:   return <TldFavoriteButton isFavorited={isFavorited} />
127: }
128: ```
129: 
130: Note: if you're using the React Compiler, you can read React Context values
131: directly within list items. Although this is slightly slower than using a
132: Zustand selector in most cases, the effect may be negligible.
````

## File: guides/react-native-skills/rules/list-performance-images.md
````markdown
 1: ---
 2: title: Use Compressed Images in Lists
 3: impact: HIGH
 4: impactDescription: faster load times, less memory
 5: tags: lists, images, performance, optimization
 6: ---
 7: 
 8: ## Use Compressed Images in Lists
 9: 
10: Always load compressed, appropriately-sized images in lists. Full-resolution
11: images consume excessive memory and cause scroll jank. Request thumbnails from
12: your server or use an image CDN with resize parameters.
13: 
14: **Incorrect (full-resolution images):**
15: 
16: ```tsx
17: function ProductItem({ product }: { product: Product }) {
18:   return (
19:     <View>
20:       {/* 4000x3000 image loaded for a 100x100 thumbnail */}
21:       <Image
22:         source={{ uri: product.imageUrl }}
23:         style={{ width: 100, height: 100 }}
24:       />
25:       <Text>{product.name}</Text>
26:     </View>
27:   )
28: }
29: ```
30: 
31: **Correct (request appropriately-sized image):**
32: 
33: ```tsx
34: function ProductItem({ product }: { product: Product }) {
35:   // Request a 200x200 image (2x for retina)
36:   const thumbnailUrl = `${product.imageUrl}?w=200&h=200&fit=cover`
37: 
38:   return (
39:     <View>
40:       <Image
41:         source={{ uri: thumbnailUrl }}
42:         style={{ width: 100, height: 100 }}
43:         contentFit='cover'
44:       />
45:       <Text>{product.name}</Text>
46:     </View>
47:   )
48: }
49: ```
50: 
51: Use an optimized image component with built-in caching and placeholder support,
52: such as `expo-image` or `SolitoImage` (which uses `expo-image` under the hood).
53: Request images at 2x the display size for retina screens.
````

## File: guides/react-native-skills/rules/list-performance-inline-objects.md
````markdown
 1: ---
 2: title: Avoid Inline Objects in renderItem
 3: impact: HIGH
 4: impactDescription: prevents unnecessary re-renders of memoized list items
 5: tags: lists, performance, flatlist, virtualization, memo
 6: ---
 7: 
 8: ## Avoid Inline Objects in renderItem
 9: 
10: Don't create new objects inside `renderItem` to pass as props. Inline objects
11: create new references on every render, breaking memoization. Pass primitive
12: values directly from `item` instead.
13: 
14: **Incorrect (inline object breaks memoization):**
15: 
16: ```tsx
17: function UserList({ users }: { users: User[] }) {
18:   return (
19:     <LegendList
20:       data={users}
21:       renderItem={({ item }) => (
22:         <UserRow
23:           // Bad: new object on every render
24:           user={{ id: item.id, name: item.name, avatar: item.avatar }}
25:         />
26:       )}
27:     />
28:   )
29: }
30: ```
31: 
32: **Incorrect (inline style object):**
33: 
34: ```tsx
35: renderItem={({ item }) => (
36:   <UserRow
37:     name={item.name}
38:     // Bad: new style object on every render
39:     style={{ backgroundColor: item.isActive ? 'green' : 'gray' }}
40:   />
41: )}
42: ```
43: 
44: **Correct (pass item directly or primitives):**
45: 
46: ```tsx
47: function UserList({ users }: { users: User[] }) {
48:   return (
49:     <LegendList
50:       data={users}
51:       renderItem={({ item }) => (
52:         // Good: pass the item directly
53:         <UserRow user={item} />
54:       )}
55:     />
56:   )
57: }
58: ```
59: 
60: **Correct (pass primitives, derive inside child):**
61: 
62: ```tsx
63: renderItem={({ item }) => (
64:   <UserRow
65:     id={item.id}
66:     name={item.name}
67:     isActive={item.isActive}
68:   />
69: )}
70: 
71: const UserRow = memo(function UserRow({ id, name, isActive }: Props) {
72:   // Good: derive style inside memoized component
73:   const backgroundColor = isActive ? 'green' : 'gray'
74:   return <View style={[styles.row, { backgroundColor }]}>{/* ... */}</View>
75: })
76: ```
77: 
78: **Correct (hoist static styles in module scope):**
79: 
80: ```tsx
81: const activeStyle = { backgroundColor: 'green' }
82: const inactiveStyle = { backgroundColor: 'gray' }
83: 
84: renderItem={({ item }) => (
85:   <UserRow
86:     name={item.name}
87:     // Good: stable references
88:     style={item.isActive ? activeStyle : inactiveStyle}
89:   />
90: )}
91: ```
92: 
93: Passing primitives or stable references allows `memo()` to skip re-renders when
94: the actual values haven't changed.
95: 
96: **Note:** If you have the React Compiler enabled, it handles memoization
97: automatically and these manual optimizations become less critical.
````

## File: guides/react-native-skills/rules/list-performance-item-expensive.md
````markdown
 1: ---
 2: title: Keep List Items Lightweight
 3: impact: HIGH
 4: impactDescription: reduces render time for visible items during scroll
 5: tags: lists, performance, virtualization, hooks
 6: ---
 7: 
 8: ## Keep List Items Lightweight
 9: 
10: List items should be as inexpensive as possible to render. Minimize hooks, avoid
11: queries, and limit React Context access. Virtualized lists render many items
12: during scroll—expensive items cause jank.
13: 
14: **Incorrect (heavy list item):**
15: 
16: ```tsx
17: function ProductRow({ id }: { id: string }) {
18:   // Bad: query inside list item
19:   const { data: product } = useQuery(['product', id], () => fetchProduct(id))
20:   // Bad: multiple context accesses
21:   const theme = useContext(ThemeContext)
22:   const user = useContext(UserContext)
23:   const cart = useContext(CartContext)
24:   // Bad: expensive computation
25:   const recommendations = useMemo(
26:     () => computeRecommendations(product),
27:     [product]
28:   )
29: 
30:   return <View>{/* ... */}</View>
31: }
32: ```
33: 
34: **Correct (lightweight list item):**
35: 
36: ```tsx
37: function ProductRow({ name, price, imageUrl }: Props) {
38:   // Good: receives only primitives, minimal hooks
39:   return (
40:     <View>
41:       <Image source={{ uri: imageUrl }} />
42:       <Text>{name}</Text>
43:       <Text>{price}</Text>
44:     </View>
45:   )
46: }
47: ```
48: 
49: **Move data fetching to parent:**
50: 
51: ```tsx
52: // Parent fetches all data once
53: function ProductList() {
54:   const { data: products } = useQuery(['products'], fetchProducts)
55: 
56:   return (
57:     <LegendList
58:       data={products}
59:       renderItem={({ item }) => (
60:         <ProductRow name={item.name} price={item.price} imageUrl={item.image} />
61:       )}
62:     />
63:   )
64: }
65: ```
66: 
67: **For shared values, use Zustand selectors instead of Context:**
68: 
69: ```tsx
70: // Incorrect: Context causes re-render when any cart value changes
71: function ProductRow({ id, name }: Props) {
72:   const { items } = useContext(CartContext)
73:   const inCart = items.includes(id)
74:   // ...
75: }
76: 
77: // Correct: Zustand selector only re-renders when this specific value changes
78: function ProductRow({ id, name }: Props) {
79:   // use Set.has (created once at the root) instead of Array.includes()
80:   const inCart = useCartStore((s) => s.items.has(id))
81:   // ...
82: }
83: ```
84: 
85: **Guidelines for list items:**
86: 
87: - No queries or data fetching
88: - No expensive computations (move to parent or memoize at parent level)
89: - Prefer Zustand selectors over React Context
90: - Minimize useState/useEffect hooks
91: - Pass pre-computed values as props
92: 
93: The goal: list items should be simple rendering functions that take props and
94: return JSX.
````

## File: guides/react-native-skills/rules/list-performance-item-memo.md
````markdown
 1: ---
 2: title: Pass Primitives to List Items for Memoization
 3: impact: HIGH
 4: impactDescription: enables effective memo() comparison
 5: tags: lists, performance, memo, primitives
 6: ---
 7: 
 8: ## Pass Primitives to List Items for Memoization
 9: 
10: When possible, pass only primitive values (strings, numbers, booleans) as props
11: to list item components. Primitives enable shallow comparison in `memo()` to
12: work correctly, skipping re-renders when values haven't changed.
13: 
14: **Incorrect (object prop requires deep comparison):**
15: 
16: ```tsx
17: type User = { id: string; name: string; email: string; avatar: string }
18: 
19: const UserRow = memo(function UserRow({ user }: { user: User }) {
20:   // memo() compares user by reference, not value
21:   // If parent creates new user object, this re-renders even if data is same
22:   return <Text>{user.name}</Text>
23: })
24: 
25: renderItem={({ item }) => <UserRow user={item} />}
26: ```
27: 
28: This can still be optimized, but it is harder to memoize properly.
29: 
30: **Correct (primitive props enable shallow comparison):**
31: 
32: ```tsx
33: const UserRow = memo(function UserRow({
34:   id,
35:   name,
36:   email,
37: }: {
38:   id: string
39:   name: string
40:   email: string
41: }) {
42:   // memo() compares each primitive directly
43:   // Re-renders only if id, name, or email actually changed
44:   return <Text>{name}</Text>
45: })
46: 
47: renderItem={({ item }) => (
48:   <UserRow id={item.id} name={item.name} email={item.email} />
49: )}
50: ```
51: 
52: **Pass only what you need:**
53: 
54: ```tsx
55: // Incorrect: passing entire item when you only need name
56: <UserRow user={item} />
57: 
58: // Correct: pass only the fields the component uses
59: <UserRow name={item.name} avatarUrl={item.avatar} />
60: ```
61: 
62: **For callbacks, hoist or use item ID:**
63: 
64: ```tsx
65: // Incorrect: inline function creates new reference
66: <UserRow name={item.name} onPress={() => handlePress(item.id)} />
67: 
68: // Correct: pass ID, handle in child
69: <UserRow id={item.id} name={item.name} />
70: 
71: const UserRow = memo(function UserRow({ id, name }: Props) {
72:   const handlePress = useCallback(() => {
73:     // use id here
74:   }, [id])
75:   return <Pressable onPress={handlePress}><Text>{name}</Text></Pressable>
76: })
77: ```
78: 
79: Primitive props make memoization predictable and effective.
80: 
81: **Note:** If you have the React Compiler enabled, you do not need to use
82: `memo()` or `useCallback()`, but the object references still apply.
````

## File: guides/react-native-skills/rules/list-performance-item-types.md
````markdown
  1: ---
  2: title: Use Item Types for Heterogeneous Lists
  3: impact: HIGH
  4: impactDescription: efficient recycling, less layout thrashing
  5: tags: list, performance, recycling, heterogeneous, LegendList
  6: ---
  7: 
  8: ## Use Item Types for Heterogeneous Lists
  9: 
 10: When a list has different item layouts (messages, images, headers, etc.), use a
 11: `type` field on each item and provide `getItemType` to the list. This puts items
 12: into separate recycling pools so a message component never gets recycled into an
 13: image component.
 14: 
 15: **Incorrect (single component with conditionals):**
 16: 
 17: ```tsx
 18: type Item = { id: string; text?: string; imageUrl?: string; isHeader?: boolean }
 19: 
 20: function ListItem({ item }: { item: Item }) {
 21:   if (item.isHeader) {
 22:     return <HeaderItem title={item.text} />
 23:   }
 24:   if (item.imageUrl) {
 25:     return <ImageItem url={item.imageUrl} />
 26:   }
 27:   return <MessageItem text={item.text} />
 28: }
 29: 
 30: function Feed({ items }: { items: Item[] }) {
 31:   return (
 32:     <LegendList
 33:       data={items}
 34:       renderItem={({ item }) => <ListItem item={item} />}
 35:       recycleItems
 36:     />
 37:   )
 38: }
 39: ```
 40: 
 41: **Correct (typed items with separate components):**
 42: 
 43: ```tsx
 44: type HeaderItem = { id: string; type: 'header'; title: string }
 45: type MessageItem = { id: string; type: 'message'; text: string }
 46: type ImageItem = { id: string; type: 'image'; url: string }
 47: type FeedItem = HeaderItem | MessageItem | ImageItem
 48: 
 49: function Feed({ items }: { items: FeedItem[] }) {
 50:   return (
 51:     <LegendList
 52:       data={items}
 53:       keyExtractor={(item) => item.id}
 54:       getItemType={(item) => item.type}
 55:       renderItem={({ item }) => {
 56:         switch (item.type) {
 57:           case 'header':
 58:             return <SectionHeader title={item.title} />
 59:           case 'message':
 60:             return <MessageRow text={item.text} />
 61:           case 'image':
 62:             return <ImageRow url={item.url} />
 63:         }
 64:       }}
 65:       recycleItems
 66:     />
 67:   )
 68: }
 69: ```
 70: 
 71: **Why this matters:**
 72: 
 73: - **Recycling efficiency**: Items with the same type share a recycling pool
 74: - **No layout thrashing**: A header never recycles into an image cell
 75: - **Type safety**: TypeScript can narrow the item type in each branch
 76: - **Better size estimation**: Use `getEstimatedItemSize` with `itemType` for
 77:   accurate estimates per type
 78: 
 79: ```tsx
 80: <LegendList
 81:   data={items}
 82:   keyExtractor={(item) => item.id}
 83:   getItemType={(item) => item.type}
 84:   getEstimatedItemSize={(index, item, itemType) => {
 85:     switch (itemType) {
 86:       case 'header':
 87:         return 48
 88:       case 'message':
 89:         return 72
 90:       case 'image':
 91:         return 300
 92:       default:
 93:         return 72
 94:     }
 95:   }}
 96:   renderItem={({ item }) => {
 97:     /* ... */
 98:   }}
 99:   recycleItems
100: />
101: ```
102: 
103: Reference:
104: [LegendList getItemType](https://legendapp.com/open-source/list/api/props/#getitemtype-v2)
````

## File: guides/react-native-skills/rules/list-performance-virtualize.md
````markdown
 1: ---
 2: title: Use a List Virtualizer for Any List
 3: impact: HIGH
 4: impactDescription: reduced memory, faster mounts
 5: tags: lists, performance, virtualization, scrollview
 6: ---
 7: 
 8: ## Use a List Virtualizer for Any List
 9: 
10: Use a list virtualizer like LegendList or FlashList instead of ScrollView with
11: mapped children—even for short lists. Virtualizers only render visible items,
12: reducing memory usage and mount time. ScrollView renders all children upfront,
13: which gets expensive quickly.
14: 
15: **Incorrect (ScrollView renders all items at once):**
16: 
17: ```tsx
18: function Feed({ items }: { items: Item[] }) {
19:   return (
20:     <ScrollView>
21:       {items.map((item) => (
22:         <ItemCard key={item.id} item={item} />
23:       ))}
24:     </ScrollView>
25:   )
26: }
27: // 50 items = 50 components mounted, even if only 10 visible
28: ```
29: 
30: **Correct (virtualizer renders only visible items):**
31: 
32: ```tsx
33: import { LegendList } from '@legendapp/list'
34: 
35: function Feed({ items }: { items: Item[] }) {
36:   return (
37:     <LegendList
38:       data={items}
39:       // if you aren't using React Compiler, wrap these with useCallback
40:       renderItem={({ item }) => <ItemCard item={item} />}
41:       keyExtractor={(item) => item.id}
42:       estimatedItemSize={80}
43:     />
44:   )
45: }
46: // Only ~10-15 visible items mounted at a time
47: ```
48: 
49: **Alternative (FlashList):**
50: 
51: ```tsx
52: import { FlashList } from '@shopify/flash-list'
53: 
54: function Feed({ items }: { items: Item[] }) {
55:   return (
56:     <FlashList
57:       data={items}
58:       // if you aren't using React Compiler, wrap these with useCallback
59:       renderItem={({ item }) => <ItemCard item={item} />}
60:       keyExtractor={(item) => item.id}
61:     />
62:   )
63: }
64: ```
65: 
66: Benefits apply to any screen with scrollable content—profiles, settings, feeds,
67: search results. Default to virtualization.
````

## File: guides/react-native-skills/rules/monorepo-native-deps-in-app.md
````markdown
 1: ---
 2: title: Install Native Dependencies in App Directory
 3: impact: CRITICAL
 4: impactDescription: required for autolinking to work
 5: tags: monorepo, native, autolinking, installation
 6: ---
 7: 
 8: ## Install Native Dependencies in App Directory
 9: 
10: In a monorepo, packages with native code must be installed in the native app's
11: directory directly. Autolinking only scans the app's `node_modules`—it won't
12: find native dependencies installed in other packages.
13: 
14: **Incorrect (native dep in shared package only):**
15: 
16: ```
17: packages/
18:   ui/
19:     package.json  # has react-native-reanimated
20:   app/
21:     package.json  # missing react-native-reanimated
22: ```
23: 
24: Autolinking fails—native code not linked.
25: 
26: **Correct (native dep in app directory):**
27: 
28: ```
29: packages/
30:   ui/
31:     package.json  # has react-native-reanimated
32:   app/
33:     package.json  # also has react-native-reanimated
34: ```
35: 
36: ```json
37: // packages/app/package.json
38: {
39:   "dependencies": {
40:     "react-native-reanimated": "3.16.1"
41:   }
42: }
43: ```
44: 
45: Even if the shared package uses the native dependency, the app must also list it
46: for autolinking to detect and link the native code.
````

## File: guides/react-native-skills/rules/monorepo-single-dependency-versions.md
````markdown
 1: ---
 2: title: Use Single Dependency Versions Across Monorepo
 3: impact: MEDIUM
 4: impactDescription: avoids duplicate bundles, version conflicts
 5: tags: monorepo, dependencies, installation
 6: ---
 7: 
 8: ## Use Single Dependency Versions Across Monorepo
 9: 
10: Use a single version of each dependency across all packages in your monorepo.
11: Prefer exact versions over ranges. Multiple versions cause duplicate code in
12: bundles, runtime conflicts, and inconsistent behavior across packages.
13: 
14: Use a tool like syncpack to enforce this. As a last resort, use yarn resolutions
15: or npm overrides.
16: 
17: **Incorrect (version ranges, multiple versions):**
18: 
19: ```json
20: // packages/app/package.json
21: {
22:   "dependencies": {
23:     "react-native-reanimated": "^3.0.0"
24:   }
25: }
26: 
27: // packages/ui/package.json
28: {
29:   "dependencies": {
30:     "react-native-reanimated": "^3.5.0"
31:   }
32: }
33: ```
34: 
35: **Correct (exact versions, single source of truth):**
36: 
37: ```json
38: // package.json (root)
39: {
40:   "pnpm": {
41:     "overrides": {
42:       "react-native-reanimated": "3.16.1"
43:     }
44:   }
45: }
46: 
47: // packages/app/package.json
48: {
49:   "dependencies": {
50:     "react-native-reanimated": "3.16.1"
51:   }
52: }
53: 
54: // packages/ui/package.json
55: {
56:   "dependencies": {
57:     "react-native-reanimated": "3.16.1"
58:   }
59: }
60: ```
61: 
62: Use your package manager's override/resolution feature to enforce versions at
63: the root. When adding dependencies, specify exact versions without `^` or `~`.
````

## File: guides/react-native-skills/rules/navigation-native-navigators.md
````markdown
  1: ---
  2: title: Use Native Navigators for Navigation
  3: impact: HIGH
  4: impactDescription: native performance, platform-appropriate UI
  5: tags: navigation, react-navigation, expo-router, native-stack, tabs
  6: ---
  7: 
  8: ## Use Native Navigators for Navigation
  9: 
 10: Always use native navigators instead of JS-based ones. Native navigators use
 11: platform APIs (UINavigationController on iOS, Fragment on Android) for better
 12: performance and native behavior.
 13: 
 14: **For stacks:** Use `@react-navigation/native-stack` or expo-router's default
 15: stack (which uses native-stack). Avoid `@react-navigation/stack`.
 16: 
 17: **For tabs:** Use `react-native-bottom-tabs` (native) or expo-router's native
 18: tabs. Avoid `@react-navigation/bottom-tabs` when native feel matters.
 19: 
 20: ### Stack Navigation
 21: 
 22: **Incorrect (JS stack navigator):**
 23: 
 24: ```tsx
 25: import { createStackNavigator } from '@react-navigation/stack'
 26: 
 27: const Stack = createStackNavigator()
 28: 
 29: function App() {
 30:   return (
 31:     <Stack.Navigator>
 32:       <Stack.Screen name='Home' component={HomeScreen} />
 33:       <Stack.Screen name='Details' component={DetailsScreen} />
 34:     </Stack.Navigator>
 35:   )
 36: }
 37: ```
 38: 
 39: **Correct (native stack with react-navigation):**
 40: 
 41: ```tsx
 42: import { createNativeStackNavigator } from '@react-navigation/native-stack'
 43: 
 44: const Stack = createNativeStackNavigator()
 45: 
 46: function App() {
 47:   return (
 48:     <Stack.Navigator>
 49:       <Stack.Screen name='Home' component={HomeScreen} />
 50:       <Stack.Screen name='Details' component={DetailsScreen} />
 51:     </Stack.Navigator>
 52:   )
 53: }
 54: ```
 55: 
 56: **Correct (expo-router uses native stack by default):**
 57: 
 58: ```tsx
 59: // app/_layout.tsx
 60: import { Stack } from 'expo-router'
 61: 
 62: export default function Layout() {
 63:   return <Stack />
 64: }
 65: ```
 66: 
 67: ### Tab Navigation
 68: 
 69: **Incorrect (JS bottom tabs):**
 70: 
 71: ```tsx
 72: import { createBottomTabNavigator } from '@react-navigation/bottom-tabs'
 73: 
 74: const Tab = createBottomTabNavigator()
 75: 
 76: function App() {
 77:   return (
 78:     <Tab.Navigator>
 79:       <Tab.Screen name='Home' component={HomeScreen} />
 80:       <Tab.Screen name='Settings' component={SettingsScreen} />
 81:     </Tab.Navigator>
 82:   )
 83: }
 84: ```
 85: 
 86: **Correct (native bottom tabs with react-navigation):**
 87: 
 88: ```tsx
 89: import { createNativeBottomTabNavigator } from '@bottom-tabs/react-navigation'
 90: 
 91: const Tab = createNativeBottomTabNavigator()
 92: 
 93: function App() {
 94:   return (
 95:     <Tab.Navigator>
 96:       <Tab.Screen
 97:         name='Home'
 98:         component={HomeScreen}
 99:         options={{
100:           tabBarIcon: () => ({ sfSymbol: 'house' }),
101:         }}
102:       />
103:       <Tab.Screen
104:         name='Settings'
105:         component={SettingsScreen}
106:         options={{
107:           tabBarIcon: () => ({ sfSymbol: 'gear' }),
108:         }}
109:       />
110:     </Tab.Navigator>
111:   )
112: }
113: ```
114: 
115: **Correct (expo-router native tabs):**
116: 
117: ```tsx
118: // app/(tabs)/_layout.tsx
119: import { NativeTabs } from 'expo-router/unstable-native-tabs'
120: 
121: export default function TabLayout() {
122:   return (
123:     <NativeTabs>
124:       <NativeTabs.Trigger name='index'>
125:         <NativeTabs.Trigger.Label>Home</NativeTabs.Trigger.Label>
126:         <NativeTabs.Trigger.Icon sf='house.fill' md='home' />
127:       </NativeTabs.Trigger>
128:       <NativeTabs.Trigger name='settings'>
129:         <NativeTabs.Trigger.Label>Settings</NativeTabs.Trigger.Label>
130:         <NativeTabs.Trigger.Icon sf='gear' md='settings' />
131:       </NativeTabs.Trigger>
132:     </NativeTabs>
133:   )
134: }
135: ```
136: 
137: On iOS, native tabs automatically enable `contentInsetAdjustmentBehavior` on the
138: first `ScrollView` at the root of each tab screen, so content scrolls correctly
139: behind the translucent tab bar. If you need to disable this, use
140: `disableAutomaticContentInsets` on the trigger.
141: 
142: ### Prefer Native Header Options Over Custom Components
143: 
144: **Incorrect (custom header component):**
145: 
146: ```tsx
147: <Stack.Screen
148:   name='Profile'
149:   component={ProfileScreen}
150:   options={{
151:     header: () => <CustomHeader title='Profile' />,
152:   }}
153: />
154: ```
155: 
156: **Correct (native header options):**
157: 
158: ```tsx
159: <Stack.Screen
160:   name='Profile'
161:   component={ProfileScreen}
162:   options={{
163:     title: 'Profile',
164:     headerLargeTitleEnabled: true,
165:     headerSearchBarOptions: {
166:       placeholder: 'Search',
167:     },
168:   }}
169: />
170: ```
171: 
172: Native headers support iOS large titles, search bars, blur effects, and proper
173: safe area handling automatically.
174: 
175: ### Why Native Navigators
176: 
177: - **Performance**: Native transitions and gestures run on the UI thread
178: - **Platform behavior**: Automatic iOS large titles, Android material design
179: - **System integration**: Scroll-to-top on tab tap, PiP avoidance, proper safe
180:   areas
181: - **Accessibility**: Platform accessibility features work automatically
182: 
183: Reference:
184: 
185: - [React Navigation Native Stack](https://reactnavigation.org/docs/native-stack-navigator)
186: - [React Native Bottom Tabs with React Navigation](https://oss.callstack.com/react-native-bottom-tabs/docs/guides/usage-with-react-navigation)
187: - [React Native Bottom Tabs with Expo Router](https://oss.callstack.com/react-native-bottom-tabs/docs/guides/usage-with-expo-router)
188: - [Expo Router Native Tabs](https://docs.expo.dev/router/advanced/native-tabs)
````

## File: guides/react-native-skills/rules/react-compiler-destructure-functions.md
````markdown
 1: ---
 2: title: Destructure Functions Early in Render (React Compiler)
 3: impact: HIGH
 4: impactDescription: stable references, fewer re-renders
 5: tags: rerender, hooks, performance, react-compiler
 6: ---
 7: 
 8: ## Destructure Functions Early in Render
 9: 
10: This rule is only applicable if you are using the React Compiler.
11: 
12: Destructure functions from hooks at the top of render scope. Never dot into
13: objects to call functions. Destructured functions are stable references; dotting
14: creates new references and breaks memoization.
15: 
16: **Incorrect (dotting into object):**
17: 
18: ```tsx
19: import { useRouter } from 'expo-router'
20: 
21: function SaveButton(props) {
22:   const router = useRouter()
23: 
24:   // bad: react-compiler will key the cache on "props" and "router", which are objects that change each render
25:   const handlePress = () => {
26:     props.onSave()
27:     router.push('/success') // unstable reference
28:   }
29: 
30:   return <Button onPress={handlePress}>Save</Button>
31: }
32: ```
33: 
34: **Correct (destructure early):**
35: 
36: ```tsx
37: import { useRouter } from 'expo-router'
38: 
39: function SaveButton({ onSave }) {
40:   const { push } = useRouter()
41: 
42:   // good: react-compiler will key on push and onSave
43:   const handlePress = () => {
44:     onSave()
45:     push('/success') // stable reference
46:   }
47: 
48:   return <Button onPress={handlePress}>Save</Button>
49: }
50: ```
````

## File: guides/react-native-skills/rules/react-compiler-reanimated-shared-values.md
````markdown
 1: ---
 2: title: Use .get() and .set() for Reanimated Shared Values (not .value)
 3: impact: LOW
 4: impactDescription: required for React Compiler compatibility
 5: tags: reanimated, react-compiler, shared-values
 6: ---
 7: 
 8: ## Use .get() and .set() for Shared Values with React Compiler
 9: 
10: With React Compiler enabled, use `.get()` and `.set()` instead of reading or
11: writing `.value` directly on Reanimated shared values. The compiler can't track
12: property access—explicit methods ensure correct behavior.
13: 
14: **Incorrect (breaks with React Compiler):**
15: 
16: ```tsx
17: import { useSharedValue } from 'react-native-reanimated'
18: 
19: function Counter() {
20:   const count = useSharedValue(0)
21: 
22:   const increment = () => {
23:     count.value = count.value + 1 // opts out of react compiler
24:   }
25: 
26:   return <Button onPress={increment} title={`Count: ${count.value}`} />
27: }
28: ```
29: 
30: **Correct (React Compiler compatible):**
31: 
32: ```tsx
33: import { useSharedValue } from 'react-native-reanimated'
34: 
35: function Counter() {
36:   const count = useSharedValue(0)
37: 
38:   const increment = () => {
39:     count.set(count.get() + 1)
40:   }
41: 
42:   return <Button onPress={increment} title={`Count: ${count.get()}`} />
43: }
44: ```
45: 
46: See the
47: [Reanimated docs](https://docs.swmansion.com/react-native-reanimated/docs/core/useSharedValue/#react-compiler-support)
48: for more.
````

## File: guides/react-native-skills/rules/react-state-dispatcher.md
````markdown
 1: ---
 2: title: useState Dispatch updaters for State That Depends on Current Value
 3: impact: MEDIUM
 4: impactDescription: avoids stale closures, prevents unnecessary re-renders
 5: tags: state, hooks, useState, callbacks
 6: ---
 7: 
 8: ## Use Dispatch Updaters for State That Depends on Current Value
 9: 
10: When the next state depends on the current state, use a dispatch updater
11: (`setState(prev => ...)`) instead of reading the state variable directly in a
12: callback. This avoids stale closures and ensures you're comparing against the
13: latest value.
14: 
15: **Incorrect (reads state directly):**
16: 
17: ```tsx
18: const [size, setSize] = useState<Size | undefined>(undefined)
19: 
20: const onLayout = (e: LayoutChangeEvent) => {
21:   const { width, height } = e.nativeEvent.layout
22:   // size may be stale in this closure
23:   if (size?.width !== width || size?.height !== height) {
24:     setSize({ width, height })
25:   }
26: }
27: ```
28: 
29: **Correct (dispatch updater):**
30: 
31: ```tsx
32: const [size, setSize] = useState<Size | undefined>(undefined)
33: 
34: const onLayout = (e: LayoutChangeEvent) => {
35:   const { width, height } = e.nativeEvent.layout
36:   setSize((prev) => {
37:     if (prev?.width === width && prev?.height === height) return prev
38:     return { width, height }
39:   })
40: }
41: ```
42: 
43: Returning the previous value from the updater skips the re-render.
44: 
45: For primitive states, you don't need to compare values before firing a
46: re-render.
47: 
48: **Incorrect (unnecessary comparison for primitive state):**
49: 
50: ```tsx
51: const [size, setSize] = useState<Size | undefined>(undefined)
52: 
53: const onLayout = (e: LayoutChangeEvent) => {
54:   const { width, height } = e.nativeEvent.layout
55:   setSize((prev) => (prev === width ? prev : width))
56: }
57: ```
58: 
59: **Correct (sets primitive state directly):**
60: 
61: ```tsx
62: const [size, setSize] = useState<Size | undefined>(undefined)
63: 
64: const onLayout = (e: LayoutChangeEvent) => {
65:   const { width, height } = e.nativeEvent.layout
66:   setSize(width)
67: }
68: ```
69: 
70: However, if the next state depends on the current state, you should still use a
71: dispatch updater.
72: 
73: **Incorrect (reads state directly from the callback):**
74: 
75: ```tsx
76: const [count, setCount] = useState(0)
77: 
78: const onTap = () => {
79:   setCount(count + 1)
80: }
81: ```
82: 
83: **Correct (dispatch updater):**
84: 
85: ```tsx
86: const [count, setCount] = useState(0)
87: 
88: const onTap = () => {
89:   setCount((prev) => prev + 1)
90: }
91: ```
````

## File: guides/react-native-skills/rules/react-state-fallback.md
````markdown
 1: ---
 2: title: Use fallback state instead of initialState
 3: impact: MEDIUM
 4: impactDescription: reactive fallbacks without syncing
 5: tags: state, hooks, derived-state, props, initialState
 6: ---
 7: 
 8: ## Use fallback state instead of initialState
 9: 
10: Use `undefined` as initial state and nullish coalescing (`??`) to fall back to
11: parent or server values. State represents user intent only—`undefined` means
12: "user hasn't chosen yet." This enables reactive fallbacks that update when the
13: source changes, not just on initial render.
14: 
15: **Incorrect (syncs state, loses reactivity):**
16: 
17: ```tsx
18: type Props = { fallbackEnabled: boolean }
19: 
20: function Toggle({ fallbackEnabled }: Props) {
21:   const [enabled, setEnabled] = useState(defaultEnabled)
22:   // If fallbackEnabled changes, state is stale
23:   // State mixes user intent with default value
24: 
25:   return <Switch value={enabled} onValueChange={setEnabled} />
26: }
27: ```
28: 
29: **Correct (state is user intent, reactive fallback):**
30: 
31: ```tsx
32: type Props = { fallbackEnabled: boolean }
33: 
34: function Toggle({ fallbackEnabled }: Props) {
35:   const [_enabled, setEnabled] = useState<boolean | undefined>(undefined)
36:   const enabled = _enabled ?? defaultEnabled
37:   // undefined = user hasn't touched it, falls back to prop
38:   // If defaultEnabled changes, component reflects it
39:   // Once user interacts, their choice persists
40: 
41:   return <Switch value={enabled} onValueChange={setEnabled} />
42: }
43: ```
44: 
45: **With server data:**
46: 
47: ```tsx
48: function ProfileForm({ data }: { data: User }) {
49:   const [_theme, setTheme] = useState<string | undefined>(undefined)
50:   const theme = _theme ?? data.theme
51:   // Shows server value until user overrides
52:   // Server refetch updates the fallback automatically
53: 
54:   return <ThemePicker value={theme} onChange={setTheme} />
55: }
56: ```
````

## File: guides/react-native-skills/rules/react-state-minimize.md
````markdown
 1: ---
 2: title: Minimize State Variables and Derive Values
 3: impact: MEDIUM
 4: impactDescription: fewer re-renders, less state drift
 5: tags: state, derived-state, hooks, optimization
 6: ---
 7: 
 8: ## Minimize State Variables and Derive Values
 9: 
10: Use the fewest state variables possible. If a value can be computed from existing state or props, derive it during render instead of storing it in state. Redundant state causes unnecessary re-renders and can drift out of sync.
11: 
12: **Incorrect (redundant state):**
13: 
14: ```tsx
15: function Cart({ items }: { items: Item[] }) {
16:   const [total, setTotal] = useState(0)
17:   const [itemCount, setItemCount] = useState(0)
18: 
19:   useEffect(() => {
20:     setTotal(items.reduce((sum, item) => sum + item.price, 0))
21:     setItemCount(items.length)
22:   }, [items])
23: 
24:   return (
25:     <View>
26:       <Text>{itemCount} items</Text>
27:       <Text>Total: ${total}</Text>
28:     </View>
29:   )
30: }
31: ```
32: 
33: **Correct (derived values):**
34: 
35: ```tsx
36: function Cart({ items }: { items: Item[] }) {
37:   const total = items.reduce((sum, item) => sum + item.price, 0)
38:   const itemCount = items.length
39: 
40:   return (
41:     <View>
42:       <Text>{itemCount} items</Text>
43:       <Text>Total: ${total}</Text>
44:     </View>
45:   )
46: }
47: ```
48: 
49: **Another example:**
50: 
51: ```tsx
52: // Incorrect: storing both firstName, lastName, AND fullName
53: const [firstName, setFirstName] = useState('')
54: const [lastName, setLastName] = useState('')
55: const [fullName, setFullName] = useState('')
56: 
57: // Correct: derive fullName
58: const [firstName, setFirstName] = useState('')
59: const [lastName, setLastName] = useState('')
60: const fullName = `${firstName} ${lastName}`
61: ```
62: 
63: State should be the minimal source of truth. Everything else is derived.
64: 
65: Reference: [Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure)
````

## File: guides/react-native-skills/rules/rendering-no-falsy-and.md
````markdown
 1: ---
 2: title: Never Use && with Potentially Falsy Values
 3: impact: CRITICAL
 4: impactDescription: prevents production crash
 5: tags: rendering, conditional, jsx, crash
 6: ---
 7: 
 8: ## Never Use && with Potentially Falsy Values
 9: 
10: Never use `{value && <Component />}` when `value` could be an empty string or
11: `0`. These are falsy but JSX-renderable—React Native will try to render them as
12: text outside a `<Text>` component, causing a hard crash in production.
13: 
14: **Incorrect (crashes if count is 0 or name is ""):**
15: 
16: ```tsx
17: function Profile({ name, count }: { name: string; count: number }) {
18:   return (
19:     <View>
20:       {name && <Text>{name}</Text>}
21:       {count && <Text>{count} items</Text>}
22:     </View>
23:   )
24: }
25: // If name="" or count=0, renders the falsy value → crash
26: ```
27: 
28: **Correct (ternary with null):**
29: 
30: ```tsx
31: function Profile({ name, count }: { name: string; count: number }) {
32:   return (
33:     <View>
34:       {name ? <Text>{name}</Text> : null}
35:       {count ? <Text>{count} items</Text> : null}
36:     </View>
37:   )
38: }
39: ```
40: 
41: **Correct (explicit boolean coercion):**
42: 
43: ```tsx
44: function Profile({ name, count }: { name: string; count: number }) {
45:   return (
46:     <View>
47:       {!!name && <Text>{name}</Text>}
48:       {!!count && <Text>{count} items</Text>}
49:     </View>
50:   )
51: }
52: ```
53: 
54: **Best (early return):**
55: 
56: ```tsx
57: function Profile({ name, count }: { name: string; count: number }) {
58:   if (!name) return null
59: 
60:   return (
61:     <View>
62:       <Text>{name}</Text>
63:       {count > 0 ? <Text>{count} items</Text> : null}
64:     </View>
65:   )
66: }
67: ```
68: 
69: Early returns are clearest. When using conditionals inline, prefer ternary or
70: explicit boolean checks.
71: 
72: **Lint rule:** Enable `react/jsx-no-leaked-render` from
73: [eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react/blob/master/docs/rules/jsx-no-leaked-render.md)
74: to catch this automatically.
````

## File: guides/react-native-skills/rules/rendering-text-in-text-component.md
````markdown
 1: ---
 2: title: Wrap Strings in Text Components
 3: impact: CRITICAL
 4: impactDescription: prevents runtime crash
 5: tags: rendering, text, core
 6: ---
 7: 
 8: ## Wrap Strings in Text Components
 9: 
10: Strings must be rendered inside `<Text>`. React Native crashes if a string is a
11: direct child of `<View>`.
12: 
13: **Incorrect (crashes):**
14: 
15: ```tsx
16: import { View } from 'react-native'
17: 
18: function Greeting({ name }: { name: string }) {
19:   return <View>Hello, {name}!</View>
20: }
21: // Error: Text strings must be rendered within a <Text> component.
22: ```
23: 
24: **Correct:**
25: 
26: ```tsx
27: import { View, Text } from 'react-native'
28: 
29: function Greeting({ name }: { name: string }) {
30:   return (
31:     <View>
32:       <Text>Hello, {name}!</Text>
33:     </View>
34:   )
35: }
36: ```
````

## File: guides/react-native-skills/rules/scroll-position-no-state.md
````markdown
 1: ---
 2: title: Never Track Scroll Position in useState
 3: impact: HIGH
 4: impactDescription: prevents render thrashing during scroll
 5: tags: scroll, performance, reanimated, useRef
 6: ---
 7: 
 8: ## Never Track Scroll Position in useState
 9: 
10: Never store scroll position in `useState`. Scroll events fire rapidly—state
11: updates cause render thrashing and dropped frames. Use a Reanimated shared value
12: for animations or a ref for non-reactive tracking.
13: 
14: **Incorrect (useState causes jank):**
15: 
16: ```tsx
17: import { useState } from 'react'
18: import {
19:   ScrollView,
20:   NativeSyntheticEvent,
21:   NativeScrollEvent,
22: } from 'react-native'
23: 
24: function Feed() {
25:   const [scrollY, setScrollY] = useState(0)
26: 
27:   const onScroll = (e: NativeSyntheticEvent<NativeScrollEvent>) => {
28:     setScrollY(e.nativeEvent.contentOffset.y) // re-renders on every frame
29:   }
30: 
31:   return <ScrollView onScroll={onScroll} scrollEventThrottle={16} />
32: }
33: ```
34: 
35: **Correct (Reanimated for animations):**
36: 
37: ```tsx
38: import Animated, {
39:   useSharedValue,
40:   useAnimatedScrollHandler,
41: } from 'react-native-reanimated'
42: 
43: function Feed() {
44:   const scrollY = useSharedValue(0)
45: 
46:   const onScroll = useAnimatedScrollHandler({
47:     onScroll: (e) => {
48:       scrollY.value = e.contentOffset.y // runs on UI thread, no re-render
49:     },
50:   })
51: 
52:   return (
53:     <Animated.ScrollView
54:       onScroll={onScroll}
55:       // higher number has better performance, but it fires less often.
56:       // unset this if you need higher precision over performance.
57:       scrollEventThrottle={16}
58:     />
59:   )
60: }
61: ```
62: 
63: **Correct (ref for non-reactive tracking):**
64: 
65: ```tsx
66: import { useRef } from 'react'
67: import {
68:   ScrollView,
69:   NativeSyntheticEvent,
70:   NativeScrollEvent,
71: } from 'react-native'
72: 
73: function Feed() {
74:   const scrollY = useRef(0)
75: 
76:   const onScroll = (e: NativeSyntheticEvent<NativeScrollEvent>) => {
77:     scrollY.current = e.nativeEvent.contentOffset.y // no re-render
78:   }
79: 
80:   return <ScrollView onScroll={onScroll} scrollEventThrottle={16} />
81: }
82: ```
````

## File: guides/react-native-skills/rules/state-ground-truth.md
````markdown
 1: ---
 2: title: State Must Represent Ground Truth
 3: impact: HIGH
 4: impactDescription: cleaner logic, easier debugging, single source of truth
 5: tags: state, derived-state, reanimated, hooks
 6: ---
 7: 
 8: ## State Must Represent Ground Truth
 9: 
10: State variables—both React `useState` and Reanimated shared values—should
11: represent the actual state of something (e.g., `pressed`, `progress`, `isOpen`),
12: not derived visual values (e.g., `scale`, `opacity`, `translateY`). Derive
13: visual values from state using computation or interpolation.
14: 
15: **Incorrect (storing the visual output):**
16: 
17: ```tsx
18: const scale = useSharedValue(1)
19: 
20: const tap = Gesture.Tap()
21:   .onBegin(() => {
22:     scale.set(withTiming(0.95))
23:   })
24:   .onFinalize(() => {
25:     scale.set(withTiming(1))
26:   })
27: 
28: const animatedStyle = useAnimatedStyle(() => ({
29:   transform: [{ scale: scale.get() }],
30: }))
31: ```
32: 
33: **Correct (storing the state, deriving the visual):**
34: 
35: ```tsx
36: const pressed = useSharedValue(0) // 0 = not pressed, 1 = pressed
37: 
38: const tap = Gesture.Tap()
39:   .onBegin(() => {
40:     pressed.set(withTiming(1))
41:   })
42:   .onFinalize(() => {
43:     pressed.set(withTiming(0))
44:   })
45: 
46: const animatedStyle = useAnimatedStyle(() => ({
47:   transform: [{ scale: interpolate(pressed.get(), [0, 1], [1, 0.95]) }],
48: }))
49: ```
50: 
51: **Why this matters:**
52: 
53: State variables should represent real "state", not necessarily a desired end
54: result.
55: 
56: 1. **Single source of truth** — The state (`pressed`) describes what's
57:    happening; visuals are derived
58: 2. **Easier to extend** — Adding opacity, rotation, or other effects just
59:    requires more interpolations from the same state
60: 3. **Debugging** — Inspecting `pressed = 1` is clearer than `scale = 0.95`
61: 4. **Reusable logic** — The same `pressed` value can drive multiple visual
62:    properties
63: 
64: **Same principle for React state:**
65: 
66: ```tsx
67: // Incorrect: storing derived values
68: const [isExpanded, setIsExpanded] = useState(false)
69: const [height, setHeight] = useState(0)
70: 
71: useEffect(() => {
72:   setHeight(isExpanded ? 200 : 0)
73: }, [isExpanded])
74: 
75: // Correct: derive from state
76: const [isExpanded, setIsExpanded] = useState(false)
77: const height = isExpanded ? 200 : 0
78: ```
79: 
80: State is the minimal truth. Everything else is derived.
````

## File: guides/react-native-skills/rules/ui-expo-image.md
````markdown
 1: ---
 2: title: Use expo-image for Optimized Images
 3: impact: HIGH
 4: impactDescription: memory efficiency, caching, blurhash placeholders, progressive loading
 5: tags: images, performance, expo-image, ui
 6: ---
 7: 
 8: ## Use expo-image for Optimized Images
 9: 
10: Use `expo-image` instead of React Native's `Image`. It provides memory-efficient caching, blurhash placeholders, progressive loading, and better performance for lists.
11: 
12: **Incorrect (React Native Image):**
13: 
14: ```tsx
15: import { Image } from 'react-native'
16: 
17: function Avatar({ url }: { url: string }) {
18:   return <Image source={{ uri: url }} style={styles.avatar} />
19: }
20: ```
21: 
22: **Correct (expo-image):**
23: 
24: ```tsx
25: import { Image } from 'expo-image'
26: 
27: function Avatar({ url }: { url: string }) {
28:   return <Image source={{ uri: url }} style={styles.avatar} />
29: }
30: ```
31: 
32: **With blurhash placeholder:**
33: 
34: ```tsx
35: <Image
36:   source={{ uri: url }}
37:   placeholder={{ blurhash: 'LGF5]+Yk^6#M@-5c,1J5@[or[Q6.' }}
38:   contentFit="cover"
39:   transition={200}
40:   style={styles.image}
41: />
42: ```
43: 
44: **With priority and caching:**
45: 
46: ```tsx
47: <Image
48:   source={{ uri: url }}
49:   priority="high"
50:   cachePolicy="memory-disk"
51:   style={styles.hero}
52: />
53: ```
54: 
55: **Key props:**
56: 
57: - `placeholder` — Blurhash or thumbnail while loading
58: - `contentFit` — `cover`, `contain`, `fill`, `scale-down`
59: - `transition` — Fade-in duration (ms)
60: - `priority` — `low`, `normal`, `high`
61: - `cachePolicy` — `memory`, `disk`, `memory-disk`, `none`
62: - `recyclingKey` — Unique key for list recycling
63: 
64: For cross-platform (web + native), use `SolitoImage` from `solito/image` which uses `expo-image` under the hood.
65: 
66: Reference: [expo-image](https://docs.expo.dev/versions/latest/sdk/image/)
````

## File: guides/react-native-skills/rules/ui-image-gallery.md
````markdown
  1: ---
  2: title: Use Galeria for Image Galleries and Lightbox
  3: impact: MEDIUM
  4: impactDescription:
  5:   native shared element transitions, pinch-to-zoom, pan-to-close
  6: tags: images, gallery, lightbox, expo-image, ui
  7: ---
  8: 
  9: ## Use Galeria for Image Galleries and Lightbox
 10: 
 11: For image galleries with lightbox (tap to fullscreen), use `@nandorojo/galeria`.
 12: It provides native shared element transitions with pinch-to-zoom, double-tap
 13: zoom, and pan-to-close. Works with any image component including `expo-image`.
 14: 
 15: **Incorrect (custom modal implementation):**
 16: 
 17: ```tsx
 18: function ImageGallery({ urls }: { urls: string[] }) {
 19:   const [selected, setSelected] = useState<string | null>(null)
 20: 
 21:   return (
 22:     <>
 23:       {urls.map((url) => (
 24:         <Pressable key={url} onPress={() => setSelected(url)}>
 25:           <Image source={{ uri: url }} style={styles.thumbnail} />
 26:         </Pressable>
 27:       ))}
 28:       <Modal visible={!!selected} onRequestClose={() => setSelected(null)}>
 29:         <Image source={{ uri: selected! }} style={styles.fullscreen} />
 30:       </Modal>
 31:     </>
 32:   )
 33: }
 34: ```
 35: 
 36: **Correct (Galeria with expo-image):**
 37: 
 38: ```tsx
 39: import { Galeria } from '@nandorojo/galeria'
 40: import { Image } from 'expo-image'
 41: 
 42: function ImageGallery({ urls }: { urls: string[] }) {
 43:   return (
 44:     <Galeria urls={urls}>
 45:       {urls.map((url, index) => (
 46:         <Galeria.Image index={index} key={url}>
 47:           <Image source={{ uri: url }} style={styles.thumbnail} />
 48:         </Galeria.Image>
 49:       ))}
 50:     </Galeria>
 51:   )
 52: }
 53: ```
 54: 
 55: **Single image:**
 56: 
 57: ```tsx
 58: import { Galeria } from '@nandorojo/galeria'
 59: import { Image } from 'expo-image'
 60: 
 61: function Avatar({ url }: { url: string }) {
 62:   return (
 63:     <Galeria urls={[url]}>
 64:       <Galeria.Image>
 65:         <Image source={{ uri: url }} style={styles.avatar} />
 66:       </Galeria.Image>
 67:     </Galeria>
 68:   )
 69: }
 70: ```
 71: 
 72: **With low-res thumbnails and high-res fullscreen:**
 73: 
 74: ```tsx
 75: <Galeria urls={highResUrls}>
 76:   {lowResUrls.map((url, index) => (
 77:     <Galeria.Image index={index} key={url}>
 78:       <Image source={{ uri: url }} style={styles.thumbnail} />
 79:     </Galeria.Image>
 80:   ))}
 81: </Galeria>
 82: ```
 83: 
 84: **With FlashList:**
 85: 
 86: ```tsx
 87: <Galeria urls={urls}>
 88:   <FlashList
 89:     data={urls}
 90:     renderItem={({ item, index }) => (
 91:       <Galeria.Image index={index}>
 92:         <Image source={{ uri: item }} style={styles.thumbnail} />
 93:       </Galeria.Image>
 94:     )}
 95:     numColumns={3}
 96:     estimatedItemSize={100}
 97:   />
 98: </Galeria>
 99: ```
100: 
101: Works with `expo-image`, `SolitoImage`, `react-native` Image, or any image
102: component.
103: 
104: Reference: [Galeria](https://github.com/nandorojo/galeria)
````

## File: guides/react-native-skills/rules/ui-measure-views.md
````markdown
 1: ---
 2: title: Measuring View Dimensions
 3: impact: MEDIUM
 4: impactDescription: synchronous measurement, avoid unnecessary re-renders
 5: tags: layout, measurement, onLayout, useLayoutEffect
 6: ---
 7: 
 8: ## Measuring View Dimensions
 9: 
10: Use both `useLayoutEffect` (synchronous) and `onLayout` (for updates). The sync
11: measurement gives you the initial size immediately; `onLayout` keeps it current
12: when the view changes. For non-primitive states, use a dispatch updater to
13: compare values and avoid unnecessary re-renders.
14: 
15: **Height only:**
16: 
17: ```tsx
18: import { useLayoutEffect, useRef, useState } from 'react'
19: import { View, LayoutChangeEvent } from 'react-native'
20: 
21: function MeasuredBox({ children }: { children: React.ReactNode }) {
22:   const ref = useRef<View>(null)
23:   const [height, setHeight] = useState<number | undefined>(undefined)
24: 
25:   useLayoutEffect(() => {
26:     // Sync measurement on mount (RN 0.82+)
27:     const rect = ref.current?.getBoundingClientRect()
28:     if (rect) setHeight(rect.height)
29:     // Pre-0.82: ref.current?.measure((x, y, w, h) => setHeight(h))
30:   }, [])
31: 
32:   const onLayout = (e: LayoutChangeEvent) => {
33:     setHeight(e.nativeEvent.layout.height)
34:   }
35: 
36:   return (
37:     <View ref={ref} onLayout={onLayout}>
38:       {children}
39:     </View>
40:   )
41: }
42: ```
43: 
44: **Both dimensions:**
45: 
46: ```tsx
47: import { useLayoutEffect, useRef, useState } from 'react'
48: import { View, LayoutChangeEvent } from 'react-native'
49: 
50: type Size = { width: number; height: number }
51: 
52: function MeasuredBox({ children }: { children: React.ReactNode }) {
53:   const ref = useRef<View>(null)
54:   const [size, setSize] = useState<Size | undefined>(undefined)
55: 
56:   useLayoutEffect(() => {
57:     const rect = ref.current?.getBoundingClientRect()
58:     if (rect) setSize({ width: rect.width, height: rect.height })
59:   }, [])
60: 
61:   const onLayout = (e: LayoutChangeEvent) => {
62:     const { width, height } = e.nativeEvent.layout
63:     setSize((prev) => {
64:       // for non-primitive states, compare values before firing a re-render
65:       if (prev?.width === width && prev?.height === height) return prev
66:       return { width, height }
67:     })
68:   }
69: 
70:   return (
71:     <View ref={ref} onLayout={onLayout}>
72:       {children}
73:     </View>
74:   )
75: }
76: ```
77: 
78: Use functional setState to compare—don't read state directly in the callback.
````

## File: guides/react-native-skills/rules/ui-menus.md
````markdown
  1: ---
  2: title: Use Native Menus for Dropdowns and Context Menus
  3: impact: HIGH
  4: impactDescription: native accessibility, platform-consistent UX
  5: tags: user-interface, menus, context-menus, zeego, accessibility
  6: ---
  7: 
  8: ## Use Native Menus for Dropdowns and Context Menus
  9: 
 10: Use native platform menus instead of custom JS implementations. Native menus
 11: provide built-in accessibility, consistent platform UX, and better performance.
 12: Use [zeego](https://zeego.dev) for cross-platform native menus.
 13: 
 14: **Incorrect (custom JS menu):**
 15: 
 16: ```tsx
 17: import { useState } from 'react'
 18: import { View, Pressable, Text } from 'react-native'
 19: 
 20: function MyMenu() {
 21:   const [open, setOpen] = useState(false)
 22: 
 23:   return (
 24:     <View>
 25:       <Pressable onPress={() => setOpen(!open)}>
 26:         <Text>Open Menu</Text>
 27:       </Pressable>
 28:       {open && (
 29:         <View style={{ position: 'absolute', top: 40 }}>
 30:           <Pressable onPress={() => console.log('edit')}>
 31:             <Text>Edit</Text>
 32:           </Pressable>
 33:           <Pressable onPress={() => console.log('delete')}>
 34:             <Text>Delete</Text>
 35:           </Pressable>
 36:         </View>
 37:       )}
 38:     </View>
 39:   )
 40: }
 41: ```
 42: 
 43: **Correct (native menu with zeego):**
 44: 
 45: ```tsx
 46: import * as DropdownMenu from 'zeego/dropdown-menu'
 47: 
 48: function MyMenu() {
 49:   return (
 50:     <DropdownMenu.Root>
 51:       <DropdownMenu.Trigger>
 52:         <Pressable>
 53:           <Text>Open Menu</Text>
 54:         </Pressable>
 55:       </DropdownMenu.Trigger>
 56: 
 57:       <DropdownMenu.Content>
 58:         <DropdownMenu.Item key='edit' onSelect={() => console.log('edit')}>
 59:           <DropdownMenu.ItemTitle>Edit</DropdownMenu.ItemTitle>
 60:         </DropdownMenu.Item>
 61: 
 62:         <DropdownMenu.Item
 63:           key='delete'
 64:           destructive
 65:           onSelect={() => console.log('delete')}
 66:         >
 67:           <DropdownMenu.ItemTitle>Delete</DropdownMenu.ItemTitle>
 68:         </DropdownMenu.Item>
 69:       </DropdownMenu.Content>
 70:     </DropdownMenu.Root>
 71:   )
 72: }
 73: ```
 74: 
 75: **Context menu (long-press):**
 76: 
 77: ```tsx
 78: import * as ContextMenu from 'zeego/context-menu'
 79: 
 80: function MyContextMenu() {
 81:   return (
 82:     <ContextMenu.Root>
 83:       <ContextMenu.Trigger>
 84:         <View style={{ padding: 20 }}>
 85:           <Text>Long press me</Text>
 86:         </View>
 87:       </ContextMenu.Trigger>
 88: 
 89:       <ContextMenu.Content>
 90:         <ContextMenu.Item key='copy' onSelect={() => console.log('copy')}>
 91:           <ContextMenu.ItemTitle>Copy</ContextMenu.ItemTitle>
 92:         </ContextMenu.Item>
 93: 
 94:         <ContextMenu.Item key='paste' onSelect={() => console.log('paste')}>
 95:           <ContextMenu.ItemTitle>Paste</ContextMenu.ItemTitle>
 96:         </ContextMenu.Item>
 97:       </ContextMenu.Content>
 98:     </ContextMenu.Root>
 99:   )
100: }
101: ```
102: 
103: **Checkbox items:**
104: 
105: ```tsx
106: import * as DropdownMenu from 'zeego/dropdown-menu'
107: 
108: function SettingsMenu() {
109:   const [notifications, setNotifications] = useState(true)
110: 
111:   return (
112:     <DropdownMenu.Root>
113:       <DropdownMenu.Trigger>
114:         <Pressable>
115:           <Text>Settings</Text>
116:         </Pressable>
117:       </DropdownMenu.Trigger>
118: 
119:       <DropdownMenu.Content>
120:         <DropdownMenu.CheckboxItem
121:           key='notifications'
122:           value={notifications}
123:           onValueChange={() => setNotifications((prev) => !prev)}
124:         >
125:           <DropdownMenu.ItemIndicator />
126:           <DropdownMenu.ItemTitle>Notifications</DropdownMenu.ItemTitle>
127:         </DropdownMenu.CheckboxItem>
128:       </DropdownMenu.Content>
129:     </DropdownMenu.Root>
130:   )
131: }
132: ```
133: 
134: **Submenus:**
135: 
136: ```tsx
137: import * as DropdownMenu from 'zeego/dropdown-menu'
138: 
139: function MenuWithSubmenu() {
140:   return (
141:     <DropdownMenu.Root>
142:       <DropdownMenu.Trigger>
143:         <Pressable>
144:           <Text>Options</Text>
145:         </Pressable>
146:       </DropdownMenu.Trigger>
147: 
148:       <DropdownMenu.Content>
149:         <DropdownMenu.Item key='home' onSelect={() => console.log('home')}>
150:           <DropdownMenu.ItemTitle>Home</DropdownMenu.ItemTitle>
151:         </DropdownMenu.Item>
152: 
153:         <DropdownMenu.Sub>
154:           <DropdownMenu.SubTrigger key='more'>
155:             <DropdownMenu.ItemTitle>More Options</DropdownMenu.ItemTitle>
156:           </DropdownMenu.SubTrigger>
157: 
158:           <DropdownMenu.SubContent>
159:             <DropdownMenu.Item key='settings'>
160:               <DropdownMenu.ItemTitle>Settings</DropdownMenu.ItemTitle>
161:             </DropdownMenu.Item>
162: 
163:             <DropdownMenu.Item key='help'>
164:               <DropdownMenu.ItemTitle>Help</DropdownMenu.ItemTitle>
165:             </DropdownMenu.Item>
166:           </DropdownMenu.SubContent>
167:         </DropdownMenu.Sub>
168:       </DropdownMenu.Content>
169:     </DropdownMenu.Root>
170:   )
171: }
172: ```
173: 
174: Reference: [Zeego Documentation](https://zeego.dev/components/dropdown-menu)
````

## File: guides/react-native-skills/rules/ui-native-modals.md
````markdown
 1: ---
 2: title: Use Native Modals Over JS-Based Bottom Sheets
 3: impact: HIGH
 4: impactDescription: native performance, gestures, accessibility
 5: tags: modals, bottom-sheet, native, react-navigation
 6: ---
 7: 
 8: ## Use Native Modals Over JS-Based Bottom Sheets
 9: 
10: Use native `<Modal>` with `presentationStyle="formSheet"` or React Navigation
11: v7's native form sheet instead of JS-based bottom sheet libraries. Native modals
12: have built-in gestures, accessibility, and better performance. Rely on native UI
13: for low-level primitives.
14: 
15: **Incorrect (JS-based bottom sheet):**
16: 
17: ```tsx
18: import BottomSheet from 'custom-js-bottom-sheet'
19: 
20: function MyScreen() {
21:   const sheetRef = useRef<BottomSheet>(null)
22: 
23:   return (
24:     <View style={{ flex: 1 }}>
25:       <Button onPress={() => sheetRef.current?.expand()} title='Open' />
26:       <BottomSheet ref={sheetRef} snapPoints={['50%', '90%']}>
27:         <View>
28:           <Text>Sheet content</Text>
29:         </View>
30:       </BottomSheet>
31:     </View>
32:   )
33: }
34: ```
35: 
36: **Correct (native Modal with formSheet):**
37: 
38: ```tsx
39: import { Modal, View, Text, Button } from 'react-native'
40: 
41: function MyScreen() {
42:   const [visible, setVisible] = useState(false)
43: 
44:   return (
45:     <View style={{ flex: 1 }}>
46:       <Button onPress={() => setVisible(true)} title='Open' />
47:       <Modal
48:         visible={visible}
49:         presentationStyle='formSheet'
50:         animationType='slide'
51:         onRequestClose={() => setVisible(false)}
52:       >
53:         <View>
54:           <Text>Sheet content</Text>
55:         </View>
56:       </Modal>
57:     </View>
58:   )
59: }
60: ```
61: 
62: **Correct (React Navigation v7 native form sheet):**
63: 
64: ```tsx
65: // In your navigator
66: <Stack.Screen
67:   name='Details'
68:   component={DetailsScreen}
69:   options={{
70:     presentation: 'formSheet',
71:     sheetAllowedDetents: 'fitToContents',
72:   }}
73: />
74: ```
75: 
76: Native modals provide swipe-to-dismiss, proper keyboard avoidance, and
77: accessibility out of the box.
````

## File: guides/react-native-skills/rules/ui-pressable.md
````markdown
 1: ---
 2: title: Use Pressable Instead of Touchable Components
 3: impact: LOW
 4: impactDescription: modern API, more flexible
 5: tags: ui, pressable, touchable, gestures
 6: ---
 7: 
 8: ## Use Pressable Instead of Touchable Components
 9: 
10: Never use `TouchableOpacity` or `TouchableHighlight`. Use `Pressable` from
11: `react-native` or `react-native-gesture-handler` instead.
12: 
13: **Incorrect (legacy Touchable components):**
14: 
15: ```tsx
16: import { TouchableOpacity } from 'react-native'
17: 
18: function MyButton({ onPress }: { onPress: () => void }) {
19:   return (
20:     <TouchableOpacity onPress={onPress} activeOpacity={0.7}>
21:       <Text>Press me</Text>
22:     </TouchableOpacity>
23:   )
24: }
25: ```
26: 
27: **Correct (Pressable):**
28: 
29: ```tsx
30: import { Pressable } from 'react-native'
31: 
32: function MyButton({ onPress }: { onPress: () => void }) {
33:   return (
34:     <Pressable onPress={onPress}>
35:       <Text>Press me</Text>
36:     </Pressable>
37:   )
38: }
39: ```
40: 
41: **Correct (Pressable from gesture handler for lists):**
42: 
43: ```tsx
44: import { Pressable } from 'react-native-gesture-handler'
45: 
46: function ListItem({ onPress }: { onPress: () => void }) {
47:   return (
48:     <Pressable onPress={onPress}>
49:       <Text>Item</Text>
50:     </Pressable>
51:   )
52: }
53: ```
54: 
55: Use `react-native-gesture-handler` Pressable inside scrollable lists for better
56: gesture coordination, as long as you are using the ScrollView from
57: `react-native-gesture-handler` as well.
58: 
59: **For animated press states (scale, opacity changes):** Use `GestureDetector`
60: with Reanimated shared values instead of Pressable's style callback. See the
61: `animation-gesture-detector-press` rule.
````

## File: guides/react-native-skills/rules/ui-safe-area-scroll.md
````markdown
 1: ---
 2: title: Use contentInsetAdjustmentBehavior for Safe Areas
 3: impact: MEDIUM
 4: impactDescription: native safe area handling, no layout shifts
 5: tags: safe-area, scrollview, layout
 6: ---
 7: 
 8: ## Use contentInsetAdjustmentBehavior for Safe Areas
 9: 
10: Use `contentInsetAdjustmentBehavior="automatic"` on the root ScrollView instead of wrapping content in SafeAreaView or manual padding. This lets iOS handle safe area insets natively with proper scroll behavior.
11: 
12: **Incorrect (SafeAreaView wrapper):**
13: 
14: ```tsx
15: import { SafeAreaView, ScrollView, View, Text } from 'react-native'
16: 
17: function MyScreen() {
18:   return (
19:     <SafeAreaView style={{ flex: 1 }}>
20:       <ScrollView>
21:         <View>
22:           <Text>Content</Text>
23:         </View>
24:       </ScrollView>
25:     </SafeAreaView>
26:   )
27: }
28: ```
29: 
30: **Incorrect (manual safe area padding):**
31: 
32: ```tsx
33: import { ScrollView, View, Text } from 'react-native'
34: import { useSafeAreaInsets } from 'react-native-safe-area-context'
35: 
36: function MyScreen() {
37:   const insets = useSafeAreaInsets()
38: 
39:   return (
40:     <ScrollView contentContainerStyle={{ paddingTop: insets.top }}>
41:       <View>
42:         <Text>Content</Text>
43:       </View>
44:     </ScrollView>
45:   )
46: }
47: ```
48: 
49: **Correct (native content inset adjustment):**
50: 
51: ```tsx
52: import { ScrollView, View, Text } from 'react-native'
53: 
54: function MyScreen() {
55:   return (
56:     <ScrollView contentInsetAdjustmentBehavior='automatic'>
57:       <View>
58:         <Text>Content</Text>
59:       </View>
60:     </ScrollView>
61:   )
62: }
63: ```
64: 
65: The native approach handles dynamic safe areas (keyboard, toolbars) and allows content to scroll behind the status bar naturally.
````

## File: guides/react-native-skills/rules/ui-scrollview-content-inset.md
````markdown
 1: ---
 2: title: Use contentInset for Dynamic ScrollView Spacing
 3: impact: LOW
 4: impactDescription: smoother updates, no layout recalculation
 5: tags: scrollview, layout, contentInset, performance
 6: ---
 7: 
 8: ## Use contentInset for Dynamic ScrollView Spacing
 9: 
10: When adding space to the top or bottom of a ScrollView that may change
11: (keyboard, toolbars, dynamic content), use `contentInset` instead of padding.
12: Changing `contentInset` doesn't trigger layout recalculation—it adjusts the
13: scroll area without re-rendering content.
14: 
15: **Incorrect (padding causes layout recalculation):**
16: 
17: ```tsx
18: function Feed({ bottomOffset }: { bottomOffset: number }) {
19:   return (
20:     <ScrollView contentContainerStyle={{ paddingBottom: bottomOffset }}>
21:       {children}
22:     </ScrollView>
23:   )
24: }
25: // Changing bottomOffset triggers full layout recalculation
26: ```
27: 
28: **Correct (contentInset for dynamic spacing):**
29: 
30: ```tsx
31: function Feed({ bottomOffset }: { bottomOffset: number }) {
32:   return (
33:     <ScrollView
34:       contentInset={{ bottom: bottomOffset }}
35:       scrollIndicatorInsets={{ bottom: bottomOffset }}
36:     >
37:       {children}
38:     </ScrollView>
39:   )
40: }
41: // Changing bottomOffset only adjusts scroll bounds
42: ```
43: 
44: Use `scrollIndicatorInsets` alongside `contentInset` to keep the scroll
45: indicator aligned. For static spacing that never changes, padding is fine.
````

## File: guides/react-native-skills/rules/ui-styling.md
````markdown
 1: ---
 2: title: Modern React Native Styling Patterns
 3: impact: MEDIUM
 4: impactDescription: consistent design, smoother borders, cleaner layouts
 5: tags: styling, css, layout, shadows, gradients
 6: ---
 7: 
 8: ## Modern React Native Styling Patterns
 9: 
10: Follow these styling patterns for cleaner, more consistent React Native code.
11: 
12: **Always use `borderCurve: 'continuous'` with `borderRadius`:**
13: 
14: ```tsx
15: // Incorrect
16: { borderRadius: 12 }
17: 
18: // Correct – smoother iOS-style corners
19: { borderRadius: 12, borderCurve: 'continuous' }
20: ```
21: 
22: **Use `gap` instead of margin for spacing between elements:**
23: 
24: ```tsx
25: // Incorrect – margin on children
26: <View>
27:   <Text style={{ marginBottom: 8 }}>Title</Text>
28:   <Text style={{ marginBottom: 8 }}>Subtitle</Text>
29: </View>
30: 
31: // Correct – gap on parent
32: <View style={{ gap: 8 }}>
33:   <Text>Title</Text>
34:   <Text>Subtitle</Text>
35: </View>
36: ```
37: 
38: **Use `padding` for space within, `gap` for space between:**
39: 
40: ```tsx
41: <View style={{ padding: 16, gap: 12 }}>
42:   <Text>First</Text>
43:   <Text>Second</Text>
44: </View>
45: ```
46: 
47: **Use `experimental_backgroundImage` for linear gradients:**
48: 
49: ```tsx
50: // Incorrect – third-party gradient library
51: <LinearGradient colors={['#000', '#fff']} />
52: 
53: // Correct – native CSS gradient syntax
54: <View
55:   style={{
56:     experimental_backgroundImage: 'linear-gradient(to bottom, #000, #fff)',
57:   }}
58: />
59: ```
60: 
61: **Use CSS `boxShadow` string syntax for shadows:**
62: 
63: ```tsx
64: // Incorrect – legacy shadow objects or elevation
65: { shadowColor: '#000', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.1 }
66: { elevation: 4 }
67: 
68: // Correct – CSS box-shadow syntax
69: { boxShadow: '0 2px 8px rgba(0, 0, 0, 0.1)' }
70: ```
71: 
72: **Avoid multiple font sizes – use weight and color for emphasis:**
73: 
74: ```tsx
75: // Incorrect – varying font sizes for hierarchy
76: <Text style={{ fontSize: 18 }}>Title</Text>
77: <Text style={{ fontSize: 14 }}>Subtitle</Text>
78: <Text style={{ fontSize: 12 }}>Caption</Text>
79: 
80: // Correct – consistent size, vary weight and color
81: <Text style={{ fontWeight: '600' }}>Title</Text>
82: <Text style={{ color: '#666' }}>Subtitle</Text>
83: <Text style={{ color: '#999' }}>Caption</Text>
84: ```
85: 
86: Limiting font sizes creates visual consistency. Use `fontWeight` (bold/semibold)
87: and grayscale colors for hierarchy instead.
````

## File: guides/react-native-skills/AGENTS.md
````markdown
   1: # React Native Skills — Compiled rules
   2: 
   3: Compiled from the supplied rule files.
   4: 
   5: <!-- Source: rules/animation-derived-value.md -->
   6: 
   7: ## Prefer useDerivedValue Over useAnimatedReaction
   8: 
   9: When deriving a shared value from another, use `useDerivedValue` instead of
  10: `useAnimatedReaction`. Derived values are declarative, automatically track
  11: dependencies, and return a value you can use directly. Animated reactions are
  12: for side effects, not derivations.
  13: 
  14: **Incorrect (useAnimatedReaction for derivation):**
  15: 
  16: ```tsx
  17: import { useSharedValue, useAnimatedReaction } from 'react-native-reanimated'
  18: 
  19: function MyComponent() {
  20:   const progress = useSharedValue(0)
  21:   const opacity = useSharedValue(1)
  22: 
  23:   useAnimatedReaction(
  24:     () => progress.value,
  25:     (current) => {
  26:       opacity.value = 1 - current
  27:     }
  28:   )
  29: 
  30:   // ...
  31: }
  32: ```
  33: 
  34: **Correct (useDerivedValue):**
  35: 
  36: ```tsx
  37: import { useSharedValue, useDerivedValue } from 'react-native-reanimated'
  38: 
  39: function MyComponent() {
  40:   const progress = useSharedValue(0)
  41: 
  42:   const opacity = useDerivedValue(() => 1 - progress.get())
  43: 
  44:   // ...
  45: }
  46: ```
  47: 
  48: Use `useAnimatedReaction` only for side effects that don't produce a value
  49: (e.g., triggering haptics, logging, calling `runOnJS`).
  50: 
  51: Reference:
  52: [Reanimated useDerivedValue](https://docs.swmansion.com/react-native-reanimated/docs/core/useDerivedValue)
  53: 
  54: 
  55: ---
  56: 
  57: <!-- Source: rules/animation-gesture-detector-press.md -->
  58: 
  59: ## Use GestureDetector for Animated Press States
  60: 
  61: For animated press states (scale, opacity on press), use `GestureDetector` with
  62: `Gesture.Tap()` and shared values instead of Pressable's
  63: `onPressIn`/`onPressOut`. Gesture callbacks run on the UI thread as worklets—no
  64: JS thread round-trip for press animations.
  65: 
  66: **Incorrect (Pressable with JS thread callbacks):**
  67: 
  68: ```tsx
  69: import { Pressable } from 'react-native'
  70: import Animated, {
  71:   useSharedValue,
  72:   useAnimatedStyle,
  73:   withTiming,
  74: } from 'react-native-reanimated'
  75: 
  76: function AnimatedButton({ onPress }: { onPress: () => void }) {
  77:   const scale = useSharedValue(1)
  78: 
  79:   const animatedStyle = useAnimatedStyle(() => ({
  80:     transform: [{ scale: scale.value }],
  81:   }))
  82: 
  83:   return (
  84:     <Pressable
  85:       onPress={onPress}
  86:       onPressIn={() => (scale.value = withTiming(0.95))}
  87:       onPressOut={() => (scale.value = withTiming(1))}
  88:     >
  89:       <Animated.View style={animatedStyle}>
  90:         <Text>Press me</Text>
  91:       </Animated.View>
  92:     </Pressable>
  93:   )
  94: }
  95: ```
  96: 
  97: **Correct (GestureDetector with UI thread worklets):**
  98: 
  99: ```tsx
 100: import { Gesture, GestureDetector } from 'react-native-gesture-handler'
 101: import Animated, {
 102:   useSharedValue,
 103:   useAnimatedStyle,
 104:   withTiming,
 105:   interpolate,
 106:   runOnJS,
 107: } from 'react-native-reanimated'
 108: 
 109: function AnimatedButton({ onPress }: { onPress: () => void }) {
 110:   // Store the press STATE (0 = not pressed, 1 = pressed)
 111:   const pressed = useSharedValue(0)
 112: 
 113:   const tap = Gesture.Tap()
 114:     .onBegin(() => {
 115:       pressed.set(withTiming(1))
 116:     })
 117:     .onFinalize(() => {
 118:       pressed.set(withTiming(0))
 119:     })
 120:     .onEnd(() => {
 121:       runOnJS(onPress)()
 122:     })
 123: 
 124:   // Derive visual values from the state
 125:   const animatedStyle = useAnimatedStyle(() => ({
 126:     transform: [
 127:       { scale: interpolate(withTiming(pressed.get()), [0, 1], [1, 0.95]) },
 128:     ],
 129:   }))
 130: 
 131:   return (
 132:     <GestureDetector gesture={tap}>
 133:       <Animated.View style={animatedStyle}>
 134:         <Text>Press me</Text>
 135:       </Animated.View>
 136:     </GestureDetector>
 137:   )
 138: }
 139: ```
 140: 
 141: Store the press **state** (0 or 1), then derive the scale via `interpolate`.
 142: This keeps the shared value as ground truth. Use `runOnJS` to call JS functions
 143: from worklets. Use `.set()` and `.get()` for React Compiler compatibility.
 144: 
 145: Reference:
 146: [Gesture Handler Tap Gesture](https://docs.swmansion.com/react-native-gesture-handler/docs/gestures/tap-gesture)
 147: 
 148: 
 149: ---
 150: 
 151: <!-- Source: rules/animation-gpu-properties.md -->
 152: 
 153: ## Animate Transform and Opacity Instead of Layout Properties
 154: 
 155: Avoid animating `width`, `height`, `top`, `left`, `margin`, or `padding`. These trigger layout recalculation on every frame. Instead, use `transform` (scale, translate) and `opacity` which run on the GPU without triggering layout.
 156: 
 157: **Incorrect (animates height, triggers layout every frame):**
 158: 
 159: ```tsx
 160: import Animated, { useAnimatedStyle, withTiming } from 'react-native-reanimated'
 161: 
 162: function CollapsiblePanel({ expanded }: { expanded: boolean }) {
 163:   const animatedStyle = useAnimatedStyle(() => ({
 164:     height: withTiming(expanded ? 200 : 0), // triggers layout on every frame
 165:     overflow: 'hidden',
 166:   }))
 167: 
 168:   return <Animated.View style={animatedStyle}>{children}</Animated.View>
 169: }
 170: ```
 171: 
 172: **Correct (animates scaleY, GPU-accelerated):**
 173: 
 174: ```tsx
 175: import Animated, { useAnimatedStyle, withTiming } from 'react-native-reanimated'
 176: 
 177: function CollapsiblePanel({ expanded }: { expanded: boolean }) {
 178:   const animatedStyle = useAnimatedStyle(() => ({
 179:     transform: [
 180:       { scaleY: withTiming(expanded ? 1 : 0) },
 181:     ],
 182:     opacity: withTiming(expanded ? 1 : 0),
 183:   }))
 184: 
 185:   return (
 186:     <Animated.View style={[{ height: 200, transformOrigin: 'top' }, animatedStyle]}>
 187:       {children}
 188:     </Animated.View>
 189:   )
 190: }
 191: ```
 192: 
 193: **Correct (animates translateY for slide animations):**
 194: 
 195: ```tsx
 196: import Animated, { useAnimatedStyle, withTiming } from 'react-native-reanimated'
 197: 
 198: function SlideIn({ visible }: { visible: boolean }) {
 199:   const animatedStyle = useAnimatedStyle(() => ({
 200:     transform: [
 201:       { translateY: withTiming(visible ? 0 : 100) },
 202:     ],
 203:     opacity: withTiming(visible ? 1 : 0),
 204:   }))
 205: 
 206:   return <Animated.View style={animatedStyle}>{children}</Animated.View>
 207: }
 208: ```
 209: 
 210: GPU-accelerated properties: `transform` (translate, scale, rotate), `opacity`. Everything else triggers layout.
 211: 
 212: 
 213: ---
 214: 
 215: <!-- Source: rules/design-system-compound-components.md -->
 216: 
 217: ## Use Compound Components Over Polymorphic Children
 218: 
 219: Don't create components that can accept a string if they aren't a text node. If
 220: a component can receive a string child, it must be a dedicated `*Text`
 221: component. For components like buttons, which can have both a View (or
 222: Pressable) together with text, use compound components, such a `Button`,
 223: `ButtonText`, and `ButtonIcon`.
 224: 
 225: **Incorrect (polymorphic children):**
 226: 
 227: ```tsx
 228: import { Pressable, Text } from 'react-native'
 229: 
 230: type ButtonProps = {
 231:   children: string | React.ReactNode
 232:   icon?: React.ReactNode
 233: }
 234: 
 235: function Button({ children, icon }: ButtonProps) {
 236:   return (
 237:     <Pressable>
 238:       {icon}
 239:       {typeof children === 'string' ? <Text>{children}</Text> : children}
 240:     </Pressable>
 241:   )
 242: }
 243: 
 244: // Usage is ambiguous
 245: <Button icon={<Icon />}>Save</Button>
 246: <Button><CustomText>Save</CustomText></Button>
 247: ```
 248: 
 249: **Correct (compound components):**
 250: 
 251: ```tsx
 252: import { Pressable, Text } from 'react-native'
 253: 
 254: function Button({ children }: { children: React.ReactNode }) {
 255:   return <Pressable>{children}</Pressable>
 256: }
 257: 
 258: function ButtonText({ children }: { children: React.ReactNode }) {
 259:   return <Text>{children}</Text>
 260: }
 261: 
 262: function ButtonIcon({ children }: { children: React.ReactNode }) {
 263:   return <>{children}</>
 264: }
 265: 
 266: // Usage is explicit and composable
 267: <Button>
 268:   <ButtonIcon><SaveIcon /></ButtonIcon>
 269:   <ButtonText>Save</ButtonText>
 270: </Button>
 271: 
 272: <Button>
 273:   <ButtonText>Cancel</ButtonText>
 274: </Button>
 275: ```
 276: 
 277: 
 278: ---
 279: 
 280: <!-- Source: rules/fonts-config-plugin.md -->
 281: 
 282: ## Use Expo Config Plugin for Font Loading
 283: 
 284: Use the `expo-font` config plugin to embed fonts at build time instead of
 285: `useFonts` or `Font.loadAsync`. Embedded fonts are more efficient.
 286: 
 287: **Incorrect (async font loading):**
 288: 
 289: ```tsx
 290: import { useFonts } from 'expo-font'
 291: import { Text, View } from 'react-native'
 292: 
 293: function App() {
 294:   const [fontsLoaded] = useFonts({
 295:     'Geist-Bold': require('./assets/fonts/Geist-Bold.otf'),
 296:   })
 297: 
 298:   if (!fontsLoaded) {
 299:     return null
 300:   }
 301: 
 302:   return (
 303:     <View>
 304:       <Text style={{ fontFamily: 'Geist-Bold' }}>Hello</Text>
 305:     </View>
 306:   )
 307: }
 308: ```
 309: 
 310: **Correct (config plugin, fonts embedded at build):**
 311: 
 312: ```json
 313: // app.json
 314: {
 315:   "expo": {
 316:     "plugins": [
 317:       [
 318:         "expo-font",
 319:         {
 320:           "fonts": ["./assets/fonts/Geist-Bold.otf"]
 321:         }
 322:       ]
 323:     ]
 324:   }
 325: }
 326: ```
 327: 
 328: ```tsx
 329: import { Text, View } from 'react-native'
 330: 
 331: function App() {
 332:   // No loading state needed—font is already available
 333:   return (
 334:     <View>
 335:       <Text style={{ fontFamily: 'Geist-Bold' }}>Hello</Text>
 336:     </View>
 337:   )
 338: }
 339: ```
 340: 
 341: After adding fonts to the config plugin, run `npx expo prebuild` and rebuild the
 342: native app.
 343: 
 344: Reference:
 345: [Expo Font Documentation](https://docs.expo.dev/versions/latest/sdk/font/)
 346: 
 347: 
 348: ---
 349: 
 350: <!-- Source: rules/imports-design-system-folder.md -->
 351: 
 352: ## Import from Design System Folder
 353: 
 354: Re-export dependencies from a design system folder. App code imports from there,
 355: not directly from packages. This enables global changes and easy refactoring.
 356: 
 357: **Incorrect (imports directly from package):**
 358: 
 359: ```tsx
 360: import { View, Text } from 'react-native'
 361: import { Button } from '@ui/button'
 362: 
 363: function Profile() {
 364:   return (
 365:     <View>
 366:       <Text>Hello</Text>
 367:       <Button>Save</Button>
 368:     </View>
 369:   )
 370: }
 371: ```
 372: 
 373: **Correct (imports from design system):**
 374: 
 375: ```tsx
 376: // components/view.tsx
 377: import { View as RNView } from 'react-native'
 378: 
 379: // ideal: pick the props you will actually use to control implementation
 380: export function View(
 381:   props: Pick<React.ComponentProps<typeof RNView>, 'style' | 'children'>
 382: ) {
 383:   return <RNView {...props} />
 384: }
 385: ```
 386: 
 387: ```tsx
 388: // components/text.tsx
 389: export { Text } from 'react-native'
 390: ```
 391: 
 392: ```tsx
 393: // components/button.tsx
 394: export { Button } from '@ui/button'
 395: ```
 396: 
 397: ```tsx
 398: import { View } from '@/components/view'
 399: import { Text } from '@/components/text'
 400: import { Button } from '@/components/button'
 401: 
 402: function Profile() {
 403:   return (
 404:     <View>
 405:       <Text>Hello</Text>
 406:       <Button>Save</Button>
 407:     </View>
 408:   )
 409: }
 410: ```
 411: 
 412: Start by simply re-exporting. Customize later without changing app code.
 413: 
 414: 
 415: ---
 416: 
 417: <!-- Source: rules/js-hoist-intl.md -->
 418: 
 419: ## Hoist Intl Formatter Creation
 420: 
 421: Don't create `Intl.DateTimeFormat`, `Intl.NumberFormat`, or
 422: `Intl.RelativeTimeFormat` inside render or loops. These are expensive to
 423: instantiate. Hoist to module scope when the locale/options are static.
 424: 
 425: **Incorrect (new formatter every render):**
 426: 
 427: ```tsx
 428: function Price({ amount }: { amount: number }) {
 429:   const formatter = new Intl.NumberFormat('en-US', {
 430:     style: 'currency',
 431:     currency: 'USD',
 432:   })
 433:   return <Text>{formatter.format(amount)}</Text>
 434: }
 435: ```
 436: 
 437: **Correct (hoisted to module scope):**
 438: 
 439: ```tsx
 440: const currencyFormatter = new Intl.NumberFormat('en-US', {
 441:   style: 'currency',
 442:   currency: 'USD',
 443: })
 444: 
 445: function Price({ amount }: { amount: number }) {
 446:   return <Text>{currencyFormatter.format(amount)}</Text>
 447: }
 448: ```
 449: 
 450: **For dynamic locales, memoize:**
 451: 
 452: ```tsx
 453: const dateFormatter = useMemo(
 454:   () => new Intl.DateTimeFormat(locale, { dateStyle: 'medium' }),
 455:   [locale]
 456: )
 457: ```
 458: 
 459: **Common formatters to hoist:**
 460: 
 461: ```tsx
 462: // Module-level formatters
 463: const dateFormatter = new Intl.DateTimeFormat('en-US', { dateStyle: 'medium' })
 464: const timeFormatter = new Intl.DateTimeFormat('en-US', { timeStyle: 'short' })
 465: const percentFormatter = new Intl.NumberFormat('en-US', { style: 'percent' })
 466: const relativeFormatter = new Intl.RelativeTimeFormat('en-US', {
 467:   numeric: 'auto',
 468: })
 469: ```
 470: 
 471: Creating `Intl` objects is significantly more expensive than `RegExp` or plain
 472: objects—each instantiation parses locale data and builds internal lookup tables.
 473: 
 474: 
 475: ---
 476: 
 477: <!-- Source: rules/list-performance-callbacks.md -->
 478: 
 479: ## List performance callbacks
 480: 
 481: **Impact: HIGH (Fewer re-renders and faster lists)**
 482: 
 483: When passing callback functions to list items, create a single instance of the
 484: callback at the root of the list. Items should then call it with a unique
 485: identifier.
 486: 
 487: **Incorrect (creates a new callback on each render):**
 488: 
 489: ```typescript
 490: return (
 491:   <LegendList
 492:     renderItem={({ item }) => {
 493:       // bad: creates a new callback on each render
 494:       const onPress = () => handlePress(item.id)
 495:       return <Item key={item.id} item={item} onPress={onPress} />
 496:     }}
 497:   />
 498: )
 499: ```
 500: 
 501: **Correct (a single function instance passed to each item):**
 502: 
 503: ```typescript
 504: const onPress = useCallback(() => handlePress(item.id), [handlePress, item.id])
 505: 
 506: return (
 507:   <LegendList
 508:     renderItem={({ item }) => (
 509:       <Item key={item.id} item={item} onPress={onPress} />
 510:     )}
 511:   />
 512: )
 513: ```
 514: 
 515: Reference: [Link to documentation or resource](https://example.com)
 516: 
 517: 
 518: ---
 519: 
 520: <!-- Source: rules/list-performance-function-references.md -->
 521: 
 522: ## Optimize List Performance with Stable Object References
 523: 
 524: Don't map or filter data before passing to virtualized lists. Virtualization
 525: relies on object reference stability to know what changed—new references cause
 526: full re-renders of all visible items. Attempt to prevent frequent renders at the
 527: list-parent level.
 528: 
 529: Where needed, use context selectors within list items.
 530: 
 531: **Incorrect (creates new object references on every keystroke):**
 532: 
 533: ```tsx
 534: function DomainSearch() {
 535:   const { keyword, setKeyword } = useKeywordZustandState()
 536:   const { data: tlds } = useTlds()
 537: 
 538:   // Bad: creates new objects on every render, reparenting the entire list on every keystroke
 539:   const domains = tlds.map((tld) => ({
 540:     domain: `${keyword}.${tld.name}`,
 541:     tld: tld.name,
 542:     price: tld.price,
 543:   }))
 544: 
 545:   return (
 546:     <>
 547:       <TextInput value={keyword} onChangeText={setKeyword} />
 548:       <LegendList
 549:         data={domains}
 550:         renderItem={({ item }) => <DomainItem item={item} keyword={keyword} />}
 551:       />
 552:     </>
 553:   )
 554: }
 555: ```
 556: 
 557: **Correct (stable references, transform inside items):**
 558: 
 559: ```tsx
 560: const renderItem = ({ item }) => <DomainItem tld={item} />
 561: 
 562: function DomainSearch() {
 563:   const { data: tlds } = useTlds()
 564: 
 565:   return (
 566:     <LegendList
 567:       // good: as long as the data is stable, LegendList will not re-render the entire list
 568:       data={tlds}
 569:       renderItem={renderItem}
 570:     />
 571:   )
 572: }
 573: 
 574: function DomainItem({ tld }: { tld: Tld }) {
 575:   // good: transform within items, and don't pass the dynamic data as a prop
 576:   // good: use a selector function from zustand to receive a stable string back
 577:   const domain = useKeywordZustandState((s) => s.keyword + '.' + tld.name)
 578:   return <Text>{domain}</Text>
 579: }
 580: ```
 581: 
 582: **Updating parent array reference:**
 583: 
 584: Creating a new array instance can be okay, as long as its inner object
 585: references are stable. For instance, if you sort a list of objects:
 586: 
 587: ```tsx
 588: // good: creates a new array instance without mutating the inner objects
 589: // good: parent array reference is unaffected by typing and updating "keyword"
 590: const sortedTlds = tlds.toSorted((a, b) => a.name.localeCompare(b.name))
 591: 
 592: return <LegendList data={sortedTlds} renderItem={renderItem} />
 593: ```
 594: 
 595: Even though this creates a new array instance `sortedTlds`, the inner object
 596: references are stable.
 597: 
 598: **With zustand for dynamic data (avoids parent re-renders):**
 599: 
 600: ```tsx
 601: const useSearchStore = create<{ keyword: string }>(() => ({ keyword: '' }))
 602: 
 603: function DomainSearch() {
 604:   const { data: tlds } = useTlds()
 605: 
 606:   return (
 607:     <>
 608:       <SearchInput />
 609:       <LegendList
 610:         data={tlds}
 611:         // if you aren't using React Compiler, wrap renderItem with useCallback
 612:         renderItem={({ item }) => <DomainItem tld={item} />}
 613:       />
 614:     </>
 615:   )
 616: }
 617: 
 618: function DomainItem({ tld }: { tld: Tld }) {
 619:   // Select only what you need—component only re-renders when keyword changes
 620:   const keyword = useSearchStore((s) => s.keyword)
 621:   const domain = `${keyword}.${tld.name}`
 622:   return <Text>{domain}</Text>
 623: }
 624: ```
 625: 
 626: Virtualization can now skip items that haven't changed when typing. Only visible
 627: items (~20) re-render on keystroke, rather than the parent.
 628: 
 629: **Deriving state within list items based on parent data (avoids parent
 630: re-renders):**
 631: 
 632: For components where the data is conditional based on the parent state, this
 633: pattern is even more important. For example, if you are checking if an item is
 634: favorited, toggling favorites only re-renders one component if the item itself
 635: is in charge of accessing the state rather than the parent:
 636: 
 637: ```tsx
 638: function DomainItemFavoriteButton({ tld }: { tld: Tld }) {
 639:   const isFavorited = useFavoritesStore((s) => s.favorites.has(tld.id))
 640:   return <TldFavoriteButton isFavorited={isFavorited} />
 641: }
 642: ```
 643: 
 644: Note: if you're using the React Compiler, you can read React Context values
 645: directly within list items. Although this is slightly slower than using a
 646: Zustand selector in most cases, the effect may be negligible.
 647: 
 648: 
 649: ---
 650: 
 651: <!-- Source: rules/list-performance-images.md -->
 652: 
 653: ## Use Compressed Images in Lists
 654: 
 655: Always load compressed, appropriately-sized images in lists. Full-resolution
 656: images consume excessive memory and cause scroll jank. Request thumbnails from
 657: your server or use an image CDN with resize parameters.
 658: 
 659: **Incorrect (full-resolution images):**
 660: 
 661: ```tsx
 662: function ProductItem({ product }: { product: Product }) {
 663:   return (
 664:     <View>
 665:       {/* 4000x3000 image loaded for a 100x100 thumbnail */}
 666:       <Image
 667:         source={{ uri: product.imageUrl }}
 668:         style={{ width: 100, height: 100 }}
 669:       />
 670:       <Text>{product.name}</Text>
 671:     </View>
 672:   )
 673: }
 674: ```
 675: 
 676: **Correct (request appropriately-sized image):**
 677: 
 678: ```tsx
 679: function ProductItem({ product }: { product: Product }) {
 680:   // Request a 200x200 image (2x for retina)
 681:   const thumbnailUrl = `${product.imageUrl}?w=200&h=200&fit=cover`
 682: 
 683:   return (
 684:     <View>
 685:       <Image
 686:         source={{ uri: thumbnailUrl }}
 687:         style={{ width: 100, height: 100 }}
 688:         contentFit='cover'
 689:       />
 690:       <Text>{product.name}</Text>
 691:     </View>
 692:   )
 693: }
 694: ```
 695: 
 696: Use an optimized image component with built-in caching and placeholder support,
 697: such as `expo-image` or `SolitoImage` (which uses `expo-image` under the hood).
 698: Request images at 2x the display size for retina screens.
 699: 
 700: 
 701: ---
 702: 
 703: <!-- Source: rules/list-performance-inline-objects.md -->
 704: 
 705: ## Avoid Inline Objects in renderItem
 706: 
 707: Don't create new objects inside `renderItem` to pass as props. Inline objects
 708: create new references on every render, breaking memoization. Pass primitive
 709: values directly from `item` instead.
 710: 
 711: **Incorrect (inline object breaks memoization):**
 712: 
 713: ```tsx
 714: function UserList({ users }: { users: User[] }) {
 715:   return (
 716:     <LegendList
 717:       data={users}
 718:       renderItem={({ item }) => (
 719:         <UserRow
 720:           // Bad: new object on every render
 721:           user={{ id: item.id, name: item.name, avatar: item.avatar }}
 722:         />
 723:       )}
 724:     />
 725:   )
 726: }
 727: ```
 728: 
 729: **Incorrect (inline style object):**
 730: 
 731: ```tsx
 732: renderItem={({ item }) => (
 733:   <UserRow
 734:     name={item.name}
 735:     // Bad: new style object on every render
 736:     style={{ backgroundColor: item.isActive ? 'green' : 'gray' }}
 737:   />
 738: )}
 739: ```
 740: 
 741: **Correct (pass item directly or primitives):**
 742: 
 743: ```tsx
 744: function UserList({ users }: { users: User[] }) {
 745:   return (
 746:     <LegendList
 747:       data={users}
 748:       renderItem={({ item }) => (
 749:         // Good: pass the item directly
 750:         <UserRow user={item} />
 751:       )}
 752:     />
 753:   )
 754: }
 755: ```
 756: 
 757: **Correct (pass primitives, derive inside child):**
 758: 
 759: ```tsx
 760: renderItem={({ item }) => (
 761:   <UserRow
 762:     id={item.id}
 763:     name={item.name}
 764:     isActive={item.isActive}
 765:   />
 766: )}
 767: 
 768: const UserRow = memo(function UserRow({ id, name, isActive }: Props) {
 769:   // Good: derive style inside memoized component
 770:   const backgroundColor = isActive ? 'green' : 'gray'
 771:   return <View style={[styles.row, { backgroundColor }]}>{/* ... */}</View>
 772: })
 773: ```
 774: 
 775: **Correct (hoist static styles in module scope):**
 776: 
 777: ```tsx
 778: const activeStyle = { backgroundColor: 'green' }
 779: const inactiveStyle = { backgroundColor: 'gray' }
 780: 
 781: renderItem={({ item }) => (
 782:   <UserRow
 783:     name={item.name}
 784:     // Good: stable references
 785:     style={item.isActive ? activeStyle : inactiveStyle}
 786:   />
 787: )}
 788: ```
 789: 
 790: Passing primitives or stable references allows `memo()` to skip re-renders when
 791: the actual values haven't changed.
 792: 
 793: **Note:** If you have the React Compiler enabled, it handles memoization
 794: automatically and these manual optimizations become less critical.
 795: 
 796: 
 797: ---
 798: 
 799: <!-- Source: rules/list-performance-item-expensive.md -->
 800: 
 801: ## Keep List Items Lightweight
 802: 
 803: List items should be as inexpensive as possible to render. Minimize hooks, avoid
 804: queries, and limit React Context access. Virtualized lists render many items
 805: during scroll—expensive items cause jank.
 806: 
 807: **Incorrect (heavy list item):**
 808: 
 809: ```tsx
 810: function ProductRow({ id }: { id: string }) {
 811:   // Bad: query inside list item
 812:   const { data: product } = useQuery(['product', id], () => fetchProduct(id))
 813:   // Bad: multiple context accesses
 814:   const theme = useContext(ThemeContext)
 815:   const user = useContext(UserContext)
 816:   const cart = useContext(CartContext)
 817:   // Bad: expensive computation
 818:   const recommendations = useMemo(
 819:     () => computeRecommendations(product),
 820:     [product]
 821:   )
 822: 
 823:   return <View>{/* ... */}</View>
 824: }
 825: ```
 826: 
 827: **Correct (lightweight list item):**
 828: 
 829: ```tsx
 830: function ProductRow({ name, price, imageUrl }: Props) {
 831:   // Good: receives only primitives, minimal hooks
 832:   return (
 833:     <View>
 834:       <Image source={{ uri: imageUrl }} />
 835:       <Text>{name}</Text>
 836:       <Text>{price}</Text>
 837:     </View>
 838:   )
 839: }
 840: ```
 841: 
 842: **Move data fetching to parent:**
 843: 
 844: ```tsx
 845: // Parent fetches all data once
 846: function ProductList() {
 847:   const { data: products } = useQuery(['products'], fetchProducts)
 848: 
 849:   return (
 850:     <LegendList
 851:       data={products}
 852:       renderItem={({ item }) => (
 853:         <ProductRow name={item.name} price={item.price} imageUrl={item.image} />
 854:       )}
 855:     />
 856:   )
 857: }
 858: ```
 859: 
 860: **For shared values, use Zustand selectors instead of Context:**
 861: 
 862: ```tsx
 863: // Incorrect: Context causes re-render when any cart value changes
 864: function ProductRow({ id, name }: Props) {
 865:   const { items } = useContext(CartContext)
 866:   const inCart = items.includes(id)
 867:   // ...
 868: }
 869: 
 870: // Correct: Zustand selector only re-renders when this specific value changes
 871: function ProductRow({ id, name }: Props) {
 872:   // use Set.has (created once at the root) instead of Array.includes()
 873:   const inCart = useCartStore((s) => s.items.has(id))
 874:   // ...
 875: }
 876: ```
 877: 
 878: **Guidelines for list items:**
 879: 
 880: - No queries or data fetching
 881: - No expensive computations (move to parent or memoize at parent level)
 882: - Prefer Zustand selectors over React Context
 883: - Minimize useState/useEffect hooks
 884: - Pass pre-computed values as props
 885: 
 886: The goal: list items should be simple rendering functions that take props and
 887: return JSX.
 888: 
 889: 
 890: ---
 891: 
 892: <!-- Source: rules/list-performance-item-memo.md -->
 893: 
 894: ## Pass Primitives to List Items for Memoization
 895: 
 896: When possible, pass only primitive values (strings, numbers, booleans) as props
 897: to list item components. Primitives enable shallow comparison in `memo()` to
 898: work correctly, skipping re-renders when values haven't changed.
 899: 
 900: **Incorrect (object prop requires deep comparison):**
 901: 
 902: ```tsx
 903: type User = { id: string; name: string; email: string; avatar: string }
 904: 
 905: const UserRow = memo(function UserRow({ user }: { user: User }) {
 906:   // memo() compares user by reference, not value
 907:   // If parent creates new user object, this re-renders even if data is same
 908:   return <Text>{user.name}</Text>
 909: })
 910: 
 911: renderItem={({ item }) => <UserRow user={item} />}
 912: ```
 913: 
 914: This can still be optimized, but it is harder to memoize properly.
 915: 
 916: **Correct (primitive props enable shallow comparison):**
 917: 
 918: ```tsx
 919: const UserRow = memo(function UserRow({
 920:   id,
 921:   name,
 922:   email,
 923: }: {
 924:   id: string
 925:   name: string
 926:   email: string
 927: }) {
 928:   // memo() compares each primitive directly
 929:   // Re-renders only if id, name, or email actually changed
 930:   return <Text>{name}</Text>
 931: })
 932: 
 933: renderItem={({ item }) => (
 934:   <UserRow id={item.id} name={item.name} email={item.email} />
 935: )}
 936: ```
 937: 
 938: **Pass only what you need:**
 939: 
 940: ```tsx
 941: // Incorrect: passing entire item when you only need name
 942: <UserRow user={item} />
 943: 
 944: // Correct: pass only the fields the component uses
 945: <UserRow name={item.name} avatarUrl={item.avatar} />
 946: ```
 947: 
 948: **For callbacks, hoist or use item ID:**
 949: 
 950: ```tsx
 951: // Incorrect: inline function creates new reference
 952: <UserRow name={item.name} onPress={() => handlePress(item.id)} />
 953: 
 954: // Correct: pass ID, handle in child
 955: <UserRow id={item.id} name={item.name} />
 956: 
 957: const UserRow = memo(function UserRow({ id, name }: Props) {
 958:   const handlePress = useCallback(() => {
 959:     // use id here
 960:   }, [id])
 961:   return <Pressable onPress={handlePress}><Text>{name}</Text></Pressable>
 962: })
 963: ```
 964: 
 965: Primitive props make memoization predictable and effective.
 966: 
 967: **Note:** If you have the React Compiler enabled, you do not need to use
 968: `memo()` or `useCallback()`, but the object references still apply.
 969: 
 970: 
 971: ---
 972: 
 973: <!-- Source: rules/list-performance-item-types.md -->
 974: 
 975: ## Use Item Types for Heterogeneous Lists
 976: 
 977: When a list has different item layouts (messages, images, headers, etc.), use a
 978: `type` field on each item and provide `getItemType` to the list. This puts items
 979: into separate recycling pools so a message component never gets recycled into an
 980: image component.
 981: 
 982: **Incorrect (single component with conditionals):**
 983: 
 984: ```tsx
 985: type Item = { id: string; text?: string; imageUrl?: string; isHeader?: boolean }
 986: 
 987: function ListItem({ item }: { item: Item }) {
 988:   if (item.isHeader) {
 989:     return <HeaderItem title={item.text} />
 990:   }
 991:   if (item.imageUrl) {
 992:     return <ImageItem url={item.imageUrl} />
 993:   }
 994:   return <MessageItem text={item.text} />
 995: }
 996: 
 997: function Feed({ items }: { items: Item[] }) {
 998:   return (
 999:     <LegendList
1000:       data={items}
1001:       renderItem={({ item }) => <ListItem item={item} />}
1002:       recycleItems
1003:     />
1004:   )
1005: }
1006: ```
1007: 
1008: **Correct (typed items with separate components):**
1009: 
1010: ```tsx
1011: type HeaderItem = { id: string; type: 'header'; title: string }
1012: type MessageItem = { id: string; type: 'message'; text: string }
1013: type ImageItem = { id: string; type: 'image'; url: string }
1014: type FeedItem = HeaderItem | MessageItem | ImageItem
1015: 
1016: function Feed({ items }: { items: FeedItem[] }) {
1017:   return (
1018:     <LegendList
1019:       data={items}
1020:       keyExtractor={(item) => item.id}
1021:       getItemType={(item) => item.type}
1022:       renderItem={({ item }) => {
1023:         switch (item.type) {
1024:           case 'header':
1025:             return <SectionHeader title={item.title} />
1026:           case 'message':
1027:             return <MessageRow text={item.text} />
1028:           case 'image':
1029:             return <ImageRow url={item.url} />
1030:         }
1031:       }}
1032:       recycleItems
1033:     />
1034:   )
1035: }
1036: ```
1037: 
1038: **Why this matters:**
1039: 
1040: - **Recycling efficiency**: Items with the same type share a recycling pool
1041: - **No layout thrashing**: A header never recycles into an image cell
1042: - **Type safety**: TypeScript can narrow the item type in each branch
1043: - **Better size estimation**: Use `getEstimatedItemSize` with `itemType` for
1044:   accurate estimates per type
1045: 
1046: ```tsx
1047: <LegendList
1048:   data={items}
1049:   keyExtractor={(item) => item.id}
1050:   getItemType={(item) => item.type}
1051:   getEstimatedItemSize={(index, item, itemType) => {
1052:     switch (itemType) {
1053:       case 'header':
1054:         return 48
1055:       case 'message':
1056:         return 72
1057:       case 'image':
1058:         return 300
1059:       default:
1060:         return 72
1061:     }
1062:   }}
1063:   renderItem={({ item }) => {
1064:     /* ... */
1065:   }}
1066:   recycleItems
1067: />
1068: ```
1069: 
1070: Reference:
1071: [LegendList getItemType](https://legendapp.com/open-source/list/api/props/#getitemtype-v2)
1072: 
1073: 
1074: ---
1075: 
1076: <!-- Source: rules/list-performance-virtualize.md -->
1077: 
1078: ## Use a List Virtualizer for Any List
1079: 
1080: Use a list virtualizer like LegendList or FlashList instead of ScrollView with
1081: mapped children—even for short lists. Virtualizers only render visible items,
1082: reducing memory usage and mount time. ScrollView renders all children upfront,
1083: which gets expensive quickly.
1084: 
1085: **Incorrect (ScrollView renders all items at once):**
1086: 
1087: ```tsx
1088: function Feed({ items }: { items: Item[] }) {
1089:   return (
1090:     <ScrollView>
1091:       {items.map((item) => (
1092:         <ItemCard key={item.id} item={item} />
1093:       ))}
1094:     </ScrollView>
1095:   )
1096: }
1097: // 50 items = 50 components mounted, even if only 10 visible
1098: ```
1099: 
1100: **Correct (virtualizer renders only visible items):**
1101: 
1102: ```tsx
1103: import { LegendList } from '@legendapp/list'
1104: 
1105: function Feed({ items }: { items: Item[] }) {
1106:   return (
1107:     <LegendList
1108:       data={items}
1109:       // if you aren't using React Compiler, wrap these with useCallback
1110:       renderItem={({ item }) => <ItemCard item={item} />}
1111:       keyExtractor={(item) => item.id}
1112:       estimatedItemSize={80}
1113:     />
1114:   )
1115: }
1116: // Only ~10-15 visible items mounted at a time
1117: ```
1118: 
1119: **Alternative (FlashList):**
1120: 
1121: ```tsx
1122: import { FlashList } from '@shopify/flash-list'
1123: 
1124: function Feed({ items }: { items: Item[] }) {
1125:   return (
1126:     <FlashList
1127:       data={items}
1128:       // if you aren't using React Compiler, wrap these with useCallback
1129:       renderItem={({ item }) => <ItemCard item={item} />}
1130:       keyExtractor={(item) => item.id}
1131:     />
1132:   )
1133: }
1134: ```
1135: 
1136: Benefits apply to any screen with scrollable content—profiles, settings, feeds,
1137: search results. Default to virtualization.
1138: 
1139: 
1140: ---
1141: 
1142: <!-- Source: rules/monorepo-native-deps-in-app.md -->
1143: 
1144: ## Install Native Dependencies in App Directory
1145: 
1146: In a monorepo, packages with native code must be installed in the native app's
1147: directory directly. Autolinking only scans the app's `node_modules`—it won't
1148: find native dependencies installed in other packages.
1149: 
1150: **Incorrect (native dep in shared package only):**
1151: 
1152: ```
1153: packages/
1154:   ui/
1155:     package.json  # has react-native-reanimated
1156:   app/
1157:     package.json  # missing react-native-reanimated
1158: ```
1159: 
1160: Autolinking fails—native code not linked.
1161: 
1162: **Correct (native dep in app directory):**
1163: 
1164: ```
1165: packages/
1166:   ui/
1167:     package.json  # has react-native-reanimated
1168:   app/
1169:     package.json  # also has react-native-reanimated
1170: ```
1171: 
1172: ```json
1173: // packages/app/package.json
1174: {
1175:   "dependencies": {
1176:     "react-native-reanimated": "3.16.1"
1177:   }
1178: }
1179: ```
1180: 
1181: Even if the shared package uses the native dependency, the app must also list it
1182: for autolinking to detect and link the native code.
1183: 
1184: 
1185: ---
1186: 
1187: <!-- Source: rules/monorepo-single-dependency-versions.md -->
1188: 
1189: ## Use Single Dependency Versions Across Monorepo
1190: 
1191: Use a single version of each dependency across all packages in your monorepo.
1192: Prefer exact versions over ranges. Multiple versions cause duplicate code in
1193: bundles, runtime conflicts, and inconsistent behavior across packages.
1194: 
1195: Use a tool like syncpack to enforce this. As a last resort, use yarn resolutions
1196: or npm overrides.
1197: 
1198: **Incorrect (version ranges, multiple versions):**
1199: 
1200: ```json
1201: // packages/app/package.json
1202: {
1203:   "dependencies": {
1204:     "react-native-reanimated": "^3.0.0"
1205:   }
1206: }
1207: 
1208: // packages/ui/package.json
1209: {
1210:   "dependencies": {
1211:     "react-native-reanimated": "^3.5.0"
1212:   }
1213: }
1214: ```
1215: 
1216: **Correct (exact versions, single source of truth):**
1217: 
1218: ```json
1219: // package.json (root)
1220: {
1221:   "pnpm": {
1222:     "overrides": {
1223:       "react-native-reanimated": "3.16.1"
1224:     }
1225:   }
1226: }
1227: 
1228: // packages/app/package.json
1229: {
1230:   "dependencies": {
1231:     "react-native-reanimated": "3.16.1"
1232:   }
1233: }
1234: 
1235: // packages/ui/package.json
1236: {
1237:   "dependencies": {
1238:     "react-native-reanimated": "3.16.1"
1239:   }
1240: }
1241: ```
1242: 
1243: Use your package manager's override/resolution feature to enforce versions at
1244: the root. When adding dependencies, specify exact versions without `^` or `~`.
1245: 
1246: 
1247: ---
1248: 
1249: <!-- Source: rules/navigation-native-navigators.md -->
1250: 
1251: ## Use Native Navigators for Navigation
1252: 
1253: Always use native navigators instead of JS-based ones. Native navigators use
1254: platform APIs (UINavigationController on iOS, Fragment on Android) for better
1255: performance and native behavior.
1256: 
1257: **For stacks:** Use `@react-navigation/native-stack` or expo-router's default
1258: stack (which uses native-stack). Avoid `@react-navigation/stack`.
1259: 
1260: **For tabs:** Use `react-native-bottom-tabs` (native) or expo-router's native
1261: tabs. Avoid `@react-navigation/bottom-tabs` when native feel matters.
1262: 
1263: ### Stack Navigation
1264: 
1265: **Incorrect (JS stack navigator):**
1266: 
1267: ```tsx
1268: import { createStackNavigator } from '@react-navigation/stack'
1269: 
1270: const Stack = createStackNavigator()
1271: 
1272: function App() {
1273:   return (
1274:     <Stack.Navigator>
1275:       <Stack.Screen name='Home' component={HomeScreen} />
1276:       <Stack.Screen name='Details' component={DetailsScreen} />
1277:     </Stack.Navigator>
1278:   )
1279: }
1280: ```
1281: 
1282: **Correct (native stack with react-navigation):**
1283: 
1284: ```tsx
1285: import { createNativeStackNavigator } from '@react-navigation/native-stack'
1286: 
1287: const Stack = createNativeStackNavigator()
1288: 
1289: function App() {
1290:   return (
1291:     <Stack.Navigator>
1292:       <Stack.Screen name='Home' component={HomeScreen} />
1293:       <Stack.Screen name='Details' component={DetailsScreen} />
1294:     </Stack.Navigator>
1295:   )
1296: }
1297: ```
1298: 
1299: **Correct (expo-router uses native stack by default):**
1300: 
1301: ```tsx
1302: // app/_layout.tsx
1303: import { Stack } from 'expo-router'
1304: 
1305: export default function Layout() {
1306:   return <Stack />
1307: }
1308: ```
1309: 
1310: ### Tab Navigation
1311: 
1312: **Incorrect (JS bottom tabs):**
1313: 
1314: ```tsx
1315: import { createBottomTabNavigator } from '@react-navigation/bottom-tabs'
1316: 
1317: const Tab = createBottomTabNavigator()
1318: 
1319: function App() {
1320:   return (
1321:     <Tab.Navigator>
1322:       <Tab.Screen name='Home' component={HomeScreen} />
1323:       <Tab.Screen name='Settings' component={SettingsScreen} />
1324:     </Tab.Navigator>
1325:   )
1326: }
1327: ```
1328: 
1329: **Correct (native bottom tabs with react-navigation):**
1330: 
1331: ```tsx
1332: import { createNativeBottomTabNavigator } from '@bottom-tabs/react-navigation'
1333: 
1334: const Tab = createNativeBottomTabNavigator()
1335: 
1336: function App() {
1337:   return (
1338:     <Tab.Navigator>
1339:       <Tab.Screen
1340:         name='Home'
1341:         component={HomeScreen}
1342:         options={{
1343:           tabBarIcon: () => ({ sfSymbol: 'house' }),
1344:         }}
1345:       />
1346:       <Tab.Screen
1347:         name='Settings'
1348:         component={SettingsScreen}
1349:         options={{
1350:           tabBarIcon: () => ({ sfSymbol: 'gear' }),
1351:         }}
1352:       />
1353:     </Tab.Navigator>
1354:   )
1355: }
1356: ```
1357: 
1358: **Correct (expo-router native tabs):**
1359: 
1360: ```tsx
1361: // app/(tabs)/_layout.tsx
1362: import { NativeTabs } from 'expo-router/unstable-native-tabs'
1363: 
1364: export default function TabLayout() {
1365:   return (
1366:     <NativeTabs>
1367:       <NativeTabs.Trigger name='index'>
1368:         <NativeTabs.Trigger.Label>Home</NativeTabs.Trigger.Label>
1369:         <NativeTabs.Trigger.Icon sf='house.fill' md='home' />
1370:       </NativeTabs.Trigger>
1371:       <NativeTabs.Trigger name='settings'>
1372:         <NativeTabs.Trigger.Label>Settings</NativeTabs.Trigger.Label>
1373:         <NativeTabs.Trigger.Icon sf='gear' md='settings' />
1374:       </NativeTabs.Trigger>
1375:     </NativeTabs>
1376:   )
1377: }
1378: ```
1379: 
1380: On iOS, native tabs automatically enable `contentInsetAdjustmentBehavior` on the
1381: first `ScrollView` at the root of each tab screen, so content scrolls correctly
1382: behind the translucent tab bar. If you need to disable this, use
1383: `disableAutomaticContentInsets` on the trigger.
1384: 
1385: ### Prefer Native Header Options Over Custom Components
1386: 
1387: **Incorrect (custom header component):**
1388: 
1389: ```tsx
1390: <Stack.Screen
1391:   name='Profile'
1392:   component={ProfileScreen}
1393:   options={{
1394:     header: () => <CustomHeader title='Profile' />,
1395:   }}
1396: />
1397: ```
1398: 
1399: **Correct (native header options):**
1400: 
1401: ```tsx
1402: <Stack.Screen
1403:   name='Profile'
1404:   component={ProfileScreen}
1405:   options={{
1406:     title: 'Profile',
1407:     headerLargeTitleEnabled: true,
1408:     headerSearchBarOptions: {
1409:       placeholder: 'Search',
1410:     },
1411:   }}
1412: />
1413: ```
1414: 
1415: Native headers support iOS large titles, search bars, blur effects, and proper
1416: safe area handling automatically.
1417: 
1418: ### Why Native Navigators
1419: 
1420: - **Performance**: Native transitions and gestures run on the UI thread
1421: - **Platform behavior**: Automatic iOS large titles, Android material design
1422: - **System integration**: Scroll-to-top on tab tap, PiP avoidance, proper safe
1423:   areas
1424: - **Accessibility**: Platform accessibility features work automatically
1425: 
1426: Reference:
1427: 
1428: - [React Navigation Native Stack](https://reactnavigation.org/docs/native-stack-navigator)
1429: - [React Native Bottom Tabs with React Navigation](https://oss.callstack.com/react-native-bottom-tabs/docs/guides/usage-with-react-navigation)
1430: - [React Native Bottom Tabs with Expo Router](https://oss.callstack.com/react-native-bottom-tabs/docs/guides/usage-with-expo-router)
1431: - [Expo Router Native Tabs](https://docs.expo.dev/router/advanced/native-tabs)
1432: 
1433: 
1434: ---
1435: 
1436: <!-- Source: rules/react-compiler-destructure-functions.md -->
1437: 
1438: ## Destructure Functions Early in Render
1439: 
1440: This rule is only applicable if you are using the React Compiler.
1441: 
1442: Destructure functions from hooks at the top of render scope. Never dot into
1443: objects to call functions. Destructured functions are stable references; dotting
1444: creates new references and breaks memoization.
1445: 
1446: **Incorrect (dotting into object):**
1447: 
1448: ```tsx
1449: import { useRouter } from 'expo-router'
1450: 
1451: function SaveButton(props) {
1452:   const router = useRouter()
1453: 
1454:   // bad: react-compiler will key the cache on "props" and "router", which are objects that change each render
1455:   const handlePress = () => {
1456:     props.onSave()
1457:     router.push('/success') // unstable reference
1458:   }
1459: 
1460:   return <Button onPress={handlePress}>Save</Button>
1461: }
1462: ```
1463: 
1464: **Correct (destructure early):**
1465: 
1466: ```tsx
1467: import { useRouter } from 'expo-router'
1468: 
1469: function SaveButton({ onSave }) {
1470:   const { push } = useRouter()
1471: 
1472:   // good: react-compiler will key on push and onSave
1473:   const handlePress = () => {
1474:     onSave()
1475:     push('/success') // stable reference
1476:   }
1477: 
1478:   return <Button onPress={handlePress}>Save</Button>
1479: }
1480: ```
1481: 
1482: 
1483: ---
1484: 
1485: <!-- Source: rules/react-compiler-reanimated-shared-values.md -->
1486: 
1487: ## Use .get() and .set() for Shared Values with React Compiler
1488: 
1489: With React Compiler enabled, use `.get()` and `.set()` instead of reading or
1490: writing `.value` directly on Reanimated shared values. The compiler can't track
1491: property access—explicit methods ensure correct behavior.
1492: 
1493: **Incorrect (breaks with React Compiler):**
1494: 
1495: ```tsx
1496: import { useSharedValue } from 'react-native-reanimated'
1497: 
1498: function Counter() {
1499:   const count = useSharedValue(0)
1500: 
1501:   const increment = () => {
1502:     count.value = count.value + 1 // opts out of react compiler
1503:   }
1504: 
1505:   return <Button onPress={increment} title={`Count: ${count.value}`} />
1506: }
1507: ```
1508: 
1509: **Correct (React Compiler compatible):**
1510: 
1511: ```tsx
1512: import { useSharedValue } from 'react-native-reanimated'
1513: 
1514: function Counter() {
1515:   const count = useSharedValue(0)
1516: 
1517:   const increment = () => {
1518:     count.set(count.get() + 1)
1519:   }
1520: 
1521:   return <Button onPress={increment} title={`Count: ${count.get()}`} />
1522: }
1523: ```
1524: 
1525: See the
1526: [Reanimated docs](https://docs.swmansion.com/react-native-reanimated/docs/core/useSharedValue/#react-compiler-support)
1527: for more.
1528: 
1529: 
1530: ---
1531: 
1532: <!-- Source: rules/react-state-dispatcher.md -->
1533: 
1534: ## Use Dispatch Updaters for State That Depends on Current Value
1535: 
1536: When the next state depends on the current state, use a dispatch updater
1537: (`setState(prev => ...)`) instead of reading the state variable directly in a
1538: callback. This avoids stale closures and ensures you're comparing against the
1539: latest value.
1540: 
1541: **Incorrect (reads state directly):**
1542: 
1543: ```tsx
1544: const [size, setSize] = useState<Size | undefined>(undefined)
1545: 
1546: const onLayout = (e: LayoutChangeEvent) => {
1547:   const { width, height } = e.nativeEvent.layout
1548:   // size may be stale in this closure
1549:   if (size?.width !== width || size?.height !== height) {
1550:     setSize({ width, height })
1551:   }
1552: }
1553: ```
1554: 
1555: **Correct (dispatch updater):**
1556: 
1557: ```tsx
1558: const [size, setSize] = useState<Size | undefined>(undefined)
1559: 
1560: const onLayout = (e: LayoutChangeEvent) => {
1561:   const { width, height } = e.nativeEvent.layout
1562:   setSize((prev) => {
1563:     if (prev?.width === width && prev?.height === height) return prev
1564:     return { width, height }
1565:   })
1566: }
1567: ```
1568: 
1569: Returning the previous value from the updater skips the re-render.
1570: 
1571: For primitive states, you don't need to compare values before firing a
1572: re-render.
1573: 
1574: **Incorrect (unnecessary comparison for primitive state):**
1575: 
1576: ```tsx
1577: const [size, setSize] = useState<Size | undefined>(undefined)
1578: 
1579: const onLayout = (e: LayoutChangeEvent) => {
1580:   const { width, height } = e.nativeEvent.layout
1581:   setSize((prev) => (prev === width ? prev : width))
1582: }
1583: ```
1584: 
1585: **Correct (sets primitive state directly):**
1586: 
1587: ```tsx
1588: const [size, setSize] = useState<Size | undefined>(undefined)
1589: 
1590: const onLayout = (e: LayoutChangeEvent) => {
1591:   const { width, height } = e.nativeEvent.layout
1592:   setSize(width)
1593: }
1594: ```
1595: 
1596: However, if the next state depends on the current state, you should still use a
1597: dispatch updater.
1598: 
1599: **Incorrect (reads state directly from the callback):**
1600: 
1601: ```tsx
1602: const [count, setCount] = useState(0)
1603: 
1604: const onTap = () => {
1605:   setCount(count + 1)
1606: }
1607: ```
1608: 
1609: **Correct (dispatch updater):**
1610: 
1611: ```tsx
1612: const [count, setCount] = useState(0)
1613: 
1614: const onTap = () => {
1615:   setCount((prev) => prev + 1)
1616: }
1617: ```
1618: 
1619: 
1620: ---
1621: 
1622: <!-- Source: rules/react-state-fallback.md -->
1623: 
1624: ## Use fallback state instead of initialState
1625: 
1626: Use `undefined` as initial state and nullish coalescing (`??`) to fall back to
1627: parent or server values. State represents user intent only—`undefined` means
1628: "user hasn't chosen yet." This enables reactive fallbacks that update when the
1629: source changes, not just on initial render.
1630: 
1631: **Incorrect (syncs state, loses reactivity):**
1632: 
1633: ```tsx
1634: type Props = { fallbackEnabled: boolean }
1635: 
1636: function Toggle({ fallbackEnabled }: Props) {
1637:   const [enabled, setEnabled] = useState(defaultEnabled)
1638:   // If fallbackEnabled changes, state is stale
1639:   // State mixes user intent with default value
1640: 
1641:   return <Switch value={enabled} onValueChange={setEnabled} />
1642: }
1643: ```
1644: 
1645: **Correct (state is user intent, reactive fallback):**
1646: 
1647: ```tsx
1648: type Props = { fallbackEnabled: boolean }
1649: 
1650: function Toggle({ fallbackEnabled }: Props) {
1651:   const [_enabled, setEnabled] = useState<boolean | undefined>(undefined)
1652:   const enabled = _enabled ?? defaultEnabled
1653:   // undefined = user hasn't touched it, falls back to prop
1654:   // If defaultEnabled changes, component reflects it
1655:   // Once user interacts, their choice persists
1656: 
1657:   return <Switch value={enabled} onValueChange={setEnabled} />
1658: }
1659: ```
1660: 
1661: **With server data:**
1662: 
1663: ```tsx
1664: function ProfileForm({ data }: { data: User }) {
1665:   const [_theme, setTheme] = useState<string | undefined>(undefined)
1666:   const theme = _theme ?? data.theme
1667:   // Shows server value until user overrides
1668:   // Server refetch updates the fallback automatically
1669: 
1670:   return <ThemePicker value={theme} onChange={setTheme} />
1671: }
1672: ```
1673: 
1674: 
1675: ---
1676: 
1677: <!-- Source: rules/react-state-minimize.md -->
1678: 
1679: ## Minimize State Variables and Derive Values
1680: 
1681: Use the fewest state variables possible. If a value can be computed from existing state or props, derive it during render instead of storing it in state. Redundant state causes unnecessary re-renders and can drift out of sync.
1682: 
1683: **Incorrect (redundant state):**
1684: 
1685: ```tsx
1686: function Cart({ items }: { items: Item[] }) {
1687:   const [total, setTotal] = useState(0)
1688:   const [itemCount, setItemCount] = useState(0)
1689: 
1690:   useEffect(() => {
1691:     setTotal(items.reduce((sum, item) => sum + item.price, 0))
1692:     setItemCount(items.length)
1693:   }, [items])
1694: 
1695:   return (
1696:     <View>
1697:       <Text>{itemCount} items</Text>
1698:       <Text>Total: ${total}</Text>
1699:     </View>
1700:   )
1701: }
1702: ```
1703: 
1704: **Correct (derived values):**
1705: 
1706: ```tsx
1707: function Cart({ items }: { items: Item[] }) {
1708:   const total = items.reduce((sum, item) => sum + item.price, 0)
1709:   const itemCount = items.length
1710: 
1711:   return (
1712:     <View>
1713:       <Text>{itemCount} items</Text>
1714:       <Text>Total: ${total}</Text>
1715:     </View>
1716:   )
1717: }
1718: ```
1719: 
1720: **Another example:**
1721: 
1722: ```tsx
1723: // Incorrect: storing both firstName, lastName, AND fullName
1724: const [firstName, setFirstName] = useState('')
1725: const [lastName, setLastName] = useState('')
1726: const [fullName, setFullName] = useState('')
1727: 
1728: // Correct: derive fullName
1729: const [firstName, setFirstName] = useState('')
1730: const [lastName, setLastName] = useState('')
1731: const fullName = `${firstName} ${lastName}`
1732: ```
1733: 
1734: State should be the minimal source of truth. Everything else is derived.
1735: 
1736: Reference: [Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure)
1737: 
1738: 
1739: ---
1740: 
1741: <!-- Source: rules/rendering-no-falsy-and.md -->
1742: 
1743: ## Never Use && with Potentially Falsy Values
1744: 
1745: Never use `{value && <Component />}` when `value` could be an empty string or
1746: `0`. These are falsy but JSX-renderable—React Native will try to render them as
1747: text outside a `<Text>` component, causing a hard crash in production.
1748: 
1749: **Incorrect (crashes if count is 0 or name is ""):**
1750: 
1751: ```tsx
1752: function Profile({ name, count }: { name: string; count: number }) {
1753:   return (
1754:     <View>
1755:       {name && <Text>{name}</Text>}
1756:       {count && <Text>{count} items</Text>}
1757:     </View>
1758:   )
1759: }
1760: // If name="" or count=0, renders the falsy value → crash
1761: ```
1762: 
1763: **Correct (ternary with null):**
1764: 
1765: ```tsx
1766: function Profile({ name, count }: { name: string; count: number }) {
1767:   return (
1768:     <View>
1769:       {name ? <Text>{name}</Text> : null}
1770:       {count ? <Text>{count} items</Text> : null}
1771:     </View>
1772:   )
1773: }
1774: ```
1775: 
1776: **Correct (explicit boolean coercion):**
1777: 
1778: ```tsx
1779: function Profile({ name, count }: { name: string; count: number }) {
1780:   return (
1781:     <View>
1782:       {!!name && <Text>{name}</Text>}
1783:       {!!count && <Text>{count} items</Text>}
1784:     </View>
1785:   )
1786: }
1787: ```
1788: 
1789: **Best (early return):**
1790: 
1791: ```tsx
1792: function Profile({ name, count }: { name: string; count: number }) {
1793:   if (!name) return null
1794: 
1795:   return (
1796:     <View>
1797:       <Text>{name}</Text>
1798:       {count > 0 ? <Text>{count} items</Text> : null}
1799:     </View>
1800:   )
1801: }
1802: ```
1803: 
1804: Early returns are clearest. When using conditionals inline, prefer ternary or
1805: explicit boolean checks.
1806: 
1807: **Lint rule:** Enable `react/jsx-no-leaked-render` from
1808: [eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react/blob/master/docs/rules/jsx-no-leaked-render.md)
1809: to catch this automatically.
1810: 
1811: 
1812: ---
1813: 
1814: <!-- Source: rules/rendering-text-in-text-component.md -->
1815: 
1816: ## Wrap Strings in Text Components
1817: 
1818: Strings must be rendered inside `<Text>`. React Native crashes if a string is a
1819: direct child of `<View>`.
1820: 
1821: **Incorrect (crashes):**
1822: 
1823: ```tsx
1824: import { View } from 'react-native'
1825: 
1826: function Greeting({ name }: { name: string }) {
1827:   return <View>Hello, {name}!</View>
1828: }
1829: // Error: Text strings must be rendered within a <Text> component.
1830: ```
1831: 
1832: **Correct:**
1833: 
1834: ```tsx
1835: import { View, Text } from 'react-native'
1836: 
1837: function Greeting({ name }: { name: string }) {
1838:   return (
1839:     <View>
1840:       <Text>Hello, {name}!</Text>
1841:     </View>
1842:   )
1843: }
1844: ```
1845: 
1846: 
1847: ---
1848: 
1849: <!-- Source: rules/scroll-position-no-state.md -->
1850: 
1851: ## Never Track Scroll Position in useState
1852: 
1853: Never store scroll position in `useState`. Scroll events fire rapidly—state
1854: updates cause render thrashing and dropped frames. Use a Reanimated shared value
1855: for animations or a ref for non-reactive tracking.
1856: 
1857: **Incorrect (useState causes jank):**
1858: 
1859: ```tsx
1860: import { useState } from 'react'
1861: import {
1862:   ScrollView,
1863:   NativeSyntheticEvent,
1864:   NativeScrollEvent,
1865: } from 'react-native'
1866: 
1867: function Feed() {
1868:   const [scrollY, setScrollY] = useState(0)
1869: 
1870:   const onScroll = (e: NativeSyntheticEvent<NativeScrollEvent>) => {
1871:     setScrollY(e.nativeEvent.contentOffset.y) // re-renders on every frame
1872:   }
1873: 
1874:   return <ScrollView onScroll={onScroll} scrollEventThrottle={16} />
1875: }
1876: ```
1877: 
1878: **Correct (Reanimated for animations):**
1879: 
1880: ```tsx
1881: import Animated, {
1882:   useSharedValue,
1883:   useAnimatedScrollHandler,
1884: } from 'react-native-reanimated'
1885: 
1886: function Feed() {
1887:   const scrollY = useSharedValue(0)
1888: 
1889:   const onScroll = useAnimatedScrollHandler({
1890:     onScroll: (e) => {
1891:       scrollY.value = e.contentOffset.y // runs on UI thread, no re-render
1892:     },
1893:   })
1894: 
1895:   return (
1896:     <Animated.ScrollView
1897:       onScroll={onScroll}
1898:       // higher number has better performance, but it fires less often.
1899:       // unset this if you need higher precision over performance.
1900:       scrollEventThrottle={16}
1901:     />
1902:   )
1903: }
1904: ```
1905: 
1906: **Correct (ref for non-reactive tracking):**
1907: 
1908: ```tsx
1909: import { useRef } from 'react'
1910: import {
1911:   ScrollView,
1912:   NativeSyntheticEvent,
1913:   NativeScrollEvent,
1914: } from 'react-native'
1915: 
1916: function Feed() {
1917:   const scrollY = useRef(0)
1918: 
1919:   const onScroll = (e: NativeSyntheticEvent<NativeScrollEvent>) => {
1920:     scrollY.current = e.nativeEvent.contentOffset.y // no re-render
1921:   }
1922: 
1923:   return <ScrollView onScroll={onScroll} scrollEventThrottle={16} />
1924: }
1925: ```
1926: 
1927: 
1928: ---
1929: 
1930: <!-- Source: rules/state-ground-truth.md -->
1931: 
1932: ## State Must Represent Ground Truth
1933: 
1934: State variables—both React `useState` and Reanimated shared values—should
1935: represent the actual state of something (e.g., `pressed`, `progress`, `isOpen`),
1936: not derived visual values (e.g., `scale`, `opacity`, `translateY`). Derive
1937: visual values from state using computation or interpolation.
1938: 
1939: **Incorrect (storing the visual output):**
1940: 
1941: ```tsx
1942: const scale = useSharedValue(1)
1943: 
1944: const tap = Gesture.Tap()
1945:   .onBegin(() => {
1946:     scale.set(withTiming(0.95))
1947:   })
1948:   .onFinalize(() => {
1949:     scale.set(withTiming(1))
1950:   })
1951: 
1952: const animatedStyle = useAnimatedStyle(() => ({
1953:   transform: [{ scale: scale.get() }],
1954: }))
1955: ```
1956: 
1957: **Correct (storing the state, deriving the visual):**
1958: 
1959: ```tsx
1960: const pressed = useSharedValue(0) // 0 = not pressed, 1 = pressed
1961: 
1962: const tap = Gesture.Tap()
1963:   .onBegin(() => {
1964:     pressed.set(withTiming(1))
1965:   })
1966:   .onFinalize(() => {
1967:     pressed.set(withTiming(0))
1968:   })
1969: 
1970: const animatedStyle = useAnimatedStyle(() => ({
1971:   transform: [{ scale: interpolate(pressed.get(), [0, 1], [1, 0.95]) }],
1972: }))
1973: ```
1974: 
1975: **Why this matters:**
1976: 
1977: State variables should represent real "state", not necessarily a desired end
1978: result.
1979: 
1980: 1. **Single source of truth** — The state (`pressed`) describes what's
1981:    happening; visuals are derived
1982: 2. **Easier to extend** — Adding opacity, rotation, or other effects just
1983:    requires more interpolations from the same state
1984: 3. **Debugging** — Inspecting `pressed = 1` is clearer than `scale = 0.95`
1985: 4. **Reusable logic** — The same `pressed` value can drive multiple visual
1986:    properties
1987: 
1988: **Same principle for React state:**
1989: 
1990: ```tsx
1991: // Incorrect: storing derived values
1992: const [isExpanded, setIsExpanded] = useState(false)
1993: const [height, setHeight] = useState(0)
1994: 
1995: useEffect(() => {
1996:   setHeight(isExpanded ? 200 : 0)
1997: }, [isExpanded])
1998: 
1999: // Correct: derive from state
2000: const [isExpanded, setIsExpanded] = useState(false)
2001: const height = isExpanded ? 200 : 0
2002: ```
2003: 
2004: State is the minimal truth. Everything else is derived.
2005: 
2006: 
2007: ---
2008: 
2009: <!-- Source: rules/ui-expo-image.md -->
2010: 
2011: ## Use expo-image for Optimized Images
2012: 
2013: Use `expo-image` instead of React Native's `Image`. It provides memory-efficient caching, blurhash placeholders, progressive loading, and better performance for lists.
2014: 
2015: **Incorrect (React Native Image):**
2016: 
2017: ```tsx
2018: import { Image } from 'react-native'
2019: 
2020: function Avatar({ url }: { url: string }) {
2021:   return <Image source={{ uri: url }} style={styles.avatar} />
2022: }
2023: ```
2024: 
2025: **Correct (expo-image):**
2026: 
2027: ```tsx
2028: import { Image } from 'expo-image'
2029: 
2030: function Avatar({ url }: { url: string }) {
2031:   return <Image source={{ uri: url }} style={styles.avatar} />
2032: }
2033: ```
2034: 
2035: **With blurhash placeholder:**
2036: 
2037: ```tsx
2038: <Image
2039:   source={{ uri: url }}
2040:   placeholder={{ blurhash: 'LGF5]+Yk^6#M@-5c,1J5@[or[Q6.' }}
2041:   contentFit="cover"
2042:   transition={200}
2043:   style={styles.image}
2044: />
2045: ```
2046: 
2047: **With priority and caching:**
2048: 
2049: ```tsx
2050: <Image
2051:   source={{ uri: url }}
2052:   priority="high"
2053:   cachePolicy="memory-disk"
2054:   style={styles.hero}
2055: />
2056: ```
2057: 
2058: **Key props:**
2059: 
2060: - `placeholder` — Blurhash or thumbnail while loading
2061: - `contentFit` — `cover`, `contain`, `fill`, `scale-down`
2062: - `transition` — Fade-in duration (ms)
2063: - `priority` — `low`, `normal`, `high`
2064: - `cachePolicy` — `memory`, `disk`, `memory-disk`, `none`
2065: - `recyclingKey` — Unique key for list recycling
2066: 
2067: For cross-platform (web + native), use `SolitoImage` from `solito/image` which uses `expo-image` under the hood.
2068: 
2069: Reference: [expo-image](https://docs.expo.dev/versions/latest/sdk/image/)
2070: 
2071: 
2072: ---
2073: 
2074: <!-- Source: rules/ui-image-gallery.md -->
2075: 
2076: ## Use Galeria for Image Galleries and Lightbox
2077: 
2078: For image galleries with lightbox (tap to fullscreen), use `@nandorojo/galeria`.
2079: It provides native shared element transitions with pinch-to-zoom, double-tap
2080: zoom, and pan-to-close. Works with any image component including `expo-image`.
2081: 
2082: **Incorrect (custom modal implementation):**
2083: 
2084: ```tsx
2085: function ImageGallery({ urls }: { urls: string[] }) {
2086:   const [selected, setSelected] = useState<string | null>(null)
2087: 
2088:   return (
2089:     <>
2090:       {urls.map((url) => (
2091:         <Pressable key={url} onPress={() => setSelected(url)}>
2092:           <Image source={{ uri: url }} style={styles.thumbnail} />
2093:         </Pressable>
2094:       ))}
2095:       <Modal visible={!!selected} onRequestClose={() => setSelected(null)}>
2096:         <Image source={{ uri: selected! }} style={styles.fullscreen} />
2097:       </Modal>
2098:     </>
2099:   )
2100: }
2101: ```
2102: 
2103: **Correct (Galeria with expo-image):**
2104: 
2105: ```tsx
2106: import { Galeria } from '@nandorojo/galeria'
2107: import { Image } from 'expo-image'
2108: 
2109: function ImageGallery({ urls }: { urls: string[] }) {
2110:   return (
2111:     <Galeria urls={urls}>
2112:       {urls.map((url, index) => (
2113:         <Galeria.Image index={index} key={url}>
2114:           <Image source={{ uri: url }} style={styles.thumbnail} />
2115:         </Galeria.Image>
2116:       ))}
2117:     </Galeria>
2118:   )
2119: }
2120: ```
2121: 
2122: **Single image:**
2123: 
2124: ```tsx
2125: import { Galeria } from '@nandorojo/galeria'
2126: import { Image } from 'expo-image'
2127: 
2128: function Avatar({ url }: { url: string }) {
2129:   return (
2130:     <Galeria urls={[url]}>
2131:       <Galeria.Image>
2132:         <Image source={{ uri: url }} style={styles.avatar} />
2133:       </Galeria.Image>
2134:     </Galeria>
2135:   )
2136: }
2137: ```
2138: 
2139: **With low-res thumbnails and high-res fullscreen:**
2140: 
2141: ```tsx
2142: <Galeria urls={highResUrls}>
2143:   {lowResUrls.map((url, index) => (
2144:     <Galeria.Image index={index} key={url}>
2145:       <Image source={{ uri: url }} style={styles.thumbnail} />
2146:     </Galeria.Image>
2147:   ))}
2148: </Galeria>
2149: ```
2150: 
2151: **With FlashList:**
2152: 
2153: ```tsx
2154: <Galeria urls={urls}>
2155:   <FlashList
2156:     data={urls}
2157:     renderItem={({ item, index }) => (
2158:       <Galeria.Image index={index}>
2159:         <Image source={{ uri: item }} style={styles.thumbnail} />
2160:       </Galeria.Image>
2161:     )}
2162:     numColumns={3}
2163:     estimatedItemSize={100}
2164:   />
2165: </Galeria>
2166: ```
2167: 
2168: Works with `expo-image`, `SolitoImage`, `react-native` Image, or any image
2169: component.
2170: 
2171: Reference: [Galeria](https://github.com/nandorojo/galeria)
2172: 
2173: 
2174: ---
2175: 
2176: <!-- Source: rules/ui-measure-views.md -->
2177: 
2178: ## Measuring View Dimensions
2179: 
2180: Use both `useLayoutEffect` (synchronous) and `onLayout` (for updates). The sync
2181: measurement gives you the initial size immediately; `onLayout` keeps it current
2182: when the view changes. For non-primitive states, use a dispatch updater to
2183: compare values and avoid unnecessary re-renders.
2184: 
2185: **Height only:**
2186: 
2187: ```tsx
2188: import { useLayoutEffect, useRef, useState } from 'react'
2189: import { View, LayoutChangeEvent } from 'react-native'
2190: 
2191: function MeasuredBox({ children }: { children: React.ReactNode }) {
2192:   const ref = useRef<View>(null)
2193:   const [height, setHeight] = useState<number | undefined>(undefined)
2194: 
2195:   useLayoutEffect(() => {
2196:     // Sync measurement on mount (RN 0.82+)
2197:     const rect = ref.current?.getBoundingClientRect()
2198:     if (rect) setHeight(rect.height)
2199:     // Pre-0.82: ref.current?.measure((x, y, w, h) => setHeight(h))
2200:   }, [])
2201: 
2202:   const onLayout = (e: LayoutChangeEvent) => {
2203:     setHeight(e.nativeEvent.layout.height)
2204:   }
2205: 
2206:   return (
2207:     <View ref={ref} onLayout={onLayout}>
2208:       {children}
2209:     </View>
2210:   )
2211: }
2212: ```
2213: 
2214: **Both dimensions:**
2215: 
2216: ```tsx
2217: import { useLayoutEffect, useRef, useState } from 'react'
2218: import { View, LayoutChangeEvent } from 'react-native'
2219: 
2220: type Size = { width: number; height: number }
2221: 
2222: function MeasuredBox({ children }: { children: React.ReactNode }) {
2223:   const ref = useRef<View>(null)
2224:   const [size, setSize] = useState<Size | undefined>(undefined)
2225: 
2226:   useLayoutEffect(() => {
2227:     const rect = ref.current?.getBoundingClientRect()
2228:     if (rect) setSize({ width: rect.width, height: rect.height })
2229:   }, [])
2230: 
2231:   const onLayout = (e: LayoutChangeEvent) => {
2232:     const { width, height } = e.nativeEvent.layout
2233:     setSize((prev) => {
2234:       // for non-primitive states, compare values before firing a re-render
2235:       if (prev?.width === width && prev?.height === height) return prev
2236:       return { width, height }
2237:     })
2238:   }
2239: 
2240:   return (
2241:     <View ref={ref} onLayout={onLayout}>
2242:       {children}
2243:     </View>
2244:   )
2245: }
2246: ```
2247: 
2248: Use functional setState to compare—don't read state directly in the callback.
2249: 
2250: 
2251: ---
2252: 
2253: <!-- Source: rules/ui-menus.md -->
2254: 
2255: ## Use Native Menus for Dropdowns and Context Menus
2256: 
2257: Use native platform menus instead of custom JS implementations. Native menus
2258: provide built-in accessibility, consistent platform UX, and better performance.
2259: Use [zeego](https://zeego.dev) for cross-platform native menus.
2260: 
2261: **Incorrect (custom JS menu):**
2262: 
2263: ```tsx
2264: import { useState } from 'react'
2265: import { View, Pressable, Text } from 'react-native'
2266: 
2267: function MyMenu() {
2268:   const [open, setOpen] = useState(false)
2269: 
2270:   return (
2271:     <View>
2272:       <Pressable onPress={() => setOpen(!open)}>
2273:         <Text>Open Menu</Text>
2274:       </Pressable>
2275:       {open && (
2276:         <View style={{ position: 'absolute', top: 40 }}>
2277:           <Pressable onPress={() => console.log('edit')}>
2278:             <Text>Edit</Text>
2279:           </Pressable>
2280:           <Pressable onPress={() => console.log('delete')}>
2281:             <Text>Delete</Text>
2282:           </Pressable>
2283:         </View>
2284:       )}
2285:     </View>
2286:   )
2287: }
2288: ```
2289: 
2290: **Correct (native menu with zeego):**
2291: 
2292: ```tsx
2293: import * as DropdownMenu from 'zeego/dropdown-menu'
2294: 
2295: function MyMenu() {
2296:   return (
2297:     <DropdownMenu.Root>
2298:       <DropdownMenu.Trigger>
2299:         <Pressable>
2300:           <Text>Open Menu</Text>
2301:         </Pressable>
2302:       </DropdownMenu.Trigger>
2303: 
2304:       <DropdownMenu.Content>
2305:         <DropdownMenu.Item key='edit' onSelect={() => console.log('edit')}>
2306:           <DropdownMenu.ItemTitle>Edit</DropdownMenu.ItemTitle>
2307:         </DropdownMenu.Item>
2308: 
2309:         <DropdownMenu.Item
2310:           key='delete'
2311:           destructive
2312:           onSelect={() => console.log('delete')}
2313:         >
2314:           <DropdownMenu.ItemTitle>Delete</DropdownMenu.ItemTitle>
2315:         </DropdownMenu.Item>
2316:       </DropdownMenu.Content>
2317:     </DropdownMenu.Root>
2318:   )
2319: }
2320: ```
2321: 
2322: **Context menu (long-press):**
2323: 
2324: ```tsx
2325: import * as ContextMenu from 'zeego/context-menu'
2326: 
2327: function MyContextMenu() {
2328:   return (
2329:     <ContextMenu.Root>
2330:       <ContextMenu.Trigger>
2331:         <View style={{ padding: 20 }}>
2332:           <Text>Long press me</Text>
2333:         </View>
2334:       </ContextMenu.Trigger>
2335: 
2336:       <ContextMenu.Content>
2337:         <ContextMenu.Item key='copy' onSelect={() => console.log('copy')}>
2338:           <ContextMenu.ItemTitle>Copy</ContextMenu.ItemTitle>
2339:         </ContextMenu.Item>
2340: 
2341:         <ContextMenu.Item key='paste' onSelect={() => console.log('paste')}>
2342:           <ContextMenu.ItemTitle>Paste</ContextMenu.ItemTitle>
2343:         </ContextMenu.Item>
2344:       </ContextMenu.Content>
2345:     </ContextMenu.Root>
2346:   )
2347: }
2348: ```
2349: 
2350: **Checkbox items:**
2351: 
2352: ```tsx
2353: import * as DropdownMenu from 'zeego/dropdown-menu'
2354: 
2355: function SettingsMenu() {
2356:   const [notifications, setNotifications] = useState(true)
2357: 
2358:   return (
2359:     <DropdownMenu.Root>
2360:       <DropdownMenu.Trigger>
2361:         <Pressable>
2362:           <Text>Settings</Text>
2363:         </Pressable>
2364:       </DropdownMenu.Trigger>
2365: 
2366:       <DropdownMenu.Content>
2367:         <DropdownMenu.CheckboxItem
2368:           key='notifications'
2369:           value={notifications}
2370:           onValueChange={() => setNotifications((prev) => !prev)}
2371:         >
2372:           <DropdownMenu.ItemIndicator />
2373:           <DropdownMenu.ItemTitle>Notifications</DropdownMenu.ItemTitle>
2374:         </DropdownMenu.CheckboxItem>
2375:       </DropdownMenu.Content>
2376:     </DropdownMenu.Root>
2377:   )
2378: }
2379: ```
2380: 
2381: **Submenus:**
2382: 
2383: ```tsx
2384: import * as DropdownMenu from 'zeego/dropdown-menu'
2385: 
2386: function MenuWithSubmenu() {
2387:   return (
2388:     <DropdownMenu.Root>
2389:       <DropdownMenu.Trigger>
2390:         <Pressable>
2391:           <Text>Options</Text>
2392:         </Pressable>
2393:       </DropdownMenu.Trigger>
2394: 
2395:       <DropdownMenu.Content>
2396:         <DropdownMenu.Item key='home' onSelect={() => console.log('home')}>
2397:           <DropdownMenu.ItemTitle>Home</DropdownMenu.ItemTitle>
2398:         </DropdownMenu.Item>
2399: 
2400:         <DropdownMenu.Sub>
2401:           <DropdownMenu.SubTrigger key='more'>
2402:             <DropdownMenu.ItemTitle>More Options</DropdownMenu.ItemTitle>
2403:           </DropdownMenu.SubTrigger>
2404: 
2405:           <DropdownMenu.SubContent>
2406:             <DropdownMenu.Item key='settings'>
2407:               <DropdownMenu.ItemTitle>Settings</DropdownMenu.ItemTitle>
2408:             </DropdownMenu.Item>
2409: 
2410:             <DropdownMenu.Item key='help'>
2411:               <DropdownMenu.ItemTitle>Help</DropdownMenu.ItemTitle>
2412:             </DropdownMenu.Item>
2413:           </DropdownMenu.SubContent>
2414:         </DropdownMenu.Sub>
2415:       </DropdownMenu.Content>
2416:     </DropdownMenu.Root>
2417:   )
2418: }
2419: ```
2420: 
2421: Reference: [Zeego Documentation](https://zeego.dev/components/dropdown-menu)
2422: 
2423: 
2424: ---
2425: 
2426: <!-- Source: rules/ui-native-modals.md -->
2427: 
2428: ## Use Native Modals Over JS-Based Bottom Sheets
2429: 
2430: Use native `<Modal>` with `presentationStyle="formSheet"` or React Navigation
2431: v7's native form sheet instead of JS-based bottom sheet libraries. Native modals
2432: have built-in gestures, accessibility, and better performance. Rely on native UI
2433: for low-level primitives.
2434: 
2435: **Incorrect (JS-based bottom sheet):**
2436: 
2437: ```tsx
2438: import BottomSheet from 'custom-js-bottom-sheet'
2439: 
2440: function MyScreen() {
2441:   const sheetRef = useRef<BottomSheet>(null)
2442: 
2443:   return (
2444:     <View style={{ flex: 1 }}>
2445:       <Button onPress={() => sheetRef.current?.expand()} title='Open' />
2446:       <BottomSheet ref={sheetRef} snapPoints={['50%', '90%']}>
2447:         <View>
2448:           <Text>Sheet content</Text>
2449:         </View>
2450:       </BottomSheet>
2451:     </View>
2452:   )
2453: }
2454: ```
2455: 
2456: **Correct (native Modal with formSheet):**
2457: 
2458: ```tsx
2459: import { Modal, View, Text, Button } from 'react-native'
2460: 
2461: function MyScreen() {
2462:   const [visible, setVisible] = useState(false)
2463: 
2464:   return (
2465:     <View style={{ flex: 1 }}>
2466:       <Button onPress={() => setVisible(true)} title='Open' />
2467:       <Modal
2468:         visible={visible}
2469:         presentationStyle='formSheet'
2470:         animationType='slide'
2471:         onRequestClose={() => setVisible(false)}
2472:       >
2473:         <View>
2474:           <Text>Sheet content</Text>
2475:         </View>
2476:       </Modal>
2477:     </View>
2478:   )
2479: }
2480: ```
2481: 
2482: **Correct (React Navigation v7 native form sheet):**
2483: 
2484: ```tsx
2485: // In your navigator
2486: <Stack.Screen
2487:   name='Details'
2488:   component={DetailsScreen}
2489:   options={{
2490:     presentation: 'formSheet',
2491:     sheetAllowedDetents: 'fitToContents',
2492:   }}
2493: />
2494: ```
2495: 
2496: Native modals provide swipe-to-dismiss, proper keyboard avoidance, and
2497: accessibility out of the box.
2498: 
2499: 
2500: ---
2501: 
2502: <!-- Source: rules/ui-pressable.md -->
2503: 
2504: ## Use Pressable Instead of Touchable Components
2505: 
2506: Never use `TouchableOpacity` or `TouchableHighlight`. Use `Pressable` from
2507: `react-native` or `react-native-gesture-handler` instead.
2508: 
2509: **Incorrect (legacy Touchable components):**
2510: 
2511: ```tsx
2512: import { TouchableOpacity } from 'react-native'
2513: 
2514: function MyButton({ onPress }: { onPress: () => void }) {
2515:   return (
2516:     <TouchableOpacity onPress={onPress} activeOpacity={0.7}>
2517:       <Text>Press me</Text>
2518:     </TouchableOpacity>
2519:   )
2520: }
2521: ```
2522: 
2523: **Correct (Pressable):**
2524: 
2525: ```tsx
2526: import { Pressable } from 'react-native'
2527: 
2528: function MyButton({ onPress }: { onPress: () => void }) {
2529:   return (
2530:     <Pressable onPress={onPress}>
2531:       <Text>Press me</Text>
2532:     </Pressable>
2533:   )
2534: }
2535: ```
2536: 
2537: **Correct (Pressable from gesture handler for lists):**
2538: 
2539: ```tsx
2540: import { Pressable } from 'react-native-gesture-handler'
2541: 
2542: function ListItem({ onPress }: { onPress: () => void }) {
2543:   return (
2544:     <Pressable onPress={onPress}>
2545:       <Text>Item</Text>
2546:     </Pressable>
2547:   )
2548: }
2549: ```
2550: 
2551: Use `react-native-gesture-handler` Pressable inside scrollable lists for better
2552: gesture coordination, as long as you are using the ScrollView from
2553: `react-native-gesture-handler` as well.
2554: 
2555: **For animated press states (scale, opacity changes):** Use `GestureDetector`
2556: with Reanimated shared values instead of Pressable's style callback. See the
2557: `animation-gesture-detector-press` rule.
2558: 
2559: 
2560: ---
2561: 
2562: <!-- Source: rules/ui-safe-area-scroll.md -->
2563: 
2564: ## Use contentInsetAdjustmentBehavior for Safe Areas
2565: 
2566: Use `contentInsetAdjustmentBehavior="automatic"` on the root ScrollView instead of wrapping content in SafeAreaView or manual padding. This lets iOS handle safe area insets natively with proper scroll behavior.
2567: 
2568: **Incorrect (SafeAreaView wrapper):**
2569: 
2570: ```tsx
2571: import { SafeAreaView, ScrollView, View, Text } from 'react-native'
2572: 
2573: function MyScreen() {
2574:   return (
2575:     <SafeAreaView style={{ flex: 1 }}>
2576:       <ScrollView>
2577:         <View>
2578:           <Text>Content</Text>
2579:         </View>
2580:       </ScrollView>
2581:     </SafeAreaView>
2582:   )
2583: }
2584: ```
2585: 
2586: **Incorrect (manual safe area padding):**
2587: 
2588: ```tsx
2589: import { ScrollView, View, Text } from 'react-native'
2590: import { useSafeAreaInsets } from 'react-native-safe-area-context'
2591: 
2592: function MyScreen() {
2593:   const insets = useSafeAreaInsets()
2594: 
2595:   return (
2596:     <ScrollView contentContainerStyle={{ paddingTop: insets.top }}>
2597:       <View>
2598:         <Text>Content</Text>
2599:       </View>
2600:     </ScrollView>
2601:   )
2602: }
2603: ```
2604: 
2605: **Correct (native content inset adjustment):**
2606: 
2607: ```tsx
2608: import { ScrollView, View, Text } from 'react-native'
2609: 
2610: function MyScreen() {
2611:   return (
2612:     <ScrollView contentInsetAdjustmentBehavior='automatic'>
2613:       <View>
2614:         <Text>Content</Text>
2615:       </View>
2616:     </ScrollView>
2617:   )
2618: }
2619: ```
2620: 
2621: The native approach handles dynamic safe areas (keyboard, toolbars) and allows content to scroll behind the status bar naturally.
2622: 
2623: 
2624: ---
2625: 
2626: <!-- Source: rules/ui-scrollview-content-inset.md -->
2627: 
2628: ## Use contentInset for Dynamic ScrollView Spacing
2629: 
2630: When adding space to the top or bottom of a ScrollView that may change
2631: (keyboard, toolbars, dynamic content), use `contentInset` instead of padding.
2632: Changing `contentInset` doesn't trigger layout recalculation—it adjusts the
2633: scroll area without re-rendering content.
2634: 
2635: **Incorrect (padding causes layout recalculation):**
2636: 
2637: ```tsx
2638: function Feed({ bottomOffset }: { bottomOffset: number }) {
2639:   return (
2640:     <ScrollView contentContainerStyle={{ paddingBottom: bottomOffset }}>
2641:       {children}
2642:     </ScrollView>
2643:   )
2644: }
2645: // Changing bottomOffset triggers full layout recalculation
2646: ```
2647: 
2648: **Correct (contentInset for dynamic spacing):**
2649: 
2650: ```tsx
2651: function Feed({ bottomOffset }: { bottomOffset: number }) {
2652:   return (
2653:     <ScrollView
2654:       contentInset={{ bottom: bottomOffset }}
2655:       scrollIndicatorInsets={{ bottom: bottomOffset }}
2656:     >
2657:       {children}
2658:     </ScrollView>
2659:   )
2660: }
2661: // Changing bottomOffset only adjusts scroll bounds
2662: ```
2663: 
2664: Use `scrollIndicatorInsets` alongside `contentInset` to keep the scroll
2665: indicator aligned. For static spacing that never changes, padding is fine.
2666: 
2667: 
2668: ---
2669: 
2670: <!-- Source: rules/ui-styling.md -->
2671: 
2672: ## Modern React Native Styling Patterns
2673: 
2674: Follow these styling patterns for cleaner, more consistent React Native code.
2675: 
2676: **Always use `borderCurve: 'continuous'` with `borderRadius`:**
2677: 
2678: ```tsx
2679: // Incorrect
2680: { borderRadius: 12 }
2681: 
2682: // Correct – smoother iOS-style corners
2683: { borderRadius: 12, borderCurve: 'continuous' }
2684: ```
2685: 
2686: **Use `gap` instead of margin for spacing between elements:**
2687: 
2688: ```tsx
2689: // Incorrect – margin on children
2690: <View>
2691:   <Text style={{ marginBottom: 8 }}>Title</Text>
2692:   <Text style={{ marginBottom: 8 }}>Subtitle</Text>
2693: </View>
2694: 
2695: // Correct – gap on parent
2696: <View style={{ gap: 8 }}>
2697:   <Text>Title</Text>
2698:   <Text>Subtitle</Text>
2699: </View>
2700: ```
2701: 
2702: **Use `padding` for space within, `gap` for space between:**
2703: 
2704: ```tsx
2705: <View style={{ padding: 16, gap: 12 }}>
2706:   <Text>First</Text>
2707:   <Text>Second</Text>
2708: </View>
2709: ```
2710: 
2711: **Use `experimental_backgroundImage` for linear gradients:**
2712: 
2713: ```tsx
2714: // Incorrect – third-party gradient library
2715: <LinearGradient colors={['#000', '#fff']} />
2716: 
2717: // Correct – native CSS gradient syntax
2718: <View
2719:   style={{
2720:     experimental_backgroundImage: 'linear-gradient(to bottom, #000, #fff)',
2721:   }}
2722: />
2723: ```
2724: 
2725: **Use CSS `boxShadow` string syntax for shadows:**
2726: 
2727: ```tsx
2728: // Incorrect – legacy shadow objects or elevation
2729: { shadowColor: '#000', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.1 }
2730: { elevation: 4 }
2731: 
2732: // Correct – CSS box-shadow syntax
2733: { boxShadow: '0 2px 8px rgba(0, 0, 0, 0.1)' }
2734: ```
2735: 
2736: **Avoid multiple font sizes – use weight and color for emphasis:**
2737: 
2738: ```tsx
2739: // Incorrect – varying font sizes for hierarchy
2740: <Text style={{ fontSize: 18 }}>Title</Text>
2741: <Text style={{ fontSize: 14 }}>Subtitle</Text>
2742: <Text style={{ fontSize: 12 }}>Caption</Text>
2743: 
2744: // Correct – consistent size, vary weight and color
2745: <Text style={{ fontWeight: '600' }}>Title</Text>
2746: <Text style={{ color: '#666' }}>Subtitle</Text>
2747: <Text style={{ color: '#999' }}>Caption</Text>
2748: ```
2749: 
2750: Limiting font sizes creates visual consistency. Use `fontWeight` (bold/semibold)
2751: and grayscale colors for hierarchy instead.
````

## File: guides/react-native-skills/GUIDE.md
````markdown
  1: ---
  2: name: react-native-skills
  3: description: "Use when working with react-native-skills tasks or workflows"
  4: risk: safe
  5: source: "https://github.com/vercel-labs/agent-skills"
  6: date_added: "2026-06-02"
  7: ---
  8: 
  9: # React Native Skills
 10: 
 11: Comprehensive best practices for React Native and Expo applications. Contains
 12: rules across multiple categories covering performance, animations, UI patterns,
 13: and platform-specific optimizations.
 14: 
 15: ## When to Use
 16: Reference these guidelines when:
 17: 
 18: - Building React Native or Expo apps
 19: - Optimizing list and scroll performance
 20: - Implementing animations with Reanimated
 21: - Working with images and media
 22: - Configuring native modules or fonts
 23: - Structuring monorepo projects with native dependencies
 24: 
 25: ## Rule Categories by Priority
 26: 
 27: | Priority | Category         | Impact   | Prefix               |
 28: | -------- | ---------------- | -------- | -------------------- |
 29: | 1        | List Performance | CRITICAL | `list-performance-`  |
 30: | 2        | Animation        | HIGH     | `animation-`         |
 31: | 3        | Navigation       | HIGH     | `navigation-`        |
 32: | 4        | UI Patterns      | HIGH     | `ui-`                |
 33: | 5        | State Management | MEDIUM   | `react-state-`       |
 34: | 6        | Rendering        | MEDIUM   | `rendering-`         |
 35: | 7        | Monorepo         | MEDIUM   | `monorepo-`          |
 36: | 8        | Configuration    | LOW      | `fonts-`, `imports-` |
 37: 
 38: ## Quick Reference
 39: 
 40: ### 1. List Performance (CRITICAL)
 41: 
 42: - [list-performance-virtualize](rules/list-performance-virtualize.md) - Use FlashList for large lists
 43: - [list-performance-item-memo](rules/list-performance-item-memo.md) - Memoize list item components
 44: - [list-performance-callbacks](rules/list-performance-callbacks.md) - Stabilize callback references
 45: - [list-performance-inline-objects](rules/list-performance-inline-objects.md) - Avoid inline style objects
 46: - [list-performance-function-references](rules/list-performance-function-references.md) - Extract functions outside render
 47: - [list-performance-images](rules/list-performance-images.md) - Optimize images in lists
 48: - [list-performance-item-expensive](rules/list-performance-item-expensive.md) - Move expensive work outside items
 49: - [list-performance-item-types](rules/list-performance-item-types.md) - Use item types for heterogeneous lists
 50: 
 51: - [scroll-position-no-state](rules/scroll-position-no-state.md) - Avoid state updates during scrolling (HIGH)
 52: 
 53: ### 2. Animation (HIGH)
 54: 
 55: - [animation-gpu-properties](rules/animation-gpu-properties.md) - Animate only transform and opacity
 56: - [animation-derived-value](rules/animation-derived-value.md) - Use useDerivedValue for computed animations
 57: - [animation-gesture-detector-press](rules/animation-gesture-detector-press.md) - Use Gesture.Tap instead of Pressable
 58: 
 59: ### 3. Navigation (HIGH)
 60: 
 61: - [navigation-native-navigators](rules/navigation-native-navigators.md) - Use native stack and native tabs over JS navigators
 62: 
 63: ### 4. UI Patterns (HIGH)
 64: 
 65: - [ui-expo-image](rules/ui-expo-image.md) - Use expo-image for all images
 66: - [ui-image-gallery](rules/ui-image-gallery.md) - Use Galeria for image lightboxes
 67: - [ui-pressable](rules/ui-pressable.md) - Use Pressable over TouchableOpacity
 68: - [ui-safe-area-scroll](rules/ui-safe-area-scroll.md) - Handle safe areas in ScrollViews
 69: - [ui-scrollview-content-inset](rules/ui-scrollview-content-inset.md) - Use contentInset for headers
 70: - [ui-menus](rules/ui-menus.md) - Use native context menus
 71: - [ui-native-modals](rules/ui-native-modals.md) - Use native modals when possible
 72: - [ui-measure-views](rules/ui-measure-views.md) - Use onLayout, not measure()
 73: - [ui-styling](rules/ui-styling.md) - Use StyleSheet.create or Nativewind
 74: 
 75: - [design-system-compound-components](rules/design-system-compound-components.md) - Prefer compound components (MEDIUM)
 76: 
 77: ### 5. State Management (MEDIUM)
 78: 
 79: - [react-state-minimize](rules/react-state-minimize.md) - Minimize state subscriptions
 80: - [react-state-dispatcher](rules/react-state-dispatcher.md) - Use dispatcher pattern for callbacks
 81: - [react-state-fallback](rules/react-state-fallback.md) - Show fallback on first render
 82: - [react-compiler-destructure-functions](rules/react-compiler-destructure-functions.md) - Destructure for React Compiler
 83: - [react-compiler-reanimated-shared-values](rules/react-compiler-reanimated-shared-values.md) - Handle shared values with compiler
 84: 
 85: - [state-ground-truth](rules/state-ground-truth.md) - Represent ground truth, not derived visual values (HIGH)
 86: 
 87: ### 6. Rendering (MEDIUM)
 88: 
 89: - [rendering-text-in-text-component](rules/rendering-text-in-text-component.md) - Wrap text in Text components
 90: - [rendering-no-falsy-and](rules/rendering-no-falsy-and.md) - Avoid falsy && for conditional rendering
 91: 
 92: ### 7. Monorepo (MEDIUM)
 93: 
 94: - [monorepo-native-deps-in-app](rules/monorepo-native-deps-in-app.md) - Keep native dependencies in app package
 95: - [monorepo-single-dependency-versions](rules/monorepo-single-dependency-versions.md) - Use single versions across packages
 96: 
 97: ### 8. Configuration (LOW)
 98: 
 99: - [fonts-config-plugin](rules/fonts-config-plugin.md) - Use config plugins for custom fonts
100: - [imports-design-system-folder](rules/imports-design-system-folder.md) - Organize design system imports
101: - [js-hoist-intl](rules/js-hoist-intl.md) - Hoist Intl object creation
102: 
103: ## How to Use
104: 
105: Read individual rule files for detailed explanations and code examples:
106: 
107: ```
108: rules/list-performance-virtualize.md
109: rules/animation-gpu-properties.md
110: ```
111: 
112: Each rule file contains:
113: 
114: - Brief explanation of why it matters
115: - Incorrect code example with explanation
116: - Correct code example with explanation
117: - Additional context and references
118: 
119: ## Full Compiled Document
120: 
121: For the complete guide with all rules expanded: [AGENTS.md](AGENTS.md)
122: 
123: ## Limitations
124: - Use this skill only when the task clearly matches the scope described above.
125: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
126: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/react-nextjs-development/GUIDE.md
````markdown
  1: # React/Next.js Development Workflow
  2: 
  3: ## Overview
  4: 
  5: Specialized workflow for building React and Next.js 14+ applications with modern patterns including App Router, Server Components, TypeScript, and Tailwind CSS.
  6: 
  7: ## When to Use This Workflow
  8: 
  9: Use this workflow when:
 10: - Building new React applications
 11: - Creating Next.js 14+ projects with App Router
 12: - Implementing Server Components
 13: - Setting up TypeScript with React
 14: - Styling with Tailwind CSS
 15: - Building full-stack Next.js applications
 16: 
 17: ## Workflow Phases
 18: 
 19: ### Phase 1: Project Setup
 20: 
 21: #### Skills to Invoke
 22: - `app-builder` - Application scaffolding
 23: - `senior-fullstack` - Full-stack guidance
 24: - `nextjs-app-router-patterns` - Next.js 14+ patterns
 25: - `typescript-pro` - TypeScript setup
 26: 
 27: #### Actions
 28: 1. Choose project type (React SPA, Next.js app)
 29: 2. Select build tool (Vite, Next.js, Create React App)
 30: 3. Scaffold project structure
 31: 4. Configure TypeScript
 32: 5. Set up ESLint and Prettier
 33: 
 34: #### Copy-Paste Prompts
 35: ```
 36: Use @app-builder to scaffold a new Next.js 14 project with App Router
 37: ```
 38: 
 39: ```
 40: Use @nextjs-app-router-patterns to set up Server Components
 41: ```
 42: 
 43: ### Phase 2: Component Architecture
 44: 
 45: #### Skills to Invoke
 46: - `frontend-developer` - Component development
 47: - `react-patterns` - React patterns
 48: - `react-state-management` - State management
 49: - `react-ui-patterns` - UI patterns
 50: 
 51: #### Actions
 52: 1. Design component hierarchy
 53: 2. Create base components
 54: 3. Implement layout components
 55: 4. Set up state management
 56: 5. Create custom hooks
 57: 
 58: #### Copy-Paste Prompts
 59: ```
 60: Use @frontend-developer to create reusable React components
 61: ```
 62: 
 63: ```
 64: Use @react-patterns to implement proper component composition
 65: ```
 66: 
 67: ```
 68: Use @react-state-management to set up Zustand store
 69: ```
 70: 
 71: ### Phase 3: Styling and Design
 72: 
 73: #### Skills to Invoke
 74: - `frontend-design` - UI design
 75: - `tailwind-patterns` - Tailwind CSS
 76: - `tailwind-design-system` - Design system
 77: - `core-components` - Component library
 78: 
 79: #### Actions
 80: 1. Set up Tailwind CSS
 81: 2. Configure design tokens
 82: 3. Create utility classes
 83: 4. Build component styles
 84: 5. Implement responsive design
 85: 
 86: #### Copy-Paste Prompts
 87: ```
 88: Use @tailwind-patterns to style components with Tailwind CSS v4
 89: ```
 90: 
 91: ```
 92: Use @frontend-design to create a modern dashboard UI
 93: ```
 94: 
 95: ### Phase 4: Data Fetching
 96: 
 97: #### Skills to Invoke
 98: - `nextjs-app-router-patterns` - Server Components
 99: - `react-state-management` - React Query
100: - `api-patterns` - API integration
101: 
102: #### Actions
103: 1. Implement Server Components
104: 2. Set up React Query/SWR
105: 3. Create API client
106: 4. Handle loading states
107: 5. Implement error boundaries
108: 
109: #### Copy-Paste Prompts
110: ```
111: Use @nextjs-app-router-patterns to implement Server Components data fetching
112: ```
113: 
114: ### Phase 5: Routing and Navigation
115: 
116: #### Skills to Invoke
117: - `nextjs-app-router-patterns` - App Router
118: - `nextjs-best-practices` - Next.js patterns
119: 
120: #### Actions
121: 1. Set up file-based routing
122: 2. Create dynamic routes
123: 3. Implement nested routes
124: 4. Add route guards
125: 5. Configure redirects
126: 
127: #### Copy-Paste Prompts
128: ```
129: Use @nextjs-app-router-patterns to set up parallel routes and intercepting routes
130: ```
131: 
132: ### Phase 6: Forms and Validation
133: 
134: #### Skills to Invoke
135: - `frontend-developer` - Form development
136: - `typescript-advanced-types` - Type validation
137: - `react-ui-patterns` - Form patterns
138: 
139: #### Actions
140: 1. Choose form library (React Hook Form, Formik)
141: 2. Set up validation (Zod, Yup)
142: 3. Create form components
143: 4. Handle submissions
144: 5. Implement error handling
145: 
146: #### Copy-Paste Prompts
147: ```
148: Use @frontend-developer to create forms with React Hook Form and Zod
149: ```
150: 
151: ### Phase 7: Testing
152: 
153: #### Skills to Invoke
154: - `javascript-testing-patterns` - Jest/Vitest
155: - `playwright-skill` - E2E testing
156: - `e2e-testing-patterns` - E2E patterns
157: 
158: #### Actions
159: 1. Set up testing framework
160: 2. Write unit tests
161: 3. Create component tests
162: 4. Implement E2E tests
163: 5. Configure CI integration
164: 
165: #### Copy-Paste Prompts
166: ```
167: Use @javascript-testing-patterns to write Vitest tests
168: ```
169: 
170: ```
171: Use @playwright-skill to create E2E tests for critical flows
172: ```
173: 
174: ### Phase 8: Build and Deployment
175: 
176: #### Skills to Invoke
177: - `vercel-deployment` - Vercel deployment
178: - `vercel-deploy-claimable` - Vercel deployment
179: - `web-performance-optimization` - Performance
180: 
181: #### Actions
182: 1. Configure build settings
183: 2. Optimize bundle size
184: 3. Set up environment variables
185: 4. Deploy to Vercel
186: 5. Configure preview deployments
187: 
188: #### Copy-Paste Prompts
189: ```
190: Use @vercel-deployment to deploy Next.js app to production
191: ```
192: 
193: ## Technology Stack
194: 
195: | Category | Technology |
196: |----------|------------|
197: | Framework | Next.js 14+, React 18+ |
198: | Language | TypeScript 5+ |
199: | Styling | Tailwind CSS v4 |
200: | State | Zustand, React Query |
201: | Forms | React Hook Form, Zod |
202: | Testing | Vitest, Playwright |
203: | Deployment | Vercel |
204: 
205: ## Quality Gates
206: 
207: - [ ] TypeScript compiles without errors
208: - [ ] All tests passing
209: - [ ] Linting clean
210: - [ ] Performance metrics met (LCP, CLS, FID)
211: - [ ] Accessibility checked (WCAG 2.1)
212: - [ ] Responsive design verified
213: 
214: ## Related Workflow Bundles
215: 
216: - `development` - General development
217: - `testing-qa` - Testing workflow
218: - `documentation` - Documentation
219: - `typescript-development` - TypeScript patterns
220: 
221: ## Limitations
222: - Use this skill only when the task clearly matches the scope described above.
223: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
224: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/react-patterns/GUIDE.md
````markdown
  1: # React Patterns
  2: 
  3: > Principles for building production-ready React applications.
  4: 
  5: ---
  6: 
  7: ## 1. Component Design Principles
  8: 
  9: ### Component Types
 10: 
 11: | Type | Use | State |
 12: |------|-----|-------|
 13: | **Server** | Data fetching, static | None |
 14: | **Client** | Interactivity | useState, effects |
 15: | **Presentational** | UI display | Props only |
 16: | **Container** | Logic/state | Heavy state |
 17: 
 18: ### Design Rules
 19: 
 20: - One responsibility per component
 21: - Props down, events up
 22: - Composition over inheritance
 23: - Prefer small, focused components
 24: 
 25: ---
 26: 
 27: ## 2. Hook Patterns
 28: 
 29: ### When to Extract Hooks
 30: 
 31: | Pattern | Extract When |
 32: |---------|-------------|
 33: | **useLocalStorage** | Same storage logic needed |
 34: | **useDebounce** | Multiple debounced values |
 35: | **useFetch** | Repeated fetch patterns |
 36: | **useForm** | Complex form state |
 37: 
 38: ### Hook Rules
 39: 
 40: - Hooks at top level only
 41: - Same order every render
 42: - Custom hooks start with "use"
 43: - Clean up effects on unmount
 44: 
 45: ---
 46: 
 47: ## 3. State Management Selection
 48: 
 49: | Complexity | Solution |
 50: |------------|----------|
 51: | Simple | useState, useReducer |
 52: | Shared local | Context |
 53: | Server state | React Query, SWR |
 54: | Complex global | Zustand, Redux Toolkit |
 55: 
 56: ### State Placement
 57: 
 58: | Scope | Where |
 59: |-------|-------|
 60: | Single component | useState |
 61: | Parent-child | Lift state up |
 62: | Subtree | Context |
 63: | App-wide | Global store |
 64: 
 65: ---
 66: 
 67: ## 4. React 19 Patterns
 68: 
 69: ### New Hooks
 70: 
 71: | Hook | Purpose |
 72: |------|---------|
 73: | **useActionState** | Form submission state |
 74: | **useOptimistic** | Optimistic UI updates |
 75: | **use** | Read resources in render |
 76: 
 77: ### Compiler Benefits
 78: 
 79: - Automatic memoization
 80: - Less manual useMemo/useCallback
 81: - Focus on pure components
 82: 
 83: ---
 84: 
 85: ## 5. Composition Patterns
 86: 
 87: ### Compound Components
 88: 
 89: - Parent provides context
 90: - Children consume context
 91: - Flexible slot-based composition
 92: - Example: Tabs, Accordion, Dropdown
 93: 
 94: ### Render Props vs Hooks
 95: 
 96: | Use Case | Prefer |
 97: |----------|--------|
 98: | Reusable logic | Custom hook |
 99: | Render flexibility | Render props |
100: | Cross-cutting | Higher-order component |
101: 
102: ---
103: 
104: ## 6. Performance Principles
105: 
106: ### When to Optimize
107: 
108: | Signal | Action |
109: |--------|--------|
110: | Slow renders | Profile first |
111: | Large lists | Virtualize |
112: | Expensive calc | useMemo |
113: | Stable callbacks | useCallback |
114: 
115: ### Optimization Order
116: 
117: 1. Check if actually slow
118: 2. Profile with DevTools
119: 3. Identify bottleneck
120: 4. Apply targeted fix
121: 
122: ---
123: 
124: ## 7. Error Handling
125: 
126: ### Error Boundary Usage
127: 
128: | Scope | Placement |
129: |-------|-----------|
130: | App-wide | Root level |
131: | Feature | Route/feature level |
132: | Component | Around risky component |
133: 
134: ### Error Recovery
135: 
136: - Show fallback UI
137: - Log error
138: - Offer retry option
139: - Preserve user data
140: 
141: ---
142: 
143: ## 8. TypeScript Patterns
144: 
145: ### Props Typing
146: 
147: | Pattern | Use |
148: |---------|-----|
149: | Interface | Component props |
150: | Type | Unions, complex |
151: | Generic | Reusable components |
152: 
153: ### Common Types
154: 
155: | Need | Type |
156: |------|------|
157: | Children | ReactNode |
158: | Event handler | MouseEventHandler |
159: | Ref | RefObject<Element> |
160: 
161: ---
162: 
163: ## 9. Testing Principles
164: 
165: | Level | Focus |
166: |-------|-------|
167: | Unit | Pure functions, hooks |
168: | Integration | Component behavior |
169: | E2E | User flows |
170: 
171: ### Test Priorities
172: 
173: - User-visible behavior
174: - Edge cases
175: - Error states
176: - Accessibility
177: 
178: ---
179: 
180: ## 10. Anti-Patterns
181: 
182: | ❌ Don't | ✅ Do |
183: |----------|-------|
184: | Prop drilling deep | Use context |
185: | Giant components | Split smaller |
186: | useEffect for everything | Server components |
187: | Premature optimization | Profile first |
188: | Index as key | Stable unique ID |
189: 
190: ---
191: 
192: ## 11. File Structure
193: 
194: <img width="1150" height="1438" alt="image" src="https://github.com/user-attachments/assets/10369698-472c-4695-a494-2c0672103aa1" />
195: 
196: Use this image as a reference for a better file structure of the project
197: 
198: ---
199: 
200: > **Remember:** React is about composition. Build small, combine thoughtfully.
201: 
202: ## When to Use
203: This skill is applicable to execute the workflow or actions described in the overview.
204: 
205: ## Limitations
206: - Use this skill only when the task clearly matches the scope described above.
207: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
208: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/react-state-management/GUIDE.md
````markdown
  1: # React State Management
  2: 
  3: Comprehensive guide to modern React state management patterns, from local component state to global stores and server state synchronization.
  4: 
  5: ## Do not use this skill when
  6: 
  7: - The task is unrelated to react state management
  8: - You need a different domain or tool outside this scope
  9: 
 10: ## Instructions
 11: 
 12: - Clarify goals, constraints, and required inputs.
 13: - Apply relevant best practices and validate outcomes.
 14: - Provide actionable steps and verification.
 15: - If detailed examples are required, open [State and async UI](../../references/state-and-async-ui.md).
 16: 
 17: ## Use this skill when
 18: 
 19: - Setting up global state management in a React app
 20: - Choosing between Redux Toolkit, Zustand, or Jotai
 21: - Managing server state with React Query or SWR
 22: - Implementing optimistic updates
 23: - Debugging state-related issues
 24: - Migrating from legacy Redux to modern patterns
 25: 
 26: ## Core Concepts
 27: 
 28: ### 1. State Categories
 29: 
 30: | Type | Description | Solutions |
 31: |------|-------------|-----------|
 32: | **Local State** | Component-specific, UI state | useState, useReducer |
 33: | **Global State** | Shared across components | Redux Toolkit, Zustand, Jotai |
 34: | **Server State** | Remote data, caching | React Query, SWR, RTK Query |
 35: | **URL State** | Route parameters, search | React Router, nuqs |
 36: | **Form State** | Input values, validation | React Hook Form, Formik |
 37: 
 38: ### 2. Selection Criteria
 39: 
 40: ```
 41: Small app, simple state → Zustand or Jotai
 42: Large app, complex state → Redux Toolkit
 43: Heavy server interaction → React Query + light client state
 44: Atomic/granular updates → Jotai
 45: ```
 46: 
 47: ## Quick Start
 48: 
 49: ### Zustand (Simplest)
 50: 
 51: ```typescript
 52: // store/useStore.ts
 53: import { create } from 'zustand'
 54: import { devtools, persist } from 'zustand/middleware'
 55: 
 56: interface AppState {
 57:   user: User | null
 58:   theme: 'light' | 'dark'
 59:   setUser: (user: User | null) => void
 60:   toggleTheme: () => void
 61: }
 62: 
 63: export const useStore = create<AppState>()(
 64:   devtools(
 65:     persist(
 66:       (set) => ({
 67:         user: null,
 68:         theme: 'light',
 69:         setUser: (user) => set({ user }),
 70:         toggleTheme: () => set((state) => ({
 71:           theme: state.theme === 'light' ? 'dark' : 'light'
 72:         })),
 73:       }),
 74:       { name: 'app-storage' }
 75:     )
 76:   )
 77: )
 78: 
 79: // Usage in component
 80: function Header() {
 81:   const { user, theme, toggleTheme } = useStore()
 82:   return (
 83:     <header className={theme}>
 84:       {user?.name}
 85:       <button onClick={toggleTheme}>Toggle Theme</button>
 86:     </header>
 87:   )
 88: }
 89: ```
 90: 
 91: ## Patterns
 92: 
 93: ### Pattern 1: Redux Toolkit with TypeScript
 94: 
 95: ```typescript
 96: // store/index.ts
 97: import { configureStore } from '@reduxjs/toolkit'
 98: import { TypedUseSelectorHook, useDispatch, useSelector } from 'react-redux'
 99: import userReducer from './slices/userSlice'
100: import cartReducer from './slices/cartSlice'
101: 
102: export const store = configureStore({
103:   reducer: {
104:     user: userReducer,
105:     cart: cartReducer,
106:   },
107:   middleware: (getDefaultMiddleware) =>
108:     getDefaultMiddleware({
109:       serializableCheck: {
110:         ignoredActions: ['persist/PERSIST'],
111:       },
112:     }),
113: })
114: 
115: export type RootState = ReturnType<typeof store.getState>
116: export type AppDispatch = typeof store.dispatch
117: 
118: // Typed hooks
119: export const useAppDispatch: () => AppDispatch = useDispatch
120: export const useAppSelector: TypedUseSelectorHook<RootState> = useSelector
121: ```
122: 
123: ```typescript
124: // store/slices/userSlice.ts
125: import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
126: 
127: interface User {
128:   id: string
129:   email: string
130:   name: string
131: }
132: 
133: interface UserState {
134:   current: User | null
135:   status: 'idle' | 'loading' | 'succeeded' | 'failed'
136:   error: string | null
137: }
138: 
139: const initialState: UserState = {
140:   current: null,
141:   status: 'idle',
142:   error: null,
143: }
144: 
145: export const fetchUser = createAsyncThunk(
146:   'user/fetchUser',
147:   async (userId: string, { rejectWithValue }) => {
148:     try {
149:       const response = await fetch(`/api/users/${userId}`)
150:       if (!response.ok) throw new Error('Failed to fetch user')
151:       return await response.json()
152:     } catch (error) {
153:       return rejectWithValue((error as Error).message)
154:     }
155:   }
156: )
157: 
158: const userSlice = createSlice({
159:   name: 'user',
160:   initialState,
161:   reducers: {
162:     setUser: (state, action: PayloadAction<User>) => {
163:       state.current = action.payload
164:       state.status = 'succeeded'
165:     },
166:     clearUser: (state) => {
167:       state.current = null
168:       state.status = 'idle'
169:     },
170:   },
171:   extraReducers: (builder) => {
172:     builder
173:       .addCase(fetchUser.pending, (state) => {
174:         state.status = 'loading'
175:         state.error = null
176:       })
177:       .addCase(fetchUser.fulfilled, (state, action) => {
178:         state.status = 'succeeded'
179:         state.current = action.payload
180:       })
181:       .addCase(fetchUser.rejected, (state, action) => {
182:         state.status = 'failed'
183:         state.error = action.payload as string
184:       })
185:   },
186: })
187: 
188: export const { setUser, clearUser } = userSlice.actions
189: export default userSlice.reducer
190: ```
191: 
192: ### Pattern 2: Zustand with Slices (Scalable)
193: 
194: ```typescript
195: // store/slices/createUserSlice.ts
196: import { StateCreator } from 'zustand'
197: 
198: export interface UserSlice {
199:   user: User | null
200:   isAuthenticated: boolean
201:   login: (credentials: Credentials) => Promise<void>
202:   logout: () => void
203: }
204: 
205: export const createUserSlice: StateCreator<
206:   UserSlice & CartSlice, // Combined store type
207:   [],
208:   [],
209:   UserSlice
210: > = (set, get) => ({
211:   user: null,
212:   isAuthenticated: false,
213:   login: async (credentials) => {
214:     const user = await authApi.login(credentials)
215:     set({ user, isAuthenticated: true })
216:   },
217:   logout: () => {
218:     set({ user: null, isAuthenticated: false })
219:     // Can access other slices
220:     // get().clearCart()
221:   },
222: })
223: 
224: // store/index.ts
225: import { create } from 'zustand'
226: import { createUserSlice, UserSlice } from './slices/createUserSlice'
227: import { createCartSlice, CartSlice } from './slices/createCartSlice'
228: 
229: type StoreState = UserSlice & CartSlice
230: 
231: export const useStore = create<StoreState>()((...args) => ({
232:   ...createUserSlice(...args),
233:   ...createCartSlice(...args),
234: }))
235: 
236: // Selective subscriptions (prevents unnecessary re-renders)
237: export const useUser = () => useStore((state) => state.user)
238: export const useCart = () => useStore((state) => state.cart)
239: ```
240: 
241: ### Pattern 3: Jotai for Atomic State
242: 
243: ```typescript
244: // atoms/userAtoms.ts
245: import { atom } from 'jotai'
246: import { atomWithStorage } from 'jotai/utils'
247: 
248: // Basic atom
249: export const userAtom = atom<User | null>(null)
250: 
251: // Derived atom (computed)
252: export const isAuthenticatedAtom = atom((get) => get(userAtom) !== null)
253: 
254: // Atom with localStorage persistence
255: export const themeAtom = atomWithStorage<'light' | 'dark'>('theme', 'light')
256: 
257: // Async atom
258: export const userProfileAtom = atom(async (get) => {
259:   const user = get(userAtom)
260:   if (!user) return null
261:   const response = await fetch(`/api/users/${user.id}/profile`)
262:   return response.json()
263: })
264: 
265: // Write-only atom (action)
266: export const logoutAtom = atom(null, (get, set) => {
267:   set(userAtom, null)
268:   set(cartAtom, [])
269:   localStorage.removeItem('token')
270: })
271: 
272: // Usage
273: function Profile() {
274:   const [user] = useAtom(userAtom)
275:   const [, logout] = useAtom(logoutAtom)
276:   const [profile] = useAtom(userProfileAtom) // Suspense-enabled
277: 
278:   return (
279:     <Suspense fallback={<Skeleton />}>
280:       <ProfileContent profile={profile} onLogout={logout} />
281:     </Suspense>
282:   )
283: }
284: ```
285: 
286: ### Pattern 4: React Query for Server State
287: 
288: ```typescript
289: // hooks/useUsers.ts
290: import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
291: 
292: // Query keys factory
293: export const userKeys = {
294:   all: ['users'] as const,
295:   lists: () => [...userKeys.all, 'list'] as const,
296:   list: (filters: UserFilters) => [...userKeys.lists(), filters] as const,
297:   details: () => [...userKeys.all, 'detail'] as const,
298:   detail: (id: string) => [...userKeys.details(), id] as const,
299: }
300: 
301: // Fetch hook
302: export function useUsers(filters: UserFilters) {
303:   return useQuery({
304:     queryKey: userKeys.list(filters),
305:     queryFn: () => fetchUsers(filters),
306:     staleTime: 5 * 60 * 1000, // 5 minutes
307:     gcTime: 30 * 60 * 1000, // 30 minutes (formerly cacheTime)
308:   })
309: }
310: 
311: // Single user hook
312: export function useUser(id: string) {
313:   return useQuery({
314:     queryKey: userKeys.detail(id),
315:     queryFn: () => fetchUser(id),
316:     enabled: !!id, // Don't fetch if no id
317:   })
318: }
319: 
320: // Mutation with optimistic update
321: export function useUpdateUser() {
322:   const queryClient = useQueryClient()
323: 
324:   return useMutation({
325:     mutationFn: updateUser,
326:     onMutate: async (newUser) => {
327:       // Cancel outgoing refetches
328:       await queryClient.cancelQueries({ queryKey: userKeys.detail(newUser.id) })
329: 
330:       // Snapshot previous value
331:       const previousUser = queryClient.getQueryData(userKeys.detail(newUser.id))
332: 
333:       // Optimistically update
334:       queryClient.setQueryData(userKeys.detail(newUser.id), newUser)
335: 
336:       return { previousUser }
337:     },
338:     onError: (err, newUser, context) => {
339:       // Rollback on error
340:       queryClient.setQueryData(
341:         userKeys.detail(newUser.id),
342:         context?.previousUser
343:       )
344:     },
345:     onSettled: (data, error, variables) => {
346:       // Refetch after mutation
347:       queryClient.invalidateQueries({ queryKey: userKeys.detail(variables.id) })
348:     },
349:   })
350: }
351: ```
352: 
353: ### Pattern 5: Combining Client + Server State
354: 
355: ```typescript
356: // Zustand for client state
357: const useUIStore = create<UIState>((set) => ({
358:   sidebarOpen: true,
359:   modal: null,
360:   toggleSidebar: () => set((s) => ({ sidebarOpen: !s.sidebarOpen })),
361:   openModal: (modal) => set({ modal }),
362:   closeModal: () => set({ modal: null }),
363: }))
364: 
365: // React Query for server state
366: function Dashboard() {
367:   const { sidebarOpen, toggleSidebar } = useUIStore()
368:   const { data: users, isLoading } = useUsers({ active: true })
369:   const { data: stats } = useStats()
370: 
371:   if (isLoading) return <DashboardSkeleton />
372: 
373:   return (
374:     <div className={sidebarOpen ? 'with-sidebar' : ''}>
375:       <Sidebar open={sidebarOpen} onToggle={toggleSidebar} />
376:       <main>
377:         <StatsCards stats={stats} />
378:         <UserTable users={users} />
379:       </main>
380:     </div>
381:   )
382: }
383: ```
384: 
385: ## Best Practices
386: 
387: ### Do's
388: - **Colocate state** - Keep state as close to where it's used as possible
389: - **Use selectors** - Prevent unnecessary re-renders with selective subscriptions
390: - **Normalize data** - Flatten nested structures for easier updates
391: - **Type everything** - Full TypeScript coverage prevents runtime errors
392: - **Separate concerns** - Server state (React Query) vs client state (Zustand)
393: 
394: ### Don'ts
395: - **Don't over-globalize** - Not everything needs to be in global state
396: - **Don't duplicate server state** - Let React Query manage it
397: - **Don't mutate directly** - Always use immutable updates
398: - **Don't store derived data** - Compute it instead
399: - **Don't mix paradigms** - Pick one primary solution per category
400: 
401: ## Migration Guides
402: 
403: ### From Legacy Redux to RTK
404: 
405: ```typescript
406: // Before (legacy Redux)
407: const ADD_TODO = 'ADD_TODO'
408: const addTodo = (text) => ({ type: ADD_TODO, payload: text })
409: function todosReducer(state = [], action) {
410:   switch (action.type) {
411:     case ADD_TODO:
412:       return [...state, { text: action.payload, completed: false }]
413:     default:
414:       return state
415:   }
416: }
417: 
418: // After (Redux Toolkit)
419: const todosSlice = createSlice({
420:   name: 'todos',
421:   initialState: [],
422:   reducers: {
423:     addTodo: (state, action: PayloadAction<string>) => {
424:       // Immer allows "mutations"
425:       state.push({ text: action.payload, completed: false })
426:     },
427:   },
428: })
429: ```
430: 
431: ## Resources
432: 
433: - [Redux Toolkit Documentation](https://redux-toolkit.js.org/)
434: - [Zustand GitHub](https://github.com/pmndrs/zustand)
435: - [Jotai Documentation](https://jotai.org/)
436: - [TanStack Query](https://tanstack.com/query)
437: 
438: ## Limitations
439: - Use this skill only when the task clearly matches the scope described above.
440: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
441: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/react-ui-patterns/GUIDE.md
````markdown
  1: # React UI Patterns
  2: ## When to Use
  3: 
  4: Use this skill when you need modern React UI patterns for loading states, error handling, and data fetching. Use when building UI components, handling async data, or managing UI states.
  5: 
  6: 
  7: ## Core Principles
  8: 
  9: 1. **Never show stale UI** - Loading spinners only when actually loading
 10: 2. **Always surface errors** - Users must know when something fails
 11: 3. **Optimistic updates** - Make the UI feel instant
 12: 4. **Progressive disclosure** - Show content as it becomes available
 13: 5. **Graceful degradation** - Partial data is better than no data
 14: 
 15: ## Loading State Patterns
 16: 
 17: ### The Golden Rule
 18: 
 19: **Show loading indicator ONLY when there's no data to display.**
 20: 
 21: ```typescript
 22: // CORRECT - Only show loading when no data exists
 23: const { data, loading, error } = useGetItemsQuery();
 24: 
 25: if (error) return <ErrorState error={error} onRetry={refetch} />;
 26: if (loading && !data) return <LoadingState />;
 27: if (!data?.items.length) return <EmptyState />;
 28: 
 29: return <ItemList items={data.items} />;
 30: ```
 31: 
 32: ```typescript
 33: // WRONG - Shows spinner even when we have cached data
 34: if (loading) return <LoadingState />; // Flashes on refetch!
 35: ```
 36: 
 37: ### Loading State Decision Tree
 38: 
 39: ```
 40: Is there an error?
 41:   → Yes: Show error state with retry option
 42:   → No: Continue
 43: 
 44: Is it loading AND we have no data?
 45:   → Yes: Show loading indicator (spinner/skeleton)
 46:   → No: Continue
 47: 
 48: Do we have data?
 49:   → Yes, with items: Show the data
 50:   → Yes, but empty: Show empty state
 51:   → No: Show loading (fallback)
 52: ```
 53: 
 54: ### Skeleton vs Spinner
 55: 
 56: | Use Skeleton When | Use Spinner When |
 57: |-------------------|------------------|
 58: | Known content shape | Unknown content shape |
 59: | List/card layouts | Modal actions |
 60: | Initial page load | Button submissions |
 61: | Content placeholders | Inline operations |
 62: 
 63: ## Error Handling Patterns
 64: 
 65: ### The Error Handling Hierarchy
 66: 
 67: ```
 68: 1. Inline error (field-level) → Form validation errors
 69: 2. Toast notification → Recoverable errors, user can retry
 70: 3. Error banner → Page-level errors, data still partially usable
 71: 4. Full error screen → Unrecoverable, needs user action
 72: ```
 73: 
 74: ### Always Show Errors
 75: 
 76: **CRITICAL: Never swallow errors silently.**
 77: 
 78: ```typescript
 79: // CORRECT - Error always surfaced to user
 80: const [createItem, { loading }] = useCreateItemMutation({
 81:   onCompleted: () => {
 82:     toast.success({ title: 'Item created' });
 83:   },
 84:   onError: (error) => {
 85:     console.error('createItem failed:', error);
 86:     toast.error({ title: 'Failed to create item' });
 87:   },
 88: });
 89: 
 90: // WRONG - Error silently caught, user has no idea
 91: const [createItem] = useCreateItemMutation({
 92:   onError: (error) => {
 93:     console.error(error); // User sees nothing!
 94:   },
 95: });
 96: ```
 97: 
 98: ### Error State Component Pattern
 99: 
100: ```typescript
101: interface ErrorStateProps {
102:   error: Error;
103:   onRetry?: () => void;
104:   title?: string;
105: }
106: 
107: const ErrorState = ({ error, onRetry, title }: ErrorStateProps) => (
108:   <div className="error-state">
109:     <Icon name="exclamation-circle" />
110:     <h3>{title ?? 'Something went wrong'}</h3>
111:     <p>{error.message}</p>
112:     {onRetry && (
113:       <Button onClick={onRetry}>Try Again</Button>
114:     )}
115:   </div>
116: );
117: ```
118: 
119: ## Button State Patterns
120: 
121: ### Button Loading State
122: 
123: ```tsx
124: <Button
125:   onClick={handleSubmit}
126:   isLoading={isSubmitting}
127:   disabled={!isValid || isSubmitting}
128: >
129:   Submit
130: </Button>
131: ```
132: 
133: ### Disable During Operations
134: 
135: **CRITICAL: Always disable triggers during async operations.**
136: 
137: ```tsx
138: // CORRECT - Button disabled while loading
139: <Button
140:   disabled={isSubmitting}
141:   isLoading={isSubmitting}
142:   onClick={handleSubmit}
143: >
144:   Submit
145: </Button>
146: 
147: // WRONG - User can tap multiple times
148: <Button onClick={handleSubmit}>
149:   {isSubmitting ? 'Submitting...' : 'Submit'}
150: </Button>
151: ```
152: 
153: ## Empty States
154: 
155: ### Empty State Requirements
156: 
157: Every list/collection MUST have an empty state:
158: 
159: ```tsx
160: // WRONG - No empty state
161: return <FlatList data={items} />;
162: 
163: // CORRECT - Explicit empty state
164: return (
165:   <FlatList
166:     data={items}
167:     ListEmptyComponent={<EmptyState />}
168:   />
169: );
170: ```
171: 
172: ### Contextual Empty States
173: 
174: ```tsx
175: // Search with no results
176: <EmptyState
177:   icon="search"
178:   title="No results found"
179:   description="Try different search terms"
180: />
181: 
182: // List with no items yet
183: <EmptyState
184:   icon="plus-circle"
185:   title="No items yet"
186:   description="Create your first item"
187:   action={{ label: 'Create Item', onClick: handleCreate }}
188: />
189: ```
190: 
191: ## Form Submission Pattern
192: 
193: ```tsx
194: const MyForm = () => {
195:   const [submit, { loading }] = useSubmitMutation({
196:     onCompleted: handleSuccess,
197:     onError: handleError,
198:   });
199: 
200:   const handleSubmit = async () => {
201:     if (!isValid) {
202:       toast.error({ title: 'Please fix errors' });
203:       return;
204:     }
205:     await submit({ variables: { input: values } });
206:   };
207: 
208:   return (
209:     <form>
210:       <Input
211:         value={values.name}
212:         onChange={handleChange('name')}
213:         error={touched.name ? errors.name : undefined}
214:       />
215:       <Button
216:         type="submit"
217:         onClick={handleSubmit}
218:         disabled={!isValid || loading}
219:         isLoading={loading}
220:       >
221:         Submit
222:       </Button>
223:     </form>
224:   );
225: };
226: ```
227: 
228: ## Anti-Patterns
229: 
230: ### Loading States
231: 
232: ```typescript
233: // WRONG - Spinner when data exists (causes flash)
234: if (loading) return <Spinner />;
235: 
236: // CORRECT - Only show loading without data
237: if (loading && !data) return <Spinner />;
238: ```
239: 
240: ### Error Handling
241: 
242: ```typescript
243: // WRONG - Error swallowed
244: try {
245:   await mutation();
246: } catch (e) {
247:   console.log(e); // User has no idea!
248: }
249: 
250: // CORRECT - Error surfaced
251: onError: (error) => {
252:   console.error('operation failed:', error);
253:   toast.error({ title: 'Operation failed' });
254: }
255: ```
256: 
257: ### Button States
258: 
259: ```typescript
260: // WRONG - Button not disabled during submission
261: <Button onClick={submit}>Submit</Button>
262: 
263: // CORRECT - Disabled and shows loading
264: <Button onClick={submit} disabled={loading} isLoading={loading}>
265:   Submit
266: </Button>
267: ```
268: 
269: ## Checklist
270: 
271: Before completing any UI component:
272: 
273: **UI States:**
274: - [ ] Error state handled and shown to user
275: - [ ] Loading state shown only when no data exists
276: - [ ] Empty state provided for collections
277: - [ ] Buttons disabled during async operations
278: - [ ] Buttons show loading indicator when appropriate
279: 
280: **Data & Mutations:**
281: - [ ] Mutations have onError handler
282: - [ ] All user actions have feedback (toast/visual)
283: 
284: ## Integration with Other Skills
285: 
286: - **graphql-schema**: Use mutation patterns with proper error handling
287: - **testing-patterns**: Test all UI states (loading, error, empty, success)
288: - **formik-patterns**: Apply form submission patterns
289: 
290: ## Limitations
291: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
292: 
293: - Use this skill only when the task clearly matches its upstream source and local project context.
294: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
295: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
````

## File: references/components-and-hooks.md
````markdown
 1: # Components and hooks
 2: 
 3: - Compose with children and typed props. Use a discriminated union when variants require different fields or actions. Type DOM events from the underlying element and preserve native semantics, handler behavior, and ref contracts in wrappers. Extract a hook for reusable stateful behavior or a meaningful synchronization boundary.
 4: - Keep render idempotent and avoid mutating props, state, or external data during render. Follow the Rules of Hooks, including the version-specific rules for special APIs such as `use`. Explain the invariant if a dependency rule needs a localized exception.
 5: - Derive display values from current props or state. Use functional updates for state calculated from its previous value. Use refs for imperative handles and values that do not drive rendering. Keep components defined at stable identities and use stable domain keys in reorderable lists. Use a key change deliberately when replacing an entity should reset its subtree.
 6: - For effects, identify the external system, include reactive dependencies, and pair setup with cleanup. Check subscriptions, timers, and in-flight results under dependency changes and remounts. Move a save, submit, or navigation caused by a specific interaction into its event path. Avoid copying props into state unless the UI intentionally owns an independent draft.
 7: - Build controls from native elements when possible. Give controls accessible names, associate validation with fields, and preserve keyboard and focus behavior. For dialogs and composites, use the repository's established accessible primitives and verify focus on opening, closing, and recovery.
 8: - Use error boundaries to contain render failures at useful recovery points. Handle event and mutation failures in their own execution path. Keep the fallback actionable and log diagnostic details through the app's existing reporting path.
 9: - Test behavior through roles, labels, and user interactions. Verify focus, loading, recovery, stale response ordering, or key-based resets when these are part of the changed behavior. Run the project's typecheck, lint, and relevant tests with installed dependencies.
10: 
11: Official references [Rules of React](https://react.dev/reference/rules) and [Effects and derived state](https://react.dev/learn/you-might-not-need-an-effect).
````

## File: references/modernization.md
````markdown
 1: # Modernization
 2: 
 3: 1. Inventory React, React DOM, framework, JSX transform, TypeScript declarations, lint/test tools, and peer dependencies. Capture behavior and establish a baseline build before the upgrade.
 4: 2. Read release and upgrade guidance for the installed and target versions. Upgrade related packages together as required by their peer contracts. Plan incremental changes where legacy root APIs, refs, context, test tooling, or deprecations affect multiple entry points.
 5: 3. Translate class behavior by responsibility. Map local state to state or a reducer, move interaction side effects to handlers, and pair external synchronization with cleanup. Check preservation of state identity, callback timing, error boundaries, refs, and imperative integrations. Keep an existing class error boundary or use the app's supported boundary abstraction where appropriate.
 6: 4. Use a version-matched codemod when its scope is clear. Inspect its diff and verify changes to import paths, types, and calling conventions. Run relevant checks after each stage.
 7: 5. Adopt transitions, Suspense, action APIs, ref changes, or React Compiler only where supported and appropriate. Check semantics and recovery paths. After enabling development Strict Mode, investigate non-idempotent setup and cleanup instead of using a global flag to skip repeated work.
 8: 6. Run typecheck, lint, tests, and a production build with the resulting dependency set. Verify representative interactions, async cleanup, server hydration where applicable, and integration with the actual runtime.
 9: 
10: Official reference [React 19 upgrade guide](https://react.dev/blog/2024/04/25/react-19-upgrade-guide).
````

## File: references/nextjs-and-server-rendering.md
````markdown
 1: # Next.js and server rendering
 2: 
 3: - Identify the router and installed Next.js version. Use its actual routing, data, caching, and deployment conventions. In App Router projects, keep server-owned reads and secrets on the server. Introduce client entry points for interactive state, effects, or browser APIs, and pass values supported across the React Server Component boundary. Keep client imports narrow and preserve existing providers and layout ownership.
 4: - Place pending, error, and not-found UI at useful route or subtree boundaries. When streaming supported data under Suspense, choose boundaries that let useful content appear independently. Start independent requests early when safe. Maintain intended prefetch, navigation, and mutation feedback.
 5: - Determine cache scope and invalidation from the installed framework and the data contract. Check per-request deduplication, persistent caching, and route/client caching independently. Keep user-scoped reads and cache keys isolated. Replay invalidation through navigation, refresh, and a fresh session as appropriate.
 6: - Validate and authorize server mutations using existing application controls. Return expected validation issues to the form, apply the appropriate invalidation, and verify duplicate and failed submissions. Keep server-only credentials and implementation details out of client modules and serialized data.
 7: - To debug hydration, compare the server HTML with the first client render under the same initial data. Inspect invalid markup, clocks, locale/timezone differences, IDs, browser-only APIs, storage-derived defaults, and changing external data. Use deterministic initial markup or a framework-supported client-only boundary when necessary. Reserve hydration suppression for a deliberate isolated mismatch.
 8: - For browser-stored preferences, start with a deterministic snapshot, then read and validate storage after hydration. Guard persistence until initialization completes so defaults cannot overwrite saved data. If the first paint must reflect preferences, use request-readable state when appropriate.
 9: - Verify the production build and representative route paths, including a direct request, client navigation, and loading or mutation failure. Check the real deployment runtime if the change depends on environment support.
10: 
11: Official references [Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components) and [Hydration](https://react.dev/reference/react-dom/client/hydrateRoot).
````

## File: references/performance.md
````markdown
 1: # Performance
 2: 
 3: ## Diagnose before changing code
 4: 
 5: 1. Reproduce the slow action with representative data and record a baseline. Use a browser performance trace and network waterfall to find blocking work and a React DevTools profile to identify expensive commits. Keep the device, build, data, and interaction comparable.
 6: 2. Identify whether the cost is request latency, received bytes, JavaScript, subscription fan-out, React rendering, layout, or paint. A high render count is secondary to the cost and user-visible latency.
 7: 3. Isolate the responsible work. Test the smallest change and compare the same action. Check that loading, correctness, accessibility, and interaction responsiveness hold.
 8: 
 9: ## Match the fix to the cost
10: 
11: | Finding | Useful first move |
12: | --- | --- |
13: | Independent requests wait for each other | Start them as soon as their inputs are available and keep true dependencies sequential |
14: | Heavy initial JavaScript | Inspect the bundle, move server-only work out of the client graph, and defer expensive optional features or third parties |
15: | Unrelated updates rerender a large tree | Move rapidly changing state down, narrow store subscriptions, and preserve stable keys |
16: | A measured expensive pure child repeatedly gets equivalent props | Stabilize the relevant inputs and use memoization where supported and beneficial |
17: | Large mounted lists or graphs dominate work | Reduce rendered content, consider virtualization, and verify navigation, accessibility, and scroll behavior |
18: | Urgent interaction waits on non-urgent rendering | Separate urgent input from deferred rendering or version-supported transitions |
19: 
20: Example: if a timer update rerenders a parent that owns a long list, place the timer state in the clock component. Re-profile the list commits before adding memoization. If sorting or filtering dominates, measure that computation separately and choose between moving the work, memoizing stable inputs, or limiting the dataset.
21: 
22: For SSR or route performance, measure the request waterfall, response or streaming behavior, serialized data, and client JavaScript. Scope caching to the data's lifetime and audience. Treat small loop, allocation, and DOM optimizations as targeted fixes for measured hotspots.
23: 
24: Official reference [React Profiler](https://react.dev/reference/react/Profiler).
25: 
26: Further examples [Vercel React Best Practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices).
````

## File: references/react-flow.md
````markdown
 1: # React Flow
 2: 
 3: - Inspect the installed React Flow package and version, including import paths and controlled versus uncontrolled configuration. Preserve existing provider scope, store conventions, and persisted graph format.
 4: - For custom nodes, define a discriminated node union keyed by node type, use the installed version's node/props generics, and keep the node/edge renderer registries stable. Narrow by type before accessing custom data. Reuse typed actions or context for editing, and preserve unique handle IDs and edge references.
 5: - Own nodes and edges consistently. Apply library change events through the established store or controlled handlers. Subscribe to the smallest necessary slices. Keep selection and viewport state out of heavy graph computations unless they are inputs. Update node internals through the library API when dynamic handle geometry changes.
 6: - Treat hierarchy and layout as graph operations with explicit rules. Track stable parent/child relationships, handle invalid or cyclic input where relevant, and define the behavior for edges connected to hidden nodes. Preserve selection and viewport through search, focus, collapse, and expansion. Derive visible nodes and edges without discarding the authoritative graph.
 7: - Measure drag, pan, zoom, search, and expand or collapse before optimizing. Stabilize expensive custom nodes and handlers where profiles justify it, avoid rebuilding whole graphs for a selected ID, and avoid layout on each drag frame unless required. Use realistic graph sizes and test keyboard interaction.
 8: - Verify persistence and rehydration, typed node registration, edge updates, dynamic handles, and layout with representative graphs. Check install-version documentation before copying older examples.
 9: 
10: Official references [React Flow TypeScript](https://reactflow.dev/learn/advanced-use/typescript) and [React Flow performance](https://reactflow.dev/learn/advanced-use/performance).
11: 
12: ## Example for projects using @xyflow/react
13: 
14: Register a typed renderer at module scope. Add the node type to the project's node union and validate external graph data before passing it into the editor.
15: 
16: ```tsx
17: import type { Node, NodeProps, NodeTypes } from '@xyflow/react'
18: 
19: type StatusNode = Node<{ label: string; complete: boolean }, 'status'>
20: 
21: function StatusNodeView({ data }: NodeProps<StatusNode>) {
22:   return <div>{data.label} ({data.complete ? 'complete' : 'pending'})</div>
23: }
24: 
25: export const nodeTypes = { status: StatusNodeView } satisfies NodeTypes
26: ```
````

## File: references/state-and-async-ui.md
````markdown
 1: # State and async UI
 2: 
 3: ## Choose ownership
 4: 
 5: | State | Typical owner |
 6: | --- | --- |
 7: | Temporary UI or editable draft | Local component or nearest shared owner |
 8: | Related transitions within a feature | Reducer when named actions clarify the changes |
 9: | Shareable page controls | Router or URL search params with parsing and defaults |
10: | Cross-tree configuration or scoped dependencies | Context with a provider at the feature boundary |
11: | Shared client state with richer subscriptions | Existing store and selectors |
12: | Remote data with freshness and mutations | Framework data APIs or an existing query cache |
13: 
14: Reuse the installed solution. Redux Toolkit fits explicit domain actions, middleware, and existing Redux workflows. Zustand fits shared stores with targeted selectors. Jotai fits atom-based dependency graphs. TanStack Query or the existing query library fits asynchronous server state. Avoid mirroring query data into a separate store unless the feature owns an independent draft with an explicit reset or merge policy.
15: 
16: ## Model the displayed states
17: 
18: - **Initial load:** Use a skeleton when layout is known, or a concise loading indicator for a small operation. Preserve layout and announce meaningful status accessibly.
19: - **Background refresh:** Keep usable data visible and surface update status or recoverable failures without replacing the entire screen.
20: - **Empty:** Distinguish an empty collection from a filter with no matches. Provide the applicable next action or clear-filter control.
21: - **Failure:** Give scoped feedback and a retry or recovery path when viable. Keep prior data or unsaved input if safe. Use a boundary for unexpected render errors and explicit state for expected request errors.
22: - **Submission:** Keep the request state associated with the originating action. Prevent accidental duplicate submissions and handle server validation. Coordinate client and server behavior for operations that may be retried.
23: 
24: ## Coordinate data
25: 
26: Include all inputs and tenant or account scope in query keys where relevant. Decide when to invalidate, refetch, or update the cache based on mutation outcomes. When optimistic behavior is warranted, preserve a rollback strategy and handle concurrent mutations or refetches. Keep server and client validation aligned and test slow responses, failed requests, and out-of-order completion. Reuse cancellation or stale-result handling provided by the project. Start independent reads together only when they can execute safely in parallel.
27: 
28: See the [TanStack Query documentation](https://tanstack.com/query/latest/docs/framework/react/overview) for the installed version's cache and mutation behavior.
````

## File: references/vite.md
````markdown
 1: # React with Vite
 2: 
 3: ## Establish the entry points
 4: 
 5: - Check the pinned Vite, React plugin, Node, package manager, TypeScript and test runner. Follow the installed Vite major's docs. For a new app, start from a compatible React and TypeScript template and add optional integrations only when needed.
 6: - Trace `index.html`, the React entry module, router and provider mounting, imported CSS, and the deployment output. Colocate feature code and tests. Introduce feature boundaries as the application grows and use workspace package exports for cross-package contracts.
 7: - Use the repository's existing React plugin and inspect plugin effects separately for dev, build, and tests. Align import aliases across Vite, TypeScript, the test runner, and Storybook when applicable. Confirm how each workspace resolves React before applying deduplication. Prefer compatible peer dependencies for shared UI packages.
 8: 
 9: ## Diagnose dev and production separately
10: 
11: | Symptom | Inspect |
12: | --- | --- |
13: | Alias typechecks but browser import fails | Vite resolution, alias target and file case, workspace exports, and test or preview config |
14: | Fast Refresh remounts a component | Refresh boundary, mixed exports, module graph, and React plugin version |
15: | Development API requests work but deployment fails | Dev proxy versus the production host's API routing, base URL, credentials, and browser network response |
16: | Built assets 404 under a subpath | Vite base, router base, host mount path, and emitted asset URLs |
17: | Direct navigation to an SPA route returns 404 | Host fallback to the app entry HTML, preserving asset and API routing |
18: | Variables differ in preview or deployment | Build mode and injected build-time values, then inspect the deployed artifact |
19: | Shared UI renders unstyled | CSS entry imports, consumer CSS pipeline, library CSS exports, and utility source scanning if applicable |
20: 
21: Treat client env as public. Vite's default client prefix is `VITE_`. Values exposed to the client are bundled for that build. Check mode and environment precedence, parse strings as needed, and keep credentials on the server. Use imported asset URLs when the build should process the asset and follow the host's base-path behavior for public files.
22: 
23: ## Test and optimize
24: 
25: - Run the project's explicit typecheck, lint, and tests alongside the production build. Vite's TypeScript transform does not substitute for typechecking. Use the repository's Vitest or existing runner and configured browser/DOM environment for interaction tests. Use the normal router and provider test wrapper.
26: - Measure initial and navigational chunks, compressed transfer size, parse cost, and user-visible latency. Use the project's existing analyzer or a compatible plugin with the installed bundler. Split routes or expensive optional features when the evidence warrants it. Inspect duplication and shared chunks before adding manual chunk rules.
27: - Run production preview as a local smoke test, then verify the actual host when routing, headers, env injection, subpaths, caching, or deployment fallback is involved. Verify direct navigation and a representative lazy route.
28: 
29: Official references [Vite guide](https://vite.dev/guide/), [Environment and modes](https://vite.dev/guide/env-and-mode.html), and [Production build](https://vite.dev/guide/build.html).
````

## File: README.md
````markdown
 1: # React Master Skill
 2: 
 3: The archive contains `react/SKILL.md` as its sole discoverable skill. Internal guides live under `react/guides/`; shared references live under `react/references/`. Use the master routing index to select relevant guides.
 4: 
 5: ## Guides
 6: 
 7: - [react-best-practices](guides/react-best-practices/GUIDE.md)
 8: - [react-component-performance](guides/react-component-performance/GUIDE.md)
 9: - [react-flow-architect](guides/react-flow-architect/GUIDE.md)
10: - [react-flow-node-ts](guides/react-flow-node-ts/GUIDE.md)
11: - [react-modernization](guides/react-modernization/GUIDE.md)
12: - [react-native-architecture](guides/react-native-architecture/GUIDE.md)
13: - [react-native-skills](guides/react-native-skills/GUIDE.md)
14: - [react-nextjs-development](guides/react-nextjs-development/GUIDE.md)
15: - [react-patterns](guides/react-patterns/GUIDE.md)
16: - [react-state-management](guides/react-state-management/GUIDE.md)
17: - [react-ui-patterns](guides/react-ui-patterns/GUIDE.md)
````

## File: SKILL.md
````markdown
  1: ---
  2: name: "react"
  3: description: >-
  4:   Master router for React and Next.js development, components, hooks, performance, state management,
  5:   UI patterns, React Flow, TypeScript, and modernization. Read focused internal guides for the
  6:   relevant task. Subjects include design, implementation, review, debugging, modernizing React
  7:   applications, components, and hooks. Additionally, use for React and TSX composition, effects, state
  8:   management, forms, accessibility, async UI, testing, profiling and performance, SSR and hydration,
  9:   Next.js App Router and Server Components, Vite setup and production builds, React upgrades, and
 10:   typed React Flow diagrams, React Native and Expo architecture, native navigation, animations, lists,
 11:   and mobile performance.
 12: ---
 13: 
 14: # React: Master Skill Router
 15: 
 16: One discoverable skill with focused, internal references. Select the smallest relevant guide set rather than reading everything.
 17: 
 18: ## Routing index
 19: 
 20: ### Component architecture and hooks
 21: 
 22: | User intent | Read this guide |
 23: | --- | --- |
 24: | React component architecture and hooks | [guides/react-patterns/GUIDE.md](guides/react-patterns/GUIDE.md) |
 25: 
 26: ### UI patterns and asynchronous interfaces
 27: 
 28: | User intent | Read this guide |
 29: | --- | --- |
 30: | Loading, errors, accessibility and UI states | [guides/react-ui-patterns/GUIDE.md](guides/react-ui-patterns/GUIDE.md) |
 31: 
 32: ### State management
 33: 
 34: | User intent | Read this guide |
 35: | --- | --- |
 36: | State management, query caching and choosing stores | [guides/react-state-management/GUIDE.md](guides/react-state-management/GUIDE.md) |
 37: 
 38: ### Performance and optimization
 39: 
 40: | User intent | Read this guide |
 41: | --- | --- |
 42: | React and Next.js performance | [guides/react-best-practices/GUIDE.md](guides/react-best-practices/GUIDE.md) |
 43: | Diagnosing an individual slow component | [guides/react-component-performance/GUIDE.md](guides/react-component-performance/GUIDE.md) |
 44: 
 45: ### Next.js development
 46: 
 47: | User intent | Read this guide |
 48: | --- | --- |
 49: | Next.js App Router and development workflow | [guides/react-nextjs-development/GUIDE.md](guides/react-nextjs-development/GUIDE.md) |
 50: 
 51: ### React modernization
 52: 
 53: | User intent | Read this guide |
 54: | --- | --- |
 55: | React version upgrades, class-to-hooks migration | [guides/react-modernization/GUIDE.md](guides/react-modernization/GUIDE.md) |
 56: 
 57: ### React Flow and typed nodes
 58: 
 59: | User intent | Read this guide |
 60: | --- | --- |
 61: | React Flow canvas, graphs, hierarchical navigation | [guides/react-flow-architect/GUIDE.md](guides/react-flow-architect/GUIDE.md) |
 62: | Typed custom React Flow nodes | [guides/react-flow-node-ts/GUIDE.md](guides/react-flow-node-ts/GUIDE.md) |
 63: 
 64: ### React Native and Expo
 65: 
 66: | User intent | Read this guide |
 67: | --- | --- |
 68: | Native architecture, navigation, offline workflows and Expo | [guides/react-native-architecture/GUIDE.md](guides/react-native-architecture/GUIDE.md) |
 69: | Native performance, animation, lists, UI and platform rules | [guides/react-native-skills/GUIDE.md](guides/react-native-skills/GUIDE.md) |
 70: 
 71: ## Workflow
 72: 
 73: 1. Identify whether the task concerns React, Next.js, React Flow, React Native/Expo, or multiple layers.
 74: 2. Load the matching guide from the routing index. For ambiguous tasks, start with `react-patterns`; add one focused companion guide when useful.
 75: 3. Follow the selected guide's actual examples and safeguards; open adjacent references and rule files only as needed.
 76: 4. Treat version-specific guidance as potentially dated: check the project's installed versions and official documentation for version-sensitive APIs and behavior.
 77: 5. Validate TypeScript, tests, lint, and builds using the project's existing commands where available; do not claim to have run checks without executing them.
 78: 
 79: ## Cross-guide choices
 80: 
 81: - UI components: start with `react-patterns`, then `react-ui-patterns`.
 82: - Next.js performance: start with `react-best-practices`, then `react-nextjs-development`.
 83: - React Flow application: start with `react-flow-architect`, then `react-flow-node-ts` for node implementation.
 84: - Component performance: `react-component-performance` for diagnosis, `react-best-practices` for broader optimization.
 85: - State management: `react-state-management`; avoid adding a store when local state suffices.
 86: 
 87: - React Native and Expo: start with `react-native-architecture` for architecture and `react-native-skills` for targeted platform rules. Do not assume browser APIs apply to native.
 88: 
 89: ## Internal assets
 90: 
 91: Additional `rules/`, `references/`, `resources/`, `agents/`, and `AGENTS.md` content resides alongside each guide. These are reference material, not separately installable skills.
 92: 
 93: 
 94: ## References
 95: 
 96: | Task | Reference |
 97: | --- | --- |
 98: | Components, hooks, identity, typed props, accessibility, and testing | [Components and hooks](references/components-and-hooks.md) |
 99: | State ownership, Redux Toolkit, Zustand, Jotai, TanStack Query, forms, and async UI | [State and async UI](references/state-and-async-ui.md) |
100: | Profiler, render isolation, waterfalls, bundles, and long lists | [Performance](references/performance.md) |
101: | React + Vite setup, project structure, aliases, HMR, env, testing, assets, and builds | [Vite](references/vite.md) |
102: | Next.js routing, Server Components, hydration, caching, and mutations | [Next.js and server rendering](references/nextjs-and-server-rendering.md) |
103: | Class-to-hooks migrations, version upgrades, codemods, and React 19 adoption | [Modernization](references/modernization.md) |
104: | Typed React Flow nodes, graph state, layout, navigation, and profiling | [React Flow](references/react-flow.md) |
105: 
106: Use the repository's pinned dependencies. Verify version-sensitive APIs against official documentation before adopting them. For general TypeScript type design, use TypeScript Master when available.
````
