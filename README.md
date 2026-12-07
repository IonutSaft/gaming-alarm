# Gaming Alarm
![CI](https://github.com/IonutSaft/gaming-alarm/actions/workflows/ci.yml/badge.svg)

An alarm that arms itself when you open a game.

Set how long a session should last. When a tracked game starts, Gaming Alarm begins
the timer; when it expires, it plays a chosen sound and lets you stop or snooze it.
The Stop/Snooze window waits until you leave a fullscreen game, so it never covers gameplay.

> **Status** early development. Toolchain and runnable skeleton are complete. There is no GUI, game detection, or audio yet.

## Planned for v1

- Background tray application with optional start-at-login.
- User-defined list of game executables.
- One timer per gaming session, cancelled when all tracked games close.
- Looping alarm sound with fade-in, volume control, and custom sound import.
- Stop/Snooze dialog deferred while a game is fullscreen.
- Windows 11 and Linux (X11; Wayland with documented limitations).

## Development

Requirements: [uv](https://docs.astral.sh/uv/) - it installs and manages Python 3.12 for you.

```bash
git clone https://github.com/IonutSaft/gaming-alarm.git
cd gaming-alarm
uv sync
uv run gaming-alarm --help
```

uv run syncs the environment from uv.lock before executing, so there is no virtual environment to activate manually.

Checks

```bash
uv run ruff check .
uv run ruff formatt --check .
uv run mypy src
uv run pytest
```

CI runs the same checks on Ubuntu and Windows with Python 3.12 and 3.13.

Project layout
src/gaming_alarm/   application package
tests/              pytest suite
docs/adr/           architecture dedcision records
.github/workflows/  CI

License

MIT - see LICENSE.
