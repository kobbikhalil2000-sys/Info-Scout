"""Detect the distribution's package family and count installed packages."""

import os
import subprocess
from pathlib import Path
from typing import Literal

from dep.helpers.info_types import InfoData

PackageFamily = Literal["pacman", "dpkg", "rpm", "unknown"]

PACMAN_DATABASE = "/var/lib/pacman/local"
DPKG_STATUS_FILE = Path("/var/lib/dpkg/status")


def get_package_family(os_id: str, os_like: str) -> PackageFamily:
    """Resolve a package family using ID first, then ID_LIKE relationships."""
    distro_ids = [os_id.strip().lower(), *os_like.lower().split()]

    for distro_id in distro_ids:
        match distro_id:
            case "arch" | "manjaro" | "endeavouros" | "garuda" | "artix":
                return "pacman"
            case (
                "debian"
                | "ubuntu"
                | "linuxmint"
                | "pop"
                | "kali"
                | "elementary"
                | "zorin"
            ):
                return "dpkg"
            case (
                "fedora"
                | "rhel"
                | "centos"
                | "rocky"
                | "almalinux"
                | "opensuse-leap"
                | "opensuse-tumbleweed"
                | "opensuse"
                | "suse"
                | "sles"
            ):
                return "rpm"

    return "unknown"


def _count_pacman_packages() -> int:
    """Count package records in pacman's local database."""
    with os.scandir(PACMAN_DATABASE) as entries:
        return sum(entry.is_dir(follow_symlinks=False) for entry in entries)


def _count_dpkg_packages() -> int:
    """Count packages whose dpkg status is exactly 'install ok installed'."""
    status_data = DPKG_STATUS_FILE.read_text(encoding="utf-8")
    return sum(
        line.partition(":")[2].strip() == "install ok installed"
        for line in status_data.splitlines()
        if line.startswith("Status:")
    )


def _count_rpm_packages() -> int:
    """Query RPM for installed package records."""
    result = subprocess.run(
        ["rpm", "-qa"],
        capture_output=True,
        text=True,
        timeout=5,
        check=True,
    )
    return sum(bool(line.strip()) for line in (result.stdout or "").splitlines())


def activate(info: InfoData) -> tuple[str, str]:
    """Return the installed package count and the detected package manager."""
    system = info.get("System", {})
    os_id = system.get("Os id", "")
    os_like = system.get("Os like", "")
    package_family = get_package_family(os_id, os_like)

    match package_family:
        case "pacman":
            try:
                return str(_count_pacman_packages()), "pacman"
            except FileNotFoundError:
                return (
                    "Unknown (database missing; Pacman lost its inventory)",
                    "pacman",
                )
            except PermissionError:
                return "Unknown (permission denied)", "pacman"
            except OSError:
                return "Unknown (database could not be read)", "pacman"

        case "dpkg":
            try:
                return str(_count_dpkg_packages()), "dpkg"
            except FileNotFoundError:
                return (
                    "Unknown (status database missing; dpkg misplaced its paperwork)",
                    "dpkg",
                )
            except PermissionError:
                return "Unknown (permission denied)", "dpkg"
            except UnicodeError:
                return "Unknown (status database contains unreadable text)", "dpkg"
            except OSError:
                return "Unknown (status database could not be read)", "dpkg"

        case "rpm":
            try:
                return str(_count_rpm_packages()), "rpm"
            except FileNotFoundError:
                return (
                    "Unknown (rpm is missing; that is an awkward plot twist)",
                    "rpm (unavailable)",
                )
            except subprocess.TimeoutExpired:
                return (
                    "Unknown (rpm timed out; even package queries need a bedtime)",
                    "rpm",
                )
            except subprocess.CalledProcessError:
                return "Unknown (rpm query failed)", "rpm"
            except OSError:
                return "Unknown (rpm could not be executed)", "rpm"

        case _:
            return (
                "Unknown (unsupported distro; its package manager is a mystery)",
                "Unknown",
            )
