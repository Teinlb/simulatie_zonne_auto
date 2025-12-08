"""Configuration management for the solar car simulation."""
from typing import Dict, Any
from config.validation import validate_config
from presets.presets import get_default_preset

class ConfigManager:
    """Manages simulation configuration with support for profiles and validation."""
    
    def __init__(self) -> None:
        self._config = get_default_preset()
    
    """Update configuration with new parameters."""
    def update(self, params: Dict[str, Any]) -> None:
        # Validate before updating
        validated_params = validate_config(params)
        self._config.update(validated_params)

    """Get current configuration."""
    def get_config(self) -> Dict[str, Any]:
        return self._config.copy()
    

# Global config instance
config = ConfigManager()