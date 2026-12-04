"""Tests for dpkg's installed-package count."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from dep.helpers.get_packs import _count_dpkg_packages


class DpkgPackageCountTests(unittest.TestCase):
    def test_only_fully_installed_packages_are_counted(self) -> None:
        status_data = (
            "Package: first\nStatus: install ok installed\n\n"
            "Package: second\nStatus: deinstall ok config-files\n\n"
            "Package: third\nStatus: install ok installed\n"
        )

        with tempfile.TemporaryDirectory() as temporary_directory:
            status_file = Path(temporary_directory) / "status"
            status_file.write_text(status_data, encoding="utf-8")

            with patch("dep.helpers.get_packs.DPKG_STATUS_FILE", status_file):
                self.assertEqual(_count_dpkg_packages(), 2)


if __name__ == "__main__":
    unittest.main()
