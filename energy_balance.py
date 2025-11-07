"""Energy balance helper functions for the solar car simulation.

Provides functions to compute power required by different effects and
solar input given irradiance and panel properties.
"""
from typing import Final
import math

import config


def calc_air_drag_power(speed_m_s: float) -> float:
    """Calculate aerodynamic drag power (W) at given speed.

    P = 0.5 * rho * Cd * A * v^3
    """
    return 0.5 * config.AIR_DENSITY_KG_M3 * config.DRAG_COEFF * config.FRONTAL_AREA_M2 * speed_m_s ** 3


def calc_rolling_resistance_power(speed_m_s: float) -> float:
    """Calculate rolling resistance power (W) at given speed.

    P = Crr * m * g * v
    """
    g = 9.80665
    return config.ROLLING_RESISTANCE_COEFF * config.VEHICLE_MASS_KG * g * speed_m_s


def calc_slope_power(speed_m_s: float, slope_rad: float) -> float:
    """Power (W) to climb a slope of angle slope_rad at speed v.

    P = m * g * v * sin(slope)
    """
    g = 9.80665
    return config.VEHICLE_MASS_KG * g * speed_m_s * math.sin(slope_rad)


def calc_solar_input(irradiance_w_m2: float) -> float:
    """Solar power input (W) from panels at given irradiance.

    Accounts for panel area and efficiency.
    """
    return irradiance_w_m2 * config.PANEL_AREA_M2 * config.PANEL_EFFICIENCY


def calc_total_consumption(speed_m_s: float, slope_rad: float) -> float:
    """Estimate total propulsion + auxiliaries power draw (W).

    This function sums aerodynamic drag, rolling resistance, slope
    contributions and divides by drivetrain efficiency.
    """
    air = calc_air_drag_power(speed_m_s)
    roll = calc_rolling_resistance_power(speed_m_s)
    slope = calc_slope_power(speed_m_s, slope_rad)
    print(f"air {air}")
    print(f"roll {roll}")
    print(f"slope {slope}")

    propulsion = air + roll + slope
    print(f"propulsion {propulsion}")

    print(f"air% {air/propulsion*100 if propulsion>0 else 0}")
    print(f"roll% {roll/propulsion*100 if propulsion>0 else 0}")

    # account for drivetrain losses
    propulsion_electrical = propulsion / config.DRIVETRAIN_EFFICIENCY

    total = propulsion_electrical + config.AUXILIARY_POWER_W
    return total
