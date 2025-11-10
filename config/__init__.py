"""Configuration management for the solar car simulation."""
from typing import Dict, Any
from config.default import DEFAULT_CONFIG
from config.validation import validate_config
from config.profiles import AVAILABLE_PROFILES

class ConfigManager:
    """Manages simulation configuration with support for profiles and validation."""
    
    def __init__(self) -> None:
        self._config = DEFAULT_CONFIG.copy()
        
    def load_profile(self, profile_name: str) -> None:
        """Load a predefined configuration profile."""
        if profile_name not in AVAILABLE_PROFILES:
            raise ValueError(f"Profile {profile_name} not found. Available profiles: {list(AVAILABLE_PROFILES.keys())}")
        self._config.update(AVAILABLE_PROFILES[profile_name])
        
    def update(self, params: Dict[str, Any]) -> None:
        """Update configuration with new parameters."""
        # Validate before updating
        validated_params = validate_config(params)
        self._config.update(validated_params)
        
    def get_config(self) -> Dict[str, Any]:
        """Get current configuration."""
        return self._config.copy()
    
    def reset(self) -> None:
        """Reset to default configuration."""
        self._config = DEFAULT_CONFIG.copy()

# Global config instance
config = ConfigManager()