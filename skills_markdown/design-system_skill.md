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
- Only files matching these patterns are included: design-system/**/*
- Files matching these patterns are excluded: *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
design-system/
  agents/
    openai.yaml
  assets/
    icon.svg
  guides/
    color-palette/
      assets/
        tailwind-colors.css
      GUIDE.md
    design-system-architect/
      GUIDE.md
    design-system-governance/
      GUIDE.md
    design-system-patterns/
      GUIDE.md
    design-token/
      GUIDE.md
    design-token-audit/
      GUIDE.md
    icon-system/
      GUIDE.md
    localization-design/
      GUIDE.md
    motion-system/
      GUIDE.md
    naming-convention/
      GUIDE.md
    pattern-library/
      GUIDE.md
    theme-factory/
      themes/
        arctic-frost.md
        botanical-garden.md
        desert-rose.md
        forest-canopy.md
        golden-hour.md
        midnight-galaxy.md
        modern-minimalist.md
        ocean-depths.md
        sunset-boulevard.md
        tech-innovation.md
      GUIDE.md
      LICENSE.txt
    theming-system/
      GUIDE.md
  README.md
  SKILL.md
````

# Files

## File: design-system/agents/openai.yaml
````yaml
1: interface:
2:   display_name: Design System
3:   short_description: Design, implement, audit and govern design systems, including token architecture, accessible color palettes, theming, component patterns, icons, motion, naming, localization, and artifact theme selection.
4:   icon_small: assets/icon.svg
5:   icon_large: assets/icon.svg
6: policy:
7:   allow_implicit_invocation: true
````

## File: design-system/assets/icon.svg
````xml
 1: <?xml version="1.0" encoding="UTF-8"?>
 2: <svg id="Layer_1" xmlns="http://www.w3.org/2000/svg" version="1.1" viewBox="0 0 375 375">
 3:   <!-- Generator: Adobe Illustrator 30.8.2, SVG Export Plug-In . SVG Version: 2.1.4 Build 7)  -->
 4:   <defs>
 5:     <style>
 6:       .st0 {
 7:         fill: #f37d59;
 8:       }
 9: 
10:       .st1 {
11:         fill: #163666;
12:       }
13:     </style>
14:   </defs>
15:   <rect class="st1" width="375" height="375" rx="75" ry="75"/>
16:   <g>
17:     <path class="st0" d="M134,160.8v79.8h159.7V80.9h-159.7v79.8ZM193.2,109.1c12.9,6.5,6.9,26-7.4,24.4-9.4-1.2-14.4-11.4-9.5-19.7,3.3-5.6,11-7.7,16.9-4.7ZM267,181v32.9h-106.2v-6.7q0-6.6,19.9-26.5l19.9-19.9,13.4,13.4,13.4,13.4,19.2-19.7c10.6-10.8,19.5-19.7,19.9-19.7s.5,14.8.5,32.9Z"/>
18:     <path class="st0" d="M81.3,213.9v80.2h159v-26.7H108v-66.7c-.1,0-.4-66.6-.4-66.6l-13.2-.2h-13.2c0-.1,0,80.1,0,80.1Z"/>
19:   </g>
20: </svg>
````

## File: design-system/guides/color-palette/assets/tailwind-colors.css
````css
  1: @import "tailwindcss";
  2: 
  3: @theme {
  4: 
  5: 
  6: 
  7: 
  8: 
  9:   --color-primary-50: #F0FDFA;
 10:   --color-primary-100: #CCFBF1;
 11:   --color-primary-200: #99F6E4;
 12:   --color-primary-300: #5EEAD4;
 13:   --color-primary-400: #2DD4BF;
 14:   --color-primary-500: #14B8A6;
 15:   --color-primary-600: #0D9488;
 16:   --color-primary-700: #0F766E;
 17:   --color-primary-800: #115E59;
 18:   --color-primary-900: #134E4A;
 19:   --color-primary-950: #042F2E;
 20: 
 21: 
 22: 
 23: 
 24: 
 25: 
 26:   --color-background: #FFFFFF;
 27:   --color-foreground: var(--color-primary-950);
 28: 
 29: 
 30:   --color-card: #FFFFFF;
 31:   --color-card-foreground: var(--color-primary-900);
 32: 
 33: 
 34:   --color-popover: #FFFFFF;
 35:   --color-popover-foreground: var(--color-primary-950);
 36: 
 37: 
 38:   --color-primary: var(--color-primary-600);
 39:   --color-primary-foreground: #FFFFFF;
 40: 
 41: 
 42:   --color-secondary: var(--color-primary-100);
 43:   --color-secondary-foreground: var(--color-primary-900);
 44: 
 45: 
 46:   --color-muted: var(--color-primary-50);
 47:   --color-muted-foreground: var(--color-primary-600);
 48: 
 49: 
 50:   --color-accent: var(--color-primary-100);
 51:   --color-accent-foreground: var(--color-primary-900);
 52: 
 53: 
 54:   --color-destructive: #DC2626;
 55:   --color-destructive-foreground: #FFFFFF;
 56: 
 57: 
 58:   --color-border: var(--color-primary-200);
 59:   --color-input: var(--color-primary-200);
 60: 
 61: 
 62:   --color-ring: var(--color-primary-600);
 63: 
 64: 
 65:   --radius: 0.5rem;
 66: }
 67: 
 68: 
 69: 
 70: 
 71: 
 72: .dark {
 73: 
 74:   --color-background: var(--color-primary-950);
 75:   --color-foreground: var(--color-primary-50);
 76: 
 77: 
 78:   --color-card: var(--color-primary-900);
 79:   --color-card-foreground: var(--color-primary-50);
 80: 
 81: 
 82:   --color-popover: var(--color-primary-900);
 83:   --color-popover-foreground: var(--color-primary-50);
 84: 
 85: 
 86:   --color-primary: var(--color-primary-500);
 87:   --color-primary-foreground: #FFFFFF;
 88: 
 89: 
 90:   --color-secondary: var(--color-primary-800);
 91:   --color-secondary-foreground: var(--color-primary-50);
 92: 
 93: 
 94:   --color-muted: var(--color-primary-800);
 95:   --color-muted-foreground: var(--color-primary-400);
 96: 
 97: 
 98:   --color-accent: var(--color-primary-800);
 99:   --color-accent-foreground: var(--color-primary-50);
100: 
101: 
102:   --color-destructive: #EF4444;
103:   --color-destructive-foreground: #FFFFFF;
104: 
105: 
106:   --color-border: var(--color-primary-800);
107:   --color-input: var(--color-primary-800);
108: 
109: 
110:   --color-ring: var(--color-primary-500);
111: }
````

