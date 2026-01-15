# Simple CSV Stats

Small Python utility that reads numbers from a CSV file (one per line) and prints basic statistics as JSON.

## What changed in this chore
- Added a single build entry point `python scripts/build.py` that prepares build artifacts and delegates to `run_tests.py`.
- Kept `run_tests.py` as the unified test runner (prefers pytest, falls back to unittest).
- Added lightweight tests covering core stats logic and the build script path.
- Added a sample CSV at `data/sample_numbers.csv` for quick manual runs.

## Usage

### Run the app
- From the project root: `python -m app.main data/sample_numbers.csv`
- Or rely on the default config path: `python -m app.main`

### Build + test
- Full build (byte-compile + tests): `python scripts/build.py`
- Skip tests (build only): `python scripts/build.py --skip-tests`
- Skip byte-compilation: `python scripts/build.py --skip-compile`
- Clean artifacts first: `python scripts/build.py --clean`

### Tests only
- Unified runner: `python run_tests.py`

Targets Windows 10+ / Python 3.8+; scripts avoid shell-specific commands by using the standard library.
