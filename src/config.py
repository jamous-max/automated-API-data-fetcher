from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

CONFIG = {
    "paths": {
        "base_dir": BASE_DIR,
        "input_dir": BASE_DIR / "input",
        "output_dir": BASE_DIR / "output"
    },
    "data": {
        "expected_headers": ["id", "name", "value", "date"],
        "numeric_rules": {"value": {"type": "float", "min": 0, "max": None}}
    },
    "api": {
    "endpoint": "https://api.open-meteo.com/v1/forecast",
    "params": {
        "latitude": 31.95,
        "longitude": 35.91,
        "hourly": "temperature_2m"
    },
    "api_key": None,
    "timeout": 10
    },
    "flags": {
        "dry_run": False,
        "verbose": True,
        "timestamp_format": "%Y-%m-%d_%H-%M-%S"
    }
}
