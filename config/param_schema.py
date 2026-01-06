"""Central parameter schema for the solar_model project.

This file defines the canonical set of configuration parameters used by the
simulation and exposes metadata for each parameter: label, default value,
unit, input method, min/max ranges, and known aliases.

The rest of the codebase should use this as the single source of truth for
parameter names and basic validation rules.
"""

from typing import Dict, Any

# Each key is the canonical parameter name used across the backend.
# Metadata keys:
# - label: human-readable label
# - default: default value
# - unit: unit string (if applicable)
# - input: input widget type hint (e.g., 'number','checkbox','select')
# - min, max: numeric range for validation (optional)
# - aliases: list of alternative keys coming from presets / frontend

PARAM_SCHEMA: Dict[str, Dict[str, Any]] = {
    # Simulation
    "time_step_s": {
        "label": "Time step",
        "default": 1.0,
        "unit": "s",
        "input": "number",
        "min": 0.01,
        "max": 10.0,
        "aliases": ["time_step"],
    },
    "max_simulation_time_h": {
        "label": "Max simulation time",
        "default": 24.0,
        "unit": "h",
        "input": "number",
        "min": 0.1,
        "max": 168,
        "aliases": ["max_sim_time"],
    },

    # Vehicle
    "vehicle_mass_kg": {
        "label": "Vehicle mass",
        "default": 1000.0,
        "unit": "kg",
        "input": "number",
        "min": 50,
        "max": 5000,
        "aliases": ["mass"],
    },
    "frontal_area_m2": {
        "label": "Frontal area",
        "default": 2.0,
        "unit": "m²",
        "input": "number",
        "min": 0.1,
        "max": 10.0,
        "aliases": ["frontal_area", "area"],
    },
    "drag_coefficient": {
        "label": "Drag coefficient (Cd)",
        "default": 0.2,
        "unit": "-",
        "input": "number",
        "min": 0.01,
        "max": 2.0,
        "aliases": ["cd"],
    },
    "rolling_resistance": {
        "label": "Rolling resistance (Cr)",
        "default": 0.01,
        "unit": "-",
        "input": "number",
        "min": 0.0001,
        "max": 0.5,
        "aliases": ["cr"],
    },

    # Environment
    "air_density_kg_m3": {
        "label": "Air density",
        "default": 1.225,
        "unit": "kg/m³",
        "input": "number",
        "min": 0.5,
        "max": 2.0,
        "aliases": ["air_density", "rho"]
    },
    "slope_deg": {
        "label": "Road slope",
        "default": 0.0,
        "unit": "°",
        "input": "number",
        "min": -45,
        "max": 45,
        "aliases": ["slope"]
    },
    "solar_irradiance_w_m2": {
        "label": "Solar irradiance",
        "default": 1000.0,
        "unit": "W/m²",
        "input": "number",
        "min": 0,
        "max": 1500,
        "aliases": ["solar_irradiance"]
    },
    "ambient_temperature_c": {
        "label": "Ambient temperature",
        "default": 25.0,
        "unit": "°C",
        "input": "number",
        "min": -50,
        "max": 80,
        "aliases": ["temperature"]
    },
    "wind_speed_ms": {
        "label": "Wind speed",
        "default": 0.0,
        "unit": "m/s",
        "input": "number",
        "min": 0,
        "max": 60,
        "aliases": ["wind_speed"]
    },
    "wind_direction_deg": {
        "label": "Wind direction",
        "default": 0.0,
        "unit": "°",
        "input": "number",
        "min": 0,
        "max": 360,
        "aliases": ["wind_direction"]
    },

    # Battery
    "battery_capacity_wh": {
        "label": "Battery capacity",
        "default": 20000.0,
        "unit": "Wh",
        "input": "number",
        "min": 1,
        "max": 200000,
        "aliases": ["battery_capacity", "battery"]
    },
    "battery_efficiency": {
        "label": "Battery efficiency",
        "default": 0.95,
        "unit": "-",
        "input": "number",
        "min": 0.01,
        "max": 1.0,
        "aliases": ["battery_eff"]
    },
    "available_capacity_pct": {
        "label": "Available battery capacity",
        "default": 100.0,
        "unit": "%",
        "input": "number",
        "min": 0,
        "max": 100,
        "aliases": ["available_capacity", "battery_use"]
    },
    "initial_charge_pct": {
        "label": "Initial state of charge",
        "default": 100.0,
        "unit": "%",
        "input": "number",
        "min": 0,
        "max": 100,
        "aliases": ["initial_charge", "start_charge"]
    },

    # Solar panels
    "panel_area_m2": {
        "label": "Panel area",
        "default": 5.0,
        "unit": "m²",
        "input": "number",
        "min": 0,
        "max": 50,
        "aliases": ["panel_area", "panelarea"]
    },
    "panel_efficiency": {
        "label": "Panel efficiency",
        "default": 0.22,
        "unit": "-",
        "input": "number",
        "min": 0.01,
        "max": 1.0,
        "aliases": ["panel_eff"]
    },
    "panel_temperature_coefficient": {
        "label": "Panel temperature coefficient",
        "default": -0.003,
        "unit": "%/°C",
        "input": "number",
        "min": -0.05,
        "max": 0.05,
        "aliases": []
    },

    # Drive
    "target_speed_kmh": {
        "label": "Target speed",
        "default": 50.0,
        "unit": "km/h",
        "input": "number",
        "min": 0,
        "max": 300,
        "aliases": ["constant_velocity"]
    },
    "auxiliary_power_w": {
        "label": "Auxiliary power",
        "default": 200.0,
        "unit": "W",
        "input": "number",
        "min": 0,
        "max": 10000,
        "aliases": ["auxiliary_pow"]
    },
    "drivetrain_efficiency": {
        "label": "Drivetrain efficiency",
        "default": 0.9,
        "unit": "-",
        "input": "number",
        "min": 0.01,
        "max": 1.0,
        "aliases": ["drivetrain_eff"]
    },
    "acceleration_m_s2": {
        "label": "Acceleration",
        "default": 0.0,
        "unit": "m/s²",
        "input": "number",
        "min": -50,
        "max": 50,
        "aliases": ["acceleration"]
    },

    # Advanced
    "regenerative_braking_efficiency": {
        "label": "Regenerative braking efficiency",
        "default": 0.0,
        "unit": "-",
        "input": "number",
        "min": 0,
        "max": 1.0,
        "aliases": ["regenerative_eff"]
    },
    "enable_thermal_model": {
        "label": "Enable thermal model",
        "default": False,
        "unit": "",
        "input": "checkbox",
        "aliases": ["temperature_effects"]
    },
    "enable_wind_effects": {
        "label": "Enable wind effects",
        "default": False,
        "unit": "",
        "input": "checkbox",
        "aliases": ["include_wind_effects"]
    },
    "drive_cycle": {
        "label": "Drive Cycle",
        "default": "WLTP",
        "unit": "",
        "input": "dropdown",
        "aliases": ["drivecycle", "cycle"]
    },
}


def canonical_from_alias(alias: str) -> str:
    """Return canonical key for an alias (or the same key if unknown)."""
    for k, meta in PARAM_SCHEMA.items():
        if alias == k or alias in meta.get("aliases", []):
            return k
    return alias


def defaults() -> Dict[str, Any]:
    """Return a dict of canonical defaults for all parameters."""
    return {k: v.get("default") for k, v in PARAM_SCHEMA.items()}
