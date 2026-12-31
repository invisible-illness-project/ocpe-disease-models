# OCPE Architectural Dependency Map

> **Purpose:** map the implemented Stage 1.4 dependency structure, identify unintended interaction paths, and specify a proposed hybrid hierarchical alternative. The current map describes executable behavior; the proposed map and all interface contracts are design recommendations only.

**Baseline:** `ocpe-disease-models@b0da89ef8729e8ba168cf6fa740475bbf8c081af`; OCPE core `3f04b6f85566fbd4faa2fd8c0e8bdfe52750235d`. No repository state was modified during this investigation.

## Current implemented dependency map

Solid indentation represents construction, data, or validation flow. OCPE core supplies semantic interoperability and package validation; numerical integration remains in the disease-model repository.

```

Evidence registries and literature
  └─> claims / mechanisms / equations / parameters / validation records
        └─> traceability audit and scientific provenance

Disease and healthy YAML presets
  healthy | POTS variants | ME/CFS | Long COVID variants | hEDS | curated hEDS+ME/CFS
  └─> disease package constructors
        └─> compose_phenotypes()
              ├─> merge equal or disjoint parameter overrides
              ├─> reject unequal shared overrides
              └─> ComputationalPatient
                    ├─> global ModelParameters
                    ├─> global Stage14Architecture options
                    └─> provenance + configuration hash

Protocol registry ───────────────────────────────┐
                                                v
ComputationalPatient ───────────────> shared numerical model
                                         ├─> global state layout
                                         ├─> parameter definitions
                                         ├─> initial conditions / fixed points
                                         ├─> ODE right-hand side
                                         └─> SciPy solve_ivp (DOP853)
                                                └─> deterministic SimulationResult
                                                      ├─> latent and derived traces
                                                      ├─> NPZ / JSON / figures
                                                      └─> seven-type observation mapping
                                                            └─> OCPE observations
                                                                  └─> semantic validation

Unit / mathematical / phenotype / empirical / sensitivity / traceability checks
  └─> validation records and preserved simulation artifacts

```

### Implemented component responsibilities

| Component | Depends on | Current responsibility | Architectural consequence |
| :--- | :--- | :--- | :--- |
| OCPE core | Semantic specifications and package schemas | Identifiers, units, references, evidence integrity, package loading, and observation exchange. | Appropriately independent of numerical dynamics; retain this boundary. |
| Disease YAML presets | Global parameter names and values | Declare disease/subgroup-specific overrides and provenance. | Configuration is independent by file, but not by parameter ownership or complete scientific validation. |
| Disease constructors | `compose_phenotypes()` | Thin wrappers that instantiate one shared engine configuration. | No disease-specific dynamical module exists at this boundary. |
| Phenotype composer | All selected presets and their override ownership | Merge equal/disjoint values; reject unequal shared values. | Deterministic and order-safe conflict handling, but not an interaction model. |
| Global parameter object | 69 legacy fields plus separate architecture options | Carries baseline, constitutive, autonomic, exertional, numerical, and calibrated effective values. | Several scientific roles share one namespace, encouraging compensation and ownership conflicts. |
| Stage 1.4 architecture options | 32 structural/configuration fields | Enable alternative venous laws and optional autonomic, cerebral, and respiratory pathways. | Useful structural separation, but options apply to the whole patient rather than an independently owned disease module. |
| Shared numerical model | Global parameters, architecture, protocol, initial conditions | Twelve default states, four optional states, conserved volumes, autonomic/exertional/cerebral dynamics, solver safeguards. | Strong common invariants; large blast radius for equation and interface changes. |
| Protocol definitions | Shared simulation API and normalized scenario inputs | Rest, tilt, standing, recovery, muscle activity, cerebral isolation, and exertion protocols. | Appropriately shared controlled experimental inputs. |
| Observation mapping | Seven simulated quantities | Maps HR, MAP, SV, CO, CFI, metabolic capacity, and PEM severity to OCPE observations. | Consistent semantics, but not a wearable waveform or sensor-error layer. |
| Validation and evidence chain | Registries, source, presets, protocols, tests, artifacts | Software, mathematical, physiological, phenotype, empirical, sensitivity, and traceability records. | Strong reproducibility substrate; execution PASS and scientific readiness PARTIAL must remain distinct. |

