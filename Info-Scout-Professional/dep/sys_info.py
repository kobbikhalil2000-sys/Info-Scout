"""Collect distribution, kernel, and machine identity information."""

import platform

from dep.helpers.info_types import InfoData


def start(info: InfoData) -> InfoData:
    """Populate the System section and return the same data dictionary."""
    system = info.setdefault("System", {})

    try:
        release_data = platform.freedesktop_os_release()
    except OSError:
        system["Os name"] = "Unknown (the OS declined to introduce itself)"
        system["Os id"] = "unknown"
        system["Os like"] = "Not specified"
    else:
        system["Os name"] = release_data.get("NAME") or "Unknown"
        system["Os id"] = (release_data.get("ID") or "unknown").strip().lower()
        system["Os like"] = (
            release_data.get("ID_LIKE") or "Not specified"
        ).strip()

    system["Kernel"] = platform.system() or "Unknown"
    system["Kernel version"] = platform.release() or "Unknown"
    system["Architecture"] = platform.machine() or "Unknown"
    system["Host name"] = platform.node() or "Unknown"

    return info
