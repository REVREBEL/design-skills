# Source methodology (original research layer)

Apply the shared operating contract first; examples and database syntax are research leads, not verified current law. Do not assume the source examples apply to your forum.

# Layer 3: Authority Scrutiny & Precedent Validation

## Purpose
Prevents citing invalid, overturned, distinguishable, or out-of-jurisdiction cases. Enforces a strict five-stage gatekeeper audit before any authority can be presented to a court or administrative tribunal.

## Five-Stage Scrutiny Gates

### 1. Constitutional Federalism & Jurisdictional Lineage
* **Primary vs. Secondary**: Is it primary law (binding/persuasive) or secondary analysis (persuasive only)?
* **Mandatory (Binding) Precedent Criteria**:
  1. Same jurisdiction.
  2. Higher tribunal in direct vertical line of appeal.
     - Supreme Court binds all federal and state courts on federal questions.
     - Federal Circuit Courts (e.g., 7th Circuit) bind District Courts within their geographic circuit, but are persuasive in other circuits.
* **Choice of Law Exception**: When federal courts adjudicate state-law claims (e.g., diversity jurisdiction or supplemental jurisdiction), decisions of the state's highest court are **mandatory** authority on state law questions.
* **Administrative Status (e.g., IHRC)**:
  - An Administrative Law Judge's (ALJ) Recommended Order and Decision (ROD) is interlocutory until reviewed by the Commission, adopted as an uncontested order, or made a Non-Exception Enforceable (NNE) order.

### 2. Citator Treatment & Negative History Verification
* **Verification Status Rules (CRITICAL)**:
  - `verified`: Authority has been checked against an active citator database (KeyCite, Shepard's, or CourtListener citator) with confirmed status.
  - `unverified`: Authority was retrieved or supplied, but has not yet undergone live citator validation.
  - `unavailable`: External citator service (e.g., KeyCite, Shepard's) was not queried or is not connected. **Do not fabricate positive treatment!**
  - `requires_manual_review`: Cautionary flags, distinguishing treatment, or negative citing references detected.
* **Negative Treatment Risk**:
  - Overruled (expressly or implicitly).
  - Vacated, reversed, or questioned.
  - Superseded by constitutional amendment or legislative statutory revision.

### 3. Procedural Posture Congruence
* The standard of review must match the instant procedural stage:
  - Do NOT cite a Rule 56 summary judgment standard ("genuine dispute of material fact") to argue a Rule 12(b)(6) motion testing the plausibility of complaint pleadings.
  - Match administrative review standards (manifest weight of evidence, arbitrary and capricious, or de novo legal questions).

### 4. Holding vs. Obiter Dicta
* **Holding (*Ratio Decidendi*)**: The rule of law necessary to resolve the actual controversy before the court. Only holdings constitute binding precedent.
* **Dicta (*Obiter Dicta*)**: Incidental judicial remarks, musings, or hypotheticals. Dicta carries persuasive weight at best and cannot bind lower courts.

### 5. Material Factual Alignment
* Determine whether the client's material operative facts are analogous or distinguishable under the controlling multi-factor or element-based legal test.


> **Implementation boundary (v3):** The Python helper cannot verify an authority or a quotation and does not perform full legal reasoning. Use source documents and authorized external services for substantive analysis and verification; treat helper results as unverified.
