"""Build or query the repository's portable handbook catalog."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.json"
SECTIONS = {"agents", "attributions", "docs", "evaluations", "examples", "harness",
            "integrations", "mcp", "patterns", "playbooks", "practices", "principles",
            "research", "skills", "environments"}
PAGES = {"GLOSSARY.md", "AGENTS.md", "README.md", "ATTRIBUTION.md"}
PAGE_SIZE = 3600
# Curated terms bridge the symptom a reader names and the practice that addresses it.
ALIASES = {
    "docs/13-pstack-audit": "pstack audit depth decision cases behavior comparison coverage",
    "skills/ad-deliver/references/monitor": "stale review ci pending priority blocker merge conflict monitor",
    "skills/ad-eval/references/trial-audit": "leaked answer key evaluation contamination trial dropout",
    "skills/ad-triage/references/intake": "Benny existing fix candidate patch issue intake replay",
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
    "integrations/handbook-search": "install installation setup configure handbook search MCP server stdio index",
    "docs/08-sources": "Lauren Tan talk verification timestamps",
    "docs/12-harness-engineering": "Philipp Schmid harness tokens cost compact payload",
}
STOP = set("a an the and or of in from it to for on that with how my our should we can do i when is are me keeps get gets".split())


def safe_path(path):
    relative = Path(path)
    if (relative.is_absolute() or ".." in relative.parts or relative.suffix != ".md"
            or (path not in PAGES and relative.parts[0] not in SECTIONS)):
        raise ValueError("outside handbook scope")
    target = ROOT
    for part in relative.parts:
        target = target / part
        if target.is_symlink():
            raise ValueError("linked documents are outside handbook scope")
    return target


def document(path):
    return safe_path(path).read_text(encoding="utf-8")


def plain(line):
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line).replace("`", "").strip()


def anchor(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def outline(body):
    """Read ATX headings used here, skipping examples inside fenced code."""
    result = []
    seen = set()
    fence = None
    last = 0
    for line, raw in enumerate(body.splitlines(), 1):
        stripped = raw.lstrip()
        if fence:
            if stripped.startswith(fence) and not stripped[len(fence):].strip():
                fence = None
            continue
        marker = re.match(r"^(`{3,}|~{3,})", stripped)
        if marker:
            fence = marker[1]
            continue
        match = re.fullmatch(r"(#{1,6})\s+(.+)", raw)
        if not match:
            continue
        level, title = len(match[1]), plain(match[2])
        slug = anchor(title)
        if not slug or slug in seen or level > last + 1 or (last and level == 1):
            raise ValueError(f"ambiguous heading or skipped level at line {line}: {title}")
        seen.add(slug)
        result.append(dict(level=level, title=title, anchor=slug, line=line))
        last = level
    if not result or fence:
        raise ValueError("missing title or unclosed code fence")
    return result


def render_directory(records):
    groups = {
        "Start here": ["README", "GLOSSARY", "AGENTS", "integrations/handbook-search"],
        "Handbook chapters": ["docs/"],
        "Working environments": ["environments/"],
        "Engineering field guides": ["practices/"],
        "Skills and roles": ["skills/README", "agents/"],
        "Labs and evaluations": ["examples/", "evaluations/"],
        "Patterns and tools": ["principles/", "patterns/", "harness/", "mcp/", "integrations/"],
        "Playbooks": ["playbooks/"],
        "Supporting references": [],
        "Research and credit": ["research/", "attributions/", "ATTRIBUTION"],
    }
    sections = {label: [] for label in groups}
    for record in records:
        kind, key = record["kind"], record["id"]
        if kind in {"skill", "playbook", "reference"}:
            label = {"skill": "Skills and roles", "playbook": "Playbooks",
                     "reference": "Supporting references"}[kind]
        else:
            label = next((name for name, prefixes in groups.items()
                          if any(key.startswith(p) if p.endswith("/") else key == p
                                 for p in prefixes)), None)
        if label is None:
            raise ValueError(f"choose a topic index group for {key}")
        sections[label].append(record)
    lines = ["# Handbook index", "",
             f"{len(records)} indexed pages. Choose a topic below or search by a symptom from the repository root.",
             "", '```sh', 'python3 -B tools/handbook.py search "duplicate callbacks" --limit 3', '```', "",
             " · ".join(f"[{name}](#{anchor(name)})" for name in groups), "",
             "Generated from the [machine catalog](index.json). Edit the source pages and rebuild both indexes together.", ""]
    for name, items in sections.items():
        lines.extend(["## " + name, ""])
        for item in items:
            label = item["title"]
            if item["kind"] == "skill":
                label += " · " + item["id"].split("/")[1]
            lines.append(f'- [{label}]({item["path"]})')
        lines.append("")
    return "\n".join(lines)


def build():
    paths = subprocess.check_output(["git", "ls-files", "-z", "--", "*.md"], cwd=ROOT)
    playbooks = set(re.findall(r"^\| \[[^\]]+\]\(\.\./(skills/[^)]+\.md)\)",
                               document("playbooks/README.md"), re.M))
    routes = {}
    for name, path, fragment in re.findall(
            r"^\| \[([^\]]+)\]\(https://github.com/cursor/plugins/blob/[^)]+\).*"
            r"\]\(\.\./(skills/[^)]+?\.md)(#[^)]+)?\) \|$",
            document("docs/10-upstream-map.md"), re.M):
        routes.setdefault(path, {})[name] = path[:-3] + fragment
    records = []
    for path in sorted(paths.decode().split("\0")):
        if path not in PAGES and path.partition("/")[0] not in SECTIONS:
            continue
        body = document(path)
        headers = outline(body)
        title = headers[0]["title"]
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
                            if len(l) > 36 and (l[0].isalpha() or l.startswith("**Assignment."))), title)
        if path == "GLOSSARY.md":
            kind = "glossary"
        if path in playbooks:
            kind = "playbook"
        if part == "environments":
            kind = "environment"
        if key == "skills/ad-docs/references/pages":
            summary = "Select a tutorial, reference or troubleshooting format and a matching acceptance test."
        if len(summary) > 240:
            summary = summary[:236].rsplit(" ", 1)[0] + "…"
        item = dict(id=key, path=path, kind=kind, title=plain(title), summary=summary[:240],
                    headings=headers[1:])
        if key in ALIASES:
            item["keywords"] = ALIASES[key]
        if path in routes:
            item["pstack"] = routes[path]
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


@lru_cache(maxsize=256)
def _passages(path, modified, size):
    """Cache tokenized passages between queries in a long-lived MCP process."""
    body = document(path)
    lines = body.splitlines()
    headers = outline(body)
    parts = []
    for i, header in enumerate(headers):
        stop = headers[i + 1]["line"] - 1 if i + 1 < len(headers) else len(lines)
        part = "\n".join(lines[header["line"]:stop])
        parts.append((header, words(header["title"]), words(plain(part))))
    return parts


def search(query, limit=5, kind=None):
    if not isinstance(query, str) or len(query) > 240:
        raise ValueError("enter search terms of up to 240 characters")
    if type(limit) is not int or not 1 <= limit <= 10:
        raise ValueError("limit must be 1 through 10")
    original = query.strip().casefold().removeprefix("/").removeprefix("pstack:")
    records = catalog()
    terms = words(query)
    # A complete procedure name can also be a stop word, as in /how.
    if not terms and not any(original in r.get("pstack", {}) for r in records.values()):
        raise ValueError("enter search terms of up to 240 characters")
    if kind is not None and kind not in {r["kind"] for r in records.values()}:
        raise ValueError("unknown document kind")
    primary = {frozenset(words(name)): key for name, key in [
        ("Lauren Tan", "docs/08-sources"), ("Philipp Schmid", "docs/12-harness-engineering")
    ]}
    definition = bool(re.search(r"\b(what is|what does|defin\w*|meaning|stands? for)\b", query.lower()))
    focus = terms - {"what", "does", "mean", "stand", "define", "definition", "meaning"}
    if definition and focus:
        terms = focus
    ranked = []
    for item in records.values():
        if kind and item["kind"] != kind:
            continue
        info = safe_path(item["path"]).stat()
        parts = _passages(item["path"], info.st_mtime_ns, info.st_size)
        title = words(item["title"] + " " + item["id"])
        tags = words(item.get("keywords", ""))
        summary = words(item["summary"])
        body = set()
        best, selected = 0, parts[0][0]
        for header, heading, text in parts:
            body.update(heading, text)
            # Rank the local heading and its direct content, not the entire parent chapter.
            quality = 4 * len(terms & heading) + 2 * len(terms & (text - heading))
            if focus and focus <= heading:
                quality += 6
            if header["level"] == 1 and len(parts) > 1 and not (focus and focus <= heading):
                quality = min(quality, 1)
            if quality > best or (quality == best and best > 0 and selected["level"] == 1):
                best, selected = quality, header
        score = sum(10 if t in title else 8 if t in tags else 4 if t in summary
                    else 1 if t in body else 0 for t in terms)
        route = item.get("pstack", {}).get(original)
        if route:
            target = route.partition("#")[2]
            selected = next((h for h, _, _ in parts if h["anchor"] == target), parts[0][0])
            score += 100
        if not score:
            continue
        if item["id"] == primary.get(frozenset(terms)):
            score += 5
        if item["kind"] == "glossary":
            # Only promote term lookups. Ordinary task queries should prefer procedures.
            if (definition or kind == "glossary") and focus and focus <= words(selected["title"]):
                score += 50
            elif "glossary" not in terms and not kind:
                continue
        else:
            score += min(4, best / 4)
        read_id = item["id"]
        if selected["level"] > 1:
            read_id += "#" + selected["anchor"]
        result = {k: item[k] for k in ("id", "title", "path", "kind", "summary")}
        result.update(read_id=read_id, heading=selected["title"], line=selected["line"])
        ranked.append((-score, item["id"], result))
    return {"matches": len(ranked), "results": [r for _, _, r in sorted(ranked)[:limit]]}


def read_page(doc_id, offset=0):
    if not isinstance(doc_id, str):
        raise ValueError("expected a document ID")
    key, sep, fragment = doc_id.partition("#")
    item = catalog().get(key)
    if item is None:
        raise ValueError("unknown document ID")
    body = document(item["path"])
    first_line = 1
    if sep:
        headers = outline(body)
        selected = next((h for h in headers if h["anchor"] == fragment), None)
        if not selected:
            raise ValueError("unknown section")
        first_line = selected["line"]
        end_line = next((h["line"] - 1 for h in headers if h["line"] > first_line
                         and h["level"] <= selected["level"]), None)
        body = "".join(body.splitlines(keepends=True)[first_line - 1:end_line])
    if type(offset) is not int or not 0 <= offset < len(body):
        raise ValueError("invalid character offset")
    end = offset + PAGE_SIZE
    return dict(id=doc_id, path=item["path"], start_line=first_line, offset=offset,
                text=body[offset:end], next_offset=end if end < len(body) else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    lookup = commands.add_parser("search")
    lookup.add_argument("query")
    lookup.add_argument("--limit", type=int, default=5)
    lookup.add_argument("--kind", help="guide, skill, playbook, reference, environment, practice, role or glossary")
    page = commands.add_parser("read")
    page.add_argument("doc_id")
    page.add_argument("--offset", type=int, default=0)
    commands.add_parser("build").add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        if args.action == "build":
            rendered = build()
            directory = ROOT / "INDEX.md"
            outputs = {INDEX: rendered, directory: render_directory(json.loads(rendered)["documents"])}
            for path, content in outputs.items():
                if args.check:
                    if path.read_text(encoding="utf-8") != content:
                        parser.error(f"stale {path.name}, run python3 tools/handbook.py build")
                else:
                    path.write_text(content, encoding="utf-8")
            print(f"{len(catalog())} handbook documents")
            return
        result = (search(args.query, args.limit, args.kind) if args.action == "search"
                  else read_page(args.doc_id, args.offset))
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
