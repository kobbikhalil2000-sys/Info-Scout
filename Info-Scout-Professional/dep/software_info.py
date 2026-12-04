"""Collect information about the init system, shell, and packages."""

import os

from dep.helpers import get_packs
from dep.helpers.info_types import InfoData


def start(info: InfoData) -> InfoData:
    """Populate the Software section and return the data dictionary."""
    software = info.setdefault("Software", {})

    try:
        with open("/proc/1/comm", encoding="ascii") as init_file:
            init_system = init_file.read().strip()
        software["Init System"] = init_system or "Unknown"
    except (OSError, UnicodeError):
        software["Init System"] = (
            "Unknown (PID 1 refused to identify itself; bold strategy)"
        )

    software["Shell"] = os.environ.get("SHELL") or "Unknown"

    package_count, package_manager = get_packs.activate(info)
    software["Packages"] = package_count
    software["Pack Manager"] = package_manager

    return info
