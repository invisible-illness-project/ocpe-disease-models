"""Opt-in Stage 1.4 structural hypotheses.

The default architecture is the preserved Stage 1.3 model.  These options are
research structures, not validated replacements or patient-specific mechanisms.
They live outside ``ModelParameters`` so legacy parameter and configuration
records remain stable.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, fields

VENOUS_CONSTITUTIVE_LAWS = ("quadratic", "linear", "piecewise", "exponential", "arctan")


@dataclass(frozen=True)
class Stage14Architecture:
    """Selectable structural mechanisms with explicit exploratory defaults.

    Time is seconds, volume is mL, pressure is mmHg and gas flow is mL/s.
    Every added numerical value is an assumed computational operating point,
    not a measured human constant.  Defaults for disabled mechanisms are
    selected only to make isolated, reproducible structural experiments.
    """

    # Dependent venous pressure-volume constitutive structure.
    venous_constitutive_law: str = "quadratic"
    venous_piecewise_elastance_ratio: float = 2.0
    venous_exponential_volume_scale_ml: float = 100.0
    venous_max_excess_volume_ml: float = 500.0

    # Low-pressure/cardiopulmonary feedback, primarily vascular in this candidate.
    cardiopulmonary_baroreflex: bool = False
    cardiopulmonary_pressure_setpoint_mmHg: float = 5.0
    cardiopulmonary_pressure_scale_mmHg: float = 1.0
    cardiopulmonary_vascular_gain: float = 0.20
    cardiopulmonary_time_constant_s: float = 15.0

    # Independent non-baroreflex catecholamine candidate pathway.
    catecholamine_pathway: bool = False
    catecholamine_time_constant_s: float = 30.0
    catecholamine_exertion_gain: float = 0.25
    catecholamine_postural_gain: float = 0.25
    catecholamine_heart_rate_gain_bpm: float = 10.0
    catecholamine_contractility_gain: float = 0.10
    catecholamine_resistance_gain: float = 0.10

    # Effective cerebral outflow pressure: max(ICP, central venous + offset).
    dynamic_cerebral_outflow: bool = False
    intracranial_pressure_mmHg: float = 5.0
    cerebral_venous_pressure_offset_mmHg: float = 0.0

    # Minimal dynamic CO2 balance; ventilation_scale is an optional protocol input.
    dynamic_co2: bool = False
    co2_capacitance_ml_per_mmHg: float = 10.0
    co2_production_rest_ml_s: float = 200.0 / 60.0
    co2_production_exertion_gain: float = 3.0
    alveolar_ventilation_rest_ml_s: float = 200.0 * 713.0 / (40.0 * 60.0)
    ventilation_exertion_gain: float = 3.0
    ventilation_time_constant_s: float = 30.0
    ventilation_chemoreflex_gain_ml_s_per_mmHg: float = 2.0
    ventilation_setpoint_mmHg: float = 40.0
    respiratory_gas_pressure_mmHg: float = 713.0

    # Supply-demand-gated load; delay and symptom states remain phenomenological.
    supply_demand_pem: bool = False
    metabolic_demand_exertion_gain: float = 3.0
    oxygen_delivery_floor: float = 0.05

    def __post_init__(self) -> None:
        if self.venous_constitutive_law not in VENOUS_CONSTITUTIVE_LAWS:
            raise ValueError(
                f"venous_constitutive_law must be one of {VENOUS_CONSTITUTIVE_LAWS}"
            )
        for field in fields(self):
            value = getattr(self, field.name)
            if isinstance(value, float) and not math.isfinite(value):
                raise ValueError(f"{field.name} must be finite")
        positive = (
            "venous_piecewise_elastance_ratio",
            "venous_exponential_volume_scale_ml",
            "venous_max_excess_volume_ml",
            "cardiopulmonary_pressure_scale_mmHg",
            "cardiopulmonary_time_constant_s",
            "catecholamine_time_constant_s",
            "co2_capacitance_ml_per_mmHg",
            "co2_production_rest_ml_s",
            "alveolar_ventilation_rest_ml_s",
            "ventilation_time_constant_s",
            "respiratory_gas_pressure_mmHg",
            "oxygen_delivery_floor",
        )
        for name in positive:
            if getattr(self, name) <= 0:
                raise ValueError(f"{name} must be positive")
        nonnegative = (
            "cardiopulmonary_pressure_setpoint_mmHg",
            "cardiopulmonary_vascular_gain",
            "catecholamine_exertion_gain",
            "catecholamine_postural_gain",
            "catecholamine_heart_rate_gain_bpm",
            "catecholamine_contractility_gain",
            "catecholamine_resistance_gain",
            "intracranial_pressure_mmHg",
            "co2_production_exertion_gain",
            "ventilation_exertion_gain",
            "ventilation_chemoreflex_gain_ml_s_per_mmHg",
            "ventilation_setpoint_mmHg",
            "metabolic_demand_exertion_gain",
        )
        for name in nonnegative:
            if getattr(self, name) < 0:
                raise ValueError(f"{name} must be nonnegative")

    @property
    def is_legacy(self) -> bool:
        """Whether this exact default uses legacy equations and serialization.

        A changed but currently dormant option is still serialized and hashed so
        the complete requested configuration remains reproducible.
        """
        return self == Stage14Architecture()

    @property
    def state_names(self) -> tuple[str, ...]:
        names: list[str] = []
        if self.cardiopulmonary_baroreflex:
            names.append("cardiopulmonary_sympathetic_state")
        if self.catecholamine_pathway:
            names.append("catecholamine_state")
        if self.dynamic_co2:
            names.extend(("arterial_co2_proxy_mmHg", "alveolar_ventilation_ml_s"))
        return tuple(names)
