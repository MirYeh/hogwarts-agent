"""
Application settings and configuration.
"""

import os
from typing import Any, Dict


class Settings:
    """
    Application settings class.
    """
    
    def __init__(self):
        """Initialize settings with default values."""
        self.debug = os.getenv("DEBUG", "False").lower() == "true"
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.app_name = "Hogwarts Agent"
        self.version = "0.1.0"
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert settings to dictionary.
        
        Returns:
            Dictionary representation of settings
        """
        return {
            "debug": self.debug,
            "log_level": self.log_level,
            "app_name": self.app_name,
            "version": self.version,
        }
    
    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> "Settings":
        """
        Create settings instance from dictionary.
        
        Args:
            config_dict: Configuration dictionary
            
        Returns:
            Settings instance
        """
        settings = cls()
        for key, value in config_dict.items():
            if hasattr(settings, key):
                setattr(settings, key, value)
        return settings


# Global settings instance
settings = Settings()
