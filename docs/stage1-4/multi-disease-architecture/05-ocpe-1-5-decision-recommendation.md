# OCPE 1.5 Decision Recommendation

> **SELECT OPTION B — ARCHITECTURE-PRESERVING MODULARIZATION.** Preserve the Stage 1.3 default and Stage 1.4 opt-in numerical behavior behind compatibility fixtures; introduce explicit mechanism, disease-preset, composition, validation, and change contracts; then add patient and observation layers through independently gated schemas. Do not replace the physiological engine with generative AI and do not proceed directly to wearable dataset release.

**Decision status:** recommendation only. No source code, parameters, configuration files, datasets, issues, branches, or pull requests were changed by this investigation, and no OCPE 1.5 remediation has been initiated.

**Evidence baseline:** `ocpe-disease-models@b0da89ef8729e8ba168cf6fa740475bbf8c081af`; OCPE core `3f04b6f85566fbd4faa2fd8c0e8bdfe52750235d`. Decision confidence is **moderate-high, approximately 80%**.

## Decision rationale

The investigation does not support the claim that representing several systemic disorders in one framework inherently reduces scientific validity. Healthy, POTS, ME/CFS, Long COVID subgroups, hEDS-associated features, and a non-conflicting multi-label positive control can be instantiated through shared dynamics. Common conservation laws, protocols, solver safeguards, semantics, and provenance are scientific and engineering assets.

The investigation does support selective architectural change. Disease independence currently exists mainly at preset and test-selection level. Global effective parameters create conflicts between independently curated presets, patient-wide structural options create a large regression blast radius, and generic comorbidity composition detects conflicts without modeling interactions. Patient heterogeneity and wearable observation generation are absent, while structural and practical identifiability remain unresolved.

| Evidence | Decision meaning |
| :--- | :--- |
| 85 configuration/mathematical tests and 35 disease-phenotype tests passed in the focused rerun; strict traceability and OCPE semantic checks passed. | No observed basic software or semantic failure justifies a wholesale rewrite. |
| Five conserved stressed-volume compartments, differentiated autonomic states, explicit protocols, fixed points, deterministic hashes, and preserved validation artifacts are implemented. | Retain the numerical and reproducibility substrate behind stable interfaces. |
| Required POTS + ME/CFS and triple configurations fail on unequal chronotropic gains; the non-conflicting POTS + Long-COVID-exertional control runs as a parameter-wise union. | Remediate parameter ownership and comorbidity semantics rather than splitting into independent solvers. |
| Long-COVID-exertional and healthy match in 52 of 55 public arrays under tilt; repeated exertion excites ME/CFS PEM dynamics. | Protocol and observation design must be tied to active mechanisms before judging disease fidelity. |
| Five venous laws differ materially and remain unselected; local rank deficiency and non-converged Sobol analyses are recorded. | Architecture changes alone cannot establish scientific validity; structural and identifiability gates are mandatory. |
| No stochastic patient hierarchy or ECG/PPG/HRV/EDA/respiratory waveform/accelerometry/temperature/sleep generator is implemented. | Passing compatibility and disease tests must not be treated as Stage 2 dataset readiness. |

## Why the alternatives are not selected

| Path | Expected benefit | Reason not selected now |
| :--- | :--- | :--- |
| Continue flat disease-parameter expansion | Lowest immediate engineering effort and unchanged runtime. | Leaves global ownership, comorbidity, patient variation, and observation limitations intact; scientific and coordination risk grows with every preset. |
| Wholesale numerical-engine redesign | Could remove legacy constraints if the existing substrate were inseparable from the required contracts. | No such incompatibility has been demonstrated. It would discard useful conservation, protocol, regression, and provenance behavior and create avoidable revalidation cost. |
| Split into independent disease solvers | Maximal disease-code isolation. | Duplicates shared physiology, weakens controlled comparisons, and scales poorly for shared abnormalities and comorbidity. |
| Proceed directly to generative wearable datasets | Earlier visible data products. | Current outputs are validation traces, not patient distributions or wearable signals. Plausible morphology would not resolve latent physiological or scientific uncertainty. |
| **Option B: preserve and modularize** | Retains validated software behavior while creating explicit ownership and a path to the hybrid hierarchy. | **Selected.** It is the only path that directly addresses observed coupling while requiring evidence before a more disruptive decision. |

## Target architectural direction

