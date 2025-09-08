# API Reference

This document provides detailed information about the Hogwarts Agent API.

## Core Classes

### HogwartsAgent

The main agent class that handles the core functionality.

#### Constructor

```python
HogwartsAgent(config: Optional[Dict[str, Any]] = None)
```

**Parameters:**

- `config` (dict, optional): Configuration dictionary

#### Methods

##### initialize()

Initialize the agent with the provided configuration.

```python
def initialize() -> None
```

##### run()

Run the main agent loop.

```python
def run() -> None
```

##### shutdown()

Shutdown the agent gracefully.

```python
def shutdown() -> None
```

## Configuration Classes

### Settings

Application settings and configuration management.

#### Constructor

```python
Settings()
```

#### Methods

##### to_dict()

Convert settings to dictionary format.

```python
def to_dict() -> Dict[str, Any]
```

**Returns:**

- `dict`: Dictionary representation of settings

##### from_dict()

Create settings instance from dictionary.

```python
@classmethod
def from_dict(cls, config_dict: Dict[str, Any]) -> "Settings"
```

**Parameters:**

- `config_dict` (dict): Configuration dictionary

**Returns:**

- `Settings`: Settings instance

## Utility Functions

### setup_logging()

Set up logging configuration.

```python
def setup_logging(level: str = "INFO", format_string: Optional[str] = None) -> None
```

**Parameters:**

- `level` (str): Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- `format_string` (str, optional): Custom format string for log messages

### load_config()

Load configuration from a file.

```python
def load_config(config_path: str) -> Dict[str, Any]
```

**Parameters:**

- `config_path` (str): Path to the configuration file

**Returns:**

- `dict`: Configuration dictionary

### validate_config()

Validate configuration dictionary.

```python
def validate_config(config: Dict[str, Any]) -> bool
```

**Parameters:**

- `config` (dict): Configuration dictionary to validate

**Returns:**

- `bool`: True if configuration is valid, False otherwise
