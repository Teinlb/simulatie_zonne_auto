from .config_manager import ConfigManager

# Shared default configuration instance
config = ConfigManager()

__all__ = ["ConfigManager", "config"]