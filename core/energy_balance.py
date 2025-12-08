"""Energy balance helper functions for the solar car simulation.

Provides functions to compute power required by different effects and
solar input given irradiance and panel properties.
"""

import math
from config import config


def calc_air_drag_power(speed_m_s: float) -> float:
    """Calculate aerodynamic drag power (W) at given speed.

    P = 0.5 * rho * Cd * A * v^3
    """
    cfg = config.get_config()
    return 0.5 * cfg["air_density_kg_m3"] * cfg["drag_coefficient"] * cfg["frontal_area_m2"] * speed_m_s ** 3


def calc_rolling_resistance_power(speed_m_s: float) -> float:
    """Calculate rolling resistance power (W) at given speed.

    P = Crr * m * g * v
    """
    g = 9.80665
    cfg = config.get_config()
    return cfg["rolling_resistance"] * cfg["vehicle_mass_kg"] * g * speed_m_s


def calc_slope_power(speed_m_s: float, slope_rad: float) -> float:
    """Calculate power (W) to climb a slope of angle slope_rad at speed v.

    P = m * g * v * sin(slope)
    """
    g = 9.80665
    cfg = config.get_config()
    return cfg["vehicle_mass_kg"] * g * speed_m_s * math.sin(slope_rad)

def calc_acceleration_power(speed_m_s: float, acceleration_m_s2: float) -> float:
    """Calculate power (W) to accelerate at acceleration a.

    P = m * a * v
    """
    
    cfg = config.get_config()
    return cfg["vehicle_mass_kg"] * acceleration_m_s2 * speed_m_s


def calc_total_consumption(speed_m_s: float, slope_rad: float, acceleration_m_s2: float) -> float:
    """Estimate total propulsion + auxiliaries power draw (W).

    This function sums aerodynamic drag, rolling resistance, slope
    contributions, acceleration and divides by drivetrain efficiency.
    """
    cfg = config.get_config()
    
    air = calc_air_drag_power(speed_m_s)
    roll = calc_rolling_resistance_power(speed_m_s)
    slope = calc_slope_power(speed_m_s, slope_rad)
    accel = calc_acceleration_power(speed_m_s, acceleration_m_s2)
    
    # Apply wind effects if enabled
    if cfg.get("enable_wind_effects", False):
        wind_speed = cfg["wind_speed_ms"]
        wind_direction_rad = math.radians(cfg["wind_direction_deg"])
        # Simplified wind effect on air resistance
        relative_speed = speed_m_s - (wind_speed * math.cos(wind_direction_rad))
        air = calc_air_drag_power(relative_speed)

    propulsion = air + roll + slope + accel

    # Account for drivetrain losses
    propulsion_electrical = propulsion / cfg["drivetrain_efficiency"]

    total = propulsion_electrical + cfg["auxiliary_power_w"]
    return total

def calc_solar_input(irradiance_w_m2: float) -> float:
    """Solar power input (W) from panels at given irradiance.

    Accounts for panel area and efficiency.
    """
    cfg = config.get_config()
    base_power = irradiance_w_m2 * cfg["panel_area_m2"] * cfg["panel_efficiency"]
    
    if cfg.get("enable_thermal_model", False):
        # Apply temperature effects if thermal model is enabled
        temp_diff = cfg["ambient_temperature_c"] - 25  # Difference from standard test conditions
        temp_loss = temp_diff * cfg["panel_temperature_coefficient"]
        base_power *= (1 + temp_loss)
    
    return base_power