# OCPE Diagnostic Experiment Plan

> **Decision objective:** distinguish a fundamental shared-architecture failure from parameter ownership, protocol excitation, observation design, comorbidity specification, or missing validation capabilities. D01–D07 supply existing diagnostic evidence; D08–D10 are the minimum remaining computational experiments using the current model; D11 requires independent empirical data; D12 is a conditional modularization proof; D13–D15 gate later comorbidity and dataset claims.

**Investigation constraint:** no proposed experiment marked as requiring code, configuration, or dataset changes has been implemented. Executed probes used public APIs and wrote only outside repository trees. Repository baselines are `ocpe-disease-models@b0da89ef8729e8ba168cf6fa740475bbf8c081af` and OCPE core `3f04b6f85566fbd4faa2fd8c0e8bdfe52750235d`.

## Status labels and decision rules

| Status | Meaning | Permissible claim |
| :--- | :--- | :--- |
| EXECUTED-NOW | Run during this investigation against the stated baseline. | Report observed outputs and directly supported implementation conclusions. |
| REPO-RECORDED | Present in repository validation records but not exhaustively rerun here. | Use as recorded evidence with its original scope and limitations. |
| PROPOSED-CURRENT | Can be run with the current public simulation capability plus external analysis. | No outcome exists until executed; expected observations are hypotheses. |
| NEW-EVIDENCE | Requires independent measurements, cohorts, or measurement-error information. | Simulation agreement alone cannot satisfy the experiment. |
| NEW-CAPABILITY | Requires separately authorized implementation, interaction science, patient generation, or sensor models. | Not part of this read-only investigation and not evidence of feasibility. |

### Common experimental controls

1. Freeze repository revisions, preset IDs, protocol IDs, parameter mappings, architecture options, solver settings, and analysis code before each run.
2. Use a healthy reference and single-mechanism ablations where possible; hold patient baseline, protocol, and observation operator fixed unless one is the explicit perturbation.
3. Pre-register primary outputs, numerical tolerances, convergence criteria, failure conditions, and interpretation alternatives before inspecting comparative results.
4. Preserve unsupported combinations, solver failures, non-converged analyses, negative empirical results, and non-discriminating protocols as first-class artifacts.
5. Separate calibration protocols and parameters from evaluation protocols and empirical observations. Sensitivity ranges are not population priors.
6. Report structural alternatives under the same protocol and observation set. Do not infer practical identifiability from a rank test or structural identifiability from a successful fit.
7. Classify every conclusion as software behavior, mathematical property, scenario physiology, empirical alignment, or unresolved scientific hypothesis.

## A. Diagnostics already available

### D01 — parameter ownership and composition conflict audit

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **EXECUTED-NOW.** If required multi-disease configurations fail before integration because independent presets write unequal values to shared gains, the immediate obstruction is implementation/calibration ownership rather than solver incapacity. |
| Configurations | All healthy and disease YAML presets; required POTS + ME/CFS and POTS + ME/CFS + Long COVID combinations; non-conflicting positive controls. |
| Required capabilities and inputs | Static parameter registry, preset override maps, `compose_phenotypes()`, and all pairwise/shared-field ownership comparisons. No numerical integration required. |
| Recorded observations | 69 legacy parameter fields and 32 architecture fields were counted. POTS + ME/CFS and the triple combination were rejected for unequal chronotropic gains; hEDS + ME/CFS also conflicts generically despite a curated joint YAML. POTS + Long-COVID-exertional constructs. |
| Metrics | Shared-field ownership counts, pairwise conflict matrix, composition success/failure, conflicted field IDs, and order independence. |
| Interpretation | The result establishes deterministic conflict detection and global effective-parameter coupling. It does not show that the diseases cannot share physiology or that a joint physiological interaction is known. |

### D02 — software, mathematical, semantic, and traceability baseline

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **EXECUTED-NOW.** If basic configuration, mathematical, disease scenario, semantic, and provenance checks pass, wholesale redesign cannot be justified by an observed basic software failure. |
| Configurations | Configuration/mathematical test selection, disease-phenotype tests, strict evidence traceability, and strict OCPE package validation. |
| Required capabilities and inputs | Repository tests, explicit Python dependency path, evidence registries, OCPE package loader, and preserved repository state. |
| Recorded observations | 85 configuration/mathematical tests and 35 disease-phenotype tests passed. Strict traceability reported zero errors, warnings, or infos; strict OCPE validation reported zero warnings. The full recorded 383-pass/one-skip suite was not rerun. |
| Metrics | Pass/fail counts, execution time, semantic findings, traceability findings, and clean working trees. |
| Interpretation | The implementation has a viable regression and semantic substrate. These passes do not establish independent clinical validity, complete architecture adequacy, or full-suite reproduction. |

