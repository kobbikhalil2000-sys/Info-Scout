#!/usr/bin/env python3
"""Info-Scout's command-line entry point."""

import os
import sys

from dep import alog_reader, boot_time, software_info, sys_info, uptime
from dep.helpers.info_types import InfoData

RESET = "\033[0m"
BLUE = "\033[94m"
YELLOW = "\033[93m"

def create_info() -> InfoData:
    """Create the data structure populated by the collector modules."""
    info: InfoData = {
        "System": {},
        "Time": {},
        "Software": {},
    }
    return info


def _supports_color() -> bool:
    """Return whether colored terminal output should be enabled."""
    return sys.stdout.isatty() and "NO_COLOR" not in os.environ


def print_info(data: InfoData) -> None:
    """Print collected information in readable sections."""
    use_color = _supports_color()
    reset = RESET if use_color else ""
    blue = BLUE if use_color else ""
    yellow = YELLOW if use_color else ""

    for category, values in data.items():
        print(f"{yellow}======== {category} ========{reset}")

        if not values:
            print("  No information collected.")
            continue

        for key, value in values.items():
            print(f"  {blue}{key}{reset}: {value}")

        print()


def Help():
    use_color = _supports_color()
    yellow = YELLOW if use_color else ""
    blue = BLUE if use_color else ""
    reset = RESET if use_color else ""
    print(f"{blue}{"paclogs":<8} : {yellow}your last 7 days of logs for pacman{reset}\n"
          f"{blue}{"info":<8}: {yellow}the default and shows basic info {reset}", end="")


def main() -> int:
    """Collect system information and print the result."""
    info = create_info()

    try:
        if len(sys.argv) > 2:
            print("Too many arguments, DUMBASS !", file=sys.stderr)
            return 2

        if "help" in sys.argv:
            Help()
            return 0

        if "paclogs" in sys.argv:
            use_colors = _supports_color()
            yellow = YELLOW if use_colors else ""
            reset = RESET if use_colors else ""

            Result = alog_reader.read_file("/var/log/pacman.log", 16384)
            for printable in Result[0]:
                print(printable)
            print(f"{yellow}Errors:{reset} {Result[1]}")
            return 0

        if ("info" in sys.argv) or (len(sys.argv) == 1):
            info = sys_info.start(info)
            info = uptime.start(info)
            info = boot_time.start(info)
            info = software_info.start(info)
            print_info(info)

        else:
            print("That's one of two, that you've never heard of help before or that you have trees for fingers", file=sys.stderr)
            return 2
            
    except KeyboardInterrupt:
        print("\nInfo-Scout interrupted. Even scouts need a break.", file=sys.stderr)
        return 130

    except Exception as e:
        print(f"Fatal Error: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
