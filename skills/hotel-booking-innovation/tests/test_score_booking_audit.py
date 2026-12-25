"""Deterministic scoring regression suite; run python3 -m unittest discover -s tests."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "score_booking_audit.py"
spec = importlib.util.spec_from_file_location("scoring", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
scores = mod.compute_audit_score

def full(value=10):
    return {
        "scores": {key: value for key in mod.VALID_KEYS},
        "critical_gates": {key: "pass" for key in mod.CRITICAL_GATES},
    }

class AuditScoring(unittest.TestCase):
    def test_max(self):
        r = scores(full())
        self.assertEqual(r["total_score_100"], 100)
        self.assertEqual(r["classification_status"], "final")

    def test_normalized_max(self):
        self.assertEqual(scores(full(5), "0-5")["total_score_100"], 100)

    def test_min(self):
        r = scores(full(0))
        self.assertEqual(r["total_score_100"], 0)
        self.assertEqual(r["classification_status"], "blocked")

    def test_empty(self):
        r = scores({})
        self.assertIsNone(r["total_score_100"])
        self.assertEqual(r["classification_status"], "not_assessed")

    def test_null(self):
        self.assertEqual(scores(dict.fromkeys(mod.VALID_KEYS, None))["coverage_pct"], 0)

    def test_single_dimension(self):
        r = scores({"visual_experiential": 10})
        self.assertEqual(r["total_score_100"], 100)
        self.assertEqual(r["coverage_pct"], 10)
        self.assertEqual(r["classification_status"], "provisional")

    def test_partial_coverage_even_with_passes(self):
        data = full()
        del data["scores"]["visual_experiential"]
        self.assertEqual(scores(data)["classification_status"], "provisional")

    def test_legacy_full_no_gates(self):
        self.assertEqual(scores(full()["scores"])["classification_status"], "provisional")

    def test_gate_zero_overrides_pass(self):
        data = full()
        data["scores"]["accessibility_inclusivity"] = 0
        r = scores(data)
        self.assertEqual(r["total_score_100"], 90)
        self.assertEqual(r["maturity_tier"], "Critical Deficiency")
        self.assertIn("accessibility_inclusivity", r["failed_critical_gates"])

    def test_failed_gate_even_high_score(self):
        data = full()
        data["critical_gates"]["technical_reliability"] = "fail"
        r = scores(data)
        self.assertEqual(r["classification_status"], "blocked")
        self.assertEqual(r["top_improvement_priorities"][0]["key"], "technical_reliability")

    def test_failed_gate_with_unknown_scores(self):
        r = scores({"scores": {}, "critical_gates": {"pricing_transparency": "fail"}})
        self.assertEqual(r["classification_status"], "blocked")
        self.assertIsNone(r["total_score_100"])

    def test_unknown_gate(self):
        data = full()
        data["critical_gates"]["accessibility_inclusivity"] = "not_assessed"
        self.assertEqual(scores(data)["classification_status"], "provisional")

    def test_boundaries(self):
        for v, tier in [(9, "Category-Defining / Benchmark"), (7.5, "Strong / Commercially Optimized"),
                        (5.5, "Competitive Baseline"), (3.5, "High-Friction / Margin-Leaking")]:
            with self.subTest(v=v):
                self.assertEqual(scores(full(v))["maturity_tier"], tier)

    def test_rounding_does_not_promote(self):
        r = scores(full(8.999))
        self.assertEqual(r["total_score_100"], 90)
        self.assertEqual(r["maturity_tier"], "Strong / Commercially Optimized")

    def test_invalid_values(self):
        for v in (True, False, "5", [], {}, -1, 11, float("nan"), float("inf")):
            with self.subTest(v=v), self.assertRaises(ValueError):
                scores({"visual_experiential": v})

    def test_bad_normalized(self):
        with self.assertRaises(ValueError):
            scores({"booking_friction": 6}, "0-5")

    def test_unknown_key(self):
        with self.assertRaises(ValueError):
            scores({"typo": 5})

    def test_bad_envelope(self):
        for d in ({"scores": [], "critical_gates": {}}, {"scores": {}, "critical_gates": []},
                  {"scores": {}, "critical_gates": {"typo": "pass"}}, {"scores": {}, "extra": 1},
                  {"scores": {}, "critical_gates": {"technical_reliability": ["pass"]}}):
            with self.subTest(d=d), self.assertRaises(ValueError):
                scores(d)

    def test_cli_duplicate_json(self):
        r = subprocess.run([sys.executable, str(SCRIPT)], input='{"booking_friction": 1, "booking_friction": 8}',
                           text=True, capture_output=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("Duplicate JSON key", r.stderr)

    def test_cli_example(self):
        example = SCRIPT.parents[1] / "examples" / "booking-audit-example.json"
        r = subprocess.run([sys.executable, str(SCRIPT), "--input", str(example)], text=True, capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["classification_status"], "provisional")

if __name__ == "__main__":
    unittest.main()
