"""Tests for uptime formatting."""

import unittest

from dep.uptime import f_uptime


class UptimeFormattingTests(unittest.TestCase):
    def test_zero_seconds(self) -> None:
        self.assertEqual(f_uptime(0), "0 days, 0 hours, 0 mins, 0 secs.")

    def test_one_day_keeps_the_remaining_time(self) -> None:
        self.assertEqual(
            f_uptime(86_400 + 3_661),
            "1 day, 1 hour, 1 min, 1 sec.",
        )

    def test_multiple_days(self) -> None:
        self.assertEqual(
            f_uptime(2 * 86_400),
            "2 days, 0 hours, 0 mins, 0 secs.",
        )

    def test_negative_uptime_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            f_uptime(-1)

    def test_infinite_uptime_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            f_uptime(float("inf"))


if __name__ == "__main__":
    unittest.main()
