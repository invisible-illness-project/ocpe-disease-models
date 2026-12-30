"""Numerical verification of Stage 1.4 sensitivity/identifiability methods."""

from __future__ import annotations

import numpy as np
import pytest

from ocpe_disease_models.validation.global_sensitivity import (
    latin_hypercube,
    morris_screening,
    partial_rank_correlation,
    profile_loss,
    sloppiness_spectrum,
    sobol_analysis,
)

pytestmark = pytest.mark.sensitivity_uncertainty


def test_morris_linear_effects_and_seed_reproducibility():
    bounds = ((0.0, 2.0), (-1.0, 1.0), (10.0, 20.0))

    def linear(theta):
        return 3 * theta[0] - 2 * theta[1] + 0.5 * theta[2]

    first = morris_screening(linear, bounds, trajectories=8, seed=42)
    second = morris_screening(linear, bounds, trajectories=8, seed=42)
    np.testing.assert_allclose(first["elementary_effects"], second["elementary_effects"])
    np.testing.assert_allclose(first["mu_star"][:, 0], [6.0, 4.0, 5.0], atol=1e-12)
    np.testing.assert_allclose(first["sigma"], 0, atol=1e-12)


def test_sobol_additive_model_and_constant_output():
    def additive(theta):
        return [theta[0] + theta[1], 1.0]

    result = sobol_analysis(additive, ((0, 1), (0, 1)), base_size=32, seed=7)
    assert result["evaluations"] == 128
    np.testing.assert_allclose(result["first_order"][:, 0], [0.5, 0.5], atol=0.15)
    np.testing.assert_allclose(result["total_order"][:, 0], [0.5, 0.5], atol=0.15)
    assert np.all(np.isnan(result["first_order"][:, 1]))
    assert np.all(np.isnan(result["total_order"][:, 1]))


def test_sobol_bootstrap_intervals_are_reproducible_and_ordered():
    def additive(theta):
        return theta[0] + theta[1]

    kwargs = {"bounds": ((0, 1), (0, 1)), "base_size": 32, "seed": 7}
    result = sobol_analysis(additive, **kwargs, bootstrap_samples=25)
    repeated = sobol_analysis(additive, **kwargs, bootstrap_samples=25)
    for key in ("first_order_ci95", "total_order_ci95"):
        intervals = result[key]
        assert intervals.shape == (2, 2, 1)
        assert np.all(np.isfinite(intervals))
        assert np.all(intervals[0] <= intervals[1])
        np.testing.assert_array_equal(intervals, repeated[key])


def test_convergence_rejects_nonfinite_bootstrap_intervals():
    from scripts.run_stage1_4_validation import _convergence_diagnostics

    sobol = {
        "total_order": np.array([[0.4]]),
        "total_order_ci95": np.array([[[0.2]], [[np.nan]]]),
    }
    result = _convergence_diagnostics(sobol, {"total_order": np.array([[0.35]])})
    assert result["status"] == "NOT_CONVERGED"
    assert result["all_required_estimates_finite"] is False
    assert np.isnan(result["max_total_order_bootstrap_ci_half_width"])


def test_prcc_recovers_linear_signs():
    bounds = ((0, 1), (0, 2), (0, 3))
    samples = latin_hypercube(bounds, 100, seed=11)
    outputs = samples[:, 0] - 2 * samples[:, 1] + 0 * samples[:, 2]
    coefficients = partial_rank_correlation(samples, outputs)
    assert coefficients[0, 0] > 0.5
    assert coefficients[1, 0] < -0.5
    assert abs(coefficients[2, 0]) < 0.2


def test_sloppiness_identifies_unconstrained_parameter_combination():
    spectrum = sloppiness_spectrum(
        lambda theta: np.array([theta[0] + theta[1]]),
        nominal=(1.0, 1.0),
        bounds=((0, 2), (0, 2)),
    )
    assert spectrum["eigenvalues"][0] > 1
    assert spectrum["eigenvalues"][1] == pytest.approx(0, abs=1e-16)
    np.testing.assert_allclose(np.abs(spectrum["eigenvectors"][:, 1]), [2**-0.5] * 2)


def test_profile_loss_reoptimizes_nuisance_without_probability_claim():
    nominal = np.array([1.0, 2.0])
    bounds = ((0, 2), (0, 3))

    def loss(theta):
        return float((theta[0] - 1) ** 2 + (theta[1] - 2) ** 2)

    fixed = np.array([0.0, 0.5, 1.0, 1.5, 2.0])
    profile = profile_loss(loss, nominal, bounds, 0, fixed)
    np.testing.assert_allclose(profile, (fixed - 1) ** 2, atol=1e-6)
