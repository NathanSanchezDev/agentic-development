"""Exercise the examples users copy from the handbook and change one fact at a time."""
import copy
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "skills"


def fixture(skill, name):
    document = (PACK / skill / "references" / (name + ".md")).read_text(encoding="utf-8")
    return json.loads(re.findall(r"```json\n(.*?)\n```", document, re.S)[-1])


def run(script, data, code=1):
    with tempfile.TemporaryDirectory() as cwd:
        result = subprocess.run([sys.executable, "-B", str(PACK / script)],
                                input=json.dumps(data), cwd=cwd, text=True,
                                capture_output=True, timeout=10)
    if result.returncode != code or "Traceback" in result.stderr:
        raise AssertionError((result.returncode, result.stderr, result.stdout))
    if code == 2:
        if result.stdout:
            raise AssertionError("unexpected observation")
        return
    return json.loads(result.stdout)


class Monitor(unittest.TestCase):
    script = "ad-deliver/scripts/monitor.py"

    def setUp(self):
        self.stack = fixture("ad-deliver", "monitor")
        self.root, self.tip = self.stack["items"]

    def test_priority_across_entire_stack(self):
        for expected, pr in [("conflict", 7), ("threads", 7), ("failed_ci", 4)]:
            report = run(self.script, self.stack)
            self.assertEqual(report["first"], dict(pr=pr, reason=expected))
            self.assertEqual(report["effects"], [])
            if expected == "conflict":
                self.tip["conflict"] = False
            else:
                self.tip["open_threads"] = 0
        self.root.update(ci="pass")
        self.assertEqual(run(self.script, self.stack, 0)["status"], "ready_for_handoff")

    def test_discussion_only_is_never_readiness(self):
        self.stack["mode"] = "threads"
        self.assertEqual(run(self.script, self.stack)["first"]["reason"], "threads")
        self.tip.update(open_threads=0)
        self.assertEqual(run(self.script, self.stack, 0)["status"], "threads_clear")

    def test_one_missing_observation_prevents_handoff(self):
        self.stack["mode"] = "drive"
        self.tip.update(conflict=False, open_threads=0)
        self.root.update(ci="pass")
        for change, reason in [
            (dict(ci_head="old"), "stale_ci"), (dict(review_base="old"), "stale_review"),
            (dict(base="old"), "base_moved"), (dict(policy="queued"), "policy_queued"),
            (dict(policy="unknown"), "policy_unknown"), (dict(independent=False), "needs_verifier"),
            (dict(ci="missing"), "pending_ci"), (dict(verdict="fail"), "review_fail"),
        ]:
            with self.subTest(change=change):
                stack = copy.deepcopy(self.stack)
                stack["items"][1].update(change)
                self.assertEqual(run(self.script, stack)["first"]["reason"], reason)

    def test_bad_inputs(self):
        for change in (dict(head="r0"), dict(pr=4), dict(conflict=1), dict(open_threads=-1),
                       dict(independent="true"), dict(policy="approved"), dict(merge=True)):
            run(self.script, dict(self.stack, items=[self.root, dict(self.tip, **change)]), 2)


class Audit(unittest.TestCase):
    script = "ad-eval/scripts/trial_audit.py"

    def setUp(self):
        self.data = fixture("ad-eval", "trial-audit")
        self.rows = self.data["runs"]

    def test_incomplete_keeps_assigned_counts(self):
        result = run(self.script, self.data)
        self.assertEqual(result["assigned"]["pairs"], 3)
        self.assertEqual(result["assigned"]["wins"], 2)
        self.assertEqual(result["clean"]["wins"], 1)
        self.assertEqual(result["decision"], "incomplete")
        self.assertEqual(result["gaps"], {"retry/2": ["contaminated"], "retry/3": ["missing_run"]})

    def test_never_hide_a_critical_failure(self):
        self.rows[1].update(candidate="fail", loaded=None)
        self.assertEqual(run(self.script, self.data)["decision"], "reject")

    def test_no_evidence_and_unknown_exposure(self):
        self.rows[0].update(loaded=False, leak=None)
        report = run(self.script, self.data)
        self.assertIsNone(report["clean"])
        self.assertEqual(report["gaps"]["retry/1"], ["exposure_unknown", "not_loaded"])
        self.assertEqual(run(self.script, dict(self.data, runs=[]))["assigned"]["unknown"], 3)

    def test_paired_result_and_validation(self):
        self.rows[1].update(leak=False)
        self.rows.append(dict(self.rows[0], case="retry/3"))
        self.assertEqual(run(self.script, self.data, 0)["decision"], "eligible_for_review")
        for row in (dict(self.rows[0], case="extra"), self.rows[0]):
            run(self.script, dict(self.data, runs=self.rows + [row]), 2)
        self.rows[1].update(loaded="yes")
        run(self.script, self.data, 2)


class ExistingFix(unittest.TestCase):
    script = "ad-triage/scripts/verify_candidate.py"

    def setUp(self):
        self.data = fixture("ad-triage", "intake")

    def test_source_and_owner_precede_replay(self):
        self.data.update(candidate=None, active_owner=True)
        self.assertEqual(run(self.script, self.data)["recommendation"], "defer_to_owner")
        self.data["source"]["root"] = "other"
        self.assertEqual(run(self.script, self.data)["recommendation"], "hold_source_mismatch")

    def test_two_replays_and_positive_readback(self):
        self.assertEqual(run(self.script, self.data, 0),
                         dict(recommendation="candidate_supported", effects=[]))
        runs = self.data["candidate"]["runs"]
        runs[1]["expected"] = False
        self.assertEqual(run(self.script, self.data)["recommendation"], "missing_positive_evidence")
        runs[1]["symptom"] = True
        self.assertEqual(run(self.script, self.data)["recommendation"], "symptom_present")
        runs.pop()
        self.assertEqual(run(self.script, self.data)["recommendation"], "repeat_from_reset")

    def test_incomparable_and_unstable(self):
        for override in (dict(surface="unit"), dict(fixture="other"), dict(revision="r1")):
            data = dict(self.data, candidate=dict(self.data["candidate"], **override))
            self.assertEqual(run(self.script, data)["recommendation"], "incomparable")
        row = self.data["baseline"]["runs"][0]
        for field, expected in [("symptom", "baseline_unstable"), ("reset", "repeat_from_reset")]:
            row[field] = False
            self.assertEqual(run(self.script, self.data)["recommendation"], expected)
        row["expected"] = 1
        run(self.script, self.data, 2)
