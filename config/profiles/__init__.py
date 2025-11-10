"""Configuration profiles for different simulation scenarios."""
from typing import Dict, Any

# Standard road car profile
STANDARD_PROFILE: Dict[str, Any] = {
    "vehicle_mass_kg": 2000.0,
    "frontal_area_m2": 2.2,
    "drag_coefficient": 0.3,
    "panel_area_m2": 0.0,  # No solar panels
    "battery_capacity_wh": 75000.0,
    "target_speed_kmh": 90.0,
}

# Solar race car profile
SOLAR_RACE_PROFILE: Dict[str, Any] = {
    "vehicle_mass_kg": 1500.0,
    "frontal_area_m2": 1.0,
    "drag_coefficient": 0.15,
    "panel_area_m2": 4.0,
    "panel_efficiency": 0.25,
    "battery_capacity_wh": 45000.0,
    "target_speed_kmh": 80.0,
    "enable_thermal_model": True,
    "enable_wind_effects": True,
}

# Performance profile
PERFORMANCE_PROFILE: Dict[str, Any] = {
    "vehicle_mass_kg": 2500.0,
    "frontal_area_m2": 2.5,
    "drag_coefficient": 0.35,
    "battery_capacity_wh": 100000.0,
    "target_speed_kmh": 130.0,
    "auxiliary_power_w": 2000.0,  # Higher power consumption for performance features
    "regenerative_braking_efficiency": 0.8,
}

AVAILABLE_PROFILES = {
    "standard": STANDARD_PROFILE,
    "solar_race": SOLAR_RACE_PROFILE,
    "performance": PERFORMANCE_PROFILE,
}