## Major coupling and unintended-interaction paths

| Path | Implemented behavior | Risk | Required architectural response |
| :--- | :--- | :--- | :--- |
| Disease presets → shared chronotropic gains | POTS variants use cardiac-sympathetic/vagal gains 40/70/60/50, ME/CFS 25, Long-COVID-autonomic 50, and hEDS 30. | Ad hoc POTS + ME/CFS and the triple combination are rejected because calibrations compete for the same effective degrees of freedom. | Separate baseline physiology, mechanism-owned gains, disease calibration, and interaction parameters; do not silently choose a winner. |
| POTS/hEDS → regional resistance and compliance values | Shared vascular parameters carry both common physiology and disease-calibrated perturbations. | Pooling, resistance, blood volume, and compensation can offset one another and obscure mechanism attribution. | Version mechanism alternatives and declare active parameter/observation sets for identifiability analysis. |
| Stage 1.4 switch → all active disease presets | Optional pathways are structural patient-level choices rather than automatically disease-owned modules. | A change intended for one disease can alter unrelated scenario behavior or invalidate cross-disease fixtures. | Require mechanism contracts and a disease-by-mechanism regression impact matrix. |
| Venous-law alternative → every dependent scenario | Five mathematically acceptable laws generate materially different tilt responses; no scientific law is selected. | Parameter uncertainty conditional on one law understates structural uncertainty. | Treat constitutive form as a versioned structural hypothesis with independent comparison and selection evidence. |
| Diagnosis label → fixed overrides → protocol outputs | Long-COVID-exertional and healthy match in 52 of 55 public arrays under standard tilt. | A label can appear physiologically distinct in metadata while producing no distinct cardiovascular observation unless exertion excites the differing mechanism. | Separate mechanism activation, protocol selection, and observation operators; report non-discrimination explicitly. |
| Multiple diagnoses → curated joint YAML | hEDS + ME/CFS has a joint preset; generic parent composition fails on chronotropic gains. | A runnable joint preset may be mistaken for validated comorbidity or a general interaction rule. | Represent labels, mechanism union, and explicit interactions separately; permit a declared non-identifiable outcome. |
| Simulation result → seven observation types | Only final/summary physiological observations are mapped; no beat, waveform, motion, or ambient sensor model exists. | ECG, PPG, HRV, EDA, respiration, accelerometry, temperature, and sleep patterns cannot be inferred by relabeling latent states. | Add read-only observation interfaces and independently validated sensor models below the physiological engine. |
| Seed metadata → deterministic simulation | Seeds identify records but do not generate stochastic biological variability. | A deterministic grid can be misrepresented as a patient population or probability distribution. | Introduce a patient/cohort layer with declared statistical meaning and calibration/evaluation separation. |

## What should remain shared versus become independent

| Continue sharing | Reason | Make independently owned/versioned | Reason |
| :--- | :--- | :--- | :--- |
| OCPE identifiers, units, evidence links, observation semantics | Interoperability and controlled comparison require common meaning. | Disease presets and empirical validation suites | Evidence, limitations, and release readiness differ by disease and subgroup. |
| Conservation laws, fixed-point infrastructure, solver safeguards, protocol semantics | These provide common mathematical and experimental discipline. | Mechanism states, active parameters, initial-condition contributions, and structural alternatives | Mechanisms need isolated testing, ablation, and evidence-based replacement. |
| Configuration/artifact hashes and regression framework | Cross-disease reproducibility must remain auditable. | Comorbidity interactions and observation/sensor models | Neither should be implicit in a global disease parameter override. |

## Proposed hybrid hierarchical architecture

> **Status: PROPOSED.** This alternative preserves the numerical engine while separating patient context, baseline physiology, mechanisms, interactions, dynamics, and observations. It combines Architecture 5’s hierarchy with Architecture 3’s mechanism contracts and Architecture 2’s incremental disease ownership.

