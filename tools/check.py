"""Check the local skill pack and Markdown references using the standard library."""
from pathlib import Path
import json
import re
import sys
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "skills"
ADAPTER = ROOT / ".agents/skills"
EXPECTED = {"agentic-dev", "ad-build", "ad-verify", "ad-deliver", "ad-triage",
            "ad-investigate", "ad-explain", "ad-improve", "ad-eval",
            "ad-research", "ad-docs", "ad-tools"}


def read(path):
    return path.read_text(encoding="utf-8")


def require(value, message):
    if not value:
        raise ValueError(message)


def check():
    skills = sorted(PACK.glob("*/SKILL.md"))
    require({p.parent.name for p in skills} == EXPECTED, "skill inventory changed")
    require({p.parent.name for p in ADAPTER.glob("*/SKILL.md")} == EXPECTED, "adapter inventory")
    for path in skills:
        name = path.parent.name
        doc = read(path)
        require(doc.startswith(f"---\nname: {name}\ndescription: "), str(path))
        require(len(json.loads(doc.splitlines()[2][13:])) in range(1, 1025), str(path))
        author = "Philipp Schmid" if name in {"ad-research", "ad-docs", "ad-tools"} else "Lauren Tan"
        require(doc.splitlines()[3] == "---" and author in doc, str(path))
        wrapper = read(ADAPTER / name / "SKILL.md")
        require(wrapper.splitlines()[:4] == doc.splitlines()[:4], f"stale metadata for {name}")
        require(f"../../../skills/{name}/SKILL.md)" in wrapper, f"wrong adapter target for {name}")
        ui = read(ADAPTER / name / "agents/openai.yaml")
        fields = {k: json.loads(v) for k, v in re.findall(r"^  (\w+): (.+)$", ui, re.M)}
        require(ui.startswith("interface:\n") and fields.get("display_name"), str(path))
        require(25 <= len(fields["short_description"]) <= 64, str(path))
        require("$" + name in fields["default_prompt"], str(path))
    # Check the simple relative links and ASCII heading slugs used in this repository.
    count = 0
    sections = ["docs", "examples", "skills", ".agents/skills", "agents", "attributions",
                "evaluations", "harness", "integrations", "mcp", "patterns", "playbooks",
                "principles", "research", "practices", "environments"]
    for section in sections:
        if section not in {"docs", "examples", ".agents/skills"}:
            require((ROOT / section / "README.md").is_file(), section)
    pages = [*ROOT.glob("*.md"), *(p for d in sections for p in (ROOT / d).rglob("*.md"))]
    for path in pages:
        doc = read(path)
        if path.is_relative_to(PACK):
            require(not re.search(r"Codex|\.agents/skills|\$ad-|openai\.yaml", doc), str(path))
        require(doc.count("```") % 2 == 0, f"unclosed fence in {path}")
        for url in re.findall(r"\]\(([^)\s]+)\)", doc):
            if url.startswith(("https://", "http://")):
                continue
            rel, _, slug = url.partition("#")
            dest = (path.parent / rel).resolve() if rel else path
            require(dest.is_relative_to(ROOT) and dest.is_file(), f"{path} => {url}")
            if slug:
                headings = re.findall("^#+ (.+)$", read(dest), re.M)
                require(slug in {h.lower().replace(" ", "-") for h in headings}, url)
            count += 1
    mapping = read(ROOT / "docs/10-upstream-map.md")
    links = re.findall(r"\| \[([^\]]+)\]\(https://github.com/cursor/plugins/blob/([0-9a-f]{40})/pstack/([^)]*)\)", mapping)
    require(len({sha for _, sha, _ in links}) == 1, "expected one upstream revision")
    require(len({path for _, _, path in links}) == len(links) == 85, "coverage mismatch")
    plays = [key for key, _, path in links if "/playbooks/" in path]
    require(len(plays) == 22, "playbooks missing")
    require(sum(k.startswith("principle-") for k, _, _ in links) == 24, "principles missing")
    require(sum(p.startswith("automations/benny/") for _, _, p in links) == 3, "Benny coverage")
    for key, _, path in links:
        if key in plays:
            require(path.endswith("/" + key + ".md"), key)
            refs = list(PACK.glob("*/references/" + key + ".md"))
            require(len(refs) == 1 and "references/" + key + ".md)" in read(refs[0].parents[1] / "SKILL.md"), key)
        else:
            require(path.endswith("/" + key + "/SKILL.md") and "#" + key + ")" in mapping, key)
    require("Copyright (c) 2026 Lauren Tan" in read(PACK / "agentic-dev/LICENSE.pstack"), "license")
    sources = read(ROOT / "attributions/README.md")
    for group, total in [("skills", 4), ("workflows", 7), ("subagents", 3)]:
        paths = re.findall(r"philschmid/ia-agents/blob/[a-f0-9]{40}/\.agent/" + group + r"/([^)]+)", sources)
        require(len(set(paths)) == len(paths) == total, f"source mapping for {group}")
    index = read(ROOT / "playbooks/README.md")
    indexed = re.findall(r"^\| \[[^\]]+\]\(\.\./skills/([^/]+)/references/([a-z-]+)\.md\)", index, re.M)
    require(len(indexed) == len(set(indexed)) == 29, "playbook inventory")
    require(set(plays) <= {stem for name, stem in indexed}, "missing original playbook")
    for name, stem in indexed:
        require(f"references/{stem}.md)" in read(PACK / name / "SKILL.md"), stem)
        if stem not in plays:
            require(f"/{name}/references/{stem}.md)" in sources, stem)
    print(f"{len(skills)} skills, {len(links)} pstack mappings, {len(indexed)} playbooks, "
          f"14 ia-agents mappings, {count} local links")


if __name__ == "__main__":
    try:
        check()
        if (ROOT / ".git").exists():
            subprocess.run([sys.executable, "-B", str(ROOT / "tools/handbook.py"),
                            "build", "--check"], check=True)
    except (KeyError, OSError, ValueError, IndexError) as error:
        sys.exit(f"check failed: {error}")
