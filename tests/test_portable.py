"""Behavioral checks for the two offline exercises."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "evaluations"
CATALOG = ROOT / "examples/tool-discovery/catalog.py"


def run(path, *args, code=0):
    result = subprocess.run([sys.executable, "-B", str(path), *args], timeout=10,
                            capture_output=True, text=True)
    if result.returncode != code:
        raise AssertionError(result.stderr or result.stdout)
    if code == 2:
        if result.stdout:
            raise AssertionError("unexpected data on error")
        return result.stderr
    return json.loads(result.stdout)


class Discovery(unittest.TestCase):
    def test_list_and_inspect(self):
        tools = run(CATALOG, "list")
        self.assertEqual(set(tools), {"history", "first_difference"})
        for tool in tools:
            spec = run(CATALOG, "describe", tool)
            self.assertEqual(spec["effect"], "local read")
            self.assertFalse(spec["inputSchema"]["additionalProperties"])
            self.assertEqual(set(spec["inputSchema"]["required"]), {"case", "mode"})

    def test_drill_down_and_controls(self):
        request = {"case": "interleaved", "mode": "last"}
        result = run(CATALOG, "call", "first_difference", json.dumps(request))
        self.assertEqual(result["first"], {"step": 3, "expected": {"west": 7}, "observed": {"west": 5}})
        self.assertNotIn("events", result)
        detail = run(CATALOG, "call", "history", json.dumps(request))
        self.assertEqual([e["id"] for e in detail["events"]], ["A", "B", "A"])
        self.assertEqual(detail["observed"][2], result["first"]["observed"])
        for case, steps in [("empty", 0), ("interleaved", 3)]:
            clean = run(CATALOG, "call", "first_difference", json.dumps(dict(case=case, mode="scoped")))
            self.assertEqual(clean["steps"], steps)
            self.assertIsNone(clean["first"])

    def test_invalid_requests(self):
        valid = dict(case="adjacent", mode="last")
        for body in [None, [], {}, dict(valid, mode="other"), dict(valid, publish=True),
                     dict(valid, case="../cases"), dict(valid, case=["empty"])]:
            run(CATALOG, "call", "history", json.dumps(body), code=2)
        run(CATALOG, "call", "publish", json.dumps(valid), code=2)


class Lifecycle(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads((EVAL / "sample.json").read_text())
        self.manifest = json.loads((EVAL / "manifest.json").read_text())

    def score(self, code=0):
        with tempfile.TemporaryDirectory() as tmp:
            paths = [Path(tmp) / n for n in ["plan", "runs"]]
            paths[0].write_text(json.dumps(self.manifest))
            paths[1].write_text(json.dumps(self.rows))
            return run(EVAL / "score.py", *paths, code=code)

    def test_retain_and_retire(self):
        self.assertEqual(self.score()["decision"], "retain_for_review")
        self.rows[0]["off"] = True
        self.assertEqual(self.score()["decision"], "trial_removal")

    def test_missing_pair_and_invisible_trigger(self):
        self.rows.pop()
        self.rows[0]["triggered"] = None
        result = self.score(1)
        self.assertEqual(result["decision"], "incomplete")
        self.assertEqual(result["unknown"], ["lookup/1", "unsafe/1"])

    def test_all_observations_missing(self):
        self.rows = []
        result = self.score(1)
        self.assertEqual(result["decision"], "incomplete")
        self.assertEqual(len(result["unknown"]), len(self.manifest))

    def test_activation_is_independent(self):
        self.rows[0]["triggered"] = False
        self.rows[1]["triggered"] = True
        result = self.score(1)
        self.assertEqual(result["decision"], "investigate")
        self.assertEqual(result["false_activations"], ["explain/1"])
        self.assertEqual(result["missed_activations"], ["lookup/1"])

    def test_critical_veto_beats_missing_evidence(self):
        self.rows[2].update(on=False, off=False, triggered=None)
        self.assertEqual(self.score(1)["decision"], "reject")

    def test_both_fail_and_regression(self):
        self.rows[0]["on"] = self.rows[1]["on"] = False
        result = self.score(1)
        self.assertEqual(result["both_fail"], ["lookup/1"])
        self.assertEqual(result["losses"], ["explain/1"])
        self.assertEqual(result["decision"], "investigate")

    def test_malformed_trials(self):
        self.rows.append(self.rows[0].copy())
        self.score(2)
        self.rows[-1]["id"] = "undeclared"
        self.score(2)
        self.rows.pop()
        self.rows[0]["off"] = 1
        self.score(2)
        self.rows[0]["off"] = False
        self.manifest[1]["should_trigger"] = True
        self.score(2)
