# Stage 1.4 implementation report

## Compatibility and versioning

Package version is 0.5.0. The default `Stage14Architecture` preserves Stage 1.3 behavior and persisted result metadata `model_version: 0.4.0`; opt-in structures use `0.5.0-stage1.4`. Legacy state order, default output names, configuration hashes, numerical regression fixtures, phenotype declarations, and OCPE domain-package version 0.4.0 are preserved. The OCPE package version is unchanged because its declarations were not changed.

## Implemented components

| Path | Change |
|---|---|
| `src/ocpe_disease_models/models/shared/architecture.py` | Frozen, validated architecture object; five venous laws; conditional state names; explicit exploratory defaults; legacy-equivalence check. |
| `src/ocpe_disease_models/models/shared/model.py` | Public dependent venous pressure function; optional cardiopulmonary, catecholamine, cerebral-outflow, dynamic CO₂/ventilation, and supply–demand PEM equations; conditional states/outputs/metadata; `RespiratoryProtocolSegment`; serialization of state names. |
| `src/ocpe_disease_models/validation/global_sensitivity.py` | LHS, Morris, PRCC, Saltelli/Jansen Sobol estimators, bootstrap design-point intervals, sloppiness spectrum, and deterministic profile loss. |
| `src/ocpe_disease_models/validation/structural_comparison.py` | Matched constitutive runner with prospective mathematical gates, failure retention, and mandatory `selected_law: null`. |
| `scripts/run_stage1_4_validation.py` | Reproducible 60°/70° structural comparisons and global sensitivity/uncertainty experiments with fixed seeds and convergence diagnostics. |
| `src/ocpe_disease_models/config.py`, `interfaces/ocpe_adapter/adapter.py`, `pyproject.toml` | Wheel data inclusion and source/package-data discovery for phenotypes, simulations, and OCPE domain-package data. |
| Seven scientific registries | Verified references, evidence, mechanisms, equations, parameters, validation records, and simulation provenance. |

Architecture values are validated for finiteness and positive/nonnegative domains. The arctan constitutive law rejects excess volume outside its explicit domain. Dynamic CO₂ and declared ETCO₂ are mutually exclusive drivers; ventilation scaling requires dynamic CO₂. Extended results include the full architecture and exploratory scientific status.

## Mathematical and numerical corrections during development

The implementation process retained scientific rather than test-driven corrections: the piecewise law is explicitly value-continuous but slope-discontinuous; the structural matrix computes dependent-lumen pressure directly rather than reading a legacy-absent output; Sobol parameter count, one-output PRCC shape, Morris assertions, and profile-loss closure binding were corrected; an unused Morris stub was removed. N=16 non-convergence was preserved and followed by N=64, which also remains non-converged. No acceptance threshold was relaxed.

Wheel portability initially failed because package-data discovery used the wrong parent. The installed-data fallback was corrected and the rebuilt wheel was checked outside the source checkout for `healthy-reference`, `head-up-tilt`, and OCPE package loading. Registry indentation, execution-summary placement, and confidence-enum errors found by the strict audit were corrected without changing the underlying scientific claims. The full-suite integration check also exposed that its parameter-default assertion understood only `ModelParameters`; it was extended to resolve and verify qualified `Stage14Architecture.<field>` defaults rather than bypassing those records.

Pre-release review also replaced silent exponential saturation with an explicit numerical-domain error, made non-default dynamic cerebral outflow initialization consistent with its RHS, and added regression coverage for both. Default and explicitly default architectures now have a direct numerical-identity test against the approved legacy fixture. Sobol convergence diagnostics reject any non-finite required estimate or bootstrap interval rather than skipping it, and analytic tests cover first-order indices and reproducible bootstrap intervals. Architecture and respiratory-protocol hash coverage guards extended-run provenance.

## Verification evidence

The implementation was checked in explicit layers to avoid execution-window truncation:

- 212 passed, 1 skipped across unit, integration, mathematical, and regression tests;
- 104 physiological tests passed;
- 29 EDS/Long-COVID/POTS tests passed;
- 6 ME/CFS tests passed;
- 32 empirical/sensitivity tests passed;
- **total: 383 passed, 1 skipped**.

The optional skip is the existing test requiring a local upstream OCPE checkout; installed-engine strict validation is separate. New tests cover constitutive values/slopes/monotonicity, arctan and exponential domain failures, the full sixteen-state fixed point, conservation for every venous law, serialization, independent autonomic couplings, dynamic respiratory/cerebral behavior (including non-default outflow initialization), ambiguous-driver rejection, supply–demand PEM, no-selection policy, direct default-versus-explicit legacy numerical identity, architecture/protocol hashing, non-finite convergence rejection, and analytic global-sensitivity/profile methods with first-order and bootstrap-interval checks.

Strict seven-registry traceability passes with **0 errors, 0 warnings, 0 infos**. Final strict OCPE validation also reports **0 errors, 0 warnings**, and Ruff passes. The seven-layer runner and post-documentation execution records are maintained in `validation/reproducibility.json` and `validation/reports/`; a green suite is not scientific validation.

## Generated scientific artifacts

- `validation/stage1-4/venous-structural-comparison-passive-tilt-60.json`
- `validation/stage1-4/venous-structural-comparison-passive-tilt-70.json`
- `validation/stage1-4/global-sensitivity-pilot-n16.json`
- `validation/stage1-4/global-sensitivity.json`
- `validation/stage1-4/scientific-comparison-matrix-pilot-n16.md`
- `validation/stage1-4/scientific-comparison-matrix.md`
- corresponding run logs

All ten constitutive records pass mathematical gates; no law is selected. Both N=16 and N=64 physiological Sobol experiments are `NOT_CONVERGED`. These outcomes are scientific results, not failed software tests to hide.

## Documentation integration

The seven required reports are under `docs/stage1-4/`; `scientific-decision-log.md` appends Stage 1.4 decisions without modifying the Stage 1.3 log. Architecture, limitations, roadmap, reproducibility, README, validation records, and simulation records point to these artifacts through existing conventions. No parallel evidence or validation registry was introduced.

## Remaining engineering/scientific boundaries

Local execution is not a claim about remote Python 3.11/3.12 CI. Numerical reproducibility remains dependency/platform-specific. Package-data portability does not make literature/validation registries part of the runtime wheel. Solver success does not establish physiological realism. Most importantly, all new dynamic mechanisms remain opt-in M2 candidates and overall readiness remains PARTIAL.
