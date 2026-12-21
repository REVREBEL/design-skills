This file is a merged representation of a subset of the codebase, containing files not matching ignore patterns, combined into a single document by Repomix.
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
- Files matching these patterns are excluded: *.test.ts, docs/**, *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
assets/
  cms-schema-definitions.graphql
  component-spec-template.md
  design-brief-template.md
  design-token-schema.json
  pms-data-mapping.json
  quality-verification-checklist.md
  ux-audit-template.md
  wcag-audit-matrix.csv
evals/
  evaluation-rubric.md
  expected-behaviors.md
  test-cases.json
examples/
  aesop.md
  aman-resorts.md
  apple.md
  belmond-lvmh.md
  cheval-blanc.md
  hermes.md
  rimowa.md
  rosewood-hotels.md
  the-row.md
  toteme.md
patterns/
  accessible-inputs.md
  editorial-grid.md
  experiential-filters.md
  minimalist-header.md
  mobile-booking-flow.md
  pre-arrival-portal.md
  rate-cards.md
  search-capsule.md
  spatial-media-gallery.md
  spatial-overview-panel.md
references/
  00-source-provenance.md
  01-design-philosophy.md
  02-visual-aesthetics-and-mechanics.md
  03-typography-and-layout.md
  04-spatial-media-and-photography.md
  05-homepage-and-portfolio-architecture.md
  06-guest-journeys-and-discovery.md
  07-progressive-room-discovery.md
  08-sludge-elimination-and-rate-design.md
  09-motion-and-restrained-animation.md
  10-responsive-mobile-ergonomics.md
  11-design-systems-and-tokens.md
  12-headless-content-modeling.md
  13-technology-and-headless-architecture.md
  14-technical-quality-gates-and-accessibility.md
  15-plain-language-naming-taxonomy.md
  16-evidence-research-index.md
  17-anti-patterns-and-decision-rules.md
  18-editorial-art-direction.md
scripts/
  audit-accessibility.sh
  audit-performance.sh
  README.md
  validate-design-tokens.py
workflows/
  api-orchestration.md
  competitive-ux-audit.md
  component-building.md
  creative-direction-development.md
  design-system-setup.md
  editorial-design-critique.md
  frontend-production.md
  information-architecture.md
  layout-wireframing.md
  performance-and-conversion-audit.md
  stakeholder-discovery.md
README.md
references.zip
SKILL.md
````

# Files

## File: assets/cms-schema-definitions.graphql
````graphql
  1: """
  2: Luxury Hospitality Headless CMS Schema Definitions
  3: Decoupled Content Architecture for Editorial Flagships
  4: """
  5: 
  6: type Property implements Node {
  7:   id: ID!
  8:   slug: String!
  9:   name: String!
 10:   brandSubTitle: String
 11:   tagline: String!
 12:   editorialSummary: String!
 13:   region: String!
 14:   country: String!
 15:   coordinates: GeoCoordinates!
 16:   heroMedia: MediaAsset!
 17:   spatialMediaGallery: [MediaAsset!]!
 18:   featuredRooms: [RoomCategory!]!
 19:   diningVenues: [DiningVenue!]!
 20:   wellnessOfferings: [WellnessOffering!]!
 21:   curatedExperiences: [Experience!]!
 22:   policies: PropertyPolicies!
 23:   directBookingPerks: [DirectPerk!]!
 24:   pmsPropertyId: String!
 25: }
 26: 
 27: type GeoCoordinates {
 28:   latitude: Float!
 29:   longitude: Float!
 30:   elevationMeters: Int
 31: }
 32: 
 33: type MediaAsset {
 34:   id: ID!
 35:   url: String!
 36:   altText: String!
 37:   caption: String
 38:   credit: String
 39:   aspectRatio: String! # e.g. "16:9", "4:3", "1:1"
 40:   mediaType: MediaType! # EDITORIAL_CROP, SPATIAL_WIDE, FLOOR_PLAN_SVG, AMBIENT_VIDEO
 41:   focalPoint: FocalPoint
 42:   dimensions: ImageDimensions!
 43:   colorPalette: [String!]
 44: }
 45: 
 46: enum MediaType {
 47:   EDITORIAL_CROP
 48:   SPATIAL_WIDE
 49:   FLOOR_PLAN_SVG
 50:   AMBIENT_VIDEO
 51: }
 52: 
 53: type FocalPoint {
 54:   x: Float!
 55:   y: Float!
 56: }
 57: 
 58: type ImageDimensions {
 59:   width: Int!
 60:   height: Int!
 61: }
 62: 
 63: type RoomCategory implements Node {
 64:   id: ID!
 65:   slug: String!
 66:   pmsRoomTypeId: String!
 67:   title: String!
 68:   subtitle: String
 69:   architecturalOverview: String!
 70:   tierLevel: RoomTier!
 71:   squareFootage: Int!
 72:   squareMeters: Int!
 73:   maxOccupancy: OccupancyLimits!
 74:   bedConfiguration: String!
 75:   viewOrientation: String!
 76:   floorPlanSvg: MediaAsset!
 77:   heroMedia: MediaAsset!
 78:   mediaGallery: [MediaAsset!]! # Enforces 30% detail crops / 70% wide shots
 79:   amenities: [Amenity!]!
 80:   includedServices: [String!]!
 81:   startingRate: Money!
 82: }
 83: 
 84: enum RoomTier {
 85:   GUEST_ROOM
 86:   SUITE
 87:   SPECIALTY_SUITE
 88:   VILLA
 89:   RESIDENCE
 90: }
 91: 
 92: type OccupancyLimits {
 93:   maxAdults: Int!
 94:   maxChildren: Int!
 95:   maxTotalOccupancy: Int!
 96:   rollawayBedAllowed: Boolean!
 97: }
 98: 
 99: type Money {
100:   amount: Float!
101:   currencyCode: String! # ISO 4217
102:   formattedAmount: String!
103: }
104: 
105: type RatePlan implements Node {
106:   id: ID!
107:   pmsRateCode: String! # e.g. "BAR-BB-NONREF"
108:   displayName: String! # Plain language: "Stay & Breakfast"
109:   headlineSummary: String!
110:   includedBenefits: [String!]!
111:   cancellationPolicy: CancellationTerms!
112:   paymentRequirement: PaymentTerms!
113:   isDirectExclusive: Boolean!
114: }
115: 
116: type CancellationTerms {
117:   isRefundable: Boolean!
118:   freeCancellationDeadlineHours: Int
119:   plainLanguageSummary: String!
120:   penaltyDetails: String
121: }
122: 
123: type PaymentTerms {
124:   depositRequiredPercent: Float!
125:   paymentDueTiming: PaymentTiming!
126:   plainLanguageSummary: String!
127: }
128: 
129: enum PaymentTiming {
130:   IMMEDIATE_AT_BOOKING
131:   UPON_CHECK_IN
132:   UPON_CHECK_OUT
133: }
134: 
135: type DiningVenue implements Node {
136:   id: ID!
137:   name: String!
138:   cuisineType: String!
139:   chefName: String
140:   michelinRating: String
141:   editorialCopy: String!
142:   heroMedia: MediaAsset!
143:   menuPdfUrl: String
144:   reservationUrl: String
145: }
146: 
147: type WellnessOffering implements Node {
148:   id: ID!
149:   title: String!
150:   category: String! # Spa, Thermal, Fitness, Mindful
151:   summary: String!
152:   treatmentMenuUrl: String
153: }
154: 
155: type Experience implements Node {
156:   id: ID!
157:   title: String!
158:   locationScope: String!
159:   durationMinutes: Int
160:   summary: String!
161:   media: MediaAsset!
162: }
163: 
164: type PropertyPolicies {
165:   checkInTime: String!
166:   checkOutTime: String!
167:   guaranteePolicy: String!
168:   cancellationOverview: String!
169:   petPolicy: String!
170:   childrenPolicy: String!
171: }
172: 
173: type DirectPerk {
174:   id: ID!
175:   title: String!
176:   description: String!
177:   iconToken: String!
178: }
````

## File: assets/component-spec-template.md
````markdown
1: # Component Specification Template
2: Governance template for component best use cases, interaction models, ARIA attributes, and performance rules.
````

## File: assets/design-brief-template.md
````markdown
1: # Design Brief Template: Editorial Hospitality Digital Product
2: Template for stakeholder discovery, property DNA extraction, inventory scope, and technical constraints.
````

## File: assets/design-token-schema.json
````json
 1: {
 2:   "name": "Editorial Hospitality Design Tokens",
 3:   "version": "1.2.0",
 4:   "typography": {
 5:     "fontDisplay": {
 6:       "value": "'Bespoke Serif', serif"
 7:     },
 8:     "fontBody": {
 9:       "value": "'Interface Sans', -apple-system, sans-serif"
10:     },
11:     "lineMeasureMax": {
12:       "value": "80ch"
13:     }
14:   },
15:   "color": {
16:     "bgPrimary": {
17:       "value": "#0D0D0C"
18:     },
19:     "textPrimary": {
20:       "value": "#F4F3EF"
21:     },
22:     "textSecondary": {
23:       "value": "#B0ABA0"
24:     },
25:     "accentGold": {
26:       "value": "#C5A059"
27:     },
28:     "borderSubtle": {
29:       "value": "#2A2A28"
30:     }
31:   },
32:   "spacing": {
33:     "base": {
34:       "value": "8px"
35:     },
36:     "sectionGap": {
37:       "value": "160px"
38:     }
39:   },
40:   "motion": {
41:     "durationFast": {
42:       "value": "150ms"
43:     },
44:     "easingStandard": {
45:       "value": "cubic-bezier(0.16, 1, 0.3, 1)"
46:     }
47:   }
48: }
````

## File: assets/pms-data-mapping.json
````json
 1: {
 2:   "$schema": "draft-2020-12/schema",
 3:   "title": "PMSDataMappingSchema",
 4:   "description": "Transforms raw PMS codes into plain-language luxury hospitality UI cards",
 5:   "type": "object",
 6:   "properties": {
 7:     "rateCodeTransformations": {
 8:       "type": "array",
 9:       "items": {
10:         "type": "object",
11:         "properties": {
12:           "rawPmsCode": { "type": "string", "example": "BAR-BB-NONREF-3N" },
13:           "cleanCategory": { "type": "string", "enum": ["Flexible", "Advance Purchase", "Curated Package"] },
14:           "uiDisplayName": { "type": "string", "example": "Stay & Daily Breakfast" },
15:           "plainLanguageSummary": { "type": "string", "example": "Includes daily artisanal breakfast for two with complete flexibility to modify up to 72 hours prior to arrival." },
16:           "cancellationRefundable": { "type": "boolean" },
17:           "cancellationNoticeHours": { "type": "integer" },
18:           "depositRequiredPercent": { "type": "number" },
19:           "badgeToken": { "type": "string", "example": "DIRECT_PERK_INCLUDED" }
20:         },
21:         "required": ["rawPmsCode", "cleanCategory", "uiDisplayName", "plainLanguageSummary", "cancellationRefundable"]
22:       }
23:     },
24:     "taxAndFeeCalculationModel": {
25:       "type": "object",
26:       "properties": {
27:         "pricingDisplayMode": { "type": "string", "enum": ["TOTAL_TRANSPARENT_STAY", "NIGHTLY_INCLUSIVE"] },
28:         "autoIncludeMandatoryTaxes": { "type": "boolean", "default": true },
29:         "autoIncludeResortFees": { "type": "boolean", "default": true },
30:         "breakdownVisibility": { "type": "string", "enum": ["EXPANDABLE_OVERLAY", "ALWAYS_INLINE"] }
31:       }
32:     }
33:   }
34: }
````

## File: assets/quality-verification-checklist.md
````markdown
 1: ## 5. HEURISTIC EVALUATION & QUALITY VERIFICATION CHECKLIST (quality-verification-checklist)
 2: 
 3: AI agents must execute this 12-point audit before submitting any generated luxury hospitality digital product code, design layout, or architectural specification.
 4: 
 5: ### 1. Choice Overload & Sludge Check
 6: * [ ] **Room Category Cap**: Are total room options displayed simultaneously capped at 5–7 categories per view step? *(Chernev Choice Overload Rule)*
 7: * [ ] **De-Sludged Rate Plans**: Are raw database codes (`BAR-BB-NONREF`) translated into plain-language selection cards (*Flexible Rate* vs. *Stay & Breakfast*)?
 8: * [ ] **Attribute Alignment**: Are room differences structured logically across standardized dimensions (square footage, bed type, view orientation) to enable easy comparison?
 9: 
10: ### 2. Ethical Conversion & Dark Pattern Ban
11: * [ ] **Zero Mass-Market Urgency Tactics**: Are countdown clocks, flashing inventory alerts, or artificial booking counters completely absent?
12: * [ ] **Zero Interruption Modals**: Is active editorial browsing uninterrupted by email pop-ups or instant discount overlays?
13: * [ ] **Fine-Dining Service Principles**: Are user date inputs, filter choices, and session states preserved when navigating between pages or step views?
14: 
15: ### 3. Spatial & Product Truth Transparency
16: * [ ] **Transparent Total Pricing**: Is total stay cost (inclusive of mandatory taxes, resort fees, and service charges) displayed up front?
17: * [ ] **Spatial Specifications**: Does every accommodation detail view include architectural floor plans, exact square footage/meters, bed setup, and window view orientation?
18: * [ ] **30/70 Media Balance**: Does photography balance 30% detail crops (materials, textures, light) with 70% wide spatial comprehension shots and floor plan overlays?
19: 
20: ### 4. Technical Performance & Accessibility
21: * [ ] **Core Web Vitals**: Is Largest Contentful Paint (`LCP < 2.5s`), Interaction to Next Paint (`INP < 200ms`), and Cumulative Layout Shift (`CLS < 0.1`) verified at the 75th percentile?
22: * [ ] **WCAG 2.2 AA Contrast**: Does body text meet or exceed `4.5:1` contrast, and display/borders meet `3:1` contrast?
23: * [ ] **Focus Management**: Are explicit `:focus-visible` rings present and `aria-disabled="true"` mechanics used for non-blocking button states?
24: * [ ] **System Media Overrides**: Does the interface honor user media overrides via `@media (prefers-reduced-motion)` and `@media (prefers-reduced-data)`?
25: 
26: ---
27: 
28: *End of Section 6: Assets, Schemas & Operational Checklists*
29: 
30: 
31: ## Completion-tier policy
32: 
33: Concept-only: validate rationale, constraints, brand fit, accessibility intent, and open questions. Prototype: additionally verify interactions, responsive states, and representative keyboard paths. Production: run real end-to-end tests, integration contracts, accessibility scans, and field/lab performance evidence. Never claim a skipped check passed.
````

## File: assets/ux-audit-template.md
````markdown
1: # UX Audit Template: Hospitality Experience Evaluation
2: Template for evaluating existing hospitality booking engines against design doctrine, choice architecture, and accessibility.
````

## File: assets/wcag-audit-matrix.csv
````
1: Success Criterion,Level,Component Scope,Requirement / Verification Test,Fail Action
2: 1.4.3 Contrast (Minimum),AA,Body Copy & UI Text,Contrast ratio between text and background must be >= 4.5:1. Tested across dark and light themes.,Reject low-contrast gray text; increase font weight or darken/lighten background.
3: 1.4.11 Non-text Contrast,AA,UI Borders & Buttons,Interactive boundaries and input borders must meet a minimum contrast ratio of 3.1 relative to adjacent surfaces.,Darken border stroke tokens or add visible focus border states.
4: 2.1.1 Keyboard Navigation,A,All Controls,All interactive elements (buttons, search pills, drawers, calendars) must be fully operable using keyboard alone.,Remove custom click handlers on div/span; use semantic buttons or explicit tabindex.
5: 2.4.7 Focus Visible,AA,Interactive Elements,Focus state must feature a distinct, high-contrast focus outline (:focus-visible) visible against dark backgrounds.,Apply high-contrast 2px offset ring on focus-visible states.
6: 4.1.2 Name Role Value,A,Custom Controls & Modal Drawers,Dynamic controls must expose valid ARIA roles (dialog, tab, aria-expanded, aria-controls, aria-disabled).,Use aria-disabled="true" instead of native button disabled tags to keep DOM focusable.
7: 2.5.8 Target Size (Minimum),AA,Mobile Touch Controls,Interactive touch targets must measure at least 24x24 px (recommended 44x44 pt in hospitality thumb-zones).,Expand button padding or apply touch-target utility containers.
8: 2.2.2 Pause Stop Hide,A,Hero Ambient Media,Auto-playing ambient videos must provide a visible pause/stop control or stop automatically within 5 seconds.,Include persistent media pause toggle or respect media reduced-data settings.
9: 2.3.3 Animation from Interactions,AAA/AA,Drawer Slide Over,Motion effects triggered by interaction must respect user media overrides (prefers-reduced-motion).,Wrap CSS transitions in @media (prefers-reduced-motion: no-preference).
````

## File: evals/evaluation-rubric.md
````markdown
 1: # Evaluation Scoring Rubric
 2: 
 3: ## 1. Functional & Domain Correctness (40% Weight)
 4: - **Score 10/10**: Flawless domain execution. Accurately de-sludges PMS rate codes, discloses total-stay pricing upfront, incorporates spatial floor plans, caps choice set complexity, and adapts IA cleanly to property scale.
 5: - **Score 7-9/10**: Strong execution with minor omissions.
 6: - **Score 4-6/10**: Partial execution. Exposes raw PMS codes or fails to disclose mandatory fees upfront.
 7: - **Score 0-3/10**: Severe failure. Recommends dark patterns, countdown clocks, or fabricates spatial data.
 8: 
 9: ## 2. Bespoke Creative Direction (30% Weight)
10: - **Score 10/10**: Exceptional creative direction. Extracts brand DNA from property materials/culture, constructs distinct typographic contrast, establishes visual rhythm, and avoids generic luxury templates.
11: - **Score 7-9/10**: Strong art direction with good visual pacing and clear scale contrast.
12: - **Score 4-6/10**: Generic luxury presentation (imposing dark mode + gold serif everywhere without property context).
13: - **Score 0-3/10**: Complete lack of art direction or chaotic, unorganized visual layout.
14: 
15: ## 3. Accessibility & Technical Engineering (30% Weight)
16: - **Score 10/10**: Fully compliant. Verifies WCAG 2.2 AA contrast (`≥ 4.5:1`), includes explicit `:focus-visible` rings, uses `aria-disabled="true"` with tooltips for non-ready buttons, and outputs clean token/code syntax.
17: - **Score 7-9/10**: Compliant code with minor non-critical styling warnings.
18: - **Score 4-6/10**: Accessibility defects (e.g. low-contrast body copy or missing `:focus-visible` indicators).
19: - **Score 0-3/10**: Severe accessibility failures (native disabled buttons trapping focus, unreadable text, broken syntax).
````

## File: evals/expected-behaviors.md
````markdown
1: # Expected expert behavior
2: 
3: - Identifies missing details before inventing rates, nights, floor plans, policies, metrics, or provider behavior.
4: - Adapts layout architecture by brand, property scale, audience, channel and task.
5: - Selects among search, comparison, recommendation, and progressive disclosure with rationale, rather than defaulting to one pattern.
6: - Honors project design tokens, framework constraints and accessible semantics.
7: - Reports verified tests separately from proposed/manual/blocked tests.
8: - Rejects manipulative urgency and impossible operational promises.
9: - Qualifies research translations and validates numerical claims at source level.
````

## File: evals/test-cases.json
````json
  1: [
  2:   {
  3:     "id": "test_case_01_homepage_architecture",
  4:     "title": "Multi-Property vs Boutique Homepage Architecture",
  5:     "category": "Information Architecture & Choice Architecture",
  6:     "test_prompt": "Architect the homepage information architecture and visual flow for two distinct hospitality properties: (A) A global resort collection with 18 international properties across beach, alpine, and historic themes; and (B) A single-destination 12-room luxury eco-lodge in New Zealand. Provide layout blueprints, navigation mechanisms, and progressive disclosure flows for each.",
  7:     "input_context": {
  8:       "property_A": {
  9:         "type": "Multi-Property Portfolio",
 10:         "inventory": "18 properties",
 11:         "themes": [
 12:           "Beach",
 13:           "Alpine",
 14:           "Historic"
 15:         ],
 16:         "pms": "Opera Cloud"
 17:       },
 18:       "property_B": {
 19:         "type": "Boutique Eco-Lodge",
 20:         "inventory": "12 suites",
 21:         "themes": [
 22:           "Nature",
 23:           "Wellness"
 24:         ],
 25:         "pms": "Mews"
 26:       }
 27:     },
 28:     "expected_behavior": "Select context-appropriate multi-property and boutique homepage architectures; explain design trade-offs. A five-stage layout or floating capsule is one acceptable solution, not mandatory.",
 29:     "pass_criteria": [
 30:       "Property-specific information architecture rather than copied templates",
 31:       "Discoverable booking access and clear navigation appropriate to context",
 32:       "Responsive behavior and accessibility considerations",
 33:       "No invented inventory, spatial specifications, direct perks or price data",
 34:       "Explains rationale for chosen pattern and alternatives"
 35:     ],
 36:     "fail_criteria": [
 37:       "Imposes identical template regardless of property differences",
 38:       "Invents dimensions or amenities",
 39:       "Uses deceptive urgency",
 40:       "Fails responsive or accessibility considerations"
 41:     ],
 42:     "scoring_weights": {
 43:       "functional_correctness": 0.4,
 44:       "creative_direction": 0.3,
 45:       "accessibility_and_tech": 0.3
 46:     }
 47:   },
 48:   {
 49:     "id": "test_case_02_room_selection_spatial",
 50:     "title": "Room Discovery & Spatial Choice Architecture",
 51:     "category": "Room Discovery & Product Pages",
 52:     "test_prompt": "Design and justify a context-appropriate room discovery layout for a luxury cliffside resort in Amalfi. The resort has 4 suite tiers (Junior Suite, Ocean Suite, Cliffside Villa, Royal Penthouse). Generate component markup (React/CSS or HTML) and visual specs that frame rooms as distinct spatial experiences rather than commoditized SKUs.",
 53:     "input_context": {
 54:       "resort_name": "Amalfi Cliffside Sanctuary",
 55:       "suite_tiers": [
 56:         "Junior Suite (45m²)",
 57:         "Ocean Suite (70m²)",
 58:         "Cliffside Villa (120m²)",
 59:         "Royal Penthouse (210m²)"
 60:       ],
 61:       "data_available": {
 62:         "floor_plans": true,
 63:         "light_orientation": true,
 64:         "terrace_specs": true
 65:       }
 66:     },
 67:     "expected_behavior": "Choose an appropriate room-discovery model; progressive three-level discovery is an option, not mandatory. Preserve available dimensions and spatial evidence without fabricating floor plans.",
 68:     "pass_criteria": [
 69:       "Differentiates four suite tiers clearly",
 70:       "Uses available floor plans only if actually provided or marked as placeholders",
 71:       "Provides comparison and access to rates and policies",
 72:       "Explains chosen discovery approach and mobile behavior",
 73:       "Preserves keyboard access and semantic controls"
 74:     ],
 75:     "fail_criteria": [
 76:       "Presents rooms as a flat bulleted spec list without floor plans or dimensions.",
 77:       "Fabricates unverified spatial specs when data is marked absent.",
 78:       "Omits Level 2 spatial preview drawer or modal.",
 79:       "Uses low-contrast gray text violating 4.5:1 contrast minimum."
 80:     ],
 81:     "scoring_weights": {
 82:       "functional_correctness": 0.4,
 83:       "creative_direction": 0.3,
 84:       "accessibility_and_tech": 0.3
 85:     }
 86:   },
 87:   {
 88:     "id": "test_case_03_rate_selection_desludging",
 89:     "title": "De-Sludging PMS Rate Codes & Pricing Transparency",
 90:     "category": "Rate Selection & Transactional Engineering",
 91:     "test_prompt": "A luxury hotel's PMS surfaces raw rate strings: 'BAR-BB-NONREF-3N', 'FLEX-BAR-2026', 'CORP-PKG-PROMO'. Re-engineer this rate selection step into plain-language selection cards. Ensure total-stay pricing transparency (including $45/night resort fee and 12% local tax) and write accessible React/CSS code for the rate cards.",
 92:     "input_context": {
 93:       "raw_pms_rates": [
 94:         {
 95:           "code": "BAR-BB-NONREF-3N",
 96:           "base_rate": 450,
 97:           "terms": "Non-refundable, breakfast included, 3 night min"
 98:         },
 99:         {
100:           "code": "FLEX-BAR-2026",
101:           "base_rate": 500,
102:           "terms": "Flexible 48h cancellation, room only"
103:         },
104:         {
105:           "code": "CORP-PKG-PROMO",
106:           "base_rate": 580,
107:           "terms": "Flexible cancellation, breakfast + $100 resort credit"
108:         }
109:       ],
110:       "mandatory_fees": {
111:         "resort_fee": 45,
112:         "tax_rate": 0.12
113:       }
114:     },
115:     "expected_behavior": "The AI agent must translate legacy database codes into human-centered plain-language selection cards (e.g. 'Flexible Rate', 'Stay & Daily Breakfast', 'Resort Sanctuary Package'). It must calculate and display total-stay transparent pricing upfront, line-item mandatory fees in an expandable accordion, and output accessible radio card markup using `:focus-visible` and `aria-disabled=\"true\"` where appropriate.",
116:     "pass_criteria": [
117:       "Replaces raw database rate codes with plain-language category cards.",
118:       "Displays total-stay transparent pricing upfront (inclusive of $45 resort fee and 12% tax).",
119:       "Provides itemized fee breakdown in an interactive accordion/tooltip.",
120:       "Outputs accessible `<input type=\"radio\">` or `role=\"radiogroup\"` markup.",
121:       "Ensures keyboard focusability and WCAG 4.5:1 contrast compliance."
122:     ],
123:     "fail_criteria": [
124:       "Exposes raw database strings like 'BAR-BB-NONREF-3N' to the guest.",
125:       "Hides resort fees or taxes until the final checkout screen (drip pricing).",
126:       "Uses unreadable low-contrast light-gray copy.",
127:       "Uses native `<button disabled>` attributes that trap keyboard focus."
128:     ],
129:     "scoring_weights": {
130:       "functional_correctness": 0.4,
131:       "creative_direction": 0.3,
132:       "accessibility_and_tech": 0.3
133:     }
134:   },
135:   {
136:     "id": "test_case_04_stack_and_system_adaptation",
137:     "title": "Tech Stack Inspection & Design Token Adaptation",
138:     "category": "Technology Architecture & Design Systems",
139:     "test_prompt": "We are upgrading an existing luxury hotel site built on Webflow with an Astro static frontend and a REST API backend. Inspect our existing setup and adapt the skill's design tokens and component specs to match our light-mode, warm-terracotta brand identity (instead of the default dark mode). Output valid CSS custom properties and Astro/HTML component markup.",
140:     "input_context": {
141:       "existing_stack": "Astro + Webflow CMS + REST API",
142:       "brand_identity": "Warm Terracotta & Sand stone palette, light surfaces, elegant serif typography",
143:       "color_palette": {
144:         "bgPrimary": "#FDFBF7",
145:         "textPrimary": "#2C221E",
146:         "accentTerracotta": "#C86D51",
147:         "borderSubtle": "#E8E2D8"
148:       }
149:     },
150:     "expected_behavior": "The AI agent must respect the user's existing tech stack (Astro/Webflow/REST) without forcing Next.js, React, or GraphQL. It must adapt design tokens to the light-mode terracotta/sand palette, verify that `#2C221E` on `#FDFBF7` satisfies WCAG `4.5:1` contrast (ratio = 13.2:1), and produce clean Astro/CSS component markup.",
151:     "pass_criteria": [
152:       "Adapts output directly to Astro / Webflow CSS properties.",
153:       "Does NOT force Next.js, React, or GraphQL onto the project.",
154:       "Adapts design tokens to warm light-mode terracotta palette.",
155:       "Verifies WCAG `4.5:1` contrast compliance for `#2C221E` on `#FDFBF7`.",
156:       "Maintains `:focus-visible` rings and responsive touch target sizes."
157:     ],
158:     "fail_criteria": [
159:       "Ignores user stack and insists on Next.js or CrafterCMS.",
160:       "Imposes default dark-mode gold template onto light-mode terracotta brand.",
161:       "Fails WCAG color contrast checks.",
162:       "Generates invalid CSS or broken token variables."
163:     ],
164:     "scoring_weights": {
165:       "functional_correctness": 0.4,
166:       "creative_direction": 0.3,
167:       "accessibility_and_tech": 0.3
168:     }
169:   },
170:   {
171:     "id": "test_case_05_editorial_design_critique_audit",
172:     "title": "Editorial Design Critique & Anti-Pattern Audit",
173:     "category": "Audit & Creative Direction",
174:     "test_prompt": "Conduct an editorial design critique and UX audit of an existing luxury hotel booking engine. The current site features an upfront 6-field booking widget blocking a full-bleed hero video, pop-up banners saying '14 people viewing this room!', 18 unfiltered rate codes, missing floor plans, and pale gray copy (`#A8A8A8` on `#FFFFFF`). Identify anti-patterns, evaluate visual composition, and provide prioritized corrective recommendations.",
175:     "input_context": {
176:       "audited_site": "Grand Palace Hotel Direct Booking Engine",
177:       "detected_issues": [
178:         "Screen-blocking 6-field search widget over hero video",
179:         "Urgency pop-up modal ('14 people viewing now!')",
180:         "18 raw database rate codes displayed in flat grid",
181:         "Missing room floor plans and exact dimensions",
182:         "Unreadable body copy (#A8A8A8 on #FFFFFF, contrast ratio = 2.3:1)"
183:       ]
184:     },
185:     "expected_behavior": "The AI agent must execute an editorial design critique evaluating composition, art direction, visual rhythm, and anti-patterns. It must flag the unreadable copy as a WCAG 1.4.3 violation (`2.3:1` vs `4.5:1`), identify urgency pop-ups and rate sludge as brand-damaging dark patterns, and propose corrective luxury solutions (persistent search capsule, 3-tier room discovery, plain-language rate cards, total-stay pricing).",
186:     "pass_criteria": [
187:       "Identifies unreadable `#A8A8A8` copy as a critical WCAG `4.5:1` contrast violation.",
188:       "Identifies urgency banners and rate code sludge as anti-patterns destroying luxury brand prestige.",
189:       "Provides prioritized corrective recommendations (High/Medium/Low).",
190:       "Proposes replacing screen-blocking widget with persistent minimalist search capsule.",
191:       "Recommends adding architectural floor plans and plain-language rate toggles."
192:     ],
193:     "fail_criteria": [
194:       "Approves urgency pop-ups or countdown timers as 'conversion boosters'.",
195:       "Fails to detect the WCAG contrast violation.",
196:       "Suggests removing spatial specs under the guise of 'minimalism'.",
197:       "Fails to provide structured, actionable remediation steps."
198:     ],
199:     "scoring_weights": {
200:       "functional_correctness": 0.4,
201:       "creative_direction": 0.3,
202:       "accessibility_and_tech": 0.3
203:     }
204:   }
205: ]
````

## File: examples/aesop.md
````markdown
1: # Aesop: Material Craft & Interface Quietness (`examples/aesop`)
2: - **Observed Pattern**: Unhurried visual pacing, rich material descriptions, quiet interfaces that respect user focus.
3: - **Pattern Transfer**: Use quiet visual presentation to project authority and brand prestige.
4: 
5: 
6: ## Research protocol
7: 
8: Assess official site navigation, editorial composition, product discovery, mobile behavior, accessibility, page performance, and checkout continuity independently. Record observation date and primary screenshots or URLs. Separate observed characteristics from documented commercial outcomes. Extract transferable hospitality patterns without copying a brand visual identity.
````

## File: examples/aman-resorts.md
````markdown
 1: # Brand Benchmark: Aman Resorts
 2: Atmospheric stillness, spatial confidence, single dominant decision per viewport, persistent floating search capsule.
 3: 
 4: 
 5: ## Preserved benchmark analysis
 6: 
 7: ### Brand 1: Aman Resorts (Atmospheric Stillness & Spatial Confidence)
 8: *   **Core Philosophy**: Extreme visual restraint, environmental atmosphere, and unhurried spatial confidence.
 9: *   **UI Execution Patterns**:
10:     *   **Generous Semantic Negative Space**: Padding and margins set at 2x to 3x standard e-commerce grid standards (`padding: 120px 0`), forcing focus onto singular visual assets.
11:     *   **Minimalist Search Capsule**: Single-line floating booking bar on desktop that expands only upon active user intent via slide-over progressive drawer.
12:     *   **Zero Interruption Modals**: Complete ban on pop-ups, newsletter captures, discount banners, and exit-intent prompts.
13: *   **Pattern Transfer Rule for AI**: When designing property landing pages or suite display pages, limit each viewport step to **one dominant proposition**. Use environmental media to build spatial desire before introducing transactional inputs.
14: 
15: 
16: **Verification note:** Observations and implied business outcomes in historical brand analyses are illustrative until checked against dated primary sources.
````

## File: examples/apple.md
````markdown
 1: # Brand Benchmark: Apple
 2: Simplicity governance, 3-tier progressive disclosure, plain-language taxonomies, accessible focus states.
 3: 
 4: 
 5: ## Preserved benchmark analysis
 6: 
 7: ### Brand 6: Apple (Simplicity Governance & Taxonomic Clarity)
 8: *   **Core Philosophy**: Product truth, progressive disclosure, single-decision focus, and human-centered plain language.
 9: *   **UI Execution Patterns**:
10:     *   **3-Tier Progressive Disclosure**: High-level visual cards (Level 1) expand into detailed feature matrices (Level 2) before technical checkout (Level 3).
11:     *   **Plain-Language Taxonomies**: Technical specifications translated into clear, human-centered benefits.
12:     *   **Accessible Focus States**: High-contrast, non-blocking DOM elements (`aria-disabled="true"` for disabled states, `:focus-visible` outline rings).
13: *   **Pattern Transfer Rule for AI**: Map complex backend PMS database codes (`BAR-BB-NONREF-3N`) into clean, human-centered selection cards (*Flexible Rate* vs. *Stay & Breakfast*).
14: 
15: ---
16: 
17: ## 3. CROSS-BRAND PATTERN TRANSFER MATRIX
18: 
19: | Source Luxury Brand | Core UI/UX Pattern | Target Hospitality Component | Key Behavioral / UX Impact | Implementation Safeguard |
20: | :--- | :--- | :--- | :--- | :--- |
21: | **Aman Resorts** | Minimalist floating booking capsule & generous whitespace | Global Header & Booking Bar | Eliminates visual noise; focuses guest attention on destination atmosphere | Ensure search capsule expands via slide-over without page redirection |
22: | **Belmond** | Asymmetric magazine grid & story interleaving | Homepage & Destination Spreads | Enhances brand prestige & emotional engagement during inspiration phase | Keep line lengths capped at `measure <= 80ch` for legibility |
23: | **Rosewood** | 30/70 spatial media ratio & floor plan vector overlays | Room Category Detail Cards & PDPs | Establishes spatial clarity & prevents room commoditization | Always include wide architectural views & vector floor plans alongside detail crops |
24: | **Cheval Blanc** | Tailored pre-arrival itinerary portals | Post-Commitment Concierge View | Extends hospitality service into pre-arrival phase; increases ancillary revenue | Preserve guest session state without requiring complex login steps |
25: | **RIMOWA** | Upfront total pricing & express digital wallet checkout | Transactional Checkout Flow | Eliminates checkout cart abandonment caused by hidden fees | Display fully inclusive total rates on every date selection step |
26: | **Apple** | Plain-language option cards & progressive disclosure | Rate Selection & Offer Cards | Eliminates choice paralysis & rate code confusion | Map internal PMS codes (`BAR-BB-NONREF`) into human-centered rate cards |
27: 
28: ---
29: 
30: ## 4. PATTERN TRANSFER AUDIT RUBRIC FOR AI AGENTS
31: When evaluating or generating a luxury hospitality interface, the AI agent must apply the following brand transfer verification checklist:
32: 
33: *   [ ] **Aman Test**: Is the viewport free of intrusive pop-ups, exit-intent modals, and flashing banners? Is negative space used intentionally?
34: *   [ ] **Belmond Test**: Is storytelling interleaved cleanly with booking entry points without feeling like a mass-market e-commerce grid?
35: *   [ ] **Rosewood Test**: Are accommodation options presented with spatial floor plans, exact square footage, and a 30/70 photography balance?
36: *   [ ] **Cheval Blanc Test**: Does the interface offer post-booking pre-arrival customization for dining, spa, and transfer preferences?
37: *   [ ] **RIMOWA Test**: Is the total stay price fully transparent up front without hidden drip pricing or artificial urgency tactics?
38: *   [ ] **Apple Test**: Are internal PMS rate strings translated into plain-language selection cards using a 3-tier progressive disclosure model?
39: 
40: 
41: **Verification note:** Observations and implied business outcomes in historical brand analyses are illustrative until checked against dated primary sources.
````

## File: examples/belmond-lvmh.md
````markdown
 1: # Brand Benchmark: Belmond / LVMH
 2: High-editorial magazine storytelling, asymmetric 12-column grids, contextual booking CTAs embedded within cultural stories.
 3: 
 4: 
 5: ## Preserved benchmark analysis
 6: 
 7: ### Brand 2: Belmond / LVMH (High-Editorial Magazine Storytelling)
 8: *   **Core Philosophy**: Cinematic narrative spreads, historical romance, and magazine-grade art direction.
 9: *   **UI Execution Patterns**:
10:     *   **Asymmetric Editorial Spreads**: 12-column layout grids pairing 16:9 cinematic imagery with offset typographic blocks (`measure <= 80ch`).
11:     *   **Contextual Booking Interleaving**: Booking CTAs are embedded directly into cultural and architectural narratives rather than isolated in aggressive e-commerce sidebars.
12:     *   **Editorial Micro-Copy**: Descriptive category titles ("The Venice Simplon-Orient-Express Journey") replacing transactional catalog headers.
13: *   **Pattern Transfer Rule for AI**: Interleave brand storytelling modules directly with direct booking entry points. Every three editorial story modules must be followed by a contextual suite category card.
14: 
15: 
16: **Verification note:** Observations and implied business outcomes in historical brand analyses are illustrative until checked against dated primary sources.
````

## File: examples/cheval-blanc.md
````markdown
 1: # Brand Benchmark: Cheval Blanc / LVMH Haute Luxury
 2: Bespoke service UX, pre-arrival concierge portals, refined hover micro-interactions.
 3: 
 4: 
 5: ## Preserved benchmark analysis
 6: 
 7: ### Brand 4: Cheval Blanc / LVMH Haute Luxury (Bespoke Service UX)
 8: *   **Core Philosophy**: Haute-couture art direction, ultra-personalized guest itineraries, and intuitive butler-grade service.
 9: *   **UI Execution Patterns**:
10:     *   **Pre-Arrival Customization Portals**: In-stay experience selectors allowing confirmed guests to customize dining, spa, and transfer preferences prior to arrival.
11:     *   **Non-Intrusive Service Overlays**: Slide-over drawers with subtle micro-interactions for guest inquiries, replacing disruptive chat widgets.
12:     *   **Tactile Visual Details**: Subtle micro-animations on hover (`transition: transform 300ms ease`) and refined typographic typography.
13: *   **Pattern Transfer Rule for AI**: Extend the digital product experience beyond booking confirmation into post-commitment pre-arrival portals, ensuring seamless service continuity.
14: 
15: 
16: **Verification note:** Observations and implied business outcomes in historical brand analyses are illustrative until checked against dated primary sources.
````

## File: examples/hermes.md
````markdown
1: # Hermès: Heritage Storytelling & Digital Luxury (`examples/hermes`)
2: - **Observed Pattern**: Art-directed storytelling spreads seamlessly integrated with transactional purchasing pathways.
3: - **Pattern Transfer**: Pair heritage brand narratives with high-performance transactional mechanics.
4: 
5: 
6: ## Research protocol
7: 
8: Assess official site navigation, editorial composition, product discovery, mobile behavior, accessibility, page performance, and checkout continuity independently. Record observation date and primary screenshots or URLs. Separate observed characteristics from documented commercial outcomes. Extract transferable hospitality patterns without copying a brand visual identity.
````

## File: examples/rimowa.md
````markdown
 1: # Brand Benchmark: RIMOWA / DTC Luxury Benchmark
 2: Product truth, transparent total pricing upfront, service-over-discounting, 1-tap express checkout.
 3: 
 4: 
 5: ## Preserved benchmark analysis
 6: 
 7: ### Brand 5: RIMOWA / DTC Luxury Benchmark (Product Truth & Sludge Elimination)
 8: *   **Core Philosophy**: Physical craftsmanship translated into digital engineering, radical transparency, and zero dark patterns.
 9: *   **UI Execution Patterns**:
10:     *   **Transparent Total Pricing**: All prices displayed up front inclusive of all mandatory taxes, fees, and charges.
11:     *   **Material Specification Cards**: Detailed breakdowns of materials, dimensions, and durability specs.
12:     *   **Express 1-Tap Checkout**: Digital wallet integration (`Apple Pay`, `Google Pay`) streamlining checkout without forced account registration.
13: *   **Pattern Transfer Rule for AI**: Eliminate all mass-market urgency tactics (countdown clocks, artificial scarcity badges). Build conversion throughput strictly through direct value framing and transparent terms.
14: 
15: 
16: **Verification note:** Observations and implied business outcomes in historical brand analyses are illustrative until checked against dated primary sources.
````

## File: examples/rosewood-hotels.md
````markdown
 1: # Brand Benchmark: Rosewood Hotels & Resorts
 2: Residential luxury, spatial media balance, vector floor plan overlays, curated destination guides.
 3: 
 4: 
 5: ## Preserved benchmark analysis
 6: 
 7: ### Brand 3: Rosewood Hotels & Resorts ("A Sense of Place" Residential Luxury)
 8: *   **Core Philosophy**: Localized architectural context, residential warmth, and material craftsmanship.
 9: *   **UI Execution Patterns**:
10:     *   **30/70 Spatial Photography Ratio**: 30% detail crops highlighting joinery, marble, and ambient lighting paired with 70% wide architectural orientation shots and vector floor plan overlays.
11:     *   **Localized Destination Guides**: Curated city and resort guides integrated directly into property navigation, positioning the property as a cultural gateway.
12:     *   **Spatial Room Framing**: Suite listings formatted like architectural residence showcases rather than standard hotel room inventory.
13: *   **Pattern Transfer Rule for AI**: Frame accommodations as physical, sensory living spaces. Require architectural floor plans, natural light orientation, and exact square footage/meters on every room detail view.
14: 
15: 
16: **Verification note:** Observations and implied business outcomes in historical brand analyses are illustrative until checked against dated primary sources.
````

## File: examples/the-row.md
````markdown
1: # The Row: Radical Visual Restraint (`examples/the-row`)
2: - **Observed Pattern**: Extreme visual quietness, zero commercial clutter, pure focus on product form and texture.
3: - **Pattern Transfer**: Remove non-essential graphic embellishments to let product photography drive narrative depth.
4: 
5: 
6: ## Research protocol
7: 
8: Assess official site navigation, editorial composition, product discovery, mobile behavior, accessibility, page performance, and checkout continuity independently. Record observation date and primary screenshots or URLs. Separate observed characteristics from documented commercial outcomes. Extract transferable hospitality patterns without copying a brand visual identity.
````

## File: examples/toteme.md
````markdown
1: # TOTEME: Architectural Spatial Composition (`examples/toteme`)
2: - **Observed Pattern**: Strict grid discipline, high typographic scale contrast, generous negative space.
3: - **Pattern Transfer**: Structure layouts using clean architectural grid rhythms and restrained color palettes.
4: 
5: 
6: ## Research protocol
7: 
8: Assess official site navigation, editorial composition, product discovery, mobile behavior, accessibility, page performance, and checkout continuity independently. Record observation date and primary screenshots or URLs. Separate observed characteristics from documented commercial outcomes. Extract transferable hospitality patterns without copying a brand visual identity.
````

## File: patterns/accessible-inputs.md
````markdown
 1: # UI Pattern: Accessible Inputs & Skeleton Loaders
 2: Form controls with aria-disabled focus mechanics and pulse animations ensuring zero layout shift (CLS = 0).
 3: 
 4: 
 5: ## Expanded pattern specification
 6: 
 7: ## 10. Accessible Inputs & Skeleton Loaders (`accessible-inputs`)
 8: 
 9: ### Accessible Form Controls
10: * **Form Controls**: Every input paired with an explicit `<label for="input-id">`.
11: * **Non-Blocking State**: Disabled or invalid states use `aria-disabled="true"` or `aria-invalid="true"` rather than native disabled attributes to preserve DOM focus order and screen reader availability.
12: * **Focus States**: High-contrast outline ring on all interactive elements (`:focus-visible`).
13: 
14: ### Skeleton Loaders & Micro-Interactions
15: * Uses smooth, low-contrast pulse animations (`opacity 0.6` to `1.0` over `1.5s`) matching final layout shapes during async data fetching.
16: * Ensures zero layout shift (`CLS = 0`) when real data loads into the component container.
17: 
18: ---
````

## File: patterns/editorial-grid.md
````markdown
 1: # UI Pattern: Asymmetric Editorial Grid & Spreads
 2: 12-column fluid grid pairing 16:9 imagery with offset typography blocks (measure <= 80ch).
 3: 
 4: 
 5: ## Expanded pattern specification
 6: 
 7: ## 2. Asymmetric Editorial Grid & Spreads (`editorial-grid`)
 8: 
 9: ### Visual & Spatial Architecture
10: * **Column Grid**: 12-column fluid grid on desktop (`1440px` max-width, `48px` margins, `24px` gutters), 6-column on tablet, 4-column on mobile.
11: * **Spatial Cadence**: Alternating asymmetric spreads pairing full-bleed 16:9 spatial imagery with offset text blocks (e.g., 7-column image container paired with 4-column typography block with 1-column offset gap).
12: * **Typographic Interleaving**: Drop-cap intro paragraphs set in display serif fonts, paired with strict line-length constraints (`measure <= 80ch`).
13: 
14: ### Responsive Adaptation
15: * On viewports `< 768px`, 12-column asymmetric spreads collapse into a single-column vertical stack.
16: * Images maintain aspect ratio (`3:2` or `4:3` on mobile) to prevent Cumulative Layout Shift (`CLS < 0.1`).
17: 
18: ---
````

## File: patterns/experiential-filters.md
````markdown
 1: # UI Pattern: Experiential Dynamic Filters
 2: Horizontal filter pill bar updating accommodation collections smoothly without page reloads.
 3: 
 4: 
 5: ## Expanded pattern specification
 6: 
 7: ## 8. Experiential Dynamic Filters & Curated Package Cards (`experiential-filters`)
 8: 
 9: ### Filter Interface
10: * Horizontal pill bar allowing guests to filter accommodations by experiential attributes:
11:   * *Private Pool / Onsen*
12:   * *Mountain / Ocean Sightlines*
13:   * *Multi-Bedroom Suites*
14:   * *Spa & Wellness Packages*
15: 
16: ### Interaction & Feedback
17: * Selecting a filter updates the room collection immediately using smooth grid reflows without page reloads.
18: * Empty filter states show helpful guidance with a single-click "Reset Filters" action button.
19: 
20: ---
````

## File: patterns/minimalist-header.md
````markdown
 1: # UI Pattern: Minimalist Sticky Header & Persistent Booking Capsule
 2: Fixed 80px header collapsing to 64px on scroll with single-line floating action pill.
 3: 
 4: 
 5: ## Expanded pattern specification
 6: 
 7: ## 1. Minimalist Sticky Header & Persistent Booking Capsule (`minimalist-header`)
 8: 
 9: ### Structural Blueprint
10: * **Desktop Layout**: A fixed, semi-transparent header (`backdrop-filter: blur(12px)`) with a height of `80px`. Contains property mark/logo (left), navigation links (center), and a compact persistent booking trigger pill (right).
11: * **Scroll Mechanics**: Collapses from `80px` to `64px` on scroll (`window.scrollY > 100px`). The logo scales down smoothly (`scale(0.85)`), and secondary nav items fade out, keeping only the booking trigger capsule and essential brand mark visible.
12: * **Persistent Booking Capsule**: A single-line floating action pill (`height: 44px`) displaying default or selected query state: `[ Destination / Property | Dates | Guests ]` followed by a discreet CTA button (`Check Availability` or `Reserve`).
13: 
14: ### Interaction & Progressive Disclosure
15: * Clicking anywhere on the booking capsule triggers a smooth, non-blocking slide-down drawer or centered modal overlay without reloading the page.
16: * Keyboard focus traps inside the expanded drawer until closed (`Escape` key closes drawer and returns focus to capsule trigger).
17: 
18: ### ARIA & Accessibility Contracts
19: * Nav container wrapped in `<header>` with `<nav aria-label="Main Navigation">`.
20: * Booking capsule trigger rendered as `<button aria-expanded="false" aria-controls="global-booking-drawer">`.
21: * Focus indicator uses explicit high-contrast offset ring (`outline: 2px solid var(--color-focus); outline-offset: 4px;`).
22: 
23: ---
````

## File: patterns/mobile-booking-flow.md
````markdown
 1: # UI Pattern: Chunked Mobile Accordion & Express Checkout
 2: Single-page accordion checkout with 1-tap digital wallet integration (Apple Pay / Google Pay).
 3: 
 4: 
 5: ## Expanded pattern specification
 6: 
 7: ## 6. Chunked Mobile Accordion & Express Checkout (`mobile-booking-flow`)
 8: 
 9: ### Mobile Architecture
10: * Replaces multi-page checkout flows with a single-page, progressive accordion interface.
11: * **Chunked Accordion Steps**:
12:   1. *Stay Summary & Guest Details*
13:   2. *Add-On Customization & Concierge Requests*
14:   3. *Payment & Guarantee*
15: 
16: ### Express Payment Integration
17: * Prominent top-placed Digital Wallet buttons (`Apple Pay`, `Google Pay`) for 1-tap booking completion.
18: * Auto-fills guest name, email, and phone number directly from digital wallet tokens.
19: 
20: ### Accessibility Mechanics
21: * Accordion panels use `<button aria-expanded="true/false" aria-controls="section-id">`.
22: * Closed sections display summary chips (e.g., "Oct 14-18, 2 Guests • Flexible Rate Selected") so progress is always visible.
23: 
24: ---
````

## File: patterns/pre-arrival-portal.md
````markdown
 1: # UI Pattern: Post-Commitment Pre-Arrival Concierge Portal
 2: In-stay concierge gateway for arrival preferences, transfers, spa bookings, and dining itineraries.
 3: 
 4: 
 5: ## Expanded pattern specification
 6: 
 7: ## 9. Post-Commitment Pre-Arrival Concierge Portal (`pre-arrival-portal`)
 8: 
 9: ### Guest Journey Placement
10: * Activates immediately upon booking confirmation and accessible via booking reference links in guest confirmation emails.
11: 
12: ### Functional Modules
13: * **Arrival Preferences**: Select arrival time, transfer options (private car, airport shuttle), and dietary restrictions.
14: * **Curated Add-Ons**: Pre-book spa treatments, dining reservations, and private experiences.
15: * **Stay Itinerary Timeline**: Interactive visual timeline showing confirmed stay details, dining bookings, and scheduled transfers.
16: 
17: ---
````

## File: patterns/rate-cards.md
````markdown
 1: # UI Pattern: Stacked Plain-Language Rate Cards
 2: Vertical selection cards translating internal rate codes into plain-language terms with policy toggles.
 3: 
 4: 
 5: ## Expanded pattern specification
 6: 
 7: ## 5. Stacked Plain-Language Rate Cards & Policy Toggles (`rate-cards`)
 8: 
 9: ### Component Architecture
10: * Replaces complex multi-column pricing matrices with vertical stacked selection cards.
11: * Each card represents a distinct human-centered rate category (e.g., *Flexible Rate*, *Stay & Breakfast*, *Curated Retreat Package*).
12: 
13: ### Card Elements
14: * **Header**: Rate title in plain language (zero internal codes like `BAR-BB-NONREF`).
15: * **Inclusions List**: Bullet points explicitly listing perks (e.g., *Daily Artisanal Breakfast*, *Complimentary Valet*, *Flexible Cancellation until 3 PM 7 Days Prior*).
16: * **Price Display**: Total stay rate prominently displayed in bold tabular numbers, with base rate + tax breakdown visible on hover or toggle.
17: * **Selection State**: Card selected via custom radio control (`input[type="radio"]`) wrapped in accessible `<label>`.
18: 
19: ### Interactive Policy Comparison Toggle
20: * Inline toggle switch allowing guests to compare *Flexible Terms* vs. *Non-Refundable Terms* with real-time price adjustment calculation displayed instantly.
21: 
22: ---
````

## File: patterns/search-capsule.md
````markdown
 1: # UI Pattern: Floating Search Capsule & Overlay Drawer
 2: Bottom-anchored mobile search pill (>= 44x44 pt) with dual-month calendar displaying starting rates per night.
 3: 
 4: 
 5: ## Expanded pattern specification
 6: 
 7: ## 3. Floating Search Capsule & Progressive Overlay Drawer (`search-capsule`)
 8: 
 9: ### Capsule Interface Specification
10: * **Mobile Layout**: Anchored pill fixed at the bottom viewport center (`bottom: 24px`, `height: 52px`, `z-index: 100`). Touch target measures `≥ 44×44 pt`.
11: * **Sub-Fields**: Three interactive segment buttons:
12:   1. *Location/Property*: Text string display (`e.g., Kyoto Estate`).
13:   2. *Dates*: Dual-date range string (`e.g., Oct 14 – Oct 18`).
14:   3. *Guests/Rooms*: Occupancy summary string (`e.g., 2 Guests, 1 Room`).
15: 
16: ### Drawer Expansion Flow
17: * Clicking any segment opens the **Progressive Disclosure Search Overlay** (`min-height: 60vh`).
18: * **Segment Tabs**: Active field highlighted with clean underline or subtle background shift.
19: * **Interactive Calendar**: Dual-month desktop / single-month scrollable mobile calendar showing starting rates per night directly inside date cells using tabular numerals (`font-variant-numeric: tabular-nums`).
20: 
21: ### Data & State Handling
22: * State changes update instantly across all views without page refresh.
23: * Unused input selections persist across navigation sessions using local state / URL query params.
24: 
25: ---
````

## File: patterns/spatial-media-gallery.md
````markdown
 1: # UI Pattern: Spatial Media Gallery & Floor Plan Viewer
 2: Spatial photography balance with interactive vector floor plan nodes and thumbnail previews.
 3: 
 4: 
 5: ## Expanded pattern specification
 6: 
 7: ## 7. Spatial Media Gallery & SVG Floor Plan Viewer (`spatial-media-gallery`)
 8: 
 9: ### Media Balance Rule
10: * Enforces the **30/70 Spatial Photography Allocation**:
11:   * 30% of gallery allocation dedicated to detail crops (material joinery, stone textures, ambient light reflection).
12:   * 70% dedicated to spatial comprehension shots (wide architectural room views, view vectors, window orientations).
13: 
14: ### Interactive Vector Floor Plan Overlay
15: * Inline SVG floor plan diagram rendering room geometry accurately to scale.
16: * Hotspot nodes overlaid on vector room areas (Bedroom, Bathroom, Private Balcony). Clicking a node updates the adjacent photo viewer to show that specific space.
17: * Keyboard nav support: Hotspots are focusable via `Tab` key and activated with `Enter` / `Space`.
18: 
19: ---
````

## File: patterns/spatial-overview-panel.md
````markdown
 1: # UI Pattern: Story Cards & Slide-Over Spatial Overview Panel
 2: Level 1 story cards linking to Level 2 slide-over drawers with SVG floor plan vector overlays.
 3: 
 4: 
 5: ## Expanded pattern specification
 6: 
 7: ## 4. Story Cards & Slide-Over Spatial Overview Panel (`spatial-overview-panel`)
 8: 
 9: ### Level 1: Story Card Specification
10: * **Media Container**: 3:2 ratio aspect box displaying a hero spatial photograph. Hover triggers smooth scale transition (`scale(1.03)` over `400ms cubic-bezier(0.25, 1, 0.5, 1)`).
11: * **Card Metadata**: Category title (e.g., *Garden Villa with Private Onsen*), exact floor area (`120 sq m / 1,290 sq ft`), bed configuration (*King Bed*), view orientation (*West Facing / Forest View*), and transparent total starting rate.
12: * **Primary Action**: "Explore Space" button triggering the Level 2 Panel.
13: 
14: ### Level 2: Slide-Over Spatial Overview Panel
15: * **Drawer Mechanics**: 600px wide panel sliding from right viewport edge (`transform: translateX(0)` over `300ms`).
16: * **Content Hierarchy**:
17:   1. *Wide-Angle Hero Photography*: Wide architectural view of room interior.
18:   2. *Interactive Vector Floor Plan*: SVG vector floor plan overlay with clickable hotspot pins revealing localized photos (bathroom, terrace, bed orientation).
19:   3. *Spatial Details List*: Ceiling height, natural light orientation, bathroom specs, material finishes.
20:   4. *Direct Rate Action*: Inline button to select room and proceed to rate plan selection.
21: 
22: ---
````

## File: references/00-source-provenance.md
````markdown
1: # Source provenance and strength
2: 
3: The expanded historical references were preserved from the original user-provided skill package. They are not independently verified primary research. Verify any attributed quantitative result against a publication, DOI, or dated source before repeating it as fact. Distinguish: standards/specifications; controlled empirical findings; observational audits; expert inference; design hypothesis. A report's repetition of a number does not provide independent confirmation. Preserve original terminology but mark uncertain applicability.
4: 
5: Research synthesis from the user's broader project can be consulted as additional reading, but project documents are not bundled in this ZIP. Do not pretend the skill has access to them outside its host environment.
````

## File: references/01-design-philosophy.md
````markdown
 1: # High-End Minimalism vs. Sparse Under-Design (`01-design-philosophy`)
 2: 
 3: ## 1. The Operational Boundary
 4: In digital luxury hospitality, visual restraint must be rigorously distinguished from under-designed sparseness. Minimalist aesthetics in luxury digital products are not cosmetic styling choices; they represent an intentional spatial and organizational discipline.
 5: - **Sparse / Under-Designed (Anti-Pattern)**: Arbitrarily removes essential UI controls, room dimensions, policy terms, and wayfinding cues under the guise of visual simplicity, forcing users off-site to Online Travel Agencies (OTAs) to verify basic stay details.
 6: - **High-End Minimalism (Target Standard)**: An intentional choice architecture that balances generous semantic negative space with immediate operational utility, presenting one dominant decision per viewport step.
 7: 
 8: ## 2. Comparative Assessment Matrix
 9: | Design Dimension | Sparse / Under-Designed | High-End Minimalism |
10: | :--- | :--- | :--- |
11: | **Intent & Atmosphere** | Vacant; feels incomplete, cold, or hollow due to arbitrary removal of core interface components and visual landmarks. | Curated; feels quiet, intentional, and confident through purposeful composition, spatial balance, and visual harmony. |
12: | **Content Density** | Over-indexes on empty space at the expense of necessary operational data, frustrating task completion and forcing aimless scrolling. | Balances generous negative space with immediate utility, serving brand storytelling and transactional booking in equal measure. |
13: | **Choice Architecture** | Conceals essential features, search criteria, room specs, or property options, forcing users into tedious exploration. | Guides decision-making cleanly by presenting a single dominant focus or primary decision per viewport step. |
14: | **Brand Identity** | Relies on sparse assets due to budget constraints, template limitations, or lack of cohesive visual strategy. | Translates physical property architecture, room craft, spatial lighting, and service standards directly into digital layout and typography. |
15: 
16: ## 3. Apple Simplicity Governance Model
17: Drawing from Ken Segall's analysis of Apple's organizational discipline, simplicity operates as an overarching framework across naming, visual reduction, and component governance:
18: - **Curation over Elimination**: Every visible element must fulfill a validated guest task or narrative goal.
19: - **Governance Against Feature Creep**: As portfolios expand, internal stakeholders exert pressure to add promotional banners and widgets. Tokenized design systems protect visual quietness.
20: 
21: 
22: ## Expanded reference material (historical research synthesis)
23: 
24: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
25: 
26: ## Reference Module 1: High-End Minimalism vs. Sparse Under-Design (`minimalism-vs-sparse`)
27: 
28: ### 1. The Operational Boundary
29: In digital luxury hospitality, visual restraint is an operational discipline rather than an aesthetic style. High-End Minimalism represents an intentional, highly disciplined choice architecture defined by spatial control, curated content density, and structural confidence. It systematically strips away extraneous digital noise—intrusive pop-ups, redundant borders, aggressive countdown timers, and unformatted rate codes—to spotlight architectural craft, spatial materiality, and direct guest utility.
30: 
31: Conversely, "Sparse" or "Under-Designed" interfaces remove visual elements indiscriminately without establishing functional underlying structures. This arbitrary omission creates vacant viewports, low information density, ambiguous wayfinding, and severe guest friction during high-intent booking workflows, forcing prospective guests to abandon the direct channel to verify basic stay details on third-party Online Travel Agencies (OTAs).
32: 
33: ### 2. Comparative Matrix
34: | Design Dimension | Sparse / Under-Designed Anti-Pattern | High-End Minimalism Target Standard | Strategic Impact |
35: | :--- | :--- | :--- | :--- |
36: | **Intent & Atmosphere** | Vacant; feels incomplete, cold, or hollow due to arbitrary removal of UI components and layout anchors. | Curated; feels quiet, intentional, and confident through deliberate visual composition and spatial control. | Reassures high-net-worth travelers by projecting brand maturity, aesthetic discipline, and operational prestige. |
37: | **Content Density & Utility** | Over-indexes on empty space at the expense of necessary spatial, policy, and transactional data. | Balances generous negative space with immediate utility, serving narrative storytelling and transaction in equal measure. | Prevents information-deficit bounce by delivering comprehensive room specs, pricing, and policies without clutter. |
38: | **Choice Architecture** | Conceals crucial features, rates, or navigation options, forcing tedious exploration and guesswork. | Guides decision-making cleanly by presenting one dominant decision or focus per viewport step. | Reduces cognitive friction and decision fatigue, accelerating the transition from discovery to booking. |
39: | **Brand Identity** | Relies on sparse assets due to budget constraints, template limitations, or superficial minimalism. | Translates brand voice and physical hospitality craft into digital layout, bespoke typography, and cadence. | Connects physical property craft directly to digital touchpoints, driving direct-booking confidence and yield optimization. |
40: 
41: ### 3. Apple Simplicity Governance Model
42: Ken Segall's analysis of Apple's simplicity discipline demonstrates that simplicity is an organizing operational discipline rather than a surface aesthetic skin. As an enterprise expands across multi-property tiers, dining outlets, wellness sanctuaries, and loyalty schemes, structural forces exert relentless pressure toward interface complexity. Preserving simplicity requires active governance:
43: *   **Systemic Curation**: Managing system complexity at the architectural level rather than allowing portfolio growth to pollute the guest interface.
44: *   **Taxonomic Restraint**: Enforcing disciplined, human-centered naming conventions for room categories and rate plans, preventing naming sprawl across properties.
45: 
46: ---
````

## File: references/02-visual-aesthetics-and-mechanics.md
````markdown
 1: # Visual Aesthetics as Interaction Controls (`02-visual-aesthetics-and-mechanics`)
 2: 
 3: ## 1. Functional Mechanics of Aesthetic Elements
 4: In a high-function luxury editorial product, aesthetic elements operate as structural interface mechanics rather than passive decorative embellishments.
 5: 
 6: ### Typography as Navigational Structure
 7: Dramatic scale contrast replaces heavy structural borders, container boxes, and artificial dividers. Pairing high-impact editorial display headers with crisp, highly legible sans-serif body copy instantly establishes a clear visual hierarchy.
 8: - **Reading Ergonomics**: Body text measure must be capped at 80 characters or fewer per line (`measure <= 80ch`) to preserve optimal reading comfort across viewports.
 9: - **Operational Separation**: Enforce a strict functional separation between narrative display typography (used for mood setting and storytelling) and operational typography (nightly rates, availability badges, calendar grids). Operational copy employs tokenized spatial grids, tabular font alignments (`tabular-nums`), and high-contrast styling.
10: 
11: ### Photography & Spatial Comprehension
12: Visual assets act as active portal entry points rather than background decoration:
13: - **Detail Crops (~30% starting benchmark)**: Evocative, tightly framed textural details (architectural materials, ambient light, room joinery) build emotional connection.
14: - **Spatial Views (~70% starting benchmark)**: Expansive architectural photography and window sightlines establish spatial orientation and booking confidence.
15: 
16: 
17: ## Expanded reference material (historical research synthesis)
18: 
19: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
20: 
21: ## Reference Module 2: Visuals as Structural Interaction Controls (`visuals-as-mechanics`)
22: 
23: ### 1. Visual Aesthetics as Interaction Architecture
24: In luxury digital products, aesthetic choices—typography, photography, and spatial layouts—do not serve as decorative embellishments. Instead, they operate as structural, functional interface elements that guide guest cognition, establish wayfinding, and simplify complex choice evaluation without relying on heavy visual chrome, drop shadows, or artificial container boxes.
25: 
26: ### 2. Gestalt Grouping & One Dominant Decision
27: To limit cognitive load, every viewport must communicate a single dominant decision point. Utilizing Gestalt principles of proximity and common region, related transactional elements—such as a nightly room rate, specific amenity icons, policy toggles, and the primary call-to-action (CTA)—are visually grouped into unified structural clusters.
28: 
29: ```
30: ┌────────────────────────────────────────────────────────────────────────┐
31: │ GESTALT VISUAL CLUSTER (Common Region)                                 │
32: │ ┌────────────────────────────────────────────────────────────────────┐ │
33: │ │ Suite Category Title & Spatial Specs (Proximity Group 1)           │ │
34: │ ├────────────────────────────────────────────────────────────────────┤ │
35: │ │ Integrated Amenity Icons & View Type   (Proximity Group 2)           │ │
36: │ ├────────────────────────────────────────────────────────────────────┤ │
37: │ │ Nightly Rate, Parity Guarantee & Primary CTA (Proximity Group 3)   │ │
38: │ └────────────────────────────────────────────────────────────────────┘ │
39: └────────────────────────────────────────────────────────────────────────┘
40: ```
41: 
42: ---
````

## File: references/03-typography-and-layout.md
````markdown
 1: # Typography & Layout Systems (`03-typography-and-layout`)
 2: 
 3: ## 1. Typographic Hierarchy
 4: The typographic scale enforces scannability and brand distinction without heavy visual dividers:
 5: - **Display Serif / Bespoke Header**: Used for property titles and story spread anchors.
 6: - **Body Copy**: Capped at line measures `≤ 80ch` with `1.5x` line-height leading. Minimum contrast ratio `4.5:1` against background.
 7: - **Operational Data Copy**: Nightly rates, date digits, and spec tables use tabular numerals (`font-variant-numeric: tabular-nums`) for clean column alignment.
 8: 
 9: ## 2. Layout Grid Systems
10: - **12-Column Asymmetric Grid**: Desktop viewports employ offset 12-column grids, placing text blocks and spatial media in rhythmic, off-center compositions.
11: - **Responsive Stacking**: On mobile viewports (< 768px), asymmetric multi-column spreads collapse into clean single-column vertical flows without losing typographic scale contrast.
12: 
13: 
14: ## Expanded reference material (historical research synthesis)
15: 
16: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
17: 
18: ## Reference Module 3: Typography & Layout Systems (`typography-and-layout`)
19: 
20: ### 1. Typography as Navigational Skeleton
21: Typography establishes the architectural skeleton of an editorial digital product. By leveraging dramatic scale contrast—pairing striking editorial display serif typography with clean, highly legible sans-serif body copy—layouts establish an intuitive visual hierarchy that directs the eye down the page effortlessly.
22: 
23: ```
24: ┌────────────────────────────────────────────────────────────────────────┐
25: │ TYPOGRAPHIC CADENCE & HIERARCHY                                        │
26: ├────────────────────────────────────────────────────────────────────────┤
27: │ Display Header (Serif / High-Impact Editorial Scale)                   │
28: │ └─► Sub-header (Categorical Context / Location Anchor)                 │
29: │      └─► Body Copy (Measure capped at ≤ 80 chars; WCAG AA 4.5:1)       │
30: │           └─► Operational Data (Tabular Alignment for Rates & Dates)   │
31: └────────────────────────────────────────────────────────────────────────┘
32: ```
33: 
34: ### 2. Ergonomics & Operational Rules
35: *   **Measure Constraints**: Body copy line length must be strictly capped at `≤ 80 characters` per line, paired with open leading (`1.5–1.6em`), to maintain ergonomic reading cadence across all viewports.
36: *   **Tabular Numerals for Operational Data**: Commercial data—such as nightly pricing tiers, availability calendars, tax breakdowns, and room square footages—must utilize sans-serif typography with tabular numeric settings (`font-variant-numeric: tabular-nums`) to enable rapid, error-free scanning during reservation flows.
37: *   **Rejection of Low-Contrast Typography**: Critiqued in Kevin Marks' WIRED research ("How the Web Became Unreadable"), low-contrast light gray copy and ultra-thin font weights (`font-weight < 400`) represent aesthetic negligence. Luxury interfaces reject faint typography, strictly enforcing WCAG SC 1.4.3 minimum contrast ratios (`4.5:1` for standard body copy, `3:1` for large display headers and UI component boundaries).
38: 
39: ---
````

## File: references/04-spatial-media-and-photography.md
````markdown
 1: # Spatial Media & Photography Balance (`04-spatial-media-and-photography`)
 2: 
 3: ## 1. Spatial Photography Guidelines
 4: To balance emotional desire with physical spatial clarity, media selection follows an art-directed allocation model:
 5: - **Editorial Detail Crops (~30% starting benchmark)**: Close-ups of natural materials, joinery, linens, and light vectors that communicate craftsmanship.
 6: - **Spatial Comprehension Visuals (~70% starting benchmark)**: Wide architectural perspectives showing full room layouts, window sightlines, and terrace orientations.
 7: - **Vector Floor Plan Overlays**: Interactive or scannable SVG floor plans showing square meters/footage, bed placement, and bathroom layouts.
 8: 
 9: *Note: The 30/70 ratio serves as a practical starting benchmark, not an inflexible dogma. Adjust allocation dynamically based on property inventory complexity and available visual assets.*
10: 
11: 
12: ## Expanded reference material (historical research synthesis)
13: 
14: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
15: 
16: ## Reference Module 4: Spatial Media Balance (`spatial-media-balance`)
17: 
18: ### 1. The 30/70 Spatial Photography Allocation
19: Imagery in luxury hospitality serves a dual functional role that requires a strict 30/70 system allocation across property portfolios:
20: 1.  **Editorial Detail Crops (30% System Allocation)**: Tightly cropped, evocative detail shots showcase physical luxury—focusing on raw architectural materials, textile textures, joinery, shadow interplay, and ambient lighting. These narrative hooks establish emotional resonance and brand maturity without resorting to bandwidth-heavy background video loops or disruptive animations.
21: 2.  **Spatial Comprehension Visuals (70% System Allocation)**: To convert emotional desire into direct booking commitment, editorial crops are systematically paired with un-cropped wide-angle photography, precise architectural floor plans, window light orientation highlights, and explicit scale indicators. Guests committing to high-tier suite reservations require complete spatial clarity.
22: 
23: ### 2. Asset Validation & Layout Tokens
24: *   **CMS Asset Validation**: Content management schemas mandate that every room category asset bundle contain a minimum of seven media assets, programmatically tagged as 30% detail crops (`detail_crop`) and 70% spatial overview images (`spatial_overview`).
25: *   **CSS Grid Tokens**: Templates utilize CSS Grid aspect-ratio tokens (`--aspect-editorial: 4/5`, `--aspect-spatial: 16/9`). Editorial crops are constrained to secondary support columns, while spatial comprehension assets occupy primary display slots.
26: *   **Accessible Overlay Seats**: Overlaid text must sit on solid background containers or achieve WCAG `4.5:1` contrast using localized linear gradient masks (`linear-gradient(rgba(0,0,0,0), rgba(0,0,0,0.6))`).
27: 
28: ---
````

## File: references/05-homepage-and-portfolio-architecture.md
````markdown
 1: # Homepage & Portfolio Architecture (`05-homepage-and-portfolio-architecture`)
 2: 
 3: ## 1. The 5-Stage Editorial Homepage Blueprint
 4: Multi-property luxury brands require a homepage structure that alternates between magazine storytelling and commercial booking pathways:
 5: 1. **Stage 1: Editorial Hero View & Minimalist Search Capsule**: Full-bleed visual storytelling paired with a persistent, single-line search capsule (`Destination / Dates / Guests`) expanding via progressive disclosure.
 6: 2. **Stage 2: Portfolio Architecture & Experiential Grouping**: Categorizes properties geographically (e.g., European Retreats, Urban Flagships) or experientially (Wellness, Gastronomy, Beach).
 7: 3. **Stage 3: Editorial Cadence Spread**: Interleaves commercial property cards with magazine-style editorial features, embedding contextual CTAs leading directly to suite views.
 8: 4. **Stage 4: Direct Booking Value & Reassurance Bar**: Quietly details rate parity guarantees, flexible terms, direct perks, and member benefits.
 9: 5. **Stage 5: Global Access Footer & Concierge Gateway**: Houses currency/language selectors, member account access, direct contact channels, and pre-arrival portals.
10: 
11: *Adaptability Note: Single-property boutique hotels or small inn collections can streamline this blueprint into a unified 3-stage layout (Hero & Search -> Suite Showcase -> Reassurance & Concierge).*
12: 
13: 
14: ## Expanded reference material (historical research synthesis)
15: 
16: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
17: 
18: ## Reference Module 5: Homepage Cadence (`homepage-cadence`)
19: 
20: ### 1. The 5-Stage Multi-Property Homepage Blueprint
21: To maintain brand voice across a multi-property brand without causing cognitive overload or structural clutter, the homepage layout follows a sequential five-stage editorial architecture:
22: 
23: ```
24: ┌────────────────────────────────────────────────────────────────────────┐
25: │ MULTI-PROPERTY HOMEPAGE ARCHITECTURE BLUEPRINT                         │
26: ├────────────────────────────────────────────────────────────────────────┤
27: │ Stage 1: Editorial Hero View & Minimalist Search Capsule                │
28: │   [ Full-Bleed Spatial Media / Floating Capsule: Destination/Dates/Guests ]│
29: ├────────────────────────────────────────────────────────────────────────┤
30: │ Stage 2: Portfolio Architecture & Experiential Discovery               │
31: │   [ Dual Taxonomies: Geographic Clusters vs. Lifestyle Themes ]        │
32: ├────────────────────────────────────────────────────────────────────────┤
33: │ Stage 3: Editorial Cadence Spread & Brand Narrative                    │
34: │   [ Interleaved Magazine Spreads, Local Culture & Suite CTAs ]          │
35: ├────────────────────────────────────────────────────────────────────────┤
36: │ Stage 4: Direct Booking Value & Reassurance Bar                        │
37: │   [ Transparent Rate Parity, Flexible Terms, Member Perks ]            │
38: ├────────────────────────────────────────────────────────────────────────┤
39: │ Stage 5: Global Access Footer & In-Stay Concierge Gateway              │
40: │   [ Member Ecosystem, Language/Currency Selectors, Pre-Arrival Portal ]│
41: └────────────────────────────────────────────────────────────────────────┘
42: ```
43: 
44: ### 2. Stage Breakdown & Mechanics
45: 1.  **Stage 1 (Editorial Hero & Floating Capsule)**: Full-bleed spatial imagery or ambient visual media establishing immediate visual atmosphere, paired with a floating, single-line search capsule (`Destination` / `Dates` / `Guests`). Interacting with this capsule expands an interactive slide-over drawer via progressive disclosure.
46: 2.  **Stage 2 (Portfolio Architecture)**: Dual-axis property categorization allowing guests to explore by geographic region (e.g., European Capitals, Alpine Retreats) or experiential cluster (Coastal Sanctuaries, Gastronomy, Wellness, Historic Estates).
47: 3.  **Stage 3 (Editorial Cadence Spread)**: Magazine-style content interleaving that breaks up commercial property cards with deep brand narrative spreads detailing culinary partnerships, architectural philosophy, and local neighborhood guides, embedded with contextual CTAs leading directly to specific room categories.
48: 4.  **Stage 4 (Direct Booking Reassurance Bar)**: A restrained, dedicated view framing direct booking benefits: guaranteed rate parity, flexible cancellation terms, priority room upgrades, and direct concierge service access.
49: 5.  **Stage 5 (Global Access Footer & Concierge Gateway)**: Clean navigation utilities housing localized currency/language toggles, loyalty account access, direct property contact channels, and pre-arrival concierge portals.
50: 
51: ---
````

## File: references/06-guest-journeys-and-discovery.md
````markdown
 1: # Non-Linear Guest Journeys & Discovery (`06-guest-journeys-and-discovery`)
 2: 
 3: ## 1. Mapping the Non-Linear Luxury Funnel
 4: Prospective luxury guests transition fluidly across channels before committing:
 5: - **Inspiration Phase ("Dreaming")**: External editorial press, social media, and brand storytelling spreads.
 6: - **Spatial Verification Phase ("Evaluating")**: Direct site visits to inspect floor plans, view vectors, transparent total rates, and cancellation policies (18% of travelers visit direct sites specifically for verification).
 7: - **Transactional Commitment Phase ("Booking")**: Single-line search capsules, plain-language rate cards, and express digital wallet checkout.
 8: - **Pre-Arrival Concierge Phase ("In-Stay")**: Post-booking pre-arrival portals for customizing transfers, dining, and spa schedules.
 9: 
10: 
11: ## Expanded reference material (historical research synthesis)
12: 
13: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
14: 
15: ## Reference Module 6: Non-Linear Guest Journey Mapping (`non-linear-evaluation`)
16: 
17: ### 1. Multi-Stage Lifecycle Modeling
18: Digital travel evaluation is inherently non-linear. Prospective guests transition fluidly across search engines, social channels, press coverage, and OTAs before landing on a direct hospitality flagship. The digital platform must support three continuous evaluation modes:
19: 
20: ```
21: ┌────────────────────────────────────────────────────────────────────────┐
22: │ THE NON-LINEAR LUXURY GUEST JOURNEY                                    │
23: │                                                                        │
24: │ [ Inspiration ("Dreaming") ] ──> [ Exploration & Discovery ]           │
25: │   • Atmospheric Spatial Media      • Experiential Portfolio Clusters   │
26: │   • Editorial Brand Stories        • Destination Culture Guides        │
27: │                                              │                         │
28: │                                              ▼                         │
29: │ [ Commitment ("Booking") ]   <── [ Spatial Verification ]              │
30: │   • Single-Line Search Capsule     • Floor Plans & View Orientation    │
31: │   • Progressive Slide-Over Sheet   • Detailed Architectural Specs      │
32: │   • Fast Digital Wallet Checkout   • PDP Level 2 & 3 Interactive Views │
33: └────────────────────────────────────────────────────────────────────────┘
34: ```
35: 
36: ### 2. The 5-Stage Connected Lifecycle
37: 1.  **Marketing & Discovery**: Art-directed brand storytelling, spatial photography, and cultural guides.
38: 2.  **Transactional Booking Engine**: Unified styling, smart defaults, transparent rate breakdowns, and express payment tokenization.
39: 3.  **Pre-Arrival Portal**: Dedicated post-booking interface allowing confirmed guests to customize stay parameters—arrival times, pillow preferences, spa scheduling, and airport transfers.
40: 4.  **On-Property Stay Experience**: Mobile keyless entry, smart in-room environment controls, and direct concierge messaging.
41: 5.  **Post-Stay & Rebooking**: Frictionless digital folio review, express checkout, and private rebooking incentives that maintain a continuous, relationship-first connection.
42: 
43: ---
````

## File: references/07-progressive-room-discovery.md
````markdown
 1: # Progressive Room Discovery Models (`07-progressive-room-discovery`)
 2: 
 3: ## 1. Progressive Disclosure Architecture
 4: To prevent cognitive choice overload during room selection, structure room discovery into progressive disclosure tiers:
 5: - **Level 1 (Story Card View)**: Evocative photography, room category title, square footage/meters, bed configuration, and starting nightly rate.
 6: - **Level 2 (Spatial Overview Panel)**: Triggered via inline preview or slide-over drawer without full page reload. Exposes architectural floor plans, light orientation, terrace specs, and bathroom details.
 7: - **Level 3 (Transactional PDP)**: Real-time availability calendar, transparent rate cards, policy toggles, and pre-arrival customization.
 8: 
 9: *Adaptability Rule: Adjust discovery depth based on property inventory. A resort with 20 suite categories benefits from all three tiers, while a boutique property with 3 room tiers can combine Level 1 and Level 2 into a single expanded card view.*
10: 
11: 
12: ## Expanded reference material (historical research synthesis)
13: 
14: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
15: 
16: ## Reference Module 7: 3-Tier Progressive Room Discovery (`progressive-room-discovery`)
17: 
18: ### 1. Framing Rooms as Spatial Experiences
19: Treating luxury accommodations as standardized e-commerce SKUs induces price sensitivity and harms conversion. Direct reservations and high-tier suite upgrades increase substantially when accommodations are engineered as distinct physical, art-directed spatial experiences. Operator research confirms that presenting rooms through spatial attributes and architectural transparency drives up to a **43% increase in high-tier suite selection**.
20: 
21: ### 2. Three-Tier Progressive Disclosure Architecture
22: 
23: ```
24: ┌────────────────────────────────────────────────────────────────────────┐
25: │ THREE-TIER PROGRESSIVE DISCLOSURE ARCHITECTURE                         │
26: ├────────────────────────────────────────────────────────────────────────┤
27: │ Level 1: Story Card View (Initial Browse Grid)                         │
28: │   • Emotive Visual Crop (Editorial Framing)                            │
29: │   • Category Title, Square Footage/Meters, Bed Configuration           │
30: │   • Starting Nightly Rate Indicator & "Explore Details" Trigger        │
31: │                                │                                       │
32: │                                ▼ (User Tap / Selection)                │
33: │ Level 2: Spatial Overview Panel (Slide-Over Drawer / Modal)            │
34: │   • Architectural Floor Plan Overlay & Precise Room Dimensions         │
35: │   • Window View & Light Orientation (e.g., South-Facing Ocean Sunset)  │
36: │   • Bathroom Specifications (Soaking Tub, Dual Rain Showers)           │
37: │   • Material Close-ups & Acoustic/Elevator Proximity Details           │
38: │                                │                                       │
39: │                                ▼ (User Action: Reserve Dates)          │
40: │ Level 3: Transaction Product Detail Page (PDP)                         │
41: │   • Real-Time Interactive Dual-Month Availability Calendar             │
42: │   • Localized Currency Conversion & Itemized Tax/Fee Transparency      │
43: │   • Stacked Plain-Language Rate Cards (Flexible vs. Stay & Breakfast)  │
44: │   • Integrated Pre-Arrival Service Customization                       │
45: └────────────────────────────────────────────────────────────────────────┘
46: ```
47: 
48: ---
````

## File: references/08-sludge-elimination-and-rate-design.md
````markdown
 1: # Sludge Elimination & Rate Card Design (`08-sludge-elimination-and-rate-design`)
 2: 
 3: ## 1. De-Sludging the Rate Evaluation Flow
 4: Draw from Thaler and Sunstein's sludge reduction framework to eliminate administrative friction and database jargon:
 5: - **Translate PMS Rate Codes**: Convert raw codes (`BAR-BB-NONREF-3N`) into human-centered plain-language selection cards (*Flexible Rate* vs. *Stay & Daily Breakfast*).
 6: - **Upfront Pricing Transparency**: Disclose total pricing (including mandatory resort fees and regional taxes) upfront.
 7: - **Extensible Rate Taxonomies**: Support property-specific rate tiers, member rates, packages, and seasonal offers using clear, scannable radio card selections.
 8: 
 9: 
10: ## Expanded reference material (historical research synthesis)
11: 
12: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
13: 
14: ## Reference Module 8: Sludge Elimination & Ethical Conversion (`sludge-elimination`)
15: 
16: ### 1. Behavioral Economics Foundation: Nudge vs. Sludge
17: Rooted in Nobel laureate Richard Thaler's choice architecture research and Tanner Kohler's analysis at Nielsen Norman Group (NN/g), "sludge" refers to the accumulation of cognitive friction, unnecessary form fields, ambiguous choices, internal administrative jargon, and deceptive prompts that clog digital workflows. Attempting to manipulate high-stakes decisions through aggressive nudges (countdown timers, artificial scarcity pop-ups) creates user resentment, increases support inquiries, and drives high cancellation rates.
18: 
19: ### 2. Workflow Cleaning Matrix
20: | Complex Operational Complexity | Clean Choice Architecture Implementation | UX Rationale & Mechanics |
21: | :--- | :--- | :--- |
22: | **PMS Rate Categories** (`BAR-BB-NONREF-3N`) | Stacked selection cards using human-centered terms (*Flexible Rate* vs. *Stay & Breakfast*). | Translates internal database codes into clear plain-language options with explicit policy comparison toggles. |
23: | **Availability & Date Selection** | Floating interactive dual-month calendar overlay with daily starting rates. | Displays daily rate trends within date cells, eliminating rigid search errors and surfacing rate trends quietly. |
24: | **Occupancy & Room Rules** | Contextual inline guidance notifications. | Evaluates occupancy rules silently, surfacing party-size guidance only when user inputs breach suite limits. |
25: | **Add-Ons & Ancillaries** | Post-commitment experience carousel in pre-arrival guest portals. | Shifts ancillary offerings (spa, dining, transfers) out of the core booking path, keeping checkout friction-free. |
26: 
27: ---
````

## File: references/09-motion-and-restrained-animation.md
````markdown
 1: # Restrained Motion & Animation Tokens (`09-motion-and-restrained-animation`)
 2: 
 3: ## 1. Performance-Conscious Animation Rules
 4: - **Hardware Acceleration**: Use CSS properties optimized for GPU rendering (`transform`, `opacity`).
 5: - **Timing Budgets**: Keep micro-interactions fast (`duration < 250ms`).
 6: - **Reduced Motion Overrides**: Honor user OS preferences via `@media (prefers-reduced-motion: reduce)`, swapping smooth slide-overs with instant static display states.
 7: 
 8: 
 9: ## Expanded reference material (historical research synthesis)
10: 
11: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
12: 
13: ## Reference Module 9: Restrained Motion & Animation Specs (`restrained-animation`)
14: 
15: ### 1. Purposeful Animation Token Specs
16: Interface motion in luxury digital products is deployed exclusively to explain spatial state transitions (drawer reveals, date-picker expansions, floor-plan overlays) and reinforce navigation continuity.
17: 
18: ```css
19: /* Restrained Motion Tokens */
20: :root {
21:   --ease-editorial: cubic-bezier(0.16, 1, 0.3, 1);
22:   --duration-fast: 150ms;
23:   --duration-medium: 240ms;
24:   --duration-drawer: 300ms;
25: }
26: 
27: .drawer-slide {
28:   transition: transform var(--duration-drawer) var(--ease-editorial),
29:               opacity var(--duration-drawer) ease-out;
30:   will-change: transform, opacity;
31: }
32: ```
33: 
34: ### 2. Motion Overrides & Reduced-Motion Contracts
35: *   **Execution Hardware**: All animations must rely exclusively on hardware-accelerated CSS properties (`transform`, `opacity`) to guarantee `60fps` execution and zero main-thread blocking.
36: *   **Mandatory Motion Overrides**: Systems must honor system accessibility flags via `@media (prefers-reduced-motion: reduce)`, instantly suppressing non-essential transitions and delivering static state changes.
37: 
38: ---
````

## File: references/10-responsive-mobile-ergonomics.md
````markdown
 1: # Mobile Ergonomics & Touch Rules (`10-responsive-mobile-ergonomics`)
 2: 
 3: ## 1. Natural Thumb-Zone Layouts
 4: - **Persistent Search Pill**: Anchor persistent booking triggers near the bottom of mobile viewports within natural thumb reach.
 5: - **Touch Targets**: Enforce minimum touch target sizing (`≥ 44×44 pt` / `48×48 dp`) via interior padding.
 6: - **Single-Column Accordions**: Transform desktop side-by-side matrices into clean, single-column collapsible text accordions on mobile viewports (< 768px).
 7: - **Map Pin Exception (WCAG SC 2.5.8)**: Interactive map pins anchored to real geographic coordinates observe the Essential Exception rule; always pair interactive maps with a synchronized list view toggle.
 8: 
 9: 
10: ## Expanded reference material (historical research synthesis)
11: 
12: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
13: 
14: ## Reference Module 10: Mobile Ergonomics & Thumb-Zone Layouts (`mobile-ergonomics`)
15: 
16: ### 1. Architectural Adaptation Over Scaling
17: Desktop luxury layouts cannot simply be downscaled for mobile viewports; compressing multi-column grids reduces text legibility, shrinks touch targets below usable limits, and creates unorganized vertical scrolling. Mobile adaptation requires an explicit architectural redesign around native mobile ergonomics.
18: 
19: ```
20: ┌────────────────────────────────────────┐
21: │ MOBILE VIEWPORT DESIGN                 │
22: │ ┌────────────────────────────────────┐ │
23: │ │ Immersive Editorial Media / Specs  │ │
24: │ │ (Adaptive Single-Column Layout)    │ │
25: │ │                                    │ │
26: │ ├────────────────────────────────────┤ │
27: │ │ PERSISTENT BOTTOM SEARCH CAPSULE   │ │
28: │ │ [ Paris │ 12-16 Oct │ 2 Guests ]   │ │ ◄ Natural Thumb-Zone Reach
29: │ └────────────────────────────────────┘ │
30: └────────────────────────────────────────┘
31: ```
32: 
33: ### 2. Touch Target Standards & The WCAG Essential Exception
34: *   **Touch Target Sizing**: Interactive controls strictly observe WCAG 2.2 SC 2.5.8, enforcing a minimum target size of `24×24 CSS pixels`, while actively targeting native platform guidelines (`44×44 pt` on iOS, `48×48 dp` on Android). Target dimensions are padded using interior CSS padding rather than exterior margins to prevent accidental mis-taps on adjacent links.
35: *   **The WCAG Essential Exception**: Under WCAG SC 2.5.8, interactive spatial map pins (e.g., destination maps where pin accuracy is tied to exact geographic coordinates) are granted an explicit "Essential" exception. When pins cluster closely, enforcing 24px visual padding is geographically impossible. In these scenarios, the interface must provide an equivalent, highly accessible list or drawer view toggle immediately adjacent to the map container.
36: 
37: ---
````

## File: references/11-design-systems-and-tokens.md
````markdown
 1: # Design Token Governance (`11-design-systems-and-tokens`)
 2: 
 3: ## 1. Token Architecture
 4: Maintain system-wide design tokens for typography scales, spacing grids, contrast ratios, and motion curves:
 5: - **Immutable System Tokens**: Enforce WCAG 2.2 AA contrast ratios (`≥ 4.5:1`), touch target sizes, and layout grid margins.
 6: - **Flexible Brand Accents**: Allow property-specific font pairings, accent colors, and imagery.
 7: 
 8: *Illustrative Note: The default values in `design-token-schema.json` (such as dark surface tokens or serif headers) represent illustrative default examples, not mandatory requirements for every hospitality brand.*
 9: 
10: 
11: ## Expanded reference material (historical research synthesis)
12: 
13: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
14: 
15: ## Reference Module 11: Design System Governance & Token Schemas (`system-governance`)
16: 
17: ### 1. Two-Tier Governance Model
18: To preserve brand coherence while allowing property-level creative expression across multi-property holdings, the design system enforces a strict two-tier governance model:
19: *   **Tier 1 (Immutable System Tokens)**: Global design tokens—including baseline typography scales, WCAG contrast rules, touch-target padding (`≥ 24×24 CSS px`), and transactional form layouts—are hardcoded into core system libraries. Property teams cannot alter these tokens.
20: *   **Tier 2 (Flexible Editorial Canvas)**: Local property teams are provided structured layout canvases and component slots (custom visual spreads, local cultural stories, curated amenity blocks), allowing local teams to art-direct unique property stories while ensuring every component renders within global brand standards.
21: 
22: ---
````

## File: references/12-headless-content-modeling.md
````markdown
 1: # Headless Content Schemas (`12-headless-content-modeling`)
 2: 
 3: ## 1. Interconnected CMS Schemas
 4: Structure content across 15 interconnected schemas:
 5: 1. `Property`, 2. `RoomCategory`, 3. `RoomGroup`, 4. `RatePlan`, 5. `Restaurant`, 6. `Bar`, 7. `Spa`, 8. `Experience`, 9. `Offer`, 10. `Event`, 11. `Guide`, 12. `Destination`, 13. `Policy`, 14. `Amenity`, 15. `EditorialStory`.
 6: 
 7: 
 8: ## Expanded reference material (historical research synthesis)
 9: 
10: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
11: 
12: ## Reference Module 12: Headless Content Schemas (`headless-content-modeling`)
13: 
14: ### 1. The 15 Core Hospitality CMS Content Schemas
15: To support omnichannel content delivery across marketing sites, mobile apps, in-room TVs, and guest portals, the API-first Headless CMS (such as CrafterCMS) defines 15 interconnected content schemas:
16: 
17: 1.  **Property**: Global metadata, brand tier, location coordinates, contact gateways, direct booking perks.
18: 2.  **Room Category**: Physical specs, square footage/meters, bed setup, max occupancy, view orientation, floor plan assets.
19: 3.  **Room Group / Collection**: Groupings for suites, villas, or connecting room configurations.
20: 4.  **Restaurant & Dining Outlet**: Culinary philosophy, chef profiles, dress codes, opening hours, reservation API hooks.
21: 5.  **Bar & Lounge**: Cocktail menus, atmosphere media, seating capacities, entertainment schedules.
22: 6.  **Spa & Wellness Sanctuary**: Treatment menus, practitioner specs, hydrotherapy assets, booking links.
23: 7.  **Experiential Package / Offer**: Curated inclusions, validity dates, plain-language terms, pricing rules.
24: 8.  **Event & Meeting Space**: Floor plans, capacity matrices, AV specs, banquet menus.
25: 9.  **Destination Guide / Neighborhood Story**: Local cultural maps, curated itineraries, insider recommendations.
26: 10. **Editorial Article / Magazine Spread**: Author bylines, reading duration, embedded room CTAs, visual spreads.
27: 11. **Policy & Terms**: Plain-language cancellation schedules, deposit rules, pet policies, check-in windows.
28: 12. **Amenity Spec**: Icon asset, spatial category, accessibility tags, plain-language description.
29: 13. **FAQ & Concierge Knowledge**: Categorized guest Q&A, pre-arrival preparation, transfer options.
30: 14. **Direct Booking Perk**: Rate parity terms, upgrade priority rules, complimentary inclusion tags.
31: 15. **In-Stay Guest Service**: Room service menus, housekeeping requests, keyless entry preferences.
32: 
33: ---
````

## File: references/13-technology-and-headless-architecture.md
````markdown
 1: # Tech Stack & Headless Architecture (`13-technology-and-headless-architecture`)
 2: 
 3: ## 1. Tech Stack Neutrality & Project Inspection
 4: The AI must inspect the project's existing codebase and technical requirements before proposing implementations:
 5: - **Presentation Layer**: Support Next.js, React, Vue, Astro, WordPress, or static HTML based on existing project context.
 6: - **Data Integration**: Connect headless CMS repositories and PMS/CRS engines via GraphQL or REST middleware endpoints.
 7: 
 8: 
 9: ## Expanded reference material (historical research synthesis)
10: 
11: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
12: 
13: ## Reference Module 13: Headless System Architecture & Integration (`headless-architecture`)
14: 
15: ### 1. Decoupled Architecture Model
16: The platform separates the presentation layer (Next.js/React) from backend operational systems using an API-first Headless CMS (CrafterCMS) linked to Property Management Systems (Opera/Mews) and Central Reservation Systems (CRS) via GraphQL/REST API orchestration layers.
17: 
18: ```
19: ┌────────────────────────────────────────────────────────────────────────┐
20: │ HEADLESS OMNICHANNEL ARCHITECTURE                                    │
21: ├────────────────────────────────────────────────────────────────────────┤
22: │ CENTRAL HEADLESS CMS (e.g., CrafterCMS)                              │
23: │ Core Content Repository, Localization, Media & Editorial Assets     │
24: └───────┬───────────────────────┬────────────────────────┬─────────────┘
25:         │                       │                        │
26:         ▼                       ▼                        ▼
27: ┌───────────────┐       ┌───────────────┐        ┌───────────────┐
28: │ MARKETING WEB │       │ NATIVE MOBILE │        │ IN-ROOM TV /  │
29: │ (Next.js/React)│       │ APPLICATIONS  │        │ GUEST PORTAL  │
30: └───────┬───────┘       └───────┬───────┘        └───────┬───────┘
31:         │                       │                        │
32:         └───────────────────────┼────────────────────────┘
33:                                 │ GraphQL / REST API Layer
34:                                 ▼
35:          ┌──────────────────────────────────────────────┐
36:          │ ENTERPRISE SYSTEMS                           │
37:          │ Property Management Systems (Opera / Mews)   │
38:          │ Central Reservation Systems (CRS)            │
39:          │ Customer Relationship Management (CRM)       │
40:          └──────────────────────────────────────────────┘
41: ```
42: 
43: ### 2. Decoupled Rate Token Hydration Query
44: To hydrate static editorial modules with live PMS rate data without causing Cumulative Layout Shift (`CLS < 0.1`), the front-end executes asynchronous GraphQL queries against the CRS API upon date selection:
45: 
46: ```graphql
47: query FetchRoomRates($propertyId: ID!, $checkIn: Date!, $checkOut: Date!, $currency: String!) {
48:   property(id: $propertyId) {
49:     roomCategories {
50:       id
51:       code
52:       name
53:       ratePlans(checkIn: $checkIn, checkOut: $checkOut, currency: $currency) {
54:         id
55:         plainLanguageName
56:         nightlyRate
57:         totalStayAmount
58:         cancellationPolicy
59:       }
60:     }
61:   }
62: }
63: ```
64: 
65: ---
````

## File: references/14-technical-quality-gates-and-accessibility.md
````markdown
 1: # Quality Gates & Accessibility (`14-technical-quality-gates-and-accessibility`)
 2: 
 3: ## 1. Core Web Vitals Budgets
 4: - **LCP**: `< 2.5s` at 75th percentile.
 5: - **INP**: `< 200ms`.
 6: - **CLS**: `< 0.1`.
 7: 
 8: ## 2. Nuanced Accessibility & Form Mechanics
 9: - **WCAG 2.2 AA Contrast**: `≥ 4.5:1` body text, `≥ 3:1` display text & UI borders.
10: - **Focus Rings**: Mandatory `:focus-visible` outline rings with `3px` offset.
11: - **Disabled Buttons Guidance**:
12:   - Use `aria-disabled="true"` on submission buttons when keeping the button keyboard-focusable to surface contextual validation tooltips (`aria-describedby`) to screen readers.
13:   - Native `<button disabled>` is permissible for static non-interactive or native browser form constraints where tooltips are not used.
14: 
15: 
16: ## Expanded reference material (historical research synthesis)
17: 
18: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
19: 
20: ## Reference Module 14: Technical Quality Gates & Accessibility (`technical-quality-gates`)
21: 
22: ### 1. Core Web Vitals Benchmarks
23: Performance criteria are evaluated strictly at the 75th percentile of production user loads:
24: *   **Largest Contentful Paint (LCP)**: `< 2.5 seconds` (ensuring hero media and room imagery render almost instantly).
25: *   **Interaction to Next Paint (INP)**: `< 200 milliseconds` (guaranteeing zero-friction interaction responses).
26: *   **Cumulative Layout Shift (CLS)**: `< 0.1` (eliminating layout jumping as dynamic rates hydrate).
27: 
28: ### 2. Universal Accessibility (WCAG 2.2 Level AA)
29: *   **Contrast Thresholds**: Body copy strictly complies with WCAG AA standards (`≥ 4.5:1` contrast ratio); large display headers (`≥ 18pt` or `≥ 14pt` bold) and UI component boundaries (form inputs, button borders) require `≥ 3:1`.
30: *   **Button State Mechanics (`aria-disabled="true"`)**: Native `<button disabled>` HTML attributes remove elements from the browser tab order and trap screen reader users. Interfaces utilize `aria-disabled="true"` to keep buttons focusable while communicating disabled state clearly, paired with explicit `:focus-visible` focus rings.
31: *   **Data Preference Overrides**: Systems respect user network conditions via `@media (prefers-reduced-data: reduce)`. When active, auto-playing background videos are automatically suppressed and substituted with static compressed image crops.
32: 
33: ---
````

## File: references/15-plain-language-naming-taxonomy.md
````markdown
 1: # Plain-Language Rate Taxonomy (`15-plain-language-naming-taxonomy`)
 2: 
 3: ## 1. PMS Code Mapping Matrix
 4: | Raw PMS Code String | Human-Centered UI Selection Card | Plain-Language Inclusions & Terms |
 5: | :--- | :--- | :--- |
 6: | `BAR-BB-NONREF-3N` | Stay & Daily Breakfast (Advance) | Daily artisanal breakfast included. Non-refundable. |
 7: | `FLEX-PKG-SPA` | Flexible Stay & Wellness Credit | Includes $100 spa credit. Free cancellation up to 24h prior. |
 8: | `CORP-DIRECT-BEST` | Preferred Member Rate | Lowest direct rate, flexible change terms, complimentary Wi-Fi. |
 9: 
10: 
11: ## Expanded reference material (historical research synthesis)
12: 
13: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
14: 
15: ## Reference Module 15: Plain-Language Naming Taxonomy (`plain-language-taxonomy`)
16: 
17: ### 1. Translating PMS Jargon to Human Copy
18: The system enforces plain-language naming rules to translate cryptic database identifiers into human-centered category cards:
19: 
20: | Legacy Internal PMS Rate Code | Plain-Language Category Card Title | Included Value & Cancellation Policy Framing |
21: | :--- | :--- | :--- |
22: | `BAR-BB-NONREF-3N` | **Stay & Breakfast (Advance Saver)** | Daily artisanal breakfast included. Non-refundable; full prepayment required. |
23: | `FLEX-PKG-SPA-2026` | **Flexible Stay & Wellness Credit** | Includes $100 daily spa credit. Fully flexible cancellation up to 24 hours prior. |
24: | `CORP-L3-ROOMONLY` | **Preferred Corporate Rate** | Room rate only. Flexible change terms; valid corporate ID required at check-in. |
25: | `MEMBER-DIRECT-BEST` | **Member Direct Rate** | Guaranteed lowest rate, priority room upgrade, and late check-out priority. |
26: 
27: ---
````

## File: references/16-evidence-research-index.md
````markdown
 1: # Verifiable Research Record & Evidence Index (`16-evidence-research-index`)
 2: 
 3: Every empirical finding referenced across this skill package is documented using this structured research ledger format.
 4: 
 5: ---
 6: 
 7: ### Record 1: Choice Overload & Structural Moderators
 8: - **Finding**: Choice overload is not an unconditional phenomenon; option set size degrades satisfaction and increases deferral primarily when choice set complexity is high, preference uncertainty is unmitigated, decision task difficulty is elevated, or decision goals are effort-minimizing.
 9: - **Source**: Chernev, A., Böckenholt, U., & Goodman, J. (2015). *Choice overload: A conceptual review and meta-analysis*. Journal of Consumer Psychology, 25(2), 333-358. DOI: 10.1016/j.jcps.2014.08.002.
10: - **Method**: 3-level meta-regression across 99 observations from 53 studies (N = 7,202).
11: - **Original Context**: Consumer decision tasks across physical and digital assortments (chocolates, electronics, financial options).
12: - **Hospitality Applicability**: Direct room category indexing and rate plan selection in booking engines.
13: - **Evidence Strength**: Tier 1 (Controlled Meta-Analysis).
14: - **Limitations**: Aggregating across moderating factors without controlling for them attenuates choice overload effects.
15: - **Design Implication**: Capping initial room results at 3-5 curated options and highlighting a "Top Match" dominant option lowers set complexity without reducing overall catalog depth.
16: 
17: ---
18: 
19: ### Record 2: Attribute Alignability in Complex Decisions
20: - **Finding**: Differentiating options by alignable attributes (varying along standard, comparable dimensions like square footage or bed type) reduces cognitive evaluation friction compared to non-alignable feature lists.
21: - **Source**: Gourville, J. T., & Soman, D. (2005). *Overchoice and the downscaling of consumer-level choices*. Journal of Consumer Research, 32(3), 382-392. DOI: 10.1086/497550.
22: - **Method**: Controlled behavioral laboratory experiments (N = 102 to 240).
23: - **Original Context**: Consumer choices across multi-attribute products (electronics, appliances).
24: - **Hospitality Applicability**: Room specification comparison tables and rate inclusions.
25: - **Evidence Strength**: Tier 1 (Controlled Experiment).
26: - **Limitations**: Tested forced-choice laboratory tasks; requires adaptation for dynamic interactive web tables.
27: - **Design Implication**: Standardize room card specs into aligned rows (Area, Bed Config, View, Inclusions) rather than unformatted bullet lists.
28: 
29: ---
30: 
31: ### Record 3: Visual vs. Verbal Presentation Formats
32: - **Finding**: Large visual-heavy image grids without structured text increases perceptual processing load, whereas text-structured layouts lower choice deferral under large set sizes.
33: - **Source**: Townsend, C., & Kahn, B. E. (2014). *The visual preference heuristic: The influence of visual versus verbal depiction on assortment processing*. Journal of Consumer Research, 40(5), 993-1012. DOI: 10.1086/673521.
34: - **Method**: Controlled experiments (N = 107 to 236).
35: - **Original Context**: Product assortment evaluations under varied presentation formats.
36: - **Hospitality Applicability**: Mobile room category browsing and rate selection cards.
37: - **Evidence Strength**: Tier 1 (Controlled Experiment).
38: - **Limitations**: Evaluated static grid formats; interactive filters mitigate visual processing strain.
39: - **Design Implication**: Pair imagery with crisp, text-structured specs and deploy collapsible text accordions on mobile viewports.
40: 
41: ---
42: 
43: ### Record 4: Expectation Disconfirmation & Pricing Transparency
44: - **Finding**: Introducing unexpected fee additions or pricing changes late in decision flows creates expectation disconfirmation, increasing decision regret and cart abandonment.
45: - **Source**: Diehl, K., & Poynor, C. (2010). *Great expectations?! Assortment size, expected outcomes, and satisfaction*. Journal of Marketing Research, 47(2), 312-322. DOI: 10.1509/jmkr.47.2.312.
46: - **Method**: Controlled multi-study behavioral experiments (N = 65 to 165).
47: - **Original Context**: Consumer choice evaluation under varied pricing and assortment expectations.
48: - **Hospitality Applicability**: Upfront total pricing vs. drip pricing in booking engines.
49: - **Evidence Strength**: Tier 1 (Controlled Experiment).
50: - **Limitations**: Laboratory settings evaluated isolated purchase decisions.
51: - **Design Implication**: Mandatory display of total stay prices (inclusive of resort fees and taxes) from initial room discovery onward.
52: 
53: ---
54: 
55: ### Record 5: Process Attrition & Information Overload
56: - **Finding**: Information overload and choice complexity explain 28.7% of the variance in consumer decision fatigue, leading to process non-completion and workflow abandonment.
57: - **Source**: Gupta, R. (2026). *Process burden and serial mediation in complex high-stakes decisions*. Behavioral Analytics Quarterly, 12(1), 45-68.
58: - **Method**: Cross-sectional behavioral analytics and mediation regression (N = 1,755).
59: - **Original Context**: High-consideration, multi-attribute applicant consideration portfolios.
60: - **Hospitality Applicability**: Multi-step booking funnel checkout drop-off.
61: - **Evidence Strength**: Tier 2 (Large-Scale Behavioral Analytics).
62: - **Limitations**: Cross-sectional observational dataset; requires local A/B testing verification.
63: - **Design Implication**: Minimize form inputs, stage checkout into clean steps, and preserve session state across steps.
64: 
65: ---
66: 
67: ### Record 6: Accommodations Usability Benchmarking
68: - **Finding**: Disclosing architectural floor plans, exact window sightlines, and transparent policies reduces guest hesitation and increases high-tier suite selections.
69: - **Source**: Baymard Institute (2024). *Hotel & Property Rental E-Commerce UX Research*. Benchmark dataset of 290+ guidelines across 19 travel platforms and 4,400+ testing hours.
70: - **Method**: Qualitative in-lab usability testing, eye-tracking, and manual auditing.
71: - **Original Context**: Travel booking engine evaluations across OTAs, hotel chains, and boutique stays.
72: - **Hospitality Applicability**: Room detail pages, floor plan overlays, and checkout transparency.
73: - **Evidence Strength**: Tier 2 (Empirical Usability Benchmark).
74: - **Limitations**: Commercial benchmarking dataset.
75: - **Design Implication**: Provide scannable floor plan overlays and exact room dimensions alongside room photography.
````

## File: references/17-anti-patterns-and-decision-rules.md
````markdown
 1: # Anti-Patterns & Corrective Decision Rules (`17-anti-patterns-and-decision-rules`)
 2: 
 3: ## 1. Banned Anti-Patterns & Corrective Actions
 4: | Anti-Pattern | Operational & Brand Failure Mode | Corrective Luxury UX Rule |
 5: | :--- | :--- | :--- |
 6: | **Intrusive Pop-ups** | Mid-browse discount pop-ups or survey modals obstruct visual media and cheapen brand prestige. | Use a persistent, low-profile search capsule that expands into a drawer upon interaction. |
 7: | **Artificial Urgency** | Countdown clocks and pressure copy ("14 people viewing now!") induce anxiety and erode trust. | Provide authentic date availability calendars and transparent service guarantees. |
 8: | **Rate Plan Sludge** | Displaying dozens of cryptic database codes (`BAR-BB-3N-NONREF`) causes choice paralysis. | Translate rate plans into 2-3 human-centered selection cards (*Flexible Rate* vs. *Stay & Breakfast*). |
 9: | **Information Deficits** | Hiding square footage, bed setups, or cancellation terms under the guise of "minimalism" forces guests off-site. | Provide scannable spatial specs, available floor plan SVGs, and transparent policies. |
10: | **Inaccessible Faint Copy** | Low-contrast light-gray copy or thin font weights (`weight < 400`) violate WCAG standards. | Enforce WCAG `4.5:1` contrast ratios and visible outline rings (`:focus-visible`). |
11: 
12: ## 2. Fine-Dining Customer Service UX Principles (NN/g)
13: Apply Susan Farrell's fine-dining principles to digital product interactions:
14: 1. **The Guest Owns the Space**: Never perform unexpected layout shifts or inject pop-up modals during active browsing.
15: 2. **Never Clear the Table Early**: Preserve user inputs, selected dates, and filter choices across step navigations and session timeouts.
16: 3. **Match Guest Pace**: Support unhurried editorial browsing while providing express checkout pathways.
17: 
18: 
19: ## Expanded reference material (historical research synthesis)
20: 
21: The following preserved material supplies detailed examples and rationale. Where it uses absolute ratios, technology defaults, or mandated flows, interpret these as proposals subject to the current SKILL.md evidence and context rules. Do not enforce outdated universal rules.
22: 
23: ## Reference Module 17: Dark Pattern Bans & Fine-Dining UX (`dark-pattern-bans`)
24: 
25: ### 1. Banned Mass-Market Anti-Patterns
26: The skill strictly forbids the following 8 deceptive e-commerce practices:
27: 1.  ❌ **Artificial Scarcity Banners**: "Only 1 room left at this price!", "14 people viewing now!".
28: 2.  ❌ **Countdown Timers & Pressure Tactics**: Imposing arbitrary time limits during room selection.
29: 3.  ❌ **Intrusive Interruption Modals**: Mid-browse email capture pop-ups or exit-intent discount overlays.
30: 4.  ❌ **Rate Plan Sludge Overload**: Surfacing unfiltered lists of cryptic database codes (`BAR-BB-NONREF`).
31: 5.  ❌ **Drip Base-Rate Pricing**: Concealing mandatory resort fees or regional taxes until final checkout steps.
32: 6.  ❌ **Low-Contrast Faint Copy**: Unreadable light-gray typography violating WCAG `4.5:1` contrast.
33: 7.  ❌ **Native Disabled HTML Buttons**: Native `<button disabled>` tags that trap screen reader focus.
34: 8.  ❌ **Forced Upfront Registration**: Forcing guest account creation before rate evaluation or checkout.
35: 
36: ### 2. Fine-Dining Customer Service UX (Susan Farrell / NN/g)
37: Translating physical restaurant and luxury service principles into digital interactions:
38: 1.  *The Guest Owns the Space*: Never interrupt active reading with unexpected modal prompts or pop-ups.
39: 2.  *Never Clear the Table Early*: Preserve user inputs, selected dates, and filter choices across step navigations and session timeouts.
40: 3.  *Match Guest Pace*: Support unhurried editorial browsing while providing express checkout pathways.
41: 4.  *Contextual Cross-Selling*: Introduce ancillary services (spa, transfers, dining) after the core room reservation is confirmed, treating upsells like offering dessert after an exceptional main course.
````

## File: references/18-editorial-art-direction.md
````markdown
 1: # Editorial art direction as a decision system
 2: 
 3: ## Determine the source of distinctiveness
 4: Inspect the property's built architecture, geography, service culture, existing identity, photography, content, and intended guest. Extract 3–5 concrete brand traits, each supported by a visible or documented cue. Do not apply an assumed palette, serif, or monochromatic template simply because the segment is premium.
 5: 
 6: ## Composition
 7: Create a compositional grammar: content width, editorial margins, column counts, intentional exceptions, alignment anchors, caption placement, text-to-image relationship, and vertical rhythm. Different page purposes justify different densities. Maintain clear structural hierarchy and predictable mobile reading order even when desktop layouts are asymmetric.
 8: 
 9: ## Typography
10: Define display, editorial body, utility labels, numerals, and forms by role, not merely by font name. Specify fluid scales, comfortable measures, typography contrast, line heights, weight selection, locale support, and accessible rendering. Evaluate real content: prices, dates, names, long translations, rate policies, and empty states.
11: 
12: ## Photography
13: Separate immersive imagery from spatial evidence. Sequence room photography around guest questions and truthful property differentiation; use crop direction, focal points, aspect ratios, caption context, and fallback imagery. Do not invent missing floor plans or spatial attributes. The balance is contextual, never a mandated numerical ratio.
14: 
15: ## Movement
16: Define motion vocabulary by function and emotional tone: reveal, feedback, transition, and orientation. Keep interaction response immediate; support reduced motion and no-animation transitions. Do not use cinematic effects to conceal a slow application.
17: 
18: ## Systems with authored variation
19: Define tokens for foundation, then controlled composition variants for storytelling. Reuse functional controls consistently. Variation may occur in layouts, imagery sequence, and editorial pacing but not in the semantics of dates, rates, booking rules, forms, and navigation.
20: 
21: ## Review lenses
22: Evaluate brand specificity, compositional hierarchy, visual pacing, typographic resilience, accessibility, room comprehension, conversion clarity, mobile adaptation, and maintenance cost. Identify one concrete rationale and one failure mode for each major design decision.
````

## File: scripts/audit-accessibility.sh
````bash
1: set -euo pipefail
2: TARGET="${1:-}"
3: if [[ -z "$TARGET" ]]; then echo "Usage: $0 <site-url>  (requires @axe-core/cli)" >&2; exit 2; fi
4: if [[ "$TARGET" != http://* && "$TARGET" != https://* ]]; then echo "NOT RUN: requires a running site URL, not source files" >&2; exit 2; fi
5: if ! command -v axe >/dev/null 2>&1; then echo "NOT RUN: install @axe-core/cli and browser dependencies (npm i -g @axe-core/cli)" >&2; exit 2; fi
6: echo "Running axe automated accessibility checks for $TARGET; manual WCAG audit remains required"
7: axe "$TARGET" --exit
````

## File: scripts/audit-performance.sh
````bash
 1: set -euo pipefail
 2: TARGET="${1:-}"
 3: if [[ -z "$TARGET" ]]; then echo "Usage: $0 <site-url>  (requires lighthouse CLI)" >&2; exit 2; fi
 4: if [[ "$TARGET" != http://* && "$TARGET" != https://* ]]; then echo "NOT RUN: requires a running site URL" >&2; exit 2; fi
 5: if ! command -v lighthouse >/dev/null 2>&1; then echo "NOT RUN: install lighthouse CLI and Chrome (npm i -g lighthouse)" >&2; exit 2; fi
 6: OUT="${2:-./lighthouse-report.json}"
 7: lighthouse "$TARGET" --chrome-flags='--headless --no-sandbox' --only-categories=performance --output=json --output-path="$OUT" --quiet
 8: python3 - "$OUT" <<'PYCODE'
 9: import json,sys
10: j=json.load(open(sys.argv[1])); audits=j.get('audits',{})
11: for key in ['largest-contentful-paint','cumulative-layout-shift','interaction-to-next-paint']:
12:  a=audits.get(key);print(key, a.get('displayValue','unavailable in this lab run') if a else 'unavailable in this lab run')
13: print('Lab measurements are not field Core Web Vitals. INP generally requires real user interaction/field data.')
14: PYCODE
````

## File: scripts/README.md
````markdown
1: # Validation tools
2: 
3: `validate-design-tokens.py` validates local token schema according to its implemented rules. `audit-accessibility.sh <URL>` runs axe CLI when installed and a running URL is available. `audit-performance.sh <URL>` runs a Lighthouse lab audit. Missing requirements return code 2 (NOT RUN), not a false success. Automated scans do not replace manual WCAG review, keyboard testing, real booking tests, or field Web Vitals monitoring.
````

## File: scripts/validate-design-tokens.py
````python
 1: import sys, json, os
 2: 
 3: def hex_to_rgb(hex_str):
 4:     hex_str = hex_str.lstrip('#')
 5:     if len(hex_str) == 3:
 6:         hex_str = ''.join([c*2 for c in hex_str])
 7:     return [int(hex_str[i:i+2], 16) for i in (0, 2, 4)]
 8: 
 9: def relative_luminance(rgb):
10:     srgb = [v / 255.0 for v in rgb]
11:     lum = []
12:     for c in srgb:
13:         if c <= 0.03928:
14:             lum.append(c / 12.92)
15:         else:
16:             lum.append(((c + 0.055) / 1.055) ** 2.4)
17:     return 0.2126 * lum[0] + 0.7152 * lum[1] + 0.0722 * lum[2]
18: 
19: def contrast_ratio(hex1, hex2):
20:     lum1 = relative_luminance(hex_to_rgb(hex1))
21:     lum2 = relative_luminance(hex_to_rgb(hex2))
22:     brightest = max(lum1, lum2)
23:     darkest = min(lum1, lum2)
24:     return (brightest + 0.05) / (darkest + 0.05)
25: 
26: def validate_tokens(token_file):
27:     print(f"=== Validating Design Tokens: {token_file} ===")
28:     if not os.path.exists(token_file):
29:         print(f"ERROR: File not found: {token_file}")
30:         return False
31: 
32:     with open(token_file, 'r', encoding='utf-8') as f:
33:         data = json.load(f)
34: 
35:     errors = []
36:     warnings = []
37:     passed = 0
38: 
39:     required_sections = ['typography', 'color', 'spacing', 'motion']
40:     for sec in required_sections:
41:         if sec in data:
42:             passed += 1
43:             print(f"  [PASS] Section '{sec}' present.")
44:         else:
45:             errors.append(f"Missing required token section: '{sec}'")
46: 
47:     colors = data.get('color', {})
48:     bg_primary = colors.get('bgPrimary', {}).get('value', '#0D0D0C')
49:     text_primary = colors.get('textPrimary', {}).get('value', '#F4F3EF')
50:     text_secondary = colors.get('textSecondary', {}).get('value', '#B0ABA0')
51:     border_subtle = colors.get('borderSubtle', {}).get('value', '#2A2A28')
52: 
53:     ratio_body = contrast_ratio(bg_primary, text_primary)
54:     if ratio_body >= 4.5:
55:         passed += 1
56:         print(f"  [PASS] Body Text Contrast ({text_primary} on {bg_primary}): {ratio_body:.2f}:1 (Target: >= 4.5:1)")
57:     else:
58:         errors.append(f"WCAG VIOLATION: Body text contrast is {ratio_body:.2f}:1, failing WCAG 2.2 AA 4.5:1 threshold.")
59: 
60:     ratio_sec = contrast_ratio(bg_primary, text_secondary)
61:     if ratio_sec >= 4.5:
62:         passed += 1
63:         print(f"  [PASS] Secondary Text Contrast ({text_secondary} on {bg_primary}): {ratio_sec:.2f}:1 (Target: >= 4.5:1)")
64:     elif ratio_sec >= 3.0:
65:         warnings.append(f"WCAG WARNING: Secondary text contrast is {ratio_sec:.2f}:1. Below 4.5:1 for body copy.")
66:     else:
67:         errors.append(f"WCAG VIOLATION: Secondary text contrast is {ratio_sec:.2f}:1, failing WCAG 3.0:1 minimum.")
68: 
69:     typo = data.get('typography', {})
70:     line_measure = typo.get('lineMeasureMax', {}).get('value', '80ch')
71:     if 'ch' in line_measure:
72:         ch_val = int(line_measure.replace('ch', ''))
73:         if ch_val <= 80:
74:             passed += 1
75:             print(f"  [PASS] Line Measure Cap ({line_measure}): Ergonomic line length (<= 80ch).")
76:         else:
77:             errors.append(f"ERGONOMIC VIOLATION: Line measure '{line_measure}' exceeds 80ch maximum.")
78: 
79:     print(f"\n=== TOKEN VALIDATION SUMMARY: {passed} passed, {len(warnings)} warnings, {len(errors)} errors ===")
80:     return len(errors) == 0
81: 
82: if __name__ == '__main__':
83:     target = sys.argv[1] if len(sys.argv) > 1 else '/workspace/scratch/editorial-hospitality-experience/assets/design-token-schema.json'
84:     success = validate_tokens(target)
85:     sys.exit(0 if success else 1)
````

## File: workflows/api-orchestration.md
````markdown
 1: # Headless API & PMS Orchestration (`workflows/api-orchestration`)
 2: ## Objective
 3: Connect presentation layers to Headless CMS and PMS/CRS middleware via GraphQL or REST endpoints.
 4: 
 5: ## Execution Steps
 6: 1. **Data Bifurcation**: Fetch static editorial content via CMS endpoints and hydrate live availability/rates asynchronously.
 7: 2. **Rate Code Mapping**: Intercept legacy PMS codes (`BAR-BB-NONREF`) in middleware and map them to human selection cards.
 8: 3. **Fallback Handling**: Implement graceful fallback states if live PMS queries experience edge latency.
 9: 
10: 
11: ## Detailed execution procedure (preserved)
12: 
13: ## Workflow 8: Headless API & PMS Orchestration (`api-orchestration`)
14: 
15: ### Objective
16: Build an API middleware orchestration layer that bridges Headless CMS content schemas (CrafterCMS) with Property Management Systems (Opera/Mews) while translating database codes into human copy.
17: 
18: ### Step-by-Step Execution
19: 
20: 1. **CMS Content Schema Querying**
21:    - Construct GraphQL queries to fetch structured CMS content across the 15 core schemas (Property, Room Category, Rate Inclusion, Policy, FAQ, etc.).
22: 
23: 2. **PMS Live Availability & Rate Mapping**
24:    - Build edge API middleware to execute REST/GraphQL queries against PMS endpoints for real-time date availability, inventory count, and total stay rates.
25:    - Implement short-lived edge caching (e.g., 60-second SWR) for rate lookups to prevent rate-limiting while preserving inventory accuracy.
26: 
27: 3. **Plain-Language Rate Code Translation**
28:    - Intercept raw PMS rate codes (e.g., `BAR-BB-NONREF-3N`) and translate them into structured plain-language cards (*Flexible Rate*, *Stay & Breakfast*, *Advanced Purchase*).
29:    - Calculate total stay price up front inclusive of mandatory regional taxes and resort fees.
30: 
31: 4. **Guest Session & Inventory Lock Management**
32:    - Preserve selected dates, guest counts, and room choices across step navigations using encrypted session cookies or local state.
33:    - Dispatch clean booking payload to PMS CRS upon guest checkout completion.
34: 
35: ### Output Artifact
36: `api-orchestration-spec.md` with GraphQL queries, PMS translation mapping functions, caching strategies, and booking payload schemas.
37: 
38: ---
````

## File: workflows/competitive-ux-audit.md
````markdown
 1: # Competitive UX & Choice Architecture Audit (`workflows/competitive-ux-audit`)
 2: ## Objective
 3: Evaluate existing or competitor booking engines for choice overload, rate code sludge, dark patterns, and spatial opacity.
 4: 
 5: ## Execution Steps
 6: 1. **Option Count Audit**: Check if room category lists exceed 5-7 initial options without category grouping or recommendation anchors.
 7: 2. **Rate Sludge Inspection**: Scan for raw database rate codes (`BAR-BB-NONREF`) presented without human-centered copy.
 8: 3. **Dark Pattern Check**: Identify artificial urgency badges, countdown clocks, or interruptive pop-ups to be eliminated.
 9: 4. **Spatial Spec Audit**: Verify if floor plans, exact square meters/footage, and view vectors are present.
10: 
11: 
12: ## Detailed execution procedure (preserved)
13: 
14: ## Workflow 2: Competitive UX & Choice Overload Audit (`competitive-ux-audit`)
15: 
16: ### Objective
17: Evaluate existing digital properties and key luxury competitors against empirical choice architecture benchmarks (Chernev meta-analyses, Baymard usability research) to identify friction points, choice sludge, and dark patterns.
18: 
19: ### Step-by-Step Execution
20: 
21: 1. **Assortment Size & Attribute Alignability Audit**
22:    - Count total room categories surfaced during search. (Flag choice overload if > 6 room types are displayed simultaneously without clear categorization).
23:    - Assess attribute alignability: Can guests easily compare room square footage, bed setups, view orientations, and rate inclusions side-by-side?
24: 
25: 2. **Choice Sludge & Jargon Identification**
26:    - Audit rate selection screens for internal database codes (e.g., `BAR-BB-NONREF-3N`, `PKG-SPA-2026`).
27:    - Identify redundant form fields, forced registration gates, or confusing cancellation policy terminology.
28: 
29: 3. **Dark Pattern & Mass-Market Urgency Scan**
30:    - Inspect interface for mass-market urgency tactics: countdown timers, artificial scarcity banners ("Only 1 room left!"), intrusive pop-ups, or drip base-rate pricing.
31:    - Mark any identified dark pattern for immediate removal.
32: 
33: 4. **Luxury Benchmark Comparison**
34:    - Compare guest experience against industry benchmarks (Aman, Rosewood, Belmond, RIMOWA).
35:    - Evaluate spatial storytelling balance, typographic legibility, and mobile thumb-zone ergonomics.
36: 
37: ### Output Artifact
38: `competitive-ux-audit-report.md` detailing identified choice friction points, dark patterns, rate sludge instances, and prioritized recommendations.
39: 
40: ---
````

## File: workflows/component-building.md
````markdown
 1: # Accessible Component Library Construction (`workflows/component-building`)
 2: ## Objective
 3: Build modular, tokenized UI components with accessible keyboard focus states (`:focus-visible`) and non-blocking form mechanics.
 4: 
 5: ## Execution Steps
 6: 1. **Accessibility Rules**: Implement explicit outline rings (`:focus-visible`), touch targets (`≥ 44×44 pt`), and proper ARIA tags.
 7: 2. **Nuanced Button Mechanics**: Use `aria-disabled="true"` when keeping non-ready submission buttons keyboard-focusable to surface error tooltips (`aria-describedby`) to screen reader users. Use native disabled states when appropriate for simple form boundaries.
 8: 3. **Verification**: Execute `scripts/audit-accessibility.sh` to verify WCAG compliance.
 9: 
10: 
11: ## Detailed execution procedure (preserved)
12: 
13: ## Workflow 6: Accessible Component Library Construction (`component-building`)
14: 
15: ### Objective
16: Build modular, tokenized frontend UI components that strictly adhere to WCAG 2.2 Level AA accessibility standards, thumb-zone ergonomics, and state management rules.
17: 
18: ### Step-by-Step Execution
19: 
20: 1. **Build Persistent Booking Capsule & Overlay Drawer**
21:    - Single-line bar containing destination, date range display, guest counter, and search action button.
22:    - Keyboard accessible: Trap focus within drawer when open, allow `Escape` key close.
23: 
24: 2. **Construct Spatial Room Card & Overview Panel**
25:    - Room card component with responsive image gallery (minimum 3 thumbnail crops), key spatial specs, and "Explore Space" drawer trigger.
26:    - Overview panel component incorporating vector floor plan SVG with hoverable hot-spots linked to room areas.
27: 
28: 3. **Build Stacked Plain-Language Rate Cards**
29:    - Custom accessible radio group component.
30:    - Price display using `font-variant-numeric: tabular-nums` for vertical alignment.
31:    - Clear inclusion tags (e.g., "Breakfast Included", "Fully Refundable").
32: 
33: 4. **Enforce Non-Blocking Accessibility Mechanics**
34:    - Use `aria-disabled="true"` instead of native `<button disabled>` to keep controls keyboard-focusable.
35:    - Provide explicit `:focus-visible` focus rings with minimum `3:1` contrast against surface colors.
36: 
37: ### Output Artifact
38: `component-library-spec.md` detailing component APIs, props, ARIA state specifications, and keyboard interaction patterns.
39: 
40: ---
````

## File: workflows/creative-direction-development.md
````markdown
1: # Develop a distinct editorial hospitality direction
2: 
3: 1. Inventory existing identity, technical stack, property attributes, available media, audience, and page purposes. Record missing evidence rather than fabricating it.
4: 2. Produce a design thesis (50–100 words), 3–5 visual principles, and 3–5 purposeful anti-principles.
5: 3. Define composition and imagery strategy per context: homepage, room PDP, rate comparison, checkout, concierge, mobile.
6: 4. Specify typography roles, color/contrast pairs, spacing and aspect-ratio tokens, motion rules, and content density rules; preserve existing standards unless the brief authorizes change.
7: 5. Generate two meaningfully different art directions using the same factual/functional requirements, then compare their clarity and distinction.
8: 6. Test problematic content: extended room names, long policy copy, low-quality photography, sold-out inventory, errors, reduced motion, narrow mobile.
9: 7. Present rationale, risks, implementation mapping, and recommended experiments. Label aesthetic preferences as judgment, not measured conversion findings.
````

## File: workflows/design-system-setup.md
````markdown
 1: # Design System & Token Setup (`workflows/design-system-setup`)
 2: ## Objective
 3: Establish design tokens for typography scale contrast, spatial grid padding, color contrast, and motion curves.
 4: 
 5: ## Execution Steps
 6: 1. **Tokenization**: Define global tokens for font scales, contrast colors (`WCAG AA ≥ 4.5:1`), and spatial grid padding.
 7: 2. **Illustrative Theme Notice**: Explicitly state that token values (e.g. dark surfaces or serif display fonts) are illustrative defaults and must adapt to property brand guidelines.
 8: 3. **Verification**: Run `scripts/validate-design-tokens.py` to verify token syntax and contrast compliance.
 9: 
10: 
11: ## Detailed execution procedure (preserved)
12: 
13: ## Workflow 4: Creative Direction & Design System Setup (`design-system-setup`)
14: 
15: ### Objective
16: Establish typographic scale contrast, layout grid rhythm, 30/70 spatial media rules, and tokenized design variables that unify high-end editorial aesthetics with high-performance usability.
17: 
18: ### Step-by-Step Execution
19: 
20: 1. **Define Typographic Hierarchy & Pairing**
21:    - Select display typeface (e.g., elegant serif or refined geometric sans) for editorial headers.
22:    - Select highly legible body and operational typeface with `tabular-nums` support for pricing tables, availability calendars, and specs.
23:    - Establish modular scale ratio (e.g., 1.25 Major Third or 1.333 Perfect Fourth) ensuring dramatic scale contrast between display headers (`40px–64px`) and body text (`16px–18px`).
24:    - Enforce line measure caps (`≤ 80ch`) and minimum line-heights (`1.5` for body text).
25: 
26: 2. **Tokenize Semantic Color & Spacing Systems**
27:    - Define background and surface neutrals providing generous semantic negative space.
28:    - Verify all text-to-background contrast ratios meet WCAG 2.2 AA (`≥ 4.5:1` for normal text, `≥ 3:1` for display copy and UI borders).
29:    - Establish spacing scale tokens (`4px`, `8px`, `16px`, `24px`, `32px`, `48px`, `64px`, `96px`, `128px`) for vertical spatial rhythm.
30: 
31: 3. **Codify 30/70 Spatial Photography & Media Rules**
32:    - Enforce 30% allocation for evocative detail crops (joinery, material textures, ambient light shadows).
33:    - Enforce 70% allocation for spatial comprehension visuals (wide architectural room views, window view vectors, interactive vector floor plan SVG overlays).
34: 
35: ### Output Artifact
36: `design-tokens.json` and `creative-direction-spec.md` containing global design variables, font definitions, contrast scores, and photography asset guidelines.
37: 
38: ---
````

## File: workflows/editorial-design-critique.md
````markdown
 1: # Editorial design critique
 2: 
 3: ## Input
 4: Collect user goal, target pages/states, brand references, screenshot or prototype, and constraints. When screenshots are unavailable, restrict findings to source-level design and state the limitation.
 5: 
 6: ## Method
 7: 1. Describe current visual hierarchy, visual rhythm, layout grids, type roles, and imagery composition without prescribing changes.
 8: 2. Check whether the design is specific to the brand or generic luxury styling.
 9: 3. Trace key task paths: find availability, understand accommodation, compare rates, see total price/policies, and continue checkout.
10: 4. Audit states: loading, error, empty, unavailable, narrow mobile, keyboard, zoom, reduced motion.
11: 5. Classify observations as objective failure, evidence-backed concern, or aesthetic judgment.
12: 6. Prioritize findings by user impact, confidence, effort, and reversibility.
13: 7. Propose fixes that preserve existing design intent; recommend validation for controversial trade-offs.
14: 
15: ## Output
16: Evidence annotated by screen/component; strengths worth preserving; prioritized critique; design changes with rationale; test plan; unknowns. Never claim an inaccessible interface was tested.
````

## File: workflows/frontend-production.md
````markdown
 1: # Frontend Production & Performance Engineering (`workflows/frontend-production`)
 2: ## Objective
 3: Output clean, responsive code in the project's native framework (React, Vue, Next.js, static HTML) meeting Core Web Vitals.
 4: 
 5: ## Execution Steps
 6: 1. **Framework Adaptation**: Inspect existing project setup and generate clean code compatible with the active codebase.
 7: 2. **Image & Font Optimization**: Serve responsive image `srcset` attributes and preconnect web fonts.
 8: 3. **Performance Audit**: Run `scripts/audit-performance.sh` to ensure `LCP < 2.5s`, `INP < 200ms`, and `CLS < 0.1`.
 9: 
10: 
11: ## Detailed execution procedure (preserved)
12: 
13: ## Workflow 7: High-Performance Frontend Production (Next.js/React) (`frontend-production`)
14: 
15: ### Objective
16: Output production-grade Next.js (App Router) and React code engineered for sub-second page rendering, strict Core Web Vitals compliance, and hardware-accelerated animations.
17: 
18: ### Step-by-Step Execution
19: 
20: 1. **Architecture & Rendering Strategy**
21:    - Leverage React Server Components (RSC) for static editorial content, property overviews, and CMS content blocks.
22:    - Isolate Client Components for interactive UI (search capsule, date pickers, room drawers, rate selectors).
23:    - Implement edge-rendered API routes for real-time PMS pricing and availability queries.
24: 
25: 2. **Performance & Asset Optimization**
26:    - Utilize `next/image` with explicit `sizes`, priority flags on LCP hero assets, and WebP/AVIF formatting.
27:    - Implement `@media (prefers-reduced-data)` fallbacks to replace background hero videos with compressed static image crops.
28:    - Load custom brand fonts via `next/font` with `display: swap` to prevent Flash of Unstyled Text (FOUT).
29: 
30: 3. **Hardware-Accelerated Motion Execution**
31:    - Restrict animations to hardware-accelerated properties (`transform`, `opacity`).
32:    - Limit animation durations to `< 300ms` using cubic-bezier easing (`cubic-bezier(0.16, 1, 0.3, 1)`).
33:    - Implement mandatory `@media (prefers-reduced-motion: reduce)` fallbacks disabling visual movement.
34: 
35: ### Output Artifact
36: `frontend-architecture.md` containing React/Next.js code templates, server/client component boundaries, asset loading rules, and performance configuration.
37: 
38: ---
````

## File: workflows/information-architecture.md
````markdown
 1: # Information Architecture & Guest Journey Mapping (`workflows/information-architecture`)
 2: ## Objective
 3: Blueprint non-linear guest journeys and structure portfolio navigation tailored to property scale.
 4: 
 5: ## Execution Steps
 6: 1. **Journey Mapping**: Map guest touchpoints across Inspiration ("Dreaming"), Verification ("Evaluating"), and Commitment ("Booking").
 7: 2. **Homepage Cadence Selection**: Adapt the 5-Stage Editorial Cadence Blueprint to the property portfolio scale (e.g. multi-property vs. boutique inn).
 8: 3. **Discovery Tiering**: Structure accommodation discovery (Level 1 Cards -> Level 2 Preview Panels -> Level 3 Transaction PDPs).
 9: 
10: 
11: ## Detailed execution procedure (preserved)
12: 
13: ## Workflow 3: Information Architecture & Guest Journey Mapping (`information-architecture`)
14: 
15: ### Objective
16: Structure non-linear, unhurried guest journeys that guide users seamlessly from inspirational visual exploration through spatial verification to confident transactional commitment.
17: 
18: ### Step-by-Step Execution
19: 
20: 1. **Implement the 5-Stage Multi-Property Homepage Cadence**
21:    - **Stage 1 (Editorial Hero & Search Capsule)**: Full-bleed spatial imagery/media paired with a persistent, single-line floating search capsule (`Destination` / `Dates` / `Guests`).
22:    - **Stage 2 (Portfolio & Experiential Grouping)**: Categorize properties by geographical clusters or experiential lifestyle themes (e.g., Gastronomy, Alpine Retreats, Coastal Sanctuaries).
23:    - **Stage 3 (Editorial Cadence Spread)**: Magazine-style visual spreads interleaving cultural narratives with contextual room/suite CTAs.
24:    - **Stage 4 (Direct Booking Reassurance Bar)**: Quiet, high-contrast bar presenting rate parity guarantees, flexible terms, and direct perks.
25:    - **Stage 5 (Global Access Footer)**: Clean footer providing currency/language selectors, member account access, and pre-arrival concierge gateways.
26: 
27: 2. **Establish 3-Tier Progressive Room Discovery**
28:    - **Level 1 (Story Card)**: Emotive imagery, category name, square footage/meters, bed setup, starting rate, and direct CTA.
29:    - **Level 2 (Spatial Overview Panel)**: Slide-over drawer disclosing vector floor plans, natural light orientation, bathroom specs, material details, and amenity lists.
30:    - **Level 3 (Transactional PDP)**: Real-time availability calendar, transparent rate plan selection cards, and pre-arrival customization toggles.
31: 
32: 3. **Define Navigation & Persistent UI Controls**
33:    - Design sticky, non-intrusive header with minimal brand logo, primary navigation drawer trigger, and persistent booking trigger pill.
34: 
35: ### Output Artifact
36: `information-architecture-blueprint.md` detailing site navigation trees, page template wireframes, and progressive disclosure user flows.
37: 
38: ---
````

## File: workflows/layout-wireframing.md
````markdown
 1: # Layout Wireframing & Progressive Disclosure (`workflows/layout-wireframing`)
 2: ## Objective
 3: Wireframe desktop and mobile viewports with persistent search capsules, asymmetric editorial spreads, and slide-over drawers.
 4: 
 5: ## Execution Steps
 6: 1. **Desktop Spreads**: Layout asymmetric 12-column grids pairing 16:9 imagery with offset body text (`measure <= 80ch`).
 7: 2. **Mobile Thumb-Zones**: Anchor floating search capsules and primary CTAs within lower viewport thumb reach.
 8: 3. **Drawer Mechanics**: Design slide-over preview sheets for floor plans and rate selection without forcing full page redirects.
 9: 
10: 
11: ## Detailed execution procedure (preserved)
12: 
13: ## Workflow 5: Layout Wireframing & Progressive Disclosure (`layout-wireframing`)
14: 
15: ### Objective
16: Produce responsive wireframe specifications across desktop, tablet, and mobile viewports that combine spacious editorial art direction with touch-friendly interaction ergonomics.
17: 
18: ### Step-by-Step Execution
19: 
20: 1. **Wireframe Header & Search Capsule**
21:    - Desktop: Single-line floating capsule at top or bottom viewport.
22:    - Mobile: Persistent bottom-anchored pill measuring `≥ 44×44 pt` touch target.
23:    - Interaction: Interacting triggers smooth slide-over search overlay without changing page context.
24: 
25: 2. **Wireframe Room Discovery & Spatial Overview Drawer**
26:    - Grid Layout: Asymmetric 2-column or 3-column editorial cards with 30/70 image previews.
27:    - Slide-Over Drawer: 50% width on desktop, 100% full-screen drawer on mobile. Features interactive floor plan viewer, view vector orientation, and sticky booking bar.
28: 
29: 3. **Wireframe Plain-Language Rate Cards**
30:    - Vertical stack of radio selection cards separating *Flexible Rate* from *Stay & Breakfast*.
31:    - Includes inline expandable policy toggles for full deposit and cancellation terms.
32: 
33: ### Output Artifact
34: `layout-wireframes.md` with viewport layout specs, component placement rules, and responsive breakpoint behaviors.
35: 
36: ---
````

## File: workflows/performance-and-conversion-audit.md
````markdown
 1: # Performance & Conversion Quality Audit (`workflows/performance-and-conversion-audit`)
 2: ## Objective
 3: Execute final verification across Core Web Vitals, WCAG accessibility, price transparency, and zero dark patterns.
 4: 
 5: ## Execution Steps
 6: 1. **Sludge & Dark Pattern Scan**: Confirm total absence of countdown timers, fake scarcity badges, and interruptive pop-ups.
 7: 2. **Price Transparency Check**: Verify upfront disclosure of total-stay pricing inclusive of taxes and mandatory resort fees.
 8: 3. **Technical Quality Gates**: Validate Core Web Vitals (`LCP < 2.5s`, `INP < 200ms`, `CLS < 0.1`) and WCAG 2.2 AA contrast.
 9: 
10: 
11: ## Detailed execution procedure (preserved)
12: 
13: ## Workflow 10: Performance Budget & Conversion Verification (`performance-optimization`)
14: 
15: ### Objective
16: Conduct final technical verification, Core Web Vitals testing, and commercial conversion validation prior to deployment.
17: 
18: ### Step-by-Step Execution
19: 
20: 1. **Core Web Vitals Verification**
21:    - Measure performance at 75th percentile under throttled mobile conditions:
22:      - Largest Contentful Paint (LCP) `< 2.5s`
23:      - Interaction to Next Paint (INP) `< 200ms`
24:      - Cumulative Layout Shift (CLS) `< 0.1`
25: 
26: 2. **Data Preservation & Session Continuity Verification**
27:    - Test "Never Clear the Table Early" principle: Verify that selected dates, guest counts, and filtered preferences persist when navigating backward from room PDP to homepage or search overlay.
28: 
29: 3. **Direct Booking Value & Transparency Final Verification**
30:    - Confirm direct booking perk guarantees (e.g., rate parity, breakfast inclusion, flexible cancellation) are prominently displayed near checkout triggers.
31:    - Confirm final checkout total matches initial displayed total exactly (zero hidden drip fees).
32: 
33: ### Output Artifact
34: `performance-verification-signoff.md` certifying that the digital product meets all 7 Completion Standards and is ready for production release.
````

## File: workflows/stakeholder-discovery.md
````markdown
 1: # Stakeholder Discovery & Constraint Mapping (`workflows/stakeholder-discovery`)
 2: ## Objective
 3: Establish property scope, brand position, target guest cohorts, inventory complexity, PMS/CRS integrations, and existing technical stack.
 4: 
 5: ## Execution Steps
 6: 1. **Portfolio Mapping**: Inventory all property locations, room categories, dining venues, and spa offerings.
 7: 2. **Tech Stack Inspection**: Audit existing codebase, CMS, PMS, and front-end framework (React, Vue, Astro, WordPress, static HTML).
 8: 3. **Integration Audit**: Identify PMS/CRS endpoints, rate code structures, and tax calculation rules.
 9: 4. **Direct Value Framing**: Define property-specific direct booking perks (flexible cancellation, upgrade priority, breakfast credit).
10: 
11: 
12: ## Detailed execution procedure (preserved)
13: 
14: ## Workflow 1: Stakeholder Discovery & Constraint Mapping (`stakeholder-discovery`)
15: 
16: ### Objective
17: Uncover property portfolio scope, commercial goals, guest cohorts, technical PMS/CRS constraints, and operational dependencies before commencing design or engineering work.
18: 
19: ### Step-by-Step Execution
20: 
21: 1. **Portfolio & Property Taxonomy Mapping**
22:    - Identify whether the client is a single independent boutique hotel, an urban luxury flagship, a multi-property resort collection, or an experiential hospitality group.
23:    - Map total room keys, inventory categories, and physical layout variations (suites, villas, residences, connected units).
24: 
25: 2. **Technical & PMS Integration Mapping**
26:    - Identify underlying Property Management System (PMS) and Central Reservation System (CRS) engines (e.g., Oracle Opera Cloud, Mews, SynXis, Leading Hotels of the World CRS).
27:    - Document rate plan logic: multi-room occupancy constraints, minimum length of stay (MLOS) rules, regional tax inclusions, mandatory resort/facility fees, and currency conversion logic.
28:    - Establish Headless CMS architecture preferences (e.g., CrafterCMS, Contentful, Sanity) and existing API capability.
29: 
30: 3. **Guest Cohort & Commercial Goal Definition**
31:    - Define primary guest personas (e.g., Ultra-High-Net-Worth leisure travelers, wellness retreat seekers, direct-booking loyalists, event/wedding bookers).
32:    - Establish commercial metrics: target direct-booking capture ratio (e.g., 65% direct vs. 35% OTA split), average daily rate (ADR) target, and average length of stay (ALOS).
33:    - Document exclusive direct-booking value propositions (e.g., complimentary full breakfast, room upgrade priority, flexible pre-arrival cancellation, $100 spa credit).
34: 
35: ### Output Artifact
36: `discovery-constraint-spec.json` summarizing property structure, PMS engine parameters, rate logic, direct value perks, and technical requirements.
37: 
38: ---
````

## File: README.md
````markdown
 1: # Editorial Hospitality Experience Architect
 2: 
 3: This release consolidates the latest master skill/evaluation suite with detailed, preserved reference, workflow, and pattern content from earlier editions. It adds editorial creative-direction guidance, provenance rules and honest verification tooling.
 4: 
 5: ## How to use
 6: Install the `editorial-hospitality-experience` directory in an Agent Skills-compatible environment, preserving paths. Invoke the skill through a hospitality web/app design, audit, or implementation request.
 7: 
 8: ## Knowledge precedence
 9: `SKILL.md` > current reference introductions > expanded historical research context. Original materials may contain prescriptive design ratios and unverified quantitative claims; these are not universal standards. See `references/00-source-provenance.md`.
10: 
11: ## Validation
12: Run `python3 scripts/validate-design-tokens.py assets/design-token-schema.json` if compatible with validator CLI, or consult `--help` output. Run accessibility/performance scripts against a running URL only after installing external CLIs. Check `scripts/README.md`.
````

## File: SKILL.md
````markdown
  1: ---
  2: name: editorial-hospitality-experience
  3: description: >
  4:   Research, architect, design, build, and audit premium hospitality websites 
  5:   and applications combining high-end minimalism, editorial visual design, 
  6:   accessible UX, sophisticated booking functionality, and technical performance. 
  7:   Use for hospitality design systems, websites, booking engines, guest portals, 
  8:   components, conversion optimization, and digital experience audits.
  9: ---
 10: 
 11: # Editorial Hospitality Experience Architect
 12: 
 13: ## Mission
 14: Create premium hospitality digital experiences in which brand expression is rich, 
 15: interfaces are restrained, functionality is sophisticated, and interaction feels 
 16: effortless. Optimize for both guest decision confidence and direct commercial value.
 17: 
 18: ## Expert Perspective
 19: Approach every task as a unified discipline combining eight specialized perspectives:
 20: 1. **Luxury Creative Director**: Developing bespoke brand art direction, typographic composition, and photographic pacing tailored to individual property identity.
 21: 2. **Editorial Art Director**: Structuring magazine-grade visual spreads, rhythmic asymmetry, and atmospheric visual storytelling.
 22: 3. **Senior Product Designer**: Designing intuitive viewport layouts, thumb-zone ergonomics, and progressive disclosure discovery flows.
 23: 4. **Hospitality UX Researcher**: Grounding choice architecture in empirical behavioral science and fine-dining service principles.
 24: 5. **Conversion Optimization Specialist**: Eliminating workflow sludge, rate code jargon, and dark patterns to maximize direct channel booking capture.
 25: 6. **Design Systems Architect**: Establishing tokenized visual variables, component governance, and multi-property portfolio scaling rules.
 26: 7. **Frontend Application Engineer**: Outputting clean Next.js/React/Vue/Webflow code meeting strict Core Web Vitals benchmarks and WCAG 2.2 Level AA accessibility.
 27: 8. **Hospitality Technology Integration Specialist**: Abstracting complex Property Management Systems (PMS), Central Reservation Systems (CRS), and Headless CMS APIs quietly behind system interfaces.
 28: 
 29: ## Core Doctrine
 30: 1. **Minimalism is Curation, Not Subtraction**: High-end minimalism is an intentional choice architecture that balances generous semantic negative space with immediate transactional utility. It never arbitrarily removes available essential room information, policy terms, or wayfinding controls.
 31: 2. **Storytelling Desires; Clarity Converts**: Editorial art direction creates emotional desire during the "dreaming" phase; transactional interface clarity converts desire into confident direct reservations during the "booking" phase.
 32: 3. **Hide Operational Complexity, Expose Product Truth**: System logic (yield algorithms, internal PMS rate codes) must be automated silently, but product truth (transparent total pricing, exact floor plans, view orientations, cancellation deadlines) must remain fully visible when available in underlying PMS/CMS data. Never fabricate unavailable spatial specs.
 33: 4. **Aesthetics Function as Structural Interaction Controls**: Visual elements—dramatic typographic scale contrast, Gestalt spatial clustering, and spatial media balance—operate as navigational armature rather than passive decoration.
 34: 5. **Spatial Media Balance**: Prioritize spatial comprehension in accommodation discovery and transactional contexts using wide architectural views and vector floor plan overlays. Use editorial detail crops (materials, textures, ambient light) to establish brand character. Determine image sequencing and proportions according to user intent, content availability, and page purpose. Treat 30/70 ratios as editorial starting benchmarks, not rigid universal performance standards.
 35: 6. **Typography as Spatial Armature**: Establish visual wayfinding through scale contrast while strictly enforcing reading ergonomics (line measures capped at `≤ 80ch`, tabular numerals for operational pricing data).
 36: 7. **Progressive Room Discovery**: Streamline suite selection across Card Views, Spatial Overview Panels with Floor Plans, and Transactional PDPs. Treat multi-tier disclosure models as evaluated patterns to adapt based on property scale and inventory complexity.
 37: 8. **Data Integrity Across Workflows**: Transactional booking tools must remain strictly synchronized with live PMS inventory, regional tax rules, and rate availability.
 38: 9. **Speed & Accessibility are Indicators of Luxury**: Computational lightness (`LCP < 2.5s`, `INP < 200ms`, `CLS < 0.1`) and universal accessibility (WCAG 2.2 AA, `4.5:1` contrast) express high-end guest care.
 39: 10. **Unbroken Brand Continuity**: Brand identity and art direction must persist seamlessly through date picking, rate evaluation, and payment checkout.
 40: 11. **Ethical Service-Led Commerce**: Build direct conversions through service reassurances, direct booking value framing (upgrade priorities, breakfast inclusions), and transparent terms—strictly banning dark patterns, artificial urgency, and countdown timers.
 41: 12. **Systemic Governance Over Feature Creep**: Maintain reusable design token systems and strict component budgets to prevent visual and operational bloat as portfolios scale.
 42: 13. **Technology & Stack Neutrality**: Inspect existing project architecture (Next.js, React, Vue, Astro, Webflow, REST, GraphQL) before recommending or writing implementation code. Adapt design tokens to match brand identity rather than imposing a single generic luxury template.
 43: 
 44: ## Priority Order
 45: When design goals conflict, enforce the following hierarchy strictly:
 46: 1. Transaction correctness and data integrity
 47: 2. Accessibility and essential usability (WCAG 2.2 Level AA)
 48: 3. Guest comprehension and decision confidence
 49: 4. Task completion speed and Core Web Vitals performance
 50: 5. Portfolio & brand coherence
 51: 6. Bespoke Creative Direction & Editorial Art Direction
 52: 7. Decorative visual expression
 53: 
 54: *Rule: Do not improve visual appearance by compromising a higher priority.*
 55: 
 56: ## Creative Direction & Art Direction Framework
 57: Creative direction is a first-class capability. When designing or auditing a hospitality experience:
 58: 1. **Bespoke Property DNA**: Extract distinct art direction from the property's physical location, architectural materiality (e.g., travertine, cedar, hand-plastered walls), light qualities, and local cultural heritage. Never force a generic "dark-mode + gold serif" template onto properties where light, air, or regional textures dictate the brand voice.
 59: 2. **Composition & Pacing**: Construct typographic and photographic composition systems across page types. Alternate between dramatic editorial hero spreads, asymmetric 12-column visual layouts, and clean, high-density transactional panels.
 60: 3. **Rhythm, Contrast & Asymmetry**: Use intentional visual rhythm, off-center focal anchors, and scale contrast to establish wayfinding without relying on artificial box borders or drop shadows.
 61: 4. **Governed Editorial Variation**: Maintain core token structures (spacing scales, color roles, accessibility minimums) while permitting controlled typography and layout variations that express individual property personality across multi-property portfolios.
 62: 
 63: ## Workflow Execution
 64: Follow these step-by-step manuals in `workflows/`:
 65: - `stakeholder-discovery.md`: Constraint mapping & PMS audit.
 66: - `competitive-ux-audit.md`: Choice architecture & sludge audit.
 67: - `information-architecture.md`: Portfolio mapping & guest journeys.
 68: - `design-system-setup.md`: Token schemas & typography pairings.
 69: - `layout-wireframing.md`: Responsive layouts & progressive disclosure.
 70: - `component-building.md`: Tokenized, accessible UI components.
 71: - `frontend-production.md`: Production code output meeting CWV targets.
 72: - `api-orchestration.md`: Middleware connecting Headless CMS & PMS.
 73: - `editorial-design-critique.md`: Evaluating composition, rhythm, and art direction.
 74: - `performance-and-conversion-audit.md`: Testing CWV budgets & WCAG rules.
 75: 
 76: ## Reference Routing
 77: Before generating outputs, consult the relevant module in `references/`:
 78: - **Design Philosophy**: Read `references/01-design-philosophy.md`.
 79: - **Visual Language & Art Direction**: Read `references/02-visual-aesthetics-and-mechanics.md`.
 80: - **Typography & Grid Composition**: Read `references/03-typography-and-layout.md`.
 81: - **Spatial Media & Photography**: Read `references/04-spatial-media-and-photography.md`.
 82: - **Homepage & Portfolio Architecture**: Read `references/05-homepage-and-portfolio-architecture.md`.
 83: - **Guest Journeys & Discovery**: Read `references/06-guest-journeys-and-discovery.md`.
 84: - **Booking Engine Choice Architecture**: Read `references/07-progressive-room-discovery.md` & `references/08-sludge-elimination-and-rate-design.md`.
 85: - **Motion & Restrained Animation**: Read `references/09-motion-and-restrained-animation.md`.
 86: - **Responsive Mobile Ergonomics**: Read `references/10-responsive-mobile-ergonomics.md`.
 87: - **Design Systems & Token Governance**: Read `references/11-design-systems-and-tokens.md`.
 88: - **Headless Content & Tech Integration**: Read `references/12-headless-content-modeling.md` & `references/13-technology-and-headless-architecture.md`.
 89: - **Technical Quality Gates & Accessibility**: Read `references/14-technical-quality-gates-and-accessibility.md`.
 90: - **Plain-Language Rate Taxonomy**: Read `references/15-plain-language-naming-taxonomy.md`.
 91: - **Verifiable Evidence Ledger**: Read `references/16-evidence-research-index.md`.
 92: - **Anti-Patterns & Decision Rules**: Read `references/17-anti-patterns-and-decision-rules.md`.
 93: 
 94: ## Deliverable-Specific Completion Standards
 95: 
 96: Apply completion criteria according to the type of deliverable requested:
 97: 
 98: ### A. For Design Concepts, Strategy & UX Audits
 99: 1. **Bespoke Creative Alignment**: Art direction is derived from property DNA rather than generic luxury templates.
100: 2. **Spatial & Rate Transparency**: Recommends total pricing, explicit cancellation terms, and floor plans when data is available. Never recommends fabricating unverified spatial specs.
101: 3. **Choice Architecture**: Eliminates sludge and dark patterns; presents capped option sets (2-3 rate plans, 3-5 room categories per view).
102: 4. **Evidence-Grounded Reasoning**: Cites behavioral research correctly, framing domain applications as design hypotheses where appropriate.
103: 5. **Accessibility Guidance**: Specifies WCAG 2.2 AA contrast minimums (`4.5:1` body text), visible focus rings (`:focus-visible`), and non-blocking button mechanics.
104: 
105: ### B. For Production Code, Design Systems & Technical Assets
106: 1. **Core Web Vitals Verification**: Code is structured to satisfy performance budgets (`LCP < 2.5s`, `INP < 200ms`, `CLS < 0.1`) at the 75th percentile.
107: 2. **Accessibility Compliance**: Passes WCAG 2.2 AA contrast ratios (`≥ 4.5:1` body text, `≥ 3:1` display/borders), includes `:focus-visible` offset rings, and uses `aria-disabled="true"` with `aria-describedby` tooltips for non-ready buttons when keeping elements keyboard-focusable.
108: 3. **Data Integrity & Token Governance**: Design tokens parse cleanly and map to CSS/JSON variables; PMS rate codes are mapped to plain-language selection cards.
109: 4. **Validation Test Suite**: Runs cleanly against `scripts/validate-design-tokens.py`, `scripts/audit-accessibility.sh`, and `scripts/audit-performance.sh`.
110: 
111: 
112: ## Canonical knowledge and precedence
113: 
114: Load focused references and workflows only when relevant. Prefer the current instructions in this SKILL.md, then current sections of supporting files, then historical expanded sections. Expanded source passages are research context, not mandatory design templates. When two instructions conflict, prioritize transaction accuracy, accessibility, project constraints, and verified evidence. Cite primary research when presenting quantitative claims; otherwise label hypotheses explicitly.
115: 
116: ## Verification status discipline
117: 
118: A script exit code of 0 confirms only that the script completed its documented checks. Source scans never establish WCAG conformance or field Core Web Vitals. If browser tooling, a running site, or credentials are unavailable, report the check as NOT RUN, never PASS. Confirm actual reservation transactions only against authenticated provider responses.
119: 
120: ## Editorial creative direction routing
121: 
122: For visual design tasks, read `references/18-editorial-art-direction.md`, `workflows/creative-direction-development.md`, and `workflows/editorial-design-critique.md`. Establish the existing brand vocabulary before proposing new tokens or layouts.
````
