"""
Preset system for solar vehicle simulation.

Provides functions to load and combine preset configurations from presets.json,
including vehicle specs, environment conditions, and drive cycles.
"""

import json
import os
from pathlib import Path
from typing import Dict, Any


def get_raw_presets() -> Dict[str, Any]:
    """
    Load and parse presets.json into a Python dictionary.
    
    Returns:
        dict: The complete presets configuration with 'categories' and 'default' keys.
        
    Raises:
        FileNotFoundError: If presets.json cannot be found.
        json.JSONDecodeError: If presets.json is malformed.
    """
    presets_path = Path(__file__).parent / "presets.json"
    
    if not presets_path.exists():
        raise FileNotFoundError(f"Presets file not found at {presets_path}")
    
    with open(presets_path, 'r', encoding='utf-8') as f:
        presets = json.load(f)
    
    return presets


def combine_presets(
    drivecycle_id: str,
    vehicle_id: str,
    environment_id: str
) -> Dict[str, Any]:
    """
    Combine presets from multiple categories into a single configuration dictionary.
    
    Merges preset values from drivecycle, vehicle, and environment categories
    into a single dictionary with [str, Any] entries.
    
    Args:
        drivecycle_id: ID of the drivecycle preset (e.g., 'cruising_speed').
        vehicle_id: ID of the vehicle preset (e.g., 'lightyear_0').
        environment_id: ID of the environment preset (e.g., 'standard_day').
        
    Returns:
        dict: Combined configuration with all preset values.
        
    Raises:
        ValueError: If any preset ID is not found in the respective category.
        KeyError: If preset structure is invalid.
    """
    presets = get_raw_presets()
    categories = presets.get("categories", {})
    
    combined = {}
    
    # Process drivecycle
    drivecycles = {p["id"]: p for p in categories.get("drivecycle", [])}
    if drivecycle_id not in drivecycles:
        raise ValueError(f"Drivecycle preset '{drivecycle_id}' not found")
    
    drivecycle = drivecycles[drivecycle_id]
    combined["drivecycle_id"] = drivecycle_id
    combined["drivecycle_name"] = drivecycle.get("name")
    combined["drivecycle_type"] = drivecycle.get("type")
    
    # Add drivecycle-specific values
    if drivecycle.get("type") == "constant":
        combined["drivecycle_speed_m_s"] = drivecycle.get("speed_m_s")
    elif drivecycle.get("type") == "cycle":
        combined["drivecycle_ref"] = drivecycle.get("ref")
    
    # Process vehicle
    vehicles = {p["id"]: p for p in categories.get("vehicle", [])}
    if vehicle_id not in vehicles:
        raise ValueError(f"Vehicle preset '{vehicle_id}' not found")
    
    vehicle = vehicles[vehicle_id]
    combined["vehicle_id"] = vehicle_id
    combined["vehicle_name"] = vehicle.get("name")
    vehicle_values = vehicle.get("values", {})
    combined.update(vehicle_values)
    
    # Process environment
    environments = {p["id"]: p for p in categories.get("environment", [])}
    if environment_id not in environments:
        raise ValueError(f"Environment preset '{environment_id}' not found")
    
    environment = environments[environment_id]
    combined["environment_id"] = environment_id
    combined["environment_name"] = environment.get("name")
    environment_values = environment.get("values", {})
    combined.update(environment_values)
    
    return combined


