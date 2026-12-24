"""Apply one existing replay implementation to each input case."""
import argparse
import json
import sys

from replay import MODES, replay


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=MODES)
    args = parser.parse_args()
    for line in sys.stdin:
        case = json.loads(line)
        print(json.dumps({"name": case["name"], "history": replay(case, args.mode)}))


if __name__ == "__main__":
    main()
