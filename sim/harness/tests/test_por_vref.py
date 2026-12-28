"""Hermetic tests for :mod:`harness.por_vref`: the edits both por_vref
campaign runners make to the exported reference, and the failure reporting
both recorders share.

Run from the repository root:

    python3 -m unittest discover -s sim/harness/tests

No simulator, no PDK and no export are needed: the netlist under test is
spelled out here, with the startup devices out of list order and interleaved
with the rest of the circuit.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import testutil  # noqa: F401,E402  (puts sim/ on sys.path)
from harness import por_vref  # noqa: E402

EXPORT = "\n".join([
    '** klt-netlist-inputs: {"pdk_variant": "ihp-sg13g2"}',
    "** sch_path: design/por_vref.sch",
    ".subckt por_vref vdd vss vref nbias",
    "*.iopin vdd",
    "XQ1 na na vss vss npn13G2 Nx=1",
    "XMSPD3 su_m2 vdd su_m3 vss sg13_lv_nmos w=0.15u l=10u ng=1 m=1",
    "*.opin vref",
    "XQ3 su_c na vss vss npn13G2 Nx=1",
    "",
    "XMSUSW vg su_on vss vss sg13_lv_nmos w=1u l=0.5u ng=1 m=1",
    "XR1 nb ne vss rppd w=0.5e-6 l=195u m=1 b=0",
    "XMSP1 su_c su_c vdd vdd sg13_lv_pmos w=4u l=2u ng=1 m=1",
    "XMSIP su_on su_s vdd vdd sg13_lv_pmos w=1u l=0.5u ng=1 m=1",
    "XMSPD1 su_s vdd su_m1 vss sg13_lv_nmos w=0.15u l=10u ng=1 m=1",
    "XMSIN su_on su_s vss vss sg13_lv_nmos w=0.5u l=0.5u ng=1 m=1",
    "XM1 na vg vdd vdd sg13_lv_pmos w=20u l=2u ng=1 m=1",
    "XMSP2 su_s su_c vdd vdd sg13_lv_pmos w=8u l=2u ng=1 m=1",
    "XMSPD6 su_m5 vdd vss vss sg13_lv_nmos w=0.15u l=10u ng=1 m=1",
    "*.opin nbias",
    "XMSPD5 su_m4 vdd su_m5 vss sg13_lv_nmos w=0.15u l=10u ng=1 m=1",
    "XQ2 ne ne vss vss npn13G2 Nx=8",
    "XMSPD2 su_m1 vdd su_m2 vss sg13_lv_nmos w=0.15u l=10u ng=1 m=1",
    "XMSPD4 su_m3 vdd su_m4 vss sg13_lv_nmos w=0.15u l=10u ng=1 m=1",
    ".ends",
    "",
])
STARTUP_ORDER = ("XMSPD3", "XQ3", "XMSUSW", "XMSP1", "XMSIP", "XMSPD1", "XMSIN", "XMSP2", "XMSPD6",
                 "XMSPD5", "XMSPD2", "XMSPD4")
REST = ["XQ1", "XR1", "XM1", "XQ2"]


def line(name: str) -> str:
    return next(ln for ln in EXPORT.splitlines() if ln.startswith(name + " "))


class ExportLinesTests(unittest.TestCase):
    def test_the_comments_and_directives_go_and_every_other_line_stays_as_it_is(self):
        self.assertEqual(por_vref.export_lines(EXPORT), [
            ".subckt por_vref vdd vss vref nbias", line("XQ1"), line("XMSPD3"), line("XQ3"), "",
            line("XMSUSW"), line("XR1"), line("XMSP1"), line("XMSIP"), line("XMSPD1"),
            line("XMSIN"), line("XM1"), line("XMSP2"), line("XMSPD6"), line("XMSPD5"),
            line("XQ2"), line("XMSPD2"), line("XMSPD4"), ".ends"])
        self.assertEqual(por_vref.export_lines(""), [])
        self.assertEqual(por_vref.export_lines("** a\n*.b b\n* kept\n.ends\n"), ["* kept", ".ends"])

    def test_cold_q3_edits_every_q3_line_and_nothing_else(self):
        warm = por_vref.export_lines(EXPORT)
        cold = por_vref.export_lines(EXPORT, cold_q3=True)
        self.assertEqual([(a, b) for a, b in zip(warm, cold) if a != b],
                         [(line("XQ3"), line("XQ3") + " selft=0")])
        self.assertEqual(len(cold), len(warm))
        self.assertEqual(por_vref.export_lines(
            "  XQ3 a b c d m\nXQ3 a b c d m\nXQ3B a b c d m\n", True),
            ["  XQ3 a b c d m selft=0", "XQ3 a b c d m selft=0", "XQ3B a b c d m"])
        self.assertEqual(por_vref.export_lines(EXPORT, False), warm)


class SplitStartupTests(unittest.TestCase):
    def test_the_startup_devices_come_out_in_their_original_order(self):
        rest, startup = por_vref.split_startup(por_vref.export_lines(EXPORT))
        self.assertEqual([ln.split()[0] for ln in startup], list(STARTUP_ORDER))
        self.assertEqual(startup, [line(n) for n in STARTUP_ORDER])
        self.assertEqual(sorted(STARTUP_ORDER), sorted(por_vref.STARTUP))
        self.assertEqual(rest, [".subckt por_vref vdd vss vref nbias", line("XQ1"),
                                "", line("XR1"), line("XM1"), line("XQ2"), ".ends"])
        self.assertEqual([ln.split()[0] for ln in rest if ln.startswith("X")], REST)
        self.assertEqual(sorted(rest + startup), sorted(por_vref.export_lines(EXPORT)))

    def test_the_q3_edit_stays_on_the_removed_device(self):
        rest, startup = por_vref.split_startup(por_vref.export_lines(EXPORT, cold_q3=True))
        self.assertIn(line("XQ3") + " selft=0", startup)
        self.assertNotIn("selft=0", "\n".join(rest))

    def test_a_missing_startup_device_is_refused_by_name_in_list_order(self):
        for gone, names in ((("XQ3", "XMSUSW"), "['XQ3', 'XMSUSW']"),
                            (("XMSPD5", "XMSP1", "XMSIN"), "['XMSP1', 'XMSPD5', 'XMSIN']")):
            with self.subTest(gone=gone):
                text = "\n".join(ln for ln in EXPORT.splitlines()
                                 if not (ln.split()[:1] and ln.split()[0] in gone)) + "\n"
                with self.assertRaises(SystemExit) as refused:
                    por_vref.split_startup(por_vref.export_lines(text))
                self.assertEqual(str(refused.exception),
                                 f"startup instance(s) not in netlist: {names}")
        self.assertEqual(len(por_vref.STARTUP), 12)


class FailureReportingTests(unittest.TestCase):
    def test_the_first_abort_line_is_tidied(self):
        text = "Note: x\ndoAnalyses: TRAN:   Timestep too small;   t = 1\nsingular matrix\n"
        self.assertEqual(por_vref.abort_line(text), "Timestep too small; t = 1")
        for phrase in ("SINGULAR MATRIX", "could not converge", "no convergence"):
            self.assertEqual(por_vref.abort_line(f"  {phrase} "), phrase)
        self.assertIsNone(por_vref.abort_line("run simulation(s) aborted"))

    def test_the_status_label_keeps_code_order_and_a_zero_exit(self):
        entry = {"status": "error", "diagnostics": [{"code": "b"}, {}, {"code": "a"}]}
        self.assertEqual(por_vref.status_label(entry), "error (b, ?, a)")
        self.assertEqual(por_vref.status_label({**entry, "exit_code": 0}),
                         "error (b, ?, a), exit 0")
        self.assertEqual(por_vref.status_label({"status": "error", "exit_code": None}),
                         "error (no diagnostic)")


if __name__ == "__main__":
    unittest.main()
