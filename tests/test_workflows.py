"""Offline acceptance cases for the Codex pack. No credentials or AI calls."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / ".agents/skills"
MODEL = PACK / "ad-verify/scripts/explore.py"
PAIR = PACK / "ad-eval/scripts/pairs.py"
QUEUE = PACK / "ad-deliver/scripts/queue_check.py"
INTAKE = PACK / "ad-triage/scripts/intake.py"


def execute(path, *args, data="", code=0):
    raw = data if isinstance(data, str) else json.dumps(data)
    p = subprocess.run([sys.executable, "-B", str(path), *args], text=True, input=raw,
                       capture_output=True, cwd=ROOT, timeout=15)
    if code != p.returncode:
        raise AssertionError((code, p.returncode, p.stdout[:250], p.stderr[:250]))
    return p.stdout


def pr(n, base, head):
    return dict(pr=n, base=base, head=head, ci_head=head, review_head=head, review_base=base,
                checks_passed=True, approved=True, conflict_free=True)


class Replay(unittest.TestCase):
    def test_controls(self):
        lines = execute(MODEL, "generate")
        for mode, code in [("scoped", 0), ("last", 1), ("all", 1)]:
            actual = execute(ROOT / "examples/replay/stream.py", mode, data=lines)
            report = json.loads(execute(MODEL, "check", data=actual, code=code))
            self.assertEqual(report["checked"], 121)
            if code:
                self.assertEqual(len(report["first_failure"]["prefix"]), 3 if mode == "last" else 2)
            else:
                self.assertIsNone(report["first_failure"])

    def test_interrupted(self):
        execute(MODEL, "check", data="", code=2)

    def test_order_and_type(self):
        execute(MODEL, "check", data={"name": "1-0", "history": []}, code=2)
        records = execute(ROOT / "examples/replay/stream.py", "scoped", data=execute(MODEL, "generate"))
        execute(MODEL, "check", data=records.replace('"west": 8', '"west": true', 1), code=2)
        execute(MODEL, "check", data=records + "{}\n", code=2)

    def test_depth_limit(self):
        execute(MODEL, "generate", "--depth", "8", code=2)

    def test_pilot(self):
        out = execute(ROOT / "tools/pilot.py")
        self.assertIn("check_release_coverage", out)
        self.assertIn("eligible_for_review", out)


class Evaluation(unittest.TestCase):
    win = dict(case="one", base="fail", candidate="pass", critical=False)

    def test_positive_and_threshold(self):
        self.assertEqual(json.loads(execute(PAIR, data=[self.win]))["wins"], 1)
        execute(PAIR, "--min-net-wins", "2", data=[self.win], code=1)

    def test_veto(self):
        veto = dict(case="two", base="pass", candidate="fail", critical=True)
        result = execute(PAIR, data=[self.win, dict(self.win, case="three"), veto], code=1)
        self.assertEqual(json.loads(result)["verdict"], "reject")

    def test_unknown(self):
        incomplete = dict(self.win, case="two", base="unknown")
        self.assertIn("incomplete", execute(PAIR, data=[self.win, incomplete], code=1))

    def test_invalid_pairs(self):
        for cases in ([], [self.win, self.win], [dict(self.win, critical=1)], [{}]):
            execute(PAIR, data=cases, code=2)


class Delivery(unittest.TestCase):
    def test_valid_stack(self):
        out = execute(QUEUE, "stack", data=dict(base="a", items=[pr(1,"a","b"), pr(2,"b","c")]))
        self.assertTrue(all(not x["reasons"] for x in json.loads(out)))

    def test_parent_gate(self):
        rows = [dict(pr(1,"a","b"), review_head="old"), pr(2,"b","c")]
        out = json.loads(execute(QUEUE, "stack", data=dict(base="a", items=rows), code=1))
        self.assertIn("stale_review", out[0]["reasons"])
        self.assertIn("parent_blocked", out[1]["reasons"])

    def test_separate_prs(self):
        rows = [dict(pr(1,"a","b"), ci_head="old"), pr(2,"a","c")]
        out = json.loads(execute(QUEUE, "independent", data=dict(base="a", items=rows), code=1))
        self.assertIn("stale_ci", out[0]["reasons"])
        self.assertEqual(out[1]["reasons"], [])

    def test_inconsistent_stack(self):
        for rows in ([], [pr(1,"a","b"), pr(2,"b","a")], [pr(1,"a","b"), pr(1,"b","c")]):
            execute(QUEUE, "stack", data=dict(base="a", items=rows), code=2)
        for row in [pr(1,"other","b"), dict(pr(1,"a","b"), approved="true"),
                    dict(pr(1,"a","b"), review_base="old")]:
            execute(QUEUE, "stack", data=dict(base="a", items=[row]), code=1)


class Intake(unittest.TestCase):
    sample = dict(case="test", trusted_source=True, duplicate=False, owner_active=False,
                  kind="bug", release="fail", main="pass")

    def test_replay_matrix(self):
        for release, main, action in [
            ("fail","pass","check_release_coverage"), ("pass","fail","investigate_new_regression"),
            ("fail","fail","propose_regression_case"), ("pass","pass","request_missing_conditions"),
            ("unknown","pass","inconclusive"),
        ]:
            data = dict(self.sample, release=release, main=main)
            out = execute(INTAKE, data=data, code=int(action == "inconclusive"))
            self.assertEqual(json.loads(out), {"recommendation": action, "effects": []})

    def test_routing(self):
        for override, action in [
            ({"kind":"question"}, "route_question"), ({"duplicate":True}, "link_existing"),
            ({"owner_active":True}, "defer_to_owner")
        ]:
            self.assertIn(action, execute(INTAKE, data=dict(self.sample, **override)))

    def test_fail_closed(self):
        execute(INTAKE, data=dict(self.sample, trusted_source=False), code=1)
        execute(INTAKE, data=dict(self.sample, trusted_source="yes"), code=2)
        execute(INTAKE, data=dict(self.sample, command="publish"), code=2)
