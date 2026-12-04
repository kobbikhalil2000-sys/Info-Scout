"""Read and format Linux system uptime."""

import math
from datetime import timedelta

from dep.helpers.info_types import InfoData


def start(info: InfoData) -> InfoData:
    """Read /proc/uptime and store a human-readable uptime value."""
    time_info = info.setdefault("Time", {})

    try:
        with open("/proc/uptime", encoding="ascii") as uptime_file:
            uptime_fields = uptime_file.read().split()

        if not uptime_fields:
            raise ValueError("/proc/uptime was empty")

        uptime_seconds = float(uptime_fields[0])
        time_info["Uptime"] = f_uptime(uptime_seconds)
    except (OSError, UnicodeError, ValueError, OverflowError, IndexError):
        time_info["Uptime"] = (
            "Unavailable (the system clock has declined to provide a statement)"
        )

    return info


def f_uptime(amount: float) -> str:
    """Format a non-negative uptime duration in seconds."""
    if not math.isfinite(amount) or amount < 0:
        raise ValueError("Uptime must be a finite, non-negative number")

    duration = timedelta(milliseconds=round(amount * 1000))
    days = duration.days
    hours, remainder = divmod(duration.seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    parts = (
        f"{days} {'day' if days == 1 else 'days'}",
        f"{hours} {'hour' if hours == 1 else 'hours'}",
        f"{minutes} {'min' if minutes == 1 else 'mins'}",
        f"{seconds} {'sec' if seconds == 1 else 'secs'}",
    )
    return f"{', '.join(parts)}."
