---
name: design-styles
<<<<<<< HEAD
description: Master router for visual design styles and UI aesthetics. Use when selecting, comparing, specifying, implementing, or reviewing brutalism, neo-brutalism, glassmorphism, neumorphism, skeuomorphism, minimalism, retro design, retro-futurism, Frutiger Aero, illustration systems, or design theming.
---

# Design Styles: Master Router

This is the **only installable skill** in the archive. The material in `guides/` is internal reference content, not separate skills.

## Routing procedure

1. Identify the user's requested style or visual objective. Prefer an explicitly named style over inferred aesthetic preferences.
2. Consult the matching guide from the table below; for mixed requests, consult only the applicable guides and synthesize their guidance.
3. For ambiguous styles, compare relevant alternatives briefly and recommend based on product goals, legibility, accessibility, brand, and technical constraints.
4. Use the source guide's design principles, hierarchy, layout, typography, color, texture, motion, and implementation techniques. Adapt specifics to the user's design system and framework rather than blindly copying any example.
5. For requests involving theme variables or light/dark themes, also consult the theming architecture guide.
6. For critiques, separate objective usability/accessibility issues from subjective aesthetic choices. For deliverables, produce the requested artifact; do not create unrelated images or code.

## Specialist guide routing

| Trigger / scope | Internal guide |
| --- | --- |
| Brutalism: raw, unfinished, nonconventional interfaces | [`guides/brutalism-suite/brutalism/guide.md`](guides/brutalism-suite/brutalism/guide.md) |
| Industrial brutalism: mechanical/terminal visual systems | [`guides/brutalism-suite/brutalist-skill/guide.md`](guides/brutalism-suite/brutalist-skill/guide.md) |
| Brutalist typography: oversized type and raw layouts | [`guides/brutalism-suite/brutalist-typography/guide.md`](guides/brutalism-suite/brutalist-typography/guide.md) |
| Neo-brutalism: bold colors, borders, and hard shadows | [`guides/brutalism-suite/neo-brutalism/guide.md`](guides/brutalism-suite/neo-brutalism/guide.md) |
| Frutiger Aero: glossy, nature-forward early-2000s visuals | [`guides/frutiger-aero/guide.md`](guides/frutiger-aero/guide.md) |
| Glassmorphism: translucent layered surfaces and blur | [`guides/glassmorphism/guide.md`](guides/glassmorphism/guide.md) |
| Theming architecture: CSS token systems and multi-theme implementation | [`guides/glassmorphism/theming-architecture/guide.md`](guides/glassmorphism/theming-architecture/guide.md) |
| Illustration style: visual language and illustration system rules | [`guides/illustration-style/guide.md`](guides/illustration-style/guide.md) |
| Premium utilitarian minimalism: editorial, monochrome bento layouts | [`guides/minimalist-skill/guide.md`](guides/minimalist-skill/guide.md) |
| Minimalist UI: restrained editorial interfaces and clean interaction | [`guides/minimalist-ui/guide.md`](guides/minimalist-ui/guide.md) |
| Neumorphism: soft UI, embossed surfaces, controlled lighting | [`guides/neumorphism/guide.md`](guides/neumorphism/guide.md) |
| Retro design: vintage 1960s–1980s graphic language | [`guides/retro-design/guide.md`](guides/retro-design/guide.md) |
| Retro-futurism: space-age, atomic-era, speculative future aesthetics | [`guides/retro-futurism/guide.md`](guides/retro-futurism/guide.md) |
| Skeuomorphism: tactile physical metaphors and realistic materials | [`guides/skeuomorphism/guide.md`](guides/skeuomorphism/guide.md) |

## Important distinctions

- `minimalist-skill` and `minimalist-ui` are complementary source approaches, not duplicate installable skills. Read both when the user requests a broad minimalist treatment.
- The brutalism suite contains separate variants. Select `brutalism` for raw unconventional form, `neo-brutalism` for colorful hard-shadow UI, `brutalist-typography` for typography-led treatment, and `brutalist-skill` for industrial/mechanical UI.
- Glassmorphism's theming-architecture guide is a technical companion, not another visual style.
- Never refer to internal `guides/**/guide.md` files as separately installed skills.

## Skill package architecture

Maintain exactly one `SKILL.md`: this file. When extending the collection, add resources under `guides/` as `guide.md` or other reference files and register them in the routing table. If a future task specifically requests multiple installable skills, build a separate multi-skill archive instead.
=======
description: Select and implement a visual aesthetic for web, mobile, product UI, editorial design, or brand illustration. Use for glassmorphism, neumorphism, skeuomorphism, retro design, retro futurism, Frutiger Aero, brutalism, neo-brutalism, brutalist typography, industrial brutalism, minimalist UI, illustration style, and cross-style theming architecture.
---

# Design Styles

Master router for aesthetic direction and implementation. Load only the guide(s) needed for the task; internal GUIDE.md documents are references, not independently invoked skills.

## Workflow

