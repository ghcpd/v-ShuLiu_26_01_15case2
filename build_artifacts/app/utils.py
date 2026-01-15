from __future__ import annotations

from pathlib import Path
import json
import os

# Environment variable to override config path for testing/scripting convenience.
CONFIG_ENV_VAR = "APP_SETTINGS_PATH"


def project_root() -> Path:
    """Return the project root directory (TASK_ROOT).

    This helper uses the location of this file to compute the root.
    It is used by some of the existing scripts, which currently make
    fragile assumptions about the working directory.
    """
    return Path(__file__).resolve().parents[1]


def load_default_config(config_path: Path | None = None) -> dict:
    """Load the default JSON configuration.

    Order of precedence:
    1) Explicit ``config_path`` argument (mainly for tests/tools)
    2) ``APP_SETTINGS_PATH`` environment variable if set
    3) ``config/settings.json`` under the project root
    """
    if config_path is None:
        env_path = os.environ.get(CONFIG_ENV_VAR)
        if env_path:
            config_path = Path(env_path)
        else:
            config_path = project_root() / "config" / "settings.json"

    config_path = Path(config_path)
    if not config_path.exists():
        return {}
    with config_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def default_data_path(config: dict | None = None) -> Path:
    """Compute the default CSV path from config values."""
    cfg = config or load_default_config()
    default_dir = cfg.get("default_input_dir", "data")
    default_file = cfg.get("default_input_file", "numbers.csv")
    return project_root() / default_dir / default_file


def get_build_output_dir(config: dict | None = None) -> Path:
    """Return the build output directory path based on config."""
    cfg = config or load_default_config()
    name = cfg.get("build_output_dir", "build_artifacts")
    return project_root() / name


def ensure_dir(path: Path) -> Path:
    """Create the directory if needed and return the Path."""
    path.mkdir(parents=True, exist_ok=True)
    return path


def round_values(stats: dict, digits: int) -> dict:
    """Return a copy of the stats dict with rounded numeric values."""
    result = {}
    for key, value in stats.items():
        if isinstance(value, (int, float)):
            result[key] = round(float(value), digits)
        else:
            result[key] = value
    return result
