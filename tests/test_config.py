"""Unit tests of the config module."""

import runpy

import pytest

# Printed by `python -m src.config`, in definition order.
CONSTANTS = [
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
