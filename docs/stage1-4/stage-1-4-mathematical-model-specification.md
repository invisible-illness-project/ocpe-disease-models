# Stage 1.4 mathematical model specification

## Conventions and compatibility

Time is seconds, volumes mL, pressures mmHg, internal flows mL/s, HR beats/min, and exported cardiac output L/min. `Stage14Architecture()` preserves the Stage 1.3 equations, state order, outputs, and legacy configuration hashes. Non-default structures append state/output names and include the architecture in the configuration hash. All new numerical defaults below are assumed computational operating points.

Let dependent compartment `i ∈ {s,l}` have stressed volume `V_i`, compliance `C_i`, blood-volume factor `f_bv`, and supine pressure `P_i0`. Define the one-sided excess volume and matched supine pressure:

```text
x_i = max(0, V_i − P_i0 C_i f_bv)                         [mL]
P0_i = V_i/C_i evaluated at the matched supine volume     [mmHg]
```

At or below supine volume every law is `P_i = V_i/C_i`, so initial conditions and volume accounting are unchanged. Above it:

| Registry | Law for `x=x_i>0` | Smoothness/domain | Extra assumed parameter |
|---|---|---|---|
| `EQ-VASC-002` | `P=P0+x/C` (equivalently `V/C` throughout) | Linear; no dependent stiffening | none |
| legacy `EQ-CV-002` | `P=P0+x/C+k_d x²` (equivalently `V/C+k_d x²`) | Value/slope continuous at `x=0`; monotone for `k_d≥0` | existing `k_d` [mmHg/mL²] |
| `EQ-VASC-003` | `P=P0+(r/C)x` | Value continuous, deliberate elastance jump from `1/C` to `r/C` | `r=2.0` [dimensionless] |
| `EQ-VASC-004` | `P=P0+(s/C)(exp(x/s)−1)` | Value/slope continuous; convex; `expm1` implementation | `s=100.0` [mL] |
| `EQ-VASC-005` | `P=P0+(2M/(πC))tan(πx/(2M))` | Value/slope continuous; explicit domain `0≤x<M`; pressure diverges at boundary | `M=500.0` [mL] |

The arctan option raises `FloatingPointError` at or beyond its domain rather than silently clipping. The exponential option likewise raises `FloatingPointError` when `x/s>700`, its explicit floating-point evaluation guard, rather than saturating the exponent. These laws affect pressure/flow constitutive relations, not the volume balance. For all five compartments:

```text
dVa/dt = Qco − Qs,a − Ql,a − Qo,a
dVc/dt = Qs,v + Ql,v + Qo,v − Qco
dVs/dt = Qs,a − Qs,v
dVl/dt = Ql,a − Ql,v
dVo/dt = Qo,a − Qo,v
Σ dV/dt = 0
```

Flows, hydrostatic corrections, muscle pump, cardiac output, and nonnegative-gradient boundary choices remain as specified in `docs/architecture.md` and `EQ-CV-001..005`, `EQ-ORT-001`, and `EQ-MP-001..002`.

## Optional cardiopulmonary feedback (`EQ-AUT-004`)

When enabled, one normalized state `b` is appended with `b(0)=0.5`:

```text
z = clip((Pcv_set − Pc)/Pcv_scale, −40, 40)
b_target = 1/(1+exp(−z))
db/dt = (b_target−b)/τ_cv
S_v,target = clip(B_target + g_cv (b−0.5), 0, 1)
```

`B_target` is the legacy arterial-baroreflex target. `Pc` is central venous pressure. Parameters are `Pcv_set=5 mmHg`, `Pcv_scale=1 mmHg`, `g_cv=0.20`, and `τ_cv=15 s`. This candidate modifies vascular sympathetic drive only; it is not a complete cardiopulmonary reflex arc.

## Optional independent catecholamine pathway (`EQ-AUT-005`)

Normalized state `a(0)=0.5`, exertion `e∈[0,1]`, and `u=sin(tilt angle)` give:

