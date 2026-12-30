# Stage 1.4 identifiability and uncertainty

## Scope and interpretation

The new module `src/ocpe_disease_models/validation/global_sensitivity.py` implements Latin hypercube sampling (LHS), Morris elementary effects, partial rank correlation coefficients (PRCC), scrambled-Sobol designs with Saltelli first-order and Jansen total-order estimators, design-point bootstrap intervals, local sloppiness spectra, and deterministic profile loss. Analytic tests verify the numerical methods independently of physiological convergence.

Sampling uses fixed seeds and declared uniform **analysis weights**. Samples and deterministic grids are not simulated patients, prevalence models, posterior distributions, or clinical prediction intervals. Output envelopes quantify computational scenario variation within the selected bounds and structure only.

## Physiological experiment

`scripts/run_stage1_4_validation.py` evaluates healthy 70° passive tilt. Five degrees of freedom are sampled:

| Parameter | Bounds | Constraint/meaning |
|---|---|---|
| Aortic baroreflex weight | 0.25–0.45 | Carotid weight is constrained as its complement; no invalid weight sum. |
| Lower-limb venous compliance | 50–70 mL/mmHg | Analysis range, not a clinical interval. |
| Dependent venous stiffening | `5e−5`–`1.5e−4 mmHg/mL²` | Existing quadratic structural coefficient. |
| Contractility sympathetic gain | 0.10–0.20 | Effective model gain. |
| HR cardiac-sympathetic gain | 10–20 bpm | Effective chronotropic gain. |

Outputs are sustained HR rise, sustained MAP, and cardiac-output reduction at 120 s. Seeds are Morris 1401, Sobol 1402, and LHS 1403. Morris uses 8 trajectories; LHS/PRCC uses 64 samples. Sobol convergence compares N/2 with N and uses 100 bootstrap 95% interval resamples over design points.

## Prospective convergence outcomes

Two criteria were declared: maximum absolute total-order N/2-versus-N difference ≤0.10 **and** maximum total-order bootstrap 95% CI half-width ≤0.15. Both runs are retained:

| Run | Maximum total-order difference | Criterion 1 | Maximum bootstrap half-width | Criterion 2 | Overall |
|---|---:|---|---:|---|---|
| Pilot N=16 | 0.254640 | FAIL | 0.414781 | FAIL | **NOT_CONVERGED** |
| N=64 | 0.0425165 | PASS | 0.213633 | FAIL | **NOT_CONVERGED** |

Increasing N improved both diagnostics but did not satisfy the interval criterion. Thresholds were not weakened, the pilot was not deleted, and N=64 is not described as a converged population uncertainty analysis. The bootstrap quantifies estimator/design variability under this setup, not biological variability.

## Screening and variance results

Morris mean absolute elementary effects (`μ*`) identify the dominant directions. For HR rise, HR cardiac-sympathetic gain has `μ*=4.0808 bpm`, largest among sampled inputs. Dependent venous stiffening has `μ*=14.4847 mmHg` for MAP and `14.3028 percentage points` for CO reduction; its nonzero `σ` indicates nonlinearity and/or interactions. These are screening results, not causal population effects.

At N=64, selected total-order Sobol indices are:

| Parameter | HR rise | MAP | CO reduction |
|---|---:|---:|---:|
| Aortic baroreflex weight | 0.0204 | 0.0105 | 0.00168 |
| Lower-limb compliance | 0.00527 | 0.0182 | 0.0159 |
| Dependent venous stiffening | 0.3057 | 0.9381 | 0.9197 |
| Contractility sympathetic gain | 0.00936 | 0.0153 | 0.0185 |
| HR cardiac-sympathetic gain | 0.6485 | 0.0212 | 0.0261 |

Because convergence is incomplete and total indices near/above one can reflect interactions and estimator variability, these are provisional rankings under declared weights. They show that structural constitutive uncertainty cannot be reduced to a small local coefficient perturbation. Negative first-order estimates in the full artifact are finite-sample estimator behavior, not negative variances.

PRCC supplies an independent rank-based view. HR cardiac-sympathetic gain has PRCC 0.8887 for HR rise. Other PRCC values are smaller and sometimes differ in apparent importance from variance screening, as expected when outputs are nonlinear/nonmonotonic and sampling designs differ. PRCC is not used to claim monotonic physiological causality.

## Uncertainty propagation

Across the 64 LHS scenarios, the 5th/50th/95th percentiles are:

| Output | p5 | p50 | p95 |
|---|---:|---:|---:|
| Sustained HR rise (bpm) | 11.2365 | 13.3740 | 15.3778 |
| Sustained MAP (mmHg) | 94.3694 | 103.3807 | 106.7309 |
| CO reduction at 120 s (%) | 13.9943 | 18.3878 | 26.6526 |

These are model-output envelopes conditional on the quadratic structure and selected bounds. They do not include the much larger between-law structural spread and are not population intervals.

## Sloppiness and identifiability

The local normalized sensitivity/FIM spectrum for five parameters and three aggregated outputs has eigenvalues approximately:

```text
397.7088, 23.2621, 0.139790, ~0, ~0
```

Two numerical zeros are expected with only three aggregated observables: at most three independent local output directions can be constrained. This exposes rank deficiency but does not prove that the other three directions are practically identifiable. Adding transient, regional pressure/volume, CO₂, ventilatory, or independent autonomic observations could change the spectrum; adding model outputs alone is not independent evidence.

Structural non-identifiability also remains: compliance, elastance form/coefficient, blood volume, hydrostatic height, cardiac compensation, and vascular gains can compensate. The five-law spread shows that a parameter-only uncertainty analysis conditional on quadratic form is incomplete.

## Profile loss: implemented, not overclaimed

Deterministic profile loss fixes one parameter and reoptimizes nuisance parameters, providing a tool for flat directions and practical non-identifiability. Analytic tests verify nuisance reoptimization. A physiological fit was **not run** because the available outputs overlap calibration-era bands and lack an independent measurement-error model. Consequently:

- no χ² threshold or confidence interval is claimed;
- no parameter is declared practically identifiable from model-generated observations;
- no patient fitting or population posterior is inferred.

A future profile study requires prospectively separated calibration/evaluation observations, transient measurements, an explicit error model, and structural alternatives fitted/comparison-tested under the same protocol.

## Required next uncertainty work

1. Increase Sobol design size and/or improve interval estimation until prospective convergence criteria are actually met; retain subsequent failures.
2. Extend global analysis to alternative constitutive laws and dynamic architecture switches rather than treating structure as fixed.
3. Acquire independent time-resolved regional data to constrain compliance/elastance/geometry combinations.
4. Report estimator uncertainty separately from biological variability and scenario-weight sensitivity.
5. Use profiles only with an explicit observation/error model and holdout evaluation.
