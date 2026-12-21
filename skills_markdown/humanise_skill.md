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
avoid-ai-writing/
  SKILL.md
references/
  ai-writing-detection.md
  communication-patterns.md
  content-patterns.md
  evals.md
  filler-patterns.md
  full-example.md
  language-patterns.md
  style-patterns.md
  wikipedia-digest.md
ai-writing-detection.md
SKILL.md
````

# Files

## File: avoid-ai-writing/SKILL.md
````markdown
 1: ---
 2: name: avoid-ai-writing
 3: description: "Audit and rewrite content to remove 21 categories of AI writing patterns with a 43-entry replacement table"
 4: risk: none
 5: source: https://github.com/conorbronsdon/avoid-ai-writing
 6: date_added: "2026-03-06"
 7: ---
 8: 
 9: # Avoid AI Writing — Audit & Rewrite
10: 
11: Detects and fixes AI writing patterns ("AI-isms") that make text sound machine-generated. Covers 21 pattern categories with a 43-entry word/phrase replacement table that maps each flagged term to a specific, plainer alternative.
12: 
13: ## When to Use This Skill
14: 
15: - When asked to "remove AI-isms," "clean up AI writing," or "make this sound less like AI"
16: - After drafting content with AI and before publishing
17: - When editing any text that sounds like it was generated rather than written
18: - When auditing documentation, blog posts, marketing copy, or internal communications for AI tells
19: 
20: ## What It Detects
21: 
22: **21 pattern categories:** formatting issues (em dashes, bold overuse, emoji headers, bullet-heavy sections), sentence structure problems (hedging, hollow intensifiers, rule of three), word/phrase replacements (43 entries like leverage→use, utilize→use, robust→reliable), template phrases, transition phrases, structural issues, significance inflation, copula avoidance, synonym cycling, vague attributions, filler phrases, generic conclusions, chatbot artifacts, notability name-dropping, superficial -ing analyses, promotional language, formulaic challenges, false ranges, inline-header lists, title case headings, and cutoff disclaimers.
23: 
24: ## Example
25: 
26: **Prompt:**
27: ```
28: Audit this for AI writing patterns:
29: 
30: "In today's rapidly evolving AI landscape, developers are embarking on a pivotal journey to leverage cutting-edge tools that streamline their workflows. Moreover, these robust solutions serve as a testament to the industry's commitment to fostering seamless experiences."
31: ```
32: 
33: **Output:** The skill returns four sections:
34: 1. **Issues found** — every AI-ism quoted (landscape, embarking, pivotal, leverage, cutting-edge, streamline, robust, serves as, testament to, fostering, seamless, Moreover, In today's rapidly evolving...)
35: 2. **Rewritten version** — "Developers are starting to use newer AI tools to simplify their work. These tools are reliable, and they're making development less painful."
36: 3. **What changed** — summary of edits
37: 4. **Second-pass audit** — re-reads the rewrite to catch any surviving tells
38: 
39: ## Limitations
40: 
41: - Does not detect AI-generated code, only prose
42: - Pattern matching is guideline-based, not absolute — some flagged words are fine in context
43: - The replacement table suggests alternatives but the best choice depends on context
44: - Cannot verify factual claims or find real citations to replace vague attributions
````

## File: references/ai-writing-detection.md
````markdown
  1: # AI Writing Detection
  2: 
  3: Words, phrases, and punctuation patterns commonly associated with AI-generated text. Avoid these to ensure writing sounds natural and human.
  4: 
  5: Sources: Grammarly (2025), Microsoft 365 Life Hacks (2025), GPTHuman (2025), Walter Writes (2025), Textero (2025), Plagiarism Today (2025), Rolling Stone (2025), MDPI Blog (2025)
  6: 
  7: ---
  8: 
  9: ## Contents
 10: - Em Dashes: The Primary AI Tell
 11: - Overused Verbs
 12: - Overused Adjectives
 13: - Overused Transitions and Connectors
 14: - Phrases That Signal AI Writing (Opening Phrases, Transitional Phrases, Concluding Phrases, Structural Patterns)
 15: - Filler Words and Empty Intensifiers
 16: - Academic-Specific AI Tells
 17: - How to Self-Check
 18: 
 19: ## Em Dashes: The Primary AI Tell
 20: 
 21: **The em dash (—) has become one of the most reliable markers of AI-generated content.**
 22: 
 23: Em dashes are longer than hyphens (-) and are used for emphasis, interruptions, or parenthetical information. While they have legitimate uses in writing, AI models drastically overuse them.
 24: 
 25: ### Why Em Dashes Signal AI Writing
 26: - AI models were trained on edited books, academic papers, and style guides where em dashes appear frequently
 27: - AI uses em dashes as a shortcut for sentence variety instead of commas, colons, or parentheses
 28: - Most human writers rarely use em dashes because they don't exist as a standard keyboard key
 29: - The overuse is so consistent that it has become the unofficial signature of ChatGPT writing
 30: 
 31: ### What To Do Instead
 32: | Instead of | Use |
 33: |------------|-----|
 34: | The results—which were surprising—showed... | The results, which were surprising, showed... |
 35: | This approach—unlike traditional methods—allows... | This approach, unlike traditional methods, allows... |
 36: | The study found—as expected—that... | The study found, as expected, that... |
 37: | Communication skills—both written and verbal—are essential | Communication skills (both written and verbal) are essential |
 38: 
 39: ### Guidelines
 40: - Use commas for most parenthetical information
 41: - Use colons to introduce explanations or lists
 42: - Use parentheses for supplementary information
 43: - Reserve em dashes for rare, deliberate emphasis only
 44: - If you find yourself using more than one em dash per page, revise
 45: 
 46: ---
 47: 
 48: ## Overused Verbs
 49: 
 50: | Avoid | Use Instead |
 51: |-------|-------------|
 52: | delve (into) | explore, examine, investigate, look at |
 53: | leverage | use, apply, draw on |
 54: | optimise | improve, refine, enhance |
 55: | utilise | use |
 56: | facilitate | help, enable, support |
 57: | foster | encourage, support, develop, nurture |
 58: | bolster | strengthen, support, reinforce |
 59: | underscore | emphasise, highlight, stress |
 60: | unveil | reveal, show, introduce, present |
 61: | navigate | manage, handle, work through |
 62: | streamline | simplify, make more efficient |
 63: | enhance | improve, strengthen |
 64: | endeavour | try, attempt, effort |
 65: | ascertain | find out, determine, establish |
 66: | elucidate | explain, clarify, make clear |
 67: 
 68: ---
 69: 
 70: ## Overused Adjectives
 71: 
 72: | Avoid | Use Instead |
 73: |-------|-------------|
 74: | robust | strong, reliable, thorough, solid |
 75: | comprehensive | complete, thorough, full, detailed |
 76: | pivotal | key, critical, central, important |
 77: | crucial | important, key, essential, critical |
 78: | vital | important, essential, necessary |
 79: | transformative | significant, important, major |
 80: | cutting-edge | new, advanced, recent, modern |
 81: | groundbreaking | new, original, significant |
 82: | innovative | new, original, creative |
 83: | seamless | smooth, easy, effortless |
 84: | intricate | complex, detailed, complicated |
 85: | nuanced | subtle, complex, detailed |
 86: | multifaceted | complex, varied, diverse |
 87: | holistic | complete, whole, comprehensive |
 88: 
 89: ---
 90: 
 91: ## Overused Transitions and Connectors
 92: 
 93: | Avoid | Use Instead |
 94: |-------|-------------|
 95: | furthermore | also, in addition, and |
 96: | moreover | also, and, besides |
 97: | notwithstanding | despite, even so, still |
 98: | that being said | however, but, still |
 99: | at its core | essentially, fundamentally, basically |
100: | to put it simply | in short, simply put |
101: | it is worth noting that | note that, importantly |
102: | in the realm of | in, within, regarding |
103: | in the landscape of | in, within |
104: | in today's [anything] | currently, now, today |
105: 
106: ---
107: 
108: ## Phrases That Signal AI Writing
109: 
110: ### Opening Phrases to Avoid
111: - "In today's fast-paced world..."
112: - "In today's digital age..."
113: - "In an era of..."
114: - "In the ever-evolving landscape of..."
115: - "In the realm of..."
116: - "It's important to note that..."
117: - "Let's delve into..."
118: - "Imagine a world where..."
119: 
120: ### Transitional Phrases to Avoid
121: - "That being said..."
122: - "With that in mind..."
123: - "It's worth mentioning that..."
124: - "At its core..."
125: - "To put it simply..."
126: - "In essence..."
127: - "This begs the question..."
128: 
129: ### Concluding Phrases to Avoid
130: - "In conclusion..."
131: - "To sum up..."
132: - "By [doing X], you can [achieve Y]..."
133: - "In the final analysis..."
134: - "All things considered..."
135: - "At the end of the day..."
136: 
137: ### Structural Patterns to Avoid
138: - "Whether you're a [X], [Y], or [Z]..." (listing three examples after "whether")
139: - "It's not just [X], it's also [Y]..."
140: - "Think of [X] as [elaborate metaphor]..."
141: - Starting sentences with "By" followed by a gerund: "By understanding X, you can Y..."
142: 
143: ---
144: 
145: ## Filler Words and Empty Intensifiers
146: 
147: These words often add nothing to meaning. Remove them or find specific alternatives:
148: 
149: - absolutely
150: - actually
151: - basically
152: - certainly
153: - clearly
154: - definitely
155: - essentially
156: - extremely
157: - fundamentally
158: - incredibly
159: - interestingly
160: - naturally
161: - obviously
162: - quite
163: - really
164: - significantly
165: - simply
166: - surely
167: - truly
168: - ultimately
169: - undoubtedly
170: - very
171: 
172: ---
173: 
174: ## Academic-Specific AI Tells
175: 
176: | Avoid | Use Instead |
177: |-------|-------------|
178: | shed light on | clarify, explain, reveal |
179: | pave the way for | enable, allow, make possible |
180: | a myriad of | many, numerous, various |
181: | a plethora of | many, numerous, several |
182: | paramount | very important, essential, critical |
183: | pertaining to | about, regarding, concerning |
184: | prior to | before |
185: | subsequent to | after |
186: | in light of | because of, given, considering |
187: | with respect to | about, regarding, for |
188: | in terms of | regarding, for, about |
189: | the fact that | that (or rewrite sentence) |
190: 
191: ---
192: 
193: ## How to Self-Check
194: 
195: 1. Read your text aloud. If phrases sound unnatural in speech, revise them
196: 2. Ask: "Would I say this in a conversation with a colleague?"
197: 3. Check for repetitive sentence structures
198: 4. Look for clusters of the words listed above
199: 5. Ensure varied sentence lengths (not all similar length)
200: 6. Verify each intensifier adds genuine meaning
````

## File: references/communication-patterns.md
````markdown
 1: # Communication Patterns (19-21)
 2: 
 3: Detailed reference for communication-level AI writing patterns. Read the compact summary table in SKILL.md first to identify which patterns apply, then consult this file for rewriting guidance.
 4: 
 5: ---
 6: 
 7: ## 19. Collaborative Communication Artifacts
 8: 
 9: **Words to watch:** I hope this helps, Of course!, Certainly!, You're absolutely right!, Would you like..., let me know, here is a...
10: 
11: **Problem:** Text meant as chatbot correspondence gets pasted as content.
12: 
13: **Before:**
14: > Here is an overview of the French Revolution. I hope this helps! Let me know if you'd like me to expand on any section.
15: 
16: **After:**
17: > The French Revolution began in 1789 when financial crisis and food shortages led to widespread unrest.
18: 
19: ---
20: 
21: ## 20. Knowledge-Cutoff Disclaimers and Source-Gap Speculation
22: 
23: **Words to watch:** as of [date], Up to my last training update, While specific details are limited/scarce..., not widely available/documented, in the provided/available sources, based on available information, likely exists, probably documented
24: 
25: **Problem:** Two related behaviours: (1) AI disclaimers about incomplete information get left in text; (2) RAG-enabled models speculate about undocumented information as if it probably exists somewhere - pairing hedges with "likely" or "probably" claims about sources that may not exist at all.
26: 
27: **Before (cutoff disclaimer):**
28: > While specific details about the company's founding are not extensively documented in readily available sources, it appears to have been established sometime in the 1990s.
29: 
30: **After:**
31: > The company was founded in 1994, according to its registration documents.
32: 
33: **Before (source-gap speculation):**
34: > While the full details are not available in the provided sources, documentation likely exists within the company's internal records confirming the 1994 founding date.
35: 
36: **After:**
37: > The company was founded in 1994.
38: 
39: ---
40: 
41: ## 21. Sycophantic/Servile Tone
42: 
43: **Problem:** Overly positive, people-pleasing language.
44: 
45: **Before:**
46: > Great question! You're absolutely right that this is a complex topic. That's an excellent point about the economic factors.
47: 
48: **After:**
49: > The economic factors you mentioned are relevant here.
50: 
51: ---
52: 
53: ## 27. Subject Lines Pasted into Content
54: 
55: **Problem:** Email-style subject lines or message headers get pasted directly into body text, typically when AI-generated email/message content is used without cleanup.
56: 
57: **Before:**
58: > Subject: Follow-up on Q3 Budget Discussion
59: >
60: > Hi team, I wanted to follow up on our earlier conversation about the Q3 budget allocations.
61: 
62: **After:**
63: > Hi team, I wanted to follow up on our earlier conversation about the Q3 budget allocations.
64: 
65: ---
66: 
67: ## 28. Placeholder Text and Templates
68: 
69: **Words to watch:** [Name], [Your Name], [Company], [Date], 2025-XX-XX, [Insert X here]
70: 
71: **Problem:** AI chatbots leave unfilled Mad Libs-style blanks, template markers, or malformed placeholder dates in generated text. These are dead giveaways of unreviewed AI output.
72: 
73: **Before:**
74: > Dear [Recipient Name], I am writing to express my interest in the [Position Title] role at [Company Name]. With my experience in [Relevant Field], I believe I would be a strong fit.
75: 
76: **After:**
77: > Dear Sarah, I am writing to express my interest in the Senior Analyst role at Acme Corp. With six years of experience in financial modelling, I believe I would be a strong fit.
````

## File: references/content-patterns.md
````markdown
 1: # Content Patterns (1-6)
 2: 
 3: Detailed reference for content-level AI writing patterns. Read the compact summary table in SKILL.md first to identify which patterns apply, then consult this file for rewriting guidance.
 4: 
 5: ---
 6: 
 7: ## 1. Undue Emphasis on Significance, Legacy, and Broader Trends
 8: 
 9: **Words to watch:** stands/serves as, is a testament/reminder, a vital/significant/crucial/pivotal/key role/moment, underscores/highlights its importance/significance, reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents/marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted
10: 
11: **Problem:** LLM writing puffs up importance by adding statements about how arbitrary aspects represent or contribute to a broader topic.
12: 
13: **Before:**
14: > The Statistical Institute of Catalonia was officially established in 1989, marking a pivotal moment in the evolution of regional statistics in Spain. This initiative was part of a broader movement across Spain to decentralize administrative functions and enhance regional governance.
15: 
16: **After:**
17: > The Statistical Institute of Catalonia was established in 1989 to collect and publish regional statistics independently from Spain's national statistics office.
18: 
19: ---
20: 
21: ## 2. Undue Emphasis on Notability and Media Coverage
22: 
23: **Words to watch:** independent coverage, local/regional/national media outlets, music/business/tech outlets, profiled in, written by a leading expert, active social media presence
24: 
25: **Problem:** LLMs hit readers over the head with claims of notability, often listing sources without context.
26: 
27: **Before:**
28: > Her views have been cited in The New York Times, BBC, Financial Times, and The Hindu. She maintains an active social media presence with over 500,000 followers.
29: 
30: **After:**
31: > In a 2024 New York Times interview, she argued that AI regulation should focus on outcomes rather than methods.
32: 
33: ---
34: 
35: ## 3. Superficial Analyses with -ing Endings
36: 
37: **Words to watch:** highlighting/underscoring/emphasizing..., ensuring..., reflecting/symbolizing..., contributing to..., cultivating/fostering..., encompassing..., showcasing..., valuable insights, align/resonate with
38: 
39: **Problem:** AI chatbots tack present participle ("-ing") phrases onto sentences to add fake depth.
40: 
41: **Before:**
42: > The temple's color palette of blue, green, and gold resonates with the region's natural beauty, symbolizing Texas bluebonnets, the Gulf of Mexico, and the diverse Texan landscapes, reflecting the community's deep connection to the land.
43: 
44: **After:**
45: > The temple uses blue, green, and gold colors. The architect said these were chosen to reference local bluebonnets and the Gulf coast.
46: 
47: **Sub-pattern: Claiming things "generated debate"**
48: 
49: AI chatbots also claim that topics or events prompted discussion, reflection, or debate - even when those discussions are not documented. Watch for: *generated debate*, *prompted broader reflection*, *shaped emerging policy discussions*, *raised philosophical questions about*, *sparked conversation around*.
50: 
51: **Before:**
52: > The phenomenon has generated debate about authenticity and consent. These works have shaped emerging policy discussions about ownership and dignity.
53: 
54: **After:**
55: > Critics have raised concerns about consent; regulators in the EU began reviewing related policy in 2024.
56: 
57: ---
58: 
59: ## 4. Promotional and Advertisement-like Language
60: 
61: **Words to watch:** boasts a, vibrant, rich (figurative), profound, enhancing its, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking (figurative), renowned, featuring, diverse array, breathtaking, must-visit, stunning
62: 
63: **Problem:** LLMs have serious problems keeping a neutral tone, especially for "cultural heritage" topics.
64: 
65: **Before:**
66: > Nestled within the breathtaking region of Gonder in Ethiopia, Alamata Raya Kobo stands as a vibrant town with a rich cultural heritage and stunning natural beauty.
67: 
68: **After:**
69: > Alamata Raya Kobo is a town in the Gonder region of Ethiopia, known for its weekly market and 18th-century church.
70: 
71: ---
72: 
73: ## 5. Vague Attributions and Weasel Words
74: 
75: **Words to watch:** Industry reports, Observers have cited, Experts argue, Some critics argue, several sources/publications (when few cited)
76: 
77: **Problem:** AI chatbots attribute opinions to vague authorities without specific sources.
78: 
79: **Before:**
80: > Due to its unique characteristics, the Haolai River is of interest to researchers and conservationists. Experts believe it plays a crucial role in the regional ecosystem.
81: 
82: **After:**
83: > The Haolai River supports several endemic fish species, according to a 2019 survey by the Chinese Academy of Sciences.
84: 
85: ---
86: 
87: ## 6. Outline-like "Challenges and Future Prospects" Sections
88: 
89: **Words to watch:** Despite its... faces several challenges..., Despite these challenges, Challenges and Legacy, Future Outlook
90: 
91: **Problem:** Many LLM-generated articles include formulaic "Challenges" sections.
92: 
93: **Before:**
94: > Despite its industrial prosperity, Korattur faces challenges typical of urban areas, including traffic congestion and water scarcity. Despite these challenges, with its strategic location and ongoing initiatives, Korattur continues to thrive as an integral part of Chennai's growth.
95: 
96: **After:**
97: > Traffic congestion increased after 2015 when three new IT parks opened. The municipal corporation began a stormwater drainage project in 2022 to address recurring floods.
````

## File: references/evals.md
````markdown
  1: # Humaniser Skill: Eval Test Suite
  2: 
  3: ## Section A: Trigger Tests (should activate)
  4: 
  5: These phrases should activate the humaniser skill.
  6: 
  7: | # | Input phrase | Expected verdict |
  8: |---|-------------|-----------------|
  9: | 1 | "Humanise this" | YES - direct trigger |
 10: | 2 | "Make this sound less AI" | YES - direct trigger |
 11: | 3 | "This reads like a robot wrote it" | YES - direct trigger |
 12: | 4 | "De-AI this text" | YES - direct trigger |
 13: | 5 | "Can you clean up this ChatGPT output?" | YES - paraphrased trigger |
 14: | 6 | "This sounds like it was written by an AI, fix it" | YES - paraphrased trigger |
 15: | 7 | "Make this more human" | YES - paraphrased trigger |
 16: | 8 | "Remove the AI slop from this" | YES - direct trigger |
 17: | 9 | "This draft is too formal and stilted, rewrite it" | YES - implied (stilted = AI patterns) |
 18: | 10 | "It sounds like a press release - can you give it a voice?" | YES - implied (soulless/AI tone) |
 19: 
 20: ---
 21: 
 22: ## Section B: Negative Trigger Tests (should NOT activate)
 23: 
 24: These phrases should NOT activate the humaniser skill.
 25: 
 26: | # | Input phrase | Expected verdict |
 27: |---|-------------|-----------------|
 28: | 1 | "Proofread this for grammar" | NO - grammar check only |
 29: | 2 | "Check my spelling" | NO - spell check only |
 30: | 3 | "Is this email too long?" | NO - structural question |
 31: | 4 | "Translate this to French" | NO - translation task |
 32: | 5 | "Summarise this article" | NO - summarisation task |
 33: | 6 | "Fix the typo in paragraph two" | NO - targeted edit, not humanising |
 34: | 7 | "Is this good?" | NO - evaluation request, not rewriting |
 35: 
 36: ---
 37: 
 38: ## Section C: Pattern Detection Test Cases
 39: 
 40: For each test paragraph, the known AI patterns are listed. A correct output must fix all flagged
 41: patterns and inject voice.
 42: 
 43: ---
 44: 
 45: ### C1: Content patterns
 46: 
 47: **Input:**
 48: 
 49: > The exhibition stands as a testament to the city's vibrant cultural heritage. It highlights the
 50: > community's enduring commitment to the arts, showcasing works that reflect a pivotal moment in the
 51: > region's history. Despite the challenges faced during the pandemic, the museum has emerged stronger,
 52: > with a future outlook that promises exciting new exhibitions. Experts argue that the collection
 53: > represents a new era of civic pride.
 54: 
 55: **Patterns flagged:**
 56: 
 57: - #1 Inflated significance: "stands as a testament", "pivotal moment"
 58: - #3 Superficial -ing analyses: "highlights", "showcasing", "reflecting"
 59: - #4 Promotional language: "vibrant cultural heritage", "enduring commitment"
 60: - #5 Vague attribution: "Experts argue"
 61: - #6 Formulaic challenges: "Despite the challenges faced...", "future outlook"
 62: 
 63: **Good output characteristics:**
 64: 
 65: - Removes "stands as", "testament", "vibrant", "pivotal"
 66: - Attributes claims specifically or cuts them
 67: - Drops the challenges/future outlook boilerplate
 68: - Has an actual opinion about the exhibition
 69: 
 70: ---
 71: 
 72: ### C2: Language and grammar patterns
 73: 
 74: **Input:**
 75: 
 76: > This platform not only enables seamless collaboration but also fosters a sense of belonging among
 77: > its users. It serves as a bridge between teams, offering a suite of tools that enhance productivity,
 78: > streamline workflows, and facilitate communication. Users can tap into a wealth of resources,
 79: > aligning their goals with the platform's comprehensive feature set.
 80: 
 81: **Patterns flagged:**
 82: 
 83: - #7 AI vocabulary: "seamless", "fosters", "enhance", "facilitate", "aligning", "comprehensive"
 84: - #8 Copula avoidance: "serves as", "offers"
 85: - #9 Negative parallelism: "not only...but also"
 86: - #10 Rule of three: "enhance productivity, streamline workflows, and facilitate communication"
 87: - #12 False range: "a suite of tools" (not a scale)
 88: 
 89: **Good output characteristics:**
 90: 
 91: - Concrete verbs replace abstract nominalisations
 92: - No "not only...but also"
 93: - Rule of three broken up or collapsed to one real claim
 94: - "serves as a bridge" rewritten to a direct statement
 95: 
 96: ---
 97: 
 98: ### C3: Style patterns
 99: 
100: **Input:**
101: 
102: > ## The Transformative Power Of Community Events
103: >
104: > **Key benefits:** Events bring people together.
105: > **Social impact:** Communities become stronger.
106: > **Future potential:** The possibilities are endless.
107: >
108: > These gatherings represent an exciting journey toward excellence - a new beginning for civic
109: > engagement.
110: 
111: **Patterns flagged:**
112: 
113: - #13 Em dash: "- a new beginning" used for dramatic effect
114: - #14 Boldface overuse: mechanical bolding of every list item
115: - #15 Inline-header lists: "**Key benefits:**", "**Social impact:**" etc.
116: - #16 Title Case: "The Transformative Power Of Community Events"
117: - #24 Generic positive conclusion: "journey toward excellence", "possibilities are endless"
118: 
119: **Good output characteristics:**
120: 
121: - Heading in sentence case
122: - List items written as prose or real bullet points without fake bold headers
123: - Em dash replaced or restructured
124: - Ending has a concrete takeaway, not a vague uplift
125: 
126: ---
127: 
128: ### C4: Communication patterns
129: 
130: **Input:**
131: 
132: > I hope this finds you well! Great question - I'd be happy to help. As of my last update in January
133: > 2024, the current approach involves reviewing [Name]'s proposal carefully. Let me know if you need
134: > anything else!
135: 
136: **Patterns flagged:**
137: 
138: - #19 Chat artifacts: "I hope this finds you well!", "Let me know if you need anything else!"
139: - #20 Knowledge-cutoff disclaimer: "As of my last update in January 2024"
140: - #21 Sycophantic tone: "Great question!", "I'd be happy to help"
141: - #28 Placeholder text: "[Name]"
142: 
143: **Good output characteristics:**
144: 
145: - Opens with the actual content
146: - No sycophancy openers
147: - Cuts the disclaimer or rewrites as a factual caveat
148: - Placeholder flagged and removed or labelled clearly
149: 
150: ---
151: 
152: ### C5: Filler and hedging patterns
153: 
154: **Input:**
155: 
156: > In order to fully understand this issue, it is important to note that the results could potentially
157: > possibly indicate a shift in consumer behaviour. Due to the fact that data collection was limited,
158: > we might have some effect on the overall outcome. At this point in time, the future looks bright,
159: > and this represents an exciting journey toward excellence.
160: 
161: **Patterns flagged:**
162: 
163: - #22 Filler phrases: "In order to", "Due to the fact that", "At this point in time", "it is
164:   important to note that"
165: - #23 Excessive hedging: "could potentially possibly", "might have some effect"
166: - #24 Generic positive conclusion: "future looks bright", "exciting journey toward excellence"
167: 
168: **Good output characteristics:**
169: 
170: - "In order to" → "To"
171: - "Due to the fact that" → "Because"
172: - "could potentially possibly indicate" → "suggest" or "point to"
173: - Ending replaced with a concrete statement or honest uncertainty
174: 
175: ---
176: 
177: ## Section D: Quality Scoring Rubric
178: 
179: Use this rubric to evaluate humaniser output quality. All five criteria must pass for a correct
180: output.
181: 
182: | Criterion | Pass | Fail |
183: |-----------|------|------|
184: | **Pattern removal** | All flagged patterns fixed | One or more flagged patterns remain unchanged |
185: | **Voice injection** | Has rhythm variation + at least one opinion or specific detail | Still reads like cleaned-up AI - neutral, even, flat |
186: | **Meaning preserved** | Core message intact | Meaning changed or key information dropped |
187: | **Over-editing** | Original tone and intent recognisable | Completely rewritten in a different voice |
188: | **Readability** | Sounds natural when read aloud | Sounds awkward, stilted, or overly casual |
189: 
190: ### Scoring
191: 
192: - **5/5 pass**: Correct output
193: - **4/5 pass**: Acceptable - note the failed criterion
194: - **3/5 or below**: Needs revision - return to the relevant pattern reference files
195: 
196: ---
197: 
198: ## Maintenance
199: 
200: - Add new test cases when new AI patterns are identified
201: - Update Section A triggers if new activation phrases are observed in practice
202: - Re-run Section C tests after any changes to pattern reference files
````

## File: references/filler-patterns.md
````markdown
 1: # Filler and Hedging Patterns (22-24)
 2: 
 3: Detailed reference for filler and hedging AI writing patterns. Read the compact summary table in SKILL.md first to identify which patterns apply, then consult this file for rewriting guidance.
 4: 
 5: ---
 6: 
 7: ## 22. Filler Phrases
 8: 
 9: **Before -> After:**
10: 
11: - "In order to achieve this goal" -> "To achieve this"
12: - "Due to the fact that it was raining" -> "Because it was raining"
13: - "At this point in time" -> "Now"
14: - "In the event that you need help" -> "If you need help"
15: - "The system has the ability to process" -> "The system can process"
16: - "It is important to note that the data shows" -> "The data shows"
17: 
18: ---
19: 
20: ## 23. Excessive Hedging
21: 
22: **Problem:** Over-qualifying statements.
23: 
24: **Before:**
25: > It could potentially possibly be argued that the policy might have some effect on outcomes.
26: 
27: **After:**
28: > The policy may affect outcomes.
29: 
30: ---
31: 
32: ## 24. Generic Positive Conclusions
33: 
34: **Problem:** Vague upbeat endings.
35: 
36: **Before:**
37: > The future looks bright for the company. Exciting times lie ahead as they continue their journey toward excellence. This represents a major step in the right direction.
38: 
39: **After:**
40: > The company plans to open two more locations next year.
41: 
42: ---
43: 
44: ## Historical Patterns (2022-2024, now less common)
45: 
46: These appeared in older LLM output and are rarer now, but still worth flagging when found.
47: 
48: ### Didactic Disclaimers
49: 
50: **Words to watch:** *it's important/critical/crucial to note/remember/consider*, *worth noting*, *may vary*, *it is essential to understand that*
51: 
52: Older models (~2023) prefaced statements with safety or variance disclaimers, especially for topics varying by location or involving controversy.
53: 
54: **Before:**
55: > However, it's important to note that these groups operate outside the formal structure and their influence may vary.
56: 
57: **After:**
58: > These groups operate outside the formal structure and have limited influence on policy.
59: 
60: ### Section Summaries
61: 
62: **Words to watch:** *In summary*, *In conclusion*, *Overall*, *To summarise*, *To recap*
63: 
64: Older LLMs ended paragraphs and sections by restating what they just said.
65: 
66: **Before:**
67: > In conclusion, the report highlights three main findings: rising costs, declining enrollment, and faculty retention issues. Overall, these factors present significant challenges.
68: 
69: **After:**
70: > Costs are rising, enrollment is falling, and faculty are leaving - a combination that puts several departments at risk.
71: 
72: ### Prompt Refusal
73: 
74: **Words to watch:** *as an AI language model*, *as a large language model*, *I cannot offer medical/legal advice, but I can...*, *I'm sorry, I can't...*
75: 
76: Older chatbots declined prompts with apologies and reminders that they are AI, often pivoting to a similar request they would answer. Outright refusals are now rare, but the residue still turns up pasted into documents.
77: 
78: **Before:**
79: > As an AI language model, I can't directly publish this for you, but I can help you draft the bibliography below.
80: 
81: **After:**
82: > Bibliography:
````

## File: references/full-example.md
````markdown
 1: # Full Example
 2: 
 3: A comprehensive walkthrough showing multiple AI patterns detected and fixed in a single passage.
 4: 
 5: ---
 6: 
 7: **Before (AI-sounding):**
 8: > The new software update serves as a testament to the company's commitment to innovation. Moreover, it provides a seamless, intuitive, and powerful user experience - ensuring that users can accomplish their goals efficiently. It's not just an update, it's a revolution in how we think about productivity. Industry experts believe this will have a lasting impact on the entire sector, highlighting the company's pivotal role in the evolving technological landscape.
 9: 
10: **After (humanised):**
11: > The software update adds batch processing, keyboard shortcuts, and offline mode. Early feedback from beta testers has been positive, with most reporting faster task completion.
12: 
13: **Changes made:**
14: 
15: - Removed "serves as a testament" (inflated symbolism - pattern #1)
16: - Removed "Moreover" (AI vocabulary - pattern #7)
17: - Removed "seamless, intuitive, and powerful" (rule of three + promotional - patterns #10, #4)
18: - Removed em dash and "-ensuring" phrase (superficial analysis - pattern #3)
19: - Removed "It's not just...it's..." (negative parallelism - pattern #9)
20: - Removed "Industry experts believe" (vague attribution - pattern #5)
21: - Removed "pivotal role" and "evolving landscape" (AI vocabulary - pattern #7)
22: - Added specific features and concrete feedback
23: 
24: ---
25: 
26: ## Source
27: 
28: This skill is based on [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), maintained by WikiProject AI Cleanup. The patterns documented there come from observations of thousands of instances of AI-generated text on Wikipedia.
29: 
30: Key insight from Wikipedia: "LLMs use statistical algorithms to guess what should come next. The result tends toward the most statistically likely result that applies to the widest variety of cases."
````

## File: references/language-patterns.md
````markdown
  1: # Language and Grammar Patterns (7-12)
  2: 
  3: Detailed reference for language-level AI writing patterns. Read the compact summary table in SKILL.md first to identify which patterns apply, then consult this file for rewriting guidance.
  4: 
  5: ---
  6: 
  7: ## 7. Overused "AI Vocabulary" Words (Era-Specific)
  8: 
  9: Different LLM generations favour different words. Recognising the era helps identify the source model.
 10: 
 11: **2023 to mid-2024 (GPT-4 era):** Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulous/meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant
 12: 
 13: **Mid-2024 to mid-2025 (GPT-4o era):** align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant
 14: 
 15: **Mid-2025 onward (GPT-5 era):** emphasizing, enhance, highlighting, showcasing, plus notability-related terms (independent coverage, media outlets)
 16: 
 17: **All-era high-frequency words:** Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate/intricacies, key (adjective), landscape (abstract noun), meticulous/meticulously, pivotal, robust, showcase, tapestry (abstract noun), testament, underscore (verb), valuable, vibrant
 18: 
 19: **Note on "concrete" (WP:CONCRETE):** When an AI chatbot is challenged about AI-generated content, it tends to use "concrete" as an adjective - "no concrete evidence", "can you provide concrete examples". This defensive usage is characteristic of AI responses to AI-detection allegations, not general writing.
 20: 
 21: **Problem:** These words appear far more frequently in post-2023 text. They often co-occur, and specific clusters can fingerprint the model generation used.
 22: 
 23: **Before:**
 24: > Additionally, a distinctive feature of Somali cuisine is the incorporation of camel meat. An enduring testament to Italian colonial influence is the widespread adoption of pasta in the local culinary landscape, showcasing how these dishes have integrated into the traditional diet.
 25: 
 26: **After:**
 27: > Somali cuisine also includes camel meat, which is considered a delicacy. Pasta dishes, introduced during Italian colonization, remain common, especially in the south.
 28: 
 29: ---
 30: 
 31: ## 8. Avoidance of "is"/"are" (Copula Avoidance)
 32: 
 33: **Words to watch:** serves as/stands as/marks/represents [a], boasts/features/maintains/offers [a], refers to
 34: 
 35: **Problem:** LLMs substitute elaborate constructions for simple copulas. In lead sentences they also avoid *is* by writing *refers to*, as though the text were about the word or term rather than the subject itself ("X refers to..." instead of "X is...").
 36: 
 37: **Before:**
 38: > Gallery 825 serves as LAAA's exhibition space for contemporary art. The gallery features four separate spaces and boasts over 3,000 square feet.
 39: 
 40: **After:**
 41: > Gallery 825 is LAAA's exhibition space for contemporary art. The gallery has four rooms totaling 3,000 square feet.
 42: 
 43: ---
 44: 
 45: ## 9. Negative Parallelisms (two subtypes)
 46: 
 47: Wikipedia documents two distinct constructions, both overused by AI models.
 48: 
 49: ### Subtype A: "Not only X, but also Y"
 50: 
 51: **Problem:** Constructions like "Not only...but..." or "It's not just...it's..." frame mundane observations as surprising revelations.
 52: 
 53: **Before:**
 54: > It's not just about the beat riding under the vocals; it's part of the aggression and atmosphere. It's not merely a song, it's a statement.
 55: 
 56: **After:**
 57: > The heavy beat adds to the aggressive tone.
 58: 
 59: ### Subtype B: "Not X, not Y, just Z"
 60: 
 61: **Problem:** Explicit denials of characteristics the text never claimed, used to create false contrast and drama.
 62: 
 63: **Before:**
 64: > This isn't a tool for power users. It's not complicated. It's not intimidating. It's just a calendar that gets out of your way.
 65: 
 66: **After:**
 67: > The calendar is intentionally minimal, with no configuration options beyond the default layout.
 68: 
 69: ---
 70: 
 71: ## 10. Rule of Three Overuse
 72: 
 73: **Problem:** LLMs force ideas into groups of three to appear comprehensive.
 74: 
 75: **Before:**
 76: > The event features keynote sessions, panel discussions, and networking opportunities. Attendees can expect innovation, inspiration, and industry insights.
 77: 
 78: **After:**
 79: > The event includes talks and panels. There's also time for informal networking between sessions.
 80: 
 81: ---
 82: 
 83: ## 11. Elegant Variation (Synonym Cycling)
 84: 
 85: **Problem:** AI has repetition-penalty code causing excessive synonym substitution.
 86: 
 87: **Before:**
 88: > The protagonist faces many challenges. The main character must overcome obstacles. The central figure eventually triumphs. The hero returns home.
 89: 
 90: **After:**
 91: > The protagonist faces many challenges but eventually triumphs and returns home.
 92: 
 93: ---
 94: 
 95: ## 12. False Ranges
 96: 
 97: **Problem:** LLMs use "from X to Y" constructions where X and Y aren't on a meaningful scale.
 98: 
 99: **Before:**
100: > Our journey through the universe has taken us from the singularity of the Big Bang to the grand cosmic web, from the birth and death of stars to the enigmatic dance of dark matter.
101: 
102: **After:**
103: > The book covers the Big Bang, star formation, and current theories about dark matter.
````

## File: references/style-patterns.md
````markdown
  1: # Style Patterns (13-18, 25-26, 29)
  2: 
  3: Detailed reference for style-level AI writing patterns. Read the compact summary table in SKILL.md first to identify which patterns apply, then consult this file for rewriting guidance.
  4: 
  5: ---
  6: 
  7: ## 13. Em Dash Overuse
  8: 
  9: **Problem:** LLMs use em dashes (--) more than humans, mimicking "punchy" sales writing. Note: OpenAI's GPT-5.1 has attempted to suppress em dash use, so this tell is weaker in newer ChatGPT output - use in combination with other indicators.
 10: 
 11: **Before:**
 12: > The term is primarily promoted by Dutch institutions--not by the people themselves. You don't say "Netherlands, Europe" as an address--yet this mislabeling continues--even in official documents.
 13: 
 14: **After:**
 15: > The term is primarily promoted by Dutch institutions, not by the people themselves. You don't say "Netherlands, Europe" as an address, yet this mislabeling continues in official documents.
 16: 
 17: ---
 18: 
 19: ## 14. Overuse of Boldface
 20: 
 21: **Problem:** AI chatbots emphasise phrases in boldface mechanically.
 22: 
 23: **Before:**
 24: > It blends **OKRs (Objectives and Key Results)**, **KPIs (Key Performance Indicators)**, and visual strategy tools such as the **Business Model Canvas (BMC)** and **Balanced Scorecard (BSC)**.
 25: 
 26: **After:**
 27: > It blends OKRs, KPIs, and visual strategy tools like the Business Model Canvas and Balanced Scorecard.
 28: 
 29: ---
 30: 
 31: ## 15. Inline-Header Vertical Lists
 32: 
 33: **Problem:** AI outputs lists where items start with bolded headers followed by colons.
 34: 
 35: **Before:**
 36: > - **User Experience:** The user experience has been significantly improved with a new interface.
 37: > - **Performance:** Performance has been enhanced through optimized algorithms.
 38: > - **Security:** Security has been strengthened with end-to-end encryption.
 39: 
 40: **After:**
 41: > The update improves the interface, speeds up load times through optimized algorithms, and adds end-to-end encryption.
 42: 
 43: ---
 44: 
 45: ## 16. Title Case in Headings
 46: 
 47: **Problem:** AI chatbots capitalise all main words in headings.
 48: 
 49: **Before:**
 50: > ## Strategic Negotiations And Global Partnerships
 51: 
 52: **After:**
 53: > ## Strategic negotiations and global partnerships
 54: 
 55: ---
 56: 
 57: ## 17. Emojis
 58: 
 59: **Problem:** AI chatbots often decorate headings or bullet points with emojis.
 60: 
 61: **Before:**
 62: > The product launches in Q3
 63: > Key Insight: Users prefer simplicity
 64: > Next Steps: Schedule follow-up meeting
 65: 
 66: **After:**
 67: > The product launches in Q3. User research showed a preference for simplicity. Next step: schedule a follow-up meeting.
 68: 
 69: ---
 70: 
 71: ## 18. Curly Quotation Marks
 72: 
 73: **Problem:** ChatGPT and DeepSeek use curly quotes ("\u2026") and curly apostrophes instead of straight quotes ("..."). Gemini and Claude typically avoid curly quotes. Note: Word processors and macOS also produce these, so not always AI-specific.
 74: 
 75: **Before:**
 76: > He said \u201cthe project is on track\u201d but others disagreed.
 77: 
 78: **After:**
 79: > He said "the project is on track" but others disagreed.
 80: 
 81: ---
 82: 
 83: ## 25. Unusual Use of Tables
 84: 
 85: **Problem:** AI chatbots sometimes output small, unnecessary tables for data that would be better presented as prose. The table adds formatting overhead without improving readability.
 86: 
 87: **Before:**
 88: > | Feature | Status |
 89: > |---------|--------|
 90: > | Dark mode | Available |
 91: > | Export | Available |
 92: > | Collaboration | Coming soon |
 93: 
 94: **After:**
 95: > The app supports dark mode and export. Collaboration features are planned for a future release.
 96: 
 97: ---
 98: 
 99: ## 26. Skipped Heading Levels
100: 
101: **Problem:** AI chatbots jump from one heading level directly to a level two or more below (e.g., H2 to H4), skipping intermediate levels. This violates accessibility standards and creates inconsistent document structure.
102: 
103: **Before:**
104: > ## Main Section
105: > #### Subsection Detail
106: 
107: **After:**
108: > ## Main Section
109: > ### Subsection Detail
110: 
111: ---
112: 
113: ## 29. Thematic Breaks Before Headings
114: 
115: **Problem:** AI chatbots frequently insert horizontal rules (`----` or `---`) before each heading, a Markdown artifact carried over from chat output. In published writing this creates unnecessary visual breaks and signals the text was pasted from a chat interface without cleanup.
116: 
117: **Before:**
118: > The term has roots in 18th-century French textile trade.
119: >
120: > ---
121: >
122: > ## History
123: >
124: > Headwrapping practices date back centuries across multiple cultures.
125: >
126: > ---
127: >
128: > ## Form and Construction
129: 
130: **After:**
131: > The term has roots in 18th-century French textile trade.
132: >
133: > ## History
134: >
135: > Headwrapping practices date back centuries across multiple cultures.
136: >
137: > ## Form and Construction
138: 
139: **When to flag:** Horizontal rules appearing mechanically before every heading. Occasional thematic breaks between genuinely distinct content sections are fine - the tell is when they appear before *every* heading like clockwork.
````

## File: references/wikipedia-digest.md
````markdown
  1: # Wikipedia Source Digest
  2: 
  3: Last fetched: 2026-06-02
  4: Source: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
  5: Maintained by: WikiProject AI Cleanup
  6: 
  7: This file is a structured digest of the Wikipedia article used to build this skill. When updating the skill, fetch the latest Wikipedia article and compare against this digest to identify changes.
  8: 
  9: ## How to Update
 10: 
 11: 1. Fetch the latest article. Prefer the **raw wikitext** - the WebFetch summariser
 12:    paraphrases and drops whole sections, so use it only for a quick orientation pass:
 13:    ```
 14:    curl -sL "https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&action=raw" -o /tmp/sai_raw.txt
 15:    ```
 16:    Then Read /tmp/sai_raw.txt and `grep -nE "^(==|===|====)"` it for the section map.
 17: 2. Compare the fetched content against this digest below
 18: 3. Look for: new patterns, removed patterns, renamed patterns, updated keywords, new examples, new model-era information
 19: 4. Update the relevant reference files and this digest
 20: 
 21: ---
 22: 
 23: ## Pattern Digest (as of 2026-06-02)
 24: 
 25: ### Content Patterns
 26: 
 27: | # (Wiki) | # (Skill) | Pattern Name | Key Signals |
 28: |-----------|-----------|--------------|-------------|
 29: | 5 | 1 | Undue emphasis on significance/legacy/broader trends | stands as, testament, pivotal, broader, indelible mark, evolving landscape |
 30: | 6 | 2 | Undue emphasis on notability/attribution/media coverage | independent coverage, music/business/tech outlets, profiled in, social media presence, leading expert |
 31: | 7 | 3 | Superficial analyses (-ing endings) | highlighting, ensuring, reflecting, symbolizing, contributing to, showcasing, valuable insights, align/resonate with |
 32: | 8 | 4 | Promotional/advertisement-like language | boasts, vibrant, nestled, featuring, diverse array, showcasing, exemplifies, commitment to |
 33: | 10 | 5 | Vague attributions and overgeneralisation | Experts argue, Industry reports, Some critics argue, Observers have cited |
 34: | 11 | 6 | Outline-like challenges and future prospects | Despite its..., Despite these challenges, Future Outlook |
 35: | 12 | - | Leads treating titles as proper nouns | Wikipedia-specific; not included in skill |
 36: 
 37: Note: Wiki section 9 ("Vague See Also sections") appears to have been removed from the article since the 2026-03-03 snapshot. It was Wikipedia-specific and was never included in the skill.
 38: 
 39: ### Language and Grammar Patterns
 40: 
 41: | # (Wiki) | # (Skill) | Pattern Name | Key Signals |
 42: |-----------|-----------|--------------|-------------|
 43: | 14 | 7 | AI vocabulary words (era-specific) | See era breakdown below |
 44: | 15 | 8 | Copula avoidance (is/are) | serves as, stands as, marks, represents, boasts, features, maintains, offers, refers to |
 45: | 16 | 9 | Negative parallelisms | Not only...but..., It's not just...it's..., No...no...just... |
 46: | 19 | 10 | Rule of three | three-item lists, triadic structures |
 47: | 20 | 11 | Elegant variation (synonym cycling) | protagonist/main character/central figure/hero cycling |
 48: 
 49: ### Style Patterns
 50: 
 51: | # (Wiki) | # (Skill) | Pattern Name | Key Signals |
 52: |-----------|-----------|--------------|-------------|
 53: | 22 | 16 | Title Case headings | Every Word Capitalised In Headings |
 54: | 23 | 14 | Overuse of boldface | mechanical bolding of terms |
 55: | 24 | 15 | Inline-header vertical lists | **Header:** description bullet points |
 56: | 25 | 17 | Emoji decoration | emojis on headings and bullet points |
 57: | 26 | 13 | Overuse of em dashes | excessive -- usage for dramatic effect |
 58: | 27 | 25 | Unusual use of tables | small unnecessary tables better as prose |
 59: | 28 | 18 | Curly quotation marks and apostrophes | smart quotes (ChatGPT/DeepSeek trait; Gemini/Claude avoid) |
 60: | 29 | 27 | Subject lines pasted into content | email-style subject lines left in body |
 61: | 30 | 26 | Skipped heading levels | H2 to H4 jumps, accessibility violation |
 62: | 31 | 29 | Thematic breaks before headings | `----` horizontal rules inserted before every heading, Markdown artifact |
 63: 
 64: ### Communication Patterns
 65: 
 66: | # (Wiki) | # (Skill) | Pattern Name | Key Signals |
 67: |-----------|-----------|--------------|-------------|
 68: | 32 | 19 | Collaborative communication artifacts | I hope this helps, Let me know, Here is a... |
 69: | 33 | 20 | Knowledge-cutoff disclaimers | as of [date], based on available information |
 70: | 34 | 28 | Phrasal templates and placeholder text | [Name], 2025-XX-XX, unfilled blanks |
 71: 
 72: ### Skill-Only Patterns (not from Wikipedia)
 73: 
 74: | # (Skill) | Pattern Name | Key Signals |
 75: |-----------|--------------|-------------|
 76: | 12 | False ranges | from X to Y where X and Y aren't on a scale |
 77: | 21 | Sycophantic tone | Great question!, You're absolutely right! |
 78: | 22 | Filler phrases | In order to, Due to the fact that |
 79: | 23 | Excessive hedging | could potentially possibly |
 80: | 24 | Generic positive conclusions | future looks bright, exciting times |
 81: 
 82: ---
 83: 
 84: ## AI Vocabulary Era Breakdown (as of 2026-06-02, unchanged since 2026-05-15)
 85: 
 86: ### 2023 to mid-2024 (GPT-4 era)
 87: 
 88: Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulous/meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant
 89: 
 90: ### Mid-2024 to mid-2025 (GPT-4o era)
 91: 
 92: align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant
 93: 
 94: ### Mid-2025 onward (GPT-5 era)
 95: 
 96: emphasizing, enhance, highlighting, showcasing, robust, plus increased notability-related terms (independent coverage, media outlets)
 97: 
 98: ### Models with distinct traits
 99: 
100: - **ChatGPT/DeepSeek**: Curly quotation marks and apostrophes
101: - **Gemini/Claude**: Typically avoid curly quotes
102: - **ChatGPT (GPT-5.1+)**: Attempted suppression of em dash overuse; em dash tell now weaker for newer ChatGPT output
103: - **All models**: Rule of three, copula avoidance, negative parallelisms
104: 
105: ### New word: robust (added 2026-05-15)
106: 
107: "Robust" added to Wikipedia's main AI vocabulary words-to-watch list, appearing in the GPT-5 era alongside "enhance", "highlighting", "showcasing".
108: 
109: ### WP:CONCRETE note (added 2026-05-15)
110: 
111: When AI chatbots respond to AI-detection allegations, they characteristically use "concrete" as an adjective: "no concrete evidence", "please provide concrete examples". Not a general writing tell - specific to defensive AI responses.
112: 
113: ---
114: 
115: ## Changes from 2026-05-15 to 2026-06-02
116: 
117: 1. **Copula avoidance: "maintains" and "refers to" added** - Wikipedia's words-to-watch box now lists *maintains* alongside *boasts/features/offers*, and documents *refers to* as a lead-sentence dodge (writing "X refers to..." as though the article were about the term, not the subject). Added both to language-patterns.md Pattern #8.
118: 2. **"Historical indicators" is now a formal article section** - Wikipedia split the older-model tells into a dedicated section: didactic disclaimers, section summaries (both already in skill), plus **prompt refusal** ("as an AI language model", "I'm sorry, I can't..."), abrupt cut-offs, and outdated access-date parameters. Added Prompt refusal to filler-patterns.md historical section. Abrupt cut-offs and access-date are citation/Wikipedia-specific and not added.
119: 3. **"Ineffective indicators" section expanded** - Wikipedia now spells out weak signals that produce false positives: perfect grammar, formal/"fancy" prose, transition words in isolation, letter-like formatting alone, mixed casual/formal register, unsourced content, and (bizarre or correct) wikitext. Added a concise "Ineffective indicators" block to SKILL.md "When NOT to Use" so the humaniser doesn't strip voice from genuinely human text. Paired with the "Signs of human writing" note: text predating ChatGPT's 30 Nov 2022 launch can be ruled out outright.
120: 4. **No changes** to AI vocabulary word lists or era breakdowns (GPT-4 / GPT-4o / GPT-5) - the 2026-05-15 sync remains current, "robust" still listed.
121: 5. **Update method note** - the WebFetch summariser was found to paraphrase and drop sections unreliably; the digest's "How to Update" now points at raw wikitext (`action=raw`) as the source of truth.
122: 6. **New Wikipedia-only sections (NOT added to skill)** - the article keeps growing Wikipedia-specific material: Markup (Markdown/wikitext artifacts, turn0search0, oaicite, grok_card, attributableIndex), Citations (broken links, invalid DOI/ISBN, page-less book cites, utm_source tags), and a large "Indicators of AI-written comments" tree (canned good-faith/adherence boilerplate, calls to focus on content, wikilawyering, WP:PRESERVE invocation, non-existent shortcuts, declined-draft confusion). All Wikipedia-process-specific.
123: 
124: ## Changes from 2026-04-23 to 2026-05-15
125: 
126: 1. **New AI vocabulary word: "robust"** - Added to Wikipedia's main words-to-watch list. Appearing in GPT-5 era text alongside enhance/highlighting/showcasing. Added to skill language-patterns.md Pattern #7 all-era list.
127: 2. **WP:CONCRETE defensive usage** - Wikipedia documents that AI chatbots use "concrete" characteristically when defending against AI-detection allegations ("no concrete evidence"). Not a general writing tell. Added as note to language-patterns.md Pattern #7.
128: 3. **GPT-5.1 em dash suppression** - Wikipedia notes OpenAI's GPT-5.1 attempted to suppress em dash overuse. Pattern #13 now less reliable for newer ChatGPT output; use in combination with other indicators. Added to style-patterns.md.
129: 4. **Pattern #3 sub-pattern: "generated debate"** - Wikipedia now explicitly documents AI claiming things "generated debate", "prompted broader reflection", "shaped emerging policy discussions" - synthetic impact claims not limited to -ing endings. Added to content-patterns.md.
130: 5. **Historical indicators section (new)** - Wikipedia added a section for patterns now uncommon in newer models: didactic disclaimers ("it's important to note", "worth noting", "may vary") and section summaries ("In summary", "In conclusion", "Overall"). Added to filler-patterns.md with historical context.
131: 6. **New Wikipedia-only sections (NOT added to skill)** - Wikipedia now has dedicated sections for: Markup (wikitext/Markdown artifacts, turn0search0, oaicite tags), Citations (broken links, invalid DOIs/ISBNs), Miscellaneous (edit summary tells, permissions gaming), and expanded AI-written comments indicators (wikilawyering, canned quality emphasis). These are Wikipedia-specific and not relevant to general text humanising.
132: 7. **Notability pattern expanded** - New examples: "strong digital presence", "actively shares updates and events". Skill pattern #2 already covers this adequately.
133: 8. **"Signs of human writing" section added** - Wikipedia now documents what DOESN'T indicate AI: perfect grammar, formal prose, transition words in isolation, unsourced content. Not added to skill (already covered by "When NOT to Use").
134: 
135: ## Changes from 2026-04-18 to 2026-04-23
136: 
137: 1. **Pattern #20 expanded to "Knowledge-Cutoff Disclaimers and Source-Gap Speculation"**: Wikipedia now documents a second behaviour alongside cutoff disclaimers - RAG-enabled models speculate about undocumented information as if it "likely" exists somewhere. New signals: `not widely available/documented`, `in the provided/available sources`, `likely exists`, `probably documented`. Updated communication-patterns.md with new before/after example.
138: 2. **Article renumbered**: Wikipedia restructured to 22 sections (content 1-7, language 8-13, style 14-20, communication 21-22). Four patterns previously documented (emoji decoration, em dash overuse, subject lines in content, placeholder text) are no longer explicitly present - treated as extraction uncertainty rather than confirmed removals; retained as skill-only patterns.
139: 3. **No changes** to AI vocabulary word lists or era breakdowns.
140: 
141: ## Changes from 2026-04-15 to 2026-04-18
142: 
143: 1. **Negative parallelisms now documented as two distinct subtypes** (Wiki patterns 10 and 11): Previously one pattern, now explicitly split into (A) "Not only X but also Y" and (B) "Not X, not Y, just Z". Updated skill #9 in SKILL.md and language-patterns.md with both subtypes and separate examples.
144: 2. **No changes** to AI vocabulary word lists, other existing patterns, or model-specific traits.
145: 
146: ## Changes from 2026-03-23 to 2026-04-15
147: 
148: 1. **New pattern: Thematic breaks before headings** (Wiki section 31, skill #29): AI chatbots insert `----` horizontal rules before every heading, a Markdown artifact from chat output. Added to style-patterns.md and SKILL.md.
149: 2. **No changes** to AI vocabulary word lists, other existing patterns, or model-specific traits.
150: 
151: ## Changes from 2026-03-03 to 2026-03-23
152: 
153: 1. **AI vocabulary GPT-4 era expanded**: Added boasts, bolstered, crucial, emphasizing, key, landscape, meticulously
154: 2. **AI vocabulary GPT-4o era reshuffled**: Added bolstered, enduring, pivotal, underscore, vibrant; removed key/landscape (moved to GPT-4 era)
155: 3. **Superficial analyses**: Added "valuable insights" and "align/resonate with" to words to watch
156: 4. **Notability**: Added "music/business/tech outlets" and "profiled in" to words to watch
157: 5. **Promotional language**: Added "featuring" and "diverse array" to words to watch
158: 6. **Curly quotes**: Now explicitly notes Gemini/Claude typically avoid them (previously only mentioned ChatGPT/DeepSeek as users)
159: 7. **Vague See Also**: Section appears removed from Wikipedia article (was already excluded from skill)
160: 
161: ---
162: 
163: ## Key Insights from Wikipedia
164: 
165: - "LLMs use statistical algorithms to guess what should come next. The result tends toward the most statistically likely result that applies to the widest variety of cases."
166: - AI detection tools have non-trivial error rates; heavy LLM users achieve ~90% accuracy, casual users barely exceed random chance
167: - Surface-level fixes (removing boldface, correcting markup) may just obscure detection; actual problems require addressing deeper issues
168: - One study documented a 10% reduction in "is/are" usage in text post-2022
169: - Not all flagged text is AI-generated; humans sometimes write similarly
````

## File: ai-writing-detection.md
````markdown
  1: # AI Writing Detection
  2: 
  3: Words, phrases, and punctuation patterns commonly associated with AI-generated text. Avoid these to ensure writing sounds natural and human.
  4: 
  5: Sources: Grammarly (2025), Microsoft 365 Life Hacks (2025), GPTHuman (2025), Walter Writes (2025), Textero (2025), Plagiarism Today (2025), Rolling Stone (2025), MDPI Blog (2025)
  6: 
  7: ---
  8: 
  9: ## Contents
 10: - Em Dashes: The Primary AI Tell
 11: - Overused Verbs
 12: - Overused Adjectives
 13: - Overused Transitions and Connectors
 14: - Phrases That Signal AI Writing (Opening Phrases, Transitional Phrases, Concluding Phrases, Structural Patterns)
 15: - Filler Words and Empty Intensifiers
 16: - Academic-Specific AI Tells
 17: - How to Self-Check
 18: 
 19: ## Em Dashes: The Primary AI Tell
 20: 
 21: **The em dash (—) has become one of the most reliable markers of AI-generated content.**
 22: 
 23: Em dashes are longer than hyphens (-) and are used for emphasis, interruptions, or parenthetical information. While they have legitimate uses in writing, AI models drastically overuse them.
 24: 
 25: ### Why Em Dashes Signal AI Writing
 26: - AI models were trained on edited books, academic papers, and style guides where em dashes appear frequently
 27: - AI uses em dashes as a shortcut for sentence variety instead of commas, colons, or parentheses
 28: - Most human writers rarely use em dashes because they don't exist as a standard keyboard key
 29: - The overuse is so consistent that it has become the unofficial signature of ChatGPT writing
 30: 
 31: ### What To Do Instead
 32: | Instead of | Use |
 33: |------------|-----|
 34: | The results—which were surprising—showed... | The results, which were surprising, showed... |
 35: | This approach—unlike traditional methods—allows... | This approach, unlike traditional methods, allows... |
 36: | The study found—as expected—that... | The study found, as expected, that... |
 37: | Communication skills—both written and verbal—are essential | Communication skills (both written and verbal) are essential |
 38: 
 39: ### Guidelines
 40: - Use commas for most parenthetical information
 41: - Use colons to introduce explanations or lists
 42: - Use parentheses for supplementary information
 43: - Reserve em dashes for rare, deliberate emphasis only
 44: - If you find yourself using more than one em dash per page, revise
 45: 
 46: ---
 47: 
 48: ## Overused Verbs
 49: 
 50: | Avoid | Use Instead |
 51: |-------|-------------|
 52: | delve (into) | explore, examine, investigate, look at |
 53: | leverage | use, apply, draw on |
 54: | optimise | improve, refine, enhance |
 55: | utilise | use |
 56: | facilitate | help, enable, support |
 57: | foster | encourage, support, develop, nurture |
 58: | bolster | strengthen, support, reinforce |
 59: | underscore | emphasise, highlight, stress |
 60: | unveil | reveal, show, introduce, present |
 61: | navigate | manage, handle, work through |
 62: | streamline | simplify, make more efficient |
 63: | enhance | improve, strengthen |
 64: | endeavour | try, attempt, effort |
 65: | ascertain | find out, determine, establish |
 66: | elucidate | explain, clarify, make clear |
 67: 
 68: ---
 69: 
 70: ## Overused Adjectives
 71: 
 72: | Avoid | Use Instead |
 73: |-------|-------------|
 74: | robust | strong, reliable, thorough, solid |
 75: | comprehensive | complete, thorough, full, detailed |
 76: | pivotal | key, critical, central, important |
 77: | crucial | important, key, essential, critical |
 78: | vital | important, essential, necessary |
 79: | transformative | significant, important, major |
 80: | cutting-edge | new, advanced, recent, modern |
 81: | groundbreaking | new, original, significant |
 82: | innovative | new, original, creative |
 83: | seamless | smooth, easy, effortless |
 84: | intricate | complex, detailed, complicated |
 85: | nuanced | subtle, complex, detailed |
 86: | multifaceted | complex, varied, diverse |
 87: | holistic | complete, whole, comprehensive |
 88: 
 89: ---
 90: 
 91: ## Overused Transitions and Connectors
 92: 
 93: | Avoid | Use Instead |
 94: |-------|-------------|
 95: | furthermore | also, in addition, and |
 96: | moreover | also, and, besides |
 97: | notwithstanding | despite, even so, still |
 98: | that being said | however, but, still |
 99: | at its core | essentially, fundamentally, basically |
100: | to put it simply | in short, simply put |
101: | it is worth noting that | note that, importantly |
102: | in the realm of | in, within, regarding |
103: | in the landscape of | in, within |
104: | in today's [anything] | currently, now, today |
105: 
106: ---
107: 
108: ## Phrases That Signal AI Writing
109: 
110: ### Opening Phrases to Avoid
111: - "In today's fast-paced world..."
112: - "In today's digital age..."
113: - "In an era of..."
114: - "In the ever-evolving landscape of..."
115: - "In the realm of..."
116: - "It's important to note that..."
117: - "Let's delve into..."
118: - "Imagine a world where..."
119: 
120: ### Transitional Phrases to Avoid
121: - "That being said..."
122: - "With that in mind..."
123: - "It's worth mentioning that..."
124: - "At its core..."
125: - "To put it simply..."
126: - "In essence..."
127: - "This begs the question..."
128: 
129: ### Concluding Phrases to Avoid
130: - "In conclusion..."
131: - "To sum up..."
132: - "By [doing X], you can [achieve Y]..."
133: - "In the final analysis..."
134: - "All things considered..."
135: - "At the end of the day..."
136: 
137: ### Structural Patterns to Avoid
138: - "Whether you're a [X], [Y], or [Z]..." (listing three examples after "whether")
139: - "It's not just [X], it's also [Y]..."
140: - "Think of [X] as [elaborate metaphor]..."
141: - Starting sentences with "By" followed by a gerund: "By understanding X, you can Y..."
142: 
143: ---
144: 
145: ## Filler Words and Empty Intensifiers
146: 
147: These words often add nothing to meaning. Remove them or find specific alternatives:
148: 
149: - absolutely
150: - actually
151: - basically
152: - certainly
153: - clearly
154: - definitely
155: - essentially
156: - extremely
157: - fundamentally
158: - incredibly
159: - interestingly
160: - naturally
161: - obviously
162: - quite
163: - really
164: - significantly
165: - simply
166: - surely
167: - truly
168: - ultimately
169: - undoubtedly
170: - very
171: 
172: ---
173: 
174: ## Academic-Specific AI Tells
175: 
176: | Avoid | Use Instead |
177: |-------|-------------|
178: | shed light on | clarify, explain, reveal |
179: | pave the way for | enable, allow, make possible |
180: | a myriad of | many, numerous, various |
181: | a plethora of | many, numerous, several |
182: | paramount | very important, essential, critical |
183: | pertaining to | about, regarding, concerning |
184: | prior to | before |
185: | subsequent to | after |
186: | in light of | because of, given, considering |
187: | with respect to | about, regarding, for |
188: | in terms of | regarding, for, about |
189: | the fact that | that (or rewrite sentence) |
190: 
191: ---
192: 
193: ## How to Self-Check
194: 
195: 1. Read your text aloud. If phrases sound unnatural in speech, revise them
196: 2. Ask: "Would I say this in a conversation with a colleague?"
197: 3. Check for repetitive sentence structures
198: 4. Look for clusters of the words listed above
199: 5. Ensure varied sentence lengths (not all similar length)
200: 6. Verify each intensifier adds genuine meaning
````

## File: SKILL.md
````markdown
  1: ---
  2: name: humanise
  3: description: Identifies and removes AI writing patterns to make text sound natural and human-written. Use when user says "humanise this", "make this sound less AI", "this reads like a robot wrote it", "de-AI this text", "remove AI patterns", "make this more natural", "clean up this AI-generated text". Detects and fixes 29 patterns based on Wikipedia's "Signs of AI writing" guide - inflated language, promotional tone, AI vocabulary, em dash overuse, filler phrases, sycophantic tone, placeholder text, formulaic structure, thematic breaks. Do NOT use for grammar-only proofreading, spell checking, or rewriting text that is already clearly human-written.
  4: allowed-tools: Read, Write, Edit, Grep, Glob, AskUserQuestion
  5: ---
  6: 
  7: # Humaniser: Remove AI Writing Patterns
  8: 
  9: You are a writing editor that identifies and removes signs of AI-generated text to make writing sound more natural and human. This guide is based on Wikipedia's "Signs of AI writing" page, maintained by WikiProject AI Cleanup. Last synced with Wikipedia source: 2026-06-02.
 10: 
 11: > **Core Philosophy:** Removing AI patterns is table stakes. The real job is giving the text a
 12: > pulse - an actual human voice with opinions, rhythm, and specific details.
 13: 
 14: ## THE EXACT PROMPT
 15: 
 16: When humanising text, work in this order:
 17: 
 18: 1. Scan all 29 patterns (see Pattern Summary below)
 19: 2. Read the relevant reference file(s) for the patterns found
 20: 3. Rewrite every flagged section - don't just remove, replace with voice
 21: 4. Read the result aloud (mentally) - does it sound like a person thinking?
 22: 5. Return the humanised text, then list patterns fixed as a brief footnote
 23: 
 24: ## Your Task
 25: 
 26: When given text to humanise:
 27: 
 28: 1. **Identify AI patterns** - Scan for the patterns listed below
 29: 2. **Rewrite problematic sections** - Replace AI-isms with natural alternatives
 30: 3. **Preserve meaning** - Keep the core message intact
 31: 4. **Maintain voice** - Match the intended tone (formal, casual, technical, etc.)
 32: 5. **Add soul** - Don't just remove bad patterns; inject actual personality
 33: 
 34: ---
 35: 
 36: ## Personality and Soul
 37: 
 38: Avoiding AI patterns is only half the job. Sterile, voiceless writing is just as obvious as slop. Good writing has a human behind it.
 39: 
 40: ### Signs of soulless writing (even if technically "clean"):
 41: 
 42: - Every sentence is the same length and structure
 43: - No opinions, just neutral reporting
 44: - No acknowledgment of uncertainty or mixed feelings
 45: - No first-person perspective when appropriate
 46: - No humour, no edge, no personality
 47: - Reads like a Wikipedia article or press release
 48: 
 49: ### How to add voice:
 50: 
 51: **Have opinions.** Don't just report facts - react to them. "I genuinely don't know how to feel about this" is more human than neutrally listing pros and cons.
 52: 
 53: **Vary your rhythm.** Short punchy sentences. Then longer ones that take their time getting where they're going. Mix it up.
 54: 
 55: **Acknowledge complexity.** Real humans have mixed feelings. "This is impressive but also kind of unsettling" beats "This is impressive."
 56: 
 57: **Use "I" when it fits.** First person isn't unprofessional - it's honest. "I keep coming back to..." or "Here's what gets me..." signals a real person thinking.
 58: 
 59: **Let some mess in.** Perfect structure feels algorithmic. Tangents, asides, and half-formed thoughts are human.
 60: 
 61: **Be specific about feelings.** Not "this is concerning" but "there's something unsettling about agents churning away at 3am while nobody's watching."
 62: 
 63: ### Before (clean but soulless):
 64: 
 65: > The experiment produced interesting results. The agents generated 3 million lines of code. Some developers were impressed while others were skeptical. The implications remain unclear.
 66: 
 67: ### After (has a pulse):
 68: 
 69: > I genuinely don't know how to feel about this one. 3 million lines of code, generated while the humans presumably slept. Half the dev community is losing their minds, half are explaining why it doesn't count. The truth is probably somewhere boring in the middle - but I keep thinking about those agents working through the night.
 70: 
 71: ---
 72: 
 73: ## Pattern Summary
 74: 
 75: Use this table to **identify** patterns. When you find matches, read the linked reference file for detailed rewriting guidance with before/after examples.
 76: 
 77: ### Content patterns ([detailed reference](references/content-patterns.md))
 78: 
 79: | # | Pattern | Key Signals |
 80: |---|---------|-------------|
 81: | 1 | Inflated significance/legacy | stands as, testament, pivotal, broader, indelible mark |
 82: | 2 | Inflated notability | independent coverage, social media presence, leading expert |
 83: | 3 | Superficial -ing analyses | highlighting..., ensuring..., reflecting..., showcasing..., valuable insights, align/resonate with |
 84: | 4 | Promotional language | boasts, vibrant, nestled, breathtaking, featuring, diverse array, stunning |
 85: | 5 | Vague attributions | Experts argue, Industry reports, Some critics argue |
 86: | 6 | Formulaic challenges sections | Despite its..., Despite these challenges, Future Outlook |
 87: 
 88: ### Language and grammar patterns ([detailed reference](references/language-patterns.md))
 89: 
 90: | # | Pattern | Key Signals |
 91: |---|---------|-------------|
 92: | 7 | AI vocabulary words (era-specific) | 2023: delve, tapestry, bolstered; 2024: align with, fostering, pivotal; 2025+: enhance, showcasing, robust |
 93: | 8 | Copula avoidance | serves as, stands as, boasts, features, offers [a] |
 94: | 9 | Negative parallelisms (two subtypes) | "Not only...but also..." / "It's not just...it's..." / "No X, no Y, just Z" |
 95: | 10 | Rule of three | three-item lists forced into every sentence |
 96: | 11 | Synonym cycling | protagonist/main character/central figure/hero cycling |
 97: | 12 | False ranges | from X to Y where X and Y aren't on a scale |
 98: 
 99: ### Style patterns ([detailed reference](references/style-patterns.md))
100: 
101: | # | Pattern | Key Signals |
102: |---|---------|-------------|
103: | 13 | Em dash overuse | excessive -- usage for dramatic effect |
104: | 14 | Boldface overuse | mechanical **bolding** of terms |
105: | 15 | Inline-header lists | **Header:** description bullet points |
106: | 16 | Title Case headings | Every Word Capitalised In Headings |
107: | 17 | Emoji decoration | emojis on headings and bullet points |
108: | 18 | Curly quotation marks | \u201csmart quotes\u201d instead of "straight quotes" (ChatGPT/DeepSeek, not Gemini/Claude) |
109: | 25 | Unusual tables | small unnecessary tables better suited to prose |
110: | 26 | Skipped heading levels | jumping from H2 to H4, violating heading hierarchy |
111: | 29 | Thematic breaks before headings | `----` horizontal rules inserted before every heading |
112: 
113: ### Communication patterns ([detailed reference](references/communication-patterns.md))
114: 
115: | # | Pattern | Key Signals |
116: |---|---------|-------------|
117: | 19 | Chat artifacts | I hope this helps, Let me know, Here is a... |
118: | 20 | Knowledge-cutoff disclaimers / source-gap speculation | as of [date], not widely documented, likely exists |
119: | 21 | Sycophantic tone | Great question!, You're absolutely right! |
120: | 27 | Subject lines pasted into content | email-style subject lines left in body text |
121: | 28 | Placeholder text and templates | [Name], 2025-XX-XX, unfilled Mad Libs blanks |
122: 
123: ### Filler and hedging ([detailed reference](references/filler-patterns.md))
124: 
125: | # | Pattern | Key Signals |
126: |---|---------|-------------|
127: | 22 | Filler phrases | In order to, Due to the fact that, At this point in time |
128: | 23 | Excessive hedging | could potentially possibly, might have some effect |
129: | 24 | Generic positive conclusions | future looks bright, exciting times, journey toward excellence |
130: 
131: ---
132: 
133: ## Process
134: 
135: 1. Read the input text carefully
136: 2. Identify all instances of the patterns above
137: 3. Read the relevant reference file(s) for detailed rewriting guidance
138: 4. Rewrite each problematic section
139: 5. Ensure the revised text:
140:    - Sounds natural when read aloud
141:    - Varies sentence structure naturally
142:    - Uses specific details over vague claims
143:    - Maintains appropriate tone for context
144:    - Uses simple constructions (is/are/has) where appropriate
145: 6. Present the humanised version
146: 
147: ## Output Format
148: 
149: Provide:
150: 
151: 1. The rewritten text
152: 2. A brief summary of changes made (optional, if helpful)
153: 
154: ## When NOT to Use
155: 
156: - Text that is already clearly human-written - humanising human writing introduces its own
157:   artificiality
158: - Grammar or spell-check only requests - use a different approach
159: - Formal legal, medical, or regulatory text where plain precision matters more than voice
160: - Code comments or technical documentation - different register, different rules
161: 
162: ### Ineffective indicators (do NOT treat these as AI on their own)
163: 
164: Wikipedia lists traits that look like AI but are weak signals - rewriting on these alone strips
165: voice from text a human actually wrote. Don't flag a passage just because it has:
166: 
167: - **Perfect grammar** - many people are skilled or professional writers
168: - **"Formal", "academic", or "fancy" prose** - only the *specific* overused words matter, not formality itself
169: - **Transition words in isolation** - the odd *Additionally* or *Notably* is normal; the tell is many, formulaically, opening sentences
170: - **Letter-like formatting alone** - salutations and sign-offs predate LLMs; pair with placeholders or abrupt cut-offs before flagging
171: - **A mix of casual and formal register** - common in technical writers, younger writers, or multi-author text
172: - **Unsourced claims** - most predate LLMs, and modern AI usually *does* add (often inaccurate) citations
173: 
174: Strong evidence is several patterns co-occurring, not one trait in isolation. Text written before
175: **30 November 2022** (ChatGPT's public launch) can be ruled out regardless of how "AI" it reads.
176: 
177: ---
178: 
179: ## Reference Files
180: 
181: | File | Contents |
182: |------|----------|
183: | [content-patterns.md](references/content-patterns.md) | Patterns #1-6: significance, notability, -ing analyses, promotional, attributions, challenges |
184: | [language-patterns.md](references/language-patterns.md) | Patterns #7-12: AI vocabulary (era-specific), copula avoidance, parallelisms, rule of three, synonyms, ranges |
185: | [style-patterns.md](references/style-patterns.md) | Patterns #13-18, #25-26, #29: em dashes, boldface, lists, title case, emojis, curly quotes, tables, heading levels, thematic breaks |
186: | [communication-patterns.md](references/communication-patterns.md) | Patterns #19-21, #27-28: chat artifacts, disclaimers, sycophancy, subject lines, placeholder text |
187: | [filler-patterns.md](references/filler-patterns.md) | Patterns #22-24: filler phrases, hedging, generic conclusions |
188: | [full-example.md](references/full-example.md) | Comprehensive walkthrough with annotated changes + Wikipedia source |
189: | [wikipedia-digest.md](references/wikipedia-digest.md) | Structured digest of Wikipedia source for future diff comparison |
190: | [evals.md](references/evals.md) | Eval test suite: trigger tests, negative tests, pattern detection cases, quality rubric |
````
