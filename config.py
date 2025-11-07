"""Simulation configuration and physical constants.

All tunable parameters for the solar car simulation are defined here.
Avoid changing values elsewhere in the code.
"""

from typing import Final

# Simulation time step (s)
DT: Final[float] = 1.0

# Vehicle and environment
VEHICLE_MASS_KG: Final[float] = 2238.0  # low mass for efficient solar car
FRONTAL_AREA_M2: Final[float] = 1.0
DRAG_COEFF: Final[float] = 0.57
ROLLING_RESISTANCE_COEFF: Final[float] = 0.025
AIR_DENSITY_KG_M3: Final[float] = 1.225
SLOPE_RAD: Final[float] = 0.0  # flat road by default

# Battery and energy
BATTERY_CAPACITY_WH: Final[float] = 85000.0  # usable energy in Wh
BATTERY_EFFICIENCY: Final[float] = 0.95
BATTERY_DISCHARGE_LIMIT_WH: Final[float] = 0.05 * BATTERY_CAPACITY_WH  # stop when this low

# Solar panels
SOLAR_IRRADIANCE_W_M2: Final[float] = 1000.0  # typical peak sun
PANEL_AREA_M2: Final[float] = 0 # normal car
PANEL_EFFICIENCY: Final[float] = 0.22

# Power consumption defaults
AUXILIARY_POWER_W: Final[float] = 100.0  # electronics, HVAC, etc.
DRIVETRAIN_EFFICIENCY: Final[float] = 0.9

# Target speed for simulation (m/s)
CRUISE_SPEED_M_S: Final[float] = 100 / 3.6  # ~72 km/h

# Logging and result settings
MAX_SIMULATION_TIME_S: Final[float] = 24 * 3600  # 24 hours cap


def as_dict() -> dict:
    """Return a dictionary view of key parameters (useful for reporting)."""
    return {
        "dt": DT,
        "vehicle_mass_kg": VEHICLE_MASS_KG,
        "frontal_area_m2": FRONTAL_AREA_M2,
        "drag_coefficient": DRAG_COEFF,
        "rolling_resistance_coefficient": ROLLING_RESISTANCE_COEFF,
        "air_density_kg_m3": AIR_DENSITY_KG_M3,
        "slope_rad": SLOPE_RAD,
        "battery_capacity_wh": BATTERY_CAPACITY_WH,
        "battery_efficiency": BATTERY_EFFICIENCY,
        "solar_irradiance_w_m2": SOLAR_IRRADIANCE_W_M2,
        "panel_area_m2": PANEL_AREA_M2,
        "panel_efficiency": PANEL_EFFICIENCY,
        "auxiliary_power_w": AUXILIARY_POWER_W,
        "cruise_speed_m_s": CRUISE_SPEED_M_S,
    }
