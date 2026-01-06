"""Configuration validation for the solar car simulation.

This module defines a single canonical parameter schema for the simulation
and accepts several common aliases (from presets and the frontend). It
translates aliases to canonical keys prior to validation so the rest of the
codebase can rely on a single, minimal set of names.
"""

from typing import Dict, Any, Tuple, Callable
from config.param_schema import PARAM_SCHEMA, canonical_from_alias



def validate_config(params: Dict[str, Any]) -> Dict[str, Any]:
    """Validate configuration parameters and return cleaned parameters.

    Coerces JSON types (strings to numbers/booleans), translates aliases to
    canonical keys, and validates against min/max ranges and type constraints.
    """
    # Coerce JSON input: strings to appropriate types
    coerced: Dict[str, Any] = {}
    for key, value in params.items():
        if value is None or value == "":
            continue  # skip empty
        # String boolean coercion
        if isinstance(value, str) and value.lower() in ("true", "false"):
            coerced[key] = value.lower() == "true"
        # String to number coercion for numeric fields
        elif isinstance(value, str):
            try:
                coerced[key] = float(value) if "." in value else int(value)
            except (ValueError, TypeError):
                coerced[key] = value  # Keep as string if not numeric
        else:
            coerced[key] = value

    # translate aliases to canonical keys using the central schema
    translated: Dict[str, Any] = {}
    for k, v in coerced.items():
        canon = canonical_from_alias(k)
        if canon in translated and k != canon:
            raise ValueError(
                f"Conflicting parameters provided for '{canon}': '{k}' and canonical key both present"
            )
        translated[canon] = v

    # Build validators from PARAM_SCHEMA (single source of truth)
    validated: Dict[str, Any] = {}
    for key, value in translated.items():
        if key not in PARAM_SCHEMA:
            raise ValueError(f"Unknown parameter: {key}")

        meta = PARAM_SCHEMA[key]

        # boolean handling
        if meta.get("input") == "checkbox":
            if not isinstance(value, bool):
                raise ValueError(f"Invalid value for {key}: Must be true or false")

        # numeric handling
        if meta.get("input") == "number" or any(k in meta for k in ("min", "max")):
            if not isinstance(value, (int, float)):
                raise ValueError(f"Invalid value for {key}: Must be a number")
            v = float(value)
            if "min" in meta and v < meta["min"]:
                raise ValueError(f"Invalid value for {key}: must be >= {meta['min']}")
            if "max" in meta and v > meta["max"]:
                raise ValueError(f"Invalid value for {key}: must be <= {meta['max']}")

        validated[key] = value

    return validated


# The validation rules and alias map are derived from PARAM_SCHEMA. Keep
# PARAM_SCHEMA as the single source of truth for parameter metadata.
