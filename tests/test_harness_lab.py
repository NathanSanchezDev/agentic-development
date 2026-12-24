"""Regression checks for the output-size experiment."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "tools/harness_lab.py"


def run_lab(depth):
    output = subprocess.check_output(
        [sys.executable, "-B", str(LAB), "--depth", str(depth)], text=True, timeout=30
    )
    return {row["mode"]: row for row in map(json.loads, output.splitlines())}


class HarnessLab(unittest.TestCase):
    def test_shortest_prefix_and_passing_control(self):
        rows = run_lab(4)
        self.assertEqual(set(rows), {"last", "scoped"})
        for row in rows.values():
            self.assertEqual(row["answer"]["checked"], 121)
            self.assertGreater(row["full_bytes"], row["compact_bytes"])
        first = rows["last"]["answer"]["first_failure"]
        self.assertEqual([item["id"] for item in first["prefix"]], ["A", "B", "A"])
        self.assertEqual(first["expected"]["west"], 7)
        self.assertEqual(first["observed"]["west"], 5)
        self.assertIsNone(rows["scoped"]["answer"]["first_failure"])

    def test_larger_corpus_preserves_first_observation(self):
        small, large = run_lab(3), run_lab(5)
        for mode in small:
            self.assertEqual(small[mode]["answer"]["checked"], 40)
            self.assertEqual(large[mode]["answer"]["checked"], 364)
            self.assertGreater(large[mode]["full_bytes"], small[mode]["full_bytes"])
            self.assertEqual(small[mode]["answer"]["first_failure"],
                             large[mode]["answer"]["first_failure"])

    def test_exported_payloads_match_published_sizes_and_diagnosis(self):
        for depth, count, full_size in [(4, 121, 44570), (5, 364, 163158)]:
            for mode, size in [("last", 241), ("scoped", 36)]:
                with self.subTest(depth=depth, mode=mode):
                    cmd = [sys.executable, "-B", str(LAB), "--depth", str(depth),
                           "--mode", mode, "--response"]
                    full = subprocess.check_output(cmd + ["full"], timeout=30)
                    compact = subprocess.check_output(cmd + ["compact"], timeout=30)
                    self.assertEqual((len(full), len(compact)), (full_size, size))
                    cases, answer = json.loads(full), json.loads(compact)
                    self.assertEqual(len(cases), count)
                    self.assertEqual(answer["checked"], count)
                    mismatches = [c for c in cases if c["expected"] != c["observed"]]
                    if mode == "last":
                        self.assertEqual(mismatches[0]["name"], answer["first_failure"]["case"])
                    else:
                        self.assertEqual(mismatches, [])
                        self.assertIsNone(answer["first_failure"])

    def test_export_requires_one_consumer(self):
        result = subprocess.run([sys.executable, "-B", str(LAB), "--response", "full"],
                                capture_output=True, timeout=30)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")
