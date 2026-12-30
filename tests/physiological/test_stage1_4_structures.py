"""Stage 1.4 structural hypotheses (mathematical/physiological layers)."""

from __future__ import annotations

import numpy as np
import pytest

from ocpe_disease_models.config import load_protocol
from ocpe_disease_models.models.shared.architecture import (
    VENOUS_CONSTITUTIVE_LAWS,
    Stage14Architecture,
)
from ocpe_disease_models.models.shared.model import (
    ComputationalPatient,
    ProtocolSegment,
    RespiratoryProtocolSegment,
    dependent_venous_pressure,
)
from ocpe_disease_models.validation.structural_comparison import compare_venous_structures

pytestmark = [pytest.mark.mathematical, pytest.mark.physiological]


def _short_protocol(respiratory: bool = False):
    cls = RespiratoryProtocolSegment if respiratory else ProtocolSegment
    return [
        cls(start=0, end=60, label="supine"),
        cls(start=60, end=180, tilt_angle_deg=60, transition_duration=10, label="tilt"),
    ]


@pytest.mark.parametrize("law", VENOUS_CONSTITUTIVE_LAWS)
def test_constitutive_forms_match_supine_value_slope_and_monotonicity(law):
    architecture = Stage14Architecture(venous_constitutive_law=law)
    args = (900.0, 60.0, architecture, 0.0001)
    at_supine = dependent_venous_pressure(900.0, *args)
    assert at_supine == pytest.approx(15.0)
    step = 1e-3
    below = dependent_venous_pressure(900.0 - step, *args)
    above = dependent_venous_pressure(900.0 + step, *args)
    if law == "piecewise":
        assert (at_supine - below) / step == pytest.approx(1 / 60, rel=2e-5)
        assert (above - at_supine) / step == pytest.approx(2 / 60, rel=2e-5)
    else:
        assert (above - below) / (2 * step) == pytest.approx(1 / 60, rel=2e-5)
    volumes = np.linspace(500, 1000, 100)
    pressures = [dependent_venous_pressure(v, *args) for v in volumes]
    assert np.all(np.diff(pressures) > 0)


def test_constitutive_domain_boundaries_are_explicit():
    architecture = Stage14Architecture(
        venous_constitutive_law="arctan", venous_max_excess_volume_ml=100
    )
    with pytest.raises(FloatingPointError, match="domain boundary"):
        dependent_venous_pressure(1000, 900, 60, architecture, 0.0001)

    exponential = Stage14Architecture(
        venous_constitutive_law="exponential", venous_exponential_volume_scale_ml=1
    )
    with pytest.raises(FloatingPointError, match="numerical domain"):
        dependent_venous_pressure(1601, 900, 60, exponential, 0.0001)


def _extended_patient():
    architecture = Stage14Architecture(
        cardiopulmonary_baroreflex=True,
        catecholamine_pathway=True,
        dynamic_cerebral_outflow=True,
        dynamic_co2=True,
        supply_demand_pem=True,
    )
    return ComputationalPatient(
        architecture=architecture, phenotype_id="stage1-4-test-full"
    )


def test_extended_architecture_has_complete_supine_fixed_point():
    patient = _extended_patient()
    protocol = _short_protocol(respiratory=True)
    derivative = patient.rhs(0, patient.initial_state(), protocol)
    np.testing.assert_allclose(derivative, 0, atol=1e-12)
    assert len(patient.state_names) == 16


def test_extended_architecture_conserves_volume_and_serializes_state_layout(tmp_path):
    patient = _extended_patient()
    result = patient.simulate(
        _short_protocol(respiratory=True), sample_interval=2, max_step=1
    )
    totals = np.sum(result.states[:5], axis=0)
    assert np.max(np.abs(totals - totals[0])) < 1e-6
    result.save(tmp_path)
    import json

    payload = json.loads((tmp_path / "result.json").read_text())
    assert payload["state_names"] == list(patient.state_names)
    assert payload["metadata"]["model_version"] == "0.5.0-stage1.4"
    assert payload["metadata"]["stage1_4_architecture"]["dynamic_co2"] is True


def test_cardiopulmonary_unloading_is_separate_vascular_input():
    patient = ComputationalPatient(
        architecture=Stage14Architecture(cardiopulmonary_baroreflex=True)
    )
    state = patient.initial_state()
    protocol = _short_protocol()
    index = patient._extra_state_indices["cardiopulmonary_sympathetic_state"]
    state[index] = 1.0
    derived = patient._derived(0, state, protocol)
    assert derived["vascular_sympathetic_target"] > derived["baroreflex_target"]
    state[1] *= 0.9
    unloaded = patient._derived(0, state, protocol)
    assert unloaded["cardiopulmonary_target"] > derived["cardiopulmonary_target"]


