"""Per-user application directories, resolved per operating system."""

from pathlib import Path

from platformdirs import user_config_dir, user_data_dir, user_log_dir

from .constants import APP_SLUG


def config_dir() -> Path:
    """Return the directory that stores config.json"""
    return Path(user_config_dir(APP_SLUG))


def data_dir() -> Path:
    """Return the directory that sores imported sounds and other user data."""
    return Path(user_data_dir(APP_SLUG))


def log_dir() -> Path:
    """Return the directory that stores rotating log files."""
    return Path(user_log_dir(APP_SLUG))
