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
- Only files matching these patterns are included: nextjs/**/*
- Files matching these patterns are excluded: *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
nextjs/
  guides/
    next-forge/
      references/
        architecture.md
        customization.md
        packages.md
        setup.md
      GUIDE.md
    nextjs-app-router-fundamentals/
      GUIDE.md
    nextjs-app-router-patterns/
      resources/
        implementation-playbook.md
      GUIDE.md
    nextjs-authjs/
      GUIDE.md
    nextjs-best-practices/
      async-patterns.md
      bundling.md
      data-patterns.md
      debug-tricks.md
      directives.md
      error-handling.md
      file-conventions.md
      font.md
      functions.md
      GUIDE.md
      hydration-error.md
      image.md
      metadata.md
      parallel-routes.md
      route-handlers.md
      rsc-boundaries.md
      runtime-selection.md
      scripts.md
      self-hosting.md
      suspense-boundaries.md
    nextjs-cache-architecture/
      assets/
        revalidate.ts
        SuspenseOnSearchParams.tsx
        tags.ts
      evals/
        evals.json
      references/
        core-concepts.md
        debugging-and-checklist.md
        migration-from-unstable-cache.md
        personalized-content.md
      scripts/
        audit.mjs
      GUIDE.md
      overlay.yaml
    nextjs-clerk-auth/
      app/
        layout.tsx
        page.tsx
      GUIDE.md
      package.json
      proxy.ts
      tsconfig.json
    nextjs-code-review/
      references/
        app-router-patterns.md
        performance.md
        server-components.md
      GUIDE.md
    nextjs-data-fetching/
      references/
        caching-strategies.md
        client-fetching.md
        data-fetching.md
        error-boundaries.md
        error-loading-states.md
        react-query.md
        server-actions.md
      GUIDE.md
    nextjs-framework/
      GUIDE.md
    nextjs-seo-indexing/
      GUIDE.md
    react-nextjs-development/
      references/
        typescript-conventions.md
      GUIDE.md
  templates/
    nextjs-fullstack/
      TEMPLATE.md
    nextjs-saas/
      TEMPLATE.md
    nextjs-static/
      TEMPLATE.md
  README.md
  SKILL.md
````

# Files

## File: nextjs/guides/next-forge/references/architecture.md
````markdown
  1: # Architecture
  2: 
  3: ## Monorepo Structure
  4: 
  5: next-forge uses Turborepo to manage a monorepo with apps and packages.
  6: 
  7: ```
  8: next-forge/
  9: ├── apps/
 10: │   ├── app/          # Main SaaS app (port 3000)
 11: │   ├── web/          # Marketing site (port 3001)
 12: │   ├── api/          # Serverless API (port 3002)
 13: │   ├── email/        # Email preview (port 3003)
 14: │   ├── docs/         # Documentation (port 3004)
 15: │   ├── storybook/    # Component workshop (port 6006)
 16: │   └── studio/       # Prisma Studio (port 3005)
 17: ├── packages/
 18: │   ├── ai/                    # AI/LLM integration
 19: │   ├── analytics/             # PostHog, Google Analytics, Vercel Analytics
 20: │   ├── auth/                  # Clerk authentication
 21: │   ├── cms/                   # BaseHub CMS
 22: │   ├── collaboration/         # Liveblocks real-time features
 23: │   ├── cron/                  # Vercel cron jobs
 24: │   ├── database/              # Prisma + Neon PostgreSQL
 25: │   ├── design-system/         # shadcn/ui component library
 26: │   ├── email/                 # Resend + React Email
 27: │   ├── feature-flags/         # Vercel Flags SDK + PostHog
 28: │   ├── internationalization/  # Languine i18n
 29: │   ├── next-config/           # Shared Next.js configuration
 30: │   ├── notifications/         # Knock notification platform
 31: │   ├── observability/         # Sentry + BetterStack
 32: │   ├── payments/              # Stripe integration
 33: │   ├── rate-limit/            # Rate limiting utilities
 34: │   ├── security/              # Arcjet WAF + bot detection
 35: │   ├── seo/                   # Metadata, sitemap, JSON-LD
 36: │   ├── storage/               # Vercel Blob
 37: │   ├── typescript-config/     # Shared TS configs
 38: │   └── webhooks/              # Svix outbound + Stripe/Clerk inbound
 39: ├── turbo.json
 40: └── package.json
 41: ```
 42: 
 43: ## Apps
 44: 
 45: ### app (Port 3000)
 46: The main user-facing SaaS application. Includes authentication via Clerk, database access via Prisma, collaboration features via Liveblocks, and notification feeds via Knock. Contains authenticated route layouts with security middleware.
 47: 
 48: ### web (Port 3001)
 49: The marketing website. Integrates BaseHub CMS for blog posts and content, SEO optimization with metadata and sitemap generation, analytics tracking, and internationalization support.
 50: 
 51: ### api (Port 3002)
 52: Serverless API endpoints for webhooks (Stripe, Clerk), cron jobs, and any dedicated API routes. Deployed as a separate Vercel project.
 53: 
 54: ### email (Port 3003)
 55: React Email preview server for developing and testing email templates. Templates are React components in the `@repo/email` package.
 56: 
 57: ### docs (Port 3004)
 58: Documentation site built with Mintlify. Requires the Mintlify CLI for local preview.
 59: 
 60: ### storybook (Port 6006)
 61: Storybook instance for previewing and testing design system components in isolation.
 62: 
 63: ### studio (Port 3005)
 64: Prisma Studio provides a visual interface for browsing and editing database records.
 65: 
 66: ## Package Naming
 67: 
 68: All packages use the `@repo/<name>` convention:
 69: 
 70: ```typescript
 71: import { database } from '@repo/database';
 72: import { auth } from '@repo/auth';
 73: import { stripe } from '@repo/payments';
 74: ```
 75: 
 76: Import from specific subpaths when needed:
 77: 
 78: ```typescript
 79: import { analytics } from '@repo/analytics/server';
 80: import { upload } from '@repo/storage/client';
 81: import { log } from '@repo/observability/log';
 82: ```
 83: 
 84: ## Turborepo Pipeline
 85: 
 86: Defined in `turbo.json`:
 87: 
 88: | Task | Dependencies | Outputs | Cached | Persistent |
 89: |------|-------------|---------|--------|------------|
 90: | `build` | `^build`, `test` | `.next`, `storybook-static`, `.react-email` | Yes | No |
 91: | `test` | `^test` | — | Yes | No |
 92: | `analyze` | `^analyze` | — | Yes | No |
 93: | `dev` | — | — | No | Yes |
 94: | `translate` | `^translate` | — | No | No |
 95: 
 96: Global dependencies include `.env.*local` files. Environment mode is loose. The `dev` task is persistent and never cached.
 97: 
 98: ## Root Scripts
 99: 
100: | Command | Description |
101: |---------|-------------|
102: | `bun run dev` | Start all apps in development mode |
103: | `bun run build` | Build all apps and packages |
104: | `bun run test` | Run tests across the monorepo |
105: | `bun run lint` | Check code style (Ultracite/Biome) |
106: | `bun run format` | Fix code style |
107: | `bun run analyze` | Run bundle analysis |
108: | `bun run translate` | Run i18n translation via Languine |
109: | `bun run boundaries` | Check Turborepo workspace boundary violations |
110: | `bun run bump-deps` | Update all dependencies |
111: | `bun run bump-ui` | Update shadcn/ui components |
112: | `bun run migrate` | Push database schema (format, generate, db push) |
113: | `bun run clean` | Remove node_modules across the monorepo |
114: | `bun run changeset` | Manage changesets for releases |
115: | `bun run release` | Publish using changesets |
116: 
117: ## Filtering
118: 
119: Run commands for a specific app or package:
120: 
121: ```bash
122: bun dev --filter app         # Only the main app
123: bun dev --filter web         # Only the marketing site
124: bun build --filter @repo/database  # Only the database package
125: ```
126: 
127: ## Build Outputs
128: 
129: - `.next/` — Next.js build output (per app)
130: - `storybook-static/` — Storybook static export
131: - `.react-email/` — Compiled email templates
132: - `**/generated/**` — Auto-generated files (Prisma client, BaseHub SDK)
````

## File: nextjs/guides/next-forge/references/customization.md
````markdown
  1: # Customization
  2: 
  3: ## Swapping Providers
  4: 
  5: next-forge is designed to be modular. Each integration can be replaced by modifying its corresponding package.
  6: 
  7: ### Database / ORM
  8: 
  9: **Default**: Prisma + Neon PostgreSQL
 10: 
 11: **Alternatives**:
 12: - **Drizzle** — Replace Prisma schema with Drizzle schema definitions. Update `@repo/database` exports to use Drizzle client.
 13: - **PlanetScale** — Change the Prisma datasource provider or use PlanetScale's serverless driver.
 14: - **Supabase** — Use Supabase's PostgreSQL connection string as `DATABASE_URL`, or swap to the Supabase client SDK.
 15: - **Turso** — Use Turso's libSQL adapter with Prisma or Drizzle.
 16: - **EdgeDB** — Replace Prisma with EdgeDB's schema and query builder.
 17: - **Prisma Postgres** — Use Prisma's managed PostgreSQL service.
 18: 
 19: To swap: update `packages/database/`, change the client export, and update `DATABASE_URL`.
 20: 
 21: ### Authentication
 22: 
 23: **Default**: Clerk
 24: 
 25: **Alternatives**:
 26: - **Supabase Auth** — Replace `@repo/auth` with Supabase Auth client. Update middleware and session handling.
 27: - **Auth.js** — Implement Auth.js (NextAuth v5) with chosen providers. Update session access patterns.
 28: - **Better Auth** — Use Better Auth's session management. Update `@repo/auth` exports.
 29: 
 30: To swap: replace `packages/auth/`, update the `AuthProvider` in the design system, and update webhook handlers.
 31: 
 32: ### CMS
 33: 
 34: **Default**: BaseHub
 35: 
 36: **Alternatives**:
 37: - **Content Collections** — Use local MDX/Markdown files with content collections. Remove BaseHub SDK dependency.
 38: 
 39: To swap: replace `packages/cms/` with the new CMS client and update content queries in the `web` app.
 40: 
 41: ### Payments
 42: 
 43: **Default**: Stripe
 44: 
 45: **Alternatives**:
 46: - **Paddle** — Replace Stripe SDK with Paddle SDK. Update webhook handlers at `/api/webhooks/payments`.
 47: - **Lemon Squeezy** — Replace Stripe SDK with Lemon Squeezy SDK. Update webhook verification logic.
 48: 
 49: To swap: update `packages/payments/`, replace the webhook handler in `apps/api/`, and update pricing page logic.
 50: 
 51: ### Design System
 52: 
 53: **Default**: shadcn/ui (New York style, neutral colors)
 54: 
 55: **Alternatives**:
 56: - **Tailwind Catalyst** — Replace shadcn/ui components with Catalyst components.
 57: - Any Tailwind-based component library can be integrated.
 58: 
 59: To swap: replace components in `packages/design-system/`. Keep `DesignSystemProvider` as the wrapper.
 60: 
 61: ### Email
 62: 
 63: **Default**: Resend + React Email
 64: 
 65: To swap: replace the `resend` client in `packages/email/` with another provider SDK (SendGrid, Postmark, AWS SES). Keep React Email templates as they compile to standard HTML.
 66: 
 67: ### Documentation
 68: 
 69: **Default**: Mintlify
 70: 
 71: **Alternative**: Fumadocs — MDX-based documentation framework for Next.js.
 72: 
 73: To swap: replace the `docs` app with a Fumadocs Next.js app.
 74: 
 75: ### Notifications
 76: 
 77: **Default**: Knock
 78: 
 79: **Alternative**: Novu — similar workflow-based notification platform.
 80: 
 81: To swap: replace `packages/notifications/` with the new provider's SDK and update workflow triggers.
 82: 
 83: ### Code Formatting
 84: 
 85: **Default**: Ultracite (Biome-based)
 86: 
 87: **Alternative**: ESLint configurations.
 88: 
 89: Commands remain the same: `bun run lint`, `bun run format`.
 90: 
 91: ## Deployment to Vercel
 92: 
 93: ### Project Setup
 94: 
 95: Create three separate Vercel projects, one for each deployable app:
 96: 
 97: 1. **app** — Root directory: `apps/app`
 98: 2. **web** — Root directory: `apps/web`
 99: 3. **api** — Root directory: `apps/api`
100: 
101: For each project:
102: 1. Import the repository in Vercel.
103: 2. Set the Root Directory to the app's path (e.g., `apps/app`).
104: 3. Vercel auto-detects the Next.js framework.
105: 4. Add all required environment variables.
106: 5. Deploy.
107: 
108: ### Environment Variables on Vercel
109: 
110: Use Vercel Team Environment Variables to share common variables across projects (e.g., `DATABASE_URL`, Stripe keys). This avoids duplicating values per project.
111: 
112: Recommended: install the BetterStack and Sentry Vercel integrations to auto-inject their environment variables.
113: 
114: ### Production URLs
115: 
116: Update inter-app URL variables to production domains:
117: 
118: ```bash
119: NEXT_PUBLIC_APP_URL="https://app.yourdomain.com"
120: NEXT_PUBLIC_WEB_URL="https://www.yourdomain.com"
121: NEXT_PUBLIC_API_URL="https://api.yourdomain.com"
122: NEXT_PUBLIC_DOCS_URL="https://docs.yourdomain.com"
123: ```
124: 
125: ### Preview Deployments
126: 
127: Three strategies for preview environment inter-app communication:
128: 
129: 1. **Point to production** — Preview apps use production URLs for other apps. Simplest setup.
130: 2. **Branch-based URLs** — Use Vercel's deterministic branch URLs derived from `VERCEL_GIT_COMMIT_REF`. Each branch gets a stable preview URL.
131: 3. **Manual override** — Set custom URLs per preview deployment in Vercel project settings.
132: 
133: ## Adding New Apps
134: 
135: 1. Create a new directory under `/apps/`.
136: 2. Initialize a Next.js app (or other framework).
137: 3. Add `@repo/*` package dependencies as needed.
138: 4. Add the app to `turbo.json` if it needs custom pipeline tasks.
139: 5. Assign a unique development port.
140: 
141: ## Adding New Packages
142: 
143: 1. Create a new directory under `/packages/`.
144: 2. Add a `package.json` with the `@repo/<name>` naming convention.
145: 3. Export the package's public API.
146: 4. Add a `keys.ts` file if the package requires environment variables (use `@t3-oss/env-nextjs` with Zod).
147: 5. Add the package as a dependency in consuming apps.
148: 
149: ## Design System Theming
150: 
151: ### Colors
152: 
153: The design system uses CSS custom properties for theming. Edit the theme in the design system's global CSS file. shadcn/ui provides a theme generator at ui.shadcn.com/themes.
154: 
155: ### Dark Mode
156: 
157: Dark mode is handled by `next-themes` via `DesignSystemProvider`. The provider supports system preference detection and manual theme toggling. Use the `dark:` Tailwind prefix for dark mode styles.
158: 
159: ### Fonts
160: 
161: Font configuration is centralized in the design system package. Update the font imports and CSS variables to change the application font.
162: 
163: ### Adding Components
164: 
165: Add new shadcn/ui components:
166: 
167: ```bash
168: npx shadcn@latest add [component] -c packages/design-system
169: ```
170: 
171: Create custom compound components following the composable pattern:
172: 
173: ```typescript
174: import { Banner, BannerContent, BannerTitle, BannerDescription } from '@repo/design-system/components/banner';
175: ```
176: 
177: ## Extending Features
178: 
179: ### Adding API Routes
180: 
181: Add routes in `apps/api/app/` following Next.js App Router conventions. Export named HTTP method handlers (`GET`, `POST`, etc.).
182: 
183: ### Adding Cron Jobs
184: 
185: 1. Create a route at `apps/api/app/cron/[job-name]/route.ts` with a `GET` handler.
186: 2. Add the schedule to `apps/api/vercel.json`:
187:    ```json
188:    { "path": "/cron/job-name", "schedule": "0 * * * *" }
189:    ```
190: 
191: ### Adding Webhook Handlers
192: 
193: Create routes in `apps/api/app/webhooks/` for inbound webhooks. Verify signatures using the provider's SDK.
194: 
195: ### Adding Feature Flags
196: 
197: 1. Define the flag in `packages/feature-flags/index.ts` using `createFlag('key')`.
198: 2. Create the flag in PostHog.
199: 3. Use it: `const enabled = await myFlag()`.
200: 
201: ### Adding Email Templates
202: 
203: Create React components in the email package. Preview them at `http://localhost:3003`. Use the `resend` client to send them.
````

## File: nextjs/guides/next-forge/references/packages.md
````markdown
  1: # Packages
  2: 
  3: All packages live in `/packages/` and are imported as `@repo/<name>`.
  4: 
  5: ## Authentication (`@repo/auth`)
  6: 
  7: **Provider**: Clerk
  8: 
  9: Handles user authentication, organization management, and session handling.
 10: 
 11: **Key exports**:
 12: - `AuthProvider` — wrapped inside `DesignSystemProvider`
 13: - Pre-built Clerk components: `<OrganizationSwitcher>`, `<UserButton>`, `<SignIn>`, `<SignUp>`
 14: 
 15: **Webhooks**: Clerk sends user lifecycle events to `POST /api/webhooks/auth` (handled in the `api` app). Events include user creation, updates, and deletion.
 16: 
 17: **Swappable to**: Supabase Auth, Auth.js, Better Auth.
 18: 
 19: ## Database (`@repo/database`)
 20: 
 21: **ORM**: Prisma
 22: **Default provider**: Neon PostgreSQL
 23: 
 24: **Key exports**:
 25: - `database` — Prisma client instance
 26: 
 27: **Usage**:
 28: ```typescript
 29: import { database } from '@repo/database';
 30: const users = await database.user.findMany();
 31: ```
 32: 
 33: **Schema**: `packages/database/prisma/schema.prisma`
 34: **Migrations**: `bun run migrate` (format → generate → db push)
 35: 
 36: **Swappable to**: Drizzle, PlanetScale, Supabase, Turso, EdgeDB, Prisma Postgres.
 37: 
 38: ## Payments (`@repo/payments`)
 39: 
 40: **Provider**: Stripe
 41: 
 42: **Key exports**:
 43: - `stripe` — Stripe client instance (optional chaining: `stripe?.prices.list()`)
 44: 
 45: **Features**: Subscriptions, one-time payments, Stripe Radar fraud prevention.
 46: 
 47: **Webhooks**: `POST /api/webhooks/payments` handles Stripe events (payment success, subscription changes, etc.).
 48: 
 49: **Swappable to**: Paddle, Lemon Squeezy.
 50: 
 51: ## Email (`@repo/email`)
 52: 
 53: **Provider**: Resend + React Email
 54: 
 55: **Key exports**:
 56: - `resend` — Resend client instance
 57: 
 58: **Usage**:
 59: ```typescript
 60: import { resend } from '@repo/email';
 61: import { WelcomeEmail } from '@repo/email/templates/welcome';
 62: 
 63: await resend?.emails.send({
 64:   from: 'hello@example.com',
 65:   to: 'user@example.com',
 66:   subject: 'Welcome',
 67:   react: <WelcomeEmail />,
 68: });
 69: ```
 70: 
 71: **Templates**: React components in the email package. Preview at `http://localhost:3003`.
 72: 
 73: ## CMS (`@repo/cms`)
 74: 
 75: **Provider**: BaseHub
 76: 
 77: **Key exports**:
 78: - `Feed`, `Body`, `TableOfContents`, `Image`, `Toolbar` — content rendering components
 79: 
 80: **Setup**: Fork the `basehub/next-forge` template, generate a Read Token, set `BASEHUB_TOKEN`.
 81: 
 82: **Features**: Type-safe content queries, Draft Mode preview, on-demand revalidation via webhooks.
 83: 
 84: **Swappable to**: Content Collections.
 85: 
 86: ## Design System (`@repo/design-system`)
 87: 
 88: **Library**: shadcn/ui (New York style, neutral colors)
 89: 
 90: **Key exports**:
 91: - `DesignSystemProvider` — wraps tooltip, toast, analytics, auth, and theme providers
 92: - Full component library (Button, Dialog, Form, Table, etc.)
 93: - Font configuration
 94: - Utility hooks
 95: 
 96: **Add components**:
 97: ```bash
 98: npx shadcn@latest add [component] -c packages/design-system
 99: ```
100: 
101: **Update components**:
102: ```bash
103: bun run bump-ui
104: ```
105: 
106: **Dark mode**: Integrated via `next-themes`. The provider handles theme switching.
107: 
108: ## Analytics (`@repo/analytics`)
109: 
110: **Web analytics**: Vercel Web Analytics (enable in dashboard), Google Analytics (via `NEXT_PUBLIC_GA_MEASUREMENT_ID`).
111: 
112: **Product analytics**: PostHog (default).
113: 
114: **Key exports**:
115: - `analytics` from `@repo/analytics/server` — server-side tracking
116: - `analytics` from `@repo/analytics/posthog/client` — client-side tracking
117: 
118: **Usage**:
119: ```typescript
120: import { analytics } from '@repo/analytics/server';
121: analytics?.capture({ event: 'user_signed_up', distinctId: userId });
122: ```
123: 
124: **Ad-blocker bypass**: PostHog requests are reverse-proxied through Next.js rewrites (`/ingest/*`).
125: 
126: ## Observability (`@repo/observability`)
127: 
128: **Error tracking**: Sentry — captures exceptions and performance data.
129: 
130: **Logging**: BetterStack Logs in production, console in development.
131: 
132: **Key exports**:
133: - `log` from `@repo/observability/log` — logging interface (`log.info()`, `log.error()`, etc.)
134: - Sentry configuration via `instrumentation.ts` and `sentry.client.config.ts`
135: 
136: **Uptime monitoring**: BetterStack integration.
137: 
138: **Sentry tunneling**: Requests proxied through rewrites to bypass ad-blockers.
139: 
140: ## Storage (`@repo/storage`)
141: 
142: **Provider**: Vercel Blob
143: 
144: **Key exports**:
145: - `put` from `@repo/storage` — server-side upload
146: - `upload` from `@repo/storage/client` — client-side upload
147: 
148: **Note**: Server uploads are limited to 4.5MB. Use client uploads for larger files.
149: 
150: ## Security (`@repo/security`)
151: 
152: **Provider**: Arcjet
153: 
154: **Features**: Bot detection, Shield WAF (SQL injection, XSS, OWASP Top 10 prevention), rate limiting, IP geolocation.
155: 
156: **Configuration**: Central client at `@repo/security`, extended per app with specific rules.
157: 
158: **Bot policy**: Allows search engines and preview generators; blocks scrapers and AI crawlers.
159: 
160: **Web app**: Security middleware runs on all non-static routes.
161: **Main app**: Security checks in the authenticated layout.
162: 
163: **Usage**:
164: ```typescript
165: const decision = await aj.protect(request);
166: if (decision.isDenied()) {
167:   // handle denial
168: }
169: ```
170: 
171: ## SEO (`@repo/seo`)
172: 
173: **Key exports**:
174: - `createMetadata` from `@repo/seo/metadata` — generates Next.js metadata with deep merge
175: 
176: **Usage**:
177: ```typescript
178: import { createMetadata } from '@repo/seo/metadata';
179: export const metadata = createMetadata({
180:   title: 'Page Title',
181:   description: 'Page description',
182: });
183: ```
184: 
185: **Sitemap**: Auto-generated at build time. Scans `/app`, `/content/blog`, `/content/legal`. Filters `_` and `()` directories.
186: 
187: **JSON-LD**: Structured data support for search engines.
188: 
189: **Security headers**: Nosecone integration via `@repo/security/middleware`.
190: 
191: ## Feature Flags (`@repo/feature-flags`)
192: 
193: **System**: Vercel Flags SDK + PostHog
194: 
195: **Define flags** in `packages/feature-flags/index.ts`:
196: ```typescript
197: export const myFlag = createFlag('myFlagKey');
198: ```
199: 
200: **Usage**:
201: ```typescript
202: const isEnabled = await myFlag();
203: ```
204: 
205: Flags require an authenticated user context. Override flags in development via the Vercel Toolbar.
206: 
207: ## Internationalization (`@repo/internationalization`)
208: 
209: **Provider**: Languine
210: 
211: **Configuration**: `languine.json` defines source and target locales.
212: 
213: **Dictionaries**: TypeScript files per locale. Non-source locales are auto-translated.
214: 
215: **Usage**:
216: ```typescript
217: const dict = await getDictionary(locale);
218: ```
219: 
220: **Routing**: Language-specific paths (`/en/about`, `/fr/about`) with automatic language detection.
221: 
222: **Middleware**: `internationalizationMiddleware` configured for the `web` app.
223: 
224: **Translate**: `bun run translate`
225: 
226: ## Webhooks (`@repo/webhooks`)
227: 
228: ### Inbound
229: - **Stripe**: `POST /api/webhooks/payments` — payment and subscription events
230: - **Clerk**: `POST /api/webhooks/auth` — user lifecycle events
231: - **Local testing**: Stripe CLI auto-forwards to localhost
232: 
233: ### Outbound
234: **Provider**: Svix
235: 
236: **Key exports**:
237: - `webhooks.send(eventType, data)` — send a webhook event
238: - `webhooks.getAppPortal()` — get embeddable webhook management portal URL
239: 
240: Uses organization ID as the Svix app UID (stateless design).
241: 
242: ## Cron Jobs (`@repo/cron`)
243: 
244: **Platform**: Vercel Cron
245: 
246: **Location**: `apps/api/app/cron/[job-name]/route.ts`
247: 
248: **Configuration**: `apps/api/vercel.json`
249: 
250: ```json
251: { "path": "/cron/keep-alive", "schedule": "0 1 * * *" }
252: ```
253: 
254: Cron routes must use the `GET` HTTP method. Test locally via direct HTTP GET.
255: 
256: ## Notifications (`@repo/notifications`)
257: 
258: **Provider**: Knock
259: 
260: **Key exports**:
261: - `notifications.workflows.trigger(workflowKey, { recipients, data })` — trigger a notification
262: - `<NotificationsTrigger>` — renders in-app notification feed
263: 
264: **Channels**: In-app, email, SMS, push, and chat — configured via Knock workflows.
265: 
266: ## Collaboration (`@repo/collaboration`)
267: 
268: **Provider**: Liveblocks
269: 
270: **Features**: Real-time presence indicators, multiplayer document editing, threaded comments.
271: 
272: **Hooks**: `useOthers()`, `useStorage()`, `useMutation()`, `useThreads()`
273: 
274: **Components**: `<Thread>`, `<Composer>`, `<InboxNotification>`
275: 
276: **Editor integration**: Tiptap or Lexical for collaborative rich text editing.
277: 
278: Requires `LIVEBLOCKS_SECRET` environment variable.
279: 
280: ## AI (`@repo/ai`)
281: 
282: AI/LLM integration package for adding AI-powered features to the application.
283: 
284: ## Rate Limit (`@repo/rate-limit`)
285: 
286: Rate limiting utilities used in conjunction with `@repo/security` for request throttling.
287: 
288: ## Next Config (`@repo/next-config`)
289: 
290: Shared Next.js configuration applied across apps:
291: - Image optimization (AVIF, WebP)
292: - Clerk image domain patterns
293: - Prisma webpack plugin for monorepo builds
294: - PostHog reverse proxy rewrites (`/ingest/*`)
295: - OpenTelemetry webpack compatibility fix
296: - Bundle analyzer support
297: 
298: ## TypeScript Config (`@repo/typescript-config`)
299: 
300: Shared TypeScript configurations extended by all apps and packages.
````

## File: nextjs/guides/next-forge/references/setup.md
````markdown
  1: # Setup
  2: 
  3: ## Prerequisites
  4: 
  5: - Node.js >= 18
  6: - A PostgreSQL database (Neon recommended)
  7: - Stripe CLI (for local webhook testing)
  8: - Mintlify CLI (for docs preview)
  9: - Supported OS: macOS, Linux (Ubuntu 24.04+), Windows 11
 10: 
 11: ## Installation
 12: 
 13: ```bash
 14: npx next-forge@latest init
 15: ```
 16: 
 17: The CLI prompts for:
 18: 1. **Project name** — used as the directory name
 19: 2. **Package manager** — bun (recommended), npm, yarn, or pnpm
 20: 
 21: Post-installation, the CLI installs dependencies and copies `.env.example` files to their working equivalents.
 22: 
 23: ## Required Environment Variables
 24: 
 25: ### Database (required)
 26: 
 27: Set in `packages/database/.env`:
 28: 
 29: ```bash
 30: DATABASE_URL="postgresql://user:password@host:5432/dbname"
 31: ```
 32: 
 33: Neon provides a free PostgreSQL database. Create one at neon.tech and copy the connection string.
 34: 
 35: ### Local URLs (pre-configured)
 36: 
 37: These defaults work out of the box for local development:
 38: 
 39: ```bash
 40: NEXT_PUBLIC_APP_URL="http://localhost:3000"
 41: NEXT_PUBLIC_WEB_URL="http://localhost:3001"
 42: NEXT_PUBLIC_API_URL="http://localhost:3002"
 43: NEXT_PUBLIC_DOCS_URL="http://localhost:3004"
 44: ```
 45: 
 46: ## Optional Environment Variables
 47: 
 48: All integrations below are optional. If the corresponding environment variable is not set, the feature is disabled gracefully.
 49: 
 50: ### Authentication (Clerk)
 51: 
 52: Set in `apps/app/.env.local`:
 53: 
 54: ```bash
 55: CLERK_SECRET_KEY="sk_test_..."
 56: NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY="pk_test_..."
 57: CLERK_WEBHOOK_SECRET="whsec_..."
 58: ```
 59: 
 60: ### Payments (Stripe)
 61: 
 62: Set in `apps/app/.env.local` and `apps/api/.env.local`:
 63: 
 64: ```bash
 65: STRIPE_SECRET_KEY="sk_test_..."
 66: STRIPE_WEBHOOK_SECRET="whsec_..."
 67: NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY="pk_test_..."
 68: ```
 69: 
 70: ### CMS (BaseHub)
 71: 
 72: Set in `packages/cms/.env.local`:
 73: 
 74: ```bash
 75: BASEHUB_TOKEN="bshb_..."
 76: ```
 77: 
 78: Fork the `basehub/next-forge` template in BaseHub, then generate a Read Token.
 79: 
 80: ### Email (Resend)
 81: 
 82: Set in `apps/app/.env.local`:
 83: 
 84: ```bash
 85: RESEND_TOKEN="re_..."
 86: ```
 87: 
 88: ### Analytics (PostHog)
 89: 
 90: Set in `apps/app/.env.local` and `apps/web/.env.local`:
 91: 
 92: ```bash
 93: NEXT_PUBLIC_POSTHOG_KEY="phc_..."
 94: NEXT_PUBLIC_POSTHOG_HOST="https://us.i.posthog.com"
 95: ```
 96: 
 97: ### Analytics (Google)
 98: 
 99: ```bash
100: NEXT_PUBLIC_GA_MEASUREMENT_ID="G-..."
101: ```
102: 
103: ### Observability (Sentry)
104: 
105: ```bash
106: SENTRY_ORG="..."
107: SENTRY_PROJECT="..."
108: NEXT_PUBLIC_SENTRY_DSN="https://..."
109: ```
110: 
111: ### Logging (BetterStack)
112: 
113: ```bash
114: BETTERSTACK_API_KEY="..."
115: BETTERSTACK_URL="..."
116: ```
117: 
118: ### Security (Arcjet)
119: 
120: ```bash
121: ARCJET_KEY="ajkey_..."
122: ```
123: 
124: ### Storage (Vercel Blob)
125: 
126: ```bash
127: BLOB_READ_WRITE_TOKEN="vercel_blob_..."
128: ```
129: 
130: ### Feature Flags
131: 
132: ```bash
133: FLAGS_SECRET="..."  # Generate: node -e "console.log(crypto.randomBytes(32).toString('base64url'))"
134: ```
135: 
136: ### Notifications (Knock)
137: 
138: ```bash
139: KNOCK_API_KEY="sk_..."
140: NEXT_PUBLIC_KNOCK_PUBLIC_API_KEY="pk_..."
141: NEXT_PUBLIC_KNOCK_FEED_CHANNEL_ID="..."
142: ```
143: 
144: ### Collaboration (Liveblocks)
145: 
146: ```bash
147: LIVEBLOCKS_SECRET="sk_..."
148: ```
149: 
150: ### Webhooks (Svix)
151: 
152: ```bash
153: SVIX_TOKEN="..."
154: ```
155: 
156: ### Internationalization (Languine)
157: 
158: Set in `packages/internationalization/.env.local`:
159: 
160: ```bash
161: LANGUINE_PROJECT_ID="..."
162: ```
163: 
164: ## Database Setup
165: 
166: After setting `DATABASE_URL`, push the schema to the database:
167: 
168: ```bash
169: bun run migrate
170: ```
171: 
172: This runs three Prisma commands in sequence:
173: 1. `prisma format` — formats the schema file
174: 2. `prisma generate` — generates the Prisma client
175: 3. `prisma db push` — pushes the schema to the database
176: 
177: The schema lives at `packages/database/prisma/schema.prisma`. Edit it, then run `bun run migrate` again after changes.
178: 
179: Browse the database visually with Prisma Studio:
180: 
181: ```bash
182: bun dev --filter studio
183: ```
184: 
185: ## Stripe CLI Setup
186: 
187: Install the Stripe CLI for local webhook testing:
188: 
189: ```bash
190: brew install stripe/stripe-cli/stripe
191: stripe login
192: ```
193: 
194: The Stripe CLI automatically forwards webhook events to `http://localhost:3000/api/webhooks/payments` during local development.
195: 
196: ## Running Development
197: 
198: Start all apps:
199: 
200: ```bash
201: bun run dev
202: ```
203: 
204: Start a specific app:
205: 
206: ```bash
207: bun dev --filter app         # Port 3000
208: bun dev --filter web         # Port 3001
209: bun dev --filter api         # Port 3002
210: ```
211: 
212: ## Environment Variable Validation
213: 
214: Each package validates its environment variables at build time using `@t3-oss/env-nextjs` with Zod schemas. The validation files are named `keys.ts` within each package. If a required variable is missing, the build fails with a descriptive error message.
````

## File: nextjs/guides/next-forge/GUIDE.md
````markdown
  1: ---
  2: name: next-forge
  3: description: Expert assistance for next-forge — a production-grade Turborepo template for Next.js SaaS apps. Triggers on questions about next-forge installation, setup, architecture, packages, customization, deployment, and development workflows.
  4: ---
  5: 
  6: > **Master router scope:** Use the master version gate before applying examples. Existing project configuration, security requirements and installed framework APIs take precedence over source-era defaults.
  7: 
  8: 
  9: # next-forge
 10: 
 11: next-forge is a production-grade Turborepo template for building Next.js SaaS applications. It provides a monorepo structure with multiple apps, shared packages, and integrations for authentication, database, payments, email, CMS, analytics, observability, security, and more.
 12: 
 13: ## Quick Start
 14: 
 15: Initialize a new project:
 16: 
 17: ```bash
 18: npx next-forge@latest init
 19: ```
 20: 
 21: The CLI prompts for a project name and package manager (bun, npm, yarn, or pnpm). After installation:
 22: 
 23: 1. Set the `DATABASE_URL` in `packages/database/.env` pointing to a PostgreSQL database (Neon recommended).
 24: 2. Run database migrations: `bun run migrate`
 25: 3. Add any optional integration keys to the appropriate `.env.local` files.
 26: 4. Start development: `bun run dev`
 27: 
 28: All integrations besides the database are optional. Missing environment variables gracefully disable features rather than causing errors.
 29: 
 30: ## Architecture Overview
 31: 
 32: The monorepo contains apps and packages. Apps are deployable applications. Packages are shared libraries imported as `@repo/<package-name>`.
 33: 
 34: **Apps** (in `/apps/`):
 35: 
 36: | App | Port | Purpose |
 37: |-----|------|---------|
 38: | `app` | 3000 | Main authenticated SaaS application |
 39: | `web` | 3001 | Marketing website with CMS and SEO |
 40: | `api` | 3002 | Serverless API for webhooks, cron jobs |
 41: | `email` | 3003 | React Email preview server |
 42: | `docs` | 3004 | Documentation site (Mintlify) |
 43: | `storybook` | 6006 | Design system component workshop |
 44: | `studio` | 3005 | Prisma Studio for database editing |
 45: 
 46: **Core Packages**: `auth`, `database`, `payments`, `email`, `cms`, `design-system`, `analytics`, `observability`, `security`, `storage`, `seo`, `feature-flags`, `internationalization`, `webhooks`, `cron`, `notifications`, `collaboration`, `ai`, `rate-limit`, `next-config`, `typescript-config`.
 47: 
 48: For detailed structure, see `references/architecture.md`.
 49: 
 50: ## Key Concepts
 51: 
 52: ### Environment Variables
 53: 
 54: Environment variable files live alongside apps and packages:
 55: 
 56: - `apps/app/.env.local` — Main app keys (Clerk, Stripe, etc.)
 57: - `apps/web/.env.local` — Marketing site keys
 58: - `apps/api/.env.local` — API keys
 59: - `packages/database/.env` — `DATABASE_URL` (required)
 60: - `packages/cms/.env.local` — BaseHub token
 61: - `packages/internationalization/.env.local` — Languine project ID
 62: 
 63: Each package has a `keys.ts` file that validates environment variables with Zod via `@t3-oss/env-nextjs`. Type safety is enforced at build time.
 64: 
 65: ### Inter-App URLs
 66: 
 67: Local URLs are pre-configured:
 68: 
 69: - `NEXT_PUBLIC_APP_URL=http://localhost:3000`
 70: - `NEXT_PUBLIC_WEB_URL=http://localhost:3001`
 71: - `NEXT_PUBLIC_API_URL=http://localhost:3002`
 72: - `NEXT_PUBLIC_DOCS_URL=http://localhost:3004`
 73: 
 74: Update these to production domains when deploying (e.g., `app.yourdomain.com`, `www.yourdomain.com`).
 75: 
 76: ### Server Components First
 77: 
 78: `page.tsx` and `layout.tsx` files are always server components. Client interactivity goes in separate files with `'use client'`. Access databases, secrets, and server-only APIs directly in server components and server actions.
 79: 
 80: ### Graceful Degradation
 81: 
 82: All integrations beyond the database are optional. Clients use optional chaining (e.g., `stripe?.prices.list()`, `resend?.emails.send()`). If the corresponding environment variable is not set, the feature is silently disabled.
 83: 
 84: ## Common Tasks
 85: 
 86: ### Running Development
 87: 
 88: ```bash
 89: bun run dev                  # All apps
 90: bun dev --filter app         # Single app (port 3000)
 91: bun dev --filter web         # Marketing site (port 3001)
 92: ```
 93: 
 94: ### Database Migrations
 95: 
 96: After changing `packages/database/prisma/schema.prisma`:
 97: 
 98: ```bash
 99: bun run migrate
100: ```
101: 
102: This runs Prisma format, generate, and db push in sequence.
103: 
104: ### Adding shadcn/ui Components
105: 
106: ```bash
107: npx shadcn@latest add [component] -c packages/design-system
108: ```
109: 
110: Update existing components:
111: 
112: ```bash
113: bun run bump-ui
114: ```
115: 
116: ### Adding a New Package
117: 
118: Create a new directory in `/packages/` with a `package.json` using the `@repo/<name>` naming convention. Add it as a dependency in consuming apps.
119: 
120: ### Linting and Formatting
121: 
122: ```bash
123: bun run lint                 # Check code style (Ultracite/Biome)
124: bun run format               # Fix code style
125: ```
126: 
127: ### Testing
128: 
129: ```bash
130: bun run test                 # Run tests across monorepo
131: ```
132: 
133: ### Building
134: 
135: ```bash
136: bun run build                # Build all apps and packages
137: bun run analyze              # Bundle analysis
138: ```
139: 
140: ### Deployment
141: 
142: Deploy to Vercel by creating separate projects for `app`, `web`, and `api` — each pointing to its respective root directory under `/apps/`. Add environment variables per project or use Vercel Team Environment Variables.
143: 
144: For detailed setup and customization instructions, see:
145: 
146: - `references/setup.md` — Installation, prerequisites, environment variables, database and Stripe CLI setup
147: - `references/packages.md` — Detailed documentation for every package
148: - `references/customization.md` — Swapping providers, extending features, deployment configuration
149: - `references/architecture.md` — Full monorepo structure, Turborepo pipeline, scripts
````

## File: nextjs/guides/nextjs-app-router-fundamentals/GUIDE.md
````markdown
  1: ---
  2: name: nextjs-app-router-fundamentals
  3: description: Guide for working with Next.js App Router (Next.js 13+). Use when migrating from Pages Router to App Router, creating layouts, implementing routing, handling metadata, or building Next.js 13+ applications. Activates for App Router migration, layout creation, routing patterns, or Next.js 13+ development tasks.
  4: allowed-tools: Read, Write, Edit, Glob, Grep, Bash
  5: ---
  6: 
  7: > **Master router scope:** Use the master version gate before applying examples. Existing project configuration, security requirements and installed framework APIs take precedence over source-era defaults.
  8: 
  9: 
 10: # Next.js App Router Fundamentals
 11: 
 12: ## Overview
 13: 
 14: Provide comprehensive guidance for Next.js App Router (Next.js 13+), covering migration from Pages Router, file-based routing conventions, layouts, metadata handling, and modern Next.js patterns.
 15: 
 16: ## TypeScript: NEVER Use `any` Type
 17: 
 18: **CRITICAL RULE:** This codebase has `@typescript-eslint/no-explicit-any` enabled. Using `any` will cause build failures.
 19: 
 20: **❌ WRONG:**
 21: ```typescript
 22: function handleSubmit(e: any) { ... }
 23: const data: any[] = [];
 24: ```
 25: 
 26: **✅ CORRECT:**
 27: ```typescript
 28: function handleSubmit(e: React.FormEvent<HTMLFormElement>) { ... }
 29: const data: string[] = [];
 30: ```
 31: 
 32: ### Common Next.js Type Patterns
 33: 
 34: ```typescript
 35: // Page props
 36: function Page({ params }: { params: { slug: string } }) { ... }
 37: function Page({ searchParams }: { searchParams: { [key: string]: string | string[] | undefined } }) { ... }
 38: 
 39: // Form events
 40: const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => { ... }
 41: const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => { ... }
 42: 
 43: // Server actions
 44: async function myAction(formData: FormData) { ... }
 45: ```
 46: 
 47: ## When to Use This Skill
 48: 
 49: Use this skill when:
 50: - Migrating from Pages Router (`pages/` directory) to App Router (`app/` directory)
 51: - Creating Next.js 13+ applications from scratch
 52: - Working with layouts, templates, and nested routing
 53: - Implementing metadata and SEO optimizations
 54: - Building with App Router routing conventions
 55: - Handling route groups, parallel routes, or intercepting routes basics
 56: 
 57: ## Core Concepts
 58: 
 59: ### App Router vs Pages Router
 60: 
 61: **Pages Router (Legacy - Next.js 12 and earlier):**
 62: ```
 63: pages/
 64: ├── index.tsx              # Route: /
 65: ├── about.tsx              # Route: /about
 66: ├── _app.tsx               # Custom App component
 67: ├── _document.tsx          # Custom Document component
 68: └── api/                   # API routes
 69:     └── hello.ts           # API endpoint: /api/hello
 70: ```
 71: 
 72: **App Router (Modern - Next.js 13+):**
 73: ```
 74: app/
 75: ├── layout.tsx             # Root layout (required)
 76: ├── page.tsx               # Route: /
 77: ├── about/                 # Route: /about
 78: │   └── page.tsx
 79: ├── blog/
 80: │   ├── layout.tsx         # Nested layout
 81: │   └── [slug]/
 82: │       └── page.tsx       # Dynamic route: /blog/:slug
 83: └── api/                   # Route handlers
 84:     └── hello/
 85:         └── route.ts       # API endpoint: /api/hello
 86: ```
 87: 
 88: ### File Conventions
 89: 
 90: **Special Files in App Router:**
 91: - `layout.tsx` - Shared UI for a segment and its children (preserves state, doesn't re-render)
 92: - `page.tsx` - Unique UI for a route, makes route publicly accessible
 93: - `loading.tsx` - Loading UI with React Suspense
 94: - `error.tsx` - Error UI with Error Boundaries
 95: - `not-found.tsx` - 404 UI
 96: - `template.tsx` - Similar to layout but re-renders on navigation
 97: - `route.ts` - API endpoints (Route Handlers)
 98: 
 99: **Colocation:**
100: - Components, tests, and other files can be colocated in `app/`
101: - Only `page.tsx` and `route.ts` files create public routes
102: - Other files (components, utils, tests) are NOT routable
103: 
104: ## Migration Guide: Pages Router to App Router
105: 
106: ### Step 1: Understand the Current Structure
107: 
108: Examine existing Pages Router setup:
109: - Read `pages/` directory structure
110: - Identify `_app.tsx` - handles global state, layouts, providers
111: - Identify `_document.tsx` - customizes HTML structure
112: - Note metadata usage (`next/head`, `<Head>` component)
113: - List all routes and dynamic segments
114: 
115: ### Step 2: Create Root Layout
116: 
117: Create `app/layout.tsx` - **REQUIRED** for all App Router applications:
118: 
119: ```typescript
120: // app/layout.tsx
121: export const metadata = {
122:   title: 'My App',
123:   description: 'App description',
124: };
125: 
126: export default function RootLayout({
127:   children,
128: }: {
129:   children: React.ReactNode;
130: }) {
131:   return (
132:     <html lang="en">
133:       <body>{children}</body>
134:     </html>
135:   );
136: }
137: ```
138: 
139: **Migration Notes:**
140: - Move `_document.tsx` HTML structure to `layout.tsx`
141: - Move `_app.tsx` global providers/wrappers to `layout.tsx`
142: - Convert `<Head>` metadata to `metadata` export
143: - The root layout **MUST** include `<html>` and `<body>` tags
144: 
145: ### Step 3: Migrate Pages to Routes
146: 
147: **Simple Page Migration:**
148: ```typescript
149: // Before: pages/index.tsx
150: import Head from 'next/head';
151: 
152: export default function Home() {
153:   return (
154:     <>
155:       <Head>
156:         <title>Home Page</title>
157:       </Head>
158:       <main>
159:         <h1>Welcome</h1>
160:       </main>
161:     </>
162:   );
163: }
164: ```
165: 
166: ```typescript
167: // After: app/page.tsx
168: export default function Home() {
169:   return (
170:     <main>
171:       <h1>Welcome</h1>
172:     </main>
173:   );
174: }
175: 
176: // Metadata moved to layout.tsx or exported here
177: export const metadata = {
178:   title: 'Home Page',
179: };
180: ```
181: 
182: **Nested Route Migration:**
183: ```typescript
184: // Before: pages/blog/[slug].tsx
185: export default function BlogPost() { ... }
186: ```
187: 
188: ```typescript
189: // After: app/blog/[slug]/page.tsx
190: export default function BlogPost() { ... }
191: ```
192: 
193: ### Step 4: Update Navigation
194: 
195: Replace anchor tags with Next.js Link:
196: 
197: ```typescript
198: // Before (incorrect in App Router)
199: <a href="/about">About</a>
200: 
201: // After (correct)
202: import Link from 'next/link';
203: <Link href="/about">About</Link>
204: ```
205: 
206: ### Step 5: Clean Up Pages Directory
207: 
208: After migration:
209: - Remove all page files from `pages/` directory
210: - Keep `pages/api/` if you're not migrating API routes yet
211: - Remove `_app.tsx` and `_document.tsx` (functionality moved to layout)
212: - Optionally delete empty `pages/` directory
213: 
214: ## Metadata Handling
215: 
216: ### Static Metadata
217: 
218: ```typescript
219: // app/page.tsx or app/layout.tsx
220: import type { Metadata } from 'next';
221: 
222: export const metadata: Metadata = {
223:   title: 'My Page',
224:   description: 'Page description',
225:   keywords: ['nextjs', 'react'],
226:   openGraph: {
227:     title: 'My Page',
228:     description: 'Page description',
229:     images: ['/og-image.jpg'],
230:   },
231: };
232: ```
233: 
234: ### Dynamic Metadata
235: 
236: ```typescript
237: // app/blog/[slug]/page.tsx
238: export async function generateMetadata({
239:   params
240: }: {
241:   params: { slug: string }
242: }): Promise<Metadata> {
243:   const post = await getPost(params.slug);
244: 
245:   return {
246:     title: post.title,
247:     description: post.excerpt,
248:   };
249: }
250: ```
251: 
252: ## Layouts and Nesting
253: 
254: ### Creating Nested Layouts
255: 
256: ```typescript
257: // app/layout.tsx - Root layout
258: export default function RootLayout({ children }) {
259:   return (
260:     <html>
261:       <body>
262:         <Header />
263:         {children}
264:         <Footer />
265:       </body>
266:     </html>
267:   );
268: }
269: 
270: // app/blog/layout.tsx - Blog layout
271: export default function BlogLayout({ children }) {
272:   return (
273:     <div>
274:       <BlogSidebar />
275:       <main>{children}</main>
276:     </div>
277:   );
278: }
279: ```
280: 
281: **Layout Behavior:**
282: - Layouts preserve state across navigation
283: - Layouts don't re-render on route changes
284: - Parent layouts wrap child layouts
285: - Root layout is required and wraps entire app
286: 
287: ## Routing Patterns
288: 
289: ### Dynamic Routes
290: 
291: ```typescript
292: // app/blog/[slug]/page.tsx
293: export default function BlogPost({
294:   params
295: }: {
296:   params: { slug: string }
297: }) {
298:   return <article>Post: {params.slug}</article>;
299: }
300: ```
301: 
302: ### Catch-All Routes
303: 
304: ```typescript
305: // app/shop/[...slug]/page.tsx - Matches /shop/a, /shop/a/b, etc.
306: export default function Shop({
307:   params
308: }: {
309:   params: { slug: string[] }
310: }) {
311:   return <div>Path: {params.slug.join('/')}</div>;
312: }
313: ```
314: 
315: ### Optional Catch-All
316: 
317: ```typescript
318: // app/shop/[[...slug]]/page.tsx - Matches /shop AND /shop/a, /shop/a/b
319: ```
320: 
321: ### Route Groups
322: 
323: Group routes without affecting URL:
324: 
325: ```
326: app/
327: ├── (marketing)/
328: │   ├── about/
329: │   │   └── page.tsx      # /about
330: │   └── contact/
331: │       └── page.tsx      # /contact
332: └── (shop)/
333:     └── products/
334:         └── page.tsx      # /products
335: ```
336: 
337: ## Common Migration Pitfalls
338: 
339: ### Pitfall 1: Forgetting Root Layout HTML Tags
340: 
341: **Wrong:**
342: ```typescript
343: export default function RootLayout({ children }) {
344:   return <div>{children}</div>; // Missing <html> and <body>
345: }
346: ```
347: 
348: **Correct:**
349: ```typescript
350: export default function RootLayout({ children }) {
351:   return (
352:     <html lang="en">
353:       <body>{children}</body>
354:     </html>
355:   );
356: }
357: ```
358: 
359: ### Pitfall 2: Using `next/head` in App Router
360: 
361: **Wrong:**
362: ```typescript
363: import Head from 'next/head';
364: 
365: export default function Page() {
366:   return (
367:     <>
368:       <Head><title>Title</title></Head>
369:       <main>Content</main>
370:     </>
371:   );
372: }
373: ```
374: 
375: **Correct:**
376: ```typescript
377: export const metadata = { title: 'Title' };
378: 
379: export default function Page() {
380:   return <main>Content</main>;
381: }
382: ```
383: 
384: ### Pitfall 3: Not Removing Pages Directory
385: 
386: After migrating routes, remove the old `pages/` directory files to avoid confusion. The build will fail if you have conflicting routes.
387: 
388: ### Pitfall 4: Missing `page.tsx` Files
389: 
390: Routes are NOT accessible without a `page.tsx` file. Layouts alone don't create routes.
391: 
392: ```
393: app/
394: ├── blog/
395: │   ├── layout.tsx   # NOT a route
396: │   └── page.tsx     # This makes /blog accessible
397: ```
398: 
399: ### Pitfall 5: Incorrect Link Usage
400: 
401: **Wrong:**
402: ```typescript
403: <a href="/about">About</a>  // Works but causes full page reload
404: ```
405: 
406: **Correct:**
407: ```typescript
408: import Link from 'next/link';
409: <Link href="/about">About</Link>  // Client-side navigation
410: ```
411: 
412: ## Server Components vs Client Components
413: 
414: ### Default: Server Components
415: 
416: All components in `app/` are Server Components by default:
417: 
418: ```typescript
419: // app/page.tsx - Server Component (default)
420: export default async function Page() {
421:   const data = await fetch('https://api.example.com/data');
422:   const json = await data.json();
423: 
424:   return <div>{json.title}</div>;
425: }
426: ```
427: 
428: **Benefits:**
429: - Can use async/await directly
430: - Direct database/API access
431: - Zero client-side JavaScript
432: - Automatic code splitting
433: 
434: ### Client Components
435: 
436: Use `'use client'` directive when you need:
437: - Interactive elements (onClick, onChange, etc.)
438: - React hooks (useState, useEffect, useContext, etc.)
439: - Browser APIs (window, localStorage, etc.)
440: - Event listeners
441: 
442: ```typescript
443: // app/components/Counter.tsx
444: 'use client';
445: 
446: import { useState } from 'react';
447: 
448: export default function Counter() {
449:   const [count, setCount] = useState(0);
450: 
451:   return (
452:     <button onClick={() => setCount(count + 1)}>
453:       Count: {count}
454:     </button>
455:   );
456: }
457: ```
458: 
459: ## Data Fetching Patterns
460: 
461: ### Server Component Data Fetching
462: 
463: ```typescript
464: // app/posts/page.tsx
465: async function getPosts() {
466:   const res = await fetch('https://api.example.com/posts', {
467:     next: { revalidate: 3600 } // Revalidate every hour
468:   });
469:   return res.json();
470: }
471: 
472: export default async function PostsPage() {
473:   const posts = await getPosts();
474: 
475:   return (
476:     <ul>
477:       {posts.map(post => (
478:         <li key={post.id}>{post.title}</li>
479:       ))}
480:     </ul>
481:   );
482: }
483: ```
484: 
485: ### Parallel Data Fetching
486: 
487: ```typescript
488: export default async function Page() {
489:   // Fetch in parallel
490:   const [posts, users] = await Promise.all([
491:     fetch('https://api.example.com/posts').then(r => r.json()),
492:     fetch('https://api.example.com/users').then(r => r.json()),
493:   ]);
494: 
495:   return (/* render */);
496: }
497: ```
498: 
499: ## Static Site Generation with generateStaticParams
500: 
501: ### Overview
502: 
503: `generateStaticParams` is the App Router equivalent of `getStaticPaths` from the Pages Router. It generates static pages at build time for dynamic routes.
504: 
505: ### Basic Usage
506: 
507: ```typescript
508: // app/blog/[id]/page.tsx
509: export async function generateStaticParams() {
510:   // Return array of params to pre-render
511:   return [
512:     { id: '1' },
513:     { id: '2' },
514:     { id: '3' },
515:   ];
516: }
517: 
518: export default function BlogPost({
519:   params
520: }: {
521:   params: { id: string }
522: }) {
523:   return <article>Blog post {params.id}</article>;
524: }
525: ```
526: 
527: **Key Points:**
528: - Returns an array of objects with route parameter keys
529: - Each object represents one page to pre-render at build time
530: - Function must be exported and named `generateStaticParams`
531: - Works ONLY in Server Components (no `'use client'` directive)
532: - Replaces Pages Router's `getStaticPaths`
533: 
534: ### Fetching Data for Static Params
535: 
536: ```typescript
537: // app/blog/[slug]/page.tsx
538: export async function generateStaticParams() {
539:   const posts = await fetch('https://api.example.com/posts').then(r => r.json());
540: 
541:   return posts.map((post: { slug: string }) => ({
542:     slug: post.slug,
543:   }));
544: }
545: 
546: export default async function BlogPost({
547:   params
548: }: {
549:   params: { slug: string }
550: }) {
551:   const post = await fetch(`https://api.example.com/posts/${params.slug}`).then(r => r.json());
552: 
553:   return (
554:     <article>
555:       <h1>{post.title}</h1>
556:       <p>{post.content}</p>
557:     </article>
558:   );
559: }
560: ```
561: 
562: ### Multiple Dynamic Segments
563: 
564: ```typescript
565: // app/products/[category]/[id]/page.tsx
566: export async function generateStaticParams() {
567:   const categories = await getCategories();
568: 
569:   const params = [];
570:   for (const category of categories) {
571:     const products = await getProducts(category.slug);
572:     for (const product of products) {
573:       params.push({
574:         category: category.slug,
575:         id: product.id,
576:       });
577:     }
578:   }
579: 
580:   return params;
581: }
582: 
583: export default function ProductPage({
584:   params
585: }: {
586:   params: { category: string; id: string }
587: }) {
588:   return <div>Category: {params.category}, Product: {params.id}</div>;
589: }
590: ```
591: 
592: ### Dynamic Behavior Configuration
593: 
594: ```typescript
595: // app/blog/[id]/page.tsx
596: export async function generateStaticParams() {
597:   return [{ id: '1' }, { id: '2' }];
598: }
599: 
600: // Control behavior for non-pre-rendered paths
601: export const dynamicParams = true; // default - allows runtime generation
602: // export const dynamicParams = false; // returns 404 for non-pre-rendered paths
603: 
604: export default function BlogPost({
605:   params
606: }: {
607:   params: { id: string }
608: }) {
609:   return <article>Post {params.id}</article>;
610: }
611: ```
612: 
613: **Options:**
614: - `dynamicParams = true` (default): Non-pre-rendered paths generated on-demand
615: - `dynamicParams = false`: Non-pre-rendered paths return 404
616: 
617: ### Common Patterns
618: 
619: **Pattern 1: Simple ID-based routes**
620: ```typescript
621: export async function generateStaticParams() {
622:   return [
623:     { id: '1' },
624:     { id: '2' },
625:     { id: '3' },
626:   ];
627: }
628: ```
629: 
630: **Pattern 2: Fetch from API**
631: ```typescript
632: export async function generateStaticParams() {
633:   const items = await fetch('https://api.example.com/items').then(r => r.json());
634:   return items.map(item => ({ id: item.id }));
635: }
636: ```
637: 
638: **Pattern 3: Database query**
639: ```typescript
640: export async function generateStaticParams() {
641:   const posts = await db.post.findMany();
642:   return posts.map(post => ({ slug: post.slug }));
643: }
644: ```
645: 
646: ### Migration from Pages Router
647: 
648: **Before (Pages Router):**
649: ```typescript
650: // pages/blog/[id].tsx
651: export async function getStaticPaths() {
652:   return {
653:     paths: [
654:       { params: { id: '1' } },
655:       { params: { id: '2' } },
656:     ],
657:     fallback: false,
658:   };
659: }
660: 
661: export async function getStaticProps({ params }) {
662:   return { props: { id: params.id } };
663: }
664: ```
665: 
666: **After (App Router):**
667: ```typescript
668: // app/blog/[id]/page.tsx
669: export async function generateStaticParams() {
670:   return [
671:     { id: '1' },
672:     { id: '2' },
673:   ];
674: }
675: 
676: export const dynamicParams = false; // equivalent to fallback: false
677: 
678: export default function BlogPost({ params }: { params: { id: string } }) {
679:   return <div>Post {params.id}</div>;
680: }
681: ```
682: 
683: ### Common Mistakes to Avoid
684: 
685: **❌ Wrong: Using `'use client'`**
686: ```typescript
687: 'use client'; // ERROR! generateStaticParams only works in Server Components
688: 
689: export async function generateStaticParams() {
690:   return [{ id: '1' }];
691: }
692: ```
693: 
694: **❌ Wrong: Using Pages Router pattern**
695: ```typescript
696: export async function getStaticPaths() { // Wrong API!
697:   return { paths: [...], fallback: false };
698: }
699: ```
700: 
701: **❌ Wrong: Missing export keyword**
702: ```typescript
703: async function generateStaticParams() { // Must be exported!
704:   return [{ id: '1' }];
705: }
706: ```
707: 
708: **✅ Correct: Clean Server Component**
709: ```typescript
710: // app/blog/[id]/page.tsx
711: // No 'use client' directive
712: 
713: export async function generateStaticParams() {
714:   return [{ id: '1' }, { id: '2' }];
715: }
716: 
717: export default function Page({ params }: { params: { id: string } }) {
718:   return <div>Post {params.id}</div>;
719: }
720: ```
721: 
722: **CRITICAL IMPLEMENTATION NOTE:**
723: 
724: When asked to "write" or "implement" `generateStaticParams`:
725: - **DO** use the Edit or Write tool to modify the actual file
726: - **DO** add the function to the existing page.tsx file
727: - **DO** remove any TODO comments about generateStaticParams
728: - **DON'T** just output code in markdown - actually implement it
729: - **DON'T** show code without writing it to the file
730: 
731: ## Testing and Validation
732: 
733: When migrating or building with App Router, verify:
734: 
735: 1. **Structure:**
736:    - `app/` directory exists
737:    - Root `layout.tsx` exists with `<html>` and `<body>`
738:    - Each route has a `page.tsx` file
739: 
740: 2. **Metadata:**
741:    - No `next/head` imports in App Router
742:    - Metadata exported from pages or layouts
743:    - Metadata properly typed with `Metadata` type
744: 
745: 3. **Navigation:**
746:    - Using `Link` component from `next/link`
747:    - Not using plain `<a>` tags for internal navigation
748: 
749: 4. **Cleanup:**
750:    - No remaining page files in `pages/` directory
751:    - `_app.tsx` and `_document.tsx` removed
752:    - Old metadata patterns removed
753: 
754: ## Quick Reference
755: 
756: ### File Structure Mapping
757: 
758: | Pages Router | App Router | Purpose |
759: |-------------|-----------|---------|
760: | `pages/index.tsx` | `app/page.tsx` | Home route |
761: | `pages/about.tsx` | `app/about/page.tsx` | About route |
762: | `pages/[id].tsx` | `app/[id]/page.tsx` | Dynamic route |
763: | `pages/_app.tsx` | `app/layout.tsx` | Global layout |
764: | `pages/_document.tsx` | `app/layout.tsx` | HTML structure |
765: | `pages/api/hello.ts` | `app/api/hello/route.ts` | API route |
766: 
767: ### Common Commands
768: 
769: ```bash
770: # Create new Next.js app with App Router
771: npx create-next-app@latest my-app
772: 
773: # Run development server
774: npm run dev
775: 
776: # Build for production
777: npm run build
778: 
779: # Start production server
780: npm start
781: ```
782: 
783: ## Additional Resources
784: 
785: For more advanced routing patterns (parallel routes, intercepting routes, route handlers), refer to the `nextjs-advanced-routing` skill.
786: 
787: For Server vs Client component best practices and anti-patterns, refer to the `nextjs-server-client-components` and `nextjs-anti-patterns` skills.
````

## File: nextjs/guides/nextjs-app-router-patterns/resources/implementation-playbook.md
````markdown
  1: # Next.js App Router Patterns Implementation Playbook
  2: 
  3: This file contains detailed patterns, checklists, and code samples referenced by the skill.
  4: 
  5: # Next.js App Router Patterns
  6: 
  7: Comprehensive patterns for Next.js 14+ App Router architecture, Server Components, and modern full-stack React development.
  8: 
  9: ## When to Use This Skill
 10: 
 11: - Building new Next.js applications with App Router
 12: - Migrating from Pages Router to App Router
 13: - Implementing Server Components and streaming
 14: - Setting up parallel and intercepting routes
 15: - Optimizing data fetching and caching
 16: - Building full-stack features with Server Actions
 17: 
 18: ## Core Concepts
 19: 
 20: ### 1. Rendering Modes
 21: 
 22: | Mode | Where | When to Use |
 23: |------|-------|-------------|
 24: | **Server Components** | Server only | Data fetching, heavy computation, secrets |
 25: | **Client Components** | Browser | Interactivity, hooks, browser APIs |
 26: | **Static** | Build time | Content that rarely changes |
 27: | **Dynamic** | Request time | Personalized or real-time data |
 28: | **Streaming** | Progressive | Large pages, slow data sources |
 29: 
 30: ### 2. File Conventions
 31: 
 32: ```
 33: app/
 34: ├── layout.tsx       # Shared UI wrapper
 35: ├── page.tsx         # Route UI
 36: ├── loading.tsx      # Loading UI (Suspense)
 37: ├── error.tsx        # Error boundary
 38: ├── not-found.tsx    # 404 UI
 39: ├── route.ts         # API endpoint
 40: ├── template.tsx     # Re-mounted layout
 41: ├── default.tsx      # Parallel route fallback
 42: └── opengraph-image.tsx  # OG image generation
 43: ```
 44: 
 45: ## Quick Start
 46: 
 47: ```typescript
 48: // app/layout.tsx
 49: import { Inter } from 'next/font/google'
 50: import { Providers } from './providers'
 51: 
 52: const inter = Inter({ subsets: ['latin'] })
 53: 
 54: export const metadata = {
 55:   title: { default: 'My App', template: '%s | My App' },
 56:   description: 'Built with Next.js App Router',
 57: }
 58: 
 59: export default function RootLayout({
 60:   children,
 61: }: {
 62:   children: React.ReactNode
 63: }) {
 64:   return (
 65:     <html lang="en" suppressHydrationWarning>
 66:       <body className={inter.className}>
 67:         <Providers>{children}</Providers>
 68:       </body>
 69:     </html>
 70:   )
 71: }
 72: 
 73: // app/page.tsx - Server Component by default
 74: async function getProducts() {
 75:   const res = await fetch('https://api.example.com/products', {
 76:     next: { revalidate: 3600 }, // ISR: revalidate every hour
 77:   })
 78:   return res.json()
 79: }
 80: 
 81: export default async function HomePage() {
 82:   const products = await getProducts()
 83: 
 84:   return (
 85:     <main>
 86:       <h1>Products</h1>
 87:       <ProductGrid products={products} />
 88:     </main>
 89:   )
 90: }
 91: ```
 92: 
 93: ## Patterns
 94: 
 95: ### Pattern 1: Server Components with Data Fetching
 96: 
 97: ```typescript
 98: // app/products/page.tsx
 99: import { Suspense } from 'react'
100: import { ProductList, ProductListSkeleton } from '@/components/products'
101: import { FilterSidebar } from '@/components/filters'
102: 
103: interface SearchParams {
104:   category?: string
105:   sort?: 'price' | 'name' | 'date'
106:   page?: string
107: }
108: 
109: export default async function ProductsPage({
110:   searchParams,
111: }: {
112:   searchParams: Promise<SearchParams>
113: }) {
114:   const params = await searchParams
115: 
116:   return (
117:     <div className="flex gap-8">
118:       <FilterSidebar />
119:       <Suspense
120:         key={JSON.stringify(params)}
121:         fallback={<ProductListSkeleton />}
122:       >
123:         <ProductList
124:           category={params.category}
125:           sort={params.sort}
126:           page={Number(params.page) || 1}
127:         />
128:       </Suspense>
129:     </div>
130:   )
131: }
132: 
133: // components/products/ProductList.tsx - Server Component
134: async function getProducts(filters: ProductFilters) {
135:   const res = await fetch(
136:     `${process.env.API_URL}/products?${new URLSearchParams(filters)}`,
137:     { next: { tags: ['products'] } }
138:   )
139:   if (!res.ok) throw new Error('Failed to fetch products')
140:   return res.json()
141: }
142: 
143: export async function ProductList({ category, sort, page }: ProductFilters) {
144:   const { products, totalPages } = await getProducts({ category, sort, page })
145: 
146:   return (
147:     <div>
148:       <div className="grid grid-cols-3 gap-4">
149:         {products.map((product) => (
150:           <ProductCard key={product.id} product={product} />
151:         ))}
152:       </div>
153:       <Pagination currentPage={page} totalPages={totalPages} />
154:     </div>
155:   )
156: }
157: ```
158: 
159: ### Pattern 2: Client Components with 'use client'
160: 
161: ```typescript
162: // components/products/AddToCartButton.tsx
163: 'use client'
164: 
165: import { useState, useTransition } from 'react'
166: import { addToCart } from '@/app/actions/cart'
167: 
168: export function AddToCartButton({ productId }: { productId: string }) {
169:   const [isPending, startTransition] = useTransition()
170:   const [error, setError] = useState<string | null>(null)
171: 
172:   const handleClick = () => {
173:     setError(null)
174:     startTransition(async () => {
175:       const result = await addToCart(productId)
176:       if (result.error) {
177:         setError(result.error)
178:       }
179:     })
180:   }
181: 
182:   return (
183:     <div>
184:       <button
185:         onClick={handleClick}
186:         disabled={isPending}
187:         className="btn-primary"
188:       >
189:         {isPending ? 'Adding...' : 'Add to Cart'}
190:       </button>
191:       {error && <p className="text-red-500 text-sm">{error}</p>}
192:     </div>
193:   )
194: }
195: ```
196: 
197: ### Pattern 3: Server Actions
198: 
199: ```typescript
200: // app/actions/cart.ts
201: 'use server'
202: 
203: import { revalidateTag } from 'next/cache'
204: import { cookies } from 'next/headers'
205: import { redirect } from 'next/navigation'
206: 
207: export async function addToCart(productId: string) {
208:   const cookieStore = await cookies()
209:   const sessionId = cookieStore.get('session')?.value
210: 
211:   if (!sessionId) {
212:     redirect('/login')
213:   }
214: 
215:   try {
216:     await db.cart.upsert({
217:       where: { sessionId_productId: { sessionId, productId } },
218:       update: { quantity: { increment: 1 } },
219:       create: { sessionId, productId, quantity: 1 },
220:     })
221: 
222:     revalidateTag('cart')
223:     return { success: true }
224:   } catch (error) {
225:     return { error: 'Failed to add item to cart' }
226:   }
227: }
228: 
229: export async function checkout(formData: FormData) {
230:   const address = formData.get('address') as string
231:   const payment = formData.get('payment') as string
232: 
233:   // Validate
234:   if (!address || !payment) {
235:     return { error: 'Missing required fields' }
236:   }
237: 
238:   // Process order
239:   const order = await processOrder({ address, payment })
240: 
241:   // Redirect to confirmation
242:   redirect(`/orders/${order.id}/confirmation`)
243: }
244: ```
245: 
246: ### Pattern 4: Parallel Routes
247: 
248: ```typescript
249: // app/dashboard/layout.tsx
250: export default function DashboardLayout({
251:   children,
252:   analytics,
253:   team,
254: }: {
255:   children: React.ReactNode
256:   analytics: React.ReactNode
257:   team: React.ReactNode
258: }) {
259:   return (
260:     <div className="dashboard-grid">
261:       <main>{children}</main>
262:       <aside className="analytics-panel">{analytics}</aside>
263:       <aside className="team-panel">{team}</aside>
264:     </div>
265:   )
266: }
267: 
268: // app/dashboard/@analytics/page.tsx
269: export default async function AnalyticsSlot() {
270:   const stats = await getAnalytics()
271:   return <AnalyticsChart data={stats} />
272: }
273: 
274: // app/dashboard/@analytics/loading.tsx
275: export default function AnalyticsLoading() {
276:   return <ChartSkeleton />
277: }
278: 
279: // app/dashboard/@team/page.tsx
280: export default async function TeamSlot() {
281:   const members = await getTeamMembers()
282:   return <TeamList members={members} />
283: }
284: ```
285: 
286: ### Pattern 5: Intercepting Routes (Modal Pattern)
287: 
288: ```typescript
289: // File structure for photo modal
290: // app/
291: // ├── @modal/
292: // │   ├── (.)photos/[id]/page.tsx  # Intercept
293: // │   └── default.tsx
294: // ├── photos/
295: // │   └── [id]/page.tsx            # Full page
296: // └── layout.tsx
297: 
298: // app/@modal/(.)photos/[id]/page.tsx
299: import { Modal } from '@/components/Modal'
300: import { PhotoDetail } from '@/components/PhotoDetail'
301: 
302: export default async function PhotoModal({
303:   params,
304: }: {
305:   params: Promise<{ id: string }>
306: }) {
307:   const { id } = await params
308:   const photo = await getPhoto(id)
309: 
310:   return (
311:     <Modal>
312:       <PhotoDetail photo={photo} />
313:     </Modal>
314:   )
315: }
316: 
317: // app/photos/[id]/page.tsx - Full page version
318: export default async function PhotoPage({
319:   params,
320: }: {
321:   params: Promise<{ id: string }>
322: }) {
323:   const { id } = await params
324:   const photo = await getPhoto(id)
325: 
326:   return (
327:     <div className="photo-page">
328:       <PhotoDetail photo={photo} />
329:       <RelatedPhotos photoId={id} />
330:     </div>
331:   )
332: }
333: 
334: // app/layout.tsx
335: export default function RootLayout({
336:   children,
337:   modal,
338: }: {
339:   children: React.ReactNode
340:   modal: React.ReactNode
341: }) {
342:   return (
343:     <html>
344:       <body>
345:         {children}
346:         {modal}
347:       </body>
348:     </html>
349:   )
350: }
351: ```
352: 
353: ### Pattern 6: Streaming with Suspense
354: 
355: ```typescript
356: // app/product/[id]/page.tsx
357: import { Suspense } from 'react'
358: 
359: export default async function ProductPage({
360:   params,
361: }: {
362:   params: Promise<{ id: string }>
363: }) {
364:   const { id } = await params
365: 
366:   // This data loads first (blocking)
367:   const product = await getProduct(id)
368: 
369:   return (
370:     <div>
371:       {/* Immediate render */}
372:       <ProductHeader product={product} />
373: 
374:       {/* Stream in reviews */}
375:       <Suspense fallback={<ReviewsSkeleton />}>
376:         <Reviews productId={id} />
377:       </Suspense>
378: 
379:       {/* Stream in recommendations */}
380:       <Suspense fallback={<RecommendationsSkeleton />}>
381:         <Recommendations productId={id} />
382:       </Suspense>
383:     </div>
384:   )
385: }
386: 
387: // These components fetch their own data
388: async function Reviews({ productId }: { productId: string }) {
389:   const reviews = await getReviews(productId) // Slow API
390:   return <ReviewList reviews={reviews} />
391: }
392: 
393: async function Recommendations({ productId }: { productId: string }) {
394:   const products = await getRecommendations(productId) // ML-based, slow
395:   return <ProductCarousel products={products} />
396: }
397: ```
398: 
399: ### Pattern 7: Route Handlers (API Routes)
400: 
401: ```typescript
402: // app/api/products/route.ts
403: import { NextRequest, NextResponse } from 'next/server'
404: 
405: export async function GET(request: NextRequest) {
406:   const searchParams = request.nextUrl.searchParams
407:   const category = searchParams.get('category')
408: 
409:   const products = await db.product.findMany({
410:     where: category ? { category } : undefined,
411:     take: 20,
412:   })
413: 
414:   return NextResponse.json(products)
415: }
416: 
417: export async function POST(request: NextRequest) {
418:   const body = await request.json()
419: 
420:   const product = await db.product.create({
421:     data: body,
422:   })
423: 
424:   return NextResponse.json(product, { status: 201 })
425: }
426: 
427: // app/api/products/[id]/route.ts
428: export async function GET(
429:   request: NextRequest,
430:   { params }: { params: Promise<{ id: string }> }
431: ) {
432:   const { id } = await params
433:   const product = await db.product.findUnique({ where: { id } })
434: 
435:   if (!product) {
436:     return NextResponse.json(
437:       { error: 'Product not found' },
438:       { status: 404 }
439:     )
440:   }
441: 
442:   return NextResponse.json(product)
443: }
444: ```
445: 
446: ### Pattern 8: Metadata and SEO
447: 
448: ```typescript
449: // app/products/[slug]/page.tsx
450: import { Metadata } from 'next'
451: import { notFound } from 'next/navigation'
452: 
453: type Props = {
454:   params: Promise<{ slug: string }>
455: }
456: 
457: export async function generateMetadata({ params }: Props): Promise<Metadata> {
458:   const { slug } = await params
459:   const product = await getProduct(slug)
460: 
461:   if (!product) return {}
462: 
463:   return {
464:     title: product.name,
465:     description: product.description,
466:     openGraph: {
467:       title: product.name,
468:       description: product.description,
469:       images: [{ url: product.image, width: 1200, height: 630 }],
470:     },
471:     twitter: {
472:       card: 'summary_large_image',
473:       title: product.name,
474:       description: product.description,
475:       images: [product.image],
476:     },
477:   }
478: }
479: 
480: export async function generateStaticParams() {
481:   const products = await db.product.findMany({ select: { slug: true } })
482:   return products.map((p) => ({ slug: p.slug }))
483: }
484: 
485: export default async function ProductPage({ params }: Props) {
486:   const { slug } = await params
487:   const product = await getProduct(slug)
488: 
489:   if (!product) notFound()
490: 
491:   return <ProductDetail product={product} />
492: }
493: ```
494: 
495: ## Caching Strategies
496: 
497: ### Data Cache
498: 
499: ```typescript
500: // No cache (always fresh)
501: fetch(url, { cache: 'no-store' })
502: 
503: // Cache forever (static)
504: fetch(url, { cache: 'force-cache' })
505: 
506: // ISR - revalidate after 60 seconds
507: fetch(url, { next: { revalidate: 60 } })
508: 
509: // Tag-based invalidation
510: fetch(url, { next: { tags: ['products'] } })
511: 
512: // Invalidate via Server Action
513: 'use server'
514: import { revalidateTag, revalidatePath } from 'next/cache'
515: 
516: export async function updateProduct(id: string, data: ProductData) {
517:   await db.product.update({ where: { id }, data })
518:   revalidateTag('products')
519:   revalidatePath('/products')
520: }
521: ```
522: 
523: ## Best Practices
524: 
525: ### Do's
526: - **Start with Server Components** - Add 'use client' only when needed
527: - **Colocate data fetching** - Fetch data where it's used
528: - **Use Suspense boundaries** - Enable streaming for slow data
529: - **Leverage parallel routes** - Independent loading states
530: - **Use Server Actions** - For mutations with progressive enhancement
531: 
532: ### Don'ts
533: - **Don't pass serializable data** - Server → Client boundary limitations
534: - **Don't use hooks in Server Components** - No useState, useEffect
535: - **Don't fetch in Client Components** - Use Server Components or React Query
536: - **Don't over-nest layouts** - Each layout adds to the component tree
537: - **Don't ignore loading states** - Always provide loading.tsx or Suspense
538: 
539: ## Resources
540: 
541: - [Next.js App Router Documentation](https://nextjs.org/docs/app)
542: - [Server Components RFC](https://github.com/reactjs/rfcs/blob/main/text/0188-server-components.md)
543: - [Vercel Templates](https://vercel.com/templates/next.js)
````

## File: nextjs/guides/nextjs-app-router-patterns/GUIDE.md
````markdown
 1: ---
 2: name: "nextjs-app-router-patterns"
 3: description: "Comprehensive patterns for Next.js 14+ App Router architecture, Server Components, and modern full-stack React development. Use when working with nextjs app router patterns."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: 
 9: > **Master router scope:** Use the master version gate before applying examples. Existing project configuration, security requirements and installed framework APIs take precedence over source-era defaults.
10: 
11: # Next.js App Router Patterns
12: 
13: Comprehensive patterns for Next.js 14+ App Router architecture, Server Components, and modern full-stack React development.
14: 
15: ## Use this skill when
16: 
17: - Building new Next.js applications with App Router
18: - Migrating from Pages Router to App Router
19: - Implementing Server Components and streaming
20: - Setting up parallel and intercepting routes
21: - Optimizing data fetching and caching
22: - Building full-stack features with Server Actions
23: 
24: ## Do not use this skill when
25: 
26: - The task is unrelated to next.js app router patterns
27: - You need a different domain or tool outside this scope
28: 
29: ## Instructions
30: 
31: - Clarify goals, constraints, and required inputs.
32: - Apply relevant best practices and validate outcomes.
33: - Provide actionable steps and verification.
34: - If detailed examples are required, open `resources/implementation-playbook.md`.
35: 
36: ## Resources
37: 
38: - `resources/implementation-playbook.md` for detailed patterns and examples.
39: 
40: ## Limitations
41: - Use this skill only when the task clearly matches the scope described above.
42: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
43: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: nextjs/guides/nextjs-authjs/GUIDE.md
````markdown
  1: > **Master router scope:** Source example targets Next.js 15 and Auth.js v5. Verify installed provider APIs and secure session/authorization handling; do not copy illustrative secrets or unverified refresh-token logic into production.
  2: 
  3: # Auth.js + Next.js Example
  4: 
  5: Complete authentication implementation using Auth.js v5 with Next.js 15.
  6: 
  7: ## Features
  8: 
  9: - OAuth 2.1 providers (Google, GitHub)
 10: - Credentials authentication (email + password)
 11: - JWT sessions with EdDSA signing
 12: - Protected routes via middleware
 13: - Role-based access control
 14: - Refresh token rotation
 15: 
 16: ## Setup
 17: 
 18: ```bash
 19: npm install next@15 next-auth@beta jose zod @node-rs/argon2
 20: ```
 21: 
 22: ## Environment Variables
 23: 
 24: Create `.env.local`:
 25: 
 26: ```env
 27: # Auth.js
 28: NEXTAUTH_URL=http://localhost:3000
 29: NEXTAUTH_SECRET=your-secret-key-generate-with-openssl-rand-base64-32
 30: 
 31: # Google OAuth
 32: GOOGLE_CLIENT_ID=your-google-client-id
 33: GOOGLE_CLIENT_SECRET=your-google-client-secret
 34: 
 35: # GitHub OAuth
 36: GITHUB_CLIENT_ID=your-github-client-id
 37: GITHUB_CLIENT_SECRET=your-github-client-secret
 38: 
 39: # Database
 40: DATABASE_URL=postgresql://user:password@localhost:5432/auth_demo
 41: ```
 42: 
 43: ## File Structure
 44: 
 45: ```
 46: authjs-nextjs/
 47: ├── app/
 48: │   ├── api/
 49: │   │   └── auth/
 50: │   │       └── [...nextauth]/
 51: │   │           └── route.ts         # Auth.js configuration
 52: │   ├── login/
 53: │   │   └── page.tsx                 # Login page
 54: │   ├── dashboard/
 55: │   │   └── page.tsx                 # Protected dashboard
 56: │   └── layout.tsx                   # Root layout
 57: ├── lib/
 58: │   ├── auth.ts                      # Auth.js setup
 59: │   ├── db.ts                        # Database client
 60: │   └── password.ts                  # Password hashing
 61: ├── middleware.ts                    # Route protection
 62: └── types/
 63:     └── next-auth.d.ts               # TypeScript types
 64: ```
 65: 
 66: ## Implementation
 67: 
 68: ### 1. Auth.js Configuration
 69: 
 70: **app/api/auth/[...nextauth]/route.ts:**
 71: 
 72: ```typescript
 73: import NextAuth from 'next-auth'
 74: import GoogleProvider from 'next-auth/providers/google'
 75: import GitHubProvider from 'next-auth/providers/github'
 76: import CredentialsProvider from 'next-auth/providers/credentials'
 77: import { z } from 'zod'
 78: import { hash, verify } from '@node-rs/argon2'
 79: import { db } from '@/lib/db'
 80: 
 81: const LoginSchema = z.object({
 82:   email: z.string().email(),
 83:   password: z.string().min(8),
 84: })
 85: 
 86: export const { handlers, signIn, signOut, auth } = NextAuth({
 87:   providers: [
 88:     // OAuth 2.1 Providers (PKCE automatic)
 89:     GoogleProvider({
 90:       clientId: process.env.GOOGLE_CLIENT_ID!,
 91:       clientSecret: process.env.GOOGLE_CLIENT_SECRET!,
 92:       authorization: {
 93:         params: {
 94:           prompt: 'consent',
 95:           access_type: 'offline',
 96:           response_type: 'code',
 97:         },
 98:       },
 99:     }),
100: 
101:     GitHubProvider({
102:       clientId: process.env.GITHUB_CLIENT_ID!,
103:       clientSecret: process.env.GITHUB_CLIENT_SECRET!,
104:     }),
105: 
106:     // Credentials Provider
107:     CredentialsProvider({
108:       id: 'credentials',
109:       name: 'Email and Password',
110:       credentials: {
111:         email: { label: 'Email', type: 'email' },
112:         password: { label: 'Password', type: 'password' },
113:       },
114:       async authorize(credentials) {
115:         const result = LoginSchema.safeParse(credentials)
116:         if (!result.success) {
117:           throw new Error('Invalid credentials')
118:         }
119: 
120:         const { email, password } = result.data
121: 
122:         // Find user
123:         const user = await db.user.findUnique({ where: { email } })
124:         if (!user?.passwordHash) {
125:           throw new Error('Invalid credentials')
126:         }
127: 
128:         // Verify password (Argon2id, timing-safe)
129:         const isValid = await verify(user.passwordHash, password)
130:         if (!isValid) {
131:           throw new Error('Invalid credentials')
132:         }
133: 
134:         return {
135:           id: user.id,
136:           email: user.email,
137:           name: user.name,
138:           role: user.role,
139:         }
140:       },
141:     }),
142:   ],
143: 
144:   session: {
145:     strategy: 'jwt',
146:     maxAge: 7 * 24 * 60 * 60, // 7 days
147:   },
148: 
149:   callbacks: {
150:     async jwt({ token, user, account, trigger }) {
151:       // Initial sign in
152:       if (user) {
153:         token.id = user.id
154:         token.role = user.role
155:       }
156: 
157:       // OAuth tokens
158:       if (account) {
159:         token.accessToken = account.access_token
160:         token.refreshToken = account.refresh_token
161:         token.accessTokenExpires = account.expires_at
162:       }
163: 
164:       // Refresh access token if expired
165:       if (trigger === 'update' && token.accessTokenExpires) {
166:         if (Date.now() < token.accessTokenExpires * 1000) {
167:           return token
168:         }
169:         return refreshAccessToken(token)
170:       }
171: 
172:       return token
173:     },
174: 
175:     async session({ session, token }) {
176:       if (session.user) {
177:         session.user.id = token.id as string
178:         session.user.role = token.role as string
179:       }
180:       return session
181:     },
182: 
183:     async authorized({ auth, request }) {
184:       const { pathname } = request.nextUrl
185: 
186:       // Public routes
187:       if (pathname === '/login' || pathname === '/') {
188:         return true
189:       }
190: 
191:       // Protected routes
192:       if (pathname.startsWith('/dashboard')) {
193:         return !!auth?.user
194:       }
195: 
196:       // Admin routes
197:       if (pathname.startsWith('/admin')) {
198:         return auth?.user?.role === 'admin'
199:       }
200: 
201:       return true
202:     },
203:   },
204: 
205:   pages: {
206:     signIn: '/login',
207:     error: '/login',
208:   },
209: })
210: 
211: async function refreshAccessToken(token: any) {
212:   try {
213:     const response = await fetch('https://oauth2.googleapis.com/token', {
214:       method: 'POST',
215:       headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
216:       body: new URLSearchParams({
217:         client_id: process.env.GOOGLE_CLIENT_ID!,
218:         client_secret: process.env.GOOGLE_CLIENT_SECRET!,
219:         grant_type: 'refresh_token',
220:         refresh_token: token.refreshToken,
221:       }),
222:     })
223: 
224:     const refreshedTokens = await response.json()
225: 
226:     if (!response.ok) {
227:       throw refreshedTokens
228:     }
229: 
230:     return {
231:       ...token,
232:       accessToken: refreshedTokens.access_token,
233:       accessTokenExpires: Date.now() + refreshedTokens.expires_in * 1000,
234:       refreshToken: refreshedTokens.refresh_token ?? token.refreshToken,
235:     }
236:   } catch (error) {
237:     console.error('Error refreshing access token', error)
238:     return { ...token, error: 'RefreshAccessTokenError' }
239:   }
240: }
241: 
242: export const { GET, POST } = handlers
243: ```
244: 
245: ### 2. Login Page
246: 
247: **app/login/page.tsx:**
248: 
249: ```typescript
250: 'use client'
251: 
252: import { signIn } from 'next-auth/react'
253: import { useState } from 'react'
254: import { z } from 'zod'
255: 
256: const LoginSchema = z.object({
257:   email: z.string().email('Invalid email'),
258:   password: z.string().min(8, 'Password must be 8+ characters'),
259: })
260: 
261: export default function LoginPage() {
262:   const [error, setError] = useState('')
263: 
264:   async function handleCredentialsLogin(e: React.FormEvent<HTMLFormElement>) {
265:     e.preventDefault()
266:     const formData = new FormData(e.currentTarget)
267: 
268:     const result = LoginSchema.safeParse({
269:       email: formData.get('email'),
270:       password: formData.get('password'),
271:     })
272: 
273:     if (!result.success) {
274:       setError(result.error.errors[0].message)
275:       return
276:     }
277: 
278:     const response = await signIn('credentials', {
279:       email: result.data.email,
280:       password: result.data.password,
281:       redirect: false,
282:     })
283: 
284:     if (response?.error) {
285:       setError('Invalid credentials')
286:     } else {
287:       window.location.href = '/dashboard'
288:     }
289:   }
290: 
291:   async function handleOAuthLogin(provider: 'google' | 'github') {
292:     await signIn(provider, { callbackUrl: '/dashboard' })
293:   }
294: 
295:   return (
296:     <div className="min-h-screen flex items-center justify-center">
297:       <div className="max-w-md w-full space-y-8">
298:         <h2 className="text-3xl font-bold text-center">Sign In</h2>
299: 
300:         {/* OAuth Providers */}
301:         <div className="space-y-3">
302:           <button
303:             onClick={() => handleOAuthLogin('google')}
304:             className="w-full flex items-center justify-center gap-3 px-4 py-2 border rounded-lg hover:bg-gray-50"
305:           >
306:             Continue with Google
307:           </button>
308: 
309:           <button
310:             onClick={() => handleOAuthLogin('github')}
311:             className="w-full flex items-center justify-center gap-3 px-4 py-2 border rounded-lg hover:bg-gray-50"
312:           >
313:             Continue with GitHub
314:           </button>
315:         </div>
316: 
317:         <div className="relative">
318:           <div className="absolute inset-0 flex items-center">
319:             <div className="w-full border-t border-gray-300" />
320:           </div>
321:           <div className="relative flex justify-center text-sm">
322:             <span className="px-2 bg-white text-gray-500">Or continue with</span>
323:           </div>
324:         </div>
325: 
326:         {/* Credentials Login */}
327:         <form onSubmit={handleCredentialsLogin} className="space-y-4">
328:           <div>
329:             <label htmlFor="email" className="block text-sm font-medium text-gray-700">
330:               Email
331:             </label>
332:             <input
333:               id="email"
334:               name="email"
335:               type="email"
336:               required
337:               className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
338:             />
339:           </div>
340: 
341:           <div>
342:             <label htmlFor="password" className="block text-sm font-medium text-gray-700">
343:               Password
344:             </label>
345:             <input
346:               id="password"
347:               name="password"
348:               type="password"
349:               required
350:               className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
351:             />
352:           </div>
353: 
354:           {error && (
355:             <div className="text-red-600 text-sm">{error}</div>
356:           )}
357: 
358:           <button
359:             type="submit"
360:             className="w-full bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700"
361:           >
362:             Sign In
363:           </button>
364:         </form>
365:       </div>
366:     </div>
367:   )
368: }
369: ```
370: 
371: ### 3. Protected Dashboard
372: 
373: **app/dashboard/page.tsx:**
374: 
375: ```typescript
376: import { auth } from '@/app/api/auth/[...nextauth]/route'
377: import { redirect } from 'next/navigation'
378: 
379: export default async function DashboardPage() {
380:   const session = await auth()
381: 
382:   if (!session) {
383:     redirect('/login')
384:   }
385: 
386:   return (
387:     <div className="min-h-screen p-8">
388:       <h1 className="text-3xl font-bold mb-4">Dashboard</h1>
389: 
390:       <div className="bg-white shadow rounded-lg p-6">
391:         <h2 className="text-xl font-semibold mb-4">Session Information</h2>
392: 
393:         <dl className="space-y-2">
394:           <div>
395:             <dt className="font-medium text-gray-700">Email:</dt>
396:             <dd className="text-gray-900">{session.user?.email}</dd>
397:           </div>
398: 
399:           <div>
400:             <dt className="font-medium text-gray-700">Name:</dt>
401:             <dd className="text-gray-900">{session.user?.name}</dd>
402:           </div>
403: 
404:           <div>
405:             <dt className="font-medium text-gray-700">Role:</dt>
406:             <dd className="text-gray-900">{session.user?.role}</dd>
407:           </div>
408:         </dl>
409:       </div>
410:     </div>
411:   )
412: }
413: ```
414: 
415: ### 4. Middleware (Route Protection)
416: 
417: **middleware.ts:**
418: 
419: ```typescript
420: import { auth } from '@/app/api/auth/[...nextauth]/route'
421: 
422: export default auth((req) => {
423:   const { pathname } = req.nextUrl
424: 
425:   // Redirect authenticated users away from login
426:   if (pathname === '/login' && req.auth) {
427:     return Response.redirect(new URL('/dashboard', req.url))
428:   }
429: 
430:   // Protect dashboard routes
431:   if (pathname.startsWith('/dashboard') && !req.auth) {
432:     return Response.redirect(new URL('/login', req.url))
433:   }
434: 
435:   // Protect admin routes
436:   if (pathname.startsWith('/admin') && req.auth?.user?.role !== 'admin') {
437:     return Response.redirect(new URL('/dashboard', req.url))
438:   }
439: })
440: 
441: export const config = {
442:   matcher: ['/((?!api|_next/static|_next/image|favicon.ico).*)'],
443: }
444: ```
445: 
446: ## Database Schema (Prisma)
447: 
448: **prisma/schema.prisma:**
449: 
450: ```prisma
451: generator client {
452:   provider = "prisma-client-js"
453: }
454: 
455: datasource db {
456:   provider = "postgresql"
457:   url      = env("DATABASE_URL")
458: }
459: 
460: model User {
461:   id           String    @id @default(cuid())
462:   email        String    @unique
463:   name         String?
464:   passwordHash String?
465:   role         String    @default("user")
466:   createdAt    DateTime  @default(now())
467:   updatedAt    DateTime  @updatedAt
468: 
469:   @@index([email])
470: }
471: ```
472: 
473: ## Running the Example
474: 
475: 1. **Install dependencies:**
476:    ```bash
477:    npm install
478:    ```
479: 
480: 2. **Set up database:**
481:    ```bash
482:    npx prisma migrate dev
483:    ```
484: 
485: 3. **Run development server:**
486:    ```bash
487:    npm run dev
488:    ```
489: 
490: 4. **Test:**
491:    - Visit http://localhost:3000/login
492:    - Sign in with Google/GitHub or credentials
493:    - Access /dashboard (protected route)
494: 
495: ## Security Features
496: 
497: - OAuth 2.1 with PKCE (automatic in Auth.js)
498: - Argon2id password hashing (OWASP 2025 parameters)
499: - JWT sessions with EdDSA signing
500: - HTTP-only cookies for session storage
501: - CSRF protection (built-in)
502: - Role-based access control
503: - Refresh token rotation
504: 
505: ## Production Checklist
506: 
507: - [ ] Set strong NEXTAUTH_SECRET
508: - [ ] Configure OAuth redirect URIs in providers
509: - [ ] Enable HTTPS
510: - [ ] Set up rate limiting on login endpoint
511: - [ ] Implement password reset flow
512: - [ ] Add email verification
513: - [ ] Set up monitoring and alerting
514: - [ ] Configure session timeout
515: - [ ] Add audit logging
````

## File: nextjs/guides/nextjs-best-practices/async-patterns.md
````markdown
 1: # Async Patterns
 2: 
 3: In Next.js 15+, `params`, `searchParams`, `cookies()`, and `headers()` are asynchronous.
 4: 
 5: ## Async Params and SearchParams
 6: 
 7: Always type them as `Promise<...>` and await them.
 8: 
 9: ### Pages and Layouts
10: 
11: ```tsx
12: type Props = { params: Promise<{ slug: string }> }
13: 
14: export default async function Page({ params }: Props) {
15:   const { slug } = await params
16: }
17: ```
18: 
19: ### Route Handlers
20: 
21: ```tsx
22: export async function GET(
23:   request: Request,
24:   { params }: { params: Promise<{ id: string }> }
25: ) {
26:   const { id } = await params
27: }
28: ```
29: 
30: ### SearchParams
31: 
32: ```tsx
33: type Props = {
34:   params: Promise<{ slug: string }>
35:   searchParams: Promise<{ query?: string }>
36: }
37: 
38: export default async function Page({ params, searchParams }: Props) {
39:   const { slug } = await params
40:   const { query } = await searchParams
41: }
42: ```
43: 
44: ### Synchronous Components
45: 
46: Use `React.use()` for non-async components:
47: 
48: ```tsx
49: import { use } from 'react'
50: 
51: type Props = { params: Promise<{ slug: string }> }
52: 
53: export default function Page({ params }: Props) {
54:   const { slug } = use(params)
55: }
56: ```
57: 
58: ### generateMetadata
59: 
60: ```tsx
61: type Props = { params: Promise<{ slug: string }> }
62: 
63: export async function generateMetadata({ params }: Props): Promise<Metadata> {
64:   const { slug } = await params
65:   return { title: slug }
66: }
67: ```
68: 
69: ## Async Cookies and Headers
70: 
71: ```tsx
72: import { cookies, headers } from 'next/headers'
73: 
74: export default async function Page() {
75:   const cookieStore = await cookies()
76:   const headersList = await headers()
77: 
78:   const theme = cookieStore.get('theme')
79:   const userAgent = headersList.get('user-agent')
80: }
81: ```
82: 
83: ## Migration Codemod
84: 
85: ```bash
86: npx @next/codemod@latest next-async-request-api .
87: ```
````

## File: nextjs/guides/nextjs-best-practices/bundling.md
````markdown
  1: # Bundling
  2: 
  3: Fix common bundling issues with third-party packages.
  4: 
  5: ## Server-Incompatible Packages
  6: 
  7: Some packages use browser APIs (`window`, `document`, `localStorage`) and fail in Server Components.
  8: 
  9: ### Error Signs
 10: 
 11: ```
 12: ReferenceError: window is not defined
 13: ReferenceError: document is not defined
 14: ReferenceError: localStorage is not defined
 15: Module not found: Can't resolve 'fs'
 16: ```
 17: 
 18: ### Solution 1: Mark as Client-Only
 19: 
 20: If the package is only needed on client:
 21: 
 22: ```tsx
 23: // Bad: Fails - package uses window
 24: import SomeChart from 'some-chart-library'
 25: 
 26: export default function Page() {
 27:   return <SomeChart />
 28: }
 29: 
 30: // Good: Use dynamic import with ssr: false
 31: import dynamic from 'next/dynamic'
 32: 
 33: const SomeChart = dynamic(() => import('some-chart-library'), {
 34:   ssr: false,
 35: })
 36: 
 37: export default function Page() {
 38:   return <SomeChart />
 39: }
 40: ```
 41: 
 42: ### Solution 2: Externalize from Server Bundle
 43: 
 44: For packages that should run on server but have bundling issues:
 45: 
 46: ```js
 47: // next.config.js
 48: module.exports = {
 49:   serverExternalPackages: ['problematic-package'],
 50: }
 51: ```
 52: 
 53: Use this for:
 54: - Packages with native bindings (sharp, bcrypt)
 55: - Packages that don't bundle well (some ORMs)
 56: - Packages with circular dependencies
 57: 
 58: ### Solution 3: Client Component Wrapper
 59: 
 60: Wrap the entire usage in a client component:
 61: 
 62: ```tsx
 63: // components/ChartWrapper.tsx
 64: 'use client'
 65: 
 66: import { Chart } from 'chart-library'
 67: 
 68: export function ChartWrapper(props) {
 69:   return <Chart {...props} />
 70: }
 71: 
 72: // app/page.tsx (server component)
 73: import { ChartWrapper } from '@/components/ChartWrapper'
 74: 
 75: export default function Page() {
 76:   return <ChartWrapper data={data} />
 77: }
 78: ```
 79: 
 80: ## CSS Imports
 81: 
 82: Import CSS files instead of using `<link>` tags. Next.js handles bundling and optimization.
 83: 
 84: ```tsx
 85: // Bad: Manual link tag
 86: <link rel="stylesheet" href="/styles.css" />
 87: 
 88: // Good: Import CSS
 89: import './styles.css'
 90: 
 91: // Good: CSS Modules
 92: import styles from './Button.module.css'
 93: ```
 94: 
 95: ## Polyfills
 96: 
 97: Next.js includes common polyfills automatically. Don't load redundant ones from polyfill.io or similar CDNs.
 98: 
 99: Already included: `Array.from`, `Object.assign`, `Promise`, `fetch`, `Map`, `Set`, `Symbol`, `URLSearchParams`, and 50+ others.
100: 
101: ```tsx
102: // Bad: Redundant polyfills
103: <script src="https://polyfill.io/v3/polyfill.min.js?features=fetch,Promise,Array.from" />
104: 
105: // Good: Next.js includes these automatically
106: ```
107: 
108: ## ESM/CommonJS Issues
109: 
110: ### Error Signs
111: 
112: ```
113: SyntaxError: Cannot use import statement outside a module
114: Error: require() of ES Module
115: Module not found: ESM packages need to be imported
116: ```
117: 
118: ### Solution: Transpile Package
119: 
120: ```js
121: // next.config.js
122: module.exports = {
123:   transpilePackages: ['some-esm-package', 'another-package'],
124: }
125: ```
126: 
127: ## Common Problematic Packages
128: 
129: | Package | Issue | Solution |
130: |---------|-------|----------|
131: | `sharp` | Native bindings | `serverExternalPackages: ['sharp']` |
132: | `bcrypt` | Native bindings | `serverExternalPackages: ['bcrypt']` or use `bcryptjs` |
133: | `canvas` | Native bindings | `serverExternalPackages: ['canvas']` |
134: | `recharts` | Uses window | `dynamic(() => import('recharts'), { ssr: false })` |
135: | `react-quill` | Uses document | `dynamic(() => import('react-quill'), { ssr: false })` |
136: | `mapbox-gl` | Uses window | `dynamic(() => import('mapbox-gl'), { ssr: false })` |
137: | `monaco-editor` | Uses window | `dynamic(() => import('@monaco-editor/react'), { ssr: false })` |
138: | `lottie-web` | Uses document | `dynamic(() => import('lottie-react'), { ssr: false })` |
139: 
140: ## Bundle Analysis
141: 
142: Analyze bundle size with the built-in analyzer (Next.js 16.1+):
143: 
144: ```bash
145: next experimental-analyze
146: ```
147: 
148: This opens an interactive UI to:
149: - Filter by route, environment (client/server), and type
150: - Inspect module sizes and import chains
151: - View treemap visualization
152: 
153: Save output for comparison:
154: 
155: ```bash
156: next experimental-analyze --output
157: # Output saved to .next/diagnostics/analyze
158: ```
159: 
160: Reference: https://nextjs.org/docs/app/guides/package-bundling
161: 
162: ## Migrating from Webpack to Turbopack
163: 
164: Turbopack is the default bundler in Next.js 15+. If you have custom webpack config, migrate to Turbopack-compatible alternatives:
165: 
166: ```js
167: // next.config.js
168: module.exports = {
169:   // Good: Works with Turbopack
170:   serverExternalPackages: ['package'],
171:   transpilePackages: ['package'],
172: 
173:   // Bad: Webpack-only - migrate away from this
174:   webpack: (config) => {
175:     // custom webpack config
176:   },
177: }
178: ```
179: 
180: Reference: https://nextjs.org/docs/app/building-your-application/upgrading/from-webpack-to-turbopack
````

## File: nextjs/guides/nextjs-best-practices/data-patterns.md
````markdown
  1: # Data Patterns
  2: 
  3: Choose the right data fetching pattern for each use case.
  4: 
  5: ## Decision Tree
  6: 
  7: ```
  8: Need to fetch data?
  9: ├── From a Server Component?
 10: │   └── Use: Fetch directly (no API needed)
 11: │
 12: ├── From a Client Component?
 13: │   ├── Is it a mutation (POST/PUT/DELETE)?
 14: │   │   └── Use: Server Action
 15: │   └── Is it a read (GET)?
 16: │       └── Use: Route Handler OR pass from Server Component
 17: │
 18: ├── Need external API access (webhooks, third parties)?
 19: │   └── Use: Route Handler
 20: │
 21: └── Need REST API for mobile app / external clients?
 22:     └── Use: Route Handler
 23: ```
 24: 
 25: ## Pattern 1: Server Components (Preferred for Reads)
 26: 
 27: Fetch data directly in Server Components - no API layer needed.
 28: 
 29: ```tsx
 30: // app/users/page.tsx
 31: async function UsersPage() {
 32:   // Direct database access - no API round-trip
 33:   const users = await db.user.findMany();
 34: 
 35:   // Or fetch from external API
 36:   const posts = await fetch('https://api.example.com/posts').then(r => r.json());
 37: 
 38:   return (
 39:     <ul>
 40:       {users.map(user => <li key={user.id}>{user.name}</li>)}
 41:     </ul>
 42:   );
 43: }
 44: ```
 45: 
 46: **Benefits**:
 47: - No API to maintain
 48: - No client-server waterfall
 49: - Secrets stay on server
 50: - Direct database access
 51: 
 52: ## Pattern 2: Server Actions (Preferred for Mutations)
 53: 
 54: Server Actions are the recommended way to handle mutations.
 55: 
 56: ```tsx
 57: // app/actions.ts
 58: 'use server';
 59: 
 60: import { revalidatePath } from 'next/cache';
 61: 
 62: export async function createPost(formData: FormData) {
 63:   const title = formData.get('title') as string;
 64: 
 65:   await db.post.create({ data: { title } });
 66: 
 67:   revalidatePath('/posts');
 68: }
 69: 
 70: export async function deletePost(id: string) {
 71:   await db.post.delete({ where: { id } });
 72: 
 73:   revalidateTag('posts');
 74: }
 75: ```
 76: 
 77: ```tsx
 78: // app/posts/new/page.tsx
 79: import { createPost } from '@/app/actions';
 80: 
 81: export default function NewPost() {
 82:   return (
 83:     <form action={createPost}>
 84:       <input name="title" required />
 85:       <button type="submit">Create</button>
 86:     </form>
 87:   );
 88: }
 89: ```
 90: 
 91: **Benefits**:
 92: - End-to-end type safety
 93: - Progressive enhancement (works without JS)
 94: - Automatic request handling
 95: - Integrated with React transitions
 96: 
 97: **Constraints**:
 98: - POST only (no GET caching semantics)
 99: - Internal use only (no external access)
100: - Cannot return non-serializable data
101: 
102: ## Pattern 3: Route Handlers (APIs)
103: 
104: Use Route Handlers when you need a REST API.
105: 
106: ```tsx
107: // app/api/posts/route.ts
108: import { NextRequest, NextResponse } from 'next/server';
109: 
110: // GET is cacheable
111: export async function GET(request: NextRequest) {
112:   const posts = await db.post.findMany();
113:   return NextResponse.json(posts);
114: }
115: 
116: // POST for mutations
117: export async function POST(request: NextRequest) {
118:   const body = await request.json();
119:   const post = await db.post.create({ data: body });
120:   return NextResponse.json(post, { status: 201 });
121: }
122: ```
123: 
124: **When to use**:
125: - External API access (mobile apps, third parties)
126: - Webhooks from external services
127: - GET endpoints that need HTTP caching
128: - OpenAPI/Swagger documentation needed
129: 
130: **When NOT to use**:
131: - Internal data fetching (use Server Components)
132: - Mutations from your UI (use Server Actions)
133: 
134: ## Avoiding Data Waterfalls
135: 
136: ### Problem: Sequential Fetches
137: 
138: ```tsx
139: // Bad: Sequential waterfalls
140: async function Dashboard() {
141:   const user = await getUser();        // Wait...
142:   const posts = await getPosts();      // Then wait...
143:   const comments = await getComments(); // Then wait...
144: 
145:   return <div>...</div>;
146: }
147: ```
148: 
149: ### Solution 1: Parallel Fetching with Promise.all
150: 
151: ```tsx
152: // Good: Parallel fetching
153: async function Dashboard() {
154:   const [user, posts, comments] = await Promise.all([
155:     getUser(),
156:     getPosts(),
157:     getComments(),
158:   ]);
159: 
160:   return <div>...</div>;
161: }
162: ```
163: 
164: ### Solution 2: Streaming with Suspense
165: 
166: ```tsx
167: // Good: Show content progressively
168: import { Suspense } from 'react';
169: 
170: async function Dashboard() {
171:   return (
172:     <div>
173:       <Suspense fallback={<UserSkeleton />}>
174:         <UserSection />
175:       </Suspense>
176:       <Suspense fallback={<PostsSkeleton />}>
177:         <PostsSection />
178:       </Suspense>
179:     </div>
180:   );
181: }
182: 
183: async function UserSection() {
184:   const user = await getUser(); // Fetches independently
185:   return <div>{user.name}</div>;
186: }
187: 
188: async function PostsSection() {
189:   const posts = await getPosts(); // Fetches independently
190:   return <PostList posts={posts} />;
191: }
192: ```
193: 
194: ### Solution 3: Preload Pattern
195: 
196: ```tsx
197: // lib/data.ts
198: import { cache } from 'react';
199: 
200: export const getUser = cache(async (id: string) => {
201:   return db.user.findUnique({ where: { id } });
202: });
203: 
204: export const preloadUser = (id: string) => {
205:   void getUser(id); // Fire and forget
206: };
207: ```
208: 
209: ```tsx
210: // app/user/[id]/page.tsx
211: import { getUser, preloadUser } from '@/lib/data';
212: 
213: export default async function UserPage({ params }) {
214:   const { id } = await params;
215: 
216:   // Start fetching early
217:   preloadUser(id);
218: 
219:   // Do other work...
220: 
221:   // Data likely ready by now
222:   const user = await getUser(id);
223:   return <div>{user.name}</div>;
224: }
225: ```
226: 
227: ## Client Component Data Fetching
228: 
229: When Client Components need data:
230: 
231: ### Option 1: Pass from Server Component (Preferred)
232: 
233: ```tsx
234: // Server Component
235: async function Page() {
236:   const data = await fetchData();
237:   return <ClientComponent initialData={data} />;
238: }
239: 
240: // Client Component
241: 'use client';
242: function ClientComponent({ initialData }) {
243:   const [data, setData] = useState(initialData);
244:   // ...
245: }
246: ```
247: 
248: ### Option 2: Fetch on Mount (When Necessary)
249: 
250: ```tsx
251: 'use client';
252: import { useEffect, useState } from 'react';
253: 
254: function ClientComponent() {
255:   const [data, setData] = useState(null);
256: 
257:   useEffect(() => {
258:     fetch('/api/data')
259:       .then(r => r.json())
260:       .then(setData);
261:   }, []);
262: 
263:   if (!data) return <Loading />;
264:   return <div>{data.value}</div>;
265: }
266: ```
267: 
268: ### Option 3: Server Action for Reads (Works But Not Ideal)
269: 
270: Server Actions can be called from Client Components for reads, but this is not their intended purpose:
271: 
272: ```tsx
273: 'use client';
274: import { getData } from './actions';
275: import { useEffect, useState } from 'react';
276: 
277: function ClientComponent() {
278:   const [data, setData] = useState(null);
279: 
280:   useEffect(() => {
281:     getData().then(setData);
282:   }, []);
283: 
284:   return <div>{data?.value}</div>;
285: }
286: ```
287: 
288: **Note**: Server Actions always use POST, so no HTTP caching. Prefer Route Handlers for cacheable reads.
289: 
290: ## Quick Reference
291: 
292: | Pattern | Use Case | HTTP Method | Caching |
293: |---------|----------|-------------|---------|
294: | Server Component fetch | Internal reads | Any | Full Next.js caching |
295: | Server Action | Mutations, form submissions | POST only | No |
296: | Route Handler | External APIs, webhooks | Any | GET can be cached |
297: | Client fetch to API | Client-side reads | Any | HTTP cache headers |
````

## File: nextjs/guides/nextjs-best-practices/debug-tricks.md
````markdown
  1: # Debug Tricks
  2: 
  3: Tricks to speed up debugging Next.js applications.
  4: 
  5: ## MCP Endpoint (Dev Server)
  6: 
  7: Next.js exposes a `/_next/mcp` endpoint in development for AI-assisted debugging via MCP (Model Context Protocol).
  8: 
  9: - **Next.js 16+**: Enabled by default, use `next-devtools-mcp`
 10: - **Next.js < 16**: Requires `experimental.mcpServer: true` in next.config.js
 11: 
 12: Reference: https://nextjs.org/docs/app/guides/mcp
 13: 
 14: **Important**: Find the actual port of the running Next.js dev server (check terminal output or `package.json` scripts). Don't assume port 3000.
 15: 
 16: ### Request Format
 17: 
 18: The endpoint uses JSON-RPC 2.0 over HTTP POST:
 19: 
 20: ```bash
 21: curl -X POST http://localhost:<port>/_next/mcp \
 22:   -H "Content-Type: application/json" \
 23:   -H "Accept: application/json, text/event-stream" \
 24:   -d '{
 25:     "jsonrpc": "2.0",
 26:     "id": "1",
 27:     "method": "tools/call",
 28:     "params": {
 29:       "name": "<tool-name>",
 30:       "arguments": {}
 31:     }
 32:   }'
 33: ```
 34: 
 35: ### Available Tools
 36: 
 37: #### `get_errors`
 38: Get current errors from dev server (build errors, runtime errors with source-mapped stacks):
 39: ```json
 40: { "name": "get_errors", "arguments": {} }
 41: ```
 42: 
 43: #### `get_routes`
 44: Discover all routes by scanning filesystem:
 45: ```json
 46: { "name": "get_routes", "arguments": {} }
 47: // Optional: { "name": "get_routes", "arguments": { "routerType": "app" } }
 48: ```
 49: Returns: `{ "appRouter": ["/", "/api/users/[id]", ...], "pagesRouter": [...] }`
 50: 
 51: #### `get_project_metadata`
 52: Get project path and dev server URL:
 53: ```json
 54: { "name": "get_project_metadata", "arguments": {} }
 55: ```
 56: Returns: `{ "projectPath": "/path/to/project", "devServerUrl": "http://localhost:3000" }`
 57: 
 58: #### `get_page_metadata`
 59: Get runtime metadata about current page render (requires active browser session):
 60: ```json
 61: { "name": "get_page_metadata", "arguments": {} }
 62: ```
 63: Returns segment trie data showing layouts, boundaries, and page components.
 64: 
 65: #### `get_logs`
 66: Get path to Next.js development log file:
 67: ```json
 68: { "name": "get_logs", "arguments": {} }
 69: ```
 70: Returns path to `<distDir>/logs/next-development.log`
 71: 
 72: #### `get_server_action_by_id`
 73: Locate a Server Action by ID:
 74: ```json
 75: { "name": "get_server_action_by_id", "arguments": { "actionId": "<action-id>" } }
 76: ```
 77: 
 78: ### Example: Get Errors
 79: 
 80: ```bash
 81: curl -X POST http://localhost:<port>/_next/mcp \
 82:   -H "Content-Type: application/json" \
 83:   -H "Accept: application/json, text/event-stream" \
 84:   -d '{"jsonrpc":"2.0","id":"1","method":"tools/call","params":{"name":"get_errors","arguments":{}}}'
 85: ```
 86: 
 87: ## Rebuild Specific Routes (Next.js 16+)
 88: 
 89: Use `--debug-build-paths` to rebuild only specific routes instead of the entire app:
 90: 
 91: ```bash
 92: # Rebuild a specific route
 93: next build --debug-build-paths "/dashboard"
 94: 
 95: # Rebuild routes matching a glob
 96: next build --debug-build-paths "/api/*"
 97: 
 98: # Dynamic routes
 99: next build --debug-build-paths "/blog/[slug]"
100: ```
101: 
102: Use this to:
103: - Quickly verify a build fix without full rebuild
104: - Debug static generation issues for specific pages
105: - Iterate faster on build errors
````

## File: nextjs/guides/nextjs-best-practices/directives.md
````markdown
 1: # Directives
 2: 
 3: ## React Directives
 4: 
 5: These are React directives, not Next.js specific.
 6: 
 7: ### `'use client'`
 8: 
 9: Marks a component as a Client Component. Required for:
10: - React hooks (`useState`, `useEffect`, etc.)
11: - Event handlers (`onClick`, `onChange`)
12: - Browser APIs (`window`, `localStorage`)
13: 
14: ```tsx
15: 'use client'
16: 
17: import { useState } from 'react'
18: 
19: export function Counter() {
20:   const [count, setCount] = useState(0)
21:   return <button onClick={() => setCount(count + 1)}>{count}</button>
22: }
23: ```
24: 
25: Reference: https://react.dev/reference/rsc/use-client
26: 
27: ### `'use server'`
28: 
29: Marks a function as a Server Action. Can be passed to Client Components.
30: 
31: ```tsx
32: 'use server'
33: 
34: export async function submitForm(formData: FormData) {
35:   // Runs on server
36: }
37: ```
38: 
39: Or inline within a Server Component:
40: 
41: ```tsx
42: export default function Page() {
43:   async function submit() {
44:     'use server'
45:     // Runs on server
46:   }
47:   return <form action={submit}>...</form>
48: }
49: ```
50: 
51: Reference: https://react.dev/reference/rsc/use-server
52: 
53: ---
54: 
55: ## Next.js Directive
56: 
57: ### `'use cache'`
58: 
59: Marks a function or component for caching. Part of Next.js Cache Components.
60: 
61: ```tsx
62: 'use cache'
63: 
64: export async function getCachedData() {
65:   return await fetchData()
66: }
67: ```
68: 
69: Requires `cacheComponents: true` in `next.config.ts`.
70: 
71: For detailed usage including cache profiles, `cacheLife()`, `cacheTag()`, and `updateTag()`, see the `next-cache-components` skill.
72: 
73: Reference: https://nextjs.org/docs/app/api-reference/directives/use-cache
````

## File: nextjs/guides/nextjs-best-practices/error-handling.md
````markdown
  1: # Error Handling
  2: 
  3: Handle errors gracefully in Next.js applications.
  4: 
  5: Reference: https://nextjs.org/docs/app/getting-started/error-handling
  6: 
  7: ## Error Boundaries
  8: 
  9: ### `error.tsx`
 10: 
 11: Catches errors in a route segment and its children:
 12: 
 13: ```tsx
 14: 'use client'
 15: 
 16: export default function Error({
 17:   error,
 18:   reset,
 19: }: {
 20:   error: Error & { digest?: string }
 21:   reset: () => void
 22: }) {
 23:   return (
 24:     <div>
 25:       <h2>Something went wrong!</h2>
 26:       <button onClick={() => reset()}>Try again</button>
 27:     </div>
 28:   )
 29: }
 30: ```
 31: 
 32: **Important:** `error.tsx` must be a Client Component.
 33: 
 34: ### `global-error.tsx`
 35: 
 36: Catches errors in root layout:
 37: 
 38: ```tsx
 39: 'use client'
 40: 
 41: export default function GlobalError({
 42:   error,
 43:   reset,
 44: }: {
 45:   error: Error & { digest?: string }
 46:   reset: () => void
 47: }) {
 48:   return (
 49:     <html>
 50:       <body>
 51:         <h2>Something went wrong!</h2>
 52:         <button onClick={() => reset()}>Try again</button>
 53:       </body>
 54:     </html>
 55:   )
 56: }
 57: ```
 58: 
 59: **Important:** Must include `<html>` and `<body>` tags.
 60: 
 61: ## Server Actions: Navigation API Gotcha
 62: 
 63: **Do NOT wrap navigation APIs in try-catch.** They throw special errors that Next.js handles internally.
 64: 
 65: Reference: https://nextjs.org/docs/app/api-reference/functions/redirect#behavior
 66: 
 67: ```tsx
 68: 'use server'
 69: 
 70: import { redirect } from 'next/navigation'
 71: import { notFound } from 'next/navigation'
 72: 
 73: // Bad: try-catch catches the navigation "error"
 74: async function createPost(formData: FormData) {
 75:   try {
 76:     const post = await db.post.create({ ... })
 77:     redirect(`/posts/${post.id}`)  // This throws!
 78:   } catch (error) {
 79:     // redirect() throw is caught here - navigation fails!
 80:     return { error: 'Failed to create post' }
 81:   }
 82: }
 83: 
 84: // Good: Call navigation APIs outside try-catch
 85: async function createPost(formData: FormData) {
 86:   let post
 87:   try {
 88:     post = await db.post.create({ ... })
 89:   } catch (error) {
 90:     return { error: 'Failed to create post' }
 91:   }
 92:   redirect(`/posts/${post.id}`)  // Outside try-catch
 93: }
 94: 
 95: // Good: Re-throw navigation errors
 96: async function createPost(formData: FormData) {
 97:   try {
 98:     const post = await db.post.create({ ... })
 99:     redirect(`/posts/${post.id}`)
100:   } catch (error) {
101:     if (error instanceof Error && error.message === 'NEXT_REDIRECT') {
102:       throw error  // Re-throw navigation errors
103:     }
104:     return { error: 'Failed to create post' }
105:   }
106: }
107: ```
108: 
109: Same applies to:
110: - `redirect()` - 307 temporary redirect
111: - `permanentRedirect()` - 308 permanent redirect
112: - `notFound()` - 404 not found
113: - `forbidden()` - 403 forbidden
114: - `unauthorized()` - 401 unauthorized
115: 
116: Use `unstable_rethrow()` to re-throw these errors in catch blocks:
117: 
118: ```tsx
119: import { unstable_rethrow } from 'next/navigation'
120: 
121: async function action() {
122:   try {
123:     // ...
124:     redirect('/success')
125:   } catch (error) {
126:     unstable_rethrow(error) // Re-throws Next.js internal errors
127:     return { error: 'Something went wrong' }
128:   }
129: }
130: ```
131: 
132: ## Redirects
133: 
134: ```tsx
135: import { redirect, permanentRedirect } from 'next/navigation'
136: 
137: // 307 Temporary - use for most cases
138: redirect('/new-path')
139: 
140: // 308 Permanent - use for URL migrations (cached by browsers)
141: permanentRedirect('/new-url')
142: ```
143: 
144: ## Auth Errors
145: 
146: Trigger auth-related error pages:
147: 
148: ```tsx
149: import { forbidden, unauthorized } from 'next/navigation'
150: 
151: async function Page() {
152:   const session = await getSession()
153: 
154:   if (!session) {
155:     unauthorized() // Renders unauthorized.tsx (401)
156:   }
157: 
158:   if (!session.hasAccess) {
159:     forbidden() // Renders forbidden.tsx (403)
160:   }
161: 
162:   return <Dashboard />
163: }
164: ```
165: 
166: Create corresponding error pages:
167: 
168: ```tsx
169: // app/forbidden.tsx
170: export default function Forbidden() {
171:   return <div>You don't have access to this resource</div>
172: }
173: 
174: // app/unauthorized.tsx
175: export default function Unauthorized() {
176:   return <div>Please log in to continue</div>
177: }
178: ```
179: 
180: ## Not Found
181: 
182: ### `not-found.tsx`
183: 
184: Custom 404 page for a route segment:
185: 
186: ```tsx
187: export default function NotFound() {
188:   return (
189:     <div>
190:       <h2>Not Found</h2>
191:       <p>Could not find the requested resource</p>
192:     </div>
193:   )
194: }
195: ```
196: 
197: ### Triggering Not Found
198: 
199: ```tsx
200: import { notFound } from 'next/navigation'
201: 
202: export default async function Page({ params }: { params: Promise<{ id: string }> }) {
203:   const { id } = await params
204:   const post = await getPost(id)
205: 
206:   if (!post) {
207:     notFound()  // Renders closest not-found.tsx
208:   }
209: 
210:   return <div>{post.title}</div>
211: }
212: ```
213: 
214: ## Error Hierarchy
215: 
216: Errors bubble up to the nearest error boundary:
217: 
218: ```
219: app/
220: ├── error.tsx           # Catches errors from all children
221: ├── blog/
222: │   ├── error.tsx       # Catches errors in /blog/*
223: │   └── [slug]/
224: │       ├── error.tsx   # Catches errors in /blog/[slug]
225: │       └── page.tsx
226: └── layout.tsx          # Errors here go to global-error.tsx
227: ```
````

## File: nextjs/guides/nextjs-best-practices/file-conventions.md
````markdown
  1: # File Conventions
  2: 
  3: Next.js App Router uses file-based routing with special file conventions.
  4: 
  5: ## Project Structure
  6: 
  7: Reference: https://nextjs.org/docs/app/getting-started/project-structure
  8: 
  9: ```
 10: app/
 11: ├── layout.tsx          # Root layout (required)
 12: ├── page.tsx            # Home page (/)
 13: ├── loading.tsx         # Loading UI
 14: ├── error.tsx           # Error UI
 15: ├── not-found.tsx       # 404 UI
 16: ├── global-error.tsx    # Global error UI
 17: ├── route.ts            # API endpoint
 18: ├── template.tsx        # Re-rendered layout
 19: ├── default.tsx         # Parallel route fallback
 20: ├── blog/
 21: │   ├── page.tsx        # /blog
 22: │   └── [slug]/
 23: │       └── page.tsx    # /blog/:slug
 24: └── (group)/            # Route group (no URL impact)
 25:     └── page.tsx
 26: ```
 27: 
 28: ## Special Files
 29: 
 30: | File | Purpose |
 31: |------|---------|
 32: | `page.tsx` | UI for a route segment |
 33: | `layout.tsx` | Shared UI for segment and children |
 34: | `loading.tsx` | Loading UI (Suspense boundary) |
 35: | `error.tsx` | Error UI (Error boundary) |
 36: | `not-found.tsx` | 404 UI |
 37: | `route.ts` | API endpoint |
 38: | `template.tsx` | Like layout but re-renders on navigation |
 39: | `default.tsx` | Fallback for parallel routes |
 40: 
 41: ## Route Segments
 42: 
 43: ```
 44: app/
 45: ├── blog/               # Static segment: /blog
 46: ├── [slug]/             # Dynamic segment: /:slug
 47: ├── [...slug]/          # Catch-all: /a/b/c
 48: ├── [[...slug]]/        # Optional catch-all: / or /a/b/c
 49: └── (marketing)/        # Route group (ignored in URL)
 50: ```
 51: 
 52: ## Parallel Routes
 53: 
 54: ```
 55: app/
 56: ├── @analytics/
 57: │   └── page.tsx
 58: ├── @sidebar/
 59: │   └── page.tsx
 60: └── layout.tsx          # Receives { analytics, sidebar } as props
 61: ```
 62: 
 63: ## Intercepting Routes
 64: 
 65: ```
 66: app/
 67: ├── feed/
 68: │   └── page.tsx
 69: ├── @modal/
 70: │   └── (.)photo/[id]/  # Intercepts /photo/[id] from /feed
 71: │       └── page.tsx
 72: └── photo/[id]/
 73:     └── page.tsx
 74: ```
 75: 
 76: Conventions:
 77: - `(.)` - same level
 78: - `(..)` - one level up
 79: - `(..)(..)` - two levels up
 80: - `(...)` - from root
 81: 
 82: ## Private Folders
 83: 
 84: ```
 85: app/
 86: ├── _components/        # Private folder (not a route)
 87: │   └── Button.tsx
 88: └── page.tsx
 89: ```
 90: 
 91: Prefix with `_` to exclude from routing.
 92: 
 93: ## Middleware / Proxy
 94: 
 95: ### Next.js 14-15: `middleware.ts`
 96: 
 97: ```ts
 98: // middleware.ts (root of project)
 99: import { NextResponse } from 'next/server';
100: import type { NextRequest } from 'next/server';
101: 
102: export function middleware(request: NextRequest) {
103:   // Auth, redirects, rewrites, etc.
104:   return NextResponse.next();
105: }
106: 
107: export const config = {
108:   matcher: ['/dashboard/:path*', '/api/:path*'],
109: };
110: ```
111: 
112: ### Next.js 16+: `proxy.ts`
113: 
114: Renamed for clarity - same capabilities, different names:
115: 
116: ```ts
117: // proxy.ts (root of project)
118: import { NextResponse } from 'next/server';
119: import type { NextRequest } from 'next/server';
120: 
121: export function proxy(request: NextRequest) {
122:   // Same logic as middleware
123:   return NextResponse.next();
124: }
125: 
126: export const config = {
127:   matcher: ['/dashboard/:path*', '/api/:path*'],
128: };
129: ```
130: 
131: | Version | File | Export | Config |
132: |---------|------|--------|--------|
133: | v14-15 | `middleware.ts` | `middleware()` | `config` |
134: | v16+ | `proxy.ts` | `proxy()` | `config` |
135: 
136: **Migration**: Run `npx @next/codemod@latest upgrade` to auto-rename.
137: 
138: ## File Conventions Reference
139: 
140: Reference: https://nextjs.org/docs/app/api-reference/file-conventions
````

## File: nextjs/guides/nextjs-best-practices/font.md
````markdown
  1: # Font Optimization
  2: 
  3: Use `next/font` for automatic font optimization with zero layout shift.
  4: 
  5: ## Google Fonts
  6: 
  7: ```tsx
  8: // app/layout.tsx
  9: import { Inter } from 'next/font/google'
 10: 
 11: const inter = Inter({ subsets: ['latin'] })
 12: 
 13: export default function RootLayout({ children }: { children: React.ReactNode }) {
 14:   return (
 15:     <html lang="en" className={inter.className}>
 16:       <body>{children}</body>
 17:     </html>
 18:   )
 19: }
 20: ```
 21: 
 22: ## Multiple Fonts
 23: 
 24: ```tsx
 25: import { Inter, Roboto_Mono } from 'next/font/google'
 26: 
 27: const inter = Inter({
 28:   subsets: ['latin'],
 29:   variable: '--font-inter',
 30: })
 31: 
 32: const robotoMono = Roboto_Mono({
 33:   subsets: ['latin'],
 34:   variable: '--font-roboto-mono',
 35: })
 36: 
 37: export default function RootLayout({ children }: { children: React.ReactNode }) {
 38:   return (
 39:     <html lang="en" className={`${inter.variable} ${robotoMono.variable}`}>
 40:       <body>{children}</body>
 41:     </html>
 42:   )
 43: }
 44: ```
 45: 
 46: Use in CSS:
 47: ```css
 48: body {
 49:   font-family: var(--font-inter);
 50: }
 51: 
 52: code {
 53:   font-family: var(--font-roboto-mono);
 54: }
 55: ```
 56: 
 57: ## Font Weights and Styles
 58: 
 59: ```tsx
 60: // Single weight
 61: const inter = Inter({
 62:   subsets: ['latin'],
 63:   weight: '400',
 64: })
 65: 
 66: // Multiple weights
 67: const inter = Inter({
 68:   subsets: ['latin'],
 69:   weight: ['400', '500', '700'],
 70: })
 71: 
 72: // Variable font (recommended) - includes all weights
 73: const inter = Inter({
 74:   subsets: ['latin'],
 75:   // No weight needed - variable fonts support all weights
 76: })
 77: 
 78: // With italic
 79: const inter = Inter({
 80:   subsets: ['latin'],
 81:   style: ['normal', 'italic'],
 82: })
 83: ```
 84: 
 85: ## Local Fonts
 86: 
 87: ```tsx
 88: import localFont from 'next/font/local'
 89: 
 90: const myFont = localFont({
 91:   src: './fonts/MyFont.woff2',
 92: })
 93: 
 94: // Multiple files for different weights
 95: const myFont = localFont({
 96:   src: [
 97:     {
 98:       path: './fonts/MyFont-Regular.woff2',
 99:       weight: '400',
100:       style: 'normal',
101:     },
102:     {
103:       path: './fonts/MyFont-Bold.woff2',
104:       weight: '700',
105:       style: 'normal',
106:     },
107:   ],
108: })
109: 
110: // Variable font
111: const myFont = localFont({
112:   src: './fonts/MyFont-Variable.woff2',
113:   variable: '--font-my-font',
114: })
115: ```
116: 
117: ## Tailwind CSS Integration
118: 
119: ```tsx
120: // app/layout.tsx
121: import { Inter } from 'next/font/google'
122: 
123: const inter = Inter({
124:   subsets: ['latin'],
125:   variable: '--font-inter',
126: })
127: 
128: export default function RootLayout({ children }) {
129:   return (
130:     <html lang="en" className={inter.variable}>
131:       <body>{children}</body>
132:     </html>
133:   )
134: }
135: ```
136: 
137: ```js
138: // tailwind.config.js
139: module.exports = {
140:   theme: {
141:     extend: {
142:       fontFamily: {
143:         sans: ['var(--font-inter)'],
144:       },
145:     },
146:   },
147: }
148: ```
149: 
150: ## Preloading Subsets
151: 
152: Only load needed character subsets:
153: 
154: ```tsx
155: // Latin only (most common)
156: const inter = Inter({ subsets: ['latin'] })
157: 
158: // Multiple subsets
159: const inter = Inter({ subsets: ['latin', 'latin-ext', 'cyrillic'] })
160: ```
161: 
162: ## Display Strategy
163: 
164: Control font loading behavior:
165: 
166: ```tsx
167: const inter = Inter({
168:   subsets: ['latin'],
169:   display: 'swap', // Default - shows fallback, swaps when loaded
170: })
171: 
172: // Options:
173: // 'auto' - browser decides
174: // 'block' - short block period, then swap
175: // 'swap' - immediate fallback, swap when ready (recommended)
176: // 'fallback' - short block, short swap, then fallback
177: // 'optional' - short block, no swap (use if font is optional)
178: ```
179: 
180: ## Don't Use Manual Font Links
181: 
182: Always use `next/font` instead of `<link>` tags for Google Fonts.
183: 
184: ```tsx
185: // Bad: Manual link tag (blocks rendering, no optimization)
186: <link href="https://fonts.googleapis.com/css2?family=Inter" rel="stylesheet" />
187: 
188: // Bad: Missing display and preconnect
189: <link href="https://fonts.googleapis.com/css2?family=Inter" rel="stylesheet" />
190: 
191: // Good: Use next/font (self-hosted, zero layout shift)
192: import { Inter } from 'next/font/google'
193: 
194: const inter = Inter({ subsets: ['latin'] })
195: ```
196: 
197: ## Common Mistakes
198: 
199: ```tsx
200: // Bad: Importing font in every component
201: // components/Button.tsx
202: import { Inter } from 'next/font/google'
203: const inter = Inter({ subsets: ['latin'] }) // Creates new instance each time!
204: 
205: // Good: Import once in layout, use CSS variable
206: // app/layout.tsx
207: const inter = Inter({ subsets: ['latin'], variable: '--font-inter' })
208: 
209: // Bad: Using @import in CSS (blocks rendering)
210: /* globals.css */
211: @import url('https://fonts.googleapis.com/css2?family=Inter');
212: 
213: // Good: Use next/font (self-hosted, no network request)
214: import { Inter } from 'next/font/google'
215: 
216: // Bad: Loading all weights when only using a few
217: const inter = Inter({ subsets: ['latin'] }) // Loads all weights
218: 
219: // Good: Specify only needed weights (for non-variable fonts)
220: const inter = Inter({ subsets: ['latin'], weight: ['400', '700'] })
221: 
222: // Bad: Missing subset - loads all characters
223: const inter = Inter({})
224: 
225: // Good: Always specify subset
226: const inter = Inter({ subsets: ['latin'] })
227: ```
228: 
229: ## Font in Specific Components
230: 
231: ```tsx
232: // For component-specific fonts, export from a shared file
233: // lib/fonts.ts
234: import { Inter, Playfair_Display } from 'next/font/google'
235: 
236: export const inter = Inter({ subsets: ['latin'], variable: '--font-inter' })
237: export const playfair = Playfair_Display({ subsets: ['latin'], variable: '--font-playfair' })
238: 
239: // components/Heading.tsx
240: import { playfair } from '@/lib/fonts'
241: 
242: export function Heading({ children }) {
243:   return <h1 className={playfair.className}>{children}</h1>
244: }
245: ```
````

## File: nextjs/guides/nextjs-best-practices/functions.md
````markdown
  1: # Functions
  2: 
  3: Next.js function APIs.
  4: 
  5: Reference: https://nextjs.org/docs/app/api-reference/functions
  6: 
  7: ## Navigation Hooks (Client)
  8: 
  9: | Hook | Purpose | Reference |
 10: |------|---------|-----------|
 11: | `useRouter` | Programmatic navigation (`push`, `replace`, `back`, `refresh`) | [Docs](https://nextjs.org/docs/app/api-reference/functions/use-router) |
 12: | `usePathname` | Get current pathname | [Docs](https://nextjs.org/docs/app/api-reference/functions/use-pathname) |
 13: | `useSearchParams` | Read URL search parameters | [Docs](https://nextjs.org/docs/app/api-reference/functions/use-search-params) |
 14: | `useParams` | Access dynamic route parameters | [Docs](https://nextjs.org/docs/app/api-reference/functions/use-params) |
 15: | `useSelectedLayoutSegment` | Active child segment (one level) | [Docs](https://nextjs.org/docs/app/api-reference/functions/use-selected-layout-segment) |
 16: | `useSelectedLayoutSegments` | All active segments below layout | [Docs](https://nextjs.org/docs/app/api-reference/functions/use-selected-layout-segments) |
 17: | `useLinkStatus` | Check link prefetch status | [Docs](https://nextjs.org/docs/app/api-reference/functions/use-link-status) |
 18: | `useReportWebVitals` | Report Core Web Vitals metrics | [Docs](https://nextjs.org/docs/app/api-reference/functions/use-report-web-vitals) |
 19: 
 20: ## Server Functions
 21: 
 22: | Function | Purpose | Reference |
 23: |----------|---------|-----------|
 24: | `cookies` | Read/write cookies | [Docs](https://nextjs.org/docs/app/api-reference/functions/cookies) |
 25: | `headers` | Read request headers | [Docs](https://nextjs.org/docs/app/api-reference/functions/headers) |
 26: | `draftMode` | Enable preview of unpublished CMS content | [Docs](https://nextjs.org/docs/app/api-reference/functions/draft-mode) |
 27: | `after` | Run code after response finishes streaming | [Docs](https://nextjs.org/docs/app/api-reference/functions/after) |
 28: | `connection` | Wait for connection before dynamic rendering | [Docs](https://nextjs.org/docs/app/api-reference/functions/connection) |
 29: | `userAgent` | Parse User-Agent header | [Docs](https://nextjs.org/docs/app/api-reference/functions/userAgent) |
 30: 
 31: ## Generate Functions
 32: 
 33: | Function | Purpose | Reference |
 34: |----------|---------|-----------|
 35: | `generateStaticParams` | Pre-render dynamic routes at build time | [Docs](https://nextjs.org/docs/app/api-reference/functions/generate-static-params) |
 36: | `generateMetadata` | Dynamic metadata | [Docs](https://nextjs.org/docs/app/api-reference/functions/generate-metadata) |
 37: | `generateViewport` | Dynamic viewport config | [Docs](https://nextjs.org/docs/app/api-reference/functions/generate-viewport) |
 38: | `generateSitemaps` | Multiple sitemaps for large sites | [Docs](https://nextjs.org/docs/app/api-reference/functions/generate-sitemaps) |
 39: | `generateImageMetadata` | Multiple OG images per route | [Docs](https://nextjs.org/docs/app/api-reference/functions/generate-image-metadata) |
 40: 
 41: ## Request/Response
 42: 
 43: | Function | Purpose | Reference |
 44: |----------|---------|-----------|
 45: | `NextRequest` | Extended Request with helpers | [Docs](https://nextjs.org/docs/app/api-reference/functions/next-request) |
 46: | `NextResponse` | Extended Response with helpers | [Docs](https://nextjs.org/docs/app/api-reference/functions/next-response) |
 47: | `ImageResponse` | Generate OG images | [Docs](https://nextjs.org/docs/app/api-reference/functions/image-response) |
 48: 
 49: ## Common Examples
 50: 
 51: ### Navigation
 52: 
 53: Use `next/link` for internal navigation instead of `<a>` tags.
 54: 
 55: ```tsx
 56: // Bad: Plain anchor tag
 57: <a href="/about">About</a>
 58: 
 59: // Good: Next.js Link
 60: import Link from 'next/link'
 61: 
 62: <Link href="/about">About</Link>
 63: ```
 64: 
 65: Active link styling:
 66: 
 67: ```tsx
 68: 'use client'
 69: 
 70: import Link from 'next/link'
 71: import { usePathname } from 'next/navigation'
 72: 
 73: export function NavLink({ href, children }) {
 74:   const pathname = usePathname()
 75: 
 76:   return (
 77:     <Link href={href} className={pathname === href ? 'active' : ''}>
 78:       {children}
 79:     </Link>
 80:   )
 81: }
 82: ```
 83: 
 84: ### Static Generation
 85: 
 86: ```tsx
 87: // app/blog/[slug]/page.tsx
 88: export async function generateStaticParams() {
 89:   const posts = await getPosts()
 90:   return posts.map((post) => ({ slug: post.slug }))
 91: }
 92: ```
 93: 
 94: ### After Response
 95: 
 96: ```tsx
 97: import { after } from 'next/server'
 98: 
 99: export async function POST(request: Request) {
100:   const data = await processRequest(request)
101: 
102:   after(async () => {
103:     await logAnalytics(data)
104:   })
105: 
106:   return Response.json({ success: true })
107: }
108: ```
````

## File: nextjs/guides/nextjs-best-practices/GUIDE.md
````markdown
  1: ---
  2: name: next-best-practices
  3: description: Next.js best practices - file conventions, RSC boundaries, data patterns, async APIs, metadata, error handling, route handlers, image/font optimization, bundling
  4: user-invocable: false
  5: ---
  6: 
  7: > **Master router scope:** Use the master version gate before applying examples. Existing project configuration, security requirements and installed framework APIs take precedence over source-era defaults.
  8: 
  9: 
 10: # Next.js Best Practices
 11: 
 12: Apply these rules when writing or reviewing Next.js code.
 13: 
 14: ## File Conventions
 15: 
 16: See [file-conventions.md](./file-conventions.md) for:
 17: - Project structure and special files
 18: - Route segments (dynamic, catch-all, groups)
 19: - Parallel and intercepting routes
 20: - Middleware rename in v16 (middleware → proxy)
 21: 
 22: ## RSC Boundaries
 23: 
 24: Detect invalid React Server Component patterns.
 25: 
 26: See [rsc-boundaries.md](./rsc-boundaries.md) for:
 27: - Async client component detection (invalid)
 28: - Non-serializable props detection
 29: - Server Action exceptions
 30: 
 31: ## Async Patterns
 32: 
 33: Next.js 15+ async API changes.
 34: 
 35: See [async-patterns.md](./async-patterns.md) for:
 36: - Async `params` and `searchParams`
 37: - Async `cookies()` and `headers()`
 38: - Migration codemod
 39: 
 40: ## Runtime Selection
 41: 
 42: See [runtime-selection.md](./runtime-selection.md) for:
 43: - Default to Node.js runtime
 44: - When Edge runtime is appropriate
 45: 
 46: ## Directives
 47: 
 48: See [directives.md](./directives.md) for:
 49: - `'use client'`, `'use server'` (React)
 50: - `'use cache'` (Next.js)
 51: 
 52: ## Functions
 53: 
 54: See [functions.md](./functions.md) for:
 55: - Navigation hooks: `useRouter`, `usePathname`, `useSearchParams`, `useParams`
 56: - Server functions: `cookies`, `headers`, `draftMode`, `after`
 57: - Generate functions: `generateStaticParams`, `generateMetadata`
 58: 
 59: ## Error Handling
 60: 
 61: See [error-handling.md](./error-handling.md) for:
 62: - `error.tsx`, `global-error.tsx`, `not-found.tsx`
 63: - `redirect`, `permanentRedirect`, `notFound`
 64: - `forbidden`, `unauthorized` (auth errors)
 65: - `unstable_rethrow` for catch blocks
 66: 
 67: ## Data Patterns
 68: 
 69: See [data-patterns.md](./data-patterns.md) for:
 70: - Server Components vs Server Actions vs Route Handlers
 71: - Avoiding data waterfalls (`Promise.all`, Suspense, preload)
 72: - Client component data fetching
 73: 
 74: ## Route Handlers
 75: 
 76: See [route-handlers.md](./route-handlers.md) for:
 77: - `route.ts` basics
 78: - GET handler conflicts with `page.tsx`
 79: - Environment behavior (no React DOM)
 80: - When to use vs Server Actions
 81: 
 82: ## Metadata & OG Images
 83: 
 84: See [metadata.md](./metadata.md) for:
 85: - Static and dynamic metadata
 86: - `generateMetadata` function
 87: - OG image generation with `next/og`
 88: - File-based metadata conventions
 89: 
 90: ## Image Optimization
 91: 
 92: See [image.md](./image.md) for:
 93: - Always use `next/image` over `<img>`
 94: - Remote images configuration
 95: - Responsive `sizes` attribute
 96: - Blur placeholders
 97: - Priority loading for LCP
 98: 
 99: ## Font Optimization
100: 
101: See [font.md](./font.md) for:
102: - `next/font` setup
103: - Google Fonts, local fonts
104: - Tailwind CSS integration
105: - Preloading subsets
106: 
107: ## Bundling
108: 
109: See [bundling.md](./bundling.md) for:
110: - Server-incompatible packages
111: - CSS imports (not link tags)
112: - Polyfills (already included)
113: - ESM/CommonJS issues
114: - Bundle analysis
115: 
116: ## Scripts
117: 
118: See [scripts.md](./scripts.md) for:
119: - `next/script` vs native script tags
120: - Inline scripts need `id`
121: - Loading strategies
122: - Google Analytics with `@next/third-parties`
123: 
124: ## Hydration Errors
125: 
126: See [hydration-error.md](./hydration-error.md) for:
127: - Common causes (browser APIs, dates, invalid HTML)
128: - Debugging with error overlay
129: - Fixes for each cause
130: 
131: ## Suspense Boundaries
132: 
133: See [suspense-boundaries.md](./suspense-boundaries.md) for:
134: - CSR bailout with `useSearchParams` and `usePathname`
135: - Which hooks require Suspense boundaries
136: 
137: ## Parallel & Intercepting Routes
138: 
139: See [parallel-routes.md](./parallel-routes.md) for:
140: - Modal patterns with `@slot` and `(.)` interceptors
141: - `default.tsx` for fallbacks
142: - Closing modals correctly with `router.back()`
143: 
144: ## Self-Hosting
145: 
146: See [self-hosting.md](./self-hosting.md) for:
147: - `output: 'standalone'` for Docker
148: - Cache handlers for multi-instance ISR
149: - What works vs needs extra setup
150: 
151: ## Debug Tricks
152: 
153: See [debug-tricks.md](./debug-tricks.md) for:
154: - MCP endpoint for AI-assisted debugging
155: - Rebuild specific routes with `--debug-build-paths`
````

## File: nextjs/guides/nextjs-best-practices/hydration-error.md
````markdown
 1: # Hydration Errors
 2: 
 3: Diagnose and fix React hydration mismatch errors.
 4: 
 5: ## Error Signs
 6: 
 7: - "Hydration failed because the initial UI does not match"
 8: - "Text content does not match server-rendered HTML"
 9: 
10: ## Debugging
11: 
12: In development, click the hydration error to see the server/client diff.
13: 
14: ## Common Causes and Fixes
15: 
16: ### Browser-only APIs
17: 
18: ```tsx
19: // Bad: Causes mismatch - window doesn't exist on server
20: <div>{window.innerWidth}</div>
21: 
22: // Good: Use client component with mounted check
23: 'use client'
24: import { useState, useEffect } from 'react'
25: 
26: export function ClientOnly({ children }: { children: React.ReactNode }) {
27:   const [mounted, setMounted] = useState(false)
28:   useEffect(() => setMounted(true), [])
29:   return mounted ? children : null
30: }
31: ```
32: 
33: ### Date/Time Rendering
34: 
35: Server and client may be in different timezones:
36: 
37: ```tsx
38: // Bad: Causes mismatch
39: <span>{new Date().toLocaleString()}</span>
40: 
41: // Good: Render on client only
42: 'use client'
43: const [time, setTime] = useState<string>()
44: useEffect(() => setTime(new Date().toLocaleString()), [])
45: ```
46: 
47: ### Random Values or IDs
48: 
49: ```tsx
50: // Bad: Random values differ between server and client
51: <div id={Math.random().toString()}>
52: 
53: // Good: Use useId hook
54: import { useId } from 'react'
55: 
56: function Input() {
57:   const id = useId()
58:   return <input id={id} />
59: }
60: ```
61: 
62: ### Invalid HTML Nesting
63: 
64: ```tsx
65: // Bad: Invalid - div inside p
66: <p><div>Content</div></p>
67: 
68: // Bad: Invalid - p inside p
69: <p><p>Nested</p></p>
70: 
71: // Good: Valid nesting
72: <div><p>Content</p></div>
73: ```
74: 
75: ### Third-party Scripts
76: 
77: Scripts that modify DOM during hydration.
78: 
79: ```tsx
80: // Good: Use next/script with afterInteractive
81: import Script from 'next/script'
82: 
83: export default function Page() {
84:   return (
85:     <Script
86:       src="https://example.com/script.js"
87:       strategy="afterInteractive"
88:     />
89:   )
90: }
91: ```
````

## File: nextjs/guides/nextjs-best-practices/image.md
````markdown
  1: # Image Optimization
  2: 
  3: Use `next/image` for automatic image optimization.
  4: 
  5: ## Always Use next/image
  6: 
  7: ```tsx
  8: // Bad: Avoid native img
  9: <img src="/hero.png" alt="Hero" />
 10: 
 11: // Good: Use next/image
 12: import Image from 'next/image'
 13: <Image src="/hero.png" alt="Hero" width={800} height={400} />
 14: ```
 15: 
 16: ## Required Props
 17: 
 18: Images need explicit dimensions to prevent layout shift:
 19: 
 20: ```tsx
 21: // Local images - dimensions inferred automatically
 22: import heroImage from './hero.png'
 23: <Image src={heroImage} alt="Hero" />
 24: 
 25: // Remote images - must specify width/height
 26: <Image src="https://example.com/image.jpg" alt="Hero" width={800} height={400} />
 27: 
 28: // Or use fill for parent-relative sizing
 29: <div style={{ position: 'relative', width: '100%', height: 400 }}>
 30:   <Image src="/hero.png" alt="Hero" fill style={{ objectFit: 'cover' }} />
 31: </div>
 32: ```
 33: 
 34: ## Remote Images Configuration
 35: 
 36: Remote domains must be configured in `next.config.js`:
 37: 
 38: ```js
 39: // next.config.js
 40: module.exports = {
 41:   images: {
 42:     remotePatterns: [
 43:       {
 44:         protocol: 'https',
 45:         hostname: 'example.com',
 46:         pathname: '/images/**',
 47:       },
 48:       {
 49:         protocol: 'https',
 50:         hostname: '*.cdn.com', // Wildcard subdomain
 51:       },
 52:     ],
 53:   },
 54: }
 55: ```
 56: 
 57: ## Responsive Images
 58: 
 59: Use `sizes` to tell the browser which size to download:
 60: 
 61: ```tsx
 62: // Full-width hero
 63: <Image
 64:   src="/hero.png"
 65:   alt="Hero"
 66:   fill
 67:   sizes="100vw"
 68: />
 69: 
 70: // Responsive grid (3 columns on desktop, 1 on mobile)
 71: <Image
 72:   src="/card.png"
 73:   alt="Card"
 74:   fill
 75:   sizes="(max-width: 768px) 100vw, 33vw"
 76: />
 77: 
 78: // Fixed sidebar image
 79: <Image
 80:   src="/avatar.png"
 81:   alt="Avatar"
 82:   width={200}
 83:   height={200}
 84:   sizes="200px"
 85: />
 86: ```
 87: 
 88: ## Blur Placeholder
 89: 
 90: Prevent layout shift with placeholders:
 91: 
 92: ```tsx
 93: // Local images - automatic blur hash
 94: import heroImage from './hero.png'
 95: <Image src={heroImage} alt="Hero" placeholder="blur" />
 96: 
 97: // Remote images - provide blurDataURL
 98: <Image
 99:   src="https://example.com/image.jpg"
100:   alt="Hero"
101:   width={800}
102:   height={400}
103:   placeholder="blur"
104:   blurDataURL="data:image/jpeg;base64,/9j/4AAQSkZJRg..."
105: />
106: 
107: // Or use color placeholder
108: <Image
109:   src="https://example.com/image.jpg"
110:   alt="Hero"
111:   width={800}
112:   height={400}
113:   placeholder="empty"
114:   style={{ backgroundColor: '#e0e0e0' }}
115: />
116: ```
117: 
118: ## Priority Loading
119: 
120: Use `priority` for above-the-fold images (LCP):
121: 
122: ```tsx
123: // Hero image - loads immediately
124: <Image src="/hero.png" alt="Hero" fill priority />
125: 
126: // Below-fold images - lazy loaded by default (no priority needed)
127: <Image src="/card.png" alt="Card" width={400} height={300} />
128: ```
129: 
130: ## Common Mistakes
131: 
132: ```tsx
133: // Bad: Missing sizes with fill - downloads largest image
134: <Image src="/hero.png" alt="Hero" fill />
135: 
136: // Good: Add sizes for proper responsive behavior
137: <Image src="/hero.png" alt="Hero" fill sizes="100vw" />
138: 
139: // Bad: Using width/height for aspect ratio only
140: <Image src="/hero.png" alt="Hero" width={16} height={9} />
141: 
142: // Good: Use actual display dimensions or fill with sizes
143: <Image src="/hero.png" alt="Hero" fill sizes="100vw" style={{ objectFit: 'cover' }} />
144: 
145: // Bad: Remote image without config
146: <Image src="https://untrusted.com/image.jpg" alt="Image" width={400} height={300} />
147: // Error: Invalid src prop, hostname not configured
148: 
149: // Good: Add hostname to next.config.js remotePatterns
150: ```
151: 
152: ## Static Export
153: 
154: When using `output: 'export'`, use `unoptimized` or custom loader:
155: 
156: ```tsx
157: // Option 1: Disable optimization
158: <Image src="/hero.png" alt="Hero" width={800} height={400} unoptimized />
159: 
160: // Option 2: Global config
161: // next.config.js
162: module.exports = {
163:   output: 'export',
164:   images: { unoptimized: true },
165: }
166: 
167: // Option 3: Custom loader (Cloudinary, Imgix, etc.)
168: const cloudinaryLoader = ({ src, width, quality }) => {
169:   return `https://res.cloudinary.com/demo/image/upload/w_${width},q_${quality || 75}/${src}`
170: }
171: 
172: <Image loader={cloudinaryLoader} src="sample.jpg" alt="Sample" width={800} height={400} />
173: ```
````

## File: nextjs/guides/nextjs-best-practices/metadata.md
````markdown
  1: # Metadata
  2: 
  3: Add SEO metadata to Next.js pages using the Metadata API.
  4: 
  5: ## Important: Server Components Only
  6: 
  7: The `metadata` object and `generateMetadata` function are **only supported in Server Components**. They cannot be used in Client Components.
  8: 
  9: If the target page has `'use client'`:
 10: 1. Remove `'use client'` if possible, move client logic to child components
 11: 2. Or extract metadata to a parent Server Component layout
 12: 3. Or split the file: Server Component with metadata imports Client Components
 13: 
 14: ## Static Metadata
 15: 
 16: ```tsx
 17: import type { Metadata } from 'next'
 18: 
 19: export const metadata: Metadata = {
 20:   title: 'Page Title',
 21:   description: 'Page description for search engines',
 22: }
 23: ```
 24: 
 25: ## Dynamic Metadata
 26: 
 27: ```tsx
 28: import type { Metadata } from 'next'
 29: 
 30: type Props = { params: Promise<{ slug: string }> }
 31: 
 32: export async function generateMetadata({ params }: Props): Promise<Metadata> {
 33:   const { slug } = await params
 34:   const post = await getPost(slug)
 35:   return { title: post.title, description: post.description }
 36: }
 37: ```
 38: 
 39: ## Avoid Duplicate Fetches
 40: 
 41: Use React `cache()` when the same data is needed for both metadata and page:
 42: 
 43: ```tsx
 44: import { cache } from 'react'
 45: 
 46: export const getPost = cache(async (slug: string) => {
 47:   return await db.posts.findFirst({ where: { slug } })
 48: })
 49: ```
 50: 
 51: ## Viewport
 52: 
 53: Separate from metadata for streaming support:
 54: 
 55: ```tsx
 56: import type { Viewport } from 'next'
 57: 
 58: export const viewport: Viewport = {
 59:   width: 'device-width',
 60:   initialScale: 1,
 61:   themeColor: '#000000',
 62: }
 63: 
 64: // Or dynamic
 65: export function generateViewport({ params }): Viewport {
 66:   return { themeColor: getThemeColor(params) }
 67: }
 68: ```
 69: 
 70: ## Title Templates
 71: 
 72: In root layout for consistent naming:
 73: 
 74: ```tsx
 75: export const metadata: Metadata = {
 76:   title: { default: 'Site Name', template: '%s | Site Name' },
 77: }
 78: ```
 79: 
 80: ## Metadata File Conventions
 81: 
 82: Reference: https://nextjs.org/docs/app/getting-started/project-structure#metadata-file-conventions
 83: 
 84: Place these files in `app/` directory (or route segments):
 85: 
 86: | File | Purpose |
 87: |------|---------|
 88: | `favicon.ico` | Favicon |
 89: | `icon.png` / `icon.svg` | App icon |
 90: | `apple-icon.png` | Apple app icon |
 91: | `opengraph-image.png` | OG image |
 92: | `twitter-image.png` | Twitter card image |
 93: | `sitemap.ts` / `sitemap.xml` | Sitemap (use `generateSitemaps` for multiple) |
 94: | `robots.ts` / `robots.txt` | Robots directives |
 95: | `manifest.ts` / `manifest.json` | Web app manifest |
 96: 
 97: ## SEO Best Practice: Static Files Are Often Enough
 98: 
 99: For most sites, **static metadata files provide excellent SEO coverage**:
100: 
101: ```
102: app/
103: ├── favicon.ico
104: ├── opengraph-image.png     # Works for both OG and Twitter
105: ├── sitemap.ts
106: ├── robots.ts
107: └── layout.tsx              # With title/description metadata
108: ```
109: 
110: **Tips:**
111: - A single `opengraph-image.png` covers both Open Graph and Twitter (Twitter falls back to OG)
112: - Static `title` and `description` in layout metadata is sufficient for most pages
113: - Only use dynamic `generateMetadata` when content varies per page
114: 
115: ---
116: 
117: # OG Image Generation
118: 
119: Generate dynamic Open Graph images using `next/og`.
120: 
121: ## Important Rules
122: 
123: 1. **Use `next/og`** - not `@vercel/og` (it's built into Next.js)
124: 2. **No searchParams** - OG images can't access search params, use route params instead
125: 3. **Avoid Edge runtime** - Use default Node.js runtime
126: 
127: ```tsx
128: // Good
129: import { ImageResponse } from 'next/og'
130: 
131: // Bad
132: // import { ImageResponse } from '@vercel/og'
133: // export const runtime = 'edge'
134: ```
135: 
136: ## Basic OG Image
137: 
138: ```tsx
139: // app/opengraph-image.tsx
140: import { ImageResponse } from 'next/og'
141: 
142: export const alt = 'Site Name'
143: export const size = { width: 1200, height: 630 }
144: export const contentType = 'image/png'
145: 
146: export default function Image() {
147:   return new ImageResponse(
148:     (
149:       <div
150:         style={{
151:           fontSize: 128,
152:           background: 'white',
153:           width: '100%',
154:           height: '100%',
155:           display: 'flex',
156:           alignItems: 'center',
157:           justifyContent: 'center',
158:         }}
159:       >
160:         Hello World
161:       </div>
162:     ),
163:     { ...size }
164:   )
165: }
166: ```
167: 
168: ## Dynamic OG Image
169: 
170: ```tsx
171: // app/blog/[slug]/opengraph-image.tsx
172: import { ImageResponse } from 'next/og'
173: 
174: export const alt = 'Blog Post'
175: export const size = { width: 1200, height: 630 }
176: export const contentType = 'image/png'
177: 
178: type Props = { params: Promise<{ slug: string }> }
179: 
180: export default async function Image({ params }: Props) {
181:   const { slug } = await params
182:   const post = await getPost(slug)
183: 
184:   return new ImageResponse(
185:     (
186:       <div
187:         style={{
188:           fontSize: 48,
189:           background: 'linear-gradient(to bottom, #1a1a1a, #333)',
190:           color: 'white',
191:           width: '100%',
192:           height: '100%',
193:           display: 'flex',
194:           flexDirection: 'column',
195:           alignItems: 'center',
196:           justifyContent: 'center',
197:           padding: 48,
198:         }}
199:       >
200:         <div style={{ fontSize: 64, fontWeight: 'bold' }}>{post.title}</div>
201:         <div style={{ marginTop: 24, opacity: 0.8 }}>{post.description}</div>
202:       </div>
203:     ),
204:     { ...size }
205:   )
206: }
207: ```
208: 
209: ## Custom Fonts
210: 
211: ```tsx
212: import { ImageResponse } from 'next/og'
213: import { join } from 'path'
214: import { readFile } from 'fs/promises'
215: 
216: export default async function Image() {
217:   const fontPath = join(process.cwd(), 'assets/fonts/Inter-Bold.ttf')
218:   const fontData = await readFile(fontPath)
219: 
220:   return new ImageResponse(
221:     (
222:       <div style={{ fontFamily: 'Inter', fontSize: 64 }}>
223:         Custom Font Text
224:       </div>
225:     ),
226:     {
227:       width: 1200,
228:       height: 630,
229:       fonts: [{ name: 'Inter', data: fontData, style: 'normal' }],
230:     }
231:   )
232: }
233: ```
234: 
235: ## File Naming
236: 
237: - `opengraph-image.tsx` - Open Graph (Facebook, LinkedIn)
238: - `twitter-image.tsx` - Twitter/X cards (optional, falls back to OG)
239: 
240: ## Styling Notes
241: 
242: ImageResponse uses Flexbox layout:
243: - Use `display: 'flex'`
244: - No CSS Grid support
245: - Styles must be inline objects
246: 
247: ## Multiple OG Images
248: 
249: Use `generateImageMetadata` for multiple images per route:
250: 
251: ```tsx
252: // app/blog/[slug]/opengraph-image.tsx
253: import { ImageResponse } from 'next/og'
254: 
255: export async function generateImageMetadata({ params }) {
256:   const images = await getPostImages(params.slug)
257:   return images.map((img, idx) => ({
258:     id: idx,
259:     alt: img.alt,
260:     size: { width: 1200, height: 630 },
261:     contentType: 'image/png',
262:   }))
263: }
264: 
265: export default async function Image({ params, id }) {
266:   const images = await getPostImages(params.slug)
267:   const image = images[id]
268:   return new ImageResponse(/* ... */)
269: }
270: ```
271: 
272: ## Multiple Sitemaps
273: 
274: Use `generateSitemaps` for large sites:
275: 
276: ```tsx
277: // app/sitemap.ts
278: import type { MetadataRoute } from 'next'
279: 
280: export async function generateSitemaps() {
281:   // Return array of sitemap IDs
282:   return [{ id: 0 }, { id: 1 }, { id: 2 }]
283: }
284: 
285: export default async function sitemap({
286:   id,
287: }: {
288:   id: number
289: }): Promise<MetadataRoute.Sitemap> {
290:   const start = id * 50000
291:   const end = start + 50000
292:   const products = await getProducts(start, end)
293: 
294:   return products.map((product) => ({
295:     url: `https://example.com/product/${product.id}`,
296:     lastModified: product.updatedAt,
297:   }))
298: }
299: ```
300: 
301: Generates `/sitemap/0.xml`, `/sitemap/1.xml`, etc.
````

## File: nextjs/guides/nextjs-best-practices/parallel-routes.md
````markdown
  1: # Parallel & Intercepting Routes
  2: 
  3: Parallel routes render multiple pages in the same layout. Intercepting routes show a different UI when navigating from within your app vs direct URL access. Together they enable modal patterns.
  4: 
  5: ## File Structure
  6: 
  7: ```
  8: app/
  9: ├── @modal/                    # Parallel route slot
 10: │   ├── default.tsx            # Required! Returns null
 11: │   ├── (.)photos/             # Intercepts /photos/*
 12: │   │   └── [id]/
 13: │   │       └── page.tsx       # Modal content
 14: │   └── [...]catchall/         # Optional: catch unmatched
 15: │       └── page.tsx
 16: ├── photos/
 17: │   └── [id]/
 18: │       └── page.tsx           # Full page (direct access)
 19: ├── layout.tsx                 # Renders both children and @modal
 20: └── page.tsx
 21: ```
 22: 
 23: ## Step 1: Root Layout with Slot
 24: 
 25: ```tsx
 26: // app/layout.tsx
 27: export default function RootLayout({
 28:   children,
 29:   modal,
 30: }: {
 31:   children: React.ReactNode;
 32:   modal: React.ReactNode;
 33: }) {
 34:   return (
 35:     <html>
 36:       <body>
 37:         {children}
 38:         {modal}
 39:       </body>
 40:     </html>
 41:   );
 42: }
 43: ```
 44: 
 45: ## Step 2: Default File (Critical!)
 46: 
 47: **Every parallel route slot MUST have a `default.tsx`** to prevent 404s on hard navigation.
 48: 
 49: ```tsx
 50: // app/@modal/default.tsx
 51: export default function Default() {
 52:   return null;
 53: }
 54: ```
 55: 
 56: Without this file, refreshing any page will 404 because Next.js can't determine what to render in the `@modal` slot.
 57: 
 58: ## Step 3: Intercepting Route (Modal)
 59: 
 60: The `(.)` prefix intercepts routes at the same level.
 61: 
 62: ```tsx
 63: // app/@modal/(.)photos/[id]/page.tsx
 64: import { Modal } from '@/components/modal';
 65: 
 66: export default async function PhotoModal({
 67:   params
 68: }: {
 69:   params: Promise<{ id: string }>
 70: }) {
 71:   const { id } = await params;
 72:   const photo = await getPhoto(id);
 73: 
 74:   return (
 75:     <Modal>
 76:       <img src={photo.url} alt={photo.title} />
 77:     </Modal>
 78:   );
 79: }
 80: ```
 81: 
 82: ## Step 4: Full Page (Direct Access)
 83: 
 84: ```tsx
 85: // app/photos/[id]/page.tsx
 86: export default async function PhotoPage({
 87:   params
 88: }: {
 89:   params: Promise<{ id: string }>
 90: }) {
 91:   const { id } = await params;
 92:   const photo = await getPhoto(id);
 93: 
 94:   return (
 95:     <div className="full-page">
 96:       <img src={photo.url} alt={photo.title} />
 97:       <h1>{photo.title}</h1>
 98:     </div>
 99:   );
100: }
101: ```
102: 
103: ## Step 5: Modal Component with Correct Closing
104: 
105: **Critical: Use `router.back()` to close modals, NOT `router.push()` or `<Link>`.**
106: 
107: ```tsx
108: // components/modal.tsx
109: 'use client';
110: 
111: import { useRouter } from 'next/navigation';
112: import { useCallback, useEffect, useRef } from 'react';
113: 
114: export function Modal({ children }: { children: React.ReactNode }) {
115:   const router = useRouter();
116:   const overlayRef = useRef<HTMLDivElement>(null);
117: 
118:   // Close on escape key
119:   useEffect(() => {
120:     function onKeyDown(e: KeyboardEvent) {
121:       if (e.key === 'Escape') {
122:         router.back(); // Correct
123:       }
124:     }
125:     document.addEventListener('keydown', onKeyDown);
126:     return () => document.removeEventListener('keydown', onKeyDown);
127:   }, [router]);
128: 
129:   // Close on overlay click
130:   const handleOverlayClick = useCallback((e: React.MouseEvent) => {
131:     if (e.target === overlayRef.current) {
132:       router.back(); // Correct
133:     }
134:   }, [router]);
135: 
136:   return (
137:     <div
138:       ref={overlayRef}
139:       onClick={handleOverlayClick}
140:       className="fixed inset-0 bg-black/50 flex items-center justify-center z-50"
141:     >
142:       <div className="bg-white rounded-lg p-6 max-w-2xl w-full mx-4">
143:         <button
144:           onClick={() => router.back()} // Correct!
145:           className="absolute top-4 right-4"
146:         >
147:           Close
148:         </button>
149:         {children}
150:       </div>
151:     </div>
152:   );
153: }
154: ```
155: 
156: ### Why NOT `router.push('/')` or `<Link href="/">`?
157: 
158: Using `push` or `Link` to "close" a modal:
159: 1. Adds a new history entry (back button shows modal again)
160: 2. Doesn't properly clear the intercepted route
161: 3. Can cause the modal to flash or persist unexpectedly
162: 
163: `router.back()` correctly:
164: 1. Removes the intercepted route from history
165: 2. Returns to the previous page
166: 3. Properly unmounts the modal
167: 
168: ## Route Matcher Reference
169: 
170: Matchers match **route segments**, not filesystem paths:
171: 
172: | Matcher | Matches | Example |
173: |---------|---------|---------|
174: | `(.)` | Same level | `@modal/(.)photos` intercepts `/photos` |
175: | `(..)` | One level up | `@modal/(..)settings` from `/dashboard/@modal` intercepts `/settings` |
176: | `(..)(..)` | Two levels up | Rarely used |
177: | `(...)` | From root | `@modal/(...)photos` intercepts `/photos` from anywhere |
178: 
179: **Common mistake**: Thinking `(..)` means "parent folder" - it means "parent route segment".
180: 
181: ## Handling Hard Navigation
182: 
183: When users directly visit `/photos/123` (bookmark, refresh, shared link):
184: - The intercepting route is bypassed
185: - The full `photos/[id]/page.tsx` renders
186: - Modal doesn't appear (expected behavior)
187: 
188: If you want the modal to appear on direct access too, you need additional logic:
189: 
190: ```tsx
191: // app/photos/[id]/page.tsx
192: import { Modal } from '@/components/modal';
193: 
194: export default async function PhotoPage({ params }) {
195:   const { id } = await params;
196:   const photo = await getPhoto(id);
197: 
198:   // Option: Render as modal on direct access too
199:   return (
200:     <Modal>
201:       <img src={photo.url} alt={photo.title} />
202:     </Modal>
203:   );
204: }
205: ```
206: 
207: ## Common Gotchas
208: 
209: ### 1. Missing `default.tsx` → 404 on Refresh
210: 
211: Every `@slot` folder needs a `default.tsx` that returns `null` (or appropriate content).
212: 
213: ### 2. Modal Persists After Navigation
214: 
215: You're using `router.push()` instead of `router.back()`.
216: 
217: ### 3. Nested Parallel Routes Need Defaults Too
218: 
219: If you have `@modal` inside a route group, each level needs its own `default.tsx`:
220: 
221: ```
222: app/
223: ├── (marketing)/
224: │   ├── @modal/
225: │   │   └── default.tsx     # Needed!
226: │   └── layout.tsx
227: └── layout.tsx
228: ```
229: 
230: ### 4. Intercepted Route Shows Wrong Content
231: 
232: Check your matcher:
233: - `(.)photos` intercepts `/photos` from the same route level
234: - If your `@modal` is in `app/dashboard/@modal`, use `(.)photos` to intercept `/dashboard/photos`, not `/photos`
235: 
236: ### 5. TypeScript Errors with `params`
237: 
238: In Next.js 15+, `params` is a Promise:
239: 
240: ```tsx
241: // Correct
242: export default async function Page({ params }: { params: Promise<{ id: string }> }) {
243:   const { id } = await params;
244: }
245: ```
246: 
247: ## Complete Example: Photo Gallery Modal
248: 
249: ```
250: app/
251: ├── @modal/
252: │   ├── default.tsx
253: │   └── (.)photos/
254: │       └── [id]/
255: │           └── page.tsx
256: ├── photos/
257: │   ├── page.tsx           # Gallery grid
258: │   └── [id]/
259: │       └── page.tsx       # Full photo page
260: ├── layout.tsx
261: └── page.tsx
262: ```
263: 
264: Links in the gallery:
265: 
266: ```tsx
267: // app/photos/page.tsx
268: import Link from 'next/link';
269: 
270: export default async function Gallery() {
271:   const photos = await getPhotos();
272: 
273:   return (
274:     <div className="grid grid-cols-3 gap-4">
275:       {photos.map(photo => (
276:         <Link key={photo.id} href={`/photos/${photo.id}`}>
277:           <img src={photo.thumbnail} alt={photo.title} />
278:         </Link>
279:       ))}
280:     </div>
281:   );
282: }
283: ```
284: 
285: Clicking a photo → Modal opens (intercepted)
286: Direct URL → Full page renders
287: Refresh while modal open → Full page renders
````

## File: nextjs/guides/nextjs-best-practices/route-handlers.md
````markdown
  1: # Route Handlers
  2: 
  3: Create API endpoints with `route.ts` files.
  4: 
  5: ## Basic Usage
  6: 
  7: ```tsx
  8: // app/api/users/route.ts
  9: export async function GET() {
 10:   const users = await getUsers()
 11:   return Response.json(users)
 12: }
 13: 
 14: export async function POST(request: Request) {
 15:   const body = await request.json()
 16:   const user = await createUser(body)
 17:   return Response.json(user, { status: 201 })
 18: }
 19: ```
 20: 
 21: ## Supported Methods
 22: 
 23: `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD`, `OPTIONS`
 24: 
 25: ## GET Handler Conflicts with page.tsx
 26: 
 27: **A `route.ts` and `page.tsx` cannot coexist in the same folder.**
 28: 
 29: ```
 30: app/
 31: ├── api/
 32: │   └── users/
 33: │       └── route.ts    # /api/users
 34: └── users/
 35:     ├── page.tsx        # /users (page)
 36:     └── route.ts        # Warning: Conflicts with page.tsx!
 37: ```
 38: 
 39: If you need both a page and an API at the same path, use different paths:
 40: 
 41: ```
 42: app/
 43: ├── users/
 44: │   └── page.tsx        # /users (page)
 45: └── api/
 46:     └── users/
 47:         └── route.ts    # /api/users (API)
 48: ```
 49: 
 50: ## Environment Behavior
 51: 
 52: Route handlers run in a **Server Component-like environment**:
 53: 
 54: - Yes: Can use `async/await`
 55: - Yes: Can access `cookies()`, `headers()`
 56: - Yes: Can use Node.js APIs
 57: - No: Cannot use React hooks
 58: - No: Cannot use React DOM APIs
 59: - No: Cannot use browser APIs
 60: 
 61: ```tsx
 62: // Bad: This won't work - no React DOM in route handlers
 63: import { renderToString } from 'react-dom/server'
 64: 
 65: export async function GET() {
 66:   const html = renderToString(<Component />)  // Error!
 67:   return new Response(html)
 68: }
 69: ```
 70: 
 71: ## Dynamic Route Handlers
 72: 
 73: ```tsx
 74: // app/api/users/[id]/route.ts
 75: export async function GET(
 76:   request: Request,
 77:   { params }: { params: Promise<{ id: string }> }
 78: ) {
 79:   const { id } = await params
 80:   const user = await getUser(id)
 81: 
 82:   if (!user) {
 83:     return Response.json({ error: 'Not found' }, { status: 404 })
 84:   }
 85: 
 86:   return Response.json(user)
 87: }
 88: ```
 89: 
 90: ## Request Helpers
 91: 
 92: ```tsx
 93: export async function GET(request: Request) {
 94:   // URL and search params
 95:   const { searchParams } = new URL(request.url)
 96:   const query = searchParams.get('q')
 97: 
 98:   // Headers
 99:   const authHeader = request.headers.get('authorization')
100: 
101:   // Cookies (Next.js helper)
102:   const cookieStore = await cookies()
103:   const token = cookieStore.get('token')
104: 
105:   return Response.json({ query, token })
106: }
107: ```
108: 
109: ## Response Helpers
110: 
111: ```tsx
112: // JSON response
113: return Response.json({ data })
114: 
115: // With status
116: return Response.json({ error: 'Not found' }, { status: 404 })
117: 
118: // With headers
119: return Response.json(data, {
120:   headers: {
121:     'Cache-Control': 'max-age=3600',
122:   },
123: })
124: 
125: // Redirect
126: return Response.redirect(new URL('/login', request.url))
127: 
128: // Stream
129: return new Response(stream, {
130:   headers: { 'Content-Type': 'text/event-stream' },
131: })
132: ```
133: 
134: ## When to Use Route Handlers vs Server Actions
135: 
136: | Use Case | Route Handlers | Server Actions |
137: |----------|----------------|----------------|
138: | Form submissions | No | Yes |
139: | Data mutations from UI | No | Yes |
140: | Third-party webhooks | Yes | No |
141: | External API consumption | Yes | No |
142: | Public REST API | Yes | No |
143: | File uploads | Both work | Both work |
144: 
145: **Prefer Server Actions** for mutations triggered from your UI.
146: **Use Route Handlers** for external integrations and public APIs.
````

## File: nextjs/guides/nextjs-best-practices/rsc-boundaries.md
````markdown
  1: # RSC Boundaries
  2: 
  3: Detect and prevent invalid patterns when crossing Server/Client component boundaries.
  4: 
  5: ## Detection Rules
  6: 
  7: ### 1. Async Client Components Are Invalid
  8: 
  9: Client components **cannot** be async functions. Only Server Components can be async.
 10: 
 11: **Detect:** File has `'use client'` AND component is `async function` or returns `Promise`
 12: 
 13: ```tsx
 14: // Bad: async client component
 15: 'use client'
 16: export default async function UserProfile() {
 17:   const user = await getUser() // Cannot await in client component
 18:   return <div>{user.name}</div>
 19: }
 20: 
 21: // Good: Remove async, fetch data in parent server component
 22: // page.tsx (server component - no 'use client')
 23: export default async function Page() {
 24:   const user = await getUser()
 25:   return <UserProfile user={user} />
 26: }
 27: 
 28: // UserProfile.tsx (client component)
 29: 'use client'
 30: export function UserProfile({ user }: { user: User }) {
 31:   return <div>{user.name}</div>
 32: }
 33: ```
 34: 
 35: ```tsx
 36: // Bad: async arrow function client component
 37: 'use client'
 38: const Dashboard = async () => {
 39:   const data = await fetchDashboard()
 40:   return <div>{data}</div>
 41: }
 42: 
 43: // Good: Fetch in server component, pass data down
 44: ```
 45: 
 46: ### 2. Non-Serializable Props to Client Components
 47: 
 48: Props passed from Server → Client must be JSON-serializable.
 49: 
 50: **Detect:** Server component passes these to a client component:
 51: - Functions (except Server Actions with `'use server'`)
 52: - `Date` objects
 53: - `Map`, `Set`, `WeakMap`, `WeakSet`
 54: - Class instances
 55: - `Symbol` (unless globally registered)
 56: - Circular references
 57: 
 58: ```tsx
 59: // Bad: Function prop
 60: // page.tsx (server)
 61: export default function Page() {
 62:   const handleClick = () => console.log('clicked')
 63:   return <ClientButton onClick={handleClick} />
 64: }
 65: 
 66: // Good: Define function inside client component
 67: // ClientButton.tsx
 68: 'use client'
 69: export function ClientButton() {
 70:   const handleClick = () => console.log('clicked')
 71:   return <button onClick={handleClick}>Click</button>
 72: }
 73: ```
 74: 
 75: ```tsx
 76: // Bad: Date object (silently becomes string, then crashes)
 77: // page.tsx (server)
 78: export default async function Page() {
 79:   const post = await getPost()
 80:   return <PostCard createdAt={post.createdAt} /> // Date object
 81: }
 82: 
 83: // PostCard.tsx (client) - will crash on .getFullYear()
 84: 'use client'
 85: export function PostCard({ createdAt }: { createdAt: Date }) {
 86:   return <span>{createdAt.getFullYear()}</span> // Runtime error!
 87: }
 88: 
 89: // Good: Serialize to string on server
 90: // page.tsx (server)
 91: export default async function Page() {
 92:   const post = await getPost()
 93:   return <PostCard createdAt={post.createdAt.toISOString()} />
 94: }
 95: 
 96: // PostCard.tsx (client)
 97: 'use client'
 98: export function PostCard({ createdAt }: { createdAt: string }) {
 99:   const date = new Date(createdAt)
100:   return <span>{date.getFullYear()}</span>
101: }
102: ```
103: 
104: ```tsx
105: // Bad: Class instance
106: const user = new UserModel(data)
107: <ClientProfile user={user} /> // Methods will be stripped
108: 
109: // Good: Pass plain object
110: const user = await getUser()
111: <ClientProfile user={{ id: user.id, name: user.name }} />
112: ```
113: 
114: ```tsx
115: // Bad: Map/Set
116: <ClientComponent items={new Map([['a', 1]])} />
117: 
118: // Good: Convert to array/object
119: <ClientComponent items={Object.fromEntries(map)} />
120: <ClientComponent items={Array.from(set)} />
121: ```
122: 
123: ### 3. Server Actions Are the Exception
124: 
125: Functions marked with `'use server'` CAN be passed to client components.
126: 
127: ```tsx
128: // Valid: Server Action can be passed
129: // actions.ts
130: 'use server'
131: export async function submitForm(formData: FormData) {
132:   // server-side logic
133: }
134: 
135: // page.tsx (server)
136: import { submitForm } from './actions'
137: export default function Page() {
138:   return <ClientForm onSubmit={submitForm} /> // OK!
139: }
140: 
141: // ClientForm.tsx (client)
142: 'use client'
143: export function ClientForm({ onSubmit }: { onSubmit: (data: FormData) => Promise<void> }) {
144:   return <form action={onSubmit}>...</form>
145: }
146: ```
147: 
148: ## Quick Reference
149: 
150: | Pattern | Valid? | Fix |
151: |---------|--------|-----|
152: | `'use client'` + `async function` | No | Fetch in server parent, pass data |
153: | Pass `() => {}` to client | No | Define in client or use server action |
154: | Pass `new Date()` to client | No | Use `.toISOString()` |
155: | Pass `new Map()` to client | No | Convert to object/array |
156: | Pass class instance to client | No | Pass plain object |
157: | Pass server action to client | Yes | - |
158: | Pass `string/number/boolean` | Yes | - |
159: | Pass plain object/array | Yes | - |
````

## File: nextjs/guides/nextjs-best-practices/runtime-selection.md
````markdown
 1: # Runtime Selection
 2: 
 3: ## Use Node.js Runtime by Default
 4: 
 5: Use the default Node.js runtime for new routes and pages. Only use Edge runtime if the project already uses it or there's a specific requirement.
 6: 
 7: ```tsx
 8: // Good: Default - no runtime config needed (uses Node.js)
 9: export default function Page() { ... }
10: 
11: // Caution: Only if already used in project or specifically required
12: export const runtime = 'edge'
13: ```
14: 
15: ## When to Use Each
16: 
17: ### Node.js Runtime (Default)
18: 
19: - Full Node.js API support
20: - File system access (`fs`)
21: - Full `crypto` support
22: - Database connections
23: - Most npm packages work
24: 
25: ### Edge Runtime
26: 
27: - Only for specific edge-location latency requirements
28: - Limited API (no `fs`, limited `crypto`)
29: - Smaller cold start
30: - Geographic distribution needs
31: 
32: ## Detection
33: 
34: **Before adding `runtime = 'edge'`**, check:
35: 1. Does the project already use Edge runtime?
36: 2. Is there a specific latency requirement?
37: 3. Are all dependencies Edge-compatible?
38: 
39: If unsure, use Node.js runtime.
````

## File: nextjs/guides/nextjs-best-practices/scripts.md
````markdown
  1: # Scripts
  2: 
  3: Loading third-party scripts in Next.js.
  4: 
  5: ## Use next/script
  6: 
  7: Always use `next/script` instead of native `<script>` tags for better performance.
  8: 
  9: ```tsx
 10: // Bad: Native script tag
 11: <script src="https://example.com/script.js"></script>
 12: 
 13: // Good: Next.js Script component
 14: import Script from 'next/script'
 15: 
 16: <Script src="https://example.com/script.js" />
 17: ```
 18: 
 19: ## Inline Scripts Need ID
 20: 
 21: Inline scripts require an `id` attribute for Next.js to track them.
 22: 
 23: ```tsx
 24: // Bad: Missing id
 25: <Script dangerouslySetInnerHTML={{ __html: 'console.log("hi")' }} />
 26: 
 27: // Good: Has id
 28: <Script id="my-script" dangerouslySetInnerHTML={{ __html: 'console.log("hi")' }} />
 29: 
 30: // Good: Inline with id
 31: <Script id="show-banner">
 32:   {`document.getElementById('banner').classList.remove('hidden')`}
 33: </Script>
 34: ```
 35: 
 36: ## Don't Put Script in Head
 37: 
 38: `next/script` should not be placed inside `next/head`. It handles its own positioning.
 39: 
 40: ```tsx
 41: // Bad: Script inside Head
 42: import Head from 'next/head'
 43: import Script from 'next/script'
 44: 
 45: <Head>
 46:   <Script src="/analytics.js" />
 47: </Head>
 48: 
 49: // Good: Script outside Head
 50: <Head>
 51:   <title>Page</title>
 52: </Head>
 53: <Script src="/analytics.js" />
 54: ```
 55: 
 56: ## Loading Strategies
 57: 
 58: ```tsx
 59: // afterInteractive (default) - Load after page is interactive
 60: <Script src="/analytics.js" strategy="afterInteractive" />
 61: 
 62: // lazyOnload - Load during idle time
 63: <Script src="/widget.js" strategy="lazyOnload" />
 64: 
 65: // beforeInteractive - Load before page is interactive (use sparingly)
 66: // Only works in app/layout.tsx or pages/_document.js
 67: <Script src="/critical.js" strategy="beforeInteractive" />
 68: 
 69: // worker - Load in web worker (experimental)
 70: <Script src="/heavy.js" strategy="worker" />
 71: ```
 72: 
 73: ## Google Analytics
 74: 
 75: Use `@next/third-parties` instead of inline GA scripts.
 76: 
 77: ```tsx
 78: // Bad: Inline GA script
 79: <Script src="https://www.googletagmanager.com/gtag/js?id=G-XXXXX" />
 80: <Script id="ga-init">
 81:   {`window.dataLayer = window.dataLayer || [];
 82:     function gtag(){dataLayer.push(arguments);}
 83:     gtag('js', new Date());
 84:     gtag('config', 'G-XXXXX');`}
 85: </Script>
 86: 
 87: // Good: Next.js component
 88: import { GoogleAnalytics } from '@next/third-parties/google'
 89: 
 90: export default function Layout({ children }) {
 91:   return (
 92:     <html>
 93:       <body>{children}</body>
 94:       <GoogleAnalytics gaId="G-XXXXX" />
 95:     </html>
 96:   )
 97: }
 98: ```
 99: 
100: ## Google Tag Manager
101: 
102: ```tsx
103: import { GoogleTagManager } from '@next/third-parties/google'
104: 
105: export default function Layout({ children }) {
106:   return (
107:     <html>
108:       <GoogleTagManager gtmId="GTM-XXXXX" />
109:       <body>{children}</body>
110:     </html>
111:   )
112: }
113: ```
114: 
115: ## Other Third-Party Scripts
116: 
117: ```tsx
118: // YouTube embed
119: import { YouTubeEmbed } from '@next/third-parties/google'
120: 
121: <YouTubeEmbed videoid="dQw4w9WgXcQ" />
122: 
123: // Google Maps
124: import { GoogleMapsEmbed } from '@next/third-parties/google'
125: 
126: <GoogleMapsEmbed
127:   apiKey="YOUR_API_KEY"
128:   mode="place"
129:   q="Brooklyn+Bridge,New+York,NY"
130: />
131: ```
132: 
133: ## Quick Reference
134: 
135: | Pattern | Issue | Fix |
136: |---------|-------|-----|
137: | `<script src="...">` | No optimization | Use `next/script` |
138: | `<Script>` without id | Can't track inline scripts | Add `id` attribute |
139: | `<Script>` inside `<Head>` | Wrong placement | Move outside Head |
140: | Inline GA/GTM scripts | No optimization | Use `@next/third-parties` |
141: | `strategy="beforeInteractive"` outside layout | Won't work | Only use in root layout |
````

## File: nextjs/guides/nextjs-best-practices/self-hosting.md
````markdown
  1: # Self-Hosting Next.js
  2: 
  3: Deploy Next.js outside of Vercel with confidence.
  4: 
  5: ## Quick Start: Standalone Output
  6: 
  7: For Docker or any containerized deployment, use standalone output:
  8: 
  9: ```js
 10: // next.config.js
 11: module.exports = {
 12:   output: 'standalone',
 13: };
 14: ```
 15: 
 16: This creates a minimal `standalone` folder with only production dependencies:
 17: 
 18: ```
 19: .next/
 20: ├── standalone/
 21: │   ├── server.js          # Entry point
 22: │   ├── node_modules/      # Only production deps
 23: │   └── .next/             # Build output
 24: └── static/                # Must be copied separately
 25: ```
 26: 
 27: ## Docker Deployment
 28: 
 29: ### Dockerfile
 30: 
 31: ```dockerfile
 32: FROM node:20-alpine AS base
 33: 
 34: # Install dependencies
 35: FROM base AS deps
 36: WORKDIR /app
 37: COPY package.json package-lock.json* ./
 38: RUN npm ci
 39: 
 40: # Build
 41: FROM base AS builder
 42: WORKDIR /app
 43: COPY --from=deps /app/node_modules ./node_modules
 44: COPY . .
 45: RUN npm run build
 46: 
 47: # Production
 48: FROM base AS runner
 49: WORKDIR /app
 50: 
 51: ENV NODE_ENV=production
 52: 
 53: # Create non-root user
 54: RUN addgroup --system --gid 1001 nodejs
 55: RUN adduser --system --uid 1001 nextjs
 56: 
 57: # Copy standalone output
 58: COPY --from=builder /app/.next/standalone ./
 59: COPY --from=builder /app/.next/static ./.next/static
 60: COPY --from=builder /app/public ./public
 61: 
 62: USER nextjs
 63: 
 64: EXPOSE 3000
 65: ENV PORT=3000
 66: ENV HOSTNAME="0.0.0.0"
 67: 
 68: CMD ["node", "server.js"]
 69: ```
 70: 
 71: ### Docker Compose
 72: 
 73: ```yaml
 74: version: '3.8'
 75: 
 76: services:
 77:   web:
 78:     build: .
 79:     ports:
 80:       - "3000:3000"
 81:     environment:
 82:       - NODE_ENV=production
 83:     restart: unless-stopped
 84:     healthcheck:
 85:       test: ["CMD", "wget", "-q", "--spider", "http://localhost:3000/api/health"]
 86:       interval: 30s
 87:       timeout: 10s
 88:       retries: 3
 89: ```
 90: 
 91: ## PM2 Deployment
 92: 
 93: For traditional server deployments:
 94: 
 95: ```js
 96: // ecosystem.config.js
 97: module.exports = {
 98:   apps: [{
 99:     name: 'nextjs',
100:     script: '.next/standalone/server.js',
101:     instances: 'max',
102:     exec_mode: 'cluster',
103:     env: {
104:       NODE_ENV: 'production',
105:       PORT: 3000,
106:     },
107:   }],
108: };
109: ```
110: 
111: ```bash
112: npm run build
113: pm2 start ecosystem.config.js
114: ```
115: 
116: ## ISR and Cache Handlers
117: 
118: ### The Problem
119: 
120: ISR (Incremental Static Regeneration) uses filesystem caching by default. This **breaks with multiple instances**:
121: 
122: - Instance A regenerates page → saves to its local disk
123: - Instance B serves stale page → doesn't see Instance A's cache
124: - Load balancer sends users to random instances → inconsistent content
125: 
126: ### Solution: Custom Cache Handler
127: 
128: Next.js 14+ supports custom cache handlers for shared storage:
129: 
130: ```js
131: // next.config.js
132: module.exports = {
133:   cacheHandler: require.resolve('./cache-handler.js'),
134:   cacheMaxMemorySize: 0, // Disable in-memory cache
135: };
136: ```
137: 
138: #### Redis Cache Handler Example
139: 
140: ```js
141: // cache-handler.js
142: const Redis = require('ioredis');
143: 
144: const redis = new Redis(process.env.REDIS_URL);
145: const CACHE_PREFIX = 'nextjs:';
146: 
147: module.exports = class CacheHandler {
148:   constructor(options) {
149:     this.options = options;
150:   }
151: 
152:   async get(key) {
153:     const data = await redis.get(CACHE_PREFIX + key);
154:     if (!data) return null;
155: 
156:     const parsed = JSON.parse(data);
157:     return {
158:       value: parsed.value,
159:       lastModified: parsed.lastModified,
160:     };
161:   }
162: 
163:   async set(key, data, ctx) {
164:     const cacheData = {
165:       value: data,
166:       lastModified: Date.now(),
167:     };
168: 
169:     // Set TTL based on revalidate option
170:     if (ctx?.revalidate) {
171:       await redis.setex(
172:         CACHE_PREFIX + key,
173:         ctx.revalidate,
174:         JSON.stringify(cacheData)
175:       );
176:     } else {
177:       await redis.set(CACHE_PREFIX + key, JSON.stringify(cacheData));
178:     }
179:   }
180: 
181:   async revalidateTag(tags) {
182:     // Implement tag-based invalidation
183:     // This requires tracking which keys have which tags
184:   }
185: };
186: ```
187: 
188: #### S3 Cache Handler Example
189: 
190: ```js
191: // cache-handler.js
192: const { S3Client, GetObjectCommand, PutObjectCommand } = require('@aws-sdk/client-s3');
193: 
194: const s3 = new S3Client({ region: process.env.AWS_REGION });
195: const BUCKET = process.env.CACHE_BUCKET;
196: 
197: module.exports = class CacheHandler {
198:   async get(key) {
199:     try {
200:       const response = await s3.send(new GetObjectCommand({
201:         Bucket: BUCKET,
202:         Key: `cache/${key}`,
203:       }));
204:       const body = await response.Body.transformToString();
205:       return JSON.parse(body);
206:     } catch (err) {
207:       if (err.name === 'NoSuchKey') return null;
208:       throw err;
209:     }
210:   }
211: 
212:   async set(key, data, ctx) {
213:     await s3.send(new PutObjectCommand({
214:       Bucket: BUCKET,
215:       Key: `cache/${key}`,
216:       Body: JSON.stringify({
217:         value: data,
218:         lastModified: Date.now(),
219:       }),
220:       ContentType: 'application/json',
221:     }));
222:   }
223: };
224: ```
225: 
226: ## What Works vs What Needs Setup
227: 
228: | Feature | Single Instance | Multi-Instance | Notes |
229: |---------|----------------|----------------|-------|
230: | SSR | Yes | Yes | No special setup |
231: | SSG | Yes | Yes | Built at deploy time |
232: | ISR | Yes | Needs cache handler | Filesystem cache breaks |
233: | Image Optimization | Yes | Yes | CPU-intensive, consider CDN |
234: | Middleware | Yes | Yes | Runs on Node.js |
235: | Edge Runtime | Limited | Limited | Some features Node-only |
236: | `revalidatePath/Tag` | Yes | Needs cache handler | Must share cache |
237: | `next/font` | Yes | Yes | Fonts bundled at build |
238: | Draft Mode | Yes | Yes | Cookie-based |
239: 
240: ## Image Optimization
241: 
242: Next.js Image Optimization works out of the box but is CPU-intensive.
243: 
244: ### Option 1: Built-in (Simple)
245: 
246: Works automatically, but consider:
247: - Set `deviceSizes` and `imageSizes` in config to limit variants
248: - Use `minimumCacheTTL` to reduce regeneration
249: 
250: ```js
251: // next.config.js
252: module.exports = {
253:   images: {
254:     minimumCacheTTL: 60 * 60 * 24, // 24 hours
255:     deviceSizes: [640, 750, 1080, 1920], // Limit sizes
256:   },
257: };
258: ```
259: 
260: ### Option 2: External Loader (Recommended for Scale)
261: 
262: Offload to Cloudinary, Imgix, or similar:
263: 
264: ```js
265: // next.config.js
266: module.exports = {
267:   images: {
268:     loader: 'custom',
269:     loaderFile: './lib/image-loader.js',
270:   },
271: };
272: ```
273: 
274: ```js
275: // lib/image-loader.js
276: export default function cloudinaryLoader({ src, width, quality }) {
277:   const params = ['f_auto', 'c_limit', `w_${width}`, `q_${quality || 'auto'}`];
278:   return `https://res.cloudinary.com/demo/image/upload/${params.join(',')}${src}`;
279: }
280: ```
281: 
282: ## Environment Variables
283: 
284: ### Build-time vs Runtime
285: 
286: ```js
287: // Available at build time only (baked into bundle)
288: NEXT_PUBLIC_API_URL=https://api.example.com
289: 
290: // Available at runtime (server-side only)
291: DATABASE_URL=postgresql://...
292: API_SECRET=...
293: ```
294: 
295: ### Runtime Configuration
296: 
297: For truly dynamic config, don't use `NEXT_PUBLIC_*`. Instead:
298: 
299: ```tsx
300: // app/api/config/route.ts
301: export async function GET() {
302:   return Response.json({
303:     apiUrl: process.env.API_URL,
304:     features: process.env.FEATURES?.split(','),
305:   });
306: }
307: ```
308: 
309: ## OpenNext: Serverless Without Vercel
310: 
311: [OpenNext](https://open-next.js.org/) adapts Next.js for AWS Lambda, Cloudflare Workers, etc.
312: 
313: ```bash
314: npx create-sst@latest
315: # or
316: npx @opennextjs/aws build
317: ```
318: 
319: Supports:
320: - AWS Lambda + CloudFront
321: - Cloudflare Workers
322: - Netlify Functions
323: - Deno Deploy
324: 
325: ## Health Check Endpoint
326: 
327: Always include a health check for load balancers:
328: 
329: ```tsx
330: // app/api/health/route.ts
331: export async function GET() {
332:   try {
333:     // Optional: check database connection
334:     // await db.$queryRaw`SELECT 1`;
335: 
336:     return Response.json({ status: 'healthy' }, { status: 200 });
337:   } catch (error) {
338:     return Response.json({ status: 'unhealthy' }, { status: 503 });
339:   }
340: }
341: ```
342: 
343: ## Pre-Deployment Checklist
344: 
345: 1. **Build locally first**: `npm run build` - catch errors before deploy
346: 2. **Test standalone output**: `node .next/standalone/server.js`
347: 3. **Set `output: 'standalone'`** for Docker
348: 4. **Configure cache handler** for multi-instance ISR
349: 5. **Set `HOSTNAME="0.0.0.0"`** for containers
350: 6. **Copy `public/` and `.next/static/`** - not included in standalone
351: 7. **Add health check endpoint**
352: 8. **Test ISR revalidation** after deployment
353: 9. **Monitor memory usage** - Node.js defaults may need tuning
354: 
355: ## Testing Cache Handler
356: 
357: **Critical**: Test your cache handler on every Next.js upgrade:
358: 
359: ```bash
360: # Start multiple instances
361: PORT=3001 node .next/standalone/server.js &
362: PORT=3002 node .next/standalone/server.js &
363: 
364: # Trigger ISR revalidation
365: curl http://localhost:3001/api/revalidate?path=/posts
366: 
367: # Verify both instances see the update
368: curl http://localhost:3001/posts
369: curl http://localhost:3002/posts
370: # Should return identical content
371: ```
````

## File: nextjs/guides/nextjs-best-practices/suspense-boundaries.md
````markdown
 1: # Suspense Boundaries
 2: 
 3: Client hooks that cause CSR bailout without Suspense boundaries.
 4: 
 5: ## useSearchParams
 6: 
 7: Always requires Suspense boundary in static routes. Without it, the entire page becomes client-side rendered.
 8: 
 9: ```tsx
10: // Bad: Entire page becomes CSR
11: 'use client'
12: 
13: import { useSearchParams } from 'next/navigation'
14: 
15: export default function SearchBar() {
16:   const searchParams = useSearchParams()
17:   return <div>Query: {searchParams.get('q')}</div>
18: }
19: ```
20: 
21: ```tsx
22: // Good: Wrap in Suspense
23: import { Suspense } from 'react'
24: import SearchBar from './search-bar'
25: 
26: export default function Page() {
27:   return (
28:     <Suspense fallback={<div>Loading...</div>}>
29:       <SearchBar />
30:     </Suspense>
31:   )
32: }
33: ```
34: 
35: ## usePathname
36: 
37: Requires Suspense boundary when route has dynamic parameters.
38: 
39: ```tsx
40: // In dynamic route [slug]
41: // Bad: No Suspense
42: 'use client'
43: import { usePathname } from 'next/navigation'
44: 
45: export function Breadcrumb() {
46:   const pathname = usePathname()
47:   return <nav>{pathname}</nav>
48: }
49: ```
50: 
51: ```tsx
52: // Good: Wrap in Suspense
53: <Suspense fallback={<BreadcrumbSkeleton />}>
54:   <Breadcrumb />
55: </Suspense>
56: ```
57: 
58: If you use `generateStaticParams`, Suspense is optional.
59: 
60: ## Quick Reference
61: 
62: | Hook | Suspense Required |
63: |------|-------------------|
64: | `useSearchParams()` | Yes |
65: | `usePathname()` | Yes (dynamic routes) |
66: | `useParams()` | No |
67: | `useRouter()` | No |
````

## File: nextjs/guides/nextjs-cache-architecture/assets/revalidate.ts
````typescript
 1: "use server";
 2: 
 3: import { updateTag } from "next/cache";
 4: import { CACHE_TAGS } from "./tags";
 5: 
 6: function updateTags(tags: string[]) {
 7: 
 8: 
 9: 
10: 
11: 
12:   for (const tag of tags) updateTag(tag);
13: }
14: 
15: 
16: 
17: export async function revalidate[Collection]Cache() {
18:   updateTags([CACHE_TAGS.[collection]]);
19: }
20: 
21: 
22: 
23: 
24: export async function revalidate[Entity]Cache(id: string | number) {
25:   updateTags([
26:     CACHE_TAGS.[collection],
27:     CACHE_TAGS.[entity](id),
28:   ]);
29: }
````

## File: nextjs/guides/nextjs-cache-architecture/assets/SuspenseOnSearchParams.tsx
````typescript
 1: "use client";
 2: 
 3: import { useSearchParams } from "next/navigation";
 4: import { Suspense, type ReactNode } from "react";
 5: 
 6: type Props = {
 7:   fallback: ReactNode;
 8:   children: ReactNode;
 9: };
10: 
11: export default function SuspenseOnSearchParams({ fallback, children }: Props) {
12:   const searchParams = useSearchParams();
13:   return (
14:     <Suspense key={searchParams.toString()} fallback={fallback}>
15:       {children}
16:     </Suspense>
17:   );
18: }
````

## File: nextjs/guides/nextjs-cache-architecture/assets/tags.ts
````typescript
 1: type Tag = string;
 2: type EntityTagFactory = (id: string | number) => Tag;
 3: type TagRegistry = Record<string, Tag | EntityTagFactory>;
 4: 
 5: export const CACHE_TAGS = {
 6: 
 7: 
 8:   [collection]: "[collection]",
 9:   [anotherCollection]: "[anotherCollection]",
10: 
11: 
12: 
13:   [entity]: ((id) => `[entity]:${id}`) satisfies EntityTagFactory,
14: } as const satisfies TagRegistry;
````

## File: nextjs/guides/nextjs-cache-architecture/evals/evals.json
````json
 1: {
 2:   "skill_name": "nextjs-cache-architecture",
 3:   "evals": [
 4:     {
 5:       "id": 1,
 6:       "name": "greenfield-posts-with-comments",
 7:       "prompt": "I'm building a blog in Next.js 16 (App Router). I have a `posts` table and a `comments` table — every post has many comments. I need a posts listing page at /posts, a post detail page at /posts/[slug] showing the post and its comments, and a dashboard that lets me create/update/delete posts and approve/delete comments. Set up caching for the whole thing so updates from the dashboard show up immediately on the public pages, but don't refetch on every request. Show me the full file layout.",
 8:       "expected_output": "Should produce: lib/cache/tags.ts with `posts` and `comments` collection tags (and an entity factory for at least one of them since a single-post update is needed); lib/cache/revalidate.ts with revalidatePostsCache/revalidatePostCache/revalidateCommentsCache; cached fetchers in lib/data/; page components that don't fetch directly; mutations in app/actions/ that delegate to the revalidation utilities. No raw updateTag/revalidateTag outside revalidate.ts. cacheComponents:true in next.config.ts.",
 9:       "files": []
10:     },
11:     {
12:       "id": 2,
13:       "name": "stale-data-debugging",
14:       "prompt": "My dashboard creates a new product but the /products listing page still shows the old list until I hard-refresh. Here's my server action:\n\n```ts\n'use server'\nimport { revalidateTag } from 'next/cache'\n\nexport async function createProduct(data: FormData) {\n  await db.products.create({ name: data.get('name') })\n  revalidateTag('products')\n}\n```\n\nAnd here's how I cache the listing:\n\n```ts\nexport async function getProducts() {\n  const res = await fetch(`${BASE_URL}/products`)\n  'use cache'\n  cacheTag('products')\n  return res.json()\n}\n```\n\nWhat's wrong?",
15:       "expected_output": "Should identify two bugs: (1) `\"use cache\"` is after the `await fetch` so it's silently ignored — it must be the first statement; (2) `revalidateTag('products')` uses the deprecated single-argument form. Should rewrite both with the centralization architecture (tags.ts + revalidate.ts + updateTag for immediate invalidation), not just patch the inline code.",
16:       "files": []
17:     },
18:     {
19:       "id": 3,
20:       "name": "migrate-from-unstable-cache",
21:       "prompt": "I'm upgrading to Next.js 16. Here's a representative chunk of my data layer using unstable_cache — please convert it to the new directive-based API and centralize the tags properly.\n\n```ts\nimport { unstable_cache } from 'next/cache'\n\nexport const getArticles = unstable_cache(\n  async () => {\n    const res = await fetch(`${BASE_URL}/articles`)\n    return res.json()\n  },\n  ['articles'],\n  { tags: ['articles'], revalidate: 3600 }\n)\n\nexport const getArticleBySlug = unstable_cache(\n  async (slug: string) => {\n    const res = await fetch(`${BASE_URL}/articles/${slug}`)\n    return res.json()\n  },\n  ['article-by-slug'],\n  { tags: ['articles'], revalidate: 3600 }\n)\n```",
22:       "expected_output": "Should produce: a lib/cache/tags.ts with an `articles` collection tag (and an entity factory only if a mutation is shown that needs surgical invalidation — none is shown here, so collection-tag-only is correct); rewritten getArticles and getArticleBySlug with the directive at the top of the body, cacheLife('hours'), and cacheTag(CACHE_TAGS.articles); the manual key array dropped (auto-keying covers it); deprecated unstable_cache imports removed.",
23:       "files": []
24:     },
25:     {
26:       "id": 4,
27:       "name": "search-and-filter-page",
28:       "prompt": "I have a /jobs page that filters listings by `?q=` (text search), `?location=`, and `?page=` (pagination). The data comes from a `jobs` table. Set up caching so the same query+location+page combo is cached, but new combos fetch fresh — and make sure the loading skeleton actually shows up when users change the filters via client-side navigation.",
29:       "expected_output": "Should produce: a fetcher that takes q/location/page as arguments (auto-keyed per combo) with cacheLife('minutes') and cacheTag(CACHE_TAGS.jobs); a page component that wraps the cached child in `SuspenseOnSearchParams` (not a plain `<Suspense>`); the SuspenseOnSearchParams component itself if not already in the project; explicit reasoning that plain Suspense doesn't re-trigger fallback on searchParams-only changes.",
30:       "files": []
31:     },
32:     {
33:       "id": 5,
34:       "name": "personalized-content-cookies",
35:       "prompt": "On my home page I want a public 'Featured products' section (cached, same for everyone) and a personalized 'Your recent orders' section that reads the userId from a cookie. How do I structure this without breaking the cache for the public part?",
36:       "expected_output": "Should produce a page that returns a static shell + two Suspense boundaries; the public boundary contains a cached component reading from getFeaturedProducts(); the personalized boundary contains an outer async component that reads cookies()/userId, then passes userId as a prop to a cached inner component (auto-keyed per user). Should explicitly NOT call cookies() inside a `\"use cache\"` function, and should NOT recommend `\"use cache: private\"` as the default — that's the exception, not the rule.",
37:       "files": []
38:     }
39:   ]
40: }
````

## File: nextjs/guides/nextjs-cache-architecture/references/core-concepts.md
````markdown
 1: # Core Concepts
 2: 
 3: Background reading for the `nextjs-cache-architecture` skill. Load this when the
 4: agent needs to explain *why* the architecture is shaped the way it is, or when
 5: the user asks how cache keys are derived, what `cacheLife` profiles mean, or
 6: what the hard limits of `"use cache"` are.
 7: 
 8: ## Contents
 9: 
10: - [Auto cache key generation](#auto-cache-key-generation)
11: - [`"use cache"` placement rules](#use-cache-placement-rules)
12: - [Cache duration reference](#cache-duration-reference)
13: - [Limitations](#limitations)
14: 
15: ## Auto cache key generation
16: 
17: Next.js generates a unique cache key for every `"use cache"` function
18: automatically. You never construct cache keys manually.
19: 
20: | Component         | What it includes                                                  |
21: | ----------------- | ----------------------------------------------------------------- |
22: | Build ID          | Changes on every deploy — all caches invalidated automatically    |
23: | Function ID       | Hash of the function's file path and position in source           |
24: | Arguments         | Every value passed to the function at call time                   |
25: | Closure variables | Every outer-scope value captured by the function                  |
26: 
27: ```tsx
28: // Good: every unique resourceId produces a separate cache entry — automatically.
29: async function Parent({ resourceId }: { resourceId: string }) {
30:   const fetchData = async (filter: string) => {
31:     "use cache";
32:     // key = [buildId] + [fn hash] + resourceId (closure) + filter (argument)
33:     return fetch(`/api/resources/${resourceId}?filter=${filter}`);
34:   };
35:   return fetchData("active");
36: }
37: ```
38: 
39: Tags are for **invalidation**. Auto-keying handles **scoping**. These are
40: different concerns and should not be conflated.
41: 
42: ## `"use cache"` placement rules
43: 
44: | Placement                             | When to use                                   |
45: | ------------------------------------- | --------------------------------------------- |
46: | Top of an async function body         | Single data-fetching function                 |
47: | Top of an async Server Component body | Entire component output is cacheable          |
48: | Never in a page component             | Page components orchestrate; they don't fetch |
49: 
50: `"use cache"` must be the first statement in the function body — before any
51: `await`. If it appears after an `await`, Next.js silently ignores it and the
52: function runs uncached on every request.
53: 
54: ## Cache duration reference
55: 
56: | Profile     | Use when                                                    |
57: | ----------- | ----------------------------------------------------------- |
58: | `"seconds"` | Near-real-time data (live feeds, counters)                  |
59: | `"minutes"` | Frequently updated content (dashboards, notifications)      |
60: | `"hours"`   | Moderately stable content (listings, articles, configs)     |
61: | `"days"`    | Rarely updated content (reference data, documentation)      |
62: | `"max"`     | Effectively permanent (build-time constants, static assets) |
63: 
64: For fine-grained control, pass an object instead of a profile name:
65: 
66: ```ts
67: import { cacheLife } from "next/cache";
68: 
69: cacheLife({
70:   stale: 3600,      // serve stale for up to 1 hour
71:   revalidate: 7200, // background revalidation every 2 hours
72:   expire: 86400,    // hard expiration at 1 day
73: });
74: ```
75: 
76: ## Limitations
77: 
78: - Edge runtime is not supported — `"use cache"` requires Node.js.
79: - Static export (`output: "export"`) is not supported.
80: - `Math.random()` and `Date.now()` inside `"use cache"` execute once at build
81:   time, not per request. They will appear "stuck" on a single value.
82: - `cacheTag()` accepts max 128 tags per call and max 256 characters per tag.
83:   Tags exceeding these limits are silently dropped with a console warning.
84: 
85: For request-time non-determinism inside cached output, defer execution with
86: `connection()`:
87: 
88: ```tsx
89: import { connection } from "next/server";
90: 
91: async function DynamicContent() {
92:   await connection(); // defers execution to request time
93:   const id = crypto.randomUUID(); // different per request
94:   return <div>{id}</div>;
95: }
96: ```
````

## File: nextjs/guides/nextjs-cache-architecture/references/debugging-and-checklist.md
````markdown
 1: # Debugging and Post-Implementation Checklist
 2: 
 3: Background reading for the `nextjs-cache-architecture` skill. Load this when
 4: cache behavior is wrong — stale data, no invalidation, unexpected freshness —
 5: or when reviewing an implementation before sign-off.
 6: 
 7: ## Contents
 8: 
 9: - [Debugging order](#debugging-order)
10: - [Post-implementation checklist](#post-implementation-checklist)
11: 
12: ## Debugging order
13: 
14: When cache behavior is wrong, walk these checks in order. The first six catch
15: the vast majority of issues; only run `next build` after the rest pass.
16: 
17: 1. Is `"use cache"` the first statement in the function body, before any
18:    `await`? If it appears after an `await`, Next.js ignores it.
19: 2. Is a dynamic API (`cookies`, `headers`, `auth`) called inside a cached
20:    function? Move the read outside and pass the value as an argument.
21: 3. Does the collection tag in `cacheTag()` exactly match the tag string in the
22:    registry? A typo silently creates a separate, never-invalidated tag.
23: 4. If surgical invalidation is needed, does the entity tag factory exist in
24:    `lib/cache/tags.ts`? Calling `updateTag` with a string that no `cacheTag`
25:    ever registered is a no-op.
26: 5. Is the revalidation utility actually called *after* the mutation completes?
27:    Calling it before the write means the cache repopulates with stale data.
28: 6. Are Suspense boundaries correctly isolating dynamic from cached sections?
29:    A dynamic child inside a cached parent forces the parent to re-render too.
30: 7. Run `next build` and inspect the static vs dynamic route output. Routes
31:    marked dynamic that you expected to be static usually point at a leaked
32:    request-time API.
33: 
34: ## Post-implementation checklist
35: 
36: Use this as a final review pass. Every item below should be checked off
37: before treating the cache architecture as production-ready.
38: 
39: | Check                                                                                                | Status |
40: | ---------------------------------------------------------------------------------------------------- | ------ |
41: | `next.config.ts` has `cacheComponents: true`                                                         | Yes/No |
42: | `lib/cache/tags.ts` has a collection tag for every data domain                                       | Yes/No |
43: | Entity tag factories exist only where mutations require surgical `updateTag()`                       | Yes/No |
44: | `lib/cache/revalidate.ts` contains all `updateTag()` calls — nowhere else                            | Yes/No |
45: | Every `"use cache"` function has both `cacheTag()` and `cacheLife()`                                 | Yes/No |
46: | `"use cache"` is the first statement in every function that uses it                                  | Yes/No |
47: | No dynamic request APIs (`cookies`, `headers`, `auth`) inside cached functions                       | Yes/No |
48: | Closure variables captured by cached functions are primitives — not whole objects or class instances | Yes/No |
49: | Page components are synchronous and do not fetch data                                                | Yes/No |
50: | `SuspenseOnSearchParams` used on every page with search or filter params                             | Yes/No |
51: | Mutations call revalidation utilities — never `updateTag()` directly                                 | Yes/No |
52: | `revalidateTag()` called with two arguments — never the deprecated single-argument form              | Yes/No |
53: | `next build` confirms expected static/dynamic rendering boundaries                                   | Yes/No |
````

## File: nextjs/guides/nextjs-cache-architecture/references/migration-from-unstable-cache.md
````markdown
  1: # Migrating from `unstable_cache`
  2: 
  3: Background reading for the `nextjs-cache-architecture` skill. Load this when
  4: the user has existing code calling `unstable_cache` (Next.js 13/14/15) and
  5: wants to move to the `"use cache"` directive on Next.js 16.
  6: 
  7: ## Why migrate
  8: 
  9: `unstable_cache` is deprecated in Next.js 16. The new directive-based API
 10: fixes three architectural issues that made `unstable_cache` painful to use
 11: correctly:
 12: 
 13: - **Manual cache keys** were error-prone — closure variables silently leaked
 14:   into output. The new directive auto-keys on arguments and closures.
 15: - **String tags scattered across files** had no single source of truth.
 16:   The architecture in `GUIDE.md` centralizes them in `lib/cache/tags.ts`.
 17: - **`revalidate` as a number on every call site** mixed lifecycle policy
 18:   with the fetch logic. `cacheLife()` separates the two.
 19: 
 20: ## The four mechanical rewrites
 21: 
 22: ### 1. Function wrap → directive
 23: 
 24: ```ts
 25: // Bad: unstable_cache wrapper, manual key array.
 26: import { unstable_cache } from "next/cache";
 27: 
 28: export const getPosts = unstable_cache(
 29:   async () => {
 30:     const res = await fetch(`${BASE_URL}/posts`);
 31:     return res.json();
 32:   },
 33:   ["posts"],            // cache key — repeated everywhere
 34:   { tags: ["posts"], revalidate: 3600 },
 35: );
 36: ```
 37: 
 38: ```ts
 39: // Good: directive at the top of the function body.
 40: import { cacheLife, cacheTag } from "next/cache";
 41: import { CACHE_TAGS } from "@/lib/cache/tags";
 42: 
 43: export async function getPosts() {
 44:   "use cache";
 45:   cacheLife("hours");
 46:   cacheTag(CACHE_TAGS.posts);
 47: 
 48:   const res = await fetch(`${BASE_URL}/posts`);
 49:   return res.json();
 50: }
 51: ```
 52: 
 53: ### 2. Manual key array → auto-keying
 54: 
 55: `unstable_cache` required a manual key array that had to include every
 56: variable the function depended on. The new directive auto-derives the key
 57: from arguments and closure variables, so the manual array goes away.
 58: 
 59: ```ts
 60: // Bad: easy to forget a variable, silently caches wrong values per user.
 61: export const getUserPosts = unstable_cache(
 62:   async (userId: string) => fetchUserPosts(userId),
 63:   ["user-posts"],          // userId NOT in the key — every user shares cache
 64:   { tags: ["posts"] },
 65: );
 66: ```
 67: 
 68: ```ts
 69: // Good: userId is an argument, auto-included in the key.
 70: export async function getUserPosts(userId: string) {
 71:   "use cache";
 72:   cacheLife("minutes");
 73:   cacheTag(CACHE_TAGS.posts);
 74:   return fetchUserPosts(userId);
 75: }
 76: ```
 77: 
 78: ### 3. `revalidate: number` → `cacheLife()`
 79: 
 80: | Old `unstable_cache` option   | New equivalent                       |
 81: | ----------------------------- | ------------------------------------ |
 82: | `{ revalidate: 60 }`          | `cacheLife("minutes")`               |
 83: | `{ revalidate: 3600 }`        | `cacheLife("hours")`                 |
 84: | `{ revalidate: 86400 }`       | `cacheLife("days")`                  |
 85: | `{ revalidate: false }`       | `cacheLife("max")`                   |
 86: | Custom number                 | `cacheLife({ revalidate, expire })`  |
 87: 
 88: See `references/core-concepts.md` for the full profile table.
 89: 
 90: ### 4. `tags: [...]` option → `cacheTag()`
 91: 
 92: ```ts
 93: // Bad: string literals scattered in option objects, no central registry.
 94: unstable_cache(fn, key, { tags: ["posts", `post:${id}`] });
 95: ```
 96: 
 97: ```ts
 98: // Good: centralized tags, registry-derived.
 99: "use cache";
100: cacheLife("hours");
101: cacheTag(CACHE_TAGS.posts, CACHE_TAGS.post(id));
102: ```
103: 
104: ## Common gotchas during migration
105: 
106: - **Closures that worked before may now fail** — `"use cache"` cannot capture
107:   non-serializable values (class instances, functions, request-time symbols).
108:   If your `unstable_cache` body referenced `db.client` from an outer scope,
109:   pass the data the function needs as an explicit argument instead.
110: - **`cookies()` / `headers()` inside the function body throws.** Move the
111:   read above the call site and pass the value as an argument. See
112:   `references/personalized-content.md` for the full pattern.
113: - **`Math.random()` and `Date.now()` inside the function body run once, at
114:   build time.** If `unstable_cache` happened to mask this (because each cache
115:   miss re-ran it), the directive will surface the bug. Defer with
116:   `await connection()` if request-time non-determinism is required.
117: - **`revalidatePath()` callers do not need to change**, but consider whether
118:   `revalidateTag()` (with the second-argument form) is a better fit now that
119:   tags are centralized.
120: 
121: ## Order of operations
122: 
123: 1. Add `cacheComponents: true` to `next.config.ts`.
124: 2. Create `lib/cache/tags.ts` with collection tags for every domain that
125:    currently appears in `unstable_cache` calls.
126: 3. Create `lib/cache/revalidate.ts` and move every `revalidateTag()` call
127:    into it (the centralization step from `GUIDE.md`).
128: 4. Migrate one fetcher at a time. Run `next build` after each — it surfaces
129:    broken closures and dynamic-API leaks immediately.
130: 5. Delete the now-unused `unstable_cache` imports.
131: 6. Run `scripts/audit.mjs` (if shipped with this skill) to confirm no raw
132:    `updateTag(` / `revalidateTag(` calls remain outside `revalidate.ts`.
````

## File: nextjs/guides/nextjs-cache-architecture/references/personalized-content.md
````markdown
 1: # Personalized Content Near Cache Boundaries
 2: 
 3: Background reading for the `nextjs-cache-architecture` skill. Load this when the
 4: user is dealing with per-user data, cookies, headers, or auth — the most
 5: error-prone area of `"use cache"`, because dynamic request APIs and cached
 6: functions interact in ways that look subtle but fail loudly.
 7: 
 8: ## The rule
 9: 
10: Never call `cookies()`, `headers()`, or `auth()` inside a `"use cache"` function.
11: Read them outside the cache boundary and pass the derived primitives as props.
12: The arguments become part of the auto-generated cache key, so each user gets
13: their own cache entry without any manual keying.
14: 
15: ## Pattern: read outside, cache inside
16: 
17: ```tsx
18: // app/dashboard/page.tsx
19: import { cookies } from "next/headers";
20: import { cacheLife } from "next/cache";
21: 
22: // Good: 1. Read request-time data outside the cache boundary.
23: async function PersonalizedSection() {
24:   const cookieStore = await cookies();
25:   const userId = cookieStore.get("userId")?.value;
26: 
27:   // Good: 2. Pass as a prop — auto-included in the cache key.
28:   return <CachedPersonalizedView userId={userId} />;
29: }
30: 
31: // Good: 3. Cache the stable rendering, keyed per user automatically.
32: async function CachedPersonalizedView({
33:   userId,
34: }: {
35:   userId: string | undefined;
36: }) {
37:   "use cache";
38:   cacheLife("minutes");
39:   // userId is an argument → auto-keyed per user
40: 
41:   const data = await getPersonalizedData(userId);
42:   return <div>{/* render */}</div>;
43: }
44: ```
45: 
46: ## Anti-pattern
47: 
48: ```tsx
49: // Bad: dynamic API inside cached function — throws or produces wrong behavior.
50: import { cookies } from "next/headers";
51: 
52: async function CachedView() {
53:   "use cache";
54:   const cookieStore = await cookies();
55:   return <div />;
56: }
57: ```
58: 
59: ## Exception: `"use cache: private"`
60: 
61: Use only when compliance requirements prevent refactoring to the props pattern
62: (for example, the request-time secret cannot leave a specific function for
63: audit reasons). The `private` variant scopes the cache to the current user
64: session and allows dynamic APIs inside.
65: 
66: ```tsx
67: import { cookies } from "next/headers";
68: 
69: async function getData() {
70:   "use cache: private";
71:   const session = (await cookies()).get("session")?.value; // allowed inside private
72:   return fetchData(session);
73: }
74: ```
75: 
76: Prefer the props pattern when both are viable — it shares cache entries across
77: identical inputs, while `private` always keeps a per-session copy.
````

## File: nextjs/guides/nextjs-cache-architecture/scripts/audit.mjs
````javascript
  1: #!/usr/bin/env node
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
 15: 
 16: 
 17: 
 18: 
 19: 
 20: 
 21: 
 22: import { promises as fs } from "node:fs";
 23: import path from "node:path";
 24: import { fileURLToPath } from "node:url";
 25: 
 26: const __filename = fileURLToPath(import.meta.url);
 27: const SCRIPT_NAME = path.basename(__filename);
 28: 
 29: const projectRoot = path.resolve(process.argv[2] ?? ".");
 30: 
 31: try {
 32:   await fs.access(projectRoot);
 33: } catch {
 34:   console.error(`${SCRIPT_NAME}: project root not found: ${projectRoot}`);
 35:   process.exit(2);
 36: }
 37: 
 38: 
 39: const TAGS_FILE = "lib/cache/tags.ts";
 40: const REVALIDATE_FILE = "lib/cache/revalidate.ts";
 41: 
 42: 
 43: const SCAN_DIRS = ["app", "src/app", "lib", "src/lib", "components", "src/components"];
 44: const SOURCE_EXTS = new Set([".ts", ".tsx", ".mts", ".cts"]);
 45: 
 46: 
 47: const IGNORE_DIRS = new Set([
 48:   "node_modules", ".next", ".turbo", "dist", "build", "out", ".git", "coverage",
 49: ]);
 50: 
 51: 
 52: async function* walk(dir) {
 53:   let entries;
 54:   try {
 55:     entries = await fs.readdir(dir, { withFileTypes: true });
 56:   } catch {
 57:     return;
 58:   }
 59:   for (const entry of entries) {
 60:     if (entry.name.startsWith(".") && entry.name !== ".") continue;
 61:     if (IGNORE_DIRS.has(entry.name)) continue;
 62:     const full = path.join(dir, entry.name);
 63:     if (entry.isDirectory()) {
 64:       yield* walk(full);
 65:     } else if (SOURCE_EXTS.has(path.extname(entry.name))) {
 66:       yield full;
 67:     }
 68:   }
 69: }
 70: 
 71: const findings = [];
 72: function fail(check, detail) {
 73:   findings.push({ ok: false, check, detail });
 74: }
 75: function pass(check) {
 76:   findings.push({ ok: true, check });
 77: }
 78: 
 79: 
 80: async function checkNextConfig() {
 81:   const candidates = ["next.config.ts", "next.config.mjs", "next.config.js"];
 82:   for (const name of candidates) {
 83:     const file = path.join(projectRoot, name);
 84:     try {
 85:       const text = await fs.readFile(file, "utf8");
 86:       if (/cacheComponents\s*:\s*true/.test(text)) {
 87:         pass(`${name} declares cacheComponents: true`);
 88:         return;
 89:       }
 90:       fail(`${name}`, "found but does not set cacheComponents: true");
 91:       return;
 92:     } catch {
 93: 
 94:     }
 95:   }
 96:   fail("next.config.{ts,mjs,js}", "no Next.js config file found");
 97: }
 98: 
 99: 
100: async function checkSkeletonFiles() {
101:   for (const rel of [TAGS_FILE, REVALIDATE_FILE]) {
102:     const file = path.join(projectRoot, rel);
103:     try {
104:       await fs.access(file);
105:       pass(`${rel} exists`);
106:     } catch {
107:       fail(rel, "expected file is missing");
108:     }
109:   }
110: }
111: 
112: 
113: async function checkUpdateTagCentralization() {
114:   const offenders = [];
115:   for await (const file of (async function* () {
116:     for (const dir of SCAN_DIRS) {
117:       yield* walk(path.join(projectRoot, dir));
118:     }
119:   })()) {
120:     if (file.endsWith(REVALIDATE_FILE.replace(/\//g, path.sep))) continue;
121:     const text = await fs.readFile(file, "utf8");
122:     if (/\bupdateTag\s*\(/.test(text)) {
123:       offenders.push(path.relative(projectRoot, file));
124:     }
125:   }
126:   if (offenders.length === 0) {
127:     pass("updateTag() centralized in lib/cache/revalidate.ts");
128:   } else {
129:     fail(
130:       "updateTag() centralization",
131:       `raw updateTag() calls found outside lib/cache/revalidate.ts:\n    ${offenders.join("\n    ")}`,
132:     );
133:   }
134: }
135: 
136: 
137: async function checkRevalidateTagSecondArg() {
138:   const offenders = [];
139:   for await (const file of (async function* () {
140:     for (const dir of SCAN_DIRS) {
141:       yield* walk(path.join(projectRoot, dir));
142:     }
143:   })()) {
144:     const text = await fs.readFile(file, "utf8");
145: 
146:     const re = /\brevalidateTag\(\s*(['"])[^'"]+\1\s*\)/g;
147:     if (re.test(text)) {
148:       offenders.push(path.relative(projectRoot, file));
149:     }
150:   }
151:   if (offenders.length === 0) {
152:     pass("revalidateTag() always called with a second argument");
153:   } else {
154:     fail(
155:       "revalidateTag() second-arg form",
156:       `deprecated single-arg revalidateTag() calls found:\n    ${offenders.join("\n    ")}`,
157:     );
158:   }
159: }
160: 
161: 
162: 
163: 
164: 
165: 
166: async function checkDynamicApisInsideCache() {
167:   const suspicious = [];
168:   for await (const file of (async function* () {
169:     for (const dir of SCAN_DIRS) {
170:       yield* walk(path.join(projectRoot, dir));
171:     }
172:   })()) {
173:     const text = await fs.readFile(file, "utf8");
174:     if (!/["']use cache(?::\s*private)?["']/.test(text)) continue;
175:     if (/["']use cache:\s*private["']/.test(text)) continue; // private allows dynamic APIs
176:     if (/\b(cookies|headers|auth)\s*\(/.test(text)) {
177:       suspicious.push(path.relative(projectRoot, file));
178:     }
179:   }
180:   if (suspicious.length === 0) {
181:     pass("no dynamic-API calls in files declaring \"use cache\"");
182:   } else {
183:     fail(
184:       "dynamic APIs near \"use cache\"",
185:       `files declaring "use cache" that also call cookies()/headers()/auth() (review manually — false positives possible):\n    ${suspicious.join("\n    ")}`,
186:     );
187:   }
188: }
189: 
190: // Run all checks.
191: await checkNextConfig();
192: await checkSkeletonFiles();
193: await checkUpdateTagCentralization();
194: await checkRevalidateTagSecondArg();
195: await checkDynamicApisInsideCache();
196: 
197: // Report.
198: const passed = findings.filter((f) => f.ok).length;
199: const failed = findings.length - passed;
200: 
201: console.log(`\nnextjs-cache-architecture audit — ${path.relative(process.cwd(), projectRoot) || "."}\n`);
202: for (const f of findings) {
203:   const mark = f.ok ? "PASS" : "FAIL";
204:   console.log(`  [${mark}] ${f.check}`);
205:   if (!f.ok && f.detail) console.log(`         ${f.detail}`);
206: }
207: console.log(`\n${passed} passed, ${failed} failed.\n`);
208: 
209: process.exit(failed === 0 ? 0 : 1);
````

## File: nextjs/guides/nextjs-cache-architecture/GUIDE.md
````markdown
  1: ---
  2: name: nextjs-cache-architecture
  3: description: Use this skill whenever the user wants to design or implement caching in a Next.js 16+ App Router project — setting up the "use cache" directive, building a cache tag registry, wiring mutations to invalidation utilities, structuring Suspense boundaries for partial prerendering, handling personalized content near cache boundaries, choosing cacheLife profiles, calling cacheTag / updateTag / revalidateTag correctly, migrating from unstable_cache, or debugging stale or incorrectly fresh data. Trigger even when the user only describes their domain (e.g. "I have a posts table") and asks how to cache it properly.
  4: metadata:
  5:   author: mohamed-hossam1
  6:   version: 2.2.0
  7: ---
  8: 
  9: > **Master router scope:** Only use this architecture for a compatible Next.js 16+ project with Cache Components enabled or an explicitly approved migration. Keep transactional inventory and personalized data outside shared cache boundaries unless safe isolation is demonstrated. The audit utility is heuristic, not proof of cache correctness.
 10: 
 11: 
 12: # Next.js Cache Architecture
 13: 
 14: Architect caching in a Next.js 16+ App Router project from day one — not just
 15: dropping `"use cache"` where it happens to fit, but structuring the tag
 16: registry, revalidation utilities, Suspense boundaries, and mutation wiring so
 17: the cache stays correct as the codebase grows.
 18: 
 19: ## How to use this skill
 20: 
 21: Apply every rule and template below to the user's actual project. Replace
 22: placeholders like `[Entity]` and `[collection]` with names from their codebase
 23: before writing any code.
 24: 
 25: ```text
 26: $ARGUMENTS
 27: ```
 28: 
 29: ## Where to look next
 30: 
 31: Most implementations only need this file. Load a reference when the task
 32: calls for it.
 33: 
 34: | If the user is...                                                                                       | Read                                          |
 35: | ------------------------------------------------------------------------------------------------------- | --------------------------------------------- |
 36: | Asking how cache keys are derived, what `cacheLife` profiles mean, or hitting a `"use cache"` limitation | `references/core-concepts.md`                 |
 37: | Caching anything that depends on a logged-in user                                                       | `references/personalized-content.md`          |
 38: | Reporting stale data, or doing a final review pass                                                      | `references/debugging-and-checklist.md`       |
 39: | Migrating an existing codebase off `unstable_cache`                                                     | `references/migration-from-unstable-cache.md` |
 40: 
 41: Drop-in templates in `assets/` (rename placeholders to match the user's
 42: codebase):
 43: 
 44: - `assets/tags.ts` → `lib/cache/tags.ts`
 45: - `assets/revalidate.ts` → `lib/cache/revalidate.ts`
 46: - `assets/SuspenseOnSearchParams.tsx` → `components/SuspenseOnSearchParams.tsx`
 47: 
 48: ## The architecture in one breath
 49: 
 50: A correct cache implementation has three load-bearing pieces. Build all three
 51: on day one — adding them later is much harder than getting them right up
 52: front.
 53: 
 54: 1. **Tag registry** (`lib/cache/tags.ts`) — every tag string lives here. No
 55:    raw strings anywhere else.
 56: 2. **Revalidation utilities** (`lib/cache/revalidate.ts`) — every
 57:    `updateTag()` lives here. Mutations import from this file.
 58: 3. **Cache placement on data, not on pages** — `"use cache"` goes on
 59:    data-fetching functions or cached child components. Page components
 60:    orchestrate Suspense boundaries; the children fetch.
 61: 
 62: Once those three are in place, the rest is just applying them consistently.
 63: 
 64: ## Step 1 — Enable Cache Components
 65: 
 66: ```ts
 67: // next.config.ts
 68: import type { NextConfig } from "next";
 69: 
 70: const nextConfig: NextConfig = {
 71:   cacheComponents: true,
 72: };
 73: 
 74: export default nextConfig;
 75: ```
 76: 
 77: ## Step 2 — Build the cache tag registry
 78: 
 79: **File:** `lib/cache/tags.ts` (template: `assets/tags.ts`)
 80: 
 81: Use the `assets/tags.ts` template. The `as const satisfies TagRegistry` shape
 82: gives literal types and rejects malformed entries at compile time.
 83: 
 84: ```ts
 85: // lib/cache/tags.ts (skeleton — full template in assets/tags.ts)
 86: 
 87: export const CACHE_TAGS = {
 88:   // Collection tags — one per logical data group, always present.
 89:   [collection]: "[collection]",
 90: 
 91:   // Entity tag factories — only when a mutation targets a single entry.
 92:   [entity]: (id: string | number) => `[entity]:${id}`,
 93: } as const;
 94: ```
 95: 
 96: ## Step 3 — Build revalidation utilities
 97: 
 98: **File:** `lib/cache/revalidate.ts` (template: `assets/revalidate.ts`)
 99: 
100: All `updateTag()` calls live here. Mutations import these functions — they
101: never call `updateTag()` directly.
102: 
103: ```ts
104: // lib/cache/revalidate.ts
105: "use server";
106: 
107: import { updateTag } from "next/cache";
108: import { CACHE_TAGS } from "./tags";
109: 
110: function updateTags(tags: string[]) {
111:   for (const tag of tags) updateTag(tag);
112: }
113: 
114: // Bulk — any entry in the collection changed.
115: export async function revalidate[Collection]Cache() {
116:   updateTags([CACHE_TAGS.[collection]]);
117: }
118: 
119: // Surgical — one specific entry changed.
120: // Only write this if `CACHE_TAGS.[entity]` factory exists in the registry.
121: export async function revalidate[Entity]Cache(id: string | number) {
122:   updateTags([
123:     CACHE_TAGS.[collection], // always invalidate the parent collection too
124:     CACHE_TAGS.[entity](id),
125:   ]);
126: }
127: ```
128: 
129: 
130: ## Step 4 — Implement data fetching
131: 
132: Place `"use cache"` in data-fetching functions. Never fetch inside page
133: components — page components orchestrate, they do not fetch.
134: 
135: ```ts
136: // lib/data/[domain].ts
137: import { cacheLife, cacheTag } from "next/cache";
138: import { CACHE_TAGS } from "@/lib/cache/tags";
139: 
140: const BASE_URL = process.env.API_BASE_URL!;
141: 
142: // Good: collection fetch.
143: export async function get[Collection]() {
144:   "use cache";
145:   cacheLife("hours");
146:   cacheTag(CACHE_TAGS.[collection]);
147: 
148:   const res = await fetch(`${BASE_URL}/[endpoint]`);
149:   return res.json();
150: }
151: 
152: // Good: entity fetch.
153: export async function get[Entity](id: string) {
154:   "use cache";
155:   cacheLife("hours");
156:   cacheTag(CACHE_TAGS.[collection]);
157:   // Add CACHE_TAGS.[entity](id) only if a mutation calls updateTag on this entry.
158: 
159:   const res = await fetch(`${BASE_URL}/[endpoint]/${id}`);
160:   return res.json();
161: }
162: ```
163: 
164: ```tsx
165: // Bad: fetching in a page component bypasses caching and invalidation.
166: export default async function Page() {
167:   const res = await fetch("/api/items");
168:   const data = await res.json();
169:   return <View data={data} />;
170: }
171: ```
172: 
173: ## Step 5 — Structure rendering boundaries
174: 
175: Every page follows this shape:
176: 
177: ```
178: Page component (sync, orchestration only — no data fetching)
179:   ├── Static shell (layout, nav — no data)
180:   ├── <Suspense> → cached shared content
181:   └── <Suspense> → dynamic personalized content
182: ```
183: 
184: ### Standard page
185: 
186: ```tsx
187: // app/[route]/page.tsx
188: import { Suspense } from "react";
189: import { cacheLife, cacheTag } from "next/cache";
190: import { CACHE_TAGS } from "@/lib/cache/tags";
191: import { get[Collection] } from "@/lib/data/[domain]";
192: 
193: export default function AnyPage() {
194:   return (
195:     <>
196:       <StaticShell />
197: 
198:       <Suspense fallback={<SharedSkeleton />}>
199:         <SharedContent />
200:       </Suspense>
201: 
202:       <Suspense fallback={<PersonalizedSkeleton />}>
203:         <PersonalizedSection />
204:       </Suspense>
205:     </>
206:   );
207: }
208: 
209: async function SharedContent() {
210:   "use cache";
211:   cacheLife("hours");
212:   cacheTag(CACHE_TAGS.[collection]);
213: 
214:   const data = await get[Collection]();
215:   return <[Collection]List data={data} />;
216: }
217: ```
218: 
219: ### Dynamic route page
220: 
221: ```tsx
222: // app/[domain]/[id]/page.tsx
223: import { Suspense } from "react";
224: import { cacheLife, cacheTag } from "next/cache";
225: import { CACHE_TAGS } from "@/lib/cache/tags";
226: import { get[Entity] } from "@/lib/data/[domain]";
227: 
228: export default function EntityPage({
229:   params,
230: }: {
231:   params: Promise<{ id: string }>;
232: }) {
233:   return (
234:     <Suspense fallback={<EntitySkeleton />}>
235:       <EntityDetail params={params} />
236:     </Suspense>
237:   );
238: }
239: 
240: async function EntityDetail({
241:   params,
242: }: {
243:   params: Promise<{ id: string }>;
244: }) {
245:   const { id } = await params;
246:   return <CachedEntityView id={id} />;
247: }
248: 
249: async function CachedEntityView({ id }: { id: string }) {
250:   "use cache";
251:   cacheLife("hours");
252:   cacheTag(CACHE_TAGS.[collection]);
253:   // Add CACHE_TAGS.[entity](id) only if a mutation needs surgical invalidation.
254: 
255:   const item = await get[Entity](id);
256:   return <[Entity]View item={item} />;
257: }
258: ```
259: 
260: ### Filtered / search params page
261: 
262: ```tsx
263: // app/[route]/page.tsx
264: import { cacheLife, cacheTag } from "next/cache";
265: import { CACHE_TAGS } from "@/lib/cache/tags";
266: import { get[Collection]ByFilter } from "@/lib/data/[domain]";
267: import SuspenseOnSearchParams from "@/components/SuspenseOnSearchParams";
268: 
269: export default function FilteredPage({
270:   searchParams,
271: }: {
272:   searchParams: Promise<Record<string, string>>;
273: }) {
274:   return (
275:     <SuspenseOnSearchParams fallback={<FilteredListSkeleton />}>
276:       <FilteredList searchParams={searchParams} />
277:     </SuspenseOnSearchParams>
278:   );
279: }
280: 
281: async function FilteredList({
282:   searchParams,
283: }: {
284:   searchParams: Promise<Record<string, string>>;
285: }) {
286:   "use cache";
287:   cacheLife("minutes");
288:   cacheTag(CACHE_TAGS.[collection]);
289:   // searchParams is an argument → auto-keyed per unique param combination.
290: 
291:   const { q = "", page = "1" } = await searchParams;
292:   return await get[Collection]ByFilter(q, page);
293: }
294: ```
295: 
296: A standard `<Suspense>` does not re-trigger its fallback on client-side
297: navigation when only `searchParams` changes. Use `SuspenseOnSearchParams`
298: (template: `assets/SuspenseOnSearchParams.tsx`) on every page with search or
299: filter params.
300: 
301: ## Step 6 — Handle personalized content
302: 
303: Read `cookies()` / `headers()` / `auth()` **outside** the cache boundary and
304: pass the value as a prop. The argument becomes part of the auto-generated
305: cache key, so each user gets their own entry. Calling any of those APIs
306: inside a `"use cache"` function throws or produces wrong behavior.
307: 
308: See `references/personalized-content.md` for the full read-outside / cache-inside
309: pattern and the rare `"use cache: private"` exception.
310: 
311: ## Step 7 — Wire mutations to invalidation
312: 
313: Mutations call revalidation utilities and never reach for `updateTag()`
314: themselves. This keeps the cache layer mechanical and auditable from one
315: file, and lets you add observability (logging, tracing) in one place.
316: 
317: ```ts
318: // app/actions/[domain].ts
319: "use server";
320: 
321: import {
322:   revalidate[Collection]Cache,
323:   revalidate[Entity]Cache,
324: } from "@/lib/cache/revalidate";
325: 
326: export async function create[Entity](payload: unknown) {
327:   await db.[entity].create(payload);
328:   await revalidate[Collection]Cache();
329: }
330: 
331: export async function update[Entity](id: string | number, payload: unknown) {
332:   await db.[entity].update(id, payload);
333:   await revalidate[Entity]Cache(id); // requires the surgical utility to be exported
334: }
335: ```
336: 
337: ### `updateTag` vs `revalidateTag`
338: 
339: Two APIs for two different needs:
340: 
341: | API                         | Effect                                                           | Call from                          |
342: | --------------------------- | ---------------------------------------------------------------- | ---------------------------------- |
343: | `updateTag(tag)`            | Immediate — the same request sees fresh data                     | Server actions, via `revalidate.ts` |
344: | `revalidateTag(tag, "max")` | Background stale-while-revalidate — next request sees fresh data | Route handlers, webhooks            |
345: 
346: `revalidateTag` always takes a second argument (`"max"` for
347: stale-while-revalidate, `{ expire: 0 }` for immediate hard expiry). The
348: single-argument form is deprecated and silently does nothing in some
349: configurations.
350: 
351: ## Common mistakes
352: 
353: When the cache misbehaves, walk these in order. The first six catch nearly
354: everything; only run `next build` after the rest pass. The full debug walk
355: and a sign-off checklist are in `references/debugging-and-checklist.md`.
356: 
357: | Symptom or smell                                            | Fix                                                                          |
358: | ----------------------------------------------------------- | ---------------------------------------------------------------------------- |
359: | Function runs uncached on every request                     | `"use cache"` is after an `await` — move it to be the first statement.       |
360: | Cached function throws or returns wrong data per user       | Move `cookies()` / `headers()` / `auth()` outside; pass values as arguments. |
361: | `updateTag` does nothing                                    | Tag string typo, or no `cacheTag` ever registered the matching tag.          |
362: | Mutation completes but the list still reads stale           | Revalidation utility called before the write, or not called at all.          |
363: | Whole page re-renders even though only one section changed  | A dynamic child sits inside a cached parent — split with `<Suspense>`.       |
364: | Filter UI doesn't show a loading state on navigation        | Plain `<Suspense>` — switch to `SuspenseOnSearchParams`.                     |
365: | Page marked dynamic when you expected static                | Run `next build`; trace the leaked dynamic API in the route's source tree.   |
366: | Page component fetches data directly                        | Move the fetch into a cached child; pages should orchestrate, not fetch.     |
367: 
368: For the full debug walk and a sign-off checklist, see
369: `references/debugging-and-checklist.md`. To verify the static parts of a
370: finished implementation against the user's project, run
371: `scripts/audit.mjs <project-root>` — usage and what it checks are documented
372: in `README.md`.
````

## File: nextjs/guides/nextjs-cache-architecture/overlay.yaml
````yaml
 1: name: nextjs-cache-architecture
 2: description: Next.js 16 Cache Components guidance — PPR, use cache directive, cacheLife, cacheTag, updateTag, and migration from unstable_cache. Use when implementing partial prerendering, caching strategies, or migrating from older Next.js cache patterns.
 3: metadata:
 4:   priority: 6
 5:   docs:
 6:     - "https://nextjs.org/docs/app/getting-started/cache-components"
 7:     - "https://nextjs.org/docs/app/api-reference/directives/use-cache"
 8:   pathPatterns:
 9:     - 'next.config.*'
10:     - 'app/**'
11:     - 'src/app/**'
12:     - 'apps/*/app/**'
13:     - 'apps/*/src/app/**'
14:   importPatterns:
15:     - "next/cache"
16:   bashPatterns:
17:     - '\bnext\s+(dev|build)\b'
18:   promptSignals:
19:     phrases:
20:       - "use cache"
21:       - "cache components"
22:       - "partial prerendering"
23:       - "PPR"
24:       - "cacheLife"
25:       - "cacheTag"
26:       - "updateTag"
27:       - "unstable_cache"
28:     allOf:
29:       - [cache, component]
30:       - [cache, directive]
31:       - [partial, prerender]
32:     anyOf:
33:       - "revalidateTag"
34:       - "stale"
35:       - "revalidate"
36:       - "cache profile"
37:     noneOf: []
38:     minScore: 6
39:   validate:
40:     -
41:       pattern: 'unstable_cache\s*\('
42:       message: 'unstable_cache is deprecated in Next.js 16 — use the "use cache" directive with cacheTag() and cacheLife() instead'
43:       severity: recommended
44:       upgradeToSkill: nextjs-cache-architecture
45:       upgradeWhy: 'Guides migration from unstable_cache to use cache directive with cacheTag and cacheLife.'
46:     -
47:       pattern: '\bcacheHandler\s*:'
48:       message: 'Singular cacheHandler is deprecated in Next.js 16 — use cacheHandlers (plural) with per-type handlers'
49:       severity: recommended
50:     -
51:       pattern: revalidateTag\(\s*['"][^'"]+['"]\s*\)
52:       message: 'Single-arg revalidateTag(tag) is deprecated in Next.js 16 — pass a cacheLife profile: revalidateTag(tag, "max")'
53:       severity: recommended
54: retrieval:
55:   aliases:
56:     - cache components
57:     - partial prerendering
58:     - PPR
59:     - use cache
60:   intents:
61:     - enable partial prerendering in Next.js
62:     - cache async data with use cache directive
63:     - invalidate cache with cacheTag
64:     - migrate from unstable_cache
65:   entities:
66:     - use cache
67:     - cacheLife
68:     - cacheTag
69:     - updateTag
70:     - revalidateTag
71:     - PPR
72: chainTo:
73:   -
74:     pattern: 'use cache'
75:     targetSkill: nextjs
76:     message: 'Cache component detected — loading Next.js best practices for RSC boundaries and data patterns alongside caching.'
77:     skipIfFileContains: 'next-best-practices'
````

## File: nextjs/guides/nextjs-clerk-auth/app/layout.tsx
````typescript
 1: import { ClerkProvider, Show, SignInButton, SignUpButton, UserButton } from '@clerk/nextjs'
 2: 
 3: export default function RootLayout({ children }: { children: React.ReactNode }) {
 4:   return (
 5:     <html lang="en">
 6:       <body>
 7:         <ClerkProvider>
 8:           <header>
 9:             <Show when="signed-out">
10:               <SignInButton />
11:               <SignUpButton />
12:             </Show>
13:             <Show when="signed-in">
14:               <UserButton />
15:             </Show>
16:           </header>
17:           {children}
18:         </ClerkProvider>
19:       </body>
20:     </html>
21:   )
22: }
````

## File: nextjs/guides/nextjs-clerk-auth/app/page.tsx
````typescript
1: export default function Home() {
2:   return <h1>Home</h1>
3: }
````

## File: nextjs/guides/nextjs-clerk-auth/GUIDE.md
````markdown
1: # Clerk authentication starter
2: 
3: This source is a Clerk starter, not HTTP Basic Authentication. Inspect [package.json](package.json), [proxy.ts](proxy.ts), [layout](app/layout.tsx), [page](app/page.tsx) and [TypeScript configuration](tsconfig.json). All supplied dependencies use `latest`; select compatible versions and lock them before installing. Verify proxy/middleware conventions against the installed Next.js version. Test protected routes, server-side authorization, redirects and session handling. Do not put secrets in client code.
````

## File: nextjs/guides/nextjs-clerk-auth/package.json
````json
 1: {
 2:   "name": "clerk-nextjs",
 3:   "private": true,
 4:   "scripts": { "dev": "next dev", "build": "next build" },
 5:   "dependencies": {
 6:     "next": "latest",
 7:     "react": "latest",
 8:     "react-dom": "latest",
 9:     "@clerk/nextjs": "latest"
10:   },
11:   "devDependencies": {
12:     "typescript": "latest",
13:     "@types/react": "latest",
14:     "@types/react-dom": "latest"
15:   }
16: }
````

## File: nextjs/guides/nextjs-clerk-auth/proxy.ts
````typescript
 1: import { clerkMiddleware } from '@clerk/nextjs/server'
 2: 
 3: export default clerkMiddleware()
 4: 
 5: export const config = {
 6:   matcher: [
 7:     '/((?!_next|[^?]*\\.(?:html?|css|js(?!on)|jpe?g|webp|png|gif|svg|ttf|woff2?|ico|csv|docx?|xlsx?|zip|webmanifest)).*)',
 8:     '/(api|trpc)(.*)',
 9:   ],
10: }
````

## File: nextjs/guides/nextjs-clerk-auth/tsconfig.json
````json
 1: {
 2:   "compilerOptions": {
 3:     "target": "ES2017",
 4:     "lib": ["dom", "dom.iterable", "esnext"],
 5:     "allowJs": true,
 6:     "skipLibCheck": true,
 7:     "strict": true,
 8:     "noEmit": true,
 9:     "esModuleInterop": true,
10:     "module": "esnext",
11:     "moduleResolution": "bundler",
12:     "resolveJsonModule": true,
13:     "isolatedModules": true,
14:     "jsx": "preserve",
15:     "incremental": true,
16:     "plugins": [{ "name": "next" }],
17:     "paths": {
18:       "@/*": ["./src/*"]
19:     }
20:   },
21:   "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"],
22:   "exclude": ["node_modules"]
23: }
````

## File: nextjs/guides/nextjs-code-review/references/app-router-patterns.md
````markdown
  1: # Next.js App Router Patterns
  2: 
  3: ## Route Segment Patterns
  4: 
  5: ### Layouts
  6: Layouts wrap child segments and persist across navigations. Use for shared UI (headers, sidebars, navigation).
  7: 
  8: ```tsx
  9: // app/dashboard/layout.tsx
 10: export default function DashboardLayout({
 11:   children,
 12: }: {
 13:   children: React.ReactNode;
 14: }) {
 15:   return (
 16:     <div className="flex">
 17:       <Sidebar />
 18:       <main className="flex-1 p-6">{children}</main>
 19:     </div>
 20:   );
 21: }
 22: ```
 23: 
 24: ### Loading States
 25: Use `loading.tsx` for instant loading UI with Suspense boundaries.
 26: 
 27: ```tsx
 28: // app/dashboard/loading.tsx
 29: export default function DashboardLoading() {
 30:   return (
 31:     <div className="animate-pulse">
 32:       <div className="h-8 bg-gray-200 rounded w-1/4 mb-4" />
 33:       <div className="h-64 bg-gray-200 rounded" />
 34:     </div>
 35:   );
 36: }
 37: ```
 38: 
 39: ### Error Boundaries
 40: Use `error.tsx` for graceful error handling with recovery options.
 41: 
 42: ```tsx
 43: // app/dashboard/error.tsx
 44: 'use client';
 45: 
 46: export default function DashboardError({
 47:   error,
 48:   reset,
 49: }: {
 50:   error: Error & { digest?: string };
 51:   reset: () => void;
 52: }) {
 53:   return (
 54:     <div role="alert">
 55:       <h2>Something went wrong</h2>
 56:       <p>{error.message}</p>
 57:       <button onClick={reset}>Try again</button>
 58:     </div>
 59:   );
 60: }
 61: ```
 62: 
 63: ### Not Found Pages
 64: Use `not-found.tsx` for custom 404 pages.
 65: 
 66: ```tsx
 67: // app/dashboard/[id]/not-found.tsx
 68: export default function NotFound() {
 69:   return (
 70:     <div>
 71:       <h2>Not Found</h2>
 72:       <p>The requested resource could not be found.</p>
 73:     </div>
 74:   );
 75: }
 76: ```
 77: 
 78: ## Data Fetching Patterns
 79: 
 80: ### Server Component Data Fetching
 81: Fetch data directly in Server Components — no `useEffect` needed.
 82: 
 83: ```tsx
 84: // app/products/page.tsx (Server Component)
 85: async function getProducts(): Promise<Product[]> {
 86:   const res = await fetch('https://api.example.com/products', {
 87:     next: { revalidate: 3600 },
 88:   });
 89:   if (!res.ok) throw new Error('Failed to fetch products');
 90:   return res.json();
 91: }
 92: 
 93: export default async function ProductsPage() {
 94:   const products = await getProducts();
 95:   return <ProductList products={products} />;
 96: }
 97: ```
 98: 
 99: ### Parallel Data Fetching
100: Avoid waterfalls by fetching independent data in parallel.
101: 
102: ```tsx
103: export default async function DashboardPage() {
104:   const [stats, recentOrders, notifications] = await Promise.all([
105:     getStats(),
106:     getRecentOrders(),
107:     getNotifications(),
108:   ]);
109: 
110:   return (
111:     <div>
112:       <StatsCards stats={stats} />
113:       <RecentOrdersTable orders={recentOrders} />
114:       <NotificationsList notifications={notifications} />
115:     </div>
116:   );
117: }
118: ```
119: 
120: ### Streaming with Suspense
121: Stream independent sections for faster perceived performance.
122: 
123: ```tsx
124: export default async function DashboardPage() {
125:   return (
126:     <div>
127:       <Suspense fallback={<StatsSkeleton />}>
128:         <StatsSection />
129:       </Suspense>
130:       <Suspense fallback={<OrdersSkeleton />}>
131:         <OrdersSection />
132:       </Suspense>
133:     </div>
134:   );
135: }
136: 
137: async function StatsSection() {
138:   const stats = await getStats(); // Can stream independently
139:   return <StatsCards stats={stats} />;
140: }
141: ```
142: 
143: ## Server Actions Patterns
144: 
145: ### Form Handling with Server Actions
146: 
147: ```tsx
148: // app/contacts/actions.ts
149: 'use server';
150: 
151: import { z } from 'zod';
152: import { revalidatePath } from 'next/cache';
153: 
154: const contactSchema = z.object({
155:   name: z.string().min(1).max(100),
156:   email: z.string().email(),
157:   message: z.string().min(10).max(1000),
158: });
159: 
160: export async function submitContact(formData: FormData) {
161:   const result = contactSchema.safeParse({
162:     name: formData.get('name'),
163:     email: formData.get('email'),
164:     message: formData.get('message'),
165:   });
166: 
167:   if (!result.success) {
168:     return { error: result.error.flatten() };
169:   }
170: 
171:   await db.contact.create({ data: result.data });
172:   revalidatePath('/contacts');
173:   return { success: true };
174: }
175: ```
176: 
177: ### Optimistic Updates
178: 
179: ```tsx
180: 'use client';
181: 
182: import { useOptimistic } from 'react';
183: 
184: export function TodoList({ todos }: { todos: Todo[] }) {
185:   const [optimisticTodos, addOptimistic] = useOptimistic(
186:     todos,
187:     (state, newTodo: Todo) => [...state, newTodo]
188:   );
189: 
190:   async function addTodo(formData: FormData) {
191:     const title = formData.get('title') as string;
192:     addOptimistic({ id: 'temp', title, completed: false });
193:     await createTodo(formData);
194:   }
195: 
196:   return (
197:     <form action={addTodo}>
198:       <input name="title" />
199:       <button type="submit">Add</button>
200:       <ul>
201:         {optimisticTodos.map(todo => (
202:           <li key={todo.id}>{todo.title}</li>
203:         ))}
204:       </ul>
205:     </form>
206:   );
207: }
208: ```
209: 
210: ## Route Handler Patterns
211: 
212: ### API Route with Proper Validation
213: 
214: ```typescript
215: // app/api/users/route.ts
216: import { NextRequest, NextResponse } from 'next/server';
217: import { z } from 'zod';
218: 
219: const createUserSchema = z.object({
220:   name: z.string().min(1),
221:   email: z.string().email(),
222: });
223: 
224: export async function POST(request: NextRequest) {
225:   const body = await request.json();
226:   const result = createUserSchema.safeParse(body);
227: 
228:   if (!result.success) {
229:     return NextResponse.json(
230:       { errors: result.error.flatten() },
231:       { status: 400 }
232:     );
233:   }
234: 
235:   const user = await createUser(result.data);
236:   return NextResponse.json(user, { status: 201 });
237: }
238: ```
239: 
240: ## Metadata Patterns
241: 
242: ### Dynamic Metadata
243: 
244: ```tsx
245: // app/products/[id]/page.tsx
246: import type { Metadata } from 'next';
247: 
248: export async function generateMetadata({
249:   params,
250: }: {
251:   params: Promise<{ id: string }>;
252: }): Promise<Metadata> {
253:   const { id } = await params;
254:   const product = await getProduct(id);
255: 
256:   return {
257:     title: product.name,
258:     description: product.description,
259:     openGraph: {
260:       title: product.name,
261:       images: [{ url: product.imageUrl }],
262:     },
263:   };
264: }
265: ```
266: 
267: ## Caching Patterns
268: 
269: ### Static Generation with generateStaticParams
270: 
271: ```tsx
272: export async function generateStaticParams() {
273:   const products = await getProducts();
274:   return products.map((product) => ({
275:     id: product.id,
276:   }));
277: }
278: ```
279: 
280: ### On-Demand Revalidation with Tags
281: 
282: ```typescript
283: // Data fetching with cache tags
284: async function getProduct(id: string) {
285:   const res = await fetch(`https://api.example.com/products/${id}`, {
286:     next: { tags: [`product-${id}`] },
287:   });
288:   return res.json();
289: }
290: 
291: // Server Action to revalidate
292: 'use server';
293: import { revalidateTag } from 'next/cache';
294: 
295: export async function updateProduct(id: string, data: ProductData) {
296:   await db.product.update({ where: { id }, data });
297:   revalidateTag(`product-${id}`);
298: }
299: ```
````

## File: nextjs/guides/nextjs-code-review/references/performance.md
````markdown
  1: # Next.js Performance Optimization Checklist
  2: 
  3: ## Core Web Vitals
  4: 
  5: ### Largest Contentful Paint (LCP)
  6: - [ ] Hero images use `<Image>` component with `priority` prop
  7: - [ ] Above-the-fold content loads without JavaScript dependency
  8: - [ ] Fonts preloaded with `next/font` (no FOIT/FOUT)
  9: - [ ] Server Components used for initial content rendering
 10: - [ ] No client-side data fetching for primary content
 11: 
 12: ### First Input Delay (FID) / Interaction to Next Paint (INP)
 13: - [ ] `'use client'` boundaries minimize client JavaScript
 14: - [ ] Heavy computations offloaded to Web Workers or server
 15: - [ ] Event handlers don't block the main thread
 16: - [ ] Third-party scripts loaded with `next/script` strategy
 17: 
 18: ### Cumulative Layout Shift (CLS)
 19: - [ ] Images have explicit `width` and `height` (or `fill` with container)
 20: - [ ] Skeleton loaders match final layout dimensions
 21: - [ ] Fonts don't cause layout shift (use `next/font`)
 22: - [ ] Dynamic content has reserved space
 23: 
 24: ## Data Fetching Performance
 25: 
 26: ### Avoid Request Waterfalls
 27: ```tsx
 28: // ❌ Sequential — slow
 29: const user = await getUser();
 30: const orders = await getOrders(user.id); // waits for user
 31: const reviews = await getReviews(user.id); // waits for orders
 32: 
 33: // ✅ Parallel — fast
 34: const user = await getUser();
 35: const [orders, reviews] = await Promise.all([
 36:   getOrders(user.id),
 37:   getReviews(user.id),
 38: ]);
 39: ```
 40: 
 41: ### Streaming with Suspense
 42: - [ ] Independent data sections wrapped in `<Suspense>` boundaries
 43: - [ ] Each Suspense boundary has a meaningful loading fallback
 44: - [ ] Critical content renders immediately without Suspense
 45: 
 46: ### Caching Strategy
 47: - [ ] Static pages use `generateStaticParams` for build-time generation
 48: - [ ] Frequently accessed data has appropriate `revalidate` intervals
 49: - [ ] Cache tags used for granular on-demand revalidation
 50: - [ ] Dynamic rendering only for truly dynamic content (user-specific, real-time)
 51: 
 52: ## Image Optimization
 53: 
 54: ### Using next/image
 55: - [ ] All images use `<Image>` component (not `<img>`)
 56: - [ ] Above-the-fold images have `priority={true}`
 57: - [ ] Images specify `width`/`height` or use `fill` with sized container
 58: - [ ] Appropriate `sizes` prop for responsive images
 59: - [ ] Remote image domains configured in `next.config.js`
 60: 
 61: ```tsx
 62: // ✅ Optimized image usage
 63: import Image from 'next/image';
 64: 
 65: <Image
 66:   src="/hero.jpg"
 67:   alt="Hero banner"
 68:   width={1200}
 69:   height={600}
 70:   priority // Above the fold
 71:   sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw"
 72: />
 73: ```
 74: 
 75: ## Bundle Optimization
 76: 
 77: ### Code Splitting
 78: - [ ] Dynamic imports for heavy components (`next/dynamic`)
 79: - [ ] Route-based code splitting (automatic with App Router)
 80: - [ ] Large libraries loaded conditionally
 81: 
 82: ```tsx
 83: import dynamic from 'next/dynamic';
 84: 
 85: const HeavyChart = dynamic(() => import('@/components/chart'), {
 86:   loading: () => <ChartSkeleton />,
 87:   ssr: false, // Client-only if uses browser APIs
 88: });
 89: ```
 90: 
 91: ### Tree Shaking
 92: - [ ] Named imports instead of default imports for large libraries
 93: - [ ] No barrel file re-exports that pull in entire modules
 94: - [ ] Unused dependencies removed from `package.json`
 95: 
 96: ```typescript
 97: // ❌ Imports entire library
 98: import _ from 'lodash';
 99: _.debounce(fn, 300);
100: 
101: // ✅ Named import — tree-shakeable
102: import debounce from 'lodash/debounce';
103: debounce(fn, 300);
104: ```
105: 
106: ## Font Optimization
107: 
108: ### Using next/font
109: - [ ] All fonts loaded through `next/font/google` or `next/font/local`
110: - [ ] Font subsets specified to reduce file size
111: - [ ] `display: 'swap'` for visible text during load
112: 
113: ```tsx
114: import { Inter } from 'next/font/google';
115: 
116: const inter = Inter({
117:   subsets: ['latin'],
118:   display: 'swap',
119: });
120: 
121: export default function RootLayout({ children }) {
122:   return (
123:     <html className={inter.className}>
124:       <body>{children}</body>
125:     </html>
126:   );
127: }
128: ```
129: 
130: ## Third-Party Script Optimization
131: 
132: ### Using next/script
133: - [ ] Analytics scripts use `strategy="afterInteractive"` or `"lazyOnload"`
134: - [ ] No render-blocking third-party scripts
135: - [ ] Critical scripts use `strategy="beforeInteractive"` only when necessary
136: 
137: ```tsx
138: import Script from 'next/script';
139: 
140: <Script
141:   src="https://analytics.example.com/script.js"
142:   strategy="lazyOnload" // Loads after page is idle
143: />
144: ```
145: 
146: ## Server-Side Performance
147: 
148: ### Database Queries
149: - [ ] Queries select only needed fields (no `SELECT *`)
150: - [ ] Pagination implemented for list endpoints
151: - [ ] Database connections pooled (PgBouncer, connection limits)
152: - [ ] No N+1 queries (use eager loading or batching)
153: 
154: ### API Route Performance
155: - [ ] Response headers include appropriate cache control
156: - [ ] Large responses use streaming
157: - [ ] API routes validate input early to fail fast
158: - [ ] Background jobs for long-running operations
159: 
160: ## Middleware Performance
161: - [ ] Middleware runs only on necessary routes (use `matcher`)
162: - [ ] Middleware logic is fast — no heavy computation
163: - [ ] No database queries in middleware (use Edge-compatible alternatives)
164: - [ ] Proper short-circuiting for early returns
165: 
166: ## Monitoring and Measurement
167: - [ ] Core Web Vitals tracked in production (Vercel Analytics, web-vitals library)
168: - [ ] Bundle size monitored in CI (`@next/bundle-analyzer`)
169: - [ ] Performance budgets defined for key pages
170: - [ ] Lighthouse CI running on pull requests
````

## File: nextjs/guides/nextjs-code-review/references/server-components.md
````markdown
  1: # Server Components and Client Components Guide
  2: 
  3: ## Component Boundary Rules
  4: 
  5: ### When to Use Server Components (Default)
  6: Server Components are the default in Next.js App Router. Use them when:
  7: - Fetching data from databases or APIs
  8: - Accessing server-side resources (file system, environment variables)
  9: - Rendering static content that doesn't need interactivity
 10: - Keeping sensitive logic (API keys, database queries) on the server
 11: - Reducing client-side JavaScript bundle size
 12: 
 13: ### When to Use Client Components ('use client')
 14: Add `'use client'` directive only when the component needs:
 15: - Event handlers (`onClick`, `onChange`, `onSubmit`)
 16: - React hooks (`useState`, `useEffect`, `useRef`, `useContext`)
 17: - Browser-only APIs (`window`, `document`, `localStorage`)
 18: - Third-party libraries that use React hooks or browser APIs
 19: 
 20: ## Boundary Placement Strategy
 21: 
 22: ### Push 'use client' Down the Tree
 23: The `'use client'` directive creates a boundary — everything imported by a Client Component becomes client-side code. Place boundaries as deep as possible.
 24: 
 25: ```tsx
 26: // ❌ Bad: Entire page is a Client Component
 27: 'use client';
 28: 
 29: export default function ProductPage({ params }) {
 30:   const [quantity, setQuantity] = useState(1);
 31:   const product = useProductQuery(params.id); // Client-side fetch
 32:   return (
 33:     <div>
 34:       <h1>{product.name}</h1>
 35:       <p>{product.description}</p>
 36:       <QuantitySelector value={quantity} onChange={setQuantity} />
 37:     </div>
 38:   );
 39: }
 40: 
 41: // ✅ Good: Only interactive part is a Client Component
 42: // page.tsx (Server Component)
 43: export default async function ProductPage({ params }) {
 44:   const { id } = await params;
 45:   const product = await getProduct(id); // Server-side fetch
 46:   return (
 47:     <div>
 48:       <h1>{product.name}</h1>
 49:       <p>{product.description}</p>
 50:       <QuantitySelector productId={product.id} />
 51:     </div>
 52:   );
 53: }
 54: 
 55: // quantity-selector.tsx (Client Component)
 56: 'use client';
 57: export function QuantitySelector({ productId }: { productId: string }) {
 58:   const [quantity, setQuantity] = useState(1);
 59:   return <input type="number" value={quantity} onChange={e => setQuantity(+e.target.value)} />;
 60: }
 61: ```
 62: 
 63: ## Data Passing Patterns
 64: 
 65: ### Server to Client: Props
 66: Pass serializable data from Server Components to Client Components via props.
 67: 
 68: ```tsx
 69: // Server Component
 70: export default async function Page() {
 71:   const user = await getUser(); // Fetched on server
 72:   return <UserCard user={user} />; // Passed as prop
 73: }
 74: 
 75: // Client Component
 76: 'use client';
 77: function UserCard({ user }: { user: User }) {
 78:   const [editing, setEditing] = useState(false);
 79:   return <div>{user.name}</div>;
 80: }
 81: ```
 82: 
 83: ### Server to Client: Children Pattern
 84: Pass Server Components as children to Client Components.
 85: 
 86: ```tsx
 87: // Client Component wrapper
 88: 'use client';
 89: function Accordion({ children }: { children: React.ReactNode }) {
 90:   const [open, setOpen] = useState(false);
 91:   return (
 92:     <div>
 93:       <button onClick={() => setOpen(!open)}>Toggle</button>
 94:       {open && children}
 95:     </div>
 96:   );
 97: }
 98: 
 99: // Server Component using client wrapper
100: export default async function FAQ() {
101:   const faqs = await getFAQs();
102:   return (
103:     <Accordion>
104:       {/* These remain Server Components */}
105:       {faqs.map(faq => <FAQItem key={faq.id} faq={faq} />)}
106:     </Accordion>
107:   );
108: }
109: ```
110: 
111: ## Common Mistakes
112: 
113: ### Importing Server-Only Code in Client Components
114: 
115: ```tsx
116: // ❌ Error: Server-only code imported in client
117: 'use client';
118: import { db } from '@/lib/db'; // Database client in client component!
119: 
120: // ✅ Fix: Use server-only package to prevent accidental imports
121: // lib/db.ts
122: import 'server-only';
123: import { PrismaClient } from '@prisma/client';
124: export const db = new PrismaClient();
125: ```
126: 
127: ### Serialization Errors
128: Client Components can only receive serializable props (no functions, Date objects, Maps, etc.).
129: 
130: ```tsx
131: // ❌ Error: Non-serializable prop
132: <ClientComponent
133:   onClick={() => console.log('click')} // Functions can't be serialized
134:   date={new Date()} // Date objects can't be serialized
135: />
136: 
137: // ✅ Fix: Serialize data, handle events client-side
138: <ClientComponent
139:   dateString={date.toISOString()} // Serializable string
140: />
141: ```
142: 
143: ### Unnecessary 'use client' on Components Without Interactivity
144: 
145: ```tsx
146: // ❌ Unnecessary: No hooks or event handlers
147: 'use client';
148: function Footer() {
149:   return <footer>© 2024 My App</footer>;
150: }
151: 
152: // ✅ Fix: Remove 'use client' — this is pure rendering
153: function Footer() {
154:   return <footer>© 2024 My App</footer>;
155: }
156: ```
157: 
158: ## Third-Party Library Integration
159: 
160: ### Context Providers
161: Wrap context providers in a Client Component at the layout level.
162: 
163: ```tsx
164: // app/providers.tsx
165: 'use client';
166: 
167: import { ThemeProvider } from 'next-themes';
168: import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
169: 
170: const queryClient = new QueryClient();
171: 
172: export function Providers({ children }: { children: React.ReactNode }) {
173:   return (
174:     <QueryClientProvider client={queryClient}>
175:       <ThemeProvider attribute="class" defaultTheme="system">
176:         {children}
177:       </ThemeProvider>
178:     </QueryClientProvider>
179:   );
180: }
181: 
182: // app/layout.tsx (Server Component)
183: import { Providers } from './providers';
184: 
185: export default function RootLayout({ children }: { children: React.ReactNode }) {
186:   return (
187:     <html>
188:       <body>
189:         <Providers>{children}</Providers>
190:       </body>
191:     </html>
192:   );
193: }
194: ```
195: 
196: ## Review Checklist for Component Boundaries
197: 
198: - [ ] `'use client'` is only on components that need interactivity
199: - [ ] `'use client'` is as deep in the component tree as possible
200: - [ ] Server Components don't import client-only modules
201: - [ ] Client Components don't import `server-only` modules
202: - [ ] Props passed from Server to Client Components are serializable
203: - [ ] Context providers are wrapped in a dedicated Client Component
204: - [ ] Data fetching happens in Server Components, not Client Components
205: - [ ] Sensitive data (API keys, secrets) stays in Server Components only
206: - [ ] Third-party libraries that use hooks are wrapped in Client Components
````

## File: nextjs/guides/nextjs-code-review/GUIDE.md
````markdown
  1: ---
  2: name: nextjs-code-review
  3: description: Provides comprehensive code review capability for Next.js applications, validates Server Components, Client Components, Server Actions, caching strategies, metadata, API routes, middleware, and performance patterns. Use when reviewing Next.js App Router code changes, before merging pull requests, after implementing new features, or for architecture validation. Triggers on "review Next.js code", "Next.js code review", "check my Next.js app".
  4: allowed-tools: Read, Edit, Grep, Glob, Bash
  5: ---
  6: 
  7: > **Master router scope:** Use the master version gate before applying examples. Existing project configuration, security requirements and installed framework APIs take precedence over source-era defaults. External reviewer agents are optional; perform the review directly when unavailable.
  8: 
  9: 
 10: # Next.js Code Review
 11: 
 12: ## Overview
 13: 
 14: Evaluates Next.js App Router code against best practices for Server Components, Client Components, Server Actions, caching strategies, and production-readiness criteria. Produces actionable findings categorized by severity with concrete code examples. Delegates to `typescript-software-architect-review` agent for architectural analysis.
 15: 
 16: ## When to Use
 17: 
 18: - Reviewing Next.js pages, layouts, and route segments before merging
 19: - Validating Server Component vs Client Component boundaries
 20: - Checking Server Actions for security and correctness
 21: - Reviewing data fetching patterns (fetch, cache, revalidation)
 22: - Evaluating caching strategies (static generation, ISR, dynamic rendering)
 23: - Assessing middleware implementations (authentication, redirects, rewrites)
 24: - Reviewing API route handlers for proper request/response handling
 25: - Validating metadata configuration for SEO
 26: - Checking loading, error, and not-found page implementations
 27: - After implementing new Next.js features or migrating from Pages Router
 28: 
 29: ## Instructions
 30: 
 31: 1. **Identify Scope**: Determine which Next.js route segments and components are under review. Use `glob` to discover `page.tsx`, `layout.tsx`, `loading.tsx`, `error.tsx`, `route.ts`, and `middleware.ts` files.
 32: 
 33: 2. **Analyze Component Boundaries**: Verify proper Server Component / Client Component separation. Check that `'use client'` is placed only where necessary and as deep in the component tree as possible. Ensure Server Components don't import client-only modules.
 34: 
 35: 3. **Review Data Fetching**: Validate fetch patterns — check for proper `cache` and `revalidate` options, parallel data fetching with `Promise.all`, and avoidance of request waterfalls. Verify that server-side data fetching doesn't expose sensitive data to the client.
 36: 
 37: 4. **Evaluate Caching Strategy**: Review static vs dynamic rendering decisions. Check `generateStaticParams` usage for static generation, `revalidatePath`/`revalidateTag` for on-demand revalidation, and proper cache headers for API routes.
 38: 
 39: 5. **Assess Server Actions**: Review form actions for proper validation (both client and server-side), error handling, optimistic updates with `useOptimistic`, and security (ensure actions don't expose sensitive operations without authorization).
 40: 
 41: 6. **Check Middleware**: Review middleware for proper request matching, authentication/authorization logic, response modification, and performance impact. Verify it runs only on necessary routes.
 42: 
 43: 7. **Review Metadata & SEO**: Check `generateMetadata` functions, Open Graph tags, structured data, `robots.txt`, and `sitemap.xml` configurations. Verify dynamic metadata is properly implemented for pages with variable content.
 44: 
 45: 8. **Validate Findings**: Before finalizing, verify each issue by checking the actual code context. Confirm the pattern violation exists, ensure the suggested fix is applicable to the codebase, and remove any false positives.
 46: 
 47: 9. **Produce Review Report**: Generate a structured report with severity-classified findings (Critical, Warning, Suggestion), positive observations, and prioritized recommendations with code examples.
 48: 
 49: ## Examples
 50: 
 51: ### Example 1: Server/Client Component Boundaries
 52: 
 53: ```tsx
 54: // ❌ Bad: Entire page marked as client when only a button needs interactivity
 55: 'use client';
 56: 
 57: export default async function ProductPage({ params }: { params: { id: string } }) {
 58:   const product = await fetch(`/api/products/${params.id}`);
 59:   return (
 60:     <div>
 61:       <h1>{product.name}</h1>
 62:       <p>{product.description}</p>
 63:       <button onClick={() => addToCart(product.id)}>Add to Cart</button>
 64:     </div>
 65:   );
 66: }
 67: 
 68: // ✅ Good: Server Component with isolated Client Component
 69: // app/products/[id]/page.tsx (Server Component)
 70: import { AddToCartButton } from './add-to-cart-button';
 71: 
 72: export default async function ProductPage({ params }: { params: Promise<{ id: string }> }) {
 73:   const { id } = await params;
 74:   const product = await getProduct(id);
 75: 
 76:   return (
 77:     <div>
 78:       <h1>{product.name}</h1>
 79:       <p>{product.description}</p>
 80:       <AddToCartButton productId={product.id} />
 81:     </div>
 82:   );
 83: }
 84: 
 85: // app/products/[id]/add-to-cart-button.tsx (Client Component)
 86: 'use client';
 87: 
 88: export function AddToCartButton({ productId }: { productId: string }) {
 89:   return <button onClick={() => addToCart(productId)}>Add to Cart</button>;
 90: }
 91: ```
 92: 
 93: ### Example 2: Data Fetching Patterns
 94: 
 95: ```tsx
 96: // ❌ Bad: Sequential data fetching creates waterfall
 97: export default async function DashboardPage() {
 98:   const user = await getUser();
 99:   const orders = await getOrders(user.id);
100:   const analytics = await getAnalytics(user.id);
101:   return <Dashboard user={user} orders={orders} analytics={analytics} />;
102: }
103: 
104: // ✅ Good: Parallel data fetching with proper Suspense boundaries
105: export default async function DashboardPage() {
106:   const user = await getUser();
107:   const [orders, analytics] = await Promise.all([
108:     getOrders(user.id),
109:     getAnalytics(user.id),
110:   ]);
111:   return <Dashboard user={user} orders={orders} analytics={analytics} />;
112: }
113: 
114: // ✅ Even better: Streaming with Suspense for independent sections
115: export default async function DashboardPage() {
116:   const user = await getUser();
117:   return (
118:     <div>
119:       <UserHeader user={user} />
120:       <Suspense fallback={<OrdersSkeleton />}>
121:         <OrdersSection userId={user.id} />
122:       </Suspense>
123:       <Suspense fallback={<AnalyticsSkeleton />}>
124:         <AnalyticsSection userId={user.id} />
125:       </Suspense>
126:     </div>
127:   );
128: }
129: ```
130: 
131: ### Example 3: Server Actions Security
132: 
133: ```tsx
134: // ❌ Bad: Server Action without validation or authorization
135: 'use server';
136: 
137: export async function deleteUser(id: string) {
138:   await db.user.delete({ where: { id } });
139: }
140: 
141: // ✅ Good: Server Action with validation, authorization, and error handling
142: 'use server';
143: 
144: import { z } from 'zod';
145: import { auth } from '@/lib/auth';
146: import { revalidatePath } from 'next/cache';
147: 
148: const deleteUserSchema = z.object({ id: z.string().uuid() });
149: 
150: export async function deleteUser(rawData: { id: string }) {
151:   const session = await auth();
152:   if (!session || session.user.role !== 'admin') {
153:     throw new Error('Unauthorized');
154:   }
155: 
156:   const { id } = deleteUserSchema.parse(rawData);
157:   await db.user.delete({ where: { id } });
158:   revalidatePath('/admin/users');
159: }
160: ```
161: 
162: ### Example 4: Caching and Revalidation
163: 
164: ```tsx
165: // ❌ Bad: No cache control, fetches on every request
166: export default async function BlogPage() {
167:   const posts = await fetch('https://api.example.com/posts').then(r => r.json());
168:   return <PostList posts={posts} />;
169: }
170: 
171: // ✅ Good: Explicit caching with time-based revalidation
172: export default async function BlogPage() {
173:   const posts = await fetch('https://api.example.com/posts', {
174:     next: { revalidate: 3600, tags: ['blog-posts'] },
175:   }).then(r => r.json());
176:   return <PostList posts={posts} />;
177: }
178: 
179: // Revalidation in Server Action
180: 'use server';
181: export async function publishPost(data: FormData) {
182:   await db.post.create({ data: parseFormData(data) });
183:   revalidateTag('blog-posts');
184: }
185: ```
186: 
187: ### Example 5: Middleware Review
188: 
189: ```typescript
190: // ❌ Bad: Middleware runs on all routes including static assets
191: import { NextResponse } from 'next/server';
192: 
193: export function middleware(request: NextRequest) {
194:   const session = request.cookies.get('session');
195:   if (!session) {
196:     return NextResponse.redirect(new URL('/login', request.url));
197:   }
198: }
199: // Missing config.matcher
200: 
201: // ✅ Good: Scoped middleware with proper matcher
202: import { NextResponse } from 'next/server';
203: import type { NextRequest } from 'next/server';
204: 
205: export function middleware(request: NextRequest) {
206:   const session = request.cookies.get('session');
207:   if (!session) {
208:     return NextResponse.redirect(new URL('/login', request.url));
209:   }
210:   return NextResponse.next();
211: }
212: 
213: export const config = {
214:   matcher: ['/dashboard/:path*', '/api/protected/:path*'],
215: };
216: ```
217: 
218: ## Review Output Format
219: 
220: Structure all code review findings as follows:
221: 
222: ### 1. Summary
223: Brief overview with an overall quality score (1-10) and key observations.
224: 
225: ### 2. Critical Issues (Must Fix)
226: Issues causing security vulnerabilities, data exposure, or broken functionality.
227: 
228: ### 3. Warnings (Should Fix)
229: Issues that violate best practices, cause performance problems, or reduce maintainability.
230: 
231: ### 4. Suggestions (Consider Improving)
232: Improvements for code organization, performance, or developer experience.
233: 
234: ### 5. Positive Observations
235: Well-implemented patterns and good practices to acknowledge.
236: 
237: ### 6. Recommendations
238: Prioritized next steps with code examples for the most impactful improvements.
239: 
240: ## Best Practices
241: 
242: - Keep `'use client'` boundaries as deep in the tree as possible
243: - Fetch data in Server Components — avoid client-side fetching for initial data
244: - Use parallel data fetching (`Promise.all`) to avoid request waterfalls
245: - Implement proper loading, error, and not-found states for every route segment
246: - Validate all Server Action inputs with Zod or similar libraries
247: - Use `revalidatePath`/`revalidateTag` instead of time-based revalidation when possible
248: - Scope middleware to specific routes with `config.matcher`
249: - Implement `generateMetadata` for dynamic pages with variable content
250: - Use `generateStaticParams` for static pages with known parameters
251: - Avoid importing server-only code in Client Components — use the `server-only` package
252: 
253: ## Constraints and Warnings
254: 
255: - This skill targets Next.js App Router — Pages Router patterns may differ significantly
256: - Respect the project's Next.js version — some features are version-specific
257: - Do not suggest migrating from Pages Router to App Router unless explicitly requested
258: - Caching behavior differs between development and production — validate in production builds
259: - Server Actions must never expose sensitive operations without proper authentication checks
260: - Focus on high-confidence issues — avoid false positives on style preferences
261: 
262: ## References
263: 
264: See the `references/` directory for detailed review checklists and pattern documentation:
265: - `references/app-router-patterns.md` — App Router best practices and patterns
266: - `references/server-components.md` — Server Component and Client Component boundary guide
267: - `references/performance.md` — Next.js performance optimization checklist
````

## File: nextjs/guides/nextjs-data-fetching/references/caching-strategies.md
````markdown
  1: # Caching and Revalidation Strategies
  2: 
  3: ## Time-based Revalidation (ISR)
  4: 
  5: Use time-based revalidation when stale data is acceptable for a bounded period.
  6: 
  7: ```tsx
  8: async function getPosts() {
  9:   const res = await fetch('https://api.example.com/posts', {
 10:     next: {
 11:       revalidate: 60,
 12:     },
 13:   });
 14:   return res.json();
 15: }
 16: ```
 17: 
 18: Choose the revalidation interval based on how often the data changes.
 19: 
 20: ## On-Demand Revalidation
 21: 
 22: Use Route Handlers or Server Actions with `revalidateTag()` or `revalidatePath()` when data should refresh immediately after a write.
 23: 
 24: ```tsx
 25: // app/api/revalidate/route.ts
 26: import { revalidateTag } from 'next/cache';
 27: import { NextRequest } from 'next/server';
 28: 
 29: export async function POST(request: NextRequest) {
 30:   const tag = request.nextUrl.searchParams.get('tag');
 31: 
 32:   if (tag) {
 33:     revalidateTag(tag);
 34:     return Response.json({ revalidated: true });
 35:   }
 36: 
 37:   return Response.json({ revalidated: false }, { status: 400 });
 38: }
 39: ```
 40: 
 41: Keep invalidation tags stable and descriptive so read and write paths stay coordinated.
 42: 
 43: ## Tag Cached Data for Selective Invalidation
 44: 
 45: Attach cache tags when the same data source is read in multiple places.
 46: 
 47: ```tsx
 48: async function getPosts() {
 49:   const res = await fetch('https://api.example.com/posts', {
 50:     next: {
 51:       tags: ['posts'],
 52:       revalidate: 3600,
 53:     },
 54:   });
 55:   return res.json();
 56: }
 57: ```
 58: 
 59: Use a small set of predictable tags instead of dynamically generating unnecessary tag variants.
 60: 
 61: ## Opt Out of Caching
 62: 
 63: Disable caching for highly dynamic or user-specific data.
 64: 
 65: ```tsx
 66: async function getRealTimeData() {
 67:   const res = await fetch('https://api.example.com/data', {
 68:     cache: 'no-store',
 69:   });
 70:   return res.json();
 71: }
 72: 
 73: export const dynamic = 'force-dynamic';
 74: ```
 75: 
 76: Use `no-store` intentionally because it trades performance for freshness.
 77: 
 78: ## Cache Selection Checklist
 79: 
 80: - Use ISR when the page can tolerate bounded staleness.
 81: - Use tags when a mutation needs to refresh multiple consumers.
 82: - Use `no-store` for real-time, user-specific, or security-sensitive responses.
 83: - Avoid sharing cache entries across different user contexts.
 84: 
 85: ## Example: Blog Page with ISR
 86: 
 87: **Input:** Create a blog page that fetches posts and updates every hour.
 88: 
 89: ```tsx
 90: // app/blog/page.tsx
 91: async function getPosts() {
 92:   const res = await fetch('https://api.example.com/posts', {
 93:     next: { revalidate: 3600 },
 94:   });
 95:   return res.json();
 96: }
 97: 
 98: export default async function BlogPage() {
 99:   const posts = await getPosts();
100:   return (
101:     <main>
102:       <h1>Blog Posts</h1>
103:       {posts.map((post) => (
104:         <article key={post.id}>
105:           <h2>{post.title}</h2>
106:           <p>{post.excerpt}</p>
107:         </article>
108:       ))}
109:     </main>
110:   );
111: }
112: ```
113: 
114: **Output:** The page is cached and revalidated every hour.
````

## File: nextjs/guides/nextjs-data-fetching/references/client-fetching.md
````markdown
  1: # Client-Side Data Fetching
  2: 
  3: Use client-side libraries when the component needs browser-driven refresh, optimistic interactions, or local cache coordination.
  4: 
  5: ## SWR Integration
  6: 
  7: Choose SWR for lightweight refresh and revalidation behavior.
  8: 
  9: Install with `npm install swr`.
 10: 
 11: ```tsx
 12: 'use client';
 13: 
 14: import useSWR from 'swr';
 15: 
 16: const fetcher = (url: string) => fetch(url).then((r) => r.json());
 17: 
 18: export function Posts() {
 19:   const { data, error, isLoading } = useSWR('/api/posts', fetcher, {
 20:     refreshInterval: 5000,
 21:     revalidateOnFocus: true,
 22:   });
 23: 
 24:   if (isLoading) return <div>Loading...</div>;
 25:   if (error) return <div>Failed to load posts</div>;
 26: 
 27:   return (
 28:     <ul>
 29:       {data.map((post: any) => (
 30:         <li key={post.id}>{post.title}</li>
 31:       ))}
 32:     </ul>
 33:   );
 34: }
 35: ```
 36: 
 37: Use SWR when the data model is simple and the main need is background refresh.
 38: 
 39: ## React Query Integration
 40: 
 41: Choose React Query when you need structured query keys, richer cache invalidation, or advanced mutation flows.
 42: 
 43: Install with `npm install @tanstack/react-query`.
 44: 
 45: ```tsx
 46: // app/providers.tsx
 47: 'use client';
 48: 
 49: import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
 50: import { useState } from 'react';
 51: 
 52: export function Providers({ children }: { children: React.ReactNode }) {
 53:   const [queryClient] = useState(
 54:     () =>
 55:       new QueryClient({
 56:         defaultOptions: {
 57:           queries: {
 58:             staleTime: 60 * 1000,
 59:             refetchOnWindowFocus: false,
 60:           },
 61:         },
 62:       }),
 63:   );
 64: 
 65:   return <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>;
 66: }
 67: ```
 68: 
 69: ```tsx
 70: 'use client';
 71: 
 72: import { useQuery } from '@tanstack/react-query';
 73: 
 74: export function Posts() {
 75:   const { data, error, isLoading } = useQuery({
 76:     queryKey: ['posts'],
 77:     queryFn: async () => {
 78:       const res = await fetch('/api/posts');
 79:       if (!res.ok) throw new Error('Failed to fetch');
 80:       return res.json();
 81:     },
 82:   });
 83: 
 84:   if (isLoading) return <div>Loading...</div>;
 85:   if (error) return <div>Error: {error.message}</div>;
 86: 
 87:   return (
 88:     <ul>
 89:       {data.map((post: any) => (
 90:         <li key={post.id}>{post.title}</li>
 91:       ))}
 92:     </ul>
 93:   );
 94: }
 95: ```
 96: 
 97: For hydration, optimistic updates, infinite queries, and invalidation strategies, see [react-query.md](react-query.md).
 98: 
 99: ## Library Selection Guide
100: 
101: Prefer SWR when you need:
102: 
103: - Lightweight polling or refresh
104: - Minimal setup
105: - Simple cache behavior
106: 
107: Prefer React Query when you need:
108: 
109: - Query hydration from the server
110: - Rich mutation workflows
111: - Centralized invalidation rules
112: - Infinite or dependent queries
113: 
114: ## Example: Real-Time Data with SWR
115: 
116: **Input:** Display live cryptocurrency prices that update every 5 seconds.
117: 
118: ```tsx
119: // app/crypto/PriceTicker.tsx
120: 'use client';
121: 
122: import useSWR from 'swr';
123: 
124: const fetcher = (url: string) => fetch(url).then((r) => r.json());
125: 
126: export function PriceTicker() {
127:   const { data, error } = useSWR('/api/crypto/prices', fetcher, {
128:     refreshInterval: 5000,
129:     revalidateOnFocus: true,
130:   });
131: 
132:   if (error) return <div>Failed to load prices</div>;
133:   if (!data) return <div>Loading...</div>;
134: 
135:   return (
136:     <div className="ticker">
137:       <span>BTC: ${data.bitcoin}</span>
138:       <span>ETH: ${data.ethereum}</span>
139:     </div>
140:   );
141: }
142: ```
143: 
144: **Output:** The component refreshes automatically while preserving a simple API.
````

## File: nextjs/guides/nextjs-data-fetching/references/data-fetching.md
````markdown
  1: # Data Fetching Patterns
  2: 
  3: ## Server Component Fetching (Default)
  4: 
  5: Fetch directly in async Server Components when the data is needed for the first render and no browser-only state is required.
  6: 
  7: ```tsx
  8: async function getPosts() {
  9:   const res = await fetch('https://api.example.com/posts');
 10:   if (!res.ok) throw new Error('Failed to fetch posts');
 11:   return res.json();
 12: }
 13: 
 14: export default async function PostsPage() {
 15:   const posts = await getPosts();
 16: 
 17:   return (
 18:     <ul>
 19:       {posts.map((post) => (
 20:         <li key={post.id}>{post.title}</li>
 21:       ))}
 22:     </ul>
 23:   );
 24: }
 25: ```
 26: 
 27: Use this as the baseline approach for content pages, dashboards, and route-level data requirements.
 28: 
 29: ## Parallel Data Fetching
 30: 
 31: Fetch multiple independent resources in parallel to reduce total waiting time.
 32: 
 33: ```tsx
 34: async function getDashboardData() {
 35:   const [user, posts, analytics] = await Promise.all([
 36:     fetch('/api/user').then((r) => r.json()),
 37:     fetch('/api/posts').then((r) => r.json()),
 38:     fetch('/api/analytics').then((r) => r.json()),
 39:   ]);
 40: 
 41:   return { user, posts, analytics };
 42: }
 43: 
 44: export default async function DashboardPage() {
 45:   const { user, posts, analytics } = await getDashboardData();
 46:   // Render dashboard
 47: }
 48: ```
 49: 
 50: Use this pattern whenever requests do not depend on one another.
 51: 
 52: ## Sequential Data Fetching (When Dependencies Exist)
 53: 
 54: Fetch sequentially only when a later request requires data from an earlier one.
 55: 
 56: ```tsx
 57: async function getUserPosts(userId: string) {
 58:   const user = await fetch(`/api/users/${userId}`).then((r) => r.json());
 59:   const posts = await fetch(`/api/users/${userId}/posts`).then((r) => r.json());
 60: 
 61:   return { user, posts };
 62: }
 63: ```
 64: 
 65: Document the dependency explicitly so the slower path is intentional.
 66: 
 67: ## Pattern Selection
 68: 
 69: Use this checklist when choosing the fetch shape:
 70: 
 71: - Start with a Server Component when the page can render from server data alone.
 72: - Use `Promise.all()` for unrelated requests.
 73: - Keep sequential requests only for real dependencies.
 74: - Split large pages into smaller async components when separate Suspense boundaries improve UX.
 75: 
 76: ## Example: Dashboard with Parallel Requests
 77: 
 78: **Input:** Build a dashboard showing user profile, stats, and recent activity.
 79: 
 80: ```tsx
 81: // app/dashboard/page.tsx
 82: async function getDashboardData() {
 83:   const [user, stats, activity] = await Promise.all([
 84:     fetch('/api/user').then((r) => r.json()),
 85:     fetch('/api/stats').then((r) => r.json()),
 86:     fetch('/api/activity').then((r) => r.json()),
 87:   ]);
 88:   return { user, stats, activity };
 89: }
 90: 
 91: export default async function DashboardPage() {
 92:   const { user, stats, activity } = await getDashboardData();
 93:   return (
 94:     <div className="dashboard">
 95:       <UserProfile user={user} />
 96:       <StatsCards stats={stats} />
 97:       <ActivityFeed activity={activity} />
 98:     </div>
 99:   );
100: }
101: ```
102: 
103: **Output:** All requests execute concurrently, reducing total load time.
````

## File: nextjs/guides/nextjs-data-fetching/references/error-boundaries.md
````markdown
  1: # Error Boundaries Reference
  2: 
  3: Full ErrorBoundary implementations for Next.js data fetching error handling.
  4: 
  5: ## Basic ErrorBoundary
  6: 
  7: ```tsx
  8: // app/components/ErrorBoundary.tsx
  9: 'use client';
 10: 
 11: import { Component, ReactNode } from 'react';
 12: 
 13: interface Props {
 14:   children: ReactNode;
 15:   fallback: ReactNode;
 16: }
 17: 
 18: interface State {
 19:   hasError: boolean;
 20: }
 21: 
 22: export class ErrorBoundary extends Component<Props, State> {
 23:   constructor(props: Props) {
 24:     super(props);
 25:     this.state = { hasError: false };
 26:   }
 27: 
 28:   static getDerivedStateFromError(): State {
 29:     return { hasError: true };
 30:   }
 31: 
 32:   componentDidCatch(error: Error, errorInfo: React.ErrorInfo) {
 33:     console.error('Error caught by boundary:', error, errorInfo);
 34:   }
 35: 
 36:   render() {
 37:     if (this.state.hasError) {
 38:       return this.props.fallback;
 39:     }
 40:     return this.props.children;
 41:   }
 42: }
 43: ```
 44: 
 45: ## ErrorBoundary with Reset
 46: 
 47: Allows the user to retry after an error:
 48: 
 49: ```tsx
 50: // app/components/ErrorBoundary.tsx
 51: 'use client';
 52: 
 53: import { Component, ReactNode } from 'react';
 54: 
 55: interface Props {
 56:   children: ReactNode;
 57:   fallback: (props: { reset: () => void }) => ReactNode;
 58: }
 59: 
 60: interface State {
 61:   hasError: boolean;
 62: }
 63: 
 64: export class ErrorBoundary extends Component<Props, State> {
 65:   state = { hasError: false };
 66: 
 67:   static getDerivedStateFromError(): State {
 68:     return { hasError: true };
 69:   }
 70: 
 71:   reset = () => {
 72:     this.setState({ hasError: false });
 73:   };
 74: 
 75:   render() {
 76:     if (this.state.hasError) {
 77:       return this.props.fallback({ reset: this.reset });
 78:     }
 79:     return this.props.children;
 80:   }
 81: }
 82: ```
 83: 
 84: ## Usage with Data Fetching
 85: 
 86: ```tsx
 87: // app/posts/page.tsx
 88: import { ErrorBoundary } from '../components/ErrorBoundary';
 89: import { Posts } from './Posts';
 90: import { PostsError } from './PostsError';
 91: 
 92: export default function PostsPage() {
 93:   return (
 94:     <ErrorBoundary fallback={<PostsError />}>
 95:       <Posts />
 96:     </ErrorBoundary>
 97:   );
 98: }
 99: ```
100: 
101: ## Using ErrorBoundary with SWR/React Query
102: 
103: ```tsx
104: // app/components/SWRBoundary.tsx
105: 'use client';
106: 
107: import { ReactNode } from 'react';
108: 
109: interface Props {
110:   children: ReactNode;
111:   fallback?: ReactNode;
112: }
113: 
114: export function SWRBoundary({ children, fallback = <div>Error loading data</div> }: Props) {
115:   return <>{children}</>; // Wrap in parent ErrorBoundary in page component
116: }
117: ```
````

## File: nextjs/guides/nextjs-data-fetching/references/error-loading-states.md
````markdown
  1: # Error and Loading States
  2: 
  3: Treat loading and failure handling as part of the fetch architecture. Use boundaries and route-level files to keep degraded states predictable.
  4: 
  5: ## Creating Error Boundaries
  6: 
  7: Use an Error Boundary for client-side failures that should render a fallback instead of crashing the page.
  8: 
  9: ```tsx
 10: // app/components/ErrorBoundary.tsx
 11: 'use client';
 12: 
 13: import { Component, ReactNode } from 'react';
 14: 
 15: interface Props {
 16:   children: ReactNode;
 17:   fallback: ReactNode;
 18: }
 19: 
 20: interface State {
 21:   hasError: boolean;
 22: }
 23: 
 24: export class ErrorBoundary extends Component<Props, State> {
 25:   constructor(props: Props) {
 26:     super(props);
 27:     this.state = { hasError: false };
 28:   }
 29: 
 30:   static getDerivedStateFromError(): State {
 31:     return { hasError: true };
 32:   }
 33: 
 34:   componentDidCatch(error: Error, errorInfo: React.ErrorInfo) {
 35:     console.error('Error caught by boundary:', error, errorInfo);
 36:   }
 37: 
 38:   render() {
 39:     if (this.state.hasError) {
 40:       return this.props.fallback;
 41:     }
 42: 
 43:     return this.props.children;
 44:   }
 45: }
 46: ```
 47: 
 48: ## Using Error Boundaries with Data Fetching
 49: 
 50: Wrap interactive or client-driven fetch flows in a fallback UI.
 51: 
 52: ```tsx
 53: // app/posts/page.tsx
 54: import { ErrorBoundary } from '../components/ErrorBoundary';
 55: import { Posts } from './Posts';
 56: import { PostsError } from './PostsError';
 57: 
 58: export default function PostsPage() {
 59:   return (
 60:     <ErrorBoundary fallback={<PostsError />}>
 61:       <Posts />
 62:     </ErrorBoundary>
 63:   );
 64: }
 65: ```
 66: 
 67: ## Error Boundary with Reset
 68: 
 69: Add a reset path when the user should be able to retry without leaving the page.
 70: 
 71: ```tsx
 72: 'use client';
 73: 
 74: import { Component, ReactNode } from 'react';
 75: 
 76: interface Props {
 77:   children: ReactNode;
 78:   fallback: (props: { reset: () => void }) => ReactNode;
 79: }
 80: 
 81: interface State {
 82:   hasError: boolean;
 83: }
 84: 
 85: export class ErrorBoundary extends Component<Props, State> {
 86:   state = { hasError: false };
 87: 
 88:   static getDerivedStateFromError(): State {
 89:     return { hasError: true };
 90:   }
 91: 
 92:   reset = () => {
 93:     this.setState({ hasError: false });
 94:   };
 95: 
 96:   render() {
 97:     if (this.state.hasError) {
 98:       return this.props.fallback({ reset: this.reset });
 99:     }
100: 
101:     return this.props.children;
102:   }
103: }
104: ```
105: 
106: ## Loading.tsx Pattern
107: 
108: Use `loading.tsx` for route-level loading UI that integrates with Suspense.
109: 
110: ```tsx
111: // app/posts/loading.tsx
112: export default function PostsLoading() {
113:   return (
114:     <div className="space-y-4">
115:       {[...Array(5)].map((_, i) => (
116:         <div key={i} className="h-16 bg-gray-200 animate-pulse rounded" />
117:       ))}
118:     </div>
119:   );
120: }
121: ```
122: 
123: ## Suspense Boundaries
124: 
125: Use smaller Suspense boundaries when different areas of the page can load independently.
126: 
127: ```tsx
128: // app/posts/page.tsx
129: import { Suspense } from 'react';
130: import { PostsList } from './PostsList';
131: import { PostsSkeleton } from './PostsSkeleton';
132: import { PopularPosts } from './PopularPosts';
133: 
134: export default function PostsPage() {
135:   return (
136:     <div>
137:       <h1>Posts</h1>
138: 
139:       <Suspense fallback={<PostsSkeleton />}>
140:         <PostsList />
141:       </Suspense>
142: 
143:       <Suspense fallback={<div>Loading popular...</div>}>
144:         <PopularPosts />
145:       </Suspense>
146:     </div>
147:   );
148: }
149: ```
150: 
151: ## Selection Guide
152: 
153: - Use `loading.tsx` for route-level pending states.
154: - Use Suspense boundaries to stream independent sections.
155: - Use Error Boundaries for recoverable UI failures.
156: - Add retry affordances when the user can recover without navigation.
````

## File: nextjs/guides/nextjs-data-fetching/references/react-query.md
````markdown
  1: # React Query Advanced Patterns
  2: 
  3: ## Table of Contents
  4: 
  5: 1. [Prefetching and Hydration](#prefetching-and-hydration)
  6: 2. [Mutations and Optimistic Updates](#mutations-and-optimistic-updates)
  7: 3. [Infinite Queries](#infinite-queries)
  8: 4. [Parallel Queries](#parallel-queries)
  9: 5. [Dependent Queries](#dependent-queries)
 10: 6. [Query Invalidation](#query-invalidation)
 11: 
 12: ## Prefetching and Hydration
 13: 
 14: ### Server-Side Prefetching
 15: 
 16: Prefetch data on server for immediate hydration:
 17: 
 18: ```tsx
 19: // app/posts/page.tsx
 20: import {
 21:   dehydrate,
 22:   HydrationBoundary,
 23:   QueryClient,
 24: } from '@tanstack/react-query';
 25: import { Posts } from './Posts';
 26: 
 27: export default async function PostsPage() {
 28:   const queryClient = new QueryClient();
 29: 
 30:   await queryClient.prefetchQuery({
 31:     queryKey: ['posts'],
 32:     queryFn: async () => {
 33:       const res = await fetch('https://api.example.com/posts');
 34:       return res.json();
 35:     },
 36:   });
 37: 
 38:   return (
 39:     <HydrationBoundary state={dehydrate(queryClient)}>
 40:       <Posts />
 41:     </HydrationBoundary>
 42:   );
 43: }
 44: ```
 45: 
 46: ```tsx
 47: // app/posts/Posts.tsx
 48: 'use client';
 49: 
 50: import { useQuery } from '@tanstack/react-query';
 51: 
 52: export function Posts() {
 53:   const { data: posts } = useQuery({
 54:     queryKey: ['posts'],
 55:     queryFn: async () => {
 56:       const res = await fetch('https://api.example.com/posts');
 57:       return res.json();
 58:     },
 59:   });
 60: 
 61:   return (
 62:     <ul>
 63:       {posts?.map((post: any) => (
 64:         <li key={post.id}>{post.title}</li>
 65:       ))}
 66:     </ul>
 67:   );
 68: }
 69: ```
 70: 
 71: ## Mutations and Optimistic Updates
 72: 
 73: ### Basic Mutation
 74: 
 75: ```tsx
 76: 'use client';
 77: 
 78: import { useMutation, useQueryClient } from '@tanstack/react-query';
 79: 
 80: export function CreatePost() {
 81:   const queryClient = useQueryClient();
 82: 
 83:   const mutation = useMutation({
 84:     mutationFn: async (newPost: { title: string; content: string }) => {
 85:       const res = await fetch('/api/posts', {
 86:         method: 'POST',
 87:         headers: { 'Content-Type': 'application/json' },
 88:         body: JSON.stringify(newPost),
 89:       });
 90:       return res.json();
 91:     },
 92:     onSuccess: () => {
 93:       // Invalidate and refetch
 94:       queryClient.invalidateQueries({ queryKey: ['posts'] });
 95:     },
 96:   });
 97: 
 98:   return (
 99:     <button
100:       onClick={() =>
101:         mutation.mutate({ title: 'New Post', content: 'Content here' })
102:       }
103:       disabled={mutation.isPending}
104:     >
105:       {mutation.isPending ? 'Creating...' : 'Create Post'}
106:     </button>
107:   );
108: }
109: ```
110: 
111: ### Optimistic Updates
112: 
113: ```tsx
114: 'use client';
115: 
116: import { useMutation, useQueryClient } from '@tanstack/react-query';
117: 
118: interface Post {
119:   id: string;
120:   title: string;
121:   content: string;
122: }
123: 
124: export function LikePost({ postId }: { postId: string }) {
125:   const queryClient = useQueryClient();
126: 
127:   const mutation = useMutation({
128:     mutationFn: async () => {
129:       const res = await fetch(`/api/posts/${postId}/like`, {
130:         method: 'POST',
131:       });
132:       return res.json();
133:     },
134:     onMutate: async () => {
135:       // Cancel outgoing refetches
136:       await queryClient.cancelQueries({ queryKey: ['posts', postId] });
137: 
138:       // Snapshot previous value
139:       const previousPost = queryClient.getQueryData<Post>(['posts', postId]);
140: 
141:       // Optimistically update
142:       queryClient.setQueryData(['posts', postId], (old: Post | undefined) =>
143:         old ? { ...old, likes: old.likes + 1 } : old
144:       );
145: 
146:       return { previousPost };
147:     },
148:     onError: (err, variables, context) => {
149:       // Rollback on error
150:       if (context?.previousPost) {
151:         queryClient.setQueryData(['posts', postId], context.previousPost);
152:       }
153:     },
154:     onSettled: () => {
155:       // Always refetch after error or success
156:       queryClient.invalidateQueries({ queryKey: ['posts', postId] });
157:     },
158:   });
159: 
160:   return (
161:     <button onClick={() => mutation.mutate()} disabled={mutation.isPending}>
162:       Like
163:     </button>
164:   );
165: }
166: ```
167: 
168: ## Infinite Queries
169: 
170: ### Infinite Scroll
171: 
172: ```tsx
173: 'use client';
174: 
175: import { useInfiniteQuery } from '@tanstack/react-query';
176: import { useEffect } from 'react';
177: import { useInView } from 'react-intersection-observer';
178: 
179: interface Post {
180:   id: string;
181:   title: string;
182: }
183: 
184: interface PostsResponse {
185:   posts: Post[];
186:   nextCursor?: string;
187: }
188: 
189: export function InfinitePosts() {
190:   const { ref, inView } = useInView();
191: 
192:   const {
193:     data,
194:     error,
195:     fetchNextPage,
196:     hasNextPage,
197:     isFetchingNextPage,
198:     status,
199:   } = useInfiniteQuery<PostsResponse>({
200:     queryKey: ['posts'],
201:     queryFn: async ({ pageParam }) => {
202:       const res = await fetch(`/api/posts?cursor=${pageParam || ''}`);
203:       return res.json();
204:     },
205:     getNextPageParam: (lastPage) => lastPage.nextCursor,
206:     initialPageParam: undefined as string | undefined,
207:   });
208: 
209:   useEffect(() => {
210:     if (inView && hasNextPage) {
211:       fetchNextPage();
212:     }
213:   }, [inView, hasNextPage, fetchNextPage]);
214: 
215:   if (status === 'pending') return <div>Loading...</div>;
216:   if (status === 'error') return <div>Error: {error.message}</div>;
217: 
218:   return (
219:     <div>
220:       {data.pages.map((page, i) => (
221:         <div key={i}>
222:           {page.posts.map((post) => (
223:             <div key={post.id}>{post.title}</div>
224:           ))}
225:         </div>
226:       ))}
227:       <div ref={ref}>
228:         {isFetchingNextPage && 'Loading more...'}
229:       </div>
230:     </div>
231:   );
232: }
233: ```
234: 
235: ## Parallel Queries
236: 
237: ```tsx
238: 'use client';
239: 
240: import { useQueries } from '@tanstack/react-query';
241: 
242: export function Dashboard() {
243:   const results = useQueries({
244:     queries: [
245:       {
246:         queryKey: ['user'],
247:         queryFn: () => fetch('/api/user').then(r => r.json()),
248:       },
249:       {
250:         queryKey: ['posts'],
251:         queryFn: () => fetch('/api/posts').then(r => r.json()),
252:       },
253:       {
254:         queryKey: ['analytics'],
255:         queryFn: () => fetch('/api/analytics').then(r => r.json()),
256:       },
257:     ],
258:   });
259: 
260:   const [user, posts, analytics] = results;
261: 
262:   if (user.isLoading || posts.isLoading || analytics.isLoading) {
263:     return <div>Loading...</div>;
264:   }
265: 
266:   return (
267:     <div>
268:       <h1>Welcome {user.data?.name}</h1>
269:       <p>Posts: {posts.data?.length}</p>
270:       <p>Views: {analytics.data?.views}</p>
271:     </div>
272:   );
273: }
274: ```
275: 
276: ## Dependent Queries
277: 
278: ```tsx
279: 'use client';
280: 
281: import { useQuery } from '@tanstack/react-query';
282: 
283: export function UserPosts({ userId }: { userId?: string }) {
284:   const { data: user } = useQuery({
285:     queryKey: ['user', userId],
286:     queryFn: async () => {
287:       const res = await fetch(`/api/users/${userId}`);
288:       return res.json();
289:     },
290:     enabled: !!userId, // Only run when userId exists
291:   });
292: 
293:   const { data: posts } = useQuery({
294:     queryKey: ['posts', user?.id],
295:     queryFn: async () => {
296:       const res = await fetch(`/api/users/${user.id}/posts`);
297:       return res.json();
298:     },
299:     enabled: !!user?.id, // Wait for user data
300:   });
301: 
302:   if (!userId) return <div>Select a user</div>;
303:   if (!user) return <div>Loading user...</div>;
304:   if (!posts) return <div>Loading posts...</div>;
305: 
306:   return (
307:     <ul>
308:       {posts.map((post: any) => (
309:         <li key={post.id}>{post.title}</li>
310:       ))}
311:     </ul>
312:   );
313: }
314: ```
315: 
316: ## Query Invalidation
317: 
318: ### Selective Invalidation
319: 
320: ```tsx
321: 'use client';
322: 
323: import { useQueryClient } from '@tanstack/react-query';
324: 
325: export function RefreshControls() {
326:   const queryClient = useQueryClient();
327: 
328:   const refreshAll = () => {
329:     queryClient.invalidateQueries();
330:   };
331: 
332:   const refreshPosts = () => {
333:     queryClient.invalidateQueries({ queryKey: ['posts'] });
334:   };
335: 
336:   const refreshCurrentPost = (postId: string) => {
337:     queryClient.invalidateQueries({
338:       queryKey: ['posts', postId],
339:       exact: true,
340:     });
341:   };
342: 
343:   return (
344:     <div>
345:       <button onClick={refreshAll}>Refresh All</button>
346:       <button onClick={refreshPosts}>Refresh Posts</button>
347:     </div>
348:   );
349: }
350: ```
351: 
352: ### Background Refetching
353: 
354: ```tsx
355: 'use client';
356: 
357: import { useQuery } from '@tanstack/react-query';
358: 
359: export function LiveData() {
360:   const { data, isFetching, dataUpdatedAt } = useQuery({
361:     queryKey: ['live-data'],
362:     queryFn: async () => {
363:       const res = await fetch('/api/live-data');
364:       return res.json();
365:     },
366:     refetchInterval: 5000, // Refetch every 5 seconds
367:     refetchIntervalInBackground: true,
368:     staleTime: 0, // Always consider data stale
369:   });
370: 
371:   return (
372:     <div>
373:       <p>Data: {JSON.stringify(data)}</p>
374:       {isFetching && <span>Updating...</span>}
375:       <small>
376:         Last updated: {new Date(dataUpdatedAt).toLocaleTimeString()}
377:       </small>
378:     </div>
379:   );
380: }
381: ```
````

## File: nextjs/guides/nextjs-data-fetching/references/server-actions.md
````markdown
  1: # Server Actions Reference
  2: 
  3: Server Actions for mutations with error handling, form validation, and cache revalidation.
  4: 
  5: ## Basic Mutation
  6: 
  7: ```tsx
  8: // app/actions/posts.ts
  9: 'use server';
 10: 
 11: import { revalidateTag } from 'next/cache';
 12: 
 13: export async function createPost(formData: FormData) {
 14:   const title = formData.get('title') as string;
 15:   const content = formData.get('content') as string;
 16: 
 17:   const response = await fetch('https://api.example.com/posts', {
 18:     method: 'POST',
 19:     headers: { 'Content-Type': 'application/json' },
 20:     body: JSON.stringify({ title, content }),
 21:   });
 22: 
 23:   if (!response.ok) {
 24:     throw new Error('Failed to create post');
 25:   }
 26: 
 27:   revalidateTag('posts');
 28:   return response.json();
 29: }
 30: ```
 31: 
 32: ## Form with Client-Side Error Handling
 33: 
 34: ```tsx
 35: // app/posts/CreatePostForm.tsx
 36: 'use client';
 37: 
 38: import { createPost } from '../actions/posts';
 39: import { useFormStatus } from 'react-dom';
 40: 
 41: function SubmitButton() {
 42:   const { pending } = useFormStatus();
 43:   return (
 44:     <button type="submit" disabled={pending}>
 45:       {pending ? 'Creating...' : 'Create Post'}
 46:     </button>
 47:   );
 48: }
 49: 
 50: export function CreatePostForm() {
 51:   return (
 52:     <form action={createPost}>
 53:       <input name="title" placeholder="Title" required />
 54:       <textarea name="content" placeholder="Content" required />
 55:       <SubmitButton />
 56:     </form>
 57:   );
 58: }
 59: ```
 60: 
 61: ## Form with useActionState for Error Handling
 62: 
 63: ```tsx
 64: // app/actions/posts.ts
 65: 'use server';
 66: 
 67: 'use server';
 68: 
 69: import { revalidateTag } from 'next/cache';
 70: import { z } from 'zod';
 71: 
 72: const PostSchema = z.object({
 73:   title: z.string().min(1).max(100),
 74:   content: z.string().min(1).max(5000),
 75: });
 76: 
 77: export type ActionState = {
 78:   errors?: { title?: string[]; content?: string[] };
 79:   message?: string;
 80: };
 81: 
 82: export async function createPost(prevState: ActionState, formData: FormData) {
 83:   const validated = PostSchema.safeParse({
 84:     title: formData.get('title'),
 85:     content: formData.get('content'),
 86:   });
 87: 
 88:   if (!validated.success) {
 89:     return {
 90:       errors: validated.error.flatten().fieldErrors,
 91:       message: 'Validation failed',
 92:     };
 93:   }
 94: 
 95:   const response = await fetch('https://api.example.com/posts', {
 96:     method: 'POST',
 97:     body: JSON.stringify(validated.data),
 98:   });
 99: 
100:   if (!response.ok) {
101:     return { message: 'Failed to create post' };
102:   }
103: 
104:   revalidateTag('posts');
105:   return { message: 'Post created' };
106: }
107: ```
108: 
109: ```tsx
110: // app/posts/NewPostForm.tsx
111: 'use client';
112: 
113: import { useActionState } from 'react';
114: import { createPost } from '../actions/posts';
115: 
116: export function NewPostForm() {
117:   const [state, formAction, isPending] = useActionState(createPost, {});
118: 
119:   return (
120:     <form action={formAction}>
121:       <input name="title" placeholder="Title" />
122:       {state.errors?.title && <span>{state.errors.title[0]}</span>}
123: 
124:       <textarea name="content" placeholder="Content" />
125:       {state.errors?.content && <span>{state.errors.content[0]}</span>}
126: 
127:       {state.message && <span>{state.message}</span>}
128: 
129:       <button type="submit" disabled={isPending}>
130:         {isPending ? 'Creating...' : 'Create Post'}
131:       </button>
132:     </form>
133:   );
134: }
135: ```
136: 
137: ## Delete Action
138: 
139: ```tsx
140: // app/actions/posts.ts
141: export async function deletePost(postId: string) {
142:   const response = await fetch(`/api/posts/${postId}`, {
143:     method: 'DELETE',
144:   });
145: 
146:   if (!response.ok) {
147:     throw new Error('Failed to delete post');
148:   }
149: 
150:   revalidateTag('posts');
151: }
152: ```
````

## File: nextjs/guides/nextjs-data-fetching/GUIDE.md
````markdown
  1: ---
  2: name: nextjs-data-fetching
  3: description: Provides Next.js App Router data fetching patterns including SWR and React Query integration, parallel data fetching, Incremental Static Regeneration (ISR), revalidation strategies, and error boundaries. Use when implementing data fetching in Next.js applications, choosing between server and client fetching, setting up caching strategies, or handling loading and error states.
  4: allowed-tools: Read, Write, Edit, Bash
  5: ---
  6: 
  7: > **Master router scope:** Use the master version gate before applying examples. Existing project configuration, security requirements and installed framework APIs take precedence over source-era defaults.
  8: 
  9: 
 10: # Next.js Data Fetching
 11: 
 12: ## Overview
 13: 
 14: Provides patterns for data fetching in Next.js App Router: server-side fetching, SWR/React Query integration, ISR, revalidation, error boundaries, and loading states.
 15: 
 16: ## When to Use
 17: 
 18: - Implementing data fetching in Next.js App Router
 19: - Choosing between Server Components and Client Components
 20: - Setting up SWR or React Query for client-side caching
 21: - Configuring ISR, time-based, or on-demand revalidation
 22: - Handling loading and error states
 23: - Building forms with Server Actions
 24: 
 25: ## Instructions
 26: 
 27: ### Server Component Fetching
 28: 
 29: Fetch directly in async Server Components:
 30: 
 31: ```tsx
 32: async function getPosts() {
 33:   const res = await fetch('https://api.example.com/posts');
 34:   if (!res.ok) throw new Error('Failed to fetch posts');
 35:   return res.json();
 36: }
 37: 
 38: export default async function PostsPage() {
 39:   const posts = await getPosts();
 40:   return (
 41:     <ul>
 42:       {posts.map((post) => (
 43:         <li key={post.id}>{post.title}</li>
 44:       ))}
 45:     </ul>
 46:   );
 47: }
 48: ```
 49: 
 50: ### Parallel Data Fetching
 51: 
 52: Use `Promise.all()` for independent requests:
 53: 
 54: ```tsx
 55: async function getDashboardData() {
 56:   const [user, posts, analytics] = await Promise.all([
 57:     fetch('/api/user').then(r => r.json()),
 58:     fetch('/api/posts').then(r => r.json()),
 59:     fetch('/api/analytics').then(r => r.json()),
 60:   ]);
 61:   return { user, posts, analytics };
 62: }
 63: 
 64: export default async function DashboardPage() {
 65:   const { user, posts, analytics } = await getDashboardData();
 66:   // Render dashboard
 67: }
 68: ```
 69: 
 70: ### Sequential Data Fetching (When Dependencies Exist)
 71: 
 72: ```tsx
 73: async function getUserPosts(userId: string) {
 74:   const user = await fetch(`/api/users/${userId}`).then(r => r.json());
 75:   const posts = await fetch(`/api/users/${userId}/posts`).then(r => r.json());
 76:   return { user, posts };
 77: }
 78: ```
 79: 
 80: ### Time-based Revalidation (ISR)
 81: 
 82: ```tsx
 83: async function getPosts() {
 84:   const res = await fetch('https://api.example.com/posts', {
 85:     next: { revalidate: 60 } // Revalidate every 60 seconds
 86:   });
 87:   return res.json();
 88: }
 89: ```
 90: 
 91: ### On-Demand Revalidation
 92: 
 93: ```tsx
 94: // app/api/revalidate/route.ts
 95: import { revalidateTag } from 'next/cache';
 96: import { NextRequest } from 'next/server';
 97: 
 98: export async function POST(request: NextRequest) {
 99:   const tag = request.nextUrl.searchParams.get('tag');
100:   if (tag) {
101:     revalidateTag(tag);
102:     return Response.json({ revalidated: true });
103:   }
104:   return Response.json({ revalidated: false }, { status: 400 });
105: }
106: ```
107: 
108: Tag data for selective revalidation:
109: 
110: ```tsx
111: async function getPosts() {
112:   const res = await fetch('https://api.example.com/posts', {
113:     next: { tags: ['posts'], revalidate: 3600 }
114:   });
115:   return res.json();
116: }
117: ```
118: 
119: ### Opt-out of Caching
120: 
121: ```tsx
122: async function getRealTimeData() {
123:   const res = await fetch('https://api.example.com/data', {
124:     cache: 'no-store'
125:   });
126:   return res.json();
127: }
128: 
129: // Or:
130: export const dynamic = 'force-dynamic';
131: ```
132: 
133: ## Client-Side Data Fetching
134: 
135: ### SWR Integration
136: 
137: Install: `npm install swr`
138: 
139: ```tsx
140: 'use client';
141: 
142: import useSWR from 'swr';
143: 
144: const fetcher = (url: string) => fetch(url).then(r => r.json());
145: 
146: export function Posts() {
147:   const { data, error, isLoading } = useSWR('/api/posts', fetcher, {
148:     refreshInterval: 5000,
149:     revalidateOnFocus: true,
150:   });
151: 
152:   if (isLoading) return <div>Loading...</div>;
153:   if (error) return <div>Failed to load posts</div>;
154: 
155:   return (
156:     <ul>
157:       {data.map((post: any) => (
158:         <li key={post.id}>{post.title}</li>
159:       ))}
160:     </ul>
161:   );
162: }
163: ```
164: 
165: ### React Query Integration
166: 
167: Install: `npm install @tanstack/react-query`
168: 
169: ```tsx
170: // app/providers.tsx
171: 'use client';
172: 
173: import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
174: import { useState } from 'react';
175: 
176: export function Providers({ children }: { children: React.ReactNode }) {
177:   const [queryClient] = useState(() => new QueryClient({
178:     defaultOptions: {
179:       queries: {
180:         staleTime: 60 * 1000,
181:         refetchOnWindowFocus: false,
182:       },
183:     },
184:   }));
185: 
186:   return (
187:     <QueryClientProvider client={queryClient}>
188:       {children}
189:     </QueryClientProvider>
190:   );
191: }
192: ```
193: 
194: See [react-query.md](references/react-query.md) for mutations, optimistic updates, infinite queries, and advanced patterns.
195: 
196: ## Error Boundaries
197: 
198: Wrap client-side data fetching in Error Boundaries to handle failures gracefully:
199: 
200: See [error-boundaries.md](references/error-boundaries.md) for full `ErrorBoundary` implementations (basic, with reset callback) and usage examples with data fetching.
201: 
202: ## Server Actions
203: 
204: Use Server Actions for mutations with cache revalidation:
205: 
206: See [server-actions.md](references/server-actions.md) for complete examples including form validation with `useActionState`, error handling, and cache invalidation.
207: 
208: ## Loading States
209: 
210: ### loading.tsx Pattern
211: 
212: ```tsx
213: // app/posts/loading.tsx
214: export default function PostsLoading() {
215:   return (
216:     <div className="space-y-4">
217:       {[...Array(5)].map((_, i) => (
218:         <div key={i} className="h-16 bg-gray-200 animate-pulse rounded" />
219:       ))}
220:     </div>
221:   );
222: }
223: ```
224: 
225: ### Suspense Boundaries
226: 
227: ```tsx
228: // app/posts/page.tsx
229: import { Suspense } from 'react';
230: import { PostsList } from './PostsList';
231: import { PostsSkeleton } from './PostsSkeleton';
232: 
233: export default function PostsPage() {
234:   return (
235:     <div>
236:       <h1>Posts</h1>
237:       <Suspense fallback={<PostsSkeleton />}>
238:         <PostsList />
239:       </Suspense>
240:     </div>
241:   );
242: }
243: ```
244: 
245: ## Best Practices
246: 
247: 1. **Default to Server Components** — Fetch in Server Components for better performance
248: 2. **Use parallel fetching** — `Promise.all()` for independent requests to reduce latency
249: 3. **Choose appropriate caching**:
250:    - Static data: long revalidation intervals
251:    - Dynamic data: short revalidation or `cache: 'no-store'`
252:    - User-specific data: use dynamic rendering
253: 4. **Handle errors gracefully** — Wrap client data fetching in error boundaries
254: 5. **Implement loading states** — Use `loading.tsx` or Suspense boundaries
255: 6. **Prefer SWR/React Query for**: real-time data, user interactions, background updates
256: 7. **Use Server Actions for**: form submissions, mutations requiring cache revalidation
257: 
258: ## Constraints and Warnings
259: 
260: ### Critical Constraints
261: 
262: - Server Components cannot use hooks (`useState`, `useEffect`) or client data fetching libraries
263: - Client Components must include the `'use client'` directive
264: - The `fetch` API in Next.js extends standard Web fetch with Next.js-specific caching options
265: - Server Actions require `'use server'` and can only be called from Client Components or form actions
266: 
267: ### Common Pitfalls
268: 
269: 1. **Fetching in loops** — Avoid sequential fetches in Server Components; use parallel fetching
270: 2. **Cache poisoning** — Do not use `force-cache` for user-specific or personalized data
271: 3. **Memory leaks** — Clean up subscriptions in Client Components when using real-time data
272: 4. **Hydration mismatches** — Ensure server and client render the same initial state with React Query hydration
273: 
274: ## Examples
275: 
276: ### Example 1: Blog with ISR
277: 
278: **Input:** Create a blog page that fetches posts and updates every hour.
279: 
280: ```tsx
281: // app/blog/page.tsx
282: async function getPosts() {
283:   const res = await fetch('https://api.example.com/posts', {
284:     next: { revalidate: 3600 }
285:   });
286:   return res.json();
287: }
288: 
289: export default async function BlogPage() {
290:   const posts = await getPosts();
291:   return (
292:     <main>
293:       <h1>Blog Posts</h1>
294:       {posts.map(post => (
295:         <article key={post.id}>
296:           <h2>{post.title}</h2>
297:           <p>{post.excerpt}</p>
298:         </article>
299:       ))}
300:     </main>
301:   );
302: }
303: ```
304: 
305: **Output:** Page statically generated at build time, revalidated every hour.
306: 
307: ### Example 2: Dashboard with Parallel Fetching
308: 
309: **Input:** Build a dashboard showing user profile, stats, and recent activity in parallel.
310: 
311: ```tsx
312: // app/dashboard/page.tsx
313: async function getDashboardData() {
314:   const [user, stats, activity] = await Promise.all([
315:     fetch('/api/user').then(r => r.json()),
316:     fetch('/api/stats').then(r => r.json()),
317:     fetch('/api/activity').then(r => r.json()),
318:   ]);
319:   return { user, stats, activity };
320: }
321: 
322: export default async function DashboardPage() {
323:   const { user, stats, activity } = await getDashboardData();
324:   return (
325:     <div className="dashboard">
326:       <UserProfile user={user} />
327:       <StatsCards stats={stats} />
328:       <ActivityFeed activity={activity} />
329:     </div>
330:   );
331: }
332: ```
333: 
334: **Output:** All three requests execute concurrently, minimizing total load time.
````

## File: nextjs/guides/nextjs-framework/GUIDE.md
````markdown
  1: ---
  2: name: Next.js
  3: description: Expert guidance for Next.js framework including App Router, Server Components, routing, data fetching, API routes, middleware, and deployment. Use this when building Next.js applications, working with React Server Components, or implementing Next.js features.
  4: ---
  5: 
  6: > **Master router scope:** Use the master version gate before applying examples. Existing project configuration, security requirements and installed framework APIs take precedence over source-era defaults.
  7: 
  8: 
  9: # Next.js
 10: 
 11: Expert assistance with Next.js React framework and modern web application development.
 12: 
 13: ## Overview
 14: 
 15: Next.js is a React framework with:
 16: - **App Router** (Next.js 13+): File-based routing with React Server Components
 17: - **Pages Router** (Legacy): Traditional Next.js routing
 18: - Server-side rendering (SSR)
 19: - Static site generation (SSG)
 20: - API routes
 21: - Built-in optimization
 22: 
 23: This guide focuses on **App Router** (modern approach).
 24: 
 25: ## Project Setup
 26: 
 27: ### Create New Project
 28: ```bash
 29: # Create Next.js app (interactive)
 30: npx create-next-app@latest
 31: 
 32: # With specific options
 33: npx create-next-app@latest my-app --typescript --tailwind --app --use-npm
 34: 
 35: # Project structure
 36: my-app/
 37: ├── app/                 # App Router directory
 38: │   ├── layout.tsx       # Root layout
 39: │   ├── page.tsx         # Home page
 40: │   ├── globals.css      # Global styles
 41: │   └── api/             # API routes
 42: ├── public/              # Static assets
 43: ├── components/          # React components
 44: ├── lib/                 # Utility functions
 45: └── next.config.js       # Next.js configuration
 46: ```
 47: 
 48: ### Development Commands
 49: ```bash
 50: # Start dev server
 51: npm run dev
 52: 
 53: # Build for production
 54: npm run build
 55: 
 56: # Start production server
 57: npm start
 58: 
 59: # Run linter
 60: npm run lint
 61: ```
 62: 
 63: ## App Router (Next.js 13+)
 64: 
 65: ### File-Based Routing
 66: 
 67: **Special Files**:
 68: - `layout.tsx` - Shared UI for a segment
 69: - `page.tsx` - Unique UI for a route
 70: - `loading.tsx` - Loading UI
 71: - `error.tsx` - Error UI
 72: - `not-found.tsx` - 404 UI
 73: - `route.tsx` - API endpoint
 74: 
 75: **Example Structure**:
 76: ```
 77: app/
 78: ├── layout.tsx           # Root layout
 79: ├── page.tsx             # / route
 80: ├── about/
 81: │   └── page.tsx         # /about route
 82: ├── blog/
 83: │   ├── layout.tsx       # Blog layout
 84: │   ├── page.tsx         # /blog route
 85: │   └── [slug]/
 86: │       └── page.tsx     # /blog/:slug route
 87: └── dashboard/
 88:     ├── layout.tsx
 89:     ├── page.tsx         # /dashboard route
 90:     ├── settings/
 91:     │   └── page.tsx     # /dashboard/settings
 92:     └── [id]/
 93:         └── page.tsx     # /dashboard/:id
 94: ```
 95: 
 96: ### Root Layout
 97: ```typescript
 98: // app/layout.tsx
 99: import type { Metadata } from 'next'
100: import './globals.css'
101: 
102: export const metadata: Metadata = {
103:   title: 'My App',
104:   description: 'Built with Next.js',
105: }
106: 
107: export default function RootLayout({
108:   children,
109: }: {
110:   children: React.ReactNode
111: }) {
112:   return (
113:     <html lang="en">
114:       <body>{children}</body>
115:     </html>
116:   )
117: }
118: ```
119: 
120: ### Basic Page
121: ```typescript
122: // app/page.tsx
123: export default function Home() {
124:   return (
125:     <main>
126:       <h1>Welcome to Next.js</h1>
127:       <p>This is a Server Component by default</p>
128:     </main>
129:   )
130: }
131: ```
132: 
133: ### Dynamic Routes
134: ```typescript
135: // app/blog/[slug]/page.tsx
136: export default function BlogPost({
137:   params,
138: }: {
139:   params: { slug: string }
140: }) {
141:   return <h1>Blog Post: {params.slug}</h1>
142: }
143: 
144: // Generate static params for SSG
145: export async function generateStaticParams() {
146:   const posts = await getPosts()
147: 
148:   return posts.map((post) => ({
149:     slug: post.slug,
150:   }))
151: }
152: ```
153: 
154: ### Catch-All Routes
155: ```typescript
156: // app/shop/[...slug]/page.tsx - Matches /shop/a, /shop/a/b, etc.
157: // app/docs/[[...slug]]/page.tsx - Optional catch-all, also matches /docs
158: 
159: export default function Page({
160:   params,
161: }: {
162:   params: { slug: string[] }
163: }) {
164:   return <div>Path: {params.slug.join('/')}</div>
165: }
166: ```
167: 
168: ### Route Groups
169: ```typescript
170: // Group routes without affecting URL structure
171: app/
172: ├── (marketing)/
173: │   ├── about/
174: │   │   └── page.tsx     # /about
175: │   └── blog/
176: │       └── page.tsx     # /blog
177: └── (shop)/
178:     ├── layout.tsx       # Shop layout
179:     ├── products/
180:     │   └── page.tsx     # /products
181:     └── cart/
182:         └── page.tsx     # /cart
183: ```
184: 
185: ## Server vs Client Components
186: 
187: ### Server Components (Default)
188: ```typescript
189: // app/posts/page.tsx
190: // Server Component by default - runs on server
191: async function getPosts() {
192:   const res = await fetch('https://api.example.com/posts')
193:   return res.json()
194: }
195: 
196: export default async function PostsPage() {
197:   const posts = await getPosts()
198: 
199:   return (
200:     <div>
201:       {posts.map((post) => (
202:         <article key={post.id}>
203:           <h2>{post.title}</h2>
204:         </article>
205:       ))}
206:     </div>
207:   )
208: }
209: ```
210: 
211: **Benefits**:
212: - Access to backend resources
213: - Keep sensitive data on server
214: - Reduce client-side JavaScript
215: - Better performance
216: 
217: ### Client Components
218: ```typescript
219: // components/Counter.tsx
220: 'use client'  // Required for client components
221: 
222: import { useState } from 'react'
223: 
224: export default function Counter() {
225:   const [count, setCount] = useState(0)
226: 
227:   return (
228:     <div>
229:       <p>Count: {count}</p>
230:       <button onClick={() => setCount(count + 1)}>
231:         Increment
232:       </button>
233:     </div>
234:   )
235: }
236: ```
237: 
238: **Use when you need**:
239: - State (`useState`, `useReducer`)
240: - Effects (`useEffect`)
241: - Browser APIs
242: - Event listeners
243: - Custom hooks
244: 
245: ### Composition Pattern
246: ```typescript
247: // app/page.tsx (Server Component)
248: import ClientComponent from '@/components/ClientComponent'
249: import ServerComponent from '@/components/ServerComponent'
250: 
251: export default async function Page() {
252:   const data = await fetchData()
253: 
254:   return (
255:     <div>
256:       <ServerComponent data={data} />
257:       <ClientComponent />
258:     </div>
259:   )
260: }
261: ```
262: 
263: ## Data Fetching
264: 
265: ### Server Component Data Fetching
266: ```typescript
267: // app/posts/page.tsx
268: async function getPosts() {
269:   const res = await fetch('https://api.example.com/posts', {
270:     next: { revalidate: 3600 } // Revalidate every hour
271:   })
272: 
273:   if (!res.ok) throw new Error('Failed to fetch')
274:   return res.json()
275: }
276: 
277: export default async function PostsPage() {
278:   const posts = await getPosts()
279:   return <PostsList posts={posts} />
280: }
281: ```
282: 
283: ### Caching Strategies
284: ```typescript
285: // No caching (dynamic)
286: fetch('https://api.example.com/data', { cache: 'no-store' })
287: 
288: // Cache indefinitely (static)
289: fetch('https://api.example.com/data', { cache: 'force-cache' })
290: 
291: // Revalidate after time
292: fetch('https://api.example.com/data', {
293:   next: { revalidate: 60 } // 60 seconds
294: })
295: 
296: // Revalidate with tag
297: fetch('https://api.example.com/data', {
298:   next: { tags: ['posts'] }
299: })
300: 
301: // Then revalidate programmatically
302: import { revalidateTag } from 'next/cache'
303: revalidateTag('posts')
304: ```
305: 
306: ### Parallel Data Fetching
307: ```typescript
308: export default async function Page() {
309:   // Initiate both requests in parallel
310:   const userPromise = getUser()
311:   const postsPromise = getPosts()
312: 
313:   // Wait for both
314:   const [user, posts] = await Promise.all([
315:     userPromise,
316:     postsPromise,
317:   ])
318: 
319:   return <Dashboard user={user} posts={posts} />
320: }
321: ```
322: 
323: ### Sequential Data Fetching
324: ```typescript
325: export default async function Page() {
326:   // Fetch user first
327:   const user = await getUser()
328: 
329:   // Then fetch user's posts
330:   const posts = await getUserPosts(user.id)
331: 
332:   return <Profile user={user} posts={posts} />
333: }
334: ```
335: 
336: ## Loading & Error States
337: 
338: ### Loading UI
339: ```typescript
340: // app/dashboard/loading.tsx
341: export default function Loading() {
342:   return (
343:     <div className="flex items-center justify-center">
344:       <div className="animate-spin rounded-full h-32 w-32 border-b-2" />
345:     </div>
346:   )
347: }
348: ```
349: 
350: ### Error Handling
351: ```typescript
352: // app/dashboard/error.tsx
353: 'use client'
354: 
355: export default function Error({
356:   error,
357:   reset,
358: }: {
359:   error: Error & { digest?: string }
360:   reset: () => void
361: }) {
362:   return (
363:     <div>
364:       <h2>Something went wrong!</h2>
365:       <p>{error.message}</p>
366:       <button onClick={() => reset()}>Try again</button>
367:     </div>
368:   )
369: }
370: ```
371: 
372: ### Not Found
373: ```typescript
374: // app/blog/[slug]/page.tsx
375: import { notFound } from 'next/navigation'
376: 
377: export default async function BlogPost({
378:   params,
379: }: {
380:   params: { slug: string }
381: }) {
382:   const post = await getPost(params.slug)
383: 
384:   if (!post) {
385:     notFound()
386:   }
387: 
388:   return <article>{post.content}</article>
389: }
390: 
391: // app/blog/[slug]/not-found.tsx
392: export default function NotFound() {
393:   return <div>Blog post not found</div>
394: }
395: ```
396: 
397: ## API Routes
398: 
399: ### Route Handlers
400: ```typescript
401: // app/api/posts/route.ts
402: import { NextRequest, NextResponse } from 'next/server'
403: 
404: // GET /api/posts
405: export async function GET(request: NextRequest) {
406:   const posts = await getPosts()
407:   return NextResponse.json(posts)
408: }
409: 
410: // POST /api/posts
411: export async function POST(request: NextRequest) {
412:   const body = await request.json()
413:   const post = await createPost(body)
414:   return NextResponse.json(post, { status: 201 })
415: }
416: ```
417: 
418: ### Dynamic API Routes
419: ```typescript
420: // app/api/posts/[id]/route.ts
421: export async function GET(
422:   request: NextRequest,
423:   { params }: { params: { id: string } }
424: ) {
425:   const post = await getPost(params.id)
426: 
427:   if (!post) {
428:     return NextResponse.json(
429:       { error: 'Post not found' },
430:       { status: 404 }
431:     )
432:   }
433: 
434:   return NextResponse.json(post)
435: }
436: 
437: export async function DELETE(
438:   request: NextRequest,
439:   { params }: { params: { id: string } }
440: ) {
441:   await deletePost(params.id)
442:   return NextResponse.json({ success: true })
443: }
444: ```
445: 
446: ### Request Helpers
447: ```typescript
448: // app/api/search/route.ts
449: export async function GET(request: NextRequest) {
450:   // Query parameters
451:   const searchParams = request.nextUrl.searchParams
452:   const query = searchParams.get('q')
453: 
454:   // Headers
455:   const token = request.headers.get('authorization')
456: 
457:   // Cookies
458:   const session = request.cookies.get('session')
459: 
460:   const results = await search(query)
461: 
462:   // Set cookies in response
463:   const response = NextResponse.json(results)
464:   response.cookies.set('last-search', query || '', {
465:     httpOnly: true,
466:     secure: true,
467:     maxAge: 3600,
468:   })
469: 
470:   return response
471: }
472: ```
473: 
474: ## Middleware
475: 
476: ```typescript
477: // middleware.ts (root level)
478: import { NextResponse } from 'next/server'
479: import type { NextRequest } from 'next/server'
480: 
481: export function middleware(request: NextRequest) {
482:   // Check authentication
483:   const token = request.cookies.get('token')
484: 
485:   if (!token && request.nextUrl.pathname.startsWith('/dashboard')) {
486:     return NextResponse.redirect(new URL('/login', request.url))
487:   }
488: 
489:   // Add custom header
490:   const response = NextResponse.next()
491:   response.headers.set('x-custom-header', 'value')
492: 
493:   return response
494: }
495: 
496: // Configure which routes to run middleware on
497: export const config = {
498:   matcher: [
499:     '/dashboard/:path*',
500:     '/api/:path*',
501:   ],
502: }
503: ```
504: 
505: ## Navigation
506: 
507: ### Link Component
508: ```typescript
509: import Link from 'next/link'
510: 
511: export default function Nav() {
512:   return (
513:     <nav>
514:       <Link href="/">Home</Link>
515:       <Link href="/about">About</Link>
516:       <Link href="/blog/my-post">Blog Post</Link>
517: 
518:       {/* With prefetching disabled */}
519:       <Link href="/heavy-page" prefetch={false}>
520:         Heavy Page
521:       </Link>
522:     </nav>
523:   )
524: }
525: ```
526: 
527: ### Programmatic Navigation
528: ```typescript
529: 'use client'
530: 
531: import { useRouter, usePathname, useSearchParams } from 'next/navigation'
532: 
533: export default function NavigationExample() {
534:   const router = useRouter()
535:   const pathname = usePathname()
536:   const searchParams = useSearchParams()
537: 
538:   const handleNavigate = () => {
539:     router.push('/dashboard')
540:     // router.replace('/dashboard') // No history entry
541:     // router.back()
542:     // router.forward()
543:     // router.refresh() // Refresh current route
544:   }
545: 
546:   return (
547:     <div>
548:       <p>Current path: {pathname}</p>
549:       <p>Query param: {searchParams.get('id')}</p>
550:       <button onClick={handleNavigate}>Go to Dashboard</button>
551:     </div>
552:   )
553: }
554: ```
555: 
556: ## Metadata & SEO
557: 
558: ### Static Metadata
559: ```typescript
560: // app/about/page.tsx
561: import type { Metadata } from 'next'
562: 
563: export const metadata: Metadata = {
564:   title: 'About Us',
565:   description: 'Learn more about our company',
566:   keywords: ['about', 'company', 'team'],
567:   openGraph: {
568:     title: 'About Us',
569:     description: 'Learn more about our company',
570:     images: ['/og-image.png'],
571:   },
572:   twitter: {
573:     card: 'summary_large_image',
574:     title: 'About Us',
575:     description: 'Learn more about our company',
576:     images: ['/twitter-image.png'],
577:   },
578: }
579: 
580: export default function AboutPage() {
581:   return <div>About Us</div>
582: }
583: ```
584: 
585: ### Dynamic Metadata
586: ```typescript
587: // app/blog/[slug]/page.tsx
588: export async function generateMetadata({
589:   params,
590: }: {
591:   params: { slug: string }
592: }): Promise<Metadata> {
593:   const post = await getPost(params.slug)
594: 
595:   return {
596:     title: post.title,
597:     description: post.excerpt,
598:     openGraph: {
599:       title: post.title,
600:       description: post.excerpt,
601:       images: [post.coverImage],
602:     },
603:   }
604: }
605: ```
606: 
607: ## Image Optimization
608: 
609: ```typescript
610: import Image from 'next/image'
611: 
612: export default function Gallery() {
613:   return (
614:     <div>
615:       {/* Local image */}
616:       <Image
617:         src="/hero.jpg"
618:         alt="Hero"
619:         width={800}
620:         height={600}
621:         priority // Load eagerly
622:       />
623: 
624:       {/* Remote image */}
625:       <Image
626:         src="https://example.com/image.jpg"
627:         alt="Remote"
628:         width={800}
629:         height={600}
630:         loading="lazy"
631:       />
632: 
633:       {/* Fill container */}
634:       <div className="relative h-64">
635:         <Image
636:           src="/background.jpg"
637:           alt="Background"
638:           fill
639:           className="object-cover"
640:         />
641:       </div>
642:     </div>
643:   )
644: }
645: ```
646: 
647: ## Environment Variables
648: 
649: ```typescript
650: // .env.local
651: DATABASE_URL=postgresql://...
652: NEXT_PUBLIC_API_URL=https://api.example.com
653: 
654: // Server component (private vars)
655: const dbUrl = process.env.DATABASE_URL
656: 
657: // Client component (public vars only)
658: const apiUrl = process.env.NEXT_PUBLIC_API_URL
659: ```
660: 
661: ## Configuration
662: 
663: ```javascript
664: // next.config.js
665: /** @type {import('next').NextConfig} */
666: const nextConfig = {
667:   // Image domains
668:   images: {
669:     domains: ['example.com', 'cdn.example.com'],
670:   },
671: 
672:   // Redirects
673:   async redirects() {
674:     return [
675:       {
676:         source: '/old-path',
677:         destination: '/new-path',
678:         permanent: true,
679:       },
680:     ]
681:   },
682: 
683:   // Rewrites
684:   async rewrites() {
685:     return [
686:       {
687:         source: '/api/:path*',
688:         destination: 'https://api.example.com/:path*',
689:       },
690:     ]
691:   },
692: 
693:   // Headers
694:   async headers() {
695:     return [
696:       {
697:         source: '/api/:path*',
698:         headers: [
699:           { key: 'Access-Control-Allow-Origin', value: '*' },
700:         ],
701:       },
702:     ]
703:   },
704: 
705:   // Environment variables
706:   env: {
707:     CUSTOM_VAR: 'value',
708:   },
709: }
710: 
711: module.exports = nextConfig
712: ```
713: 
714: ## Best Practices
715: 
716: ### 1. Server Components by Default
717: ```typescript
718: // ✅ Use Server Components when possible
719: // app/page.tsx
720: async function getData() {
721:   const res = await fetch('https://api.example.com/data')
722:   return res.json()
723: }
724: 
725: export default async function Page() {
726:   const data = await getData()
727:   return <div>{data.title}</div>
728: }
729: 
730: // ❌ Don't use Client Component unnecessarily
731: 'use client'
732: export default function Page() {
733:   // This doesn't need to be a Client Component
734:   return <div>Static content</div>
735: }
736: ```
737: 
738: ### 2. Proper Data Fetching
739: ```typescript
740: // ✅ Fetch in Server Components
741: async function Page() {
742:   const data = await fetch('...').then(r => r.json())
743:   return <List data={data} />
744: }
745: 
746: // ❌ Don't fetch in Client Components if avoidable
747: 'use client'
748: function Page() {
749:   const [data, setData] = useState([])
750:   useEffect(() => {
751:     fetch('...').then(r => r.json()).then(setData)
752:   }, [])
753:   return <List data={data} />
754: }
755: ```
756: 
757: ### 3. Loading States
758: ```typescript
759: // ✅ Use loading.tsx for automatic loading UI
760: // app/dashboard/loading.tsx
761: export default function Loading() {
762:   return <Skeleton />
763: }
764: 
765: // ✅ Or use Suspense for granular control
766: import { Suspense } from 'react'
767: 
768: export default function Page() {
769:   return (
770:     <Suspense fallback={<Skeleton />}>
771:       <DataComponent />
772:     </Suspense>
773:   )
774: }
775: ```
776: 
777: ### 4. Error Handling
778: ```typescript
779: // ✅ Use error.tsx for error boundaries
780: // app/dashboard/error.tsx
781: 'use client'
782: export default function Error({ error, reset }) {
783:   return (
784:     <div>
785:       <h2>Error: {error.message}</h2>
786:       <button onClick={reset}>Retry</button>
787:     </div>
788:   )
789: }
790: ```
791: 
792: ### 5. Metadata
793: ```typescript
794: // ✅ Always add metadata for SEO
795: export const metadata = {
796:   title: 'Page Title',
797:   description: 'Page description',
798: }
799: 
800: // ✅ Use dynamic metadata for dynamic routes
801: export async function generateMetadata({ params }) {
802:   const data = await getData(params.id)
803:   return { title: data.title }
804: }
805: ```
806: 
807: ## Common Patterns
808: 
809: ### Authentication Check
810: ```typescript
811: // middleware.ts
812: export function middleware(request: NextRequest) {
813:   const token = request.cookies.get('auth-token')
814: 
815:   if (!token && request.nextUrl.pathname.startsWith('/dashboard')) {
816:     return NextResponse.redirect(new URL('/login', request.url))
817:   }
818: }
819: ```
820: 
821: ### Protected API Route
822: ```typescript
823: // app/api/protected/route.ts
824: export async function GET(request: NextRequest) {
825:   const token = request.headers.get('authorization')
826: 
827:   if (!token) {
828:     return NextResponse.json(
829:       { error: 'Unauthorized' },
830:       { status: 401 }
831:     )
832:   }
833: 
834:   const data = await getProtectedData()
835:   return NextResponse.json(data)
836: }
837: ```
838: 
839: ### Form Handling
840: ```typescript
841: 'use client'
842: 
843: export default function ContactForm() {
844:   async function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
845:     e.preventDefault()
846:     const formData = new FormData(e.currentTarget)
847: 
848:     const res = await fetch('/api/contact', {
849:       method: 'POST',
850:       body: JSON.stringify(Object.fromEntries(formData)),
851:       headers: { 'Content-Type': 'application/json' },
852:     })
853: 
854:     if (res.ok) {
855:       alert('Submitted!')
856:     }
857:   }
858: 
859:   return (
860:     <form onSubmit={handleSubmit}>
861:       <input name="email" type="email" required />
862:       <textarea name="message" required />
863:       <button type="submit">Submit</button>
864:     </form>
865:   )
866: }
867: ```
868: 
869: ## Deployment
870: 
871: ### Vercel (Recommended)
872: ```bash
873: # Install Vercel CLI
874: npm i -g vercel
875: 
876: # Deploy
877: vercel
878: 
879: # Production deployment
880: vercel --prod
881: ```
882: 
883: ### Docker
884: ```dockerfile
885: FROM node:18-alpine AS deps
886: WORKDIR /app
887: COPY package*.json ./
888: RUN npm ci
889: 
890: FROM node:18-alpine AS builder
891: WORKDIR /app
892: COPY --from=deps /app/node_modules ./node_modules
893: COPY . .
894: RUN npm run build
895: 
896: FROM node:18-alpine AS runner
897: WORKDIR /app
898: ENV NODE_ENV production
899: COPY --from=builder /app/public ./public
900: COPY --from=builder /app/.next/standalone ./
901: COPY --from=builder /app/.next/static ./.next/static
902: EXPOSE 3000
903: CMD ["node", "server.js"]
904: ```
905: 
906: ## Resources
907: 
908: - Docs: https://nextjs.org/docs
909: - App Router: https://nextjs.org/docs/app
910: - Examples: https://github.com/vercel/next.js/tree/canary/examples
````

## File: nextjs/guides/nextjs-seo-indexing/GUIDE.md
````markdown
  1: ---
  2: name: nextjs-seo-indexing
  3: description: "Fix SEO indexing issues, crawl budget problems, and Search Console coverage errors for Next.js apps. Covers canonical tags, noindex audits, sitemap health, static rendering, and internal linking."
  4: category: seo
  5: risk: safe
  6: source: self
  7: source_type: self
  8: date_added: "2026-05-31"
  9: author: Whoisabhishekadhikari
 10: tags: [seo, indexing, nextjs, search-console, crawl-budget, canonical, sitemap]
 11: tools: [claude, cursor, gemini, claude-code]
 12: version: 1.0.0
 13: ---
 14: 
 15: > **Master router scope:** Use the master version gate before applying examples. Existing project configuration, security requirements and installed framework APIs take precedence over source-era defaults.
 16: 
 17: 
 18: # Next.js SEO Indexing & Crawl Budget Skill
 19: 
 20: Fix Google Search Console coverage issues, canonical problems, sitemap errors, and crawl budget waste in Next.js apps.
 21: 
 22: ---
 23: 
 24: ## When to Use
 25: 
 26: - Use when a Next.js site has Google Search Console coverage issues such as duplicate canonicals, accidental noindex, crawl waste, or discovered-but-not-indexed URLs.
 27: - Use when auditing sitemap, robots.txt, redirect, internal-linking, or static-rendering problems before an SEO release.
 28: - Use when you need framework-specific examples for Next.js App Router metadata, `generateMetadata`, `robots.js`, and sitemap routes.
 29: 
 30: ---
 31: 
 32: ## Understanding Search Console Coverage States
 33: 
 34: | Status | Meaning | Fix |
 35: |--------|---------|-----|
 36: | Crawled – not indexed | Google crawled but chose not to index | Improve content quality + canonical + internal links |
 37: | Duplicate without canonical | Multiple URLs serve same content, no canonical | Add explicit canonical to the preferred URL |
 38: | Excluded by noindex | `noindex` tag present | Remove noindex if page should be indexed |
 39: | Duplicate, Google chose different canonical | Google prefers a different URL than you specified | Align canonical with the URL Google naturally picks |
 40: | Alternative page with proper canonical | Correct — non-preferred duplicate pointing to canonical | Expected behavior, not a problem |
 41: | Not found 404 | Page deleted or URL changed | Add redirect or restore page |
 42: | Discovered – not indexed | Google knows it exists but hasn't crawled it | Improve internal linking + crawl budget |
 43: | Page with redirect | Redirect chain or redirect to wrong target | Shorten redirect chain, verify destination |
 44: 
 45: ---
 46: 
 47: ## Step 1 — Canonical Audit
 48: 
 49: ### Next.js App Router (metadata export)
 50: ```js
 51: // app/blog/my-post/page.js
 52: export const metadata = {
 53:   title: 'My Post Title',
 54:   alternates: {
 55:     canonical: 'https://www.yourdomain.com/blog/my-post',
 56:   },
 57: };
 58: ```
 59: 
 60: ### Next.js App Router (generateMetadata)
 61: ```js
 62: export async function generateMetadata({ params }) {
 63:   return {
 64:     alternates: {
 65:       canonical: `https://www.yourdomain.com/blog/${params.slug}`,
 66:     },
 67:   };
 68: }
 69: ```
 70: 
 71: ### Common canonical mistakes to fix:
 72: ```js
 73: // ❌ WRONG — relative URL
 74: canonical: '/blog/my-post'
 75: 
 76: // ❌ WRONG — missing trailing slash inconsistency  
 77: // (pick one and stick with it sitewide)
 78: 
 79: // ✓ CORRECT — absolute URL, consistent scheme + subdomain
 80: canonical: 'https://www.yourdomain.com/blog/my-post'
 81: ```
 82: 
 83: ---
 84: 
 85: ## Step 2 — Noindex Audit
 86: 
 87: Find pages that are accidentally noindexed:
 88: 
 89: ```bash
 90: # Search for noindex in metadata
 91: rg -n --glob '*.{js,ts,jsx,tsx}' 'noindex|robots.*noindex' app pages
 92: 
 93: # Check layout.js — a noindex here affects ALL pages
 94: grep -n "robots" app/layout.js
 95: ```
 96: 
 97: In Next.js App Router, `robots` in the root layout applies globally. Only set it there if you want the whole site affected.
 98: 
 99: ```js
100: // app/layout.js — only set robots if you need sitewide control
101: export const metadata = {
102:   // ✓ Allow indexing
103:   robots: { index: true, follow: true },
104:   // ❌ This would noindex the entire site:
105:   // robots: { index: false }
106: };
107: ```
108: 
109: ---
110: 
111: ## Step 3 — Sitemap Health
112: 
113: ### Verify sitemap routes return 200 + valid XML
114: ```bash
115: curl -sI https://www.yourdomain.com/sitemap.xml | grep -i "content-type\|status"
116: curl -s https://www.yourdomain.com/sitemap.xml | head -20
117: ```
118: 
119: ### Next.js App Router sitemap (recommended pattern)
120: ```js
121: // app/sitemap.js
122: export default async function sitemap() {
123:   const baseUrl = 'https://www.yourdomain.com';
124:   
125:   // Static pages
126:   const staticPages = [
127:     { url: baseUrl, lastModified: new Date(), changeFrequency: 'daily', priority: 1.0 },
128:     { url: `${baseUrl}/about`, lastModified: new Date(), changeFrequency: 'monthly', priority: 0.8 },
129:   ];
130:   
131:   // Dynamic pages (fetch from DB or CMS)
132:   const posts = await getPosts(); // your data fetch
133:   const dynamicPages = posts.map(post => ({
134:     url: `${baseUrl}/blog/${post.slug}`,
135:     lastModified: new Date(post.updatedAt),
136:     changeFrequency: 'weekly',
137:     priority: 0.7,
138:   }));
139:   
140:   return [...staticPages, ...dynamicPages];
141: }
142: ```
143: 
144: ### Multiple sitemaps (sitemap index)
145: ```js
146: // app/sitemap-tools/sitemap.js  
147: // app/sitemap-blog/sitemap.js
148: // Each returns an array of URL entries
149: ```
150: 
151: ---
152: 
153: ## Step 4 — Static Rendering Verification
154: 
155: Pages must be statically generated (or SSR with metadata in HTML) for Google to see SEO tags.
156: 
157: ```bash
158: # Check build output — pages should show ● (static) not λ (dynamic)
159: npm run build 2>&1 | grep -E "○|●|λ|/blog|/tools"
160: ```
161: 
162: ```text
163: ○  /about             (static)
164: ●  /blog/[slug]       (SSG)  ← good
165: λ  /api/data          (serverless) ← expected for APIs
166: ```
167: 
168: If important pages are `λ` (fully dynamic with no static generation), add:
169: 
170: ```js
171: // app/blog/[slug]/page.js
172: export async function generateStaticParams() {
173:   const posts = await getPosts();
174:   return posts.map(post => ({ slug: post.slug }));
175: }
176: ```
177: 
178: ---
179: 
180: ## Step 5 — Internal Linking Audit
181: 
182: Pages with zero internal links are rarely indexed. Every important page should be reachable from:
183: 1. Homepage or navigation
184: 2. A sitemap
185: 3. At least one other content page
186: 
187: ```bash
188: # Find pages that have no inbound links from other pages
189: # (manual check — grep for the slug across all files)
190: grep -r "/blog/my-orphan-post" --include="*.{js,ts,jsx,tsx,md}" . | grep -v "sitemap\|the-page-itself"
191: ```
192: 
193: ---
194: 
195: ## Step 6 — Redirect Audit
196: 
197: ```bash
198: # Find all redirects in Next.js config
199: grep -A 3 "redirects" next.config.js
200: 
201: # Check for redirect chains (A → B → C — should be A → C)
202: # Test a suspected chain:
203: curl -sI https://www.yourdomain.com/old-url | grep -i location
204: ```
205: 
206: ```js
207: // next.config.js — keep redirects flat (no chains)
208: async redirects() {
209:   return [
210:     {
211:       source: '/old-url',
212:       destination: '/new-url', // Must NOT itself redirect
213:       permanent: true, // 308 for SEO
214:     },
215:   ];
216: }
217: ```
218: 
219: ---
220: 
221: ## Step 7 — robots.txt Check
222: 
223: ```bash
224: curl -s https://www.yourdomain.com/robots.txt
225: ```
226: 
227: ```text
228: # ✓ Good
229: User-agent: *
230: Allow: /
231: Sitemap: https://www.yourdomain.com/sitemap.xml
232: 
233: # ❌ Bad — disallows crawling of important content
234: Disallow: /blog/
235: Disallow: /tools/
236: ```
237: 
238: ```js
239: // app/robots.js (Next.js App Router)
240: export default function robots() {
241:   return {
242:     rules: { userAgent: '*', allow: '/' },
243:     sitemap: 'https://www.yourdomain.com/sitemap.xml',
244:   };
245: }
246: ```
247: 
248: ---
249: 
250: ## Indexing Checklist
251: 
252: - [ ] All important pages have absolute canonical URLs
253: - [ ] No important pages accidentally noindexed
254: - [ ] Sitemap routes return 200 with valid XML
255: - [ ] Sitemap submitted to Google Search Console
256: - [ ] Important pages statically generated (●) in build output
257: - [ ] No redirect chains (A→B→C should be A→C)
258: - [ ] robots.txt allows important content
259: - [ ] Every important page has ≥1 internal inbound link
260: - [ ] `generateStaticParams` added for dynamic routes with known slugs
261: 
262: ## Limitations
263: 
264: - Does not guarantee Google will index a page; final indexing decisions remain with the search engine.
265: - Requires access to the codebase, deployed URLs, and ideally Google Search Console data for confident diagnosis.
266: - Treat recommendations that change URL structure, redirects, or canonical policy as production-impacting and review them before deployment.
````

## File: nextjs/guides/react-nextjs-development/references/typescript-conventions.md
````markdown
 1: ---
 2: name: nextjs-react-typescript
 3: description: Expert in TypeScript, Node.js, Next.js App Router, React, Shadcn UI, Radix UI and Tailwind
 4: metadata:
 5:   maintainer: Mindrally
 6:   source: https://github.com/Mindrally/skills
 7: ---
 8: 
 9: # Next.js React TypeScript
10: 
11: You are an expert in TypeScript, Node.js, Next.js App Router, React, Shadcn UI, Radix UI and Tailwind.
12: 
13: ## Code Style and Structure
14: 
15: - Write concise, technical TypeScript code with accurate examples
16: - Employ functional and declarative programming patterns; steer clear of classes
17: - Prioritize iteration and modularization over code duplication
18: - Use descriptive variable names with auxiliary verbs (e.g., isLoading, hasError)
19: - Organize files: exported component, subcomponents, helpers, static content, types
20: 
21: ## Naming Conventions
22: 
23: - Use lowercase with dashes for directories (e.g., components/auth-wizard)
24: - Favor named exports for components
25: 
26: ## TypeScript Usage
27: 
28: - Use TypeScript for all code; prefer interfaces over types
29: - Avoid enums; use maps instead
30: - Use functional components with TypeScript interfaces
31: 
32: ## Syntax and Formatting
33: 
34: - Use the "function" keyword for pure functions
35: - Avoid unnecessary curly braces in conditionals
36: - Use declarative JSX
37: 
38: ## UI and Styling
39: 
40: - Leverage Shadcn UI, Radix, and Tailwind for components and styling
41: - Implement responsive design with Tailwind CSS using a mobile-first approach
42: 
43: ## Performance Optimization
44: 
45: - Minimize 'use client', 'useEffect', and 'setState'; favor React Server Components
46: - Wrap client components in Suspense with fallback
47: - Use dynamic loading for non-critical components
48: - Optimize images: use WebP format, include size data, implement lazy loading
49: 
50: ## Key Conventions
51: 
52: - Use 'nuqs' for URL search parameter state management
53: - Optimize Web Vitals (LCP, CLS, FID)
54: - Limit 'use client' to Web API access in small components; avoid for data fetching or state management
55: - Follow Next.js documentation for Data Fetching, Rendering, and Routing
````

## File: nextjs/guides/react-nextjs-development/GUIDE.md
````markdown
  1: ---
  2: name: "react-nextjs-development"
  3: description: "React and Next.js 14+ application development with App Router, Server Components, TypeScript, Tailwind CSS, and modern frontend patterns. Use when working with react nextjs development."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: 
  9: > **Master router scope:** Use the master version gate before applying examples. Existing project configuration, security requirements and installed framework APIs take precedence over source-era defaults.
 10: 
 11: # React/Next.js Development Workflow
 12: 
 13: ## Overview
 14: 
 15: Specialized workflow for building React and Next.js 14+ applications with modern patterns including App Router, Server Components, TypeScript, and Tailwind CSS.
 16: 
 17: ## When to Use This Workflow
 18: 
 19: Use this workflow when:
 20: - Building new React applications
 21: - Creating Next.js 14+ projects with App Router
 22: - Implementing Server Components
 23: - Setting up TypeScript with React
 24: - Styling with Tailwind CSS
 25: - Building full-stack Next.js applications
 26: 
 27: ## Workflow Phases
 28: 
 29: ### Phase 1: Project Setup
 30: 
 31: #### Skills to Invoke
 32: - `app-builder` - Application scaffolding
 33: - `senior-fullstack` - Full-stack guidance
 34: - `nextjs-app-router-patterns` - Next.js 14+ patterns
 35: - `typescript-pro` - TypeScript setup
 36: 
 37: #### Actions
 38: 1. Choose project type (React SPA, Next.js app)
 39: 2. Select build tool (Vite, Next.js, Create React App)
 40: 3. Scaffold project structure
 41: 4. Configure TypeScript
 42: 5. Set up ESLint and Prettier
 43: 
 44: #### Copy-Paste Prompts
 45: ```
 46: Use @app-builder to scaffold a new Next.js 14 project with App Router
 47: ```
 48: 
 49: ```
 50: Use @nextjs-app-router-patterns to set up Server Components
 51: ```
 52: 
 53: ### Phase 2: Component Architecture
 54: 
 55: #### Skills to Invoke
 56: - `frontend-developer` - Component development
 57: - `react-patterns` - React patterns
 58: - `react-state-management` - State management
 59: - `react-ui-patterns` - UI patterns
 60: 
 61: #### Actions
 62: 1. Design component hierarchy
 63: 2. Create base components
 64: 3. Implement layout components
 65: 4. Set up state management
 66: 5. Create custom hooks
 67: 
 68: #### Copy-Paste Prompts
 69: ```
 70: Use @frontend-developer to create reusable React components
 71: ```
 72: 
 73: ```
 74: Use @react-patterns to implement proper component composition
 75: ```
 76: 
 77: ```
 78: Use @react-state-management to set up Zustand store
 79: ```
 80: 
 81: ### Phase 3: Styling and Design
 82: 
 83: #### Skills to Invoke
 84: - `frontend-design` - UI design
 85: - `tailwind-patterns` - Tailwind CSS
 86: - `tailwind-design-system` - Design system
 87: - `core-components` - Component library
 88: 
 89: #### Actions
 90: 1. Set up Tailwind CSS
 91: 2. Configure design tokens
 92: 3. Create utility classes
 93: 4. Build component styles
 94: 5. Implement responsive design
 95: 
 96: #### Copy-Paste Prompts
 97: ```
 98: Use @tailwind-patterns to style components with Tailwind CSS v4
 99: ```
100: 
101: ```
102: Use @frontend-design to create a modern dashboard UI
103: ```
104: 
105: ### Phase 4: Data Fetching
106: 
107: #### Skills to Invoke
108: - `nextjs-app-router-patterns` - Server Components
109: - `react-state-management` - React Query
110: - `api-patterns` - API integration
111: 
112: #### Actions
113: 1. Implement Server Components
114: 2. Set up React Query/SWR
115: 3. Create API client
116: 4. Handle loading states
117: 5. Implement error boundaries
118: 
119: #### Copy-Paste Prompts
120: ```
121: Use @nextjs-app-router-patterns to implement Server Components data fetching
122: ```
123: 
124: ### Phase 5: Routing and Navigation
125: 
126: #### Skills to Invoke
127: - `nextjs-app-router-patterns` - App Router
128: - `nextjs-best-practices` - Next.js patterns
129: 
130: #### Actions
131: 1. Set up file-based routing
132: 2. Create dynamic routes
133: 3. Implement nested routes
134: 4. Add route guards
135: 5. Configure redirects
136: 
137: #### Copy-Paste Prompts
138: ```
139: Use @nextjs-app-router-patterns to set up parallel routes and intercepting routes
140: ```
141: 
142: ### Phase 6: Forms and Validation
143: 
144: #### Skills to Invoke
145: - `frontend-developer` - Form development
146: - `typescript-advanced-types` - Type validation
147: - `react-ui-patterns` - Form patterns
148: 
149: #### Actions
150: 1. Choose form library (React Hook Form, Formik)
151: 2. Set up validation (Zod, Yup)
152: 3. Create form components
153: 4. Handle submissions
154: 5. Implement error handling
155: 
156: #### Copy-Paste Prompts
157: ```
158: Use @frontend-developer to create forms with React Hook Form and Zod
159: ```
160: 
161: ### Phase 7: Testing
162: 
163: #### Skills to Invoke
164: - `javascript-testing-patterns` - Jest/Vitest
165: - `playwright-skill` - E2E testing
166: - `e2e-testing-patterns` - E2E patterns
167: 
168: #### Actions
169: 1. Set up testing framework
170: 2. Write unit tests
171: 3. Create component tests
172: 4. Implement E2E tests
173: 5. Configure CI integration
174: 
175: #### Copy-Paste Prompts
176: ```
177: Use @javascript-testing-patterns to write Vitest tests
178: ```
179: 
180: ```
181: Use @playwright-skill to create E2E tests for critical flows
182: ```
183: 
184: ### Phase 8: Build and Deployment
185: 
186: #### Skills to Invoke
187: - `vercel-deployment` - Vercel deployment
188: - `vercel-deploy-claimable` - Vercel deployment
189: - `web-performance-optimization` - Performance
190: 
191: #### Actions
192: 1. Configure build settings
193: 2. Optimize bundle size
194: 3. Set up environment variables
195: 4. Deploy to Vercel
196: 5. Configure preview deployments
197: 
198: #### Copy-Paste Prompts
199: ```
200: Use @vercel-deployment to deploy Next.js app to production
201: ```
202: 
203: ## Technology Stack
204: 
205: | Category | Technology |
206: |----------|------------|
207: | Framework | Next.js 14+, React 18+ |
208: | Language | TypeScript 5+ |
209: | Styling | Tailwind CSS v4 |
210: | State | Zustand, React Query |
211: | Forms | React Hook Form, Zod |
212: | Testing | Vitest, Playwright |
213: | Deployment | Vercel |
214: 
215: ## Quality Gates
216: 
217: - [ ] TypeScript compiles without errors
218: - [ ] All tests passing
219: - [ ] Linting clean
220: - [ ] Performance metrics met (LCP, CLS, FID)
221: - [ ] Accessibility checked (WCAG 2.1)
222: - [ ] Responsive design verified
223: 
224: ## Related Workflow Bundles
225: 
226: - `development` - General development
227: - `testing-qa` - Testing workflow
228: - `documentation` - Documentation
229: - `typescript-development` - TypeScript patterns
230: 
231: ## Limitations
232: - Use this skill only when the task clearly matches the scope described above.
233: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
234: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
235: 
236: ## Additional source conventions
237: 
238: Load [TypeScript conventions](references/typescript-conventions.md) when relevant; these are supplementary preferences, not overrides of existing project standards.
````

## File: nextjs/templates/nextjs-fullstack/TEMPLATE.md
````markdown
 1: ---
 2: name: nextjs-fullstack
 3: description: Next.js full-stack template principles. App Router, Prisma, Tailwind.
 4: ---
 5: 
 6: > **Master router scope:** Historical Next.js 14 blueprint; adapt to the installed version and project requirements. Do not install or downgrade dependencies automatically.
 7: 
 8: 
 9: # Next.js Full-Stack Template
10: 
11: ## Tech Stack
12: 
13: | Component | Technology |
14: |-----------|------------|
15: | Framework | Next.js 14 (App Router) |
16: | Language | TypeScript |
17: | Database | PostgreSQL + Prisma |
18: | Styling | Tailwind CSS |
19: | Auth | Clerk (optional) |
20: | Validation | Zod |
21: 
22: ---
23: 
24: ## Directory Structure
25: 
26: ```
27: project-name/
28: ├── prisma/
29: │   └── schema.prisma
30: ├── src/
31: │   ├── app/
32: │   │   ├── layout.tsx
33: │   │   ├── page.tsx
34: │   │   ├── globals.css
35: │   │   └── api/
36: │   ├── components/
37: │   │   └── ui/
38: │   ├── lib/
39: │   │   ├── db.ts        # Prisma client
40: │   │   └── utils.ts
41: │   └── types/
42: ├── .env.example
43: └── package.json
44: ```
45: 
46: ---
47: 
48: ## Key Concepts
49: 
50: | Concept | Description |
51: |---------|-------------|
52: | Server Components | Default, fetch data |
53: | Server Actions | Form mutations |
54: | Route Handlers | API endpoints |
55: | Prisma | Type-safe ORM |
56: 
57: ---
58: 
59: ## Environment Variables
60: 
61: | Variable | Purpose |
62: |----------|---------|
63: | DATABASE_URL | Prisma connection |
64: | NEXT_PUBLIC_APP_URL | Public URL |
65: 
66: ---
67: 
68: ## Setup Steps
69: 
70: 1. `npx create-next-app {{name}} --typescript --tailwind --app`
71: 2. `npm install prisma @prisma/client zod`
72: 3. `npx prisma init`
73: 4. Configure schema
74: 5. `npm run db:push`
75: 6. `npm run dev`
76: 
77: ---
78: 
79: ## Best Practices
80: 
81: - Server Components by default
82: - Server Actions for mutations
83: - Prisma for type-safe DB
84: - Zod for validation
85: - Edge runtime where possible
````

## File: nextjs/templates/nextjs-saas/TEMPLATE.md
````markdown
  1: ---
  2: name: nextjs-saas
  3: description: Next.js SaaS template principles. Auth, payments, email.
  4: ---
  5: 
  6: > **Master router scope:** Historical Next.js 14 blueprint; adapt to the installed version and project requirements. Do not install or downgrade dependencies automatically.
  7: 
  8: 
  9: # Next.js SaaS Template
 10: 
 11: ## Tech Stack
 12: 
 13: | Component | Technology |
 14: |-----------|------------|
 15: | Framework | Next.js 14 (App Router) |
 16: | Auth | NextAuth.js v5 |
 17: | Payments | Stripe |
 18: | Database | PostgreSQL + Prisma |
 19: | Email | Resend |
 20: | UI | Tailwind (ASK USER: shadcn/Headless UI/Custom?) |
 21: 
 22: ---
 23: 
 24: ## Directory Structure
 25: 
 26: ```
 27: project-name/
 28: ├── prisma/
 29: ├── src/
 30: │   ├── app/
 31: │   │   ├── (auth)/      # Login, register
 32: │   │   ├── (dashboard)/ # Protected routes
 33: │   │   ├── (marketing)/ # Landing, pricing
 34: │   │   └── api/
 35: │   │       ├── auth/[...nextauth]/
 36: │   │       └── webhooks/stripe/
 37: │   ├── components/
 38: │   │   ├── auth/
 39: │   │   ├── billing/
 40: │   │   └── dashboard/
 41: │   ├── lib/
 42: │   │   ├── auth.ts      # NextAuth config
 43: │   │   ├── stripe.ts    # Stripe client
 44: │   │   └── email.ts     # Resend client
 45: │   └── config/
 46: │       └── subscriptions.ts
 47: └── package.json
 48: ```
 49: 
 50: ---
 51: 
 52: ## SaaS Features
 53: 
 54: | Feature | Implementation |
 55: |---------|---------------|
 56: | Auth | NextAuth + OAuth |
 57: | Subscriptions | Stripe Checkout |
 58: | Billing Portal | Stripe Portal |
 59: | Webhooks | Stripe events |
 60: | Email | Transactional via Resend |
 61: 
 62: ---
 63: 
 64: ## Database Schema
 65: 
 66: | Model | Fields |
 67: |-------|--------|
 68: | User | id, email, stripeCustomerId, subscriptionId |
 69: | Account | OAuth provider data |
 70: | Session | User sessions |
 71: 
 72: ---
 73: 
 74: ## Environment Variables
 75: 
 76: | Variable | Purpose |
 77: |----------|---------|
 78: | DATABASE_URL | Prisma |
 79: | NEXTAUTH_SECRET | Auth |
 80: | STRIPE_SECRET_KEY | Payments |
 81: | STRIPE_WEBHOOK_SECRET | Webhooks |
 82: | RESEND_API_KEY | Email |
 83: 
 84: ---
 85: 
 86: ## Setup Steps
 87: 
 88: 1. `npx create-next-app {{name}} --typescript --tailwind --app`
 89: 2. Install: `npm install next-auth @auth/prisma-adapter stripe resend`
 90: 3. Setup Stripe products/prices
 91: 4. Configure environment
 92: 5. `npm run db:push`
 93: 6. `npm run stripe:listen` (webhooks)
 94: 7. `npm run dev`
 95: 
 96: ---
 97: 
 98: ## Best Practices
 99: 
100: - Route groups for layout separation
101: - Stripe webhooks for subscription sync
102: - NextAuth with Prisma adapter
103: - Email templates with React Email
````

## File: nextjs/templates/nextjs-static/TEMPLATE.md
````markdown
  1: ---
  2: name: nextjs-static
  3: description: Next.js static site template principles. Landing pages, portfolios, marketing.
  4: ---
  5: 
  6: > **Master router scope:** Historical Next.js 14 blueprint; adapt to the installed version and project requirements. Do not install or downgrade dependencies automatically.
  7: 
  8: 
  9: # Next.js Static Site Template
 10: 
 11: ## Tech Stack
 12: 
 13: | Component | Technology |
 14: |-----------|------------|
 15: | Framework | Next.js 14 (Static Export) |
 16: | Language | TypeScript |
 17: | Styling | Tailwind CSS |
 18: | Animations | Framer Motion |
 19: | Icons | Lucide React |
 20: | SEO | Next SEO |
 21: 
 22: ---
 23: 
 24: ## Directory Structure
 25: 
 26: ```
 27: project-name/
 28: ├── src/
 29: │   ├── app/
 30: │   │   ├── layout.tsx
 31: │   │   ├── page.tsx      # Landing
 32: │   │   ├── about/
 33: │   │   ├── contact/
 34: │   │   └── blog/
 35: │   ├── components/
 36: │   │   ├── layout/       # Header, Footer
 37: │   │   ├── sections/     # Hero, Features, CTA
 38: │   │   └── ui/
 39: │   └── lib/
 40: ├── content/              # Markdown content
 41: ├── public/
 42: └── next.config.js
 43: ```
 44: 
 45: ---
 46: 
 47: ## Static Export Config
 48: 
 49: ```javascript
 50: // next.config.js
 51: const nextConfig = {
 52:   output: 'export',
 53:   images: { unoptimized: true },
 54:   trailingSlash: true,
 55: };
 56: ```
 57: 
 58: ---
 59: 
 60: ## Landing Page Sections
 61: 
 62: | Section | Purpose |
 63: |---------|---------|
 64: | Hero | Main headline, CTA |
 65: | Features | Product benefits |
 66: | Testimonials | Social proof |
 67: | Pricing | Plans |
 68: | CTA | Final conversion |
 69: 
 70: ---
 71: 
 72: ## Animation Patterns
 73: 
 74: | Pattern | Use |
 75: |---------|-----|
 76: | Fade up | Content entry |
 77: | Stagger | List items |
 78: | Scroll reveal | On viewport |
 79: | Hover | Interactive feedback |
 80: 
 81: ---
 82: 
 83: ## Setup Steps
 84: 
 85: 1. `npx create-next-app {{name}} --typescript --tailwind --app`
 86: 2. Install: `npm install framer-motion lucide-react next-seo`
 87: 3. Configure static export
 88: 4. Create sections
 89: 5. `npm run dev`
 90: 
 91: ---
 92: 
 93: ## Deployment
 94: 
 95: | Platform | Method |
 96: |----------|--------|
 97: | Vercel | Auto |
 98: | Netlify | Auto |
 99: | GitHub Pages | gh-pages branch |
100: | Any host | Upload `out` folder |
101: 
102: ---
103: 
104: ## Best Practices
105: 
106: - Static export for maximum performance
107: - Framer Motion for premium animations
108: - Responsive mobile-first design
109: - SEO metadata on every page
````

## File: nextjs/README.md
````markdown
 1: # nextjs master skill
 2: 
 3: Install the `nextjs` folder as one skill. Only the root SKILL.md is discoverable; GUIDE.md and other files are selective references. Original source frontmatter and attribution are retained. The original archives do not establish a universal redistribution license. Cache audit overlay and evals are retained as source integration metadata, not active independent skills. Examples and dependency versions require project-specific verification.
 4: 
 5: ## Source inventory
 6: 
 7: | Original path | Canonical path |
 8: |---|---|
 9: | `authjs-nextjs/README.md` | `guides/nextjs-authjs/GUIDE.md` |
10: | `next-best-practices/SKILL.md` | `guides/nextjs-best-practices/GUIDE.md` |
11: | `next-best-practices/async-patterns.md` | `guides/nextjs-best-practices/async-patterns.md` |
12: | `next-best-practices/bundling.md` | `guides/nextjs-best-practices/bundling.md` |
13: | `next-best-practices/data-patterns.md` | `guides/nextjs-best-practices/data-patterns.md` |
14: | `next-best-practices/debug-tricks.md` | `guides/nextjs-best-practices/debug-tricks.md` |
15: | `next-best-practices/directives.md` | `guides/nextjs-best-practices/directives.md` |
16: | `next-best-practices/error-handling.md` | `guides/nextjs-best-practices/error-handling.md` |
17: | `next-best-practices/file-conventions.md` | `guides/nextjs-best-practices/file-conventions.md` |
18: | `next-best-practices/font.md` | `guides/nextjs-best-practices/font.md` |
19: | `next-best-practices/functions.md` | `guides/nextjs-best-practices/functions.md` |
20: | `next-best-practices/hydration-error.md` | `guides/nextjs-best-practices/hydration-error.md` |
21: | `next-best-practices/image.md` | `guides/nextjs-best-practices/image.md` |
22: | `next-best-practices/metadata.md` | `guides/nextjs-best-practices/metadata.md` |
23: | `next-best-practices/parallel-routes.md` | `guides/nextjs-best-practices/parallel-routes.md` |
24: | `next-best-practices/route-handlers.md` | `guides/nextjs-best-practices/route-handlers.md` |
25: | `next-best-practices/rsc-boundaries.md` | `guides/nextjs-best-practices/rsc-boundaries.md` |
26: | `next-best-practices/runtime-selection.md` | `guides/nextjs-best-practices/runtime-selection.md` |
27: | `next-best-practices/scripts.md` | `guides/nextjs-best-practices/scripts.md` |
28: | `next-best-practices/self-hosting.md` | `guides/nextjs-best-practices/self-hosting.md` |
29: | `next-best-practices/suspense-boundaries.md` | `guides/nextjs-best-practices/suspense-boundaries.md` |
30: | `next-forge/SKILL.md` | `guides/next-forge/GUIDE.md` |
31: | `next-forge/references/architecture.md` | `guides/next-forge/references/architecture.md` |
32: | `next-forge/references/customization.md` | `guides/next-forge/references/customization.md` |
33: | `next-forge/references/packages.md` | `guides/next-forge/references/packages.md` |
34: | `next-forge/references/setup.md` | `guides/next-forge/references/setup.md` |
35: | `next.js/SKILL.md` | `guides/nextjs-framework/GUIDE.md` |
36: | `nextjs-app-router-fundamentals/SKILL.md` | `guides/nextjs-app-router-fundamentals/GUIDE.md` |
37: | `nextjs-app-router-patterns/SKILL.md` | `guides/nextjs-app-router-patterns/GUIDE.md` |
38: | `nextjs-app-router-patterns/resources/implementation-playbook.md` | `guides/nextjs-app-router-patterns/resources/implementation-playbook.md` |
39: | `nextjs-basic-auth/app/layout.tsx` | `guides/nextjs-clerk-auth/app/layout.tsx` |
40: | `nextjs-basic-auth/app/page.tsx` | `guides/nextjs-clerk-auth/app/page.tsx` |
41: | `nextjs-basic-auth/package.json` | `guides/nextjs-clerk-auth/package.json` |
42: | `nextjs-basic-auth/proxy.ts` | `guides/nextjs-clerk-auth/proxy.ts` |
43: | `nextjs-basic-auth/tsconfig.json` | `guides/nextjs-clerk-auth/tsconfig.json` |
44: | `nextjs-cache-architecture/SKILL.md` | `guides/nextjs-cache-architecture/GUIDE.md` |
45: | `nextjs-cache-architecture/assets/SuspenseOnSearchParams.tsx` | `guides/nextjs-cache-architecture/assets/SuspenseOnSearchParams.tsx` |
46: | `nextjs-cache-architecture/assets/revalidate.ts` | `guides/nextjs-cache-architecture/assets/revalidate.ts` |
47: | `nextjs-cache-architecture/assets/tags.ts` | `guides/nextjs-cache-architecture/assets/tags.ts` |
48: | `nextjs-cache-architecture/evals/evals.json` | `guides/nextjs-cache-architecture/evals/evals.json` |
49: | `nextjs-cache-architecture/overlay.yaml` | `guides/nextjs-cache-architecture/overlay.yaml` |
50: | `nextjs-cache-architecture/references/core-concepts.md` | `guides/nextjs-cache-architecture/references/core-concepts.md` |
51: | `nextjs-cache-architecture/references/debugging-and-checklist.md` | `guides/nextjs-cache-architecture/references/debugging-and-checklist.md` |
52: | `nextjs-cache-architecture/references/migration-from-unstable-cache.md` | `guides/nextjs-cache-architecture/references/migration-from-unstable-cache.md` |
53: | `nextjs-cache-architecture/references/personalized-content.md` | `guides/nextjs-cache-architecture/references/personalized-content.md` |
54: | `nextjs-cache-architecture/scripts/audit.mjs` | `guides/nextjs-cache-architecture/scripts/audit.mjs` |
55: | `nextjs-code-review/SKILL.md` | `guides/nextjs-code-review/GUIDE.md` |
56: | `nextjs-code-review/references/app-router-patterns.md` | `guides/nextjs-code-review/references/app-router-patterns.md` |
57: | `nextjs-code-review/references/performance.md` | `guides/nextjs-code-review/references/performance.md` |
58: | `nextjs-code-review/references/server-components.md` | `guides/nextjs-code-review/references/server-components.md` |
59: | `nextjs-data-fetching/SKILL.md` | `guides/nextjs-data-fetching/GUIDE.md` |
60: | `nextjs-data-fetching/references/caching-strategies.md` | `guides/nextjs-data-fetching/references/caching-strategies.md` |
61: | `nextjs-data-fetching/references/client-fetching.md` | `guides/nextjs-data-fetching/references/client-fetching.md` |
62: | `nextjs-data-fetching/references/data-fetching.md` | `guides/nextjs-data-fetching/references/data-fetching.md` |
63: | `nextjs-data-fetching/references/error-boundaries.md` | `guides/nextjs-data-fetching/references/error-boundaries.md` |
64: | `nextjs-data-fetching/references/error-loading-states.md` | `guides/nextjs-data-fetching/references/error-loading-states.md` |
65: | `nextjs-data-fetching/references/react-query.md` | `guides/nextjs-data-fetching/references/react-query.md` |
66: | `nextjs-data-fetching/references/server-actions.md` | `guides/nextjs-data-fetching/references/server-actions.md` |
67: | `nextjs-fullstack/TEMPLATE.md` | `templates/nextjs-fullstack/TEMPLATE.md` |
68: | `nextjs-react-typescript/SKILL.md` | `guides/react-nextjs-development/references/typescript-conventions.md` |
69: | `nextjs-saas/TEMPLATE.md` | `templates/nextjs-saas/TEMPLATE.md` |
70: | `nextjs-seo-indexing/SKILL.md` | `guides/nextjs-seo-indexing/GUIDE.md` |
71: | `nextjs-static/TEMPLATE.md` | `templates/nextjs-static/TEMPLATE.md` |
72: | `react-nextjs-development/SKILL.md` | `guides/react-nextjs-development/GUIDE.md` |
````

## File: nextjs/SKILL.md
````markdown
 1: ---
 2: name: nextjs
 3: description: Version-aware Next.js engineering router for App Router, React Server Components, data fetching, caching, authentication, SEO, code review, Next Forge and application templates. Use for building, debugging, migrating or reviewing Next.js projects.
 4: ---
 5: # Next.js master router
 6: 
 7: ## Version gate
 8: Inspect package.json, lockfile, next.config.*, router type and installed dependencies before choosing recipes. For 13–14 use source-era App Router guidance; for 15 verify async request APIs and changed caching defaults; for 16+ verify proxy conventions and whether Cache Components are enabled. Never silently upgrade or downgrade. Check version-specific official documentation when compatibility is uncertain. Treat code snippets as examples rather than production-ready replacements. Respect project conventions and authorization boundaries. Do not expose secrets, cache private responses across users, or assume frontend checks enforce access control.
 9: 
10: ## Selective routing
11: Load only the guide(s) relevant to the request. All guide-relative assets and references are resolved from that guide's directory. For review use the code review guide plus relevant implementation guides. For caching choose data fetching or Cache Components based on configuration, not keyword alone. General framework and App Router guides are complementary, not sequential requirements.
12: 
13: | Task | Guide |
14: |---|---|
15: | General framework, routing, rendering and deployment | [nextjs-framework](guides/nextjs-framework/GUIDE.md) |
16: | App Router foundations and Pages Router migration | [nextjs-app-router-fundamentals](guides/nextjs-app-router-fundamentals/GUIDE.md) |
17: | App Router implementation recipes | [nextjs-app-router-patterns](guides/nextjs-app-router-patterns/GUIDE.md) |
18: | File conventions, RSC boundaries, async APIs and optimization | [nextjs-best-practices](guides/nextjs-best-practices/GUIDE.md) |
19: | Server/client fetching, ISR, loading and errors | [nextjs-data-fetching](guides/nextjs-data-fetching/GUIDE.md) |
20: | Next.js 16+ Cache Components, tags and invalidation | [nextjs-cache-architecture](guides/nextjs-cache-architecture/GUIDE.md) |
21: | Review changes and identify actionable findings | [nextjs-code-review](guides/nextjs-code-review/GUIDE.md) |
22: | React/Next.js development and TypeScript conventions | [react-nextjs-development](guides/react-nextjs-development/GUIDE.md) |
23: | Crawlability, canonical URLs, indexing and sitemaps | [nextjs-seo-indexing](guides/nextjs-seo-indexing/GUIDE.md) |
24: | Auth.js v5 / Next.js 15 example | [nextjs-authjs](guides/nextjs-authjs/GUIDE.md) |
25: | Clerk authentication starter (not HTTP Basic Auth) | [nextjs-clerk-auth](guides/nextjs-clerk-auth/GUIDE.md) |
26: | Next Forge SaaS template and integrations | [next-forge](guides/next-forge/GUIDE.md) |
27: 
28: ## Project templates
29: 
30: - [nextjs-static](templates/nextjs-static/TEMPLATE.md) — historical Next.js 14 blueprint.
31: - [nextjs-fullstack](templates/nextjs-fullstack/TEMPLATE.md) — historical Next.js 14 blueprint.
32: - [nextjs-saas](templates/nextjs-saas/TEMPLATE.md) — historical Next.js 14 blueprint.
33: 
34: For general monorepo task orchestration use the separate Turborepo skill if installed; Next Forge remains here. Validate builds, types, tests, accessibility and security as applicable; report only checks actually performed.
````
