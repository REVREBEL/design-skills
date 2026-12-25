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
- Files matching these patterns are excluded: *.test.ts, docs/**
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
assets/
  color-token-inspector.html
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

## File: agents/openai.yaml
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

## File: assets/color-token-inspector.html
````html
   1: <!DOCTYPE html>
   2: <html lang="en">
   3: <head>
   4:   <meta charset="UTF-8" />
   5:   <meta name="viewport" content="width=device-width, initial-scale=1.0" />
   6:   <title>CSS Color & Variable Map Inspector</title>
   7:   <script src="https://cdn.tailwindcss.com"></script>
   8:   <link rel="preconnect" href="https://fonts.googleapis.com" />
   9:   <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  10:   <link
  11:     href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap"
  12:     rel="stylesheet"
  13:   />
  14:   <script>
  15:     tailwind.config = {
  16:       theme: {
  17:         extend: {
  18:           fontFamily: {
  19:             sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
  20:             mono: ['"JetBrains Mono"', 'ui-monospace', 'SFMono-Regular', 'monospace'],
  21:           },
  22:         },
  23:       },
  24:     };
  25:   </script>
  26:   <style>
  27:     html {
  28:       scroll-behavior: smooth;
  29:     }
  30: 
  31:     /* Checkerboard pattern for visualizing transparent & color-mix alpha swatches */
  32:     .swatch-checker {
  33:       background-image:
  34:         linear-gradient(45deg, #e4e4e7 25%, transparent 25%),
  35:         linear-gradient(-45deg, #e4e4e7 25%, transparent 25%),
  36:         linear-gradient(45deg, transparent 75%, #e4e4e7 75%),
  37:         linear-gradient(-45deg, transparent 75%, #e4e4e7 75%);
  38:       background-size: 12px 12px;
  39:       background-position: 0 0, 0 6px, 6px -6px, -6px 0;
  40:       background-color: #ffffff;
  41:     }
  42: 
  43:     /* Hidden sandbox where live CSS variables are injected for native browser resolution */
  44:     #css-probe-sandbox {
  45:       position: fixed;
  46:       top: -9999px;
  47:       left: -9999px;
  48:       width: 1px;
  49:       height: 1px;
  50:       overflow: hidden;
  51:       pointer-events: none;
  52:       visibility: hidden;
  53:     }
  54:   </style>
  55: </head>
  56: <body class="bg-zinc-50 text-zinc-900 font-sans antialiased min-h-screen">
  57: 
  58:   <style id="injected-token-styles"></style>
  59:   <div id="css-probe-sandbox" aria-hidden="true"></div>
  60: 
  61: 
  62:   <div
  63:     id="toast"
  64:     role="status"
  65:     aria-live="polite"
  66:     class="fixed bottom-20 right-5 z-50 pointer-events-none opacity-0 translate-y-2 transition-all duration-200 bg-zinc-900 text-white text-xs font-medium px-4 py-2.5 rounded-xl shadow-lg border border-zinc-700 flex items-center gap-2 max-w-sm"
  67:   >
  68:     <span id="toast-icon" class="shrink-0 flex items-center justify-center text-white"></span>
  69:     <span id="toast-message">Copied to clipboard</span>
  70:   </div>
  71: 
  72: 
  73:   <button
  74:     id="btn-scroll-top"
  75:     type="button"
  76:     aria-label="Scroll to top"
  77:     title="Back to top"
  78:     class="fixed bottom-5 right-5 z-40 w-11 h-11 rounded-full bg-zinc-900 hover:bg-zinc-800 active:scale-95 text-white border border-zinc-700 shadow-lg flex items-center justify-center transition-all duration-200 opacity-0 translate-y-2 pointer-events-none cursor-pointer focus:outline-none focus:ring-2 focus:ring-zinc-900 focus:ring-offset-2"
  79:   >
  80:     <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
  81:       <path d="m18 15-6-6-6 6"></path>
  82:     </svg>
  83:   </button>
  84: 
  85: 
  86:   <header class="sticky top-0 z-30 bg-white/90 backdrop-blur-md border-b border-zinc-200">
  87:     <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
  88:       <div class="min-w-0">
  89:         <div class="flex items-center gap-2.5">
  90:           <div class="w-8 h-8 rounded-lg bg-zinc-900 text-white flex items-center justify-center shrink-0">
  91:             <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
  92:               <circle cx="13.5" cy="6.5" r=".5" fill="currentColor"></circle>
  93:               <circle cx="17.5" cy="10.5" r=".5" fill="currentColor"></circle>
  94:               <circle cx="8.5" cy="7.5" r=".5" fill="currentColor"></circle>
  95:               <circle cx="6.5" cy="12.5" r=".5" fill="currentColor"></circle>
  96:               <path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.926 0 1.648-.746 1.648-1.688 0-.437-.18-.835-.437-1.125-.29-.289-.438-.652-.438-1.125a1.64 1.64 0 0 1 1.668-1.668h1.996c3.051 0 5.555-2.503 5.555-5.554C21.965 6.012 17.461 2 12 2z"></path>
  97:             </svg>
  98:           </div>
  99:           <div>
 100:             <h1 class="text-lg font-semibold tracking-tight text-zinc-900 leading-tight">
 101:               CSS Token &amp; Color Variable Inspector
 102:             </h1>
 103:             <p class="text-xs text-zinc-500">
 104:               Live browser-computed OKLCH &amp; <code class="font-mono text-zinc-700">color-mix()</code> resolution across 3 CSS layers
 105:             </p>
 106:           </div>
 107:         </div>
 108:       </div>
 109: 
 110: 
 111:       <nav aria-label="File sections" class="flex flex-wrap items-center gap-1.5">
 112:         <a
 113:           href="#section-master"
 114:           class="px-3 py-1.5 text-xs font-medium rounded-lg bg-zinc-100 hover:bg-zinc-200 text-zinc-800 border border-zinc-200/80 transition-colors flex items-center gap-1.5"
 115:         >
 116:           <svg class="w-3.5 h-3.5 text-zinc-600 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
 117:             <rect width="7" height="7" x="3" y="3" rx="1"></rect>
 118:             <rect width="7" height="7" x="14" y="3" rx="1"></rect>
 119:             <rect width="7" height="7" x="14" y="14" rx="1"></rect>
 120:             <rect width="7" height="7" x="3" y="14" rx="1"></rect>
 121:           </svg>
 122:           <span>1. Master</span>
 123:           <span id="nav-count-master" class="font-mono text-[11px] text-zinc-500 tabular-nums">0</span>
 124:         </a>
 125:         <a
 126:           href="#section-theme"
 127:           class="px-3 py-1.5 text-xs font-medium rounded-lg bg-zinc-100 hover:bg-zinc-200 text-zinc-800 border border-zinc-200/80 transition-colors flex items-center gap-1.5"
 128:         >
 129:           <svg class="w-3.5 h-3.5 text-zinc-600 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
 130:             <path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"></path>
 131:             <path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"></path>
 132:             <path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"></path>
 133:           </svg>
 134:           <span>2. Theme</span>
 135:           <span id="nav-count-theme" class="font-mono text-[11px] text-zinc-500 tabular-nums">0</span>
 136:         </a>
 137:         <a
 138:           href="#section-utilities"
 139:           class="px-3 py-1.5 text-xs font-medium rounded-lg bg-zinc-100 hover:bg-zinc-200 text-zinc-800 border border-zinc-200/80 transition-colors flex items-center gap-1.5"
 140:         >
 141:           <svg class="w-3.5 h-3.5 text-zinc-600 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
 142:             <path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"></path>
 143:             <path d="m3.3 7 8.7 5 8.7-5"></path>
 144:             <path d="M12 22V12"></path>
 145:           </svg>
 146:           <span>3. Components</span>
 147:           <span id="nav-count-utilities" class="font-mono text-[11px] text-zinc-500 tabular-nums">0</span>
 148:         </a>
 149:       </nav>
 150:     </div>
 151:   </header>
 152: 
 153:   <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 space-y-8">
 154: 
 155:     <section class="bg-white border border-zinc-200 rounded-2xl p-5 shadow-xs space-y-4">
 156:       <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2">
 157:         <div>
 158:           <h2 class="text-sm font-semibold text-zinc-900">CSS Source Files</h2>
 159:           <p class="text-xs text-zinc-500 mt-0.5">
 160:             Enter relative/URL paths (when running on a local dev server) or browse local <code class="font-mono">.css</code> files directly.
 161:           </p>
 162:         </div>
 163:         <div class="flex flex-wrap items-center gap-2">
 164:           <button
 165:             id="btn-load-demo"
 166:             type="button"
 167:             class="px-3.5 py-2 text-xs font-medium rounded-xl border border-zinc-200 bg-zinc-50 hover:bg-zinc-100 text-zinc-700 transition-colors cursor-pointer"
 168:           >
 169:             Load Attached Demo
 170:           </button>
 171:           <button
 172:             id="btn-load-paths"
 173:             type="button"
 174:             class="px-4 py-2 text-xs font-semibold rounded-xl bg-zinc-900 hover:bg-zinc-800 text-white transition-colors shadow-xs cursor-pointer flex items-center gap-1.5"
 175:           >
 176:             <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
 177:               <path d="M21 12a9 9 0 0 0-9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"></path>
 178:               <path d="M3 3v5h5"></path>
 179:               <path d="M3 12a9 9 0 0 0 9 9 9.75 9.75 0 0 0 6.74-2.74L21 16"></path>
 180:               <path d="M16 16h5v5"></path>
 181:             </svg>
 182:             Load &amp; Map from Paths
 183:           </button>
 184:         </div>
 185:       </div>
 186: 
 187: 
 188:       <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">
 189: 
 190:         <div class="border border-zinc-200 rounded-xl p-3.5 bg-zinc-50/60 space-y-2">
 191:           <div class="flex items-center justify-between gap-2">
 192:             <label for="path-master" class="text-xs font-semibold text-zinc-900 flex items-center gap-1.5">
 193:               <svg class="w-3.5 h-3.5 text-zinc-600 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
 194:                 <rect width="7" height="7" x="3" y="3" rx="1"></rect>
 195:                 <rect width="7" height="7" x="14" y="3" rx="1"></rect>
 196:                 <rect width="7" height="7" x="14" y="14" rx="1"></rect>
 197:                 <rect width="7" height="7" x="3" y="14" rx="1"></rect>
 198:               </svg>
 199:               1. Master Color File
 200:             </label>
 201:             <span id="status-master" class="text-[11px] font-mono text-zinc-500 inline-flex items-center gap-1">Demo loaded</span>
 202:           </div>
 203:           <div class="flex items-center gap-1.5">
 204:             <input
 205:               id="path-master"
 206:               type="text"
 207:               value="./src/styles/colors.css"
 208:               placeholder="./colors.css"
 209:               class="flex-1 min-w-0 bg-white border border-zinc-300 rounded-lg px-2.5 py-1.5 text-xs font-mono text-zinc-800 focus:outline-none focus:ring-2 focus:ring-zinc-900/20 focus:border-zinc-500"
 210:             />
 211:             <label
 212:               class="shrink-0 px-2.5 py-1.5 text-xs font-medium rounded-lg border border-zinc-300 bg-white hover:bg-zinc-100 text-zinc-700 cursor-pointer transition-colors"
 213:               title="Pick local CSS file"
 214:             >
 215:               Browse
 216:               <input id="file-master" type="file" accept=".css,text/css" class="hidden" />
 217:             </label>
 218:           </div>
 219:         </div>
 220: 
 221: 
 222:         <div class="border border-zinc-200 rounded-xl p-3.5 bg-zinc-50/60 space-y-2">
 223:           <div class="flex items-center justify-between gap-2">
 224:             <label for="path-theme" class="text-xs font-semibold text-zinc-900 flex items-center gap-1.5">
 225:               <svg class="w-3.5 h-3.5 text-zinc-600 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
 226:                 <path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"></path>
 227:                 <path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"></path>
 228:                 <path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"></path>
 229:               </svg>
 230:               2. Theme File (index.css)
 231:             </label>
 232:             <span id="status-theme" class="text-[11px] font-mono text-zinc-500 inline-flex items-center gap-1">Demo loaded</span>
 233:           </div>
 234:           <div class="flex items-center gap-1.5">
 235:             <input
 236:               id="path-theme"
 237:               type="text"
 238:               value="./src/styles/index.css"
 239:               placeholder="./index.css"
 240:               class="flex-1 min-w-0 bg-white border border-zinc-300 rounded-lg px-2.5 py-1.5 text-xs font-mono text-zinc-800 focus:outline-none focus:ring-2 focus:ring-zinc-900/20 focus:border-zinc-500"
 241:             />
 242:             <label
 243:               class="shrink-0 px-2.5 py-1.5 text-xs font-medium rounded-lg border border-zinc-300 bg-white hover:bg-zinc-100 text-zinc-700 cursor-pointer transition-colors"
 244:               title="Pick local CSS file"
 245:             >
 246:               Browse
 247:               <input id="file-theme" type="file" accept=".css,text/css" class="hidden" />
 248:             </label>
 249:           </div>
 250:         </div>
 251: 
 252: 
 253:         <div class="border border-zinc-200 rounded-xl p-3.5 bg-zinc-50/60 space-y-2">
 254:           <div class="flex items-center justify-between gap-2">
 255:             <label for="path-utilities" class="text-xs font-semibold text-zinc-900 flex items-center gap-1.5">
 256:               <svg class="w-3.5 h-3.5 text-zinc-600 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
 257:                 <path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"></path>
 258:                 <path d="m3.3 7 8.7 5 8.7-5"></path>
 259:                 <path d="M12 22V12"></path>
 260:               </svg>
 261:               3. Component File (utilities.css)
 262:             </label>
 263:             <span id="status-utilities" class="text-[11px] font-mono text-zinc-500 inline-flex items-center gap-1">Demo loaded</span>
 264:           </div>
 265:           <div class="flex items-center gap-1.5">
 266:             <input
 267:               id="path-utilities"
 268:               type="text"
 269:               value="./src/styles/utilities.css"
 270:               placeholder="./utilities.css"
 271:               class="flex-1 min-w-0 bg-white border border-zinc-300 rounded-lg px-2.5 py-1.5 text-xs font-mono text-zinc-800 focus:outline-none focus:ring-2 focus:ring-zinc-900/20 focus:border-zinc-500"
 272:             />
 273:             <label
 274:               class="shrink-0 px-2.5 py-1.5 text-xs font-medium rounded-lg border border-zinc-300 bg-white hover:bg-zinc-100 text-zinc-700 cursor-pointer transition-colors"
 275:               title="Pick local CSS file"
 276:             >
 277:               Browse
 278:               <input id="file-utilities" type="file" accept=".css,text/css" class="hidden" />
 279:             </label>
 280:           </div>
 281:         </div>
 282:       </div>
 283: 
 284: 
 285:       <div
 286:         id="loader-banner"
 287:         class="hidden rounded-xl border border-dashed border-zinc-400 bg-zinc-100 px-3.5 py-3 text-xs text-zinc-800"
 288:       ></div>
 289:     </section>
 290: 
 291: 
 292:     <section class="flex flex-col md:flex-row md:items-center justify-between gap-3 bg-white border border-zinc-200 rounded-2xl p-4 shadow-xs">
 293:       <div class="flex-1 relative">
 294:         <svg
 295:           class="w-4 h-4 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none"
 296:           viewBox="0 0 24 24"
 297:           fill="none"
 298:           stroke="currentColor"
 299:           stroke-width="2"
 300:         >
 301:           <circle cx="11" cy="11" r="8"></circle>
 302:           <path d="m21 21-4.3-4.3"></path>
 303:         </svg>
 304:         <input
 305:           id="search-input"
 306:           type="search"
 307:           placeholder="Filter by variable name, scope, raw value, or hex (e.g. --copper, primary, offer-theme)..."
 308:           class="w-full bg-zinc-50 border border-zinc-200 rounded-xl pl-9 pr-3 py-2 text-xs text-zinc-800 focus:outline-none focus:ring-2 focus:ring-zinc-900/15 focus:bg-white"
 309:         />
 310:       </div>
 311: 
 312:       <div class="flex flex-wrap items-center gap-2">
 313:         <label class="inline-flex items-center gap-2 px-3 py-2 rounded-xl border border-zinc-200 bg-zinc-50 text-xs font-medium text-zinc-700 cursor-pointer select-none">
 314:           <input id="toggle-theme-aliases" type="checkbox" checked class="rounded border-zinc-300 accent-zinc-900" />
 315:           <span>Show <code class="font-mono">@theme</code> aliases</span>
 316:         </label>
 317: 
 318:         <label class="inline-flex items-center gap-2 px-3 py-2 rounded-xl border border-zinc-200 bg-zinc-50 text-xs font-medium text-zinc-700 cursor-pointer select-none">
 319:           <input id="toggle-unresolved-only" type="checkbox" class="rounded border-zinc-300 accent-zinc-900" />
 320:           <svg class="w-3.5 h-3.5 text-zinc-600 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
 321:             <path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"></path>
 322:             <path d="M12 9v4"></path>
 323:             <path d="M12 17h.01"></path>
 324:           </svg>
 325:           <span>Unresolved only</span>
 326:           <span id="unresolved-badge" class="font-mono text-[11px] px-1.5 py-0.5 rounded-md bg-zinc-900 text-white hidden tabular-nums">0</span>
 327:         </label>
 328: 
 329:         <div class="inline-flex rounded-xl border border-zinc-200 bg-zinc-50 p-0.5" role="group" aria-label="View mode">
 330:           <button
 331:             id="view-grid"
 332:             type="button"
 333:             class="px-3 py-1.5 text-xs font-medium rounded-lg bg-white text-zinc-900 shadow-xs cursor-pointer"
 334:           >
 335:             Swatches
 336:           </button>
 337:           <button
 338:             id="view-table"
 339:             type="button"
 340:             class="px-3 py-1.5 text-xs font-medium rounded-lg text-zinc-600 hover:text-zinc-900 cursor-pointer"
 341:           >
 342:             Variable Map
 343:           </button>
 344:         </div>
 345:       </div>
 346:     </section>
 347: 
 348: 
 349:     <div id="sections-container" class="space-y-10 pb-16">
 350: 
 351:     </div>
 352:   </main>
 353: 
 354: 
 355:   <div
 356:     id="detail-modal"
 357:     class="fixed inset-0 z-40 hidden items-center justify-center p-4 bg-zinc-950/40 backdrop-blur-[2px]"
 358:     role="dialog"
 359:     aria-modal="true"
 360:     aria-labelledby="modal-token-name"
 361:   >
 362:     <div class="bg-white border border-zinc-200 rounded-2xl shadow-xl max-w-lg w-full overflow-hidden">
 363:       <div id="modal-swatch-banner" class="h-28 w-full swatch-checker relative border-b border-zinc-200">
 364:         <div id="modal-swatch-fill" class="absolute inset-0"></div>
 365:         <button
 366:           id="modal-close"
 367:           type="button"
 368:           aria-label="Close token details"
 369:           class="absolute top-3 right-3 w-8 h-8 rounded-lg bg-white/90 hover:bg-white text-zinc-800 shadow-sm flex items-center justify-center cursor-pointer"
 370:         >
 371:           <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
 372:             <path d="M18 6 6 18"></path>
 373:             <path d="m6 6 12 12"></path>
 374:           </svg>
 375:         </button>
 376:       </div>
 377:       <div class="p-5 space-y-4">
 378:         <div class="flex items-start justify-between gap-3">
 379:           <div class="min-w-0">
 380:             <p id="modal-scope-label" class="text-[11px] font-mono text-zinc-500 truncate"></p>
 381:             <h3 id="modal-token-name" class="text-base font-mono font-semibold text-zinc-900 break-all mt-0.5"></h3>
 382:           </div>
 383:           <button
 384:             id="modal-copy-var"
 385:             type="button"
 386:             class="shrink-0 px-3 py-1.5 text-xs font-medium rounded-lg bg-zinc-900 hover:bg-zinc-800 text-white cursor-pointer"
 387:           >
 388:             Copy var()
 389:           </button>
 390:         </div>
 391: 
 392:         <div class="grid grid-cols-2 gap-3 text-xs">
 393:           <div class="bg-zinc-50 border border-zinc-200 rounded-xl p-3">
 394:             <div class="text-[11px] text-zinc-500 mb-1">Computed Hex</div>
 395:             <div id="modal-hex" class="font-mono font-semibold text-zinc-900"></div>
 396:           </div>
 397:           <div class="bg-zinc-50 border border-zinc-200 rounded-xl p-3">
 398:             <div class="text-[11px] text-zinc-500 mb-1">Computed CSS</div>
 399:             <div id="modal-rgb" class="font-mono text-zinc-800 break-all"></div>
 400:           </div>
 401:         </div>
 402: 
 403:         <div class="bg-zinc-50 border border-zinc-200 rounded-xl p-3 text-xs space-y-1.5">
 404:           <div class="text-[11px] font-medium text-zinc-500">Declared Raw Value</div>
 405:           <code id="modal-raw" class="block font-mono text-zinc-800 break-all"></code>
 406:         </div>
 407: 
 408:         <div class="space-y-2">
 409:           <div class="text-[11px] font-semibold uppercase tracking-wider text-zinc-500">
 410:             Variable Resolution Chain
 411:           </div>
 412:           <div id="modal-chain" class="space-y-1.5 text-xs font-mono"></div>
 413:         </div>
 414:       </div>
 415:     </div>
 416:   </div>
 417: 
 418: 
 419: 
 420: 
 421: 
 422:   <script id="demo-master-css" type="text/plain">
 423: /* ============================================================================
 424:    1. FOUNDATION PALETTE
 425:    Raw brand shades belong here. Numeric shades map one-to-one into Tailwind.
 426:    ========================================================================= */
 427: 
 428: :root {
 429:   /* Mist */
 430:   --mist: var(--mist-500);
 431:   --mist-500: oklch(96.115% 0.00011 271.152);
 432: 
 433:   /* Ash */
 434:   --ash: var(--ash-500);
 435:   --ash-500: oklch(83.035% 0.01728 88.003);
 436: 
 437:   /* Paper */
 438:   --paper: var(--paper-500);
 439:   --paper-muted: var(--paper-100);
 440:   --paper-fade: var(--paper-300);
 441: 
 442:   --paper-50: oklch(100% 0 271.152);
 443:   --paper-100: oklch(99.7% 0 271.152);
 444:   --paper-200: oklch(99.4% 0 271.152);
 445:   --paper-300: oklch(98.8% 0 11.205);
 446:   --paper-400: oklch(98.5% 0 11.228);
 447:   --paper-500: oklch(98.2% 0 11.251);
 448:   --paper-600: oklch(94.6% 0 11.528);
 449:   --paper-700: oklch(90.7% 0 11.828);
 450:   --paper-800: oklch(87.0% 0 12.104);
 451:   --paper-900: oklch(83.0% 0 12.403);
 452:   --paper-950: oklch(79.2% 0 12.678);
 453: 
 454:   /* Alpine Linen */
 455:   --alpine-linen: var(--alpine-linen-500);
 456:   --alpine-linen-muted: var(--alpine-linen-50);
 457:   --alpine-linen-fade: var(--alpine-linen-200);
 458: 
 459:   --alpine-linen-50: oklch(95.529% 0.00689 88.611);
 460:   --alpine-linen-100: oklch(94.9% 0.00817 91.496);
 461:   --alpine-linen-200: oklch(94.073% 0.00854 84.498);
 462:   --alpine-linen-300: oklch(93.744% 0.00979 87.44);
 463:   --alpine-linen-400: oklch(93.441% 0.0098 87.44);
 464:   --alpine-linen-500: oklch(93.112% 0.01107 89.719);
 465:   --alpine-linen-600: oklch(86.11% 0.01001 87.449);
 466:   --alpine-linen-700: oklch(82.385% 0.01012 87.454);
 467:   --alpine-linen-800: oklch(78.852% 0.00991 93.626);
 468:   --alpine-linen-900: oklch(75.071% 0.00868 91.519);
 469:   --alpine-linen-950: oklch(71.325% 0.00788 80.616);
 470: 
 471:   /* Nude Ember */
 472:   --nude-ember: var(--nude-ember-500);
 473:   --nude-ember-muted: var(--nude-ember-50);
 474:   --nude-ember-fade: var(--nude-ember-200);
 475: 
 476:   --nude-ember-50: oklch(90.3% 0.0404 19.82);
 477:   --nude-ember-100: oklch(88.19% 0.0488 19.69);
 478:   --nude-ember-200: oklch(86.4% 0.0574 19.66);
 479:   --nude-ember-300: oklch(84.42% 0.0673 19.72);
 480:   --nude-ember-400: oklch(82.57% 0.075 19.82);
 481:   --nude-ember-500: oklch(80.63% 0.0853 20);
 482:   --nude-ember-600: oklch(74.58% 0.0785 20.09);
 483:   --nude-ember-700: oklch(68.39% 0.0716 20.19);
 484:   --nude-ember-800: oklch(61.96% 0.0632 20.32);
 485:   --nude-ember-900: oklch(55.46% 0.0559 20.51);
 486:   --nude-ember-950: oklch(48.8% 0.0482 18.95);
 487: 
 488:   /* Bandana Red */
 489:   --bandana-red: var(--bandana-red-500);
 490:   --bandana-red-muted: var(--bandana-red-50);
 491:   --bandana-red-fade: var(--bandana-red-200);
 492: 
 493:   --bandana-red-50: oklch(79.486% 0.07949 27.636);
 494:   --bandana-red-100: oklch(75.299% 0.09705 27.439);
 495:   --bandana-red-200: oklch(71.509% 0.11518 28.159);
 496:   --bandana-red-300: oklch(67.869% 0.13347 28.896);
 497:   --bandana-red-400: oklch(64.284% 0.15255 29.2);
 498:   --bandana-red-500: oklch(61.112% 0.16959 30.026);
 499:   --bandana-red-600: oklch(56.693% 0.15586 29.856);
 500:   --bandana-red-700: oklch(52.011% 0.1409 30.129);
 501:   --bandana-red-800: oklch(47.267% 0.12753 29.398);
 502:   --bandana-red-900: oklch(42.358% 0.11172 29.689);
 503:   --bandana-red-950: oklch(37.5% 0.09632 29.305);
 504: 
 505:   /* Oxblood */
 506:   --oxblood: var(--oxblood-500);
 507:   --oxblood-muted: var(--oxblood-50);
 508:   --oxblood-fade: var(--oxblood-200);
 509: 
 510:   --oxblood-50: oklch(69.448% 0.0434 356.823);
 511:   --oxblood-100: oklch(63.03% 0.0538 357.94);
 512:   --oxblood-200: oklch(56.52% 0.0649 359.03);
 513:   --oxblood-300: oklch(50.15% 0.075 1.01);
 514:   --oxblood-400: oklch(43.62% 0.0877 1.58);
 515:   --oxblood-500: oklch(37.2% 0.0993 4.1);
 516:   --oxblood-600: oklch(34.72% 0.0922 4.19);
 517:   --oxblood-700: oklch(32.17% 0.082 4.44);
 518:   --oxblood-800: oklch(29.63% 0.0748 3.29);
 519:   --oxblood-900: oklch(26.82% 0.0658 2.72);
 520:   --oxblood-950: oklch(24.3% 0.0559 3.66);
 521: 
 522:   /* Oxidized Teal */
 523:   --oxidized-teal: var(--oxidized-teal-500);
 524:   --oxidized-teal-muted: var(--oxidized-teal-50);
 525:   --oxidized-teal-fade: var(--oxidized-teal-200);
 526: 
 527:   --oxidized-teal-50: oklch(74.96% 0.041 214.65);
 528:   --oxidized-teal-100: oklch(69.79% 0.049 215.25);
 529:   --oxidized-teal-200: oklch(64.58% 0.0568 215.86);
 530:   --oxidized-teal-300: oklch(59.59% 0.0643 215.03);
 531:   --oxidized-teal-400: oklch(54.36% 0.0704 216.17);
 532:   --oxidized-teal-500: oklch(49.17% 0.0748 217.82);
 533:   --oxidized-teal-600: oklch(45.64% 0.0689 218.9);
 534:   --oxidized-teal-700: oklch(42.23% 0.0629 216.92);
 535:   --oxidized-teal-800: oklch(38.55% 0.0567 218.19);
 536:   --oxidized-teal-900: oklch(34.7% 0.0502 217.73);
 537:   --oxidized-teal-950: oklch(31.12% 0.0436 217.01);
 538: 
 539:   /* Lake Forest */
 540:   --lake-forest: var(--lake-forest-500);
 541:   --lake-forest-muted: var(--lake-forest-50);
 542:   --lake-forest-fade: var(--lake-forest-200);
 543: 
 544:   --lake-forest-50: oklch(66.287% 0.02518 157.442);
 545:   --lake-forest-100: oklch(58.922% 0.03132 158.234);
 546:   --lake-forest-200: oklch(51.426% 0.03691 157.484);
 547:   --lake-forest-300: oklch(43.692% 0.04288 156.575);
 548:   --lake-forest-400: oklch(35.974% 0.05097 154.703);
 549:   --lake-forest-500: oklch(27.726% 0.05667 152.427);
 550:   --lake-forest-600: oklch(25.984% 0.05193 152.019);
 551:   --lake-forest-700: oklch(24.195% 0.04646 153.471);
 552:   --lake-forest-800: oklch(22.733% 0.04333 152.355);
 553:   --lake-forest-900: oklch(20.876% 0.03769 154.41);
 554:   --lake-forest-950: oklch(19.003% 0.03243 154.093);
 555: 
 556:   /* Lodge Yellow */
 557:   --lodge-yellow: var(--lodge-yellow-500);
 558:   --lodge-yellow-muted: var(--lodge-yellow-50);
 559:   --lodge-yellow-fade: var(--lodge-yellow-200);
 560: 
 561:   --lodge-yellow-50: oklch(94.57% 0.091 96.98);
 562:   --lodge-yellow-100: oklch(93.48% 0.1072 96.52);
 563:   --lodge-yellow-200: oklch(92.62% 0.1232 96.73);
 564:   --lodge-yellow-300: oklch(91.5% 0.1367 96.68);
 565:   --lodge-yellow-400: oklch(90.73% 0.1485 96.52);
 566:   --lodge-yellow-500: oklch(89.78% 0.1586 95.79);
 567:   --lodge-yellow-600: oklch(82.97% 0.1461 95.69);
 568:   --lodge-yellow-700: oklch(75.93% 0.1333 96.09);
 569:   --lodge-yellow-800: oklch(68.83% 0.1195 95.91);
 570:   --lodge-yellow-900: oklch(61.53% 0.106 95.78);
 571:   --lodge-yellow-950: oklch(54.01% 0.0921 95.6);
 572: 
 573:   /* Whiskey Sour */
 574:   --whiskey-sour: var(--whiskey-sour-500);
 575:   --whiskey-sour-muted: var(--whiskey-sour-50);
 576:   --whiskey-sour-fade: var(--whiskey-sour-200);
 577: 
 578:   --whiskey-sour-50: oklch(91.803% 0.025 75.206);
 579:   --whiskey-sour-100: oklch(90.124% 0.03135 75.156);
 580:   --whiskey-sour-200: oklch(88.385% 0.03603 75.486);
 581:   --whiskey-sour-300: oklch(86.926% 0.0418 76.678);
 582:   --whiskey-sour-400: oklch(85.181% 0.0465 76.75);
 583:   --whiskey-sour-500: oklch(83.522% 0.0518 75.687);
 584:   --whiskey-sour-600: oklch(77.172% 0.04703 74.596);
 585:   --whiskey-sour-700: oklch(70.871% 0.04375 76.539);
 586:   --whiskey-sour-800: oklch(64.24% 0.03876 75.287);
 587:   --whiskey-sour-900: oklch(57.407% 0.03481 74.901);
 588:   --whiskey-sour-950: oklch(50.615% 0.03002 76.487);
 589: 
 590:   /* Copper */
 591:   --copper: var(--copper-500);
 592:   --copper-muted: var(--copper-50);
 593:   --copper-fade: var(--copper-200);
 594: 
 595:   --copper-50: oklch(76.71% 0.0458 46.64);
 596:   --copper-100: oklch(71.79% 0.0558 47.92);
 597:   --copper-200: oklch(66.98% 0.0666 47.2);
 598:   --copper-300: oklch(62.16% 0.0778 46.56);
 599:   --copper-400: oklch(57.36% 0.0894 45.9);
 600:   --copper-500: oklch(52.61% 0.1011 45.09);
 601:   --copper-600: oklch(48.82% 0.0933 44.32);
 602:   --copper-700: oklch(44.98% 0.0839 45.65);
 603:   --copper-800: oklch(41.04% 0.0757 44.72);
 604:   --copper-900: oklch(37.03% 0.0658 46.59);
 605:   --copper-950: oklch(32.87% 0.0571 45.42);
 606: 
 607:   /* Cowboy Umber */
 608:   --cowboy-umber: var(--cowboy-umber-500);
 609:   --cowboy-umber-muted: var(--cowboy-umber-50);
 610:   --cowboy-umber-fade: var(--cowboy-umber-200);
 611: 
 612:   --cowboy-umber-50: oklch(69.42% 0.0172 32.03);
 613:   --cowboy-umber-100: oklch(62.99% 0.0204 34.3);
 614:   --cowboy-umber-200: oklch(56.19% 0.0248 31.86);
 615:   --cowboy-umber-300: oklch(49.41% 0.0288 33.63);
 616:   --cowboy-umber-400: oklch(42.33% 0.0356 31.45);
 617:   --cowboy-umber-500: oklch(35.13% 0.0409 33.02);
 618:   --cowboy-umber-600: oklch(32.84% 0.0368 32.17);
 619:   --cowboy-umber-700: oklch(30.48% 0.033 33.88);
 620:   --cowboy-umber-800: oklch(28.22% 0.0307 35.32);
 621:   --cowboy-umber-900: oklch(25.8% 0.0263 34.53);
 622:   --cowboy-umber-950: oklch(23.32% 0.0217 33.36);
 623: 
 624:   /* Smoke */
 625:   --smoke: var(--smoke-500);
 626:   --smoke-muted: var(--smoke-50);
 627:   --smoke-fade: var(--smoke-200);
 628: 
 629:   --smoke-50: oklch(69.02% 0.0049 134.86);
 630:   --smoke-100: oklch(62.33% 0.0057 145.51);
 631:   --smoke-200: oklch(55.51% 0.0071 137.78);
 632:   --smoke-300: oklch(48.51% 0.0073 137.79);
 633:   --smoke-400: oklch(41.12% 0.0097 139.44);
 634:   --smoke-500: oklch(33.51% 0.0102 139.44);
 635:   --smoke-600: oklch(31.27% 0.0082 137.81);
 636:   --smoke-700: oklch(29.27% 0.0083 137.81);
 637:   --smoke-800: oklch(26.86% 0.007 145.38);
 638:   --smoke-900: oklch(24.77% 0.0071 145.36);
 639:   --smoke-950: oklch(22.35% 0.0049 145.41);
 640: }
 641: 
 642: @theme inline {
 643:   --color-*: initial;
 644:   --color-mist: var(--mist);
 645:   --color-ash: var(--ash);
 646:   --color-paper: var(--paper);
 647:   --color-paper-muted: var(--paper-muted);
 648:   --color-paper-fade: var(--paper-fade);
 649:   --color-alpine-linen: var(--alpine-linen);
 650:   --color-nude-ember: var(--nude-ember);
 651:   --color-bandana-red: var(--bandana-red);
 652:   --color-oxblood: var(--oxblood);
 653:   --color-oxidized-teal: var(--oxidized-teal);
 654:   --color-lake-forest: var(--lake-forest);
 655:   --color-lodge-yellow: var(--lodge-yellow);
 656:   --color-whiskey-sour: var(--whiskey-sour);
 657:   --color-copper: var(--copper);
 658:   --color-cowboy-umber: var(--cowboy-umber);
 659:   --color-smoke: var(--smoke);
 660: }
 661:   </script>
 662: 
 663:   <script id="demo-theme-css" type="text/plain">
 664: @theme inline {
 665:   --color-foreground: var(--foreground);
 666:   --color-background: var(--background);
 667:   --color-primary: var(--primary);
 668:   --color-primary-foreground: var(--primary-foreground);
 669:   --color-secondary: var(--secondary);
 670:   --color-secondary-foreground: var(--secondary-foreground);
 671:   --color-accent: var(--accent);
 672:   --color-accent-foreground: var(--accent-foreground);
 673:   --color-emphasis: var(--copper);
 674:   --color-emphasis-foreground: var(--alpine-linen);
 675:   --color-error: var(--bandana-red);
 676:   --color-error-foreground: var(--alpine-linen-muted);
 677:   --color-popover: var(--popover);
 678:   --color-popover-foreground: var(--popover-foreground);
 679:   --color-card: var(--card);
 680:   --color-card-foreground: var(--card-foreground);
 681:   --color-muted: var(--muted);
 682:   --color-muted-foreground: var(--muted-foreground);
 683:   --color-input: var(--input);
 684:   --color-input-foreground: var(--foreground);
 685:   --color-chart-1: var(--chart-1);
 686:   --color-chart-2: var(--chart-2);
 687:   --color-chart-3: var(--chart-3);
 688:   --color-chart-4: var(--chart-4);
 689:   --color-chart-5: var(--chart-5);
 690:   --color-ring: var(--ring);
 691:   --color-sidebar: var(--sidebar);
 692:   --color-sidebar-foreground: var(--sidebar-foreground);
 693:   --color-sidebar-primary: var(--sidebar-primary);
 694:   --color-sidebar-primary-foreground: var(--sidebar-primary-foreground);
 695:   --color-sidebar-accent: var(--sidebar-accent);
 696:   --color-sidebar-accent-foreground: var(--sidebar-accent-foreground);
 697:   --color-sidebar-border: var(--sidebar-border);
 698:   --color-sidebar-ring: var(--sidebar-ring);
 699:   --color-destructive: var(--destructive);
 700:   --color-destructive-foreground: var(--destructive-foreground);
 701:   --color-border: var(--border);
 702: }
 703: 
 704: :root {
 705:   --foreground: oklch(0.3569 0.0491 155.2226);
 706:   --background: oklch(0.8611 0.0101 87.4781);
 707: 
 708:   --primary: oklch(0.3569 0.0491 155.2226);
 709:   --primary-foreground: oklch(0.9311 0.0112 89.7258);
 710: 
 711:   --secondary: oklch(0.3351 0.0102 139.4366);
 712:   --secondary-foreground: oklch(0.9311 0.0112 89.7258);
 713: 
 714:   --accent: oklch(0.6974 0.0223 156.5999);
 715:   --accent-foreground: oklch(0.9311 0.0112 89.7258);
 716: 
 717:   --emphasis: var(--copper);
 718:   --emphasis-foreground: var(--alpine-linen);
 719: 
 720:   --error: var(--bandana-red);
 721:   --error-foreground: var(--alpine-linen-muted);
 722: 
 723:   --popover: oklch(0.9584 0.0029 84.5591);
 724:   --popover-foreground: oklch(0.3569 0.0491 155.2226);
 725: 
 726:   --card: oklch(0.946 0.0041 91.4475);
 727:   --card-foreground: oklch(0.3569 0.0491 155.2226);
 728: 
 729:   --muted: oklch(0.8611 0.0101 87.4781);
 730:   --muted-foreground: oklch(0.4638 0.0396 156.4351);
 731: 
 732:   --input: oklch(0.9584 0.0029 84.5591);
 733:   --input-foreground: oklch(0.3569 0.0491 155.2226);
 734: 
 735:   --chart-1: oklch(0.8978 0.1586 95.7864);
 736:   --chart-2: oklch(0.8063 0.0853 19.9987);
 737:   --chart-3: oklch(0.6111 0.1696 30.044);
 738:   --chart-4: oklch(0.4917 0.0748 217.824);
 739:   --chart-5: oklch(0.3513 0.0409 33.015);
 740: 
 741:   --ring: oklch(0.9859 0.0011 17.178);
 742: 
 743:   --sidebar: oklch(0.8893 0.0075 80.7199);
 744:   --sidebar-foreground: oklch(0.3569 0.0491 155.2226);
 745: 
 746:   --sidebar-primary: oklch(0.3569 0.0491 155.2226);
 747:   --sidebar-primary-foreground: oklch(0.9311 0.0112 89.7258);
 748: 
 749:   --sidebar-accent: oklch(0.9163 0.0058 84.5672);
 750:   --sidebar-accent-foreground: oklch(0.3569 0.0491 155.2226);
 751: 
 752:   --sidebar-border: oklch(0.3569 0.0491 155.2226);
 753:   --sidebar-ring: oklch(0.9726 0.0026 106.4485);
 754: 
 755:   --shadow-card: 0 4px 20px -2px var(--paper-700);
 756: 
 757:   --destructive: oklch(0.3513 0.0409 33.015);
 758:   --destructive-foreground: oklch(0.9851 0 0);
 759: 
 760:   --border: oklch(0.3569 0.0491 155.2226);
 761: 
 762:   /* Calendar date status colors. */
 763:   --calendar-date-foreground: var(--color-primary-foreground);
 764:   --calendar-date-muted-foreground: color-mix(in srgb, var(--color-primary-foreground) 45%, transparent);
 765:   --calendar-date-disabled-foreground: color-mix(in srgb, var(--color-primary-foreground) 20%, transparent);
 766:   --calendar-date-selected-bg: var(--button-primary-foreground);
 767:   --calendar-date-selected-foreground: var(--button-primary);
 768:   --calendar-date-range-bg: color-mix(in srgb, var(--color-emphasis) 10%, transparent);
 769:   --calendar-date-restricted-foreground: var(--color-emphasis);
 770:   --calendar-date-restricted-ring: color-mix(in srgb, var(--color-emphasis) 35%, transparent);
 771:   --calendar-date-hover-bg: var(--color-emphasis);
 772:   --calendar-date-hover-cell-bg: color-mix(in srgb, var(--color-primary-foreground) 10%, transparent);
 773:   --calendar-date-hover-foreground: var(--color-paper);
 774:   --calendar-date-rate-foreground: color-mix(in srgb, var(--color-primary-foreground) 65%, transparent);
 775:   --calendar-date-rate-unavailable-foreground: color-mix(in srgb, var(--color-primary-foreground) 30%, transparent);
 776:   --calendar-date-focus-ring: var(--color-emphasis);
 777:   --calendar-date-ring-offset-bg: var(--color-primary);
 778:   --calendar-tooltip-bg: var(--color-primary-foreground);
 779:   --calendar-tooltip-foreground: var(--color-primary);
 780: }
 781:   </script>
 782: 
 783:   <script id="demo-utilities-css" type="text/plain">
 784: :root {
 785:   --button-primary: var(--color-foreground);
 786:   --button-primary-foreground: var(--color-primary);
 787:   --color-button-primary-hover: oklch(58.922% 0.03132 158.234);
 788: 
 789:   --button-secondary: var(--secondary-foreground);
 790:   --button-secondary-foreground: var(--secondary);
 791:   --button-secondary-hover: color-mix(in srgb, var(--secondary-foreground) 50%, 50% black);
 792: 
 793:   --reference-button-secondary-hover: var(--button-secondary-hover);
 794: }
 795: 
 796: @theme {
 797:   --radius-btn-xs: 10px;
 798:   --radius-btn-sm: 12px;
 799:   --radius-btn: 14px;
 800:   --color-button-primary: oklch(98.2% 0.00 11.251);
 801:   --color-button-primary-foreground: oklch(27.726% 0.05667 152.427);
 802:   --color-button-primary-hover: oklch(58.922% 0.03132 158.234);
 803: 
 804:   --color-button-secondary: oklch(93.112% 0.01107 89.719);
 805:   --color-button-secondary-foreground: oklch(27.726% 0.05667 152.427);
 806:   --color-button-secondary-hover: oklch(94.9% 0.00817 91.496);
 807: }
 808: 
 809: @utility control-color-dark {
 810:   --bg: var(--lake-forest);
 811:   --fg: var(--paper);
 812:   --border: var(--lake-forest);
 813: }
 814: @utility control-color-light {
 815:   --bg: var(--paper);
 816:   --fg: var(--lake-forest);
 817:   --border: var(--paper);
 818: }
 819: @utility control-color-alpine-linen {
 820:   --bg: var(--alpine-linen);
 821:   --fg: var(--lake-forest);
 822:   --border: var(--alpine-linen-fade);
 823: }
 824: @utility control-color-cowboy-umber {
 825:   --bg: var(--cowboy-umber);
 826:   --fg: var(--alpine-linen);
 827:   --border: var(--cowboy-umber-fade);
 828: }
 829: @utility control-color-smoke {
 830:   --bg: var(--smoke);
 831:   --fg: var(--paper);
 832:   --border: var(--smoke-fade);
 833: }
 834: @utility control-color-lake-forest {
 835:   --bg: var(--lake-forest);
 836:   --fg: var(--alpine-linen);
 837:   --border: var(--lake-forest-fade);
 838: }
 839: @utility control-color-copper {
 840:   --bg: var(--copper);
 841:   --fg: var(--alpine-linen-200);
 842:   --border: var(--copper-fade);
 843: }
 844: @utility control-color-oxblood {
 845:   --bg: var(--oxblood);
 846:   --fg: var(--alpine-linen-200);
 847:   --border: var(--oxblood-fade);
 848: }
 849: @utility control-color-oxidized-teal {
 850:   --bg: var(--oxidized-teal);
 851:   --fg: var(--paper);
 852:   --border: var(--oxidized-teal-fade);
 853: }
 854: @utility control-color-bandana-red {
 855:   --bg: var(--bandana-red);
 856:   --fg: var(--paper);
 857:   --border: var(--bandana-red-fade);
 858: }
 859: @utility control-color-whiskey-sour {
 860:   --bg: var(--whiskey-sour);
 861:   --fg: var(--cowboy-umber);
 862:   --border: var(--whiskey-sour-fade);
 863: }
 864: @utility control-color-lodge-yellow {
 865:   --bg: var(--lodge-yellow);
 866:   --fg: var(--lake-forest);
 867:   --border: var(--lodge-yellow-fade);
 868: }
 869: @utility control-color-nude-ember {
 870:   --bg: var(--nude-ember);
 871:   --fg: var(--lake-forest);
 872:   --border: var(--nude-ember-fade);
 873: }
 874: @utility control-color-paper {
 875:   --bg: var(--paper);
 876:   --fg: var(--smoke);
 877:   --border: var(--smoke-fade);
 878: }
 879: 
 880: @utility focus-default {
 881:   --button-bg: var(--secondary);
 882:   --button-fg: var(--secondary-foreground);
 883:   --icon-bg: var(--secondary-foreground);
 884:   --icon-fg: var(--secondary);
 885:   --invert-bg: var(--secondary-foreground);
 886:   --invert-fg: var(--secondary);
 887: }
 888: @utility focus-hover {
 889:   --button-bg: var(--accent-foreground);
 890:   --button-fg: var(--accent);
 891:   --icon-bg: var(--accent);
 892:   --icon-fg: var(--accent-foreground);
 893:   --invert-bg: var(--accent-foreground);
 894:   --invert-fg: var(--muted-foreground);
 895: }
 896: @utility focus-active {
 897:   --button-bg: var(--accent);
 898:   --button-fg: var(--paper);
 899:   --icon-bg: var(--paper);
 900:   --icon-fg: var(--accent);
 901:   --invert-bg: var(--accent-foreground);
 902:   --invert-fg: var(--accent);
 903: }
 904: @utility focus-disabled {
 905:   --button-bg: transparent;
 906:   --button-fg: transparent;
 907:   --icon-bg: var(--secondary);
 908:   --icon-fg: var(--secondary-foreground);
 909:   --invert-bg: var(--alpine-linen-muted);
 910:   --invert-fg: var(--smoke-fade);
 911: }
 912: 
 913: @layer components {
 914:   [data-offer-theme="ride-easy"] {
 915:     --offer-bg: #ffffff;
 916:     --offer-border: var(--smoke);
 917:     --offer-fg: var(--smoke);
 918:     --rate-fg: var(--smoke);
 919:     --offer-eyebrow-color: var(--bandana-red);
 920:     --offer-accent: var(--smoke);
 921:     --offer-callout-bg: transparent;
 922:     --offer-callout-fg: transparent;
 923:     --offer-input-bg: var(--paper);
 924:     --offer-input-fg: var(--smoke);
 925:     --offer-error-fg: var(--bandana-red);
 926:     --panel-bg: #f2f2f2;
 927:     --panel-border: var(--smoke);
 928:     --ticket-bg: #ffffff;
 929:     --ticket-border: rgba(52, 56, 51, 0.12);
 930:     --text-primary: #221c18;
 931:     --text-secondary: #73716d;
 932:     --close-btn: var(--smoke);
 933:   }
 934: 
 935:   [data-offer-theme="plan-ahead"] {
 936:     --offer-bg: var(--mist);
 937:     --offer-border: var(--smoke);
 938:     --offer-fg: var(--black);
 939:     --rate-fg: var(--black);
 940:     --offer-eyebrow-color: var(--smoke);
 941:     --offer-accent: var(--smoke);
 942:     --offer-callout-bg: transparent;
 943:     --offer-callout-fg: transparent;
 944:     --offer-input-bg: #ffffff;
 945:     --offer-input-fg: var(--smoke);
 946:     --offer-error-fg: var(--oxblood);
 947:     --panel-bg: #f2f2f2;
 948:     --panel-border: var(--smoke);
 949:     --ticket-bg: #ffffff;
 950:     --ticket-border: rgba(52, 56, 51, 0.15);
 951:     --text-primary: #000000;
 952:     --text-secondary: #73716d;
 953:     --close-btn: var(--smoke);
 954:   }
 955: 
 956:   [data-offer-theme="stay-while"] {
 957:     --offer-bg: var(--smoke);
 958:     --offer-border: var(--alpine-linen);
 959:     --offer-fg: var(--alpine-linen);
 960:     --rate-fg: var(--alpine-linen);
 961:     --offer-eyebrow-color: var(--alpine-linen);
 962:     --offer-accent: var(--alpine-linen);
 963:     --offer-callout-bg: transparent;
 964:     --offer-callout-fg: transparent;
 965:     --offer-input-bg: var(--alpine-linen);
 966:     --offer-input-fg: var(--smoke);
 967:     --offer-error-fg: var(--whiskey-sour);
 968:     --panel-bg: #343833;
 969:     --panel-border: var(--alpine-linen);
 970:     --ticket-bg: #272b26;
 971:     --ticket-border: rgba(235, 232, 224, 0.25);
 972:     --text-primary: var(--alpine-linen);
 973:     --text-secondary: rgba(235, 232, 224, 0.72);
 974:     --close-btn: var(--alpine-linen);
 975:   }
 976: 
 977:   [data-offer-theme="sunup"] {
 978:     --offer-bg: var(--alpine-linen);
 979:     --offer-border: var(--copper);
 980:     --offer-fg: var(--copper);
 981:     --rate-fg: var(--copper);
 982:     --offer-eyebrow-color: var(--oxblood);
 983:     --offer-accent: var(--copper);
 984:     --offer-callout-bg: transparent;
 985:     --offer-callout-fg: transparent;
 986:     --offer-input-bg: #ffffff;
 987:     --offer-input-fg: var(--copper);
 988:     --offer-error-fg: var(--oxblood);
 989:     --panel-bg: var(--alpine-linen);
 990:     --panel-border: var(--copper);
 991:     --ticket-bg: #faf8f5;
 992:     --ticket-border: rgba(154, 86, 54, 0.25);
 993:     --text-primary: var(--oxblood);
 994:     --text-secondary: var(--copper);
 995:     --close-btn: var(--copper);
 996:   }
 997: 
 998:   [data-offer-theme="outfit"] {
 999:     --offer-bg: var(--lake-forest);
1000:     --offer-border: var(--nude-ember);
1001:     --offer-fg: var(--nude-ember);
1002:     --rate-fg: var(--nude-ember);
1003:     --offer-eyebrow-color: var(--nude-ember);
1004:     --offer-accent: var(--nude-ember);
1005:     --offer-callout-bg: var(--nude-ember);
1006:     --offer-callout-fg: var(--lake-forest);
1007:     --offer-input-bg: var(--alpine-linen);
1008:     --offer-input-fg: var(--lake-forest);
1009:     --offer-error-fg: var(--rose-200);
1010:     --panel-bg: var(--lake-forest);
1011:     --panel-border: var(--nude-ember);
1012:     --ticket-bg: #153c22;
1013:     --ticket-border: rgba(242, 170, 169, 0.25);
1014:     --text-primary: var(--alpine-linen);
1015:     --text-secondary: rgba(235, 232, 224, 0.75);
1016:     --close-btn: var(--nude-ember);
1017:   }
1018: }
1019: 
1020: .rc-page {
1021:   --rc-ink: var(--lake-forest);
1022:   --rc-paper: var(--paper);
1023:   --rc-free: var(--lake-forest-fade);
1024:   --rc-kept: var(--copper);
1025:   --rc-locked: var(--oxblood);
1026:   --rc-line: color-mix(in oklab, var(--lake-forest) 18%, transparent);
1027: }
1028: 
1029: .rc-production-page {
1030:   --rc-ink: var(--card-foreground, var(--foreground));
1031:   --rc-paper: var(--card, var(--background));
1032:   --rc-free: var(--muted-foreground, var(--foreground));
1033:   --rc-kept: var(--accent, var(--primary));
1034:   --rc-locked: var(--destructive, var(--bandana-red));
1035:   --rc-line: color-mix(in oklab, var(--border, var(--foreground)) 28%, transparent);
1036: }
1037: 
1038: @layer components {
1039:   [data-card-theme="paper"] {
1040:     --card-bg: var(--paper);
1041:     --card-border: var(--lake-forest);
1042:     --card-title: var(--lake-forest);
1043:     --card-text: var(--lake-forest);
1044:     --card-accent: var(--lake-forest-300);
1045:     --card-pill: var(--lake-forest-300);
1046:     --card-placeholder-text: color-mix(in srgb, var(--cowboy-umber) 45%, transparent);
1047:     --card-badge-bg: color-mix(in srgb, var(--lake-forest) 90%, transparent);
1048:     --card-badge-text: var(--paper);
1049:     --card-badge-icon: var(--nude-ember);
1050:     --card-focus-ring: var(--copper);
1051:   }
1052: 
1053:   [data-card-theme="copper"] {
1054:     --card-bg: var(--alpine-linen);
1055:     --card-border: var(--alpine-linen);
1056:     --card-title: var(--smoke);
1057:     --card-text: var(--smoke);
1058:     --card-accent: color-mix(in srgb, var(--smoke) 78%, black);
1059:     --card-pill: var(--smoke);
1060:     --card-placeholder-text: color-mix(in srgb, var(--smoke) 45%, transparent);
1061:     --card-badge-bg: color-mix(in srgb, var(--smoke) 90%, transparent);
1062:     --card-badge-text: var(--paper);
1063:     --card-badge-icon: var(--copper);
1064:     --card-focus-ring: var(--cowboy-umber);
1065:   }
1066: 
1067:   [data-card-theme="lake-forest"] {
1068:     --card-bg: var(--lake-forest);
1069:     --card-border: var(--lake-forest);
1070:     --card-title: var(--paper);
1071:     --card-text: var(--paper);
1072:     --card-accent: var(--alpine-linen);
1073:     --card-pill: var(--paper);
1074:     --card-placeholder-text: color-mix(in srgb, var(--paper) 45%, transparent);
1075:     --card-badge-bg: color-mix(in srgb, var(--paper) 90%, transparent);
1076:     --card-badge-text: var(--lake-forest);
1077:     --card-badge-icon: var(--lake-forest);
1078:     --card-focus-ring: var(--alpine-linen);
1079:   }
1080: }
1081:   </script>
1082: 
1083:   <script>
1084:     /**
1085:      * =========================================================================
1086:      * CSS TOKEN & COLOR VARIABLE INSPECTOR ENGINE
1087:      * =========================================================================
1088:      * 1. Parses 3 CSS files (Master Colors, Theme, Component/Utilities) into
1089:      *    scoped custom-property declarations.
1090:      * 2. Builds a unified global variable table (:root + @theme + @theme inline)
1091:      *    so cross-file references resolve accurately in the browser.
1092:      * 3. Resolves OKLCH, color-mix(), hex, rgb(), and var() chains natively
1093:      *    via a live DOM probe + 1x1 canvas pixel sampler.
1094:      */
1095:     const ICONS = {
1096:       master: `<svg class="w-4 h-4 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="7" height="7" x="3" y="3" rx="1"></rect><rect width="7" height="7" x="14" y="3" rx="1"></rect><rect width="7" height="7" x="14" y="14" rx="1"></rect><rect width="7" height="7" x="3" y="14" rx="1"></rect></svg>`,
1097:       theme: `<svg class="w-4 h-4 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"></path><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"></path><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"></path></svg>`,
1098:       utilities: `<svg class="w-4 h-4 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"></path><path d="m3.3 7 8.7 5 8.7-5"></path><path d="M12 22V12"></path></svg>`,
1099:       alert: `<svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"></path><path d="M12 9v4"></path><path d="M12 17h.01"></path></svg>`,
1100:       check: `<svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"></path></svg>`,
1101:       columns: `<svg class="w-3 h-3 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="18" height="18" x="3" y="3" rx="2"></rect><path d="M12 3v18"></path></svg>`,
1102:     };
1103: 
1104:     const FILE_META = [
1105:       {
1106:         key: 'master',
1107:         num: '01',
1108:         title: 'Master Color Palette',
1109:         subtitle: 'Foundation brand shades & Tailwind color aliases',
1110:         icon: ICONS.master,
1111:         sectionId: 'section-master',
1112:       },
1113:       {
1114:         key: 'theme',
1115:         num: '02',
1116:         title: 'Theme Layer (index.css)',
1117:         subtitle: 'Semantic roles, surface/ink pairs & calendar status tokens',
1118:         icon: ICONS.theme,
1119:         sectionId: 'section-theme',
1120:       },
1121:       {
1122:         key: 'utilities',
1123:         num: '03',
1124:         title: 'Component & Utilities Layer',
1125:         subtitle: 'Button tokens, control palettes, focus states & offer/card themes',
1126:         icon: ICONS.utilities,
1127:         sectionId: 'section-utilities',
1128:       },
1129:     ];
1130: 
1131:     const state = {
1132:       sources: {
1133:         master: { label: 'colors.css (Demo)', css: '' },
1134:         theme: { label: 'index.css (Demo)', css: '' },
1135:         utilities: { label: 'utilities.css (Demo)', css: '' },
1136:       },
1137:       parsed: {
1138:         master: [],
1139:         theme: [],
1140:         utilities: [],
1141:       },
1142:       globalMap: new Map(), // --varName -> { value, fileKey, scope }
1143:       search: '',
1144:       includeThemeAliases: true,
1145:       unresolvedOnly: false,
1146:       viewMode: 'grid', // 'grid' | 'table'
1147:     };
1148: 
1149:     // Reusable 1x1 canvas for converting any browser-resolved CSS color (oklch, oklab, color-mix, etc.) to sRGB Hex
1150:     const sampleCanvas = document.createElement('canvas');
1151:     sampleCanvas.width = 1;
1152:     sampleCanvas.height = 1;
1153:     const sampleCtx = sampleCanvas.getContext('2d', { willReadFrequently: true });
1154: 
1155:     /**
1156:      * Strip CSS block comments while preserving line structure.
1157:      */
1158:     function stripCssComments(css) {
1159:       return String(css || '').replace(/\/\*[\s\S]*?\*\//g, '');
1160:     }
1161: 
1162:     /**
1163:      * Normalize a selector stack into a clean scope label (unwrapping @layer blocks).
1164:      */
1165:     function normalizeScopeLabel(stack) {
1166:       const meaningful = stack
1167:         .map((s) => s.replace(/\s+/g, ' ').trim())
1168:         .filter((s) => s && !/^@layer\b/i.test(s) && !/^@media\b/i.test(s) && !/^@supports\b/i.test(s));
1169:       if (meaningful.length === 0) return ':root';
1170:       return meaningful.join(' › ');
1171:     }
1172: 
1173:     /**
1174:      * Determine whether a scope contributes to the global :root/@theme namespace.
1175:      */
1176:     function isGlobalScope(scope) {
1177:       return scope === ':root' || /^@theme(\s+inline)?$/i.test(scope);
1178:     }
1179: 
1180:     /**
1181:      * Heuristic filter to skip non-color custom properties (radii, fonts, spacing, shadows).
1182:      */
1183:     function isLikelyNonColorToken(name, rawValue) {
1184:       const n = name.toLowerCase();
1185:       const v = rawValue.trim().toLowerCase();
1186: 
1187:       if (n.includes('*') || v === 'initial' || v === 'unset') return true;
1188:       if (/^--(font|radius|spacing|text-size|leading|tracking|duration|ease|z-|shadow|border-btn|rate-card-radius|rate-overlay|rate-primary-font|rate-secondary-font|ap-.*(radius|padding|height|width))/.test(n)) {
1189:         return true;
1190:       }
1191:       if (/^\d+(\.\d+)?(px|rem|em|%|vh|vw|dvh|ms|s|ch)$/.test(v)) return true;
1192:       if (/^["'].*["']/.test(v) || /\b(serif|sans-serif|monospace)\b/.test(v)) return true;
1193:       if (/^\d+px\s+\d+px/.test(v)) return true; // box-shadow shorthand
1194:       return false;
1195:     }
1196: 
1197:     /**
1198:      * Parse all custom property declarations from a CSS string, preserving scope.
1199:      */
1200:     function parseCssDeclarations(css, fileKey) {
1201:       const clean = stripCssComments(css);
1202:       const results = [];
1203:       const stack = [];
1204:       let buffer = '';
1205:       let inString = null;
1206:       let parenDepth = 0;
1207: 
1208:       const flushDeclaration = (stmt) => {
1209:         const trimmed = stmt.trim();
1210:         if (!trimmed.startsWith('--')) return;
1211:         const colonIdx = trimmed.indexOf(':');
1212:         if (colonIdx === -1) return;
1213: 
1214:         const name = trimmed.slice(0, colonIdx).trim();
1215:         const rawValue = trimmed.slice(colonIdx + 1).replace(/\s+/g, ' ').trim();
1216:         if (!name || !rawValue || isLikelyNonColorToken(name, rawValue)) return;
1217: 
1218:         const scope = normalizeScopeLabel(stack);
1219:         results.push({
1220:           fileKey,
1221:           scope,
1222:           name,
1223:           rawValue,
1224:           isGlobal: isGlobalScope(scope),
1225:           isThemeAlias: /^@theme(\s+inline)?$/i.test(scope),
1226:         });
1227:       };
1228: 
1229:       for (let i = 0; i < clean.length; i++) {
1230:         const ch = clean[i];
1231: 
1232:         if (inString) {
1233:           buffer += ch;
1234:           if (ch === inString && clean[i - 1] !== '\\') inString = null;
1235:           continue;
1236:         }
1237: 
1238:         if (ch === '"' || ch === "'") {
1239:           inString = ch;
1240:           buffer += ch;
1241:           continue;
1242:         }
1243: 
1244:         if (ch === '(') {
1245:           parenDepth++;
1246:           buffer += ch;
1247:           continue;
1248:         }
1249:         if (ch === ')') {
1250:           parenDepth = Math.max(0, parenDepth - 1);
1251:           buffer += ch;
1252:           continue;
1253:         }
1254: 
1255:         if (ch === '{' && parenDepth === 0) {
1256:           stack.push(buffer.trim());
1257:           buffer = '';
1258:           continue;
1259:         }
1260: 
1261:         if (ch === '}' && parenDepth === 0) {
1262:           if (buffer.trim()) flushDeclaration(buffer);
1263:           buffer = '';
1264:           stack.pop();
1265:           continue;
1266:         }
1267: 
1268:         if (ch === ';' && parenDepth === 0) {
1269:           flushDeclaration(buffer);
1270:           buffer = '';
1271:           continue;
1272:         }
1273: 
1274:         buffer += ch;
1275:       }
1276: 
1277:       return results;
1278:     }
1279: 
1280:     /**
1281:      * Extract all direct var(--name) references from a CSS value string.
1282:      */
1283:     function extractVarReferences(value) {
1284:       const refs = [];
1285:       const re = /var\(\s*(--[a-zA-Z0-9_-]+)/g;
1286:       let match;
1287:       while ((match = re.exec(value)) !== null) {
1288:         refs.push(match[1]);
1289:       }
1290:       return refs;
1291:     }
1292: 
1293:     /**
1294:      * Trace upstream var() references across local scope and the unified global map.
1295:      */
1296:     function traceVariableChain(rawValue, localScopeMap) {
1297:       const chain = [];
1298:       const visited = new Set();
1299:       const queue = extractVarReferences(rawValue);
1300: 
1301:       while (queue.length > 0 && chain.length < 16) {
1302:         const varName = queue.shift();
1303:         if (visited.has(varName)) continue;
1304:         visited.add(varName);
1305: 
1306:         const localDef = localScopeMap.get(varName);
1307:         const globalDef = state.globalMap.get(varName);
1308:         const def = localDef || globalDef;
1309: 
1310:         if (!def) {
1311:           chain.push({
1312:             varName,
1313:             missing: true,
1314:             rawValue: 'Not defined in loaded CSS files',
1315:             fileKey: null,
1316:             scope: null,
1317:           });
1318:           continue;
1319:         }
1320: 
1321:         chain.push({
1322:           varName,
1323:           missing: false,
1324:           rawValue: def.rawValue,
1325:           fileKey: def.fileKey,
1326:           scope: def.scope,
1327:         });
1328: 
1329:         for (const nextRef of extractVarReferences(def.rawValue)) {
1330:           if (!visited.has(nextRef)) queue.push(nextRef);
1331:         }
1332:       }
1333: 
1334:       return chain;
1335:     }
1336: 
1337:     /**
1338:      * Sample any browser-computed CSS color string via a 1x1 canvas to extract sRGB Hex & luminance.
1339:      */
1340:     function sampleColorToHex(computedCss) {
1341:       if (!computedCss || computedCss === 'transparent') {
1342:         return { hex: 'TRANSPARENT', isLight: true, alpha: 0 };
1343:       }
1344: 
1345:       try {
1346:         sampleCtx.clearRect(0, 0, 1, 1);
1347:         sampleCtx.fillStyle = '#000000';
1348:         sampleCtx.fillStyle = computedCss;
1349:         sampleCtx.fillRect(0, 0, 1, 1);
1350:         const [r, g, b, a] = sampleCtx.getImageData(0, 0, 1, 1).data;
1351: 
1352:         const toHex = (n) => n.toString(16).padStart(2, '0').toUpperCase();
1353:         const alphaPct = Math.round((a / 255) * 100);
1354:         const hex =
1355:           a === 0
1356:             ? 'TRANSPARENT'
1357:             : a < 255
1358:               ? `#${toHex(r)}${toHex(g)}${toHex(b)} (${alphaPct}%)`
1359:               : `#${toHex(r)}${toHex(g)}${toHex(b)}`;
1360: 
1361:         // Relative perceived luminance blended over white checkerboard for pill readability
1362:         const af = a / 255;
1363:         const br = r * af + 244 * (1 - af);
1364:         const bg = g * af + 244 * (1 - af);
1365:         const bb = b * af + 245 * (1 - af);
1366:         const luminance = (0.299 * br + 0.587 * bg + 0.114 * bb) / 255;
1367: 
1368:         return { hex, isLight: luminance > 0.62, alpha: af };
1369:       } catch {
1370:         return { hex: 'N/A', isLight: true, alpha: 1 };
1371:       }
1372:     }
1373: 
1374:     /**
1375:      * Parse all 3 CSS files, inject variables into the live browser sandbox,
1376:      * compute exact rendered colors, and re-render all 3 sections.
1377:      */
1378:     function analyzeAllFiles() {
1379:       state.globalMap.clear();
1380: 
1381:       const rawByFile = {
1382:         master: parseCssDeclarations(state.sources.master.css, 'master'),
1383:         theme: parseCssDeclarations(state.sources.theme.css, 'theme'),
1384:         utilities: parseCssDeclarations(state.sources.utilities.css, 'utilities'),
1385:       };
1386: 
1387:       // Populate unified global variable map in cascade order (master -> theme -> utilities)
1388:       for (const key of ['master', 'theme', 'utilities']) {
1389:         for (const decl of rawByFile[key]) {
1390:           if (decl.isGlobal) {
1391:             state.globalMap.set(decl.name, decl);
1392:           }
1393:         }
1394:       }
1395: 
1396:       // Inject all global variables onto #css-probe-sandbox so browser computes var(), oklch(), color-mix()
1397:       const styleEl = document.getElementById('injected-token-styles');
1398:       const globalDeclsCss = Array.from(state.globalMap.entries())
1399:         .map(([k, d]) => `  ${k}: ${d.rawValue};`)
1400:         .join('\n');
1401:       styleEl.textContent = `#css-probe-sandbox {\n${globalDeclsCss}\n}`;
1402: 
1403:       const sandbox = document.getElementById('css-probe-sandbox');
1404:       sandbox.innerHTML = '';
1405: 
1406:       // Resolve every token in its exact scope context
1407:       for (const key of ['master', 'theme', 'utilities']) {
1408:         const decls = rawByFile[key];
1409:         const byScope = new Map();
1410: 
1411:         for (const d of decls) {
1412:           if (!byScope.has(d.scope)) byScope.set(d.scope, []);
1413:           byScope.get(d.scope).push(d);
1414:         }
1415: 
1416:         const resolvedList = [];
1417: 
1418:         for (const [scope, scopeDecls] of byScope.entries()) {
1419:           const scopeEl = document.createElement('div');
1420:           const localScopeMap = new Map();
1421: 
1422:           for (const d of scopeDecls) {
1423:             localScopeMap.set(d.name, d);
1424:             if (!d.isGlobal) {
1425:               scopeEl.style.setProperty(d.name, d.rawValue);
1426:             }
1427:           }
1428: 
1429:           sandbox.appendChild(scopeEl);
1430: 
1431:           for (const d of scopeDecls) {
1432:             const chain = traceVariableChain(d.rawValue, localScopeMap);
1433:             const hasMissingRef = chain.some((step) => step.missing);
1434: 
1435:             const probe = document.createElement('div');
1436:             // Sentinel fallback lets us detect whether the browser actually resolved a valid color
1437:             const sentinel = 'rgb(1, 2, 3)';
1438:             probe.style.backgroundColor = sentinel;
1439:             probe.style.setProperty('--__probe_val', d.rawValue);
1440:             probe.style.backgroundColor = 'var(--__probe_val)';
1441:             scopeEl.appendChild(probe);
1442: 
1443:             const computed = getComputedStyle(probe).backgroundColor;
1444:             const isExplicitTransparent = d.rawValue.trim().toLowerCase() === 'transparent';
1445:             const isValidColor =
1446:               Boolean(computed) &&
1447:               computed !== sentinel &&
1448:               (isExplicitTransparent || computed !== 'rgba(0, 0, 0, 0)' || /color-mix|rgba|transparent/i.test(d.rawValue)) &&
1449:               !hasMissingRef;
1450: 
1451:             const sampled = isValidColor
1452:               ? sampleColorToHex(computed)
1453:               : { hex: 'UNRESOLVED', isLight: true, alpha: 0 };
1454: 
1455:             resolvedList.push({
1456:               ...d,
1457:               chain,
1458:               computedCss: isValidColor ? computed : 'Unresolved',
1459:               hex: sampled.hex,
1460:               isLight: sampled.isLight,
1461:               isValidColor,
1462:               hasWarning: hasMissingRef || !isValidColor,
1463:             });
1464:           }
1465:         }
1466: 
1467:         state.parsed[key] = resolvedList;
1468:       }
1469: 
1470:       renderAllSections();
1471:     }
1472: 
1473:     /**
1474:      * Group tokens inside a file by CSS scope.
1475:      */
1476:     function groupTokensForFile(tokens) {
1477:       const groups = new Map();
1478: 
1479:       for (const t of tokens) {
1480:         if (!state.includeThemeAliases && t.isThemeAlias) continue;
1481:         if (state.unresolvedOnly && !t.hasWarning) continue;
1482: 
1483:         if (state.search) {
1484:           const q = state.search.toLowerCase();
1485:           const hay = `${t.name} ${t.rawValue} ${t.scope} ${t.hex} ${t.computedCss}`.toLowerCase();
1486:           if (!hay.includes(q)) continue;
1487:         }
1488: 
1489:         const groupKey = t.scope;
1490:         if (!groups.has(groupKey)) groups.set(groupKey, []);
1491:         groups.get(groupKey).push(t);
1492:       }
1493: 
1494:       return groups;
1495:     }
1496: 
1497:     /**
1498:      * Derive the shared base family key for vertical column alignment.
1499:      * Example:
1500:      *   --button-primary, --button-primary-foreground, --color-button-primary-hover -> "button-primary"
1501:      *   --button-secondary, --button-secondary-hover, --reference-button-secondary-hover -> "button-secondary"
1502:      *   --paper, --paper-muted, --paper-500 -> "paper"
1503:      *   --chart-1 .. --chart-5 -> "chart"
1504:      */
1505:     function extractBaseFamily(tokenName) {
1506:       let stem = tokenName.replace(/^--/, '');
1507: 
1508:       // Strip common alias/reference prefixes so aliased variants stack with their base
1509:       stem = stem.replace(/^(reference|color)-/, '');
1510: 
1511:       // Iteratively strip trailing role, state, and shade suffixes
1512:       const suffixPattern =
1513:         /-(foreground|background|hover-cell-bg|hover-bg|hover-foreground|hover|active|focus-ring|focus|disabled-foreground|disabled|selected-bg|selected-foreground|selected|restricted-foreground|restricted-ring|restricted|range-bg|ring-offset-bg|rate-unavailable-foreground|rate-foreground|muted-foreground|muted|fade|border|ring|bg|fg|text|icon|title|accent|pill|placeholder-text|callout-bg|callout-fg|input-bg|input-fg|error-fg|eyebrow-color|primary-foreground|secondary-foreground|50|100|200|300|400|500|600|700|800|900|950|[1-9])$/;
1514: 
1515:       let prev;
1516:       do {
1517:         prev = stem;
1518:         const next = stem.replace(suffixPattern, '');
1519:         if (next && next !== stem) {
1520:           stem = next;
1521:         }
1522:       } while (stem !== prev);
1523: 
1524:       return stem || tokenName.replace(/^--/, '');
1525:     }
1526: 
1527:     /**
1528:      * Format a base family slug into a readable column heading (e.g. "button-primary" -> "Button Primary").
1529:      */
1530:     function formatFamilyLabel(slug) {
1531:       return slug
1532:         .split('-')
1533:         .filter(Boolean)
1534:         .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
1535:         .join(' ');
1536:     }
1537: 
1538:     /**
1539:      * Provide a deterministic vertical sort rank inside a stacked column so
1540:      * base tokens sit on row 1, foreground on row 2, hover on row 3, etc.
1541:      */
1542:     function getVariantSortRank(tokenName, baseSlug) {
1543:       const normalized = tokenName.replace(/^--/, '').replace(/^(reference|color)-/, '');
1544:       if (normalized === baseSlug) return 0;
1545: 
1546:       const suffix = normalized.startsWith(`${baseSlug}-`)
1547:         ? normalized.slice(baseSlug.length + 1)
1548:         : normalized;
1549: 
1550:       const order = {
1551:         bg: 1,
1552:         background: 1,
1553:         foreground: 2,
1554:         fg: 2,
1555:         text: 2,
1556:         hover: 3,
1557:         'hover-bg': 3,
1558:         'hover-foreground': 4,
1559:         active: 5,
1560:         focus: 6,
1561:         'focus-ring': 6,
1562:         disabled: 7,
1563:         border: 8,
1564:         ring: 9,
1565:         muted: 10,
1566:         'muted-foreground': 11,
1567:         fade: 12,
1568:       };
1569: 
1570:       if (suffix in order) {
1571:         // Put reference-* aliases right after the primary token of the same suffix
1572:         return order[suffix] * 10 + (tokenName.startsWith('--reference-') ? 1 : 0);
1573:       }
1574: 
1575:       // Numeric shades (50..950 or 1..9) sort ascending
1576:       if (/^\d+$/.test(suffix)) {
1577:         return 200 + parseInt(suffix, 10);
1578:       }
1579: 
1580:       return 100;
1581:     }
1582: 
1583:     /**
1584:      * Partition a scope's tokens into vertically stacked columns grouped by shared base.
1585:      */
1586:     function buildAlignedColumns(items) {
1587:       const colMap = new Map();
1588: 
1589:       for (const item of items) {
1590:         const base = extractBaseFamily(item.name);
1591:         if (!colMap.has(base)) {
1592:           colMap.set(base, {
1593:             base,
1594:             label: formatFamilyLabel(base),
1595:             items: [],
1596:           });
1597:         }
1598:         colMap.get(base).items.push(item);
1599:       }
1600: 
1601:       const columns = Array.from(colMap.values());
1602:       for (const col of columns) {
1603:         col.items.sort((a, b) => {
1604:           const rankDiff = getVariantSortRank(a.name, col.base) - getVariantSortRank(b.name, col.base);
1605:           if (rankDiff !== 0) return rankDiff;
1606:           return a.name.localeCompare(b.name);
1607:         });
1608:       }
1609: 
1610:       return columns;
1611:     }
1612: 
1613:     /**
1614:      * Escape HTML entities safely.
1615:      */
1616:     function esc(str) {
1617:       return String(str)
1618:         .replace(/&/g, '&amp;')
1619:         .replace(/</g, '&lt;')
1620:         .replace(/>/g, '&gt;')
1621:         .replace(/"/g, '&quot;');
1622:     }
1623: 
1624:     /**
1625:      * Render all 3 file sections into the main container.
1626:      */
1627:     function renderAllSections() {
1628:       const container = document.getElementById('sections-container');
1629:       container.innerHTML = '';
1630: 
1631:       let totalUnresolved = 0;
1632:       for (const key of ['master', 'theme', 'utilities']) {
1633:         totalUnresolved += state.parsed[key].filter((t) => t.hasWarning).length;
1634:       }
1635: 
1636:       const unresolvedBadge = document.getElementById('unresolved-badge');
1637:       unresolvedBadge.textContent = String(totalUnresolved);
1638:       unresolvedBadge.classList.toggle('hidden', totalUnresolved === 0);
1639: 
1640:       for (const meta of FILE_META) {
1641:         const allTokens = state.parsed[meta.key];
1642:         const grouped = groupTokensForFile(allTokens);
1643: 
1644:         let visibleCount = 0;
1645:         for (const list of grouped.values()) visibleCount += list.length;
1646: 
1647:         const navCounter = document.getElementById(`nav-count-${meta.key}`);
1648:         if (navCounter) navCounter.textContent = String(visibleCount);
1649: 
1650:         const section = document.createElement('section');
1651:         section.id = meta.sectionId;
1652:         section.className = 'scroll-mt-24 space-y-5';
1653: 
1654:         const fileUnresolved = allTokens.filter((t) => t.hasWarning).length;
1655: 
1656:         section.innerHTML = `
1657:           <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-2 border-b border-zinc-200 pb-3">
1658:             <div>
1659:               <div class="flex flex-wrap items-center gap-2">
1660:                 <span class="font-mono text-xs font-semibold px-2.5 py-1 rounded-md border border-zinc-300 bg-zinc-100 text-zinc-900 inline-flex items-center gap-1.5">
1661:                   ${meta.icon}
1662:                   <span>FILE ${meta.num}</span>
1663:                 </span>
1664:                 <span class="text-xs font-mono text-zinc-500">${esc(state.sources[meta.key].label)}</span>
1665:                 ${
1666:                   fileUnresolved > 0
1667:                     ? `<span class="text-[11px] font-mono font-medium px-2 py-0.5 rounded-md bg-zinc-900 text-white inline-flex items-center gap-1">${ICONS.alert}<span>${fileUnresolved} unresolved</span></span>`
1668:                     : ''
1669:                 }
1670:               </div>
1671:               <h2 class="text-xl font-semibold tracking-tight text-zinc-900 mt-2">
1672:                 ${esc(meta.title)}
1673:               </h2>
1674:               <p class="text-xs text-zinc-500 mt-0.5">${esc(meta.subtitle)}</p>
1675:             </div>
1676:             <div class="text-xs font-mono text-zinc-500 tabular-nums">
1677:               Showing <strong class="text-zinc-900">${visibleCount}</strong> of ${allTokens.length} color tokens
1678:             </div>
1679:           </div>
1680:         `;
1681: 
1682:         if (visibleCount === 0) {
1683:           const empty = document.createElement('div');
1684:           empty.className =
1685:             'bg-white border border-dashed border-zinc-300 rounded-2xl p-8 text-center text-xs text-zinc-500';
1686:           empty.textContent = allTokens.length
1687:             ? 'No color tokens in this file match your current filter.'
1688:             : 'No color CSS variables were detected in this file.';
1689:           section.appendChild(empty);
1690:           container.appendChild(section);
1691:           continue;
1692:         }
1693: 
1694:         const groupsWrapper = document.createElement('div');
1695:         groupsWrapper.className = 'space-y-6';
1696: 
1697:         for (const [groupName, items] of grouped.entries()) {
1698:           const groupBlock = document.createElement('div');
1699:           groupBlock.className = 'space-y-3';
1700: 
1701:           groupBlock.innerHTML = `
1702:             <div class="flex items-center justify-between gap-2">
1703:               <h3 class="text-xs font-mono font-semibold text-zinc-800 bg-zinc-200/70 px-2.5 py-1 rounded-lg inline-flex items-center gap-2">
1704:                 <span>${esc(groupName)}</span>
1705:                 <span class="text-zinc-500 font-normal tabular-nums">${items.length}</span>
1706:               </h3>
1707:             </div>
1708:           `;
1709: 
1710:           if (state.viewMode === 'grid') {
1711:             groupBlock.appendChild(createAlignedSwatchGrid(items));
1712:           } else {
1713:             groupBlock.appendChild(createVariableTable(items));
1714:           }
1715: 
1716:           groupsWrapper.appendChild(groupBlock);
1717:         }
1718: 
1719:         section.appendChild(groupsWrapper);
1720:         container.appendChild(section);
1721:       }
1722:     }
1723: 
1724:     /**
1725:      * Render swatch cards stacked vertically by shared base family in aligned columns.
1726:      * Falls back to a compact horizontal grid for small singleton scopes (e.g. --bg, --fg, --border).
1727:      */
1728:     function createAlignedSwatchGrid(items) {
1729:       const columns = buildAlignedColumns(items);
1730:       const hasStackedFamilies = columns.some((col) => col.items.length > 1);
1731: 
1732:       if (!hasStackedFamilies) {
1733:         const flatGrid = document.createElement('div');
1734:         flatGrid.className =
1735:           'grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-3';
1736:         for (const item of items) {
1737:           flatGrid.appendChild(createSwatchCard(item));
1738:         }
1739:         return flatGrid;
1740:       }
1741: 
1742:       // Separate multi-token families (vertical stacks) from standalone singletons
1743:       const multiCols = columns.filter((col) => col.items.length > 1);
1744:       const singletons = columns.filter((col) => col.items.length === 1);
1745: 
1746:       const wrapper = document.createElement('div');
1747:       wrapper.className = 'space-y-4';
1748: 
1749:       // Determine balanced responsive column count based on number of stacked families
1750:       const colGridClass =
1751:         multiCols.length === 1
1752:           ? 'grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 items-start'
1753:           : multiCols.length === 2
1754:             ? 'grid grid-cols-1 sm:grid-cols-2 gap-4 items-start'
1755:             : multiCols.length === 3
1756:               ? 'grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 items-start'
1757:               : 'grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4 items-start';
1758: 
1759:       const columnsGrid = document.createElement('div');
1760:       columnsGrid.className = colGridClass;
1761: 
1762:       for (const col of multiCols) {
1763:         const colEl = document.createElement('div');
1764:         colEl.className =
1765:           'bg-white/70 border border-zinc-200/90 rounded-2xl p-3 space-y-2.5 min-w-0';
1766: 
1767:         colEl.innerHTML = `
1768:           <div class="flex items-center justify-between gap-2 pb-2 border-b border-zinc-200/80 px-0.5">
1769:             <span class="text-xs font-semibold text-zinc-900 truncate flex items-center gap-1.5">
1770:               <span class="text-zinc-400">${ICONS.columns}</span>
1771:               <span class="truncate">${esc(col.label)}</span>
1772:             </span>
1773:             <span class="text-[10px] font-mono text-zinc-500 bg-zinc-100 border border-zinc-200 px-1.5 py-0.5 rounded-md tabular-nums shrink-0">
1774:               ${col.items.length}
1775:             </span>
1776:           </div>
1777:         `;
1778: 
1779:         const stack = document.createElement('div');
1780:         stack.className = 'flex flex-col gap-2.5';
1781:         for (const item of col.items) {
1782:           stack.appendChild(createSwatchCard(item));
1783:         }
1784:         colEl.appendChild(stack);
1785:         columnsGrid.appendChild(colEl);
1786:       }
1787: 
1788:       wrapper.appendChild(columnsGrid);
1789: 
1790:       // Render any standalone single-token items neatly underneath in an aligned row
1791:       if (singletons.length > 0) {
1792:         const singleBox = document.createElement('div');
1793:         singleBox.className =
1794:           'bg-white/70 border border-zinc-200/90 rounded-2xl p-3 space-y-2.5';
1795: 
1796:         singleBox.innerHTML = `
1797:           <div class="flex items-center justify-between gap-2 pb-2 border-b border-zinc-200/80 px-0.5">
1798:             <span class="text-xs font-semibold text-zinc-700">Standalone Tokens</span>
1799:             <span class="text-[10px] font-mono text-zinc-500 bg-zinc-100 border border-zinc-200 px-1.5 py-0.5 rounded-md tabular-nums">
1800:               ${singletons.length}
1801:             </span>
1802:           </div>
1803:         `;
1804: 
1805:         const singleGrid = document.createElement('div');
1806:         singleGrid.className =
1807:           'grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-2.5';
1808:         for (const s of singletons) {
1809:           singleGrid.appendChild(createSwatchCard(s.items[0]));
1810:         }
1811:         singleBox.appendChild(singleGrid);
1812:         wrapper.appendChild(singleBox);
1813:       }
1814: 
1815:       return wrapper;
1816:     }
1817: 
1818:     /**
1819:      * Build a single interactive color swatch card.
1820:      */
1821:     function createSwatchCard(item) {
1822:       const card = document.createElement('button');
1823:       card.type = 'button';
1824:       card.className = `group text-left bg-white border ${
1825:         item.hasWarning ? 'border-dashed border-zinc-900' : 'border-zinc-200 hover:border-zinc-400'
1826:       } rounded-xl overflow-hidden shadow-xs hover:shadow-sm transition-all flex flex-col cursor-pointer focus:outline-none focus:ring-2 focus:ring-zinc-900/20 w-full`;
1827: 
1828:       const pillTextClass = item.isLight
1829:         ? 'bg-white/85 text-zinc-900 border-zinc-900/10'
1830:         : 'bg-zinc-950/65 text-white border-white/15';
1831: 
1832:       const mappedSummary =
1833:         item.chain.length > 0
1834:           ? `→ ${item.chain[item.chain.length - 1].varName}`
1835:           : '';
1836: 
1837:       card.innerHTML = `
1838:         <div class="h-16 w-full swatch-checker relative border-b border-zinc-100">
1839:           ${
1840:             item.isValidColor
1841:               ? `<div class="absolute inset-0" style="background-color: ${esc(item.computedCss)};"></div>`
1842:               : `<div class="absolute inset-0 bg-zinc-100 flex items-center justify-center gap-1.5 text-[11px] font-mono font-semibold text-zinc-900">${ICONS.alert}<span>UNRESOLVED</span></div>`
1843:           }
1844:           <div class="absolute bottom-2 left-2 right-2 flex items-center justify-between gap-1">
1845:             <span class="text-[10px] font-mono font-medium px-1.5 py-0.5 rounded-md border backdrop-blur-xs tabular-nums ${pillTextClass}">
1846:               ${esc(item.hex)}
1847:             </span>
1848:             ${
1849:               item.hasWarning
1850:                 ? `<span class="text-[10px] font-mono font-semibold px-1.5 py-0.5 rounded-md bg-zinc-900 text-white inline-flex items-center gap-1" title="Unresolved variable reference">${ICONS.alert}</span>`
1851:                 : ''
1852:             }
1853:           </div>
1854:         </div>
1855:         <div class="p-3 flex-1 flex flex-col justify-between gap-1.5 min-w-0 w-full">
1856:           <div class="min-w-0">
1857:             <div class="font-mono text-xs font-semibold text-zinc-900 truncate" title="${esc(item.name)}">
1858:               ${esc(item.name)}
1859:             </div>
1860:             <div class="font-mono text-[10px] text-zinc-500 truncate mt-0.5" title="${esc(item.rawValue)}">
1861:               ${esc(item.rawValue)}
1862:             </div>
1863:           </div>
1864:           ${
1865:             mappedSummary
1866:               ? `<div class="text-[10px] font-mono text-zinc-400 truncate pt-1 border-t border-zinc-100">${esc(mappedSummary)}</div>`
1867:               : ''
1868:           }
1869:         </div>
1870:       `;
1871: 
1872:       card.addEventListener('click', () => openDetailModal(item));
1873:       return card;
1874:     }
1875: 
1876:     /**
1877:      * Build a structured Variable Map table for a scope group.
1878:      */
1879:     function createVariableTable(items) {
1880:       const wrap = document.createElement('div');
1881:       wrap.className = 'bg-white border border-zinc-200 rounded-xl overflow-x-auto shadow-xs';
1882: 
1883:       const table = document.createElement('table');
1884:       table.className = 'w-full text-left border-collapse text-xs';
1885:       table.innerHTML = `
1886:         <thead>
1887:           <tr class="border-b border-zinc-200 bg-zinc-50 text-[11px] font-semibold text-zinc-500 uppercase tracking-wider">
1888:             <th class="py-2.5 px-3 w-12">Color</th>
1889:             <th class="py-2.5 px-3">Token Variable</th>
1890:             <th class="py-2.5 px-3">Declared Value</th>
1891:             <th class="py-2.5 px-3">Mapped Chain</th>
1892:             <th class="py-2.5 px-3 text-right">Computed Hex</th>
1893:           </tr>
1894:         </thead>
1895:         <tbody class="divide-y divide-zinc-100"></tbody>
1896:       `;
1897: 
1898:       const tbody = table.querySelector('tbody');
1899: 
1900:       for (const item of items) {
1901:         const tr = document.createElement('tr');
1902:         tr.className = 'hover:bg-zinc-50 cursor-pointer transition-colors';
1903: 
1904:         const chainHtml = item.chain.length
1905:           ? item.chain
1906:               .map((s) =>
1907:                 s.missing
1908:                   ? `<span class="inline-flex items-center gap-1 text-zinc-900 font-semibold underline decoration-dashed">${ICONS.alert}${esc(s.varName)} (missing)</span>`
1909:                   : `<span class="text-zinc-700">${esc(s.varName)}</span>`
1910:               )
1911:               .join(' <span class="text-zinc-400">→</span> ')
1912:           : '<span class="text-zinc-400">Direct value</span>';
1913: 
1914:         tr.innerHTML = `
1915:           <td class="py-2 px-3">
1916:             <div class="w-7 h-7 rounded-lg border ${item.hasWarning ? 'border-dashed border-zinc-900' : 'border-zinc-200'} swatch-checker overflow-hidden relative">
1917:               ${
1918:                 item.isValidColor
1919:                   ? `<div class="absolute inset-0" style="background-color: ${esc(item.computedCss)};"></div>`
1920:                   : `<div class="absolute inset-0 bg-zinc-100 flex items-center justify-center text-zinc-900">${ICONS.alert}</div>`
1921:               }
1922:             </div>
1923:           </td>
1924:           <td class="py-2 px-3 font-mono font-semibold text-zinc-900 whitespace-nowrap">${esc(item.name)}</td>
1925:           <td class="py-2 px-3 font-mono text-[11px] text-zinc-600 max-w-xs truncate" title="${esc(item.rawValue)}">${esc(item.rawValue)}</td>
1926:           <td class="py-2 px-3 font-mono text-[11px] max-w-xs truncate">${chainHtml}</td>
1927:           <td class="py-2 px-3 font-mono text-right whitespace-nowrap tabular-nums ${item.hasWarning ? 'text-zinc-900 font-semibold' : 'text-zinc-800'}">
1928:             ${esc(item.hex)}
1929:           </td>
1930:         `;
1931: 
1932:         tr.addEventListener('click', () => openDetailModal(item));
1933:         tbody.appendChild(tr);
1934:       }
1935: 
1936:       wrap.appendChild(table);
1937:       return wrap;
1938:     }
1939: 
1940:     /**
1941:      * Open the Token Detail Modal showing full cross-file variable mapping.
1942:      */
1943:     let activeModalToken = null;
1944: 
1945:     function openDetailModal(item) {
1946:       activeModalToken = item;
1947:       const modal = document.getElementById('detail-modal');
1948:       const fill = document.getElementById('modal-swatch-fill');
1949: 
1950:       fill.style.backgroundColor = item.isValidColor ? item.computedCss : 'transparent';
1951:       document.getElementById('modal-scope-label').textContent = `${state.sources[item.fileKey].label}  ·  ${item.scope}`;
1952:       document.getElementById('modal-token-name').textContent = item.name;
1953:       document.getElementById('modal-hex').textContent = item.hex;
1954:       document.getElementById('modal-rgb').textContent = item.computedCss;
1955:       document.getElementById('modal-raw').textContent = item.rawValue;
1956: 
1957:       const chainEl = document.getElementById('modal-chain');
1958:       chainEl.innerHTML = '';
1959: 
1960:       if (item.chain.length === 0) {
1961:         chainEl.innerHTML = `<div class="text-zinc-500 text-xs font-sans">Direct color literal (no upstream variable references).</div>`;
1962:       } else {
1963:         item.chain.forEach((step, idx) => {
1964:           const row = document.createElement('div');
1965:           row.className = `p-2.5 rounded-xl border text-[11px] flex flex-col gap-1 ${
1966:             step.missing
1967:               ? 'bg-zinc-100 border-dashed border-zinc-900 text-zinc-900'
1968:               : 'bg-zinc-50 border-zinc-200 text-zinc-800'
1969:           }`;
1970:           row.innerHTML = `
1971:             <div class="flex items-center justify-between gap-2">
1972:               <span class="font-semibold inline-flex items-center gap-1">${step.missing ? ICONS.alert : ''}${idx + 1}. ${esc(step.varName)}</span>
1973:               ${
1974:                 step.missing
1975:                   ? `<span class="px-1.5 py-0.5 rounded bg-zinc-900 text-white text-[10px]">UNRESOLVED</span>`
1976:                   : `<span class="px-1.5 py-0.5 rounded border border-zinc-300 bg-white text-zinc-700 text-[10px]">${esc(state.sources[step.fileKey].label)} (${esc(step.scope)})</span>`
1977:               }
1978:             </div>
1979:             <div class="text-zinc-500 break-all">${esc(step.rawValue)}</div>
1980:           `;
1981:           chainEl.appendChild(row);
1982:         });
1983:       }
1984: 
1985:       modal.classList.remove('hidden');
1986:       modal.classList.add('flex');
1987:     }
1988: 
1989:     function closeDetailModal() {
1990:       const modal = document.getElementById('detail-modal');
1991:       modal.classList.add('hidden');
1992:       modal.classList.remove('flex');
1993:     }
1994: 
1995:     /**
1996:      * Copy text safely (supports iframe sandboxes via execCommand fallback).
1997:      */
1998:     function copyText(text) {
1999:       const ta = document.createElement('textarea');
2000:       ta.value = text;
2001:       ta.style.position = 'fixed';
2002:       ta.style.opacity = '0';
2003:       document.body.appendChild(ta);
2004:       ta.select();
2005:       try {
2006:         document.execCommand('copy');
2007:         showToast(`Copied ${text}`);
2008:       } catch {
2009:         showToast('Could not copy to clipboard', true);
2010:       }
2011:       document.body.removeChild(ta);
2012:     }
2013: 
2014:     let toastTimer = null;
2015:     function showToast(msg, isError = false) {
2016:       const toast = document.getElementById('toast');
2017:       const iconEl = document.getElementById('toast-icon');
2018:       document.getElementById('toast-message').textContent = msg;
2019:       iconEl.innerHTML = isError ? ICONS.alert : ICONS.check;
2020:       toast.classList.remove('opacity-0', 'translate-y-2');
2021:       clearTimeout(toastTimer);
2022:       toastTimer = setTimeout(() => {
2023:         toast.classList.add('opacity-0', 'translate-y-2');
2024:       }, 2200);
2025:     }
2026: 
2027:     /**
2028:      * Fetch all 3 CSS files from the user-entered paths.
2029:      */
2030:     async function loadFromPaths() {
2031:       const banner = document.getElementById('loader-banner');
2032:       banner.classList.add('hidden');
2033:       banner.textContent = '';
2034: 
2035:       const errors = [];
2036: 
2037:       for (const meta of FILE_META) {
2038:         const input = document.getElementById(`path-${meta.key}`);
2039:         const statusEl = document.getElementById(`status-${meta.key}`);
2040:         const path = input.value.trim();
2041: 
2042:         if (!path) {
2043:           state.sources[meta.key] = { label: 'Empty', css: '' };
2044:           statusEl.textContent = 'Empty';
2045:           continue;
2046:         }
2047: 
2048:         statusEl.textContent = 'Fetching...';
2049:         try {
2050:           const res = await fetch(path, { cache: 'no-store' });
2051:           if (!res.ok) throw new Error(`HTTP ${res.status}`);
2052:           const css = await res.text();
2053:           state.sources[meta.key] = { label: path, css };
2054:           statusEl.innerHTML = `${ICONS.check}<span>Loaded</span>`;
2055:           statusEl.className = 'text-[11px] font-mono text-zinc-900 font-medium inline-flex items-center gap-1';
2056:         } catch (err) {
2057:           errors.push(`${meta.title} (${path}): ${err.message}`);
2058:           statusEl.innerHTML = `${ICONS.alert}<span>Fetch failed</span>`;
2059:           statusEl.className = 'text-[11px] font-mono text-zinc-900 font-semibold inline-flex items-center gap-1';
2060:         }
2061:       }
2062: 
2063:       if (errors.length > 0) {
2064:         banner.classList.remove('hidden');
2065:         banner.innerHTML = `
2066:           <div class="font-semibold mb-1.5 flex items-center gap-1.5 text-zinc-900">
2067:             ${ICONS.alert}
2068:             <span>Could not fetch one or more paths via HTTP:</span>
2069:           </div>
2070:           <ul class="list-disc pl-5 space-y-0.5 font-mono text-[11px] text-zinc-700">
2071:             ${errors.map((e) => `<li>${esc(e)}</li>`).join('')}
2072:           </ul>
2073:           <p class="mt-2 text-zinc-600">
2074:             <strong class="text-zinc-900">Tip:</strong> If you opened this HTML file directly via <code class="font-mono">file://</code>, browsers block <code class="font-mono">fetch()</code> for security. Either run a local server (e.g. <code class="font-mono">npx serve</code>) in your project root, or use the <strong class="text-zinc-900">Browse</strong> buttons above to select your local CSS files directly.
2075:           </p>
2076:         `;
2077:       } else {
2078:         showToast('Loaded & mapped all 3 CSS files');
2079:       }
2080: 
2081:       analyzeAllFiles();
2082:     }
2083: 
2084:     /**
2085:      * Load the embedded reference demo CSS files.
2086:      */
2087:     function loadDemoFiles() {
2088:       document.getElementById('loader-banner').classList.add('hidden');
2089: 
2090:       state.sources.master = {
2091:         label: 'colors.css (Demo)',
2092:         css: document.getElementById('demo-master-css').textContent,
2093:       };
2094:       state.sources.theme = {
2095:         label: 'index.css (Demo)',
2096:         css: document.getElementById('demo-theme-css').textContent,
2097:       };
2098:       state.sources.utilities = {
2099:         label: 'utilities.css (Demo)',
2100:         css: document.getElementById('demo-utilities-css').textContent,
2101:       };
2102: 
2103:       for (const meta of FILE_META) {
2104:         const statusEl = document.getElementById(`status-${meta.key}`);
2105:         statusEl.textContent = 'Demo loaded';
2106:         statusEl.className = 'text-[11px] font-mono text-zinc-500 inline-flex items-center gap-1';
2107:       }
2108: 
2109:       analyzeAllFiles();
2110:     }
2111: 
2112:     /**
2113:      * Wire up local file pickers (works offline on file:// with zero server needed).
2114:      */
2115:     function bindFilePickers() {
2116:       for (const meta of FILE_META) {
2117:         const fileInput = document.getElementById(`file-${meta.key}`);
2118:         const pathInput = document.getElementById(`path-${meta.key}`);
2119:         const statusEl = document.getElementById(`status-${meta.key}`);
2120: 
2121:         fileInput.addEventListener('change', async (e) => {
2122:           const file = e.target.files && e.target.files[0];
2123:           if (!file) return;
2124:           try {
2125:             const text = await file.text();
2126:             pathInput.value = file.name;
2127:             state.sources[meta.key] = { label: file.name, css: text };
2128:             statusEl.innerHTML = `${ICONS.check}<span>Local file</span>`;
2129:             statusEl.className = 'text-[11px] font-mono text-zinc-900 font-medium inline-flex items-center gap-1';
2130:             document.getElementById('loader-banner').classList.add('hidden');
2131:             analyzeAllFiles();
2132:             showToast(`Loaded ${file.name}`);
2133:           } catch {
2134:             showToast(`Failed to read ${file.name}`, true);
2135:           }
2136:         });
2137:       }
2138:     }
2139: 
2140:     // Floating Scroll-to-Top Button Behavior
2141:     const scrollTopBtn = document.getElementById('btn-scroll-top');
2142:     const toggleScrollTopBtn = () => {
2143:       const show = window.scrollY > 220;
2144:       scrollTopBtn.classList.toggle('opacity-0', !show);
2145:       scrollTopBtn.classList.toggle('translate-y-2', !show);
2146:       scrollTopBtn.classList.toggle('pointer-events-none', !show);
2147:     };
2148:     window.addEventListener('scroll', toggleScrollTopBtn, { passive: true });
2149:     scrollTopBtn.addEventListener('click', () => {
2150:       window.scrollTo({ top: 0, behavior: 'smooth' });
2151:     });
2152: 
2153:     // Event bindings
2154:     document.getElementById('btn-load-paths').addEventListener('click', loadFromPaths);
2155:     document.getElementById('btn-load-demo').addEventListener('click', () => {
2156:       loadDemoFiles();
2157:       showToast('Loaded attached demo files');
2158:     });
2159: 
2160:     document.getElementById('search-input').addEventListener('input', (e) => {
2161:       state.search = e.target.value.trim();
2162:       renderAllSections();
2163:     });
2164: 
2165:     document.getElementById('toggle-theme-aliases').addEventListener('change', (e) => {
2166:       state.includeThemeAliases = e.target.checked;
2167:       renderAllSections();
2168:     });
2169: 
2170:     document.getElementById('toggle-unresolved-only').addEventListener('change', (e) => {
2171:       state.unresolvedOnly = e.target.checked;
2172:       renderAllSections();
2173:     });
2174: 
2175:     document.getElementById('view-grid').addEventListener('click', () => {
2176:       state.viewMode = 'grid';
2177:       document.getElementById('view-grid').className =
2178:         'px-3 py-1.5 text-xs font-medium rounded-lg bg-white text-zinc-900 shadow-xs cursor-pointer';
2179:       document.getElementById('view-table').className =
2180:         'px-3 py-1.5 text-xs font-medium rounded-lg text-zinc-600 hover:text-zinc-900 cursor-pointer';
2181:       renderAllSections();
2182:     });
2183: 
2184:     document.getElementById('view-table').addEventListener('click', () => {
2185:       state.viewMode = 'table';
2186:       document.getElementById('view-table').className =
2187:         'px-3 py-1.5 text-xs font-medium rounded-lg bg-white text-zinc-900 shadow-xs cursor-pointer';
2188:       document.getElementById('view-grid').className =
2189:         'px-3 py-1.5 text-xs font-medium rounded-lg text-zinc-600 hover:text-zinc-900 cursor-pointer';
2190:       renderAllSections();
2191:     });
2192: 
2193:     document.getElementById('modal-close').addEventListener('click', closeDetailModal);
2194:     document.getElementById('detail-modal').addEventListener('click', (e) => {
2195:       if (e.target.id === 'detail-modal') closeDetailModal();
2196:     });
2197:     document.addEventListener('keydown', (e) => {
2198:       if (e.key === 'Escape') closeDetailModal();
2199:     });
2200:     document.getElementById('modal-copy-var').addEventListener('click', () => {
2201:       if (activeModalToken) copyText(`var(${activeModalToken.name})`);
2202:     });
2203: 
2204:     // Initialize on load
2205:     bindFilePickers();
2206:     loadDemoFiles();
2207:   </script>
2208: </body>
2209: </html>
````

## File: assets/icon.svg
````xml
1: <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
2: <path d="M7 20.4524C6.225 20.4524 5.53333 20.2857 4.925 19.9524C4.31667 19.6107 3.84167 19.1357 3.5 18.5274C3.16667 17.9191 3 17.2274 3 16.4524V6.45239C3 5.67739 3.16667 4.98573 3.5 4.37739C3.84167 3.76906 4.31667 3.29823 4.925 2.96489C5.53333 2.62323 6.225 2.45239 7 2.45239H17C17.775 2.45239 18.4667 2.62323 19.075 2.96489C19.6833 3.29823 20.1542 3.76906 20.4875 4.37739C20.8292 4.98573 21 5.67739 21 6.45239V16.4524C21 17.2274 20.8292 17.9191 20.4875 18.5274C20.1542 19.1357 19.6833 19.6107 19.075 19.9524C18.4667 20.2857 17.775 20.4524 17 20.4524H7Z" fill="#4D4D4D"/>
3: <path fill-rule="evenodd" clip-rule="evenodd" d="M7.95981 8.77245C8.22487 8.41907 8.72648 8.34735 9.07992 8.6123C9.43319 8.87741 9.50509 9.37903 9.24008 9.73241L7.79965 11.6523L9.24008 13.5723C9.50496 13.9257 9.43325 14.4273 9.07992 14.6924C8.72654 14.9573 8.22491 14.8854 7.95981 14.5322L6.16 12.1328C5.94667 11.8484 5.94667 11.4563 6.16 11.1719L7.95981 8.77245Z" fill="white"/>
4: <path fill-rule="evenodd" clip-rule="evenodd" d="M12.6844 8.89452C12.882 8.49943 13.3625 8.33957 13.7577 8.5371C14.1526 8.73474 14.3136 9.21526 14.1161 9.61034L11.7157 14.4101C11.5181 14.8051 11.0375 14.9649 10.6424 14.7676C10.2473 14.57 10.0865 14.0895 10.284 13.6943L12.6844 8.89452Z" fill="white"/>
5: <path fill-rule="evenodd" clip-rule="evenodd" d="M15.3202 8.6123C15.6736 8.34741 16.1752 8.41908 16.4403 8.77245L18.2401 11.1719C18.4533 11.4563 18.4534 11.8484 18.2401 12.1328L16.4403 14.5322C16.1753 14.8855 15.6736 14.9571 15.3202 14.6924C14.9667 14.4273 14.8949 13.9257 15.16 13.5723L16.5995 11.6523L15.16 9.73241C14.8949 9.37896 14.9667 8.87738 15.3202 8.6123Z" fill="white"/>
6: </svg>
````

## File: assets/theme.css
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

## File: guides/tailwind-advanced-layouts/GUIDE.md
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

## File: guides/tailwind-design-system/resources/implementation-playbook.md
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

## File: guides/tailwind-design-system/GUIDE.md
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

## File: guides/tailwind-patterns/GUIDE.md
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

## File: guides/tailwind-theme-builder/assets/components.json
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

## File: guides/tailwind-theme-builder/assets/index.css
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

## File: guides/tailwind-theme-builder/assets/theme-provider.tsx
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

## File: guides/tailwind-theme-builder/assets/tsconfig.app.json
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

## File: guides/tailwind-theme-builder/assets/utils.ts
````typescript
1: import { type ClassValue, clsx } from "clsx"
2: import { twMerge } from "tailwind-merge"
3: 
4: export function cn(...inputs: ClassValue[]) {
5:   return twMerge(clsx(inputs))
6: }
````

## File: guides/tailwind-theme-builder/assets/vite.config.ts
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

## File: guides/tailwind-theme-builder/references/migration-guide.md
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

## File: guides/tailwind-theme-builder/GUIDE.md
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

## File: guides/tailwind-v4-docs/references/docs-source.txt
````
1: Status: Not initialized
2: Source: https://github.com/tailwindlabs/tailwindcss.com
3: Docs-Path: src/docs
4: Index-Path: src/app/(docs)/docs/index.tsx
5: Snapshot-Date: (none)
6: Note: Run skills/tailwind-4-docs/scripts/sync_tailwind_docs.py --accept-docs-license to initialize.
````

## File: guides/tailwind-v4-docs/references/engineering-playbook.md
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

## File: guides/tailwind-v4-docs/references/gotchas.md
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

## File: guides/tailwind-v4-docs/scripts/sync_tailwind_docs.py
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

## File: guides/tailwind-v4-docs/GUIDE.md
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

## File: guides/tailwind-v4-expert/references/1-migration.md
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

## File: guides/tailwind-v4-expert/references/2-design-system.md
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

## File: guides/tailwind-v4-expert/references/3-layout-and-containers.md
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

## File: guides/tailwind-v4-expert/references/4-custom-utilities.md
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

## File: guides/tailwind-v4-expert/GUIDE.md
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

## File: references/build-and-migration.md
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

## File: references/themes-and-tokens.md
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

## File: references/utilities-and-layout.md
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

## File: README.md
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

## File: SKILL.md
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
