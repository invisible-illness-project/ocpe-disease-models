# OCPE Disease Models

Literature-grounded, executable research models of POTS, hEDS-associated orthostatic intolerance, ME/CFS post-exertional malaise (PEM), and Long COVID physiological subgroups, with scientific provenance and seven-layer validation.

**Research software only.** These models are reduced-order computational scenarios, not diagnostic tools, treatment guides, digital twins, or clinically validated representations of individual patients. A successful simulation or a POTS threshold crossing is not evidence of clinical validity.

## What is implemented

- A beat-averaged, volume-conserving cardiovascular and autonomic model. The default remains Stage 1.3 (model 0.4.0, twelve states) with five conserved stressed-volume compartments, differentiated vagal/cardiac-sympathetic/vascular-sympathetic effector states, explicit rhythmic and sustained muscle inputs, preload-dependent stroke volume, separate aortic/carotid/brain pressures, explicit tilt-angle and declared ETCO2 inputs, and normalized cerebral-flow index. Stage 1.3 redistributes peripheral compliances, adds one-sided dependent-venous quadratic elastance, and replaces unsupported phenotype-specific hydrostatic heights with common effective anatomy. The new constitutive form is an exploratory assumption, not a measured tissue property.
- Stage 1.4 (package 0.5.0) adds opt-in competing venous constitutive laws and exploratory cardiopulmonary, catecholamine, dynamic cerebral-outflow, CO₂/ventilation, and oxygen supply–demand PEM structures. Enabling all dynamic options yields sixteen states; no new pathway is enabled by default or promoted as validated disease physiology. All five venous laws remain scientifically unselected, and physiological Sobol analyses at N=16 and N=64 remain NOT_CONVERGED.
- POTS neuropathic, hyperadrenergic, hypovolemic, and explicitly mixed configurations.
- An exploratory hEDS lower-limb venous-compliance scenario (migrated from the original aggregated peripheral-compliance scenario); it does not generalize to other EDS subtypes or treat arterial elasticity as venous compliance.
- A phenomenological ME/CFS exertion → delayed stress → PEM → reduced subsequent capacity cascade with asymmetric recovery.
- Separate Long COVID autonomic and exertional/oxygen-extraction configurations rather than one uniform disease model.
- OCPE semantic packages, strict observation mapping, compact reproducible traces, six demonstrations, sensitivity/uncertainty analyses, and an end-to-end traceability audit.

OCPE 0.1 supplies specification, identifier, unit, evidence, package-validation, and observation-exchange infrastructure. The pinned OCPE revision does **not** contain a numerical solver. Numerical integration therefore lives in this repository; OCPE is not misrepresented as executing these equations.

## Setup

Python 3.11 or later is required. Installation fetches OCPE at exact commit `3f04b6f85566fbd4faa2fd8c0e8bdfe52750235d`.

```bash
python -m pip install -e '.[dev]'
```

For an offline source setup, install the pinned upstream `implementations/python` package first, then install this repository without replacing that pin. Source checkouts are discovered directly; installed wheels also include phenotype, protocol/simulation, and OCPE domain-package data. `OCPE_DM_ROOT` or an explicit adapter `package_dir` remains available for external/custom data roots. Literature and validation registries remain repository-level audit data. See `docs/reproducibility.md`.

## Run the demonstrations

```bash
python scripts/run_examples.py
```

This writes compact NPZ traces, JSON parameters/metadata/summaries, validated final-time OCPE observations, and figures under `examples/<example>/output/`. These are validation traces, not wearable or machine-learning datasets.

Run one simulation directly:

```bash
python scripts/simulate.py simulate \
  --phenotype pots-neuropathic \
  --protocol head-up-tilt \
  --output /tmp/pots-trace
```

## Validate

```bash
pytest -q
python scripts/audit_traceability.py --root . --strict --deterministic \
  --out-dir validation/traceability/audit
ocpe validate ocpe/packages/disease-models --strict
python scripts/run_sensitivity.py
python scripts/run_stage1_3_validation.py
python scripts/run_stage1_4_validation.py
python scripts/run_validation.py --no-analysis
```