def test_catecholamine_changes_effectors_without_changing_baroreflex_state():
    patient = ComputationalPatient(
        architecture=Stage14Architecture(catecholamine_pathway=True)
    )
    state = patient.initial_state()
    protocol = _short_protocol()
    baseline = patient._derived(0, state, protocol)
    state[patient._extra_state_indices["catecholamine_state"]] = 1.0
    stimulated = patient._derived(0, state, protocol)
    assert stimulated["heart_rate"] > baseline["heart_rate"]
    assert stimulated["stroke_volume"] > baseline["stroke_volume"]
    assert stimulated["systemic_resistance_effective"] > baseline["systemic_resistance_effective"]
    assert stimulated["baroreflex_target"] == baseline["baroreflex_target"]


def test_dynamic_ventilation_drives_co2_and_cerebral_target():
    patient = ComputationalPatient(architecture=Stage14Architecture(dynamic_co2=True))
    protocol = [RespiratoryProtocolSegment(start=0, end=300, ventilation_scale=1.2)]
    result = patient.simulate(protocol, sample_interval=2, max_step=1)
    assert result.outputs["arterial_co2_proxy_mmHg"][-1] < 40
    assert result.outputs["alveolar_ventilation_ml_s"][-1] > 40
    assert result.outputs["cerebral_flow_target"][-1] < result.outputs["cerebral_flow_target"][0]


def test_dynamic_co2_rejects_ambiguous_declared_end_tidal_driver():
    patient = ComputationalPatient(architecture=Stage14Architecture(dynamic_co2=True))
    with pytest.raises(ValueError, match="alternative drivers"):
        patient.simulate([ProtocolSegment(start=0, end=10, end_tidal_co2_mmHg=35)])


def test_dynamic_outflow_uses_max_intracranial_and_central_venous_pressure():
    architecture = Stage14Architecture(
        dynamic_cerebral_outflow=True,
        intracranial_pressure_mmHg=7,
        cerebral_venous_pressure_offset_mmHg=1,
    )
    patient = ComputationalPatient(architecture=architecture)
    state = patient.initial_state()
    protocol = _short_protocol()
    np.testing.assert_allclose(patient.rhs(0, state, protocol), 0, atol=1e-12)
    assert patient._derived(0, state, protocol)["cerebral_outflow_pressure"] == 7
    state[1] = 12 * patient.parameters.central_venous_compliance
    assert patient._derived(0, state, protocol)["cerebral_outflow_pressure"] == 13


def test_supply_demand_pem_uses_delivery_not_exertion_alone():
    patient = ComputationalPatient(
        architecture=Stage14Architecture(supply_demand_pem=True)
    )
    rest = patient._derived(0, patient.initial_state(), _short_protocol())
    assert rest["metabolic_supply_deficit"] == 0
    protocol = [ProtocolSegment(start=0, end=60, exertion=0.8)]
    exertion = patient._derived(0, patient.initial_state(), protocol)
    assert exertion["metabolic_supply_deficit"] > 0
    assert exertion["oxygen_delivery_index"] > 0


def test_architecture_and_respiratory_protocol_are_included_in_extended_hashes():
    protocol = [ProtocolSegment(start=0, end=10, label="rest")]
    default = ComputationalPatient().simulate(protocol)
    dormant_override = ComputationalPatient(
        architecture=Stage14Architecture(catecholamine_heart_rate_gain_bpm=11)
    ).simulate(protocol)
    assert not dormant_override.metadata["stage1_4_architecture"][
        "catecholamine_pathway"
    ]
    np.testing.assert_array_equal(default.states, dormant_override.states)
    assert default.metadata["configuration_sha256"] != dormant_override.metadata[
        "configuration_sha256"
    ]
    assert dormant_override.metadata["model_version"] == "0.5.0-stage1.4"

    patient = ComputationalPatient(architecture=Stage14Architecture(dynamic_co2=True))
    baseline = patient.simulate(
        [RespiratoryProtocolSegment(start=0, end=10, ventilation_scale=1.0)]
    )
    changed = patient.simulate(
        [RespiratoryProtocolSegment(start=0, end=10, ventilation_scale=1.1)]
    )
    assert baseline.metadata["configuration_sha256"] != changed.metadata[
        "configuration_sha256"
    ]


@pytest.mark.parametrize("law", VENOUS_CONSTITUTIVE_LAWS)
def test_venous_alternatives_conserve_volume_under_tilt(law):
    patient = ComputationalPatient(
        architecture=Stage14Architecture(venous_constitutive_law=law)
    )
    result = patient.simulate(_short_protocol(), sample_interval=2, max_step=1)
    totals = np.sum(result.states[:5], axis=0)
    assert np.max(np.abs(totals - totals[0])) < 1e-6


def test_structural_comparison_predeclares_no_selection():
    protocol, _ = load_protocol("passive-tilt-30")
    comparison = compare_venous_structures(protocol, sample_interval=10)
    assert comparison["selected_law"] is None
    assert len(comparison["records"]) == len(VENOUS_CONSTITUTIVE_LAWS)
    assert all(row["initial_rhs_inf_norm"] < 1e-8 for row in comparison["records"])
    assert all(row["total_stressed_volume_drift_ml"] < 1e-5 for row in comparison["records"])
