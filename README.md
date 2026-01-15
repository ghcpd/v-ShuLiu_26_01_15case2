# Simple CSV stats app — build/test chore

## Overview
A small Python app reads a CSV of numbers and prints basic statistics as JSON. The business logic remains unchanged; this task focused on cleaning up build/test orchestration and fragile scripts.

### Baseline pain points addressed
- Legacy scripts in `scripts/` were overlapping and relied on current working directory assumptions.
- `scripts/build_project.py` compiled sources but **never ran tests**.
- `scripts/run_local.py` mixed build prep with running and hard-coded paths.
- No single reliable "build and test" command for CI or new developers.

## What changed (high level)
- Added `scripts/build.py` as the **canonical build orchestrator**:
  - Copies sources into a configurable build output dir and byte-compiles them.
  - Delegates test execution to the unified `run_tests.py` (unless skipped).
  - Provides clear exit codes suitable for CI.
- Hardened helpers in `app/utils.py`:
  - `project_root()`, `default_data_path()`, `get_build_output_dir()`, `ensure_dir()`.
  - `load_default_config()` now supports `APP_SETTINGS_PATH` env override for tests/tooling.
- Slightly cleaned legacy scripts to use helpers (kept for backward compatibility).
- Added a small `data/sample_numbers.csv` to match config defaults.
- Implemented tests under `tests/` for business logic and build orchestration.
- `run_tests.py` now ensures the project root is on `sys.path` for reliable imports.

## Running the app
From the project root (`TASK_ROOT`):

```bash
python -m app.main                # uses config/settings.json defaults (data/sample_numbers.csv)
python -m app.main path/to/file.csv  # explicit CSV path
```

Configuration lives in `config/settings.json`. You can temporarily override the config path via:

```bash
set APP_SETTINGS_PATH=C:\path\to\custom_settings.json  # Windows PowerShell: $env:APP_SETTINGS_PATH="..."
```

## Build + test workflow
A single command performs build preparation and runs tests:

```bash
python scripts/build.py
```

Options:
- `--skip-tests` — prepare build artifacts only.
- `--tests-only` — run tests without building.
- `--force` — force recompilation during build prep.
- Pass extra test args after `--`, e.g. `python scripts/build.py -- -k test_utils`.

Legacy scripts (kept for reference):
- `scripts/build_project.py` — legacy byte-compile helper (no tests).
- `scripts/run_local.py` — quick local runner now using shared helpers; still run from project root.

## Tests
Unified test entry point (required by the task):

```bash
python run_tests.py
```

Behavior:
- Prefers `pytest` if available; falls back to `unittest` otherwise.
- Auto-discovers tests under `tests/`.
- Exit code `0` only when all tests pass.

### Added tests
- `tests/test_statistics.py` — verifies basic statistics and empty-input behavior.
- `tests/test_utils.py` — rounds values, config env override, build dir helper.
- `tests/test_data_loader.py` — CSV parsing and invalid line handling.
- `tests/test_main_cli.py` — CLI path with explicit CSV and default config/data.
- `tests/test_build_script.py` — build artifact preparation and subprocess invocation of `scripts/build.py --skip-tests`.

## Build artifacts
`config/settings.json` defines `build_output_dir` (default: `build_artifacts`). The orchestrator copies `app/` (and `config/`) into that directory and byte-compiles the copied sources.

## Notes
- Target: Windows 10+, Python 3.8+.
- No heavy dependencies were added; works with standard library. If `pytest` is installed, it will be used automatically by `run_tests.py`.
