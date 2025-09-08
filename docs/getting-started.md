# Getting Started

This guide will help you get up and running with Hogwarts Agent.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation

### From Source

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/hogwarts-agent.git
   cd hogwarts-agent
   ```

2. Create a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Install development dependencies (optional):
   ```bash
   pip install -r requirements-dev.txt
   ```

## Configuration

Create a configuration file or set environment variables:

```bash
export DEBUG=true
export LOG_LEVEL=DEBUG
```

## Running the Application

Run the main application:

```bash
python -m src.main
```

Or using the console script (if installed):

```bash
hogwarts-agent
```

## Next Steps

- Read the [API Reference](api-reference.md) to understand the available functionality
- Check out [Examples](examples.md) for common use cases
- Learn about [Configuration](configuration.md) options
