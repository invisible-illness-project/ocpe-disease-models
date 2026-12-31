# OCPE Architecture Comparison Matrix

> **Decision context:** Architecture 5 is the strongest long-term target (50/55), Architecture 3 is the preferred mechanism abstraction inside it (48/55), and Architecture 2 is the safest near-term migration shape (45/55). These support **OPTION B — architecture-preserving modularization**; they do not justify replacing the conserved numerical engine.

**Assessment baseline:** `ocpe-disease-models@b0da89ef8729e8ba168cf6fa740475bbf8c081af`, including Stage 1.4, with OCPE core pinned at `3f04b6f85566fbd4faa2fd8c0e8bdfe52750235d`. This is a read-only architectural assessment. Scores are structured engineering judgments informed by repository evidence, not measured model accuracy or clinical validation.

## Scoring method

Each architecture receives an integer score from 1 to 5 on eleven equally weighted dimensions. The question is how suitable a competently implemented version of that architecture would be for OCPE’s stated goals. Current implementation maturity is assessed separately in the main investigation report.

| Score | General meaning | Required interpretation |
| :--- | :--- | :--- |
| 1 | Structurally poor fit | The architecture creates a fundamental obstacle or requires pervasive workarounds. |
| 2 | Weak fit | Usable only with substantial compensating governance or duplicated logic. |
| 3 | Conditional fit | Viable for a bounded scope, with important unresolved trade-offs. |
| 4 | Strong fit | Supports the objective well when explicit contracts and validation are present. |
| 5 | Excellent fit | Directly supports the objective with the fewest structural compromises. |

For **computational cost**, 5 means the lowest expected combined runtime, maintenance, duplication, and coordination cost; 1 means the highest. For all other dimensions, 5 means the strongest scientific or engineering capability. Equal weights avoid hiding a poor comorbidity or validation score behind a runtime advantage.

## Consolidated score matrix

| Dimension | 1. Unified | 2. Core + disease modules | 3. Mechanism-centric | 4. Independent models | 5. Hybrid hierarchical |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Physiological fidelity | 4 | 4 | 5 | 4 | 5 |
| Scientific defensibility | 3 | 4 | 5 | 4 | 5 |
| Modularity | 2 | 4 | 5 | 5 | 5 |
| Identifiability | 3 | 4 | 4 | 4 | 4 |
| Validation | 3 | 5 | 4 | 4 | 5 |
| Comorbidity | 2 | 3 | 5 | 1 | 5 |
| Extensibility | 2 | 4 | 5 | 2 | 5 |
| Computational cost | 5 | 4 | 3 | 2 | 3 |
| Interpretability | 3 | 4 | 4 | 4 | 4 |
| Dataset generation | 2 | 4 | 4 | 3 | 5 |
| Agentic research | 2 | 5 | 4 | 4 | 4 |
| **Total /55** | **31** | **45** | **48** | **37** | **50** |

## Architecture 1 — unified multi-disease model

**Definition:** one global dynamical model and parameter object represent every diagnosis through switches and disease-specific overrides. This is closest to the effective Stage 1.4 configuration pattern, although the existing opt-in structural alternatives already exceed a purely monolithic design.

| Dimension | Score | Evidence-based rationale |
| :--- | :--- | :--- |
| Physiological fidelity | 4 | Shared conservation, anatomy, and protocol semantics prevent contradictory disease-specific formulations. Fidelity remains limited by reduced-order states and unselected structural laws, not by sharing itself. |
| Scientific defensibility | 3 | Common equations are defensible, but diagnosis-owned effective gains can mix baseline physiology, mechanism, and calibration roles. A single model can conceal disease-specific uncertainty. |
| Modularity | 2 | Opt-in structures provide some separation, but global states, parameters, and equation ownership make isolated change difficult. |
| Identifiability | 3 | A common observation structure enables joint analysis, yet a large active parameter surface promotes compensation and equifinality. Additional disease switches do not add observations. |
| Validation | 3 | One regression suite can cover every preset, but a passing global suite does not establish independent disease validity or isolate the source of a change. |
| Comorbidity | 2 | Deterministic conflict rejection is safer than silent merging, but unequal shared values require curated joint choices rather than explicit interactions. |
| Extensibility | 2 | Each new mechanism or diagnosis can affect the same global object and all existing presets. The cost of regression and scientific review grows with scope. |
| Computational cost | 5 | One solver, one state layout, shared fixtures, and no duplicated physiological infrastructure minimize direct runtime and maintenance cost. |
| Interpretability | 3 | A single model is easy to locate and compare, but effective parameters can acquire different disease-specific meanings and become difficult to interpret causally. |
| Dataset generation | 2 | Consistent latent traces are useful, but a flat disease-to-parameter mapping lacks patient variability, interaction, and observation layers required for credible cohorts. |
| Agentic research | 2 | Agents can edit independent YAML files, but mechanism work converges on shared equations and parameter definitions, increasing collision and cross-disease regression risk. |

