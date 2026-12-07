# 0001 - Project foundation: Python, uv, and a src layout

- **Status:** Accepted
- **Date:** 0226-12-07
- **Deciders:** IonutSaft

## Context

Gaming Alarm is a cross-platform desktop utility that must eventually ship as an unsigned Windows installer and Linux packages. It is a first substantial Python project, so the setup mustt be reproducible, easy to explain, and strict enough to catch mistakes early. The core will have real state-machine logic that should be testable without a display, a sound device, or a game running.

## Decisions

- Python 3.12 is the baseline; CI also tests 3.13
- `uv` manages dependencies, the virtual environment, and the lockfile.
- `uv.lock` is committed.
- Source lives in `src/gaming_alarm/`, declared with PEP 621 metadata in `pyproject.toml` and built with uv's `uv_build` backend.
- `ruff` handles both linting and formatting.
- `mypy` runs in strict mode over `src/`
- `pytest` + `pytest-cov` run the test suite.
- GitHub Actions runs lint, formatting, types, and tests on Ubuntu and Windows.

## Consequances

### Positive

- One command ('uv sync`) recreates the environment; the lockfile makes dependecy versions reproducible across machines and CI.
- The `src` layout prevents accidental imports of the working directory and matches how PyInstaller will eventually consume the package.
- Strict typing and a test suite are established before the difficult logic arrives, rather than retrofitted later.
- Windows is tested from day one, not discovered at packaging time.

### Negative

- `uv` is relatively young compared with pip; a future migration is possible but would be mechanical because metadata stays in `pyproject.toml`.
- Strict mypy will require per-module exceptions for the UI layer later, because Tkinter and third-party tray libraries are not fully typed.
- Committing the lockfile means dependency updates are explicit PRs rather than implicit upgrades.

### Neutral

- `uv_build` can pe replaced by hatchling or setuptools without changing the source layout.

## Alternatives considered

- **pip + venv + requirements.txt** - familiar, but no cross-platform lockfile with hashes by default and more manual steps.
- **Poetry** - capable, but slower and more opinionated; uv covers the same ground with less configuration.
- **Flat layout** (`gaming_alarm/` at the repo root)** - shorter paths, but imports become sensitive to the working directory and packaging is less clean.
- **setuptools/hatchling backend** - both valid; uv_build is maintained by the same toolchain and needs zero extra configuration for this project.