"""Parameter validation for the API endpoints."""
from typing import Dict, Any
from config.validation import validate_config

def validate_simulation_params(params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate simulation-specific parameters.
    This is a subset of the configuration validation focused on commonly changed parameters.
    """
    ALLOWED_SIMULATION_PARAMS = {
        "target_speed_kmh",
        "slope_deg",
        "initial_charge_pct",
        "solar_irradiance_w_m2",
        "ambient_temperature_c",
        "wind_speed_ms",
        "wind_direction_deg"
    }
    
    # Filter out parameters that aren't allowed to be changed during simulation
    filtered_params = {k: v for k, v in params.items() if k in ALLOWED_SIMULATION_PARAMS}
    
    if not filtered_params:
        raise ValueError("No valid simulation parameters provided")
        
    # Use the main config validation
    return validate_config(filtered_params)