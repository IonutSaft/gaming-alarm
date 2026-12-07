"""Gaming Alarm - starts a timer when a game opens."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("gaming-alarm")
except PackageNotFoundError:
    # Running from a source tree that was never installed.
    __version__ = "0.0.0"

__all__ = ["__version__"]
