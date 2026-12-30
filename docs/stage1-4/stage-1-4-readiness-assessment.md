# Stage 1.4 readiness assessment

## Decision

**Scientific readiness remains PARTIAL.** No clinical readiness, diagnostic capability, patient-specific prediction, treatment guidance, or general-purpose synthetic-data readiness is established. New mechanisms are conservatively **M2**. The increase in test count, state options, registry records, or mathematical passes does not raise maturity.

## What Stage 1.4 supports

- A preserved, reproducible Stage 1.3 default with explicit opt-in structural alternatives and extended-result provenance.
- Five conservative dependent venous constitutive formulations with documented mathematical properties, parameter requirements, domains, and matched-scenario results.
- Separate exploratory candidates for low-pressure autonomic feedback, non-baroreflex catecholamine effects, dynamic cerebral outflow pressure, reduced CO₂/ventilation coupling, and oxygen supply–demand-gated exertional load.
- Analytic and physiological mathematical checks, exact stressed-volume conservation, equilibrium checks, domain/bounds enforcement, structural comparison, and reproducible global sensitivity tools.
- Honest evidence-to-equation-to-parameter-to-validation-to-simulation traceability, including non-convergence and no-selection outcomes.
- Portable phenotype/protocol/domain-package data in the built wheel.

These capabilities support exploratory deterministic research and future independent expert review. They do not establish that the new structures are correct human physiology.

## Decisive unresolved findings

### Structural uncertainty is material

All five venous laws pass mathematical gates but produce 70° sustained MAP from 52.84 to 106.30 mmHg and CO reductions from 14.55% to 61.99%. No independent regional pressure–volume observations were available to select a form. Quadratic remains default for backward compatibility, not demonstrated superiority.

### Global sensitivity has not converged

The N=16 pilot fails both prospective Sobol criteria. N=64 passes the N/2 difference criterion but its maximum total-order bootstrap half-width is 0.213633, above 0.15, so it remains **NOT_CONVERGED**. Dominance rankings and LHS envelopes are conditional exploratory results, not population uncertainty.

### Identifiability remains limited

Five parameters mapped to three aggregated outputs yield two numerical zero sloppiness eigenvalues. Other directions can be sloppy rather than identifiable. Physiological profile fitting was not performed because outputs overlap calibration and no independent measurement-error model exists. No χ² confidence claim or patient parameter estimate is made.

### Calibration is not independent validation

Stage 1.3 direct 60° CO/SV comparisons, CFI ranges, and sustained-HR phenotype criteria remain calibration-overlapping outcomes. Narrow CO and neuropathic-POTS HR margins and healthy MAP over-defense remain. Stage 1.4 does not relabel them as external validation or use them to select structures.

### Disease heterogeneity is not solved

POTS subtypes may require different pathways, but the new catecholamine and cardiopulmonary states do not establish diagnostic subtypes or primary/secondary hyperadrenergic mechanisms. hEDS compliance remains exploratory and cannot be generalized from arterial elasticity or historical mixed EDS cohorts. Long COVID remains heterogeneous beyond two executable scenarios. Supply–demand PEM gating does not explain molecular, inflammatory, mitochondrial, or neuroimmune causality, and delayed symptoms remain phenomenological.

### Physiological omissions remain

Dynamic unstressed volume, venous sympathetic capacitance, capillary filtration, valves, detailed cardiac chambers, respiratory mechanics, gas exchange, oxygen stores, cerebral vascular territories/CSF dynamics, endothelial/microvascular and immune mechanisms, and measured symptom mappings remain absent. The CO₂ state is a proxy; CFI is normalized; constant ICP is a boundary assumption.

## Registry and execution status

The strict traceability audit passes with zero errors and warnings. New validation records distinguish mathematical/directional PASS from scientific non-selection and Sobol NOT_CONVERGED. Three new simulation records bind the constitutive, pilot, and N=64 artifacts. The full executable suite result is 383 passed, 1 skipped; final audits and reproduction commands are recorded in the implementation report and reproducibility records. None of these execution statuses overrides the scientific limitations above.

## Prospective next research activities

1. **Acquire discriminating constitutive data.** Obtain independent regional venous pressure–volume and volume–time observations with clear transmural/lumen pressure definitions. Predeclare calibration and evaluation splits before selecting a law.
2. **Obtain genuinely independent orthostatic benchmarks.** Use multi-angle transient HR/MAP/CO/SV data, including direct 70° observations, rather than reusing calibration-era bands.
3. **Complete global-analysis convergence.** Increase/ redesign Sobol sampling until both prospective criteria pass; preserve failed runs. Propagate across structures, not only within quadratic form.
4. **Design identifiable experiments.** Combine transient regional pooling, central venous pressure, autonomic, ventilatory/CO₂, and exertional observations with explicit error models before profile or practical-identifiability claims.
5. **Test autonomic mechanisms separately.** Use measurements capable of distinguishing arterial/low-pressure reflex and non-baroreflex catecholamine effects; do not infer them from HR threshold agreement alone.
6. **Constrain cerebral/respiratory candidates.** Use paired ventilation, ETCO₂/PaCO₂ where feasible, pressure, and cerebral-flow observations while preserving surrogate limitations.
7. **Evaluate PEM without inventing causality.** Compare load-gating and delay/recovery alternatives against repeated-exertion observations, including heterogeneous onset and severity, without fitting unsupported molecular mechanisms.
8. **Resolve hEDS evidence applicability.** Separate current hEDS from historical JHS/EDS-HT/EDS-III and venous from arterial mechanics; retain contradictory findings.
9. **Defer excluded stages.** Wearable synthesis, TSFM/flare prediction, and patient-facing functionality require separate scientific justification and are not next steps implied by Stage 1.4 success.

## Release recommendation

Release Stage 1.4 only as an exploratory structural-research revision. The baseline and all historical records must remain reproducible; new candidates must remain opt-in until independent observations support promotion. This is a more informative and defensible research framework, not a validated disease model.