The long-term target is a **hybrid hierarchical architecture**: patient characteristics and context → physiological baseline → active mechanisms → explicit interactions → protocol-dependent dynamic response → latent observations → sensor-specific outputs. Mechanism-centric modules reside inside that hierarchy, and disease labels remain evidence-informed presets and reporting metadata.

Option B is the migration decision, not a claim that the current disease-module abstraction is sufficient forever. The near-term shape is a shared core with independently validated disease presets; the internal abstraction becomes mechanism-centric as contracts are introduced. Patient and sensor layers remain inactive until their own evidence and validation gates pass.

## Recommended decision sequence

1. Freeze the numerical and semantic baseline: default and opt-in configurations, resolved parameter mappings, protocol definitions, solver settings, output fixtures, evidence records, and known failures.
2. Authorize only a bounded compatibility proof before broader remediation. Extract a small vertical slice behind interfaces while preserving equations, nominal values, and recorded behavior.
3. Partition parameter semantics into patient baseline, shared constitutive, mechanism-owned, disease-preset, interaction, and observation namespaces, with a legacy resolution mapping.
4. Convert disease YAML records into evidence-informed presets that declare active mechanisms, subgroup scope, validation ownership, limitations, and release status.
5. Introduce composition rules for state ownership, legal combinations, order independence, explicit interactions, and machine-readable non-identifiability or unsupported-combination outcomes.
6. Introduce patient and observation interfaces as schemas and validation contracts first. Schema creation alone does not authorize cohort sampling or waveform generation.
7. Promote changes only through compatibility, independence, comorbidity, identifiability, and intended-use gates with preserved negative results and independent review.

## Go/no-go gates

### Gate 1 — compatibility

| Required evidence | Pass condition | Failure action |
| :--- | :--- | :--- |
| Legacy configuration resolution | Existing IDs resolve to the same effective parameters, architecture options, protocol semantics, solver settings, and scientific-status labels through the compatibility mapping. | Block promotion; correct the adapter or record an explicitly reviewed scientific version change. |
| Numerical fixtures | Default and opt-in outputs remain within pre-registered numerical tolerances; finite-state, volume, fixed-point, and autonomic/cerebral bounds pass. | Classify adapter defects separately from inseparable dynamics; do not silently retune values to force agreement. |
| Regression and provenance | Existing focused and full required suites pass, configuration/artifact provenance remains complete, and intentional changes have an explicit impact record. | Preserve the failure and stop dependent disease or dataset promotion. |

### Gate 2 — disease and mechanism independence

| Required evidence | Pass condition | Failure action |
| :--- | :--- | :--- |
| Isolated activation and ablation | Each disease preset declares its active mechanisms and can be tested without editing unrelated mechanisms or duplicating the engine. | Revise the implicated boundary rather than creating a private disease solver by default. |
| Change-localization matrix | A preset-only change affects only its declared scope; a shared-mechanism change has an explicit, reviewed cross-disease impact matrix. | Block unrelated silent behavioral changes and complete protocol-excitation review for unexpected zero effects. |
| Independent scientific records | Each preset carries its evidence, calibration status, characteristic and non-discriminating protocols, empirical anchors, limitations, and negative results. | Keep the preset at scenario/research readiness; do not infer validity from construction or pytest success. |

### Gate 3 — comorbidity and composition

| Required evidence | Pass condition | Failure action |
| :--- | :--- | :--- |
| Order-independent composition | Preset order cannot change resolved values or outputs; every integrated state and parameter role has one owner. | Reject composition before integration and repair ownership. |
| Required joint configurations | POTS + ME/CFS and the triple combination either have explicit, tested interaction specifications or are declared unsupported/non-identifiable with reasons. | Do not create a convenient joint multiplier or select one parent’s gain merely to make the case run. |
| Labels versus mechanisms | Single-label multi-mechanism patients, multi-label patients, and shared-abnormality patients without multiple labels remain distinguishable. | Block comorbidity-validity claims until the representation and evidence support them. |

### Gate 4 — identifiability, calibration, and uncertainty

| Required evidence | Pass condition | Failure action |
| :--- | :--- | :--- |
| Active-parameter design | Every promoted mechanism/composition declares its active parameter set, observation operators, structural alternatives, and identifiable combinations. | Reparameterize, reduce scope, or report non-identifiability; do not free additional parameters to improve fit. |
| Prospective calibration/evaluation separation | Held-out protocols/cohorts and explicit measurement-error models support any practical-identifiability or empirical-alignment claim. | Retain deterministic scenario status; no patient-specific or clinical calibration claim. |
| Uncertainty convergence | Released sensitivity/uncertainty claims meet prospective convergence criteria and include relevant structural alternatives. | Keep NOT_CONVERGED status visible and block population or dataset-release interpretation. |

