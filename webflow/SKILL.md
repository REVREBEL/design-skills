---
name: webflow-master
<<<<<<< HEAD
description: Route Webflow tasks to the relevant guide for CMS and publishing, React Code Components, DevLink, Designer Extensions, or Webflow Cloud.
=======
description: Route Webflow workflows for CMS architecture, migration and content management, site operations and safe publishing, Designer and Figma implementation, Flowkit and IX3 interactions, accessibility and site audits, assets and links, React Code Components, CLI and DevLink, Designer Extensions, Webflow Cloud, MCP onboarding, and Webflow UI styling.
>>>>>>> 0ff0f54 (Commit)
---

# Webflow Master

Identify the workspace, site, environment, and surface that owns the change. Open the guide for the requested workflow. Verify version-sensitive commands and capabilities against the installed tooling and current Webflow documentation. Verify the result in the intended consumer or environment.

<<<<<<< HEAD
| Task | Guide |
| --- | --- |
| CMS, pages, assets, ecommerce, and publishing | [Webflow automation](guides/webflow-automation/GUIDE.md) |
=======
## Routing rules

Use the most specific guide first. Prefer CMS best practices for architecture, University guides for guided planning and migration, and collection setup or bulk updates for implementation. The collections playbook is supplementary. For general automation use the automation guide; for publishing load safe publish before going live. Use Cloud CLI for local-source projects and Cloud apps MCP for GitHub-source app management. Read the selected guide and its relevant supporting references, then load additional guides in workflow order.

## CMS architecture and content management

| Task | Guide |
| --- | --- |
| Reference consolidated collection and component workflows | [Collections playbook](guides/webflow-collections/GUIDE.md) |
| Plan or troubleshoot CMS architecture, relationships and content structure | [CMS best practices](guides/webflow-mcp-cms-best-practices/GUIDE.md) |
| Create CMS collections and configure fields and relationships | [Collection setup](guides/webflow-mcp-cms-collection-setup/GUIDE.md) |
| Create or update CMS items in bulk with validation and diff preview | [Bulk CMS updates](guides/webflow-mcp-bulk-cms-update/GUIDE.md) |
| Compress or convert CMS image fields to WebP or AVIF | [CMS image compression](guides/webflow-mcp-compress-cms-image/GUIDE.md) |
| Plan migration of existing content into Webflow CMS and generate a portable implementation skill | [CMS migration planning](guides/webflow-university-migrate-cms/GUIDE.md) |
| Guide planning a new CMS architecture and generate a portable implementation skill | [New CMS planning](guides/webflow-university-new-cms-plan/GUIDE.md) |

## Site operations and publishing

| Task | Guide |
| --- | --- |
| CMS, pages, assets, ecommerce, and publishing | [Webflow automation](guides/webflow-automation/GUIDE.md) |
| Manage site or page custom scripts, analytics and tracking | [Custom code management](guides/webflow-mcp-custom-code-management/GUIDE.md) |
| Review and triage open site comment threads | [Review comments](guides/webflow-mcp-review-comments/GUIDE.md) |
| Preview changes, run checks and obtain confirmation before publishing | [Safe publish](guides/webflow-mcp-safe-publish/GUIDE.md) |
| Inspect Enterprise site activity logs and summarize changes | [Site activity](guides/webflow-mcp-site-activity/GUIDE.md) |

## Designer, Figma and interactions

| Task | Guide |
| --- | --- |
| Create or inspect Designer pages, layouts, elements, components, styles and properties | [Designer tools](guides/webflow-mcp-designer-tools/GUIDE.md) |
| Implement Figma designs as live Webflow elements, pages and styles | [Figma to Webflow](guides/webflow-mcp-figma-to-webflow/GUIDE.md) |
| Apply or audit Flowkit CSS class naming | [Flowkit naming](guides/webflow-mcp-flowkit-naming/GUIDE.md) |
| Create, inspect, update or delete IX3 GSAP animations and triggers | [Interactions](guides/webflow-mcp-interactions/GUIDE.md) |

