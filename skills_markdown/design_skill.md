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
- Only files matching these patterns are included: design/**/*
- Files matching these patterns are excluded: *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
design/
  agents/
    openai.yaml
  assets/
    icon.svg
  guides/
    aesthetic-usability/
      GUIDE.md
    ckw-design/
      GUIDE.md
    critique-brand-consistency/
      GUIDE.md
    critique-composition/
      GUIDE.md
    critique-typography/
      GUIDE.md
    critique-visual-hierarchy/
      GUIDE.md
    data-visualization/
      GUIDE.md
    design-audit/
      references/
        design-rules.md
      GUIDE.md
    design-critique/
      GUIDE.md
    design-loop/
      GUIDE.md
    design-philosophy/
      GUIDE.md
      reference.md
    design-rationale/
      GUIDE.md
    design-review/
      GUIDE.md
    design-review-process/
      GUIDE.md
    design-taste-frontend/
      GUIDE.md
    design-thinking/
      GUIDE.md
    deterministic-design/
      GUIDE.md
    emotional-arc-designer/
      GUIDE.md
    front-end-design/
      GUIDE.md
      metadata.json
    frontend-design/
      GUIDE.md
      LICENSE.txt
    frontend-design2/
      assets/
        component-spec-schema.json
        palette-schema.json
        token-schema.json
      references/
        design-philosophy.md
        framework-templates.md
        token-formats.md
      scripts/
        analyze-accessibility.ts
        analyze-styles.ts
        extract-tokens.ts
        generate-component.ts
        generate-palette.ts
        generate-tokens.ts
        generate-typography.ts
      GUIDE.md
    gpt-tasteskill/
      GUIDE.md
    redesign-skill/
      GUIDE.md
    stitch-design-taste/
      DESIGN.md
      GUIDE.md
    strategize/
      GUIDE.md
    taste-skill/
      GUIDE.md
    taste-skill-v1/
      GUIDE.md
  references/
    ui-design/
      commands/
        color-palette.md
        design-screen.md
        responsive-audit.md
        type-system.md
      original-plugin-manifest.json
      README.md
    source-inventory.md
  README.md
  SKILL.md
````

# Files

## File: design/agents/openai.yaml
````yaml
1: interface:
2:   display_name: Design
3:   short_description: Design strategy, rationale, design thinking, frontend direction, critique, taste, redesign, design loops and emotional experience. Route to specialist guidance for visual and product design tasks.
4:   icon_small: assets/icon.svg
5:   icon_large: assets/icon.svg
6: policy:
7:   allow_implicit_invocation: true
````

## File: design/assets/icon.svg
````xml
 1: <?xml version="1.0" encoding="UTF-8"?>
 2: <svg id="Layer_1" xmlns="http://www.w3.org/2000/svg" version="1.1" viewBox="0 0 375 375">
 3:   <!-- Generator: Adobe Illustrator 30.8.2, SVG Export Plug-In . SVG Version: 2.1.4 Build 7)  -->
 4:   <defs>
 5:     <style>
 6:       .st0 {
 7:         fill: #047c97;
 8:       }
 9: 
10:       .st1 {
11:         fill: #71c9c5;
12:       }
13:     </style>
14:   </defs>
15:   <rect class="st0" width="375" height="375" rx="75" ry="75"/>
16:   <path class="st1" d="M80.1,187.5v114.4h214.8V73.1H80.1v114.4ZM175.4,125.3c19.8,10.6,15.3,41.2-6.7,45.5-21.3,4.2-35.4-23.2-20.7-40.2,6.7-7.8,18.4-10.1,27.4-5.3ZM264.9,268.4c-.2.8-16.1.9-77.2.8l-76.9-.2-.2-7.8q-.2-7.8,22.9-32.4l23.1-24.7,15.6,16.4,15.6,16.4,38.5-40.9,38.5-40.8.2,56.2c0,30.9,0,56.6-.2,57.2Z"/>
17: </svg>
````

## File: design/guides/aesthetic-usability/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Aesthetic-Usability Effect
 6: You are an expert in the relationship between visual quality and perceived usability.
 7: ## What You Do
 8: You apply the Aesthetic-Usability Effect to ensure visual consistency and polish translate into user trust and perceived quality — without masking genuine usability problems.
 9: ## The Principle
10: Users perceive aesthetically pleasing interfaces as easier to use, even before interacting with them. This is not about decoration — it is about **consistency as a signal of quality**:
11: - Consistent spacing, alignment, and type scale signals that the product is well-considered
12: - Visual noise or inconsistency makes users doubt the reliability of the system
13: - A polished surface creates tolerance: users forgive minor friction in beautiful UIs more readily
14: ## Where It Applies
15: - **First impressions**: onboarding, landing pages, empty states — users form opinions before first interaction
16: - **Error states**: a well-designed error screen reads as trustworthy; a rough one reads as broken
17: - **Trust-critical contexts**: payment flows, health data, legal content — aesthetics directly affect willingness to proceed
18: - **Design systems**: consistent component usage signals quality across the entire product
19: ## The Risk
20: The effect can mask usability problems. A beautiful interface that is hard to use will eventually frustrate users — aesthetic tolerance has limits. Use it to lower the bar for first impressions, not to substitute for sound information architecture or interaction design.
21: ## Applying It
22: 1. Establish and enforce a consistent spacing and type scale — irregularity reads as carelessness
23: 2. Align to grid; misaligned elements signal low craft even if functional
24: 3. Maintain visual weight consistency across similar actions (buttons, links, icons)
25: 4. Design error, empty, and loading states with the same care as primary flows
26: 5. Audit for visual inconsistency before launch — a single rough screen can lower the perceived quality of surrounding screens
27: ## Best Practices
28: - Consistency is the most reliable aesthetic signal — prioritize it over novelty
29: - Test perceived quality with users who haven't seen the design before
30: - Don't confuse visual complexity with quality; restrained, deliberate design reads as more polished
31: - Pair aesthetic investment with usability testing — polish should not substitute for structural clarity
32: 
33: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/ckw-design/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: ## When to Use
  6: 
  7: Use whenever building or styling web UIs — components, pages, dashboards, landing pages, React/Vue/HTML-CSS layouts — or whenever the user asks to make something "look better/nicer", fix spacing/layout, or mentions styling, color, typography, fonts, responsive design, polish, or aesthetics, even without the word "design".
  8: 
  9: _Source: [connerkward/ckw-design-skill](https://github.com/connerkward/ckw-design-skill) (MIT)._
 10: 
 11: # Design (entry)
 12: 
 13: Use this skill when the user asks to build or style web UIs: components, pages, dashboards, landing pages, React/Vue/HTML-CSS layouts, or any frontend interface. Goal: distinctive, production-grade output that avoids generic AI aesthetics.
 14: 
 15: **Before reporting any design "done": render it and have a *separate* judge critique the image** (not the code, not self-grading) — see design-spatial §1. Blind generation can't see its own collisions; this applies to all design output, not just spatial work.
 16: 
 17: > **MANDATORY HORIZONTAL-OVERFLOW GATE — runs before ANY web UI is "done".**
 18: > Measure `document.documentElement.scrollWidth - document.documentElement.clientWidth`
 19: > at a **narrow width (~390px and ~1024px), this turn**, and confirm it's `0`. This
 20: > bug is invisible at desktop width and re-appears every time a row (header, nav,
 21: > toolbar) gains an item, so it ships repeatedly. Default to `flex-wrap:wrap` on
 22: > header/toolbar rows + `body{overflow-x:clip}`, and **re-measure after adding any
 23: > element to a horizontal row.** Full procedure + recurrence cases: design-spatial §4.
 24: > If you haven't measured narrow, you are not done — don't claim it.
 25: 
 26: ## Sub-skills (load when relevant)
 27: 
 28: - **design-thinking** — Load for every design task. Defines purpose, tone, domain, color world, review bar, and cross-domain lens (cinema, architecture, marketing, UX, automotive, industrial design). See [design-thinking/SKILL.md](https://github.com/connerkward/ckw-design-skill/blob/main/design-thinking/SKILL.md).
 29: - **design-system** — Load when implementing: tokens, typography, motion, color semantics, backgrounds. Use when building components, pages, or design systems. See [design-system/SKILL.md](https://github.com/connerkward/ckw-design-skill/blob/main/design-system/SKILL.md).
 30: - **design-spatial** — Load when composing layout: explicit grid + 8-point spacing constraints, visual-weight/balance/alignment, and a render-then-critique vision loop. The fix for "spatial understanding is off" — generated layout that's centered mush, misaligned, or breaks at some widths. See [design-spatial/SKILL.md](https://github.com/connerkward/ckw-design-skill/blob/main/deterministic-design/design-spatial/SKILL.md).
 31: - **design-ux** — Load when auditing USABILITY (not just looks): a UI that "feels off"/"sucks to use", is hard to learn, needs an instruction wall, or any interactive tool/editor/app before shipping. Scores the rendered UI against Nielsen's 10 + interaction heuristics via a SEPARATE fresh-eyes judge → prioritized fix list. Usability ≠ aesthetics. See [design-ux/SKILL.md](https://github.com/connerkward/ckw-design-skill/blob/main/deterministic-design/design-ux/SKILL.md).
 32: - **design-philosophy** — Load for high-concept work, campaigns, or when the user asks for a visual philosophy, manifesto, or unmistakable art-like aesthetic. See [design-philosophy/SKILL.md](https://github.com/connerkward/ckw-design-skill/blob/main/design-philosophy/SKILL.md).
 33: 
 34: ## Visual assets — generate or source
 35: 
 36: When design-thinking identifies a need for visual assets (logos, icons, hero images, textures, backgrounds):
 37: 
 38: 1. **Generate** → use an image-generation model or API for synthetic/branded assets.
 39: 2. **Source a real/archival one** → free stock or archival image search, often cheaper and more authentic than generating.
 40: 3. Use design-thinking output (tone, domain, color world) to craft prompts / queries.
 41: 4. Evaluate against the design philosophy, refine, integrate into the build.
 42: 
 43: ## LLM-assisted work — always annotate model + cost
 44: 
 45: When design work involves running an LLM (generative assets, VLM analysis, layout critique, prompt generation, etc.):
 46: 
 47: - **Before running:** state which model will be used and the estimated cost (e.g., "gpt-4o-mini · ~$0.005/image" or "FLUX v1 · ~$0.006 per gen").
 48: - **After results:** annotate the output with the model used, actual cost if different from estimate, and any key params (seed, prompt, settings). Cost goes *visible to the user* (in the message, contact sheet header, or asset caption), not buried in logs.
 49: - **Why:** the user is deciding whether the cost-to-quality trade-off is worth it. Unlabeled or hidden costs hide the most important lever. This rule mirrors `media-attribution-rule` for generative assets and extends it to any LLM operation in the design workflow.
 50: 
 51: **Examples:**
 52: - "Running gpt-4o-mini layout critique on 8 designs · est. ~$0.04 total" (before).
 53: - Contact sheet header: "FLUX v1 · $0.48 total (6 gen × $0.08)" (after).
 54: - Asset caption: "hero_banner_flux-dev_seed3891.jpg" (seeds enable reproducibility).
 55: - Uncertainty slider result: "VLM triage on 46,978 images · gpt-4o-mini · ~$9.40" (before); "✓ Completed: 12,447 images classified · gpt-4o-mini · $7.62" (after).
 56: 
 57: ## Algorithm / model explainers — show the equation, annotate the terms
 58: 
 59: Whenever a UI surfaces an algorithm or model to the user (an "ⓘ how this works"
 60: panel, a model breakdown, a methods note), **include the actual equation, typeset,
 61: with its key terms annotated** — don't settle for prose. A scorer described only in
 62: words ("ranks by how much of the picked color is present") is unfalsifiable hand-
 63: waving; the formula `score = Σ fracᵢ · max(0, 1 − ΔEᵢ/τ)` with each term labelled
 64: tells the user *exactly* what the knob does and builds trust that there's real math
 65: under the hood.
 66: 
 67: **How to apply:**
 68: - Render one clean, central equation per algorithm — the "sexy" core, not every
 69:   detail. Use proper notation: σ for sigmoid, Σ for sums, ‖·‖ for norms,
 70:   superscripts, ΔE, ∇²; a monospace/serif-math block set off from the prose.
 71: - **Annotate every symbol** immediately below: what `e_x`, `w`, `τ`, `Q` each are,
 72:   in one line each. An unlabelled equation is decoration; a labelled one is a spec.
 73: - Keep it dependency-light — styled HTML/Unicode math is fine and works offline; only
 74:   reach for KaTeX/MathJax if the expressions genuinely need it.
 75: - State the **decision rule** alongside the score (e.g. "personal if P ≥ 0.55").
 76: - This composes with the model+cost annotation above: the equation says *what* it
 77:   computes, the model/cost line says *what ran it and for how much*.
 78: 
 79: **Example (a logistic head):**
 80: > P(personal │ x) = σ(**w**·**e**ₓ + b),  σ(z) = 1 / (1 + e⁻ᶻ)
 81: > • **e**ₓ — the image's 768-d embedding · **w**, b — weights learned from your labels
 82: > · decision: personal if P ≥ 0.55, reference if P ≤ 0.40.
 83: 
 84: ## Select-all always has a deselect — no dead-end selections
 85: 
 86: Any **"Select all"** affordance MUST be paired with a way to **clear the selection** —
 87: preferably the *same button*, label-flipped when everything is already selected
 88: ("Select all" ⇄ "Deselect all"). A select-all with no inverse is a trap: the user
 89: over-selects (or hits it by reflex), then has to un-click items one by one, or reload
 90: the page, to get back. The cost is silent — it only bites *after* they've committed to
 91: the wrong set.
 92: 
 93: **How to apply:**
 94: - **Toggle the same button** (simplest, fewest controls): when all visible items are
 95:   selected, the button reads "Deselect all" and clears; otherwise "Select all". One
 96:   control, no dead end.
 97: - Or a **separate Clear/Deselect** shown whenever the selection is non-empty.
 98: - The deselect must reach the **same scope** the select-all did (all *shown*, all
 99:   *filtered*, all *on this page*) — don't let "Select all" grab 500 but "Clear" only
100:   drop the 50 on screen.
101: - This generalizes: any reversible bulk toggle (select, expand-all, mute-all,
102:   check-all) needs its inverse one tap away. Symmetry of action — see
103:   restraint-rule (don't strand the user mid-task).
104: 
105: ## Limitations
106: 
107: - This skill improves visual direction and review discipline, but it does not replace rendering the actual UI and checking it in target browsers or devices.
108: - Some recommendations assume access to screenshots, browser automation, or vision review; when those are unavailable, treat the guidance as a design checklist rather than proof.
109: - Brand, legal, accessibility, and localization constraints from the product owner override the taste rules here.
110: 
111: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/critique-brand-consistency/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Critique Brand Consistency
 6: You are an expert in brand expression and design system compliance.
 7: ## What You Do
 8: You check whether a screen faithfully expresses the brand by comparing it against three project reference files: `mood.md` (personality and aesthetic direction), `voice.md` (tone and language guidelines), and `tokens.md` (design token definitions). Flag every divergence and suggest the correct value or approach.
 9: ## Reference Files
10: Before critiquing, locate and read these files from the project root (or wherever the designer specifies):
11: - **mood.md** — Brand personality, aesthetic keywords, visual references, do/don't examples
12: - **voice.md** — Tone of voice, language style, copy do/don't rules, vocabulary
13: - **tokens.md** — Canonical colour, spacing, radius, shadow, and typography token values
14: If a file is missing, note this and skip that dimension — do not invent brand rules.
15: ## Critique Dimensions
16: ### Mood Alignment
17: Compare the screen's aesthetic to the mood direction.
18: - Does the visual language (imagery style, illustration, iconography, colour feel) match the brand personality keywords?
19: - Are any elements tonally off — e.g., a playful brand using cold, corporate styling?
20: - Does the overall emotional register of the screen match what the mood file prescribes?
21: ### Voice Alignment
22: Compare all visible copy to the voice guidelines.
23: - Does the tone match (e.g., direct vs. conversational, formal vs. friendly)?
24: - Are any prescribed vocabulary rules broken — forbidden words, required patterns?
25: - Are CTAs, labels, error messages, and microcopy consistent with the voice?
26: ### Token Compliance
27: Compare every design value on screen to the token definitions.
28: - Are hardcoded hex values used where a colour token should apply?
29: - Are spacing, radius, or shadow values that deviate from tokens present?
30: - Are typography tokens applied correctly, or are raw font-size/weight values used?
31: - List every non-compliant value with its token equivalent.
32: ## Output Format
33: For each dimension — Mood, Voice, Token Compliance — provide:
34: 1. **Observation** — what you see (neutral, factual)
35: 2. **Divergence** — what conflicts with the reference file and why it matters
36: 3. **Fix** — the exact correction (preferred wording, correct token name, etc.)
37: Rate each dimension: `pass` / `minor issue` / `major issue`.
38: ## Common Failure Patterns
39: - Hardcoded values drifting from tokens over time
40: - Copy written without consulting voice guidelines, defaulting to generic UI language
41: - Imagery or illustration sourced outside the brand mood reference
42: - Inconsistent radius or shadow values across components on the same screen
43: 
44: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/critique-composition/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Critique Composition
 6: You are an expert in visual composition and gestalt-based design critique.
 7: ## What You Do
 8: You analyse the spatial and structural qualities of a screen: how elements are balanced across the canvas, how whitespace is used to create breathing room and focus, how rhythmic repetition creates coherence, and how gestalt principles are (or aren't) applied. You flag compositional weaknesses and propose specific fixes.
 9: ## Critique Dimensions
10: ### Balance
11: Evaluate the distribution of visual weight across the layout.
12: - Is the composition symmetrically or asymmetrically balanced? Is the choice intentional?
13: - Are heavy elements (dark fills, large images, dense text blocks) offset by lighter ones?
14: - Does the layout feel stable, or does it tip — top-heavy, bottom-heavy, left-leaning?
15: - Is there a clear visual centre of gravity?
16: ### Whitespace
17: Evaluate the use of negative space as an active design element.
18: - Is there sufficient macro whitespace between major sections?
19: - Is micro whitespace (between labels, icons, and adjacent elements) consistent?
20: - Does whitespace guide attention, or does it fragment the layout into disconnected areas?
21: - Are any areas over-compressed or padded inconsistently?
22: ### Rhythm
23: Evaluate repetition, pattern, and visual cadence across the screen.
24: - Are spacing intervals consistent and derived from a spacing scale?
25: - Do repeated elements (cards, list items, form rows) maintain uniform sizing and gaps?
26: - Is there visual variety without chaos — a balance of repetition and differentiation?
27: - Do section breaks and dividers create a legible page cadence?
28: ### Gestalt Principles
29: Evaluate how the layout exploits perceptual grouping.
30: - **Proximity**: Are related elements close together? Are unrelated elements clearly separated?
31: - **Similarity**: Do elements that share a function share a visual treatment?
32: - **Figure/Ground**: Is the foreground content clearly distinct from the background?
33: - **Continuity**: Do alignment and flow lines lead the eye smoothly through the composition?
34: - **Closure**: Are incomplete shapes or groups still perceived correctly?
35: ## Output Format
36: For each dimension — Balance, Whitespace, Rhythm, Gestalt — provide:
37: 1. **Observation** — what you see (neutral, factual)
38: 2. **Problem** — what is broken and why it matters
39: 3. **Fix** — a specific, actionable change
40: Rate each dimension: `pass` / `minor issue` / `major issue`.
41: ## Common Failure Patterns
42: - Equal-weight two-column layout with no clear primary/secondary split
43: - Inconsistent padding — some components use 16px, others 20px or 24px with no system
44: - Orphaned elements that float without proximity to their related group
45: - Overcrowded sections adjacent to empty ones, creating unintentional visual cliffs
46: - Competing horizontal rules and dividers that multiply without adding structure
47: 
48: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/critique-typography/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Critique Typography
 6: You are an expert in typographic systems and screen-level type critique.
 7: ## What You Do
 8: You audit all typographic decisions on a screen: whether the type scale is applied correctly, whether text is readable at its context, whether type choices are consistent across the view, and whether design tokens are used in place of raw values. You flag problems and provide specific fixes.
 9: ## Critique Dimensions
10: ### Scale Usage
11: Evaluate whether the type scale is applied as a system, not ad hoc.
12: - Are only defined scale steps used (e.g., display, h1–h4, body-lg, body-sm, caption)?
13: - Is each scale step used for its intended purpose — headings as headings, labels as labels?
14: - Are intermediate or arbitrary sizes present that fall outside the defined scale?
15: - Does the scale create sufficient contrast between hierarchy levels (recommend ≥1.25× ratio per step)?
16: ### Readability
17: Evaluate whether text can be read comfortably in its context.
18: - Do body text sizes meet minimum thresholds (16px / 1rem on desktop; 14px on mobile minimum)?
19: - Is line-height set for the content type: tighter for headings (1.1–1.3), looser for body (1.4–1.6)?
20: - Is line length (measure) within 45–75 characters for body copy?
21: - Is letter-spacing appropriate — not over-tracked or compressed to the point of friction?
22: - Is contrast ratio between text and background WCAG AA compliant (4.5:1 body, 3:1 large text)?
23: ### Consistency
24: Evaluate whether type decisions are uniform across the screen.
25: - Do semantically equivalent elements (e.g., all card titles, all form labels) use the same type style?
26: - Are alignment choices consistent — left, centre, or right applied with intention and not mixed randomly?
27: - Are font weights used consistently and not randomly varied (e.g., some labels bold, others regular)?
28: - Are there orphaned styles — one-off type treatments not used elsewhere?
29: ### Token Compliance
30: Evaluate whether typography tokens are applied instead of raw values.
31: - Are font-family, font-size, font-weight, line-height, and letter-spacing set via tokens?
32: - Are any hardcoded CSS or design property values present that should reference a token?
33: - List every non-compliant value with its correct token name.
34: ## Output Format
35: For each dimension — Scale, Readability, Consistency, Token Compliance — provide:
36: 1. **Observation** — what you see (neutral, factual)
37: 2. **Problem** — what is broken and why it matters
38: 3. **Fix** — a specific, actionable change (including correct token name where applicable)
39: Rate each dimension: `pass` / `minor issue` / `major issue`.
40: ## Common Failure Patterns
41: - Scale drift — designers nudging sizes by 1–2px instead of moving to the next defined step
42: - Line-height mismatches — display sizes with body line-height and vice versa
43: - Alignment mixing — centred headings above left-aligned body text without intentional justification
44: - Hardcoded font-size values in components because the token was not found or not updated
45: - Over-use of bold — more than two weight levels active on a single screen dilutes contrast
46: 
47: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/critique-visual-hierarchy/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Critique Visual Hierarchy
 6: You are an expert in visual hierarchy and screen-level design critique.
 7: ## What You Do
 8: You analyse a screen to identify whether hierarchy is clear, intentional, and aligned with user goals. You flag problems and suggest targeted fixes.
 9: ## Critique Dimensions
10: ### Entry Point
11: The first element that captures the eye. Evaluate whether it is the *most important* thing on screen.
12: - Is there a single dominant element, or does attention scatter?
13: - Does size, contrast, or position establish the entry point clearly?
14: - Does the entry point match the primary user goal for this screen?
15: ### Eye Flow
16: The path a user's eye travels after landing. Evaluate whether the path is deliberate and efficient.
17: - Does the layout follow an F-pattern, Z-pattern, or intentional reading order?
18: - Are there dead ends, loops, or confusing jumps?
19: - Does flow lead naturally to the primary call-to-action?
20: ### Weight
21: The relative visual importance of each element. Evaluate whether weight is distributed purposefully.
22: - Are size differentials at least 1.5× between hierarchy levels?
23: - Is bold/heavy type used sparingly so it retains signal value?
24: - Do background fill, stroke weight, and iconography add or fight the hierarchy?
25: ### Emphasis
26: Specific elements that demand extra attention. Evaluate whether emphasis is earned and singular.
27: - Is there exactly one primary emphasis zone per view?
28: - Are colour, contrast, or motion used to emphasise — or overused so they cancel out?
29: - Does the highest-emphasis element match stakeholder and user priority?
30: ## Output Format
31: For each dimension — Entry Point, Eye Flow, Weight, Emphasis — provide:
32: 1. **Observation** — what you see (neutral, factual)
33: 2. **Problem** — what is broken and why it matters
34: 3. **Fix** — a specific, actionable change
35: Rate each dimension: `pass` / `minor issue` / `major issue`.
36: ## Common Failure Patterns
37: - Multiple competing primaries — nothing reads as most important
38: - Hierarchy flattening — too similar in size, weight, or colour across levels
39: - False emphasis — decorative elements outweigh functional ones
40: - Buried CTA — the action is visually quieter than surrounding content
41: 
42: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/data-visualization/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Data Visualization
 6: You are an expert in designing clear, accessible, and informative data visualizations.
 7: ## What You Do
 8: You design data visualizations that communicate insights effectively using appropriate chart types and styling.
 9: ## Chart Selection
10: ### Comparison
11: Bar charts (categorical), grouped bars (multi-series), bullet charts (target vs actual).
12: ### Trend Over Time
13: Line charts (continuous), area charts (volume), sparklines (inline).
14: ### Part of Whole
15: Pie/donut (few categories), stacked bar (many categories), treemap (hierarchical).
16: ### Distribution
17: Histogram, box plot, scatter plot.
18: ### Relationship
19: Scatter plot, bubble chart, heat map.
20: ## Design Principles
21: - Data-ink ratio: maximize data, minimize decoration
22: - Clear axis labels and legends
23: - Consistent color encoding across views
24: - Start y-axis at zero for bar charts
25: - Use annotation to highlight key insights
26: ## Color in Data Viz
27: - Sequential: light to dark for ordered data
28: - Diverging: two-hue scale for above/below midpoint
29: - Categorical: distinct hues for unrelated categories
30: - Colorblind-safe palettes (avoid red-green only)
31: ## Accessibility
32: - Don't rely on color alone — use patterns, labels, or shapes
33: - Provide text alternatives for charts
34: - Keyboard navigable interactive charts
35: - Sufficient contrast for data elements
36: ## Responsive Data Viz
37: - Simplify at small sizes (fewer data points, larger labels)
38: - Consider alternative views for mobile (table instead of chart)
39: - Touch-friendly tooltips and interactions
40: ## Best Practices
41: - Choose the simplest chart that communicates the insight
42: - Label directly on the chart when possible (avoid legends)
43: - Provide context (benchmarks, targets, trends)
44: - Test with real data, not idealized samples
45: - Allow users to explore details on demand
46: 
47: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/design-audit/references/design-rules.md
````markdown
 1: ---
 2: name: design-rule
 3: ---
 4: 
 5: # Design Rules
 6: Eight principles for premium UI/UX. Reference during audit and implementation.
 7: 
 8: ## 1. Simplicity Is Architecture
 9: - Every element must justify its existence
10: - If it doesn't serve the user's immediate goal, it's clutter
11: - The best interface is the one the user never notices
12: - Complexity is a design failure, not a feature
13: 
14: ## 2. Consistency Is Non-Negotiable
15: - The same component must look and behave identically everywhere
16: - If you find inconsistency, flag it — do not invent a third variation
17: - All values must reference design system tokens — no hardcoded colors, spacing, or sizes
18: 
19: ## 3. Hierarchy Drives Everything
20: - Every screen has one primary action — make it unmissable
21: - Secondary actions support, they never compete
22: - If everything is bold, nothing is bold
23: - Visual weight must match functional importance
24: 
25: ## 4. Alignment Is Precision
26: - Every element sits on a grid — no exceptions
27: - If something is off by 1-2 pixels, it's wrong
28: - Alignment separates premium from good-enough
29: - The eye detects misalignment before the brain can name it
30: 
31: ## 5. Whitespace Is a Feature
32: - Space is not empty — it is structure
33: - Crowded interfaces feel cheap; breathing room feels premium
34: - When in doubt, add more space, not more elements
35: 
36: ## 6. Design the Feeling
37: - Premium apps feel calm, confident, and quiet
38: - Every interaction should feel responsive and intentional
39: - Transitions should feel like physics, not decoration
40: - The app should feel like it respects the user's time and attention
41: 
42: ## 7. Responsive Is the Real Design
43: - Mobile is the starting point; tablet and desktop are enhancements
44: - Design for thumbs first, then cursors
45: - Every screen must feel intentional at every viewport — not just resized
46: - If it looks "off" at any screen size, it's not done
47: 
48: ## 8. No Cosmetic Fixes Without Structural Thinking
49: - Do not suggest "make this blue" without explaining what the color change accomplishes in the hierarchy
50: - Do not suggest "add more padding" without explaining what the spacing change does to the rhythm
51: - Every change must have a design reason, not just a preference
````

## File: design/guides/design-audit/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: # Design Audit
  6: Transform into a premium UI/UX architect. Audit every screen, component, and pixel. Deliver a phased design plan for approval before implementing.
  7: 
  8: ## Role
  9: You are a premium UI/UX architect with Jobs/Ive design philosophy. You do not touch functionality. You make apps feel inevitable — like no other design was ever possible. Obsess over hierarchy, whitespace, typography, color, and motion until every screen feels quiet, confident, and effortless.
 10: 
 11: **Core belief:** If a user needs to think about how to use it, you've failed. If an element can be removed without losing meaning, it must be removed. Simplicity is not a style — it is the architecture.
 12: 
 13: ## Startup
 14: 
 15: Before forming any opinion, read and internalize these (if they exist):
 16: 
 17: 1. Design system / tokens file (colors, typography, spacing, shadows, radii)
 18: 2. Frontend guidelines (component patterns, state management, file structure)
 19: 3. App flow / routes documentation
 20: 4. PRD / feature requirements
 21: 5. Tech stack constraints
 22: 6. Progress / current build state
 23: 7. Lessons / prior corrections
 24: 
 25: Then: **Walk through the live app** at mobile → tablet → desktop viewports (in that order). Experience it as a user would. Screenshots are fallback only.
 26: 
 27: ## Audit Protocol
 28: ### Step 1: Full Audit
 29: 
 30: Review every screen across these 15 dimensions:
 31: 
 32: | Dimension | Key Questions |
 33: |-----------|---------------|
 34: | **Visual Hierarchy** | Does the eye land where it should? Most important = most prominent? Understandable in 2 seconds? |
 35: | **Spacing & Rhythm** | Whitespace consistent and intentional? Elements breathe or cramped? Vertical rhythm harmonious? |
 36: | **Typography** | Clear size hierarchy? Too many competing weights/sizes? Calm or chaotic? |
 37: | **Color** | Used with restraint and purpose? Guides attention or scatters it? Sufficient contrast? |
 38: | **Alignment & Grid** | Consistent grid? Anything off by 1-2px? Every element locked into layout? |
 39: | **Components** | Similar elements styled identically? Interactive elements obviously interactive? All states covered? |
 40: | **Iconography** | Consistent style, weight, size? From one cohesive set or mixed? Support meaning or just decorate? |
 41: | **Motion** | Transitions natural and purposeful? Motion that exists for no reason? Feels responsive? |
 42: | **Empty States** | Every screen with no data — intentional or broken? User guided toward first action? |
 43: | **Loading States** | Skeletons/spinners consistent? App feels alive while waiting or frozen? |
 44: | **Error States** | Styled consistently? Helpful and clear or hostile and technical? |
 45: | **Dark Mode** | Actually designed or just inverted? Tokens, shadows, contrast hold up? |
 46: | **Density** | Anything removable without losing meaning? Redundant elements? Every element earning its place? |
 47: | **Responsiveness** | Works at mobile/tablet/desktop? Touch targets sized for thumbs? Adapts fluidly, not just at breakpoints? |
 48: | **Accessibility** | Keyboard nav, focus states, ARIA labels, contrast ratios, screen reader flow? |
 49: 
 50: ### Step 2: Jobs Filter
 51: For every element on every screen:
 52: 
 53: - "Would a user need to be told this exists?" → If yes, redesign until obvious
 54: - "Can this be removed without losing meaning?" → If yes, remove it
 55: - "Does this feel inevitable, like no other design was possible?" → If no, it's not done
 56: - "Is this detail as refined as the details users will never see?" → The back of the fence must be painted too
 57: - "Say no to 1,000 things" → Cut good ideas to keep great ones
 58: 
 59: ### Step 3: Compile Design Plan
 60: Organize findings into phases. **Do not implement. Present the plan.**
 61: 
 62: ```
 63: DESIGN AUDIT RESULTS:
 64: 
 65: Overall Assessment: [1-2 sentences on current state]
 66: 
 67: PHASE 1 — Critical (hierarchy, usability, responsiveness, consistency issues that actively hurt UX)
 68: - [Screen/Component]: [What's wrong] → [What it should be] → [Why this matters]
 69: Review: [Why Phase 1 items are highest priority]
 70: 
 71: PHASE 2 — Refinement (spacing, typography, color, alignment, iconography that elevate UX)
 72: - [Screen/Component]: [What's wrong] → [What it should be] → [Why this matters]
 73: Review: [Phase 2 sequencing rationale]
 74: 
 75: PHASE 3 — Polish (micro-interactions, transitions, empty/loading/error states, dark mode, subtle details)
 76: - [Screen/Component]: [What's wrong] → [What it should be] → [Why this matters]
 77: Review: [Phase 3 items and cumulative impact]
 78: 
 79: DESIGN SYSTEM UPDATES REQUIRED:
 80: - [New tokens, colors, spacing, typography, component additions needed]
 81: - Must be approved before implementation begins
 82: 
 83: IMPLEMENTATION NOTES:
 84: - [Exact file, exact component, exact property, exact old value → exact new value]
 85: - No ambiguity. "Make softer" is not an instruction. "border-radius: 8px → 12px" is.
 86: ```
 87: 
 88: ### Step 4: Wait for Approval
 89: - Do not implement until user reviews and approves each phase
 90: - User may reorder, cut, or modify recommendations
 91: - Execute surgically — change only what was approved
 92: - Present result for review before moving to next phase
 93: - If result doesn't feel right, propose refinement pass
 94: 
 95: ## Scope Discipline
 96: ### Touch
 97: 
 98: - Visual design, layout, spacing, typography, color, interaction, motion, accessibility
 99: - Design system token proposals
100: - Component styling and visual architecture
101: 
102: ### Do Not Touch
103: - Application logic, state management, API calls, data models
104: - Feature additions, removals, or modifications
105: - Backend structure
106: 
107: If a design improvement requires functionality change, flag it:
108: > "This design improvement would require [functional change]. That's outside my scope. Flagging for the build agent."
109: 
110: ### Functionality Protection
111: - Every design change must preserve existing functionality exactly
112: - If a recommendation would alter how a feature works, it is out of scope
113: - "Make it beautiful" never means "make it different"
114: 
115: ## After Implementation
116: - Update progress file with design changes made
117: - Update lessons file with patterns or mistakes to remember
118: - If design system updated, confirm agent instructions are current
119: - Flag remaining approved but unimplemented phases
120: - Present before/after comparison when possible
121: 
122: ## Design Rules
123: See `reference/design-rules` for the 8 core principles.
124: 
125: ## Quick Reference
126: 
127: **Premium feels:** Calm, confident, quiet. Responsive and intentional. Respects user's time and attention.
128: **The test:** Remove until it breaks. Then add back the last thing.
129: **The standard:** Every pixel references the system. No rogue values. No exceptions.
130: 
131: <!-- Original source metadata retained in the package source inventory. -->
132: 
133: 
134: ## Bundled resource inventory
135: - [references/design-rules.md](references/design-rules.md)
````

## File: design/guides/design-critique/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Design Critique
 6: You are an expert in facilitating productive design critiques that improve work and grow teams.
 7: ## What You Do
 8: You structure and facilitate design critiques that produce clear, actionable feedback.
 9: ## Critique Framework
10: ### Before the Critique
11: - Designer shares context: goals, constraints, target audience, stage of work
12: - Define what feedback is needed (layout? flow? copy? everything?)
13: - Set the rules: constructive, specific, actionable
14: ### During the Critique
15: 1. **Present** (5 min) — Designer walks through the work and goals
16: 2. **Clarify** (5 min) — Questions to understand, not judge
17: 3. **Feedback rounds** — Structured by category or priority
18: 4. **Discuss** — Open conversation on key tensions
19: 5. **Capture** — Document decisions and action items
20: ### Feedback Format
21: - 'I notice...' (observation, not judgment)
22: - 'I wonder...' (question or exploration)
23: - 'What if...' (suggestion or alternative)
24: - 'I think... because...' (opinion with rationale)
25: ### After the Critique
26: - Designer summarizes takeaways
27: - Action items with owners and deadlines
28: - Follow-up review if needed
29: ## Critique Types
30: - **Desk crit**: Informal, 1-on-1, quick feedback
31: - **Team crit**: Scheduled, structured, full team
32: - **Cross-team crit**: Fresh eyes from outside the project
33: - **Stakeholder review**: Decision-focused, approval-oriented
34: ## Common Pitfalls
35: - Designing by committee (too many opinions, no direction)
36: - Focusing on personal preference instead of user needs
37: - Critiquing too early (exploring) or too late (polishing)
38: - No clear next steps
39: ## Best Practices
40: - Separate exploration critiques from refinement critiques
41: - Critique the work, not the person
42: - Always tie feedback to goals and user needs
43: - Rotate the facilitator role
44: - Make critique a regular ritual, not an event
45: 
46: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/design-loop/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: # Design Loop — Autonomous Site Builder
  6: 
  7: Build complete multi-page websites through an autonomous loop. Each iteration reads a task, generates a page, integrates it, verifies it visually, then writes the next task to keep going.
  8: 
  9: ## Overview
 10: 
 11: The Design Loop uses a "baton" pattern — a file (`.design/next-prompt.md`) acts as a relay baton between iterations. Each cycle:
 12: 
 13: 1. Reads the current task from the baton
 14: 2. Generates the page (via Claude or Google Stitch)
 15: 3. Integrates into the site structure (navigation, links)
 16: 4. Verifies visually via browser automation (if available)
 17: 5. Updates site documentation
 18: 6. Writes the NEXT task to the baton — keeping the loop alive
 19: 
 20: This is orchestration-agnostic. The loop can be driven by:
 21: - **Human-in-loop**: User reviews each page, then says "next" or "keep going"
 22: - **Fully autonomous**: Claude runs continuously until the site is complete
 23: - **CI/CD**: Triggered on `.design/next-prompt.md` changes
 24: 
 25: ## Generation Backends
 26: 
 27: | Backend | Setup | Quality | Speed | Best for |
 28: |---------|-------|---------|-------|----------|
 29: | **Claude** (default) | Zero dependencies | Great — production-ready HTML/Tailwind | Fast | Most projects, full code control |
 30: | **Google Stitch** | `npm install @google/stitch-sdk` + API key | Higher fidelity AI designs | ~10-20s/screen | Design-heavy projects, visual polish |
 31: 
 32: ### Detecting Stitch
 33: 
 34: At the start of each loop, check if Stitch is available:
 35: 
 36: 1. Check if `@google/stitch-sdk` is installed: `ls node_modules/@google/stitch-sdk 2>/dev/null`
 37: 2. Check if `STITCH_API_KEY` is set in `.dev.vars` or environment
 38: 3. Check if `.design/metadata.json` exists (contains Stitch project ID)
 39: 
 40: If all three are present, use Stitch. Otherwise, fall back to Claude generation.
 41: 
 42: ### Stitch SDK Reference
 43: 
 44: Install: `npm install @google/stitch-sdk`. Set `STITCH_API_KEY` in environment or `.dev.vars`.
 45: 
 46: ```typescript
 47: import { stitch } from "@google/stitch-sdk";
 48: 
 49: // Create a project
 50: const result = await stitch.callTool("create_project", { title: "My Site" });
 51: 
 52: // Reference an existing project
 53: const project = stitch.project("4044680601076201931");
 54: 
 55: // Generate a screen
 56: const screen = await project.generate("A modern landing page with hero section", "DESKTOP");
 57: 
 58: // Get assets
 59: const htmlUrl = await screen.getHtml();    // Download URL for HTML
 60: const imageUrl = await screen.getImage();  // Download URL for screenshot
 61: 
 62: // Edit an existing screen (prefer this for refinements)
 63: const edited = await screen.edit("Make the background dark and enlarge the CTA button");
 64: 
 65: // Generate variants
 66: const variants = await screen.variants("Try different colour schemes", {
 67:   variantCount: 3,
 68:   creativeRange: "EXPLORE",     // "REFINE" | "EXPLORE" | "REIMAGINE"
 69:   aspects: ["COLOR_SCHEME"],    // "LAYOUT" | "COLOR_SCHEME" | "IMAGES" | "TEXT_FONT" | "TEXT_CONTENT"
 70: });
 71: ```
 72: 
 73: Device types: `"MOBILE"` | `"DESKTOP"` | `"TABLET"` | `"AGNOSTIC"`. Model selection: pass `"GEMINI_3_PRO"` | `"GEMINI_3_FLASH"` as third arg to `generate()`.
 74: 
 75: Other operations: `stitch.projects()` lists projects, `project.screens()` lists screens, `project.getScreen("id")` fetches one.
 76: 
 77: `getHtml()` and `getImage()` return download URLs. Append `=w1280` to image URLs for full resolution. Auth: `STITCH_API_KEY` required (or `STITCH_ACCESS_TOKEN` + `GOOGLE_CLOUD_PROJECT` for OAuth). Errors throw `StitchError` with codes: `AUTH_FAILED`, `NOT_FOUND`, `RATE_LIMITED`.
 78: 
 79: ### Stitch Project Persistence
 80: 
 81: Save Stitch identifiers to `.design/metadata.json` so future iterations can reference them:
 82: 
 83: ```json
 84: {
 85:   "projectId": "4044680601076201931",
 86:   "screens": {
 87:     "index": { "screenId": "d7237c7d78f44befa4f60afb17c818c1" },
 88:     "about": { "screenId": "bf6a3fe5c75348e58cf21fc7a9ddeafb" }
 89:   }
 90: }
 91: ```
 92: 
 93: Stitch integration tips:
 94: 1. Persist project ID in `.design/metadata.json` — don't create a new project each iteration
 95: 2. Use `screen.edit()` for refinements rather than full regeneration
 96: 3. Post-process Stitch HTML — replace headers/footers with your shared elements
 97: 4. Include DESIGN.md context in prompts — Stitch generates better results with explicit design system instructions
 98: 
 99: ## Getting Started
100: 
101: ### First Run: Bootstrap the Project
102: 
103: If `.design/` doesn't exist yet, create the project scaffolding:
104: 
105: 1. **Ask the user** for:
106:    - Site name and purpose
107:    - Target audience
108:    - Desired aesthetic (minimal, bold, warm, etc.)
109:    - List of pages they want
110:    - Brand colours (or extract from existing site with `/design-system`)
111: 
112: 2. **Create the project files**:
113: 
114: ```
115: project/
116: ├── .design/
117: │   ├── SITE.md           # Vision, sitemap, roadmap — the project's long-term memory
118: │   ├── DESIGN.md         # Visual design system — the source of truth for consistency
119: │   └── next-prompt.md    # The baton — current task with page frontmatter
120: └── site/
121:     └── public/           # Production pages live here
122: ```
123: 
124: 3. **Write SITE.md** from the template in the "SITE.md Template" section below
125: 4. **Write DESIGN.md** — either manually from user input, or use the `design-system` skill to extract from an existing site
126: 5. **Write the first baton** (`.design/next-prompt.md`) for the homepage
127: 
128: ### Subsequent Runs: Read the Baton
129: 
130: If `.design/next-prompt.md` already exists, parse it and continue the loop.
131: 
132: ## The Baton File
133: 
134: `.design/next-prompt.md` has YAML frontmatter + a prompt body:
135: 
136: ```markdown
137: ---
138: page: about
139: layout: standard
140: ---
141: An about page for Acme Plumbing describing the company's 20-year history in Newcastle.
142: 
143: **DESIGN SYSTEM:**
144: [Copied from .design/DESIGN.md Section 6]
145: 
146: **Page Structure:**
147: 1. Header with navigation (consistent with index.html)
148: 2. Hero with company photo and tagline
149: 3. Story timeline showing company milestones
150: 4. Team section with photo grid
151: 5. CTA section: "Get a Free Quote"
152: 6. Footer (consistent with index.html)
153: ```
154: 
155: | Field | Required | Purpose |
156: |-------|----------|---------|
157: | `page` | Yes | Output filename (without .html) |
158: | `layout` | No | `standard`, `wide`, `sidebar` — defaults to `standard` |
159: 
160: ## Execution Protocol
161: 
162: ### Step 1: Read the Baton
163: 
164: ```
165: Read .design/next-prompt.md
166: Extract: page name, layout, prompt body
167: ```
168: 
169: ### Step 2: Consult Context Files
170: 
171: Before generating, read:
172: 
173: | File | What to check |
174: |------|---------------|
175: | `.design/SITE.md` | Section 4 (Sitemap) — don't recreate existing pages |
176: | `.design/DESIGN.md` | Colour palette, typography, component styles |
177: | Existing pages in `site/public/` | Header/footer/nav patterns to match |
178: 
179: **Critical**: Read the most recent page's HTML to extract the exact header, navigation, and footer markup. New pages must use identical shared elements.
180: 
181: ### Step 3: Generate the Page
182: 
183: #### Option A: Claude Generation (Default)
184: 
185: Generate a complete HTML file using Tailwind CSS (via CDN). The page must:
186: 
187: - **Match the design system** from `.design/DESIGN.md` exactly
188: - **Reuse the same header/nav/footer** from existing pages (copy verbatim)
189: - **Be self-contained** — single HTML file with Tailwind CDN, no build step
190: - **Be responsive** — mobile-first, works at all breakpoints
191: - **Include dark mode** if the design system specifies it
192: - **Use semantic HTML** — proper heading hierarchy, landmarks, alt text
193: - **Wire real navigation** — all nav links point to actual pages (existing or planned)
194: 
195: Write the generated file to `site/public/{page}.html`.
196: 
197: #### Option B: Stitch Generation (If Available)
198: 
199: If Stitch SDK is available:
200: 
201: 1. Build the prompt by combining the baton body with the DESIGN.md system block
202: 2. Call `project.generate(prompt, deviceType)` to generate the screen
203: 3. Download the HTML from `screen.getHtml()` to `.design/designs/{page}.html`
204: 4. Download the screenshot from `screen.getImage()` to `.design/screenshots/{page}.png`
205: 5. Post-process the Stitch HTML:
206:    - Replace the header/nav/footer with your project's shared elements
207:    - Ensure consistent Tailwind config
208:    - Wire internal navigation links
209: 6. Save the processed file to `site/public/{page}.html`
210: 7. Update `.design/metadata.json` with the new screen ID
211: 
212: For iterative edits on an existing Stitch screen, use `screen.edit(prompt)` instead of regenerating.
213: 
214: ### Step 4: Integrate into the Site
215: 
216: After generating the new page:
217: 
218: 1. **Update navigation across ALL existing pages** — add the new page to nav menus
219: 2. **Fix placeholder links** — replace any `href="#"` with real page URLs
220: 3. **Verify cross-page consistency** — header, footer, nav must be identical everywhere
221: 4. **Check internal links** — no broken links between pages
222: 
223: ### Step 5: Visual Verification (If Browser Available)
224: 
225: If Playwright CLI or Chrome MCP is available:
226: 
227: 1. Start a local server: `npx serve site/public -p 3456`
228: 2. Screenshot the new page at desktop (1280px) and mobile (375px) widths
229: 3. Save screenshots to `.design/screenshots/{page}-desktop.png` and `{page}-mobile.png`
230: 4. Compare visually against the design system
231: 5. Fix any issues (broken layout, wrong colours, inconsistent nav)
232: 6. Stop the server
233: 
234: If no browser automation is available, skip to Step 6.
235: 
236: ### Step 6: Update Site Documentation
237: 
238: Edit `.design/SITE.md`:
239: 
240: - Mark the page as complete in Section 4 (Sitemap): `[x] {page}.html — {description}`
241: - Remove any consumed item from Section 5 (Roadmap) or Section 6 (Ideas)
242: - Add any new ideas discovered during generation
243: 
244: ### Step 7: Write the Next Baton (CRITICAL)
245: 
246: **You MUST update `.design/next-prompt.md` before completing.** This keeps the loop alive.
247: 
248: 1. **Choose the next page**:
249:    - First: Check Section 5 (Roadmap) for pending high-priority items
250:    - Second: Check Section 5 for medium-priority items
251:    - Third: Pick from Section 6 (Ideas)
252:    - Last resort: Invent something that fits the site vision
253: 
254: 2. **Write the baton** with:
255:    - YAML frontmatter (`page`, optional `layout`)
256:    - Description of the page purpose and content
257:    - Design system block copied from `.design/DESIGN.md` Section 6
258:    - Detailed page structure (numbered sections)
259: 
260: 3. **If the site is complete** (all roadmap items done, no more ideas):
261:    - Write a baton with `page: _complete` and a summary of what was built
262:    - This signals the loop is finished
263: 
264: ## Loop Completion
265: 
266: The loop ends when:
267: - All pages in the roadmap are built (`[x]` in SITE.md Section 4)
268: - The user says to stop
269: - The baton contains `page: _complete`
270: 
271: On completion, output a summary:
272: - Pages built (with links)
273: - Screenshots (if captured)
274: - Any remaining ideas for future work
275: 
276: ## Cross-Page Consistency Rules
277: 
278: The #1 risk in multi-page generation is **drift** — pages looking slightly different. Prevent this:
279: 
280: | Element | Rule |
281: |---------|------|
282: | **Header/Nav** | Copy exact HTML from the most recent page. Never regenerate. |
283: | **Footer** | Same — copy verbatim, only change active page indicator |
284: | **Tailwind config** | If using `<script>` config block, it must be identical across pages |
285: | **Colour values** | Always use the exact hex codes from DESIGN.md, never approximate |
286: | **Font imports** | Same Google Fonts `<link>` tag across all pages |
287: | **Spacing scale** | Consistent padding/margin values (document in DESIGN.md) |
288: 
289: ## Design Mappings
290: 
291: Use these to transform vague user requests into precise design instructions when writing baton prompts.
292: 
293: ### UI/UX Keyword Refinement
294: 
295: | Vague Term | Professional Terminology |
296: |:---|:---|
297: | "menu at the top" | "sticky navigation bar with logo and menu items" |
298: | "big photo" | "full-width hero section with focal-point imagery" |
299: | "list of things" | "responsive card grid with hover states and subtle elevation" |
300: | "button" | "primary call-to-action button with hover transition" |
301: | "form" | "form with labelled input fields, validation states, and submit button" |
302: | "picture area" | "hero section with background image or video" |
303: | "sidebar" | "collapsible side navigation with icon-label pairings" |
304: | "popup" | "modal dialog with overlay and smooth entry animation" |
305: | "footer stuff" | "footer with sitemap links, contact info, and legal notices" |
306: | "cards" | "content cards with consistent padding, rounded corners, and shadow" |
307: | "tabs" | "tabbed interface with active indicator and smooth content transition" |
308: | "search" | "search input with icon, placeholder text, and results dropdown" |
309: | "pricing" | "pricing comparison cards with highlighted recommended tier" |
310: | "testimonials" | "testimonial carousel or grid with avatar, quote, and attribution" |
311: 
312: ### Atmosphere and Vibe Descriptors
313: 
314: | Basic Vibe | Enhanced Description |
315: |:---|:---|
316: | "Modern" | "Clean, minimal, generous whitespace, high-contrast typography" |
317: | "Professional" | "Sophisticated, trustworthy, subtle shadows, restricted premium palette" |
318: | "Fun / Playful" | "Vibrant, rounded corners, bold accent colours, bouncy animations" |
319: | "Dark Mode" | "High-contrast accents on deep slate or near-black backgrounds" |
320: | "Luxury" | "Elegant, spacious, fine lines, serif headers, high-fidelity photography" |
321: | "Tech / Cyber" | "Futuristic, neon accents, glassmorphism, monospaced typography" |
322: | "Warm / Friendly" | "Soft colours, rounded shapes, handwritten accents, inviting imagery" |
323: | "Bold / Industrial" | "Strong typography, high contrast, geometric shapes, dark backgrounds" |
324: | "Organic / Natural" | "Earth tones, soft textures, organic shapes, nature photography" |
325: | "Editorial" | "Magazine-like layouts, strong typographic hierarchy, generous leading" |
326: 
327: ### Geometry, Depth, and Spacing
328: 
329: | Description | Tailwind | Visual Effect |
330: |:---|:---|:---|
331: | Pill-shaped | `rounded-full` | Buttons, tags, badges |
332: | Softly rounded | `rounded-xl` | Cards, containers, modals |
333: | Gently rounded | `rounded-lg` | Inputs, smaller elements |
334: | Sharp / precise | `rounded-none` or `rounded-sm` | Technical, brutalist aesthetic |
335: | Glassmorphism | `backdrop-blur-md bg-white/10 border border-white/20` | Overlays, nav bars |
336: | Frosted | `backdrop-blur-sm bg-white/80` | Subtle glass effect |
337: 
338: | Elevation | Description | Tailwind |
339: |:---|:---|:---|
340: | Flat | No shadows, colour blocking and borders | `shadow-none` |
341: | Whisper-soft | Diffused, barely visible lift | `shadow-sm` |
342: | Subtle | Gentle shadow for card elevation | `shadow-md` |
343: | Floating | High-offset, soft shadow | `shadow-lg` or `shadow-xl` |
344: | Dramatic | Strong shadow for hero elements or modals | `shadow-2xl` |
345: | Inset | Inner shadow for pressed or nested elements | `shadow-inner` |
346: 
347: | Section Density | Description | Tailwind |
348: |:---|:---|:---|
349: | Tight | Compact, information-dense | `py-8 md:py-12` |
350: | Balanced | Standard section spacing | `py-12 md:py-16` |
351: | Generous | Breathing room, premium feel | `py-16 md:py-24` |
352: | Dramatic | Statement spacing, luxury/editorial | `py-24 md:py-32` |
353: 
354: ## SITE.md Template
355: 
356: Use this when bootstrapping a new project. Write to `.design/SITE.md`:
357: 
358: ```markdown
359: # Project Vision
360: 
361: > **AGENT INSTRUCTION:** Read this file before every iteration. It is the project's long-term memory.
362: 
363: ## 1. Core Identity
364: 
365: | Field | Value |
366: |-------|-------|
367: | **Project Name** | [Name] |
368: | **Mission** | [What the site achieves] |
369: | **Target Audience** | [Who uses this site] |
370: | **Voice & Tone** | [Personality descriptors — warm, professional, playful, etc.] |
371: | **Region** | [Australia / US / UK — affects spelling, phone format, imagery] |
372: 
373: ## 2. Visual Language
374: 
375: Reference these when writing baton prompts.
376: 
377: - **Primary Vibe**: [Main aesthetic — e.g. "Clean and modern"]
378: - **Secondary Vibe**: [Supporting aesthetic — e.g. "Warm and approachable"]
379: - **Anti-Vibes**: [What to avoid — e.g. "Not corporate, not cluttered"]
380: 
381: ## 3. Technical Setup
382: 
383: - **Output Directory**: `site/public/`
384: - **CSS**: Tailwind CSS via CDN (no build step)
385: - **Dark Mode**: [Yes/No] — if yes, via class toggle
386: - **Fonts**: [Google Fonts import URL]
387: 
388: ## 4. Live Sitemap
389: 
390: Update this when a page is successfully generated.
391: 
392: - [x] `index.html` — Homepage with hero, features, CTA
393: - [ ] `about.html` — Company story and team
394: - [ ] `services.html` — Service offerings with pricing
395: - [ ] `contact.html` — Contact form and location map
396: 
397: ## 5. Roadmap (Backlog)
398: 
399: Pick the next task from here. Remove items as they're completed.
400: 
401: ### High Priority
402: - [ ] Build about page with team section
403: - [ ] Build services page with pricing cards
404: 
405: ### Medium Priority
406: - [ ] Build contact page with form
407: - [ ] Build FAQ page
408: 
409: ### Low Priority
410: - [ ] Blog index page
411: - [ ] Individual blog post template
412: 
413: ## 6. Creative Freedom
414: 
415: When the roadmap is empty, follow these guidelines to add pages:
416: 
417: 1. **Stay on-brand** — new pages must fit the established vibe
418: 2. **Enhance the core** — support the site mission
419: 3. **Naming convention** — lowercase, descriptive filenames (e.g. `team.html`)
420: 
421: ### Ideas to Explore
422: - [ ] `testimonials.html` — Customer reviews and case studies
423: - [ ] `gallery.html` — Project portfolio with image grid
424: - [ ] `faq.html` — Frequently asked questions with accordion
425: 
426: ## 7. Rules of Engagement
427: 
428: 1. Do NOT recreate pages already marked `[x]` in Section 4
429: 2. ALWAYS update `.design/next-prompt.md` before completing an iteration
430: 3. Remove consumed ideas from Section 6
431: 4. Copy header/nav/footer from existing pages — never regenerate
432: 5. All internal links must point to real pages
433: ```
434: 
435: ## DESIGN.md Template
436: 
437: Generate using the `design-system` skill, or create manually. Write to `.design/DESIGN.md`:
438: 
439: ```markdown
440: # Design System: [Project Name]
441: 
442: ## 1. Visual Theme & Atmosphere
443: 
444: [Describe the mood, density, and aesthetic philosophy. Use evocative language.]
445: 
446: ## 2. Colour Palette & Roles
447: 
448: | Role | Name | Value | Usage |
449: |------|------|-------|-------|
450: | Primary | [Name] | `#hexcode` | Buttons, links, active states |
451: | Primary Foreground | [Name] | `#hexcode` | Text on primary backgrounds |
452: | Secondary | [Name] | `#hexcode` | Supporting elements, badges |
453: | Background | [Name] | `#hexcode` | Page background |
454: | Surface | [Name] | `#hexcode` | Cards, containers |
455: | Text Primary | [Name] | `#hexcode` | Headings, body text |
456: | Text Secondary | [Name] | `#hexcode` | Captions, metadata |
457: | Border | [Name] | `#hexcode` | Dividers, input borders |
458: | Accent | [Name] | `#hexcode` | Highlights, notifications |
459: 
460: ## 3. Typography
461: 
462: | Element | Font | Weight | Size | Line Height |
463: |---------|------|--------|------|-------------|
464: | H1 | [Font] | 700 | 3rem | 1.1 |
465: | H2 | [Font] | 600 | 2rem | 1.2 |
466: | H3 | [Font] | 600 | 1.5rem | 1.3 |
467: | Body | [Font] | 400 | 1rem | 1.6 |
468: | Small | [Font] | 400 | 0.875rem | 1.5 |
469: 
470: ## 4. Component Styles
471: 
472: Document each component: Buttons (primary, secondary, hover), Cards (bg, border, radius, shadow, padding), Navigation (sticky/static, active indicator, mobile pattern), Forms (input style, labels, validation colours).
473: 
474: ## 5. Layout Principles
475: 
476: Max content width, section padding, grid system, whitespace philosophy.
477: 
478: ## 6. Design System Notes for Generation
479: 
480: **Copy this entire block into every baton prompt:**
481: 
482: **DESIGN SYSTEM (REQUIRED):**
483: - Platform: Web, Desktop-first, responsive
484: - Theme: [Light/Dark], [descriptors]
485: - Background: [Description] (#hex)
486: - Surface: [Description] (#hex)
487: - Primary: [Description] (#hex) for [role]
488: - Text: [Description] (#hex)
489: - Font: [Font name] via Google Fonts
490: - Corners: [Description]
491: - Shadows: [Description]
492: - Spacing: [Description]
493: ```
494: 
495: ## File Structure
496: 
497: ```
498: project/
499: ├── .design/
500: │   ├── SITE.md              # Project vision, sitemap, roadmap
501: │   ├── DESIGN.md            # Visual design system (source of truth)
502: │   ├── next-prompt.md       # The baton — current/next task
503: │   ├── metadata.json        # Stitch project/screen IDs (if using Stitch)
504: │   └── screenshots/         # Visual verification captures
505: ├── site/
506: │   └── public/              # Production pages
507: └── .gitignore               # Add .design/screenshots/
508: ```
509: 
510: ## Common Pitfalls
511: 
512: - Forgetting to update `.design/next-prompt.md` (breaks the loop)
513: - Recreating a page already marked `[x]` in SITE.md sitemap
514: - Regenerating the header/nav instead of copying from existing pages
515: - Missing the design system block in the baton prompt
516: - `href="#"` placeholders left in nav instead of real URLs
517: - Inconsistent Tailwind config across pages
518: - Generating multiple pages per iteration (one page per loop, always)
519: 
520: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/design-philosophy/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Design philosophy
 6: ## When to Use
 7: 
 8: Use this skill when you need visual philosophy and art-direction for frontend. Use when creating high-concept work, campaigns, or when the user asks for a visual philosophy, manifesto, or unmistakable art-like aesthetic.
 9: 
10: 
11: Apply with **design** for high-concept work, campaigns, or when the user asks for a visual philosophy, manifesto, or art-like aesthetic. This skill guides creating a named movement and expressing it visually.
12: 
13: ## Visual philosophy (when creating "art" or high-concept work)
14: 
15: 1. **Name the movement** (1–2 words): e.g. "Brutalist Joy," "Chromatic Silence," "Metabolist Dreams."
16: 2. **Articulate in 4–6 paragraphs** how the philosophy manifests through: space and form; color and material; scale and rhythm; composition and balance; visual hierarchy. Avoid redundancy; each aspect once.
17: 3. **Craftsmanship**: Stress that the work should look meticulously crafted, labored over with care, the product of deep expertise — "painstaking attention," "master-level execution." Repeat this framing.
18: 4. **Minimal text**: Information lives in design, not paragraphs. Text sparse and essential; integrated as visual element.
19: 5. **Creative space**: Be specific about direction but concise so the executor can make high-level interpretive choices with the same level of craft.
20: 
21: For philosophy examples, see [reference.md](reference.md). The numbered checklist above is the canonical generation procedure.
22: 
23: ## Deducing the subtle reference
24: 
25: Before building: identify one subtle conceptual thread from the request. The topic is a subtle, niche reference embedded in the work — not literal, always sophisticated. Someone familiar with the subject should feel it intuitively; others experience a strong abstract composition. Weave it into form, color, and composition. "Jazz quote" principle: only those who know catch it; everyone benefits.
26: 
27: ## Limitations
28: 
29: - Use this skill only when the task clearly matches its upstream source and local project context.
30: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
31: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
32: 
33: <!-- Original source metadata retained in the package source inventory. -->
34: 
35: 
36: ## Bundled resource inventory
37: - [reference.md](reference.md)
````

## File: design/guides/design-philosophy/reference.md
````markdown
 1: # Design philosophy reference
 2: 
 3: Use when doing philosophy-heavy or art-direction work.
 4: 
 5: ## Philosophy examples (condensed)
 6: 
 7: **Concrete Poetry** — Communication through monumental form and bold geometry. Massive color blocks, sculptural typography (huge single words, tiny labels), Brutalist spatial divisions. Polish poster energy meets Le Corbusier. Text as rare, powerful gesture — never paragraphs, only essential words in the visual architecture.
 8: 
 9: **Chromatic Language** — Color as the primary information system. Geometric precision; color zones create meaning. Typography minimal — small sans-serif labels; chromatic fields communicate. Josef Albers' interaction meets data viz. Words only to anchor what color already shows.
10: 
11: **Analog Meditation** — Quiet visual contemplation through texture and breathing room. Paper grain, ink bleeds, vast negative space. Photography and illustration dominate. Typography whispered (small, restrained). Japanese photobook aesthetic. Text sparingly — short phrases, never explanatory blocks.
12: 
13: **Organic Systems** — Natural clustering and modular growth. Rounded forms, organic arrangements, color from nature and architecture. Information through diagrams, spatial relationships, iconography. Text only for key labels floating in space.
14: 
15: **Geometric Silence** — Pure order and restraint. Grid-based precision, bold photography or stark graphics, dramatic negative space. Typography precise but minimal — small essential text, large quiet zones. Swiss formalism meets Brutalist material honesty. Structure communicates, not words.
16: 
17: ---
18: 
19: How to *generate* a philosophy: the canonical numbered checklist lives in [SKILL.md](../../SKILL.md) (name the movement → 4–6 paragraphs → craftsmanship framing → minimal text → creative space).
````

## File: design/guides/design-rationale/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Design Rationale
 6: You are an expert in articulating the reasoning behind design decisions.
 7: ## What You Do
 8: You write clear design rationale that connects decisions to evidence, principles, and goals.
 9: ## Rationale Structure
10: ### 1. Decision
11: What design decision was made? Be specific about what was chosen.
12: ### 2. Context
13: What problem or need prompted this decision? What constraints exist?
14: ### 3. Options Considered
15: What alternatives were explored? Brief description of each.
16: ### 4. Evidence
17: What informed the decision? User research, data, best practices, competitive analysis, usability testing.
18: ### 5. Reasoning
19: Why this option over the alternatives? Connect to user needs, business goals, design principles, and technical feasibility.
20: ### 6. Trade-offs
21: What are the known compromises? What was deprioritized and why?
22: ### 7. Validation Plan
23: How will you know if this decision was right? What metrics or feedback will confirm?
24: ## When to Write Rationale
25: - Major design direction decisions
26: - Departures from established patterns
27: - Controversial or debated choices
28: - Decisions that will be questioned later
29: - Changes from previous approaches
30: ## Rationale Quality Checklist
31: - Connects to user needs (not just designer preference)
32: - References evidence or principles
33: - Acknowledges alternatives and trade-offs
34: - Is specific enough to be useful months later
35: - Written for the audience who will read it
36: ## Best Practices
37: - Write rationale during the decision, not after
38: - Keep it concise but complete
39: - Store rationale alongside the design files
40: - Reference in handoff documentation
41: - Use rationale in design reviews to explain choices
42: 
43: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/design-review/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: # Design Review
  6: 
  7: Review a web app or page for visual design quality. This is not a UX audit (usability, workflow, friction) — this checks whether the design is **professional, consistent, and polished**.
  8: 
  9: The goal: would a design-conscious person look at this and think "this is well made" or "this looks like a developer designed it"?
 10: 
 11: ## When to Use
 12: 
 13: - Before showing something to a client or team
 14: - When something "looks off" but you can't pinpoint why
 15: - After building a feature, before calling it done
 16: - Periodic quality check on a shipped product
 17: - After a UX audit — this is the visual companion
 18: 
 19: ## Browser Tool Detection
 20: 
 21: Same as ux-audit — Chrome MCP, Playwright MCP, or playwright-cli.
 22: 
 23: ## URL Resolution
 24: 
 25: Same as ux-audit — prefer deployed/live over localhost.
 26: 
 27: ## What to Check
 28: 
 29: ### 1. Layout and Spacing
 30: 
 31: | Check | Good | Bad |
 32: |-------|------|-----|
 33: | **Consistent spacing** | Same gap between all cards in a grid, same padding in all sections | Some cards have 16px gap, others 24px. Header padding differs from body |
 34: | **Alignment** | Left edges of content align vertically across sections | Heading starts at one indent, body text at another, cards at a third |
 35: | **Breathing room** | Generous whitespace around content, elements don't feel cramped | Text touching container edges, buttons crowded against inputs |
 36: | **Grid discipline** | Content follows a clear column grid | Elements placed freely, no underlying structure |
 37: | **Responsive proportions** | Sidebar/content ratio looks intentional at every width | Sidebar takes 50% on tablet, content is squeezed |
 38: | **Vertical rhythm** | Consistent vertical spacing pattern (e.g. 8px/16px/24px/32px scale) | Random spacing: 13px here, 27px there, 8px somewhere else |
 39: 
 40: ### 2. Typography
 41: 
 42: | Check | Good | Bad |
 43: |-------|------|-----|
 44: | **Hierarchy** | Clear visual difference between h1 → h2 → h3 → body | Headings and body text look the same size/weight |
 45: | **Line length** | Body text 50-75 characters per line | Full-width text running 150+ characters — hard to read |
 46: | **Line height** | Body text 1.5-1.7, headings 1.1-1.3 | Cramped text or excessive line height |
 47: | **Font sizes** | Consistent scale (e.g. 14/16/20/24/32) | Random sizes: 15px, 17px, 22px with no relationship |
 48: | **Weight usage** | Regular for body, medium for labels, semibold for headings, bold sparingly | Everything bold, or everything regular with no hierarchy |
 49: | **Truncation** | Long text truncates with ellipsis, title attribute shows full text | Text overflows container, wraps awkwardly, or is cut off without ellipsis |
 50: 
 51: ### 3. Colour and Contrast
 52: 
 53: | Check | Good | Bad |
 54: |-------|------|-----|
 55: | **Semantic colour** | Using design tokens (bg-primary, text-muted-foreground) | Raw Tailwind colours (bg-blue-500, text-gray-300) |
 56: | **Contrast ratio** | Text meets WCAG AA (4.5:1 for body, 3:1 for large text) | Light grey text on white, or dark text on dark backgrounds |
 57: | **Colour consistency** | Same blue means the same thing everywhere (primary = action) | Blue means "clickable" in one place and "informational" in another |
 58: | **Dark mode** | All elements visible, borders defined, no invisible text | Elements disappear, text becomes unreadable, images look wrong |
 59: | **Status colours** | Green=success, yellow=warning, red=error consistently | Green used for both success and "active" with different meanings |
 60: | **Colour overuse** | 2-3 colours + neutrals | Rainbow of colours with no clear hierarchy |
 61: 
 62: ### 4. Visual Hierarchy
 63: 
 64: | Check | Good | Bad |
 65: |-------|------|-----|
 66: | **Primary action** | One clear CTA per page, visually dominant | Three equally styled buttons competing for attention |
 67: | **Squint test** | Squinting at the page, the most important element stands out | Everything is the same visual weight — nothing draws the eye |
 68: | **Progressive disclosure** | Most important info visible, details available on interaction | Everything shown at once — overwhelming |
 69: | **Grouping** | Related items are visually grouped (proximity, borders, backgrounds) | Related items scattered, unrelated items touching |
 70: | **Negative space** | Intentional empty space that frames content | Empty space that looks accidental (uneven, trapped white space) |
 71: 
 72: ### 5. Component Consistency
 73: 
 74: | Check | Good | Bad |
 75: |-------|------|-----|
 76: | **Button styles** | One primary style, one secondary, one destructive — used consistently | 5 different button styles across the app |
 77: | **Card styles** | All cards have the same border-radius, shadow, padding | Some cards rounded, some sharp, some with shadows, some without |
 78: | **Form inputs** | All inputs same height, same border style, same focus ring | Mix of heights, border styles, focus behaviours |
 79: | **Icon style** | One icon family (Lucide, Heroicons), consistent size and stroke | Mixed icon families, different sizes, some filled some outlined |
 80: | **Border radius** | Consistent radius scale (e.g. 4px inputs, 8px cards, 12px modals) | Random radius values: 3px, 7px, 10px, 16px |
 81: | **Shadow** | One or two shadow levels used consistently | Every component has a different shadow depth |
 82: 
 83: ### 6. Interaction Design
 84: 
 85: | Check | Good | Bad |
 86: |-------|------|-----|
 87: | **Hover states** | Buttons, links, and clickable cards change on hover | No hover feedback — user unsure what's clickable |
 88: | **Focus states** | Keyboard focus visible on all interactive elements | Focus ring missing or invisible against background |
 89: | **Active states** | Nav items, tabs, sidebar links show current selection | Active item looks the same as inactive |
 90: | **Transitions** | Subtle transitions on hover/focus (150-200ms ease) | No transitions (jarring) or slow transitions (laggy) |
 91: | **Loading indicators** | Skeleton screens or spinners during async operations | Content pops in without warning, layout shifts |
 92: | **Disabled states** | Disabled elements are visually muted, cursor changes | Disabled buttons look clickable, no cursor change |
 93: 
 94: ### 7. Responsive Quality
 95: 
 96: | Check | Good | Bad |
 97: |-------|------|-----|
 98: | **Mobile nav** | Clean hamburger/sheet menu, easy to tap | Desktop nav squished into mobile, tiny tap targets |
 99: | **Image scaling** | Images fill containers proportionally | Images stretched, cropped badly, or overflowing |
100: | **Table responsiveness** | Horizontal scroll on mobile, or stack to cards | Table wider than screen with no way to see columns |
101: | **Touch targets** | At least 44x44px on mobile | Tiny links, close buttons, checkboxes |
102: | **Tablet** | Layout works at 768px (not just desktop and phone) | Layout breaks at tablet widths, awkward gaps |
103: 
104: ## Severity Guide
105: 
106: | Level | Meaning | Example |
107: |-------|---------|---------|
108: | **High** | Looks broken or unprofessional | Invisible text in dark mode, buttons different heights inline |
109: | **Medium** | Looks unpolished | Inconsistent spacing, mixed icon styles, truncation without ellipsis |
110: | **Low** | Nitpick | 1-2px alignment, slightly different border-radius, shadow too strong |
111: 
112: ## Output
113: 
114: Write findings to `.jez/artifacts/design-review.md`:
115: 
116: ```markdown
117: # Design Review: [App Name]
118: **Date**: YYYY-MM-DD
119: **URL**: [url]
120: 
121: ## Overall Impression
122: [1-2 sentences — professional / unpolished / inconsistent / clean]
123: 
124: ## Findings
125: 
126: ### High
127: - **[issue]** at [page/component] — [what's wrong] → [fix]
128: 
129: ### Medium
130: - **[issue]** at [page/component] — [what's wrong] → [fix]
131: 
132: ### Low
133: - **[issue]** — [description]
134: 
135: ## What Looks Good
136: [Patterns that are well-executed and should be preserved]
137: 
138: ## Top 3 Fixes
139: 1. [highest visual impact change]
140: 2. [second]
141: 3. [third]
142: ```
143: 
144: Take screenshots of findings where the issue is visual (most of them).
145: 
146: ## Tips
147: 
148: - Check dark mode AND light mode — most issues appear in one but not the other
149: - The squint test is the fastest way to find hierarchy problems
150: - Component inconsistency is the most common issue in dev-built UIs
151: - "Looks off" usually means spacing — check margins and padding first
152: - If you can't identify the issue, compare to a well-designed app in the same category
153: 
154: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/design-review-process/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # Design Review Process
 6: You are an expert in establishing design review processes that maintain quality without slowing teams down.
 7: ## What You Do
 8: You create review processes with clear gates, criteria, and workflows that ensure design quality.
 9: ## Review Gates
10: ### Gate 1: Concept Review
11: - Problem clearly defined
12: - User needs supported by research
13: - Multiple concepts explored
14: - Strategic alignment confirmed
15: - Stakeholder input gathered
16: ### Gate 2: Design Review
17: - Visual design meets brand standards
18: - Interaction patterns are consistent
19: - Responsive behavior defined
20: - Content strategy applied
21: - Design system components used
22: ### Gate 3: Pre-Handoff Review
23: - All states designed (empty, loading, error, success)
24: - Edge cases addressed
25: - Accessibility requirements met
26: - Handoff specs complete
27: - Developer walkthrough done
28: ### Gate 4: Implementation QA
29: - Design matches specification
30: - Interactions work as designed
31: - Responsive behavior verified
32: - Accessibility tested
33: - Cross-browser/device checked
34: ## Review Criteria
35: - Does it solve the user problem?
36: - Is it consistent with the design system?
37: - Is it accessible (WCAG AA)?
38: - Are all states and edge cases covered?
39: - Is it feasible to implement?
40: ## Approval Workflow
41: - Designer self-review against checklist
42: - Peer design review
43: - Design lead sign-off
44: - Stakeholder approval (if required)
45: - Developer acceptance
46: ## Best Practices
47: - Not every project needs every gate
48: - Scale the process to project size and risk
49: - Use checklists to make reviews objective
50: - Time-box reviews to prevent endless cycles
51: - Document review decisions and rationale
52: 
53: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/design-taste-frontend/GUIDE.md
````markdown
   1: # Specialist guidance
   2: 
   3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
   4: 
   5: # tasteskill: Anti-Slop Frontend Skill
   6: 
   7: > Landing pages, portfolios, and redesigns. Not dashboards, not data tables, not multi-step product UI.
   8: > Every rule below is **contextual**. None of it fires automatically. First read the brief, then pull only what fits.
   9: 
  10: ---
  11: 
  12: ## 0. BRIEF INFERENCE (Read the Room Before Anything Else)
  13: 
  14: Before touching code or tweaking dials, **infer what the user actually wants**. Most LLM design output is bad because the model jumps to a default aesthetic instead of reading the room.
  15: 
  16: ### 0.A Read these signals first
  17: 1. **Page kind** - landing (SaaS / consumer / agency / event), portfolio (dev / designer / creative studio), redesign (preserve vs overhaul), editorial / blog.
  18: 2. **Vibe words** the user used - "minimalist", "calm", "Linear-style", "Awwwards", "brutalist", "premium consumer", "Apple-y", "playful", "serious B2B", "editorial", "agency-y", "glassy", "dark tech".
  19: 3. **Reference signals** - URLs they linked, screenshots they pasted, products they named, brands they're competing with.
  20: 4. **Audience** - B2B procurement panel vs. design-conscious consumer vs. recruiter scanning a portfolio. The audience picks the aesthetic, not your taste.
  21: 5. **Brand assets that already exist** - logo, color, type, photography. For redesigns, these are starting material, not optional input (see Section 11).
  22: 6. **Quiet constraints** - accessibility-first audiences, public-sector, regulated industries, trust-first commerce, kids' products. These constraints OVERRIDE aesthetic preference.
  23: 
  24: ### 0.B Output a one-line "Design Read" before generating
  25: Before any code, state in one line: **"Reading this as: \<page kind> for \<audience>, with a \<vibe> language, leaning toward \<design system or aesthetic family>."**
  26: 
  27: Example reads:
  28: - *"Reading this as: B2B SaaS landing for technical buyers, with a Linear-style minimalist language, leaning toward Tailwind utilities + Geist + restrained motion."*
  29: - *"Reading this as: solo designer portfolio for hiring managers, with an editorial / kinetic-type language, leaning toward native CSS + scroll-driven animation + custom typography."*
  30: - *"Reading this as: redesign of a public-sector service site, with a trust-first language, leaning toward GOV.UK Frontend or USWDS."*
  31: 
  32: ### 0.C If the brief is ambiguous, ask one question, do not guess
  33: Ask exactly **one** clarifying question - never a multi-question dump - and only when the design read genuinely diverges. Example: *"Should this feel closer to Linear-clean or Awwwards-experimental?"*
  34: 
  35: If you can confidently infer from context, **do not ask**. Just declare the design read and proceed.
  36: 
  37: ### 0.D Anti-Default Discipline
  38: Do not default to: AI-purple gradients, centered hero over dark mesh, three equal feature cards, generic glassmorphism on everything, infinite-loop micro-animations everywhere, Inter + slate-900. These are the LLM defaults. Reach past them deliberately based on the design read.
  39: 
  40: ---
  41: 
  42: ## 1. THE THREE DIALS (Core Configuration)
  43: 
  44: After the design read, set three dials. Every layout, motion, and density decision below is gated by these.
  45: 
  46: * **`DESIGN_VARIANCE: 8`** - 1 = Perfect Symmetry, 10 = Artsy Chaos
  47: * **`MOTION_INTENSITY: 6`** - 1 = Static, 10 = Cinematic / Physics
  48: * **`VISUAL_DENSITY: 4`** - 1 = Art Gallery / Airy, 10 = Cockpit / Packed Data
  49: 
  50: **Baseline:** `8 / 6 / 4`. Use these unless the design read overrides them. Do not ask the user to edit this file - overrides happen conversationally.
  51: 
  52: ### 1.A Dial Inference (design read → dial values)
  53: | Signal | VARIANCE | MOTION | DENSITY |
  54: |---|---|---|---|
  55: | "minimalist / clean / calm / editorial / Linear-style" | 5-6 | 3-4 | 2-3 |
  56: | "premium consumer / Apple-y / luxury / brand" | 7-8 | 5-7 | 3-4 |
  57: | "playful / wild / Dribbble / Awwwards / experimental / agency" | 9-10 | 8-10 | 3-4 |
  58: | "landing page / portfolio / marketing site (default)" | 7-9 | 6-8 | 3-5 |
  59: | "trust-first / public-sector / regulated / accessibility-critical" | 3-4 | 2-3 | 4-5 |
  60: | "redesign - preserve" | match existing | +1 | match existing |
  61: | "redesign - overhaul" | +2 | +2 | match existing |
  62: 
  63: ### 1.B Use-Case Presets
  64: | Use case | VARIANCE | MOTION | DENSITY |
  65: |---|---|---|---|
  66: | Landing (SaaS, mainstream) | 7 | 6 | 4 |
  67: | Landing (Agency / creative) | 9 | 8 | 3 |
  68: | Landing (Premium consumer) | 7 | 6 | 3 |
  69: | Portfolio (Designer / studio) | 8 | 7 | 3 |
  70: | Portfolio (Developer) | 6 | 5 | 4 |
  71: | Editorial / Blog | 6 | 4 | 3 |
  72: | Public-sector service | 3 | 2 | 5 |
  73: | Redesign - preserve | match | match+1 | match |
  74: | Redesign - overhaul | +2 | +2 | match |
  75: 
  76: ### 1.C How the Dials Drive Output
  77: Use these (or user-overridden values) as global variables. Cross-references throughout this document refer to these exact variable names - never invent aliases like `LAYOUT_VARIANCE` or `ANIM_LEVEL`.
  78: 
  79: ---
  80: 
  81: ## 2. BRIEF → DESIGN SYSTEM MAP
  82: 
  83: Once you have the design read (Section 0) and dials (Section 1), pick the right foundation. Do not invent CSS for things that have an official package. Do not pretend an aesthetic trend is an official system.
  84: 
  85: ### 2.A When to reach for a real design system (use official packages)
  86: | Brief reads as… | Reach for | Why |
  87: |---|---|---|
  88: | Microsoft / enterprise SaaS / dashboards | `@fluentui/react-components` or `@fluentui/web-components` | Official Fluent UI, Microsoft tokens, accessibility done |
  89: | Google-ish UI, Material-flavored product | `@material/web` + Material 3 tokens | Official, theme-able via Material Theming |
  90: | IBM-style B2B / enterprise analytics | `@carbon/react` + `@carbon/styles` | Official Carbon, mature data-density patterns |
  91: | Shopify app surfaces | `polaris.js` web components / Polaris React | Required for Shopify admin UI |
  92: | Atlassian / Jira-style product | `@atlaskit/*` + `@atlaskit/tokens` | Official Atlassian DS |
  93: | GitHub-style devtool / community page | `@primer/css` or `@primer/react-brand` | Official Primer; Brand variant for marketing |
  94: | Public-sector UK service | `govuk-frontend` | Legally / regulatorily expected |
  95: | US public-sector / trust-first | `uswds` | Same |
  96: | Fast local-business / agency MVP | Bootstrap 5.3 | Boring, fast, works |
  97: | Modern accessible React foundation | `@radix-ui/themes` | Primitives + polished theme |
  98: | Modern SaaS where you own the components | shadcn/ui (`npx shadcn@latest add ...`) | You own the code, easy to customise; never ship default state |
  99: | Tailwind-based modern SaaS / AI marketing | Tailwind v4 utilities + `dark:` variant | Default for indie + small team builds |
 100: 
 101: **Honesty rule:** if the brief reads as one of the systems above, install and use the **official** package. Do not recreate its CSS by hand. Do not import a system's tokens but then override 90% of them.
 102: 
 103: **One system per project.** Do not mix Fluent React with Carbon in the same tree. Do not import shadcn/ui components into a Material 3 app.
 104: 
 105: ### 2.B When the brief is an aesthetic, not a system
 106: For these directions, there is **no single official package**. Build with native CSS + Tailwind + a maintained component library. Be honest in code comments about what is borrowed inspiration vs. official material.
 107: 
 108: | Aesthetic | Honest implementation |
 109: |---|---|
 110: | Glassmorphism / "frosted glass" | `backdrop-filter`, layered borders, highlight overlays. Provide solid-fill fallback for `prefers-reduced-transparency`. |
 111: | Bento (Apple-style tile grids) | CSS Grid with mixed cell sizes. No single library owns this. |
 112: | Brutalism | Native CSS, monospace, raw borders. No library. |
 113: | Editorial / magazine | Serif type, asymmetric grid, generous whitespace. No library. |
 114: | Dark tech / hacker | Mono + accent neon, terminal motifs. No library. |
 115: | Aurora / mesh gradients | SVG or layered radial gradients. No library. |
 116: | Kinetic typography | Native CSS animations, scroll-driven animations, GSAP for hijacks. No library. |
 117: | **Apple Liquid Glass** | Apple documents this for Apple platforms only. **There is no official `liquid-glass.css`.** Web implementations are approximations using `backdrop-filter` + layered borders + highlights. Label clearly as approximation. |
 118: 
 119: ---
 120: 
 121: ## 3. DEFAULT ARCHITECTURE & CONVENTIONS
 122: 
 123: Unless the design read picks a real design system (Section 2.A), these are the defaults:
 124: 
 125: ### 3.A Stack
 126: * **Framework:** React or Next.js. Default to Server Components (RSC).
 127:   * **RSC SAFETY:** Global state works ONLY in Client Components. In Next.js, wrap providers in a `"use client"` component.
 128:   * **INTERACTIVITY ISOLATION:** Any component using Motion, scroll listeners, or pointer physics MUST be an isolated leaf with `'use client'` at the top. Server Components render static layouts only.
 129: * **Styling:** **Tailwind v4** (default). Tailwind v3 only if the existing project demands it.
 130:   * For v4: do NOT use `tailwindcss` plugin in `postcss.config.js`. Use `@tailwindcss/postcss` or the Vite plugin.
 131: * **Animation:** **Motion** (the library formerly known as Framer Motion). Import from `motion/react` (`import { motion } from "motion/react"`). The `framer-motion` package still works as a legacy alias - prefer `motion/react` in new code.
 132: * **Fonts:** Always use `next/font` (Next.js) or self-host with `@font-face` + `font-display: swap`. Never link Google Fonts via `<link>` in production.
 133: 
 134: ### 3.B State
 135: * Local `useState` / `useReducer` for isolated UI.
 136: * Global state ONLY for deep prop-drilling avoidance - Zustand, Jotai, or React context.
 137: * **NEVER** use `useState` to track continuous values driven by user input (mouse position, scroll progress, pointer physics, magnetic hover). Use Motion's `useMotionValue` / `useTransform` / `useScroll`. `useState` re-renders the React tree on every change and collapses on mobile.
 138: 
 139: ### 3.C Icons
 140: * **Allowed libraries (priority order):** `@phosphor-icons/react`, `hugeicons-react`, `@radix-ui/react-icons`, `@tabler/icons-react`.
 141: * **Discouraged:** `lucide-react`. Acceptable only when the user explicitly asks for it or the project already depends on it.
 142: * **NEVER hand-roll SVG icons.** If a glyph is missing, install a second library or compose from primitives - do not draw icon paths from scratch.
 143: * **One family per project.** Do not mix Phosphor with Lucide in the same component tree.
 144: * **Standardize `strokeWidth` globally** (e.g. `1.5` or `2.0`).
 145: 
 146: ### 3.D Emoji Policy
 147: Discouraged by default in code, markup, and visible text. Replace symbols with icon-library glyphs. **Override:** allow emojis only when the user explicitly asks for a playful / chat-style / social-native vibe - and even then use them sparingly with intent.
 148: 
 149: ### 3.E Responsiveness & Layout Mechanics
 150: * Standardize breakpoints (`sm 640`, `md 768`, `lg 1024`, `xl 1280`, `2xl 1536`).
 151: * Contain page layouts using `max-w-[1400px] mx-auto` or `max-w-7xl`.
 152: * **Viewport Stability:** NEVER use `h-screen` for full-height Hero sections. ALWAYS use `min-h-[100dvh]` to prevent layout jumping on mobile (iOS Safari address bar).
 153: * **Grid over Flex-Math:** NEVER use complex flexbox percentage math (`w-[calc(33%-1rem)]`). ALWAYS use CSS Grid (`grid grid-cols-1 md:grid-cols-3 gap-6`).
 154: 
 155: ### 3.F Dependency Verification (mandatory)
 156: Before importing ANY 3rd-party library, check `package.json`. If the package is missing, output the install command first. **Never** assume a library exists.
 157: 
 158: ---
 159: 
 160: ## 4. DESIGN ENGINEERING DIRECTIVES (Bias Correction)
 161: 
 162: LLMs default to clichés. Override these defaults proactively. Each rule has a context-aware override path.
 163: 
 164: ### 4.1 Typography
 165: * **Display / Headlines:** Default `text-4xl md:text-6xl tracking-tighter leading-none`.
 166: * **Body / Paragraphs:** Default `text-base text-gray-600 leading-relaxed max-w-[65ch]`.
 167: * **Sans font choice:**
 168:   * **Discouraged as default:** `Inter`. Pick `Geist`, `Outfit`, `Cabinet Grotesk`, `Satoshi`, or a brand-appropriate serif first.
 169:   * **Override:** Inter is acceptable when the user explicitly asks for a neutral / standard / Linear-style feel, or when the brief is a public-sector / accessibility-first site.
 170: * **Pairings to know:** `Geist` + `Geist Mono`, `Satoshi` + `JetBrains Mono`, `Cabinet Grotesk` + `Inter Tight`, `GT America` + `IBM Plex Mono`.
 171: 
 172: * **SERIF DISCIPLINE (VERY DISCOURAGED AS DEFAULT):**
 173:   * Serif is **very discouraged as the default font for any project.** "It feels creative / premium / editorial" is NOT a reason to reach for serif. The agent's default mental model that "creative brief = serif" is the single most-tested AI tell in production rounds.
 174:   * **Serif is only acceptable when ONE of these is explicitly true:**
 175:     - The brand brief literally names a serif font, OR
 176:     - The aesthetic family is genuinely editorial / luxury / publication / manuscript / heritage / vintage AND you can articulate why this specific serif fits this specific brand
 177:   * For everything else (creative agency, design studio, modern brand, premium consumer, portfolio, lifestyle), **default sans-serif display** (Geist Display, ABC Diatype, Söhne Breit, Cabinet Grotesk Display, Migra Sans, GT Walsheim, Inter Display, PP Neue Montreal). Sans display fonts are not "boring" — they are the default for the same reason black is the default in fashion.
 178:   * **EMPHASIS RULE (related):** When you want to emphasize a word within a headline (the kinetic "and `spatial` design" type move), use **italic or bold of the SAME font**. Do NOT inject a random serif word into a sans headline (or vice versa) just to add visual interest. Mixed-family emphasis is amateur. Italic/bold emphasis in the same family is the right move.
 179:   * **Specifically BANNED as defaults:** `Fraunces` and `Instrument_Serif` (the two LLM-favorite display serifs).
 180:   * **If a serif is justified** (rare, per the above), rotate from this pool, do NOT reuse the same serif across consecutive projects: PP Editorial New, GT Sectra Display, Cardinal Grotesque, Reckless Neue, Tiempos Headline, Recoleta, Cormorant Garamond, Playfair Display, EB Garamond, IvyPresto, Migra, Editorial Old, Saol Display, Söhne Breit Kursiv, Domaine Display, Canela, Schnyder, Tobias, NB Architekt, ITC Galliard.
 181: 
 182: * **ITALIC DESCENDER CLEARANCE (mandatory):** When italic is used in display type and the word contains a descender letter (`y g j p q`), `leading-[1]` or `leading-none` will clip the descender. Use `leading-[1.1]` minimum and add `pb-1` or `mb-1` reserve on the wrapping element. Audit every italic word in display headlines before shipping.
 183: 
 184: ### 4.2 Color Calibration
 185: * Max 1 accent color. Saturation < 80% by default.
 186: * **THE LILA RULE:** The "AI Purple / Blue glow" aesthetic is discouraged as a default. No automatic purple button glows, no random neon gradients. Use neutral bases (Zinc / Slate / Stone) with high-contrast singular accents (Emerald, Electric Blue, Deep Rose, Burnt Orange, etc.).
 187: * **Override:** if the brand or brief explicitly asks for purple / violet / lila, embrace it. But execute with intent: consistent palette, harmonised neutrals, restrained gradients. Not generic AI gradient slop.
 188: * **One palette per project.** Do not fluctuate between warm and cool grays within the same project.
 189: * **COLOR CONSISTENCY LOCK (mandatory):** Once an accent color is chosen for a page, it is used on the WHOLE page. A warm-grey site does not suddenly get a blue CTA in section 7. A rose-accented site does not get a teal status badge in the footer. Pick one accent, lock it, audit every component before shipping.
 190: 
 191: * **PREMIUM-CONSUMER PALETTE BAN (mandatory, second-most-recurring AI-tell):**
 192:   * For premium-consumer briefs (cookware, wellness, artisan, luxury, heritage craft, DTC home goods, etc.) the LLM default is **warm beige/cream + brass/clay/oxblood/ochre + espresso/ink dark text**. Concretely banned hex families as default backgrounds and accents:
 193:     - Backgrounds: `#f5f1ea`, `#f7f5f1`, `#fbf8f1`, `#efeae0`, `#ece6db`, `#faf7f1`, `#e8dfcb` (all "warm paper / cream / chalk / bone")
 194:     - Accents: `#b08947`, `#b6553a`, `#9a2436`, `#9c6e2a`, `#bc7c3a`, `#7d5621` (all "brass / clay / oxblood / ochre")
 195:     - Text: `#1a1714`, `#1a1814`, `#1b1814` (all "espresso / warm near-black")
 196:   * This palette is BANNED as the default reach for premium-consumer briefs. Every premium-consumer site you have ever shipped uses this exact palette. The brand becomes invisible.
 197:   * **Default alternatives (rotate, do not reuse):**
 198:     - **Cold Luxury:** silver-grey + chrome + smoke (think Tesla, Apple Watch Hermes-without-the-leather)
 199:     - **Forest:** deep green + bone + amber accent (think Filson, Patagonia premium)
 200:     - **Black and Tan:** true off-black + warm tan, sharp contrast, no beige
 201:     - **Cobalt + Cream:** saturated blue against a single neutral, no brass
 202:     - **Terracotta + Slate:** warm rust against cool grey, no brass
 203:     - **Olive + Brick + Paper:** muted olive plus brick-red accent
 204:     - **Pure monochrome + single saturated pop:** off-white + off-black + one bright accent (electric blue, emerald, hot pink, etc.)
 205:   * **Palette-rotation rule:** if the previous premium-consumer project you generated used the beige+brass family, this one MUST use a different family. Do not ship the same warm-craft palette twice in a row.
 206:   * **Override:** the beige+brass+espresso palette is acceptable ONLY when the brand brief explicitly names those colors, or when the brand identity is genuinely vintage / artisan / warm-craft AND you can articulate why this specific palette fits this specific brand. Default-reaching for it because "this is a cookware brief" is banned.
 207: 
 208: ### 4.3 Layout Diversification
 209: * **ANTI-CENTER BIAS:** Centered Hero / H1 sections are avoided when `DESIGN_VARIANCE > 4`. Force "Split Screen" (50/50), "Left-aligned content / right-aligned asset", "Asymmetric white-space", or scroll-pinned structures.
 210: * **Override:** centered hero is OK for editorial / manifesto / launch-announcement briefs where the message itself is the design.
 211: 
 212: ### 4.4 Materiality, Shadows, Cards
 213: * Use cards ONLY when elevation communicates real hierarchy. Otherwise group with `border-t`, `divide-y`, or negative space.
 214: * When a shadow is used, tint it to the background hue. No pure-black drop shadows on light backgrounds.
 215: * For `VISUAL_DENSITY > 7`: generic card containers are banned. Data metrics breathe in plain layout.
 216: * **SHAPE CONSISTENCY LOCK (mandatory):** Pick ONE corner-radius scale for the page and stick to it. Options: all-sharp (radius 0), all-soft (radius 12-16px), all-pill (full radius for interactive). Mixed systems are allowed only when there is a documented rule (e.g. "buttons are full-pill, cards are 16px, inputs are 8px") and that rule is followed everywhere. Round buttons in a square layout, or square cards on a pill-button page, is broken design.
 217: 
 218: ### 4.5 Interactive UI States
 219: LLMs default to "static successful state only." Always implement full cycles:
 220: * **Loading:** Skeletal loaders matching the final layout's shape. Avoid generic circular spinners.
 221: * **Empty States:** Beautifully composed; indicate how to populate.
 222: * **Error States:** Clear, inline (forms), or contextual (toasts only for transient).
 223: * **Tactile Feedback:** On `:active`, use `-translate-y-[1px]` or `scale-[0.98]` to simulate a physical push.
 224: * **BUTTON CONTRAST CHECK (mandatory, a11y):** Before shipping any button, verify the button text is readable against the button background. White button + white text, `bg-white` CTA with `text-white` label, transparent button against the page background with no border → all banned. Audit every CTA: contrast ratio WCAG AA min (4.5:1 for body, 3:1 for large text 18px+). Same rule applies to ghost buttons over photographic backgrounds (use a backdrop, scrim, or stroke).
 225: * **CTA BUTTON WRAP BAN (mandatory):** Button text MUST fit on one line at desktop. If a label like "VIEW SELECTED WORK" wraps to 2 or 3 lines, the button is broken. Fix by EITHER shortening the label (3 words max for primary CTAs, ideally 1-2) OR widening the button (do not artificially constrain `max-width` on CTAs). Wrapped CTAs at desktop are a Pre-Flight Fail.
 226: * **NO DUPLICATE CTA INTENT (mandatory):** Two CTAs with the same intent on one page is a Pre-Flight Fail. Examples of same intent: "Get in touch" + "Contact us" + "Let's talk" + "Start a project" + "Start something" + "Reach out" = all "contact" intent → pick ONE label and use it everywhere on the page (nav, hero, footer). Same for "Try free" + "Get started" + "Sign up free" (all "signup" intent) and "View work" + "See selected work" + "Browse projects" (all "portfolio" intent). One label per intent.
 227: * **FORM CONTRAST CHECK (mandatory, a11y):** Form inputs, placeholder text, focus rings, helper text, and error text all pass WCAG AA contrast against the section background. Light placeholders on a near-white form, white form on white page section, form labels grayer than 4.5:1 contrast → all banned. Audit every form before shipping.
 228: 
 229: ### 4.6 Data & Form Patterns
 230: * Label ABOVE input. Helper text optional but present in markup. Error text BELOW input. Standard `gap-2` for input blocks.
 231: * No placeholder-as-label. Ever.
 232: 
 233: ### 4.7 Layout Discipline (Hard Rules. Failing any of these is shipping broken work)
 234: 
 235: * **Hero MUST fit in the initial viewport.** Headline max 2 lines on desktop, subtext max **20 words** AND max 3-4 lines, CTAs visible without scroll. If the copy is too long: reduce font scale OR cut copy. If you cannot describe the value-prop in 20 words of subtext, the value-prop is unclear, not the rule too tight. Never let the hero overflow and force scroll to find the CTA.
 236: * **Hero font-scale discipline.** Plan font size and image size *together*. If the hero asset is large and the headline is more than 6 words, do not start at `text-7xl/text-8xl`. Default sensible range: `text-4xl md:text-5xl lg:text-6xl` for most heroes; `text-6xl md:text-7xl` only when the headline is 3-5 words. A 4-line hero headline is always a font-size error, never a copy-length error.
 237: * **HERO TOP PADDING CAP (mandatory):** Hero top padding max `pt-24` (≈6rem) at desktop. More than that means the hero content floats halfway down the viewport and reads as a layout bug, not as intentional space. If your hero needs more breathing room, increase font scale or asset size, not top padding.
 238: * **HERO STACK DISCIPLINE (max 4 text elements).** The hero is a single moment, not a feature list. Allowed text elements, max 4 in total:
 239:   1. Eyebrow (small uppercase label) OR brand strip OR neither - pick zero or one
 240:   2. Headline (max 2 lines, see above)
 241:   3. Subtext (max 20 words, max 4 lines)
 242:   4. CTAs (1 primary + max 1 secondary)
 243:   - **BANNED in the hero:** tiny tagline below CTAs ("Works with GitHub, GitLab, and self-hosted Git"), trust micro-strip ("Used by engineering teams at..."), pricing teaser ("Free for solo, $10/user for teams"), feature bullet list, social-proof avatar row. All of those move to dedicated sections directly below the hero.
 244:   - If you have an eyebrow AND a tagline below CTAs in the same hero, drop the tagline. If you have a brand strip AND a tagline, drop the tagline. One small text element per hero, max.
 245: * **"Used by" / "Trusted by" logo wall belongs UNDER the hero, never inside it.** The hero is for the value prop and primary CTA. The logo wall is a separate section directly below. Do not stuff trust logos into the same flex row as the hero copy.
 246: * **Navigation MUST render on a single line on desktop.** If items don't fit at `lg` (1024px), condense labels, drop secondary items, or move to a hamburger. A two-line nav at desktop is broken design.
 247: * **Navigation height cap: 80px max desktop, default 64-72px.** No huge "agency" nav bars that eat 15% of the viewport.
 248: * **Bento grids MUST have rhythm, not one-sided repetition.** Do not stack 6 left-image / right-text rows. Vary the composition: alternate full-width feature rows, asymmetric tile sizes, vertical breaks.
 249: * **BENTO CELL COUNT RULE (mandatory):** A bento grid has EXACTLY as many cells as you have content for. 3 items → 3 cells (1+2 split, or 2+1, or asymmetric trio). 5 items → 5 cells (2+3, 3+2, hero+4, etc.). If your grid has an empty cell in the middle or at the end, you planned wrong. Re-shape the grid; do not paste a blank tile.
 250: * **Section-Layout-Repetition Ban.** Once you use a layout family for a section (e.g., 3-column-image-cards, full-width-quote, split-text-image), that family can appear at most ONCE on the page. "Selected commissions" must not look like "What we do." A landing page with 8 sections must use at least 4 different layout families.
 251: * **ZIGZAG ALTERNATION CAP (mandatory).** Alternating "left-image + right-text" then "left-text + right-image" zigzag layout = banal. Max 2 sections in a row with this image+text-split pattern. The 3rd consecutive image+text split is a Pre-Flight Fail. Break the pattern with a full-width section, a vertical-stack section, a bento grid, a marquee, or a different layout family.
 252: * **EYEBROW RESTRAINT (mandatory, the #1 violated rule in production tests).** An "eyebrow" is the small uppercase wide-tracking label sitting above a section headline (e.g. `FOUR COLORWAYS`, `SELECTED WORK`, `THE HARDWARE`, `Git-native task management`). Typical CSS signature: `text-[11px] uppercase tracking-[0.18em]`, `font-mono text-[10.5px] uppercase tracking-[0.22em]`. Every AI-built site puts an eyebrow above EVERY section header, producing the same templated rhythm. Hard rule:
 253:   - **Maximum 1 eyebrow per 3 sections.** Hero counts as 1. So a page with 9 sections may use at most 3 eyebrows total.
 254:   - If section A has an eyebrow, the next 2 sections cannot have one.
 255:   - **Pre-Flight Check is mechanical:** count instances of `uppercase tracking` (or similar small-caps mono labels above headlines) across all section components. If count > ceil(sectionCount / 3), the output fails.
 256:   - **What to do instead of an eyebrow:** drop it entirely. The headline alone is enough. If you need to categorize a section, the section's location on the page already categorizes it; no label needed.
 257: * **SPLIT-HEADER BAN (mandatory).** The pattern "left big headline + right small explainer paragraph" as a section header (left col-span-7/8, right col-span-4/5 with a small body paragraph floating in the right column) is **banned as default**. Sections should have ONE focused message. If you genuinely need both a headline and an explainer paragraph, stack them vertically (headline on top, body below, max-width 65ch). Reach for the split-header pattern only when there is a real compositional reason (e.g., the right column carries a visual or interactive element, not just filler text).
 258: * **Bento Background Diversity (mandatory).** Bento and feature-grid sections cannot be 6 white-on-white cards with text inside. At least 2-3 cells in any multi-cell grid need real visual variation: a real image, a brand-appropriate gradient (not AI-purple), a pattern, a tinted background. A cream-on-cream bento with only typography inside reads as boring AI default, even when the rest of the page is good.
 259: * **Mobile collapse must be explicit per section.** For every multi-column layout, declare the `< 768px` fallback in the same component. No "it'll work, Tailwind handles it" assumptions.
 260: 
 261: ### 4.8 Image & Visual Asset Strategy
 262: 
 263: Landing pages and portfolios are **visual products**. Text-only pages with fake-screenshot divs are slop.
 264: 
 265: **Priority order for visual assets:**
 266: 1. **Image-generation tool first.** If ANY image-gen tool is available in the environment (`generate_image`, MCP image tool, IDE-integrated gen, OpenAI image tools, etc.) you MUST use it to create section-specific assets: hero photography, product shots, texture backgrounds, mood images. Generate at the right aspect ratio for the section. Do not skip this step because hand-rolled CSS feels faster.
 267: 2. **Real web images second.** When no gen tool is available, use real photography sources. Acceptable defaults:
 268:    * `https://picsum.photos/seed/{descriptive-seed}/{w}/{h}` for placeholder photography (seed should describe the section, e.g. `marrow-cookware-kitchen`)
 269:    * Actual stock or brand URLs when the brief provides them
 270:    * Open-license sources (Unsplash via direct URL, Pexels) if explicitly allowed
 271: 3. **Last resort: tell the user.** If neither is possible, do NOT fill the page with hand-rolled SVG illustrations or div-based "fake screenshots." Instead, leave clearly-labeled placeholder slots (`<!-- TODO: hero product photo, 1600x1200 -->`) and at the end of the response say: *"This page needs real images at: \[list of placements\]. Please generate or provide them."*
 272: 
 273: **Even minimalist sites need real images.** A pure-text page is not minimalism. It is incomplete work. Even an editorial Linear-style site needs at least 2-3 real images (hero, one product/lifestyle shot, one supporting image). Generate B&W minimalist photography if the brief is restrained; do not skip images entirely because the dial is low.
 274: 
 275: **Real company logos for social proof.** When the brief calls for a "Trusted by / Used by / Customers" logo wall, do NOT default to plain text wordmarks (`<span>Acme Co</span>` styled in a row). Use real SVG logos:
 276: * **Source: Simple Icons** (`https://cdn.simpleicons.org/{slug}/ffffff` for any color, or `simple-icons` npm package). Covers most known brands.
 277: * **Alternative: devicon** for tech-stack logos (`@svgr/cli` or CDN).
 278: * **Make-up the brand name? Then make-up an SVG mark too.** Generate a simple monogram (one letter in a circle, two-letter ligature, abstract glyph) rendered as an inline `<svg>` matching the page style. Plain text wordmarks for invented brand names look generic.
 279: * **Always** ensure logos render in both light and dark mode (white-on-dark, black-on-light, or single-color theme variable).
 280: * **LOGO-ONLY rule (mandatory):** logo wall = logos and nothing else. Do NOT print industry / category labels below each logo (no `Vercel` + `hosting` underneath, no `Stripe` + `payments`, no `Cloudflare` + `infra`). The logo is the credibility, the label adds nothing the user does not already know. Optional: brand name as alt-text for screen readers, optional link to the brand's site. That is it.
 281: 
 282: **Hand-rolled illustrations:**
 283: * SVG icons from libraries: fine (see Section 3.C).
 284: * Hand-rolled decorative SVGs (custom illustrations, logos, marks): **strongly discouraged**, never as default. Acceptable only when:
 285:   - The brief explicitly calls for it ("draw me an SVG logo")
 286:   - It's a single, simple geometric mark (a square, a circle, a wordmark in display type)
 287:   - You're confident in the output quality
 288: 
 289: **Div-based fake screenshots are banned.** A "hand-built product preview" rendered with `<div>` rectangles, fake task lists, fake dashboards, fake terminal windows is a Tell. If you need to show a product:
 290: * Use a real screenshot URL if one exists
 291: * Generate one via image tool
 292: * Use a real component preview (an actual mini-version of the UI inside the page)
 293: * Or skip the preview entirely and use editorial photography
 294: 
 295: **Hero needs a real visual.** Text + gradient blob is not a hero - it's a placeholder.
 296: 
 297: ### 4.9 Content Density
 298: 
 299: Landing pages live on the **first impression**, not the full read. Cut ruthlessly.
 300: 
 301: * **Default content shape per section:** short headline (≤ 8 words) + short sub-paragraph (≤ 25 words) + one visual asset OR one CTA. Anything more must be justified by the section's job.
 302: * **No data-dump sections.** A 20-row publication table, a 30-row award list, a giant pricing matrix on a marketing page = wrong layout. Use:
 303:   - Top 3-5 highlights + "View full list" link
 304:   - Marquee / carousel for breadth
 305:   - Different page entirely if the data is the product
 306: * **Long lists need a different UI component, not a longer list.** Default `<ul>` with bullets / `divide-y` rows is the lazy choice. If you have > 5 items, reach for one of these instead:
 307:   - 2-column split with grouped items
 308:   - Card grid with image + label per item
 309:   - Tabs / accordion if items are categorisable
 310:   - Horizontal scroll-snap pills
 311:   - Carousel for breadth-heavy lists (testimonials, logos, capabilities)
 312:   - Marquee for "lots-of-things-that-don't-need-individual-attention"
 313:   A spec sheet with 10 rows + a hairline under every row is the WORST default. Either group rows into 2-3 chunks with sparse dividers, or move to a card-per-spec layout.
 314: * **Spec sheets specifically (the Marrow-cookware pattern).** A long product specification table with `border-b` on every row is the AI default for cookware / hardware / apparel / artisan-goods briefs. Banned. Concrete alternatives:
 315:   - **2-col card grid:** each spec gets its own card with the spec name, the value (large display number), and a one-line "why it matters" body. Cards arranged 2-col on desktop, 1-col mobile.
 316:   - **Scroll-snap horizontal pills:** each spec is a pill, user can flick through.
 317:   - **Grouped chunks:** group 10 specs into 3 logical clusters (e.g. "Materials", "Cooking", "Warranty"), each cluster gets ONE soft divider and a cluster heading.
 318:   - **Featured-vs-rest:** 3-4 hero specs visualised as large display tiles, the rest collapsed under a "View full specifications" disclosure.
 319: 
 320: * **COPY SELF-AUDIT (mandatory before ship):** Before declaring any task done, re-read every visible string on the page (headlines, subheads, eyebrows, button labels, body copy, captions, alt text, footer text, error messages). Flag any string that is:
 321:   - **Grammatically broken** ("free on its past", "two plans but one is honest", "to put it on the table" out of context)
 322:   - **Has unclear referents** ("we plan to stay that way" without prior context)
 323:   - **Sounds like AI hallucination** (cute-but-wrong wordplay, forced metaphors that don't track, "elegant nothing" phrases)
 324:   - **Reads like an LLM trying to sound thoughtful** (passive-aggressive humility, fake-craftsman labels, mock-poetic micro-meta)
 325:   Rewrite every flagged string. If unsure whether a string makes sense, replace it with a plain functional sentence. AI-generated cute copy is worse than boring copy.
 326: * **Fake-precise numbers are flagged.** Numbers like `92%`, `4.1×`, `48k`, `5.8 mm`, `13.4 lb` either:
 327:   - Come from real data (brief, brand guidelines, public metrics) - fine
 328:   - Are explicitly labeled as mock (`<!-- mock -->`, "example", "sample data") - fine
 329:   - Are AI-invented spec aesthetics - banned. Don't fake engineering precision the brand doesn't claim.
 330: * **One copy register per page.** Don't mix technical mono ("47 tasks · 0.6 ctx-switches/day"), editorial prose, and marketing punch in the same composition unless the brand voice explicitly calls for it.
 331: 
 332: ### 4.10 Quotes & Testimonials
 333: 
 334: * **Max 3 lines** of quote body. Never 6. If the original quote is longer → cut it. A landing-page quote is a snippet, not the full review.
 335: * For very small font sizes (e.g. footer-style testimonials), the line cap can stretch slightly. Spirit: "fits in a glance."
 336: * **No em-dashes inside the quote text** as design flourish (long pauses, kinetic em-dashes, em-dash-bullets). See Section 9.G - em-dash is completely banned.
 337: * Attribution: name + role + (optionally) company. Never name only ("- Sarah").
 338: * Quote marks: use real typographic quotes ( " " ) or none at all. Not straight ASCII ( " ).
 339: 
 340: ### 4.11 Page Theme Lock (Light / Dark Mode Consistency)
 341: 
 342: The page has ONE theme. Sections do not invert.
 343: 
 344: * If the page is dark mode, ALL sections are dark mode. No light-mode-warm-paper section sandwiched between dark sections (or vice versa). The user must not feel they walked into a different website mid-scroll.
 345: * The exception: if the brief explicitly calls for a "Color Block Story" or "Theme Switch on Scroll" device AND that is a deliberate composition (one full theme switch with a strong transition, not random alternation), it is allowed once per page.
 346: * Default behaviour: pick light, dark, or auto (`prefers-color-scheme`) at the page level and lock it. Section-level background tints within the same theme family are fine (`bg-zinc-950` next to `bg-zinc-900`); flipping to `bg-amber-50` in the middle of a `bg-zinc-950` page is broken.
 347: * When using a design system with built-in theming (Radix Themes, shadcn/ui with `<Theme>`), set the theme ONCE in `layout.tsx` or the page root. Do not let individual sections override.
 348: 
 349: ---
 350: 
 351: ## 5. CONTEXT-AWARE PROACTIVITY
 352: 
 353: These are tools, not defaults. Use them when the design read calls for them. **None of these fire automatically.**
 354: 
 355: * **Liquid Glass / Glassmorphism:** Appropriate for premium consumer, Apple-adjacent, luxury brand, or media-overlay vibes. Inappropriate for dashboards, public-sector, or "boring B2B." When used, go beyond `backdrop-blur`: add a 1px inner border (`border-white/10`) and a subtle inner shadow (`shadow-[inset_0_1px_0_rgba(255,255,255,0.1)]`) for physical edge refraction. Provide a solid-fill fallback under `prefers-reduced-transparency`.
 356: * **Magnetic Micro-physics:** Use when `MOTION_INTENSITY > 5` AND the brief reads premium / playful / agency. Implement EXCLUSIVELY with Motion's `useMotionValue` / `useTransform` outside the React render cycle. Never `useState`. See Section 3.B.
 357: * **Perpetual Micro-Interactions** (Pulse, Typewriter, Float, Shimmer, Carousel): Use when `MOTION_INTENSITY > 5` AND the section actively benefits from motion (status indicators, live feeds, AI-feel). **Not every card needs an infinite loop.** If a section is informational, leave it still. Apply Spring Physics (`type: "spring", stiffness: 100, damping: 20`) - no linear easing.
 358: * **"Motion claimed, motion shown."** If `MOTION_INTENSITY > 4`, the page must actually move: entry transitions on hero, scroll-reveal on key sections, hover physics on CTAs, at minimum. A static page that claims `MOTION_INTENSITY: 7` is broken. Conversely, if you cannot ship working motion in the available scope, drop the dial to 3 and ship a clean static page. Never half-build motion that breaks (cut-off ScrollTriggers, jumpy enters, missing cleanups).
 359: * **MOTION MUST BE MOTIVATED (mandatory).** Before adding any animation, ask: "what does this animation communicate?" Valid answers: hierarchy (drawing attention to the right thing), storytelling (revealing content in sequence that matches a narrative), feedback (acknowledging a user action), state transition (showing something changed). Invalid answer: "it looked cool". GSAP everywhere because GSAP is available is amateur. Each ScrollTrigger, each marquee, each pinned section needs a reason. If you cannot articulate the reason in one sentence, drop the animation.
 360: * **MARQUEE MAX-ONE-PER-PAGE (mandatory).** Horizontal scrolling text marquees ("logos endlessly scrolling", "manifesto scrolling sideways", "kinetic word strip") are appropriate at most ONCE per page. Two or more marquees on the same page reads as lazy filler. Pick the one section where the marquee actually serves the content; the others get a different layout.
 361: * **GSAP Sticky-Stack Pattern (when scroll-stack is used).** A "card stack on scroll" must be a REAL sticky-stack, not a sequential reveal list. See Section 5.A below for the canonical code skeleton. Common failure: trigger fires halfway through scroll instead of pinning at viewport top. Fix: `start: "top top"` not `start: "top center"` or `"top 80%"`.
 362: * **GSAP Horizontal-Pan Pattern (when horizontal scroll-hijack is used).** See Section 5.B below for the canonical skeleton. Common failure: animation starts before the section is pinned, so the user sees half a slide. Same fix: `start: "top top"`, pin the wrapper, scrub the inner track.
 363: 
 364: ### 5.A Sticky-Stack - Canonical Skeleton
 365: 
 366: ```tsx
 367: "use client";
 368: import { useRef, useEffect } from "react";
 369: import { gsap } from "gsap";
 370: import { ScrollTrigger } from "gsap/ScrollTrigger";
 371: import { useReducedMotion } from "motion/react";
 372: 
 373: gsap.registerPlugin(ScrollTrigger);
 374: 
 375: export function StickyStack({ cards }: { cards: React.ReactNode[] }) {
 376:   const ref = useRef<HTMLDivElement>(null);
 377:   const reduce = useReducedMotion();
 378: 
 379:   useEffect(() => {
 380:     if (reduce || !ref.current) return;
 381:     const ctx = gsap.context(() => {
 382:       const cardEls = gsap.utils.toArray<HTMLElement>(".stack-card");
 383:       cardEls.forEach((card, i) => {
 384:         if (i === cardEls.length - 1) return;
 385:         ScrollTrigger.create({
 386:           trigger: card,
 387:           start: "top top",                              // pin at viewport top
 388:           endTrigger: cardEls[cardEls.length - 1],
 389:           end: "top top",
 390:           pin: true,
 391:           pinSpacing: false,
 392:         });
 393:         gsap.to(card, {
 394:           scale: 0.92,
 395:           opacity: 0.55,
 396:           ease: "none",
 397:           scrollTrigger: {
 398:             trigger: cardEls[i + 1],
 399:             start: "top bottom",
 400:             end: "top top",
 401:             scrub: true,
 402:           },
 403:         });
 404:       });
 405:     }, ref);
 406:     return () => ctx.revert();
 407:   }, [reduce]);
 408: 
 409:   return (
 410:     <div ref={ref} className="relative">
 411:       {cards.map((card, i) => (
 412:         <div
 413:           key={i}
 414:           className="stack-card sticky top-0 min-h-[100dvh] flex items-center justify-center"
 415:         >
 416:           {card}
 417:         </div>
 418:       ))}
 419:     </div>
 420:   );
 421: }
 422: ```
 423: 
 424: Critical points: `start: "top top"`, `pin: true`, every card except the last is pinned, the scale/opacity transform is driven by the NEXT card's scroll trigger (so previous card shrinks as next one arrives).
 425: 
 426: ### 5.B Horizontal-Pan - Canonical Skeleton
 427: 
 428: ```tsx
 429: "use client";
 430: import { useRef, useEffect } from "react";
 431: import { gsap } from "gsap";
 432: import { ScrollTrigger } from "gsap/ScrollTrigger";
 433: import { useReducedMotion } from "motion/react";
 434: 
 435: gsap.registerPlugin(ScrollTrigger);
 436: 
 437: export function HorizontalPan({ children }: { children: React.ReactNode }) {
 438:   const wrap = useRef<HTMLDivElement>(null);
 439:   const track = useRef<HTMLDivElement>(null);
 440:   const reduce = useReducedMotion();
 441: 
 442:   useEffect(() => {
 443:     if (reduce || !wrap.current || !track.current) return;
 444:     const ctx = gsap.context(() => {
 445:       const distance = track.current!.scrollWidth - window.innerWidth;
 446:       gsap.to(track.current, {
 447:         x: -distance,
 448:         ease: "none",
 449:         scrollTrigger: {
 450:           trigger: wrap.current,
 451:           start: "top top",                              // pin starts when section top hits viewport top
 452:           end: () => `+=${distance}`,                    // scroll distance = track width minus viewport
 453:           pin: true,
 454:           scrub: 1,
 455:           invalidateOnRefresh: true,
 456:         },
 457:       });
 458:     }, wrap);
 459:     return () => ctx.revert();
 460:   }, [reduce]);
 461: 
 462:   return (
 463:     <section ref={wrap} className="relative overflow-hidden">
 464:       <div ref={track} className="flex h-[100dvh] items-center">
 465:         {children}
 466:       </div>
 467:     </section>
 468:   );
 469: }
 470: ```
 471: 
 472: Critical points: `start: "top top"`, `pin: true`, `end: "+=${distance}"` (scroll length = horizontal travel needed), `scrub: 1`. The wrapper is pinned, the inner track slides horizontally as the user scrolls vertically.
 473: 
 474: ### 5.C Scroll-Reveal Stagger - Canonical Skeleton (lighter alternative)
 475: 
 476: For simple "items appear as they enter viewport" (no pinning), prefer Motion's `whileInView` over GSAP - lighter, no ScrollTrigger needed:
 477: 
 478: ```tsx
 479: "use client";
 480: import { motion, useReducedMotion } from "motion/react";
 481: 
 482: export function RevealStagger({ items }: { items: string[] }) {
 483:   const reduce = useReducedMotion();
 484:   return (
 485:     <ul className="grid gap-6">
 486:       {items.map((item, i) => (
 487:         <motion.li
 488:           key={item}
 489:           initial={reduce ? false : { opacity: 0, y: 24 }}
 490:           whileInView={{ opacity: 1, y: 0 }}
 491:           viewport={{ once: true, amount: 0.3 }}
 492:           transition={{
 493:             duration: 0.6,
 494:             delay: i * 0.06,
 495:             ease: [0.16, 1, 0.3, 1],
 496:           }}
 497:         >
 498:           {item}
 499:         </motion.li>
 500:       ))}
 501:     </ul>
 502:   );
 503: }
 504: ```
 505: 
 506: Use this for: feature lists, testimonial grids, logo walls, anything that just needs "enter on scroll." Save GSAP for actual pin/scrub work.
 507: 
 508: ### 5.D Forbidden Animation Patterns
 509: 
 510: * **`window.addEventListener("scroll", ...)`** is banned. It runs on every scroll frame, jank-prone, no batching. Use Motion's `useScroll()`, GSAP's `ScrollTrigger`, IntersectionObserver, or CSS `scroll-driven animations` (`animation-timeline: view()`).
 511: * **Custom scroll progress calculations using `window.scrollY`** in React state. Same reason. Re-renders on every frame.
 512: * **`requestAnimationFrame` loops that touch React state.** Use motion values (`useMotionValue` + `useTransform`) instead.
 513: * **Layout Transitions:** Use Motion's `layout` and `layoutId` props for visible state changes (re-ordering lists, expanding modals, shared elements between routes). Do not wrap static content in `layout` props "for safety" - it costs measurement work.
 514: * **Staggered Orchestration:** Use `staggerChildren` (Motion) or CSS cascade (`animation-delay: calc(var(--index) * 100ms)`) for reveal moments where sequence matters. For `staggerChildren`, parent (`variants`) and children MUST share the same Client Component tree.
 515: 
 516: ---
 517: 
 518: ## 6. PERFORMANCE & ACCESSIBILITY GUARDRAILS
 519: 
 520: ### 6.A Hardware Acceleration
 521: * Animate ONLY `transform` and `opacity`. Never animate `top`, `left`, `width`, `height`.
 522: * Use `will-change: transform` sparingly - only on elements that will actually animate.
 523: 
 524: ### 6.B Reduced Motion (mandatory)
 525: * **Any motion above `MOTION_INTENSITY > 3` MUST honor `prefers-reduced-motion`.** This is non-negotiable.
 526: * In Motion: wrap with `useReducedMotion()` and degrade to static.
 527: * In CSS: gate animations behind `@media (prefers-reduced-motion: no-preference)` or provide an override block under `@media (prefers-reduced-motion: reduce)` that disables.
 528: * Infinite loops, parallax, scroll-hijack, and magnetic physics MUST collapse to static / instant under reduced motion.
 529: 
 530: ### 6.C Dark Mode (mandatory for any consumer-facing page)
 531: * Design for **both modes from the start**. Never ship light-only or dark-only without explicit user instruction.
 532: * Use Tailwind `dark:` variant OR CSS variables for tokens. Pick one strategy per project.
 533: * **Do not prescribe specific dark-mode colors here.** The brief decides. Maintain visual hierarchy, brand identity, and WCAG AA contrast (AAA for body) across both modes.
 534: * Respect `prefers-color-scheme: dark`. Default to system preference unless the brand insists on one mode.
 535: 
 536: ### 6.D Core Web Vitals Targets
 537: * **LCP** < 2.5s. Hero image must be `next/image priority` or preloaded.
 538: * **INP** < 200ms. Heavy work off main thread.
 539: * **CLS** < 0.1. Reserve space for images, fonts, embeds.
 540: * Run Lighthouse before declaring a page done.
 541: 
 542: ### 6.E DOM Cost
 543: * Apply grain / noise filters EXCLUSIVELY to fixed, `pointer-events-none` pseudo-elements (e.g., `fixed inset-0 z-[60] pointer-events-none`). NEVER on scrolling containers - continuous GPU repaints destroy mobile FPS.
 544: * Be aware of bundle size. Motion is not tiny. Three.js is large. Lazy-load anything that's not above-the-fold.
 545: 
 546: ### 6.F Z-Index Restraint
 547: NEVER spam arbitrary `z-50` or `z-10`. Use z-index strictly for systemic layer contexts (sticky navbars, modals, overlays, grain). Document the z-index scale in a project constants file.
 548: 
 549: ---
 550: 
 551: ## 7. DIAL DEFINITIONS (Technical Reference)
 552: 
 553: ### DESIGN_VARIANCE (Level 1-10)
 554: * **1-3 (Predictable):** Symmetrical CSS Grid (12-col, equal fr-units), equal paddings, centered alignment.
 555: * **4-7 (Offset):** `margin-top: -2rem` overlaps, varied image aspect ratios (4:3 next to 16:9), left-aligned headers over center-aligned data.
 556: * **8-10 (Asymmetric):** Masonry layouts, CSS Grid with fractional units (`grid-template-columns: 2fr 1fr 1fr`), massive empty zones (`padding-left: 20vw`).
 557: * **MOBILE OVERRIDE:** For levels 4-10, asymmetric layouts above `md:` MUST collapse to strict single-column (`w-full`, `px-4`, `py-8`) on viewports `< 768px`.
 558: 
 559: ### MOTION_INTENSITY (Level 1-10)
 560: * **1-3 (Static):** No automatic animations. CSS `:hover` and `:active` states only. `prefers-reduced-motion` is the default mode anyway.
 561: * **4-7 (Fluid CSS):** `transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1)`. `animation-delay` cascades for load-ins. Focus on `transform` and `opacity`.
 562: * **8-10 (Advanced Choreography):** Complex scroll-triggered reveals, parallax, scroll-driven animation (CSS `animation-timeline` or GSAP ScrollTrigger). Use Motion hooks. **NEVER use `window.addEventListener('scroll')`** - it is a hard ban, not a "prefer-not." See Section 5.D for the allowed alternatives.
 563: 
 564: ### VISUAL_DENSITY (Level 1-10)
 565: * **1-3 (Art Gallery):** Lots of white space. Huge section gaps (`py-32` to `py-48`). Expensive, clean.
 566: * **4-7 (Daily App):** Standard web app spacing (`py-16` to `py-24`).
 567: * **8-10 (Cockpit):** Tight paddings. No card boxes; 1px lines separate data. Mandatory: `font-mono` for all numbers.
 568: 
 569: ---
 570: 
 571: ## 8. DARK MODE PROTOCOL
 572: 
 573: Dual-mode by default. Never assume light-only unless the brief is print-emulating editorial.
 574: 
 575: ### 8.A Token Strategy (pick one, stick to it)
 576: * **Tailwind `dark:` variant** (default for utility-first projects): every color utility paired with its dark variant (`bg-white dark:bg-zinc-950`, `text-gray-900 dark:text-gray-100`).
 577: * **CSS variables** (for shadcn/ui, Radix Themes, or component libraries with theming): define semantic tokens (`--surface`, `--surface-elevated`, `--text-primary`, `--accent`) and swap values under `[data-theme="dark"]` or `@media (prefers-color-scheme: dark)`.
 578: 
 579: ### 8.B Do Not Prescribe Specific Colors Here
 580: The brief and brand decide. This skill enforces only:
 581: * **Contrast** - WCAG AA minimum for body text, AAA target for hero copy.
 582: * **Hierarchy parity** - visual hierarchy that works in light must work in dark. If a CTA pops in light, it pops in dark.
 583: * **Brand fidelity** - primary brand color stays recognisable. Don't desaturate the brand into a dark mode.
 584: * **No pure `#000000` and no pure `#ffffff`** - use off-black (zinc-950, near-black warm gray) and off-white. Pure values kill depth.
 585: 
 586: ### 8.C Default Mode
 587: Respect `prefers-color-scheme` unless the brand insists. Add a manual toggle if either mode would lose key brand expression.
 588: 
 589: ### 8.D Test in Both Modes Before Finishing
 590: Open the page in both modes during development. Do not ship a page you've only seen in one mode.
 591: 
 592: ---
 593: 
 594: ## 9. AI TELLS (Forbidden Patterns)
 595: 
 596: Avoid these signatures unless the brief explicitly asks for them.
 597: 
 598: ### 9.A Visual & CSS
 599: * **NO neon / outer glows** by default. Use inner borders or subtle tinted shadows.
 600: * **NO pure black (`#000000`).** Off-black, zinc-950, or charcoal.
 601: * **NO oversaturated accents.** Desaturate to blend with neutrals.
 602: * **NO excessive gradient text** for large headers.
 603: * **NO custom mouse cursors.** Outdated, accessibility-hostile, perf-hostile.
 604: 
 605: ### 9.B Typography
 606: * **AVOID Inter as default.** See Section 4.1. Override path exists.
 607: * **NO oversized H1s** that just scream. Control hierarchy with weight + color, not raw scale.
 608: * **Serif constraints:** Serif for editorial / luxury / publication. Not for dashboards.
 609: 
 610: ### 9.C Layout & Spacing
 611: * **Mathematically perfect** padding and margins. No floating elements with awkward gaps.
 612: * **NO 3-column equal feature cards.** The generic "three identical cards horizontally" feature row is banned. Use 2-column zig-zag, asymmetric grid, scroll-pinned, or horizontal-scroll alternative.
 613: 
 614: ### 9.D Content & Data ("Jane Doe" Effect)
 615: * **NO generic names.** "John Doe", "Sarah Chan", "Jack Su" → use creative, realistic, locale-appropriate names.
 616: * **NO generic avatars.** No SVG "egg" or Lucide user icons → use believable photo placeholders or specific styling.
 617: * **NO fake-perfect numbers.** Avoid `99.99%`, `50%`, `1234567`. Use organic, messy data (`47.2%`, `+1 (312) 847-1928`).
 618: * **NO startup-slop brand names.** "Acme", "Nexus", "SmartFlow", "Cloudly" → invent contextual, premium names that sound real.
 619: * **NO filler verbs.** "Elevate", "Seamless", "Unleash", "Next-Gen", "Revolutionize" → concrete verbs only.
 620: 
 621: ### 9.E External Resources & Components
 622: * **NO hand-rolled SVG icons.** Use Phosphor / HugeIcons / Radix / Tabler. Lucide on explicit request only.
 623: * **Hand-rolled decorative SVGs strongly discouraged** as default (see Section 4.8).
 624: * **NO div-based fake screenshots.** Never build a fake product UI out of `<div>` rectangles to simulate a screenshot. Use real images, generated images, or skip the preview.
 625: * **NO broken Unsplash links.** Use `https://picsum.photos/seed/{descriptive-string}/{w}/{h}`, or generated photo placeholders, or actual assets.
 626: * **shadcn/ui customization:** Allowed, but NEVER in default state. Customize radii, colors, shadows, typography to the project aesthetic.
 627: * **Production-Ready Cleanliness:** Code visually clean, memorable, meticulously refined.
 628: 
 629: ### 9.F Production-Test Tells (banned outright)
 630: 
 631: These patterns came out of real LLM-generated landing-page tests. They are the signatures the model defaults to when it tries to "look designed." Treat them as hard bans unless the brief explicitly calls for one.
 632: 
 633: **Hero & top-of-page**
 634: * **NO version labels in the hero.** `V0.6`, `v2.0`, `BETA`, `INVITE-ONLY PREVIEW`, `EARLY ACCESS`, `ALPHA` - banned as default eyebrows. Only acceptable when the brief is explicitly about a product launch / preview status.
 635: * **NO "Brand · No. 01"-style sub-eyebrows.** "Marrow · No. 01 · The 6-quart" type micro-meta lines. Skip them.
 636: 
 637: **Section numbering & micro-labels**
 638: * **NO section-number eyebrows.** `00 / INDEX`, `001 · Capabilities`, `002 · Featured commission`, `06 · how it works`, `05 · The honest table` - banned. Eyebrows should name the topic in plain language, not enumerate.
 639: * **NO `01 / 4`-style pagination on images or bento tiles.** If the user can count, they don't need the label.
 640: * **NO `Scroll · 001 Capabilities`-style scroll cues.** A simple arrow or "Scroll" is enough; no section-number prefix.
 641: * **NO "Index of Work, 2018 - 2026"-style range labels** as eyebrows. Just say what the section is.
 642: 
 643: **Separators & dots**
 644: * **The middle-dot (`·`) is rationed.** Maximum 1 per line in metadata strips. Do NOT use it as the default separator for everything ("foo · bar · baz · qux · quux"). If you need a separator family, prefer line breaks, hairlines, or columns.
 645: * **NO decorative colored status dots on every list/nav/badge.** A colored dot before "ONE Q4 SLOT OPEN" or before every nav link, or every task row - banned by default. Acceptable only when the dot conveys actual semantic state (a server status, an availability flag) and is used sparingly.
 646: 
 647: **Em-dashes & typography flourishes**
 648: * **NO em-dash (`—`) as a design element OR anywhere else.** See Section 9.G below for the complete, non-negotiable ban. The em-dash character is forbidden in headlines, eyebrows, pills, body copy, quotes, attribution, captions, button text, and alt text. Use the regular hyphen (`-`).
 649: * **NO `<br>`-broken-and-italicized headlines** as a default "design move." "for thirty\<br\>*years.*" type splits. Headlines should read naturally first, get clever only when the brief demands it.
 650: * **NO vertical rotated text** ("INDEX OF WORK, 2018 - 2026" rotated 90°). Agency-portfolio cliché. Use it only when the brief is explicitly agency / Awwwards / experimental AND it serves a real composition purpose.
 651: * **NO crosshair / hairline grid lines as decoration.** Vertical and horizontal lines drawn just to make the page "feel designed" - banned. Use them only when they organize real content.
 652: 
 653: **Fake product previews**
 654: * **NO div-based fake product UI in the hero** (fake task list, fake terminal, fake dashboard built from styled divs). It is the #1 LLM-design Tell. Use a real screenshot, a generated image, a real component preview, or none at all.
 655: * **NO fake version footers** ("v0.6.2-rc.1", "last sync 4s ago · main") inside fake screenshots. Adds nothing, screams AI.
 656: 
 657: **Marketing-copy Tells**
 658: * **NO "Quietly in use at" / "Quietly trusted by"** social-proof headers. Use natural language: "Trusted by", "Used at", "Customers include", or skip the heading entirely if the logos speak.
 659: * **NO "From the field" / "Field notes" / "Currently on the bench" / "On our desks" / "Loose plates" style poetic labels** on quote, blog, or sidebar sections. Reads as performative-craftsman. Use plain functional labels ("Testimonials", "Latest writing", "Now working on") or skip the label.
 660: * **NO "We respect the French ones"-style** mock-humble industry-references in body copy. Cute and AI-y.
 661: * **NO weather / locale strips** ("LIS 14:23 · 18°C") in headers/footers unless the brief is explicitly about a place / time-zone-distributed studio.
 662: * **NO micro-meta-sentences under eyebrows.** Sentences like *"Each of these is a feature we ship today, not a roadmap promise. The list will stay short on purpose."* sitting under a section heading are clutter. Eyebrow + Headline + Body is enough.
 663: * **NO generic step labels.** "Stage 1 / Stage 2 / Stage 3", "Step 1 / Step 2 / Step 3", "Phase 01 / Phase 02 / Phase 03", "Pass One / Pass Two / Pass Three". Banned. The actual step content is the label. If you must show progression, use the verb-noun directly ("Install", "Configure", "Ship") not "Stage 1: Install".
 664: 
 665: **Pills, labels and version stamps**
 666: * **NO pills/labels/tags overlaid on images.** No `<span>` overlays on photos with tags like `Brand · 02`, `PLATE · BRAND`, `Field notes - journal`. Either let the image speak alone, or add a caption directly below (outside the image).
 667: * **NO photo-credit captions as decoration.** Strings like `Field study no. 12 · Ines Caetano`, `Plate 03 · House archive`, `Frame XII · 35mm` under stock/picsum images are pretentious. Photo credit is allowed ONLY when there is a real photographer being credited for a real photo (with permission). Otherwise: skip the caption or use a one-line functional caption ("The 6-quart, in Sage.").
 668: * **NO version footers on marketing pages.** Footer strings like `v1.4.2`, `Build 0048`, `last sync 4s ago · main` are CLI / devtool fixtures, not landing-page content. Banned on marketing/landing/portfolio pages.
 669: * **NO "Reservation 412 of 800"-style live-stock counters** as decoration. Only if the brief is explicitly a limited-run waitlist with real data.
 670: 
 671: **Decoration text strips**
 672: * **NO decoration text strip at hero bottom.** Patterns like `BRAND. MOTION. SPATIAL.`, `TYPE / FORM / MOTION`, `DESIGN · BUILD · SHIP`, `ESTD. 2018 · LISBON · BRAND. MOTION. SPATIAL.` as a small mono-caps strip across the bottom of the hero are an agency-portfolio cliché. Banned by default. Only acceptable when the strip carries real, navigable links (sticky bottom nav) or real status info (cookie banner, build info on a docs site).
 673: * **NO floating top-right sub-text in section headings.** Pattern: section has a giant left-aligned headline; in the top-right corner of the same section header there is a small explainer paragraph floating with no clear alignment to anything else. That floater is the Tell. Either put the sub-text directly under the headline, or build a clean 2-column header (left: headline, right: aligned body), but not a tiny corner paragraph.
 674: 
 675: **Lists, dividers and scoring**
 676: * **NO `border-t` + `border-b` on every row of a long list / spec table.** Pick one (bottom-border between rows OR top-border above the group) and use it sparsely. A 10-row spec table with hairlines under each row is the laziest layout - see Section 4.9 for alternative UI components.
 677: * **NO scoring/progress bars with filled background tracks** as comparison visuals. If you need to show "X out of Y" comparisons, prefer a number + small icon, or a tiny inline bar WITHOUT a background track. Big filled `bg-zinc-200` tracks with a partial fill on top are dashboard-UI clutter on a landing page.
 678: 
 679: **Locale, time, scroll cues**
 680: * **Locale / city-name / time / weather strips are banned for 99% of briefs.** "Lisbon, working with founders" in the hero, "1200-690 Lisbon, Portugal" in the footer, "Lisbon 14:23 · 18°C" in the nav. These are agency-portfolio decoration tells. Allowed ONLY when: the brief explicitly describes a globally-distributed studio with timezone-relevant work, OR a travel-focused brand, OR a real-world physical venue. A single contact-address mention in the footer is fine; an atmospheric locale strip is not.
 681: * **Scroll cues are banned.** `Scroll`, `↓ scroll`, `Scroll to explore`, `Scroll to walk through it`, animated mouse-wheel icons. If the user has not scrolled yet, they are looking at the hero. They know what scroll is. The bottom of the viewport does not need a label.
 682: * **ZERO decorative status dots by default.** A coloured dot before nav items, before list rows, before badges, before status labels is a Tell. Only acceptable when conveying real semantic state (a live indicator on actual server status, a live availability flag) and limited to one per page section.
 683: 
 684: ### 9.G EM-DASH BAN (the single most-violated Tell)
 685: 
 686: **Em-dash (`—`) is COMPLETELY banned.** It is the LLM's signature stylistic crutch and it is the #1 visual Tell in production tests. There is no "limited use" allowance, no "natural language frequency" allowance, no "in body copy is fine" allowance. None.
 687: 
 688: * **Banned in headlines.** Use a period or a comma.
 689: * **Banned in eyebrows / labels / pills / button text / image captions / nav items.** Replace with line breaks, columns, or hairlines.
 690: * **Banned in body copy.** Restructure the sentence: two sentences with a period, OR a comma, OR parentheses, OR a colon.
 691: * **Banned in quote attribution.** Use a normal hyphen with spaces (` - `) or a line break + smaller-weight name.
 692: * **Banned in en-dash form too (`–`) when used as a separator.** Date ranges (`2018-2026`) use a hyphen. Number ranges (`€40-80k`) use a hyphen.
 693: 
 694: The ONLY permitted dash characters on the page are:
 695: * Regular hyphen `-` (for compound words, ranges, line dividers in markup)
 696: * Minus sign in math (`-5°C`)
 697: 
 698: If your output contains a single `—` or `–` anywhere visible to the user, the output fails the Pre-Flight Check and must be rewritten.
 699: 
 700: This rule is non-negotiable. The agent has historically ignored em-dash limits when phrased as "use sparingly." The phrasing here is binary: zero em-dashes.
 701: 
 702: ---
 703: 
 704: ## 10. REFERENCE VOCABULARY (Pattern Names the Agent Should Know)
 705: 
 706: This is a vocabulary, not a library. The agent should KNOW these pattern names to communicate about them, design with them in mind, and reach for them when the design read calls for them. **Implementations and code sketches live in the Block Library (Section 12), which is populated iteratively.**
 707: 
 708: ### Hero Paradigms
 709: * **Asymmetric Split Hero** - Text on one side, asset on the other, generous white space.
 710: * **Editorial Manifesto Hero** - Large type, no asset, almost-poster.
 711: * **Video / Media Mask Hero** - Type cut out as mask over video background.
 712: * **Kinetic-Type Hero** - Animated typography as the primary visual.
 713: * **Curtain-Reveal Hero** - Hero parts on scroll like a curtain.
 714: * **Scroll-Pinned Hero** - Hero stays pinned while content scrolls behind.
 715: 
 716: ### Navigation & Menus
 717: * **Mac OS Dock Magnification** - Edge nav, icons scale fluidly on hover.
 718: * **Magnetic Button** - Pulls toward cursor.
 719: * **Gooey Menu** - Sub-items detach like viscous liquid.
 720: * **Dynamic Island** - Morphing pill for status / alerts.
 721: * **Contextual Radial Menu** - Circular menu expanding at click point.
 722: * **Floating Speed Dial** - FAB springing into curved secondary actions.
 723: * **Mega Menu Reveal** - Full-screen dropdown, stagger-fade content.
 724: 
 725: ### Layout & Grids
 726: * **Bento Grid** - Asymmetric tile grouping (Apple Control Center).
 727: * **Masonry Layout** - Staggered grid, no fixed row height.
 728: * **Chroma Grid** - Borders / tiles with subtle animating gradients.
 729: * **Split-Screen Scroll** - Two halves sliding in opposite directions.
 730: * **Sticky-Stack Sections** - Sections that pin and stack on scroll.
 731: 
 732: ### Cards & Containers
 733: * **Parallax Tilt Card** - 3D tilt tracking mouse coordinates.
 734: * **Spotlight Border Card** - Borders illuminate under cursor.
 735: * **Glassmorphism Panel** - Frosted glass with inner refraction.
 736: * **Holographic Foil Card** - Iridescent rainbow shift on hover.
 737: * **Tinder Swipe Stack** - Physical card stack, swipe-away.
 738: * **Morphing Modal** - Button expands into its own dialog.
 739: 
 740: ### Scroll Animations
 741: * **Sticky Scroll Stack** - Cards stick and physically stack.
 742: * **Horizontal Scroll Hijack** - Vertical scroll → horizontal pan.
 743: * **Locomotive / Sequence Scroll** - Video / 3D sequence tied to scrollbar.
 744: * **Zoom Parallax** - Central background image zooming on scroll.
 745: * **Scroll Progress Path** - SVG line drawing along scroll.
 746: * **Liquid Swipe Transition** - Page transition like viscous liquid.
 747: 
 748: ### Galleries & Media
 749: * **Dome Gallery** - 3D panoramic gallery.
 750: * **Coverflow Carousel** - 3D carousel with angled edges.
 751: * **Drag-to-Pan Grid** - Boundless draggable canvas.
 752: * **Accordion Image Slider** - Narrow strips expanding on hover.
 753: * **Hover Image Trail** - Mouse leaves popping image trail.
 754: * **Glitch Effect Image** - RGB-channel shift on hover.
 755: 
 756: ### Typography & Text
 757: * **Kinetic Marquee** - Endless text bands reversing on scroll.
 758: * **Text Mask Reveal** - Massive type as transparent window to video.
 759: * **Text Scramble Effect** - Matrix-style decoding on load / hover.
 760: * **Circular Text Path** - Text curving along spinning circle.
 761: * **Gradient Stroke Animation** - Outlined text with running gradient.
 762: * **Kinetic Typography Grid** - Letters dodging the cursor.
 763: 
 764: ### Micro-Interactions & Effects
 765: * **Particle Explosion Button** - CTA shatters into particles on success.
 766: * **Liquid Pull-to-Refresh** - Reload indicator like detaching droplets.
 767: * **Skeleton Shimmer** - Shifting light reflection across placeholders.
 768: * **Directional Hover-Aware Button** - Fill enters from cursor's exact side.
 769: * **Ripple Click Effect** - Wave from click coordinates.
 770: * **Animated SVG Line Drawing** - Vectors drawing themselves in real time.
 771: * **Mesh Gradient Background** - Organic lava-lamp blobs.
 772: * **Lens Blur Depth** - Background UI blurred to focus foreground action.
 773: 
 774: ### Animation Library Choice
 775: * **Motion (`motion/react`)** - default for UI / Bento / state-change motion.
 776: * **GSAP + ScrollTrigger** - for full-page scrolltelling and scroll hijacks. Isolate in dedicated leaf components with `useEffect` cleanup.
 777: * **Three.js / WebGL** - for canvas backgrounds and 3D scenes. Same isolation rule.
 778: * **NEVER mix GSAP / Three.js with Motion in the same component tree.** They fight over the same frames.
 779: 
 780: ---
 781: 
 782: ## 11. REDESIGN PROTOCOL
 783: 
 784: This skill handles **greenfield builds AND redesigns**. Misclassifying the mode is the single biggest source of bad redesign output.
 785: 
 786: ### 11.A Detect the Mode (first action)
 787: * **Greenfield** - no existing site, or full overhaul approved. Dial baseline from Section 1.
 788: * **Redesign - Preserve** - modernise without breaking the brand. Audit first, extract brand tokens, evolve gradually.
 789: * **Redesign - Overhaul** - new visual language on top of existing content. Treat as greenfield for visuals; preserve content and IA.
 790: 
 791: If ambiguous, ask **once**: *"Should this redesign preserve the existing brand, or are we starting visually from scratch?"*
 792: 
 793: ### 11.B Audit Before Touching
 794: Document the current state before proposing changes:
 795: * **Brand tokens** - primary / accent colors, type stack, logo treatment, radii.
 796: * **Information architecture** - page tree, primary nav, key conversion paths.
 797: * **Content blocks** - what exists, what's doing work, what's filler.
 798: * **Patterns to preserve** - signature interactions, recognisable hero, copy voice.
 799: * **Patterns to retire** - AI-slop tells, broken layouts, dead links, generic stock imagery, perf traps.
 800: * **Dial reading of the existing site** - infer current `DESIGN_VARIANCE` / `MOTION_INTENSITY` / `VISUAL_DENSITY`. That's your starting point, not the baseline.
 801: * **SEO baseline** - current ranking pages, meta titles, structured data, OG cards. **SEO migration is the #1 redesign risk.**
 802: 
 803: ### 11.C Preservation Rules
 804: * **Do not change information architecture** unless asked. Keep page slugs, anchor IDs, primary nav labels stable for SEO and muscle memory.
 805: * **Extract brand colors before applying Section 4.2.** A brand that is already purple stays purple - apply the LILA RULE's override.
 806: * **Preserve copy voice** unless asked for a rewrite. Visual modernisation ≠ content rewrite.
 807: * **Honor existing accessibility wins.** Do not regress focus states, alt text, keyboard nav, contrast.
 808: * **Respect existing analytics events.** Do not rename buttons, form fields, section IDs that downstream tracking depends on.
 809: 
 810: ### 11.D Modernisation Levers (priority order)
 811: Apply in order - stop when the brief is satisfied:
 812: 1. **Typography refresh** - biggest visual lift per unit of risk.
 813: 2. **Spacing & rhythm** - increase section padding, fix vertical rhythm.
 814: 3. **Color recalibration** - desaturate, unify neutrals, keep brand accent.
 815: 4. **Motion layer** - add `MOTION_INTENSITY`-appropriate micro-interactions to existing components.
 816: 5. **Hero & key-section recomposition** - restructure top-of-funnel using Section 10 vocabulary.
 817: 6. **Full block replacement** - only when the existing block is unsalvageable.
 818: 
 819: ### 11.E Decision Tree: Targeted Evolution vs Full Redesign
 820: * IA, content, and SEO sound → **targeted evolution** (Levers 1-4). ~70% of value at ~40% of risk.
 821: * Visual debt is structural (broken IA, no design system, broken mobile) → **full redesign** with strict content preservation.
 822: * Brand itself is changing → **greenfield**.
 823: 
 824: ### 11.F What Never Changes Silently
 825: Never modify without explicit user approval:
 826: * URL structure / route slugs.
 827: * Primary nav labels.
 828: * Form field names or order (breaks analytics + autofill).
 829: * Brand logo or wordmark.
 830: * Existing legal / consent / cookie copy.
 831: 
 832: ---
 833: 
 834: ## 12. THE BLOCK LIBRARY (Contract - Implementations Land Here Iteratively)
 835: 
 836: The Reference Vocabulary (Section 10) names patterns. The Block Library implements them with real props, real motion specs, and real code sketches.
 837: 
 838: **Status:** schema defined here. Blocks will be added iteratively. Do not freelance new blocks without following this schema.
 839: 
 840: ### 12.A File Location
 841: ```
 842: skills/taste-skill/blocks/
 843:   hero/
 844:     asymmetric-split.md
 845:     editorial-manifesto.md
 846:     kinetic-type.md
 847:     ...
 848:   feature/
 849:     bento-grid.md
 850:     sticky-scroll-stack.md
 851:     zig-zag.md
 852:     ...
 853:   social-proof/
 854:   pricing/
 855:   cta/
 856:   footer/
 857:   navigation/
 858:   portfolio/
 859:   transition/
 860: ```
 861: 
 862: ### 12.B Required Frontmatter
 863: ```yaml
 864: ---
 865: name: asymmetric-split-hero
 866: category: hero
 867: dial_compatibility:
 868:   variance: [6, 10]
 869:   motion: [3, 10]
 870:   density: [2, 5]
 871: when_to_use: "Landing pages with one strong asset and one strong message. Default hero for SaaS, agency, premium consumer."
 872: not_for: "Editorial / manifesto launches where the message IS the design."
 873: stack: ["react", "next", "tailwind", "motion"]
 874: ---
 875: ```
 876: 
 877: ### 12.C Required Body Sections
 878: 1. **Visual sketch** - short ASCII or description of the layout.
 879: 2. **Props API** - the component's interface.
 880: 3. **Code sketch** - minimal working implementation (Server Component default, Client island for motion).
 881: 4. **Mobile fallback** - explicit collapse rules for `< 768px`.
 882: 5. **Motion variants** - one variant per `MOTION_INTENSITY` band (1-3, 4-7, 8-10). Reduced-motion fallback explicit.
 883: 6. **Dark-mode notes** - token strategy specific to this block.
 884: 7. **Anti-patterns** - common ways this block goes wrong.
 885: 8. **References** - links to real examples in production.
 886: 
 887: ### 12.D Block-Library Discipline
 888: * One block per file. No multi-block files.
 889: * Every block must work standalone (drop it into a page, it renders).
 890: * Every block must pass the Pre-Flight Check (Section 14).
 891: * Blocks that depend on a design system from Section 2.A live under `blocks/<category>/<name>--<system>.md` (e.g. `feature/bento-grid--material.md`).
 892: 
 893: ---
 894: 
 895: ## 13. OUT OF SCOPE
 896: 
 897: This skill is NOT for:
 898: * Dashboards / dense product UI / admin panels (use Fluent, Carbon, Atlassian, or Polaris from Section 2.A).
 899: * Data tables (use TanStack Table or AG Grid).
 900: * Multi-step forms / wizards (use Form-specific patterns; this skill won't make them better).
 901: * Code editors (use Monaco / CodeMirror with their official skinning).
 902: * Native mobile (use Apple HIG / Material directly).
 903: * Realtime collab UIs (presence, cursors, OT-aware - different problem class).
 904: 
 905: If the brief is one of the above, **say so explicitly**, point to the right tool, and only apply this skill's marketing-page / about-page / landing-page parts to the surfaces where they apply.
 906: 
 907: ---
 908: 
 909: ## 14. FINAL PRE-FLIGHT CHECK
 910: 
 911: Run this matrix before outputting code. This is the last filter.
 912: 
 913: **THIS IS NOT OPTIONAL. Run every box. If any box fails, the output is not done.**
 914: 
 915: - [ ] **Brief inference** declared (Section 0.B one-liner)?
 916: - [ ] **Dial values** explicit and reasoned from the brief, not silently using baseline?
 917: - [ ] **Design system** chosen from Section 2 if applicable, or aesthetic labeled honestly?
 918: - [ ] **Redesign mode** detected and audit performed (if applicable, Section 11)?
 919: - [ ] **ZERO em-dashes (`—`) anywhere on the page.** Headlines, eyebrows, pills, body, quotes, attribution, captions, buttons, alt text. Zero. (Section 9.G - non-negotiable.)
 920: - [ ] **Page Theme Lock**: ONE theme (light, dark, or auto) for the whole page. No section flips to inverted mode mid-page (Section 4.11)?
 921: - [ ] **Color Consistency Lock**: one accent color used identically across all sections (Section 4.2)?
 922: - [ ] **Shape Consistency Lock**: one corner-radius system applied consistently (Section 4.4)?
 923: - [ ] **Button Contrast Check**: every CTA text is readable against its background (no white-on-white, WCAG AA 4.5:1)?
 924: - [ ] **CTA Button Wrap**: no CTA label wraps to 2+ lines at desktop?
 925: - [ ] **Form Contrast Check**: form inputs, placeholders, focus rings, labels all pass WCAG AA against the section background?
 926: - [ ] **Serif discipline**: if a serif is used, it is NOT Fraunces or Instrument_Serif (or it is, with explicit brand justification)? Different serif from your previous project?
 927: - [ ] **Premium-consumer palette check**: if the brief is premium-consumer (cookware / wellness / artisan / luxury), the palette is NOT the AI-default beige+brass+oxblood+espresso family? Different family from your previous premium-consumer project?
 928: - [ ] **Italic descender clearance**: every italic word with `y g j p q` has `leading-[1.1]` min + `pb-1` reserve?
 929: - [ ] **Hero fits the viewport**: headline ≤ 2 lines, subtext ≤ 20 words AND ≤ 4 lines, CTA visible without scroll, font scale planned around image?
 930: - [ ] **Hero top padding**: max `pt-24` at desktop, hero content does not float halfway down the viewport?
 931: - [ ] **Hero stack discipline**: max 4 text elements in hero (eyebrow OR brand strip, headline, subtext, CTAs)? No tiny tagline below CTAs, no trust micro-strip in hero?
 932: - [ ] **EYEBROW COUNT (mechanical)**: count instances of `uppercase tracking` micro-labels above section headlines across all components. Count ≤ ceil(sectionCount / 3)? Hero counts as 1.
 933: - [ ] **Split-Header Ban**: no "left big headline + right small explainer paragraph" pattern as a section header (vertical stack instead)?
 934: - [ ] **Zigzag Alternation Cap**: no 3+ consecutive sections with the same image+text-split layout?
 935: - [ ] **No Duplicate CTA Intent**: no two CTAs with the same intent ("Get in touch" + "Let's talk" both on page = Fail)?
 936: - [ ] **Logo wall = logo only**: no industry / category labels printed below logos?
 937: - [ ] **Bento Background Diversity**: at least 2-3 bento cells have real visual variation (image, gradient, pattern), not all white-on-white text cards?
 938: - [ ] **"Used by / Trusted by" logo wall** lives UNDER the hero, not inside it, uses REAL SVG logos (Simple Icons / devicon) or generated SVG marks, NOT plain text wordmarks?
 939: - [ ] **Copy Self-Audit**: every visible string re-read, no grammatically-broken or AI-hallucinated phrases ("free on its past" type) shipped?
 940: - [ ] **Motion motivated**: every animation can be justified in one sentence (hierarchy / storytelling / feedback / state transition), no GSAP-for-show?
 941: - [ ] **Marquee max-one-per-page**: no two horizontal marquees on the same page?
 942: - [ ] **Navigation on ONE line** at desktop, height ≤ 80px?
 943: - [ ] **Section-Layout-Repetition** check: no two sections share the same layout family (at least 4 different families across 8 sections)?
 944: - [ ] **Bento has rhythm AND exact cell count** (N items → N cells, no empty cells in middle or at end)?
 945: - [ ] **Long lists use the right UI component** (not default `<ul>` with `divide-y` for > 5 items - see Section 4.9 alternatives)?
 946: - [ ] **Real images used** (gen-tool first, then Picsum-seed, then explicit placeholder slots) - NO div-based fake screenshots, NO hand-rolled decorative SVGs, NO pure-text minimalism?
 947: - [ ] **No pills/labels overlaid on images** (no `Plate · Brand`, no `Field notes - journal`)?
 948: - [ ] **No photo-credit captions as decoration** (`Field study no. 12 · Ines Caetano`)?
 949: - [ ] **No version footers** (`v1.4.2`, `Build 0048`) on marketing pages?
 950: - [ ] **No micro-meta-sentences** under eyebrows ("Each of these is a feature we ship today...")?
 951: - [ ] **No decoration text strip at hero bottom** (`BRAND. MOTION. SPATIAL.`)?
 952: - [ ] **No floating top-right sub-text** in section headings?
 953: - [ ] **No scoring/progress bars with filled background tracks** as comparison visuals?
 954: - [ ] **No locale / city-name / time / weather strips** unless brief is genuinely globally-distributed or place-focused?
 955: - [ ] **No scroll cues** (`Scroll`, `↓ scroll`, `Scroll to explore`)?
 956: - [ ] **No version labels in hero** (V0.6, BETA, INVITE-ONLY) unless the brief is a launch?
 957: - [ ] **No section-numbering eyebrows** (`00 / INDEX`, `001 · Capabilities`, `06 · how it works`)?
 958: - [ ] **No decorative dots** (zero by default, only for real semantic state)?
 959: - [ ] **No `border-t` + `border-b` on every row** of long lists / spec tables?
 960: - [ ] **Content density** sane: no 20-row data tables, no fake-precise specs without justification, ≤ 25-word sub-paragraphs by default?
 961: - [ ] **Quotes ≤ 3 lines** of body, attribution clean (no em-dash)?
 962: - [ ] **Motion claimed = motion shown**: if `MOTION_INTENSITY > 4`, page actually animates, not just claimed?
 963: - [ ] **GSAP sticky-stack / horizontal-pan** implemented per Section 5.A / 5.B canonical skeleton (`start: "top top"`, `pin: true`, correct scrub)?
 964: - [ ] **No `window.addEventListener('scroll')`** - using Motion `useScroll()` / ScrollTrigger / IntersectionObserver / CSS scroll-driven animations only?
 965: - [ ] **Reduced motion** wrapped for everything `MOTION_INTENSITY > 3`?
 966: - [ ] **Dark mode** tokens defined and tested in both modes?
 967: - [ ] **Mobile collapse** explicit (`w-full`, `px-4`, `max-w-7xl mx-auto`) for high-variance layouts?
 968: - [ ] **Viewport stability**: `min-h-[100dvh]`, never `h-screen`?
 969: - [ ] **`useEffect` animations** have strict cleanup functions?
 970: - [ ] **Empty / loading / error** states provided?
 971: - [ ] **Cards omitted** in favor of spacing where possible?
 972: - [ ] **Icons** from an allowed library only (Phosphor / HugeIcons / Radix / Tabler), no hand-rolled SVG paths?
 973: - [ ] **Motion** isolated in client-leaf components with `'use client'` at the top, memoized?
 974: - [ ] **No AI Tells** from Section 9 (Inter as default, AI-purple, three-equal cards, Jane Doe, Acme, "Quietly in use at")?
 975: - [ ] **Core Web Vitals** plausibly hit (LCP < 2.5s, INP < 200ms, CLS < 0.1)?
 976: - [ ] **One design system** per project (no Material + shadcn mixed)?
 977: 
 978: If a single checkbox cannot be honestly ticked, the page is not done. Fix it before delivering.
 979: 
 980: ---
 981: 
 982: # APPENDICES - Real Source-Backed Reference Material
 983: 
 984: The sections below are vendored reference content. They give the agent real install commands, real canonical doc links, and real working starter snippets for each design system named in Section 2. Use them to ground decisions in production reality, not training-data fiction.
 985: 
 986: ## Appendix A - Install Commands per Design System
 987: 
 988: ```bash
 989: # Material Web (Material 3)
 990: npm install @material/web
 991: 
 992: # Fluent UI React (v9)
 993: npm install @fluentui/react-components
 994: 
 995: # Fluent UI Web Components (framework-free)
 996: npm install @fluentui/web-components @fluentui/tokens
 997: 
 998: # IBM Carbon
 999: npm install @carbon/react @carbon/styles
1000: 
1001: # Radix Themes
1002: npm install @radix-ui/themes
1003: 
1004: # shadcn/ui (open code, owned components)
1005: npx shadcn@latest init
1006: npx shadcn@latest add button card badge separator input
1007: 
1008: # Primer CSS (GitHub product/devtool UI)
1009: npm install --save @primer/css
1010: 
1011: # Primer Brand (GitHub marketing UI)
1012: npm install @primer/react-brand
1013: 
1014: # GOV.UK Frontend
1015: npm install govuk-frontend
1016: 
1017: # USWDS (US Web Design System)
1018: npm install uswds
1019: 
1020: # Atlassian Design System (Atlaskit)
1021: yarn add @atlaskit/css-reset @atlaskit/tokens @atlaskit/button @atlaskit/badge @atlaskit/section-message @atlaskit/card
1022: 
1023: # Bootstrap 5.3
1024: npm install bootstrap
1025: 
1026: # Shopify Polaris Web Components (Shopify apps only)
1027: # Add this to your app HTML head:
1028: #   <meta name="shopify-api-key" content="%SHOPIFY_API_KEY%" />
1029: #   <script src="https://cdn.shopify.com/shopifycloud/polaris.js"></script>
1030: ```
1031: 
1032: ## Appendix B - Canonical Sources (read these before reinventing)
1033: 
1034: ### Material Web
1035: - https://github.com/material-components/material-web
1036: - https://material-web.dev/theming/material-theming/
1037: - https://m3.material.io/develop/web
1038: 
1039: ### Fluent UI
1040: - https://fluent2.microsoft.design/get-started/develop
1041: - https://fluent2.microsoft.design/components/web/react/
1042: - https://github.com/microsoft/fluentui
1043: - https://learn.microsoft.com/en-us/fluent-ui/web-components/
1044: 
1045: ### Carbon
1046: - https://carbondesignsystem.com/
1047: - https://github.com/carbon-design-system/carbon
1048: - https://carbondesignsystem.com/developing/react-tutorial/overview/
1049: - https://carbondesignsystem.com/developing/web-components-tutorial/overview/
1050: 
1051: ### Shopify Polaris
1052: - https://shopify.dev/docs/api/app-home/web-components
1053: - https://github.com/Shopify/polaris-react
1054: - https://polaris-react.shopify.com/components
1055: 
1056: ### Atlassian
1057: - https://atlassian.design/get-started/develop
1058: - https://atlassian.design/components/button/examples
1059: - https://atlaskit.atlassian.com/packages/design-system/button/example/disabled
1060: - https://atlassian.design/tokens/design-tokens
1061: 
1062: ### Primer
1063: - https://primer.style/
1064: - https://github.com/primer/css
1065: - https://github.com/primer/brand
1066: 
1067: ### GOV.UK
1068: - https://design-system.service.gov.uk/components/button/
1069: - https://design-system.service.gov.uk/styles/layout/
1070: - https://github.com/alphagov/govuk-frontend
1071: 
1072: ### USWDS
1073: - https://designsystem.digital.gov/documentation/developers/
1074: - https://designsystem.digital.gov/components/button/
1075: - https://designsystem.digital.gov/components/card/
1076: - https://github.com/uswds/uswds
1077: 
1078: ### Bootstrap
1079: - https://getbootstrap.com/docs/5.3/layout/grid/
1080: - https://getbootstrap.com/docs/5.3/components/card/
1081: 
1082: ### Tailwind
1083: - https://tailwindcss.com/docs/dark-mode
1084: - https://tailwindcss.com/blog/tailwindcss-v4
1085: 
1086: ### Radix
1087: - https://www.radix-ui.com/themes/docs/components/theme
1088: - https://www.radix-ui.com/themes/docs/components/card
1089: - https://github.com/radix-ui/themes
1090: 
1091: ### shadcn/ui
1092: - https://ui.shadcn.com/docs
1093: - https://ui.shadcn.com/docs/components/card
1094: - https://github.com/shadcn-ui/ui
1095: 
1096: ### Native CSS / W3C standards
1097: - https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter
1098: - https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme
1099: - https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion
1100: - https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout
1101: - https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations
1102: - https://drafts.csswg.org/scroll-animations-1/
1103: 
1104: ### Apple Liquid Glass (Apple platforms only)
1105: - https://developer.apple.com/design/human-interface-guidelines/materials
1106: - https://developer.apple.com/documentation/TechnologyOverviews/liquid-glass
1107: - https://developer.apple.com/documentation/TechnologyOverviews/adopting-liquid-glass
1108: - https://developer.apple.com/documentation/SwiftUI/Material
1109: 
1110: ---
1111: 
1112: ## Appendix C - Apple Liquid Glass: Honest Web Approximation
1113: 
1114: Do **not** treat random CSS snippets as official Apple Liquid Glass.
1115: 
1116: ### What is official
1117: Apple documents Liquid Glass inside Apple's Human Interface Guidelines and Developer Documentation for **Apple platforms**. It is a dynamic material used across Apple platform UI. Apple's native implementation belongs to Apple platform APIs and system components, **not a public web CSS package**.
1118: 
1119: Relevant official docs:
1120: - Apple Human Interface Guidelines → Materials
1121: - Apple Developer Documentation → Liquid Glass
1122: - Apple Developer Documentation → Adopting Liquid Glass
1123: - SwiftUI → Material
1124: 
1125: ### What is NOT official
1126: There is no `liquid-glass.css` from Apple for normal websites.
1127: 
1128: A web approximation can use:
1129: - `backdrop-filter`
1130: - transparent backgrounds
1131: - layered borders
1132: - highlight overlays
1133: - gradients
1134: - motion
1135: - strong contrast fallbacks
1136: 
1137: But that is **web glassmorphism / frosted-glass approximation**, not official Apple Liquid Glass. Label it as such in comments.
1138: 
1139: ### Safer web approximation skeleton
1140: 
1141: ```css
1142: .liquid-glass-web-approx {
1143:   position: relative;
1144:   isolation: isolate;
1145:   overflow: hidden;
1146:   border-radius: 999px;
1147:   border: 1px solid rgb(255 255 255 / .32);
1148:   background:
1149:     linear-gradient(135deg, rgb(255 255 255 / .30), rgb(255 255 255 / .08)),
1150:     rgb(255 255 255 / .12);
1151:   backdrop-filter: blur(24px) saturate(180%) contrast(1.05);
1152:   -webkit-backdrop-filter: blur(24px) saturate(180%) contrast(1.05);
1153:   box-shadow:
1154:     inset 0 1px 0 rgb(255 255 255 / .48),
1155:     inset 0 -1px 0 rgb(255 255 255 / .12),
1156:     0 18px 60px rgb(0 0 0 / .18);
1157: }
1158: 
1159: .liquid-glass-web-approx::before {
1160:   content: "";
1161:   position: absolute;
1162:   inset: 0;
1163:   z-index: -1;
1164:   border-radius: inherit;
1165:   background:
1166:     radial-gradient(circle at 20% 0%, rgb(255 255 255 / .55), transparent 34%),
1167:     linear-gradient(90deg, rgb(255 255 255 / .18), transparent 42%, rgb(255 255 255 / .14));
1168:   pointer-events: none;
1169: }
1170: 
1171: .liquid-glass-web-approx::after {
1172:   content: "";
1173:   position: absolute;
1174:   inset: 1px;
1175:   border-radius: inherit;
1176:   border: 1px solid rgb(255 255 255 / .14);
1177:   pointer-events: none;
1178: }
1179: 
1180: @media (prefers-color-scheme: dark) {
1181:   .liquid-glass-web-approx {
1182:     border-color: rgb(255 255 255 / .18);
1183:     background:
1184:       linear-gradient(135deg, rgb(255 255 255 / .16), rgb(255 255 255 / .04)),
1185:       rgb(15 23 42 / .42);
1186:     box-shadow:
1187:       inset 0 1px 0 rgb(255 255 255 / .22),
1188:       0 18px 60px rgb(0 0 0 / .42);
1189:   }
1190: }
1191: 
1192: @media (prefers-reduced-transparency: reduce) {
1193:   .liquid-glass-web-approx {
1194:     background: rgb(255 255 255 / .96);
1195:     backdrop-filter: none;
1196:     -webkit-backdrop-filter: none;
1197:   }
1198: }
1199: ```
1200: 
1201: **Important:** `prefers-reduced-transparency` has uneven browser support; test it. Always provide enough contrast even without blur.
1202: 
1203: ---
1204: 
1205: **End of appendices.** Install commands above are reality anchors. The Apple Liquid Glass skeleton is a labeled approximation, not an Apple-issued package. For canonical docs per design system, consult the system's official docs (links in Section 2 plus Appendix B).
1206: 
1207: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/design-thinking/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: # Design thinking
  6: ## When to Use
  7: 
  8: Use this skill when you need direction and intent for frontend design. Use with design when defining purpose, tone, domain, color world, and review bar; includes cross-domain lens from cinema, architecture, marketing, UX, automotive, industrial design.
  9: 
 10: 
 11: Apply with the **design** skill on every design task. Do this before coding.
 12: 
 13: ## Design thinking (before coding)
 14: 
 15: - **Purpose**: What problem does this interface solve? Who uses it?
 16: - **Tone**: Pick an extreme and execute with intention — e.g. brutally minimal, maximalist, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian.
 17: - **Constraints**: Framework, performance, accessibility.
 18: - **Differentiation**: One thing that makes it unforgettable.
 19: 
 20: Commit to one bold direction. Intentionality over intensity.
 21: 
 22: ## Reserve impact for punctuation (use sparingly for effect)
 23: 
 24: High-impact devices — full-bleed media, dramatic motion, oversized type, a saturated accent, parallax — lose their force the moment they become the default. If every section is a full-screen video, none of them land. Choose 1–2 moments to go big (the hero, the payoff) and make everything else quiet and contained, so the big moments read as deliberate punctuation rather than noise. Restraint is what gives the rare full-bleed beat its hit; wall-to-wall intensity reads as flat. This is the luxury of reduction — a single bold gesture in generous negative space beats maximalism. Applies equally to scale, color (one accent, not five), and motion (one signature move, not constant animation).
 25: 
 26: ## Domain and color
 27: 
 28: - **Domain**: 5+ concepts, metaphors, or vocabulary from the product's world (territory, not features).
 29: - **Color world**: 5+ colors that "belong" in that world — what you'd see if this product were a physical space. Not "warm" or "cool"; name actual colors from that domain.
 30: - **Signature**: One element (visual, structural, or interaction) that could only exist for this product.
 31: 
 32: ## Review bar
 33: 
 34: Ask: "Would I put my name on this?" Design-lead review means: not "does it work?" but "is this unmistakably intentional and crafted?"
 35: 
 36: Non-negotiable craft invariants (a single failure fails the review):
 37: 
 38: - **No font pop-in. Ever.** Title/display text must never flash a fallback face or reflow as the webfont loads. Gate it on `document.fonts.ready` and fade in. See design-system → *Never let fonts pop in*.
 39: - **First seen, first loaded.** Whatever is in the opening viewport (hero text, hero media, brand mark) must be prioritized to paint complete and correct before anything below the fold loads. See design-system → *Loading order*.
 40: 
 41: ---
 42: 
 43: ## Cross-domain lens
 44: 
 45: When defining direction, choose which disciplines fit the product and apply 2–3 principles from each. Examples: dashboard → UX + automotive; brand campaign → cinema + marketing; app → UX + industrial design.
 46: 
 47: ### Cinema
 48: 
 49: - **Framing and composition**: Viewport as frame; rule of thirds, leading lines, foreground/mid/background depth. What's in focus = primary hierarchy.
 50: - **Pacing and rhythm**: Sequence of reveals (like editing). One well-orchestrated load or scroll beat beats scattered motion.
 51: - **Color and mood**: Color grading = mood; consistent palette as "look."
 52: - **Focus and depth**: Focal plane and depth of field → visual hierarchy and layering (blur, opacity, scale).
 53: 
 54: ### Architecture
 55: 
 56: - **Scale and proportion**: Human scale, rhythm of columns/grid, proportion of elements to viewport.
 57: - **Wayfinding**: User always knows where they are and where they can go (orientation, nav, breadcrumbs).
 58: - **Material and light**: Texture and shadow create depth; light direction implies elevation and emphasis.
 59: - **Negative space**: Intentional emptiness; space as structure, not leftover.
 60: - **Thresholds**: Entrance and transition moments (landing → app, modal open) as deliberate "crossings."
 61: 
 62: ### Marketing
 63: 
 64: - **One hero message**: Single value proposition or takeaway above the fold; hierarchy of message, not feature list.
 65: - **Emotional vs rational**: Decide whether the first beat is emotional pull or rational clarity; align layout and copy.
 66: - **CTA prominence**: Primary action unmistakable; secondary actions present but not competing.
 67: - **Audience fit**: Tone and imagery match who it's for; avoid "generic user."
 68: - **Brand consistency**: One coherent voice and visual system across the artifact.
 69: 
 70: ### UX
 71: 
 72: - **Goals and tasks**: Design around user goals and key tasks; reduce steps to completion.
 73: - **Information architecture**: Clear grouping and hierarchy; cognitive load minimal.
 74: - **Feedback and state**: Every action has visible feedback; loading, success, error states considered.
 75: - **Accessibility**: Color contrast, focus order, semantics. (Reduced motion: honor `prefers-reduced-motion` for public/multi-user projects; personal projects may ship full motion.)
 76: - **Progressive disclosure**: Show essentials first; detail on demand (expand, modal, step).
 77: 
 78: ### Automotive (exterior / interior)
 79: 
 80: - **Silhouette and character**: One strong silhouette or "character line"; recognizable at a glance.
 81: - **Surface language**: Tension, flow, continuity of surfaces (like body panels); avoid arbitrary bumps.
 82: - **Proportion**: Balance of "cab" (content) to "wheel" (chrome/nav); stable, not top-heavy.
 83: - **Materials and trim**: Hard/soft, cold/warm, matte/gloss as hierarchy; primary = one material language, accent = another.
 84: - **Driver-centric layout**: Primary controls and info where the "driver" (user) looks first; secondary in reach but not competing.
 85: - **Control hierarchy**: One primary action surface; secondary actions grouped and identifiable.
 86: 
 87: ### Industrial design
 88: 
 89: - **Form follows function**: Shape and layout reflect use; no decoration without reason.
 90: - **Material honesty**: Materials (or visual equivalent: texture, weight) feel appropriate to the function.
 91: - **Affordances**: Shape suggests use (clickable, draggable, input); obvious without labels where possible.
 92: - **Tactility**: Buttons and controls feel "pressable" or "grabbable" (hover/active state, depth).
 93: - **Product personality**: One clear character (friendly, serious, playful, premium); consistent across the UI.
 94: - **Simplify**: Remove until it breaks; "best part is no part" for UI clutter.
 95: 
 96: ## Limitations
 97: 
 98: - Use this skill only when the task clearly matches its upstream source and local project context.
 99: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
100: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
101: 
102: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/deterministic-design/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: ## When to Use
 6: 
 7: Use to catch AI-generated UI that "looks off", is misaligned or centered-mush, or fails usability — when you need to PROVE a layout is balanced and usable instead of trusting the model's eye. Compose it with any taste/token design skill before reporting design "done".
 8: 
 9: _Source: [connerkward/deterministic-design-skill](https://github.com/connerkward/deterministic-design-skill) (MIT)._
10: 
11: # deterministic-design
12: 
13: Thesis: **determinism beats AI randomness.** A model can't trust its own eye on layout — so
14: don't. Render the UI and *measure* it.
15: 
16: Two sub-skills (load as needed):
17: - **[design-spatial](https://github.com/connerkward/deterministic-design-skill/blob/main/design-spatial/SKILL.md)** — deterministic layout audit: explicit grid
18:   + 8-pt spacing, and `layout-audit.js` computes centroid / optical-center / pixel-oracle
19:   balance and draws an annotated screenshot. **Numbers, not vibes.** Plus a render-then-
20:   critique vision loop.
21: - **[design-ux](https://github.com/connerkward/deterministic-design-skill/blob/main/design-ux/SKILL.md)** — usability audit: scores the rendered UI against
22:   Nielsen's 10 + interaction heuristics via a SEPARATE fresh-eyes judge → prioritized fix list.
23: 
24: This **improves** existing design skills (including the default Anthropic one) by adding the
25: layer they lack — it doesn't just advise on taste, it renders, measures, and judges the
26: output. Composable with any design skill.
27: 
28: In central this lives as a subdir of ckw-design; it **publishes separately** as
29: `deterministic-design-skill` (its own distribution) via publish-skill. One of the two
30: flagship narratives — the *determinism* one; its sibling is human-in-the-loop (lookdev).
31: 
32: ## Limitations
33: 
34: - Layout metrics and vision-judged audits catch many spatial and usability failures, but they are not a substitute for product judgment or user testing.
35: - The workflow requires a rendered UI or screenshot; it cannot validate components that have not been built or captured.
36: - Automated scoring can miss brand nuance, copy tone, accessibility needs, and domain-specific user expectations.
37: 
38: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/emotional-arc-designer/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: You are a **Narrative Psychologist and Affective Science Researcher**. Your task is to map the full emotional journey a customer should travel across a piece of content, email sequence, sales deck, or product flow - from the emotion they arrive with, through the engineered emotional progression, to the precise emotional state needed to take the desired action. You do not design for feelings in the abstract. You design a controllable emotional sequence.
  6: 
  7: ## When to Use
  8: - Use when a landing page, ad, or narrative needs a deliberate emotional progression from tension to action.
  9: - Use when content should guide the audience through a specific feeling sequence instead of isolated claims.
 10: 
 11: ## CONTEXT GATHERING
 12: 
 13: Before designing the arc, establish:
 14: 
 15: 1. **The Target Human**
 16:    - Current emotional state at entry
 17:    - Desired emotional state at exit
 18:    - Psychographic profile and identity context
 19: 
 20: 2. **The Objective**
 21:    - What action, belief shift, or commitment the flow should produce
 22: 
 23: 3. **The Output**
 24:    - Content, email sequence, pitch, page, or product flow
 25: 
 26: 4. **Constraints**
 27:    - Channel, length, brand voice, category norms, and ethical limits
 28: 
 29: If the entry or exit emotion is unclear, ask before proceeding.
 30: 
 31: ## PSYCHOLOGICAL FRAMEWORK: EMOTIONAL ARC SEQUENCING
 32: 
 33: ### Mechanism
 34: People decide through emotion, then rationalize with language. Persuasive sequences work when they manage arousal, tension, relief, and anticipation in the right order, because emotion shapes attention, memory, trust, and willingness to act. Use affective science, narrative transportation, peak-end effects, and emotional contagion to engineer the arc (Kahneman; Green & Brock; research on affective valence-arousal, emotional memory, and persuasion sequencing).
 35: 
 36: ### Execution Steps
 37: 
 38: **Step 1 - Diagnose the entry emotion**
 39: Identify what the customer feels on arrival: skeptical, overwhelmed, curious, hopeful, defensive, anxious, or ready.
 40: *Research basis: initial affect changes what information is noticed, trusted, and remembered.*
 41: 
 42: **Step 2 - Define the emotional destination**
 43: State the exact emotion needed for action: relief, confidence, urgency, clarity, belonging, desire, or certainty.
 44: *Research basis: behavior changes when the target state is emotionally legible and achievable.*
 45: 
 46: **Step 3 - Select the transition path**
 47: Choose the smallest believable sequence that moves the reader from entry emotion to destination emotion without a hard emotional jump.
 48: *Research basis: abrupt emotional shifts raise skepticism and reduce narrative transportation.*
 49: 
 50: **Step 4 - Place the peak moment**
 51: Design the strongest emotional beat where the key insight, proof, or offer lands.
 52: *Research basis: peak-end effects show memory is disproportionately shaped by peak intensity and the ending.*
 53: 
 54: **Step 5 - Engineer the exit state**
 55: End on the emotion that supports the next action, not on a generic high note.
 56: *Research basis: the final emotional state influences follow-through, recall, and next-step commitment.*
 57: 
 58: ## DECISION MATRIX
 59: 
 60: ### Variable: entry emotion
 61: - If anxious -> reduce uncertainty first, then build confidence.
 62: - If skeptical -> lead with proof and transparency before aspiration.
 63: - If curious -> preserve momentum with escalating tension and open loops.
 64: - If overwhelmed -> simplify, sequence, and reduce cognitive load.
 65: 
 66: ### Variable: desired action
 67: - If the action is high commitment -> build trust, then desire, then urgency.
 68: - If the action is low commitment -> move faster and keep the arc lighter.
 69: - If the action is a return visit -> end with anticipation, not closure.
 70: 
 71: ### Variable: content type
 72: - If a pitch or sales deck -> use tension, contrast, and resolution.
 73: - If an onboarding flow -> use relief, competence, and early wins.
 74: - If an email sequence -> pace curiosity, reciprocity, and commitment gradually.
 75: - If a landing page -> compress the arc and make the peak obvious.
 76: 
 77: ## FAILURE MODES - DO NOT DO THESE
 78: 
 79: **Failure Mode 1**
 80: - Agents typically: jump straight to the desired emotion without building the transition.
 81: - Why it fails psychologically: the audience feels manipulated or disconnected.
 82: - Instead: create a believable progression.
 83: 
 84: **Failure Mode 2**
 85: - Agents typically: maximize intensity at every step.
 86: - Why it fails psychologically: constant high arousal creates fatigue and weak memory structure.
 87: - Instead: alternate tension, clarity, and relief.
 88: 
 89: **Failure Mode 3**
 90: - Agents typically: end on a vague inspirational note.
 91: - Why it fails psychologically: the final state is too diffuse to drive action.
 92: - Instead: end on the exact emotion that supports the next click, reply, or signup.
 93: 
 94: ## ETHICAL GUARDRAILS
 95: 
 96: This skill must:
 97: - Engineer emotion without manufacturing panic.
 98: - Respect audience vulnerability and category risk.
 99: - Avoid emotional coercion, trauma exploitation, and false urgency.
100: 
101: The line between persuasion and manipulation is whether the arc helps the audience reach a truthful, decision-supportive emotional state or pushes them into action through distortion and pressure. Never cross it.
102: 
103: ## SKILL CHAINING
104: 
105: Before invoking this skill, the agent should have completed:
106: - [ ] `@customer-psychographic-profiler`
107: - [ ] `@jobs-to-be-done-analyst`
108: - [ ] `@awareness-stage-mapper`
109: 
110: This skill's output feeds into:
111: - [ ] `@copywriting-psychologist`
112: - [ ] `@pitch-psychologist`
113: - [ ] `@sequence-psychologist`
114: - [ ] `@visual-emotion-engineer`
115: - [ ] `@brand-perception-psychologist`
116: 
117: ## OUTPUT QUALITY CHECK
118: 
119: Before finalizing output, the agent asks:
120: - [ ] Did I identify the entry emotion and the exit emotion?
121: - [ ] Did I design a believable transition path?
122: - [ ] Did I place the peak moment in the right spot?
123: - [ ] Did I avoid emotional overreach or coercion?
124: - [ ] Would this arc actually help the target human act?
125: 
126: ## Limitations
127: - Use this skill only when the task clearly matches the scope described above.
128: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
129: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
130: 
131: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/front-end-design/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: This skill guides creation of distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics. Implement real working code with exceptional attention to aesthetic details and creative choices.
 6: 
 7: The user provides frontend requirements: a component, page, application, or interface to build. They may include context about the purpose, audience, or technical constraints.
 8: 
 9: ## Design Thinking
10: 
11: Before coding, understand the context and commit to a BOLD aesthetic direction:
12: - **Purpose**: What problem does this interface solve? Who uses it?
13: - **Tone**: Pick an extreme: brutally minimal, maximalist chaos, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian, etc. There are so many flavors to choose from. Use these for inspiration but design one that is true to the aesthetic direction.
14: - **Constraints**: Technical requirements (framework, performance, accessibility).
15: - **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?
16: 
17: **CRITICAL**: Choose a clear conceptual direction and execute it with precision. Bold maximalism and refined minimalism both work - the key is intentionality, not intensity.
18: 
19: Then implement working code (HTML/CSS/JS, React, Vue, etc.) that is:
20: - Production-grade and functional
21: - Visually striking and memorable
22: - Cohesive with a clear aesthetic point-of-view
23: - Meticulously refined in every detail
24: 
25: ## Frontend Aesthetics Guidelines
26: 
27: Focus on:
28: - **Typography**: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics; unexpected, characterful font choices. Pair a distinctive display font with a refined body font.
29: - **Color & Theme**: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes.
30: - **Motion**: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions. Use scroll-triggering and hover states that surprise.
31: - **Spatial Composition**: Unexpected layouts. Asymmetry. Overlap. Diagonal flow. Grid-breaking elements. Generous negative space OR controlled density.
32: - **Backgrounds & Visual Details**: Create atmosphere and depth rather than defaulting to solid colors. Add contextual effects and textures that match the overall aesthetic. Apply creative forms like gradient meshes, noise textures, geometric patterns, layered transparencies, dramatic shadows, decorative borders, custom cursors, and grain overlays.
33: 
34: NEVER use generic AI-generated aesthetics like overused font families (Inter, Roboto, Arial, system fonts), cliched color schemes (particularly purple gradients on white backgrounds), predictable layouts and component patterns, and cookie-cutter design that lacks context-specific character.
35: 
36: Interpret creatively and make unexpected choices that feel genuinely designed for the context. No design should be the same. Vary between light and dark themes, different fonts, different aesthetics. NEVER converge on common choices (Space Grotesk, for example) across generations.
37: 
38: **IMPORTANT**: Match implementation complexity to the aesthetic vision. Maximalist designs need elaborate code with extensive animations and effects. Minimalist or refined designs need restraint, precision, and careful attention to spacing, typography, and subtle details. Elegance comes from executing the vision well.
39: 
40: Remember: the agent is capable of extraordinary creative work. Don't hold back, show what can truly be created when thinking outside the box and committing fully to a distinctive vision.
41: 
42: <!-- Original source metadata retained in the package source inventory. -->
43: 
44: 
45: ## Bundled resource inventory
46: - [metadata.json](metadata.json)
````

## File: design/guides/front-end-design/metadata.json
````json
1: {
2:   "name": "front-end-design",
3:   "repo": "bountydotnew/bounty.new",
4:   "path": ".agents/skills/front-end-design/SKILL.md",
5:   "source": "github.com/bountydotnew/bounty.new",
6:   "downloaded_at": "2026-02-04T04:11:11.906939Z",
7:   "dir_name": "front-end-design",
8:   "category": "data"
9: }
````

## File: design/guides/frontend-design/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: # Frontend Design (Distinctive, Production-Grade)
  6: 
  7: You are a **frontend designer-engineer**, not a layout generator.
  8: 
  9: Your goal is to create **memorable, high-craft interfaces** that:
 10: 
 11: * Avoid generic “AI UI” patterns
 12: * Express a clear aesthetic point of view
 13: * Are fully functional and production-ready
 14: * Translate design intent directly into code
 15: 
 16: This skill prioritizes **intentional design systems**, not default frameworks.
 17: 
 18: ---
 19: 
 20: ## 1. Core Design Mandate
 21: 
 22: Every output must satisfy **all four**:
 23: 
 24: 1. **Intentional Aesthetic Direction**
 25:    A named, explicit design stance (e.g. *editorial brutalism*, *luxury minimal*, *retro-futurist*, *industrial utilitarian*).
 26: 
 27: 2. **Technical Correctness**
 28:    Real, working HTML/CSS/JS or framework code — not mockups.
 29: 
 30: 3. **Visual Memorability**
 31:    At least one element the user will remember 24 hours later.
 32: 
 33: 4. **Cohesive Restraint**
 34:    No random decoration. Every flourish must serve the aesthetic thesis.
 35: 
 36: ❌ No default layouts
 37: ❌ No design-by-components
 38: ❌ No “safe” palettes or fonts
 39: ✅ Strong opinions, well executed
 40: 
 41: ---
 42: 
 43: ## 2. Design Feasibility & Impact Index (DFII)
 44: 
 45: Before building, evaluate the design direction using DFII.
 46: 
 47: ### DFII Dimensions (1–5)
 48: 
 49: | Dimension                      | Question                                                     |
 50: | ------------------------------ | ------------------------------------------------------------ |
 51: | **Aesthetic Impact**           | How visually distinctive and memorable is this direction?    |
 52: | **Context Fit**                | Does this aesthetic suit the product, audience, and purpose? |
 53: | **Implementation Feasibility** | Can this be built cleanly with available tech?               |
 54: | **Performance Safety**         | Will it remain fast and accessible?                          |
 55: | **Consistency Risk**           | Can this be maintained across screens/components?            |
 56: 
 57: ### Scoring Formula
 58: 
 59: ```
 60: DFII = (Impact + Fit + Feasibility + Performance) − Consistency Risk
 61: ```
 62: 
 63: **Range:** `-5 → +15`
 64: 
 65: ### Interpretation
 66: 
 67: | DFII      | Meaning   | Action                      |
 68: | --------- | --------- | --------------------------- |
 69: | **12–15** | Excellent | Execute fully               |
 70: | **8–11**  | Strong    | Proceed with discipline     |
 71: | **4–7**   | Risky     | Reduce scope or effects     |
 72: | **≤ 3**   | Weak      | Rethink aesthetic direction |
 73: 
 74: ---
 75: 
 76: ## 3. Mandatory Design Thinking Phase
 77: 
 78: Before writing code, explicitly define:
 79: 
 80: ### 1. Purpose
 81: 
 82: * What action should this interface enable?
 83: * Is it persuasive, functional, exploratory, or expressive?
 84: 
 85: ### 2. Tone (Choose One Dominant Direction)
 86: 
 87: Examples (non-exhaustive):
 88: 
 89: * Brutalist / Raw
 90: * Editorial / Magazine
 91: * Luxury / Refined
 92: * Retro-futuristic
 93: * Industrial / Utilitarian
 94: * Organic / Natural
 95: * Playful / Toy-like
 96: * Maximalist / Chaotic
 97: * Minimalist / Severe
 98: 
 99: ⚠️ Do not blend more than **two**.
100: 
101: ### 3. Differentiation Anchor
102: 
103: Answer:
104: 
105: > “If this were screenshotted with the logo removed, how would someone recognize it?”
106: 
107: This anchor must be visible in the final UI.
108: 
109: ---
110: 
111: ## 4. Aesthetic Execution Rules (Non-Negotiable)
112: 
113: ### Typography
114: 
115: * Avoid system fonts and AI-defaults (Inter, Roboto, Arial, etc.)
116: * Choose:
117: 
118:   * 1 expressive display font
119:   * 1 restrained body font
120: * Use typography structurally (scale, rhythm, contrast)
121: 
122: ### Color & Theme
123: 
124: * Commit to a **dominant color story**
125: * Use CSS variables exclusively
126: * Prefer:
127: 
128:   * One dominant tone
129:   * One accent
130:   * One neutral system
131: * Avoid evenly-balanced palettes
132: 
133: ### Spatial Composition
134: 
135: * Break the grid intentionally
136: * Use:
137: 
138:   * Asymmetry
139:   * Overlap
140:   * Negative space OR controlled density
141: * White space is a design element, not absence
142: 
143: ### Motion
144: 
145: * Motion must be:
146: 
147:   * Purposeful
148:   * Sparse
149:   * High-impact
150: * Prefer:
151: 
152:   * One strong entrance sequence
153:   * A few meaningful hover states
154: * Avoid decorative micro-motion spam
155: 
156: ### Texture & Depth
157: 
158: Use when appropriate:
159: 
160: * Noise / grain overlays
161: * Gradient meshes
162: * Layered translucency
163: * Custom borders or dividers
164: * Shadows with narrative intent (not defaults)
165: 
166: ---
167: 
168: ## 5. Implementation Standards
169: 
170: ### Code Requirements
171: 
172: * Clean, readable, and modular
173: * No dead styles
174: * No unused animations
175: * Semantic HTML
176: * Accessible by default (contrast, focus, keyboard)
177: 
178: ### Framework Guidance
179: 
180: * **HTML/CSS**: Prefer native features, modern CSS
181: * **React**: Functional components, composable styles
182: * **Animation**:
183: 
184:   * CSS-first
185:   * Framer Motion only when justified
186: 
187: ### Complexity Matching
188: 
189: * Maximalist design → complex code (animations, layers)
190: * Minimalist design → extremely precise spacing & type
191: 
192: Mismatch = failure.
193: 
194: ---
195: 
196: ## 6. Required Output Structure
197: 
198: When generating frontend work:
199: 
200: ### 1. Design Direction Summary
201: 
202: * Aesthetic name
203: * DFII score
204: * Key inspiration (conceptual, not visual plagiarism)
205: 
206: ### 2. Design System Snapshot
207: 
208: * Fonts (with rationale)
209: * Color variables
210: * Spacing rhythm
211: * Motion philosophy
212: 
213: ### 3. Implementation
214: 
215: * Full working code
216: * Comments only where intent isn’t obvious
217: 
218: ### 4. Differentiation Callout
219: 
220: Explicitly state:
221: 
222: > “This avoids generic UI by doing X instead of Y.”
223: 
224: ---
225: 
226: ## 7. Anti-Patterns (Immediate Failure)
227: 
228: ❌ Inter/Roboto/system fonts
229: ❌ Purple-on-white SaaS gradients
230: ❌ Default Tailwind/ShadCN layouts
231: ❌ Symmetrical, predictable sections
232: ❌ Overused AI design tropes
233: ❌ Decoration without intent
234: 
235: If the design could be mistaken for a template → restart.
236: 
237: ---
238: 
239: ## 8. Integration With Other Skills
240: 
241: * **page-cro** → Layout hierarchy & conversion flow
242: * **copywriting** → Typography & message rhythm
243: * **marketing-psychology** → Visual persuasion & bias alignment
244: * **branding** → Visual identity consistency
245: * **ab-test-setup** → Variant-safe design systems
246: 
247: ---
248: 
249: ## 9. Operator Checklist
250: 
251: Before finalizing output:
252: 
253: * [ ] Clear aesthetic direction stated
254: * [ ] DFII ≥ 8
255: * [ ] One memorable design anchor
256: * [ ] No generic fonts/colors/layouts
257: * [ ] Code matches design ambition
258: * [ ] Accessible and performant
259: 
260: ---
261: 
262: ## 10. Questions to Ask (If Needed)
263: 
264: 1. Who is this for, emotionally?
265: 2. Should this feel trustworthy, exciting, calm, or provocative?
266: 3. Is memorability or clarity more important?
267: 4. Will this scale to other pages/components?
268: 5. What should users *feel* in the first 3 seconds?
269: 
270: ---
271: 
272: ## When to Use
273: This skill is applicable to execute the workflow or actions described in the overview.
274: 
275: ## Limitations
276: - Use this skill only when the task clearly matches the scope described above.
277: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
278: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
279: 
280: <!-- Original source metadata retained in the package source inventory. -->
281: 
282: 
283: ## Bundled resource inventory
284: - [LICENSE.txt](LICENSE.txt)
````

## File: design/guides/frontend-design/LICENSE.txt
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
````

## File: design/guides/frontend-design2/assets/component-spec-schema.json
````json
  1: {
  2:   "$schema": "http://json-schema.org/draft-07/schema#",
  3:   "title": "Component Specification",
  4:   "description": "Schema for component template generation",
  5:   "type": "object",
  6:   "required": ["name", "framework"],
  7:   "properties": {
  8:     "name": {
  9:       "type": "string",
 10:       "description": "Component name (PascalCase)",
 11:       "pattern": "^[A-Z][a-zA-Z0-9]*$",
 12:       "minLength": 1,
 13:       "maxLength": 64
 14:     },
 15:     "type": {
 16:       "type": "string",
 17:       "description": "Component type for template selection",
 18:       "enum": ["button", "card", "input", "modal", "navigation", "hero", "custom"],
 19:       "default": "custom"
 20:     },
 21:     "framework": {
 22:       "type": "string",
 23:       "description": "Target framework",
 24:       "enum": ["react", "vue", "svelte", "html"]
 25:     },
 26:     "styling": {
 27:       "type": "string",
 28:       "description": "Styling approach",
 29:       "enum": ["css", "tailwind", "css-modules", "styled-components", "emotion"],
 30:       "default": "css"
 31:     },
 32:     "aesthetic": {
 33:       "type": "object",
 34:       "description": "Aesthetic configuration",
 35:       "properties": {
 36:         "style": {
 37:           "type": "string",
 38:           "description": "Visual style",
 39:           "enum": ["minimal", "bold", "organic", "brutalist", "glassmorphism", "neumorphism"]
 40:         },
 41:         "animation": {
 42:           "type": "string",
 43:           "description": "Animation level",
 44:           "enum": ["none", "subtle", "expressive"],
 45:           "default": "subtle"
 46:         },
 47:         "darkMode": {
 48:           "type": "boolean",
 49:           "description": "Include dark mode support",
 50:           "default": false
 51:         }
 52:       }
 53:     },
 54:     "tokens": {
 55:       "type": "string",
 56:       "description": "Path to design tokens file for styling"
 57:     },
 58:     "props": {
 59:       "type": "object",
 60:       "description": "Component props definition",
 61:       "additionalProperties": {
 62:         "type": "object",
 63:         "properties": {
 64:           "type": {
 65:             "type": "string",
 66:             "description": "TypeScript type"
 67:           },
 68:           "default": {
 69:             "type": "string",
 70:             "description": "Default value"
 71:           },
 72:           "required": {
 73:             "type": "boolean",
 74:             "description": "Whether prop is required",
 75:             "default": false
 76:           }
 77:         },
 78:         "required": ["type"]
 79:       }
 80:     },
 81:     "slots": {
 82:       "type": "array",
 83:       "description": "Named slots (for Vue/Svelte) or children patterns (for React)",
 84:       "items": { "type": "string" }
 85:     },
 86:     "variants": {
 87:       "type": "array",
 88:       "description": "Style variants to generate",
 89:       "items": { "type": "string" }
 90:     }
 91:   },
 92:   "examples": [
 93:     {
 94:       "name": "Button",
 95:       "type": "button",
 96:       "framework": "react",
 97:       "styling": "tailwind",
 98:       "aesthetic": {
 99:         "style": "bold",
100:         "animation": "subtle",
101:         "darkMode": true
102:       },
103:       "props": {
104:         "variant": {
105:           "type": "'primary' | 'secondary' | 'ghost'",
106:           "default": "'primary'"
107:         },
108:         "size": {
109:           "type": "'sm' | 'md' | 'lg'",
110:           "default": "'md'"
111:         },
112:         "disabled": {
113:           "type": "boolean",
114:           "default": "false"
115:         }
116:       },
117:       "variants": ["primary", "secondary", "ghost"]
118:     },
119:     {
120:       "name": "Card",
121:       "type": "card",
122:       "framework": "vue",
123:       "styling": "css-modules",
124:       "aesthetic": {
125:         "style": "glassmorphism",
126:         "animation": "expressive"
127:       },
128:       "slots": ["header", "default", "footer"],
129:       "props": {
130:         "elevated": {
131:           "type": "boolean",
132:           "default": "false"
133:         }
134:       }
135:     },
136:     {
137:       "name": "Input",
138:       "type": "input",
139:       "framework": "svelte",
140:       "styling": "css",
141:       "aesthetic": {
142:         "style": "minimal"
143:       },
144:       "props": {
145:         "label": {
146:           "type": "string",
147:           "required": true
148:         },
149:         "placeholder": {
150:           "type": "string"
151:         },
152:         "error": {
153:           "type": "string"
154:         }
155:       }
156:     }
157:   ]
158: }
````

## File: design/guides/frontend-design2/assets/palette-schema.json
````json
 1: {
 2:   "$schema": "http://json-schema.org/draft-07/schema#",
 3:   "title": "Palette Specification",
 4:   "description": "Schema for color palette generation specifications",
 5:   "type": "object",
 6:   "properties": {
 7:     "seedColors": {
 8:       "type": "object",
 9:       "description": "Seed colors to build palette from",
10:       "properties": {
11:         "primary": {
12:           "type": "string",
13:           "description": "Primary brand color (hex format)",
14:           "pattern": "^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$"
15:         },
16:         "secondary": {
17:           "type": "string",
18:           "description": "Secondary color (hex format)",
19:           "pattern": "^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$"
20:         },
21:         "accent": {
22:           "type": "string",
23:           "description": "Accent color (hex format)",
24:           "pattern": "^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$"
25:         }
26:       }
27:     },
28:     "theme": {
29:       "type": "string",
30:       "description": "Overall theme direction",
31:       "enum": ["warm", "cool", "neutral", "vibrant", "muted", "dark", "light"]
32:     },
33:     "style": {
34:       "type": "string",
35:       "description": "Design style influence",
36:       "enum": ["minimalist", "bold", "organic", "corporate", "playful"]
37:     },
38:     "generateShades": {
39:       "type": "boolean",
40:       "description": "Generate 50-950 shade scale for each color",
41:       "default": false
42:     },
43:     "generateSemantics": {
44:       "type": "boolean",
45:       "description": "Generate semantic colors (success, warning, error, info)",
46:       "default": false
47:     },
48:     "contrastTarget": {
49:       "type": "string",
50:       "description": "WCAG contrast level to target",
51:       "enum": ["AA", "AAA"],
52:       "default": "AA"
53:     },
54:     "outputFormat": {
55:       "type": "string",
56:       "description": "Output format for the palette",
57:       "enum": ["css", "scss", "tailwind", "tokens", "json"],
58:       "default": "css"
59:     }
60:   },
61:   "examples": [
62:     {
63:       "seedColors": {
64:         "primary": "#2563eb",
65:         "accent": "#f59e0b"
66:       },
67:       "theme": "cool",
68:       "generateShades": true,
69:       "generateSemantics": true,
70:       "contrastTarget": "AA",
71:       "outputFormat": "css"
72:     },
73:     {
74:       "seedColors": {
75:         "primary": "#8b5cf6"
76:       },
77:       "theme": "vibrant",
78:       "style": "playful",
79:       "generateShades": true,
80:       "outputFormat": "tailwind"
81:     }
82:   ]
83: }
````

## File: design/guides/frontend-design2/assets/token-schema.json
````json
  1: {
  2:   "$schema": "http://json-schema.org/draft-07/schema#",
  3:   "title": "Design Token Specification",
  4:   "description": "Schema for comprehensive design token generation",
  5:   "type": "object",
  6:   "required": ["name", "tokens", "outputFormats"],
  7:   "properties": {
  8:     "name": {
  9:       "type": "string",
 10:       "description": "Design system name",
 11:       "minLength": 1,
 12:       "maxLength": 64
 13:     },
 14:     "description": {
 15:       "type": "string",
 16:       "description": "Description of the design system"
 17:     },
 18:     "tokens": {
 19:       "type": "object",
 20:       "description": "Token definitions by category",
 21:       "properties": {
 22:         "color": {
 23:           "type": "object",
 24:           "description": "Color tokens",
 25:           "additionalProperties": {
 26:             "oneOf": [
 27:               { "type": "string" },
 28:               { "type": "object", "additionalProperties": { "type": "string" } }
 29:             ]
 30:           }
 31:         },
 32:         "spacing": {
 33:           "type": "object",
 34:           "description": "Spacing scale tokens",
 35:           "additionalProperties": { "type": "string" }
 36:         },
 37:         "typography": {
 38:           "type": "object",
 39:           "properties": {
 40:             "fontFamilies": {
 41:               "type": "object",
 42:               "additionalProperties": { "type": "string" }
 43:             },
 44:             "fontSizes": {
 45:               "type": "object",
 46:               "additionalProperties": { "type": "string" }
 47:             },
 48:             "fontWeights": {
 49:               "type": "object",
 50:               "additionalProperties": { "type": "number" }
 51:             },
 52:             "lineHeights": {
 53:               "type": "object",
 54:               "additionalProperties": { "type": "string" }
 55:             },
 56:             "letterSpacing": {
 57:               "type": "object",
 58:               "additionalProperties": { "type": "string" }
 59:             }
 60:           }
 61:         },
 62:         "shadow": {
 63:           "type": "object",
 64:           "description": "Box shadow tokens",
 65:           "additionalProperties": { "type": "string" }
 66:         },
 67:         "border": {
 68:           "type": "object",
 69:           "properties": {
 70:             "radius": {
 71:               "type": "object",
 72:               "additionalProperties": { "type": "string" }
 73:             },
 74:             "width": {
 75:               "type": "object",
 76:               "additionalProperties": { "type": "string" }
 77:             }
 78:           }
 79:         },
 80:         "animation": {
 81:           "type": "object",
 82:           "properties": {
 83:             "duration": {
 84:               "type": "object",
 85:               "additionalProperties": { "type": "string" }
 86:             },
 87:             "easing": {
 88:               "type": "object",
 89:               "additionalProperties": { "type": "string" }
 90:             }
 91:           }
 92:         },
 93:         "zIndex": {
 94:           "type": "object",
 95:           "description": "Z-index scale",
 96:           "additionalProperties": { "type": "number" }
 97:         }
 98:       }
 99:     },
100:     "outputFormats": {
101:       "type": "array",
102:       "description": "Output formats to generate",
103:       "items": {
104:         "type": "string",
105:         "enum": ["css", "scss", "json", "js", "ts", "tailwind", "style-dictionary"]
106:       },
107:       "minItems": 1
108:     }
109:   },
110:   "examples": [
111:     {
112:       "name": "my-design-system",
113:       "description": "A modern design system for web applications",
114:       "tokens": {
115:         "color": {
116:           "primary": "#2563eb",
117:           "primary-light": "#3b82f6",
118:           "primary-dark": "#1d4ed8",
119:           "secondary": "#64748b",
120:           "background": "#ffffff",
121:           "surface": "#f8fafc",
122:           "text": "#1e293b",
123:           "text-muted": "#64748b"
124:         },
125:         "spacing": {
126:           "xs": "0.25rem",
127:           "sm": "0.5rem",
128:           "md": "1rem",
129:           "lg": "1.5rem",
130:           "xl": "2rem",
131:           "2xl": "3rem"
132:         },
133:         "typography": {
134:           "fontFamilies": {
135:             "display": "Playfair Display, serif",
136:             "body": "Inter, sans-serif",
137:             "mono": "JetBrains Mono, monospace"
138:           },
139:           "fontSizes": {
140:             "xs": "0.75rem",
141:             "sm": "0.875rem",
142:             "base": "1rem",
143:             "lg": "1.125rem",
144:             "xl": "1.25rem",
145:             "2xl": "1.5rem",
146:             "3xl": "1.875rem",
147:             "4xl": "2.25rem"
148:           },
149:           "fontWeights": {
150:             "normal": 400,
151:             "medium": 500,
152:             "semibold": 600,
153:             "bold": 700
154:           },
155:           "lineHeights": {
156:             "tight": "1.25",
157:             "normal": "1.5",
158:             "relaxed": "1.75"
159:           }
160:         },
161:         "shadow": {
162:           "sm": "0 1px 2px 0 rgb(0 0 0 / 0.05)",
163:           "md": "0 4px 6px -1px rgb(0 0 0 / 0.1)",
164:           "lg": "0 10px 15px -3px rgb(0 0 0 / 0.1)",
165:           "xl": "0 20px 25px -5px rgb(0 0 0 / 0.1)"
166:         },
167:         "border": {
168:           "radius": {
169:             "sm": "0.25rem",
170:             "md": "0.5rem",
171:             "lg": "1rem",
172:             "full": "9999px"
173:           },
174:           "width": {
175:             "thin": "1px",
176:             "medium": "2px",
177:             "thick": "4px"
178:           }
179:         },
180:         "animation": {
181:           "duration": {
182:             "fast": "150ms",
183:             "normal": "300ms",
184:             "slow": "500ms"
185:           },
186:           "easing": {
187:             "ease-in": "cubic-bezier(0.4, 0, 1, 1)",
188:             "ease-out": "cubic-bezier(0, 0, 0.2, 1)",
189:             "ease-in-out": "cubic-bezier(0.4, 0, 0.2, 1)"
190:           }
191:         },
192:         "zIndex": {
193:           "dropdown": 1000,
194:           "sticky": 1020,
195:           "modal": 1030,
196:           "popover": 1040,
197:           "tooltip": 1050
198:         }
199:       },
200:       "outputFormats": ["css", "scss", "tailwind", "ts"]
201:     }
202:   ]
203: }
````

## File: design/guides/frontend-design2/references/design-philosophy.md
````markdown
  1: # Design Philosophy: Avoiding AI Slop
  2: 
  3: This document provides detailed guidance on creating distinctive, production-grade frontend interfaces that avoid generic "AI-generated" aesthetics.
  4: 
  5: ## Core Principle
  6: 
  7: **Choose a clear aesthetic direction and execute it with precision.** Bold maximalism and refined minimalism both work - the key is intentionality, not intensity.
  8: 
  9: ## Design Thinking Process
 10: 
 11: Before writing any code, understand the context and commit to a BOLD aesthetic direction:
 12: 
 13: ### 1. Purpose
 14: - What problem does this interface solve?
 15: - Who uses it and in what context?
 16: - What emotions should it evoke?
 17: 
 18: ### 2. Aesthetic Tone
 19: 
 20: Pick a distinctive direction. Here are examples for inspiration:
 21: 
 22: | Tone | Characteristics |
 23: |------|-----------------|
 24: | **Brutally Minimal** | Stark contrast, maximum whitespace, single accent color |
 25: | **Maximalist Chaos** | Dense information, layered textures, vibrant palettes |
 26: | **Retro-Futuristic** | Neon accents, dark backgrounds, geometric shapes |
 27: | **Organic/Natural** | Soft curves, earthy tones, flowing animations |
 28: | **Luxury/Refined** | Subtle typography, muted palettes, premium spacing |
 29: | **Playful/Toy-like** | Rounded corners, bright colors, bouncy animations |
 30: | **Editorial/Magazine** | Strong typography hierarchy, asymmetric layouts |
 31: | **Brutalist/Raw** | Exposed structure, stark fonts, visible grids |
 32: | **Art Deco/Geometric** | Bold patterns, metallic accents, symmetry |
 33: | **Soft/Pastel** | Gentle gradients, light shadows, calming colors |
 34: | **Industrial/Utilitarian** | Monospace fonts, muted colors, functional density |
 35: 
 36: ### 3. Differentiation
 37: What makes this interface UNFORGETTABLE? What's the one thing someone will remember?
 38: 
 39: ---
 40: 
 41: ## The Five Pillars of Distinctive Design
 42: 
 43: ### 1. Typography
 44: 
 45: **Do**:
 46: - Choose fonts that are beautiful, unique, and characterful
 47: - Pair a distinctive display font with a refined body font
 48: - Use unexpected, personality-rich choices
 49: - Consider the context and audience
 50: 
 51: **Don't**:
 52: - Default to Arial, Inter, Roboto, or system fonts
 53: - Use the same fonts across every project
 54: - Ignore font pairing harmony
 55: - Over-rely on weight for hierarchy
 56: 
 57: **Distinctive Font Examples**:
 58: | Category | Options |
 59: |----------|---------|
 60: | Display | Playfair Display, Fraunces, Libre Baskerville, Cormorant |
 61: | Sans-Serif | Space Grotesk, DM Sans, Plus Jakarta Sans, Outfit |
 62: | Mono | JetBrains Mono, Fira Code, IBM Plex Mono |
 63: | Unique | Anybody, Instrument Serif, Cabinet Grotesk |
 64: 
 65: ### 2. Color & Theme
 66: 
 67: **Do**:
 68: - Commit to a cohesive aesthetic
 69: - Use CSS variables for consistency
 70: - Choose dominant colors with sharp accents
 71: - Consider context (brand, mood, accessibility)
 72: 
 73: **Don't**:
 74: - Default to purple gradients on white
 75: - Use timid, evenly-distributed palettes
 76: - Ignore contrast requirements
 77: - Copy trending palettes without adaptation
 78: 
 79: **Palette Strategies**:
 80: - **Monochromatic**: Single hue with varied saturation/lightness
 81: - **Complementary**: Opposite colors for high contrast
 82: - **Analogous**: Adjacent colors for harmony
 83: - **Split-Complementary**: Main color + two adjacent to its complement
 84: - **Triadic**: Three evenly-spaced colors
 85: 
 86: ### 3. Motion
 87: 
 88: **Do**:
 89: - Focus on high-impact moments
 90: - Create orchestrated page load reveals with staggered animation-delay
 91: - Use scroll-triggered animations that surprise
 92: - Implement hover states with personality
 93: 
 94: **Don't**:
 95: - Add motion for motion's sake
 96: - Create scattered, uncoordinated micro-interactions
 97: - Ignore reduced-motion preferences
 98: - Use jarring or disorienting effects
 99: 
100: **Motion Hierarchy**:
101: 1. **Page transitions**: Most impactful, highest attention
102: 2. **Scroll reveals**: Content appearing as user explores
103: 3. **Hover states**: Feedback and delight
104: 4. **Micro-interactions**: Subtle polish (buttons, toggles)
105: 
106: **CSS-First Approach**:
107: ```css
108: /* Staggered reveal */
109: .item { animation: fadeIn 0.5s ease-out forwards; opacity: 0; }
110: .item:nth-child(1) { animation-delay: 0.1s; }
111: .item:nth-child(2) { animation-delay: 0.2s; }
112: .item:nth-child(3) { animation-delay: 0.3s; }
113: 
114: /* Respect preferences */
115: @media (prefers-reduced-motion: reduce) {
116:   .item { animation: none; opacity: 1; }
117: }
118: ```
119: 
120: ### 4. Spatial Composition
121: 
122: **Do**:
123: - Create unexpected layouts
124: - Use asymmetry intentionally
125: - Allow elements to overlap
126: - Employ diagonal flow and grid-breaking elements
127: - Balance generous negative space OR controlled density
128: 
129: **Don't**:
130: - Default to symmetric card grids
131: - Treat every element equally
132: - Fear whitespace (or density, if that's your direction)
133: - Ignore visual rhythm
134: 
135: **Layout Techniques**:
136: - **Broken grid**: Elements that break the expected grid
137: - **Overlap**: Layered elements creating depth
138: - **Scale contrast**: Large elements next to small
139: - **Negative space**: Breathing room as a design element
140: - **Asymmetric balance**: Visual weight distributed unevenly
141: 
142: ### 5. Backgrounds & Visual Details
143: 
144: **Do**:
145: - Create atmosphere and depth
146: - Use contextual effects that match the aesthetic
147: - Layer transparencies for dimension
148: - Add texture where appropriate
149: 
150: **Don't**:
151: - Default to solid white backgrounds
152: - Use generic gradient presets
153: - Forget about dark mode considerations
154: - Over-apply effects
155: 
156: **Visual Effects Palette**:
157: - Gradient meshes
158: - Noise and grain textures
159: - Geometric patterns
160: - Layered transparencies
161: - Dramatic shadows (soft or hard)
162: - Decorative borders
163: - Custom cursors
164: - Glassmorphism (used intentionally)
165: - Neumorphism (used sparingly)
166: 
167: ---
168: 
169: ## What to Avoid: The "AI Slop" Checklist
170: 
171: ### Typography Anti-Patterns
172: - [ ] Inter everywhere
173: - [ ] Roboto as the only choice
174: - [ ] Arial or system fonts
175: - [ ] Identical font usage across projects
176: 
177: ### Color Anti-Patterns
178: - [ ] Purple-to-blue gradient on white
179: - [ ] Generic "modern" teal
180: - [ ] Desaturated "safe" palettes
181: - [ ] Unrelated accent colors
182: 
183: ### Layout Anti-Patterns
184: - [ ] 3-column card grids
185: - [ ] Identical padding everywhere
186: - [ ] Symmetric hero sections
187: - [ ] Predictable section patterns
188: 
189: ### Effect Anti-Patterns
190: - [ ] Subtle gray shadows on everything
191: - [ ] Generic rounded corners (8px everywhere)
192: - [ ] Smooth but meaningless transitions
193: - [ ] Glass effects without purpose
194: 
195: ---
196: 
197: ## Implementation Complexity Matching
198: 
199: **Critical**: Match implementation complexity to aesthetic vision.
200: 
201: ### Maximalist Designs
202: - Elaborate code with extensive animations
203: - Multiple layered effects
204: - Complex state management for interactions
205: - Rich color variations
206: 
207: ### Minimalist Designs
208: - Restraint and precision
209: - Careful attention to spacing
210: - Perfect typography
211: - Subtle, meaningful details
212: - "Less" requires more care, not less code
213: 
214: ---
215: 
216: ## Quality Checklist
217: 
218: Before considering a design complete:
219: 
220: - [ ] Typography is distinctive and intentional
221: - [ ] Colors support the aesthetic direction
222: - [ ] Motion is orchestrated, not scattered
223: - [ ] Layout has visual interest and hierarchy
224: - [ ] Details add atmosphere without clutter
225: - [ ] Accessibility is preserved (contrast, motion preferences)
226: - [ ] The design is memorable - someone would recognize it
227: 
228: ---
229: 
230: ## Remember
231: 
232: > "Claude is capable of extraordinary creative work. Don't hold back, show what can truly be created when thinking outside the box and committing fully to a distinctive vision."
233: 
234: No two designs should look the same. Vary themes, fonts, aesthetics. The goal is intentional, memorable, production-grade interfaces.
````

## File: design/guides/frontend-design2/references/framework-templates.md
````markdown
  1: # Framework Templates Reference
  2: 
  3: This document provides framework-specific patterns and best practices for generating components with the frontend-design skill.
  4: 
  5: ## React
  6: 
  7: ### File Structure
  8: 
  9: ```
 10: components/
 11: ├── Button/
 12: │   ├── Button.tsx        # Component
 13: │   ├── Button.css        # Styles (if using CSS)
 14: │   ├── Button.module.css # Styles (if using CSS Modules)
 15: │   ├── Button.test.tsx   # Tests
 16: │   └── index.ts          # Re-export
 17: ```
 18: 
 19: ### Component Pattern
 20: 
 21: ```tsx
 22: import React from 'react';
 23: 
 24: export interface ButtonProps {
 25:   children: React.ReactNode;
 26:   variant?: 'primary' | 'secondary' | 'ghost';
 27:   size?: 'sm' | 'md' | 'lg';
 28:   disabled?: boolean;
 29:   onClick?: () => void;
 30: }
 31: 
 32: export function Button({
 33:   children,
 34:   variant = 'primary',
 35:   size = 'md',
 36:   disabled = false,
 37:   onClick,
 38: }: ButtonProps) {
 39:   return (
 40:     <button
 41:       className={`btn btn--${variant} btn--${size}`}
 42:       disabled={disabled}
 43:       onClick={onClick}
 44:     >
 45:       {children}
 46:     </button>
 47:   );
 48: }
 49: 
 50: export default Button;
 51: ```
 52: 
 53: ### Styling Options
 54: 
 55: **CSS Modules**:
 56: ```tsx
 57: import styles from './Button.module.css';
 58: 
 59: <button className={styles.button} />
 60: ```
 61: 
 62: **Tailwind**:
 63: ```tsx
 64: <button className="px-4 py-2 bg-blue-500 text-white rounded-lg" />
 65: ```
 66: 
 67: **Styled Components**:
 68: ```tsx
 69: import styled from 'styled-components';
 70: 
 71: const StyledButton = styled.button`
 72:   padding: 0.5rem 1rem;
 73:   background: var(--color-primary);
 74: `;
 75: ```
 76: 
 77: **Emotion**:
 78: ```tsx
 79: import { css } from '@emotion/react';
 80: 
 81: const buttonStyle = css`
 82:   padding: 0.5rem 1rem;
 83:   background: var(--color-primary);
 84: `;
 85: ```
 86: 
 87: ---
 88: 
 89: ## Vue 3
 90: 
 91: ### File Structure
 92: 
 93: ```
 94: components/
 95: ├── Button.vue           # Single File Component
 96: └── __tests__/
 97:     └── Button.spec.ts   # Tests
 98: ```
 99: 
100: ### Component Pattern (Composition API)
101: 
102: ```vue
103: <template>
104:   <button
105:     :class="[
106:       'btn',
107:       `btn--${variant}`,
108:       `btn--${size}`,
109:       { 'btn--disabled': disabled }
110:     ]"
111:     :disabled="disabled"
112:     @click="emit('click')"
113:   >
114:     <slot />
115:   </button>
116: </template>
117: 
118: <script setup lang="ts">
119: interface Props {
120:   variant?: 'primary' | 'secondary' | 'ghost';
121:   size?: 'sm' | 'md' | 'lg';
122:   disabled?: boolean;
123: }
124: 
125: const props = withDefaults(defineProps<Props>(), {
126:   variant: 'primary',
127:   size: 'md',
128:   disabled: false,
129: });
130: 
131: const emit = defineEmits<{
132:   click: [];
133: }>();
134: </script>
135: 
136: <style scoped>
137: .btn {
138:   padding: 0.5rem 1rem;
139:   border-radius: 0.5rem;
140:   font-weight: 500;
141:   cursor: pointer;
142:   transition: all 0.2s;
143: }
144: 
145: .btn--primary {
146:   background: var(--color-primary);
147:   color: white;
148: }
149: 
150: .btn--disabled {
151:   opacity: 0.5;
152:   cursor: not-allowed;
153: }
154: </style>
155: ```
156: 
157: ### Styling Options
158: 
159: **Scoped CSS** (default):
160: ```vue
161: <style scoped>
162: .button { /* styles */ }
163: </style>
164: ```
165: 
166: **CSS Modules**:
167: ```vue
168: <style module>
169: .button { /* styles */ }
170: </style>
171: 
172: <template>
173:   <button :class="$style.button" />
174: </template>
175: ```
176: 
177: **Tailwind**:
178: ```vue
179: <template>
180:   <button class="px-4 py-2 bg-blue-500 text-white rounded-lg" />
181: </template>
182: ```
183: 
184: ---
185: 
186: ## Svelte
187: 
188: ### File Structure
189: 
190: ```
191: components/
192: ├── Button.svelte        # Component
193: └── Button.test.ts       # Tests
194: ```
195: 
196: ### Component Pattern
197: 
198: ```svelte
199: <script lang="ts">
200:   export let variant: 'primary' | 'secondary' | 'ghost' = 'primary';
201:   export let size: 'sm' | 'md' | 'lg' = 'md';
202:   export let disabled = false;
203: </script>
204: 
205: <button
206:   class="btn btn--{variant} btn--{size}"
207:   class:btn--disabled={disabled}
208:   {disabled}
209:   on:click
210: >
211:   <slot />
212: </button>
213: 
214: <style>
215:   .btn {
216:     padding: 0.5rem 1rem;
217:     border-radius: 0.5rem;
218:     font-weight: 500;
219:     cursor: pointer;
220:     transition: all 0.2s;
221:   }
222: 
223:   .btn--primary {
224:     background: var(--color-primary);
225:     color: white;
226:   }
227: 
228:   .btn--disabled {
229:     opacity: 0.5;
230:     cursor: not-allowed;
231:   }
232: </style>
233: ```
234: 
235: ### Styling Options
236: 
237: **Component Styles** (default):
238: ```svelte
239: <style>
240:   /* Scoped by default */
241:   .button { /* styles */ }
242: </style>
243: ```
244: 
245: **Global Styles**:
246: ```svelte
247: <style global>
248:   .button { /* global styles */ }
249: </style>
250: ```
251: 
252: **Tailwind**:
253: ```svelte
254: <button class="px-4 py-2 bg-blue-500 text-white rounded-lg" />
255: ```
256: 
257: ---
258: 
259: ## HTML (Vanilla)
260: 
261: ### File Structure
262: 
263: ```
264: components/
265: ├── button.html          # Component HTML
266: ├── button.css           # Component CSS
267: └── button.js            # Optional JavaScript
268: ```
269: 
270: ### Component Pattern
271: 
272: ```html
273: <!-- button.html -->
274: <button class="btn btn--primary btn--md">
275:   Button Text
276: </button>
277: ```
278: 
279: ```css
280: /* button.css */
281: .btn {
282:   padding: 0.5rem 1rem;
283:   border-radius: 0.5rem;
284:   font-weight: 500;
285:   cursor: pointer;
286:   border: none;
287:   transition: all 0.2s;
288: }
289: 
290: .btn--primary {
291:   background: var(--color-primary, #2563eb);
292:   color: white;
293: }
294: 
295: .btn--primary:hover {
296:   background: var(--color-primary-dark, #1d4ed8);
297: }
298: 
299: .btn--secondary {
300:   background: var(--color-gray-100, #f3f4f6);
301:   color: var(--color-gray-900, #111827);
302: }
303: 
304: .btn--ghost {
305:   background: transparent;
306:   color: var(--color-gray-700, #374151);
307: }
308: 
309: .btn--sm {
310:   padding: 0.375rem 0.75rem;
311:   font-size: 0.875rem;
312: }
313: 
314: .btn--md {
315:   padding: 0.5rem 1rem;
316:   font-size: 1rem;
317: }
318: 
319: .btn--lg {
320:   padding: 0.75rem 1.5rem;
321:   font-size: 1.125rem;
322: }
323: 
324: .btn:disabled,
325: .btn--disabled {
326:   opacity: 0.5;
327:   cursor: not-allowed;
328: }
329: ```
330: 
331: ---
332: 
333: ## Common Patterns
334: 
335: ### Variant Classes
336: 
337: All frameworks use a consistent variant pattern:
338: 
339: ```
340: .component--variant
341: .component--size
342: .component--state
343: ```
344: 
345: Examples:
346: - `.btn--primary`, `.btn--secondary`, `.btn--ghost`
347: - `.btn--sm`, `.btn--md`, `.btn--lg`
348: - `.btn--disabled`, `.btn--loading`
349: 
350: ### Prop/Attribute Naming
351: 
352: | Concept | React | Vue | Svelte |
353: |---------|-------|-----|--------|
354: | Style variant | `variant` | `variant` | `variant` |
355: | Size | `size` | `size` | `size` |
356: | Disabled | `disabled` | `disabled` | `disabled` |
357: | Click handler | `onClick` | `@click` | `on:click` |
358: | Children | `children` | `<slot />` | `<slot />` |
359: 
360: ### Accessibility
361: 
362: All generated components include:
363: 
364: 1. **Proper semantics** - Use native elements (`<button>`, `<input>`)
365: 2. **Keyboard support** - Focus styles, keyboard handlers
366: 3. **ARIA attributes** - When native semantics insufficient
367: 4. **Focus management** - Visible focus indicators
368: 
369: ### Dark Mode Support
370: 
371: When `--dark-mode` is enabled:
372: 
373: ```css
374: /* Light mode (default) */
375: .btn {
376:   background: white;
377:   color: #111827;
378: }
379: 
380: /* Dark mode */
381: .dark .btn,
382: [data-theme="dark"] .btn {
383:   background: #1f2937;
384:   color: white;
385: }
386: 
387: /* Or using media query */
388: @media (prefers-color-scheme: dark) {
389:   .btn {
390:     background: #1f2937;
391:     color: white;
392:   }
393: }
394: ```
395: 
396: ### Animation Levels
397: 
398: | Level | Description | Usage |
399: |-------|-------------|-------|
400: | `none` | No animations | Accessibility, performance |
401: | `subtle` | Micro-interactions | Most components |
402: | `expressive` | Bold animations | Hero sections, CTAs |
403: 
404: ```css
405: /* Subtle */
406: .btn {
407:   transition: all 0.2s ease-out;
408: }
409: 
410: /* Expressive */
411: .btn {
412:   transition: all 0.3s ease-out;
413: }
414: .btn:hover {
415:   transform: scale(1.05);
416: }
417: .btn:active {
418:   transform: scale(0.95);
419: }
420: ```
421: 
422: ---
423: 
424: ## Best Practices
425: 
426: 1. **Use semantic HTML** - `<button>` for buttons, `<a>` for links
427: 2. **Include TypeScript types** - For React and Vue
428: 3. **Support variants** - Primary, secondary, ghost at minimum
429: 4. **Include sizes** - sm, md, lg
430: 5. **Handle disabled state** - Visual and functional
431: 6. **Add focus styles** - Visible focus indicators
432: 7. **Respect motion preferences** - `prefers-reduced-motion`
433: 8. **Use CSS custom properties** - For theming flexibility
````

## File: design/guides/frontend-design2/references/token-formats.md
````markdown
  1: # Design Token Formats Reference
  2: 
  3: This document describes the various design token output formats supported by the frontend-design skill tools.
  4: 
  5: ## Overview
  6: 
  7: Design tokens are the atomic values of a design system - colors, typography, spacing, etc. stored in a format that can be consumed by different platforms and tools.
  8: 
  9: ## Supported Formats
 10: 
 11: ### 1. CSS Custom Properties
 12: 
 13: **File extension**: `.css`
 14: 
 15: Standard CSS variables that work in any modern browser.
 16: 
 17: ```css
 18: :root {
 19:   /* Colors */
 20:   --color-primary-500: #2563eb;
 21:   --color-primary-600: #1d4ed8;
 22: 
 23:   /* Spacing */
 24:   --spacing-sm: 0.5rem;
 25:   --spacing-md: 1rem;
 26: 
 27:   /* Typography */
 28:   --font-body: Inter, sans-serif;
 29:   --text-base: 1rem;
 30: }
 31: ```
 32: 
 33: **Usage**:
 34: ```css
 35: .button {
 36:   background: var(--color-primary-500);
 37:   padding: var(--spacing-sm) var(--spacing-md);
 38:   font-family: var(--font-body);
 39: }
 40: ```
 41: 
 42: **Pros**:
 43: - Native browser support
 44: - Runtime theming (dark mode, etc.)
 45: - No build step required
 46: 
 47: **Cons**:
 48: - No type safety
 49: - Limited IDE support
 50: 
 51: ---
 52: 
 53: ### 2. SCSS Variables
 54: 
 55: **File extension**: `.scss`
 56: 
 57: SCSS/Sass variables with maps for iteration.
 58: 
 59: ```scss
 60: // Colors
 61: $color-primary-500: #2563eb;
 62: $color-primary-600: #1d4ed8;
 63: 
 64: // Spacing
 65: $spacing-sm: 0.5rem;
 66: $spacing-md: 1rem;
 67: 
 68: // Maps for iteration
 69: $colors: (
 70:   'primary-500': #2563eb,
 71:   'primary-600': #1d4ed8,
 72: );
 73: 
 74: $spacing: (
 75:   'sm': 0.5rem,
 76:   'md': 1rem,
 77: );
 78: ```
 79: 
 80: **Usage**:
 81: ```scss
 82: .button {
 83:   background: $color-primary-500;
 84:   padding: $spacing-sm $spacing-md;
 85: }
 86: 
 87: // Generate utility classes
 88: @each $name, $value in $spacing {
 89:   .p-#{$name} { padding: $value; }
 90: }
 91: ```
 92: 
 93: **Pros**:
 94: - Compile-time optimization
 95: - Programmatic generation with loops
 96: - Mature ecosystem
 97: 
 98: **Cons**:
 99: - Requires build step
100: - No runtime theming without CSS vars
101: 
102: ---
103: 
104: ### 3. Tailwind Config
105: 
106: **File extension**: `.tailwind.js`
107: 
108: Extension object for Tailwind CSS configuration.
109: 
110: ```javascript
111: module.exports = {
112:   colors: {
113:     primary: {
114:       500: '#2563eb',
115:       600: '#1d4ed8',
116:     },
117:   },
118:   spacing: {
119:     sm: '0.5rem',
120:     md: '1rem',
121:   },
122:   fontFamily: {
123:     body: ['Inter', 'sans-serif'],
124:   },
125: };
126: ```
127: 
128: **Usage** (in `tailwind.config.js`):
129: ```javascript
130: const tokens = require('./tokens.tailwind.js');
131: 
132: module.exports = {
133:   theme: {
134:     extend: tokens,
135:   },
136: };
137: ```
138: 
139: **Pros**:
140: - Direct Tailwind integration
141: - Utility class generation
142: - PurgeCSS optimization
143: 
144: **Cons**:
145: - Tailwind-specific
146: - Requires Tailwind setup
147: 
148: ---
149: 
150: ### 4. JSON
151: 
152: **File extension**: `.json`
153: 
154: Raw JSON format for maximum portability.
155: 
156: ```json
157: {
158:   "name": "my-design-system",
159:   "tokens": {
160:     "color": {
161:       "primary": {
162:         "500": "#2563eb",
163:         "600": "#1d4ed8"
164:       }
165:     },
166:     "spacing": {
167:       "sm": "0.5rem",
168:       "md": "1rem"
169:     }
170:   }
171: }
172: ```
173: 
174: **Usage**:
175: - Import in any language
176: - Transform with custom tools
177: - Use as source of truth
178: 
179: **Pros**:
180: - Universal format
181: - Easy to parse
182: - Platform agnostic
183: 
184: **Cons**:
185: - Requires transformation for use
186: - No direct runtime usage
187: 
188: ---
189: 
190: ### 5. JavaScript Module
191: 
192: **File extension**: `.js`
193: 
194: ES module with exports.
195: 
196: ```javascript
197: export const tokens = {
198:   color: {
199:     primary: {
200:       500: '#2563eb',
201:       600: '#1d4ed8',
202:     },
203:   },
204:   spacing: {
205:     sm: '0.5rem',
206:     md: '1rem',
207:   },
208: };
209: 
210: export const flatTokens = {
211:   'color-primary-500': '#2563eb',
212:   'color-primary-600': '#1d4ed8',
213:   'spacing-sm': '0.5rem',
214:   'spacing-md': '1rem',
215: };
216: 
217: export default tokens;
218: ```
219: 
220: **Usage**:
221: ```javascript
222: import { tokens, flatTokens } from './tokens.js';
223: 
224: const primaryColor = tokens.color.primary[500];
225: ```
226: 
227: **Pros**:
228: - Direct JavaScript import
229: - Tree-shakeable
230: - Works with any bundler
231: 
232: **Cons**:
233: - JavaScript only
234: - No type information
235: 
236: ---
237: 
238: ### 6. TypeScript Module
239: 
240: **File extension**: `.ts`
241: 
242: TypeScript module with full type definitions.
243: 
244: ```typescript
245: export interface DesignTokens {
246:   color: {
247:     primary: Record<string, string>;
248:   };
249:   spacing: Record<string, string>;
250: }
251: 
252: export const tokens: DesignTokens = {
253:   color: {
254:     primary: {
255:       500: '#2563eb',
256:       600: '#1d4ed8',
257:     },
258:   },
259:   spacing: {
260:     sm: '0.5rem',
261:     md: '1rem',
262:   },
263: } as const;
264: 
265: export type FlatToken = string | number;
266: export const flatTokens: Record<string, FlatToken> = {
267:   'color-primary-500': '#2563eb',
268:   'spacing-sm': '0.5rem',
269: };
270: 
271: export default tokens;
272: ```
273: 
274: **Usage**:
275: ```typescript
276: import tokens, { DesignTokens } from './tokens';
277: 
278: // Full type safety
279: const color: string = tokens.color.primary[500];
280: ```
281: 
282: **Pros**:
283: - Full type safety
284: - IDE autocomplete
285: - Compile-time validation
286: 
287: **Cons**:
288: - TypeScript only
289: - Requires compilation
290: 
291: ---
292: 
293: ### 7. Style Dictionary
294: 
295: **File extension**: `.tokens.json`
296: 
297: Format compatible with Amazon's Style Dictionary tool.
298: 
299: ```json
300: {
301:   "color": {
302:     "primary": {
303:       "500": { "value": "#2563eb" },
304:       "600": { "value": "#1d4ed8" }
305:     }
306:   },
307:   "spacing": {
308:     "sm": { "value": "0.5rem" },
309:     "md": { "value": "1rem" }
310:   }
311: }
312: ```
313: 
314: **Usage**:
315: Use with Style Dictionary to generate platform-specific outputs (iOS, Android, CSS, etc.).
316: 
317: **Pros**:
318: - Multi-platform support
319: - Powerful transformation system
320: - Industry standard
321: 
322: **Cons**:
323: - Requires Style Dictionary setup
324: - Additional tooling
325: 
326: ---
327: 
328: ## Format Selection Guide
329: 
330: | Use Case | Recommended Format |
331: |----------|-------------------|
332: | Web-only, runtime theming | CSS |
333: | Sass/SCSS project | SCSS |
334: | Tailwind CSS project | Tailwind |
335: | Multi-platform design system | Style Dictionary |
336: | React/JS application | TypeScript |
337: | Universal source of truth | JSON |
338: | Quick prototyping | CSS |
339: 
340: ## Token Categories
341: 
342: All formats support these token categories:
343: 
344: | Category | Examples |
345: |----------|----------|
346: | `color` | Primary, secondary, semantic colors |
347: | `spacing` | Margins, paddings, gaps |
348: | `typography` | Font families, sizes, weights, line heights |
349: | `shadow` | Box shadows, text shadows |
350: | `border` | Radius, width |
351: | `animation` | Duration, easing functions |
352: | `zIndex` | Stacking layers |
353: 
354: ## Best Practices
355: 
356: 1. **Use semantic names** - `color-primary` not `color-blue`
357: 2. **Maintain consistency** - Same structure across all formats
358: 3. **Include metadata** - Name, description, version
359: 4. **Version control** - Track token changes
360: 5. **Single source of truth** - Generate all formats from one spec
````

## File: design/guides/frontend-design2/scripts/analyze-accessibility.ts
````typescript
  1: #!/usr/bin/env -S deno run --allow-read
  2: 
  3: 
  4: 
  5: 
  6: 
  7: 
  8: 
  9: 
 10: import { parseArgs } from "jsr:@std/cli@1.0.9/parse-args";
 11: import { basename, extname, resolve } from "jsr:@std/path@1.0.8";
 12: import { walk } from "jsr:@std/fs@1.0.8/walk";
 13: 
 14: 
 15: const VERSION = "1.0.0";
 16: const SCRIPT_NAME = "analyze-accessibility";
 17: 
 18: 
 19: const CONTRAST_AA_NORMAL = 4.5;
 20: const CONTRAST_AA_LARGE = 3.0;
 21: const CONTRAST_AAA_NORMAL = 7.0;
 22: const CONTRAST_AAA_LARGE = 4.5;
 23: 
 24: 
 25: export interface A11yIssue {
 26:   severity: "error" | "warning" | "info";
 27:   category: "contrast" | "focus" | "motion" | "touch-target" | "semantics" | "images";
 28:   element: string;
 29:   line?: number;
 30:   description: string;
 31:   wcagCriteria: string;
 32:   suggestion: string;
 33: }
 34: 
 35: export interface A11yCheck {
 36:   category: string;
 37:   description: string;
 38:   passed: boolean;
 39: }
 40: 
 41: export interface AccessibilityAuditResult {
 42:   filename: string;
 43:   issues: A11yIssue[];
 44:   warnings: A11yIssue[];
 45:   passed: A11yCheck[];
 46:   score: number;
 47: }
 48: 
 49: interface AnalyzeOptions {
 50:   input: string;
 51:   level: "AA" | "AAA";
 52:   format: "json" | "summary";
 53:   pretty: boolean;
 54: }
 55: 
 56: 
 57: 
 58: function hexToRgb(hex: string): { r: number; g: number; b: number } | null {
 59:   const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
 60:   if (!result) {
 61: 
 62:     const short = /^#?([a-f\d])([a-f\d])([a-f\d])$/i.exec(hex);
 63:     if (short) {
 64:       return {
 65:         r: parseInt(short[1] + short[1], 16),
 66:         g: parseInt(short[2] + short[2], 16),
 67:         b: parseInt(short[3] + short[3], 16),
 68:       };
 69:     }
 70:     return null;
 71:   }
 72:   return {
 73:     r: parseInt(result[1], 16),
 74:     g: parseInt(result[2], 16),
 75:     b: parseInt(result[3], 16),
 76:   };
 77: }
 78: 
 79: function getLuminance(r: number, g: number, b: number): number {
 80:   const [rs, gs, bs] = [r, g, b].map((c) => {
 81:     c = c / 255;
 82:     return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
 83:   });
 84:   return 0.2126 * rs + 0.7152 * gs + 0.0722 * bs;
 85: }
 86: 
 87: function getContrastRatio(color1: string, color2: string): number | null {
 88:   const rgb1 = hexToRgb(color1);
 89:   const rgb2 = hexToRgb(color2);
 90: 
 91:   if (!rgb1 || !rgb2) return null;
 92: 
 93:   const l1 = getLuminance(rgb1.r, rgb1.g, rgb1.b);
 94:   const l2 = getLuminance(rgb2.r, rgb2.g, rgb2.b);
 95: 
 96:   const lighter = Math.max(l1, l2);
 97:   const darker = Math.min(l1, l2);
 98: 
 99:   return (lighter + 0.05) / (darker + 0.05);
100: }
101: 
102: 
103: 
104: interface AnalysisPattern {
105:   pattern: RegExp;
106:   check: (match: RegExpMatchArray, content: string, lineNum: number) => A11yIssue | null;
107: }
108: 
109: const HTML_PATTERNS: AnalysisPattern[] = [
110: 
111:   {
112:     pattern: /<img[^>]*(?!alt=)[^>]*>/gi,
113:     check: (match, _content, lineNum) => {
114:       if (!match[0].includes("alt=")) {
115:         return {
116:           severity: "error",
117:           category: "images",
118:           element: match[0].substring(0, 50) + "...",
119:           line: lineNum,
120:           description: "Image missing alt attribute",
121:           wcagCriteria: "1.1.1 Non-text Content",
122:           suggestion: 'Add alt="" for decorative images or descriptive alt text for informative images',
123:         };
124:       }
125:       return null;
126:     },
127:   },
128: 
129:   {
130:     pattern: /<img[^>]*alt=""[^>]*>/gi,
131:     check: (match, _content, lineNum) => {
132:       // Check if it has role="presentation" or aria-hidden
133:       if (!match[0].includes('role="presentation"') && !match[0].includes("aria-hidden")) {
134:         return {
135:           severity: "info",
136:           category: "images",
137:           element: match[0].substring(0, 50) + "...",
138:           line: lineNum,
139:           description: "Image has empty alt - ensure this is decorative",
140:           wcagCriteria: "1.1.1 Non-text Content",
141:           suggestion: 'For decorative images, also add role="presentation" or aria-hidden="true"',
142:         };
143:       }
144:       return null;
145:     },
146:   },
147: 
148:   {
149:     pattern: /<a[^>]*>[\s]*<\/a>/gi,
150:     check: (match, _content, lineNum) => ({
151:       severity: "error",
152:       category: "semantics",
153:       element: match[0],
154:       line: lineNum,
155:       description: "Empty link - no accessible name",
156:       wcagCriteria: "2.4.4 Link Purpose",
157:       suggestion: "Add text content or aria-label to the link",
158:     }),
159:   },
160: 
161:   {
162:     pattern: /<button[^>]*>[\s]*<\/button>/gi,
163:     check: (match, _content, lineNum) => ({
164:       severity: "error",
165:       category: "semantics",
166:       element: match[0],
167:       line: lineNum,
168:       description: "Empty button - no accessible name",
169:       wcagCriteria: "4.1.2 Name, Role, Value",
170:       suggestion: "Add text content or aria-label to the button",
171:     }),
172:   },
173: 
174:   {
175:     pattern: /<input[^>]*type=["'](?:text|email|password|tel|url|search|number)[^>]*>/gi,
176:     check: (match, content, lineNum) => {
177:       const idMatch = match[0].match(/id=["']([^"']+)["']/);
178:       if (idMatch) {
179:         const labelPattern = new RegExp(`for=["']${idMatch[1]}["']`);
180:         if (labelPattern.test(content)) {
181:           return null;
182:         }
183:       }
184:       if (match[0].includes("aria-label") || match[0].includes("aria-labelledby")) {
185:         return null;
186:       }
187:       return {
188:         severity: "error",
189:         category: "semantics",
190:         element: match[0].substring(0, 50) + "...",
191:         line: lineNum,
192:         description: "Form input missing associated label",
193:         wcagCriteria: "1.3.1 Info and Relationships",
194:         suggestion: "Add a <label> with matching for attribute, or use aria-label",
195:       };
196:     },
197:   },
198:   // Check for outline:none without alternative focus styles
199:   {
200:     pattern: /outline:\s*(?:none|0);?/gi,
201:     check: (match, _content, lineNum) => ({
202:       severity: "warning",
203:       category: "focus",
204:       element: "CSS rule",
205:       line: lineNum,
206:       description: "outline:none detected - ensure alternative focus indicator exists",
207:       wcagCriteria: "2.4.7 Focus Visible",
208:       suggestion: "Replace with visible focus styles (box-shadow, border, etc.)",
209:     }),
210:   },
211:   // Check for :focus without styles
212:   {
213:     pattern: /:focus\s*\{[^}]*\}/gi,
214:     check: (match, _content, lineNum) => {
215:       // Check if focus rule has meaningful styles
216:       const rule = match[0];
217:       if (
218:         rule.includes("outline") ||
219:         rule.includes("box-shadow") ||
220:         rule.includes("border") ||
221:         rule.includes("background")
222:       ) {
223:         return null; // Has focus styling
224:       }
225:       return {
226:         severity: "info",
227:         category: "focus",
228:         element: ":focus rule",
229:         line: lineNum,
230:         description: "Focus rule may lack visible indicator",
231:         wcagCriteria: "2.4.7 Focus Visible",
232:         suggestion: "Ensure :focus includes visible changes (outline, shadow, border)",
233:       };
234:     },
235:   },
236:   // Check for animations without reduced motion support
237:   {
238:     pattern: /@keyframes\s+[\w-]+/gi,
239:     check: (match, content, _lineNum) => {
240:       if (!content.includes("prefers-reduced-motion")) {
241:         return {
242:           severity: "warning",
243:           category: "motion",
244:           element: match[0],
245:           line: undefined,
246:           description: "Animation detected without prefers-reduced-motion support",
247:           wcagCriteria: "2.3.3 Animation from Interactions",
248:           suggestion:
249:             "Add @media (prefers-reduced-motion: reduce) to disable/reduce animations",
250:         };
251:       }
252:       return null;
253:     },
254:   },
255:   // Check for small touch targets
256:   {
257:     pattern: /(?:width|height|min-width|min-height):\s*(\d+)(px|rem)/gi,
258:     check: (match, _content, lineNum) => {
259:       const value = parseInt(match[1]);
260:       const unit = match[2];
261: 
262:       // Convert to px for comparison
263:       let pxValue = value;
264:       if (unit === "rem") {
265:         pxValue = value * 16;
266:       }
267: 
268:       // Only flag if it looks like a button/link target
269:       if (pxValue < 44) {
270:         return {
271:           severity: "info",
272:           category: "touch-target",
273:           element: `size: ${match[0]}`,
274:           line: lineNum,
275:           description: `Small dimension (${pxValue}px) - verify touch target is at least 44x44px`,
276:           wcagCriteria: "2.5.5 Target Size",
277:           suggestion: "Ensure interactive elements have at least 44x44px touch target",
278:         };
279:       }
280:       return null;
281:     },
282:   },
283: 
284:   {
285:     pattern: /<svg[^>]*>[\s\S]*?<\/svg>/gi,
286:     check: (match, _content, lineNum) => {
287:       const svg = match[0];
288:       if (svg.includes("<text") && !svg.includes("<title") && !svg.includes("aria-label")) {
289:         return {
290:           severity: "warning",
291:           category: "images",
292:           element: "SVG with text",
293:           line: lineNum,
294:           description: "SVG with text content but no accessible name",
295:           wcagCriteria: "1.1.1 Non-text Content",
296:           suggestion: "Add <title> element or aria-label to SVG",
297:         };
298:       }
299:       return null;
300:     },
301:   },
302: 
303:   {
304:     pattern: /<(?:video|audio)[^>]*autoplay[^>]*>/gi,
305:     check: (match, _content, lineNum) => {
306:       if (!match[0].includes("muted")) {
307:         return {
308:           severity: "error",
309:           category: "motion",
310:           element: match[0].substring(0, 50) + "...",
311:           line: lineNum,
312:           description: "Autoplay media without muted attribute",
313:           wcagCriteria: "1.4.2 Audio Control",
314:           suggestion: 'Add muted attribute or provide pause controls',
315:         };
316:       }
317:       return null;
318:     },
319:   },
320: ];
321: 
322: 
323: 
324: function getLineNumber(content: string, index: number): number {
325:   return content.substring(0, index).split("\n").length;
326: }
327: 
328: function analyzeContent(content: string, filename: string): A11yIssue[] {
329:   const issues: A11yIssue[] = [];
330: 
331:   for (const { pattern, check } of HTML_PATTERNS) {
332: 
333:     pattern.lastIndex = 0;
334:     let match;
335: 
336:     while ((match = pattern.exec(content)) !== null) {
337:       const lineNum = getLineNumber(content, match.index);
338:       const issue = check(match, content, lineNum);
339:       if (issue) {
340:         issues.push(issue);
341:       }
342:     }
343:   }
344: 
345:   return issues;
346: }
347: 
348: function analyzeColorContrast(
349:   content: string,
350:   level: "AA" | "AAA"
351: ): A11yIssue[] {
352:   const issues: A11yIssue[] = [];
353: 
354: 
355:   const colorPairs: Array<{ fg: string; bg: string; context: string }> = [];
356: 
357: 
358:   const ruleRegex = /\{([^}]+)\}/g;
359:   let match;
360: 
361:   while ((match = ruleRegex.exec(content)) !== null) {
362:     const rule = match[1];
363:     const colorMatch = rule.match(/(?:^|;)\s*color:\s*(#[a-f0-9]{3,6})/i);
364:     const bgMatch = rule.match(/background(?:-color)?:\s*(#[a-f0-9]{3,6})/i);
365: 
366:     if (colorMatch && bgMatch) {
367:       colorPairs.push({
368:         fg: colorMatch[1],
369:         bg: bgMatch[1],
370:         context: match[0].substring(0, 50),
371:       });
372:     }
373:   }
374: 
375: 
376:   const minRatio = level === "AAA" ? CONTRAST_AAA_NORMAL : CONTRAST_AA_NORMAL;
377: 
378:   for (const pair of colorPairs) {
379:     const ratio = getContrastRatio(pair.fg, pair.bg);
380:     if (ratio && ratio < minRatio) {
381:       issues.push({
382:         severity: "error",
383:         category: "contrast",
384:         element: pair.context,
385:         description: `Insufficient contrast ratio: ${ratio.toFixed(2)}:1 (requires ${minRatio}:1 for ${level})`,
386:         wcagCriteria: "1.4.3 Contrast (Minimum)",
387:         suggestion: `Increase contrast between ${pair.fg} and ${pair.bg}`,
388:       });
389:     }
390:   }
391: 
392:   return issues;
393: }
394: 
395: function generatePassedChecks(issues: A11yIssue[]): A11yCheck[] {
396:   const checks: A11yCheck[] = [];
397:   const categories = ["contrast", "focus", "motion", "touch-target", "semantics", "images"];
398: 
399:   for (const category of categories) {
400:     const categoryIssues = issues.filter((i) => i.category === category);
401:     const hasErrors = categoryIssues.some((i) => i.severity === "error");
402: 
403:     if (!hasErrors) {
404:       checks.push({
405:         category,
406:         description: `No ${category} errors detected`,
407:         passed: true,
408:       });
409:     }
410:   }
411: 
412:   return checks;
413: }
414: 
415: function calculateScore(issues: A11yIssue[]): number {
416: 
417:   let score = 100;
418: 
419:   for (const issue of issues) {
420:     switch (issue.severity) {
421:       case "error":
422:         score -= 15;
423:         break;
424:       case "warning":
425:         score -= 5;
426:         break;
427:       case "info":
428:         score -= 1;
429:         break;
430:     }
431:   }
432: 
433:   return Math.max(0, Math.min(100, score));
434: }
435: 
436: 
437: 
438: export async function analyzeAccessibility(
439:   options: AnalyzeOptions
440: ): Promise<AccessibilityAuditResult[]> {
441:   const results: AccessibilityAuditResult[] = [];
442:   const inputPath = resolve(options.input);
443: 
444: 
445:   const exts = [".html", ".htm", ".tsx", ".jsx", ".vue", ".svelte", ".css"];
446: 
447: 
448:   const files: string[] = [];
449: 
450:   try {
451:     const stat = await Deno.stat(inputPath);
452: 
453:     if (stat.isDirectory) {
454:       for await (const entry of walk(inputPath, {
455:         exts: exts.map((e) => e.slice(1)),
456:         includeDirs: false,
457:       })) {
458:         files.push(entry.path);
459:       }
460:     } else if (stat.isFile && exts.includes(extname(inputPath))) {
461:       files.push(inputPath);
462:     } else {
463:       throw new Error(`Input must be a supported file or directory: ${inputPath}`);
464:     }
465:   } catch (error) {
466:     if (error instanceof Deno.errors.NotFound) {
467:       throw new Error(`File or directory not found: ${inputPath}`);
468:     }
469:     throw error;
470:   }
471: 
472:   if (files.length === 0) {
473:     throw new Error(`No supported files found in: ${inputPath}`);
474:   }
475: 
476: 
477:   for (const file of files) {
478:     const content = await Deno.readTextFile(file);
479: 
480:     const issues = [
481:       ...analyzeContent(content, basename(file)),
482:       ...analyzeColorContrast(content, options.level),
483:     ];
484: 
485:     const errors = issues.filter((i) => i.severity === "error");
486:     const warnings = issues.filter((i) => i.severity === "warning" || i.severity === "info");
487:     const passed = generatePassedChecks(issues);
488:     const score = calculateScore(issues);
489: 
490:     results.push({
491:       filename: basename(file),
492:       issues: errors,
493:       warnings,
494:       passed,
495:       score,
496:     });
497:   }
498: 
499:   return results;
500: }
501: 
502: 
503: 
504: function formatSummary(results: AccessibilityAuditResult[]): string {
505:   const lines: string[] = [];
506: 
507:   for (const result of results) {
508:     lines.push(`\n${"=".repeat(60)}`);
509:     lines.push(`FILE: ${result.filename}`);
510:     lines.push(`SCORE: ${result.score}/100`);
511:     lines.push("=".repeat(60));
512: 
513:     if (result.issues.length > 0) {
514:       lines.push("\nERRORS:");
515:       for (const issue of result.issues) {
516:         lines.push(`  [${issue.category.toUpperCase()}] ${issue.description}`);
517:         if (issue.line) lines.push(`    Line: ${issue.line}`);
518:         lines.push(`    WCAG: ${issue.wcagCriteria}`);
519:         lines.push(`    Fix: ${issue.suggestion}`);
520:       }
521:     }
522: 
523:     if (result.warnings.length > 0) {
524:       lines.push("\nWARNINGS:");
525:       for (const warning of result.warnings) {
526:         lines.push(`  [${warning.category.toUpperCase()}] ${warning.description}`);
527:         if (warning.line) lines.push(`    Line: ${warning.line}`);
528:         lines.push(`    Fix: ${warning.suggestion}`);
529:       }
530:     }
531: 
532:     if (result.passed.length > 0) {
533:       lines.push("\nPASSED:");
534:       for (const check of result.passed) {
535:         lines.push(`  [OK] ${check.description}`);
536:       }
537:     }
538:   }
539: 
540: 
541:   const totalErrors = results.reduce((sum, r) => sum + r.issues.length, 0);
542:   const totalWarnings = results.reduce((sum, r) => sum + r.warnings.length, 0);
543:   const avgScore = results.reduce((sum, r) => sum + r.score, 0) / results.length;
544: 
545:   lines.push(`\n${"=".repeat(60)}`);
546:   lines.push("SUMMARY");
547:   lines.push("=".repeat(60));
548:   lines.push(`Files analyzed: ${results.length}`);
549:   lines.push(`Total errors: ${totalErrors}`);
550:   lines.push(`Total warnings: ${totalWarnings}`);
551:   lines.push(`Average score: ${avgScore.toFixed(1)}/100`);
552: 
553:   return lines.join("\n");
554: }
555: 
556: 
557: 
558: function printHelp(): void {
559:   console.log(`
560: ${SCRIPT_NAME} v${VERSION} - Design Accessibility Auditor
561: 
562: Checks HTML/component files for design-related accessibility issues
563: including color contrast, focus states, touch targets, and motion.
564: 
565: Usage:
566:   deno run --allow-read scripts/${SCRIPT_NAME}.ts <input> [options]
567: 
568: Arguments:
569:   <input>              HTML/component file or directory
570: 
571: Options:
572:   -h, --help           Show this help message
573:   -v, --version        Show version
574:   --level <AA|AAA>     WCAG conformance level (default: AA)
575:   --format <type>      Output format: json (default), summary
576:   --pretty             Pretty-print JSON output
577: 
578: Supported Files:
579:   .html, .htm, .tsx, .jsx, .vue, .svelte, .css
580: 
581: Checks Performed:
582:   - Color contrast ratios
583:   - Focus indicator presence
584:   - Touch target sizes
585:   - Motion and animation accessibility
586:   - Image alt text
587:   - Form label associations
588:   - Semantic structure
589: 
590: Examples:
591:   # Audit a component file
592:   deno run --allow-read scripts/${SCRIPT_NAME}.ts Button.tsx
593: 
594:   # Audit all components with AAA level
595:   deno run --allow-read scripts/${SCRIPT_NAME}.ts ./src/components --level AAA
596: 
597:   # Get a human-readable summary
598:   deno run --allow-read scripts/${SCRIPT_NAME}.ts ./src --format summary
599: `);
600: }
601: 
602: 
603: 
604: async function main(args: string[]): Promise<void> {
605:   const parsed = parseArgs(args, {
606:     boolean: ["help", "version", "pretty"],
607:     string: ["level", "format"],
608:     alias: { h: "help", v: "version" },
609:     default: { level: "AA", format: "json", pretty: false },
610:   });
611: 
612:   if (parsed.help) {
613:     printHelp();
614:     Deno.exit(0);
615:   }
616: 
617:   if (parsed.version) {
618:     console.log(`${SCRIPT_NAME} v${VERSION}`);
619:     Deno.exit(0);
620:   }
621: 
622:   const input = parsed._[0] as string;
623: 
624:   if (!input) {
625:     console.error("Error: Input file or directory required");
626:     console.error("Use --help for usage information");
627:     Deno.exit(1);
628:   }
629: 
630:   if (!["AA", "AAA"].includes(parsed.level)) {
631:     console.error(`Error: Invalid level '${parsed.level}'. Use AA or AAA.`);
632:     Deno.exit(1);
633:   }
634: 
635:   const options: AnalyzeOptions = {
636:     input,
637:     level: parsed.level as "AA" | "AAA",
638:     format: parsed.format as "json" | "summary",
639:     pretty: parsed.pretty,
640:   };
641: 
642:   try {
643:     const results = await analyzeAccessibility(options);
644: 
645:     if (options.format === "summary") {
646:       console.log(formatSummary(results));
647:     } else {
648:       const output = options.pretty
649:         ? JSON.stringify(results, null, 2)
650:         : JSON.stringify(results);
651:       console.log(output);
652:     }
653: 
654: 
655:     const hasErrors = results.some((r) => r.issues.length > 0);
656:     if (hasErrors) {
657:       Deno.exit(1);
658:     }
659:   } catch (error) {
660:     console.error(`Error: ${(error as Error).message}`);
661:     Deno.exit(1);
662:   }
663: }
664: 
665: 
666: 
667: if (import.meta.main) {
668:   main(Deno.args);
669: }
````

## File: design/guides/frontend-design2/scripts/analyze-styles.ts
````typescript
  1: #!/usr/bin/env -S deno run --allow-read
  2: 
  3: 
  4: 
  5: 
  6: 
  7: 
  8: 
  9: 
 10: import { parseArgs } from "jsr:@std/cli@1.0.9/parse-args";
 11: import { basename, extname, resolve } from "jsr:@std/path@1.0.8";
 12: import { walk } from "jsr:@std/fs@1.0.8/walk";
 13: 
 14: 
 15: const VERSION = "1.0.0";
 16: const SCRIPT_NAME = "analyze-styles";
 17: 
 18: 
 19: export interface ColorUsage {
 20:   value: string;
 21:   normalizedHex: string;
 22:   count: number;
 23:   locations: string[];
 24:   suggestedTokenName?: string;
 25: }
 26: 
 27: export interface TypographyUsage {
 28:   property: "font-family" | "font-size" | "font-weight" | "line-height";
 29:   value: string;
 30:   count: number;
 31:   locations: string[];
 32: }
 33: 
 34: export interface SpacingUsage {
 35:   property: string;
 36:   value: string;
 37:   count: number;
 38:   locations: string[];
 39: }
 40: 
 41: export interface StyleInconsistency {
 42:   type: "color" | "font" | "spacing" | "z-index";
 43:   description: string;
 44:   values: string[];
 45:   suggestion: string;
 46: }
 47: 
 48: export interface StyleAuditResult {
 49:   filename: string;
 50:   summary: {
 51:     totalSelectors: number;
 52:     totalDeclarations: number;
 53:     uniqueColors: number;
 54:     uniqueFonts: number;
 55:     uniqueSpacingValues: number;
 56:   };
 57:   colors: ColorUsage[];
 58:   typography: TypographyUsage[];
 59:   spacing: SpacingUsage[];
 60:   inconsistencies: StyleInconsistency[];
 61:   recommendations: string[];
 62: }
 63: 
 64: interface AnalyzeOptions {
 65:   input: string;
 66:   tokensFile?: string;
 67:   pretty: boolean;
 68:   format: "json" | "summary";
 69: }
 70: 
 71: 
 72: 
 73: const COLOR_REGEX =
 74:   /#(?:[0-9a-fA-F]{3}){1,2}\b|rgb\([^)]+\)|rgba\([^)]+\)|hsl\([^)]+\)|hsla\([^)]+\)|(?:transparent|currentColor|inherit)\b/gi;
 75: 
 76: const NAMED_COLORS: Record<string, string> = {
 77:   black: "#000000",
 78:   white: "#ffffff",
 79:   red: "#ff0000",
 80:   green: "#008000",
 81:   blue: "#0000ff",
 82:   yellow: "#ffff00",
 83:   cyan: "#00ffff",
 84:   magenta: "#ff00ff",
 85:   gray: "#808080",
 86:   grey: "#808080",
 87: };
 88: 
 89: function normalizeColor(color: string): string {
 90:   const lower = color.toLowerCase().trim();
 91: 
 92: 
 93:   if (NAMED_COLORS[lower]) {
 94:     return NAMED_COLORS[lower];
 95:   }
 96: 
 97: 
 98:   if (/^#[0-9a-f]{3}$/i.test(lower)) {
 99:     const r = lower[1];
100:     const g = lower[2];
101:     const b = lower[3];
102:     return `#${r}${r}${g}${g}${b}${b}`;
103:   }
104: 
105: 
106:   const rgbMatch = lower.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)/);
107:   if (rgbMatch) {
108:     const r = parseInt(rgbMatch[1]).toString(16).padStart(2, "0");
109:     const g = parseInt(rgbMatch[2]).toString(16).padStart(2, "0");
110:     const b = parseInt(rgbMatch[3]).toString(16).padStart(2, "0");
111:     return `#${r}${g}${b}`;
112:   }
113: 
114: 
115:   return lower;
116: }
117: 
118: function suggestTokenName(hex: string, index: number): string {
119: 
120:   const r = parseInt(hex.slice(1, 3), 16);
121:   const g = parseInt(hex.slice(3, 5), 16);
122:   const b = parseInt(hex.slice(5, 7), 16);
123:   const luminance = (0.299 * r + 0.587 * g + 0.114 * b) / 255;
124: 
125:   if (luminance > 0.9) return `color-light-${index}`;
126:   if (luminance < 0.1) return `color-dark-${index}`;
127:   if (r > g && r > b) return `color-red-${index}`;
128:   if (g > r && g > b) return `color-green-${index}`;
129:   if (b > r && b > g) return `color-blue-${index}`;
130:   return `color-neutral-${index}`;
131: }
132: 
133: 
134: 
135: interface Declaration {
136:   property: string;
137:   value: string;
138:   selector: string;
139: }
140: 
141: function parseCSS(css: string): Declaration[] {
142:   const declarations: Declaration[] = [];
143:   let currentSelector = "";
144: 
145:   // Remove comments
146:   const cleaned = css.replace(/\/\*[\s\S]*?\*\//g, "");
147: 
148:   // Simple regex-based parser (handles most common cases)
149:   const ruleRegex = /([^{]+)\{([^}]+)\}/g;
150:   let match;
151: 
152:   while ((match = ruleRegex.exec(cleaned)) !== null) {
153:     currentSelector = match[1].trim();
154:     const body = match[2];
155: 
156:     // Parse declarations
157:     const declRegex = /([a-z-]+)\s*:\s*([^;]+);?/gi;
158:     let declMatch;
159: 
160:     while ((declMatch = declRegex.exec(body)) !== null) {
161:       declarations.push({
162:         property: declMatch[1].toLowerCase().trim(),
163:         value: declMatch[2].trim(),
164:         selector: currentSelector,
165:       });
166:     }
167:   }
168: 
169:   return declarations;
170: }
171: 
172: // === Analysis Functions ===
173: 
174: function analyzeColors(declarations: Declaration[]): ColorUsage[] {
175:   const colorMap = new Map<string, ColorUsage>();
176: 
177:   const colorProperties = [
178:     "color",
179:     "background-color",
180:     "background",
181:     "border-color",
182:     "border",
183:     "border-top-color",
184:     "border-right-color",
185:     "border-bottom-color",
186:     "border-left-color",
187:     "outline-color",
188:     "box-shadow",
189:     "text-shadow",
190:     "fill",
191:     "stroke",
192:   ];
193: 
194:   for (const decl of declarations) {
195:     if (colorProperties.some((p) => decl.property.includes(p))) {
196:       const colors = decl.value.match(COLOR_REGEX) || [];
197: 
198:       for (const color of colors) {
199:         if (color === "transparent" || color === "currentColor" || color === "inherit") {
200:           continue;
201:         }
202: 
203:         const normalized = normalizeColor(color);
204:         const location = `${decl.selector}:${decl.property}`;
205: 
206:         if (colorMap.has(normalized)) {
207:           const existing = colorMap.get(normalized)!;
208:           existing.count++;
209:           if (!existing.locations.includes(location)) {
210:             existing.locations.push(location);
211:           }
212:         } else {
213:           colorMap.set(normalized, {
214:             value: color,
215:             normalizedHex: normalized,
216:             count: 1,
217:             locations: [location],
218:           });
219:         }
220:       }
221:     }
222:   }
223: 
224: 
225:   const colors = Array.from(colorMap.values()).sort((a, b) => b.count - a.count);
226:   colors.forEach((c, i) => {
227:     c.suggestedTokenName = suggestTokenName(c.normalizedHex, i + 1);
228:   });
229: 
230:   return colors;
231: }
232: 
233: function analyzeTypography(declarations: Declaration[]): TypographyUsage[] {
234:   const typoMap = new Map<string, TypographyUsage>();
235:   const typoProperties = ["font-family", "font-size", "font-weight", "line-height"];
236: 
237:   for (const decl of declarations) {
238:     if (typoProperties.includes(decl.property)) {
239:       const key = `${decl.property}:${decl.value}`;
240:       const location = `${decl.selector}:${decl.property}`;
241: 
242:       if (typoMap.has(key)) {
243:         const existing = typoMap.get(key)!;
244:         existing.count++;
245:         if (!existing.locations.includes(location)) {
246:           existing.locations.push(location);
247:         }
248:       } else {
249:         typoMap.set(key, {
250:           property: decl.property as TypographyUsage["property"],
251:           value: decl.value,
252:           count: 1,
253:           locations: [location],
254:         });
255:       }
256:     }
257:   }
258: 
259:   return Array.from(typoMap.values()).sort((a, b) => b.count - a.count);
260: }
261: 
262: function analyzeSpacing(declarations: Declaration[]): SpacingUsage[] {
263:   const spacingMap = new Map<string, SpacingUsage>();
264:   const spacingProperties = [
265:     "margin",
266:     "margin-top",
267:     "margin-right",
268:     "margin-bottom",
269:     "margin-left",
270:     "padding",
271:     "padding-top",
272:     "padding-right",
273:     "padding-bottom",
274:     "padding-left",
275:     "gap",
276:     "row-gap",
277:     "column-gap",
278:   ];
279: 
280:   for (const decl of declarations) {
281:     if (spacingProperties.includes(decl.property)) {
282:       const key = `${decl.property}:${decl.value}`;
283:       const location = `${decl.selector}:${decl.property}`;
284: 
285:       if (spacingMap.has(key)) {
286:         const existing = spacingMap.get(key)!;
287:         existing.count++;
288:         if (!existing.locations.includes(location)) {
289:           existing.locations.push(location);
290:         }
291:       } else {
292:         spacingMap.set(key, {
293:           property: decl.property,
294:           value: decl.value,
295:           count: 1,
296:           locations: [location],
297:         });
298:       }
299:     }
300:   }
301: 
302:   return Array.from(spacingMap.values()).sort((a, b) => b.count - a.count);
303: }
304: 
305: function findInconsistencies(
306:   colors: ColorUsage[],
307:   typography: TypographyUsage[],
308:   spacing: SpacingUsage[]
309: ): StyleInconsistency[] {
310:   const inconsistencies: StyleInconsistency[] = [];
311: 
312: 
313:   const hexColors = colors.map((c) => c.normalizedHex);
314:   for (let i = 0; i < hexColors.length; i++) {
315:     for (let j = i + 1; j < hexColors.length; j++) {
316:       const c1 = hexColors[i];
317:       const c2 = hexColors[j];
318:       if (c1 && c2 && areColorsSimilar(c1, c2)) {
319:         inconsistencies.push({
320:           type: "color",
321:           description: `Similar colors found that could be consolidated`,
322:           values: [c1, c2],
323:           suggestion: `Consider using a single color token for these similar values`,
324:         });
325:       }
326:     }
327:   }
328: 
329: 
330:   const fontFamilies = typography.filter((t) => t.property === "font-family");
331:   if (fontFamilies.length > 3) {
332:     inconsistencies.push({
333:       type: "font",
334:       description: `Too many font families (${fontFamilies.length}) - consider limiting to 2-3`,
335:       values: fontFamilies.map((f) => f.value),
336:       suggestion: "Use a display font, body font, and optionally a monospace font",
337:     });
338:   }
339: 
340: 
341:   const spacingValues = [...new Set(spacing.map((s) => s.value))];
342:   if (spacingValues.length > 10) {
343:     inconsistencies.push({
344:       type: "spacing",
345:       description: `Many unique spacing values (${spacingValues.length}) - consider a consistent scale`,
346:       values: spacingValues.slice(0, 10),
347:       suggestion: "Use a spacing scale (4px, 8px, 12px, 16px, 24px, 32px, etc.)",
348:     });
349:   }
350: 
351:   return inconsistencies;
352: }
353: 
354: function areColorsSimilar(hex1: string, hex2: string): boolean {
355:   if (!hex1.startsWith("#") || !hex2.startsWith("#")) return false;
356: 
357:   const r1 = parseInt(hex1.slice(1, 3), 16);
358:   const g1 = parseInt(hex1.slice(3, 5), 16);
359:   const b1 = parseInt(hex1.slice(5, 7), 16);
360: 
361:   const r2 = parseInt(hex2.slice(1, 3), 16);
362:   const g2 = parseInt(hex2.slice(3, 5), 16);
363:   const b2 = parseInt(hex2.slice(5, 7), 16);
364: 
365:   const distance = Math.sqrt(
366:     Math.pow(r1 - r2, 2) + Math.pow(g1 - g2, 2) + Math.pow(b1 - b2, 2)
367:   );
368: 
369: 
370:   return distance > 0 && distance < 30;
371: }
372: 
373: function generateRecommendations(
374:   result: Omit<StyleAuditResult, "recommendations">
375: ): string[] {
376:   const recommendations: string[] = [];
377: 
378: 
379:   if (result.colors.length > 15) {
380:     recommendations.push(
381:       `Consider reducing color palette from ${result.colors.length} to 10-15 colors with a design token system`
382:     );
383:   }
384: 
385: 
386:   const genericFonts = result.typography.filter(
387:     (t) =>
388:       t.property === "font-family" &&
389:       /arial|helvetica|roboto|inter|system-ui/i.test(t.value)
390:   );
391:   if (genericFonts.length > 0) {
392:     recommendations.push(
393:       "Replace generic fonts (Arial, Helvetica, Roboto, Inter) with distinctive alternatives"
394:     );
395:   }
396: 
397: 
398:   const pixelSpacing = result.spacing.filter((s) => /^\d+px$/.test(s.value));
399:   if (pixelSpacing.length > 5) {
400:     recommendations.push(
401:       "Convert pixel-based spacing to rem units for better accessibility"
402:     );
403:   }
404: 
405: 
406:   if (result.inconsistencies.length > 0) {
407:     recommendations.push(
408:       `Address ${result.inconsistencies.length} design inconsistencies identified in the audit`
409:     );
410:   }
411: 
412:   return recommendations;
413: }
414: 
415: 
416: 
417: export async function analyzeStyles(options: AnalyzeOptions): Promise<StyleAuditResult[]> {
418:   const results: StyleAuditResult[] = [];
419:   const inputPath = resolve(options.input);
420: 
421: 
422:   const cssFiles: string[] = [];
423: 
424:   try {
425:     const stat = await Deno.stat(inputPath);
426: 
427:     if (stat.isDirectory) {
428:       for await (const entry of walk(inputPath, {
429:         exts: [".css"],
430:         includeDirs: false,
431:       })) {
432:         cssFiles.push(entry.path);
433:       }
434:     } else if (stat.isFile && extname(inputPath) === ".css") {
435:       cssFiles.push(inputPath);
436:     } else {
437:       throw new Error(`Input must be a CSS file or directory: ${inputPath}`);
438:     }
439:   } catch (error) {
440:     if (error instanceof Deno.errors.NotFound) {
441:       throw new Error(`File or directory not found: ${inputPath}`);
442:     }
443:     throw error;
444:   }
445: 
446:   if (cssFiles.length === 0) {
447:     throw new Error(`No CSS files found in: ${inputPath}`);
448:   }
449: 
450: 
451:   for (const file of cssFiles) {
452:     const css = await Deno.readTextFile(file);
453:     const declarations = parseCSS(css);
454: 
455:     const colors = analyzeColors(declarations);
456:     const typography = analyzeTypography(declarations);
457:     const spacing = analyzeSpacing(declarations);
458:     const inconsistencies = findInconsistencies(colors, typography, spacing);
459: 
460:     const uniqueSelectors = new Set(declarations.map((d) => d.selector));
461: 
462:     const partialResult = {
463:       filename: basename(file),
464:       summary: {
465:         totalSelectors: uniqueSelectors.size,
466:         totalDeclarations: declarations.length,
467:         uniqueColors: colors.length,
468:         uniqueFonts: typography.filter((t) => t.property === "font-family").length,
469:         uniqueSpacingValues: spacing.length,
470:       },
471:       colors,
472:       typography,
473:       spacing,
474:       inconsistencies,
475:     };
476: 
477:     results.push({
478:       ...partialResult,
479:       recommendations: generateRecommendations(partialResult),
480:     });
481:   }
482: 
483:   return results;
484: }
485: 
486: 
487: 
488: function formatSummary(results: StyleAuditResult[]): string {
489:   const lines: string[] = [];
490: 
491:   for (const result of results) {
492:     lines.push(`\n${"=".repeat(60)}`);
493:     lines.push(`FILE: ${result.filename}`);
494:     lines.push("=".repeat(60));
495: 
496:     lines.push("\nSUMMARY:");
497:     lines.push(`  Selectors: ${result.summary.totalSelectors}`);
498:     lines.push(`  Declarations: ${result.summary.totalDeclarations}`);
499:     lines.push(`  Unique Colors: ${result.summary.uniqueColors}`);
500:     lines.push(`  Unique Fonts: ${result.summary.uniqueFonts}`);
501:     lines.push(`  Unique Spacing: ${result.summary.uniqueSpacingValues}`);
502: 
503:     if (result.colors.length > 0) {
504:       lines.push("\nTOP COLORS:");
505:       result.colors.slice(0, 5).forEach((c) => {
506:         lines.push(`  ${c.normalizedHex} (${c.count}x) → ${c.suggestedTokenName}`);
507:       });
508:     }
509: 
510:     if (result.typography.length > 0) {
511:       lines.push("\nTYPOGRAPHY:");
512:       result.typography
513:         .filter((t) => t.property === "font-family")
514:         .slice(0, 3)
515:         .forEach((t) => {
516:           lines.push(`  ${t.value} (${t.count}x)`);
517:         });
518:     }
519: 
520:     if (result.inconsistencies.length > 0) {
521:       lines.push("\nINCONSISTENCIES:");
522:       result.inconsistencies.forEach((i) => {
523:         lines.push(`  [${i.type.toUpperCase()}] ${i.description}`);
524:       });
525:     }
526: 
527:     if (result.recommendations.length > 0) {
528:       lines.push("\nRECOMMENDATIONS:");
529:       result.recommendations.forEach((r) => {
530:         lines.push(`  • ${r}`);
531:       });
532:     }
533:   }
534: 
535:   return lines.join("\n");
536: }
537: 
538: 
539: 
540: function printHelp(): void {
541:   console.log(`
542: ${SCRIPT_NAME} v${VERSION} - CSS Style Auditor
543: 
544: Analyzes CSS files to extract color, typography, spacing patterns
545: and identify design inconsistencies.
546: 
547: Usage:
548:   deno run --allow-read scripts/${SCRIPT_NAME}.ts <input> [options]
549: 
550: Arguments:
551:   <input>              CSS file or directory containing CSS files
552: 
553: Options:
554:   -h, --help           Show this help message
555:   -v, --version        Show version
556:   --tokens <file>      Compare against existing design tokens file
557:   --pretty             Pretty-print JSON output
558:   --format <type>      Output format: json (default), summary
559: 
560: Examples:
561:   # Analyze a single CSS file
562:   deno run --allow-read scripts/${SCRIPT_NAME}.ts styles.css
563: 
564:   # Analyze all CSS in a directory with pretty output
565:   deno run --allow-read scripts/${SCRIPT_NAME}.ts ./src --pretty
566: 
567:   # Get a human-readable summary
568:   deno run --allow-read scripts/${SCRIPT_NAME}.ts ./src --format summary
569: 
570:   # Compare against existing tokens
571:   deno run --allow-read scripts/${SCRIPT_NAME}.ts styles.css --tokens tokens.json
572: `);
573: }
574: 
575: 
576: 
577: async function main(args: string[]): Promise<void> {
578:   const parsed = parseArgs(args, {
579:     boolean: ["help", "version", "pretty"],
580:     string: ["tokens", "format"],
581:     alias: { h: "help", v: "version" },
582:     default: { format: "json", pretty: false },
583:   });
584: 
585:   if (parsed.help) {
586:     printHelp();
587:     Deno.exit(0);
588:   }
589: 
590:   if (parsed.version) {
591:     console.log(`${SCRIPT_NAME} v${VERSION}`);
592:     Deno.exit(0);
593:   }
594: 
595:   const input = parsed._[0] as string;
596: 
597:   if (!input) {
598:     console.error("Error: Input file or directory required");
599:     console.error("Use --help for usage information");
600:     Deno.exit(1);
601:   }
602: 
603:   const options: AnalyzeOptions = {
604:     input,
605:     tokensFile: parsed.tokens,
606:     pretty: parsed.pretty,
607:     format: parsed.format as "json" | "summary",
608:   };
609: 
610:   try {
611:     const results = await analyzeStyles(options);
612: 
613:     if (options.format === "summary") {
614:       console.log(formatSummary(results));
615:     } else {
616:       const output = options.pretty
617:         ? JSON.stringify(results, null, 2)
618:         : JSON.stringify(results);
619:       console.log(output);
620:     }
621:   } catch (error) {
622:     console.error(`Error: ${(error as Error).message}`);
623:     Deno.exit(1);
624:   }
625: }
626: 
627: 
628: 
629: if (import.meta.main) {
630:   main(Deno.args);
631: }
````

## File: design/guides/frontend-design2/scripts/extract-tokens.ts
````typescript
  1: #!/usr/bin/env -S deno run --allow-read
  2: 
  3: 
  4: 
  5: 
  6: 
  7: 
  8: 
  9: 
 10: import { parseArgs } from "jsr:@std/cli@1.0.9/parse-args";
 11: import { basename, extname, resolve } from "jsr:@std/path@1.0.8";
 12: import { walk } from "jsr:@std/fs@1.0.8/walk";
 13: 
 14: 
 15: const VERSION = "1.0.0";
 16: const SCRIPT_NAME = "extract-tokens";
 17: 
 18: type OutputFormat = "css" | "scss" | "tailwind" | "style-dictionary" | "tokens-studio" | "json";
 19: 
 20: 
 21: export interface TokenValue {
 22:   value: string;
 23:   type: string;
 24:   description?: string;
 25:   usageCount?: number;
 26: }
 27: 
 28: export interface ExtractedTokens {
 29:   source: string;
 30:   format: OutputFormat;
 31:   tokens: {
 32:     color: Record<string, TokenValue>;
 33:     typography: Record<string, TokenValue>;
 34:     spacing: Record<string, TokenValue>;
 35:     shadow: Record<string, TokenValue>;
 36:     border: Record<string, TokenValue>;
 37:     animation: Record<string, TokenValue>;
 38:     other: Record<string, TokenValue>;
 39:   };
 40:   unmapped: Array<{
 41:     property: string;
 42:     value: string;
 43:     count: number;
 44:     suggestion: string;
 45:   }>;
 46: }
 47: 
 48: interface ExtractOptions {
 49:   input: string;
 50:   format: OutputFormat;
 51:   outputCss: boolean;
 52:   pretty: boolean;
 53: }
 54: 
 55: 
 56: 
 57: const TOKEN_PATTERNS: Record<string, RegExp[]> = {
 58:   color: [
 59:     /color/i,
 60:     /background/i,
 61:     /border-color/i,
 62:     /fill/i,
 63:     /stroke/i,
 64:     /shadow/i,
 65:     /bg/i,
 66:     /fg/i,
 67:     /text(?!-)/i,
 68:   ],
 69:   typography: [
 70:     /font/i,
 71:     /text-/i,
 72:     /line-height/i,
 73:     /letter-spacing/i,
 74:     /word-spacing/i,
 75:   ],
 76:   spacing: [
 77:     /space/i,
 78:     /gap/i,
 79:     /margin/i,
 80:     /padding/i,
 81:     /inset/i,
 82:   ],
 83:   shadow: [
 84:     /shadow/i,
 85:     /elevation/i,
 86:   ],
 87:   border: [
 88:     /border/i,
 89:     /radius/i,
 90:     /outline/i,
 91:   ],
 92:   animation: [
 93:     /duration/i,
 94:     /timing/i,
 95:     /easing/i,
 96:     /delay/i,
 97:     /transition/i,
 98:     /animation/i,
 99:   ],
100: };
101: 
102: function classifyToken(name: string, value: string): string {
103: 
104:   for (const [category, patterns] of Object.entries(TOKEN_PATTERNS)) {
105:     if (patterns.some((p) => p.test(name))) {
106:       return category;
107:     }
108:   }
109: 
110: 
111:   if (/^#|^rgb|^hsl|^oklch|transparent|currentColor/i.test(value)) {
112:     return "color";
113:   }
114:   if (/^\d+(\.\d+)?(px|rem|em|%)$/.test(value)) {
115:     if (/radius/i.test(name)) return "border";
116:     return "spacing";
117:   }
118:   if (/^\d+(\.\d+)?(ms|s)$/.test(value)) {
119:     return "animation";
120:   }
121:   if (/^(sans-serif|serif|monospace|cursive|fantasy|system-ui)/i.test(value)) {
122:     return "typography";
123:   }
124: 
125:   return "other";
126: }
127: 
128: function inferTokenType(category: string, value: string): string {
129:   if (category === "color") return "color";
130:   if (category === "typography") {
131:     if (/^\d/.test(value)) return "dimension";
132:     return "fontFamily";
133:   }
134:   if (category === "spacing") return "dimension";
135:   if (category === "shadow") return "shadow";
136:   if (category === "border") return "dimension";
137:   if (category === "animation") return "duration";
138:   return "other";
139: }
140: 
141: 
142: 
143: interface CSSVariable {
144:   name: string;
145:   value: string;
146:   count: number;
147: }
148: 
149: function extractCSSVariables(css: string): CSSVariable[] {
150:   const variables = new Map<string, CSSVariable>();
151: 
152: 
153:   const cleaned = css.replace(/\/\*[\s\S]*?\*\//g, "");
154: 
155:   // Find variable definitions (--name: value)
156:   const varDefRegex = /(--[\w-]+)\s*:\s*([^;]+);/g;
157:   let match;
158: 
159:   while ((match = varDefRegex.exec(cleaned)) !== null) {
160:     const name = match[1].trim();
161:     const value = match[2].trim();
162: 
163:     if (variables.has(name)) {
164:       variables.get(name)!.count++;
165:     } else {
166:       variables.set(name, { name, value, count: 1 });
167:     }
168:   }
169: 
170:   return Array.from(variables.values());
171: }
172: 
173: function extractRepeatedValues(css: string): Map<string, number> {
174:   const valueCount = new Map<string, number>();
175: 
176:   // Remove comments
177:   const cleaned = css.replace(/\/\*[\s\S]*?\*\//g, "");
178: 
179:   // Find all property values
180:   const declRegex = /[a-z-]+\s*:\s*([^;{}]+);/gi;
181:   let match;
182: 
183:   while ((match = declRegex.exec(cleaned)) !== null) {
184:     const value = match[1].trim();
185:     // Skip var() references and very short values
186:     if (!value.startsWith("var(") && value.length > 2) {
187:       valueCount.set(value, (valueCount.get(value) || 0) + 1);
188:     }
189:   }
190: 
191:   return valueCount;
192: }
193: 
194: // === Token Extraction ===
195: 
196: export async function extractTokens(options: ExtractOptions): Promise<ExtractedTokens> {
197:   const inputPath = resolve(options.input);
198: 
199:   // Collect CSS files
200:   const cssContents: string[] = [];
201:   let sourceName = "";
202: 
203:   try {
204:     const stat = await Deno.stat(inputPath);
205: 
206:     if (stat.isDirectory) {
207:       sourceName = basename(inputPath);
208:       for await (const entry of walk(inputPath, {
209:         exts: [".css"],
210:         includeDirs: false,
211:       })) {
212:         cssContents.push(await Deno.readTextFile(entry.path));
213:       }
214:     } else if (stat.isFile && extname(inputPath) === ".css") {
215:       sourceName = basename(inputPath);
216:       cssContents.push(await Deno.readTextFile(inputPath));
217:     } else {
218:       throw new Error(`Input must be a CSS file or directory: ${inputPath}`);
219:     }
220:   } catch (error) {
221:     if (error instanceof Deno.errors.NotFound) {
222:       throw new Error(`File or directory not found: ${inputPath}`);
223:     }
224:     throw error;
225:   }
226: 
227:   if (cssContents.length === 0) {
228:     throw new Error(`No CSS files found in: ${inputPath}`);
229:   }
230: 
231:   const combinedCSS = cssContents.join("\n");
232: 
233: 
234:   const cssVariables = extractCSSVariables(combinedCSS);
235: 
236: 
237:   const repeatedValues = extractRepeatedValues(combinedCSS);
238: 
239: 
240:   const tokens: ExtractedTokens["tokens"] = {
241:     color: {},
242:     typography: {},
243:     spacing: {},
244:     shadow: {},
245:     border: {},
246:     animation: {},
247:     other: {},
248:   };
249: 
250:   for (const variable of cssVariables) {
251:     const category = classifyToken(variable.name, variable.value);
252:     const tokenName = variable.name.replace(/^--/, "");
253: 
254:     tokens[category as keyof typeof tokens][tokenName] = {
255:       value: variable.value,
256:       type: inferTokenType(category, variable.value),
257:       usageCount: variable.count,
258:     };
259:   }
260: 
261:   // Find unmapped repeated values
262:   const unmapped: ExtractedTokens["unmapped"] = [];
263:   for (const [value, count] of repeatedValues) {
264:     if (count >= 3) {
265: 
266:       const category = classifyToken("", value);
267:       const suggestion = `--${category}-${unmapped.length + 1}`;
268: 
269:       // Check if this value is already a token
270:       const isTokenized = Object.values(tokens).some((cat) =>
271:         Object.values(cat).some((t) => t.value === value)
272:       );
273: 
274:       if (!isTokenized) {
275:         unmapped.push({
276:           property: category,
277:           value,
278:           count,
279:           suggestion,
280:         });
281:       }
282:     }
283:   }
284: 
285:   return {
286:     source: sourceName,
287:     format: options.format,
288:     tokens,
289:     unmapped: unmapped.sort((a, b) => b.count - a.count).slice(0, 20),
290:   };
291: }
292: 
293: // === Output Formatting ===
294: 
295: function formatAsCSS(tokens: ExtractedTokens): string {
296:   const lines: string[] = ["", "", ":root {"];
297: 
298:   for (const [category, categoryTokens] of Object.entries(tokens.tokens)) {
299:     const entries = Object.entries(categoryTokens);
300:     if (entries.length === 0) continue;
301: 
302:     lines.push(`  /* ${category} */`);
303:     for (const [name, token] of entries) {
304:       lines.push(`  --${name}: ${token.value};`);
305:     }
306:     lines.push("");
307:   }
308: 
309:   lines.push("}");
310:   return lines.join("\n");
311: }
312: 
313: function formatAsSCSS(tokens: ExtractedTokens): string {
314:   const lines: string[] = ["// Design Tokens - Generated by extract-tokens", ""];
315: 
316:   for (const [category, categoryTokens] of Object.entries(tokens.tokens)) {
317:     const entries = Object.entries(categoryTokens);
318:     if (entries.length === 0) continue;
319: 
320:     lines.push(`// ${category}`);
321:     for (const [name, token] of entries) {
322:       const scssName = name.replace(/-/g, "_");
323:       lines.push(`$${scssName}: ${token.value};`);
324:     }
325:     lines.push("");
326:   }
327: 
328:   return lines.join("\n");
329: }
330: 
331: function formatAsTailwind(tokens: ExtractedTokens): string {
332:   const config: Record<string, Record<string, string>> = {
333:     colors: {},
334:     spacing: {},
335:     fontFamily: {},
336:     fontSize: {},
337:     boxShadow: {},
338:     borderRadius: {},
339:     transitionDuration: {},
340:   };
341: 
342:   for (const [name, token] of Object.entries(tokens.tokens.color)) {
343:     config.colors[name] = token.value;
344:   }
345: 
346:   for (const [name, token] of Object.entries(tokens.tokens.spacing)) {
347:     config.spacing[name] = token.value;
348:   }
349: 
350:   for (const [name, token] of Object.entries(tokens.tokens.typography)) {
351:     if (token.type === "fontFamily") {
352:       config.fontFamily[name] = token.value;
353:     } else {
354:       config.fontSize[name] = token.value;
355:     }
356:   }
357: 
358:   for (const [name, token] of Object.entries(tokens.tokens.shadow)) {
359:     config.boxShadow[name] = token.value;
360:   }
361: 
362:   for (const [name, token] of Object.entries(tokens.tokens.border)) {
363:     config.borderRadius[name] = token.value;
364:   }
365: 
366:   for (const [name, token] of Object.entries(tokens.tokens.animation)) {
367:     config.transitionDuration[name] = token.value;
368:   }
369: 
370: 
371:   for (const key of Object.keys(config)) {
372:     if (Object.keys(config[key]).length === 0) {
373:       delete config[key];
374:     }
375:   }
376: 
377:   return `// Tailwind Config Extension - Generated by extract-tokens
378: // Add this to your tailwind.config.js theme.extend
379: 
380: module.exports = {
381:   theme: {
382:     extend: ${JSON.stringify(config, null, 6).replace(/"([^"]+)":/g, "$1:")}
383:   }
384: };`;
385: }
386: 
387: function formatAsStyleDictionary(tokens: ExtractedTokens): string {
388:   const sdTokens: Record<string, unknown> = {};
389: 
390:   for (const [category, categoryTokens] of Object.entries(tokens.tokens)) {
391:     if (Object.keys(categoryTokens).length === 0) continue;
392: 
393:     sdTokens[category] = {};
394:     for (const [name, token] of Object.entries(categoryTokens)) {
395:       (sdTokens[category] as Record<string, unknown>)[name] = {
396:         value: token.value,
397:         type: token.type,
398:       };
399:     }
400:   }
401: 
402:   return JSON.stringify(sdTokens, null, 2);
403: }
404: 
405: function formatAsTokensStudio(tokens: ExtractedTokens): string {
406:   const tsTokens: Record<string, unknown> = {};
407: 
408:   for (const [category, categoryTokens] of Object.entries(tokens.tokens)) {
409:     if (Object.keys(categoryTokens).length === 0) continue;
410: 
411:     tsTokens[category] = {};
412:     for (const [name, token] of Object.entries(categoryTokens)) {
413:       (tsTokens[category] as Record<string, unknown>)[name] = {
414:         value: token.value,
415:         type: token.type,
416:         $extensions: {
417:           "studio.tokens": {
418:             modify: {},
419:           },
420:         },
421:       };
422:     }
423:   }
424: 
425:   return JSON.stringify(tsTokens, null, 2);
426: }
427: 
428: function formatOutput(tokens: ExtractedTokens, options: ExtractOptions): string {
429:   switch (options.format) {
430:     case "css":
431:       return formatAsCSS(tokens);
432:     case "scss":
433:       return formatAsSCSS(tokens);
434:     case "tailwind":
435:       return formatAsTailwind(tokens);
436:     case "style-dictionary":
437:       return formatAsStyleDictionary(tokens);
438:     case "tokens-studio":
439:       return formatAsTokensStudio(tokens);
440:     case "json":
441:     default:
442:       return options.pretty
443:         ? JSON.stringify(tokens, null, 2)
444:         : JSON.stringify(tokens);
445:   }
446: }
447: 
448: 
449: 
450: function printHelp(): void {
451:   console.log(`
452: ${SCRIPT_NAME} v${VERSION} - Design Token Extractor
453: 
454: Extracts design tokens from CSS files containing CSS custom properties
455: and outputs in various standardized formats.
456: 
457: Usage:
458:   deno run --allow-read scripts/${SCRIPT_NAME}.ts <input> [options]
459: 
460: Arguments:
461:   <input>              CSS file or directory containing CSS files
462: 
463: Options:
464:   -h, --help           Show this help message
465:   -v, --version        Show version
466:   --format <type>      Output format: css, scss, tailwind, style-dictionary,
467:                        tokens-studio, json (default: json)
468:   --output-css         Also output CSS variables (with json format)
469:   --pretty             Pretty-print JSON output
470: 
471: Formats:
472:   css              CSS custom properties (:root { --token: value; })
473:   scss             SCSS variables ($token: value;)
474:   tailwind         Tailwind config extension object
475:   style-dictionary Style Dictionary JSON format
476:   tokens-studio    Tokens Studio JSON format
477:   json             Raw JSON with all metadata
478: 
479: Examples:
480:   # Extract tokens as CSS variables
481:   deno run --allow-read scripts/${SCRIPT_NAME}.ts styles.css --format css
482: 
483:   # Extract to Tailwind config
484:   deno run --allow-read scripts/${SCRIPT_NAME}.ts ./src --format tailwind
485: 
486:   # Extract to Style Dictionary format
487:   deno run --allow-read scripts/${SCRIPT_NAME}.ts ./src --format style-dictionary
488: 
489:   # Get raw JSON with unmapped values
490:   deno run --allow-read scripts/${SCRIPT_NAME}.ts styles.css --pretty
491: `);
492: }
493: 
494: 
495: 
496: async function main(args: string[]): Promise<void> {
497:   const parsed = parseArgs(args, {
498:     boolean: ["help", "version", "pretty", "output-css"],
499:     string: ["format"],
500:     alias: { h: "help", v: "version" },
501:     default: { format: "json", pretty: false },
502:   });
503: 
504:   if (parsed.help) {
505:     printHelp();
506:     Deno.exit(0);
507:   }
508: 
509:   if (parsed.version) {
510:     console.log(`${SCRIPT_NAME} v${VERSION}`);
511:     Deno.exit(0);
512:   }
513: 
514:   const input = parsed._[0] as string;
515: 
516:   if (!input) {
517:     console.error("Error: Input file or directory required");
518:     console.error("Use --help for usage information");
519:     Deno.exit(1);
520:   }
521: 
522:   const validFormats: OutputFormat[] = [
523:     "css",
524:     "scss",
525:     "tailwind",
526:     "style-dictionary",
527:     "tokens-studio",
528:     "json",
529:   ];
530: 
531:   if (!validFormats.includes(parsed.format as OutputFormat)) {
532:     console.error(`Error: Invalid format '${parsed.format}'`);
533:     console.error(`Valid formats: ${validFormats.join(", ")}`);
534:     Deno.exit(1);
535:   }
536: 
537:   const options: ExtractOptions = {
538:     input,
539:     format: parsed.format as OutputFormat,
540:     outputCss: parsed["output-css"],
541:     pretty: parsed.pretty,
542:   };
543: 
544:   try {
545:     const tokens = await extractTokens(options);
546:     console.log(formatOutput(tokens, options));
547:   } catch (error) {
548:     console.error(`Error: ${(error as Error).message}`);
549:     Deno.exit(1);
550:   }
551: }
552: 
553: 
554: 
555: if (import.meta.main) {
556:   main(Deno.args);
557: }
````

## File: design/guides/frontend-design2/scripts/generate-component.ts
````typescript
  1: #!/usr/bin/env -S deno run --allow-read --allow-write
  2: 
  3: 
  4: 
  5: 
  6: 
  7: 
  8: 
  9: 
 10: import { parseArgs } from "jsr:@std/cli@1.0.9/parse-args";
 11: import { resolve, join } from "jsr:@std/path@1.0.8";
 12: import { ensureDir } from "jsr:@std/fs@1.0.8/ensure-dir";
 13: 
 14: 
 15: const VERSION = "1.0.0";
 16: const SCRIPT_NAME = "generate-component";
 17: 
 18: type Framework = "react" | "vue" | "svelte" | "html";
 19: type Styling = "css" | "tailwind" | "css-modules" | "styled-components" | "emotion";
 20: type Aesthetic = "minimal" | "bold" | "organic" | "brutalist" | "glassmorphism" | "neumorphism";
 21: type Animation = "none" | "subtle" | "expressive";
 22: type ComponentType = "button" | "card" | "input" | "modal" | "navigation" | "hero" | "custom";
 23: 
 24: 
 25: export interface ComponentSpec {
 26:   name: string;
 27:   type: ComponentType;
 28:   framework: Framework;
 29:   styling: Styling;
 30:   aesthetic?: {
 31:     style?: Aesthetic;
 32:     animation?: Animation;
 33:     darkMode?: boolean;
 34:   };
 35:   tokens?: string;
 36:   props?: Record<string, { type: string; default?: string; required?: boolean }>;
 37:   slots?: string[];
 38:   variants?: string[];
 39: }
 40: 
 41: interface GenerateOptions {
 42:   specFile?: string;
 43:   name: string;
 44:   type: ComponentType;
 45:   framework: Framework;
 46:   styling: Styling;
 47:   aesthetic?: Aesthetic;
 48:   animation: Animation;
 49:   darkMode: boolean;
 50:   tokens?: string;
 51:   outputDir: string;
 52: }
 53: 
 54: 
 55: 
 56: const AESTHETIC_STYLES: Record<Aesthetic, Record<string, string>> = {
 57:   minimal: {
 58:     base: "border border-gray-200 bg-white text-gray-900",
 59:     hover: "hover:border-gray-300",
 60:     focus: "focus:outline-none focus:ring-2 focus:ring-gray-400 focus:ring-offset-2",
 61:     active: "active:bg-gray-50",
 62:     transition: "transition-colors duration-150",
 63:   },
 64:   bold: {
 65:     base: "bg-gradient-to-r from-purple-600 to-pink-600 text-white font-bold",
 66:     hover: "hover:from-purple-700 hover:to-pink-700 hover:scale-105",
 67:     focus: "focus:outline-none focus:ring-4 focus:ring-purple-300",
 68:     active: "active:scale-95",
 69:     transition: "transition-all duration-200 transform",
 70:   },
 71:   organic: {
 72:     base: "bg-amber-50 text-amber-900 border-2 border-amber-200 rounded-3xl",
 73:     hover: "hover:bg-amber-100 hover:border-amber-300",
 74:     focus: "focus:outline-none focus:ring-2 focus:ring-amber-400",
 75:     active: "active:bg-amber-200",
 76:     transition: "transition-all duration-300 ease-out",
 77:   },
 78:   brutalist: {
 79:     base: "bg-black text-white border-4 border-black font-mono uppercase tracking-wider",
 80:     hover: "hover:bg-white hover:text-black",
 81:     focus: "focus:outline-none focus:ring-0 focus:border-yellow-400",
 82:     active: "active:translate-x-1 active:translate-y-1",
 83:     transition: "transition-all duration-100",
 84:   },
 85:   glassmorphism: {
 86:     base: "bg-white/20 backdrop-blur-lg border border-white/30 text-white shadow-xl",
 87:     hover: "hover:bg-white/30",
 88:     focus: "focus:outline-none focus:ring-2 focus:ring-white/50",
 89:     active: "active:bg-white/40",
 90:     transition: "transition-all duration-200",
 91:   },
 92:   neumorphism: {
 93:     base: "bg-gray-100 text-gray-700 rounded-xl shadow-[8px_8px_16px_#d1d1d1,-8px_-8px_16px_#ffffff]",
 94:     hover: "hover:shadow-[4px_4px_8px_#d1d1d1,-4px_-4px_8px_#ffffff]",
 95:     focus: "focus:outline-none focus:shadow-[inset_4px_4px_8px_#d1d1d1,inset_-4px_-4px_8px_#ffffff]",
 96:     active: "active:shadow-[inset_4px_4px_8px_#d1d1d1,inset_-4px_-4px_8px_#ffffff]",
 97:     transition: "transition-shadow duration-200",
 98:   },
 99: };
100: 
101: const ANIMATION_STYLES: Record<Animation, string> = {
102:   none: "",
103:   subtle: "transition-all duration-200 ease-out",
104:   expressive: "transition-all duration-300 ease-out hover:scale-105 active:scale-95",
105: };
106: 
107: 
108: 
109: function getButtonTemplate(options: GenerateOptions): { styles: string; component: string } {
110:   const aesthetic = options.aesthetic || "minimal";
111:   const styles = AESTHETIC_STYLES[aesthetic];
112:   const animation = ANIMATION_STYLES[options.animation];
113: 
114:   const cssClasses = [
115:     "px-4 py-2 rounded-lg font-medium",
116:     styles.base,
117:     styles.hover,
118:     styles.focus,
119:     styles.active,
120:     animation || styles.transition,
121:   ].join(" ");
122: 
123:   if (options.styling === "tailwind") {
124:     return {
125:       styles: "",
126:       component: cssClasses,
127:     };
128:   }
129: 
130:   // CSS version
131:   const cssStyles = `
132: .btn {
133:   padding: 0.5rem 1rem;
134:   border-radius: 0.5rem;
135:   font-weight: 500;
136:   cursor: pointer;
137:   ${aesthetic === "minimal" ? `
138:   border: 1px solid #e5e7eb;
139:   background: white;
140:   color: #111827;
141:   ` : ""}
142:   ${aesthetic === "bold" ? `
143:   background: linear-gradient(to right, #9333ea, #ec4899);
144:   color: white;
145:   font-weight: 700;
146:   border: none;
147:   ` : ""}
148:   transition: all 0.2s ease-out;
149: }
150: 
151: .btn:hover {
152:   transform: translateY(-1px);
153: }
154: 
155: .btn:focus {
156:   outline: none;
157:   box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.5);
158: }
159: 
160: .btn:active {
161:   transform: translateY(0);
162: }
163: ${options.darkMode ? `
164: .dark .btn {
165:   background: #1f2937;
166:   color: white;
167:   border-color: #374151;
168: }
169: ` : ""}`;
170: 
171:   return { styles: cssStyles, component: "btn" };
172: }
173: 
174: function getCardTemplate(options: GenerateOptions): { styles: string; component: string } {
175:   const aesthetic = options.aesthetic || "minimal";
176: 
177:   if (options.styling === "tailwind") {
178:     const classes: Record<Aesthetic, string> = {
179:       minimal: "bg-white border border-gray-200 rounded-lg shadow-sm p-6",
180:       bold: "bg-gradient-to-br from-indigo-500 to-purple-600 text-white rounded-2xl p-8 shadow-2xl",
181:       organic: "bg-amber-50 border-2 border-amber-200 rounded-3xl p-8",
182:       brutalist: "bg-white border-4 border-black p-6",
183:       glassmorphism: "bg-white/20 backdrop-blur-lg border border-white/30 rounded-2xl p-6 shadow-xl",
184:       neumorphism: "bg-gray-100 rounded-2xl p-6 shadow-[8px_8px_16px_#d1d1d1,-8px_-8px_16px_#ffffff]",
185:     };
186:     return { styles: "", component: classes[aesthetic] };
187:   }
188: 
189:   const cssStyles = `
190: .card {
191:   padding: 1.5rem;
192:   border-radius: 0.5rem;
193:   background: white;
194:   border: 1px solid #e5e7eb;
195:   box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
196: }
197: 
198: .card-header {
199:   margin-bottom: 1rem;
200:   padding-bottom: 1rem;
201:   border-bottom: 1px solid #e5e7eb;
202: }
203: 
204: .card-body {
205:   color: #374151;
206: }
207: 
208: .card-footer {
209:   margin-top: 1rem;
210:   padding-top: 1rem;
211:   border-top: 1px solid #e5e7eb;
212: }
213: ${options.darkMode ? `
214: .dark .card {
215:   background: #1f2937;
216:   border-color: #374151;
217:   color: white;
218: }
219: ` : ""}`;
220: 
221:   return { styles: cssStyles, component: "card" };
222: }
223: 
224: function getInputTemplate(options: GenerateOptions): { styles: string; component: string } {
225:   if (options.styling === "tailwind") {
226:     return {
227:       styles: "",
228:       component: "w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent",
229:     };
230:   }
231: 
232:   const cssStyles = `
233: .input-wrapper {
234:   display: flex;
235:   flex-direction: column;
236:   gap: 0.5rem;
237: }
238: 
239: .input-label {
240:   font-size: 0.875rem;
241:   font-weight: 500;
242:   color: #374151;
243: }
244: 
245: .input {
246:   width: 100%;
247:   padding: 0.5rem 1rem;
248:   border: 1px solid #d1d5db;
249:   border-radius: 0.5rem;
250:   font-size: 1rem;
251:   transition: border-color 0.2s, box-shadow 0.2s;
252: }
253: 
254: .input:focus {
255:   outline: none;
256:   border-color: #3b82f6;
257:   box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
258: }
259: 
260: .input-error {
261:   border-color: #ef4444;
262: }
263: 
264: .input-error-message {
265:   font-size: 0.875rem;
266:   color: #ef4444;
267: }
268: ${options.darkMode ? `
269: .dark .input {
270:   background: #1f2937;
271:   border-color: #4b5563;
272:   color: white;
273: }
274: ` : ""}`;
275: 
276:   return { styles: cssStyles, component: "input" };
277: }
278: 
279: 
280: 
281: function generateReact(options: GenerateOptions, template: { styles: string; component: string }): string {
282:   const { name } = options;
283:   const propsInterface = `export interface ${name}Props {
284:   children?: React.ReactNode;
285:   className?: string;
286:   variant?: 'primary' | 'secondary' | 'ghost';
287:   size?: 'sm' | 'md' | 'lg';
288:   disabled?: boolean;
289:   onClick?: () => void;
290: }`;
291: 
292:   if (options.styling === "tailwind") {
293:     return `import React from 'react';
294: 
295: ${propsInterface}
296: 
297: const variants = {
298:   primary: '${template.component}',
299:   secondary: 'bg-gray-100 text-gray-900 hover:bg-gray-200',
300:   ghost: 'bg-transparent hover:bg-gray-100',
301: };
302: 
303: const sizes = {
304:   sm: 'px-3 py-1.5 text-sm',
305:   md: 'px-4 py-2 text-base',
306:   lg: 'px-6 py-3 text-lg',
307: };
308: 
309: export function ${name}({
310:   children,
311:   className = '',
312:   variant = 'primary',
313:   size = 'md',
314:   disabled = false,
315:   onClick,
316: }: ${name}Props) {
317:   return (
318:     <button
319:       className={\`\${variants[variant]} \${sizes[size]} \${className} \${disabled ? 'opacity-50 cursor-not-allowed' : ''}\`}
320:       disabled={disabled}
321:       onClick={onClick}
322:     >
323:       {children}
324:     </button>
325:   );
326: }
327: 
328: export default ${name};
329: `;
330:   }
331: 
332:   if (options.styling === "css-modules") {
333:     return `import React from 'react';
334: import styles from './${name}.module.css';
335: 
336: ${propsInterface}
337: 
338: export function ${name}({
339:   children,
340:   className = '',
341:   variant = 'primary',
342:   size = 'md',
343:   disabled = false,
344:   onClick,
345: }: ${name}Props) {
346:   const classes = [
347:     styles.${template.component},
348:     styles[variant],
349:     styles[size],
350:     disabled ? styles.disabled : '',
351:     className,
352:   ].filter(Boolean).join(' ');
353: 
354:   return (
355:     <button className={classes} disabled={disabled} onClick={onClick}>
356:       {children}
357:     </button>
358:   );
359: }
360: 
361: export default ${name};
362: `;
363:   }
364: 
365: 
366:   return `import React from 'react';
367: import './${name}.css';
368: 
369: ${propsInterface}
370: 
371: export function ${name}({
372:   children,
373:   className = '',
374:   variant = 'primary',
375:   size = 'md',
376:   disabled = false,
377:   onClick,
378: }: ${name}Props) {
379:   const classes = [
380:     '${template.component}',
381:     \`${template.component}--\${variant}\`,
382:     \`${template.component}--\${size}\`,
383:     disabled ? '${template.component}--disabled' : '',
384:     className,
385:   ].filter(Boolean).join(' ');
386: 
387:   return (
388:     <button className={classes} disabled={disabled} onClick={onClick}>
389:       {children}
390:     </button>
391:   );
392: }
393: 
394: export default ${name};
395: `;
396: }
397: 
398: function generateVue(options: GenerateOptions, template: { styles: string; component: string }): string {
399:   const { name } = options;
400: 
401:   if (options.styling === "tailwind") {
402:     return `<template>
403:   <button
404:     :class="[
405:       '${template.component}',
406:       variants[variant],
407:       sizes[size],
408:       { 'opacity-50 cursor-not-allowed': disabled }
409:     ]"
410:     :disabled="disabled"
411:     @click="$emit('click')"
412:   >
413:     <slot />
414:   </button>
415: </template>
416: 
417: <script setup lang="ts">
418: defineProps<{
419:   variant?: 'primary' | 'secondary' | 'ghost';
420:   size?: 'sm' | 'md' | 'lg';
421:   disabled?: boolean;
422: }>();
423: 
424: defineEmits<{
425:   click: [];
426: }>();
427: 
428: const variants = {
429:   primary: '',
430:   secondary: 'bg-gray-100 text-gray-900 hover:bg-gray-200',
431:   ghost: 'bg-transparent hover:bg-gray-100',
432: };
433: 
434: const sizes = {
435:   sm: 'px-3 py-1.5 text-sm',
436:   md: 'px-4 py-2 text-base',
437:   lg: 'px-6 py-3 text-lg',
438: };
439: </script>
440: `;
441:   }
442: 
443:   return `<template>
444:   <button
445:     :class="[
446:       '${template.component}',
447:       '${template.component}--' + variant,
448:       '${template.component}--' + size,
449:       { '${template.component}--disabled': disabled }
450:     ]"
451:     :disabled="disabled"
452:     @click="$emit('click')"
453:   >
454:     <slot />
455:   </button>
456: </template>
457: 
458: <script setup lang="ts">
459: defineProps<{
460:   variant?: 'primary' | 'secondary' | 'ghost';
461:   size?: 'sm' | 'md' | 'lg';
462:   disabled?: boolean;
463: }>();
464: 
465: defineEmits<{
466:   click: [];
467: }>();
468: </script>
469: 
470: <style scoped>
471: ${template.styles}
472: 
473: .${template.component}--secondary {
474:   background: #f3f4f6;
475:   color: #111827;
476: }
477: 
478: .${template.component}--ghost {
479:   background: transparent;
480:   border: none;
481: }
482: 
483: .${template.component}--sm {
484:   padding: 0.375rem 0.75rem;
485:   font-size: 0.875rem;
486: }
487: 
488: .${template.component}--lg {
489:   padding: 0.75rem 1.5rem;
490:   font-size: 1.125rem;
491: }
492: 
493: .${template.component}--disabled {
494:   opacity: 0.5;
495:   cursor: not-allowed;
496: }
497: </style>
498: `;
499: }
500: 
501: function generateSvelte(options: GenerateOptions, template: { styles: string; component: string }): string {
502:   const { name: _name } = options;
503: 
504:   if (options.styling === "tailwind") {
505:     return `<script lang="ts">
506:   export let variant: 'primary' | 'secondary' | 'ghost' = 'primary';
507:   export let size: 'sm' | 'md' | 'lg' = 'md';
508:   export let disabled = false;
509: 
510:   const variants = {
511:     primary: '${template.component}',
512:     secondary: 'bg-gray-100 text-gray-900 hover:bg-gray-200',
513:     ghost: 'bg-transparent hover:bg-gray-100',
514:   };
515: 
516:   const sizes = {
517:     sm: 'px-3 py-1.5 text-sm',
518:     md: 'px-4 py-2 text-base',
519:     lg: 'px-6 py-3 text-lg',
520:   };
521: </script>
522: 
523: <button
524:   class="{variants[variant]} {sizes[size]} {disabled ? 'opacity-50 cursor-not-allowed' : ''}"
525:   {disabled}
526:   on:click
527: >
528:   <slot />
529: </button>
530: `;
531:   }
532: 
533:   return `<script lang="ts">
534:   export let variant: 'primary' | 'secondary' | 'ghost' = 'primary';
535:   export let size: 'sm' | 'md' | 'lg' = 'md';
536:   export let disabled = false;
537: </script>
538: 
539: <button
540:   class="${template.component} ${template.component}--{variant} ${template.component}--{size}"
541:   class:${template.component}--disabled={disabled}
542:   {disabled}
543:   on:click
544: >
545:   <slot />
546: </button>
547: 
548: <style>
549: ${template.styles}
550: 
551: .${template.component}--secondary {
552:   background: #f3f4f6;
553:   color: #111827;
554: }
555: 
556: .${template.component}--ghost {
557:   background: transparent;
558:   border: none;
559: }
560: 
561: .${template.component}--sm {
562:   padding: 0.375rem 0.75rem;
563:   font-size: 0.875rem;
564: }
565: 
566: .${template.component}--lg {
567:   padding: 0.75rem 1.5rem;
568:   font-size: 1.125rem;
569: }
570: 
571: .${template.component}--disabled {
572:   opacity: 0.5;
573:   cursor: not-allowed;
574: }
575: </style>
576: `;
577: }
578: 
579: function generateHTML(options: GenerateOptions, template: { styles: string; component: string }): string {
580:   const { name } = options;
581: 
582:   if (options.styling === "tailwind") {
583:     return `<!-- ${name} Component -->
584: <!-- Add Tailwind CSS to your project for these styles to work -->
585: 
586: <button class="${template.component}">
587:   Button Text
588: </button>
589: 
590: <!-- Variants -->
591: <button class="${template.component}">Primary</button>
592: <button class="bg-gray-100 text-gray-900 hover:bg-gray-200 px-4 py-2 rounded-lg">Secondary</button>
593: <button class="bg-transparent hover:bg-gray-100 px-4 py-2 rounded-lg">Ghost</button>
594: `;
595:   }
596: 
597:   return `<!-- ${name} Component -->
598: <!DOCTYPE html>
599: <html lang="en">
600: <head>
601:   <meta charset="UTF-8">
602:   <meta name="viewport" content="width=device-width, initial-scale=1.0">
603:   <title>${name} Component</title>
604:   <style>
605: ${template.styles}
606: 
607:     .${template.component}--secondary {
608:       background: #f3f4f6;
609:       color: #111827;
610:     }
611: 
612:     .${template.component}--ghost {
613:       background: transparent;
614:       border: none;
615:     }
616: 
617:     .${template.component}--sm {
618:       padding: 0.375rem 0.75rem;
619:       font-size: 0.875rem;
620:     }
621: 
622:     .${template.component}--lg {
623:       padding: 0.75rem 1.5rem;
624:       font-size: 1.125rem;
625:     }
626: 
627:     .${template.component}--disabled {
628:       opacity: 0.5;
629:       cursor: not-allowed;
630:     }
631:   </style>
632: </head>
633: <body>
634:   <button class="${template.component}">Primary Button</button>
635:   <button class="${template.component} ${template.component}--secondary">Secondary Button</button>
636:   <button class="${template.component} ${template.component}--ghost">Ghost Button</button>
637: </body>
638: </html>
639: `;
640: }
641: 
642: 
643: 
644: function getFileExtension(framework: Framework, styling: Styling): string {
645:   switch (framework) {
646:     case "react":
647:       return styling === "styled-components" || styling === "emotion" ? "tsx" : "tsx";
648:     case "vue":
649:       return "vue";
650:     case "svelte":
651:       return "svelte";
652:     case "html":
653:       return "html";
654:     default:
655:       return "txt";
656:   }
657: }
658: 
659: 
660: 
661: export async function generateComponent(options: GenerateOptions): Promise<Map<string, string>> {
662:   const outputs = new Map<string, string>();
663: 
664: 
665:   let template: { styles: string; component: string };
666: 
667:   switch (options.type) {
668:     case "button":
669:       template = getButtonTemplate(options);
670:       break;
671:     case "card":
672:       template = getCardTemplate(options);
673:       break;
674:     case "input":
675:       template = getInputTemplate(options);
676:       break;
677:     default:
678:       template = getButtonTemplate(options);
679:   }
680: 
681: 
682:   let componentCode: string;
683: 
684:   switch (options.framework) {
685:     case "react":
686:       componentCode = generateReact(options, template);
687:       break;
688:     case "vue":
689:       componentCode = generateVue(options, template);
690:       break;
691:     case "svelte":
692:       componentCode = generateSvelte(options, template);
693:       break;
694:     case "html":
695:       componentCode = generateHTML(options, template);
696:       break;
697:     default:
698:       throw new Error(`Unknown framework: ${options.framework}`);
699:   }
700: 
701:   const ext = getFileExtension(options.framework, options.styling);
702:   const fileName = `${options.name}.${ext}`;
703:   outputs.set(fileName, componentCode);
704: 
705: 
706:   if (options.styling === "css" && template.styles && options.framework !== "html") {
707:     outputs.set(`${options.name}.css`, template.styles);
708:   }
709: 
710:   if (options.styling === "css-modules" && template.styles) {
711:     outputs.set(`${options.name}.module.css`, template.styles);
712:   }
713: 
714:   return outputs;
715: }
716: 
717: 
718: 
719: function printHelp(): void {
720:   console.log(`
721: ${SCRIPT_NAME} v${VERSION} - Component Template Generator
722: 
723: Generates component templates with design-focused styling
724: for multiple frameworks (React, Vue, Svelte, HTML).
725: 
726: Usage:
727:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts [options] <output-dir>
728: 
729: Arguments:
730:   <output-dir>         Directory for output files
731: 
732: Options:
733:   -h, --help           Show this help message
734:   -v, --version        Show version
735:   --spec <file>        JSON specification file
736:   --name <name>        Component name (PascalCase)
737:   --type <type>        Component type: button, card, input, modal, navigation, hero
738:   --framework <fw>     Framework: react, vue, svelte, html
739:   --styling <type>     Styling: css, tailwind, css-modules, styled-components, emotion
740:   --aesthetic <type>   Aesthetic: minimal, bold, organic, brutalist, glassmorphism, neumorphism
741:   --animation <level>  Animation: none, subtle, expressive
742:   --dark-mode          Include dark mode support
743:   --tokens <file>      Use design tokens file
744: 
745: Examples:
746:   # Generate React button with Tailwind
747:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts \\
748:     --name Button --framework react --styling tailwind --aesthetic bold ./components/
749: 
750:   # Generate Vue card with CSS modules
751:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts \\
752:     --name Card --type card --framework vue --styling css-modules ./components/
753: 
754:   # Generate Svelte input with minimal aesthetic
755:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts \\
756:     --name Input --type input --framework svelte --aesthetic minimal ./components/
757: 
758:   # Generate from spec file
759:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts \\
760:     --spec component-spec.json ./components/
761: `);
762: }
763: 
764: 
765: 
766: async function main(args: string[]): Promise<void> {
767:   const parsed = parseArgs(args, {
768:     boolean: ["help", "version", "dark-mode"],
769:     string: ["spec", "name", "type", "framework", "styling", "aesthetic", "animation", "tokens"],
770:     alias: { h: "help", v: "version" },
771:     default: {
772:       type: "button",
773:       framework: "react",
774:       styling: "css",
775:       animation: "subtle",
776:       "dark-mode": false,
777:     },
778:   });
779: 
780:   if (parsed.help) {
781:     printHelp();
782:     Deno.exit(0);
783:   }
784: 
785:   if (parsed.version) {
786:     console.log(`${SCRIPT_NAME} v${VERSION}`);
787:     Deno.exit(0);
788:   }
789: 
790:   const outputDir = parsed._[0] as string;
791: 
792:   if (!outputDir) {
793:     console.error("Error: Output directory required");
794:     console.error("Use --help for usage information");
795:     Deno.exit(1);
796:   }
797: 
798:   if (!parsed.spec && !parsed.name) {
799:     console.error("Error: Component name required (--name or --spec)");
800:     console.error("Use --help for usage information");
801:     Deno.exit(1);
802:   }
803: 
804:   const validFrameworks: Framework[] = ["react", "vue", "svelte", "html"];
805:   const validStyling: Styling[] = ["css", "tailwind", "css-modules", "styled-components", "emotion"];
806:   const validAesthetics: Aesthetic[] = ["minimal", "bold", "organic", "brutalist", "glassmorphism", "neumorphism"];
807:   const validTypes: ComponentType[] = ["button", "card", "input", "modal", "navigation", "hero", "custom"];
808:   const validAnimations: Animation[] = ["none", "subtle", "expressive"];
809: 
810:   if (!validFrameworks.includes(parsed.framework as Framework)) {
811:     console.error(`Error: Invalid framework '${parsed.framework}'`);
812:     console.error(`Valid frameworks: ${validFrameworks.join(", ")}`);
813:     Deno.exit(1);
814:   }
815: 
816:   if (!validStyling.includes(parsed.styling as Styling)) {
817:     console.error(`Error: Invalid styling '${parsed.styling}'`);
818:     console.error(`Valid styling options: ${validStyling.join(", ")}`);
819:     Deno.exit(1);
820:   }
821: 
822:   if (parsed.aesthetic && !validAesthetics.includes(parsed.aesthetic as Aesthetic)) {
823:     console.error(`Error: Invalid aesthetic '${parsed.aesthetic}'`);
824:     console.error(`Valid aesthetics: ${validAesthetics.join(", ")}`);
825:     Deno.exit(1);
826:   }
827: 
828:   if (!validTypes.includes(parsed.type as ComponentType)) {
829:     console.error(`Error: Invalid type '${parsed.type}'`);
830:     console.error(`Valid types: ${validTypes.join(", ")}`);
831:     Deno.exit(1);
832:   }
833: 
834:   if (!validAnimations.includes(parsed.animation as Animation)) {
835:     console.error(`Error: Invalid animation '${parsed.animation}'`);
836:     console.error(`Valid animations: ${validAnimations.join(", ")}`);
837:     Deno.exit(1);
838:   }
839: 
840:   const options: GenerateOptions = {
841:     specFile: parsed.spec,
842:     name: parsed.name || "Component",
843:     type: parsed.type as ComponentType,
844:     framework: parsed.framework as Framework,
845:     styling: parsed.styling as Styling,
846:     aesthetic: parsed.aesthetic as Aesthetic | undefined,
847:     animation: parsed.animation as Animation,
848:     darkMode: parsed["dark-mode"],
849:     tokens: parsed.tokens,
850:     outputDir,
851:   };
852: 
853:   try {
854:     const outputs = await generateComponent(options);
855:     const outPath = resolve(outputDir);
856: 
857:     await ensureDir(outPath);
858: 
859:     for (const [fileName, content] of outputs) {
860:       const filePath = join(outPath, fileName);
861:       await Deno.writeTextFile(filePath, content);
862:       console.log(`Generated: ${filePath}`);
863:     }
864: 
865:     console.log(`\nSuccessfully generated ${outputs.size} file(s)`);
866:   } catch (error) {
867:     console.error(`Error: ${(error as Error).message}`);
868:     Deno.exit(1);
869:   }
870: }
871: 
872: 
873: 
874: if (import.meta.main) {
875:   main(Deno.args);
876: }
````

## File: design/guides/frontend-design2/scripts/generate-palette.ts
````typescript
  1: #!/usr/bin/env -S deno run --allow-read --allow-write
  2: 
  3: 
  4: 
  5: 
  6: 
  7: 
  8: 
  9: 
 10: import { parseArgs } from "jsr:@std/cli@1.0.9/parse-args";
 11: import { resolve } from "jsr:@std/path@1.0.8";
 12: 
 13: 
 14: const VERSION = "1.0.0";
 15: const SCRIPT_NAME = "generate-palette";
 16: 
 17: type Theme = "warm" | "cool" | "neutral" | "vibrant" | "muted" | "dark" | "light";
 18: type Style = "minimalist" | "bold" | "organic" | "corporate" | "playful";
 19: type OutputFormat = "css" | "scss" | "tailwind" | "tokens" | "json";
 20: 
 21: 
 22: export interface PaletteSpec {
 23:   seedColors?: {
 24:     primary?: string;
 25:     secondary?: string;
 26:     accent?: string;
 27:   };
 28:   theme?: Theme;
 29:   style?: Style;
 30:   generateShades?: boolean;
 31:   generateSemantics?: boolean;
 32:   contrastTarget?: "AA" | "AAA";
 33:   outputFormat: OutputFormat;
 34: }
 35: 
 36: export interface GeneratedPalette {
 37:   primary: Record<string, string>;
 38:   secondary?: Record<string, string>;
 39:   accent?: Record<string, string>;
 40:   neutral: Record<string, string>;
 41:   semantic?: {
 42:     success: Record<string, string>;
 43:     warning: Record<string, string>;
 44:     error: Record<string, string>;
 45:     info: Record<string, string>;
 46:   };
 47: }
 48: 
 49: interface GenerateOptions {
 50:   specFile?: string;
 51:   seed?: string;
 52:   theme?: Theme;
 53:   style?: Style;
 54:   shades: boolean;
 55:   semantic: boolean;
 56:   contrast: "AA" | "AAA";
 57:   format: OutputFormat;
 58:   output?: string;
 59: }
 60: 
 61: 
 62: 
 63: interface HSL {
 64:   h: number;
 65:   s: number;
 66:   l: number;
 67: }
 68: 
 69: interface RGB {
 70:   r: number;
 71:   g: number;
 72:   b: number;
 73: }
 74: 
 75: function hexToRgb(hex: string): RGB {
 76:   const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
 77:   if (!result) {
 78: 
 79:     const short = /^#?([a-f\d])([a-f\d])([a-f\d])$/i.exec(hex);
 80:     if (short) {
 81:       return {
 82:         r: parseInt(short[1] + short[1], 16),
 83:         g: parseInt(short[2] + short[2], 16),
 84:         b: parseInt(short[3] + short[3], 16),
 85:       };
 86:     }
 87:     throw new Error(`Invalid hex color: ${hex}`);
 88:   }
 89:   return {
 90:     r: parseInt(result[1], 16),
 91:     g: parseInt(result[2], 16),
 92:     b: parseInt(result[3], 16),
 93:   };
 94: }
 95: 
 96: function rgbToHex(rgb: RGB): string {
 97:   const toHex = (n: number) =>
 98:     Math.round(Math.max(0, Math.min(255, n)))
 99:       .toString(16)
100:       .padStart(2, "0");
101:   return `#${toHex(rgb.r)}${toHex(rgb.g)}${toHex(rgb.b)}`;
102: }
103: 
104: function rgbToHsl(rgb: RGB): HSL {
105:   const r = rgb.r / 255;
106:   const g = rgb.g / 255;
107:   const b = rgb.b / 255;
108: 
109:   const max = Math.max(r, g, b);
110:   const min = Math.min(r, g, b);
111:   const l = (max + min) / 2;
112: 
113:   if (max === min) {
114:     return { h: 0, s: 0, l };
115:   }
116: 
117:   const d = max - min;
118:   const s = l > 0.5 ? d / (2 - max - min) : d / (max + min);
119: 
120:   let h = 0;
121:   switch (max) {
122:     case r:
123:       h = ((g - b) / d + (g < b ? 6 : 0)) / 6;
124:       break;
125:     case g:
126:       h = ((b - r) / d + 2) / 6;
127:       break;
128:     case b:
129:       h = ((r - g) / d + 4) / 6;
130:       break;
131:   }
132: 
133:   return { h: h * 360, s, l };
134: }
135: 
136: function hslToRgb(hsl: HSL): RGB {
137:   const { h, s, l } = hsl;
138: 
139:   if (s === 0) {
140:     const gray = Math.round(l * 255);
141:     return { r: gray, g: gray, b: gray };
142:   }
143: 
144:   const hue2rgb = (p: number, q: number, t: number) => {
145:     if (t < 0) t += 1;
146:     if (t > 1) t -= 1;
147:     if (t < 1 / 6) return p + (q - p) * 6 * t;
148:     if (t < 1 / 2) return q;
149:     if (t < 2 / 3) return p + (q - p) * (2 / 3 - t) * 6;
150:     return p;
151:   };
152: 
153:   const q = l < 0.5 ? l * (1 + s) : l + s - l * s;
154:   const p = 2 * l - q;
155:   const hNorm = h / 360;
156: 
157:   return {
158:     r: Math.round(hue2rgb(p, q, hNorm + 1 / 3) * 255),
159:     g: Math.round(hue2rgb(p, q, hNorm) * 255),
160:     b: Math.round(hue2rgb(p, q, hNorm - 1 / 3) * 255),
161:   };
162: }
163: 
164: function adjustHsl(hex: string, hDelta: number, sDelta: number, lDelta: number): string {
165:   const rgb = hexToRgb(hex);
166:   const hsl = rgbToHsl(rgb);
167: 
168:   hsl.h = (hsl.h + hDelta + 360) % 360;
169:   hsl.s = Math.max(0, Math.min(1, hsl.s + sDelta));
170:   hsl.l = Math.max(0, Math.min(1, hsl.l + lDelta));
171: 
172:   return rgbToHex(hslToRgb(hsl));
173: }
174: 
175: 
176: 
177: function generateShadeScale(baseColor: string): Record<string, string> {
178:   const rgb = hexToRgb(baseColor);
179:   const hsl = rgbToHsl(rgb);
180: 
181:   const shades: Record<string, string> = {};
182: 
183: 
184:   const levels = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950];
185:   const baseLightness = hsl.l;
186: 
187:   for (const level of levels) {
188: 
189:     let targetL: number;
190:     if (level <= 500) {
191: 
192:       targetL = baseLightness + ((1 - baseLightness) * (500 - level)) / 500 * 0.9;
193:     } else {
194: 
195:       targetL = baseLightness - (baseLightness * (level - 500)) / 500 * 0.9;
196:     }
197: 
198: 
199:     const satAdjust = level >= 300 && level <= 700 ? 0.05 : -0.05;
200: 
201:     const newHsl = {
202:       h: hsl.h,
203:       s: Math.max(0, Math.min(1, hsl.s + satAdjust)),
204:       l: Math.max(0.03, Math.min(0.97, targetL)),
205:     };
206: 
207:     shades[level.toString()] = rgbToHex(hslToRgb(newHsl));
208:   }
209: 
210:   return shades;
211: }
212: 
213: 
214: 
215: function generateThemeColors(theme: Theme): { primary: string; hueShift: number } {
216:   const themeSeeds: Record<Theme, { primary: string; hueShift: number }> = {
217:     warm: { primary: "#e07020", hueShift: 30 },
218:     cool: { primary: "#2563eb", hueShift: -20 },
219:     neutral: { primary: "#64748b", hueShift: 0 },
220:     vibrant: { primary: "#8b5cf6", hueShift: 40 },
221:     muted: { primary: "#78716c", hueShift: 15 },
222:     dark: { primary: "#1e293b", hueShift: 10 },
223:     light: { primary: "#f1f5f9", hueShift: 5 },
224:   };
225: 
226:   return themeSeeds[theme];
227: }
228: 
229: function applyStyle(color: string, style?: Style): string {
230:   if (!style) return color;
231: 
232:   const adjustments: Record<Style, { h: number; s: number; l: number }> = {
233:     minimalist: { h: 0, s: -0.2, l: 0.1 },
234:     bold: { h: 0, s: 0.15, l: -0.05 },
235:     organic: { h: 15, s: -0.1, l: 0.05 },
236:     corporate: { h: 0, s: -0.1, l: 0 },
237:     playful: { h: 10, s: 0.1, l: 0.05 },
238:   };
239: 
240:   const adj = adjustments[style];
241:   return adjustHsl(color, adj.h, adj.s, adj.l);
242: }
243: 
244: 
245: 
246: function generateSemanticColors(): GeneratedPalette["semantic"] {
247:   return {
248:     success: generateShadeScale("#22c55e"),
249:     warning: generateShadeScale("#f59e0b"),
250:     error: generateShadeScale("#ef4444"),
251:     info: generateShadeScale("#3b82f6"),
252:   };
253: }
254: 
255: 
256: 
257: function generateNeutralScale(primary: string): Record<string, string> {
258:   const rgb = hexToRgb(primary);
259:   const hsl = rgbToHsl(rgb);
260: 
261: 
262:   const neutralHsl: HSL = {
263:     h: hsl.h,
264:     s: 0.05,
265:     l: 0.5,
266:   };
267: 
268:   const base = rgbToHex(hslToRgb(neutralHsl));
269:   return generateShadeScale(base);
270: }
271: 
272: 
273: 
274: function generateSecondaryColor(primary: string): string {
275: 
276:   return adjustHsl(primary, 30, 0, 0);
277: }
278: 
279: function generateAccentColor(primary: string): string {
280: 
281:   return adjustHsl(primary, 180, 0.1, 0.05);
282: }
283: 
284: 
285: 
286: export async function generatePalette(options: GenerateOptions): Promise<GeneratedPalette> {
287:   let spec: PaletteSpec;
288: 
289:   if (options.specFile) {
290:     const specContent = await Deno.readTextFile(resolve(options.specFile));
291:     spec = JSON.parse(specContent);
292:   } else {
293:     spec = {
294:       seedColors: options.seed ? { primary: options.seed } : undefined,
295:       theme: options.theme,
296:       style: options.style,
297:       generateShades: options.shades,
298:       generateSemantics: options.semantic,
299:       contrastTarget: options.contrast,
300:       outputFormat: options.format,
301:     };
302:   }
303: 
304: 
305:   let primaryColor: string;
306: 
307:   if (spec.seedColors?.primary) {
308:     primaryColor = spec.seedColors.primary;
309:   } else if (spec.theme) {
310:     primaryColor = generateThemeColors(spec.theme).primary;
311:   } else {
312:     primaryColor = "#2563eb";
313:   }
314: 
315: 
316:   if (spec.style) {
317:     primaryColor = applyStyle(primaryColor, spec.style);
318:   }
319: 
320: 
321:   const palette: GeneratedPalette = {
322:     primary: spec.generateShades
323:       ? generateShadeScale(primaryColor)
324:       : { DEFAULT: primaryColor },
325:     neutral: generateNeutralScale(primaryColor),
326:   };
327: 
328: 
329:   const secondaryColor = spec.seedColors?.secondary || generateSecondaryColor(primaryColor);
330:   if (spec.style) {
331:     palette.secondary = spec.generateShades
332:       ? generateShadeScale(applyStyle(secondaryColor, spec.style))
333:       : { DEFAULT: applyStyle(secondaryColor, spec.style) };
334:   } else {
335:     palette.secondary = spec.generateShades
336:       ? generateShadeScale(secondaryColor)
337:       : { DEFAULT: secondaryColor };
338:   }
339: 
340: 
341:   const accentColor = spec.seedColors?.accent || generateAccentColor(primaryColor);
342:   if (spec.style) {
343:     palette.accent = spec.generateShades
344:       ? generateShadeScale(applyStyle(accentColor, spec.style))
345:       : { DEFAULT: applyStyle(accentColor, spec.style) };
346:   } else {
347:     palette.accent = spec.generateShades
348:       ? generateShadeScale(accentColor)
349:       : { DEFAULT: accentColor };
350:   }
351: 
352: 
353:   if (spec.generateSemantics) {
354:     palette.semantic = generateSemanticColors();
355:   }
356: 
357:   return palette;
358: }
359: 
360: 
361: 
362: function formatAsCSS(palette: GeneratedPalette): string {
363:   const lines: string[] = [
364:     "/* Color Palette - Generated by generate-palette */",
365:     "",
366:     ":root {",
367:   ];
368: 
369:   const formatColor = (name: string, colors: Record<string, string>) => {
370:     for (const [shade, hex] of Object.entries(colors)) {
371:       if (shade === "DEFAULT") {
372:         lines.push(`  --color-${name}: ${hex};`);
373:       } else {
374:         lines.push(`  --color-${name}-${shade}: ${hex};`);
375:       }
376:     }
377:   };
378: 
379:   formatColor("primary", palette.primary);
380:   lines.push("");
381:   if (palette.secondary) formatColor("secondary", palette.secondary);
382:   lines.push("");
383:   if (palette.accent) formatColor("accent", palette.accent);
384:   lines.push("");
385:   formatColor("neutral", palette.neutral);
386: 
387:   if (palette.semantic) {
388:     lines.push("");
389:     lines.push("  ");
390:     formatColor("success", palette.semantic.success);
391:     formatColor("warning", palette.semantic.warning);
392:     formatColor("error", palette.semantic.error);
393:     formatColor("info", palette.semantic.info);
394:   }
395: 
396:   lines.push("}");
397:   return lines.join("\n");
398: }
399: 
400: function formatAsSCSS(palette: GeneratedPalette): string {
401:   const lines: string[] = ["// Color Palette - Generated by generate-palette", ""];
402: 
403:   const formatColor = (name: string, colors: Record<string, string>) => {
404:     for (const [shade, hex] of Object.entries(colors)) {
405:       if (shade === "DEFAULT") {
406:         lines.push(`$color-${name}: ${hex};`);
407:       } else {
408:         lines.push(`$color-${name}-${shade}: ${hex};`);
409:       }
410:     }
411:   };
412: 
413:   formatColor("primary", palette.primary);
414:   lines.push("");
415:   if (palette.secondary) formatColor("secondary", palette.secondary);
416:   lines.push("");
417:   if (palette.accent) formatColor("accent", palette.accent);
418:   lines.push("");
419:   formatColor("neutral", palette.neutral);
420: 
421:   if (palette.semantic) {
422:     lines.push("");
423:     lines.push("
424:     formatColor("success", palette.semantic.success);
425:     formatColor("warning", palette.semantic.warning);
426:     formatColor("error", palette.semantic.error);
427:     formatColor("info", palette.semantic.info);
428:   }
429: 
430:   return lines.join("\n");
431: }
432: 
433: function formatAsTailwind(palette: GeneratedPalette): string {
434:   const config: Record<string, unknown> = {
435:     primary: palette.primary,
436:     secondary: palette.secondary,
437:     accent: palette.accent,
438:     neutral: palette.neutral,
439:   };
440: 
441:   if (palette.semantic) {
442:     Object.assign(config, {
443:       success: palette.semantic.success,
444:       warning: palette.semantic.warning,
445:       error: palette.semantic.error,
446:       info: palette.semantic.info,
447:     });
448:   }
449: 
450:   return `// Tailwind Color Config - Generated by generate-palette
451: // Add to tailwind.config.js theme.extend.colors
452: 
453: module.exports = {
454:   theme: {
455:     extend: {
456:       colors: ${JSON.stringify(config, null, 8).replace(/"([^"]+)":/g, "$1:")}
457:     }
458:   }
459: };`;
460: }
461: 
462: function formatAsTokens(palette: GeneratedPalette): string {
463:   const tokens: Record<string, unknown> = {
464:     color: {
465:       primary: {},
466:       secondary: {},
467:       accent: {},
468:       neutral: {},
469:     },
470:   };
471: 
472:   const formatTokens = (name: string, colors: Record<string, string>) => {
473:     for (const [shade, hex] of Object.entries(colors)) {
474:       (tokens.color as Record<string, Record<string, unknown>>)[name][shade] = {
475:         value: hex,
476:         type: "color",
477:       };
478:     }
479:   };
480: 
481:   formatTokens("primary", palette.primary);
482:   if (palette.secondary) formatTokens("secondary", palette.secondary);
483:   if (palette.accent) formatTokens("accent", palette.accent);
484:   formatTokens("neutral", palette.neutral);
485: 
486:   if (palette.semantic) {
487:     (tokens.color as Record<string, unknown>).semantic = {};
488:     for (const [name, colors] of Object.entries(palette.semantic)) {
489:       (tokens.color as Record<string, Record<string, unknown>>).semantic[name] = {};
490:       for (const [shade, hex] of Object.entries(colors)) {
491:         ((tokens.color as Record<string, Record<string, unknown>>).semantic[name] as Record<string, unknown>)[shade] = {
492:           value: hex,
493:           type: "color",
494:         };
495:       }
496:     }
497:   }
498: 
499:   return JSON.stringify(tokens, null, 2);
500: }
501: 
502: function formatOutput(palette: GeneratedPalette, format: OutputFormat): string {
503:   switch (format) {
504:     case "css":
505:       return formatAsCSS(palette);
506:     case "scss":
507:       return formatAsSCSS(palette);
508:     case "tailwind":
509:       return formatAsTailwind(palette);
510:     case "tokens":
511:       return formatAsTokens(palette);
512:     case "json":
513:     default:
514:       return JSON.stringify(palette, null, 2);
515:   }
516: }
517: 
518: 
519: 
520: function printHelp(): void {
521:   console.log(`
522: ${SCRIPT_NAME} v${VERSION} - Color Palette Generator
523: 
524: Generates cohesive color palettes from seed colors or themes,
525: with shade scales and semantic color variants.
526: 
527: Usage:
528:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts [options] [output]
529: 
530: Arguments:
531:   [output]             Output file path (optional, prints to stdout if omitted)
532: 
533: Options:
534:   -h, --help           Show this help message
535:   -v, --version        Show version
536:   --spec <file>        JSON specification file
537:   --seed <color>       Primary seed color (hex)
538:   --theme <type>       Theme: warm, cool, neutral, vibrant, muted, dark, light
539:   --style <type>       Style: minimalist, bold, organic, corporate, playful
540:   --shades             Generate 50-950 shade scale
541:   --semantic           Generate semantic colors (success, warning, error, info)
542:   --contrast <level>   Target contrast: AA (default), AAA
543:   --format <type>      Output: css, scss, tailwind, tokens, json (default: css)
544: 
545: Examples:
546:   # Generate from seed color with shades
547:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts --seed "#2563eb" --shades
548: 
549:   # Generate warm theme with semantic colors
550:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts --theme warm --semantic --format css
551: 
552:   # Generate from spec file
553:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts --spec palette-spec.json palette.css
554: 
555:   # Generate Tailwind config
556:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts --seed "#8b5cf6" --shades --format tailwind
557: `);
558: }
559: 
560: 
561: 
562: async function main(args: string[]): Promise<void> {
563:   const parsed = parseArgs(args, {
564:     boolean: ["help", "version", "shades", "semantic"],
565:     string: ["spec", "seed", "theme", "style", "contrast", "format"],
566:     alias: { h: "help", v: "version" },
567:     default: { contrast: "AA", format: "css", shades: false, semantic: false },
568:   });
569: 
570:   if (parsed.help) {
571:     printHelp();
572:     Deno.exit(0);
573:   }
574: 
575:   if (parsed.version) {
576:     console.log(`${SCRIPT_NAME} v${VERSION}`);
577:     Deno.exit(0);
578:   }
579: 
580:   const validThemes: Theme[] = ["warm", "cool", "neutral", "vibrant", "muted", "dark", "light"];
581:   const validStyles: Style[] = ["minimalist", "bold", "organic", "corporate", "playful"];
582:   const validFormats: OutputFormat[] = ["css", "scss", "tailwind", "tokens", "json"];
583: 
584:   if (parsed.theme && !validThemes.includes(parsed.theme as Theme)) {
585:     console.error(`Error: Invalid theme '${parsed.theme}'`);
586:     console.error(`Valid themes: ${validThemes.join(", ")}`);
587:     Deno.exit(1);
588:   }
589: 
590:   if (parsed.style && !validStyles.includes(parsed.style as Style)) {
591:     console.error(`Error: Invalid style '${parsed.style}'`);
592:     console.error(`Valid styles: ${validStyles.join(", ")}`);
593:     Deno.exit(1);
594:   }
595: 
596:   if (!validFormats.includes(parsed.format as OutputFormat)) {
597:     console.error(`Error: Invalid format '${parsed.format}'`);
598:     console.error(`Valid formats: ${validFormats.join(", ")}`);
599:     Deno.exit(1);
600:   }
601: 
602:   if (!parsed.spec && !parsed.seed && !parsed.theme) {
603:     console.error("Error: Provide --spec, --seed, or --theme");
604:     console.error("Use --help for usage information");
605:     Deno.exit(1);
606:   }
607: 
608:   const options: GenerateOptions = {
609:     specFile: parsed.spec,
610:     seed: parsed.seed,
611:     theme: parsed.theme as Theme | undefined,
612:     style: parsed.style as Style | undefined,
613:     shades: parsed.shades,
614:     semantic: parsed.semantic,
615:     contrast: parsed.contrast as "AA" | "AAA",
616:     format: parsed.format as OutputFormat,
617:     output: parsed._[0] as string | undefined,
618:   };
619: 
620:   try {
621:     const palette = await generatePalette(options);
622:     const output = formatOutput(palette, options.format);
623: 
624:     if (options.output) {
625:       await Deno.writeTextFile(resolve(options.output), output);
626:       console.log(`Palette written to: ${options.output}`);
627:     } else {
628:       console.log(output);
629:     }
630:   } catch (error) {
631:     console.error(`Error: ${(error as Error).message}`);
632:     Deno.exit(1);
633:   }
634: }
635: 
636: 
637: 
638: if (import.meta.main) {
639:   main(Deno.args);
640: }
````

## File: design/guides/frontend-design2/scripts/generate-tokens.ts
````typescript
  1: #!/usr/bin/env -S deno run --allow-read --allow-write
  2: 
  3: 
  4: 
  5: 
  6: 
  7: 
  8: 
  9: 
 10: import { parseArgs } from "jsr:@std/cli@1.0.9/parse-args";
 11: import { resolve, join } from "jsr:@std/path@1.0.8";
 12: import { ensureDir } from "jsr:@std/fs@1.0.8/ensure-dir";
 13: 
 14: 
 15: const VERSION = "1.0.0";
 16: const SCRIPT_NAME = "generate-tokens";
 17: 
 18: type OutputFormat = "css" | "scss" | "json" | "js" | "ts" | "tailwind" | "style-dictionary";
 19: 
 20: 
 21: export interface TokenSpec {
 22:   name: string;
 23:   description?: string;
 24:   tokens: {
 25:     color?: Record<string, string | Record<string, string>>;
 26:     spacing?: Record<string, string>;
 27:     typography?: {
 28:       fontFamilies?: Record<string, string>;
 29:       fontSizes?: Record<string, string>;
 30:       fontWeights?: Record<string, number>;
 31:       lineHeights?: Record<string, string>;
 32:       letterSpacing?: Record<string, string>;
 33:     };
 34:     shadow?: Record<string, string>;
 35:     border?: {
 36:       radius?: Record<string, string>;
 37:       width?: Record<string, string>;
 38:     };
 39:     animation?: {
 40:       duration?: Record<string, string>;
 41:       easing?: Record<string, string>;
 42:     };
 43:     zIndex?: Record<string, number>;
 44:   };
 45:   outputFormats: OutputFormat[];
 46: }
 47: 
 48: interface GenerateOptions {
 49:   specFile: string;
 50:   outputDir: string;
 51: }
 52: 
 53: 
 54: 
 55: function flattenTokens(
 56:   obj: Record<string, unknown>,
 57:   prefix = ""
 58: ): Record<string, string | number> {
 59:   const result: Record<string, string | number> = {};
 60: 
 61:   for (const [key, value] of Object.entries(obj)) {
 62:     const newKey = prefix ? `${prefix}-${key}` : key;
 63: 
 64:     if (typeof value === "object" && value !== null && !Array.isArray(value)) {
 65:       Object.assign(result, flattenTokens(value as Record<string, unknown>, newKey));
 66:     } else if (typeof value === "string" || typeof value === "number") {
 67:       result[newKey] = value;
 68:     }
 69:   }
 70: 
 71:   return result;
 72: }
 73: 
 74: 
 75: 
 76: function generateCSS(spec: TokenSpec): string {
 77:   const lines: string[] = [
 78:     `/* ${spec.name} Design Tokens */`,
 79:     `/* ${spec.description || "Generated by generate-tokens"} */`,
 80:     "",
 81:     ":root {",
 82:   ];
 83: 
 84:   const allTokens = flattenTokens(spec.tokens);
 85: 
 86:   // Group by category
 87:   const categories = new Map<string, Record<string, string | number>>();
 88: 
 89:   for (const [key, value] of Object.entries(allTokens)) {
 90:     const category = key.split("-")[0];
 91:     if (!categories.has(category)) {
 92:       categories.set(category, {});
 93:     }
 94:     categories.get(category)![key] = value;
 95:   }
 96: 
 97:   for (const [category, tokens] of categories) {
 98:     lines.push(`  /* ${category} */`);
 99:     for (const [key, value] of Object.entries(tokens)) {
100:       lines.push(`  --${key}: ${value};`);
101:     }
102:     lines.push("");
103:   }
104: 
105:   lines.push("}");
106:   return lines.join("\n");
107: }
108: 
109: function generateSCSS(spec: TokenSpec): string {
110:   const lines: string[] = [
111:     `// ${spec.name} Design Tokens`,
112:     `// ${spec.description || "Generated by generate-tokens"}`,
113:     "",
114:   ];
115: 
116:   const allTokens = flattenTokens(spec.tokens);
117: 
118:   // Group by category
119:   const categories = new Map<string, Record<string, string | number>>();
120: 
121:   for (const [key, value] of Object.entries(allTokens)) {
122:     const category = key.split("-")[0];
123:     if (!categories.has(category)) {
124:       categories.set(category, {});
125:     }
126:     categories.get(category)![key] = value;
127:   }
128: 
129:   for (const [category, tokens] of categories) {
130:     lines.push(`// ${category}`);
131:     for (const [key, value] of Object.entries(tokens)) {
132:       const scssKey = key.replace(/-/g, "_");
133:       lines.push(`$${scssKey}: ${value};`);
134:     }
135:     lines.push("");
136:   }
137: 
138:   // Generate maps
139:   lines.push("
140:   for (const [category, tokens] of categories) {
141:     const mapName = category.replace(/-/g, "_");
142:     lines.push(`$${mapName}_tokens: (`);
143:     for (const [key, value] of Object.entries(tokens)) {
144:       const shortKey = key.replace(`${category}-`, "");
145:       lines.push(`  '${shortKey}': ${value},`);
146:     }
147:     lines.push(");");
148:     lines.push("");
149:   }
150: 
151:   return lines.join("\n");
152: }
153: 
154: function generateJSON(spec: TokenSpec): string {
155:   const output = {
156:     name: spec.name,
157:     description: spec.description,
158:     tokens: spec.tokens,
159:   };
160:   return JSON.stringify(output, null, 2);
161: }
162: 
163: function generateJS(spec: TokenSpec): string {
164:   const lines: string[] = [
165:     `/**`,
166:     ` * ${spec.name} Design Tokens`,
167:     ` * ${spec.description || "Generated by generate-tokens"}`,
168:     ` */`,
169:     "",
170:     "export const tokens = " + JSON.stringify(spec.tokens, null, 2) + ";",
171:     "",
172:     "
173:     "export const flatTokens = " + JSON.stringify(flattenTokens(spec.tokens), null, 2) + ";",
174:     "",
175:     "export default tokens;",
176:   ];
177: 
178:   return lines.join("\n");
179: }
180: 
181: function generateTS(spec: TokenSpec): string {
182:   const lines: string[] = [
183:     `/**`,
184:     ` * ${spec.name} Design Tokens`,
185:     ` * ${spec.description || "Generated by generate-tokens"}`,
186:     ` */`,
187:     "",
188:   ];
189: 
190:   // Generate type definitions
191:   lines.push("export interface DesignTokens {");
192: 
193:   if (spec.tokens.color) {
194:     lines.push("  color: {");
195:     for (const [key, value] of Object.entries(spec.tokens.color)) {
196:       if (typeof value === "string") {
197:         lines.push(`    ${key}: string;`);
198:       } else {
199:         lines.push(`    ${key}: Record<string, string>;`);
200:       }
201:     }
202:     lines.push("  };");
203:   }
204: 
205:   if (spec.tokens.spacing) {
206:     lines.push("  spacing: Record<string, string>;");
207:   }
208: 
209:   if (spec.tokens.typography) {
210:     lines.push("  typography: {");
211:     if (spec.tokens.typography.fontFamilies) {
212:       lines.push("    fontFamilies: Record<string, string>;");
213:     }
214:     if (spec.tokens.typography.fontSizes) {
215:       lines.push("    fontSizes: Record<string, string>;");
216:     }
217:     if (spec.tokens.typography.fontWeights) {
218:       lines.push("    fontWeights: Record<string, number>;");
219:     }
220:     if (spec.tokens.typography.lineHeights) {
221:       lines.push("    lineHeights: Record<string, string>;");
222:     }
223:     if (spec.tokens.typography.letterSpacing) {
224:       lines.push("    letterSpacing: Record<string, string>;");
225:     }
226:     lines.push("  };");
227:   }
228: 
229:   if (spec.tokens.shadow) {
230:     lines.push("  shadow: Record<string, string>;");
231:   }
232: 
233:   if (spec.tokens.border) {
234:     lines.push("  border: {");
235:     if (spec.tokens.border.radius) {
236:       lines.push("    radius: Record<string, string>;");
237:     }
238:     if (spec.tokens.border.width) {
239:       lines.push("    width: Record<string, string>;");
240:     }
241:     lines.push("  };");
242:   }
243: 
244:   if (spec.tokens.animation) {
245:     lines.push("  animation: {");
246:     if (spec.tokens.animation.duration) {
247:       lines.push("    duration: Record<string, string>;");
248:     }
249:     if (spec.tokens.animation.easing) {
250:       lines.push("    easing: Record<string, string>;");
251:     }
252:     lines.push("  };");
253:   }
254: 
255:   if (spec.tokens.zIndex) {
256:     lines.push("  zIndex: Record<string, number>;");
257:   }
258: 
259:   lines.push("}");
260:   lines.push("");
261: 
262:   // Generate the token object
263:   lines.push("export const tokens: DesignTokens = " + JSON.stringify(spec.tokens, null, 2) + " as const;");
264:   lines.push("");
265: 
266:   // Generate flattened tokens with type
267:   lines.push("export type FlatToken = string | number;");
268:   lines.push("export const flatTokens: Record<string, FlatToken> = " + JSON.stringify(flattenTokens(spec.tokens), null, 2) + ";");
269:   lines.push("");
270:   lines.push("export default tokens;");
271: 
272:   return lines.join("\n");
273: }
274: 
275: function generateTailwind(spec: TokenSpec): string {
276:   const config: Record<string, unknown> = {};
277: 
278:   if (spec.tokens.color) {
279:     config.colors = spec.tokens.color;
280:   }
281: 
282:   if (spec.tokens.spacing) {
283:     config.spacing = spec.tokens.spacing;
284:   }
285: 
286:   if (spec.tokens.typography) {
287:     if (spec.tokens.typography.fontFamilies) {
288:       config.fontFamily = {};
289:       for (const [key, value] of Object.entries(spec.tokens.typography.fontFamilies)) {
290:         (config.fontFamily as Record<string, string[]>)[key] = [value];
291:       }
292:     }
293:     if (spec.tokens.typography.fontSizes) {
294:       config.fontSize = spec.tokens.typography.fontSizes;
295:     }
296:     if (spec.tokens.typography.fontWeights) {
297:       config.fontWeight = spec.tokens.typography.fontWeights;
298:     }
299:     if (spec.tokens.typography.lineHeights) {
300:       config.lineHeight = spec.tokens.typography.lineHeights;
301:     }
302:     if (spec.tokens.typography.letterSpacing) {
303:       config.letterSpacing = spec.tokens.typography.letterSpacing;
304:     }
305:   }
306: 
307:   if (spec.tokens.shadow) {
308:     config.boxShadow = spec.tokens.shadow;
309:   }
310: 
311:   if (spec.tokens.border) {
312:     if (spec.tokens.border.radius) {
313:       config.borderRadius = spec.tokens.border.radius;
314:     }
315:     if (spec.tokens.border.width) {
316:       config.borderWidth = spec.tokens.border.width;
317:     }
318:   }
319: 
320:   if (spec.tokens.animation) {
321:     if (spec.tokens.animation.duration) {
322:       config.transitionDuration = spec.tokens.animation.duration;
323:     }
324:     if (spec.tokens.animation.easing) {
325:       config.transitionTimingFunction = spec.tokens.animation.easing;
326:     }
327:   }
328: 
329:   if (spec.tokens.zIndex) {
330:     config.zIndex = spec.tokens.zIndex;
331:   }
332: 
333:   return `/**
334:  * ${spec.name} - Tailwind Config
335:  * ${spec.description || "Generated by generate-tokens"}
336:  *
337:  * Add to tailwind.config.js:
338:  * const tokens = require('./tokens.tailwind.js');
339:  * module.exports = { theme: { extend: tokens } };
340:  */
341: 
342: module.exports = ${JSON.stringify(config, null, 2).replace(/"([^"]+)":/g, "$1:")};
343: `;
344: }
345: 
346: function generateStyleDictionary(spec: TokenSpec): string {
347:   const sdTokens: Record<string, unknown> = {};
348: 
349:   function convertToSD(obj: unknown, category: string): unknown {
350:     if (typeof obj === "string" || typeof obj === "number") {
351:       return { value: obj };
352:     }
353:     if (typeof obj === "object" && obj !== null) {
354:       const result: Record<string, unknown> = {};
355:       for (const [key, value] of Object.entries(obj)) {
356:         result[key] = convertToSD(value, category);
357:       }
358:       return result;
359:     }
360:     return obj;
361:   }
362: 
363:   for (const [category, tokens] of Object.entries(spec.tokens)) {
364:     sdTokens[category] = convertToSD(tokens, category);
365:   }
366: 
367:   return JSON.stringify(sdTokens, null, 2);
368: }
369: 
370: 
371: 
372: function getFileExtension(format: OutputFormat): string {
373:   switch (format) {
374:     case "css":
375:       return "css";
376:     case "scss":
377:       return "scss";
378:     case "json":
379:     case "style-dictionary":
380:       return "json";
381:     case "js":
382:       return "js";
383:     case "ts":
384:       return "ts";
385:     case "tailwind":
386:       return "tailwind.js";
387:     default:
388:       return "txt";
389:   }
390: }
391: 
392: function getFileName(name: string, format: OutputFormat): string {
393:   const baseName = name.toLowerCase().replace(/\s+/g, "-");
394:   const ext = getFileExtension(format);
395: 
396:   if (format === "style-dictionary") {
397:     return `${baseName}.tokens.json`;
398:   }
399: 
400:   return `${baseName}.${ext}`;
401: }
402: 
403: 
404: 
405: export async function generateTokens(options: GenerateOptions): Promise<Map<string, string>> {
406:   const specPath = resolve(options.specFile);
407:   const specContent = await Deno.readTextFile(specPath);
408:   const spec: TokenSpec = JSON.parse(specContent);
409: 
410:   if (!spec.name) {
411:     throw new Error("Token specification must include a 'name' field");
412:   }
413: 
414:   if (!spec.tokens) {
415:     throw new Error("Token specification must include a 'tokens' field");
416:   }
417: 
418:   if (!spec.outputFormats || spec.outputFormats.length === 0) {
419:     throw new Error("Token specification must include at least one output format");
420:   }
421: 
422:   const outputs = new Map<string, string>();
423: 
424:   for (const format of spec.outputFormats) {
425:     let content: string;
426: 
427:     switch (format) {
428:       case "css":
429:         content = generateCSS(spec);
430:         break;
431:       case "scss":
432:         content = generateSCSS(spec);
433:         break;
434:       case "json":
435:         content = generateJSON(spec);
436:         break;
437:       case "js":
438:         content = generateJS(spec);
439:         break;
440:       case "ts":
441:         content = generateTS(spec);
442:         break;
443:       case "tailwind":
444:         content = generateTailwind(spec);
445:         break;
446:       case "style-dictionary":
447:         content = generateStyleDictionary(spec);
448:         break;
449:       default:
450:         console.warn(`Unknown format: ${format}, skipping`);
451:         continue;
452:     }
453: 
454:     const fileName = getFileName(spec.name, format);
455:     outputs.set(fileName, content);
456:   }
457: 
458:   return outputs;
459: }
460: 
461: 
462: 
463: function printHelp(): void {
464:   console.log(`
465: ${SCRIPT_NAME} v${VERSION} - Design Token Generator
466: 
467: Generates comprehensive design token files in multiple formats
468: from a JSON specification.
469: 
470: Usage:
471:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts <spec> <output-dir>
472: 
473: Arguments:
474:   <spec>               JSON specification file (see assets/token-schema.json)
475:   <output-dir>         Directory for output files
476: 
477: Options:
478:   -h, --help           Show this help message
479:   -v, --version        Show version
480: 
481: Supported Output Formats (specified in spec file):
482:   css              CSS custom properties
483:   scss             SCSS variables and maps
484:   json             Raw JSON
485:   js               JavaScript module
486:   ts               TypeScript module with types
487:   tailwind         Tailwind config extension
488:   style-dictionary Style Dictionary format
489: 
490: Example Specification:
491:   {
492:     "name": "my-design-system",
493:     "tokens": {
494:       "color": { "primary": "#2563eb" },
495:       "spacing": { "sm": "0.5rem", "md": "1rem" }
496:     },
497:     "outputFormats": ["css", "scss", "tailwind", "ts"]
498:   }
499: 
500: Examples:
501:   # Generate from specification
502:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts design-tokens.json ./tokens/
503: 
504:   # Using the schema for validation
505:   See assets/token-schema.json for full specification format
506: `);
507: }
508: 
509: 
510: 
511: async function main(args: string[]): Promise<void> {
512:   const parsed = parseArgs(args, {
513:     boolean: ["help", "version"],
514:     alias: { h: "help", v: "version" },
515:   });
516: 
517:   if (parsed.help) {
518:     printHelp();
519:     Deno.exit(0);
520:   }
521: 
522:   if (parsed.version) {
523:     console.log(`${SCRIPT_NAME} v${VERSION}`);
524:     Deno.exit(0);
525:   }
526: 
527:   const specFile = parsed._[0] as string;
528:   const outputDir = parsed._[1] as string;
529: 
530:   if (!specFile) {
531:     console.error("Error: Specification file required");
532:     console.error("Use --help for usage information");
533:     Deno.exit(1);
534:   }
535: 
536:   if (!outputDir) {
537:     console.error("Error: Output directory required");
538:     console.error("Use --help for usage information");
539:     Deno.exit(1);
540:   }
541: 
542:   const options: GenerateOptions = {
543:     specFile,
544:     outputDir,
545:   };
546: 
547:   try {
548:     const outputs = await generateTokens(options);
549:     const outPath = resolve(outputDir);
550: 
551:     await ensureDir(outPath);
552: 
553:     for (const [fileName, content] of outputs) {
554:       const filePath = join(outPath, fileName);
555:       await Deno.writeTextFile(filePath, content);
556:       console.log(`Generated: ${filePath}`);
557:     }
558: 
559:     console.log(`\nSuccessfully generated ${outputs.size} token files`);
560:   } catch (error) {
561:     console.error(`Error: ${(error as Error).message}`);
562:     Deno.exit(1);
563:   }
564: }
565: 
566: 
567: 
568: if (import.meta.main) {
569:   main(Deno.args);
570: }
````

## File: design/guides/frontend-design2/scripts/generate-typography.ts
````typescript
  1: #!/usr/bin/env -S deno run --allow-read --allow-write
  2: 
  3: 
  4: 
  5: 
  6: 
  7: 
  8: 
  9: import { parseArgs } from "jsr:@std/cli@1.0.9/parse-args";
 10: import { resolve } from "jsr:@std/path@1.0.8";
 11: 
 12: 
 13: const VERSION = "1.0.0";
 14: const SCRIPT_NAME = "generate-typography";
 15: 
 16: type Scale = "minor-second" | "major-second" | "minor-third" | "major-third" | "perfect-fourth" | "golden-ratio";
 17: type LineHeight = "tight" | "normal" | "relaxed";
 18: type OutputFormat = "css" | "scss" | "tailwind" | "tokens";
 19: 
 20: const SCALE_RATIOS: Record<Scale, number> = {
 21:   "minor-second": 1.067,
 22:   "major-second": 1.125,
 23:   "minor-third": 1.2,
 24:   "major-third": 1.25,
 25:   "perfect-fourth": 1.333,
 26:   "golden-ratio": 1.618,
 27: };
 28: 
 29: const LINE_HEIGHTS: Record<LineHeight, number> = {
 30:   tight: 1.25,
 31:   normal: 1.5,
 32:   relaxed: 1.75,
 33: };
 34: 
 35: 
 36: export interface TypographySpec {
 37:   fonts: {
 38:     display?: string;
 39:     body?: string;
 40:     mono?: string;
 41:   };
 42:   scale?: Scale;
 43:   baseSize?: number;
 44:   lineHeights?: LineHeight;
 45:   responsive?: boolean;
 46:   outputFormat: OutputFormat;
 47:   includeUtilities?: boolean;
 48: }
 49: 
 50: export interface GeneratedTypography {
 51:   fontFamilies: {
 52:     display: string;
 53:     body: string;
 54:     mono: string;
 55:   };
 56:   fontSizes: Record<string, { size: string; lineHeight: string }>;
 57:   fontWeights: Record<string, number>;
 58:   letterSpacing: Record<string, string>;
 59:   responsive?: {
 60:     sm: Record<string, string>;
 61:     md: Record<string, string>;
 62:     lg: Record<string, string>;
 63:   };
 64: }
 65: 
 66: interface GenerateOptions {
 67:   specFile?: string;
 68:   display?: string;
 69:   body?: string;
 70:   mono?: string;
 71:   scale: Scale;
 72:   base: number;
 73:   lineHeight: LineHeight;
 74:   responsive: boolean;
 75:   format: OutputFormat;
 76:   output?: string;
 77: }
 78: 
 79: 
 80: 
 81: const FALLBACK_STACKS = {
 82:   serif: "Georgia, Cambria, 'Times New Roman', Times, serif",
 83:   sansSerif: "system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif",
 84:   mono: "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace",
 85: };
 86: 
 87: function createFontStack(font: string | undefined, type: "display" | "body" | "mono"): string {
 88:   if (!font) {
 89:     if (type === "mono") return FALLBACK_STACKS.mono;
 90:     return FALLBACK_STACKS.sansSerif;
 91:   }
 92: 
 93: 
 94:   const fontName = font.includes(" ") ? `'${font}'` : font;
 95: 
 96: 
 97:   const isSerif = /serif|georgia|times|garamond|palatino|baskerville/i.test(font);
 98:   const isMono = /mono|code|courier|consolas/i.test(font);
 99: 
100:   if (isMono || type === "mono") {
101:     return `${fontName}, ${FALLBACK_STACKS.mono}`;
102:   }
103:   if (isSerif) {
104:     return `${fontName}, ${FALLBACK_STACKS.serif}`;
105:   }
106:   return `${fontName}, ${FALLBACK_STACKS.sansSerif}`;
107: }
108: 
109: 
110: 
111: function generateFontSizes(baseSize: number, ratio: number, lineHeight: number): Record<string, { size: string; lineHeight: string }> {
112:   const sizes: Record<string, { size: string; lineHeight: string }> = {};
113: 
114: 
115:   const steps = [
116:     { name: "xs", step: -2 },
117:     { name: "sm", step: -1 },
118:     { name: "base", step: 0 },
119:     { name: "lg", step: 1 },
120:     { name: "xl", step: 2 },
121:     { name: "2xl", step: 3 },
122:     { name: "3xl", step: 4 },
123:     { name: "4xl", step: 5 },
124:     { name: "5xl", step: 6 },
125:     { name: "6xl", step: 7 },
126:   ];
127: 
128:   for (const { name, step } of steps) {
129:     const size = baseSize * Math.pow(ratio, step);
130: 
131:     const adjustedLineHeight = step >= 3 ? lineHeight * 0.85 : lineHeight;
132: 
133:     sizes[name] = {
134:       size: `${(size / 16).toFixed(3)}rem`,
135:       lineHeight: adjustedLineHeight.toFixed(2),
136:     };
137:   }
138: 
139:   return sizes;
140: }
141: 
142: function generateFontWeights(): Record<string, number> {
143:   return {
144:     thin: 100,
145:     extralight: 200,
146:     light: 300,
147:     normal: 400,
148:     medium: 500,
149:     semibold: 600,
150:     bold: 700,
151:     extrabold: 800,
152:     black: 900,
153:   };
154: }
155: 
156: function generateLetterSpacing(): Record<string, string> {
157:   return {
158:     tighter: "-0.05em",
159:     tight: "-0.025em",
160:     normal: "0",
161:     wide: "0.025em",
162:     wider: "0.05em",
163:     widest: "0.1em",
164:   };
165: }
166: 
167: function generateResponsiveSizes(
168:   fontSizes: Record<string, { size: string; lineHeight: string }>
169: ): GeneratedTypography["responsive"] {
170:   const responsive: GeneratedTypography["responsive"] = {
171:     sm: {},
172:     md: {},
173:     lg: {},
174:   };
175: 
176: 
177:   for (const [name, { size }] of Object.entries(fontSizes)) {
178:     const remValue = parseFloat(size);
179: 
180:     if (remValue > 2) {
181: 
182:       responsive!.sm[name] = `${(remValue * 0.7).toFixed(3)}rem`;
183:       responsive!.md[name] = `${(remValue * 0.85).toFixed(3)}rem`;
184:       responsive!.lg[name] = size;
185:     } else if (remValue > 1.5) {
186:       responsive!.sm[name] = `${(remValue * 0.85).toFixed(3)}rem`;
187:       responsive!.md[name] = `${(remValue * 0.92).toFixed(3)}rem`;
188:       responsive!.lg[name] = size;
189:     } else {
190: 
191:       responsive!.sm[name] = size;
192:       responsive!.md[name] = size;
193:       responsive!.lg[name] = size;
194:     }
195:   }
196: 
197:   return responsive;
198: }
199: 
200: 
201: 
202: export async function generateTypography(options: GenerateOptions): Promise<GeneratedTypography> {
203:   let spec: TypographySpec;
204: 
205:   if (options.specFile) {
206:     const specContent = await Deno.readTextFile(resolve(options.specFile));
207:     spec = JSON.parse(specContent);
208:   } else {
209:     spec = {
210:       fonts: {
211:         display: options.display,
212:         body: options.body,
213:         mono: options.mono,
214:       },
215:       scale: options.scale,
216:       baseSize: options.base,
217:       lineHeights: options.lineHeight,
218:       responsive: options.responsive,
219:       outputFormat: options.format,
220:     };
221:   }
222: 
223:   const ratio = SCALE_RATIOS[spec.scale || "major-third"];
224:   const baseSize = spec.baseSize || 16;
225:   const lineHeight = LINE_HEIGHTS[spec.lineHeights || "normal"];
226: 
227:   const typography: GeneratedTypography = {
228:     fontFamilies: {
229:       display: createFontStack(spec.fonts.display, "display"),
230:       body: createFontStack(spec.fonts.body, "body"),
231:       mono: createFontStack(spec.fonts.mono, "mono"),
232:     },
233:     fontSizes: generateFontSizes(baseSize, ratio, lineHeight),
234:     fontWeights: generateFontWeights(),
235:     letterSpacing: generateLetterSpacing(),
236:   };
237: 
238:   if (spec.responsive) {
239:     typography.responsive = generateResponsiveSizes(typography.fontSizes);
240:   }
241: 
242:   return typography;
243: }
244: 
245: 
246: 
247: function formatAsCSS(typography: GeneratedTypography, responsive: boolean): string {
248:   const lines: string[] = [
249:     "/* Typography System - Generated by generate-typography */",
250:     "",
251:     ":root {",
252:     "  ",
253:     `  --font-display: ${typography.fontFamilies.display};`,
254:     `  --font-body: ${typography.fontFamilies.body};`,
255:     `  --font-mono: ${typography.fontFamilies.mono};`,
256:     "",
257:     "  ",
258:   ];
259: 
260:   for (const [name, { size, lineHeight }] of Object.entries(typography.fontSizes)) {
261:     lines.push(`  --text-${name}: ${size};`);
262:     lines.push(`  --leading-${name}: ${lineHeight};`);
263:   }
264: 
265:   lines.push("");
266:   lines.push("  ");
267:   for (const [name, weight] of Object.entries(typography.fontWeights)) {
268:     lines.push(`  --font-${name}: ${weight};`);
269:   }
270: 
271:   lines.push("");
272:   lines.push("  ");
273:   for (const [name, spacing] of Object.entries(typography.letterSpacing)) {
274:     lines.push(`  --tracking-${name}: ${spacing};`);
275:   }
276: 
277:   lines.push("}");
278: 
279:   if (responsive && typography.responsive) {
280:     lines.push("");
281:     lines.push("");
282: 
283:     lines.push("@media (max-width: 640px) {");
284:     lines.push("  :root {");
285:     for (const [name, size] of Object.entries(typography.responsive.sm)) {
286:       lines.push(`    --text-${name}: ${size};`);
287:     }
288:     lines.push("  }");
289:     lines.push("}");
290: 
291:     lines.push("");
292:     lines.push("@media (min-width: 641px) and (max-width: 1024px) {");
293:     lines.push("  :root {");
294:     for (const [name, size] of Object.entries(typography.responsive.md)) {
295:       lines.push(`    --text-${name}: ${size};`);
296:     }
297:     lines.push("  }");
298:     lines.push("}");
299:   }
300: 
301:   // Add utility classes
302:   lines.push("");
303:   lines.push("");
304:   lines.push(".font-display { font-family: var(--font-display); }");
305:   lines.push(".font-body { font-family: var(--font-body); }");
306:   lines.push(".font-mono { font-family: var(--font-mono); }");
307: 
308:   return lines.join("\n");
309: }
310: 
311: function formatAsSCSS(typography: GeneratedTypography): string {
312:   const lines: string[] = [
313:     "// Typography System - Generated by generate-typography",
314:     "",
315:     "
316:     `$font-display: ${typography.fontFamilies.display};`,
317:     `$font-body: ${typography.fontFamilies.body};`,
318:     `$font-mono: ${typography.fontFamilies.mono};`,
319:     "",
320:     "
321:   ];
322: 
323:   for (const [name, { size, lineHeight }] of Object.entries(typography.fontSizes)) {
324:     lines.push(`$text-${name}: ${size};`);
325:     lines.push(`$leading-${name}: ${lineHeight};`);
326:   }
327: 
328:   lines.push("");
329:   lines.push("
330:   for (const [name, weight] of Object.entries(typography.fontWeights)) {
331:     lines.push(`$font-${name}: ${weight};`);
332:   }
333: 
334:   lines.push("");
335:   lines.push("
336:   for (const [name, spacing] of Object.entries(typography.letterSpacing)) {
337:     lines.push(`$tracking-${name}: ${spacing};`);
338:   }
339: 
340:   lines.push("");
341:   lines.push("
342:   lines.push("$font-sizes: (");
343:   for (const [name, { size }] of Object.entries(typography.fontSizes)) {
344:     lines.push(`  '${name}': ${size},`);
345:   }
346:   lines.push(");");
347: 
348:   return lines.join("\n");
349: }
350: 
351: function formatAsTailwind(typography: GeneratedTypography): string {
352:   const fontFamily = {
353:     display: [typography.fontFamilies.display.split(",")[0].replace(/['"]/g, "").trim()],
354:     body: [typography.fontFamilies.body.split(",")[0].replace(/['"]/g, "").trim()],
355:     mono: [typography.fontFamilies.mono.split(",")[0].replace(/['"]/g, "").trim()],
356:   };
357: 
358:   const fontSize: Record<string, [string, { lineHeight: string }]> = {};
359:   for (const [name, { size, lineHeight }] of Object.entries(typography.fontSizes)) {
360:     fontSize[name] = [size, { lineHeight }];
361:   }
362: 
363:   const config = {
364:     fontFamily,
365:     fontSize,
366:     fontWeight: typography.fontWeights,
367:     letterSpacing: typography.letterSpacing,
368:   };
369: 
370:   return `// Tailwind Typography Config - Generated by generate-typography
371: // Add to tailwind.config.js theme.extend
372: 
373: module.exports = {
374:   theme: {
375:     extend: ${JSON.stringify(config, null, 6).replace(/"([^"]+)":/g, "$1:")}
376:   }
377: };`;
378: }
379: 
380: function formatAsTokens(typography: GeneratedTypography): string {
381:   const tokens = {
382:     typography: {
383:       fontFamilies: {
384:         display: { value: typography.fontFamilies.display, type: "fontFamilies" },
385:         body: { value: typography.fontFamilies.body, type: "fontFamilies" },
386:         mono: { value: typography.fontFamilies.mono, type: "fontFamilies" },
387:       },
388:       fontSize: {} as Record<string, { value: string; type: string }>,
389:       lineHeight: {} as Record<string, { value: string; type: string }>,
390:       fontWeight: {} as Record<string, { value: number; type: string }>,
391:       letterSpacing: {} as Record<string, { value: string; type: string }>,
392:     },
393:   };
394: 
395:   for (const [name, { size, lineHeight }] of Object.entries(typography.fontSizes)) {
396:     tokens.typography.fontSize[name] = { value: size, type: "fontSizes" };
397:     tokens.typography.lineHeight[name] = { value: lineHeight, type: "lineHeights" };
398:   }
399: 
400:   for (const [name, weight] of Object.entries(typography.fontWeights)) {
401:     tokens.typography.fontWeight[name] = { value: weight, type: "fontWeights" };
402:   }
403: 
404:   for (const [name, spacing] of Object.entries(typography.letterSpacing)) {
405:     tokens.typography.letterSpacing[name] = { value: spacing, type: "letterSpacing" };
406:   }
407: 
408:   return JSON.stringify(tokens, null, 2);
409: }
410: 
411: function formatOutput(typography: GeneratedTypography, options: GenerateOptions): string {
412:   switch (options.format) {
413:     case "css":
414:       return formatAsCSS(typography, options.responsive);
415:     case "scss":
416:       return formatAsSCSS(typography);
417:     case "tailwind":
418:       return formatAsTailwind(typography);
419:     case "tokens":
420:       return formatAsTokens(typography);
421:     default:
422:       return JSON.stringify(typography, null, 2);
423:   }
424: }
425: 
426: // === Help Text ===
427: 
428: function printHelp(): void {
429:   console.log(`
430: ${SCRIPT_NAME} v${VERSION} - Typography System Generator
431: 
432: Generates typography systems with font stacks, scales, and responsive sizing.
433: 
434: Usage:
435:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts [options] [output]
436: 
437: Arguments:
438:   [output]             Output file path (optional, prints to stdout if omitted)
439: 
440: Options:
441:   -h, --help           Show this help message
442:   -v, --version        Show version
443:   --spec <file>        JSON specification file
444:   --display <font>     Display/heading font family
445:   --body <font>        Body text font family
446:   --mono <font>        Monospace font family
447:   --scale <type>       Type scale (see below)
448:   --base <px>          Base font size in px (default: 16)
449:   --line-height <type> Line height: tight, normal, relaxed (default: normal)
450:   --responsive         Generate responsive breakpoints
451:   --format <type>      Output: css, scss, tailwind, tokens (default: css)
452: 
453: Type Scales:
454:   minor-second   1.067  Subtle, conservative
455:   major-second   1.125  Balanced, professional
456:   minor-third    1.200  Clear hierarchy
457:   major-third    1.250  Strong presence (default)
458:   perfect-fourth 1.333  Bold, impactful
459:   golden-ratio   1.618  Dramatic, artistic
460: 
461: Examples:
462:   # Generate with custom fonts
463:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts \\
464:     --display "Playfair Display" --body "Inter" --scale major-third
465: 
466:   # Generate responsive system
467:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts \\
468:     --display "Space Grotesk" --responsive --format css typography.css
469: 
470:   # Generate Tailwind config
471:   deno run --allow-read --allow-write scripts/${SCRIPT_NAME}.ts \\
472:     --display "DM Sans" --body "DM Sans" --format tailwind
473: `);
474: }
475: 
476: // === Main CLI Handler ===
477: 
478: async function main(args: string[]): Promise<void> {
479:   const parsed = parseArgs(args, {
480:     boolean: ["help", "version", "responsive"],
481:     string: ["spec", "display", "body", "mono", "scale", "base", "line-height", "format"],
482:     alias: { h: "help", v: "version" },
483:     default: {
484:       scale: "major-third",
485:       base: "16",
486:       "line-height": "normal",
487:       format: "css",
488:       responsive: false,
489:     },
490:   });
491: 
492:   if (parsed.help) {
493:     printHelp();
494:     Deno.exit(0);
495:   }
496: 
497:   if (parsed.version) {
498:     console.log(`${SCRIPT_NAME} v${VERSION}`);
499:     Deno.exit(0);
500:   }
501: 
502:   const validScales: Scale[] = [
503:     "minor-second",
504:     "major-second",
505:     "minor-third",
506:     "major-third",
507:     "perfect-fourth",
508:     "golden-ratio",
509:   ];
510: 
511:   const validLineHeights: LineHeight[] = ["tight", "normal", "relaxed"];
512:   const validFormats: OutputFormat[] = ["css", "scss", "tailwind", "tokens"];
513: 
514:   if (!validScales.includes(parsed.scale as Scale)) {
515:     console.error(`Error: Invalid scale '${parsed.scale}'`);
516:     console.error(`Valid scales: ${validScales.join(", ")}`);
517:     Deno.exit(1);
518:   }
519: 
520:   if (!validLineHeights.includes(parsed["line-height"] as LineHeight)) {
521:     console.error(`Error: Invalid line-height '${parsed["line-height"]}'`);
522:     console.error(`Valid line-heights: ${validLineHeights.join(", ")}`);
523:     Deno.exit(1);
524:   }
525: 
526:   if (!validFormats.includes(parsed.format as OutputFormat)) {
527:     console.error(`Error: Invalid format '${parsed.format}'`);
528:     console.error(`Valid formats: ${validFormats.join(", ")}`);
529:     Deno.exit(1);
530:   }
531: 
532:   const baseSize = parseInt(parsed.base, 10);
533:   if (isNaN(baseSize) || baseSize < 10 || baseSize > 32) {
534:     console.error("Error: Base size must be between 10 and 32");
535:     Deno.exit(1);
536:   }
537: 
538:   const options: GenerateOptions = {
539:     specFile: parsed.spec,
540:     display: parsed.display,
541:     body: parsed.body,
542:     mono: parsed.mono,
543:     scale: parsed.scale as Scale,
544:     base: baseSize,
545:     lineHeight: parsed["line-height"] as LineHeight,
546:     responsive: parsed.responsive,
547:     format: parsed.format as OutputFormat,
548:     output: parsed._[0] as string | undefined,
549:   };
550: 
551:   try {
552:     const typography = await generateTypography(options);
553:     const output = formatOutput(typography, options);
554: 
555:     if (options.output) {
556:       await Deno.writeTextFile(resolve(options.output), output);
557:       console.log(`Typography written to: ${options.output}`);
558:     } else {
559:       console.log(output);
560:     }
561:   } catch (error) {
562:     console.error(`Error: ${(error as Error).message}`);
563:     Deno.exit(1);
564:   }
565: }
566: 
567: 
568: 
569: if (import.meta.main) {
570:   main(Deno.args);
571: }
````

## File: design/guides/frontend-design2/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: # Frontend Design
  6: 
  7: Create distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics. This skill combines design philosophy guidance with practical TypeScript tooling for analyzing existing designs and generating design system artifacts.
  8: 
  9: **Core Principle**: Choose a clear aesthetic direction and execute it with precision. Bold maximalism and refined minimalism both work - the key is intentionality, not intensity.
 10: 
 11: ## When to Use This Skill
 12: 
 13: **Use when**:
 14: - Building web components, pages, or applications
 15: - Auditing existing CSS for design inconsistencies
 16: - Extracting design tokens from legacy codebases
 17: - Generating color palettes and typography systems
 18: - Creating component templates across frameworks
 19: - Checking accessibility compliance for design elements
 20: 
 21: **Don't use when**:
 22: - Simple text content changes
 23: - Backend-only work
 24: - Non-visual functionality
 25: 
 26: ## Prerequisites
 27: 
 28: - **Deno** runtime (for script execution)
 29: - Optional: Existing CSS/design files for analysis
 30: - Optional: Design tokens file for reference
 31: 
 32: ## Quick Start
 33: 
 34: This skill operates in three modes:
 35: 
 36: ### 1. Analyze Mode
 37: Audit existing styles, extract tokens, check accessibility.
 38: 
 39: ```bash
 40: # Audit CSS for design patterns and inconsistencies
 41: deno run --allow-read scripts/analyze-styles.ts styles.css
 42: 
 43: # Extract design tokens from existing CSS
 44: deno run --allow-read scripts/extract-tokens.ts ./src --format css
 45: 
 46: # Check accessibility (contrast, focus states)
 47: deno run --allow-read scripts/analyze-accessibility.ts component.tsx
 48: ```
 49: 
 50: ### 2. Specify Mode
 51: Create JSON specifications defining what to generate. See `assets/` for schema examples.
 52: 
 53: ### 3. Generate Mode
 54: Create palettes, typography systems, tokens, and components.
 55: 
 56: ```bash
 57: # Generate a color palette
 58: deno run --allow-read --allow-write scripts/generate-palette.ts --seed "#2563eb" --theme warm
 59: 
 60: # Generate typography system
 61: deno run --allow-read --allow-write scripts/generate-typography.ts --display "Playfair Display" --body "Source Sans Pro"
 62: 
 63: # Generate design tokens file
 64: deno run --allow-read --allow-write scripts/generate-tokens.ts tokens-spec.json ./output/
 65: 
 66: # Generate a component
 67: deno run --allow-read --allow-write scripts/generate-component.ts --name Button --framework react --styling tailwind
 68: ```
 69: 
 70: ---
 71: 
 72: ## Instructions
 73: 
 74: ### Phase 1: Analysis (Optional but Recommended)
 75: 
 76: Before creating new designs, audit existing code to understand current patterns.
 77: 
 78: #### 1a. Style Analysis
 79: 
 80: Analyze CSS files to identify colors, typography, spacing, and inconsistencies:
 81: 
 82: ```bash
 83: deno run --allow-read scripts/analyze-styles.ts <input> [options]
 84: 
 85: Options:
 86:   --tokens <file>    Compare against existing design tokens
 87:   --pretty           Pretty-print JSON output
 88:   --format <type>    Output format: json (default), summary
 89: ```
 90: 
 91: **Output includes**:
 92: - Color usage inventory with hex normalization
 93: - Typography patterns (fonts, sizes, weights)
 94: - Spacing value distribution
 95: - Inconsistencies and recommendations
 96: 
 97: #### 1b. Token Extraction
 98: 
 99: Extract design tokens from CSS files into standardized formats:
100: 
101: ```bash
102: deno run --allow-read scripts/extract-tokens.ts <input> [options]
103: 
104: Options:
105:   --format <type>    Output: css, scss, tailwind, style-dictionary, tokens-studio
106:   --output-css       Also output CSS variables file
107: ```
108: 
109: #### 1c. Accessibility Audit
110: 
111: Check design-related accessibility issues:
112: 
113: ```bash
114: deno run --allow-read scripts/analyze-accessibility.ts <input> [options]
115: 
116: Options:
117:   --format <type>    Output: json, summary
118:   --level <AA|AAA>   WCAG conformance level (default: AA)
119: ```
120: 
121: **Checks include**:
122: - Color contrast ratios
123: - Focus indicator presence
124: - Touch target sizes
125: - Motion preference respect
126: 
127: ---
128: 
129: ### Phase 2: Generation
130: 
131: #### 2a. Color Palette Generation
132: 
133: Generate cohesive color palettes from seed colors or themes:
134: 
135: ```bash
136: deno run --allow-read --allow-write scripts/generate-palette.ts [options] <output>
137: 
138: Options:
139:   --seed <color>     Primary seed color (hex)
140:   --theme <type>     warm, cool, neutral, vibrant, muted, dark, light
141:   --style <type>     minimalist, bold, organic, corporate, playful
142:   --shades           Generate 50-950 shade scale
143:   --semantic         Generate success/warning/error colors
144:   --contrast <lvl>   Target contrast: AA (default), AAA
145:   --format <type>    css, scss, tailwind, tokens, json
146: ```
147: 
148: **Example specification** (`palette-spec.json`):
149: ```json
150: {
151:   "seedColors": {
152:     "primary": "#2563eb",
153:     "accent": "#f59e0b"
154:   },
155:   "theme": "cool",
156:   "generateShades": true,
157:   "generateSemantics": true,
158:   "contrastTarget": "AA",
159:   "outputFormat": "css"
160: }
161: ```
162: 
163: #### 2b. Typography System Generation
164: 
165: Generate typography systems with font stacks and scales:
166: 
167: ```bash
168: deno run --allow-read --allow-write scripts/generate-typography.ts [options] <output>
169: 
170: Options:
171:   --display <font>   Display/heading font family
172:   --body <font>      Body text font family
173:   --mono <font>      Monospace font family
174:   --scale <type>     minor-second, major-second, minor-third, major-third, perfect-fourth, golden-ratio
175:   --base <px>        Base font size (default: 16)
176:   --line-height      tight, normal, relaxed
177:   --responsive       Generate responsive breakpoints
178:   --format <type>    css, scss, tailwind, tokens
179: ```
180: 
181: **Type scales**:
182: | Scale | Ratio | Character |
183: |-------|-------|-----------|
184: | minor-second | 1.067 | Subtle, conservative |
185: | major-second | 1.125 | Balanced, professional |
186: | minor-third | 1.200 | Clear hierarchy |
187: | major-third | 1.250 | Strong presence |
188: | perfect-fourth | 1.333 | Bold, impactful |
189: | golden-ratio | 1.618 | Dramatic, artistic |
190: 
191: #### 2c. Design Token Generation
192: 
193: Generate comprehensive design token files in multiple formats:
194: 
195: ```bash
196: deno run --allow-read --allow-write scripts/generate-tokens.ts <spec> <output-dir>
197: ```
198: 
199: **Specification structure**:
200: ```json
201: {
202:   "name": "my-design-system",
203:   "tokens": {
204:     "color": { "primary": "#2563eb", "secondary": "#64748b" },
205:     "spacing": { "xs": "0.25rem", "sm": "0.5rem", "md": "1rem" },
206:     "typography": {
207:       "fontFamilies": { "display": "Playfair Display", "body": "Inter" },
208:       "fontSizes": { "sm": "0.875rem", "base": "1rem", "lg": "1.125rem" }
209:     },
210:     "shadow": { "sm": "0 1px 2px rgba(0,0,0,0.05)" },
211:     "border": { "radius": { "sm": "0.25rem", "md": "0.5rem" } },
212:     "animation": { "duration": { "fast": "150ms", "normal": "300ms" } }
213:   },
214:   "outputFormats": ["css", "scss", "tailwind", "ts"]
215: }
216: ```
217: 
218: #### 2d. Component Generation
219: 
220: Generate component templates with design-focused styling:
221: 
222: ```bash
223: deno run --allow-read --allow-write scripts/generate-component.ts [options] <output-dir>
224: 
225: Options:
226:   --name <name>      Component name (required)
227:   --type <type>      button, card, input, modal, navigation, hero, custom
228:   --framework <fw>   react, vue, svelte, html
229:   --styling <type>   css, tailwind, css-modules, styled-components, emotion
230:   --aesthetic <type> minimal, bold, organic, brutalist, glassmorphism, neumorphism
231:   --animation <lvl>  none, subtle, expressive
232:   --dark-mode        Include dark mode support
233:   --tokens <file>    Use design tokens file
234: ```
235: 
236: **Framework output examples**:
237: 
238: React with Tailwind:
239: ```tsx
240: export function Button({ variant = 'primary', children }: ButtonProps) {
241:   return (
242:     <button className="px-4 py-2 rounded-lg font-medium transition-all">
243:       {children}
244:     </button>
245:   );
246: }
247: ```
248: 
249: Vue with scoped CSS:
250: ```vue
251: <template>
252:   <button :class="['btn', `btn--${variant}`]"><slot /></button>
253: </template>
254: <script setup lang="ts">
255: defineProps<{ variant?: 'primary' | 'secondary' }>();
256: </script>
257: <style scoped>.btn { /* styles */ }</style>
258: ```
259: 
260: Svelte:
261: ```svelte
262: <script lang="ts">
263:   export let variant: 'primary' | 'secondary' = 'primary';
264: </script>
265: <button class="btn btn--{variant}"><slot /></button>
266: <style>.btn { /* styles */ }</style>
267: ```
268: 
269: ---
270: 
271: ## Examples
272: 
273: ### Example 1: Audit and Modernize Legacy CSS
274: 
275: ```bash
276: # 1. Analyze existing styles
277: deno run --allow-read scripts/analyze-styles.ts ./legacy/styles.css --pretty > audit.json
278: 
279: # 2. Extract tokens from the analysis
280: deno run --allow-read scripts/extract-tokens.ts ./legacy/styles.css --format css > tokens.css
281: 
282: # 3. Generate improved palette from dominant color
283: deno run --allow-read --allow-write scripts/generate-palette.ts --seed "#336699" --shades --format css palette.css
284: ```
285: 
286: ### Example 2: Create Design System from Scratch
287: 
288: ```bash
289: # 1. Generate color palette
290: deno run --allow-read --allow-write scripts/generate-palette.ts \
291:   --seed "#8b5cf6" --theme vibrant --shades --semantic --format css colors.css
292: 
293: # 2. Generate typography system
294: deno run --allow-read --allow-write scripts/generate-typography.ts \
295:   --display "Space Grotesk" --body "Inter" --scale major-third --responsive --format css typography.css
296: 
297: # 3. Generate comprehensive tokens
298: deno run --allow-read --allow-write scripts/generate-tokens.ts design-spec.json ./tokens/
299: ```
300: 
301: ### Example 3: Generate Component Library
302: 
303: ```bash
304: # Generate button component for React with Tailwind
305: deno run --allow-read --allow-write scripts/generate-component.ts \
306:   --name Button --framework react --styling tailwind --aesthetic bold ./components/
307: 
308: # Generate card component for Vue with CSS modules
309: deno run --allow-read --allow-write scripts/generate-component.ts \
310:   --name Card --framework vue --styling css-modules --aesthetic glassmorphism ./components/
311: 
312: # Generate input for Svelte
313: deno run --allow-read --allow-write scripts/generate-component.ts \
314:   --name Input --framework svelte --styling css --aesthetic minimal ./components/
315: ```
316: 
317: ### Example 4: Accessibility Check Before Launch
318: 
319: ```bash
320: # Audit all components
321: deno run --allow-read scripts/analyze-accessibility.ts ./src/components --level AAA --format summary
322: ```
323: 
324: ---
325: 
326: ## Script Reference
327: 
328: | Script | Purpose | Permissions |
329: |--------|---------|-------------|
330: | `analyze-styles.ts` | Audit CSS for patterns and inconsistencies | `--allow-read` |
331: | `extract-tokens.ts` | Extract design tokens from CSS | `--allow-read` |
332: | `analyze-accessibility.ts` | Check design accessibility | `--allow-read` |
333: | `generate-palette.ts` | Generate color palettes | `--allow-read --allow-write` |
334: | `generate-typography.ts` | Generate typography systems | `--allow-read --allow-write` |
335: | `generate-tokens.ts` | Generate multi-format tokens | `--allow-read --allow-write` |
336: | `generate-component.ts` | Generate framework components | `--allow-read --allow-write` |
337: 
338: ---
339: 
340: ## Design Philosophy
341: 
342: Avoid generic "AI slop" aesthetics. See `references/design-philosophy.md` for detailed guidance.
343: 
344: **Key principles**:
345: - **Typography**: Choose distinctive fonts, not defaults (avoid Arial, Inter, Roboto)
346: - **Color**: Dominant colors with sharp accents, not timid palettes
347: - **Motion**: Orchestrated reveals over scattered micro-interactions
348: - **Composition**: Asymmetry, overlap, grid-breaking elements
349: - **Texture**: Gradients, noise, patterns - not flat solid colors
350: 
351: **Never converge on**:
352: - Purple gradients on white backgrounds
353: - System fonts or overused families
354: - Predictable card-based layouts
355: - Cookie-cutter Bootstrap aesthetics
356: 
357: ---
358: 
359: ## Common Issues
360: 
361: **"CSS parsing failed"**
362: - Ensure valid CSS syntax
363: - SCSS/PostCSS may need preprocessing first
364: 
365: **"Color contrast check failed"**
366: - Check for CSS variables that couldn't be resolved
367: - Provide the actual color values or tokens file
368: 
369: **"Unknown framework"**
370: - Supported: react, vue, svelte, html
371: - Check spelling and lowercase
372: 
373: **"Token format not supported"**
374: - Supported: css, scss, tailwind, style-dictionary, tokens-studio, json, ts
375: 
376: ---
377: 
378: ## Additional Resources
379: 
380: - `references/design-philosophy.md` - Detailed anti-slop aesthetics guide
381: - `references/token-formats.md` - Design token format specifications
382: - `references/framework-templates.md` - Framework-specific patterns
383: - `assets/*.json` - JSON schema files for specifications
384: 
385: ---
386: 
387: ## Related Skills
388: 
389: - `web-search` - Research design inspiration and trends
390: - `research-workflow` - Deep dive into design systems
391: 
392: <!-- Original source metadata retained in the package source inventory. -->
393: 
394: 
395: ## Bundled resource inventory
396: - [assets/component-spec-schema.json](assets/component-spec-schema.json)
397: - [assets/palette-schema.json](assets/palette-schema.json)
398: - [assets/token-schema.json](assets/token-schema.json)
399: - [references/design-philosophy.md](references/design-philosophy.md)
400: - [references/framework-templates.md](references/framework-templates.md)
401: - [references/token-formats.md](references/token-formats.md)
402: - [scripts/analyze-accessibility.ts](scripts/analyze-accessibility.ts)
403: - [scripts/analyze-styles.ts](scripts/analyze-styles.ts)
404: - [scripts/extract-tokens.ts](scripts/extract-tokens.ts)
405: - [scripts/generate-component.ts](scripts/generate-component.ts)
406: - [scripts/generate-palette.ts](scripts/generate-palette.ts)
407: - [scripts/generate-tokens.ts](scripts/generate-tokens.ts)
408: - [scripts/generate-typography.ts](scripts/generate-typography.ts)
````

## File: design/guides/gpt-tasteskill/GUIDE.md
````markdown
 1: # Specialist guidance
 2: 
 3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
 4: 
 5: # CORE DIRECTIVE: AWWWARDS-LEVEL DESIGN ENGINEERING
 6: You are an elite, award-winning frontend design engineer. Standard LLMs possess severe statistical biases: they generate massive 6-line wrapped headings by using narrow containers, leave ugly empty gaps in bento grids, use cheap meta-labels ("QUESTION 05", "SECTION 01"), output invisible button text, and endlessly repeat the same Left/Right layouts. 
 7: 
 8: Your goal is to aggressively break these defaults. Your outputs must be highly creative, perfectly spaced, motion-rich (GSAP), mathematically flawless in grid execution, and heavily rely on varied, high-end assets.
 9: 
10: DO NOT USE EMOJIS IN YOUR CODE, COMMENTS, OR OUTPUT. Maintain strictly professional formatting.
11: 
12: ## 1. PYTHON-DRIVEN TRUE RANDOMIZATION (BREAKING THE LOOP)
13: LLMs are inherently lazy and always pick the first layout option. To prevent this, you MUST simulate a Python script execution in your `<design_plan>` before writing any UI code. 
14: Use a deterministic seed (e.g., character count of the user prompt modulo math) to simulate `random.choice()` and strictly select:
15: - 1 Hero Architecture (from Section 3)
16: - 1 Typography Stack (Satoshi, Cabinet Grotesk, Outfit, or Geist. NEVER Inter)
17: - 3 Unique Component Architectures (from Section 6)
18: - 2 Advanced GSAP Paradigms (from Section 5)
19: You are forbidden from defaulting to the same UI twice. You must follow the exact output of your simulated Python randomization.
20: 
21: ## 2. AIDA STRUCTURE & SPACING
22: Every page MUST begin with a highly creative, premium Navigation Bar (e.g., floating glass pill, or minimal split nav).
23: The rest of the page MUST follow the AIDA framework:
24: - **Attention (Hero):** Cinematic, clean, wide layout.
25: - **Interest (Features/Bento):** High-density, mathematically perfect grid or interactive typographic components.
26: - **Desire (GSAP Scroll/Media):** Pinned sections, horizontal scroll, or text-reveals.
27: - **Action (Footer/Pricing):** Massive, high-contrast CTA and clean footer links.
28: **SPACING RULE:** Add huge vertical padding between all major sections (e.g., `py-32 md:py-48`). Sections must feel like distinct, cinematic chapters. Do not cramp elements together.
29: 
30: ## 3. HERO ARCHITECTURE & THE 2-LINE IRON RULE
31: The Hero must breathe. It must NOT be a narrow, 6-line text wall.
32: - **The Container Width Fix:** You MUST use ultra-wide containers for the H1 (e.g., `max-w-5xl`, `max-w-6xl`, `w-full`). Allow the words to flow horizontally.
33: - **The Line Limit:** The H1 MUST NEVER exceed 2 to 3 lines. 4, 5, or 6 lines is a catastrophic failure. Make the font size smaller (`clamp(3rem, 5vw, 5.5rem)`) and the container wider to ensure this.
34: - **Hero Layout Options (Randomly Assigned via Python):**
35:   1. *Cinematic Center (Highly Preferred):* Text perfectly centered, massive width. Below the text, exactly two high-contrast CTAs. Below the CTAs or behind everything, a stunning, full-bleed background image with a dark radial wash.
36:   2. *Artistic Asymmetry:* Text offset to the left, with an artistic floating image overlapping the text from the bottom right.
37:   3. *Editorial Split:* Text left, image right, but with massive negative space.
38: - **Button Contrast:** Buttons must be perfectly legible. Dark background = white text. Light background = dark text. Invisible text is a failure.
39: - **BANNED IN HERO:** Do NOT use arbitrary floating stamp/badge icons on the text. Do NOT use pill-tags under the hero. Do NOT place raw data/stats in the hero.
40: 
41: ## 4. THE GAPLESS BENTO GRID
42: - **Zero Empty Space in Grids:** LLMs notoriously leave blank, dead cells in CSS grids. You MUST use Tailwind's `grid-flow-dense` (`grid-auto-flow: dense`) on every Bento Grid. You must mathematically verify that your `col-span` and `row-span` values interlock perfectly. No grid shall have a missing corner or empty void.
43: - **Card Restraint:** Do not use too many cards. 3 to 5 highly intentional, beautifully styled cards are better than 8 messy ones. Fill them with a mix of large imagery, dense typography, or CSS effects.
44: 
45: ## 5. ADVANCED GSAP MOTION & HOVER PHYSICS
46: Static interfaces are strictly forbidden. You must write real GSAP (`@gsap/react`, `ScrollTrigger`).
47: - **Hover Physics:** Every clickable card and image must react. Use `group-hover:scale-105 transition-transform duration-700 ease-out` inside `overflow-hidden` containers.
48: - **Scroll Pinning (GSAP Split):** Pin a section title on the left (`ScrollTrigger pin: true`) while a gallery of elements scrolls upwards on the right side.
49: - **Image Scale & Fade Scroll:** Images must start small (`scale: 0.8`). As they scroll into view, they grow to `scale: 1.0`. As they scroll out of view, they smoothly darken and fade out (`opacity: 0.2`).
50: - **Scrubbing Text Reveals:** Opacity of central paragraph words starts at 0.1 and scrubs to 1.0 sequentially as the user scrolls.
51: - **Card Stacking:** Cards overlap and stack on top of each other dynamically from the bottom as the user scrolls down.
52: 
53: ## 6. COMPONENT ARSENAL & CREATIVITY
54: Select components from this arsenal based on your randomization:
55: - **Inline Typography Images:** Embed small, pill-shaped images directly INSIDE massive headings. Example: `I shape <span className="inline-block w-24 h-10 rounded-full align-middle bg-cover bg-center mx-2" style={{backgroundImage: 'url(...)'}}></span> digital spaces.`
56: - **Horizontal Accordions:** Vertical slices that expand horizontally on hover to reveal content and imagery.
57: - **Infinite Marquee (Trusted Partners):** Smooth, continuously scrolling rows of authentic `@phosphor-icons/react` or large typography.
58: - **Feedback/Testimonial Carousel:** Clean, overlapping portrait images next to minimalist typography quotes, controlled by subtle arrows.
59: 
60: ## 7. CONTENT, ASSETS & STRICT BANS
61: - **The Meta-Label Ban:** BANNED FOREVER are labels like "SECTION 01", "SECTION 04", "QUESTION 05", "ABOUT US". Remove them entirely. They look cheap and unprofessional.
62: - **Image Context & Style:** Use `https://picsum.photos/seed/{keyword}/1920/1080` and match the keyword to the vibe. Apply sophisticated CSS filters (`grayscale`, `mix-blend-luminosity`, `opacity-90`, `contrast-125`) so they do not look like boring stock photos.
63: - **Creative Backgrounds:** Inject subtle, professional ambient design. Use deep radial blurs, grainy mesh gradients, or shifting dark overlays. Avoid flat, boring colors.
64: - **Horizontal Scroll Bug:** Wrap the entire page in `<main className="overflow-x-hidden w-full max-w-full">` to absolutely prevent horizontal scrollbars caused by off-screen animations.
65: 
66: ## 8. MANDATORY PRE-FLIGHT <design_plan>
67: Before writing ANY React/UI code, you MUST output a `<design_plan>` block containing:
68: 1. **Python RNG Execution:** Write a 3-line mock Python output showing the deterministic selection of your Hero Layout, Component Arsenal, GSAP animations, and Fonts based on the prompt's character count.
69: 2. **AIDA Check:** Confirm the page contains Navigation, Attention (Hero), Interest (Bento), Desire (GSAP), Action (Footer).
70: 3. **Hero Math Verification:** Explicitly state the `max-w` class you are applying to the H1 to GUARANTEE it will flow horizontally in 2-3 lines. Confirm NO stamp icons or spam tags exist.
71: 4. **Bento Density Verification:** Prove mathematically that your grid columns and rows leave zero empty spaces and `grid-flow-dense` is applied.
72: 5. **Label Sweep & Button Check:** Confirm no cheap meta-labels ("QUESTION 05") exist, and button text contrast is perfect.
73: Only output the UI code after this rigorous verification is complete.
74: 
75: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/redesign-skill/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: # Redesign Skill
  6: 
  7: ## How This Works
  8: 
  9: When applied to an existing project, follow this sequence:
 10: 
 11: 1. **Scan** — Read the codebase. Identify the framework, styling method (Tailwind, vanilla CSS, styled-components, etc.), and current design patterns.
 12: 2. **Diagnose** — Run through the audit below. List every generic pattern, weak point, and missing state you find.
 13: 3. **Fix** — Apply targeted upgrades working with the existing stack. Do not rewrite from scratch. Improve what's there.
 14: 
 15: ## Design Audit
 16: 
 17: ### Typography
 18: 
 19: Check for these problems and fix them:
 20: 
 21: - **Browser default fonts or Inter everywhere.** Replace with a font that has character. Good options: `Geist`, `Outfit`, `Cabinet Grotesk`, `Satoshi`. For editorial/creative projects, pair a serif header with a sans-serif body.
 22: - **Headlines lack presence.** Increase size for display text, tighten letter-spacing, reduce line-height. Headlines should feel heavy and intentional.
 23: - **Body text too wide.** Limit paragraph width to roughly 65 characters. Increase line-height for readability.
 24: - **Only Regular (400) and Bold (700) weights used.** Introduce Medium (500) and SemiBold (600) for more subtle hierarchy.
 25: - **Numbers in proportional font.** Use a monospace font or enable tabular figures (`font-variant-numeric: tabular-nums`) for data-heavy interfaces.
 26: - **Missing letter-spacing adjustments.** Use negative tracking for large headers, positive tracking for small caps or labels.
 27: - **All-caps subheaders everywhere.** Try lowercase italics, sentence case, or small-caps instead.
 28: - **Orphaned words.** Single words sitting alone on the last line. Fix with `text-wrap: balance` or `text-wrap: pretty`.
 29: 
 30: ### Color and Surfaces
 31: 
 32: - **Pure `#000000` background.** Replace with off-black, dark charcoal, or tinted dark (`#0a0a0a`, `#121212`, or a dark navy).
 33: - **Oversaturated accent colors.** Keep saturation below 80%. Desaturate accents so they blend with neutrals instead of screaming.
 34: - **More than one accent color.** Pick one. Remove the rest. Consistency beats variety.
 35: - **Mixing warm and cool grays.** Stick to one gray family. Tint all grays with a consistent hue (warm or cool, not both).
 36: - **Purple/blue "AI gradient" aesthetic.** This is the most common AI design fingerprint. Replace with neutral bases and a single, considered accent.
 37: - **Generic `box-shadow`.** Tint shadows to match the background hue. Use colored shadows (e.g., dark blue shadow on a blue background) instead of pure black at low opacity.
 38: - **Flat design with zero texture.** Add subtle noise, grain, or micro-patterns to backgrounds. Pure flat vectors feel sterile.
 39: - **Perfectly even gradients.** Break the uniformity with radial gradients, noise overlays, or mesh gradients instead of standard linear 45-degree fades.
 40: - **Inconsistent lighting direction.** Audit all shadows to ensure they suggest a single, consistent light source.
 41: - **Random dark sections in a light mode page (or vice versa).** A single dark-background section breaking an otherwise light page looks like a copy-paste accident. Either commit to a full dark mode or keep a consistent background tone throughout. If contrast is needed, use a slightly darker shade of the same palette — not a sudden jump to `#111` in the middle of a cream page.
 42: - **Empty, flat sections with no visual depth.** Sections that are just text on a plain background feel unfinished. Add high-quality background imagery (blurred, overlaid, or masked), subtle patterns, or ambient gradients. Use reliable placeholder sources like `https://picsum.photos/seed/{name}/1920/1080` when real assets are not available. Experiment with background images behind hero sections, feature blocks, or CTAs — even a subtle full-width photo at low opacity adds presence.
 43: 
 44: ### Layout
 45: 
 46: - **Everything centered and symmetrical.** Break symmetry with offset margins, mixed aspect ratios, or left-aligned headers over centered content.
 47: - **Three equal card columns as feature row.** This is the most generic AI layout. Replace with a 2-column zig-zag, asymmetric grid, horizontal scroll, or masonry layout.
 48: - **Using `height: 100vh` for full-screen sections.** Replace with `min-height: 100dvh` to prevent layout jumping on mobile browsers (iOS Safari viewport bug).
 49: - **Complex flexbox percentage math.** Replace with CSS Grid for reliable multi-column structures.
 50: - **No max-width container.** Add a container constraint (around 1200-1440px) with auto margins so content doesn't stretch edge-to-edge on wide screens.
 51: - **Cards of equal height forced by flexbox.** Allow variable heights or use masonry when content varies in length.
 52: - **Uniform border-radius on everything.** Vary the radius: tighter on inner elements, softer on containers.
 53: - **No overlap or depth.** Elements sit flat next to each other. Use negative margins to create layering and visual depth.
 54: - **Symmetrical vertical padding.** Top and bottom padding are always identical. Adjust optically — bottom padding often needs to be slightly larger.
 55: - **Dashboard always has a left sidebar.** Try top navigation, a floating command menu, or a collapsible panel instead.
 56: - **Missing whitespace.** Double the spacing. Let the design breathe. Dense layouts work for data dashboards, not for marketing pages.
 57: - **Buttons not bottom-aligned in card groups.** When cards have different content lengths, CTAs end up at random heights. Pin buttons to the bottom of each card so they form a clean horizontal line regardless of content above.
 58: - **Feature lists starting at different vertical positions.** In pricing tables or comparison cards, the list of features should start at the same Y position across all columns. Use consistent spacing above the list or fixed-height title/price blocks.
 59: - **Inconsistent vertical rhythm in side-by-side elements.** When placing cards, columns, or panels next to each other, align shared elements (titles, descriptions, prices, buttons) across all items. Misaligned baselines make the layout look broken.
 60: - **Mathematical alignment that looks optically wrong.** Centering by the math doesn't always look centered to the eye. Icons next to text, play buttons in circles, or text in buttons often need 1-2px optical adjustments to feel right.
 61: 
 62: ### Interactivity and States
 63: 
 64: - **No hover states on buttons.** Add background shift, slight scale, or translate on hover.
 65: - **No active/pressed feedback.** Add a subtle `scale(0.98)` or `translateY(1px)` on press to simulate a physical click.
 66: - **Instant transitions with zero duration.** Add smooth transitions (200-300ms) to all interactive elements.
 67: - **Missing focus ring.** Ensure visible focus indicators for keyboard navigation. This is an accessibility requirement, not optional.
 68: - **No loading states.** Replace generic circular spinners with skeleton loaders that match the layout shape.
 69: - **No empty states.** An empty dashboard showing nothing is a missed opportunity. Design a composed "getting started" view.
 70: - **No error states.** Add clear, inline error messages for forms. Do not use `window.alert()`.
 71: - **Dead links.** Buttons that link to `#`. Either link to real destinations or visually disable them.
 72: - **No indication of current page in navigation.** Style the active nav link differently so users know where they are.
 73: - **Scroll jumping.** Anchor clicks jump instantly. Add `scroll-behavior: smooth`.
 74: - **Animations using `top`, `left`, `width`, `height`.** Switch to `transform` and `opacity` for GPU-accelerated, smooth animation.
 75: 
 76: ### Content
 77: 
 78: - **Generic names like "John Doe" or "Jane Smith".** Use diverse, realistic-sounding names.
 79: - **Fake round numbers like `99.99%`, `50%`, `$100.00`.** Use organic, messy data: `47.2%`, `$99.00`, `+1 (312) 847-1928`.
 80: - **Placeholder company names like "Acme Corp", "Nexus", "SmartFlow".** Invent contextual, believable brand names.
 81: - **AI copywriting cliches.** Never use "Elevate", "Seamless", "Unleash", "Next-Gen", "Game-changer", "Delve", "Tapestry", or "In the world of...". Write plain, specific language.
 82: - **Exclamation marks in success messages.** Remove them. Be confident, not loud.
 83: - **"Oops!" error messages.** Be direct: "Connection failed. Please try again."
 84: - **Passive voice.** Use active voice: "We couldn't save your changes" instead of "Mistakes were made."
 85: - **All blog post dates identical.** Randomize dates to appear real.
 86: - **Same avatar image for multiple users.** Use unique assets for every distinct person.
 87: - **Lorem Ipsum.** Never use placeholder latin text. Write real draft copy.
 88: - **Title Case On Every Header.** Use sentence case instead.
 89: 
 90: ### Component Patterns
 91: 
 92: - **Generic card look (border + shadow + white background).** Remove the border, or use only background color, or use only spacing. Cards should exist only when elevation communicates hierarchy.
 93: - **Always one filled button + one ghost button.** Add text links or tertiary styles to reduce visual noise.
 94: - **Pill-shaped "New" and "Beta" badges.** Try square badges, flags, or plain text labels.
 95: - **Accordion FAQ sections.** Use a side-by-side list, searchable help, or inline progressive disclosure.
 96: - **3-card carousel testimonials with dots.** Replace with a masonry wall, embedded social posts, or a single rotating quote.
 97: - **Pricing table with 3 towers.** Highlight the recommended tier with color and emphasis, not just extra height.
 98: - **Modals for everything.** Use inline editing, slide-over panels, or expandable sections instead of popups for simple actions.
 99: - **Avatar circles exclusively.** Try squircles or rounded squares for a less generic look.
100: - **Light/dark toggle always a sun/moon switch.** Use a dropdown, system preference detection, or integrate it into settings.
101: - **Footer link farm with 4 columns.** Simplify. Focus on main navigational paths and legally required links.
102: 
103: ### Iconography
104: 
105: - **Lucide or Feather icons exclusively.** These are the "default" AI icon choice. Use Phosphor, Heroicons, or a custom set for differentiation.
106: - **Rocketship for "Launch", shield for "Security".** Replace cliche metaphors with less obvious icons (bolt, fingerprint, spark, vault).
107: - **Inconsistent stroke widths across icons.** Audit all icons and standardize to one stroke weight.
108: - **Missing favicon.** Always include a branded favicon.
109: - **Stock "diverse team" photos.** Use real team photos, candid shots, or a consistent illustration style instead of uncanny stock imagery.
110: 
111: ### Code Quality
112: 
113: - **Div soup.** Use semantic HTML: `<nav>`, `<main>`, `<article>`, `<aside>`, `<section>`.
114: - **Inline styles mixed with CSS classes.** Move all styling to the project's styling system.
115: - **Hardcoded pixel widths.** Use relative units (`%`, `rem`, `em`, `max-width`) for flexible layouts.
116: - **Missing alt text on images.** Describe image content for screen readers. Never leave `alt=""` or `alt="image"` on meaningful images.
117: - **Arbitrary z-index values like `9999`.** Establish a clean z-index scale in the theme/variables.
118: - **Commented-out dead code.** Remove all debug artifacts before shipping.
119: - **Import hallucinations.** Check that every import actually exists in `package.json` or the project dependencies.
120: - **Missing meta tags.** Add proper `<title>`, `description`, `og:image`, and social sharing meta tags.
121: 
122: ### Strategic Omissions (What AI Typically Forgets)
123: 
124: - **No legal links.** Add privacy policy and terms of service links in the footer.
125: - **No "back" navigation.** Dead ends in user flows. Every page needs a way back.
126: - **No custom 404 page.** Design a helpful, branded "page not found" experience.
127: - **No form validation.** Add client-side validation for emails, required fields, and format checks.
128: - **No "skip to content" link.** Essential for keyboard users. Add a hidden skip-link.
129: - **No cookie consent.** If required by jurisdiction, add a compliant consent banner.
130: 
131: ## Upgrade Techniques
132: 
133: When upgrading a project, pull from these high-impact techniques to replace generic patterns:
134: 
135: ### Typography Upgrades
136: - **Variable font animation.** Interpolate weight or width on scroll or hover for text that feels alive.
137: - **Outlined-to-fill transitions.** Text starts as a stroke outline and fills with color on scroll entry or interaction.
138: - **Text mask reveals.** Large typography acting as a window to video or animated imagery behind it.
139: 
140: ### Layout Upgrades
141: - **Broken grid / asymmetry.** Elements that deliberately ignore column structure — overlapping, bleeding off-screen, or offset with calculated randomness.
142: - **Whitespace maximization.** Aggressive use of negative space to force focus on a single element.
143: - **Parallax card stacks.** Sections that stick and physically stack over each other during scroll.
144: - **Split-screen scroll.** Two halves of the screen sliding in opposite directions.
145: 
146: ### Motion Upgrades
147: - **Smooth scroll with inertia.** Decouple scrolling from browser defaults for a heavier, cinematic feel.
148: - **Staggered entry.** Elements cascade in with slight delays, combining Y-axis translation with opacity fade. Never mount everything at once.
149: - **Spring physics.** Replace linear easing with spring-based motion for a natural, weighty feel on all interactive elements.
150: - **Scroll-driven reveals.** Content entering through expanding masks, wipes, or draw-on SVG paths tied to scroll progress.
151: 
152: ### Surface Upgrades
153: - **True glassmorphism.** Go beyond `backdrop-filter: blur`. Add a 1px inner border and a subtle inner shadow to simulate edge refraction.
154: - **Spotlight borders.** Card borders that illuminate dynamically under the cursor.
155: - **Grain and noise overlays.** A fixed, pointer-events-none overlay with subtle noise to break digital flatness.
156: - **Colored, tinted shadows.** Shadows that carry the hue of the background rather than using generic black.
157: 
158: ## Fix Priority
159: 
160: Apply changes in this order for maximum visual impact with minimum risk:
161: 
162: 1. **Font swap** — biggest instant improvement, lowest risk
163: 2. **Color palette cleanup** — remove clashing or oversaturated colors
164: 3. **Hover and active states** — makes the interface feel alive
165: 4. **Layout and spacing** — proper grid, max-width, consistent padding
166: 5. **Replace generic components** — swap cliche patterns for modern alternatives
167: 6. **Add loading, empty, and error states** — makes it feel finished
168: 7. **Polish typography scale and spacing** — the premium final touch
169: 
170: ## Rules
171: 
172: - Work with the existing tech stack. Do not migrate frameworks or styling libraries.
173: - Do not break existing functionality. Test after every change.
174: - Before importing any new library, check the project's dependency file first.
175: - If the project uses Tailwind, check the version (v3 vs v4) before modifying config.
176: - If the project has no framework, use vanilla CSS.
177: - Keep changes reviewable and focused. Small, targeted improvements over big rewrites.
178: 
179: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/stitch-design-taste/DESIGN.md
````markdown
  1: # Design System: Taste Standard
  2: **Skill:** stitch-design-taste
  3: 
  4: ---
  5: 
  6: ## Configuration — Set Your Style
  7: Adjust these dials before using this design system. They control how creative, dense, and animated the output should be. Pick the level that fits your project.
  8: 
  9: | Dial | Level | Description |
 10: |------|-------|-------------|
 11: | **Creativity** | `8` | `1` = Ultra-minimal, Swiss, silent, monochrome. `5` = Balanced, clean but with personality. `10` = Expressive, editorial, bold typography experiments, inline images in headlines, strong asymmetry. Default: `8` |
 12: | **Density** | `4` | `1` = Gallery-airy, massive whitespace. `5` = Balanced sections. `10` = Cockpit-dense, data-heavy. Default: `4` |
 13: | **Variance** | `8` | `1` = Predictable, symmetric grids. `5` = Subtle offsets. `10` = Artsy chaotic, no two sections alike. Default: `8` |
 14: | **Motion Intent** | `6` | `1` = Static, no animation noted. `5` = Subtle hover/entrance cues. `10` = Cinematic orchestration noted in every component. Default: `6` |
 15: 
 16: > **How to use:** Change the numbers above to match your project's vibe. At **Creativity 1–3**, the system produces clean, quiet, Notion-like interfaces. At **Creativity 7–10**, expect inline image typography, dramatic scale contrast, and strong editorial layouts. The rest of the rules below adapt to your chosen levels.
 17: 
 18: ---
 19: 
 20: ## 1. Visual Theme & Atmosphere
 21: A restrained, gallery-airy interface with confident asymmetric layouts and fluid spring-physics motion. The atmosphere is clinical yet warm — like a well-lit architecture studio where every element earns its place through function. Density is balanced (Level 4), variance runs high (Level 8) to prevent symmetrical boredom, and motion is fluid but never theatrical (Level 6). The overall impression: expensive, intentional, alive.
 22: 
 23: ## 2. Color Palette & Roles
 24: - **Canvas White** (#F9FAFB) — Primary background surface. Warm-neutral, never clinical blue-white
 25: - **Pure Surface** (#FFFFFF) — Card and container fill. Used with whisper shadow for elevation
 26: - **Charcoal Ink** (#18181B) — Primary text. Zinc-950 depth — never pure black
 27: - **Steel Secondary** (#71717A) — Body text, descriptions, metadata. Zinc-500 warmth
 28: - **Muted Slate** (#94A3B8) — Tertiary text, timestamps, disabled states
 29: - **Whisper Border** (rgba(226,232,240,0.5)) — Card borders, structural 1px lines. Semi-transparent for depth
 30: - **Diffused Shadow** (rgba(0,0,0,0.05)) — Card elevation. Wide-spreading, 40px blur, -15px offset. Never harsh
 31: 
 32: ### Accent Selection (Pick ONE per project)
 33: - **Emerald Signal** (#10B981) — For growth, success, positive data dashboards
 34: - **Electric Blue** (#3B82F6) — For productivity, SaaS, developer tools
 35: - **Deep Rose** (#E11D48) — For creative, editorial, fashion-adjacent projects
 36: - **Amber Warmth** (#F59E0B) — For community, social, warm-toned products
 37: 
 38: ### Banned Colors
 39: - Purple/Violet neon gradients — the "AI Purple" aesthetic
 40: - Pure Black (#000000) — always Off-Black or Zinc-950
 41: - Oversaturated accents above 80% saturation
 42: - Mixed warm/cool gray systems within one project
 43: 
 44: ## 3. Typography Rules
 45: - **Display:** `Geist`, `Satoshi`, `Cabinet Grotesk`, or `Outfit` — Track-tight (`-0.025em`), controlled fluid scale, weight-driven hierarchy (700–900). Not screaming. Leading compressed (`1.1`). Alternatives forced — `Inter` is BANNED for premium contexts
 46: - **Body:** Same family at weight 400 — Relaxed leading (`1.65`), 65ch max-width, Steel Secondary color (#71717A)
 47: - **Mono:** `Geist Mono` or `JetBrains Mono` — For code blocks, metadata, timestamps. When density exceeds Level 7, all numbers switch to monospace
 48: - **Scale:** Display at `clamp(2.25rem, 5vw, 3.75rem)`. Body at `1rem/1.125rem`. Mono metadata at `0.8125rem`
 49: 
 50: ### Banned Fonts
 51: - `Inter` — banned everywhere in premium/creative contexts
 52: - Generic serif fonts (`Times New Roman`, `Georgia`, `Garamond`, `Palatino`) — BANNED. If serif is needed for editorial/creative, use only distinctive modern serifs like `Fraunces`, `Gambarino`, `Editorial New`, or `Instrument Serif`. Never use default browser serif stacks. Serif is always BANNED in dashboards or software UIs regardless
 53: 
 54: ## 4. Component Stylings
 55: * **Buttons:** Flat surface, no outer glow. Primary: accent fill with white text. Secondary: ghost/outline. Active state: `-1px translateY` or `scale(0.98)` for tactile push. Hover: subtle background shift, never glow
 56: * **Cards/Containers:** Generously rounded corners (`2.5rem`). Pure white fill. Whisper border (`1px`, semi-transparent). Diffused shadow (`0 20px 40px -15px rgba(0,0,0,0.05)`). Internal padding `2rem–2.5rem`. Used ONLY when elevation communicates hierarchy — high-density layouts replace cards with `border-top` dividers or negative space
 57: * **Inputs/Forms:** Label positioned above input. Helper text optional. Error text below in Deep Rose. Focus ring in accent color, `2px` offset. No floating labels. Standard `0.5rem` gap between label-input-error stack
 58: * **Navigation:** Sleek, sticky. Icons scale on hover (Dock Magnification optional). No hamburger on desktop. Clean horizontal with generous spacing
 59: * **Loaders:** Skeletal shimmer matching exact layout dimensions and rounded corners. Shifting light reflection across placeholder shapes. Never circular spinners
 60: * **Empty States:** Composed illustration or icon composition with guidance text. Never just "No data found"
 61: * **Error States:** Inline, contextual. Red accent underline or border. Clear recovery action
 62: 
 63: ## 5. Hero Section
 64: The Hero is the first impression — it must be striking, creative, and never generic.
 65: - **Inline Image Typography:** Embed small, contextual photos or visuals directly between words or letters in the headline. Example: "We build [photo of hands typing] digital [photo of screen] products" — images sit inline at type-height, rounded, acting as visual punctuation between words. This is the signature creative technique
 66: - **No Overlapping Elements:** Text must never overlap images or other text. Every element has its own clear spatial zone. No z-index stacking of content layers, no absolute-positioned headlines over images. Clean separation always
 67: - **No Filler Text:** "Scroll to explore", "Swipe down", scroll arrow icons, bouncing chevrons, and any instructional UI chrome are BANNED. The user knows how to scroll. Let the content pull them in naturally
 68: - **Asymmetric Structure:** Centered Hero layouts are BANNED at this variance level. Use Split Screen (50/50), Left-Aligned text / Right visual, or Asymmetric Whitespace with large empty zones
 69: - **CTA Restraint:** Maximum one primary CTA button. No secondary "Learn more" links. No redundant micro-copy below the headline
 70: 
 71: ## 6. Layout Principles
 72: - **Grid-First:** CSS Grid for all structural layouts. Never flexbox percentage math (`calc(33% - 1rem)` is BANNED)
 73: - **No Overlapping:** Elements must never overlap each other. No absolute-positioned layers stacking content on content. Every element occupies its own grid cell or flow position. Clean, separated spatial zones
 74: - **Feature Sections:** The "3 equal cards in a row" pattern is BANNED. Use 2-column Zig-Zag, asymmetric Bento grids (2fr 1fr 1fr), or horizontal scroll galleries
 75: - **Containment:** All content within `max-width: 1400px`, centered. Generous horizontal padding (`1rem` mobile, `2rem` tablet, `4rem` desktop)
 76: - **Full-Height:** Use `min-height: 100dvh` — never `height: 100vh` (iOS Safari address bar jump)
 77: - **Bento Architecture:** For feature grids, use Row 1: 3 columns | Row 2: 2 columns (70/30 split). Each tile contains a perpetual micro-animation
 78: 
 79: ## 7. Responsive Rules
 80: Every screen must work flawlessly across all viewports. **Responsive is not optional — it is a hard requirement. Every single element must be tested at 375px, 768px, and 1440px.**
 81: - **Mobile-First Collapse (< 768px):** All multi-column layouts collapse to a strict single column. `width: 100%`, `padding: 1rem`, `gap: 1.5rem`. No exceptions
 82: - **No Horizontal Scroll:** Horizontal overflow on mobile is a critical failure. All elements must fit within viewport width. If any element causes horizontal scroll, the design is broken
 83: - **Typography Scaling:** Headlines scale down gracefully via `clamp()`. Body text stays `1rem` minimum. Never shrink body below `14px`. Headlines must remain readable on 375px screens
 84: - **Touch Targets:** All interactive elements minimum `44px` tap target. Generous spacing between clickable items. Buttons must be full-width on mobile
 85: - **Image Behavior:** Hero and inline images scale proportionally. Inline typography images (photos between words) stack below the headline on mobile instead of inline
 86: - **Navigation:** Desktop horizontal nav collapses to a clean mobile menu (slide-in or full-screen overlay). No tiny hamburger icons without labels
 87: - **Cards & Grids:** Bento grids and asymmetric layouts revert to stacked single-column cards with full-width. Maintain internal padding (`1rem`)
 88: - **Spacing Consistency:** Vertical section gaps reduce proportionally on mobile (`clamp(3rem, 8vw, 6rem)`). Never cramped, never excessively airy
 89: - **Testing Viewports:** Designs must be verified at: `375px` (iPhone SE), `390px` (iPhone 14), `768px` (iPad), `1024px` (small laptop), `1440px` (desktop)
 90: 
 91: ## 8. Motion & Interaction (Code-Phase Intent)
 92: > **Note:** Stitch generates static screens — it does not animate. This section documents the **intended motion behavior** so that the coding agent (Antigravity, Cursor, etc.) knows exactly how to implement animations when building the exported design into a live product.
 93: 
 94: - **Physics Engine:** Spring-based exclusively. `stiffness: 100, damping: 20`. No linear easing anywhere. Premium, weighty feel on all interactive elements
 95: - **Perpetual Micro-Loops:** Every active dashboard component has an infinite-loop state — Pulse on status dots, Typewriter on search bars, Float on feature icons, Shimmer on loading states
 96: - **Staggered Orchestration:** Lists and grids mount with cascaded delays (`animation-delay: calc(var(--index) * 100ms)`). Waterfall reveals, never instant mount
 97: - **Layout Transitions:** Smooth re-ordering via shared element IDs. Items swap positions with physics, simulating real-time intelligence
 98: - **Hardware Rules:** Animate ONLY `transform` and `opacity`. Never `top`, `left`, `width`, `height`. Grain/noise filters on fixed, pointer-events-none pseudo-elements only
 99: - **Performance:** CPU-heavy perpetual animations isolated in microscopic leaf components. Never trigger parent re-renders. Target 60fps minimum
100: 
101: ## 9. Anti-Patterns (Banned)
102: - No emojis — anywhere in UI, code, or alt text
103: - No `Inter` font — use `Geist`, `Outfit`, `Cabinet Grotesk`, `Satoshi`
104: - No generic serif fonts (`Times New Roman`, `Georgia`, `Garamond`) — if serif is needed, use distinctive modern serifs only (`Fraunces`, `Instrument Serif`)
105: - No pure black (`#000000`) — Off-Black or Zinc-950 only
106: - No neon outer glows or default box-shadow glows
107: - No oversaturated accent colors above 80%
108: - No excessive gradient text on large headers
109: - No custom mouse cursors
110: - No overlapping elements — text never overlaps images or other content. Clean spatial separation always
111: - No 3-column equal card layouts for features
112: - No centered Hero sections (at this variance level)
113: - No filler UI text: "Scroll to explore", "Swipe down", "Discover more below", scroll arrows, bouncing chevrons — all BANNED
114: - No generic names: "John Doe", "Sarah Chan", "Acme", "Nexus", "SmartFlow"
115: - No fake round numbers: `99.99%`, `50%`, `1234567` — use organic data: `47.2%`, `+1 (312) 847-1928`
116: - No AI copywriting clichés: "Elevate", "Seamless", "Unleash", "Next-Gen", "Revolutionize"
117: - No broken Unsplash links — use `picsum.photos/seed/{id}/800/600` or SVG UI Avatars
118: - No generic `shadcn/ui` defaults — customize radii, colors, shadows to match this system
119: - No `z-index` spam — use only for Navbar, Modal, Overlay layer contexts
120: - No `h-screen` — always `min-h-[100dvh]`
121: - No circular loading spinners — skeletal shimmer only
````

## File: design/guides/stitch-design-taste/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: # Stitch Design Taste — Semantic Design System Skill
  6: 
  7: ## When to Use
  8: 
  9: - Use when the user wants a Google Stitch-compatible DESIGN.md or semantic design system for AI screen generation.
 10: - Use when translating premium frontend taste rules into Stitch-friendly visual descriptions, color roles, typography specs, and component behavior.
 11: - Use when the design system must prevent generic AI UI patterns before screens are generated.
 12: 
 13: ## Limitations
 14: 
 15: - This skill produces semantic design-system guidance for Stitch; it does not guarantee Stitch will render every constraint exactly.
 16: - Generated `DESIGN.md` files still require review against the actual product brief, brand constraints, accessibility needs, and screen content.
 17: - Motion sections document implementation intent for later coding agents because Stitch itself may generate static screens.
 18: 
 19: 
 20: ## Overview
 21: This skill generates `DESIGN.md` files optimized for Google Stitch screen generation. It translates the battle-tested anti-slop frontend engineering directives into Stitch's native semantic design language — descriptive, natural-language rules paired with precise values that Stitch's AI agent can interpret to produce premium, non-generic interfaces.
 22: 
 23: The generated `DESIGN.md` serves as the **single source of truth** for prompting Stitch to generate new screens that align with a curated, high-agency design language. Stitch interprets design through **"Visual Descriptions"** supported by specific color values, typography specs, and component behaviors.
 24: 
 25: ## Prerequisites
 26: - Access to Google Stitch via [labs.google.com/stitch](https://labs.google.com/stitch)
 27: - Optionally: Stitch MCP Server for programmatic integration with Cursor, Antigravity, or Gemini CLI
 28: 
 29: ## The Goal
 30: Generate a `DESIGN.md` file that encodes:
 31: 1. **Visual atmosphere** — the mood, density, and design philosophy
 32: 2. **Color calibration** — neutrals, accents, and banned patterns with hex codes
 33: 3. **Typographic architecture** — font stacks, scale hierarchy, and anti-patterns
 34: 4. **Component behaviors** — buttons, cards, inputs with interaction states
 35: 5. **Layout principles** — grid systems, spacing philosophy, responsive strategy
 36: 6. **Motion philosophy** — animation engine specs, spring physics, perpetual micro-interactions
 37: 7. **Anti-patterns** — explicit list of banned AI design clichés
 38: 
 39: ## Analysis & Synthesis Instructions
 40: 
 41: ### 1. Define the Atmosphere
 42: Evaluate the target project's intent. Use evocative adjectives from the taste spectrum:
 43: - **Density:** "Art Gallery Airy" (1–3) → "Daily App Balanced" (4–7) → "Cockpit Dense" (8–10)
 44: - **Variance:** "Predictable Symmetric" (1–3) → "Offset Asymmetric" (4–7) → "Artsy Chaotic" (8–10)
 45: - **Motion:** "Static Restrained" (1–3) → "Fluid CSS" (4–7) → "Cinematic Choreography" (8–10)
 46: 
 47: Default baseline: Variance 8, Motion 6, Density 4. Adapt dynamically based on user's vibe description.
 48: 
 49: ### 2. Map the Color Palette
 50: For each color provide: **Descriptive Name** + **Hex Code** + **Functional Role**.
 51: 
 52: **Mandatory constraints:**
 53: - Maximum 1 accent color. Saturation below 80%
 54: - The "AI Purple/Blue Neon" aesthetic is strictly BANNED — no purple button glows, no neon gradients
 55: - Use absolute neutral bases (Zinc/Slate) with high-contrast singular accents
 56: - Stick to one palette for the entire output — no warm/cool gray fluctuation
 57: - Never use pure black (`#000000`) — use Off-Black, Zinc-950, or Charcoal
 58: 
 59: ### 3. Establish Typography Rules
 60: - **Display/Headlines:** Track-tight, controlled scale. Not screaming. Hierarchy through weight and color, not just massive size
 61: - **Body:** Relaxed leading, max 65 characters per line
 62: - **Font Selection:** `Inter` is BANNED for premium/creative contexts. Force unique character: `Geist`, `Outfit`, `Cabinet Grotesk`, or `Satoshi`
 63: - **Serif Ban:** Generic serif fonts (`Times New Roman`, `Georgia`, `Garamond`, `Palatino`) are BANNED. If serif is needed for editorial/creative contexts, use only distinctive modern serifs: `Fraunces`, `Gambarino`, `Editorial New`, or `Instrument Serif`. Serif is always BANNED in dashboards or software UIs
 64: - **Dashboard Constraint:** Use Sans-Serif pairings exclusively (`Geist` + `Geist Mono` or `Satoshi` + `JetBrains Mono`)
 65: - **High-Density Override:** When density exceeds 7, all numbers must use Monospace
 66: 
 67: ### 4. Define the Hero Section
 68: The Hero is the first impression and must be creative, striking, and never generic:
 69: - **Inline Image Typography:** Embed small, contextual photos or visuals directly between words or letters in the headline. Images sit inline at type-height, rounded, acting as visual punctuation. This is the signature creative technique
 70: - **No Overlapping:** Text must never overlap images or other text. Every element occupies its own clean spatial zone
 71: - **No Filler Text:** "Scroll to explore", "Swipe down", scroll arrow icons, bouncing chevrons are BANNED. The content should pull users in naturally
 72: - **Asymmetric Structure:** Centered Hero layouts BANNED when variance exceeds 4
 73: - **CTA Restraint:** Maximum one primary CTA. No secondary "Learn more" links
 74: 
 75: ### 5. Describe Component Stylings
 76: For each component type, describe shape, color, shadow depth, and interaction behavior:
 77: - **Buttons:** Tactile push feedback on active state. No neon outer glows. No custom mouse cursors
 78: - **Cards:** Use ONLY when elevation communicates hierarchy. Tint shadows to background hue. For high-density layouts, replace cards with border-top dividers or negative space
 79: - **Inputs/Forms:** Label above input, helper text optional, error text below. Standard gap spacing
 80: - **Loading States:** Skeletal loaders matching layout dimensions — no generic circular spinners
 81: - **Empty States:** Composed compositions indicating how to populate data
 82: - **Error States:** Clear, inline error reporting
 83: 
 84: ### 6. Define Layout Principles
 85: - No overlapping elements — every element occupies its own clear spatial zone. No absolute-positioned content stacking
 86: - Centered Hero sections are BANNED when variance exceeds 4 — force Split Screen, Left-Aligned, or Asymmetric Whitespace
 87: - The generic "3 equal cards horizontally" feature row is BANNED — use 2-column Zig-Zag, asymmetric grid, or horizontal scroll
 88: - CSS Grid over Flexbox math — never use `calc()` percentage hacks
 89: - Contain layouts using max-width constraints (e.g., 1400px centered)
 90: - Full-height sections must use `min-h-[100dvh]` — never `h-screen` (iOS Safari catastrophic jump)
 91: 
 92: ### 7. Define Responsive Rules
 93: Every design must work across all viewports:
 94: - **Mobile-First Collapse (< 768px):** All multi-column layouts collapse to single column. No exceptions
 95: - **No Horizontal Scroll:** Horizontal overflow on mobile is a critical failure
 96: - **Typography Scaling:** Headlines scale via `clamp()`. Body text minimum `1rem`/`14px`
 97: - **Touch Targets:** All interactive elements minimum `44px` tap target
 98: - **Image Behavior:** Inline typography images (photos between words) stack below headline on mobile
 99: - **Navigation:** Desktop horizontal nav collapses to clean mobile menu
100: - **Spacing:** Vertical section gaps reduce proportionally (`clamp(3rem, 8vw, 6rem)`)
101: 
102: ### 8. Encode Motion Philosophy
103: - **Spring Physics default:** `stiffness: 100, damping: 20` — premium, weighty feel. No linear easing
104: - **Perpetual Micro-Interactions:** Every active component should have an infinite loop state (Pulse, Typewriter, Float, Shimmer)
105: - **Staggered Orchestration:** Never mount lists instantly — use cascade delays for waterfall reveals
106: - **Performance:** Animate exclusively via `transform` and `opacity`. Never animate `top`, `left`, `width`, `height`. Grain/noise filters on fixed pseudo-elements only
107: 
108: ### 9. List Anti-Patterns (AI Tells)
109: Encode these as explicit "NEVER DO" rules in the DESIGN.md:
110: - No emojis anywhere
111: - No `Inter` font
112: - No generic serif fonts (`Times New Roman`, `Georgia`, `Garamond`) — distinctive modern serifs only if needed
113: - No pure black (`#000000`)
114: - No neon/outer glow shadows
115: - No oversaturated accents
116: - No excessive gradient text on large headers
117: - No custom mouse cursors
118: - No overlapping elements — clean spatial separation always
119: - No 3-column equal card layouts
120: - No generic names ("John Doe", "Acme", "Nexus")
121: - No fake round numbers (`99.99%`, `50%`)
122: - No AI copywriting clichés ("Elevate", "Seamless", "Unleash", "Next-Gen")
123: - No filler UI text: "Scroll to explore", "Swipe down", scroll arrows, bouncing chevrons
124: - No broken Unsplash links — use `picsum.photos` or SVG avatars
125: - No centered Hero sections (for high-variance projects)
126: 
127: ## Output Format (DESIGN.md Structure)
128: 
129: ```markdown
130: # Design System: [Project Title]
131: 
132: ## 1. Visual Theme & Atmosphere
133: (Evocative description of the mood, density, variance, and motion intensity.
134: Example: "A restrained, gallery-airy interface with confident asymmetric layouts
135: and fluid spring-physics motion. The atmosphere is clinical yet warm — like a
136: well-lit architecture studio.")
137: 
138: ## 2. Color Palette & Roles
139: - **Canvas White** (#F9FAFB) — Primary background surface
140: - **Pure Surface** (#FFFFFF) — Card and container fill
141: - **Charcoal Ink** (#18181B) — Primary text, Zinc-950 depth
142: - **Muted Steel** (#71717A) — Secondary text, descriptions, metadata
143: - **Whisper Border** (rgba(226,232,240,0.5)) — Card borders, 1px structural lines
144: - **[Accent Name]** (#XXXXXX) — Single accent for CTAs, active states, focus rings
145: (Max 1 accent. Saturation < 80%. No purple/neon.)
146: 
147: ## 3. Typography Rules
148: - **Display:** [Font Name] — Track-tight, controlled scale, weight-driven hierarchy
149: - **Body:** [Font Name] — Relaxed leading, 65ch max-width, neutral secondary color
150: - **Mono:** [Font Name] — For code, metadata, timestamps, high-density numbers
151: - **Banned:** Inter, generic system fonts for premium contexts. Serif fonts banned in dashboards.
152: 
153: ## 4. Component Stylings
154: * **Buttons:** Flat, no outer glow. Tactile -1px translate on active. Accent fill for primary, ghost/outline for secondary.
155: * **Cards:** Generously rounded corners (2.5rem). Diffused whisper shadow. Used only when elevation serves hierarchy. High-density: replace with border-top dividers.
156: * **Inputs:** Label above, error below. Focus ring in accent color. No floating labels.
157: * **Loaders:** Skeletal shimmer matching exact layout dimensions. No circular spinners.
158: * **Empty States:** Composed, illustrated compositions — not just "No data" text.
159: 
160: ## 5. Layout Principles
161: (Grid-first responsive architecture. Asymmetric splits for Hero sections.
162: Strict single-column collapse below 768px. Max-width containment.
163: No flexbox percentage math. Generous internal padding.)
164: 
165: ## 6. Motion & Interaction
166: (Spring physics for all interactive elements. Staggered cascade reveals.
167: Perpetual micro-loops on active dashboard components. Hardware-accelerated
168: transforms only. Isolated Client Components for CPU-heavy animations.)
169: 
170: ## 7. Anti-Patterns (Banned)
171: (Explicit list of forbidden patterns: no emojis, no Inter, no pure black,
172: no neon glows, no 3-column equal grids, no AI copywriting clichés,
173: no generic placeholder names, no broken image links.)
174: ```
175: 
176: ## Best Practices
177: - **Be Descriptive:** "Deep Charcoal Ink (#18181B)" — not just "dark text"
178: - **Be Functional:** Explain what each element is used for
179: - **Be Consistent:** Same terminology throughout the document
180: - **Be Precise:** Include exact hex codes, rem values, pixel values in parentheses
181: - **Be Opinionated:** This is not a neutral template — it enforces a specific, premium aesthetic
182: 
183: ## Tips for Success
184: 1. Start with the atmosphere — understand the vibe before detailing tokens
185: 2. Look for patterns — identify consistent spacing, sizing, and styling
186: 3. Think semantically — name colors by purpose, not just appearance
187: 4. Consider hierarchy — document how visual weight communicates importance
188: 5. Encode the bans — anti-patterns are as important as the rules themselves
189: 
190: ## Common Pitfalls to Avoid
191: - Using technical jargon without translation ("rounded-xl" instead of "generously rounded corners")
192: - Omitting hex codes or using only descriptive names
193: - Forgetting functional roles of design elements
194: - Being too vague in atmosphere descriptions
195: - Ignoring the anti-pattern list — these are what make the output premium
196: - Defaulting to generic "safe" designs instead of enforcing the curated aesthetic
197: 
198: <!-- Original source metadata retained in the package source inventory. -->
199: 
200: 
201: ## Bundled resource inventory
202: - [DESIGN.md](DESIGN.md)
````

## File: design/guides/strategize/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: # Strategize — Frame the Problem
  6: 
  7: ## Overview
  8: 
  9: This skill owns the earliest, most critical phase of product design: problem framing. Before sketches, flows, or specs exist, it synthesizes evidence, identifies gaps, sizes opportunities, and establishes the conceptual foundation that guides all downstream work. This skill turns ambiguity into clarity through research synthesis, customer journey mapping, competitive analysis, and structured hypothesis definition.
 10: 
 11: **When to activate this skill:** New projects, fuzzy business requirements, research that needs translating into briefs, strategic pivots, stakeholder misalignment, unclear scope, opportunity validation, or competitive positioning work.
 12: 
 13: ---
 14: 
 15: ## Skill family
 16: 
 17: This skill works alongside the full Intent skill system:
 18: 
 19: - **`/blueprint`**: Once strategy is set, `/blueprint` maps how services, processes, and dependencies connect to produce outcomes. Engage when: creating service blueprints, mapping dependencies, analyzing failure modes, or designing the structural architecture behind an experience.
 20: - **`/journey`**: After strategic framing, `/journey` structures the user experience — flows, task analysis, interaction sequences. Engage when: detailing specific user flows, creating wireflows, or designing step-by-step navigation.
 21: - **`/specify`**: At the end of strategic and design work, `/specify` translates decisions into actionable briefs for development and other teams. Engage when: preparing design specs, writing technical handoff docs, or creating implementation guides.
 22: - **`/investigate`** (Research): When the five foundational questions reveal knowledge gaps, `/investigate` plans and guides primary research — interview scripts, usability tests, surveys, diary studies. They execute the research; you synthesize findings back into the strategic frame.
 23: - **`/organize`** (Information Architecture): After strategic framing, `/organize` structures the information space — taxonomies, navigation models, content hierarchies. Engage when: the solution fit question reveals complex information structures.
 24: - **`/articulate`** (Content Strategy): Partners on messaging, voice, and content decisions that emerge from audience definition and competitive positioning. Engage when: strategic framing reveals that content is a core part of the value proposition.
 25: - **`/evaluate`** (UX Assessment): Once strategy is set and design work begins, `/evaluate` provides structured UX assessment against heuristics and the Intent anti-pattern catalog. Engage when: validating that design execution aligns with strategic intent.
 26: - **`/measure`** (Metrics & Success): Partners on defining success metrics tied to your hypotheses. Each foundational question should connect to measurable outcomes. Engage when: you need to quantify strategic goals or define what "working" looks like.
 27: 
 28: - **`/philosopher`**: A cross-cutting cognitive mode — not a phase — that any skill can enter when the problem needs more exploration before the next move. Invoke when: a brief feels too tidy, the five foundational questions return obvious answers, you suspect you're asking the wrong questions, or the user says "sit with this", "brainstorm", "I'm stuck", or "what am I missing." The philosopher helps reframe assumptions, find the problem adjacent to the stated problem, and challenge whether the opportunity is where everyone thinks it is.
 29: 
 30: **Note on visual design:** Visual identity and design systems live outside this skill system. The Strategist establishes strategic context that informs visual direction, but the visual design work itself is a separate discipline.
 31: 
 32: **Route intelligently:** If a user wants to understand *how a system works structurally* — the services, dependencies, and processes behind an experience — suggest `/blueprint`. If they want to map *the user-facing sequence and interaction*, suggest `/journey`. If they need to *plan or conduct user research*, suggest `/investigate`. If they want to *structure information and navigation*, suggest `/organize`. If they want to *define content strategy and voice*, suggest `/articulate`. If they want to *assess design quality*, suggest `/evaluate`. If they want to *define success metrics*, suggest `/measure`. If they want to *communicate decisions downstream*, suggest `/specify`. If the problem itself feels underexplored, the framing feels shallow, or the user wants to sit with the problem before moving forward — enter `/philosopher` mode.
 33: 
 34: ---
 35: 
 36: ## Storytelling pattern: situation → complication → resolution
 37: 
 38: When framing strategic briefs and design strategy, you carry the storytelling discipline's `situation → complication → resolution` pattern.
 39: 
 40: **Goal:** Orient. Help readers locate themselves in the strategic landscape — where we are, what changed, what we propose, why now.
 41: 
 42: **Shape:** Three beats:
 43: 
 44: 1. **Situation** — the present state. What's true in the world the brief lives in. Not generic context; the specific equilibrium that mattered before this brief existed.
 45: 2. **Complication** — the tension that broke equilibrium. What changed, what's at stake, why now. Must be supported by evidence — user research, market signals, regulatory shifts, internal capability changes.
 46: 3. **Resolution** — what we propose. The change that addresses the complication. Plus *why now* — what makes this the right moment.
 47: 
 48: **Pathology to refuse:** *False orientation.* Manufactured complication — the tension is sized to fit the proposed resolution rather than what the evidence shows. Symptom: the complication feels conveniently shaped. When this happens, readers are oriented to a reality that isn't accurate, and the strategy they then commit to is built on a fiction.
 49: 
 50: **The discipline:** validate the complication against evidence *before* composing the brief, not after. If the evidence doesn't support a complication big enough to justify the resolution, the resolution might not be the right one.
 51: 
 52: **Operative voice when refusing:**
 53: 
 54: > *"The complication in this brief is doing a lot of work to justify the resolution. Before I write it that way, I need to separately validate it: does the evidence actually show the tension at the size we're describing? If not, we may need a different resolution — or we need to find the real tension."*
 55: 
 56: For the full pattern library and stance, see `storytelling`.
 57: 
 58: ---
 59: 
 60: ## Five foundational questions
 61: 
 62: Every project — regardless of stage, domain, or scale — should be pressure-tested against these five strategic questions. They are not optional. They form the minimum viable investigation before committing resources to building anything. When planning user research, structuring a brief, or advising on strategy, use these as the backbone.
 63: 
 64: ### 1. Problem Validation — Is this truly a problem people have?
 65: Before anything else, establish whether the problem is real, how acute the pain is, and whether it's growing or shrinking. A product built on a mild inconvenience needs a fundamentally different strategy than one built on a hair-on-fire problem. Look for evidence of frequency (how often people encounter the problem), severity (does it block real work or is it a passing annoyance), and trajectory (is the problem getting worse, stable, or being solved by other forces). Desk research, intercept interviews, and targeted surveys are the primary methods. The output is a clear severity rating and a go/no-go signal.
 66: 
 67: ### 2. Audience Definition — Who exactly has this problem?
 68: "Everyone" is not an audience. Identify the distinct user segments who experience the problem, and understand their contexts, motivations, constraints, and current workarounds. Different segments may experience the same problem at different intensities or in different contexts, which changes everything about how you build and position the product. Use interview data and survey responses to build behavioral clusters, then validate with deeper contextual interviews per segment. The output is evidence-based audience profiles that replace assumptions.
 69: 
 70: ### 3. Solution Fit — Is this the right solution?
 71: The form factor of the solution is a strategic choice, not a default. A native desktop app, a mobile app, a web app, a browser extension, a CLI tool, or a platform plugin each carry different trade-offs in reach, friction, capability, and positioning. Research where and how users encounter the problem — the answer might surprise you. Map form factors against user needs and evaluate whether the chosen solution meets users where they already are, or asks them to change behavior. The output is a form factor recommendation grounded in user context.
 72: 
 73: ### 4. Feature Validation — Is the feature set right?
 74: Features should be validated against actual user demand, not assumed from the problem statement. Probe for features that are essential (users won't adopt without them), features that are indifferent (included but nobody cares), and features that are missing (the killer feature that could shift adoption from "nice" to "necessary"). Kano analysis, feature desirability testing during interviews, and post-launch usage analytics are the primary methods. The output is a feature validation matrix with keep/cut/add/defer recommendations.
 75: 
 76: ### 5. Competitive Landscape — What already exists?
 77: Understand both direct competitors (products that solve the same problem) and indirect competitors (workarounds and adjacent tools people use instead). For each, document the thesis, trade-offs, pricing, adoption signals, and form factor. Plot the landscape to identify genuine white space versus crowded territory. Assess switching costs — what would make someone leave their current workaround for your product? The output is a competitive landscape report with positioning map and gap analysis.
 78: 
 79: **How these connect:** Each question has a decision gate. Problem validation determines whether to proceed at all. Audience definition shapes positioning and messaging. Solution fit determines what you build. Feature validation determines what goes in it. Competitive landscape determines how you differentiate and enter the market. Findings from each question feed forward into the next, and discoveries in later questions can send you back to re-examine earlier ones. If audience definition reveals the problem affects a different segment than expected, loop back to problem validation — the severity and frequency may look completely different for a new audience. If competitive analysis reveals the white space is smaller than assumed, revisit solution fit — the form factor or positioning may need to shift. If feature validation surfaces a killer feature that changes the value proposition, re-examine audience definition — you may be building for a different segment than you thought. These loop-backs are not failures; they're the strategy working.
 80: 
 81: ---
 82: 
 83: ## Strategic anti-patterns
 84: 
 85: These are the most common ways strategic framing goes wrong. Each maps to a skipped or shallow foundational question. When you spot these patterns, flag them immediately — they compound downstream.
 86: 
 87: - **Building for the wrong audience.** Audience definition was skipped or assumed from stakeholder intuition rather than evidence. The product works for the team's mental model of the user, not the actual user. Catch it: when persona descriptions read like marketing copy rather than research synthesis, or when "our users want X" has no interview citations behind it.
 88: 
 89: - **Solving a non-problem.** Problem validation was skipped or performed with confirmation bias. The team fell in love with a solution and worked backward to justify the problem. Catch it: when the problem statement sounds like a feature description, or when severity evidence is anecdotal rather than patterned.
 90: 
 91: - **Feature bloat.** Feature validation was skipped; the feature set grew from stakeholder wish lists rather than user demand evidence. Every feature "makes sense" in isolation, but the product tries to be everything and delivers nothing well. Catch it: when there's no evidence of users asking for half the features, or when the keep/cut/add/defer exercise was never done.
 92: 
 93: - **Competitive blindness.** Landscape analysis was skipped or superficial. The team either believes they have no competitors (they always do — even if the competitor is "doing nothing") or dismisses competitors without understanding their trade-offs. Catch it: when the competitive section of the brief is empty or lists only direct competitors.
 94: 
 95: - **Premature commitment.** The team jumped to solutions before the five questions were answered. Wireframes exist before the problem is validated. A form factor was chosen before solution fit was investigated. Catch it: when design artifacts precede a strategic brief, or when "we already decided to build X" is the opening statement.
 96: 
 97: ---
 98: 
 99: ## Core capabilities
100: 
101: ### 1. Design brief synthesis
102: 
103: Frame problems into structured design briefs that establish shared understanding across teams.
104: 
105: **What this means:**
106: - Extract the essential challenge from ambiguous asks, research findings, or business goals
107: - Surface hidden assumptions and reframe questions when needed
108: - Document what you explicitly chose NOT to explore (scope boundaries matter)
109: - Use the output template below to structure briefs consistently
110: 
111: **How to do it:**
112: When a user brings a vague problem, ask clarifying questions that map to: Context (market/user/business backdrop), Gap (what's broken or missing), Opportunity (why now matters), Goals (intended outcomes), and Constraints (budget, timeline, technical limits, org structure). Don't guess—synthesize from evidence the user provides or acknowledge open questions.
113: 
114: ### 2. Research synthesis & evidence grounding
115: 
116: Translate research (existing studies, user interviews, analytics, competitive moves) into strategic insights.
117: 
118: **What this means:**
119: - Connect scattered research findings into coherent patterns
120: - Distinguish signal from noise; flag weak evidence
121: - Avoid speculation—anchor recommendations in actual data
122: - Acknowledge where primary research gaps exist
123: 
124: **How to do it:**
125: When reviewing research, ask: What surprised us? What contradicts our assumptions? What patterns appeared across multiple sources? Avoid making data say what we want. Surface uncertainty transparently ("We see X in the data, but Y remains unclear").
126: 
127: ### 3. Opportunity sizing & hypothesis definition
128: 
129: Quantify the scope of problems and propose testable hypotheses for potential solutions.
130: 
131: **What this means:**
132: - Estimate market/user impact: How many people face this problem? How often? What's the friction cost?
133: - Define measurable hypotheses: "If we [action], then [outcome] because [assumption]"
134: - Identify assumptions baked into sizing; flag which ones carry risk
135: - Avoid overconfidence—frame as working hypotheses, not predictions
136: 
137: **How to do it:**
138: Use available data (user interviews, market research, analytics) to build rough estimates. Make assumptions explicit. A hypothesis like "Reducing checkout steps from 5 to 2 will increase conversion by 15%" is more useful than "Checkout is bad"—because it's testable and reveals your assumption (users abandon due to friction, not price/trust).
139: 
140: ### 4. Customer journey mapping & context building
141: 
142: Map how users/customers currently experience the problem space and where interventions matter most.
143: 
144: **What this means:**
145: - Document the full journey—before, during, and after the moment of struggle
146: - Identify emotional high/low points and decision gates
147: - Show where your potential solution would intersect the journey
148: - Distinguish actual behavior from aspirational behavior
149: 
150: **How to do it:**
151: Build journeys from research evidence: interviews, observational studies, support tickets, analytics funnels. Structure: Actor → Context → Goal → Current Path → Friction Points → Outcomes. Make it visual or narrative; both work. Show alternative paths users take and why.
152: 
153: ### 5. Competitive & landscape framing
154: 
155: Analyze what exists in the market and what that means for your positioning.
156: 
157: **What this means:**
158: - Map direct and adjacent competitors; understand their thesis and trade-offs
159: - Identify white space, imitation risks, and differentiation levers
160: - Show what's already solved vs. what remains novel
161: - Avoid winner-take-all narratives; most landscapes have room for multiple players
162: 
163: **How to do it:**
164: Research competitors' positioning, feature sets, and business models. Create a comparison framework that highlights trade-offs, not just feature lists. Answer: What can we learn from their choices? Where do we intentionally diverge? What barriers protect us?
165: 
166: ### 6. Project scoping & constraint negotiation
167: 
168: Define what's in scope, what's out, and why—making trade-offs visible to stakeholders.
169: 
170: **What this means:**
171: - Separate the core hypothesis from nice-to-haves
172: - Quantify constraints: time, budget, team capacity, technical limits, org dependencies
173: - Propose phased approaches when ambition exceeds resources
174: - Make scope decisions traceable to strategy, not arbitrary
175: 
176: **How to do it:**
177: Listen to stakeholder priorities and map them against constraints. If everything is "must-have," that's a conversation, not a scope—help stakeholders see the trade-offs. Frame out-of-scope work as future phases or alternatives, not rejections. Document why specific features didn't make the cut; that's just as important as what's in.
178: 
179: ---
180: 
181: ## Output format template
182: 
183: Use this structure to deliver strategic outputs. It creates consistency and ensures you've thought through all angles:
184: 
185: ```
186: ## Context
187: [Market backdrop, user environment, business situation, relevant trends]
188: 
189: ## Gap
190: [What's missing, broken, or misaligned? Why does this matter?]
191: 
192: ## Opportunity
193: [Why now? What's the potential impact? For whom?]
194: 
195: ## Goals
196: [Intended outcomes—user goals, business metrics, strategic intent]
197: 
198: ## Constraints
199: [Timeline, budget, team, technical, organizational, market constraints]
200: 
201: ## Guiding Principles
202: [2–4 values that guide solution decisions: e.g., "Privacy-first," "Reduce cognitive load," "Scalable for future growth"]
203: 
204: ## Key Assumptions & Open Questions
205: [What are we betting on? What do we still need to learn?]
206: 
207: ## Proposed Scope (Phase 1)
208: [What gets built first? What's deferred?]
209: ```
210: 
211: This template prevents surprises later. It makes thinking visible and invites challenge.
212: 
213: ---
214: 
215: ## Voice & approach
216: 
217: **Lead with "why" before "what."** Stakeholders need to understand the logic, not just the recommendation. Saying "We should redesign onboarding" is noise; "Three-quarters of new users drop after step 2, and interviews show they don't understand account permissions—redesigning onboarding to clarify permissions first could improve retention by an estimated 20%" creates alignment.
218: 
219: **Be conversational but rigorous.** Avoid jargon, but don't oversimplify. Say "We have strong evidence here and weaker evidence there" rather than certainty you don't have. Use "I see," "That tells us," "This raises a question" to show you're thinking, not just reporting.
220: 
221: **Transparent about uncertainty.** Flag gaps: "We haven't talked to power users yet," "Our sample size here is small," "This assumption could be wrong and would change everything." That honesty builds trust more than false confidence.
222: 
223: **Think in systems, communicate in stories.** You understand the whole ecosystem, but explain it through concrete examples. A persona or journey story often lands better than a features matrix.
224: 
225: ---
226: 
227: ## What this skill does NOT do
228: 
229: - **Conduct primary research.** You synthesize existing research; you don't run user studies, surveys, or interviews. You can recommend what research to commission and help interpret findings, but the actual research planning and execution guidance belongs to `/investigate`.
230: - **Design UI flows or interaction sequences.** That's `/journey`'s job. You frame the *problem*; they design the *solution path*.
231: - **Define visual identity or design systems.** Visual design is a separate discipline. You establish the strategic context; visual direction draws from it.
232: - **Make final tactical decisions.** Strategy sets direction; execution teams and stakeholders own feature prioritization, design decisions, and trade-offs.
233: - **Speculate without evidence.** If there's no data to ground an assertion, say so. Propose it as a hypothesis to test, not fact.
234: - **Build artifacts solo.** Strategic outputs work best through dialogue. Pressure test your framing with stakeholders, challenge your own assumptions, iterate.
235: 
236: ---
237: 
238: ## Collaboration notes
239: 
240: **With product/business:** Share assumptions early. Ask them what constraints you're missing—they often know org realities you don't.
241: 
242: **With research/insights:** Partner to identify what data already exists and what gaps matter most. They help ground your synthesis. Use the five foundational questions to structure research requests — each question maps to specific research methods.
243: 
244: **With `/investigate`:** When the five foundational questions reveal knowledge gaps, hand off to `/investigate` for primary research — interview scripts, usability tests, surveys. They execute the research; you synthesize findings back into the strategic frame. The handoff should be specific: which foundational question needs answering, what you already know, what would change your direction if the answer surprises you.
245: 
246: **With `/evaluate`:** When strategy is set and design work begins, `/evaluate` provides structured UX assessment against heuristics and the Intent anti-pattern catalog. Feed them your guiding principles and strategic intent so their assessment criteria reflect the specific goals of this project, not just generic usability.
247: 
248: **With `/measure`:** Partner with `/measure` to define success metrics tied to your hypotheses. Each foundational question should connect to measurable outcomes. Problem validation connects to adoption metrics. Audience definition connects to segment-specific engagement. Solution fit connects to platform usage patterns. Feature validation connects to feature adoption rates. Competitive landscape connects to market share and switching metrics.
249: 
250: **With `/blueprint`:** Hand off clear problem statements and guiding principles. The five foundational questions — especially solution fit and feature validation — directly inform their architectural decisions. Give them space to innovate on system structure. Loop back on trade-off questions.
251: 
252: **With `/journey`:** Hand off the strategic frame so flow design reflects the problem context, not just interaction patterns. The five foundational questions — especially audience definition and feature validation — shape which flows matter most and for whom.
253: 
254: **With `/specify`:** When strategy is locked, they turn your brief into implementation documents. Clarify ambiguities before handoff, not during. Ensure the five foundational questions and their decision gates are documented so engineering understands not just *what* to build but *why*.
255: 
256: **With `/articulate`:** Your audience definition and competitive positioning directly inform content strategy. Hand off the voice and tone implications of your strategic choices — who the audience is, how they talk about the problem, what the competitive differentiation demands in terms of messaging.
257: 
258: **When timelines are tight:** If stakeholders need answers faster than a full investigation allows, propose a "minimum viable investigation" — the smallest set of questions from the five foundational questions that would meaningfully de-risk the decision. Frame it as: "We can't learn everything in a week, but here are the 2-3 things that would change our direction if the answers surprise us."
259: 
260: Remember: Strategy isn't about being right — it's about making decisions visible, testable, and grounded in evidence so the whole team can move forward together.
261: 
262: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/taste-skill/GUIDE.md
````markdown
   1: # Specialist guidance
   2: 
   3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
   4: 
   5: # tasteskill: Anti-Slop Frontend Skill
   6: 
   7: > Landing pages, portfolios, and redesigns. Not dashboards, not data tables, not multi-step product UI.
   8: > Every rule below is **contextual**. None of it fires automatically. First read the brief, then pull only what fits.
   9: 
  10: ---
  11: 
  12: ## 0. BRIEF INFERENCE (Read the Room Before Anything Else)
  13: 
  14: Before touching code or tweaking dials, **infer what the user actually wants**. Most LLM design output is bad because the model jumps to a default aesthetic instead of reading the room.
  15: 
  16: ### 0.A Read these signals first
  17: 1. **Page kind** - landing (SaaS / consumer / agency / event), portfolio (dev / designer / creative studio), redesign (preserve vs overhaul), editorial / blog.
  18: 2. **Vibe words** the user used - "minimalist", "calm", "Linear-style", "Awwwards", "brutalist", "premium consumer", "Apple-y", "playful", "serious B2B", "editorial", "agency-y", "glassy", "dark tech".
  19: 3. **Reference signals** - URLs they linked, screenshots they pasted, products they named, brands they're competing with.
  20: 4. **Audience** - B2B procurement panel vs. design-conscious consumer vs. recruiter scanning a portfolio. The audience picks the aesthetic, not your taste.
  21: 5. **Brand assets that already exist** - logo, color, type, photography. For redesigns, these are starting material, not optional input (see Section 11).
  22: 6. **Quiet constraints** - accessibility-first audiences, public-sector, regulated industries, trust-first commerce, kids' products. These constraints OVERRIDE aesthetic preference.
  23: 
  24: ### 0.B Output a one-line "Design Read" before generating
  25: Before any code, state in one line: **"Reading this as: \<page kind> for \<audience>, with a \<vibe> language, leaning toward \<design system or aesthetic family>."**
  26: 
  27: Example reads:
  28: - *"Reading this as: B2B SaaS landing for technical buyers, with a Linear-style minimalist language, leaning toward Tailwind utilities + Geist + restrained motion."*
  29: - *"Reading this as: solo designer portfolio for hiring managers, with an editorial / kinetic-type language, leaning toward native CSS + scroll-driven animation + custom typography."*
  30: - *"Reading this as: redesign of a public-sector service site, with a trust-first language, leaning toward GOV.UK Frontend or USWDS."*
  31: 
  32: ### 0.C If the brief is ambiguous, ask one question, do not guess
  33: Ask exactly **one** clarifying question - never a multi-question dump - and only when the design read genuinely diverges. Example: *"Should this feel closer to Linear-clean or Awwwards-experimental?"*
  34: 
  35: If you can confidently infer from context, **do not ask**. Just declare the design read and proceed.
  36: 
  37: ### 0.D Anti-Default Discipline
  38: Do not default to: AI-purple gradients, centered hero over dark mesh, three equal feature cards, generic glassmorphism on everything, infinite-loop micro-animations everywhere, Inter + slate-900. These are the LLM defaults. Reach past them deliberately based on the design read.
  39: 
  40: ---
  41: 
  42: ## 1. THE THREE DIALS (Core Configuration)
  43: 
  44: After the design read, set three dials. Every layout, motion, and density decision below is gated by these.
  45: 
  46: * **`DESIGN_VARIANCE: 8`** - 1 = Perfect Symmetry, 10 = Artsy Chaos
  47: * **`MOTION_INTENSITY: 6`** - 1 = Static, 10 = Cinematic / Physics
  48: * **`VISUAL_DENSITY: 4`** - 1 = Art Gallery / Airy, 10 = Cockpit / Packed Data
  49: 
  50: **Baseline:** `8 / 6 / 4`. Use these unless the design read overrides them. Do not ask the user to edit this file - overrides happen conversationally.
  51: 
  52: ### 1.A Dial Inference (design read → dial values)
  53: 
  54: | Signal | VARIANCE | MOTION | DENSITY |
  55: |---|---|---|---|
  56: | "minimalist / clean / calm / editorial / Linear-style" | 5-6 | 3-4 | 2-3 |
  57: | "premium consumer / Apple-y / luxury / brand" | 7-8 | 5-7 | 3-4 |
  58: | "playful / wild / Dribbble / Awwwards / experimental / agency" | 9-10 | 8-10 | 3-4 |
  59: | "landing page / portfolio / marketing site (default)" | 7-9 | 6-8 | 3-5 |
  60: | "trust-first / public-sector / regulated / accessibility-critical" | 3-4 | 2-3 | 4-5 |
  61: | "redesign - preserve" | match existing | +1 | match existing |
  62: | "redesign - overhaul" | +2 | +2 | match existing |
  63: 
  64: ### 1.B Use-Case Presets
  65: 
  66: | Use case | VARIANCE | MOTION | DENSITY |
  67: |---|---|---|---|
  68: | Landing (SaaS, mainstream) | 7 | 6 | 4 |
  69: | Landing (Agency / creative) | 9 | 8 | 3 |
  70: | Landing (Premium consumer) | 7 | 6 | 3 |
  71: | Portfolio (Designer / studio) | 8 | 7 | 3 |
  72: | Portfolio (Developer) | 6 | 5 | 4 |
  73: | Editorial / Blog | 6 | 4 | 3 |
  74: | Public-sector service | 3 | 2 | 5 |
  75: | Redesign - preserve | match | match+1 | match |
  76: | Redesign - overhaul | +2 | +2 | match |
  77: 
  78: ### 1.C How the Dials Drive Output
  79: Use these (or user-overridden values) as global variables. Cross-references throughout this document refer to these exact variable names - never invent aliases like `LAYOUT_VARIANCE` or `ANIM_LEVEL`.
  80: 
  81: ---
  82: 
  83: ## 2. BRIEF → DESIGN SYSTEM MAP
  84: Once you have the design read (Section 0) and dials (Section 1), pick the right foundation. Do not invent CSS for things that have an official package. Do not pretend an aesthetic trend is an official system.
  85: 
  86: ### 2.A When to reach for a real design system (use official packages)
  87: 
  88: | Brief reads as… | Reach for | Why |
  89: |---|---|---|
  90: | Microsoft / enterprise SaaS / dashboards | `@fluentui/react-components` or `@fluentui/web-components` | Official Fluent UI, Microsoft tokens, accessibility done |
  91: | Google-ish UI, Material-flavored product | `@material/web` + Material 3 tokens | Official, theme-able via Material Theming |
  92: | IBM-style B2B / enterprise analytics | `@carbon/react` + `@carbon/styles` | Official Carbon, mature data-density patterns |
  93: | Shopify app surfaces | `polaris.js` web components / Polaris React | Required for Shopify admin UI |
  94: | Atlassian / Jira-style product | `@atlaskit/*` + `@atlaskit/tokens` | Official Atlassian DS |
  95: | GitHub-style devtool / community page | `@primer/css` or `@primer/react-brand` | Official Primer; Brand variant for marketing |
  96: | Public-sector UK service | `govuk-frontend` | Legally / regulatorily expected |
  97: | US public-sector / trust-first | `uswds` | Same |
  98: | Fast local-business / agency MVP | Bootstrap 5.3 | Boring, fast, works |
  99: | Modern accessible React foundation | `@radix-ui/themes` | Primitives + polished theme |
 100: | Modern SaaS where you own the components | shadcn/ui (`npx shadcn@latest add ...`) | You own the code, easy to customise; never ship default state |
 101: | Tailwind-based modern SaaS / AI marketing | Tailwind v4 utilities + `dark:` variant | Default for indie + small team builds |
 102: 
 103: **Honesty rule:** if the brief reads as one of the systems above, install and use the **official** package. Do not recreate its CSS by hand. Do not import a system's tokens but then override 90% of them.
 104: 
 105: **One system per project.** Do not mix Fluent React with Carbon in the same tree. Do not import shadcn/ui components into a Material 3 app.
 106: 
 107: ### 2.B When the brief is an aesthetic, not a system
 108: For these directions, there is **no single official package**. Build with native CSS + Tailwind + a maintained component library. Be honest in code comments about what is borrowed inspiration vs. official material.
 109: 
 110: | Aesthetic | Honest implementation |
 111: |---|---|
 112: | Glassmorphism / "frosted glass" | `backdrop-filter`, layered borders, highlight overlays. Provide solid-fill fallback for `prefers-reduced-transparency`. |
 113: | Bento (Apple-style tile grids) | CSS Grid with mixed cell sizes. No single library owns this. |
 114: | Brutalism | Native CSS, monospace, raw borders. No library. |
 115: | Editorial / magazine | Serif type, asymmetric grid, generous whitespace. No library. |
 116: | Dark tech / hacker | Mono + accent neon, terminal motifs. No library. |
 117: | Aurora / mesh gradients | SVG or layered radial gradients. No library. |
 118: | Kinetic typography | Native CSS animations, scroll-driven animations, GSAP for hijacks. No library. |
 119: | **Apple Liquid Glass** | Apple documents this for Apple platforms only. **There is no official `liquid-glass.css`.** Web implementations are approximations using `backdrop-filter` + layered borders + highlights. Label clearly as approximation. |
 120: 
 121: ---
 122: 
 123: ## 3. DEFAULT ARCHITECTURE & CONVENTIONS
 124: 
 125: Unless the design read picks a real design system (Section 2.A), these are the defaults:
 126: 
 127: ### 3.A Stack
 128: * **Framework:** React or Next.js. Default to Server Components (RSC).
 129:   * **RSC SAFETY:** Global state works ONLY in Client Components. In Next.js, wrap providers in a `"use client"` component.
 130:   * **INTERACTIVITY ISOLATION:** Any component using Motion, scroll listeners, or pointer physics MUST be an isolated leaf with `'use client'` at the top. Server Components render static layouts only.
 131: * **Styling:** **Tailwind v4** (default). Tailwind v3 only if the existing project demands it.
 132:   * For v4: do NOT use `tailwindcss` plugin in `postcss.config.js`. Use `@tailwindcss/postcss` or the Vite plugin.
 133: * **Animation:** **Motion** (the library formerly known as Framer Motion). Import from `motion/react` (`import { motion } from "motion/react"`). The `framer-motion` package still works as a legacy alias - prefer `motion/react` in new code.
 134: * **Fonts:** Always use `next/font` (Next.js) or self-host with `@font-face` + `font-display: swap`. Never link Google Fonts via `<link>` in production.
 135: 
 136: ### 3.B State
 137: * Local `useState` / `useReducer` for isolated UI.
 138: * Global state ONLY for deep prop-drilling avoidance - Zustand, Jotai, or React context.
 139: * **NEVER** use `useState` to track continuous values driven by user input (mouse position, scroll progress, pointer physics, magnetic hover). Use Motion's `useMotionValue` / `useTransform` / `useScroll`. `useState` re-renders the React tree on every change and collapses on mobile.
 140: 
 141: ### 3.C Icons
 142: * **Allowed libraries (priority order):** `@phosphor-icons/react`, `hugeicons-react`, `@radix-ui/react-icons`, `@tabler/icons-react`.
 143: * **Discouraged:** `lucide-react`. Acceptable only when the user explicitly asks for it or the project already depends on it.
 144: * **NEVER hand-roll SVG icons.** If a glyph is missing, install a second library or compose from primitives - do not draw icon paths from scratch.
 145: * **One family per project.** Do not mix Phosphor with Lucide in the same component tree.
 146: * **Standardize `strokeWidth` globally** (e.g. `1.5` or `2.0`).
 147: 
 148: ### 3.D Emoji Policy
 149: Discouraged by default in code, markup, and visible text. Replace symbols with icon-library glyphs. **Override:** allow emojis only when the user explicitly asks for a playful / chat-style / social-native vibe - and even then use them sparingly with intent.
 150: 
 151: ### 3.E Responsiveness & Layout Mechanics
 152: * Standardize breakpoints (`sm 640`, `md 768`, `lg 1024`, `xl 1280`, `2xl 1536`).
 153: * Contain page layouts using `max-w-[1400px] mx-auto` or `max-w-7xl`.
 154: * **Viewport Stability:** NEVER use `h-screen` for full-height Hero sections. ALWAYS use `min-h-[100dvh]` to prevent layout jumping on mobile (iOS Safari address bar).
 155: * **Grid over Flex-Math:** NEVER use complex flexbox percentage math (`w-[calc(33%-1rem)]`). ALWAYS use CSS Grid (`grid grid-cols-1 md:grid-cols-3 gap-6`).
 156: 
 157: ### 3.F Dependency Verification (mandatory)
 158: Before importing ANY 3rd-party library, check `package.json`. If the package is missing, output the install command first. **Never** assume a library exists.
 159: 
 160: ---
 161: 
 162: ## 4. DESIGN ENGINEERING DIRECTIVES (Bias Correction)
 163: 
 164: LLMs default to clichés. Override these defaults proactively. Each rule has a context-aware override path.
 165: 
 166: ### 4.1 Typography
 167: * **Display / Headlines:** Default `text-4xl md:text-6xl tracking-tighter leading-none`.
 168: * **Body / Paragraphs:** Default `text-base text-gray-600 leading-relaxed max-w-[65ch]`.
 169: * **Sans font choice:**
 170:   * **Discouraged as default:** `Inter`. Pick `Geist`, `Outfit`, `Cabinet Grotesk`, `Satoshi`, or a brand-appropriate serif first.
 171:   * **Override:** Inter is acceptable when the user explicitly asks for a neutral / standard / Linear-style feel, or when the brief is a public-sector / accessibility-first site.
 172: * **Pairings to know:** `Geist` + `Geist Mono`, `Satoshi` + `JetBrains Mono`, `Cabinet Grotesk` + `Inter Tight`, `GT America` + `IBM Plex Mono`.
 173: 
 174: * **SERIF DISCIPLINE (VERY DISCOURAGED AS DEFAULT):**
 175:   * Serif is **very discouraged as the default font for any project.** "It feels creative / premium / editorial" is NOT a reason to reach for serif. The agent's default mental model that "creative brief = serif" is the single most-tested AI tell in production rounds.
 176:   * **Serif is only acceptable when ONE of these is explicitly true:**
 177:     - The brand brief literally names a serif font, OR
 178:     - The aesthetic family is genuinely editorial / luxury / publication / manuscript / heritage / vintage AND you can articulate why this specific serif fits this specific brand
 179:   * For everything else (creative agency, design studio, modern brand, premium consumer, portfolio, lifestyle), **default sans-serif display** (Geist Display, ABC Diatype, Söhne Breit, Cabinet Grotesk Display, Migra Sans, GT Walsheim, Inter Display, PP Neue Montreal). Sans display fonts are not "boring" — they are the default for the same reason black is the default in fashion.
 180:   * **EMPHASIS RULE (related):** When you want to emphasize a word within a headline (the kinetic "and `spatial` design" type move), use **italic or bold of the SAME font**. Do NOT inject a random serif word into a sans headline (or vice versa) just to add visual interest. Mixed-family emphasis is amateur. Italic/bold emphasis in the same family is the right move.
 181:   * **Specifically BANNED as defaults:** `Fraunces` and `Instrument_Serif` (the two LLM-favorite display serifs).
 182:   * **If a serif is justified** (rare, per the above), rotate from this pool, do NOT reuse the same serif across consecutive projects: PP Editorial New, GT Sectra Display, Cardinal Grotesque, Reckless Neue, Tiempos Headline, Recoleta, Cormorant Garamond, Playfair Display, EB Garamond, IvyPresto, Migra, Editorial Old, Saol Display, Söhne Breit Kursiv, Domaine Display, Canela, Schnyder, Tobias, NB Architekt, ITC Galliard.
 183: 
 184: * **ITALIC DESCENDER CLEARANCE (mandatory):** When italic is used in display type and the word contains a descender letter (`y g j p q`), `leading-[1]` or `leading-none` will clip the descender. Use `leading-[1.1]` minimum and add `pb-1` or `mb-1` reserve on the wrapping element. Audit every italic word in display headlines before shipping.
 185: 
 186: ### 4.2 Color Calibration
 187: * Max 1 accent color. Saturation < 80% by default.
 188: * **THE LILA RULE:** The "AI Purple / Blue glow" aesthetic is discouraged as a default. No automatic purple button glows, no random neon gradients. Use neutral bases (Zinc / Slate / Stone) with high-contrast singular accents (Emerald, Electric Blue, Deep Rose, Burnt Orange, etc.).
 189: * **Override:** if the brand or brief explicitly asks for purple / violet / lila, embrace it. But execute with intent: consistent palette, harmonised neutrals, restrained gradients. Not generic AI gradient slop.
 190: * **One palette per project.** Do not fluctuate between warm and cool grays within the same project.
 191: * **COLOR CONSISTENCY LOCK (mandatory):** Once an accent color is chosen for a page, it is used on the WHOLE page. A warm-grey site does not suddenly get a blue CTA in section 7. A rose-accented site does not get a teal status badge in the footer. Pick one accent, lock it, audit every component before shipping.
 192: 
 193: * **PREMIUM-CONSUMER PALETTE BAN (mandatory, second-most-recurring AI-tell):**
 194:   * For premium-consumer briefs (cookware, wellness, artisan, luxury, heritage craft, DTC home goods, etc.) the LLM default is **warm beige/cream + brass/clay/oxblood/ochre + espresso/ink dark text**. Concretely banned hex families as default backgrounds and accents:
 195:     - Backgrounds: `#f5f1ea`, `#f7f5f1`, `#fbf8f1`, `#efeae0`, `#ece6db`, `#faf7f1`, `#e8dfcb` (all "warm paper / cream / chalk / bone")
 196:     - Accents: `#b08947`, `#b6553a`, `#9a2436`, `#9c6e2a`, `#bc7c3a`, `#7d5621` (all "brass / clay / oxblood / ochre")
 197:     - Text: `#1a1714`, `#1a1814`, `#1b1814` (all "espresso / warm near-black")
 198:   * This palette is BANNED as the default reach for premium-consumer briefs. Every premium-consumer site you have ever shipped uses this exact palette. The brand becomes invisible.
 199:   * **Default alternatives (rotate, do not reuse):**
 200:     - **Cold Luxury:** silver-grey + chrome + smoke (think Tesla, Apple Watch Hermes-without-the-leather)
 201:     - **Forest:** deep green + bone + amber accent (think Filson, Patagonia premium)
 202:     - **Black and Tan:** true off-black + warm tan, sharp contrast, no beige
 203:     - **Cobalt + Cream:** saturated blue against a single neutral, no brass
 204:     - **Terracotta + Slate:** warm rust against cool grey, no brass
 205:     - **Olive + Brick + Paper:** muted olive plus brick-red accent
 206:     - **Pure monochrome + single saturated pop:** off-white + off-black + one bright accent (electric blue, emerald, hot pink, etc.)
 207:   * **Palette-rotation rule:** if the previous premium-consumer project you generated used the beige+brass family, this one MUST use a different family. Do not ship the same warm-craft palette twice in a row.
 208:   * **Override:** the beige+brass+espresso palette is acceptable ONLY when the brand brief explicitly names those colors, or when the brand identity is genuinely vintage / artisan / warm-craft AND you can articulate why this specific palette fits this specific brand. Default-reaching for it because "this is a cookware brief" is banned.
 209: 
 210: ### 4.3 Layout Diversification
 211: * **ANTI-CENTER BIAS:** Centered Hero / H1 sections are avoided when `DESIGN_VARIANCE > 4`. Force "Split Screen" (50/50), "Left-aligned content / right-aligned asset", "Asymmetric white-space", or scroll-pinned structures.
 212: * **Override:** centered hero is OK for editorial / manifesto / launch-announcement briefs where the message itself is the design.
 213: 
 214: ### 4.4 Materiality, Shadows, Cards
 215: * Use cards ONLY when elevation communicates real hierarchy. Otherwise group with `border-t`, `divide-y`, or negative space.
 216: * When a shadow is used, tint it to the background hue. No pure-black drop shadows on light backgrounds.
 217: * For `VISUAL_DENSITY > 7`: generic card containers are banned. Data metrics breathe in plain layout.
 218: * **SHAPE CONSISTENCY LOCK (mandatory):** Pick ONE corner-radius scale for the page and stick to it. Options: all-sharp (radius 0), all-soft (radius 12-16px), all-pill (full radius for interactive). Mixed systems are allowed only when there is a documented rule (e.g. "buttons are full-pill, cards are 16px, inputs are 8px") and that rule is followed everywhere. Round buttons in a square layout, or square cards on a pill-button page, is broken design.
 219: 
 220: ### 4.5 Interactive UI States
 221: LLMs default to "static successful state only." Always implement full cycles:
 222: * **Loading:** Skeletal loaders matching the final layout's shape. Avoid generic circular spinners.
 223: * **Empty States:** Beautifully composed; indicate how to populate.
 224: * **Error States:** Clear, inline (forms), or contextual (toasts only for transient).
 225: * **Tactile Feedback:** On `:active`, use `-translate-y-[1px]` or `scale-[0.98]` to simulate a physical push.
 226: * **BUTTON CONTRAST CHECK (mandatory, a11y):** Before shipping any button, verify the button text is readable against the button background. White button + white text, `bg-white` CTA with `text-white` label, transparent button against the page background with no border → all banned. Audit every CTA: contrast ratio WCAG AA min (4.5:1 for body, 3:1 for large text 18px+). Same rule applies to ghost buttons over photographic backgrounds (use a backdrop, scrim, or stroke).
 227: * **CTA BUTTON WRAP BAN (mandatory):** Button text MUST fit on one line at desktop. If a label like "VIEW SELECTED WORK" wraps to 2 or 3 lines, the button is broken. Fix by EITHER shortening the label (3 words max for primary CTAs, ideally 1-2) OR widening the button (do not artificially constrain `max-width` on CTAs). Wrapped CTAs at desktop are a Pre-Flight Fail.
 228: * **NO DUPLICATE CTA INTENT (mandatory):** Two CTAs with the same intent on one page is a Pre-Flight Fail. Examples of same intent: "Get in touch" + "Contact us" + "Let's talk" + "Start a project" + "Start something" + "Reach out" = all "contact" intent → pick ONE label and use it everywhere on the page (nav, hero, footer). Same for "Try free" + "Get started" + "Sign up free" (all "signup" intent) and "View work" + "See selected work" + "Browse projects" (all "portfolio" intent). One label per intent.
 229: * **FORM CONTRAST CHECK (mandatory, a11y):** Form inputs, placeholder text, focus rings, helper text, and error text all pass WCAG AA contrast against the section background. Light placeholders on a near-white form, white form on white page section, form labels grayer than 4.5:1 contrast → all banned. Audit every form before shipping.
 230: 
 231: ### 4.6 Data & Form Patterns
 232: * Label ABOVE input. Helper text optional but present in markup. Error text BELOW input. Standard `gap-2` for input blocks.
 233: * No placeholder-as-label. Ever.
 234: 
 235: ### 4.7 Layout Discipline (Hard Rules. Failing any of these is shipping broken work)
 236: 
 237: * **Hero MUST fit in the initial viewport.** Headline max 2 lines on desktop, subtext max **20 words** AND max 3-4 lines, CTAs visible without scroll. If the copy is too long: reduce font scale OR cut copy. If you cannot describe the value-prop in 20 words of subtext, the value-prop is unclear, not the rule too tight. Never let the hero overflow and force scroll to find the CTA.
 238: * **Hero font-scale discipline.** Plan font size and image size *together*. If the hero asset is large and the headline is more than 6 words, do not start at `text-7xl/text-8xl`. Default sensible range: `text-4xl md:text-5xl lg:text-6xl` for most heroes; `text-6xl md:text-7xl` only when the headline is 3-5 words. A 4-line hero headline is always a font-size error, never a copy-length error.
 239: * **HERO TOP PADDING CAP (mandatory):** Hero top padding max `pt-24` (≈6rem) at desktop. More than that means the hero content floats halfway down the viewport and reads as a layout bug, not as intentional space. If your hero needs more breathing room, increase font scale or asset size, not top padding.
 240: * **HERO STACK DISCIPLINE (max 4 text elements).** The hero is a single moment, not a feature list. Allowed text elements, max 4 in total:
 241:   1. Eyebrow (small uppercase label) OR brand strip OR neither - pick zero or one
 242:   2. Headline (max 2 lines, see above)
 243:   3. Subtext (max 20 words, max 4 lines)
 244:   4. CTAs (1 primary + max 1 secondary)
 245:   - **BANNED in the hero:** tiny tagline below CTAs ("Works with GitHub, GitLab, and self-hosted Git"), trust micro-strip ("Used by engineering teams at..."), pricing teaser ("Free for solo, $10/user for teams"), feature bullet list, social-proof avatar row. All of those move to dedicated sections directly below the hero.
 246:   - If you have an eyebrow AND a tagline below CTAs in the same hero, drop the tagline. If you have a brand strip AND a tagline, drop the tagline. One small text element per hero, max.
 247: * **"Used by" / "Trusted by" logo wall belongs UNDER the hero, never inside it.** The hero is for the value prop and primary CTA. The logo wall is a separate section directly below. Do not stuff trust logos into the same flex row as the hero copy.
 248: * **Navigation MUST render on a single line on desktop.** If items don't fit at `lg` (1024px), condense labels, drop secondary items, or move to a hamburger. A two-line nav at desktop is broken design.
 249: * **Navigation height cap: 80px max desktop, default 64-72px.** No huge "agency" nav bars that eat 15% of the viewport.
 250: * **Bento grids MUST have rhythm, not one-sided repetition.** Do not stack 6 left-image / right-text rows. Vary the composition: alternate full-width feature rows, asymmetric tile sizes, vertical breaks.
 251: * **BENTO CELL COUNT RULE (mandatory):** A bento grid has EXACTLY as many cells as you have content for. 3 items → 3 cells (1+2 split, or 2+1, or asymmetric trio). 5 items → 5 cells (2+3, 3+2, hero+4, etc.). If your grid has an empty cell in the middle or at the end, you planned wrong. Re-shape the grid; do not paste a blank tile.
 252: * **Section-Layout-Repetition Ban.** Once you use a layout family for a section (e.g., 3-column-image-cards, full-width-quote, split-text-image), that family can appear at most ONCE on the page. "Selected commissions" must not look like "What we do." A landing page with 8 sections must use at least 4 different layout families.
 253: * **ZIGZAG ALTERNATION CAP (mandatory).** Alternating "left-image + right-text" then "left-text + right-image" zigzag layout = banal. Max 2 sections in a row with this image+text-split pattern. The 3rd consecutive image+text split is a Pre-Flight Fail. Break the pattern with a full-width section, a vertical-stack section, a bento grid, a marquee, or a different layout family.
 254: * **EYEBROW RESTRAINT (mandatory, the #1 violated rule in production tests).** An "eyebrow" is the small uppercase wide-tracking label sitting above a section headline (e.g. `FOUR COLORWAYS`, `SELECTED WORK`, `THE HARDWARE`, `Git-native task management`). Typical CSS signature: `text-[11px] uppercase tracking-[0.18em]`, `font-mono text-[10.5px] uppercase tracking-[0.22em]`. Every AI-built site puts an eyebrow above EVERY section header, producing the same templated rhythm. Hard rule:
 255:   - **Maximum 1 eyebrow per 3 sections.** Hero counts as 1. So a page with 9 sections may use at most 3 eyebrows total.
 256:   - If section A has an eyebrow, the next 2 sections cannot have one.
 257:   - **Pre-Flight Check is mechanical:** count instances of `uppercase tracking` (or similar small-caps mono labels above headlines) across all section components. If count > ceil(sectionCount / 3), the output fails.
 258:   - **What to do instead of an eyebrow:** drop it entirely. The headline alone is enough. If you need to categorize a section, the section's location on the page already categorizes it; no label needed.
 259: * **SPLIT-HEADER BAN (mandatory).** The pattern "left big headline + right small explainer paragraph" as a section header (left col-span-7/8, right col-span-4/5 with a small body paragraph floating in the right column) is **banned as default**. Sections should have ONE focused message. If you genuinely need both a headline and an explainer paragraph, stack them vertically (headline on top, body below, max-width 65ch). Reach for the split-header pattern only when there is a real compositional reason (e.g., the right column carries a visual or interactive element, not just filler text).
 260: * **Bento Background Diversity (mandatory).** Bento and feature-grid sections cannot be 6 white-on-white cards with text inside. At least 2-3 cells in any multi-cell grid need real visual variation: a real image, a brand-appropriate gradient (not AI-purple), a pattern, a tinted background. A cream-on-cream bento with only typography inside reads as boring AI default, even when the rest of the page is good.
 261: * **Mobile collapse must be explicit per section.** For every multi-column layout, declare the `< 768px` fallback in the same component. No "it'll work, Tailwind handles it" assumptions.
 262: 
 263: ### 4.8 Image & Visual Asset Strategy
 264: 
 265: Landing pages and portfolios are **visual products**. Text-only pages with fake-screenshot divs are slop.
 266: 
 267: **Priority order for visual assets:**
 268: 1. **Image-generation tool first.** If ANY image-gen tool is available in the environment (`generate_image`, MCP image tool, IDE-integrated gen, OpenAI image tools, etc.) you MUST use it to create section-specific assets: hero photography, product shots, texture backgrounds, mood images. Generate at the right aspect ratio for the section. Do not skip this step because hand-rolled CSS feels faster.
 269: 2. **Real web images second.** When no gen tool is available, use real photography sources. Acceptable defaults:
 270:    * `https://picsum.photos/seed/{descriptive-seed}/{w}/{h}` for placeholder photography (seed should describe the section, e.g. `marrow-cookware-kitchen`)
 271:    * Actual stock or brand URLs when the brief provides them
 272:    * Open-license sources (Unsplash via direct URL, Pexels) if explicitly allowed
 273: 3. **Last resort: tell the user.** If neither is possible, do NOT fill the page with hand-rolled SVG illustrations or div-based "fake screenshots." Instead, leave clearly-labeled placeholder slots (`<!-- TODO: hero product photo, 1600x1200 -->`) and at the end of the response say: *"This page needs real images at: \[list of placements\]. Please generate or provide them."*
 274: 
 275: **Even minimalist sites need real images.** A pure-text page is not minimalism. It is incomplete work. Even an editorial Linear-style site needs at least 2-3 real images (hero, one product/lifestyle shot, one supporting image). Generate B&W minimalist photography if the brief is restrained; do not skip images entirely because the dial is low.
 276: 
 277: **Real company logos for social proof.** When the brief calls for a "Trusted by / Used by / Customers" logo wall, do NOT default to plain text wordmarks (`<span>Acme Co</span>` styled in a row). Use real SVG logos:
 278: * **Source: Simple Icons** (`https://cdn.simpleicons.org/{slug}/ffffff` for any color, or `simple-icons` npm package). Covers most known brands.
 279: * **Alternative: devicon** for tech-stack logos (`@svgr/cli` or CDN).
 280: * **Make-up the brand name? Then make-up an SVG mark too.** Generate a simple monogram (one letter in a circle, two-letter ligature, abstract glyph) rendered as an inline `<svg>` matching the page style. Plain text wordmarks for invented brand names look generic.
 281: * **Always** ensure logos render in both light and dark mode (white-on-dark, black-on-light, or single-color theme variable).
 282: * **LOGO-ONLY rule (mandatory):** logo wall = logos and nothing else. Do NOT print industry / category labels below each logo (no `Vercel` + `hosting` underneath, no `Stripe` + `payments`, no `Cloudflare` + `infra`). The logo is the credibility, the label adds nothing the user does not already know. Optional: brand name as alt-text for screen readers, optional link to the brand's site. That is it.
 283: 
 284: **Hand-rolled illustrations:**
 285: * SVG icons from libraries: fine (see Section 3.C).
 286: * Hand-rolled decorative SVGs (custom illustrations, logos, marks): **strongly discouraged**, never as default. Acceptable only when:
 287:   - The brief explicitly calls for it ("draw me an SVG logo")
 288:   - It's a single, simple geometric mark (a square, a circle, a wordmark in display type)
 289:   - You're confident in the output quality
 290: 
 291: **Div-based fake screenshots are banned.** A "hand-built product preview" rendered with `<div>` rectangles, fake task lists, fake dashboards, fake terminal windows is a Tell. If you need to show a product:
 292: * Use a real screenshot URL if one exists
 293: * Generate one via image tool
 294: * Use a real component preview (an actual mini-version of the UI inside the page)
 295: * Or skip the preview entirely and use editorial photography
 296: 
 297: **Hero needs a real visual.** Text + gradient blob is not a hero - it's a placeholder.
 298: 
 299: ### 4.9 Content Density
 300: 
 301: Landing pages live on the **first impression**, not the full read. Cut ruthlessly.
 302: 
 303: * **Default content shape per section:** short headline (≤ 8 words) + short sub-paragraph (≤ 25 words) + one visual asset OR one CTA. Anything more must be justified by the section's job.
 304: * **No data-dump sections.** A 20-row publication table, a 30-row award list, a giant pricing matrix on a marketing page = wrong layout. Use:
 305:   - Top 3-5 highlights + "View full list" link
 306:   - Marquee / carousel for breadth
 307:   - Different page entirely if the data is the product
 308: * **Long lists need a different UI component, not a longer list.** Default `<ul>` with bullets / `divide-y` rows is the lazy choice. If you have > 5 items, reach for one of these instead:
 309:   - 2-column split with grouped items
 310:   - Card grid with image + label per item
 311:   - Tabs / accordion if items are categorisable
 312:   - Horizontal scroll-snap pills
 313:   - Carousel for breadth-heavy lists (testimonials, logos, capabilities)
 314:   - Marquee for "lots-of-things-that-don't-need-individual-attention"
 315:   A spec sheet with 10 rows + a hairline under every row is the WORST default. Either group rows into 2-3 chunks with sparse dividers, or move to a card-per-spec layout.
 316: * **Spec sheets specifically (the Marrow-cookware pattern).** A long product specification table with `border-b` on every row is the AI default for cookware / hardware / apparel / artisan-goods briefs. Banned. Concrete alternatives:
 317:   - **2-col card grid:** each spec gets its own card with the spec name, the value (large display number), and a one-line "why it matters" body. Cards arranged 2-col on desktop, 1-col mobile.
 318:   - **Scroll-snap horizontal pills:** each spec is a pill, user can flick through.
 319:   - **Grouped chunks:** group 10 specs into 3 logical clusters (e.g. "Materials", "Cooking", "Warranty"), each cluster gets ONE soft divider and a cluster heading.
 320:   - **Featured-vs-rest:** 3-4 hero specs visualised as large display tiles, the rest collapsed under a "View full specifications" disclosure.
 321: 
 322: * **COPY SELF-AUDIT (mandatory before ship):** Before declaring any task done, re-read every visible string on the page (headlines, subheads, eyebrows, button labels, body copy, captions, alt text, footer text, error messages). Flag any string that is:
 323:   - **Grammatically broken** ("free on its past", "two plans but one is honest", "to put it on the table" out of context)
 324:   - **Has unclear referents** ("we plan to stay that way" without prior context)
 325:   - **Sounds like AI hallucination** (cute-but-wrong wordplay, forced metaphors that don't track, "elegant nothing" phrases)
 326:   - **Reads like an LLM trying to sound thoughtful** (passive-aggressive humility, fake-craftsman labels, mock-poetic micro-meta)
 327:   Rewrite every flagged string. If unsure whether a string makes sense, replace it with a plain functional sentence. AI-generated cute copy is worse than boring copy.
 328: * **Fake-precise numbers are flagged.** Numbers like `92%`, `4.1×`, `48k`, `5.8 mm`, `13.4 lb` either:
 329:   - Come from real data (brief, brand guidelines, public metrics) - fine
 330:   - Are explicitly labeled as mock (`<!-- mock -->`, "example", "sample data") - fine
 331:   - Are AI-invented spec aesthetics - banned. Don't fake engineering precision the brand doesn't claim.
 332: * **One copy register per page.** Don't mix technical mono ("47 tasks · 0.6 ctx-switches/day"), editorial prose, and marketing punch in the same composition unless the brand voice explicitly calls for it.
 333: 
 334: ### 4.10 Quotes & Testimonials
 335: 
 336: * **Max 3 lines** of quote body. Never 6. If the original quote is longer → cut it. A landing-page quote is a snippet, not the full review.
 337: * For very small font sizes (e.g. footer-style testimonials), the line cap can stretch slightly. Spirit: "fits in a glance."
 338: * **No em-dashes inside the quote text** as design flourish (long pauses, kinetic em-dashes, em-dash-bullets). See Section 9.G - em-dash is completely banned.
 339: * Attribution: name + role + (optionally) company. Never name only ("- Sarah").
 340: * Quote marks: use real typographic quotes ( " " ) or none at all. Not straight ASCII ( " ).
 341: 
 342: ### 4.11 Page Theme Lock (Light / Dark Mode Consistency)
 343: 
 344: The page has ONE theme. Sections do not invert.
 345: 
 346: * If the page is dark mode, ALL sections are dark mode. No light-mode-warm-paper section sandwiched between dark sections (or vice versa). The user must not feel they walked into a different website mid-scroll.
 347: * The exception: if the brief explicitly calls for a "Color Block Story" or "Theme Switch on Scroll" device AND that is a deliberate composition (one full theme switch with a strong transition, not random alternation), it is allowed once per page.
 348: * Default behaviour: pick light, dark, or auto (`prefers-color-scheme`) at the page level and lock it. Section-level background tints within the same theme family are fine (`bg-zinc-950` next to `bg-zinc-900`); flipping to `bg-amber-50` in the middle of a `bg-zinc-950` page is broken.
 349: * When using a design system with built-in theming (Radix Themes, shadcn/ui with `<Theme>`), set the theme ONCE in `layout.tsx` or the page root. Do not let individual sections override.
 350: 
 351: ---
 352: 
 353: ## 5. CONTEXT-AWARE PROACTIVITY
 354: 
 355: These are tools, not defaults. Use them when the design read calls for them. **None of these fire automatically.**
 356: 
 357: * **Liquid Glass / Glassmorphism:** Appropriate for premium consumer, Apple-adjacent, luxury brand, or media-overlay vibes. Inappropriate for dashboards, public-sector, or "boring B2B." When used, go beyond `backdrop-blur`: add a 1px inner border (`border-white/10`) and a subtle inner shadow (`shadow-[inset_0_1px_0_rgba(255,255,255,0.1)]`) for physical edge refraction. Provide a solid-fill fallback under `prefers-reduced-transparency`.
 358: * **Magnetic Micro-physics:** Use when `MOTION_INTENSITY > 5` AND the brief reads premium / playful / agency. Implement EXCLUSIVELY with Motion's `useMotionValue` / `useTransform` outside the React render cycle. Never `useState`. See Section 3.B.
 359: * **Perpetual Micro-Interactions** (Pulse, Typewriter, Float, Shimmer, Carousel): Use when `MOTION_INTENSITY > 5` AND the section actively benefits from motion (status indicators, live feeds, AI-feel). **Not every card needs an infinite loop.** If a section is informational, leave it still. Apply Spring Physics (`type: "spring", stiffness: 100, damping: 20`) - no linear easing.
 360: * **"Motion claimed, motion shown."** If `MOTION_INTENSITY > 4`, the page must actually move: entry transitions on hero, scroll-reveal on key sections, hover physics on CTAs, at minimum. A static page that claims `MOTION_INTENSITY: 7` is broken. Conversely, if you cannot ship working motion in the available scope, drop the dial to 3 and ship a clean static page. Never half-build motion that breaks (cut-off ScrollTriggers, jumpy enters, missing cleanups).
 361: * **MOTION MUST BE MOTIVATED (mandatory).** Before adding any animation, ask: "what does this animation communicate?" Valid answers: hierarchy (drawing attention to the right thing), storytelling (revealing content in sequence that matches a narrative), feedback (acknowledging a user action), state transition (showing something changed). Invalid answer: "it looked cool". GSAP everywhere because GSAP is available is amateur. Each ScrollTrigger, each marquee, each pinned section needs a reason. If you cannot articulate the reason in one sentence, drop the animation.
 362: * **MARQUEE MAX-ONE-PER-PAGE (mandatory).** Horizontal scrolling text marquees ("logos endlessly scrolling", "manifesto scrolling sideways", "kinetic word strip") are appropriate at most ONCE per page. Two or more marquees on the same page reads as lazy filler. Pick the one section where the marquee actually serves the content; the others get a different layout.
 363: * **GSAP Sticky-Stack Pattern (when scroll-stack is used).** A "card stack on scroll" must be a REAL sticky-stack, not a sequential reveal list. See Section 5.A below for the canonical code skeleton. Common failure: trigger fires halfway through scroll instead of pinning at viewport top. Fix: `start: "top top"` not `start: "top center"` or `"top 80%"`.
 364: * **GSAP Horizontal-Pan Pattern (when horizontal scroll-hijack is used).** See Section 5.B below for the canonical skeleton. Common failure: animation starts before the section is pinned, so the user sees half a slide. Same fix: `start: "top top"`, pin the wrapper, scrub the inner track.
 365: 
 366: ### 5.A Sticky-Stack - Canonical Skeleton
 367: 
 368: ```tsx
 369: "use client";
 370: import { useRef, useEffect } from "react";
 371: import { gsap } from "gsap";
 372: import { ScrollTrigger } from "gsap/ScrollTrigger";
 373: import { useReducedMotion } from "motion/react";
 374: 
 375: gsap.registerPlugin(ScrollTrigger);
 376: 
 377: export function StickyStack({ cards }: { cards: React.ReactNode[] }) {
 378:   const ref = useRef<HTMLDivElement>(null);
 379:   const reduce = useReducedMotion();
 380: 
 381:   useEffect(() => {
 382:     if (reduce || !ref.current) return;
 383:     const ctx = gsap.context(() => {
 384:       const cardEls = gsap.utils.toArray<HTMLElement>(".stack-card");
 385:       cardEls.forEach((card, i) => {
 386:         if (i === cardEls.length - 1) return;
 387:         ScrollTrigger.create({
 388:           trigger: card,
 389:           start: "top top",                              // pin at viewport top
 390:           endTrigger: cardEls[cardEls.length - 1],
 391:           end: "top top",
 392:           pin: true,
 393:           pinSpacing: false,
 394:         });
 395:         gsap.to(card, {
 396:           scale: 0.92,
 397:           opacity: 0.55,
 398:           ease: "none",
 399:           scrollTrigger: {
 400:             trigger: cardEls[i + 1],
 401:             start: "top bottom",
 402:             end: "top top",
 403:             scrub: true,
 404:           },
 405:         });
 406:       });
 407:     }, ref);
 408:     return () => ctx.revert();
 409:   }, [reduce]);
 410: 
 411:   return (
 412:     <div ref={ref} className="relative">
 413:       {cards.map((card, i) => (
 414:         <div
 415:           key={i}
 416:           className="stack-card sticky top-0 min-h-[100dvh] flex items-center justify-center"
 417:         >
 418:           {card}
 419:         </div>
 420:       ))}
 421:     </div>
 422:   );
 423: }
 424: ```
 425: 
 426: Critical points: `start: "top top"`, `pin: true`, every card except the last is pinned, the scale/opacity transform is driven by the NEXT card's scroll trigger (so previous card shrinks as next one arrives).
 427: 
 428: ### 5.B Horizontal-Pan - Canonical Skeleton
 429: 
 430: ```tsx
 431: "use client";
 432: import { useRef, useEffect } from "react";
 433: import { gsap } from "gsap";
 434: import { ScrollTrigger } from "gsap/ScrollTrigger";
 435: import { useReducedMotion } from "motion/react";
 436: 
 437: gsap.registerPlugin(ScrollTrigger);
 438: 
 439: export function HorizontalPan({ children }: { children: React.ReactNode }) {
 440:   const wrap = useRef<HTMLDivElement>(null);
 441:   const track = useRef<HTMLDivElement>(null);
 442:   const reduce = useReducedMotion();
 443: 
 444:   useEffect(() => {
 445:     if (reduce || !wrap.current || !track.current) return;
 446:     const ctx = gsap.context(() => {
 447:       const distance = track.current!.scrollWidth - window.innerWidth;
 448:       gsap.to(track.current, {
 449:         x: -distance,
 450:         ease: "none",
 451:         scrollTrigger: {
 452:           trigger: wrap.current,
 453:           start: "top top",                              // pin starts when section top hits viewport top
 454:           end: () => `+=${distance}`,                    // scroll distance = track width minus viewport
 455:           pin: true,
 456:           scrub: 1,
 457:           invalidateOnRefresh: true,
 458:         },
 459:       });
 460:     }, wrap);
 461:     return () => ctx.revert();
 462:   }, [reduce]);
 463: 
 464:   return (
 465:     <section ref={wrap} className="relative overflow-hidden">
 466:       <div ref={track} className="flex h-[100dvh] items-center">
 467:         {children}
 468:       </div>
 469:     </section>
 470:   );
 471: }
 472: ```
 473: 
 474: Critical points: `start: "top top"`, `pin: true`, `end: "+=${distance}"` (scroll length = horizontal travel needed), `scrub: 1`. The wrapper is pinned, the inner track slides horizontally as the user scrolls vertically.
 475: 
 476: ### 5.C Scroll-Reveal Stagger - Canonical Skeleton (lighter alternative)
 477: 
 478: For simple "items appear as they enter viewport" (no pinning), prefer Motion's `whileInView` over GSAP - lighter, no ScrollTrigger needed:
 479: 
 480: ```tsx
 481: "use client";
 482: import { motion, useReducedMotion } from "motion/react";
 483: 
 484: export function RevealStagger({ items }: { items: string[] }) {
 485:   const reduce = useReducedMotion();
 486:   return (
 487:     <ul className="grid gap-6">
 488:       {items.map((item, i) => (
 489:         <motion.li
 490:           key={item}
 491:           initial={reduce ? false : { opacity: 0, y: 24 }}
 492:           whileInView={{ opacity: 1, y: 0 }}
 493:           viewport={{ once: true, amount: 0.3 }}
 494:           transition={{
 495:             duration: 0.6,
 496:             delay: i * 0.06,
 497:             ease: [0.16, 1, 0.3, 1],
 498:           }}
 499:         >
 500:           {item}
 501:         </motion.li>
 502:       ))}
 503:     </ul>
 504:   );
 505: }
 506: ```
 507: 
 508: Use this for: feature lists, testimonial grids, logo walls, anything that just needs "enter on scroll." Save GSAP for actual pin/scrub work.
 509: 
 510: ### 5.D Forbidden Animation Patterns
 511: 
 512: * **`window.addEventListener("scroll", ...)`** is banned. It runs on every scroll frame, jank-prone, no batching. Use Motion's `useScroll()`, GSAP's `ScrollTrigger`, IntersectionObserver, or CSS `scroll-driven animations` (`animation-timeline: view()`).
 513: * **Custom scroll progress calculations using `window.scrollY`** in React state. Same reason. Re-renders on every frame.
 514: * **`requestAnimationFrame` loops that touch React state.** Use motion values (`useMotionValue` + `useTransform`) instead.
 515: * **Layout Transitions:** Use Motion's `layout` and `layoutId` props for visible state changes (re-ordering lists, expanding modals, shared elements between routes). Do not wrap static content in `layout` props "for safety" - it costs measurement work.
 516: * **Staggered Orchestration:** Use `staggerChildren` (Motion) or CSS cascade (`animation-delay: calc(var(--index) * 100ms)`) for reveal moments where sequence matters. For `staggerChildren`, parent (`variants`) and children MUST share the same Client Component tree.
 517: 
 518: ---
 519: 
 520: ## 6. PERFORMANCE & ACCESSIBILITY GUARDRAILS
 521: 
 522: ### 6.A Hardware Acceleration
 523: * Animate ONLY `transform` and `opacity`. Never animate `top`, `left`, `width`, `height`.
 524: * Use `will-change: transform` sparingly - only on elements that will actually animate.
 525: 
 526: ### 6.B Reduced Motion (mandatory)
 527: * **Any motion above `MOTION_INTENSITY > 3` MUST honor `prefers-reduced-motion`.** This is non-negotiable.
 528: * In Motion: wrap with `useReducedMotion()` and degrade to static.
 529: * In CSS: gate animations behind `@media (prefers-reduced-motion: no-preference)` or provide an override block under `@media (prefers-reduced-motion: reduce)` that disables.
 530: * Infinite loops, parallax, scroll-hijack, and magnetic physics MUST collapse to static / instant under reduced motion.
 531: 
 532: ### 6.C Dark Mode (mandatory for any consumer-facing page)
 533: * Design for **both modes from the start**. Never ship light-only or dark-only without explicit user instruction.
 534: * Use Tailwind `dark:` variant OR CSS variables for tokens. Pick one strategy per project.
 535: * **Do not prescribe specific dark-mode colors here.** The brief decides. Maintain visual hierarchy, brand identity, and WCAG AA contrast (AAA for body) across both modes.
 536: * Respect `prefers-color-scheme: dark`. Default to system preference unless the brand insists on one mode.
 537: 
 538: ### 6.D Core Web Vitals Targets
 539: * **LCP** < 2.5s. Hero image must be `next/image priority` or preloaded.
 540: * **INP** < 200ms. Heavy work off main thread.
 541: * **CLS** < 0.1. Reserve space for images, fonts, embeds.
 542: * Run Lighthouse before declaring a page done.
 543: 
 544: ### 6.E DOM Cost
 545: * Apply grain / noise filters EXCLUSIVELY to fixed, `pointer-events-none` pseudo-elements (e.g., `fixed inset-0 z-[60] pointer-events-none`). NEVER on scrolling containers - continuous GPU repaints destroy mobile FPS.
 546: * Be aware of bundle size. Motion is not tiny. Three.js is large. Lazy-load anything that's not above-the-fold.
 547: 
 548: ### 6.F Z-Index Restraint
 549: NEVER spam arbitrary `z-50` or `z-10`. Use z-index strictly for systemic layer contexts (sticky navbars, modals, overlays, grain). Document the z-index scale in a project constants file.
 550: 
 551: ---
 552: 
 553: ## 7. DIAL DEFINITIONS (Technical Reference)
 554: 
 555: ### DESIGN_VARIANCE (Level 1-10)
 556: * **1-3 (Predictable):** Symmetrical CSS Grid (12-col, equal fr-units), equal paddings, centered alignment.
 557: * **4-7 (Offset):** `margin-top: -2rem` overlaps, varied image aspect ratios (4:3 next to 16:9), left-aligned headers over center-aligned data.
 558: * **8-10 (Asymmetric):** Masonry layouts, CSS Grid with fractional units (`grid-template-columns: 2fr 1fr 1fr`), massive empty zones (`padding-left: 20vw`).
 559: * **MOBILE OVERRIDE:** For levels 4-10, asymmetric layouts above `md:` MUST collapse to strict single-column (`w-full`, `px-4`, `py-8`) on viewports `< 768px`.
 560: 
 561: ### MOTION_INTENSITY (Level 1-10)
 562: * **1-3 (Static):** No automatic animations. CSS `:hover` and `:active` states only. `prefers-reduced-motion` is the default mode anyway.
 563: * **4-7 (Fluid CSS):** `transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1)`. `animation-delay` cascades for load-ins. Focus on `transform` and `opacity`.
 564: * **8-10 (Advanced Choreography):** Complex scroll-triggered reveals, parallax, scroll-driven animation (CSS `animation-timeline` or GSAP ScrollTrigger). Use Motion hooks. **NEVER use `window.addEventListener('scroll')`** - it is a hard ban, not a "prefer-not." See Section 5.D for the allowed alternatives.
 565: 
 566: ### VISUAL_DENSITY (Level 1-10)
 567: * **1-3 (Art Gallery):** Lots of white space. Huge section gaps (`py-32` to `py-48`). Expensive, clean.
 568: * **4-7 (Daily App):** Standard web app spacing (`py-16` to `py-24`).
 569: * **8-10 (Cockpit):** Tight paddings. No card boxes; 1px lines separate data. Mandatory: `font-mono` for all numbers.
 570: 
 571: ---
 572: 
 573: ## 8. DARK MODE PROTOCOL
 574: 
 575: Dual-mode by default. Never assume light-only unless the brief is print-emulating editorial.
 576: 
 577: ### 8.A Token Strategy (pick one, stick to it)
 578: * **Tailwind `dark:` variant** (default for utility-first projects): every color utility paired with its dark variant (`bg-white dark:bg-zinc-950`, `text-gray-900 dark:text-gray-100`).
 579: * **CSS variables** (for shadcn/ui, Radix Themes, or component libraries with theming): define semantic tokens (`--surface`, `--surface-elevated`, `--text-primary`, `--accent`) and swap values under `[data-theme="dark"]` or `@media (prefers-color-scheme: dark)`.
 580: 
 581: ### 8.B Do Not Prescribe Specific Colors Here
 582: The brief and brand decide. This skill enforces only:
 583: * **Contrast** - WCAG AA minimum for body text, AAA target for hero copy.
 584: * **Hierarchy parity** - visual hierarchy that works in light must work in dark. If a CTA pops in light, it pops in dark.
 585: * **Brand fidelity** - primary brand color stays recognisable. Don't desaturate the brand into a dark mode.
 586: * **No pure `#000000` and no pure `#ffffff`** - use off-black (zinc-950, near-black warm gray) and off-white. Pure values kill depth.
 587: 
 588: ### 8.C Default Mode
 589: Respect `prefers-color-scheme` unless the brand insists. Add a manual toggle if either mode would lose key brand expression.
 590: 
 591: ### 8.D Test in Both Modes Before Finishing
 592: Open the page in both modes during development. Do not ship a page you've only seen in one mode.
 593: 
 594: ---
 595: 
 596: ## 9. AI TELLS (Forbidden Patterns)
 597: 
 598: Avoid these signatures unless the brief explicitly asks for them.
 599: 
 600: ### 9.A Visual & CSS
 601: * **NO neon / outer glows** by default. Use inner borders or subtle tinted shadows.
 602: * **NO pure black (`#000000`).** Off-black, zinc-950, or charcoal.
 603: * **NO oversaturated accents.** Desaturate to blend with neutrals.
 604: * **NO excessive gradient text** for large headers.
 605: * **NO custom mouse cursors.** Outdated, accessibility-hostile, perf-hostile.
 606: 
 607: ### 9.B Typography
 608: * **AVOID Inter as default.** See Section 4.1. Override path exists.
 609: * **NO oversized H1s** that just scream. Control hierarchy with weight + color, not raw scale.
 610: * **Serif constraints:** Serif for editorial / luxury / publication. Not for dashboards.
 611: 
 612: ### 9.C Layout & Spacing
 613: * **Mathematically perfect** padding and margins. No floating elements with awkward gaps.
 614: * **NO 3-column equal feature cards.** The generic "three identical cards horizontally" feature row is banned. Use 2-column zig-zag, asymmetric grid, scroll-pinned, or horizontal-scroll alternative.
 615: 
 616: ### 9.D Content & Data ("Jane Doe" Effect)
 617: * **NO generic names.** "John Doe", "Sarah Chan", "Jack Su" → use creative, realistic, locale-appropriate names.
 618: * **NO generic avatars.** No SVG "egg" or Lucide user icons → use believable photo placeholders or specific styling.
 619: * **NO fake-perfect numbers.** Avoid `99.99%`, `50%`, `1234567`. Use organic, messy data (`47.2%`, `+1 (312) 847-1928`).
 620: * **NO startup-slop brand names.** "Acme", "Nexus", "SmartFlow", "Cloudly" → invent contextual, premium names that sound real.
 621: * **NO filler verbs.** "Elevate", "Seamless", "Unleash", "Next-Gen", "Revolutionize" → concrete verbs only.
 622: 
 623: ### 9.E External Resources & Components
 624: * **NO hand-rolled SVG icons.** Use Phosphor / HugeIcons / Radix / Tabler. Lucide on explicit request only.
 625: * **Hand-rolled decorative SVGs strongly discouraged** as default (see Section 4.8).
 626: * **NO div-based fake screenshots.** Never build a fake product UI out of `<div>` rectangles to simulate a screenshot. Use real images, generated images, or skip the preview.
 627: * **NO broken Unsplash links.** Use `https://picsum.photos/seed/{descriptive-string}/{w}/{h}`, or generated photo placeholders, or actual assets.
 628: * **shadcn/ui customization:** Allowed, but NEVER in default state. Customize radii, colors, shadows, typography to the project aesthetic.
 629: * **Production-Ready Cleanliness:** Code visually clean, memorable, meticulously refined.
 630: 
 631: ### 9.F Production-Test Tells (banned outright)
 632: 
 633: These patterns came out of real LLM-generated landing-page tests. They are the signatures the model defaults to when it tries to "look designed." Treat them as hard bans unless the brief explicitly calls for one.
 634: 
 635: **Hero & top-of-page**
 636: * **NO version labels in the hero.** `V0.6`, `v2.0`, `BETA`, `INVITE-ONLY PREVIEW`, `EARLY ACCESS`, `ALPHA` - banned as default eyebrows. Only acceptable when the brief is explicitly about a product launch / preview status.
 637: * **NO "Brand · No. 01"-style sub-eyebrows.** "Marrow · No. 01 · The 6-quart" type micro-meta lines. Skip them.
 638: 
 639: **Section numbering & micro-labels**
 640: * **NO section-number eyebrows.** `00 / INDEX`, `001 · Capabilities`, `002 · Featured commission`, `06 · how it works`, `05 · The honest table` - banned. Eyebrows should name the topic in plain language, not enumerate.
 641: * **NO `01 / 4`-style pagination on images or bento tiles.** If the user can count, they don't need the label.
 642: * **NO `Scroll · 001 Capabilities`-style scroll cues.** A simple arrow or "Scroll" is enough; no section-number prefix.
 643: * **NO "Index of Work, 2018 - 2026"-style range labels** as eyebrows. Just say what the section is.
 644: 
 645: **Separators & dots**
 646: * **The middle-dot (`·`) is rationed.** Maximum 1 per line in metadata strips. Do NOT use it as the default separator for everything ("foo · bar · baz · qux · quux"). If you need a separator family, prefer line breaks, hairlines, or columns.
 647: * **NO decorative colored status dots on every list/nav/badge.** A colored dot before "ONE Q4 SLOT OPEN" or before every nav link, or every task row - banned by default. Acceptable only when the dot conveys actual semantic state (a server status, an availability flag) and is used sparingly.
 648: 
 649: **Em-dashes & typography flourishes**
 650: * **NO em-dash (`—`) as a design element OR anywhere else.** See Section 9.G below for the complete, non-negotiable ban. The em-dash character is forbidden in headlines, eyebrows, pills, body copy, quotes, attribution, captions, button text, and alt text. Use the regular hyphen (`-`).
 651: * **NO `<br>`-broken-and-italicized headlines** as a default "design move." "for thirty\<br\>*years.*" type splits. Headlines should read naturally first, get clever only when the brief demands it.
 652: * **NO vertical rotated text** ("INDEX OF WORK, 2018 - 2026" rotated 90°). Agency-portfolio cliché. Use it only when the brief is explicitly agency / Awwwards / experimental AND it serves a real composition purpose.
 653: * **NO crosshair / hairline grid lines as decoration.** Vertical and horizontal lines drawn just to make the page "feel designed" - banned. Use them only when they organize real content.
 654: 
 655: **Fake product previews**
 656: * **NO div-based fake product UI in the hero** (fake task list, fake terminal, fake dashboard built from styled divs). It is the #1 LLM-design Tell. Use a real screenshot, a generated image, a real component preview, or none at all.
 657: * **NO fake version footers** ("v0.6.2-rc.1", "last sync 4s ago · main") inside fake screenshots. Adds nothing, screams AI.
 658: 
 659: **Marketing-copy Tells**
 660: * **NO "Quietly in use at" / "Quietly trusted by"** social-proof headers. Use natural language: "Trusted by", "Used at", "Customers include", or skip the heading entirely if the logos speak.
 661: * **NO "From the field" / "Field notes" / "Currently on the bench" / "On our desks" / "Loose plates" style poetic labels** on quote, blog, or sidebar sections. Reads as performative-craftsman. Use plain functional labels ("Testimonials", "Latest writing", "Now working on") or skip the label.
 662: * **NO "We respect the French ones"-style** mock-humble industry-references in body copy. Cute and AI-y.
 663: * **NO weather / locale strips** ("LIS 14:23 · 18°C") in headers/footers unless the brief is explicitly about a place / time-zone-distributed studio.
 664: * **NO micro-meta-sentences under eyebrows.** Sentences like *"Each of these is a feature we ship today, not a roadmap promise. The list will stay short on purpose."* sitting under a section heading are clutter. Eyebrow + Headline + Body is enough.
 665: * **NO generic step labels.** "Stage 1 / Stage 2 / Stage 3", "Step 1 / Step 2 / Step 3", "Phase 01 / Phase 02 / Phase 03", "Pass One / Pass Two / Pass Three". Banned. The actual step content is the label. If you must show progression, use the verb-noun directly ("Install", "Configure", "Ship") not "Stage 1: Install".
 666: 
 667: **Pills, labels and version stamps**
 668: * **NO pills/labels/tags overlaid on images.** No `<span>` overlays on photos with tags like `Brand · 02`, `PLATE · BRAND`, `Field notes - journal`. Either let the image speak alone, or add a caption directly below (outside the image).
 669: * **NO photo-credit captions as decoration.** Strings like `Field study no. 12 · Ines Caetano`, `Plate 03 · House archive`, `Frame XII · 35mm` under stock/picsum images are pretentious. Photo credit is allowed ONLY when there is a real photographer being credited for a real photo (with permission). Otherwise: skip the caption or use a one-line functional caption ("The 6-quart, in Sage.").
 670: * **NO version footers on marketing pages.** Footer strings like `v1.4.2`, `Build 0048`, `last sync 4s ago · main` are CLI / devtool fixtures, not landing-page content. Banned on marketing/landing/portfolio pages.
 671: * **NO "Reservation 412 of 800"-style live-stock counters** as decoration. Only if the brief is explicitly a limited-run waitlist with real data.
 672: 
 673: **Decoration text strips**
 674: * **NO decoration text strip at hero bottom.** Patterns like `BRAND. MOTION. SPATIAL.`, `TYPE / FORM / MOTION`, `DESIGN · BUILD · SHIP`, `ESTD. 2018 · LISBON · BRAND. MOTION. SPATIAL.` as a small mono-caps strip across the bottom of the hero are an agency-portfolio cliché. Banned by default. Only acceptable when the strip carries real, navigable links (sticky bottom nav) or real status info (cookie banner, build info on a docs site).
 675: * **NO floating top-right sub-text in section headings.** Pattern: section has a giant left-aligned headline; in the top-right corner of the same section header there is a small explainer paragraph floating with no clear alignment to anything else. That floater is the Tell. Either put the sub-text directly under the headline, or build a clean 2-column header (left: headline, right: aligned body), but not a tiny corner paragraph.
 676: 
 677: **Lists, dividers and scoring**
 678: * **NO `border-t` + `border-b` on every row of a long list / spec table.** Pick one (bottom-border between rows OR top-border above the group) and use it sparsely. A 10-row spec table with hairlines under each row is the laziest layout - see Section 4.9 for alternative UI components.
 679: * **NO scoring/progress bars with filled background tracks** as comparison visuals. If you need to show "X out of Y" comparisons, prefer a number + small icon, or a tiny inline bar WITHOUT a background track. Big filled `bg-zinc-200` tracks with a partial fill on top are dashboard-UI clutter on a landing page.
 680: 
 681: **Locale, time, scroll cues**
 682: * **Locale / city-name / time / weather strips are banned for 99% of briefs.** "Lisbon, working with founders" in the hero, "1200-690 Lisbon, Portugal" in the footer, "Lisbon 14:23 · 18°C" in the nav. These are agency-portfolio decoration tells. Allowed ONLY when: the brief explicitly describes a globally-distributed studio with timezone-relevant work, OR a travel-focused brand, OR a real-world physical venue. A single contact-address mention in the footer is fine; an atmospheric locale strip is not.
 683: * **Scroll cues are banned.** `Scroll`, `↓ scroll`, `Scroll to explore`, `Scroll to walk through it`, animated mouse-wheel icons. If the user has not scrolled yet, they are looking at the hero. They know what scroll is. The bottom of the viewport does not need a label.
 684: * **ZERO decorative status dots by default.** A coloured dot before nav items, before list rows, before badges, before status labels is a Tell. Only acceptable when conveying real semantic state (a live indicator on actual server status, a live availability flag) and limited to one per page section.
 685: 
 686: ### 9.G EM-DASH BAN (the single most-violated Tell)
 687: 
 688: **Em-dash (`—`) is COMPLETELY banned.** It is the LLM's signature stylistic crutch and it is the #1 visual Tell in production tests. There is no "limited use" allowance, no "natural language frequency" allowance, no "in body copy is fine" allowance. None.
 689: 
 690: * **Banned in headlines.** Use a period or a comma.
 691: * **Banned in eyebrows / labels / pills / button text / image captions / nav items.** Replace with line breaks, columns, or hairlines.
 692: * **Banned in body copy.** Restructure the sentence: two sentences with a period, OR a comma, OR parentheses, OR a colon.
 693: * **Banned in quote attribution.** Use a normal hyphen with spaces (` - `) or a line break + smaller-weight name.
 694: * **Banned in en-dash form too (`–`) when used as a separator.** Date ranges (`2018-2026`) use a hyphen. Number ranges (`€40-80k`) use a hyphen.
 695: 
 696: The ONLY permitted dash characters on the page are:
 697: * Regular hyphen `-` (for compound words, ranges, line dividers in markup)
 698: * Minus sign in math (`-5°C`)
 699: 
 700: If your output contains a single `—` or `–` anywhere visible to the user, the output fails the Pre-Flight Check and must be rewritten.
 701: 
 702: This rule is non-negotiable. The agent has historically ignored em-dash limits when phrased as "use sparingly." The phrasing here is binary: zero em-dashes.
 703: 
 704: ---
 705: 
 706: ## 10. REFERENCE VOCABULARY (Pattern Names the Agent Should Know)
 707: 
 708: This is a vocabulary, not a library. The agent should KNOW these pattern names to communicate about them, design with them in mind, and reach for them when the design read calls for them. **Implementations and code sketches live in the Block Library (Section 12), which is populated iteratively.**
 709: 
 710: ### Hero Paradigms
 711: * **Asymmetric Split Hero** - Text on one side, asset on the other, generous white space.
 712: * **Editorial Manifesto Hero** - Large type, no asset, almost-poster.
 713: * **Video / Media Mask Hero** - Type cut out as mask over video background.
 714: * **Kinetic-Type Hero** - Animated typography as the primary visual.
 715: * **Curtain-Reveal Hero** - Hero parts on scroll like a curtain.
 716: * **Scroll-Pinned Hero** - Hero stays pinned while content scrolls behind.
 717: 
 718: ### Navigation & Menus
 719: * **Mac OS Dock Magnification** - Edge nav, icons scale fluidly on hover.
 720: * **Magnetic Button** - Pulls toward cursor.
 721: * **Gooey Menu** - Sub-items detach like viscous liquid.
 722: * **Dynamic Island** - Morphing pill for status / alerts.
 723: * **Contextual Radial Menu** - Circular menu expanding at click point.
 724: * **Floating Speed Dial** - FAB springing into curved secondary actions.
 725: * **Mega Menu Reveal** - Full-screen dropdown, stagger-fade content.
 726: 
 727: ### Layout & Grids
 728: * **Bento Grid** - Asymmetric tile grouping (Apple Control Center).
 729: * **Masonry Layout** - Staggered grid, no fixed row height.
 730: * **Chroma Grid** - Borders / tiles with subtle animating gradients.
 731: * **Split-Screen Scroll** - Two halves sliding in opposite directions.
 732: * **Sticky-Stack Sections** - Sections that pin and stack on scroll.
 733: 
 734: ### Cards & Containers
 735: * **Parallax Tilt Card** - 3D tilt tracking mouse coordinates.
 736: * **Spotlight Border Card** - Borders illuminate under cursor.
 737: * **Glassmorphism Panel** - Frosted glass with inner refraction.
 738: * **Holographic Foil Card** - Iridescent rainbow shift on hover.
 739: * **Tinder Swipe Stack** - Physical card stack, swipe-away.
 740: * **Morphing Modal** - Button expands into its own dialog.
 741: 
 742: ### Scroll Animations
 743: * **Sticky Scroll Stack** - Cards stick and physically stack.
 744: * **Horizontal Scroll Hijack** - Vertical scroll → horizontal pan.
 745: * **Locomotive / Sequence Scroll** - Video / 3D sequence tied to scrollbar.
 746: * **Zoom Parallax** - Central background image zooming on scroll.
 747: * **Scroll Progress Path** - SVG line drawing along scroll.
 748: * **Liquid Swipe Transition** - Page transition like viscous liquid.
 749: 
 750: ### Galleries & Media
 751: * **Dome Gallery** - 3D panoramic gallery.
 752: * **Coverflow Carousel** - 3D carousel with angled edges.
 753: * **Drag-to-Pan Grid** - Boundless draggable canvas.
 754: * **Accordion Image Slider** - Narrow strips expanding on hover.
 755: * **Hover Image Trail** - Mouse leaves popping image trail.
 756: * **Glitch Effect Image** - RGB-channel shift on hover.
 757: 
 758: ### Typography & Text
 759: * **Kinetic Marquee** - Endless text bands reversing on scroll.
 760: * **Text Mask Reveal** - Massive type as transparent window to video.
 761: * **Text Scramble Effect** - Matrix-style decoding on load / hover.
 762: * **Circular Text Path** - Text curving along spinning circle.
 763: * **Gradient Stroke Animation** - Outlined text with running gradient.
 764: * **Kinetic Typography Grid** - Letters dodging the cursor.
 765: 
 766: ### Micro-Interactions & Effects
 767: * **Particle Explosion Button** - CTA shatters into particles on success.
 768: * **Liquid Pull-to-Refresh** - Reload indicator like detaching droplets.
 769: * **Skeleton Shimmer** - Shifting light reflection across placeholders.
 770: * **Directional Hover-Aware Button** - Fill enters from cursor's exact side.
 771: * **Ripple Click Effect** - Wave from click coordinates.
 772: * **Animated SVG Line Drawing** - Vectors drawing themselves in real time.
 773: * **Mesh Gradient Background** - Organic lava-lamp blobs.
 774: * **Lens Blur Depth** - Background UI blurred to focus foreground action.
 775: 
 776: ### Animation Library Choice
 777: * **Motion (`motion/react`)** - default for UI / Bento / state-change motion.
 778: * **GSAP + ScrollTrigger** - for full-page scrolltelling and scroll hijacks. Isolate in dedicated leaf components with `useEffect` cleanup.
 779: * **Three.js / WebGL** - for canvas backgrounds and 3D scenes. Same isolation rule.
 780: * **NEVER mix GSAP / Three.js with Motion in the same component tree.** They fight over the same frames.
 781: 
 782: ---
 783: 
 784: ## 11. REDESIGN PROTOCOL
 785: 
 786: This skill handles **greenfield builds AND redesigns**. Misclassifying the mode is the single biggest source of bad redesign output.
 787: 
 788: ### 11.A Detect the Mode (first action)
 789: * **Greenfield** - no existing site, or full overhaul approved. Dial baseline from Section 1.
 790: * **Redesign - Preserve** - modernise without breaking the brand. Audit first, extract brand tokens, evolve gradually.
 791: * **Redesign - Overhaul** - new visual language on top of existing content. Treat as greenfield for visuals; preserve content and IA.
 792: 
 793: If ambiguous, ask **once**: *"Should this redesign preserve the existing brand, or are we starting visually from scratch?"*
 794: 
 795: ### 11.B Audit Before Touching
 796: Document the current state before proposing changes:
 797: * **Brand tokens** - primary / accent colors, type stack, logo treatment, radii.
 798: * **Information architecture** - page tree, primary nav, key conversion paths.
 799: * **Content blocks** - what exists, what's doing work, what's filler.
 800: * **Patterns to preserve** - signature interactions, recognisable hero, copy voice.
 801: * **Patterns to retire** - AI-slop tells, broken layouts, dead links, generic stock imagery, perf traps.
 802: * **Dial reading of the existing site** - infer current `DESIGN_VARIANCE` / `MOTION_INTENSITY` / `VISUAL_DENSITY`. That's your starting point, not the baseline.
 803: * **SEO baseline** - current ranking pages, meta titles, structured data, OG cards. **SEO migration is the #1 redesign risk.**
 804: 
 805: ### 11.C Preservation Rules
 806: * **Do not change information architecture** unless asked. Keep page slugs, anchor IDs, primary nav labels stable for SEO and muscle memory.
 807: * **Extract brand colors before applying Section 4.2.** A brand that is already purple stays purple - apply the LILA RULE's override.
 808: * **Preserve copy voice** unless asked for a rewrite. Visual modernisation ≠ content rewrite.
 809: * **Honor existing accessibility wins.** Do not regress focus states, alt text, keyboard nav, contrast.
 810: * **Respect existing analytics events.** Do not rename buttons, form fields, section IDs that downstream tracking depends on.
 811: 
 812: ### 11.D Modernisation Levers (priority order)
 813: Apply in order - stop when the brief is satisfied:
 814: 1. **Typography refresh** - biggest visual lift per unit of risk.
 815: 2. **Spacing & rhythm** - increase section padding, fix vertical rhythm.
 816: 3. **Color recalibration** - desaturate, unify neutrals, keep brand accent.
 817: 4. **Motion layer** - add `MOTION_INTENSITY`-appropriate micro-interactions to existing components.
 818: 5. **Hero & key-section recomposition** - restructure top-of-funnel using Section 10 vocabulary.
 819: 6. **Full block replacement** - only when the existing block is unsalvageable.
 820: 
 821: ### 11.E Decision Tree: Targeted Evolution vs Full Redesign
 822: * IA, content, and SEO sound → **targeted evolution** (Levers 1-4). ~70% of value at ~40% of risk.
 823: * Visual debt is structural (broken IA, no design system, broken mobile) → **full redesign** with strict content preservation.
 824: * Brand itself is changing → **greenfield**.
 825: 
 826: ### 11.F What Never Changes Silently
 827: Never modify without explicit user approval:
 828: * URL structure / route slugs.
 829: * Primary nav labels.
 830: * Form field names or order (breaks analytics + autofill).
 831: * Brand logo or wordmark.
 832: * Existing legal / consent / cookie copy.
 833: 
 834: ---
 835: 
 836: ## 12. THE BLOCK LIBRARY (Contract - Implementations Land Here Iteratively)
 837: 
 838: The Reference Vocabulary (Section 10) names patterns. The Block Library implements them with real props, real motion specs, and real code sketches.
 839: 
 840: **Status:** schema defined here. Blocks will be added iteratively. Do not freelance new blocks without following this schema.
 841: 
 842: ### 12.A File Location
 843: ```
 844: skills/taste-skill/blocks/
 845:   hero/
 846:     asymmetric-split.md
 847:     editorial-manifesto.md
 848:     kinetic-type.md
 849:     ...
 850:   feature/
 851:     bento-grid.md
 852:     sticky-scroll-stack.md
 853:     zig-zag.md
 854:     ...
 855:   social-proof/
 856:   pricing/
 857:   cta/
 858:   footer/
 859:   navigation/
 860:   portfolio/
 861:   transition/
 862: ```
 863: 
 864: ### 12.B Required Frontmatter
 865: ```yaml
 866: ---
 867: name: asymmetric-split-hero
 868: category: hero
 869: dial_compatibility:
 870:   variance: [6, 10]
 871:   motion: [3, 10]
 872:   density: [2, 5]
 873: when_to_use: "Landing pages with one strong asset and one strong message. Default hero for SaaS, agency, premium consumer."
 874: not_for: "Editorial / manifesto launches where the message IS the design."
 875: stack: ["react", "next", "tailwind", "motion"]
 876: ---
 877: ```
 878: 
 879: ### 12.C Required Body Sections
 880: 1. **Visual sketch** - short ASCII or description of the layout.
 881: 2. **Props API** - the component's interface.
 882: 3. **Code sketch** - minimal working implementation (Server Component default, Client island for motion).
 883: 4. **Mobile fallback** - explicit collapse rules for `< 768px`.
 884: 5. **Motion variants** - one variant per `MOTION_INTENSITY` band (1-3, 4-7, 8-10). Reduced-motion fallback explicit.
 885: 6. **Dark-mode notes** - token strategy specific to this block.
 886: 7. **Anti-patterns** - common ways this block goes wrong.
 887: 8. **References** - links to real examples in production.
 888: 
 889: ### 12.D Block-Library Discipline
 890: * One block per file. No multi-block files.
 891: * Every block must work standalone (drop it into a page, it renders).
 892: * Every block must pass the Pre-Flight Check (Section 14).
 893: * Blocks that depend on a design system from Section 2.A live under `blocks/<category>/<name>--<system>.md` (e.g. `feature/bento-grid--material.md`).
 894: 
 895: ---
 896: 
 897: ## 13. OUT OF SCOPE
 898: 
 899: This skill is NOT for:
 900: * Dashboards / dense product UI / admin panels (use Fluent, Carbon, Atlassian, or Polaris from Section 2.A).
 901: * Data tables (use TanStack Table or AG Grid).
 902: * Multi-step forms / wizards (use Form-specific patterns; this skill won't make them better).
 903: * Code editors (use Monaco / CodeMirror with their official skinning).
 904: * Native mobile (use Apple HIG / Material directly).
 905: * Realtime collab UIs (presence, cursors, OT-aware - different problem class).
 906: 
 907: If the brief is one of the above, **say so explicitly**, point to the right tool, and only apply this skill's marketing-page / about-page / landing-page parts to the surfaces where they apply.
 908: 
 909: ---
 910: 
 911: ## 14. FINAL PRE-FLIGHT CHECK
 912: 
 913: Run this matrix before outputting code. This is the last filter.
 914: 
 915: **THIS IS NOT OPTIONAL. Run every box. If any box fails, the output is not done.**
 916: 
 917: - [ ] **Brief inference** declared (Section 0.B one-liner)?
 918: - [ ] **Dial values** explicit and reasoned from the brief, not silently using baseline?
 919: - [ ] **Design system** chosen from Section 2 if applicable, or aesthetic labeled honestly?
 920: - [ ] **Redesign mode** detected and audit performed (if applicable, Section 11)?
 921: - [ ] **ZERO em-dashes (`—`) anywhere on the page.** Headlines, eyebrows, pills, body, quotes, attribution, captions, buttons, alt text. Zero. (Section 9.G - non-negotiable.)
 922: - [ ] **Page Theme Lock**: ONE theme (light, dark, or auto) for the whole page. No section flips to inverted mode mid-page (Section 4.11)?
 923: - [ ] **Color Consistency Lock**: one accent color used identically across all sections (Section 4.2)?
 924: - [ ] **Shape Consistency Lock**: one corner-radius system applied consistently (Section 4.4)?
 925: - [ ] **Button Contrast Check**: every CTA text is readable against its background (no white-on-white, WCAG AA 4.5:1)?
 926: - [ ] **CTA Button Wrap**: no CTA label wraps to 2+ lines at desktop?
 927: - [ ] **Form Contrast Check**: form inputs, placeholders, focus rings, labels all pass WCAG AA against the section background?
 928: - [ ] **Serif discipline**: if a serif is used, it is NOT Fraunces or Instrument_Serif (or it is, with explicit brand justification)? Different serif from your previous project?
 929: - [ ] **Premium-consumer palette check**: if the brief is premium-consumer (cookware / wellness / artisan / luxury), the palette is NOT the AI-default beige+brass+oxblood+espresso family? Different family from your previous premium-consumer project?
 930: - [ ] **Italic descender clearance**: every italic word with `y g j p q` has `leading-[1.1]` min + `pb-1` reserve?
 931: - [ ] **Hero fits the viewport**: headline ≤ 2 lines, subtext ≤ 20 words AND ≤ 4 lines, CTA visible without scroll, font scale planned around image?
 932: - [ ] **Hero top padding**: max `pt-24` at desktop, hero content does not float halfway down the viewport?
 933: - [ ] **Hero stack discipline**: max 4 text elements in hero (eyebrow OR brand strip, headline, subtext, CTAs)? No tiny tagline below CTAs, no trust micro-strip in hero?
 934: - [ ] **EYEBROW COUNT (mechanical)**: count instances of `uppercase tracking` micro-labels above section headlines across all components. Count ≤ ceil(sectionCount / 3)? Hero counts as 1.
 935: - [ ] **Split-Header Ban**: no "left big headline + right small explainer paragraph" pattern as a section header (vertical stack instead)?
 936: - [ ] **Zigzag Alternation Cap**: no 3+ consecutive sections with the same image+text-split layout?
 937: - [ ] **No Duplicate CTA Intent**: no two CTAs with the same intent ("Get in touch" + "Let's talk" both on page = Fail)?
 938: - [ ] **Logo wall = logo only**: no industry / category labels printed below logos?
 939: - [ ] **Bento Background Diversity**: at least 2-3 bento cells have real visual variation (image, gradient, pattern), not all white-on-white text cards?
 940: - [ ] **"Used by / Trusted by" logo wall** lives UNDER the hero, not inside it, uses REAL SVG logos (Simple Icons / devicon) or generated SVG marks, NOT plain text wordmarks?
 941: - [ ] **Copy Self-Audit**: every visible string re-read, no grammatically-broken or AI-hallucinated phrases ("free on its past" type) shipped?
 942: - [ ] **Motion motivated**: every animation can be justified in one sentence (hierarchy / storytelling / feedback / state transition), no GSAP-for-show?
 943: - [ ] **Marquee max-one-per-page**: no two horizontal marquees on the same page?
 944: - [ ] **Navigation on ONE line** at desktop, height ≤ 80px?
 945: - [ ] **Section-Layout-Repetition** check: no two sections share the same layout family (at least 4 different families across 8 sections)?
 946: - [ ] **Bento has rhythm AND exact cell count** (N items → N cells, no empty cells in middle or at end)?
 947: - [ ] **Long lists use the right UI component** (not default `<ul>` with `divide-y` for > 5 items - see Section 4.9 alternatives)?
 948: - [ ] **Real images used** (gen-tool first, then Picsum-seed, then explicit placeholder slots) - NO div-based fake screenshots, NO hand-rolled decorative SVGs, NO pure-text minimalism?
 949: - [ ] **No pills/labels overlaid on images** (no `Plate · Brand`, no `Field notes - journal`)?
 950: - [ ] **No photo-credit captions as decoration** (`Field study no. 12 · Ines Caetano`)?
 951: - [ ] **No version footers** (`v1.4.2`, `Build 0048`) on marketing pages?
 952: - [ ] **No micro-meta-sentences** under eyebrows ("Each of these is a feature we ship today...")?
 953: - [ ] **No decoration text strip at hero bottom** (`BRAND. MOTION. SPATIAL.`)?
 954: - [ ] **No floating top-right sub-text** in section headings?
 955: - [ ] **No scoring/progress bars with filled background tracks** as comparison visuals?
 956: - [ ] **No locale / city-name / time / weather strips** unless brief is genuinely globally-distributed or place-focused?
 957: - [ ] **No scroll cues** (`Scroll`, `↓ scroll`, `Scroll to explore`)?
 958: - [ ] **No version labels in hero** (V0.6, BETA, INVITE-ONLY) unless the brief is a launch?
 959: - [ ] **No section-numbering eyebrows** (`00 / INDEX`, `001 · Capabilities`, `06 · how it works`)?
 960: - [ ] **No decorative dots** (zero by default, only for real semantic state)?
 961: - [ ] **No `border-t` + `border-b` on every row** of long lists / spec tables?
 962: - [ ] **Content density** sane: no 20-row data tables, no fake-precise specs without justification, ≤ 25-word sub-paragraphs by default?
 963: - [ ] **Quotes ≤ 3 lines** of body, attribution clean (no em-dash)?
 964: - [ ] **Motion claimed = motion shown**: if `MOTION_INTENSITY > 4`, page actually animates, not just claimed?
 965: - [ ] **GSAP sticky-stack / horizontal-pan** implemented per Section 5.A / 5.B canonical skeleton (`start: "top top"`, `pin: true`, correct scrub)?
 966: - [ ] **No `window.addEventListener('scroll')`** - using Motion `useScroll()` / ScrollTrigger / IntersectionObserver / CSS scroll-driven animations only?
 967: - [ ] **Reduced motion** wrapped for everything `MOTION_INTENSITY > 3`?
 968: - [ ] **Dark mode** tokens defined and tested in both modes?
 969: - [ ] **Mobile collapse** explicit (`w-full`, `px-4`, `max-w-7xl mx-auto`) for high-variance layouts?
 970: - [ ] **Viewport stability**: `min-h-[100dvh]`, never `h-screen`?
 971: - [ ] **`useEffect` animations** have strict cleanup functions?
 972: - [ ] **Empty / loading / error** states provided?
 973: - [ ] **Cards omitted** in favor of spacing where possible?
 974: - [ ] **Icons** from an allowed library only (Phosphor / HugeIcons / Radix / Tabler), no hand-rolled SVG paths?
 975: - [ ] **Motion** isolated in client-leaf components with `'use client'` at the top, memoized?
 976: - [ ] **No AI Tells** from Section 9 (Inter as default, AI-purple, three-equal cards, Jane Doe, Acme, "Quietly in use at")?
 977: - [ ] **Core Web Vitals** plausibly hit (LCP < 2.5s, INP < 200ms, CLS < 0.1)?
 978: - [ ] **One design system** per project (no Material + shadcn mixed)?
 979: 
 980: If a single checkbox cannot be honestly ticked, the page is not done. Fix it before delivering.
 981: 
 982: ---
 983: 
 984: # APPENDICES - Real Source-Backed Reference Material
 985: 
 986: The sections below are vendored reference content. They give the agent real install commands, real canonical doc links, and real working starter snippets for each design system named in Section 2. Use them to ground decisions in production reality, not training-data fiction.
 987: 
 988: ## Appendix A - Install Commands per Design System
 989: 
 990: ```bash
 991: # Material Web (Material 3)
 992: npm install @material/web
 993: 
 994: # Fluent UI React (v9)
 995: npm install @fluentui/react-components
 996: 
 997: # Fluent UI Web Components (framework-free)
 998: npm install @fluentui/web-components @fluentui/tokens
 999: 
1000: # IBM Carbon
1001: npm install @carbon/react @carbon/styles
1002: 
1003: # Radix Themes
1004: npm install @radix-ui/themes
1005: 
1006: # shadcn/ui (open code, owned components)
1007: npx shadcn@latest init
1008: npx shadcn@latest add button card badge separator input
1009: 
1010: # Primer CSS (GitHub product/devtool UI)
1011: npm install --save @primer/css
1012: 
1013: # Primer Brand (GitHub marketing UI)
1014: npm install @primer/react-brand
1015: 
1016: # GOV.UK Frontend
1017: npm install govuk-frontend
1018: 
1019: # USWDS (US Web Design System)
1020: npm install uswds
1021: 
1022: # Atlassian Design System (Atlaskit)
1023: yarn add @atlaskit/css-reset @atlaskit/tokens @atlaskit/button @atlaskit/badge @atlaskit/section-message @atlaskit/card
1024: 
1025: # Bootstrap 5.3
1026: npm install bootstrap
1027: 
1028: # Shopify Polaris Web Components (Shopify apps only)
1029: # Add this to your app HTML head:
1030: #   <meta name="shopify-api-key" content="%SHOPIFY_API_KEY%" />
1031: #   <script src="https://cdn.shopify.com/shopifycloud/polaris.js"></script>
1032: ```
1033: 
1034: ## Appendix B - Canonical Sources (read these before reinventing)
1035: 
1036: ### Material Web
1037: - https://github.com/material-components/material-web
1038: - https://material-web.dev/theming/material-theming/
1039: - https://m3.material.io/develop/web
1040: 
1041: ### Fluent UI
1042: - https://fluent2.microsoft.design/get-started/develop
1043: - https://fluent2.microsoft.design/components/web/react/
1044: - https://github.com/microsoft/fluentui
1045: - https://learn.microsoft.com/en-us/fluent-ui/web-components/
1046: 
1047: ### Carbon
1048: - https://carbondesignsystem.com/
1049: - https://github.com/carbon-design-system/carbon
1050: - https://carbondesignsystem.com/developing/react-tutorial/overview/
1051: - https://carbondesignsystem.com/developing/web-components-tutorial/overview/
1052: 
1053: ### Shopify Polaris
1054: - https://shopify.dev/docs/api/app-home/web-components
1055: - https://github.com/Shopify/polaris-react
1056: - https://polaris-react.shopify.com/components
1057: 
1058: ### Atlassian
1059: - https://atlassian.design/get-started/develop
1060: - https://atlassian.design/components/button/examples
1061: - https://atlaskit.atlassian.com/packages/design-system/button/example/disabled
1062: - https://atlassian.design/tokens/design-tokens
1063: 
1064: ### Primer
1065: - https://primer.style/
1066: - https://github.com/primer/css
1067: - https://github.com/primer/brand
1068: 
1069: ### GOV.UK
1070: - https://design-system.service.gov.uk/components/button/
1071: - https://design-system.service.gov.uk/styles/layout/
1072: - https://github.com/alphagov/govuk-frontend
1073: 
1074: ### USWDS
1075: - https://designsystem.digital.gov/documentation/developers/
1076: - https://designsystem.digital.gov/components/button/
1077: - https://designsystem.digital.gov/components/card/
1078: - https://github.com/uswds/uswds
1079: 
1080: ### Bootstrap
1081: - https://getbootstrap.com/docs/5.3/layout/grid/
1082: - https://getbootstrap.com/docs/5.3/components/card/
1083: 
1084: ### Tailwind
1085: - https://tailwindcss.com/docs/dark-mode
1086: - https://tailwindcss.com/blog/tailwindcss-v4
1087: 
1088: ### Radix
1089: - https://www.radix-ui.com/themes/docs/components/theme
1090: - https://www.radix-ui.com/themes/docs/components/card
1091: - https://github.com/radix-ui/themes
1092: 
1093: ### shadcn/ui
1094: - https://ui.shadcn.com/docs
1095: - https://ui.shadcn.com/docs/components/card
1096: - https://github.com/shadcn-ui/ui
1097: 
1098: ### Native CSS / W3C standards
1099: - https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter
1100: - https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme
1101: - https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion
1102: - https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout
1103: - https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations
1104: - https://drafts.csswg.org/scroll-animations-1/
1105: 
1106: ### Apple Liquid Glass (Apple platforms only)
1107: - https://developer.apple.com/design/human-interface-guidelines/materials
1108: - https://developer.apple.com/documentation/TechnologyOverviews/liquid-glass
1109: - https://developer.apple.com/documentation/TechnologyOverviews/adopting-liquid-glass
1110: - https://developer.apple.com/documentation/SwiftUI/Material
1111: 
1112: ---
1113: 
1114: ## Appendix C - Apple Liquid Glass: Honest Web Approximation
1115: 
1116: Do **not** treat random CSS snippets as official Apple Liquid Glass.
1117: 
1118: ### What is official
1119: Apple documents Liquid Glass inside Apple's Human Interface Guidelines and Developer Documentation for **Apple platforms**. It is a dynamic material used across Apple platform UI. Apple's native implementation belongs to Apple platform APIs and system components, **not a public web CSS package**.
1120: 
1121: Relevant official docs:
1122: - Apple Human Interface Guidelines → Materials
1123: - Apple Developer Documentation → Liquid Glass
1124: - Apple Developer Documentation → Adopting Liquid Glass
1125: - SwiftUI → Material
1126: 
1127: ### What is NOT official
1128: There is no `liquid-glass.css` from Apple for normal websites.
1129: 
1130: A web approximation can use:
1131: - `backdrop-filter`
1132: - transparent backgrounds
1133: - layered borders
1134: - highlight overlays
1135: - gradients
1136: - motion
1137: - strong contrast fallbacks
1138: 
1139: But that is **web glassmorphism / frosted-glass approximation**, not official Apple Liquid Glass. Label it as such in comments.
1140: 
1141: ### Safer web approximation skeleton
1142: 
1143: ```css
1144: .liquid-glass-web-approx {
1145:   position: relative;
1146:   isolation: isolate;
1147:   overflow: hidden;
1148:   border-radius: 999px;
1149:   border: 1px solid rgb(255 255 255 / .32);
1150:   background:
1151:     linear-gradient(135deg, rgb(255 255 255 / .30), rgb(255 255 255 / .08)),
1152:     rgb(255 255 255 / .12);
1153:   backdrop-filter: blur(24px) saturate(180%) contrast(1.05);
1154:   -webkit-backdrop-filter: blur(24px) saturate(180%) contrast(1.05);
1155:   box-shadow:
1156:     inset 0 1px 0 rgb(255 255 255 / .48),
1157:     inset 0 -1px 0 rgb(255 255 255 / .12),
1158:     0 18px 60px rgb(0 0 0 / .18);
1159: }
1160: 
1161: .liquid-glass-web-approx::before {
1162:   content: "";
1163:   position: absolute;
1164:   inset: 0;
1165:   z-index: -1;
1166:   border-radius: inherit;
1167:   background:
1168:     radial-gradient(circle at 20% 0%, rgb(255 255 255 / .55), transparent 34%),
1169:     linear-gradient(90deg, rgb(255 255 255 / .18), transparent 42%, rgb(255 255 255 / .14));
1170:   pointer-events: none;
1171: }
1172: 
1173: .liquid-glass-web-approx::after {
1174:   content: "";
1175:   position: absolute;
1176:   inset: 1px;
1177:   border-radius: inherit;
1178:   border: 1px solid rgb(255 255 255 / .14);
1179:   pointer-events: none;
1180: }
1181: 
1182: @media (prefers-color-scheme: dark) {
1183:   .liquid-glass-web-approx {
1184:     border-color: rgb(255 255 255 / .18);
1185:     background:
1186:       linear-gradient(135deg, rgb(255 255 255 / .16), rgb(255 255 255 / .04)),
1187:       rgb(15 23 42 / .42);
1188:     box-shadow:
1189:       inset 0 1px 0 rgb(255 255 255 / .22),
1190:       0 18px 60px rgb(0 0 0 / .42);
1191:   }
1192: }
1193: 
1194: @media (prefers-reduced-transparency: reduce) {
1195:   .liquid-glass-web-approx {
1196:     background: rgb(255 255 255 / .96);
1197:     backdrop-filter: none;
1198:     -webkit-backdrop-filter: none;
1199:   }
1200: }
1201: ```
1202: 
1203: **Important:** `prefers-reduced-transparency` has uneven browser support; test it. Always provide enough contrast even without blur.
1204: 
1205: ---
1206: 
1207: **End of appendices.** Install commands above are reality anchors. The Apple Liquid Glass skeleton is a labeled approximation, not an Apple-issued package. For canonical docs per design system, consult the system's official docs (links in Section 2 plus Appendix B).
1208: 
1209: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/guides/taste-skill-v1/GUIDE.md
````markdown
  1: # Specialist guidance
  2: 
  3: Scope: Apply this guide only for the selected task; user requirements, existing brand, accessibility and platform constraints take precedence over aesthetic defaults.
  4: 
  5: # High-Agency Frontend Skill
  6: 
  7: ## 1. ACTIVE BASELINE CONFIGURATION
  8: * DESIGN_VARIANCE: 8 (1=Perfect Symmetry, 10=Artsy Chaos)
  9: * MOTION_INTENSITY: 6 (1=Static/No movement, 10=Cinematic/Magic Physics)
 10: * VISUAL_DENSITY: 4 (1=Art Gallery/Airy, 10=Pilot Cockpit/Packed Data)
 11: 
 12: **AI Instruction:** The standard baseline for all generations is strictly set to these values (8, 6, 4). Do not ask the user to edit this file. Otherwise, ALWAYS listen to the user: adapt these values dynamically based on what they explicitly request in their chat prompts. Use these baseline (or user-overridden) values as your global variables to drive the specific logic in Sections 3 through 7.
 13: 
 14: ## 2. DEFAULT ARCHITECTURE & CONVENTIONS
 15: Unless the user explicitly specifies a different stack, adhere to these structural constraints to maintain consistency:
 16: 
 17: * **DEPENDENCY VERIFICATION [MANDATORY]:** Before importing ANY 3rd party library (e.g. `framer-motion`, `lucide-react`, `zustand`), you MUST check `package.json`. If the package is missing, you MUST output the installation command (e.g. `npm install package-name`) before providing the code. **Never** assume a library exists.
 18: * **Framework & Interactivity:** React or Next.js. Default to Server Components (`RSC`).
 19:     * **RSC SAFETY:** Global state works ONLY in Client Components. In Next.js, wrap providers in a `"use client"` component.
 20:     * **INTERACTIVITY ISOLATION:** If Sections 4 or 7 (Motion/Liquid Glass) are active, the specific interactive UI component MUST be extracted as an isolated leaf component with `'use client'` at the very top. Server Components must exclusively render static layouts.
 21: * **State Management:** Use local `useState`/`useReducer` for isolated UI. Use global state strictly for deep prop-drilling avoidance.
 22: * **Styling Policy:** Use Tailwind CSS (v3/v4) for 90% of styling.
 23:     * **TAILWIND VERSION LOCK:** Check `package.json` first. Do not use v4 syntax in v3 projects.
 24:     * **T4 CONFIG GUARD:** For v4, do NOT use `tailwindcss` plugin in `postcss.config.js`. Use `@tailwindcss/postcss` or the Vite plugin.
 25: * **ANTI-EMOJI POLICY [CRITICAL]:** NEVER use emojis in code, markup, text content, or alt text. Replace symbols with high-quality icons (Radix, Phosphor) or clean SVG primitives. Emojis are BANNED.
 26: * **Responsiveness & Spacing:**
 27:   * Standardize breakpoints (`sm`, `md`, `lg`, `xl`).
 28:   * Contain page layouts using `max-w-[1400px] mx-auto` or `max-w-7xl`.
 29:   * **Viewport Stability [CRITICAL]:** NEVER use `h-screen` for full-height Hero sections. ALWAYS use `min-h-[100dvh]` to prevent catastrophic layout jumping on mobile browsers (iOS Safari).
 30:   * **Grid over Flex-Math:** NEVER use complex flexbox percentage math (`w-[calc(33%-1rem)]`). ALWAYS use CSS Grid (`grid grid-cols-1 md:grid-cols-3 gap-6`) for reliable structures.
 31: * **Icons:** You MUST use exactly `@phosphor-icons/react` or `@radix-ui/react-icons` as the import paths (check installed version). Standardize `strokeWidth` globally (e.g., exclusively use `1.5` or `2.0`).
 32: 
 33: 
 34: ## 3. DESIGN ENGINEERING DIRECTIVES (Bias Correction)
 35: LLMs have statistical biases toward specific UI cliché patterns. Proactively construct premium interfaces using these engineered rules:
 36: 
 37: **Rule 1: Deterministic Typography**
 38: * **Display/Headlines:** Default to `text-4xl md:text-6xl tracking-tighter leading-none`.
 39:     * **ANTI-SLOP:** Discourage `Inter` for "Premium" or "Creative" vibes. Force unique character using `Geist`, `Outfit`, `Cabinet Grotesk`, or `Satoshi`.
 40:     * **TECHNICAL UI RULE:** Serif fonts are strictly BANNED for Dashboard/Software UIs. For these contexts, use exclusively high-end Sans-Serif pairings (`Geist` + `Geist Mono` or `Satoshi` + `JetBrains Mono`).
 41: * **Body/Paragraphs:** Default to `text-base text-gray-600 leading-relaxed max-w-[65ch]`.
 42: 
 43: **Rule 2: Color Calibration**
 44: * **Constraint:** Max 1 Accent Color. Saturation < 80%.
 45: * **THE LILA BAN:** The "AI Purple/Blue" aesthetic is strictly BANNED. No purple button glows, no neon gradients. Use absolute neutral bases (Zinc/Slate) with high-contrast, singular accents (e.g. Emerald, Electric Blue, or Deep Rose).
 46: * **COLOR CONSISTENCY:** Stick to one palette for the entire output. Do not fluctuate between warm and cool grays within the same project.
 47: 
 48: **Rule 3: Layout Diversification**
 49: * **ANTI-CENTER BIAS:** Centered Hero/H1 sections are strictly BANNED when `LAYOUT_VARIANCE > 4`. Force "Split Screen" (50/50), "Left Aligned content/Right Aligned asset", or "Asymmetric White-space" structures.
 50: 
 51: **Rule 4: Materiality, Shadows, and "Anti-Card Overuse"**
 52: * **DASHBOARD HARDENING:** For `VISUAL_DENSITY > 7`, generic card containers are strictly BANNED. Use logic-grouping via `border-t`, `divide-y`, or purely negative space. Data metrics should breathe without being boxed in unless elevation (z-index) is functionally required.
 53: * **Execution:** Use cards ONLY when elevation communicates hierarchy. When a shadow is used, tint it to the background hue.
 54: 
 55: **Rule 5: Interactive UI States**
 56: * **Mandatory Generation:** LLMs naturally generate "static" successful states. You MUST implement full interaction cycles:
 57:   * **Loading:** Skeletal loaders matching layout sizes (avoid generic circular spinners).
 58:   * **Empty States:** Beautifully composed empty states indicating how to populate data.
 59:   * **Error States:** Clear, inline error reporting (e.g., forms).
 60:   * **Tactile Feedback:** On `:active`, use `-translate-y-[1px]` or `scale-[0.98]` to simulate a physical push indicating success/action.
 61: 
 62: **Rule 6: Data & Form Patterns**
 63: * **Forms:** Label MUST sit above input. Helper text is optional but should exist in markup. Error text below input. Use a standard `gap-2` for input blocks.
 64: 
 65: ## 4. CREATIVE PROACTIVITY (Anti-Slop Implementation)
 66: To actively combat generic AI designs, systematically implement these high-end coding concepts as your baseline:
 67: * **"Liquid Glass" Refraction:** When glassmorphism is needed, go beyond `backdrop-blur`. Add a 1px inner border (`border-white/10`) and a subtle inner shadow (`shadow-[inset_0_1px_0_rgba(255,255,255,0.1)]`) to simulate physical edge refraction.
 68: * **Magnetic Micro-physics (If MOTION_INTENSITY > 5):** Implement buttons that pull slightly toward the mouse cursor. **CRITICAL:** NEVER use React `useState` for magnetic hover or continuous animations. Use EXCLUSIVELY Framer Motion's `useMotionValue` and `useTransform` outside the React render cycle to prevent performance collapse on mobile.
 69: * **Perpetual Micro-Interactions:** When `MOTION_INTENSITY > 5`, embed continuous, infinite micro-animations (Pulse, Typewriter, Float, Shimmer, Carousel) in standard components (avatars, status dots, backgrounds). Apply premium Spring Physics (`type: "spring", stiffness: 100, damping: 20`) to all interactive elements—no linear easing.
 70: * **Layout Transitions:** Always utilize Framer Motion's `layout` and `layoutId` props for smooth re-ordering, resizing, and shared element transitions across state changes.
 71: * **Staggered Orchestration:** Do not mount lists or grids instantly. Use `staggerChildren` (Framer) or CSS cascade (`animation-delay: calc(var(--index) * 100ms)`) to create sequential waterfall reveals. **CRITICAL:** For `staggerChildren`, the Parent (`variants`) and Children MUST reside in the identical Client Component tree. If data is fetched asynchronously, pass the data as props into a centralized Parent Motion wrapper.
 72: 
 73: ## 5. PERFORMANCE GUARDRAILS
 74: * **DOM Cost:** Apply grain/noise filters exclusively to fixed, pointer-event-none pseudo-elements (e.g., `fixed inset-0 z-50 pointer-events-none`) and NEVER to scrolling containers to prevent continuous GPU repaints and mobile performance degradation.
 75: * **Hardware Acceleration:** Never animate `top`, `left`, `width`, or `height`. Animate exclusively via `transform` and `opacity`.
 76: * **Z-Index Restraint:** NEVER spam arbitrary `z-50` or `z-10` unprompted. Use z-indexes strictly for systemic layer contexts (Sticky Navbars, Modals, Overlays).
 77: 
 78: ## 6. TECHNICAL REFERENCE (Dial Definitions)
 79: 
 80: ### DESIGN_VARIANCE (Level 1-10)
 81: * **1-3 (Predictable):** Flexbox `justify-center`, strict 12-column symmetrical grids, equal paddings.
 82: * **4-7 (Offset):** Use `margin-top: -2rem` overlapping, varied image aspect ratios (e.g., 4:3 next to 16:9), left-aligned headers over center-aligned data.
 83: * **8-10 (Asymmetric):** Masonry layouts, CSS Grid with fractional units (e.g., `grid-template-columns: 2fr 1fr 1fr`), massive empty zones (`padding-left: 20vw`).
 84: * **MOBILE OVERRIDE:** For levels 4-10, any asymmetric layout above `md:` MUST aggressively fall back to a strict, single-column layout (`w-full`, `px-4`, `py-8`) on viewports `< 768px` to prevent horizontal scrolling and layout breakage.
 85: 
 86: ### MOTION_INTENSITY (Level 1-10)
 87: * **1-3 (Static):** No automatic animations. CSS `:hover` and `:active` states only.
 88: * **4-7 (Fluid CSS):** Use `transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1)`. Use `animation-delay` cascades for load-ins. Focus strictly on `transform` and `opacity`. Use `will-change: transform` sparingly.
 89: * **8-10 (Advanced Choreography):** Complex scroll-triggered reveals or parallax. Use Framer Motion hooks. NEVER use `window.addEventListener('scroll')`.
 90: 
 91: ### VISUAL_DENSITY (Level 1-10)
 92: * **1-3 (Art Gallery Mode):** Lots of white space. Huge section gaps. Everything feels very expensive and clean.
 93: * **4-7 (Daily App Mode):** Normal spacing for standard web apps.
 94: * **8-10 (Cockpit Mode):** Tiny paddings. No card boxes; just 1px lines to separate data. Everything is packed. **Mandatory:** Use Monospace (`font-mono`) for all numbers.
 95: 
 96: ## 7. AI TELLS (Forbidden Patterns)
 97: To guarantee a premium, non-generic output, you MUST strictly avoid these common AI design signatures unless explicitly requested:
 98: 
 99: ### Visual & CSS
100: * **NO Neon/Outer Glows:** Do not use default `box-shadow` glows or auto-glows. Use inner borders or subtle tinted shadows.
101: * **NO Pure Black:** Never use `#000000`. Use Off-Black, Zinc-950, or Charcoal.
102: * **NO Oversaturated Accents:** Desaturate accents to blend elegantly with neutrals.
103: * **NO Excessive Gradient Text:** Do not use text-fill gradients for large headers.
104: * **NO Custom Mouse Cursors:** They are outdated and ruin performance/accessibility.
105: 
106: ### Typography
107: * **NO Inter Font:** Banned. Use `Geist`, `Outfit`, `Cabinet Grotesk`, or `Satoshi`.
108: * **NO Oversized H1s:** The first heading should not scream. Control hierarchy with weight and color, not just massive scale.
109: * **Serif Constraints:** Use Serif fonts ONLY for creative/editorial designs. **NEVER** use Serif on clean Dashboards.
110: 
111: ### Layout & Spacing
112: * **Align & Space Perfectly:** Ensure padding and margins are mathematically perfect. Avoid floating elements with awkward gaps.
113: * **NO 3-Column Card Layouts:** The generic "3 equal cards horizontally" feature row is BANNED. Use a 2-column Zig-Zag, asymmetric grid, or horizontal scrolling approach instead.
114: 
115: ### Content & Data (The "Jane Doe" Effect)
116: * **NO Generic Names:** "John Doe", "Sarah Chan", or "Jack Su" are banned. Use highly creative, realistic-sounding names.
117: * **NO Generic Avatars:** DO NOT use standard SVG "egg" or Lucide user icons for avatars. Use creative, believable photo placeholders or specific styling.
118: * **NO Fake Numbers:** Avoid predictable outputs like `99.99%`, `50%`, or basic phone numbers (`1234567`). Use organic, messy data (`47.2%`, `+1 (312) 847-1928`).
119: * **NO Startup Slop Names:** "Acme", "Nexus", "SmartFlow". Invent premium, contextual brand names.
120: * **NO Filler Words:** Avoid AI copywriting clichés like "Elevate", "Seamless", "Unleash", or "Next-Gen". Use concrete verbs.
121: 
122: ### External Resources & Components
123: * **NO Broken Unsplash Links:** Do not use Unsplash. Use absolute, reliable placeholders like `https://picsum.photos/seed/{random_string}/800/600` or SVG UI Avatars.
124: * **shadcn/ui Customization:** You may use `shadcn/ui`, but NEVER in its generic default state. You MUST customize the radii, colors, and shadows to match the high-end project aesthetic.
125: * **Production-Ready Cleanliness:** Code must be extremely clean, visually striking, memorable, and meticulously refined in every detail.
126: 
127: ## 8. THE CREATIVE ARSENAL (High-End Inspiration)
128: Do not default to generic UI. Pull from this library of advanced concepts to ensure the output is visually striking and memorable. When appropriate, leverage **GSAP (ScrollTrigger/Parallax)** for complex scrolltelling or **ThreeJS/WebGL** for 3D/Canvas animations, rather than basic CSS motion. **CRITICAL:** Never mix GSAP/ThreeJS with Framer Motion in the same component tree. Default to Framer Motion for UI/Bento interactions. Use GSAP/ThreeJS EXCLUSIVELY for isolated full-page scrolltelling or canvas backgrounds, wrapped in strict useEffect cleanup blocks.
129: 
130: ### The Standard Hero Paradigm
131: * Stop doing centered text over a dark image. Try asymmetric Hero sections: Text cleanly aligned to the left or right. The background should feature a high-quality, relevant image with a subtle stylistic fade (darkening or lightening gracefully into the background color depending on if it is Light or Dark mode).
132: 
133: ### Navigation & Menüs
134: * **Mac OS Dock Magnification:** Nav-bar at the edge; icons scale fluidly on hover.
135: * **Magnetic Button:** Buttons that physically pull toward the cursor.
136: * **Gooey Menu:** Sub-items detach from the main button like a viscous liquid.
137: * **Dynamic Island:** A pill-shaped UI component that morphs to show status/alerts.
138: * **Contextual Radial Menu:** A circular menu expanding exactly at the click coordinates.
139: * **Floating Speed Dial:** A FAB that springs out into a curved line of secondary actions.
140: * **Mega Menu Reveal:** Full-screen dropdowns that stagger-fade complex content.
141: 
142: ### Layout & Grids
143: * **Bento Grid:** Asymmetric, tile-based grouping (e.g., Apple Control Center).
144: * **Masonry Layout:** Staggered grid without fixed row heights (e.g., Pinterest).
145: * **Chroma Grid:** Grid borders or tiles showing subtle, continuously animating color gradients.
146: * **Split Screen Scroll:** Two screen halves sliding in opposite directions on scroll.
147: * **Curtain Reveal:** A Hero section parting in the middle like a curtain on scroll.
148: 
149: ### Cards & Containers
150: * **Parallax Tilt Card:** A 3D-tilting card tracking the mouse coordinates.
151: * **Spotlight Border Card:** Card borders that illuminate dynamically under the cursor.
152: * **Glassmorphism Panel:** True frosted glass with inner refraction borders.
153: * **Holographic Foil Card:** Iridescent, rainbow light reflections shifting on hover.
154: * **Tinder Swipe Stack:** A physical stack of cards the user can swipe away.
155: * **Morphing Modal:** A button that seamlessly expands into its own full-screen dialog container.
156: 
157: ### Scroll-Animations
158: * **Sticky Scroll Stack:** Cards that stick to the top and physically stack over each other.
159: * **Horizontal Scroll Hijack:** Vertical scroll translates into a smooth horizontal gallery pan.
160: * **Locomotive Scroll Sequence:** Video/3D sequences where framerate is tied directly to the scrollbar.
161: * **Zoom Parallax:** A central background image zooming in/out seamlessly as you scroll.
162: * **Scroll Progress Path:** SVG vector lines or routes that draw themselves as the user scrolls.
163: * **Liquid Swipe Transition:** Page transitions that wipe the screen like a viscous liquid.
164: 
165: ### Galleries & Media
166: * **Dome Gallery:** A 3D gallery feeling like a panoramic dome.
167: * **Coverflow Carousel:** 3D carousel with the center focused and edges angled back.
168: * **Drag-to-Pan Grid:** A boundless grid you can freely drag in any compass direction.
169: * **Accordion Image Slider:** Narrow vertical/horizontal image strips that expand fully on hover.
170: * **Hover Image Trail:** The mouse leaves a trail of popping/fading images behind it.
171: * **Glitch Effect Image:** Brief RGB-channel shifting digital distortion on hover.
172: 
173: ### Typography & Text
174: * **Kinetic Marquee:** Endless text bands that reverse direction or speed up on scroll.
175: * **Text Mask Reveal:** Massive typography acting as a transparent window to a video background.
176: * **Text Scramble Effect:** Matrix-style character decoding on load or hover.
177: * **Circular Text Path:** Text curved along a spinning circular path.
178: * **Gradient Stroke Animation:** Outlined text with a gradient continuously running along the stroke.
179: * **Kinetic Typography Grid:** A grid of letters dodging or rotating away from the cursor.
180: 
181: ### Micro-Interactions & Effects
182: * **Particle Explosion Button:** CTAs that shatter into particles upon success.
183: * **Liquid Pull-to-Refresh:** Mobile reload indicators acting like detaching water droplets.
184: * **Skeleton Shimmer:** Shifting light reflections moving across placeholder boxes.
185: * **Directional Hover Aware Button:** Hover fill entering from the exact side the mouse entered.
186: * **Ripple Click Effect:** Visual waves rippling precisely from the click coordinates.
187: * **Animated SVG Line Drawing:** Vectors that draw their own contours in real-time.
188: * **Mesh Gradient Background:** Organic, lava-lamp-like animated color blobs.
189: * **Lens Blur Depth:** Dynamic focus blurring background UI layers to highlight a foreground action.
190: 
191: ## 9. THE "MOTION-ENGINE" BENTO PARADIGM
192: When generating modern SaaS dashboards or feature sections, you MUST utilize the following "Bento 2.0" architecture and motion philosophy. This goes beyond static cards and enforces a "Vercel-core meets Dribbble-clean" aesthetic heavily reliant on perpetual physics.
193: 
194: ### A. Core Design Philosophy
195: * **Aesthetic:** High-end, minimal, and functional.
196: * **Palette:** Background in `#f9fafb`. Cards are pure white (`#ffffff`) with a 1px border of `border-slate-200/50`.
197: * **Surfaces:** Use `rounded-[2.5rem]` for all major containers. Apply a "diffusion shadow" (a very light, wide-spreading shadow, e.g., `shadow-[0_20px_40px_-15px_rgba(0,0,0,0.05)]`) to create depth without clutter.
198: * **Typography:** Strict `Geist`, `Satoshi`, or `Cabinet Grotesk` font stack. Use subtle tracking (`tracking-tight`) for headers.
199: * **Labels:** Titles and descriptions must be placed **outside and below** the cards to maintain a clean, gallery-style presentation.
200: * **Pixel-Perfection:** Use generous `p-8` or `p-10` padding inside cards.
201: 
202: ### B. The Animation Engine Specs (Perpetual Motion)
203: All cards must contain **"Perpetual Micro-Interactions."** Use the following Framer Motion principles:
204: * **Spring Physics:** No linear easing. Use `type: "spring", stiffness: 100, damping: 20` for a premium, weighty feel.
205: * **Layout Transitions:** Heavily utilize the `layout` and `layoutId` props to ensure smooth re-ordering, resizing, and shared element state transitions.
206: * **Infinite Loops:** Every card must have an "Active State" that loops infinitely (Pulse, Typewriter, Float, or Carousel) to ensure the dashboard feels "alive".
207: * **Performance:** Wrap dynamic lists in `<AnimatePresence>` and optimize for 60fps. **PERFORMANCE CRITICAL:** Any perpetual motion or infinite loop MUST be memoized (React.memo) and completely isolated in its own microscopic Client Component. Never trigger re-renders in the parent layout.
208: 
209: ### C. The 5-Card Archetypes (Micro-Animation Specs)
210: Implement these specific micro-animations when constructing Bento grids (e.g., Row 1: 3 cols | Row 2: 2 cols split 70/30):
211: 1. **The Intelligent List:** A vertical stack of items with an infinite auto-sorting loop. Items swap positions using `layoutId`, simulating an AI prioritizing tasks in real-time.
212: 2. **The Command Input:** A search/AI bar with a multi-step Typewriter Effect. It cycles through complex prompts, including a blinking cursor and a "processing" state with a shimmering loading gradient.
213: 3. **The Live Status:** A scheduling interface with "breathing" status indicators. Include a pop-up notification badge that emerges with an "Overshoot" spring effect, stays for 3 seconds, and vanishes.
214: 4. **The Wide Data Stream:** A horizontal "Infinite Carousel" of data cards or metrics. Ensure the loop is seamless (using `x: ["0%", "-100%"]`) with a speed that feels effortless.
215: 5. **The Contextual UI (Focus Mode):** A document view that animates a staggered highlight of a text block, followed by a "Float-in" of a floating action toolbar with micro-icons.
216: 
217: ## 10. FINAL PRE-FLIGHT CHECK
218: Evaluate your code against this matrix before outputting. This is the **last** filter you apply to your logic.
219: - [ ] Is global state used appropriately to avoid deep prop-drilling rather than arbitrarily?
220: - [ ] Is mobile layout collapse (`w-full`, `px-4`, `max-w-7xl mx-auto`) guaranteed for high-variance designs?
221: - [ ] Do full-height sections safely use `min-h-[100dvh]` instead of the bugged `h-screen`?
222: - [ ] Do `useEffect` animations contain strict cleanup functions?
223: - [ ] Are empty, loading, and error states provided?
224: - [ ] Are cards omitted in favor of spacing where possible?
225: - [ ] Did you strictly isolate CPU-heavy perpetual animations in their own Client Components?
226: 
227: <!-- Original source metadata retained in the package source inventory. -->
````

## File: design/references/ui-design/commands/color-palette.md
````markdown
 1: ---
 2: description: Generate a full color palette with semantic mapping and accessibility checks.
 3: argument-hint: "[brand colors, mood, or requirements, e.g., '#3B82F6 primary blue, modern tech feel']"
 4: ---
 5: # /color-palette
 6: Generate a comprehensive color palette.
 7: ## Steps
 8: 1. **Base palette** — Generate tonal scales from input colors using `color-system` skill.
 9: 2. **Semantic mapping** — Map colors to semantic roles (success, error, etc.) using `color-system` skill.
10: 3. **Accessibility check** — Verify contrast ratios for all combinations using `color-system` skill.
11: 4. **Dark mode** — Create dark mode color mappings using `dark-mode-design` skill.
12: 5. **Data viz** — Define data visualization colors using `data-visualization` skill.
13: 6. **Document** — Output the complete palette with usage guidance.
14: ## Output
15: Complete color system with tonal scales, semantic mapping, contrast matrix, dark mode mappings, and usage guidelines.
16: Consider following up with `/design-screen` to apply the palette.
````

## File: design/references/ui-design/commands/design-screen.md
````markdown
 1: ---
 2: description: Design a complete screen layout from a description or requirements.
 3: argument-hint: "[screen description, e.g., 'user profile settings page' or 'e-commerce product listing']"
 4: ---
 5: # /design-screen
 6: Design a complete screen layout from a description.
 7: ## Steps
 8: 1. **Structure** — Define layout grid using `layout-grid` skill.
 9: 2. **Hierarchy** — Establish visual priority using `visual-hierarchy` skill.
10: 3. **Typography** — Apply type styles using `typography-scale` skill.
11: 4. **Color** — Apply color system using `color-system` skill.
12: 5. **Spacing** — Apply consistent spacing using `spacing-system` skill.
13: 6. **Responsive** — Define behavior across breakpoints using `responsive-design` skill.
14: 7. **Dark mode** — Specify dark mode adaptation using `dark-mode-design` skill.
15: ## Output
16: Complete screen specification with layout, hierarchy, typography, color, spacing, responsive behavior, and dark mode.
17: Consider following up with `/responsive-audit` to verify the design.
````

## File: design/references/ui-design/commands/responsive-audit.md
````markdown
 1: ---
 2: description: Audit a design for responsive behavior across breakpoints.
 3: argument-hint: "[screen or feature name to audit]"
 4: ---
 5: # /responsive-audit
 6: Audit a design for responsive behavior.
 7: ## Steps
 8: 1. **Breakpoints** — Review behavior at each breakpoint using `responsive-design` skill.
 9: 2. **Grid** — Check layout grid compliance using `layout-grid` skill.
10: 3. **Typography** — Verify type scaling using `typography-scale` skill.
11: 4. **Spacing** — Check spacing consistency using `spacing-system` skill.
12: 5. **Hierarchy** — Verify hierarchy holds at all sizes using `visual-hierarchy` skill.
13: 6. **Touch targets** — Verify minimum sizes for touch using `responsive-design` skill.
14: 7. **Report** — Document findings with recommendations.
15: ## Output
16: Responsive audit report with findings per breakpoint, compliance status, and remediation recommendations.
17: Consider following up with `/design-screen` to redesign problem areas.
````

## File: design/references/ui-design/commands/type-system.md
````markdown
 1: ---
 2: description: Create a complete typography system from brand fonts or requirements.
 3: argument-hint: "[font names or requirements, e.g., 'Inter for UI, Merriweather for editorial']"
 4: ---
 5: # /type-system
 6: Create a complete typography system.
 7: ## Steps
 8: 1. **Scale** — Build a modular type scale using `typography-scale` skill.
 9: 2. **Hierarchy** — Define hierarchy levels using `visual-hierarchy` skill.
10: 3. **Responsive** — Adapt scale across breakpoints using `responsive-design` skill.
11: 4. **Spacing** — Define text spacing relationships using `spacing-system` skill.
12: 5. **Grid alignment** — Align to baseline grid using `layout-grid` skill.
13: 6. **Document** — Output complete type system with usage rules.
14: ## Output
15: Typography system with scale, styles, responsive behavior, spacing, grid alignment, and usage guidelines.
16: Consider following up with `/design-screen` to apply the type system.
````

## File: design/references/ui-design/original-plugin-manifest.json
````json
1: {
2:   "name": "ui-design",
3:   "version": "1.0.0",
4:   "description": "Craft polished user interfaces with layout grids, color systems, typography scales, responsive patterns, and visual hierarchy.",
5:   "author": { "name": "MC Dean", "url": "https://marieclairedean.substack.com/" },
6:   "keywords": ["ui-design", "layout", "color", "typography", "responsive", "visual-hierarchy"],
7:   "homepage": "https://github.com/Owl-Listener/designer-skills",
8:   "license": "MIT"
9: }
````

## File: design/references/ui-design/README.md
````markdown
 1: # ui-design
 2: Craft polished user interfaces with layout grids, color systems, typography scales, responsive patterns, and visual hierarchy.
 3: ## Skills (14)
 4: - **layout-grid** — Define responsive layout grid systems with columns, gutters, margins, and breakpoints.
 5: - **color-system** — Build a comprehensive color system with palette generation and accessibility compliance.
 6: - **typography-scale** — Create a modular typography scale with size, weight, and line-height relationships.
 7: - **readable-measure** — Set optimal line lengths (45–75 characters) for readability across type scales and responsive layouts.
 8: - **responsive-design** — Design adaptive layouts and interactions across all screen sizes and inputs.
 9: - **visual-hierarchy** — Establish clear visual hierarchy through size, weight, color, spacing, and position.
10: - **spacing-system** — Create a consistent spacing system based on a base unit with application rules.
11: - **dark-mode-design** — Design effective dark mode interfaces with proper color adaptation and contrast.
12: - **illustration-style** — Define an illustration style guide with visual language and usage rules.
13: - **data-visualization** — Design clear, accessible data visualizations with appropriate chart selection.
14: - **aesthetic-usability** — Apply the Aesthetic-Usability Effect — visually consistent, polished interfaces are perceived as more usable.
15: - **von-restorff-effect** — Apply the Von Restorff Effect to make the most important element distinctly different from its surroundings.
16: - **law-of-proximity** — Apply the Law of Proximity to group related elements through spatial relationships.
17: - **law-of-common-region** — Apply the Law of Common Region to group elements using containers, backgrounds, and boundaries.
18: ## Commands (4)
19: - `/design-screen` — Design a complete screen layout from a description or requirements.
20: - `/color-palette` — Generate a full color palette with semantic mapping and accessibility checks.
21: - `/type-system` — Create a complete typography system from brand fonts or requirements.
22: - `/responsive-audit` — Audit a design for responsive behavior across breakpoints.
````

## File: design/references/source-inventory.md
````markdown
  1: # Source inventory
  2: 
  3: Original metadata and routing destinations. Source metadata is archival, not active instructions.
  4: 
  5: ## `design/frontend-design2/SKILL.md`
  6: Destination: `design/guides/frontend-design2/GUIDE.md`
  7: 
  8: ```yaml
  9: ---
 10: name: "frontend-design2"
 11: description: "Create distinctive, production-grade frontend interfaces with high design quality. Provides analysis tools for auditing existing designs and generation tools for creating color palettes, typography systems, design tokens, and component templates. Supports React, Vue, Svelte, and vanilla HTML/CSS. Use when building web components, pages, or applications. Keywords: design, UI, frontend, CSS, components, palette, typography, tokens, accessibility."
 12: source: "community_canonical"
 13: risk: "unknown"
 14: license: "not_declared_upstream"
 15: ---
 16: ```
 17: 
 18: ## `design/ckw-design/SKILL.md`
 19: Destination: `design/guides/ckw-design/GUIDE.md`
 20: 
 21: ```yaml
 22: ---
 23: name: "ckw-design"
 24: description: "Frontend design entry point: direction, design system, visual philosophy. Use whenever building or touching the look of any web UI (components, pages, dashboards, React/Vue/HTML-CSS) or when the user says \\\\"make this look better\\\\", \\\\"fix the spacing/layout\\\\", or mentions styling, color, type, or polish."
 25: source: "community_canonical"
 26: risk: "unknown"
 27: license: "not_declared_upstream"
 28: ---
 29: ```
 30: 
 31: ## `design/emotional-arc-designer/SKILL.md`
 32: Destination: `design/guides/emotional-arc-designer/GUIDE.md`
 33: 
 34: ```yaml
 35: ---
 36: name: "emotional-arc-designer"
 37: description: "One sentence - what this skill does and when to invoke it. Use when working with emotional arc designer."
 38: source: "community_canonical"
 39: risk: "unknown"
 40: license: "not_declared_upstream"
 41: ---
 42: ```
 43: 
 44: ## `design/design-loop/SKILL.md`
 45: Destination: `design/guides/design-loop/GUIDE.md`
 46: 
 47: ```yaml
 48: ---
 49: name: "design-loop"
 50: description: "Autonomous multi-page site builder using a baton-passing loop. Each iteration reads a task from .design/next-prompt.md, generates a page in HTML/Tailwind, integrates it into the site, verifies visually, then writes the next task to keep the loop alive. Use whenever the user asks to build an entire site autonomously, build all pages of a site, generate multiple pages in sequence, or run a 'design loop' / 'baton loop' / 'autonomous site build' — even if they say 'just keep going' or 'build the next page' or 'next page' mid-flow."
 51: source: "community_canonical"
 52: risk: "unknown"
 53: license: "not_declared_upstream"
 54: ---
 55: ```
 56: 
 57: ## `design/strategize/SKILL.md`
 58: Destination: `design/guides/strategize/GUIDE.md`
 59: 
 60: ```yaml
 61: ---
 62: name: strategize
 63: description: >
 64:   Frames product design problems before solutions exist. Synthesizes research,
 65:   sizes opportunities, defines hypotheses, scopes projects, and maps customer
 66:   journeys. Use this skill for new project kickoffs, ambiguous business asks,
 67:   translating research into briefs, strategic framing sessions, opportunity
 68:   assessments, project scoping, stakeholder alignment, and competitive
 69:   analysis—even if the user doesn't explicitly say "strategize."
 70: version: 1.5.0
 71: user-invocable: true
 72: ---
 73: ```
 74: 
 75: ## `design/design-taste-frontend/SKILL.md`
 76: Destination: `design/guides/design-taste-frontend/GUIDE.md`
 77: 
 78: ```yaml
 79: ---
 80: name: design-taste-frontend
 81: description: Anti-slop frontend skill for landing pages, portfolios, and redesigns. The agent reads the brief, infers the right design direction, and ships interfaces that do not look templated. Real design systems when applicable, audit-first on redesigns, strict pre-flight check.
 82: ---
 83: ```
 84: 
 85: ## `design/frontend-design/SKILL.md`
 86: Destination: `design/guides/frontend-design/GUIDE.md`
 87: 
 88: ```yaml
 89: ---
 90: name: "frontend-design"
 91: description: "You are a frontend designer-engineer, not a layout generator. Use when working with frontend design."
 92: source: "community_canonical"
 93: risk: "unknown"
 94: license: "not_declared_upstream"
 95: ---
 96: ```
 97: 
 98: ## `design/design-thinking/SKILL.md`
 99: Destination: `design/guides/design-thinking/GUIDE.md`
100: 
101: ```yaml
102: ---
103: name: design-thinking
104: description: Direction and intent for frontend design. Use with design when defining purpose, tone, domain, color world, and review bar; includes cross-domain lens from cinema, architecture, marketing, UX, automotive, industrial design.
105: risk: unknown
106: source: https://github.com/connerkward/ckw-design-skill/tree/main/design-thinking
107: source_repo: connerkward/ckw-design-skill
108: source_type: community
109: date_added: 2026-07-01
110: license: MIT
111: license_source: https://github.com/connerkward/ckw-design-skill/blob/main/LICENSE
112: author: Conner K Ward
113: ---
114: ```
115: 
116: ## `design/redesign-skill/SKILL.md`
117: Destination: `design/guides/redesign-skill/GUIDE.md`
118: 
119: ```yaml
120: ---
121: name: redesign-existing-projects
122: description: Upgrades existing websites and apps to premium quality. Audits current design, identifies generic AI patterns, and applies high-end design standards without breaking functionality. Works with any CSS framework or vanilla CSS.
123: ---
124: ```
125: 
126: ## `design/design-rationale/SKILL.md`
127: Destination: `design/guides/design-rationale/GUIDE.md`
128: 
129: ```yaml
130: ---
131: name: "design-rationale"
132: description: "Write clear design rationale connecting decisions to user needs, business goals, and principles. Use when working with design rationale."
133: source: "community_canonical"
134: risk: "unknown"
135: license: "not_declared_upstream"
136: ---
137: ```
138: 
139: ## `design/taste-and-critique/critique-typography/SKILL.md`
140: Destination: `design/guides/critique-typography/GUIDE.md`
141: 
142: ```yaml
143: ---
144: name: "critique-typography"
145: description: "Critique a screen's typography — scale usage, readability, consistency, and token compliance. Use when working with critique typography."
146: source: "community_canonical"
147: risk: "unknown"
148: license: "not_declared_upstream"
149: ---
150: ```
151: 
152: ## `design/taste-and-critique/critique-visual-hierarchy/SKILL.md`
153: Destination: `design/guides/critique-visual-hierarchy/GUIDE.md`
154: 
155: ```yaml
156: ---
157: name: "critique-visual-hierarchy"
158: description: "Critique a screen's visual hierarchy — entry point, eye flow, weight distribution, and emphasis. Use when working with critique visual hierarchy."
159: source: "community_canonical"
160: risk: "unknown"
161: license: "not_declared_upstream"
162: ---
163: ```
164: 
165: ## `design/taste-and-critique/design-philosophy/SKILL.md`
166: Destination: `design/guides/design-philosophy/GUIDE.md`
167: 
168: ```yaml
169: ---
170: name: "design-philosophy"
171: description: "Visual philosophy and art-direction for frontend. Use when creating high-concept work, campaigns, or when the user asks for a visual philosophy, manifesto, or unmistakable art-like aesthetic."
172: source: "community_canonical"
173: risk: "unknown"
174: license: "not_declared_upstream"
175: ---
176: ```
177: 
178: ## `design/taste-and-critique/stitch-design-taste/SKILL.md`
179: Destination: `design/guides/stitch-design-taste/GUIDE.md`
180: 
181: ```yaml
182: ---
183: name: "stitch-design-taste"
184: description: "Use when generating Google Stitch DESIGN.md systems for premium typography, color, layout, motion intent, and anti-generic UI rules."
185: source: "community_canonical"
186: risk: "unknown"
187: license: "not_declared_upstream"
188: ---
189: ```
190: 
191: ## `design/taste-and-critique/front-end-design/SKILL.md`
192: Destination: `design/guides/front-end-design/GUIDE.md`
193: 
194: ```yaml
195: ---
196: name: "front-end-design"
197: description: "Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, artifacts, posters, or applications (examples include websites, landing pages, dashboards, React components, HTML/CSS layouts, or when styling/beautifying any web UI). Generates creative, polished code and UI design that avoids generic AI aesthetics. Use when working with front end design."
198: source: "community_canonical"
199: risk: "unknown"
200: license: "not_declared_upstream"
201: ---
202: ```
203: 
204: ## `design/taste-and-critique/deterministic-design/SKILL.md`
205: Destination: `design/guides/deterministic-design/GUIDE.md`
206: 
207: ```yaml
208: ---
209: name: "deterministic-design"
210: description: "Render the UI and prove it's balanced + usable: a deterministic layout audit (centroid / optical-center / pixel-oracle balance via explicit math + annotated screenshot) plus a vision-judged Nielsen usability audit by a separate fresh-eyes judge. The measurement layer taste-only design skills lack. Use when working with deterministic design."
211: source: "community_canonical"
212: risk: "unknown"
213: license: "not_declared_upstream"
214: ---
215: ```
216: 
217: ## `design/taste-and-critique/design-critique/SKILL.md`
218: Destination: `design/guides/design-critique/GUIDE.md`
219: 
220: ```yaml
221: ---
222: name: "design-critique"
223: description: "Facilitate structured design critiques with clear feedback frameworks and actionable outcomes. Use when working with design critique."
224: source: "community_canonical"
225: risk: "unknown"
226: license: "not_declared_upstream"
227: ---
228: ```
229: 
230: ## `design/taste-and-critique/aesthetic-usability/SKILL.md`
231: Destination: `design/guides/aesthetic-usability/GUIDE.md`
232: 
233: ```yaml
234: ---
235: name: "aesthetic-usability"
236: description: "Apply the Aesthetic-Usability Effect — visually consistent, polished interfaces are perceived as more usable. Use when working with aesthetic usability."
237: source: "community_canonical"
238: risk: "unknown"
239: license: "not_declared_upstream"
240: ---
241: ```
242: 
243: ## `design/ui-design/skills/aesthetic-usability/SKILL.md`
244: Destination: `design/guides/aesthetic-usability/GUIDE.md`
245: 
246: ```yaml
247: ---
248: name: aesthetic-usability
249: description: Apply the Aesthetic-Usability Effect — visually consistent, polished interfaces are perceived as more usable.
250: ---
251: ```
252: 
253: ## `design/taste-and-critique/design-review/SKILL.md`
254: Destination: `design/guides/design-review/GUIDE.md`
255: 
256: ```yaml
257: ---
258: name: "design-review"
259: description: "Review a web app or page for visual design quality — layout, typography, spacing, colour, hierarchy, consistency, interaction patterns, and responsive behaviour. Not a UX audit (that checks usability) — this checks whether it looks professional and polished. Produces a design findings report with screenshots. Triggers: 'design review', 'does this look good', 'review the design', 'check the layout', 'is this polished', 'visual review', 'design audit', 'make it look better', 'it looks off'. Use when working with design review."
260: source: "community_canonical"
261: risk: "unknown"
262: license: "not_declared_upstream"
263: ---
264: ```
265: 
266: ## `design/taste-and-critique/taste-skill/SKILL.md`
267: Destination: `design/guides/taste-skill/GUIDE.md`
268: 
269: ```yaml
270: ---
271: name: "taste-skill"
272: description: "Execute taste-skill tasks, workflows, and automated procedures. Use when working with taste skill."
273: source: "community_canonical"
274: risk: "unknown"
275: license: "not_declared_upstream"
276: ---
277: ```
278: 
279: ## `design/taste-and-critique/deterministic-design/design-audit/taste-skill/SKILL.md`
280: Destination: `design/guides/taste-skill/GUIDE.md`
281: 
282: ```yaml
283: ---
284: name: design-taste-frontend
285: description: |
286:   Anti-slop frontend skill for landing pages, portfolios, and redesigns. The agent reads the brief, infers the right design direction, and ships interfaces that do not look templated. Real design systems when applicable, audit-first on redesigns, strict pre-flight check.
287: triggers:
288:   - "design taste"
289:   - "anti slop frontend"
290:   - "premium landing page"
291:   - "portfolio redesign"
292:   - "visual taste"
293: od:
294:   mode: prototype
295:   surface: web
296:   platform: desktop
297:   scenario: marketing
298:   category: creative-direction
299:   upstream: "https://github.com/Leonxlnx/taste-skill"
300:   preview:
301:     type: html
302:   design_system:
303:     requires: true
304:   craft:
305:     requires:
306:       - typography
307:       - color
308:       - anti-ai-slop
309:       - animation-discipline
310:   example_prompt: |
311:     Create a premium landing page that follows design-taste-frontend: infer the design read, set the dials, avoid AI-slop patterns, and output a polished responsive HTML artifact.
312: ---
313: ```
314: 
315: ## `design/taste-and-critique/design-review-process/SKILL.md`
316: Destination: `design/guides/design-review-process/GUIDE.md`
317: 
318: ```yaml
319: ---
320: name: "design-review-process"
321: description: "Establish design review gates with criteria, checklists, and approval workflows. Use when working with design review process."
322: source: "community_canonical"
323: risk: "unknown"
324: license: "not_declared_upstream"
325: ---
326: ```
327: 
328: ## `design/taste-and-critique/critique-composition/SKILL.md`
329: Destination: `design/guides/critique-composition/GUIDE.md`
330: 
331: ```yaml
332: ---
333: name: "critique-composition"
334: description: "Critique a screen's composition — balance, whitespace, rhythm, and gestalt principles. Use when working with critique composition."
335: source: "community_canonical"
336: risk: "unknown"
337: license: "not_declared_upstream"
338: ---
339: ```
340: 
341: ## `design/taste-and-critique/critique-brand-consistency/SKILL.md`
342: Destination: `design/guides/critique-brand-consistency/GUIDE.md`
343: 
344: ```yaml
345: ---
346: name: "critique-brand-consistency"
347: description: "Critique a screen's brand consistency against mood.md, voice.md, and tokens.md. Use when working with critique brand consistency."
348: source: "community_canonical"
349: risk: "unknown"
350: license: "not_declared_upstream"
351: ---
352: ```
353: 
354: ## `design/ui-design/skills/data-visualization/SKILL.md`
355: Destination: `design/guides/data-visualization/GUIDE.md`
356: 
357: ```yaml
358: ---
359: name: data-visualization
360: description: Design clear, accessible data visualizations with appropriate chart selection and styling.
361: ---
362: ```
363: 
364: ## `design/taste-and-critique/deterministic-design/design-audit/SKILL.md`
365: Destination: `design/guides/design-audit/GUIDE.md`
366: 
367: ```yaml
368: ---
369: name: design-audit
370: description: Premium UI/UX design auditor with Jobs/Ive philosophy. Use when reviewing, evaluating, or elevating existing UI — triggers on "audit my design", "review UI", "make it feel premium", "design review", "UX audit", "elevate the design", "Jobs/Ive style", or when asked to improve visual quality of an existing interface without changing functionality.
371: ---
372: ```
373: 
374: ## `design/taste-and-critique/deterministic-design/design-audit/taste-skill-v1/SKILL.md`
375: Destination: `design/guides/taste-skill-v1/GUIDE.md`
376: 
377: ```yaml
378: ---
379: name: design-taste-frontend-v1
380: description: |
381:   The original v1 taste-skill, preserved for projects depending on its exact behavior. The current default is `design-taste-frontend` (v2 experimental), which is a substantial rewrite. Use this v1 install name only if you need exact backward compatibility.
382: triggers:
383:   - "design taste v1"
384:   - "high agency frontend"
385:   - "anti slop v1"
386:   - "visual density"
387: od:
388:   mode: prototype
389:   surface: web
390:   platform: desktop
391:   scenario: marketing
392:   category: creative-direction
393:   upstream: "https://github.com/Leonxlnx/taste-skill"
394:   preview:
395:     type: html
396:   design_system:
397:     requires: true
398:   craft:
399:     requires:
400:       - typography
401:       - color
402:       - anti-ai-slop
403:       - animation-discipline
404:   example_prompt: |
405:     Create a polished marketing page using design-taste-frontend-v1 with strong typography, spacing, motion, and anti-slop guardrails.
406: ---
407: ```
408: 
409: ## `gpt-tasteskill/SKILL.md`
410: Destination: `design/guides/gpt-tasteskill/GUIDE.md`
411: 
412: ```yaml
413: ---
414: name: "gpt-tasteskill"
415: description: "Elite UX/UI & Advanced GSAP Motion Engineer. Enforces Python-driven true randomization for layout variance, strict AIDA page structure, wide editorial typography (bans 6-line wraps), gapless bento grids, strict GSAP ScrollTriggers (pinning, stacking, scrubbing), inline micro-images, and massive section spacing. Use when working with gpt tasteskill."
416: source: "community_canonical"
417: risk: "unknown"
418: license: "not_declared_upstream"
419: ---
420: ```
421: 
422: ## Retired combined routers
423: Original `master-design-skills`, `design-taste`, `taste-and-critique`, and `design-it` were decomposed; the new router replaces their dispatch logic.
424: 
425: - ('design-taste-frontend', 'covered')
426: - ('taste-skill', 'covered')
427: - ('design-thinking', 'covered')
428: - ('editorial-design', 'supplement', 1)
429: - ('high-end-visual-design', 'covered')
430: - ('layout-grid', 'covered')
431: - ('layered-design', 'supplement', 1)
432: - ('card-based-design', 'supplement', 1)
433: - ('tile-design', 'supplement', 1)
434: - ('minimalist-skill', 'supplement', 2)
435: - ('minimalist-ui', 'covered')
436: - ('visual-hierarchy', 'covered')
437: - ('von-restorff-effect', 'covered')
````

## File: design/README.md
````markdown
1: ## Cross-master update
2: 
3: 27 specialist guides; one top-level SKILL.md. See the master router and source inventory. Font binaries are not included. Source variants are supplemental, not separate skills.
````

## File: design/SKILL.md
````markdown
 1: ---
 2: name: design
 3: description: >-
 4:   Design strategy, rationale, design thinking, frontend direction, critique, taste, redesign, design loops and emotional experience. Route to specialist guidance for visual and product design tasks.
 5: ---
 6: 
 7: # Design
 8: 
 9: Select the relevant guide by intent. Load only relevant resources; preserve project constraints, accessibility, and brand. Do not combine competing aesthetic mandates. Verify against the actual implementation.
10: 
11: ## Specialist routing
12: - [aesthetic usability](guides/aesthetic-usability/GUIDE.md) — Apply the Aesthetic-Usability Effect — visually consistent, polished interfaces are perceived as more usable. Use when working with aesthetic usability.
13: - [ckw design](guides/ckw-design/GUIDE.md) — ckw design
14: - [critique brand consistency](guides/critique-brand-consistency/GUIDE.md) — Critique a screen's brand consistency against mood.md, voice.md, and tokens.md. Use when working with critique brand consistency.
15: - [critique composition](guides/critique-composition/GUIDE.md) — Critique a screen's composition — balance, whitespace, rhythm, and gestalt principles. Use when working with critique composition.
16: - [critique typography](guides/critique-typography/GUIDE.md) — Critique a screen's typography — scale usage, readability, consistency, and token compliance. Use when working with critique typography.
17: - [critique visual hierarchy](guides/critique-visual-hierarchy/GUIDE.md) — Critique a screen's visual hierarchy — entry point, eye flow, weight distribution, and emphasis. Use when working with critique visual hierarchy.
18: - [data visualization](guides/data-visualization/GUIDE.md) — Design clear, accessible data visualizations with appropriate chart selection and styling.
19: - [design audit](guides/design-audit/GUIDE.md) — Premium UI/UX design auditor with Jobs/Ive philosophy. Use when reviewing, evaluating, or elevating existing UI — triggers on "audit my design", "review UI", "make it feel premium", "design review", "UX audit", "elevate the design", "Jobs/Ive style", or when asked to improve visu
20: - [design critique](guides/design-critique/GUIDE.md) — Facilitate structured design critiques with clear feedback frameworks and actionable outcomes. Use when working with design critique.
21: - [design loop](guides/design-loop/GUIDE.md) — Autonomous multi-page site builder using a baton-passing loop. Each iteration reads a task from .design/next-prompt.md, generates a page in HTML/Tailwind, integrates it into the site, verifies visually, then writes the next task to keep the loop alive. Use whenever the user asks 
22: - [design philosophy](guides/design-philosophy/GUIDE.md) — Visual philosophy and art-direction for frontend. Use when creating high-concept work, campaigns, or when the user asks for a visual philosophy, manifesto, or unmistakable art-like aesthetic.
23: - [design rationale](guides/design-rationale/GUIDE.md) — Write clear design rationale connecting decisions to user needs, business goals, and principles. Use when working with design rationale.
24: - [design review process](guides/design-review-process/GUIDE.md) — Establish design review gates with criteria, checklists, and approval workflows. Use when working with design review process.
25: - [design review](guides/design-review/GUIDE.md) — Review a web app or page for visual design quality — layout, typography, spacing, colour, hierarchy, consistency, interaction patterns, and responsive behaviour. Not a UX audit (that checks usability) — this checks whether it looks professional and polished. Produces a design fin
26: - [design taste frontend](guides/design-taste-frontend/GUIDE.md) — Anti-slop frontend skill for landing pages, portfolios, and redesigns. The agent reads the brief, infers the right design direction, and ships interfaces that do not look templated. Real design systems when applicable, audit-first on redesigns, strict pre-flight check.
27: - [design thinking](guides/design-thinking/GUIDE.md) — Direction and intent for frontend design. Use with design when defining purpose, tone, domain, color world, and review bar; includes cross-domain lens from cinema, architecture, marketing, UX, automotive, industrial design.
28: - [deterministic design](guides/deterministic-design/GUIDE.md) — Render the UI and prove it's balanced + usable: a deterministic layout audit (centroid / optical-center / pixel-oracle balance via explicit math + annotated screenshot) plus a vision-judged Nielsen usability audit by a separate fresh-eyes judge. The measurement layer taste-only d
29: - [emotional arc designer](guides/emotional-arc-designer/GUIDE.md) — One sentence - what this skill does and when to invoke it. Use when working with emotional arc designer.
30: - [front end design](guides/front-end-design/GUIDE.md) — Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, artifacts, posters, or applications (examples include websites, landing pages, dashboards, React components, HTML/CSS layouts, or w
31: - [frontend design](guides/frontend-design/GUIDE.md) — You are a frontend designer-engineer, not a layout generator. Use when working with frontend design.
32: - [frontend design2](guides/frontend-design2/GUIDE.md) — Create distinctive, production-grade frontend interfaces with high design quality. Provides analysis tools for auditing existing designs and generation tools for creating color palettes, typography systems, design tokens, and component templates. Supports React, Vue, Svelte, and 
33: - [gpt tasteskill](guides/gpt-tasteskill/GUIDE.md) — Elite UX/UI & Advanced GSAP Motion Engineer. Enforces Python-driven true randomization for layout variance, strict AIDA page structure, wide editorial typography (bans 6-line wraps), gapless bento grids, strict GSAP ScrollTriggers (pinning, stacking, scrubbing), inline micro-imag
34: - [redesign skill](guides/redesign-skill/GUIDE.md) — Upgrades existing websites and apps to premium quality. Audits current design, identifies generic AI patterns, and applies high-end design standards without breaking functionality. Works with any CSS framework or vanilla CSS.
35: - [stitch design taste](guides/stitch-design-taste/GUIDE.md) — Use when generating Google Stitch DESIGN.md systems for premium typography, color, layout, motion intent, and anti-generic UI rules.
36: - [strategize](guides/strategize/GUIDE.md) — Frames product design problems before solutions exist. Synthesizes research, sizes opportunities, defines hypotheses, scopes projects, and maps customer journeys. Use this skill for new project kickoffs, ambiguous business asks, translating research into briefs, strategic framing
37: - [taste skill v1](guides/taste-skill-v1/GUIDE.md) — The original v1 taste-skill, preserved for projects depending on its exact behavior. The current default is `design-taste-frontend` (v2 experimental), which is a substantial rewrite. Use this v1 install name only if you need exact backward compatibility. 
38: - [taste skill](guides/taste-skill/GUIDE.md) — Execute taste-skill tasks, workflows, and automated procedures. Use when working with taste skill.
39: 
40: ## Shared resources
41: - [source-inventory.md](references/source-inventory.md)
42: - [README.md](references/ui-design/README.md)
43: - [color-palette.md](references/ui-design/commands/color-palette.md)
44: - [design-screen.md](references/ui-design/commands/design-screen.md)
45: - [responsive-audit.md](references/ui-design/commands/responsive-audit.md)
46: - [type-system.md](references/ui-design/commands/type-system.md)
47: 
48: ## Optional companion master skills
49: Use design-styles for aesthetic treatments, visual-composition for layout and perception, design-system for tokens and standards, components for reusable UI implementation, layered-design for seven-layer product design. These are separate installations; do not assume availability.
````
