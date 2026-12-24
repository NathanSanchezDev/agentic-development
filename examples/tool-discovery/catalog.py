"""Offline tool discovery exercise over trusted synthetic fixtures."""
import argparse
import json
import sys
from pathlib import Path

REPLAY = Path(__file__).resolve().parents[1] / "replay"
sys.path.insert(0, str(REPLAY))
from replay import MODES, replay

CASES = {c["name"]: c for c in json.loads((REPLAY / "cases.json").read_text())}
TOOLS = {
    "first_difference": "Find the first incorrect inventory snapshot",
    "history": "Inspect all expected and observed snapshots for one case",
}


def schema():
    return {
        "type": "object", "additionalProperties": False,
        "properties": {"case": {"enum": sorted(CASES)}, "mode": {"enum": list(MODES)}},
        "required": ["case", "mode"],
    }


def lookup(tool, request):
    spec = schema()
    if not isinstance(request, dict) or set(request) != set(spec["required"]):
        raise ValueError("supply exactly case and mode")
    for field, rule in spec["properties"].items():
        if request[field] not in rule["enum"]:
            raise ValueError(f"unsupported {field}")
    case = CASES[request["case"]]
    expected = case["expected"]
    actual = replay(case, request["mode"])
    if len(expected) != len(actual) or len(actual) != len(case["events"]):
        raise ValueError("incomplete history")
    envelope = dict(tool=tool, **request, steps=len(actual))
    if tool == "history":
        return dict(envelope, events=case["events"], expected=expected, observed=actual)
    if tool != "first_difference":
        raise ValueError("unknown operation")
    first = next((dict(step=i, expected=want, observed=got)
                  for i, (want, got) in enumerate(zip(expected, actual), 1)
                  if want != got), None)
    return dict(envelope, first=first)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    for name in ("describe", "call"):
        op = commands.add_parser(name)
        op.add_argument("tool", choices=TOOLS)
        if name == "call":
            op.add_argument("request", help="JSON object")
    args = parser.parse_args()
    if args.action == "list":
        result = TOOLS
    elif args.action == "describe":
        result = dict(tool=args.tool, effect="local read", inputSchema=schema())
    else:
        try:
            result = lookup(args.tool, json.loads(args.request))
        except ValueError as exc:
            parser.error(str(exc))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
