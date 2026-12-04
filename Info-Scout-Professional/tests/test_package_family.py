"""Tests for distribution-to-package-manager detection."""

import unittest

from dep.helpers.get_packs import get_package_family


class PackageFamilyTests(unittest.TestCase):
    def test_arch_distribution(self) -> None:
        self.assertEqual(get_package_family("arch", ""), "pacman")

    def test_debian_compatible_distribution(self) -> None:
        self.assertEqual(get_package_family("my-distro", "debian ubuntu"), "dpkg")

    def test_rpm_distribution(self) -> None:
        self.assertEqual(get_package_family("fedora", ""), "rpm")

    def test_actual_id_takes_priority_over_id_like(self) -> None:
        self.assertEqual(get_package_family("fedora", "arch debian"), "rpm")

    def test_unknown_distribution(self) -> None:
        self.assertEqual(get_package_family("my-distro", ""), "unknown")

    def test_matching_is_case_insensitive(self) -> None:
        self.assertEqual(get_package_family("ARCH", ""), "pacman")


if __name__ == "__main__":
    unittest.main()