### Gate 5 — dataset readiness

| Required evidence | Pass condition | Failure action |
| :--- | :--- | :--- |
| Patient and cohort layer | Variability has declared statistical or scenario meaning, calibration/evaluation separation, subgroup coverage, and within/between-patient uncertainty. | Release only labeled deterministic scenario traces, not synthetic-population claims. |
| Observation and sensor layer | Each modality has necessary latent mechanisms, observation/error models, sampling/artifact/dropout handling, and independent fidelity evaluation. | Do not generate a modality from unrelated states; keep unsupported modalities explicitly unavailable. |
| Intended-use validation | Temporal structure, subgroup behavior, downstream utility, provenance, and context-of-use limits pass independent review. | Restrict or stop release; passing Gates 1–4 alone never satisfies Gate 5. |

## Expected cost and effort profile

**Expected relative cost: medium for the bounded OCPE 1.5 architectural work, high for the subsequent scientific validation and dataset program.** A reliable calendar or person-week estimate is not supportable without team size, reviewer availability, data access, and the compatibility-proof outcome. Cost should therefore be managed by decision gates rather than invented schedule precision.

| Work area | Relative cost | Main cost drivers | Cost-control decision |
| :--- | :--- | :--- | :--- |
| Compatibility fixtures and vertical slice | Medium | Fixture coverage, numerical tolerances, adapter design, historical artifact reproduction. | Bound the first slice and stop at the fallback review if preservation fails. |
| Mechanism and parameter contracts | Medium-high | State ownership, legacy parameter semantics, structural alternatives, schema versioning, reviewer coordination. | Extract only boundaries required by current mechanisms and intended observations. |
| Disease-preset and validation ownership | Medium | Evidence reconciliation, subgroup declarations, cross-disease regression, preserved limitations. | Reuse existing registries and tests rather than duplicating validation frameworks. |
| Comorbidity interaction science | High and uncertain | Joint-patient evidence, shared-mechanism deduplication, interaction identifiability, treatment and temporal context. | Permit explicit non-identifiability; do not purchase apparent completeness with unsupported equations. |
| Independent identifiability and empirical evaluation | High | Synchronized measurements, error models, structural fits, held-out protocols/cohorts, sensitivity convergence. | Prioritize observations that discriminate active mechanisms and structural alternatives. |
| Patient and sensor generation | Separate later program | Population evidence, new latent mechanisms, modality-specific sensors, longitudinal and intended-use validation. | Exclude from the initial modularization commitment and evaluate independently at Gate 5. |

Option B should cost less in revalidation and scientific regression risk than a wholesale rewrite because it preserves established behavior. It may cost more initially than adding another flat YAML preset, but that apparent saving transfers unresolved coupling into every future disease and agent workflow.

## Scientific and execution risks

| Risk | Consequence | Mitigation and residual uncertainty |
| :--- | :--- | :--- |
| Refactoring preserves outputs but also preserves unsupported assumptions | Compatibility is mistaken for scientific validation. | Carry scientific readiness and evidence labels through every fixture. Residual structural uncertainty remains until independent selection experiments pass. |
| Excessive mechanism decomposition | More interfaces, parameters, and compositions than observations can support. | Use intended observations to set granularity; allow reduced phenomenological modules and explicit non-identifiability. |
| Parameter renaming without semantic separation | Global coupling persists behind new namespaces. | Test composition conflicts, state ownership, and disease change localization, not just schema conformance. |
| Comorbidity rules are invented for executability | Runnable joint patients appear more valid than the evidence permits. | Require interaction ablation and independent evidence; unsupported or non-identifiable outcomes are valid release states for research scenarios. |
| Cross-layer uncertainty compounds | Patient, mechanism, and sensor variability become indistinguishable. | Separate variance ownership and calibration/evaluation splits; report conditional and joint uncertainty. |
| Agent parallelism creates semantic drift | Modules diverge in units, versions, or implicit assumptions. | Use frozen manifests, stable identifiers, change contracts, cross-disease regression, and independent promotion review. |
| Premature dataset pressure | Engineering milestones are treated as evidence of wearable or clinical readiness. | Keep Gate 5 independent and intended-use specific; publish validation traces with explicit limitations instead. |

## Implications for the dataset roadmap

