"""
Tests for settings configuration.
"""

import os
import pytest
from unittest.mock import patch

from src.config.settings import Settings


class TestSettings:
    """Test cases for the Settings class."""
    
    def test_settings_default_values(self):
        """Test Settings initialization with default values."""
        settings = Settings()
        assert settings.debug is False
        assert settings.log_level == "INFO"
        assert settings.app_name == "Hogwarts Agent"
        assert settings.version == "0.1.0"
    
    @patch.dict(os.environ, {"DEBUG": "true", "LOG_LEVEL": "DEBUG"})
    def test_settings_from_environment(self):
        """Test Settings initialization from environment variables."""
        settings = Settings()
        assert settings.debug is True
        assert settings.log_level == "DEBUG"
    
    def test_settings_to_dict(self):
        """Test Settings to_dict method."""
        settings = Settings()
        result = settings.to_dict()
        expected = {
            "debug": False,
            "log_level": "INFO",
            "app_name": "Hogwarts Agent",
            "version": "0.1.0",
        }
        assert result == expected
    
    def test_settings_from_dict(self):
        """Test Settings from_dict class method."""
        config_dict = {
            "debug": True,
            "log_level": "DEBUG",
            "app_name": "Test App",
        }
        settings = Settings.from_dict(config_dict)
        assert settings.debug is True
        assert settings.log_level == "DEBUG"
        assert settings.app_name == "Test App"
        assert settings.version == "0.1.0"  # Default value preserved
    
    def test_settings_from_dict_ignores_unknown_keys(self):
        """Test that from_dict ignores unknown configuration keys."""
        config_dict = {
            "debug": True,
            "unknown_key": "unknown_value",
        }
        settings = Settings.from_dict(config_dict)
        assert settings.debug is True
        assert not hasattr(settings, "unknown_key")