### D03 — protocol excitation and disease-label equivalence

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **EXECUTED-NOW.** If two labels differ only in exertional parameters, an orthostatic protocol may produce identical cardiovascular traces; this would demonstrate an observation/protocol limitation rather than a shared-engine failure. |
| Configurations | Healthy reference versus Long-COVID-exertional under the standard 70° head-up tilt. |
| Required capabilities and inputs | Public preset construction, standard protocol, solver, all 55 public output arrays, and exact/difference analysis. |
| Recorded observations | 52 of 55 arrays were exactly equal. Only metabolic capacity, oxygen extraction, and functional capacity differed; final capacities were 1.000000 healthy and 0.502564 Long-COVID-exertional. |
| Metrics | Number of identical arrays, per-output maximum absolute difference, final capacity difference, and protocol-to-mechanism excitation mapping. |
| Interpretation | A diagnosis label does not create an observable phenotype when its differing mechanism is not excited. Repeating tilt cannot validate exertional physiology; an exertion protocol and appropriate observations are required. |

### D04 — non-conflicting cross-disease positive control

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **EXECUTED-NOW.** A non-conflicting combination should execute and expose whether the composer represents a parameter-wise union or a distinct physiological interaction. |
| Configurations | Neuropathic POTS, Long-COVID-exertional, and their composed configuration under standard tilt. |
| Required capabilities and inputs | Current public composer, identical protocol and solver settings, HR/MAP/CFI/capacity outputs, and comparison against both parents. |
| Recorded observations | The combination produced POTS cardiovascular behavior and Long-COVID-exertional functional capacity: HR rise 30.0928 bpm, final MAP 107.3195 mmHg, CFI 0.967211, and capacity 0.502564. |
| Metrics | Equality to each parent by output family, composition provenance, and presence/absence of an explicit interaction term. |
| Interpretation | The shared engine can execute a multi-label configuration. The observed parameter-wise union is a technical positive control, not validated comorbidity, synergy, saturation, treatment effect, or prevalence. |

### D05 — delayed exertional mechanism excitation

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **EXECUTED-NOW.** A longitudinal exertion protocol should excite mechanisms invisible during tilt and test whether delayed dynamics are executable independently of disease cardinality. |
| Configurations | ME/CFS under the seven-day repeated-exertion protocol. |
| Required capabilities and inputs | Public ME/CFS preset, repeated-exertion protocol, PEM and capacity traces, timing analysis. |
| Recorded observations | PEM peaked at 0.175234 at 145,800 s, approximately 39.17 h after the day-1 bout ended; final functional capacity was 0.798079. Runtime was approximately 105.38 s in the isolated probe. |
| Metrics | PEM peak and time, threshold-crossing times, recovery trajectory, final capacity, finite-state checks, and runtime. |
| Interpretation | The model can express delayed phenomenology when the protocol excites it. One deterministic trajectory does not establish universal PEM timing, patient distributions, or causal metabolic mechanisms. |

### D06 — venous constitutive structural comparison

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **REPO-RECORDED.** If mathematically acceptable constitutive laws produce materially different responses under the same protocol, parameter-only calibration cannot resolve structural uncertainty. |
| Configurations | Five venous pressure–volume laws under the repository’s common 70° comparison conditions. |
| Required capabilities and inputs | Recorded structural alternatives, fixed comparison protocol, sustained MAP and cardiac-output reduction outputs. |
| Recorded observations | All five passed mathematical gates. Sustained MAP ranged from 52.84 to 106.30 mmHg and CO reduction from 14.55% to 61.99%; `selected_law` remains null. |
| Metrics | Mathematical gate status, response ranges, law-specific parameter provenance, and independent selection evidence. |
| Interpretation | The unresolved issue is structural scientific selection, not the number of diseases. A modular interface can expose alternatives but cannot choose among them without discriminating observations. |

