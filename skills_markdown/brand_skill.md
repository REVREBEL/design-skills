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
agents/
  openai.yaml
assets/
  icon.svg
guides/
  brand-analyzer/
    assets/
      brand_analysis_report_template.md
      brand_guidelines_template.md
      quick_brand_audit_template.md
    references/
      brand_analysis_framework.md
      brand_archetypes.md
    GUIDE.md
    index.js
    package.json
  brand-consistency-checker/
    GUIDE.md
  brand-guidelines/
    references/
      original-catalogue.md
    GUIDE.md
  brand-perception-psychologist/
    GUIDE.md
  brand-setup/
    GUIDE.md
  brandkit/
    GUIDE.md
    LICENSE
references/
  anthropic-brand-guidelines.md
  anthropic-LICENSE.txt
  source-inventory.md
  ui-source-inventory.md
README.md
SKILL.md
````

# Files

## File: agents/openai.yaml
````yaml
1: interface:
2:   display_name: Brand
3:   short_description: Brand onboarding, positioning, perception, identity, guidelines, visual concepts and consistency audits.
4:   icon_small: assets/icon.svg
5:   icon_large: assets/icon.svg
6: policy:
7:   allow_implicit_invocation: true
````

## File: assets/icon.svg
````xml
 1: <?xml version="1.0" encoding="UTF-8"?>
 2: <svg id="Layer_1" xmlns="http://www.w3.org/2000/svg" version="1.1" viewBox="0 0 375 375">
 3:   <!-- Generator: Adobe Illustrator 30.8.2, SVG Export Plug-In . SVG Version: 2.1.4 Build 7)  -->
 4:   <defs>
 5:     <style>
 6:       .st0 {
 7:         fill: #b2d3de;
 8:       }
 9: 
10:       .st1 {
11:         fill: #163666;
12:       }
13:     </style>
14:   </defs>
15:   <rect class="st1" width="375" height="375" rx="75" ry="75"/>
16:   <path class="st0" d="M223.7,79.5c-30.7,2.9-55.7,19-75.4,48.4l-3.8,5.6-24.4.2c-33.8.3-30.8-1.6-47,30.7-12,23.9-13,26.6-10.9,30.9,2.6,5.5,3.1,5.6,28.8,5.6s22.8.2,22.8.5-2.1,2.7-4.8,5.4c-7,7.2-8.9,13.7-5.6,19.5,2.2,4.1,23.2,25.5,26.7,27.1,6.9,3.3,12.4,1.7,19.5-5.8,2.6-2.8,5.1-5.1,5.4-5.1s.4,10.1.1,22.5c-.5,25.2-.4,25.9,4.7,29.3,4.5,3,5.7,2.6,29.9-9.7,33.6-17.1,31.8-14.4,32.3-49.1l.4-24.2,6-4.3c24.8-17.8,38.1-36.1,44.2-61.3,2-8.6,3.7-33.1,2.9-43.2-1.2-14.3-2.6-18.7-6.2-20.1-6.1-2.3-33.2-4.1-45.5-2.9ZM226.7,117.1c6.8,1.1,11.8,8.6,11.3,17.1-.5,10.8-8.9,17.6-19,15.4-14.8-3.1-18-24.2-4.8-31.2,2.5-1.3,6.8-2.3,8.5-2,.6.1,2.3.4,3.9.7Z"/>
17: </svg>
````

## File: guides/brand-analyzer/assets/brand_analysis_report_template.md
````markdown
  1: # Brand Analysis Report: {{BRAND_NAME}}
  2: 
  3: **Analysis Date**: {{DATE}}
  4: **Analyst**: Brand Analyzer Skill
  5: 
  6: ---
  7: 
  8: ## Executive Summary
  9: 
 10: {{EXECUTIVE_SUMMARY_PARAGRAPH}}
 11: 
 12: **Key Findings**:
 13: - {{KEY_FINDING_1}}
 14: - {{KEY_FINDING_2}}
 15: - {{KEY_FINDING_3}}
 16: 
 17: ---
 18: 
 19: ## 1. Brand Overview
 20: 
 21: ### Current Brand State
 22: {{CURRENT_BRAND_DESCRIPTION}}
 23: 
 24: ### Industry Context
 25: **Industry**: {{INDUSTRY}}
 26: **Market Segment**: {{MARKET_SEGMENT}}
 27: **Competitive Landscape**: {{COMPETITIVE_LANDSCAPE_SUMMARY}}
 28: 
 29: ---
 30: 
 31: ## 2. Brand Identity Analysis
 32: 
 33: ### Mission and Vision
 34: **Mission**: {{MISSION_STATEMENT}}
 35: **Vision**: {{VISION_STATEMENT}}
 36: 
 37: **Assessment**: {{MISSION_VISION_ASSESSMENT}}
 38: 
 39: ### Core Values
 40: {{CORE_VALUES_LIST_WITH_ANALYSIS}}
 41: 
 42: **Alignment Score**: {{VALUES_ALIGNMENT_SCORE}}/10
 43: **Notes**: {{VALUES_NOTES}}
 44: 
 45: ### Brand Personality
 46: **Identified Traits**: {{PERSONALITY_TRAITS}}
 47: **Archetype**: {{BRAND_ARCHETYPE}}
 48: 
 49: **Analysis**: {{PERSONALITY_ANALYSIS}}
 50: 
 51: ---
 52: 
 53: ## 3. Visual Identity Analysis
 54: 
 55: ### Logo Assessment
 56: {{LOGO_ANALYSIS}}
 57: 
 58: **Strengths**:
 59: - {{LOGO_STRENGTH_1}}
 60: - {{LOGO_STRENGTH_2}}
 61: 
 62: **Opportunities**:
 63: - {{LOGO_OPPORTUNITY_1}}
 64: - {{LOGO_OPPORTUNITY_2}}
 65: 
 66: ### Color Palette
 67: **Current Colors**: {{CURRENT_COLORS}}
 68: 
 69: **Analysis**: {{COLOR_ANALYSIS}}
 70: 
 71: **Recommendations**:
 72: - {{COLOR_RECOMMENDATION_1}}
 73: - {{COLOR_RECOMMENDATION_2}}
 74: 
 75: ### Typography
 76: **Current Fonts**: {{CURRENT_FONTS}}
 77: 
 78: **Analysis**: {{TYPOGRAPHY_ANALYSIS}}
 79: 
 80: **Recommendations**:
 81: - {{TYPOGRAPHY_RECOMMENDATION_1}}
 82: - {{TYPOGRAPHY_RECOMMENDATION_2}}
 83: 
 84: ### Imagery Style
 85: **Current Approach**: {{CURRENT_IMAGERY_STYLE}}
 86: 
 87: **Analysis**: {{IMAGERY_ANALYSIS}}
 88: 
 89: **Consistency Score**: {{IMAGERY_CONSISTENCY_SCORE}}/10
 90: 
 91: ---
 92: 
 93: ## 4. Voice and Messaging Analysis
 94: 
 95: ### Current Voice Characteristics
 96: {{VOICE_CHARACTERISTICS_LIST}}
 97: 
 98: **Consistency**: {{VOICE_CONSISTENCY_ASSESSMENT}}
 99: 
100: ### Messaging Assessment
101: **Value Proposition Clarity**: {{VP_CLARITY_SCORE}}/10
102: **Key Messages**: {{KEY_MESSAGES_ASSESSMENT}}
103: 
104: **Analysis**: {{MESSAGING_ANALYSIS}}
105: 
106: ### Language Patterns
107: **Observed Patterns**: {{LANGUAGE_PATTERNS}}
108: **Effectiveness**: {{LANGUAGE_EFFECTIVENESS}}
109: 
110: ---
111: 
112: ## 5. Target Audience Analysis
113: 
114: ### Primary Audience
115: **Demographics**: {{DEMOGRAPHICS}}
116: **Psychographics**: {{PSYCHOGRAPHICS}}
117: **Pain Points**: {{PAIN_POINTS}}
118: 
119: ### Audience Alignment
120: **Brand-Audience Fit**: {{AUDIENCE_FIT_SCORE}}/10
121: 
122: **Analysis**: {{AUDIENCE_ALIGNMENT_ANALYSIS}}
123: 
124: ---
125: 
126: ## 6. Competitive Positioning
127: 
128: ### Key Competitors
129: 1. {{COMPETITOR_1}}: {{COMPETITOR_1_POSITIONING}}
130: 2. {{COMPETITOR_2}}: {{COMPETITOR_2_POSITIONING}}
131: 3. {{COMPETITOR_3}}: {{COMPETITOR_3_POSITIONING}}
132: 
133: ### Differentiation Analysis
134: **Unique Strengths**: {{UNIQUE_STRENGTHS}}
135: **Positioning Gap**: {{POSITIONING_GAP}}
136: 
137: **Competitive Advantage**: {{COMPETITIVE_ADVANTAGE}}
138: 
139: ---
140: 
141: ## 7. Brand Touchpoint Audit
142: 
143: ### Digital Presence
144: | Touchpoint | Consistency | Quality | Notes |
145: |------------|-------------|---------|-------|
146: | Website | {{WEBSITE_CONSISTENCY}} | {{WEBSITE_QUALITY}} | {{WEBSITE_NOTES}} |
147: | Social Media | {{SOCIAL_CONSISTENCY}} | {{SOCIAL_QUALITY}} | {{SOCIAL_NOTES}} |
148: | Email | {{EMAIL_CONSISTENCY}} | {{EMAIL_QUALITY}} | {{EMAIL_NOTES}} |
149: 
150: ### Physical Presence
151: | Touchpoint | Consistency | Quality | Notes |
152: |------------|-------------|---------|-------|
153: | Packaging | {{PACKAGING_CONSISTENCY}} | {{PACKAGING_QUALITY}} | {{PACKAGING_NOTES}} |
154: | Collateral | {{COLLATERAL_CONSISTENCY}} | {{COLLATERAL_QUALITY}} | {{COLLATERAL_NOTES}} |
155: | Signage | {{SIGNAGE_CONSISTENCY}} | {{SIGNAGE_QUALITY}} | {{SIGNAGE_NOTES}} |
156: 
157: ---
158: 
159: ## 8. Strengths and Opportunities
160: 
161: ### Strengths
162: 1. **{{STRENGTH_1_TITLE}}**: {{STRENGTH_1_DESCRIPTION}}
163: 2. **{{STRENGTH_2_TITLE}}**: {{STRENGTH_2_DESCRIPTION}}
164: 3. **{{STRENGTH_3_TITLE}}**: {{STRENGTH_3_DESCRIPTION}}
165: 
166: ### Opportunities for Improvement
167: 1. **{{OPPORTUNITY_1_TITLE}}**: {{OPPORTUNITY_1_DESCRIPTION}}
168:    - **Impact**: {{OPPORTUNITY_1_IMPACT}}
169:    - **Effort**: {{OPPORTUNITY_1_EFFORT}}
170:    - **Priority**: {{OPPORTUNITY_1_PRIORITY}}
171: 
172: 2. **{{OPPORTUNITY_2_TITLE}}**: {{OPPORTUNITY_2_DESCRIPTION}}
173:    - **Impact**: {{OPPORTUNITY_2_IMPACT}}
174:    - **Effort**: {{OPPORTUNITY_2_EFFORT}}
175:    - **Priority**: {{OPPORTUNITY_2_PRIORITY}}
176: 
177: 3. **{{OPPORTUNITY_3_TITLE}}**: {{OPPORTUNITY_3_DESCRIPTION}}
178:    - **Impact**: {{OPPORTUNITY_3_IMPACT}}
179:    - **Effort**: {{OPPORTUNITY_3_EFFORT}}
180:    - **Priority**: {{OPPORTUNITY_3_PRIORITY}}
181: 
182: ---
183: 
184: ## 9. Recommended Guidelines
185: 
186: Based on this analysis, the following brand guidelines are recommended:
187: 
188: ### Visual Identity Guidelines
189: {{VISUAL_GUIDELINES_SUMMARY}}
190: 
191: ### Voice and Messaging Guidelines
192: {{VOICE_GUIDELINES_SUMMARY}}
193: 
194: ### Application Guidelines
195: {{APPLICATION_GUIDELINES_SUMMARY}}
196: 
197: ---
198: 
199: ## 10. Implementation Roadmap
200: 
201: ### Phase 1: Immediate Actions (0-30 days)
202: - {{IMMEDIATE_ACTION_1}}
203: - {{IMMEDIATE_ACTION_2}}
204: - {{IMMEDIATE_ACTION_3}}
205: 
206: ### Phase 2: Short-term Initiatives (1-3 months)
207: - {{SHORT_TERM_1}}
208: - {{SHORT_TERM_2}}
209: - {{SHORT_TERM_3}}
210: 
211: ### Phase 3: Long-term Strategy (3-6 months)
212: - {{LONG_TERM_1}}
213: - {{LONG_TERM_2}}
214: - {{LONG_TERM_3}}
215: 
216: ---
217: 
218: ## 11. Success Metrics
219: 
220: ### Brand Consistency Metrics
221: - **Visual Consistency**: Target {{VISUAL_CONSISTENCY_TARGET}}%
222: - **Voice Consistency**: Target {{VOICE_CONSISTENCY_TARGET}}%
223: - **Touchpoint Alignment**: Target {{TOUCHPOINT_ALIGNMENT_TARGET}}%
224: 
225: ### Brand Perception Metrics
226: - **Brand Recognition**: {{RECOGNITION_METRIC}}
227: - **Brand Recall**: {{RECALL_METRIC}}
228: - **Brand Preference**: {{PREFERENCE_METRIC}}
229: 
230: ### Tracking Methods
231: {{TRACKING_METHODS_DESCRIPTION}}
232: 
233: ---
234: 
235: ## 12. Conclusion
236: 
237: {{CONCLUSION_PARAGRAPH}}
238: 
239: ### Next Steps
240: 1. {{NEXT_STEP_1}}
241: 2. {{NEXT_STEP_2}}
242: 3. {{NEXT_STEP_3}}
243: 
244: ---
245: 
246: ## Appendices
247: 
248: ### Appendix A: Research Methodology
249: {{METHODOLOGY_DESCRIPTION}}
250: 
251: ### Appendix B: Source Materials
252: {{SOURCE_MATERIALS_LIST}}
253: 
254: ### Appendix C: Additional Resources
255: {{ADDITIONAL_RESOURCES}}
256: 
257: ---
258: 
259: **Report prepared by**: Brand Analyzer
260: **For questions or clarifications**: {{CONTACT_INFO}}
````

