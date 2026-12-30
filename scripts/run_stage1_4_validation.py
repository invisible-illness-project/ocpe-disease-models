#!/usr/bin/env python3
"""Run Stage 1.4 structural and global uncertainty experiments.

All sampled values are deterministic scenario analyses under declared uniform
analysis weights. They are not synthetic patients, population distributions,
independent physiological observations, or clinical validation.
"""

from __future__ import annotations

import argparse
import json
import sys
from functools import cache
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ocpe_disease_models.config import load_protocol  # noqa: E402
from ocpe_disease_models.models.shared.model import ComputationalPatient, ModelParameters  # noqa: E402
from ocpe_disease_models.validation.global_sensitivity import (  # noqa: E402
    latin_hypercube,
    morris_screening,
    partial_rank_correlation,
    sloppiness_spectrum,
    sobol_analysis,
)
from ocpe_disease_models.validation.structural_comparison import (  # noqa: E402
    compare_venous_structures,
)

PARAMETERS = (
    "aortic_baroreflex_weight",
    "lower_limb_venous_compliance",
    "dependent_venous_stiffening_mmHg_per_mL2",
    "contractility_sympathetic_gain",
    "heart_rate_cardiac_sympathetic_gain",
)
BOUNDS = (
    (0.25, 0.45),
    (50.0, 70.0),
    (0.00005, 0.00015),
    (0.10, 0.20),
    (10.0, 20.0),
)
NOMINAL = (0.35, 60.0, 0.0001, 0.10, 13.6)
METRICS = (
    "sustained_heart_rate_rise_bpm",
    "sustained_mean_arterial_pressure_mmHg",
    "cardiac_output_reduction_at_120s_percent",
)