The Stage 1.1 matrix writer is a historical reproduction command, not part of the current default validation sequence; it must not overwrite Stage 1.2 or Stage 1.3 evidence.

The seven layers—software, mathematical, physiological, disease phenotype, empirical, sensitivity/uncertainty, and scientific traceability—are reported separately. Empty test selections, missing references, failed scenarios, and strict-audit warnings are not converted into passes. See `docs/validation/validation-runbook.md`, `validation/reports/validation-report.md`, and the Stage 1.3/1.4 scientific comparison matrices for executed snapshots. Stage 1.3 distinguishes direct 60° experimental-angle comparisons from extrapolated 70° model-specific criteria; within-band results remain calibrated scenario agreements. Stage 1.4's all-pass mathematical constitutive gates do not select a law, and its N=16/N=64 Sobol runs remain NOT_CONVERGED.

## Scientific map

The auditable chain is:

```text
reference → evidence claim → mechanism → equation → parameter
          → implementation → validation test → simulation output
```

Start with:

- `literature/references.yaml` and `literature/bibliography.bib`
- disease reviews under `literature/{pots,eds,mecfs,long_covid,cross_disease}/`
- `literature/evidence_registry.yaml`
- `literature/mechanism_registry.yaml`
- `literature/equation_registry.yaml`
- `literature/parameter_registry.yaml`
- `validation/validation_registry.yaml`
- `simulations/simulation_registry.yaml`

`docs/architecture.md` explains the numerical and OCPE boundaries; `docs/methodology.md` documents equations and protocols; `docs/maturity-model.md` separates evidence grades from M0–M4 maturity; `docs/limitations.md` records unresolved scientific and engineering issues. `docs/technical-handoff.md` provides the release handoff, and `validation/reproducibility.json` binds the executed results to source and artifact hashes.

The Stage 1 design and review record lives under `docs/stage1/`:

- `docs/stage1/baseline-scientific-report.md` — audit of the original three-compartment implementation (Stage 0, preserved as history).
- `docs/stage1/literature-and-evidence-matrix.md` — evidence-to-mechanism decisions for the revision.
- `docs/stage1/revised-physiological-architecture.md` — the reviewed four-compartment eleven-state Stage 1 architecture and calibration record, preserved as history.

The Stage 1.1 architecture, scientific decisions, validation matrix, and readiness assessment are preserved under `docs/stage1-1/`; its generated time-resolved scientific comparison remains under `validation/stage1-1/`.

The Stage 1.3 baseline reproduction, parameter inventory, corrected causal graph, sensitivity/identifiability analysis, traceability matrix, implementation evidence, decision log, and readiness assessment are preserved under `docs/stage1-3/` and `validation/stage1-3/`. All four POTS configurations and Long-COVID-autonomic pass their unchanged sustained-HR scenario criteria. Narrow margins, calibration overlap, residual MAP over-defense, and the unvalidated elastance law remain disclosed. Stage 1.2 records remain preserved under their original paths.

The current Stage 1.4 architecture assessment, literature registry narrative, mathematical specification, structural comparison, identifiability/uncertainty analysis, implementation report, readiness assessment, and appended scientific decision log are under `docs/stage1-4/`. Generated constitutive and global-sensitivity evidence is under `validation/stage1-4/`. Overall scientific readiness remains PARTIAL and all new mechanisms remain M2.

## Scope

Stage 2 synthetic wearable dataset generation, large simulated cohorts, Stage 3 flare prediction, TSFM training, patient-facing software, and clinical recommendations are excluded. Deterministic grids and fixed-seed global-sensitivity designs are not synthetic patients and have no population probabilities.

## License and citation

Apache-2.0; see `LICENSE` and `CITATION.cff`. Preserve the OCPE commit and all reference identifiers when reusing scientific records.