```

Patient characteristics / context / severity / treatment / time
  └─> Patient and cohort specification
        └─> Physiological baseline specification
              ├─> shared constitutive parameters
              ├─> patient-specific baseline values
              └─> declared population or scenario uncertainty

Disease labels and subgroup evidence (not causal primitives)
  └─> Evidence-informed presets
        └─> active mechanism selection + preset overrides + limitations

Mechanism registry
  ├─> hemodynamic / venous-return mechanisms
  ├─> baroreflex and autonomic mechanisms
  ├─> cerebral perfusion and optional respiratory mechanisms
  ├─> exertion / delayed stress / PEM mechanisms
  └─> future evidence-gated mechanisms
        └─> Mechanism composer
              ├─> dependency and shared-state resolution
              ├─> legal-combination checks
              ├─> explicit interaction specifications
              └─> non-identifiability / unsupported-combination report

Protocol and intervention specification ───────────────┐
                                                      v
Composed patient + mechanisms + interactions ─> Dynamic orchestrator
                                                   └─> preserved numerical engine
                                                         └─> latent states / derived traces
                                                               ├─> OCPE physiological observations
                                                               └─> observation operators
                                                                     └─> sensor / noise / artifact models
                                                                           └─> synthetic dataset package

Evidence, uncertainty, validation, provenance, and version contracts
  └─> apply to every layer and every cross-layer composition

Statistical or learned components
  └─> permitted only for justified population, morphology, residual, or sensor roles
      never as an unvalidated replacement for conserved physiological dynamics

```

### Proposed layer responsibilities

| Layer | Owns | Must not own | Minimum validation output |
| :--- | :--- | :--- | :--- |
| Patient and cohort | Context, severity, labels, treatments, distributions or scenario grids, within-patient temporal context. | Implicit physiological mechanism equations or sensor artifacts. | Distribution/scenario provenance and subgroup coverage. |
| Physiological baseline | Shared constitutive values, patient baseline parameters, fixed-point prerequisites. | Disease-calibrated effective gains disguised as universal human constants. | Fixed-point, conservation, plausibility, and healthy-reference tests. |
| Disease presets | Evidence selection, active mechanism list, allowed overrides, labels, limitations. | Private copies of shared conservation laws or implicit interaction terms. | Disease-specific direction, scenario, empirical-anchor, and negative-result records. |
| Mechanisms | States, rates, inputs, outputs, parameters, bounds, invariants, evidence, alternatives. | Direct writes to another mechanism’s private state or undocumented global parameters. | Isolated unit, ablation, structural-comparison, and sensitivity/identifiability records. |
| Interactions | Explicit joint terms, participating mechanisms, evidence, parameter ownership, applicable population. | Order-dependent override merging or unjustified diagnosis multipliers. | Interaction ablation and joint-configuration validation, or a non-identifiability declaration. |
| Dynamic orchestration | Dependency ordering, conserved-state integration, protocol execution, solver settings. | Sensor noise, cohort prevalence, or disease-specific scientific choices hidden in solver code. | Compatibility fixtures, invariants, deterministic replay, and cross-disease regression. |
| Observations and sensors | Latent-to-observed mappings, sampling, noise, artifacts, dropout, placement, uncertainty. | Modification of authoritative physiological states or creation of unsupported latent mechanisms. | Observation fidelity, temporal-structure, artifact, subgroup, and intended-use validation. |

## Mechanism interface contract

Every proposed mechanism module should be self-describing through a versioned contract. A reduced phenomenological module is acceptable when its surrogate status and evidence limits are explicit.

