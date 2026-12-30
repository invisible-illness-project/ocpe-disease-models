"""Reproducible global sensitivity and identifiability numerical methods.

Sampling distributions are analysis weights over declared scenario bounds, not
patient populations or prevalence estimates. Synthetic observations may verify
an inverse pipeline but are not independent physiological validation.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any

import numpy as np
from scipy.optimize import minimize
from scipy.stats import qmc, rankdata

Array = np.ndarray
Evaluator = Callable[[Array], Array | Sequence[float] | float]


def _evaluate(evaluator: Evaluator, samples: Array) -> Array:
    values = [np.atleast_1d(evaluator(sample)) for sample in np.atleast_2d(samples)]
    return np.asarray(values, dtype=float)


def _scale(unit_samples: Array, bounds: Array) -> Array:
    return bounds[:, 0] + unit_samples * (bounds[:, 1] - bounds[:, 0])


def latin_hypercube(bounds: Sequence[Sequence[float]], n: int, seed: int = 0) -> Array:
    """Return an LHS in parameter units with a fixed, recorded seed."""
    bounds_array = np.asarray(bounds, dtype=float)
    if n < 2 or np.any(bounds_array[:, 1] <= bounds_array[:, 0]):
        raise ValueError("Require n>=2 and strictly increasing finite bounds")
    if not np.all(np.isfinite(bounds_array)):
        raise ValueError("Bounds must be finite")
    unit = qmc.LatinHypercube(d=len(bounds_array), seed=seed).random(n)
    return _scale(unit, bounds_array)


def partial_rank_correlation(samples: Array, outputs: Array) -> Array:
    """PRCC for each parameter/output pair using ranked linear residuals.

    Monotonicity is a scientific precondition, not something this statistic
    proves. The returned matrix has shape (n_parameters, n_outputs).
    """
    x = np.atleast_2d(samples)
    y = np.asarray(outputs, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    if len(x) != len(y) or len(x) <= x.shape[1] + 2:
        raise ValueError("Insufficient matched samples for PRCC")
    ranked = np.column_stack(
        [rankdata(x[:, j]) for j in range(x.shape[1])]
        + [rankdata(y[:, j]) for j in range(y.shape[1])]
    )
    correlation = np.corrcoef(ranked, rowvar=False)
    if not np.all(np.isfinite(correlation)):
        raise ValueError("PRCC is undefined for a constant ranked input or output")
    precision = np.linalg.pinv(correlation)
    k = x.shape[1]
    result = np.zeros((k, y.shape[1]))
    for i in range(k):
        for j in range(y.shape[1]):
            column = k + j
            denominator = np.sqrt(precision[i, i] * precision[column, column])
            result[i, j] = -precision[i, column] / denominator
    return result


def morris_screening(
    evaluator: Evaluator,
    bounds: Sequence[Sequence[float]],
    trajectories: int = 16,
    seed: int = 0,
    delta: float = 2.0 / 3.0,
) -> dict[str, Array]:
    """Morris mu*, mu and sigma with explicit parameter-order alignment."""
    bounds_array = np.asarray(bounds, dtype=float)
    k = len(bounds_array)
    if trajectories < 2 or not 0 < delta < 1:
        raise ValueError("Require at least two trajectories and delta in (0, 1)")
    rng = np.random.default_rng(seed)
    all_effects: list[Array] = []
    for _ in range(trajectories):
        current = rng.random(k) * (1.0 - delta)
        value = np.atleast_1d(evaluator(_scale(current, bounds_array)))
        effects = np.zeros((k, len(value)), dtype=float)
        for parameter in rng.permutation(k):
            direction = 1.0 if rng.random() >= 0.5 else -1.0
            if not 0 <= current[parameter] + direction * delta <= 1:
                direction *= -1.0
            perturbed = current.copy()
            perturbed[parameter] += direction * delta
            perturbed_value = np.atleast_1d(
                evaluator(_scale(perturbed, bounds_array))
            )
            effects[parameter] = (perturbed_value - value) / (direction * delta)
            current = perturbed
            value = perturbed_value
        all_effects.append(effects)
    effect_array = np.asarray(all_effects)
    return {
        "elementary_effects": effect_array,
        "mu": np.mean(effect_array, axis=0),
        "mu_star": np.mean(np.abs(effect_array), axis=0),
        "sigma": np.std(effect_array, axis=0, ddof=1),
    }


def _saltelli_from_values(a: Array, b: Array, ab: Array) -> dict[str, Array]:
    """Saltelli first-order and Jansen total-order estimators."""
    a = np.atleast_2d(a)
    b = np.atleast_2d(b)
    ab = np.asarray(ab)
    k = ab.shape[0]
    m = a.shape[1]
    first = np.full((k, m), np.nan)
    total = np.full((k, m), np.nan)
    variance = np.var(np.vstack((a, b)), axis=0, ddof=1)
    for i in range(k):
        for j in range(m):
            if variance[j] <= 1e-30:
                continue
            first[i, j] = np.mean(b[:, j] * (ab[i, :, j] - a[:, j])) / variance[j]
            total[i, j] = np.mean((a[:, j] - ab[i, :, j]) ** 2) / (2 * variance[j])
    return {"first_order": first, "total_order": total}


def sobol_analysis(
    evaluator: Evaluator,
    bounds: Sequence[Sequence[float]],
    base_size: int = 64,
    seed: int = 0,
    bootstrap_samples: int = 0,
) -> dict[str, Any]:
    """Saltelli/Jansen Sobol analysis using a scrambled Sobol design.

    ``base_size`` must be a power of two so ``random_base2`` balance is retained.
    Bootstrap intervals resample base points, not model-generated patients.
    """
    bounds_array = np.asarray(bounds, dtype=float)
    k = len(bounds_array)
    if base_size < 4 or base_size & (base_size - 1):
        raise ValueError("base_size must be a power of two >=4")
    design = qmc.Sobol(d=2 * k, scramble=True, seed=seed).random_base2(
        int(np.log2(base_size))
    )
    a_unit, b_unit = design[:, :k], design[:, k:]
    a = _evaluate(evaluator, _scale(a_unit, bounds_array))
    b = _evaluate(evaluator, _scale(b_unit, bounds_array))
    ab = np.empty((k, base_size, a.shape[1]))
    for i in range(k):
        mixed = a_unit.copy()
        mixed[:, i] = b_unit[:, i]
        ab[i] = _evaluate(evaluator, _scale(mixed, bounds_array))
    result: dict[str, Any] = _saltelli_from_values(a, b, ab)
    result["evaluations"] = base_size * (k + 2)
    if bootstrap_samples:
        rng = np.random.default_rng(seed + 1)
        first_boot = np.empty((bootstrap_samples, k, a.shape[1]))
        total_boot = np.empty_like(first_boot)
        for sample in range(bootstrap_samples):
            indices = rng.integers(0, base_size, base_size)
            estimates = _saltelli_from_values(a[indices], b[indices], ab[:, indices])
            first_boot[sample] = estimates["first_order"]
            total_boot[sample] = estimates["total_order"]
        result["first_order_ci95"] = np.percentile(first_boot, [2.5, 97.5], axis=0)
        result["total_order_ci95"] = np.percentile(total_boot, [2.5, 97.5], axis=0)
    return result


def sloppiness_spectrum(
    observables: Evaluator,
    nominal: Sequence[float],
    bounds: Sequence[Sequence[float]],
    relative_step: float = 1e-4,
) -> dict[str, Array]:
    """Eigen-decompose a normalized finite-difference sensitivity information matrix.

    Small eigenvalues indicate weakly constrained combinations for the supplied
    observables only; this is not practical identifiability under measurement noise.
    """
    theta = np.asarray(nominal, dtype=float)
    bounds_array = np.asarray(bounds, dtype=float)
    scale = bounds_array[:, 1] - bounds_array[:, 0]
    columns = []
    for i in range(len(theta)):
        step = relative_step * scale[i]
        upper = theta.copy()
        lower = theta.copy()
        upper[i] = min(bounds_array[i, 1], theta[i] + step)
        lower[i] = max(bounds_array[i, 0], theta[i] - step)
        derivative = (
            np.atleast_1d(observables(upper)) - np.atleast_1d(observables(lower))
        ) / (upper[i] - lower[i])
        columns.append(derivative * scale[i])
    sensitivity = np.column_stack(columns)
    information = sensitivity.T @ sensitivity
    eigenvalues, eigenvectors = np.linalg.eigh(information)
    order = np.argsort(eigenvalues)[::-1]
    return {
        "sensitivity_matrix": sensitivity,
        "eigenvalues": eigenvalues[order],
        "eigenvectors": eigenvectors[:, order],
    }


def profile_loss(
    loss: Callable[[Array], float],
    nominal: Sequence[float],
    bounds: Sequence[Sequence[float]],
    parameter_index: int,
    fixed_values: Sequence[float],
) -> Array:
    """Profile deterministic scenario loss, reoptimizing nuisance parameters.

    No chi-square threshold or practical-identifiability claim is implied without
    an explicit measurement-error model and independent experimental data.
    """
    theta = np.asarray(nominal, dtype=float)
    bounds_array = np.asarray(bounds, dtype=float)
    nuisance = [i for i in range(len(theta)) if i != parameter_index]
    profile = []
    for fixed in fixed_values:
        def objective(nuisance_values: Array, fixed_value: float = fixed) -> float:
            candidate = theta.copy()
            candidate[parameter_index] = fixed_value
            candidate[nuisance] = nuisance_values
            return float(loss(candidate))

        result = minimize(
            objective,
            theta[nuisance],
            method="Powell",
            bounds=[bounds_array[i] for i in nuisance],
            options={"maxiter": 200, "xtol": 1e-6, "ftol": 1e-8},
        )
        if not result.success:
            raise RuntimeError(f"Profile optimization failed: {result.message}")
        profile.append(float(result.fun))
    return np.asarray(profile)
