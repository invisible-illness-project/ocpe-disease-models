"""Prospective structural experiments without calibration-target selection."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import asdict
from typing import Any

import numpy as np

from ..models.shared.architecture import VENOUS_CONSTITUTIVE_LAWS, Stage14Architecture
from ..models.shared.model import ComputationalPatient, ModelParameters, ProtocolSegment

# Declared before executing Stage 1.4 comparisons. These are mathematical gates,
# not fitted physiological acceptance bands.
VENOUS_COMPARISON_CRITERIA = {
    "initial_rhs_inf_norm_max": 1e-8,
    "total_stressed_volume_drift_ml_max": 1e-5,
    "required_finite_outputs": True,
    "selection_rule": (
        "No constitutive law is selected without independent dependent venous "
        "pressure-volume observations and a prospective calibration/evaluation split."
    ),
}


def compare_venous_structures(
    protocol: Sequence[ProtocolSegment],
    parameters: ModelParameters | None = None,
    sample_interval: float = 5.0,
    max_step: float = 2.0,
) -> dict[str, Any]:
    """Run matched-supine venous constitutive alternatives and retain failures."""
    parameters = parameters or ModelParameters()
    records = []
    for law in VENOUS_CONSTITUTIVE_LAWS:
        architecture = Stage14Architecture(venous_constitutive_law=law)
        patient = ComputationalPatient(
            parameters=parameters,
            phenotype_id=f"stage1-4-venous-{law}",
            architecture=architecture,
        )
        record: dict[str, Any] = {
            "law": law,
            "architecture": asdict(architecture),
            "extra_constitutive_parameters": {
                "linear": 0,
                "quadratic": 1,
                "piecewise": 1,
                "exponential": 1,
                "arctan": 1,
            }[law],
        }
        try:
            initial_derivative = patient.rhs(0.0, patient.initial_state(), protocol)
            result = patient.simulate(
                protocol,
                sample_interval=sample_interval,
                max_step=max_step,
            )
            volume_drift = np.max(
                np.abs(
                    np.sum(result.states[:5], axis=0)
                    - np.sum(result.states[:5, 0])
                )
            )
            upright = [s for s in protocol if s.resolved_tilt_angle_deg() > 0]
            if upright:
                start = upright[0].start
                end = upright[-1].end
                sustained_start = max(start, end - 120.0)
                baseline_end = max(0.0, start - 2.0)
                metrics = {
                    "sustained_heart_rate_rise_bpm": result.metric(
                        "heart_rate", sustained_start, end
                    )
                    - result.metric("heart_rate", 0.0, baseline_end),
                    "sustained_mean_arterial_pressure_mmHg": result.metric(
                        "mean_arterial_pressure", sustained_start, end
                    ),
                    "sustained_cardiac_output_reduction_percent": 100.0
                    * (
                        result.metric("cardiac_output", 0.0, baseline_end)
                        - result.metric("cardiac_output", sustained_start, end)
                    )
                    / result.metric("cardiac_output", 0.0, baseline_end),
                    "final_lower_limb_stressed_volume_ml": float(
                        result.outputs["lower_limb_venous_volume"][-1]
                    ),
                    "final_lower_limb_dependent_lumen_pressure_mmHg": float(
                        result.outputs["lower_limb_venous_pressure"][-1]
                        + patient._hydrostatic_pressure(
                            parameters.lower_limb_hydrostatic_height_cm,
                            result.outputs["upright"][-1],
                        )
                    ),
                }
            else:
                metrics = {}
            initial_norm = float(np.max(np.abs(initial_derivative)))
            record.update(
                {
                    "status": "PASS"
                    if initial_norm <= VENOUS_COMPARISON_CRITERIA["initial_rhs_inf_norm_max"]
                    and volume_drift
                    <= VENOUS_COMPARISON_CRITERIA["total_stressed_volume_drift_ml_max"]
                    else "FAIL",
                    "initial_rhs_inf_norm": initial_norm,
                    "total_stressed_volume_drift_ml": float(volume_drift),
                    "configuration_sha256": result.metadata["configuration_sha256"],
                    "metrics": metrics,
                }
            )
        except (ValueError, FloatingPointError, RuntimeError) as exc:
            record.update({"status": "FAIL", "error": str(exc)})
        records.append(record)
    return {
        "experiment": "matched-supine dependent venous constitutive comparison",
        "scientific_status": "structural scenario analysis; not independent validation",
        "prospective_criteria": VENOUS_COMPARISON_CRITERIA,
        "records": records,
        "selected_law": None,
        "selection_status": "not selected: independent constitutive observations unavailable",
    }
