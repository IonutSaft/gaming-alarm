"""Tests for the command-line entry point."""

import pytest

from gaming_alarm import __version__
from gaming_alarm.cli import main


def test_smoke_check_exits_successfully() -> None:
    assert main(["--smoke"]) == 0


def test_version_flag_prints_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["--version"])

    assert exc_info.value.code == 0
    assert __version__ in capsys.readouterr().out
