"""Config loader/merger"""

# built-in
import json
from pathlib import Path

# external

# internal


def load_config(module_dir: str | Path) -> dict:
    """Load config.json from the given module directory"""
    path = Path(module_dir) / "config.json"
    if not path.exists():
        return {}
    with open(path, "r") as f:
        return json.load(f)

def write_config():
    pass
