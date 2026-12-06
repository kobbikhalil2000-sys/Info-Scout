from pathlib import Path
from typing import Iterator
from time import sleep as chill
import sys

RESET = "\033[0m"
GREEN = "\033[92m"

def read_services(path: str) -> None:
    print("\033[?25l", end="")
    print("\033[H\033[J", end="")
    while True:
        print("\033[H", end="")
        services: Iterator[Path] = Path(path).glob("*.service")
        service_data: list[tuple[float, str]] = []
        for service in services:
            mem_file = service / "memory.current"
            try:
                with open(mem_file, "r") as f:
                    mem_bytes = f.read().strip()
                    mem_mb = int(mem_bytes) / 2**20
                    service_data.append((mem_mb, service.stem))

            except FileNotFoundError:
                pass # Means the folder has died

        service_data.sort(reverse=True)

        for mem, name in service_data:
            print(f"{name:<25}: {GREEN}{mem:>8.2f} MB{RESET}")

        chill(1.2)



try:
    read_services("/sys/fs/cgroup/system.slice/")
except KeyboardInterrupt:
    pass
finally:
    print("\033[?25h")
    print("Good bye, i'm not missing you ;)", file=sys.stderr)