1. Identify the requested deliverable, existing brand, platform, design system, and aesthetic. If the aesthetic is ambiguous and materially affects the outcome, clarify or present concise options.
2. Select one primary aesthetic from the routing table. Read its full guide before applying its implementation instructions. For a comparison, load only the relevant alternatives; do not combine incompatible rules by default.
3. Load the shared theming reference when implementing tokens, theme switching, light/dark modes, or multiple brands. Preserve the selected aesthetic rather than importing generic example tokens unchanged.
4. Adapt examples to the actual framework, dependencies, assets, and target platform. Preserve the user’s requested deliverable format; do not turn advice into implementation unless requested.
5. Verify visual consistency, readable contrast, responsive behavior, keyboard and focus behavior, accessible semantics and reduced motion as applicable. Report actual verification separately from proposed checks.

## Instruction precedence

- User requirements and established brand direction define the visual intent.
- Accessibility, usability, platform requirements and existing implementation contracts constrain execution; never sacrifice them for a stylistic rule.
- The selected aesthetic guide supplies local visual DNA and implementation techniques. Its prohibitions and mandates do not apply globally.
- Shared theming architecture supports the chosen aesthetic. Optional complementary styles apply only when explicitly requested or clearly compatible.

## Specialist routing

### Dimensional and material design

- [glassmorphism](guides/glassmorphism/GUIDE.md) — Web and App implementation guide for Glassmorphism. Trigger when user wants a frosted glass effect, blurred backgrounds, transparency, or a sleek MacOS-like feel.
- [neumorphism](guides/neumorphism/GUIDE.md) — Web and App implementation guide for Neumorphism (Soft UI). Trigger when user wants soft shadows, extruded appearance, and light source simulation.
- [skeuomorphism](guides/skeuomorphism/GUIDE.md) — Web and App implementation guide for Skeuomorphism. Trigger when user wants UI to mimic real-world objects, realistic textures, or physical metaphors.

### Retro and nostalgic design

- [retro-design](guides/retro-design/GUIDE.md) — Web and App implementation guide for Retro Design (60s-80s). Trigger when user wants vintage aesthetics, warm muted colors, and nostalgic layouts.
- [retro-futurism](guides/retro-futurism/GUIDE.md) — Web and App implementation guide for Retro Futurism. Trigger when user wants vintage future concepts, 1950s space age aesthetics, or atompunk vibes.
- [frutiger-aero](guides/frutiger-aero/GUIDE.md) — Web and App implementation guide for Frutiger Aero. Trigger when user wants glossy gradients, early 2000s nature-inspired tech, glass, and water motifs.

### Brutalist design

- [brutalism](guides/brutalism/GUIDE.md) — Web and App implementation guide for Brutalism. Trigger when user wants a raw appearance, intentionally unfinished look, and rejection of standard design conventions.
- [neo-brutalism](guides/neo-brutalism/GUIDE.md) — Web and App implementation guide for Neo-Brutalism. Trigger when user wants thick borders, hard shadows, bright colors, and a playful yet structured look.
- [brutalist-typography](guides/brutalist-typography/GUIDE.md) — Web and App implementation guide for Brutalist Typography. Trigger when user wants huge fonts, raw presentation, and aggressive layout decisions.
- [industrial-brutalist-ui](guides/industrial-brutalist-ui/GUIDE.md) — Raw mechanical interfaces fusing Swiss typographic print with military terminal aesthetics. Rigid grids, extreme type scale contrast, utilitarian color, analog degradation effects. For data-heavy dashboards, portfolios, or editorial sites that need to feel like declassified blueprints.

### Minimalist and editorial design

- [minimalist-ui](guides/minimalist-ui/GUIDE.md) — Use when creating clean editorial interfaces with warm monochrome palettes, crisp borders, restrained motion, and flat bento layouts.

### Illustration and brand imagery

- [illustration-style](guides/illustration-style/GUIDE.md) — Define an illustration style guide with visual language, color usage, and application rules.

### Shared theming architecture

- [Theming architecture](references/theming-architecture.md) — CSS custom properties, theme switching, multi-brand token contracts and platform integration. Use independently for theming tasks or alongside a selected aesthetic.

## Routing distinctions

- Retro Design emphasizes warm analog nostalgia (60s–80s); Retro Futurism emphasizes imagined mid-century futures; Frutiger Aero emphasizes glossy early-2000s nature-inspired technology.
- Brutalism emphasizes raw structure; Neo-Brutalism adds bold colors and hard offset shadows; Brutalist Typography emphasizes aggressive type scale; Industrial Brutalist UI emphasizes rigid grids and tactical telemetry (also discoverable as brutalist-skill).
- Minimalist UI (also minimalist-skill) is the canonical editorial minimalism guide.
- For texture overlays, load Retro Design and its [noise texture](guides/retro-design/assets/noise-texture.png) and [film grain](guides/retro-design/assets/film_grain.png). These are supplied assets, not assumptions about target-project paths.

## Scope

Use this skill for aesthetic identity and style implementation. Visual Composition is complementary for spatial arrangement, hierarchy, perceptual principles and visual validation; it is not a required dependency. Do not load unrelated styles automatically.
>>>>>>> 0ff0f54 (Commit)
