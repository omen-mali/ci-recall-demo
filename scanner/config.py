"""Load scanner settings from YAML."""
import yaml

DEFAULTS = {"scan_period_s": 10, "country": "CA"}


def load_config(text: str) -> dict:
    """Merge YAML settings over defaults and validate them."""
    data = yaml.safe_load(text) or {}
    cfg = {**DEFAULTS, **data}
    if not 1 <= cfg["scan_period_s"] <= 600:
        raise ValueError("scan_period_s must be between 1 and 600")
    return cfg
