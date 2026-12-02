"""
Comprehensive Automated Test Suite for Legal Research Skill (v2.0).
Tests dynamic query engineering, citator integrity without fabrication,
authority hierarchy logic, argument analysis frameworks, CREAC synthesis,
and JSON schema validation.
"""

import os
import sys
import json
import unittest
import jsonschema

# Add scripts directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../scripts")))

from orchestrator import LegalResearchOrchestrator
from verification_pipeline import AuthorityVerificationPipeline


class TestLegalResearchSkill(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        schema_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../schemas"))
        with open(os.path.join(schema_dir, "query_bundle_schema.json")) as f:
            cls.query_schema = json.load(f)
        with open(os.path.join(schema_dir, "authority_audit_schema.json")) as f:
            cls.audit_schema = json.load(f)
        with open(os.path.join(schema_dir, "argument_analysis_schema.json")) as f:
            cls.argument_schema = json.load(f)
        with open(os.path.join(schema_dir, "creac_schema.json")) as f:
            cls.creac_schema = json.load(f)

    def test_dynamic_query_engineering_7th_circuit(self):
        """Test query generation for 7th Circuit employment retaliation."""
        res = LegalResearchOrchestrator.engineer_query_bundle(
            legal_issue="retaliatory discharge",
            target_jurisdiction="7th Circuit",
            procedural_posture="summary judgment",
            mandatory_terms=["honest belief", "pretext"],
            exclusion_terms=["class action"]
        )
        self.assertIn('"retaliatory discharge"', res["queries"]["westlaw"])
        self.assertIn("/p", res["queries"]["westlaw"])
        self.assertIn('% "class action"', res["queries"]["westlaw"])
        self.assertIn("W/P", res["queries"]["lexis"])
        self.assertIn('AND NOT "class action"', res["queries"]["lexis"])
        self.assertIn("court:ca7", res["queries"]["courtlistener"])
        self.assertIn("AND [honest belief pretext]/15", res["queries"]["vlex_fastcase"])
        jsonschema.validate(instance=res, schema=self.query_schema)

    def test_dynamic_query_engineering_9th_circuit_qualified_immunity(self):
        """Test query generation for 9th Circuit qualified immunity (verifies non-hardcoded behavior)."""
        res = LegalResearchOrchestrator.engineer_query_bundle(
            legal_issue="qualified immunity",
            target_jurisdiction="9th Circuit",
            procedural_posture="motion to dismiss",
            mandatory_terms=["clearly established", "excessive force"],
            exclusion_terms=["habeas corpus"]
        )
        self.assertIn("court:ca9", res["queries"]["courtlistener"])
        self.assertIn('"qualified immunity"', res["queries"]["courtlistener"])
        self.assertNotIn("court:ca7", res["queries"]["courtlistener"])
        self.assertIn('% "habeas corpus"', res["queries"]["westlaw"])
        jsonschema.validate(instance=res, schema=self.query_schema)

    def test_authority_audit_no_fabricated_verification(self):
        """CRITICAL: Ensure citator status is marked 'unavailable' when no live service is connected."""
        res = LegalResearchOrchestrator.audit_authority(
            citation="495 F.3d 761",
            case_name="United States v. Villegas",
            issuing_court="7th Cir.",
            decision_date="2007",
            target_venue="N.D. Ill.",
            is_direct_appellate_line=True,
            is_highest_court_of_jurisdiction=False,
            citator_service_connected=False
        )
        self.assertEqual(res["citator_verification_status"], "unavailable")
        self.assertIn("No citator result verified", res["treatment_notes"])
        self.assertEqual(res["citator_status"]["keycite_flag"], "Not Checked")
        self.assertEqual(res["verification_metadata"]["source_origin"], "unverified_citation")
        jsonschema.validate(instance=res, schema=self.audit_schema)

    def test_authority_audit_negative_treatment_flagging(self):
        """Ensure negative treatment is flagged as requires_manual_review and Distinguishable/Overruled."""
        res = LegalResearchOrchestrator.audit_authority(
            citation="100 F.3d 50",
            case_name="Old Precedent v. Competitor",
            issuing_court="7th Cir.",
            decision_date="1995",
            target_venue="N.D. Ill.",
            is_direct_appellate_line=True,
            is_highest_court_of_jurisdiction=False,
            known_negative_treatment="Overruled by subsequent en banc decision"
        )
        self.assertEqual(res["citator_verification_status"], "requires_manual_review")
        self.assertEqual(res["authority_weight"], "Mandatory")
        self.assertEqual(res["citator_status"]["keycite_flag"], "Reported Negative Treatment - Unverified")
        jsonschema.validate(instance=res, schema=self.audit_schema)

    def test_authority_audit_hierarchy_and_choice_of_law(self):
        """Test choice-of-law exception: state high court is mandatory on state law in federal diversity."""
        res = LegalResearchOrchestrator.audit_authority(
            citation="171 S.W.3d 845",
            case_name="Austin Nursing Center v. Lovato",
            issuing_court="Texas Supreme Court",
            decision_date="2005",
            target_venue="M.D. Tenn. (Diversity)",
            is_direct_appellate_line=False,
            is_highest_court_of_jurisdiction=True,
            is_choice_of_law_applicable=True,
            citator_service_connected=False
        )
        self.assertEqual(res["authority_weight"], "Mandatory")
        jsonschema.validate(instance=res, schema=self.audit_schema)

    def test_argument_analysis_dynamic_execution(self):
        """Test argument deconstruction dynamically on supplied opinion text."""
        opinion_text = (
            "Complainant failed to prove that the employer's reason was a pretext. "
            "The employer documented three attendance violations prior to discharge. "
            "Subjective disagreement with company policy is insufficient as a matter of law."
        )
        res = LegalResearchOrchestrator.analyze_argument(
            text_or_opinion=opinion_text,
            source_citation="Flores v. Crystal Windows, ALS No. 25-0354",
            framework_type="structure_breakdown",
            operational_mode="adversarial_argument_analysis"
        )
        self.assertEqual(res["operational_mode"], "adversarial_argument_analysis")
        self.assertEqual(res["structured_analysis"]["main_claim_or_conclusion"], "")
        self.assertIn("pretext", res["source_spans"][0]["text"].lower())
        self.assertEqual(res["analysis_status"], "preliminary_extraction_only")
        self.assertEqual(res["structured_analysis"]["premises_or_subclaims"], [])
        jsonschema.validate(instance=res, schema=self.argument_schema)

    def test_creac_synthesis_multi_party_alignment(self):
        """Test CREAC synthesis for both plaintiff and defendant postures."""
        # Defendant Posture
        res_def = LegalResearchOrchestrator.synthesize_creac(
            issue_subheading="Complainant Fails to Establish Pretext",
            conclusion_upfront="The ALJ should dismiss because Complainant offers no proof of pretext.",
            statutory_baseline="775 ILCS 5/8A-102",
            appellate_standards=["Seventh Circuit honest belief doctrine"],
            controlling_cases=[{
                "case_citation": "495 F.3d 761",
                "verbatim_judicial_quote": "Pretext requires proof that the employer's explanation was a lie.",
                "pinpoint_page": "766",
                "court_holding": "Honest belief defeats pretext."
            }],
            factual_analogies=["Respondent documented performance issues before protected filing."],
            factual_distinctions=["No derogatory comments made by decision-maker."],
            restated_conclusion="The complaint must be dismissed with prejudice.",
            party_alignment="defendant_respondent"
        )
        self.assertEqual(res_def["party_alignment"], "defendant_respondent")
        jsonschema.validate(instance=res_def, schema=self.creac_schema)

        # Plaintiff Posture
        res_plf = LegalResearchOrchestrator.synthesize_creac(
            issue_subheading="Respondent's Proffered Reason is Shifting and Pretextual",
            conclusion_upfront="Complainant established pretext through contradictory explanations.",
            statutory_baseline="775 ILCS 5/8A-102",
            appellate_standards=["Shifting explanations establish inference of mendacity."],
            controlling_cases=[{
                "case_citation": "500 F.3d 200",
                "verbatim_judicial_quote": "Substantial changes over time in the employer's rationale support pretext.",
                "pinpoint_page": "205",
                "court_holding": "Inconsistent justifications defeat summary judgment."
            }],
            factual_analogies=["Respondent gave three conflicting reasons for termination across four months."],
            factual_distinctions=["Unlike in Villegas, the employer here maintained no written records."],
            restated_conclusion="Complainant is entitled to a finding of liability.",
            party_alignment="plaintiff_complainant"
        )
        self.assertEqual(res_plf["party_alignment"], "plaintiff_complainant")
        jsonschema.validate(instance=res_plf, schema=self.creac_schema)

    def test_jurisdiction_exact_aliases(self):
        extract = LegalResearchOrchestrator._extract_courtlistener_slug
        self.assertEqual(extract('10th Circuit'), 'ca10')
        self.assertEqual(extract('11th Circuit'), 'ca11')
        self.assertEqual(extract('D.C. Circuit'), 'cadc')
        self.assertEqual(extract('Federal Circuit'), 'cafc')
        self.assertIsNone(extract('Federal'))
        self.assertIsNone(extract('mailbox'))
        with self.assertRaises(ValueError):
            extract('10th Circuit and 11th Circuit')

    def test_connected_citator_without_evidence_cannot_verify(self):
        res = LegalResearchOrchestrator.audit_authority(
            citation='1 F.3d 1', case_name='Test', issuing_court='9th Circuit',
            decision_date='2001', target_venue='D. Arizona',
            is_direct_appellate_line=True, is_highest_court_of_jurisdiction=False,
            citator_service_connected=True, source_origin='independently_retrieved',
            source_evidence={'provider': 'test', 'document_url': 'https://example.org', 'retrieved_at': '2026-11-18'},
            citator_evidence={'signal': 'good law', 'provider': 'caller'})
        self.assertEqual(res['citator_verification_status'], 'unverified')
        self.assertIsNone(res['verification_metadata']['citator_evidence'])
        self.assertFalse(res['verification_metadata']['source_retrieval_verified'])
        self.assertIsNone(res['holding_classification']['is_holding'])
        self.assertIsNone(res['citator_status']['implicit_overruling_risk'])
        jsonschema.validate(res, self.audit_schema)

    def test_creac_no_injected_doctrine(self):
        result = LegalResearchOrchestrator.synthesize_creac(
            'Contract issue', 'A', 'Statute', ['Standard'], [], [], [], 'B')
        self.assertEqual(result['rule_funnel']['administrative_rule'], '')
        self.assertEqual(result['factual_application']['reused_terms_of_art'], [])
        self.assertEqual(result['verification_status'], 'user_supplied_unverified')

    def test_analysis_frameworks_do_not_invent_assertions(self):
        for f in ['structure_breakdown','formal_mapping','evidence_justification','support_strength','persuasion_method']:
            res = LegalResearchOrchestrator.analyze_argument('The contract expired. The court disagreed.', 'Example', f)
            self.assertEqual(res['structured_analysis']['confidence_assessment'], 'Not Assessed')
            self.assertEqual(res['structured_analysis']['hidden_assumptions'], [])
            self.assertEqual(res['analysis_status'], 'preliminary_extraction_only')


if __name__ == "__main__":
    unittest.main()
