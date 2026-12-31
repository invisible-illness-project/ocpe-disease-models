# OCPE Multi-Disease Architecture Investigation Report

> **Decision: OPTION B — architecture-preserving modularization.** The shared physiological engine is scientifically and computationally worth retaining. The present global parameter object, monolithic equation class, diagnosis-led configuration model, absent comorbidity interaction contract, and missing patient/sensor layers are the limiting factors. Evidence does not justify a wholesale numerical-engine redesign, and it does not justify proceeding directly to wearable dataset generation.

**Investigation baseline:** `invisible-illness-project/ocpe-disease-models@b0da89ef8729e8ba168cf6fa740475bbf8c081af` (current `main`, including Stage 1.4); pinned OCPE core `3f04b6f85566fbd4faa2fd8c0e8bdfe52750235d`. Investigation completed read-only on 2026-12-30/31 UTC. No source, parameter, configuration, dataset, issue, branch, or pull-request state was changed.

## Executive summary

**Fundamental answer.** OCPE can support independently testable disease-specific physiological configurations within a shared computational framework. The current Stage 1.4 implementation demonstrates that healthy, POTS, ME/CFS, Long COVID, and hEDS-associated configurations can be instantiated and run without duplicating the engine. It also demonstrates that this capability is not the same as independent scientific validation. The multi-disease objective does not inherently compromise fidelity, identifiability, or interpretability; the present abstraction and missing validation/observation layers do create avoidable problems.

**Primary conclusion.** Hypothesis E is best supported: multiple problems coexist. Shared cardiovascular/autonomic equations are appropriate, and the traceability and regression infrastructure is unusually strong for the current maturity. Independently, the code-level parameter ownership is too global, disease labels are asked to carry too much causal meaning, comorbidity is represented as curated parameter reconciliation rather than explicit interactions, and the model has no stochastic patient hierarchy or wearable-signal generator.

- **Retain:** conservative five-volume hemodynamics, differentiated autonomic effectors, explicit protocols, opt-in structural alternatives, semantic OCPE boundary, provenance chain, deterministic configuration hashes, and preserved regression evidence.
- **Modularize:** mechanism interfaces, parameter ownership, disease presets, comorbidity interactions, independent validation suites, and agent-safe change boundaries.
- **Add hierarchically:** patient context → baseline physiology → mechanisms → interactions → dynamic response → sensor observations. Patient variability and sensor noise are not present in Stage 1.4.
- **Do not claim:** clinical validity, patient-specific calibration, unique disease mechanisms, synthetic-patient distributions, or wearable-data readiness.

**Decision confidence:** moderate-high (approximately 80%). Confidence is high about the implementation facts and the need for hierarchy, and moderate about the long-term amount of mechanism decomposition that will remain useful as evidence changes. A bounded modularization proof of concept is the first stage of Option B, not a separate decision to redesign.

## Scope, evidence classes, and investigation method

### Repository ecosystem inspected

| Repository | Revision | Relevant established boundary |
| :--- | :--- | :--- |
| ocpe-disease-models | b0da89e; research branch ef5b627 has no tree difference from main | Numerical ODEs, phenotypes, protocols, demonstrations, evidence registries, and validation. Stage 1.4 merged into main on 2026-12-30. |
| open-computational-physiology-engine | 3f04b6f | Semantic specification, package loading, units, identifiers, evidence/reference integrity, observation exchange, and conformance. It is not a numerical solver. |
| mosaic | d6dd300 | Only an empty README at the inspected revision; no implemented dataset-generation capability was available to assess. |
| lamina | 4848190 | ECG/PPG/EDA/respiration/HRV and multimodal signal processing. It consumes signals; it is not a disease-conditioned waveform generator. |
| iip-agents | ddc2dfa | Research and experimental-agent role definitions requiring manifests, frozen inputs, preserved failures, and reproducible reports. |

### Evidence taxonomy used in this report

| Label | Meaning |
| :--- | :--- |
| REPO-EXEC | Directly inspected or executed during this investigation. |
| REPO-REC | Recorded in repository artifacts but not rerun exhaustively here. |
| PHYS-EST | Established physiological relationship or consensus-level clinical definition, within its population and measurement limits. |
| PHYS-LIM | Evidence-supported but heterogeneous, associational, surrogate-based, or incompletely understood. |
| MODEL | Modeling assumption, reduced-order approximation, or calibrated scenario choice. |
| ENG | Engineering decision or implementation recommendation; not physiological evidence. |
| SPEC | Speculative hypothesis requiring experimental validation. |