def _jsonable(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {key: _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    return value


def _convergence_diagnostics(
    sobol: dict[str, Any], sobol_half: dict[str, Any]
) -> dict[str, Any]:
    """Apply prospective gates without discarding failed numerical estimates."""
    total = np.asarray(sobol["total_order"], dtype=float)
    total_half = np.asarray(sobol_half["total_order"], dtype=float)
    intervals = np.asarray(sobol["total_order_ci95"], dtype=float)
    if total.shape != total_half.shape or intervals.shape != (2, *total.shape):
        raise ValueError("Mismatched Sobol convergence diagnostic shapes")
    deltas = np.abs(total - total_half)
    half_widths = (intervals[1] - intervals[0]) / 2.0
    convergence_delta = float(np.max(deltas))
    ci_half_width = float(np.max(half_widths))
    finite = bool(
        np.all(np.isfinite(total))
        and np.all(np.isfinite(total_half))
        and np.all(np.isfinite(intervals))
    )
    return {
        "max_abs_total_order_delta": convergence_delta,
        "prospective_max_allowed": 0.10,
        "max_total_order_bootstrap_ci_half_width": ci_half_width,
        "prospective_ci_half_width_max_allowed": 0.15,
        "all_required_estimates_finite": finite,
        "status": "PASS"
        if finite and convergence_delta <= 0.10 and ci_half_width <= 0.15
        else "NOT_CONVERGED",
    }


def _global_analysis(base_size: int) -> dict[str, Any]:
    protocol, _ = load_protocol("head-up-tilt", root=ROOT)

    @cache
    def evaluate_cached(values: tuple[float, ...]) -> tuple[float, ...]:
        overrides = dict(zip(PARAMETERS, values, strict=True))
        overrides["carotid_baroreflex_weight"] = 1.0 - overrides["aortic_baroreflex_weight"]
        patient = ComputationalPatient(ModelParameters.from_mapping(overrides))
        result = patient.simulate(
            protocol, sample_interval=10.0, max_step=5.0, rtol=1e-6, atol=1e-8
        )
        baseline_hr = result.metric("heart_rate", 0, 118)
        baseline_co = result.metric("cardiac_output", 0, 118)
        return (
            result.metric("heart_rate", 480, 600) - baseline_hr,
            result.metric("mean_arterial_pressure", 480, 600),
            100.0 * (baseline_co - result.metric("cardiac_output", 240, 240)) / baseline_co,
        )

    def evaluate(values: np.ndarray) -> tuple[float, ...]:
        return evaluate_cached(tuple(float(value) for value in values))

    morris = morris_screening(evaluate, BOUNDS, trajectories=8, seed=1401)
    sobol = sobol_analysis(
        evaluate, BOUNDS, base_size=base_size, seed=1402, bootstrap_samples=100
    )
    sobol_half = sobol_analysis(evaluate, BOUNDS, base_size=base_size // 2, seed=1402)
    lhs = latin_hypercube(BOUNDS, 64, seed=1403)
    lhs_outputs = np.asarray([evaluate(sample) for sample in lhs])
    prcc = partial_rank_correlation(lhs, lhs_outputs)
    sloppiness = sloppiness_spectrum(evaluate, NOMINAL, BOUNDS)
    convergence = _convergence_diagnostics(sobol, sobol_half)
    return {
        "scientific_status": (
            "global scenario sensitivity under declared uniform analysis weights; "
            "not population uncertainty or patient simulation"
        ),
        "parameter_names": PARAMETERS,
        "bounds": BOUNDS,
        "output_names": METRICS,
        "seed_policy": {"morris": 1401, "sobol": 1402, "lhs": 1403},
        "morris": morris,
        "sobol": sobol,
        "sobol_half_size": {
            "base_size": base_size // 2,
            "total_order": sobol_half["total_order"],
        },
        "convergence": convergence,
        "prcc": prcc,
        "sloppiness": {
            "eigenvalues": sloppiness["eigenvalues"],
            "eigenvectors": sloppiness["eigenvectors"],
            "interpretation": (
                "Weak eigen-directions concern only three aggregated tilt outputs; "
                "they do not establish practical identifiability with noisy data."
            ),
        },
        "uncertainty_envelopes_p5_p50_p95": np.percentile(
            lhs_outputs, [5, 50, 95], axis=0
        ),
        "evaluator_cache_size": evaluate_cached.cache_info().currsize,
        "profile_identifiability": {
            "status": "not executed on physiological model",
            "reason": (
                "Available outputs overlap calibration and have no independent "
                "measurement-error model; a profile would be scenario self-consistency."
            ),
        },
    }


def _markdown(structures: dict[str, Any], global_result: dict[str, Any] | None) -> str:
    lines = [
        "# Stage 1.4 scientific comparison matrix",
        "",
        "Structural scenarios and global sensitivity are not independent physiological validation. No law is selected from calibration-era CO/SV/HR bands.",
        "",
        "## Dependent venous constitutive comparison",
        "",
        "| Protocol | Law | Mathematical status | Sustained HR rise (bpm) | Sustained MAP (mmHg) | CO reduction (%) | Final lower-limb volume (mL) |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for protocol_id, comparison in structures.items():
        for row in comparison["records"]:
            metrics = row.get("metrics", {})
            lines.append(
                f"| {protocol_id} | {row['law']} | {row['status']} | "
                f"{metrics.get('sustained_heart_rate_rise_bpm', float('nan')):.6g} | "
                f"{metrics.get('sustained_mean_arterial_pressure_mmHg', float('nan')):.6g} | "
                f"{metrics.get('sustained_cardiac_output_reduction_percent', float('nan')):.6g} | "
                f"{metrics.get('final_lower_limb_stressed_volume_ml', float('nan')):.6g} |"
            )
    lines.extend(["", "Selection: none; independent dependent pressure-volume data are unavailable.", ""])
    if global_result:
        lines.extend(
            [
                "## Global sensitivity",
                "",
                f"Convergence: **{global_result['convergence']['status']}**; maximum total-order N/2 versus N difference {global_result['convergence']['max_abs_total_order_delta']:.6g}; maximum bootstrap 95% CI half-width {global_result['convergence']['max_total_order_bootstrap_ci_half_width']:.6g}.",
                "",
                "Sobol indices are variance decompositions under declared uniform scenario weights, not probabilities of clinical correctness. Small sloppiness eigenvalues apply only to the three aggregated outputs used here.",
                "",
            ]
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-size", type=int, default=64, help="Sobol base size (power of two >=8)")
    parser.add_argument("--skip-global", action="store_true", help="run only structural comparisons")
    args = parser.parse_args()
    if args.base_size < 8 or args.base_size & (args.base_size - 1):
        parser.error("--base-size must be a power of two >=8")
    output = ROOT / "validation" / "stage1-4"
    output.mkdir(parents=True, exist_ok=True)
    structures = {}
    for protocol_id in ("passive-tilt-60", "passive-tilt-70"):
        protocol, _ = load_protocol(protocol_id, root=ROOT)
        comparison = compare_venous_structures(protocol, sample_interval=5.0)
        structures[protocol_id] = comparison
        (output / f"venous-structural-comparison-{protocol_id}.json").write_text(
            json.dumps(_jsonable(comparison), indent=2), encoding="utf-8"
        )
    global_result = None if args.skip_global else _global_analysis(args.base_size)
    if global_result is not None:
        (output / "global-sensitivity.json").write_text(
            json.dumps(_jsonable(global_result), indent=2), encoding="utf-8"
        )
    report = _markdown(structures, global_result)
    (output / "scientific-comparison-matrix.md").write_text(report, encoding="utf-8")
    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
