---
name: fumadocs
description: Route Fumadocs documentation site implementation, MDX authoring, component documentation, registry integration, theming, search, localization, article imports and troubleshooting to specialist guides and upstream references.
---
# Fumadocs

Inspect installed package versions, lockfile, framework adapter, content source, locales and project conventions before choosing guidance. Prefer installed-version documentation; the bundled upstream snapshot is historical. Never silently upgrade dependencies. Load only the relevant guide and its referenced resources. Project conventions and user requirements override example-specific instructions. Verify version-sensitive APIs against official documentation when necessary.

## Routing

| Task | Guide |
|---|---|
| Installation, loaders, navigation, configuration and search | [fumadocs-core](guides/fumadocs-core/GUIDE.md) |
| Advanced APIs, integrations, debugging and MDX engineering | [fumadocs-engineer](guides/fumadocs-engineer/GUIDE.md) |
| Layouts, themes, CSS, customization and scenario-based implementation | [fumadocs-ui-css-design](guides/fumadocs-ui-css-design/GUIDE.md) |
| MDX page authoring and project conventions | [fumadocs-mdx-structure](guides/fumadocs-mdx-structure/GUIDE.md) |
| Component previews, usage and installation documentation | [fumadocs-component-docs](guides/fumadocs-component-docs/GUIDE.md) |
| shadcn registry and component distribution | [fumadocs-registry-integration](guides/fumadocs-registry-integration/GUIDE.md) |
| External article extraction, translation, classification and import | [fumadocs-article-importer](guides/fumadocs-article-importer/GUIDE.md) |

For exact upstream APIs, load [snapshot orientation](references/upstream-documentation/GUIDE.md) and [index](references/upstream-documentation/index.md), then the relevant category and source page. Use the snapshot provenance to assess compatibility.

Validate changes with project-specific build, type checks, navigation and rendering tests as applicable. Do not claim tests passed unless run.
