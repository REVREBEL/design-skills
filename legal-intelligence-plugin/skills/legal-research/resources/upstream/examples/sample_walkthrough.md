> **Historical v2 illustration only:** The following examples may contain old output representations. They are not live v3 outputs or evidence of verified legal authority. Generate new results using the v3 scripts and verify all source material.

# Comprehensive End-to-End Walkthrough: Legal Research Skill v2.0

## Scenario Overview
Researching **Employment Retaliation & The Pretext / Honest Belief Doctrine** in the Seventh Circuit and before the Illinois Human Rights Commission (IHRC).

---

## 1. Mode 1: Neutral Research Workflow

### Pre-Search Orientation
* **Statutory Baseline**: Illinois Human Rights Act, 775 ILCS 5/6-101 (Retaliation); Title VII of the Civil Rights Act of 1964, 42 U.S.C. § 2000e-3.
* **Secondary Sources**: *Employment Discrimination Law* (Lindemann & Grossman); *Am. Jur. 2d Job Discrimination* §§ 240–255.
* **West Key Number Harvest**: Topic 78 (Civil Rights), Key Number 1252 (Pretext in Retaliation).

### Query Generation
```
Westlaw: "retaliatory discharge" /p (pretext! /s (proffer! OR articulat!)) /p "honest belief" % "class action"
Lexis+:  "retaliatory discharge" W/P (pretext! W/S (proffer! OR articulat!)) W/P "honest belief" AND NOT "class action"
CourtListener: "retaliatory discharge" AND "pretext" AND "honest belief" court:ca7
IHRC Portal: "retaliatory discharge" AND "pretext" AND "Recommended Order"
```

### Precedent Audit (Safeguarded)
```json
{
  "case_citation": "495 F.3d 761 (7th Cir. 2007)",
  "case_name": "United States v. Villegas",
  "authority_weight": "Mandatory",
  "citator_verification_status": "unavailable",
  "treatment_notes": "Citator service (KeyCite/Shepard's) not connected. Status cannot be verified automatically.",
  "is_holding": true,
  "verification_metadata": {
    "verification_method": "AuthorityVerificationPipeline.v2",
    "source_origin": "independently_retrieved",
    "pinpoint_citation": "495 F.3d at 766",
    "verbatim_quote": "Pretext requires proof that the employer's explanation was a lie."
  }
}
```

---

## 2. Mode 2: Adversarial Argument Analysis

### Source Under Review: Opponent's Motion for Summary Judgment
*Opponent Claim*: "Plaintiff's claim fails because Defendant subjectively believed Plaintiff was tardy, and under Seventh Circuit precedent, subjective belief completely bars any inquiry into pretext."

### Analytical Audit (Applying Frameworks 1 & 2)
1. **Main Claim**: Defendant's subjective belief bars pretext inquiry.
2. **Hidden Assumption**: Assumes that any subjective assertion by a supervisor, even if contradicted by electronic badge logs, must be credited as an "honest belief."
3. **Weak Link / Reasoning Gap**: Under controlling Seventh Circuit law, an honest belief must be genuinely held and grounded in actual information, not bad faith fabrication or post-hoc rationalization (*pretext requires proof that the reason was a dishonest explanation*).
4. **Counterargument**: Pretext can be established by demonstrating that the proffered reason has no basis in fact or was factually baseless at the time of decision.

---

## 3. Mode 3: Advocacy Drafting (CREAC Synthesis)

### Option A: Respondent / Defendant Posture
```markdown
### ARGUMENT: COMPLAINANT FAILS TO ESTABLISH PRETEXT UNDER THE HONEST BELIEF DOCTRINE

[C] The Administrative Law Judge should enter a Recommended Order and Decision dismissing Complainant's retaliation claim because Complainant offers no evidence that Respondent's performance-based termination was pretextual.

[R] Under the Illinois Human Rights Act and controlling Seventh Circuit jurisprudence, once an employer articulates a legitimate, non-discriminatory explanation, the burden rests on the complainant to establish pretext. Pretext requires showing that the employer's explanation was a lie, not merely that the decision was mistaken or unfair.

[E] As the Seventh Circuit reaffirmed, "pretext involves more than just faulty reasoning... the question is not whether the employer's decision was wise, but whether it was an honest explanation." In Flores v. Crystal Windows (ALS No. 25-0354), the Commission affirmed dismissal where contemporaneous warnings documented missed deliverables.

[A] Here, Respondent introduced three contemporaneous written warnings regarding missed project deadlines. Complainant's subjective disagreement does not establish that the decision-maker lied.

[C] The complaint must be dismissed with prejudice.
```

### Option B: Complainant / Plaintiff Posture
```markdown
### ARGUMENT: RESPONDENT'S CONTRADICTORY AND SHIFTING EXPLANATIONS ESTABLISH PRETEXT

[C] Complainant has produced sufficient evidence of pretext to overcome Respondent's summary dismissal motion because Respondent's articulated reasons are factually inconsistent and shifting.

[R] While an honest belief defeats pretext, "substantial changes over time in the employer's rationale support an inference that the explanation is a pretext for prohibited retaliation." Where an employer's stated grounds conflict with contemporaneous documentary records, the issue of honest belief presents a genuine issue of material fact.

[E] In Seventh Circuit precedent, when an employer initially cites budget cuts and later asserts performance deficiencies after protected filing, a trier of fact is entitled to disbelieve the employer's post-hoc rationalization.

[A] Here, Respondent initially informed Complainant that her layoff was due to corporate restructuring, but subsequent to Complainant's IDHR filing, manufactured allegations of tardiness that are refuted by electronic security records.

[C] Complainant is entitled to proceed to a full evidentiary hearing.
```
