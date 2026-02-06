# -*- coding: utf-8 -*-
"""
Constants and configuration for CFD y+ calculator.
"""

from enum import Enum


class FlowRegime(Enum):
    """Flow regime classification based on y+ value."""

    VISCOUS = "Viscous Layer"
    BUFFER = "Buffer Layer"
    TURBULENT = "Turbulent Layer"
    UNDEFINED = "Undefined"


class YPlusRange:
    """Y+ range thresholds for flow regime classification."""

    VISCOUS_MAX = 1.0  # y+ < 1
    BUFFER_MIN = 1.0  # 1 <= y+
    BUFFER_MAX = 30.0  # y+ <= 30
    TURBULENT_MIN = 30.0  # y+ > 30
    # Wall-resolved LES / DNS threshold
    WALLRESOLVED_MAX = 0.1


class CalculationMethod(Enum):
    """Y+ calculation methods available."""

    METHOD_1 = "method_1"  # y+ = (y * u*) / nu
    METHOD_2 = "method_2"  # y+ = sqrt(rho * tau_w * y) / mu


class CalculationParams:
    """Parameter names and descriptions."""

    # Method 1 parameters
    Y_DISTANCE = "y"  # Wall distance (m)
    FRICTION_VELOCITY = "u_star"  # Friction velocity (m/s)
    KINEMATIC_VISCOSITY = "nu"  # Kinematic viscosity (m²/s)

    # Method 2 parameters
    DENSITY = "rho"  # Density (kg/m³)
    DYNAMIC_VISCOSITY = "mu"  # Dynamic viscosity (Pa·s)
    WALL_SHEAR_STRESS = "tau_w"  # Wall shear stress (Pa)
    FREE_STREAM_VELOCITY = "u_inf"  # Free stream velocity (m/s)
    SKIN_FRICTION = "c_f"  # Skin friction coefficient

    # Derived parameter
    Y_PLUS = "y_plus"  # Y+ value (dimensionless)


class UnitSystem(Enum):
    """Unit systems supported."""

    SI = "SI"  # Meters, kg/m³, Pa·s, etc.
    IMPERIAL = "Imperial"  # Feet, lb/ft³, lb/(ft·s), etc.


# Default configuration
DEFAULT_CONFIG = {
    "unit_system": UnitSystem.SI,
    "precision": 6,  # Decimal places for results
    "max_history": 10,  # Maximum history records
}


def get_flow_regime(y_plus: float) -> FlowRegime:
    """
    Classify flow regime based on y+ value.

    Parameters
    ----------
    y_plus : float
        Y+ value (dimensionless)

    Returns
    -------
    FlowRegime
        Flow regime classification
    """
    if y_plus < 0:
        return FlowRegime.UNDEFINED
    elif y_plus <= YPlusRange.VISCOUS_MAX:
        return FlowRegime.VISCOUS
    elif y_plus <= YPlusRange.BUFFER_MAX:
        return FlowRegime.BUFFER
    else:
        return FlowRegime.TURBULENT


def get_regime_description(regime: FlowRegime) -> str:
    """
    Get detailed description of flow regime.

    Parameters
    ----------
    regime : FlowRegime
        Flow regime

    Returns
    -------
    str
        Detailed description
    """
    descriptions = {
        FlowRegime.VISCOUS: "Viscous layer where viscous effects dominate. Grid refinement required for accurate wall shear stress prediction.",
        FlowRegime.BUFFER: "Buffer layer with mixed viscous-turbulent effects. Transition zone for wall-bounded flows.",
        FlowRegime.TURBULENT: "Turbulent layer where inertial forces dominate. Wall effects diminished.",
        FlowRegime.UNDEFINED: "Invalid y+ value.",
    }
    return descriptions.get(regime, "Unknown regime")
