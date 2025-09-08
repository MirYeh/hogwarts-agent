"""
Tests for the HogwartsAgent class.
"""

import pytest

from src.core.agent import HogwartsAgent


class TestHogwartsAgent:
    """Test cases for the HogwartsAgent class."""
    
    def test_agent_initialization_without_config(self):
        """Test agent initialization without configuration."""
        agent = HogwartsAgent()
        assert agent.config == {}
        assert not agent._initialized
    
    def test_agent_initialization_with_config(self, sample_config):
        """Test agent initialization with configuration."""
        agent = HogwartsAgent(config=sample_config)
        assert agent.config == sample_config
        assert not agent._initialized
    
    def test_agent_initialize(self, agent):
        """Test agent initialization method."""
        agent.initialize()
        assert agent._initialized
    
    def test_agent_run_initializes_if_needed(self):
        """Test that run method initializes agent if not already initialized."""
        agent = HogwartsAgent()
        assert not agent._initialized
        agent.run()
        assert agent._initialized
    
    def test_agent_shutdown(self, agent):
        """Test agent shutdown method."""
        agent.initialize()
        assert agent._initialized
        agent.shutdown()
        assert not agent._initialized
