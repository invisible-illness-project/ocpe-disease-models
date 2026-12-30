# Stage 1.4 literature and evidence registry

## Registry integration and evidence rules

Fourteen verified references were added to the existing `literature/references.yaml` and `literature/bibliography.bib`, not to a separate bibliography. Eight evidence claims, six mechanisms, fifteen equations, twenty-six assumed architecture parameters, two validation records, and three simulation records extend the existing registries. Strict traceability requires reference → claim → mechanism/equation → parameter → implementation → validation → simulation links. Every new mechanism is **M2**: implemented exploratory structure with mathematical/directional checks, not independent physiological validation.

Evidence grades describe support for a physiological relationship, not accuracy of this implementation or its nominal values. Human experiments and reviews support mechanisms qualitatively; they do not identify reduced-order coefficients. No new parameter was fitted to patients or represented as a measured human constant.

## Newly registered evidence

| Reference IDs | Evidence claim and implementation consequence | Grade and limitations |
|---|---|---|
| `REF-MELCHIOR-1992` (DOI `10.1152/ajpheart.1992.262.6.H1920`), `REF-LIM-2013` (`10.1371/journal.pone.0077357`) | `CLM-VASC-NONLINEAR-PV`: vascular pressure–volume behavior can be nonlinear; constitutive form must be compared rather than assumed. Supports `MEC-VASC-CONSTITUTIVE` and `EQ-VASC-002..005`. | Mechanism-level support only. Experimental vessel/tissue conditions and pressure definitions do not uniquely determine lumped splanchnic/lower-limb stressed-volume laws or coefficients. |
| `REF-JACOBSEN-1993` (`10.1161/01.RES.73.2.367`) | `CLM-AUT-CARDIOPULMONARY`: low-pressure/cardiopulmonary unloading can influence vascular sympathetic regulation. Supports the CVP-driven candidate `EQ-AUT-004`. | Human physiological support for pathway direction; no identification of this model's sigmoid, gain, or time constant. CVP is a reduced central-venous stressed-volume pressure. |
| `REF-SHANNON-2000` (`10.1056/NEJM200002243420803`) | `CLM-AUT-CATECHOLAMINE-DYNAMIC`: catecholamine-related cardiovascular effects can differ from arterial-baroreflex signaling. Supports an independent effective pathway `EQ-AUT-005`. | A specific hyperadrenergic context does not establish a universal POTS mechanism, a normalized concentration state, or the chosen postural/exertional target. |
| Existing `REF-GISOLF-2004` (`10.1113/jphysiol.2004.070409`) | `CLM-CBF-DYNAMIC-OUTFLOW`: cerebral venous/outflow pressure can affect effective cerebral perfusion, motivating `max(ICP, CVP+offset)` in `EQ-CBF-004`. | Supports considering downstream pressure, not the exact Starling-resistor reduction, constant ICP, zero offset, or CFI calibration. The existing DOI was verified and retained. |
| `REF-GISOLF-CO2-2004` (`10.1113/jphysiol.2003.056895`), `REF-GARRETT-2017` (`10.14814/phy2.13150`), `REF-SKOOG-2016` (`10.1152/ajpregu.00362.2015`) | `CLM-RESP-DYNAMIC-CO2`: CO₂ production, ventilation/elimination, and cerebrovascular CO₂ responses are coupled during orthostasis/exercise. Supports reduced `EQ-RESP-001..002`. | Human studies support coupling and direction, not a single well-mixed store, the assumed capacitance, resting production, chemoreflex gain, or equivalence of the proxy to measured PaCO₂/ETCO₂. |
| Existing exertional/ME/CFS literature in the evidence registry | `CLM-MET-SUPPLY-DEMAND`: oxygen delivery and extraction can be related to demand using a Fick-inspired normalized deficit, `EQ-MET-003`. | Delivery/demand gating is a plausible reduced representation. It does not identify impaired utilization, mitochondrial dysfunction, inflammation, PEM causality, or delay/recovery constants. |
| `REF-MORRIS-1991` (`10.1080/00401706.1991.10484804`), `REF-SALTELLI-2010` (`10.1016/j.cpc.2009.09.018`), `REF-JANSEN-1999` (`10.1016/S0010-4655(98)00154-4`), `REF-MARINO-2008` (`10.1016/j.jtbi.2008.04.011`), `REF-MCKAY-1979` (`10.1080/00401706.1979.10489755`) | `CLM-UNC-GLOBAL-METHODS`: Morris screening, Saltelli/Jansen variance estimators, PRCC, and LHS support global numerical exploration under declared sampling weights. | Methodological support only. Uniform analysis weights are not population distributions; scenario envelopes are not clinical prediction intervals; bootstrap resamples design points, not patients. |
| `REF-GUTENKUNST-2007` (`10.1371/journal.pcbi.0030189`), `REF-RAUE-2009` (`10.1093/bioinformatics/btp358`) | `CLM-IDENTIFIABILITY-LIMITS`: sensitivity spectra and deterministic profile loss expose sloppiness/non-identifiability, subject to observables and error models. | A finite output set can hide unidentified directions. Without a measurement-error model, profile loss has no χ² confidence interpretation and does not establish practical identifiability. |

