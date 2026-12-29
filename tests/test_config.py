"""Unit tests of the config module."""

import runpy

import pytest

import src.config as config


def test_config_constants():
    assert config.PROJECT_NAME == "finding_donors_project"


# Printed by `python -m src.config`, in definition order.
CONSTANTS = [
    "PROJECT_NAME",
    "DATA_FOLDER",
    "IMAGES_FOLDER",
    "BETA",
    "RANDOM_STATE",
]


def test_python_dash_m_prints_constants(capsys: pytest.CaptureFixture[str]) -> None:
    """python -m src.config prints each constant's name and value."""
    namespace = runpy.run_module("src.config", run_name="__main__")
    lines = capsys.readouterr().out.splitlines()
    expected = ["Config"] + [f"{name} = {namespace[name]!r}" for name in CONSTANTS]
    assert lines == expected
