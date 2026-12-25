#!/usr/bin/env python3
"""
score_booking_audit.py

Deterministic 10-dimension (100-point) scoring calculator for hotel booking
audits, supporting both 0-10 native and 0-5 normalized scales, strict input
validation (rejecting booleans and unknown keys), and explicit `not assessed`
(null) dimension handling with proportional rescaling and coverage reporting. Full maturity requires complete coverage and explicitly passed critical gates.

Usage:
    python3 score_booking_audit.py --input audit.json
    python3 score_booking_audit.py --input audit.json --scale 0-5
    echo '{"decision_architecture": 8, ...}' | python3 score_booking_audit.py
"""

import argparse
import json
import math
import sys
from typing import Any, Dict, List, Optional, Tuple

DIMENSIONS: List[Tuple[str, str, str]] = [
    ("decision_architecture", "Guest Decision Architecture", "experience"),
    ("booking_friction", "Booking Friction", "conversion"),
    ("commercial_effectiveness", "Commercial Effectiveness", "commercial"),
    ("rate_merchandising", "Rate Merchandising", "commercial"),
    ("pricing_transparency", "Pricing Transparency & Trust", "conversion"),
    ("visual_experiential", "Visual & Experiential Quality", "experience"),
    ("personalization", "Personalization", "experience"),
    ("accessibility_inclusivity", "Accessibility & Inclusivity", "experience"),
    ("technical_reliability", "Technical Reliability & Performance", "technical"),
    ("experimentation_lifecycle", "Experimentation & Lifecycle Continuity", "commercial"),
]

VALID_KEYS = {k for k, _, _ in DIMENSIONS}
CRITICAL_GATES = ("pricing_transparency", "accessibility_inclusivity", "technical_reliability")
GATE_STATES = {"pass", "fail", "not_assessed"}


def get_maturity_tier(score: Optional[float]) -> Tuple[str, str]:
    if score is None:
        return (
            "Insufficient Evidence",
            "No dimensions were assessed. Gather observable evidence before scoring.",
        )
    if score >= 90:
        return (
            "Category-Defining / Benchmark",
            "Focus on anticipatory AI concierge, adaptive merchandising, and CLV expansion.",
        )
    if score >= 75:
        return (
            "Strong / Commercially Optimized",
            "Target marginal GOPPAR/NetRevPAR gains, wallet speed, and post-booking continuity.",
        )
    if score >= 55:
        return (
            "Competitive Baseline",
            "Eliminate hidden checkout friction, clarify rate fences, and align visual storytelling.",
        )
    if score >= 35:
        return (
            "High-Friction / Margin-Leaking",
            "Prioritize pricing transparency, mobile ergonomics, and choice-overload reduction.",
        )
    return (
        "Legacy / Conversion-Broken",
        "Re-architect core funnel, fix reservation reliability, and remove dark patterns immediately.",
    )


def validate_and_normalize_score(
    key: str, raw_value: Any, scale_max: float
) -> Optional[float]:
    if raw_value is None:
        return None
    if isinstance(raw_value, bool):
        raise ValueError(
            f"Invalid boolean value for dimension '{key}': booleans are not valid numeric scores."
        )
    if not isinstance(raw_value, (int, float)):
        raise ValueError(
            f"Invalid type for dimension '{key}': expected number or null, got {type(raw_value).__name__}."
        )
    val = float(raw_value)
    if math.isnan(val) or math.isinf(val):
        raise ValueError(f"Invalid non-finite value for dimension '{key}': {raw_value}.")
    if val < 0.0 or val > scale_max:
        raise ValueError(
            f"Score for '{key}' ({val}) out of range [0, {scale_max}] for scale 0-{int(scale_max)}."
        )
    return (val / scale_max) * 10.0


