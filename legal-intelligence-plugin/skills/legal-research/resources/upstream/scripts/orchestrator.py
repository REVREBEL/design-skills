"""
Master Orchestrator Engine for Legal Research & Precedent Analysis (v2.0).
Provides dynamic query generation, authority audits with verification safeguards,
multi-framework argument analysis, and multi-party CREAC advocacy synthesis.
"""

import re
from typing import Dict, Any, List, Optional
from verification_pipeline import AuthorityVerificationPipeline


class LegalResearchOrchestrator:
    """
    Central engine orchestrating the 5-layer legal research workflow.
    """

    CIRCUIT_SLUG_MAP = {
        **{str(i): f"ca{i}" for i in range(1, 12)},
        **{f"{i}{'st' if i == 1 else 'nd' if i == 2 else 'rd' if i == 3 else 'th'}": f"ca{i}" for i in range(1, 12)},
        **dict(zip(('first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh'),
                   (f"ca{i}" for i in range(1, 12)))),
    }

    @staticmethod
    def _extract_courtlistener_slug(jurisdiction: str) -> Optional[str]:
        j = re.sub(r"\s+", " ", jurisdiction.strip().lower()).strip()
        if j in ('federal', 'federal courts', 'united states', 'us'):
            return None  # Generic federal venue must not imply Federal Circuit.
        if re.search(r"\b(?:d\.?c\.? circuit|district of columbia circuit|cadc)\b", j):
            return 'cadc'
        if re.search(r"\b(?:federal circuit|court of appeals for the federal circuit|cafc)\b", j):
            return 'cafc'
        if j in ('scotus', 'u.s. supreme court', 'us supreme court', 'supreme court of the united states'):
            return 'scotus'
        hits = set()
        for token, slug in LegalResearchOrchestrator.CIRCUIT_SLUG_MAP.items():
            # Need a circuit marker to avoid matching a number in a case description.
            if re.search(r"(?<![\w])" + re.escape(token) + r"\s*(?:circuit|cir\.?)(?![\w])", j):
                hits.add(slug)
        if len(hits) == 1:
            return hits.pop()
        if len(hits) > 1:
            raise ValueError('Ambiguous jurisdiction: multiple circuits specified')
        states = {'illinois': 'ill', 'massachusetts': 'mass'}
        return states.get(j)

    @classmethod
    def engineer_query_bundle(
        cls,
        legal_issue: str,
        target_jurisdiction: str,
        procedural_posture: str = "summary judgment",
        mandatory_terms: Optional[List[str]] = None,
        exclusion_terms: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Dynamically generates platform-specific search queries based on the issue,
        jurisdiction, posture, and connectors.
        """
        issue_clean = legal_issue.strip()
        m_terms = mandatory_terms or []
        ex_terms = exclusion_terms or []

        # 1. Westlaw Formulation
        # Uses /p (paragraph), /s (sentence), % (BUT NOT)
        wl_parts = [f'"{issue_clean}"']
        if m_terms:
            wl_m = " OR ".join([f'"{t}"' if " " in t else f"{t}!" for t in m_terms])
            wl_parts.append(f"/p ({wl_m})")
        if procedural_posture:
            wl_parts.append(f'/s "{procedural_posture}"')
        westlaw_query = " ".join(wl_parts)
        if ex_terms:
            westlaw_query += " % " + " ".join([f'"{t}"' for t in ex_terms])

        # 2. Lexis+ Formulation
        # Uses W/P (paragraph), W/S (sentence), AND NOT
        lx_parts = [f'"{issue_clean}"']
        if m_terms:
            lx_m = " OR ".join([f'"{t}"' if " " in t else f"{t}!" for t in m_terms])
            lx_parts.append(f"W/P ({lx_m})")
        if procedural_posture:
            lx_parts.append(f'W/S "{procedural_posture}"')
        lexis_query = " ".join(lx_parts)
        if ex_terms:
            lexis_query += " AND NOT " + " AND NOT ".join([f'"{t}"' for t in ex_terms])

        # 3. vLex / Fastcase Formulation
        # ALL CAPS Boolean, [ ] proximity brackets
        vlex_parts = [f'"{issue_clean}"']
        if m_terms:
            vlex_m = " ".join(m_terms)
            vlex_parts.append(f"AND [{vlex_m}]/15")
        if procedural_posture:
            vlex_parts.append(f'AND "{procedural_posture}"')
        vlex_query = " ".join(vlex_parts)
        if ex_terms:
            vlex_query += " AND NOT " + " AND NOT ".join([f'"{t}"' for t in ex_terms])

        # 4. CourtListener Formulation
        cl_slug = cls._extract_courtlistener_slug(target_jurisdiction)
        cl_query = f'"{issue_clean}"'
        if m_terms:
            cl_query += " AND " + " AND ".join([f'"{t}"' for t in m_terms])
        if procedural_posture:
            cl_query += f' AND "{procedural_posture}"'
        if cl_slug:
            cl_query += f" court:{cl_slug}"

        # 5. Google Scholar Formulation
        gs_query = f'"{issue_clean}"'
        if m_terms:
            gs_query += " AND " + " AND ".join([f'"{t}"' for t in m_terms])
        if procedural_posture:
            gs_query += f' AND "{procedural_posture}"'

        # 6. IHRC Portal Formulation
        ihrc_query = f'"{issue_clean}"'
        if m_terms:
            ihrc_query += " AND " + " AND ".join([f'"{t}"' for t in m_terms])
        if "recommended order" not in ihrc_query.lower():
            ihrc_query += ' AND "Recommended Order"'

        return {
            "legal_issue": legal_issue,
            "target_jurisdiction": target_jurisdiction,
            "procedural_posture": procedural_posture,
            "queries": {
                "westlaw": westlaw_query,
                "lexis": lexis_query,
                "vlex_fastcase": vlex_query,
                "courtlistener": cl_query,
                "google_scholar": gs_query,
                "ihrc_decisions": ihrc_query
            }
        }

    @staticmethod
    def audit_authority(
        citation: str,
        case_name: str,
        issuing_court: str,
        decision_date: str,
        target_venue: str,
        is_direct_appellate_line: bool,
        is_highest_court_of_jurisdiction: bool,
        is_choice_of_law_applicable: bool = False,
        procedural_posture: Optional[Dict[str, Any]] = None,
        is_holding: Optional[bool] = None,
        verbatim_quote: str = "",
        pinpoint_cite: str = "",
        citator_service_connected: bool = False,
        known_negative_treatment: Optional[str] = None,
        source_origin: str = "unverified_citation",
        source_evidence: Optional[Dict[str, Any]] = None,
        citator_evidence: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Routes authority evaluation to the strict AuthorityVerificationPipeline.
        """
        return AuthorityVerificationPipeline.audit_precedent(
            citation=citation,
            case_name=case_name,
            issuing_court=issuing_court,
            decision_date=decision_date,
            target_venue=target_venue,
            is_direct_appellate_line=is_direct_appellate_line,
            is_highest_court_of_jurisdiction=is_highest_court_of_jurisdiction,
            is_choice_of_law_applicable=is_choice_of_law_applicable,
            procedural_posture=procedural_posture,
            is_holding=is_holding,
            verbatim_quote=verbatim_quote,
            pinpoint_cite=pinpoint_cite,
            citator_service_connected=citator_service_connected,
            known_negative_treatment=known_negative_treatment,
            source_origin=source_origin,
            source_evidence=source_evidence,
            citator_evidence=citator_evidence
        )

    @staticmethod
    def analyze_argument(
        text_or_opinion: str, source_citation: str,
        framework_type: str = 'structure_breakdown',
        operational_mode: str = 'neutral_research'
    ) -> Dict[str, Any]:
        """Extract traceable candidate passages. Does not claim substantive legal analysis."""
        frameworks = ('structure_breakdown', 'formal_mapping', 'evidence_justification',
                      'support_strength', 'persuasion_method')
        modes = ('neutral_research', 'adversarial_argument_analysis', 'advocacy_drafting')
        if framework_type not in frameworks or operational_mode not in modes:
            raise ValueError('Unsupported analysis framework or operational mode')
        chunks = [m.group(0).strip() for m in re.finditer(r'[^.!?\n]+(?:[.!?]+|$)', text_or_opinion) if m.group(0).strip()]
        spans = [{'text': x, 'start': text_or_opinion.find(x), 'end': text_or_opinion.find(x) + len(x)} for x in chunks]
        return {
            'operational_mode': operational_mode, 'framework_type': framework_type,
            'source_citation': source_citation, 'analysis_status': 'preliminary_extraction_only',
            'review_required': True, 'source_spans': spans,
            'structured_analysis': {
                'main_claim_or_conclusion': '', 'premises_or_subclaims': [], 'evidence_trail': [],
                'hidden_assumptions': [], 'counterarguments_or_weak_links': [],
                'evidence_strength': 'Not Assessed', 'reasoning_gaps': [],
                'confidence_assessment': 'Not Assessed'
            },
            'review_guidance': {
                'structure_breakdown': 'Identify the conclusion and premises, citing exact source spans.',
                'formal_mapping': 'Map logical dependencies without inventing implicit premises.',
                'evidence_justification': 'Separate record support from unverified factual assertions.',
                'support_strength': 'Assess strength only after verifying the underlying record.',
                'persuasion_method': 'Identify rhetorical techniques with quotations from the supplied text.'
            }[framework_type]
        }

    @staticmethod
    def synthesize_creac(
        issue_subheading: str, conclusion_upfront: str, statutory_baseline: str,
        appellate_standards: List[str], controlling_cases: List[Dict[str, str]],
        factual_analogies: List[str], factual_distinctions: List[str],
        restated_conclusion: str, party_alignment: str = 'neutral_memorandum',
        administrative_rule: str = '', reused_terms_of_art: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Assemble only user-provided claims. Quotes and holdings remain unverified."""
        if party_alignment not in ('neutral_memorandum', 'plaintiff_complainant',
                                   'defendant_respondent', 'amicus_curiae'):
            raise ValueError('Unsupported party alignment')
        return {
            'issue_subheading': issue_subheading, 'party_alignment': party_alignment,
            'conclusion_upfront': conclusion_upfront,
            'rule_funnel': {'statutory_baseline': statutory_baseline,
                            'administrative_rule': administrative_rule,
                            'appellate_standards': appellate_standards},
            'rule_explanation': controlling_cases,
            'factual_application': {'analogies': factual_analogies,
                                    'distinctions': factual_distinctions,
                                    'reused_terms_of_art': reused_terms_of_art or []},
            'restated_conclusion': restated_conclusion,
            'verification_status': 'user_supplied_unverified',
            'review_required': True,
            'verification_note': 'No citation, quotation, holding, factual statement, or legal rule has been independently verified.'
        }
