# Adaptive Visual & Contextual Merchandising

Merchandise the anticipated stay. Treat seasonal imagery, benefit order, narrative, room rankings and offer placement as a governed content system rather than an arbitrary redesign.

## 1. Data and content design

Match by property, room/building ID, stay date range in local time, season/conditions, guest-declared intent, party, LOS, verified feature and asset eligibility. Default to a curated brand-neutral experience when context is unknown. For multi-season stays choose representative approved imagery or allow seasonal browsing; do not imply forecast certainty.

Content registry fields: asset ID, property/room association, source image/rights, season, capture/creation date, original/edited provenance, approved physical features, asset status, alt text, crop focal point, aspect ratio, locales, approval/expiry, fallback. Benefits have attribute IDs, short/long copy, audience/intent, locale, available seasons, operating hours, verified restrictions, priority and approval. Use CMS/DAM storage; version content, CDN transformations, cache by non-sensitive context, avoid exposing personal data.

Selection order: hard inventory/eligibility/accessibility requirements → approved brand/content and verified feature match → stay-date relevance → declared intent/LOS relevance → stable tie-breaker. Keep all relevant attributes accessible and allow reset to general content. Do not infer sensitive traits, use hidden personalized pricing or suppress required disclosures.

## 2. Practical seasonal variants

| Stay context | Visual direction | Benefit order / copy |
|---|---|---|
| Winter mountain escape | Verified snow-season landscapes, fireside interiors, warm textures | Fireplace (if present), indoor activities, cozy dining, winter travel logistics |
| Summer | Genuine green landscapes, outdoor dining, trails and open-air spaces | Hiking, patios, local activities, evening gathering |
| Autumn | Verified foliage archives, crisp natural palette, seasonal outdoor settings | Scenic walks, seasonal dining and quiet retreats |
| Spring | Genuine spring woodland/river imagery | Nature, restoration and seasonal activities |

Use original seasonal photos when possible. AI-assisted image transformations require rights, brand and property approval, original source reference, visual comparison, artifact inspection and transparent illustrative labeling where appropriate. Never create an unverified view through a window, add a fireplace, expand a room, invent landscape access or guarantee weather/snow. Use neutral fallback when accurate imagery is unavailable. Visualize scenes with actual architecture and features; separate inspirational content from factual room photos.

## 3. Intent and length-of-stay adaptation

Corporate variant: verified Wi-Fi/workspace, early breakfast, flexible terms and concise flow. Leisure variant: atmosphere, activities, local dining and relaxation. Long-stay: storage, kitchenette, laundry, housekeeping schedule, weekly/total pricing and actual extended-stay benefits; thresholds configurable. Family, romantic, wedding, solo and accessibility contexts use [guest decision intelligence](guest-decision-intelligence.md). Base room facts and price/eligibility do not change merely because the copy changes. Allow guests to override the intent and view all features.

## 4. Layout ideas and implementation

- Date-conditioned hero and room-card image plus plain factual title and verified attributes.
- Benefits carousel/shortlist ("Why this works for your stay") with keyboard and reduced-motion support; no mandatory animation.
- Same room, alternate narrative panels on desktop; mobile concise chips with detail disclosure. Preserve consistent comparison rows and total price.
- Policy timelines showing actual calendar dates and local property time with payment amounts, due dates, refunds and terms; compare flexible and prepaid or display an accessible table when more suitable.
- Deliver variant rules, content fields, source/approval pipeline, rendering fallbacks and loading budget; optimize image widths/format and reserve aspect ratio, test low bandwidth, alt text and visual contrast.

## 5. Test and validate

Stable assignment within eligible declared-intent/season cohort. Compare baseline against image-only, copy-only, benefit-order or complete experience variants as traffic supports; avoid confounding seasons or rate changes. Primary metric realized contribution or bookings per eligible session. Guardrails: page speed, image misrepresentation complaints, accessibility, cancellation, rate parity and merchandising consistency. Include unknown dates, season boundary, missing asset, sold out, inaccessible room, unsupported activity, multiple languages and device tests. Claims about conversion are hypotheses until validated.
