"""Read the system boot timestamp from /proc/stat."""

from datetime import datetime

from dep.helpers.info_types import InfoData


def start(info: InfoData) -> InfoData:
    """Find the btime entry and store the local boot date and time."""
    time_info = info.setdefault("Time", {})

    try:
        with open("/proc/stat", encoding="ascii") as stat_file:
            for line in stat_file:
                fields = line.split()
                if len(fields) >= 2 and fields[0] == "btime":
                    timestamp = int(fields[1])
                    boot_datetime = datetime.fromtimestamp(timestamp)
                    time_info["Boot-time"] = f_date(boot_datetime)
                    break
            else:
                time_info["Boot-time"] = (
                    "Unavailable (the kernel misplaced its birth certificate)"
                )
    except (OSError, UnicodeError, ValueError, OverflowError):
        time_info["Boot-time"] = (
            "Unavailable (the kernel statistics are not cooperating)"
        )

    return info


def f_date(amount: datetime) -> str:
    """Format a datetime as YYYY-MM-DD HH:MM:SS."""
    return amount.strftime("%Y-%m-%d %H:%M:%S")