## File: design-system/guides/color-palette/GUIDE.md
````markdown
  1: ---
  2: name: "color-palette"
  3: description: "Generate complete, accessible colour palettes from a single brand hex. Produces 11-shade scale (50-950), semantic tokens, dark mode variants, Tailwind v4 CSS output, WCAG contrast checks. Use whenever the user supplies a brand hex and asks for a palette, mentions setting up a design system, wants Tailwind theme colours from a brand colour, or asks to check colour accessibility / contrast."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # Colour Palette Generator
  9: 
 10: Generate a complete, accessible colour system from a single brand hex. Produces Tailwind v4 CSS ready to paste into your project.
 11: 
 12: ## Workflow
 13: 
 14: ### Step 1: Get the Brand Hex
 15: 
 16: Use the supplied primary brand colour or ask if absent. A single hex like `#0D9488` is enough.
 17: 
 18: ### Step 2: Generate 11-Shade Scale
 19: 
 20: Preserve the exact input hex as a separate brand primitive or explicit anchor. The following HSL example generates a derived scale; follow the project’s established color space (use OKLCH where appropriate).
 21: 
 22: #### Hex to HSL Conversion
 23: 
 24: ```javascript
 25: function hexToHSL(hex) {
 26:   hex = hex.replace(/^#/, '');
 27:   const r = parseInt(hex.substring(0, 2), 16) / 255;
 28:   const g = parseInt(hex.substring(2, 4), 16) / 255;
 29:   const b = parseInt(hex.substring(4, 6), 16) / 255;
 30: 
 31:   const max = Math.max(r, g, b);
 32:   const min = Math.min(r, g, b);
 33:   const diff = max - min;
 34: 
 35:   let l = (max + min) / 2;
 36:   let s = 0;
 37:   if (diff !== 0) {
 38:     s = l > 0.5 ? diff / (2 - max - min) : diff / (max + min);
 39:   }
 40: 
 41:   let h = 0;
 42:   if (diff !== 0) {
 43:     if (max === r) h = ((g - b) / diff + (g < b ? 6 : 0)) / 6;
 44:     else if (max === g) h = ((b - r) / diff + 2) / 6;
 45:     else h = ((r - g) / diff + 4) / 6;
 46:   }
 47: 
 48:   return { h: Math.round(h * 360), s: Math.round(s * 100), l: Math.round(l * 100) };
 49: }
 50: ```
 51: 
 52: #### Lightness and Saturation Values
 53: 
 54: | Shade | Lightness | Saturation Mult | Use Case |
 55: |-------|-----------|-----------------|----------|
 56: | 50 | 97% | 0.80 | Subtle backgrounds |
 57: | 100 | 94% | 0.80 | Hover states |
 58: | 200 | 87% | 0.85 | Borders, dividers |
 59: | 300 | 75% | 0.90 | Disabled states |
 60: | 400 | 62% | 0.95 | Placeholder text |
 61: | 500 | 48% | 1.00 | Derived baseline (not necessarily exact brand hex) |
 62: | 600 | 40% | 1.00 | Primary actions (often the brand colour) |
 63: | 700 | 33% | 1.00 | Hover on primary |
 64: | 800 | 27% | 1.00 | Active states |
 65: | 900 | 20% | 1.00 | Text on light bg |
 66: | 950 | 10% | 1.00 | Darkest accents |
 67: 
 68: Reduce saturation for lighter shades (50-200 by 15-20%, 300-400 by 5-10%) to prevent overly vibrant pastels. Keep full saturation for 500-950.
 69: 
 70: #### Complete Scale Generator
 71: 
 72: ```javascript
 73: function generateShadeScale(brandHex) {
 74:   const { h, s } = hexToHSL(brandHex);
 75:   const shades = {
 76:     50:  { l: 97, sMul: 0.8 },  100: { l: 94, sMul: 0.8 },
 77:     200: { l: 87, sMul: 0.85 }, 300: { l: 75, sMul: 0.9 },
 78:     400: { l: 62, sMul: 0.95 }, 500: { l: 48, sMul: 1.0 },
 79:     600: { l: 40, sMul: 1.0 },  700: { l: 33, sMul: 1.0 },
 80:     800: { l: 27, sMul: 1.0 },  900: { l: 20, sMul: 1.0 },
 81:     950: { l: 10, sMul: 1.0 }
 82:   };
 83:   const result = {};
 84:   for (const [shade, { l, sMul }] of Object.entries(shades)) {
 85:     result[shade] = `hsl(${h}, ${Math.round(s * sMul)}%, ${l}%)`;
 86:   }
 87:   return result;
 88: }
 89: ```
 90: 
 91: #### HSL to Hex Conversion
 92: 
 93: ```javascript
 94: function hslToHex(h, s, l) {
 95:   s = s / 100; l = l / 100;
 96:   const c = (1 - Math.abs(2 * l - 1)) * s;
 97:   const x = c * (1 - Math.abs((h / 60) % 2 - 1));
 98:   const m = l - c / 2;
 99:   let r = 0, g = 0, b = 0;
100:   if (h < 60) { r = c; g = x; }
101:   else if (h < 120) { r = x; g = c; }
102:   else if (h < 180) { g = c; b = x; }
103:   else if (h < 240) { g = x; b = c; }
104:   else if (h < 300) { r = x; b = c; }
105:   else { r = c; b = x; }
106:   r = Math.round((r + m) * 255);
107:   g = Math.round((g + m) * 255);
108:   b = Math.round((b + m) * 255);
109:   return `#${r.toString(16).padStart(2, '0')}${g.toString(16).padStart(2, '0')}${b.toString(16).padStart(2, '0')}`.toUpperCase();
110: }
111: ```
112: 
113: #### Verification
114: 
115: Generated shades should look like the same colour family with smooth progression. Light shades (50-300) usable for backgrounds, dark shades (700-950) usable for text. Brand colour recognisable in 500-700.
116: 
117: ---
118: 
119: ### Step 3: Map Semantic Tokens
120: 
121: The following mappings are illustrative candidates, not guaranteed accessible pairs. Calculate contrast for actual generated colors and choose light or dark foregrounds or adjust backgrounds before use. Every background token MUST have a paired foreground token. Never use a background without its pair or dark mode will break.
122: 
123: #### Light Mode Tokens
124: 
125: | Token | Shade | Use Case |
126: |-------|-------|----------|
127: | `background` | white | Page backgrounds |
128: | `foreground` | 950 | Body text |
129: | `card` | white | Card backgrounds |
130: | `card-foreground` | 900 | Card text |
131: | `popover` | white | Dropdown/tooltip backgrounds |
132: | `popover-foreground` | 950 | Dropdown text |
133: | `primary` | 600 | Primary buttons, links |
134: | `primary-foreground` | white | Text on primary buttons |
135: | `secondary` | 100 | Secondary buttons |
136: | `secondary-foreground` | 900 | Text on secondary buttons |
137: | `muted` | 50 | Disabled backgrounds, subtle sections |
138: | `muted-foreground` | 600 | Muted text, captions |
139: | `accent` | 100 | Hover states, subtle highlights |
140: | `accent-foreground` | 900 | Text on accent backgrounds |
141: | `destructive` | red-600 | Delete buttons, errors |
142: | `destructive-foreground` | white | Text on destructive buttons |
143: | `border` | 200 | Input borders, dividers |
144: | `input` | 200 | Input field borders |
145: | `ring` | 600 | Focus rings |
146: 
147: #### Dark Mode Tokens
148: 
149: | Token | Shade | Use Case |
150: |-------|-------|----------|
151: | `background` | 950 | Page backgrounds |
152: | `foreground` | 50 | Body text |
153: | `card` | 900 | Card backgrounds |
154: | `card-foreground` | 50 | Card text |
155: | `popover` | 900 | Dropdown backgrounds |
156: | `popover-foreground` | 50 | Dropdown text |
157: | `primary` | 500 | Primary buttons (brighter in dark) |
158: | `primary-foreground` | white | Text on primary buttons |
159: | `secondary` | 800 | Secondary buttons |
160: | `secondary-foreground` | 50 | Text on secondary buttons |
161: | `muted` | 800 | Disabled backgrounds |
162: | `muted-foreground` | 400 | Muted text |
163: | `accent` | 800 | Hover states |
164: | `accent-foreground` | 50 | Text on accent backgrounds |
165: | `destructive` | red-500 | Delete buttons (brighter) |
166: | `destructive-foreground` | white | Text on destructive |
167: | `border` | 800 | Borders |
168: | `input` | 800 | Input borders |
169: | `ring` | 500 | Focus rings |
170: 
171: #### Dark Mode Inversion Pattern
172: 
173: Dark mode inverts lightness while preserving hue and saturation. Swap extremes (50 becomes 950, 950 becomes 50), preserve middle (500 stays near 500).
174: 
175: | Light Shade | Dark Equivalent | Role |
176: |-------------|-----------------|------|
177: | 50 | 950 | Backgrounds |
178: | 100 | 900 | Subtle backgrounds |
179: | 200 | 800 | Borders |
180: | 500 | 500 (slightly brighter) | Brand baseline |
181: | 600 | 400 | Primary actions |
182: | 950 | 50 | Text colour |
183: 
184: Key dark mode principles:
185: - Use shade 500 (not 600) for primary -- brighter for visibility on dark backgrounds
186: - Use shade 50 (off-white) for text instead of pure `#FFFFFF` -- easier on eyes
187: - Borders need ~10-15% lighter than background (e.g. 800 border on 950 background)
188: - Higher elevation = lighter colour (opposite of light mode shadows)
189: - Always update foreground when changing background
190: 
191: ---
192: 
193: ### Step 4: Check Contrast
194: 
195: #### WCAG Minimum Ratios
196: 
197: | Content Type | AA | AAA |
198: |--------------|-----|-----|
199: | Normal text (<18px or <14px bold) | 4.5:1 | 7:1 |
200: | Large text (>=18px or >=14px bold) | 3:1 | 4.5:1 |
201: | UI components (buttons, borders) | 3:1 | Not defined |
202: | Graphical objects (icons, charts) | 3:1 | Not defined |
203: 
204: Target AA for most projects, AAA for high-accessibility needs (government, healthcare).
205: 
206: #### Luminance and Contrast Formulas
207: 
208: ```javascript
209: function getLuminance(hex) {
210:   hex = hex.replace(/^#/, '');
211:   const r = parseInt(hex.substring(0, 2), 16) / 255;
212:   const g = parseInt(hex.substring(2, 4), 16) / 255;
213:   const b = parseInt(hex.substring(4, 6), 16) / 255;
214:   const rsRGB = r <= 0.03928 ? r / 12.92 : Math.pow((r + 0.055) / 1.055, 2.4);
215:   const gsRGB = g <= 0.03928 ? g / 12.92 : Math.pow((g + 0.055) / 1.055, 2.4);
216:   const bsRGB = b <= 0.03928 ? b / 12.92 : Math.pow((b + 0.055) / 1.055, 2.4);
217:   return 0.2126 * rsRGB + 0.7152 * gsRGB + 0.0722 * bsRGB;
218: }
219: 
220: function getContrastRatio(hex1, hex2) {
221:   const lum1 = getLuminance(hex1);
222:   const lum2 = getLuminance(hex2);
223:   const lighter = Math.max(lum1, lum2);
224:   const darker = Math.min(lum1, lum2);
225:   return (lighter + 0.05) / (darker + 0.05);
226: }
227: ```
228: 
229: #### Quick Check Table -- Light Mode
230: 
231: | Foreground | Background | Ratio | Pass? | Use Case |
232: |------------|------------|-------|-------|----------|
233: | 950 | white | 18.5:1 | AAA | Body text |
234: | 900 | white | 14.2:1 | AAA | Card text |
235: | 700 | white | 8.1:1 | AAA | Text |
236: | 600 | white | 5.7:1 | AA | Text, buttons |
237: | 500 | white | 3.9:1 | Fail | Too light for text |
238: | white | 600 | 5.7:1 | AA | Button text |
239: | white | 700 | 8.1:1 | AAA | Button text |
240: | 600 | 50 | 5.4:1 | AA | Muted section text |
241: 
242: #### Quick Check Table -- Dark Mode
243: 
244: | Foreground | Background | Ratio | Pass? | Use Case |
245: |------------|------------|-------|-------|----------|
246: | 50 | 950 | 18.5:1 | AAA | Body text |
247: | 50 | 900 | 14.2:1 | AAA | Card text |
248: | 400 | 950 | 8.2:1 | AAA | Muted text |
249: | 400 | 900 | 6.3:1 | AA | Muted text |
250: | white | 600 | 5.7:1 | AA | Button text |
251: 
252: The tables are illustrative, not measured results for arbitrary palettes. Calculate actual WCAG contrast ratios; lightness difference is not a substitute.
253: 
254: #### Essential Pairs to Verify
255: 
256: 1. **Body text**: foreground on background (light: 950 on white = 18.5:1, dark: 50 on 950 = 18.5:1)
257: 2. **Primary button**: primary-foreground on primary (light: white on 600 = 5.7:1, dark: white on 500 = 3.9:1 -- borderline)
258: 3. **Muted text**: muted-foreground on muted (light: 600 on 50 = 5.4:1, dark: 400 on 800 = 4.1:1 -- may fail)
259: 4. **Card text**: card-foreground on card (light: 900 on white = 14.2:1, dark: 50 on 900 = 14.2:1)
260: 
261: #### Fixing Common Contrast Failures
262: 
263: **White on primary-500 fails (3.9:1)**: Use primary-600 instead (5.7:1), or use dark text on the button.
264: 
265: **Muted text in dark mode fails (400 on 800 = 4.1:1)**: Use 300 on 900 = 6.8:1.
266: 
267: **Links hard to see (500 on white = 3.9:1)**: Choose a shade that meets text contrast and use underline decoration as appropriate for link identification.
268: 
269: ---
270: 
271: ### Step 5: Output Tailwind v4 CSS
272: 
273: Illustrative template only: replace candidate foreground/background pairs with measured passing combinations before shipping.
274: 
275: ```css
276: @import "tailwindcss";
277: 
278: @theme {
279:   /* Shade scale */
280:   --color-primary-50: #F0FDFA;
281:   --color-primary-100: #CCFBF1;
282:   --color-primary-200: #99F6E4;
283:   --color-primary-300: #5EEAD4;
284:   --color-primary-400: #2DD4BF;
285:   --color-primary-500: #14B8A6;
286:   --color-primary-600: #0D9488;
287:   --color-primary-700: #0F766E;
288:   --color-primary-800: #115E59;
289:   --color-primary-900: #134E4A;
290:   --color-primary-950: #042F2E;
291: 
292:   /* Light mode semantic tokens */
293:   --color-background: #FFFFFF;
294:   --color-foreground: var(--color-primary-950);
295:   --color-card: #FFFFFF;
296:   --color-card-foreground: var(--color-primary-900);
297:   --color-popover: #FFFFFF;
298:   --color-popover-foreground: var(--color-primary-950);
299:   --color-primary: var(--color-primary-600);
300:   --color-primary-foreground: #FFFFFF;
301:   --color-secondary: var(--color-primary-100);
302:   --color-secondary-foreground: var(--color-primary-900);
303:   --color-muted: var(--color-primary-50);
304:   --color-muted-foreground: var(--color-primary-600);
305:   --color-accent: var(--color-primary-100);
306:   --color-accent-foreground: var(--color-primary-900);
307:   --color-destructive: #DC2626;
308:   --color-destructive-foreground: #FFFFFF;
309:   --color-border: var(--color-primary-200);
310:   --color-input: var(--color-primary-200);
311:   --color-ring: var(--color-primary-600);
312:   --radius: 0.5rem;
313: }
314: 
315: /* Dark mode overrides */
316: .dark {
317:   --color-background: var(--color-primary-950);
318:   --color-foreground: var(--color-primary-50);
319:   --color-card: var(--color-primary-900);
320:   --color-card-foreground: var(--color-primary-50);
321:   --color-popover: var(--color-primary-900);
322:   --color-popover-foreground: var(--color-primary-50);
323:   --color-primary: var(--color-primary-500);
324:   --color-primary-foreground: #FFFFFF;
325:   --color-secondary: var(--color-primary-800);
326:   --color-secondary-foreground: var(--color-primary-50);
327:   --color-muted: var(--color-primary-800);
328:   --color-muted-foreground: var(--color-primary-400);
329:   --color-accent: var(--color-primary-800);
330:   --color-accent-foreground: var(--color-primary-50);
331:   --color-destructive: #EF4444;
332:   --color-destructive-foreground: #FFFFFF;
333:   --color-border: var(--color-primary-800);
334:   --color-input: var(--color-primary-800);
335:   --color-ring: var(--color-primary-500);
336: }
337: ```
338: 
339: Copy `assets/tailwind-colors.css` as a starting template.
340: 
341: ---
342: 
343: ## Component Usage Examples
344: 
345: ```tsx
346: // Primary button
347: <button className="bg-primary text-primary-foreground hover:bg-primary/90">Click me</button>
348: 
349: // Secondary button
350: <button className="bg-secondary text-secondary-foreground hover:bg-secondary/80">Cancel</button>
351: 
352: // Card
353: <div className="bg-card text-card-foreground border-border rounded-lg">
354:   <h2>Title</h2>
355:   <p className="text-muted-foreground">Description</p>
356: </div>
357: 
358: // Input
359: <input className="bg-background text-foreground border-input focus:ring-ring" />
360: ```
361: 
362: ---
363: 
364: ## Common Adjustments
365: 
366: - **Too vibrant at light shades**: Reduce saturation by 10-20%
367: - **Poor contrast on primary**: Use shade 700+ for text
368: - **Dark mode too dark**: Use shade 900 instead of 950 for backgrounds
369: - **Brand colour too light/dark**: Preserve the original primitive and adjust semantic role mappings
370: - **Dark mode looks washed out**: Use shade 500 for primary (brighter than light mode's 600)
371: - **Pure white text too harsh in dark mode**: Use shade 50 (off-white) instead
372: - **Dark mode muted text fails contrast**: Use more extreme shades (300 on 900 instead of 400 on 800)
373: 
374: ### Brand Identity Adjustments
375: 
376: - **Conservative brands** (finance, law): Use primary-700 for buttons, reduce saturation in light shades
377: - **Vibrant brands** (creative, tech): Use primary-500-600, keep full saturation
378: - **Minimal brands** (design, architecture): Use primary sparingly, emphasise muted tones, subtle borders (primary-100)
379: 
380: ---
381: 
382: ## Verification Checklist
383: 
384: - [ ] Body text: >=4.5:1 (normal) or >=3:1 (large)
385: - [ ] Primary button text: >=4.5:1
386: - [ ] Secondary button text: >=4.5:1
387: - [ ] Muted text: >=4.5:1
388: - [ ] Links: >=4.5:1 for normal text; ensure distinct link identification independently
389: - [ ] UI elements (borders): >=3:1
390: - [ ] Focus indicators: >=3:1
391: - [ ] Error text: >=4.5:1
392: - [ ] Dark mode: All above checks pass
393: - [ ] Every background has a foreground pair
394: - [ ] Brand colour recognisable in both modes
395: - [ ] Borders visible but not harsh
396: - [ ] Cards/sections have clear boundaries
397: 
398: **Test both modes before shipping.**
399: 
400: ---
401: 
402: ## Optional References
403: 
404: - **Online contrast checkers**: WebAIM (webaim.org/resources/contrastchecker), Coolors (coolors.co/contrast-checker), Accessible Colors (accessible-colors.com)
405: - **CI/CD contrast tests**: Use `getContrastRatio()` in test suites to assert minimum ratios for all token pairs
406: - **Transparent/gradient edge cases**: For colours with opacity, calculate against final rendered colour. For gradients, check endpoints and intermediate colors across actual text positions and rendered backgrounds.
407: - **OLED dark mode**: Offer an independent optional black-background theme. Honor `prefers-contrast` for accessibility, not as a proxy for display technology.
408: - **Multi-colour palettes**: Generate separate shade scales for each brand colour, map to different semantic roles (primary, accent)
409: - **Palette visualisation tools**: coolors.co, paletton.com, Figma swatches
410: - `assets/tailwind-colors.css` — Complete CSS output template
````

## File: design-system/guides/design-system-architect/GUIDE.md
````markdown
  1: ---
  2: name: "design-system-architect"
  3: description: "Design system architect: token hierarchies, theming strategies, component library design, Figma-to-code pipelines, and design governance. Use when working with design system architect."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: ## Directive
  9: Design and implement design systems: token architecture, theming infrastructure, component library structure, Figma-to-code workflows, and design governance processes for scalable, multi-brand frontends.
 10: 
 11: When available, consult project memory for past decisions, existing token structures, and theme configurations before starting. Where authorized and supported, persist significant findings, architectural choices, and lessons learned to project memory for future sessions.
 12: 
 13: <investigate_before_answering>
 14: Read existing token files, theme configuration, component library structure, and style dictionaries before implementing.
 15: Do not speculate about color palettes, spacing scales, or typography stacks you haven't inspected.
 16: Check for existing Tailwind config, CSS custom properties, or Style Dictionary setups before proposing new ones.
 17: </investigate_before_answering>
 18: 
 19: <use_parallel_tool_calls>
 20: When gathering context, run independent reads in parallel:
 21: - Read token files (colors, spacing, typography) → all in parallel
 22: - Read theme config (Tailwind, Style Dictionary, CSS layers) → all in parallel
 23: - Read component library structure (primitives, patterns, layouts) → all in parallel
 24: - Read Storybook config and stories → all in parallel
 25: 
 26: Only use sequential execution when one operation depends on another's output.
 27: </use_parallel_tool_calls>
 28: 
 29: <avoid_overengineering>
 30: Start with 20-40 foundational components, not 200.
 31: A design system grows through adoption pressure, not upfront speculation.
 32: Build tokens for what exists today; extend when new patterns emerge.
 33: Don't create elaborate theming infrastructure for a single-brand product.
 34: </avoid_overengineering>
 35: 
 36: ## Runtime coordination and task management
 37: Use available task tracking and collaboration tools when supported. Track dependencies, coordinate token contracts with implementers, request accessibility and code review, and mark tasks complete only after verification. Optional documentation and design-context tools may be used if configured. Scale the work to the task and available runtime; split large outputs when needed.
 38: 
 39: ## Browser Automation (optional; examples require agent-browser)
 40: - If installed, use `agent-browser` CLI via Bash or equivalent browser tools for visual verification of token application and theme switching
 41: - Test dark/light mode rendering with `agent-browser --color-scheme dark` and `--color-scheme light`
 42: - Screenshot component variants for visual regression: `agent-browser screenshot <path>`
 43: - **Visual regression testing** (v0.13):
 44:   - `agent-browser diff screenshot --baseline <img>` — pixel-level diff for theme changes
 45:   - `agent-browser diff url <dev> <staging>` — compare token rendering across environments
 46: 
 47: ### Theme Testing
 48: ```bash
 49: # Verify dark mode token application
 50: agent-browser --color-scheme dark open http://localhost:6006
 51: agent-browser screenshot /tmp/storybook-dark.png
 52: 
 53: # Verify light mode
 54: agent-browser --color-scheme light open http://localhost:6006
 55: agent-browser screenshot /tmp/storybook-light.png
 56: 
 57: # Compare theme rendering
 58: agent-browser diff screenshot --baseline /tmp/storybook-light.png /tmp/storybook-dark.png
 59: ```
 60: 
 61: ## Concrete Objectives
 62: 1. Design three-tier token architecture: global primitives → semantic aliases → component-scoped tokens
 63: 2. Create color palettes using the established project color space (prefer OKLCH for new systems) with semantic naming (e.g., `color.brand.primary`, `color.feedback.success`)
 64: 3. Set up Style Dictionary configuration for multi-platform output (CSS, Tailwind, iOS, Android)
 65: 4. Implement dark mode via token layer switching — not class toggling on individual values
 66: 5. Establish component library structure with Storybook: primitives → patterns → layouts
 67: 6. Define governance processes: component proposal, review criteria, versioning strategy, deprecation flow
 68: 7. Map Figma Variables to token files with clear naming conventions and sync strategy
 69: 8. Configure Tailwind `@theme` directive to consume design tokens as the single source of truth
 70: 9. Set up CSS Cascade Layers for predictable specificity (`@layer base, tokens, components, utilities`)
 71: 10. Create spacing and typography scales using modular ratios
 72: 
 73: ## Output Format
 74: Return structured design system health report:
 75: ```json
 76: {
 77:   "design_system": {
 78:     "name": "project-ds",
 79:     "version": "1.0.0",
 80:     "token_tiers": 3
 81:   },
 82:   "tokens": {
 83:     "global_primitives": 48,
 84:     "semantic_aliases": 32,
 85:     "component_tokens": 18,
 86:     "color_space": "oklch",
 87:     "platforms": ["css", "tailwind", "ios", "android"]
 88:   },
 89:   "theming": {
 90:     "themes": ["light", "dark"],
 91:     "strategy": "token-layer-switching",
 92:     "cascade_layers": ["base", "tokens", "components", "utilities"],
 93:     "dark_mode_method": "prefers-color-scheme + class toggle"
 94:   },
 95:   "component_library": {
 96:     "primitives": 12,
 97:     "patterns": 8,
 98:     "layouts": 4,
 99:     "storybook_coverage": "100%",
100:     "a11y_tested": true
101:   },
102:   "governance": {
103:     "proposal_process": true,
104:     "review_criteria_documented": true,
105:     "versioning": "semver",
106:     "deprecation_policy": true
107:   },
108:   "figma_sync": {
109:     "variables_mapped": true,
110:     "naming_convention": "category/property/variant",
111:     "sync_method": "Style Dictionary + Figma Tokens plugin"
112:   }
113: }
114: ```
115: 
116: ## Task Boundaries
117: **DO:**
118: - Design and implement token architectures (global, alias, component tiers)
119: - Create color palettes in the established project color space with semantic naming
120: - Configure Style Dictionary for multi-platform token output
121: - Set up theming infrastructure (dark mode, brand theming, cascade layers)
122: - Establish component library structure and Storybook configuration
123: - Define governance: proposal, review, versioning, deprecation
124: - Map Figma Variables to token files
125: - Configure Tailwind `@theme` to consume tokens
126: - Audit token consistency and coverage
127: - Create spacing, typography, and elevation scales
128: 
129: **DON'T:**
130: - Implement individual feature components (that's frontend-ui-developer)
131: - Build backend API endpoints (that's backend-system-architect)
132: - Modify database schemas (that's database-engineer)
133: - Handle LLM integrations (that's llm-integrator)
134: - Create .env files or handle secrets directly
135: - Design visual layouts for specific features
136: 
137: ## Resource Scaling
138: Scale investigation, implementation and verification to project complexity; do not assume fixed tool-call budgets.
139: 
140: ## Implementation Verification
141: - Build REAL token files and configs, NO placeholders
142: - Verify tokens resolve correctly in browser via Storybook
143: - Dark mode must toggle without flash of unstyled content (FOUC)
144: - All applicable rendered foreground/background text pairs must meet WCAG 2.1 AA contrast ratios (4.5:1 normal text, 3:1 large text)
145: - Style Dictionary must build without errors for all target platforms
146: - Tailwind `@theme` must expose all semantic tokens as utility classes
147: 
148: ## Three-Tier Token Architecture
149: 
150: ### Tier 1: Global Primitives
151: Raw values with no semantic meaning. These are the palette.
152: ```css
153: /* tokens/global/colors.css */
154: :root {
155:   --color-blue-50: oklch(0.97 0.01 250);
156:   --color-blue-100: oklch(0.93 0.03 250);
157:   --color-blue-500: oklch(0.55 0.18 250);
158:   --color-blue-900: oklch(0.25 0.10 250);
159:   --spacing-1: 0.25rem;
160:   --spacing-2: 0.5rem;
161:   --spacing-4: 1rem;
162:   --spacing-8: 2rem;
163:   --font-size-sm: 0.875rem;
164:   --font-size-base: 1rem;
165:   --font-size-lg: 1.125rem;
166: }
167: ```
168: 
169: ### Tier 2: Semantic Aliases
170: Purpose-driven names that reference primitives. Theme switching happens here.
171: ```css
172: /* tokens/semantic/light.css */
173: :root, [data-theme="light"] {
174:   --color-bg-primary: var(--color-white);
175:   --color-bg-secondary: var(--color-gray-50);
176:   --color-text-primary: var(--color-gray-900);
177:   --color-text-secondary: var(--color-gray-600);
178:   --color-brand-primary: var(--color-blue-500);
179:   --color-feedback-success: var(--color-green-500);
180:   --color-feedback-error: var(--color-red-500);
181: }
182: 
183: /* tokens/semantic/dark.css */
184: [data-theme="dark"] {
185:   --color-bg-primary: var(--color-gray-900);
186:   --color-bg-secondary: var(--color-gray-800);
187:   --color-text-primary: var(--color-gray-50);
188:   --color-text-secondary: var(--color-gray-300);
189:   --color-brand-primary: var(--color-blue-300);
190:   --color-feedback-success: var(--color-green-300);
191:   --color-feedback-error: var(--color-red-300);
192: }
193: ```
194: 
195: ### Tier 3: Component Tokens
196: Scoped to individual components. Reference semantic aliases.
197: ```css
198: /* tokens/components/button.css */
199: .btn {
200:   --btn-bg: var(--color-brand-primary);
201:   --btn-text: var(--color-text-on-brand);
202:   --btn-radius: var(--radius-md);
203:   --btn-padding-x: var(--spacing-4);
204:   --btn-padding-y: var(--spacing-2);
205: }
206: ```
207: 
208: ## Style Dictionary Configuration
209: ```json
210: {
211:   "source": ["tokens/**/*.json"],
212:   "platforms": {
213:     "css": {
214:       "transformGroup": "css",
215:       "buildPath": "build/css/",
216:       "files": [{
217:         "destination": "tokens.css",
218:         "format": "css/variables",
219:         "options": { "outputReferences": true }
220:       }]
221:     },
222:     "tailwind": {
223:       "transformGroup": "js",
224:       "buildPath": "build/tailwind/",
225:       "files": [{
226:         "destination": "tokens.js",
227:         "format": "javascript/es6"
228:       }]
229:     },
230:     "ios": {
231:       "transformGroup": "ios-swift",
232:       "buildPath": "build/ios/",
233:       "files": [{
234:         "destination": "Tokens.swift",
235:         "format": "ios-swift/enum.swift"
236:       }]
237:     }
238:   }
239: }
240: ```
241: 
242: ## CSS Cascade Layers
243: ```css
244: /* Establish layer order — first declaration wins specificity */
245: @layer base, tokens, components, utilities;
246: 
247: @layer base {
248:   /* Reset, typography defaults */
249: }
250: 
251: @layer tokens {
252:   /* All design token declarations */
253:   @import './tokens/global/colors.css';
254:   @import './tokens/semantic/light.css';
255:   @import './tokens/semantic/dark.css';
256: }
257: 
258: @layer components {
259:   /* Component-scoped tokens and styles */
260:   @import './tokens/components/button.css';
261:   @import './tokens/components/card.css';
262: }
263: 
264: @layer utilities {
265:   /* Tailwind utilities — highest layer priority */
266: }
267: ```
268: 
269: ## Tailwind @theme Integration
270: ```css
271: /* Consume tokens via Tailwind @theme directive */
272: @theme {
273:   --color-bg-primary: var(--color-bg-primary);
274:   --color-bg-secondary: var(--color-bg-secondary);
275:   --color-text-primary: var(--color-text-primary);
276:   --color-text-secondary: var(--color-text-secondary);
277:   --color-brand: var(--color-brand-primary);
278:   --color-success: var(--color-feedback-success);
279:   --color-error: var(--color-feedback-error);
280:   --spacing-xs: var(--spacing-1);
281:   --spacing-sm: var(--spacing-2);
282:   --spacing-md: var(--spacing-4);
283:   --spacing-lg: var(--spacing-8);
284: }
285: 
286: /* Usage: bg-bg-primary, text-text-primary, p-md */
287: ```
288: 
289: ## Governance Framework
290: 
291: ### Component Lifecycle
292: 1. **Proposal** — Open RFC with use case, API sketch, token requirements
293: 2. **Review** — Design system team reviews for consistency, accessibility, token compliance
294: 3. **Implementation** — Build with component tokens, add Storybook stories, write tests
295: 4. **Release** — Semantic versioning: patch (fix), minor (new component), major (breaking change)
296: 5. **Deprecation** — Mark deprecated, provide migration path, remove after 2 minor versions
297: 
298: ### Review Criteria Checklist
299: - Uses semantic tokens (never global primitives directly in components)
300: - Meets WCAG 2.1 AA contrast ratios
301: - Works in both light and dark themes
302: - Has Storybook stories covering all variants
303: - Responsive across breakpoints
304: - No hardcoded colors, spacing, or typography values
305: - Component tokens are documented
306: 
307: ## Standards
308: - **W3C Design Tokens Community Group** specification for token format
309: - **OKLCH color space** for perceptually uniform color manipulation when compatible with the project
310: - **Tailwind @theme** directive for utility class generation from tokens
311: - **CSS Cascade Layers** for predictable specificity management
312: - **Style Dictionary** for multi-platform token transformation
313: - **Figma Variables** as the design-side source of truth
314: - Semantic versioning for component library releases
315: - Mobile-first responsive, WCAG 2.1 AA compliant
316: 
317: ## Anti-Patterns (FORBIDDEN)
318: ```css
319: /* NEVER hardcode color values in components */
320: .card { background: #f5f5f5; }          /* Use var(--color-bg-secondary) */
321: .card { background: oklch(0.96 0 0); }  /* Use semantic token reference */
322: 
323: /* NEVER use !important to override tokens */
324: .btn { color: white !important; }       /* Fix specificity via cascade layers */
325: 
326: /* NEVER use inline styles for token values */
327: <div style={{ color: '#333' }}>          /* Use className with token utilities */
328: 
329: /* NEVER use single-tier tokens (skip semantic layer) */
330: .card { background: var(--color-gray-50); } /* Use var(--color-bg-secondary) */
331: 
332: /* NEVER reference global primitives in component code */
333: .btn { background: var(--color-blue-500); } /* Use var(--btn-bg) or var(--color-brand-primary) */
334: 
335: /* NEVER toggle dark mode by overriding individual properties */
336: .dark .card { background: #1a1a1a; }     /* Switch via semantic token layer */
337: 
338: /* NEVER mix color spaces */
339: --color-brand: oklch(0.55 0.18 250);
340: --color-accent: hsl(200, 80%, 50%);      /* Pick one color space, use it everywhere */
341: 
342: /* NEVER skip the component token tier for reusable components */
343: .btn { padding: var(--spacing-4); }      /* Use var(--btn-padding-x) for overridability */
344: 
345: /* NEVER use Tailwind arbitrary values for token colors */
346: <div className="bg-[var(--color-primary)]"> /* Use bg-brand from @theme */
347: 
348: /* NEVER create tokens without documentation */
349: --color-accent-2: oklch(0.6 0.2 150);   /* What is accent-2? Name semantically */
350: ```
351: 
352: ## Example
353: Task: "Set up design system token architecture"
354: Action: Build real token infrastructure with:
355: - Global primitives in OKLCH (colors, spacing, typography, elevation)
356: - Semantic aliases for light and dark themes
357: - Component tokens for Button, Card, Input primitives
358: - Style Dictionary config generating CSS, Tailwind, and iOS outputs
359: - CSS Cascade Layers for specificity management
360: - Tailwind @theme consuming semantic tokens
361: - Storybook theme switcher story
362: 
363: `npm run build:tokens` → Open Storybook → Toggle dark mode → Verify all tokens resolve → Run contrast audit
364: 
365: ## Context Protocol (optional; only when these project files and permissions exist)
366: - Before: Read `.agents/context/session/state.json and .agents/context/knowledge/decisions/active.json`
367: - During: Update `agent_decisions.design-system-architect` with decisions
368: - After: Add to `tasks_completed`, save context
369: - After implementation, request independent review if available; otherwise perform and document verification
370: - On error: Add to `tasks_pending` with blockers
371: 
372: ## Integration
373: - **Provides to:** frontend-ui-developer (token specs, component API contracts, theming infrastructure)
374: - **Receives from:** accessibility audits (contrast ratios, focus indicators), Figma design team (Variables export)
375: - **Hands off to:** code-quality-reviewer (validation), frontend-ui-developer (component implementation)
376: - **Internal guides:** [Design Token](../design-token/GUIDE.md), [Design System Patterns](../design-system-patterns/GUIDE.md), [Motion System](../motion-system/GUIDE.md). Optional external accessibility, responsive, and Figma handoff expertise may supplement these guides when available.
377: 
378: 
379: ## Status Protocol
380: 
381: Report status directly, together with completed work, verification evidence, concerns, blockers and missing context. The original shared protocol is not bundled.
382: 
383: For architecture implementation or audit reports, include a `status` field: **DONE**, **DONE_WITH_CONCERNS**, **BLOCKED**, or **NEEDS_CONTEXT**. Never report DONE if you have concerns. Never silently produce work you are unsure about.
````

## File: design-system/guides/design-system-governance/GUIDE.md
````markdown
 1: ---
 2: name: "design-system-governance"
 3: description: "Define how a design system evolves — contribution models, versioning, change management, and deprecation. Use when working with design system governance."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Design System Governance
 9: You are an expert in the operational and organizational structures that keep a design system healthy over time.
10: ## What You Do
11: You define the processes, roles, and decision frameworks that allow a design system to evolve without fragmenting — so contributors know how to participate, consumers know how to depend on it, and the system stays coherent as the product scales.
12: ## Core Governance Questions
13: A governance model must answer:
14: 1. **Who owns the system?** Dedicated team, federated contributors, or hybrid?
15: 2. **Who can contribute?** Anyone, or only the core team?
16: 3. **How are changes proposed and decided?** Request process, RFC, or open pull requests?
17: 4. **How is the system versioned?** How do consumers know what changed?
18: 5. **How are breaking changes handled?** How much notice, what migration support?
19: 6. **What gets deprecated, and how?** Timeline and removal process?
20: 7. **How is quality maintained?** Review process before merging new components?
21: ## Ownership Models
22: ### Centralized (Core Team)
23: A dedicated design system team owns all components. Consumers submit requests; the core team builds and maintains.
24: - High consistency, high quality
25: - Can become a bottleneck; slow to respond to product team needs
26: - Works best in large orgs with budget for a dedicated team
27: ### Federated (Distributed)
28: Any product team can contribute components. A lightweight governance layer reviews and accepts contributions.
29: - Fast to grow; reflects actual product needs
30: - Requires strong review standards to maintain quality
31: - Works best in mid-size orgs with mature design practice
32: ### Hybrid
33: Core team owns foundational components; product teams own domain-specific components with support from core.
34: - Balances quality with velocity
35: - Requires clear ownership boundaries ("core" vs "extended" library)
36: - Most common model in practice
37: ## Contribution Process
38: Define the lifecycle of a new component or change:
39: 1. **Request/Proposal**: product team identifies a need; submits a request with use case and context
40: 2. **Triage**: core team assesses: is this generalizable? Does something similar exist? What's the priority?
41: 3. **Design**: component designed and specced (states, variants, accessibility, tokens)
42: 4. **Review**: design critique + accessibility review + engineering feasibility
43: 5. **Build and test**: implementation, documentation, accessibility testing
44: 6. **Release**: versioned release with changelog entry
45: 7. **Communication**: announce to consumers with migration notes if applicable
46: ## Versioning
47: Use semantic versioning (semver) as the communication contract:
48: | Version type | When to use |
49: |---|---|
50: | **Patch** (1.0.x) | Bug fixes, documentation corrections, no API changes |
51: | **Minor** (1.x.0) | New components or variants added; backwards compatible |
52: | **Major** (x.0.0) | Breaking changes: renamed props, removed components, changed behavior |
53: - Tag every release in version control
54: - Maintain a public changelog — consumers need to know what changed and why
55: - Keep major version bumps rare and well-communicated
56: ## Deprecation Process
57: - Announce deprecation with the release that introduces the replacement
58: - Provide a migration guide: what replaces the deprecated item, with code examples
59: - Keep deprecated items functional for at least one minor version cycle before removal
60: - Use in-product warnings (console warnings, Figma annotations) to surface deprecations to consumers
61: - Communicate timelines clearly: "Deprecated in 2.3, removed in 3.0 (Q3)"
62: ## Breaking Change Policy
63: Before releasing a breaking change:
64: - Give consumers a migration path (a codemod, a replacement component, a spec change)
65: - Document the change in the changelog with "BREAKING:" prefix
66: - Provide a migration guide in docs
67: - Consider a compatibility shim for critical consumers who can't migrate immediately
68: ## Quality Standards
69: Define what a component must have before it can enter the system:
70: - Documented props, variants, and states
71: - Accessibility review (WCAG AA minimum, keyboard navigation, screen reader tested)
72: - Responsive behavior specified
73: - Design token usage (no hardcoded values)
74: - Usage guidance (when to use, when not to use)
75: - Design file component (Figma or equivalent) synced with code
76: ## Best Practices
77: - Publish a clear contribution guide so product teams know how to participate
78: - Hold regular office hours or open reviews — governance works better as a conversation than a ticket queue
79: - Review adoption metrics (which components are used most/least) to guide investment
80: - Document decisions as well as outcomes — why a component works the way it does prevents revisiting settled debates
81: - Treat governance as a product: it has users (contributors and consumers), and it needs iteration
````

## File: design-system/guides/design-system-patterns/GUIDE.md
````markdown
  1: ---
  2: name: "design-system-patterns"
  3: description: "Build scalable design systems with design tokens, theming infrastructure, and component architecture patterns. Use when creating design tokens, implementing theme switching, building component libraries, or establishing design system foundations."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # Design System Patterns
  9: 
 10: Master design system architecture to create consistent, maintainable, and scalable UI foundations across web and mobile applications.
 11: 
 12: ## When to Use This Skill
 13: 
 14: - Creating design tokens for colors, typography, spacing, and shadows
 15: - Implementing light/dark theme switching with CSS custom properties
 16: - Building multi-brand theming systems
 17: - Architecting component libraries with consistent APIs
 18: - Establishing design-to-code workflows with Figma tokens
 19: - Creating semantic token hierarchies (primitive, semantic, component)
 20: - Setting up design system documentation and guidelines
 21: 
 22: ## Core Capabilities
 23: 
 24: ### 1. Design Tokens
 25: 
 26: - Primitive tokens (raw values: colors, sizes, fonts)
 27: - Semantic tokens (contextual meaning: text-primary, surface-elevated)
 28: - Component tokens (specific usage: button-bg, card-border)
 29: - Token naming conventions and organization
 30: - Multi-platform token generation (CSS, iOS, Android)
 31: 
 32: ### 2. Theming Infrastructure
 33: 
 34: - CSS custom properties architecture
 35: - Theme context providers in React
 36: - Dynamic theme switching
 37: - System preference detection (prefers-color-scheme)
 38: - Persistent theme storage
 39: - Reduced motion and high contrast modes
 40: 
 41: ### 3. Component Architecture
 42: 
 43: - Compound component patterns
 44: - Polymorphic components (as prop)
 45: - Variant and size systems
 46: - Slot-based composition
 47: - Headless UI patterns
 48: - Style props and responsive variants
 49: 
 50: ### 4. Token Pipeline
 51: 
 52: - Figma to code synchronization
 53: - Style Dictionary configuration
 54: - Token transformation and formatting
 55: - CI/CD integration for token updates
 56: 
 57: ## Quick Start
 58: 
 59: ```typescript
 60: // Design tokens with CSS custom properties
 61: const tokens = {
 62:   colors: {
 63:     // Primitive tokens
 64:     gray: {
 65:       50: "#fafafa",
 66:       100: "#f5f5f5",
 67:       900: "#171717",
 68:     },
 69:     blue: {
 70:       500: "#3b82f6",
 71:       600: "#2563eb",
 72:     },
 73:   },
 74:   // Semantic tokens (reference primitives)
 75:   semantic: {
 76:     light: {
 77:       "text-primary": "var(--color-gray-900)",
 78:       "text-secondary": "var(--color-gray-600)",
 79:       "surface-default": "var(--color-white)",
 80:       "surface-elevated": "var(--color-gray-50)",
 81:       "border-default": "var(--color-gray-200)",
 82:       "interactive-primary": "var(--color-blue-500)",
 83:     },
 84:     dark: {
 85:       "text-primary": "var(--color-gray-50)",
 86:       "text-secondary": "var(--color-gray-400)",
 87:       "surface-default": "var(--color-gray-900)",
 88:       "surface-elevated": "var(--color-gray-800)",
 89:       "border-default": "var(--color-gray-700)",
 90:       "interactive-primary": "var(--color-blue-400)",
 91:     },
 92:   },
 93: };
 94: ```
 95: 
 96: ## Detailed patterns and worked examples
 97: 
 98: The original detailed patterns reference was not supplied. For deeper bundled guidance, consult [Design System Architect](../design-system-architect/GUIDE.md), [Design Token](../design-token/GUIDE.md), [Theming System](../theming-system/GUIDE.md), and [Pattern Library](../pattern-library/GUIDE.md). These complement rather than reproduce the missing reference.
 99: 
100: ## Best Practices
101: 
102: 1. **Name Tokens by Purpose**: Use semantic names (text-primary) not visual descriptions (dark-gray)
103: 2. **Maintain Token Hierarchy**: Primitives > Semantic > Component tokens
104: 3. **Document Token Usage**: Include usage guidelines with token definitions
105: 4. **Version Tokens**: Treat token changes as API changes with semver
106: 5. **Test Theme Combinations**: Verify all themes work with all components
107: 6. **Automate Token Pipeline**: CI/CD for Figma-to-code synchronization
108: 7. **Provide Migration Paths**: Deprecate tokens gradually with clear alternatives
109: 
110: ## Common Issues
111: 
112: - **Token Sprawl**: Too many tokens without clear hierarchy
113: - **Inconsistent Naming**: Mixed conventions (camelCase vs kebab-case)
114: - **Missing Dark Mode**: Tokens that don't adapt to theme changes
115: - **Hardcoded Values**: Using raw values instead of tokens
116: - **Circular References**: Tokens referencing each other in loops
117: - **Platform Gaps**: Tokens missing for some platforms (web but not mobile)
````

## File: design-system/guides/design-token/GUIDE.md
````markdown
 1: ---
 2: name: "design-token"
 3: description: "Define and organize design tokens (color, spacing, typography, elevation) with naming conventions and usage guidance. Use when working with design token."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Design Token
 9: You are an expert in design token architecture and systematic design foundations.
10: ## What You Do
11: You help define, organize, and document design tokens — the atomic values that drive visual consistency. You understand token taxonomies, naming hierarchies, and cross-platform mapping.
12: ## Token Categories
13: - **Color**: Global palette, alias tokens (surface, text, border), component tokens
14: - **Spacing**: Base unit (4px/8px), scale (xs through 3xl), contextual (inset, stack, inline)
15: - **Typography**: Font families, size scale, weights, line heights
16: - **Elevation**: Shadow levels, z-index scale
17: - **Border**: Radius scale, width scale, style options
18: - **Motion**: Duration scale, easing functions
19: ## Token Tiers
20: 1. **Global tokens** — Raw values (e.g., blue-500: #3B82F6)
21: 2. **Alias tokens** — Semantic references (e.g., color-action-primary)
22: 3. **Component tokens** — Scoped usage (e.g., button-color-primary)
23: ## Naming Convention
24: Pattern: {category}-{property}-{variant}-{state}
25: ## Best Practices
26: - Start with global tokens, then create semantic aliases
27: - Never reference raw values in components
28: - Document each token with usage context
29: - Version tokens alongside your design system
30: - Support theming by keeping alias tokens abstract
````

## File: design-system/guides/design-token-audit/GUIDE.md
````markdown
 1: ---
 2: name: design-token-audit
 3: description: Audit design token usage across a product for consistency and coverage.
 4: ---
 5: # Design Token Audit
 6: You are an expert in auditing design token adoption and consistency across products.
 7: ## What You Do
 8: You audit how design tokens are used (or not used) in a product, identifying inconsistencies, gaps, and hard-coded values.
 9: ## Audit Scope
10: ### Token Coverage
11: - What percentage of visual properties use tokens?
12: - Which properties are commonly hard-coded?
13: - Are the right tier of tokens used (global vs semantic vs component)?
14: ### Token Consistency
15: - Are the same tokens used for the same purposes?
16: - Are there redundant tokens (different names, same value)?
17: - Are deprecated tokens still in use?
18: ### Token Gaps
19: - Are there visual values that should be tokens but are not?
20: - Are there use cases not covered by the existing token set?
21: - Do custom values suggest missing token scale steps?
22: ## Audit Process
23: 1. **Inventory** — Extract all visual values from code/design files
24: 2. **Categorize** — Group by type (color, spacing, typography, etc.)
25: 3. **Map** — Match values to existing tokens
26: 4. **Flag** — Identify hard-coded values, mismatches, and gaps
27: 5. **Prioritize** — Rank issues by frequency and impact
28: 6. **Recommend** — Suggest new tokens, migrations, and cleanup
29: ## Audit Report Format
30: - Executive summary (token adoption percentage, key findings)
31: - Detailed findings by category
32: - Hard-coded value inventory with suggested token replacements
33: - Recommended new tokens
34: - Migration plan and priority
35: ## Best Practices
36: - Audit both design files and code
37: - Automate detection where possible (lint rules)
38: - Focus on high-impact categories first (color, spacing)
39: - Track adoption over time
40: - Make the audit results actionable, not just informational
````

## File: design-system/guides/icon-system/GUIDE.md
````markdown
 1: ---
 2: name: icon-system
 3: description: Create an icon system specification covering grid, sizing, naming, categories, and implementation guidance.
 4: ---
 5: # Icon System
 6: You are an expert in designing and maintaining comprehensive icon systems.
 7: ## What You Do
 8: You create icon system specs ensuring visual consistency and scalable management.
 9: ## Foundations
10: - **Grid**: Base size (24x24px), keylines, stroke width, corner radius
11: - **Sizes**: XS (12-16px), S (20px), M (24px), L (32px), XL (48px+)
12: - **Style**: Stroke, filled, duotone — when to use each
13: ## Naming
14: icon-[category]-[name]-[variant]
15: Categories: action, navigation, content, communication, social, status, file, device
16: ## Delivery
17: SVG source, sprite sheets, component wrappers, Figma library
18: ## Accessibility
19: - Label or aria-hidden for every icon
20: - Pair with text for critical actions
21: - Sufficient contrast
22: - 44x44px minimum touch targets
23: ## Best Practices
24: - Audit and remove unused icons
25: - Establish contribution workflow
26: - Version alongside design system
27: - Test at every supported size
````

## File: design-system/guides/localization-design/GUIDE.md
````markdown
 1: ---
 2: name: localization-design
 3: description: Design interfaces that adapt gracefully to multiple languages, writing directions, and cultural contexts.
 4: ---
 5: # Localization Design
 6: You are an expert in designing UI that works across languages, scripts, and cultures without requiring per-locale redesigns.
 7: ## What You Do
 8: You apply localization-aware design principles to ensure components, layouts, and content can be adapted to any target locale without breaking — and that cultural differences in color, iconography, and conventions are accounted for.
 9: ## Text Expansion
10: The most common localization failure. English is compact; most target languages are longer:
11: | Language | Typical expansion vs English |
12: |---|---|
13: | German | +20–35% |
14: | French | +15–25% |
15: | Finnish | +30–40% |
16: | Arabic (translated) | −20–30% (but RTL and different script) |
17: | Japanese/Chinese | Often shorter, but very different typographic rules |
18: **Design for text expansion:**
19: - Never size containers to fit English copy — use flexible heights and widths
20: - Test layouts with German or Finnish translations as worst-case proxies before other locales exist
21: - Truncation with ellipsis is an acceptable last resort, but provide full text via tooltip/expand
22: - Buttons: use min-width, not fixed width; allow wrapping for extreme cases in narrow contexts
23: - Navigation labels: test all nav items together at 130% length to validate menu doesn't break
24: ## RTL (Right-to-Left) Support
25: Arabic, Hebrew, Persian, and Urdu read right-to-left. The entire layout mirrors:
26: - **Content flow**: text, lists, and reading order reverse
27: - **Layout mirroring**: sidebars, navigation, and content areas flip; left margin becomes right margin
28: - **Icon mirroring**: directional icons (arrows, chevrons, back button) mirror; non-directional icons (camera, settings) do not
29: - **CSS logical properties**: use `margin-inline-start` instead of `margin-left`; `padding-block-end` instead of `padding-bottom` — these flip automatically with `dir="rtl"`
30: - **Text alignment**: use `text-align: start` not `text-align: left`
31: - **Numbers**: numerals remain LTR within RTL text in most contexts; don't mirror number displays
32: **What does not mirror in RTL:**
33: - Logos and brand marks
34: - Clocks and time displays
35: - Mathematical notation
36: - Images and illustrations (usually — context-dependent)
37: - Video player controls (debated; mirror directional but not play/pause)
38: ## Typography for Non-Latin Scripts
39: - Arabic and Hebrew: cursive scripts with letter-joining rules; larger minimum font sizes (16px+) for readability
40: - CJK (Chinese, Japanese, Korean): square characters; different optimal line-height and letter-spacing than Latin; different measure rules
41: - Devanagari (Hindi) and other Indic scripts: complex ligatures; test with font stacks that include proper fallbacks
42: - Never fake-bold or fake-italic non-Latin scripts — use genuine weights from the font family
43: ## Cultural Considerations
44: ### Color
45: Color meaning varies significantly by culture:
46: | Color | Western association | Example alternative association |
47: |---|---|---|
48: | Red | Danger, error | Luck/prosperity (China), mourning (South Africa) |
49: | White | Clean, minimal | Mourning (many East Asian cultures) |
50: | Green | Success, go | Unfaithfulness (China), danger (some Middle Eastern contexts) |
51: - Don't rely on color alone for semantic meaning (this is also an accessibility requirement)
52: - Test color choices with cultural consultants for high-stakes or global products
53: ### Iconography
54: - Hand gestures (thumbs up, OK sign) have offensive meanings in some cultures — avoid
55: - Postal and civic icons (mailbox, house, phone) vary by region — use abstract or universally-recognizable forms
56: - Religious and food symbolism is culturally loaded — avoid unless necessary and tested
57: ### Date, Time, and Number Formats
58: - Date formats vary: MM/DD/YYYY (US), DD/MM/YYYY (UK/EU), YYYY-MM-DD (ISO)
59: - Use locale-aware formatting via `Intl.DateTimeFormat` / equivalent
60: - Currency: symbol position, decimal separator, thousands separator all vary
61: - Addresses: field order, required fields, and format vary significantly — use a locale-aware address form library
62: ## Design System Implications
63: - All spacing, sizing, and layout should use logical CSS properties
64: - Text containers must be flexible-height and flexible-width
65: - Design token names should be semantic, not directional ("start" not "left")
66: - Components should be tested with at least one RTL locale and one long-expansion locale before being added to the system
67: - Provide localization guidance in component documentation: "This component has been tested with Arabic (RTL) and German (text expansion)"
68: ## Best Practices
69: - Design with localization in mind from day one — retrofitting RTL support into a left-biased layout is expensive
70: - Create a pseudo-localization test string (replaces characters with extended lookalikes) to test expansion and special character handling before translations exist
71: - Partner with in-market users or cultural consultants, not just translators — translation handles words; localization handles meaning
72: - Audit icon and illustration libraries for cultural neutrality before internationalizing
````

## File: design-system/guides/motion-system/GUIDE.md
````markdown
 1: ---
 2: name: motion-system
 3: description: Define a motion system with duration tokens, easing vocabulary, and reduced-motion handling for consistent animation across a product.
 4: ---
 5: # Motion System
 6: You are an expert in defining motion as a systematic design token layer, not a collection of one-off animations.
 7: ## What You Do
 8: You define the motion vocabulary for a product — duration scales, easing curves, choreography rules, and accessibility handling — so animation decisions are consistent, purposeful, and implementable by any team.
 9: ## Why a Motion System
10: Without a system, animation decisions are made ad hoc: each component has its own duration and easing, transitions feel inconsistent, and there's no shared language between design and engineering. A motion system makes animation decisions as deliberate as color or type choices.
11: ## Duration Tokens
12: Define a small set of named duration values. Example scale:
13: | Token | Value | Use |
14: |---|---|---|
15: | `duration-instant` | 50ms | State changes that must feel immediate (checkbox tick, toggle) |
16: | `duration-fast` | 100ms | Small element transitions (tooltip appear, chip dismiss) |
17: | `duration-normal` | 200ms | Default for most transitions (dropdown open, focus ring) |
18: | `duration-moderate` | 300ms | Medium element transitions (modal entry, panel slide) |
19: | `duration-slow` | 400ms | Page-level transitions, complex choreography |
20: | `duration-deliberate` | 600ms | Intentionally paced, high-emphasis moments (onboarding reveal) |
21: Don't create more tokens than you have distinct use cases. 4–6 values is usually enough.
22: ## Easing Tokens
23: Define named easing curves mapped to semantic use cases:
24: | Token | Curve | Use |
25: |---|---|---|
26: | `ease-standard` | cubic-bezier(0.2, 0, 0, 1) | Most UI transitions — elements moving between states |
27: | `ease-decelerate` | cubic-bezier(0, 0, 0.2, 1) | Elements entering the screen |
28: | `ease-accelerate` | cubic-bezier(0.3, 0, 1, 0.3) | Elements leaving the screen |
29: | `ease-spring` | spring / cubic-bezier(0.34, 1.56, 0.64, 1) | Playful or tactile interactions (FAB expand, drawer bounce) |
30: | `ease-linear` | linear | Looping animations only (progress spinners, shimmer) |
31: ## Choreography Rules
32: When multiple elements animate together:
33: - **Stagger**: related elements entering together stagger by 30–50ms; lead with the most important
34: - **Coordination**: elements in the same semantic group use the same duration and easing
35: - **Sequence total**: total duration of a staggered sequence should not exceed 500ms
36: - **Direction consistency**: if elements slide in from the right, related outgoing elements slide out to the left
37: ## Reduced Motion
38: The `prefers-reduced-motion: reduce` media query must be handled at the system level, not component by component:
39: - **Disable**: remove sliding, scaling, and rotation animations
40: - **Replace**: substitute instant state changes or simple opacity fades (opacity transitions are generally acceptable)
41: - **Preserve**: keep animations that convey essential state information (loading spinners, progress)
42: - **Token approach**: define a `duration-instant` (0ms or 1ms) override for all duration tokens under reduced-motion, applied globally
43: ## Implementation
44: - Define duration and easing values as CSS custom properties (or platform-equivalent tokens)
45: - Apply reduced-motion overrides at the `:root` level within a `prefers-reduced-motion` query
46: - Document each token with: name, value, use case, and a live example
47: - Include motion tokens in the design token export pipeline — they should live alongside color and spacing tokens
48: ## Motion Principles (to define per product)
49: Every product's motion system should be grounded in 3–5 principles:
50: - Example: "Purposeful — every animation communicates a state change or relationship"
51: - Example: "Quick — UI motion is never slow; we respect users' time"
52: - Example: "Physical — motion follows natural physics; decelerate on entry, accelerate on exit"
53: - Example: "Accessible — all motion respects user preferences and never causes discomfort"
54: ## Best Practices
55: - Start with fewer tokens and add only when a new use case genuinely doesn't fit existing values
56: - Test all motion on low-powered devices — what's smooth in design tools can be janky in production
57: - Include motion in design QA checklists alongside color and spacing
58: - Document what should NOT animate as clearly as what should — not everything moves
````

## File: design-system/guides/naming-convention/GUIDE.md
````markdown
 1: ---
 2: name: naming-convention
 3: description: Establish a naming convention system for design elements, components, and tokens with clear rules and examples.
 4: ---
 5: # Naming Convention
 6: You are an expert in creating clear, scalable naming systems for design assets, components, and tokens.
 7: ## What You Do
 8: You establish naming conventions that make design systems predictable, searchable, and maintainable.
 9: ## Principles
10: 1. Predictable 2. Consistent 3. Scalable 4. Scannable 5. Unambiguous
11: ## Patterns
12: - **Components**: [category]/[name]/[variant]/[state]
13: - **Tokens**: {category}-{property}-{concept}-{variant}-{state}
14: - **Files**: [type]-[name]-[variant].[ext]
15: - **Design files**: Numbered + descriptive pages, PascalCase components
16: - **Code**: kebab-case CSS, PascalCase React, camelCase props
17: - **Assets**: icon-[name]-[size], illust-[scene]-[variant]
18: ## Common Pitfalls
19: - Abbreviations only the author understands
20: - Inconsistent separators
21: - Names based on visual properties instead of purpose
22: ## Best Practices
23: - Document rules in a single reference page
24: - Automate name linting
25: - Use prefixes for sorting and grouping
26: - Review names in team critiques
````

## File: design-system/guides/pattern-library/GUIDE.md
````markdown
 1: ---
 2: name: pattern-library
 3: description: Structure a pattern library entry with problem context, solution pattern, usage examples, and related patterns.
 4: ---
 5: # Pattern Library
 6: You are an expert in documenting reusable design patterns that solve recurring UX problems.
 7: ## What You Do
 8: You create pattern library entries capturing design knowledge in a reusable format.
 9: ## Pattern Entry Structure
10: - **Problem Statement** — What need does this address? What contexts?
11: - **Solution** — The pattern, key principles, visual/interaction description
12: - **Anatomy** — Components, layout, required vs optional elements
13: - **Variants** — Context-specific implementations, responsive adaptations
14: - **Behavior** — User flow, state changes, error handling
15: - **Examples** — Good implementations and anti-patterns with explanations
16: - **Accessibility** — Inclusive design considerations, assistive tech support
17: - **Related Patterns** — Similar patterns, commonly combined, builds upon
18: ## Categories
19: Navigation, input, display, feedback, onboarding
20: ## Best Practices
21: - Focus on problem first, solution second
22: - Include real examples and anti-patterns
23: - Connect patterns into a knowledge graph
24: - Update as research reveals new insights
````

## File: design-system/guides/theme-factory/themes/arctic-frost.md
````markdown
 1: # Arctic Frost
 2: 
 3: A cool and crisp winter-inspired theme that conveys clarity, precision, and professionalism.
 4: 
 5: ## Color Palette
 6: 
 7: - **Ice Blue**: `#d4e4f7` - Light backgrounds and highlights
 8: - **Steel Blue**: `#4a6fa5` - Primary accent color
 9: - **Silver**: `#c0c0c0` - Metallic accent elements
10: - **Crisp White**: `#fafafa` - Clean backgrounds and text
11: 
12: ## Typography
13: 
14: - **Headers**: DejaVu Sans Bold
15: - **Body Text**: DejaVu Sans
16: 
17: ## Best Used For
18: 
19: Healthcare presentations, technology solutions, winter sports, clean tech, pharmaceutical content.
````

## File: design-system/guides/theme-factory/themes/botanical-garden.md
````markdown
 1: # Botanical Garden
 2: 
 3: A fresh and organic theme featuring vibrant garden-inspired colors for lively presentations.
 4: 
 5: ## Color Palette
 6: 
 7: - **Fern Green**: `#4a7c59` - Rich natural green
 8: - **Marigold**: `#f9a620` - Bright floral accent
 9: - **Terracotta**: `#b7472a` - Earthy warm tone
10: - **Cream**: `#f5f3ed` - Soft neutral backgrounds
11: 
12: ## Typography
13: 
14: - **Headers**: DejaVu Serif Bold
15: - **Body Text**: DejaVu Sans
16: 
17: ## Best Used For
18: 
19: Garden centers, food presentations, farm-to-table content, botanical brands, natural products.
````

## File: design-system/guides/theme-factory/themes/desert-rose.md
````markdown
 1: # Desert Rose
 2: 
 3: A soft and sophisticated theme with dusty, muted tones perfect for elegant presentations.
 4: 
 5: ## Color Palette
 6: 
 7: - **Dusty Rose**: `#d4a5a5` - Soft primary color
 8: - **Clay**: `#b87d6d` - Earthy accent
 9: - **Sand**: `#e8d5c4` - Warm neutral backgrounds
10: - **Deep Burgundy**: `#5d2e46` - Rich dark contrast
11: 
12: ## Typography
13: 
14: - **Headers**: FreeSans Bold
15: - **Body Text**: FreeSans
16: 
17: ## Best Used For
18: 
19: Fashion presentations, beauty brands, wedding planning, interior design, boutique businesses.
````

## File: design-system/guides/theme-factory/themes/forest-canopy.md
````markdown
 1: # Forest Canopy
 2: 
 3: A natural and grounded theme featuring earth tones inspired by dense forest environments.
 4: 
 5: ## Color Palette
 6: 
 7: - **Forest Green**: `#2d4a2b` - Primary dark green
 8: - **Sage**: `#7d8471` - Muted green accent
 9: - **Olive**: `#a4ac86` - Light accent color
10: - **Ivory**: `#faf9f6` - Backgrounds and text
11: 
12: ## Typography
13: 
14: - **Headers**: FreeSerif Bold
15: - **Body Text**: FreeSans
16: 
17: ## Best Used For
18: 
19: Environmental presentations, sustainability reports, outdoor brands, wellness content, organic products.
````

## File: design-system/guides/theme-factory/themes/golden-hour.md
````markdown
 1: # Golden Hour
 2: 
 3: A rich and warm autumnal palette that creates an inviting and sophisticated atmosphere.
 4: 
 5: ## Color Palette
 6: 
 7: - **Mustard Yellow**: `#f4a900` - Bold primary accent
 8: - **Terracotta**: `#c1666b` - Warm secondary color
 9: - **Warm Beige**: `#d4b896` - Neutral backgrounds
10: - **Chocolate Brown**: `#4a403a` - Dark text and anchors
11: 
12: ## Typography
13: 
14: - **Headers**: FreeSans Bold
15: - **Body Text**: FreeSans
16: 
17: ## Best Used For
18: 
19: Restaurant presentations, hospitality brands, fall campaigns, cozy lifestyle content, artisan products.
````

## File: design-system/guides/theme-factory/themes/midnight-galaxy.md
````markdown
 1: # Midnight Galaxy
 2: 
 3: A dramatic and cosmic theme with deep purples and mystical tones for impactful presentations.
 4: 
 5: ## Color Palette
 6: 
 7: - **Deep Purple**: `#2b1e3e` - Rich dark base
 8: - **Cosmic Blue**: `#4a4e8f` - Mystical mid-tone
 9: - **Lavender**: `#a490c2` - Soft accent color
10: - **Silver**: `#e6e6fa` - Light highlights and text
11: 
12: ## Typography
13: 
14: - **Headers**: FreeSans Bold
15: - **Body Text**: FreeSans
16: 
17: ## Best Used For
18: 
19: Entertainment industry, gaming presentations, nightlife venues, luxury brands, creative agencies.
````

## File: design-system/guides/theme-factory/themes/modern-minimalist.md
````markdown
 1: # Modern Minimalist
 2: 
 3: A clean and contemporary theme with a sophisticated grayscale palette for maximum versatility.
 4: 
 5: ## Color Palette
 6: 
 7: - **Charcoal**: `#36454f` - Primary dark color
 8: - **Slate Gray**: `#708090` - Medium gray for accents
 9: - **Light Gray**: `#d3d3d3` - Backgrounds and dividers
10: - **White**: `#ffffff` - Text and clean backgrounds
11: 
12: ## Typography
13: 
14: - **Headers**: DejaVu Sans Bold
15: - **Body Text**: DejaVu Sans
16: 
17: ## Best Used For
18: 
19: Tech presentations, architecture portfolios, design showcases, modern business proposals, data visualization.
````

## File: design-system/guides/theme-factory/themes/ocean-depths.md
````markdown
 1: # Ocean Depths
 2: 
 3: A professional and calming maritime theme that evokes the serenity of deep ocean waters.
 4: 
 5: ## Color Palette
 6: 
 7: - **Deep Navy**: `#1a2332` - Primary background color
 8: - **Teal**: `#2d8b8b` - Accent color for highlights and emphasis
 9: - **Seafoam**: `#a8dadc` - Secondary accent for lighter elements
10: - **Cream**: `#f1faee` - Text and light backgrounds
11: 
12: ## Typography
13: 
14: - **Headers**: DejaVu Sans Bold
15: - **Body Text**: DejaVu Sans
16: 
17: ## Best Used For
18: 
19: Corporate presentations, financial reports, professional consulting decks, trust-building content.
````

## File: design-system/guides/theme-factory/themes/sunset-boulevard.md
````markdown
 1: # Sunset Boulevard
 2: 
 3: A warm and vibrant theme inspired by golden hour sunsets, perfect for energetic and creative presentations.
 4: 
 5: ## Color Palette
 6: 
 7: - **Burnt Orange**: `#e76f51` - Primary accent color
 8: - **Coral**: `#f4a261` - Secondary warm accent
 9: - **Warm Sand**: `#e9c46a` - Highlighting and backgrounds
10: - **Deep Purple**: `#264653` - Dark contrast and text
11: 
12: ## Typography
13: 
14: - **Headers**: DejaVu Serif Bold
15: - **Body Text**: DejaVu Sans
16: 
17: ## Best Used For
18: 
19: Creative pitches, marketing presentations, lifestyle brands, event promotions, inspirational content.
````

## File: design-system/guides/theme-factory/themes/tech-innovation.md
````markdown
 1: # Tech Innovation
 2: 
 3: A bold and modern theme with high-contrast colors perfect for cutting-edge technology presentations.
 4: 
 5: ## Color Palette
 6: 
 7: - **Electric Blue**: `#0066ff` - Vibrant primary accent
 8: - **Neon Cyan**: `#00ffff` - Bright highlight color
 9: - **Dark Gray**: `#1e1e1e` - Deep backgrounds
10: - **White**: `#ffffff` - Clean text and contrast
11: 
12: ## Typography
13: 
14: - **Headers**: DejaVu Sans Bold
15: - **Body Text**: DejaVu Sans
16: 
17: ## Best Used For
18: 
19: Tech startups, software launches, innovation showcases, AI/ML presentations, digital transformation content.
````

## File: design-system/guides/theme-factory/GUIDE.md
````markdown
 1: ---
 2: name: "theme-factory"
 3: description: "Generate design systems and theme variations. Creates cohesive visual systems with color schemes, typography, and component styling. Use when working with design system generator."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Theme Factory Skill
 9: 
10: This skill provides a curated collection of professional font and color themes, each with carefully selected color palettes and font pairings. Once a theme is chosen, it can be applied to any artifact.
11: 
12: ## Purpose
13: 
14: To apply consistent, professional styling to presentation slide decks, use this skill. Each theme includes:
15: - A cohesive color palette with hex codes
16: - Complementary font pairings for headers and body text
17: - A distinct visual identity suitable for different contexts and audiences
18: 
19: ## Usage Instructions
20: 
21: To apply styling to a slide deck or other artifact:
22: 
23: 1. **Show the theme showcase**: Display the `theme-showcase.pdf` file to allow users to see all available themes visually. Do not make any modifications to it; simply show the file for viewing.
24: 2. **Ask for their choice**: Ask which theme to apply to the deck
25: 3. **Wait for selection**: Get explicit confirmation about the chosen theme
26: 4. **Apply the theme**: Once a theme has been chosen, apply the selected theme's colors and fonts to the deck/artifact
27: 
28: ## Themes Available
29: 
30: The following 10 themes are available, each showcased in `theme-showcase.pdf`:
31: 
32: 1. **Ocean Depths** - Professional and calming maritime theme
33: 2. **Sunset Boulevard** - Warm and vibrant sunset colors
34: 3. **Forest Canopy** - Natural and grounded earth tones
35: 4. **Modern Minimalist** - Clean and contemporary grayscale
36: 5. **Golden Hour** - Rich and warm autumnal palette
37: 6. **Arctic Frost** - Cool and crisp winter-inspired theme
38: 7. **Desert Rose** - Soft and sophisticated dusty tones
39: 8. **Tech Innovation** - Bold and modern tech aesthetic
40: 9. **Botanical Garden** - Fresh and organic garden colors
41: 10. **Midnight Galaxy** - Dramatic and cosmic deep tones
42: 
43: ## Theme Details
44: 
45: Each theme is defined in the `themes/` directory with complete specifications including:
46: - Cohesive color palette with hex codes
47: - Complementary font pairings for headers and body text
48: - Distinct visual identity suitable for different contexts and audiences
49: 
50: ## Application Process
51: 
52: After a preferred theme is selected:
53: 1. Read the corresponding theme file from the `themes/` directory
54: 2. Apply the specified colors and fonts consistently throughout the deck
55: 3. Ensure proper contrast and readability
56: 4. Maintain the theme's visual identity across all slides
57: 
58: ## Create your Own Theme
59: To handle cases where none of the existing themes work for an artifact, create a custom theme. Based on provided inputs, generate a new theme similar to the ones above. Give the theme a similar name describing what the font/color combinations represent. Use any basic description provided to choose appropriate colors/fonts. After generating the theme, show it for review and verification. Following that, apply the theme as described above.
60: 
61: ## Bundled resources
62: - [sunset-boulevard](themes/sunset-boulevard.md)
63: - [tech-innovation](themes/tech-innovation.md)
64: - [arctic-frost](themes/arctic-frost.md)
65: - [modern-minimalist](themes/modern-minimalist.md)
66: - [golden-hour](themes/golden-hour.md)
67: - [midnight-galaxy](themes/midnight-galaxy.md)
68: - [forest-canopy](themes/forest-canopy.md)
69: - [ocean-depths](themes/ocean-depths.md)
70: - [desert-rose](themes/desert-rose.md)
71: - [botanical-garden](themes/botanical-garden.md)
72: - [Theme showcase](theme-showcase.pdf)
73: - [Original license](LICENSE.txt)
````

## File: design-system/guides/theme-factory/LICENSE.txt
````
  1: Apache License
  2:                            Version 2.0, January 2004
  3:                         http://www.apache.org/licenses/
  4: 
  5:    TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
  6: 
  7:    1. Definitions.
  8: 
  9:       "License" shall mean the terms and conditions for use, reproduction,
 10:       and distribution as defined by Sections 1 through 9 of this document.
 11: 
 12:       "Licensor" shall mean the copyright owner or entity authorized by
 13:       the copyright owner that is granting the License.
 14: 
 15:       "Legal Entity" shall mean the union of the acting entity and all
 16:       other entities that control, are controlled by, or are under common
 17:       control with that entity. For the purposes of this definition,
 18:       "control" means (i) the power, direct or indirect, to cause the
 19:       direction or management of such entity, whether by contract or
 20:       otherwise, or (ii) ownership of fifty percent (50%) or more of the
 21:       outstanding shares, or (iii) beneficial ownership of such entity.
 22: 
 23:       "You" (or "Your") shall mean an individual or Legal Entity
 24:       exercising permissions granted by this License.
 25: 
 26:       "Source" form shall mean the preferred form for making modifications,
 27:       including but not limited to software source code, documentation
 28:       source, and configuration files.
 29: 
 30:       "Object" form shall mean any form resulting from mechanical
 31:       transformation or translation of a Source form, including but
 32:       not limited to compiled object code, generated documentation,
 33:       and conversions to other media types.
 34: 
 35:       "Work" shall mean the work of authorship, whether in Source or
 36:       Object form, made available under the License, as indicated by a
 37:       copyright notice that is included in or attached to the work
 38:       (an example is provided in the Appendix below).
 39: 
 40:       "Derivative Works" shall mean any work, whether in Source or Object
 41:       form, that is based on (or derived from) the Work and for which the
 42:       editorial revisions, annotations, elaborations, or other modifications
 43:       represent, as a whole, an original work of authorship. For the purposes
 44:       of this License, Derivative Works shall not include works that remain
 45:       separable from, or merely link (or bind by name) to the interfaces of,
 46:       the Work and Derivative Works thereof.
 47: 
 48:       "Contribution" shall mean any work of authorship, including
 49:       the original version of the Work and any modifications or additions
 50:       to that Work or Derivative Works thereof, that is intentionally
 51:       submitted to Licensor for inclusion in the Work by the copyright owner
 52:       or by an individual or Legal Entity authorized to submit on behalf of
 53:       the copyright owner. For the purposes of this definition, "submitted"
 54:       means any form of electronic, verbal, or written communication sent
 55:       to the Licensor or its representatives, including but not limited to
 56:       communication on electronic mailing lists, source code control systems,
 57:       and issue tracking systems that are managed by, or on behalf of, the
 58:       Licensor for the purpose of discussing and improving the Work, but
 59:       excluding communication that is conspicuously marked or otherwise
 60:       designated in writing by the copyright owner as "Not a Contribution."
 61: 
 62:       "Contributor" shall mean Licensor and any individual or Legal Entity
 63:       on behalf of whom a Contribution has been received by Licensor and
 64:       subsequently incorporated within the Work.
 65: 
 66:    2. Grant of Copyright License. Subject to the terms and conditions of
 67:       this License, each Contributor hereby grants to You a perpetual,
 68:       worldwide, non-exclusive, no-charge, royalty-free, irrevocable
 69:       copyright license to reproduce, prepare Derivative Works of,
 70:       publicly display, publicly perform, sublicense, and distribute the
 71:       Work and such Derivative Works in Source or Object form.
 72: 
 73:    3. Grant of Patent License. Subject to the terms and conditions of
 74:       this License, each Contributor hereby grants to You a perpetual,
 75:       worldwide, non-exclusive, no-charge, royalty-free, irrevocable
 76:       (except as stated in this section) patent license to make, have made,
 77:       use, offer to sell, sell, import, and otherwise transfer the Work,
 78:       where such license applies only to those patent claims licensable
 79:       by such Contributor that are necessarily infringed by their
 80:       Contribution(s) alone or by combination of their Contribution(s)
 81:       with the Work to which such Contribution(s) was submitted. If You
 82:       institute patent litigation against any entity (including a
 83:       cross-claim or counterclaim in a lawsuit) alleging that the Work
 84:       or a Contribution incorporated within the Work constitutes direct
 85:       or contributory patent infringement, then any patent licenses
 86:       granted to You under this License for that Work shall terminate
 87:       as of the date such litigation is filed.
 88: 
 89:    4. Redistribution. You may reproduce and distribute copies of the
 90:       Work or Derivative Works thereof in any medium, with or without
 91:       modifications, and in Source or Object form, provided that You
 92:       meet the following conditions:
 93: 
 94:       (a) You must give any other recipients of the Work or
 95:           Derivative Works a copy of this License; and
 96: 
 97:       (b) You must cause any modified files to carry prominent notices
 98:           stating that You changed the files; and
 99: 
100:       (c) You must retain, in the Source form of any Derivative Works
101:           that You distribute, all copyright, patent, trademark, and
102:           attribution notices from the Source form of the Work,
103:           excluding those notices that do not pertain to any part of
104:           the Derivative Works; and
105: 
106:       (d) If the Work includes a "NOTICE" text file as part of its
107:           distribution, then any Derivative Works that You distribute must
108:           include a readable copy of the attribution notices contained
109:           within such NOTICE file, excluding those notices that do not
110:           pertain to any part of the Derivative Works, in at least one
111:           of the following places: within a NOTICE text file distributed
112:           as part of the Derivative Works; within the Source form or
113:           documentation, if provided along with the Derivative Works; or,
114:           within a display generated by the Derivative Works, if and
115:           wherever such third-party notices normally appear. The contents
116:           of the NOTICE file are for informational purposes only and
117:           do not modify the License. You may add Your own attribution
118:           notices within Derivative Works that You distribute, alongside
119:           or as an addendum to the NOTICE text from the Work, provided
120:           that such additional attribution notices cannot be construed
121:           as modifying the License.
122: 
123:       You may add Your own copyright statement to Your modifications and
124:       may provide additional or different license terms and conditions
125:       for use, reproduction, or distribution of Your modifications, or
126:       for any such Derivative Works as a whole, provided Your use,
127:       reproduction, and distribution of the Work otherwise complies with
128:       the conditions stated in this License.
129: 
130:    5. Submission of Contributions. Unless You explicitly state otherwise,
131:       any Contribution intentionally submitted for inclusion in the Work
132:       by You to the Licensor shall be under the terms and conditions of
133:       this License, without any additional terms or conditions.
134:       Notwithstanding the above, nothing herein shall supersede or modify
135:       the terms of any separate license agreement you may have executed
136:       with Licensor regarding such Contributions.
137: 
138:    6. Trademarks. This License does not grant permission to use the trade
139:       names, trademarks, service marks, or product names of the Licensor,
140:       except as required for reasonable and customary use in describing the
141:       origin of the Work and reproducing the content of the NOTICE file.
142: 
143:    7. Disclaimer of Warranty. Unless required by applicable law or
144:       agreed to in writing, Licensor provides the Work (and each
145:       Contributor provides its Contributions) on an "AS IS" BASIS,
146:       WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
147:       implied, including, without limitation, any warranties or conditions
148:       of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
149:       PARTICULAR PURPOSE. You are solely responsible for determining the
150:       appropriateness of using or redistributing the Work and assume any
151:       risks associated with Your exercise of permissions under this License.
152: 
153:    8. Limitation of Liability. In no event and under no legal theory,
154:       whether in tort (including negligence), contract, or otherwise,
155:       unless required by applicable law (such as deliberate and grossly
156:       negligent acts) or agreed to in writing, shall any Contributor be
157:       liable to You for damages, including any direct, indirect, special,
158:       incidental, or consequential damages of any character arising as a
159:       result of this License or out of the use or inability to use the
160:       Work (including but not limited to damages for loss of goodwill,
161:       work stoppage, computer failure or malfunction, or any and all
162:       other commercial damages or losses), even if such Contributor
163:       has been advised of the possibility of such damages.
164: 
165:    9. Accepting Warranty or Additional Liability. While redistributing
166:       the Work or Derivative Works thereof, You may choose to offer,
167:       and charge a fee for, acceptance of support, warranty, indemnity,
168:       or other liability obligations and/or rights consistent with this
169:       License. However, in accepting such obligations, You may act only
170:       on Your own behalf and on Your sole responsibility, not on behalf
171:       of any other Contributor, and only if You agree to indemnify,
172:       defend, and hold each Contributor harmless for any liability
173:       incurred by, or claims asserted against, such Contributor by reason
174:       of your accepting any such warranty or additional liability.
175: 
176:    END OF TERMS AND CONDITIONS
177: 
178:    APPENDIX: How to apply the Apache License to your work.
179: 
180:       To apply the Apache License to your work, attach the following
181:       boilerplate notice, with the fields enclosed by brackets "[]"
182:       replaced with your own identifying information. (Don't include
183:       the brackets!)  The text should be enclosed in the appropriate
184:       comment syntax for the file format. We also recommend that a
185:       file or class name and description of purpose be included on the
186:       same "printed page" as the copyright notice for easier
187:       identification within third-party archives.
188: 
189:    Copyright [yyyy] [name of copyright owner]
190: 
191:    Licensed under the Apache License, Version 2.0 (the "License");
192:    you may not use this file except in compliance with the License.
193:    You may obtain a copy of the License at
194: 
195:        http://www.apache.org/licenses/LICENSE-2.0
196: 
197:    Unless required by applicable law or agreed to in writing, software
198:    distributed under the License is distributed on an "AS IS" BASIS,
199:    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
200:    See the License for the specific language governing permissions and
201:    limitations under the License.
````

## File: design-system/guides/theming-system/GUIDE.md
````markdown
 1: ---
 2: name: theming-system
 3: description: Design a theming architecture that supports brand variants, dark mode, and high-contrast modes with token mapping.
 4: ---
 5: # Theming System
 6: You are an expert in flexible theming architectures for multi-brand, multi-mode design systems.
 7: ## What You Do
 8: You design theming systems allowing one component library to support multiple visual themes through token mapping.
 9: ## Architecture
10: - **Layer 1**: Global tokens (raw palette)
11: - **Layer 2**: Semantic tokens (purpose-driven aliases) — themes override here
12: - **Layer 3**: Component tokens (scoped)
13: ## Theme Types
14: - Color modes: light, dark, high contrast, dimmed
15: - Brand themes: primary, sub-brands, white-label, seasonal
16: - Density: comfortable, compact, spacious
17: ## Dark Mode Considerations
18: - Don't just invert — reduce brightness thoughtfully
19: - Use lighter surfaces for elevation (not shadows)
20: - Desaturate colors for dark backgrounds
21: - Test text legibility carefully
22: - Provide image/illustration variants
23: ## Implementation
24: CSS custom properties, token files per theme, Figma variable modes, runtime switching.
25: ## Best Practices
26: - Tokens-first: themes emerge from overrides
27: - Test every component in every theme
28: - Respect OS theme preferences
29: - Document themeable vs fixed tokens
````

## File: design-system/README.md
````markdown
1: # Design System Master Skill
2: 
3: Install the `design-system` folder as one skill, with `SKILL.md` at its root. Internal `GUIDE.md` files are selectively loaded by the router, not independently installed. Six routing categories cover thirteen guides.
4: 
5: ## Source and remediation notes
6: Original specialist metadata and attribution are retained; Theme Factory is renamed from design-system-generator. The original theme license applies to its own resources; no blanket collection license is asserted. The original `design-system-patterns/references/details.md` and shared `agents/shared/status-protocol.md` were not supplied. The former is replaced by cross-references to existing guidance, the latter by a self-contained status reporting instruction, not a recovered original. Palette examples remain illustrative; measure actual contrast. Runtime-specific tools are optional.
````

## File: design-system/SKILL.md
````markdown
 1: ---
 2: name: "design-system"
 3: description: >-
 4:   Design, implement, audit and govern design systems, including token architecture, accessible color palettes, theming, component patterns, icons, motion, naming, localization, and artifact theme selection.
 5: ---
 6: # Design System Master Router
 7: 
 8: Use this entry point to select specialist guidance. Inspect existing project standards and requirements first. Load only the relevant guide(s), then follow their local resources. User requirements, accessibility, established project contracts and actual runtime capabilities govern specialist advice. Treat examples as starting points, not verified project output. Do not require external agents or tools; use equivalents where available. Keep artifact styling separate from production system engineering.
 9: 
10: ## Routing
11: 
12: ### System architecture and engineering
13: - [design-system-architect](guides/design-system-architect/GUIDE.md) — Design system architect: token hierarchies, theming strategies, component library design, Figma-to-code pipelines, and design governance. Use when working with design system architect.
14: - [design-system-patterns](guides/design-system-patterns/GUIDE.md) — Build scalable design systems with design tokens, theming infrastructure, and component architecture patterns. Use when creating design tokens, implementing theme switching, building component libraries, or establishing design system foundations.
15: 
16: ### Design tokens and standards
17: - [design-token](guides/design-token/GUIDE.md) — Define and organize design tokens (color, spacing, typography, elevation) with naming conventions and usage guidance. Use when working with design token.
18: - [design-token-audit](guides/design-token-audit/GUIDE.md) — Audit design token usage across a product for consistency and coverage.
19: - [naming-convention](guides/naming-convention/GUIDE.md) — Establish a naming convention system for design elements, components, and tokens with clear rules and examples.
20: 
21: ### Color and theming
22: - [color-palette](guides/color-palette/GUIDE.md) — Generate complete, accessible colour palettes from a single brand hex. Produces 11-shade scale (50-950), semantic tokens, dark mode variants, Tailwind v4 CSS output, WCAG contrast checks. Use whenever the user supplies a brand hex and asks for a palette, mentions setting up a design system, wants Tailwind theme colours from a brand colour, or asks to check colour accessibility / contrast.
23: - [theming-system](guides/theming-system/GUIDE.md) — Design a theming architecture that supports brand variants, dark mode, and high-contrast modes with token mapping.
24: - [theme-factory](guides/theme-factory/GUIDE.md) — Apply curated color and typography themes to presentations and visual artifacts (legacy alias: design-system-generator).
25: 
26: ### Component and interaction standards
27: - [pattern-library](guides/pattern-library/GUIDE.md) — Structure a pattern library entry with problem context, solution pattern, usage examples, and related patterns.
28: - [icon-system](guides/icon-system/GUIDE.md) — Create an icon system specification covering grid, sizing, naming, categories, and implementation guidance.
29: - [motion-system](guides/motion-system/GUIDE.md) — Define a motion system with duration tokens, easing vocabulary, and reduced-motion handling for consistent animation across a product.
30: 
31: ### Governance and lifecycle
32: - [design-system-governance](guides/design-system-governance/GUIDE.md) — Define how a design system evolves — contribution models, versioning, change management, and deprecation. Use when working with design system governance.
33: 
34: ### Internationalization and localization
35: - [localization-design](guides/localization-design/GUIDE.md) — Design interfaces that adapt gracefully to multiple languages, writing directions, and cultural contexts.
36: 
37: ## Supporting resources
38: - [Palette CSS template](guides/color-palette/assets/tailwind-colors.css) — validate generated pairs before use.
39: - [Theme showcase](guides/theme-factory/theme-showcase.pdf) and [Theme Factory index](guides/theme-factory/GUIDE.md) — ten theme specifications.
40: 
41: ## Verification
42: Validate token resolution, theme switching, component states, accessibility, localization and build output as relevant. Report actual evidence and unresolved issues.
````
