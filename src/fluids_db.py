# -*- coding: utf-8 -*-
"""
Fluid properties database loader module.
Provides access to predefined fluid properties and custom fluid management.
"""

import json
import os
from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class FluidProperty:
    """Data class for fluid properties."""

    name: str
    symbol: str
    density: float  # kg/m³
    dynamic_viscosity: float  # Pa·s
    kinematic_viscosity: float  # m²/s
    temperature: float  # °C
    unit_system: str = "SI"

    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "name": self.name,
            "symbol": self.symbol,
            "density": self.density,
            "dynamic_viscosity": self.dynamic_viscosity,
            "kinematic_viscosity": self.kinematic_viscosity,
            "temperature": self.temperature,
            "unit_system": self.unit_system,
        }


class FluidDatabase:
    """Fluid properties database manager."""

    def __init__(self):
        """Initialize fluid database."""
        self.fluids: Dict[str, FluidProperty] = {}
        self._load_default_fluids()

    def _load_default_fluids(self) -> None:
        """Load default fluids from JSON file."""
        json_path = os.path.join(os.path.dirname(__file__), "..", "data", "fluids.json")

        if not os.path.exists(json_path):
            # Fallback if file doesn't exist
            self._create_default_fluids()
            return

        try:
            with open(json_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            for fluid_data in data.get("fluids", []):
                fluid = FluidProperty(**fluid_data)
                self.fluids[fluid.symbol] = fluid

        except (json.JSONDecodeError, KeyError) as e:
            print(f"Warning: Failed to load fluids.json: {e}")
            self._create_default_fluids()

    def _create_default_fluids(self) -> None:
        """Create default fluids programmatically."""
        default_fluids = [
            FluidProperty(
                name="Water (20°C)",
                symbol="H2O-20",
                density=998.2,
                dynamic_viscosity=1.002e-3,
                kinematic_viscosity=1.004e-6,
                temperature=20,
            ),
            FluidProperty(
                name="Water (25°C)",
                symbol="H2O-25",
                density=997.0,
                dynamic_viscosity=0.891e-3,
                kinematic_viscosity=0.894e-6,
                temperature=25,
            ),
            FluidProperty(
                name="Air (20°C)",
                symbol="Air-20",
                density=1.204,
                dynamic_viscosity=1.81e-5,
                kinematic_viscosity=1.506e-5,
                temperature=20,
            ),
            FluidProperty(
                name="Air (25°C)",
                symbol="Air-25",
                density=1.184,
                dynamic_viscosity=1.849e-5,
                kinematic_viscosity=1.562e-5,
                temperature=25,
            ),
        ]

        for fluid in default_fluids:
            self.fluids[fluid.symbol] = fluid

    def get_fluid(self, symbol: str) -> Optional[FluidProperty]:
        """Get fluid by symbol."""
        return self.fluids.get(symbol)

    def list_fluids(self) -> List[str]:
        """List all available fluid symbols."""
        return list(self.fluids.keys())

    def list_fluid_names(self) -> List[str]:
        """List all available fluid names."""
        return [f.name for f in self.fluids.values()]

    def get_fluid_by_name(self, name: str) -> Optional[FluidProperty]:
        """Get fluid by name."""
        for fluid in self.fluids.values():
            if fluid.name == name:
                return fluid
        return None

    def add_custom_fluid(self, fluid: FluidProperty) -> None:
        """Add a custom fluid to the database."""
        self.fluids[fluid.symbol] = fluid

    def remove_fluid(self, symbol: str) -> bool:
        """Remove a fluid from the database."""
        if symbol in self.fluids:
            del self.fluids[symbol]
            return True
        return False

    def get_all_fluids(self) -> List[FluidProperty]:
        """Get all fluids in database."""
        return list(self.fluids.values())


# Global database instance
_db_instance: Optional[FluidDatabase] = None


def get_fluid_database() -> FluidDatabase:
    """Get global fluid database instance."""
    global _db_instance
    if _db_instance is None:
        _db_instance = FluidDatabase()
    return _db_instance
