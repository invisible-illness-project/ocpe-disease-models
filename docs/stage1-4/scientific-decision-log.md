# Stage 1.4 scientific decision log

This log appends Stage 1.4 decisions. It does not modify `docs/stage1-3/scientific-decision-log.md` or earlier records.

## D1 — Preserve Stage 1.3 as the executable default

**Decision:** Keep the twelve-state/five-compartment Stage 1.3 equations, legacy result version 0.4.0, regression fixtures, and configuration hashes when `Stage14Architecture()` is default. Label non-default results `0.5.0-stage1.4`.

**Reason:** Competing structures require controlled comparison, not silent replacement of a calibrated baseline.

## D2 — Compare five dependent venous laws without selecting from calibration bands

**Decision:** Implement linear, one-sided quadratic, one-sided piecewise, one-sided exponential, and bounded-domain arctan alternatives. Apply prospective equilibrium, conservation, and finiteness gates at matched 60°/70° tilt.

**Result:** All ten scenario records pass mathematical gates, but 70° MAP and CO responses differ widely. Independent dependent pressure–volume observations are unavailable.

**Decision:** `selected_law` remains null. Quadratic remains default only for backward compatibility.

## D3 — Keep pressure semantics explicit

**Decision:** Distinguish constitutive compartment pressure from dependent-lumen pressure and cerebral effective downstream pressure. Report final dependent-lumen pressure directly.

**Reason:** Nonlinear vascular literature cannot be transferred to the lumped model if pressure definitions are conflated.

## D4 — Add independent autonomic candidates, not a universal POTS explanation

**Decision:** Add opt-in CVP-driven cardiopulmonary vascular feedback and a normalized non-baroreflex catecholamine state with separate effector couplings.

**Boundary:** Neither state is a measured neural/catecholamine concentration or a validated POTS subtype mechanism. Neither is enabled automatically for any phenotype.

## D5 — Use reduced cerebral/respiratory coupling

**Decision:** Add optional `max(ICP, CVP+offset)` outflow pressure and a two-state CO₂/ventilation subsystem feeding the existing bounded cerebral CO₂ response.

**Boundary:** ICP remains a constant assumption; CO₂ is a proxy; CFI remains normalized. No CSF, respiratory-mechanics, or full gas-exchange model is claimed.

## D6 — Gate exertional load by supply/demand without claiming PEM causality

**Decision:** Add an optional Fick-inspired oxygen-delivery/demand deficit as exertional-load target while preserving delayed stress and PEM equations.

**Boundary:** This is not a mitochondrial, inflammatory, immune, or neuroimmune mechanism and does not identify symptom timing or severity.

## D7 — Label every new architecture number as an assumption

**Decision:** Register all 26 new numerical values as `assumed_computational_operating_point`, with units, equation/evidence links, high uncertainty, and sensitivity requirements.

**Reason:** Mechanism-level literature support does not measure reduced-order gains, time constants, capacitances, or operating points. None is a measured human physiological constant or fitted patient value.

## D8 — Implement global numerical methods with explicit estimands

**Decision:** Add Morris, Saltelli/Jansen Sobol, PRCC, LHS, design-point bootstrap intervals, sloppiness, and deterministic profile loss. Declare uniform scenario weights and fixed seeds.

**Boundary:** These are not patient samples, population probabilities, posteriors, or biological variability. Profile loss has no χ² interpretation without an error model.

## D9 — Preserve non-convergence

**Decision:** Prospectively require maximum total-order N/2 difference ≤0.10 and bootstrap half-width ≤0.15. Retain the N=16 pilot and run N=64 without changing criteria.

**Result:** N=16 fails both. N=64 passes the difference criterion (0.0425165) but fails interval width (0.213633 >0.15). Both remain **NOT_CONVERGED**.

## D10 — Do not run an unsupported physiological profile fit

**Decision:** Implement and analytically test deterministic profile loss, but do not fit the current physiological outputs.

**Reason:** Available outputs overlap calibration and lack an independent measurement-error model. A numerical minimum would not establish practical identifiability or independent validation.

## D11 — Repair wheel portability without changing scientific declarations

**Decision:** Include phenotype, simulation, and OCPE domain-package data and add installed-data discovery fallbacks. Keep the OCPE domain package at 0.4.0 because its declarations did not change.

**Verification:** Rebuilt-wheel loading was checked outside the source tree for phenotype, protocol, and OCPE package data.

## D12 — Maintain partial readiness and M2 maturity

**Decision:** Keep all new mechanisms M2 and overall scientific readiness PARTIAL regardless of test/audit success.

**Reason:** Structural non-selection, Sobol non-convergence, calibration overlap, underdetermination, surrogate outputs, and omitted physiology remain decisive.

## D13 — Keep excluded stages excluded

**Decision:** Add no synthetic wearable dataset, simulated patient cohort, TSFM, flare predictor, diagnostic function, patient-specific inference, or treatment recommendation.

**Reason:** Stage 1.4 supplies exploratory deterministic mechanisms and numerical methods only.