```text
a_target = clip(0.5 + g_e e + g_u u, 0, 1)
da/dt = (a_target−a)/τ_a
δ = a−0.5
HR = HR_legacy + g_HR δ
contractility = max(0.2, 1 + g_Esym(S_cardiac−0.5) + g_E δ)
regional arterial resistance multiplier = max(0.2, 1 + g_R δ)
```

Defaults: `τ_a=30 s`, `g_e=0.25`, `g_u=0.25`, `g_HR=10 bpm`, `g_E=0.10`, `g_R=0.10`. The state is dimensionless and is neither a concentration nor measured sympathetic nerve activity. Its target is independent of the arterial-baroreflex target.

## Optional cerebral outflow (`EQ-CBF-004`)

```text
P_brain = max(0, Pa − hydro(H_brain))
P_out = max(P_ICP, Pc + P_offset)
CPP = max(0, P_brain − P_out)
```

Defaults are `P_ICP=5 mmHg`, `P_offset=0 mmHg`. CPP drives the retained bounded autoregulation/CFI equations. Constant ICP is an effective boundary value; no CSF conservation or cerebral venous anatomy is added.

## Optional dynamic CO₂ and ventilation (`EQ-RESP-001..002`)

States are `C` (`arterial_co2_proxy_mmHg`, initial 40 mmHg) and `A` (`alveolar_ventilation_ml_s`, initial 59.4166667 mL/s):

```text
V̇CO2 = V̇CO2_rest (1 + g_prod e)                  [mL/s]
V̇elim = A C/P_gas                                [mL/s]
dC/dt = (V̇CO2 − V̇elim)/K_CO2                    [mmHg/s]
A_target = A_rest w (1 + g_vent e)
           + g_chemo max(0, C−C_set)              [mL/s]
dA/dt = (A_target−A)/τ_vent                       [mL/s²]
```

Defaults: `K_CO2=10 mL/mmHg`, `V̇CO2_rest=200/60 mL/s`, `g_prod=3`, `A_rest=200×713/(40×60) mL/s`, `g_vent=3`, `τ_vent=30 s`, `g_chemo=2 mL/s/mmHg`, `C_set=40 mmHg`, `P_gas=713 mmHg`. `w` is `RespiratoryProtocolSegment.ventilation_scale`, default 1. At rest with `w=1`, `V̇CO2=V̇elim` and the reduced system is at equilibrium. `C` replaces declared ETCO₂ only as the input to the existing clipped exponential cerebral CO₂ factor. Declaring both drivers is an error; non-unit `w` without dynamic CO₂ is also an error.

## Optional supply–demand PEM gate (`EQ-MET-003`)

Let `Q_ref` be nominal reference cardiac output in mL/s, `E_ref` nominal extraction, `E` current extraction, and `M` current metabolic capacity:

```text
D_O2 = max(D_floor, (Qco/Q_ref)(E/E_ref))          [dimensionless]
D_met = 1 + g_met e                                [dimensionless]
deficit = max(0, D_met − D_O2)                     [dimensionless]
L_target = deficit/M                               [legacy: e/M]
```

Defaults are `g_met=3` and `D_floor=0.05`. The existing first-order load, delayed-stress, thresholded PEM, and asymmetric onset/recovery equations are unchanged. The gate introduces no molecular mechanism and does not identify oxygen consumption.

## Initial, boundary, and numerical requirements

All registered legacy configurations and the fully enabled sixteen-state architecture must start at zero RHS within solver tolerance. Total stressed-volume drift is checked independently of state dimension. Autonomic normalized states must remain in `[0,1]`; CO₂ and ventilation must remain positive; CFI stays within declared bounds. Nonfinite solutions, negative stressed volume beyond tolerance, invalid parameters, and arctan domain violation are failures.

DOP853, protocol sampling, tolerances, and maximum steps remain configurable. Passing an equilibrium or conservation test establishes mathematical consistency only. Structural comparisons use prospective gates of initial RHS infinity norm ≤`1e−8`, total stressed-volume drift ≤`1e−5 mL`, and finite outputs; these gates are not physiological selection criteria.
