# Legal Intelligence 0.1.0 — evaluation release

14 discoverable skills; each carries its own operating contract, guides, templates and metadata. Install using a compatible local plugin loader or individually copy each `skills/<name>` directory. Manifests follow the supplied plugin examples; actual installation not tested.

- [Legal Research](skills/legal-research/SKILL.md): Research legal questions, frame issues, construct database-specific queries, discover primary authorities and research employment law across jurisdictions.
- [Legal Reasoning](skills/legal-reasoning/SKILL.md): Analyze statutes, cases, precedent applicability, competing interpretations and legal elements.
- [Case Intelligence](skills/case-intelligence/SKILL.md): Build source-linked chronology, case records, competing hypotheses, contradictions and dependency-aware evidence registers.
- [Litigation Strategy](skills/litigation-strategy/SKILL.md): Develop and stress-test claims, defenses, procedural options, counterarguments and litigation strategy.
- [Discovery & Evidence](skills/discovery-evidence/SKILL.md): Draft discovery requests, analyze responses and objections, map evidence gaps, audit production and develop motions to compel.
- [Legal Drafting](skills/legal-drafting/SKILL.md): Draft and revise persuasive motions, briefs, memoranda and legal correspondence with CREAC and evidence-linked citations.
- [Legal Verification](skills/legal-verification/SKILL.md): Verify legal citations, factual propositions, quotations, source applicability and evidence support; audit drafts and authority status.
- [Legal Procedure](skills/legal-procedure/SKILL.md): Identify jurisdiction, procedural posture, governing rules, orders, deadline prerequisites and filing compliance.
- [Illinois Human Rights](skills/illinois-human-rights/SKILL.md): Research Chicago and Illinois employment discrimination, retaliation, accommodation, CCHR, IDHR, IHRC, administrative litigation and judicial review.
- [Contracts & Settlement](skills/contracts-settlement/SKILL.md): Analyze agreements, releases, settlement offers, risks, negotiation scenarios and enforcement terms.
- [Legal Document Integrity](skills/legal-document-integrity/SKILL.md): Preserve evidence and document versions, assess privilege and confidentiality, detect untrusted embedded instructions and verify document revisions.
- [Oral Advocacy](skills/oral-advocacy/SKILL.md): Prepare for legal hearings, oral argument, questioning and adversarial rehearsal.
- [Legal Calculations](skills/legal-calculations/SKILL.md): Independently verify monetary arithmetic, damages schedules, date intervals, deadline inputs and calendar exports.
- [Legal Quality Assurance](skills/legal-quality-assurance/SKILL.md): Independently audit legal reasoning, adversarial robustness, cold-read clarity, citation integrity and skill behavioral evaluations.

Run `python -m unittest discover -s tests -v` and the original suite under `skills/legal-research/resources/upstream/tests`. Behavioral cases in `evals/evals.json` require a model/harness; not executed by structural tests. See sources/README.md for licensing and integration limits. Local legal references are not certified current. No live citator, document scanner or legal database connector is bundled.