### Risks and implementation implications

| Primary risk | Implication if retained unchanged |
| :--- | :--- |
| Global parameter ownership | Every preset and interaction must be reviewed against every other preset; chronotropic gain conflicts remain structural. |
| Implicit comorbidity | Curated joint YAML files can enumerate combinations but cannot establish interaction evidence or generalize safely. |
| Flat patient and observation model | Wearable generation would require adding new responsibilities to an already broad model. |
| Appropriate bounded use | Retain the common solver and invariants as a substrate, not the flat global configuration pattern as the long-term architecture. |

## Architecture 2 — shared core with independent disease modules

**Definition:** common conservative physiology, protocols, solver infrastructure, and semantics are shared; each disease owns a versioned preset/module, calibration record, and validation suite. Cross-disease interactions require a separate composition layer.

| Dimension | Score | Evidence-based rationale |
| :--- | :--- | :--- |
| Physiological fidelity | 4 | The common core preserves shared physiology while disease modules can constrain relevant mechanisms. Fidelity depends on preventing modules from silently changing core equations. |
| Scientific defensibility | 4 | Disease-specific evidence, assumptions, calibration, and limitations become reviewable units. Overlap still needs mechanism-level representation to avoid treating diagnoses as unique causes. |
| Modularity | 4 | Disease ownership is explicit and independently testable. Shared mechanisms may still be duplicated if the disease module boundary is too coarse. |
| Identifiability | 4 | Each module can declare a limited active parameter set and targeted protocols. Shared parameters still require joint analysis and explicit ownership. |
| Validation | 5 | Independent disease suites plus core and cross-disease regression provide the clearest near-term validation ownership and failure localization. |
| Comorbidity | 3 | Modules can coexist under an orchestrator, but diagnosis-level composition does not by itself specify interactions or resolve shared parameter conflicts. |
| Extensibility | 4 | A new disease can be added without rewriting the core. Shared abnormalities may require extraction into common mechanisms as evidence accumulates. |
| Computational cost | 4 | The solver remains shared; additional module adapters and regression matrices add moderate engineering cost without necessitating duplicated dynamics. |
| Interpretability | 4 | Disease-specific assumptions and outputs are easy to audit. Mechanism meaning can remain ambiguous if a module contains several unrelated abnormalities. |
| Dataset generation | 4 | Versioned disease configurations support reproducible scenario libraries. Patient and sensor hierarchies must still be added before wearable dataset release. |
| Agentic research | 5 | Clear module ownership aligns with independent literature, calibration, testing, and change contracts, minimizing unrelated cross-disease edits. |

### Risks and implementation implications

| Primary risk | Required control |
| :--- | :--- |
| Disease modules become silos | Keep conservative physiology and shared mechanisms in versioned core packages; prohibit private copies merely for convenience. |
| Comorbidity remains pairwise module negotiation | Add explicit interaction specifications and non-identifiability outcomes rather than order-dependent preset merging. |
| Refactoring changes established dynamics | Freeze compatibility fixtures and configuration hashes before extraction; preserved behavior is a gate. |
| Role in OCPE | Best near-term migration shape and the practical content of Option B; it can evolve toward mechanism-centric hierarchy. |

## Architecture 3 — mechanism-centric compositional architecture

