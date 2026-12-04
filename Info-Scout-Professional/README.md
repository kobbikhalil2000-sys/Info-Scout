# Info-Scout

Info-Scout is a small Linux system-information collector. Its current scope is a
readable snapshot of basic system identity, uptime, boot time, init system, shell,
and installed-package count. It is an early foundation for a larger terminal
monitor; it does not yet provide live CPU, memory, GPU, or process monitoring.

## Requirements

- Linux
- Python 3.10 or newer
- No third-party runtime packages

The package counter reads the local package database for pacman and dpkg-based
distributions, and uses `rpm -qa` for RPM-based distributions.

## Run

From the project root:

```bash
python Info.py
```

Color is enabled only when output goes to a terminal. Set `NO_COLOR` to disable it.

## Tests

The tests use Python's standard library:

```bash
python -m unittest discover -s tests -v
```

## Code checks

Ruff and Pyright are development tools; they are not runtime dependencies.

```bash
ruff check .
pyright .
```

Pyright is configured in strict mode by `pyrightconfig.json`. Ruff settings live
in `pyproject.toml`; the old blanket `EXE001` suppression is not needed because
the entry point is intended to be run with `python Info.py` rather than directly
as an executable script.

## Project layout

```text
Info-Scout/
├── Info.py
├── dep/
│   ├── __init__.py
│   ├── boot_time.py
│   ├── software_info.py
│   ├── sys_info.py
│   ├── uptime.py
│   └── helpers/
│       ├── __init__.py
│       ├── get_packs.py
│       └── info_types.py
├── tests/
│   ├── __init__.py
│   ├── test_package_family.py
│   └── test_uptime.py
├── pyproject.toml
└── pyrightconfig.json
```

## Package-count notes

- **pacman:** counts package directories in `/var/lib/pacman/local`.
- **dpkg:** counts status records marked `install ok installed` in
  `/var/lib/dpkg/status`.
- **RPM:** counts non-empty records returned by `rpm -qa`.

These are package-database counts. They are not a measure of disk usage or
application count, and the exact counting conventions differ between package
managers.

## License

GPL-3.0-only. See `LICENSE`.
