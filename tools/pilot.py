"""Run a local release comparison, matched checks, and a synthetic triage."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from time import perf_counter_ns
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
REPLAY = ROOT / "examples/replay"


def run(script, *args, data="", codes=(0,)):
    proc = subprocess.run(
        [sys.executable, "-B", str(script), *args], input=data, text=True,
        capture_output=True, cwd=ROOT, timeout=30,
    )
    if proc.returncode not in codes:
        raise RuntimeError(f"{script.name} returned {proc.returncode}: {proc.stderr}")
    return proc.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, choices=range(2, 8), default=4)
    parser.add_argument("--benchmark", action="store_true", help="time five correct full replays")
    args = parser.parse_args()
    model = SKILLS / "ad-verify/scripts/explore.py"
    depth = str(args.depth)
    corpus = run(model, "generate", "--depth", depth)
    cases = [json.loads(line) for line in corpus.splitlines()]
    records = []
    for mode in ("last", "scoped"):
        output = run(REPLAY / "stream.py", mode, data=corpus)
        checked = run(model, "check", "--depth", depth, data=output,
                      codes=(1,) if mode == "last" else (0,))
        report = json.loads(checked)
        print(mode, checked.strip())
        if report["checked"] != len(cases):
            raise RuntimeError("incomplete trial")
        records.append([json.loads(line) for line in output.splitlines()])

    # Grade each matched pair against a fixed, independent contract.
    def grade(case, row):
        balance = case["start"].copy()
        charged = set()
        for event, actual in zip(case["events"], row["history"], strict=True):
            key = (event["warehouse"], event["id"])
            if key not in charged:
                balance[event["warehouse"]] -= event["units"]
                charged.add(key)
            if actual != balance:
                return "fail"
        return "pass"

    trials = [dict(case=c["name"], base=grade(c, left), candidate=grade(c, right),
                   critical=True) for c, left, right in zip(cases, *records, strict=True)]
    result = run(SKILLS / "ad-eval/scripts/pairs.py", data=json.dumps(trials))
    print("pairs", result.strip())
    item = dict(case="synthetic-inventory", trusted_source=True, kind="bug", duplicate=False,
                owner_active=False, release="fail", main="pass")
    print("triage", run(SKILLS / "ad-triage/scripts/intake.py", data=json.dumps(item)).strip())
    if args.benchmark:
        samples = []
        for _ in range(5):
            start = perf_counter_ns()
            observed = run(REPLAY / "stream.py", "scoped", data=corpus)
            elapsed = (perf_counter_ns() - start) / 1e6
            if observed != output:
                raise RuntimeError("work changed during measurement")
            samples.append(round(elapsed, 3))
        print("process and replay, including startup", json.dumps({
            "cases_per_run": len(cases), "samples_ms": samples, "median_ms": median(samples),
            "python": sys.version.split()[0], "cpu_count": os.cpu_count(),
        }))


if __name__ == "__main__":
    main()
