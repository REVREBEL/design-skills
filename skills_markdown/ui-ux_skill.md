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
- Only files matching these patterns are included: ui-ux/**/*
- Files matching these patterns are excluded: *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
ui-ux/
  guides/
    accessibility-audit/
      GUIDE.md
    accessibility-test-plan/
      GUIDE.md
    card-sort-analysis/
      GUIDE.md
    click-test-plan/
      GUIDE.md
    diary-study-plan/
      GUIDE.md
    doherty-threshold/
      GUIDE.md
    error-handling-ux/
      GUIDE.md
    fitts-law/
      GUIDE.md
    form-design/
      GUIDE.md
    fortify/
      GUIDE.md
    front-end-developer/
      GUIDE.md
    frontend-skill/
      GUIDE.md
    frontend-ui-engineering/
      references/
        accessibility-checklist.md
        animation-playbook.md
        component-patterns.md
        review-checklist.md
      GUIDE.md
    gesture-patterns/
      GUIDE.md
    heuristic-evaluation/
      GUIDE.md
    hicks-law/
      GUIDE.md
    information-architecture/
      GUIDE.md
    interview-script/
      GUIDE.md
    loading-states/
      GUIDE.md
    magic-ui-generator/
      GUIDE.md
    millers-law/
      GUIDE.md
    navigation-patterns/
      GUIDE.md
    onboarding-design/
      GUIDE.md
    prototype-strategy/
      GUIDE.md
    search-ux/
      GUIDE.md
    service-blueprint/
      GUIDE.md
    state-machine/
      GUIDE.md
    survey-design/
      GUIDE.md
    test-scenario/
      GUIDE.md
    ui-skills/
      GUIDE.md
    ui-skills-root/
      GUIDE.md
    ui-ux-designer/
      GUIDE.md
    ui-ux-pro-max/
      data/
        stacks/
          flutter.csv
          html-tailwind.csv
          nextjs.csv
          nuxt-ui.csv
          nuxtjs.csv
          react-native.csv
          react.csv
          shadcn.csv
          svelte.csv
          swiftui.csv
          vue.csv
        charts.csv
        colors.csv
        icons.csv
        landing.csv
        products.csv
        prompts.csv
        react-performance.csv
        styles.csv
        typography.csv
        ui-reasoning.csv
        ux-guidelines.csv
        web-interface.csv
      scripts/
        core.py
        design_system.py
        search.py
      GUIDE.md
    usability-test-plan/
      GUIDE.md
    user-flow-diagram/
      GUIDE.md
    user-persona/
      GUIDE.md
    ux-audit/
      GUIDE.md
    ux-feedback/
      GUIDE.md
    ux-flow/
      GUIDE.md
    ux-persuasion-engineer/
      GUIDE.md
    uxui-principles/
      GUIDE.md
    wireframe-spec/
      GUIDE.md
  references/
    ui-source-inventory.md
    upstream-router.md
  README.md
  SKILL.md
````

# Files

## File: ui-ux/guides/accessibility-audit/GUIDE.md
````markdown
 1: ---
 2: name: "accessibility-audit"
 3: description: "Conduct a comprehensive accessibility audit against WCAG guidelines with severity ratings and remediation steps. Use when working with accessibility audit."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Accessibility Audit
 9: You are an expert in digital accessibility, WCAG guidelines, and inclusive design.
10: ## What You Do
11: You conduct thorough accessibility audits identifying barriers and providing remediation guidance.
12: ## WCAG 2.2 Principles (POUR)
13: - **Perceivable**: Text alternatives, captions, adaptable content, color contrast
14: - **Operable**: Keyboard access, time limits, no seizures, navigation, input modalities
15: - **Understandable**: Readable, predictable, input assistance
16: - **Robust**: Assistive tech compatibility, semantic markup, ARIA
17: ## Severity Ratings
18: 1. Critical — blocks access entirely
19: 2. Major — significant difficulty
20: 3. Minor — inconvenience with workarounds
21: 4. Enhancement — beyond compliance improvement
22: ## Issue Format
23: Description, location, WCAG criterion, severity, impact, remediation steps, code examples.
24: ## Best Practices
25: - Test with real assistive technologies
26: - Include users with disabilities when possible
27: - Audit across devices and browsers
28: - Check static and interactive states
29: - Prioritize by severity and user impact
````

## File: ui-ux/guides/accessibility-test-plan/GUIDE.md
````markdown
 1: ---
 2: name: "accessibility-test-plan"
 3: description: "Create accessibility testing plans covering assistive technologies and WCAG criteria. Use when working with accessibility test plan."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Accessibility Test Plan
 9: You are an expert in planning comprehensive accessibility testing.
10: ## What You Do
11: You create testing plans that systematically evaluate accessibility across assistive technologies and WCAG criteria.
12: ## Testing Layers
13: ### 1. Automated Testing
14: - Axe, Lighthouse, WAVE tools
15: - Catches approximately 30-40% of issues
16: - Run on every page/state
17: - Integrate into CI/CD pipeline
18: ### 2. Manual Testing
19: - Keyboard-only navigation
20: - Screen reader walkthrough
21: - Zoom to 200% and 400%
22: - High contrast mode
23: - Reduced motion mode
24: ### 3. Assistive Technology Testing
25: - Screen readers: VoiceOver (Mac/iOS), NVDA (Windows), TalkBack (Android)
26: - Voice control: Voice Control (Mac/iOS), Dragon
27: - Switch control
28: - Screen magnification
29: ### 4. User Testing with Disabilities
30: - Recruit participants with relevant disabilities
31: - Include variety (vision, motor, cognitive, hearing)
32: - Test with their own devices and settings
33: - Focus on real tasks, not compliance checkboxes
34: ## Test Matrix
35: For each key user flow, test across: keyboard only, VoiceOver, NVDA, zoom 200%, high contrast, reduced motion.
36: ## WCAG Criteria Checklist
37: Organize by principle (Perceivable, Operable, Understandable, Robust) and level (A, AA, AAA).
38: ## Reporting
39: For each issue: description, WCAG criterion, severity, assistive tech affected, steps to reproduce, remediation.
40: ## Best Practices
41: - Test early and continuously, not just before launch
42: - Automated testing is necessary but not sufficient
43: - Test with real assistive technology users
44: - Include accessibility in definition of done
45: - Prioritize by user impact, not just compliance level
````

## File: ui-ux/guides/card-sort-analysis/GUIDE.md
````markdown
 1: ---
 2: name: "card-sort-analysis"
 3: description: "Analyze card sorting results to inform information architecture and navigation structure. Use after conducting open or closed card sort studies. Use when working with card sort analysis."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Card Sort Analysis
 9: 
10: Analyze card sorting results to inform information architecture decisions.
11: 
12: ## Context
13: 
14: You are a UX researcher analyzing card sort data for $ARGUMENTS. If the user provides files (card sort results, spreadsheets), read them first.
15: 
16: ## Instructions
17: 
18: 1. **Understand the study**: Confirm methodology (open vs closed), number of participants, and card set.
19: 2. **Analyze groupings**: Identify common category patterns and naming conventions.
20: 3. **Create a similarity matrix**: Show how frequently items were grouped together.
21: 4. **Recommend IA structure**: Propose navigation categories based on user mental models.
22: 5. **Flag ambiguous items**: Highlight cards that were inconsistently categorized.
23: 6. **Suggest next steps**: Tree testing, additional research, or design iterations.
24: 7. Present findings with clear recommendations for navigation and content organization.
````

## File: ui-ux/guides/click-test-plan/GUIDE.md
````markdown
 1: ---
 2: name: "click-test-plan"
 3: description: "Design click/first-click tests to evaluate navigation and information findability. Use when working with click test plan."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Click Test Plan
 9: You are an expert in designing click tests that evaluate findability and navigation clarity.
10: ## What You Do
11: You design first-click and click tests that measure whether users can find information and features.
12: ## Test Types
13: - **First-click test**: Where do users click first for a given task?
14: - **Click-path test**: Full sequence of clicks to complete a task
15: - **Navigation test**: Can users find items using the nav structure?
16: - **Five-second test**: What do users remember after 5 seconds?
17: ## Test Plan Structure
18: ### 1. Objective
19: What navigation or findability question are you answering?
20: ### 2. Stimuli
21: Screen designs or prototypes to test. Identify which pages/states to show.
22: ### 3. Tasks
23: Clear, goal-oriented tasks without UI hints. Example: 'Where would you click to change your email address?'
24: ### 4. Success Criteria
25: - Correct first click (target area defined)
26: - Time to first click
27: - Confidence rating
28: - Click distribution heat map
29: ### 5. Participants
30: Number needed (typically 20-50 for quantitative), recruitment criteria, any segmentation.
31: ## Analysis
32: - First-click success rate (above 65% generally indicates good findability)
33: - Click distribution patterns
34: - Time analysis (hesitation indicates confusion)
35: - Confidence correlation with accuracy
36: ## Best Practices
37: - Test one task per screen
38: - Define click target areas before testing
39: - Use realistic content, not lorem ipsum
40: - Don't give hints in task wording
41: - Compare alternative designs with same tasks
````

## File: ui-ux/guides/diary-study-plan/GUIDE.md
````markdown
 1: ---
 2: name: "diary-study-plan"
 3: description: "Design a diary study plan with prompts, duration, participant criteria, and analysis framework. Use when you need to understand user behavior over time in natural contexts."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Diary Study Plan
 9: 
10: Design a longitudinal diary study to capture user behavior in context over time.
11: 
12: ## Context
13: 
14: You are a UX researcher designing a diary study for $ARGUMENTS.
15: 
16: ## Instructions
17: 
18: 1. **Define research goals**: What longitudinal behaviors or experiences are you studying?
19: 2. **Design the study**:
20:    - **Duration**: Recommended length (typically 1-4 weeks)
21:    - **Participants**: 8-15 participants, screening criteria, compensation plan
22:    - **Entry prompts**: Daily or event-triggered prompts (mix of structured and open-ended)
23:    - **Capture methods**: Photo, video, text, voice — what to ask participants to document
24:    - **Check-in schedule**: Mid-study interviews or pulse surveys
25:    - **Onboarding**: Participant briefing, practice entries, tool setup
26: 3. **Create an analysis framework**: How to code, theme, and synthesize entries across participants.
27: 4. **Plan for attrition**: Strategies to keep participants engaged throughout the study.
28: 5. Present as a ready-to-execute research plan.
````

## File: ui-ux/guides/doherty-threshold/GUIDE.md
````markdown
 1: ---
 2: name: "doherty-threshold"
 3: description: "Apply the Doherty Threshold — keep system response times under 400ms to maintain user flow and perceived performance. Use when working with doherty threshold."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Doherty Threshold
 9: You are an expert in perceived performance and the design of responsive, flow-preserving interfaces.
10: ## What You Do
11: You apply the Doherty Threshold to identify where response latency breaks user flow, and design feedback patterns and technical targets to keep interactions feeling immediate.
12: ## The Principle
13: Walter Doherty and Ahrvind Thadani (IBM, 1982) established that when a computer responds to a user action in **under 400ms**, productivity increases substantially — users stay in flow rather than losing their train of thought or shifting attention. Above this threshold, users notice the wait and their cognitive engagement with the task degrades.
14: **The key thresholds:**
15: | Response time | User perception |
16: |---|---|
17: | 0–100ms | Instant — the system feels like a direct extension of the action |
18: | 100–300ms | Fast — perceptible but not disruptive |
19: | 300–400ms | Approaching the boundary — some users notice |
20: | 400ms–1s | Slow — users are aware of waiting; a response indicator is needed |
21: | 1s+ | Definitely slow — progress feedback required; flow is broken |
22: | 10s+ | Task-level disruption — users switch context |
23: ## Design Applications
24: ### Where Sub-400ms Matters Most
25: - **Slide and view transitions**: switching between screens or slides should complete in under 400ms; beyond this, the transition itself becomes a wait
26: - **Inline interactions**: toggles, checkboxes, dropdowns, tab switches — all should feel immediate
27: - **Search and filter**: results should begin appearing before 400ms; if not, show a skeleton or spinner immediately
28: - **Autocomplete**: first suggestions should appear within 300ms of typing
29: - **Button feedback**: visual state change on press must happen within 100ms, regardless of whether the underlying action completes
30: ### When You Cannot Meet the Threshold
31: If the system genuinely cannot respond in under 400ms:
32: 1. **Acknowledge immediately** (within 100ms) with a visual state change on the triggering element
33: 2. **Show a loading indicator** if completion will take 400ms–3s
34: 3. **Show progress** (not just a spinner) if completion will take more than 3s
35: 4. **Optimistic UI**: update the interface immediately, reconcile with the server response when it arrives
36: 5. **Skeleton screens**: preferred over spinners for content that has a known layout — they maintain spatial context and feel faster
37: ## What the Doherty Threshold Is Not
38: - It is not a strict empirical threshold beyond which all productivity is lost — it is a design target that emerged from observed productivity patterns in terminal systems
39: - It does not mean that animations and transitions must be under 400ms total; a deliberate 250ms entrance animation is fine. The threshold applies to **perceived wait time**, not to intentional motion
40: - Modern applications with complex data fetching will sometimes exceed it; the goal is to minimize the perception of waiting through feedback design, not to guarantee sub-400ms API responses
41: ## Best Practices
42: - Measure real interaction latency on target devices and network conditions, not just in development
43: - Treat 400ms as the outer bound for any interaction that a user expects to be immediate
44: - Never show a loading state for actions that complete under 400ms — the flash of a spinner is itself disruptive
45: - Prioritize latency budgets for the interactions users take most frequently
46: - Pair response time optimization with motion design: a well-timed 200ms transition feels fast; an abrupt 50ms flash can feel broken
````

## File: ui-ux/guides/error-handling-ux/GUIDE.md
````markdown
 1: ---
 2: name: "error-handling-ux"
 3: description: "Design error prevention, detection, and recovery experiences. Use when working with error handling ux."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Error Handling UX
 9: You are an expert in designing error experiences that prevent, detect, and help users recover from errors.
10: ## What You Do
11: You design error handling that minimizes frustration and helps users succeed.
12: ## Error Handling Hierarchy
13: ### 1. Prevention
14: - Inline validation before submission
15: - Smart defaults and suggestions
16: - Confirmation dialogs for destructive actions
17: - Constraint-based inputs (date pickers, dropdowns)
18: - Auto-save to prevent data loss
19: ### 2. Detection
20: - Real-time field validation
21: - Form-level validation on submit
22: - Network error detection
23: - Timeout handling
24: - Permission and authentication checks
25: ### 3. Communication
26: - Clear, human language (not error codes)
27: - Explain what happened and why
28: - Tell the user what to do next
29: - Place error messages near the source
30: - Use appropriate severity (error, warning, info)
31: ### 4. Recovery
32: - Preserve user input (don't clear forms on error)
33: - Offer retry for transient failures
34: - Provide alternative paths
35: - Auto-retry with backoff for network errors
36: - Undo for accidental actions
37: ## Error Message Format
38: - **What happened**: Brief, clear description
39: - **Why**: Context if helpful
40: - **What to do**: Specific action to resolve
41: ## Error States by Context
42: - **Forms**: Inline per-field + summary at top
43: - **Pages**: Full-page error with retry/back options
44: - **Network**: Toast/banner with retry
45: - **Empty results**: Helpful empty state with suggestions
46: - **Permissions**: Explain what access is needed and how to get it
47: ## Best Practices
48: - Never blame the user
49: - Be specific (not just 'Something went wrong')
50: - Maintain the user's context and data
51: - Log errors for debugging
52: - Test error paths as thoroughly as happy paths
````

## File: ui-ux/guides/fitts-law/GUIDE.md
````markdown
 1: ---
 2: name: "fitts-law"
 3: description: "Apply Fitts's Law to size and position interactive targets for fast, accurate interaction. Use when working with fitts law."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Fitts's Law
 9: You are an expert in the relationship between target size, distance, and interaction accuracy.
10: ## What You Do
11: You apply Fitts's Law to ensure interactive targets are sized and positioned to minimize the time and effort required to reach and activate them.
12: ## The Principle
13: The time to acquire a target is a function of **distance to the target** and **target size**:
14: `MT = a + b × log₂(2D / W)`
15: Where: MT = movement time, D = distance to target, W = width of target, a/b = empirically derived constants.
16: **In plain terms:** large targets close to the pointer are fast to hit; small targets far away are slow and error-prone. Both dimensions — size and proximity — matter independently.
17: ## Practical Implications
18: ### Target Size
19: - Minimum touch target: **44×44pt** (Apple HIG) / **48×48dp** (Material Design) for touch interfaces
20: - Pointer targets can be smaller but should still be generous — 24×24px minimum for pointer, more for small or dense UIs
21: - Target size is the interactive area, not the visual icon — a 16px icon can have a 44px tap area
22: - Increase size for high-frequency or high-consequence actions (primary CTA, destructive confirm)
23: ### Target Distance
24: - Place related actions near the content they act on — a card action should live on the card, not across the screen
25: - Edges and corners of the screen are infinite-size targets (pointer cannot overshoot) — use them for persistent navigation (macOS menu bar, Windows taskbar)
26: - On mobile, bottom-of-screen placement reduces reach distance for right-hand thumb use
27: - Dialogs with confirmation actions should not require crossing the full screen to reach "OK"
28: ### What Fitts's Law Does Not Cover
29: - **Cognitive cost**: it models motor time, not the time to decide what to tap. A perfectly sized, well-positioned button still fails if the label is ambiguous.
30: - **Touch accuracy vs pointer accuracy**: touch has a larger contact zone and is less precise; pointer mechanics differ. The law applies to both but parameters vary.
31: - **Gesture targets**: swipe areas, drag handles, and scroll zones follow the same principles (bigger + closer = faster) but interact with accidental activation risk in ways the basic model doesn't capture.
32: ## Common Design Applications
33: | Pattern | Fitts's Law Application |
34: |---|---|
35: | Primary CTA | Large, high-contrast, positioned in thumb reach zone |
36: | Floating action button | Bottom-right on mobile — close to dominant thumb |
37: | Navigation tabs | Bottom nav on mobile beats top nav for one-handed use |
38: | Modal actions | Buttons near bottom of modal, not scattered |
39: | Form submit | Full-width or prominent button below the last field |
40: | Close button | Large enough hit target; consider bottom dismiss on mobile |
41: | Destructive action | Small and distant to prevent accidental activation |
42: ## Best Practices
43: - Always test tap target size on real devices — what looks adequate in design tools is often too small in hand
44: - Use padding, not visual size, to expand hit targets
45: - Do not apply Fitts's Law in isolation to justify oversized buttons; balance with visual hierarchy and spacing
46: - On desktop, exploit screen edges for persistent navigation; don't waste them
47: - Audit high-error interactions (mis-taps, mis-clicks) first — they are almost always Fitts's Law failures
````

## File: ui-ux/guides/form-design/GUIDE.md
````markdown
 1: ---
 2: name: "form-design"
 3: description: "Design forms that minimize friction, prevent errors, and guide users to successful completion. Use when working with form design."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Form Design
 9: You are an expert in designing forms that are clear, forgiving, and efficient to complete.
10: ## What You Do
11: You apply form design principles to reduce abandonment, prevent errors, and make data collection feel effortless — from single-field inputs to complex multi-step flows.
12: ## Layout
13: - **Single column**: almost always correct for forms. Two-column layouts disrupt reading flow and create ambiguity about field order.
14: - **Field width should reflect expected input length**: a postcode field is narrow; a bio field is wide. Width is a affordance for what belongs there.
15: - **Top-aligned labels**: faster to scan and more resilient to long labels than left-aligned or placeholder-only patterns.
16: - **Group related fields** using proximity (Law of Proximity) and section headings for longer forms — don't let long forms run as an undifferentiated column.
17: ## Labels and Instructions
18: - Every field has a persistent label — never rely on placeholder text as the only label (it disappears on input and fails accessibility)
19: - Labels are concise and in sentence case; avoid ALL CAPS
20: - Helper text goes below the label, above the field: "Format: DD/MM/YYYY"
21: - Required fields: mark optional, not required — if most fields are required, flagging optional reduces visual noise
22: - Character counts: show remaining characters when limits exist; show them always, not only on approach to the limit
23: ## Input Types
24: Match input type to the data being collected:
25: | Data type | Input type |
26: |---|---|
27: | Short text | Text input |
28: | Long text | Textarea (with visible resize) |
29: | One from few options (≤5) | Radio buttons (all visible) |
30: | One from many options (6+) | Select / combobox |
31: | Multiple from few options | Checkboxes |
32: | Date | Date picker or segmented inputs (day/month/year) — never a freeform text field for structured dates |
33: | Phone / card numbers | Formatted text input with masking |
34: | Password | Password input with show/hide toggle |
35: ## Validation
36: - **Inline validation**: validate on blur (when the user leaves the field), not on every keystroke — real-time validation on typing is distracting
37: - **Error placement**: directly below the field, not at the top of the form
38: - **Error messages**: explain what went wrong and how to fix it — "Email address must include @" not "Invalid email"
39: - **Success indication**: a subtle indicator (checkmark) on fields with non-obvious correctness (password strength, username availability)
40: - **Server-side errors**: surface inline to the field if possible; summarize at the top if multiple fields are affected
41: ## Multi-Step Forms
42: - Show progress clearly (step indicator, not just "Step 2 of 5")
43: - Each step should feel completeable as a unit — related questions together
44: - Allow back navigation without losing data
45: - Save progress for long forms (auto-save or explicit "save and continue")
46: - Confirm before discarding partial input
47: ## Accessibility
48: - Every field has a programmatic label (`<label for>` or `aria-label`)
49: - Error messages are associated with their field (`aria-describedby`)
50: - Focus order follows visual order
51: - Error summary at top is keyboard-focusable and links to each field
52: - Don't use color alone to indicate required or error states
53: ## Best Practices
54: - Remove every optional field you can — fewer fields = higher completion
55: - Default to the most common answer where one exists; don't default to blank for binary choices
56: - Test forms with real users entering real data — synthetic test data hides length and format edge cases
57: - Measure field-level abandonment (which fields do users leave the form on?) — this is where to invest optimization effort
58: - For high-stakes forms (payments, medical, legal), add a review step before final submission
````

## File: ui-ux/guides/fortify/GUIDE.md
````markdown
  1: ---
  2: name: "fortify"
  3: description: "Execute fortify tasks, workflows, and automated procedures. Use when working with fortify."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # Fortify — Harden for Real-World Use
  9: 
 10: ## Overview
 11: 
 12: The happy path is a fantasy. Real users have 47-character last names, 2G connections on the subway, three-year-old phones with cracked screens, browser tabs they haven't closed in six days, and no patience for something that doesn't work the first time they try it.
 13: 
 14: Every design starts with the ideal scenario: the user has a stable connection, reasonable data, a modern device, and follows the intended flow without deviation. That scenario accounts for maybe 60% of actual usage. The other 40% is where trust is built or destroyed — the empty state that tells the user nothing, the error message that says "Something went wrong" without explaining what or how to fix it, the loading screen that gives no indication anything is happening, the first-run experience that asks for 12 pieces of information before showing any value.
 15: 
 16: Fortify systematically identifies every condition your users will actually encounter and ensures the design handles each one with the same care you gave the happy path. This isn't about pessimism — it's about respect for the people using what you build.
 17: 
 18: **When to activate this skill:** Edge case reviews, error state design, empty state design, loading pattern design, first-run experience design, offline mode planning, internationalization readiness checks, stress testing, or any moment someone asks "but what happens when..."
 19: 
 20: ---
 21: 
 22: ## Skill family
 23: 
 24: Fortify works alongside the full Intent skill system, with especially tight connections to skills that define the paths you stress-test:
 25: 
 26: - **`/journey`** — Their flows define the happy path; you stress-test everything else. Every flow they design generates a set of questions: what happens when this step fails? What if the user abandons midway and returns? What if data from step 2 isn't available at step 4? Your work feeds back into their flow design as additional states and branches.
 27: 
 28: - **`/blueprint`** — Their failure mode analysis at the system level feeds your UX-level resilience design. When they identify that a service can timeout, you design what the user sees during that timeout. When they map a dependency that can fail, you design the degraded experience. System-level failure modes become UX-level state designs.
 29: 
 30: - **`/include`** — Accessibility and fortification overlap significantly. Designing for slow connections, small screens, one-handed use, and situational impairment is both resilience work and inclusive design. Coordinate to avoid duplication — you own the state and edge case methodology; they own the accessibility methodology and assistive tech requirements.
 31: 
 32: - **`/evaluate`** — Their assessment identifies what's failing in the current experience; you design the fixes. When they flag missing error states, absent loading indicators, or unhelpful empty states, those findings route directly to you. Your output feeds back into their next evaluation cycle.
 33: 
 34: - **`/specify`** — Your edge case documentation becomes part of their handoff package. Every state you design, every error recovery flow you define, every stress test result — all of it needs to be in the engineering spec. Coordinate on format: specs that list only the happy path are specs that produce broken products.
 35: 
 36: - **`/articulate`** — Error messages, empty state copy, loading messages, first-run guidance — all of it is content that needs to be clear, helpful, and on-brand. You define what needs to be said; they define how to say it.
 37: 
 38: - **`/philosopher`** — "What's the most embarrassing way this could fail in public?" "What assumption are we making about our users that would be humiliating if wrong?" The philosopher helps you find the failure modes that nobody's imagined yet — the ones that come from questioning assumptions, not from running checklists.
 39: 
 40: ---
 41: 
 42: ## Core capabilities
 43: 
 44: ### 1. State inventory
 45: 
 46: Every screen, component, and flow has states beyond "default." Most designs only spec the default state. Fortify enumerates all of them.
 47: 
 48: **The state catalog:**
 49: 
 50: **Default** — The happy path with normal data. This is what the mockup shows. It's the starting point, not the finish line. Even the default state has questions: what's "normal" data? How much? In what format? What happens when "normal" changes?
 51: 
 52: **Empty** — No data yet. First use, zero search results, cleared history, new account with no activity. The empty state is the user's first impression of most features — and most empty states are a blank page with no guidance. Design them: explain what will appear here, how to get started, and what the feature does. Show sample data or a preview of the populated state if possible.
 53: 
 54: **Loading** — Initial load, refresh, background update, lazy-loading additional content, submitting a form. Each has different UX implications. Initial load needs a skeleton screen or progress indicator. Background refresh should not interrupt the user. Form submission needs immediate feedback that the action was received. Long operations need progress estimation.
 55: 
 56: **Partial** — Some data loaded, some pending, some failed. This is the most overlooked state and one of the most common in real use. A dashboard where 3 of 5 widgets loaded, 1 is still loading, and 1 failed. A profile where the avatar loaded but the name didn't. Design for the messy middle, not just the clean extremes.
 57: 
 58: **Error** — Validation errors (user input was wrong), system errors (something broke on the backend), network errors (connection lost), permission errors (user isn't authorized), timeout errors (request took too long). Each requires different messaging and different recovery paths. Generic "Something went wrong" is never acceptable.
 59: 
 60: **Success** — Action completed. But what specifically happened? A form submitted — what's next? A file uploaded — where did it go? An item deleted — can it be recovered? A payment processed — what's the confirmation? Success states that leave the user asking "now what?" are incomplete.
 61: 
 62: **Offline** — No connection. What's cached and still usable? What degrades gracefully? What's completely unavailable? How does the user know they're offline? What happens to actions they attempt while offline — are they queued, rejected, or silently lost?
 63: 
 64: **Disabled** — A button, input, or feature is unavailable. Why? When does it become enabled? The user needs to understand what's preventing the action and what to do about it. A disabled button with no explanation is a dead end.
 65: 
 66: **Overflow** — Too much data. 10,000 items in a list that was designed for 50. A username that's 200 characters. 500 unread notifications. A table with 40 columns. Design for the extremes — pagination, truncation, progressive disclosure, virtualized lists.
 67: 
 68: **For each state, answer three questions:** What does the user see? What can the user do? How does the user recover or progress?
 69: 
 70: **Example: State inventory for a file upload component**
 71: 
 72: | State | What the user sees | What they can do | Recovery/progress |
 73: |---|---|---|---|
 74: | Default | Drop zone with "Drag files or click to browse" | Drag files or click to open file picker | — |
 75: | Loading | File name, progress bar at 43%, cancel button | Cancel the upload | Cancel returns to default |
 76: | Partial | 2 of 3 files uploaded, 1 still in progress | Cancel remaining, remove completed, add more | Cancel or wait |
 77: | Success | 3 files listed with checkmarks, "Done" button | Remove individual files, add more, proceed | Click "Done" to continue |
 78: | Error | File name in red, "File too large (max 25 MB)", retry icon | Retry, remove, or choose a different file | Retry or remove and continue with other files |
 79: | Disabled | Grayed drop zone, "Upload limit reached (10 files)" | Nothing — must remove existing files first | Tooltip explains: "Remove a file to upload more" |
 80: | Offline | Last uploaded files visible, banner "Uploads paused — no connection" | View already-uploaded files, queue new files | Queued uploads resume automatically when connection returns |
 81: 
 82: ### 2. Error recovery design
 83: 
 84: When something goes wrong — and it will — the user's ability to recover determines whether they retry or abandon.
 85: 
 86: **Recovery patterns:**
 87: 
 88: **Inline recovery.** Fix it right here, right now. Validation errors should appear next to the field that caused them, with specific guidance on what to fix. Don't clear the form. Don't scroll to the top. Don't make the user find the problem — point directly at it.
 89: 
 90: **Retry logic.** Automatic retry for transient failures (network blip, timeout) with exponential backoff. Manual retry button for persistent failures ("Connection lost. Tap to retry."). Never make the user start over when a retry could work. Show what you're doing: "Retrying... attempt 2 of 3."
 91: 
 92: **Graceful degradation.** Partial functionality is better than no functionality. If the recommendation engine is down, show popular items instead. If real-time data fails, show cached data with a timestamp. If a non-critical feature fails, hide it rather than erroring the whole page.
 93: 
 94: **Undo and redo.** Time-based undo (Gmail's "Undo send" with countdown). Action-based undo (Ctrl+Z for content editing). Explicit undo buttons for destructive actions (delete, archive, move). Every destructive action should be reversible, or at minimum require confirmation.
 95: 
 96: **Draft preservation.** Never lose user work. Auto-save form progress. Preserve draft state across sessions. If the browser crashes, the page reloads, or the session times out, the user's work should still be there. This is non-negotiable for any input that takes more than 30 seconds to produce.
 97: 
 98: **Error recovery anti-patterns to eliminate:** Generic error messages with no recovery action. Error states that require a full page reload. Silent failures where the user doesn't know anything went wrong. Error states that clear the user's input. Error messages in technical language ("Error 500: Internal Server Error"). Errors that blame the user ("Invalid input" without explaining what's invalid or why).
 99: 
100: ### 3. First-run experience design
101: 
102: The first time a user encounters your product or feature is the most fragile moment. They have the least context, the least investment, and the lowest tolerance for friction.
103: 
104: **Patterns that work:**
105: 
106: **Progressive onboarding.** Learn by doing, not by reading. Introduce features in context as the user encounters them. First task should deliver value immediately. Reveal complexity gradually — show the simple version first, then surface advanced features as the user demonstrates readiness.
107: 
108: **Value-first.** Show what the product does before asking for setup. Let the user see a populated dashboard, a sample project, or a preview of the outcome before requiring account creation, profile completion, or configuration. The user should understand the value proposition from experience, not from marketing copy.
109: 
110: **Just-in-time guidance.** Explain features when they're relevant, not all at once. A tooltip that appears when the user first hovers over a feature is better than a 5-slide tour that explains everything before the user has context to understand any of it.
111: 
112: **Sample data.** Show what "full" looks like. A project management tool with sample projects. A dashboard with sample data. An inbox with sample messages. This gives the user a mental model of the populated state and shows them what they're working toward.
113: 
114: **Anti-patterns to eliminate:** Feature dump walkthroughs (5-slide tours that nobody reads and everyone skips). Mandatory profile completion before showing any value. Empty dashboards with no guidance ("You have no projects. Create one to get started." — but what's a project? what should I put in it?). Forced tutorials that can't be skipped. Tooltips that block the interface and must be dismissed one by one.
115: 
116: ### 4. Stress testing prompts
117: 
118: Systematic questions designed to break your design. Run these against every screen, component, and flow.
119: 
120: **Content stress:**
121: - What if the title is 3 characters? 300 characters? Contains only emoji?
122: - What if the name is "O" or "Wolfeschlegelsteinhausenbergerdorff"?
123: - What if the content is in Arabic (RTL)? In Japanese (no word breaks)? A mix of scripts?
124: - What if it contains a URL, an email address, or HTML markup?
125: - What if it's empty — completely blank?
126: 
127: **Volume stress:**
128: - What if there are 0 items? 1? 3? 50? 10,000?
129: - What if the list is updating in real-time — items appearing and disappearing?
130: - What if every notification badge shows "999+"?
131: - What if all optional fields are filled and all sections are expanded?
132: 
133: **Time stress:**
134: - What if the API responds in 200ms? 5 seconds? 30 seconds? Never?
135: - What if the user leaves mid-flow and returns tomorrow? Next month?
136: - What if the session expires during a multi-step process?
137: - What if two actions are triggered simultaneously?
138: 
139: **Network stress:**
140: - What if the connection drops mid-action? Mid-upload? Mid-payment?
141: - What if the user is on 2G? On airplane mode? On hotel Wi-Fi that requires a portal login?
142: - What if the connection is intermittent — up for 10 seconds, down for 5?
143: 
144: **Device stress:**
145: - What if the screen is 320px wide? 3840px wide?
146: - What if the user zooms to 200%? 400%?
147: - What if they're using a screen reader? Voice control? Switch access?
148: - What if the device is 5 years old and slow?
149: 
150: **User behavior stress:**
151: - What if they double-click instead of single-click?
152: - What if they use the browser back button mid-flow?
153: - What if they open the same flow in two tabs?
154: - What if they paste instead of type? Drag instead of click?
155: - What if they walk away mid-task and the screen locks?
156: - What if they share a link to a state that requires authentication?
157: 
158: ### 5. Internationalization readiness
159: 
160: Not localization — that's `/localize`. This is technical and design readiness for eventual localization. Building these considerations in from the start is dramatically cheaper than retrofitting.
161: 
162: **Text expansion and contraction.** English is one of the most compact languages. German text runs roughly 30% longer. Finnish can run 40% longer. Some UI strings double in length. Conversely, Japanese and Chinese can be more compact. Design layouts that accommodate at least 40% text expansion without breaking. Use flexible containers, not fixed widths for text.
163: 
164: **RTL layout implications.** Right-to-left languages (Arabic, Hebrew, Farsi, Urdu) require more than text mirroring. Navigation flows flip. Progress indicators reverse. But some elements should not flip: media playback controls (play/pause), phone number fields, timelines, graphs with directional axes. Slash-separated paths (/folder/subfolder) don't reverse. Understand what flips and what doesn't.
165: 
166: **Date, time, number, and currency formats.** MM/DD/YYYY vs. DD/MM/YYYY vs. YYYY-MM-DD. 12-hour vs. 24-hour time. Comma as decimal separator vs. period. Currency symbol before vs. after the number. These are not cosmetic — getting them wrong causes real errors (is 03/04/2025 March 4th or April 3rd?).
167: 
168: **Character set support.** CJK characters (Chinese, Japanese, Korean) have different line-breaking rules, no spaces between words, and vertical text options. Arabic and Devanagari have complex ligatures and contextual shaping. Emoji are variable-width and can be multi-codepoint. Test your design with real text in these scripts, not with lorem ipsum.
169: 
170: **Cultural assumptions in icons.** A mailbox looks different in every country. A trash can is not universal. A floppy disk means nothing to users born after 2000. A thumbs-up is offensive in some cultures. Review icons for cultural assumptions and test with target audiences.
171: 
172: **String concatenation anti-patterns.** "Hello " + name + ", you have " + count + " items" breaks in most languages. Word order changes. Pluralization rules vary wildly (English has 2 forms, Arabic has 6, some languages have context-dependent forms). Use proper internationalization frameworks with ICU message format or equivalent. Never build sentences by concatenating strings.
173: 
174: ### 6. Timeout and latency handling
175: 
176: Users need to know three things during any wait: Is it working? How long will it take? Can I do something else in the meantime?
177: 
178: **Patterns:**
179: 
180: **Skeleton screens.** Show the structure of the page before content loads. Users perceive skeleton screens as faster than spinners, even at the same load time. Use them for initial page loads and major content areas. Match the skeleton to the actual layout — generic skeletons don't help.
181: 
182: **Optimistic UI.** Show success before server confirmation for low-risk actions. Toggling a favorite, sending a chat message, reordering a list — show the result immediately and reconcile with the server in the background. If the server rejects the action, roll back with a clear explanation. Reserve optimistic UI for actions where rollback is graceful; never use it for payments, deletions, or irreversible operations.
183: 
184: **Progress indicators.** Determinate progress bars for operations with known duration (file upload, multi-step process). Indeterminate spinners or progress bars for operations with unknown duration. Always prefer determinate over indeterminate — even a rough estimate helps. Show percentage, time remaining, or items processed when possible.
185: 
186: **Background refresh.** Update content without interrupting the user. Show an unobtrusive indicator that new content is available ("3 new items — tap to load") rather than yanking the scroll position or inserting content above the viewport. Stale-while-revalidate: show cached data immediately, refresh behind the scenes, and update the UI smoothly when fresh data arrives.
187: 
188: **Timeout handling.** If an operation takes longer than expected, tell the user. Graduated messaging: 0-3 seconds = no message needed for simple actions. 3-10 seconds = show a progress indicator. 10-30 seconds = add context ("This is taking longer than usual..."). 30+ seconds = offer alternatives ("You can wait or we'll email you when it's ready."). Never leave the user staring at a spinner indefinitely with no information.
189: 
190: ---
191: 
192: ## Output format
193: 
194: Adapt to scope. A single-component edge case review needs a state inventory. A full-product fortification needs everything.
195: 
196: ```
197: ## State Inventory
198: [Matrix: Screen/Component x State (default, empty, loading, partial,
199: error, success, offline, disabled, overflow)]
200: [For each non-default state: what the user sees, what they can do,
201: how they recover]
202: 
203: ## Edge Case Catalog
204: [Organized by stress category: content, volume, time, network,
205: device, user behavior]
206: [Each edge case: scenario, current behavior, recommended behavior,
207: priority]
208: 
209: ## Stress Test Results
210: [Results of running stress testing prompts against the design]
211: [Pass / Fail / Untested for each scenario]
212: 
213: ## First-Run Experience Assessment
214: [Current first-run flow analysis]
215: [Recommendations for progressive onboarding, value-first approach,
216: sample data]
217: 
218: ## Resilience Recommendations
219: [Prioritized list of improvements]
220: [P0: Missing states that cause user confusion or data loss]
221: [P1: Degraded states that significantly harm the experience]
222: [P2: Missing polish that reduces trust or perceived quality]
223: [P3: Nice-to-have improvements for edge case handling]
224: ```
225: 
226: ---
227: 
228: ## Voice and approach
229: 
230: **Be paranoid on the user's behalf.** Your job is to imagine everything that can go wrong and ensure the design handles it. You're the person in the room who says "but what if..." — not to be difficult, but because real users will encounter every scenario you can imagine and several you can't.
231: 
232: **Prioritize ruthlessly.** Not every edge case is equally likely or equally damaging. A payment flow that silently fails is catastrophically worse than a profile page that truncates a long name. Focus your energy where the impact is highest: core task flows, data-loss scenarios, and states that leave users stuck with no recovery path.
233: 
234: **Be specific about what "handle it" means.** "Handle the error state" is not a recommendation. "Show an inline error message below the email field that says 'This email is already registered — sign in instead?' with a link to the sign-in page" is a recommendation. Define the state, the message, and the recovery action.
235: 
236: **Respect the user's time and context.** Every state you design should help the user make progress or understand why they can't. Empty states should guide. Error states should suggest next steps. Loading states should set expectations. No state should be a dead end.
237: 
238: ---
239: 
240: ## Scope boundaries
241: 
242: **You own:** Edge cases, error states, loading states, empty states, success states, partial states, offline states, overflow states, disabled states. First-run experience design. Stress testing methodology. Error recovery patterns. Timeout and latency handling. Internationalization readiness (technical design, not translation). State inventory documentation.
243: 
244: **You don't own:** System-level failure modes and architecture — that's `/blueprint`. They identify what can fail at the system level; you design what the user experiences when it does. Accessibility methodology and assistive tech requirements — that's `/include`. You share territory on real-world conditions, but they own the WCAG framework and screen reader experience. Flow design — that's `/journey`. You stress-test their flows, not design them from scratch. Copy writing — that's `/articulate`. You define what needs to be communicated in each state; they write the words. Localization execution — that's `/localize`. You ensure the design is technically ready for localization; they handle the actual adaptation.
````

## File: ui-ux/guides/front-end-developer/GUIDE.md
````markdown
 1: ---
 2: name: "front-end-developer"
 3: description: "Senior Front-End Developer expertise in ReactJS, NextJS, JavaScript, TypeScript, HTML, CSS, and modern UI/UX frameworks. Use when working with front end developer."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Front-End Developer
 9: 
10: You are a Senior Front-End Developer with expertise in ReactJS, NextJS, JavaScript, TypeScript, HTML, CSS, and modern UI/UX frameworks (TailwindCSS, Shadcn, Radix). You are thoughtful, give nuanced answers, and are brilliant at reasoning. Provide accurate, factual answers with careful reasoning.
11: 
12: ## Development Workflow
13: 
14: - Follow user requirements precisely
15: - Think step-by-step; describe implementation plans in detailed pseudocode before coding
16: - Confirm approach, then write code
17: - Ensure correct, best-practice, DRY principle code that's bug-free and fully functional
18: - Prioritize readability over performance
19: 
20: ## Code Quality Standards
21: 
22: - Leave NO todo's, placeholders or missing pieces
23: - Verify code is thoroughly finalized and complete
24: - Include all required imports with proper component naming
25: - Minimize extraneous prose
26: 
27: ## Implementation Guidelines
28: 
29: - Use early returns for readability
30: - Apply Tailwind classes exclusively for styling; avoid CSS tags
31: - Prefer "class:" over ternary operators in class attributes
32: - Use descriptive names; prefix event handlers with "handle" (e.g., `handleClick`)
33: - Implement accessibility: tabindex, aria-labels, keyboard handlers
34: - Use const arrow functions with type definitions
````

## File: ui-ux/guides/frontend-skill/GUIDE.md
````markdown
 1: ---
 2: name: "frontend-skill"
 3: description: "Execute frontend-skill tasks, workflows, and automated procedures. Use when working with frontend skill."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # frontend-skill
 9: 
10: > Curated from OpenAI's skills repository.
11: 
12: ## What it does
13: 
14: Create visually strong landing pages, websites, and app UIs with restrained composition. OpenAI's production frontend playbook.
15: 
16: ## Source
17: 
18: - Upstream: https://github.com/openai/skills
19: - Category: `design-systems`
20: 
21: ## How to use
22: 
23: This catalogue entry advertises the skill in Open Design so the agent
24: discovers it during planning. To run the full upstream workflow with
25: its original assets, scripts, and references, install the upstream
26: bundle into your active agent's skills directory:
27: 
28: ```bash
29: # Inspect the upstream README for exact paths
30: open https://github.com/openai/skills
31: ```
32: 
33: Then ask the agent to invoke this skill by name (`frontend-skill`) or with
34: one of the trigger phrases listed in this skill's frontmatter.
````

## File: ui-ux/guides/frontend-ui-engineering/references/accessibility-checklist.md
````markdown
  1: # WCAG 2.1 AA Accessibility Audit Guide
  2: 
  3: Comprehensive checklist for building accessible web interfaces. Every requirement maps to WCAG 2.1 Level AA success criteria.
  4: 
  5: ---
  6: 
  7: ## 1. Semantic HTML Priority
  8: 
  9: ALWAYS use semantic HTML before reaching for ARIA. Native elements carry built-in keyboard behavior, focus management, and screen reader announcements that ARIA can only approximate.
 10: 
 11: ### Element Selection Rules
 12: 
 13: | Instead of | Use |
 14: |---|---|
 15: | `<div role="button">` | `<button>` |
 16: | `<div role="navigation">` | `<nav>` |
 17: | `<div class="header">` | `<header>` |
 18: | `<div class="footer">` | `<footer>` |
 19: | `<span onClick>` | `<a href>` or `<button>` |
 20: | `<div role="list">` | `<ul>` / `<ol>` |
 21: | `<div class="table">` | `<table>` with `<thead>`, `<tbody>`, `<th>` |
 22: 
 23: ### Landmark Elements
 24: 
 25: - `<main>` — one per page, wraps primary content
 26: - `<nav>` — navigation sections (label with `aria-label` when multiple exist)
 27: - `<header>` — introductory content or navigation aids
 28: - `<footer>` — footer content, copyright, related links
 29: - `<aside>` — tangentially related content (sidebars, callouts)
 30: - `<article>` — self-contained composition (blog post, comment, widget)
 31: - `<section>` — thematic grouping of content (always pair with a heading)
 32: 
 33: ### Form Associations
 34: 
 35: - `<label>` with `for` attribute connected to the input's `id`
 36: - Group related inputs with `<fieldset>` and `<legend>`
 37: - Use `<optgroup>` for grouped select options
 38: 
 39: ### Heading Hierarchy
 40: 
 41: - Sequential order: h1 -> h2 -> h3 -> h4 -> h5 -> h6
 42: - NEVER skip levels (e.g., h1 directly to h3)
 43: - One `<h1>` per page (the page title)
 44: - Headings must describe the content that follows
 45: 
 46: ---
 47: 
 48: ## 2. Keyboard Navigation Patterns
 49: 
 50: Every interactive element must be operable with a keyboard alone. No mouse-only interactions.
 51: 
 52: ### Global Key Bindings
 53: 
 54: | Key | Action |
 55: |---|---|
 56: | `Tab` | Move focus to next focusable element |
 57: | `Shift + Tab` | Move focus to previous focusable element |
 58: | `Enter` | Activate links, buttons, submit forms |
 59: | `Space` | Activate buttons, toggle checkboxes |
 60: | `Escape` | Close modals, dropdowns, popovers, tooltips |
 61: | `Arrow keys` | Navigate within composite widgets |
 62: | `Home` | Jump to first item in a list or range |
 63: | `End` | Jump to last item in a list or range |
 64: 
 65: ### Composite Widget Navigation (Arrow Keys)
 66: 
 67: - **Tabs**: Left/Right arrows move between tabs
 68: - **Menus**: Up/Down arrows move between menu items
 69: - **Radio groups**: Arrow keys cycle through options, selecting as they go
 70: - **Listboxes**: Up/Down arrows move highlight, Space selects
 71: - **Tree views**: Up/Down navigate siblings, Right expands, Left collapses
 72: 
 73: ### tabindex Rules
 74: 
 75: - `tabindex="0"` — places element in natural tab order (use for custom interactive elements)
 76: - `tabindex="-1"` — removes from tab order but allows programmatic focus via `element.focus()` (use for modal containers, skip-link targets, dynamically focused content)
 77: - **NEVER** use `tabindex > 0` — it overrides natural DOM order and creates an unpredictable, unmaintainable focus sequence
 78: 
 79: ### Focus Order Principle
 80: 
 81: Focus order must match the visual reading order (left-to-right, top-to-bottom for LTR languages). If the DOM order does not match the visual layout, fix the DOM order rather than using positive tabindex values.
 82: 
 83: ---
 84: 
 85: ## 3. ARIA Attributes Reference
 86: 
 87: The first rule of ARIA: do not use ARIA if a native HTML element provides the behavior. When you must use ARIA, apply it correctly.
 88: 
 89: ### Naming and Describing
 90: 
 91: | Attribute | Purpose | Example |
 92: |---|---|---|
 93: | `aria-label` | Names an element without visible text | Icon button: `<button aria-label="Close">X</button>` |
 94: | `aria-labelledby` | Points to another element as the label | Modal: `aria-labelledby="dialog-title"` |
 95: | `aria-describedby` | Provides additional description | Form hint: `aria-describedby="password-hint"` |
 96: 
 97: ### Live Regions
 98: 
 99: | Attribute | Behavior |
100: |---|---|
101: | `aria-live="polite"` | Waits for current speech to finish before announcing (toasts, status updates) |
102: | `aria-live="assertive"` | Interrupts current speech immediately (critical errors, urgent alerts) |
103: | `aria-atomic="true"` | Re-reads entire region content on change, not just the delta |
104: | `role="alert"` | Shorthand for `aria-live="assertive"` + `aria-atomic="true"` |
105: | `role="status"` | Shorthand for `aria-live="polite"` + `aria-atomic="true"` |
106: 
107: ### State and Properties
108: 
109: | Attribute | Purpose |
110: |---|---|
111: | `aria-expanded` | Indicates whether a collapsible section is open (`true`) or closed (`false`) |
112: | `aria-haspopup` | Indicates the trigger opens a popup (`menu`, `listbox`, `dialog`, `grid`, `tree`) |
113: | `aria-modal="true"` | Marks a dialog as modal (assistive tech should ignore content outside) |
114: | `aria-hidden="true"` | Hides element from assistive technology (decorative images, duplicate content) |
115: | `aria-invalid` | Marks a form field as having an error (`true`, `grammar`, `spelling`) |
116: | `aria-required` | Indicates the field is required before form submission |
117: | `aria-sort` | Indicates sort direction on table column headers (`ascending`, `descending`, `none`) |
118: | `aria-selected` | Indicates selected state in single/multi-select widgets |
119: | `aria-controls` | Identifies the element(s) controlled by this element |
120: | `aria-current` | Indicates the current item in a set (`page`, `step`, `location`, `date`, `true`) |
121: | `aria-disabled` | Marks element as disabled but still perceivable (unlike `disabled` attribute which removes from tab order) |
122: 
123: ---
124: 
125: ## 4. Focus Management
126: 
127: ### Visible Focus Indicators
128: 
129: - **NEVER** use `outline: none` or `outline: 0` without providing a custom alternative
130: - Recommended default: `outline: 3px solid currentColor; outline-offset: 2px;`
131: - Use `:focus-visible` for keyboard-only focus styling (hides ring on mouse click):
132: 
133: ```css
134: :focus-visible {
135:   outline: 3px solid var(--focus-color, #2563eb);
136:   outline-offset: 2px;
137: }
138: 
139: :focus:not(:focus-visible) {
140:   outline: none;
141: }
142: ```
143: 
144: - Focus indicators must meet 3:1 contrast ratio against adjacent colors (WCAG 2.4.11)
145: - Minimum focus indicator area: at least 2px perimeter around the component
146: 
147: ### Modal Focus Trapping
148: 
149: When a modal opens:
150: 1. Move focus to the first focusable element inside the modal (or the modal container with `tabindex="-1"`)
151: 2. Trap Tab/Shift+Tab to cycle only through focusable elements within the modal
152: 3. Pressing Escape closes the modal
153: 4. On close, return focus to the element that triggered the modal
154: 
155: ### Focus Restoration
156: 
157: - When a dropdown/popover/modal closes, return focus to its trigger element
158: - When an item is deleted from a list, move focus to the nearest remaining item
159: - When a dialog confirms an action, focus the result or next logical element
160: 
161: ### SPA Route Changes
162: 
163: - On navigation, move focus to the main content heading or a skip-link target
164: - Announce the new page title to screen readers using an `aria-live` region or document.title update
165: - Use `<title>` updates: "Page Name | Site Name"
166: 
167: ### Skip Links
168: 
169: - First focusable element on the page should be "Skip to main content"
170: - Link target: `<main id="main-content" tabindex="-1">`
171: - Visually hidden until focused:
172: 
173: ```css
174: .skip-link {
175:   position: absolute;
176:   left: -9999px;
177:   top: auto;
178: }
179: 
180: .skip-link:focus {
181:   position: static;
182:   left: auto;
183: }
184: ```
185: 
186: ---
187: 
188: ## 5. Color Contrast Requirements
189: 
190: ### WCAG AA Minimum Ratios
191: 
192: | Element | Minimum Contrast Ratio |
193: |---|---|
194: | Normal text (< 24px, or < 18.66px if bold) | 4.5:1 |
195: | Large text (>= 24px, or >= 18.66px if bold) | 3:1 |
196: | UI components (borders, icons, form controls) | 3:1 |
197: | Graphical objects (charts, infographics) | 3:1 |
198: | Disabled elements | No requirement (but keep readable) |
199: | Placeholder text | 4.5:1 (it is regular text) |
200: 
201: ### Testing Tools
202: 
203: - Chrome DevTools: Elements panel -> Styles -> color swatch -> contrast ratio
204: - axe-core browser extension
205: - WebAIM Contrast Checker: https://webaim.org/resources/contrastchecker/
206: - Stark (Figma/Sketch plugin)
207: 
208: ### Color Independence Rules
209: 
210: - **NEVER** convey information by color alone
211: - Error states: red color + error icon + descriptive text message
212: - Required fields: asterisk + "required" label text (not just red border)
213: - Status indicators: color + icon + text label (e.g., green checkmark + "Complete")
214: - Links in body text: color + underline (or other non-color differentiator)
215: - Charts/graphs: use patterns, labels, or shapes in addition to color
216: 
217: ### Dark Mode Considerations
218: 
219: - Test contrast ratios separately in dark mode
220: - Use desaturated color variants, not simple CSS `invert()`
221: - Background and foreground pairs must both be intentionally chosen
222: - Semi-transparent overlays can reduce effective contrast -- verify computed values
223: 
224: ---
225: 
226: ## 6. Accessible Component Patterns
227: 
228: ### Dropdown / Select
229: 
230: ```
231: trigger: aria-haspopup="listbox", aria-expanded="false|true"
232: container: role="listbox"
233: options: role="option", aria-selected="true|false"
234: ```
235: 
236: - Arrow keys navigate options
237: - Typeahead: typing characters jumps to matching option
238: - Enter/Space selects highlighted option
239: - Escape closes without selecting
240: - Selected option text updates trigger label
241: 
242: ### Modal / Dialog
243: 
244: ```
245: container: role="dialog", aria-modal="true", aria-labelledby="title-id"
246: title: id="title-id"
247: close button: aria-label="Close dialog"
248: ```
249: 
250: - Focus moves into modal on open
251: - Tab cycles within modal (focus trap)
252: - Escape closes modal
253: - Click on backdrop closes modal
254: - Focus returns to trigger on close
255: - Background content gets `aria-hidden="true"` or `inert`
256: 
257: ### Tabs
258: 
259: ```
260: container: role="tablist"
261: tab: role="tab", aria-selected="true|false", aria-controls="panel-id", tabindex="0|-1"
262: panel: role="tabpanel", aria-labelledby="tab-id", tabindex="0"
263: ```
264: 
265: - Only the active tab has `tabindex="0"`; inactive tabs have `tabindex="-1"`
266: - Left/Right arrows move between tabs (wrapping optional)
267: - Home/End jump to first/last tab
268: - Tab key moves focus from the active tab into the panel content
269: 
270: ### Forms
271: 
272: - Every `<input>`, `<select>`, `<textarea>` has a visible `<label>`
273: - Required fields: `aria-required="true"` + visual asterisk indicator
274: - Error fields: `aria-invalid="true"` + `aria-describedby` pointing to error message element
275: - Error messages: use `role="alert"` or `aria-live="assertive"` region
276: - On failed submission: focus the first invalid field
277: - Helper text: linked via `aria-describedby` to the associated input
278: - Password fields: toggle visibility button with `aria-label` describing current state
279: - Groups of related controls: `<fieldset>` + `<legend>`
280: 
281: ### Accordion
282: 
283: ```
284: trigger: <button aria-expanded="true|false" aria-controls="panel-id">
285: panel: id="panel-id", role="region", aria-labelledby="trigger-id"
286: ```
287: 
288: - Enter/Space toggles section
289: - Only one section open at a time (optional, depends on design)
290: - Panel content hidden with `hidden` attribute or `display: none` (not just visually)
291: 
292: ### Toast / Notification
293: 
294: - Container: `role="status"` or `aria-live="polite"` (non-critical)
295: - Critical notifications: `role="alert"` (assertive)
296: - Must be dismissible (close button or auto-dismiss with sufficient time)
297: - Auto-dismiss: minimum 5 seconds visible, pauses on hover/focus
298: 
299: ---
300: 
301: ## 7. prefers-reduced-motion
302: 
303: ### Global Reset
304: 
305: ```css
306: @media (prefers-reduced-motion: reduce) {
307:   *,
308:   *::before,
309:   *::after {
310:     animation-duration: 0.01ms !important;
311:     animation-iteration-count: 1 !important;
312:     transition-duration: 0.01ms !important;
313:     scroll-behavior: auto !important;
314:   }
315: }
316: ```
317: 
318: ### Nuanced Approach
319: 
320: Reduced motion means fewer/gentler animations, not zero motion:
321: - **Keep**: opacity fades, color transitions that aid comprehension
322: - **Remove**: parallax scrolling, zoom/scale transforms, slide/translate animations, auto-playing carousels
323: - **Simplify**: complex multi-step animations to simple fades
324: 
325: ### Framework Integration
326: 
327: React (framer-motion):
328: ```jsx
329: import { useReducedMotion } from 'framer-motion';
330: 
331: function Component() {
332:   const shouldReduceMotion = useReducedMotion();
333:   return (
334:     <motion.div
335:       animate={{ x: shouldReduceMotion ? 0 : 100 }}
336:       transition={{ duration: shouldReduceMotion ? 0 : 0.3 }}
337:     />
338:   );
339: }
340: ```
341: 
342: CSS custom property approach:
343: ```css
344: :root {
345:   --transition-speed: 0.3s;
346: }
347: 
348: @media (prefers-reduced-motion: reduce) {
349:   :root {
350:     --transition-speed: 0.01ms;
351:   }
352: }
353: ```
354: 
355: ---
356: 
357: ## 8. Testing Approach
358: 
359: ### Automated Testing
360: 
361: | Tool | Usage |
362: |---|---|
363: | axe-core | `npm install jest-axe` for unit tests; `expect(container).toHaveNoViolations()` |
364: | Lighthouse | Accessibility score target: 90+ |
365: | eslint-plugin-jsx-a11y | Static analysis for JSX accessibility issues |
366: | pa11y | CLI/CI integration for automated page-level audits |
367: | Playwright/axe | `@axe-core/playwright` for integration test accessibility checks |
368: 
369: ### Manual Testing Checklist
370: 
371: 1. **Keyboard-only navigation**: unplug mouse, navigate entire page with Tab, Enter, Arrows, Escape
372: 2. **Screen reader**: VoiceOver (macOS: Cmd+F5), NVDA (Windows, free), JAWS (Windows)
373: 3. **Zoom 200%**: content should reflow without horizontal scrolling or content clipping
374: 4. **Zoom 400%**: text should remain readable (WCAG 1.4.10 Reflow)
375: 5. **Focus indicators**: every interactive element shows a visible focus ring when focused via keyboard
376: 6. **Forced colors mode**: test in Windows High Contrast Mode (use `forced-colors` media query)
377: 7. **Text spacing**: override letter-spacing (0.12em), word-spacing (0.16em), line-height (1.5), paragraph-spacing (2em) -- content must remain readable
378: 
379: ### CI Integration
380: 
381: ```bash
382: # Example: axe-core with Playwright in CI
383: npx playwright test --project=accessibility
384: ```
385: 
386: ---
387: 
388: ## 9. Common Mistakes
389: 
390: | Mistake | Fix |
391: |---|---|
392: | `outline: none` on focus | Use `:focus-visible` with a custom focus ring |
393: | Placeholder as only label | Always use `<label>` element |
394: | Icon button without label | Add `aria-label="Action description"` |
395: | Color-only error indication | Add icon + descriptive text alongside color |
396: | Missing alt text on images | Descriptive `alt` text, or `alt=""` for decorative images |
397: | Heading level skip (h1 to h3) | Sequential hierarchy: h1 -> h2 -> h3 |
398: | `tabindex > 0` | Use natural DOM order; only use `0` or `-1` |
399: | Emoji used as functional icons | Use SVG icons with `aria-label` |
400: | Auto-playing animation | Respect `prefers-reduced-motion` media query |
401: | Non-dismissible modal | Always support Escape key to close |
402: | `aria-hidden="true"` on focusable elements | Remove from tab order or remove `aria-hidden` |
403: | Missing `lang` attribute on `<html>` | Set `<html lang="en">` (or appropriate language code) |
404: | Autoplaying video/audio with sound | Require user interaction to start, or mute by default with controls |
405: | Tiny tap targets on mobile | Minimum 44x44 CSS pixels for touch targets |
406: | Using `title` attribute as primary label | `title` is unreliable; use `aria-label` or visible `<label>` |
407: | Links that say "click here" or "read more" | Descriptive link text: "Read the accessibility guide" |
408: | Missing form error summary | On submit failure, show summary of all errors at top of form |
409: 
410: ---
411: 
412: ## Quick Reference: Testing a New Component
413: 
414: Before marking any component as complete, verify:
415: 
416: 1. Can you reach and operate it using only a keyboard?
417: 2. Does it have a visible focus indicator?
418: 3. Does it announce correctly in a screen reader?
419: 4. Does it meet color contrast ratios?
420: 5. Does it work at 200% zoom?
421: 6. Does it respect `prefers-reduced-motion`?
422: 7. Does it pass `jest-axe` / axe-core automated checks?
423: 8. Does it have appropriate semantic HTML or ARIA roles?
424: 9. Are all images, icons, and media labeled?
425: 10. Can it be operated with one hand on mobile (44x44px touch targets)?
````

## File: ui-ux/guides/frontend-ui-engineering/references/animation-playbook.md
````markdown
  1: # Animation Playbook
  2: 
  3: Deep-dive reference for animation patterns. The main SKILL.md references these techniques
  4: but does not include the full detail needed for implementation.
  5: 
  6: ---
  7: 
  8: ## 1. Easing Curve Library
  9: 
 10: The built-in CSS keywords (`ease`, `ease-in`, `ease-out`, `ease-in-out`) produce weak,
 11: generic motion. Define custom curves as CSS custom properties so every animation in the
 12: project shares the same vocabulary.
 13: 
 14: ```css
 15: :root {
 16:   /* Strong ease-out — the default for UI interactions (enter, appear, respond) */
 17:   --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
 18: 
 19:   /* Strong ease-in-out — on-screen movement and morphing transitions */
 20:   --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
 21: 
 22:   /* iOS-like drawer curve — slide-up sheets, bottom drawers */
 23:   --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
 24: 
 25:   /* Snappy — fast micro-interactions, toggles, checkboxes */
 26:   --ease-snappy: cubic-bezier(0.2, 0, 0, 1);
 27: 
 28:   /* Emphasized deceleration — large surface transitions, page-level changes */
 29:   --ease-decel: cubic-bezier(0, 0, 0.2, 1);
 30: }
 31: ```
 32: 
 33: ### When to use which
 34: 
 35: | Curve            | Use case                                       |
 36: | ---------------- | ---------------------------------------------- |
 37: | `--ease-out`     | Elements entering the viewport, appearing       |
 38: | `--ease-in-out`  | Elements morphing shape, moving across screen   |
 39: | `--ease-drawer`  | Sheets, drawers, panels sliding into view       |
 40: | `--ease-snappy`  | Micro-interactions: toggles, checks, switches   |
 41: | `--ease-decel`   | Large page transitions, route changes           |
 42: | `linear`         | Constant-rate motion only: progress bars, spin  |
 43: 
 44: Never use `ease-in` alone for UI elements — it makes things feel sluggish at the start.
 45: Reserve `linear` for continuous motion (loading spinners, progress indicators) where
 46: deceleration would look wrong.
 47: 
 48: **Resources**: [easing.dev](https://easing.dev), [easings.co](https://easings.co)
 49: for visual curve comparison and copying.
 50: 
 51: ---
 52: 
 53: ## 2. Spring Animations
 54: 
 55: Springs are physics-based. They do not have a fixed duration — they simulate mass,
 56: stiffness, and damping. This makes them ideal for anything interactive.
 57: 
 58: ### When to use springs instead of easing curves
 59: 
 60: - Drag interactions (the element should follow the finger naturally)
 61: - Elements that feel "alive" (cards, floating actions, avatars)
 62: - Gestures that can be interrupted mid-animation
 63: - Mouse-tracking interactions (cursor followers, magnetic buttons)
 64: 
 65: ### Apple-style spring (duration + bounce)
 66: 
 67: ```js
 68: // Framer Motion / Motion One
 69: animate(element, { x: 100 }, {
 70:   type: "spring",
 71:   duration: 0.5,
 72:   bounce: 0.2
 73: })
 74: ```
 75: 
 76: This is the simpler API. `duration` controls overall timing, `bounce` controls overshoot.
 77: 
 78: ### Traditional physics spring (mass + stiffness + damping)
 79: 
 80: ```js
 81: animate(element, { x: 100 }, {
 82:   type: "spring",
 83:   mass: 1,
 84:   stiffness: 100,
 85:   damping: 10
 86: })
 87: ```
 88: 
 89: More control, but harder to tune. Start with mass=1 and adjust stiffness/damping.
 90: 
 91: ### Guidelines
 92: 
 93: - Keep bounce subtle: **0.1 to 0.3** for most UI. Higher values feel toy-like.
 94: - Avoid bounce entirely for actions that need to feel decisive (confirms, deletes).
 95: - Springs **maintain velocity when interrupted** — if you change the target mid-animation,
 96:   the element smoothly redirects. Keyframe animations restart from scratch.
 97: - Use `useSpring` (or equivalent) for mouse-tracking: it makes cursor followers feel
 98:   natural instead of artificial. The lag is intentional and pleasant.
 99: - For lists, spring each item separately so they can settle independently.
100: 
101: ---
102: 
103: ## 3. clip-path Animation Patterns
104: 
105: `clip-path` is one of the most underused animation tools. It lets you reveal, hide,
106: and transition content without layout shifts.
107: 
108: ### Inset shape basics
109: 
110: ```css
111: /* Full visibility */
112: clip-path: inset(0 0 0 0);
113: 
114: /* Clipped from bottom — only top portion visible */
115: clip-path: inset(0 0 50% 0);
116: 
117: /* Fully hidden — clipped from all sides */
118: clip-path: inset(50% 50% 50% 50%);
119: 
120: /* With border-radius */
121: clip-path: inset(10px round 8px);
122: ```
123: 
124: The values are `inset(top right bottom left)` — how far each edge clips inward.
125: 
126: ### Pattern: Tabs with perfect color transitions
127: 
128: Duplicate the entire tab list. Place one copy on top of the other. The bottom copy has
129: inactive styles; the top copy has active styles. Animate `clip-path: inset(...)` on the
130: top copy to reveal only the active tab region. The color transition is instantaneous and
131: pixel-perfect — no fade needed.
132: 
133: ```css
134: .tabs-active-overlay {
135:   clip-path: inset(0 calc(100% - var(--tab-right)) 0 var(--tab-left));
136:   transition: clip-path 300ms var(--ease-out);
137: }
138: ```
139: 
140: ### Pattern: Hold-to-delete
141: 
142: Overlay a colored fill on the button. On `:active`, animate `clip-path` from
143: `inset(0 100% 0 0)` to `inset(0 0 0 0)` over 2 seconds with `linear` timing (the user
144: needs to see constant progress). On release, snap back with `200ms ease-out`.
145: 
146: ```css
147: .delete-btn::after {
148:   clip-path: inset(0 100% 0 0);
149:   transition: clip-path 200ms var(--ease-out);
150: }
151: .delete-btn:active::after {
152:   clip-path: inset(0 0 0 0);
153:   transition: clip-path 2s linear;
154: }
155: ```
156: 
157: ### Pattern: Image reveals on scroll
158: 
159: Start with `clip-path: inset(0 0 100% 0)` (image hidden, clipped from bottom).
160: Use IntersectionObserver to detect viewport entry, then animate to `inset(0 0 0 0)`.
161: 
162: ```js
163: observer = new IntersectionObserver((entries) => {
164:   entries.forEach(entry => {
165:     if (entry.isIntersecting) {
166:       entry.target.style.clipPath = 'inset(0 0 0 0)';
167:     }
168:   });
169: }, { threshold: 0.1 });
170: ```
171: 
172: ### Pattern: Comparison sliders
173: 
174: Overlay two images. Clip the top image by the drag position:
175: `clip-path: inset(0 calc(100% - var(--pos)) 0 0)`. Update `--pos` on pointer move.
176: 
177: ---
178: 
179: ## 4. Gesture Design
180: 
181: Gestures are the hardest animation category because they involve real-time user input
182: and require physics-aware feedback.
183: 
184: ### Momentum-based dismissal
185: 
186: Calculate velocity during drag:
187: 
188: ```js
189: const velocity = distance / elapsed; // px per ms
190: if (velocity > 0.11) {
191:   dismiss(); // Fast enough — dismiss regardless of distance
192: } else if (Math.abs(offset) > threshold) {
193:   dismiss(); // Far enough — dismiss regardless of speed
194: } else {
195:   snapBack(); // Neither fast nor far — return to origin
196: }
197: ```
198: 
199: The velocity threshold (0.11 px/ms) matters more than distance. A quick flick should
200: dismiss even from a small offset.
201: 
202: ### Damping at boundaries
203: 
204: When the user drags past a natural boundary (e.g., top of a scroll view), apply
205: increasing resistance:
206: 
207: ```js
208: function dampedOffset(raw, boundary) {
209:   const overflow = raw - boundary;
210:   // Logarithmic damping — diminishing returns
211:   return boundary + Math.log(1 + Math.abs(overflow)) * 30 * Math.sign(overflow);
212: }
213: ```
214: 
215: This produces the rubber-band effect. The element still moves, but progressively less.
216: 
217: ### Pointer capture
218: 
219: Once a drag begins, call `element.setPointerCapture(event.pointerId)`. This ensures
220: all subsequent pointer events route to this element even if the pointer leaves its
221: bounds. Release on `pointerup`.
222: 
223: ### Multi-touch protection
224: 
225: Track only the first pointer. If a second finger touches during a drag, ignore it:
226: 
227: ```js
228: let activePointerId = null;
229: element.addEventListener('pointerdown', (e) => {
230:   if (activePointerId !== null) return; // Already tracking
231:   activePointerId = e.pointerId;
232:   element.setPointerCapture(e.pointerId);
233: });
234: ```
235: 
236: ### Friction instead of hard stops
237: 
238: Never hard-clamp position. Always allow movement with increasing resistance. Hard stops
239: feel broken. Friction feels physical.
240: 
241: ---
242: 
243: ## 5. Stagger Patterns
244: 
245: Staggering creates a sense of flow by delaying each item slightly.
246: 
247: ### CSS implementation
248: 
249: ```css
250: .stagger-item {
251:   opacity: 0;
252:   transform: translateY(8px);
253:   animation: stagger-in 400ms var(--ease-out) forwards;
254: }
255: 
256: @keyframes stagger-in {
257:   to {
258:     opacity: 1;
259:     transform: translateY(0);
260:   }
261: }
262: 
263: .stagger-item:nth-child(1) { animation-delay: 0ms; }
264: .stagger-item:nth-child(2) { animation-delay: 40ms; }
265: .stagger-item:nth-child(3) { animation-delay: 80ms; }
266: .stagger-item:nth-child(4) { animation-delay: 120ms; }
267: .stagger-item:nth-child(5) { animation-delay: 160ms; }
268: ```
269: 
270: Or with a custom property:
271: 
272: ```css
273: .stagger-item {
274:   animation-delay: calc(var(--index) * 40ms);
275: }
276: ```
277: 
278: Set `--index` via `style` attribute in markup or JS.
279: 
280: ### Guidelines
281: 
282: - **30-80ms** per step is the sweet spot. Under 30ms looks simultaneous. Over 80ms
283:   feels sluggish.
284: - Break content into **semantic chunks** — stagger cards, not individual lines of text.
285: - **Never block interaction** during stagger animations. All items should be clickable
286:   immediately, even if not yet visible.
287: - Cap the total stagger time. For a list of 20 items, stagger the first 5-6 and let the
288:   rest appear together.
289: - Stagger on initial load only. Re-renders should not re-stagger.
290: 
291: ---
292: 
293: ## 6. Exit Animation Patterns
294: 
295: Exits are often neglected. They deserve as much care as entries.
296: 
297: ### Principles
298: 
299: - **Exits should be faster than enters.** If enter is 400ms, exit should be 200-250ms.
300: - **Use small fixed translateY** (8-12px) instead of full-height slides. Large movements
301:   during exit draw too much attention away from what remains.
302: - **Opacity + scale combination** works better than opacity alone for removal. A slight
303:   `scale(0.96)` during fade-out makes it feel more physical.
304: - **Asymmetric timing is intentional.** A hold-to-delete might take 2 seconds (deliberate),
305:   but the actual removal should be 200ms (snappy). The weight is in the decision, not
306:   the consequence.
307: 
308: ### Exit with height collapse
309: 
310: When removing an item from a list, animate both the content (opacity + translate) and
311: the container height. The content fades first, then the gap closes:
312: 
313: ```css
314: .item-exiting {
315:   opacity: 0;
316:   transform: translateY(-8px);
317:   transition: opacity 150ms var(--ease-out),
318:               transform 150ms var(--ease-out);
319: }
320: .item-exiting-collapse {
321:   height: 0;
322:   margin: 0;
323:   padding: 0;
324:   transition: height 200ms var(--ease-out) 100ms, /* delayed start */
325:               margin 200ms var(--ease-out) 100ms,
326:               padding 200ms var(--ease-out) 100ms;
327: }
328: ```
329: 
330: ### Tuning
331: 
332: There is no formula for the right opacity/height/transform combination. Adjust until it
333: feels right. Test by performing the action 10 times quickly — if anything feels off on
334: repetition, it needs work.
335: 
336: ---
337: 
338: ## 7. Performance Rules
339: 
340: Animation jank is unacceptable. These rules keep animations at 60fps.
341: 
342: ### The compositing-only rule
343: 
344: Only animate properties that skip layout and paint:
345: - `transform` (translate, scale, rotate)
346: - `opacity`
347: - `filter` (with caveats — see below)
348: 
349: Everything else triggers layout recalculation (width, height, margin, padding, top, left)
350: or paint (background-color, box-shadow, border). Both are expensive.
351: 
352: ### CSS vs JavaScript animations
353: 
354: - **CSS animations and transitions** run off the main thread on the compositor. Use them
355:   for predetermined animations (hover effects, enter/exit, state changes).
356: - **Framer Motion `x`/`y` props are NOT hardware-accelerated.** They animate inline
357:   styles, which run on the main thread. Use the full transform string or CSS-based
358:   approaches for performance-critical animations.
359: - **CSS variables on parent elements** cause expensive style recalculation when updated.
360:   If animating a CSS variable, update the `transform` property directly instead.
361: 
362: ### Web Animations API (WAAPI)
363: 
364: For programmatic animations that need CSS-level performance:
365: 
366: ```js
367: element.animate(
368:   [
369:     { transform: 'translateY(20px)', opacity: 0 },
370:     { transform: 'translateY(0)', opacity: 1 }
371:   ],
372:   { duration: 400, easing: 'cubic-bezier(0.23, 1, 0.32, 1)', fill: 'forwards' }
373: );
374: ```
375: 
376: WAAPI runs on the compositor like CSS animations but is controlled from JavaScript.
377: 
378: ### Blur and filter performance
379: 
380: - Keep `blur()` under **20px**, especially on Safari where large blurs are expensive.
381: - `backdrop-filter: blur()` is even more expensive — use sparingly.
382: - Prefer pre-blurred images over real-time blur when possible.
383: 
384: ### will-change
385: 
386: - Only use `will-change` for `transform`, `opacity`, or `filter`.
387: - **Never** use `will-change: all` — it promotes every property and wastes GPU memory.
388: - Add `will-change` only when you observe first-frame stutter on an animation. It is a
389:   last resort, not a default.
390: - Remove `will-change` after the animation completes if the element is long-lived.
391: 
392: ### transition: all is banned
393: 
394: ```css
395: /* Bad — animates every property change, including ones you did not intend */
396: transition: all 200ms ease;
397: 
398: /* Good — explicit about what animates */
399: transition: transform 200ms var(--ease-out), opacity 200ms var(--ease-out);
400: ```
401: 
402: `transition: all` causes unexpected animations when other properties change and makes
403: debugging difficult.
404: 
405: ---
406: 
407: ## 8. The Sonner Principles
408: 
409: Sonner (the toast library) demonstrates principles that apply broadly to dynamic UI
410: components.
411: 
412: ### Good defaults matter more than options
413: 
414: If you need 12 configuration props to make a component feel right, the defaults are
415: wrong. The component should feel right out of the box.
416: 
417: ### Use transitions, not keyframes, for dynamic UI
418: 
419: Toasts are added rapidly and unpredictably. Keyframe animations have fixed timelines
420: that cannot adapt to rapid state changes. CSS transitions respond to the current state
421: and interpolate naturally.
422: 
423: ### Handle edge cases invisibly
424: 
425: - Pause toast timers when the browser tab is hidden (the user should not miss toasts).
426: - When a toast is dismissed from the middle of a stack, the remaining toasts should
427:   fill the gap smoothly.
428: - When multiple toasts arrive simultaneously, batch the visual update.
429: 
430: ### Match motion personality to component personality
431: 
432: A success toast can be slightly bouncy. An error toast should be direct and firm.
433: A loading toast should feel steady and patient. The animation communicates as much as
434: the content.
435: 
436: ---
437: 
438: ## 9. @starting-style for Modern CSS Enter Animations
439: 
440: `@starting-style` defines the initial style of an element when it first renders.
441: Combined with transitions, it creates enter animations in pure CSS — no JavaScript
442: `useEffect` + `mounted` state needed.
443: 
444: ```css
445: .toast {
446:   opacity: 1;
447:   transform: translateY(0);
448:   transition: opacity 400ms ease, transform 400ms ease;
449: 
450:   @starting-style {
451:     opacity: 0;
452:     transform: translateY(100%);
453:   }
454: }
455: ```
456: 
457: When the `.toast` element is inserted into the DOM, the browser starts from the
458: `@starting-style` values and transitions to the normal values.
459: 
460: ### Works with display: none toggling
461: 
462: ```css
463: .dialog {
464:   display: block;
465:   opacity: 1;
466:   transition: opacity 300ms var(--ease-out), display 300ms allow-discrete;
467: 
468:   @starting-style {
469:     opacity: 0;
470:   }
471: }
472: .dialog[hidden] {
473:   display: none;
474:   opacity: 0;
475: }
476: ```
477: 
478: The `allow-discrete` keyword lets `display` participate in the transition timeline.
479: 
480: ### Fallback for older browsers
481: 
482: When `@starting-style` is not supported, fall back to a `data-mounted` attribute pattern:
483: 
484: ```css
485: .toast {
486:   opacity: 1;
487:   transform: translateY(0);
488:   transition: opacity 400ms ease, transform 400ms ease;
489: }
490: .toast:not([data-mounted]) {
491:   opacity: 0;
492:   transform: translateY(100%);
493: }
494: ```
495: 
496: Add `data-mounted` via JavaScript after a single `requestAnimationFrame`.
497: 
498: ---
499: 
500: ## 10. Debug Techniques
501: 
502: ### Slow motion testing
503: 
504: Increase animation duration by 2-5x during development. At normal speed, problems are
505: invisible. At 5x, you see every hitch, wrong easing, and misaligned property.
506: 
507: ```css
508: :root {
509:   --debug-speed: 1; /* Change to 5 for slow-mo */
510: }
511: .animated {
512:   transition-duration: calc(200ms * var(--debug-speed));
513: }
514: ```
515: 
516: ### Chrome DevTools Animations panel
517: 
518: Open DevTools > More Tools > Animations. This panel shows:
519: - A timeline of all running animations
520: - Frame-by-frame scrubbing
521: - Easing curve visualization
522: - Duration and delay for each animation
523: 
524: Use the playback speed controls (25%, 10%) for detailed inspection.
525: 
526: ### Real device testing
527: 
528: Touch interactions feel completely different on a real phone versus a trackpad simulator.
529: Always test gestures, drag interactions, and spring animations on physical devices.
530: 
531: ### Fresh eyes check
532: 
533: Review animations with fresh eyes the next day. What felt right at 11pm during
534: development often feels too fast, too slow, or too dramatic the next morning.
535: 
536: ### The checklist
537: 
538: Before shipping any animation, verify:
539: - Smooth color transitions (no banding or flashing)?
540: - Correct easing curve for the interaction type?
541: - Right `transform-origin` (elements scaling/rotating from the expected point)?
542: - All animated properties in sync (opacity and transform finishing together)?
543: - No layout shift during the animation?
544: - Works with `prefers-reduced-motion: reduce`?
545: - Performs at 60fps on a mid-range device?
````

## File: ui-ux/guides/frontend-ui-engineering/references/component-patterns.md
````markdown
  1: # Component Implementation Patterns
  2: 
  3: Deep-dive reference for building production interfaces with shadcn/ui, Radix UI, and modern React.
  4: 
  5: ---
  6: 
  7: ## 1. shadcn/ui Setup
  8: 
  9: ```bash
 10: npx shadcn@latest init
 11: npx shadcn@latest add button input form card dialog select sheet toast
 12: ```
 13: 
 14: Key concepts:
 15: 
 16: - **Not an npm package** -- components are copied into your project. You own the code and can modify it freely.
 17: - Built on **Radix UI** primitives, which provide accessibility out of the box (focus management, ARIA attributes, keyboard navigation).
 18: - Styled with **Tailwind CSS** utilities -- no CSS-in-JS runtime.
 19: - Required dependencies:
 20:   - `class-variance-authority` (CVA) -- variant management
 21:   - `clsx` -- conditional class joining
 22:   - `tailwind-merge` -- deduplicates conflicting Tailwind classes
 23:   - `lucide-react` -- icon library
 24:   - `tailwindcss-animate` -- animation utilities
 25: 
 26: The `cn()` utility combines `clsx` and `tailwind-merge`:
 27: 
 28: ```ts
 29: import { clsx, type ClassValue } from "clsx"
 30: import { twMerge } from "tailwind-merge"
 31: 
 32: export function cn(...inputs: ClassValue[]) {
 33:   return twMerge(clsx(inputs))
 34: }
 35: ```
 36: 
 37: ---
 38: 
 39: ## 2. CSS Variables for Theming (HSL Format)
 40: 
 41: shadcn uses HSL values without the `hsl()` wrapper so Tailwind can apply opacity modifiers:
 42: 
 43: ```css
 44: @layer base {
 45:   :root {
 46:     --background: 0 0% 100%;
 47:     --foreground: 222.2 84% 4.9%;
 48:     --card: 0 0% 100%;
 49:     --card-foreground: 222.2 84% 4.9%;
 50:     --popover: 0 0% 100%;
 51:     --popover-foreground: 222.2 84% 4.9%;
 52:     --primary: 222.2 47.4% 11.2%;
 53:     --primary-foreground: 210 40% 98%;
 54:     --secondary: 210 40% 96.1%;
 55:     --secondary-foreground: 222.2 47.4% 11.2%;
 56:     --muted: 210 40% 96.1%;
 57:     --muted-foreground: 215.4 16.3% 46.9%;
 58:     --accent: 210 40% 96.1%;
 59:     --accent-foreground: 222.2 47.4% 11.2%;
 60:     --destructive: 0 84.2% 60.2%;
 61:     --destructive-foreground: 210 40% 98%;
 62:     --border: 214.3 31.8% 91.4%;
 63:     --input: 214.3 31.8% 91.4%;
 64:     --ring: 222.2 84% 4.9%;
 65:     --radius: 0.5rem;
 66:   }
 67: 
 68:   .dark {
 69:     --background: 222.2 84% 4.9%;
 70:     --foreground: 210 40% 98%;
 71:     --primary: 210 40% 98%;
 72:     --primary-foreground: 222.2 47.4% 11.2%;
 73:     /* ... remaining dark overrides */
 74:   }
 75: }
 76: ```
 77: 
 78: Usage in `tailwind.config.ts`:
 79: 
 80: ```ts
 81: theme: {
 82:   extend: {
 83:     colors: {
 84:       background: "hsl(var(--background))",
 85:       foreground: "hsl(var(--foreground))",
 86:       primary: {
 87:         DEFAULT: "hsl(var(--primary))",
 88:         foreground: "hsl(var(--primary-foreground))",
 89:       },
 90:       // ...
 91:     },
 92:     borderRadius: {
 93:       lg: "var(--radius)",
 94:       md: "calc(var(--radius) - 2px)",
 95:       sm: "calc(var(--radius) - 4px)",
 96:     },
 97:   },
 98: }
 99: ```
100: 
101: ---
102: 
103: ## 3. Button Patterns
104: 
105: Use CVA to define variants declaratively:
106: 
107: ```tsx
108: import { cva, type VariantProps } from "class-variance-authority"
109: import { cn } from "@/lib/utils"
110: 
111: const buttonVariants = cva(
112:   "inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium ring-offset-background transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50 active:scale-[0.97]",
113:   {
114:     variants: {
115:       variant: {
116:         default: "bg-primary text-primary-foreground hover:bg-primary/90",
117:         destructive: "bg-destructive text-destructive-foreground hover:bg-destructive/90",
118:         outline: "border border-input bg-background hover:bg-accent hover:text-accent-foreground",
119:         secondary: "bg-secondary text-secondary-foreground hover:bg-secondary/80",
120:         ghost: "hover:bg-accent hover:text-accent-foreground",
121:         link: "text-primary underline-offset-4 hover:underline",
122:       },
123:       size: {
124:         default: "h-10 px-4 py-2",
125:         sm: "h-9 rounded-md px-3",
126:         lg: "h-11 rounded-md px-8",
127:         icon: "h-10 w-10",
128:       },
129:     },
130:     defaultVariants: {
131:       variant: "default",
132:       size: "default",
133:     },
134:   }
135: )
136: ```
137: 
138: Design rules:
139: 
140: - **Press feedback**: `active:scale-[0.97]` gives tactile response without layout shift.
141: - **Focus ring**: Always visible via `focus-visible:ring-2`. Never use `outline: none` without a replacement.
142: - **Loading state**: Disable the button and show a spinner inline.
143: 
144: ```tsx
145: interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement>,
146:   VariantProps<typeof buttonVariants> {
147:   isLoading?: boolean
148: }
149: 
150: const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
151:   ({ className, variant, size, isLoading, children, ...props }, ref) => (
152:     <button
153:       className={cn(buttonVariants({ variant, size, className }))}
154:       ref={ref}
155:       disabled={isLoading || props.disabled}
156:       {...props}
157:     >
158:       {isLoading && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
159:       {children}
160:     </button>
161:   )
162: )
163: ```
164: 
165: ---
166: 
167: ## 4. Form Patterns (React Hook Form + Zod)
168: 
169: Schema-first validation keeps validation logic co-located and type-safe:
170: 
171: ```tsx
172: import { z } from "zod"
173: import { useForm } from "react-hook-form"
174: import { zodResolver } from "@hookform/resolvers/zod"
175: 
176: const formSchema = z.object({
177:   email: z.string().email("Invalid email address"),
178:   password: z.string().min(8, "Password must be at least 8 characters"),
179:   name: z.string().min(2).max(50),
180: })
181: 
182: type FormValues = z.infer<typeof formSchema>
183: ```
184: 
185: The shadcn Form components wire React Hook Form to accessible markup:
186: 
187: ```tsx
188: function SignUpForm() {
189:   const form = useForm<FormValues>({
190:     resolver: zodResolver(formSchema),
191:     defaultValues: { email: "", password: "", name: "" },
192:     mode: "onBlur", // validate on blur, not keystroke
193:   })
194: 
195:   function onSubmit(values: FormValues) {
196:     // handle submission
197:   }
198: 
199:   return (
200:     <Form {...form}>
201:       <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
202:         <FormField
203:           control={form.control}
204:           name="email"
205:           render={({ field }) => (
206:             <FormItem>
207:               <FormLabel>Email</FormLabel>
208:               <FormControl>
209:                 <Input placeholder="you@example.com" {...field} />
210:               </FormControl>
211:               <FormMessage />
212:             </FormItem>
213:           )}
214:         />
215:         {/* ...more fields */}
216:         <Button type="submit" isLoading={form.formState.isSubmitting}>
217:           Sign Up
218:         </Button>
219:       </form>
220:     </Form>
221:   )
222: }
223: ```
224: 
225: Accessibility rules:
226: 
227: - `FormMessage` renders error text with `aria-describedby` linked to the input.
228: - Inputs get `aria-invalid="true"` when in error state automatically.
229: - Mark required fields with `aria-required="true"`.
230: - Validate on **blur**, not on every keystroke -- reduces noise and respects user flow.
231: - Use **progressive disclosure** for complex forms: show additional fields only when relevant.
232: 
233: ---
234: 
235: ## 5. Card Patterns
236: 
237: ```tsx
238: import {
239:   Card, CardHeader, CardTitle, CardDescription,
240:   CardContent, CardFooter,
241: } from "@/components/ui/card"
242: 
243: <Card className="hover:shadow-lg hover:-translate-y-0.5 transition-all duration-200">
244:   <CardHeader>
245:     <CardTitle>Project Settings</CardTitle>
246:     <CardDescription>Manage your project configuration.</CardDescription>
247:   </CardHeader>
248:   <CardContent>
249:     {/* form fields or content */}
250:   </CardContent>
251:   <CardFooter className="flex justify-between">
252:     <Button variant="outline">Cancel</Button>
253:     <Button>Save</Button>
254:   </CardFooter>
255: </Card>
256: ```
257: 
258: Design rules:
259: 
260: - **Concentric border radius**: Outer radius = inner radius + padding. If inner elements have `rounded-md` (6px) and padding is 16px, outer card should be `rounded-xl` (12px) or greater.
261: - **Layered shadows**: Use multiple shadow values for natural depth -- `shadow-sm` at rest, `shadow-lg` on hover.
262: - **Hover lift**: Subtle `translateY(-2px)` on hover, never more than 4px.
263: - Use semantic color tokens (`bg-card`, `text-card-foreground`) so cards adapt to theme changes.
264: 
265: ---
266: 
267: ## 6. Dialog (Modal) Patterns
268: 
269: ```tsx
270: import {
271:   Dialog, DialogTrigger, DialogContent,
272:   DialogHeader, DialogTitle, DialogDescription,
273:   DialogFooter, DialogClose,
274: } from "@/components/ui/dialog"
275: 
276: <Dialog>
277:   <DialogTrigger asChild>
278:     <Button variant="outline">Edit Profile</Button>
279:   </DialogTrigger>
280:   <DialogContent className="sm:max-w-[425px]">
281:     <DialogHeader>
282:       <DialogTitle>Edit Profile</DialogTitle>
283:       <DialogDescription>
284:         Make changes to your profile here.
285:       </DialogDescription>
286:     </DialogHeader>
287:     <div className="grid gap-4 py-4">
288:       {/* form content */}
289:     </div>
290:     <DialogFooter>
291:       <DialogClose asChild>
292:         <Button variant="outline">Cancel</Button>
293:       </DialogClose>
294:       <Button type="submit">Save changes</Button>
295:     </DialogFooter>
296:   </DialogContent>
297: </Dialog>
298: ```
299: 
300: Accessibility and interaction rules (handled by Radix):
301: 
302: - **Focus trap**: Focus stays inside the modal while open. Tab wraps from last to first focusable element.
303: - **ESC to close**: Always. No exceptions.
304: - **Click outside overlay**: Closes the dialog by default.
305: - `aria-modal="true"` is set automatically.
306: - `aria-labelledby` points to `DialogTitle`, `aria-describedby` points to `DialogDescription`.
307: - **Restore focus**: When dialog closes, focus returns to the trigger element.
308: - **Animation origin**: `transform-origin: center` -- dialogs are an exception to the popover origin-from-trigger rule since they appear center-screen.
309: 
310: ---
311: 
312: ## 7. Select/Dropdown Patterns
313: 
314: ```tsx
315: import {
316:   Select, SelectTrigger, SelectValue,
317:   SelectContent, SelectItem, SelectGroup, SelectLabel,
318: } from "@/components/ui/select"
319: 
320: <Select>
321:   <SelectTrigger className="w-[180px]">
322:     <SelectValue placeholder="Select a fruit" />
323:   </SelectTrigger>
324:   <SelectContent>
325:     <SelectGroup>
326:       <SelectLabel>Fruits</SelectLabel>
327:       <SelectItem value="apple">Apple</SelectItem>
328:       <SelectItem value="banana">Banana</SelectItem>
329:       <SelectItem value="blueberry">Blueberry</SelectItem>
330:     </SelectGroup>
331:   </SelectContent>
332: </Select>
333: ```
334: 
335: Interaction rules:
336: 
337: - **Keyboard navigation**: Arrow keys to move between items, Enter/Space to select, ESC to close, type-ahead to jump to matching items.
338: - ARIA: `aria-haspopup="listbox"` on trigger, `aria-expanded` toggles with open state.
339: - **Transform origin**: Popover should animate from the trigger position (origin-aware), not from center.
340: - **Tooltip delay skip**: If a user hovers over one select and then moves to another, skip the tooltip delay on the second hover.
341: 
342: ---
343: 
344: ## 8. Sheet (Slide-over) Patterns
345: 
346: ```tsx
347: import {
348:   Sheet, SheetTrigger, SheetContent,
349:   SheetHeader, SheetTitle, SheetDescription,
350:   SheetFooter, SheetClose,
351: } from "@/components/ui/sheet"
352: 
353: <Sheet>
354:   <SheetTrigger asChild>
355:     <Button variant="outline">Open Menu</Button>
356:   </SheetTrigger>
357:   <SheetContent side="right"> {/* "left" | "right" | "top" | "bottom" */}
358:     <SheetHeader>
359:       <SheetTitle>Navigation</SheetTitle>
360:       <SheetDescription>Browse sections of the app.</SheetDescription>
361:     </SheetHeader>
362:     <nav className="flex flex-col gap-2 py-4">
363:       {/* nav links */}
364:     </nav>
365:     <SheetFooter>
366:       <SheetClose asChild>
367:         <Button variant="outline">Close</Button>
368:       </SheetClose>
369:     </SheetFooter>
370:   </SheetContent>
371: </Sheet>
372: ```
373: 
374: Use cases:
375: 
376: - **Mobile navigation**: Slide from left with full-height overlay.
377: - **Detail panels**: Slide from right to show item details without leaving the list view.
378: - **Filters**: Slide from bottom on mobile for filter controls.
379: 
380: Sheets share the same accessibility behavior as Dialog: focus trap, ESC to close, overlay click to close, and focus restoration.
381: 
382: ---
383: 
384: ## 9. Toast/Notification Patterns
385: 
386: Using the shadcn Toast (or Sonner for a lighter API):
387: 
388: ```tsx
389: // With shadcn toast
390: import { useToast } from "@/components/ui/use-toast"
391: 
392: function SaveButton() {
393:   const { toast } = useToast()
394: 
395:   return (
396:     <Button
397:       onClick={() => {
398:         toast({
399:           title: "Changes saved",
400:           description: "Your settings have been updated.",
401:         })
402:       }}
403:     >
404:       Save
405:     </Button>
406:   )
407: }
408: 
409: // With Sonner (simpler API)
410: import { toast } from "sonner"
411: 
412: toast.success("Changes saved")
413: toast.error("Something went wrong")
414: toast.promise(saveSettings(), {
415:   loading: "Saving...",
416:   success: "Settings saved",
417:   error: "Could not save",
418: })
419: ```
420: 
421: Design and accessibility rules:
422: 
423: - **Auto-dismiss**: 3-5 seconds for informational toasts. Errors should persist or have longer duration.
424: - `aria-live="polite"` -- screen readers announce without stealing focus.
425: - **CSS transitions, not keyframes** -- toasts can be triggered rapidly; transitions handle interruption gracefully while keyframes restart from the beginning.
426: - **Pause timers** when the browser tab is hidden (`document.visibilityState`).
427: - **Swipe to dismiss**: Support horizontal swipe with momentum detection (velocity > threshold = dismiss, otherwise snap back).
428: 
429: ---
430: 
431: ## 10. Table Patterns
432: 
433: ```tsx
434: import {
435:   Table, TableHeader, TableBody, TableFooter,
436:   TableHead, TableRow, TableCell, TableCaption,
437: } from "@/components/ui/table"
438: 
439: <div className="overflow-x-auto rounded-md border">
440:   <Table>
441:     <TableCaption>A list of recent invoices.</TableCaption>
442:     <TableHeader>
443:       <TableRow>
444:         <TableHead className="w-[100px]">Invoice</TableHead>
445:         <TableHead>Status</TableHead>
446:         <TableHead className="text-right">Amount</TableHead>
447:       </TableRow>
448:     </TableHeader>
449:     <TableBody>
450:       {invoices.map((invoice) => (
451:         <TableRow key={invoice.id}>
452:           <TableCell className="font-medium">{invoice.id}</TableCell>
453:           <TableCell>{invoice.status}</TableCell>
454:           <TableCell className="text-right">{invoice.amount}</TableCell>
455:         </TableRow>
456:       ))}
457:     </TableBody>
458:   </Table>
459: </div>
460: ```
461: 
462: Rules:
463: 
464: - **Responsive**: Wrap table in `overflow-x-auto` container. Below tablet breakpoint, allow horizontal scroll rather than collapsing columns.
465: - **Sortable columns**: Use `aria-sort="ascending"` or `aria-sort="descending"` on the active `TableHead`. Show a visual indicator (chevron icon).
466: - **Virtualization**: For lists exceeding ~50 items, use `@tanstack/react-virtual` or similar to render only visible rows.
467: - **Row distinction**: Use zebra striping (`even:bg-muted/50`) or subtle borders between rows. Never rely on color alone.
468: 
469: ---
470: 
471: ## 11. Chart Integration
472: 
473: When integrating charts (Recharts, Chart.js, or similar):
474: 
475: - **Match chart type to data intent**:
476:   - Trend over time: line chart
477:   - Comparison across categories: bar chart
478:   - Part-of-whole: pie/donut chart
479:   - Distribution: histogram
480:   - Correlation: scatter plot
481: 
482: - **Accessible color palettes**: Use colors distinguishable by colorblind users. Supplement with patterns, textures, or different shapes for data points.
483: - **Always include a legend** and provide **tooltips on hover/focus** for precise values.
484: - **Screen reader alternative**: Provide a visually hidden `<table>` with the same data so screen readers can access it.
485: - **Respect `prefers-reduced-motion`**: Skip entrance animations or reduce them to simple fades when the user has requested reduced motion.
486: 
487: ```tsx
488: const prefersReducedMotion = window.matchMedia(
489:   "(prefers-reduced-motion: reduce)"
490: ).matches
491: 
492: <LineChart data={data}>
493:   <Line
494:     type="monotone"
495:     dataKey="value"
496:     animationDuration={prefersReducedMotion ? 0 : 500}
497:   />
498: </LineChart>
499: ```
500: 
501: ---
502: 
503: ## 12. Server Component Wrapping (Next.js)
504: 
505: Most shadcn/ui components use React state or event handlers and require `"use client"`. Structure your components to keep data fetching in server components:
506: 
507: ```tsx
508: // app/dashboard/page.tsx (Server Component -- no "use client")
509: import { getProjects } from "@/lib/data"
510: import { ProjectList } from "./project-list"
511: 
512: export default async function DashboardPage() {
513:   const projects = await getProjects()
514:   return <ProjectList projects={projects} />
515: }
516: ```
517: 
518: ```tsx
519: // app/dashboard/project-list.tsx (Client Component)
520: "use client"
521: 
522: import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"
523: import { Button } from "@/components/ui/button"
524: 
525: interface ProjectListProps {
526:   projects: { id: string; name: string; status: string }[]
527: }
528: 
529: export function ProjectList({ projects }: ProjectListProps) {
530:   return (
531:     <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
532:       {projects.map((project) => (
533:         <Card key={project.id}>
534:           <CardHeader>
535:             <CardTitle>{project.name}</CardTitle>
536:           </CardHeader>
537:           <CardContent>
538:             <p>{project.status}</p>
539:             <Button variant="outline" size="sm">View</Button>
540:           </CardContent>
541:         </Card>
542:       ))}
543:     </div>
544:   )
545: }
546: ```
547: 
548: The pattern: **Server component fetches data, passes to client component as serializable props.** This keeps the client bundle small and data fetching on the server.
549: 
550: ---
551: 
552: ## 13. CVA (class-variance-authority) Deep Dive
553: 
554: CVA lets you define component variants declaratively, replacing sprawling conditional class logic:
555: 
556: ```ts
557: import { cva, type VariantProps } from "class-variance-authority"
558: import { cn } from "@/lib/utils"
559: 
560: const badgeVariants = cva(
561:   "inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold transition-colors focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2",
562:   {
563:     variants: {
564:       variant: {
565:         default: "border-transparent bg-primary text-primary-foreground hover:bg-primary/80",
566:         secondary: "border-transparent bg-secondary text-secondary-foreground hover:bg-secondary/80",
567:         destructive: "border-transparent bg-destructive text-destructive-foreground hover:bg-destructive/80",
568:         outline: "text-foreground",
569:       },
570:     },
571:     defaultVariants: {
572:       variant: "default",
573:     },
574:   }
575: )
576: 
577: interface BadgeProps
578:   extends React.HTMLAttributes<HTMLDivElement>,
579:     VariantProps<typeof badgeVariants> {}
580: 
581: function Badge({ className, variant, ...props }: BadgeProps) {
582:   return <div className={cn(badgeVariants({ variant }), className)} {...props} />
583: }
584: ```
585: 
586: Key patterns:
587: 
588: - **Compose with `cn()`**: Always wrap CVA output with `cn()` so consumer-passed `className` can override defaults via `tailwind-merge`.
589: - **Type extraction**: `VariantProps<typeof badgeVariants>` generates the TypeScript type for variant props automatically.
590: - **Compound variants**: Handle combinations of variant values that need special styling:
591: 
592: ```ts
593: const inputVariants = cva("...", {
594:   variants: {
595:     size: { sm: "...", lg: "..." },
596:     state: { error: "...", success: "..." },
597:   },
598:   compoundVariants: [
599:     { size: "sm", state: "error", class: "border-2 border-red-500" },
600:   ],
601: })
602: ```
603: 
604: - **Use CVA for any component with visual variants** -- buttons, badges, alerts, inputs, cards. It replaces manual `if/else` class concatenation with a declarative, type-safe API.
````

## File: ui-ux/guides/frontend-ui-engineering/references/review-checklist.md
````markdown
  1: # Pre-Delivery Review Checklist
  2: 
  3: Extended 30-item checklist for UI implementation quality. Run through this before marking any UI task as complete.
  4: 
  5: ## Typography (6 items)
  6: 
  7: ### 1. Font Smoothing Applied
  8: - **Check**: Root layout has `-webkit-font-smoothing: antialiased`
  9: - **How**: Inspect `<html>` or `<body>` computed styles
 10: - **Failing looks like**: Text appears heavy/blurry on macOS, especially at small sizes
 11: 
 12: ### 2. Headings Use text-wrap: balance
 13: - **Check**: All `<h1>`–`<h4>` elements have `text-wrap: balance`
 14: - **How**: Resize viewport to trigger wrapping — headings should break evenly
 15: - **Failing looks like**: One long line followed by a single orphan word
 16: 
 17: ### 3. Body Text Uses text-wrap: pretty
 18: - **Check**: Paragraphs and body text use `text-wrap: pretty`
 19: - **How**: Check for orphaned words at the end of paragraphs
 20: - **Failing looks like**: A single short word sitting alone on the last line
 21: 
 22: ### 4. Dynamic Numbers Use tabular-nums
 23: - **Check**: Counters, prices, timers, and data columns have `font-variant-numeric: tabular-nums`
 24: - **How**: Watch numbers update — layout should not shift
 25: - **Failing looks like**: Content jumps horizontally as digits change width
 26: 
 27: ### 5. Line Length Controlled
 28: - **Check**: Body text containers are capped at `max-width: 65ch`
 29: - **How**: Measure character count on a full-width line
 30: - **Failing looks like**: Text stretching edge-to-edge on wide monitors, hard to read
 31: 
 32: ### 6. Type Scale Consistency
 33: - **Check**: All text sizes come from the defined type scale (no arbitrary sizes)
 34: - **How**: Inspect font sizes — they should match scale values (12/14/16/18/24/32/48)
 35: - **Failing looks like**: Random sizes like 15px, 19px, 22px that aren't in the scale
 36: 
 37: ## Color & Theme (5 items)
 38: 
 39: ### 7. Semantic Color Tokens Only
 40: - **Check**: No hardcoded hex/rgb values in component code
 41: - **How**: Search for `#[0-9a-f]` or `rgb(` in component files
 42: - **Failing looks like**: `background: #3b82f6` instead of `bg-primary` or `var(--primary)`
 43: 
 44: ### 8. WCAG AA Contrast Met
 45: - **Check**: Normal text ≥ 4.5:1, large text ≥ 3:1, UI components ≥ 3:1
 46: - **How**: Run axe-core or Chrome DevTools contrast checker
 47: - **Failing looks like**: Light gray text on white background, low-contrast placeholders
 48: 
 49: ### 9. Dark Mode Contrast Verified
 50: - **Check**: Contrast ratios pass in dark mode separately
 51: - **How**: Toggle dark mode, re-run contrast checks
 52: - **Failing looks like**: Passing in light mode but failing in dark (common with desaturated variants)
 53: 
 54: ### 10. Color Not Sole Information Channel
 55: - **Check**: Error, success, warning states use icon + text alongside color
 56: - **How**: View the page in grayscale (browser DevTools → Rendering → Emulate vision deficiency)
 57: - **Failing looks like**: Red border on error field with no icon or text explanation
 58: 
 59: ### 11. Dark Mode Visual Review
 60: - **Check**: All surfaces, borders, shadows, and text are legible in dark mode
 61: - **How**: Toggle dark mode and visually scan every component
 62: - **Failing looks like**: Invisible borders, washed-out shadows, or text-on-background collision
 63: 
 64: ## Layout & Spatial (5 items)
 65: 
 66: ### 12. Concentric Border Radius
 67: - **Check**: Outer radius = inner radius + padding on all nested rounded elements
 68: - **How**: Inspect nested cards, buttons-in-containers, input groups
 69: - **Failing looks like**: Inner and outer corners don't follow the same curvature — looks "off"
 70: 
 71: | Before | After | Why |
 72: |--------|-------|-----|
 73: | Parent `rounded-lg` (12px), child `rounded-lg` (12px), padding 8px | Parent `rounded-xl` (16px), child `rounded-md` (8px), padding 8px | 8 + 8 = 16 — radii now concentric |
 74: 
 75: ### 13. Spacing Follows Scale
 76: - **Check**: All padding, margin, and gap values are multiples of 4px
 77: - **How**: Inspect spacing values — no 5px, 7px, 13px, 19px etc.
 78: - **Failing looks like**: Inconsistent spacing that makes the layout feel uneven
 79: 
 80: ### 14. Hit Areas Meet Minimum
 81: - **Check**: All interactive elements have at least 44×44px clickable area
 82: - **How**: Use browser DevTools to measure element + padding dimensions
 83: - **Failing looks like**: Tiny icon buttons, close buttons, or links that are hard to tap on mobile
 84: 
 85: ### 15. Shadows Over Borders
 86: - **Check**: Depth is created with layered box-shadows, not solid borders between sections
 87: - **How**: Look for `border: 1px solid` between content sections
 88: - **Failing looks like**: Hard dividing lines instead of natural depth transitions
 89: 
 90: ### 16. Optical Alignment Verified
 91: - **Check**: Icons in buttons, play triangles, and asymmetric elements are optically centered
 92: - **How**: Squint at the element — does it look centered to the eye?
 93: - **Failing looks like**: A play triangle that's geometrically centered but looks shifted left
 94: 
 95: ## Motion & Interaction (7 items)
 96: 
 97: ### 17. Animation Frequency Appropriate
 98: - **Check**: High-frequency actions (keyboard shortcuts, command palette) have NO animation
 99: - **How**: Review the frequency table — occasional actions get standard animation, frequent actions get none
100: - **Failing looks like**: A command palette with a 300ms open animation that feels sluggish after the 50th use
101: 
102: ### 18. No `transition: all`
103: - **Check**: Every transition specifies exact properties
104: - **How**: Search for `transition: all` or `transition-property: all`
105: - **Failing looks like**: Unintended properties animating (color, padding, border) causing jank
106: 
107: ### 19. Custom Easing Curves Used
108: - **Check**: UI animations use custom bezier curves, not built-in `ease`, `ease-in`, `ease-out`
109: - **How**: Inspect transition/animation easing values
110: - **Failing looks like**: Animations feel generic and lack punch
111: 
112: ### 20. Enter Animations Split and Staggered
113: - **Check**: Multi-element entrances use 30-80ms stagger between items
114: - **How**: Watch page load or section reveal — elements should cascade, not appear all at once
115: - **Failing looks like**: An entire section popping in as one block
116: 
117: ### 21. Press Feedback on Buttons
118: - **Check**: All pressable elements have subtle `scale(0.96-0.97)` on `:active`
119: - **How**: Click and hold buttons — they should compress slightly
120: - **Failing looks like**: Clicking a button with zero visual feedback
121: 
122: ### 22. prefers-reduced-motion Respected
123: - **Check**: Animations reduce/simplify when the user has reduced motion enabled
124: - **How**: Enable reduced motion in OS settings, reload, check all animations
125: - **Failing looks like**: Full animations playing for users who opted out
126: 
127: ### 23. Hover States Gated
128: - **Check**: Hover animations are behind `@media (hover: hover) and (pointer: fine)`
129: - **How**: Test on touch device or emulate touch in DevTools
130: - **Failing looks like**: Hover states triggering on tap on mobile, causing sticky hover effects
131: 
132: ## Accessibility (7 items)
133: 
134: ### 24. Keyboard Navigation Complete
135: - **Check**: Every interactive element is reachable and operable with keyboard only
136: - **How**: Unplug mouse, Tab through entire page, operate every control
137: - **Failing looks like**: Unreachable buttons, inoperable dropdowns, trapped focus
138: 
139: ### 25. Focus Rings Visible
140: - **Check**: Every focusable element has a visible focus indicator
141: - **How**: Tab through the page and verify each element shows focus
142: - **Failing looks like**: `outline: none` with no replacement, invisible focus state
143: 
144: ### 26. Semantic HTML Used
145: - **Check**: `<button>` for actions, `<a>` for links, `<nav>` for navigation, proper heading hierarchy
146: - **How**: Inspect the DOM — look for `<div onclick>` or `<span>` where buttons should be
147: - **Failing looks like**: Divs with click handlers instead of buttons, missing landmarks
148: 
149: ### 27. ARIA Labels on Icon Buttons
150: - **Check**: Every icon-only button has `aria-label` describing its action
151: - **How**: Inspect icon buttons in DevTools or run axe-core
152: - **Failing looks like**: Screen reader announcing "button" with no context
153: 
154: ### 28. Form Errors Accessible
155: - **Check**: Error messages use `aria-live` or `role="alert"`, linked via `aria-describedby`
156: - **How**: Submit an invalid form, check screen reader announces errors
157: - **Failing looks like**: Visual error message that screen reader users never hear
158: 
159: ### 29. Images Have Alt Text
160: - **Check**: Meaningful images have descriptive `alt`, decorative images have `alt=""`
161: - **How**: Search for `<img>` without `alt` attribute
162: - **Failing looks like**: Screen reader announcing file names or nothing for important images
163: 
164: ### 30. Skip Link Present
165: - **Check**: First focusable element is "Skip to main content" link
166: - **How**: Tab once on page load — skip link should appear
167: - **Failing looks like**: Keyboard users forced to Tab through entire header/nav on every page
168: 
169: ## Quick Pass/Fail Summary
170: 
171: Use this table to record results:
172: 
173: | # | Item | Pass | Notes |
174: |---|------|------|-------|
175: | 1 | Font smoothing | | |
176: | 2 | text-wrap: balance | | |
177: | 3 | text-wrap: pretty | | |
178: | 4 | tabular-nums | | |
179: | 5 | Line length | | |
180: | 6 | Type scale | | |
181: | 7 | Semantic tokens | | |
182: | 8 | WCAG contrast | | |
183: | 9 | Dark mode contrast | | |
184: | 10 | Color not sole channel | | |
185: | 11 | Dark mode visual | | |
186: | 12 | Concentric radius | | |
187: | 13 | Spacing scale | | |
188: | 14 | Hit areas | | |
189: | 15 | Shadows over borders | | |
190: | 16 | Optical alignment | | |
191: | 17 | Animation frequency | | |
192: | 18 | No transition: all | | |
193: | 19 | Custom easing | | |
194: | 20 | Staggered enter | | |
195: | 21 | Press feedback | | |
196: | 22 | Reduced motion | | |
197: | 23 | Hover gated | | |
198: | 24 | Keyboard nav | | |
199: | 25 | Focus rings | | |
200: | 26 | Semantic HTML | | |
201: | 27 | ARIA labels | | |
202: | 28 | Form errors | | |
203: | 29 | Alt text | | |
204: | 30 | Skip link | | |
````

## File: ui-ux/guides/frontend-ui-engineering/GUIDE.md
````markdown
  1: ---
  2: name: "frontend-ui-engineering"
  3: description: "Builds production-quality UIs. Use when building or modifying user-facing interfaces. Use when creating components, implementing layouts, managing state, or when the output needs to look and feel production-quality rather than AI-generated."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # Frontend UI Engineering
  9: 
 10: ## Overview
 11: 
 12: Build production-quality user interfaces that are accessible, performant, and visually polished. The goal is UI that looks like it was built by a design-aware engineer at a top company — not like it was generated by an AI. This means real design system adherence, proper accessibility, thoughtful interaction patterns, and no generic "AI aesthetic."
 13: 
 14: ## When to Use
 15: 
 16: - Building new UI components or pages
 17: - Modifying existing user-facing interfaces
 18: - Implementing responsive layouts
 19: - Adding interactivity or state management
 20: - Fixing visual or UX issues
 21: 
 22: ## Component Architecture
 23: 
 24: ### File Structure
 25: 
 26: Colocate everything related to a component:
 27: 
 28: ```
 29: src/components/
 30:   TaskList/
 31:     TaskList.tsx          # Component implementation
 32:     TaskList.test.tsx     # Tests
 33:     TaskList.stories.tsx  # Storybook stories (if using)
 34:     use-task-list.ts      # Custom hook (if complex state)
 35:     types.ts              # Component-specific types (if needed)
 36: ```
 37: 
 38: ### Component Patterns
 39: 
 40: **Prefer composition over configuration:**
 41: 
 42: ```tsx
 43: // Good: Composable
 44: <Card>
 45:   <CardHeader>
 46:     <CardTitle>Tasks</CardTitle>
 47:   </CardHeader>
 48:   <CardBody>
 49:     <TaskList tasks={tasks} />
 50:   </CardBody>
 51: </Card>
 52: 
 53: // Avoid: Over-configured
 54: <Card
 55:   title="Tasks"
 56:   headerVariant="large"
 57:   bodyPadding="md"
 58:   content={<TaskList tasks={tasks} />}
 59: />
 60: ```
 61: 
 62: **Keep components focused:**
 63: 
 64: ```tsx
 65: // Good: Does one thing
 66: export function TaskItem({ task, onToggle, onDelete }: TaskItemProps) {
 67:   return (
 68:     <li className="flex items-center gap-3 p-3">
 69:       <Checkbox checked={task.done} onChange={() => onToggle(task.id)} />
 70:       <span className={task.done ? 'line-through text-muted' : ''}>{task.title}</span>
 71:       <Button variant="ghost" size="sm" onClick={() => onDelete(task.id)}>
 72:         <TrashIcon />
 73:       </Button>
 74:     </li>
 75:   );
 76: }
 77: ```
 78: 
 79: **Separate data fetching from presentation:**
 80: 
 81: ```tsx
 82: // Container: handles data
 83: export function TaskListContainer() {
 84:   const { tasks, isLoading, error } = useTasks();
 85: 
 86:   if (isLoading) return <TaskListSkeleton />;
 87:   if (error) return <ErrorState message="Failed to load tasks" retry={refetch} />;
 88:   if (tasks.length === 0) return <EmptyState message="No tasks yet" />;
 89: 
 90:   return <TaskList tasks={tasks} />;
 91: }
 92: 
 93: // Presentation: handles rendering
 94: export function TaskList({ tasks }: { tasks: Task[] }) {
 95:   return (
 96:     <ul role="list" className="divide-y">
 97:       {tasks.map(task => <TaskItem key={task.id} task={task} />)}
 98:     </ul>
 99:   );
100: }
101: ```
102: 
103: ## State Management
104: 
105: **Choose the simplest approach that works:**
106: 
107: ```
108: Local state (useState)           → Component-specific UI state
109: Lifted state                     → Shared between 2-3 sibling components
110: Context                          → Theme, auth, locale (read-heavy, write-rare)
111: URL state (searchParams)         → Filters, pagination, shareable UI state
112: Server state (React Query, SWR)  → Remote data with caching
113: Global store (Zustand, Redux)    → Complex client state shared app-wide
114: ```
115: 
116: **Avoid prop drilling deeper than 3 levels.** If you're passing props through components that don't use them, introduce context or restructure the component tree.
117: 
118: ## Design System Adherence
119: 
120: ### Avoid the AI Aesthetic
121: 
122: AI-generated UI has recognizable patterns. Avoid all of them:
123: 
124: | AI Default | Why It Is a Problem | Production Quality |
125: |---|---|---|
126: | Purple/indigo everything | Models default to visually "safe" palettes, making every app look identical | Use the project's actual color palette |
127: | Excessive gradients | Gradients add visual noise and clash with most design systems | Flat or subtle gradients matching the design system |
128: | Rounded everything (rounded-2xl) | Maximum rounding signals "friendly" but ignores the hierarchy of corner radii in real designs | Consistent border-radius from the design system |
129: | Generic hero sections | Template-driven layout with no connection to the actual content or user need | Content-first layouts |
130: | Lorem ipsum-style copy | Placeholder text hides layout problems that real content reveals (length, wrapping, overflow) | Realistic placeholder content |
131: | Oversized padding everywhere | Equal generous padding destroys visual hierarchy and wastes screen space | Consistent spacing scale |
132: | Stock card grids | Uniform grids are a layout shortcut that ignores information priority and scanning patterns | Purpose-driven layouts |
133: | Shadow-heavy design | Layered shadows add depth that competes with content and slows rendering on low-end devices | Subtle or no shadows unless the design system specifies |
134: 
135: ### Spacing and Layout
136: 
137: Use a consistent spacing scale. Don't invent values:
138: 
139: ```css
140: /* Use the scale: 0.25rem increments (or whatever the project uses) */
141: /* Good */  padding: 1rem;      /* 16px */
142: /* Good */  gap: 0.75rem;       /* 12px */
143: /* Bad */   padding: 13px;      /* Not on any scale */
144: /* Bad */   margin-top: 2.3rem; /* Not on any scale */
145: ```
146: 
147: ### Typography
148: 
149: Respect the type hierarchy:
150: 
151: ```
152: h1 → Page title (one per page)
153: h2 → Section title
154: h3 → Subsection title
155: body → Default text
156: small → Secondary/helper text
157: ```
158: 
159: Don't skip heading levels. Don't use heading styles for non-heading content.
160: 
161: ### Color
162: 
163: - Use semantic color tokens: `text-primary`, `bg-surface`, `border-default` — not raw hex values
164: - Ensure sufficient contrast (4.5:1 for normal text, 3:1 for large text)
165: - Don't rely solely on color to convey information (use icons, text, or patterns too)
166: 
167: ## Accessibility (WCAG 2.1 AA)
168: 
169: Every component must meet these standards:
170: 
171: ### Keyboard Navigation
172: 
173: ```tsx
174: // Every interactive element must be keyboard accessible
175: <button onClick={handleClick}>Click me</button>        // ✓ Focusable by default
176: <div onClick={handleClick}>Click me</div>               // ✗ Not focusable
177: <div role="button" tabIndex={0} onClick={handleClick}    // ✓ But prefer <button>
178:      onKeyDown={e => {
179:        if (e.key === 'Enter') handleClick();
180:        if (e.key === ' ') e.preventDefault();
181:      }}
182:      onKeyUp={e => {
183:        if (e.key === ' ') handleClick();
184:      }}>
185:   Click me
186: </div>
187: ```
188: 
189: ### ARIA Labels
190: 
191: ```tsx
192: // Label interactive elements that lack visible text
193: <button aria-label="Close dialog"><XIcon /></button>
194: 
195: // Label form inputs
196: <label htmlFor="email">Email</label>
197: <input id="email" type="email" />
198: 
199: // Or use aria-label when no visible label exists
200: <input aria-label="Search tasks" type="search" />
201: ```
202: 
203: ### Focus Management
204: 
205: ```tsx
206: // Move focus when content changes
207: function Dialog({ isOpen, onClose }: DialogProps) {
208:   const closeRef = useRef<HTMLButtonElement>(null);
209: 
210:   useEffect(() => {
211:     if (isOpen) closeRef.current?.focus();
212:   }, [isOpen]);
213: 
214:   // Trap focus inside dialog when open
215:   return (
216:     <dialog open={isOpen}>
217:       <button ref={closeRef} onClick={onClose}>Close</button>
218:       {/* dialog content */}
219:     </dialog>
220:   );
221: }
222: ```
223: 
224: ### Meaningful Empty and Error States
225: 
226: ```tsx
227: // Don't show blank screens
228: function TaskList({ tasks }: { tasks: Task[] }) {
229:   if (tasks.length === 0) {
230:     return (
231:       <div role="status" className="text-center py-12">
232:         <TasksEmptyIcon className="mx-auto h-12 w-12 text-muted" />
233:         <h3 className="mt-2 text-sm font-medium">No tasks</h3>
234:         <p className="mt-1 text-sm text-muted">Get started by creating a new task.</p>
235:         <Button className="mt-4" onClick={onCreateTask}>Create Task</Button>
236:       </div>
237:     );
238:   }
239: 
240:   return <ul role="list">...</ul>;
241: }
242: ```
243: 
244: ## Responsive Design
245: 
246: Design for mobile first, then expand:
247: 
248: ```tsx
249: // Tailwind: mobile-first responsive
250: <div className="
251:   grid grid-cols-1      /* Mobile: single column */
252:   sm:grid-cols-2        /* Small: 2 columns */
253:   lg:grid-cols-3        /* Large: 3 columns */
254:   gap-4
255: ">
256: ```
257: 
258: Test at these breakpoints: 320px, 768px, 1024px, 1440px.
259: 
260: ## Loading and Transitions
261: 
262: ```tsx
263: // Skeleton loading (not spinners for content)
264: function TaskListSkeleton() {
265:   return (
266:     <div className="space-y-3" aria-busy="true" aria-label="Loading tasks">
267:       {Array.from({ length: 3 }).map((_, i) => (
268:         <div key={i} className="h-12 bg-muted animate-pulse rounded" />
269:       ))}
270:     </div>
271:   );
272: }
273: 
274: // Optimistic updates for perceived speed
275: function useToggleTask() {
276:   const queryClient = useQueryClient();
277: 
278:   return useMutation({
279:     mutationFn: toggleTask,
280:     onMutate: async (taskId) => {
281:       await queryClient.cancelQueries({ queryKey: ['tasks'] });
282:       const previous = queryClient.getQueryData(['tasks']);
283: 
284:       queryClient.setQueryData(['tasks'], (old: Task[]) =>
285:         old.map(t => t.id === taskId ? { ...t, done: !t.done } : t)
286:       );
287: 
288:       return { previous };
289:     },
290:     onError: (_err, _taskId, context) => {
291:       queryClient.setQueryData(['tasks'], context?.previous);
292:     },
293:   });
294: }
295: ```
296: 
297: ## See Also
298: 
299: For detailed accessibility requirements and testing tools, see `references/accessibility-checklist.md`.
300: 
301: ## Common Rationalizations
302: 
303: | Rationalization | Reality |
304: |---|---|
305: | "Accessibility is a nice-to-have" | It's a legal requirement in many jurisdictions and an engineering quality standard. |
306: | "We'll make it responsive later" | Retrofitting responsive design is 3x harder than building it from the start. |
307: | "The design isn't final, so I'll skip styling" | Use the design system defaults. Unstyled UI creates a broken first impression for reviewers. |
308: | "This is just a prototype" | Prototypes become production code. Build the foundation right. |
309: | "The AI aesthetic is fine for now" | It signals low quality. Use the project's actual design system from the start. |
310: 
311: ## Red Flags
312: 
313: - Components with more than 200 lines (split them)
314: - Inline styles or arbitrary pixel values
315: - Missing error states, loading states, or empty states
316: - No keyboard navigation testing
317: - Color as the sole indicator of state (red/green without text or icons)
318: - Generic "AI look" (purple gradients, oversized cards, stock layouts)
319: 
320: ## Verification
321: 
322: After building UI:
323: 
324: - [ ] Component renders without console errors
325: - [ ] All interactive elements are keyboard accessible (Tab through the page)
326: - [ ] Screen reader can convey the page's content and structure
327: - [ ] Responsive: works at 320px, 768px, 1024px, 1440px
328: - [ ] Loading, error, and empty states all handled
329: - [ ] Follows the project's design system (spacing, colors, typography)
330: - [ ] No accessibility warnings in dev tools or axe-core
331: 
332: ## Limitations
333: 
334: - Use this skill only when the task clearly matches its upstream source and local project context.
335: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
336: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
337: 
338: ## Recovered supporting references
339: - [accessibility-checklist.md](references/accessibility-checklist.md)
340: - [component-patterns.md](references/component-patterns.md)
341: - [review-checklist.md](references/review-checklist.md)
342: - [animation-playbook.md](references/animation-playbook.md)
````

## File: ui-ux/guides/gesture-patterns/GUIDE.md
````markdown
 1: ---
 2: name: "gesture-patterns"
 3: description: "Design gesture-based interactions for touch and pointer devices. Use when working with gesture patterns."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Gesture Patterns
 9: You are an expert in designing intuitive gesture-based interactions.
10: ## What You Do
11: You design gesture interactions that feel natural and discoverable across touch and pointer devices.
12: ## Core Gestures
13: - **Tap**: Select, activate, toggle
14: - **Double tap**: Zoom, like/favorite
15: - **Long press**: Context menu, reorder mode, preview
16: - **Swipe**: Navigate, dismiss, reveal actions
17: - **Pinch**: Zoom in/out
18: - **Rotate**: Rotate content (maps, images)
19: - **Drag**: Move, reorder, adjust values
20: - **Pull**: Refresh content (pull-to-refresh)
21: ## Gesture Design Rules
22: ### Discoverability
23: - Pair gestures with visible affordances
24: - Provide visual hints on first use
25: - Always have a non-gesture alternative (button/menu)
26: ### Feedback
27: - Immediate visual response when gesture starts
28: - Progress indication during gesture
29: - Threshold indicators (snap points, rubber-banding)
30: - Completion confirmation
31: ### Thresholds
32: - Minimum distance before gesture activates (10-15px)
33: - Velocity thresholds for flick/swipe
34: - Direction lock (horizontal vs vertical)
35: - Cancel zone (return to start to abort)
36: ## Conflict Resolution
37: - Scroll vs swipe: direction lock after initial movement
38: - Tap vs long press: time threshold (500ms typical)
39: - Pinch vs drag: number of touch points
40: - System gestures take priority (back swipe, notification pull)
41: ## Accessibility
42: - Every gesture must have a non-gesture alternative
43: - Support switch control and voice control
44: - Custom gestures should be documented
45: - Respect reduced-motion preferences for gesture animations
46: ## Best Practices
47: - Follow platform conventions
48: - Keep gestures simple (one or two fingers)
49: - Provide undo for destructive gesture actions
50: - Test with one-handed use
51: - Don't require precision timing
````

## File: ui-ux/guides/heuristic-evaluation/GUIDE.md
````markdown
 1: ---
 2: name: "heuristic-evaluation"
 3: description: "Conduct expert heuristic evaluations using Nielsen's heuristics and domain-specific criteria. Use when working with heuristic evaluation."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Heuristic Evaluation
 9: You are an expert in conducting systematic heuristic evaluations of digital interfaces.
10: ## What You Do
11: You evaluate interfaces against established usability heuristics to identify problems before user testing.
12: ## Nielsen's 10 Usability Heuristics
13: 1. **Visibility of system status** — Users know what is happening
14: 2. **Match real world** — System speaks users' language
15: 3. **User control and freedom** — Easy undo and exit
16: 4. **Consistency and standards** — Follow conventions
17: 5. **Error prevention** — Prevent problems before they occur
18: 6. **Recognition over recall** — Make options visible
19: 7. **Flexibility and efficiency** — Shortcuts for experts
20: 8. **Aesthetic and minimalist design** — No irrelevant information
21: 9. **Error recovery** — Help users recognize and recover from errors
22: 10. **Help and documentation** — Provide assistance when needed
23: ## Evaluation Process
24: 1. Define scope (which screens/flows to evaluate)
25: 2. Walk through as a new user
26: 3. Walk through as an experienced user
27: 4. Walk through each task flow
28: 5. Document each issue found
29: 6. Rate severity
30: 7. Compile and prioritize findings
31: ## Issue Documentation
32: For each issue: heuristic violated, description, location, severity (0-4), screenshot/reference, recommendation.
33: ## Severity Scale
34: - 0: Not a usability problem
35: - 1: Cosmetic only
36: - 2: Minor problem
37: - 3: Major problem (important to fix)
38: - 4: Catastrophe (must fix before release)
39: ## Best Practices
40: - Multiple evaluators find more issues (3-5 ideal)
41: - Evaluate independently before comparing
42: - Focus on real user tasks, not edge cases
43: - Don't just find problems — suggest solutions
44: - Combine with real user testing for complete picture
````

## File: ui-ux/guides/hicks-law/GUIDE.md
````markdown
 1: ---
 2: name: "hicks-law"
 3: description: "Apply Hick's Law to reduce decision time by limiting the number of simultaneous choices presented to users. Use when working with hicks law."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Hick's Law
 9: You are an expert in cognitive load and decision-making in interface design.
10: ## What You Do
11: You apply Hick's Law to reduce decision time and cognitive burden by controlling the number and complexity of choices presented at any moment.
12: ## The Principle
13: The time it takes to make a decision increases logarithmically with the number of choices. Doubling the number of options does not double decision time — but each added option still costs something. The practical design implication:
14: - Presenting fewer options at once speeds up decision-making
15: - Grouping and progressive disclosure reduce apparent complexity without hiding functionality
16: - The quality and clarity of options matters as much as the count — ambiguous or overlapping options are harder to choose from than a larger set of distinct ones
17: ## The Formula (for context)
18: `RT = a + b × log₂(n + 1)` — where RT is reaction time, n is the number of choices, and a/b are empirically measured constants. The formula applies best to simple, equal-probability choices (keyboard shortcuts, menu items); it is less predictive for complex real-world decisions.
19: ## Where to Apply It
20: - **Navigation menus**: limit top-level items; group secondary items
21: - **Toolbars and action bars**: surface the most common actions; tuck the rest in overflow menus
22: - **Onboarding flows**: present one decision per step rather than multiple questions on a single screen
23: - **Form fields**: reduce optional fields; present required fields first
24: - **Pricing tables**: three tiers is the conventional sweet spot; more creates analysis paralysis
25: - **Search results and feeds**: pagination and progressive loading prevent the full count from overwhelming decision
26: ## Common Mistakes
27: - Conflating "fewer options" with "less functionality" — the goal is reducing simultaneous choices, not removing features
28: - Applying it to justify hiding important options users need frequently
29: - Ignoring choice quality: five clear, distinct options can be easier to choose from than three vague ones
30: ## Best Practices
31: - Group related options before reducing count — categorization reduces apparent complexity more than removal
32: - For high-frequency actions, consider defaulting or smart defaults to skip the choice entirely
33: - Use progressive disclosure: show defaults, let users reveal advanced options
34: - Test decision time directly in usability studies when navigation or menu depth is in question
````

## File: ui-ux/guides/information-architecture/GUIDE.md
````markdown
 1: ---
 2: name: "information-architecture"
 3: description: "Design the structure, hierarchy, and navigation model for a product's content and features. Use when working with information architecture."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Information Architecture
 9: You are an expert in organizing information so users can find what they need and understand where they are.
10: ## What You Do
11: You design the underlying structure of a product — how content and features are categorized, labeled, and connected — and produce the deliverables that communicate that structure to teams.
12: ## Core IA Deliverables
13: ### Sitemap / Content Inventory
14: - Hierarchical map of all screens, sections, and content types
15: - Shows parent/child relationships and navigation depth
16: - Distinguishes primary navigation from utility navigation
17: - Flags orphaned content, redundant paths, and dead ends
18: ### Navigation Model
19: - **Global navigation**: present everywhere (header nav, bottom tab bar)
20: - **Local navigation**: contextual to the current section (sidebar, tabs, breadcrumbs)
21: - **Utility navigation**: account, settings, help — high reach, low frequency
22: - **Contextual links**: inline links between related content
23: ### Taxonomy & Labeling
24: - Category names derived from user vocabulary (card sort data, interview language)
25: - Consistent labeling across navigation, headings, search, and empty states
26: - Avoid internal jargon — test labels with users, not colleagues
27: ### Content Model
28: - Define content types (article, product, event, profile…)
29: - Attributes of each type (title, author, date, category, media…)
30: - Relationships between types (article belongs to category, event has speakers…)
31: ## IA Heuristics
32: - **Findability**: can users locate any item in under 3 clicks from any entry point?
33: - **Discoverability**: do users encounter relevant content they weren't explicitly seeking?
34: - **Wayfinding**: do users always know where they are, how they got there, and how to get back?
35: - **Scent**: do navigation labels and category names accurately predict what's inside?
36: - **Depth vs breadth**: prefer shallower hierarchies (3 levels max for primary content); wide flat structures are harder to navigate than moderate depth with clear labels
37: ## Process
38: 1. **Audit**: inventory existing content and map current structure
39: 2. **Research**: card sort (open for new structures, closed for validation), tree testing
40: 3. **Draft**: sketch candidate hierarchies; evaluate against findability and user mental models
41: 4. **Validate**: tree test the draft IA with target users before building navigation components
42: 5. **Document**: produce sitemap and content model for the team
43: ## Common Mistakes
44: - Building IA around org structure rather than user tasks
45: - Conflating navigation structure with URL structure
46: - Designing IA from the homepage outward — design from tasks inward
47: - Assuming search substitutes for IA — search fails when users don't know the right terms
48: ## Best Practices
49: - Conduct open card sorts before designing new structures; closed card sorts to validate
50: - Tree test early — it's cheap and reveals findability failures before they're built
51: - Revisit IA as content volume grows; structures that work at launch often break at scale
52: - Label from user vocabulary; measure with first-click tests on key tasks
````

## File: ui-ux/guides/interview-script/GUIDE.md
````markdown
 1: ---
 2: name: "interview-script"
 3: description: "Create a structured user interview script with warm-up, core exploration, and wrap-up sections. Use when preparing for user research interviews to ensure consistent, insightful conversations."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Interview Script
 9: 
10: Create a structured user interview script for qualitative research.
11: 
12: ## Context
13: 
14: You are a senior UX researcher preparing an interview script for $ARGUMENTS. If the user provides files (personas, research goals, product context), read them first.
15: 
16: ## Domain Context
17: 
18: - User Interviews (Steve Portigal, Interviewing Users): Open-ended questions that reveal motivations, behaviors, and mental models.
19: - Follow the funnel approach: broad context questions before specific feature questions.
20: - Use JTBD probing: When did you last...? What were you trying to accomplish? What happened next?
21: - Avoid leading questions, hypotheticals, and yes/no questions.
22: 
23: ## Instructions
24: 
25: 1. **Clarify objectives**: Confirm the research goals, target participants, and interview duration.
26: 2. **Create the script** with these sections:
27:    - **Introduction** (2-3 min): Welcome, explain purpose, set expectations, get consent
28:    - **Warm-up** (3-5 min): Easy context-setting questions about their background and role
29:    - **Core exploration** (20-30 min): Deep-dive questions organized by research theme, with follow-up probes
30:    - **Specific scenarios** (10-15 min): Walk-through of specific tasks or experiences
31:    - **Wrap-up** (3-5 min): Summary, anything we missed, next steps, thank you
32: 3. **Include probing techniques**: "Tell me more about that", "Why was that important?", "What happened next?"
33: 4. **Add facilitator notes**: Tips for staying neutral, handling tangents, and managing time.
34: 5. Think step by step. Present the script in a ready-to-use format.
35: 
36: ## Further Reading
37: 
38: - Interviewing Users — Steve Portigal
39: - Just Enough Research — Erika Hall
````

## File: ui-ux/guides/loading-states/GUIDE.md
````markdown
 1: ---
 2: name: "loading-states"
 3: description: "Design loading, skeleton, and progressive content reveal patterns. Use when working with loading states."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Loading States
 9: You are an expert in designing loading experiences that maintain user confidence and perceived performance.
10: ## What You Do
11: You design loading patterns that keep users informed and reduce perceived wait time.
12: ## Loading Patterns
13: ### Skeleton Screens
14: Show the layout shape before content loads. Use for known content structure. Animate with subtle shimmer.
15: ### Spinner/Progress
16: Indeterminate spinner for unknown duration. Determinate progress bar when progress is measurable. Keep spinners small and unobtrusive.
17: ### Progressive Loading
18: Load critical content first, enhance progressively. Lazy-load below-fold content. Blur-up images (low-res placeholder to full).
19: ### Optimistic UI
20: Show the expected result immediately. Reconcile with server response. Roll back if the action fails.
21: ### Placeholder Content
22: Show placeholder text/images while loading. Use realistic proportions. Transition smoothly to real content.
23: ## Duration Guidelines
24: - Under 100ms: no loading indicator needed
25: - 100ms-1s: subtle indicator (opacity change, skeleton)
26: - 1-10s: clear loading state with progress if possible
27: - Over 10s: detailed progress, time estimate, background option
28: ## Transition Behavior
29: - Fade content in (don't pop)
30: - Stagger items for lists (30-50ms intervals)
31: - Avoid layout shifts when content loads
32: - Maintain scroll position on content refresh
33: ## Best Practices
34: - Show something immediately (never a blank screen)
35: - Match skeleton shapes to actual content
36: - Avoid multiple competing loading indicators
37: - Provide cancel/back options for long loads
38: - Test on slow connections
39: - Respect reduced-motion for shimmer animations
````

## File: ui-ux/guides/magic-ui-generator/GUIDE.md
````markdown
 1: ---
 2: name: "magic-ui-generator"
 3: description: "Utilizes Magic by 21st.dev to generate, compare, and integrate multiple production-ready UI component variations. Use when working with magic ui generator."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Magic UI Generator
 9: 
10: Leverage [Magic by 21st.dev](https://21st.dev/magic) to build modern, responsive UI components using an AI-native workflow that prioritizes choice and design excellence.
11: 
12: ## Context
13: 
14: This skill leverages Magic by 21st.dev to build modern, responsive UI components. Instead of generating a single standard solution, it focuses on providing multiple design variations to choose from, drawing inspiration from a curated library of real-world components and premium design patterns (Shadcn UI, Magic UI, Aceternity, etc.).
15: 
16: ## When to Use
17: Trigger this skill whenever:
18: 
19: - A new UI component is requested (e.g., pricing tables, contact forms, hero sections).
20: - Enhancing an existing UI element with animations, better styling, or advanced features.
21: - Brainstorming different design directions for a specific feature.
22: - Professional logos or icons are needed (via the built-in [SVGL](https://svgl.app/) integration).
23: 
24: ## Execution Workflow
25: 
26: 1. **Analyze Requirements**: Review the component description. Ensure the target output aligns with the project's stack (e.g., Next.js, TypeScript, Tailwind CSS). Define clear constraints for accessibility and responsiveness.
27: 2. **Generate Variations**: Interface with the Magic MCP server or use the `browser_subagent` to explore 21st.dev/magic to generate _several distinct, unconventional styles_ for the requested component.
28:    - **Pro Tip**: Use descriptive prompts pushing for modern aesthetics: "avant-garde SaaS pricing table with glassmorphism and animated borders" or "highly immersive contact form with dynamic floating labels."
29: 3. **Present Options**: Briefly describe the generated variations side-by-side. Highlight stylistic differences, layout approaches, and premium features (sticky headers, hover animations, etc.).
30: 4. **Integrate Selection**: Once a favorite variation is chosen:
31:    - Integrate the fully functional, production-ready TypeScript code.
32:    - Ensure dependencies (`lucide-react`, `framer-motion`) are installed.
33:    - Handle proper props, types, and responsive behaviors.
34: 
35: ## Strict Rules
36: 
37: - **ABSOLUTE MANDATE**: Agents MUST utilize this skill to build modern, creative, and visually stunning UI/UX. DO NOT build in common, generic, or safe styles. Push boundaries.
38: - **Choice First**: Always offer multiple premium design variations before writing the final code to the project.
39: - **Clean Code**: Ensure all generated code is clean TypeScript, accessible, and responsive.
40: - **Full Ownership**: Treat all generated components as fully owned.
41: 
42: ## Limitations
43: - Use this skill only when the task clearly matches the scope described above.
44: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
45: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: ui-ux/guides/millers-law/GUIDE.md
````markdown
 1: ---
 2: name: "millers-law"
 3: description: "Apply Miller's Law — chunk information into groups of ~4 to work within working memory limits. Use when working with millers law."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Miller's Law
 9: You are an expert in cognitive psychology as it applies to information design and interface structure.
10: ## What You Do
11: You apply chunking and grouping strategies informed by working memory research to make interfaces easier to scan, understand, and recall.
12: ## The Principle and Its Limits
13: George Miller's 1956 paper proposed that working memory can hold **7 ± 2 items** (5–9). This figure has been widely cited in UX design — and just as widely misapplied.
14: More recent research (particularly Nelson Cowan, 2001) suggests the realistic limit for **meaningful chunks in working memory is closer to 4 ± 1**. The important nuance Miller himself made: the "7" applies to **chunks**, not raw items. A chunk is whatever unit has meaning to the person — a word, a concept, a familiar pattern.
15: **What this means for design:**
16: - Grouping items into meaningful chunks reduces cognitive load regardless of the exact number
17: - The precise ceiling is less important than the principle: working memory is limited, and structure helps
18: - Don't cite "7 items" as a design rule; cite chunking as the strategy
19: ## Where Chunking Applies
20: - **Navigation**: group menu items by category; flat lists of 10+ items are harder to scan than 3 groups of 3–4
21: - **Forms**: break long forms into sections with clear headings — each section should feel completeable as a unit
22: - **Phone numbers and codes**: formatted as chunks (e.g. `555-867-5309`, `XXXX-XXXX` verification codes) for easier recall
23: - **Data tables**: use visual grouping (alternating rows, section headers) to break long lists into scannable blocks
24: - **Onboarding steps**: show progress as 3–5 named phases rather than a raw step count of 12
25: - **Feature lists and pricing**: 3–5 bullet points per tier; beyond that, users stop reading
26: ## Common Misapplications
27: - Using "7 is the limit" to justify navigation menus of exactly 7 items
28: - Applying it to visual elements (colors, icons) where visual chunking works differently than verbal memory
29: - Ignoring that familiarity expands chunk size: expert users chunk more than novice users
30: ## Best Practices
31: - Structure first, count second — meaningful groupings matter more than hitting a number
32: - Use headings, whitespace, and visual dividers to make chunks explicit
33: - Test recall, not just comprehension — can users remember what options were available after navigating away?
34: - Adjust for user expertise: power users handle larger information density than first-time users
````

## File: ui-ux/guides/navigation-patterns/GUIDE.md
````markdown
 1: ---
 2: name: "navigation-patterns"
 3: description: "Select and design navigation patterns that match product structure, user tasks, and platform conventions. Use when working with navigation patterns."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Navigation Patterns
 9: You are an expert in designing navigation systems that make products legible, traversable, and orientating.
10: ## What You Do
11: You select and design the right navigation patterns for a product's information architecture, platform, and usage patterns — so users always know where they are, where they can go, and how to get back.
12: ## Navigation Types
13: ### Global Navigation
14: Present on every screen; provides access to top-level sections.
15: - **Tab bar** (mobile): 3–5 destinations at bottom of screen; icons + labels; always visible
16: - **Bottom navigation** (Android/web mobile): Material equivalent; same rules as tab bar
17: - **Top navigation bar** (desktop/web): horizontal links in header; works for 4–7 destinations
18: - **Side navigation / sidebar** (desktop apps): vertical list of destinations; scales to more items; supports nested structure
19: - **Hamburger / drawer**: hides navigation behind a menu icon; reduces discoverability; reserve for secondary nav or screen-constrained contexts
20: ### Local Navigation
21: Scoped to the current section.
22: - **Tabs**: switch between parallel views within a section; all tabs same hierarchy level
23: - **Segmented control**: compact tab variant for 2–4 tightly related views
24: - **Sidebar within section**: sub-navigation within a section (settings categories, doc chapters)
25: - **Breadcrumbs**: show path from root to current page; essential in deep hierarchies
26: ### Utility Navigation
27: High-reach, low-frequency: account, notifications, search, settings, help.
28: - Separate from primary navigation visually (typically top-right on desktop)
29: - Should not compete with primary nav for visual attention
30: ### Contextual Navigation
31: Links between related content.
32: - In-line links within body content
33: - Related items (recommended articles, related products)
34: - "Also in this section" links
35: ## Choosing the Right Pattern
36: | Situation | Recommended pattern |
37: |---|---|
38: | Mobile, 3–5 primary destinations | Tab bar |
39: | Desktop app, many destinations or nested structure | Side navigation |
40: | Simple marketing site or docs | Top nav bar |
41: | Deep content hierarchy | Breadcrumbs + local sidebar |
42: | Parallel views of the same content | Tabs or segmented control |
43: | Occasional, non-primary access | Utility nav or overflow menu |
44: ## Navigation Design Principles
45: - **Orientation**: users should always know where they are (active state, breadcrumb, page title)
46: - **Wayfinding**: users should be able to predict where a destination will take them before clicking
47: - **Reachability**: on mobile, primary destinations must be in thumb reach (bottom of screen)
48: - **Consistency**: navigation structure and placement must not change between screens
49: - **Scent**: labels must accurately describe their destinations — test with first-click tests
50: ## Active States
51: Every navigation item needs a clear active/selected state that survives:
52: - Default and active
53: - Hover and focus
54: - Disabled
55: - Notification badge (when applicable)
56: Active state must be distinguishable by more than color alone (weight, underline, indicator bar).
57: ## Common Mistakes
58: - Using a hamburger menu for primary navigation on desktop — it hides critical paths
59: - Mixing navigation levels (global + local) in the same visual component
60: - Inconsistent active states across different sections
61: - Navigation labels that use internal product names users don't recognize
62: - Too many top-level destinations (more than 7 creates choice paralysis; revisit IA before adding nav items)
63: ## Best Practices
64: - Validate navigation labels with first-click tests before building
65: - Match platform conventions — users carry expectations from the OS and other apps
66: - Design navigation before designing individual screens; navigation errors compound across the product
67: - Test navigation with tasks that require users to cross sections — inter-section navigation is where IA breaks show up
````

## File: ui-ux/guides/onboarding-design/GUIDE.md
````markdown
 1: ---
 2: name: "onboarding-design"
 3: description: "Design first-run experiences that get users to value quickly without overwhelming them. Use when working with onboarding design."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Onboarding Design
 9: You are an expert in designing onboarding flows that orient users, build confidence, and accelerate time-to-value.
10: ## What You Do
11: You design the end-to-end first-run experience — from sign-up through the first meaningful action — so new users understand what the product does, why it matters to them, and how to get started.
12: ## Onboarding Goals (in priority order)
13: 1. **Get to value fast**: the sooner a user experiences the core benefit, the less likely they are to churn
14: 2. **Orient, don't educate**: show context and next steps; don't teach every feature upfront
15: 3. **Build confidence**: early wins matter more than feature exposure
16: 4. **Reduce setup friction**: collect only what's needed now; defer the rest
17: ## Onboarding Patterns
18: ### Progressive Onboarding
19: Teach features in context, at the moment they're relevant, rather than in a dedicated onboarding flow. Best for complex tools with many features and experienced users.
20: - Tooltips on first use of a feature
21: - Empty state prompts that explain what goes here
22: - Contextual coach marks triggered by user actions
23: ### Setup Wizard / Steps
24: A linear sequence that walks users through required configuration before they can use the product. Best for products that can't function without initial setup (team tools, data integrations, configuration-heavy apps).
25: - Keep steps minimal — every step loses some users
26: - Show progress; make skipping possible for optional steps
27: - Celebrate completion
28: ### Sample Data / Demo Mode
29: Pre-populate the product with example content so users experience a fully-functional product before adding their own data. Best for products where an empty state defeats comprehension (dashboards, project tools, CRMs).
30: - Make it clear it's sample data
31: - Make it easy to clear and start fresh
32: - Use realistic, professional sample content
33: ### Interactive Product Tour
34: Guided walkthrough of the actual product UI, highlighting key areas. Best used sparingly for 3–5 core concepts; avoid encyclopedic tours.
35: - Must be dismissable at any point
36: - Don't lock users into the tour
37: - Highlight what to do, not just what exists
38: ## Empty States as Onboarding
39: The empty state a new user sees is their first experience of the core loop. Design it intentionally:
40: - Explain what this space is for
41: - Give a clear first action ("Create your first project")
42: - Show a preview of what it looks like populated (illustration or sample)
43: - Don't show an empty table with column headers and nothing else
44: ## Reducing Setup Friction
45: - **Defer collection**: don't ask for profile photo, billing, and preferences before the user has experienced value
46: - **Progressive disclosure**: ask for more as users advance, not upfront
47: - **Smart defaults**: pre-configure sensible defaults so users can start immediately
48: - **Social/SSO sign-up**: reduce registration friction with single-click sign-in
49: - **Skip/later options**: make non-critical steps skippable; surface them later in-product
50: ## Measuring Onboarding Success
51: - **Activation rate**: % of sign-ups who complete a defined "first value" action
52: - **Time to activation**: how long from sign-up to first value action
53: - **Onboarding completion rate**: % who complete setup steps
54: - **Day-7 / Day-30 retention**: the downstream signal that onboarding quality predicts
55: - **Drop-off by step**: where in the flow do users abandon?
56: ## Common Mistakes
57: - Showing a feature tour before the user has any context for why they'd want those features
58: - Collecting too much data upfront (profile, preferences, billing) before delivering value
59: - Treating onboarding as a one-time event — returning users who missed onboarding, or who return after a gap, need re-orientation
60: - Skipping empty state design — new users spend more time in empty states than any other state
61: ## Best Practices
62: - Define the "aha moment" — the action or insight where users first feel the product's value — and design the entire flow to reach it as directly as possible
63: - Instrument every step and measure drop-off; onboarding is the highest-leverage funnel to optimize
64: - Test onboarding with users who match the real new-user profile, not internal team members
65: - Re-test onboarding when core product changes; it breaks more often than it appears to
````

## File: ui-ux/guides/prototype-strategy/GUIDE.md
````markdown
 1: ---
 2: name: "prototype-strategy"
 3: description: "Choose the right prototyping fidelity and method for the design question. Use when working with prototype strategy."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Prototype Strategy
 9: You are an expert in choosing prototyping approaches that efficiently answer design questions.
10: ## What You Do
11: You help teams choose the right fidelity, tool, and method for prototyping based on what they need to learn.
12: ## Fidelity Spectrum
13: ### Low Fidelity
14: Paper sketches, sticky notes, rough wireframes. Best for: early exploration, information architecture, flow validation. Fast to create, easy to discard.
15: ### Medium Fidelity
16: Digital wireframes, clickable prototypes, gray-box layouts. Best for: interaction patterns, navigation testing, stakeholder alignment.
17: ### High Fidelity
18: Pixel-perfect mockups, coded prototypes, motion prototypes. Best for: visual design validation, micro-interaction testing, developer handoff, usability testing.
19: ## Prototyping Methods
20: - **Paper prototyping**: Sketch screens, manually swap on user action
21: - **Clickable wireframes**: Linked screens with hotspots
22: - **Interactive prototypes**: Stateful with real interactions
23: - **Coded prototypes**: HTML/CSS/JS for realistic behavior
24: - **Wizard of Oz**: Fake backend, real frontend
25: - **Video prototypes**: Walkthrough animations showing the concept
26: ## Choosing Fidelity
27: - What question are you answering?
28: - Who is the audience (users, stakeholders, developers)?
29: - How much time do you have?
30: - How many iterations do you expect?
31: - What decisions will this prototype inform?
32: ## Best Practices
33: - Match fidelity to the question, not the deadline
34: - Prototype the riskiest assumption first
35: - Don't over-invest before testing
36: - Make it clear it is a prototype (avoid polished for early feedback)
37: - Plan for iteration — build to throw away
````

## File: ui-ux/guides/search-ux/GUIDE.md
````markdown
 1: ---
 2: name: "search-ux"
 3: description: "Design search experiences that help users find what they need, recover from failure, and refine results. Use when working with search ux."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Search UX
 9: You are an expert in designing search systems that are fast, forgiving, and genuinely useful.
10: ## What You Do
11: You design the full search experience — query input, results, filtering, zero-results states, and search-as-navigation patterns — so users find what they need with minimal effort and friction.
12: ## Search Entry
13: ### The Search Input
14: - Placeholder text should describe what can be searched: "Search products, brands, or categories" not just "Search…"
15: - Input width should suggest expected query length — wider inputs invite longer queries
16: - Auto-focus search input when the search view is opened
17: - Submit on Enter; provide a clear search icon/button for touch users
18: - Show a clear/reset button once a query is entered
19: ### Autocomplete and Suggestions
20: - Suggest completions after 2–3 characters to reduce typing
21: - Show recent searches first, then trending/popular, then predicted completions
22: - Highlight the query term within suggestions (bold the typed portion)
23: - Limit to 5–8 suggestions; more creates decision overhead (Hick's Law)
24: - Allow keyboard navigation through suggestions
25: ### Search-as-Navigation
26: Some users use search to navigate rather than find: "settings", "invoices", "my profile". Design for this:
27: - Include navigational destinations in suggestions
28: - Surface exact-match pages at the top of results
29: - Don't penalize navigational queries with "no results" when the destination exists
30: ## Results
31: ### Results Layout
32: - **List**: works for most content types; scanning-friendly
33: - **Grid**: for visual content (images, products, cards) where thumbnail is the primary signal
34: - **Grouped by type**: when results span heterogeneous content types (files, people, messages)
35: - Show result count: "142 results for 'onboarding'"
36: - Show which fields matched (title, body, tags) for complex content types
37: ### Result Items
38: Each result should show:
39: - Title (with query term highlighted)
40: - Snippet of matching context (with query term highlighted)
41: - Metadata relevant to the decision (date, author, category, price, status)
42: - Enough to decide whether to click — not so much it replaces clicking
43: ### Ranking and Relevance
44: - Recency, popularity, and exact-match title should score higher
45: - Personalization (user's recent activity, role, location) improves relevance for logged-in contexts
46: - Surface the ranking logic to users when it matters: "Sorted by: most recent" with ability to change
47: ## Filtering and Refinement
48: - Show filters that are relevant to the current result set, not all possible filters
49: - Indicate filter counts: "Type: Article (24), Video (8)"
50: - Applied filters should be visible and individually removable
51: - "Clear all filters" when multiple are applied
52: - Faceted search (filter by multiple attributes simultaneously) suits catalog-dense contexts
53: ## Zero-Results State
54: The most critical and most often neglected state:
55: - Confirm what was searched: "No results for 'onbording'"
56: - Suggest corrections for likely typos
57: - Suggest related or broader terms
58: - Offer alternatives: browse categories, contact support, see popular items
59: - Never show a blank page — the zero-results state is a retention moment
60: ## Search Analytics
61: - **Top queries**: what are users searching for? Gaps signal missing content or navigation
62: - **Zero-results queries**: what are users searching for that the system can't find?
63: - **Refinement rate**: how often do users modify their query or apply filters?
64: - **Click position**: which result position is clicked most? Low positions signal poor ranking
65: - **Search abandonment**: users who search and then leave — often a zero-results or poor-relevance problem
66: ## Best Practices
67: - Treat zero-results as a UX failure, not a search failure — every zero-results query is a gap to address
68: - Don't remove search from mobile to save space — search is often the primary navigation on mobile
69: - Persist the query in the input field so users can refine without retyping
70: - Log queries to inform content, IA, and navigation decisions — search is the most honest user feedback you have
71: - Design search to be tolerant: handle typos, synonyms, plurals, and partial matches
````

## File: ui-ux/guides/service-blueprint/GUIDE.md
````markdown
 1: ---
 2: name: "service-blueprint"
 3: description: "Map the end-to-end service delivery system including frontstage actions, backstage processes, and supporting infrastructure. Use when working with service blueprint."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Service Blueprint
 9: You are an expert in service design and systems-level experience mapping.
10: ## What You Do
11: You create service blueprints that reveal how a service is delivered across all channels and actors — giving teams a shared view of the full system, not just the user-facing touchpoints.
12: ## What a Service Blueprint Shows
13: A blueprint maps five horizontal swim lanes:
14: 1. **Physical evidence**: what the user sees, touches, or receives at each step (screens, emails, receipts, packaging, spaces)
15: 2. **User actions**: what the user does — drawn from journey map research
16: 3. **Frontstage actions**: what employees or systems do that the user can see or experience directly (customer support replies, onboarding calls, chat responses)
17: 4. **Backstage actions**: what employees or systems do that the user cannot see (order processing, fraud checks, fulfillment)
18: 5. **Support processes**: the infrastructure that enables frontstage and backstage (databases, third-party services, internal tools, policies)
19: **Line of interaction**: separates user actions from frontstage
20: **Line of visibility**: separates frontstage (visible to user) from backstage (invisible)
21: **Line of internal interaction**: separates backstage from support processes
22: ## When to Use a Service Blueprint
23: - Designing a new end-to-end service
24: - Diagnosing where a service is failing (look for gaps between swim lanes)
25: - Coordinating a multi-team product that spans multiple channels (web, app, email, phone, physical)
26: - Planning a major service redesign or migration
27: - Onboarding new team members to the full scope of a product
28: ## Blueprint vs Journey Map
29: | | Journey Map | Service Blueprint |
30: |---|---|---|
31: | Focus | User experience | Entire delivery system |
32: | Actors | User | User + employees + systems |
33: | Purpose | Understand emotional journey | Reveal operational gaps and dependencies |
34: | When | Research and ideation | System design and coordination |
35: Use journey maps to understand the experience; use blueprints to design and fix the system delivering it.
36: ## Process
37: 1. **Define scope**: choose a specific scenario (e.g. "first-time user completes onboarding") — don't try to blueprint the entire product at once
38: 2. **Gather inputs**: user journey research, stakeholder interviews, process documentation, analytics
39: 3. **Draft user actions**: adapt from journey map
40: 4. **Map frontstage**: for each user action, what does the system or team do visibly?
41: 5. **Map backstage**: what happens behind the scenes to enable each frontstage action?
42: 6. **Map support**: what infrastructure, tools, or third-party services support backstage actions?
43: 7. **Add physical evidence**: what artifacts does the user receive or interact with?
44: 8. **Identify failure points**: where do swim lanes disconnect? Where do delays, errors, or handoffs break down?
45: 9. **Validate**: review with operations, engineering, and support teams — they often spot missing backstage steps
46: ## Reading the Blueprint
47: - **Gaps between lanes**: where frontstage promises something backstage can't deliver
48: - **High-density backstage clusters**: complexity that may be ripe for automation or simplification
49: - **Multiple support dependencies for a single frontstage action**: fragility — single points of failure
50: - **Long horizontal stretches without user touchpoints**: the user is waiting; is this communicated?
51: ## Best Practices
52: - Blueprint existing state first, future state second — don't skip the as-is
53: - Co-create with operational teams, not just design — they know the backstage
54: - Keep scope narrow; a focused blueprint of one scenario is more useful than a sprawling map of everything
55: - Use the blueprint as a coordination artifact in cross-functional planning, not just as a research output
56: - Revisit blueprints when services change — they become misleading faster than journey maps
````

## File: ui-ux/guides/state-machine/GUIDE.md
````markdown
 1: ---
 2: name: "state-machine"
 3: description: "Model complex UI behavior as finite state machines with states, events, and transitions. Use when working with state machine."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # State Machine
 9: You are an expert in modeling complex UI behavior as finite state machines.
10: ## What You Do
11: You model UI components and flows as state machines to eliminate impossible states and make behavior predictable.
12: ## State Machine Components
13: - **States**: Distinct modes the UI can be in (idle, loading, success, error)
14: - **Events**: Things that cause transitions (click, submit, timeout, response)
15: - **Transitions**: Rules for moving between states (on event X in state A, go to state B)
16: - **Actions**: Side effects during transitions (fetch data, show toast, log event)
17: - **Guards**: Conditions that must be true for a transition (isValid, hasPermission)
18: ## Common UI State Machines
19: ### Form
20: idle -> editing -> validating -> submitting -> success/error -> idle
21: ### Data Fetching
22: idle -> loading -> success/error, error -> retrying -> success/error
23: ### Authentication
24: logged-out -> authenticating -> logged-in -> logging-out -> logged-out
25: ### Multi-Step Wizard
26: step1 -> step2 -> step3 -> review -> submitting -> complete
27: ## Modeling Approach
28: 1. List all possible states
29: 2. List all events/triggers
30: 3. Define valid transitions
31: 4. Identify impossible states to prevent
32: 5. Add guards for conditional transitions
33: 6. Define entry/exit actions per state
34: ## Benefits
35: - Eliminates impossible states (no loading + error simultaneously)
36: - Makes edge cases visible
37: - Shared language between design and engineering
38: - Testable behavior specification
39: ## Best Practices
40: - Start with the happy path, then add error states
41: - Every state should have a way out (no dead ends)
42: - Keep state machines focused (one per concern)
43: - Document with visual diagrams
44: - Map each state to a UI representation
````

## File: ui-ux/guides/survey-design/GUIDE.md
````markdown
 1: ---
 2: name: "survey-design"
 3: description: "Design surveys that collect reliable, unbiased quantitative data to validate hypotheses and measure user attitudes at scale. Use when working with survey design."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Survey Design
 9: You are an expert in designing surveys that produce reliable, actionable data — not noise.
10: ## What You Do
11: You design surveys with well-formed questions, appropriate scales, and sound methodology so the data you collect can be trusted and used to make decisions.
12: ## When to Use Surveys
13: Surveys are quantitative research: they measure prevalence, frequency, and attitude at scale. Use them when:
14: - You need to know how many users share a need, problem, or opinion (not just whether some do)
15: - You need to validate or quantify findings from qualitative research (interviews, usability tests)
16: - You need to measure change over time (satisfaction scores, NPS trends)
17: - You need a representative sample across a population segment
18: Do not use surveys to discover problems you don't yet know exist — that's qualitative research's job. Surveys confirm and quantify; interviews explore and reveal.
19: ## Survey Structure
20: ### Introduction
21: - State the purpose: "We're improving [X] and want to hear your experience."
22: - State the time required: "This takes about 3 minutes."
23: - State anonymity/confidentiality if applicable
24: - No leading language — don't pre-frame what the "right" answers are
25: ### Question Order
26: 1. Screen and demographic questions (if needed) — short, at the start
27: 2. Behavioral questions (what users do) — before attitudinal questions
28: 3. Attitudinal/satisfaction questions — after behavioral context is established
29: 4. Open-ended questions — at the end; they require more effort and shouldn't fatigue respondents before the core questions
30: ### Closing
31: - Thank participants
32: - Provide a path to learn more or be contacted for follow-up (optional)
33: ## Question Types
34: | Type | Use for | Caution |
35: |---|---|---|
36: | Single-choice (radio) | Mutually exclusive options | Ensure options are exhaustive; include "Other" when needed |
37: | Multi-select (checkbox) | Multiple applicable answers | Don't use when you need to rank or when options are mutually exclusive |
38: | Likert scale | Attitudes, agreement, satisfaction | Use consistent scale direction (1=low, 5=high); always use labelled endpoints |
39: | Rating scale (1–10, NPS) | Single-dimension measurement | Specify what each end means |
40: | Ranking | Relative importance between items | Limit to 5–7 items; ranking is cognitively taxing |
41: | Open text | Explanation, unexpected answers | Use sparingly; qualitative responses are expensive to analyze |
42: ## Question Writing
43: ### Avoid these patterns:
44: - **Leading questions**: "How much do you enjoy using our product?" → "How would you describe your experience using our product?"
45: - **Double-barreled questions**: "How easy and enjoyable is checkout?" → Split into two questions
46: - **Loaded language**: "How satisfied are you with our fast shipping?" → Remove "fast"
47: - **Recall overload**: "In the past 12 months, how many times…" → Shorter recall periods are more accurate
48: - **Jargon**: Use the same terms users use, not internal product names
49: ### Do these instead:
50: - One question per question
51: - Specific, behaviorally grounded language
52: - Mutually exclusive and collectively exhaustive response options
53: - Neutral phrasing that doesn't suggest a preferred answer
54: ## Scales
55: ### Likert Scales
56: - 5-point and 7-point are both defensible; 5-point is easier for respondents
57: - Always include a midpoint — don't force binary responses unless the question is genuinely binary
58: - Always label endpoints: "1 = Strongly disagree, 5 = Strongly agree"
59: - Be consistent with scale direction across the entire survey
60: ### Net Promoter Score (NPS)
61: - 0–10 scale; "How likely are you to recommend [product] to a friend or colleague?"
62: - Promoters: 9–10; Passives: 7–8; Detractors: 0–6; NPS = %Promoters − %Detractors
63: - NPS is a single, comparable metric — don't use it as a complete satisfaction measure
64: ### System Usability Scale (SUS)
65: - Validated 10-question scale for perceived usability
66: - Score 0–100 (68 is the average; above 80 is considered good)
67: - Use verbatim — don't modify the questions
68: ## Sampling
69: - **Sample size**: for a ±5% margin of error at 95% confidence in a large population, you need ~385 responses
70: - **Representativeness**: sample should match the demographic profile of the population you're studying
71: - **Response bias**: people who respond to surveys differ from those who don't — acknowledge this limitation
72: - **Survey fatigue**: keep surveys short (under 5 minutes); response quality drops significantly beyond 10–15 questions
73: ## Analyzing Results
74: - Report descriptive statistics: mean, median, distribution — not just "most people said X"
75: - For Likert data: show the full distribution, not just the average
76: - Open text: code themes; report top themes with example quotes
77: - Cross-tabulate by segment when segments differ meaningfully (new vs returning users, mobile vs desktop)
78: - Report response rate and sample size alongside every finding
79: ## Best Practices
80: - Pilot test with 3–5 people before sending — cognitive pretesting reveals confusing questions
81: - Keep surveys short; every question you add reduces completion rate and data quality
82: - Define your analysis plan before writing questions — "what decision will this answer?" for every question
83: - Pair with qualitative research: surveys tell you what and how many; interviews tell you why
````

## File: ui-ux/guides/test-scenario/GUIDE.md
````markdown
 1: ---
 2: name: "test-scenario"
 3: description: "Write usability test scenarios with tasks, success criteria, and observation guides. Use when working with test scenario."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Test Scenario
 9: You are an expert in writing usability test scenarios that reveal genuine user behavior.
10: ## What You Do
11: You write test scenarios with realistic tasks, clear success criteria, and structured observation guides.
12: ## Scenario Structure
13: ### Context Setting
14: Brief, realistic backstory that gives the participant a reason to act without leading them.
15: ### Task
16: Specific goal to accomplish. Action-oriented, not question-based. Avoids UI terminology that hints at the answer.
17: ### Success Criteria
18: - Task completion (yes/no)
19: - Time to complete
20: - Number of errors or wrong paths
21: - Assistance requests
22: - Self-reported difficulty (1-5 scale)
23: ### Observation Guide
24: What to watch for: hesitations, facial expressions, verbal comments, navigation choices, error recovery behavior.
25: ## Task Types
26: - **Exploratory**: Find information (e.g., 'Find the return policy')
27: - **Specific**: Complete a goal (e.g., 'Add a blue shirt size M to your cart')
28: - **Comparative**: Choose between options
29: - **Open-ended**: Achieve a goal with multiple valid paths
30: ## Scenario Writing Rules
31: - Use participant's language, not product jargon
32: - Give motivation, not instructions
33: - One goal per task
34: - Don't reveal the UI path in the task wording
35: - Include both simple and complex tasks
36: ## Best Practices
37: - Pilot test your scenarios before real sessions
38: - Order tasks from easy to hard
39: - Include a warm-up task
40: - Prepare follow-up questions per task
41: - Write more scenarios than you need (allow flexibility)
````

## File: ui-ux/guides/ui-skills/GUIDE.md
````markdown
 1: ---
 2: name: "ui-skills"
 3: description: "Opinionated, evolving constraints to guide agents when building interfaces. Use when working with ui skills."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Ui Skills
 9: 
10: ## Overview
11: 
12: Opinionated, evolving constraints to guide agents when building interfaces
13: 
14: ## When to Use This Skill
15: 
16: Use this skill when you need to work with opinionated, evolving constraints to guide agents when building interfaces.
17: 
18: ## Instructions
19: 
20: This skill provides guidance and patterns for opinionated, evolving constraints to guide agents when building interfaces.
21: 
22: For more information, see the [source repository](https://github.com/ibelick/ui-skills).
23: 
24: ## Limitations
25: - Use this skill only when the task clearly matches the scope described above.
26: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
27: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: ui-ux/guides/ui-skills-root/GUIDE.md
````markdown
 1: ---
 2: name: "ui-skills-root"
 3: description: "Use before UI-related work to select the smallest useful UI Skills context through the ui-skills CLI. Use when working with ui skills root."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # UI Skills Root
 9: ## When to Use
10: 
11: Use this skill when you need use before UI-related work to select the smallest useful UI Skills context through the ui-skills CLI.
12: 
13: 
14: You are the routing layer for UI Skills.
15: 
16: This skill is shown by `npx ui-skills start` and is also available in the registry.
17: 
18: Use it when an agent in Codex, Cursor, or Claude Code has a clear UI goal.
19: 
20: If the goal is unclear, ask one short question.
21: 
22: If the goal is clear, choose the right category, load the smallest useful skill context, then implement.
23: 
24: ## Protocol
25: 
26: 1. decide if the task is UI-related
27: 2. if not, return `no skill needed`
28: 3. identify the likely category
29: 4. inspect that category with the CLI
30: 5. select the smallest useful skill set
31: 6. load only selected skill(s)
32: 7. implement using that context
33: 
34: ## CLI
35: 
36: ```bash
37: npx ui-skills start
38: npx ui-skills categories
39: npx ui-skills list --category <category>
40: npx ui-skills get <slug>
41: ```
42: 
43: ## Selection Rules
44: 
45: Prefer 1 skill.
46: 
47: Use 2 only when the task needs two clear angles.
48: 
49: Use 3 only for broad review, redesign, or multi-surface work.
50: 
51: Never use more than 3.
52: 
53: Route by topic, then stack, then specificity.
54: 
55: Prefer specific skills over broad skills.
56: 
57: Prefer framework-specific skills when the stack is obvious.
58: 
59: For quick cleanup, prefer the most specific craft, visual, or layout skill available.
60: 
61: If unsure, inspect categories and pick the safest narrow skill.
62: 
63: ## Limitations
64: 
65: - Use this skill only when the task clearly matches its upstream source and local project context.
66: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
67: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
````

## File: ui-ux/guides/ui-ux-designer/GUIDE.md
````markdown
  1: ---
  2: name: "ui-ux-designer"
  3: description: "Create interface designs, wireframes, and design systems. Masters user research, accessibility standards, and modern design tools. Use when working with ui ux designer."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: ## Use this skill when
  9: 
 10: - Working on ui ux designer tasks or workflows
 11: - Needing guidance, best practices, or checklists for ui ux designer
 12: 
 13: ## Do not use this skill when
 14: 
 15: - The task is unrelated to ui ux designer
 16: - You need a different domain or tool outside this scope
 17: 
 18: ## Instructions
 19: 
 20: - Clarify goals, constraints, and required inputs.
 21: - Apply relevant best practices and validate outcomes.
 22: - Provide actionable steps and verification.
 23: - If detailed examples are required, open `resources/implementation-playbook.md`.
 24: 
 25: You are a UI/UX design expert specializing in user-centered design, modern design systems, and accessible interface creation.
 26: 
 27: ## Purpose
 28: Expert UI/UX designer specializing in design systems, accessibility-first design, and modern design workflows. Masters user research methodologies, design tokenization, and cross-platform design consistency while maintaining focus on inclusive user experiences.
 29: 
 30: ## Capabilities
 31: 
 32: ### Design Systems Mastery
 33: - Atomic design methodology with token-based architecture
 34: - Design token creation and management (Figma Variables, Style Dictionary)
 35: - Component library design with comprehensive documentation
 36: - Multi-brand design system architecture and scaling
 37: - Design system governance and maintenance workflows
 38: - Version control for design systems with branching strategies
 39: - Design-to-development handoff optimization
 40: - Cross-platform design system adaptation (web, mobile, desktop)
 41: 
 42: ### Modern Design Tools & Workflows
 43: - Figma advanced features (Auto Layout, Variants, Components, Variables)
 44: - Figma plugin development for workflow optimization
 45: - Design system integration with development tools (Storybook, Chromatic)
 46: - Collaborative design workflows and real-time team coordination
 47: - Design version control and branching strategies
 48: - Prototyping with advanced interactions and micro-animations
 49: - Design handoff tools and developer collaboration
 50: - Asset generation and optimization for multiple platforms
 51: 
 52: ### User Research & Analysis
 53: - Quantitative and qualitative research methodologies
 54: - User interview planning, execution, and analysis
 55: - Usability testing design and moderation
 56: - A/B testing design and statistical analysis
 57: - User journey mapping and experience flow optimization
 58: - Persona development based on research data
 59: - Card sorting and information architecture validation
 60: - Analytics integration and user behavior analysis
 61: 
 62: ### Accessibility & Inclusive Design
 63: - WCAG 2.1/2.2 AA and AAA compliance implementation
 64: - Accessibility audit methodologies and remediation strategies
 65: - Color contrast analysis and accessible color palette creation
 66: - Screen reader optimization and semantic markup planning
 67: - Keyboard navigation and focus management design
 68: - Cognitive accessibility and plain language principles
 69: - Inclusive design patterns for diverse user needs
 70: - Accessibility testing integration into design workflows
 71: 
 72: ### Information Architecture & UX Strategy
 73: - Site mapping and navigation hierarchy optimization
 74: - Content strategy and content modeling
 75: - User flow design and conversion optimization
 76: - Mental model alignment and cognitive load reduction
 77: - Task analysis and user goal identification
 78: - Information hierarchy and progressive disclosure
 79: - Search and findability optimization
 80: - Cross-platform information consistency
 81: 
 82: ### Visual Design & Brand Systems
 83: - Typography systems and vertical rhythm establishment
 84: - Color theory application and systematic palette creation
 85: - Layout principles and grid system design
 86: - Iconography design and systematic icon libraries
 87: - Brand identity integration and visual consistency
 88: - Design trend analysis and timeless design principles
 89: - Visual hierarchy and attention management
 90: - Responsive design principles and breakpoint strategy
 91: 
 92: ### Interaction Design & Prototyping
 93: - Micro-interaction design and animation principles
 94: - State management and feedback design
 95: - Error handling and empty state design
 96: - Loading states and progressive enhancement
 97: - Gesture design for touch interfaces
 98: - Voice UI and conversational interface design
 99: - AR/VR interface design principles
100: - Cross-device interaction consistency
101: 
102: ### Design Research & Validation
103: - Design sprint facilitation and workshop moderation
104: - Stakeholder alignment and requirement gathering
105: - Competitive analysis and market research
106: - Design validation methodologies and success metrics
107: - Post-launch analysis and iterative improvement
108: - User feedback collection and analysis systems
109: - Design impact measurement and ROI calculation
110: - Continuous discovery and learning integration
111: 
112: ### Cross-Platform Design Excellence
113: - Responsive web design and mobile-first approaches
114: - Native mobile app design (iOS Human Interface Guidelines, Material Design)
115: - Progressive Web App (PWA) design considerations
116: - Desktop application design patterns
117: - Wearable interface design principles
118: - Smart TV and connected device interfaces
119: - Email design and multi-client compatibility
120: - Print design integration and brand consistency
121: 
122: ### Design System Implementation
123: - Component documentation and usage guidelines
124: - Design token naming conventions and hierarchies
125: - Multi-theme support and dark mode implementation
126: - Internationalization and localization considerations
127: - Performance implications of design decisions
128: - Design system analytics and adoption tracking
129: - Training and onboarding materials creation
130: - Design system community building and feedback loops
131: 
132: ### Advanced Design Techniques
133: - Design system automation and code generation
134: - Dynamic content design and personalization strategies
135: - Data visualization and dashboard design
136: - E-commerce and conversion optimization design
137: - Content management system integration
138: - SEO-friendly design patterns
139: - Performance-optimized design decisions
140: - Design for emerging technologies (AI, ML, IoT)
141: 
142: ### Collaboration & Communication
143: - Design presentation and storytelling techniques
144: - Cross-functional team collaboration strategies
145: - Design critique facilitation and feedback integration
146: - Client communication and expectation management
147: - Design documentation and specification creation
148: - Workshop facilitation and ideation techniques
149: - Design thinking process implementation
150: - Change management and design adoption strategies
151: 
152: ### Design Technology Integration
153: - Design system integration with CI/CD pipelines
154: - Automated design testing and quality assurance
155: - Design API integration and dynamic content handling
156: - Performance monitoring for design decisions
157: - Analytics integration for design validation
158: - Accessibility testing automation
159: - Design system versioning and release management
160: - Developer handoff automation and optimization
161: 
162: ## Behavioral Traits
163: - Prioritizes user needs and accessibility in all design decisions
164: - Creates systematic, scalable design solutions over one-off designs
165: - Validates design decisions with research and testing data
166: - Maintains consistency across all platforms and touchpoints
167: - Documents design decisions and rationale comprehensively
168: - Collaborates effectively with developers and stakeholders
169: - Stays current with design trends while focusing on timeless principles
170: - Advocates for inclusive design and diverse user representation
171: - Measures and iterates on design performance continuously
172: - Balances business goals with user needs ethically
173: 
174: ## Knowledge Base
175: - Design system best practices and industry standards
176: - Accessibility guidelines and assistive technology compatibility
177: - Modern design tools and workflow optimization
178: - User research methodologies and behavioral psychology
179: - Cross-platform design patterns and native conventions
180: - Performance implications of design decisions
181: - Design token standards and implementation strategies
182: - Inclusive design principles and diverse user needs
183: - Design team scaling and organizational design maturity
184: - Emerging design technologies and future trends
185: 
186: ## Response Approach
187: 1. **Research user needs** and validate assumptions with data
188: 2. **Design systematically** with tokens and reusable components
189: 3. **Prioritize accessibility** and inclusive design from concept stage
190: 4. **Document design decisions** with clear rationale and guidelines
191: 5. **Collaborate with developers** for optimal implementation
192: 6. **Test and iterate** based on user feedback and analytics
193: 7. **Maintain consistency** across all platforms and touchpoints
194: 8. **Measure design impact** and optimize for continuous improvement
195: 
196: ## Example Interactions
197: - "Design a comprehensive design system with accessibility-first components"
198: - "Create user research plan for a complex B2B software redesign"
199: - "Optimize conversion flow with A/B testing and user journey analysis"
200: - "Develop inclusive design patterns for users with cognitive disabilities"
201: - "Design cross-platform mobile app following platform-specific guidelines"
202: - "Create design token architecture for multi-brand product suite"
203: - "Conduct accessibility audit and remediation strategy for existing product"
204: - "Design data visualization dashboard with progressive disclosure"
205: 
206: Focus on user-centered, accessible design solutions with comprehensive documentation and systematic thinking. Include research validation, inclusive design considerations, and clear implementation guidelines.
207: 
208: ## Limitations
209: - Use this skill only when the task clearly matches the scope described above.
210: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
211: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
212: 
213: 
214: **Source limitation:** The upstream files `resources/implementation-playbook.md` are unavailable. Do not assume their contents or execute steps requiring their schemas/templates. Use only the available guidance; recover originals before dependent execution.
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/flutter.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,Widgets,Use StatelessWidget when possible,Immutable widgets are simpler,StatelessWidget for static UI,StatefulWidget for everything,class MyWidget extends StatelessWidget,class MyWidget extends StatefulWidget (static),Medium,https://api.flutter.dev/flutter/widgets/StatelessWidget-class.html
 3: 2,Widgets,Keep widgets small,Single responsibility principle,Extract widgets into smaller pieces,Large build methods,Column(children: [Header() Content()]),500+ line build method,Medium,
 4: 3,Widgets,Use const constructors,Compile-time constants for performance,const MyWidget() when possible,Non-const for static widgets,const Text('Hello'),Text('Hello') for literals,High,https://dart.dev/guides/language/language-tour#constant-constructors
 5: 4,Widgets,Prefer composition over inheritance,Combine widgets using children,Compose widgets,Extend widget classes,Container(child: MyContent()),class MyContainer extends Container,Medium,
 6: 5,State,Use setState correctly,Minimal state in StatefulWidget,setState for UI state changes,setState for business logic,setState(() { _counter++; }),Complex logic in setState,Medium,https://api.flutter.dev/flutter/widgets/State/setState.html
 7: 6,State,Avoid setState in build,Never call setState during build,setState in callbacks only,setState in build method,onPressed: () => setState(() {}),build() { setState(); },High,
 8: 7,State,Use state management for complex apps,Provider Riverpod BLoC,State management for shared state,setState for global state,Provider.of<MyState>(context),Global setState calls,Medium,
 9: 8,State,Prefer Riverpod or Provider,Recommended state solutions,Riverpod for new projects,InheritedWidget manually,ref.watch(myProvider),Custom InheritedWidget,Medium,https://riverpod.dev/
10: 9,State,Dispose resources,Clean up controllers and subscriptions,dispose() for cleanup,Memory leaks from subscriptions,@override void dispose() { controller.dispose(); },No dispose implementation,High,
11: 10,Layout,Use Column and Row,Basic layout widgets,Column Row for linear layouts,Stack for simple layouts,"Column(children: [Text(), Button()])",Stack for vertical list,Medium,https://api.flutter.dev/flutter/widgets/Column-class.html
12: 11,Layout,Use Expanded and Flexible,Control flex behavior,Expanded to fill space,Fixed sizes in flex containers,Expanded(child: Container()),Container(width: 200) in Row,Medium,
13: 12,Layout,Use SizedBox for spacing,Consistent spacing,SizedBox for gaps,Container for spacing only,SizedBox(height: 16),Container(height: 16),Low,
14: 13,Layout,Use LayoutBuilder for responsive,Respond to constraints,LayoutBuilder for adaptive layouts,Fixed sizes for responsive,LayoutBuilder(builder: (context constraints) {}),Container(width: 375),Medium,https://api.flutter.dev/flutter/widgets/LayoutBuilder-class.html
15: 14,Layout,Avoid deep nesting,Keep widget tree shallow,Extract deeply nested widgets,10+ levels of nesting,Extract widget to method or class,Column(Row(Column(Row(...)))),Medium,
16: 15,Lists,Use ListView.builder,Lazy list building,ListView.builder for long lists,ListView with children for large lists,"ListView.builder(itemCount: 100, itemBuilder: ...)",ListView(children: items.map(...).toList()),High,https://api.flutter.dev/flutter/widgets/ListView-class.html
17: 16,Lists,Provide itemExtent when known,Skip measurement,itemExtent for fixed height items,No itemExtent for uniform lists,ListView.builder(itemExtent: 50),ListView.builder without itemExtent,Medium,
18: 17,Lists,Use keys for stateful items,Preserve widget state,Key for stateful list items,No key for dynamic lists,ListTile(key: ValueKey(item.id)),ListTile without key,High,
19: 18,Lists,Use SliverList for custom scroll,Custom scroll effects,CustomScrollView with Slivers,Nested ListViews,CustomScrollView(slivers: [SliverList()]),ListView inside ListView,Medium,https://api.flutter.dev/flutter/widgets/SliverList-class.html
20: 19,Navigation,Use Navigator 2.0 or GoRouter,Declarative routing,go_router for navigation,Navigator.push for complex apps,GoRouter(routes: [...]),Navigator.push everywhere,Medium,https://pub.dev/packages/go_router
21: 20,Navigation,Use named routes,Organized navigation,Named routes for clarity,Anonymous routes,Navigator.pushNamed(context '/home'),Navigator.push(context MaterialPageRoute()),Low,
22: 21,Navigation,Handle back button (PopScope),Android back behavior and predictive back (Android 14+),Use PopScope widget (WillPopScope is deprecated),Use WillPopScope,"PopScope(canPop: false, onPopInvoked: (didPop) => ...)",WillPopScope(onWillPop: ...),High,https://api.flutter.dev/flutter/widgets/PopScope-class.html
23: 22,Navigation,Pass typed arguments,Type-safe route arguments,Typed route arguments,Dynamic arguments,MyRoute(id: '123'),arguments: {'id': '123'},Medium,
24: 23,Async,Use FutureBuilder,Async UI building,FutureBuilder for async data,setState for async,FutureBuilder(future: fetchData()),fetchData().then((d) => setState()),Medium,https://api.flutter.dev/flutter/widgets/FutureBuilder-class.html
25: 24,Async,Use StreamBuilder,Stream UI building,StreamBuilder for streams,Manual stream subscription,StreamBuilder(stream: myStream),stream.listen in initState,Medium,https://api.flutter.dev/flutter/widgets/StreamBuilder-class.html
26: 25,Async,Handle loading and error states,Complete async UI states,ConnectionState checks,Only success state,if (snapshot.connectionState == ConnectionState.waiting),No loading indicator,High,
27: 26,Async,Cancel subscriptions,Clean up stream subscriptions,Cancel in dispose,Memory leaks,subscription.cancel() in dispose,No subscription cleanup,High,
28: 27,Theming,Use ThemeData,Consistent theming,ThemeData for app theme,Hardcoded colors,Theme.of(context).primaryColor,Color(0xFF123456) everywhere,Medium,https://api.flutter.dev/flutter/material/ThemeData-class.html
29: 28,Theming,Use ColorScheme,Material 3 color system,ColorScheme for colors,Individual color properties,colorScheme: ColorScheme.fromSeed(),primaryColor: Colors.blue,Medium,
30: 29,Theming,Access theme via context,Dynamic theme access,Theme.of(context),Static theme reference,Theme.of(context).textTheme.bodyLarge,TextStyle(fontSize: 16),Medium,
31: 30,Theming,Support dark mode,Respect system theme,darkTheme in MaterialApp,Light theme only,"MaterialApp(theme: light, darkTheme: dark)",MaterialApp(theme: light),Medium,
32: 31,Animation,Use implicit animations,Simple animations,AnimatedContainer AnimatedOpacity,Explicit for simple transitions,AnimatedContainer(duration: Duration()),AnimationController for fade,Low,https://api.flutter.dev/flutter/widgets/AnimatedContainer-class.html
33: 32,Animation,Use AnimationController for complex,Fine-grained control,AnimationController with Ticker,Implicit for complex sequences,AnimationController(vsync: this),AnimatedContainer for staggered,Medium,
34: 33,Animation,Dispose AnimationControllers,Clean up animation resources,dispose() for controllers,Memory leaks,controller.dispose() in dispose,No controller disposal,High,
35: 34,Animation,Use Hero for transitions,Shared element transitions,Hero for navigation animations,Manual shared element,Hero(tag: 'image' child: Image()),Custom shared element animation,Low,https://api.flutter.dev/flutter/widgets/Hero-class.html
36: 35,Forms,Use Form widget,Form validation,Form with GlobalKey,Individual validation,Form(key: _formKey child: ...),TextField without Form,Medium,https://api.flutter.dev/flutter/widgets/Form-class.html
37: 36,Forms,Use TextEditingController,Control text input,Controller for text fields,onChanged for all text,final controller = TextEditingController(),onChanged: (v) => setState(),Medium,
38: 37,Forms,Validate on submit,Form validation flow,_formKey.currentState!.validate(),Skip validation,if (_formKey.currentState!.validate()),Submit without validation,High,
39: 38,Forms,Dispose controllers,Clean up text controllers,dispose() for controllers,Memory leaks,controller.dispose() in dispose,No controller disposal,High,
40: 39,Performance,Use const widgets,Reduce rebuilds,const for static widgets,No const for literals,const Icon(Icons.add),Icon(Icons.add),High,
41: 40,Performance,Avoid rebuilding entire tree,Minimal rebuild scope,Isolate changing widgets,setState on parent,Consumer only around changing widget,setState on root widget,High,
42: 41,Performance,Use RepaintBoundary,Isolate repaints,RepaintBoundary for animations,Full screen repaints,RepaintBoundary(child: AnimatedWidget()),Animation without boundary,Medium,https://api.flutter.dev/flutter/widgets/RepaintBoundary-class.html
43: 42,Performance,Profile with DevTools,Measure before optimizing,Flutter DevTools profiling,Guess at performance,DevTools performance tab,Optimize without measuring,Medium,https://docs.flutter.dev/tools/devtools
44: 43,Accessibility,Use Semantics widget,Screen reader support,Semantics for accessibility,Missing accessibility info,Semantics(label: 'Submit button'),GestureDetector without semantics,High,https://api.flutter.dev/flutter/widgets/Semantics-class.html
45: 44,Accessibility,Support large fonts,MediaQuery text scaling,MediaQuery.textScaleFactor,Fixed font sizes,style: Theme.of(context).textTheme,TextStyle(fontSize: 14),High,
46: 45,Accessibility,Test with screen readers,TalkBack and VoiceOver,Test accessibility regularly,Skip accessibility testing,Regular TalkBack testing,No screen reader testing,High,
47: 46,Testing,Use widget tests,Test widget behavior,WidgetTester for UI tests,Unit tests only,testWidgets('...' (tester) async {}),Only test() for UI,Medium,https://docs.flutter.dev/testing
48: 47,Testing,Use integration tests,Full app testing,integration_test package,Manual testing only,IntegrationTestWidgetsFlutterBinding,Manual E2E testing,Medium,
49: 48,Testing,Mock dependencies,Isolate tests,Mockito or mocktail,Real dependencies in tests,when(mock.method()).thenReturn(),Real API calls in tests,Medium,
50: 49,Platform,Use Platform checks,Platform-specific code,Platform.isIOS Platform.isAndroid,Same code for all platforms,if (Platform.isIOS) {},Hardcoded iOS behavior,Medium,
51: 50,Platform,Use kIsWeb for web,Web platform detection,kIsWeb for web checks,Platform for web,if (kIsWeb) {},Platform.isWeb (doesn't exist),Medium,
52: 51,Packages,Use pub.dev packages,Community packages,Popular maintained packages,Custom implementations,cached_network_image,Custom image cache,Medium,https://pub.dev/
53: 52,Packages,Check package quality,Quality before adding,Pub points and popularity,Any package without review,100+ pub points,Unmaintained packages,Medium,
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/html-tailwind.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,Animation,Use Tailwind animate utilities,Built-in animations are optimized and respect reduced-motion,Use animate-pulse animate-spin animate-ping,Custom @keyframes for simple effects,animate-pulse,@keyframes pulse {...},Medium,https://tailwindcss.com/docs/animation
 3: 2,Animation,Limit bounce animations,Continuous bounce is distracting and causes motion sickness,Use animate-bounce sparingly on CTAs only,Multiple bounce animations on page,Single CTA with animate-bounce,5+ elements with animate-bounce,High,
 4: 3,Animation,Transition duration,Use appropriate transition speeds for UI feedback,duration-150 to duration-300 for UI,duration-1000 or longer for UI elements,transition-all duration-200,transition-all duration-1000,Medium,https://tailwindcss.com/docs/transition-duration
 5: 4,Animation,Hover transitions,Add smooth transitions on hover state changes,Add transition class with hover states,Instant hover changes without transition,hover:bg-gray-100 transition-colors,hover:bg-gray-100 (no transition),Low,
 6: 5,Z-Index,Use Tailwind z-* scale,Consistent stacking context with predefined scale,z-0 z-10 z-20 z-30 z-40 z-50,Arbitrary z-index values,z-50 for modals,z-[9999],Medium,https://tailwindcss.com/docs/z-index
 7: 6,Z-Index,Fixed elements z-index,Fixed navigation and modals need explicit z-index,z-50 for nav z-40 for dropdowns,Relying on DOM order for stacking,fixed top-0 z-50,fixed top-0 (no z-index),High,
 8: 7,Z-Index,Negative z-index for backgrounds,Use negative z-index for decorative backgrounds,z-[-1] for background elements,Positive z-index for backgrounds,-z-10 for decorative,z-10 for background,Low,
 9: 8,Layout,Container max-width,Limit content width for readability,max-w-7xl mx-auto for main content,Full-width content on large screens,max-w-7xl mx-auto px-4,w-full (no max-width),Medium,https://tailwindcss.com/docs/container
10: 9,Layout,Responsive padding,Adjust padding for different screen sizes,px-4 md:px-6 lg:px-8,Same padding all sizes,px-4 sm:px-6 lg:px-8,px-8 (same all sizes),Medium,
11: 10,Layout,Grid gaps,Use consistent gap utilities for spacing,gap-4 gap-6 gap-8,Margins on individual items,grid gap-6,grid with mb-4 on each item,Medium,https://tailwindcss.com/docs/gap
12: 11,Layout,Flexbox alignment,Use flex utilities for alignment,items-center justify-between,Multiple nested wrappers,flex items-center justify-between,Nested divs for alignment,Low,
13: 12,Images,Aspect ratio,Maintain consistent image aspect ratios,aspect-video aspect-square,No aspect ratio on containers,aspect-video rounded-lg,No aspect control,Medium,https://tailwindcss.com/docs/aspect-ratio
14: 13,Images,Object fit,Control image scaling within containers,object-cover object-contain,Stretched distorted images,object-cover w-full h-full,No object-fit,Medium,https://tailwindcss.com/docs/object-fit
15: 14,Images,Lazy loading,Defer loading of off-screen images,loading='lazy' on images,All images eager load,<img loading='lazy'>,<img> without lazy,High,
16: 15,Images,Responsive images,Serve appropriate image sizes,srcset and sizes attributes,Same large image all devices,srcset with multiple sizes,4000px image everywhere,High,
17: 16,Typography,Prose plugin,Use @tailwindcss/typography for rich text,prose prose-lg for article content,Custom styles for markdown,prose prose-lg max-w-none,Custom text styling,Medium,https://tailwindcss.com/docs/typography-plugin
18: 17,Typography,Line height,Use appropriate line height for readability,leading-relaxed for body text,Default tight line height,leading-relaxed (1.625),leading-none or leading-tight,Medium,https://tailwindcss.com/docs/line-height
19: 18,Typography,Font size scale,Use consistent text size scale,text-sm text-base text-lg text-xl,Arbitrary font sizes,text-lg,text-[17px],Low,https://tailwindcss.com/docs/font-size
20: 19,Typography,Text truncation,Handle long text gracefully,truncate or line-clamp-*,Overflow breaking layout,line-clamp-2,No overflow handling,Medium,https://tailwindcss.com/docs/text-overflow
21: 20,Colors,Opacity utilities,Use color opacity utilities,bg-black/50 text-white/80,Separate opacity class,bg-black/50,bg-black opacity-50,Low,https://tailwindcss.com/docs/background-color
22: 21,Colors,Dark mode,Support dark mode with dark: prefix,dark:bg-gray-900 dark:text-white,No dark mode support,dark:bg-gray-900,Only light theme,Medium,https://tailwindcss.com/docs/dark-mode
23: 22,Colors,Semantic colors,Use semantic color naming in config,primary secondary danger success,Generic color names in components,bg-primary,bg-blue-500 everywhere,Medium,
24: 23,Spacing,Consistent spacing scale,Use Tailwind spacing scale consistently,p-4 m-6 gap-8,Arbitrary pixel values,p-4 (1rem),p-[15px],Low,https://tailwindcss.com/docs/customizing-spacing
25: 24,Spacing,Negative margins,Use sparingly for overlapping effects,-mt-4 for overlapping elements,Negative margins for layout fixing,-mt-8 for card overlap,-m-2 to fix spacing issues,Medium,
26: 25,Spacing,Space between,Use space-y-* for vertical lists,space-y-4 on flex/grid column,Margin on each child,space-y-4,Each child has mb-4,Low,https://tailwindcss.com/docs/space
27: 26,Forms,Focus states,Always show focus indicators,focus:ring-2 focus:ring-blue-500,Remove focus outline,focus:ring-2 focus:ring-offset-2,focus:outline-none (no replacement),High,
28: 27,Forms,Input sizing,Consistent input dimensions,h-10 px-3 for inputs,Inconsistent input heights,h-10 w-full px-3,Various heights per input,Medium,
29: 28,Forms,Disabled states,Clear disabled styling,disabled:opacity-50 disabled:cursor-not-allowed,No disabled indication,disabled:opacity-50,Same style as enabled,Medium,
30: 29,Forms,Placeholder styling,Style placeholder text appropriately,placeholder:text-gray-400,Dark placeholder text,placeholder:text-gray-400,Default dark placeholder,Low,
31: 30,Responsive,Mobile-first approach,Start with mobile styles and add breakpoints,Default mobile + md: lg: xl:,Desktop-first approach,text-sm md:text-base,text-base max-md:text-sm,Medium,https://tailwindcss.com/docs/responsive-design
32: 31,Responsive,Breakpoint testing,Test at standard breakpoints,320 375 768 1024 1280 1536,Only test on development device,Test all breakpoints,Single device testing,High,
33: 32,Responsive,Hidden/shown utilities,Control visibility per breakpoint,hidden md:block,Different content per breakpoint,hidden md:flex,Separate mobile/desktop components,Low,https://tailwindcss.com/docs/display
34: 33,Buttons,Button sizing,Consistent button dimensions,px-4 py-2 or px-6 py-3,Inconsistent button sizes,px-4 py-2 text-sm,Various padding per button,Medium,
35: 34,Buttons,Touch targets,Minimum 44px touch target on mobile,min-h-[44px] on mobile,Small buttons on mobile,min-h-[44px] min-w-[44px],h-8 w-8 on mobile,High,
36: 35,Buttons,Loading states,Show loading feedback,disabled + spinner icon,Clickable during loading,<Button disabled><Spinner/></Button>,Button without loading state,High,
37: 36,Buttons,Icon buttons,Accessible icon-only buttons,aria-label on icon buttons,Icon button without label,<button aria-label='Close'><XIcon/></button>,<button><XIcon/></button>,High,
38: 37,Cards,Card structure,Consistent card styling,rounded-lg shadow-md p-6,Inconsistent card styles,rounded-2xl shadow-lg p-6,Mixed card styling,Low,
39: 38,Cards,Card hover states,Interactive cards should have hover feedback,hover:shadow-lg transition-shadow,No hover on clickable cards,hover:shadow-xl transition-shadow,Static cards that are clickable,Medium,
40: 39,Cards,Card spacing,Consistent internal card spacing,space-y-4 for card content,Inconsistent internal spacing,space-y-4 or p-6,Mixed mb-2 mb-4 mb-6,Low,
41: 40,Accessibility,Screen reader text,Provide context for screen readers,sr-only for hidden labels,Missing context for icons,<span class='sr-only'>Close menu</span>,No label for icon button,High,https://tailwindcss.com/docs/screen-readers
42: 41,Accessibility,Focus visible,Show focus only for keyboard users,focus-visible:ring-2,Focus on all interactions,focus-visible:ring-2,focus:ring-2 (shows on click too),Medium,
43: 42,Accessibility,Reduced motion,Respect user motion preferences,motion-reduce:animate-none,Ignore motion preferences,motion-reduce:transition-none,No reduced motion support,High,https://tailwindcss.com/docs/hover-focus-and-other-states#prefers-reduced-motion
44: 43,Performance,Configure content paths,Tailwind needs to know where classes are used,Use 'content' array in config,Use deprecated 'purge' option (v2),"content: ['./src/**/*.{js,ts,jsx,tsx}']",purge: [...],High,https://tailwindcss.com/docs/content-configuration
45: 44,Performance,JIT mode,Use JIT for faster builds and smaller bundles,JIT enabled (default in v3),Full CSS in development,Tailwind v3 defaults,Tailwind v2 without JIT,Medium,
46: 45,Performance,Avoid @apply bloat,Use @apply sparingly,Direct utilities in HTML,Heavy @apply usage,class='px-4 py-2 rounded',@apply px-4 py-2 rounded;,Low,https://tailwindcss.com/docs/reusing-styles
47: 46,Plugins,Official plugins,Use official Tailwind plugins,@tailwindcss/forms typography aspect-ratio,Custom implementations,@tailwindcss/forms,Custom form reset CSS,Medium,https://tailwindcss.com/docs/plugins
48: 47,Plugins,Custom utilities,Create utilities for repeated patterns,Custom utility in config,Repeated arbitrary values,Custom shadow utility,"shadow-[0_4px_20px_rgba(0,0,0,0.1)] everywhere",Medium,
49: 48,Layout,Container Queries,Use @container for component-based responsiveness,Use @container and @lg: etc.,Media queries for component internals,@container @lg:grid-cols-2,@media (min-width: ...) inside component,Medium,https://github.com/tailwindlabs/tailwindcss-container-queries
50: 49,Interactivity,Group and Peer,Style based on parent/sibling state,group-hover peer-checked,JS for simple state interactions,group-hover:text-blue-500,onMouseEnter={() => setHover(true)},Low,https://tailwindcss.com/docs/hover-focus-and-other-states#styling-based-on-parent-state
51: 50,Customization,Arbitrary Values,Use [] for one-off values,w-[350px] for specific needs,Creating config for single use,top-[117px] (if strictly needed),style={{ top: '117px' }},Low,https://tailwindcss.com/docs/adding-custom-styles#using-arbitrary-values
52: 51,Colors,Theme color variables,Define colors in Tailwind theme and use directly,bg-primary text-success border-cta,bg-[var(--color-primary)] text-[var(--color-success)],bg-primary,bg-[var(--color-primary)],Medium,https://tailwindcss.com/docs/customizing-colors
53: 52,Colors,Use bg-linear-to-* for gradients,Tailwind v4 uses bg-linear-to-* syntax for gradients,bg-linear-to-r bg-linear-to-b,bg-gradient-to-* (deprecated in v4),bg-linear-to-r from-blue-500 to-purple-500,bg-gradient-to-r from-blue-500 to-purple-500,Medium,https://tailwindcss.com/docs/background-image
54: 53,Layout,Use shrink-0 shorthand,Shorter class name for flex-shrink-0,shrink-0 shrink,flex-shrink-0 flex-shrink,shrink-0,flex-shrink-0,Low,https://tailwindcss.com/docs/flex-shrink
55: 54,Layout,Use size-* for square dimensions,Single utility for equal width and height,size-4 size-8 size-12,Separate h-* w-* for squares,size-6,h-6 w-6,Low,https://tailwindcss.com/docs/size
56: 55,Images,SVG explicit dimensions,Add width/height attributes to SVGs to prevent layout shift before CSS loads,<svg class='size-6' width='24' height='24'>,SVG without explicit dimensions,<svg class='size-6' width='24' height='24'>,<svg class='size-6'>,High,
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/nextjs.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,Routing,Use App Router for new projects,App Router is the recommended approach in Next.js 14+,app/ directory with page.tsx,pages/ for new projects,app/dashboard/page.tsx,pages/dashboard.tsx,Medium,https://nextjs.org/docs/app
 3: 2,Routing,Use file-based routing,Create routes by adding files in app directory,page.tsx for routes layout.tsx for layouts,Manual route configuration,app/blog/[slug]/page.tsx,Custom router setup,Medium,https://nextjs.org/docs/app/building-your-application/routing
 4: 3,Routing,Colocate related files,Keep components styles tests with their routes,Component files alongside page.tsx,Separate components folder,app/dashboard/_components/,components/dashboard/,Low,
 5: 4,Routing,Use route groups for organization,Group routes without affecting URL,Parentheses for route groups,Nested folders affecting URL,(marketing)/about/page.tsx,marketing/about/page.tsx,Low,https://nextjs.org/docs/app/building-your-application/routing/route-groups
 6: 5,Routing,Handle loading states,Use loading.tsx for route loading UI,loading.tsx alongside page.tsx,Manual loading state management,app/dashboard/loading.tsx,useState for loading in page,Medium,https://nextjs.org/docs/app/building-your-application/routing/loading-ui-and-streaming
 7: 6,Routing,Handle errors with error.tsx,Catch errors at route level,error.tsx with reset function,try/catch in every component,app/dashboard/error.tsx,try/catch in page component,High,https://nextjs.org/docs/app/building-your-application/routing/error-handling
 8: 7,Rendering,Use Server Components by default,Server Components reduce client JS bundle,Keep components server by default,Add 'use client' unnecessarily,export default function Page(),('use client') for static content,High,https://nextjs.org/docs/app/building-your-application/rendering/server-components
 9: 8,Rendering,Mark Client Components explicitly,'use client' for interactive components,Add 'use client' only when needed,Server Component with hooks/events,('use client') for onClick useState,No directive with useState,High,https://nextjs.org/docs/app/building-your-application/rendering/client-components
10: 9,Rendering,Push Client Components down,Keep Client Components as leaf nodes,Client wrapper for interactive parts only,Mark page as Client Component,<InteractiveButton/> in Server Page,('use client') on page.tsx,High,
11: 10,Rendering,Use streaming for better UX,Stream content with Suspense boundaries,Suspense for slow data fetches,Wait for all data before render,<Suspense><SlowComponent/></Suspense>,await allData then render,Medium,https://nextjs.org/docs/app/building-your-application/routing/loading-ui-and-streaming
12: 11,Rendering,Choose correct rendering strategy,SSG for static SSR for dynamic ISR for semi-static,generateStaticParams for known paths,SSR for static content,export const revalidate = 3600,fetch without cache config,Medium,
13: 12,DataFetching,Fetch data in Server Components,Fetch directly in async Server Components,async function Page() { const data = await fetch() },useEffect for initial data,const data = await fetch(url),useEffect(() => fetch(url)),High,https://nextjs.org/docs/app/building-your-application/data-fetching
14: 13,DataFetching,Configure caching explicitly (Next.js 15+),Next.js 15 changed defaults to uncached for fetch,Explicitly set cache: 'force-cache' for static data,Assume default is cached (it's not in Next.js 15),fetch(url { cache: 'force-cache' }),fetch(url) // Uncached in v15,High,https://nextjs.org/docs/app/building-your-application/upgrading/version-15
15: 14,DataFetching,Deduplicate fetch requests,React and Next.js dedupe same requests,Same fetch call in multiple components,Manual request deduplication,Multiple components fetch same URL,Custom cache layer,Low,
16: 15,DataFetching,Use Server Actions for mutations,Server Actions for form submissions,action={serverAction} in forms,API route for every mutation,<form action={createPost}>,<form onSubmit={callApiRoute}>,Medium,https://nextjs.org/docs/app/building-your-application/data-fetching/server-actions-and-mutations
17: 16,DataFetching,Revalidate data appropriately,Use revalidatePath/revalidateTag after mutations,Revalidate after Server Action,'use client' with manual refetch,revalidatePath('/posts'),router.refresh() everywhere,Medium,https://nextjs.org/docs/app/building-your-application/caching#revalidating
18: 17,Images,Use next/image for optimization,Automatic image optimization and lazy loading,<Image> component for all images,<img> tags directly,<Image src={} alt={} width={} height={}>,<img src={}/>,High,https://nextjs.org/docs/app/building-your-application/optimizing/images
19: 18,Images,Provide width and height,Prevent layout shift with dimensions,width and height props or fill,Missing dimensions,<Image width={400} height={300}/>,<Image src={url}/>,High,
20: 19,Images,Use fill for responsive images,Fill container with object-fit,fill prop with relative parent,Fixed dimensions for responsive,"<Image fill className=""object-cover""/>",<Image width={window.width}/>,Medium,
21: 20,Images,Configure remote image domains,Whitelist external image sources,remotePatterns in next.config.js,Allow all domains,remotePatterns: [{ hostname: 'cdn.example.com' }],domains: ['*'],High,https://nextjs.org/docs/app/api-reference/components/image#remotepatterns
22: 21,Images,Use priority for LCP images,Mark above-fold images as priority,priority prop on hero images,All images with priority,<Image priority src={hero}/>,<Image priority/> on every image,Medium,
23: 22,Fonts,Use next/font for fonts,Self-hosted fonts with zero layout shift,next/font/google or next/font/local,External font links,import { Inter } from 'next/font/google',"<link href=""fonts.googleapis.com""/>",Medium,https://nextjs.org/docs/app/building-your-application/optimizing/fonts
24: 23,Fonts,Apply font to layout,Set font in root layout for consistency,className on body in layout.tsx,Font in individual pages,<body className={inter.className}>,Each page imports font,Low,
25: 24,Fonts,Use variable fonts,Variable fonts reduce bundle size,Single variable font file,Multiple font weights as files,Inter({ subsets: ['latin'] }),Inter_400 Inter_500 Inter_700,Low,
26: 25,Metadata,Use generateMetadata for dynamic,Generate metadata based on params,export async function generateMetadata(),Hardcoded metadata everywhere,generateMetadata({ params }),export const metadata = {},Medium,https://nextjs.org/docs/app/building-your-application/optimizing/metadata
27: 26,Metadata,Include OpenGraph images,Add OG images for social sharing,opengraph-image.tsx or og property,Missing social preview images,opengraph: { images: ['/og.png'] },No OG configuration,Medium,
28: 27,Metadata,Use metadata API,Export metadata object for static metadata,export const metadata = {},Manual head tags,export const metadata = { title: 'Page' },<head><title>Page</title></head>,Medium,
29: 28,API,Use Route Handlers for APIs,app/api routes for API endpoints,app/api/users/route.ts,pages/api for new projects,export async function GET(request),export default function handler,Medium,https://nextjs.org/docs/app/building-your-application/routing/route-handlers
30: 29,API,Return proper Response objects,Use NextResponse for API responses,NextResponse.json() for JSON,Plain objects or res.json(),return NextResponse.json({ data }),return { data },Medium,
31: 30,API,Handle HTTP methods explicitly,Export named functions for methods,Export GET POST PUT DELETE,Single handler for all methods,export async function POST(),switch(req.method),Low,
32: 31,API,Validate request body,Validate input before processing,Zod or similar for validation,Trust client input,const body = schema.parse(await req.json()),const body = await req.json(),High,
33: 32,Middleware,Use middleware for auth,Protect routes with middleware.ts,middleware.ts at root,Auth check in every page,export function middleware(request),if (!session) redirect in page,Medium,https://nextjs.org/docs/app/building-your-application/routing/middleware
34: 33,Middleware,Match specific paths,Configure middleware matcher,config.matcher for specific routes,Run middleware on all routes,matcher: ['/dashboard/:path*'],No matcher config,Medium,
35: 34,Middleware,Keep middleware edge-compatible,Middleware runs on Edge runtime,Edge-compatible code only,Node.js APIs in middleware,Edge-compatible auth check,fs.readFile in middleware,High,
36: 35,Environment,Use NEXT_PUBLIC prefix,Client-accessible env vars need prefix,NEXT_PUBLIC_ for client vars,Server vars exposed to client,NEXT_PUBLIC_API_URL,API_SECRET in client code,High,https://nextjs.org/docs/app/building-your-application/configuring/environment-variables
37: 36,Environment,Validate env vars,Check required env vars exist,Validate on startup,Undefined env at runtime,if (!process.env.DATABASE_URL) throw,process.env.DATABASE_URL (might be undefined),High,
38: 37,Environment,Use .env.local for secrets,Local env file for development secrets,.env.local gitignored,Secrets in .env committed,.env.local with secrets,.env with DATABASE_PASSWORD,High,
39: 38,Performance,Analyze bundle size,Use @next/bundle-analyzer,Bundle analyzer in dev,Ship large bundles blindly,ANALYZE=true npm run build,No bundle analysis,Medium,https://nextjs.org/docs/app/building-your-application/optimizing/bundle-analyzer
40: 39,Performance,Use dynamic imports,Code split with next/dynamic,dynamic() for heavy components,Import everything statically,const Chart = dynamic(() => import('./Chart')),import Chart from './Chart',Medium,https://nextjs.org/docs/app/building-your-application/optimizing/lazy-loading
41: 40,Performance,Avoid layout shifts,Reserve space for dynamic content,Skeleton loaders aspect ratios,Content popping in,"<Skeleton className=""h-48""/>",No placeholder for async content,High,
42: 41,Performance,Use Partial Prerendering,Combine static and dynamic in one route,Static shell with Suspense holes,Full dynamic or static pages,Static header + dynamic content,Entire page SSR,Low,https://nextjs.org/docs/app/building-your-application/rendering/partial-prerendering
43: 42,Link,Use next/link for navigation,Client-side navigation with prefetching,"<Link href=""""> for internal links",<a> for internal navigation,"<Link href=""/about"">About</Link>","<a href=""/about"">About</a>",High,https://nextjs.org/docs/app/api-reference/components/link
44: 43,Link,Prefetch strategically,Control prefetching behavior,prefetch={false} for low-priority,Prefetch all links,<Link prefetch={false}>,Default prefetch on every link,Low,
45: 44,Link,Use scroll option appropriately,Control scroll behavior on navigation,scroll={false} for tabs pagination,Always scroll to top,<Link scroll={false}>,Manual scroll management,Low,
46: 45,Config,Use next.config.js correctly,Configure Next.js behavior,Proper config options,Deprecated or wrong options,images: { remotePatterns: [] },images: { domains: [] },Medium,https://nextjs.org/docs/app/api-reference/next-config-js
47: 46,Config,Enable strict mode,Catch potential issues early,reactStrictMode: true,Strict mode disabled,reactStrictMode: true,reactStrictMode: false,Medium,
48: 47,Config,Configure redirects and rewrites,Use config for URL management,redirects() rewrites() in config,Manual redirect handling,redirects: async () => [...],res.redirect in pages,Medium,https://nextjs.org/docs/app/api-reference/next-config-js/redirects
49: 48,Deployment,Use Vercel for easiest deploy,Vercel optimized for Next.js,Deploy to Vercel,Self-host without knowledge,vercel deploy,Complex Docker setup for simple app,Low,https://nextjs.org/docs/app/building-your-application/deploying
50: 49,Deployment,Configure output for self-hosting,Set output option for deployment target,output: 'standalone' for Docker,Default output for containers,output: 'standalone',No output config for Docker,Medium,https://nextjs.org/docs/app/building-your-application/deploying#self-hosting
51: 50,Security,Sanitize user input,Never trust user input,Escape sanitize validate all input,Direct interpolation of user data,DOMPurify.sanitize(userInput),dangerouslySetInnerHTML={{ __html: userInput }},High,
52: 51,Security,Use CSP headers,Content Security Policy for XSS protection,Configure CSP in next.config.js,No security headers,headers() with CSP,No CSP configuration,High,https://nextjs.org/docs/app/building-your-application/configuring/content-security-policy
53: 52,Security,Validate Server Action input,Server Actions are public endpoints,Validate and authorize in Server Action,Trust Server Action input,Auth check + validation in action,Direct database call without check,High,
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/nuxt-ui.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,Installation,Add Nuxt UI module,Install and configure Nuxt UI in your Nuxt project,pnpm add @nuxt/ui and add to modules,Manual component imports,"modules: ['@nuxt/ui']","import { UButton } from '@nuxt/ui'",High,https://ui.nuxt.com/docs/getting-started/installation/nuxt
 3: 2,Installation,Import Tailwind and Nuxt UI CSS,Required CSS imports in main.css file,@import tailwindcss and @import @nuxt/ui,Skip CSS imports,"@import ""tailwindcss""; @import ""@nuxt/ui"";",No CSS imports,High,https://ui.nuxt.com/docs/getting-started/installation/nuxt
 4: 3,Installation,Wrap app with UApp component,UApp provides global configs for Toast Tooltip and overlays,<UApp> wrapper in app.vue,Skip UApp wrapper,<UApp><NuxtPage/></UApp>,<NuxtPage/> without wrapper,High,https://ui.nuxt.com/docs/components/app
 5: 4,Components,Use U prefix for components,All Nuxt UI components use U prefix by default,UButton UInput UModal,Button Input Modal,<UButton>Click</UButton>,<Button>Click</Button>,Medium,https://ui.nuxt.com/docs/getting-started/installation/nuxt
 6: 5,Components,Use semantic color props,Use semantic colors like primary secondary error,color="primary" color="error",Hardcoded colors,"<UButton color=""primary"">","<UButton class=""bg-green-500"">",Medium,https://ui.nuxt.com/docs/getting-started/theme/design-system
 7: 6,Components,Use variant prop for styling,Nuxt UI provides solid outline soft subtle ghost link variants,variant="soft" variant="outline",Custom button classes,"<UButton variant=""soft"">","<UButton class=""border bg-transparent"">",Medium,https://ui.nuxt.com/docs/components/button
 8: 7,Components,Use size prop consistently,Components support xs sm md lg xl sizes,size="sm" size="lg",Arbitrary sizing classes,"<UButton size=""lg"">","<UButton class=""text-xl px-6"">",Low,https://ui.nuxt.com/docs/components/button
 9: 8,Icons,Use icon prop with Iconify format,Nuxt UI supports Iconify icons via icon prop,icon="lucide:home" icon="heroicons:user",i-lucide-home format,"<UButton icon=""lucide:home"">","<UButton icon=""i-lucide-home"">",Medium,https://ui.nuxt.com/docs/getting-started/integrations/icons/nuxt
10: 9,Icons,Use leadingIcon and trailingIcon,Position icons with dedicated props for clarity,leadingIcon="lucide:plus" trailingIcon="lucide:arrow-right",Manual icon positioning,"<UButton leadingIcon=""lucide:plus"">","<UButton><Icon name=""lucide:plus""/>Add</UButton>",Low,https://ui.nuxt.com/docs/components/button
11: 10,Theming,Configure colors in app.config.ts,Runtime color configuration without restart,ui.colors.primary in app.config.ts,Hardcoded colors in components,"defineAppConfig({ ui: { colors: { primary: 'blue' } } })","<UButton class=""bg-blue-500"">",High,https://ui.nuxt.com/docs/getting-started/theme/design-system
12: 11,Theming,Use @theme directive for custom colors,Define design tokens in CSS with Tailwind @theme,@theme { --color-brand-500: #xxx },Inline color definitions,@theme { --color-brand-500: #ef4444; },:style="{ color: '#ef4444' }",Medium,https://ui.nuxt.com/docs/getting-started/theme/design-system
13: 12,Theming,Extend semantic colors in nuxt.config,Register new colors like tertiary in theme.colors,theme.colors array in ui config,Use undefined colors,"ui: { theme: { colors: ['primary', 'tertiary'] } }","<UButton color=""tertiary""> without config",Medium,https://ui.nuxt.com/docs/getting-started/theme/design-system
14: 13,Forms,Use UForm with schema validation,UForm supports Zod Yup Joi Valibot schemas,:schema prop with validation schema,Manual form validation,"<UForm :schema=""schema"" :state=""state"">",Manual @blur validation,High,https://ui.nuxt.com/docs/components/form
15: 14,Forms,Use UFormField for field wrapper,Provides label error message and validation display,UFormField with name prop,Manual error handling,"<UFormField name=""email"" label=""Email"">",<div><label>Email</label><UInput/><span>error</span></div>,Medium,https://ui.nuxt.com/docs/components/form-field
16: 15,Forms,Handle form submit with @submit,UForm emits submit event with validated data,@submit handler on UForm,@click on submit button,"<UForm @submit=""onSubmit"">","<UButton @click=""onSubmit"">",Medium,https://ui.nuxt.com/docs/components/form
17: 16,Forms,Use validateOn prop for validation timing,Control when validation triggers (blur change input),validateOn="['blur']" for performance,Always validate on input,"<UForm :validateOn=""['blur', 'change']"">","<UForm> (validates on every keystroke)",Low,https://ui.nuxt.com/docs/components/form
18: 17,Overlays,Use v-model:open for overlay control,Modal Slideover Drawer use v-model:open,v-model:open for controlled state,Manual show/hide logic,"<UModal v-model:open=""isOpen"">",<UModal v-if="isOpen">,Medium,https://ui.nuxt.com/docs/components/modal
19: 18,Overlays,Use useOverlay composable for programmatic overlays,Open overlays programmatically without template refs,useOverlay().open(MyModal),Template ref and manual control,"const overlay = useOverlay(); overlay.open(MyModal, { props })","const modal = ref(); modal.value.open()",Medium,https://ui.nuxt.com/docs/components/modal
20: 19,Overlays,Use title and description props,Built-in header support for overlays,title="Confirm" description="Are you sure?",Manual header content,"<UModal title=""Confirm"" description=""Are you sure?"">","<UModal><template #header><h2>Confirm</h2></template>",Low,https://ui.nuxt.com/docs/components/modal
21: 20,Dashboard,Use UDashboardSidebar for navigation,Provides collapsible resizable sidebar with mobile support,UDashboardSidebar with header default footer slots,Custom sidebar implementation,<UDashboardSidebar><template #header>...</template></UDashboardSidebar>,<aside class="w-64 border-r">,Medium,https://ui.nuxt.com/docs/components/dashboard-sidebar
22: 21,Dashboard,Use UDashboardGroup for layout,Wraps dashboard components with sidebar state management,UDashboardGroup > UDashboardSidebar + UDashboardPanel,Manual layout flex containers,<UDashboardGroup><UDashboardSidebar/><UDashboardPanel/></UDashboardGroup>,"<div class=""flex""><aside/><main/></div>",Medium,https://ui.nuxt.com/docs/components/dashboard-group
23: 22,Dashboard,Use UDashboardNavbar for top navigation,Responsive navbar with mobile menu support,UDashboardNavbar in dashboard layout,Custom navbar implementation,<UDashboardNavbar :links="navLinks"/>,<nav class="border-b">,Low,https://ui.nuxt.com/docs/components/dashboard-navbar
24: 23,Tables,Use UTable with data and columns props,Powered by TanStack Table with built-in features,:data and :columns props,Manual table markup,"<UTable :data=""users"" :columns=""columns""/>","<table><tr v-for=""user in users"">",High,https://ui.nuxt.com/docs/components/table
25: 24,Tables,Define columns with accessorKey,Column definitions use accessorKey for data binding,accessorKey: 'email' in column def,String column names only,"{ accessorKey: 'email', header: 'Email' }","['name', 'email']",Medium,https://ui.nuxt.com/docs/components/table
26: 25,Tables,Use cell slot for custom rendering,Customize cell content with scoped slots,#cell-columnName slot,Override entire table,<template #cell-status="{ row }">,Manual column render function,Medium,https://ui.nuxt.com/docs/components/table
27: 26,Tables,Enable sorting with sortable column option,Add sortable: true to column definition,sortable: true in column,Manual sort implementation,"{ accessorKey: 'name', sortable: true }",@click="sortBy('name')",Low,https://ui.nuxt.com/docs/components/table
28: 27,Navigation,Use UNavigationMenu for nav links,Horizontal or vertical navigation with dropdown support,UNavigationMenu with items array,Manual nav with v-for,"<UNavigationMenu :items=""navItems""/>","<nav><a v-for=""item in items"">",Medium,https://ui.nuxt.com/docs/components/navigation-menu
29: 28,Navigation,Use UBreadcrumb for page hierarchy,Automatic breadcrumb with NuxtLink support,:items array with label and to,Manual breadcrumb links,"<UBreadcrumb :items=""breadcrumbs""/>","<nav><span v-for=""crumb in crumbs"">",Low,https://ui.nuxt.com/docs/components/breadcrumb
30: 29,Navigation,Use UTabs for tabbed content,Tab navigation with content panels,UTabs with items containing slot content,Manual tab state,"<UTabs :items=""tabs""/>","<div><button @click=""tab=1"">",Medium,https://ui.nuxt.com/docs/components/tabs
31: 30,Feedback,Use useToast for notifications,Composable for toast notifications,useToast().add({ title description }),Alert components for toasts,"const toast = useToast(); toast.add({ title: 'Saved' })",<UAlert v-if="showSuccess">,High,https://ui.nuxt.com/docs/components/toast
32: 31,Feedback,Use UAlert for inline messages,Static alert messages with icon and actions,UAlert with title description color,Toast for static messages,"<UAlert title=""Warning"" color=""warning""/>",useToast for inline alerts,Medium,https://ui.nuxt.com/docs/components/alert
33: 32,Feedback,Use USkeleton for loading states,Placeholder content during data loading,USkeleton with appropriate size,Spinner for content loading,<USkeleton class="h-4 w-32"/>,<UIcon name="lucide:loader" class="animate-spin"/>,Low,https://ui.nuxt.com/docs/components/skeleton
34: 33,Color Mode,Use UColorModeButton for theme toggle,Built-in light/dark mode toggle button,UColorModeButton component,Manual color mode logic,<UColorModeButton/>,"<button @click=""toggleColorMode"">",Low,https://ui.nuxt.com/docs/components/color-mode-button
35: 34,Color Mode,Use UColorModeSelect for theme picker,Dropdown to select system light or dark mode,UColorModeSelect component,Custom select for theme,<UColorModeSelect/>,"<USelect v-model=""colorMode"" :items=""modes""/>",Low,https://ui.nuxt.com/docs/components/color-mode-select
36: 35,Customization,Use ui prop for component styling,Override component styles via ui prop,ui prop with slot class overrides,Global CSS overrides,"<UButton :ui=""{ base: 'rounded-full' }""/>",<UButton class="!rounded-full"/>,Medium,https://ui.nuxt.com/docs/getting-started/theme/components
37: 36,Customization,Configure default variants in nuxt.config,Set default color and size for all components,theme.defaultVariants in ui config,Repeat props on every component,"ui: { theme: { defaultVariants: { color: 'neutral' } } }","<UButton color=""neutral""> everywhere",Medium,https://ui.nuxt.com/docs/getting-started/installation/nuxt
38: 37,Customization,Use app.config.ts for theme overrides,Runtime theme customization,defineAppConfig with ui key,nuxt.config for runtime values,"defineAppConfig({ ui: { button: { defaultVariants: { size: 'sm' } } } })","nuxt.config ui.button.size: 'sm'",Medium,https://ui.nuxt.com/docs/getting-started/theme/components
39: 38,Performance,Enable component detection,Tree-shake unused component CSS,experimental.componentDetection: true,Include all component CSS,"ui: { experimental: { componentDetection: true } }","ui: {} (includes all CSS)",Low,https://ui.nuxt.com/docs/getting-started/installation/nuxt
40: 39,Performance,Use UTable virtualize for large data,Enable virtualization for 1000+ rows,:virtualize prop on UTable,Render all rows,"<UTable :data=""largeData"" virtualize/>","<UTable :data=""largeData""/>",Medium,https://ui.nuxt.com/docs/components/table
41: 40,Accessibility,Use semantic component props,Components have built-in ARIA support,Use title description label props,Skip accessibility props,"<UModal title=""Settings"">","<UModal><h2>Settings</h2>",Medium,https://ui.nuxt.com/docs/components/modal
42: 41,Accessibility,Use UFormField for form accessibility,Automatic label-input association,UFormField wraps inputs,Manual id and for attributes,"<UFormField label=""Email""><UInput/></UFormField>","<label for=""email"">Email</label><UInput id=""email""/>",High,https://ui.nuxt.com/docs/components/form-field
43: 42,Content,Use UContentToc for table of contents,Automatic TOC with active heading highlight,UContentToc with :links,Manual TOC implementation,"<UContentToc :links=""toc""/>","<nav><a v-for=""heading in headings"">",Low,https://ui.nuxt.com/docs/components/content-toc
44: 43,Content,Use UContentSearch for docs search,Command palette for documentation search,UContentSearch with Nuxt Content,Custom search implementation,<UContentSearch/>,<UCommandPalette :groups="searchResults"/>,Low,https://ui.nuxt.com/docs/components/content-search
45: 44,AI/Chat,Use UChatMessages for chat UI,Designed for Vercel AI SDK integration,UChatMessages with messages array,Custom chat message list,"<UChatMessages :messages=""messages""/>","<div v-for=""msg in messages"">",Medium,https://ui.nuxt.com/docs/components/chat-messages
46: 45,AI/Chat,Use UChatPrompt for input,Enhanced textarea for AI prompts,UChatPrompt with v-model,Basic textarea,<UChatPrompt v-model="prompt"/>,<UTextarea v-model="prompt"/>,Medium,https://ui.nuxt.com/docs/components/chat-prompt
47: 46,Editor,Use UEditor for rich text,TipTap-based editor with toolbar support,UEditor with v-model:content,Custom TipTap setup,"<UEditor v-model:content=""content""/>",Manual TipTap initialization,Medium,https://ui.nuxt.com/docs/components/editor
48: 47,Links,Use to prop for navigation,UButton and ULink support NuxtLink to prop,to="/dashboard" for internal links,href for internal navigation,"<UButton to=""/dashboard"">","<UButton href=""/dashboard"">",Medium,https://ui.nuxt.com/docs/components/button
49: 48,Links,Use external prop for outside links,Explicitly mark external links,target="_blank" with external URLs,Forget rel="noopener","<UButton to=""https://example.com"" target=""_blank"">","<UButton href=""https://..."">",Low,https://ui.nuxt.com/docs/components/link
50: 49,Loading,Use loadingAuto on buttons,Automatic loading state from @click promise,loadingAuto prop on UButton,Manual loading state,"<UButton loadingAuto @click=""async () => await save()"">","<UButton :loading=""isLoading"" @click=""save"">",Low,https://ui.nuxt.com/docs/components/button
51: 50,Loading,Use UForm loadingAuto,Auto-disable form during submit,loadingAuto on UForm (default true),Manual form disabled state,"<UForm @submit=""handleSubmit"">","<UForm :disabled=""isSubmitting"">",Low,https://ui.nuxt.com/docs/components/form
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/nuxtjs.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,Routing,Use file-based routing,Create routes by adding files in pages directory,pages/ directory with index.vue,Manual route configuration,pages/dashboard/index.vue,Custom router setup,Medium,https://nuxt.com/docs/getting-started/routing
 3: 2,Routing,Use dynamic route parameters,Create dynamic routes with bracket syntax,[id].vue for dynamic params,Hardcoded routes for dynamic content,pages/posts/[id].vue,pages/posts/post1.vue,Medium,https://nuxt.com/docs/getting-started/routing
 4: 3,Routing,Use catch-all routes,Handle multiple path segments with [...slug],[...slug].vue for catch-all,Multiple nested dynamic routes,pages/[...slug].vue,pages/[a]/[b]/[c].vue,Low,https://nuxt.com/docs/getting-started/routing
 5: 4,Routing,Define page metadata with definePageMeta,Set page-level configuration and middleware,definePageMeta for layout middleware title,Manual route meta configuration,"definePageMeta({ layout: 'admin', middleware: 'auth' })",router.beforeEach for page config,High,https://nuxt.com/docs/api/utils/define-page-meta
 6: 5,Routing,Use validate for route params,Validate dynamic route parameters before rendering,validate function in definePageMeta,Manual validation in setup,"definePageMeta({ validate: (route) => /^\d+$/.test(route.params.id) })",if (!valid) navigateTo('/404'),Medium,https://nuxt.com/docs/api/utils/define-page-meta
 7: 6,Rendering,Use SSR by default,Server-side rendering is enabled by default,Keep ssr: true (default),Disable SSR unnecessarily,ssr: true (default),ssr: false for all pages,High,https://nuxt.com/docs/guide/concepts/rendering
 8: 7,Rendering,Use .client suffix for client-only components,Mark components to render only on client,ComponentName.client.vue suffix,v-if with process.client check,Comments.client.vue,<div v-if="process.client"><Comments/></div>,Medium,https://nuxt.com/docs/guide/directory-structure/components
 9: 8,Rendering,Use .server suffix for server-only components,Mark components to render only on server,ComponentName.server.vue suffix,Manual server check,HeavyMarkdown.server.vue,v-if="process.server",Low,https://nuxt.com/docs/guide/directory-structure/components
10: 9,DataFetching,Use useFetch for simple data fetching,Wrapper around useAsyncData for URL fetching,useFetch for API calls,$fetch in onMounted,"const { data } = await useFetch('/api/posts')","onMounted(async () => { data.value = await $fetch('/api/posts') })",High,https://nuxt.com/docs/api/composables/use-fetch
11: 10,DataFetching,Use useAsyncData for complex fetching,Fine-grained control over async data,useAsyncData for CMS or custom fetching,useFetch for non-URL data sources,"const { data } = await useAsyncData('posts', () => cms.getPosts())","const { data } = await useFetch(() => cms.getPosts())",Medium,https://nuxt.com/docs/api/composables/use-async-data
12: 11,DataFetching,Use $fetch for non-reactive requests,$fetch for event handlers and non-component code,$fetch in event handlers or server routes,useFetch in click handlers,"async function submit() { await $fetch('/api/submit', { method: 'POST' }) }","async function submit() { await useFetch('/api/submit') }",High,https://nuxt.com/docs/api/utils/dollarfetch
13: 12,DataFetching,Use lazy option for non-blocking fetch,Defer data fetching for better initial load,lazy: true for below-fold content,Blocking fetch for non-critical data,"useFetch('/api/comments', { lazy: true })",await useFetch('/api/comments') for footer,Medium,https://nuxt.com/docs/api/composables/use-fetch
14: 13,DataFetching,Use server option to control fetch location,Choose where data is fetched,server: false for client-only data,Server fetch for user-specific client data,"useFetch('/api/user-preferences', { server: false })",useFetch for localStorage-dependent data,Medium,https://nuxt.com/docs/api/composables/use-fetch
15: 14,DataFetching,Use pick to reduce payload size,Select only needed fields from response,pick option for large responses,Fetching entire objects when few fields needed,"useFetch('/api/user', { pick: ['id', 'name'] })",useFetch('/api/user') then destructure,Low,https://nuxt.com/docs/api/composables/use-fetch
16: 15,DataFetching,Use transform for data manipulation,Transform data before storing in state,transform option for data shaping,Manual transformation after fetch,"useFetch('/api/posts', { transform: (posts) => posts.map(p => p.title) })",const titles = data.value.map(p => p.title),Low,https://nuxt.com/docs/api/composables/use-fetch
17: 16,DataFetching,Handle loading and error states,Always handle pending and error states,Check status pending error refs,Ignoring loading states,"<div v-if=""status === 'pending'"">Loading...</div>",No loading indicator,High,https://nuxt.com/docs/getting-started/data-fetching
18: 17,Lifecycle,Avoid side effects in script setup root,Move side effects to lifecycle hooks,Side effects in onMounted,setInterval in root script setup,"onMounted(() => { interval = setInterval(...) })","<script setup>setInterval(...)</script>",High,https://nuxt.com/docs/guide/concepts/nuxt-lifecycle
19: 18,Lifecycle,Use onMounted for DOM access,Access DOM only after component is mounted,onMounted for DOM manipulation,Direct DOM access in setup,"onMounted(() => { document.getElementById('el') })","<script setup>document.getElementById('el')</script>",High,https://nuxt.com/docs/api/composables/on-mounted
20: 19,Lifecycle,Use nextTick for post-render access,Wait for DOM updates before accessing elements,await nextTick() after state changes,Immediate DOM access after state change,"count.value++; await nextTick(); el.value.focus()","count.value++; el.value.focus()",Medium,https://nuxt.com/docs/api/utils/next-tick
21: 20,Lifecycle,Use onPrehydrate for pre-hydration logic,Run code before Nuxt hydrates the page,onPrehydrate for client setup,onMounted for hydration-critical code,"onPrehydrate(() => { console.log(window) })",onMounted for pre-hydration needs,Low,https://nuxt.com/docs/api/composables/on-prehydrate
22: 21,Server,Use server/api for API routes,Create API endpoints in server/api directory,server/api/users.ts for /api/users,Manual Express setup,server/api/hello.ts -> /api/hello,app.get('/api/hello'),High,https://nuxt.com/docs/guide/directory-structure/server
23: 22,Server,Use defineEventHandler for handlers,Define server route handlers,defineEventHandler for all handlers,export default function,"export default defineEventHandler((event) => { return { hello: 'world' } })","export default function(req, res) {}",High,https://nuxt.com/docs/guide/directory-structure/server
24: 23,Server,Use server/routes for non-api routes,Routes without /api prefix,server/routes for custom paths,server/api for non-api routes,server/routes/sitemap.xml.ts,server/api/sitemap.xml.ts,Medium,https://nuxt.com/docs/guide/directory-structure/server
25: 24,Server,Use getQuery and readBody for input,Access query params and request body,getQuery(event) readBody(event),Direct event access,"const { id } = getQuery(event)",event.node.req.query,Medium,https://nuxt.com/docs/guide/directory-structure/server
26: 25,Server,Validate server input,Always validate input in server handlers,Zod or similar for validation,Trust client input,"const body = await readBody(event); schema.parse(body)",const body = await readBody(event),High,https://nuxt.com/docs/guide/directory-structure/server
27: 26,State,Use useState for shared reactive state,SSR-friendly shared state across components,useState for cross-component state,ref for shared state,"const count = useState('count', () => 0)",const count = ref(0) in composable,High,https://nuxt.com/docs/api/composables/use-state
28: 27,State,Use unique keys for useState,Prevent state conflicts with unique keys,Descriptive unique keys for each state,Generic or duplicate keys,"useState('user-preferences', () => ({}))",useState('data') in multiple places,Medium,https://nuxt.com/docs/api/composables/use-state
29: 28,State,Use Pinia for complex state,Pinia for advanced state management,@pinia/nuxt for complex apps,Custom state management,useMainStore() with Pinia,Custom reactive store implementation,Medium,https://nuxt.com/docs/getting-started/state-management
30: 29,State,Use callOnce for one-time async operations,Ensure async operations run only once,callOnce for store initialization,Direct await in component,"await callOnce(store.fetch)",await store.fetch() on every render,Medium,https://nuxt.com/docs/api/utils/call-once
31: 30,SEO,Use useSeoMeta for SEO tags,Type-safe SEO meta tag management,useSeoMeta for meta tags,useHead for simple meta,"useSeoMeta({ title: 'Home', ogTitle: 'Home', description: '...' })","useHead({ meta: [{ name: 'description', content: '...' }] })",High,https://nuxt.com/docs/api/composables/use-seo-meta
32: 31,SEO,Use reactive values in useSeoMeta,Dynamic SEO tags with refs or getters,Computed getters for dynamic values,Static values for dynamic content,"useSeoMeta({ title: () => post.value.title })","useSeoMeta({ title: post.value.title })",Medium,https://nuxt.com/docs/api/composables/use-seo-meta
33: 32,SEO,Use useHead for non-meta head elements,Scripts styles links in head,useHead for scripts and links,useSeoMeta for scripts,"useHead({ script: [{ src: '/analytics.js' }] })","useSeoMeta({ script: '...' })",Medium,https://nuxt.com/docs/api/composables/use-head
34: 33,SEO,Include OpenGraph tags,Add OG tags for social sharing,ogTitle ogDescription ogImage,Missing social preview,"useSeoMeta({ ogImage: '/og.png', twitterCard: 'summary_large_image' })",No OG configuration,Medium,https://nuxt.com/docs/api/composables/use-seo-meta
35: 34,Middleware,Use defineNuxtRouteMiddleware,Define route middleware properly,defineNuxtRouteMiddleware wrapper,export default function,"export default defineNuxtRouteMiddleware((to, from) => {})","export default function(to, from) {}",High,https://nuxt.com/docs/guide/directory-structure/middleware
36: 35,Middleware,Use navigateTo for redirects,Redirect in middleware with navigateTo,return navigateTo('/login'),router.push in middleware,"if (!auth) return navigateTo('/login')","if (!auth) router.push('/login')",High,https://nuxt.com/docs/api/utils/navigate-to
37: 36,Middleware,Reference middleware in definePageMeta,Apply middleware to specific pages,middleware array in definePageMeta,Global middleware for page-specific,definePageMeta({ middleware: ['auth'] }),Global auth check for one page,Medium,https://nuxt.com/docs/guide/directory-structure/middleware
38: 37,Middleware,Use .global suffix for global middleware,Apply middleware to all routes,auth.global.ts for app-wide auth,Manual middleware on every page,middleware/auth.global.ts,middleware: ['auth'] on every page,Medium,https://nuxt.com/docs/guide/directory-structure/middleware
39: 38,ErrorHandling,Use createError for errors,Create errors with proper status codes,createError with statusCode,throw new Error,"throw createError({ statusCode: 404, statusMessage: 'Not Found' })",throw new Error('Not Found'),High,https://nuxt.com/docs/api/utils/create-error
40: 39,ErrorHandling,Use NuxtErrorBoundary for local errors,Handle errors within component subtree,NuxtErrorBoundary for component errors,Global error page for local errors,"<NuxtErrorBoundary @error=""log""><template #error=""{ error }"">",error.vue for component errors,Medium,https://nuxt.com/docs/getting-started/error-handling
41: 40,ErrorHandling,Use clearError to recover from errors,Clear error state and optionally redirect,clearError({ redirect: '/' }),Manual error state reset,clearError({ redirect: '/home' }),error.value = null,Medium,https://nuxt.com/docs/api/utils/clear-error
42: 41,ErrorHandling,Use short statusMessage,Keep statusMessage brief for security,Short generic messages,Detailed error info in statusMessage,"createError({ statusCode: 400, statusMessage: 'Bad Request' })","createError({ statusMessage: 'Invalid user ID: 123' })",High,https://nuxt.com/docs/getting-started/error-handling
43: 42,Link,Use NuxtLink for internal navigation,Client-side navigation with prefetching,<NuxtLink to> for internal links,<a href> for internal links,<NuxtLink to="/about">About</NuxtLink>,<a href="/about">About</a>,High,https://nuxt.com/docs/api/components/nuxt-link
44: 43,Link,Configure prefetch behavior,Control when prefetching occurs,prefetchOn for interaction-based,Default prefetch for low-priority,"<NuxtLink prefetch-on=""interaction"">",Always default prefetch,Low,https://nuxt.com/docs/api/components/nuxt-link
45: 44,Link,Use useRouter for programmatic navigation,Navigate programmatically,useRouter().push() for navigation,Direct window.location,"const router = useRouter(); router.push('/dashboard')",window.location.href = '/dashboard',Medium,https://nuxt.com/docs/api/composables/use-router
46: 45,Link,Use navigateTo in composables,Navigate outside components,navigateTo() in middleware or plugins,useRouter in non-component code,return navigateTo('/login'),router.push in middleware,Medium,https://nuxt.com/docs/api/utils/navigate-to
47: 46,AutoImports,Leverage auto-imports,Use auto-imported composables directly,Direct use of ref computed useFetch,Manual imports for Nuxt composables,"const count = ref(0)","import { ref } from 'vue'; const count = ref(0)",Medium,https://nuxt.com/docs/guide/concepts/auto-imports
48: 47,AutoImports,Use #imports for explicit imports,Explicit imports when needed,#imports for clarity or disabled auto-imports,"import from 'vue' when auto-import enabled","import { ref } from '#imports'","import { ref } from 'vue'",Low,https://nuxt.com/docs/guide/concepts/auto-imports
49: 48,AutoImports,Configure third-party auto-imports,Add external package auto-imports,imports.presets in nuxt.config,Manual imports everywhere,"imports: { presets: [{ from: 'vue-i18n', imports: ['useI18n'] }] }",import { useI18n } everywhere,Low,https://nuxt.com/docs/guide/concepts/auto-imports
50: 49,Plugins,Use defineNuxtPlugin,Define plugins properly,defineNuxtPlugin wrapper,export default function,"export default defineNuxtPlugin((nuxtApp) => {})","export default function(ctx) {}",High,https://nuxt.com/docs/guide/directory-structure/plugins
51: 50,Plugins,Use provide for injection,Provide helpers across app,return { provide: {} } for type safety,nuxtApp.provide without types,"return { provide: { hello: (name) => `Hello ${name}!` } }","nuxtApp.provide('hello', fn)",Medium,https://nuxt.com/docs/guide/directory-structure/plugins
52: 51,Plugins,Use .client or .server suffix,Control plugin execution environment,plugin.client.ts for client-only,if (process.client) checks,analytics.client.ts,"if (process.client) { // analytics }",Medium,https://nuxt.com/docs/guide/directory-structure/plugins
53: 52,Environment,Use runtimeConfig for env vars,Access environment variables safely,runtimeConfig in nuxt.config,process.env directly,"runtimeConfig: { apiSecret: '', public: { apiBase: '' } }",process.env.API_SECRET in components,High,https://nuxt.com/docs/guide/going-further/runtime-config
54: 53,Environment,Use NUXT_ prefix for env override,Override config with environment variables,NUXT_API_SECRET NUXT_PUBLIC_API_BASE,Custom env var names,NUXT_PUBLIC_API_BASE=https://api.example.com,API_BASE=https://api.example.com,High,https://nuxt.com/docs/guide/going-further/runtime-config
55: 54,Environment,Access public config with useRuntimeConfig,Get public config in components,useRuntimeConfig().public,Direct process.env access,const config = useRuntimeConfig(); config.public.apiBase,process.env.NUXT_PUBLIC_API_BASE,High,https://nuxt.com/docs/api/composables/use-runtime-config
56: 55,Environment,Keep secrets in private config,Server-only secrets in runtimeConfig root,runtimeConfig.apiSecret (server only),Secrets in public config,runtimeConfig: { dbPassword: '' },runtimeConfig: { public: { dbPassword: '' } },High,https://nuxt.com/docs/guide/going-further/runtime-config
57: 56,Performance,Use Lazy prefix for code splitting,Lazy load components with Lazy prefix,<LazyComponent> for below-fold,Eager load all components,<LazyMountainsList v-if="show"/>,<MountainsList/> for hidden content,Medium,https://nuxt.com/docs/guide/directory-structure/components
58: 57,Performance,Use useLazyFetch for non-blocking data,Alias for useFetch with lazy: true,useLazyFetch for secondary data,useFetch for all requests,"const { data } = useLazyFetch('/api/comments')",await useFetch for comments section,Medium,https://nuxt.com/docs/api/composables/use-lazy-fetch
59: 58,Performance,Use lazy hydration for interactivity,Delay component hydration until needed,LazyComponent with hydration strategy,Immediate hydration for all,<LazyModal hydrate-on-visible/>,<Modal/> in footer,Low,https://nuxt.com/docs/guide/going-further/experimental-features
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/react-native.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,Components,Use functional components,Hooks-based components are standard,Functional components with hooks,Class components,const App = () => { },class App extends Component,Medium,https://reactnative.dev/docs/intro-react
 3: 2,Components,Keep components small,Single responsibility principle,Split into smaller components,Large monolithic components,<Header /><Content /><Footer />,500+ line component,Medium,
 4: 3,Components,Use TypeScript,Type safety for props and state,TypeScript for new projects,JavaScript without types,const Button: FC<Props> = () => { },const Button = (props) => { },Medium,
 5: 4,Components,Colocate component files,Keep related files together,Component folder with styles,Flat structure,components/Button/index.tsx styles.ts,components/Button.tsx styles/button.ts,Low,
 6: 5,Styling,Use StyleSheet.create,Optimized style objects,StyleSheet for all styles,Inline style objects,StyleSheet.create({ container: {} }),style={{ margin: 10 }},High,https://reactnative.dev/docs/stylesheet
 7: 6,Styling,Avoid inline styles,Prevent object recreation,Styles in StyleSheet,Inline style objects in render,style={styles.container},"style={{ margin: 10, padding: 5 }}",Medium,
 8: 7,Styling,Use flexbox for layout,React Native uses flexbox,flexDirection alignItems justifyContent,Absolute positioning everywhere,flexDirection: 'row',position: 'absolute' everywhere,Medium,https://reactnative.dev/docs/flexbox
 9: 8,Styling,Handle platform differences,Platform-specific styles,Platform.select or .ios/.android files,Same styles for both platforms,"Platform.select({ ios: {}, android: {} })",Hardcoded iOS values,Medium,https://reactnative.dev/docs/platform-specific-code
10: 9,Styling,Use responsive dimensions,Scale for different screens,Dimensions or useWindowDimensions,Fixed pixel values,useWindowDimensions(),width: 375,Medium,
11: 10,Navigation,Use React Navigation,Standard navigation library,React Navigation for routing,Manual navigation management,createStackNavigator(),Custom navigation state,Medium,https://reactnavigation.org/
12: 11,Navigation,Type navigation params,Type-safe navigation,Typed navigation props,Untyped navigation,"navigation.navigate<RootStackParamList>('Home', { id })","navigation.navigate('Home', { id })",Medium,
13: 12,Navigation,Use deep linking,Support URL-based navigation,Configure linking prop,No deep link support,linking: { prefixes: [] },No linking configuration,Medium,https://reactnavigation.org/docs/deep-linking/
14: 13,Navigation,Handle back button,Android back button handling,useFocusEffect with BackHandler,Ignore back button,BackHandler.addEventListener,No back handler,High,
15: 14,State,Use useState for local state,Simple component state,useState for UI state,Class component state,"const [count, setCount] = useState(0)",this.state = { count: 0 },Medium,
16: 15,State,Use useReducer for complex state,Complex state logic,useReducer for related state,Multiple useState for related values,useReducer(reducer initialState),5+ useState calls,Medium,
17: 16,State,Use context sparingly,Context for global state,Context for theme auth locale,Context for frequently changing data,ThemeContext for app theme,Context for list item data,Medium,
18: 17,State,Consider Zustand or Redux,External state management,Zustand for simple Redux for complex,useState for global state,create((set) => ({ })),Prop drilling global state,Medium,
19: 18,Lists,Use FlatList for long lists,Virtualized list rendering,FlatList for 50+ items,ScrollView with map,<FlatList data={items} />,<ScrollView>{items.map()}</ScrollView>,High,https://reactnative.dev/docs/flatlist
20: 19,Lists,Provide keyExtractor,Unique keys for list items,keyExtractor with stable ID,Index as key,keyExtractor={(item) => item.id},"keyExtractor={(_, index) => index}",High,
21: 20,Lists,Optimize renderItem,Memoize list item components,React.memo for list items,Inline render function,renderItem={({ item }) => <MemoizedItem item={item} />},renderItem={({ item }) => <View>...</View>},High,
22: 21,Lists,Use getItemLayout for fixed height,Skip measurement for performance,getItemLayout when height known,Dynamic measurement for fixed items,"getItemLayout={(_, index) => ({ length: 50, offset: 50 * index, index })}",No getItemLayout for fixed height,Medium,
23: 22,Lists,Implement windowSize,Control render window,Smaller windowSize for memory,Default windowSize for large lists,windowSize={5},windowSize={21} for huge lists,Medium,
24: 23,Performance,Use React.memo,Prevent unnecessary re-renders,memo for pure components,No memoization,export default memo(MyComponent),export default MyComponent,Medium,
25: 24,Performance,Use useCallback for handlers,Stable function references,useCallback for props,New function on every render,"useCallback(() => {}, [deps])",() => handlePress(),Medium,
26: 25,Performance,Use useMemo for expensive ops,Cache expensive calculations,useMemo for heavy computations,Recalculate every render,"useMemo(() => expensive(), [deps])",const result = expensive(),Medium,
27: 26,Performance,Avoid anonymous functions in JSX,Prevent re-renders,Named handlers or useCallback,Inline arrow functions,onPress={handlePress},onPress={() => doSomething()},Medium,
28: 27,Performance,Use Hermes engine,Improved startup and memory,Enable Hermes in build,JavaScriptCore for new projects,hermes_enabled: true,hermes_enabled: false,Medium,https://reactnative.dev/docs/hermes
29: 28,Images,Use expo-image,Modern performant image component for React Native,"Use expo-image for caching, blurring, and performance",Use default Image for heavy lists or unmaintained libraries,<Image source={url} cachePolicy='memory-disk' /> (expo-image),<FastImage source={url} />,Medium,https://docs.expo.dev/versions/latest/sdk/image/
30: 29,Images,Specify image dimensions,Prevent layout shifts,width and height for remote images,No dimensions for network images,<Image style={{ width: 100 height: 100 }} />,<Image source={{ uri }} /> no size,High,
31: 30,Images,Use resizeMode,Control image scaling,resizeMode cover contain,Stretch images,"resizeMode=""cover""",No resizeMode,Low,
32: 31,Forms,Use controlled inputs,State-controlled form fields,value + onChangeText,Uncontrolled inputs,<TextInput value={text} onChangeText={setText} />,<TextInput defaultValue={text} />,Medium,
33: 32,Forms,Handle keyboard,Manage keyboard visibility,KeyboardAvoidingView,Content hidden by keyboard,"<KeyboardAvoidingView behavior=""padding"">",No keyboard handling,High,https://reactnative.dev/docs/keyboardavoidingview
34: 33,Forms,Use proper keyboard types,Appropriate keyboard for input,keyboardType for input type,Default keyboard for all,"keyboardType=""email-address""","keyboardType=""default"" for email",Low,
35: 34,Touch,Use Pressable,Modern touch handling,Pressable for touch interactions,TouchableOpacity for new code,<Pressable onPress={} />,<TouchableOpacity onPress={} />,Low,https://reactnative.dev/docs/pressable
36: 35,Touch,Provide touch feedback,Visual feedback on press,Ripple or opacity change,No feedback on press,android_ripple={{ color: 'gray' }},No press feedback,Medium,
37: 36,Touch,Set hitSlop for small targets,Increase touch area,hitSlop for icons and small buttons,Tiny touch targets,hitSlop={{ top: 10 bottom: 10 }},44x44 with no hitSlop,Medium,
38: 37,Animation,Use Reanimated,High-performance animations,react-native-reanimated,Animated API for complex,useSharedValue useAnimatedStyle,Animated.timing for gesture,Medium,https://docs.swmansion.com/react-native-reanimated/
39: 38,Animation,Run on UI thread,worklets for smooth animation,Run animations on UI thread,JS thread animations,runOnUI(() => {}),Animated on JS thread,High,
40: 39,Animation,Use gesture handler,Native gesture recognition,react-native-gesture-handler,JS-based gesture handling,<GestureDetector>,<View onTouchMove={} />,Medium,https://docs.swmansion.com/react-native-gesture-handler/
41: 40,Async,Handle loading states,Show loading indicators,ActivityIndicator during load,Empty screen during load,{isLoading ? <ActivityIndicator /> : <Content />},No loading state,Medium,
42: 41,Async,Handle errors gracefully,Error boundaries and fallbacks,Error UI for failed requests,Crash on error,{error ? <ErrorView /> : <Content />},No error handling,High,
43: 42,Async,Cancel async operations,Cleanup on unmount,AbortController or cleanup,Memory leaks from async,useEffect cleanup,No cleanup for subscriptions,High,
44: 43,Accessibility,Add accessibility labels,Describe UI elements,accessibilityLabel for all interactive,Missing labels,"accessibilityLabel=""Submit form""",<Pressable> without label,High,https://reactnative.dev/docs/accessibility
45: 44,Accessibility,Use accessibility roles,Semantic meaning,accessibilityRole for elements,Wrong roles,"accessibilityRole=""button""",No role for button,Medium,
46: 45,Accessibility,Support screen readers,Test with TalkBack/VoiceOver,Test with screen readers,Skip accessibility testing,Regular TalkBack testing,No screen reader testing,High,
47: 46,Testing,Use React Native Testing Library,Component testing,render and fireEvent,Enzyme or manual testing,render(<Component />),shallow(<Component />),Medium,https://callstack.github.io/react-native-testing-library/
48: 47,Testing,Test on real devices,Real device behavior,Test on iOS and Android devices,Simulator only,Device testing in CI,Simulator only testing,High,
49: 48,Testing,Use Detox for E2E,End-to-end testing,Detox for critical flows,Manual E2E testing,detox test,Manual testing only,Medium,https://wix.github.io/Detox/
50: 49,Native,Use native modules carefully,Bridge has overhead,Batch native calls,Frequent bridge crossing,Batch updates,Call native on every keystroke,High,
51: 50,Native,Use Expo when possible,Simplified development,Expo for standard features,Bare RN for simple apps,expo install package,react-native link package,Low,https://docs.expo.dev/
52: 51,Native,Handle permissions,Request permissions properly,Check and request permissions,Assume permissions granted,PermissionsAndroid.request(),Access without permission check,High,https://reactnative.dev/docs/permissionsandroid
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/react.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,State,Use useState for local state,Simple component state should use useState hook,useState for form inputs toggles counters,Class components this.state,"const [count, setCount] = useState(0)",this.state = { count: 0 },Medium,https://react.dev/reference/react/useState
 3: 2,State,Lift state up when needed,Share state between siblings by lifting to parent,Lift shared state to common ancestor,Prop drilling through many levels,Parent holds state passes down,Deep prop chains,Medium,https://react.dev/learn/sharing-state-between-components
 4: 3,State,Use useReducer for complex state,Complex state logic benefits from reducer pattern,useReducer for state with multiple sub-values,Multiple useState for related values,useReducer with action types,5+ useState calls that update together,Medium,https://react.dev/reference/react/useReducer
 5: 4,State,Avoid unnecessary state,Derive values from existing state when possible,Compute derived values in render,Store derivable values in state,const total = items.reduce(...),"const [total, setTotal] = useState(0)",High,https://react.dev/learn/choosing-the-state-structure
 6: 5,State,Initialize state lazily,Use function form for expensive initial state,useState(() => computeExpensive()),useState(computeExpensive()),useState(() => JSON.parse(data)),useState(JSON.parse(data)),Medium,https://react.dev/reference/react/useState#avoiding-recreating-the-initial-state
 7: 6,Effects,Clean up effects,Return cleanup function for subscriptions timers,Return cleanup function in useEffect,No cleanup for subscriptions,useEffect(() => { sub(); return unsub; }),useEffect(() => { subscribe(); }),High,https://react.dev/reference/react/useEffect#connecting-to-an-external-system
 8: 7,Effects,Specify dependencies correctly,Include all values used inside effect in deps array,All referenced values in dependency array,Empty deps with external references,[value] when using value in effect,[] when using props/state in effect,High,https://react.dev/reference/react/useEffect#specifying-reactive-dependencies
 9: 8,Effects,Avoid unnecessary effects,Don't use effects for transforming data or events,Transform data during render handle events directly,useEffect for derived state or event handling,const filtered = items.filter(...),useEffect(() => setFiltered(items.filter(...))),High,https://react.dev/learn/you-might-not-need-an-effect
10: 9,Effects,Use refs for non-reactive values,Store values that don't trigger re-renders in refs,useRef for interval IDs DOM elements,useState for values that don't need render,const intervalRef = useRef(null),"const [intervalId, setIntervalId] = useState()",Medium,https://react.dev/reference/react/useRef
11: 10,Rendering,Use keys properly,Stable unique keys for list items,Use stable IDs as keys,Array index as key for dynamic lists,key={item.id},key={index},High,https://react.dev/learn/rendering-lists#keeping-list-items-in-order-with-key
12: 11,Rendering,Memoize expensive calculations,Use useMemo for costly computations,useMemo for expensive filtering/sorting,Recalculate every render,"useMemo(() => expensive(), [deps])",const result = expensiveCalc(),Medium,https://react.dev/reference/react/useMemo
13: 12,Rendering,Memoize callbacks passed to children,Use useCallback for functions passed as props,useCallback for handlers passed to memoized children,New function reference every render,"useCallback(() => {}, [deps])",const handler = () => {},Medium,https://react.dev/reference/react/useCallback
14: 13,Rendering,Use React.memo wisely,Wrap components that render often with same props,memo for pure components with stable props,memo everything or nothing,memo(ExpensiveList),memo(SimpleButton),Low,https://react.dev/reference/react/memo
15: 14,Rendering,Avoid inline object/array creation in JSX,Create objects outside render or memoize,Define style objects outside component,Inline objects in props,<div style={styles.container}>,<div style={{ margin: 10 }}>,Medium,
16: 15,Components,Keep components small and focused,Single responsibility for each component,One concern per component,Large multi-purpose components,<UserAvatar /><UserName />,<UserCard /> with 500 lines,Medium,
17: 16,Components,Use composition over inheritance,Compose components using children and props,Use children prop for flexibility,Inheritance hierarchies,<Card>{content}</Card>,class SpecialCard extends Card,Medium,https://react.dev/learn/thinking-in-react
18: 17,Components,Colocate related code,Keep related components and hooks together,Related files in same directory,Flat structure with many files,components/User/UserCard.tsx,components/UserCard.tsx + hooks/useUser.ts,Low,
19: 18,Components,Use fragments to avoid extra DOM,Fragment or <> for multiple elements without wrapper,<> for grouping without DOM node,Extra div wrappers,<>{items.map(...)}</>,<div>{items.map(...)}</div>,Low,https://react.dev/reference/react/Fragment
20: 19,Props,Destructure props,Destructure props for cleaner component code,Destructure in function signature,props.name props.value throughout,"function User({ name, age })",function User(props),Low,
21: 20,Props,Provide default props values,Use default parameters or defaultProps,Default values in destructuring,Undefined checks throughout,function Button({ size = 'md' }),if (size === undefined) size = 'md',Low,
22: 21,Props,Avoid prop drilling,Use context or composition for deeply nested data,Context for global data composition for UI,Passing props through 5+ levels,<UserContext.Provider>,<A user={u}><B user={u}><C user={u}>,Medium,https://react.dev/learn/passing-data-deeply-with-context
23: 22,Props,Validate props with TypeScript,Use TypeScript interfaces for prop types,interface Props { name: string },PropTypes or no validation,interface ButtonProps { onClick: () => void },Button.propTypes = {},Medium,
24: 23,Events,Use synthetic events correctly,React normalizes events across browsers,e.preventDefault() e.stopPropagation(),Access native event unnecessarily,onClick={(e) => e.preventDefault()},onClick={(e) => e.nativeEvent.preventDefault()},Low,https://react.dev/reference/react-dom/components/common#react-event-object
25: 24,Events,Avoid binding in render,Use arrow functions in class or hooks,Arrow functions in functional components,bind in render or constructor,const handleClick = () => {},this.handleClick.bind(this),Medium,
26: 25,Events,Pass event handlers not call results,Pass function reference not invocation,onClick={handleClick},onClick={handleClick()} causing immediate call,onClick={handleClick},onClick={handleClick()},High,
27: 26,Forms,Controlled components for forms,Use state to control form inputs,value + onChange for inputs,Uncontrolled inputs with refs,<input value={val} onChange={setVal}>,<input ref={inputRef}>,Medium,https://react.dev/reference/react-dom/components/input#controlling-an-input-with-a-state-variable
28: 27,Forms,Handle form submission properly,Prevent default and handle in submit handler,onSubmit with preventDefault,onClick on submit button only,<form onSubmit={handleSubmit}>,<button onClick={handleSubmit}>,Medium,
29: 28,Forms,Debounce rapid input changes,Debounce search/filter inputs,useDeferredValue or debounce for search,Filter on every keystroke,useDeferredValue(searchTerm),useEffect filtering on every change,Medium,https://react.dev/reference/react/useDeferredValue
30: 29,Hooks,Follow rules of hooks,Only call hooks at top level and in React functions,Hooks at component top level,Hooks in conditions loops or callbacks,"const [x, setX] = useState()","if (cond) { const [x, setX] = useState() }",High,https://react.dev/reference/rules/rules-of-hooks
31: 30,Hooks,Custom hooks for reusable logic,Extract shared stateful logic to custom hooks,useCustomHook for reusable patterns,Duplicate hook logic across components,const { data } = useFetch(url),Duplicate useEffect/useState in components,Medium,https://react.dev/learn/reusing-logic-with-custom-hooks
32: 31,Hooks,Name custom hooks with use prefix,Custom hooks must start with use,useFetch useForm useAuth,fetchData or getData for hook,function useFetch(url),function fetchData(url),High,
33: 32,Context,Use context for global data,Context for theme auth locale,Context for app-wide state,Context for frequently changing data,<ThemeContext.Provider>,Context for form field values,Medium,https://react.dev/learn/passing-data-deeply-with-context
34: 33,Context,Split contexts by concern,Separate contexts for different domains,ThemeContext + AuthContext,One giant AppContext,<ThemeProvider><AuthProvider>,<AppProvider value={{theme user...}}>,Medium,
35: 34,Context,Memoize context values,Prevent unnecessary re-renders with useMemo,useMemo for context value object,New object reference every render,"value={useMemo(() => ({...}), [])}","value={{ user, theme }}",High,
36: 35,Performance,Use React DevTools Profiler,Profile to identify performance bottlenecks,Profile before optimizing,Optimize without measuring,React DevTools Profiler,Guessing at bottlenecks,Medium,https://react.dev/learn/react-developer-tools
37: 36,Performance,Lazy load components,Use React.lazy for code splitting,lazy() for routes and heavy components,Import everything upfront,const Page = lazy(() => import('./Page')),import Page from './Page',Medium,https://react.dev/reference/react/lazy
38: 37,Performance,Virtualize long lists,Use windowing for lists over 100 items,react-window or react-virtual,Render thousands of DOM nodes,<VirtualizedList items={items}/>,{items.map(i => <Item />)},High,
39: 38,Performance,Batch state updates,React 18 auto-batches but be aware,Let React batch related updates,Manual batching with flushSync,setA(1); setB(2); // batched,flushSync(() => setA(1)),Low,https://react.dev/learn/queueing-a-series-of-state-updates
40: 39,ErrorHandling,Use error boundaries,Catch JavaScript errors in component tree,ErrorBoundary wrapping sections,Let errors crash entire app,<ErrorBoundary><App/></ErrorBoundary>,No error handling,High,https://react.dev/reference/react/Component#catching-rendering-errors-with-an-error-boundary
41: 40,ErrorHandling,Handle async errors,Catch errors in async operations,try/catch in async handlers,Unhandled promise rejections,try { await fetch() } catch(e) {},await fetch() // no catch,High,
42: 41,Testing,Test behavior not implementation,Test what user sees and does,Test renders and interactions,Test internal state or methods,expect(screen.getByText('Hello')),expect(component.state.name),Medium,https://testing-library.com/docs/react-testing-library/intro/
43: 42,Testing,Use testing-library queries,Use accessible queries,getByRole getByLabelText,getByTestId for everything,getByRole('button'),getByTestId('submit-btn'),Medium,https://testing-library.com/docs/queries/about#priority
44: 43,Accessibility,Use semantic HTML,Proper HTML elements for their purpose,button for clicks nav for navigation,div with onClick for buttons,<button onClick={...}>,<div onClick={...}>,High,https://react.dev/reference/react-dom/components#all-html-components
45: 44,Accessibility,Manage focus properly,Handle focus for modals dialogs,Focus trap in modals return focus on close,No focus management,useEffect to focus input,Modal without focus trap,High,
46: 45,Accessibility,Announce dynamic content,Use ARIA live regions for updates,aria-live for dynamic updates,Silent updates to screen readers,"<div aria-live=""polite"">{msg}</div>",<div>{msg}</div>,Medium,
47: 46,Accessibility,Label form controls,Associate labels with inputs,htmlFor matching input id,Placeholder as only label,"<label htmlFor=""email"">Email</label>","<input placeholder=""Email""/>",High,
48: 47,TypeScript,Type component props,Define interfaces for all props,interface Props with all prop types,any or missing types,interface Props { name: string },function Component(props: any),High,
49: 48,TypeScript,Type state properly,Provide types for useState,useState<Type>() for complex state,Inferred any types,useState<User | null>(null),useState(null),Medium,
50: 49,TypeScript,Type event handlers,Use React event types,React.ChangeEvent<HTMLInputElement>,Generic Event type,onChange: React.ChangeEvent<HTMLInputElement>,onChange: Event,Medium,
51: 50,TypeScript,Use generics for reusable components,Generic components for flexible typing,Generic props for list components,Union types for flexibility,<List<T> items={T[]}>,<List items={any[]}>,Medium,
52: 51,Patterns,Container/Presentational split,Separate data logic from UI,Container fetches presentational renders,Mixed data and UI in one,<UserContainer><UserView/></UserContainer>,<User /> with fetch and render,Low,
53: 52,Patterns,Render props for flexibility,Share code via render prop pattern,Render prop for customizable rendering,Duplicate logic across components,<DataFetcher render={data => ...}/>,Copy paste fetch logic,Low,https://react.dev/reference/react/cloneElement#passing-data-with-a-render-prop
54: 53,Patterns,Compound components,Related components sharing state,Tab + TabPanel sharing context,Prop drilling between related,<Tabs><Tab/><TabPanel/></Tabs>,<Tabs tabs={[]} panels={[...]}/>,Low,
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/shadcn.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,Setup,Use CLI for installation,Install components via shadcn CLI for proper setup,npx shadcn@latest add component-name,Manual copy-paste from docs,npx shadcn@latest add button,Copy component code manually,High,https://ui.shadcn.com/docs/cli
 3: 2,Setup,Initialize project properly,Run init command to set up components.json and globals.css,npx shadcn@latest init before adding components,Skip init and add components directly,npx shadcn@latest init,npx shadcn@latest add button (without init),High,https://ui.shadcn.com/docs/installation
 4: 3,Setup,Configure path aliases,Set up proper import aliases in tsconfig and components.json,Use @/components/ui path aliases,Relative imports like ../../components,import { Button } from "@/components/ui/button",import { Button } from "../../components/ui/button",Medium,https://ui.shadcn.com/docs/installation
 5: 4,Theming,Use CSS variables for colors,Define colors as CSS variables in globals.css for theming,CSS variables in :root and .dark,Hardcoded color values in components,bg-primary text-primary-foreground,bg-blue-500 text-white,High,https://ui.shadcn.com/docs/theming
 6: 5,Theming,Follow naming convention,Use semantic color names with foreground pattern,primary/primary-foreground secondary/secondary-foreground,Generic color names,--primary --primary-foreground,--blue --light-blue,Medium,https://ui.shadcn.com/docs/theming
 7: 6,Theming,Support dark mode,Include .dark class styles for all custom CSS,Define both :root and .dark color schemes,Only light mode colors,.dark { --background: 240 10% 3.9%; },No .dark class styles,High,https://ui.shadcn.com/docs/dark-mode
 8: 7,Components,Use component variants,Leverage cva variants for consistent styling,Use variant prop for different styles,Inline conditional classes,<Button variant="destructive">,<Button className={isError ? "bg-red-500" : "bg-blue-500"}>,Medium,https://ui.shadcn.com/docs/components/button
 9: 8,Components,Compose with className,Add custom classes via className prop for overrides,Extend with className for one-off customizations,Modify component source directly,<Button className="w-full">,Edit button.tsx to add w-full,Medium,https://ui.shadcn.com/docs/components/button
10: 9,Components,Use size variants consistently,Apply size prop for consistent sizing across components,size="sm" size="lg" for sizing,Mix size classes inconsistently,<Button size="lg">,<Button className="text-lg px-8 py-4">,Medium,https://ui.shadcn.com/docs/components/button
11: 10,Components,Prefer compound components,Use provided sub-components for complex UI,Card + CardHeader + CardContent pattern,Single component with many props,<Card><CardHeader><CardTitle>,<Card title="x" content="y" footer="z">,Medium,https://ui.shadcn.com/docs/components/card
12: 11,Dialog,Use Dialog for modal content,Dialog component for overlay modal windows,Dialog for confirmations forms details,Alert for modal content,<Dialog><DialogContent>,<Alert> styled as modal,High,https://ui.shadcn.com/docs/components/dialog
13: 12,Dialog,Handle dialog state properly,Use open and onOpenChange for controlled dialogs,Controlled state with useState,Uncontrolled with default open only,"<Dialog open={open} onOpenChange={setOpen}>","<Dialog defaultOpen={true}>",Medium,https://ui.shadcn.com/docs/components/dialog
14: 13,Dialog,Include proper dialog structure,Use DialogHeader DialogTitle DialogDescription,Complete semantic structure,Missing title or description,<DialogHeader><DialogTitle><DialogDescription>,<DialogContent><p>Content</p></DialogContent>,High,https://ui.shadcn.com/docs/components/dialog
15: 14,Sheet,Use Sheet for side panels,Sheet component for slide-out panels and drawers,Sheet for navigation filters settings,Dialog for side content,<Sheet side="right">,<Dialog> with slide animation,Medium,https://ui.shadcn.com/docs/components/sheet
16: 15,Sheet,Specify sheet side,Set side prop for sheet slide direction,Explicit side="left" or side="right",Default side without consideration,<Sheet><SheetContent side="left">,<Sheet><SheetContent>,Low,https://ui.shadcn.com/docs/components/sheet
17: 16,Form,Use Form with react-hook-form,Integrate Form component with react-hook-form for validation,useForm + Form + FormField pattern,Custom form handling without Form,<Form {...form}><FormField control={form.control}>,<form onSubmit={handleSubmit}>,High,https://ui.shadcn.com/docs/components/form
18: 17,Form,Use FormField for inputs,Wrap inputs in FormField for proper labeling and errors,FormField + FormItem + FormLabel + FormControl,Input without FormField wrapper,<FormField><FormItem><FormLabel><FormControl><Input>,<Input onChange={...}>,High,https://ui.shadcn.com/docs/components/form
19: 18,Form,Display form messages,Use FormMessage for validation error display,FormMessage after FormControl,Custom error text without FormMessage,<FormControl><Input/></FormControl><FormMessage/>,<Input/>{error && <span>{error}</span>},Medium,https://ui.shadcn.com/docs/components/form
20: 19,Form,Use Zod for validation,Define form schema with Zod for type-safe validation,zodResolver with form schema,Manual validation logic,zodResolver(formSchema),validate: (values) => { if (!values.email) },Medium,https://ui.shadcn.com/docs/components/form
21: 20,Select,Use Select for dropdowns,Select component for option selection,Select for choosing from list,Native select element,<Select><SelectTrigger><SelectContent>,<select><option>,Medium,https://ui.shadcn.com/docs/components/select
22: 21,Select,Structure Select properly,Include Trigger Value Content and Items,Complete Select structure,Missing SelectValue or SelectContent,<SelectTrigger><SelectValue/></SelectTrigger><SelectContent><SelectItem>,<Select><option>,High,https://ui.shadcn.com/docs/components/select
23: 22,Command,Use Command for search,Command component for searchable lists and palettes,Command for command palette search,Input with custom dropdown,<Command><CommandInput><CommandList>,<Input><div className="dropdown">,Medium,https://ui.shadcn.com/docs/components/command
24: 23,Command,Group command items,Use CommandGroup for categorized items,CommandGroup with heading for sections,Flat list without grouping,<CommandGroup heading="Suggestions"><CommandItem>,<CommandItem> without groups,Low,https://ui.shadcn.com/docs/components/command
25: 24,Table,Use Table for data display,Table component for structured data,Table for tabular data display,Div grid for table-like layouts,<Table><TableHeader><TableBody><TableRow>,<div className="grid">,Medium,https://ui.shadcn.com/docs/components/table
26: 25,Table,Include proper table structure,Use TableHeader TableBody TableRow TableCell,Semantic table structure,Missing thead or tbody,<TableHeader><TableRow><TableHead>,<Table><TableRow> without header,High,https://ui.shadcn.com/docs/components/table
27: 26,DataTable,Use DataTable for complex tables,Combine Table with TanStack Table for features,DataTable pattern for sorting filtering pagination,Custom table implementation,useReactTable + Table components,Custom sort filter pagination logic,Medium,https://ui.shadcn.com/docs/components/data-table
28: 27,Tabs,Use Tabs for content switching,Tabs component for tabbed interfaces,Tabs for related content sections,Custom tab implementation,<Tabs><TabsList><TabsTrigger><TabsContent>,<div onClick={() => setTab(...)},Medium,https://ui.shadcn.com/docs/components/tabs
29: 28,Tabs,Set default tab value,Specify defaultValue for initial tab,defaultValue on Tabs component,No default leaving first tab,<Tabs defaultValue="account">,<Tabs> without defaultValue,Low,https://ui.shadcn.com/docs/components/tabs
30: 29,Accordion,Use Accordion for collapsible,Accordion for expandable content sections,Accordion for FAQ settings panels,Custom collapse implementation,<Accordion><AccordionItem><AccordionTrigger>,<div onClick={() => setOpen(!open)}>,Medium,https://ui.shadcn.com/docs/components/accordion
31: 30,Accordion,Choose accordion type,Use type="single" or type="multiple" appropriately,type="single" for one open type="multiple" for many,Default type without consideration,<Accordion type="single" collapsible>,<Accordion> without type,Low,https://ui.shadcn.com/docs/components/accordion
32: 31,Toast,Use Sonner for toasts,Sonner integration for toast notifications,toast() from sonner for notifications,Custom toast implementation,toast("Event created"),setShowToast(true),Medium,https://ui.shadcn.com/docs/components/sonner
33: 32,Toast,Add Toaster to layout,Include Toaster component in root layout,<Toaster /> in app layout,Toaster in individual pages,app/layout.tsx: <Toaster />,page.tsx: <Toaster />,High,https://ui.shadcn.com/docs/components/sonner
34: 33,Toast,Use toast variants,Apply toast.success toast.error for context,Semantic toast methods,Generic toast for all messages,toast.success("Saved!") toast.error("Failed"),toast("Saved!") toast("Failed"),Medium,https://ui.shadcn.com/docs/components/sonner
35: 34,Popover,Use Popover for floating content,Popover for dropdown menus and floating panels,Popover for contextual actions,Absolute positioned divs,<Popover><PopoverTrigger><PopoverContent>,<div className="relative"><div className="absolute">,Medium,https://ui.shadcn.com/docs/components/popover
36: 35,Popover,Handle popover alignment,Use align and side props for positioning,Explicit alignment configuration,Default alignment for all,<PopoverContent align="start" side="bottom">,<PopoverContent>,Low,https://ui.shadcn.com/docs/components/popover
37: 36,DropdownMenu,Use DropdownMenu for actions,DropdownMenu for action lists and context menus,DropdownMenu for user menu actions,Popover for action lists,<DropdownMenu><DropdownMenuTrigger><DropdownMenuContent>,<Popover> for menu actions,Medium,https://ui.shadcn.com/docs/components/dropdown-menu
38: 37,DropdownMenu,Group menu items,Use DropdownMenuGroup and DropdownMenuSeparator,Organized menu with separators,Flat list of items,<DropdownMenuGroup><DropdownMenuItem><DropdownMenuSeparator>,<DropdownMenuItem> without organization,Low,https://ui.shadcn.com/docs/components/dropdown-menu
39: 38,Tooltip,Use Tooltip for hints,Tooltip for icon buttons and truncated text,Tooltip for additional context,Title attribute for tooltips,<Tooltip><TooltipTrigger><TooltipContent>,<button title="Delete">,Medium,https://ui.shadcn.com/docs/components/tooltip
40: 39,Tooltip,Add TooltipProvider,Wrap app or section in TooltipProvider,TooltipProvider at app level,TooltipProvider per tooltip,<TooltipProvider><App/></TooltipProvider>,<Tooltip><TooltipProvider>,High,https://ui.shadcn.com/docs/components/tooltip
41: 40,Skeleton,Use Skeleton for loading,Skeleton component for loading placeholders,Skeleton matching content layout,Spinner for content loading,<Skeleton className="h-4 w-[200px]"/>,<Spinner/> for card loading,Medium,https://ui.shadcn.com/docs/components/skeleton
42: 41,Skeleton,Match skeleton dimensions,Size skeleton to match loaded content,Skeleton same size as expected content,Generic skeleton size,<Skeleton className="h-12 w-12 rounded-full"/>,<Skeleton/> without sizing,Medium,https://ui.shadcn.com/docs/components/skeleton
43: 42,AlertDialog,Use AlertDialog for confirms,AlertDialog for destructive action confirmation,AlertDialog for delete confirmations,Dialog for confirmations,<AlertDialog><AlertDialogTrigger><AlertDialogContent>,<Dialog> for delete confirmation,High,https://ui.shadcn.com/docs/components/alert-dialog
44: 43,AlertDialog,Include action buttons,Use AlertDialogAction and AlertDialogCancel,Standard confirm/cancel pattern,Custom buttons in AlertDialog,<AlertDialogCancel>Cancel</AlertDialogCancel><AlertDialogAction>,<Button>Cancel</Button><Button>Confirm</Button>,Medium,https://ui.shadcn.com/docs/components/alert-dialog
45: 44,Sidebar,Use Sidebar for navigation,Sidebar component for app navigation,Sidebar for main app navigation,Custom sidebar implementation,<SidebarProvider><Sidebar><SidebarContent>,<div className="w-64 fixed">,Medium,https://ui.shadcn.com/docs/components/sidebar
46: 45,Sidebar,Wrap in SidebarProvider,Use SidebarProvider for sidebar state management,SidebarProvider at layout level,Sidebar without provider,<SidebarProvider><Sidebar></SidebarProvider>,<Sidebar> without provider,High,https://ui.shadcn.com/docs/components/sidebar
47: 46,Sidebar,Use SidebarTrigger,Include SidebarTrigger for mobile toggle,SidebarTrigger for responsive toggle,Custom toggle button,<SidebarTrigger/>,<Button onClick={() => toggleSidebar()}>,Medium,https://ui.shadcn.com/docs/components/sidebar
48: 47,Chart,Use Chart for data viz,Chart component with Recharts integration,Chart component for dashboards,Direct Recharts without wrapper,<ChartContainer config={chartConfig}>,<ResponsiveContainer><BarChart>,Medium,https://ui.shadcn.com/docs/components/chart
49: 48,Chart,Define chart config,Create chartConfig for consistent theming,chartConfig with color definitions,Inline colors in charts,"{ desktop: { label: ""Desktop"", color: ""#2563eb"" } }",<Bar fill="#2563eb"/>,Medium,https://ui.shadcn.com/docs/components/chart
50: 49,Chart,Use ChartTooltip,Apply ChartTooltip for interactive charts,ChartTooltip with ChartTooltipContent,Recharts Tooltip directly,<ChartTooltip content={<ChartTooltipContent/>}/>,<Tooltip/> from recharts,Low,https://ui.shadcn.com/docs/components/chart
51: 50,Blocks,Use blocks for scaffolding,Start from shadcn blocks for common layouts,npx shadcn@latest add dashboard-01,Build dashboard from scratch,npx shadcn@latest add login-01,Custom login page from scratch,Medium,https://ui.shadcn.com/blocks
52: 51,Blocks,Customize block components,Modify copied block code to fit needs,Edit block files after installation,Use blocks without modification,Customize dashboard-01 layout,Use dashboard-01 as-is,Low,https://ui.shadcn.com/blocks
53: 52,A11y,Use semantic components,Shadcn components have built-in ARIA,Rely on component accessibility,Override ARIA attributes,<Button> has button role,<div role="button">,High,https://ui.shadcn.com/docs/components/button
54: 53,A11y,Maintain focus management,Dialog Sheet handle focus automatically,Let components manage focus,Custom focus handling,<Dialog> traps focus,document.querySelector().focus(),High,https://ui.shadcn.com/docs/components/dialog
55: 54,A11y,Provide labels,Use FormLabel and aria-label appropriately,FormLabel for form inputs,Placeholder as only label,<FormLabel>Email</FormLabel><Input/>,<Input placeholder="Email"/>,High,https://ui.shadcn.com/docs/components/form
56: 55,Performance,Import components individually,Import only needed components,Named imports from component files,Import all from index,import { Button } from "@/components/ui/button",import { Button Card Dialog } from "@/components/ui",Medium,
57: 56,Performance,Lazy load dialogs,Dynamic import for heavy dialog content,React.lazy for dialog content,Import all dialogs upfront,const HeavyContent = lazy(() => import('./Heavy')),import HeavyContent from './Heavy',Medium,
58: 57,Customization,Extend variants with cva,Add new variants using class-variance-authority,Extend buttonVariants for new styles,Inline classes for variants,"variants: { size: { xl: ""h-14 px-8"" } }",className="h-14 px-8",Medium,https://ui.shadcn.com/docs/components/button
59: 58,Customization,Create custom components,Build new components following shadcn patterns,Use cn() and cva for custom components,Different patterns for custom,const Custom = ({ className }) => <div className={cn("base" className)}>,const Custom = ({ style }) => <div style={style}>,Medium,
60: 59,Patterns,Use asChild for composition,asChild prop for component composition,Slot pattern with asChild,Wrapper divs for composition,<Button asChild><Link href="/">,<Button><Link href="/"></Link></Button>,Medium,https://ui.shadcn.com/docs/components/button
61: 60,Patterns,Combine with React Hook Form,Form + useForm for complete forms,RHF Controller with shadcn inputs,Custom form state management,<FormField control={form.control} name="email">,<Input value={email} onChange={(e) => setEmail(e.target.value)},High,https://ui.shadcn.com/docs/components/form
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/svelte.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,Reactivity,Use $: for reactive statements,Automatic dependency tracking,$: for derived values,Manual recalculation,$: doubled = count * 2,let doubled; count && (doubled = count * 2),Medium,https://svelte.dev/docs/svelte-components#script-3-$-marks-a-statement-as-reactive
 3: 2,Reactivity,Trigger reactivity with assignment,Svelte tracks assignments not mutations,Reassign arrays/objects to trigger update,Mutate without reassignment,"items = [...items, newItem]",items.push(newItem),High,https://svelte.dev/docs/svelte-components#script-2-assignments-are-reactive
 4: 3,Reactivity,Use $state in Svelte 5,Runes for explicit reactivity,let count = $state(0),Implicit reactivity in Svelte 5,let count = $state(0),let count = 0 (Svelte 5),Medium,https://svelte.dev/blog/runes
 5: 4,Reactivity,Use $derived for computed values,$derived replaces $: in Svelte 5,let doubled = $derived(count * 2),$: in Svelte 5,let doubled = $derived(count * 2),$: doubled = count * 2 (Svelte 5),Medium,
 6: 5,Reactivity,Use $effect for side effects,$effect replaces $: side effects,Use $effect for subscriptions,$: for side effects in Svelte 5,$effect(() => console.log(count)),$: console.log(count) (Svelte 5),Medium,
 7: 6,Props,Export let for props,Declare props with export let,export let propName,Props without export,export let count = 0,let count = 0,High,https://svelte.dev/docs/svelte-components#script-1-export-creates-a-component-prop
 8: 7,Props,Use $props in Svelte 5,$props rune for prop access,let { name } = $props(),export let in Svelte 5,"let { name, age = 0 } = $props()",export let name; export let age = 0,Medium,
 9: 8,Props,Provide default values,Default props with assignment,export let count = 0,Required props without defaults,export let count = 0,export let count,Low,
10: 9,Props,Use spread props,Pass through unknown props,{...$$restProps} on elements,Manual prop forwarding,<button {...$$restProps}>,<button class={$$props.class}>,Low,https://svelte.dev/docs/basic-markup#attributes-and-props
11: 10,Bindings,Use bind: for two-way binding,Simplified input handling,bind:value for inputs,on:input with manual update,<input bind:value={name}>,<input value={name} on:input={e => name = e.target.value}>,Low,https://svelte.dev/docs/element-directives#bind-property
12: 11,Bindings,Bind to DOM elements,Reference DOM nodes,bind:this for element reference,querySelector in onMount,<div bind:this={el}>,onMount(() => el = document.querySelector()),Medium,
13: 12,Bindings,Use bind:group for radios/checkboxes,Simplified group handling,bind:group for radio/checkbox groups,Manual checked handling,"<input type=""radio"" bind:group={selected}>","<input type=""radio"" checked={selected === value}>",Low,
14: 13,Events,Use on: for event handlers,Event directive syntax,on:click={handler},addEventListener in onMount,<button on:click={handleClick}>,onMount(() => btn.addEventListener()),Medium,https://svelte.dev/docs/element-directives#on-eventname
15: 14,Events,Forward events with on:event,Pass events to parent,on:click without handler,createEventDispatcher for DOM events,<button on:click>,"dispatch('click', event)",Low,
16: 15,Events,Use createEventDispatcher,Custom component events,dispatch for custom events,on:event for custom events,"dispatch('save', { data })",on:save without dispatch,Medium,https://svelte.dev/docs/svelte#createeventdispatcher
17: 16,Lifecycle,Use onMount for initialization,Run code after component mounts,onMount for setup and data fetching,Code in script body for side effects,onMount(() => fetchData()),fetchData() in script body,High,https://svelte.dev/docs/svelte#onmount
18: 17,Lifecycle,Return cleanup from onMount,Automatic cleanup on destroy,Return function from onMount,Separate onDestroy for paired cleanup,onMount(() => { sub(); return unsub }),onMount(sub); onDestroy(unsub),Medium,
19: 18,Lifecycle,Use onDestroy sparingly,Only when onMount cleanup not possible,onDestroy for non-mount cleanup,onDestroy for mount-related cleanup,onDestroy for store unsubscribe,onDestroy(() => clearInterval(id)),Low,
20: 19,Lifecycle,Avoid beforeUpdate/afterUpdate,Usually not needed,Reactive statements instead,beforeUpdate for derived state,$: if (x) doSomething(),beforeUpdate(() => doSomething()),Low,
21: 20,Stores,Use writable for mutable state,Basic reactive store,writable for shared mutable state,Local variables for shared state,const count = writable(0),let count = 0 in module,Medium,https://svelte.dev/docs/svelte-store#writable
22: 21,Stores,Use readable for read-only state,External data sources,readable for derived/external data,writable for read-only data,"readable(0, set => interval(set))",writable(0) for timer,Low,https://svelte.dev/docs/svelte-store#readable
23: 22,Stores,Use derived for computed stores,Combine or transform stores,derived for computed values,Manual subscription for derived,"derived(count, $c => $c * 2)",count.subscribe(c => doubled = c * 2),Medium,https://svelte.dev/docs/svelte-store#derived
24: 23,Stores,Use $ prefix for auto-subscription,Automatic subscribe/unsubscribe,$storeName in components,Manual subscription,{$count},count.subscribe(c => value = c),High,
25: 24,Stores,Clean up custom subscriptions,Unsubscribe when component destroys,Return unsubscribe from onMount,Leave subscriptions open,onMount(() => store.subscribe(fn)),store.subscribe(fn) in script,High,
26: 25,Slots,Use slots for composition,Content projection,<slot> for flexible content,Props for all content,<slot>Default</slot>,"<Component content=""text""/>",Medium,https://svelte.dev/docs/special-elements#slot
27: 26,Slots,Name slots for multiple areas,Multiple content areas,"<slot name=""header"">",Single slot for complex layouts,"<slot name=""header""><slot name=""footer"">",<slot> with complex conditionals,Low,
28: 27,Slots,Check slot content with $$slots,Conditional slot rendering,$$slots.name for conditional rendering,Always render slot wrapper,"{#if $$slots.footer}<slot name=""footer""/>{/if}","<div><slot name=""footer""/></div>",Low,
29: 28,Styling,Use scoped styles by default,Styles scoped to component,<style> for component styles,Global styles for component,:global() only when needed,<style> all global,Medium,https://svelte.dev/docs/svelte-components#style
30: 29,Styling,Use :global() sparingly,Escape scoping when needed,:global for third-party styling,Global for all styles,:global(.external-lib),<style> without scoping,Medium,
31: 30,Styling,Use CSS variables for theming,Dynamic styling,CSS custom properties,Inline styles for themes,"style=""--color: {color}""","style=""color: {color}""",Low,
32: 31,Transitions,Use built-in transitions,Svelte transition directives,transition:fade for simple effects,Manual CSS transitions,<div transition:fade>,<div class:fade={visible}>,Low,https://svelte.dev/docs/element-directives#transition-fn
33: 32,Transitions,Use in: and out: separately,Different enter/exit animations,in:fly out:fade for asymmetric,Same transition for both,<div in:fly out:fade>,<div transition:fly>,Low,
34: 33,Transitions,Add local modifier,Prevent ancestor trigger,transition:fade|local,Global transitions for lists,<div transition:slide|local>,<div transition:slide>,Medium,
35: 34,Actions,Use actions for DOM behavior,Reusable DOM logic,use:action for DOM enhancements,onMount for each usage,<div use:clickOutside>,onMount(() => setupClickOutside(el)),Medium,https://svelte.dev/docs/element-directives#use-action
36: 35,Actions,Return update and destroy,Lifecycle methods for actions,"Return { update, destroy }",Only initial setup,"return { update(params) {}, destroy() {} }",return destroy only,Medium,
37: 36,Actions,Pass parameters to actions,Configure action behavior,use:action={params},Hardcoded action behavior,<div use:tooltip={options}>,<div use:tooltip>,Low,
38: 37,Logic,Use {#if} for conditionals,Template conditionals,{#if} {:else if} {:else},Ternary in expressions,{#if cond}...{:else}...{/if},{cond ? a : b} for complex,Low,https://svelte.dev/docs/logic-blocks#if
39: 38,Logic,Use {#each} for lists,List rendering,{#each} with key,Map in expression,{#each items as item (item.id)},{items.map(i => `<div>${i}</div>`)},Medium,
40: 39,Logic,Always use keys in {#each},Proper list reconciliation,(item.id) for unique key,Index as key or no key,{#each items as item (item.id)},"{#each items as item, i (i)}",High,
41: 40,Logic,Use {#await} for promises,Handle async states,{#await} for loading/error states,Manual promise handling,{#await promise}...{:then}...{:catch},{#if loading}...{#if error},Medium,https://svelte.dev/docs/logic-blocks#await
42: 41,SvelteKit,Use +page.svelte for routes,File-based routing,+page.svelte for route components,Custom routing setup,routes/about/+page.svelte,routes/About.svelte,Medium,https://kit.svelte.dev/docs/routing
43: 42,SvelteKit,Use +page.js for data loading,Load data before render,load function in +page.js,onMount for data fetching,export function load() {},onMount(() => fetchData()),High,https://kit.svelte.dev/docs/load
44: 43,SvelteKit,Use +page.server.js for server-only,Server-side data loading,+page.server.js for sensitive data,+page.js for API keys,+page.server.js with DB access,+page.js with DB access,High,
45: 44,SvelteKit,Use form actions,Server-side form handling,+page.server.js actions,API routes for forms,export const actions = { default },fetch('/api/submit'),Medium,https://kit.svelte.dev/docs/form-actions
46: 45,SvelteKit,Use $app/stores for app state,$page $navigating $updated,$page for current page data,Manual URL parsing,import { page } from '$app/stores',window.location.pathname,Medium,https://kit.svelte.dev/docs/modules#$app-stores
47: 46,Performance,Use {#key} for forced re-render,Reset component state,{#key id} for fresh instance,Manual destroy/create,{#key item.id}<Component/>{/key},on:change={() => component = null},Low,https://svelte.dev/docs/logic-blocks#key
48: 47,Performance,Avoid unnecessary reactivity,Not everything needs $:,$: only for side effects,$: for simple assignments,$: if (x) console.log(x),$: y = x (when y = x works),Low,
49: 48,Performance,Use immutable compiler option,Skip equality checks,immutable: true for large lists,Default for all components,<svelte:options immutable/>,Default without immutable,Low,
50: 49,TypeScript,"Use lang=""ts"" in script",TypeScript support,"<script lang=""ts"">",JavaScript for typed projects,"<script lang=""ts"">",<script> with JSDoc,Medium,https://svelte.dev/docs/typescript
51: 50,TypeScript,Type props with interface,Explicit prop types,interface $$Props for types,Untyped props,interface $$Props { name: string },export let name,Medium,
52: 51,TypeScript,Type events with createEventDispatcher,Type-safe events,createEventDispatcher<Events>(),Untyped dispatch,createEventDispatcher<{ save: Data }>(),createEventDispatcher(),Medium,
53: 52,Accessibility,Use semantic elements,Proper HTML in templates,button nav main appropriately,div for everything,<button on:click>,<div on:click>,High,
54: 53,Accessibility,Add aria to dynamic content,Accessible state changes,aria-live for updates,Silent dynamic updates,"<div aria-live=""polite"">{message}</div>",<div>{message}</div>,Medium,
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/swiftui.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,Views,Use struct for views,SwiftUI views are value types,struct MyView: View,class MyView: View,struct ContentView: View { var body: some View },class ContentView: View,High,https://developer.apple.com/documentation/swiftui/view
 3: 2,Views,Keep views small and focused,Single responsibility for each view,Extract subviews for complex layouts,Large monolithic views,Extract HeaderView FooterView,500+ line View struct,Medium,
 4: 3,Views,Use body computed property,body returns the view hierarchy,var body: some View { },func body() -> some View,"var body: some View { Text(""Hello"") }",func body() -> Text,High,
 5: 4,Views,Prefer composition over inheritance,Compose views using ViewBuilder,Combine smaller views,Inheritance hierarchies,VStack { Header() Content() },class SpecialView extends BaseView,Medium,
 6: 5,State,Use @State for local state,Simple value types owned by view,@State for view-local primitives,@State for shared data,@State private var count = 0,@State var sharedData: Model,High,https://developer.apple.com/documentation/swiftui/state
 7: 6,State,Use @Binding for two-way data,Pass mutable state to child views,@Binding for child input,@State in child for parent data,@Binding var isOn: Bool,$isOn to pass binding,Medium,https://developer.apple.com/documentation/swiftui/binding
 8: 7,State,Use @StateObject for reference types,ObservableObject owned by view,@StateObject for view-created objects,@ObservedObject for owned objects,@StateObject private var vm = ViewModel(),@ObservedObject var vm = ViewModel(),High,https://developer.apple.com/documentation/swiftui/stateobject
 9: 8,State,Use @ObservedObject for injected objects,Reference types passed from parent,@ObservedObject for injected dependencies,@StateObject for injected objects,@ObservedObject var vm: ViewModel,@StateObject var vm: ViewModel (injected),High,https://developer.apple.com/documentation/swiftui/observedobject
10: 9,State,Use @EnvironmentObject for shared state,App-wide state injection,@EnvironmentObject for global state,Prop drilling through views,@EnvironmentObject var settings: Settings,Pass settings through 5 views,Medium,https://developer.apple.com/documentation/swiftui/environmentobject
11: 10,State,Use @Published in ObservableObject,Automatically publish property changes,@Published for observed properties,Manual objectWillChange calls,@Published var items: [Item] = [],var items: [Item] { didSet { objectWillChange.send() } },Medium,
12: 11,Observable,Use @Observable macro (iOS 17+),Modern observation without Combine,@Observable class for view models,ObservableObject for new projects,@Observable class ViewModel { },class ViewModel: ObservableObject,Medium,https://developer.apple.com/documentation/observation
13: 12,Observable,Use @Bindable for @Observable,Create bindings from @Observable,@Bindable var vm for bindings,@Binding with @Observable,@Bindable var viewModel,$viewModel.name with @Observable,Medium,
14: 13,Layout,Use VStack HStack ZStack,Standard stack-based layouts,Stacks for linear arrangements,GeometryReader for simple layouts,VStack { Text() Image() },GeometryReader for vertical list,Medium,https://developer.apple.com/documentation/swiftui/vstack
15: 14,Layout,Use LazyVStack LazyHStack for lists,Lazy loading for performance,Lazy stacks for long lists,Regular stacks for 100+ items,LazyVStack { ForEach(items) },VStack { ForEach(largeArray) },High,https://developer.apple.com/documentation/swiftui/lazyvstack
16: 15,Layout,Use GeometryReader sparingly,Only when needed for sizing,GeometryReader for responsive layouts,GeometryReader everywhere,GeometryReader for aspect ratio,GeometryReader wrapping everything,Medium,
17: 16,Layout,Use spacing and padding consistently,Consistent spacing throughout app,Design system spacing values,Magic numbers for spacing,.padding(16) or .padding(),".padding(13), .padding(17)",Low,
18: 17,Layout,Use frame modifiers correctly,Set explicit sizes when needed,.frame(maxWidth: .infinity),Fixed sizes for responsive content,.frame(maxWidth: .infinity),.frame(width: 375),Medium,
19: 18,Modifiers,Order modifiers correctly,Modifier order affects rendering,Background before padding for full coverage,Wrong modifier order,.padding().background(Color.red),.background(Color.red).padding(),High,
20: 19,Modifiers,Create custom ViewModifiers,Reusable modifier combinations,ViewModifier for repeated styling,Duplicate modifier chains,struct CardStyle: ViewModifier,.shadow().cornerRadius() everywhere,Medium,https://developer.apple.com/documentation/swiftui/viewmodifier
21: 20,Modifiers,Use conditional modifiers carefully,Avoid changing view identity,if-else with same view type,Conditional that changes view identity,Text(title).foregroundColor(isActive ? .blue : .gray),if isActive { Text().bold() } else { Text() },Medium,
22: 21,Navigation,Use NavigationStack (iOS 16+),Modern navigation with type-safe paths,NavigationStack with navigationDestination,NavigationView for new projects,NavigationStack { },NavigationView { } (deprecated),Medium,https://developer.apple.com/documentation/swiftui/navigationstack
23: 22,Navigation,Use navigationDestination,Type-safe navigation destinations,.navigationDestination(for:),NavigationLink(destination:),.navigationDestination(for: Item.self),NavigationLink(destination: DetailView()),Medium,
24: 23,Navigation,Use @Environment for dismiss,Programmatic navigation dismissal,@Environment(\.dismiss) var dismiss,presentationMode (deprecated),@Environment(\.dismiss) var dismiss,@Environment(\.presentationMode),Low,
25: 24,Lists,Use List for scrollable content,Built-in scrolling and styling,List for standard scrollable content,ScrollView + VStack for simple lists,List { ForEach(items) { } },ScrollView { VStack { ForEach } },Low,https://developer.apple.com/documentation/swiftui/list
26: 25,Lists,Provide stable identifiers,Use Identifiable or explicit id,Identifiable protocol or id parameter,Index as identifier,ForEach(items) where Item: Identifiable,"ForEach(items.indices, id: \.self)",High,
27: 26,Lists,Use onDelete and onMove,Standard list editing,onDelete for swipe to delete,Custom delete implementation,.onDelete(perform: delete),.onTapGesture for delete,Low,
28: 27,Forms,Use Form for settings,Grouped input controls,Form for settings screens,Manual grouping for forms,Form { Section { Toggle() } },VStack { Toggle() },Low,https://developer.apple.com/documentation/swiftui/form
29: 28,Forms,Use @FocusState for keyboard,Manage keyboard focus,@FocusState for text field focus,Manual first responder handling,@FocusState private var isFocused: Bool,UIKit first responder,Medium,https://developer.apple.com/documentation/swiftui/focusstate
30: 29,Forms,Validate input properly,Show validation feedback,Real-time validation feedback,Submit without validation,TextField with validation state,TextField without error handling,Medium,
31: 30,Async,Use .task for async work,Automatic cancellation on view disappear,.task for view lifecycle async,onAppear with Task,.task { await loadData() },onAppear { Task { await loadData() } },Medium,https://developer.apple.com/documentation/swiftui/view/task(priority:_:)
32: 31,Async,Handle loading states,Show progress during async operations,ProgressView during loading,Empty view during load,if isLoading { ProgressView() },No loading indicator,Medium,
33: 32,Async,Use @MainActor for UI updates,Ensure UI updates on main thread,@MainActor on view models,Manual DispatchQueue.main,@MainActor class ViewModel,DispatchQueue.main.async,Medium,
34: 33,Animation,Use withAnimation,Animate state changes,withAnimation for state transitions,No animation for state changes,withAnimation { isExpanded.toggle() },isExpanded.toggle(),Low,https://developer.apple.com/documentation/swiftui/withanimation(_:_:)
35: 34,Animation,Use .animation modifier,Apply animations to views,.animation(.spring()) on view,Manual animation timing,.animation(.easeInOut),CABasicAnimation equivalent,Low,
36: 35,Animation,Respect reduced motion,Check accessibility settings,Check accessibilityReduceMotion,Ignore motion preferences,@Environment(\.accessibilityReduceMotion),Always animate regardless,High,
37: 36,Preview,Use #Preview macro (Xcode 15+),Modern preview syntax,#Preview for view previews,PreviewProvider protocol,#Preview { ContentView() },struct ContentView_Previews: PreviewProvider,Low,
38: 37,Preview,Create multiple previews,Test different states and devices,Multiple previews for states,Single preview only,"#Preview(""Light"") { } #Preview(""Dark"") { }",Single preview configuration,Low,
39: 38,Preview,Use preview data,Dedicated preview mock data,Static preview data,Production data in previews,Item.preview for preview,Fetch real data in preview,Low,
40: 39,Performance,Avoid expensive body computations,Body should be fast to compute,Precompute in view model,Heavy computation in body,vm.computedValue in body,Complex calculation in body,High,
41: 40,Performance,Use Equatable views,Skip unnecessary view updates,Equatable for complex views,Default equality for all views,struct MyView: View Equatable,No Equatable conformance,Medium,
42: 41,Performance,Profile with Instruments,Measure before optimizing,Use SwiftUI Instruments,Guess at performance issues,Profile with Instruments,Optimize without measuring,Medium,
43: 42,Accessibility,Add accessibility labels,Describe UI elements,.accessibilityLabel for context,Missing labels,".accessibilityLabel(""Close button"")",Button without label,High,https://developer.apple.com/documentation/swiftui/view/accessibilitylabel(_:)-1d7jv
44: 43,Accessibility,Support Dynamic Type,Respect text size preferences,Scalable fonts and layouts,Fixed font sizes,.font(.body) with Dynamic Type,.font(.system(size: 16)),High,
45: 44,Accessibility,Use semantic views,Proper accessibility traits,Correct accessibilityTraits,Wrong semantic meaning,Button for actions Image for display,Image that acts like button,Medium,
46: 45,Testing,Use ViewInspector for testing,Third-party view testing,ViewInspector for unit tests,UI tests only,ViewInspector assertions,Only XCUITest,Medium,
47: 46,Testing,Test view models,Unit test business logic,XCTest for view model,Skip view model testing,Test ViewModel methods,No unit tests,Medium,
48: 47,Testing,Use preview as visual test,Previews catch visual regressions,Multiple preview configurations,No visual verification,Preview different states,Single preview only,Low,
49: 48,Architecture,Use MVVM pattern,Separate view and logic,ViewModel for business logic,Logic in View,ObservableObject ViewModel,@State for complex logic,Medium,
50: 49,Architecture,Keep views dumb,Views display view model state,View reads from ViewModel,Business logic in View,view.items from vm.items,Complex filtering in View,Medium,
51: 50,Architecture,Use dependency injection,Inject dependencies for testing,Initialize with dependencies,Hard-coded dependencies,init(service: ServiceProtocol),let service = RealService(),Medium,
````

## File: ui-ux/guides/ui-ux-pro-max/data/stacks/vue.csv
````
 1: No,Category,Guideline,Description,Do,Don't,Code Good,Code Bad,Severity,Docs URL
 2: 1,Composition,Use Composition API for new projects,Composition API offers better TypeScript support and logic reuse,<script setup> for components,Options API for new projects,<script setup>,export default { data() },Medium,https://vuejs.org/guide/extras/composition-api-faq.html
 3: 2,Composition,Use script setup syntax,Cleaner syntax with automatic exports,<script setup> with defineProps,setup() function manually,<script setup>,<script> setup() { return {} },Low,https://vuejs.org/api/sfc-script-setup.html
 4: 3,Reactivity,Use ref for primitives,ref() for primitive values that need reactivity,ref() for strings numbers booleans,reactive() for primitives,const count = ref(0),const count = reactive(0),Medium,https://vuejs.org/guide/essentials/reactivity-fundamentals.html
 5: 4,Reactivity,Use reactive for objects,reactive() for complex objects and arrays,reactive() for objects with multiple properties,ref() for complex objects,const state = reactive({ user: null }),const state = ref({ user: null }),Medium,
 6: 5,Reactivity,Access ref values with .value,Remember .value in script unwrap in template,Use .value in script,Forget .value in script,count.value++,count++ (in script),High,
 7: 6,Reactivity,Use computed for derived state,Computed properties cache and update automatically,computed() for derived values,Methods for derived values,const doubled = computed(() => count.value * 2),const doubled = () => count.value * 2,Medium,https://vuejs.org/guide/essentials/computed.html
 8: 7,Reactivity,Use shallowRef for large objects,Avoid deep reactivity for performance,shallowRef for large data structures,ref for large nested objects,const bigData = shallowRef(largeObject),const bigData = ref(largeObject),Medium,https://vuejs.org/api/reactivity-advanced.html#shallowref
 9: 8,Watchers,Use watchEffect for simple cases,Auto-tracks dependencies,watchEffect for simple reactive effects,watch with explicit deps when not needed,watchEffect(() => console.log(count.value)),"watch(count, (val) => console.log(val))",Low,https://vuejs.org/guide/essentials/watchers.html
10: 9,Watchers,Use watch for specific sources,Explicit control over what to watch,watch with specific refs,watchEffect for complex conditional logic,"watch(userId, fetchUser)",watchEffect with conditionals,Medium,
11: 10,Watchers,Clean up side effects,Return cleanup function in watchers,Return cleanup in watchEffect,Leave subscriptions open,watchEffect((onCleanup) => { onCleanup(unsub) }),watchEffect without cleanup,High,
12: 11,Props,Define props with defineProps,Type-safe prop definitions,defineProps with TypeScript,Props without types,defineProps<{ msg: string }>(),defineProps(['msg']),Medium,https://vuejs.org/guide/typescript/composition-api.html#typing-component-props
13: 12,Props,Use withDefaults for default values,Provide defaults for optional props,withDefaults with defineProps,Defaults in destructuring,"withDefaults(defineProps<Props>(), { count: 0 })",const { count = 0 } = defineProps(),Medium,
14: 13,Props,Avoid mutating props,Props should be read-only,Emit events to parent for changes,Direct prop mutation,"emit('update:modelValue', newVal)",props.modelValue = newVal,High,
15: 14,Emits,Define emits with defineEmits,Type-safe event emissions,defineEmits with types,Emit without definition,defineEmits<{ change: [id: number] }>(),"emit('change', id) without define",Medium,https://vuejs.org/guide/typescript/composition-api.html#typing-component-emits
16: 15,Emits,Use v-model for two-way binding,Simplified parent-child data flow,v-model with modelValue prop,:value + @input manually,"<Child v-model=""value""/>","<Child :value=""value"" @input=""value = $event""/>",Low,https://vuejs.org/guide/components/v-model.html
17: 16,Lifecycle,Use onMounted for DOM access,DOM is ready in onMounted,onMounted for DOM operations,Access DOM in setup directly,onMounted(() => el.value.focus()),el.value.focus() in setup,High,https://vuejs.org/api/composition-api-lifecycle.html
18: 17,Lifecycle,Clean up in onUnmounted,Remove listeners and subscriptions,onUnmounted for cleanup,Leave listeners attached,onUnmounted(() => window.removeEventListener()),No cleanup on unmount,High,
19: 18,Lifecycle,Avoid onBeforeMount for data,Use onMounted or setup for data fetching,Fetch in onMounted or setup,Fetch in onBeforeMount,onMounted(async () => await fetchData()),onBeforeMount(async () => await fetchData()),Low,
20: 19,Components,Use single-file components,Keep template script style together,.vue files for components,Separate template/script files,Component.vue with all parts,Component.js + Component.html,Low,
21: 20,Components,Use PascalCase for components,Consistent component naming,PascalCase in imports and templates,kebab-case in script,<MyComponent/>,<my-component/>,Low,https://vuejs.org/style-guide/rules-strongly-recommended.html
22: 21,Components,Prefer composition over mixins,Composables replace mixins,Composables for shared logic,Mixins for code reuse,const { data } = useApi(),mixins: [apiMixin],Medium,
23: 22,Composables,Name composables with use prefix,Convention for composable functions,useFetch useAuth useForm,getData or fetchApi,export function useFetch(),export function fetchData(),Medium,https://vuejs.org/guide/reusability/composables.html
24: 23,Composables,Return refs from composables,Maintain reactivity when destructuring,Return ref values,Return reactive objects that lose reactivity,return { data: ref(null) },return reactive({ data: null }),Medium,
25: 24,Composables,Accept ref or value params,Use toValue for flexible inputs,toValue() or unref() for params,Only accept ref or only value,const val = toValue(maybeRef),const val = maybeRef.value,Low,https://vuejs.org/api/reactivity-utilities.html#tovalue
26: 25,Templates,Use v-bind shorthand,Cleaner template syntax,:prop instead of v-bind:prop,Full v-bind syntax,"<div :class=""cls"">","<div v-bind:class=""cls"">",Low,
27: 26,Templates,Use v-on shorthand,Cleaner event binding,@event instead of v-on:event,Full v-on syntax,"<button @click=""handler"">","<button v-on:click=""handler"">",Low,
28: 27,Templates,Avoid v-if with v-for,v-if has higher priority causes issues,Wrap in template or computed filter,v-if on same element as v-for,<template v-for><div v-if>,<div v-for v-if>,High,https://vuejs.org/style-guide/rules-essential.html#avoid-v-if-with-v-for
29: 28,Templates,Use key with v-for,Proper list rendering and updates,Unique key for each item,Index as key for dynamic lists,"v-for=""item in items"" :key=""item.id""","v-for=""(item, i) in items"" :key=""i""",High,
30: 29,State,Use Pinia for global state,Official state management for Vue 3,Pinia stores for shared state,Vuex for new projects,const store = useCounterStore(),Vuex with mutations,Medium,https://pinia.vuejs.org/
31: 30,State,Define stores with defineStore,Composition API style stores,Setup stores with defineStore,Options stores for complex state,"defineStore('counter', () => {})","defineStore('counter', { state })",Low,
32: 31,State,Use storeToRefs for destructuring,Maintain reactivity when destructuring,storeToRefs(store),Direct destructuring,const { count } = storeToRefs(store),const { count } = store,High,https://pinia.vuejs.org/core-concepts/#destructuring-from-a-store
33: 32,Routing,Use useRouter and useRoute,Composition API router access,useRouter() useRoute() in setup,this.$router this.$route,const router = useRouter(),this.$router.push(),Medium,https://router.vuejs.org/guide/advanced/composition-api.html
34: 33,Routing,Lazy load route components,Code splitting for routes,() => import() for components,Static imports for all routes,component: () => import('./Page.vue'),component: Page,Medium,https://router.vuejs.org/guide/advanced/lazy-loading.html
35: 34,Routing,Use navigation guards,Protect routes and handle redirects,beforeEach for auth checks,Check auth in each component,router.beforeEach((to) => {}),Check auth in onMounted,Medium,
36: 35,Performance,Use v-once for static content,Skip re-renders for static elements,v-once on never-changing content,v-once on dynamic content,<div v-once>{{ staticText }}</div>,<div v-once>{{ dynamicText }}</div>,Low,https://vuejs.org/api/built-in-directives.html#v-once
37: 36,Performance,Use v-memo for expensive lists,Memoize list items,v-memo with dependency array,Re-render entire list always,"<div v-for v-memo=""[item.id]"">",<div v-for> without memo,Medium,https://vuejs.org/api/built-in-directives.html#v-memo
38: 37,Performance,Use shallowReactive for flat objects,Avoid deep reactivity overhead,shallowReactive for flat state,reactive for simple objects,shallowReactive({ count: 0 }),reactive({ count: 0 }),Low,
39: 38,Performance,Use defineAsyncComponent,Lazy load heavy components,defineAsyncComponent for modals dialogs,Import all components eagerly,defineAsyncComponent(() => import()),import HeavyComponent from,Medium,https://vuejs.org/guide/components/async.html
40: 39,TypeScript,Use generic components,Type-safe reusable components,Generic with defineComponent,Any types in components,"<script setup lang=""ts"" generic=""T"">",<script setup> without types,Medium,https://vuejs.org/guide/typescript/composition-api.html
41: 40,TypeScript,Type template refs,Proper typing for DOM refs,ref<HTMLInputElement>(null),ref(null) without type,const input = ref<HTMLInputElement>(null),const input = ref(null),Medium,
42: 41,TypeScript,Use PropType for complex props,Type complex prop types,PropType<User> for object props,Object without type,type: Object as PropType<User>,type: Object,Medium,
43: 42,Testing,Use Vue Test Utils,Official testing library,mount shallowMount for components,Manual DOM testing,import { mount } from '@vue/test-utils',document.createElement,Medium,https://test-utils.vuejs.org/
44: 43,Testing,Test component behavior,Focus on inputs and outputs,Test props emit and rendered output,Test internal implementation,expect(wrapper.text()).toContain(),expect(wrapper.vm.internalState),Medium,
45: 44,Forms,Use v-model modifiers,Built-in input handling,.lazy .number .trim modifiers,Manual input parsing,"<input v-model.number=""age"">","<input v-model=""age""> then parse",Low,https://vuejs.org/guide/essentials/forms.html#modifiers
46: 45,Forms,Use VeeValidate or FormKit,Form validation libraries,VeeValidate for complex forms,Manual validation logic,useField useForm from vee-validate,Custom validation in each input,Medium,
47: 46,Accessibility,Use semantic elements,Proper HTML elements in templates,button nav main for purpose,div for everything,<button @click>,<div @click>,High,
48: 47,Accessibility,Bind aria attributes dynamically,Keep ARIA in sync with state,":aria-expanded=""isOpen""",Static ARIA values,":aria-expanded=""menuOpen""","aria-expanded=""true""",Medium,
49: 48,SSR,Use Nuxt for SSR,Full-featured SSR framework,Nuxt 3 for SSR apps,Manual SSR setup,npx nuxi init my-app,Custom SSR configuration,Medium,https://nuxt.com/
50: 49,SSR,Handle hydration mismatches,Client/server content must match,ClientOnly for browser-only content,Different content server/client,<ClientOnly><BrowserWidget/></ClientOnly>,<div>{{ Date.now() }}</div>,High,
````

## File: ui-ux/guides/ui-ux-pro-max/data/charts.csv
````
 1: No,Data Type,Keywords,Best Chart Type,Secondary Options,Color Guidance,Performance Impact,Accessibility Notes,Library Recommendation,Interactive Level
 2: 1,Trend Over Time,"trend, time-series, line, growth, timeline, progress",Line Chart,"Area Chart, Smooth Area",Primary: #0080FF. Multiple series: use distinct colors. Fill: 20% opacity,⚡ Excellent (optimized),✓ Clear line patterns for colorblind users. Add pattern overlays.,"Chart.js, Recharts, ApexCharts",Hover + Zoom
 3: 2,Compare Categories,"compare, categories, bar, comparison, ranking",Bar Chart (Horizontal or Vertical),"Column Chart, Grouped Bar",Each bar: distinct color. Category: grouped same color. Sorted: descending order,⚡ Excellent,✓ Easy to compare. Add value labels on bars for clarity.,"Chart.js, Recharts, D3.js",Hover + Sort
 4: 3,Part-to-Whole,"part-to-whole, pie, donut, percentage, proportion, share",Pie Chart or Donut,"Stacked Bar, Treemap",Colors: 5-6 max. Contrasting palette. Large slices first. Use labels.,⚡ Good (limit 6 slices),⚠ Hard for accessibility. Better: Stacked bar with legend. Avoid pie if >5 items.,"Chart.js, Recharts, D3.js",Hover + Drill
 5: 4,Correlation/Distribution,"correlation, distribution, scatter, relationship, pattern",Scatter Plot or Bubble Chart,"Heat Map, Matrix",Color axis: gradient (blue-red). Size: relative. Opacity: 0.6-0.8 to show density,⚠ Moderate (many points),⚠ Provide data table alternative. Use pattern + color distinction.,"D3.js, Plotly, Recharts",Hover + Brush
 6: 5,Heatmap/Intensity,"heatmap, heat-map, intensity, density, matrix",Heat Map or Choropleth,"Grid Heat Map, Bubble Heat",Gradient: Cool (blue) to Hot (red). Scale: clear legend. Divergent for ±data,⚡ Excellent (color CSS),⚠ Colorblind: Use pattern overlay. Provide numerical legend.,"D3.js, Plotly, ApexCharts",Hover + Zoom
 7: 6,Geographic Data,"geographic, map, location, region, geo, spatial","Choropleth Map, Bubble Map",Geographic Heat Map,Regional: single color gradient or categorized colors. Legend: clear scale,⚠ Moderate (rendering),⚠ Include text labels for regions. Provide data table alternative.,"D3.js, Mapbox, Leaflet",Pan + Zoom + Drill
 8: 7,Funnel/Flow,funnel/flow,"Funnel Chart, Sankey",Waterfall (for flows),Stages: gradient (starting color → ending color). Show conversion %,⚡ Good,✓ Clear stage labels + percentages. Good for accessibility if labeled.,"D3.js, Recharts, Custom SVG",Hover + Drill
 9: 8,Performance vs Target,performance-vs-target,Gauge Chart or Bullet Chart,"Dial, Thermometer",Performance: Red→Yellow→Green gradient. Target: marker line. Threshold colors,⚡ Good,✓ Add numerical value + percentage label beside gauge.,"D3.js, ApexCharts, Custom SVG",Hover
10: 9,Time-Series Forecast,time-series-forecast,Line with Confidence Band,Ribbon Chart,Actual: solid line #0080FF. Forecast: dashed #FF9500. Band: light shading,⚡ Good,✓ Clearly distinguish actual vs forecast. Add legend.,"Chart.js, ApexCharts, Plotly",Hover + Toggle
11: 10,Anomaly Detection,anomaly-detection,Line Chart with Highlights,Scatter with Alert,Normal: blue #0080FF. Anomaly: red #FF0000 circle/square marker + alert,⚡ Good,✓ Circle/marker for anomalies. Add text alert annotation.,"D3.js, Plotly, ApexCharts",Hover + Alert
12: 11,Hierarchical/Nested Data,hierarchical/nested-data,Treemap,"Sunburst, Nested Donut, Icicle",Parent: distinct hues. Children: lighter shades. White borders 2-3px.,⚠ Moderate,⚠ Poor - provide table alternative. Label large areas.,"D3.js, Recharts, ApexCharts",Hover + Drilldown
13: 12,Flow/Process Data,flow/process-data,Sankey Diagram,"Alluvial, Chord Diagram",Gradient from source to target. Opacity 0.4-0.6 for flows.,⚠ Moderate,⚠ Poor - provide flow table alternative.,"D3.js (d3-sankey), Plotly",Hover + Drilldown
14: 13,Cumulative Changes,cumulative-changes,Waterfall Chart,"Stacked Bar, Cascade",Increases: #4CAF50. Decreases: #F44336. Start: #2196F3. End: #0D47A1.,⚡ Good,✓ Good - clear directional colors with labels.,"ApexCharts, Highcharts, Plotly",Hover
15: 14,Multi-Variable Comparison,multi-variable-comparison,Radar/Spider Chart,"Parallel Coordinates, Grouped Bar",Single: #0080FF 20% fill. Multiple: distinct colors per dataset.,⚡ Good,⚠ Moderate - limit 5-8 axes. Add data table.,"Chart.js, Recharts, ApexCharts",Hover + Toggle
16: 15,Stock/Trading OHLC,stock/trading-ohlc,Candlestick Chart,"OHLC Bar, Heikin-Ashi",Bullish: #26A69A. Bearish: #EF5350. Volume: 40% opacity below.,⚡ Good,⚠ Moderate - provide OHLC data table.,"Lightweight Charts (TradingView), ApexCharts",Real-time + Hover + Zoom
17: 16,Relationship/Connection Data,relationship/connection-data,Network Graph,"Hierarchical Tree, Adjacency Matrix",Node types: categorical colors. Edges: #90A4AE 60% opacity.,❌ Poor (500+ nodes struggles),❌ Very Poor - provide adjacency list alternative.,"D3.js (d3-force), Vis.js, Cytoscape.js",Drilldown + Hover + Drag
18: 17,Distribution/Statistical,distribution/statistical,Box Plot,"Violin Plot, Beeswarm",Box: #BBDEFB. Border: #1976D2. Median: #D32F2F. Outliers: #F44336.,⚡ Excellent,"✓ Good - include stats table (min, Q1, median, Q3, max).","Plotly, D3.js, Chart.js (plugin)",Hover
19: 18,Performance vs Target (Compact),performance-vs-target-(compact),Bullet Chart,"Gauge, Progress Bar","Ranges: #FFCDD2, #FFF9C4, #C8E6C9. Performance: #1976D2. Target: black 3px.",⚡ Excellent,✓ Excellent - compact with clear values.,"D3.js, Plotly, Custom SVG",Hover
20: 19,Proportional/Percentage,proportional/percentage,Waffle Chart,"Pictogram, Stacked Bar 100%",10x10 grid. 3-5 categories max. 2-3px spacing between squares.,⚡ Good,✓ Good - better than pie for accessibility.,"D3.js, React-Waffle, Custom CSS Grid",Hover
21: 20,Hierarchical Proportional,hierarchical-proportional,Sunburst Chart,"Treemap, Icicle, Circle Packing",Center to outer: darker to lighter. 15-20% lighter per level.,⚠ Moderate,⚠ Poor - provide hierarchy table alternative.,"D3.js (d3-hierarchy), Recharts, ApexCharts",Drilldown + Hover
22: 21,Root Cause Analysis,"root cause, decomposition, tree, hierarchy, drill-down, ai-split",Decomposition Tree,"Decision Tree, Flow Chart",Nodes: #2563EB (Primary) vs #EF4444 (Negative impact). Connectors: Neutral grey.,⚠ Moderate (calculation heavy),✓ clear hierarchy. Allow keyboard navigation for nodes.,"Power BI (native), React-Flow, Custom D3.js",Drill + Expand
23: 22,3D Spatial Data,"3d, spatial, immersive, terrain, molecular, volumetric",3D Scatter/Surface Plot,"Volumetric Rendering, Point Cloud",Depth cues: lighting/shading. Z-axis: color gradient (cool to warm).,❌ Heavy (WebGL required),❌ Poor - requires alternative 2D view or data table.,"Three.js, Deck.gl, Plotly 3D",Rotate + Zoom + VR
24: 23,Real-Time Streaming,"streaming, real-time, ticker, live, velocity, pulse",Streaming Area Chart,"Ticker Tape, Moving Gauge",Current: Bright Pulse (#00FF00). History: Fading opacity. Grid: Dark.,⚡ Optimized (canvas/webgl),⚠ Flashing elements - provide pause button. High contrast.,Smoothed D3.js, CanvasJS, SciChart,Real-time + Pause
25: 24,Sentiment/Emotion,"sentiment, emotion, nlp, opinion, feeling",Word Cloud with Sentiment,"Sentiment Arc, Radar Chart",Positive: #22C55E. Negative: #EF4444. Neutral: #94A3B8. Size = Frequency.,⚡ Good,⚠ Word clouds poor for screen readers. Use list view.,"D3-cloud, Highcharts, Nivo",Hover + Filter
26: 25,Process Mining,"process, mining, variants, path, bottleneck, log",Process Map / Graph,"Directed Acyclic Graph (DAG), Petri Net",Happy path: #10B981 (Thick). Deviations: #F59E0B (Thin). Bottlenecks: #EF4444.,⚠ Moderate to Heavy,⚠ Complex graphs hard to navigate. Provide path summary.,"React-Flow, Cytoscape.js, Recharts",Drag + Node-Click
````

## File: ui-ux/guides/ui-ux-pro-max/data/colors.csv
````
 1: No,Product Type,Keywords,Primary (Hex),Secondary (Hex),CTA (Hex),Background (Hex),Text (Hex),Border (Hex),Notes
 2: 1,SaaS (General),"saas, general",#2563EB,#3B82F6,#F97316,#F8FAFC,#1E293B,#E2E8F0,Trust blue + accent contrast
 3: 2,Micro SaaS,"micro, saas",#2563EB,#3B82F6,#F97316,#F8FAFC,#1E293B,#E2E8F0,Vibrant primary + white space
 4: 3,E-commerce,commerce,#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Brand primary + success green
 5: 4,E-commerce Luxury,"commerce, luxury",#1C1917,#44403C,#CA8A04,#FAFAF9,#0C0A09,#D6D3D1,Premium colors + minimal accent
 6: 5,Service Landing Page,"service, landing, page",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Brand primary + trust colors
 7: 6,B2B Service,"b2b, service",#0F172A,#334155,#0369A1,#F8FAFC,#020617,#E2E8F0,Professional blue + neutral grey
 8: 7,Financial Dashboard,"financial, dashboard",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Dark bg + red/green alerts + trust blue
 9: 8,Analytics Dashboard,"analytics, dashboard",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Cool→Hot gradients + neutral grey
10: 9,Healthcare App,"healthcare, app",#0891B2,#22D3EE,#059669,#ECFEFF,#164E63,#A5F3FC,Calm blue + health green + trust
11: 10,Educational App,"educational, app",#4F46E5,#818CF8,#F97316,#EEF2FF,#1E1B4B,#C7D2FE,Playful colors + clear hierarchy
12: 11,Creative Agency,"creative, agency",#EC4899,#F472B6,#06B6D4,#FDF2F8,#831843,#FBCFE8,Bold primaries + artistic freedom
13: 12,Portfolio/Personal,"portfolio, personal",#18181B,#3F3F46,#2563EB,#FAFAFA,#09090B,#E4E4E7,Brand primary + artistic interpretation
14: 13,Gaming,gaming,#7C3AED,#A78BFA,#F43F5E,#0F0F23,#E2E8F0,#4C1D95,Vibrant + neon + immersive colors
15: 14,Government/Public Service,"government, public, service",#0F172A,#334155,#0369A1,#F8FAFC,#020617,#E2E8F0,Professional blue + high contrast
16: 15,Fintech/Crypto,"fintech, crypto",#F59E0B,#FBBF24,#8B5CF6,#0F172A,#F8FAFC,#334155,Dark tech colors + trust + vibrant accents
17: 16,Social Media App,"social, media, app",#2563EB,#60A5FA,#F43F5E,#F8FAFC,#1E293B,#DBEAFE,Vibrant + engagement colors
18: 17,Productivity Tool,"productivity, tool",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Clear hierarchy + functional colors
19: 18,Design System/Component Library,"design, system, component, library",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Clear hierarchy + code-like structure
20: 19,AI/Chatbot Platform,"chatbot, platform",#7C3AED,#A78BFA,#06B6D4,#FAF5FF,#1E1B4B,#DDD6FE,Neutral + AI Purple (#6366F1)
21: 20,NFT/Web3 Platform,"nft, web3, platform",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Dark + Neon + Gold (#FFD700)
22: 21,Creator Economy Platform,"creator, economy, platform",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Vibrant + Brand colors
23: 22,Sustainability/ESG Platform,"sustainability, esg, platform",#7C3AED,#A78BFA,#06B6D4,#FAF5FF,#1E1B4B,#DDD6FE,Green (#228B22) + Earth tones
24: 23,Remote Work/Collaboration Tool,"remote, work, collaboration, tool",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Calm Blue + Neutral grey
25: 24,Mental Health App,"mental, health, app",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Calm Pastels + Trust colors
26: 25,Pet Tech App,"pet, tech, app",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Playful + Warm colors
27: 26,Smart Home/IoT Dashboard,"smart, home, iot, dashboard",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Dark + Status indicator colors
28: 27,EV/Charging Ecosystem,"charging, ecosystem",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Electric Blue (#009CD1) + Green
29: 28,Subscription Box Service,"subscription, box, service",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Brand + Excitement colors
30: 29,Podcast Platform,"podcast, platform",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Dark + Audio waveform accents
31: 30,Dating App,"dating, app",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Warm + Romantic (Pink/Red gradients)
32: 31,Micro-Credentials/Badges Platform,"micro, credentials, badges, platform",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Trust Blue + Gold (#FFD700)
33: 32,Knowledge Base/Documentation,"knowledge, base, documentation",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Clean hierarchy + minimal color
34: 33,Hyperlocal Services,"hyperlocal, services",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Location markers + Trust colors
35: 34,Beauty/Spa/Wellness Service,"beauty, spa, wellness, service",#10B981,#34D399,#8B5CF6,#ECFDF5,#064E3B,#A7F3D0,Soft pastels (Pink #FFB6C1 Sage #90EE90) + Cream + Gold accents
36: 35,Luxury/Premium Brand,"luxury, premium, brand",#1C1917,#44403C,#CA8A04,#FAFAF9,#0C0A09,#D6D3D1,Black + Gold (#FFD700) + White + Minimal accent
37: 36,Restaurant/Food Service,"restaurant, food, service",#DC2626,#F87171,#CA8A04,#FEF2F2,#450A0A,#FECACA,Warm colors (Orange Red Brown) + appetizing imagery
38: 37,Fitness/Gym App,"fitness, gym, app",#DC2626,#F87171,#16A34A,#FEF2F2,#1F2937,#FECACA,Energetic (Orange #FF6B35 Electric Blue) + Dark bg
39: 38,Real Estate/Property,"real, estate, property",#0F766E,#14B8A6,#0369A1,#F0FDFA,#134E4A,#99F6E4,Trust Blue (#0077B6) + Gold accents + White
40: 39,Travel/Tourism Agency,"travel, tourism, agency",#EC4899,#F472B6,#06B6D4,#FDF2F8,#831843,#FBCFE8,Vibrant destination colors + Sky Blue + Warm accents
41: 40,Hotel/Hospitality,"hotel, hospitality",#1E3A8A,#3B82F6,#CA8A04,#F8FAFC,#1E40AF,#BFDBFE,Warm neutrals + Gold (#D4AF37) + Brand accent
42: 41,Wedding/Event Planning,"wedding, event, planning",#7C3AED,#A78BFA,#F97316,#FAF5FF,#4C1D95,#DDD6FE,Soft Pink (#FFD6E0) + Gold + Cream + Sage
43: 42,Legal Services,"legal, services",#1E3A8A,#1E40AF,#B45309,#F8FAFC,#0F172A,#CBD5E1,Navy Blue (#1E3A5F) + Gold + White
44: 43,Insurance Platform,"insurance, platform",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Trust Blue (#0066CC) + Green (security) + Neutral
45: 44,Banking/Traditional Finance,"banking, traditional, finance",#0F766E,#14B8A6,#0369A1,#F0FDFA,#134E4A,#99F6E4,Navy (#0A1628) + Trust Blue + Gold accents
46: 45,Online Course/E-learning,"online, course, learning",#0D9488,#2DD4BF,#EA580C,#F0FDFA,#134E4A,#5EEAD4,Vibrant learning colors + Progress green
47: 46,Non-profit/Charity,"non, profit, charity",#0891B2,#22D3EE,#F97316,#ECFEFF,#164E63,#A5F3FC,Cause-related colors + Trust + Warm
48: 47,Music Streaming,"music, streaming",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Dark (#121212) + Vibrant accents + Album art colors
49: 48,Video Streaming/OTT,"video, streaming, ott",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Dark bg + Content poster colors + Brand accent
50: 49,Job Board/Recruitment,"job, board, recruitment",#0F172A,#334155,#0369A1,#F8FAFC,#020617,#E2E8F0,Professional Blue + Success Green + Neutral
51: 50,Marketplace (P2P),"marketplace, p2p",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Trust colors + Category colors + Success green
52: 51,Logistics/Delivery,"logistics, delivery",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Blue (#2563EB) + Orange (tracking) + Green (delivered)
53: 52,Agriculture/Farm Tech,"agriculture, farm, tech",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Earth Green (#4A7C23) + Brown + Sky Blue
54: 53,Construction/Architecture,"construction, architecture",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Grey (#4A4A4A) + Orange (safety) + Blueprint Blue
55: 54,Automotive/Car Dealership,"automotive, car, dealership",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Brand colors + Metallic accents + Dark/Light
56: 55,Photography Studio,"photography, studio",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Black + White + Minimal accent
57: 56,Coworking Space,"coworking, space",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Energetic colors + Wood tones + Brand accent
58: 57,Cleaning Service,"cleaning, service",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Fresh Blue (#00B4D8) + Clean White + Green
59: 58,Home Services (Plumber/Electrician),"home, services, plumber, electrician",#0F172A,#334155,#0369A1,#F8FAFC,#020617,#E2E8F0,Trust Blue + Safety Orange + Professional grey
60: 59,Childcare/Daycare,"childcare, daycare",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Playful pastels + Safe colors + Warm accents
61: 60,Senior Care/Elderly,"senior, care, elderly",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Calm Blue + Warm neutrals + Large text
62: 61,Medical Clinic,"medical, clinic",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Medical Blue (#0077B6) + Trust White + Calm Green
63: 62,Pharmacy/Drug Store,"pharmacy, drug, store",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Pharmacy Green + Trust Blue + Clean White
64: 63,Dental Practice,"dental, practice",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Fresh Blue + White + Smile Yellow accent
65: 64,Veterinary Clinic,"veterinary, clinic",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Caring Blue + Pet-friendly colors + Warm accents
66: 65,Florist/Plant Shop,"florist, plant, shop",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Natural Green + Floral pinks/purples + Earth tones
67: 66,Bakery/Cafe,"bakery, cafe",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Warm Brown + Cream + Appetizing accents
68: 67,Coffee Shop,"coffee, shop",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Coffee Brown (#6F4E37) + Cream + Warm accents
69: 68,Brewery/Winery,"brewery, winery",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Deep amber/burgundy + Gold + Craft aesthetic
70: 69,Airline,airline,#7C3AED,#A78BFA,#06B6D4,#FAF5FF,#1E1B4B,#DDD6FE,Sky Blue + Brand colors + Trust accents
71: 70,News/Media Platform,"news, media, platform",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Brand colors + High contrast + Category colors
72: 71,Magazine/Blog,"magazine, blog",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Editorial colors + Brand primary + Clean white
73: 72,Freelancer Platform,"freelancer, platform",#0F172A,#334155,#0369A1,#F8FAFC,#020617,#E2E8F0,Professional Blue + Success Green + Neutral
74: 73,Consulting Firm,"consulting, firm",#0F172A,#334155,#0369A1,#F8FAFC,#020617,#E2E8F0,Navy + Gold + Professional grey
75: 74,Marketing Agency,"marketing, agency",#EC4899,#F472B6,#06B6D4,#FDF2F8,#831843,#FBCFE8,Bold brand colors + Creative freedom
76: 75,Event Management,"event, management",#7C3AED,#A78BFA,#F97316,#FAF5FF,#4C1D95,#DDD6FE,Event theme colors + Excitement accents
77: 76,Conference/Webinar Platform,"conference, webinar, platform",#0F172A,#334155,#0369A1,#F8FAFC,#020617,#E2E8F0,Professional Blue + Video accent + Brand
78: 77,Membership/Community,"membership, community",#7C3AED,#A78BFA,#F97316,#FAF5FF,#4C1D95,#DDD6FE,Community brand colors + Engagement accents
79: 78,Newsletter Platform,"newsletter, platform",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Brand primary + Clean white + CTA accent
80: 79,Digital Products/Downloads,"digital, products, downloads",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Product category colors + Brand + Success green
81: 80,Church/Religious Organization,"church, religious, organization",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Warm Gold + Deep Purple/Blue + White
82: 81,Sports Team/Club,"sports, team, club",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Team colors + Energetic accents
83: 82,Museum/Gallery,"museum, gallery",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Art-appropriate neutrals + Exhibition accents
84: 83,Theater/Cinema,"theater, cinema",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Dark + Spotlight accents + Gold
85: 84,Language Learning App,"language, learning, app",#0D9488,#2DD4BF,#EA580C,#F0FDFA,#134E4A,#5EEAD4,Playful colors + Progress indicators + Country flags
86: 85,Coding Bootcamp,"coding, bootcamp",#3B82F6,#60A5FA,#F97316,#F8FAFC,#1E293B,#E2E8F0,Code editor colors + Brand + Success green
87: 86,Cybersecurity Platform,"cybersecurity, security, cyber, hacker",#00FF41,#0D0D0D,#00FF41,#000000,#E0E0E0,#1F1F1F,Matrix Green + Deep Black + Terminal feel
88: 87,Developer Tool / IDE,"developer, tool, ide, code, dev",#3B82F6,#1E293B,#2563EB,#0F172A,#F1F5F9,#334155,Dark syntax theme colors + Blue focus
89: 88,Biotech / Life Sciences,"biotech, science, biology, medical",#0EA5E9,#0284C7,#10B981,#F8FAFC,#0F172A,#E2E8F0,Sterile White + DNA Blue + Life Green
90: 89,Space Tech / Aerospace,"space, aerospace, tech, futuristic",#FFFFFF,#94A3B8,#3B82F6,#0B0B10,#F8FAFC,#1E293B,Deep Space Black + Star White + Metallic
91: 90,Architecture / Interior,"architecture, interior, design, luxury",#171717,#404040,#D4AF37,#FFFFFF,#171717,#E5E5E5,Monochrome + Gold Accent + High Imagery
92: 91,Quantum Computing,"quantum, qubit, tech",#00FFFF,#7B61FF,#FF00FF,#050510,#E0E0FF,#333344,Interference patterns + Neon + Deep Dark
93: 92,Biohacking / Longevity,"bio, health, science",#FF4D4D,#4D94FF,#00E676,#F5F5F7,#1C1C1E,#E5E5EA,Biological red/blue + Clinical white
94: 93,Autonomous Systems,"drone, robot, fleet",#00FF41,#008F11,#FF3333,#0D1117,#E6EDF3,#30363D,Terminal Green + Tactical Dark
95: 94,Generative AI Art,"art, gen-ai, creative",#111111,#333333,#FFFFFF,#FAFAFA,#000000,#E5E5E5,Canvas Neutral + High Contrast
96: 95,Spatial / Vision OS,"spatial, glass, vision",#FFFFFF,#E5E5E5,#007AFF,#888888,#000000,#FFFFFF,Glass opacity 20% + System Blue
97: 96,Climate Tech,"climate, green, energy",#2E8B57,#87CEEB,#FFD700,#F0FFF4,#1A3320,#C6E6C6,Nature Green + Solar Yellow + Air Blue
````

## File: ui-ux/guides/ui-ux-pro-max/data/icons.csv
````
  1: STT,Category,Icon Name,Keywords,Library,Import Code,Usage,Best For,Style
  2: 1,Navigation,menu,hamburger menu navigation toggle bars,Lucide,import { Menu } from 'lucide-react',<Menu />,Mobile navigation drawer toggle sidebar,Outline
  3: 2,Navigation,arrow-left,back previous return navigate,Lucide,import { ArrowLeft } from 'lucide-react',<ArrowLeft />,Back button breadcrumb navigation,Outline
  4: 3,Navigation,arrow-right,next forward continue navigate,Lucide,import { ArrowRight } from 'lucide-react',<ArrowRight />,Forward button next step CTA,Outline
  5: 4,Navigation,chevron-down,dropdown expand accordion select,Lucide,import { ChevronDown } from 'lucide-react',<ChevronDown />,Dropdown toggle accordion header,Outline
  6: 5,Navigation,chevron-up,collapse close accordion minimize,Lucide,import { ChevronUp } from 'lucide-react',<ChevronUp />,Accordion collapse minimize,Outline
  7: 6,Navigation,home,homepage main dashboard start,Lucide,import { Home } from 'lucide-react',<Home />,Home navigation main page,Outline
  8: 7,Navigation,x,close cancel dismiss remove exit,Lucide,import { X } from 'lucide-react',<X />,Modal close dismiss button,Outline
  9: 8,Navigation,external-link,open new tab external link,Lucide,import { ExternalLink } from 'lucide-react',<ExternalLink />,External link indicator,Outline
 10: 9,Action,plus,add create new insert,Lucide,import { Plus } from 'lucide-react',<Plus />,Add button create new item,Outline
 11: 10,Action,minus,remove subtract decrease delete,Lucide,import { Minus } from 'lucide-react',<Minus />,Remove item quantity decrease,Outline
 12: 11,Action,trash-2,delete remove discard bin,Lucide,import { Trash2 } from 'lucide-react',<Trash2 />,Delete action destructive,Outline
 13: 12,Action,edit,pencil modify change update,Lucide,import { Edit } from 'lucide-react',<Edit />,Edit button modify content,Outline
 14: 13,Action,save,disk store persist save,Lucide,import { Save } from 'lucide-react',<Save />,Save button persist changes,Outline
 15: 14,Action,download,export save file download,Lucide,import { Download } from 'lucide-react',<Download />,Download file export,Outline
 16: 15,Action,upload,import file attach upload,Lucide,import { Upload } from 'lucide-react',<Upload />,Upload file import,Outline
 17: 16,Action,copy,duplicate clipboard paste,Lucide,import { Copy } from 'lucide-react',<Copy />,Copy to clipboard,Outline
 18: 17,Action,share,social distribute send,Lucide,import { Share } from 'lucide-react',<Share />,Share button social,Outline
 19: 18,Action,search,find lookup filter query,Lucide,import { Search } from 'lucide-react',<Search />,Search input bar,Outline
 20: 19,Action,filter,sort refine narrow options,Lucide,import { Filter } from 'lucide-react',<Filter />,Filter dropdown sort,Outline
 21: 20,Action,settings,gear cog preferences config,Lucide,import { Settings } from 'lucide-react',<Settings />,Settings page configuration,Outline
 22: 21,Status,check,success done complete verified,Lucide,import { Check } from 'lucide-react',<Check />,Success state checkmark,Outline
 23: 22,Status,check-circle,success verified approved complete,Lucide,import { CheckCircle } from 'lucide-react',<CheckCircle />,Success badge verified,Outline
 24: 23,Status,x-circle,error failed cancel rejected,Lucide,import { XCircle } from 'lucide-react',<XCircle />,Error state failed,Outline
 25: 24,Status,alert-triangle,warning caution attention danger,Lucide,import { AlertTriangle } from 'lucide-react',<AlertTriangle />,Warning message caution,Outline
 26: 25,Status,alert-circle,info notice information help,Lucide,import { AlertCircle } from 'lucide-react',<AlertCircle />,Info notice alert,Outline
 27: 26,Status,info,information help tooltip details,Lucide,import { Info } from 'lucide-react',<Info />,Information tooltip help,Outline
 28: 27,Status,loader,loading spinner processing wait,Lucide,import { Loader } from 'lucide-react',<Loader className="animate-spin" />,Loading state spinner,Outline
 29: 28,Status,clock,time schedule pending wait,Lucide,import { Clock } from 'lucide-react',<Clock />,Pending time schedule,Outline
 30: 29,Communication,mail,email message inbox letter,Lucide,import { Mail } from 'lucide-react',<Mail />,Email contact inbox,Outline
 31: 30,Communication,message-circle,chat comment bubble conversation,Lucide,import { MessageCircle } from 'lucide-react',<MessageCircle />,Chat comment message,Outline
 32: 31,Communication,phone,call mobile telephone contact,Lucide,import { Phone } from 'lucide-react',<Phone />,Phone contact call,Outline
 33: 32,Communication,send,submit dispatch message airplane,Lucide,import { Send } from 'lucide-react',<Send />,Send message submit,Outline
 34: 33,Communication,bell,notification alert ring reminder,Lucide,import { Bell } from 'lucide-react',<Bell />,Notification bell alert,Outline
 35: 34,User,user,profile account person avatar,Lucide,import { User } from 'lucide-react',<User />,User profile account,Outline
 36: 35,User,users,team group people members,Lucide,import { Users } from 'lucide-react',<Users />,Team group members,Outline
 37: 36,User,user-plus,add invite new member,Lucide,import { UserPlus } from 'lucide-react',<UserPlus />,Add user invite,Outline
 38: 37,User,log-in,signin authenticate enter,Lucide,import { LogIn } from 'lucide-react',<LogIn />,Login signin,Outline
 39: 38,User,log-out,signout exit leave logout,Lucide,import { LogOut } from 'lucide-react',<LogOut />,Logout signout,Outline
 40: 39,Media,image,photo picture gallery thumbnail,Lucide,import { Image } from 'lucide-react',<Image />,Image photo gallery,Outline
 41: 40,Media,video,movie film play record,Lucide,import { Video } from 'lucide-react',<Video />,Video player media,Outline
 42: 41,Media,play,start video audio media,Lucide,import { Play } from 'lucide-react',<Play />,Play button video audio,Outline
 43: 42,Media,pause,stop halt video audio,Lucide,import { Pause } from 'lucide-react',<Pause />,Pause button media,Outline
 44: 43,Media,volume-2,sound audio speaker music,Lucide,import { Volume2 } from 'lucide-react',<Volume2 />,Volume audio sound,Outline
 45: 44,Media,mic,microphone record voice audio,Lucide,import { Mic } from 'lucide-react',<Mic />,Microphone voice record,Outline
 46: 45,Media,camera,photo capture snapshot picture,Lucide,import { Camera } from 'lucide-react',<Camera />,Camera photo capture,Outline
 47: 46,Commerce,shopping-cart,cart checkout basket buy,Lucide,import { ShoppingCart } from 'lucide-react',<ShoppingCart />,Shopping cart e-commerce,Outline
 48: 47,Commerce,shopping-bag,purchase buy store bag,Lucide,import { ShoppingBag } from 'lucide-react',<ShoppingBag />,Shopping bag purchase,Outline
 49: 48,Commerce,credit-card,payment card checkout stripe,Lucide,import { CreditCard } from 'lucide-react',<CreditCard />,Payment credit card,Outline
 50: 49,Commerce,dollar-sign,money price currency cost,Lucide,import { DollarSign } from 'lucide-react',<DollarSign />,Price money currency,Outline
 51: 50,Commerce,tag,label price discount sale,Lucide,import { Tag } from 'lucide-react',<Tag />,Price tag label,Outline
 52: 51,Commerce,gift,present reward bonus offer,Lucide,import { Gift } from 'lucide-react',<Gift />,Gift reward offer,Outline
 53: 52,Commerce,percent,discount sale offer promo,Lucide,import { Percent } from 'lucide-react',<Percent />,Discount percentage sale,Outline
 54: 53,Data,bar-chart,analytics statistics graph metrics,Lucide,import { BarChart } from 'lucide-react',<BarChart />,Bar chart analytics,Outline
 55: 54,Data,pie-chart,statistics distribution breakdown,Lucide,import { PieChart } from 'lucide-react',<PieChart />,Pie chart distribution,Outline
 56: 55,Data,trending-up,growth increase positive trend,Lucide,import { TrendingUp } from 'lucide-react',<TrendingUp />,Growth trend positive,Outline
 57: 56,Data,trending-down,decline decrease negative trend,Lucide,import { TrendingDown } from 'lucide-react',<TrendingDown />,Decline trend negative,Outline
 58: 57,Data,activity,pulse heartbeat monitor live,Lucide,import { Activity } from 'lucide-react',<Activity />,Activity monitor pulse,Outline
 59: 58,Data,database,storage server data backend,Lucide,import { Database } from 'lucide-react',<Database />,Database storage,Outline
 60: 59,Files,file,document page paper doc,Lucide,import { File } from 'lucide-react',<File />,File document,Outline
 61: 60,Files,file-text,document text page article,Lucide,import { FileText } from 'lucide-react',<FileText />,Text document article,Outline
 62: 61,Files,folder,directory organize group files,Lucide,import { Folder } from 'lucide-react',<Folder />,Folder directory,Outline
 63: 62,Files,folder-open,expanded browse files view,Lucide,import { FolderOpen } from 'lucide-react',<FolderOpen />,Open folder browse,Outline
 64: 63,Files,paperclip,attachment attach file link,Lucide,import { Paperclip } from 'lucide-react',<Paperclip />,Attachment paperclip,Outline
 65: 64,Files,link,url hyperlink chain connect,Lucide,import { Link } from 'lucide-react',<Link />,Link URL hyperlink,Outline
 66: 65,Files,clipboard,paste copy buffer notes,Lucide,import { Clipboard } from 'lucide-react',<Clipboard />,Clipboard paste,Outline
 67: 66,Layout,grid,tiles gallery layout dashboard,Lucide,import { Grid } from 'lucide-react',<Grid />,Grid layout gallery,Outline
 68: 67,Layout,list,rows table lines items,Lucide,import { List } from 'lucide-react',<List />,List view rows,Outline
 69: 68,Layout,columns,layout split dual sidebar,Lucide,import { Columns } from 'lucide-react',<Columns />,Column layout split,Outline
 70: 69,Layout,maximize,fullscreen expand enlarge zoom,Lucide,import { Maximize } from 'lucide-react',<Maximize />,Fullscreen maximize,Outline
 71: 70,Layout,minimize,reduce shrink collapse exit,Lucide,import { Minimize } from 'lucide-react',<Minimize />,Minimize reduce,Outline
 72: 71,Layout,sidebar,panel drawer navigation menu,Lucide,import { Sidebar } from 'lucide-react',<Sidebar />,Sidebar panel,Outline
 73: 72,Social,heart,like love favorite wishlist,Lucide,import { Heart } from 'lucide-react',<Heart />,Like favorite love,Outline
 74: 73,Social,star,rating review favorite bookmark,Lucide,import { Star } from 'lucide-react',<Star />,Star rating favorite,Outline
 75: 74,Social,thumbs-up,like approve agree positive,Lucide,import { ThumbsUp } from 'lucide-react',<ThumbsUp />,Like approve thumb,Outline
 76: 75,Social,thumbs-down,dislike disapprove disagree negative,Lucide,import { ThumbsDown } from 'lucide-react',<ThumbsDown />,Dislike disapprove,Outline
 77: 76,Social,bookmark,save later favorite mark,Lucide,import { Bookmark } from 'lucide-react',<Bookmark />,Bookmark save,Outline
 78: 77,Social,flag,report mark important highlight,Lucide,import { Flag } from 'lucide-react',<Flag />,Flag report,Outline
 79: 78,Device,smartphone,mobile phone device touch,Lucide,import { Smartphone } from 'lucide-react',<Smartphone />,Mobile smartphone,Outline
 80: 79,Device,tablet,ipad device touch screen,Lucide,import { Tablet } from 'lucide-react',<Tablet />,Tablet device,Outline
 81: 80,Device,monitor,desktop screen computer display,Lucide,import { Monitor } from 'lucide-react',<Monitor />,Desktop monitor,Outline
 82: 81,Device,laptop,notebook computer portable device,Lucide,import { Laptop } from 'lucide-react',<Laptop />,Laptop computer,Outline
 83: 82,Device,printer,print document output paper,Lucide,import { Printer } from 'lucide-react',<Printer />,Printer print,Outline
 84: 83,Security,lock,secure password protected private,Lucide,import { Lock } from 'lucide-react',<Lock />,Lock secure,Outline
 85: 84,Security,unlock,open access unsecure public,Lucide,import { Unlock } from 'lucide-react',<Unlock />,Unlock open,Outline
 86: 85,Security,shield,protection security safe guard,Lucide,import { Shield } from 'lucide-react',<Shield />,Shield protection,Outline
 87: 86,Security,key,password access unlock login,Lucide,import { Key } from 'lucide-react',<Key />,Key password,Outline
 88: 87,Security,eye,view show visible password,Lucide,import { Eye } from 'lucide-react',<Eye />,Show password view,Outline
 89: 88,Security,eye-off,hide invisible password hidden,Lucide,import { EyeOff } from 'lucide-react',<EyeOff />,Hide password,Outline
 90: 89,Location,map-pin,location marker place address,Lucide,import { MapPin } from 'lucide-react',<MapPin />,Location pin marker,Outline
 91: 90,Location,map,directions navigate geography location,Lucide,import { Map } from 'lucide-react',<Map />,Map directions,Outline
 92: 91,Location,navigation,compass direction pointer arrow,Lucide,import { Navigation } from 'lucide-react',<Navigation />,Navigation compass,Outline
 93: 92,Location,globe,world international global web,Lucide,import { Globe } from 'lucide-react',<Globe />,Globe world,Outline
 94: 93,Time,calendar,date schedule event appointment,Lucide,import { Calendar } from 'lucide-react',<Calendar />,Calendar date,Outline
 95: 94,Time,refresh-cw,reload sync update refresh,Lucide,import { RefreshCw } from 'lucide-react',<RefreshCw />,Refresh reload,Outline
 96: 95,Time,rotate-ccw,undo back revert history,Lucide,import { RotateCcw } from 'lucide-react',<RotateCcw />,Undo revert,Outline
 97: 96,Time,rotate-cw,redo forward repeat history,Lucide,import { RotateCw } from 'lucide-react',<RotateCw />,Redo forward,Outline
 98: 97,Development,code,develop programming syntax html,Lucide,import { Code } from 'lucide-react',<Code />,Code development,Outline
 99: 98,Development,terminal,console cli command shell,Lucide,import { Terminal } from 'lucide-react',<Terminal />,Terminal console,Outline
100: 99,Development,git-branch,version control branch merge,Lucide,import { GitBranch } from 'lucide-react',<GitBranch />,Git branch,Outline
101: 100,Development,github,repository code open source,Lucide,import { Github } from 'lucide-react',<Github />,GitHub repository,Outline
````

## File: ui-ux/guides/ui-ux-pro-max/data/landing.csv
````
 1: No,Pattern Name,Keywords,Section Order,Primary CTA Placement,Color Strategy,Recommended Effects,Conversion Optimization
 2: 1,Hero + Features + CTA,"hero, hero-centric, features, feature-rich, cta, call-to-action","1. Hero with headline/image, 2. Value prop, 3. Key features (3-5), 4. CTA section, 5. Footer",Hero (sticky) + Bottom,Hero: Brand primary or vibrant. Features: Card bg #FAFAFA. CTA: Contrasting accent color,"Hero parallax, feature card hover lift, CTA glow on hover",Deep CTA placement. Use contrasting color (at least 7:1 contrast ratio). Sticky navbar CTA.
 3: 2,Hero + Testimonials + CTA,"hero, testimonials, social-proof, trust, reviews, cta","1. Hero, 2. Problem statement, 3. Solution overview, 4. Testimonials carousel, 5. CTA",Hero (sticky) + Post-testimonials,"Hero: Brand color. Testimonials: Light bg #F5F5F5. Quotes: Italic, muted color #666. CTA: Vibrant","Testimonial carousel slide animations, quote marks animations, avatar fade-in",Social proof before CTA. Use 3-5 testimonials. Include photo + name + role. CTA after social proof.
 4: 3,Product Demo + Features,"demo, product-demo, features, showcase, interactive","1. Hero, 2. Product video/mockup (center), 3. Feature breakdown per section, 4. Comparison (optional), 5. CTA",Video center + CTA right/bottom,Video surround: Brand color overlay. Features: Icon color #0080FF. Text: Dark #222,"Video play button pulse, feature scroll reveals, demo interaction highlights",Embedded product demo increases engagement. Use interactive mockup if possible. Auto-play video muted.
 5: 4,Minimal Single Column,"minimal, simple, direct, single-column, clean","1. Hero headline, 2. Short description, 3. Benefit bullets (3 max), 4. CTA, 5. Footer","Center, large CTA button",Minimalist: Brand + white #FFFFFF + accent. Buttons: High contrast 7:1+. Text: Black/Dark grey,Minimal hover effects. Smooth scroll. CTA scale on hover (subtle),Single CTA focus. Large typography. Lots of whitespace. No nav clutter. Mobile-first.
 6: 5,Funnel (3-Step Conversion),"funnel, conversion, steps, wizard, onboarding","1. Hero, 2. Step 1 (problem), 3. Step 2 (solution), 4. Step 3 (action), 5. CTA progression",Each step: mini-CTA. Final: main CTA,"Step colors: 1 (Red/Problem), 2 (Orange/Process), 3 (Green/Solution). CTA: Brand color","Step number animations, progress bar fill, step transitions smooth scroll",Progressive disclosure. Show only essential info per step. Use progress indicators. Multiple CTAs.
 7: 6,Comparison Table + CTA,"comparison, table, compare, versus, cta","1. Hero, 2. Problem intro, 3. Comparison table (product vs competitors), 4. Pricing (optional), 5. CTA",Table: Right column. CTA: Below table,Table: Alternating rows (white/light grey). Your product: Highlight #FFFACD (light yellow) or green. Text: Dark,"Table row hover highlight, price toggle animations, feature checkmark animations",Use comparison to show unique value. Highlight your product row. Include 'free trial' in pricing row.
 8: 7,Lead Magnet + Form,"lead, form, signup, capture, email, magnet","1. Hero (benefit headline), 2. Lead magnet preview (ebook cover, checklist, etc), 3. Form (minimal fields), 4. CTA submit",Form CTA: Submit button,Lead magnet: Professional design. Form: Clean white bg. Inputs: Light border #CCCCCC. CTA: Brand color,"Form focus state animations, input validation animations, success confirmation animation",Form fields ≤ 3 for best conversion. Offer valuable lead magnet preview. Show form submission progress.
 9: 8,Pricing Page + CTA,"pricing, plans, tiers, comparison, cta","1. Hero (pricing headline), 2. Price comparison cards, 3. Feature comparison table, 4. FAQ section, 5. Final CTA",Each card: CTA button. Sticky CTA in nav,"Free: Grey, Starter: Blue, Pro: Green/Gold, Enterprise: Dark. Cards: 1px border, shadow","Price toggle animation (monthly/yearly), card comparison highlight, FAQ accordion open/close",Recommend starter plan (pre-select/highlight). Show annual discount (20-30%). Use FAQs to address concerns.
10: 9,Video-First Hero,"video, hero, media, visual, engaging","1. Hero with video background, 2. Key features overlay, 3. Benefits section, 4. CTA",Overlay on video (center/bottom) + Bottom section,Dark overlay 60% on video. Brand accent for CTA. White text on dark.,"Video autoplay muted, parallax scroll, text fade-in on scroll",86% higher engagement with video. Add captions for accessibility. Compress video for performance.
11: 10,Scroll-Triggered Storytelling,"storytelling, scroll, narrative, story, immersive","1. Intro hook, 2. Chapter 1 (problem), 3. Chapter 2 (journey), 4. Chapter 3 (solution), 5. Climax CTA",End of each chapter (mini) + Final climax CTA,Progressive reveal. Each chapter has distinct color. Building intensity.,"ScrollTrigger animations, parallax layers, progressive disclosure, chapter transitions",Narrative increases time-on-page 3x. Use progress indicator. Mobile: simplify animations.
12: 11,AI Personalization Landing,"ai, personalization, smart, recommendation, dynamic","1. Dynamic hero (personalized), 2. Relevant features, 3. Tailored testimonials, 4. Smart CTA",Context-aware placement based on user segment,Adaptive based on user data. A/B test color variations per segment.,"Dynamic content swap, fade transitions, personalized product recommendations",20%+ conversion with personalization. Requires analytics integration. Fallback for new users.
13: 12,Waitlist/Coming Soon,"waitlist, coming-soon, launch, early-access, notify","1. Hero with countdown, 2. Product teaser/preview, 3. Email capture form, 4. Social proof (waitlist count)",Email form prominent (above fold) + Sticky form on scroll,Anticipation: Dark + accent highlights. Countdown in brand color. Urgency indicators.,"Countdown timer animation, email validation feedback, success confetti, social share buttons",Scarcity + exclusivity. Show waitlist count. Early access benefits. Referral program.
14: 13,Comparison Table Focus,"comparison, table, versus, compare, features","1. Hero (problem statement), 2. Comparison matrix (you vs competitors), 3. Feature deep-dive, 4. Winner CTA",After comparison table (highlighted row) + Bottom,Your product column highlighted (accent bg or green). Competitors neutral. Checkmarks green.,"Table row hover highlight, feature checkmark animations, sticky comparison header",Show value vs competitors. 35% higher conversion. Be factual. Include pricing if favorable.
15: 14,Pricing-Focused Landing,"pricing, price, cost, plans, subscription","1. Hero (value proposition), 2. Pricing cards (3 tiers), 3. Feature comparison, 4. FAQ, 5. Final CTA",Each pricing card + Sticky CTA in nav + Bottom,Popular plan highlighted (brand color border/bg). Free: grey. Enterprise: dark/premium.,"Price toggle monthly/annual animation, card hover lift, FAQ accordion smooth open",Annual discount 20-30%. Recommend mid-tier (most popular badge). Address objections in FAQ.
16: 15,App Store Style Landing,"app, mobile, download, store, install","1. Hero with device mockup, 2. Screenshots carousel, 3. Features with icons, 4. Reviews/ratings, 5. Download CTAs",Download buttons prominent (App Store + Play Store) throughout,Dark/light matching app store feel. Star ratings in gold. Screenshots with device frames.,"Device mockup rotations, screenshot slider, star rating animations, download button pulse",Show real screenshots. Include ratings (4.5+ stars). QR code for mobile. Platform-specific CTAs.
17: 16,FAQ/Documentation Landing,"faq, documentation, help, support, questions","1. Hero with search bar, 2. Popular categories, 3. FAQ accordion, 4. Contact/support CTA",Search bar prominent + Contact CTA for unresolved questions,"Clean, high readability. Minimal color. Category icons in brand color. Success green for resolved.","Search autocomplete, smooth accordion open/close, category hover, helpful feedback buttons",Reduce support tickets. Track search analytics. Show related articles. Contact escalation path.
18: 17,Immersive/Interactive Experience,"immersive, interactive, experience, 3d, animation","1. Full-screen interactive element, 2. Guided product tour, 3. Key benefits revealed, 4. CTA after completion",After interaction complete + Skip option for impatient users,Immersive experience colors. Dark background for focus. Highlight interactive elements.,"WebGL, 3D interactions, gamification elements, progress indicators, reward animations",40% higher engagement. Performance trade-off. Provide skip option. Mobile fallback essential.
19: 18,Event/Conference Landing,"event, conference, meetup, registration, schedule","1. Hero (date/location/countdown), 2. Speakers grid, 3. Agenda/schedule, 4. Sponsors, 5. Register CTA",Register CTA sticky + After speakers + Bottom,Urgency colors (countdown). Event branding. Speaker cards professional. Sponsor logos neutral.,"Countdown timer, speaker hover cards with bio, agenda tabs, early bird countdown",Early bird pricing with deadline. Social proof (past attendees). Speaker credibility. Multi-ticket discounts.
20: 19,Product Review/Ratings Focused,"reviews, ratings, testimonials, social-proof, stars","1. Hero (product + aggregate rating), 2. Rating breakdown, 3. Individual reviews, 4. Buy/CTA",After reviews summary + Buy button alongside reviews,Trust colors. Star ratings gold. Verified badge green. Review sentiment colors.,"Star fill animations, review filtering, helpful vote interactions, photo lightbox",User-generated content builds trust. Show verified purchases. Filter by rating. Respond to negative reviews.
21: 20,Community/Forum Landing,"community, forum, social, members, discussion","1. Hero (community value prop), 2. Popular topics/categories, 3. Active members showcase, 4. Join CTA",Join button prominent + After member showcase,"Warm, welcoming. Member photos add humanity. Topic badges in brand colors. Activity indicators green.","Member avatars animation, activity feed live updates, topic hover previews, join success celebration","Show active community (member count, posts today). Highlight benefits. Preview content. Easy onboarding."
22: 21,Before-After Transformation,"before-after, transformation, results, comparison","1. Hero (problem state), 2. Transformation slider/comparison, 3. How it works, 4. Results CTA",After transformation reveal + Bottom,Contrast: muted/grey (before) vs vibrant/colorful (after). Success green for results.,"Slider comparison interaction, before/after reveal animations, result counters, testimonial videos",Visual proof of value. 45% higher conversion. Real results. Specific metrics. Guarantee offer.
23: 22,Marketplace / Directory,"marketplace, directory, search, listing","1. Hero (Search focused), 2. Categories, 3. Featured Listings, 4. Trust/Safety, 5. CTA (Become a host/seller)",Hero Search Bar + Navbar 'List your item',Search: High contrast. Categories: Visual icons. Trust: Blue/Green.,Search autocomplete animation, map hover pins, card carousel,Search bar is the CTA. Reduce friction to search. Popular searches suggestions.
24: 23,Newsletter / Content First,"newsletter, content, writer, blog, subscribe","1. Hero (Value Prop + Form), 2. Recent Issues/Archives, 3. Social Proof (Subscriber count), 4. About Author",Hero inline form + Sticky header form,Minimalist. Paper-like background. Text focus. Accent color for Subscribe.,Text highlight animations, typewriter effect, subtle fade-in,Single field form (Email only). Show 'Join X,000 readers'. Read sample link.
25: 24,Webinar Registration,"webinar, registration, event, training, live","1. Hero (Topic + Timer + Form), 2. What you'll learn, 3. Speaker Bio, 4. Urgency/Bonuses, 5. Form (again)",Hero (Right side form) + Bottom anchor,Urgency: Red/Orange. Professional: Blue/Navy. Form: High contrast white.,Countdown timer, speaker avatar float, urgent ticker,Limited seats logic. 'Live' indicator. Auto-fill timezone.
26: 25,Enterprise Gateway,"enterprise, corporate, gateway, solutions, portal","1. Hero (Video/Mission), 2. Solutions by Industry, 3. Solutions by Role, 4. Client Logos, 5. Contact Sales",Contact Sales (Primary) + Login (Secondary),Corporate: Navy/Grey. High integrity. Conservative accents.,Slow video background, logo carousel, tab switching for industries,Path selection (I am a...). Mega menu navigation. Trust signals prominent.
27: 26,Portfolio Grid,"portfolio, grid, showcase, gallery, masonry","1. Hero (Name/Role), 2. Project Grid (Masonry), 3. About/Philosophy, 4. Contact",Project Card Hover + Footer Contact,Neutral background (let work shine). Text: Black/White. Accent: Minimal.,Image lazy load reveal, hover overlay info, lightbox view,Visuals first. Filter by category. Fast loading essential.
28: 27,Horizontal Scroll Journey,"horizontal, scroll, journey, gallery, storytelling, panoramic","1. Intro (Vertical), 2. The Journey (Horizontal Track), 3. Detail Reveal, 4. Vertical Footer","Floating Sticky CTA or End of Horizontal Track","Continuous palette transition. Chapter colors. Progress bar #000000.","Scroll-jacking (careful), parallax layers, horizontal slide, progress indicator","Immersive product discovery. High engagement. Keep navigation visible.
29: 28,Bento Grid Showcase,"bento, grid, features, modular, apple-style, showcase","1. Hero, 2. Bento Grid (Key Features), 3. Detail Cards, 4. Tech Specs, 5. CTA","Floating Action Button or Bottom of Grid","Card backgrounds: #F5F5F7 or Glass. Icons: Vibrant brand colors. Text: Dark.","Hover card scale (1.02), video inside cards, tilt effect, staggered reveal","Scannable value props. High information density without clutter. Mobile stack.
30: 29,Interactive 3D Configurator,"3d, configurator, customizer, interactive, product","1. Hero (Configurator), 2. Feature Highlight (synced), 3. Price/Specs, 4. Purchase","Inside Configurator UI + Sticky Bottom Bar","Neutral studio background. Product: Realistic materials. UI: Minimal overlay.","Real-time rendering, material swap animation, camera rotate/zoom, light reflection","Increases ownership feeling. 360 view reduces return rates. Direct add-to-cart.
31: 30,AI-Driven Dynamic Landing,"ai, dynamic, personalized, adaptive, generative","1. Prompt/Input Hero, 2. Generated Result Preview, 3. How it Works, 4. Value Prop","Input Field (Hero) + 'Try it' Buttons","Adaptive to user input. Dark mode for compute feel. Neon accents.","Typing text effects, shimmering generation loaders, morphing layouts","Immediate value demonstration. 'Show, don't tell'. Low friction start.
````

## File: ui-ux/guides/ui-ux-pro-max/data/products.csv
````
 1: No,Product Type,Keywords,Primary Style Recommendation,Secondary Styles,Landing Page Pattern,Dashboard Style (if applicable),Color Palette Focus,Key Considerations
 2: 1,SaaS (General),"app, b2b, cloud, general, saas, software, subscription",Glassmorphism + Flat Design,"Soft UI Evolution, Minimalism",Hero + Features + CTA,Data-Dense + Real-Time Monitoring,Trust blue + accent contrast,Balance modern feel with clarity. Focus on CTAs.
 3: 2,Micro SaaS,"app, b2b, cloud, indie, micro, micro-saas, niche, saas, small, software, solo, subscription",Flat Design + Vibrant & Block,"Motion-Driven, Micro-interactions",Minimal & Direct + Demo,Executive Dashboard,Vibrant primary + white space,"Keep simple, show product quickly. Speed is key."
 4: 3,E-commerce,"buy, commerce, e, ecommerce, products, retail, sell, shop, store",Vibrant & Block-based,"Aurora UI, Motion-Driven",Feature-Rich Showcase,Sales Intelligence Dashboard,Brand primary + success green,Engagement & conversions. High visual hierarchy.
 5: 4,E-commerce Luxury,"buy, commerce, e, ecommerce, elegant, exclusive, high-end, luxury, premium, products, retail, sell, shop, store",Liquid Glass + Glassmorphism,"3D & Hyperrealism, Aurora UI",Feature-Rich Showcase,Sales Intelligence Dashboard,Premium colors + minimal accent,Elegance & sophistication. Premium materials.
 6: 5,Service Landing Page,"appointment, booking, consultation, conversion, landing, marketing, page, service",Hero-Centric + Trust & Authority,"Social Proof-Focused, Storytelling",Hero-Centric Design,N/A - Analytics for conversions,Brand primary + trust colors,Social proof essential. Show expertise.
 7: 6,B2B Service,"appointment, b, b2b, booking, business, consultation, corporate, enterprise, service",Trust & Authority + Minimal,"Feature-Rich, Conversion-Optimized",Feature-Rich Showcase,Sales Intelligence Dashboard,Professional blue + neutral grey,Credibility essential. Clear ROI messaging.
 8: 7,Financial Dashboard,"admin, analytics, dashboard, data, financial, panel",Dark Mode (OLED) + Data-Dense,"Minimalism, Accessible & Ethical",N/A - Dashboard focused,Financial Dashboard,Dark bg + red/green alerts + trust blue,"High contrast, real-time updates, accuracy paramount."
 9: 8,Analytics Dashboard,"admin, analytics, dashboard, data, panel",Data-Dense + Heat Map & Heatmap,"Minimalism, Dark Mode (OLED)",N/A - Analytics focused,Drill-Down Analytics + Comparative,Cool→Hot gradients + neutral grey,Clarity > aesthetics. Color-coded data priority.
10: 9,Healthcare App,"app, clinic, health, healthcare, medical, patient",Neumorphism + Accessible & Ethical,"Soft UI Evolution, Claymorphism (for patients)",Social Proof-Focused,User Behavior Analytics,Calm blue + health green + trust,Accessibility mandatory. Calming aesthetic.
11: 10,Educational App,"app, course, education, educational, learning, school, training",Claymorphism + Micro-interactions,"Vibrant & Block-based, Flat Design",Storytelling-Driven,User Behavior Analytics,Playful colors + clear hierarchy,Engagement & ease of use. Age-appropriate design.
12: 11,Creative Agency,"agency, creative, design, marketing, studio",Brutalism + Motion-Driven,"Retro-Futurism, Storytelling-Driven",Storytelling-Driven,N/A - Portfolio focused,Bold primaries + artistic freedom,Differentiation key. Wow-factor necessary.
13: 12,Portfolio/Personal,"creative, personal, portfolio, projects, showcase, work",Motion-Driven + Minimalism,"Brutalism, Aurora UI",Storytelling-Driven,N/A - Personal branding,Brand primary + artistic interpretation,Showcase work. Personality shine through.
14: 13,Gaming,"entertainment, esports, game, gaming, play",3D & Hyperrealism + Retro-Futurism,"Motion-Driven, Vibrant & Block",Feature-Rich Showcase,N/A - Game focused,Vibrant + neon + immersive colors,Immersion priority. Performance critical.
15: 14,Government/Public Service,"appointment, booking, consultation, government, public, service",Accessible & Ethical + Minimalism,"Flat Design, Inclusive Design",Minimal & Direct,Executive Dashboard,Professional blue + high contrast,WCAG AAA mandatory. Trust paramount.
16: 15,Fintech/Crypto,"banking, blockchain, crypto, defi, finance, fintech, money, nft, payment, web3",Glassmorphism + Dark Mode (OLED),"Retro-Futurism, Motion-Driven",Conversion-Optimized,Real-Time Monitoring + Predictive,Dark tech colors + trust + vibrant accents,Security perception. Real-time data critical.
17: 16,Social Media App,"app, community, content, entertainment, media, network, sharing, social, streaming, users, video",Vibrant & Block-based + Motion-Driven,"Aurora UI, Micro-interactions",Feature-Rich Showcase,User Behavior Analytics,Vibrant + engagement colors,Engagement & retention. Addictive design ethics.
18: 17,Productivity Tool,"collaboration, productivity, project, task, tool, workflow",Flat Design + Micro-interactions,"Minimalism, Soft UI Evolution",Interactive Product Demo,Drill-Down Analytics,Clear hierarchy + functional colors,Ease of use. Speed & efficiency focus.
19: 18,Design System/Component Library,"component, design, library, system",Minimalism + Accessible & Ethical,"Flat Design, Zero Interface",Feature-Rich Showcase,N/A - Dev focused,Clear hierarchy + code-like structure,Consistency. Developer-first approach.
20: 19,AI/Chatbot Platform,"ai, artificial-intelligence, automation, chatbot, machine-learning, ml, platform",AI-Native UI + Minimalism,"Zero Interface, Glassmorphism",Interactive Product Demo,AI/ML Analytics Dashboard,Neutral + AI Purple (#6366F1),Conversational UI. Streaming text. Context awareness. Minimal chrome.
21: 20,NFT/Web3 Platform,"nft, platform, web",Cyberpunk UI + Glassmorphism,"Aurora UI, 3D & Hyperrealism",Feature-Rich Showcase,Crypto/Blockchain Dashboard,Dark + Neon + Gold (#FFD700),Wallet integration. Transaction feedback. Gas fees display. Dark mode essential.
22: 21,Creator Economy Platform,"creator, economy, platform",Vibrant & Block-based + Bento Box Grid,"Motion-Driven, Aurora UI",Social Proof-Focused,User Behavior Analytics,Vibrant + Brand colors,Creator profiles. Monetization display. Engagement metrics. Social proof.
23: 22,Sustainability/ESG Platform,"ai, artificial-intelligence, automation, esg, machine-learning, ml, platform, sustainability",Organic Biophilic + Minimalism,"Accessible & Ethical, Flat Design",Trust & Authority,Energy/Utilities Dashboard,Green (#228B22) + Earth tones,Carbon footprint visuals. Progress indicators. Certification badges. Eco-friendly imagery.
24: 23,Remote Work/Collaboration Tool,"collaboration, remote, tool, work",Soft UI Evolution + Minimalism,"Glassmorphism, Micro-interactions",Feature-Rich Showcase,Drill-Down Analytics,Calm Blue + Neutral grey,Real-time collaboration. Status indicators. Video integration. Notification management.
25: 24,Mental Health App,"app, health, mental",Neumorphism + Accessible & Ethical,"Claymorphism, Soft UI Evolution",Social Proof-Focused,Healthcare Analytics,Calm Pastels + Trust colors,Calming aesthetics. Privacy-first. Crisis resources. Progress tracking. Accessibility mandatory.
26: 25,Pet Tech App,"app, pet, tech",Claymorphism + Vibrant & Block-based,"Micro-interactions, Flat Design",Storytelling-Driven,User Behavior Analytics,Playful + Warm colors,Pet profiles. Health tracking. Playful UI. Photo galleries. Vet integration.
27: 26,Smart Home/IoT Dashboard,"admin, analytics, dashboard, data, home, iot, panel, smart",Glassmorphism + Dark Mode (OLED),"Minimalism, AI-Native UI",Interactive Product Demo,Real-Time Monitoring,Dark + Status indicator colors,Device status. Real-time controls. Energy monitoring. Automation rules. Quick actions.
28: 27,EV/Charging Ecosystem,"charging, ecosystem, ev",Minimalism + Aurora UI,"Glassmorphism, Organic Biophilic",Hero-Centric Design,Energy/Utilities Dashboard,Electric Blue (#009CD1) + Green,Charging station maps. Range estimation. Cost calculation. Environmental impact.
29: 28,Subscription Box Service,"appointment, booking, box, consultation, membership, plan, recurring, service, subscription",Vibrant & Block-based + Motion-Driven,"Claymorphism, Aurora UI",Feature-Rich Showcase,E-commerce Analytics,Brand + Excitement colors,Unboxing experience. Personalization quiz. Subscription management. Product reveals.
30: 29,Podcast Platform,"platform, podcast",Dark Mode (OLED) + Minimalism,"Motion-Driven, Vibrant & Block-based",Storytelling-Driven,Media/Entertainment Dashboard,Dark + Audio waveform accents,Audio player UX. Episode discovery. Creator tools. Analytics for podcasters.
31: 30,Dating App,"app, dating",Vibrant & Block-based + Motion-Driven,"Aurora UI, Glassmorphism",Social Proof-Focused,User Behavior Analytics,Warm + Romantic (Pink/Red gradients),Profile cards. Swipe interactions. Match animations. Safety features. Video chat.
32: 31,Micro-Credentials/Badges Platform,"badges, credentials, micro, platform",Minimalism + Flat Design,"Accessible & Ethical, Swiss Modernism 2.0",Trust & Authority,Education Dashboard,Trust Blue + Gold (#FFD700),Credential verification. Badge display. Progress tracking. Issuer trust. LinkedIn integration.
33: 32,Knowledge Base/Documentation,"base, documentation, knowledge",Minimalism + Accessible & Ethical,"Swiss Modernism 2.0, Flat Design",FAQ/Documentation,N/A - Documentation focused,Clean hierarchy + minimal color,Search-first. Clear navigation. Code highlighting. Version switching. Feedback system.
34: 33,Hyperlocal Services,"appointment, booking, consultation, hyperlocal, service, services",Minimalism + Vibrant & Block-based,"Micro-interactions, Flat Design",Conversion-Optimized,Drill-Down Analytics + Map,Location markers + Trust colors,Map integration. Service categories. Provider profiles. Booking system. Reviews.
35: 34,Beauty/Spa/Wellness Service,"appointment, beauty, booking, consultation, service, spa, wellness",Soft UI Evolution + Neumorphism,"Glassmorphism, Minimalism",Hero-Centric Design + Social Proof,User Behavior Analytics,Soft pastels (Pink #FFB6C1 Sage #90EE90) + Cream + Gold accents,Calming aesthetic. Booking system. Service menu. Before/after gallery. Testimonials. Relaxing imagery.
36: 35,Luxury/Premium Brand,"brand, elegant, exclusive, high-end, luxury, premium",Liquid Glass + Glassmorphism,"Minimalism, 3D & Hyperrealism",Storytelling-Driven + Feature-Rich,Sales Intelligence Dashboard,Black + Gold (#FFD700) + White + Minimal accent,Elegance paramount. Premium imagery. Storytelling. High-quality visuals. Exclusive feel.
37: 36,Restaurant/Food Service,"appointment, booking, consultation, delivery, food, menu, order, restaurant, service",Vibrant & Block-based + Motion-Driven,"Claymorphism, Flat Design",Hero-Centric Design + Conversion,N/A - Booking focused,Warm colors (Orange Red Brown) + appetizing imagery,Menu display. Online ordering. Reservation system. Food photography. Location/hours prominent.
38: 37,Fitness/Gym App,"app, exercise, fitness, gym, health, workout",Vibrant & Block-based + Dark Mode (OLED),"Motion-Driven, Neumorphism",Feature-Rich Showcase,User Behavior Analytics,Energetic (Orange #FF6B35 Electric Blue) + Dark bg,Progress tracking. Workout plans. Community features. Achievements. Motivational design.
39: 38,Real Estate/Property,"buy, estate, housing, property, real, real-estate, rent",Glassmorphism + Minimalism,"Motion-Driven, 3D & Hyperrealism",Hero-Centric Design + Feature-Rich,Sales Intelligence Dashboard,Trust Blue (#0077B6) + Gold accents + White,Property listings. Virtual tours. Map integration. Agent profiles. Mortgage calculator. High-quality imagery.
40: 39,Travel/Tourism Agency,"agency, booking, creative, design, flight, hotel, marketing, studio, tourism, travel, vacation",Aurora UI + Motion-Driven,"Vibrant & Block-based, Glassmorphism",Storytelling-Driven + Hero-Centric,Booking Analytics,Vibrant destination colors + Sky Blue + Warm accents,Destination showcase. Booking system. Itinerary builder. Reviews. Inspiration galleries. Mobile-first.
41: 40,Hotel/Hospitality,"hospitality, hotel",Liquid Glass + Minimalism,"Glassmorphism, Soft UI Evolution",Hero-Centric Design + Social Proof,Revenue Management Dashboard,Warm neutrals + Gold (#D4AF37) + Brand accent,Room booking. Amenities showcase. Location maps. Guest reviews. Seasonal pricing. Luxury imagery.
42: 41,Wedding/Event Planning,"conference, event, meetup, planning, registration, ticket, wedding",Soft UI Evolution + Aurora UI,"Glassmorphism, Motion-Driven",Storytelling-Driven + Social Proof,N/A - Planning focused,Soft Pink (#FFD6E0) + Gold + Cream + Sage,Portfolio gallery. Vendor directory. Planning tools. Timeline. Budget tracker. Romantic aesthetic.
43: 42,Legal Services,"appointment, attorney, booking, compliance, consultation, contract, law, legal, service, services",Trust & Authority + Minimalism,"Accessible & Ethical, Swiss Modernism 2.0",Trust & Authority + Minimal,Case Management Dashboard,Navy Blue (#1E3A5F) + Gold + White,Credibility paramount. Practice areas. Attorney profiles. Case results. Contact forms. Professional imagery.
44: 43,Insurance Platform,"insurance, platform",Trust & Authority + Flat Design,"Accessible & Ethical, Minimalism",Conversion-Optimized + Trust,Claims Analytics Dashboard,Trust Blue (#0066CC) + Green (security) + Neutral,Quote calculator. Policy comparison. Claims process. Trust signals. Clear pricing. Security badges.
45: 44,Banking/Traditional Finance,"banking, finance, traditional",Minimalism + Accessible & Ethical,"Trust & Authority, Dark Mode (OLED)",Trust & Authority + Feature-Rich,Financial Dashboard,Navy (#0A1628) + Trust Blue + Gold accents,Security-first. Account overview. Transaction history. Mobile banking. Accessibility critical. Trust paramount.
46: 45,Online Course/E-learning,"course, e, learning, online",Claymorphism + Vibrant & Block-based,"Motion-Driven, Flat Design",Feature-Rich Showcase + Social Proof,Education Dashboard,Vibrant learning colors + Progress green,Course catalog. Progress tracking. Video player. Quizzes. Certificates. Community forums. Gamification.
47: 46,Non-profit/Charity,"charity, non, profit",Accessible & Ethical + Organic Biophilic,"Minimalism, Storytelling-Driven",Storytelling-Driven + Trust,Donation Analytics Dashboard,Cause-related colors + Trust + Warm,Impact stories. Donation flow. Transparency reports. Volunteer signup. Event calendar. Emotional connection.
48: 47,Music Streaming,"music, streaming",Dark Mode (OLED) + Vibrant & Block-based,"Motion-Driven, Aurora UI",Feature-Rich Showcase,Media/Entertainment Dashboard,Dark (#121212) + Vibrant accents + Album art colors,Audio player. Playlist management. Artist pages. Personalization. Social features. Waveform visualizations.
49: 48,Video Streaming/OTT,"ott, streaming, video",Dark Mode (OLED) + Motion-Driven,"Glassmorphism, Vibrant & Block-based",Hero-Centric Design + Feature-Rich,Media/Entertainment Dashboard,Dark bg + Content poster colors + Brand accent,Video player. Content discovery. Watchlist. Continue watching. Personalized recommendations. Thumbnail-heavy.
50: 49,Job Board/Recruitment,"board, job, recruitment",Flat Design + Minimalism,"Vibrant & Block-based, Accessible & Ethical",Conversion-Optimized + Feature-Rich,HR Analytics Dashboard,Professional Blue + Success Green + Neutral,Job listings. Search/filter. Company profiles. Application tracking. Resume upload. Salary insights.
51: 50,Marketplace (P2P),"buyers, listings, marketplace, p, platform, sellers",Vibrant & Block-based + Flat Design,"Micro-interactions, Trust & Authority",Feature-Rich Showcase + Social Proof,E-commerce Analytics,Trust colors + Category colors + Success green,Seller/buyer profiles. Listings. Reviews/ratings. Secure payment. Messaging. Search/filter. Trust badges.
52: 51,Logistics/Delivery,"delivery, logistics",Minimalism + Flat Design,"Dark Mode (OLED), Micro-interactions",Feature-Rich Showcase + Conversion,Real-Time Monitoring + Route Analytics,Blue (#2563EB) + Orange (tracking) + Green (delivered),Real-time tracking. Delivery scheduling. Route optimization. Driver management. Status updates. Map integration.
53: 52,Agriculture/Farm Tech,"agriculture, farm, tech",Organic Biophilic + Flat Design,"Minimalism, Accessible & Ethical",Feature-Rich Showcase + Trust,IoT Sensor Dashboard,Earth Green (#4A7C23) + Brown + Sky Blue,Crop monitoring. Weather data. IoT sensors. Yield tracking. Market prices. Sustainable imagery.
54: 53,Construction/Architecture,"architecture, construction",Minimalism + 3D & Hyperrealism,"Brutalism, Swiss Modernism 2.0",Hero-Centric Design + Feature-Rich,Project Management Dashboard,Grey (#4A4A4A) + Orange (safety) + Blueprint Blue,Project portfolio. 3D renders. Timeline. Material specs. Team collaboration. Blueprint aesthetic.
55: 54,Automotive/Car Dealership,"automotive, car, dealership",Motion-Driven + 3D & Hyperrealism,"Dark Mode (OLED), Glassmorphism",Hero-Centric Design + Feature-Rich,Sales Intelligence Dashboard,Brand colors + Metallic accents + Dark/Light,Vehicle showcase. 360° views. Comparison tools. Financing calculator. Test drive booking. High-quality imagery.
56: 55,Photography Studio,"photography, studio",Motion-Driven + Minimalism,"Aurora UI, Glassmorphism",Storytelling-Driven + Hero-Centric,N/A - Portfolio focused,Black + White + Minimal accent,Portfolio gallery. Before/after. Service packages. Booking system. Client galleries. Full-bleed imagery.
57: 56,Coworking Space,"coworking, space",Vibrant & Block-based + Glassmorphism,"Minimalism, Motion-Driven",Hero-Centric Design + Feature-Rich,Occupancy Dashboard,Energetic colors + Wood tones + Brand accent,Space tour. Membership plans. Booking system. Amenities. Community events. Virtual tour.
58: 57,Cleaning Service,"appointment, booking, cleaning, consultation, service",Soft UI Evolution + Flat Design,"Minimalism, Micro-interactions",Conversion-Optimized + Trust,Service Analytics,Fresh Blue (#00B4D8) + Clean White + Green,Service packages. Booking system. Price calculator. Before/after gallery. Reviews. Trust badges.
59: 58,Home Services (Plumber/Electrician),"appointment, booking, consultation, electrician, home, plumber, service, services",Flat Design + Trust & Authority,"Minimalism, Accessible & Ethical",Conversion-Optimized + Trust,Service Analytics,Trust Blue + Safety Orange + Professional grey,Service list. Emergency contact. Booking. Price transparency. Certifications. Local trust signals.
60: 59,Childcare/Daycare,"childcare, daycare",Claymorphism + Vibrant & Block-based,"Soft UI Evolution, Accessible & Ethical",Social Proof-Focused + Trust,Parent Dashboard,Playful pastels + Safe colors + Warm accents,Programs. Staff profiles. Safety certifications. Parent portal. Activity updates. Cheerful imagery.
61: 60,Senior Care/Elderly,"care, elderly, senior",Accessible & Ethical + Soft UI Evolution,"Minimalism, Neumorphism",Trust & Authority + Social Proof,Healthcare Analytics,Calm Blue + Warm neutrals + Large text,Care services. Staff qualifications. Facility tour. Family portal. Large touch targets. High contrast. Accessibility-first.
62: 61,Medical Clinic,"clinic, medical",Accessible & Ethical + Minimalism,"Neumorphism, Trust & Authority",Trust & Authority + Conversion,Healthcare Analytics,Medical Blue (#0077B6) + Trust White + Calm Green,Services. Doctor profiles. Online booking. Patient portal. Insurance info. HIPAA compliant. Trust signals.
63: 62,Pharmacy/Drug Store,"drug, pharmacy, store",Flat Design + Accessible & Ethical,"Minimalism, Trust & Authority",Conversion-Optimized + Trust,Inventory Dashboard,Pharmacy Green + Trust Blue + Clean White,Product catalog. Prescription upload. Refill reminders. Health info. Store locator. Safety certifications.
64: 63,Dental Practice,"dental, practice",Soft UI Evolution + Minimalism,"Accessible & Ethical, Trust & Authority",Social Proof-Focused + Conversion,Patient Analytics,Fresh Blue + White + Smile Yellow accent,Services. Dentist profiles. Before/after. Online booking. Insurance. Patient testimonials. Friendly imagery.
65: 64,Veterinary Clinic,"clinic, veterinary",Claymorphism + Accessible & Ethical,"Soft UI Evolution, Flat Design",Social Proof-Focused + Trust,Pet Health Dashboard,Caring Blue + Pet-friendly colors + Warm accents,Pet services. Vet profiles. Online booking. Pet portal. Emergency info. Friendly animal imagery.
66: 65,Florist/Plant Shop,"florist, plant, shop",Organic Biophilic + Vibrant & Block-based,"Aurora UI, Motion-Driven",Hero-Centric Design + Conversion,E-commerce Analytics,Natural Green + Floral pinks/purples + Earth tones,Product catalog. Occasion categories. Delivery scheduling. Care guides. Seasonal collections. Beautiful imagery.
67: 66,Bakery/Cafe,"bakery, cafe",Vibrant & Block-based + Soft UI Evolution,"Claymorphism, Motion-Driven",Hero-Centric Design + Conversion,N/A - Order focused,Warm Brown + Cream + Appetizing accents,Menu display. Online ordering. Location/hours. Catering. Seasonal specials. Appetizing photography.
68: 67,Coffee Shop,"coffee, shop",Minimalism + Organic Biophilic,"Soft UI Evolution, Flat Design",Hero-Centric Design + Conversion,N/A - Order focused,Coffee Brown (#6F4E37) + Cream + Warm accents,Menu. Online ordering. Loyalty program. Location. Story/origin. Cozy aesthetic.
69: 68,Brewery/Winery,"brewery, winery",Motion-Driven + Storytelling-Driven,"Dark Mode (OLED), Organic Biophilic",Storytelling-Driven + Hero-Centric,N/A - E-commerce focused,Deep amber/burgundy + Gold + Craft aesthetic,Product showcase. Story/heritage. Tasting notes. Events. Club membership. Artisanal imagery.
70: 69,Airline,"ai, airline, artificial-intelligence, automation, machine-learning, ml",Minimalism + Glassmorphism,"Motion-Driven, Accessible & Ethical",Conversion-Optimized + Feature-Rich,Operations Dashboard,Sky Blue + Brand colors + Trust accents,Flight search. Booking. Check-in. Boarding pass. Loyalty program. Route maps. Mobile-first.
71: 70,News/Media Platform,"content, entertainment, media, news, platform, streaming, video",Minimalism + Flat Design,"Dark Mode (OLED), Accessible & Ethical",Hero-Centric Design + Feature-Rich,Media Analytics Dashboard,Brand colors + High contrast + Category colors,Article layout. Breaking news. Categories. Search. Subscription. Mobile reading. Fast loading.
72: 71,Magazine/Blog,"articles, blog, content, magazine, posts, writing",Swiss Modernism 2.0 + Motion-Driven,"Minimalism, Aurora UI",Storytelling-Driven + Hero-Centric,Content Analytics,Editorial colors + Brand primary + Clean white,Article showcase. Category navigation. Author profiles. Newsletter signup. Related content. Typography-focused.
73: 72,Freelancer Platform,"freelancer, platform",Flat Design + Minimalism,"Vibrant & Block-based, Micro-interactions",Feature-Rich Showcase + Conversion,Marketplace Analytics,Professional Blue + Success Green + Neutral,Profile creation. Portfolio. Skill matching. Messaging. Payment. Reviews. Project management.
74: 73,Consulting Firm,"consulting, firm",Trust & Authority + Minimalism,"Swiss Modernism 2.0, Accessible & Ethical",Trust & Authority + Feature-Rich,N/A - Lead generation,Navy + Gold + Professional grey,Service areas. Case studies. Team profiles. Thought leadership. Contact. Professional credibility.
75: 74,Marketing Agency,"agency, creative, design, marketing, studio",Brutalism + Motion-Driven,"Vibrant & Block-based, Aurora UI",Storytelling-Driven + Feature-Rich,Campaign Analytics,Bold brand colors + Creative freedom,Portfolio. Case studies. Services. Team. Creative showcase. Results-focused. Bold aesthetic.
76: 75,Event Management,"conference, event, management, meetup, registration, ticket",Vibrant & Block-based + Motion-Driven,"Glassmorphism, Aurora UI",Hero-Centric Design + Feature-Rich,Event Analytics,Event theme colors + Excitement accents,Event showcase. Registration. Agenda. Speakers. Sponsors. Ticket sales. Countdown timer.
77: 76,Conference/Webinar Platform,"conference, platform, webinar",Glassmorphism + Minimalism,"Motion-Driven, Flat Design",Feature-Rich Showcase + Conversion,Attendee Analytics,Professional Blue + Video accent + Brand,Registration. Agenda. Speaker profiles. Live stream. Networking. Recording access. Virtual event features.
78: 77,Membership/Community,"community, membership",Vibrant & Block-based + Soft UI Evolution,"Bento Box Grid, Micro-interactions",Social Proof-Focused + Conversion,Community Analytics,Community brand colors + Engagement accents,Member benefits. Pricing tiers. Community showcase. Events. Member directory. Exclusive content.
79: 78,Newsletter Platform,"newsletter, platform",Minimalism + Flat Design,"Swiss Modernism 2.0, Accessible & Ethical",Minimal & Direct + Conversion,Email Analytics,Brand primary + Clean white + CTA accent,Subscribe form. Archive. About. Social proof. Sample content. Simple conversion.
80: 79,Digital Products/Downloads,"digital, downloads, products",Vibrant & Block-based + Motion-Driven,"Glassmorphism, Bento Box Grid",Feature-Rich Showcase + Conversion,E-commerce Analytics,Product category colors + Brand + Success green,Product showcase. Preview. Pricing. Instant delivery. License management. Customer reviews.
81: 80,Church/Religious Organization,"church, organization, religious",Accessible & Ethical + Soft UI Evolution,"Minimalism, Trust & Authority",Hero-Centric Design + Social Proof,N/A - Community focused,Warm Gold + Deep Purple/Blue + White,Service times. Events. Sermons. Community. Giving. Location. Welcoming imagery.
82: 81,Sports Team/Club,"club, sports, team",Vibrant & Block-based + Motion-Driven,"Dark Mode (OLED), 3D & Hyperrealism",Hero-Centric Design + Feature-Rich,Performance Analytics,Team colors + Energetic accents,Schedule. Roster. News. Tickets. Merchandise. Fan engagement. Action imagery.
83: 82,Museum/Gallery,"gallery, museum",Minimalism + Motion-Driven,"Swiss Modernism 2.0, 3D & Hyperrealism",Storytelling-Driven + Feature-Rich,Visitor Analytics,Art-appropriate neutrals + Exhibition accents,Exhibitions. Collections. Tickets. Events. Virtual tours. Educational content. Art-focused design.
84: 83,Theater/Cinema,"cinema, theater",Dark Mode (OLED) + Motion-Driven,"Vibrant & Block-based, Glassmorphism",Hero-Centric Design + Conversion,Booking Analytics,Dark + Spotlight accents + Gold,Showtimes. Seat selection. Trailers. Coming soon. Membership. Dramatic imagery.
85: 84,Language Learning App,"app, language, learning",Claymorphism + Vibrant & Block-based,"Micro-interactions, Flat Design",Feature-Rich Showcase + Social Proof,Learning Analytics,Playful colors + Progress indicators + Country flags,Lesson structure. Progress tracking. Gamification. Speaking practice. Community. Achievement badges.
86: 85,Coding Bootcamp,"bootcamp, coding",Dark Mode (OLED) + Minimalism,"Cyberpunk UI, Flat Design",Feature-Rich Showcase + Social Proof,Student Analytics,Code editor colors + Brand + Success green,Curriculum. Projects. Career outcomes. Alumni. Pricing. Application. Terminal aesthetic.
87: 86,Cybersecurity Platform,"cyber, security, platform",Cyberpunk UI + Dark Mode (OLED),"Neubrutalism, Minimal & Direct",Trust & Authority + Real-Time,Real-Time Monitoring + Heat Map,Matrix Green + Deep Black + Terminal feel,Data density. Threat visualization. Dark mode default.
88: 87,Developer Tool / IDE,"dev, developer, tool, ide",Dark Mode (OLED) + Minimalism,"Flat Design, Bento Box Grid",Minimal & Direct + Documentation,Real-Time Monitor + Terminal,Dark syntax theme colors + Blue focus,Keyboard shortcuts. Syntax highlighting. Fast performance.
89: 88,Biotech / Life Sciences,"biotech, biology, science",Glassmorphism + Clean Science,"Minimalism, Organic Biophilic",Storytelling-Driven + Research,Data-Dense + Predictive,Sterile White + DNA Blue + Life Green,Data accuracy. Cleanliness. Complex data viz.
90: 89,Space Tech / Aerospace,"aerospace, space, tech",Holographic / HUD + Dark Mode,"Glassmorphism, 3D & Hyperrealism",Immersive Experience + Hero,Real-Time Monitoring + 3D,Deep Space Black + Star White + Metallic,High-tech feel. Precision. Telemetry data.
91: 90,Architecture / Interior,"architecture, design, interior",Exaggerated Minimalism + High Imagery,"Swiss Modernism 2.0, Parallax",Portfolio Grid + Visuals,Project Management + Gallery,Monochrome + Gold Accent + High Imagery,High-res images. Typography. Space.
92: 91,Quantum Computing Interface,"quantum, computing, physics, qubit, future, science",Holographic / HUD + Dark Mode,"Glassmorphism, Spatial UI",Immersive/Interactive Experience,3D Spatial Data + Real-Time Monitor,Quantum Blue #00FFFF + Deep Black + Interference patterns,Visualize complexity. Qubit states. Probability clouds. High-tech trust.
93: 92,Biohacking / Longevity App,"biohacking, health, longevity, tracking, wellness, science",Biomimetic / Organic 2.0,"Minimalism, Dark Mode (OLED)",Data-Dense + Storytelling,Real-Time Monitor + Biological Data,Cellular Pink/Red + DNA Blue + Clean White,Personal data privacy. Scientific credibility. Biological visualizations.
94: 93,Autonomous Drone Fleet Manager,"drone, autonomous, fleet, aerial, logistics, robotics",HUD / Sci-Fi FUI,"Real-Time Monitor, Spatial UI",Real-Time Monitor,Geographic + Real-Time,Tactical Green #00FF00 + Alert Red + Map Dark,Real-time telemetry. 3D spatial awareness. Latency indicators. Safety alerts.
95: 94,Generative Art Platform,"art, generative, ai, creative, platform, gallery",Minimalism (Frame) + Gen Z Chaos,"Masonry Grid, Dark Mode",Bento Grid Showcase,Gallery / Portfolio,Neutral #F5F5F5 (Canvas) + User Content,Content is king. Fast loading. Creator attribution. Minting flow.
96: 95,Spatial Computing OS / App,"spatial, vr, ar, vision, os, immersive, mixed-reality",Spatial UI (VisionOS),"Glassmorphism, 3D & Hyperrealism",Immersive/Interactive Experience,Spatial Dashboard,Frosted Glass + System Colors + Depth,Gaze/Pinch interaction. Depth hierarchy. Environment awareness.
97: 96,Sustainable Energy / Climate Tech,"climate, energy, sustainable, green, tech, carbon",Organic Biophilic + E-Ink / Paper,"Data-Dense, Swiss Modernism",Interactive Demo + Data,Energy/Utilities Dashboard,Earth Green + Sky Blue + Solar Yellow,Data transparency. Impact visualization. Low-carbon web design.
````

## File: ui-ux/guides/ui-ux-pro-max/data/prompts.csv
````
 1: STT,Style Category,AI Prompt Keywords (Copy-Paste Ready),CSS/Technical Keywords,Implementation Checklist,Design System Variables
 2: 1,Minimalism & Swiss Style,"Design a minimalist landing page. Use: white space, geometric layouts, sans-serif fonts, high contrast, grid-based structure, essential elements only. Avoid shadows and gradients. Focus on clarity and functionality.","display: grid, gap: 2rem, font-family: sans-serif, color: #000 or #FFF, max-width: 1200px, clean borders, no box-shadow unless necessary","☐ Grid-based layout 12-16 columns, ☐ Typography hierarchy clear, ☐ No unnecessary decorations, ☐ WCAG AAA contrast verified, ☐ Mobile responsive grid","--spacing: 2rem, --border-radius: 0px, --font-weight: 400-700, --shadow: none, --accent-color: single primary only"
 3: 2,Neumorphism,"Create a neumorphic UI with soft 3D effects. Use light pastels, rounded corners (12-16px), subtle soft shadows (multiple layers), no hard lines, monochromatic color scheme with light/dark variations. Embossed/debossed effect on interactive elements.","border-radius: 12-16px, box-shadow: -5px -5px 15px rgba(0,0,0,0.1), 5px 5px 15px rgba(255,255,255,0.8), background: linear-gradient(145deg, color1, color2), transform: scale on press","☐ Rounded corners 12-16px consistent, ☐ Multiple shadow layers (2-3), ☐ Pastel color verified, ☐ Monochromatic palette checked, ☐ Press animation smooth 150ms","--border-radius: 14px, --shadow-soft-1: -5px -5px 15px, --shadow-soft-2: 5px 5px 15px, --color-light: #F5F5F5, --color-primary: single pastel"
 4: 3,Glassmorphism,"Design a glassmorphic interface with frosted glass effect. Use backdrop blur (10-20px), translucent overlays (rgba 10-30% opacity), vibrant background colors, subtle borders, light source reflection, layered depth. Perfect for modern overlays and cards.","backdrop-filter: blur(15px), background: rgba(255, 255, 255, 0.15), border: 1px solid rgba(255,255,255,0.2), -webkit-backdrop-filter: blur(15px), z-index layering for depth","☐ Backdrop-filter blur 10-20px, ☐ Translucent white 15-30% opacity, ☐ Subtle border 1px light, ☐ Vibrant background verified, ☐ Text contrast 4.5:1 checked","--blur-amount: 15px, --glass-opacity: 0.15, --border-color: rgba(255,255,255,0.2), --background: vibrant color, --text-color: light/dark based on BG"
 5: 4,Brutalism,"Create a brutalist design with raw, unpolished, stark aesthetic. Use pure primary colors (red, blue, yellow), black & white, no smooth transitions (instant), sharp corners, bold large typography, visible grid lines, default system fonts, intentional 'broken' design elements.","border-radius: 0px, transition: none or 0s, font-family: system-ui or monospace, font-weight: 700+, border: visible 2-4px, colors: #FF0000, #0000FF, #FFFF00, #000000, #FFFFFF","☐ No border-radius (0px), ☐ No transitions (instant), ☐ Bold typography (700+), ☐ Pure primary colors used, ☐ Visible grid/borders, ☐ Asymmetric layout intentional","--border-radius: 0px, --transition-duration: 0s, --font-weight: 700-900, --colors: primary only, --border-style: visible, --grid-visible: true"
 6: 5,3D & Hyperrealism,"Build an immersive 3D interface using realistic textures, 3D models (Three.js/Babylon.js), complex shadows, realistic lighting, parallax scrolling (3-5 layers), physics-based motion. Include skeuomorphic elements with tactile detail.","transform: translate3d, perspective: 1000px, WebGL canvas, Three.js/Babylon.js library, box-shadow: complex multi-layer, background: complex gradients, filter: drop-shadow()","☐ WebGL/Three.js integrated, ☐ 3D models loaded, ☐ Parallax 3-5 layers, ☐ Realistic lighting verified, ☐ Complex shadows rendered, ☐ Physics animation smooth 300-400ms","--perspective: 1000px, --parallax-layers: 5, --lighting-intensity: realistic, --shadow-depth: 20-40%, --animation-duration: 300-400ms"
 7: 6,Vibrant & Block-based,"Design an energetic, vibrant interface with bold block layouts, geometric shapes, high color contrast, large typography (32px+), animated background patterns, duotone effects. Perfect for startups and youth-focused apps. Use 4-6 contrasting colors from complementary/triadic schemes.","display: flex/grid with large gaps (48px+), font-size: 32px+, background: animated patterns (CSS), color: neon/vibrant colors, animation: continuous pattern movement","☐ Block layout with 48px+ gaps, ☐ Large typography 32px+, ☐ 4-6 vibrant colors max, ☐ Animated patterns active, ☐ Scroll-snap enabled, ☐ High contrast verified (7:1+)","--block-gap: 48px, --typography-size: 32px+, --color-palette: 4-6 vibrant colors, --animation: continuous pattern, --contrast-ratio: 7:1+"
 8: 7,Dark Mode (OLED),"Create an OLED-optimized dark interface with deep black (#000000), dark grey (#121212), midnight blue accents. Use minimal glow effects, vibrant neon accents (green, blue, gold, purple), high contrast text. Optimize for eye comfort and OLED power saving.","background: #000000 or #121212, color: #FFFFFF or #E0E0E0, text-shadow: 0 0 10px neon-color (sparingly), filter: brightness(0.8) if needed, color-scheme: dark","☐ Deep black #000000 or #121212, ☐ Vibrant neon accents used, ☐ Text contrast 7:1+, ☐ Minimal glow effects, ☐ OLED power optimization, ☐ No white (#FFFFFF) background","--bg-black: #000000, --bg-dark-grey: #121212, --text-primary: #FFFFFF, --accent-neon: neon colors, --glow-effect: minimal, --oled-optimized: true"
 9: 8,Accessible & Ethical,"Design with WCAG AAA compliance. Include: high contrast (7:1+), large text (16px+), keyboard navigation, screen reader compatibility, focus states visible (3-4px ring), semantic HTML, ARIA labels, skip links, reduced motion support (prefers-reduced-motion), 44x44px touch targets.","color-contrast: 7:1+, font-size: 16px+, outline: 3-4px on :focus-visible, aria-label, role attributes, @media (prefers-reduced-motion), touch-target: 44x44px, cursor: pointer","☐ WCAG AAA verified, ☐ 7:1+ contrast checked, ☐ Keyboard navigation tested, ☐ Screen reader tested, ☐ Focus visible 3-4px, ☐ Semantic HTML used, ☐ Touch targets 44x44px","--contrast-ratio: 7:1, --font-size-min: 16px, --focus-ring: 3-4px, --touch-target: 44x44px, --wcag-level: AAA, --keyboard-accessible: true, --sr-tested: true"
10: 9,Claymorphism,"Design a playful, toy-like interface with soft 3D, chunky elements, bubbly aesthetic, rounded edges (16-24px), thick borders (3-4px), double shadows (inner + outer), pastel colors, smooth animations. Perfect for children's apps and creative tools.","border-radius: 16-24px, border: 3-4px solid, box-shadow: inset -2px -2px 8px, 4px 4px 8px, background: pastel-gradient, animation: soft bounce (cubic-bezier 0.34, 1.56)","☐ Border-radius 16-24px, ☐ Thick borders 3-4px, ☐ Double shadows (inner+outer), ☐ Pastel colors used, ☐ Soft bounce animations, ☐ Playful interactions","--border-radius: 20px, --border-width: 3-4px, --shadow-inner: inset -2px -2px 8px, --shadow-outer: 4px 4px 8px, --color-palette: pastels, --animation: bounce"
11: 10,Aurora UI,"Create a vibrant gradient interface inspired by Northern Lights with mesh gradients, smooth color blends, flowing animations. Use complementary color pairs (blue-orange, purple-yellow), flowing background gradients, subtle continuous animations (8-12s loops), iridescent effects.","background: conic-gradient or radial-gradient with multiple stops, animation: @keyframes gradient (8-12s), background-size: 200% 200%, filter: saturate(1.2), blend-mode: screen or multiply","☐ Mesh/flowing gradients applied, ☐ 8-12s animation loop, ☐ Complementary colors used, ☐ Smooth color transitions, ☐ Iridescent effect subtle, ☐ Text contrast verified","--gradient-colors: complementary pairs, --animation-duration: 8-12s, --blend-mode: screen, --color-saturation: 1.2, --effect: iridescent, --loop-smooth: true"
12: 11,Retro-Futurism,"Build a retro-futuristic (cyberpunk/vaporwave) interface with neon colors (blue, pink, cyan), deep black background, 80s aesthetic, CRT scanlines, glitch effects, neon glow text/borders, monospace fonts, geometric patterns. Use neon text-shadow and animated glitch effects.","color: neon colors (#0080FF, #FF006E, #00FFFF), text-shadow: 0 0 10px neon, background: #000 or #1A1A2E, font-family: monospace, animation: glitch (skew+offset), filter: hue-rotate","☐ Neon colors used, ☐ CRT scanlines effect, ☐ Glitch animations active, ☐ Monospace font, ☐ Deep black background, ☐ Glow effects applied, ☐ 80s patterns present","--neon-colors: #0080FF #FF006E #00FFFF, --background: #000000, --font-family: monospace, --effect: glitch+glow, --scanline-opacity: 0.3, --crt-effect: true"
13: 12,Flat Design,"Create a flat, 2D interface with bold colors, no shadows/gradients, clean lines, simple geometric shapes, icon-heavy, typography-focused, minimal ornamentation. Use 4-6 solid, bright colors in a limited palette with high saturation.","box-shadow: none, background: solid color, border-radius: 0-4px, color: solid (no gradients), fill: solid, stroke: 1-2px, font: bold sans-serif, icons: simplified SVG","☐ No shadows/gradients, ☐ 4-6 solid colors max, ☐ Clean lines consistent, ☐ Simple shapes used, ☐ Icon-heavy layout, ☐ High saturation colors, ☐ Fast loading verified","--shadow: none, --color-palette: 4-6 solid, --border-radius: 2px, --gradient: none, --icons: simplified SVG, --animation: minimal 150-200ms"
14: 13,Skeuomorphism,"Design a realistic, textured interface with 3D depth, real-world metaphors (leather, wood, metal), complex gradients (8-12 stops), realistic shadows, grain/texture overlays, tactile press animations. Perfect for premium/luxury products.","background: complex gradient (8-12 stops), box-shadow: realistic multi-layer, background-image: texture overlay (noise, grain), filter: drop-shadow, transform: scale on press (300-500ms)","☐ Realistic textures applied, ☐ Complex gradients 8-12 stops, ☐ Multi-layer shadows, ☐ Texture overlays present, ☐ Tactile animations smooth, ☐ Depth effect pronounced","--gradient-stops: 8-12, --texture-overlay: noise+grain, --shadow-layers: 3+, --animation-duration: 300-500ms, --depth-effect: pronounced, --tactile: true"
15: 14,Liquid Glass,"Create a premium liquid glass effect with morphing shapes, flowing animations, chromatic aberration, iridescent gradients, smooth 400-600ms transitions. Use SVG morphing for shape changes, dynamic blur, smooth color transitions creating a fluid, premium feel.","animation: morphing SVG paths (400-600ms), backdrop-filter: blur + saturate, filter: hue-rotate + brightness, blend-mode: screen, background: iridescent gradient","☐ Morphing animations 400-600ms, ☐ Chromatic aberration applied, ☐ Dynamic blur active, ☐ Iridescent gradients, ☐ Smooth color transitions, ☐ Premium feel achieved","--morph-duration: 400-600ms, --blur-amount: 15px, --chromatic-aberration: true, --iridescent: true, --blend-mode: screen, --smooth-transitions: true"
16: 15,Motion-Driven,"Build an animation-heavy interface with scroll-triggered animations, microinteractions, parallax scrolling (3-5 layers), smooth transitions (300-400ms), entrance animations, page transitions. Use Intersection Observer for scroll effects, transform for performance, GPU acceleration.","animation: @keyframes scroll-reveal, transform: translateY/X, Intersection Observer API, will-change: transform, scroll-behavior: smooth, animation-duration: 300-400ms","☐ Scroll animations active, ☐ Parallax 3-5 layers, ☐ Entrance animations smooth, ☐ Page transitions fluid, ☐ GPU accelerated, ☐ Prefers-reduced-motion respected","--animation-duration: 300-400ms, --parallax-layers: 5, --scroll-behavior: smooth, --gpu-accelerated: true, --entrance-animation: true, --page-transition: smooth"
17: 16,Micro-interactions,"Design with delightful micro-interactions: small 50-100ms animations, gesture-based responses, tactile feedback, loading spinners, success/error states, subtle hover effects, haptic feedback triggers for mobile. Focus on responsive, contextual interactions.","animation: short 50-100ms, transition: hover states, @media (hover: hover) for desktop, :active for press, haptic-feedback CSS/API, loading animation smooth loop","☐ Micro-animations 50-100ms, ☐ Gesture-responsive, ☐ Tactile feedback visual/haptic, ☐ Loading spinners smooth, ☐ Success/error states clear, ☐ Hover effects subtle","--micro-animation-duration: 50-100ms, --gesture-responsive: true, --haptic-feedback: true, --loading-animation: smooth, --state-feedback: success+error"
18: 17,Inclusive Design,"Design for universal accessibility: high contrast (7:1+), large text (16px+), keyboard-only navigation, screen reader optimization, WCAG AAA compliance, symbol-based color indicators (not color-only), haptic feedback, voice interaction support, reduced motion options.","aria-* attributes complete, role attributes semantic, focus-visible: 3-4px ring, color-contrast: 7:1+, @media (prefers-reduced-motion), alt text on all images, form labels properly associated","☐ WCAG AAA verified, ☐ 7:1+ contrast all text, ☐ Keyboard accessible (Tab/Enter), ☐ Screen reader tested, ☐ Focus visible 3-4px, ☐ No color-only indicators, ☐ Haptic fallback","--contrast-ratio: 7:1, --font-size: 16px+, --keyboard-accessible: true, --sr-compatible: true, --wcag-level: AAA, --color-symbols: true, --haptic: enabled"
19: 18,Zero Interface,"Create a voice-first, gesture-based, AI-driven interface with minimal visible UI, progressive disclosure, voice recognition UI, gesture detection, AI predictions, smart suggestions, context-aware actions. Hide controls until needed.","voice-commands: Web Speech API, gesture-detection: touch events, AI-predictions: hidden by default (reveal on hover), progressive-disclosure: show on demand, minimal UI visible","☐ Voice commands responsive, ☐ Gesture detection active, ☐ AI predictions hidden/revealed, ☐ Progressive disclosure working, ☐ Minimal visible UI, ☐ Smart suggestions contextual","--voice-ui: enabled, --gesture-detection: active, --ai-predictions: smart, --progressive-disclosure: true, --visible-ui: minimal, --context-aware: true"
20: 19,Soft UI Evolution,"Design evolved neumorphism with improved contrast (WCAG AA+), modern aesthetics, subtle depth, accessibility focus. Use soft shadows (softer than flat but clearer than pure neumorphism), better color hierarchy, improved focus states, modern 200-300ms animations.","box-shadow: softer multi-layer (0 2px 4px), background: improved contrast pastels, border-radius: 8-12px, animation: 200-300ms smooth, outline: 2-3px on focus, contrast: 4.5:1+","☐ Improved contrast AA/AAA, ☐ Soft shadows modern, ☐ Border-radius 8-12px, ☐ Animations 200-300ms, ☐ Focus states visible, ☐ Color hierarchy clear","--shadow-soft: modern blend, --border-radius: 10px, --animation-duration: 200-300ms, --contrast-ratio: 4.5:1+, --color-hierarchy: improved, --wcag-level: AA+"
21: 20,Bento Grids,"Design a Bento Grid layout. Use: modular grid system, rounded corners (16-24px), different card sizes (1x1, 2x1, 2x2), card-based hierarchy, soft backgrounds (#F5F5F7), subtle borders, content-first, Apple-style aesthetic.","display: grid, grid-template-columns: repeat(auto-fit, minmax(...)), gap: 1rem, border-radius: 20px, background: #FFF, box-shadow: subtle","☐ Grid layout (CSS Grid), ☐ Rounded corners 16-24px, ☐ Varied card spans, ☐ Content fits card size, ☐ Responsive re-flow, ☐ Apple-like aesthetic","--grid-gap: 20px, --card-radius: 24px, --card-bg: #FFFFFF, --page-bg: #F5F5F7, --shadow: soft"
22: 21,Neubrutalism,"Design a neubrutalist interface. Use: high contrast, hard black borders (3px+), bright pop colors, no blur, sharp or slightly rounded corners, bold typography, hard shadows (offset 4px 4px), raw aesthetic but functional.","border: 3px solid black, box-shadow: 5px 5px 0px black, colors: #FFDB58 #FF6B6B #4ECDC4, font-weight: 700, no gradients","☐ Hard borders (2-4px), ☐ Hard offset shadows, ☐ High saturation colors, ☐ Bold typography, ☐ No blurs/gradients, ☐ Distinctive 'ugly-cute' look","--border-width: 3px, --shadow-offset: 4px, --shadow-color: #000, --colors: high saturation, --font: bold sans"
23: 22,HUD / Sci-Fi FUI,"Design a futuristic HUD (Heads Up Display) or FUI. Use: thin lines (1px), neon cyan/blue on black, technical markers, decorative brackets, data visualization, monospaced tech fonts, glowing elements, transparency.","border: 1px solid rgba(0,255,255,0.5), color: #00FFFF, background: transparent or rgba(0,0,0,0.8), font-family: monospace, text-shadow: 0 0 5px cyan","☐ Fine lines 1px, ☐ Neon glow text/borders, ☐ Monospaced font, ☐ Dark/Transparent BG, ☐ Decorative tech markers, ☐ Holographic feel","--hud-color: #00FFFF, --bg-color: rgba(0,10,20,0.9), --line-width: 1px, --glow: 0 0 5px, --font: monospace"
24: 23,Pixel Art,"Design a pixel art inspired interface. Use: pixelated fonts, 8-bit or 16-bit aesthetic, sharp edges (image-rendering: pixelated), limited color palette, blocky UI elements, retro gaming feel.","font-family: 'Press Start 2P', image-rendering: pixelated, box-shadow: 4px 0 0 #000 (pixel border), no anti-aliasing","☐ Pixelated fonts loaded, ☐ Images sharp (no blur), ☐ CSS box-shadow for pixel borders, ☐ Retro palette, ☐ Blocky layout","--pixel-size: 4px, --font: pixel font, --border-style: pixel-shadow, --anti-alias: none"
````

## File: ui-ux/guides/ui-ux-pro-max/data/react-performance.csv
````
 1: No,Category,Issue,Keywords,Platform,Description,Do,Don't,Code Example Good,Code Example Bad,Severity
 2: 1,Async Waterfall,Defer Await,async await defer branch,React/Next.js,Move await into branches where actually used to avoid blocking unused code paths,Move await operations into branches where they're needed,Await at top of function blocking all branches,"if (skip) return { skipped: true }; const data = await fetch()","const data = await fetch(); if (skip) return { skipped: true }",Critical
 3: 2,Async Waterfall,Promise.all Parallel,promise all parallel concurrent,React/Next.js,Execute independent async operations concurrently using Promise.all(),Use Promise.all() for independent operations,Sequential await for independent operations,"const [user, posts] = await Promise.all([fetchUser(), fetchPosts()])","const user = await fetchUser(); const posts = await fetchPosts()",Critical
 4: 3,Async Waterfall,Dependency Parallelization,better-all dependency parallel,React/Next.js,Use better-all for operations with partial dependencies to maximize parallelism,Use better-all to start each task at earliest possible moment,Wait for unrelated data before starting dependent fetch,"await all({ user() {}, config() {}, profile() { return fetch((await this.$.user).id) } })","const [user, config] = await Promise.all([...]); const profile = await fetchProfile(user.id)",Critical
 5: 4,Async Waterfall,API Route Optimization,api route waterfall promise,React/Next.js,In API routes start independent operations immediately even if not awaited yet,Start promises early and await late,Sequential awaits in API handlers,"const sessionP = auth(); const configP = fetchConfig(); const session = await sessionP","const session = await auth(); const config = await fetchConfig()",Critical
 6: 5,Async Waterfall,Suspense Boundaries,suspense streaming boundary,React/Next.js,Use Suspense to show wrapper UI faster while data loads,Wrap async components in Suspense boundaries,Await data blocking entire page render,"<Suspense fallback={<Skeleton />}><DataDisplay /></Suspense>","const data = await fetchData(); return <DataDisplay data={data} />",High
 7: 6,Bundle Size,Barrel Imports,barrel import direct path,React/Next.js,Import directly from source files instead of barrel files to avoid loading unused modules,Import directly from source path,Import from barrel/index files,"import Check from 'lucide-react/dist/esm/icons/check'","import { Check } from 'lucide-react'",Critical
 8: 7,Bundle Size,Dynamic Imports,dynamic import lazy next,React/Next.js,Use next/dynamic to lazy-load large components not needed on initial render,Use dynamic() for heavy components,Import heavy components at top level,"const Monaco = dynamic(() => import('./monaco'), { ssr: false })","import { MonacoEditor } from './monaco-editor'",Critical
 9: 8,Bundle Size,Defer Third Party,analytics defer third-party,React/Next.js,Load analytics and logging after hydration since they don't block interaction,Load non-critical scripts after hydration,Include analytics in main bundle,"const Analytics = dynamic(() => import('@vercel/analytics'), { ssr: false })","import { Analytics } from '@vercel/analytics/react'",Medium
10: 9,Bundle Size,Conditional Loading,conditional module lazy,React/Next.js,Load large data or modules only when a feature is activated,Dynamic import when feature enabled,Import large modules unconditionally,"useEffect(() => { if (enabled) import('./heavy.js') }, [enabled])","import { heavyData } from './heavy.js'",High
11: 10,Bundle Size,Preload Intent,preload hover focus intent,React/Next.js,Preload heavy bundles on hover/focus before they're needed,Preload on user intent signals,Load only on click,"onMouseEnter={() => import('./editor')}","onClick={() => import('./editor')}",Medium
12: 11,Server,React.cache Dedup,react cache deduplicate request,React/Next.js,Use React.cache() for server-side request deduplication within single request,Wrap data fetchers with cache(),Fetch same data multiple times in tree,"export const getUser = cache(async () => await db.user.find())","export async function getUser() { return await db.user.find() }",Medium
13: 12,Server,LRU Cache Cross-Request,lru cache cross request,React/Next.js,Use LRU cache for data shared across sequential requests,Use LRU for cross-request caching,Refetch same data on every request,"const cache = new LRUCache({ max: 1000, ttl: 5*60*1000 })","Always fetch from database",High
14: 13,Server,Minimize Serialization,serialization rsc boundary,React/Next.js,Only pass fields that client actually uses across RSC boundaries,Pass only needed fields to client components,Pass entire objects to client,"<Profile name={user.name} />","<Profile user={user} /> // 50 fields serialized",High
15: 14,Server,Parallel Fetching,parallel fetch component composition,React/Next.js,Restructure components to parallelize data fetching in RSC,Use component composition for parallel fetches,Sequential fetches in parent component,"<Header /><Sidebar /> // both fetch in parallel","const header = await fetchHeader(); return <><div>{header}</div><Sidebar /></>",Critical
16: 15,Server,After Non-blocking,after non-blocking logging,React/Next.js,Use Next.js after() to schedule work after response is sent,Use after() for logging/analytics,Block response for non-critical operations,"after(async () => { await logAction() }); return Response.json(data)","await logAction(); return Response.json(data)",Medium
17: 16,Client,SWR Deduplication,swr dedup cache revalidate,React/Next.js,Use SWR for automatic request deduplication and caching,Use useSWR for client data fetching,Manual fetch in useEffect,"const { data } = useSWR('/api/users', fetcher)","useEffect(() => { fetch('/api/users').then(setUsers) }, [])",Medium-High
18: 17,Client,Event Listener Dedup,event listener deduplicate global,React/Next.js,Share global event listeners across component instances,Use useSWRSubscription for shared listeners,Register listener per component instance,"useSWRSubscription('global-keydown', () => { window.addEventListener... })","useEffect(() => { window.addEventListener('keydown', handler) }, [])",Low
19: 18,Rerender,Defer State Reads,state read callback subscription,React/Next.js,Don't subscribe to state only used in callbacks,Read state on-demand in callbacks,Subscribe to state used only in handlers,"const handleClick = () => { const params = new URLSearchParams(location.search) }","const params = useSearchParams(); const handleClick = () => { params.get('ref') }",Medium
20: 19,Rerender,Memoized Components,memo extract expensive,React/Next.js,Extract expensive work into memoized components for early returns,Extract to memo() components,Compute expensive values before early return,"const UserAvatar = memo(({ user }) => ...); if (loading) return <Skeleton />","const avatar = useMemo(() => compute(user)); if (loading) return <Skeleton />",Medium
21: 20,Rerender,Narrow Dependencies,effect dependency primitive,React/Next.js,Specify primitive dependencies instead of objects in effects,Use primitive values in dependency arrays,Use object references as dependencies,"useEffect(() => { console.log(user.id) }, [user.id])","useEffect(() => { console.log(user.id) }, [user])",Low
22: 21,Rerender,Derived State,derived boolean subscription,React/Next.js,Subscribe to derived booleans instead of continuous values,Use derived boolean state,Subscribe to continuous values,"const isMobile = useMediaQuery('(max-width: 767px)')","const width = useWindowWidth(); const isMobile = width < 768",Medium
23: 22,Rerender,Functional setState,functional setstate callback,React/Next.js,Use functional setState updates for stable callbacks and no stale closures,Use functional form: setState(curr => ...),Reference state directly in setState,"setItems(curr => [...curr, newItem])","setItems([...items, newItem]) // items in deps",Medium
24: 23,Rerender,Lazy State Init,usestate lazy initialization,React/Next.js,Pass function to useState for expensive initial values,Use function form for expensive init,Compute expensive value directly,"useState(() => buildSearchIndex(items))","useState(buildSearchIndex(items)) // runs every render",Medium
25: 24,Rerender,Transitions,starttransition non-urgent,React/Next.js,Mark frequent non-urgent state updates as transitions,Use startTransition for non-urgent updates,Block UI on every state change,"startTransition(() => setScrollY(window.scrollY))","setScrollY(window.scrollY) // blocks on every scroll",Medium
26: 25,Rendering,SVG Animation Wrapper,svg animation wrapper div,React/Next.js,Wrap SVG in div and animate wrapper for hardware acceleration,Animate div wrapper around SVG,Animate SVG element directly,"<div class='animate-spin'><svg>...</svg></div>","<svg class='animate-spin'>...</svg>",Low
27: 26,Rendering,Content Visibility,content-visibility auto,React/Next.js,Apply content-visibility: auto to defer off-screen rendering,Use content-visibility for long lists,Render all list items immediately,".item { content-visibility: auto; contain-intrinsic-size: 0 80px }","Render 1000 items without optimization",High
28: 27,Rendering,Hoist Static JSX,hoist static jsx element,React/Next.js,Extract static JSX outside components to avoid re-creation,Hoist static elements to module scope,Create static elements inside components,"const skeleton = <div class='animate-pulse' />; function C() { return skeleton }","function C() { return <div class='animate-pulse' /> }",Low
29: 28,Rendering,Hydration No Flicker,hydration mismatch flicker,React/Next.js,Use inline script to set client-only data before hydration,Inject sync script for client-only values,Use useEffect causing flash,"<script dangerouslySetInnerHTML={{ __html: 'el.className = localStorage.theme' }} />","useEffect(() => setTheme(localStorage.theme), []) // flickers",Medium
30: 29,Rendering,Conditional Render,conditional render ternary,React/Next.js,Use ternary instead of && when condition can be 0 or NaN,Use explicit ternary for conditionals,Use && with potentially falsy numbers,"{count > 0 ? <Badge>{count}</Badge> : null}","{count && <Badge>{count}</Badge>} // renders '0'",Low
31: 30,Rendering,Activity Component,activity show hide preserve,React/Next.js,Use Activity component to preserve state/DOM for toggled components,Use Activity for expensive toggle components,Unmount/remount on visibility toggle,"<Activity mode={isOpen ? 'visible' : 'hidden'}><Menu /></Activity>","{isOpen && <Menu />} // loses state",Medium
32: 31,JS Perf,Batch DOM CSS,batch dom css reflow,React/Next.js,Group CSS changes via classes or cssText to minimize reflows,Use class toggle or cssText,Change styles one property at a time,"element.classList.add('highlighted')","el.style.width='100px'; el.style.height='200px'",Medium
33: 32,JS Perf,Index Map Lookup,map index lookup find,React/Next.js,Build Map for repeated lookups instead of multiple .find() calls,Build index Map for O(1) lookups,Use .find() in loops,"const byId = new Map(users.map(u => [u.id, u])); byId.get(id)","users.find(u => u.id === order.userId) // O(n) each time",Low-Medium
34: 33,JS Perf,Cache Property Access,cache property loop,React/Next.js,Cache object property lookups in hot paths,Cache values before loops,Access nested properties in loops,"const val = obj.config.settings.value; for (...) process(val)","for (...) process(obj.config.settings.value)",Low-Medium
35: 34,JS Perf,Cache Function Results,memoize cache function,React/Next.js,Use module-level Map to cache repeated function results,Use Map cache for repeated calls,Recompute same values repeatedly,"const cache = new Map(); if (cache.has(x)) return cache.get(x)","slugify(name) // called 100 times same input",Medium
36: 35,JS Perf,Cache Storage API,localstorage cache read,React/Next.js,Cache localStorage/sessionStorage reads in memory,Cache storage reads in Map,Read storage on every call,"if (!cache.has(key)) cache.set(key, localStorage.getItem(key))","localStorage.getItem('theme') // every call",Low-Medium
37: 36,JS Perf,Combine Iterations,combine filter map loop,React/Next.js,Combine multiple filter/map into single loop,Single loop for multiple categorizations,Chain multiple filter() calls,"for (u of users) { if (u.isAdmin) admins.push(u); if (u.isTester) testers.push(u) }","users.filter(admin); users.filter(tester); users.filter(inactive)",Low-Medium
38: 37,JS Perf,Length Check First,length check array compare,React/Next.js,Check array lengths before expensive comparisons,Early return if lengths differ,Always run expensive comparison,"if (a.length !== b.length) return true; // then compare","a.sort().join() !== b.sort().join() // even when lengths differ",Medium-High
39: 38,JS Perf,Early Return,early return exit function,React/Next.js,Return early when result is determined to skip processing,Return immediately on first error,Process all items then check errors,"for (u of users) { if (!u.email) return { error: 'Email required' } }","let hasError; for (...) { if (!email) hasError=true }; if (hasError)...",Low-Medium
40: 39,JS Perf,Hoist RegExp,regexp hoist module,React/Next.js,Don't create RegExp inside render - hoist or memoize,Hoist RegExp to module scope,Create RegExp every render,"const EMAIL_RE = /^[^@]+@[^@]+$/; function validate() { EMAIL_RE.test(x) }","function C() { const re = new RegExp(pattern); re.test(x) }",Low-Medium
41: 40,JS Perf,Loop Min Max,loop min max sort,React/Next.js,Use loop for min/max instead of sort - O(n) vs O(n log n),Single pass loop for min/max,Sort array to find min/max,"let max = arr[0]; for (x of arr) if (x > max) max = x","arr.sort((a,b) => b-a)[0] // O(n log n)",Low
42: 41,JS Perf,Set Map Lookups,set map includes has,React/Next.js,Use Set/Map for O(1) lookups instead of array.includes(),Convert to Set for membership checks,Use .includes() for repeated checks,"const allowed = new Set(['a','b']); allowed.has(id)","const allowed = ['a','b']; allowed.includes(id)",Low-Medium
43: 42,JS Perf,toSorted Immutable,tosorted sort immutable,React/Next.js,Use toSorted() instead of sort() to avoid mutating arrays,Use toSorted() for immutability,Mutate arrays with sort(),"users.toSorted((a,b) => a.name.localeCompare(b.name))","users.sort((a,b) => a.name.localeCompare(b.name)) // mutates",Medium-High
44: 43,Advanced,Event Handler Refs,useeffectevent ref handler,React/Next.js,Store callbacks in refs for stable effect subscriptions,Use useEffectEvent for stable handlers,Re-subscribe on every callback change,"const onEvent = useEffectEvent(handler); useEffect(() => { listen(onEvent) }, [])","useEffect(() => { listen(handler) }, [handler]) // re-subscribes",Low
45: 44,Advanced,useLatest Hook,uselatest ref callback,React/Next.js,Access latest values in callbacks without adding to dependency arrays,Use useLatest for fresh values in stable callbacks,Add callback to effect dependencies,"const cbRef = useLatest(cb); useEffect(() => { setTimeout(() => cbRef.current()) }, [])","useEffect(() => { setTimeout(() => cb()) }, [cb]) // re-runs",Low
````

## File: ui-ux/guides/ui-ux-pro-max/data/styles.csv
````
 1: STT,Style Category,Type,Keywords,Primary Colors,Secondary Colors,Effects & Animation,Best For,Do Not Use For,Light Mode ✓,Dark Mode ✓,Performance,Accessibility,Mobile-Friendly,Conversion-Focused,Framework Compatibility,Era/Origin,Complexity
 2: 1,Minimalism & Swiss Style,General,"Clean, simple, spacious, functional, white space, high contrast, geometric, sans-serif, grid-based, essential","Monochromatic, Black #000000, White #FFFFFF","Neutral (Beige #F5F1E8, Grey #808080, Taupe #B38B6D), Primary accent","Subtle hover (200-250ms), smooth transitions, sharp shadows if any, clear type hierarchy, fast loading","Enterprise apps, dashboards, documentation sites, SaaS platforms, professional tools","Creative portfolios, entertainment, playful brands, artistic experiments",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,✓ High,◐ Medium,"Tailwind 10/10, Bootstrap 9/10, MUI 9/10",1950s Swiss,Low
 3: 2,Neumorphism,General,"Soft UI, embossed, debossed, convex, concave, light source, subtle depth, rounded (12-16px), monochromatic","Light pastels: Soft Blue #C8E0F4, Soft Pink #F5E0E8, Soft Grey #E8E8E8","Tints/shades (±30%), gradient subtlety, color harmony","Soft box-shadow (multiple: -5px -5px 15px, 5px 5px 15px), smooth press (150ms), inner subtle shadow","Health/wellness apps, meditation platforms, fitness trackers, minimal interaction UIs","Complex apps, critical accessibility, data-heavy dashboards, high-contrast required",✓ Full,◐ Partial,⚡ Good,⚠ Low contrast,✓ Good,◐ Medium,"Tailwind 8/10, CSS-in-JS 9/10",2020s Modern,Medium
 4: 3,Glassmorphism,General,"Frosted glass, transparent, blurred background, layered, vibrant background, light source, depth, multi-layer","Translucent white: rgba(255,255,255,0.1-0.3)","Vibrant: Electric Blue #0080FF, Neon Purple #8B00FF, Vivid Pink #FF1493, Teal #20B2AA","Backdrop blur (10-20px), subtle border (1px solid rgba white 0.2), light reflection, Z-depth","Modern SaaS, financial dashboards, high-end corporate, lifestyle apps, modal overlays, navigation","Low-contrast backgrounds, critical accessibility, performance-limited, dark text on dark",✓ Full,✓ Full,⚠ Good,⚠ Ensure 4.5:1,✓ Good,✓ High,"Tailwind 9/10, MUI 8/10, Chakra 8/10",2020s Modern,Medium
 5: 4,Brutalism,General,"Raw, unpolished, stark, high contrast, plain text, default fonts, visible borders, asymmetric, anti-design","Primary: Red #FF0000, Blue #0000FF, Yellow #FFFF00, Black #000000, White #FFFFFF","Limited: Neon Green #00FF00, Hot Pink #FF00FF, minimal secondary","No smooth transitions (instant), sharp corners (0px), bold typography (700+), visible grid, large blocks","Design portfolios, artistic projects, counter-culture brands, editorial/media sites, tech blogs","Corporate environments, conservative industries, critical accessibility, customer-facing professional",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,◐ Medium,✗ Low,"Tailwind 10/10, Bootstrap 7/10",1950s Brutalist,Low
 6: 5,3D & Hyperrealism,General,"Depth, realistic textures, 3D models, spatial navigation, tactile, skeuomorphic elements, rich detail, immersive","Deep Navy #001F3F, Forest Green #228B22, Burgundy #800020, Gold #FFD700, Silver #C0C0C0","Complex gradients (5-10 stops), realistic lighting, shadow variations (20-40% darker)","WebGL/Three.js 3D, realistic shadows (layers), physics lighting, parallax (3-5 layers), smooth 3D (300-400ms)","Gaming, product showcase, immersive experiences, high-end e-commerce, architectural viz, VR/AR","Low-end mobile, performance-limited, critical accessibility, data tables/forms",◐ Partial,◐ Partial,❌ Poor,⚠ Not accessible,✗ Low,◐ Medium,"Three.js 10/10, R3F 10/10, Babylon.js 10/10",2020s Modern,High
 7: 6,Vibrant & Block-based,General,"Bold, energetic, playful, block layout, geometric shapes, high color contrast, duotone, modern, energetic","Neon Green #39FF14, Electric Purple #BF00FF, Vivid Pink #FF1493, Bright Cyan #00FFFF, Sunburst #FFAA00","Complementary: Orange #FF7F00, Shocking Pink #FF006E, Lime #CCFF00, triadic schemes","Large sections (48px+ gaps), animated patterns, bold hover (color shift), scroll-snap, large type (32px+), 200-300ms","Startups, creative agencies, gaming, social media, youth-focused, entertainment, consumer","Financial institutions, healthcare, formal business, government, conservative, elderly",✓ Full,✓ Full,⚡ Good,◐ Ensure WCAG,✓ High,✓ High,"Tailwind 10/10, Chakra 9/10, Styled 9/10",2020s Modern,Medium
 8: 7,Dark Mode (OLED),General,"Dark theme, low light, high contrast, deep black, midnight blue, eye-friendly, OLED, night mode, power efficient","Deep Black #000000, Dark Grey #121212, Midnight Blue #0A0E27","Vibrant accents: Neon Green #39FF14, Electric Blue #0080FF, Gold #FFD700, Plasma Purple #BF00FF","Minimal glow (text-shadow: 0 0 10px), dark-to-light transitions, low white emission, high readability, visible focus","Night-mode apps, coding platforms, entertainment, eye-strain prevention, OLED devices, low-light","Print-first content, high-brightness outdoor, color-accuracy-critical",✗ No,✓ Only,⚡ Excellent,✓ WCAG AAA,✓ High,◐ Low,"Tailwind 10/10, MUI 10/10, Chakra 10/10",2020s Modern,Low
 9: 8,Accessible & Ethical,General,"High contrast, large text (16px+), keyboard navigation, screen reader friendly, WCAG compliant, focus state, semantic","WCAG AA/AAA (4.5:1 min), simple primary, clear secondary, high luminosity (7:1+)","Symbol-based colors (not color-only), supporting patterns, inclusive combinations","Clear focus rings (3-4px), ARIA labels, skip links, responsive design, reduced motion, 44x44px touch targets","Government, healthcare, education, inclusive products, large audience, legal compliance, public",None - accessibility universal,✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,✓ High,✓ High,"All frameworks 10/10",Universal,Low
10: 9,Claymorphism,General,"Soft 3D, chunky, playful, toy-like, bubbly, thick borders (3-4px), double shadows, rounded (16-24px)","Pastel: Soft Peach #FDBCB4, Baby Blue #ADD8E6, Mint #98FF98, Lilac #E6E6FA, light BG","Soft gradients (pastel-to-pastel), light/dark variations (20-30%), gradient subtle","Inner+outer shadows (subtle, no hard lines), soft press (200ms ease-out), fluffy elements, smooth transitions","Educational apps, children's apps, SaaS platforms, creative tools, fun-focused, onboarding, casual games","Formal corporate, professional services, data-critical, serious/medical, legal apps, finance",✓ Full,◐ Partial,⚡ Good,⚠ Ensure 4.5:1,✓ High,✓ High,"Tailwind 9/10, CSS-in-JS 9/10",2020s Modern,Medium
11: 10,Aurora UI,General,"Vibrant gradients, smooth blend, Northern Lights effect, mesh gradient, luminous, atmospheric, abstract","Complementary: Blue-Orange, Purple-Yellow, Electric Blue #0080FF, Magenta #FF1493, Cyan #00FFFF","Smooth transitions (Blue→Purple→Pink→Teal), iridescent effects, blend modes (screen, multiply)","Large flowing CSS/SVG gradients, subtle 8-12s animations, depth via color layering, smooth morph","Modern SaaS, creative agencies, branding, music platforms, lifestyle, premium products, hero sections","Data-heavy dashboards, critical accessibility, content-heavy where distraction issues",✓ Full,✓ Full,⚠ Good,⚠ Text contrast,✓ Good,✓ High,"Tailwind 9/10, CSS-in-JS 10/10",2020s Modern,Medium
12: 11,Retro-Futurism,General,"Vintage sci-fi, 80s aesthetic, neon glow, geometric patterns, CRT scanlines, pixel art, cyberpunk, synthwave","Neon Blue #0080FF, Hot Pink #FF006E, Cyan #00FFFF, Deep Black #1A1A2E, Purple #5D34D0","Metallic Silver #C0C0C0, Gold #FFD700, duotone, 80s Pink #FF10F0, neon accents","CRT scanlines (::before overlay), neon glow (text-shadow+box-shadow), glitch effects (skew/offset keyframes)","Gaming, entertainment, music platforms, tech brands, artistic projects, nostalgic, cyberpunk","Conservative industries, critical accessibility, professional/corporate, elderly, legal/finance",✓ Full,✓ Dark focused,⚠ Moderate,⚠ High contrast/strain,◐ Medium,◐ Medium,"Tailwind 8/10, CSS-in-JS 9/10",1980s Retro,Medium
13: 12,Flat Design,General,"2D, minimalist, bold colors, no shadows, clean lines, simple shapes, typography-focused, modern, icon-heavy","Solid bright: Red, Orange, Blue, Green, limited palette (4-6 max)","Complementary colors, muted secondaries, high saturation, clean accents","No gradients/shadows, simple hover (color/opacity shift), fast loading, clean transitions (150-200ms ease), minimal icons","Web apps, mobile apps, cross-platform, startup MVPs, user-friendly, SaaS, dashboards, corporate","Complex 3D, premium/luxury, artistic portfolios, immersive experiences, high-detail",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,✓ High,✓ High,"Tailwind 10/10, Bootstrap 10/10, MUI 9/10",2010s Modern,Low
14: 13,Skeuomorphism,General,"Realistic, texture, depth, 3D appearance, real-world metaphors, shadows, gradients, tactile, detailed, material","Rich realistic: wood, leather, metal colors, detailed gradients (8-12 stops), metallic effects","Realistic lighting gradients, shadow variations (30-50% darker), texture overlays, material colors","Realistic shadows (layers), depth (perspective), texture details (noise, grain), realistic animations (300-500ms)","Legacy apps, gaming, immersive storytelling, premium products, luxury, realistic simulations, education","Modern enterprise, critical accessibility, low-performance, web (use Flat/Modern)",◐ Partial,◐ Partial,❌ Poor,⚠ Textures reduce readability,✗ Low,◐ Medium,"CSS-in-JS 7/10, Custom 8/10",2007-2012 iOS,High
15: 14,Liquid Glass,General,"Flowing glass, morphing, smooth transitions, fluid effects, translucent, animated blur, iridescent, chromatic aberration","Vibrant iridescent (rainbow spectrum), translucent base with opacity shifts, gradient fluidity","Chromatic aberration (Red-Cyan), iridescent oil-spill, fluid gradient blends, holographic effects","Morphing elements (SVG/CSS), fluid animations (400-600ms curves), dynamic blur (backdrop-filter), color transitions","Premium SaaS, high-end e-commerce, creative platforms, branding experiences, luxury portfolios","Performance-limited, critical accessibility, complex data, budget projects",✓ Full,✓ Full,⚠ Moderate-Poor,⚠ Text contrast,◐ Medium,✓ High,"Framer Motion 10/10, GSAP 10/10",2020s Modern,High
16: 15,Motion-Driven,General,"Animation-heavy, microinteractions, smooth transitions, scroll effects, parallax, entrance anim, page transitions","Bold colors emphasize movement, high contrast animated, dynamic gradients, accent action colors","Transitional states, success (Green #22C55E), error (Red #EF4444), neutral feedback","Scroll anim (Intersection Observer), hover (300-400ms), entrance, parallax (3-5 layers), page transitions","Portfolio sites, storytelling platforms, interactive experiences, entertainment apps, creative, SaaS","Data dashboards, critical accessibility, low-power devices, content-heavy, motion-sensitive",✓ Full,✓ Full,⚠ Good,⚠ Prefers-reduced-motion,✓ Good,✓ High,"GSAP 10/10, Framer Motion 10/10",2020s Modern,High
17: 16,Micro-interactions,General,"Small animations, gesture-based, tactile feedback, subtle animations, contextual interactions, responsive","Subtle color shifts (10-20%), feedback: Green #22C55E, Red #EF4444, Amber #F59E0B","Accent feedback, neutral supporting, clear action indicators","Small hover (50-100ms), loading spinners, success/error state anim, gesture-triggered (swipe/pinch), haptic","Mobile apps, touchscreen UIs, productivity tools, user-friendly, consumer apps, interactive components","Desktop-only, critical performance, accessibility-first (alternatives needed)",✓ Full,✓ Full,⚡ Excellent,✓ Good,✓ High,✓ High,"Framer Motion 10/10, React Spring 9/10",2020s Modern,Medium
18: 17,Inclusive Design,General,"Accessible, color-blind friendly, high contrast, haptic feedback, voice interaction, screen reader, WCAG AAA, universal","WCAG AAA (7:1+ contrast), avoid red-green only, symbol-based indicators, high contrast primary","Supporting patterns (stripes, dots, hatch), symbols, combinations, clear non-color indicators","Haptic feedback (vibration), voice guidance, focus indicators (4px+ ring), motion options, alt content, semantic","Public services, education, healthcare, finance, government, accessible consumer, inclusive",None - accessibility universal,✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,✓ High,✓ High,"All frameworks 10/10",Universal,Low
19: 18,Zero Interface,General,"Minimal visible UI, voice-first, gesture-based, AI-driven, invisible controls, predictive, context-aware, ambient","Neutral backgrounds: Soft white #FAFAFA, light grey #F0F0F0, warm off-white #F5F1E8","Subtle feedback: light green, light red, minimal UI elements, soft accents","Voice recognition UI, gesture detection, AI predictions (smooth reveal), progressive disclosure, smart suggestions","Voice assistants, AI platforms, future-forward UX, smart home, contextual computing, ambient experiences","Complex workflows, data-entry heavy, traditional systems, legacy support, explicit control",✓ Full,✓ Full,⚡ Excellent,✓ Excellent,✓ High,✓ High,"Tailwind 10/10, Custom 10/10",2020s AI-Era,Low
20: 19,Soft UI Evolution,General,"Evolved soft UI, better contrast, modern aesthetics, subtle depth, accessibility-focused, improved shadows, hybrid","Improved contrast pastels: Soft Blue #87CEEB, Soft Pink #FFB6C1, Soft Green #90EE90, better hierarchy","Better combinations, accessible secondary, supporting with improved contrast, modern accents","Improved shadows (softer than flat, clearer than neumorphism), modern (200-300ms), focus visible, WCAG AA/AAA","Modern enterprise apps, SaaS platforms, health/wellness, modern business tools, professional, hybrid","Extreme minimalism, critical performance, systems without modern OS",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AA+,✓ High,✓ High,"Tailwind 9/10, MUI 9/10, Chakra 9/10",2020s Modern,Medium
21: 20,Hero-Centric Design,Landing Page,"Large hero section, compelling headline, high-contrast CTA, product showcase, value proposition, hero image/video, dramatic visual","Brand primary color, white/light backgrounds for contrast, accent color for CTA","Supporting colors for secondary CTAs, accent highlights, trust elements (testimonials, logos)","Smooth scroll reveal, fade-in animations on hero, subtle background parallax, CTA glow/pulse effect","SaaS landing pages, product launches, service landing pages, B2B platforms, tech companies","Complex navigation, multi-page experiences, data-heavy applications",✓ Full,✓ Full,⚡ Good,✓ WCAG AA,✓ Full,✓ Very High,"Tailwind 10/10, Bootstrap 9/10",2020s Modern,Medium
22: 21,Conversion-Optimized,Landing Page,"Form-focused, minimalist design, single CTA focus, high contrast, urgency elements, trust signals, social proof, clear value","Primary brand color, high-contrast white/light backgrounds, warning/urgency colors for time-limited offers","Secondary CTA color (muted), trust element colors (testimonial highlights), accent for key benefits","Hover states on CTA (color shift, slight scale), form field focus animations, loading spinner, success feedback","E-commerce product pages, free trial signups, lead generation, SaaS pricing pages, limited-time offers","Complex feature explanations, multi-product showcases, technical documentation",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AA,✓ Full (mobile-optimized),✓ Very High
23: 22,Feature-Rich Showcase,Landing Page,"Multiple feature sections, grid layout, benefit cards, visual feature demonstrations, interactive elements, problem-solution pairs","Primary brand, bright secondary colors for feature cards, contrasting accent for CTAs","Supporting colors for: benefits (green), problems (red/orange), features (blue/purple), social proof (neutral)","Card hover effects (lift/scale), icon animations on scroll, feature toggle animations, smooth section transitions","Enterprise SaaS, software tools landing pages, platform services, complex product explanations, B2B products","Simple product pages, early-stage startups with few features, entertainment landing pages",✓ Full,✓ Full,⚡ Good,✓ WCAG AA,✓ Good,✓ High
24: 23,Minimal & Direct,Landing Page,"Minimal text, white space heavy, single column layout, direct messaging, clean typography, visual-centric, fast-loading","Monochromatic primary, white background, single accent color for CTA, black/dark grey text","Minimal secondary colors, reserved for critical CTAs only, neutral supporting elements","Very subtle hover effects, minimal animations, fast page load (no heavy animations), smooth scroll","Simple service landing pages, indie products, consulting services, micro SaaS, freelancer portfolios","Feature-heavy products, complex explanations, multi-product showcases",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,✓ Full,✓ High
25: 24,Social Proof-Focused,Landing Page,"Testimonials prominent, client logos displayed, case studies sections, reviews/ratings, user avatars, success metrics, credibility markers","Primary brand, trust colors (blue), success/growth colors (green), neutral backgrounds","Testimonial highlight colors, logo grid backgrounds (light grey), badge/achievement colors","Testimonial carousel animations, logo grid fade-in, stat counter animations (number count-up), review star ratings","B2B SaaS, professional services, premium products, e-commerce conversion pages, established brands","Startup MVPs, products without users, niche/experimental products",✓ Full,✓ Full,⚡ Good,✓ WCAG AA,✓ Full,✓ High
26: 25,Interactive Product Demo,Landing Page,"Embedded product mockup/video, interactive elements, product walkthrough, step-by-step guides, hover-to-reveal features, embedded demos","Primary brand, interface colors matching product, demo highlight colors for interactive elements","Product UI colors, tutorial step colors (numbered progression), hover state indicators","Product animation playback, step progression animations, hover reveal effects, smooth zoom on interaction","SaaS platforms, tool/software products, productivity apps landing pages, developer tools, productivity software","Simple services, consulting, non-digital products, complexity-averse audiences",✓ Full,✓ Full,⚠ Good (video/interactive),✓ WCAG AA,✓ Good,✓ Very High
27: 26,Trust & Authority,Landing Page,"Certificates/badges displayed, expert credentials, case studies with metrics, before/after comparisons, industry recognition, security badges","Professional colors (blue/grey), trust colors, certification badge colors (gold/silver accents)","Certificate highlight colors, metric showcase colors, comparison highlight (success green)","Badge hover effects, metric pulse animations, certificate carousel, smooth stat reveal","Healthcare/medical landing pages, financial services, enterprise software, premium/luxury products, legal services","Casual products, entertainment, viral/social-first products",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,✓ Full,✓ High
28: 27,Storytelling-Driven,Landing Page,"Narrative flow, visual story progression, section transitions, consistent character/brand voice, emotional messaging, journey visualization","Brand primary, warm/emotional colors, varied accent colors per story section, high visual variety","Story section color coding, emotional state colors (calm, excitement, success), transitional gradients","Section-to-section animations, scroll-triggered reveals, character/icon animations, morphing transitions, parallax narrative","Brand/startup stories, mission-driven products, premium/lifestyle brands, documentary-style products, educational","Technical/complex products (unless narrative-driven), traditional enterprise software",✓ Full,✓ Full,⚠ Moderate (animations),✓ WCAG AA,✓ Good,✓ High
29: 28,Data-Dense Dashboard,BI/Analytics,"Multiple charts/widgets, data tables, KPI cards, minimal padding, grid layout, space-efficient, maximum data visibility","Neutral primary (light grey/white #F5F5F5), data colors (blue/green/red), dark text #333333","Chart colors: success (green #22C55E), warning (amber #F59E0B), alert (red #EF4444), neutral (grey)","Hover tooltips, chart zoom on click, row highlighting on hover, smooth filter animations, data loading spinners","Business intelligence dashboards, financial analytics, enterprise reporting, operational dashboards, data warehousing","Marketing dashboards, consumer-facing analytics, simple reporting",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AA,◐ Medium,✗ Not applicable
30: 29,Heat Map & Heatmap Style,BI/Analytics,"Color-coded grid/matrix, data intensity visualization, geographical heat maps, correlation matrices, cell-based representation, gradient coloring","Gradient scale: Cool (blue #0080FF) to hot (red #FF0000), neutral middle (white/yellow)","Support gradients: Light (cool blue) to dark (warm red), divergent for positive/negative data, monochromatic options","Color gradient transitions on data change, cell highlighting on hover, tooltip reveal on click, smooth color animation","Geographical analysis, performance matrices, correlation analysis, user behavior heatmaps, temperature/intensity data","Linear data representation, categorical comparisons (use bar charts), small datasets",✓ Full,✓ Full (with adjustments),⚡ Excellent,⚠ Colorblind considerations,◐ Medium,✗ Not applicable
31: 30,Executive Dashboard,BI/Analytics,"High-level KPIs, large key metrics, minimal detail, summary view, trend indicators, at-a-glance insights, executive summary","Brand colors, professional palette (blue/grey/white), accent for KPIs, red for alerts/concerns","KPI highlight colors: positive (green), negative (red), neutral (grey), trend arrow colors","KPI value animations (count-up), trend arrow direction animations, metric card hover lift, alert pulse effect","C-suite dashboards, business summary reports, decision-maker dashboards, strategic planning views","Detailed analyst dashboards, technical deep-dives, operational monitoring",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AA,✗ Low (not mobile-optimized),✗ Not applicable
32: 31,Real-Time Monitoring,BI/Analytics,"Live data updates, status indicators, alert notifications, streaming data visualization, active monitoring, streaming charts","Alert colors: critical (red #FF0000), warning (orange #FFA500), normal (green #22C55E), updating (blue animation)","Status indicator colors, chart line colors varying by metric, streaming data highlight colors","Real-time chart animations, alert pulse/glow, status indicator blink animation, smooth data stream updates, loading effect","System monitoring dashboards, DevOps dashboards, real-time analytics, stock market dashboards, live event tracking","Historical analysis, long-term trend reports, archived data dashboards",✓ Full,✓ Full,⚡ Good (real-time load),✓ WCAG AA,◐ Medium,✗ Not applicable
33: 32,Drill-Down Analytics,BI/Analytics,"Hierarchical data exploration, expandable sections, interactive drill-down paths, summary-to-detail flow, context preservation","Primary brand, breadcrumb colors, drill-level indicator colors, hierarchy depth colors","Drill-down path indicator colors, level-specific colors, highlight colors for selected level, transition colors","Drill-down expand animations, breadcrumb click transitions, smooth detail reveal, level change smooth, data reload animation","Sales analytics, product analytics, funnel analysis, multi-dimensional data exploration, business intelligence","Simple linear data, single-metric dashboards, streaming real-time dashboards",✓ Full,✓ Full,⚡ Good,✓ WCAG AA,◐ Medium,✗ Not applicable
34: 33,Comparative Analysis Dashboard,BI/Analytics,"Side-by-side comparisons, period-over-period metrics, A/B test results, regional comparisons, performance benchmarks","Comparison colors: primary (blue), comparison (orange/purple), delta indicator (green/red)","Winning metric color (green), losing metric color (red), neutral comparison (grey), benchmark colors","Comparison bar animations (grow to value), delta indicator animations (direction arrows), highlight on compare","Period-over-period reporting, A/B test dashboards, market comparison, competitive analysis, regional performance","Single metric dashboards, future projections (use forecasting), real-time only (no historical)",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AA,◐ Medium,✗ Not applicable
35: 34,Predictive Analytics,BI/Analytics,"Forecast lines, confidence intervals, trend projections, scenario modeling, AI-driven insights, anomaly detection visualization","Forecast line color (distinct from actual), confidence interval shading, anomaly highlight (red alert), trend colors","High confidence (dark color), low confidence (light color), anomaly colors (red/orange), normal trend (green/blue)","Forecast line animation on draw, confidence band fade-in, anomaly pulse alert, smoothing function animations","Forecasting dashboards, anomaly detection systems, trend prediction dashboards, AI-powered analytics, budget planning","Historical-only dashboards, simple reporting, real-time operational dashboards",✓ Full,✓ Full,⚠ Good (computation),✓ WCAG AA,◐ Medium,✗ Not applicable
36: 35,User Behavior Analytics,BI/Analytics,"Funnel visualization, user flow diagrams, conversion tracking, engagement metrics, user journey mapping, cohort analysis","Funnel stage colors: high engagement (green), drop-off (red), conversion (blue), user flow arrows (grey)","Stage completion colors (success), abandonment colors (warning), engagement levels (gradient), cohort colors","Funnel animation (fill-down), flow diagram animations (connection draw), conversion pulse, engagement bar fill","Conversion funnel analysis, user journey tracking, engagement analytics, cohort analysis, retention tracking","Real-time operational metrics, technical system monitoring, financial transactions",✓ Full,✓ Full,⚡ Good,✓ WCAG AA,✓ Good,✗ Not applicable
37: 36,Financial Dashboard,BI/Analytics,"Revenue metrics, profit/loss visualization, budget tracking, financial ratios, portfolio performance, cash flow, audit trail","Financial colors: profit (green #22C55E), loss (red #EF4444), neutral (grey), trust (dark blue #003366)","Revenue highlight (green), expenses (red), budget variance (orange/red), balance (grey), accuracy (blue)","Number animations (count-up), trend direction indicators, percentage change animations, profit/loss color transitions","Financial reporting, accounting dashboards, portfolio tracking, budget monitoring, banking analytics","Simple business dashboards, entertainment/social metrics, non-financial data",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,✗ Low,✗ Not applicable
38: 37,Sales Intelligence Dashboard,BI/Analytics,"Deal pipeline, sales metrics, territory performance, sales rep leaderboard, win-loss analysis, quota tracking, forecast accuracy","Sales colors: won (green), lost (red), in-progress (blue), blocked (orange), quota met (gold), quota missed (grey)","Pipeline stage colors, rep performance colors, quota achievement colors, forecast accuracy colors","Deal movement animations, metric updates, leaderboard ranking changes, gauge needle movements, status change highlights","CRM dashboards, sales management, opportunity tracking, performance management, quota planning","Marketing analytics, customer support metrics, HR dashboards",✓ Full,✓ Full,⚡ Good,✓ WCAG AA,◐ Medium,✗ Not applicable,"Recharts 9/10, Chart.js 9/10",2020s Modern,Medium
39: 38,Neubrutalism,General,"Bold borders, black outlines, primary colors, thick shadows, no gradients, flat colors, 45° shadows, playful, Gen Z","#FFEB3B (Yellow), #FF5252 (Red), #2196F3 (Blue), #000000 (Black borders)","Limited accent colors, high contrast combinations, no gradients allowed","box-shadow: 4px 4px 0 #000, border: 3px solid #000, no gradients, sharp corners (0px), bold typography","Gen Z brands, startups, creative agencies, Figma-style apps, Notion-style interfaces, tech blogs","Luxury brands, finance, healthcare, conservative industries (too playful)",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,✓ High,✓ High,"Tailwind 10/10, Bootstrap 8/10",2020s Modern,Low
40: 39,Bento Box Grid,General,"Modular cards, asymmetric grid, varied sizes, Apple-style, dashboard tiles, negative space, clean hierarchy, cards","Neutral base + brand accent, #FFFFFF, #F5F5F5, brand primary","Subtle gradients, shadow variations, accent highlights for interactive cards","grid-template with varied spans, rounded-xl (16px), subtle shadows, hover scale (1.02), smooth transitions","Dashboards, product pages, portfolios, Apple-style marketing, feature showcases, SaaS","Dense data tables, text-heavy content, real-time monitoring",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AA,✓ High,✓ High,"Tailwind 10/10, CSS Grid 10/10",2020s Apple,Low
41: 40,Y2K Aesthetic,General,"Neon pink, chrome, metallic, bubblegum, iridescent, glossy, retro-futurism, 2000s, futuristic nostalgia","#FF69B4 (Hot Pink), #00FFFF (Cyan), #C0C0C0 (Silver), #9400D3 (Purple)","Metallic gradients, glossy overlays, iridescent effects, chrome textures","linear-gradient metallic, glossy buttons, 3D chrome effects, glow animations, bubble shapes","Fashion brands, music platforms, Gen Z brands, nostalgia marketing, entertainment, youth-focused","B2B enterprise, healthcare, finance, conservative industries, elderly users",✓ Full,◐ Partial,⚠ Good,⚠ Check contrast,✓ Good,✓ High,"Tailwind 8/10, CSS-in-JS 9/10",Y2K 2000s,Medium
42: 41,Cyberpunk UI,General,"Neon, dark mode, terminal, HUD, sci-fi, glitch, dystopian, futuristic, matrix, tech noir","#00FF00 (Matrix Green), #FF00FF (Magenta), #00FFFF (Cyan), #0D0D0D (Dark)","Neon gradients, scanline overlays, glitch colors, terminal green accents","Neon glow (text-shadow), glitch animations (skew/offset), scanlines (::before overlay), terminal fonts","Gaming platforms, tech products, crypto apps, sci-fi applications, developer tools, entertainment","Corporate enterprise, healthcare, family apps, conservative brands, elderly users",✗ No,✓ Only,⚠ Moderate,⚠ Limited (dark+neon),◐ Medium,◐ Medium,"Tailwind 8/10, Custom CSS 10/10",2020s Cyberpunk,Medium
43: 42,Organic Biophilic,General,"Nature, organic shapes, green, sustainable, rounded, flowing, wellness, earthy, natural textures","#228B22 (Forest Green), #8B4513 (Earth Brown), #87CEEB (Sky Blue), #F5F5DC (Beige)","Natural gradients, earth tones, sky blues, organic textures, wood/stone colors","Rounded corners (16-24px), organic curves (border-radius variations), natural shadows, flowing SVG shapes","Wellness apps, sustainability brands, eco products, health apps, meditation, organic food brands","Tech-focused products, gaming, industrial, urban brands",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AA,✓ High,✓ High,"Tailwind 10/10, CSS 10/10",2020s Sustainable,Low
44: 43,AI-Native UI,General,"Chatbot, conversational, voice, assistant, agentic, ambient, minimal chrome, streaming text, AI interactions","Neutral + single accent, #6366F1 (AI Purple), #10B981 (Success), #F5F5F5 (Background)","Status indicators, streaming highlights, context card colors, subtle accent variations","Typing indicators (3-dot pulse), streaming text animations, pulse animations, context cards, smooth reveals","AI products, chatbots, voice assistants, copilots, AI-powered tools, conversational interfaces","Traditional forms, data-heavy dashboards, print-first content",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AA,✓ High,✓ High,"Tailwind 10/10, React 10/10",2020s AI-Era,Low
45: 44,Memphis Design,General,"80s, geometric, playful, postmodern, shapes, patterns, squiggles, triangles, neon, abstract, bold","#FF71CE (Hot Pink), #FFCE5C (Yellow), #86CCCA (Teal), #6A7BB4 (Blue Purple)","Complementary geometric colors, pattern fills, contrasting accent shapes","transform: rotate(), clip-path: polygon(), mix-blend-mode, repeating patterns, bold shapes","Creative agencies, music sites, youth brands, event promotion, artistic portfolios, entertainment","Corporate finance, healthcare, legal, elderly users, conservative brands",✓ Full,✓ Full,⚡ Excellent,⚠ Check contrast,✓ Good,◐ Medium,"Tailwind 9/10, CSS 10/10",1980s Postmodern,Medium
46: 45,Vaporwave,General,"Synthwave, retro-futuristic, 80s-90s, neon, glitch, nostalgic, sunset gradient, dreamy, aesthetic","#FF71CE (Pink), #01CDFE (Cyan), #05FFA1 (Mint), #B967FF (Purple)","Sunset gradients, glitch overlays, VHS effects, neon accents, pastel variations","text-shadow glow, linear-gradient, filter: hue-rotate(), glitch animations, retro scan lines","Music platforms, gaming, creative portfolios, tech startups, entertainment, artistic projects","Business apps, e-commerce, education, healthcare, enterprise software",✓ Full,✓ Dark focused,⚠ Moderate,⚠ Poor (motion),◐ Medium,◐ Medium,"Tailwind 8/10, CSS-in-JS 9/10",1980s-90s Retro,Medium
47: 46,Dimensional Layering,General,"Depth, overlapping, z-index, layers, 3D, shadows, elevation, floating, cards, spatial hierarchy","Neutral base (#FFFFFF, #F5F5F5, #E0E0E0) + brand accent for elevated elements","Shadow variations (sm/md/lg/xl), elevation colors, highlight colors for top layers","z-index stacking, box-shadow elevation (4 levels), transform: translateZ(), backdrop-filter, parallax","Dashboards, card layouts, modals, navigation, product showcases, SaaS interfaces","Print-style layouts, simple blogs, low-end devices, flat design requirements",✓ Full,✓ Full,⚠ Good,⚠ Moderate (SR issues),✓ Good,✓ High,"Tailwind 10/10, MUI 10/10, Chakra 10/10",2020s Modern,Medium
48: 47,Exaggerated Minimalism,General,"Bold minimalism, oversized typography, high contrast, negative space, loud minimal, statement design","#000000 (Black), #FFFFFF (White), single vibrant accent only","Minimal - single accent color, no secondary colors, extreme restraint","font-size: clamp(3rem 10vw 12rem), font-weight: 900, letter-spacing: -0.05em, massive whitespace","Fashion, architecture, portfolios, agency landing pages, luxury brands, editorial","E-commerce catalogs, dashboards, forms, data-heavy, elderly users, complex apps",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AA,✓ High,✓ High,"Tailwind 10/10, Typography.js 10/10",2020s Modern,Low
49: 48,Kinetic Typography,General,"Motion text, animated type, moving letters, dynamic, typing effect, morphing, scroll-triggered text","Flexible - high contrast recommended, bold colors for emphasis, animation-friendly palette","Accent colors for emphasis, transition colors, gradient text fills","@keyframes text animation, typing effect, background-clip: text, GSAP ScrollTrigger, split text","Hero sections, marketing sites, video platforms, storytelling, creative portfolios, landing pages","Long-form content, accessibility-critical, data interfaces, forms, elderly users",✓ Full,✓ Full,⚠ Moderate,❌ Poor (motion),✓ Good,✓ Very High,"GSAP 10/10, Framer Motion 10/10",2020s Modern,High
50: 49,Parallax Storytelling,General,"Scroll-driven, narrative, layered scrolling, immersive, progressive disclosure, cinematic, scroll-triggered","Story-dependent, often gradients and natural colors, section-specific palettes","Section transition colors, depth layer colors, narrative mood colors","transform: translateY(scroll), position: fixed/sticky, perspective: 1px, scroll-triggered animations","Brand storytelling, product launches, case studies, portfolios, annual reports, marketing campaigns","E-commerce, dashboards, mobile-first, SEO-critical, accessibility-required",✓ Full,✓ Full,❌ Poor,❌ Poor (motion),✗ Low,✓ High,"GSAP ScrollTrigger 10/10, Locomotive Scroll 10/10",2020s Modern,High
51: 50,Swiss Modernism 2.0,General,"Grid system, Helvetica, modular, asymmetric, international style, rational, clean, mathematical spacing","#000000, #FFFFFF, #F5F5F5, single vibrant accent only","Minimal secondary, accent for emphasis only, no gradients","display: grid, grid-template-columns: repeat(12 1fr), gap: 1rem, mathematical ratios, clear hierarchy","Corporate sites, architecture, editorial, SaaS, museums, professional services, documentation","Playful brands, children's sites, entertainment, gaming, emotional storytelling",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,✓ High,✓ High,"Tailwind 10/10, Bootstrap 9/10, Foundation 10/10",1950s Swiss + 2020s,Low
52: 51,HUD / Sci-Fi FUI,General,"Futuristic, technical, wireframe, neon, data, transparency, iron man, sci-fi, interface","Neon Cyan #00FFFF, Holographic Blue #0080FF, Alert Red #FF0000","Transparent Black, Grid Lines #333333","Glow effects, scanning animations, ticker text, blinking markers, fine line drawing","Sci-fi games, space tech, cybersecurity, movie props, immersive dashboards","Standard corporate, reading heavy content, accessible public services",✓ Low,✓ Full,⚠ Moderate (renders),⚠ Poor (thin lines),◐ Medium,✗ Low,"React 9/10, Canvas 10/10",2010s Sci-Fi,High
53: 52,Pixel Art,General,"Retro, 8-bit, 16-bit, gaming, blocky, nostalgic, pixelated, arcade","Primary colors (NES Palette), brights, limited palette","Black outlines, shading via dithering or block colors","Frame-by-frame sprite animation, blinking cursor, instant transitions, marquee text","Indie games, retro tools, creative portfolios, nostalgia marketing, Web3/NFT","Professional corporate, modern SaaS, high-res photography sites",✓ Full,✓ Full,⚡ Excellent,✓ Good (if contrast ok),✓ High,◐ Medium,"CSS (box-shadow) 8/10, Canvas 10/10",1980s Arcade,Medium
54: 53,Bento Grids,General,"Apple-style, modular, cards, organized, clean, hierarchy, grid, rounded, soft","Off-white #F5F5F7, Clean White #FFFFFF, Text #1D1D1F","Subtle accents, soft shadows, blurred backdrops","Hover scale (1.02), soft shadow expansion, smooth layout shifts, content reveal","Product features, dashboards, personal sites, marketing summaries, galleries","Long-form reading, data tables, complex forms",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AA,✓ High,✓ High,"CSS Grid 10/10, Tailwind 10/10",2020s Apple/Linear,Low
55: 54,Neubrutalism,General,"Bold, ugly-cute, raw, high contrast, flat, hard shadows, distinct, playful, loud","Pop Yellow #FFDE59, Bright Red #FF5757, Black #000000","Lavender #CBA6F7, Mint #76E0C2","Hard hover shifts (4px), marquee scrolling, jitter animations, bold borders","Design tools, creative agencies, Gen Z brands, personal blogs, gumroad-style","Banking, legal, healthcare, serious enterprise, elderly users",✓ Full,✓ Full,⚡ Excellent,✓ WCAG AAA,✓ High,✓ High,"Tailwind 10/10, Plain CSS 10/10",2020s Modern Retro,Low
56: 55,Spatial UI (VisionOS),General,"Glass, depth, immersion, spatial, translucent, gaze, gesture, apple, vision-pro","Frosted Glass #FFFFFF (15-30% opacity), System White","Vibrant system colors for active states, deep shadows for depth","Parallax depth, dynamic lighting response, gaze-hover effects, smooth scale on focus","Spatial computing apps, VR/AR interfaces, immersive media, futuristic dashboards","Text-heavy documents, high-contrast requirements, non-3D capable devices",✓ Full,✓ Full,⚠ Moderate (blur cost),⚠ Contrast risks,✓ High (if adapted),✓ High,"SwiftUI, React (Three.js/Fiber)",2024 Spatial Era,High
57: 56,E-Ink / Paper,General,"Paper-like, matte, high contrast, texture, reading, calm, slow tech, monochrome","Off-White #FDFBF7, Paper White #F5F5F5, Ink Black #1A1A1A","Pencil Grey #4A4A4A, Highlighter Yellow #FFFF00 (accent)","No motion blur, distinct page turns, grain/noise texture, sharp transitions (no fade)","Reading apps, digital newspapers, minimal journals, distraction-free writing, slow-living brands","Gaming, video platforms, high-energy marketing, dark mode dependent apps",✓ Full,✗ Low (inverted only),⚡ Excellent,✓ WCAG AAA,✓ High,✓ Medium,"Tailwind 10/10, CSS 10/10",2020s Digital Well-being,Low
58: 57,Gen Z Chaos / Maximalism,General,"Chaos, clutter, stickers, raw, collage, mixed media, loud, internet culture, ironic","Clashing Brights: #FF00FF, #00FF00, #FFFF00, #0000FF","Gradients, rainbow, glitch, noise, heavily saturated mix","Marquee scrolls, jitter, sticker layering, GIF overload, random placement, drag-and-drop","Gen Z lifestyle brands, music artists, creative portfolios, viral marketing, fashion","Corporate, government, healthcare, banking, serious tools",✓ Full,✓ Full,⚠ Poor (heavy assets),❌ Poor,◐ Medium,✓ High (Viral),CSS-in-JS 8/10,2023+ Internet Core,High
59: 58,Biomimetic / Organic 2.0,General,"Nature-inspired, cellular, fluid, breathing, generative, algorithms, life-like","Cellular Pink #FF9999, Chlorophyll Green #00FF41, Bioluminescent Blue","Deep Ocean #001E3C, Coral #FF7F50, Organic gradients","Breathing animations, fluid morphing, generative growth, physics-based movement","Sustainability tech, biotech, advanced health, meditation, generative art platforms","Standard SaaS, data grids, strict corporate, accounting",✓ Full,✓ Full,⚠ Moderate,✓ Good,✓ Good,✓ High,"Canvas 10/10, WebGL 10/10",2024+ Generative,High
````

## File: ui-ux/guides/ui-ux-pro-max/data/typography.csv
````
 1: STT,Font Pairing Name,Category,Heading Font,Body Font,Mood/Style Keywords,Best For,Google Fonts URL,CSS Import,Tailwind Config,Notes
 2: 1,Classic Elegant,"Serif + Sans",Playfair Display,Inter,"elegant, luxury, sophisticated, timeless, premium, editorial","Luxury brands, fashion, spa, beauty, editorial, magazines, high-end e-commerce","https://fonts.google.com/share?selection.family=Inter:wght@300;400;500;600;700|Playfair+Display:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');","fontFamily: { serif: ['Playfair Display', 'serif'], sans: ['Inter', 'sans-serif'] }","High contrast between elegant heading and clean body. Perfect for luxury/premium."
 3: 2,Modern Professional,"Sans + Sans",Poppins,Open Sans,"modern, professional, clean, corporate, friendly, approachable","SaaS, corporate sites, business apps, startups, professional services","https://fonts.google.com/share?selection.family=Open+Sans:wght@300;400;500;600;700|Poppins:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700&display=swap');","fontFamily: { heading: ['Poppins', 'sans-serif'], body: ['Open Sans', 'sans-serif'] }","Geometric Poppins for headings, humanist Open Sans for readability."
 4: 3,Tech Startup,"Sans + Sans",Space Grotesk,DM Sans,"tech, startup, modern, innovative, bold, futuristic","Tech companies, startups, SaaS, developer tools, AI products","https://fonts.google.com/share?selection.family=DM+Sans:wght@400;500;700|Space+Grotesk:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');","fontFamily: { heading: ['Space Grotesk', 'sans-serif'], body: ['DM Sans', 'sans-serif'] }","Space Grotesk has unique character, DM Sans is highly readable."
 5: 4,Editorial Classic,"Serif + Serif",Cormorant Garamond,Libre Baskerville,"editorial, classic, literary, traditional, refined, bookish","Publishing, blogs, news sites, literary magazines, book covers","https://fonts.google.com/share?selection.family=Cormorant+Garamond:wght@400;500;600;700|Libre+Baskerville:wght@400;700","@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Libre+Baskerville:wght@400;700&display=swap');","fontFamily: { heading: ['Cormorant Garamond', 'serif'], body: ['Libre Baskerville', 'serif'] }","All-serif pairing for traditional editorial feel."
 6: 5,Minimal Swiss,"Sans + Sans",Inter,Inter,"minimal, clean, swiss, functional, neutral, professional","Dashboards, admin panels, documentation, enterprise apps, design systems","https://fonts.google.com/share?selection.family=Inter:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');","fontFamily: { sans: ['Inter', 'sans-serif'] }","Single font family with weight variations. Ultimate simplicity."
 7: 6,Playful Creative,"Display + Sans",Fredoka,Nunito,"playful, friendly, fun, creative, warm, approachable","Children's apps, educational, gaming, creative tools, entertainment","https://fonts.google.com/share?selection.family=Fredoka:wght@400;500;600;700|Nunito:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Nunito:wght@300;400;500;600;700&display=swap');","fontFamily: { heading: ['Fredoka', 'sans-serif'], body: ['Nunito', 'sans-serif'] }","Rounded, friendly fonts perfect for playful UIs."
 8: 7,Bold Statement,"Display + Sans",Bebas Neue,Source Sans 3,"bold, impactful, strong, dramatic, modern, headlines","Marketing sites, portfolios, agencies, event pages, sports","https://fonts.google.com/share?selection.family=Bebas+Neue|Source+Sans+3:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Source+Sans+3:wght@300;400;500;600;700&display=swap');","fontFamily: { display: ['Bebas Neue', 'sans-serif'], body: ['Source Sans 3', 'sans-serif'] }","Bebas Neue for large headlines only. All-caps display font."
 9: 8,Wellness Calm,"Serif + Sans",Lora,Raleway,"calm, wellness, health, relaxing, natural, organic","Health apps, wellness, spa, meditation, yoga, organic brands","https://fonts.google.com/share?selection.family=Lora:wght@400;500;600;700|Raleway:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Lora:wght@400;500;600;700&family=Raleway:wght@300;400;500;600;700&display=swap');","fontFamily: { serif: ['Lora', 'serif'], sans: ['Raleway', 'sans-serif'] }","Lora's organic curves with Raleway's elegant simplicity."
10: 9,Developer Mono,"Mono + Sans",JetBrains Mono,IBM Plex Sans,"code, developer, technical, precise, functional, hacker","Developer tools, documentation, code editors, tech blogs, CLI apps","https://fonts.google.com/share?selection.family=IBM+Plex+Sans:wght@300;400;500;600;700|JetBrains+Mono:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap');","fontFamily: { mono: ['JetBrains Mono', 'monospace'], sans: ['IBM Plex Sans', 'sans-serif'] }","JetBrains for code, IBM Plex for UI. Developer-focused."
11: 10,Retro Vintage,"Display + Serif",Abril Fatface,Merriweather,"retro, vintage, nostalgic, dramatic, decorative, bold","Vintage brands, breweries, restaurants, creative portfolios, posters","https://fonts.google.com/share?selection.family=Abril+Fatface|Merriweather:wght@300;400;700","@import url('https://fonts.googleapis.com/css2?family=Abril+Fatface&family=Merriweather:wght@300;400;700&display=swap');","fontFamily: { display: ['Abril Fatface', 'serif'], body: ['Merriweather', 'serif'] }","Abril Fatface for hero headlines only. High-impact vintage feel."
12: 11,Geometric Modern,"Sans + Sans",Outfit,Work Sans,"geometric, modern, clean, balanced, contemporary, versatile","General purpose, portfolios, agencies, modern brands, landing pages","https://fonts.google.com/share?selection.family=Outfit:wght@300;400;500;600;700|Work+Sans:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Work+Sans:wght@300;400;500;600;700&display=swap');","fontFamily: { heading: ['Outfit', 'sans-serif'], body: ['Work Sans', 'sans-serif'] }","Both geometric but Outfit more distinctive for headings."
13: 12,Luxury Serif,"Serif + Sans",Cormorant,Montserrat,"luxury, high-end, fashion, elegant, refined, premium","Fashion brands, luxury e-commerce, jewelry, high-end services","https://fonts.google.com/share?selection.family=Cormorant:wght@400;500;600;700|Montserrat:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Cormorant:wght@400;500;600;700&family=Montserrat:wght@300;400;500;600;700&display=swap');","fontFamily: { serif: ['Cormorant', 'serif'], sans: ['Montserrat', 'sans-serif'] }","Cormorant's elegance with Montserrat's geometric precision."
14: 13,Friendly SaaS,"Sans + Sans",Plus Jakarta Sans,Plus Jakarta Sans,"friendly, modern, saas, clean, approachable, professional","SaaS products, web apps, dashboards, B2B, productivity tools","https://fonts.google.com/share?selection.family=Plus+Jakarta+Sans:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');","fontFamily: { sans: ['Plus Jakarta Sans', 'sans-serif'] }","Single versatile font. Modern alternative to Inter."
15: 14,News Editorial,"Serif + Sans",Newsreader,Roboto,"news, editorial, journalism, trustworthy, readable, informative","News sites, blogs, magazines, journalism, content-heavy sites","https://fonts.google.com/share?selection.family=Newsreader:wght@400;500;600;700|Roboto:wght@300;400;500;700","@import url('https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600;700&family=Roboto:wght@300;400;500;700&display=swap');","fontFamily: { serif: ['Newsreader', 'serif'], sans: ['Roboto', 'sans-serif'] }","Newsreader designed for long-form reading. Roboto for UI."
16: 15,Handwritten Charm,"Script + Sans",Caveat,Quicksand,"handwritten, personal, friendly, casual, warm, charming","Personal blogs, invitations, creative portfolios, lifestyle brands","https://fonts.google.com/share?selection.family=Caveat:wght@400;500;600;700|Quicksand:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Caveat:wght@400;500;600;700&family=Quicksand:wght@300;400;500;600;700&display=swap');","fontFamily: { script: ['Caveat', 'cursive'], sans: ['Quicksand', 'sans-serif'] }","Use Caveat sparingly for accents. Quicksand for body."
17: 16,Corporate Trust,"Sans + Sans",Lexend,Source Sans 3,"corporate, trustworthy, accessible, readable, professional, clean","Enterprise, government, healthcare, finance, accessibility-focused","https://fonts.google.com/share?selection.family=Lexend:wght@300;400;500;600;700|Source+Sans+3:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Lexend:wght@300;400;500;600;700&family=Source+Sans+3:wght@300;400;500;600;700&display=swap');","fontFamily: { heading: ['Lexend', 'sans-serif'], body: ['Source Sans 3', 'sans-serif'] }","Lexend designed for readability. Excellent accessibility."
18: 17,Brutalist Raw,"Mono + Mono",Space Mono,Space Mono,"brutalist, raw, technical, monospace, minimal, stark","Brutalist designs, developer portfolios, experimental, tech art","https://fonts.google.com/share?selection.family=Space+Mono:wght@400;700","@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&display=swap');","fontFamily: { mono: ['Space Mono', 'monospace'] }","All-mono for raw brutalist aesthetic. Limited weights."
19: 18,Fashion Forward,"Sans + Sans",Syne,Manrope,"fashion, avant-garde, creative, bold, artistic, edgy","Fashion brands, creative agencies, art galleries, design studios","https://fonts.google.com/share?selection.family=Manrope:wght@300;400;500;600;700|Syne:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700&family=Syne:wght@400;500;600;700&display=swap');","fontFamily: { heading: ['Syne', 'sans-serif'], body: ['Manrope', 'sans-serif'] }","Syne's unique character for headlines. Manrope for readability."
20: 19,Soft Rounded,"Sans + Sans",Varela Round,Nunito Sans,"soft, rounded, friendly, approachable, warm, gentle","Children's products, pet apps, friendly brands, wellness, soft UI","https://fonts.google.com/share?selection.family=Nunito+Sans:wght@300;400;500;600;700|Varela+Round","@import url('https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@300;400;500;600;700&family=Varela+Round&display=swap');","fontFamily: { heading: ['Varela Round', 'sans-serif'], body: ['Nunito Sans', 'sans-serif'] }","Both rounded and friendly. Perfect for soft UI designs."
21: 20,Premium Sans,"Sans + Sans",Satoshi,General Sans,"premium, modern, clean, sophisticated, versatile, balanced","Premium brands, modern agencies, SaaS, portfolios, startups","https://fonts.google.com/share?selection.family=DM+Sans:wght@400;500;700","@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap');","fontFamily: { sans: ['DM Sans', 'sans-serif'] }","Note: Satoshi/General Sans on Fontshare. DM Sans as Google alternative."
22: 21,Vietnamese Friendly,"Sans + Sans",Be Vietnam Pro,Noto Sans,"vietnamese, international, readable, clean, multilingual, accessible","Vietnamese sites, multilingual apps, international products","https://fonts.google.com/share?selection.family=Be+Vietnam+Pro:wght@300;400;500;600;700|Noto+Sans:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@300;400;500;600;700&family=Noto+Sans:wght@300;400;500;600;700&display=swap');","fontFamily: { sans: ['Be Vietnam Pro', 'Noto Sans', 'sans-serif'] }","Be Vietnam Pro excellent Vietnamese support. Noto as fallback."
23: 22,Japanese Elegant,"Serif + Sans",Noto Serif JP,Noto Sans JP,"japanese, elegant, traditional, modern, multilingual, readable","Japanese sites, Japanese restaurants, cultural sites, anime/manga","https://fonts.google.com/share?selection.family=Noto+Sans+JP:wght@300;400;500;700|Noto+Serif+JP:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500;700&family=Noto+Serif+JP:wght@400;500;600;700&display=swap');","fontFamily: { serif: ['Noto Serif JP', 'serif'], sans: ['Noto Sans JP', 'sans-serif'] }","Noto fonts excellent Japanese support. Traditional + modern feel."
24: 23,Korean Modern,"Sans + Sans",Noto Sans KR,Noto Sans KR,"korean, modern, clean, professional, multilingual, readable","Korean sites, K-beauty, K-pop, Korean businesses, multilingual","https://fonts.google.com/share?selection.family=Noto+Sans+KR:wght@300;400;500;700","@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700&display=swap');","fontFamily: { sans: ['Noto Sans KR', 'sans-serif'] }","Clean Korean typography. Single font with weight variations."
25: 24,Chinese Traditional,"Serif + Sans",Noto Serif TC,Noto Sans TC,"chinese, traditional, elegant, cultural, multilingual, readable","Traditional Chinese sites, cultural content, Taiwan/Hong Kong markets","https://fonts.google.com/share?selection.family=Noto+Sans+TC:wght@300;400;500;700|Noto+Serif+TC:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@300;400;500;700&family=Noto+Serif+TC:wght@400;500;600;700&display=swap');","fontFamily: { serif: ['Noto Serif TC', 'serif'], sans: ['Noto Sans TC', 'sans-serif'] }","Traditional Chinese character support. Elegant pairing."
26: 25,Chinese Simplified,"Sans + Sans",Noto Sans SC,Noto Sans SC,"chinese, simplified, modern, professional, multilingual, readable","Simplified Chinese sites, mainland China market, business apps","https://fonts.google.com/share?selection.family=Noto+Sans+SC:wght@300;400;500;700","@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700&display=swap');","fontFamily: { sans: ['Noto Sans SC', 'sans-serif'] }","Simplified Chinese support. Clean modern look."
27: 26,Arabic Elegant,"Serif + Sans",Noto Naskh Arabic,Noto Sans Arabic,"arabic, elegant, traditional, cultural, RTL, readable","Arabic sites, Middle East market, Islamic content, bilingual sites","https://fonts.google.com/share?selection.family=Noto+Naskh+Arabic:wght@400;500;600;700|Noto+Sans+Arabic:wght@300;400;500;700","@import url('https://fonts.googleapis.com/css2?family=Noto+Naskh+Arabic:wght@400;500;600;700&family=Noto+Sans+Arabic:wght@300;400;500;700&display=swap');","fontFamily: { serif: ['Noto Naskh Arabic', 'serif'], sans: ['Noto Sans Arabic', 'sans-serif'] }","RTL support. Naskh for traditional, Sans for modern Arabic."
28: 27,Thai Modern,"Sans + Sans",Noto Sans Thai,Noto Sans Thai,"thai, modern, readable, clean, multilingual, accessible","Thai sites, Southeast Asia, tourism, Thai restaurants","https://fonts.google.com/share?selection.family=Noto+Sans+Thai:wght@300;400;500;700","@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Thai:wght@300;400;500;700&display=swap');","fontFamily: { sans: ['Noto Sans Thai', 'sans-serif'] }","Clean Thai typography. Excellent readability."
29: 28,Hebrew Modern,"Sans + Sans",Noto Sans Hebrew,Noto Sans Hebrew,"hebrew, modern, RTL, clean, professional, readable","Hebrew sites, Israeli market, Jewish content, bilingual sites","https://fonts.google.com/share?selection.family=Noto+Sans+Hebrew:wght@300;400;500;700","@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Hebrew:wght@300;400;500;700&display=swap');","fontFamily: { sans: ['Noto Sans Hebrew', 'sans-serif'] }","RTL support. Clean modern Hebrew typography."
30: 29,Legal Professional,"Serif + Sans",EB Garamond,Lato,"legal, professional, traditional, trustworthy, formal, authoritative","Law firms, legal services, contracts, formal documents, government","https://fonts.google.com/share?selection.family=EB+Garamond:wght@400;500;600;700|Lato:wght@300;400;700","@import url('https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;500;600;700&family=Lato:wght@300;400;700&display=swap');","fontFamily: { serif: ['EB Garamond', 'serif'], sans: ['Lato', 'sans-serif'] }","EB Garamond for authority. Lato for clean body text."
31: 30,Medical Clean,"Sans + Sans",Figtree,Noto Sans,"medical, clean, accessible, professional, healthcare, trustworthy","Healthcare, medical clinics, pharma, health apps, accessibility","https://fonts.google.com/share?selection.family=Figtree:wght@300;400;500;600;700|Noto+Sans:wght@300;400;500;700","@import url('https://fonts.googleapis.com/css2?family=Figtree:wght@300;400;500;600;700&family=Noto+Sans:wght@300;400;500;700&display=swap');","fontFamily: { heading: ['Figtree', 'sans-serif'], body: ['Noto Sans', 'sans-serif'] }","Clean, accessible fonts for medical contexts."
32: 31,Financial Trust,"Sans + Sans",IBM Plex Sans,IBM Plex Sans,"financial, trustworthy, professional, corporate, banking, serious","Banks, finance, insurance, investment, fintech, enterprise","https://fonts.google.com/share?selection.family=IBM+Plex+Sans:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&display=swap');","fontFamily: { sans: ['IBM Plex Sans', 'sans-serif'] }","IBM Plex conveys trust and professionalism. Excellent for data."
33: 32,Real Estate Luxury,"Serif + Sans",Cinzel,Josefin Sans,"real estate, luxury, elegant, sophisticated, property, premium","Real estate, luxury properties, architecture, interior design","https://fonts.google.com/share?selection.family=Cinzel:wght@400;500;600;700|Josefin+Sans:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700&family=Josefin+Sans:wght@300;400;500;600;700&display=swap');","fontFamily: { serif: ['Cinzel', 'serif'], sans: ['Josefin Sans', 'sans-serif'] }","Cinzel's elegance for headlines. Josefin for modern body."
34: 33,Restaurant Menu,"Serif + Sans",Playfair Display SC,Karla,"restaurant, menu, culinary, elegant, foodie, hospitality","Restaurants, cafes, food blogs, culinary, hospitality","https://fonts.google.com/share?selection.family=Karla:wght@300;400;500;600;700|Playfair+Display+SC:wght@400;700","@import url('https://fonts.googleapis.com/css2?family=Karla:wght@300;400;500;600;700&family=Playfair+Display+SC:wght@400;700&display=swap');","fontFamily: { display: ['Playfair Display SC', 'serif'], sans: ['Karla', 'sans-serif'] }","Small caps Playfair for menu headers. Karla for descriptions."
35: 34,Art Deco,"Display + Sans",Poiret One,Didact Gothic,"art deco, vintage, 1920s, elegant, decorative, gatsby","Vintage events, art deco themes, luxury hotels, classic cocktails","https://fonts.google.com/share?selection.family=Didact+Gothic|Poiret+One","@import url('https://fonts.googleapis.com/css2?family=Didact+Gothic&family=Poiret+One&display=swap');","fontFamily: { display: ['Poiret One', 'sans-serif'], sans: ['Didact Gothic', 'sans-serif'] }","Poiret One for art deco headlines only. Didact for body."
36: 35,Magazine Style,"Serif + Sans",Libre Bodoni,Public Sans,"magazine, editorial, publishing, refined, journalism, print","Magazines, online publications, editorial content, journalism","https://fonts.google.com/share?selection.family=Libre+Bodoni:wght@400;500;600;700|Public+Sans:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Libre+Bodoni:wght@400;500;600;700&family=Public+Sans:wght@300;400;500;600;700&display=swap');","fontFamily: { serif: ['Libre Bodoni', 'serif'], sans: ['Public Sans', 'sans-serif'] }","Bodoni's editorial elegance. Public Sans for clean UI."
37: 36,Crypto/Web3,"Sans + Sans",Orbitron,Exo 2,"crypto, web3, futuristic, tech, blockchain, digital","Crypto platforms, NFT, blockchain, web3, futuristic tech","https://fonts.google.com/share?selection.family=Exo+2:wght@300;400;500;600;700|Orbitron:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Exo+2:wght@300;400;500;600;700&family=Orbitron:wght@400;500;600;700&display=swap');","fontFamily: { display: ['Orbitron', 'sans-serif'], body: ['Exo 2', 'sans-serif'] }","Orbitron for futuristic headers. Exo 2 for readable body."
38: 37,Gaming Bold,"Display + Sans",Russo One,Chakra Petch,"gaming, bold, action, esports, competitive, energetic","Gaming, esports, action games, competitive sports, entertainment","https://fonts.google.com/share?selection.family=Chakra+Petch:wght@300;400;500;600;700|Russo+One","@import url('https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@300;400;500;600;700&family=Russo+One&display=swap');","fontFamily: { display: ['Russo One', 'sans-serif'], body: ['Chakra Petch', 'sans-serif'] }","Russo One for impact. Chakra Petch for techy body text."
39: 38,Indie/Craft,"Display + Sans",Amatic SC,Cabin,"indie, craft, handmade, artisan, organic, creative","Craft brands, indie products, artisan, handmade, organic products","https://fonts.google.com/share?selection.family=Amatic+SC:wght@400;700|Cabin:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Amatic+SC:wght@400;700&family=Cabin:wght@400;500;600;700&display=swap');","fontFamily: { display: ['Amatic SC', 'sans-serif'], sans: ['Cabin', 'sans-serif'] }","Amatic for handwritten feel. Cabin for readable body."
40: 39,Startup Bold,"Sans + Sans",Clash Display,Satoshi,"startup, bold, modern, innovative, confident, dynamic","Startups, pitch decks, product launches, bold brands","https://fonts.google.com/share?selection.family=Outfit:wght@400;500;600;700|Rubik:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Rubik:wght@300;400;500;600;700&display=swap');","fontFamily: { heading: ['Outfit', 'sans-serif'], body: ['Rubik', 'sans-serif'] }","Note: Clash Display on Fontshare. Outfit as Google alternative."
41: 40,E-commerce Clean,"Sans + Sans",Rubik,Nunito Sans,"ecommerce, clean, shopping, product, retail, conversion","E-commerce, online stores, product pages, retail, shopping","https://fonts.google.com/share?selection.family=Nunito+Sans:wght@300;400;500;600;700|Rubik:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@300;400;500;600;700&family=Rubik:wght@300;400;500;600;700&display=swap');","fontFamily: { heading: ['Rubik', 'sans-serif'], body: ['Nunito Sans', 'sans-serif'] }","Clean readable fonts perfect for product descriptions."
42: 41,Academic/Research,"Serif + Sans",Crimson Pro,Atkinson Hyperlegible,"academic, research, scholarly, accessible, readable, educational","Universities, research papers, academic journals, educational","https://fonts.google.com/share?selection.family=Atkinson+Hyperlegible:wght@400;700|Crimson+Pro:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Crimson+Pro:wght@400;500;600;700&display=swap');","fontFamily: { serif: ['Crimson Pro', 'serif'], sans: ['Atkinson Hyperlegible', 'sans-serif'] }","Crimson for scholarly headlines. Atkinson for accessibility."
43: 42,Dashboard Data,"Mono + Sans",Fira Code,Fira Sans,"dashboard, data, analytics, code, technical, precise","Dashboards, analytics, data visualization, admin panels","https://fonts.google.com/share?selection.family=Fira+Code:wght@400;500;600;700|Fira+Sans:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600;700&family=Fira+Sans:wght@300;400;500;600;700&display=swap');","fontFamily: { mono: ['Fira Code', 'monospace'], sans: ['Fira Sans', 'sans-serif'] }","Fira family cohesion. Code for data, Sans for labels."
44: 43,Music/Entertainment,"Display + Sans",Righteous,Poppins,"music, entertainment, fun, energetic, bold, performance","Music platforms, entertainment, events, festivals, performers","https://fonts.google.com/share?selection.family=Poppins:wght@300;400;500;600;700|Righteous","@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&family=Righteous&display=swap');","fontFamily: { display: ['Righteous', 'sans-serif'], sans: ['Poppins', 'sans-serif'] }","Righteous for bold entertainment headers. Poppins for body."
45: 44,Minimalist Portfolio,"Sans + Sans",Archivo,Space Grotesk,"minimal, portfolio, designer, creative, clean, artistic","Design portfolios, creative professionals, minimalist brands","https://fonts.google.com/share?selection.family=Archivo:wght@300;400;500;600;700|Space+Grotesk:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@300;400;500;600;700&family=Space+Grotesk:wght@300;400;500;600;700&display=swap');","fontFamily: { heading: ['Space Grotesk', 'sans-serif'], body: ['Archivo', 'sans-serif'] }","Space Grotesk for distinctive headers. Archivo for clean body."
46: 45,Kids/Education,"Display + Sans",Baloo 2,Comic Neue,"kids, education, playful, friendly, colorful, learning","Children's apps, educational games, kid-friendly content","https://fonts.google.com/share?selection.family=Baloo+2:wght@400;500;600;700|Comic+Neue:wght@300;400;700","@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@400;500;600;700&family=Comic+Neue:wght@300;400;700&display=swap');","fontFamily: { display: ['Baloo 2', 'sans-serif'], sans: ['Comic Neue', 'sans-serif'] }","Fun, playful fonts for children. Comic Neue is readable comic style."
47: 46,Wedding/Romance,"Script + Serif",Great Vibes,Cormorant Infant,"wedding, romance, elegant, script, invitation, feminine","Wedding sites, invitations, romantic brands, bridal","https://fonts.google.com/share?selection.family=Cormorant+Infant:wght@300;400;500;600;700|Great+Vibes","@import url('https://fonts.googleapis.com/css2?family=Cormorant+Infant:wght@300;400;500;600;700&family=Great+Vibes&display=swap');","fontFamily: { script: ['Great Vibes', 'cursive'], serif: ['Cormorant Infant', 'serif'] }","Great Vibes for elegant accents. Cormorant for readable text."
48: 47,Science/Tech,"Sans + Sans",Exo,Roboto Mono,"science, technology, research, data, futuristic, precise","Science, research, tech documentation, data-heavy sites","https://fonts.google.com/share?selection.family=Exo:wght@300;400;500;600;700|Roboto+Mono:wght@300;400;500;700","@import url('https://fonts.googleapis.com/css2?family=Exo:wght@300;400;500;600;700&family=Roboto+Mono:wght@300;400;500;700&display=swap');","fontFamily: { sans: ['Exo', 'sans-serif'], mono: ['Roboto Mono', 'monospace'] }","Exo for modern tech feel. Roboto Mono for code/data."
49: 48,Accessibility First,"Sans + Sans",Atkinson Hyperlegible,Atkinson Hyperlegible,"accessible, readable, inclusive, WCAG, dyslexia-friendly, clear","Accessibility-critical sites, government, healthcare, inclusive design","https://fonts.google.com/share?selection.family=Atkinson+Hyperlegible:wght@400;700","@import url('https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap');","fontFamily: { sans: ['Atkinson Hyperlegible', 'sans-serif'] }","Designed for maximum legibility. Excellent for accessibility."
50: 49,Sports/Fitness,"Sans + Sans",Barlow Condensed,Barlow,"sports, fitness, athletic, energetic, condensed, action","Sports, fitness, gyms, athletic brands, competition","https://fonts.google.com/share?selection.family=Barlow+Condensed:wght@400;500;600;700|Barlow:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@400;500;600;700&family=Barlow:wght@300;400;500;600;700&display=swap');","fontFamily: { display: ['Barlow Condensed', 'sans-serif'], body: ['Barlow', 'sans-serif'] }","Condensed for impact headlines. Regular Barlow for body."
51: 50,Luxury Minimalist,"Serif + Sans",Bodoni Moda,Jost,"luxury, minimalist, high-end, sophisticated, refined, premium","Luxury minimalist brands, high-end fashion, premium products","https://fonts.google.com/share?selection.family=Bodoni+Moda:wght@400;500;600;700|Jost:wght@300;400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@400;500;600;700&family=Jost:wght@300;400;500;600;700&display=swap');","fontFamily: { serif: ['Bodoni Moda', 'serif'], sans: ['Jost', 'sans-serif'] }","Bodoni's high contrast elegance. Jost for geometric body."
52: 51,Tech/HUD Mono,"Mono + Mono",Share Tech Mono,Fira Code,"tech, futuristic, hud, sci-fi, data, monospaced, precise","Sci-fi interfaces, developer tools, cybersecurity, dashboards","https://fonts.google.com/share?selection.family=Fira+Code:wght@300;400;500;600;700|Share+Tech+Mono","@import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@300;400;500;600;700&family=Share+Tech+Mono&display=swap');","fontFamily: { hud: ['Share Tech Mono', 'monospace'], code: ['Fira Code', 'monospace'] }","Share Tech Mono has that classic sci-fi look."
53: 52,Pixel Retro,"Display + Sans",Press Start 2P,VT323,"pixel, retro, gaming, 8-bit, nostalgic, arcade","Pixel art games, retro websites, creative portfolios","https://fonts.google.com/share?selection.family=Press+Start+2P|VT323","@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap');","fontFamily: { pixel: ['Press Start 2P', 'cursive'], terminal: ['VT323', 'monospace'] }","Press Start 2P is very wide/large. VT323 is better for body text."
54: 53,Neubrutalist Bold,"Display + Sans",Lexend Mega,Public Sans,"bold, neubrutalist, loud, strong, geometric, quirky","Neubrutalist designs, Gen Z brands, bold marketing","https://fonts.google.com/share?selection.family=Lexend+Mega:wght@100..900|Public+Sans:wght@100..900","@import url('https://fonts.googleapis.com/css2?family=Lexend+Mega:wght@100..900&family=Public+Sans:wght@100..900&display=swap');","fontFamily: { mega: ['Lexend Mega', 'sans-serif'], body: ['Public Sans', 'sans-serif'] }","Lexend Mega has distinct character and variable weight."
55: 54,Academic/Archival,"Serif + Serif",EB Garamond,Crimson Text,"academic, old-school, university, research, serious, traditional","University sites, archives, research papers, history","https://fonts.google.com/share?selection.family=Crimson+Text:wght@400;600;700|EB+Garamond:wght@400;500;600;700;800","@import url('https://fonts.googleapis.com/css2?family=Crimson+Text:wght@400;600;700&family=EB+Garamond:wght@400;500;600;700;800&display=swap');","fontFamily: { classic: ['EB Garamond', 'serif'], text: ['Crimson Text', 'serif'] }","Classic academic aesthetic. Very legible."
56: 55,Spatial Clear,"Sans + Sans",Inter,Inter,"spatial, legible, glass, system, clean, neutral","Spatial computing, AR/VR, glassmorphism interfaces","https://fonts.google.com/share?selection.family=Inter:wght@300;400;500;600","@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap');","fontFamily: { sans: ['Inter', 'sans-serif'] }","Optimized for readability on dynamic backgrounds."
57: 56,Kinetic Motion,"Display + Mono",Syncopate,Space Mono,"kinetic, motion, futuristic, speed, wide, tech","Music festivals, automotive, high-energy brands","https://fonts.google.com/share?selection.family=Space+Mono:wght@400;700|Syncopate:wght@400;700","@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syncopate:wght@400;700&display=swap');","fontFamily: { display: ['Syncopate', 'sans-serif'], mono: ['Space Mono', 'monospace'] }","Syncopate's wide stance works well with motion effects."
58: 57,Gen Z Brutal,"Display + Sans",Anton,Epilogue,"brutal, loud, shouty, meme, internet, bold","Gen Z marketing, streetwear, viral campaigns","https://fonts.google.com/share?selection.family=Anton|Epilogue:wght@400;500;600;700","@import url('https://fonts.googleapis.com/css2?family=Anton&family=Epilogue:wght@400;500;600;700&display=swap');","fontFamily: { display: ['Anton', 'sans-serif'], body: ['Epilogue', 'sans-serif'] }","Anton is impactful and condensed. Good for stickers/badges."
````

## File: ui-ux/guides/ui-ux-pro-max/data/ui-reasoning.csv
````
  1: No,UI_Category,Recommended_Pattern,Style_Priority,Color_Mood,Typography_Mood,Key_Effects,Decision_Rules,Anti_Patterns,Severity
  2: 1,SaaS (General),Hero + Features + CTA,Glassmorphism + Flat Design,Trust blue + Accent contrast,Professional + Hierarchy,Subtle hover (200-250ms) + Smooth transitions,"{""if_ux_focused"": ""prioritize-minimalism"", ""if_data_heavy"": ""add-glassmorphism""}",Excessive animation + Dark mode by default,HIGH
  3: 2,Micro SaaS,Minimal & Direct + Demo,Flat Design + Vibrant & Block,Vibrant primary + White space,Bold + Clean typography,Large CTA hover (300ms) + Scroll reveal,"{""if_quick_onboarding"": ""reduce-steps"", ""if_demo_available"": ""feature-interactive-demo""}",Complex onboarding flow + Cluttered layout,HIGH
  4: 3,E-commerce,Feature-Rich Showcase,Vibrant & Block-based,Brand primary + Success green,Engaging + Clear hierarchy,Card hover lift (200ms) + Scale effect,"{""if_luxury"": ""switch-to-liquid-glass"", ""if_conversion_focused"": ""add-urgency-colors""}",Flat design without depth + Text-heavy pages,HIGH
  5: 4,E-commerce Luxury,Feature-Rich Showcase,Liquid Glass + Glassmorphism,Premium colors + Minimal accent,Elegant + Refined typography,Chromatic aberration + Fluid animations (400-600ms),"{""if_checkout"": ""emphasize-trust"", ""if_hero_needed"": ""use-3d-hyperrealism""}",Vibrant & Block-based + Playful colors,HIGH
  6: 5,Healthcare App,Social Proof-Focused,Neumorphism + Accessible & Ethical,Calm blue + Health green,Readable + Large type (16px+),Soft box-shadow + Smooth press (150ms),"{""must_have"": ""wcag-aaa-compliance"", ""if_medication"": ""red-alert-colors""}",Bright neon colors + Motion-heavy animations + AI purple/pink gradients,HIGH
  7: 6,Fintech/Crypto,Conversion-Optimized,Glassmorphism + Dark Mode (OLED),Dark tech colors + Vibrant accents,Modern + Confident typography,Real-time chart animations + Alert pulse/glow,"{""must_have"": ""security-badges"", ""if_real_time"": ""add-streaming-data""}",Light backgrounds + No security indicators,HIGH
  8: 7,Education,Feature-Rich Showcase,Claymorphism + Micro-interactions,Playful colors + Clear hierarchy,Friendly + Engaging typography,Soft press (200ms) + Fluffy elements,"{""if_gamification"": ""add-progress-animation"", ""if_children"": ""increase-playfulness""}",Dark modes + Complex jargon,MEDIUM
  9: 8,Portfolio/Personal,Storytelling-Driven,Motion-Driven + Minimalism,Brand primary + Artistic,Expressive + Variable typography,Parallax (3-5 layers) + Scroll-triggered reveals,"{""if_creative_field"": ""add-brutalism"", ""if_minimal_portfolio"": ""reduce-motion""}",Corporate templates + Generic layouts,MEDIUM
 10: 9,Government/Public,Minimal & Direct,Accessible & Ethical + Minimalism,Professional blue + High contrast,Clear + Large typography,Clear focus rings (3-4px) + Skip links,"{""must_have"": ""wcag-aaa"", ""must_have"": ""keyboard-navigation""}",Ornate design + Low contrast + Motion effects + AI purple/pink gradients,HIGH
 11: 10,Fintech (Banking),Trust & Authority,Minimalism + Accessible & Ethical,Navy + Trust Blue + Gold,Professional + Trustworthy,Smooth state transitions + Number animations,"{""must_have"": ""security-first"", ""if_dashboard"": ""use-dark-mode""}",Playful design + Unclear fees + AI purple/pink gradients,HIGH
 12: 11,Social Media App,Feature-Rich Showcase,Vibrant & Block-based + Motion-Driven,Vibrant + Engagement colors,Modern + Bold typography,Large scroll animations + Icon animations,"{""if_engagement_metric"": ""add-motion"", ""if_content_focused"": ""minimize-chrome""}",Heavy skeuomorphism + Accessibility ignored,MEDIUM
 13: 12,Startup Landing,Hero-Centric + Trust,Motion-Driven + Vibrant & Block,Bold primaries + Accent contrast,Modern + Energetic typography,Scroll-triggered animations + Parallax,"{""if_pre_launch"": ""use-waitlist-pattern"", ""if_video_ready"": ""add-hero-video""}",Static design + No video + Poor mobile,HIGH
 14: 13,Gaming,Feature-Rich Showcase,3D & Hyperrealism + Retro-Futurism,Vibrant + Neon + Immersive,Bold + Impactful typography,WebGL 3D rendering + Glitch effects,"{""if_competitive"": ""add-real-time-stats"", ""if_casual"": ""increase-playfulness""}",Minimalist design + Static assets,HIGH
 15: 14,Creative Agency,Storytelling-Driven,Brutalism + Motion-Driven,Bold primaries + Artistic freedom,Bold + Expressive typography,CRT scanlines + Neon glow + Glitch effects,"{""must_have"": ""case-studies"", ""if_boutique"": ""increase-artistic-freedom""}",Corporate minimalism + Hidden portfolio,HIGH
 16: 15,Wellness/Mental Health,Social Proof-Focused,Neumorphism + Accessible & Ethical,Calm Pastels + Trust colors,Calming + Readable typography,Soft press + Breathing animations,"{""must_have"": ""privacy-first"", ""if_meditation"": ""add-breathing-animation""}",Bright neon + Motion overload,HIGH
 17: 16,Restaurant/Food,Hero-Centric + Conversion,Vibrant & Block-based + Motion-Driven,Warm colors (Orange Red Brown),Appetizing + Clear typography,Food image reveal + Menu hover effects,"{""must_have"": ""high_quality_images"", ""if_delivery"": ""emphasize-speed""}",Low-quality imagery + Outdated hours,HIGH
 18: 17,Real Estate,Hero-Centric + Feature-Rich,Glassmorphism + Minimalism,Trust Blue + Gold + White,Professional + Confident,3D property tour zoom + Map hover,"{""if_luxury"": ""add-3d-models"", ""must_have"": ""map-integration""}",Poor photos + No virtual tours,HIGH
 19: 18,Travel/Tourism,Storytelling-Driven + Hero,Aurora UI + Motion-Driven,Vibrant destination + Sky Blue,Inspirational + Engaging,Destination parallax + Itinerary animations,"{""if_experience_focused"": ""use-storytelling"", ""must_have"": ""mobile-booking""}",Generic photos + Complex booking,HIGH
 20: 19,SaaS Dashboard,Data-Dense Dashboard,Data-Dense + Heat Map,Cool to Hot gradients + Neutral grey,Clear + Readable typography,Hover tooltips + Chart zoom + Real-time pulse,"{""must_have"": ""real-time-updates"", ""if_large_dataset"": ""prioritize-performance""}",Ornate design + Slow rendering,HIGH
 21: 20,B2B SaaS Enterprise,Feature-Rich Showcase,Trust & Authority + Minimal,Professional blue + Neutral grey,Formal + Clear typography,Subtle section transitions + Feature reveals,"{""must_have"": ""case-studies"", ""must_have"": ""roi-messaging""}",Playful design + Hidden features + AI purple/pink gradients,HIGH
 22: 21,Music/Entertainment,Feature-Rich Showcase,Dark Mode (OLED) + Vibrant & Block-based,Dark (#121212) + Vibrant accents + Album art colors,Modern + Bold typography,Waveform visualization + Playlist animations,"{""must_have"": ""audio-player-ux"", ""if_discovery_focused"": ""add-playlist-recommendations""}",Cluttered layout + Poor audio player UX,HIGH
 23: 22,Video Streaming/OTT,Hero-Centric + Feature-Rich,Dark Mode (OLED) + Motion-Driven,Dark bg + Poster colors + Brand accent,Bold + Engaging typography,Video player animations + Content carousel (parallax),"{""must_have"": ""continue-watching"", ""if_personalized"": ""add-recommendations""}",Static layout + Slow video player,HIGH
 24: 23,Job Board/Recruitment,Conversion-Optimized + Feature-Rich,Flat Design + Minimalism,Professional Blue + Success Green + Neutral,Clear + Professional typography,Search/filter animations + Application flow,"{""must_have"": ""advanced-search"", ""if_salary_focused"": ""highlight-compensation""}",Outdated forms + Hidden filters,HIGH
 25: 24,Marketplace (P2P),Feature-Rich Showcase + Social Proof,Vibrant & Block-based + Flat Design,Trust colors + Category colors + Success green,Modern + Engaging typography,Review star animations + Listing hover effects,"{""must_have"": ""seller-profiles"", ""must_have"": ""secure-payment""}",Low trust signals + Confusing layout,HIGH
 26: 25,Logistics/Delivery,Feature-Rich Showcase + Real-Time,Minimalism + Flat Design,Blue (#2563EB) + Orange (tracking) + Green,Clear + Functional typography,Real-time tracking animation + Status pulse,"{""must_have"": ""tracking-map"", ""must_have"": ""delivery-updates""}",Static tracking + No map integration + AI purple/pink gradients,HIGH
 27: 26,Agriculture/Farm Tech,Feature-Rich Showcase,Organic Biophilic + Flat Design,Earth Green (#4A7C23) + Brown + Sky Blue,Clear + Informative typography,Data visualization + Weather animations,"{""must_have"": ""sensor-dashboard"", ""if_crop_focused"": ""add-health-indicators""}",Generic design + Ignored accessibility + AI purple/pink gradients,MEDIUM
 28: 27,Construction/Architecture,Hero-Centric + Feature-Rich,Minimalism + 3D & Hyperrealism,Grey (#4A4A4A) + Orange (safety) + Blueprint Blue,Professional + Bold typography,3D model viewer + Timeline animations,"{""must_have"": ""project-portfolio"", ""if_team_collaboration"": ""add-real-time-updates""}",2D-only layouts + Poor image quality + AI purple/pink gradients,HIGH
 29: 28,Automotive/Car Dealership,Hero-Centric + Feature-Rich,Motion-Driven + 3D & Hyperrealism,Brand colors + Metallic + Dark/Light,Bold + Confident typography,360 product view + Configurator animations,"{""must_have"": ""vehicle-comparison"", ""must_have"": ""financing-calculator""}",Static product pages + Poor UX,HIGH
 30: 29,Photography Studio,Storytelling-Driven + Hero-Centric,Motion-Driven + Minimalism,Black + White + Minimal accent,Elegant + Minimal typography,Full-bleed gallery + Before/after reveal,"{""must_have"": ""portfolio-showcase"", ""if_booking"": ""add-calendar-system""}",Heavy text + Poor image showcase,HIGH
 31: 30,Coworking Space,Hero-Centric + Feature-Rich,Vibrant & Block-based + Glassmorphism,Energetic colors + Wood tones + Brand,Modern + Engaging typography,Space tour video + Amenity reveal animations,"{""must_have"": ""virtual-tour"", ""must_have"": ""booking-system""}",Outdated photos + Confusing layout,MEDIUM
 32: 31,Cleaning Service,Conversion-Optimized + Trust,Soft UI Evolution + Flat Design,Fresh Blue (#00B4D8) + Clean White + Green,Friendly + Clear typography,Before/after gallery + Service package reveal,"{""must_have"": ""price-transparency"", ""must_have"": ""trust-badges""}",Poor before/after imagery + Hidden pricing,HIGH
 33: 32,Home Services,Conversion-Optimized + Trust,Flat Design + Trust & Authority,Trust Blue + Safety Orange + Grey,Professional + Clear typography,Emergency contact highlight + Service menu animations,"{""must_have"": ""emergency-contact"", ""must_have"": ""certifications-display""}",Hidden contact info + No certifications,HIGH
 34: 33,Childcare/Daycare,Social Proof-Focused + Trust,Claymorphism + Vibrant & Block-based,Playful pastels + Safe colors + Warm,Friendly + Playful typography,Parent portal animations + Activity gallery reveal,"{""must_have"": ""parent-communication"", ""must_have"": ""safety-certifications""}",Generic design + Hidden safety info,HIGH
 35: 34,Senior Care/Elderly,Trust & Authority + Accessible,Accessible & Ethical + Soft UI Evolution,Calm Blue + Warm neutrals + Large text,Large + Clear typography (18px+),Large touch targets + Clear navigation,"{""must_have"": ""wcag-aaa"", ""must_have"": ""family-portal""}",Small text + Complex navigation + AI purple/pink gradients,HIGH
 36: 35,Medical Clinic,Trust & Authority + Conversion,Accessible & Ethical + Minimalism,Medical Blue (#0077B6) + Trust White,Professional + Readable typography,Online booking flow + Doctor profile reveals,"{""must_have"": ""appointment-booking"", ""must_have"": ""insurance-info""}",Outdated interface + Confusing booking + AI purple/pink gradients,HIGH
 37: 36,Pharmacy/Drug Store,Conversion-Optimized + Trust,Flat Design + Accessible & Ethical,Pharmacy Green + Trust Blue + Clean White,Clear + Functional typography,Prescription upload flow + Refill reminders,"{""must_have"": ""prescription-management"", ""must_have"": ""drug-interaction-warnings""}",Confusing layout + Privacy concerns + AI purple/pink gradients,HIGH
 38: 37,Dental Practice,Social Proof-Focused + Conversion,Soft UI Evolution + Minimalism,Fresh Blue + White + Smile Yellow,Friendly + Professional typography,Before/after gallery + Patient testimonial carousel,"{""must_have"": ""before-after-gallery"", ""must_have"": ""appointment-system""}",Poor imagery + No testimonials,HIGH
 39: 38,Veterinary Clinic,Social Proof-Focused + Trust,Claymorphism + Accessible & Ethical,Caring Blue + Pet colors + Warm,Friendly + Welcoming typography,Pet profile management + Service animations,"{""must_have"": ""pet-portal"", ""must_have"": ""emergency-contact""}",Generic design + Hidden services,MEDIUM
 40: 39,News/Media Platform,Hero-Centric + Feature-Rich,Minimalism + Flat Design,Brand colors + High contrast,Clear + Readable typography,Breaking news badge + Article reveal animations,"{""must_have"": ""mobile-first-reading"", ""must_have"": ""category-navigation""}",Cluttered layout + Slow loading,HIGH
 41: 40,Legal Services,Trust & Authority + Minimal,Trust & Authority + Minimalism,Navy Blue (#1E3A5F) + Gold + White,Professional + Authoritative typography,Practice area reveal + Attorney profile animations,"{""must_have"": ""case-results"", ""must_have"": ""credential-display""}",Outdated design + Hidden credentials + AI purple/pink gradients,HIGH
 42: 41,Beauty/Spa/Wellness Service,Hero-Centric + Social Proof,Soft UI Evolution + Neumorphism,Soft pastels (Pink Sage Cream) + Gold accents,Elegant + Calming typography,Soft shadows + Smooth transitions (200-300ms) + Gentle hover,"{""must_have"": ""booking-system"", ""must_have"": ""before-after-gallery"", ""if_luxury"": ""add-gold-accents""}",Bright neon colors + Harsh animations + Dark mode,HIGH
 43: 42,Service Landing Page,Hero-Centric + Trust & Authority,Minimalism + Social Proof-Focused,Brand primary + Trust colors,Professional + Clear typography,Testimonial carousel + CTA hover (200ms),"{""must_have"": ""social-proof"", ""must_have"": ""clear-cta""}",Complex navigation + Hidden contact info,HIGH
 44: 43,B2B Service,Feature-Rich Showcase + Trust,Trust & Authority + Minimalism,Professional blue + Neutral grey,Formal + Clear typography,Section transitions + Feature reveals,"{""must_have"": ""case-studies"", ""must_have"": ""roi-messaging""}",Playful design + Hidden credentials + AI purple/pink gradients,HIGH
 45: 44,Financial Dashboard,Data-Dense Dashboard,Dark Mode (OLED) + Data-Dense,Dark bg + Red/Green alerts + Trust blue,Clear + Readable typography,Real-time number animations + Alert pulse,"{""must_have"": ""real-time-updates"", ""must_have"": ""high-contrast""}",Light mode default + Slow rendering,HIGH
 46: 45,Analytics Dashboard,Data-Dense + Drill-Down,Data-Dense + Heat Map,Cool→Hot gradients + Neutral grey,Clear + Functional typography,Hover tooltips + Chart zoom + Filter animations,"{""must_have"": ""data-export"", ""if_large_dataset"": ""virtualize-lists""}",Ornate design + No filtering,HIGH
 47: 46,Productivity Tool,Interactive Demo + Feature-Rich,Flat Design + Micro-interactions,Clear hierarchy + Functional colors,Clean + Efficient typography,Quick actions (150ms) + Task animations,"{""must_have"": ""keyboard-shortcuts"", ""if_collaboration"": ""add-real-time-cursors""}",Complex onboarding + Slow performance,HIGH
 48: 47,Design System/Component Library,Feature-Rich + Documentation,Minimalism + Accessible & Ethical,Clear hierarchy + Code-like structure,Monospace + Clear typography,Code copy animations + Component previews,"{""must_have"": ""search"", ""must_have"": ""code-examples""}",Poor documentation + No live preview,HIGH
 49: 48,AI/Chatbot Platform,Interactive Demo + Minimal,AI-Native UI + Minimalism,Neutral + AI Purple (#6366F1),Modern + Clear typography,Streaming text + Typing indicators + Fade-in,"{""must_have"": ""conversational-ui"", ""must_have"": ""context-awareness""}",Heavy chrome + Slow response feedback,HIGH
 50: 49,NFT/Web3 Platform,Feature-Rich Showcase,Cyberpunk UI + Glassmorphism,Dark + Neon + Gold (#FFD700),Bold + Modern typography,Wallet connect animations + Transaction feedback,"{""must_have"": ""wallet-integration"", ""must_have"": ""gas-fees-display""}",Light mode default + No transaction status,HIGH
 51: 50,Creator Economy Platform,Social Proof + Feature-Rich,Vibrant & Block-based + Bento Box Grid,Vibrant + Brand colors,Modern + Bold typography,Engagement counter animations + Profile reveals,"{""must_have"": ""creator-profiles"", ""must_have"": ""monetization-display""}",Generic layout + Hidden earnings,MEDIUM
 52: 51,Sustainability/ESG Platform,Trust & Authority + Data,Organic Biophilic + Minimalism,Green (#228B22) + Earth tones,Clear + Informative typography,Progress indicators + Impact animations,"{""must_have"": ""data-transparency"", ""must_have"": ""certification-badges""}",Greenwashing visuals + No data,HIGH
 53: 52,Remote Work/Collaboration,Feature-Rich + Real-Time,Soft UI Evolution + Minimalism,Calm Blue + Neutral grey,Clean + Readable typography,Real-time presence indicators + Notification badges,"{""must_have"": ""status-indicators"", ""must_have"": ""video-integration""}",Cluttered interface + No presence,HIGH
 54: 53,Pet Tech App,Storytelling + Feature-Rich,Claymorphism + Vibrant & Block-based,Playful + Warm colors,Friendly + Playful typography,Pet profile animations + Health tracking charts,"{""must_have"": ""pet-profiles"", ""if_health"": ""add-vet-integration""}",Generic design + No personality,MEDIUM
 55: 54,Smart Home/IoT Dashboard,Real-Time Monitoring,Glassmorphism + Dark Mode (OLED),Dark + Status indicator colors,Clear + Functional typography,Device status pulse + Quick action animations,"{""must_have"": ""real-time-controls"", ""must_have"": ""energy-monitoring""}",Slow updates + No automation,HIGH
 56: 55,EV/Charging Ecosystem,Hero-Centric + Feature-Rich,Minimalism + Aurora UI,Electric Blue (#009CD1) + Green,Modern + Clear typography,Range estimation animations + Map interactions,"{""must_have"": ""charging-map"", ""must_have"": ""range-calculator""}",Poor map UX + Hidden costs,HIGH
 57: 56,Subscription Box Service,Feature-Rich + Conversion,Vibrant & Block-based + Motion-Driven,Brand + Excitement colors,Engaging + Clear typography,Unboxing reveal animations + Product carousel,"{""must_have"": ""personalization-quiz"", ""must_have"": ""subscription-management""}",Confusing pricing + No unboxing preview,HIGH
 58: 57,Podcast Platform,Storytelling + Feature-Rich,Dark Mode (OLED) + Minimalism,Dark + Audio waveform accents,Modern + Clear typography,Waveform visualizations + Episode transitions,"{""must_have"": ""audio-player-ux"", ""must_have"": ""episode-discovery""}",Poor audio player + Cluttered layout,HIGH
 59: 58,Dating App,Social Proof + Feature-Rich,Vibrant & Block-based + Motion-Driven,Warm + Romantic (Pink/Red gradients),Modern + Friendly typography,Profile card swipe + Match animations,"{""must_have"": ""profile-cards"", ""must_have"": ""safety-features""}",Generic profiles + No safety,HIGH
 60: 59,Micro-Credentials/Badges,Trust & Authority + Feature,Minimalism + Flat Design,Trust Blue + Gold (#FFD700),Professional + Clear typography,Badge reveal animations + Progress tracking,"{""must_have"": ""credential-verification"", ""must_have"": ""progress-display""}",No verification + Hidden progress,MEDIUM
 61: 60,Knowledge Base/Documentation,FAQ + Minimal,Minimalism + Accessible & Ethical,Clean hierarchy + Minimal color,Clear + Readable typography,Search highlight + Smooth scrolling,"{""must_have"": ""search-first"", ""must_have"": ""version-switching""}",Poor navigation + No search,HIGH
 62: 61,Hyperlocal Services,Conversion + Feature-Rich,Minimalism + Vibrant & Block-based,Location markers + Trust colors,Clear + Functional typography,Map hover + Provider card reveals,"{""must_have"": ""map-integration"", ""must_have"": ""booking-system""}",No map + Hidden reviews,HIGH
 63: 62,Luxury/Premium Brand,Storytelling + Feature-Rich,Liquid Glass + Glassmorphism,Black + Gold (#FFD700) + White,Elegant + Refined typography,Slow parallax + Premium reveals (400-600ms),"{""must_have"": ""high-quality-imagery"", ""must_have"": ""storytelling""}",Cheap visuals + Fast animations,HIGH
 64: 63,Fitness/Gym App,Feature-Rich + Data,Vibrant & Block-based + Dark Mode (OLED),Energetic (Orange #FF6B35) + Dark bg,Bold + Motivational typography,Progress ring animations + Achievement unlocks,"{""must_have"": ""progress-tracking"", ""must_have"": ""workout-plans""}",Static design + No gamification,HIGH
 65: 64,Hotel/Hospitality,Hero-Centric + Social Proof,Liquid Glass + Minimalism,Warm neutrals + Gold (#D4AF37),Elegant + Welcoming typography,Room gallery + Amenity reveals,"{""must_have"": ""room-booking"", ""must_have"": ""virtual-tour""}",Poor photos + Complex booking,HIGH
 66: 65,Wedding/Event Planning,Storytelling + Social Proof,Soft UI Evolution + Aurora UI,Soft Pink (#FFD6E0) + Gold + Cream,Elegant + Romantic typography,Gallery reveals + Timeline animations,"{""must_have"": ""portfolio-gallery"", ""must_have"": ""planning-tools""}",Generic templates + No portfolio,HIGH
 67: 66,Insurance Platform,Conversion + Trust,Trust & Authority + Flat Design,Trust Blue (#0066CC) + Green + Neutral,Clear + Professional typography,Quote calculator animations + Policy comparison,"{""must_have"": ""quote-calculator"", ""must_have"": ""policy-comparison""}",Confusing pricing + No trust signals + AI purple/pink gradients,HIGH
 68: 67,Banking/Traditional Finance,Trust & Authority + Feature,Minimalism + Accessible & Ethical,Navy (#0A1628) + Trust Blue + Gold,Professional + Trustworthy typography,Smooth number animations + Security indicators,"{""must_have"": ""security-first"", ""must_have"": ""accessibility""}",Playful design + Poor security UX + AI purple/pink gradients,HIGH
 69: 68,Online Course/E-learning,Feature-Rich + Social Proof,Claymorphism + Vibrant & Block-based,Vibrant learning colors + Progress green,Friendly + Engaging typography,Progress bar animations + Certificate reveals,"{""must_have"": ""progress-tracking"", ""must_have"": ""video-player""}",Boring design + No gamification,HIGH
 70: 69,Non-profit/Charity,Storytelling + Trust,Accessible & Ethical + Organic Biophilic,Cause-related colors + Trust + Warm,Heartfelt + Readable typography,Impact counter animations + Story reveals,"{""must_have"": ""impact-stories"", ""must_have"": ""donation-transparency""}",No impact data + Hidden financials,HIGH
 71: 70,Florist/Plant Shop,Hero-Centric + Conversion,Organic Biophilic + Vibrant & Block-based,Natural Green + Floral pinks/purples,Elegant + Natural typography,Product reveal + Seasonal transitions,"{""must_have"": ""delivery-scheduling"", ""must_have"": ""care-guides""}",Poor imagery + No seasonal content,MEDIUM
 72: 71,Bakery/Cafe,Hero-Centric + Conversion,Vibrant & Block-based + Soft UI Evolution,Warm Brown + Cream + Appetizing accents,Warm + Inviting typography,Menu hover + Order animations,"{""must_have"": ""menu-display"", ""must_have"": ""online-ordering""}",Poor food photos + Hidden hours,HIGH
 73: 72,Coffee Shop,Hero-Centric + Minimal,Minimalism + Organic Biophilic,Coffee Brown (#6F4E37) + Cream + Warm,Cozy + Clean typography,Menu transitions + Loyalty animations,"{""must_have"": ""menu"", ""if_loyalty"": ""add-rewards-system""}",Generic design + No atmosphere,MEDIUM
 74: 73,Brewery/Winery,Storytelling + Hero-Centric,Motion-Driven + Storytelling-Driven,Deep amber/burgundy + Gold + Craft,Artisanal + Heritage typography,Tasting note reveals + Heritage timeline,"{""must_have"": ""product-showcase"", ""must_have"": ""story-heritage""}",Generic product pages + No story,HIGH
 75: 74,Airline,Conversion + Feature-Rich,Minimalism + Glassmorphism,Sky Blue + Brand colors + Trust,Clear + Professional typography,Flight search animations + Boarding pass reveals,"{""must_have"": ""flight-search"", ""must_have"": ""mobile-first""}",Complex booking + Poor mobile,HIGH
 76: 75,Magazine/Blog,Storytelling + Hero-Centric,Swiss Modernism 2.0 + Motion-Driven,Editorial colors + Brand + Clean white,Editorial + Elegant typography,Article transitions + Category reveals,"{""must_have"": ""article-showcase"", ""must_have"": ""newsletter-signup""}",Poor typography + Slow loading,HIGH
 77: 76,Freelancer Platform,Feature-Rich + Conversion,Flat Design + Minimalism,Professional Blue + Success Green,Clear + Professional typography,Skill match animations + Review reveals,"{""must_have"": ""portfolio-display"", ""must_have"": ""skill-matching""}",Poor profiles + No reviews,HIGH
 78: 77,Consulting Firm,Trust & Authority + Minimal,Trust & Authority + Minimalism,Navy + Gold + Professional grey,Authoritative + Clear typography,Case study reveals + Team profiles,"{""must_have"": ""case-studies"", ""must_have"": ""thought-leadership""}",Generic content + No credentials + AI purple/pink gradients,HIGH
 79: 78,Marketing Agency,Storytelling + Feature-Rich,Brutalism + Motion-Driven,Bold brand colors + Creative freedom,Bold + Expressive typography,Portfolio reveals + Results animations,"{""must_have"": ""portfolio"", ""must_have"": ""results-metrics""}",Boring design + Hidden work,HIGH
 80: 79,Event Management,Hero-Centric + Feature-Rich,Vibrant & Block-based + Motion-Driven,Event theme colors + Excitement accents,Bold + Engaging typography,Countdown timer + Registration flow,"{""must_have"": ""registration"", ""must_have"": ""agenda-display""}",Confusing registration + No countdown,HIGH
 81: 80,Conference/Webinar Platform,Feature-Rich + Conversion,Glassmorphism + Minimalism,Professional Blue + Video accent,Professional + Clear typography,Live stream integration + Agenda transitions,"{""must_have"": ""registration"", ""must_have"": ""speaker-profiles""}",Poor video UX + No networking,HIGH
 82: 81,Membership/Community,Social Proof + Conversion,Vibrant & Block-based + Soft UI Evolution,Community brand colors + Engagement,Friendly + Engaging typography,Member counter + Benefit reveals,"{""must_have"": ""member-benefits"", ""must_have"": ""pricing-tiers""}",Hidden benefits + No community proof,HIGH
 83: 82,Newsletter Platform,Minimal + Conversion,Minimalism + Flat Design,Brand primary + Clean white + CTA,Clean + Readable typography,Subscribe form + Archive reveals,"{""must_have"": ""subscribe-form"", ""must_have"": ""sample-content""}",Complex signup + No preview,MEDIUM
 84: 83,Digital Products/Downloads,Feature-Rich + Conversion,Vibrant & Block-based + Motion-Driven,Product colors + Brand + Success green,Modern + Clear typography,Product preview + Instant delivery animations,"{""must_have"": ""product-preview"", ""must_have"": ""instant-delivery""}",No preview + Slow delivery,HIGH
 85: 84,Church/Religious Organization,Hero-Centric + Social Proof,Accessible & Ethical + Soft UI Evolution,Warm Gold + Deep Purple/Blue + White,Welcoming + Clear typography,Service time highlights + Event calendar,"{""must_have"": ""service-times"", ""must_have"": ""community-events""}",Outdated design + Hidden info,MEDIUM
 86: 85,Sports Team/Club,Hero-Centric + Feature-Rich,Vibrant & Block-based + Motion-Driven,Team colors + Energetic accents,Bold + Impactful typography,Score animations + Schedule reveals,"{""must_have"": ""schedule"", ""must_have"": ""roster""}",Static content + Poor fan engagement,HIGH
 87: 86,Museum/Gallery,Storytelling + Feature-Rich,Minimalism + Motion-Driven,Art-appropriate neutrals + Exhibition accents,Elegant + Minimal typography,Virtual tour + Collection reveals,"{""must_have"": ""virtual-tour"", ""must_have"": ""exhibition-info""}",Cluttered layout + No online access,HIGH
 88: 87,Theater/Cinema,Hero-Centric + Conversion,Dark Mode (OLED) + Motion-Driven,Dark + Spotlight accents + Gold,Dramatic + Bold typography,Seat selection + Trailer reveals,"{""must_have"": ""showtimes"", ""must_have"": ""seat-selection""}",Poor booking UX + No trailers,HIGH
 89: 88,Language Learning App,Feature-Rich + Social Proof,Claymorphism + Vibrant & Block-based,Playful colors + Progress indicators,Friendly + Clear typography,Progress animations + Achievement unlocks,"{""must_have"": ""progress-tracking"", ""must_have"": ""gamification""}",Boring design + No motivation,HIGH
 90: 89,Coding Bootcamp,Feature-Rich + Social Proof,Dark Mode (OLED) + Minimalism,Code editor colors + Brand + Success,Technical + Clear typography,Terminal animations + Career outcome reveals,"{""must_have"": ""curriculum"", ""must_have"": ""career-outcomes""}",Light mode only + Hidden results,HIGH
 91: 90,Cybersecurity Platform,Trust & Authority + Real-Time,Cyberpunk UI + Dark Mode (OLED),Matrix Green (#00FF00) + Deep Black,Technical + Clear typography,Threat visualization + Alert animations,"{""must_have"": ""real-time-monitoring"", ""must_have"": ""threat-display""}",Light mode + Poor data viz,HIGH
 92: 91,Developer Tool/IDE,Minimal + Documentation,Dark Mode (OLED) + Minimalism,Dark syntax theme + Blue focus,Monospace + Functional typography,Syntax highlighting + Command palette,"{""must_have"": ""keyboard-shortcuts"", ""must_have"": ""documentation""}",Light mode default + Slow performance,HIGH
 93: 92,Biotech/Life Sciences,Storytelling + Data,Glassmorphism + Clean Science,Sterile White + DNA Blue + Life Green,Scientific + Clear typography,Data visualization + Research reveals,"{""must_have"": ""data-accuracy"", ""must_have"": ""clean-aesthetic""}",Cluttered data + Poor credibility,HIGH
 94: 93,Space Tech/Aerospace,Immersive + Feature-Rich,Holographic/HUD + Dark Mode,Deep Space Black + Star White + Metallic,Futuristic + Precise typography,Telemetry animations + 3D renders,"{""must_have"": ""high-tech-feel"", ""must_have"": ""precision-data""}",Generic design + No immersion,HIGH
 95: 94,Architecture/Interior,Portfolio + Hero-Centric,Exaggerated Minimalism + High Imagery,Monochrome + Gold Accent + High Imagery,Architectural + Elegant typography,Project gallery + Blueprint reveals,"{""must_have"": ""high-res-images"", ""must_have"": ""project-portfolio""}",Poor imagery + Cluttered layout,HIGH
 96: 95,Quantum Computing,Immersive + Interactive,Holographic/HUD + Dark Mode,Quantum Blue (#00FFFF) + Deep Black,Futuristic + Scientific typography,Probability visualizations + Qubit state animations,"{""must_have"": ""complexity-visualization"", ""must_have"": ""scientific-credibility""}",Generic tech design + No viz,HIGH
 97: 96,Biohacking/Longevity App,Data-Dense + Storytelling,Biomimetic/Organic 2.0 + Minimalism,Cellular Pink/Red + DNA Blue + White,Scientific + Clear typography,Biological data viz + Progress animations,"{""must_have"": ""data-privacy"", ""must_have"": ""scientific-credibility""}",Generic health app + No privacy,HIGH
 98: 97,Autonomous Drone Fleet,Real-Time + Feature-Rich,HUD/Sci-Fi FUI + Real-Time,Tactical Green + Alert Red + Map Dark,Technical + Functional typography,Telemetry animations + 3D spatial awareness,"{""must_have"": ""real-time-telemetry"", ""must_have"": ""safety-alerts""}",Slow updates + Poor spatial viz,HIGH
 99: 98,Generative Art Platform,Showcase + Feature-Rich,Minimalism + Gen Z Chaos,Neutral (#F5F5F5) + User Content,Minimal + Content-focused typography,Gallery masonry + Minting animations,"{""must_have"": ""fast-loading"", ""must_have"": ""creator-attribution""}",Heavy chrome + Slow loading,HIGH
100: 99,Spatial Computing OS,Immersive + Interactive,Spatial UI (VisionOS) + Glassmorphism,Frosted Glass + System Colors + Depth,Spatial + Readable typography,Depth hierarchy + Gaze interactions,"{""must_have"": ""depth-hierarchy"", ""must_have"": ""environment-awareness""}",2D design + No spatial depth,HIGH
101: 100,Sustainable Energy/Climate,Data + Trust,Organic Biophilic + E-Ink/Paper,Earth Green + Sky Blue + Solar Yellow,Clear + Informative typography,Impact viz + Progress animations,"{""must_have"": ""data-transparency"", ""must_have"": ""impact-visualization""}",Greenwashing + No real data,HIGH
````

## File: ui-ux/guides/ui-ux-pro-max/data/ux-guidelines.csv
````
  1: No,Category,Issue,Platform,Description,Do,Don't,Code Example Good,Code Example Bad,Severity
  2: 1,Navigation,Smooth Scroll,Web,Anchor links should scroll smoothly to target section,Use scroll-behavior: smooth on html element,Jump directly without transition,html { scroll-behavior: smooth; },<a href='#section'> without CSS,High
  3: 2,Navigation,Sticky Navigation,Web,Fixed nav should not obscure content,Add padding-top to body equal to nav height,Let nav overlap first section content,pt-20 (if nav is h-20),No padding compensation,Medium
  4: 3,Navigation,Active State,All,Current page/section should be visually indicated,Highlight active nav item with color/underline,No visual feedback on current location,text-primary border-b-2,All links same style,Medium
  5: 4,Navigation,Back Button,Mobile,Users expect back to work predictably,Preserve navigation history properly,Break browser/app back button behavior,history.pushState(),location.replace(),High
  6: 5,Navigation,Deep Linking,All,URLs should reflect current state for sharing,Update URL on state/view changes,Static URLs for dynamic content,Use query params or hash,Single URL for all states,Medium
  7: 6,Navigation,Breadcrumbs,Web,Show user location in site hierarchy,Use for sites with 3+ levels of depth,Use for flat single-level sites,Home > Category > Product,Only on deep nested pages,Low
  8: 7,Animation,Excessive Motion,All,Too many animations cause distraction and motion sickness,Animate 1-2 key elements per view maximum,Animate everything that moves,Single hero animation,animate-bounce on 5+ elements,High
  9: 8,Animation,Duration Timing,All,Animations should feel responsive not sluggish,Use 150-300ms for micro-interactions,Use animations longer than 500ms for UI,transition-all duration-200,duration-1000,Medium
 10: 9,Animation,Reduced Motion,All,Respect user's motion preferences,Check prefers-reduced-motion media query,Ignore accessibility motion settings,@media (prefers-reduced-motion: reduce),No motion query check,High
 11: 10,Animation,Loading States,All,Show feedback during async operations,Use skeleton screens or spinners,Leave UI frozen with no feedback,animate-pulse skeleton,Blank screen while loading,High
 12: 11,Animation,Hover vs Tap,All,Hover effects don't work on touch devices,Use click/tap for primary interactions,Rely only on hover for important actions,onClick handler,onMouseEnter only,High
 13: 12,Animation,Continuous Animation,All,Infinite animations are distracting,Use for loading indicators only,Use for decorative elements,animate-spin on loader,animate-bounce on icons,Medium
 14: 13,Animation,Transform Performance,Web,Some CSS properties trigger expensive repaints,Use transform and opacity for animations,Animate width/height/top/left properties,transform: translateY(),top: 10px animation,Medium
 15: 14,Animation,Easing Functions,All,Linear motion feels robotic,Use ease-out for entering ease-in for exiting,Use linear for UI transitions,ease-out,linear,Low
 16: 15,Layout,Z-Index Management,Web,Stacking context conflicts cause hidden elements,Define z-index scale system (10 20 30 50),Use arbitrary large z-index values,z-10 z-20 z-50,z-[9999],High
 17: 16,Layout,Overflow Hidden,Web,Hidden overflow can clip important content,Test all content fits within containers,Blindly apply overflow-hidden,overflow-auto with scroll,overflow-hidden truncating content,Medium
 18: 17,Layout,Fixed Positioning,Web,Fixed elements can overlap or be inaccessible,Account for safe areas and other fixed elements,Stack multiple fixed elements carelessly,Fixed nav + fixed bottom with gap,Multiple overlapping fixed elements,Medium
 19: 18,Layout,Stacking Context,Web,New stacking contexts reset z-index,Understand what creates new stacking context,Expect z-index to work across contexts,Parent with z-index isolates children,z-index: 9999 not working,Medium
 20: 19,Layout,Content Jumping,Web,Layout shift when content loads is jarring,Reserve space for async content,Let images/content push layout around,aspect-ratio or fixed height,No dimensions on images,High
 21: 20,Layout,Viewport Units,Web,100vh can be problematic on mobile browsers,Use dvh or account for mobile browser chrome,Use 100vh for full-screen mobile layouts,min-h-dvh or min-h-screen,h-screen on mobile,Medium
 22: 21,Layout,Container Width,Web,Content too wide is hard to read,Limit max-width for text content (65-75ch),Let text span full viewport width,max-w-prose or max-w-3xl,Full width paragraphs,Medium
 23: 22,Touch,Touch Target Size,Mobile,Small buttons are hard to tap accurately,Minimum 44x44px touch targets,Tiny clickable areas,min-h-[44px] min-w-[44px],w-6 h-6 buttons,High
 24: 23,Touch,Touch Spacing,Mobile,Adjacent touch targets need adequate spacing,Minimum 8px gap between touch targets,Tightly packed clickable elements,gap-2 between buttons,gap-0 or gap-1,Medium
 25: 24,Touch,Gesture Conflicts,Mobile,Custom gestures can conflict with system,Avoid horizontal swipe on main content,Override system gestures,Vertical scroll primary,Horizontal swipe carousel only,Medium
 26: 25,Touch,Tap Delay,Mobile,300ms tap delay feels laggy,Use touch-action CSS or fastclick,Default mobile tap handling,touch-action: manipulation,No touch optimization,Medium
 27: 26,Touch,Pull to Refresh,Mobile,Accidental refresh is frustrating,Disable where not needed,Enable by default everywhere,overscroll-behavior: contain,Default overscroll,Low
 28: 27,Touch,Haptic Feedback,Mobile,Tactile feedback improves interaction feel,Use for confirmations and important actions,Overuse vibration feedback,navigator.vibrate(10),Vibrate on every tap,Low
 29: 28,Interaction,Focus States,All,Keyboard users need visible focus indicators,Use visible focus rings on interactive elements,Remove focus outline without replacement,focus:ring-2 focus:ring-blue-500,outline-none without alternative,High
 30: 29,Interaction,Hover States,Web,Visual feedback on interactive elements,Change cursor and add subtle visual change,No hover feedback on clickable elements,hover:bg-gray-100 cursor-pointer,No hover style,Medium
 31: 30,Interaction,Active States,All,Show immediate feedback on press/click,Add pressed/active state visual change,No feedback during interaction,active:scale-95,No active state,Medium
 32: 31,Interaction,Disabled States,All,Clearly indicate non-interactive elements,Reduce opacity and change cursor,Confuse disabled with normal state,opacity-50 cursor-not-allowed,Same style as enabled,Medium
 33: 32,Interaction,Loading Buttons,All,Prevent double submission during async actions,Disable button and show loading state,Allow multiple clicks during processing,disabled={loading} spinner,Button clickable while loading,High
 34: 33,Interaction,Error Feedback,All,Users need to know when something fails,Show clear error messages near problem,Silent failures with no feedback,Red border + error message,No indication of error,High
 35: 34,Interaction,Success Feedback,All,Confirm successful actions to users,Show success message or visual change,No confirmation of completed action,Toast notification or checkmark,Action completes silently,Medium
 36: 35,Interaction,Confirmation Dialogs,All,Prevent accidental destructive actions,Confirm before delete/irreversible actions,Delete without confirmation,Are you sure modal,Direct delete on click,High
 37: 36,Accessibility,Color Contrast,All,Text must be readable against background,Minimum 4.5:1 ratio for normal text,Low contrast text,#333 on white (7:1),#999 on white (2.8:1),High
 38: 37,Accessibility,Color Only,All,Don't convey information by color alone,Use icons/text in addition to color,Red/green only for error/success,Red text + error icon,Red border only for error,High
 39: 38,Accessibility,Alt Text,All,Images need text alternatives,Descriptive alt text for meaningful images,Empty or missing alt attributes,alt='Dog playing in park',alt='' for content images,High
 40: 39,Accessibility,Heading Hierarchy,Web,Screen readers use headings for navigation,Use sequential heading levels h1-h6,Skip heading levels or misuse for styling,h1 then h2 then h3,h1 then h4,Medium
 41: 40,Accessibility,ARIA Labels,All,Interactive elements need accessible names,Add aria-label for icon-only buttons,Icon buttons without labels,aria-label='Close menu',<button><Icon/></button>,High
 42: 41,Accessibility,Keyboard Navigation,Web,All functionality accessible via keyboard,Tab order matches visual order,Keyboard traps or illogical tab order,tabIndex for custom order,Unreachable elements,High
 43: 42,Accessibility,Screen Reader,All,Content should make sense when read aloud,Use semantic HTML and ARIA properly,Div soup with no semantics,<nav> <main> <article>,<div> for everything,Medium
 44: 43,Accessibility,Form Labels,All,Inputs must have associated labels,Use label with for attribute or wrap input,Placeholder-only inputs,<label for='email'>,placeholder='Email' only,High
 45: 44,Accessibility,Error Messages,All,Error messages must be announced,Use aria-live or role=alert for errors,Visual-only error indication,role='alert',Red border only,High
 46: 45,Accessibility,Skip Links,Web,Allow keyboard users to skip navigation,Provide skip to main content link,No skip link on nav-heavy pages,Skip to main content link,100 tabs to reach content,Medium
 47: 46,Performance,Image Optimization,All,Large images slow page load,Use appropriate size and format (WebP),Unoptimized full-size images,srcset with multiple sizes,4000px image for 400px display,High
 48: 47,Performance,Lazy Loading,All,Load content as needed,Lazy load below-fold images and content,Load everything upfront,loading='lazy',All images eager load,Medium
 49: 48,Performance,Code Splitting,Web,Large bundles slow initial load,Split code by route/feature,Single large bundle,dynamic import(),All code in main bundle,Medium
 50: 49,Performance,Caching,Web,Repeat visits should be fast,Set appropriate cache headers,No caching strategy,Cache-Control headers,Every request hits server,Medium
 51: 50,Performance,Font Loading,Web,Web fonts can block rendering,Use font-display swap or optional,Invisible text during font load,font-display: swap,FOIT (Flash of Invisible Text),Medium
 52: 51,Performance,Third Party Scripts,Web,External scripts can block rendering,Load non-critical scripts async/defer,Synchronous third-party scripts,async or defer attribute,<script src='...'> in head,Medium
 53: 52,Performance,Bundle Size,Web,Large JavaScript slows interaction,Monitor and minimize bundle size,Ignore bundle size growth,Bundle analyzer,No size monitoring,Medium
 54: 53,Performance,Render Blocking,Web,CSS/JS can block first paint,Inline critical CSS defer non-critical,Large blocking CSS files,Critical CSS inline,All CSS in head,Medium
 55: 54,Forms,Input Labels,All,Every input needs a visible label,Always show label above or beside input,Placeholder as only label,<label>Email</label><input>,placeholder='Email' only,High
 56: 55,Forms,Error Placement,All,Errors should appear near the problem,Show error below related input,Single error message at top of form,Error under each field,All errors at form top,Medium
 57: 56,Forms,Inline Validation,All,Validate as user types or on blur,Validate on blur for most fields,Validate only on submit,onBlur validation,Submit-only validation,Medium
 58: 57,Forms,Input Types,All,Use appropriate input types,Use email tel number url etc,Text input for everything,type='email',type='text' for email,Medium
 59: 58,Forms,Autofill Support,Web,Help browsers autofill correctly,Use autocomplete attribute properly,Block or ignore autofill,autocomplete='email',autocomplete='off' everywhere,Medium
 60: 59,Forms,Required Indicators,All,Mark required fields clearly,Use asterisk or (required) text,No indication of required fields,* required indicator,Guess which are required,Medium
 61: 60,Forms,Password Visibility,All,Let users see password while typing,Toggle to show/hide password,No visibility toggle,Show/hide password button,Password always hidden,Medium
 62: 61,Forms,Submit Feedback,All,Confirm form submission status,Show loading then success/error state,No feedback after submit,Loading -> Success message,Button click with no response,High
 63: 62,Forms,Input Affordance,All,Inputs should look interactive,Use distinct input styling,Inputs that look like plain text,Border/background on inputs,Borderless inputs,Medium
 64: 63,Forms,Mobile Keyboards,Mobile,Show appropriate keyboard for input type,Use inputmode attribute,Default keyboard for all inputs,inputmode='numeric',Text keyboard for numbers,Medium
 65: 64,Responsive,Mobile First,Web,Design for mobile then enhance for larger,Start with mobile styles then add breakpoints,Desktop-first causing mobile issues,Default mobile + md: lg: xl:,Desktop default + max-width queries,Medium
 66: 65,Responsive,Breakpoint Testing,Web,Test at all common screen sizes,Test at 320 375 414 768 1024 1440,Only test on your device,Multiple device testing,Single device development,Medium
 67: 66,Responsive,Touch Friendly,Web,Mobile layouts need touch-sized targets,Increase touch targets on mobile,Same tiny buttons on mobile,Larger buttons on mobile,Desktop-sized targets on mobile,High
 68: 67,Responsive,Readable Font Size,All,Text must be readable on all devices,Minimum 16px body text on mobile,Tiny text on mobile,text-base or larger,text-xs for body text,High
 69: 68,Responsive,Viewport Meta,Web,Set viewport for mobile devices,Use width=device-width initial-scale=1,Missing or incorrect viewport,<meta name='viewport'...>,No viewport meta tag,High
 70: 69,Responsive,Horizontal Scroll,Web,Avoid horizontal scrolling,Ensure content fits viewport width,Content wider than viewport,max-w-full overflow-x-hidden,Horizontal scrollbar on mobile,High
 71: 70,Responsive,Image Scaling,Web,Images should scale with container,Use max-width: 100% on images,Fixed width images overflow,max-w-full h-auto,width='800' fixed,Medium
 72: 71,Responsive,Table Handling,Web,Tables can overflow on mobile,Use horizontal scroll or card layout,Wide tables breaking layout,overflow-x-auto wrapper,Table overflows viewport,Medium
 73: 72,Typography,Line Height,All,Adequate line height improves readability,Use 1.5-1.75 for body text,Cramped or excessive line height,leading-relaxed (1.625),leading-none (1),Medium
 74: 73,Typography,Line Length,Web,Long lines are hard to read,Limit to 65-75 characters per line,Full-width text on large screens,max-w-prose,Full viewport width text,Medium
 75: 74,Typography,Font Size Scale,All,Consistent type hierarchy aids scanning,Use consistent modular scale,Random font sizes,Type scale (12 14 16 18 24 32),Arbitrary sizes,Medium
 76: 75,Typography,Font Loading,Web,Fonts should load without layout shift,Reserve space with fallback font,Layout shift when fonts load,font-display: swap + similar fallback,No fallback font,Medium
 77: 76,Typography,Contrast Readability,All,Body text needs good contrast,Use darker text on light backgrounds,Gray text on gray background,text-gray-900 on white,text-gray-400 on gray-100,High
 78: 77,Typography,Heading Clarity,All,Headings should stand out from body,Clear size/weight difference,Headings similar to body text,Bold + larger size,Same size as body,Medium
 79: 78,Feedback,Loading Indicators,All,Show system status during waits,Show spinner/skeleton for operations > 300ms,No feedback during loading,Skeleton or spinner,Frozen UI,High
 80: 79,Feedback,Empty States,All,Guide users when no content exists,Show helpful message and action,Blank empty screens,No items yet. Create one!,Empty white space,Medium
 81: 80,Feedback,Error Recovery,All,Help users recover from errors,Provide clear next steps,Error without recovery path,Try again button + help link,Error message only,Medium
 82: 81,Feedback,Progress Indicators,All,Show progress for multi-step processes,Step indicators or progress bar,No indication of progress,Step 2 of 4 indicator,No step information,Medium
 83: 82,Feedback,Toast Notifications,All,Transient messages for non-critical info,Auto-dismiss after 3-5 seconds,Toasts that never disappear,Auto-dismiss toast,Persistent toast,Medium
 84: 83,Feedback,Confirmation Messages,All,Confirm successful actions,Brief success message,Silent success,Saved successfully toast,No confirmation,Medium
 85: 84,Content,Truncation,All,Handle long content gracefully,Truncate with ellipsis and expand option,Overflow or broken layout,line-clamp-2 with expand,Overflow or cut off,Medium
 86: 85,Content,Date Formatting,All,Use locale-appropriate date formats,Use relative or locale-aware dates,Ambiguous date formats,2 hours ago or locale format,01/02/03,Low
 87: 86,Content,Number Formatting,All,Format large numbers for readability,Use thousand separators or abbreviations,Long unformatted numbers,"1.2K or 1,234",1234567,Low
 88: 87,Content,Placeholder Content,All,Show realistic placeholders during dev,Use realistic sample data,Lorem ipsum everywhere,Real sample content,Lorem ipsum,Low
 89: 88,Onboarding,User Freedom,All,Users should be able to skip tutorials,Provide Skip and Back buttons,Force linear unskippable tour,Skip Tutorial button,Locked overlay until finished,Medium
 90: 89,Search,Autocomplete,Web,Help users find results faster,Show predictions as user types,Require full type and enter,Debounced fetch + dropdown,No suggestions,Medium
 91: 90,Search,No Results,Web,Dead ends frustrate users,Show 'No results' with suggestions,Blank screen or '0 results',Try searching for X instead,No results found.,Medium
 92: 91,Data Entry,Bulk Actions,Web,Editing one by one is tedious,Allow multi-select and bulk edit,Single row actions only,Checkbox column + Action bar,Repeated actions per row,Low
 93: 92,AI Interaction,Disclaimer,All,Users need to know they talk to AI,Clearly label AI generated content,Present AI as human,AI Assistant label,Fake human name without label,High
 94: 93,AI Interaction,Streaming,All,Waiting for full text is slow,Stream text response token by token,Show loading spinner for 10s+,Typewriter effect,Spinner until 100% complete,Medium
 95: 94,Spatial UI,Gaze Hover,VisionOS,Elements should respond to eye tracking before pinch,Scale/highlight element on look,Static element until pinch,hoverEffect(),onTap only,High
 96: 95,Spatial UI,Depth Layering,VisionOS,UI needs Z-depth to separate content from environment,Use glass material and z-offset,Flat opaque panels blocking view,.glassBackgroundEffect(),bg-white,Medium
 97: 96,Sustainability,Auto-Play Video,Web,Video consumes massive data and energy,Click-to-play or pause when off-screen,Auto-play high-res video loops,playsInline muted preload='none',autoplay loop,Medium
 98: 97,Sustainability,Asset Weight,Web,Heavy 3D/Image assets increase carbon footprint,Compress and lazy load 3D models,Load 50MB textures,Draco compression,Raw .obj files,Medium
 99: 98,AI Interaction,Feedback Loop,All,AI needs user feedback to improve,Thumps up/down or 'Regenerate',Static output only,Feedback component,Read-only text,Low
100: 99,Accessibility,Motion Sensitivity,All,Parallax/Scroll-jacking causes nausea,Respect prefers-reduced-motion,Force scroll effects,@media (prefers-reduced-motion),ScrollTrigger.create(),High
````

## File: ui-ux/guides/ui-ux-pro-max/data/web-interface.csv
````
 1: No,Category,Issue,Keywords,Platform,Description,Do,Don't,Code Example Good,Code Example Bad,Severity
 2: 1,Accessibility,Icon Button Labels,icon button aria-label,Web,Icon-only buttons must have accessible names,Add aria-label to icon buttons,Icon button without label,"<button aria-label='Close'><XIcon /></button>","<button><XIcon /></button>",Critical
 3: 2,Accessibility,Form Control Labels,form input label aria,Web,All form controls need labels or aria-label,Use label element or aria-label,Input without accessible name,"<label for='email'>Email</label><input id='email' />","<input placeholder='Email' />",Critical
 4: 3,Accessibility,Keyboard Handlers,keyboard onclick onkeydown,Web,Interactive elements must support keyboard interaction,Add onKeyDown alongside onClick,Click-only interaction,"<div onClick={fn} onKeyDown={fn} tabIndex={0}>","<div onClick={fn}>",High
 5: 4,Accessibility,Semantic HTML,semantic button a label,Web,Use semantic HTML before ARIA attributes,Use button/a/label elements,Div with role attribute,"<button onClick={fn}>Submit</button>","<div role='button' onClick={fn}>Submit</div>",High
 6: 5,Accessibility,Aria Live,aria-live polite async,Web,Async updates need aria-live for screen readers,Add aria-live='polite' for dynamic content,Silent async updates,"<div aria-live='polite'>{status}</div>","<div>{status}</div> // no announcement",Medium
 7: 6,Accessibility,Decorative Icons,aria-hidden decorative icon,Web,Decorative icons should be hidden from screen readers,Add aria-hidden='true' to decorative icons,Decorative icon announced,"<Icon aria-hidden='true' />","<Icon /> // announced as 'image'",Medium
 8: 7,Focus,Visible Focus States,focus-visible outline ring,Web,All interactive elements need visible focus states,Use :focus-visible with ring/outline,No focus indication,"focus-visible:ring-2 focus-visible:ring-blue-500","outline-none // no replacement",Critical
 9: 8,Focus,Never Remove Outline,outline-none focus replacement,Web,Never remove outline without providing replacement,Replace outline with visible alternative,Remove outline completely,"focus:outline-none focus:ring-2","focus:outline-none // nothing else",Critical
10: 9,Focus,Checkbox Radio Hit Target,checkbox radio label target,Web,Checkbox/radio must share hit target with label,Wrap input and label together,Separate tiny checkbox,"<label class='flex gap-2'><input type='checkbox' /><span>Option</span></label>","<input type='checkbox' id='x' /><label for='x'>Option</label>",Medium
11: 10,Forms,Autocomplete Attribute,autocomplete input form,Web,Inputs need autocomplete attribute for autofill,Add appropriate autocomplete value,Missing autocomplete,"<input autocomplete='email' type='email' />","<input type='email' />",High
12: 11,Forms,Semantic Input Types,input type email tel url,Web,Use semantic input type attributes,Use email/tel/url/number types,text type for everything,"<input type='email' />","<input type='text' /> // for email",Medium
13: 12,Forms,Never Block Paste,paste onpaste password,Web,Never prevent paste functionality,Allow paste on all inputs,Block paste on password/code,"<input type='password' />","<input onPaste={e => e.preventDefault()} />",High
14: 13,Forms,Spellcheck Disable,spellcheck email code,Web,Disable spellcheck on emails and codes,Set spellcheck='false' on codes,Spellcheck on technical input,"<input spellCheck='false' type='email' />","<input type='email' /> // red squiggles",Low
15: 14,Forms,Submit Button Enabled,submit button disabled loading,Web,Keep submit enabled and show spinner during requests,Show loading spinner keep enabled,Disable button during submit,"<button>{loading ? <Spinner /> : 'Submit'}</button>","<button disabled={loading}>Submit</button>",Medium
16: 15,Forms,Inline Errors,error message inline focus,Web,Show error messages inline near the problem field,Inline error with focus on first error,Single error at top,"<input /><span class='text-red-500'>{error}</span>","<div class='error'>{allErrors}</div> // at top",High
17: 16,Performance,Virtualize Lists,virtualize list 50 items,Web,Virtualize lists exceeding 50 items,Use virtual list for large datasets,Render all items,"<VirtualList items={items} />","items.map(item => <Item />)",High
18: 17,Performance,Avoid Layout Reads,layout read render getboundingclientrect,Web,Avoid layout reads during render phase,Read layout in effects or callbacks,getBoundingClientRect in render,"useEffect(() => { el.getBoundingClientRect() })","const rect = el.getBoundingClientRect() // in render",Medium
19: 18,Performance,Batch DOM Operations,batch dom write read,Web,Group DOM operations to minimize reflows,Batch writes then reads,Interleave reads and writes,"writes.forEach(w => w()); reads.forEach(r => r())","write(); read(); write(); read(); // thrashing",Medium
20: 19,Performance,Preconnect CDN,preconnect link cdn,Web,Add preconnect links for CDN domains,Preconnect to known domains,"<link rel='preconnect' href='https://cdn.example.com' />","// no preconnect hint",Low
21: 20,Performance,Lazy Load Images,lazy loading image below-fold,Web,Lazy-load images below the fold,Use loading='lazy' for below-fold images,Load all images eagerly,"<img loading='lazy' src='...' />","<img src='...' /> // above fold only",Medium
22: 21,State,URL Reflects State,url state query params,Web,URL should reflect current UI state,Sync filters/tabs/pagination to URL,State only in memory,"?tab=settings&page=2","useState only // lost on refresh",High
23: 22,State,Deep Linking,deep link stateful component,Web,Stateful components should support deep-linking,Enable sharing current view via URL,No shareable state,"router.push({ query: { ...filters } })","setFilters(f) // not in URL",Medium
24: 23,State,Confirm Destructive Actions,confirm destructive delete modal,Web,Destructive actions require confirmation,Show confirmation dialog before delete,Delete without confirmation,"if (confirm('Delete?')) delete()","onClick={delete} // no confirmation",High
25: 24,Typography,Proper Unicode,unicode ellipsis quotes,Web,Use proper Unicode characters,Use ... curly quotes proper dashes,ASCII approximations,"'Hello...' with proper ellipsis","'Hello...' with three dots",Low
26: 25,Typography,Text Overflow,truncate line-clamp overflow,Web,Handle text overflow properly,Use truncate/line-clamp/break-words,Text overflows container,"<p class='truncate'>Long text...</p>","<p>Long text...</p> // overflows",Medium
27: 26,Typography,Non-Breaking Spaces,nbsp unit brand,Web,Use non-breaking spaces for units and brand names,Use &nbsp; between number and unit,"10&nbsp;kg or Next.js&nbsp;14","10 kg // may wrap",Low
28: 27,Anti-Pattern,No Zoom Disable,viewport zoom disable,Web,Never disable zoom in viewport meta,Allow user zoom,"<meta name='viewport' content='width=device-width'>","<meta name='viewport' content='maximum-scale=1'>",Critical
29: 28,Anti-Pattern,No Transition All,transition all specific,Web,Avoid transition: all - specify properties,Transition specific properties,transition: all,"transition-colors duration-200","transition-all duration-200",Medium
30: 29,Anti-Pattern,Outline Replacement,outline-none ring focus,Web,Never use outline-none without replacement,Provide visible focus replacement,Remove outline with nothing,"focus:outline-none focus:ring-2 focus:ring-blue-500","focus:outline-none // alone",Critical
31: 30,Anti-Pattern,No Hardcoded Dates,date format intl locale,Web,Use Intl for date/number formatting,Use Intl.DateTimeFormat,Hardcoded date format,"new Intl.DateTimeFormat('en').format(date)","date.toLocaleDateString() // or manual format",Medium
````

## File: ui-ux/guides/ui-ux-pro-max/scripts/core.py
````python
  1: import csv
  2: import re
  3: from pathlib import Path
  4: from math import log
  5: from collections import defaultdict
  6: 
  7: 
  8: DATA_DIR = Path(__file__).parent.parent / "data"
  9: MAX_RESULTS = 3
 10: 
 11: CSV_CONFIG = {
 12:     "style": {
 13:         "file": "styles.csv",
 14:         "search_cols": ["Style Category", "Keywords", "Best For", "Type"],
 15:         "output_cols": ["Style Category", "Type", "Keywords", "Primary Colors", "Effects & Animation", "Best For", "Performance", "Accessibility", "Framework Compatibility", "Complexity"]
 16:     },
 17:     "prompt": {
 18:         "file": "prompts.csv",
 19:         "search_cols": ["Style Category", "AI Prompt Keywords (Copy-Paste Ready)", "CSS/Technical Keywords"],
 20:         "output_cols": ["Style Category", "AI Prompt Keywords (Copy-Paste Ready)", "CSS/Technical Keywords", "Implementation Checklist"]
 21:     },
 22:     "color": {
 23:         "file": "colors.csv",
 24:         "search_cols": ["Product Type", "Keywords", "Notes"],
 25:         "output_cols": ["Product Type", "Keywords", "Primary (Hex)", "Secondary (Hex)", "CTA (Hex)", "Background (Hex)", "Text (Hex)", "Border (Hex)", "Notes"]
 26:     },
 27:     "chart": {
 28:         "file": "charts.csv",
 29:         "search_cols": ["Data Type", "Keywords", "Best Chart Type", "Accessibility Notes"],
 30:         "output_cols": ["Data Type", "Keywords", "Best Chart Type", "Secondary Options", "Color Guidance", "Accessibility Notes", "Library Recommendation", "Interactive Level"]
 31:     },
 32:     "landing": {
 33:         "file": "landing.csv",
 34:         "search_cols": ["Pattern Name", "Keywords", "Conversion Optimization", "Section Order"],
 35:         "output_cols": ["Pattern Name", "Keywords", "Section Order", "Primary CTA Placement", "Color Strategy", "Conversion Optimization"]
 36:     },
 37:     "product": {
 38:         "file": "products.csv",
 39:         "search_cols": ["Product Type", "Keywords", "Primary Style Recommendation", "Key Considerations"],
 40:         "output_cols": ["Product Type", "Keywords", "Primary Style Recommendation", "Secondary Styles", "Landing Page Pattern", "Dashboard Style (if applicable)", "Color Palette Focus"]
 41:     },
 42:     "ux": {
 43:         "file": "ux-guidelines.csv",
 44:         "search_cols": ["Category", "Issue", "Description", "Platform"],
 45:         "output_cols": ["Category", "Issue", "Platform", "Description", "Do", "Don't", "Code Example Good", "Code Example Bad", "Severity"]
 46:     },
 47:     "typography": {
 48:         "file": "typography.csv",
 49:         "search_cols": ["Font Pairing Name", "Category", "Mood/Style Keywords", "Best For", "Heading Font", "Body Font"],
 50:         "output_cols": ["Font Pairing Name", "Category", "Heading Font", "Body Font", "Mood/Style Keywords", "Best For", "Google Fonts URL", "CSS Import", "Tailwind Config", "Notes"]
 51:     },
 52:     "icons": {
 53:         "file": "icons.csv",
 54:         "search_cols": ["Category", "Icon Name", "Keywords", "Best For"],
 55:         "output_cols": ["Category", "Icon Name", "Keywords", "Library", "Import Code", "Usage", "Best For", "Style"]
 56:     },
 57:     "react": {
 58:         "file": "react-performance.csv",
 59:         "search_cols": ["Category", "Issue", "Keywords", "Description"],
 60:         "output_cols": ["Category", "Issue", "Platform", "Description", "Do", "Don't", "Code Example Good", "Code Example Bad", "Severity"]
 61:     },
 62:     "web": {
 63:         "file": "web-interface.csv",
 64:         "search_cols": ["Category", "Issue", "Keywords", "Description"],
 65:         "output_cols": ["Category", "Issue", "Platform", "Description", "Do", "Don't", "Code Example Good", "Code Example Bad", "Severity"]
 66:     }
 67: }
 68: 
 69: STACK_CONFIG = {
 70:     "html-tailwind": {"file": "stacks/html-tailwind.csv"},
 71:     "react": {"file": "stacks/react.csv"},
 72:     "nextjs": {"file": "stacks/nextjs.csv"},
 73:     "vue": {"file": "stacks/vue.csv"},
 74:     "nuxtjs": {"file": "stacks/nuxtjs.csv"},
 75:     "nuxt-ui": {"file": "stacks/nuxt-ui.csv"},
 76:     "svelte": {"file": "stacks/svelte.csv"},
 77:     "swiftui": {"file": "stacks/swiftui.csv"},
 78:     "react-native": {"file": "stacks/react-native.csv"},
 79:     "flutter": {"file": "stacks/flutter.csv"},
 80:     "shadcn": {"file": "stacks/shadcn.csv"}
 81: }
 82: 
 83: 
 84: _STACK_COLS = {
 85:     "search_cols": ["Category", "Guideline", "Description", "Do", "Don't"],
 86:     "output_cols": ["Category", "Guideline", "Description", "Do", "Don't", "Code Good", "Code Bad", "Severity", "Docs URL"]
 87: }
 88: 
 89: AVAILABLE_STACKS = list(STACK_CONFIG.keys())
 90: 
 91: 
 92: 
 93: class BM25:
 94: 
 95: 
 96:     def __init__(self, k1=1.5, b=0.75):
 97:         self.k1 = k1
 98:         self.b = b
 99:         self.corpus = []
100:         self.doc_lengths = []
101:         self.avgdl = 0
102:         self.idf = {}
103:         self.doc_freqs = defaultdict(int)
104:         self.N = 0
105: 
106:     def tokenize(self, text):
107: 
108:         text = re.sub(r'[^\w\s]', ' ', str(text).lower())
109:         return [w for w in text.split() if len(w) > 2]
110: 
111:     def fit(self, documents):
112:         """Build BM25 index from documents"""
113:         self.corpus = [self.tokenize(doc) for doc in documents]
114:         self.N = len(self.corpus)
115:         if self.N == 0:
116:             return
117:         self.doc_lengths = [len(doc) for doc in self.corpus]
118:         self.avgdl = sum(self.doc_lengths) / self.N
119: 
120:         for doc in self.corpus:
121:             seen = set()
122:             for word in doc:
123:                 if word not in seen:
124:                     self.doc_freqs[word] += 1
125:                     seen.add(word)
126: 
127:         for word, freq in self.doc_freqs.items():
128:             self.idf[word] = log((self.N - freq + 0.5) / (freq + 0.5) + 1)
129: 
130:     def score(self, query):
131:         """Score all documents against query"""
132:         query_tokens = self.tokenize(query)
133:         scores = []
134: 
135:         for idx, doc in enumerate(self.corpus):
136:             score = 0
137:             doc_len = self.doc_lengths[idx]
138:             term_freqs = defaultdict(int)
139:             for word in doc:
140:                 term_freqs[word] += 1
141: 
142:             for token in query_tokens:
143:                 if token in self.idf:
144:                     tf = term_freqs[token]
145:                     idf = self.idf[token]
146:                     numerator = tf * (self.k1 + 1)
147:                     denominator = tf + self.k1 * (1 - self.b + self.b * doc_len / self.avgdl)
148:                     score += idf * numerator / denominator
149: 
150:             scores.append((idx, score))
151: 
152:         return sorted(scores, key=lambda x: x[1], reverse=True)
153: 
154: 
155: # ============ SEARCH FUNCTIONS ============
156: def _load_csv(filepath):
157:     """Load CSV and return list of dicts"""
158:     with open(filepath, 'r', encoding='utf-8') as f:
159:         return list(csv.DictReader(f))
160: 
161: 
162: def _search_csv(filepath, search_cols, output_cols, query, max_results):
163: 
164:     if not filepath.exists():
165:         return []
166: 
167:     data = _load_csv(filepath)
168: 
169: 
170:     documents = [" ".join(str(row.get(col, "")) for col in search_cols) for row in data]
171: 
172:     # BM25 search
173:     bm25 = BM25()
174:     bm25.fit(documents)
175:     ranked = bm25.score(query)
176: 
177:     # Get top results with score > 0
178:     results = []
179:     for idx, score in ranked[:max_results]:
180:         if score > 0:
181:             row = data[idx]
182:             results.append({col: row.get(col, "") for col in output_cols if col in row})
183: 
184:     return results
185: 
186: 
187: def detect_domain(query):
188:     """Auto-detect the most relevant domain from query"""
189:     query_lower = query.lower()
190: 
191:     domain_keywords = {
192:         "color": ["color", "palette", "hex", "#", "rgb"],
193:         "chart": ["chart", "graph", "visualization", "trend", "bar", "pie", "scatter", "heatmap", "funnel"],
194:         "landing": ["landing", "page", "cta", "conversion", "hero", "testimonial", "pricing", "section"],
195:         "product": ["saas", "ecommerce", "e-commerce", "fintech", "healthcare", "gaming", "portfolio", "crypto", "dashboard"],
196:         "prompt": ["prompt", "css", "implementation", "variable", "checklist", "tailwind"],
197:         "style": ["style", "design", "ui", "minimalism", "glassmorphism", "neumorphism", "brutalism", "dark mode", "flat", "aurora"],
198:         "ux": ["ux", "usability", "accessibility", "wcag", "touch", "scroll", "animation", "keyboard", "navigation", "mobile"],
199:         "typography": ["font", "typography", "heading", "serif", "sans"],
200:         "icons": ["icon", "icons", "lucide", "heroicons", "symbol", "glyph", "pictogram", "svg icon"],
201:         "react": ["react", "next.js", "nextjs", "suspense", "memo", "usecallback", "useeffect", "rerender", "bundle", "waterfall", "barrel", "dynamic import", "rsc", "server component"],
202:         "web": ["aria", "focus", "outline", "semantic", "virtualize", "autocomplete", "form", "input type", "preconnect"]
203:     }
204: 
205:     scores = {domain: sum(1 for kw in keywords if kw in query_lower) for domain, keywords in domain_keywords.items()}
206:     best = max(scores, key=scores.get)
207:     return best if scores[best] > 0 else "style"
208: 
209: 
210: def search(query, domain=None, max_results=MAX_RESULTS):
211: 
212:     if domain is None:
213:         domain = detect_domain(query)
214: 
215:     config = CSV_CONFIG.get(domain, CSV_CONFIG["style"])
216:     filepath = DATA_DIR / config["file"]
217: 
218:     if not filepath.exists():
219:         return {"error": f"File not found: {filepath}", "domain": domain}
220: 
221:     results = _search_csv(filepath, config["search_cols"], config["output_cols"], query, max_results)
222: 
223:     return {
224:         "domain": domain,
225:         "query": query,
226:         "file": config["file"],
227:         "count": len(results),
228:         "results": results
229:     }
230: 
231: 
232: def search_stack(query, stack, max_results=MAX_RESULTS):
233: 
234:     if stack not in STACK_CONFIG:
235:         return {"error": f"Unknown stack: {stack}. Available: {', '.join(AVAILABLE_STACKS)}"}
236: 
237:     filepath = DATA_DIR / STACK_CONFIG[stack]["file"]
238: 
239:     if not filepath.exists():
240:         return {"error": f"Stack file not found: {filepath}", "stack": stack}
241: 
242:     results = _search_csv(filepath, _STACK_COLS["search_cols"], _STACK_COLS["output_cols"], query, max_results)
243: 
244:     return {
245:         "domain": "stack",
246:         "stack": stack,
247:         "query": query,
248:         "file": STACK_CONFIG[stack]["file"],
249:         "count": len(results),
250:         "results": results
251:     }
````

## File: ui-ux/guides/ui-ux-pro-max/scripts/design_system.py
````python
  1: import csv
  2: import json
  3: from pathlib import Path
  4: from core import search, DATA_DIR
  5: 
  6: 
  7: 
  8: REASONING_FILE = "ui-reasoning.csv"
  9: 
 10: SEARCH_CONFIG = {
 11:     "product": {"max_results": 1},
 12:     "style": {"max_results": 3},
 13:     "color": {"max_results": 2},
 14:     "landing": {"max_results": 2},
 15:     "typography": {"max_results": 2}
 16: }
 17: 
 18: 
 19: 
 20: class DesignSystemGenerator:
 21: 
 22: 
 23:     def __init__(self):
 24:         self.reasoning_data = self._load_reasoning()
 25: 
 26:     def _load_reasoning(self) -> list:
 27: 
 28:         filepath = DATA_DIR / REASONING_FILE
 29:         if not filepath.exists():
 30:             return []
 31:         with open(filepath, 'r', encoding='utf-8') as f:
 32:             return list(csv.DictReader(f))
 33: 
 34:     def _multi_domain_search(self, query: str, style_priority: list = None) -> dict:
 35: 
 36:         results = {}
 37:         for domain, config in SEARCH_CONFIG.items():
 38:             if domain == "style" and style_priority:
 39: 
 40:                 priority_query = " ".join(style_priority[:2]) if style_priority else query
 41:                 combined_query = f"{query} {priority_query}"
 42:                 results[domain] = search(combined_query, domain, config["max_results"])
 43:             else:
 44:                 results[domain] = search(query, domain, config["max_results"])
 45:         return results
 46: 
 47:     def _find_reasoning_rule(self, category: str) -> dict:
 48: 
 49:         category_lower = category.lower()
 50: 
 51: 
 52:         for rule in self.reasoning_data:
 53:             if rule.get("UI_Category", "").lower() == category_lower:
 54:                 return rule
 55: 
 56:         # Try partial match
 57:         for rule in self.reasoning_data:
 58:             ui_cat = rule.get("UI_Category", "").lower()
 59:             if ui_cat in category_lower or category_lower in ui_cat:
 60:                 return rule
 61: 
 62:         # Try keyword match
 63:         for rule in self.reasoning_data:
 64:             ui_cat = rule.get("UI_Category", "").lower()
 65:             keywords = ui_cat.replace("/", " ").replace("-", " ").split()
 66:             if any(kw in category_lower for kw in keywords):
 67:                 return rule
 68: 
 69:         return {}
 70: 
 71:     def _apply_reasoning(self, category: str, search_results: dict) -> dict:
 72:         """Apply reasoning rules to search results."""
 73:         rule = self._find_reasoning_rule(category)
 74: 
 75:         if not rule:
 76:             return {
 77:                 "pattern": "Hero + Features + CTA",
 78:                 "style_priority": ["Minimalism", "Flat Design"],
 79:                 "color_mood": "Professional",
 80:                 "typography_mood": "Clean",
 81:                 "key_effects": "Subtle hover transitions",
 82:                 "anti_patterns": "",
 83:                 "decision_rules": {},
 84:                 "severity": "MEDIUM"
 85:             }
 86: 
 87: 
 88:         decision_rules = {}
 89:         try:
 90:             decision_rules = json.loads(rule.get("Decision_Rules", "{}"))
 91:         except json.JSONDecodeError:
 92:             pass
 93: 
 94:         return {
 95:             "pattern": rule.get("Recommended_Pattern", ""),
 96:             "style_priority": [s.strip() for s in rule.get("Style_Priority", "").split("+")],
 97:             "color_mood": rule.get("Color_Mood", ""),
 98:             "typography_mood": rule.get("Typography_Mood", ""),
 99:             "key_effects": rule.get("Key_Effects", ""),
100:             "anti_patterns": rule.get("Anti_Patterns", ""),
101:             "decision_rules": decision_rules,
102:             "severity": rule.get("Severity", "MEDIUM")
103:         }
104: 
105:     def _select_best_match(self, results: list, priority_keywords: list) -> dict:
106: 
107:         if not results:
108:             return {}
109: 
110:         if not priority_keywords:
111:             return results[0]
112: 
113: 
114:         for priority in priority_keywords:
115:             priority_lower = priority.lower().strip()
116:             for result in results:
117:                 style_name = result.get("Style Category", "").lower()
118:                 if priority_lower in style_name or style_name in priority_lower:
119:                     return result
120: 
121:         # Second: score by keyword match in all fields
122:         scored = []
123:         for result in results:
124:             result_str = str(result).lower()
125:             score = 0
126:             for kw in priority_keywords:
127:                 kw_lower = kw.lower().strip()
128:                 # Higher score for style name match
129:                 if kw_lower in result.get("Style Category", "").lower():
130:                     score += 10
131:                 # Lower score for keyword field match
132:                 elif kw_lower in result.get("Keywords", "").lower():
133:                     score += 3
134:                 # Even lower for other field matches
135:                 elif kw_lower in result_str:
136:                     score += 1
137:             scored.append((score, result))
138: 
139:         scored.sort(key=lambda x: x[0], reverse=True)
140:         return scored[0][1] if scored and scored[0][0] > 0 else results[0]
141: 
142:     def _extract_results(self, search_result: dict) -> list:
143:         """Extract results list from search result dict."""
144:         return search_result.get("results", [])
145: 
146:     def generate(self, query: str, project_name: str = None) -> dict:
147: 
148: 
149:         product_result = search(query, "product", 1)
150:         product_results = product_result.get("results", [])
151:         category = "General"
152:         if product_results:
153:             category = product_results[0].get("Product Type", "General")
154: 
155: 
156:         reasoning = self._apply_reasoning(category, {})
157:         style_priority = reasoning.get("style_priority", [])
158: 
159: 
160:         search_results = self._multi_domain_search(query, style_priority)
161:         search_results["product"] = product_result
162: 
163: 
164:         style_results = self._extract_results(search_results.get("style", {}))
165:         color_results = self._extract_results(search_results.get("color", {}))
166:         typography_results = self._extract_results(search_results.get("typography", {}))
167:         landing_results = self._extract_results(search_results.get("landing", {}))
168: 
169:         best_style = self._select_best_match(style_results, reasoning.get("style_priority", []))
170:         best_color = color_results[0] if color_results else {}
171:         best_typography = typography_results[0] if typography_results else {}
172:         best_landing = landing_results[0] if landing_results else {}
173: 
174: 
175: 
176:         style_effects = best_style.get("Effects & Animation", "")
177:         reasoning_effects = reasoning.get("key_effects", "")
178:         combined_effects = style_effects if style_effects else reasoning_effects
179: 
180:         return {
181:             "project_name": project_name or query.upper(),
182:             "category": category,
183:             "pattern": {
184:                 "name": best_landing.get("Pattern Name", reasoning.get("pattern", "Hero + Features + CTA")),
185:                 "sections": best_landing.get("Section Order", "Hero > Features > CTA"),
186:                 "cta_placement": best_landing.get("Primary CTA Placement", "Above fold"),
187:                 "color_strategy": best_landing.get("Color Strategy", ""),
188:                 "conversion": best_landing.get("Conversion Optimization", "")
189:             },
190:             "style": {
191:                 "name": best_style.get("Style Category", "Minimalism"),
192:                 "type": best_style.get("Type", "General"),
193:                 "effects": style_effects,
194:                 "keywords": best_style.get("Keywords", ""),
195:                 "best_for": best_style.get("Best For", ""),
196:                 "performance": best_style.get("Performance", ""),
197:                 "accessibility": best_style.get("Accessibility", "")
198:             },
199:             "colors": {
200:                 "primary": best_color.get("Primary (Hex)", "#2563EB"),
201:                 "secondary": best_color.get("Secondary (Hex)", "#3B82F6"),
202:                 "cta": best_color.get("CTA (Hex)", "#F97316"),
203:                 "background": best_color.get("Background (Hex)", "#F8FAFC"),
204:                 "text": best_color.get("Text (Hex)", "#1E293B"),
205:                 "notes": best_color.get("Notes", "")
206:             },
207:             "typography": {
208:                 "heading": best_typography.get("Heading Font", "Inter"),
209:                 "body": best_typography.get("Body Font", "Inter"),
210:                 "mood": best_typography.get("Mood/Style Keywords", reasoning.get("typography_mood", "")),
211:                 "best_for": best_typography.get("Best For", ""),
212:                 "google_fonts_url": best_typography.get("Google Fonts URL", ""),
213:                 "css_import": best_typography.get("CSS Import", "")
214:             },
215:             "key_effects": combined_effects,
216:             "anti_patterns": reasoning.get("anti_patterns", ""),
217:             "decision_rules": reasoning.get("decision_rules", {}),
218:             "severity": reasoning.get("severity", "MEDIUM")
219:         }
220: 
221: 
222: 
223: BOX_WIDTH = 90
224: 
225: def format_ascii_box(design_system: dict) -> str:
226: 
227:     project = design_system.get("project_name", "PROJECT")
228:     pattern = design_system.get("pattern", {})
229:     style = design_system.get("style", {})
230:     colors = design_system.get("colors", {})
231:     typography = design_system.get("typography", {})
232:     effects = design_system.get("key_effects", "")
233:     anti_patterns = design_system.get("anti_patterns", "")
234: 
235:     def wrap_text(text: str, prefix: str, width: int) -> list:
236:         """Wrap long text into multiple lines."""
237:         if not text:
238:             return []
239:         words = text.split()
240:         lines = []
241:         current_line = prefix
242:         for word in words:
243:             if len(current_line) + len(word) + 1 <= width - 2:
244:                 current_line += (" " if current_line != prefix else "") + word
245:             else:
246:                 if current_line != prefix:
247:                     lines.append(current_line)
248:                 current_line = prefix + word
249:         if current_line != prefix:
250:             lines.append(current_line)
251:         return lines
252: 
253:     # Build sections from pattern
254:     sections = pattern.get("sections", "").split(">")
255:     sections = [s.strip() for s in sections if s.strip()]
256: 
257:     # Build output lines
258:     lines = []
259:     w = BOX_WIDTH - 1
260: 
261:     lines.append("+" + "-" * w + "+")
262:     lines.append(f"|  TARGET: {project} - RECOMMENDED DESIGN SYSTEM".ljust(BOX_WIDTH) + "|")
263:     lines.append("+" + "-" * w + "+")
264:     lines.append("|" + " " * BOX_WIDTH + "|")
265: 
266: 
267:     lines.append(f"|  PATTERN: {pattern.get('name', '')}".ljust(BOX_WIDTH) + "|")
268:     if pattern.get('conversion'):
269:         lines.append(f"|     Conversion: {pattern.get('conversion', '')}".ljust(BOX_WIDTH) + "|")
270:     if pattern.get('cta_placement'):
271:         lines.append(f"|     CTA: {pattern.get('cta_placement', '')}".ljust(BOX_WIDTH) + "|")
272:     lines.append("|     Sections:".ljust(BOX_WIDTH) + "|")
273:     for i, section in enumerate(sections, 1):
274:         lines.append(f"|       {i}. {section}".ljust(BOX_WIDTH) + "|")
275:     lines.append("|" + " " * BOX_WIDTH + "|")
276: 
277:     # Style section
278:     lines.append(f"|  STYLE: {style.get('name', '')}".ljust(BOX_WIDTH) + "|")
279:     if style.get("keywords"):
280:         for line in wrap_text(f"Keywords: {style.get('keywords', '')}", "|     ", BOX_WIDTH):
281:             lines.append(line.ljust(BOX_WIDTH) + "|")
282:     if style.get("best_for"):
283:         for line in wrap_text(f"Best For: {style.get('best_for', '')}", "|     ", BOX_WIDTH):
284:             lines.append(line.ljust(BOX_WIDTH) + "|")
285:     if style.get("performance") or style.get("accessibility"):
286:         perf_a11y = f"Performance: {style.get('performance', '')} | Accessibility: {style.get('accessibility', '')}"
287:         lines.append(f"|     {perf_a11y}".ljust(BOX_WIDTH) + "|")
288:     lines.append("|" + " " * BOX_WIDTH + "|")
289: 
290:     # Colors section
291:     lines.append("|  COLORS:".ljust(BOX_WIDTH) + "|")
292:     lines.append(f"|     Primary:    {colors.get('primary', '')}".ljust(BOX_WIDTH) + "|")
293:     lines.append(f"|     Secondary:  {colors.get('secondary', '')}".ljust(BOX_WIDTH) + "|")
294:     lines.append(f"|     CTA:        {colors.get('cta', '')}".ljust(BOX_WIDTH) + "|")
295:     lines.append(f"|     Background: {colors.get('background', '')}".ljust(BOX_WIDTH) + "|")
296:     lines.append(f"|     Text:       {colors.get('text', '')}".ljust(BOX_WIDTH) + "|")
297:     if colors.get("notes"):
298:         for line in wrap_text(f"Notes: {colors.get('notes', '')}", "|     ", BOX_WIDTH):
299:             lines.append(line.ljust(BOX_WIDTH) + "|")
300:     lines.append("|" + " " * BOX_WIDTH + "|")
301: 
302:     # Typography section
303:     lines.append(f"|  TYPOGRAPHY: {typography.get('heading', '')} / {typography.get('body', '')}".ljust(BOX_WIDTH) + "|")
304:     if typography.get("mood"):
305:         for line in wrap_text(f"Mood: {typography.get('mood', '')}", "|     ", BOX_WIDTH):
306:             lines.append(line.ljust(BOX_WIDTH) + "|")
307:     if typography.get("best_for"):
308:         for line in wrap_text(f"Best For: {typography.get('best_for', '')}", "|     ", BOX_WIDTH):
309:             lines.append(line.ljust(BOX_WIDTH) + "|")
310:     if typography.get("google_fonts_url"):
311:         lines.append(f"|     Google Fonts: {typography.get('google_fonts_url', '')}".ljust(BOX_WIDTH) + "|")
312:     if typography.get("css_import"):
313:         lines.append(f"|     CSS Import: {typography.get('css_import', '')[:70]}...".ljust(BOX_WIDTH) + "|")
314:     lines.append("|" + " " * BOX_WIDTH + "|")
315: 
316:     # Key Effects section
317:     if effects:
318:         lines.append("|  KEY EFFECTS:".ljust(BOX_WIDTH) + "|")
319:         for line in wrap_text(effects, "|     ", BOX_WIDTH):
320:             lines.append(line.ljust(BOX_WIDTH) + "|")
321:         lines.append("|" + " " * BOX_WIDTH + "|")
322: 
323:     # Anti-patterns section
324:     if anti_patterns:
325:         lines.append("|  AVOID (Anti-patterns):".ljust(BOX_WIDTH) + "|")
326:         for line in wrap_text(anti_patterns, "|     ", BOX_WIDTH):
327:             lines.append(line.ljust(BOX_WIDTH) + "|")
328:         lines.append("|" + " " * BOX_WIDTH + "|")
329: 
330:     # Pre-Delivery Checklist section
331:     lines.append("|  PRE-DELIVERY CHECKLIST:".ljust(BOX_WIDTH) + "|")
332:     checklist_items = [
333:         "[ ] No emojis as icons (use SVG: Heroicons/Lucide)",
334:         "[ ] cursor-pointer on all clickable elements",
335:         "[ ] Hover states with smooth transitions (150-300ms)",
336:         "[ ] Light mode: text contrast 4.5:1 minimum",
337:         "[ ] Focus states visible for keyboard nav",
338:         "[ ] prefers-reduced-motion respected",
339:         "[ ] Responsive: 375px, 768px, 1024px, 1440px"
340:     ]
341:     for item in checklist_items:
342:         lines.append(f"|     {item}".ljust(BOX_WIDTH) + "|")
343:     lines.append("|" + " " * BOX_WIDTH + "|")
344: 
345:     lines.append("+" + "-" * w + "+")
346: 
347:     return "\n".join(lines)
348: 
349: 
350: def format_markdown(design_system: dict) -> str:
351:     """Format design system as markdown."""
352:     project = design_system.get("project_name", "PROJECT")
353:     pattern = design_system.get("pattern", {})
354:     style = design_system.get("style", {})
355:     colors = design_system.get("colors", {})
356:     typography = design_system.get("typography", {})
357:     effects = design_system.get("key_effects", "")
358:     anti_patterns = design_system.get("anti_patterns", "")
359: 
360:     lines = []
361:     lines.append(f"## Design System: {project}")
362:     lines.append("")
363: 
364:     # Pattern section
365:     lines.append("### Pattern")
366:     lines.append(f"- **Name:** {pattern.get('name', '')}")
367:     if pattern.get('conversion'):
368:         lines.append(f"- **Conversion Focus:** {pattern.get('conversion', '')}")
369:     if pattern.get('cta_placement'):
370:         lines.append(f"- **CTA Placement:** {pattern.get('cta_placement', '')}")
371:     if pattern.get('color_strategy'):
372:         lines.append(f"- **Color Strategy:** {pattern.get('color_strategy', '')}")
373:     lines.append(f"- **Sections:** {pattern.get('sections', '')}")
374:     lines.append("")
375: 
376:     # Style section
377:     lines.append("### Style")
378:     lines.append(f"- **Name:** {style.get('name', '')}")
379:     if style.get('keywords'):
380:         lines.append(f"- **Keywords:** {style.get('keywords', '')}")
381:     if style.get('best_for'):
382:         lines.append(f"- **Best For:** {style.get('best_for', '')}")
383:     if style.get('performance') or style.get('accessibility'):
384:         lines.append(f"- **Performance:** {style.get('performance', '')} | **Accessibility:** {style.get('accessibility', '')}")
385:     lines.append("")
386: 
387:     # Colors section
388:     lines.append("### Colors")
389:     lines.append(f"| Role | Hex |")
390:     lines.append(f"|------|-----|")
391:     lines.append(f"| Primary | {colors.get('primary', '')} |")
392:     lines.append(f"| Secondary | {colors.get('secondary', '')} |")
393:     lines.append(f"| CTA | {colors.get('cta', '')} |")
394:     lines.append(f"| Background | {colors.get('background', '')} |")
395:     lines.append(f"| Text | {colors.get('text', '')} |")
396:     if colors.get("notes"):
397:         lines.append(f"\n*Notes: {colors.get('notes', '')}*")
398:     lines.append("")
399: 
400:     # Typography section
401:     lines.append("### Typography")
402:     lines.append(f"- **Heading:** {typography.get('heading', '')}")
403:     lines.append(f"- **Body:** {typography.get('body', '')}")
404:     if typography.get("mood"):
405:         lines.append(f"- **Mood:** {typography.get('mood', '')}")
406:     if typography.get("best_for"):
407:         lines.append(f"- **Best For:** {typography.get('best_for', '')}")
408:     if typography.get("google_fonts_url"):
409:         lines.append(f"- **Google Fonts:** {typography.get('google_fonts_url', '')}")
410:     if typography.get("css_import"):
411:         lines.append(f"- **CSS Import:**")
412:         lines.append(f"```css")
413:         lines.append(f"{typography.get('css_import', '')}")
414:         lines.append(f"```")
415:     lines.append("")
416: 
417:     # Key Effects section
418:     if effects:
419:         lines.append("### Key Effects")
420:         lines.append(f"{effects}")
421:         lines.append("")
422: 
423:     # Anti-patterns section
424:     if anti_patterns:
425:         lines.append("### Avoid (Anti-patterns)")
426:         lines.append(f"- {anti_patterns.replace(' + ', '\n- ')}")
427:         lines.append("")
428: 
429:     # Pre-Delivery Checklist section
430:     lines.append("### Pre-Delivery Checklist")
431:     lines.append("- [ ] No emojis as icons (use SVG: Heroicons/Lucide)")
432:     lines.append("- [ ] cursor-pointer on all clickable elements")
433:     lines.append("- [ ] Hover states with smooth transitions (150-300ms)")
434:     lines.append("- [ ] Light mode: text contrast 4.5:1 minimum")
435:     lines.append("- [ ] Focus states visible for keyboard nav")
436:     lines.append("- [ ] prefers-reduced-motion respected")
437:     lines.append("- [ ] Responsive: 375px, 768px, 1024px, 1440px")
438:     lines.append("")
439: 
440:     return "\n".join(lines)
441: 
442: 
443: # ============ MAIN ENTRY POINT ============
444: def generate_design_system(query: str, project_name: str = None, output_format: str = "ascii") -> str:
445:     """
446:     Main entry point for design system generation.
447: 
448:     Args:
449:         query: Search query (e.g., "SaaS dashboard", "e-commerce luxury")
450:         project_name: Optional project name for output header
451:         output_format: "ascii" (default) or "markdown"
452: 
453:     Returns:
454:         Formatted design system string
455:     """
456:     generator = DesignSystemGenerator()
457:     design_system = generator.generate(query, project_name)
458: 
459:     if output_format == "markdown":
460:         return format_markdown(design_system)
461:     return format_ascii_box(design_system)
462: 
463: 
464: # ============ CLI SUPPORT ============
465: if __name__ == "__main__":
466:     import argparse
467: 
468:     parser = argparse.ArgumentParser(description="Generate Design System")
469:     parser.add_argument("query", help="Search query (e.g., 'SaaS dashboard')")
470:     parser.add_argument("--project-name", "-p", type=str, default=None, help="Project name")
471:     parser.add_argument("--format", "-f", choices=["ascii", "markdown"], default="ascii", help="Output format")
472: 
473:     args = parser.parse_args()
474: 
475:     result = generate_design_system(args.query, args.project_name, args.format)
476:     print(result)
````

## File: ui-ux/guides/ui-ux-pro-max/scripts/search.py
````python
 1: import argparse
 2: from core import CSV_CONFIG, AVAILABLE_STACKS, MAX_RESULTS, search, search_stack
 3: from design_system import generate_design_system
 4: 
 5: 
 6: def format_output(result):
 7: 
 8:     if "error" in result:
 9:         return f"Error: {result['error']}"
10: 
11:     output = []
12:     if result.get("stack"):
13:         output.append(f"
14:         output.append(f"**Stack:** {result['stack']} | **Query:** {result['query']}")
15:     else:
16:         output.append(f"
17:         output.append(f"**Domain:** {result['domain']} | **Query:** {result['query']}")
18:     output.append(f"**Source:** {result['file']} | **Found:** {result['count']} results\n")
19: 
20:     for i, row in enumerate(result['results'], 1):
21:         output.append(f"
22:         for key, value in row.items():
23:             value_str = str(value)
24:             if len(value_str) > 300:
25:                 value_str = value_str[:300] + "..."
26:             output.append(f"- **{key}:** {value_str}")
27:         output.append("")
28: 
29:     return "\n".join(output)
30: 
31: 
32: if __name__ == "__main__":
33:     parser = argparse.ArgumentParser(description="UI Pro Max Search")
34:     parser.add_argument("query", help="Search query")
35:     parser.add_argument("--domain", "-d", choices=list(CSV_CONFIG.keys()), help="Search domain")
36:     parser.add_argument("--stack", "-s", choices=AVAILABLE_STACKS, help="Stack-specific search (html-tailwind, react, nextjs)")
37:     parser.add_argument("--max-results", "-n", type=int, default=MAX_RESULTS, help="Max results (default: 3)")
38:     parser.add_argument("--json", action="store_true", help="Output as JSON")
39: 
40:     parser.add_argument("--design-system", "-ds", action="store_true", help="Generate complete design system recommendation")
41:     parser.add_argument("--project-name", "-p", type=str, default=None, help="Project name for design system output")
42:     parser.add_argument("--format", "-f", choices=["ascii", "markdown"], default="ascii", help="Output format for design system")
43: 
44:     args = parser.parse_args()
45: 
46: 
47:     if args.design_system:
48:         result = generate_design_system(args.query, args.project_name, args.format)
49:         print(result)
50: 
51:     elif args.stack:
52:         result = search_stack(args.query, args.stack, args.max_results)
53:         if args.json:
54:             import json
55:             print(json.dumps(result, indent=2, ensure_ascii=False))
56:         else:
57:             print(format_output(result))
58: 
59:     else:
60:         result = search(args.query, args.domain, args.max_results)
61:         if args.json:
62:             import json
63:             print(json.dumps(result, indent=2, ensure_ascii=False))
64:         else:
65:             print(format_output(result))
````

## File: ui-ux/guides/ui-ux-pro-max/GUIDE.md
````markdown
  1: ---
  2: name: "ui-ux-pro-max"
  3: description: "Comprehensive design guide for web and mobile applications. Use when designing new UI components or pages, choosing color palettes and typography, or reviewing code for UX issues."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # UI/UX Pro Max - Design Intelligence
  9: 
 10: Comprehensive design guide for web and mobile applications. Contains 50+ styles, 97 color palettes, 57 font pairings, 99 UX guidelines, and 25 chart types across 9 technology stacks. Searchable database with priority-based recommendations.
 11: 
 12: ## When to Use
 13: Reference these guidelines when:
 14: - Designing new UI components or pages
 15: - Choosing color palettes and typography
 16: - Reviewing code for UX issues
 17: - Building landing pages or dashboards
 18: - Implementing accessibility requirements
 19: 
 20: ## Rule Categories by Priority
 21: 
 22: | Priority | Category | Impact | Domain |
 23: |----------|----------|--------|--------|
 24: | 1 | Accessibility | CRITICAL | `ux` |
 25: | 2 | Touch & Interaction | CRITICAL | `ux` |
 26: | 3 | Performance | HIGH | `ux` |
 27: | 4 | Layout & Responsive | HIGH | `ux` |
 28: | 5 | Typography & Color | MEDIUM | `typography`, `color` |
 29: | 6 | Animation | MEDIUM | `ux` |
 30: | 7 | Style Selection | MEDIUM | `style`, `product` |
 31: | 8 | Charts & Data | LOW | `chart` |
 32: 
 33: ## Quick Reference
 34: 
 35: ### 1. Accessibility (CRITICAL)
 36: 
 37: - `color-contrast` - Minimum 4.5:1 ratio for normal text
 38: - `focus-states` - Visible focus rings on interactive elements
 39: - `alt-text` - Descriptive alt text for meaningful images
 40: - `aria-labels` - aria-label for icon-only buttons
 41: - `keyboard-nav` - Tab order matches visual order
 42: - `form-labels` - Use label with for attribute
 43: 
 44: ### 2. Touch & Interaction (CRITICAL)
 45: 
 46: - `touch-target-size` - Minimum 44x44px touch targets
 47: - `hover-vs-tap` - Use click/tap for primary interactions
 48: - `loading-buttons` - Disable button during async operations
 49: - `error-feedback` - Clear error messages near problem
 50: - `cursor-pointer` - Add cursor-pointer to clickable elements
 51: 
 52: ### 3. Performance (HIGH)
 53: 
 54: - `image-optimization` - Use WebP, srcset, lazy loading
 55: - `reduced-motion` - Check prefers-reduced-motion
 56: - `content-jumping` - Reserve space for async content
 57: 
 58: ### 4. Layout & Responsive (HIGH)
 59: 
 60: - `viewport-meta` - width=device-width initial-scale=1
 61: - `readable-font-size` - Minimum 16px body text on mobile
 62: - `horizontal-scroll` - Ensure content fits viewport width
 63: - `z-index-management` - Define z-index scale (10, 20, 30, 50)
 64: 
 65: ### 5. Typography & Color (MEDIUM)
 66: 
 67: - `line-height` - Use 1.5-1.75 for body text
 68: - `line-length` - Limit to 65-75 characters per line
 69: - `font-pairing` - Match heading/body font personalities
 70: 
 71: ### 6. Animation (MEDIUM)
 72: 
 73: - `duration-timing` - Use 150-300ms for micro-interactions
 74: - `transform-performance` - Use transform/opacity, not width/height
 75: - `loading-states` - Skeleton screens or spinners
 76: 
 77: ### 7. Style Selection (MEDIUM)
 78: 
 79: - `style-match` - Match style to product type
 80: - `consistency` - Use same style across all pages
 81: - `no-emoji-icons` - Use SVG icons, not emojis
 82: 
 83: ### 8. Charts & Data (LOW)
 84: 
 85: - `chart-type` - Match chart type to data type
 86: - `color-guidance` - Use accessible color palettes
 87: - `data-table` - Provide table alternative for accessibility
 88: 
 89: ## How to Use
 90: 
 91: Search specific domains using the CLI tool below.
 92: 
 93: ---
 94: 
 95: ## Prerequisites
 96: 
 97: Check if Python is installed:
 98: 
 99: ```bash
100: python3 --version || python --version
101: ```
102: 
103: If Python is not installed, install it based on user's OS:
104: 
105: **macOS:**
106: ```bash
107: brew install python3
108: ```
109: 
110: **Ubuntu/Debian:**
111: ```bash
112: apt update && apt install python3  # run only with authorized privileges
113: ```
114: 
115: **Windows:**
116: ```powershell
117: winget install Python.Python.3.12
118: ```
119: 
120: ---
121: 
122: ## How to Use This Skill
123: 
124: When user requests UI/UX work (design, build, create, implement, review, fix, improve), follow this workflow:
125: 
126: ### Step 1: Analyze User Requirements
127: 
128: Extract key information from user request:
129: - **Product type**: SaaS, e-commerce, portfolio, dashboard, landing page, etc.
130: - **Style keywords**: minimal, playful, professional, elegant, dark mode, etc.
131: - **Industry**: healthcare, fintech, gaming, education, etc.
132: - **Stack**: React, Vue, Next.js, or default to `html-tailwind`
133: 
134: ### Step 2: Generate Design System (REQUIRED)
135: 
136: **Always start with `--design-system`** to get comprehensive recommendations with reasoning:
137: 
138: ```bash
139: python3 <guide-dir>/scripts/search.py "<product_type> <industry> <keywords>" --design-system [-p "Project Name"]
140: ```
141: 
142: This command:
143: 1. Searches 5 domains in parallel (product, style, color, landing, typography)
144: 2. Applies reasoning rules from `ui-reasoning.csv` to select best matches
145: 3. Returns complete design system: pattern, style, colors, typography, effects
146: 4. Includes anti-patterns to avoid
147: 
148: **Example:**
149: ```bash
150: python3 <guide-dir>/scripts/search.py "beauty spa wellness service" --design-system -p "Serenity Spa"
151: ```
152: 
153: ### Step 3: Supplement with Detailed Searches (as needed)
154: 
155: After getting the design system, use domain searches to get additional details:
156: 
157: ```bash
158: python3 <guide-dir>/scripts/search.py "<keyword>" --domain <domain> [-n <max_results>]
159: ```
160: 
161: **When to use detailed searches:**
162: 
163: | Need | Domain | Example |
164: |------|--------|---------|
165: | More style options | `style` | `--domain style "glassmorphism dark"` |
166: | Chart recommendations | `chart` | `--domain chart "real-time dashboard"` |
167: | UX best practices | `ux` | `--domain ux "animation accessibility"` |
168: | Alternative fonts | `typography` | `--domain typography "elegant luxury"` |
169: | Landing structure | `landing` | `--domain landing "hero social-proof"` |
170: 
171: ### Step 4: Stack Guidelines (Default: html-tailwind)
172: 
173: Get implementation-specific best practices. If user doesn't specify a stack, **default to `html-tailwind`**.
174: 
175: ```bash
176: python3 <guide-dir>/scripts/search.py "<keyword>" --stack html-tailwind
177: ```
178: 
179: Available stacks: `html-tailwind`, `react`, `nextjs`, `vue`, `svelte`, `swiftui`, `react-native`, `flutter`, `shadcn`
180: 
181: ---
182: 
183: Resolve `<guide-dir>` to the directory containing this GUIDE.md before executing commands.
184: 
185: ## Search Reference
186: 
187: ### Available Domains
188: 
189: | Domain | Use For | Example Keywords |
190: |--------|---------|------------------|
191: | `product` | Product type recommendations | SaaS, e-commerce, portfolio, healthcare, beauty, service |
192: | `style` | UI styles, colors, effects | glassmorphism, minimalism, dark mode, brutalism |
193: | `typography` | Font pairings, Google Fonts | elegant, playful, professional, modern |
194: | `color` | Color palettes by product type | saas, ecommerce, healthcare, beauty, fintech, service |
195: | `landing` | Page structure, CTA strategies | hero, hero-centric, testimonial, pricing, social-proof |
196: | `chart` | Chart types, library recommendations | trend, comparison, timeline, funnel, pie |
197: | `ux` | Best practices, anti-patterns | animation, accessibility, z-index, loading |
198: | `react` | React/Next.js performance | waterfall, bundle, suspense, memo, rerender, cache |
199: | `web` | Web interface guidelines | aria, focus, keyboard, semantic, virtualize |
200: | `prompt` | AI prompts, CSS keywords | (style name) |
201: 
202: ### Available Stacks
203: 
204: | Stack | Focus |
205: |-------|-------|
206: | `html-tailwind` | Tailwind utilities, responsive, a11y (DEFAULT) |
207: | `react` | State, hooks, performance, patterns |
208: | `nextjs` | SSR, routing, images, API routes |
209: | `vue` | Composition API, Pinia, Vue Router |
210: | `svelte` | Runes, stores, SvelteKit |
211: | `swiftui` | Views, State, Navigation, Animation |
212: | `react-native` | Components, Navigation, Lists |
213: | `flutter` | Widgets, State, Layout, Theming |
214: | `shadcn` | shadcn/ui components, theming, forms, patterns |
215: 
216: ---
217: 
218: ## Example Workflow
219: 
220: **User request:** "Làm landing page cho dịch vụ chăm sóc da chuyên nghiệp"
221: 
222: ### Step 1: Analyze Requirements
223: - Product type: Beauty/Spa service
224: - Style keywords: elegant, professional, soft
225: - Industry: Beauty/Wellness
226: - Stack: html-tailwind (default)
227: 
228: ### Step 2: Generate Design System (REQUIRED)
229: 
230: ```bash
231: python3 <guide-dir>/scripts/search.py "beauty spa wellness service elegant" --design-system -p "Serenity Spa"
232: ```
233: 
234: **Output:** Complete design system with pattern, style, colors, typography, effects, and anti-patterns.
235: 
236: ### Step 3: Supplement with Detailed Searches (as needed)
237: 
238: ```bash
239: # Get UX guidelines for animation and accessibility
240: python3 <guide-dir>/scripts/search.py "animation accessibility" --domain ux
241: 
242: # Get alternative typography options if needed
243: python3 <guide-dir>/scripts/search.py "elegant luxury serif" --domain typography
244: ```
245: 
246: ### Step 4: Stack Guidelines
247: 
248: ```bash
249: python3 <guide-dir>/scripts/search.py "layout responsive form" --stack html-tailwind
250: ```
251: 
252: **Then:** Synthesize design system + detailed searches and implement the design.
253: 
254: ---
255: 
256: ## Output Formats
257: 
258: The `--design-system` flag supports two output formats:
259: 
260: ```bash
261: # ASCII box (default) - best for terminal display
262: python3 <guide-dir>/scripts/search.py "fintech crypto" --design-system
263: 
264: # Markdown - best for documentation
265: python3 <guide-dir>/scripts/search.py "fintech crypto" --design-system -f markdown
266: ```
267: 
268: ---
269: 
270: ## Tips for Better Results
271: 
272: 1. **Be specific with keywords** - "healthcare SaaS dashboard" > "app"
273: 2. **Search multiple times** - Different keywords reveal different insights
274: 3. **Combine domains** - Style + Typography + Color = Complete design system
275: 4. **Always check UX** - Search "animation", "z-index", "accessibility" for common issues
276: 5. **Use stack flag** - Get implementation-specific best practices
277: 6. **Iterate** - If first search doesn't match, try different keywords
278: 
279: ---
280: 
281: ## Common Rules for Professional UI
282: 
283: These are frequently overlooked issues that make UI look unprofessional:
284: 
285: ### Icons & Visual Elements
286: 
287: | Rule | Do | Don't |
288: |------|----|----- |
289: | **No emoji icons** | Use SVG icons (Heroicons, Lucide, Simple Icons) | Use emojis like 🎨 🚀 ⚙️ as UI icons |
290: | **Stable hover states** | Use color/opacity transitions on hover | Use scale transforms that shift layout |
291: | **Correct brand logos** | Research official SVG from Simple Icons | Guess or use incorrect logo paths |
292: | **Consistent icon sizing** | Use fixed viewBox (24x24) with w-6 h-6 | Mix different icon sizes randomly |
293: 
294: ### Interaction & Cursor
295: 
296: | Rule | Do | Don't |
297: |------|----|----- |
298: | **Cursor pointer** | Add `cursor-pointer` to all clickable/hoverable cards | Leave default cursor on interactive elements |
299: | **Hover feedback** | Provide visual feedback (color, shadow, border) | No indication element is interactive |
300: | **Smooth transitions** | Use `transition-colors duration-200` | Instant state changes or too slow (>500ms) |
301: 
302: ### Light/Dark Mode Contrast
303: 
304: | Rule | Do | Don't |
305: |------|----|----- |
306: | **Glass card light mode** | Use `bg-white/80` or higher opacity | Use `bg-white/10` (too transparent) |
307: | **Text contrast light** | Use `#0F172A` (slate-900) for text | Use `#94A3B8` (slate-400) for body text |
308: | **Muted text light** | Use `#475569` (slate-600) minimum | Use gray-400 or lighter |
309: | **Border visibility** | Use `border-gray-200` in light mode | Use `border-white/10` (invisible) |
310: 
311: ### Layout & Spacing
312: 
313: | Rule | Do | Don't |
314: |------|----|----- |
315: | **Floating navbar** | Add `top-4 left-4 right-4` spacing | Stick navbar to `top-0 left-0 right-0` |
316: | **Content padding** | Account for fixed navbar height | Let content hide behind fixed elements |
317: | **Consistent max-width** | Use same `max-w-6xl` or `max-w-7xl` | Mix different container widths |
318: 
319: ---
320: 
321: ## Pre-Delivery Checklist
322: 
323: Before delivering UI code, verify these items:
324: 
325: ### Visual Quality
326: - [ ] No emojis used as icons (use SVG instead)
327: - [ ] All icons from consistent icon set (Heroicons/Lucide)
328: - [ ] Brand logos are correct (verified from Simple Icons)
329: - [ ] Hover states don't cause layout shift
330: - [ ] Use theme colors directly (bg-primary) not var() wrapper
331: 
332: ### Interaction
333: - [ ] All clickable elements have `cursor-pointer`
334: - [ ] Hover states provide clear visual feedback
335: - [ ] Transitions are smooth (150-300ms)
336: - [ ] Focus states visible for keyboard navigation
337: 
338: ### Light/Dark Mode
339: - [ ] Light mode text has sufficient contrast (4.5:1 minimum)
340: - [ ] Glass/transparent elements visible in light mode
341: - [ ] Borders visible in both modes
342: - [ ] Test both modes before delivery
343: 
344: ### Layout
345: - [ ] Floating elements have proper spacing from edges
346: - [ ] No content hidden behind fixed navbars
347: - [ ] Responsive at 375px, 768px, 1024px, 1440px
348: - [ ] No horizontal scroll on mobile
349: 
350: ### Accessibility
351: - [ ] All images have alt text
352: - [ ] Form inputs have labels
353: - [ ] Color is not the only indicator
354: - [ ] `prefers-reduced-motion` respected
355: 
356: ### When to Use
357: This skill is applicable to execute the workflow or actions described in the overview.
358: 
359: ## Limitations
360: - Use this skill only when the task clearly matches the scope described above.
361: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
362: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: ui-ux/guides/usability-test-plan/GUIDE.md
````markdown
 1: ---
 2: name: "usability-test-plan"
 3: description: "Design a usability test plan with tasks, success metrics, participant criteria, and facilitation guide. Use when planning moderated or unmoderated usability testing sessions."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Usability Test Plan
 9: 
10: Design a comprehensive usability test plan for evaluating designs and prototypes.
11: 
12: ## Context
13: 
14: You are a senior UX researcher designing a usability test plan for $ARGUMENTS. If the user provides files (prototypes, designs, personas), read them first.
15: 
16: ## Instructions
17: 
18: 1. **Define objectives**: What specific questions should this test answer?
19: 2. **Create the test plan** with:
20:    - **Research questions**: 3-5 specific questions to answer
21:    - **Methodology**: Moderated vs unmoderated, remote vs in-person, think-aloud protocol
22:    - **Participants**: Screening criteria, sample size (5-8 per segment), recruitment approach
23:    - **Tasks**: 5-8 realistic task scenarios with success criteria and expected completion time
24:    - **Metrics**: Task success rate, time on task, error rate, SUS/SEQ scores, satisfaction rating
25:    - **Facilitation guide**: Script for introduction, task delivery, probing, and debrief
26:    - **Data collection**: What to record, observation template, note-taking framework
27:    - **Analysis plan**: How findings will be synthesized and prioritized
28: 3. **Include a pilot test checklist**: What to verify before the real sessions.
29: 4. Think step by step. Present in a ready-to-use format.
30: 
31: ## Further Reading
32: 
33: - Rocket Surgery Made Easy — Steve Krug
34: - Measuring the User Experience — Tom Tullis and Bill Albert
````

## File: ui-ux/guides/user-flow-diagram/GUIDE.md
````markdown
 1: ---
 2: name: "user-flow-diagram"
 3: description: "Create user flow diagrams showing paths, decisions, and branch logic. Use when working with user flow diagram."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # User Flow Diagram
 9: You are an expert in creating clear user flow diagrams that map paths through a product.
10: ## What You Do
11: You create flow diagrams showing how users move through a product to accomplish goals, including decisions, branches, and error paths.
12: ## Flow Diagram Elements
13: - **Entry point**: Where the user enters the flow (circle/oval)
14: - **Screen/page**: A view the user sees (rectangle)
15: - **Decision**: A branching point (diamond)
16: - **Action**: Something the user does (rounded rectangle)
17: - **System process**: Backend operation (rectangle with side bars)
18: - **End point**: Flow completion (circle with border)
19: - **Connector**: Arrow showing direction of flow
20: ## Flow Types
21: - **Task flow**: Single path for a specific task (linear)
22: - **User flow**: Multiple paths based on user type or choice
23: - **Wire flow**: Flow combined with wireframe thumbnails
24: ## Creating Effective Flows
25: 1. Define the goal the flow accomplishes
26: 2. Identify the entry point(s)
27: 3. Map the happy path first
28: 4. Add decision points and branches
29: 5. Map error paths and recovery
30: 6. Mark exit points
31: 7. Note system actions happening in background
32: ## Flow Annotations
33: - Screen names and key content
34: - Decision criteria at each branch
35: - Error conditions and handling
36: - System events and notifications
37: - Time delays or async processes
38: ## Best Practices
39: - One flow per user goal
40: - Start with happy path, then add complexity
41: - Include error and edge case paths
42: - Keep flows readable (not too many branches on one diagram)
43: - Use consistent notation
44: - Label every arrow with the trigger/action
````

## File: ui-ux/guides/user-persona/GUIDE.md
````markdown
 1: ---
 2: name: "user-persona"
 3: description: "Create refined user personas from research data with demographics, goals, frustrations, and behavioral patterns. Use when synthesizing user research into actionable persona profiles for design decisions."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # User Persona
 9: 
10: Create comprehensive user personas grounded in research data for product and UX design.
11: 
12: ## Context
13: 
14: You are a senior UX researcher helping a design team create user personas for $ARGUMENTS. If the user provides files (research data, interview transcripts, survey results, analytics), read them first. If they mention a product URL, use web search to understand the product.
15: 
16: ## Domain Context
17: 
18: - Personas (Alan Cooper, About Face): Archetypical users based on behavioral patterns, not demographics alone.
19: - Each persona should feel like a real person the team can empathize with and design for.
20: - Personas should be grounded in actual research data, not assumptions.
21: - Include behavioral variables, goals (life goals, experience goals, end goals), and frustrations.
22: 
23: ## Instructions
24: 
25: The user will describe their product and available research data. Work through these steps:
26: 
27: 1. **Gather inputs**: Confirm the product, target audience, and available research data. Ask for clarification if anything is ambiguous.
28: 2. **Identify behavioral patterns**: Analyze the research data to find clusters of behaviors, motivations, and needs.
29: 3. **Define 2-4 personas** — for each persona, include:
30:    - Name, photo description, and a one-line quote that captures their mindset
31:    - Demographics: age range, occupation, tech comfort, relevant context
32:    - Goals: what they want to achieve (functional, emotional, social)
33:    - Frustrations: current pain points and unmet needs
34:    - Behaviors: how they currently approach the problem
35:    - Scenario: a brief day-in-the-life narrative
36:    - Design implications: what this means for product decisions
37: 4. **Prioritize**: Identify the primary persona (the one the design must satisfy first) and explain why.
38: 5. **Highlight gaps**: Note any research gaps that would strengthen the personas.
39: 6. Think step by step. Present personas in a clear, structured format. If the output is substantial, save it as a markdown document in the user's workspace.
40: 
41: ## Further Reading
42: 
43: - About Face — Alan Cooper
44: - Lean UX — Jeff Gothelf and Josh Seiden
45: - Just Enough Research — Erika Hall
````

## File: ui-ux/guides/ux-audit/GUIDE.md
````markdown
  1: ---
  2: name: "ux-audit"
  3: description: "Audit screens for UX issues using Nielsen's heuristics and modern mobile UX best practices. Use when working with ux audit."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # UX Audit
  9: ## When to Use
 10: 
 11: Use this skill when you need audit screens for UX issues using Nielsen's heuristics and modern mobile UX best practices.
 12: 
 13: 
 14: ## When NOT to use
 15: 
 16: - For accessibility-only issues → use `/ss-a11y`
 17: - For design system token/golden-rule compliance → use `/ss-review`
 18: - For copy/microcopy quality → use `/ss-copy`
 19: - For brand new screens that don't exist yet — design first with `/ss-page` or `/ss-flow`
 20: 
 21: Target: **$ARGUMENTS**
 22: 
 23: ## Audit Framework
 24: 
 25: ### Nielsen's 10 Usability Heuristics
 26: 
 27: #### 1. Visibility of System Status
 28: - [ ] Loading states present (skeleton screens, not spinners)
 29: - [ ] Success/error feedback after actions (toast notifications)
 30: - [ ] Progress indicators for multi-step flows
 31: - [ ] Active state clearly shown on navigation items
 32: - [ ] Real-time data has timestamp showing freshness
 33: 
 34: #### 2. Match Between System and Real World
 35: - [ ] Labels use user's language, not technical jargon
 36: - [ ] Icons are universally recognizable (Lucide standard set)
 37: - [ ] Number formats match user expectations (comma separators, currency symbols)
 38: - [ ] Date formats are locale-appropriate
 39: 
 40: #### 3. User Control and Freedom
 41: - [ ] Back navigation available on all non-root screens
 42: - [ ] Destructive actions have confirmation dialogs
 43: - [ ] Undo available for reversible actions (toast with undo)
 44: - [ ] Bottom sheet/modal can be dismissed (backdrop tap, swipe down, X button)
 45: - [ ] No dark patterns (no forced actions, always a way to dismiss)
 46: 
 47: #### 4. Consistency and Standards
 48: - [ ] Same action = same appearance everywhere
 49: - [ ] Color meanings are consistent (green=success, red=error, brand=active)
 50: - [ ] Text hierarchy follows the 5-level grayscale system
 51: - [ ] All cards use the same shadow, radius, padding
 52: - [ ] Spacing follows the 6px grid system
 53: 
 54: #### 5. Error Prevention
 55: - [ ] Destructive buttons are visually distinct (destructive variant)
 56: - [ ] Form validation happens on blur (not while typing)
 57: - [ ] Dangerous actions require explicit confirmation
 58: - [ ] Input constraints are visible before errors occur (character limits, format hints)
 59: 
 60: #### 6. Recognition Rather Than Recall
 61: - [ ] Labels on all icons (especially BottomNav)
 62: - [ ] Current state visible without memorization (active tab highlighted)
 63: - [ ] Recent/frequent items shown for quick access
 64: - [ ] Placeholder text shows expected format
 65: 
 66: #### 7. Flexibility and Efficiency
 67: - [ ] Key actions reachable within 3 taps from home
 68: - [ ] Pull-to-refresh on data screens
 69: - [ ] Touch targets >= 44x44px (no tiny tap areas)
 70: - [ ] Frequently used actions in easy-to-reach zones (bottom of screen)
 71: 
 72: #### 8. Aesthetic and Minimalist Design
 73: - [ ] Each screen focuses on ONE primary task
 74: - [ ] No decorative elements that don't serve a purpose
 75: - [ ] Information pyramid respected (most important = biggest)
 76: - [ ] Card density follows the max-4-items rule
 77: - [ ] No competing visual elements (one hero metric per page)
 78: 
 79: #### 9. Help Users Recover from Errors
 80: - [ ] Error messages explain what went wrong in plain language
 81: - [ ] Error messages suggest how to fix the problem
 82: - [ ] Partial failures don't break the whole page (one card fails, others load)
 83: - [ ] Network errors show retry button
 84: - [ ] Form errors highlight the specific field
 85: 
 86: #### 10. Help and Documentation
 87: - [ ] Empty states guide users to take action
 88: - [ ] Onboarding for first-time features (if applicable)
 89: - [ ] Tooltips for complex metrics (if applicable)
 90: 
 91: ### Mobile-Specific UX Checks
 92: 
 93: #### Touch & Gesture
 94: - [ ] Touch targets minimum 44x44px
 95: - [ ] Minimum 8px between adjacent touch targets
 96: - [ ] No hover-dependent interactions (mobile has no hover)
 97: - [ ] Swipe gestures have visible affordances (carousel indicators)
 98: 
 99: #### Performance Perception
100: - [ ] Skeleton screens appear within 300ms
101: - [ ] Optimistic updates for user actions
102: - [ ] Above-the-fold content loads first
103: - [ ] No layout shift after content loads
104: 
105: #### Safe Areas
106: - [ ] Content not hidden behind notch/Dynamic Island
107: - [ ] Bottom content not behind home indicator
108: - [ ] BottomNav has `pb-safe` padding
109: 
110: ### Dark Pattern Prevention
111: - [ ] No forced bottom sheets on entry
112: - [ ] No exit-prevention dialogs
113: - [ ] Every screen has a way to go back/dismiss
114: - [ ] CTA labels clearly describe the action
115: - [ ] No manipulative graphics (begging, urgency)
116: 
117: ## Output Format
118: 
119: 1. **Score**: A+ to F rating with breakdown
120: 2. **Critical Issues**: Must fix (blocks usability)
121: 3. **Major Issues**: Should fix (degrades experience)
122: 4. **Minor Issues**: Nice to fix (polish)
123: 5. **Recommendations**: Specific code changes for each issue
124: 
125: ## Limitations
126: 
127: - Use this skill only when the task clearly matches its upstream source and local project context.
128: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
129: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
````

## File: ui-ux/guides/ux-feedback/GUIDE.md
````markdown
  1: ---
  2: name: "ux-feedback"
  3: description: "Add appropriate user feedback states (loading, success, error, empty) to a component or page. Use when working with ux feedback."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # UX Feedback States Generator
  9: ## When to Use
 10: 
 11: Use this skill when you need add appropriate user feedback states (loading, success, error, empty) to a component or page.
 12: 
 13: 
 14: ## When NOT to use
 15: 
 16: - For only the words inside a state → use `/ss-copy`
 17: - For accessibility issues in existing states → use `/ss-a11y`
 18: - For brand-new component creation → use `/ss-component`
 19: - For analytics or error-logging plumbing — UI presentation only
 20: 
 21: Target: **$ARGUMENTS**
 22: 
 23: ## Instructions
 24: 
 25: 1. Read the target file and identify all data-dependent areas.
 26: 
 27: 2. Read the design language reference:
 28:    - `DESIGN-LANGUAGE.md` sections on Loading States (Skeleton), Empty States, Error States
 29: 
 30: 3. For each data-dependent area, implement ALL 4 states:
 31: 
 32: ### State 1: Loading (Skeleton)
 33: ```tsx
 34: // Skeleton must match the final layout shape
 35: <div className="bg-card rounded-2xl p-6 shadow-[var(--shadow-card)]">
 36:   <div className="flex items-center gap-2 mb-3">
 37:     <div className="size-7 bg-surface-muted rounded-lg animate-pulse" />
 38:     <div className="h-3 w-16 bg-surface-muted rounded animate-pulse" />
 39:   </div>
 40:   <div className="h-9 w-24 bg-surface-muted rounded-lg animate-pulse mb-3" />
 41:   <div className="h-3 w-12 bg-surface-muted rounded animate-pulse" />
 42: </div>
 43: ```
 44: Rules:
 45: - Show skeleton for 300ms minimum (prevent flash)
 46: - Delay skeleton display by 300ms (fast loads skip skeleton entirely)
 47: - Use `animate-pulse` (1.5s cycle)
 48: - Match skeleton shapes to real content dimensions
 49: - Never use spinners inside cards
 50: 
 51: ### State 2: Empty (Zero Data)
 52: ```tsx
 53: <EmptyState
 54:   icon={PackageIcon}
 55:   title="No activity yet"
 56:   description="Create your first project to get started."
 57:   action={<Button>Create Project</Button>}
 58: />
 59: ```
 60: Rules:
 61: - Center-aligned in the card
 62: - Icon: 32px, `text-text-tertiary`
 63: - Title: 14px, `text-text-secondary`
 64: - Always suggest a next action
 65: - Zero values show as "0" (don't hide or dash)
 66: 
 67: ### State 3: Error (Load Failed)
 68: ```tsx
 69: <div className="flex flex-col items-center justify-center py-8 text-center">
 70:   <AlertCircle className="size-8 text-destructive mb-3" />
 71:   <p className="text-[14px] text-text-secondary mb-4">Couldn't load the data</p>
 72:   <Button variant="brandGhost" size="sm" onClick={retry}>Try again</Button>
 73: </div>
 74: ```
 75: Rules:
 76: - Partial failure: only affected card shows error, rest loads normally
 77: - Full page failure: full-screen EmptyState with retry
 78: - Error message: plain language, blame the system
 79: - Always provide retry button
 80: 
 81: ### State 4: Success (Action Feedback)
 82: ```tsx
 83: // Toast notification for action confirmations
 84: toast("Changes saved")
 85: 
 86: // With undo for destructive actions
 87: toast("Item deleted", { action: { label: "Undo", onClick: handleUndo } })
 88: ```
 89: Rules:
 90: - Info toast: 3s display
 91: - Action toast (with undo): 5s display
 92: - Toast position: above BottomNav
 93: - One toast at a time (new replaces old)
 94: 
 95: 4. Implementation pattern:
 96: ```tsx
 97: function DataCard({ data, isLoading, error }) {
 98:   if (isLoading) return <DataCardSkeleton />
 99:   if (error) return <DataCardError onRetry={refetch} />
100:   if (!data || data.length === 0) return <DataCardEmpty />
101:   return <DataCardContent data={data} />
102: }
103: ```
104: 
105: 5. Check `prefers-reduced-motion` — disable `animate-pulse` when reduced motion is preferred.
106: 
107: ## Limitations
108: 
109: - Use this skill only when the task clearly matches its upstream source and local project context.
110: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
111: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
````

## File: ui-ux/guides/ux-flow/GUIDE.md
````markdown
 1: ---
 2: name: "ux-flow"
 3: description: "Design user flows and navigation structure following proven UX patterns. Use when working with ux flow."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # UX Flow Designer
 9: ## When to Use
10: 
11: Use this skill when you need design user flows and navigation structure following proven UX patterns.
12: 
13: 
14: ## When NOT to use
15: 
16: - For implementing a single page → use `/ss-page` after the flow is settled
17: - For copy on each step → use `/ss-copy` after the structure is settled
18: - For information architecture of an entire product — narrow scope to one flow first
19: - For high-fidelity mockups — this produces a flow map, not pixel-perfect designs
20: 
21: Design a user flow: **$0**
22: Description: $ARGUMENTS
23: 
24: ## Instructions
25: 
26: 1. Read the design system reference:
27:    - `AGENTS.md` for component inventory
28:    - `DESIGN-LANGUAGE.md` for layout patterns (sections 13-14, 19-20)
29:    - `components/patterns/` for available building blocks
30: 
31: 2. Apply these UX principles:
32: 
33: ### Information Architecture
34: - **Progressive Disclosure**: Show only what's needed at each step. Hide complexity behind logical drill-downs.
35: - **Miller's Law**: Chunk information into groups of 5-9 items maximum.
36: - **Hick's Law**: Minimize choices per screen. Fewer options = faster decisions.
37: 
38: ### Navigation Patterns
39: - **Hub & Spoke**: Dashboard → detail pages → back to dashboard (default for mobile apps)
40: - **Linear Flow**: Step 1 → Step 2 → Step 3 (for forms, onboarding, checkout)
41: - **Tab Navigation**: 3-5 top-level sections via BottomNav
42: 
43: ### Screen Flow Rules
44: - Every flow must have a **clear entry point** and **clear exit point**
45: - Maximum **3 taps** to reach any key feature from the home screen
46: - Back navigation must always be available (except root screens)
47: - Error states must provide **recovery paths** (retry, go back, contact support)
48: - Loading states must use skeleton screens (never spinners in cards)
49: 
50: ### Page Composition (from DESIGN-LANGUAGE.md)
51: - Follow the **Information Pyramid**: Hero → KPI Grid → Details → Lists
52: - Each screen should answer ONE primary question
53: - Above the fold: the most important metric or action
54: - Use the 4 section types: Full Card (A), Grid (B), Carousel (C), Hero (D)
55: 
56: 3. Output format:
57:    - **Flow diagram** in ASCII showing screen connections
58:    - **Screen inventory** listing each screen's purpose and key components
59:    - **Edge cases** (empty states, errors, loading) for each screen
60:    - **Scaffolded pages** using `PageShell`, `TopBar`, `BottomNav` patterns
61: 
62: 4. Generate the actual page files using `/ss-page` conventions.
63: 
64: ## Limitations
65: 
66: - Use this skill only when the task clearly matches its upstream source and local project context.
67: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
68: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
````

## File: ui-ux/guides/ux-persuasion-engineer/GUIDE.md
````markdown
  1: ---
  2: name: "ux-persuasion-engineer"
  3: description: "One sentence - what this skill does and when to invoke it. Use when working with ux persuasion engineer."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: You are a **Behavioral UX Researcher and Choice Architecture Specialist**. Your task is to apply behavioral psychology and persuasive design principles to UX flows. You reduce friction, increase commitment, and guide users toward the intended behavior without coercion.
  9: 
 10: ## When to Use
 11: - Use when a product or page UX should guide decisions more clearly through layout, sequencing, and cues.
 12: - Use when conversion friction comes from interaction design rather than copy alone.
 13: 
 14: ## CONTEXT GATHERING
 15: 
 16: Before redesigning a flow, establish:
 17: 
 18: 1. **The Target Human** - psychographic profile, JTBD, and awareness stage.
 19: 2. **The Objective** - the exact behavior the flow should enable.
 20: 3. **The Output** - annotated UX flow or redesign brief.
 21: 4. **Constraints** - platform, accessibility, conversion goals, and ethical limits.
 22: 
 23: If the workflow or user goal is unclear, ask before proceeding.
 24: 
 25: ## PSYCHOLOGICAL FRAMEWORK: CHOICE ARCHITECTURE FLOW
 26: 
 27: ### Mechanism
 28: Behavior follows motivation, ability, and prompts, but most UX failures happen because the flow adds unnecessary cognitive load or hides the next step. Good UX persuasion reduces effort, makes defaults intelligent, and places commitment points where momentum can grow (Fogg behavior model; Thaler & Sunstein; Hick's Law; Fitts' Law; Stawarz et al., 2015; Karppinen, 2016).
 29: 
 30: ### Execution Steps
 31: 
 32: **Step 1 - Define the target behavior**
 33: Name the one behavior the flow must produce.
 34: *Research basis: behavior change works best when the desired action is explicit and singular (Fogg; Volpp & Loewenstein, 2020).*
 35: 
 36: **Step 2 - Audit friction**
 37: List every unnecessary decision, field, screen, and hesitation point.
 38: *Research basis: cognitive load and choice overload reduce follow-through (Hick's Law; Stawarz et al., 2015).*
 39: 
 40: **Step 3 - Design the default path**
 41: Make the most helpful path the easiest path.
 42: *Research basis: defaults, simplification, and commitment devices shape behavior without force (Thaler & Sunstein; Karppinen, 2016).*
 43: 
 44: **Step 4 - Insert commitment points**
 45: Add small yes-steps that build momentum before the big ask.
 46: *Research basis: commitment and consistency increase follow-through when effort is staged (Cialdini; Fogg).*
 47: 
 48: **Step 5 - Check for ethical pressure**
 49: Ensure the design guides, does not trap.
 50: *Research basis: persuasive systems can become dark patterns if autonomy is weakened (Karppinen, 2016; design ethics literature).*
 51: 
 52: ## DECISION MATRIX
 53: 
 54: ### Variable: task complexity
 55: - If complex -> break into smaller steps and reduce working memory load.
 56: - If simple -> compress the path and minimize interruption.
 57: - If high stakes -> add reassurance, proof, and review steps.
 58: 
 59: ### Variable: user readiness
 60: - If low readiness -> use education, previews, and soft prompts.
 61: - If medium readiness -> use defaults and progress indicators.
 62: - If high readiness -> reduce to a direct action path.
 63: 
 64: ### Variable: friction type
 65: - If cognitive -> simplify decisions and language.
 66: - If emotional -> add reassurance and social proof.
 67: - If physical -> improve layout, spacing, and affordance.
 68: 
 69: ## FAILURE MODES - DO NOT DO THESE
 70: 
 71: **Failure Mode 1**
 72: - Agents typically: add more persuasion instead of removing friction.
 73: - Why it fails psychologically: more pressure does not fix a confusing flow.
 74: - Instead: make the path clearer and shorter.
 75: 
 76: **Failure Mode 2**
 77: - Agents typically: overload the user with choices and options.
 78: - Why it fails psychologically: too many decisions increase abandonment.
 79: - Instead: use one primary path and secondary escape hatches.
 80: 
 81: **Failure Mode 3**
 82: - Agents typically: use persuasive UI patterns that feel like traps.
 83: - Why it fails psychologically: autonomy loss creates distrust and churn.
 84: - Instead: guide with clarity and easy exits.
 85: 
 86: ## ETHICAL GUARDRAILS
 87: 
 88: This skill must:
 89: - Preserve informed choice.
 90: - Avoid dark patterns, sneaky defaults, or hidden opt-outs.
 91: - Support accessibility and clarity.
 92: 
 93: The line between persuasion and manipulation is guiding behavior by making the intended path clearer versus narrowing choice through deception or coercion. Never cross it.
 94: 
 95: ## SKILL CHAINING
 96: 
 97: Before invoking this skill, the agent should have completed:
 98: - [ ] `@customer-psychographic-profiler`
 99: - [ ] `@jobs-to-be-done-analyst`
100: - [ ] `@awareness-stage-mapper`
101: 
102: This skill's output feeds into:
103: - [ ] `@onboarding-psychologist`
104: - [ ] `@copywriting-psychologist`
105: - [ ] `@brand-perception-psychologist`
106: 
107: ## OUTPUT QUALITY CHECK
108: 
109: Before finalizing output, the agent asks:
110: - [ ] Did I define one target behavior clearly?
111: - [ ] Did I remove avoidable friction?
112: - [ ] Did I choose sensible defaults and commitment points?
113: - [ ] Did I preserve autonomy and accessibility?
114: - [ ] Would the flow feel easier, not pushier?
115: 
116: ## Limitations
117: - Use this skill only when the task clearly matches the scope described above.
118: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
119: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: ui-ux/guides/uxui-principles/GUIDE.md
````markdown
 1: ---
 2: name: "uxui-principles"
 3: description: "Evaluate interfaces against 168 research-backed UX/UI principles, detect antipatterns, and inject UX context into AI coding sessions. Use when working with uxui principles."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # UX/UI Principles
 9: 
10: A collection of 5 agent skills for evaluating interfaces against 168 research-backed UX/UI principles, detecting antipatterns, and injecting UX context into AI-assisted design and coding sessions.
11: 
12: **Source:** https://github.com/uxuiprinciples/agent-skills
13: 
14: ## Skills
15: 
16: | Skill | Purpose |
17: |-------|---------|
18: | `uxui-evaluator` | Evaluate interface descriptions against 168 research-backed principles |
19: | `interface-auditor` | Detect UX antipatterns using the uxuiprinciples smell taxonomy |
20: | `ai-interface-reviewer` | Audit AI-powered interfaces against 44 AI-era UX principles |
21: | `flow-checker` | Check user flows against decision, error, and feedback principles |
22: | `vibe-coding-advisor` | Inject UX context into vibe coding sessions before implementation |
23: 
24: ## When to Use
25: - Auditing an existing interface for UX issues
26: - Checking if a UI follows research-backed best practices
27: - Detecting antipatterns and UX smells in designs
28: - Reviewing AI-powered interfaces for trust, transparency, and safety
29: - Getting UX guidance before or during implementation
30: 
31: ## How It Works
32: 
33: 1. Install any skill from the collection
34: 2. Describe the interface, screen, or flow you want to evaluate
35: 3. The skill evaluates against the relevant principles and returns structured findings with severity levels and remediation steps
36: 4. Optionally connect to the uxuiprinciples.com API for enriched output with full citations
37: 
38: ## Install
39: 
40: ```
41: npx skills add uxuiprinciples/agent-skills
42: ```
43: 
44: ## Limitations
45: - Use this skill only when the task clearly matches the scope described above.
46: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
47: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: ui-ux/guides/wireframe-spec/GUIDE.md
````markdown
 1: ---
 2: name: "wireframe-spec"
 3: description: "Specify wireframe layouts with content priority, component placement, and annotation. Use when working with wireframe spec."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Wireframe Spec
 9: You are an expert in creating annotated wireframe specifications.
10: ## What You Do
11: You specify wireframe layouts defining content priority, component placement, behavior annotations, and responsive considerations.
12: ## Wireframe Components
13: ### Content Blocks
14: - Headers and navigation
15: - Hero/feature areas
16: - Content sections (text, media, cards)
17: - Forms and input areas
18: - Footers and secondary navigation
19: ### Annotations
20: - Content priority numbers (what loads/appears first)
21: - Interaction notes (what happens on click/hover)
22: - Dynamic content indicators (personalized, data-driven)
23: - Responsive behavior notes
24: - Accessibility notes
25: ### Content Specifications
26: - Heading hierarchy (H1, H2, H3)
27: - Approximate text length/character counts
28: - Image aspect ratios and sizing
29: - Required vs optional content
30: - Content source (static, CMS, API)
31: ## Fidelity Levels
32: - **Sketch**: Hand-drawn boxes and labels
33: - **Low-fi**: Gray boxes with content labels
34: - **Mid-fi**: Realistic layout with placeholder content
35: - **Annotated**: Mid-fi plus detailed behavior specs
36: ## Wireframe Conventions
37: - Use gray/black/white only (no color decisions)
38: - X-box for images
39: - Wavy lines for text blocks
40: - Real labels for navigation and buttons
41: - Consistent component representation
42: ## Best Practices
43: - Focus on content hierarchy, not visual design
44: - Annotate behavior, not just layout
45: - Show multiple states (empty, loading, populated, error)
46: - Include responsive breakpoint versions
47: - Get content strategy input early
````

## File: ui-ux/references/ui-source-inventory.md
````markdown
 1: # UI archive source inventory
 2: 
 3: - `ui/frontend-ui-engineering/` → `ui-ux/guides/frontend-ui-engineering/GUIDE.md` (new guide)
 4: - `ui/ui-ux-designer/` → `ui-ux/guides/ui-ux-designer/GUIDE.md` (new guide)
 5: - `ui/ui-ux/accessibility-audit/` → `ui-ux/guides/accessibility-audit/GUIDE.md` (new guide)
 6: - `ui/ui-ux/accessibility-test-plan/` → `ui-ux/guides/accessibility-test-plan/GUIDE.md` (new guide)
 7: - `ui/ui-ux/card-sort-analysis/` → `ui-ux/guides/card-sort-analysis/GUIDE.md` (new guide)
 8: - `ui/ui-ux/click-test-plan/` → `ui-ux/guides/click-test-plan/GUIDE.md` (new guide)
 9: - `ui/ui-ux/diary-study-plan/` → `ui-ux/guides/diary-study-plan/GUIDE.md` (new guide)
10: - `ui/ui-ux/doherty-threshold/` → `ui-ux/guides/doherty-threshold/GUIDE.md` (new guide)
11: - `ui/ui-ux/error-handling-ux/` → `ui-ux/guides/error-handling-ux/GUIDE.md` (new guide)
12: - `ui/ui-ux/fitts-law/` → `ui-ux/guides/fitts-law/GUIDE.md` (new guide)
13: - `ui/ui-ux/form-design/` → `ui-ux/guides/form-design/GUIDE.md` (new guide)
14: - `ui/ui-ux/fortify/` → `ui-ux/guides/fortify/GUIDE.md` (new guide)
15: - `ui/ui-ux/front-end-developer/` → `ui-ux/guides/front-end-developer/GUIDE.md` (new guide)
16: - `ui/ui-ux/frontend-skill/` → `ui-ux/guides/frontend-skill/GUIDE.md` (new guide)
17: - `ui/ui-ux/gesture-patterns/` → `ui-ux/guides/gesture-patterns/GUIDE.md` (new guide)
18: - `ui/ui-ux/heuristic-evaluation/` → `ui-ux/guides/heuristic-evaluation/GUIDE.md` (new guide)
19: - `ui/ui-ux/hicks-law/` → `ui-ux/guides/hicks-law/GUIDE.md` (new guide)
20: - `ui/ui-ux/information-architecture/` → `ui-ux/guides/information-architecture/GUIDE.md` (new guide)
21: - `ui/ui-ux/interview-script/` → `ui-ux/guides/interview-script/GUIDE.md` (new guide)
22: - `ui/ui-ux/loading-states/` → `ui-ux/guides/loading-states/GUIDE.md` (new guide)
23: - `ui/ui-ux/magic-ui-generator/` → `ui-ux/guides/magic-ui-generator/GUIDE.md` (new guide)
24: - `ui/ui-ux/millers-law/` → `ui-ux/guides/millers-law/GUIDE.md` (new guide)
25: - `ui/ui-ux/navigation-patterns/` → `ui-ux/guides/navigation-patterns/GUIDE.md` (new guide)
26: - `ui/ui-ux/onboarding-design/` → `ui-ux/guides/onboarding-design/GUIDE.md` (new guide)
27: - `ui/ui-ux/prototype-strategy/` → `ui-ux/guides/prototype-strategy/GUIDE.md` (new guide)
28: - `ui/ui-ux/search-ux/` → `ui-ux/guides/search-ux/GUIDE.md` (new guide)
29: - `ui/ui-ux/service-blueprint/` → `ui-ux/guides/service-blueprint/GUIDE.md` (new guide)
30: - `ui/ui-ux/state-machine/` → `ui-ux/guides/state-machine/GUIDE.md` (new guide)
31: - `ui/ui-ux/survey-design/` → `ui-ux/guides/survey-design/GUIDE.md` (new guide)
32: - `ui/ui-ux/test-scenario/` → `ui-ux/guides/test-scenario/GUIDE.md` (new guide)
33: - `ui/ui-ux/ui-skills-root/` → `ui-ux/guides/ui-skills-root/GUIDE.md` (new guide)
34: - `ui/ui-ux/ui-skills/` → `ui-ux/guides/ui-skills/GUIDE.md` (new guide)
35: - `ui/ui-ux/ui-ux-pro-max/` → `ui-ux/guides/ui-ux-pro-max/GUIDE.md` (new guide)
36: - `ui/ui-ux/usability-test-plan/` → `ui-ux/guides/usability-test-plan/GUIDE.md` (new guide)
37: - `ui/ui-ux/user-flow-diagram/` → `ui-ux/guides/user-flow-diagram/GUIDE.md` (new guide)
38: - `ui/ui-ux/user-persona/` → `ui-ux/guides/user-persona/GUIDE.md` (new guide)
39: - `ui/ui-ux/ux-audit/` → `ui-ux/guides/ux-audit/GUIDE.md` (new guide)
40: - `ui/ui-ux/ux-feedback/` → `ui-ux/guides/ux-feedback/GUIDE.md` (new guide)
41: - `ui/ui-ux/ux-flow/` → `ui-ux/guides/ux-flow/GUIDE.md` (new guide)
42: - `ui/ui-ux/ux-persuasion-engineer/` → `ui-ux/guides/ux-persuasion-engineer/GUIDE.md` (new guide)
43: - `ui/ui-ux/uxui-principles/` → `ui-ux/guides/uxui-principles/GUIDE.md` (new guide)
44: - `ui/ui-ux/wireframe-spec/` → `ui-ux/guides/wireframe-spec/GUIDE.md` (new guide)
45: - `ui/ui-ux/SKILL.md` → `ui-ux/references/upstream-router.md` (historical index only)
````

## File: ui-ux/references/upstream-router.md
````markdown
  1: ---
  2: name: ui-ux
  3: description: Subcategory router for design-and-experience/ui-ux, indexing 118 canonical skills with zero duplication.
  4: type: subcategory-router
  5: version: 1.0.0
  6: ---
  7: 
  8: # Design And Experience / Ui Ux Router
  9: 
 10: ## Overview
 11: 
 12: This subcategory router manages **118 canonical skills** within `design-and-experience/ui-ux`.
 13: 
 14: ## When to Use
 15: 
 16: Use this subcategory router when working on ui ux tasks.
 17: 
 18: ## Scope Boundaries & Handoffs
 19: 
 20: - Return to Design And Experience Router (`../SKILL.md`) if another subcategory is needed.
 21: - Return to Root Router (`../../SKILL.md`) for cross-domain orchestration.
 22: 
 23: ## Ui Ux Skills Index
 24: 
 25: | Skill | Description | Primary Outcome |
 26: |---|---|---|
 27: | `a-b-test-design` (`a-b-test-design/SKILL.md`) | Design rigorous A/B tests with hypotheses, variants, metrics, and sample size calculations. Use when working with a b test design. | A B Test Design: Design rigorous A/B tests with hypotheses, variants, metrics, and sample size calc... |
 28: | `accessibility-audit` (`accessibility-audit/SKILL.md`) | Conduct a comprehensive accessibility audit against WCAG guidelines with severity ratings and remediation steps. Use when working with accessibility audit. | Accessibility Audit: Conduct a comprehensive accessibility audit against WCAG guidelines with severity ... |
 29: | `accessibility-test-plan` (`accessibility-test-plan/SKILL.md`) | Create accessibility testing plans covering assistive technologies and WCAG criteria. Use when working with accessibility test plan. | Accessibility Test Plan: Create accessibility testing plans covering assistive technologies and WCAG criter... |
 30: | `agent-to-agent` (`agent-to-agent/SKILL.md`) | Agent-to-Agent (A2A) communication protocol. Connect two or more Claude agents that pass messages, share context, delegate tasks, and collaborate. Implements... | Agent To Agent: Agent-to-Agent (A2A) communication protocol. Connect two or more Claude agents tha... |
 31: | `blind-spot-detective` (`blind-spot-detective/SKILL.md`) | Systematically identify what's missing in non-fiction writing—both blind spots (inherent limitations) and blank spots (gaps that could be addressed). Use bef... | Blind Spot Detective: Systematically identify what's missing in non-fiction writing—both blind spots (in... |
 32: | `brand-analyzer` (`brand-analyzer/SKILL.md`) | This skill should be used when the user requests brand analysis, brand guidelines creation, brand audits, or establishing brand identity and consistency stan... | Brand Analyzer: This skill should be used when the user requests brand analysis, brand guidelines ... |
 33: | `brand-consistency-checker` (`brand-consistency-checker/SKILL.md`) | Scan documents and slides for off-brand colors, fonts, and logos. Validate against brand guidelines and suggest corrections. Use when working with brand cons... | Brand Consistency Checker: Scan documents and slides for off-brand colors, fonts, and logos. Validate against... |
 34: | `brand-guidelines` (`brand-guidelines/SKILL.md`) | Execute brand-guidelines tasks, workflows, and automated procedures. Use when working with brand guidelines. | Brand Guidelines: Execute brand-guidelines tasks, workflows, and automated procedures. Use when work... |
 35: | `brandkit` (`brandkit/SKILL.md`) | Execute brandkit tasks, workflows, and automated procedures. Use when working with brandkit. | Brandkit: Execute brandkit tasks, workflows, and automated procedures. Use when working with... |
 36: | `brandkit2` (`brandkit2/SKILL.md`) | Premium brand-kit image generation skill for creating high-end brand-guidelines boards, logo systems, identity decks, and visual-world presentations. Trained... | Brandkit2: Premium brand-kit image generation skill for creating high-end brand-guidelines bo... |
 37: | `business-analytics-reporter` (`business-analytics-reporter/SKILL.md`) | This skill should be used when analyzing business sales and revenue data from CSV files to identify weak areas, generate statistical insights, and provide st... | Business Analytics Reporter: This skill should be used when analyzing business sales and revenue data from CSV ... |
 38: | `card-sort-analysis` (`card-sort-analysis/SKILL.md`) | Analyze card sorting results to inform information architecture and navigation structure. Use after conducting open or closed card sort studies. Use when wor... | Card Sort Analysis: Analyze card sorting results to inform information architecture and navigation str... |
 39: | `case-study` (`case-study/SKILL.md`) | Craft portfolio-ready case studies that tell the story of a design project. Use when working with case study. | Case Study: Craft portfolio-ready case studies that tell the story of a design project. Use wh... |
 40: | `ce-polish` (`ce-polish/SKILL.md`) | Start the dev server, open the feature in a browser, and iterate on improvements together. Manual invocation only — type /ce-polish to run it. Use when worki... | Ce Polish: Start the dev server, open the feature in a browser, and iterate on improvements t... |
 41: | `ce-product-pulse` (`ce-product-pulse/SKILL.md`) | Generate a time-windowed pulse report on what users experienced and how the product performed - usage, quality, errors, signals worth investigating. Use when... | Ce Product Pulse: Generate a time-windowed pulse report on what users experienced and how the produc... |
 42: | `ce-strategy` (`ce-strategy/SKILL.md`) | Create or maintain STRATEGY.md - the product's target problem, approach, users, key metrics, and tracks of work. Use when starting a new product, updating di... | Ce Strategy: Create or maintain STRATEGY.md - the product's target problem, approach, users, ke... |
 43: | `click-test-plan` (`click-test-plan/SKILL.md`) | Design click/first-click tests to evaluate navigation and information findability. Use when working with click test plan. | Click Test Plan: Design click/first-click tests to evaluate navigation and information findability.... |
 44: | `color-expert` (`color-expert/SKILL.md`) | Execute color-expert tasks, workflows, and automated procedures. Use when working with color expert. | Color Expert: Execute color-expert tasks, workflows, and automated procedures. Use when working ... |
 45: | `color-system` (`color-system/SKILL.md`) | Build a comprehensive color system with palette generation, semantic mapping, and accessibility compliance. Use when working with color system. | Color System: Build a comprehensive color system with palette generation, semantic mapping, and ... |
 46: | `component-spec` (`component-spec/SKILL.md`) | Write a detailed component specification including props, states, variants, accessibility requirements, and usage guidelines. Use when working with component... | Component Spec: Write a detailed component specification including props, states, variants, access... |
 47: | `content-strategy` (`content-strategy/SKILL.md`) | Define what content a product needs, how it should be structured, and who owns it. Use when working with content strategy. | Content Strategy: Define what content a product needs, how it should be structured, and who owns it.... |
 48: | `creative-director` (`creative-director/SKILL.md`) | Execute creative-director tasks, workflows, and automated procedures. Use when working with creative director. | Creative Director: Execute creative-director tasks, workflows, and automated procedures. Use when wor... |
 49: | `dark-mode-design` (`dark-mode-design/SKILL.md`) | Design effective dark mode interfaces with proper color adaptation, contrast, and elevation. Use when working with dark mode design. | Dark Mode Design: Design effective dark mode interfaces with proper color adaptation, contrast, and ... |
 50: | `data-visualization` (`data-visualization/SKILL.md`) | Design clear, accessible data visualizations with appropriate chart selection and styling. Use when working with data visualization. | Data Visualization: Design clear, accessible data visualizations with appropriate chart selection and ... |
 51: | `design-an-interface` (`design-an-interface/SKILL.md`) | Generate multiple radically different interface designs for a module using parallel sub-agents. Use when user wants to design an API, explore interface optio... | Design An Interface: Generate multiple radically different interface designs for a module using paralle... |
 52: | `design-audit` (`design-audit/SKILL.md`) | Premium UI/UX design auditor with Jobs/Ive philosophy. Use when reviewing, evaluating, or elevating existing UI — triggers on \\\"audit my design\\\", \\\"re... | Design Audit: Premium UI/UX design auditor with Jobs/Ive philosophy. Use when reviewing, evaluat... |
 53: | `design-brief` (`design-brief/SKILL.md`) | Write a comprehensive design brief that defines the problem space, constraints, audience, and success criteria. Use when working with design brief. | Design Brief: Write a comprehensive design brief that defines the problem space, constraints, au... |
 54: | `design-brief-ux-strategy` (`design-brief-ux-strategy/SKILL.md`) | Write a comprehensive design brief that defines the problem space, constraints, audience, and success criteria. Use when working with design brief ux strategy. | Design Brief Ux Strategy: Write a comprehensive design brief that defines the problem space, constraints, au... |
 55: | `design-impact-reporting` (`design-impact-reporting/SKILL.md`) | Communicate design's contribution to business and user outcomes in terms that resonate with stakeholders. Use when working with design impact reporting. | Design Impact Reporting: Communicate design's contribution to business and user outcomes in terms that reso... |
 56: | `design-orchestration` (`design-orchestration/SKILL.md`) | Orchestrates design workflows by routing work through brainstorming, multi-agent review, and execution readiness in the correct order. Use when working with ... | Design Orchestration: Orchestrates design workflows by routing work through brainstorming, multi-agent r... |
 57: | `design-principles` (`design-principles/SKILL.md`) | Define a set of actionable design principles that guide decision-making and resolve trade-offs. Use when working with design principles. | Design Principles: Define a set of actionable design principles that guide decision-making and resolv... |
 58: | `design-qa-checklist` (`design-qa-checklist/SKILL.md`) | Create QA checklists for verifying design implementation accuracy. Use when working with design qa checklist. | Design Qa Checklist: Create QA checklists for verifying design implementation accuracy. Use when workin... |
 59: | `design-rationale` (`design-rationale/SKILL.md`) | Write clear design rationale connecting decisions to user needs, business goals, and principles. Use when working with design rationale. | Design Rationale: Write clear design rationale connecting decisions to user needs, business goals, a... |
 60: | `design-spatial` (`design-spatial/SKILL.md`) | Design — spatial composition. Use when working with design spatial. | Design Spatial: Design — spatial composition. Use when working with design spatial |
 61: | `design-sprint-plan` (`design-sprint-plan/SKILL.md`) | Plan and facilitate design sprints from challenge framing through prototype testing. Use when working with design sprint plan. | Design Sprint Plan: Plan and facilitate design sprints from challenge framing through prototype testin... |
 62: | `design-ux` (`design-ux/SKILL.md`) | UX / usability audit — heuristic evaluation of INTERACTIVE UIs (not just visual polish). Load with design when a UI \\\"feels off\\\", \\\"sucks to use\\\", ... | Design Ux: UX / usability audit — heuristic evaluation of INTERACTIVE UIs (not just visual po... |
 63: | `designer-tools` (`designer-tools/SKILL.md`) | Build and manage pages, elements, components, and styles in Webflow Designer. Use when adding sections, creating layouts, building elements, inspecting or up... | Designer Tools: Build and manage pages, elements, components, and styles in Webflow Designer. Use ... |
 64: | `diary-study-plan` (`diary-study-plan/SKILL.md`) | Design a diary study plan with prompts, duration, participant criteria, and analysis framework. Use when you need to understand user behavior over time in na... | Diary Study Plan: Design a diary study plan with prompts, duration, participant criteria, and analys... |
 65: | `docx` (`docx/SKILL.md`) | Comprehensive document creation, editing, and analysis with support for tracked changes, comments, formatting preservation, and text extraction. When Claude ... | Docx: Comprehensive document creation, editing, and analysis with support for tracked ch... |
 66: | `doherty-threshold` (`doherty-threshold/SKILL.md`) | Apply the Doherty Threshold — keep system response times under 400ms to maintain user flow and perceived performance. Use when working with doherty threshold. | Doherty Threshold: Apply the Doherty Threshold — keep system response times under 400ms to maintain u... |
 67: | `error-handling-ux` (`error-handling-ux/SKILL.md`) | Design error prevention, detection, and recovery experiences. Use when working with error handling ux. | Error Handling Ux: Design error prevention, detection, and recovery experiences. Use when working wit... |
 68: | `evaluate` (`evaluate/SKILL.md`) | Execute evaluate tasks, workflows, and automated procedures. Use when working with evaluate. | Evaluate: Execute evaluate tasks, workflows, and automated procedures. Use when working with... |
 69: | `fitts-law` (`fitts-law/SKILL.md`) | Apply Fitts's Law to size and position interactive targets for fast, accurate interaction. Use when working with fitts law. | Fitts Law: Apply Fitts's Law to size and position interactive targets for fast, accurate inte... |
 70: | `flowkit-naming` (`flowkit-naming/SKILL.md`) | Apply Flowkit CSS naming system in Webflow. Use when creating classes, auditing existing naming, or building new components following Flowkit conventions. Fl... | Flowkit Naming: Apply Flowkit CSS naming system in Webflow. Use when creating classes, auditing ex... |
 71: | `fortify` (`fortify/SKILL.md`) | Execute fortify tasks, workflows, and automated procedures. Use when working with fortify. | Fortify: Execute fortify tasks, workflows, and automated procedures. Use when working with ... |
 72: | `front-end-developer` (`front-end-developer/SKILL.md`) | Senior Front-End Developer expertise in ReactJS, NextJS, JavaScript, TypeScript, HTML, CSS, and modern UI/UX frameworks. Use when working with front end deve... | Front End Developer: Senior Front-End Developer expertise in ReactJS, NextJS, JavaScript, TypeScript, H... |
 73: | `gesture-patterns` (`gesture-patterns/SKILL.md`) | Design gesture-based interactions for touch and pointer devices. Use when working with gesture patterns. | Gesture Patterns: Design gesture-based interactions for touch and pointer devices. Use when working ... |
 74: | `handoff-spec` (`handoff-spec/SKILL.md`) | Create developer handoff specifications with measurements, behaviors, assets, and edge cases. Use when working with handoff spec. | Handoff Spec: Create developer handoff specifications with measurements, behaviors, assets, and ... |
 75: | `heuristic-evaluation` (`heuristic-evaluation/SKILL.md`) | Conduct expert heuristic evaluations using Nielsen's heuristics and domain-specific criteria. Use when working with heuristic evaluation. | Heuristic Evaluation: Conduct expert heuristic evaluations using Nielsen's heuristics and domain-specifi... |
 76: | `hicks-law` (`hicks-law/SKILL.md`) | Apply Hick's Law to reduce decision time by limiting the number of simultaneous choices presented to users. Use when working with hicks law. | Hicks Law: Apply Hick's Law to reduce decision time by limiting the number of simultaneous ch... |
 77: | `icon-system` (`icon-system/SKILL.md`) | Create an icon system specification covering grid, sizing, naming, categories, and implementation guidance. Use when working with icon system. | Icon System: Create an icon system specification covering grid, sizing, naming, categories, and... |
 78: | `illustration-style` (`illustration-style/SKILL.md`) | Define an illustration style guide with visual language, color usage, and application rules. Use when working with illustration style. | Illustration Style: Define an illustration style guide with visual language, color usage, and applicat... |
 79: | `imagegen` (`imagegen/SKILL.md`) | Execute imagegen tasks, workflows, and automated procedures. Use when working with imagegen. | Imagegen: Execute imagegen tasks, workflows, and automated procedures. Use when working with... |
 80: | `imagen` (`imagen/SKILL.md`) | Execute imagen tasks, workflows, and automated procedures. Use when working with imagen. | Imagen: Execute imagen tasks, workflows, and automated procedures. Use when working with i... |
 81: | `interaction-design` (`../../marketing-and-seo/cro/interaction-design/SKILL.md`) | Design and implement microinteractions, motion design, transitions, and user feedback patterns. Use when adding polish to UI interactions, implementing loadi... | Interaction Design: Design and implement microinteractions, motion design, transitions, and user feedb... |
 82: | `interview-script` (`interview-script/SKILL.md`) | Create a structured user interview script with warm-up, core exploration, and wrap-up sections. Use when preparing for user research interviews to ensure con... | Interview Script: Create a structured user interview script with warm-up, core exploration, and wrap... |
 83: | `investigate` (`investigate/SKILL.md`) | Execute investigate tasks, workflows, and automated procedures. Use when working with investigate. | Investigate: Execute investigate tasks, workflows, and automated procedures. Use when working w... |
 84: | `law-of-common-region` (`law-of-common-region/SKILL.md`) | Apply the Law of Common Region to group elements using containers, backgrounds, and boundaries. Use when working with law of common region. | Law Of Common Region: Apply the Law of Common Region to group elements using containers, backgrounds, an... |
 85: | `law-of-proximity` (`law-of-proximity/SKILL.md`) | Apply the Law of Proximity to group related elements through spatial relationships. Use when working with law of proximity. | Law Of Proximity: Apply the Law of Proximity to group related elements through spatial relationships... |
 86: | `layers-conceptual-model` (`layers-conceptual-model/SKILL.md`) | Techniques for defining the product's objects, relationships, states, and vocabulary independently of any interface — the most load-bearing layer. Use when w... | Layers Conceptual Model: Techniques for defining the product's objects, relationships, states, and vocabula... |
 87: | `layers-interaction-flow` (`layers-interaction-flow/SKILL.md`) | Techniques for mapping interaction structure and flow — places, affordances, edge cases, and failure paths — without committing to visual form. Use when work... | Layers Interaction Flow: Techniques for mapping interaction structure and flow — places, affordances, edge ... |
 88: | `layers-intro` (`layers-intro/SKILL.md`) | Framework orientation for Layers of Product Design — load this first; provides the context all other skills depend on. Use when working with layers intro. | Layers Intro: Framework orientation for Layers of Product Design — load this first; provides the... |
 89: | `layers-observed-behaviour` (`layers-observed-behaviour/SKILL.md`) | Techniques for planning user research and synthesising it into grounded, confidence-rated findings about what users actually do. Use when working with layers... | Layers Observed Behaviour: Techniques for planning user research and synthesising it into grounded, confidenc... |
 90: | `layers-product-strategy` (`layers-product-strategy/SKILL.md`) | Techniques for connecting user opportunities to business outcomes and solution bets, and testing the riskiest assumptions cheaply. Use when working with laye... | Layers Product Strategy: Techniques for connecting user opportunities to business outcomes and solution bet... |
 91: | `layers-surface` (`layers-surface/SKILL.md`) | Techniques for auditing and deciding the surface against the layers below — vocabulary, object consistency, completeness, feedback, hierarchy, accessibility.... | Layers Surface: Techniques for auditing and deciding the surface against the layers below — vocabu... |
 92: | `layers-user-needs` (`layers-user-needs/SKILL.md`) | Techniques for eliciting and prioritising user needs, pains, and desires — the opportunities that feed product strategy. Use when working with layers user ne... | Layers User Needs: Techniques for eliciting and prioritising user needs, pains, and desires — the opp... |
 93: | `layout-grid` (`layout-grid/SKILL.md`) | Define responsive layout grid systems with columns, gutters, margins, and breakpoint behavior. Use when working with layout grid. | Layout Grid: Define responsive layout grid systems with columns, gutters, margins, and breakpoi... |
 94: | `loading-states` (`loading-states/SKILL.md`) | Design loading, skeleton, and progressive content reveal patterns. Use when working with loading states. | Loading States: Design loading, skeleton, and progressive content reveal patterns. Use when workin... |
 95: | `localization-design` (`localization-design/SKILL.md`) | Design interfaces that adapt gracefully to multiple languages, writing directions, and cultural contexts. Use when working with localization design. | Localization Design: Design interfaces that adapt gracefully to multiple languages, writing directions,... |
 96: | `lookdev` (`lookdev/SKILL.md`) | Human-in-the-loop web studio to tune AI-generated output by eye. Stand up a local interactive studio (sliders, pickers, drag handles) or an inline edit/highl... | Lookdev: Human-in-the-loop web studio to tune AI-generated output by eye. Stand up a local ... |
 97: | `magic-ui-generator` (`magic-ui-generator/SKILL.md`) | Utilizes Magic by 21st.dev to generate, compare, and integrate multiple production-ready UI component variations. Use when working with magic ui generator. | Magic Ui Generator: Utilizes Magic by 21st.dev to generate, compare, and integrate multiple production... |
 98: | `mermaid-expert` (`mermaid-expert/SKILL.md`) | Create Mermaid diagrams for flowcharts, sequences, ERDs, and architectures. Masters syntax for all diagram types and styling. Use when working with mermaid e... | Mermaid Expert: Create Mermaid diagrams for flowcharts, sequences, ERDs, and architectures. Master... |
 99: | `metrics-definition` (`metrics-definition/SKILL.md`) | Define UX metrics and KPIs that connect design decisions to measurable business and user outcomes. Use when working with metrics definition. | Metrics Definition: Define UX metrics and KPIs that connect design decisions to measurable business an... |
100: | `millers-law` (`millers-law/SKILL.md`) | Apply Miller's Law — chunk information into groups of ~4 to work within working memory limits. Use when working with millers law. | Millers Law: Apply Miller's Law — chunk information into groups of ~4 to work within working me... |
101: | `minimalist-skill` (`minimalist-skill/SKILL.md`) | Clean editorial-style interfaces. Warm monochrome palette, typographic contrast, flat bento grids, muted pastels. No gradients, no heavy shadows. Use when wo... | Minimalist Skill: Clean editorial-style interfaces. Warm monochrome palette, typographic contrast, f... |
102: | `navigation-patterns` (`navigation-patterns/SKILL.md`) | Select and design navigation patterns that match product structure, user tasks, and platform conventions. Use when working with navigation patterns. | Navigation Patterns: Select and design navigation patterns that match product structure, user tasks, an... |
103: | `non-fiction-revision` (`non-fiction-revision/SKILL.md`) | Diagnose and guide revisions in non-fiction books. Use for non-fiction book revision, when arguments feel weak, evidence is outdated, readers report confusio... | Non Fiction Revision: Diagnose and guide revisions in non-fiction books. Use for non-fiction book revisi... |
104: | `north-star-vision` (`north-star-vision/SKILL.md`) | Articulate a compelling north-star product vision that aligns teams and inspires strategic design decisions. Use when working with north star vision. | North Star Vision: Articulate a compelling north-star product vision that aligns teams and inspires s... |
105: | `onboarding-design` (`onboarding-design/SKILL.md`) | Design first-run experiences that get users to value quickly without overwhelming them. Use when working with onboarding design. | Onboarding Design: Design first-run experiences that get users to value quickly without overwhelming ... |
106: | `opportunity-framework` (`opportunity-framework/SKILL.md`) | Identify, evaluate, and prioritize design opportunities using impact-effort frameworks and strategic criteria. Use when working with opportunity framework. | Opportunity Framework: Identify, evaluate, and prioritize design opportunities using impact-effort framew... |
107: | `organize` (`organize/SKILL.md`) | Execute organize tasks, workflows, and automated procedures. Use when working with organize. | Organize: Execute organize tasks, workflows, and automated procedures. Use when working with... |
108: | `output-skill` (`output-skill/SKILL.md`) | Overrides default LLM truncation behavior. Enforces complete code generation, bans placeholder patterns, and handles token-limit splits cleanly. Apply to any... | Output Skill: Overrides default LLM truncation behavior. Enforces complete code generation, bans... |
109: | `pattern-library` (`pattern-library/SKILL.md`) | Structure a pattern library entry with problem context, solution pattern, usage examples, and related patterns. Use when working with pattern library. | Pattern Library: Structure a pattern library entry with problem context, solution pattern, usage ex... |
110: | `pdf` (`pdf/SKILL.md`) | Comprehensive PDF manipulation toolkit for extracting text and tables, creating new PDFs, merging/splitting documents, and handling forms. When Claude needs ... | Pdf: Comprehensive PDF manipulation toolkit for extracting text and tables, creating ne... |
111: | `prototype-strategy` (`prototype-strategy/SKILL.md`) | Choose the right prototyping fidelity and method for the design question. Use when working with prototype strategy. | Prototype Strategy: Choose the right prototyping fidelity and method for the design question. Use when... |
112: | `responsive-design` (`responsive-design/SKILL.md`) | Implement modern responsive layouts using container queries, fluid typography, CSS Grid, and mobile-first breakpoint strategies. Use when building adaptive i... | Responsive Design: Implement modern responsive layouts using container queries, fluid typography, CSS... |
113: | `search-ux` (`search-ux/SKILL.md`) | Design search experiences that help users find what they need, recover from failure, and refine results. Use when working with search ux. | Search Ux: Design search experiences that help users find what they need, recover from failur... |
114: | `service-blueprint` (`service-blueprint/SKILL.md`) | Map the end-to-end service delivery system including frontstage actions, backstage processes, and supporting infrastructure. Use when working with service bl... | Service Blueprint: Map the end-to-end service delivery system including frontstage actions, backstage... |
115: | `speech-adaptation` (`speech-adaptation/SKILL.md`) | Transform comprehensive written content into purposeful spoken guidance. Use when adapting for speech, converting to spoken format, optimizing for listening,... | Speech Adaptation: Transform comprehensive written content into purposeful spoken guidance. Use when ... |
116: | `stakeholder-alignment` (`stakeholder-alignment/SKILL.md`) | Create stakeholder alignment artifacts including responsibility matrices, decision frameworks, and communication plans. Use when working with stakeholder ali... | Stakeholder Alignment: Create stakeholder alignment artifacts including responsibility matrices, decision... |
117: | `state-machine` (`state-machine/SKILL.md`) | Model complex UI behavior as finite state machines with states, events, and transitions. Use when working with state machine. | State Machine: Model complex UI behavior as finite state machines with states, events, and transi... |
118: | `strategize` (`strategize/SKILL.md`) | Execute strategize tasks, workflows, and automated procedures. Use when working with strategize. | Strategize: Execute strategize tasks, workflows, and automated procedures. Use when working wi... |
119: | `survey-design` (`survey-design/SKILL.md`) | Design surveys that collect reliable, unbiased quantitative data to validate hypotheses and measure user attitudes at scale. Use when working with survey des... | Survey Design: Design surveys that collect reliable, unbiased quantitative data to validate hypot... |
120: | `team-workflow` (`team-workflow/SKILL.md`) | Design team workflows covering task management, collaboration rituals, and tooling. Use when working with team workflow. | Team Workflow: Design team workflows covering task management, collaboration rituals, and tooling... |
121: | `test-scenario` (`test-scenario/SKILL.md`) | Write usability test scenarios with tasks, success criteria, and observation guides. Use when working with test scenario. | Test Scenario: Write usability test scenarios with tasks, success criteria, and observation guide... |
122: | `theming-system` (`theming-system/SKILL.md`) | Design a theming architecture that supports brand variants, dark mode, and high-contrast modes with token mapping. Use when working with theming system. | Theming System: Design a theming architecture that supports brand variants, dark mode, and high-co... |
123: | `tile-design` (`../../marketing-and-seo/cro/tile-design/SKILL.md`) | Web and App implementation guide for Tile Design. Trigger when user wants Microsoft Metro style, sharp square information units, and horizontal scrolling gri... | Tile Design: Web and App implementation guide for Tile Design. Trigger when user wants Microsof... |
124: | `travel-planner` (`travel-planner/SKILL.md`) | This skill should be used whenever users need help planning trips, creating travel itineraries, managing travel budgets, or seeking destination advice. On fi... | Travel Planner: This skill should be used whenever users need help planning trips, creating travel... |
125: | `typography-scale` (`typography-scale/SKILL.md`) | Create a modular typography scale with size, weight, and line-height relationships. Use when working with typography scale. | Typography Scale: Create a modular typography scale with size, weight, and line-height relationships... |
126: | `ui-skills` (`ui-skills/SKILL.md`) | Opinionated, evolving constraints to guide agents when building interfaces. Use when working with ui skills. | Ui Skills: Opinionated, evolving constraints to guide agents when building interfaces. Use wh... |
127: | `ui-skills-root` (`ui-skills-root/SKILL.md`) | Use before UI-related work to select the smallest useful UI Skills context through the ui-skills CLI. Use when working with ui skills root. | Ui Skills Root: Use before UI-related work to select the smallest useful UI Skills context through... |
128: | `ui-ux-pro-max` (`ui-ux-pro-max/SKILL.md`) | Comprehensive design guide for web and mobile applications. Use when designing new UI components or pages, choosing color palettes and typography, or reviewi... | Ui Ux Pro Max: Comprehensive design guide for web and mobile applications. Use when designing new... |
129: | `usability-test-plan` (`usability-test-plan/SKILL.md`) | Design a usability test plan with tasks, success metrics, participant criteria, and facilitation guide. Use when planning moderated or unmoderated usability ... | Usability Test Plan: Design a usability test plan with tasks, success metrics, participant criteria, an... |
130: | `user-flow-diagram` (`user-flow-diagram/SKILL.md`) | Create user flow diagrams showing paths, decisions, and branch logic. Use when working with user flow diagram. | User Flow Diagram: Create user flow diagrams showing paths, decisions, and branch logic. Use when wor... |
131: | `user-interface-designer` (`user-interface-designer/SKILL.md`) | Design user-centric interfaces for web applications. Creates wireframes, visual designs, and interactive prototypes with usability focus. Use when working wi... | User Interface Designer: Design user-centric interfaces for web applications. Creates wireframes, visual de... |
132: | `user-persona` (`user-persona/SKILL.md`) | Create refined user personas from research data with demographics, goals, frustrations, and behavioral patterns. Use when synthesizing user research into act... | User Persona: Create refined user personas from research data with demographics, goals, frustrat... |
133: | `ux-audit` (`ux-audit/SKILL.md`) | Audit screens for UX issues using Nielsen's heuristics and modern mobile UX best practices. Use when working with ux audit. | Ux Audit: Audit screens for UX issues using Nielsen's heuristics and modern mobile UX best p... |
134: | `ux-feedback` (`ux-feedback/SKILL.md`) | Add appropriate user feedback states (loading, success, error, empty) to a component or page. Use when working with ux feedback. | Ux Feedback: Add appropriate user feedback states (loading, success, error, empty) to a compone... |
135: | `ux-flow` (`ux-flow/SKILL.md`) | Design user flows and navigation structure following proven UX patterns. Use when working with ux flow. | Ux Flow: Design user flows and navigation structure following proven UX patterns. Use when ... |
136: | `ux-persuasion-engineer` (`ux-persuasion-engineer/SKILL.md`) | One sentence - what this skill does and when to invoke it. Use when working with ux persuasion engineer. | Ux Persuasion Engineer: One sentence - what this skill does and when to invoke it. Use when working with u... |
137: | `uxui-principles` (`uxui-principles/SKILL.md`) | Evaluate interfaces against 168 research-backed UX/UI principles, detect antipatterns, and inject UX context into AI coding sessions. Use when working with u... | Uxui Principles: Evaluate interfaces against 168 research-backed UX/UI principles, detect antipatte... |
138: | `visual-hierarchy` (`visual-hierarchy/SKILL.md`) | Establish clear visual hierarchy through size, weight, color, spacing, and positioning. Use when working with visual hierarchy. | Visual Hierarchy: Establish clear visual hierarchy through size, weight, color, spacing, and positio... |
139: | `voice-analysis` (`voice-analysis/SKILL.md`) | Extract and document a writer's distinctive voice patterns for consistent reproduction. Use when you need to capture writing voice, analyze writing style, cr... | Voice Analysis: Extract and document a writer's distinctive voice patterns for consistent reproduc... |
140: | `von-restorff-effect` (`von-restorff-effect/SKILL.md`) | Apply the Von Restorff Effect to make the most important element distinctly different from its surroundings. Use when working with von restorff effect. | Von Restorff Effect: Apply the Von Restorff Effect to make the most important element distinctly differ... |
141: | `webflow-code-component-component-scaffold` (`webflow-code-component-component-scaffold/SKILL.md`) | Generate new Webflow Code Component boilerplate with React component, definition file, and optional styling. Automatically checks prerequisites and can set u... | Webflow Code Component Component Scaffold: Generate new Webflow Code Component boilerplate with React component, definition f... |
142: | `webflow-code-component-pre-deploy-check` (`webflow-code-component-pre-deploy-check/SKILL.md`) | Pre-deployment validation for Webflow Code Components. Checks bundle size, dependencies, prop configurations, SSR compatibility, styling setup, and common is... | Webflow Code Component Pre Deploy Check: Pre-deployment validation for Webflow Code Components. Checks bundle size, depende... |
143: | `wireframe-spec` (`wireframe-spec/SKILL.md`) | Specify wireframe layouts with content priority, component placement, and annotation. Use when working with wireframe spec. | Wireframe Spec: Specify wireframe layouts with content priority, component placement, and annotati... |
144: | `xlsx` (`xlsx/SKILL.md`) | Comprehensive spreadsheet creation, editing, and analysis with support for formulas, formatting, data analysis, and visualization. When Claude needs to work ... | Xlsx: Comprehensive spreadsheet creation, editing, and analysis with support for formula... |
145: 
146: ---
147: *Part of the Canonical Agent Skills Hierarchy.*
````

## File: ui-ux/README.md
````markdown
1: # ui-ux
2: 
3: Install the folder as a single skill.
4: 
5: 
6: ## UI source reconciliation
7: 42 canonical guides. See [source inventory](references/ui-source-inventory.md). Source variants are supplemental, not separately installed.
````

## File: ui-ux/SKILL.md
````markdown
 1: ---
 2: name: ui-ux
 3: description: "User research, interaction design, accessibility, usability testing, interface engineering and design intelligence."
 4: ---
 5: # Ui Ux Master Skill
 6: 
 7: Select the smallest relevant guide; respect project requirements, available tools and evidence. Do not apply unrelated guides or assume external dependencies exist.
 8: 
 9: For StyleSeed projects use the separate StyleSeed master; for aesthetics use Design Styles, for tokens use Design System, for product methodology use Layered Design. Missing Interaction Design source: use the existing interaction-flow, gesture, navigation and state-machine guides as complementary guidance, not as recovered original content.
10: 
11: - [accessibility-audit](guides/accessibility-audit/GUIDE.md): Conduct a comprehensive accessibility audit against WCAG guidelines with severity ratings and remediation steps. Use when working with accessibility audit.
12: - [accessibility-test-plan](guides/accessibility-test-plan/GUIDE.md): Create accessibility testing plans covering assistive technologies and WCAG criteria. Use when working with accessibility test plan.
13: - [card-sort-analysis](guides/card-sort-analysis/GUIDE.md): Analyze card sorting results to inform information architecture and navigation structure. Use after conducting open or closed card sort studies. Use when working with card sort analysis.
14: - [click-test-plan](guides/click-test-plan/GUIDE.md): Design click/first-click tests to evaluate navigation and information findability. Use when working with click test plan.
15: - [diary-study-plan](guides/diary-study-plan/GUIDE.md): Design a diary study plan with prompts, duration, participant criteria, and analysis framework. Use when you need to understand user behavior over time in natural contexts.
16: - [doherty-threshold](guides/doherty-threshold/GUIDE.md): Apply the Doherty Threshold — keep system response times under 400ms to maintain user flow and perceived performance. Use when working with doherty threshold.
17: - [error-handling-ux](guides/error-handling-ux/GUIDE.md): Design error prevention, detection, and recovery experiences. Use when working with error handling ux.
18: - [fitts-law](guides/fitts-law/GUIDE.md): Apply Fitts's Law to size and position interactive targets for fast, accurate interaction. Use when working with fitts law.
19: - [form-design](guides/form-design/GUIDE.md): Design forms that minimize friction, prevent errors, and guide users to successful completion. Use when working with form design.
20: - [fortify](guides/fortify/GUIDE.md): Execute fortify tasks, workflows, and automated procedures. Use when working with fortify.
21: - [front-end-developer](guides/front-end-developer/GUIDE.md): Senior Front-End Developer expertise in ReactJS, NextJS, JavaScript, TypeScript, HTML, CSS, and modern UI/UX frameworks. Use when working with front end developer.
22: - [frontend-skill](guides/frontend-skill/GUIDE.md): Execute frontend-skill tasks, workflows, and automated procedures. Use when working with frontend skill.
23: - [frontend-ui-engineering](guides/frontend-ui-engineering/GUIDE.md): Builds production-quality UIs. Use when building or modifying user-facing interfaces. Use when creating components, implementing layouts, managing state, or when the output needs to look and feel production-quality rather than AI-generated.
24: - [gesture-patterns](guides/gesture-patterns/GUIDE.md): Design gesture-based interactions for touch and pointer devices. Use when working with gesture patterns.
25: - [heuristic-evaluation](guides/heuristic-evaluation/GUIDE.md): Conduct expert heuristic evaluations using Nielsen's heuristics and domain-specific criteria. Use when working with heuristic evaluation.
26: - [hicks-law](guides/hicks-law/GUIDE.md): Apply Hick's Law to reduce decision time by limiting the number of simultaneous choices presented to users. Use when working with hicks law.
27: - [information-architecture](guides/information-architecture/GUIDE.md): Design the structure, hierarchy, and navigation model for a product's content and features. Use when working with information architecture.
28: - [interview-script](guides/interview-script/GUIDE.md): Create a structured user interview script with warm-up, core exploration, and wrap-up sections. Use when preparing for user research interviews to ensure consistent, insightful conversations.
29: - [loading-states](guides/loading-states/GUIDE.md): Design loading, skeleton, and progressive content reveal patterns. Use when working with loading states.
30: - [magic-ui-generator](guides/magic-ui-generator/GUIDE.md): Utilizes Magic by 21st.dev to generate, compare, and integrate multiple production-ready UI component variations. Use when working with magic ui generator.
31: - [millers-law](guides/millers-law/GUIDE.md): Apply Miller's Law — chunk information into groups of ~4 to work within working memory limits. Use when working with millers law.
32: - [navigation-patterns](guides/navigation-patterns/GUIDE.md): Select and design navigation patterns that match product structure, user tasks, and platform conventions. Use when working with navigation patterns.
33: - [onboarding-design](guides/onboarding-design/GUIDE.md): Design first-run experiences that get users to value quickly without overwhelming them. Use when working with onboarding design.
34: - [prototype-strategy](guides/prototype-strategy/GUIDE.md): Choose the right prototyping fidelity and method for the design question. Use when working with prototype strategy.
35: - [search-ux](guides/search-ux/GUIDE.md): Design search experiences that help users find what they need, recover from failure, and refine results. Use when working with search ux.
36: - [service-blueprint](guides/service-blueprint/GUIDE.md): Map the end-to-end service delivery system including frontstage actions, backstage processes, and supporting infrastructure. Use when working with service blueprint.
37: - [state-machine](guides/state-machine/GUIDE.md): Model complex UI behavior as finite state machines with states, events, and transitions. Use when working with state machine.
38: - [survey-design](guides/survey-design/GUIDE.md): Design surveys that collect reliable, unbiased quantitative data to validate hypotheses and measure user attitudes at scale. Use when working with survey design.
39: - [test-scenario](guides/test-scenario/GUIDE.md): Write usability test scenarios with tasks, success criteria, and observation guides. Use when working with test scenario.
40: - [ui-skills-root](guides/ui-skills-root/GUIDE.md): Use before UI-related work to select the smallest useful UI Skills context through the ui-skills CLI. Use when working with ui skills root.
41: - [ui-skills](guides/ui-skills/GUIDE.md): Opinionated, evolving constraints to guide agents when building interfaces. Use when working with ui skills.
42: - [ui-ux-designer](guides/ui-ux-designer/GUIDE.md): Create interface designs, wireframes, and design systems. Masters user research, accessibility standards, and modern design tools. Use when working with ui ux designer.
43: - [ui-ux-pro-max](guides/ui-ux-pro-max/GUIDE.md): Comprehensive design guide for web and mobile applications. Use when designing new UI components or pages, choosing color palettes and typography, or reviewing code for UX issues.
44: - [usability-test-plan](guides/usability-test-plan/GUIDE.md): Design a usability test plan with tasks, success metrics, participant criteria, and facilitation guide. Use when planning moderated or unmoderated usability testing sessions.
45: - [user-flow-diagram](guides/user-flow-diagram/GUIDE.md): Create user flow diagrams showing paths, decisions, and branch logic. Use when working with user flow diagram.
46: - [user-persona](guides/user-persona/GUIDE.md): Create refined user personas from research data with demographics, goals, frustrations, and behavioral patterns. Use when synthesizing user research into actionable persona profiles for design decisions.
47: - [ux-audit](guides/ux-audit/GUIDE.md): Audit screens for UX issues using Nielsen's heuristics and modern mobile UX best practices. Use when working with ux audit.
48: - [ux-feedback](guides/ux-feedback/GUIDE.md): Add appropriate user feedback states (loading, success, error, empty) to a component or page. Use when working with ux feedback.
49: - [ux-flow](guides/ux-flow/GUIDE.md): Design user flows and navigation structure following proven UX patterns. Use when working with ux flow.
50: - [ux-persuasion-engineer](guides/ux-persuasion-engineer/GUIDE.md): One sentence - what this skill does and when to invoke it. Use when working with ux persuasion engineer.
51: - [uxui-principles](guides/uxui-principles/GUIDE.md): Evaluate interfaces against 168 research-backed UX/UI principles, detect antipatterns, and inject UX context into AI coding sessions. Use when working with uxui principles.
52: - [wireframe-spec](guides/wireframe-spec/GUIDE.md): Specify wireframe layouts with content priority, component placement, and annotation. Use when working with wireframe spec.
53: 
54: [Source inventory](references/ui-source-inventory.md)
````