def get_default_preset() -> Dict[str, Any]:
    """
    Get the default preset combination from presets.json.
    
    Uses the 'default' key in presets.json to determine which presets
    from each category should be combined.
    
    Returns:
        dict: Combined configuration using default preset IDs.
        
    Raises:
        ValueError: If default configuration is incomplete or invalid.
        KeyError: If 'default' key is missing from presets.json.
    """
    presets = get_raw_presets()
    default_config = presets.get("default", {})
    
    if not default_config:
        raise ValueError("No 'default' configuration found in presets.json")
    
    drivecycle_id = default_config.get("drivecycle")
    vehicle_id = default_config.get("vehicle")
    environment_id = default_config.get("environment")
    
    if not all([drivecycle_id, vehicle_id, environment_id]):
        raise ValueError("Default configuration is missing required preset IDs")
    
    # Start with the combined drivecycle/vehicle/environment values
    combined = combine_presets(drivecycle_id, vehicle_id, environment_id)

    # Include any global "other_settings" from the presets file into the
    # returned default preset. These are top-level settings (e.g. time step,
    # max simulation time) that are not part of vehicle/environment presets
    # but should still be applied when using the default configuration.
    other_settings = presets.get("other_settings", {})
    if other_settings:
        # Merge other_settings into combined. If a key already exists in
        # the combined dict, the value from other_settings will overwrite it.
        # This is intentional so explicit top-level defaults take precedence
        # over any coincidentally named preset values.
        combined.update(other_settings)
    
    return combined


def get_drivecycle_data(cycle_id_or_ref: str) -> Dict[str, Any]:
    """
    Load drivecycle data from a cycle preset or file reference.
    
    For cycle-type drivecycles, loads the JSON file referenced in the preset.
    For constant-type drivecycles, returns the speed value.
    
    Args:
        cycle_id_or_ref: Either a preset ID (e.g., 'cruising_speed') or a file reference
                        (e.g., 'drivecycles/wltp.csv' or 'drivecycles/default_city.json').
        
    Returns:
        dict: Drivecycle data including speeds, time steps, and metadata.
        
    Raises:
        ValueError: If preset ID is not found or reference file doesn't exist.
        json.JSONDecodeError: If the cycle file is malformed.
    """
    presets = get_raw_presets()
    categories = presets.get("categories", {})
    
    # Try to find by preset ID first
    drivecycles = {p["id"]: p for p in categories.get("drivecycle", [])}
    
    if cycle_id_or_ref in drivecycles:
        cycle_preset = drivecycles[cycle_id_or_ref]
        
        if cycle_preset.get("type") == "constant":
            # Return constant speed as a simple data structure
            return {
                "type": "constant",
                "id": cycle_id_or_ref,
                "name": cycle_preset.get("name"),
                "speed_m_s": cycle_preset.get("speed_m_s"),
                "description": cycle_preset.get("description")
            }
        elif cycle_preset.get("type") == "cycle":
            # Load the referenced file
            cycle_ref = cycle_preset.get("ref")
            return _load_cycle_file(cycle_ref)
        else:
            raise ValueError(f"Unknown drivecycle type: {cycle_preset.get('type')}")
    
    # Try to load as a file reference directly
    if os.path.sep in cycle_id_or_ref or "/" in cycle_id_or_ref or cycle_id_or_ref.endswith((".json", ".csv")):
        return _load_cycle_file(cycle_id_or_ref)
    
    raise ValueError(f"Drivecycle '{cycle_id_or_ref}' not found as preset ID or file reference")


def _load_cycle_file(file_ref: str) -> Dict[str, Any]:
    """
    Load drivecycle data from a file.
    
    Supports JSON files (e.g., drivecycles/default_city.json).
    
    Args:
        file_ref: Relative path to the cycle file from the presets directory.
        
    Returns:
        dict: Parsed cycle data with metadata.
        
    Raises:
        FileNotFoundError: If the file doesn't exist.
        json.JSONDecodeError: If the file is malformed JSON.
    """
    presets_dir = Path(__file__).parent
    file_path = presets_dir / file_ref
    
    if not file_path.exists():
        raise FileNotFoundError(f"Drivecycle file not found at {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as f:
        if file_ref.endswith('.json'):
            cycle_data = json.load(f)
        else:
            raise ValueError(f"Unsupported file format: {file_ref}. Only .json files are supported.")
    
    return cycle_data

