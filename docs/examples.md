# Examples

This document provides examples of how to use Hogwarts Agent.

## Basic Usage

### Simple Agent Initialization

```python
from src.core.agent import HogwartsAgent

# Create and run agent with default configuration
agent = HogwartsAgent()
agent.run()
```

### Agent with Custom Configuration

```python
from src.core.agent import HogwartsAgent

config = {
    "debug": True,
    "log_level": "DEBUG",
    "custom_setting": "value"
}

agent = HogwartsAgent(config=config)
agent.initialize()
agent.run()
agent.shutdown()
```

## Configuration Examples

### Using Environment Variables

```bash
# Set environment variables
export DEBUG=true
export LOG_LEVEL=DEBUG

# Run the application
python -m src.main
```

### Using Settings Class

```python
from src.config.settings import Settings

# Create settings with custom values
config_dict = {
    "debug": True,
    "log_level": "DEBUG",
    "app_name": "My Custom Agent"
}

settings = Settings.from_dict(config_dict)
print(f"App name: {settings.app_name}")
print(f"Debug mode: {settings.debug}")
```

## Utility Functions Examples

### Setting Up Logging

```python
from src.utils.helpers import setup_logging

# Setup with default configuration
setup_logging()

# Setup with custom level
setup_logging(level="DEBUG")

# Setup with custom format
setup_logging(
    level="INFO",
    format_string="%(levelname)s: %(message)s"
)
```

### Configuration Management

```python
from src.utils.helpers import load_config, validate_config

# Load configuration from file
config = load_config("config.json")

# Validate configuration
if validate_config(config):
    print("Configuration is valid")
else:
    print("Configuration is invalid")
```

## Testing Examples

### Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_core/test_agent.py

# Run tests with verbose output
pytest -v
```

### Writing Custom Tests

```python
import pytest
from src.core.agent import HogwartsAgent

def test_custom_functionality():
    """Test custom functionality."""
    config = {"test_mode": True}
    agent = HogwartsAgent(config=config)

    # Test initialization
    agent.initialize()
    assert agent._initialized is True

    # Test shutdown
    agent.shutdown()
    assert agent._initialized is False
```

## Command Line Usage

### Basic Execution

```bash
# Run the main application
python -m src.main

# Run with arguments (if implemented)
python -m src.main --config config.json --verbose
```

### Using Console Scripts

If installed as a package:

```bash
# Run using console script
hogwarts-agent

# Run with arguments
hogwarts-agent --help
```

## Integration Examples

### Using in Other Projects

```python
# Import and use in your own project
from src.core.agent import HogwartsAgent
from src.config.settings import Settings

def my_application():
    # Setup configuration
    settings = Settings()
    config = settings.to_dict()

    # Create and run agent
    agent = HogwartsAgent(config=config)
    try:
        agent.run()
    finally:
        agent.shutdown()

if __name__ == "__main__":
    my_application()
```
