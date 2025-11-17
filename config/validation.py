"""Configuration validation for the solar car simulation."""
from typing import Dict, Any, Tuple

def validate_config(params: Dict[str, Any]) -> Dict[str, Any]:
    """Validate configuration parameters and return cleaned parameters."""
    validated = {}
    
    for key, value in params.items():
        if key not in VALIDATION_RULES:
            raise ValueError(f"Unknown parameter: {key}")
            
        validator, error_msg = VALIDATION_RULES[key]
        if not validator(value):
            raise ValueError(f"Invalid value for {key}: {error_msg}")
            
        validated[key] = value
        
    return validated

def validate_range(min_val: float, max_val: float):
    """Create a validator function for a numeric range."""
    return lambda x: isinstance(x, (int, float)) and min_val <= float(x) <= max_val

def validate_positive():
    """Create a validator function for positive numbers."""
    return lambda x: isinstance(x, (int, float)) and float(x) > 0

def validate_percentage():
    """Create a validator function for percentage values (0-100)."""
    return lambda x: isinstance(x, (int, float)) and 0 <= float(x) <= 100

def validate_boolean():
    """Create a validator function for boolean values."""
    return lambda x: isinstance(x, bool)

# Validation rules for each parameter
VALIDATION_RULES: Dict[str, Tuple[callable, str]] = {
    # Simulation parameters
    "time_step_s": (validate_range(0.1, 10.0), "Must be between 0.1 and 10.0 seconds"),
    "max_simulation_time_h": (validate_range(1, 168), "Must be between 1 and 168 hours"),
    
    # Vehicle parameters
    "vehicle_mass_kg": (validate_range(100, 5000), "Must be between 500 and 5000 kg"),
    "frontal_area_m2": (validate_range(0.5, 5.0), "Must be between 0.5 and 5.0 m²"),
    "drag_coefficient": (validate_range(0.1, 1.0), "Must be between 0.1 and 1.0"),
    "rolling_resistance": (validate_range(0.001, 0.1), "Must be between 0.001 and 0.1"),
    
    # Environment parameters
    "air_density_kg_m3": (validate_range(0.9, 1.4), "Must be between 0.9 and 1.4 kg/m³"),
    "slope_deg": (validate_range(-45, 45), "Must be between -45 and 45 degrees"),
    "solar_irradiance_w_m2": (validate_range(0, 1500), "Must be between 0 and 1500 W/m²"),
    "ambient_temperature_c": (validate_range(-20, 50), "Must be between -20 and 50°C"),
    "wind_speed_ms": (validate_range(0, 30), "Must be between 0 and 30 m/s"),
    "wind_direction_deg": (validate_range(0, 360), "Must be between 0 and 360 degrees"),
    
    # Battery parameters
    "battery_capacity_wh": (validate_positive(), "Must be positive"),
    "battery_efficiency": (validate_range(0.5, 1.0), "Must be between 0.5 and 1.0"),
    "battery_discharge_limit_pct": (validate_range(0, 30), "Must be between 0 and 30%"),
    "initial_charge_pct": (validate_percentage(), "Must be between 0 and 100%"),
    
    # Solar panel parameters
    "panel_area_m2": (validate_range(0, 10), "Must be between 0 and 10 m²"),
    "panel_efficiency": (validate_range(0.1, 0.4), "Must be between 0.1 and 0.4"),
    "panel_temperature_coefficient": (validate_range(-0.01, 0), "Must be between -0.01 and 0"),
    
    # Drive parameters
    "target_speed_kmh": (validate_range(0, 200), "Must be between 0 and 200 km/h"),
    "auxiliary_power_w": (validate_range(0, 5000), "Must be between 0 and 5000 W"),
    "drivetrain_efficiency": (validate_range(0.5, 1.0), "Must be between 0.5 and 1.0"),
    
    # Advanced options
    "regenerative_braking_efficiency": (validate_range(0, 1.0), "Must be between 0 and 1.0"),
    "enable_thermal_model": (validate_boolean(), "Must be true or false"),
    "enable_wind_effects": (validate_boolean(), "Must be true or false"),
}