### D07 — identifiability and global sensitivity records

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **REPO-RECORDED.** Rank deficiency and non-converged sensitivity would show that existing observations and designs cannot support unconstrained parameter or uncertainty claims. |
| Configurations | Recorded five-parameter/three-aggregated-output sloppiness design and Sobol N=16/N=64 analyses. |
| Required capabilities and inputs | Recorded sensitivity matrices, eigenvalues, bootstrap half-widths, prospective convergence criteria, and observation definitions. |
| Recorded observations | Two numerical zero sloppiness eigenvalues were recorded. Sobol remained NOT_CONVERGED; at N=64 the maximum total-order bootstrap half-width was 0.213633 versus the prospective 0.15 limit. |
| Metrics | Local rank/eigenvalues, active parameter directions, N/2 convergence checks, bootstrap half-widths, and structural alternatives included. |
| Interpretation | The specific design is rank deficient and uncertainty is not converged. This is not proof that every parameter is globally non-identifiable; it blocks broad calibrated-population and dataset claims. |

## B. Minimum remaining experiments with current dynamics

### D08 — chronotropic gain decomposition and transient discrimination

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **PROPOSED-CURRENT.** Sustained HR/MAP may constrain total chronotropic response while leaving the cardiac-sympathetic/vagal split unresolved. Transient protocols may or may not discriminate the split. |
| Configurations | Healthy, representative POTS, ME/CFS, Long-COVID-autonomic, and hEDS presets; paired runs with fixed total effective gain and systematically varied sympathetic/vagal allocation. |
| Required capabilities and inputs | Current parameter overrides, rest and graded/transient tilt protocols, identical baselines and solver settings, and an external equivalence/profile analysis. No new equation is required. |
| Expected observations | Pre-register two possibilities: sustained and transient outputs remain equivalent, or transient timing/shape separates allocations. Neither outcome should be assumed from the sustained analysis alone. |
| Metrics | Sustained HR/MAP differences, HR peak/lag/recovery, integrated absolute trajectory differences, gain-allocation profile, and composition conflicts before/after reparameterization. |
| Interpretation of outcomes | Equivalence supports a combined effective parameter and argues against disease-owned split values. Transient discrimination supports a constrained split but still requires explicit ownership. Either outcome favors contract/parameter remediation over engine replacement. |

### D09 — mechanism-by-disease ablation and blast-radius matrix

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **PROPOSED-CURRENT.** Patient-wide structural switches may create unrelated cross-disease effects; alternatively, an unchanged output may mean the active protocol does not excite the switch. |
| Configurations | Healthy, POTS, ME/CFS, Long COVID subgroups, and hEDS crossed with each legal Stage 1.4 structural option and targeted mechanism ablation. |
| Required capabilities and inputs | Current architecture options, fixed-point and protocol APIs, a pre-registered legal-combination list, and all public output traces. |
| Expected observations | Effects may be localized, cross-disease, or absent under a given protocol. Record solver/fixed-point failures rather than excluding them. |
| Metrics | Disease-by-mechanism output delta matrix, conservation/fixed-point status, runtime, affected preset count, and protocol excitation coverage. |
| Interpretation of outcomes | Unrelated changes quantify implementation blast radius and define required regression ownership. Localized changes support incremental modularization. Zero changes trigger D03-style excitation review, not a claim of independence. |

### D10 — multi-protocol structural identifiability and observation design

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **PROPOSED-CURRENT for in-silico analysis.** Additional transient, regional, exertional, and recovery outputs may resolve some compensation directions, while others remain structurally unidentifiable regardless of architecture. |
| Configurations | Healthy and each disease-relevant active mechanism set under rest, graded tilt, standing/recovery, cerebral isolation, and exertion; repeat across available venous structural alternatives. |
| Required capabilities and inputs | Current simulations, declared active parameter subsets, multi-protocol observation operators, numerical structural/profile analysis, and pre-registered parameter transformations. |
| Expected observations | Some parameter combinations may become estimable with targeted protocols; compliance/elastance/geometry/blood-volume/compensation directions may remain confounded. Results may differ by constitutive law. |
| Metrics | Rank and identifiable combinations per design, profile behavior, parameter compensation maps, protocol information gain, and law-by-law estimability. |
| Interpretation of outcomes | Resolution by better protocols indicates an observation-design deficiency. Persistence across all feasible outputs indicates a structural limit requiring reparameterization or additional measured quantities, not necessarily a different disease architecture. |

