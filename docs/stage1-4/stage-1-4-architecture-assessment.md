# Stage 1.4 architecture assessment

## Scope and decision boundary

Stage 1.4 reassesses the Stage 1.3 model at baseline commit `4a8e6b5d3192aa750d2c25fdde41639baffa2966`. The default executable remains the reviewed twelve-state, five-compartment Stage 1.3 model with `model_version: 0.4.0`. New structures are opt-in research alternatives, not a silent replacement. A non-default architecture is labeled `0.5.0-stage1.4` in result metadata. Historical failures, calibration records, regression fixtures, and Stage 1.0–1.3 decisions remain at their original paths.

This is exploratory deterministic physiology research. It supplies neither diagnosis nor patient-specific inference, and it does not start wearable-data synthesis, cohort simulation, time-series foundation models, or flare prediction. Software or mathematical success does not increase scientific maturity automatically.

## Baseline architecture: what is retained and why

The five stressed-volume compartments, regional flow partition, preload-dependent stroke volume, aortic/carotid sensors, three autonomic effectors, explicit posture and muscle inputs, declared end-tidal CO₂ pathway, normalized cerebral-flow index (CFI), and delayed PEM cascade are retained. Exact volume telescoping and matched supine fixed points are necessary mathematical properties. The existing model remains useful for controlled orthostatic and exertional scenarios.

Retention is not endorsement of every mechanism. In particular, the dependent quadratic term is a structural hypothesis introduced during calibration; the direct 60° CO/SV bands, CFI ranges, and phenotype criteria overlap with outcomes. Those agreements are not independent validation. The normalized CFI, metabolic capacity, oxygen extraction, and PEM states are reduced constructs rather than direct measurements.

## Domain reassessment

| Domain | Structural limitation in Stage 1.3 | Stage 1.4 response | What remains outside justified scope |
|---|---|---|---|
| Venous and cardiovascular | One-sided quadratic dependent pressure–volume behavior was not compared with plausible alternatives; stressed volume omits an unstressed-volume reservoir, capillary filtration, active venoconstriction, valves, and pulsatile chambers. | Compare linear, one-sided quadratic, one-sided piecewise, one-sided exponential, and bounded-domain arctan laws under identical anatomy, initial volumes, and conservative flow equations. | No constitutive law is selected without independent regional pressure–volume observations. Competing pressure semantics are retained: compartment transmural pressure is not automatically dependent-lumen pressure. |
| Autonomic | Three effectors are driven by one arterial-baroreflex target. Low-pressure feedback and non-baroreflex catecholamine dynamics are absent, so hyperadrenergic POTS is represented only by calibrated gains. | Add an optional CVP-driven low-pressure state coupled primarily to vascular sympathetic target, and an independent normalized catecholamine state driven by exertion/posture with HR, contractility, and resistance couplings. | These are effective feedback candidates, not measured MSNA, plasma catecholamine concentration, receptor density, denervation, or central neural networks. Primary versus secondary hyperadrenergic POTS is not resolved. |
| Cerebrovascular | Fixed effective downstream pressure conflates intracranial and venous contributions; CFI is not volumetric CBF or MCA velocity. | Add optional effective outflow pressure `max(ICP, CVP + offset)` while preserving the legacy fixed value by default. | ICP is a constant operating point, not a CSF state. There are no cerebral vascular territories, venous sinuses, collapsible-vessel solution, or Doppler observation model. |
| Respiratory | Declared ETCO₂ cannot represent production/elimination imbalance or ventilatory dynamics; ETCO₂ is not exact PaCO₂. | Add optional dynamic alveolar ventilation and a reduced CO₂ store coupled to the existing bounded cerebral CO₂ response. `RespiratoryProtocolSegment.ventilation_scale` is an explicit alternative to declared ETCO₂. | No lungs, dead space, ventilation/perfusion matching, blood-gas chemistry, respiratory mechanics, or ETCO₂-to-PaCO₂ correction. `arterial_co2_proxy_mmHg` is not a validated arterial measurement. |
| Exertion and PEM | Exertional load is gated only by nominal capacity; delayed stress and PEM are phenomenological and not tied explicitly to supply/demand imbalance. | Add an optional Fick-inspired normalized oxygen-delivery/demand deficit as the load target, retaining the legacy delay and symptom filters. | No mitochondrial, immune, inflammatory, or neuroimmune causal mechanism is inferred. No validated symptom scale, universal PEM onset constant, or clinical fatigue prediction is produced. |
| hEDS/connective tissue | Lower-limb compliance 70 mL/mmHg is an exploratory contrast, not a measured hEDS coefficient. Evidence across historical JHS/EDS-HT/EDS-III and current hEDS populations is not interchangeable. | Evaluate constitutive alternatives separately from disease compliance overrides; preserve hEDS as an M2 mechanism hypothesis rather than a universal connective-tissue law. | No vascular EDS fragility, rupture, joint instability, pain, GI, mast-cell, microvascular, or tissue microstructure model. Arterial stiffness cannot identify venous capacitance. |
| POTS and Long COVID heterogeneity | Different causal pathways can be compressed into the same gain changes, and two Long COVID configurations cannot cover respiratory, endothelial, immune, sleep, and fatigue heterogeneity. | Make new pathway switches architecture-level and opt-in, so mechanisms can be compared independently and in combination without redefining all phenotypes. | No new diagnostic subtypes or patient assignments. The new pathways are not automatically enabled for hyperadrenergic POTS or Long COVID. |

