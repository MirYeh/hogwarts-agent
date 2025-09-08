# Configuration

This document describes the configuration options available for Hogwarts Agent.

## Environment Variables

The following environment variables can be used to configure the application:

### DEBUG

- **Type:** Boolean
- **Default:** `false`
- **Description:** Enable debug mode for additional logging and development features

```bash
export DEBUG=true
```

### LOG_LEVEL

- **Type:** String
- **Default:** `INFO`
- **Options:** `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`
- **Description:** Set the logging level for the application

```bash
export LOG_LEVEL=DEBUG
```

## Configuration File

You can also use a configuration file (JSON format) to set application options:

```json
{
  "debug": true,
  "log_level": "DEBUG",
  "app_name": "My Hogwarts Agent",
  "custom_setting": "custom_value"
}
```

## Settings Class

The `Settings` class provides programmatic access to configuration:

```python
from src.config.settings import Settings

# Create settings with defaults
settings = Settings()

# Create settings from dictionary
config_dict = {"debug": True, "log_level": "DEBUG"}
settings = Settings.from_dict(config_dict)

# Convert settings to dictionary
config = settings.to_dict()
```

## Configuration Precedence

Configuration values are applied in the following order (later values override earlier ones):

1. Default values in the `Settings` class
2. Environment variables
3. Configuration file (if provided)
4. Runtime configuration (if provided to the agent)

## Example Configuration

Here's an example of a complete configuration setup:

```bash
# Environment variables
export DEBUG=true
export LOG_LEVEL=DEBUG

# Run the application
python -m src.main
```

Or using a configuration dictionary:

```python
from src.core.agent import HogwartsAgent

config = {
    "debug": True,
    "log_level": "DEBUG",
    "custom_option": "value"
}

agent = HogwartsAgent(config=config)
agent.run()
```
