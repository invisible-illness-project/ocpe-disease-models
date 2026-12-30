# Stage 1.4 model comparison

## Prospective experiment design

The primary structural experiment is a matched-supine dependent venous constitutive comparison at 60° and 70° passive tilt. Only the constitutive law changes; anatomy, initial stressed volumes, parameters, protocol, DOP853 settings, and output definitions are otherwise held fixed. Mathematical gates were declared before interpreting physiological responses:

- initial RHS infinity norm ≤`1e−8`;
- total stressed-volume drift ≤`1e−5 mL`;
- finite states and required outputs;
- no scientific selection without independent dependent pressure–volume observations and a prospective calibration/evaluation split.

These gates test computational admissibility, not truth. Calibration-era HR/CO/SV bands were not used to choose a law. Reproduction artifacts are `validation/stage1-4/venous-structural-comparison-passive-tilt-{60,70}.json` and `scientific-comparison-matrix.md`.

## Constitutive tradeoffs

| Law | Mathematical/physiological tradeoff | Parameters and identifiability | Numerical behavior |
|---|---|---|---|
| Linear | Parsimonious baseline; cannot represent progressive dependent stiffening above supine. In the matched experiments it permits large pooling and severe CO/MAP loss. | No new coefficient, but compliance remains non-unique with geometry and volume. | Smooth and inexpensive; mathematical gates pass despite extreme scenario response. |
| Quadratic | Stage 1.3 hypothesis; simple convex one-sided stiffening and value/slope continuity. Its prior calibration agreement cannot justify superiority. | One existing `k_d`; strongly influential and confounded with compliance and hydrostatic geometry. | Smooth at the one-sided join; inexpensive; unbounded pressure growth. |
| Piecewise | Separates supine and excess-volume elastance with minimal algebraic complexity. | One ratio `r`; slope discontinuity can complicate derivative-based inference and parameter estimation. | Value continuous but intentionally not slope continuous; finite responses under tested scenarios. |
| Exponential | Smooth convex stiffening with a volume scale; a flexible candidate for progressive resistance to filling. | One scale `s`; scale and compliance can trade off over a limited observed range. | Value/slope continuous; `expm1` improves near-zero evaluation; an explicit numerical-domain error at `x/s>700` prevents silent saturation. |
| Arctan/tan | Smooth accelerating stiffening over a declared finite excess-volume domain. | One maximum-excess parameter `M`; domain is an additional structural assumption and may be difficult to identify. | Value/slope continuous on the open domain; explicit failure at `x≥M` prevents silent extrapolation. |

Computational cost is dominated by ODE integration and is similar across these scalar algebraic laws; no rigorous runtime ranking is claimed. Conservation is shared by construction and therefore cannot discriminate among them.

## Results at 60°

| Law | Mathematical status | Sustained HR rise (bpm) | Sustained MAP (mmHg) | CO reduction (%) | Final lower-limb volume (mL) |
|---|---:|---:|---:|---:|---:|
| Quadratic | PASS | 12.5382 | 103.945 | 17.0814 | 881.189 |
| Linear | PASS | 13.6000 | 63.1150 | 52.6616 | 1181.08 |
| Piecewise | PASS | 13.5822 | 95.6946 | 25.0461 | 955.143 |
| Exponential | PASS | 10.6086 | 106.170 | 13.1997 | 818.041 |
| Arctan | PASS | 13.5998 | 86.3280 | 32.9641 | 958.985 |

## Results at 70°

| Law | Mathematical status | Sustained HR rise (bpm) | Sustained MAP (mmHg) | CO reduction (%) | Final lower-limb volume (mL) | Final dependent-lumen pressure (mmHg) |
|---|---:|---:|---:|---:|---:|---:|
| Quadratic | PASS | 13.2981 | 102.253 | 19.8157 | 896.258 | 42.1014 |
| Linear | PASS | 13.6000 | 52.8378 | 61.9868 | 1226.02 | 38.8206 |
| Piecewise | PASS | 13.5994 | 89.7407 | 30.6403 | 983.330 | 41.1646 |
| Exponential | PASS | 11.4698 | 106.302 | 14.5538 | 825.972 | 42.6876 |
| Arctan | PASS | 13.6000 | 81.5753 | 37.5462 | 969.677 | 40.6124 |

All initial RHS norms are zero and volume drifts are approximately `10−12 mL`, well inside the mathematical gates. Nevertheless, the 70° MAP range is 52.84–106.30 mmHg and CO-reduction range is 14.55–61.99%. This large structural spread demonstrates that calibration agreement from one form is not robust structural evidence. Dependent-lumen pressure is reported separately from constitutive compartment pressure to avoid conflating pressure definitions.

## Decision: no selection

`selected_law` remains `null` in both machine-readable experiments. Linear, piecewise, exponential, and arctan are retained as explicit hypotheses; quadratic remains the legacy default solely to preserve the Stage 1.3 baseline. No alternative is promoted because it yields a preferred HR/CO/SV value. Discriminating evidence must include regional dependent pressure–volume or volume–time observations not used to fit the law, with pressure semantics and an evaluation split specified prospectively.

## Dynamic architecture comparison

The additional mechanisms were tested by isolated activation and coupling tests rather than ranked against calibration bands:

- Cardiopulmonary feedback must change vascular sympathetic target independently of the arterial target while retaining equilibrium and conservation.
- Catecholamine activation must alter HR, contractility, and systemic arterial resistances independently of baroreflex state.
- Dynamic outflow must respond to CVP through the `max` relation without converting CFI into volumetric CBF.
- Dynamic CO₂/ventilation must preserve rest equilibrium, respond to ventilation/exertion, and reject simultaneous declared ETCO₂ and dynamic drivers.
- Supply–demand PEM must gate load by delivery/demand deficit while leaving the legacy delay and symptom mapping phenomenological.

These are necessary implementation/directional checks, not comparative clinical validation. No dynamic candidate is enabled by default or assigned universally to POTS, hEDS, ME/CFS, or Long COVID.

## Preserved historical comparisons

The Stage 1.3 rejected linear combined proposal, historical hEDS grid failures, calibration misses, and narrow margins remain unchanged at their original paths. The new linear-law experiment is a Stage 1.4 matched-constitutive scenario; it does not erase or rewrite those historical records. More passing mathematical tests do not resolve structural uncertainty.