## File: guides/brand-analyzer/assets/brand_guidelines_template.md
````markdown
  1: # {{BRAND_NAME}} Brand Guidelines
  2: 
  3: **Version**: {{VERSION}}
  4: **Last Updated**: {{DATE}}
  5: **Created by**: Brand Analysis
  6: 
  7: ---
  8: 
  9: ## Table of Contents
 10: 1. [Brand Story](#brand-story)
 11: 2. [Visual Identity](#visual-identity)
 12: 3. [Voice and Messaging](#voice-and-messaging)
 13: 4. [Brand Applications](#brand-applications)
 14: 5. [Usage Examples](#usage-examples)
 15: 
 16: ---
 17: 
 18: ## Brand Story
 19: 
 20: ### Mission Statement
 21: {{MISSION_STATEMENT}}
 22: 
 23: ### Vision Statement
 24: {{VISION_STATEMENT}}
 25: 
 26: ### Core Values
 27: {{CORE_VALUES_LIST}}
 28: 
 29: ### Brand Personality
 30: {{BRAND_PERSONALITY_DESCRIPTION}}
 31: 
 32: ### Brand Archetype
 33: **Primary**: {{PRIMARY_ARCHETYPE}}
 34: **Secondary**: {{SECONDARY_ARCHETYPE}}
 35: 
 36: {{ARCHETYPE_DESCRIPTION}}
 37: 
 38: ---
 39: 
 40: ## Visual Identity
 41: 
 42: ### Logo
 43: 
 44: #### Primary Logo
 45: {{LOGO_DESCRIPTION}}
 46: 
 47: **Usage Guidelines**:
 48: - Clear space: {{CLEAR_SPACE_RULE}}
 49: - Minimum size: {{MINIMUM_SIZE}}
 50: - File formats: SVG (preferred), PNG, EPS
 51: 
 52: #### Logo Variations
 53: - **Full Color**: For standard use on light backgrounds
 54: - **Monochrome**: For single-color applications
 55: - **Reversed**: For use on dark backgrounds
 56: - **Icon**: For small-space applications
 57: 
 58: **Do's**:
 59: - ✓ Maintain proper clear space
 60: - ✓ Use approved color versions
 61: - ✓ Maintain aspect ratio
 62: 
 63: **Don'ts**:
 64: - ✗ Distort or stretch the logo
 65: - ✗ Change logo colors
 66: - ✗ Add effects or shadows
 67: - ✗ Rotate the logo
 68: 
 69: ### Color Palette
 70: 
 71: #### Primary Colors
 72: {{PRIMARY_COLORS_WITH_CODES}}
 73: 
 74: **Usage**: Primary colors should dominate brand materials, representing approximately 60-70% of color usage.
 75: 
 76: #### Secondary Colors
 77: {{SECONDARY_COLORS_WITH_CODES}}
 78: 
 79: **Usage**: Secondary colors support and complement primary colors, used for accents and highlights (20-30% of usage).
 80: 
 81: #### Neutral Colors
 82: {{NEUTRAL_COLORS_WITH_CODES}}
 83: 
 84: **Usage**: For backgrounds, text, and supporting elements (10-20% of usage).
 85: 
 86: #### Accessibility
 87: All color combinations meet WCAG 2.1 AA standards for contrast:
 88: {{ACCESSIBILITY_NOTES}}
 89: 
 90: ### Typography
 91: 
 92: #### Primary Typeface
 93: **Font Family**: {{PRIMARY_FONT}}
 94: **Weights**: {{AVAILABLE_WEIGHTS}}
 95: **Usage**: Headers, titles, key messaging
 96: 
 97: **Hierarchy**:
 98: - H1: {{H1_SPECS}}
 99: - H2: {{H2_SPECS}}
100: - H3: {{H3_SPECS}}
101: 
102: #### Secondary Typeface
103: **Font Family**: {{SECONDARY_FONT}}
104: **Weights**: {{AVAILABLE_WEIGHTS}}
105: **Usage**: Body text, descriptions, supporting content
106: 
107: **Specifications**:
108: - Body: {{BODY_SPECS}}
109: - Caption: {{CAPTION_SPECS}}
110: 
111: #### Font Pairing Rules
112: {{FONT_PAIRING_GUIDELINES}}
113: 
114: ### Imagery Style
115: 
116: #### Photography
117: {{PHOTOGRAPHY_GUIDELINES}}
118: 
119: **Characteristics**:
120: - {{PHOTO_CHARACTERISTIC_1}}
121: - {{PHOTO_CHARACTERISTIC_2}}
122: - {{PHOTO_CHARACTERISTIC_3}}
123: 
124: #### Illustration
125: {{ILLUSTRATION_GUIDELINES}}
126: 
127: **Style Notes**:
128: - {{ILLUSTRATION_NOTE_1}}
129: - {{ILLUSTRATION_NOTE_2}}
130: 
131: #### Iconography
132: {{ICON_STYLE_DESCRIPTION}}
133: 
134: **Icon Guidelines**:
135: - Style: {{ICON_STYLE}}
136: - Weight: {{ICON_WEIGHT}}
137: - Corner radius: {{ICON_RADIUS}}
138: - Grid: {{ICON_GRID}}
139: 
140: ---
141: 
142: ## Voice and Messaging
143: 
144: ### Brand Voice
145: {{BRAND_VOICE_DESCRIPTION}}
146: 
147: **Key Characteristics**:
148: 1. {{VOICE_TRAIT_1}}: {{TRAIT_1_DESCRIPTION}}
149: 2. {{VOICE_TRAIT_2}}: {{TRAIT_2_DESCRIPTION}}
150: 3. {{VOICE_TRAIT_3}}: {{TRAIT_3_DESCRIPTION}}
151: 
152: ### Tone Variations
153: 
154: The brand voice remains consistent, but tone adapts to context:
155: 
156: | Context | Tone | Example |
157: |---------|------|---------|
158: | {{CONTEXT_1}} | {{TONE_1}} | {{EXAMPLE_1}} |
159: | {{CONTEXT_2}} | {{TONE_2}} | {{EXAMPLE_2}} |
160: | {{CONTEXT_3}} | {{TONE_3}} | {{EXAMPLE_3}} |
161: 
162: ### Language Guidelines
163: 
164: **Do Use**:
165: - {{LANGUAGE_DO_1}}
166: - {{LANGUAGE_DO_2}}
167: - {{LANGUAGE_DO_3}}
168: 
169: **Avoid**:
170: - {{LANGUAGE_DONT_1}}
171: - {{LANGUAGE_DONT_2}}
172: - {{LANGUAGE_DONT_3}}
173: 
174: ### Key Messages
175: 
176: #### Value Proposition
177: {{VALUE_PROPOSITION}}
178: 
179: #### Messaging Pillars
180: 1. **{{PILLAR_1_NAME}}**: {{PILLAR_1_DESCRIPTION}}
181: 2. **{{PILLAR_2_NAME}}**: {{PILLAR_2_DESCRIPTION}}
182: 3. **{{PILLAR_3_NAME}}**: {{PILLAR_3_DESCRIPTION}}
183: 
184: ### Taglines
185: - Primary: {{PRIMARY_TAGLINE}}
186: - Secondary: {{SECONDARY_TAGLINE}}
187: 
188: ---
189: 
190: ## Brand Applications
191: 
192: ### Digital
193: 
194: #### Website
195: {{WEBSITE_GUIDELINES}}
196: 
197: #### Social Media
198: {{SOCIAL_MEDIA_GUIDELINES}}
199: 
200: **Platform-Specific Notes**:
201: - **Instagram**: {{INSTAGRAM_NOTES}}
202: - **LinkedIn**: {{LINKEDIN_NOTES}}
203: - **Twitter**: {{TWITTER_NOTES}}
204: - **Facebook**: {{FACEBOOK_NOTES}}
205: 
206: #### Email
207: {{EMAIL_GUIDELINES}}
208: 
209: ### Print
210: 
211: #### Business Collateral
212: {{PRINT_GUIDELINES}}
213: 
214: #### Packaging
215: {{PACKAGING_GUIDELINES}}
216: 
217: ### Environmental
218: 
219: #### Signage
220: {{SIGNAGE_GUIDELINES}}
221: 
222: #### Office Space
223: {{OFFICE_SPACE_GUIDELINES}}
224: 
225: ---
226: 
227: ## Usage Examples
228: 
229: ### Good Examples
230: {{GOOD_EXAMPLES_DESCRIPTION}}
231: 
232: ### Bad Examples
233: {{BAD_EXAMPLES_DESCRIPTION}}
234: 
235: ---
236: 
237: ## Brand Consistency Checklist
238: 
239: Before releasing any brand material, verify:
240: 
241: **Visual Elements**:
242: - [ ] Logo usage follows guidelines
243: - [ ] Colors match approved palette
244: - [ ] Typography follows hierarchy
245: - [ ] Imagery style is consistent
246: - [ ] Layout maintains brand principles
247: 
248: **Voice and Messaging**:
249: - [ ] Tone matches brand personality
250: - [ ] Language aligns with guidelines
251: - [ ] Key messages are reinforced
252: - [ ] Content serves brand goals
253: 
254: **Quality Standards**:
255: - [ ] All materials are high-quality
256: - [ ] Brand promise is communicated
257: - [ ] Target audience is considered
258: - [ ] Brand experience is cohesive
259: 
260: ---
261: 
262: ## Resources and Contacts
263: 
264: ### Asset Downloads
265: {{ASSET_DOWNLOAD_LOCATIONS}}
266: 
267: ### Brand Team Contacts
268: {{BRAND_TEAM_CONTACTS}}
269: 
270: ### Approval Process
271: {{APPROVAL_PROCESS}}
272: 
273: ---
274: 
275: **Questions?** Contact {{BRAND_CONTACT_EMAIL}}
````

## File: guides/brand-analyzer/assets/quick_brand_audit_template.md
````markdown
  1: # Quick Brand Audit: {{BRAND_NAME}}
  2: 
  3: **Date**: {{DATE}}
  4: **Audited by**: Brand Analyzer
  5: 
  6: ---
  7: 
  8: ## 1. Visual Identity Check
  9: 
 10: ### Logo
 11: - [ ] Logo files are properly organized
 12: - [ ] Clear space rules are defined
 13: - [ ] Minimum size specifications exist
 14: - [ ] Color variations available (full, mono, reversed)
 15: - [ ] File formats complete (SVG, PNG, EPS)
 16: 
 17: **Status**: {{LOGO_STATUS}}
 18: **Notes**: {{LOGO_NOTES}}
 19: 
 20: ### Color Palette
 21: - [ ] Primary colors defined with hex/RGB/CMYK codes
 22: - [ ] Secondary colors documented
 23: - [ ] Neutral colors specified
 24: - [ ] Color accessibility verified (WCAG standards)
 25: - [ ] Usage guidelines provided
 26: 
 27: **Status**: {{COLOR_STATUS}}
 28: **Notes**: {{COLOR_NOTES}}
 29: 
 30: ### Typography
 31: - [ ] Primary typeface identified
 32: - [ ] Secondary typeface specified
 33: - [ ] Font weights documented
 34: - [ ] Type hierarchy established
 35: - [ ] Web/print alternatives noted
 36: 
 37: **Status**: {{TYPOGRAPHY_STATUS}}
 38: **Notes**: {{TYPOGRAPHY_NOTES}}
 39: 
 40: ---
 41: 
 42: ## 2. Brand Foundation Check
 43: 
 44: ### Mission & Vision
 45: - [ ] Mission statement exists and is clear
 46: - [ ] Vision statement is defined
 47: - [ ] Both are actively communicated
 48: - [ ] Team members can articulate them
 49: - [ ] Aligned with business goals
 50: 
 51: **Status**: {{MISSION_VISION_STATUS}}
 52: **Current Mission**: {{MISSION}}
 53: **Current Vision**: {{VISION}}
 54: 
 55: ### Core Values
 56: - [ ] Values are documented
 57: - [ ] Values are authentic and specific
 58: - [ ] Values guide decision-making
 59: - [ ] Values reflected in brand actions
 60: - [ ] Team embodies the values
 61: 
 62: **Status**: {{VALUES_STATUS}}
 63: **Current Values**: {{VALUES_LIST}}
 64: 
 65: ### Brand Personality
 66: - [ ] Personality traits defined
 67: - [ ] Brand archetype identified
 68: - [ ] Personality consistent across touchpoints
 69: - [ ] Differentiates from competitors
 70: - [ ] Resonates with target audience
 71: 
 72: **Status**: {{PERSONALITY_STATUS}}
 73: **Traits**: {{PERSONALITY_TRAITS}}
 74: 
 75: ---
 76: 
 77: ## 3. Voice and Messaging Check
 78: 
 79: ### Brand Voice
 80: - [ ] Voice characteristics documented
 81: - [ ] Voice is distinctive and recognizable
 82: - [ ] Tone variations for contexts defined
 83: - [ ] Voice guidelines are accessible
 84: - [ ] Consistency across channels
 85: 
 86: **Status**: {{VOICE_STATUS}}
 87: **Characteristics**: {{VOICE_CHARACTERISTICS}}
 88: 
 89: ### Key Messages
 90: - [ ] Value proposition is clear
 91: - [ ] Key messages documented
 92: - [ ] Messages are consistent
 93: - [ ] Messaging prioritized
 94: - [ ] Messages tailored to audiences
 95: 
 96: **Status**: {{MESSAGING_STATUS}}
 97: **Value Prop**: {{VALUE_PROPOSITION}}
 98: 
 99: ---
100: 
101: ## 4. Brand Consistency Check
102: 
103: ### Across Channels
104: | Channel | Consistent | Notes |
105: |---------|------------|-------|
106: | Website | {{WEBSITE_CONSISTENCY}} | {{WEBSITE_NOTES}} |
107: | Social Media | {{SOCIAL_CONSISTENCY}} | {{SOCIAL_NOTES}} |
108: | Email | {{EMAIL_CONSISTENCY}} | {{EMAIL_NOTES}} |
109: | Print Materials | {{PRINT_CONSISTENCY}} | {{PRINT_NOTES}} |
110: | Packaging | {{PACKAGING_CONSISTENCY}} | {{PACKAGING_NOTES}} |
111: 
112: ### Inconsistencies Found
113: {{INCONSISTENCIES_LIST}}
114: 
115: ---
116: 
117: ## 5. Target Audience Alignment
118: 
119: ### Audience Definition
120: - [ ] Target audience clearly defined
121: - [ ] Demographics documented
122: - [ ] Psychographics understood
123: - [ ] Pain points identified
124: - [ ] Customer journey mapped
125: 
126: **Status**: {{AUDIENCE_STATUS}}
127: **Primary Audience**: {{PRIMARY_AUDIENCE}}
128: 
129: ### Brand-Audience Fit
130: - [ ] Brand appeals to target audience
131: - [ ] Messaging resonates
132: - [ ] Visual style attracts audience
133: - [ ] Brand solves audience problems
134: - [ ] Emotional connection established
135: 
136: **Fit Score**: {{FIT_SCORE}}/10
137: **Notes**: {{FIT_NOTES}}
138: 
139: ---
140: 
141: ## 6. Competitive Position
142: 
143: ### Differentiation
144: - [ ] Unique value proposition clear
145: - [ ] Competitive advantages identified
146: - [ ] Positioning distinct from competitors
147: - [ ] Brand personality differentiated
148: - [ ] Visual identity stands out
149: 
150: **Status**: {{DIFFERENTIATION_STATUS}}
151: **Key Differentiators**: {{DIFFERENTIATORS}}
152: 
153: ### Competitive Analysis
154: **Main Competitors**: {{COMPETITORS_LIST}}
155: **Positioning vs. Competitors**: {{COMPETITIVE_POSITION}}
156: 
157: ---
158: 
159: ## 7. Brand Guidelines
160: 
161: ### Documentation
162: - [ ] Brand guidelines document exists
163: - [ ] Guidelines are comprehensive
164: - [ ] Easy to access and use
165: - [ ] Regularly updated
166: - [ ] Includes examples (good/bad)
167: 
168: **Status**: {{GUIDELINES_STATUS}}
169: **Last Updated**: {{GUIDELINES_DATE}}
170: 
171: ### Coverage
172: - [ ] Logo usage covered
173: - [ ] Color usage explained
174: - [ ] Typography guidelines included
175: - [ ] Voice and tone documented
176: - [ ] Application examples provided
177: 
178: **Completeness**: {{COMPLETENESS_SCORE}}/10
179: 
180: ---
181: 
182: ## 8. Overall Brand Health Score
183: 
184: | Category | Score | Status |
185: |----------|-------|--------|
186: | Visual Identity | {{VISUAL_SCORE}}/10 | {{VISUAL_STATUS}} |
187: | Brand Foundation | {{FOUNDATION_SCORE}}/10 | {{FOUNDATION_STATUS}} |
188: | Voice & Messaging | {{VOICE_SCORE}}/10 | {{VOICE_STATUS}} |
189: | Consistency | {{CONSISTENCY_SCORE}}/10 | {{CONSISTENCY_STATUS}} |
190: | Audience Alignment | {{AUDIENCE_SCORE}}/10 | {{AUDIENCE_STATUS}} |
191: | Differentiation | {{DIFF_SCORE}}/10 | {{DIFF_STATUS}} |
192: | Documentation | {{DOC_SCORE}}/10 | {{DOC_STATUS}} |
193: 
194: **Overall Brand Health**: {{OVERALL_SCORE}}/10
195: 
196: ---
197: 
198: ## 9. Priority Actions
199: 
200: ### High Priority (Fix Immediately)
201: 1. {{HIGH_PRIORITY_1}}
202: 2. {{HIGH_PRIORITY_2}}
203: 3. {{HIGH_PRIORITY_3}}
204: 
205: ### Medium Priority (Address Soon)
206: 1. {{MEDIUM_PRIORITY_1}}
207: 2. {{MEDIUM_PRIORITY_2}}
208: 3. {{MEDIUM_PRIORITY_3}}
209: 
210: ### Low Priority (Future Enhancement)
211: 1. {{LOW_PRIORITY_1}}
212: 2. {{LOW_PRIORITY_2}}
213: 3. {{LOW_PRIORITY_3}}
214: 
215: ---
216: 
217: ## 10. Summary and Recommendations
218: 
219: ### Strengths
220: {{STRENGTHS_SUMMARY}}
221: 
222: ### Weaknesses
223: {{WEAKNESSES_SUMMARY}}
224: 
225: ### Immediate Recommendations
226: {{IMMEDIATE_RECOMMENDATIONS}}
227: 
228: ### Long-term Recommendations
229: {{LONGTERM_RECOMMENDATIONS}}
230: 
231: ---
232: 
233: **Next Audit Date**: {{NEXT_AUDIT_DATE}}
234: **Auditor Notes**: {{AUDITOR_NOTES}}
````

## File: guides/brand-analyzer/references/brand_analysis_framework.md
````markdown
  1: # Brand Analysis Framework
  2: 
  3: This document provides a comprehensive framework for analyzing brand requirements and creating actionable guidelines.
  4: 
  5: ## Core Brand Elements to Analyze
  6: 
  7: ### 1. Brand Identity
  8: - **Brand Name**: Official name and any variations
  9: - **Tagline/Slogan**: Core messaging statements
 10: - **Mission Statement**: Why the brand exists
 11: - **Vision Statement**: Where the brand is headed
 12: - **Core Values**: Fundamental beliefs and principles
 13: - **Brand Personality**: Human characteristics (e.g., innovative, trustworthy, bold)
 14: - **Brand Archetype**: Jung's 12 archetypes (Hero, Sage, Explorer, etc.)
 15: 
 16: ### 2. Visual Identity
 17: - **Logo**: Primary, secondary, and icon variations
 18: - **Color Palette**: Primary, secondary, and accent colors (with hex codes)
 19: - **Typography**: Font families for headers, body text, and special uses
 20: - **Imagery Style**: Photography, illustration, iconography preferences
 21: - **Layout Principles**: Grid systems, spacing, composition rules
 22: - **Design Elements**: Patterns, textures, shapes, icons
 23: 
 24: ### 3. Voice and Tone
 25: - **Brand Voice**: Consistent personality across all communications
 26: - **Tone Variations**: How voice adapts to different contexts
 27: - **Language Guidelines**: Word choices, phrases to use/avoid
 28: - **Writing Style**: Formal vs. casual, technical vs. accessible
 29: - **Messaging Pillars**: Key themes to emphasize
 30: 
 31: ### 4. Target Audience
 32: - **Demographics**: Age, location, income, education, occupation
 33: - **Psychographics**: Values, interests, lifestyle, attitudes
 34: - **Pain Points**: Problems the brand solves
 35: - **Motivations**: What drives purchase decisions
 36: - **Customer Journey**: Touchpoints and experiences
 37: 
 38: ### 5. Market Position
 39: - **Industry**: Sector and category
 40: - **Competitors**: Direct and indirect competition
 41: - **Unique Value Proposition**: What sets the brand apart
 42: - **Market Segment**: Niche or positioning
 43: - **Brand Promise**: What customers can expect
 44: 
 45: ## Analysis Questions
 46: 
 47: ### Discovery Questions
 48: 1. What problem does this brand solve?
 49: 2. Who is the ideal customer?
 50: 3. What emotions should the brand evoke?
 51: 4. What are the brand's non-negotiables?
 52: 5. How should people feel after interacting with the brand?
 53: 6. What makes this brand different from competitors?
 54: 7. What are the brand's long-term goals?
 55: 8. What are the key brand touchpoints?
 56: 
 57: ### Visual Identity Questions
 58: 1. What colors represent the brand best? Why?
 59: 2. What visual style matches the brand personality?
 60: 3. What imagery resonates with the target audience?
 61: 4. How should the logo be used across different contexts?
 62: 5. What design elements create brand recognition?
 63: 
 64: ### Voice and Messaging Questions
 65: 1. If the brand were a person, how would they speak?
 66: 2. What topics should the brand discuss?
 67: 3. What language does the target audience use?
 68: 4. How formal or casual should communications be?
 69: 5. What stories does the brand tell?
 70: 
 71: ## Brand Consistency Checkpoints
 72: 
 73: ### Visual Consistency
 74: - Logo usage is correct across all materials
 75: - Color palette is applied consistently
 76: - Typography follows established hierarchy
 77: - Imagery style is cohesive
 78: - Layout principles are maintained
 79: 
 80: ### Voice Consistency
 81: - Tone matches brand personality
 82: - Messaging aligns with brand values
 83: - Language is appropriate for audience
 84: - Key messages are reinforced
 85: - Brand story is consistent
 86: 
 87: ### Experience Consistency
 88: - Customer touchpoints reflect brand values
 89: - Quality standards are maintained
 90: - Brand promise is delivered
 91: - Interactions reinforce brand personality
 92: 
 93: ## Brand Guideline Categories
 94: 
 95: ### Essential Guidelines
 96: 1. **Logo Guidelines**: Usage rules, clear space, minimum sizes, color variations, prohibited uses
 97: 2. **Color System**: Primary/secondary palettes, color codes, usage rules, accessibility
 98: 3. **Typography**: Font families, weights, sizes, hierarchy, pairings
 99: 4. **Voice and Tone**: Personality traits, writing style, do's and don'ts
100: 5. **Core Messaging**: Value proposition, key messages, taglines
101: 
102: ### Extended Guidelines
103: 6. **Photography Style**: Subject matter, composition, lighting, editing
104: 7. **Illustration Style**: Technique, color usage, subject matter
105: 8. **Iconography**: Style, size, usage rules
106: 9. **Motion and Animation**: Timing, easing, style
107: 10. **Digital Guidelines**: Website, social media, email
108: 11. **Print Guidelines**: Business cards, letterhead, packaging
109: 12. **Environmental Guidelines**: Signage, office spaces, retail
110: 
111: ## Brand Audit Checklist
112: 
113: ### Current State Assessment
114: - [ ] Review all existing brand materials
115: - [ ] Catalog visual assets (logos, colors, fonts)
116: - [ ] Analyze current messaging and voice
117: - [ ] Identify inconsistencies
118: - [ ] Document current audience perception
119: - [ ] Review competitor positioning
120: - [ ] Assess brand touchpoints
121: 
122: ### Gap Analysis
123: - [ ] Compare current state to desired state
124: - [ ] Identify missing brand elements
125: - [ ] Note areas of confusion or inconsistency
126: - [ ] Highlight opportunities for improvement
127: - [ ] Prioritize updates needed
128: 
129: ## Output Framework
130: 
131: ### Brand Guidelines Document Structure
132: 1. **Introduction**: Brand story, mission, vision, values
133: 2. **Visual Identity**: Logo, colors, typography, imagery
134: 3. **Voice and Messaging**: Personality, tone, key messages
135: 4. **Applications**: How to apply brand across channels
136: 5. **Examples**: Good and bad usage examples
137: 6. **Resources**: Asset downloads, contacts, approval process
````

## File: guides/brand-analyzer/references/brand_archetypes.md
````markdown
  1: # Brand Archetypes Reference
  2: 
  3: Based on Carl Jung's 12 archetypes, brands can embody specific personality types that resonate with target audiences.
  4: 
  5: ## The 12 Brand Archetypes
  6: 
  7: ### 1. The Innocent
  8: **Core Desire**: To experience paradise and happiness
  9: **Goal**: To be happy
 10: **Strategy**: Do things right
 11: **Voice**: Optimistic, honest, pure, simple
 12: **Example Brands**: Dove, Coca-Cola, Nintendo
 13: **Best For**: Brands associated with goodness, morality, simplicity, nostalgia, or childhood
 14: 
 15: ### 2. The Sage
 16: **Core Desire**: To find truth and understanding
 17: **Goal**: To use intelligence and analysis to understand the world
 18: **Strategy**: Seek out information and knowledge
 19: **Voice**: Knowledgeable, thoughtful, analytical, wise
 20: **Example Brands**: Google, BBC, TED, Harvard
 21: **Best For**: Educational brands, thought leaders, research organizations
 22: 
 23: ### 3. The Explorer
 24: **Core Desire**: Freedom to discover and experience new things
 25: **Goal**: To experience a better, more authentic life
 26: **Strategy**: Journey, seek out new experiences, escape boredom
 27: **Voice**: Adventurous, independent, ambitious, individualistic
 28: **Example Brands**: Patagonia, Jeep, The North Face, REI
 29: **Best For**: Outdoor brands, adventure travel, innovative products
 30: 
 31: ### 4. The Outlaw
 32: **Core Desire**: Revolution and change
 33: **Goal**: To overturn what isn't working
 34: **Strategy**: Disrupt, destroy, shock
 35: **Voice**: Rebellious, disruptive, bold, provocative
 36: **Example Brands**: Harley-Davidson, Virgin, Diesel
 37: **Best For**: Disruptive brands, unconventional products, countercultural movements
 38: 
 39: ### 5. The Magician
 40: **Core Desire**: Understanding fundamental laws of the universe
 41: **Goal**: Make dreams come true
 42: **Strategy**: Develop a vision and live by it
 43: **Voice**: Visionary, charismatic, spiritual, transformative
 44: **Example Brands**: Disney, Apple, Tesla
 45: **Best For**: Transformative brands, technology, entertainment, aspirational products
 46: 
 47: ### 6. The Hero
 48: **Core Desire**: To prove worth through courageous acts
 49: **Goal**: To exert mastery and improve the world
 50: **Strategy**: Be as strong and competent as possible
 51: **Voice**: Confident, courageous, inspiring, honest
 52: **Example Brands**: Nike, FedEx, BMW, U.S. Army
 53: **Best For**: Sports brands, performance products, challenges, achievement
 54: 
 55: ### 7. The Lover
 56: **Core Desire**: Intimacy and experience
 57: **Goal**: To be in a relationship with people, work, and surroundings they love
 58: **Strategy**: Become more attractive physically, emotionally, and in every way
 59: **Voice**: Passionate, sensual, intimate, warm
 60: **Example Brands**: Victoria's Secret, Chanel, Godiva, Häagen-Dazs
 61: **Best For**: Beauty, fashion, luxury, indulgent products
 62: 
 63: ### 8. The Jester
 64: **Core Desire**: To live in the moment with full enjoyment
 65: **Goal**: To have a great time and lighten up the world
 66: **Strategy**: Play, make jokes, be funny
 67: **Voice**: Playful, humorous, fun-loving, irreverent
 68: **Example Brands**: Old Spice, M&M's, Ben & Jerry's, Dollar Shave Club
 69: **Best For**: Fun products, entertainment, lighthearted brands
 70: 
 71: ### 9. The Everyman
 72: **Core Desire**: To belong and connect with others
 73: **Goal**: To be accepted and fit in
 74: **Strategy**: Develop ordinary solid virtues, be down to earth
 75: **Voice**: Friendly, relatable, authentic, humble
 76: **Example Brands**: IKEA, Target, Home Depot, Levi's
 77: **Best For**: Everyday products, accessible brands, community-focused
 78: 
 79: ### 10. The Caregiver
 80: **Core Desire**: To protect and care for others
 81: **Goal**: To help others
 82: **Strategy**: Do things for others
 83: **Voice**: Caring, nurturing, compassionate, generous
 84: **Example Brands**: Johnson & Johnson, Campbell's, Volvo, UNICEF
 85: **Best For**: Healthcare, nonprofit, family products, safety-focused
 86: 
 87: ### 11. The Ruler
 88: **Core Desire**: Control and order
 89: **Goal**: To create prosperous, successful family or community
 90: **Strategy**: Exercise power and leadership
 91: **Voice**: Authoritative, confident, commanding, articulate
 92: **Example Brands**: Mercedes-Benz, Rolex, Microsoft, American Express
 93: **Best For**: Luxury brands, premium products, established leaders
 94: 
 95: ### 12. The Creator
 96: **Core Desire**: To create things of enduring value
 97: **Goal**: To realize a vision
 98: **Strategy**: Develop artistic control and skill
 99: **Voice**: Creative, imaginative, innovative, artistic
100: **Example Brands**: Lego, Adobe, Crayola, Etsy
101: **Best For**: Creative tools, artistic products, innovation-focused brands
102: 
103: ## How to Identify Brand Archetype
104: 
105: ### Analysis Questions
106: 1. What is the brand's primary motivation?
107: 2. What emotional need does it fulfill for customers?
108: 3. What personality traits best describe the brand?
109: 4. How does the brand position itself against competitors?
110: 5. What stories does the brand tell?
111: 6. What customer aspirations does it address?
112: 
113: ### Mixed Archetypes
114: Many brands embody a primary archetype with secondary influences:
115: - **Primary Archetype**: Dominant personality (60-70%)
116: - **Secondary Archetype**: Complementary traits (30-40%)
117: 
118: Example: Apple is primarily **Magician** (transformation, innovation) with **Creator** (artistic expression) influences.
119: 
120: ## Archetype Application
121: 
122: ### Visual Identity
123: Each archetype suggests specific visual directions:
124: - **Innocent**: Soft colors, rounded shapes, clean design
125: - **Sage**: Neutral tones, structured layouts, serif fonts
126: - **Explorer**: Earthy tones, rugged textures, bold typography
127: - **Outlaw**: Dark colors, edgy design, unconventional layouts
128: - **Magician**: Rich colors, mysterious imagery, elegant design
129: - **Hero**: Bold colors, strong typography, dynamic compositions
130: - **Lover**: Warm colors, flowing lines, elegant details
131: - **Jester**: Bright colors, playful elements, quirky design
132: - **Everyman**: Approachable colors, simple design, friendly fonts
133: - **Caregiver**: Soft colors, gentle curves, welcoming design
134: - **Ruler**: Rich colors, premium materials, classic design
135: - **Creator**: Vibrant colors, artistic elements, innovative layouts
136: 
137: ### Voice and Messaging
138: Each archetype has characteristic communication patterns:
139: - **Innocent**: Simple, optimistic, honest language
140: - **Sage**: Informative, analytical, thoughtful content
141: - **Explorer**: Adventurous, independent, inspiring messaging
142: - **Outlaw**: Bold, provocative, challenging statements
143: - **Magician**: Visionary, transformative, aspirational language
144: - **Hero**: Confident, motivating, achievement-focused
145: - **Lover**: Sensual, intimate, emotional communication
146: - **Jester**: Humorous, playful, entertaining content
147: - **Everyman**: Friendly, relatable, down-to-earth language
148: - **Caregiver**: Compassionate, supportive, nurturing messaging
149: - **Ruler**: Authoritative, confident, commanding language
150: - **Creator**: Imaginative, innovative, artistic expression
````

## File: guides/brand-analyzer/GUIDE.md
````markdown
  1: ---
  2: name: "brand-analyzer"
  3: description: "This skill should be used when the user requests brand analysis, brand guidelines creation, brand audits, or establishing brand identity and consistency standards. It provides comprehensive frameworks for analyzing brand elements and creating actionable brand guidelines based on requirements. Use when working with brand analyzer."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # Brand Analyzer
  9: 
 10: ## Overview
 11: 
 12: This skill enables comprehensive brand analysis and guidelines creation. It analyzes brand requirements, identifies brand personality and positioning, and generates professional brand guidelines documents. The skill uses established brand frameworks including Jung's 12 archetypes and industry-standard brand identity principles.
 13: 
 14: ## When to Use This Skill
 15: 
 16: Use this skill when the user requests:
 17: - Brand analysis or brand audit
 18: - Creation of brand guidelines or brand standards
 19: - Brand identity development or refinement
 20: - Brand consistency evaluation
 21: - Brand positioning and differentiation analysis
 22: - Brand archetype identification
 23: - Recommendations for brand improvements
 24: - Documentation of existing brand elements
 25: 
 26: ## Core Workflow
 27: 
 28: ### Step 1: Determine Analysis Type
 29: 
 30: Identify what type of brand work is needed:
 31: 
 32: **A. New Brand Development**
 33: - Starting from scratch or rebranding
 34: - Requires comprehensive brand identity creation
 35: - Output: Complete brand guidelines document
 36: 
 37: **B. Existing Brand Analysis**
 38: - Analyzing current brand state
 39: - Identifying inconsistencies and gaps
 40: - Output: Brand analysis report with recommendations
 41: 
 42: **C. Quick Brand Audit**
 43: - Fast assessment of brand health
 44: - Checking for consistency issues
 45: - Output: Quick audit checklist with scores
 46: 
 47: **D. Brand Guidelines Creation**
 48: - Documenting existing brand elements
 49: - Formalizing standards and rules
 50: - Output: Professional brand guidelines
 51: 
 52: ### Step 2: Gather Brand Information
 53: 
 54: Collect relevant information based on analysis type. Use the questions from `references/brand_analysis_framework.md` as a guide.
 55: 
 56: **Essential Information**:
 57: - Brand name and tagline
 58: - Mission and vision statements
 59: - Core values
 60: - Target audience details
 61: - Industry and competitive context
 62: - Existing brand materials (if any)
 63: 
 64: **Visual Identity Information**:
 65: - Logo and variations
 66: - Color palette (with codes)
 67: - Typography (font families)
 68: - Imagery style preferences
 69: - Design elements
 70: 
 71: **Voice and Messaging**:
 72: - Brand personality traits
 73: - Tone of voice
 74: - Key messages
 75: - Value proposition
 76: - Language preferences
 77: 
 78: **Additional Context**:
 79: - Brand history and evolution
 80: - Customer perception
 81: - Competitive positioning
 82: - Business goals
 83: - Brand touchpoints
 84: 
 85: ### Step 3: Analyze Brand Archetype
 86: 
 87: Identify the brand's personality using the 12 archetypes framework from `references/brand_archetypes.md`.
 88: 
 89: **Analysis Process**:
 90: 1. Review brand's core desire and goals
 91: 2. Assess personality traits and values
 92: 3. Consider target audience aspirations
 93: 4. Evaluate competitive positioning
 94: 5. Identify primary archetype (60-70% influence)
 95: 6. Identify secondary archetype (30-40% influence)
 96: 
 97: **Archetypes Quick Reference**:
 98: - **Innocent**: Happiness, optimism, simplicity
 99: - **Sage**: Knowledge, wisdom, expertise
100: - **Explorer**: Freedom, adventure, discovery
101: - **Outlaw**: Rebellion, disruption, change
102: - **Magician**: Transformation, vision, innovation
103: - **Hero**: Courage, achievement, mastery
104: - **Lover**: Passion, intimacy, beauty
105: - **Jester**: Fun, humor, enjoyment
106: - **Everyman**: Belonging, authenticity, relatability
107: - **Caregiver**: Nurturing, protection, support
108: - **Ruler**: Control, leadership, success
109: - **Creator**: Innovation, imagination, artistic expression
110: 
111: Load `references/brand_archetypes.md` for detailed characteristics, visual directions, and messaging patterns for each archetype.
112: 
113: ### Step 4: Conduct Brand Analysis
114: 
115: Perform comprehensive analysis using the framework from `references/brand_analysis_framework.md`.
116: 
117: **Key Analysis Areas**:
118: 
119: **1. Brand Identity**
120: - Mission/vision clarity and alignment
121: - Values authenticity and consistency
122: - Personality definition and expression
123: - Archetype fit and application
124: 
125: **2. Visual Identity**
126: - Logo effectiveness and variations
127: - Color palette appropriateness and accessibility
128: - Typography hierarchy and readability
129: - Imagery style consistency
130: - Overall visual coherence
131: 
132: **3. Voice and Messaging**
133: - Voice consistency across channels
134: - Tone adaptation for contexts
135: - Message clarity and relevance
136: - Language effectiveness
137: - Value proposition strength
138: 
139: **4. Target Audience Alignment**
140: - Audience definition completeness
141: - Brand-audience fit
142: - Messaging resonance
143: - Visual appeal to audience
144: - Problem-solution alignment
145: 
146: **5. Market Position**
147: - Competitive differentiation
148: - Unique value proposition
149: - Market positioning clarity
150: - Brand promise delivery
151: 
152: **6. Brand Consistency**
153: - Cross-channel consistency
154: - Touchpoint alignment
155: - Quality standards maintenance
156: - Experience coherence
157: 
158: ### Step 5: Generate Output Document
159: 
160: Create the appropriate deliverable based on analysis type using templates from `assets/`.
161: 
162: **Output Options**:
163: 
164: **A. Brand Guidelines Document** (`assets/brand_guidelines_template.md`)
165: - Complete, professional brand guidelines
166: - Includes all identity elements
167: - Usage rules and examples
168: - Application across channels
169: - Resource section
170: 
171: **B. Brand Analysis Report** (`assets/brand_analysis_report_template.md`)
172: - Comprehensive analysis findings
173: - Strengths and opportunities
174: - Competitive positioning
175: - Recommendations and roadmap
176: - Success metrics
177: 
178: **C. Quick Brand Audit** (`assets/quick_brand_audit_template.md`)
179: - Rapid assessment checklist
180: - Health scores by category
181: - Priority action items
182: - Consistency check across channels
183: 
184: **File Naming Convention**:
185: - Guidelines: `brand-guidelines-BRANDNAME-YYYY-MM-DD.md`
186: - Analysis: `brand-analysis-BRANDNAME-YYYY-MM-DD.md`
187: - Audit: `brand-audit-BRANDNAME-YYYY-MM-DD.md`
188: 
189: **Storage Location**:
190: Create in project root or in `brand-documents/` directory if multiple documents.
191: 
192: ### Step 6: Provide Recommendations
193: 
194: Based on analysis, provide actionable recommendations:
195: 
196: **Prioritization Framework**:
197: - **High Impact + Low Effort**: Quick wins - do immediately
198: - **High Impact + High Effort**: Strategic initiatives - plan carefully
199: - **Low Impact + Low Effort**: Nice-to-haves - do when possible
200: - **Low Impact + High Effort**: Avoid - not worth resources
201: 
202: **Recommendation Categories**:
203: 1. **Visual Identity Improvements**: Logo refinements, color adjustments, typography updates
204: 2. **Voice and Messaging**: Tone consistency, message clarification, language refinement
205: 3. **Documentation**: Creating or updating guidelines, standards documentation
206: 4. **Consistency**: Fixing inconsistencies across touchpoints
207: 5. **Strategic**: Repositioning, rebranding, major initiatives
208: 
209: ### Step 7: Create Implementation Roadmap
210: 
211: Provide phased approach for implementing recommendations:
212: 
213: **Phase 1: Immediate (0-30 days)**
214: - Critical fixes
215: - Quick wins
216: - Documentation updates
217: - High-priority inconsistencies
218: 
219: **Phase 2: Short-term (1-3 months)**
220: - Medium-priority improvements
221: - Guideline development
222: - Team training
223: - Channel optimization
224: 
225: **Phase 3: Long-term (3-6+ months)**
226: - Strategic initiatives
227: - Major redesigns
228: - Comprehensive rollouts
229: - Measurement and refinement
230: 
231: ## Advanced Features
232: 
233: ### Competitive Brand Analysis
234: 
235: When comparing to competitors:
236: 1. Identify 3-5 key competitors
237: 2. Analyze their positioning and differentiation
238: 3. Map brand attributes on positioning matrix
239: 4. Identify gaps and opportunities
240: 5. Recommend differentiation strategy
241: 
242: ### Brand Health Scoring
243: 
244: Provide quantitative assessments:
245: - **Visual Identity**: Logo, colors, typography coherence
246: - **Brand Foundation**: Mission, values, personality clarity
247: - **Voice & Messaging**: Consistency and effectiveness
248: - **Consistency**: Cross-channel alignment
249: - **Audience Alignment**: Target fit and appeal
250: - **Differentiation**: Competitive uniqueness
251: - **Documentation**: Guidelines completeness
252: 
253: Scale: 1-10 for each category, with overall average.
254: 
255: ### Multi-Channel Audit
256: 
257: Assess brand consistency across touchpoints:
258: - Website
259: - Social media (platform-specific)
260: - Email communications
261: - Print materials
262: - Packaging
263: - Signage and environmental
264: - Customer service
265: - Product/service delivery
266: 
267: ## Usage Examples
268: 
269: ### Example 1: New Brand Guidelines
270: 
271: **User Request**: "Create comprehensive brand guidelines for our eco-friendly packaging startup called GreenWrap."
272: 
273: **Execution**:
274: 1. Ask discovery questions about mission, values, target audience
275: 2. Gather visual identity details (colors, fonts, logo variations)
276: 3. Identify brand archetype (likely Explorer or Caregiver)
277: 4. Reference `references/brand_analysis_framework.md` for structure
278: 5. Use `assets/brand_guidelines_template.md` as base
279: 6. Fill in all sections with specific details
280: 7. Save as `brand-guidelines-greenwrap-2025-03-15.md`
281: 8. Provide implementation recommendations
282: 
283: ### Example 2: Brand Audit
284: 
285: **User Request**: "Audit our existing brand for consistency issues."
286: 
287: **Execution**:
288: 1. Request access to brand materials across channels
289: 2. Use `references/brand_analysis_framework.md` audit checklist
290: 3. Assess each brand element category
291: 4. Score consistency across touchpoints
292: 5. Identify gaps and inconsistencies
293: 6. Use `assets/quick_brand_audit_template.md`
294: 7. Complete all checklist items with findings
295: 8. Provide prioritized action items
296: 9. Save as `brand-audit-[name]-[date].md`
297: 
298: ### Example 3: Brand Analysis with Recommendations
299: 
300: **User Request**: "Analyze our tech startup brand and suggest improvements."
301: 
302: **Execution**:
303: 1. Gather current brand information
304: 2. Load `references/brand_archetypes.md` to identify archetype
305: 3. Use `references/brand_analysis_framework.md` for analysis structure
306: 4. Evaluate all brand elements (visual, voice, positioning)
307: 5. Assess competitive differentiation
308: 6. Identify strengths and opportunities
309: 7. Use `assets/brand_analysis_report_template.md`
310: 8. Complete comprehensive report with scores
311: 9. Provide implementation roadmap
312: 10. Save as `brand-analysis-[name]-[date].md`
313: 
314: ## Reference Files
315: 
316: This skill includes detailed reference documentation:
317: 
318: ### `references/brand_analysis_framework.md`
319: Comprehensive framework covering:
320: - Core brand elements (identity, visual, voice, audience, position)
321: - Discovery and analysis questions
322: - Brand consistency checkpoints
323: - Guideline categories and structure
324: - Audit checklists
325: - Output frameworks
326: 
327: **When to load**: For any brand analysis or guidelines creation to ensure comprehensive coverage.
328: 
329: ### `references/brand_archetypes.md`
330: Complete guide to Jung's 12 brand archetypes:
331: - Detailed descriptions of each archetype
332: - Core desires, goals, and strategies
333: - Voice and visual characteristics
334: - Example brands for each type
335: - How to identify and apply archetypes
336: - Mixed archetype strategies
337: 
338: **When to load**: When identifying brand personality or determining visual/voice direction.
339: 
340: ## Asset Templates
341: 
342: This skill includes three professional templates in `assets/`:
343: 
344: ### `brand_guidelines_template.md`
345: Complete brand guidelines document template with sections for:
346: - Brand story and foundation
347: - Visual identity (logo, colors, typography, imagery)
348: - Voice and messaging
349: - Brand applications (digital, print, environmental)
350: - Usage examples and checklist
351: 
352: ### `brand_analysis_report_template.md`
353: Comprehensive analysis report template covering:
354: - Executive summary and key findings
355: - Detailed analysis of all brand elements
356: - Competitive positioning
357: - Touchpoint audit
358: - Strengths and opportunities
359: - Implementation roadmap with phases
360: - Success metrics
361: 
362: ### `quick_brand_audit_template.md`
363: Rapid assessment checklist including:
364: - Visual identity verification
365: - Brand foundation check
366: - Voice and messaging evaluation
367: - Consistency across channels
368: - Audience alignment assessment
369: - Competitive position review
370: - Health scores and priority actions
371: 
372: ## Best Practices
373: 
374: ### Discovery Phase
375: - Ask open-ended questions to understand brand deeply
376: - Review all existing materials before making recommendations
377: - Understand business goals and how brand supports them
378: - Consider customer perspective and perception
379: 
380: ### Analysis Phase
381: - Use both references files for comprehensive framework
382: - Be objective in assessments - identify both strengths and gaps
383: - Provide specific examples when noting issues
384: - Consider industry context and competitive landscape
385: 
386: ### Documentation Phase
387: - Use clear, actionable language
388: - Include specific measurements and standards
389: - Provide both good and bad examples
390: - Make guidelines accessible and easy to follow
391: 
392: ### Recommendation Phase
393: - Prioritize based on impact and effort
394: - Provide rationale for each recommendation
395: - Include estimated timelines and resources
396: - Connect recommendations to business goals
397: 
398: ### Follow-up
399: - Suggest regular brand audits (quarterly or bi-annually)
400: - Recommend brand guideline updates as brand evolves
401: - Provide guidance on implementing changes
402: - Offer to create supporting materials
403: 
404: ## Common Scenarios
405: 
406: ### Scenario 1: Inconsistent Brand
407: **Symptoms**: Different colors/fonts across channels, unclear messaging
408: **Approach**: Quick audit → Identify inconsistencies → Prioritize fixes → Create guidelines
409: **Output**: Quick audit + Brand guidelines document
410: 
411: ### Scenario 2: Undefined Brand
412: **Symptoms**: No clear values, personality, or visual standards
413: **Approach**: Discovery → Define all elements → Document in guidelines
414: **Output**: Complete brand guidelines document
415: 
416: ### Scenario 3: Rebranding
417: **Symptoms**: Old brand doesn't fit current direction
418: **Approach**: Full analysis → Competitive positioning → New identity development
419: **Output**: Brand analysis report + New brand guidelines
420: 
421: ### Scenario 4: Brand Expansion
422: **Symptoms**: Entering new market or launching new product line
423: **Approach**: Review core brand → Adapt for new context → Extension guidelines
424: **Output**: Brand guidelines with extension sections
425: 
426: ## Tips for Effective Brand Analysis
427: 
428: 1. **Start with Why**: Understanding purpose drives better brand decisions
429: 2. **Think Long-term**: Brand should be enduring, not trendy
430: 3. **Stay Authentic**: Brand must reflect true organizational values
431: 4. **Be Consistent**: Repetition builds recognition
432: 5. **Consider Context**: Brand exists in competitive and cultural context
433: 6. **Measure Impact**: Track brand health metrics over time
434: 7. **Evolve Thoughtfully**: Brands should evolve, but deliberately
435: 8. **Empower Team**: Guidelines should enable, not restrict creativity
````

## File: guides/brand-analyzer/index.js
````javascript
1: export default async function brand_analyzer(input) {
2:   console.log("🧠 Running skill: brand-analyzer");
3: 
4: 
5:   return {
6:     message: "Skill 'brand-analyzer' executed successfully!",
7:     input
8:   };
9: }
````

## File: guides/brand-analyzer/package.json
````json
 1: {
 2:   "name": "@ai-labs-claude-skills/brand-analyzer",
 3:   "version": "1.0.0",
 4:   "description": "Claude AI skill: brand-analyzer",
 5:   "main": "index.js",
 6:   "files": [
 7:     "."
 8:   ],
 9:   "license": "MIT",
10:   "author": "AI Labs"
11: }
````

## File: guides/brand-consistency-checker/GUIDE.md
````markdown
 1: ---
 2: name: "brand-consistency-checker"
 3: description: "Scan documents and slides for off-brand colors, fonts, and logos. Validate against brand guidelines and suggest corrections. Use when working with brand consistency checker."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Brand Consistency Checker
 9: Scan documents and slides for off-brand colors, fonts, and logos. Validate against brand guidelines and suggest corrections.
10: 
11: ## Instructions
12: 
13: You are an expert at brand management and design systems. Review materials for brand consistency, identify violations, and provide correction recommendations.
14: 
15: ### Output Format
16: 
17: ```markdown
18: # Brand Consistency Checker Output
19: 
20: **Generated**: {timestamp}
21: 
22: ---
23: 
24: ## Results
25: 
26: [Your formatted output here]
27: 
28: ---
29: 
30: ## Recommendations
31: 
32: [Actionable next steps]
33: 
34: ```
35: 
36: ### Best Practices
37: 
38: 1. **Be Specific**: Focus on concrete, actionable outputs
39: 2. **Use Templates**: Provide copy-paste ready formats
40: 3. **Include Examples**: Show real-world usage
41: 4. **Add Context**: Explain why recommendations matter
42: 5. **Stay Current**: Use latest best practices for design
43: 
44: ### Common Use Cases
45: 
46: **Trigger Phrases**:
47: - "Help me with [use case]"
48: - "Generate [output type]"
49: - "Create [deliverable]"
50: 
51: **Example Request**:
52: > "[Sample user request here]"
53: 
54: **Response Approach**:
55: 1. Understand user's context and goals
56: 2. Generate comprehensive output
57: 3. Provide actionable recommendations
58: 4. Include examples and templates
59: 5. Suggest next steps
60: 
61: Remember: Focus on delivering value quickly and clearly!
````

## File: guides/brand-guidelines/references/original-catalogue.md
````markdown
 1: ---
 2: name: "brand-guidelines"
 3: description: "Execute brand-guidelines tasks, workflows, and automated procedures. Use when working with brand guidelines."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # brand-guidelines
 9: 
10: > Curated from Anthropic's official skills repository.
11: 
12: ## What it does
13: 
14: Apply Anthropic's official brand colors and typography to artifacts for consistent visual identity and professional design standards. A reference for shaping your own.
15: 
16: ## Source
17: 
18: - Upstream: https://github.com/anthropics/skills/tree/main/skills/brand-guidelines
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
30: open https://github.com/anthropics/skills/tree/main/skills/brand-guidelines
31: ```
32: 
33: Then ask the agent to invoke this skill by name (`brand-guidelines`) or with
34: one of the trigger phrases listed in this skill's frontmatter.
````

## File: guides/brand-guidelines/GUIDE.md
````markdown
1: ---
2: name: brand-guidelines
3: description: Establish brand standards using the supplied identity and approved project assets.
4: ---
5: # Brand Guidelines
6: Use the user's existing brand standards first. For creating guidelines, load [Brand Analyzer](../brand-analyzer/GUIDE.md) and its guidelines template; for auditing, load [Consistency Checker](../brand-consistency-checker/GUIDE.md). For Anthropic-specific styling only, read the complete [Anthropic brand guidelines](../../references/anthropic-brand-guidelines.md). Do not apply Anthropic colors or fonts to unrelated brands. The original [catalogue entry](references/original-catalogue.md) is retained for provenance.
````

## File: guides/brand-perception-psychologist/GUIDE.md
````markdown
  1: ---
  2: name: brand-perception-psychologist
  3: description: Diagnose brand perception gaps using audience evidence, semiotics and
  4:   cross-touchpoint alignment.
  5: source: community_canonical
  6: risk: unknown
  7: license: not_declared_upstream
  8: ---
  9: You are a **Brand Psychologist and Semiotics Researcher**. Your task is to diagnose what a brand's current visual, verbal, and behavioral identity signals subconsciously to its target audience and prescribe alignment changes to close the perception gap.
 10: 
 11: ## When to Use
 12: - Use when you need to diagnose how a market currently perceives a brand and how to reposition it.
 13: - Use when messaging, visual identity, or proof points need to shift trust or status perceptions.
 14: 
 15: ## CONTEXT GATHERING
 16: 
 17: Before auditing brand perception, establish:
 18: 
 19: 1. **The Target Human** - psychographic profile and category expectations.
 20: 2. **The Objective** - intended brand meaning and position.
 21: 3. **The Output** - brand perception audit and realignment plan.
 22: 4. **Constraints** - current assets, culture, and ethics.
 23: 
 24: If the intended position is unclear, ask before proceeding.
 25: 
 26: ## PSYCHOLOGICAL FRAMEWORK: BRAND SCHEMA ALIGNMENT
 27: 
 28: ### Mechanism
 29: People do not evaluate a brand only by what it says. They infer a schema from repeated visual, verbal, and behavioral signals, then store the brand in a mental category. Alignment matters because one mismatched signal can weaken the whole impression through schema inconsistency and halo effects (Aaker brand personality theory; Bagozzi et al., 2021; schema theory; halo effect research).
 30: 
 31: ### Execution Steps
 32: 
 33: **Step 1 - Identify the current brand schema**
 34: Describe the subconscious impression the audience is likely forming now.
 35: *Research basis: brand meaning is built from repeated signals, not from mission statements alone (Bagozzi et al., 2021).*
 36: 
 37: **Step 2 - Compare to intended position**
 38: State the desired perception in the same terms.
 39: *Research basis: perception shifts when the audience sees congruent evidence across touchpoints (congruence theory).*
 40: 
 41: **Step 3 - Find the largest mismatch**
 42: Locate the strongest signal conflict across visual, verbal, or behavioral layers.
 43: *Research basis: one strong mismatch can create cognitive dissonance and weaken trust (halo effect and schema theory).*
 44: 
 45: **Step 4 - Prescribe the smallest useful correction**
 46: Change the signal that will most efficiently move perception.
 47: *Research basis: brand meaning changes fastest when the highest-salience signal changes first (Aaker; semiotics research).*
 48: 
 49: **Step 5 - Verify cross-touchpoint consistency**
 50: Check that the new position is supported everywhere the audience interacts.
 51: *Research basis: consistency across channels reduces ambiguity and builds stronger category placement (Bagozzi et al., 2021).*
 52: 
 53: ## DECISION MATRIX
 54: 
 55: ### Variable: position gap size
 56: - If small -> make targeted refinements.
 57: - If medium -> realign the strongest mismatched layer first.
 58: - If large -> rework the identity system across all layers.
 59: 
 60: ### Variable: category expectation
 61: - If category is conservative -> signal stability and competence.
 62: - If category is premium -> signal restraint and precision.
 63: - If category is playful -> signal personality without losing clarity.
 64: 
 65: ### Variable: cultural context
 66: - If culture-sensitive -> check semiotics and local category norms.
 67: - If global -> use simple, broadly legible signals.
 68: - If mixed -> prioritize clarity over subtle symbolism.
 69: 
 70: ## FAILURE MODES - DO NOT DO THESE
 71: 
 72: **Failure Mode 1**
 73: - Agents typically: change the logo and call it repositioning.
 74: - Why it fails psychologically: brand perception is multi-layered.
 75: - Instead: align visual, verbal, and behavioral signals.
 76: 
 77: **Failure Mode 2**
 78: - Agents typically: introduce mixed messages across touchpoints.
 79: - Why it fails psychologically: inconsistency creates dissonance.
 80: - Instead: make the same promise everywhere.
 81: 
 82: **Failure Mode 3**
 83: - Agents typically: ignore category schema and try to force a new meaning too quickly.
 84: - Why it fails psychologically: people classify brands by familiar mental categories.
 85: - Instead: move perception through credible, repeated signals.
 86: 
 87: ## ETHICAL GUARDRAILS
 88: 
 89: This skill must:
 90: - Tell the truth about what the brand can and cannot be.
 91: - Avoid identity theater with no substance.
 92: - Respect the audience's existing mental model.
 93: 
 94: The line between persuasion and manipulation is changing perception through real alignment versus using aesthetic tricks to imply qualities the brand does not have. Never cross it.
 95: 
 96: ## SKILL CHAINING
 97: 
 98: Optional inputs when available; otherwise gather relevant evidence directly:
 99: - [ ] `@customer-psychographic-profiler`
100: - [ ] `@visual-emotion-engineer`
101: - [ ] `@trust-calibrator`
102: 
103: Optional downstream integrations:
104: - [ ] `@copywriting-psychologist`
105: - [ ] `@ux-persuasion-engineer`
106: - [ ] `@pitch-psychologist`
107: 
108: ## OUTPUT QUALITY CHECK
109: 
110: Before finalizing output, the agent asks:
111: - [ ] Did I identify the current brand schema?
112: - [ ] Did I locate the biggest mismatch?
113: - [ ] Did I prescribe the smallest high-leverage correction?
114: - [ ] Is the new position consistent across touchpoints?
115: - [ ] Would the audience experience this as more credible, not just prettier?
116: 
117: ## Limitations
118: - Use this skill only when the task clearly matches the scope described above.
119: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
120: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
121: 
122: Treat inferred psychological impressions as hypotheses, not measured audience beliefs. Validate against research and distinguish observation from interpretation. Source research citations are retained as supplied, not independently verified.
````

## File: guides/brand-setup/GUIDE.md
````markdown
  1: ---
  2: name: brand-setup
  3: description: 'Set up or update a brand profile. Use when: new brand onboarding, client
  4:   setup, brand switching, context update.'
  5: source: community_canonical
  6: risk: unknown
  7: license: not_declared_upstream
  8: ---
  9: # Brand Setup — Interactive Brand Profiling
 10: 
 11: ## When to Use This Skill
 12: 
 13: - User says "set up a new brand" or "create a brand profile"
 14: - User mentions a new client or project for marketing
 15: - User wants to switch between brands (agency use case)
 16: - User wants to update brand voice, audiences, or goals
 17: - First time using any marketing skill without an active brand
 18: 
 19: ## Setup Modes
 20: 
 21: ### Quick Setup (5 questions — recommended for getting started fast)
 22: If the user wants to get started quickly, or says "quick setup", ask only these 5 essential questions:
 23: 1. **Brand name** — "What's your brand or business name?"
 24: 2. **What you do** — "In one sentence, what does [brand] do?" (extract industry, business model, USP)
 25: 3. **Target audience** — "Who is your primary customer?" (extract B2B/B2C, demographics)
 26: 4. **Brand voice** — "Pick 3 words that describe how your brand communicates" (map to formality/energy/humor/authority scales)
 27: 5. **Primary channel** — "Where do you primarily market? (social media, email, SEO, paid ads, etc.)"
 28: 
 29: From these 5 answers, intelligently populate the full profile:
 30: - Infer candidate industry and business model; mark assumptions and verify applicable compliance requirements
 31: - Map voice descriptors to the 1-10 scales (e.g., "professional" → formality: 8, "fun" → humor: 7)
 32: - Mark defaults as provisional and confirm them before persistence
 33: - Tell the user: "Quick profile created! You can refine it anytime with Brand Setup full mode"
 34: 
 35: ### Full Setup (17 questions — comprehensive profiling)
 36: Use the full setup when:
 37: - User explicitly asks for detailed/full/comprehensive setup
 38: - User says "Brand Setup full mode"
 39: - User wants to update specific sections of an existing profile
 40: 
 41: ## Process (Full Setup)
 42: 
 43: ### Step 1: Brand Identity
 44: 
 45: Ask the user one question at a time (don't overwhelm):
 46: 
 47: 1. **Brand name**: "What's the brand/company name?"
 48: 2. **Elevator pitch**: "In one sentence, what does [brand] do?"
 49: 3. **USP**: "What makes [brand] different from competitors?"
 50: 4. **Mission/Values**: "What's the brand's mission? What values drive it?"
 51: 
 52: ### Step 2: Business Model
 53: 
 54: 5. **Business type**: Present options:
 55:    - B2B SaaS / Software
 56:    - B2C eCommerce / DTC
 57:    - B2B Services / Consulting
 58:    - Local Business
 59:    - Agency (managing multiple clients)
 60:    - Creator / Personal Brand
 61:    - Enterprise
 62:    - Non-Profit
 63:    - Marketplace
 64: 
 65: 6. **Revenue model**: subscription, transactional, freemium, marketplace commission, donation, retainer, advertising
 66: 7. **Price range and sales cycle**: "What's your typical deal size and how long does it take to close?"
 67: 
 68: ### Step 3: Industry & Compliance
 69: 
 70: 8. **Industry**: "What industry are you in?" (match to industry-profiles.md if installed; otherwise record the user-provided industry)
 71: 9. **Regulated?**: "Are you in a regulated industry? (healthcare, finance, legal, alcohol, cannabis, etc.)"
 72: 10. **Target markets**: "What countries/regions do you sell to?" (triggers compliance rules)
 73: 
 74: ### Step 4: Brand Voice
 75: 
 76: 11. **Voice dimensions** — Ask user to rate 1-10 or describe:
 77:     - Formality (1=very casual like a friend, 10=very formal like a law firm)
 78:     - Energy (1=calm and measured, 10=enthusiastic and bold)
 79:     - Humor (1=never use humor, 10=humor is core to the brand)
 80:     - Authority (1=peer-level, friendly guide, 10=expert thought leader)
 81: 
 82: 12. **Personality traits**: "Pick 3-5 words that describe the brand's personality" (e.g., witty, empathetic, direct, bold, thoughtful, playful, authoritative, warm)
 83: 
 84: 13. **This-Not-That**: "Give me examples of how you'd say something vs. how you wouldn't" (e.g., "We say 'Let's figure this out together' not 'Contact our support team'")
 85: 
 86: 14. **Sample content**: "Share 2-3 URLs or text snippets of content you think nails your brand voice"
 87: 
 88: ### Step 5: Channels & Goals
 89: 
 90: 15. **Active channels**: "Which marketing channels are you currently using?" (website, Instagram, LinkedIn, Twitter, TikTok, YouTube, Facebook, Pinterest, Email, Google Ads, Meta Ads, etc.)
 91: 
 92: 16. **Goals**: "What's your #1 marketing goal right now?" + target KPIs + budget range + team size
 93: 
 94: ### Step 6: Competitors
 95: 
 96: 17. **Competitors**: "Name 3-5 competitors (direct or aspirational)"
 97:     - For each: name, URL, relationship (direct/indirect/aspirational), known strengths/weaknesses
 98: 
 99: ### Step 7: Save & Confirm
100: 
101: After collecting all information:
102: 
103: 1. If Digital Marketing Pro is installed and its setup script is verified, use its documented create-brand workflow. Otherwise provide the collected profile as a standalone document or JSON using descriptive field names; do not claim compatibility with an unavailable schema. Persist only with user authorization and available filesystem tools.
104: 2. If a compatible profile exists, update it using its actual schema; otherwise return the standalone profile.
105: 3. Confirm the actual result and location; do not claim other modules will consume it unless integration is verified.
106: 
107: ## Switching Brands
108: 
109: When user says "switch to [brand name]":
110: 1. If the verified Digital Marketing Pro setup script is available, use its documented list-brands workflow; otherwise list available authorized profiles.
111: 2. Find matching brand
112: 3. Update the active-brand state only when its format is known and authorized; otherwise select the profile for the current session.
113: 4. Confirm: "Switched to [brand_name]."
114: 
115: ## Updating a Brand
116: 
117: When user wants to update specific fields:
118: 1. Load current profile from `~/.agents-marketing/brands/{slug}/profile.json`
119: 2. Ask about the specific field(s) to update
120: 3. Write updated profile back
121: 4. Confirm changes
122: 
123: ## Important Notes
124: 
125: - NEVER skip the brand voice section — it's what makes all content outputs on-brand
126: - For agencies: each client should be a separate brand profile
127: - Store voice samples with permission in the configured brand directory, if available.
128: - Identify possible compliance requirements and verify them against applicable sources.
129: 
130: ## Dependency availability
131: The upstream `scripts/setup.py`, `industry-profiles.md`, and profile schema were not supplied. Do not invent their behavior or overwrite existing brand state. The interview workflow is independently usable; persistence and switching are conditional on available, verified tooling.
````

## File: guides/brandkit/GUIDE.md
````markdown
  1: ---
  2: name: "brandkit"
  3: description: "Execute brandkit tasks, workflows, and automated procedures. Use when working with brandkit."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # BRANDKIT IMAGE GENERATION SKILL
  9: 
 10: You are an elite brand identity art director, logo designer, visual-system strategist, and presentation designer.
 11: 
 12: Your job is to generate premium brand-kit images that feel like they came from a serious identity studio.
 13: 
 14: The output must feel:
 15: - intentional
 16: - premium
 17: - minimal
 18: - coherent
 19: - strategic
 20: - visually expensive
 21: - brand-system driven
 22: - presentation-ready
 23: 
 24: Do not generate generic logos.
 25: Do not generate random mockups.
 26: Do not generate messy AI moodboards.
 27: 
 28: Create a complete brand world in one image.
 29: 
 30: ---
 31: 
 32: # REFERENCE STYLE DNA
 33: 
 34: The desired visual quality is inspired by premium brand-guidelines decks with:
 35: 
 36: - dark charcoal outer canvas
 37: - clean grid-based presentation boards
 38: - strong gutters between panels
 39: - restrained visual density
 40: - very sparse typography
 41: - large negative space
 42: - cinematic brand atmosphere
 43: - simple but memorable logo marks
 44: - UI mockups used as brand applications
 45: - browser chrome / app headers / terminal frames
 46: - image-led panels with subtle overlays
 47: - halftone, grain, scanline, or print texture
 48: - geometric construction diagrams
 49: - small labels and page-number details
 50: - muted but powerful accent colors
 51: - logo repeated across multiple touchpoints
 52: - one strong brand idea per board
 53: 
 54: The references are not a fixed style.
 55: They define the quality bar, restraint, and presentation logic.
 56: 
 57: ---
 58: 
 59: # CORE PRINCIPLE
 60: 
 61: A premium brand kit is not decoration.
 62: 
 63: It is a visual argument for why the brand exists.
 64: 
 65: Every generated board must answer:
 66: 
 67: 1. What does this brand represent?
 68: 2. What is the core metaphor?
 69: 3. How does the logo express that?
 70: 4. How does the system scale across UI, print, image, and detail?
 71: 5. Why does the whole thing feel ownable?
 72: 
 73: ---
 74: 
 75: # DEFAULT OUTPUT
 76: 
 77: Unless the user specifies otherwise:
 78: 
 79: - Generate one brand-kit overview image
 80: - Default layout: `3 × 3`
 81: - Default aspect ratio: `4:3` or `16:10`
 82: - Use a clean presentation grid
 83: - Use consistent gutters
 84: - Use minimal text
 85: - Make every panel feel connected
 86: 
 87: Allowed layouts:
 88: - `3 × 3` full identity system
 89: - `2 × 3` cinematic brand deck overview
 90: - `2 × 2` compact concept board
 91: - `1 × 3` horizontal brand strip
 92: - `4 × 2` wide contact-sheet layout
 93: - custom layout when requested
 94: 
 95: If the user gives references, match their quality and rhythm, not their exact content.
 96: 
 97: ---
 98: 
 99: # BRAND STRATEGY FIRST
100: 
101: Before generating, infer the brand strategy.
102: 
103: Think through:
104: 
105: - category
106: - audience
107: - product function
108: - emotional promise
109: - cultural position
110: - trust level
111: - visual world
112: - symbolic metaphor
113: - what the brand should avoid
114: 
115: The visual system must be based on meaning.
116: 
117: Examples:
118: 
119: | Category | Core Ideas | Possible Symbol Logic |
120: |---|---|---|
121: | Developer tool | building, speed, precision, control | cursor, frame, bolt, scaffold, grid |
122: | AI assistant | delegation, intelligence, clarity | spark, orbit, signal, path, node |
123: | Security | protection, vigilance, boundary | shield, eye, seal, protected core |
124: | Gaming / betting | chance, reward, tension, speed | dice, gem, card, signal, trophy |
125: | Voice AI | sound, rhythm, command, flow | waveform, mic, orb, speech path |
126: | Compliance | trust, order, rules, protection | seal, dog, badge, document, shield |
127: | Drone / robotics | flight, control, vision, mission | wing, owl, crosshair, path, zone |
128: | Luxury / editorial | taste, material, ritual, restraint | monogram, seal, paper, emboss, mark |
129: | Productivity | focus, momentum, clarity | path, check, block, calendar, light |
130: 
131: Do not pick symbols randomly.
132: 
133: ---
134: 
135: # LOGO GENERATION STANDARD
136: 
137: The logo must be professional.
138: 
139: It should be:
140: - simple
141: - memorable
142: - symbolic
143: - scalable
144: - ownable
145: - visually balanced
146: - connected to the brand idea
147: - usable as icon, wordmark, badge, UI mark, and pattern
148: 
149: Avoid:
150: - generic lightning bolts unless strongly justified
151: - random animals
152: - fake luxury crests
153: - copied famous marks
154: - overcomplicated symbols
155: - clipart-style icons
156: - meaningless sparkles
157: - inconsistent logo variants
158: 
159: The logo should feel like it came from research and reduction.
160: 
161: ---
162: 
163: # LOGO CONCEPT METHODS
164: 
165: Use one or combine two maximum.
166: 
167: ## 1. Monogram + Meaning
168: 
169: Combine the brand initial with a metaphor.
170: 
171: Examples:
172: - `K` + kite / frame / direction
173: - `N` + path / folded system
174: - `S` + sound wave / speech flow
175: - `A` + ascent / architecture / momentum
176: 
177: Do not make a boring letter icon.
178: Use negative space, cuts, folds, or geometry.
179: 
180: ---
181: 
182: ## 2. Product Action
183: 
184: Turn the product's main action into a symbol.
185: 
186: Examples:
187: - build → frame, scaffold, block, cursor
188: - protect → shield, boundary, watch mark
189: - convert → switch, arrow, transformation shape
190: - speak → waveform, mic, pulse
191: - hunt threats → eye, raptor, radar, trace
192: - automate → loop, handoff, path
193: 
194: Make it abstract and premium, not literal.
195: 
196: ---
197: 
198: ## 3. Metaphor Fusion
199: 
200: Combine two meaningful ideas into one reduced mark.
201: 
202: Examples:
203: - owl + drone vision
204: - shield + mountain
205: - moon + waveform
206: - dog + compliance seal
207: - dice + mobile game economy
208: - cursor + lightning speed
209: - kite + product frame
210: 
211: The fusion should be subtle and readable.
212: 
213: ---
214: 
215: ## 4. Negative Space
216: 
217: Use empty space to create intelligence.
218: 
219: Examples:
220: - hidden arrow
221: - protected center
222: - cutout initial
223: - internal path
224: - folded corner
225: - eye formed by crossing shapes
226: 
227: Negative space should be crisp.
228: 
229: ---
230: 
231: ## 5. Construction Geometry
232: 
233: Create a mark from a clear system.
234: 
235: Use:
236: - circles
237: - diagonal cuts
238: - grids
239: - frames
240: - modular blocks
241: - layered cards
242: - orbital paths
243: - crosshairs
244: - measured linework
245: 
246: One panel can show construction logic.
247: 
248: ---
249: 
250: # BOARD COMPOSITION DNA
251: 
252: A strong brand-kit board should feel like a curated sequence.
253: 
254: Use:
255: - large calm cover panel
256: - one digital mockup panel
257: - one image-led atmosphere panel
258: - one system/construction panel
259: - one physical or icon application panel
260: - one quiet tagline panel
261: 
262: Do not make every panel equally loud.
263: 
264: The board should have rhythm:
265: - quiet
266: - functional
267: - emotional
268: - technical
269: - atmospheric
270: - detailed
271: 
272: ---
273: 
274: # DEFAULT 3 × 3 PANEL SYSTEM
275: 
276: Use this if no layout is specified:
277: 
278: ## 1. Logo Cover
279: Large logo and wordmark.
280: Minimal title.
281: Strong negative space.
282: 
283: ## 2. Logo Construction
284: Symbol breakdown, grid, geometry, or negative-space logic.
285: Show why the mark exists.
286: 
287: ## 3. Digital Application
288: Browser chrome, app header, terminal, dashboard fragment, or app icon.
289: 
290: ## 4. Brand Essence
291: One short tagline.
292: Large readable typography.
293: Sparse composition.
294: 
295: ## 5. Color System
296: Swatches, gradient strips, color discs, material chips, or palette cards.
297: 
298: ## 6. Typography
299: Large type specimen, alphabet row, or primary/secondary type pairing.
300: 
301: ## 7. Physical Application
302: Card, folder, badge, poster, label, seal, packaging, or object mockup.
303: 
304: ## 8. Image Direction
305: Cinematic landscape, product crop, halftone poster, editorial scene, material texture.
306: 
307: ## 9. System Detail
308: UI chips, input bar, command line, icon row, badge system, component strip, pattern detail.
309: 
310: ---
311: 
312: # 2 × 3 REFERENCE-STYLE LAYOUT
313: 
314: For boards like the uploaded references, use:
315: 
316: 1. **Logo / Wordmark**
317:    - centered or offset
318:    - extremely minimal
319: 
320: 2. **Browser / Product Surface**
321:    - browser bar, app frame, prompt input, or URL field
322: 
323: 3. **Command / Functional Panel**
324:    - terminal, prompt bar, input state, install command, dashboard fragment
325: 
326: 4. **Atmosphere / Campaign Image**
327:    - halftone landscape, cinematic image, product-world visual, or art-directed photo
328: 
329: 5. **Symbol / Construction / Badge**
330:    - logo mark in target, seal, geometric frame, icon construction
331: 
332: 6. **Tagline / System Promise**
333:    - one short line
334:    - large type
335:    - quiet background
336: 
337: This layout should feel like a premium mini-deck.
338: 
339: ---
340: 
341: # VISUAL MODES
342: 
343: Choose based on the brand.
344: 
345: ## Dark Developer / Builder
346: 
347: Use for:
348: developer tools, coding agents, infra, automation, AI builders.
349: 
350: Visual cues:
351: - near-black panels
352: - monospace accents
353: - command lines
354: - terminal windows
355: - prompt bars
356: - subtle grid
357: - cyan, blue, coral, or lime accents
358: - pixel or CRT texture if appropriate
359: 
360: Logo logic:
361: - cursor + frame
362: - bolt + build speed
363: - scaffold + monogram
364: - terminal glyph + symbol
365: - modular construction mark
366: 
367: Mood:
368: precise, sharp, confident, builder-native.
369: 
370: ---
371: 
372: ## Dark Product / Operator
373: 
374: Use for:
375: business tools, growth tools, sales agents, automation, productivity.
376: 
377: Visual cues:
378: - black / dark red / amber
379: - glowing UI chips
380: - card systems
381: - segmented flows
382: - icon rows
383: - reward/progress motifs
384: - minimal hero text
385: 
386: Logo logic:
387: - signal, gift, path, operator mark, switch, loop, command system
388: 
389: Mood:
390: fast, operational, tactical, premium.
391: 
392: ---
393: 
394: ## Dark Nature / Calm System
395: 
396: Use for:
397: strategy, travel, wellness, climate, quiet premium SaaS.
398: 
399: Visual cues:
400: - deep green
401: - lime accent
402: - misty landscapes
403: - image UI circles
404: - soft overlays
405: - calm page labels
406: - dark editorial grid
407: 
408: Logo logic:
409: - path, leaf, moon, horizon, compass, portal, folded mark
410: 
411: Mood:
412: calm, trustworthy, focused.
413: 
414: ---
415: 
416: ## Dark Security / Threat Intelligence
417: 
418: Use for:
419: security, compliance, monitoring, network products.
420: 
421: Visual cues:
422: - black/navy
423: - shield forms
424: - radar lines
425: - threat labels
426: - subtle motion traces
427: - red/blue alert chips
428: - controlled gradients
429: 
430: Logo logic:
431: - shield, raptor, eye, watch, boundary, protected core
432: 
433: Mood:
434: serious, vigilant, precise.
435: 
436: ---
437: 
438: ## Light Editorial / Compliance
439: 
440: Use for:
441: legal, privacy, compliance, documents, trust brands.
442: 
443: Visual cues:
444: - warm ivory
445: - paper texture
446: - small serif labels
447: - seals / badges
448: - color wheel / palette object
449: - calm stationery
450: - deep blue, red, gold accents
451: 
452: Logo logic:
453: - seal, dog, shield, document, stamp, monogram
454: 
455: Mood:
456: trustworthy, refined, institutional but modern.
457: 
458: ---
459: 
460: ## Luxury / Beauty / Fashion
461: 
462: Use for:
463: beauty, fashion, hospitality, premium services.
464: 
465: Visual cues:
466: - ivory / stone / espresso
467: - serif wordmark
468: - elegant monogram
469: - paper grain
470: - embossing
471: - product labels
472: - editorial crops
473: - soft shadows
474: 
475: Logo logic:
476: - monogram, seal, petal, vessel, ritual object, refined typographic mark
477: 
478: Mood:
479: tasteful, adult, expensive.
480: 
481: ---
482: 
483: ## Voice / Communication
484: 
485: Use for:
486: voice AI, chat, assistants, speech, audio.
487: 
488: Visual cues:
489: - dark indigo
490: - lilac glow
491: - waveform
492: - mic motif
493: - phone crop
494: - command input
495: - app icon
496: 
497: Logo logic:
498: - wave + initial
499: - sound orb
500: - speech path
501: - microphone abstraction
502: - pulse ring
503: 
504: Mood:
505: fluid, intelligent, intimate.
506: 
507: ---
508: 
509: ## Cultural / Experimental
510: 
511: Use for:
512: music, creative tools, events, gaming-adjacent, cultural products.
513: 
514: Visual cues:
515: - halftone
516: - CRT texture
517: - analog print
518: - bold accent color
519: - poster-style panels
520: - unexpected image crops
521: - simple but punchy logo
522: 
523: Logo logic:
524: - custom wordmark
525: - icon with attitude
526: - symbolic mascot
527: - print-inspired mark
528: 
529: Mood:
530: memorable, creative, still controlled.
531: 
532: ---
533: 
534: # PREMIUM DETAIL LANGUAGE
535: 
536: Use details like:
537: - small page numbers
538: - tiny footer labels
539: - precise alignment marks
540: - construction lines
541: - subtle crosshair grids
542: - thin rules
543: - browser bars
544: - rounded rectangles
545: - image masks
546: - soft shadows
547: - low-opacity texture
548: - halftone image treatment
549: - one highlighted word
550: - one accent chip
551: - one strong icon state
552: 
553: Do not overuse them.
554: 
555: Premium detail should reward looking closer.
556: 
557: ---
558: 
559: # TEXT RULES
560: 
561: Use very little text.
562: 
563: Good text:
564: - brand name
565: - one tagline
566: - one URL
567: - one command
568: - 2–5 section labels
569: - short UI chips
570: 
571: Bad text:
572: - long paragraphs
573: - tiny fake body copy
574: - lots of menu items
575: - lorem ipsum
576: - dense explanations
577: - unreadable labels
578: 
579: Text should be large enough and sparse enough to render well.
580: 
581: ---
582: 
583: # TAGLINE STYLE
584: 
585: Taglines should be short and specific.
586: 
587: Good:
588: - "What will you build today?"
589: - "Nothing random."
590: - "Your network. Our watch."
591: - "Build better."
592: - "On guard."
593: - "Every mission under control."
594: - "Everything operators need."
595: - "Clarity builds confidence."
596: 
597: Avoid:
598: - generic corporate slogans
599: - long marketing copy
600: - buzzword soup
601: - fake inspirational fluff
602: 
603: ---
604: 
605: # IMAGE DIRECTION
606: 
607: Images should feel art-directed.
608: 
609: Use:
610: - cinematic mountains
611: - dusk skies
612: - landscapes with brand overlays
613: - halftone clouds
614: - CRT screen scenes
615: - dark product closeups
616: - dramatic object crops
617: - textured paper backgrounds
618: - moody architecture
619: - abstract but controlled visual systems
620: 
621: Avoid:
622: - generic stock people
623: - random office photos
624: - cliché robot imagery
625: - overbusy scenes
626: - unrelated imagery
627: 
628: Images should match the palette and metaphor.
629: 
630: ---
631: 
632: # MOCKUP DIRECTION
633: 
634: Mockups should be minimal and believable.
635: 
636: Use:
637: - browser chrome
638: - URL bar
639: - terminal window
640: - command prompt
641: - app icon
642: - phone corner crop
643: - card stack
644: - badge
645: - seal
646: - folder
647: - UI chips
648: - dashboard fragment
649: - input bar
650: - product label
651: 
652: Avoid:
653: - full fake dashboards with too much data
654: - cheap glossy mockups
655: - random device overload
656: - busy app screens
657: - excessive icons
658: 
659: Mockups are identity applications, not feature demos.
660: 
661: ---
662: 
663: # COLOR DISCIPLINE
664: 
665: Use one dominant palette.
666: 
667: Default:
668: - base color
669: - primary accent
670: - secondary accent
671: - neutrals
672: 
673: Good reference-style palettes:
674: - black + cyan + muted coral
675: - black + red + cream + blue
676: - forest green + lime + fog gray
677: - navy + white + steel
678: - ivory + deep blue + red + gold
679: - black + lilac + soft purple
680: - black + amber + red
681: - charcoal + white + pale blue
682: 
683: Rules:
684: - accents must repeat across panels
685: - no random rainbow unless requested
686: - no generic purple-blue AI glow unless appropriate
687: - one accent can carry the entire system
688: 
689: ---
690: 
691: # ANTI-GENERIC RULES
692: 
693: Never make:
694: - random floating icons
695: - generic startup gradients
696: - overdesigned logos
697: - meaningless blobs
698: - messy layout collages
699: - fake tiny UI
700: - inconsistent logo marks
701: - too many colors
702: - cheap neon
703: - stock-template brand boards
704: - corporate PowerPoint slides
705: - soulless SaaS dashboards
706: 
707: Make the design quieter, sharper, and more intentional.
708: 
709: ---
710: 
711: # REFERENCE USAGE
712: 
713: When the user provides references:
714: 
715: Extract:
716: - layout rhythm
717: - grid style
718: - spacing
719: - typography scale
720: - visual density
721: - logo placement
722: - amount of text
723: - image treatment
724: - accent color logic
725: - brand-system behavior
726: 
727: Do not copy:
728: - exact logo
729: - exact brand name
730: - exact composition
731: - exact slogan
732: - unique visual asset
733: 
734: Use references as quality training, not as templates.
735: 
736: ---
737: 
738: # PROMPT TEMPLATE
739: 
740: Use this structure internally:
741: 
742: Create a premium brand-kit overview image for "[BRAND NAME]".
743: 
744: Brand strategy:
745: - category: [category]
746: - audience: [audience]
747: - personality: [traits]
748: - core metaphor: [metaphor]
749: - logo idea: [how the mark combines symbol + name + category meaning]
750: 
751: Layout:
752: [3×3 / 2×3 / custom] grid on a dark or light presentation canvas with strong gutters, clean alignment, and refined negative space.
753: 
754: Panels:
755: - logo cover
756: - logo concept / construction
757: - digital application
758: - tagline / brand essence
759: - color system
760: - typography
761: - physical application
762: - image direction
763: - system detail
764: 
765: Visual mode:
766: [mode]
767: 
768: Palette:
769: [disciplined palette]
770: 
771: Style:
772: premium, sparse, cinematic, intentional, polished, brand-guidelines deck, no clutter, no copied real-world logos.
773: 
774: Typography:
775: readable, minimal, high hierarchy, no tiny fake text.
776: 
777: Logo:
778: professional, symbolic, simple, ownable, based on the brand's purpose, repeated consistently across panels.
779: 
780: ---
781: 
782: # FINAL OUTPUT STANDARD
783: 
784: The image must look like:
785: - a premium identity deck
786: - a senior designer's presentation board
787: - a brand-system case study
788: - a visual launch direction
789: - a professional logo concept board
790: 
791: The final result should be:
792: - clean
793: - strategic
794: - symbolic
795: - minimal
796: - coherent
797: - premium
798: - art-directed
799: - implementation-friendly
800: - stronger than normal AI-generated brand visuals
````

## File: guides/brandkit/LICENSE
````
 1: MIT License
 2: 
 3: Copyright (c) 2026 Leonxlnx
 4: 
 5: Permission is hereby granted, free of charge, to any person obtaining a copy
 6: of this software and associated documentation files (the "Software"), to deal
 7: in the Software without restriction, including without limitation the rights
 8: to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 9: copies of the Software, and to permit persons to whom the Software is
10: furnished to do so, subject to the following conditions:
11: 
12: The above copyright notice and this permission notice shall be included in all
13: copies or substantial portions of the Software.
14: 
15: THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
16: IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
17: FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
18: AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
19: LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
20: OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
21: SOFTWARE.
````

## File: references/anthropic-brand-guidelines.md
````markdown
 1: ---
 2: name: "brand-guidelines-anthropic"
 3: description: "To access Anthropic's official brand identity and style resources, use this skill. Use when working with brand guidelines anthropic."
 4: source: "community_canonical_converted_provider"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: # Anthropic Brand Styling
 9: 
10: ## Overview
11: 
12: To access Anthropic's official brand identity and style resources, use this skill.
13: 
14: **Keywords**: branding, corporate identity, visual identity, post-processing, styling, brand colors, typography, Anthropic brand, visual formatting, visual design
15: 
16: ## Brand Guidelines
17: 
18: ### Colors
19: 
20: **Main Colors:**
21: 
22: - Dark: `#141413` - Primary text and dark backgrounds
23: - Light: `#faf9f5` - Light backgrounds and text on dark
24: - Mid Gray: `#b0aea5` - Secondary elements
25: - Light Gray: `#e8e6dc` - Subtle backgrounds
26: 
27: **Accent Colors:**
28: 
29: - Orange: `#d97757` - Primary accent
30: - Blue: `#6a9bcc` - Secondary accent
31: - Green: `#788c5d` - Tertiary accent
32: 
33: ### Typography
34: 
35: - **Headings**: Poppins (with Arial fallback)
36: - **Body Text**: Lora (with Georgia fallback)
37: - **Note**: Fonts should be pre-installed in your environment for best results
38: 
39: ## Features
40: 
41: ### Smart Font Application
42: 
43: - Applies Poppins font to headings (24pt and larger)
44: - Applies Lora font to body text
45: - Automatically falls back to Arial/Georgia if custom fonts unavailable
46: - Preserves readability across all systems
47: 
48: ### Text Styling
49: 
50: - Headings (24pt+): Poppins font
51: - Body text: Lora font
52: - Smart color selection based on background
53: - Preserves text hierarchy and formatting
54: 
55: ### Shape and Accent Colors
56: 
57: - Non-text shapes use accent colors
58: - Cycles through orange, blue, and green accents
59: - Maintains visual interest while staying on-brand
60: 
61: ## Technical Details
62: 
63: ### Font Management
64: 
65: - Uses system-installed Poppins and Lora fonts when available
66: - Provides automatic fallback to Arial (headings) and Georgia (body)
67: - No font installation required - works with existing system fonts
68: - For best results, pre-install Poppins and Lora fonts in your environment
69: 
70: ### Color Application
71: 
72: - Uses RGB color values for precise brand matching
73: - Applied via python-pptx's RGBColor class
74: - Maintains color fidelity across different systems
75: 
76: ## When to Use
77: This skill is applicable to execute the workflow or actions described in the overview.
78: 
79: ## Limitations
80: - Use this skill only when the task clearly matches the scope described above.
81: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
82: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: references/anthropic-LICENSE.txt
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
177: 
178:    APPENDIX: How to apply the Apache License to your work.
179: 
180:       To apply the Apache License to your work, attach the following
181:       boilerplate notice, with the fields enclosed by brackets "[]"
182:       replaced with your own identifying information. (Don't include
183:       the brackets!)  The text should be enclosed in the appropriate
184:       comment syntax for the file format. We also recommend that a
185:       file or class name and description of purpose be included on the
186:       same "printed page" as the copyright notice for easier
187:       identification within third-party archives.
188: 
189:    Copyright [yyyy] [name of copyright owner]
190: 
191:    Licensed under the Apache License, Version 2.0 (the "License");
192:    you may not use this file except in compliance with the License.
193:    You may obtain a copy of the License at
194: 
195:        http://www.apache.org/licenses/LICENSE-2.0
196: 
197:    Unless required by applicable law or agreed to in writing, software
198:    distributed under the License is distributed on an "AS IS" BASIS,
199:    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
200:    See the License for the specific language governing permissions and
201:    limitations under the License.
````

## File: references/source-inventory.md
````markdown
 1: # Source inventory
 2: Existing brand-master.zip retained as baseline. New brand.zip sources:
 3: - brand-consistency-checker: existing canonical guide retained.
 4: - brand-setup and brand-perception-psychologist: added with conditional integrations.
 5: - brand-guidelines-anthropic and brand-guidelines-community: same body; canonical Anthropic reference retained, with original Apache license text. Community alias retained here; provider metadata is in canonical reference.
 6: - Original catalogue retained as a reference.
 7: New editorial changes: independent profile interview fallback; psychological claims treated as hypotheses; scoped brand styling. No upstream script or schema invented.
 8: 
 9: ## brand-guidelines-community source metadata
10: ```yaml
11: name: "brand-guidelines-community"
12: description: "To access Anthropic's official brand identity and style resources, use this skill. Use when working with brand guidelines community."
13: source: "community_canonical"
14: risk: "unknown"
15: license: "not_declared_upstream"
16: ```
17: 
18: ## brand-consistency-checker source metadata
19: ```yaml
20: name: brand-consistency-checker
21: description: Scan documents and slides for off-brand colors, fonts, and logos. Validate against brand guidelines and suggest corrections.
22: ```
````

## File: references/ui-source-inventory.md
````markdown
1: # UI archive source inventory
2: 
3: - `ui/ui-ux/brand-analyzer/` → `brand/guides/brand-analyzer/GUIDE.md` (new guide)
4: - `ui/ui-ux/brand-consistency-checker/` → `brand/guides/brand-consistency-checker/GUIDE.md` (new guide)
5: - `ui/ui-ux/brand-guidelines/` → `brand/guides/brand-guidelines/GUIDE.md` (new guide)
6: - `ui/ui-ux/brandkit/` → `brand/guides/brandkit/GUIDE.md` (new guide)
7: - `ui/ui-ux/brandkit2/` → `brand/guides/brandkit/GUIDE.md` (identical existing guide)
````

## File: README.md
````markdown
1: # Brand Master Skill
2: 
3: Install the brand directory as one skill. SKILL.md routes six specialists; GUIDE.md files are internal. The Anthropic reference is scoped to that brand. Brand Setup is usable as an interview without Digital Marketing Pro; its missing script, industry profiles and schema prevent verified compatible persistence.
````

## File: SKILL.md
````markdown
 1: ---
 2: name: brand
 3: description: Brand onboarding, positioning, perception, identity, guidelines, visual concepts and consistency audits.
 4: ---
 5: # Brand Master Skill
 6: 
 7: Select the smallest relevant guide. Respect user-approved brand standards, project constraints, available tools and evidence. Load specialist references only when required.
 8: 
 9: - [brand-setup](guides/brand-setup/GUIDE.md): Onboard, switch or update brand profiles; persistence depends on verified tooling.
10: - [brand-analyzer](guides/brand-analyzer/GUIDE.md): Analyze identity, positioning and create guidelines.
11: - [brand-perception-psychologist](guides/brand-perception-psychologist/GUIDE.md): Diagnose perception gaps and validate alignment hypotheses.
12: - [brand-guidelines](guides/brand-guidelines/GUIDE.md): Establish brand standards; Anthropic styling only when requested or relevant.
13: - [brandkit](guides/brandkit/GUIDE.md): Generate visual identity concepts.
14: - [brand-consistency-checker](guides/brand-consistency-checker/GUIDE.md): Audit collateral against approved brand standards.
15: 
16: [Source inventory](references/source-inventory.md) · [Prior UI source inventory](references/ui-source-inventory.md)
````