| Stage | Permissible product | Prerequisites and claim boundary |
| :--- | :--- | :--- |
| Current baseline | Deterministic validation traces, result JSON/NPZ, figures, and seven physiological observation types. | Already implemented. Not wearable data, a synthetic cohort, or patient-specific calibration. |
| After Gates 1–2 | Modularized scenario traces with clearer disease/mechanism provenance. | Software and ownership improvement only; no stronger clinical or population claim. |
| After Gates 1–4 for a bounded use | Validated orthostatic or exertional latent-trace scenario libraries within tested mechanisms and protocols. | Independent empirical alignment, identifiability limits, structural uncertainty, and intended-use scope must accompany release. |
| After patient-layer validation | Scenario grids or synthetic cohorts, depending on whether distributions have statistical evidence. | Sensitivity ranges cannot silently become prevalence or patient priors; subgroup and longitudinal behavior require evaluation. |
| After modality-specific Gate 5 | Sensor-specific synthetic observations and waveforms for the approved modality and task. | ECG/HRV require beat processes; PPG requires morphology/perfusion optics; EDA requires sudomotor mechanisms; other modalities require their own latent and sensor evidence. |

The recommended generator remains **hybrid**: mechanistic dynamics govern conservation, interventions, protocol responses, and counterfactual ablations. Statistical or learned components may represent justified population variation, waveform residuals, morphology, or sensor artifacts after independent validation. Generative AI must not invent latent physiology or substitute for the numerical engine.

## Non-goals and prohibited interpretations

- Option B is not authorization to modify repositories or begin remediation before a separate implementation decision.
- It is not a parameter-only patch that hides global ownership behind additional disease presets.
- It is not a wholesale rewrite, a commitment to microservices, or a requirement to split every equation into an independent process.
- It is not a claim that multi-disease modeling is inherently superior or inferior; the decision concerns explicit boundaries and evidence.
- It is not clinical validation, patient-specific diagnosis, a unique mechanism assignment, or evidence of disease prevalence.
- It is not authorization to replace physiological simulation with generative AI or to release wearable datasets after software gates alone.

## Fallback criteria

A fallback review is justified by demonstrated incompatibility, not by aesthetic preference for a new design. The review should remain scoped to the smallest implicated subsystem.

| Trigger | Required demonstration | Fallback decision |
| :--- | :--- | :--- |
| Compatibility cannot be preserved | A bounded vertical slice fails after adapter defects are corrected, and the failure is traced to inseparable core assumptions rather than numerical tolerance or implementation error. | Review a scoped redesign of the affected state/equation boundary; do not automatically rewrite the entire engine. |
| Contracts require circular or duplicate state ownership | Required mechanisms cannot satisfy single-writer and dependency rules while reproducing established dynamics. | Reconsider the mechanism boundary or dynamic orchestrator for that subsystem. |
| Shared solver assumptions are genuinely incompatible | A specific disease mechanism requires dynamics, time scales, or numerical semantics that cannot coexist behind the common orchestrator. | Consider an independent implementation for that exceptional mechanism while retaining shared OCPE infrastructure and protocols. |
| Governance or runtime cost exceeds the benefit | Measured regression, runtime, and review overhead remain disproportionate after bounded simplification. | Reduce mechanism granularity or scope before considering architectural abandonment. |
| Independent evidence falsifies a mechanism | Held-out observations reject the structure across defensible calibrations. | Revise that mechanism; do not treat empirical falsification as proof that all shared architecture is invalid. |

## Confidence and review triggers

Confidence is high in the repository-derived implementation facts, the observed parameter/composition coupling, the need for explicit hierarchy, and the absence of current wearable-generation capabilities. It is moderate in the long-term optimal mechanism granularity because that depends on independent observations, interface compatibility, and the evolution of disease evidence.

The Option B decision should be reviewed if the compatibility proof demonstrates inseparable dynamics, if independent data show that a shared constitutive structure cannot represent its intended population, or if the governance cost remains disproportionate after simplification. New disease labels, additional YAML presets, or a desire for visually realistic waveforms are not sufficient review triggers.

## Final recommendation

> **Proceed to a decision on OPTION B, not directly to implementation.** Authorize only a bounded compatibility-proof planning step first. Continue modularization if Gates 1–4 can be satisfied; keep patient and sensor generation behind Gate 5. Preserve failures and non-identifiability as scientific results. This path protects OCPE’s broader vision of reproducible synthetic physiological datasets and agent-driven discovery without sacrificing the existing engine or overstating current evidence.
