This file is a merged representation of a subset of the codebase, containing specifically included files and files not matching ignore patterns, combined into a single document by Repomix.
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
- Only files matching these patterns are included: tailwind/**/*
- Files matching these patterns are excluded: *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
tailwind/
  agents/
    openai.yaml
  assets/
    icon.svg
    theme.css
  guides/
    tailwind-advanced-layouts/
      GUIDE.md
    tailwind-design-system/
      resources/
        implementation-playbook.md
      GUIDE.md
    tailwind-patterns/
      GUIDE.md
    tailwind-theme-builder/
      assets/
        components.json
        index.css
        theme-provider.tsx
        tsconfig.app.json
        utils.ts
        vite.config.ts
      references/
        migration-guide.md
      GUIDE.md
    tailwind-v4-docs/
      references/
        docs-source.txt
        engineering-playbook.md
        gotchas.md
      scripts/
        sync_tailwind_docs.py
      GUIDE.md
    tailwind-v4-expert/
      references/
        1-migration.md
        2-design-system.md
        3-layout-and-containers.md
        4-custom-utilities.md
      GUIDE.md
  references/
    build-and-migration.md
    themes-and-tokens.md
    utilities-and-layout.md
  README.md
  SKILL.md
````

# Files

## File: tailwind/agents/openai.yaml
````yaml
 1: interface:
 2:   display_name: Tailwind
 3:   short_description: Tailwind CSS v4 themes, utilities, and builds
 4:   default_prompt: Use $tailwind to implement or debug this Tailwind CSS v4
 5:     styling change.
 6:   icon_small: assets/icon.svg
 7:   icon_large: assets/icon.svg
 8: policy:
 9:   products:
10:   - chatgpt
11:   - codex
12:   - api
13:   - atlas
14:   allow_implicit_invocation: true
````

## File: tailwind/assets/icon.svg
````xml
1: <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
2: <path d="M7 20.4524C6.225 20.4524 5.53333 20.2857 4.925 19.9524C4.31667 19.6107 3.84167 19.1357 3.5 18.5274C3.16667 17.9191 3 17.2274 3 16.4524V6.45239C3 5.67739 3.16667 4.98573 3.5 4.37739C3.84167 3.76906 4.31667 3.29823 4.925 2.96489C5.53333 2.62323 6.225 2.45239 7 2.45239H17C17.775 2.45239 18.4667 2.62323 19.075 2.96489C19.6833 3.29823 20.1542 3.76906 20.4875 4.37739C20.8292 4.98573 21 5.67739 21 6.45239V16.4524C21 17.2274 20.8292 17.9191 20.4875 18.5274C20.1542 19.1357 19.6833 19.6107 19.075 19.9524C18.4667 20.2857 17.775 20.4524 17 20.4524H7Z" fill="#4D4D4D"/>
3: <path fill-rule="evenodd" clip-rule="evenodd" d="M7.95981 8.77245C8.22487 8.41907 8.72648 8.34735 9.07992 8.6123C9.43319 8.87741 9.50509 9.37903 9.24008 9.73241L7.79965 11.6523L9.24008 13.5723C9.50496 13.9257 9.43325 14.4273 9.07992 14.6924C8.72654 14.9573 8.22491 14.8854 7.95981 14.5322L6.16 12.1328C5.94667 11.8484 5.94667 11.4563 6.16 11.1719L7.95981 8.77245Z" fill="white"/>
4: <path fill-rule="evenodd" clip-rule="evenodd" d="M12.6844 8.89452C12.882 8.49943 13.3625 8.33957 13.7577 8.5371C14.1526 8.73474 14.3136 9.21526 14.1161 9.61034L11.7157 14.4101C11.5181 14.8051 11.0375 14.9649 10.6424 14.7676C10.2473 14.57 10.0865 14.0895 10.284 13.6943L12.6844 8.89452Z" fill="white"/>
5: <path fill-rule="evenodd" clip-rule="evenodd" d="M15.3202 8.6123C15.6736 8.34741 16.1752 8.41908 16.4403 8.77245L18.2401 11.1719C18.4533 11.4563 18.4534 11.8484 18.2401 12.1328L16.4403 14.5322C16.1753 14.8855 15.6736 14.9571 15.3202 14.6924C14.9667 14.4273 14.8949 13.9257 15.16 13.5723L16.5995 11.6523L15.16 9.73241C14.8949 9.37896 14.9667 8.87738 15.3202 8.6123Z" fill="white"/>
6: </svg>
````

## File: tailwind/assets/theme.css
````css
 1: @import "tailwindcss";
 2: 
 3: @custom-variant dark (&:where(.dark, .dark *));
 4: 
 5: :root {
 6:   --app-background: oklch(0.98 0.01 250);
 7:   --app-foreground: oklch(0.22 0.03 250);
 8:   --app-focus: oklch(0.46 0.15 250);
 9: }
10: 
11: .dark {
12:   --app-background: oklch(0.18 0.03 250);
13:   --app-foreground: oklch(0.94 0.01 250);
14:   --app-focus: oklch(0.75 0.12 250);
15: }
16: 
17: @theme inline {
18:   --color-background: var(--app-background);
19:   --color-foreground: var(--app-foreground);
20:   --color-focus: var(--app-focus);
21: }
````

## File: tailwind/guides/tailwind-advanced-layouts/GUIDE.md
````markdown
  1: ---
  2: name: tailwindcss-advanced-layouts
  3: description: |
  4:   Tailwind CSS advanced layout techniques including CSS Grid and Flexbox patterns.
  5:   Use when routed by the master skill for: (1) building complex layouts with CSS Grid, (2) grid-template-areas via Tailwind v4 arbitrary values, (3) responsive grid (grid-cols-*, auto-fit, minmax), (4) Flexbox patterns (flex-1, flex-grow, gap), (5) sticky headers and footers, (6) holy grail layout, (7) masonry-style layouts, (8) container queries (@container) with Tailwind, (9) subgrid usage, (10) aspect-ratio utilities, (11) magazine-style multi-column layouts.
  6:   Provides: Grid template recipes, container-query patterns, holy-grail templates, masonry alternatives, and aspect-ratio examples.
  7: ---
  8: 
  9: # Tailwind CSS Advanced Layout Techniques
 10: 
 11: This internal guide supplements [Patterns](../tailwind-patterns/GUIDE.md) and [v4 Expert](../tailwind-v4-expert/GUIDE.md). Follow the [master router](../../SKILL.md), installed Tailwind v4 minor, existing semantic tokens and project accessibility requirements. The colors and dimensions in the examples are illustrative; map them to project tokens, including `bg-brand-500` only where defined. See the shared [implementation playbook](../tailwind-design-system/resources/implementation-playbook.md) for design-system integration.
 12: 
 13: ## CSS Grid Mastery
 14: 
 15: ### Complex Grid Layouts
 16: 
 17: ```html
 18: <!-- Holy Grail Layout -->
 19: <div class="grid min-h-screen grid-rows-[auto_1fr_auto]">
 20:   <header class="bg-white shadow">Header</header>
 21:   <div class="grid grid-cols-[250px_1fr_300px]">
 22:     <aside class="bg-gray-50 p-4">Sidebar</aside>
 23:     <main class="p-6">Main Content</main>
 24:     <aside class="bg-gray-50 p-4">Right Sidebar</aside>
 25:   </div>
 26:   <footer class="bg-gray-800 text-white">Footer</footer>
 27: </div>
 28: 
 29: <!-- Responsive Holy Grail -->
 30: <div class="grid min-h-screen grid-rows-[auto_1fr_auto]">
 31:   <header>Header</header>
 32:   <div class="grid grid-cols-1 md:grid-cols-[250px_1fr] lg:grid-cols-[250px_1fr_300px]">
 33:     <aside class="order-2 md:order-1">Sidebar</aside>
 34:     <main class="order-1 md:order-2">Main</main>
 35:     <aside class="order-3 hidden lg:block">Right</aside>
 36:   </div>
 37:   <footer>Footer</footer>
 38: </div>
 39: ```
 40: 
 41: Keep DOM, keyboard focus and reading order meaningful at every breakpoint. The responsive ordering example above is illustrative; avoid visual reordering that creates a conflicting logical sequence.
 42: 
 43: ### Grid Template Areas
 44: 
 45: ```css
 46: @utility grid-areas-dashboard {
 47:   grid-template-areas:
 48:     "header header header"
 49:     "nav main aside"
 50:     "nav footer footer";
 51: }
 52: 
 53: @utility area-header { grid-area: header; }
 54: @utility area-nav { grid-area: nav; }
 55: @utility area-main { grid-area: main; }
 56: @utility area-aside { grid-area: aside; }
 57: @utility area-footer { grid-area: footer; }
 58: ```
 59: 
 60: ```html
 61: <div class="grid grid-areas-dashboard grid-cols-[200px_1fr_250px] grid-rows-[60px_1fr_40px] min-h-screen">
 62:   <header class="area-header bg-white shadow">Header</header>
 63:   <nav class="area-nav bg-gray-100">Navigation</nav>
 64:   <main class="area-main p-6">Main Content</main>
 65:   <aside class="area-aside bg-gray-50 p-4">Sidebar</aside>
 66:   <footer class="area-footer bg-gray-800 text-white">Footer</footer>
 67: </div>
 68: ```
 69: 
 70: ### Auto-Fill and Auto-Fit Grids
 71: 
 72: ```html
 73: <!-- Auto-fill: Creates as many tracks as fit, even empty ones -->
 74: <div class="grid grid-cols-[repeat(auto-fill,minmax(250px,1fr))] gap-6">
 75:   <div class="bg-white rounded-lg shadow p-4">Card 1</div>
 76:   <div class="bg-white rounded-lg shadow p-4">Card 2</div>
 77:   <div class="bg-white rounded-lg shadow p-4">Card 3</div>
 78: </div>
 79: 
 80: <!-- Auto-fit: Collapses empty tracks -->
 81: <div class="grid grid-cols-[repeat(auto-fit,minmax(250px,1fr))] gap-6">
 82:   <!-- Cards stretch to fill available space -->
 83: </div>
 84: 
 85: <!-- With arbitrary values -->
 86: <div class="grid grid-cols-[repeat(auto-fill,minmax(min(100%,300px),1fr))] gap-4">
 87:   <!-- Handles edge case where container is smaller than minmax min -->
 88: </div>
 89: ```
 90: 
 91: ### Subgrid
 92: 
 93: Use native `grid-cols-subgrid` and `grid-rows-subgrid` in Tailwind v4.
 94: 
 95: ```html
 96: <div class="grid grid-cols-4 gap-4">
 97:   <!-- Span 2 columns but align children to parent grid -->
 98:   <div class="col-span-2 grid grid-cols-subgrid gap-4">
 99:     <div>Aligned to parent column 1</div>
100:     <div>Aligned to parent column 2</div>
101:   </div>
102: </div>
103: ```
104: 
105: ## Advanced Flexbox Patterns
106: 
107: ### Space Distribution
108: 
109: ```html
110: <!-- Equal spacing with first/last at edges -->
111: <div class="flex justify-between">
112:   <div>First</div>
113:   <div>Second</div>
114:   <div>Third</div>
115: </div>
116: 
117: <!-- Equal spacing everywhere including edges -->
118: <div class="flex justify-around">
119:   <div>Item</div>
120:   <div>Item</div>
121:   <div>Item</div>
122: </div>
123: 
124: <!-- Double space between items vs edges -->
125: <div class="flex justify-evenly">
126:   <div>Item</div>
127:   <div>Item</div>
128:   <div>Item</div>
129: </div>
130: ```
131: 
132: ### Flexible Item Sizing
133: 
134: ```html
135: <!-- Items share space equally -->
136: <div class="flex">
137:   <div class="flex-1">1/3</div>
138:   <div class="flex-1">1/3</div>
139:   <div class="flex-1">1/3</div>
140: </div>
141: 
142: <!-- First item takes 2x space -->
143: <div class="flex">
144:   <div class="flex-[2]">2/4</div>
145:   <div class="flex-1">1/4</div>
146:   <div class="flex-1">1/4</div>
147: </div>
148: 
149: <!-- Fixed + flexible -->
150: <div class="flex">
151:   <div class="w-64 shrink-0">Fixed 256px</div>
152:   <div class="flex-1 min-w-0">Flexible (can shrink)</div>
153: </div>
154: 
155: <!-- Prevent shrinking with text overflow -->
156: <div class="flex min-w-0">
157:   <div class="shrink-0">Icon</div>
158:   <div class="min-w-0 truncate">Very long text that should truncate</div>
159: </div>
160: ```
161: 
162: ### Masonry-Like with Flexbox
163: 
164: ```html
165: <!-- Column-based masonry -->
166: <div class="flex flex-col flex-wrap h-[800px] gap-4">
167:   <div class="w-[calc(33.333%-1rem)] h-48">Item 1</div>
168:   <div class="w-[calc(33.333%-1rem)] h-64">Item 2</div>
169:   <div class="w-[calc(33.333%-1rem)] h-32">Item 3</div>
170:   <!-- Items flow vertically then wrap to next column -->
171: </div>
172: ```
173: 
174: The fixed-height flex masonry example wraps vertically before horizontally; content height and item count can produce overflow. Preserve meaningful reading order and prefer ordinary grid or a suitable masonry alternative when ordering matters.
175: 
176: ## Container Queries
177: 
178: ### Basic Container Queries
179: 
180: Container queries are built into Tailwind v4; no legacy container-queries plugin is required.
181: 
182: ```html
183: <!-- Define container -->
184: <div class="@container">
185:   <!-- Respond to container width -->
186:   <div class="flex flex-col @md:flex-row @lg:grid @lg:grid-cols-3 gap-4">
187:     <div>Item 1</div>
188:     <div>Item 2</div>
189:     <div>Item 3</div>
190:   </div>
191: </div>
192: ```
193: 
194: ### Named Containers
195: 
196: ```html
197: <!-- Multiple named containers -->
198: <div class="@container/sidebar">
199:   <nav class="@[200px]/sidebar:flex-col @[300px]/sidebar:flex-row">
200:     Navigation
201:   </nav>
202: </div>
203: 
204: <div class="@container/main">
205:   <article class="@[600px]/main:prose-lg @[900px]/main:prose-xl">
206:     Content
207:   </article>
208: </div>
209: ```
210: 
211: ### Container Query Units
212: 
213: ```html
214: <!-- Size relative to container -->
215: <div class="@container">
216:   <h1 class="text-[5cqw]">Scales with container width</h1>
217:   <p class="text-[3cqi]">Scales with container inline size</p>
218: </div>
219: ```
220: 
221: ## Position and Layering
222: 
223: ### Sticky Positioning
224: 
225: ```html
226: <!-- Sticky header -->
227: <header class="sticky top-0 z-50 bg-white/80 backdrop-blur-sm border-b">
228:   Navigation
229: </header>
230: 
231: <!-- Sticky sidebar -->
232: <aside class="sticky top-20 h-[calc(100vh-5rem)] overflow-auto">
233:   Sidebar content
234: </aside>
235: 
236: <!-- Sticky table header -->
237: <div class="overflow-auto max-h-96">
238:   <table>
239:     <thead class="sticky top-0 bg-white shadow">
240:       <tr>
241:         <th class="sticky left-0 bg-white z-10">Corner cell</th>
242:         <th>Column 2</th>
243:       </tr>
244:     </thead>
245:     <tbody>...</tbody>
246:   </table>
247: </div>
248: ```
249: 
250: ### Fixed Elements
251: 
252: ```html
253: <!-- Fixed bottom navigation (mobile) -->
254: <nav class="fixed bottom-0 inset-x-0 z-50 bg-white border-t md:hidden">
255:   <div class="flex justify-around py-2">
256:     <a href="#">Home</a>
257:     <a href="#">Search</a>
258:     <a href="#">Profile</a>
259:   </div>
260: </nav>
261: 
262: <!-- Fixed action button -->
263: <button class="fixed bottom-6 right-6 z-40 rounded-full bg-brand-500 p-4 shadow-lg">
264:   <PlusIcon />
265: </button>
266: ```
267: 
268: ### Z-Index Management
269: 
270: ```css
271: @theme {
272:   --z-dropdown: 100;
273:   --z-sticky: 200;
274:   --z-fixed: 300;
275:   --z-modal-backdrop: 400;
276:   --z-modal: 500;
277:   --z-popover: 600;
278:   --z-tooltip: 700;
279:   --z-toast: 800;
280: }
281: 
282: @utility z-dropdown { z-index: var(--z-dropdown); }
283: @utility z-sticky { z-index: var(--z-sticky); }
284: @utility z-fixed { z-index: var(--z-fixed); }
285: @utility z-modal-backdrop { z-index: var(--z-modal-backdrop); }
286: @utility z-modal { z-index: var(--z-modal); }
287: @utility z-popover { z-index: var(--z-popover); }
288: @utility z-tooltip { z-index: var(--z-tooltip); }
289: @utility z-toast { z-index: var(--z-toast); }
290: ```
291: 
292: ## Overflow and Scrolling
293: 
294: ### Custom Scrollbars
295: 
296: Prefer native scrollbar utilities where supported by the installed version. If custom utilities are needed, use a distinct name to avoid collisions. Do not hide scrollbars without maintaining discoverable scrolling and keyboard access. Use semantic colors for custom scrollbar styling.
297: 
298: ```css
299: @utility layout-scrollbar-thin {
300:   scrollbar-width: thin;
301: }
302: 
303: @utility layout-scrollbar-none {
304:   scrollbar-width: none;
305:   -ms-overflow-style: none;
306:   &::-webkit-scrollbar { display: none; }
307: }
308: 
309: /* Custom scrollbar styling */
310: @utility scrollbar-custom {
311:   scrollbar-color: oklch(0.7 0 0) oklch(0.95 0 0);
312:   &::-webkit-scrollbar { width: 8px; height: 8px; }
313:   &::-webkit-scrollbar-track { background: oklch(0.95 0 0); border-radius: 4px; }
314:   &::-webkit-scrollbar-thumb { background: oklch(0.7 0 0); border-radius: 4px; }
315:   &::-webkit-scrollbar-thumb:hover { background: oklch(0.5 0 0); }
316: }
317: ```
318: 
319: ### Scroll Snap
320: 
321: Use proximity snapping or disable mandatory snapping where content may exceed the viewport; verify keyboard scrolling and access to every item. Avoid trapping content in fixed-height sections.
322: 
323: ```html
324: <!-- Horizontal carousel -->
325: <div class="flex snap-x snap-mandatory overflow-x-auto gap-4 pb-4">
326:   <div class="snap-start shrink-0 w-80">Card 1</div>
327:   <div class="snap-start shrink-0 w-80">Card 2</div>
328:   <div class="snap-start shrink-0 w-80">Card 3</div>
329: </div>
330: 
331: <!-- Full-page sections -->
332: <div class="h-screen snap-y snap-mandatory overflow-y-auto">
333:   <section class="h-screen snap-start">Section 1</section>
334:   <section class="h-screen snap-start">Section 2</section>
335:   <section class="h-screen snap-start">Section 3</section>
336: </div>
337: 
338: <!-- Snap with padding -->
339: <div class="snap-x scroll-pl-6 overflow-x-auto">
340:   <div class="snap-start">...</div>
341: </div>
342: ```
343: 
344: ### Scroll Margin for Anchors
345: 
346: ```html
347: <!-- Offset for fixed header -->
348: <section id="about" class="scroll-mt-20">
349:   <!-- Content appears below fixed header when linked -->
350: </section>
351: ```
352: 
353: ## Aspect Ratio and Object Fit
354: 
355: ### Responsive Aspect Ratios
356: 
357: ```html
358: <!-- Fixed aspect ratio container -->
359: <div class="aspect-video bg-gray-100">
360:   <video class="h-full w-full object-cover">...</video>
361: </div>
362: 
363: <div class="aspect-square rounded-full overflow-hidden">
364:   <img src="avatar.jpg" class="h-full w-full object-cover" />
365: </div>
366: 
367: <!-- Custom aspect ratio -->
368: <div class="aspect-[4/3]">4:3 content</div>
369: <div class="aspect-[21/9]">Ultra-wide content</div>
370: ```
371: 
372: ### Object Positioning
373: 
374: ```html
375: <!-- Focus on specific part of image -->
376: <div class="h-64 overflow-hidden">
377:   <img
378:     src="portrait.jpg"
379:     class="h-full w-full object-cover object-top"
380:   />
381: </div>
382: 
383: <!-- Arbitrary object position -->
384: <img class="object-cover object-[25%_75%]" src="..." />
385: ```
386: 
387: ## Advanced Spacing
388: 
389: ### Logical Properties
390: 
391: Check installed v4 minor support for block-direction utilities; use arbitrary CSS properties such as `[padding-block-start:1rem]` where unavailable.
392: 
393: ```html
394: <!-- Works for LTR and RTL -->
395: <div class="ps-4 pe-6 ms-auto">
396:   Padding and margin that respect text direction
397: </div>
398: 
399: <!-- Block direction (vertical in horizontal writing modes) -->
400: <div class="pbs-4 pbe-6 mbs-auto">
401:   Block-direction spacing
402: </div>
403: ```
404: 
405: ### Space Between with Dividers
406: 
407: ```html
408: <!-- Dividers between items -->
409: <ul class="divide-y divide-gray-200">
410:   <li class="py-4">Item 1</li>
411:   <li class="py-4">Item 2</li>
412:   <li class="py-4">Item 3</li>
413: </ul>
414: 
415: <!-- Horizontal dividers -->
416: <div class="flex divide-x divide-gray-200">
417:   <div class="px-4">Section 1</div>
418:   <div class="px-4">Section 2</div>
419:   <div class="px-4">Section 3</div>
420: </div>
421: ```
422: 
423: ### Negative Margins for Bleeds
424: 
425: ```html
426: <!-- Full-bleed image in padded container -->
427: <article class="px-6">
428:   <p>Padded content</p>
429:   <img src="hero.jpg" class="-mx-6 w-[calc(100%+3rem)]" />
430:   <p>More padded content</p>
431: </article>
432: 
433: <!-- Pull quote that breaks out -->
434: <div class="max-w-prose mx-auto px-4">
435:   <p>Normal content...</p>
436:   <blockquote class="-mx-8 md:-mx-16 px-8 md:px-16 py-8 bg-gray-100">
437:     Featured quote that extends beyond content width
438:   </blockquote>
439: </div>
440: ```
441: 
442: ## Multi-Column Layout
443: 
444: ### Text Columns
445: 
446: ```html
447: <!-- Responsive columns -->
448: <div class="columns-1 sm:columns-2 lg:columns-3 gap-8">
449:   <p>Content flows across columns...</p>
450: </div>
451: 
452: <!-- Fixed-width columns -->
453: <div class="columns-[300px] gap-6">
454:   <p>Creates as many 300px columns as fit</p>
455: </div>
456: 
457: <!-- Prevent breaks inside elements -->
458: <div class="columns-2">
459:   <div class="break-inside-avoid mb-4">
460:     Card that stays together
461:   </div>
462: </div>
463: ```
464: 
465: ## Responsive Patterns
466: 
467: ### Container Queries + Media Queries
468: 
469: ```html
470: <div class="@container">
471:   <div class="
472:     @md:flex @md:gap-4
473:     lg:grid lg:grid-cols-2
474:   ">
475:     Content
476:   </div>
477: </div>
478: ```
479: 
480: ### Breakpoint-Based Visibility
481: 
482: ```html
483: <!-- Show different content per breakpoint -->
484: <nav>
485:   <!-- Mobile menu button -->
486:   <button class="md:hidden">Menu</button>
487: 
488:   <!-- Desktop navigation -->
489:   <ul class="hidden md:flex gap-4">
490:     <li>Home</li>
491:     <li>About</li>
492:     <li>Contact</li>
493:   </ul>
494: </nav>
495: ```
496: 
497: ### Fluid Sizing with Clamp
498: 
499: ```html
500: <!-- Fluid padding -->
501: <section class="py-[clamp(2rem,5vw,6rem)] px-[clamp(1rem,3vw,4rem)]">
502:   Content with responsive padding
503: </section>
504: 
505: <!-- Fluid max-width -->
506: <div class="mx-auto w-full max-w-[clamp(300px,90vw,1200px)]">
507:   Responsive container
508: </div>
509: ```
510: 
511: ## Print Styles
512: 
513: ```html
514: <!-- Hide elements when printing -->
515: <nav class="print:hidden">Navigation</nav>
516: 
517: <!-- Show only when printing -->
518: <div class="hidden print:block">Print-only content</div>
519: 
520: <!-- Print-specific styles -->
521: <article class="print:text-black print:bg-white">
522:   <h1 class="text-2xl print:text-xl">Heading</h1>
523:   <a href="..." class="text-blue-500 print:text-black print:underline">
524:     Link (shows as text when printed)
525:   </a>
526: </article>
527: 
528: <!-- Prevent page breaks -->
529: <div class="print:break-inside-avoid">
530:   Keep this content together on one page
531: </div>
532: 
533: <!-- Force page break -->
534: <div class="print:break-before-page">
535:   Start on new page
536: </div>
537: ```
538: 
539: ## Best Practices
540: 
541: ### 1. Use Modern Layout Methods
542: 
543: ```html
544: <!-- Prefer Grid for 2D layouts -->
545: <div class="grid grid-cols-3 gap-4">
546: 
547: <!-- Prefer Flexbox for 1D layouts -->
548: <div class="flex items-center gap-2">
549: ```
550: 
551: ### 2. Handle Edge Cases
552: 
553: ```html
554: <!-- Prevent flex item from overflowing -->
555: <div class="flex min-w-0">
556:   <div class="min-w-0 truncate">Long text</div>
557: </div>
558: 
559: <!-- Prevent grid blowout -->
560: <div class="grid grid-cols-1 min-w-0">
561:   <div class="overflow-hidden">Content that might overflow</div>
562: </div>
563: ```
564: 
565: ### 3. Use Semantic Sizing
566: 
567: ```html
568: <!-- Prefer max-w-prose for reading content -->
569: <article class="max-w-prose mx-auto">
570: 
571: <!-- Use container for page sections -->
572: <div class="container mx-auto px-4">
573: ```
574: 
575: ### 4. Test All Breakpoints
576: 
577: Create systematic tests for all responsive layouts to ensure they work at every breakpoint. Compile the examples using the project’s pinned Tailwind version and test narrow containers, keyboard order, RTL, zoom, scroll access and print output as applicable.
````

