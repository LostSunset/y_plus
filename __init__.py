"""
CFD y+ Calculator package.
"""

__version__ = "1.0.0"
__author__ = "CFD Developer"
__description__ = "CFD y+ Calculator with PySide6 GUI"

from src.calculator import YPlusCalculator, CalculationResult, BatchResult
from src.fluids_db import FluidDatabase, FluidProperty, get_fluid_database
from src.constants import FlowRegime, CalculationMethod, get_flow_regime

__all__ = [
    "YPlusCalculator",
    "CalculationResult",
    "BatchResult",
    "FluidDatabase",
    "FluidProperty",
    "get_fluid_database",
    "FlowRegime",
    "CalculationMethod",
    "get_flow_regime",
]