| Contract section | Required declaration | Review question |
| :--- | :--- | :--- |
| Identity and scope | Stable OCPE CURIE, semantic version, name, physiological/phenomenological role, intended observations, non-goals. | What scientific claim does this module represent, and what does it deliberately not represent? |
| State interface | Owned states, rates, units, bounds, initial-condition contributions, read-only inputs, exported outputs. | Is every state written by exactly one owner and readable with explicit units? |
| Parameters | Ownership class, baseline versus effective meaning, ranges, evidence, calibration status, active-by-default status. | Can disease calibration be distinguished from patient baseline and interaction parameters? |
| Dependencies | Required mechanisms, incompatible alternatives, legal compositions, shared resources, numerical preconditions. | Can dependencies be resolved without hidden ordering or circular state writes? |
| Equations and alternatives | Equation record IDs, structural version, solver requirements, alternative forms and selection status. | Is structural uncertainty visible rather than absorbed into parameter uncertainty? |
| Evidence | References, claims, evidence class, population, measurement limitations, assumptions, speculative elements. | Are established relationships separated from modeling convenience? |
| Validation | Unit tests, invariants, protocol-direction tests, empirical anchors, ablations, sensitivity and identifiability reports. | Can the module fail independently and preserve its negative results? |
| Provenance | Exact implementation revision, parameter/schema hashes, artifact hashes, author/reviewer ownership. | Can an agent reproduce the module and locate every dependent result? |

## Composition and comorbidity contract

| Rule | Required behavior | Failure behavior |
| :--- | :--- | :--- |
| Labels are not mechanisms | A patient may have any number of diagnostic labels independently of active physiological mechanisms. | Reject claims that a label alone identifies a mechanism or subtype. |
| Single state ownership | Each integrated state has one writer; other mechanisms consume declared inputs. | Composition fails before integration on duplicate writes or circular dependencies. |
| Order independence | Preset and module ordering cannot change parameter resolution or numerical output. | Any order-dependent result is an engineering defect and blocks promotion. |
| Explicit shared parameters | Declare whether a value is baseline, mechanism-owned, disease-calibrated, interaction-owned, or observation-owned. | Conflicting roles produce an ownership error, not an arbitrary override. |
| Explicit interactions | Name participating mechanisms, equation/term, parameters, evidence, applicable population, and validation. | Unsupported interactions are omitted with an uncertainty declaration or rejected; they are never inferred from convenience. |
| Legal combinations | Declare required, compatible, alternative, and forbidden mechanism combinations. | Unsupported combinations fail explicitly with a machine-readable reason. |
| Non-identifiability | Joint configurations may run as bounded scenarios while reporting unresolved joint parameters. | No comorbidity-valid or population claim is permitted without independent constraints. |
| Provenance | Record labels, ordered-independent mechanism set hash, interaction set hash, baseline, protocol, and observation versions. | Missing provenance blocks dataset release and agent promotion. |

## Validation and change contracts

### Validation contract

| Level | Required checks | What a pass establishes |
| :--- | :--- | :--- |
| Mechanism isolation | Bounds, finite states, local invariants, initial conditions, expected direction, ablation. | Local mathematical and scoped physiological behavior only. |
| Composition | Dependency resolution, conservation, no duplicate writes, interaction ablation, protocol coverage. | Technical compatibility and declared joint behavior, not automatic clinical validity. |
| Disease preset | Characteristic scenarios, known limitations, empirical anchors, non-discriminating protocols, subgroup behavior. | Evidence-aligned scenario performance within the declared intended use. |
| Cross-disease regression | Disease-by-mechanism impact matrix, healthy controls, shared protocols, preserved failures. | No unrelated silent behavioral change. |
| Identifiability and uncertainty | Active parameter sets, structural alternatives, profile/design analysis, observation error, prospective sensitivity convergence. | Explicit estimability and uncertainty limits, not uniqueness by assumption. |
| Dataset intended use | Independent calibration/evaluation split, temporal fidelity, subgroup performance, downstream utility, provenance. | Fitness for the declared dataset use only. |

### Agent and change contract

| Field | Required content |
| :--- | :--- |
| Frozen experiment manifest | Repository revisions, module versions, configuration and protocol hashes, baseline, perturbation, solver settings, seed policy, metrics, expected outcomes. |
| Change ownership | Mechanism/preset/interaction/observation owner, reviewers, semantic-version impact, affected evidence and validation records. |
| Regression impact | Every dependent disease preset and protocol, expected unchanged outputs, intentionally changed outputs, and scientific justification. |
| Failure retention | Unsupported combinations, failed fits, non-converged sensitivity, discriminating and non-discriminating observations, negative empirical comparisons. |
| Reproducible report | Exact artifacts, execution environment, numerical tolerances, analysis code revision, result classification, unresolved uncertainty. |
| Promotion decision | Independent review against mechanism, validation, composition, compatibility, and dataset gates; no self-promotion by an agent. |