**Definition:** independently specified physiological or phenomenological mechanisms declare states, parameters, inputs, outputs, invariants, evidence, and tests. Disease labels select evidence-informed mechanism presets rather than acting as causal primitives.

| Dimension | Score | Evidence-based rationale |
| :--- | :--- | :--- |
| Physiological fidelity | 5 | Shared abnormalities can be represented once and composed across diagnoses, while distinct subgroups can activate different mechanisms at the resolution justified by observations. |
| Scientific defensibility | 5 | Mechanism claims, evidence, structural alternatives, and limitations can be assessed directly. The architecture supports but does not guarantee physiological correctness. |
| Modularity | 5 | Stable mechanism contracts provide the strongest boundary for independent development, ablation, replacement, and structural comparison. |
| Identifiability | 4 | Small active parameter sets and mechanism-specific protocols can improve identifiability. Composing many mechanisms can recreate degeneracy unless interaction parameters are constrained. |
| Validation | 4 | Isolated mechanism tests are strong, but emergent behavior requires composition-level validation and cross-disease regression in addition to unit tests. |
| Comorbidity | 5 | Multiple diagnoses and shared abnormalities can activate overlapping mechanisms without duplicating labels; explicit interactions represent supported joint effects. |
| Extensibility | 5 | New mechanisms and alternatives can be introduced behind contracts with controlled blast radius and explicit compatibility declarations. |
| Computational cost | 3 | Composition, interface dispatch, dependency analysis, and combinatorial regression add cost. Runtime need not dominate; governance and validation are major contributors. |
| Interpretability | 4 | Mechanism contributions are explicit, but complex compositions can be difficult to explain without contribution and sensitivity reports. |
| Dataset generation | 4 | Mechanism ablations support controlled datasets and counterfactuals. Population variation and sensor observations remain separate requirements. |
| Agentic research | 4 | Mechanism ownership supports parallel agents, but shared-state and interaction contracts require unusually disciplined review and automated conformance. |

### Risks and implementation implications

| Primary risk | Required control |
| :--- | :--- |
| Excessive granularity | Model only mechanisms required by an intended observation or intervention; reduced phenomenological modules remain permissible. |
| Composition explosion | Declare legal combinations, shared-state ownership, interaction terms, and a bounded regression matrix; reject unsupported combinations explicitly. |
| New degeneracy from modular freedom | Require active-parameter declarations and prospective identifiability analysis for every promoted composition. |
| Role in OCPE | Preferred abstraction inside the hybrid hierarchy; not a mandate to split every equation into a separate service. |

## Architecture 4 — independent disease models with shared infrastructure

**Definition:** each disease has its own numerical dynamics, parameters, calibration, and validation; only identifiers, units, protocols, file formats, and general infrastructure are shared.

| Dimension | Score | Evidence-based rationale |
| :--- | :--- | :--- |
| Physiological fidelity | 4 | Dynamics can be tailored to disease-specific evidence, but inconsistent conservation or incompatible common physiology can reduce rather than improve fidelity. |
| Scientific defensibility | 4 | Independent claims and calibration are clear. Divergent assumptions across overlapping disorders require explicit reconciliation to remain defensible. |
| Modularity | 5 | Disease implementations have maximal code and release isolation, although shared infrastructure still requires conformance. |
| Identifiability | 4 | Smaller disease-specific models can be easier to identify. Separate calibrations cannot resolve shared-mechanism ambiguity across patients or diagnoses. |
| Validation | 4 | Independent empirical validation is straightforward to own. Cross-model comparability and common-protocol checks need additional infrastructure. |
| Comorbidity | 1 | No principled way exists to combine two complete patients or solvers; pairwise joint models create combinatorial growth and duplicated assumptions. |
| Extensibility | 2 | A truly distinct disease can be added independently, but every shared mechanism, protocol, and observation improvement must be propagated across implementations. |
| Computational cost | 2 | Duplicated development, validation, maintenance, and joint models outweigh any simplicity within one disease. |
| Interpretability | 4 | Each model can be compact and disease-specific, but differences between diseases may reflect implementation choices rather than physiology. |
| Dataset generation | 3 | Disease-specific datasets are feasible, but consistent controls, shared abnormalities, comorbidity, and cross-disease benchmarking are difficult. |
| Agentic research | 4 | Agents can work independently with few merge conflicts. Divergent semantics and duplicated scientific decisions require strong federation. |

