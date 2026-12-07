"""Shared pytest fixtures."""

from pathlib import Path

import pytest


@pytest.fixture(autouse=True)
def isolated_log_directory(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Keep tests from writing logs into the real user profile."""
    monkeypatch.setattr("gaming_alarm.logging_setup.log_dir", lambda: tmp_path)