## Dependency rules for the proposed architecture

1. Dependencies flow downward from patient context to observations; sensor modules never write physiological states.
2. Disease presets select mechanisms and values but do not modify shared equations or solver internals.
3. Mechanisms may depend on declared interfaces, never on another mechanism’s private implementation or unrelated disease preset.
4. Every integrated state and interaction parameter has one explicit owner; shared reads carry units and versions.
5. Structural alternatives implement the same scientific interface where feasible and are compared under common protocols.
6. Observation operators consume versioned latent outputs and declare their own error models and validity domains.
7. Cross-cutting evidence and provenance systems observe every layer without becoming numerical dependencies.
8. Inactive patient, mechanism, interaction, and sensor layers need not impose runtime cost on a healthy deterministic simulation.

## Current-to-target boundary mapping

| Current artifact | Target boundary | Preservation requirement |
| :--- | :--- | :--- |
| Global `ModelParameters` | Namespaced baseline, constitutive, mechanism, disease-preset, interaction, and observation parameters. | Legacy adapter reproduces existing resolved values and configuration provenance. |
| Stage 1.4 architecture options | Versioned mechanism/structural selections with explicit dependencies. | Existing default and opt-in combinations retain their recorded behavior. |
| Shared model class | Dynamic orchestrator plus mechanism interfaces over preserved equations. | State order, solver settings, invariants, and numerical fixtures remain reproducible during extraction. |
| Disease YAML files | Evidence-informed disease/subgroup presets declaring active mechanisms and validation ownership. | Existing IDs and scenario semantics remain available through compatibility mappings. |
| `compose_phenotypes()` | Composition resolver with ownership, interaction, and non-identifiability reporting. | Existing conflict rejection remains until a scientifically reviewed joint rule replaces it. |
| Seven observation mappings | Physiological observation operators under a broader observation interface. | Existing OCPE meanings and units remain unchanged. |
| Validation and simulation records | Layer-specific and cross-layer validation graph linked to the same evidence chain. | Historical failures and artifact hashes remain queryable; no result is rewritten to appear successful. |

## Agent-safe work partitioning

| Work can proceed independently after contracts exist | Requires cross-cutting review |
| :--- | :--- |
| Literature updates, disease preset curation, isolated mechanism tests, sensor-error research, protocol-specific analysis. | Shared-state layout, conservation laws, solver settings, observation semantics, interaction equations, parameter-schema migrations. |
| Alternative structural implementations behind a frozen interface. | Selecting a structural law or changing default dynamics for all diseases. |
| Independent empirical anchors and negative-result reports. | Claims of clinical validity, population prevalence, comorbidity interaction, or dataset release readiness. |

## Residual design risks

- Over-decomposition can create more interfaces and parameters than the observations support; mechanism granularity must follow intended use.
- A hierarchy does not itself identify patient distributions or comorbidity interactions; independent data and explicit uncertainty remain necessary.
- Compatibility adapters can preserve legacy scientific mistakes as well as useful behavior; preserved results must remain labeled by their original validation status.
- Learned observation components can obscure provenance or manufacture plausible morphology; their roles and evaluation must remain separate from physiological validation.
- The proposed map is a design target, not evidence that every boundary is implementable without numerical changes. A bounded compatibility proof is the first decision gate.

## Architectural determination

The current dependency graph shows beneficial sharing at the semantic, conservation, protocol, solver, and provenance levels. The damaging dependencies are concentrated in global effective-parameter ownership, patient-wide structural switches, diagnosis-led configuration, implicit comorbidity, and the absence of patient and observation layers. A hybrid hierarchical dependency graph therefore addresses the observed problems without requiring independent disease solvers or replacement of the physiological engine.
