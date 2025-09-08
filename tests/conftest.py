"""
Pytest configuration and shared fixtures.
"""

import pytest
from typing import Generator

from src.core.agent import HogwartsAgent
from src.config.settings import Settings


@pytest.fixture
def sample_config() -> dict:
    """
    Provide a sample configuration for testing.
    
    Returns:
        Sample configuration dictionary
    """
    return {
        "debug": True,
        "log_level": "DEBUG",
        "test_mode": True,
    }


@pytest.fixture
def agent(sample_config) -> Generator[HogwartsAgent, None, None]:
    """
    Provide a HogwartsAgent instance for testing.
    
    Args:
        sample_config: Sample configuration fixture
        
    Yields:
        HogwartsAgent instance
    """
    agent = HogwartsAgent(config=sample_config)
    yield agent
    # Cleanup
    agent.shutdown()


@pytest.fixture
def settings() -> Settings:
    """
    Provide a Settings instance for testing.
    
    Returns:
        Settings instance
    """
    return Settings()
