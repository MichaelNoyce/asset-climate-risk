from pathlib import Path

import pytest

from asset_risk.cli import main

CONFIG_DIR = str(Path(__file__).parents[1] / "config")


def test_unknown_company(capsys):
    assert main(["run", "--company", "missing", "--config-dir", CONFIG_DIR]) == 1
    assert "not found" in capsys.readouterr().err


def test_unimplemented_stage_is_reported(capsys):
    """Replace this once scrape.py is implemented."""
    assert main(["run", "--company", "example", "--config-dir", CONFIG_DIR]) == 1
    assert "Stage 1" in capsys.readouterr().err


def test_company_is_required():
    with pytest.raises(SystemExit):
        main(["run"])
