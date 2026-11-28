import pytest

from scanner.config import load_config


def test_defaults_apply():
    cfg = load_config("country: US")
    assert cfg["scan_period_s"] == 10
    assert cfg["country"] == "US"


def test_rejects_bad_period():
    with pytest.raises(ValueError):
        load_config("scan_period_s: 0")