### What was executed now versus read from records

- **REPO-EXEC — static:** complete source/document inventory, 69 `ModelParameters` fields, 32 Stage 1.4 architecture fields, phenotype override ownership, all pairwise composition conflicts, and required thought-exercise configurations.
- **REPO-EXEC — numerical:** standard 70° head-up tilt for healthy, neuropathic POTS, ME/CFS, Long-COVID-autonomic, Long-COVID-exertional, hEDS-vascular, and the non-conflicting POTS + Long-COVID-exertional positive control; seven-day repeated exertion for ME/CFS.
- **REPO-EXEC — verification:** 85 configuration/mathematical tests and 35 disease-phenotype tests passed; strict traceability audit passed with zero findings; strict OCPE package loading and validation passed with zero warnings. Repository working trees remained clean.
- **REPO-REC:** the complete Stage 1.4 record of 383 passed and one skipped, seven-layer PASS, 64 preserved demonstration artifact hashes, structural comparisons, sensitivity outputs, and historical Stage 1–1.4 records. This investigation did not repeat the entire suite or claim a new full-suite run.
- **Conceptual only:** architecture scores, proposed module contracts, future sensor models, and experiments marked “proposed.” No unrun simulation outcome is presented as a result.

## Stage 1.4 implementation baseline

### Implemented numerical physiology

| Subsystem | Implemented capability | Scientific boundary |
| :--- | :--- | :--- |
| State model | Twelve default states: five stressed volumes; cardiac sympathetic, vascular sympathetic, and vagal states; exertional load; delayed stress; PEM severity; cerebral-flow index. Four optional states produce sixteen when all dynamic Stage 1.4 options are enabled. | Reduced-order, deterministic, beat-averaged states; not a patient digital twin. |
| Hemodynamics | Arterial, central venous, splanchnic venous, lower-limb venous, and residual other-systemic venous compartments. Regional resistance-driven flows and preload/contractility stroke volume. Five derivatives telescope analytically. | Five conserved stressed volumes are not total blood volume; no pulsatile heart, unstressed reservoir, capillary filtration, or venous valves. |
| Venous constitutive choices | Default one-sided quadratic plus opt-in linear, piecewise, exponential, and bounded-domain arctan alternatives. | All are structural hypotheses. None is selected scientifically; default quadratic is retained for compatibility. |
| Baroreflex | Separate aortic and carotid pressure signals with independent setpoints/scales and weights constrained to sum to one; sigmoidal target; distinct cardiac-sympathetic, vascular-sympathetic, and vagal lags. | Effective feedback, not measured afferent/efferent neural activity. No pure neural delays, MSNA state, or 0.1 Hz oscillator. |
| Optional autonomic pathways | CVP-driven cardiopulmonary state and normalized non-baroreflex catecholamine state. | M2 candidates; not automatically enabled by POTS or Long COVID presets. |
| Cerebral and respiratory | Bounded perfusion-pressure autoregulation proxy, asymmetric decline/recovery, declared ETCO₂ pathway; optional dynamic cerebral outflow and two-state CO₂/ventilation candidate. | CFI is normalized, not volumetric CBF or Doppler velocity. CO₂ is a proxy, not validated PaCO₂. |
| Exertion and PEM | Normalized exertion, delayed stress, thresholded PEM, asymmetric recovery; optional oxygen delivery/demand gating. | Phenomenological timing/capacity model, not a mitochondrial, inflammatory, immune, or symptom-scale mechanism. |
| Protocols | Nineteen registered protocols covering rest, graded tilt, active/inactive standing, recovery, muscle activity, cerebral CO₂ isolation, and single/repeated exertion. | Inputs are normalized scenario declarations, not measured watts, gait, or patient ventilation. |

### Parameters and disease representations

The executable contains 69 legacy parameter fields and 32 architecture option fields. These are not all simultaneously free or physiologically independent, but the counts demonstrate the size of the global configuration surface. Ten YAML records are present: healthy; four POTS; one ME/CFS; two Long COVID; one hEDS vascular; and one hEDS + ME/CFS comorbid configuration. Disease directories under `models/` are thin constructors that call the same `compose_phenotypes()` function, not independent dynamical modules.

