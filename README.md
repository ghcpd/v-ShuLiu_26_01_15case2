# CSV Statistics Tool

A simple Python project that reads a CSV file of numbers and outputs basic statistics as JSON.

## Overview

This project demonstrates a clean build pipeline setup for a small Python application:

- **Business Logic** (`app/`): Reads CSV files and computes statistics (count, mean, min, max)
- **Configuration** (`config/`): JSON-based configuration for default paths and settings
- **Build Scripts** (`scripts/`): Orchestration for building and testing
- **Tests** (`tests/`): Unit tests for all business logic components

## Previous Build Issues (Resolved)

The original project had several maintenance problems:

1. **Fragile scripts**: `run_local.py` assumed specific working directory
2. **No test integration**: `build_project.py` only compiled code, never ran tests
3. **Mixed concerns**: Scripts combined build, run, and configuration in ad-hoc ways
4. **Poor CI readiness**: No single command for "build and test"

## Solution

A clean build orchestration layer was created:

- **`scripts/build.py`**: Unified build entry point that compiles code and runs tests
- **`run_tests.py`**: Unified test runner at project root (uses pytest or unittest)
- **Path-independent scripts**: All scripts use `pathlib.Path(__file__)` instead of CWD assumptions

## Usage

### Running the Application

```bash
# Run with a specific CSV file
python -m app.main path/to/numbers.csv

# Run with default file from config/settings.json
python -m app.main
```

### Full Build + Test

```bash
# Full build and test (recommended for CI)
python scripts/build.py

# Clean build artifacts first, then build and test
python scripts/build.py --clean

# Build only, skip tests
python scripts/build.py --skip-tests
```

### Running Tests Only

```bash
# Run all tests (uses pytest if available, falls back to unittest)
python run_tests.py
```

## Project Structure

```
├── app/                    # Business logic
│   ├── data_loader.py      # CSV file loading
│   ├── statistics.py       # Statistics computation
│   ├── utils.py            # Helper functions (project_root, config loading)
│   └── main.py             # CLI entry point
├── config/
│   └── settings.json       # Default configuration
├── scripts/
│   ├── build.py            # Main build orchestration script
│   ├── build_project.py    # Legacy compile-only script
│   └── run_local.py        # Legacy local run script
├── tests/                  # Unit tests
│   ├── test_data_loader.py
│   ├── test_statistics.py
│   ├── test_utils.py
│   └── test_build.py       # Orchestration tests
├── build_artifacts/        # Compiled output directory
├── run_tests.py            # Unified test entry point
└── README.md               # This file
```

## Configuration

The `config/settings.json` file contains:

| Key | Description |
|-----|-------------|
| `default_input_dir` | Directory for default CSV input |
| `default_input_file` | Default CSV filename |
| `round_digits` | Decimal places for output rounding |
| `build_output_dir` | Directory for build artifacts |

## Requirements

- **Python 3.8+**
- **Windows 10+** (also works on Linux/macOS)
- Optional: `pytest` for enhanced test output

## Exit Codes

### `run_tests.py`
- `0`: All tests passed
- Non-zero: Test failures

### `scripts/build.py`
- `0`: Build and tests successful
- `1`: Build failure
- `2`: Test failure
