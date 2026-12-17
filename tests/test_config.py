from pathlib import Path

import pytest

from asset_risk.config import ConfigError, load_company, load_settings

CONFIG_DIR = Path(__file__).parents[1] / "config"


def test_repo_config_loads():
    assert load_settings(CONFIG_DIR)["heat"]["threshold_c"] == 30
    assert load_company(CONFIG_DIR, "example").name == "Example Company"


def test_missing_company():
    with pytest.raises(ConfigError, match="not found"):
        load_company(CONFIG_DIR, "missing")


@pytest.mark.parametrize("content", ["", "name: X", "name: X\nurls: []", "name: ["])
def test_invalid_company(tmp_path, content):
    (tmp_path / "companies").mkdir()
    (tmp_path / "companies" / "bad.yaml").write_text(content)
    with pytest.raises(ConfigError):
        load_company(tmp_path, "bad")