### Risks and implementation implications

| Primary risk | Required control |
| :--- | :--- |
| Divergent common physiology | At minimum share reference protocols, invariants, observation semantics, and healthy-control fixtures; otherwise comparisons lose meaning. |
| Combinatorial comorbidity models | Do not create one solver per diagnosis combination. A separate composition architecture would become necessary. |
| Duplicated maintenance | Justify separation by genuinely incompatible dynamics or evidence, not by organizational convenience. |
| Role in OCPE | A fallback for exceptional mechanisms that cannot share state or solver assumptions, not the preferred architecture for the investigated disorders. |

## Architecture 5 — hybrid hierarchical architecture

**Definition:** patient context and baseline physiology feed mechanism composition and explicit interactions, then protocol-dependent dynamics and sensor-specific observation models. Disease labels remain presets and metadata; mechanistic and statistical components have separate validated roles.

| Dimension | Score | Evidence-based rationale |
| :--- | :--- | :--- |
| Physiological fidelity | 5 | Patient heterogeneity, shared mechanisms, disease subgroups, interactions, and measurement processes can be represented at distinct levels without conflating them. |
| Scientific defensibility | 5 | Each layer has its own evidence, uncertainty, and validation claim. Structural, population, and observation uncertainty need not be hidden in one parameter set. |
| Modularity | 5 | Patient, baseline, mechanism, interaction, dynamic, and observation contracts isolate responsibilities while preserving controlled composition. |
| Identifiability | 4 | Hierarchy clarifies which parameters belong to each level and supports targeted observations. More levels can also add unidentifiable variance components without prospective constraints. |
| Validation | 5 | Layer-specific validation can cover physiology, population variation, temporal behavior, sensor fidelity, utility, and subgroup performance independently and jointly. |
| Comorbidity | 5 | One patient can carry several labels and mechanisms while explicit interactions and temporal context govern their joint behavior. |
| Extensibility | 5 | New diseases, mechanisms, protocols, cohorts, and sensors can be added at the appropriate layer rather than expanding a global disease switch. |
| Computational cost | 3 | Layered simulation and validation cost more than a single deterministic run, although inactive mechanisms and sensors need not be evaluated. |
| Interpretability | 4 | Provenance and causal roles are clearer, but the full chain requires disciplined reporting to remain understandable to reviewers and agents. |
| Dataset generation | 5 | This is the only compared architecture that natively separates patient variation, dynamics, and sensor artifacts while retaining mechanistic counterfactual control. |
| Agentic research | 4 | Layer ownership supports parallel work, but cross-layer provenance, change control, and experiment governance are demanding. |

### Risks and implementation implications

| Primary risk | Required control |
| :--- | :--- |
| Building every layer at once | Introduce schemas and compatibility boundaries first; activate patient and sensor generation only after independent validation gates. |
| Unconstrained hierarchical variance | Separate sensitivity ranges from population priors and require calibration/evaluation splits for every fitted distribution. |
| Opaque hybrid generation | Keep mechanistic states authoritative for conserved physiology; document every statistical or learned observation component. |
| Role in OCPE | Best long-term target, reached incrementally through Option B rather than through wholesale engine replacement. |

## Seven controlled configurations across architectures

The mappings below are design representations, not executed results. Under the current public API, the first five single-label configurations and the additional POTS + Long-COVID-exertional positive control were executed; POTS + ME/CFS and the triple combination were rejected because of unequal chronotropic gains. Long COVID requires subgroup-specific representation in every architecture.