POTS perturbations include blood-volume factor, baroreflex setpoints/scales, regional vascular gains, chronotropic gains, and fixed-point-preserving resistances. ME/CFS adds normalized cerebral impairment, capacity/extraction, PEM timing/gain, and chronotropic settings. Long COVID supplies autonomic and exertional subgroup configurations. hEDS uses an exploratory lower-limb compliance of 70 mL/mmHg versus 60 healthy, together with calibrated resistance/chronotropic gains.

### Implemented versus proposed

| Capability | Status at this baseline |
| :--- | :--- |
| Single-engine, single-patient deterministic simulation | Implemented and executed here. |
| Disease-specific YAML presets and independent pytest selections | Implemented; scientific independence remains limited by shared parameters and calibration. |
| Generic non-conflicting phenotype composition | Implemented; equal shared values merge, unequal shared values fail explicitly. |
| Explicit comorbidity interaction equations | Not implemented. One curated hEDS + ME/CFS YAML makes a joint parameter choice. |
| Patient demographics, severity distributions, stochastic biology, and cohort probabilities | Not implemented. Seeds are metadata; deterministic grids are not patients. |
| Small validation traces | Implemented: NPZ, result JSON, figures, and seven final-time OCPE observation types. |
| ECG, PPG, HRV, EDA, respiratory waveform, accelerometry, temperature, sleep/circadian synthesis | Not implemented. |
| RAAS, detailed respiratory mechanics, immune/microvascular mechanisms, connective-tissue causal model, GI/pain coupling | Documented as proposed or hypothesis-only; not executable. |
| Seven-layer validation and scientific traceability | Implemented. Execution PASS coexists with scientific readiness PARTIAL. |

## Primary architectural concerns

### Number of diseases versus implementation of interactions

The number of diagnoses is not the main computational problem. A single reduced-order engine can evaluate many parameter presets at modest cost. The difficulties arise when independently curated presets write the same effective parameters, when one shared equation must carry several interpretations, and when a joint patient is represented by the same object as a single-diagnosis patient without an explicit interaction model.

The strongest implementation coupling is the pair `heart_rate_cardiac_sympathetic_gain` and `heart_rate_vagal_gain`: POTS variants use 40/70/60/50, ME/CFS 25, Long-COVID-autonomic 50, and hEDS 30. These values function as disease-calibrated effective gains rather than independently owned physiological parameters. Regional resistance gains are likewise shared by POTS and hEDS. Consequently, combining diagnoses is not a composition of independent evidence; it is a conflict over which calibration owns a shared degree of freedom.

There is also beneficial sharing. A single conservation law prevents disease-specific blood-volume violations; common anatomy avoids unsupported disease-specific heights; common protocol semantics enable controlled comparisons; and one observation/validation contract reduces silent output multipliers. The appropriate response is selective decoupling, not duplication of every physiological equation.

### Disease-specific independence assessment

| Configuration | Mechanisms and independent execution | Characteristic response and calibration | Can it be extracted without engine duplication? |
| :--- | :--- | :--- | :--- |
| Healthy reference | Default shared substrate; runs independently. | Stable fixed point and orthostatic response; several bands overlap calibration. | Yes as the shared baseline, but not as a validated virtual human. |
| POTS | Four explicit presets; phenotype tests and volume/fixed-point checks run independently. | Sustained HR-rise scenarios pass; gains are calibrated and neuropathic margin is narrow. Symptoms, medication, age, and diagnostic exclusions are incomplete. | Technically yes with versioned core and companion fixed-point parameters; scientifically not yet standalone. |
| ME/CFS | PEM, capacity, extraction, and cerebral configurations execute independently. | Delayed PEM and capacity/cerebral scenario checks pass; onset and severe-population limitations remain. | Yes as a configuration plus shared recovery/cerebral modules; not as a molecular model. |
| Long COVID | Autonomic and exertional subgroups are separate and testable. | Autonomic subgroup is POTS-like; exertional subgroup has reduced capacity but nearly identical orthostatic cardiovascular outputs to healthy. | Yes for these two subgroup scenarios; not for Long COVID as a complete disease. |
| hEDS-associated features | Exploratory venous-compliance scenario executes independently. | Directional pooling/HR scenario is tested; compliance is not measured and historical diagnostic categories conflict. | Yes as an M2 hypothesis module, not as a validated hEDS model. |
| hEDS + ME/CFS | One explicit joint preset runs; generic parent composition fails on chronotropic gains. | Technical composition only; no epidemiological joint distribution or interaction identification. | Yes as a curated preset, but it is not a general comorbidity mechanism. |

