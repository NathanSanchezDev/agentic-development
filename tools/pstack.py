"""Inspect the decision audit or compare the pinned tree with a local plugins checkout."""
import argparse
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
TREE = "defc4895e1ba72b7192d051a9560ee9d0c6ad363"
REVISION = "200f83121db39557df1aaed3bd11738d6b4f2eff"


def cases():
    result = {}
    for file in ("10-upstream-map.md", "13-pstack-audit.md"):
        entries = {}
        for line in (ROOT / "docs" / file).read_text(encoding="utf-8").splitlines():
            if not re.match(r"^\| \[[^\]]+\]\(https://github.com/cursor/plugins/blob/", line):
                continue
            columns = line.strip("| ").split(" | ")
            if len(columns) != (3 if file.startswith("10") else 4):
                raise ValueError(f"unexpected columns in {file}")
            key, origin = link(columns[0])
            expected, target = link(columns[-1])
            if (key in entries or not origin.startswith(
                    f"https://github.com/cursor/plugins/blob/{REVISION}/pstack/")
                    or not target.startswith("../skills/") or not all(columns)):
                raise ValueError(f"invalid or duplicate source for {key}")
            entries[key] = (origin, target)
            if file.startswith("13"):
                result[key] = dict(source=origin, target=target[3:], prompt=columns[2], expect=expected)
        if file.startswith("10"):
            mapped = entries
        elif entries != mapped or len(entries) != 85:
            raise ValueError("audit and source map disagree")
    return result


def link(cell):
    match = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", cell)
    if not match:
        raise ValueError(f"missing audit link in {cell}")
    return match.groups()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(required=True, dest="action")
    actions.add_parser("prompt").add_argument("key", choices=sorted(cases()))
    actions.add_parser("compare").add_argument("checkout", type=Path)
    args = parser.parse_args()
    if args.action == "prompt":
        print(cases()[args.key]["prompt"])
        return 0
    try:
        current = subprocess.check_output(
            ["git", "-C", str(args.checkout), "rev-parse", "--verify", "HEAD:pstack"],
            text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        parser.error("expected a plugins checkout containing pstack at HEAD")
    print(f"Audited {TREE}\nCurrent {current}")
    if current != TREE:
        print(f"Review changes in the plugins checkout with git diff --stat {REVISION} HEAD -- pstack")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
