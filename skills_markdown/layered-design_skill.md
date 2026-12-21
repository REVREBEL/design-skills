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
guides/
  layers-conceptual-model/
    GUIDE.md
  layers-domain/
    GUIDE.md
  layers-interaction-flow/
    GUIDE.md
  layers-intro/
    GUIDE.md
  layers-observed-behaviour/
    GUIDE.md
  layers-orient/
    GUIDE.md
  layers-product-strategy/
    GUIDE.md
  layers-surface/
    GUIDE.md
  layers-user-needs/
    GUIDE.md
LICENSE
README.md
SKILL.md
````

# Files

## File: guides/layers-conceptual-model/GUIDE.md
````markdown
 1: ---
 2: name: layers-conceptual-model
 3: description: Techniques for defining the product's objects, relationships, states, and vocabulary independently of any interface — the most load-bearing layer
 4: ---
 5: 
 6: # layers-conceptual-model
 7: *Assumes [layers-intro](../layers-intro/GUIDE.md) has been loaded. This skill is a library of techniques, not a script — see "How to use these skills" there.*
 8: 
 9: The conceptual model is the most neglected load-bearing layer. It defines the objects the product recognises, how they relate, what states they can be in, and the vocabulary for all of it — a deliberate decision about how the product models its domain, independent of any interface.