## C. Independent evidence and conditional capability experiments

### D11 — prospective practical identifiability and held-out empirical evaluation

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **NEW-EVIDENCE; current dynamics may be reused.** A model can be structurally identifiable yet practically unidentifiable under realistic noise. Independent data and error models are required to distinguish these cases. |
| Configurations | Healthy and disease/subgroup candidates with at least two structural alternatives where relevant; calibration on one protocol/cohort and evaluation on held-out protocols/cohorts. |
| Required capabilities and inputs | Independent synchronized HR, pressure, regional/flow, cerebral, respiratory, exertional, and recovery measurements as appropriate; protocol timing; patient context; measurement-error models; current simulator plus external fitting. |
| Expected observations | One structure may generalize, several may be equifinal, or all may fail held-out observations. Practical identifiability may improve or collapse as realistic noise is introduced. |
| Metrics | Held-out error/likelihood, predictive intervals and coverage, profile confidence limits, parameter compensation, residual structure, subgroup errors, and structural selection stability. |
| Interpretation of outcomes | Universal failure supports revisiting physiological structure. Equivalent fits require more discriminating observations rather than arbitrary selection. Good held-out performance supports only the tested intended use, not universal disease validity. |

### D12 — compatibility-preserving modularization proof

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **NEW-CAPABILITY; requires separate implementation authorization.** If existing equations and nominal values can execute behind mechanism/disease interfaces without changing recorded behavior, wholesale engine redesign is unnecessary. |
| Configurations | A bounded vertical slice: healthy plus one POTS preset and one exertional mechanism, followed by the complete compatibility fixture matrix only if the slice succeeds. |
| Required capabilities and inputs | Proposed interfaces, legacy adapter, frozen configuration/protocol hashes, existing NPZ/JSON fixtures, solver tolerances, conservation checks, and cross-disease regression runner. |
| Expected observations | The extraction either preserves behavior within pre-registered numerical tolerances or exposes an inseparable state/parameter dependency requiring redesign review. |
| Metrics | Per-output numerical differences, configuration and artifact hashes, test pass/fail counts, conservation residuals, runtime/memory changes, and number of compatibility exceptions. |
| Interpretation of outcomes | Preserved behavior supports continuing Option B. Failure caused only by adapter defects remains an implementation problem. Failure after bounded correction because core assumptions cannot satisfy the contracts is the specific fallback trigger for a scoped redesign review. |

### D13 — explicit comorbidity interaction identification

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **NEW-EVIDENCE and NEW-CAPABILITY.** Joint patients may differ from the union of single-condition mechanisms, but independent evidence may be insufficient to identify a unique interaction. |
| Configurations | POTS-only, ME/CFS-only, Long-COVID-subgroup-only, POTS + ME/CFS, POTS + Long COVID, ME/CFS + Long COVID where supported, and the triple combination; include shared-abnormality patients without multiple labels. |
| Required capabilities and inputs | Independent joint-patient observations, label/mechanism separation, temporal and treatment context, candidate interaction specifications, ablations, and explicit non-identifiability reporting. |
| Expected observations | Data may support no additional term, a bounded interaction, or several equivalent interactions. Conflict-free execution alone cannot decide among these outcomes. |
| Metrics | Incremental held-out fit over mechanism union, interaction profile/interval, ablation effect, cross-label subgroup behavior, and unsupported-combination reports. |
| Interpretation of outcomes | No improvement supports retaining the simpler union with uncertainty. A validated term justifies an interaction module. Equifinal terms must remain non-selected; none of these outcomes implies that independent disease solvers are preferable. |

### D14 — hierarchical patient and cohort variability validation

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **NEW-CAPABILITY and NEW-EVIDENCE.** Patient-level and within-patient variability must be modeled and validated separately rather than inferred from deterministic disease presets or sensitivity bounds. |
| Configurations | Healthy and disease/subgroup cohorts with severity gradients, comorbidity strata, repeated protocols, and held-out patients/time windows. |
| Required capabilities and inputs | Patient/cohort schema, distributions with statistical meaning, hierarchical sampling, longitudinal observations, calibration/evaluation splits, and provenance for every sampled layer. |
| Expected observations | Some variance components may be estimable while others collapse into the same observed variation. A deterministic scenario grid remains useful but cannot establish prevalence. |
| Metrics | Held-out marginal and conditional distribution alignment, within/between-patient variance decomposition, subgroup coverage, temporal autocorrelation, interval calibration, and sensitivity to priors. |
| Interpretation of outcomes | Good alignment supports only declared synthetic-cohort uses. Poor identifiability requires scenario labels rather than population claims; it does not invalidate the shared mechanistic core. |

