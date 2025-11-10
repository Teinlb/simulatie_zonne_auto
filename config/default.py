"""Default configuration values for the solar car simulation."""
from typing import Dict, Any, Final

DEFAULT_CONFIG: Final[Dict[str, Any]] = {
    # Simulation parameters
    "time_step_s": 1.0,
    "max_simulation_time_h": 24.0,
    
    # Vehicle parameters
    "vehicle_mass_kg": 2238.0,
    "frontal_area_m2": 1.0,
    "drag_coefficient": 0.57,
    "rolling_resistance": 0.025,
    
    # Environment parameters
    "air_density_kg_m3": 1.225,
    "slope_deg": 0.0,
    "solar_irradiance_w_m2": 1000.0,
    "ambient_temperature_c": 25.0,
    "wind_speed_ms": 0.0,
    "wind_direction_deg": 0.0,
    
    # Battery parameters
    "battery_capacity_wh": 85000.0,
    "battery_efficiency": 0.95,
    "battery_discharge_limit_pct": 0.05,
    "initial_charge_pct": 100.0,
    
    # Solar panel parameters
    "panel_area_m2": 0.0,
    "panel_efficiency": 0.22,
    "panel_temperature_coefficient": -0.004,  # Efficiency loss per degree C above 25°C
    
    # Drive parameters
    "target_speed_kmh": 100.0,
    "auxiliary_power_w": 100.0,
    "drivetrain_efficiency": 0.9,
    
    # Advanced options
    "regenerative_braking_efficiency": 0.7,
    "enable_thermal_model": False,
    "enable_wind_effects": False,
}