### Comorbidity is not equivalent to shared abnormalities

Three situations must remain distinct. A single-diagnosis patient may express several mechanisms. A multi-diagnosis patient may have interacting mechanisms and treatments. A patient without multiple diagnoses may still show the same autonomic, venous-return, cerebral, exertional, respiratory, or recovery abnormality. Diagnosis labels are therefore useful evidence selectors and reporting metadata, but inadequate as the primitive causal unit.

The current composer treats the first and third situations adequately as parameter presets. It handles the second only by rejecting conflicting values or requiring a new joint YAML. That is safer than silent order-dependent merging, but it does not represent interaction, saturation, treatment, temporal sequence, or one mechanism changing another mechanism’s effective gain. Explicit interaction contracts are required when evidence supports them; where evidence is absent, the system should report non-identifiability rather than invent a joint rule.

### Disease-centric versus mechanism-centric abstraction

The current effective path is: disease/phenotype YAML → global parameter overrides → shared ODE → derived outputs. A more defensible path is: patient context and baseline → independently specified mechanisms → explicit interactions → dynamic phenotype → observations, with disease labels retained as evidence-informed presets. Mechanism-centric composition is preferable for overlapping systemic disorders because the same abnormality can occur across diagnoses and the same diagnosis can contain distinct physiological subgroups.

This does not imply that every molecular or physiological mechanism should be modeled. Mechanisms should be added only at the resolution required by the intended observation and constrained by evidence. Reduced phenomenological modules remain valid when labeled honestly. Physiome modularity literature likewise emphasizes reusable functional modules, explicit interfaces, and separation of parameters from mathematical modules; this is an engineering enabler, not evidence that a more complex model is more accurate.

## Identifiability, calibration, and uncertainty

### Structural identifiability

Several parameter combinations are not uniquely determined by the declared observations. Aortic/carotid weights enter a weighted error; compliance, elastance, blood volume, hydrostatic height, and vascular/cardiac compensation can offset one another. At fixed total chronotropic gain, the cardiac-sympathetic/vagal split leaves sustained HR and MAP unchanged in the recorded analysis. The five alternative venous laws show that parameter-only uncertainty conditional on one equation form understates structural uncertainty.

REPO-REC: five sampled parameters mapped to three aggregated outputs produce two numerical zero sloppiness eigenvalues. This establishes local rank deficiency of that design, not global non-identifiability of every parameter and not practical identifiability of the other three directions. Structural identifiability analysis must include equation alternatives and observation operators, not merely additional free parameters.

### Practical identifiability and equifinality

Wearable observations are fewer and noisier than the latent state space. Different mechanism combinations can therefore produce indistinguishable HR, PPG, HRV, or activity-derived features. Adding diagnoses increases the number of label-conditioned calibrations competing for the same outputs; it does not automatically add information. Conversely, modular mechanisms can improve identifiability by allowing targeted protocols and independent constraints, but only if each module has a limited active parameter set and observations that discriminate it.

Physiological profile fitting was deliberately not run in Stage 1.4 because the outputs overlap calibration and lack an independent measurement-error model. This is the correct scientific restraint. Future profile-likelihood or Bayesian analyses require prospective calibration/evaluation separation, transient and regional observations, explicit error models, and structural alternatives fitted under the same protocol.

### Global sensitivity and uncertainty

REPO-REC: Sobol analyses remain NOT_CONVERGED at N=16 and N=64. N=64 passes the N/2 difference criterion but its maximum total-order bootstrap half-width is 0.213633 versus the prospective 0.15 limit. Morris/PRCC/LHS results are conditional scenario analyses, not population effects or biological probability distributions. Structural alternatives and disease interactions must be included before uncertainty claims support dataset release.

### Observed disease-label equivalence

