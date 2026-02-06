# -*- coding: utf-8 -*-
"""
CFD y+ calculator module.
Provides y+ calculation methods and result data structures.
"""

from dataclasses import dataclass
from typing import Dict, Any
from datetime import datetime
import math

from .constants import (
    CalculationMethod,
    FlowRegime,
    get_flow_regime,
    get_regime_description,
)


@dataclass
class CalculationResult:
    """Data class for y+ calculation result."""

    y_plus: float
    method: CalculationMethod
    flow_regime: FlowRegime
    regime_description: str
    input_params: Dict[str, Any]
    timestamp: str

    def to_dict(self) -> Dict[str, Any]:
        """Convert result to dictionary."""
        return {
            "y_plus": self.y_plus,
            "method": self.method.value,
            "flow_regime": self.flow_regime.value,
            "regime_description": self.regime_description,
            "input_params": self.input_params,
            "timestamp": self.timestamp,
        }


@dataclass
class BatchResult:
    """Data class for batch calculation results."""

    results: list[CalculationResult]
    calculation_time: float  # seconds
    timestamp: str

    def to_dict(self) -> Dict[str, Any]:
        """Convert batch result to dictionary."""
        return {
            "results": [r.to_dict() for r in self.results],
            "calculation_time": self.calculation_time,
            "timestamp": self.timestamp,
        }


class YPlusCalculator:
    """Calculator for y+ values in CFD simulations."""

    @staticmethod
    def calculate_method_1(y: float, u_star: float, nu: float) -> float:
        """
        Calculate y+ using Method 1: y+ = (y * u*) / ν

        Parameters
        ----------
        y : float
            Wall distance (m)
        u_star : float
            Friction velocity (m/s)
        nu : float
            Kinematic viscosity (m²/s)

        Returns
        -------
        float
            Y+ value

        Raises
        ------
        ValueError
            If any parameter is invalid
        """
        if nu <= 0:
            raise ValueError("Kinematic viscosity (nu) must be positive")
        if y < 0:
            raise ValueError("Wall distance (y) cannot be negative")
        if u_star < 0:
            raise ValueError("Friction velocity (u_star) cannot be negative")

        y_plus = (y * u_star) / nu
        return y_plus

    @staticmethod
    def calculate_method_2(
        y: float,
        rho: float,
        tau_w: float,
        mu: float,
    ) -> float:
        """
        Calculate y+ using Method 2: y+ = sqrt(ρ * τ_w * y) / μ

        Parameters
        ----------
        y : float
            Wall distance (m)
        rho : float
            Fluid density (kg/m³)
        tau_w : float
            Wall shear stress (Pa)
        mu : float
            Dynamic viscosity (Pa·s)

        Returns
        -------
        float
            Y+ value

        Raises
        ------
        ValueError
            If any parameter is invalid
        """
        if mu <= 0:
            raise ValueError("Dynamic viscosity (mu) must be positive")
        if y < 0:
            raise ValueError("Wall distance (y) cannot be negative")
        if rho <= 0:
            raise ValueError("Density (rho) must be positive")
        if tau_w < 0:
            raise ValueError("Wall shear stress (tau_w) cannot be negative")

        u_star = math.sqrt(abs(tau_w) / rho)
        nu = mu / rho
        y_plus = (y * u_star) / nu
        return y_plus

    @staticmethod
    def calculate_from_friction_data(
        y: float,
        u_inf: float,
        c_f: float,
        mu: float,
        rho: float,
    ) -> float:
        """
        Calculate y+ from free stream velocity and skin friction coefficient.
        Derives: τ_w = (ρ * u_inf²) * c_f / 2
                 u* = sqrt(τ_w / ρ)
                 y+ = (y * u*) / ν

        Parameters
        ----------
        y : float
            Wall distance (m)
        u_inf : float
            Free stream velocity (m/s)
        c_f : float
            Skin friction coefficient (dimensionless)
        mu : float
            Dynamic viscosity (Pa·s)
        rho : float
            Density (kg/m³)

        Returns
        -------
        float
            Y+ value

        Raises
        ------
        ValueError
            If any parameter is invalid
        """
        if rho <= 0:
            raise ValueError("Density (rho) must be positive")
        if mu <= 0:
            raise ValueError("Dynamic viscosity (mu) must be positive")
        if y < 0:
            raise ValueError("Wall distance (y) cannot be negative")
        if c_f < 0:
            raise ValueError("Skin friction coefficient (c_f) cannot be negative")
        if u_inf < 0:
            raise ValueError("Free stream velocity (u_inf) cannot be negative")

        # Calculate wall shear stress
        tau_w = (rho * u_inf**2) * c_f / 2

        # Use method 2
        return YPlusCalculator.calculate_method_2(y, rho, tau_w, mu)

    def calculate(
        self,
        method: CalculationMethod,
        y: float,
        **kwargs,
    ) -> CalculationResult:
        """
        Calculate y+ using specified method.

        Parameters
        ----------
        method : CalculationMethod
            Calculation method to use
        y : float
            Wall distance (m)
        **kwargs
            Method-specific parameters

        Returns
        -------
        CalculationResult
            Calculation result with y+ value and flow regime

        Raises
        ------
        ValueError
            If parameters are invalid
        """
        if method == CalculationMethod.METHOD_1:
            u_star = kwargs.get("u_star")
            nu = kwargs.get("nu")

            if u_star is None or nu is None:
                raise ValueError("Method 1 requires: y, u_star, nu")

            y_plus = self.calculate_method_1(y, u_star, nu)
            input_params = {"y": y, "u_star": u_star, "nu": nu}

        elif method == CalculationMethod.METHOD_2:
            rho = kwargs.get("rho")
            tau_w = kwargs.get("tau_w")
            mu = kwargs.get("mu")

            if rho is None or tau_w is None or mu is None:
                raise ValueError("Method 2 requires: y, rho, tau_w, mu")

            y_plus = self.calculate_method_2(y, rho, tau_w, mu)
            input_params = {"y": y, "rho": rho, "tau_w": tau_w, "mu": mu}

        else:
            raise ValueError(f"Unknown calculation method: {method}")

        # Determine flow regime
        regime = get_flow_regime(y_plus)
        regime_desc = get_regime_description(regime)

        # Create result
        result = CalculationResult(
            y_plus=y_plus,
            method=method,
            flow_regime=regime,
            regime_description=regime_desc,
            input_params=input_params,
            timestamp=datetime.now().isoformat(),
        )

        return result

    def batch_calculate(
        self,
        method: CalculationMethod,
        y_values: list[float],
        **kwargs,
    ) -> BatchResult:
        """
        Calculate y+ for multiple wall distances.

        Parameters
        ----------
        method : CalculationMethod
            Calculation method to use
        y_values : list[float]
            List of wall distances (m)
        **kwargs
            Method-specific parameters (constant for all values)

        Returns
        -------
        BatchResult
            Batch calculation results

        Raises
        ------
        ValueError
            If parameters are invalid
        """
        import time

        start_time = time.time()
        results = []

        for y in y_values:
            try:
                result = self.calculate(method, y, **kwargs)
                results.append(result)
            except ValueError as e:
                print(f"Error calculating y+ for y={y}: {e}")
                continue

        elapsed_time = time.time() - start_time

        batch_result = BatchResult(
            results=results,
            calculation_time=elapsed_time,
            timestamp=datetime.now().isoformat(),
        )

        return batch_result