| Configuration | 1. Unified | 2. Core + disease modules | 3. Mechanism-centric | 4. Independent models | 5. Hybrid hierarchical |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Healthy | Default global parameter set with all disease switches inactive. | Shared baseline plus no active disease module. | Baseline mechanisms only; disease-associated mechanisms ablated. | A common healthy reference must be agreed separately across models. | Patient context samples baseline physiology; no disease preset is required. |
| POTS-like | POTS preset overrides global autonomic, volume, resistance, and chronotropic values. | POTS module owns subtype presets and POTS-specific validation over the common core. | Compose supported hypovolemic, autonomic, venous-return, and chronotropic mechanisms by subtype. | Run a dedicated POTS model against the shared protocol and observation semantics. | Patient baseline + POTS evidence preset + active mechanism set + protocol + observations. |
| ME/CFS-like | ME/CFS preset changes global PEM, capacity, extraction, cerebral, and chronotropic values. | ME/CFS module owns temporal PEM and exertional validation while sharing cardiovascular infrastructure. | Compose exertion, delayed stress, PEM, capacity, cerebral, and any separately supported autonomic mechanisms. | Run a dedicated ME/CFS model; common orthostatic comparisons require separate federation. | Patient severity/context + ME/CFS preset + exertion/recovery protocol + longitudinal observations. |
| Long COVID-like | One of several subgroup-specific global presets; a single uniform Long COVID switch would be misleading. | Long COVID module declares autonomic, exertional, or other evidence-supported subgroups. | Select mechanisms by observed phenotype; the label alone does not determine a unique composition. | Independent subgroup models risk fragmentation and duplicated POTS/ME/CFS physiology. | Patient history and subgroup context select mechanisms and interactions; label remains metadata. |
| hEDS-associated features | Exploratory compliance and calibrated gains override global values. | hEDS module owns the exploratory vascular hypothesis and its M2 limitations. | Activate a vascular-compliance hypothesis independently of the diagnostic label; do not generalize to all EDS. | A dedicated hEDS-associated model can be tailored but cannot share abnormalities naturally. | Patient phenotype activates the exploratory mechanism; hEDS label and uncertainty remain explicit. |
| POTS + ME/CFS | Merge shared values or create a joint preset; current ad hoc composition rejects unequal chronotropic gains. | Activate both modules through an explicit interaction/composition specification; conflict alone is not a scientific rule. | Compose the union of active mechanisms and add only evidence-supported interaction terms. | Requires a separate joint model or an external orchestrator; neither establishes interaction validity automatically. | One patient carries both labels and mechanism sets; interaction, severity, treatment, and protocol layers remain distinct. |
| POTS + ME/CFS + Long COVID | Global conflicts increase; a new triple preset would encode many untested choices. | Three modules require legal-combination rules and explicit ownership of shared mechanisms. | Deduplicate shared mechanisms, preserve subgroup uncertainty, and identify only supported interactions. | A dedicated triple model illustrates combinatorial growth and is not a scalable default. | One hierarchical patient composition supports overlapping labels without assuming three independent causal disease multipliers. |

## Interpretation and decision use

Architecture 5 ranks first because OCPE’s purpose includes heterogeneous patients, comorbidity, dynamic responses, and eventually sensor observations. Architecture 3 is a close second and supplies the mechanism abstraction needed inside Architecture 5. Architecture 2 ranks below them on long-term comorbidity and dataset representation, but it is the lowest-risk incremental step from the current code.

The scores do not show that a larger architecture is automatically more accurate. Identifiability scores remain at 4 for the modular alternatives because composition can increase degeneracy. Nor does Architecture 1’s high cost score make it preferable overall: low runtime cannot compensate for absent interaction and observation semantics.

> **Decision:** select OPTION B. Preserve the current numerical equations and recorded behavior behind compatibility fixtures, introduce disease and mechanism contracts incrementally, and use the hybrid hierarchy as the target. A full rewrite becomes relevant only if a bounded compatibility proof shows that preserved dynamics cannot survive behind the new interfaces.

## Evidence limits

- No architecture has been clinically validated by this scoring exercise.
- No proposed patient generator, comorbidity equation, or sensor model was implemented or run.
- Current numerical observations support implementation conclusions and controlled scenario comparisons, not diagnostic classification or population accuracy.
- Scores should be revisited after the diagnostic experiment plan supplies evidence on compatibility, independence, identifiability, and interaction requirements.