## Auditing and optimization

| Task | Guide |
| --- | --- |
| Audit WCAG accessibility, keyboard navigation, headings, forms and focus | [Accessibility audit](guides/webflow-mcp-accessibility-audit/GUIDE.md) |
| Audit asset names, image alt text and asset SEO | [Asset audit](guides/webflow-mcp-asset-audit/GUIDE.md) |
| Find and fix broken or insecure internal and external links | [Link checker](guides/webflow-mcp-link-checker/GUIDE.md) |
| Audit overall site structure, pages, CMS and health | [Site audit](guides/webflow-mcp-site-audit/GUIDE.md) |

## React Code Components

| Task | Guide |
| --- | --- |
>>>>>>> 0ff0f54 (Commit)
| Overview of React Code Components and supporting references | [Code Components](guides/webflow-code-components/GUIDE.md) |
| Initialize a local Code Components project | [Local setup](guides/webflow-code-component-local-dev-setup/GUIDE.md) |
| Scaffold a component | [Scaffold](guides/webflow-code-component-component-scaffold/GUIDE.md) |
| Convert an existing React component | [Conversion](guides/webflow-code-component-convert-component/GUIDE.md) |
| Review component architecture and authoring options | [Component audit](guides/webflow-code-component-component-audit/GUIDE.md) |
| Find library commands and build options | [Code Components CLI](guides/webflow-cli-code-component/GUIDE.md) |
| Validate before sharing | [Pre-deployment check](guides/webflow-code-component-pre-deploy-check/GUIDE.md) |
| Share a library and verify it in Designer | [Deployment](guides/webflow-code-component-deploy-guide/GUIDE.md) |
| Debug a failed build, share, or import | [Troubleshooting](guides/webflow-code-component-troubleshoot-deploy/GUIDE.md) |
<<<<<<< HEAD
| Export Designer components to React | [DevLink export](guides/webflow-cli-devlink/GUIDE.md) |
| Build tools that run in Designer | [Designer Extensions](guides/webflow-cli-designer-extension/GUIDE.md) |
| Initialize, build, or deploy a Cloud app | [Webflow Cloud](guides/webflow-cli-cloud/GUIDE.md) |
=======

## CLI, DevLink and Designer Extensions

| Task | Guide |
| --- | --- |
| Diagnose CLI installation, authentication, build or bundle failures | [CLI troubleshooting](guides/webflow-cli-troubleshooter/GUIDE.md) |
| Export Designer components to React | [DevLink export](guides/webflow-cli-devlink/GUIDE.md) |
| Build tools that run in Designer | [Designer Extensions](guides/webflow-cli-designer-extension/GUIDE.md) |

## Webflow Cloud

| Task | Guide |
| --- | --- |
| Initialize, build, or deploy a Cloud app | [Webflow Cloud](guides/webflow-cli-cloud/GUIDE.md) |
| Create GitHub-source Cloud apps; inspect environments, deployment status, retry or rollback via MCP | [Cloud apps MCP](guides/webflow-mcp-cloud-apps/GUIDE.md) |

## Learning and onboarding

| Task | Guide |
| --- | --- |
| Guide a first MCP connection and workflow with prompt coaching | [MCP onboarding](guides/webflow-university-mcp-getting-started/GUIDE.md) |

## UI design and styling

| Task | Guide |
| --- | --- |
>>>>>>> 0ff0f54 (Commit)
| Design an interface inspired by Webflow's own UI | [Webflow UI style](guides/webflow-ui-skills/GUIDE.md) |

Treat archive-specific connectors and command examples as references. Use the project's existing authentication and connected tooling where supported. For multi-step tasks, load the relevant guides in execution order.

## Import and discovery

This package exposes only one installable skill (`SKILL.md`). All specialized guides are internal Markdown resources under `guides/`. Read the guide selected by the routing table; do not register guide files as independent skills.
