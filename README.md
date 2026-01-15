# Statistics Calculator

A simple Python project that reads CSV files containing numbers and computes basic statistics (count, mean, min, max).

## Project Structure

```
├── app/                    # Business logic
│   ├── data_loader.py     # CSV loading
│   ├── statistics.py      # Statistics computation
│   ├── utils.py           # Helper functions
│   └── main.py            # CLI entry point
├── config/                 # Configuration files
│   └── settings.json      # Default settings
├── data/                   # Sample data files
│   └── sample_numbers.csv # Example CSV file
├── scripts/                # Build and automation scripts
│   ├── build.py           # Unified build orchestration (NEW)
│   ├── build_project.py   # Legacy build script
│   └── run_local.py       # Legacy run script
├── tests/                  # Test suite
│   ├── test_data_loader.py
│   ├── test_statistics.py
│   ├── test_utils.py
│   ├── test_main.py
│   └── test_build_integration.py
└── run_tests.py           # Unified test runner
```

## Build Pipeline Problems (Before)

The original project had several maintenance issues:

1. **Fragmented scripts**: Multiple overlapping scripts (`run_local.py`, `build_project.py`) with unclear responsibilities
2. **CWD dependencies**: Scripts made fragile assumptions about the current working directory
3. **No test integration**: Build scripts didn't run tests, creating a gap in the CI/CD pipeline
4. **Hard-coded paths**: Relative paths were hard-coded instead of using portable path resolution
5. **Missing documentation**: No clear guidance on how to build and test the project

## Solution (After)

Created a clean build orchestration layer:

### New Build Script (`scripts/build.py`)

A unified entry point that:
- Uses `pathlib` and `project_root()` for reliable, CWD-independent path resolution
- Byte-compiles the app package into `build_artifacts/`
- Delegates test execution to `run_tests.py`
- Provides clear exit codes for CI/CD integration
- Supports `--skip-compile` and `--skip-tests` flags for flexibility

### Preserved Test Runner (`run_tests.py`)

The existing unified test runner that:
- Auto-discovers tests under `tests/`
- Prefers pytest when available, falls back to unittest
- Provides standard exit codes (0 = pass, non-zero = fail)
- Works from any directory

### Comprehensive Test Suite

Added tests for:
- All business logic modules (`data_loader`, `statistics`, `utils`, `main`)
- Build script integration and orchestration
- Edge cases and error conditions

## Requirements

- **Python**: 3.8+
- **Platform**: Windows 10+ (but code is cross-platform compatible)
- **Optional**: pytest for enhanced test output

## Usage

### Run the application

With default settings (uses `data/sample_numbers.csv`):
```powershell
python -m app.main
```

With a custom CSV file:
```powershell
python -m app.main path/to/your/numbers.csv
```

### Run tests only

```powershell
python run_tests.py
```

### Full build and test

```powershell
python scripts/build.py
```

This command:
1. Byte-compiles the `app/` package
2. Runs all tests via `run_tests.py`
3. Exits with 0 on success, non-zero on failure

### Build options

Skip compilation (tests only):
```powershell
python scripts/build.py --skip-compile
```

Skip tests (compile only):
```powershell
python scripts/build.py --skip-tests
```

Skip both (validation run):
```powershell
python scripts/build.py --skip-compile --skip-tests
```

## Configuration

Edit `config/settings.json` to customize:

```json
{
  "default_input_dir": "data",
  "default_input_file": "sample_numbers.csv",
  "round_digits": 2,
  "build_output_dir": "build_artifacts",
  "environment": "dev"
}
```

## Exit Codes

### `run_tests.py`
- `0`: All tests passed
- Non-zero: One or more tests failed

### `scripts/build.py`
- `0`: Build and tests succeeded
- `1`: Compilation failed
- `2`: Tests failed
- `3`: Other error

## CI/CD Integration

For continuous integration, use:

```powershell
python scripts/build.py
```

This single command performs a complete build and test cycle with appropriate exit codes for automation.

## Development

### Adding new tests

Create test files under `tests/` following the `test_*.py` naming convention. Tests will be auto-discovered by `run_tests.py`.

### Running specific tests

With pytest installed:
```powershell
pytest tests/test_data_loader.py
```

With unittest:
```powershell
python -m unittest tests.test_data_loader
```

## License

This is a sample project for demonstration purposes.