## File: tailwind/guides/tailwind-design-system/resources/implementation-playbook.md
````markdown
  1: # Tailwind Design System Implementation Playbook
  2: 
  3: This file contains detailed patterns, checklists, and code samples referenced by the skill.
  4: 
  5: # Tailwind Design System
  6: 
  7: Build production-ready design systems with Tailwind CSS, including design tokens, component variants, responsive patterns, and accessibility.
  8: 
  9: ## When to Use This Skill
 10: 
 11: - Creating a component library with Tailwind
 12: - Implementing design tokens and theming
 13: - Building responsive and accessible components
 14: - Standardizing UI patterns across a codebase
 15: - Migrating to or extending Tailwind CSS
 16: - Setting up dark mode and color schemes
 17: 
 18: ## Core Concepts
 19: 
 20: ### 1. Design Token Hierarchy
 21: 
 22: ```
 23: Brand Tokens (abstract)
 24:     └── Semantic Tokens (purpose)
 25:         └── Component Tokens (specific)
 26: 
 27: Example:
 28:     blue-500 → primary → button-bg
 29: ```
 30: 
 31: ### 2. Component Architecture
 32: 
 33: ```
 34: Base styles → Variants → Sizes → States → Overrides
 35: ```
 36: 
 37: ## Quick Start
 38: 
 39: ```typescript
 40: // tailwind.config.ts
 41: import type { Config } from 'tailwindcss'
 42: 
 43: const config: Config = {
 44:   content: ['./src/**/*.{js,ts,jsx,tsx,mdx}'],
 45:   darkMode: 'class',
 46:   theme: {
 47:     extend: {
 48:       colors: {
 49:         // Semantic color tokens
 50:         primary: {
 51:           DEFAULT: 'hsl(var(--primary))',
 52:           foreground: 'hsl(var(--primary-foreground))',
 53:         },
 54:         secondary: {
 55:           DEFAULT: 'hsl(var(--secondary))',
 56:           foreground: 'hsl(var(--secondary-foreground))',
 57:         },
 58:         destructive: {
 59:           DEFAULT: 'hsl(var(--destructive))',
 60:           foreground: 'hsl(var(--destructive-foreground))',
 61:         },
 62:         muted: {
 63:           DEFAULT: 'hsl(var(--muted))',
 64:           foreground: 'hsl(var(--muted-foreground))',
 65:         },
 66:         accent: {
 67:           DEFAULT: 'hsl(var(--accent))',
 68:           foreground: 'hsl(var(--accent-foreground))',
 69:         },
 70:         background: 'hsl(var(--background))',
 71:         foreground: 'hsl(var(--foreground))',
 72:         border: 'hsl(var(--border))',
 73:         ring: 'hsl(var(--ring))',
 74:       },
 75:       borderRadius: {
 76:         lg: 'var(--radius)',
 77:         md: 'calc(var(--radius) - 2px)',
 78:         sm: 'calc(var(--radius) - 4px)',
 79:       },
 80:     },
 81:   },
 82:   plugins: [require('tailwindcss-animate')],
 83: }
 84: 
 85: export default config
 86: ```
 87: 
 88: ```css
 89: /* globals.css */
 90: @tailwind base;
 91: @tailwind components;
 92: @tailwind utilities;
 93: 
 94: @layer base {
 95:   :root {
 96:     --background: 0 0% 100%;
 97:     --foreground: 222.2 84% 4.9%;
 98:     --primary: 222.2 47.4% 11.2%;
 99:     --primary-foreground: 210 40% 98%;
100:     --secondary: 210 40% 96.1%;
101:     --secondary-foreground: 222.2 47.4% 11.2%;
102:     --muted: 210 40% 96.1%;
103:     --muted-foreground: 215.4 16.3% 46.9%;
104:     --accent: 210 40% 96.1%;
105:     --accent-foreground: 222.2 47.4% 11.2%;
106:     --destructive: 0 84.2% 60.2%;
107:     --destructive-foreground: 210 40% 98%;
108:     --border: 214.3 31.8% 91.4%;
109:     --ring: 222.2 84% 4.9%;
110:     --radius: 0.5rem;
111:   }
112: 
113:   .dark {
114:     --background: 222.2 84% 4.9%;
115:     --foreground: 210 40% 98%;
116:     --primary: 210 40% 98%;
117:     --primary-foreground: 222.2 47.4% 11.2%;
118:     --secondary: 217.2 32.6% 17.5%;
119:     --secondary-foreground: 210 40% 98%;
120:     --muted: 217.2 32.6% 17.5%;
121:     --muted-foreground: 215 20.2% 65.1%;
122:     --accent: 217.2 32.6% 17.5%;
123:     --accent-foreground: 210 40% 98%;
124:     --destructive: 0 62.8% 30.6%;
125:     --destructive-foreground: 210 40% 98%;
126:     --border: 217.2 32.6% 17.5%;
127:     --ring: 212.7 26.8% 83.9%;
128:   }
129: }
130: ```
131: 
132: ## Patterns
133: 
134: ### Pattern 1: CVA (Class Variance Authority) Components
135: 
136: ```typescript
137: // components/ui/button.tsx
138: import { cva, type VariantProps } from 'class-variance-authority'
139: import { forwardRef } from 'react'
140: import { cn } from '@/lib/utils'
141: 
142: const buttonVariants = cva(
143:   // Base styles
144:   'inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium ring-offset-background transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50',
145:   {
146:     variants: {
147:       variant: {
148:         default: 'bg-primary text-primary-foreground hover:bg-primary/90',
149:         destructive: 'bg-destructive text-destructive-foreground hover:bg-destructive/90',
150:         outline: 'border border-input bg-background hover:bg-accent hover:text-accent-foreground',
151:         secondary: 'bg-secondary text-secondary-foreground hover:bg-secondary/80',
152:         ghost: 'hover:bg-accent hover:text-accent-foreground',
153:         link: 'text-primary underline-offset-4 hover:underline',
154:       },
155:       size: {
156:         default: 'h-10 px-4 py-2',
157:         sm: 'h-9 rounded-md px-3',
158:         lg: 'h-11 rounded-md px-8',
159:         icon: 'h-10 w-10',
160:       },
161:     },
162:     defaultVariants: {
163:       variant: 'default',
164:       size: 'default',
165:     },
166:   }
167: )
168: 
169: export interface ButtonProps
170:   extends React.ButtonHTMLAttributes<HTMLButtonElement>,
171:     VariantProps<typeof buttonVariants> {
172:   asChild?: boolean
173: }
174: 
175: const Button = forwardRef<HTMLButtonElement, ButtonProps>(
176:   ({ className, variant, size, asChild = false, ...props }, ref) => {
177:     const Comp = asChild ? Slot : 'button'
178:     return (
179:       <Comp
180:         className={cn(buttonVariants({ variant, size, className }))}
181:         ref={ref}
182:         {...props}
183:       />
184:     )
185:   }
186: )
187: Button.displayName = 'Button'
188: 
189: export { Button, buttonVariants }
190: 
191: // Usage
192: <Button variant="destructive" size="lg">Delete</Button>
193: <Button variant="outline">Cancel</Button>
194: <Button asChild><Link href="/home">Home</Link></Button>
195: ```
196: 
197: ### Pattern 2: Compound Components
198: 
199: ```typescript
200: // components/ui/card.tsx
201: import { cn } from '@/lib/utils'
202: import { forwardRef } from 'react'
203: 
204: const Card = forwardRef<HTMLDivElement, React.HTMLAttributes<HTMLDivElement>>(
205:   ({ className, ...props }, ref) => (
206:     <div
207:       ref={ref}
208:       className={cn(
209:         'rounded-lg border bg-card text-card-foreground shadow-sm',
210:         className
211:       )}
212:       {...props}
213:     />
214:   )
215: )
216: Card.displayName = 'Card'
217: 
218: const CardHeader = forwardRef<HTMLDivElement, React.HTMLAttributes<HTMLDivElement>>(
219:   ({ className, ...props }, ref) => (
220:     <div
221:       ref={ref}
222:       className={cn('flex flex-col space-y-1.5 p-6', className)}
223:       {...props}
224:     />
225:   )
226: )
227: CardHeader.displayName = 'CardHeader'
228: 
229: const CardTitle = forwardRef<HTMLHeadingElement, React.HTMLAttributes<HTMLHeadingElement>>(
230:   ({ className, ...props }, ref) => (
231:     <h3
232:       ref={ref}
233:       className={cn('text-2xl font-semibold leading-none tracking-tight', className)}
234:       {...props}
235:     />
236:   )
237: )
238: CardTitle.displayName = 'CardTitle'
239: 
240: const CardDescription = forwardRef<HTMLParagraphElement, React.HTMLAttributes<HTMLParagraphElement>>(
241:   ({ className, ...props }, ref) => (
242:     <p
243:       ref={ref}
244:       className={cn('text-sm text-muted-foreground', className)}
245:       {...props}
246:     />
247:   )
248: )
249: CardDescription.displayName = 'CardDescription'
250: 
251: const CardContent = forwardRef<HTMLDivElement, React.HTMLAttributes<HTMLDivElement>>(
252:   ({ className, ...props }, ref) => (
253:     <div ref={ref} className={cn('p-6 pt-0', className)} {...props} />
254:   )
255: )
256: CardContent.displayName = 'CardContent'
257: 
258: const CardFooter = forwardRef<HTMLDivElement, React.HTMLAttributes<HTMLDivElement>>(
259:   ({ className, ...props }, ref) => (
260:     <div
261:       ref={ref}
262:       className={cn('flex items-center p-6 pt-0', className)}
263:       {...props}
264:     />
265:   )
266: )
267: CardFooter.displayName = 'CardFooter'
268: 
269: export { Card, CardHeader, CardTitle, CardDescription, CardContent, CardFooter }
270: 
271: // Usage
272: <Card>
273:   <CardHeader>
274:     <CardTitle>Account</CardTitle>
275:     <CardDescription>Manage your account settings</CardDescription>
276:   </CardHeader>
277:   <CardContent>
278:     <form>...</form>
279:   </CardContent>
280:   <CardFooter>
281:     <Button>Save</Button>
282:   </CardFooter>
283: </Card>
284: ```
285: 
286: ### Pattern 3: Form Components
287: 
288: ```typescript
289: // components/ui/input.tsx
290: import { forwardRef } from 'react'
291: import { cn } from '@/lib/utils'
292: 
293: export interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
294:   error?: string
295: }
296: 
297: const Input = forwardRef<HTMLInputElement, InputProps>(
298:   ({ className, type, error, ...props }, ref) => {
299:     return (
300:       <div className="relative">
301:         <input
302:           type={type}
303:           className={cn(
304:             'flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50',
305:             error && 'border-destructive focus-visible:ring-destructive',
306:             className
307:           )}
308:           ref={ref}
309:           aria-invalid={!!error}
310:           aria-describedby={error ? `${props.id}-error` : undefined}
311:           {...props}
312:         />
313:         {error && (
314:           <p
315:             id={`${props.id}-error`}
316:             className="mt-1 text-sm text-destructive"
317:             role="alert"
318:           >
319:             {error}
320:           </p>
321:         )}
322:       </div>
323:     )
324:   }
325: )
326: Input.displayName = 'Input'
327: 
328: // components/ui/label.tsx
329: import { cva, type VariantProps } from 'class-variance-authority'
330: 
331: const labelVariants = cva(
332:   'text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70'
333: )
334: 
335: const Label = forwardRef<HTMLLabelElement, React.LabelHTMLAttributes<HTMLLabelElement>>(
336:   ({ className, ...props }, ref) => (
337:     <label ref={ref} className={cn(labelVariants(), className)} {...props} />
338:   )
339: )
340: Label.displayName = 'Label'
341: 
342: // Usage with React Hook Form
343: import { useForm } from 'react-hook-form'
344: import { zodResolver } from '@hookform/resolvers/zod'
345: import * as z from 'zod'
346: 
347: const schema = z.object({
348:   email: z.string().email('Invalid email address'),
349:   password: z.string().min(8, 'Password must be at least 8 characters'),
350: })
351: 
352: function LoginForm() {
353:   const { register, handleSubmit, formState: { errors } } = useForm({
354:     resolver: zodResolver(schema),
355:   })
356: 
357:   return (
358:     <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
359:       <div className="space-y-2">
360:         <Label htmlFor="email">Email</Label>
361:         <Input
362:           id="email"
363:           type="email"
364:           {...register('email')}
365:           error={errors.email?.message}
366:         />
367:       </div>
368:       <div className="space-y-2">
369:         <Label htmlFor="password">Password</Label>
370:         <Input
371:           id="password"
372:           type="password"
373:           {...register('password')}
374:           error={errors.password?.message}
375:         />
376:       </div>
377:       <Button type="submit" className="w-full">Sign In</Button>
378:     </form>
379:   )
380: }
381: ```
382: 
383: ### Pattern 4: Responsive Grid System
384: 
385: ```typescript
386: // components/ui/grid.tsx
387: import { cn } from '@/lib/utils'
388: import { cva, type VariantProps } from 'class-variance-authority'
389: 
390: const gridVariants = cva('grid', {
391:   variants: {
392:     cols: {
393:       1: 'grid-cols-1',
394:       2: 'grid-cols-1 sm:grid-cols-2',
395:       3: 'grid-cols-1 sm:grid-cols-2 lg:grid-cols-3',
396:       4: 'grid-cols-1 sm:grid-cols-2 lg:grid-cols-4',
397:       5: 'grid-cols-2 sm:grid-cols-3 lg:grid-cols-5',
398:       6: 'grid-cols-2 sm:grid-cols-3 lg:grid-cols-6',
399:     },
400:     gap: {
401:       none: 'gap-0',
402:       sm: 'gap-2',
403:       md: 'gap-4',
404:       lg: 'gap-6',
405:       xl: 'gap-8',
406:     },
407:   },
408:   defaultVariants: {
409:     cols: 3,
410:     gap: 'md',
411:   },
412: })
413: 
414: interface GridProps
415:   extends React.HTMLAttributes<HTMLDivElement>,
416:     VariantProps<typeof gridVariants> {}
417: 
418: export function Grid({ className, cols, gap, ...props }: GridProps) {
419:   return (
420:     <div className={cn(gridVariants({ cols, gap, className }))} {...props} />
421:   )
422: }
423: 
424: // Container component
425: const containerVariants = cva('mx-auto w-full px-4 sm:px-6 lg:px-8', {
426:   variants: {
427:     size: {
428:       sm: 'max-w-screen-sm',
429:       md: 'max-w-screen-md',
430:       lg: 'max-w-screen-lg',
431:       xl: 'max-w-screen-xl',
432:       '2xl': 'max-w-screen-2xl',
433:       full: 'max-w-full',
434:     },
435:   },
436:   defaultVariants: {
437:     size: 'xl',
438:   },
439: })
440: 
441: interface ContainerProps
442:   extends React.HTMLAttributes<HTMLDivElement>,
443:     VariantProps<typeof containerVariants> {}
444: 
445: export function Container({ className, size, ...props }: ContainerProps) {
446:   return (
447:     <div className={cn(containerVariants({ size, className }))} {...props} />
448:   )
449: }
450: 
451: // Usage
452: <Container>
453:   <Grid cols={4} gap="lg">
454:     {products.map((product) => (
455:       <ProductCard key={product.id} product={product} />
456:     ))}
457:   </Grid>
458: </Container>
459: ```
460: 
461: ### Pattern 5: Animation Utilities
462: 
463: ```typescript
464: // lib/animations.ts - Tailwind CSS Animate utilities
465: import { cn } from './utils'
466: 
467: export const fadeIn = 'animate-in fade-in duration-300'
468: export const fadeOut = 'animate-out fade-out duration-300'
469: export const slideInFromTop = 'animate-in slide-in-from-top duration-300'
470: export const slideInFromBottom = 'animate-in slide-in-from-bottom duration-300'
471: export const slideInFromLeft = 'animate-in slide-in-from-left duration-300'
472: export const slideInFromRight = 'animate-in slide-in-from-right duration-300'
473: export const zoomIn = 'animate-in zoom-in-95 duration-300'
474: export const zoomOut = 'animate-out zoom-out-95 duration-300'
475: 
476: // Compound animations
477: export const modalEnter = cn(fadeIn, zoomIn, 'duration-200')
478: export const modalExit = cn(fadeOut, zoomOut, 'duration-200')
479: export const dropdownEnter = cn(fadeIn, slideInFromTop, 'duration-150')
480: export const dropdownExit = cn(fadeOut, 'slide-out-to-top', 'duration-150')
481: 
482: // components/ui/dialog.tsx
483: import * as DialogPrimitive from '@radix-ui/react-dialog'
484: 
485: const DialogOverlay = forwardRef<
486:   React.ElementRef<typeof DialogPrimitive.Overlay>,
487:   React.ComponentPropsWithoutRef<typeof DialogPrimitive.Overlay>
488: >(({ className, ...props }, ref) => (
489:   <DialogPrimitive.Overlay
490:     ref={ref}
491:     className={cn(
492:       'fixed inset-0 z-50 bg-black/80',
493:       'data-[state=open]:animate-in data-[state=closed]:animate-out',
494:       'data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
495:       className
496:     )}
497:     {...props}
498:   />
499: ))
500: 
501: const DialogContent = forwardRef<
502:   React.ElementRef<typeof DialogPrimitive.Content>,
503:   React.ComponentPropsWithoutRef<typeof DialogPrimitive.Content>
504: >(({ className, children, ...props }, ref) => (
505:   <DialogPortal>
506:     <DialogOverlay />
507:     <DialogPrimitive.Content
508:       ref={ref}
509:       className={cn(
510:         'fixed left-[50%] top-[50%] z-50 grid w-full max-w-lg translate-x-[-50%] translate-y-[-50%] gap-4 border bg-background p-6 shadow-lg',
511:         'data-[state=open]:animate-in data-[state=closed]:animate-out',
512:         'data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0',
513:         'data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95',
514:         'data-[state=closed]:slide-out-to-left-1/2 data-[state=closed]:slide-out-to-top-[48%]',
515:         'data-[state=open]:slide-in-from-left-1/2 data-[state=open]:slide-in-from-top-[48%]',
516:         'sm:rounded-lg',
517:         className
518:       )}
519:       {...props}
520:     >
521:       {children}
522:     </DialogPrimitive.Content>
523:   </DialogPortal>
524: ))
525: ```
526: 
527: ### Pattern 6: Dark Mode Implementation
528: 
529: ```typescript
530: // providers/ThemeProvider.tsx
531: 'use client'
532: 
533: import { createContext, useContext, useEffect, useState } from 'react'
534: 
535: type Theme = 'dark' | 'light' | 'system'
536: 
537: interface ThemeProviderProps {
538:   children: React.ReactNode
539:   defaultTheme?: Theme
540:   storageKey?: string
541: }
542: 
543: interface ThemeContextType {
544:   theme: Theme
545:   setTheme: (theme: Theme) => void
546:   resolvedTheme: 'dark' | 'light'
547: }
548: 
549: const ThemeContext = createContext<ThemeContextType | undefined>(undefined)
550: 
551: export function ThemeProvider({
552:   children,
553:   defaultTheme = 'system',
554:   storageKey = 'theme',
555: }: ThemeProviderProps) {
556:   const [theme, setTheme] = useState<Theme>(defaultTheme)
557:   const [resolvedTheme, setResolvedTheme] = useState<'dark' | 'light'>('light')
558: 
559:   useEffect(() => {
560:     const stored = localStorage.getItem(storageKey) as Theme | null
561:     if (stored) setTheme(stored)
562:   }, [storageKey])
563: 
564:   useEffect(() => {
565:     const root = window.document.documentElement
566:     root.classList.remove('light', 'dark')
567: 
568:     let resolved: 'dark' | 'light'
569: 
570:     if (theme === 'system') {
571:       resolved = window.matchMedia('(prefers-color-scheme: dark)').matches
572:         ? 'dark'
573:         : 'light'
574:     } else {
575:       resolved = theme
576:     }
577: 
578:     root.classList.add(resolved)
579:     setResolvedTheme(resolved)
580:   }, [theme])
581: 
582:   const value = {
583:     theme,
584:     setTheme: (newTheme: Theme) => {
585:       localStorage.setItem(storageKey, newTheme)
586:       setTheme(newTheme)
587:     },
588:     resolvedTheme,
589:   }
590: 
591:   return (
592:     <ThemeContext.Provider value={value}>{children}</ThemeContext.Provider>
593:   )
594: }
595: 
596: export const useTheme = () => {
597:   const context = useContext(ThemeContext)
598:   if (!context) throw new Error('useTheme must be used within ThemeProvider')
599:   return context
600: }
601: 
602: // components/ThemeToggle.tsx
603: import { Moon, Sun } from 'lucide-react'
604: import { useTheme } from '@/providers/ThemeProvider'
605: 
606: export function ThemeToggle() {
607:   const { resolvedTheme, setTheme } = useTheme()
608: 
609:   return (
610:     <Button
611:       variant="ghost"
612:       size="icon"
613:       onClick={() => setTheme(resolvedTheme === 'dark' ? 'light' : 'dark')}
614:     >
615:       <Sun className="h-5 w-5 rotate-0 scale-100 transition-all dark:-rotate-90 dark:scale-0" />
616:       <Moon className="absolute h-5 w-5 rotate-90 scale-0 transition-all dark:rotate-0 dark:scale-100" />
617:       <span className="sr-only">Toggle theme</span>
618:     </Button>
619:   )
620: }
621: ```
622: 
623: ## Utility Functions
624: 
625: ```typescript
626: // lib/utils.ts
627: import { type ClassValue, clsx } from 'clsx'
628: import { twMerge } from 'tailwind-merge'
629: 
630: export function cn(...inputs: ClassValue[]) {
631:   return twMerge(clsx(inputs))
632: }
633: 
634: // Focus ring utility
635: export const focusRing = cn(
636:   'focus-visible:outline-none focus-visible:ring-2',
637:   'focus-visible:ring-ring focus-visible:ring-offset-2'
638: )
639: 
640: // Disabled utility
641: export const disabled = 'disabled:pointer-events-none disabled:opacity-50'
642: ```
643: 
644: ## Best Practices
645: 
646: ### Do's
647: - **Use CSS variables** - Enable runtime theming
648: - **Compose with CVA** - Type-safe variants
649: - **Use semantic colors** - `primary` not `blue-500`
650: - **Forward refs** - Enable composition
651: - **Add accessibility** - ARIA attributes, focus states
652: 
653: ### Don'ts
654: - **Don't use arbitrary values** - Extend theme instead
655: - **Don't nest @apply** - Hurts readability
656: - **Don't skip focus states** - Keyboard users need them
657: - **Don't hardcode colors** - Use semantic tokens
658: - **Don't forget dark mode** - Test both themes
659: 
660: ## Resources
661: 
662: - [Tailwind CSS Documentation](https://tailwindcss.com/docs)
663: - [CVA Documentation](https://cva.style/docs)
664: - [shadcn/ui](https://ui.shadcn.com/)
665: - [Radix Primitives](https://www.radix-ui.com/primitives)
````

## File: tailwind/guides/tailwind-design-system/GUIDE.md
````markdown
 1: ---
 2: name: "tailwind-design-system"
 3: description: "Build production-ready design systems with Tailwind CSS, including design tokens, component variants, responsive patterns, and accessibility. Use when working with tailwind design system."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Tailwind Design System
 9: 
10: Build production-ready design systems with Tailwind CSS, including design tokens, component variants, responsive patterns, and accessibility.
11: 
12: ## Use this skill when
13: 
14: - Creating a component library with Tailwind
15: - Implementing design tokens and theming
16: - Building responsive and accessible components
17: - Standardizing UI patterns across a codebase
18: - Migrating to or extending Tailwind CSS
19: - Setting up dark mode and color schemes
20: 
21: ## Do not use this skill when
22: 
23: - The task is unrelated to tailwind design system
24: - You need a different domain or tool outside this scope
25: 
26: ## Instructions
27: 
28: - Clarify goals, constraints, and required inputs.
29: - Apply relevant best practices and validate outcomes.
30: - Provide actionable steps and verification.
31: - If detailed examples are required, open `resources/implementation-playbook.md`.
32: 
33: ## Resources
34: 
35: - `resources/implementation-playbook.md` for detailed patterns and examples.
36: 
37: ## Limitations
38: - Use this skill only when the task clearly matches the scope described above.
39: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
40: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: tailwind/guides/tailwind-patterns/GUIDE.md
````markdown
  1: ---
  2: name: "tailwind-patterns"
  3: description: "Tailwind CSS v4 principles. CSS-first configuration, container queries, modern patterns, design token architecture. Use when working with tailwind patterns."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # Tailwind CSS Patterns (v4 - 2025)
  9: 
 10: > Modern utility-first CSS with CSS-native configuration.
 11: 
 12: ## When to Use
 13: Use this skill when configuring Tailwind v4, using CSS-first theme and design tokens, or implementing container queries and modern Tailwind patterns.
 14: 
 15: ---
 16: 
 17: ## 1. Tailwind v4 Architecture
 18: 
 19: ### What Changed from v3
 20: 
 21: | v3 (Legacy) | v4 (Current) |
 22: |-------------|--------------|
 23: | `tailwind.config.js` | CSS-based `@theme` directive |
 24: | PostCSS plugin | Oxide engine (10x faster) |
 25: | JIT mode | Native, always-on |
 26: | Plugin system | CSS-native features |
 27: | `@apply` directive | Still works, discouraged |
 28: 
 29: ### v4 Core Concepts
 30: 
 31: | Concept | Description |
 32: |---------|-------------|
 33: | **CSS-first** | Configuration in CSS, not JavaScript |
 34: | **Oxide Engine** | Rust-based compiler, much faster |
 35: | **Native Nesting** | CSS nesting without PostCSS |
 36: | **CSS Variables** | All tokens exposed as `--*` vars |
 37: 
 38: ---
 39: 
 40: ## 2. CSS-Based Configuration
 41: 
 42: ### Theme Definition
 43: 
 44: ```
 45: @theme {
 46:   /* Colors - use semantic names */
 47:   --color-primary: oklch(0.7 0.15 250);
 48:   --color-surface: oklch(0.98 0 0);
 49:   --color-surface-dark: oklch(0.15 0 0);
 50:   
 51:   /* Spacing scale */
 52:   --spacing-xs: 0.25rem;
 53:   --spacing-sm: 0.5rem;
 54:   --spacing-md: 1rem;
 55:   --spacing-lg: 2rem;
 56:   
 57:   /* Typography */
 58:   --font-sans: 'Inter', system-ui, sans-serif;
 59:   --font-mono: 'JetBrains Mono', monospace;
 60: }
 61: ```
 62: 
 63: ### When to Extend vs Override
 64: 
 65: | Action | Use When |
 66: |--------|----------|
 67: | **Extend** | Adding new values alongside defaults |
 68: | **Override** | Replacing default scale entirely |
 69: | **Semantic tokens** | Project-specific naming (primary, surface) |
 70: 
 71: ---
 72: 
 73: ## 3. Container Queries (v4 Native)
 74: 
 75: ### Breakpoint vs Container
 76: 
 77: | Type | Responds To |
 78: |------|-------------|
 79: | **Breakpoint** (`md:`) | Viewport width |
 80: | **Container** (`@container`) | Parent element width |
 81: 
 82: ### Container Query Usage
 83: 
 84: | Pattern | Classes |
 85: |---------|---------|
 86: | Define container | `@container` on parent |
 87: | Container breakpoint | `@sm:`, `@md:`, `@lg:` on children |
 88: | Named containers | `@container/card` for specificity |
 89: 
 90: ### When to Use
 91: 
 92: | Scenario | Use |
 93: |----------|-----|
 94: | Page-level layouts | Viewport breakpoints |
 95: | Component-level responsive | Container queries |
 96: | Reusable components | Container queries (context-independent) |
 97: 
 98: ---
 99: 
100: ## 4. Responsive Design
101: 
102: ### Breakpoint System
103: 
104: | Prefix | Min Width | Target |
105: |--------|-----------|--------|
106: | (none) | 0px | Mobile-first base |
107: | `sm:` | 640px | Large phone / small tablet |
108: | `md:` | 768px | Tablet |
109: | `lg:` | 1024px | Laptop |
110: | `xl:` | 1280px | Desktop |
111: | `2xl:` | 1536px | Large desktop |
112: 
113: ### Mobile-First Principle
114: 
115: 1. Write mobile styles first (no prefix)
116: 2. Add larger screen overrides with prefixes
117: 3. Example: `w-full md:w-1/2 lg:w-1/3`
118: 
119: ---
120: 
121: ## 5. Dark Mode
122: 
123: ### Configuration Strategies
124: 
125: | Method | Behavior | Use When |
126: |--------|----------|----------|
127: | `class` | `.dark` class toggles | Manual theme switcher |
128: | `media` | Follows system preference | No user control |
129: | `selector` | Custom selector (v4) | Complex theming |
130: 
131: ### Dark Mode Pattern
132: 
133: | Element | Light | Dark |
134: |---------|-------|------|
135: | Background | `bg-white` | `dark:bg-zinc-900` |
136: | Text | `text-zinc-900` | `dark:text-zinc-100` |
137: | Borders | `border-zinc-200` | `dark:border-zinc-700` |
138: 
139: ---
140: 
141: ## 6. Modern Layout Patterns
142: 
143: ### Flexbox Patterns
144: 
145: | Pattern | Classes |
146: |---------|---------|
147: | Center (both axes) | `flex items-center justify-center` |
148: | Vertical stack | `flex flex-col gap-4` |
149: | Horizontal row | `flex gap-4` |
150: | Space between | `flex justify-between items-center` |
151: | Wrap grid | `flex flex-wrap gap-4` |
152: 
153: ### Grid Patterns
154: 
155: | Pattern | Classes |
156: |---------|---------|
157: | Auto-fit responsive | `grid grid-cols-[repeat(auto-fit,minmax(250px,1fr))]` |
158: | Asymmetric (Bento) | `grid grid-cols-3 grid-rows-2` with spans |
159: | Sidebar layout | `grid grid-cols-[auto_1fr]` |
160: 
161: > **Note:** Prefer asymmetric/Bento layouts over symmetric 3-column grids.
162: 
163: ---
164: 
165: ## 7. Modern Color System
166: 
167: ### OKLCH vs RGB/HSL
168: 
169: | Format | Advantage |
170: |--------|-----------|
171: | **OKLCH** | Perceptually uniform, better for design |
172: | **HSL** | Intuitive hue/saturation |
173: | **RGB** | Legacy compatibility |
174: 
175: ### Color Token Architecture
176: 
177: | Layer | Example | Purpose |
178: |-------|---------|---------|
179: | **Primitive** | `--blue-500` | Raw color values |
180: | **Semantic** | `--color-primary` | Purpose-based naming |
181: | **Component** | `--button-bg` | Component-specific |
182: 
183: ---
184: 
185: ## 8. Typography System
186: 
187: ### Font Stack Pattern
188: 
189: | Type | Recommended |
190: |------|-------------|
191: | Sans | `'Inter', 'SF Pro', system-ui, sans-serif` |
192: | Mono | `'JetBrains Mono', 'Fira Code', monospace` |
193: | Display | `'Outfit', 'Poppins', sans-serif` |
194: 
195: ### Type Scale
196: 
197: | Class | Size | Use |
198: |-------|------|-----|
199: | `text-xs` | 0.75rem | Labels, captions |
200: | `text-sm` | 0.875rem | Secondary text |
201: | `text-base` | 1rem | Body text |
202: | `text-lg` | 1.125rem | Lead text |
203: | `text-xl`+ | 1.25rem+ | Headings |
204: 
205: ---
206: 
207: ## 9. Animation & Transitions
208: 
209: ### Built-in Animations
210: 
211: | Class | Effect |
212: |-------|--------|
213: | `animate-spin` | Continuous rotation |
214: | `animate-ping` | Attention pulse |
215: | `animate-pulse` | Subtle opacity pulse |
216: | `animate-bounce` | Bouncing effect |
217: 
218: ### Transition Patterns
219: 
220: | Pattern | Classes |
221: |---------|---------|
222: | All properties | `transition-all duration-200` |
223: | Specific | `transition-colors duration-150` |
224: | With easing | `ease-out` or `ease-in-out` |
225: | Hover effect | `hover:scale-105 transition-transform` |
226: 
227: ---
228: 
229: ## 10. Component Extraction
230: 
231: ### When to Extract
232: 
233: | Signal | Action |
234: |--------|--------|
235: | Same class combo 3+ times | Extract component |
236: | Complex state variants | Extract component |
237: | Design system element | Extract + document |
238: 
239: ### Extraction Methods
240: 
241: | Method | Use When |
242: |--------|----------|
243: | **React/Vue component** | Dynamic, JS needed |
244: | **@apply in CSS** | Static, no JS needed |
245: | **Design tokens** | Reusable values |
246: 
247: ---
248: 
249: ## 11. Anti-Patterns
250: 
251: | Don't | Do |
252: |-------|-----|
253: | Arbitrary values everywhere | Use design system scale |
254: | `!important` | Fix specificity properly |
255: | Inline `style=` | Use utilities |
256: | Duplicate long class lists | Extract component |
257: | Mix v3 config with v4 | Migrate fully to CSS-first |
258: | Use `@apply` heavily | Prefer components |
259: 
260: ---
261: 
262: ## 12. Performance Principles
263: 
264: | Principle | Implementation |
265: |-----------|----------------|
266: | **Purge unused** | Automatic in v4 |
267: | **Avoid dynamism** | No template string classes |
268: | **Use Oxide** | Default in v4, 10x faster |
269: | **Cache builds** | CI/CD caching |
270: 
271: ---
272: 
273: > **Remember:** Tailwind v4 is CSS-first. Embrace CSS variables, container queries, and native features. The config file is now optional.
274: 
275: ## Limitations
276: - Use this skill only when the task clearly matches the scope described above.
277: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
278: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
279: 
280: 
281: ## New-feature implementation workflow
282: 
283: Adapted from the original `tailwind4-new-features` skill.
284: 
285: 1. Review colors, spacing, breakpoints and map them to existing semantic tokens.
286: 2. Use CSS-first `@theme`, `@utility` and `@custom-variant` where appropriate; retain explicitly loaded legacy configuration or plugins only where the project requires them.
287: 3. Compose utility classes in components or templates. Extract repeated patterns into reusable components or utilities as appropriate.
288: 4. Verify responsive behavior, light/dark modes, and accessibility.
289: 5. Keep styling tasks scoped to styling and configuration rather than unrelated business logic or backend features.
````

## File: tailwind/guides/tailwind-theme-builder/assets/components.json
````json
 1: {
 2:   "$schema": "https://ui.shadcn.com/schema.json",
 3:   "style": "default",
 4:   "rsc": false,
 5:   "tsx": true,
 6:   "tailwind": {
 7:     "config": "",
 8:     "css": "src/index.css",
 9:     "baseColor": "slate",
10:     "cssVariables": true,
11:     "prefix": ""
12:   },
13:   "aliases": {
14:     "components": "@/components",
15:     "utils": "@/lib/utils",
16:     "ui": "@/components/ui",
17:     "lib": "@/lib",
18:     "hooks": "@/hooks"
19:   }
20: }
````

## File: tailwind/guides/tailwind-theme-builder/assets/index.css
````css
  1: @import "tailwindcss";
  2: 
  3: 
  4: 
  5: 
  6: 
  7: 
  8: 
  9: 
 10: 
 11: 
 12: 
 13: 
 14: 
 15: :root {
 16:   --background: hsl(0 0% 100%);
 17:   --foreground: hsl(222.2 84% 4.9%);
 18:   --card: hsl(0 0% 100%);
 19:   --card-foreground: hsl(222.2 84% 4.9%);
 20:   --popover: hsl(0 0% 100%);
 21:   --popover-foreground: hsl(222.2 84% 4.9%);
 22:   --primary: hsl(221.2 83.2% 53.3%);
 23:   --primary-foreground: hsl(210 40% 98%);
 24:   --secondary: hsl(210 40% 96.1%);
 25:   --secondary-foreground: hsl(222.2 47.4% 11.2%);
 26:   --muted: hsl(210 40% 96.1%);
 27:   --muted-foreground: hsl(215.4 16.3% 46.9%);
 28:   --accent: hsl(210 40% 96.1%);
 29:   --accent-foreground: hsl(222.2 47.4% 11.2%);
 30:   --destructive: hsl(0 84.2% 60.2%);
 31:   --destructive-foreground: hsl(210 40% 98%);
 32:   --success: hsl(142.1 76.2% 36.3%);
 33:   --success-foreground: hsl(210 40% 98%);
 34:   --warning: hsl(38 92% 50%);
 35:   --warning-foreground: hsl(222.2 47.4% 11.2%);
 36:   --info: hsl(221.2 83.2% 53.3%);
 37:   --info-foreground: hsl(210 40% 98%);
 38:   --border: hsl(214.3 31.8% 91.4%);
 39:   --input: hsl(214.3 31.8% 91.4%);
 40:   --ring: hsl(221.2 83.2% 53.3%);
 41:   --radius: 0.5rem;
 42: 
 43: 
 44:   --chart-1: hsl(12 76% 61%);
 45:   --chart-2: hsl(173 58% 39%);
 46:   --chart-3: hsl(197 37% 24%);
 47:   --chart-4: hsl(43 74% 66%);
 48:   --chart-5: hsl(27 87% 67%);
 49: }
 50: 
 51: 
 52: .dark {
 53:   --background: hsl(222.2 84% 4.9%);
 54:   --foreground: hsl(210 40% 98%);
 55:   --card: hsl(222.2 84% 4.9%);
 56:   --card-foreground: hsl(210 40% 98%);
 57:   --popover: hsl(222.2 84% 4.9%);
 58:   --popover-foreground: hsl(210 40% 98%);
 59:   --primary: hsl(217.2 91.2% 59.8%);
 60:   --primary-foreground: hsl(222.2 47.4% 11.2%);
 61:   --secondary: hsl(217.2 32.6% 17.5%);
 62:   --secondary-foreground: hsl(210 40% 98%);
 63:   --muted: hsl(217.2 32.6% 17.5%);
 64:   --muted-foreground: hsl(215 20.2% 65.1%);
 65:   --accent: hsl(217.2 32.6% 17.5%);
 66:   --accent-foreground: hsl(210 40% 98%);
 67:   --destructive: hsl(0 62.8% 30.6%);
 68:   --destructive-foreground: hsl(210 40% 98%);
 69:   --success: hsl(142.1 70.6% 45.3%);
 70:   --success-foreground: hsl(222.2 47.4% 11.2%);
 71:   --warning: hsl(38 92% 55%);
 72:   --warning-foreground: hsl(222.2 47.4% 11.2%);
 73:   --info: hsl(217.2 91.2% 59.8%);
 74:   --info-foreground: hsl(222.2 47.4% 11.2%);
 75:   --border: hsl(217.2 32.6% 17.5%);
 76:   --input: hsl(217.2 32.6% 17.5%);
 77:   --ring: hsl(224.3 76.3% 48%);
 78: 
 79: 
 80:   --chart-1: hsl(220 70% 50%);
 81:   --chart-2: hsl(160 60% 45%);
 82:   --chart-3: hsl(30 80% 55%);
 83:   --chart-4: hsl(280 65% 60%);
 84:   --chart-5: hsl(340 75% 55%);
 85: }
 86: 
 87: 
 88: @theme inline {
 89:   --color-background: var(--background);
 90:   --color-foreground: var(--foreground);
 91:   --color-card: var(--card);
 92:   --color-card-foreground: var(--card-foreground);
 93:   --color-popover: var(--popover);
 94:   --color-popover-foreground: var(--popover-foreground);
 95:   --color-primary: var(--primary);
 96:   --color-primary-foreground: var(--primary-foreground);
 97:   --color-secondary: var(--secondary);
 98:   --color-secondary-foreground: var(--secondary-foreground);
 99:   --color-muted: var(--muted);
100:   --color-muted-foreground: var(--muted-foreground);
101:   --color-accent: var(--accent);
102:   --color-accent-foreground: var(--accent-foreground);
103:   --color-destructive: var(--destructive);
104:   --color-destructive-foreground: var(--destructive-foreground);
105:   --color-success: var(--success);
106:   --color-success-foreground: var(--success-foreground);
107:   --color-warning: var(--warning);
108:   --color-warning-foreground: var(--warning-foreground);
109:   --color-info: var(--info);
110:   --color-info-foreground: var(--info-foreground);
111:   --color-border: var(--border);
112:   --color-input: var(--input);
113:   --color-ring: var(--ring);
114:   --color-chart-1: var(--chart-1);
115:   --color-chart-2: var(--chart-2);
116:   --color-chart-3: var(--chart-3);
117:   --color-chart-4: var(--chart-4);
118:   --color-chart-5: var(--chart-5);
119: 
120: 
121:   --radius-sm: calc(var(--radius) - 4px);
122:   --radius-md: calc(var(--radius) - 2px);
123:   --radius-lg: var(--radius);
124: }
125: 
126: 
127: @layer base {
128:   * {
129:     border-color: var(--border);
130:   }
131: 
132:   body {
133:     margin: 0;
134:     background-color: var(--background);
135:     color: var(--foreground);
136:     font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
137:     -webkit-font-smoothing: antialiased;
138:     -moz-osx-font-smoothing: grayscale;
139:   }
140: }
````

## File: tailwind/guides/tailwind-theme-builder/assets/theme-provider.tsx
````typescript
 1: import { createContext, useContext, useEffect, useState, ReactNode } from 'react'
 2: 
 3: type Theme = 'dark' | 'light' | 'system'
 4: 
 5: type ThemeProviderProps = {
 6:   children: ReactNode
 7:   defaultTheme?: Theme
 8:   storageKey?: string
 9: }
10: 
11: type ThemeProviderState = {
12:   theme: Theme
13:   setTheme: (theme: Theme) => void
14: }
15: 
16: const initialState: ThemeProviderState = {
17:   theme: 'system',
18:   setTheme: () => null,
19: }
20: 
21: const ThemeProviderContext = createContext<ThemeProviderState>(initialState)
22: 
23: export function ThemeProvider({
24:   children,
25:   defaultTheme = 'system',
26:   storageKey = 'vite-ui-theme',
27:   ...props
28: }: ThemeProviderProps) {
29:   const [theme, setTheme] = useState<Theme>(() => {
30: 
31:     try {
32:       return (localStorage.getItem(storageKey) as Theme) ||
33:              (sessionStorage.getItem(storageKey) as Theme) ||
34:              defaultTheme
35:     } catch (e) {
36: 
37:       return defaultTheme
38:     }
39:   })
40: 
41:   useEffect(() => {
42:     const root = window.document.documentElement
43: 
44:     root.classList.remove('light', 'dark')
45: 
46:     if (theme === 'system') {
47:       const systemTheme = window.matchMedia('(prefers-color-scheme: dark)')
48:         .matches
49:         ? 'dark'
50:         : 'light'
51: 
52:       root.classList.add(systemTheme)
53:       return
54:     }
55: 
56:     root.classList.add(theme)
57:   }, [theme])
58: 
59:   const value = {
60:     theme,
61:     setTheme: (theme: Theme) => {
62: 
63:       try {
64:         localStorage.setItem(storageKey, theme)
65:       } catch (e) {
66: 
67:         try {
68:           sessionStorage.setItem(storageKey, theme)
69:         } catch (err) {
70: 
71:           console.warn('Storage unavailable, theme preference will not persist')
72:         }
73:       }
74:       setTheme(theme)
75:     },
76:   }
77: 
78:   return (
79:     <ThemeProviderContext.Provider {...props} value={value}>
80:       {children}
81:     </ThemeProviderContext.Provider>
82:   )
83: }
84: 
85: export const useTheme = () => {
86:   const context = useContext(ThemeProviderContext)
87: 
88:   if (context === undefined)
89:     throw new Error('useTheme must be used within a ThemeProvider')
90: 
91:   return context
92: }
````

## File: tailwind/guides/tailwind-theme-builder/assets/tsconfig.app.json
````json
 1: {
 2:   "compilerOptions": {
 3:     "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo",
 4:     "target": "ES2022",
 5:     "useDefineForClassFields": true,
 6:     "lib": ["ES2022", "DOM", "DOM.Iterable"],
 7:     "module": "ESNext",
 8:     "skipLibCheck": true,
 9: 
10:     /* Bundler mode */
11:     "moduleResolution": "bundler",
12:     "allowImportingTsExtensions": true,
13:     "verbatimModuleSyntax": true,
14:     "moduleDetection": "force",
15:     "noEmit": true,
16:     "jsx": "react-jsx",
17: 
18:     /* Path aliases */
19:     "baseUrl": ".",
20:     "paths": {
21:       "@/*": ["./src/*"]
22:     },
23: 
24:     /* Linting */
25:     "strict": true,
26:     "noUnusedLocals": true,
27:     "noUnusedParameters": true,
28:     "noFallthroughCasesInSwitch": true
29:   },
30:   "include": ["src"]
31: }
````

## File: tailwind/guides/tailwind-theme-builder/assets/utils.ts
````typescript
1: import { type ClassValue, clsx } from "clsx"
2: import { twMerge } from "tailwind-merge"
3: 
4: export function cn(...inputs: ClassValue[]) {
5:   return twMerge(clsx(inputs))
6: }
````

## File: tailwind/guides/tailwind-theme-builder/assets/vite.config.ts
````typescript
 1: import { defineConfig } from 'vite'
 2: import react from '@vitejs/plugin-react'
 3: import tailwindcss from '@tailwindcss/vite'
 4: import path from 'path'
 5: 
 6: 
 7: export default defineConfig({
 8:   plugins: [
 9:     react(),
10:     tailwindcss(),
11:   ],
12:   resolve: {
13:     alias: {
14:       '@': path.resolve(__dirname, './src')
15:     }
16:   }
17: })
````

## File: tailwind/guides/tailwind-theme-builder/references/migration-guide.md
````markdown
  1: # Migration Guide: Hardcoded Colors → CSS Variables
  2: 
  3: ## Overview
  4: 
  5: This guide helps you migrate from hardcoded Tailwind colors (`bg-blue-600`) to semantic CSS variables (`bg-primary`).
  6: 
  7: **Benefits:**
  8: - Automatic dark mode support
  9: - Consistent color usage
 10: - Single source of truth
 11: - Easy theme customization
 12: - Better accessibility
 13: 
 14: ---
 15: 
 16: ## Semantic Color Mapping
 17: 
 18: | Hardcoded Color | CSS Variable | Use Case |
 19: |----------------|--------------|----------|
 20: | `bg-red-*` / `text-red-*` | `bg-destructive` / `text-destructive` | Critical issues, errors, delete actions |
 21: | `bg-green-*` / `text-green-*` | `bg-success` / `text-success` | Success states, positive metrics |
 22: | `bg-yellow-*` / `text-yellow-*` | `bg-warning` / `text-warning` | Warnings, moderate issues |
 23: | `bg-blue-*` / `text-blue-*` | `bg-info` or `bg-primary` | Info boxes, primary actions |
 24: | `bg-gray-*` / `text-gray-*` | `bg-muted` / `text-muted-foreground` | Backgrounds, secondary text |
 25: | `bg-purple-*` | `bg-info` | Remove - use blue instead |
 26: | `bg-orange-*` | `bg-warning` | Remove - use yellow instead |
 27: | `bg-emerald-*` | `bg-success` | Remove - use green instead |
 28: 
 29: ---
 30: 
 31: ## Migration Patterns
 32: 
 33: ### Pattern 1: Solid Backgrounds
 34: 
 35: ❌ **Before:**
 36: ```tsx
 37: <div className="bg-blue-50 dark:bg-blue-950/20 text-blue-700 dark:text-blue-300">
 38: ```
 39: 
 40: ✅ **After:**
 41: ```tsx
 42: <div className="bg-info/10 text-info">
 43: ```
 44: 
 45: **Note:** `/10` creates 10% opacity
 46: 
 47: ---
 48: 
 49: ### Pattern 2: Borders
 50: 
 51: ❌ **Before:**
 52: ```tsx
 53: <div className="border-2 border-green-200 dark:border-green-800">
 54: ```
 55: 
 56: ✅ **After:**
 57: ```tsx
 58: <div className="border-2 border-success/30">
 59: ```
 60: 
 61: ---
 62: 
 63: ### Pattern 3: Text Colors
 64: 
 65: ❌ **Before:**
 66: ```tsx
 67: <span className="text-red-600 dark:text-red-400">
 68: ```
 69: 
 70: ✅ **After:**
 71: ```tsx
 72: <span className="text-destructive">
 73: ```
 74: 
 75: ---
 76: 
 77: ### Pattern 4: Icons
 78: 
 79: ❌ **Before:**
 80: ```tsx
 81: <AlertCircle className="text-yellow-500" />
 82: ```
 83: 
 84: ✅ **After:**
 85: ```tsx
 86: <AlertCircle className="text-warning" />
 87: ```
 88: 
 89: ---
 90: 
 91: ### Pattern 5: Gradients
 92: 
 93: ❌ **Before:**
 94: ```tsx
 95: <div className="bg-gradient-to-r from-green-50 to-emerald-50 dark:from-green-950/20 dark:to-emerald-950/20">
 96: ```
 97: 
 98: ✅ **After:**
 99: ```tsx
100: <div className="bg-gradient-to-r from-success/10 to-success/20">
101: ```
102: 
103: ---
104: 
105: ## Step-by-Step Migration
106: 
107: ### Step 1: Add Semantic Colors to CSS
108: 
109: ```css
110: /* src/index.css */
111: :root {
112:   /* Add these if not already present */
113:   --destructive: hsl(0 84.2% 60.2%);
114:   --destructive-foreground: hsl(210 40% 98%);
115:   --success: hsl(142.1 76.2% 36.3%);
116:   --success-foreground: hsl(210 40% 98%);
117:   --warning: hsl(38 92% 50%);
118:   --warning-foreground: hsl(222.2 47.4% 11.2%);
119:   --info: hsl(221.2 83.2% 53.3%);
120:   --info-foreground: hsl(210 40% 98%);
121: }
122: 
123: .dark {
124:   --destructive: hsl(0 62.8% 30.6%);
125:   --destructive-foreground: hsl(210 40% 98%);
126:   --success: hsl(142.1 70.6% 45.3%);
127:   --success-foreground: hsl(222.2 47.4% 11.2%);
128:   --warning: hsl(38 92% 55%);
129:   --warning-foreground: hsl(222.2 47.4% 11.2%);
130:   --info: hsl(217.2 91.2% 59.8%);
131:   --info-foreground: hsl(222.2 47.4% 11.2%);
132: }
133: 
134: @theme inline {
135:   --color-destructive: var(--destructive);
136:   --color-destructive-foreground: var(--destructive-foreground);
137:   --color-success: var(--success);
138:   --color-success-foreground: var(--success-foreground);
139:   --color-warning: var(--warning);
140:   --color-warning-foreground: var(--warning-foreground);
141:   --color-info: var(--info);
142:   --color-info-foreground: var(--info-foreground);
143: }
144: ```
145: 
146: ### Step 2: Find Hardcoded Colors
147: 
148: ```bash
149: # Search for background colors
150: grep -r "bg-\(red\|yellow\|blue\|green\|purple\|orange\|pink\|emerald\)-[0-9]" src/
151: 
152: # Search for text colors
153: grep -r "text-\(red\|yellow\|blue\|green\|purple\|orange\|pink\|emerald\)-[0-9]" src/
154: 
155: # Search for border colors
156: grep -r "border-\(red\|yellow\|blue\|green\|purple\|orange\|pink\|emerald\)-[0-9]" src/
157: ```
158: 
159: ### Step 3: Replace Component by Component
160: 
161: Start with high-impact components:
162: 1. Buttons
163: 2. Badges
164: 3. Alert boxes
165: 4. Status indicators
166: 5. Cards
167: 
168: ### Step 4: Test Both Themes
169: 
170: After each component:
171: - [ ] Check light mode appearance
172: - [ ] Check dark mode appearance
173: - [ ] Verify text contrast
174: - [ ] Test hover/active states
175: 
176: ---
177: 
178: ## Example: Badge Component
179: 
180: ❌ **Before:**
181: ```tsx
182: const severityConfig = {
183:   critical: {
184:     color: 'text-red-500',
185:     bg: 'bg-red-500/10',
186:     border: 'border-red-500/20',
187:   },
188:   warning: {
189:     color: 'text-yellow-500',
190:     bg: 'bg-yellow-500/10',
191:     border: 'border-yellow-500/20',
192:   },
193:   info: {
194:     color: 'text-blue-500',
195:     bg: 'bg-blue-500/10',
196:     border: 'border-blue-500/20',
197:   }
198: }
199: ```
200: 
201: ✅ **After:**
202: ```tsx
203: const severityConfig = {
204:   critical: {
205:     color: 'text-destructive',
206:     bg: 'bg-destructive/10',
207:     border: 'border-destructive/20',
208:   },
209:   warning: {
210:     color: 'text-warning',
211:     bg: 'bg-warning/10',
212:     border: 'border-warning/20',
213:   },
214:   info: {
215:     color: 'text-info',
216:     bg: 'bg-info/10',
217:     border: 'border-info/20',
218:   }
219: }
220: ```
221: 
222: ---
223: 
224: ## Testing Checklist
225: 
226: After migration:
227: - [ ] All severity levels (critical/warning/info) visually distinct
228: - [ ] Text has proper contrast in both light and dark modes
229: - [ ] No hardcoded color classes remain
230: - [ ] Hover states work correctly
231: - [ ] Gradients render smoothly
232: - [ ] Icons are visible and colored correctly
233: - [ ] Borders are visible
234: - [ ] No visual regressions
235: 
236: ---
237: 
238: ## Verification Commands
239: 
240: ```bash
241: # Should return 0 results when migration complete
242: grep -r "text-red-[0-9]" src/components/
243: grep -r "bg-blue-[0-9]" src/components/
244: grep -r "border-green-[0-9]" src/components/
245: 
246: # Verify semantic colors are used
247: grep -r "bg-destructive" src/components/
248: grep -r "text-success" src/components/
249: ```
250: 
251: ---
252: 
253: ## Performance Impact
254: 
255: **Before:** Every component has `dark:` variants
256: ```tsx
257: <div className="bg-blue-50 dark:bg-blue-950/20 text-blue-700 dark:text-blue-300 border-blue-200 dark:border-blue-800">
258: ```
259: 
260: **After:** Single class, CSS handles switching
261: ```tsx
262: <div className="bg-info/10 text-info border-info/30">
263: ```
264: 
265: **Result:**
266: - 60% fewer CSS classes in markup
267: - Smaller HTML payload
268: - Faster rendering
269: - Easier to maintain
270: 
271: ---
272: 
273: ## Common Pitfalls
274: 
275: ### 1. Forgetting to Map in @theme inline
276: 
277: Variables defined in `:root` but not mapped → utilities don't exist
278: 
279: ### 2. Wrong Opacity Syntax
280: 
281: ❌ `bg-success-10` (doesn't work)
282: ✅ `bg-success/10` (correct)
283: 
284: ### 3. Mixing Approaches
285: 
286: Don't mix hardcoded and semantic in same component - choose one approach.
287: 
288: ### 4. Not Testing Dark Mode
289: 
290: Always test both themes during migration.
291: 
292: ---
293: 
294: ## Rollback Plan
295: 
296: If migration causes issues:
297: 
298: 1. Keep original components in git history
299: 2. Use feature flags to toggle new theme
300: 3. Test with subset of users first
301: 4. Have monitoring for visual regressions
302: 
303: ---
304: 
305: ## Further Customization
306: 
307: After migration, you can easily:
308: - Add new semantic colors
309: - Create theme variants (high contrast, etc.)
310: - Support multiple brand themes
311: - Implement user-selectable color schemes
312: 
313: All by editing CSS variables - no component changes needed!
````

## File: tailwind/guides/tailwind-theme-builder/GUIDE.md
````markdown
  1: ---
  2: name: "tailwind-theme-builder"
  3: description: "Set up Tailwind v4 + shadcn/ui themed UI with dark mode. Install deps, configure CSS variables via @theme inline, wire dark mode toggle, verify. Use whenever the user mentions Tailwind v4, setting up Tailwind theming, shadcn/ui colours, dark mode, or troubleshooting colours not working, tw-animate-css errors, @theme inline conflicts, @apply breaking after upgrade, or v3 → v4 migration issues."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # Tailwind Theme Builder
  9: 
 10: Set up a fully themed Tailwind v4 + shadcn/ui project with dark mode. Produces configured CSS, theme provider, and working component library.
 11: 
 12: ## Architecture: The Four-Step Pattern
 13: 
 14: Tailwind v4 requires a specific architecture for CSS variable-based theming. This pattern is **mandatory** -- skipping or modifying steps breaks the theme.
 15: 
 16: ### How It Works
 17: 
 18: ```
 19: CSS Variable Definition --> @theme inline Mapping --> Tailwind Utility Class
 20: --background           --> --color-background     --> bg-background
 21: (with hsl() wrapper)      (references variable)     (generated class)
 22: ```
 23: 
 24: Dark mode switching:
 25: ```
 26: ThemeProvider toggles .dark class on <html>
 27:   --> CSS variables update automatically (.dark overrides :root)
 28:   --> Tailwind utilities reference updated variables
 29:   --> UI updates without re-render
 30: ```
 31: 
 32: ### Best Practices
 33: 
 34: - **Semantic names:** Use `--primary` not `--blue-500`
 35: - **Foreground pairing:** Every background colour needs a foreground (`--primary` + `--primary-foreground`)
 36: - **WCAG contrast:** Normal text 4.5:1, large text 3:1, UI components 3:1
 37: - **Chart colours:** Use separate variables with `@theme inline` mapping, reference via `var(--chart-1)` in style props
 38: 
 39: ---
 40: 
 41: ## Workflow
 42: 
 43: ### Step 1: Install Dependencies
 44: 
 45: ```bash
 46: pnpm add tailwindcss @tailwindcss/vite
 47: pnpm add -D @types/node tw-animate-css
 48: pnpm dlx shadcn@latest init
 49: 
 50: # Delete v3 config if it exists
 51: rm -f tailwind.config.ts
 52: ```
 53: 
 54: ### Step 2: Configure Vite
 55: 
 56: Copy `assets/vite.config.ts` or add the Tailwind plugin:
 57: 
 58: ```typescript
 59: import { defineConfig } from 'vite'
 60: import react from '@vitejs/plugin-react'
 61: import tailwindcss from '@tailwindcss/vite'
 62: import path from 'path'
 63: 
 64: export default defineConfig({
 65:   plugins: [react(), tailwindcss()],
 66:   resolve: { alias: { '@': path.resolve(__dirname, './src') } }
 67: })
 68: ```
 69: 
 70: ### Step 3: Four-Step CSS Architecture (Mandatory)
 71: 
 72: This exact order is required. Skipping steps breaks the theme.
 73: 
 74: **src/index.css:**
 75: 
 76: ```css
 77: @import "tailwindcss";
 78: @import "tw-animate-css";
 79: 
 80: /* 1. Define CSS variables at root (NOT inside @layer base) */
 81: :root {
 82:   --background: hsl(0 0% 100%);
 83:   --foreground: hsl(222.2 84% 4.9%);
 84:   --primary: hsl(221.2 83.2% 53.3%);
 85:   --primary-foreground: hsl(210 40% 98%);
 86:   /* ... all semantic tokens */
 87: }
 88: 
 89: .dark {
 90:   --background: hsl(222.2 84% 4.9%);
 91:   --foreground: hsl(210 40% 98%);
 92:   --primary: hsl(217.2 91.2% 59.8%);
 93:   --primary-foreground: hsl(222.2 47.4% 11.2%);
 94: }
 95: 
 96: /* 2. Map variables to Tailwind utilities */
 97: @theme inline {
 98:   --color-background: var(--background);
 99:   --color-foreground: var(--foreground);
100:   --color-primary: var(--primary);
101:   --color-primary-foreground: var(--primary-foreground);
102: }
103: 
104: /* 3. Apply base styles (NO hsl() wrapper here) */
105: @layer base {
106:   body {
107:     background-color: var(--background);
108:     color: var(--foreground);
109:   }
110: }
111: ```
112: 
113: **Result:** `bg-background`, `text-primary` etc. work automatically. Dark mode switches via `.dark` class -- no `dark:` variants needed for semantic colours.
114: 
115: ### Step 4: Set Up Dark Mode
116: 
117: Copy `assets/theme-provider.tsx` to your components directory, then wrap your app:
118: 
119: ```typescript
120: import { ThemeProvider } from '@/components/theme-provider'
121: 
122: ReactDOM.createRoot(document.getElementById('root')!).render(
123:   <ThemeProvider defaultTheme="dark" storageKey="vite-ui-theme">
124:     <App />
125:   </ThemeProvider>
126: )
127: ```
128: 
129: Add a theme toggle -- install the dropdown menu then use the ModeToggle component below:
130: 
131: ```bash
132: pnpm dlx shadcn@latest add dropdown-menu
133: ```
134: 
135: ```typescript
136: // src/components/mode-toggle.tsx
137: import { Moon, Sun } from "lucide-react"
138: import { Button } from "@/components/ui/button"
139: import {
140:   DropdownMenu,
141:   DropdownMenuContent,
142:   DropdownMenuItem,
143:   DropdownMenuTrigger,
144: } from "@/components/ui/dropdown-menu"
145: import { useTheme } from "@/components/theme-provider"
146: 
147: export function ModeToggle() {
148:   const { setTheme } = useTheme()
149: 
150:   return (
151:     <DropdownMenu>
152:       <DropdownMenuTrigger asChild>
153:         <Button variant="outline" size="icon">
154:           <Sun className="h-[1.2rem] w-[1.2rem] rotate-0 scale-100 transition-all dark:-rotate-90 dark:scale-0" />
155:           <Moon className="absolute h-[1.2rem] w-[1.2rem] rotate-90 scale-0 transition-all dark:rotate-0 dark:scale-100" />
156:           <span className="sr-only">Toggle theme</span>
157:         </Button>
158:       </DropdownMenuTrigger>
159:       <DropdownMenuContent align="end">
160:         <DropdownMenuItem onClick={() => setTheme("light")}>Light</DropdownMenuItem>
161:         <DropdownMenuItem onClick={() => setTheme("dark")}>Dark</DropdownMenuItem>
162:         <DropdownMenuItem onClick={() => setTheme("system")}>System</DropdownMenuItem>
163:       </DropdownMenuContent>
164:     </DropdownMenu>
165:   )
166: }
167: ```
168: 
169: ### Step 5: Configure components.json
170: 
171: ```json
172: {
173:   "tailwind": {
174:     "config": "",
175:     "css": "src/index.css",
176:     "baseColor": "slate",
177:     "cssVariables": true
178:   }
179: }
180: ```
181: 
182: `"config": ""` is critical -- v4 doesn't use tailwind.config.ts.
183: 
184: ---
185: 
186: ## Critical Rules
187: 
188: **Always:**
189: - Wrap colours with `hsl()` in `:root`/`.dark`
190: - Use `@theme inline` to map all CSS variables
191: - Use `@tailwindcss/vite` plugin (NOT PostCSS)
192: - Delete `tailwind.config.ts` if it exists
193: 
194: **Never:**
195: - Put `:root`/`.dark` inside `@layer base`
196: - Use `.dark { @theme { } }` (v4 doesn't support nested @theme)
197: - Double-wrap: `hsl(var(--background))`
198: - Use `@apply` with `@layer base` classes (use `@utility` instead)
199: 
200: ---
201: 
202: ## All 18 Gotchas
203: 
204: ### Quick Diagnosis
205: 
206: | # | Symptom | Cause | Fix |
207: |---|---------|-------|-----|
208: | 1 | Variables ignored / theme broken | `:root` inside `@layer base` | Move `:root` and `.dark` to root level |
209: | 2 | Dark mode colours not switching | `.dark { @theme { } }` | Use CSS variables + single `@theme inline` |
210: | 3 | Colours all black/white | Double `hsl()` wrapping | Use `var(--background)` not `hsl(var(...))` |
211: | 4 | `bg-primary` not generated | Colours in `tailwind.config.ts` | Delete config, use `@theme inline` |
212: | 5 | `bg-background` class missing | No `@theme inline` block | Add `@theme inline` mapping variables |
213: | 6 | shadcn components break | `components.json` has config path | Set `"config": ""` (empty string) |
214: | 7 | Tailwind not processing | Using PostCSS plugin | Switch to `@tailwindcss/vite` plugin |
215: | 8 | `@/` imports fail | Missing path aliases | Add `paths` to `tsconfig.app.json` |
216: | 9 | Redundant `dark:` variants | Using `dark:bg-primary-dark` | Just use `bg-primary` -- variables handle it |
217: | 10 | Hardcoded colours everywhere | Using `bg-blue-600 dark:bg-blue-400` | Use semantic tokens: `bg-primary` |
218: | 11 | Class merging bugs | String concatenation for classes | Use `cn()` from `@/lib/utils` |
219: | 12 | Radix Select crashes | Empty string value `value=""` | Use `value="placeholder"` |
220: | 13 | Wrong Tailwind version | Installed `tailwindcss@^3` | Install `tailwindcss@^4.1.0` + `@tailwindcss/vite` |
221: | 14 | Missing peer deps | Only installed `tailwindcss` | Also install `clsx`, `tailwind-merge`, `@types/node` |
222: | 15 | Broken in dark mode | Only tested light mode | Test light, dark, system, and toggle transitions |
223: | 16 | Fails WCAG contrast | Looks fine visually | Check ratios: 4.5:1 normal text, 3:1 large/UI |
224: | 17 | Build fails on animation import | Using `tailwindcss-animate` (deprecated) | Use `tw-animate-css` or native CSS animations |
225: | 18 | CSS priority issues | Duplicate `@layer base` after shadcn init | Merge into single `@layer base` block |
226: 
227: ### Gotcha Details with Code Examples
228: 
229: **#1 -- :root inside @layer base**
230: 
231: Tailwind v4 strips CSS outside `@theme`/`@layer`, but `:root` must be at root level to persist. This is the most common setup failure.
232: 
233: WRONG:
234: ```css
235: @layer base {
236:   :root { --background: hsl(0 0% 100%); }
237: }
238: ```
239: 
240: CORRECT:
241: ```css
242: :root { --background: hsl(0 0% 100%); }
243: @layer base {
244:   body { background-color: var(--background); }
245: }
246: ```
247: 
248: **#2 -- Nested @theme**
249: 
250: Tailwind v4 does not support `@theme` inside selectors. Use CSS variables in `:root`/`.dark` with a single `@theme inline` block.
251: 
252: WRONG:
253: ```css
254: @theme { --color-primary: hsl(0 0% 0%); }
255: .dark { @theme { --color-primary: hsl(0 0% 100%); } }
256: ```
257: 
258: CORRECT:
259: ```css
260: :root { --primary: hsl(0 0% 0%); }
261: .dark { --primary: hsl(0 0% 100%); }
262: @theme inline { --color-primary: var(--primary); }
263: ```
264: 
265: **#3 -- Double hsl() wrapping**
266: 
267: Variables already contain `hsl()`. Double-wrapping creates `hsl(hsl(...))`.
268: 
269: WRONG: `background-color: hsl(var(--background));`
270: CORRECT: `background-color: var(--background);`
271: 
272: **#4 -- Colours in tailwind.config.ts**
273: 
274: Tailwind v4 completely ignores `theme.extend.colors` in config files. Delete the file or leave it empty. Set `"config": ""` in `components.json`.
275: 
276: **#5 -- Missing @theme inline**
277: 
278: Without `@theme inline`, Tailwind has no knowledge of your CSS variables. Utility classes like `bg-background` simply won't be generated.
279: 
280: WRONG:
281: ```css
282: :root { --background: hsl(0 0% 100%); }
283: /* No @theme inline block -- bg-background won't exist */
284: ```
285: 
286: CORRECT:
287: ```css
288: :root { --background: hsl(0 0% 100%); }
289: @theme inline { --color-background: var(--background); }
290: ```
291: 
292: **#7 -- PostCSS vs Vite plugin**
293: 
294: WRONG:
295: ```typescript
296: export default defineConfig({
297:   css: { postcss: './postcss.config.js' }  // Old v3 way
298: })
299: ```
300: 
301: CORRECT:
302: ```typescript
303: import tailwindcss from '@tailwindcss/vite'
304: export default defineConfig({
305:   plugins: [react(), tailwindcss()]  // v4 way
306: })
307: ```
308: 
309: **#8 -- Path aliases**
310: 
311: Add to `tsconfig.app.json`:
312: ```json
313: {
314:   "compilerOptions": {
315:     "baseUrl": ".",
316:     "paths": { "@/*": ["./src/*"] }
317:   }
318: }
319: ```
320: 
321: **#11 -- cn() utility for class merging**
322: 
323: WRONG: `` className={`base ${isActive && 'active'}`} ``
324: CORRECT: `className={cn("base", isActive && "active")}`
325: 
326: `cn()` from `@/lib/utils` properly merges and deduplicates Tailwind classes.
327: 
328: **#12 -- Radix Select empty value**
329: 
330: Radix UI Select does not allow empty string values. Use `value="placeholder"` instead of `value=""`.
331: 
332: **#14 -- Required dependencies**
333: 
334: ```json
335: {
336:   "dependencies": {
337:     "tailwindcss": "^4.1.0",
338:     "@tailwindcss/vite": "^4.1.0",
339:     "clsx": "^2.1.1",
340:     "tailwind-merge": "^3.3.1"
341:   },
342:   "devDependencies": {
343:     "@types/node": "^24.0.0"
344:   }
345: }
346: ```
347: 
348: **#17 -- tw-animate-css**
349: 
350: `tailwindcss-animate` is deprecated in Tailwind v4. shadcn/ui docs may still reference it. Causes build failures and import errors. Use `tw-animate-css` or `@tailwindcss/motion` instead.
351: 
352: **#18 -- Duplicate @layer base after shadcn init**
353: 
354: `shadcn init` adds its own `@layer base` block. Check `src/index.css` immediately after running init and merge any duplicate blocks into one.
355: 
356: WRONG:
357: ```css
358: @layer base { body { background-color: var(--background); } }
359: @layer base { * { border-color: hsl(var(--border)); } }  /* duplicate from shadcn */
360: ```
361: 
362: CORRECT:
363: ```css
364: @layer base {
365:   * { border-color: var(--border); }
366:   body { background-color: var(--background); color: var(--foreground); }
367: }
368: ```
369: 
370: ### Prevention Checklist
371: 
372: - [ ] No `tailwind.config.ts` file (or it's empty)
373: - [ ] `components.json` has `"config": ""`
374: - [ ] All colors have `hsl()` wrapper in `:root`
375: - [ ] `@theme inline` maps all variables
376: - [ ] `@layer base` doesn't wrap `:root`
377: - [ ] Theme provider wraps app
378: - [ ] Tested in light, dark, and system modes
379: - [ ] All text has sufficient contrast
380: 
381: ---
382: 
383: ## Dark Mode Testing Checklist
384: 
385: - [ ] Light mode displays correctly
386: - [ ] Dark mode displays correctly
387: - [ ] System mode respects OS setting
388: - [ ] Theme persists after page refresh
389: - [ ] Toggle component shows current state
390: - [ ] All text has proper contrast
391: - [ ] No flash of wrong theme on load
392: - [ ] Works in incognito mode (graceful fallback)
393: 
394: ---
395: 
396: ## Asset Files
397: 
398: Copy from `assets/` directory:
399: - `index.css` -- Complete CSS with all colour variables
400: - `components.json` -- shadcn/ui v4 config
401: - `vite.config.ts` -- Vite + Tailwind plugin
402: - `theme-provider.tsx` -- Dark mode provider
403: - `utils.ts` -- `cn()` utility
404: 
405: ## Reference Files
406: 
407: - `references/migration-guide.md` -- v3 to v4 migration
408: 
409: ## Official Documentation
410: 
411: - shadcn/ui Tailwind v4 Guide: https://ui.shadcn.com/docs/tailwind-v4
412: - shadcn/ui Dark Mode (Vite): https://ui.shadcn.com/docs/dark-mode/vite
413: - shadcn/ui Theming: https://ui.shadcn.com/docs/theming
414: - Tailwind v4 Docs: https://tailwindcss.com/docs
415: - Tailwind Dark Mode: https://tailwindcss.com/docs/dark-mode
````

## File: tailwind/guides/tailwind-v4-docs/references/docs-source.txt
````
1: Status: Not initialized
2: Source: https://github.com/tailwindlabs/tailwindcss.com
3: Docs-Path: src/docs
4: Index-Path: src/app/(docs)/docs/index.tsx
5: Snapshot-Date: (none)
6: Note: Run skills/tailwind-4-docs/scripts/sync_tailwind_docs.py --accept-docs-license to initialize.
````

## File: tailwind/guides/tailwind-v4-docs/references/engineering-playbook.md
````markdown
  1: # Tailwind Engineering Playbook
  2: 
  3: Use this reference for implementation, refactor, and review tasks where you need practical engineering judgment in addition to the official Tailwind docs. Its purpose is to help you make good architectural decisions quickly when you are writing, reviewing or refactoring Tailwind code.
  4: 
  5: ## Default workflow
  6: 
  7: 1. Inspect the repo first.
  8: 2. Find the Tailwind entrypoint CSS and any split files.
  9: 3. Identify existing theme tokens, breakpoints, component classes, custom utilities, and formatting conventions.
 10: 4. Prefer using the project's existing design language over inventing a new one.
 11: 5. Keep the implementation as close to markup as possible.
 12: 6. Only add new abstraction when repetition or lack of a design primitive actually justifies it.
 13: 
 14: ## Core mindset
 15: 
 16: - The default move is to compose UI in markup with utilities.
 17: - Custom CSS is still valuable for tokens, utilities, component classes, rich text, and third-party markup.
 18: 
 19: ## The abstraction ladder
 20: 
 21: Use this order by default:
 22: 
 23: 1. Compose with existing utilities in markup.
 24: 2. If markup repeats, extract the markup into the project's native reusable abstraction, such as a component, partial, include, or template.
 25: 3. If repeated values are missing from the system, add tokens with `@theme`.
 26: 4. If a repeated low-level behavior is missing, add a custom utility with `@utility`.
 27: 5. If a stable named visual primitive is justified, add a small component class in `@layer components`.
 28: 6. Use `@apply` only as a narrow adapter, not as the main architecture.
 29: 
 30: ## What good reuse looks like
 31: 
 32: The first level of reuse is the Tailwind design system itself:
 33: 
 34: - spacing scale
 35: - color system
 36: - type scale
 37: - radius scale
 38: - shadow scale
 39: - breakpoint scale
 40: - container behavior
 41: 
 42: The second level of reuse is markup reuse:
 43: 
 44: - shared cards
 45: - buttons
 46: - hero sections
 47: - CTA blocks
 48: - pagination items
 49: - list items
 50: - nav items
 51: 
 52: The third level of reuse is CSS abstraction:
 53: 
 54: - tokens
 55: - custom utilities
 56: - custom variants
 57: - small component classes
 58: 
 59: ## Tokens first
 60: 
 61: Create a token when a value is part of the design language and should be reusable:
 62: 
 63: - brand colors
 64: - semantic surface or text colors
 65: - typography scale
 66: - font families
 67: - radii
 68: - shadows
 69: - spacing decisions that should be global
 70: - container widths
 71: - breakpoints
 72: 
 73: Do not create tokens for one-off values too early.
 74: 
 75: Use an arbitrary value first when the value:
 76: 
 77: - is a real exception
 78: - appears only once
 79: - is unlikely to become part of the system
 80: 
 81: Promote it into a token when:
 82: 
 83: - it appears repeatedly
 84: - it has product meaning
 85: - design wants it governed centrally
 86: - a later redesign should update all usages together
 87: 
 88: Prefer semantic token names where semantics matter, especially for colors:
 89: 
 90: - `--color-primary`
 91: - `--color-surface-muted`
 92: - `--color-danger`
 93: 
 94: Use `@theme` when the token should generate utilities or variants.
 95: Use `:root` only for regular CSS variables that are not supposed to create utility classes.
 96: 
 97: ## Arbitrary values
 98: 
 99: Use them for:
100: 
101: - one-off alignment or layout tuning
102: - design details that are not system-level
103: - third-party or generated markup constraints
104: 
105: Do not let repeated arbitrary values accumulate. If the same value shows up several times, it is usually time for a token or a custom utility.
106: 
107: ## Custom utilities
108: 
109: Use `@utility` when you need a low-level reusable behavior that Tailwind does not already provide.
110: 
111: Good candidates:
112: 
113: - a project container helper
114: - a focus-ring preset
115: - a custom text wrap helper
116: - a low-level layout helper
117: - a transition preset
118: 
119: A custom utility should still feel like a utility:
120: 
121: - one job
122: - low level
123: - composable
124: - not semantic
125: 
126: ## Component classes
127: 
128: Create component classes only for stable, intentional APIs:
129: 
130: - `btn`
131: - `card`
132: - `badge`
133: - `field-input`
134: - `callout`
135: - `rich-text`
136: 
137: They are also appropriate when you need to style markup you don't control:
138: 
139: - CMS-rendered content
140: - third-party widgets
141: - generated framework markup
142: 
143: Do not create component classes just to hide utilities from templates.
144: 
145: Good component classes are:
146: 
147: - small
148: - stable
149: - easy to override
150: - tied to real repeated primitives
151: 
152: Bad component classes are:
153: 
154: - page-specific
155: - giant
156: - bundles of unrelated concerns
157: - substitutes for component extraction
158: 
159: ## Variant strategy for component classes
160: 
161: When a component has likely variants, keep the base class neutral where possible.
162: 
163: Example of good separation:
164: 
165: - base class owns layout, spacing, and shared behavior
166: - separate variant classes own tone or intent
167: - size variants are separate classes
168: 
169: This avoids a common problem where the base component class hardcodes colors or state behavior, then every exception has to fight the CSS.
170: 
171: If you create a shared component abstraction, it should own its shared behavior consistently:
172: 
173: - hover transitions
174: - focus treatment
175: - icon motion
176: - spacing between label and icon
177: - disabled or active states
178: 
179: Do not leave half the behavior in the abstraction and the other half duplicated ad hoc in templates.
180: 
181: ## `@apply`
182: 
183: Use `@apply` sparingly.
184: 
185: Good uses:
186: 
187: - styling third-party classes you don't control
188: - adapting Tailwind styles to generated markup
189: - tiny repeated patterns where markup extraction would be worse
190: 
191: Bad uses:
192: 
193: - hiding all utilities in CSS
194: - creating giant semantic wrappers that are harder to reason about than the original markup
195: 
196: If you are using `@apply` heavily to shorten templates, step back and reconsider the abstraction ladder.
197: 
198: ## Custom variants
199: 
200: Use `@custom-variant` when a selector pattern is truly repeated and deserves to become a styling primitive.
201: 
202: Good candidates:
203: 
204: - app theme wrappers
205: - data-attribute driven states
206: - repeated container context selectors
207: - CMS-specific context wrappers (e.g. dark page section, highlighted block)
208: 
209: Do not create custom variants for one-off selector tricks unless the repetition is real.
210: 
211: ## Rich text and uncontrolled markup
212: 
213: Rich text is a special case because you usually do not control the inner HTML.
214: 
215: Use one of these approaches:
216: 
217: - a scoped wrapper such as `.rich-text`
218: - the official Typography plugin
219: 
220: Do not globally style every `h1`, `p`, `ul`, or `table` in the whole app just to fix one content region.
221: 
222: Scope the styling to the content container.
223: 
224: ## Generated DOM and JS-replaced markup
225: 
226: When styling icons or widgets that are transformed by JavaScript, target the rendered DOM, not only the placeholder markup.
227: 
228: Examples:
229: 
230: - icon libraries that replace `<i>` with `<svg>`
231: - component libraries that inject wrappers
232: - widgets that rewrite class names or structure
233: 
234: If a shared interaction depends on a specific child element, verify that the final rendered DOM still matches the selector.
235: 
236: This matters a lot for:
237: 
238: - transitions
239: - hover effects
240: - focus styles
241: - icon animation
242: - nested selectors in component classes
243: 
244: ## Responsive strategy
245: 
246: Prefer mobile-first styling:
247: 
248: - define the base case first
249: - add larger breakpoint changes progressively
250: 
251: Use breakpoint tokens intentionally. In v4, `--breakpoint-*` theme variables define which responsive variants exist.
252: 
253: Do not blindly use every default breakpoint if the project intentionally removed or replaced some of them.
254: 
255: ## File organization
256: 
257: For a CSS-first Tailwind v4 setup, this structure is usually sensible:
258: 
259: - entrypoint CSS (`app.css` or `site.css`)
260: - `theme.css` for tokens
261: - `base.css` for minimal element defaults
262: - `utilities.css` for low-level project utilities and variants
263: - `components.css` for a small stable component API
264:   - Bigger components, e.g. `rich-text.css` for scoped uncontrolled HTML
265: 
266: ## Refactor heuristics
267: 
268: When refactoring an existing Tailwind codebase:
269: 
270: 1. Remove dead CSS before adding new CSS.
271: 2. Remove redundant utilities before extracting abstractions.
272: 3. Normalize obvious repeated primitives first.
273: 4. Keep the number of component classes intentionally small.
274: 5. Push page structure back into markup if CSS started owning too much layout.
275: 6. Merge inconsistent implementations of the same affordance.
276: 
277: Watch for these smells:
278: 
279: - several versions of the same button or card
280: - repeated arbitrary shadows, radii, or spacing
281: - identical hover interactions implemented in different ways
282: - state logic split between a shared class and page-specific one-offs
283: - component classes that are really page fragments in disguise
284: 
285: ## Review checklist
286: 
287: Before finalizing a Tailwind change, check:
288: 
289: - Are utilities sufficient here, or did I abstract too early?
290: - If repetition exists, would extracting markup be better than adding CSS?
291: - Should repeated values become tokens?
292: - Are custom utilities truly low-level?
293: - Are component classes small, stable, and override-friendly?
294: - Are state and motion rules consistent across similar UI?
295: - Will Tailwind detect every class I used?
296: - Are dynamic classes mapped to full strings?
297: - Is uncontrolled markup scoped instead of styled globally?
298: - Is the responsive behavior mobile-first and intentional?
299: - Can any CSS be deleted now?
300: 
301: ## Practical defaults
302: 
303: When in doubt:
304: 
305: - keep styling in markup first
306: - reuse markup before reusing CSS
307: - use tokens before arbitrary repetition
308: - use custom utilities before semantic CSS wrappers
309: - keep component classes few and durable
310: - keep state behavior inside the shared abstraction if the abstraction exists
311: - verify that rendered DOM matches your selectors
312: - prefer deleting complexity over introducing a clever abstraction
````

## File: tailwind/guides/tailwind-v4-docs/references/gotchas.md
````markdown
 1: # Tailwind CSS v4 gotchas (quick scan)
 2: 
 3: - Browser support is modern-only: Safari 16.4+, Chrome 111+, Firefox 128+.
 4: - PostCSS plugin moved to `@tailwindcss/postcss`.
 5: - CLI moved to `@tailwindcss/cli`.
 6: - Vite plugin `@tailwindcss/vite` is recommended.
 7: - Import Tailwind with `@import "tailwindcss";` (no `@tailwind` directives).
 8: - Prefix syntax is `@import "tailwindcss" prefix(tw);` and classes use `tw:` at the start.
 9: - Important modifier goes at the end: `bg-red-500!`.
10: - Utility renames and removals: see `references/docs/upgrade-guide.mdx` for the full list.
11: - Default border and ring color now use `currentColor`; ring width default is 1px.
12: - `space-*` and `divide-*` selectors changed; use flex/grid with `gap` if layouts break.
13: - Custom utilities should use `@utility` instead of `@layer utilities` or `@layer components`.
14: - `@theme` is for design tokens that should create utilities or variants; use `:root` only for plain CSS variables that should not generate Tailwind APIs.
15: - `@theme` variables must be top-level, not nested under selectors or media queries.
16: - Stacked variants apply left-to-right (reverse order from v3).
17: - Arbitrary CSS variable syntax is `bg-(--brand-color)` (not `bg-[--brand-color]`).
18: - Transform reset uses `scale-none`, `rotate-none`, `translate-none` (not `transform-none`).
19: - `hover:` now only applies on devices that support hover; override if needed.
20: - Tailwind scans source files as plain text, so dynamically concatenated class fragments are not detected.
21: - Use `@source` for external or unusual source locations, and `@source inline()` only when safelisting is truly necessary.
22: - CSS modules and component `<style>` blocks need `@reference` to access theme vars.
````

## File: tailwind/guides/tailwind-v4-docs/scripts/sync_tailwind_docs.py
````python
  1: from __future__ import annotations
  2: 
  3: import argparse
  4: import datetime as dt
  5: import shutil
  6: import subprocess
  7: import tempfile
  8: from pathlib import Path
  9: 
 10: DEFAULT_REPO_URL = "https://github.com/tailwindlabs/tailwindcss.com"
 11: DEFAULT_REF = "main"
 12: LICENSE_URL = "https://github.com/tailwindlabs/tailwindcss.com#license"
 13: 
 14: 
 15: def run(cmd: list[str], cwd: Path | None = None) -> str:
 16:     result = subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True)
 17:     return result.stdout.strip()
 18: 
 19: 
 20: def clone_repo(repo_url: str, ref: str, dest: Path) -> None:
 21:     run(["git", "clone", "--depth", "1", "--branch", ref, repo_url, str(dest)])
 22: 
 23: 
 24: def snapshot_local_repo(repo_dir: Path, ref: str, dest: Path) -> None:
 25: 
 26:     run(["git", "clone", "--no-local", "--no-checkout", str(repo_dir), str(dest)])
 27:     commit = run(["git", "rev-parse", "--verify", f"{ref}^{{commit}}"], cwd=repo_dir)
 28:     run(["git", "checkout", "--detach", commit], cwd=dest)
 29: 
 30: 
 31: def write_source_file(
 32:     path: Path,
 33:     repo_url: str,
 34:     commit: str,
 35:     commit_date: str,
 36:     snapshot_date: str,
 37: ) -> None:
 38:     content = "\n".join(
 39:         [
 40:             f"Source: {repo_url}",
 41:             f"Commit: {commit}",
 42:             f"Commit-Date: {commit_date}",
 43:             "Docs-Path: src/docs",
 44:             "Index-Path: src/app/(docs)/docs/index.tsx",
 45:             f"Snapshot-Date: {snapshot_date}",
 46:             "",
 47:         ]
 48:     )
 49:     path.write_text(content, encoding="utf-8")
 50: 
 51: 
 52: def main() -> None:
 53:     parser = argparse.ArgumentParser()
 54:     parser.add_argument("--repo-url", default=DEFAULT_REPO_URL)
 55:     parser.add_argument("--ref", default=DEFAULT_REF)
 56:     parser.add_argument(
 57:         "--local-repo",
 58:         default=None,
 59:         help="Read a committed ref from an existing local clone without modifying it.",
 60:     )
 61:     parser.add_argument(
 62:         "--accept-docs-license",
 63:         action="store_true",
 64:         help="Acknowledge the Tailwind docs license before downloading.",
 65:     )
 66:     args = parser.parse_args()
 67: 
 68:     if not args.accept_docs_license:
 69:         raise SystemExit(
 70:             "This script downloads docs from tailwindcss.com, which is source-available "
 71:             "but not open-source. Review the license and re-run with "
 72:             f"--accept-docs-license. License: {LICENSE_URL}"
 73:         )
 74: 
 75:     skill_root = Path(__file__).resolve().parents[1]
 76:     references_dir = skill_root / "references"
 77:     docs_dir = references_dir / "docs"
 78:     index_out = references_dir / "docs-index.tsx"
 79:     source_out = references_dir / "docs-source.txt"
 80: 
 81:     with tempfile.TemporaryDirectory() as temp_dir:
 82:         repo_dir = Path(temp_dir) / "checkout"
 83:         if args.local_repo:
 84:             local_repo = Path(args.local_repo).resolve()
 85:             if not local_repo.is_dir():
 86:                 raise SystemExit(f"Local repo not found: {local_repo}")
 87:             snapshot_local_repo(local_repo, args.ref, repo_dir)
 88:         else:
 89:             clone_repo(args.repo_url, args.ref, repo_dir)
 90: 
 91:         docs_src = repo_dir / "src" / "docs"
 92:         index_src = repo_dir / "src" / "app" / "(docs)" / "docs" / "index.tsx"
 93: 
 94:         if not docs_src.exists():
 95:             raise SystemExit(f"Docs folder not found: {docs_src}")
 96:         if not index_src.exists():
 97:             raise SystemExit(f"Docs index not found: {index_src}")
 98: 
 99:         if docs_dir.exists():
100:             shutil.rmtree(docs_dir)
101:         docs_dir.mkdir(parents=True, exist_ok=True)
102:         shutil.copytree(docs_src, docs_dir, dirs_exist_ok=True)
103:         shutil.copy2(index_src, index_out)
104: 
105:         commit = run(["git", "rev-parse", "HEAD"], cwd=repo_dir)
106:         commit_date = run(["git", "log", "-1", "--format=%ci"], cwd=repo_dir)
107:         snapshot_date = dt.date.today().isoformat()
108:         write_source_file(source_out, args.repo_url, commit, commit_date, snapshot_date)
109: 
110: 
111: if __name__ == "__main__":
112:     main()
````

## File: tailwind/guides/tailwind-v4-docs/GUIDE.md
````markdown
 1: ---
 2: name: tailwind-4-docs
 3: description: Comprehensive Tailwind CSS v4 documentation snapshot and workflow guidance. Use when answering Tailwind v4 questions, selecting utilities/variants, configuring Tailwind v4, or migrating projects from v3 to v4 with official docs and gotcha checks.
 4: compatibility: Requires git, Python 3, and internet access to initialize the Tailwind docs snapshot from tailwindcss.com.
 5: ---
 6: 
 7: # Tailwind 4 Docs
 8: 
 9: ## Overview
10: 
11: Use this skill to navigate a locally synced Tailwind CSS v4 documentation snapshot and answer development, configuration, migration, implementation, refactor, and review questions with official guidance.
12: 
13: The docs snapshot is not bundled with this skill because the upstream repository is source-available but not open-source. Users must initialize the snapshot themselves and are responsible for complying with the upstream license.
14: 
15: ## Quick start
16: 
17: 1. Check whether the docs snapshot is initialized (`references/docs/` and `references/docs-index.tsx` exist).
18: 2. If the snapshot is missing or older than one week, offer initialization or refresh with explicit license acceptance. Use bundled guidance as a limited fallback; distinguish it from verified current official documentation.
19: 3. Identify the topic (utility, variant, config, migration, compatibility, implementation, refactor, review).
20: 4. Find the matching doc in `references/docs-index.tsx`.
21: 5. Load only the relevant file from `references/docs/`.
22: 6. For implementation, refactor, or review tasks, also load `references/engineering-playbook.md`.
23: 7. Apply guidance and call out any breaking changes or constraints.
24: 
25: ## Initialization (required once per install)
26: 
27: From the master skill root, run the sync script to download the Tailwind docs locally. This requires network access, git, and Python 3:
28: 
29: ```
30: python guides/tailwind-v4-docs/scripts/sync_tailwind_docs.py --accept-docs-license
31: ```
32: 
33: This pulls content from `tailwindlabs/tailwindcss.com`. That repo is source-available and explicitly not open-source, so the user must accept its license before downloading and keep the snapshot local.
34: 
35: If you cannot run tools or have no internet access, ask the user to run the exact command above in a terminal, then continue once `references/docs/` and `references/docs-index.tsx` exist.
36: 
37: If the snapshot is missing or older than one week, ask for permission before downloading or ask the user to run the command. Bundled guidance remains available; do not claim it is a current official snapshot.
38: 
39: If initialization is blocked (no internet or no write access), use `references/gotchas.md` as a limited fallback and ask the user to consult the official docs. For implementation, refactor, or review tasks, `references/engineering-playbook.md` can also serve as a limited fallback.
40: 
41: ## References map
42: 
43: - `references/docs/` is generated locally and contains the Tailwind v4 MDX docs snapshot.
44: - `references/docs-index.tsx` is generated locally and contains the category and slug map used by the docs sidebar.
45: - `references/docs-source.txt` captures the upstream repo, commit, and snapshot date (or reports that initialization is pending).
46: - `references/engineering-playbook.md` is the agent-oriented implementation, refactor, and review guide.
47: - `references/gotchas.md` provides a quick scan of common v4 migration pitfalls.
48: 
49: ## MDX handling
50: 
51: - Treat `export const title` and `export const description` as metadata.
52: - Read JSX callouts like `<TipInfo>` or `<TipBad>` as guidance text.
53: 
54: ## Common entry points
55: 
56: - Migration: `references/docs/upgrade-guide.mdx`, `references/docs/compatibility.mdx`.
57: - Implementation/refactor/review: `references/engineering-playbook.md`.
58: - Gotchas overview: `references/gotchas.md`.
59: - Configuration and directives: `references/docs/functions-and-directives.mdx`, `references/docs/adding-custom-styles.mdx`, `references/docs/theme.mdx`.
60: - Variants and responsive patterns: `references/docs/hover-focus-and-other-states.mdx`, `references/docs/responsive-design.mdx`.
61: - Core behavior: `references/docs/preflight.mdx`, `references/docs/detecting-classes-in-source-files.mdx`.
62: 
63: ## Migration checklist
64: 
65: When upgrading from v3 to v4, always confirm the following in the docs:
66: 
67: - Browser support and compatibility expectations.
68: - Tooling changes: `@tailwindcss/postcss`, `@tailwindcss/cli`, `@tailwindcss/vite`.
69: - Import syntax: `@import "tailwindcss"` replaces `@tailwind` directives.
70: - Utility renames/removals, prefix format, and important modifier placement.
71: - Changes to variants, transforms, and arbitrary value syntax.
72: 
73: ## Update workflow
74: 
75: Run `scripts/sync_tailwind_docs.py` to refresh the snapshot. Use `--local-repo` to read the requested committed ref from an existing local clone without modifying that clone. Fetch updates yourself if needed. Always pass `--accept-docs-license`.
76: 
77: ---
````

## File: tailwind/guides/tailwind-v4-expert/references/1-migration.md
````markdown
 1: # 1. Migration from v3 to v4
 2: 
 3: **Impact: CRITICAL**
 4: 
 5: The transition to Tailwind CSS v4.0 represents a complete engine rewrite (Oxide). The most significant change is the removal of the JavaScript configuration file in favor of a CSS-first approach.
 6: 
 7: ## 1.1 The Automated Upgrade Tool
 8: 
 9: The fastest way to migrate is using the official upgrade tool. It handles package updates, config migration, and template changes.
10: 
11: ```bash
12: npx @tailwindcss/upgrade@latest
13: ```
14: 
15: **What it does:**
16: - Updates `tailwindcss` and related dependencies to v4.
17: - Transforms `tailwind.config.js` into CSS variables inside a `@theme` block in your main CSS file.
18: - Migrates `@tailwind` directives to the new `@import "tailwindcss";` syntax.
19: - Fixes renamed or removed utilities in your HTML/JSX.
20: 
21: ## 1.2 Manual Migration Steps
22: 
23: If you prefer manual migration or the tool fails, follow these steps:
24: 
25: ### 1.2.1 Update Directives
26: Tailwind 4 uses a single entry point.
27: 
28: **Before (v3):**
29: ```css
30: @tailwind base;
31: @tailwind components;
32: @tailwind utilities;
33: ```
34: 
35: **After (v4):**
36: ```css
37: @import "tailwindcss";
38: ```
39: 
40: ### 1.2.2 Migrate Configuration
41: Move your `tailwind.config.js` content into your CSS file.
42: 
43: **Before (v3 JS):**
44: ```js
45: module.exports = {
46:   theme: {
47:     extend: {
48:       colors: {
49:         brand: '#3b82f6'
50:       }
51:     }
52:   }
53: }
54: ```
55: 
56: **After (v4 CSS):**
57: ```css
58: @theme {
59:   --color-brand: #3b82f6;
60: }
61: ```
62: 
63: ### 1.2.3 Handle Plugins
64: Many official plugins (Forms, Typography, Aspect Ratio) are now built-in or handled differently.
65: - **Container Queries**: Now native. Remove `@tailwindcss/container-queries`.
66: - **Forms/Typography**: Still separate but integrated via `@import`.
67: 
68: ## 1.3 PostCSS and Lightning CSS
69: 
70: Tailwind v4 includes **Lightning CSS** out of the box. 
71: - If you use the Vite plugin or the standalone CLI, you likely don't need a separate `postcss.config.js` anymore unless you have custom PostCSS plugins.
72: - Most v3 projects can simplify their build pipeline significantly.
````

## File: tailwind/guides/tailwind-v4-expert/references/2-design-system.md
````markdown
 1: # 2. The @theme Block & Design Systems
 2: 
 3: **Impact: CRITICAL**
 4: 
 5: In Tailwind 4, the design system is defined using standard CSS variables inside the `@theme` block.
 6: 
 7: ## 2.1 Defining Design Tokens
 8: 
 9: Tailwind 4 maps CSS variables starting with `--color-`, `--spacing-`, `--font-`, etc., directly to utility classes.
10: 
11: ```css
12: @theme {
13:   /* Colors: creates text-brand, bg-brand, border-brand */
14:   --color-brand: #3b82f6;
15:   --color-brand-muted: #60a5fa;
16: 
17:   /* Spacing: creates p-18, m-18, h-18 */
18:   --spacing-18: 4.5rem;
19: 
20:   /* Fonts: creates font-display */
21:   --font-display: "Clash Display", "Inter", sans-serif;
22:   
23:   /* Radii: creates rounded-xl-plus */
24:   --radius-xl-plus: 1.25rem;
25: }
26: ```
27: 
28: ## 2.2 Overriding vs. Extending
29: 
30: By default, adding a variable to `@theme` **extends** the default theme. To **override** the entire category, use the `reference` keyword or clear the default block.
31: 
32: ### To Extend (Standard):
33: ```css
34: @theme {
35:   --color-custom: #ff00ff; /* Existing colors stay, 'custom' is added */
36: }
37: ```
38: 
39: ### To Reset/Override a Category:
40: If you want to *only* have your custom colors and remove the default Tailwind palette:
41: ```css
42: @theme {
43:   --color-*: initial; /* Resets all default colors */
44:   --color-primary: #000;
45:   --color-secondary: #fff;
46: }
47: ```
48: 
49: ## 2.3 Using CSS Variables in the Browser
50: 
51: Since Tailwind 4 uses native CSS variables, you can now interact with your theme in real-time using JS or standard CSS without the `theme()` function.
52: 
53: **❌ Old Pattern (Avoid):**
54: ```css
55: .my-card {
56:   background-color: theme('colors.brand');
57: }
58: ```
59: 
60: **✅ New Pattern (Standard):**
61: ```css
62: .my-card {
63:   background-color: var(--color-brand);
64: }
65: ```
66: 
67: ## 2.4 Dynamic Theme Variables
68: 
69: You can now use local CSS variables within utilities:
70: 
71: ```tsx
72: function DynamicGrid({ count }) {
73:   return (
74:     <div 
75:       style={{ '--grid-count': count } as any}
76:       className="grid grid-cols-(--grid-count)"
77:     >
78:       {/* ... */}
79:     </div>
80:   )
81: }
82: ```
83: Tailwind 4 automatically recognizes the `(--variable-name)` syntax for arbitrary values mapped to variables.
````

## File: tailwind/guides/tailwind-v4-expert/references/3-layout-and-containers.md
````markdown
 1: # 3. Advanced Layout & Container Queries
 2: 
 3: **Impact: HIGH**
 4: 
 5: Tailwind 4 brings first-class support for modern CSS layout features that previously required plugins or complex custom CSS.
 6: 
 7: ## 3.1 Native Container Queries
 8: 
 9: Container queries allow you to style an element based on the size of its parent rather than the viewport.
10: 
11: ### Step 1: Define the Container
12: Apply the `@container` class to the parent.
13: 
14: ```tsx
15: <div className="@container">
16:   <Card />
17: </div>
18: ```
19: 
20: ### Step 2: Apply Variants
21: Use the `@` prefix followed by a size (or custom name).
22: 
23: ```tsx
24: function Card() {
25:   return (
26:     <div className="flex flex-col @md:flex-row gap-4">
27:       <div className="w-full @md:w-1/3">Image</div>
28:       <div className="flex-1">Content</div>
29:     </div>
30:   )
31: }
32: ```
33: 
34: **Common Container Variants:**
35: - `@xs` (16rem)
36: - `@sm` (24rem)
37: - `@md` (28rem)
38: - `@lg` (32rem)
39: - `@xl` (36rem)
40: 
41: ## 3.2 3D Transforms and Perspective
42: 
43: Tailwind 4 introduces native utilities for 3D manipulation.
44: 
45: ```tsx
46: <div className="perspective-1000">
47:   <div className="rotate-x-45 rotate-y-12 transform-3d transition-transform">
48:     3D Card
49:   </div>
50: </div>
51: ```
52: 
53: **Key Utilities:**
54: - `perspective-{val}`: Sets the 3D perspective distance.
55: - `rotate-x-{val}`, `rotate-y-{val}`, `rotate-z-{val}`.
56: - `scale-z-{val}`.
57: - `translate-z-{val}`.
58: - `transform-3d`: Enables 3D rendering context.
59: 
60: ## 3.3 Dynamic Subgrid support
61: 
62: Using `grid-cols-subgrid` or `grid-rows-subgrid` is now fully integrated with the theme engine, allowing nested grids to align perfectly with their parents.
63: 
64: ```tsx
65: <div className="grid grid-cols-4">
66:   <div className="col-span-3 grid grid-cols-subgrid">
67:     <div>I align with parent column 1</div>
68:     <div>I align with parent column 2</div>
69:     <div>I align with parent column 3</div>
70:   </div>
71: </div>
72: ```
````

## File: tailwind/guides/tailwind-v4-expert/references/4-custom-utilities.md
````markdown
 1: # 4. Custom Utilities & @utility
 2: 
 3: **Impact: MEDIUM**
 4: 
 5: Tailwind 4 replaces the old `@layer utilities` pattern with the much more powerful `@utility` directive.
 6: 
 7: ## 4.1 The `@utility` Directive
 8: 
 9: The `@utility` directive registers a custom utility class with the Tailwind engine, ensuring it's treated exactly like a built-in utility (including support for variants like `hover:`, `md:`, and `@md:`).
10: 
11: **Incorrect (v3 style):**
12: ```css
13: @layer utilities {
14:   .neon-text {
15:     color: #00f0ff;
16:     text-shadow: 0 0 5px #00f0ff;
17:   }
18: }
19: ```
20: 
21: **Correct (v4 style):**
22: ```css
23: @utility neon-text {
24:   color: #00f0ff;
25:   text-shadow: 0 0 5px #00f0ff;
26: }
27: ```
28: 
29: ## 4.2 Functional Utilities
30: 
31: You can define utilities that accept values, similar to how `bg-[color]` works.
32: 
33: ```css
34: @utility mask-size-* {
35:   mask-size: --value();
36: }
37: ```
38: The `--value()` function automatically extracts the value from the utility name (e.g., `mask-size-cover` or `mask-size-[50%]`).
39: 
40: ## 4.3 Avoiding Arbitrary Value Bloat
41: 
42: While Tailwind 4 supports arbitrary values via `[value]`, the "Oxide" engine encourages using local theme variables for cleaner templates.
43: 
44: **Avoid:**
45: ```tsx
46: <div className="bg-[#ff00ea] p-[4.75rem] border-[#00ff00]">
47: ```
48: 
49: **Prefer (Local Theme):**
50: ```css
51: /* In your CSS */
52: @theme {
53:   --color-hot-pink: #ff00ea;
54:   --spacing-extra: 4.75rem;
55: }
56: 
57: /* In your Template */
58: <div className="bg-hot-pink p-extra border-green-500">
59: ```
60: 
61: ## 4.4 Composition and `@apply`
62: 
63: While `@apply` is still supported, Tailwind 4 encourages using standard CSS variables or the `@utility` directive to keep the CSS readable and compatible with Lightning CSS optimizations.
64: 
65: **Pro Tip**: If you find yourself using `@apply` heavily inside many components, consider if you should be creating a reusable React component instead of a "utility" that is actually a "component style".
````

## File: tailwind/guides/tailwind-v4-expert/GUIDE.md
````markdown
 1: ---
 2: name: tailwind4-expert
 3: id: tailwind4-expert
 4: version: 1.2.0
 5: description: "Senior expert in Tailwind CSS 4.0+, CSS-First architecture, and modern Design Systems. Use when configuring themes, migrating from v3, or implementing native container queries."
 6: ---
 7: 
 8: # 🎨 Skill: tailwind4-expert
 9: 
10: ## Description
11: Senior specialist in Tailwind CSS 4.0+, focused on the high-performance "Oxide" engine and CSS-first configuration. This skill guides the elimination of JavaScript-heavy build steps in favor of native CSS variables and lightning-fast compilation.
12: 
13: ## Core Priorities
14: 1.  **CSS-First Configuration**: Prefer CSS-first tokens in `@theme`; retain explicitly loaded legacy configuration where required.
15: 2.  **Performance Optimization**: Leverage the Rust-based engine and measure actual build performance.
16: 3.  **Modern CSS Features**: Utilizing native Container Queries, 3D transforms, and `@utility` without plugins.
17: 4.  **Design System Integrity**: Enforcing a strict token-based workflow using CSS variables.
18: 
19: ## 🚀 Top 5 Gains in Tailwind 4.0
20: 
21: 1.  **Zero-JS Config**: The configuration *is* the CSS. Prefer CSS-first configuration; compatibility configuration can still be loaded explicitly.
22: 2.  **Built-in Container Queries**: Native support for `@container` and variants like `@md:grid-cols-2`.
23: 3.  **Dynamic Utilities**: Automatic generation of complex utilities like `grid-cols-(--my-grid-count)`.
24: 4.  **Native 3D Transforms**: Utilities like `rotate-x-45` and `perspective-1000` work out of the box.
25: 5.  **Composability by Default**: Compose utilities deliberately; conflicting classes still require explicit resolution.
26: 
27: ## 🛠️ Implementation Example: The Modern Layout (2026)
28: 
29: Combining Container Queries, 3D Transforms, and `@theme` variables for a cutting-edge UI.
30: 
31: ```tsx
32: // 1. Define tokens in globals.css
33: // @theme { --color-neon: #00f0ff; --perspective-deep: 1200px; }
34: 
35: export function ModernCard() {
36:   return (
37:     <div className="@container perspective-(--perspective-deep) p-8">
38:       <div className="
39:         group relative transform-3d transition-all duration-500
40:         hover:rotate-y-12 hover:rotate-x-6
41:         bg-zinc-900 border border-white/10 rounded-2xl
42:         p-4 @md:p-8 @lg:p-12
43:       ">
44:         <div className="text-zinc-400 @md:text-lg @lg:text-2xl font-medium">
45:           Responsive to Parent
46:         </div>
47:         
48:         <div className="mt-4 h-1 bg-neon shadow-[0_0_15px_var(--color-neon)]" />
49:         
50:         <div className="mt-8 grid grid-cols-1 @md:grid-cols-3 gap-4">
51:           <div className="aspect-square bg-white/5 rounded-lg" />
52:           <div className="aspect-square bg-white/5 rounded-lg" />
53:           <div className="aspect-square bg-white/5 rounded-lg" />
54:         </div>
55:       </div>
56:     </div>
57:   )
58: }
59: ```
60: 
61: ## Table of Contents & Detailed Guides
62: 
63: ### 1. [Migration from v3 to v4](./references/1-migration.md) — **CRITICAL**
64: - Automated upgrade tool (`npx @tailwindcss/upgrade`)
65: - Manual migration: migrate configuration to CSS and retain necessary legacy configuration with `@config`
66: - PostCSS vs. Lightning CSS integration
67: 
68: ### 2. [The @theme Block & Design Systems](./references/2-design-system.md) — **CRITICAL**
69: - Defining colors, fonts, and spacing tokens
70: - Overriding vs. Extending the default theme
71: - Using CSS variables (`var(--color-*)`) instead of `theme()`
72: 
73: ### 3. [Advanced Layout & Container Queries](./references/3-layout-and-containers.md) — **HIGH**
74: - Native Container Query variants (`@md:`, `@lg:`)
75: - Complex Grid configurations with dynamic variables
76: - 3D Transforms and Perspective
77: 
78: ### 4. [Custom Utilities & @utility](./references/4-custom-utilities.md) — **MEDIUM**
79: - The new `@utility` directive syntax
80: - Handling functional/dynamic values in custom classes
81: - Avoiding arbitrary values with local theme variables
82: 
83: ## Quick Reference: The "Do's" and "Don'ts"
84: 
85: | **Don't** | **Do** |
86: | :--- | :--- |
87: | `tailwind.config.js` | `@theme { ... }` in CSS |
88: | `@tailwind base; @tailwind components;` | `@import "tailwindcss";` |
89: | `theme('colors.brand')` | `var(--color-brand)` |
90: | `arbitrary-vals-[123px]` | Define in `@theme` or local `--variable` |
91: | `npm install @tailwindcss/container-queries` | Use native `@md:` variants |
92: | Assuming the compiler resolves conflicting class strings | Use explicit variant composition or a version-compatible `tailwind-merge` where needed |
93: 
94: ---
95: *Optimized for Tailwind CSS 4.0+ and Lightning CSS.*
96: *Updated: January 22, 2026 - 14:59*
````

## File: tailwind/references/build-and-migration.md
````markdown
 1: # Build and migration
 2: 
 3: ## Find the compilation path
 4: 
 5: - Use the host's established v4 integration. Vite can use `@tailwindcss/vite`, PostCSS uses `@tailwindcss/postcss`, and the standalone CLI comes from `@tailwindcss/cli`. Load the main stylesheet containing `@import "tailwindcss";` in each independent consumer that needs it.
 6: - Tailwind detects candidate text in source files. Keep complete class names in variant maps or static markup. For truly runtime values, use a static utility with a CSS variable and set the validated value through the existing style API.
 7: - Check the compiler working directory and source inclusion. Use `source("…")` on the Tailwind import to set the automatic scan base, or `@source "…";` to include a specific source directory relative to the stylesheet, such as an otherwise excluded workspace or dependency. Choose whether a shared library ships compiled CSS or expects the consumer to scan its source.
 8: - On v4 minors that support it, use a narrow `@source inline("…");` declaration for candidates unavailable as source text. Prefer explicit static candidates when practical. Confirm the selector in the built stylesheet, then inspect the loaded styles and computed value.
 9: 
10: ## Upgrade to v4
11: 
12: 1. Confirm target browser support and review the official upgrade guide. If using the upgrade tool, run it in an isolated branch with its required Node version and inspect its changes.
13: 2. Move to the appropriate v4 integration and CSS entry point. Port theme extensions and source paths to CSS-first directives. Retain a prior JavaScript config through explicit `@config` only while needed for migration. Audit plugins individually and use `@plugin` for compatible plugins that remain necessary. Confirm settings unsupported by the compatibility bridge are translated.
14: 3. Compare rendered defaults in the upgraded build. Check border colors, ring width and color, shadows, radii, Preflight, important modifiers, and stacked variant order against the guide. Check scoped stylesheet access to the new theme and utilities.
15: 4. Run the project build, inspect emitted CSS and source coverage, and verify normal app, package, and Storybook entry points where applicable.
16: 
17: Official references [Upgrade guide](https://tailwindcss.com/docs/upgrade-guide) and [Source detection](https://tailwindcss.com/docs/detecting-classes-in-source-files).
````

## File: tailwind/references/themes-and-tokens.md
````markdown
1: # Themes and tokens
2: 
3: - Define theme variables at the top level with `@theme` when the value should create or configure utilities or variants. Use namespaces such as `--color-*`, `--font-*`, `--text-*`, `--radius-*`, `--breakpoint-*`, and `--container-*`. Use ordinary CSS custom properties for values that need no generated utility.
4: - Separate palette values from semantic roles such as background, foreground, surface, border, and focus. Set runtime roles in `:root` and override them under the selected theme scope. Use `@theme inline` for aliases to runtime variables so the generated utility references the runtime variable where it is used.
5: - Extend the default theme by adding named variables. Reset a namespace only when the design system intentionally replaces it. Check the resulting utilities and existing consumers after a reset. Preserve consistent breakpoint units for predictable ordering.
6: - For shadcn/ui, match the local component token names, theme selectors, and color format. If a variable holds a full CSS color, reference it directly. If it holds legacy color channels, convert the token representation or wrap it in a compatible color function. Test opacity modifiers with real computed styles. Keep optional animation imports only when installed and used.
7: - Let semantic theme values handle role changes. Use `dark:` for differences that need distinct utilities. When the app controls theme via a class or data attribute, align the custom variant selector with the actual theme scope. Verify initial render, persisted theme, contrast, and focus indication.
8: 
9: Official references [Theme variables](https://tailwindcss.com/docs/theme) and [Dark mode](https://tailwindcss.com/docs/dark-mode).
````

## File: tailwind/references/utilities-and-layout.md
````markdown
 1: # Utilities and layout
 2: 
 3: - Use unprefixed utilities for the baseline and viewport variants for page-level changes. Use a parent `@container` and a descendant query variant such as `@md:grid-cols-2` when component layout depends on its container width. Name containers when descendants must target a specific ancestor. Check a narrow container on a wide viewport.
 4: - Use theme-backed utilities for repeated design values and arbitrary values for isolated exceptions. For state-dependent behavior use supported variants such as `focus-visible:`, `disabled:`, `motion-reduce:`, and data or ARIA variants as appropriate. Check interactions with a keyboard and a pointer.
 5: - Register reusable, variant-aware rules with `@utility`. Use functional utilities when the supported inputs map cleanly to CSS values and validate the installed minor's `--value()` syntax. Use `@custom-variant` for reusable selector conditions and `@variant` to apply a variant inside CSS.
 6: - Use plain CSS or an appropriate layer for component-specific rules and generated or rich-text markup. Consider specificity, layer order, variants, and stylesheet order before adding overrides. The order of utilities in an HTML class attribute does not determine their CSS precedence.
 7: - Use `@apply` when a CSS integration requires composed declarations. In separately compiled CSS modules or component style blocks, add `@reference` to the app stylesheet when the block needs its custom definitions without emitting them again.
 8: - For modern utility families such as 3D transforms, subgrid, or newer variants, check the installed minor and browser requirements. Inspect computed styles when a candidate is valid but the browser or container cannot activate it.
 9: 
10: Official references [Responsive design](https://tailwindcss.com/docs/responsive-design) and [Functions and directives](https://tailwindcss.com/docs/functions-and-directives).
````

## File: tailwind/README.md
````markdown
 1: # Tailwind Master Skill
 2: 
 3: Install the `tailwind/` folder as a single skill using the host's supported skill import mechanism. `SKILL.md` is the sole discoverable entry point; `guides/*/GUIDE.md` are internal routes, not separately installed skills.
 4: 
 5: The six specialist guides retain their original resources. The former new-features guide is integrated into Patterns. The master references, assets, and agent configuration are retained. Advanced Layouts is integrated from the supplied tailwindcss-advanced-layouts source with targeted v4 and accessibility corrections. The duplicate implementation playbook is represented by its existing canonical copy.
 6: 
 7: ## Optional documentation snapshot
 8: 
 9: From the skill root, after reviewing and accepting the upstream license, run:
10: 
11: ```sh
12: python guides/tailwind-v4-docs/scripts/sync_tailwind_docs.py --accept-docs-license
13: ```
14: 
15: The snapshot is not bundled. `--local-repo` reads a committed ref in a temporary checkout and does not reset or switch the supplied repository. Refresh the local source yourself if needed. Keep the generated snapshot local.
16: 
17: See [the master router](SKILL.md) for all routes and resources.
````

## File: tailwind/SKILL.md
````markdown
 1: ---
 2: name: tailwind
 3: description: Implement, review, and debug Tailwind CSS v4. Use for CSS-first configuration, Vite or PostCSS setup, source detection, shared design tokens and shadcn/ui themes, dark mode, responsive and container-query layouts, custom utilities and variants, scoped CSS, and upgrades to Tailwind CSS v4. Also use for component design systems, theme-provider setup, advanced utilities, complex grid and flex layouts, masonry, sticky positioning, scroll snap, print layouts, accessibility checks, and official documentation lookup.
 4: ---
 5: 
 6: # Tailwind
 7: 
 8: 1. Identify the installed v4 minor, styling entry point, build integration, and affected app or package. Trace which stylesheet actually reaches the page, Storybook preview, or library consumer. Check the pinned version before using a directive, utility, or variant introduced in a later v4 minor.
 9: 2. Classify the problem. Missing generated selectors indicate a candidate detection or compiler configuration issue. Generated CSS with no visual effect calls for inspecting stylesheet delivery, active variant conditions, the cascade, and resolved theme variables.
10: 3. Use the existing semantic tokens and v4 utilities. Keep candidates statically discoverable. Add a theme token for a shared design role, a custom utility for reusable variant-aware behavior, or plain CSS for a local rule. For reusable layouts, choose between a viewport and container query based on what controls the available space.
11: 4. Verify the production CSS output and the rendered component through the normal entry point. Check representative widths, themes, keyboard focus, and any package or Storybook consumers affected. State which checks ran.
12: 
13: | Task | Reference |
14: | --- | --- |
15: | Installation, missing classes, monorepos, and upgrade to v4 | [Build and migration](references/build-and-migration.md) |
16: | CSS-first tokens, semantic aliases, shadcn/ui, and dark mode | [Themes and tokens](references/themes-and-tokens.md) |
17: | Responsive layouts, utilities and variants, cascade, and scoped CSS | [Utilities and layout](references/utilities-and-layout.md) |
18: | Copyable v4 stylesheet illustrating semantic tokens and class-driven dark mode | [Theme example](assets/theme.css) |
19: 
20: ## Specialist routing
21: 
22: Choose the primary route based on task intent. Read only the relevant guide and linked resources; combine routes when needed. The master workflow and actual installed version take precedence over generalized specialist advice.
23: 
24: | Task | Specialist guide |
25: | --- | --- |
26: | shadcn/ui theming, dark mode, theme providers and migration assets | [Theme Builder](guides/tailwind-theme-builder/GUIDE.md) |
27: | Responsive layouts, container queries, utility composition, new features and accessibility | [Patterns](guides/tailwind-patterns/GUIDE.md) |
28: | Complex Grid/Flexbox, subgrid, masonry, sticky positioning, scroll snap, full-bleed, logical spacing and print layouts | [Advanced Layouts](guides/tailwind-advanced-layouts/GUIDE.md) |
29: | Advanced CSS-first configuration, migrations, custom utilities and variants | [v4 Expert](guides/tailwind-v4-expert/GUIDE.md) |
30: | Official documentation, version-specific questions and snapshot synchronization | [v4 Docs](guides/tailwind-v4-docs/GUIDE.md) |
31: | Shared tokens, component variants and production component libraries | [Design System](guides/tailwind-design-system/GUIDE.md) |
32: 
33: ## Supporting resources
34: 
35: - [implementation-playbook.md](guides/tailwind-design-system/resources/implementation-playbook.md) — tailwind-design-system.
36: - [components.json](guides/tailwind-theme-builder/assets/components.json) — tailwind-theme-builder.
37: - [index.css](guides/tailwind-theme-builder/assets/index.css) — tailwind-theme-builder.
38: - [theme-provider.tsx](guides/tailwind-theme-builder/assets/theme-provider.tsx) — tailwind-theme-builder.
39: - [tsconfig.app.json](guides/tailwind-theme-builder/assets/tsconfig.app.json) — tailwind-theme-builder.
40: - [utils.ts](guides/tailwind-theme-builder/assets/utils.ts) — tailwind-theme-builder.
41: - [vite.config.ts](guides/tailwind-theme-builder/assets/vite.config.ts) — tailwind-theme-builder.
42: - [migration-guide.md](guides/tailwind-theme-builder/references/migration-guide.md) — tailwind-theme-builder.
43: - [docs-source.txt](guides/tailwind-v4-docs/references/docs-source.txt) — tailwind-v4-docs.
44: - [engineering-playbook.md](guides/tailwind-v4-docs/references/engineering-playbook.md) — tailwind-v4-docs.
45: - [gotchas.md](guides/tailwind-v4-docs/references/gotchas.md) — tailwind-v4-docs.
46: - [sync_tailwind_docs.py](guides/tailwind-v4-docs/scripts/sync_tailwind_docs.py) — tailwind-v4-docs.
47: - [1-migration.md](guides/tailwind-v4-expert/references/1-migration.md) — tailwind-v4-expert.
48: - [2-design-system.md](guides/tailwind-v4-expert/references/2-design-system.md) — tailwind-v4-expert.
49: - [3-layout-and-containers.md](guides/tailwind-v4-expert/references/3-layout-and-containers.md) — tailwind-v4-expert.
50: - [4-custom-utilities.md](guides/tailwind-v4-expert/references/4-custom-utilities.md) — tailwind-v4-expert.
51: 
52: The official docs snapshot is optional and generated locally only with explicit license acceptance. Do not distribute generated snapshot content with the skill. Use bundled engineering guidance if initialization is unavailable, and distinguish it from current official documentation.
````