REPO-EXEC: under the standard 70° tilt, Long-COVID-exertional and healthy have exactly identical values in 52 of 55 public output arrays. The only nonzero differences are metabolic capacity (0.20), oxygen extraction (0.29), and functional capacity (approximately 0.4974). HR, MAP, CFI, volumes, flows, and autonomic traces are exactly equal. This is an acknowledged scope boundary, not a newly discovered defect. It demonstrates why adding a diagnosis label cannot create a distinct wearable phenotype when the observation protocol does not excite the differing mechanism.

## Controlled thought exercise and executed observations

### Seven required configurations under the current public API

| Configuration | Current representation | Execution status and interpretation |
| :--- | :--- | :--- |
| 1. Healthy baseline | `healthy-reference` | Constructed and simulated. |
| 2. POTS-like | `pots-neuropathic` used as the representative; three other POTS presets exist | Constructed and simulated. |
| 3. ME/CFS-like | `mecfs-pem` | Constructed and simulated under tilt and repeated exertion. |
| 4. Long COVID-like | `long-covid-autonomic`; exertional alternative also run | Constructed and simulated. No single uniform Long COVID model is claimed. |
| 5. hEDS-associated features | `eds-heds-vascular` | Constructed and simulated as an M2 exploratory scenario. |
| 6. POTS + ME/CFS | Ad hoc composition of existing presets | Rejected before simulation: unequal chronotropic gains. No explicit POTS + ME/CFS joint preset or interaction model exists. |
| 7. POTS + ME/CFS + Long COVID | Ad hoc composition of existing presets | Rejected before simulation for the same conflict. Current 1.4 cannot execute this configuration without new joint scientific choices. |

### Executed standard-protocol results

| Configuration | Sustained HR rise (bpm) | Final MAP (mmHg) | Final CFI | Final functional capacity |
| :--- | :--- | :--- | :--- | :--- |
| Healthy | 13.2981 | 102.2535 | 0.950389 | 1.000000 |
| Neuropathic POTS | 30.0928 | 107.3195 | 0.967211 | 1.000000 |
| ME/CFS | 21.7263 | 105.9158 | 0.754620 | 0.806410 |
| Long-COVID-autonomic | 32.3684 | 108.1496 | 0.896920 | 0.850000 |
| Long-COVID-exertional | 13.2981 | 102.2535 | 0.950389 | 0.502564 |
| hEDS-vascular | 23.1176 | 107.1455 | 0.966658 | 1.000000 |
| POTS + Long-COVID-exertional positive control | 30.0928 | 107.3195 | 0.967211 | 0.502564 |

These are deterministic scenario observations, not clinical performance or classification results. The positive control shows that non-conflicting cross-disease composition can run and produces the expected parameter-wise union: POTS cardiovascular behavior plus exertional metabolic capacity. It does not establish physiological interaction or comorbidity validity.

The seven-day ME/CFS run produced PEM peak 0.175234 at 145,800 s, approximately 39.17 h after the day-1 bout ended; final normalized functional capacity was 0.798079. This is consistent with the repository’s recorded temporal scenario, including the separate earlier-threshold-crossing limitation. No claim of universal PEM timing is made.

## Implications for synthetic wearable datasets

### Current modality readiness

| Modality | Available latent basis | Missing before credible wearable generation |
| :--- | :--- | :--- |
| ECG | Beat-averaged HR and contractility proxies | Beat events, rhythm, morphology, sampling, noise, lead/electrode model. Current HR cannot reconstruct ECG. |
| PPG | HR, SV, pressures, regional flows | Pulse-wave morphology, transit time, peripheral perfusion, optical/contact model, motion artifact. |
| HRV | No stochastic beat process | Beat-to-beat variability, respiratory sinus arrhythmia, ectopy/missing-beat handling, uncertainty. |
| EDA | No sudomotor state | Dedicated sympathetic/sudomotor mechanism and tonic/phasic observation model. Cardiac/vascular sympathetic averages are not EDA. |
| Respiratory signals | Optional reduced CO₂ and ventilation states | Airflow waveform, respiratory mechanics, dead space, gas exchange, sensor dynamics. |
| Accelerometry | Declared activity and muscle inputs | Body kinematics, placement, orientation, sampling, motion artifacts. |
| Skin temperature | None | Thermoregulatory and ambient/sensor-contact states. |
| Sleep/circadian | None | Sleep pressure, circadian phase, sleep-stage transitions, day-night protocols and evidence. |
| Orthostatic responses | Strongest current basis: HR, MAP, SV, CO, CFI, volumes | Independent transient/regional validation and observation error models. |
| Exercise/post-exertional responses | Normalized exertion, capacity, extraction, PEM | Measured workload/VO₂/symptom mappings, heterogeneous onset/severity and recovery evidence. |

