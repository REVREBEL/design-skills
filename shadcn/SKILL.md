---
name: shadcn
description: Implement, migrate, review and troubleshoot shadcn UI components, registries, layouts, CLI, MCP, Next.js and Tailwind integrations.
---
# shadcn master router

Inspect package.json, lockfile, components.json, framework, Tailwind version, aliases, and Radix or Base UI selection. Read the core guide first for CLI and registry operations; use only the relevant specialists below. Project configuration and current compatible core guidance override historical examples. Use authorized registries only; preview changes, preserve authentication, never overwrite existing files without explicit approval. Candidate comparisons are optional, not a mandatory three-variant process. Do not migrate framework versions implicitly. Verify actual keyboard, focus, responsive and accessibility behavior.

## Routing

- [shadcn-core](guides/shadcn-core/GUIDE.md): CLI, presets, MCP, registry, configuration.

- [shadcn-ui](guides/shadcn-ui/GUIDE.md): Component integration, forms, recipes, customization.

- [shadcn-component-discovery](guides/shadcn-component-discovery/GUIDE.md): Find registry components.

- [shadcn-registry-first](guides/shadcn-registry-first/GUIDE.md): Compare registry candidates.

- [shadcn-component-boundaries](guides/shadcn-component-boundaries/GUIDE.md): Component ownership and placement.

- [shadcn-component-review](guides/shadcn-component-review/GUIDE.md): Review quality and accessibility.

- [shadcn-layouts](guides/shadcn-layouts/GUIDE.md): Grid, flex, overflow, scrolling.

- [tailwind-v4-shadcn](guides/tailwind-v4-shadcn/GUIDE.md): Vite and Tailwind v4 integration.

- [nextjs-shadcn](guides/nextjs-shadcn/GUIDE.md): Next.js interface direction.

- [nextjs-shadcn-builder](guides/nextjs-shadcn-builder/GUIDE.md): Frontend migration and scaffolding.

For general codebase audits use the separate Engineering Improvement skill. Missing upstream references are documented in README.md.
