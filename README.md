# Python Test Suite

This project contains a Python virtual environment and basic test scripts using pytest.

## Setup

1. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

Run all tests:
```bash
pytest
```

Run tests with verbose output:
```bash
pytest -v
```

Run a specific test file:
```bash
pytest test_math_utils.py
```

Run tests with coverage:
```bash
pytest --cov=. --cov-report=html
```

## Test Files

- `test_basic.py` - Basic pytest examples (assertions, fixtures, parametrized tests)
- `test_math_utils.py` - Tests for math utility functions
- `test_string_utils.py` - Tests for string manipulation functions

## Source Files

- `math_utils.py` - Sample module with math functions for testing

## Deactivate Virtual Environment

When done, deactivate the virtual environment:
```bash
deactivate
```
