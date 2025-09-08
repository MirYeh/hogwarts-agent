# Contributing

Thank you for your interest in contributing to Hogwarts Agent! This document provides guidelines for contributing to the project.

## Development Setup

### Prerequisites

- Python 3.8 or higher
- Git
- pip

### Setting Up Development Environment

1. Fork the repository on GitHub
2. Clone your fork locally:

   ```bash
   git clone https://github.com/yourusername/hogwarts-agent.git
   cd hogwarts-agent
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```

5. Install pre-commit hooks:
   ```bash
   pre-commit install
   ```

## Development Workflow

### Making Changes

1. Create a new branch for your feature or bugfix:

   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and write tests
3. Run the test suite:

   ```bash
   pytest
   ```

4. Run code formatting and linting:

   ```bash
   black src/ tests/
   flake8 src/ tests/
   mypy src/
   ```

5. Commit your changes:

   ```bash
   git add .
   git commit -m "Add your descriptive commit message"
   ```

6. Push to your fork:

   ```bash
   git push origin feature/your-feature-name
   ```

7. Create a pull request on GitHub

### Code Style

- Follow PEP 8 style guidelines
- Use Black for code formatting
- Use type hints where appropriate
- Write docstrings for all public functions and classes
- Keep line length to 88 characters (Black default)

### Testing

- Write tests for all new functionality
- Maintain or improve test coverage
- Use pytest for testing
- Place tests in the `tests/` directory with corresponding structure to `src/`

### Documentation

- Update documentation for any new features
- Add docstrings to all public functions and classes
- Update the README if necessary
- Add examples for new functionality

## Pull Request Guidelines

### Before Submitting

- Ensure all tests pass
- Ensure code follows style guidelines
- Update documentation as needed
- Add tests for new functionality
- Update CHANGELOG if applicable

### Pull Request Description

Please include:

- A clear description of the changes
- The motivation for the changes
- Any breaking changes
- Screenshots (if applicable)
- Related issue numbers

### Review Process

1. All pull requests require review before merging
2. Address any feedback from reviewers
3. Ensure CI checks pass
4. Squash commits if requested

## Reporting Issues

### Bug Reports

When reporting bugs, please include:

- Python version
- Operating system
- Steps to reproduce the issue
- Expected behavior
- Actual behavior
- Error messages (if any)

### Feature Requests

When requesting features, please include:

- Use case for the feature
- Proposed implementation (if you have ideas)
- Any alternatives you've considered

## Code of Conduct

Please be respectful and professional in all interactions. We want to maintain a welcoming environment for all contributors.

## Getting Help

If you need help with development:

- Check existing issues and pull requests
- Ask questions in issue comments
- Reach out to maintainers

## Recognition

Contributors will be recognized in the project documentation and release notes.

Thank you for contributing to Hogwarts Agent!
