"""Parameter validation for the API endpoints."""
from typing import Dict, Any
from config.validation import validate_config

def validate_simulation_params(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate and convert JSON parameters for simulation.
    
    Converts JSON request parameters (which may be strings or numbers) to appropriate types,
    then validates them against config rules.
    
    Args:
        params: Dictionary of parameters from JSON request (from request.get_json()).
        
    Returns:
        Dictionary of validated and converted parameters.
        
    Raises:
        ValueError: If parameters fail validation or cannot be converted.
    """
    converted = {}
    
    # Convert numeric parameters from JSON (which may be strings)
    numeric_params = {
        "time_step_s", "max_simulation_time_h", "vehicle_mass_kg", "frontal_area_m2",
        "drag_coefficient", "rolling_resistance", "air_density_kg_m3", "slope_deg",
        "solar_irradiance_w_m2", "ambient_temperature_c", "wind_speed_ms",
        "battery_capacity_wh", "panel_area_m2", "panel_efficiency",
        "initial_charge_pct", "target_speed_kmh"
    }
    
    for key, value in params.items():
        if key in numeric_params and value is not None:
            try:
                converted[key] = float(value)
            except (ValueError, TypeError):
                raise ValueError(f"Parameter '{key}' must be a number, got: {value}")
        else:
            converted[key] = value
    
    # Use the main config validation
    return validate_config(converted)