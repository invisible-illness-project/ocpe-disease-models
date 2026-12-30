# Reproducibility

How to reproduce the computational results of this repository, what metadata
is recorded with each run, and the known limits of that reproducibility.
Reproducibility here means *recomputing the same outputs from the same
configuration*; it is not validation and establishes nothing clinical.

## Environment

- Python ≥ 3.11 (CI exercises 3.11 and 3.12).
- The upstream OCPE engine is a pinned git dependency at commit
  **`3f04b6f85566fbd4faa2fd8c0e8bdfe52750235d`**. The pin appears in three
  places that must agree: `pyproject.toml` (dependency URL),
  `src/ocpe_disease_models/__init__.py::OCPE_COMMIT`, and
  `src/ocpe_disease_models/interfaces/ocpe_adapter/adapter.py::UPSTREAM_COMMIT`.

```bash
pip install -e '.[dev]'   # resolves ocpe from the pinned upstream commit
```

This install needs network access to GitHub. Offline equivalent (requires a
local upstream checkout whose HEAD is the pinned commit):

```bash
pip install -e /path/to/open-computational-physiology-engine/implementations/python
pip install pytest pytest-cov ruff jsonschema
```

## Command reference

All commands run from the repository root of a source checkout.

```bash
ruff check .                                              # lint
python -m pytest -q                                       # full test suite
python scripts/audit_traceability.py --root . --strict    # strict provenance audit (CI gate)
python -m ocpe validate ocpe/packages/disease-models --strict   # strict OCPE package validation
python scripts/run_examples.py                            # all six demonstrations
python scripts/run_sensitivity.py                         # deterministic sensitivity grids
python scripts/run_validation.py                          # seven-layer runner (regenerates sensitivity first)
python scripts/run_stage1_3_validation.py                # preserved Stage 1.3 experiments
python scripts/run_stage1_4_validation.py                  # Stage 1.4 structures/global analysis
python scripts/run_validation.py --no-analysis            # seven-layer runner, reuse sensitivity outputs
python scripts/simulate.py simulate --phenotype <id> --protocol <id> --output <dir>
```

Notes:

- Marker-scoped pytest runs (`-m mathematical`, etc.) select only
  implemented layers. An empty selection exits with code 5 and is a
  **failure, not a pass** ("missing means failing");
  `scripts/run_validation.py` enforces this per layer.
- `python -m ocpe validate ... --strict` checks structural/semantic package
  soundness only — never scientific or clinical validity.
- Example runners and `simulate.py` overwrite their output directories; the
  curated `examples/*/output/` artifacts are pinned by
  `simulations/simulation_registry.yaml`.

## Recorded metadata

Every persisted run records, per the scope note in
`simulations/simulation_registry.yaml`:

- **Configuration SHA256** (`configuration_sha256`) over the composed
  phenotype parameters and protocol. Non-default Stage 1.4 runs also include the
  complete architecture, including dormant non-default options; the exact
  default omits it to preserve legacy hashes.
- **Solver settings**: `sample_interval`, `max_step`, `rtol`, `atol`, and
  `seed` (the solver keys recognized by the sensitivity runner).
- **Dependency versions** and the **OCPE commit** (the pinned
  `3f04b6f85566fbd4faa2fd8c0e8bdfe52750235d`).
- **Model version**, **Python version**, and **repository commit** (also embedded in
  `validation/reports/validation-report.json`). The Python package is 0.5.0;
  default result metadata remains `model_version: 0.4.0`, while non-default
  Stage 1.4 results use `0.5.0-stage1.4`. The unchanged declarative OCPE domain
  package remains `disease-models@0.4.0`.

The traceability audit additionally records the repository git SHA
(`git rev-parse HEAD`, overridable via `TRACEABILITY_GIT_SHA`). With
`--deterministic`, timestamps and git invocation are suppressed so the audit
reports under `validation/traceability/audit/` are byte-for-byte
reproducible; the seven-layer runner always audits in deterministic mode.

Stage 1.3 sensitivity scenarios are deterministic computational grids over named parameter overrides. Stage 1.4 additionally uses fixed-seed Morris, scrambled-Sobol, and LHS numerical designs with declared uniform analysis weights. None is a synthetic patient cohort or population-level uncertainty estimate. Sobol bootstrap intervals resample design points, not patients. Seeds and designs are recorded; results are reproducible bit-for-bit only for the same dependency versions and platform. Both N=16 and N=64 physiological Sobol results remain `NOT_CONVERGED`; a reproducible non-converged estimate is still non-converged.

## Known limitations

- **Repository audit data remains external.** The wheel includes runtime phenotype, simulation/protocol, and OCPE domain-package data, with installed-data discovery fallbacks. Literature and validation registries, scientific reports, tests, and audit scripts remain repository-level data; strict audits and development commands still require a source checkout. `OCPE_DM_ROOT` or an explicit adapter `package_dir` can select external/custom data.
- **Pinned git dependency.** Installation resolves OCPE from GitHub at the
  pinned commit; without network, use the offline editable install above.
  One adapter test (`test_upstream_commit_matches_checkout`) additionally
  compares against a local upstream checkout path and skips when it is
  absent — the skip is environmental, not a result.
- **Layer coverage.** All seven declared layers have executable tests and are
  reported independently by `scripts/run_validation.py`. A green full-suite run
  alone is not a substitute for that layer report, strict traceability, or
  strict OCPE validation; none of these establishes clinical validity.
- **Platform numerics.** Solver outputs are deterministic for a fixed
  configuration and dependency set but may differ in trailing digits across
  BLAS/LAPACK builds and platforms; quantitative acceptance criteria carry
  tolerances for this reason.
