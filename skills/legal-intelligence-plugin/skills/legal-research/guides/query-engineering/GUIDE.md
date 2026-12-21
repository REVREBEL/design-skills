# Source methodology (original research layer)

Apply the shared operating contract first; examples and database syntax are research leads, not verified current law. Do not assume the source examples apply to your forum.

# Layer 2: Platform-Specific Query Engineering

## Purpose
Surfaces on-point controlling precedents, appellate decisions, and administrative enforcement orders by leveraging platform-specific Boolean and proximity operators.

## Supported Platform Syntaxes

### 1. Westlaw
* **Paragraph Proximity (`/p`)**: Terms must appear in the same paragraph (essential for linking legal concepts with standards of review).
* **Sentence Proximity (`/s`)**: Terms must appear in the same sentence.
* **Word Proximity (`/n` or `+n`)**: Within `n` words (`+n` requires term1 to precede term2).
* **Exclusion (`%`)**: But not / exclude terms.
* **Wildcards**: `!` (root expander), `*` (character wildcard).
* *Template Query*: `"[core issue]" /p ([sub-element 1] OR [sub-element 2]) /s [standard term] % "[excluded concept]"`

### 2. Lexis+
* **Paragraph Proximity (`W/P`)**: Within same paragraph.
* **Sentence Proximity (`W/S`)**: Within same sentence.
* **Word Proximity (`W/n` or `PRE/n`)**: Within `n` words (`PRE/n` enforces order).
* **Exclusion (`AND NOT`)**: Exclude terms.
* **Wildcards**: `!` (root expander), `?` (single character).
* *Feature*: Use "Search Within Results" iteratively to narrow large result sets.

### 3. vLex / Fastcase
* **UPPERCASE REQUIREMENT**: Boolean operators MUST BE IN ALL CAPS (`AND`, `OR`, `AND NOT`).
* **Default Proximity (`[ ]`)**: Brackets search within default 30 words (e.g., `[damages compensation]`).
* **Custom Proximity (`[ ]/N`)**: Brackets with `/N` search within `N` words (e.g., `[negotiation performance]/5`).
* **Wildcards**: `*` for root variations.
* **Jurisdictional Filters**: Use dropdown arrows on search bar to isolate regional circuits or state courts.

### 4. CourtListener (Free Law Project)
* **Keyword & Exact Phrase**: Double quotes for terms of art.
* **Court Filter**: `court:[slug]` (e.g., `court:ca7` for 7th Circuit, `court:scotus` for Supreme Court).
* **Citation Search**: `cites:[opinion_id]` to find all opinions citing a target precedent.
* **RECAP PACER Dockets**: Search docket entries and trial motion filings.

### 5. Google Scholar
* Select "Case law" radio button.
* Select federal or state court groupings.
* Standard Boolean: `AND`, `OR`, double quotes for phrases.
* Leverage "How Cited" to mine verbatim judicial quotes and subsequent treatment snippets.

### 6. IHRC Administrative Law Decisions Repository
* **Direct Case Lookup**: Search by ALS Case # (e.g., `25-0354`, `26-0377`) or IDHR Charge Number.
* **Keyword Portal Search**: Enter core terms (e.g., `"pretext" AND "reasonable accommodation"`).
* **Document Type Triage**: Identify Recommended Orders and Decisions (ROD), Commission Final Decisions, or Non-Exception Enforceable (NNE) adoptions.
