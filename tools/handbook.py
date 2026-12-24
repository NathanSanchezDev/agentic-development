"""Build or query the repository's portable handbook catalog."""
import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.json"
SECTIONS = {"agents", "attributions", "docs", "evaluations", "examples", "harness",
            "integrations", "mcp", "patterns", "playbooks", "practices", "principles",
            "research", "skills", "environments"}
PAGES = {"AGENTS.md", "README.md", "ATTRIBUTION.md"}
PAGE_SIZE = 3600
# Curated terms bridge the symptom a reader names and the practice that addresses it.
ALIASES = {
    "environments/README": "modular legacy AI development environment niches restricted organization engineering",
    "environments/restricted-access": "restricted internal organization enterprise limited access no installs offline air gap airgapped locked down workstation self hosted local restricted source approval policies",
    "environments/framework-build": "classic legacy dotnet framework MSBuild MSB3644 reference assemblies targeting pack private NuGet offline restore packages.config Visual Studio",
    "environments/prism-wpf": "Prism WPF event aggregator IEventAggregator MVVM navigation region lifetime viewmodel duplicate subscription commands XAML UIThread",
    "environments/winforms": "WinForms windows forms desktop controls designer CSharp legacy click handlers binding cross thread InvokeAsync",
    "environments/csharp-api": "legacy ASP.NET Web API 2 CSharp System.Web.Http old client serialization contract compatibility route JSON XML IIS",
    "environments/internal-tools": "MCP legacy application adapter tool framework existing internal service operator evidence read only",
    "environments/profile": "niche stack environment profile template constraints baseline",
    "environments/talks": "legacy AI lectures talks videos .NET modernization Marcel de Vries GitLab Emily Bache Brian Lagunas",
    "environments/lauren-tan": "Lauren Tan pstack practice mapping environment desktop legacy verification feature maps constraints",
    "examples/winforms-events/README": "WinForms CSharp duplicate callbacks rebinding test fixture intentional clicks Windows lab",

    "skills/ad-build/references/repair-loop": "retry retrying failing tests broken suite stuck flaky red feedback fix loop",
    "examples/replay/README": "diagnose duplicate shipment inventory consumer bug replay idempotent retries",
    "skills/ad-improve/references/session-lesson": "retrospective session lessons capture recurring mistakes",
    "skills/ad-eval/references/eval": "test skills quality improvement benchmark matched agent trials",
    "practices/feedback": "environment setup onboarding prerequisite clean checkout wrong command instructions recurring mistakes agent feedback harness build Mitchell Hashimoto Ghostty",
    "practices/domain": "context domain vocabulary terminology shared language ambiguous requirements glossary user interview ADR instructions Matt Pocock",
    "practices/demonstration": "custom tools demonstration reproducible proof demo screenshots browser Rodney Showboat manual testing Simon Willison",
    "practices/review": "delegation review spec quality inline subagent parallelism Superpowers Jesse Vincent",
    "practices/traces": "observability MCP slow database queries SQL traces latency performance hot path backend Sentry Scott Cooper",
    "practices/interfaces": "CLI MCP parity client contract SDK shared interface custom tooling Sentry David Cramer",
    "practices/discovery": "tool discovery MCP schema context budget search large catalog Cloudflare Matt Carey",
    "practices/pipeline": "environment sandbox CI retries endless deterministic pipeline tools isolation unattended Stripe Alistair Gray",
    "evaluations/improvement": "improve environment tooling instructions self improvement baseline negative control rollback",
    "evaluations/README": "skill retirement trigger activation regression evaluation score",
    "integrations/handbook-search": "install configure handbook search MCP server stdio index",
    "docs/08-sources": "Lauren Tan talk verification timestamps",
    "docs/12-harness-engineering": "Philipp Schmid harness tokens cost compact payload",
}
STOP = set("a an the and or of in from it to for on that with how my our should we can do i when is are me keeps get gets".split())


def document(path):
    relative = Path(path)
    if (relative.is_absolute() or ".." in relative.parts or relative.suffix != ".md"
            or (path not in PAGES and relative.parts[0] not in SECTIONS)):
        raise ValueError("outside handbook scope")
    target = ROOT
    for part in relative.parts:
        target = target / part
        if target.is_symlink():
            raise ValueError("linked documents are outside handbook scope")
    return target.read_text(encoding="utf-8")


def plain(line):
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line).replace("`", "").strip()