### Required hierarchical generative process

```
Patient characteristics and context
  → physiological baseline and severity
  → active mechanism configuration
  → explicit mechanism/comorbidity interactions
  → protocol-dependent dynamic physiology
  → latent observation operators
  → sensor-specific waveforms, noise, artifact, dropout, and sampling
  → provenance, calibration/evaluation split, and intended-use validation
```

A hierarchical process supports within-disease heterogeneity, between-patient variability, severity gradients, temporal variation, triggers, recovery, comorbidity, and sensor-specific artifacts without treating each as another diagnosis multiplier. Parameter samples must have declared evidentiary or statistical meaning; uniform sensitivity bounds must not silently become population priors.

### Simulation, generative AI, or hybrid

**Recommendation: hybrid, with the mechanistic engine retained.** Use ODE mechanisms for conserved physiology, causal ablations, protocol response, and provenance. Use statistical or learned components only where justified for population variation, waveform residuals, morphology, and sensor noise. Generative AI may assist observation synthesis after independent validation, but must not invent latent physiology or replace the engine. Recent synthetic-data literature supports matching the generation method to context of use and validating fidelity, utility, subgroup behavior, and provenance rather than assuming realism from visual similarity.

## Scientific evidence gaps and architectural implications

| Domain | Evidence posture | Architectural implication |
| :--- | :--- | :--- |
| Cardiovascular/autonomic regulation | PHYS-EST for conservation and broad orthostatic control; MODEL for lumped parameters and feedback weights | Share conservative infrastructure; version alternative constitutive and feedback modules independently. |
| POTS | PHYS-EST for diagnostic criterion; PHYS-LIM for overlapping neuropathic/hypovolemic/hyperadrenergic mechanisms | Retain multiple mechanism presets; do not infer patient subtype from threshold agreement. |
| ME/CFS | PHYS-EST for PEM as delayed/prolonged; PHYS-LIM for CPET, preload, extraction, and CBF magnitudes | Separate temporal phenomenology from candidate causal mechanisms; retain severity and protocol heterogeneity. |
| Long COVID | PHYS-EST for heterogeneity; PHYS-LIM for autonomic, extraction, PEM, respiratory, endothelial, and immune mechanisms | No uniform disease parameter set. Add subgroup modules only with discriminating observations. |
| hEDS | PHYS-LIM for associations; venous-compliance value is MODEL and arterial evidence cannot identify it | Keep hEDS vascular compliance exploratory and independent of other EDS subtypes. |
| Shared abnormalities and comorbidity | Associations do not identify joint causal parameters. A 2026 Long COVID/ME/CFS study supports shared autonomic phenotypes, not universal mechanisms. | Model mechanisms and patient labels separately; interactions require their own evidence and tests. |
| Inflammatory/immune and microvascular pathways | PHYS-LIM or SPEC; biomarkers do not supply dynamic whole-body parameters | Do not add numerical disease multipliers. Preserve as unimplemented hypotheses until constrained. |
| Sleep/circadian | Insufficient registry evidence for a shared oscillator | Do not infer sleep patterns from fatigue or PEM states. |

## Agentic research and development

### Current strengths

The evidence chain `reference → claim → mechanism → equation → parameter → implementation → validation → simulation` is executable and audited. Stable IDs, configuration hashes, pinned OCPE semantics, preserved failures, deterministic outputs, and agent role definitions provide a strong foundation for reproducible research. Agents can already work independently on literature reviews and non-overlapping YAML presets.

### Current barriers

Equation changes converge on one approximately 1,265-line shared model file and one global parameter class. Stage 1.4 switches apply to the whole patient rather than being owned by disease modules. There is no standard mechanism interface declaring states, inputs, outputs, units, invariants, evidence, calibration status, and tests. Parallel agents changing autonomic, vascular, metabolic, or respiratory behavior can therefore alter unrelated disease behavior or create merge/review bottlenecks.

### Required contracts for agent-safe research

