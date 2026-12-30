"""Literature-grounded disease models using OCPE semantic infrastructure."""

__version__ = "0.5.0"
OCPE_COMMIT = "3f04b6f85566fbd4faa2fd8c0e8bdfe52750235d"

from .models.shared.architecture import Stage14Architecture  # noqa: E402
from .models.shared.model import (  # noqa: E402
    ComputationalPatient,
    ModelParameters,
    ProtocolSegment,
    RespiratoryProtocolSegment,
    SimulationResult,
)

__all__ = [
    "ComputationalPatient",
    "ModelParameters",
    "ProtocolSegment",
    "RespiratoryProtocolSegment",
    "SimulationResult",
    "Stage14Architecture",
]