def build():
    paths = subprocess.check_output(["git", "ls-files", "-z", "--", "*.md"], cwd=ROOT)
    records = []
    for path in sorted(paths.decode().split("\0")):
        if path not in PAGES and path.partition("/")[0] not in SECTIONS:
            continue
        body = document(path)
        title = re.search(r"^# (.+)$", body, re.M)
        if not title:
            raise ValueError(f"missing title in {path}")
        key = path[:-3]
        part = path.split("/")[0]
        if part == "skills" and path.endswith("/SKILL.md"):
            kind = "skill"
            summary = json.loads(body.splitlines()[2].removeprefix("description: "))
        else:
            kind = "guide"
            if "/references/" in path:
                kind = "reference"
            elif part in ("practices", "agents") and not path.endswith("README.md"):
                kind = {"practices": "practice", "agents": "role"}[part]
            summary = next((plain(l) for l in body.splitlines()
                            if len(l) > 36 and (l[0].isalpha() or l.startswith("**Assignment."))), title[1])
        if part == "environments":
            kind = "environment"
        if key == "skills/ad-docs/references/pages":
            summary = "Select a tutorial, reference or troubleshooting format and a matching acceptance test."
        if len(summary) > 240:
            summary = summary[:236].rsplit(" ", 1)[0] + "…"
        item = dict(id=key, path=path, kind=kind, title=plain(title[1]), summary=summary[:240])
        if key in ALIASES:
            item["keywords"] = ALIASES[key]
        records.append(item)
    if ALIASES.keys() - {r["id"] for r in records}:
        raise ValueError("search aliases reference a missing page")
    return json.dumps({"version": 1, "documents": records}, ensure_ascii=False, indent=2) + "\n"


def catalog():
    data = json.loads(INDEX.read_text(encoding="utf-8"))
    if data["version"] != 1:
        raise ValueError("unsupported catalog version")
    return {r["id"]: r for r in data["documents"]}


def words(value):
    normalized = value.casefold().replace("c#", "csharp").replace(".net", " dotnet")
    raw = set(re.findall(r"[a-z0-9]+", normalized)) - STOP
    return {w[:-3] + "y" if w.endswith("ies") and len(w) > 4 else
            w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w
            for w in raw if len(w) > 1}


def search(query, limit=5):
    if not isinstance(query, str) or len(query) > 240 or not (terms := words(query)):
        raise ValueError("enter search terms of up to 240 characters")
    if type(limit) is not int or not 1 <= limit <= 10:
        raise ValueError("limit must be 1 through 10")
    # For a name alone, lead with the original research before its adaptations.
    primary = {frozenset(words(name)): key for name, key in [
        ("Lauren Tan", "docs/08-sources"), ("Philipp Schmid", "docs/12-harness-engineering")
    ]}
    ranked = []
    for item in catalog().values():
        title = words(item["title"] + " " + item["id"])
        tags = words(item.get("keywords", ""))
        summary = words(item["summary"])
        body = words(plain(document(item["path"])))
        score = sum(10 if t in title else 8 if t in tags else 4 if t in summary
                    else 1 if t in body else 0 for t in terms)
        if item["id"] == primary.get(frozenset(terms)):
            score += 5
        if score:
            result = {k: item[k] for k in ("id", "title", "path", "kind", "summary")}
            ranked.append((-score, item["id"], result))
    return {"matches": len(ranked), "results": [r for _, _, r in sorted(ranked)[:limit]]}


def read_page(doc_id, offset=0):
    item = catalog().get(doc_id)
    if item is None:
        raise ValueError("unknown document ID")
    body = document(item["path"])
    if type(offset) is not int or not 0 <= offset < len(body):
        raise ValueError("invalid character offset")
    end = offset + PAGE_SIZE
    return dict(id=doc_id, path=item["path"], offset=offset, text=body[offset:end],
                next_offset=end if end < len(body) else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    lookup = commands.add_parser("search")
    lookup.add_argument("query")
    lookup.add_argument("--limit", type=int, default=5)
    page = commands.add_parser("read")
    page.add_argument("doc_id")
    page.add_argument("--offset", type=int, default=0)
    commands.add_parser("build").add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        if args.action == "build":
            rendered = build()
            if args.check:
                if INDEX.read_text(encoding="utf-8") != rendered:
                    parser.error("stale index.json, run python3 tools/handbook.py build")
            else:
                INDEX.write_text(rendered, encoding="utf-8")
            print(f"{len(catalog())} handbook documents")
            return
        result = (search(args.query, args.limit) if args.action == "search"
                  else read_page(args.doc_id, args.offset))
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
