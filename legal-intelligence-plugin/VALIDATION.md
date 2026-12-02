# Validation — local evaluation build

test_decimal (test_calculations.Calculations.test_decimal) ... ok
test_interval (test_calculations.Calculations.test_interval) ... ok
test_leap_day (test_calculations.Calculations.test_leap_day) ... ok
test_negative (test_calculations.Calculations.test_negative) ... ok
test_nonfinite (test_calculations.Calculations.test_nonfinite) ... ok
test_scope (test_calculations.Calculations.test_scope) ... ok
test_settlement (test_calculations.Calculations.test_settlement) ... ok
test_contract (test_package.Package.test_contract) ... ok
test_discovery (test_package.Package.test_discovery) ... ok
test_evals (test_package.Package.test_evals) ... ok
test_legal_library (test_package.Package.test_legal_library) ... ok
test_manifests (test_package.Package.test_manifests) ... ok
test_metadata (test_package.Package.test_metadata) ... ok
test_router_links (test_package.Package.test_router_links) ... ok

----------------------------------------------------------------------
Ran 14 tests in 0.015s

OK
test_analysis_frameworks_do_not_invent_assertions (test_skill.TestLegalResearchSkill.test_analysis_frameworks_do_not_invent_assertions) ... ok
test_argument_analysis_dynamic_execution (test_skill.TestLegalResearchSkill.test_argument_analysis_dynamic_execution)
Test argument deconstruction dynamically on supplied opinion text. ... ok
test_authority_audit_hierarchy_and_choice_of_law (test_skill.TestLegalResearchSkill.test_authority_audit_hierarchy_and_choice_of_law)
Test choice-of-law exception: state high court is mandatory on state law in federal diversity. ... ok
test_authority_audit_negative_treatment_flagging (test_skill.TestLegalResearchSkill.test_authority_audit_negative_treatment_flagging)
Ensure negative treatment is flagged as requires_manual_review and Distinguishable/Overruled. ... ok
test_authority_audit_no_fabricated_verification (test_skill.TestLegalResearchSkill.test_authority_audit_no_fabricated_verification)
CRITICAL: Ensure citator status is marked 'unavailable' when no live service is connected. ... ok
test_connected_citator_without_evidence_cannot_verify (test_skill.TestLegalResearchSkill.test_connected_citator_without_evidence_cannot_verify) ... ok
test_creac_no_injected_doctrine (test_skill.TestLegalResearchSkill.test_creac_no_injected_doctrine) ... ok
test_creac_synthesis_multi_party_alignment (test_skill.TestLegalResearchSkill.test_creac_synthesis_multi_party_alignment)
Test CREAC synthesis for both plaintiff and defendant postures. ... ok
test_dynamic_query_engineering_7th_circuit (test_skill.TestLegalResearchSkill.test_dynamic_query_engineering_7th_circuit)
Test query generation for 7th Circuit employment retaliation. ... ok
test_dynamic_query_engineering_9th_circuit_qualified_immunity (test_skill.TestLegalResearchSkill.test_dynamic_query_engineering_9th_circuit_qualified_immunity)
Test query generation for 9th Circuit qualified immunity (verifies non-hardcoded behavior). ... ok
test_jurisdiction_exact_aliases (test_skill.TestLegalResearchSkill.test_jurisdiction_exact_aliases) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.036s

OK

Structural and deterministic tests only. No model-on/model-off trials, live installer, current-law validation, scanner or citator tests performed. The original legal research helper implementation is retained, including its known query and posture limitations; use its outputs as preliminary candidates.

## Icon path correction
All 28 icon references now resolve relative to their skill root. Corrected package regression suite: 14/14 passed. Live installer not tested.