- **Mechanism contract:** stable OCPE CURIE; physiological meaning; states and rates; inputs/outputs and units; parameter ownership; initial conditions; domain bounds; invariants; evidence and limitations.
- **Validation contract:** isolated unit tests, fixed-point/conservation checks where applicable, protocol-direction tests, independent empirical anchors, sensitivity/identifiability requirements, and preserved negative results.
- **Composition contract:** legal module combinations, shared-state ownership, interaction terms, conflict behavior, and explicit non-identifiability reporting.
- **Change contract:** regression impact matrix across all disease presets; semantic-versioned module and parameter schemas; exact commit and artifact hashes.
- **Agent experiment contract:** frozen manifest, baseline, perturbation, seed policy, metrics, expected outcomes, failure retention, and reproducible report. These align with the existing IIP agent role definitions.

## Architecture problem versus implementation deficiency

| Hypothesis | Assessment | Confidence |
| :--- | :--- | :--- |
| A — architecture is fundamentally appropriate | Partly supported: shared physiology and semantic infrastructure are appropriate. Not supported as a claim that the current global configuration and missing layers are sufficient. | Medium for the shared core; low for the complete current architecture |
| B — architecture is overly coupled | Supported at code, parameter-ownership, and comorbidity levels. Not supported as proof that multi-disease modeling inherently fails scientifically. | High for implementation coupling; low for inherent multi-disease failure |
| C — abstraction boundary is incorrect | Supported for using diagnoses as primary causal units. Disease labels remain valuable as evidence-informed presets and reporting metadata. | Medium-high |
| D — architecture is appropriate but requires hierarchy | Strongly supported. Shared engine, mechanism composition, patient variation, comorbidity, and observation generation need separate layers. | High |
| E — multiple problems coexist | Best overall explanation. Structural uncertainty and missing data coexist with modularization and validation deficiencies. | High |

## Comparative architecture conclusion

The companion comparison matrix evaluates all five alternatives on eleven equally weighted dimensions using a 1–5 rubric. Scores represent expected suitability if implemented competently, not current maturity or proof of scientific validity.

| Architecture | Total /55 | Decision interpretation |
| :--- | :--- | :--- |
| 1 — unified multi-disease model | 31 | Low computational cost and useful shared invariants, but weak ownership, comorbidity, variability, and agent isolation. |
| 2 — shared core with independent disease modules | 45 | Best near-term remediation path; preserves the engine while making disease validation and ownership explicit. |
| 3 — mechanism-centric compositional architecture | 48 | Strong scientific abstraction for overlap; requires disciplined parameter and interaction governance to avoid new complexity. |
| 4 — independent disease models with shared infrastructure | 37 | Good isolation but weak comorbidity and substantial risk of divergent physiology and duplicated assumptions. |
| 5 — hybrid hierarchical architecture | 50 | Best long-term target because it adds patient, interaction, and observation hierarchy; highest governance cost. |

Option B is the recommended next decision, with Architecture 5 as the target direction and Architecture 3 as the mechanism abstraction inside it. This is not a contradiction: the current code already contains the shared core, phenotype presets, and opt-in mechanisms needed for an incremental migration. A full redesign is justified only if the preserved equations and regression behavior cannot be maintained behind the new interfaces.

## Recommendation and decision gates

### Proceed with architecture-preserving modularization

1. Freeze the Stage 1.3 default and Stage 1.4 opt-in behavior behind compatibility fixtures before refactoring.
2. Extract mechanism interfaces without changing equations, nominal values, protocol semantics, or recorded results.
3. Partition parameters into patient baseline, shared constitutive, mechanism-owned, disease-preset, interaction, and observation namespaces.
4. Convert disease YAML into evidence-informed presets with explicit active mechanisms and validation ownership.
5. Add an interaction specification for comorbidity; retain explicit failure or non-identifiability when no defensible joint rule exists.
6. Introduce patient context and observation interfaces as schemas first. Do not generate cohorts or waveforms until their validation plans are independently approved.
7. Run isolated and cross-disease regression, sensitivity, and calibration/evaluation-split experiments before promoting modules.

### Go/no-go gates