## Independent adversarial investigations

Four independent investigations informed the design before integration: cardiovascular/autonomic, cerebrovascular/respiratory, ME/CFS/PEM, and uncertainty/identifiability. Their challenges were treated as hypotheses to test, not votes or scientific evidence.

The cardiovascular review supported explicit venous constitutive comparison, low-pressure feedback, and a separate catecholamine candidate, while warning that venous sympathetic capacitance, filtration, pressure semantics, and conflicting hEDS compliance evidence remain unresolved. The cerebrovascular review supported dynamic CO₂/ventilation and normalized CFI, and rejected overinterpretation as measured PaCO₂, ICP, or volumetric CBF. The PEM review supported Fick-style decomposition and delayed filters but rejected unsupported mitochondrial/inflammatory implementations. The uncertainty review recommended Morris, Sobol, PRCC, sloppiness, and profile methods with strict calibration/evaluation separation. Integration preserves disagreements and failed convergence rather than reporting consensus.

## Target architecture and modularity

`Stage14Architecture` separates structural choices from `ModelParameters`. Defaults reproduce Stage 1.3 exactly. Enabling every dynamic option adds four states to the preserved twelve, for sixteen states:

1. `cardiopulmonary_sympathetic_state`;
2. `catecholamine_state`;
3. `arterial_co2_proxy_mmHg`;
4. `alveolar_ventilation_ml_s`.

The five-volume balance is unchanged by every option. Cardiopulmonary and catecholamine pathways alter effector targets/gains, not blood volume. Dynamic CO₂ alters the cerebral CO₂ driver. Dynamic cerebral outflow alters cerebral perfusion pressure only. Supply–demand PEM changes exertional-load gating only. This avoids forcing all diseases into one causal explanation and allows ablation without rewriting phenotype files.

## Deliberate non-implementations

Dynamic unstressed volume, capillary filtration, regional venous sympathetic compliance, detailed cardiac chambers, respiratory mechanics, oxygen stores, immune signaling, mitochondrial dynamics, and a full CSF circulation were not implemented. Each would add unresolved states and parameters without the independent measurements needed here. Their absence is a limitation, not evidence that they are physiologically unimportant. The implemented candidates are M2 at most; the overall scientific readiness remains **PARTIAL**.