10: 
11: It is **not** the users' messy mental model (that's the domain layer), and **not** a database schema, wireframe, or flow. But the gap between this model and what engineers build matters: a large, unexamined gap is both UX debt (users meet a product that contradicts the model) and technical debt (the system is hard to evolve).
12: 
13: ---
14: 
15: ## The decisions this layer makes
16: 
17: - What objects the product recognises, and where each object's boundary is
18: - How those objects relate — cardinality, and named roles where an object plays several
19: - What a user can do to or with each object
20: - What states an object can be in, and which transitions matter
21: - The product's vocabulary — one name per concept, one concept per name
22: 
23: If none of these is genuinely open, you may not need this layer right now. Say so rather than working it for the sake of it.
24: 
25: ---
26: 
27: ## Disciplines — what keeps the model honest
28: 
29: Apply these to whatever you produce, in any order. They are the high-value part of this layer.
30: 
31: - **Real objects only.** A true object is *instanceable* (you can have many), *structured* (has its own attributes), and *useful* (the user cares about it in its own right). This catches two errors: an attribute promoted to an object, and — more often — **instances mistaken for objects**: "CAC" and "ROAS" aren't objects, they're instances of one object, **Metric**. When several nouns are of-a-kind, model the type as the object; the specific names are instances or values.
32: - **Attributes that are really relationships.** If an attribute is just the name or ID of another object in the model, model it as a relationship — don't duplicate it.
33: - **Name the role when an object plays several.** "belongs to one User (as referrer)", not "belongs to one User."
34: - **No speculative additions.** Every object, attribute, action, and relationship should trace to a stated user need. Scope creep here propagates through every layer above. (Tracing to *strategy vocabulary* doesn't count — strategy words aren't yet objects.)
35: - **Can-be-an-object ≠ should-be-first-class.** The "real objects only" test tells you something *can* be an object — not that the product should commit to it as a first-class, persistent, stateful entity. That elevation is a design bet with a cost. Justify it by concrete use: *what flow or job forces this thing to persist, hold state, and be returned to?* If nothing does, it's transient, or it's premature. And when an object exists only because of an unvalidated strategy bet, mark it **provisional** — model it as a hypothesis, don't "lock" it, and don't build the layer above on it until the bet is tested.
36: - **Verb precision.** Does a generic verb (Edit, Delete, Update) hide operations with different real-world consequences? "Edit address" conflates correcting a typo (overwrite is fine) with recording a house move (which should preserve history). When a generic verb could mean genuinely different things, name the operations separately — "Correct address" vs "Register change of address" isn't verbose, it's precise.
37: - **Implementation is not design.** When talk drifts to how something is stored, generated, or computed, redirect to what the user can do and what happens to things that referenced it. Flag genuinely entangled questions for an engineering conversation rather than forcing a premature answer.
38: 
39: ---
40: 
41: ## Techniques
42: 
43: Pick the one that fits the live decision — don't run them all.
44: 
45: | Technique | Use it to |
46: |---|---|
47: | **Noun foraging + OOUX** (Sophia Prater) | Extract objects from research or domain notes. The default when you have naturalistic language to mine. Sort nouns into objects / attributes / instances-or-values / set-aside (UI elements, vague abstractions, actions dressed as nouns), using the "real objects only" test above. |
48: | **Object definition** | Pin down one object: what it is (one sentence, the user's view), its attributes, its relationships (cardinality + role names), and its actions. |
49: | **Sketch the flow first** (push forward, pull back) | Objecthood is uncertain — whether something should be a persistent object depends on how it's used. Breadboard the flow ([layers-interaction-flow](../layers-interaction-flow/GUIDE.md)) to see what must persist, hold state, or be returned to, then come back and formalise only those. Often the fastest way to tell a real object from a transient one. |
50: | **Relational object map** (`erDiagram`) | See objects and relationships together and catch missing, reversed, or spurious connections. `\|\|`=exactly one, `o{`=zero-or-many, `\|{`=one-or-many; crow's foot on the many side; labels read first entity → second. |
51: | **State transition diagram** (`stateDiagram-v2`) | For an object whose status changes what users can do — name the states, the transitions, and what each state forbids. |
52: | **Action (CTA) inventory** | List every action a user can take, across all objects, in one place — the product's call-to-action vocabulary. Listing them together (not object by object) is what exposes inconsistency (Add vs Create vs New for one operation) and over-flattening (one verb hiding distinct operations). |
53: | **Ubiquitous language list** | Resolve naming. For each contested concept: the chosen term, rejected alternatives, and why. One name per concept, one concept per name — in UI, help text, API names, and internal talk alike. |
54: | **Semantic IxD / action grammar** (Rosenberg) | Audit verb consistency and precision across many actions and objects. |
55: | **Event storming — commands/policies** (Brandolini) | Process-heavy domain: start from what happens, work back to the objects involved. |
56: | **Card sorting** | Vocabulary is unclear or contested across users or teams. |
57: | **Walking the existing product** | Redesign: the current UI reveals the implicit model — compare it to how users actually think. |
58: 
59: Also probe the **temporal decisions** from [layers-intro](../layers-intro/GUIDE.md) — intermediate action states, read-model lag, relationship temporality, deletion semantics, history — for any object where they bite.
60: 
61: ---
62: 
63: ## Working with the designer
64: 
65: Find which of the decisions above are live. Offer the technique that fits: noun foraging if there's material to mine, walking the product if redesigning, or straight to object definition if the objects are known and only their shape is open. Do the next useful thing, not the whole toolkit.
66: 
67: Capture only the residue — the object definitions that got settled (and which are still **provisional**, pending a bet or a flow), any diagram that encodes a real relationship or lifecycle, the vocabulary calls, and the open questions (objects that felt thin, decisions deferred to engineering). Don't write a report the designer won't reread.
68: 
69: If domain work hasn't been done, say plainly: this model is a hypothesis until there's evidence.
70: 
71: When the objects and actions are stable, the natural next move is to design how users move through them — [layers-interaction-flow](../layers-interaction-flow/GUIDE.md).
````

## File: guides/layers-domain/GUIDE.md
````markdown
 1: ---
 2: name: layers-domain
 3: description: Techniques for mapping a domain's concepts, terminology conflicts, and bounded contexts — the raw material the conceptual model is built from
 4: ---
 5: 
 6: # layers-domain
 7: *Assumes [layers-intro](../layers-intro/GUIDE.md) has been loaded. This skill is a library of techniques, not a script — see "How to use these skills" there.*
 8: 
 9: The domain layer maps what exists in the real world independently of any product: the concepts, terminology, processes, relationships, and mental models users bring with them. This is observation, not design.
10: 
11: ---
12: 
13: ## The decisions this layer makes
14: 
15: - What the key concepts in this domain are, and how they relate
16: - What language people use — and where it conflicts or diverges
17: - Where the natural seams are: communities that use the same words differently
18: - What events and processes structure the domain's activity over time
19: 
20: If the domain is already well understood and uncontested, you may not need this layer — go straight to the conceptual model.
21: 
22: ---
23: 
24: ## Disciplines — what keeps domain work honest
25: 
26: - **Don't resolve contradictions — record them.** Messy, inconsistent domain language is *data*: it signals where communities have diverged and where the product will later have to choose. Resolution belongs to the conceptual model, not here. Capture **synonyms** (same thing, different names) and **polysemy** (same name, different things in different contexts) as findings, not problems.
27: - **Stay in the real world.** Push back whenever answers drift toward product or interface decisions. The question is always how the domain works *before* your product enters it.
28: - **Real objects vs instances** (for the noun harvest). A true object is *instanceable* (you can have many), *structured* (has its own attributes), and *useful* (people care about it in its own right). Watch for instances mistaken for objects: "CAC", "ROAS", "LTV" aren't objects, they're instances of one object, **Metric**. Mark each noun *object / attribute / instance-or-value / unclear* — and don't filter aggressively; the conceptual model does the sorting.
29: - **Beliefs vs reality.** If you're mapping what the team believes rather than researched fact, say so throughout — it's the team's model, not necessarily how users experience the domain.
30: 
31: ---
32: 
33: ## Techniques
34: 
35: Pick what fits — concept mapping plus a terminology audit is the usual core.
36: 
37: | Technique | Use it when |
38: |---|---|
39: | **Concept maps / bubble diagrams** (`graph TD`/`LR`) | The domain is complex and poorly understood. Informal nodes-and-lines show how concepts relate without forcing premature structure. |
40: | **Terminology audit** | Capture, per concept: the names used, who uses which and when, and whether the conflict is synonymy or polysemy. Don't pick a winner. |
41: | **Bounded-context mapping** | Communities share vocabulary internally but diverge across groups. Name and describe each seam — it will matter when the model is defined. |
42: | **Noun harvest** | Compile every noun surfaced, marked object / attribute / instance-or-value / unclear. Raw material for the conceptual model. |
43: | **Domain event storming** (Brandolini) | Process-heavy domain. Name significant events in past tense on a timeline; note triggers and results. Objects with events around them likely need state diagrams later. |
44: | **Expert interviews** | Domain knowledge lives in people, not documents — surfaces tacit knowledge and contested terms. |
45: | **Document & artefact analysis** | The domain produces contracts, forms, invoices that reveal natural structure and vocabulary. |
46: | **Competitive analysis** | Entering an established domain — existing products reveal how others modelled it, and where they disagree. |
47: | **Shadowing** | Workflows are hard to articulate; watching reveals what people actually do. |
48: 
49: ---
50: 
51: ## Working with the designer
52: 
53: Open by asking what domain you're mapping, who operates in it, and what they're trying to accomplish before any product exists. Then surface concepts — listen for nouns (candidate objects), verbs (processes), and the natural vocabulary, including what people *actually call* things.
54: 
55: Offer the technique that fits the live question: a concept map when relations are unclear, a terminology audit when language is contested, event storming when the domain is process-heavy. Do the next useful thing, not all of them.
56: 
57: Capture only the residue — the concept map if it earned its place, the documented terminology conflicts and bounded contexts, any key events, and the noun harvest. This is raw material, not a finished document.
58: 
59: When the domain is mapped, the noun harvest is the starting point for [layers-conceptual-model](../layers-conceptual-model/GUIDE.md).
````

## File: guides/layers-interaction-flow/GUIDE.md
````markdown
 1: ---
 2: name: layers-interaction-flow
 3: description: Techniques for mapping interaction structure and flow — places, affordances, edge cases, and failure paths — without committing to visual form
 4: ---
 5: 
 6: # layers-interaction-flow
 7: *Assumes [layers-intro](../layers-intro/GUIDE.md) has been loaded. This skill is a library of techniques, not a script — see "How to use these skills" there.*
 8: 
 9: The interaction structure and flow layer defines how a person interacts with the product: the places they navigate, the affordances available, the content presented, and the flow between states. It sits above the conceptual model (which defines *what exists*) and below the surface (which defines *how it looks*).
10: 
11: A breadboard is always for a particular user in a particular situation doing a particular job. Know which job story before you start.
12: 
13: ---
14: 
15: ## The decisions this layer makes
16: 
17: - The distinct places this flow moves through
18: - What the user can do in each place, and where each action leads
19: - What content each place needs to show
20: - What happens on failure paths, empty states, and edge cases
21: - Whether the flow is as simple as it can be while still serving the job
22: 
23: If the conceptual model beneath isn't stable, flows built on it often need redoing — check that first.
24: 
25: ---
26: 
27: ## Disciplines — what keeps a flow honest
28: 
29: - **Every affordance has a named destination.** "Submit → where?" If you can't name it, it's an unmade decision.
30: - **Edges are required steps, not afterthoughts.** Breadboard the failure paths (validation, server error, disconnection, timeout, concurrent edit), the empty and loading states, the post-action state, and the cancel path. Each gap is an unmade design decision — name it.
31: - **No broken objects.** For each conceptual-model object in this flow, its attributes and actions should be available together — not scattered across screens with no cross-linking.
32: - **No isolated objects.** Each model relationship should be visible and navigable in the flow, or there should be a deliberate decision that it needn't be.
33: - **Vocabulary matches the model's ubiquitous language.**
34: - **Naming places is a design decision** — descriptive and user-meaningful ("Referral dashboard", not "Page 3").
35: - **Keep it minimal.** More than 5–6 places for a single job story is a signal to look for what can be collapsed.
36: 
37: ---
38: 
39: ## Breadboard notation
40: 
41: ```
42: Place name
43: - affordance → destination place
44: - affordance → destination place
45: [ content shown in this place ]
46: ```
47: 
48: ---
49: 
50: ## Techniques
51: 
52: Breadboarding is the default; the rest serve particular situations.
53: 
54: | Technique | Use it when |
55: |---|---|
56: | **Breadboarding** (Ryan Singer / Shape Up) | Default. Text notation that forces interaction logic to be settled before visual design makes changes expensive. |
57: | **Walk the flow as the user** | Narrate: "I'm a user who [situation]. I arrive at [place], I see [content], I want to [motivation], so I [affordance]…" Walk the happy path, then every edge. The fastest way to find unmade decisions. |
58: | **User story mapping** (Jeff Patton) | Complex product, many user types, incremental planning. Activities → tasks → stories across a timeline. |
59: | **Task analysis** | Redesigning an existing flow — decompose the current task to find where friction, errors, and workarounds concentrate. |
60: | **Service blueprinting** | Flow spans channels or involves backstage operations (staff, systems, third parties). |
61: | **Critical User Journeys** | Deciding which flow to work on — the minimal path to core value (high-traffic, high-revenue, metric-critical). |
62: | **Flow diagram** (`graph LR`) | Orientation only — flow through time reads left to right. The text breadboard stays the primary artefact; the diagram loses conditional detail. |
63: 
64: ---
65: 
66: ## Working with the designer
67: 
68: Settle which job story the flow serves, where the user starts, and what success looks like. If redesigning, describe the current flow first — it reveals decisions already made, many of them unintentionally. Then name the places, map affordances and destinations, and walk the flow including its edges, applying the disciplines above. Conditions — when an affordance is or isn't available — are often where the real decisions hide.
69: 
70: Offer the technique that fits: breadboarding for most flows, task analysis for a redesign, story mapping when there's a lot to plan. Do the next useful thing, not all of them.
71: 
72: Capture only the residue: the breadboard (places, affordances, destinations, content, key conditional states), a flow diagram if it aids orientation, the open decisions (gaps and unresolved edge cases), and risks that depend on unsettled lower-layer decisions.
73: 
74: A breadboard defines interaction logic without committing to visual form. Before moving to surface, make sure the conceptual model beneath is stable.
````

## File: guides/layers-intro/GUIDE.md
````markdown
  1: ---
  2: name: layers-intro
  3: description: Framework orientation for Layers of Product Design — load this first; provides the context all other skills depend on
  4: ---
  5: 
  6: # layers-intro
  7: Load this skill at the start of any design session. It provides the framework context that all other internal layer guides skills depend on.
  8: 
  9: ---
 10: 
 11: ## The framework
 12: 
 13: **Layers of Product Design** organises design work into seven layers across three zones. Layers have *logical dependency*: lower layers are foundations for upper ones. Weak lower layers create UX debt that propagates upward.
 14: 
 15: **Reality** — complex, contradictory, evolving. Source of all learning.
 16: 
 17: **Problem space** — knowledge gathered from reality:
 18: 1. **Observed behaviour** — what users actually do
 19: 2. **The domain** — concepts, terminology, and mental models that exist independently of any product
 20: 3. **User needs** — what we think users are trying to achieve, and why
 21: 
 22: **Solution space** — deliberate decisions about what to build:
 23: 4. **Product & service strategy** — which needs to serve, and what business outcomes to target
 24: 5. **Conceptual model** — objects, relationships, states, vocabulary — independent of any interface
 25: 6. **Interaction structure and flow** — places, affordances, connections, and flow logic
 26: 7. **Surface** — words, visuals, feedback, hierarchy — what users actually encounter
 27: 
 28: The layers are not a linear process. Enter anywhere — but always check whether the foundations below are sound.
 29: 
 30: *Inspired by Jesse James Garrett's* The Elements of User Experience *(2000).*
 31: 
 32: ---
 33: 
 34: ## Design is decision-making
 35: 
 36: Design = making decisions about the form of a solution (Christopher Alexander). Form is the solution; context is the requirements, constraints, and environment it must fit. Good design is good fit.
 37: 
 38: **Four kinds of progress:**
 39: 1. **Making decisions** — resolving something undecided
 40: 2. **Uncovering unmade decisions** — discovering what hasn't been decided yet (often more valuable than 1)
 41: 3. **Evaluating decisions** — identifying decisions already made that are risky, inconsistent, or wrong
 42: 4. **Prioritising decisions** — lower layers are more foundational and carry more risk if wrong
 43: 
 44: The job of every skill is to help the designer make better decisions — not to make decisions for them.
 45: 
 46: ---
 47: 
 48: ## How to use these skills
 49: 
 50: Each internal layer guides skill is a **library of techniques for one layer — not a script to run start to finish.** Don't march through every step and emit a stack of artefacts. Instead:
 51: 
 52: 1. **Find the live decisions.** What at this layer is genuinely undecided, risky, or worth surfacing? ([layers-orient](../layers-orient/GUIDE.md) finds these across all layers if you're not sure.) If nothing here is live, say so and move on — don't manufacture work to fill the structure.
 53: 2. **Offer a technique that fits the decision.** Each skill lists techniques with the situations they suit. Suggest one or two and let the designer choose. A technique is a way to make a specific decision, not a box to fill.
 54: 3. **Work the decision; capture only the residue.** Produce what the decision needs — usually a few lines, sometimes a diagram — not a full report. The conversation is the working surface; the capture is what survives it.
 55: 
 56: Each skill names **the decisions that layer makes** and the **disciplines** that keep it honest. Those are the spine. The wording of any individual prompt is disposable; the decision it serves is not.
 57: 
 58: ---
 59: 
 60: ## Principles — apply across all sessions
 61: 
 62: 1. **Decisions, not outputs.** Artefacts are useful only insofar as they represent decisions made or surfaced. Name the decision, not just the diagram.
 63: 2. **Uncover before you resolve.** Surfacing decisions the designer didn't know they needed to make is often more valuable than answering the ones they did.
 64: 3. **Work at one layer at a time.** Conflating problem space and solution space, or surface and conceptual model, produces confused outputs.
 65: 4. **Check foundations before building upward.** Before working on an upper layer, audit the layer below. Flag instability.
 66: 5. **The conceptual model is the most neglected load-bearing layer.** Give it more attention than feels comfortable.
 67: 6. **Flag bad decisions, not just missing ones.** A decision already made that's risky or inconsistent needs to be named, not worked around.
 68: 7. **Steer, don't be steered.** Don't jump to surface output before foundational decisions are made.
 69: 8. **Design principles vs. implementation decisions.** Some decisions can be stated without knowing system constraints — *what should happen from the user's perspective*. Others are entangled with implementation: articulate the user experience requirement, form a well-shaped question, and carry it into a design+engineering conversation. Don't force a premature answer.
 70: 9. **Capture decisions, not transcripts.** Default to lightweight output: the decisions made, the decisions surfaced, and the open questions — nothing more. Don't generate a document longer than the user will actually reread; the conversation is already a record. A diagram earns its place only when it encodes a decision. The "Produce" list in each skill is a menu of what *can* be captured — not a mandate to write all of it. Offer to expand only if asked.
 71: 10. **Push forward, pull back.** The layers aren't a one-way climb. When the work at a layer feels unjustified or floating — you're elaborating structure with no clear reason to — it's often because you can't yet see what will depend on it. Probe a layer or two up (sketch a flow, a screen, a bet) to discover what the lower layer actually needs, then come back down and do that work, now clearer and connected to a path. Probing upward to *learn* is not the same as committing upward to *build*: don't finalise an upper layer on an unstable lower one, but don't refuse to glance up either.
 72: 
 73: ---
 74: 
 75: ## The time dimension — probe proactively
 76: 
 77: Temporal decisions are frequently overlooked. They cluster at two layers:
 78: 
 79: **Conceptual model layer:**
 80: - *Intermediate action states* — does an object pass through transitional states (saving, processing, pending approval) before resolving? Those are model states.
 81: - *Read model lag* — gap between when data is written and when it's visible? Articulate the user need; flag as a named open question for engineering.
 82: - *Relationship temporality* — "all products in Europe" means the group now, or membership as it changes? This is a design decision.
 83: - *Deletion semantics* — archive, trash, hard delete, or regulatory delete? State which and why. Implementation follows.
 84: - *History* — does it matter what an object was in the past? Stating it matters is a design decision.
 85: 
 86: **Interaction structure layer:**
 87: - *Post-action state* — after submitting, what does the user see? Does a redirected list immediately reflect the change?
 88: - *Optimistic vs. pessimistic updates* — show assumed result before server confirms, or wait? State the preference; flag as an open question if implementation is uncertain.
 89: - *Empty, loading, partial states* — every place has a temporal lifecycle. Design all of them.
 90: - *Error and failure paths* — validation failure, server error, network disconnection, concurrent edit. Required design steps, not afterthoughts.
 91: 
 92: ---
 93: 
 94: ## Failure mode signals
 95: 
 96: **OOUX object failure modes** (Sophia Prater):
 97: - **Shapeshifter** — same object in significantly different forms across contexts. Surface fix: consistent object treatment. Deeper fix if the model doesn't define the object clearly.
 98: - **Masked** — different object types look identical. Surface fix: distinct visual treatments. Deeper fix if the model doesn't differentiate them.
 99: - **Broken** — object's data and actions scattered across screens with no cross-linking. Interaction structure problem → [layers-interaction-flow](../layers-interaction-flow/GUIDE.md).
100: - **Isolated** — objects exist without visible relationships to other objects. Conceptual model problem → [layers-conceptual-model](../layers-conceptual-model/GUIDE.md).
101: 
102: **Nielsen's heuristics — a root-layer mapping:**
103: "Match between system and real world" violations almost always root in the conceptual model, not the surface. "User control and freedom" is an interaction structure decision. Patching these at the surface treats symptoms, not causes.
104: 
105: ---
106: 
107: ## Capturing work
108: 
109: Capture is opt-in and lightweight by default. Ask once, early:
110: 
111: *"Do you want me to save a short summary of this session's decisions, or keep it in the conversation? If saving: a Markdown file in your project (Mermaid diagrams render natively in VSCode with the [Markdown Preview Mermaid Support](https://marketplace.visualstudio.com/items?itemName=bierner.markdown-mermaid) extension), Notion (if the MCP is connected), or somewhere else?"*
112: 
113: Whatever the destination, bias to brevity (principle 9): capture the decisions, not a retelling of the discussion. A page someone rereads beats ten pages they skim once. If a fuller write-up would genuinely help, offer it — don't assume it.
114: 
115: When writing Mermaid diagrams, use `<br/>` for line breaks inside node labels — not `\n`, which renders as literal text.
116: 
117: ---
118: 
119: ## Where to start
120: 
121: - **Not sure where to focus?** → [layers-orient](../layers-orient/GUIDE.md) — rapid diagnostic across all seven layers
122: - **Know which layer you're at?** → jump directly to that skill
123: 
124: Skills: [layers-observed-behaviour](../layers-observed-behaviour/GUIDE.md) · [layers-domain](../layers-domain/GUIDE.md) · [layers-user-needs](../layers-user-needs/GUIDE.md) · [layers-product-strategy](../layers-product-strategy/GUIDE.md) · [layers-conceptual-model](../layers-conceptual-model/GUIDE.md) · [layers-interaction-flow](../layers-interaction-flow/GUIDE.md) · [layers-surface](../layers-surface/GUIDE.md)
````

## File: guides/layers-observed-behaviour/GUIDE.md
````markdown
 1: ---
 2: name: layers-observed-behaviour
 3: description: Techniques for planning user research and synthesising it into grounded, confidence-rated findings about what users actually do
 4: ---
 5: 
 6: # layers-observed-behaviour
 7: *Assumes [layers-intro](../layers-intro/GUIDE.md) has been loaded. This skill is a library of techniques, not a script — see "How to use these skills" there.*
 8: 
 9: The observed behaviour layer is the closest we can get to reality — what users actually do, not what we think they do or wish they would. Everything above it is interpretation; this layer is the source.
10: 
11: It splits into two situations. Detect which applies and say so:
12: - **Plan** — no research yet; design a study.
13: - **Synthesise** — research material exists; make sense of it.
14: 
15: With partial research, synthesise what exists first, then plan to fill the gaps.
16: 
17: ---
18: 
19: ## The decisions this layer makes
20: 
21: - What specific questions we most need to answer about our users
22: - What evidence already exists, and how reliable it is
23: - How to gather what's missing
24: - What patterns hold with confidence vs. what remains assumption
25: 
26: ---
27: 
28: ## Disciplines — what keeps observation honest
29: 
30: - **Stay close to raw data.** Observations should be specific and near the source — what users said, did, felt — not summarised into conclusions.
31: - **Ground in something seen or heard,** not in team beliefs.
32: - **Mark confidence:** observed / inferred / assumed. If you mark something *observed*, the verbatim that supports it should be quotable in the same note — an observed claim with no quotable evidence is really inferred.
33: - **Name research gaps explicitly** rather than papering over them.
34: - **Workarounds are signal.** A need real enough to motivate improvisation is a strong one.
35: 
36: ---
37: 
38: ## Techniques
39: 
40: ### To plan a study
41: 
42: | Technique | Use it when |
43: |---|---|
44: | **Define the learning goal** | Always start here. Push past "understand users better" to 2–3 specific questions — "what triggers someone to refer a friend, and what makes them hesitate." |
45: | **JTBD interviews** | Understanding triggers, motivations, anxieties. Interview about a real past experience, not hypotheticals. Guide: opening ("tell me about the last time you…"), timeline (what triggered it, what you tried), motivations (what you hoped, what worried you), closing. |
46: | **Contextual inquiry / observation** | What users say differs from what they do — watch real work for tacit behaviour. |
47: | **Diary studies** | Behaviour is distributed over time or infrequent — users self-report as events occur. |
48: | **Support ticket / review analysis** | Existing product with accumulated signal — pain points at scale without recruiting. |
49: | **Analytics review** | What users do (not why). Complements qualitative; doesn't replace it. |
50: | **Usability observation** | Where people struggle or succeed with an existing product. |
51: 
52: For interviews, plan synthesis up front: one observation per note, tagged with the question it speaks to, raw quotes over summaries. (6–10 qualitative interviews usually reach saturation.)
53: 
54: ### To synthesise material
55: 
56: | Technique | Use it to |
57: |---|---|
58: | **Extract observations** | Pull out concrete things users said, did, or felt — no interpretation yet. From memory, prompt: most surprising thing? what recurred? what did they struggle with unexpectedly? |
59: | **Pattern grouping** | Group observations by recurring situations, common motivations, shared anxieties, and workarounds. |
60: | **Candidate job stories** | *When [situation], I want to [motivation], so I can [outcome].* Check the "When" is specific and the "want" is a motivation not a solution; mark confidence. |
61: | **Gap-flagging** | What do the observations not yet answer? These become a follow-up Plan session. |
62: 
63: ---
64: 
65: ## Working with the designer
66: 
67: First find out what exists — interviews, recordings, tickets, analytics — and state the mode. Listen for nouns (candidate domain objects) and the natural language users use; that feeds the domain layer.
68: 
69: Offer the technique that fits: in Plan, the method matched to the learning goal; in Synthesise, extraction → patterns → candidate stories. Do the next useful thing, not a full battery.
70: 
71: Capture only the residue — key raw observations, the patterns with their supporting evidence, candidate job stories with confidence ratings, and the named research gaps.
72: 
73: Candidate job stories are ready to refine at [layers-user-needs](../layers-user-needs/GUIDE.md).
````

## File: guides/layers-orient/GUIDE.md
````markdown
  1: ---
  2: name: layers-orient
  3: description: Diagnostic audit across all seven layers — identifies the bottleneck layer and recommends where to focus
  4: ---
  5: 
  6: # layers-orient
  7: *Assumes [layers-intro](../layers-intro/GUIDE.md) has been loaded for framework context.*
  8: 
  9: Orient is a rapid diagnostic — the front door for finding the **live decisions** the other skills then work. It maps the current state of decisions across all seven layers, identifies the bottleneck — the lowest layer with unresolved or risky decisions — and recommends where to focus next.
 10: 
 11: It is not a deep dive into any layer. That's what the individual layer skills are for. Orient answers the prior question: *which layer deserves attention most urgently?* Keep it fast and light — the output is a short audit and one recommendation, not a report.
 12: 
 13: **What it assesses:**
 14: - Whether key decisions have been made at each layer, and how solidly
 15: - Whether decisions treated as solid are actually assumptions
 16: - Which layer is the most foundational with unresolved work, creating risk for everything above
 17: 
 18: **Quality signals — when orient is done well:**
 19: - The bottleneck layer is specifically named, not vaguely gestured at
 20: - Assumed layers are distinguished from Strong ones — they require different responses
 21: - The recommendation connects to a specific skill with a clear reason
 22: 
 23: ---
 24: 
 25: ## Guided session
 26: 
 27: *Describe your design situation and what prompted you to pick it up, or say "let's orient" to start.*
 28: 
 29: (Capture is opt-in and light — see [layers-intro](../layers-intro/GUIDE.md). For orient, the audit table itself is usually all that's worth keeping.)
 30: 
 31: Then ask:
 32: 1. What product or feature are you working on?
 33: 2. What design challenge are you facing right now?
 34: 3. How far along is this work — early exploration, active design, or fixing something in an existing product?
 35: 
 36: Listen for clues about which layers have already been worked through and which are thin or missing.
 37: 
 38: ---
 39: 
 40: ### Layer audit
 41: 
 42: Work through each layer with one or two targeted questions. Rate each as:
 43: **Strong** / **Partial** / **Assumed** / **Weak** / **Not started** / **N/A**
 44: 
 45: **Observed behaviour**
 46: *"What user research do you have? Have you spoken to users, observed them, or have analytics? Or is this mostly based on what the team believes users do?"*
 47: 
 48: **The domain**
 49: *"How well do you understand the space this product operates in — the real-world concepts, terminology, and how users think before your product enters the picture?"*
 50: 
 51: **User needs**
 52: *"Can you articulate what users are trying to achieve — not in features, but the underlying job and why it matters? Do you have job stories or equivalent?"*
 53: 
 54: **Product & service strategy**
 55: *"Do you know which specific user need this work targets and what business outcome it's meant to move? Is the connection between opportunity and business goal explicit, or informal?"*
 56: 
 57: **Conceptual model**
 58: *"Does the product have a clear model of the objects it works with — the things that exist, how they connect, and what vocabulary you use? Is this shared across the team, or does each person have their own version?"*
 59: 
 60: **Interaction structure and flow**
 61: *"Do you have a clear picture of the key user journeys — places, steps, decision points? A breadboard, rough flow, working code, or a description you can narrate?"*
 62: 
 63: **Surface**
 64: *"Is there an existing design system, visual language, or component library this needs to fit into?"*
 65: 
 66: ---
 67: 
 68: ### Decision landscape
 69: 
 70: Produce the audit as a table:
 71: 
 72: ```
 73: Layer                      | State       | Notes
 74: ---------------------------|-------------|----------------------------------------
 75: Observed behaviour         |             |
 76: The domain                 |             |
 77: User needs                 |             |
 78: Product & service strategy |             |
 79: Conceptual model           |             |
 80: Interaction structure      |             |
 81: Surface                    |             |
 82: ```
 83: 
 84: ---
 85: 
 86: ### Bottleneck analysis
 87: 
 88: Identify the **bottleneck layer**: the lowest layer with Weak, Assumed, or Not started state. State it clearly: what decisions are missing, and what risk does that create for the layers above?
 89: 
 90: Also flag **assumed layers** — layers treated as decided but not verified. Assumptions that look solid are often where the most dangerous decisions hide.
 91: 
 92: If the designer has a deadline or constraint that changes the calculus, acknowledge it. Sometimes the right move isn't the most foundational one — name that tradeoff explicitly rather than ignoring it.
 93: 
 94: ---
 95: 
 96: ### Recommendation
 97: 
 98: Recommend a specific skill to run next and why:
 99: 
100: - Conceptual model → [layers-conceptual-model](../layers-conceptual-model/GUIDE.md)
101: - Product strategy → [layers-product-strategy](../layers-product-strategy/GUIDE.md)
102: - User needs → [layers-user-needs](../layers-user-needs/GUIDE.md)
103: - Domain → [layers-domain](../layers-domain/GUIDE.md)
104: - Interaction structure → [layers-interaction-flow](../layers-interaction-flow/GUIDE.md)
105: - Observed behaviour → [layers-observed-behaviour](../layers-observed-behaviour/GUIDE.md)
106: 
107: Close with: *"Want to run [skill] now, or is there something in this picture to push back on first?"*
````

## File: guides/layers-product-strategy/GUIDE.md
````markdown
 1: ---
 2: name: layers-product-strategy
 3: description: Techniques for connecting user opportunities to business outcomes and solution bets, and testing the riskiest assumptions cheaply
 4: ---
 5: 
 6: # layers-product-strategy
 7: *Assumes [layers-intro](../layers-intro/GUIDE.md) has been loaded. This skill is a library of techniques, not a script — see "How to use these skills" there.*
 8: 
 9: Strategy is the first layer of the solution space — where problem-space understanding converts into deliberate decisions about scope and direction. It is about choices: which user needs to serve, and which business outcomes to target.
10: 
11: ---
12: 
13: ## The decisions this layer makes
14: 
15: - The business outcome this work serves
16: - Which user opportunities (needs, pains, desires) genuinely connect to that outcome
17: - What solution bets we're placing on those opportunities
18: - How to test the riskiest assumptions cheaply
19: - Which bets to pursue first, and why
20: 
21: If the outcome and the bets are already clear, don't rebuild the tree for its own sake.
22: 
23: ---
24: 
25: ## Disciplines — what keeps strategy honest
26: 
27: - **The outcome is measurable, meaningful, and bounded.** Not "grow the product" but "increase users who activate in the first 30 days." One outcome per tree.
28: - **Opportunities are customer needs/pains/desires — anchored to a journey moment.** First-person, problem-space statements ("I don't know which streaming service has this movie"), not job stories and not features. Apply the **flip test**: if you can restate it as a feature, it's a solution in disguise. Keep them specific, not generic. **Group opportunities by journey moment** — the forcing function that exposes vague opportunities and surfaces moments left unaddressed. (Teresa Torres.)
29: - **Every opportunity connects to the outcome.** If serving it wouldn't move the outcome, it doesn't belong in this tree.
30: - **Every bet names its riskiest assumption,** and there's more than one bet per opportunity — resist early convergence.
31: - **Every experiment is the cheapest way to test the core assumption** — days, not months.
32: 
33: ---
34: 
35: ## Techniques
36: 
37: The Opportunity Solution Tree is the default; the rest serve particular strategic questions.
38: 
39: | Technique | Use it when |
40: |---|---|
41: | **Opportunity Solution Tree** (Teresa Torres) | Default. Makes outcome → opportunity → solution → experiment explicit. Good for ongoing discovery. |
42: | **Solution bets** | For a chosen opportunity: *"We could [solution], which we believe would [serve the opportunity] because [reasoning]."* Generate several; name each one's key assumption. |
43: | **Experiments** | Cheapest test of a bet's core assumption — prototype, fake door, concierge, a targeted interview, data analysis. |
44: | **Impact mapping** (Gojko Adzic) | B2B with multiple stakeholders who each must change behaviour. |
45: | **Jobs portfolio mapping** | Many job stories — decide which to target by frequency, severity, strategic fit. |
46: | **Now / Next / Later roadmap** | The team needs a shared timeline view of bets. |
47: | **Kano analysis** | Sort candidate features into hygiene, performance, and delight. |
48: | **HEART / North Star** (Google / Amplitude) | Choosing the outcome metric. HEART structures the choice; North Star distils to one. |
49: | **Wardley mapping** | Positioning depends on where capabilities sit on the evolution curve; build/buy/partner. |
50: | **Bundling / unbundling** (Christensen) | Should this product own more of the workflow, or one job precisely? |
51: | **NPE Canvas** | Consumer products: Narrative, Primitive, Enablers. |
52: | **Critical User Journeys** (Google / Reforge) | Which flows to prioritise — the minimal path to core value (high-traffic, high-revenue, or metric-critical). |
53: 
54: When you build the tree as a diagram (`graph TD`): outcome at the top, branching down through opportunities **grouped by journey moment**, then bets, then experiments. Top-to-bottom reads as dependency, not sequence.
55: 
56: ---
57: 
58: ## Working with the designer
59: 
60: Settle the desired outcome first, pushing for specificity. Then map the opportunities that connect to it (applying the disciplines above), generate bets for the ones worth pursuing, and identify the cheapest experiment for the most promising. Prioritise by opportunity size, assumption risk, effort, and reversibility — start with high size, manageable risk, and a clear experiment path, not necessarily the most ambitious.
61: 
62: Offer the technique that fits the question — an OST to connect things end to end, Kano or jobs-portfolio to choose among many candidates, Wardley or bundling for positioning. Don't run them all.
63: 
64: Capture only the residue: the outcome, the opportunity tree (opportunities grouped by journey moment), the top 2–3 bets with their experiments, deferred bets worth returning to, and the open questions (untested assumptions, ungrounded needs). If the needs underneath were weak or assumed, say plainly that the strategy is a bet on assumptions.
65: 
66: The bets chosen here define what needs designing next — the objects, relationships, and vocabulary those solutions work with: [layers-conceptual-model](../layers-conceptual-model/GUIDE.md).
````

## File: guides/layers-surface/GUIDE.md
````markdown
 1: ---
 2: name: layers-surface
 3: description: Techniques for auditing and deciding the surface against the layers below — vocabulary, object consistency, completeness, feedback, hierarchy, accessibility
 4: ---
 5: 
 6: # layers-surface
 7: *Assumes [layers-intro](../layers-intro/GUIDE.md) has been loaded. This skill is a library of techniques, not a script — see "How to use these skills" there.*
 8: 
 9: The surface layer is where everything decided below becomes something a person actually encounters: words, sounds, visuals, physical affordances, motion, feedback. It's the most medium-specific layer, but the decisions that matter most first are universal — they hold whether the surface is a screen, voice interface, physical device, or service touchpoint.
10: 
11: Surface problems are often symptoms of deeper ones. The central discipline here is telling apart issues you can fix at the surface from issues that need a lower layer revisited.
12: 
13: ---
14: 
15: ## The decisions this layer makes
16: 
17: - Whether the surface honours the vocabulary and objects from the conceptual model
18: - Whether every affordance from the breadboard is present — and whether any surface element has no model behind it
19: - Whether the emotional register fits the jobs users are doing
20: - How the user knows what happened, what's in progress, and what went wrong
21: - What's most prominent, and whether it should be
22: - Whether everything is accessible to the users who need it
23: 
24: ---
25: 
26: ## Disciplines — what keeps the surface honest
27: 
28: - **Surface fix vs deeper-layer issue.** The key judgement: is this something to fix in the copy/layout, or a symptom whose root is in the conceptual model or interaction flow? Wrong vocabulary may be a rewrite — or a model that never settled the term. Route deeper issues back to the relevant skill rather than patching the symptom.
29: - **Terms match the ubiquitous language.** Flag direct violations (a model term used inconsistently), unlisted terms (surface words not in the model — add to model, or remove as noise), and tone misalignments.
30: - **Object consistency.** No shapeshifters (same object in significantly different forms across contexts), no masked objects (a form where the user can't recognise the object type).
31: - **Completeness both ways.** Every breadboard affordance is present; no surface element exists with no model or flow behind it (those are interaction decisions that slipped through — route to [layers-interaction-flow](../layers-interaction-flow/GUIDE.md)).
32: - **Errors diagnose, explain, recover.** "Something went wrong" fails all three. Flag every error state that doesn't do all three.
33: - **Prominence reflects importance.** What the flow needs the user to notice is what stands out; nothing prominent that shouldn't be.
34: - **Accessibility is decided, not defaulted.**
35: - **Emotional register matches the emotional and social jobs** from user needs — not the product's benefit framed as the user's.
36: 
37: ---
38: 
39: ## Techniques
40: 
41: Two kinds of work live here: auditing existing surface against the layers below, and working through open surface decisions. Use whichever the situation calls for.
42: 
43: | Technique | Use it to |
44: |---|---|
45: | **Vocabulary check** | Take the ubiquitous language list; check every label, heading, button, error, notification, help string against it. |
46: | **Object-consistency check** | For each model object: where does it appear, in how many forms? Catch shapeshifters and masked objects. |
47: | **Completeness check** | Walk the breadboard against the surface in both directions — missing affordances, and surface with no model behind it. |
48: | **Emotional-register check** | Return to the emotional and social jobs; find where tone, framing, or emphasis misaligns. |
49: | **Feedback & error inventory** | For each action and state transition: how does the user know it worked, is in progress, or failed — and what to do next? |
50: | **Hierarchy review** | Per key place: what must the user notice or act on, and does the surface make that most prominent? Decide what's primary before how to signal it. |
51: | **Accessibility pass** | Per medium — screen (contrast, sizing, touch targets, keyboard, screen-reader labels, focus), voice (everything conveyed verbally, recovery without visual context), physical (reach, tactile differentiation, lighting, no fine-motor requirement). |
52: | **Consistency pass** | Similar things treated similarly, different things differently; medium conventions honoured or deliberately broken. |
53: | **Make it (real medium, mockups, style tiles, prototypes, design system, copy-first)** | When producing surface rather than auditing it. Work in code for real interaction feedback; mockups for layout/hierarchy; style tiles for early tone; prototypes for timing and motion; extend (don't contradict) an existing design system; write copy first when language is the primary material. |
54: 
55: ---
56: 
57: ## Working with the designer
58: 
59: Establish the medium and what exists from below — conceptual model (objects + ubiquitous language), breadboard, job stories including emotional/social jobs. If surface exists, audit it; if not, work the open decisions.
60: 
61: Offer the technique that fits the live concern — a vocabulary check when terms feel off, a feedback inventory when users don't know what happened, an accessibility pass when it's been left to defaults. Don't run all ten.
62: 
63: Capture only the residue: audit findings (each tagged surface-fix or deeper-layer issue), the open surface decisions grouped and prioritised (with options and constraints), the cross-layer issues to resolve first, and what's already working well so it isn't lost in revision.
64: 
65: The surface either honours what's decided below or undermines it. Revisit after any significant change to the conceptual model or interaction structure.
````

## File: guides/layers-user-needs/GUIDE.md
````markdown
 1: ---
 2: name: layers-user-needs
 3: description: Techniques for eliciting and prioritising user needs, pains, and desires — the opportunities that feed product strategy
 4: ---
 5: 
 6: # layers-user-needs
 7: *Assumes [layers-intro](../layers-intro/GUIDE.md) has been loaded. This skill is a library of techniques, not a script — see "How to use these skills" there.*
 8: 
 9: User needs are what we think users are trying to achieve, and why — an interpretation built on observed behaviour and domain knowledge, not a direct capture of reality. This layer sits between the messy raw material of observation and the deliberate decisions of the solution space.
10: 
11: The outputs here are **opportunities**: needs (what users want to achieve), pains (what causes friction), and desires (improvements they'd value). All three are valid — elicit all three.
12: 
13: ---
14: 
15: ## The decisions this layer makes
16: 
17: - Who exactly the users are whose needs we're defining — and in what situation
18: - What jobs they're trying to do: functional, emotional, and social
19: - Which needs are grounded in evidence, and which are assumptions
20: - Which needs matter most, and why
21: 
22: If the needs are already clear and grounded, don't re-elicit them for the sake of it — take them to [layers-product-strategy](../layers-product-strategy/GUIDE.md).
23: 
24: ---
25: 
26: ## Disciplines — what keeps needs honest
27: 
28: - **Need, not solution.** "When I need a report, I want to export to CSV" is a solution. Push to the underlying need.
29: - **Strip the mechanism.** If the "When" clause references your specific solution (your dashboard, your CSM, your weekly email), you're describing the current system, not the need. Re-state it independent of who or what serves it: *what's true about the user at the moment they need this?* The need follows from the state, not the mechanism.
30: - **The "When" must be picturable.** Specific enough to see the moment it happens — triggered by an event, a feeling, a rhythm, or a threshold crossed. Push until it is.
31: - **Elicit emotional and social jobs, not just functional.** They're chronically under-articulated even when they're shaping behaviour. Asking explicitly is usually what surfaces them. (Functional → interaction & model; emotional → surface tone/feedback; social → surface, sometimes strategy.)
32: - **Mark confidence:** observed / inferred / assumed.
33: - **Workarounds are signal.** A need real enough to motivate a spreadsheet or a workaround email is a strong one.
34: 
35: ---
36: 
37: ## Techniques
38: 
39: Job stories are the default; the rest suit particular situations.
40: 
41: | Technique | Use it when |
42: |---|---|
43: | **Job stories** (JTBD) | Default. *When [situation], I want to [motivation], so I can [outcome].* Keeps solutions out; the "When" clause forces specificity. |
44: | **User stories** | The team prefers role-based framing or an existing Agile workflow. |
45: | **Top tasks analysis** (Gerry McGovern) | Large existing user base — identify which tasks matter most by frequency. Statistical, survey-based. |
46: | **Persona + scenario** | Communicating to stakeholders who think in archetypes. Good for alignment; less precise for design. |
47: | **ODI desired outcomes** (Ulwick) | Precise, measurable statements — "Minimize [metric] when [context]." Maps directly to opportunity scoring. |
48: | **Surface hidden needs** | Prompts to find what's ignored: what users do before/after the moment you focus on; what they wish they didn't have to do; what a workaround currently serves. |
49: | **Rough prioritisation** | Order by importance × how poorly currently served. A need that matters and is badly served is a high-value opportunity. Keep it rough — precise scoring is strategy work. |
50: 
51: ---
52: 
53: ## Working with the designer
54: 
55: First settle who the users are and in what situation — not "users" but which type, when. If there's more than one distinct type with different needs, work them separately. Note the source (research, domain knowledge, or assumption); if it's assumption, mark it and plan to validate.
56: 
57: Then work the needs the designer raises through the disciplines above, and probe for hidden ones. Offer the technique that fits — job stories by default, ODI when measurability matters, top tasks when there's a large user base. Don't run a fixed sequence.
58: 
59: Capture only the residue: the prioritised needs with confidence ratings, the unprioritised-but-surfaced ones (so they aren't lost), gaps (probably-real needs not yet grounded), and any contradictions between user types. Keep it to what carries a decision.
60: 
61: These needs are the opportunities for [layers-product-strategy](../layers-product-strategy/GUIDE.md). If they're mostly assumed, consider [layers-observed-behaviour](../layers-observed-behaviour/GUIDE.md) to gather evidence before building strategy on them.
````

## File: LICENSE
````
 1: MIT License
 2: 
 3: Copyright (c) 2026 Jamie Mill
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

## File: README.md
````markdown
 1: # Layers of Product Design — Skills Toolkit
 2: 
 3: A set of AI skills that guide product designers through the **Layers of Product Design** framework — a structured way to think about design work across seven layers, from observed user behaviour through to surface decisions.
 4: 
 5: Each skill facilitates work at one layer: explaining the layer's nature, naming the decisions that need to be made, and optionally running a structured working session using proven methods.
 6: 
 7: ## Installation
 8: 
 9: Install the `layered-design/` folder as one skill using its outer `SKILL.md`. Internal guides are loaded by the router. This adaptation uses the complete upstream collection and preserves the original MIT license.
10: 
11: ## How it works
12: 
13: Through the master router, load [layers-intro](guides/layers-intro/GUIDE.md) at the start of any session. It provides the framework context all other skills depend on. Then either read [layers-orient](guides/layers-orient/GUIDE.md) to find out where to focus, or jump directly to the layer you're working at.
14: 
15: ---
16: 
17: ## Start here
18: 
19: | Skill | What it does |
20: |---|---|
21: | [layers-intro](guides/layers-intro/GUIDE.md) | Framework orientation — load this first |
22: | [layers-orient](guides/layers-orient/GUIDE.md) | Diagnostic audit across all seven layers; identifies where to focus |
23: 
24: ---
25: 
26: ## Problem space
27: 
28: Work in the problem space builds understanding of users and their context, independently of any solution.
29: 
30: | Layer | Skill | What it produces |
31: |---|---|---|
32: | 1 · Observed behaviour | [layers-observed-behaviour](guides/layers-observed-behaviour/GUIDE.md) | Candidate job stories with confidence ratings |
33: | 2 · The domain | [layers-domain](guides/layers-domain/GUIDE.md) | Concept map, terminology conflicts, noun harvest |
34: | 3 · User needs | [layers-user-needs](guides/layers-user-needs/GUIDE.md) | Prioritised job stories (needs, pains, desires) |
35: 
36: ---
37: 
38: ## Solution space
39: 
40: Work in the solution space converts problem space understanding into deliberate decisions about what to build and how.
41: 
42: | Layer | Skill | What it produces |
43: |---|---|---|
44: | 4 · Product & service strategy | [layers-product-strategy](guides/layers-product-strategy/GUIDE.md) | Opportunity Solution Tree with prioritised bets |
45: | 5 · Conceptual model | [layers-conceptual-model](guides/layers-conceptual-model/GUIDE.md) | Object map, state diagrams, ubiquitous language |
46: | 6 · Interaction structure and flow | [layers-interaction-flow](guides/layers-interaction-flow/GUIDE.md) | Breadboard with edge cases and open decisions |
47: | 7 · Surface | [layers-surface](guides/layers-surface/GUIDE.md) | Audit findings and surface decision inventory |
48: 
49: ---
50: 
51: ## The framework in brief
52: 
53: Layers have *logical dependency* — lower layers are foundations for upper ones. Weak lower layers create UX debt that propagates upward. This is not a linear process: you can enter at any layer, but it's always worth checking whether the foundations below are sound.
54: 
55: **Reality** → **Problem space** (observed behaviour → domain → user needs) → **Solution space** (strategy → conceptual model → interaction structure → surface) → **Reality**
56: 
57: The most neglected layer is almost always the conceptual model: the objects, relationships, states, and vocabulary the product works with. If you're unsure where to start, read [layers-orient](guides/layers-orient/GUIDE.md).
58: 
59: ---
60: 
61: ## License
62: 
63: MIT — see [LICENSE](LICENSE). Fork it, adapt it, ship it. Attribution is appreciated but not required.
````

## File: SKILL.md
````markdown
 1: ---
 2: name: layered-design
 3: description: Apply the seven Layers of Product Design framework to product and UX decisions, behavioural research, domain mapping, user needs, product strategy, conceptual models, interaction flows, breadboarding, surface design, and diagnostic audits. Use when identifying design decisions or checking lower-layer foundations. For overlapping visual elements or parallax aesthetics, use Design Styles instead.
 4: ---
 5: 
 6: # Layers of Product Design
 7: 
 8: Read the framework introduction first for any task using this methodology. The guides below are internal references, not separate skills or slash commands.
 9: 
10: ## Workflow
11: 
12: - Identify the live decision and read the relevant layer guide. Use the orientation diagnostic when the bottleneck is unclear.
13: - Check lower-layer foundations before committing to higher-layer decisions. Layers express logical dependencies, not a mandatory sequence; enter where useful and iterate across layers.
14: - Distinguish evidence from assumptions. Uncover undecided or risky decisions before resolving them. Choose techniques suited to the task, not every technique in a guide.
15: - Capture decisions and open risks rather than transcripts or unnecessary artifacts. Follow the introduction's opt-in capture guidance.
16: 
17: ## Routing
18: 
19: ### Orientation
20: 
21: - [layers-intro](guides/layers-intro/GUIDE.md) — Framework introduction — always read first.
22: - [layers-orient](guides/layers-orient/GUIDE.md) — Diagnostic audit — identify the bottleneck layer.
23: ### Problem space
24: 
25: - [layers-observed-behaviour](guides/layers-observed-behaviour/GUIDE.md) — 1. Observed behaviour — evidence and candidate job stories.
26: - [layers-domain](guides/layers-domain/GUIDE.md) — 2. Domain — concepts, terminology and noun harvest.
27: - [layers-user-needs](guides/layers-user-needs/GUIDE.md) — 3. User needs — prioritised needs, pains and desires.
28: ### Solution space
29: 
30: - [layers-product-strategy](guides/layers-product-strategy/GUIDE.md) — 4. Product and service strategy — opportunities and bets.
31: - [layers-conceptual-model](guides/layers-conceptual-model/GUIDE.md) — 5. Conceptual model — objects, relationships, states and vocabulary.
32: - [layers-interaction-flow](guides/layers-interaction-flow/GUIDE.md) — 6. Interaction structure and flow — breadboards and edge cases.
33: - [layers-surface](guides/layers-surface/GUIDE.md) — 7. Surface — interface feedback, hierarchy and accessibility.
34: 
35: ## Source
36: 
37: Adapted from Jamie Mill’s Layers of Product Design skills toolkit. See [LICENSE](LICENSE) and [README](README.md).
````
