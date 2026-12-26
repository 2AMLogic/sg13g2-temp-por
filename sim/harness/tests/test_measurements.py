"""Hermetic tests for :mod:`harness.measurements`, the ngspice stdout reader both
campaign recorders bind their ``parse`` to.

Run from the repository root:

    python3 -m unittest discover -s sim/harness/tests

No simulator is needed: the stdout under test is spelled out here.
"""

from __future__ import annotations

import functools
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import testutil  # noqa: E402
from harness.measurements import read_measurements  # noqa: E402
from harness.runner import parse_measurements  # noqa: E402


class ReadMeasurementsTests(unittest.TestCase):
    def test_reads_meas_and_print_lines_with_their_trailing_fields(self):
        text = ("Doing analysis at TEMP = -40.000000 and TNOM = 27.000000\n"
                "m_ptat              =  6.0e-01 from=  2.3596000000e-03 to=  2.4196000000e-03\r\n"
                "m_ab                = -4.8540844055e-04 from=  2.3596000000e-03 "
                "to=  2.4196000000e-03\r\n"
                "t_active            =  1.0005860750e-05\r\n"
                "vref_peak           =  7.9295697333e-01 at=  7.7790000000e-02\n"
                "vdd_out_max = 9.2e-01\n"
                " Reference value :  1.00000e-10\r\n"
                "Error: measure t_active when(WHEN) : out of interval\n")
        self.assertEqual(read_measurements(text), {
            "m_ptat": 0.6, "m_ab": -4.8540844055e-4, "t_active": 1.000586075e-5,
            "vref_peak": 0.79295697333, "vdd_out_max": 0.92})

    def test_without_a_prefix_both_names_remain_and_the_last_line_wins(self):
        self.assertEqual(read_measurements("m_x = 1.0\nx = 2.0\nm_x = 3.0\n"),
                         {"m_x": 3.0, "x": 2.0})

    def test_prefix_puts_a_plain_and_a_prefixed_name_on_one_key(self):
        self.assertEqual(read_measurements("m_x = 1.0e+00\nx = 2.5e-01 at= 1.0e-06\nm_y = 3.0\n",
                                           prefix="m_"),
                         {"x": 0.25, "y": 3.0})
        self.assertEqual(read_measurements("x = 2.5e-01\nm_x = 1.0e+00\n", prefix="m_"), {"x": 1.0})
        self.assertEqual(read_measurements("m_m_x = 1.0\nmm_x = 2.0\n", prefix="m_"),
                         {"m_x": 1.0, "mm_x": 2.0})

    def test_names_select_on_the_printed_name(self):
        text = "m_x = 1.0\nx = 2.0\nm_y = 3.0\n"
        self.assertEqual(read_measurements(text, {"m_x", "m_y"}, prefix="m_"), {"x": 1.0, "y": 3.0})
        self.assertEqual(read_measurements(text, {"x"}, prefix="m_"), {"x": 2.0})
        self.assertEqual(read_measurements(text, {"m_x"}), {"m_x": 1.0})
        self.assertEqual(read_measurements(text, set()), {})
        self.assertEqual(read_measurements(text, {"nope"}), {})

    def test_a_partial_keeps_names_as_the_second_argument(self):
        parse = functools.partial(read_measurements, prefix="m_")
        self.assertEqual(parse("m_x = 1.0\nx = 2.0\n"), {"x": 2.0})
        self.assertEqual(parse("m_x = 1.0\nx = 2.0\n", {"m_x"}), {"x": 1.0})
        self.assertEqual(parse("m_x = 1.0\nx = 2.0\n", names={"x"}), {"x": 2.0})

    def test_lines_that_are_not_a_result_at_the_start_are_ignored(self):
        for text in ("", "\n", " leading = 1.0\n", "\tleading = 1.0\n", "x == 1.0\n",
                     "x = = 1.0\n", "x =\n", "x = abc\n", "x = 1e\n", "x = nan\n",
                     "x = inf\n", "Doing analysis at TEMP = 27.000000\n"):
            self.assertEqual(read_measurements(text, prefix="m_"), {}, text)
        self.assertEqual(read_measurements("no_space=1.5\nspaced   =   2.5   \n"),
                         {"no_space": 1.5, "spaced": 2.5})

    def test_runner_keeps_its_stricter_whole_line_reader(self):
        text = "m_ptat = 6.0e-01 from= 1.0e-03 to= 2.0e-03\n  m_ctat = 5.6e-01\n"
        self.assertEqual(parse_measurements(text), {"ctat": 0.56})
        self.assertEqual(read_measurements(text, prefix="m_"), {"ptat": 0.6})


if __name__ == "__main__":
    unittest.main()