## Parameter provenance

The new venous coefficients are constitutive computational assumptions. Cardiopulmonary setpoint/scale/gain/time constant, catecholamine gains/time constant, ICP/offset, CO₂ capacitance and production/ventilation parameters, and metabolic demand/delivery-floor values are likewise `assumed_computational_operating_point`. They are not literature-estimated human values even where an equation is motivated by human experiments.

The registry records each value, unit, `Stage14Architecture` field, uncertainty, sensitivity requirement, equations, evidence, references, validation, and an explicit non-measurement statement. For example, 5 mmHg ICP, 10 mL/mmHg CO₂ capacitance, 30 s ventilatory/catecholamine time constants, and 100 mL exponential volume scale are reproducible experiment settings—not physiological constants.

Existing phenotype values also remain distinguished: hEDS compliance 70 mL/mmHg and neuropathic POTS peripheral gain 0.34 are exploratory/calibrated scenario choices. Literature group means do not identify individual parameters.

## Conflicting findings and unresolved pressure semantics

- Nonlinear vascular P–V evidence does not imply that every dependent venous bed has the same form, nor that higher hEDS compliance is universal. Historical JHS/EDS-HT/EDS-III cohorts are not automatically current hEDS.
- Low-pressure and arterial-baroreflex pathways interact; the additive clipped vascular target is one candidate, not an established decomposition.
- Catecholamine findings in selected hyperadrenergic cases do not justify assigning the new state to all hyperadrenergic POTS or Long COVID.
- CO₂ is important but does not explain all postural cerebral velocity reductions. ETCO₂ and arterial CO₂ may diverge during posture change; the model retains this warning.
- Compartment pressure, dependent-lumen pressure, transmural pressure, and effective downstream cerebral pressure are different quantities. The structural matrix reports final lower-limb dependent-lumen pressure explicitly rather than treating it as the constitutive pressure input.
- Supply–demand imbalance does not establish a unique PEM mechanism. Delayed stress and PEM remain phenomenological even when the new load gate is enabled.

## Bibliographic quality control

DOIs were checked before insertion. Incorrect or unrelated candidates were excluded rather than repaired silently in the scientific record. In particular, the correct Marino PRCC DOI is `10.1016/j.jtbi.2008.04.011`; an initial `.018` candidate was unrelated. The existing Gisolf outflow DOI `10.1113/jphysiol.2004.070409` was confirmed correct and was not changed. The CO₂ reference `10.1113/jphysiol.2003.056895` is a separate record.

The authoritative machine-readable records are the seven existing registries. This report is their narrative index; the strict audit is recorded at `validation/traceability/audit/traceability_report.md`.
