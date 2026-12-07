"""Command-line entry point."""

import argparse
import logging
import platform
import sys
from collections.abc import Sequence

from . import __version__
from .constants import APP_NAME
from .logging_setup import configure_logging

log = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    parser = argparse.ArgumentParser(
        prog=APP_NAME,
        description="Starts a timer when a game opens and alarms when it expires.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="enable verbose logging",
    )
    parser.add_argument(
        "--smoke",
        action="store_true",
        help="initialize, log one line, and exit (used by CI)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the application and return a process exit code."""
    args = build_parser().parse_args(argv)
    configure_logging(debug=bool(args.debug))

    log.info(
        "%s %s on Python %s (%s)",
        APP_NAME,
        __version__,
        platform.python_version(),
        sys.platform,
    )

    if args.smoke:
        log.info("smoke check passed")
        return 0

    log.info("GUI is not implemente yet")
    return 0