- **Gate 1 — compatibility:** all preserved defaults and fixtures pass behind the new interfaces. Failure triggers a bounded proof-of-concept review, not silent rewrites.
- **Gate 2 — independence:** each disease preset can be activated, ablated, tested, and versioned without editing unrelated mechanisms.
- **Gate 3 — comorbidity:** required joint configurations either have explicit tested interactions or are declared non-identifiable; no parameter-order merging.
- **Gate 4 — identifiability:** active parameter sets and observation operators pass prospective structural/practical analyses or their limits are reported.
- **Gate 5 — dataset readiness:** patient variability, sensor models, noise/artifact, and intended-use validation exist and pass independent review. Passing Gates 1–4 alone does not authorize Stage 2 release.

## Unresolved questions

- Which venous constitutive law, if any, is supported by independent regional pressure–volume and volume–time observations?
- Which transient, regional, autonomic, respiratory, and exertional observations can distinguish compliant/elastance/geometry/compensation combinations?
- Which POTS + ME/CFS and POTS + ME/CFS + Long COVID interactions are evidence-supported rather than merely computationally convenient?
- Can independent Long COVID PEM kinetics be distinguished from ME/CFS phenomenology across provocations and severity spectra?
- Does the hEDS venous-compliance hypothesis survive direct venous measurements under current diagnostic criteria?
- Which wearable features are intended to discriminate mechanisms, and which are only intended to reproduce plausible scenario dynamics?
- What population distributions and observation error models are defensible for synthetic patients without converting sensitivity ranges into prevalence claims?

## Selected literature and evidence sources

The investigation used the repository’s 83 references, 49 evidence claims, 30 mechanism records, 37 equation records, 95 parameter-registry fields, disease reviews, and Stage 1–1.4 validation dossiers as the starting point. Additional methodological and current literature informing the architectural assessment includes:

- Cooling MT, Nickerson DP, Nielsen PMF, Hunter PJ. Modular modelling with Physiome standards. *J Physiol*. 2016. [doi:10.1113/JP272633](https://doi.org/10.1113/JP272633). Supports explicit module interfaces, parameter separation, and testable composition.
- Nickerson D et al. The Human Physiome: standards, software and infrastructures. *Interface Focus*. 2016. [doi:10.1098/rsfs.2015.0103](https://doi.org/10.1098/rsfs.2015.0103). Supports interoperable model and experiment specifications.
- Raue A et al. Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood. *Bioinformatics*. 2009. [doi:10.1093/bioinformatics/btp358](https://doi.org/10.1093/bioinformatics/btp358). Supports distinguishing structural from data-limited identifiability.
- Heinrich M et al. On structural and practical identifiability: current status and update of results. *Current Opinion in Systems Biology*. 2025;41:100546. [Institutional record](https://edepot.wur.nl/695578). Supports cautious use of profile methods and real-data benchmarking.
- Novak P et al. Shared autonomic phenotype of long COVID and myalgic encephalomyelitis/chronic fatigue syndrome. *PLoS One*. 2026;21:e0341278. [doi:10.1371/journal.pone.0341278](https://doi.org/10.1371/journal.pone.0341278). Supports shared phenotypes without establishing universal causal mechanisms.
- Alber M et al. Integrating machine learning and multiscale modeling—perspectives, challenges, and opportunities. *npj Digital Medicine*. 2019. [doi:10.1038/s41746-019-0193-y](https://doi.org/10.1038/s41746-019-0193-y). Supports hybrid mechanistic/data-driven roles rather than engine replacement.
- Who’s afraid of synthetic data? Hybrid approaches to deliver medical digital twins. 2026. [PMC13041779](https://pmc.ncbi.nlm.nih.gov/articles/PMC13041779/). Used for hybrid ecosystem, context-of-use, provenance, and multi-layer validation principles; not as evidence for OCPE clinical readiness.
- Synthetic data generation methods for longitudinal and time series health data: a systematic review. 2025. [doi:10.1186/s12911-025-03326-8](https://doi.org/10.1186/s12911-025-03326-8). Supports preservation of temporal structure, noise, and physiological plausibility.

## Final determination

The current investigation does not find an inherent scientific failure in shared multi-disease physiology. It finds a sound but incomplete numerical substrate surrounded by an abstraction that is too flat for independent disease validation, comorbidity, patient heterogeneity, and wearable observation generation. OCPE should preserve that substrate and modularize around mechanisms and explicit contracts. The scientifically correct next step is Option B, with independent evidence and identifiability gates—not a wholesale redesign and not a parameter-only 1.5 patch.
