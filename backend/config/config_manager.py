"""
Configuration management for the solar car simulation.
"""

from typing import Dict, Any

from backend.config.validation import validate_config
from backend.utils.parameters import get_defaults


class ConfigManager:
    """
    Manages simulation configuration with support for presets and validation.
    """

    def __init__(self) -> None:
        # Initialize with default configuration
        self._config: Dict[str, Any] = get_defaults()

    def update(self, params: Dict[str, Any]) -> None:
        """
        Update configuration with new parameters after validation.
        """
        validated_params = validate_config(params)
        self._config.update(validated_params)

    def get_config(self) -> Dict[str, Any]:
        """
        Get a copy of the current configuration.
        """
        return self._config.copy()

    def reset(self) -> None:
        self._config = get_defaults()
