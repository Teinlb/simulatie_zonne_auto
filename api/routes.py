"""API routes for the solar car simulation."""
from flask import Blueprint, jsonify, request
from config import config
from core import Simulation
from api.validation import validate_simulation_params

api_bp = Blueprint('api', __name__)

@api_bp.route('/config', methods=['GET'])
def get_config():
    """Get current configuration."""
    return jsonify(config.get_config())

@api_bp.route('/config/profiles', methods=['GET'])
def get_profiles():
    """Get available configuration profiles."""
    from config.profiles import AVAILABLE_PROFILES
    return jsonify(list(AVAILABLE_PROFILES.keys()))

@api_bp.route('/config/profile/<name>', methods=['POST'])
def load_profile(name):
    """Load a specific configuration profile."""
    try:
        config.load_profile(name)
        return jsonify({"message": f"Profile {name} loaded successfully", "config": config.get_config()})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@api_bp.route('/config', methods=['PUT'])
def update_config():
    """Update configuration parameters."""
    try:
        params = request.get_json()
        if not params:
            return jsonify({"error": "No parameters provided"}), 400
            
        config.update(params)
        return jsonify({"message": "Configuration updated successfully", "config": config.get_config()})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@api_bp.route('/simulate', methods=['POST'])
def run_simulation():
    """Run simulation with current configuration and optional overrides."""
    try:
        params = request.get_json() or {}
        
        # Validate simulation-specific parameters
        if params:
            params = validate_simulation_params(params)
            config.update(params)
            
        # Create and run simulation
        sim = Simulation()
        results = sim.run()
        
        # Calculate summary statistics
        cfg = config.get_config()
        total_time_h = results.times_s[-1] / 3600 if results.times_s else 0
        total_distance_km = results.total_distance_m / 1000.0
        avg_speed_kmh = total_distance_km / total_time_h if total_time_h > 0 else 0
        final_battery_pct = (results.battery_wh[-1] / cfg["battery_capacity_wh"]) * 100 if results.battery_wh else 0
        avg_consumption_kw = sum(results.consumption_w) / len(results.consumption_w) / 1000 if results.consumption_w else 0
        avg_solar_input_kw = sum(results.solar_w) / len(results.solar_w) / 1000 if results.solar_w else 0

        # Create a more informative and concise response
        results_dict = {
            "summary": {
                "total_distance": {
                    "value": round(total_distance_km, 1),
                    "unit": "km"
                },
                "total_time": {
                    "value": round(total_time_h, 1),
                    "unit": "hours"
                },
                "average_speed": {
                    "value": round(avg_speed_kmh, 1),
                    "unit": "km/h"
                },
                "battery_status": {
                    "initial": round(cfg["initial_charge_pct"], 1),
                    "final": round(final_battery_pct, 1),
                    "unit": "%"
                },
                "power_overview": {
                    "average_consumption": {
                        "value": round(avg_consumption_kw, 2),
                        "unit": "kW"
                    },
                    "average_solar_input": {
                        "value": round(avg_solar_input_kw, 2),
                        "unit": "kW"
                    }
                }
            },
            "simulation_parameters": {
                "speed": {
                    "value": round(cfg["target_speed_kmh"], 1),
                    "unit": "km/h"
                },
                "slope": {
                    "value": round(cfg["slope_deg"], 1),
                    "unit": "degrees"
                },
                "solar_irradiance": {
                    "value": round(cfg["solar_irradiance_w_m2"], 1),
                    "unit": "W/m²"
                }
            }
        }

        # Optionally include detailed time series data if requested
        if request.args.get('include_details') == 'true':
            # Sample the data to reduce size (e.g., every 5 minutes)
            sample_interval = 300  # 5 minutes in seconds
            sample_indices = range(0, len(results.times_s), int(sample_interval / cfg["time_step_s"]))
            
            results_dict["time_series"] = {
                "times_h": [results.times_s[i]/3600 for i in sample_indices],
                "distances_km": [results.distance_m[i]/1000 for i in sample_indices],
                "battery_pct": [results.battery_wh[i]/cfg["battery_capacity_wh"]*100 for i in sample_indices],
                "solar_kw": [results.solar_w[i]/1000 for i in sample_indices],
                "consumption_kw": [results.consumption_w[i]/1000 for i in sample_indices]
            }
        
        return jsonify(results_dict)
        
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Simulation failed: {str(e)}"}), 500