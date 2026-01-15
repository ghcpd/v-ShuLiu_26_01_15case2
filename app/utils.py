from pathlib import Path
from typing import Iterable, Optional
import json


def project_root() -> Path:
    """Return the project root directory (TASK_ROOT).

    This helper uses the location of this file to compute the root.
    It is used by some of the existing scripts, which currently make
    fragile assumptions about the working directory.
    """
    return Path(__file__).resolve().parents[1]


def load_default_config() -> dict:
    """Load the default JSON configuration from config/settings.json.

    This tiny helper is enough for the baseline; the chore task asks you
    to improve scripts and build pipeline, not to redesign config loading.
    """
    config_path = project_root() / "config" / "settings.json"
    if not config_path.exists():
        return {}
    with config_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def get_build_output_dir(config: Optional[dict] = None) -> Path:
    """Return the build output directory from config, defaulting to build_artifacts."""
    cfg = config or load_default_config()
    build_dir_name = cfg.get("build_output_dir", "build_artifacts")
    return project_root() / build_dir_name


def round_values(stats: dict, digits: int) -> dict:
    """Return a copy of the stats dict with rounded numeric values."""
    result = {}
    for key, value in stats.items():
        if isinstance(value, (int, float)):
            result[key] = round(float(value), digits)
        else:
            result[key] = value
    return result
