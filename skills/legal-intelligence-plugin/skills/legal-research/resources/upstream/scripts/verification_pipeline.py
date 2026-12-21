"""Evidence-constrained authority assessment. Does not fetch opinions or run citators."""
from datetime import datetime, timezone
from typing import Any, Dict, Optional


class AuthorityVerificationPipeline:
    VALID_ORIGINS = ('independently_retrieved', 'user_supplied', 'unverified_citation')

    @staticmethod
    def audit_precedent(
        citation: str, case_name: str, issuing_court: str, decision_date: str,
        target_venue: str, is_direct_appellate_line: bool,
        is_highest_court_of_jurisdiction: bool,
        is_choice_of_law_applicable: bool = False,
        procedural_posture: Optional[Dict[str, Any]] = None,
        is_holding: Optional[bool] = None, verbatim_quote: str = '',
        pinpoint_cite: str = '', citator_service_connected: bool = False,
        known_negative_treatment: Optional[str] = None,
        source_origin: str = 'unverified_citation',
        source_evidence: Optional[Dict[str, Any]] = None,
        citator_evidence: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Report supplied facts separately from verified evidence.

        source_evidence is a provenance record, not proof that supplied content is genuine.
        citator_evidence must be a result obtained by an independently trusted adapter;
        this API deliberately cannot authenticate an arbitrary client-supplied response.
        """
        origin = source_origin if source_origin in AuthorityVerificationPipeline.VALID_ORIGINS else 'unverified_citation'
        source = source_evidence if isinstance(source_evidence, dict) else {}
        source_complete = all(isinstance(source.get(k), str) and source[k].strip() for k in ('provider', 'document_url', 'retrieved_at'))
        weight = ('Mandatory' if (is_direct_appellate_line or (is_choice_of_law_applicable and is_highest_court_of_jurisdiction)) else 'Persuasive')
        # User provided 'negative treatment' is a lead to investigate, not an adjudicated finding.
        note = 'User-reported negative treatment requires independent review.' if known_negative_treatment else 'No citator result verified.'
        status = 'requires_manual_review' if known_negative_treatment else ('unverified' if citator_service_connected else 'unavailable')
        # No remote citator adapter ships in this package. Never promote caller-supplied evidence to verified.
        flag = 'Reported Negative Treatment - Unverified' if known_negative_treatment else 'Not Checked'
        now = datetime.now(timezone.utc).isoformat()
        return {
            'case_citation': citation, 'case_name': case_name, 'decision_date': decision_date,
            'court_issued': issuing_court, 'target_venue': target_venue,
            'authority_weight': weight,
            'authority_weight_basis': 'Preliminary classification from caller-supplied jurisdiction flags; not independently validated.',
            'citator_status': {'keycite_flag': flag, 'shepards_signal': flag,
                               'implicit_overruling_risk': None, 'statutory_supersession': None},
            'citator_verification_status': status,
            'treatment_notes': note + (' Service connection alone is not verification.' if citator_service_connected else ''),
            'reported_negative_treatment': known_negative_treatment,
            'procedural_posture': procedural_posture or {'precedent_posture': 'Unspecified', 'target_posture': 'Unspecified', 'congruent': None},
            'holding_classification': {'is_holding': is_holding, 'is_dicta': (not is_holding if is_holding is not None else None),
                                       'verbatim_quote': verbatim_quote, 'pinpoint_cite': pinpoint_cite,
                                       'classification_verified': False},
            'verification_metadata': {'verification_method': 'metadata-only; no database request performed',
                                      'date_checked': now, 'source_origin': origin,
                                      'source_evidence': source if source_complete else None,
                                      'source_retrieval_verified': False,
                                      'citator_evidence': None,
                                      'citator_evidence_note': 'No trusted citator adapter configured; client-provided evidence is not authoritative.',
                                      'pinpoint_citation': pinpoint_cite, 'verbatim_quote': verbatim_quote}
        }
