---
name: cloudflare-extended
description: Supplemental Cloudflare reference library for infrastructure as code, extended security, networking, analytics, realtime, email, APIs, Workers platform features, caching, Vinext implementation patterns and optional Membrane integration. Use alongside official Cloudflare skills when these specific local references are useful.
---
# Cloudflare Extended

This locally assembled supplement is not an official Cloudflare release. Start with the official `cloudflare` skill or the applicable upstream specialist. Prefer current official documentation, installed versions, and live account configuration over these historical notes. Do not load the entire library. Read the relevant product README and only its necessary supporting files. The official MCP remains the default for authorized account operations.

## Product routing

| Product | Local reference |
|---|---|
| terraform | [terraform](references/infrastructure-as-code/terraform/README.md) |
| pulumi | [pulumi](references/infrastructure-as-code/pulumi/README.md) |
| c3 | [c3](references/infrastructure-as-code/c3/README.md) |
| workerd | [workerd](references/infrastructure-as-code/workerd/README.md) |
| api-shield | [api-shield](references/extended-products/security/api-shield/README.md) |
| bot-management | [bot-management](references/extended-products/security/bot-management/README.md) |
| ddos | [ddos](references/extended-products/security/ddos/README.md) |
| turnstile | [turnstile](references/extended-products/security/turnstile/README.md) |
| argo-smart-routing | [argo-smart-routing](references/extended-products/networking/argo-smart-routing/README.md) |
| network-interconnect | [network-interconnect](references/extended-products/networking/network-interconnect/README.md) |
| spectrum | [spectrum](references/extended-products/networking/spectrum/README.md) |
| workers-vpc | [workers-vpc](references/extended-products/networking/workers-vpc/README.md) |
| workers-for-platforms | [workers-for-platforms](references/extended-products/workers/workers-for-platforms/README.md) |
| workers-playground | [workers-playground](references/extended-products/workers/workers-playground/README.md) |
| snippets | [snippets](references/extended-products/workers/snippets/README.md) |
| do-storage | [do-storage](references/extended-products/workers/do-storage/README.md) |
| analytics-engine | [analytics-engine](references/extended-products/analytics/analytics-engine/README.md) |
| web-analytics | [web-analytics](references/extended-products/analytics/web-analytics/README.md) |
| zaraz | [zaraz](references/extended-products/analytics/zaraz/README.md) |
| realtimekit | [realtimekit](references/extended-products/realtime/realtimekit/README.md) |
| realtime-sfu | [realtime-sfu](references/extended-products/realtime/realtime-sfu/README.md) |
| turn | [turn](references/extended-products/realtime/turn/README.md) |
| email-routing | [email-routing](references/extended-products/email/email-routing/README.md) |
| email-workers | [email-workers](references/extended-products/email/email-workers/README.md) |
| api | [api](references/extended-products/api/api/README.md) |
| graphql-api | [graphql-api](references/extended-products/api/graphql-api/README.md) |
| cache-reserve | [cache-reserve](references/extended-products/caching/cache-reserve/README.md) |

## Optional implementation references

- [Implementation artifacts](references/implementation-patterns/README.md): extracted Vinext KV caching and traffic-aware prerendering modules, not executable standalone packages.
- [Membrane integration](references/membrane-integration/GUIDE.md): alternative third-party authentication and API workflow, only with user authorization.
- [Source inventory and limitations](references/source-inventory.md): provenance and link repairs.

For missing or obsolete product details, consult https://developers.cloudflare.com/ or the official Cloudflare MCP. Do not infer current API support from old snapshots. Preserve project permissions, review changes before writes, and never embed credentials.