def compute_audit_score(
    payload: Dict[str, Any], scale: str = "0-10"
) -> Dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValueError("Input JSON must be an object mapping dimension keys to scores or null.")

    if scale not in ("0-10", "0-5"):
        raise ValueError(f"Unsupported scale '{scale}'. Must be '0-10' or '0-5'.")
    scale_max = 10.0 if scale == "0-10" else 5.0

    gates = {}
    if "scores" in payload:
        extra = set(payload) - {"scores", "critical_gates"}
        if extra:
            raise ValueError(f"Unknown audit envelope keys: {', '.join(sorted(extra))}")
        gates = payload.get("critical_gates", {})
        payload = payload["scores"]
        if not isinstance(payload, dict) or not isinstance(gates, dict):
            raise ValueError("scores and critical_gates must be JSON objects.")
        if set(gates) - set(CRITICAL_GATES):
            raise ValueError("Unknown critical gate key.")
        for key, value in gates.items():
            if not isinstance(value, str) or value not in GATE_STATES:
                raise ValueError(f"Invalid gate state for {key}: use pass, fail, or not_assessed.")
    unknown_keys = sorted(set(payload.keys()) - VALID_KEYS)
    if unknown_keys:
        raise ValueError(
            f"Unknown dimension key(s): {', '.join(unknown_keys)}. "
            f"Valid keys: {', '.join(k for k, _, _ in DIMENSIONS)}"
        )

    assessed_results: List[Dict[str, Any]] = []
    not_assessed_keys: List[str] = []

    for key, label, pillar in DIMENSIONS:
        if key not in payload or payload[key] is None:
            not_assessed_keys.append(key)
            assessed_results.append(
                {
                    "key": key,
                    "label": label,
                    "pillar": pillar,
                    "status": "not_assessed",
                    "raw_score": None,
                    "normalized_score_10": None,
                }
            )
        else:
            norm = validate_and_normalize_score(key, payload[key], scale_max)
            assessed_results.append(
                {
                    "key": key,
                    "label": label,
                    "pillar": pillar,
                    "status": "assessed",
                    "raw_score": float(payload[key]),
                    "normalized_score_10": norm,
                }
            )

    assessed_items = [r for r in assessed_results if r["status"] == "assessed"]
    assessed_count = len(assessed_items)
    total_dims = len(DIMENSIONS)
    coverage_pct = round((assessed_count / total_dims) * 100.0, 1)

    if assessed_count == 0:
        scaled_total_100: Optional[float] = None
        raw_assessed_sum = 0.0
    else:
        raw_assessed_sum = sum(r["normalized_score_10"] for r in assessed_items)
        max_possible_assessed = assessed_count * 10.0
        scaled_total_100 = (raw_assessed_sum / max_possible_assessed) * 100.0

    pillar_scores: Dict[str, Optional[float]] = {}
    for pillar_name in ("experience", "conversion", "commercial", "technical"):
        p_items = [r for r in assessed_items if r["pillar"] == pillar_name]
        if not p_items:
            pillar_scores[pillar_name] = None
        else:
            p_avg = sum(r["normalized_score_10"] for r in p_items) / len(p_items)
            pillar_scores[pillar_name] = round(p_avg * 10.0, 1)  # 0-100 scale per pillar

    # A zero on a critical dimension is a conservative blocking signal; an
    # explicit fail overrides even a high numeric score. Unknown gates never pass.
    gate_results = {k: gates.get(k, "not_assessed") for k in CRITICAL_GATES}
    for r in assessed_items:
        if r["key"] in CRITICAL_GATES and r["normalized_score_10"] == 0:
            gate_results[r["key"]] = "fail"
    failed_gates = [k for k, value in gate_results.items() if value == "fail"]
    unresolved_gates = [k for k, value in gate_results.items() if value == "not_assessed"]
    numeric_tier, guidance = get_maturity_tier(scaled_total_100)
    if failed_gates:
        tier = "Critical Deficiency"
        guidance = "Resolve failed critical gates before claiming maturity; document severity and evidence."
        classification_status = "blocked"
    elif assessed_count == 0:
        tier = "Insufficient Evidence"
        classification_status = "not_assessed"
    elif assessed_count < total_dims or unresolved_gates:
        tier = "Provisional / Insufficient Evidence"
        guidance = "Collect all dimension evidence and verify all critical gates before assigning a final maturity tier."
        classification_status = "provisional"
    else:
        tier = numeric_tier
        classification_status = "final"
    priorities = sorted(
        assessed_items,
        key=lambda x: (x["key"] not in failed_gates, x["normalized_score_10"], x["key"])
    )[:3]

    return {
        "scale_used": scale,
        "total_score_100": round(scaled_total_100, 1) if scaled_total_100 is not None else None,
        "raw_assessed_points": round(raw_assessed_sum, 2),
        "max_assessed_points": assessed_count * 10.0,
        "assessed_dimensions": assessed_count,
        "total_dimensions": total_dims,
        "coverage_pct": coverage_pct,
        "maturity_tier": tier,
        "numeric_tier_indication": numeric_tier,
        "classification_status": classification_status,
        "critical_gates": gate_results,
        "failed_critical_gates": failed_gates,
        "unresolved_critical_gates": unresolved_gates,
        "guidance": guidance,
        "pillar_scores_100": pillar_scores,
        "not_assessed": not_assessed_keys,
        "top_improvement_priorities": [
            {
                "key": p["key"],
                "label": p["label"],
                "pillar": p["pillar"],
                "score_10": round(p["normalized_score_10"], 2),
            }
            for p in priorities
        ],
        "dimensions": [
            {**r, "normalized_score_10": round(r["normalized_score_10"], 2)
             if r["normalized_score_10"] is not None else None}
            for r in assessed_results
        ],
    }


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute 10-dimension hotel booking audit scores."
    )
    parser.add_argument(
        "--input", "-i", help="Path to JSON scores or {scores, critical_gates} envelope (default: stdin)"
    )
    parser.add_argument(
        "--scale",
        choices=["0-10", "0-5"],
        default="0-10",
        help="Input score scale (default: 0-10). 0-5 inputs are normalized to 10 pts/dimension.",
    )
    args = parser.parse_args()

    try:
        if args.input:
            with open(args.input, "r", encoding="utf-8") as f:
                data = json.load(f, object_pairs_hook=reject_duplicate_keys)
        else:
            data = json.load(sys.stdin, object_pairs_hook=reject_duplicate_keys)
        result = compute_audit_score(data, scale=args.scale)
        print(json.dumps(result, indent=2))
        return 0
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