### D15 — sensor observation and synthetic dataset validation

| Field | Specification |
| :--- | :--- |
| Status and hypothesis | **NEW-CAPABILITY and NEW-EVIDENCE.** Physiological trace plausibility does not establish wearable fidelity; observation, sampling, artifact, and downstream utility must be tested independently. |
| Configurations | Orthostatic and exertional scenarios first; then modality-specific ECG, PPG, HRV, EDA, respiration, accelerometry, temperature, and sleep/circadian configurations only when their latent mechanisms exist. |
| Required capabilities and inputs | Validated latent states, observation operators, synchronized real/synthetic sensor recordings, sampling and placement models, noise/artifact/dropout models, and intended-use tasks. |
| Expected observations | A modality may reproduce summary features while failing waveform, transient, subgroup, artifact, or downstream tests. Unsupported modalities should remain ungenerated rather than inferred from unrelated states. |
| Metrics | Waveform/feature distributions, event timing, spectra and autocorrelation, noise/artifact realism, subgroup errors, downstream utility, privacy/provenance checks, and real-versus-synthetic uncertainty. |
| Interpretation of outcomes | Physiology failure returns to mechanism validation; sensor-only failure remains an observation-model problem. Passing one modality or task does not authorize general wearable or clinical claims. |

## Decision logic

| Observed outcome | Most supported diagnosis | Decision consequence |
| :--- | :--- | :--- |
| Basic tests pass and single-disease scenarios run, but joint presets conflict on shared gains. | Parameter ownership and composition deficiency, not numerical-engine failure. | Modularize ownership and interactions; preserve the solver. |
| Labels differ but outputs coincide only under protocols that do not excite the differing mechanism. | Protocol/observation design limitation. | Add discriminating protocols and observations before judging disease fidelity. |
| One structural form fits independent held-out observations within its intended use. | Current shared dynamics can be adequate for that scope. | Retain and version the structure; do not generalize beyond tested populations. |
| All credible structures fail independent observations despite bounded calibration. | Physiological structural deficiency. | Revise the implicated mechanism, not every disease or the whole engine automatically. |
| Several mechanisms remain equifinal across feasible observations. | Identifiability limit. | Reparameterize, report uncertainty, or acquire new observation types; do not select by diagnosis label. |
| Behavior is preserved behind new mechanism and disease interfaces. | Current architecture is refactorable; no wholesale redesign evidence. | Continue Option B through staged gates. |
| Behavior cannot be preserved after a bounded, technically correct compatibility proof. | Potential fundamental interface incompatibility. | Review a scoped redesign with evidence; do not silently rewrite equations. |
| Physiology passes but wearable observations fail. | Sensor/observation-model deficiency. | Remediate the observation layer; do not alter validated physiology merely to fit sensor artifacts. |

## Minimum execution order and stop rules

1. Treat D01–D07 as the frozen baseline and link every future result to those artifacts.
2. Run D08–D10 before proposing new disease parameters; these tests determine whether ownership, protocol, or structural observation design is the limiting factor.
3. Obtain independent data for D11 before making practical-identifiability, structural-selection, or clinical-alignment claims.
4. Execute D12 only after explicit authorization for a bounded implementation proof. Stop at the predefined compatibility-failure review rather than expanding into an unbounded rewrite.
5. Do not promote D13 joint rules without joint-patient evidence; an explicit non-identifiable result is acceptable and preferable to an invented interaction.
6. Do not begin D14 or D15 dataset release work until the relevant physiological, population, observation, and intended-use validation plans are independently approved.

> **Minimum basis for the OCPE 1.5 architecture decision:** D01–D10 plus the bounded D12 compatibility proof. D11 and D13 determine scientific validity and comorbidity claims; D14–D15 determine dataset readiness. None of these experiments has been represented here as completed unless explicitly labeled EXECUTED-NOW or REPO-RECORDED.
